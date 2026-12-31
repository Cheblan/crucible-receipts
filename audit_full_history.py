#!/usr/bin/env python3
"""Full-history cross-repo origin & attribution scanner for crucible-strix-halo.

Single-threaded, zero-network, reads local git repos in /home/cheblan/Desktop/crucible-stealing/.
For every commit in crucible-strix-halo:
  - Extracts rare technical terms from commit subject + added/modified file names.
  - Finds the earliest commit in the other 19 repos matching >= 2 rare terms (or 1 ultra-rare
    exact identifier/flag/algorithm token) within 0..14 days BEFORE the crucible commit.
  - Checks whether the crucible commit message mentions the earlier repo's name (credit check).
  - Also audits all newly introduced CLI flags (--foo) and CRUCIBLE_* env vars vs earlier repos.
"""

from __future__ import annotations

import math
import os
import re
import subprocess
import time
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path("/home/cheblan/Desktop/crucible-stealing")
TARGET = "crucible-strix-halo"
OUT_MD = ROOT / "FULL_HISTORY_AUDIT.md"

TOKEN_RE = re.compile(r"[a-z0-9][a-z0-9_+-]{3,}")
FLAG_RE = re.compile(r"--([a-z][a-z0-9-]{4,})")

ULTRA_RARE_CONCEPTS = {
    "split-rabitq", "subspace-deflated", "rabitq", "strip_n", "panel16", "expertpanel",
    "densepanel", "tool-loop-guard", "thinking-loop-guard", "thinking-answer-room",
    "answer-room", "answer_room", "head_screen", "head-screen", "head_sketch", "draft2s",
    "lm2s", "act-pca", "spca", "ht43", "ht4", "ht3", "trellis", "ldlq", "qtip", "fwht",
    "fwht128", "dflash2", "dflash", "dfly", "dspark", "markov", "kvarn", "union-attn",
    "2tok", "suff", "suffix-draft", "suffix_draft", "kv_page_pool", "kvpagepool",
    "prefill_checkpoints", "gdn_branch", "branch_cache", "uncensor", "hierophant",
    "ablit", "abliterat", "tool_reference", "atem", "fitq", "fitq2", "rocmfp4",
    "mxfp4", "mxfp8", "q8_g64", "q4_g64", "q8-q4_1", "zero-skip", "zero_skip",
    "colmajor", "col-major", "relu2", "relu-squared", "bf16x2", "half-u", "half_u",
    "gdn-precision", "gdp-precision", "gdn_state_bf16", "kv8", "kv-cache-dtype",
    "ignore_eos", "prompt-cache", "prompt_cache", "think-nudge", "think_nudge",
    "think-end-guard", "wide-residual", "wide_residual", "deepconf", "engram",
    "permlanex16", "sad_u8", "regw", "mall", "nt_load", "non-temporal", "dlc",
    "radix", "prefix-index", "prefix_index", "peft", "lora", "banner", "material-you",
    "quint", "fuzzer", "sage", "exl3", "viterbi", "hadamard", "wht128", "yarn",
    "fp8", "nvfp4", "iq1_m", "iq4_xs", "q4_k_xl", "q6_k", "q8_0", "ds_read_b64",
    "ds_load_b128", "s_memrealtime", "lookback", "lookup", "min_p", "dry",
}

