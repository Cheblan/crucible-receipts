#!/usr/bin/env python3
"""Lightweight single-threaded cross-repo similarity & timeline scanner for crucible-stealing/.

Finds:
  1. Exact non-trivial source code line matches & >=3-line contiguous blocks between
     crucible-strix-halo and every other cloned repo (filtering out boilerplate and
     lines common to >=4 repos).
  2. Rare-token commit-message matches where another repo landed a commit 0..48h BEFORE
     a crucible-strix-halo commit.

Runs strictly single-threaded under low memory (~100-400 MB) and skips third_party/vendor/build.
"""

from __future__ import annotations

import hashlib
import math
import os
import re
import subprocess
import sys
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("REPOS_DIR", ".")).resolve()
TARGET = "crucible-strix-halo"
OUT_MD = ROOT / "SIMILARITY_REPORT.md"

EXTS = {".h", ".hpp", ".c", ".cpp", ".hip", ".hiph", ".cu", ".rs", ".py"}
SKIP_DIRS = {
    ".git",
    "build",
    "target",
    "third_party",
    "vendor",
    "extern",
    "external",
    "deps",
    "node_modules",
    "__pycache__",
    ".cache",
    "dist",
    "licenses",
}

BOILERPLATE_RE = re.compile(
    r"^(#include|#pragma|//\s*(copyright|spdx|licensed|apache|mit|gnu|http|www)|"
    r"\/\*|\*\s|using namespace|extern \"c\"|template\s*<|#if|#endif|#define\s+[A-Z0-9_]+_H|"
    r"static_assert\(|return\s+\{|\"[a-z0-9_./:-]+\",?$|import\s+|from\s+\S+\s+import|"
    r"use\s+std::|pub\s+use\s+|#\s*license|\s*copyright)",
    re.IGNORECASE,
)

STOP_WORDS = {
    "feat", "fix", "perf", "docs", "doc", "refactor", "chore", "test", "tests", "build",
    "ci", "style", "revert", "merge", "pull", "request", "from", "with", "that", "this",
    "into", "when", "only", "over", "under", "more", "less", "keep", "make", "move",
    "drop", "skip", "add", "adds", "added", "use", "uses", "used", "using", "pass",
    "run", "runs", "running", "update", "updates", "updated", "remove", "removed",
    "clean", "cleanup", "cleanup", "support", "enable", "enabled", "disable", "disabled",
    "default", "defaults", "auto", "mode", "path", "paths", "file", "files", "line",
    "lines", "code", "data", "size", "type", "types", "flag", "flags", "option", "options",
    "main", "branch", "release", "bump", "version", "sync", "patch", "check", "checks",
    "error", "errors", "warn", "warning", "fail", "fails", "failed", "crash", "hang",
    "leak", "zero", "null", "none", "true", "false", "also", "then", "than", "before",
    "after", "both", "each", "same", "full", "fast", "slow", "high", "low", "small",
    "large", "long", "short", "next", "last", "first", "single", "multi", "per", "via",
    "for", "and", "the", "not", "all", "one", "two", "new", "old", "non", "off", "out",
    "pre", "post", "sub", "opt", "max", "min", "avg", "mean", "sum", "row", "rows",
    "col", "cols", "tok", "token", "tokens", "step", "steps", "layer", "layers",
    "model", "models", "server", "engine", "runtime", "kernel", "kernels", "gpu", "cpu",
    "host", "device", "memory", "cache", "buffer", "state", "batch", "slot", "slots",
    "prefill", "decode", "draft", "verify", "prompt", "prompts", "head", "heads",
    "output", "input", "weight", "weights", "bench", "benchmark", "benchmarks", "report",
    "readme", "changelog", "notes", "comment", "comments", "guard", "guards", "bound",
    "bounds", "limit", "limits", "range", "width", "block", "blocks", "tile", "tiles",
    "wave", "warp", "lane", "thread", "threads", "align", "aligned", "pack", "packed",
    "copy", "load", "store", "read", "write", "push", "pull", "init", "free", "stop",
    "start", "open", "close", "call", "calls", "list", "table", "index", "count",
    "value", "values", "case", "cases", "match", "exact", "miss", "misses", "fallback",
    "strix", "halo", "gfx1151", "rocm", "amd", "hip", "rdna", "fp16", "fp32", "bf16",
    "int8", "int4", "qwen", "qwen4", "mistral", "mistral5", "nemochonk", "nano", "flash",
    "deepseek", "llama", "glm", "inkling", "muse", "gemma",
    "https", "http", "github", "com", "true", "false", "avoid", "handle", "prevent",
    "allow", "force", "guard", "ensure", "split", "fuse", "fused", "unify", "shared",
    "local", "global", "static", "const", "async", "stream", "queue", "lock", "wait",
    "size", "bytes", "mib", "gib", "kib", "ms", "us", "sec", "tps", "toks", "agg",
}