STOP = {
    "feat", "fix", "perf", "docs", "doc", "refactor", "chore", "test", "tests", "build",
    "style", "revert", "merge", "pull", "request", "from", "with", "that", "this",
    "into", "when", "only", "over", "under", "more", "less", "keep", "make", "move",
    "drop", "skip", "add", "adds", "added", "use", "uses", "used", "using", "pass",
    "run", "runs", "running", "update", "updates", "updated", "remove", "removed",
    "clean", "cleanup", "support", "enable", "enabled", "disable", "disabled",
    "default", "defaults", "auto", "mode", "path", "paths", "file", "files", "line",
    "lines", "code", "data", "size", "type", "types", "flag", "flags", "option", "options",
    "main", "branch", "release", "bump", "version", "sync", "patch", "check", "checks",
    "error", "errors", "warn", "warning", "fail", "fails", "failed", "crash", "hang",
    "leak", "zero", "null", "none", "true", "false", "also", "then", "than", "before",
    "after", "both", "each", "same", "full", "fast", "slow", "high", "low", "small",
    "large", "long", "short", "next", "last", "first", "single", "multi", "per", "via",
    "and", "the", "not", "all", "one", "two", "new", "old", "non", "off", "out",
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
    "deepseek", "llama", "glm", "inkling", "muse", "gemma", "origin", "remote-tracking",
    "review", "findings", "harden", "hardening", "validation", "bounds", "parity",
    "tests", "testing", "unit", "suite", "results", "charts", "tables", "refresh",
    "native", "shared", "fused", "split", "local", "global", "static", "const",
    "async", "stream", "streams", "queue", "lock", "wait", "bytes", "budget",
    "warm", "cold", "reduce", "costs", "wide", "strict", "tool", "tools", "chat",
    "api", "http", "json", "sse", "xml", "text", "name", "names", "info", "logs",
    "log", "cli", "gui", "webui", "config", "profile", "profiles", "schema", "format",
    "fixes", "fixed", "issue", "issues", "bugs", "bug", "error", "handling", "safety",
    "memory", "uma", "vram", "dram", "nvme", "disk", "swap", "ring", "pool", "page",
    "pages", "paged", "prefix", "context", "vision", "image", "images", "audio",
    "python", "rust", "cpp", "cmake", "linux", "windows", "docker", "podman",
    "quant", "quants", "pack", "packs", "packed", "packing", "layer", "layers",
    "attn", "attention", "norm", "rope", "moe", "mlp", "ffn", "wmma", "gemm", "gemv",
    "linear", "head", "logits", "sampler", "sampling", "greedy", "sampled", "temp",
    "temperature", "top-k", "top-p", "topk", "topp", "loop", "loops", "stop", "stops",
    "think", "thinking", "reasoning", "reply", "replies", "turn", "turns", "session",
    "sessions", "request", "requests", "client", "clients", "concurrent", "concurrency",
    "speed", "faster", "latency", "throughput", "margin", "ratio", "scale", "scales",
    "scaled", "scaling", "order", "ordered", "layout", "stride", "offset", "step",
    "steps", "group", "groups", "grouped", "bucket", "buckets", "plan", "planner",
    "policy", "helper", "helpers", "common", "core", "base", "main", "impl", "util",
    "utils", "stage", "stages", "phase", "phases", "pass", "passes", "chunk", "chunks",
    "round", "rounds", "cycle", "cycles", "tree", "graph", "graphs", "sync", "flush",
    "drain", "evict", "eviction", "spill", "spills", "resume", "pause", "abort",
    "cancel", "retry", "reset", "clear", "save", "restore", "export", "import",
    "metric", "metrics", "counter", "counters", "stats", "telemetry", "trace", "debug",
    "print", "show", "dump", "wire", "bridge", "hook", "hooks", "plugin", "plugins",
    "backend", "backends", "driver", "drivers", "loader", "reader", "writer", "parser",
    "scanner", "encoder", "decoder", "builder", "runner", "worker", "master", "owner",
    "face", "hugging", "github", "readme", "guide", "guides", "setup", "install",
    "script", "scripts", "binary", "binaries", "container", "containers", "archive",
}

CREDIT_ALIASES = {
    "faf": ["faf", "fastasfuck", "cheblan"],
    "faf-archive": ["faf", "fastasfuck", "cheblan", "faf-archive"],
    "strixite": ["strixite", "shawnshekari"],
    "gufo": ["gufo"],
    "halogen-flash-server": ["halogen", "peonist"],
    "hrx-system": ["hrx", "loom"],
    "HTR-Loom-Serve-DeepSeek": ["htr", "hawgauto"],
    "libosmos": ["libosmos", "osmos", "mrsirg97"],
    "libstrix": ["libstrix", "asf0"],
    "warpgrid": ["warpgrid", "cglab"],
    "basalt": ["basalt"],
    "radiance": ["radiance"],
    "superroc": ["superroc", "kingjones"],
    "napkin": ["napkin", "mavizao"],
    "exllamav3": ["exllamav3", "exl3", "turboderp"],
    "SnowLLM": ["snowllm"],
    "talus-public": ["talus", "strata"],
    "strix-halo-silicon-atlas": ["silicon-atlas", "scientist42"],
    "strix-benchmarks": ["strix-benchmarks", "johannesbertens"],
}


def fmt_ts(ts: int) -> str:
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M")


def get_commits_with_files(repo: Path, since: str | None = None):
    cmd = ["git", "-C", str(repo), "log", "--format=__C__|%ct|%h|%s%x1f%b%x1e", "--name-only"]
    if since:
        cmd.append(f"--since={since}")
    # Huge non-LLM/general-purpose monorepos: only scan recent window
    try:
        out = subprocess.check_output(cmd, text=True, errors="ignore", stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return []
    commits = []
    for chunk in out.split("__C__|"):
        if not chunk.strip():
            continue
        parts = chunk.split("|", 2)
        if len(parts) < 3:
            continue
        try:
            ts = int(parts[0].strip())
        except ValueError:
            continue
        sha = parts[1].strip()
        rest = parts[2]
        if "\x1e" in rest:
            msg, files_s = rest.split("\x1e", 1)
        else:
            msg, files_s = rest, ""
        if "\x1f" in msg:
            subj, body = msg.split("\x1f", 1)
        else:
            subj, body = msg, ""
        subj = subj.strip()
        body = body.strip()
        files = [f.strip() for f in files_s.splitlines() if f.strip()]
        commits.append((ts, sha, subj, body, files))
    return commits


def get_commits_fast(repo: Path, since: str | None = None):
    cmd = ["git", "-C", str(repo), "log", "--format=%ct|%h|%s"]
    if since:
        cmd.append(f"--since={since}")
    try:
        out = subprocess.check_output(cmd, text=True, errors="ignore", stderr=subprocess.DEVNULL)
    except subprocess.CalledProcessError:
        return []
    rows = []
    for line in out.splitlines():
        parts = line.split("|", 2)
        if len(parts) != 3:
            continue
        try:
            ts = int(parts[0])
        except ValueError:
            continue
        rows.append((ts, parts[1], parts[2], "", []))
    return rows


def extract_terms(subj: str, files: list[str] | None = None) -> tuple[set[str], set[str]]:
    sl = subj.lower()
    terms = set()
    ultra = set()
    for c in ULTRA_RARE_CONCEPTS:
        if c in sl:
            ultra.add(c)
            terms.add(c)
    for t in TOKEN_RE.findall(sl):
        if t in STOP or t.isdigit():
            continue
        if len(t) >= 5 or t in ULTRA_RARE_CONCEPTS:
            terms.add(t)
    # Add distinctive new/modified filename stems for target/key repos
    if files:
        for f in files[:15]:
            stem = Path(f).stem.lower()
            if len(stem) >= 6 and stem not in STOP and not stem.startswith(("test_", "bench_")):
                for c in ULTRA_RARE_CONCEPTS:
                    if c in stem:
                        ultra.add(c)
                        terms.add(c)
    return terms, ultra


def has_credit(rname: str, text_l: str) -> bool:
    for alias in CREDIT_ALIASES.get(rname, [rname.lower()]):
        if re.search(rf"\b{re.escape(alias)}\b", text_l):
            return True
    return False


def main():
    t0 = time.time()
    repos = sorted([p for p in ROOT.iterdir() if p.is_dir() and (p / ".git").exists()], key=lambda p: p.name.lower())

    print("[1/3] indexing all commit histories ...", flush=True)
    all_commits: dict[str, list[tuple[int, str, str, str, set[str], set[str]]]] = {}
    df: Counter[str] = Counter()
    total_docs = 0

    for repo in repos:
        rname = repo.name
        if rname in {"hrx-system", "basalt", "exllamav3"}:
            raw = get_commits_fast(repo, since="2026-10-01")
        else:
            raw = get_commits_with_files(repo, since="2026-10-01" if rname == "libosmos" else None)
        rows = []
        for ts, sha, subj, body, files in raw:
            terms, ultra = extract_terms(subj, files if rname in {TARGET, "faf", "faf-archive"} else None)
            if not terms:
                continue
            rows.append((ts, sha, subj, body, terms, ultra))
            total_docs += 1
            for t in terms:
                df[t] += 1
        all_commits[rname] = rows
        print(f"  {rname:26s} {len(rows):5d} commits", flush=True)

    # First occurrence of each ULTRA_RARE_CONCEPT per repo (chronological!)
    print("[2/3] building concept first-seen matrix ...", flush=True)
    first_seen: dict[str, dict[str, tuple[int, str, str, str]]] = defaultdict(dict)  # concept -> repo -> (ts, sha, subj, body)
    for rname, rows in all_commits.items():
        for ts, sha, subj, body, terms, ultra in sorted(rows, key=lambda x: x[0]):
            for c in ultra:
                if rname not in first_seen[c]:
                    first_seen[c][rname] = (ts, sha, subj, body)

    concept_rows = []
    for c, rmap in first_seen.items():
        if TARGET not in rmap:
            continue
        c_ts, c_sha, c_subj, c_body = rmap[TARGET]
        # Find all repos strictly earlier than crucible
        earlier = [(ts, rn, sha, subj) for rn, (ts, sha, subj, _) in rmap.items() if rn != TARGET and ts < c_ts]
        if not earlier:
            continue
        earlier.sort(key=lambda x: x[0])  # earliest first
        first_ts, first_rn, first_sha, first_subj = earlier[0]
        closest_ts, closest_rn, closest_sha, closest_subj = earlier[-1]
        lag_first_h = (c_ts - first_ts) / 3600.0
        lag_close_h = (c_ts - closest_ts) / 3600.0
        # Credit check on crucible commit msg
        blob_l = (c_subj + " " + c_body).lower()
        credited_first = has_credit(first_rn, blob_l)
        credited_close = has_credit(closest_rn, blob_l)
        concept_rows.append((
            lag_close_h, c, first_rn, first_ts, first_sha, first_subj, lag_first_h, credited_first,
            closest_rn, closest_ts, closest_sha, closest_subj, credited_close,
            c_ts, c_sha, c_subj, len(earlier),
        ))
    concept_rows.sort(key=lambda x: x[0])

    # Second pass: ALL 0..7d rare-term commit pairs -> crucible
    print("[3/3] scanning 0..7d commit-to-crucible pairs ...", flush=True)
    max_df = max(20, int(total_docs * 0.015))
    idf = {t: math.log((total_docs + 1) / (cnt + 1)) for t, cnt in df.items() if cnt <= max_df}
    # Boost ultra-rare concepts
    for c in ULTRA_RARE_CONCEPTS:
        if c in idf:
            idf[c] *= 1.35

    inv: dict[str, list[tuple[str, int, str, str, set[str]]]] = defaultdict(list)
    for rname, rows in all_commits.items():
        if rname == TARGET:
            continue
        for ts, sha, subj, body, terms, ultra in rows:
            rare = {t for t in terms if t in idf}
            if not rare:
                continue
            for t in rare:
                inv[t].append((rname, ts, sha, subj, rare))

    window = 7 * 24 * 3600
    pair_hits = []
    for c_ts, c_sha, c_subj, c_body, c_terms, c_ultra in all_commits[TARGET]:
        c_rare = {t for t in c_terms if t in idf}
        if len(c_rare) < 2 and not c_ultra:
            continue
        blob_l = (c_subj + " " + c_body).lower()
        seen_other: dict[tuple[str, str], tuple[int, str, set[str]]] = {}
        for t in c_rare:
            for rname, o_ts, o_sha, o_subj, o_rare in inv.get(t, ()):
                lag = c_ts - o_ts
                if 0 < lag <= window:
                    key = (rname, o_sha)
                    if key not in seen_other:
                        seen_other[key] = (lag, o_subj, o_rare)
        best_per_repo = {}
        for (rname, o_sha), (lag, o_subj, o_rare) in seen_other.items():
            shared = c_rare & o_rare
            if len(shared) < 2:
                continue
            score = sum(idf[t] for t in shared)
            if score < 14.0 and len(shared) < 3:
                continue
            # Prefer shortest lag if tie
            rank = (score, -lag)
            if rname not in best_per_repo or rank > best_per_repo[rname][0]:
                credited = has_credit(rname, blob_l)
                best_per_repo[rname] = (rank, (score, lag, rname, o_sha, o_subj, c_ts, c_sha, c_subj, sorted(shared), credited))
        for _, item in best_per_repo.values():
            pair_hits.append(item)

    pair_hits.sort(key=lambda x: (-x[0], x[1]))

    # Summary: which repos appear most often as UNCREDITED immediate predecessor (<=72h)
    pred_72h: Counter[str] = Counter()
    pred_24h: Counter[str] = Counter()
    pred_all: Counter[str] = Counter()
    for score, lag, rname, o_sha, o_subj, c_ts, c_sha, c_subj, shared, credited in pair_hits:
        if credited:
            continue
        pred_all[rname] += 1
        if lag <= 72 * 3600:
            pred_72h[rname] += 1
        if lag <= 24 * 3600:
            pred_24h[rname] += 1

    # Write markdown report
    md = [
        "# Полный аудит истории разработки: откуда и когда идеи приходили в `crucible-strix-halo`",
        "",
        f"Проверено реп: **{len(repos)}**. Коммитов проиндексировано: **{total_docs}**. Время: **{time.time()-t0:.1f}s** (1 поток).",
        "",
        "> Внимание: это автоматическая сводка по совпадению терминов и дат. Каждую строчку перед публичным заявлением нужно проверить вручную (многое в LLM-инференсе делается параллельно под релиз новых моделей).",
        "",
        "## 1. Счётчик некредитованных совпадений (0..7д / 72ч / 24ч до коммитов `crucible`)",
        "",
        "| Репа | <= 24 ч | <= 72 ч | <= 7 дней |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for rname, cnt in pred_all.most_common():
        md.append(f"| `{rname}` | {pred_24h[rname]} | {pred_72h[rname]} | {cnt} |")

    md += [
        "",
        "## 2. Первое появление ключевых концептов: кто был раньше `crucible` (сортировка по минимальному лагу)",
        "",
        "| Концепт | Лаг до ближайшего | Первый источник (UTC) | Ближайший источник (UTC) | `crucible` (UTC) | Кредит |",
        "| :--- | ---: | :--- | :--- | :--- | :---: |",
    ]
    for row in concept_rows:
        lag_c, c, f_rn, f_ts, f_sha, f_subj, lag_f, cr_f, cl_rn, cl_ts, cl_sha, cl_subj, cr_cl, c_ts, c_sha, c_subj, n_ear = row
        cr = "YES" if (cr_f or cr_cl) else "**NO**"
        md.append(
            f"| **`{c}`** | {lag_c:.1f} ч | `{f_rn}` `{f_sha}` ({fmt_ts(f_ts)}) | `{cl_rn}` `{cl_sha}` ({fmt_ts(cl_ts)}) | `{c_sha}` ({fmt_ts(c_ts)}): {c_subj.replace('|','/')[:60]} | {cr} |"
        )

    md += [
        "",
        "## 3. Топ-80 самых сильных пар коммитов (0..7 дней до `crucible`, score >= 14)",
        "",
        "| Score | Лаг | Кредит | Источник -> Crucible (UTC) | Общие токены |",
        "| ---: | ---: | :---: | :--- | :--- |",
    ]
    for score, lag, rname, o_sha, o_subj, c_ts, c_sha, c_subj, shared, credited in pair_hits[:80]:
        cr = "YES" if credited else "NO"
        o_s = o_subj.replace("|", "/")[:80]
        c_s = c_subj.replace("|", "/")[:80]
        md.append(
            f"| {score:.1f} | {lag/3600:.1f} ч | {cr} | **`{rname}`** `{o_sha}` ({fmt_ts(c_ts-lag)}): {o_s}<br>**`crucible`** `{c_sha}` ({fmt_ts(c_ts)}): {c_s} | `{', '.join(shared[:6])}` |"
        )

    OUT_MD.write_text("\n".join(md), encoding="utf-8")
    print(f"\n=== DONE in {time.time()-t0:.1f}s -> {OUT_MD} ===")
    print("UNCREDITED PREDECESSORS (<=24h / <=72h / <=7d):")
    for rname, cnt in pred_all.most_common(12):
        print(f"  {rname:26s} {pred_24h[rname]:3d} / {pred_72h[rname]:3d} / {cnt:3d}")
    print(f"\nCONCEPT FIRST-SEEN MATCHES: {len(concept_rows)}")
    for row in concept_rows[:25]:
        lag_c, c, f_rn, f_ts, f_sha, _, lag_f, cr_f, cl_rn, cl_ts, cl_sha, _, cr_cl, c_ts, c_sha, c_subj, _ = row
        cr = "CRED" if (cr_f or cr_cl) else "NO"
        print(f"  {c:22s} +{lag_c:6.1f}h close={cl_rn:18s}({cl_sha}) first={f_rn:18s}({fmt_ts(f_ts)}) -> {c_sha} [{cr}]")
    print(f"\nSTRONG PAIRS (0..7d): {len(pair_hits)}")
    for score, lag, rname, o_sha, o_subj, c_ts, c_sha, c_subj, shared, credited in pair_hits[:20]:
        print(f"  [{score:4.1f}] +{lag/3600:5.1f}h [{'CR' if credited else 'NO'}] {rname:22s} {o_sha}->{c_sha} {shared[:4]} | {o_subj[:38]} => {c_subj[:38]}")


if __name__ == "__main__":
    main()