TOKEN_RE = re.compile(r"[a-z0-9_][a-z0-9_+-]{2,}")
HEX_RE = re.compile(r"\b0x[0-9a-fA-F]{6,16}\b")


def normalize_line(line: str) -> str:
    s = line.strip()
    if len(s) < 38 or len(s) > 260:
        return ""
    if BOILERPLATE_RE.match(s):
        return ""
    # Skip lines that are mostly punctuation/braces/dashes
    alnum = sum(ch.isalnum() for ch in s)
    if alnum < 22 or alnum / len(s) < 0.45:
        return ""
    return re.sub(r"\s+", " ", s)


def iter_source_files(repo: Path):
    for dirpath, dirnames, filenames in os.walk(repo):
        dirnames[:] = [
            d for d in dirnames
            if d not in SKIP_DIRS and not d.startswith(".")
        ]
        for fn in filenames:
            p = Path(dirpath) / fn
            if p.suffix.lower() not in EXTS:
                continue
            try:
                if p.stat().st_size > 1_500_000:
                    continue
            except OSError:
                continue
            yield p


def line_hash(s: str) -> int:
    return int.from_bytes(hashlib.blake2b(s.encode("utf-8", "ignore"), digest_size=8).digest(), "little")


def scan_code_similarity(repos: list[Path]):
    t0 = time.time()
    target_dir = ROOT / TARGET
    print(f"[code] indexing {TARGET} ...", flush=True)
    # Map hash -> list of (rel_path, line_no, text) for target (cap at 5 locs per line to avoid repetition)
    target_lines: dict[int, list[tuple[str, int, str]]] = defaultdict(list)
    target_file_seqs: dict[str, list[tuple[int, int, str]]] = {}

    n_target_files = 0
    for p in iter_source_files(target_dir):
        n_target_files += 1
        rel = str(p.relative_to(target_dir))
        seq: list[tuple[int, int, str]] = []
        try:
            with p.open("r", encoding="utf-8", errors="ignore") as f:
                for lineno, raw in enumerate(f, 1):
                    norm = normalize_line(raw)
                    if not norm:
                        continue
                    h = line_hash(norm)
                    seq.append((h, lineno, norm))
                    if len(target_lines[h]) < 5:
                        target_lines[h].append((rel, lineno, norm))
        except OSError:
            continue
        if seq:
            target_file_seqs[rel] = seq

    print(f"[code] target: {n_target_files} files, {len(target_lines)} unique non-trivial lines ({time.time()-t0:.1f}s)", flush=True)

    # First pass across other repos: find matches & track how many repos share each hash
    hash_repos: dict[int, set[str]] = defaultdict(set)
    # Per repo: (other_rel, other_lineno, target_rel, target_lineno, norm_text)
    raw_matches: dict[str, list[tuple[int, str, int, str, int, str]]] = defaultdict(list)
    # For contiguous block detection: map (repo, other_rel, target_rel) -> list of (other_idx_in_seq, target_lineno, norm)
    pair_hits: dict[tuple[str, str, str], list[tuple[int, int, str]]] = defaultdict(list)

    # Also collect rare 64-bit hex constants shared with target
    target_hex: dict[str, list[str]] = defaultdict(list)
    for rel, seq in target_file_seqs.items():
        for _, lineno, text in seq:
            for hx in HEX_RE.findall(text):
                hx_l = hx.lower()
                if hx_l in {"0xffffffff", "0x7fffffff", "0x80000000", "0xffffffffffffffff", "0x7f800000", "0x7fc00000", "0x7f7fffff", "0x3f800000", "0xbf800000"}:
                    continue
                if len(set(hx_l[2:])) <= 2:  # trivial bitmasks like 0x0000ffff
                    continue
                if len(target_hex[hx_l]) < 3:
                    target_hex[hx_l].append(f"{rel}:{lineno}")

    hex_hits: dict[str, dict[str, str]] = defaultdict(dict)  # hex -> {repo: loc}

    for repo in repos:
        rname = repo.name
        if rname == TARGET:
            continue
        t1 = time.time()
        nfiles = 0
        for p in iter_source_files(repo):
            nfiles += 1
            rel = str(p.relative_to(repo))
            try:
                with p.open("r", encoding="utf-8", errors="ignore") as f:
                    for lineno, raw in enumerate(f, 1):
                        # Hex check (cheap)
                        if "0x" in raw and len(raw) < 300:
                            for hx in HEX_RE.findall(raw):
                                hx_l = hx.lower()
                                if hx_l in target_hex and rname not in hex_hits[hx_l]:
                                    hex_hits[hx_l][rname] = f"{rel}:{lineno}"
                        norm = normalize_line(raw)
                        if not norm:
                            continue
                        h = line_hash(norm)
                        tlocs = target_lines.get(h)
                        if not tlocs:
                            continue
                        hash_repos[h].add(rname)
                        if len(raw_matches[rname]) < 4000:
                            for trel, tln, _ in tlocs[:2]:
                                raw_matches[rname].append((h, rel, lineno, trel, tln, norm))
                                pair_hits[(rname, rel, trel)].append((lineno, tln, norm))
            except OSError:
                continue
        print(f"[code]   {rname:26s} {nfiles:5d} files, {len(raw_matches[rname]):4d} raw line hits ({time.time()-t1:.1f}s)", flush=True)

    # Filter out lines appearing in >=3 OTHER repos (too generic / common idiom / copied from same upstream)
    filtered_counts: Counter[str] = Counter()
    unique_samples: dict[str, list[tuple[str, int, str, int, str]]] = defaultdict(list)
    seen_text_per_repo: dict[str, set[int]] = defaultdict(set)

    for rname, hits in raw_matches.items():
        for h, orel, oln, trel, tln, text in hits:
            if len(hash_repos[h]) >= 3:
                continue
            if h in seen_text_per_repo[rname]:
                continue
            seen_text_per_repo[rname].add(h)
            filtered_counts[rname] += 1
            if len(unique_samples[rname]) < 25:
                unique_samples[rname].append((orel, oln, trel, tln, text))

    # Detect contiguous/near-contiguous blocks (>=3 matching lines within 12 lines)
    blocks = []
    for (rname, orel, trel), items in pair_hits.items():
        if len(items) < 3:
            continue
        # Filter to lines unique to <=2 other repos
        items_u = [it for it in items if len(hash_repos[line_hash(it[2])]) <= 2]
        if len(items_u) < 3:
            continue
        items_u.sort(key=lambda x: (x[0], x[1]))
        cur = [items_u[0]]
        for it in items_u[1:]:
            if 0 <= it[0] - cur[-1][0] <= 12 and 0 <= it[1] - cur[-1][1] <= 12:
                cur.append(it)
            else:
                if len(cur) >= 3:
                    blocks.append((len(cur), rname, orel, trel, cur))
                cur = [it]
        if len(cur) >= 3:
            blocks.append((len(cur), rname, orel, trel, cur))

    blocks.sort(key=lambda x: -x[0])

    # Rare hex constants shared with ONLY 1-2 other repos
    rare_hex = []
    for hx, rmap in hex_hits.items():
        if 1 <= len(rmap) <= 2:
            rare_hex.append((hx, target_hex[hx], rmap))
    rare_hex.sort(key=lambda x: (len(x[2]), x[0]))

    return filtered_counts, unique_samples, blocks, rare_hex


def get_commits(repo: Path, since: str | None = None):
    cmd = ["git", "-C", str(repo), "log", "--format=%ct|%h|%s"]
    if since:
        cmd.append(f"--since={since}")
    try:
        out = subprocess.check_output(cmd, text=True, errors="ignore", stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return []
    commits = []
    for line in out.splitlines():
        parts = line.split("|", 2)
        if len(parts) != 3:
            continue
        try:
            ts = int(parts[0])
        except ValueError:
            continue
        commits.append((ts, parts[1], parts[2]))
    return commits


def extract_tokens(subj: str) -> set[str]:
    # Drop PR numbers and conventional commit prefix noise lightly
    toks = set()
    for t in TOKEN_RE.findall(subj.lower()):
        if t in STOP_WORDS or t.isdigit():
            continue
        if len(t) < 4:
            continue
        toks.add(t)
    return toks


def scan_timeline(repos: list[Path]):
    print("[time] scanning commit timelines (0..48h before crucible) ...", flush=True)
    all_commits: dict[str, list[tuple[int, str, str, set[str]]]] = {}
    df: Counter[str] = Counter()
    total_docs = 0

    for repo in repos:
        rname = repo.name
        # Match crucible's real development window; huge monorepos only need recent history
        since = "2026-10-01" if rname in {"hrx-system", "basalt", "exllamav3"} else None
        raw = get_commits(repo, since=since)
        if not raw:
            continue
        rows = []
        for ts, sha, subj in raw:
            toks = extract_tokens(subj)
            if not toks:
                continue
            rows.append((ts, sha, subj, toks))
            total_docs += 1
            for tok in toks:
                df[tok] += 1
        all_commits[rname] = rows
        print(f"[time]   {rname:26s} {len(rows):5d} commits indexed", flush=True)

    if TARGET not in all_commits:
        return []

    max_df = max(15, int(total_docs * 0.02))  # only genuinely uncommon tokens
    idf = {tok: math.log((total_docs + 1) / (cnt + 1)) for tok, cnt in df.items() if cnt <= max_df}

    # Index other commits by rare token
    inv: dict[str, list[tuple[str, int, str, str, set[str]]]] = defaultdict(list)
    for rname, rows in all_commits.items():
        if rname == TARGET:
            continue
        for ts, sha, subj, toks in rows:
            rare = {t for t in toks if t in idf}
            if len(rare) < 2:
                continue
            for t in rare:
                inv[t].append((rname, ts, sha, subj, rare))

    hits = []
    window = 48 * 3600
    for c_ts, c_sha, c_subj, c_toks in all_commits[TARGET]:
        c_rare = {t for t in c_toks if t in idf}
        if len(c_rare) < 2:
            continue
        cand: dict[tuple[str, str], tuple[int, str, set[str]]] = {}
        for t in c_rare:
            for rname, o_ts, o_sha, o_subj, o_rare in inv.get(t, ()):
                lag = c_ts - o_ts
                if 0 < lag <= window:
                    key = (rname, o_sha)
                    if key not in cand:
                        cand[key] = (lag, o_subj, o_rare)
        for (rname, o_sha), (lag, o_subj, o_rare) in cand.items():
            shared = c_rare & o_rare
            if len(shared) < 2:
                continue
            score = sum(idf[t] for t in shared)
            # Filter noisy generic pairs
            if score < 11.0 and len(shared) < 3:
                continue
            hits.append((score, lag, rname, o_sha, o_subj, c_sha, c_subj, sorted(shared), c_ts))

    hits.sort(key=lambda x: (-x[0], x[1]))
    # Dedupe: keep best hit per crucible commit + other repo
    seen = set()
    deduped = []
    for h in hits:
        k = (h[5], h[2])
        if k in seen:
            continue
        seen.add(k)
        deduped.append(h)
    return deduped


def fmt_ts(ts: int) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def main():
    t_start = time.time()
    repos = sorted([p for p in ROOT.iterdir() if p.is_dir() and (p / ".git").exists()], key=lambda p: p.name.lower())
    filtered_counts, unique_samples, blocks, rare_hex = scan_code_similarity(repos)
    time_hits = scan_timeline(repos)

    lines = []
    lines.append("# Text Similarity and Timeline Scan: `crucible-strix-halo` vs Other Repos")
    lines.append("")
    lines.append(f"Repos scanned: **{len(repos)}**. Runtime: **{time.time() - t_start:.1f}s** (single-threaded).")
    lines.append("")
    lines.append("> NOTE: this is a coarse text/date filter (candidates for manual review, NOT finished claims).")
    lines.append("")

    lines.append("## 1. Unique Non-Trivial Code Line Matches (`crucible` + 1-2 other repos)")
    lines.append("")
    lines.append("| Repo | Unique matched lines |")
    lines.append("| :--- | ---: |")
    for rname, cnt in filtered_counts.most_common():
        lines.append(f"| `{rname}` | {cnt} |")
    lines.append("")

    lines.append("## 2. Contiguous Blocks (>= 3 matching lines nearby, top 30)")
    lines.append("")
    if not blocks:
        lines.append("None found.")
    else:
        for n, rname, orel, trel, cur in blocks[:30]:
            lines.append(f"### `{rname}` `{orel}:{cur[0][0]}` <-> `crucible` `{trel}:{cur[0][1]}` ({n} lines)")
            lines.append("```cpp")
            for oln, tln, txt in cur[:10]:
                lines.append(f"// {oln} <-> {tln}")
                lines.append(txt)
            lines.append("```")
    lines.append("")

    lines.append("## 3. Rare Hex Constants (`crucible` + 1-2 other repos, top 40)")
    lines.append("")
    lines.append("| Hex | In crucible | In other repos |")
    lines.append("| :--- | :--- | :--- |")
    for hx, tlocs, rmap in rare_hex[:40]:
        other_s = ", ".join(f"`{rn}`:`{loc}`" for rn, loc in sorted(rmap.items()))
        lines.append(f"| `{hx}` | `{tlocs[0]}` | {other_s} |")
    lines.append("")

    lines.append("## 4. Top-60 Commit Pairs (other repo -> `crucible` within 0..48h)")
    lines.append("")
    lines.append("| Score | Lag (h) | Source -> Crucible (UTC) | Shared rare tokens |")
    lines.append("| ---: | ---: | :--- | :--- |")
    for score, lag, rname, o_sha, o_subj, c_sha, c_subj, shared, c_ts in time_hits[:60]:
        o_s = o_subj.replace("|", "\\|")[:85]
        c_s = c_subj.replace("|", "\\|")[:85]
        lines.append(
            f"| {score:.1f} | {lag/3600:.1f} | **`{rname}`** `{o_sha}` ({fmt_ts(c_ts - lag)}): {o_s}<br>**`crucible`** `{c_sha}` ({fmt_ts(c_ts)}): {c_s} | `{', '.join(shared[:6])}` |"
        )
    lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n=== DONE in {time.time() - t_start:.1f}s -> {OUT_MD} ===")
    print("TOP UNIQUE LINE MATCHES:", filtered_counts.most_common(12))
    print(f"MULTI-LINE BLOCKS (>=3): {len(blocks)}")
    for n, rname, orel, trel, cur in blocks[:12]:
        print(f"  [{n:2d}] {rname:22s} {orel}:{cur[0][0]} <-> {trel}:{cur[0][1]}")
    print(f"RARE HEX CONSTANTS: {len(rare_hex)}")
    for hx, tlocs, rmap in rare_hex[:12]:
        print(f"  {hx} crucible={tlocs[0]} other={rmap}")
    print(f"TIMELINE HITS (0..48h): {len(time_hits)}")
    for score, lag, rname, o_sha, o_subj, c_sha, c_subj, shared, c_ts in time_hits[:18]:
        print(f"  [{score:4.1f}] +{lag/3600:4.1f}h {rname:20s} {o_sha}->{c_sha} {shared[:5]} | {o_subj[:45]} ==> {c_subj[:45]}")


if __name__ == "__main__":
    main()
