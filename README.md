# Audit of `jaedync/crucible-strix-halo` (pinned at `bcf7909`)

Snapshot date: **2026-12-31** (all commit dates in UTC, verified via GitHub API and local non-shallow git clones).
- `jaedync/crucible-strix-halo`: **`bcf7909ff348e0cee5d932cd42525b8451c3b671`** (`main`, `Apache-2.0`, `2026-12-30T21:54:44Z`, PR #692; earlier local inspection at `306c40b`).
- `Cheblan/faf`: `0292bd3` (`origin/main`, `AGPL-3.0`, latest release tag `2.3.2` / `30dc99e`).
- Saved PR snapshots, source files, and SHA-256 digests: [`receipts/`](receipts/) ([`SHA256SUMS`](receipts/SHA256SUMS)).
- Archived public Discord screenshots and SHA-256 digests: [`screenshots/`](screenshots/) ([`SHA256SUMS`](screenshots/SHA256SUMS)).

This repository archives **only verifiable engineering receipts**: UTC commit timelines, file/line references, PR bodies, default-precision analysis, rival scoreboard checks, and a 20-repo (31,126-commit) similarity/history scan plus a Halogen 0.27.0 `gfx1151` binary check.

---

## Resolution / Epilogue (`2026-12-31 01:07-13:19 UTC`)

**UPD:** Following the public Discord callout and archived receipts below, `jaedync/crucible-strix-halo` cleaned up all three core items within ~35 minutes, then merged 16 more PRs (`#700..#715`, ~1.3 PR/h; live `main` HEAD: **`ead990cb`** at `2026-12-31T13:19:35Z`):

1. **PR #698 [MERGED `8ddb28ac`, `2026-12-31T01:11:27Z`, [`receipts/crucible_pr698.json`](receipts/crucible_pr698.json)]**: reverted PR #672 (`Split-RaBitQ`) completely (all 46 added/modified files). The PR body still frames the code as derived from three arXiv papers without reading `Cheblan/faf` source code, while admitting the worker brief used `Cheblan/faf`'s benchmark bar, coined name (`Split-RaBitQ`), and design parameters (`z = 8.5`, nested 1-bit/2-bit planes, 3-round 512-point FWHT) from `Cheblan/faf` PR #93/#98/#100 (`docs/SPLIT_RABITQ.md`) without credit, and states: *"Credit belongs to `Cheblan/faf` for the Split-RaBitQ design, naming, and tail-audit methodology."*
2. **PR #697 [MERGED `c9806a37`, `2026-12-31T01:07:08Z`, [`receipts/crucible_pr697.json`](receipts/crucible_pr697.json)]**: published the Dec 25 `faf_3f0a8a1_strip_n_guard.patch` ([`receipts/faf_3f0a8a1_strip_n_guard.patch`](receipts/faf_3f0a8a1_strip_n_guard.patch)), credited `@yukij3` and `Cheblan/faf#29`, recorded both unmodified (`7b5e114a`) and patched (`9385d9ca`) binary digests, and updated `tools/rival/README.md`, `docs/QUALITY.md`, `docs/BENCHMARKS.md`, and `docs/RIVALS.md` to disclose that OpenAI `logprobs` disables default `CRUCIBLE_HEAD_SCREEN=auto` (`Q2`).
3. **PR #699 [MERGED `41554025`, `2026-12-31T01:18:57Z`, [`receipts/crucible_pr699.json`](receipts/crucible_pr699.json)]**: after a 545-commit provenance audit (`#94..#696`), added upstream credits across `docs/THIRD_PARTY.md`, `NOTICE`, and `third_party/README.md` for 25+ permissive projects (including `gufo-org/gufo`, `sglang`, `vllm`, `flashinfer`, `Mooncake`, `flash-attention`, `triton`, `modular`, `llama.cpp`, `unsloth`, `TensorFold`, `strix-halo-silicon-atlas`, `z-lab/dflash`, `ROCmKernelWiki`, `Pillow`, and `xgrammar`), plus a formal clean-room/attribution policy in `CONTRIBUTING.md`. *(Neither `Halogen` nor `powderluv/plasm` appeared in that sweep.)*
4. **PR #705 [MERGED `6173c99a`, `2026-12-31T04:18:20Z`, [`receipts/crucible_pr705.json`](receipts/crucible_pr705.json)]**: added CI rule `copyleft-or-proprietary-ref` in `tools/ci/hygiene_scan.py:131-144` ([saved rules](receipts/crucible_hygiene_scan_6173c99a_rules.py)) blocking references to `Cheblan`, `Cheblan/faf`, `faf-archive`, `peonist-ai`, and `halogen-flash-server` across all tracked files except the allowlisted benchmark/repro files in `tools/ci/hygiene_allow.toml:112-130` ([saved allowlist](receipts/crucible_hygiene_allow_6173c99a_copyleft.toml)), plus removed 39 internal tracker tags across 15 files (`W2-20..W19-20`, `abs-2/5/7 Rank 1/2/3`). Note: **other real copyleft Strix Halo repos (`strixite`, `AGPL-3.0`; `libstrix`, `GPL-3.0`) are absent from the rule**, and `tests/test_hygiene_ci.py` dynamically splits `"Cheb" + "lan"`, `"peonist-" + "ai"`, and `"halogen-" + "flash-server"` to avoid tripping its own regex.
5. **Post-`#699` precision / credit status (checked live `2027-01-01T03:06Z`, `#650..#733`):** zero `rabitq` hits remain in `main`; `docs/THIRD_PARTY.md` still has `0` real references to `powderluv/plasm`, `Halogen`, `Cheblan`, or `faf` *(the sole substring match for `faf` is inside a SHA-256 hex digest)*; `NOTICE` now includes `ExLlamaV3`, `XGrammar`, `Pillow`, and `Gufo` (`0` hits for `Halogen`, `faf`, `Cheblan`, `plasm`). *(Superseded for `powderluv/plasm`, `Panel16`, `Cheblan`/`faf`, and `#705` by PR `#751` below.)*
6. **PR #751 [MERGED `31268090`, `2027-01-01T16:21:44Z`, [`receipts/crucible_pr751.json`](receipts/crucible_pr751.json)]:**
   - **Credited `powderluv/plasm` (MIT, `350891b`, `2026-12-08`)** in `docs/THIRD_PARTY.md` for informing the main-model 2-bit `lm_head` screen (`engine/exl3/head_screen.h`, `v0.44.28`), distinguishing it from Crucible's earlier MTP 2-bit draft head (`v0.32.0`, `2026-11-03`).
   - **Credited `Panel16` and reinstated that timeline item:** credited `@TheBeaninator` (`outsider` on Discord, `strixflerp`, `2026-12-04`) for the `Panel16` weight layout (alongside `#13`) and `@Cheblan` (`sh1roi_` on Discord, `Cheblan/faf`, `2026-12-06`) for suggesting load-time packing in `Panel16`, explicitly stating both Discord `#llms` messages *"came before the load-time weight packing and the panel prefill kernels for NemoChonk in v0.46.0 (`engine/model/nemochonk/kernels/panel.h`)."*
   - **Replaced `#705`'s `copyleft-or-proprietary-ref` CI rule** (which blocked naming `Cheblan`, `faf-archive`, `peonist-ai`, and `halogen-flash-server`, blocking credits to them as well) with `copyleft-license-header` (matching SPDX / GNU GPL / LGPL / AGPL license headers and text instead of project names), and added an idea-attribution rule to `CONTRIBUTING.md`.
   - **Still open after `#751` (checked on `31268090`):** `Halogen` / `peonist-ai` still has `0` mentions in `docs/THIRD_PARTY.md` and `NOTICE` (`NOTICE` also still has `0` hits for `plasm`, `Panel16`, `Cheblan`, `faf`), and default `CRUCIBLE_EXACT=0` accuracy shortcuts / no-fallback Q2 `head_screen` are unchanged.

### Automated PR Factory Audit (`#650..#733`, `2026-12-29 21:27 UTC` to `2027-01-01 03:06 UTC`)
All **78 PRs** in that window (`69` by `jaedync`, `8` by `rvben`, `1` by `giBiLatoR`) were inspected via GitHub API:
- **Cadence:** `jaedync` merged **`69` PRs in `53.6h` (`~1.29 PR/h`, continuously through New Year's Eve)** with a median open-to-merge time of **`10m 18s`** (`48/69` merged in `<= 12m`; fastest: **`#660` `1m 38s`**, **`#651` `1m 40s`**, **`#732` `2m 05s`**, **`#653` `2m 07s`**). `61/69` cite internal `"Cold review"` / `"Cold R2"`. Human contributors (`rvben`, `giBiLatoR`) ranged from `9m` to `332m`.
- **Pre-`#699` vs Post-`#699` attribution cliff:**
  - Across the **47 PRs before `#699` (`#650..#696`)**: **`0`** mentions of `gufo`, **`0`** of `vllm`, **`0`** of `sglang`.
  - Across the **22 PRs after `#699` (`#700..#733`)**: `## Upstream Permissive References` suddenly appears across **`#702`** (`gufo-org/gufo` `#2426`/`#2429`, `vllm-project/vllm` `#69294`, 3 arXiv), **`#703`** (`python-pillow/Pillow`, `sgl-project/sglang` `#11688`), **`#704`** (`vllm-project/vllm`, `gufo-org/gufo` `#71`), **`#710`** (`gufo-org/gufo`, `vllm-project/vllm`), and **`#722`** (`gufo-org/gufo`, `Dao-AILab/flash-attention`).
  - `Halogen` / `peonist-ai` / `powderluv/plasm`: **`0` mentions across all 78 PRs**.
- **Notable individual PRs:**
  - **`#660` (`1m 38s`):** raised `POLICY_DEFAULTS["qwen4"]["mean"]` from `0.125` to **`0.160`** (`+28%`) alongside FP32 router-cohort selection, then passed live validation at `mean KL 0.141809 <= 0.160` (which would have failed the prior `0.125` threshold).
  - **`#695` (`2026-12-31 00:01 UTC`, ~1h before `#699`):** left **17 internal tracker IDs** directly in the PR body (`W10-04`, `W10-01`, `W10-02`, `W5-21`, `W19-20`, `W16-29`, `W14-09`, `W13-24`, `W13-25`, `W14-08`, `W19-28`, `W10-39`, `W19-30`, `W6-46`, `W10-30`, `W13-32`, `W5-20`).
  - **`#708` (`11m 08s`):** Quint/TLC verification found **6 storage durability/count defects** in `state_disk` / `state_siblings`, including `F2` (silently dropping writes when the ledger lock is busy without returning an I/O error) and `F6` (a Day 1 midnight flush clearing Day 2 pending bytes).
  - **`#732` (`2m 05s`, `2027-01-01 03:00 UTC`):** merged a full offline streaming `MXFP4-to-EXL3` converter in 2 minutes on New Year's morning.

Everything below is preserved unchanged as the historical record at `bcf7909` (plus PR #693 at `e3759b93`, the `bb5ad9d2` default-precision audit in §4.B, and the `2026-12-31` fact-check updates in §2.2-2.3).

---

## 1. Main Incident: `Subspace-Deflated Split-RaBitQ` (4h 41m, zero attribution)

### Timeline (UTC)

| Date / time (UTC) | Repository | Commit / PR | Details |
| :--- | :--- | :--- | :--- |
| `2026-11-27 07:59` | `Cheblan/faf-archive` | `b64923e` (PR #10 `f0a6077`, default in `1.3.0` `a588853`) | Two-Stage Act-PCA `lm_head_2s` / `draft_head_2s` with exact Q8 rescore and fallback |
| `2026-12-15 06:32` | `jaedync/crucible-strix-halo` | `fe67437a` (PR #94 / `v0.44.28`) | Crucible ships its own `head_screen`: fixed Q2 `top-32` (560 tokens) / `top-64` (99.92% top-20 recall), no fallback, disabled under `logprobs` (**17d 22h 33m after `b64923e`**) |
| `2026-12-22 20:35` | `Cheblan/faf-archive` | `8455227` | Upgrades Act-PCA to SPCA v3 `R=1024` with adaptive guards |
| `2026-12-29 19:33` | `Cheblan/faf` | `3ee9138` (**PR #93**) | *Replace `lm_head_2s` with Subspace-Deflated Split-RaBitQ verify head* (`z = 8.5`, `~2^-52`, Act-PCA subspace deflation, nested Stage 0/2, exact Q8 rescore + full-Q8 fallback) |
| `2026-12-30 05:25` | `Cheblan/faf` | `45f4ed7` (**PR #98**) | by `@abliter8-ai` (`feat/rabitq-tail-audit`): 3-Halo parallel `3.256T` pairs/stage (`6.512T` total stage evals) tail audit |
| `2026-12-30 08:20` | `Cheblan/faf` | `92ebaf2` (**PR #100**) | **`docs/SPLIT_RABITQ.md`**: full technical writeup, `gfx1151` pipeline, and audit data |
| `2026-12-30 09:50` | `jaedync/crucible-strix-halo` | `05fc700c` (**PR #672**, 1st commit) | **`feat: screen sampled EXL3 and Nano decode with split RaBitQ`** (**1h 30m 16s after `docs/SPLIT_RABITQ.md`**) |
| `2026-12-30 13:01` | `jaedync/crucible-strix-halo` | `dc8bf17` (**PR #672**, merged) | **`feat(head-screen): add clean-room subspace-deflated Split-RaBitQ for sampled decode`** (**4h 41m 18s after `docs/SPLIT_RABITQ.md`**, 6 commits, `+2470 / -72`, 46 files, **0 GitHub comments / 0 GitHub reviews**) |

### What matches (and what does NOT: docs/spec read, `.hip` source not copied)
In PR #672 (`dc8bf17`, saved in [`receipts/crucible_pr672.json`](receipts/crucible_pr672.json)) and `engine/exl3/rabitq_policy.h`:
- Exact coined combination name: **`Subspace-Deflated Split-RaBitQ`** *(note: base prefix-code "Split-RaBitQ" originates in `arXiv:2610.02652`, *RaBitQ-SSD*; `faf` coined the *Subspace-Deflated* LM-head combination with Act-PCA, `z=8.5`, 3-round FWHT-512, and 6.512T tail audit)*
- Threshold constant: **`kZ = 8.5f`** (`engine/exl3/rabitq_policy.h:11`)
- Ranks **`64` / `128`** (`bench/rabitq_pca.py`), matching `faf#98` (`M5: 64`, `Q4: 128`, `Q3.8: 64`)
- **FP64 orthonormal activation-PCA subspace deflation** (instead of a single mean vector)
- **3-round orthogonal 512-point FWHT rotation** (`0.04419417382415922f = 1/sqrt(512)`)
- **Nested 1-bit Stage 0 / 2-bit Stage 2 residual bounds** *(note: `LaunchStage0` in `rabitq_gpu.h` always sets `Words = v.dim / 32` — **no actual `P < K` split prefix is implemented**)*
- **Exact same 7 audit criterion identifiers in the same order** (`bench/rabitq/audit.h:82`): `{"argmax", "top20", "top40", "top64", "minp005", "minp05", "topp95"}` (matching `faf#98`)
- **Standalone tail audit harness** (`bench/rabitq/`, `bench/rabitq_pca.py`): calibrated on **12 synthetic toy prompts** (*"Describe an eclipse from the perspective of a sailor"*, *"Schreibe eine Anleitung für einen Papierflieger"*) and evaluated on **6 prompts** (`18` total; *heap sort*, *lake vs river*, etc.) — `196,018,176` logits vs `6.512T` total stage evals in `faf` PR #98
- Exact Stage 3 rescore + full-head fallback

**Code-level check (`faf/kernels/rabitq_head.{hpp,hip}` vs `crucible` PR `#672`):** there is **no evidence the agents read `faf`'s `.hpp`/`.hip` source code** — every internal implementation choice diverges:

| Implementation detail | `Cheblan/faf` source | `crucible` PR `#672` |
| :--- | :--- | :--- |
| Rotation sign hash | `splitmix32` (`0xbf58476d...`, `0x94d049bb...`) | 32-bit Murmur3-style finalizer (`0x7b91dd31u`, `0x7feb352du`, `0x846ca68bu`) |
| FWHT-512 inter-block perm | `(b + (i & 31)) % nb` | band transpose `(j % bands) * 512 + j / bands` |
| Query bit-planes | `x_bits = 6` | `8` planes (`b < 8`, two's-complement `-128`) |
| PCA & deflation | MGS + `sub_lo` (`224` hits), `c_sub`, `use_col_scale` | `np.linalg.svd(float64)`, `0` hits for `sub_lo`/`c_sub`/`use_col_scale` |
| Internal names / constants | `kSeedMaxRows`, `seed_clamp_k`, `s3_blocks`, `meta2`, `u_miss`, `surv0`/`surv2`, `0x5241424954513132`, `2e-5` | **`0`** hits across all 46 files |
| `Bound` rounding slack | `slack_scale` / `2e-5` | `.00005f` + Pythagoras `(dim - 1) * err * err` |
| PCA cache magic | no `RABITQ01` | `RABITQ01` |
| Split prefix `P < K` | implemented | omitted (`Words = v.dim / 32`) |
| `0.996f` 4-level threshold | standard Lloyd–Max (`0.9957`, also in `faf`) | standard Lloyd–Max (`0.9957`, not a copy fingerprint) |

*(Side notes from PR inspection: commit `4de19f0c` adjusted CI timings and the Nano line budget to fit `#672`; PR `#698` [`6ae8b59d`, `-2493 / +95`, merged in `9m 13s`] had **0 GitHub comments / 0 reviews** and manually preserved `#689` in `engine/serve/batch_session_decode.h`.)*

### Attribution in PR #672
- PR #672 body literally cites: `derived from arXiv:2405.12497, arXiv:2409.09913, and arXiv:2610.02652`.
- **Zero mentions** of `arxiv`, `rabitq_ssd`, `lloyd`, `Cheblan`, `faf`, or `gufo` anywhere in the **code** of all 46 files in PR #672 — the 3 arXiv citations exist only in the PR body.
- `NOTICE` on `bcf7909` ([`receipts/crucible_NOTICE_bcf7909.txt`](receipts/crucible_NOTICE_bcf7909.txt)) credits **`ExLlamaV3`**, **`XGrammar`**, **`PicoJSON`**, and **`DLPack`** *(earlier revision of this README mistakenly wrote "only `ExLlamaV3`")*.

### Current state of `v2:<PCA file>` in Crucible
- Single-row EXL3 and Nano decode only (`engine/switches.h:64`, no batching/multi-slot).
- Requires a manual external `v2:<PCA file>` with no bundled cache or auto-generation.
- Not enabled by default.

---

## 2. Full Timeline Pattern (`faf-archive` / `faf` -> `crucible-strix-halo`)

| Feature | `faf-archive` / `faf` (earlier) | `crucible-strix-halo` (later) | Lag | Credit to `faf` |
| :--- | :--- | :--- | :---: | :---: |
| **Two-Stage Act-PCA `lm_head`** (`draft2s`/`lm2s`) | `2026-11-27 07:59 UTC` (`b64923e`, PR #10 `f0a6077`) | `2026-12-15 06:32 UTC` (`fe67437a`, Q2 `head_screen`, distinct non-PCA algo; see §2.3) / `2026-12-30` (PR #672) | 17d 22h / 33d | 0 |
| **`Panel16` / load-time panel packing** (`nemochonk/kernels/panel.h`) | `2026-12-04` (`@TheBeaninator` / `strixflerp`, layout) · `2026-12-05 / 12-06` (`faf-archive` PR #22/#23, `@Cheblan` Discord `12-06`, load-time packing) | `2026-12-17` (`v0.46.0`, `engine/model/nemochonk/kernels/panel.h`) | 11–13 days | 0 → **credited `2027-01-01` in PR `#751` (`31268090`)** *(originally withdrawn `12-31` because literal `"Panel16"` had 0 hits and `DensePrefill` predated `#112`; reinstated after `#751` credited both messages)* |
| **`KvPagePool`** (different designs: static slab vs dynamic segments) | `2026-12-10 08:14 UTC` (`faf-archive` `965a68f`) | `2026-12-18 22:03 UTC` (`e2fb9ab8`, PR #151) | 8.6 days | 0 |
| **Mid-prefill recurrent / GDN checkpoints** | `2026-12-10 11:27 UTC` (`faf-archive` PR #57, #58) | `2026-12-24 00:12 UTC` (`0e82cb1`, PR #362, from user issue **#347** by `raidzx`) | 14 days | 0 *(excluded from accusations: user feature request)* |
| **Exact periodic `tool-loop-guard` + `thinking-loop-guard`** | `2026-12-22 13:02-15:48 UTC` (`faf-archive` PR #158) | `2026-12-24` (`v0.57.0`) and `2026-12-27` (PR #490, from user issue **#481** by `raidzx`) | 2-5 days | 0 *(excluded from accusations: user feature request)* |
| **Four-site `strip_n` guard alignment (NemoChonk HT4)** | `2026-12-25 14:46 UTC` (`1b13104`), merged `14:59:32 UTC` (`0439c0d`, `Cheblan/faf#29` by `yukij3`) | `2026-12-26 00:37:49 UTC` (PR #441 `d277f81`, `tools/rival/README.md:49`) | **9h 38m** | 0 (diff unpublished) |
| **SVG README + brand banner** | `2026-12-28 06:29:32 UTC` (`7cc4ea8`, `docs/faf-hero.svg`) | `2026-12-28 15:42:07 UTC` (`874525f`, PR #569, `crucible-banner-{dark,light}.svg`) | **9h 12m** | 0 *(minor)* |
| **`Subspace-Deflated Split-RaBitQ`** | `2026-12-29 19:33` (PR #93), `12-30 05:25` (PR #98), `12-30 08:20` (PR #100) | `2026-12-30 09:50` (`05fc700c`), merged `13:01 UTC` (`dc8bf17`, PR #672) | **1h 30m** (1st commit) / **4h 41m** (merge) | 0 |

Outside `tools/rival/`, `HEAD` contains zero references to `faf` or `yukij`.

### 2.1 `yukij3`: `strip_n` four-site fix (`faf#29` -> `crucible#441`, 9h 38m)
- `Cheblan/faf#29` ([`receipts/faf_pr29.json`](receipts/faf_pr29.json)): commit `1b13104` (`2026-12-25 14:46:01 UTC`), merged `0439c0d` (`14:59:32 UTC`). Explicitly credits Crucible at the bottom of the PR.
- `jaedync/crucible-strix-halo#441` ([`receipts/crucible_pr441.json`](receipts/crucible_pr441.json)): merged **`2026-12-26 00:37:49 UTC`** (**9h 38m 17s later**).
- `tools/rival/README.md:49` ([`receipts/crucible_tools_rival_README_bcf7909.md`](receipts/crucible_tools_rival_README_bcf7909.md)):
  > `FAF used the upstream binary for stage 1 and the four-site strip_n guard alignment for later stages and KLD.`
- `tools/rival/` contains **zero `.patch` files**, no diff against pinned `3f0a8a1`, and no link to `Cheblan/faf#29`.

### 2.2 20-Repo Audit (31,126 commits) and Halogen 0.27.0 Binary RE
Two single-threaded scripts ran across 20 non-shallow clones (`audit_similarity.py` -> [`SIMILARITY_REPORT.md`](SIMILARITY_REPORT.md) / [`SIMILARITY_REPORT_FAF.md`](SIMILARITY_REPORT_FAF.md); `audit_full_history.py` -> [`FULL_HISTORY_AUDIT.md`](FULL_HISTORY_AUDIT.md)):
- **Code/constant scan:** **zero verbatim multi-line code clones** across 19 repos (all 36 `>=3`-line hits are boilerplate like `HIP_CHECK`, `case 1:`, `for` loops, and 2D RoPE). Control pass on `faf`: 0 rare hex constants, 9 boilerplate hits.
- **Attribution across 706 `crucible` commits:** `NOTICE` at `bcf7909` lists `ExLlamaV3`, `XGrammar`, `PicoJSON`, and `DLPack`; commit messages mention other engines only **once** (`b2290a1f`, noting Gufo `0.22.0` was miscompiled and Halogen was unaffected). Zero mentions in `HEAD` (outside `tools/rival/`) of `faf`, `cheblan`, `yukij`, `libosmos`, `warpgrid`, `basalt`, `HTR-Loom`, `mrsirg97`, `dpolistwm`, or `hstolte`.
- **#1 timeline match across 31,126 commits (`score = 34.4`):** `faf 03a5147` / PR #100 -> `crucible dc8bf176` (`subspace-deflated`, `split-rabitq`, `rabitq`).
- **Halogen 0.27.0 `gfx1151` binary check (`ghcr.io/peonist-ai/halogen-flash-server:0.27.0`, RE expressly permitted by Halogen `LICENSE.md:63-67`):** extracted all 15 embedded `EM_AMDGPU` ELFs (`2,749` exported symbols, `331` unique kernel names, `760,210` `u32`, `1,547,499` `u64`):
  - **0 / 331** kernel-name matches in `crucible` (and `0 / 331` in `faf`).
  - **0** 64-bit rare magic constant matches (`384` checked from `crucible`).
  - Only **3** 32-bit matches, all standard silicon/EXL3 constants: `0x03020100` (`v_perm_b32`), `0x31004000` (`gfx1151` buffer descriptor word3, also in `faf`), `0x83dcd12d` (`EXL3 mul1` from `ExLlamaV3`, also in `faf` and `exllamav3`).
  - **0 / 96** distinctive `.rodata` string matches. No `rabit` or `head_screen` kernels exist in Halogen.
  - **Uncredited feature/name adoptions from Halogen docs:** `answer_room` (`halogen 0.11.0`, `2026-09-15` -> `crucible ff7f6551`, `2026-10-15`, `docs/THINKING_GUARDS.md:102`), `tool_call_from_reasoning` (`halogen 0.13.4`, `2026-09-22` -> `crucible 636e324b`, `2026-11-22`, `docs/SERVER.md:486`), and `--end-of-turn-guard` (from issue #6, *"as in Halogen"*). Zero Halogen credits in those docs.
- **Medium signal (caveat: not ironclad):** `libosmos 903a4d53` (`2026-12-26 17:20 UTC`) -> `crucible d64cd514` (`2026-12-28 17:08 UTC`, +47.8h, PR #571, zero credit): both map Claude Code `tool_reference` blocks on `/v1/messages` to `"Tool loaded: <NAME>"` joined by `\n` (both tests use `WebFetch` and `context_management`). Caveat: standard Claude Code shape and obvious phrasing.
- **Ruled out as noise / distinct implementations (verified via `git show`):**
  - `HTR-Loom-Serve-DeepSeek` (`90fa0ab`/`3a3d60e`) and `basalt` (`37ad2d995`) -> `crucible 1de4944e` (`DSpark Markov`): distinct implementations.
  - `halogen-flash-server 2be4932` -> `crucible faf25ae7` (`LoRA`): Loom program LoRA vs PEFT LoRA (publicly announced by `Cheblan` earlier).
  - `warpgrid 7aa7697` -> `crucible 386e49e0` (`ATEM`): Muse-Glimmer's native XML tool format.
  - `warpgrid 31f0303` -> `crucible f5745cd5` (`/v1/messages`): API already existed; `f5745cd5` is a Quint formal test.
  - `warpgrid b05d613` -> `crucible 8bb0d27d` (`dedup + DFlash2`): NVFP4 dedup on `gfx1151` vs Python `TorchSpec v2` trainer.
  - `HeadScreenStats`: `crucible fe67437a` (`2026-12-15 06:32 UTC`) predated `warpgrid d7d2a00` (`17:59 UTC`) by 11.5h.
  - `PACKED_X`: present in `crucible`'s initial public commit (`ff7f6551`, `2026-10-15`).
  - `mid-prefill checkpoints` (PR #362) and `tool-loop circuit breaker` (PR #490): user feature requests `#347` and `#481` by `raidzx` in `crucible-strix-halo`.
  - `Panel16` / `panel.h` (NemoChonk load-time panel packing): literal `"Panel16"` had **0 hits** in `crucible-strix-halo` and `DensePrefill` predated `#112` (`199a5ec0`, `2026-12-07`), so this row was initially withdrawn on `2026-12-31` — **reinstated `2027-01-02` after PR `#751` (`31268090`)** explicitly credited `@TheBeaninator` (`2026-12-04`, `Panel16` layout) and `@Cheblan` (`2026-12-06`, load-time `Panel16` packing) as preceding `engine/model/nemochonk/kernels/panel.h` in `v0.46.0`.
  - `head_screen` v1 (`a69ac21a`, `2026-12-14T23:08:43Z`, PR #94): distinct non-PCA algorithm (GPU load-time 2-bit quantization of EXL3 Hadamard tiles, `~62 ms`); separate from the reverted `PR #672` Act-PCA `Split-RaBitQ`. *(MIT upstream `powderluv/plasm` was absent from `#94` and `#699`, then **credited in PR `#751` (`31268090`, `2027-01-01`)**.)*
  - `Hy4.1-flash DFly2`, `Muse-Glimmer-1.5-30B`, `DeepSeek-V4.1-Flash-1214`, `DFlash2`, `abliteration`: parallel model-launch work.

### 2.3 Public Discord Context
- **`2026-12-19 23:43` (awareness of `faf` and `AGPL-3.0`):**
  > *"We'd just want to make sure to keep things above-board Apache 2.0, so a clean PR without AGPL-3.0 code is good! I know `engine/model/nemochonk/kernels/act_radix.inc` cites `faf`, which is AGPL, and that can get a little messy if merged exactly"*
  - `act_radix.inc` has 0 commits in `crucible-strix-halo` (he was reviewing an external PR/branch). Confirms he knew `Cheblan/faf` and tracked the `AGPL-3.0` vs `Apache-2.0` boundary 10 days before PR #672.
- **`2026-12-18 22:28`:** *"Definitely grab it and steal it for faf, it's all open source!"* (about `PACKED_X`, `NB=2`, `BM=32`). Notable double standard relative to zero attribution on PR #441/#569/#672; also why this audit focuses on attribution and missing benchmark diffs rather than ownership of ideas.
- **`2026-10-20/21/23` and `2026-12-18 21:50`:** openly thanked `Gufo` and `Halogen` early on, contrasting with zero credits to `faf` in December.
- **`2026-12-23 11:08`:** *"the software factory has been factory-ing them kernels hard"* ([screenshot](screenshots/2026-12-23_jaedyn_software_factory.jpg)).
- **`2026-12-26 08:49` (`v0.58.2`):** announcement linking `tools/rival` ([screenshot](screenshots/2026-12-26_jaedyn_v0582_rival_bench.jpg)) and `Cheblan`'s `10:50 AM` critique ([screenshot](screenshots/2026-12-26_cheblan_v0582_kld_critique.png)).
- **`2026-12-26` (reply to `10:50 AM` critique):** *"The top-20 is just an artifact of standard openai api restriction, and unfortunately we don't have a BF16 teacher to go off of since NemoChonk Nano is only mxfp8."* Directly contradicted by `engine/exl3/head_screen.h:3` (OpenAI `logprobs` disables the default Q2 `head_screen`), and dequantizing `MXFP8` body to `BF16` (with native `MXFP4` experts) is how `faf` builds its teacher.
- **`2026-10-22 20:59`:** *"The main difference is exactness."*
- **`2026-12-20 00:12`:** confirmed testing runs on a single 128 GB Strix Halo with `Neon`/`Astra` writing kernels.
- **`2026-12-18 23:28` and `23:44`:** `Cheblan` thanked him publicly for a verbal chat hint (*"thanks for the single-launch GDP scan pointer, a tiled variant saved us ~700 MiB of scratch!"*); `Jaedyn` posted `v0.46.8` vs `CRUCIBLE_EXACT=1` 16K runtime drift (`0.0256 nats`, see §4.B) and explicitly cited `tiled FP8 DSA indexing`.
- **`2026-12-31 03:22 / 03:56 +07` (opening Discord callout before Jaedyn's reply: [PR #672](screenshots/2026-12-31_cheblan_callout_pr672.jpg), [timeline](screenshots/2026-12-31_cheblan_callout_timeline.jpg)):**
  - *Correction note for transparency:* three items shown in the `03:56` timeline message (`Panel16`, `mid-prefill GDN checkpoints`, and `tool-loop-guard` / `thinking-loop-guard`) were later withdrawn or excluded in §2 after verifying `crucible-strix-halo` git history and user feature requests `#347` and `#481` *(note: `Panel16` was later reinstated on `2027-01-02` after PR `#751` credited it — see §2)*.
- **`2026-12-31 04:12 +07` (`@yukij` callout on `strip_n`: [screenshot](screenshots/2026-12-31_yukij_callout_strip_n.jpg)):** demanded the diff against `3f0a8a1` and pointed out that `faf#29` explicitly credited Crucible at the bottom.
- **`2026-12-31 04:13–04:47 +07` (follow-up thread: [screenshot](screenshots/2026-12-31_yukij_cheblan_0413_0447.jpg)):** *transparency note:* `@yukij`'s `04:18` *"it's just copy-pasted code"* remark predated `#697`'s published patch (which turned out to use different code style than `1b13104`), and `Cheblan`'s `04:47` SVG-banner comparison (`7cc4ea8` -> `874525f`) is a weak/minor item.
- **`2026-12-31 07:44 / 07:57 +07` (public response confirming clean-room AGPL-to-Apache agent behavior, [screenshot](screenshots/2026-12-31_jaedyn_admission_thread.jpg)):**
  - `07:44`: *"Sorry on the faf optimization bit, the software factory has been as we are now very aware misaligned. I of course would never intentionally do that, and I'll fix this asap. Apologies of course / I've been out and about the past week and have been more hands off than I should"*
  - `07:57`: *"I believe the misalignment came from the clankers attempting to be compliant to keep Crucible Apache-2.0 open source without pulling in verbatim AGPL-3.0 code. But that doesn't preclude from requiring accreditation where it's due. / Working on the ask from yukij as well, but I'm busy tonight so it might take longer, sorry"*
  - Left unanswered in this thread: documenting that OpenAI `logprobs` unconditionally disables the default Q2 `head_screen` (`engine/exl3/head_screen.h:3`).
- **`2026-12-31 08:14–08:15 +07` (`@yukij` agent-boundaries question & `Cheblan` clean-room vs dirty-room breakdown: [screenshot](screenshots/2026-12-31_yukij_cheblan_cleanroom_thread.jpg)):** `@yukij` asked *"what if we hadn't noticed?"*; `Cheblan` contrasted real clean-room isolation with dirty-room rewriting while explicitly reiterating that `17 U.S.C. § 102(b)` excludes ideas/math/constants from DMCA claims.
- **`2026-12-31 10:10` (follow-up reply to `@yukij`, [screenshot](screenshots/2026-12-31_jaedyn_1010_followup.jpg)):**
  - *What checks out against git:* (1) The `Dec 25` `strip_n` timeline matches (`faf#29` opened `05:16:44 UTC`, `abb28fc` merged `07:10:32 UTC`, `3f0a8a1` merged `13:23:50 UTC`, `faf#29` merged `14:59:32 UTC`), and the published patch ([`receipts/faf_3f0a8a1_strip_n_guard.patch`](receipts/faf_3f0a8a1_strip_n_guard.patch)) uses a different code style (`ht4_strip_ok` lambda / inline `wo_n_strips`) than `yukij3`'s `ht4_takes_packed` helper in `1b13104` (the real fault was shipping `#441` without the `.patch`, now fixed in `#697`). (2) `head_screen` v1 (`a69ac21a`, `#94`) really is a non-PCA 2-bit load-time screen. (3) `Panel16` has 0 hits in `crucible` and `DensePrefill` appears in `199a5ec0`/`274eecea` (`2026-12-07`), so that row was withdrawn on `12-31` *(later reinstated `2027-01-02` after PR `#751` credited `Panel16` directly — see Resolution item 6)*. (4) `#362` (`#347/#349`), `#363` (`llama.cpp` DRY + 2-stage thinking guard), and `#490` (`#481`) were already excluded.
  - *What does not hold up or was omitted:* (1) He cites MIT **`powderluv/plasm`** as informing `head_screen` v1, yet `powderluv/plasm` had **0 mentions** in `PR #94`, `HEAD`, or `docs/THIRD_PARTY.md` (even after `#699`'s 545-commit provenance audit) *(subsequently credited in PR `#751` on `2027-01-01`)*. (2) He frames the `#441` callout as *"intended to put faf in it's best light around a bug that hadn't been merged with a fix yet"*, though the missing `.patch` in `#441` was his own gap. (3) Zero comment on `head_screen` v1's fixed `top-32`/`top-64` no-fallback quality trade-off, `PR #693` (`mean_kl = 0.043980`, `21/411` top-1 flips), the `CRUCIBLE_EXACT=0` shortcuts in §4.B, `Halogen`, or why `PR #698` still framed `#672` as derived from arXiv papers despite feeding `docs/SPLIT_RABITQ.md` to the worker.
- *Evidence note:* the `2026-12-18`, `2026-12-19` (`act_radix.inc`), and `2026-12-26` reply quotes summarized above do not currently have archived screenshot files in `screenshots/`.
- *Explicitly excluded as evidence of cross-repo monitoring:* `2026-12-20 00:33` ([screenshot](screenshots/2026-12-20_jaedyn_postbox_owner_session.jpg)) says *"It can poll for changes to the repo"*, where *"the repo"* ambiguously refers to Crucible's own repo.

---

## 3. Two-Way Fairness Check

### Where `Crucible` (or others) shipped earlier (and launch-day parallel work)
| Feature | Earlier repo | `faf-archive` / `faf` |
| :--- | :--- | :--- |
| **`NemoChonk` launch-day support** *(parallel race)* | `Crucible` `v0.46.0` (`968e5590`, `2026-12-17 21:57 UTC`) released `Q8_G64/MXFP4` on `main` first | `faf-archive` started earlier (`d8f2dbf`, `2026-12-17 20:50 UTC`, **1h 08m before `v0.46.0`**; `HT4` + `Panel16` `0b628ac` at `21:38 UTC`); merged PR #95 (`89a8e7c`) on `2026-12-18 08:45 UTC` |
| **Basic 1+1-bit RaBitQ head screen (single mean vector `u`)** | `gufo-org/gufo` `2026-12-24 09:22 UTC` (`67b4cd1`) / `12-28` (`c887aed`): `kSigmas = 8.3256` (`sqrt(100 ln 2)`, **`2^-50`** Hoeffding bound) | `faf` PR #93 `2026-12-29 19:33 UTC`: adds Act-PCA subspace deflation, nested Stage 0/2, **`z = 8.50`** (**`2^-52.1`**, `+0.174 sigma` / `~4.3x` tighter than `gufo`), and a `6.512T`-eval tail audit (`max = 7.1475 sigma`, leaving **`1.35 sigma`** of extra safety margin above the worst observed outlier) |
| **Answer room (`1024` tok), heading guard, HT4 trellis** | `Halogen` (`0.11` / `0.18.16`) | Explicitly credited in `faf` source |
| **Dynamic draft budget** | `Gufo` | Explicitly credited in `faf` source |

### Credits in `Cheblan/faf` (`origin/main` `0292bd3`) and direct PRs to Crucible
- `serve/engine.cpp:130-131`: `(Halogen 0.18.16)` (heading guard)
- `serve/openai.cpp:372`: `(halogen 0.11's)` (1024-token answer room)
- `tools/ht_trellis/ht_trellis.cpp:1`: `CPU Viterbi for Halogen's scalar 16-bit / three- or four-bit-shift trellis.`
- `serve/seq_backend.hpp:86`: `Dynamic Gufo-style draft budget`
- **3 merged PRs by `Cheblan` directly into `jaedync/crucible-strix-halo` (`2026-12-18..19`):**
  - `430bcf6d` (**PR #139**): `fix(tools): allow non-strict schema mismatch in checked_json_calls`
  - `88c1bcec` (**PR #140**): `server: support top-level think alias from Open WebUI`
  - `463b1d7f` (**PR #173**): `fix(nemochonk): fix cache_prefix_tokens and enable shared_prefix_tokens`

---

## 4. Default Accuracy Shortcuts (`CRUCIBLE_EXACT=0`)

### A. Default Q2 `head_screen` (`engine/exl3/head_screen.h`, `head_screen_policy.h`)
Verbatim from `engine/exl3/head_screen_policy.h:22-23`:
```cpp
inline constexpr int kHeadScreenTopBGreedy = 32;   // 4,096 exact tokens (0/560 misses, 5.3x block-rank margin)
inline constexpr int kHeadScreenTopBSampled = 64;  // 8,192 exact tokens (99.92% top-20 recall, 0.00e+00 vendor KLD)
```
Verbatim from `engine/exl3/head_screen.h:3` ([`receipts/crucible_head_screen_bcf7909_top40.h`](receipts/crucible_head_screen_bcf7909_top40.h)):
```cpp
// Off unconditionally under CRUCIBLE_EXACT=1, LoRA, grammar, logprobs, unrestricted top_k=0, or tight UMA.
```
- Compresses `lm_head` to 2-bit (`BuildHeadScreenQ2Kernel`) with fixed `top-32` / `top-64` 128-token blocks, no statistical upper bound, and no full-head fallback.
- Greedy checked on **560 tokens** (vs `6.512T` total stage evals in `faf` PR #98).
- Sampled reports **99.92% top-20 recall** (~1 in 1,250 top-20 tokens silently dropped).
- **Disabled unconditionally under `logprobs`**, so OpenAI API `logprobs` KLD runs never exercise the default `lm_head` path.

### B. Other shortcuts behind `CRUCIBLE_EXACT=0` (checked on `bcf7909` / `bb5ad9d2`)
- **`CRUCIBLE_HC_WMMA = 2` (default ON, `engine/switches.h:63`, `engine/layers/hc_int8.h:1-14`):** deterministically quantizes Hyper-Connection `fn` and `up` weights (`1,281 MB` in FP16) to **`INT8`** with FP16 group scales on Qwen3.8 Flash-Next and Qwen4 (`CHANGELOG.md:1682, 2831`). No isolated KL figure is published (only *"The tokens can differ from v0.37.3"*). `CRUCIBLE_EXACT=1` restores FP16 (`=1`).
- **`CRUCIBLE_HC_MIX_HI = 1` (default ON, `engine/switches.h:62`, `CHANGELOG.md:2639-2640`):** drops the FP16 low half of `t` in bulk prefill HC mix and WMMA HC reads. Self-reported impact: **`+0.00018` KL to BF16**. `CRUCIBLE_EXACT=1` or `=0` keeps both halves.
- **`CRUCIBLE_QSA_POOL_BF16 = auto` (default ON on EXL3, `engine/switches.h:105`, `engine/layers/qsa_numerics.h:10-14`):** stores the QSA indexer pool (`ik_pool`) in **`BF16`** on all EXL3 checkpoints (`FP32` on FP8 and `CRUCIBLE_EXACT=1`). No isolated KL figure published.
- **`CRUCIBLE_GDN_STATE_BF16 = auto` (default ON on both Qwen4 and Flash-Next, `engine/switches.h:59`, `engine/layers/numerics.h:135-138`):** enabled on Qwen4 (`CHANGELOG.md:1578`) and Flash-Next (`3758776`, `2026-12-29 04:10 UTC`, PR #603). Note that `engine/layers/README.md:21` is **stale** (still states *"while Flash-Next keeps FP32 storage"*). Qwen4 64-pos KL (`CHANGELOG.md:1580`): `short_256` `0.000201`, `long_4k` `0.000115`, `64/64` top-1; Flash-Next KL unpublished. `CRUCIBLE_EXACT=1` restores `FP32`.
- **Fast approximate `__expf()` across core layers (ungated on `NumericsExact()`):** used in `engine/layers/gdn_verify.h:386`, `gdn_verify_split.h:144`, `kernels/prefill_gdn.h:229,530,555`, `kernels/prefill_qsa.h:221,226`, `kernels/prefill_qsa_union.h:233,242,431,438,1117,1124,1443,1450`, `moe_sg_stage.h:167-168,269-270`, `moe_stage.h:140-141`, `ops.h:570,1394-1395,1435`, `persistent_ops.h:197`, `prefill_moe.h:829,837,884,888`, `qsa_long.h:618,681,760,846,871`, `qwen4_kernels.h:1908-1909`, and `qwen4_moe_dyn.h:56-57`. No isolated KL figure published.
- **NemoChonk load-time quantization and `v0.59.0` compact GDP overlay (`docs/NEMOCHONK_DESIGN.md:7-17, 322`, `docs/BENCHMARKS.md:24-25`, `engine/switches.h:76-77`):** under `CRUCIBLE_EXACT=0`, GDP inputs use `Q4` (`g32`), dense and shared FFNs use `Q5`, GDP outputs and DSA projections use `Q6`, and **`lm_head` uses `Q8_G64` only for the first `65,536` output IDs while the remaining `196,608` (75% of the vocab) use `Q6` with 32-weight scales**. Starting in **`v0.59.0`**, the default `native_prefill` overlay also packs GDP weights at `Q5/Q4/Q6` (`1,408 MiB`; was bit-exact BF16 Huffman in `v0.58.2`). Also defaults `CRUCIBLE_NEMO_REUSE_REPLY=1` (`switches.h:76`). No KL vs an external BF16 teacher is published for `v0.59.0+`.
- **NemoChonk KV and index keys (`k_idx`) in `FP8`** (`engine/runtime/kv_page_pool_types.h:51-52`):
  - `kNemoTargetDsaKvRowBytes = 528; // 256 B K FP8 + 256 B V FP8 + 16 B scales`
  - `kNemoIndexKeyBytes = 132; // 128 B FP8 index key + 4 B FP32 scale`
  - By comparison, `faf` keeps `k_idx` (`[256, 128]`) and `mtp_dsa` in `BF16` even with `--kv-cache q8`.
- **Stale Qwen4 BF16 baseline (`docs/QWEN4.md:271-284`, `5,132` rows):** measured on **Dec 4, 2026 (`v0.42.5`)**, **before** both `CRUCIBLE_GDN_STATE_BF16=auto` (`v0.44.16`) and default Q2 `head_screen` (`v0.44.28`). Even there: `Crucible FP8` vs `BF16` = `0.0446` (`93.47%` top-1); `Crucible FP8` vs dequantized `HF FP8` (engine only) = `0.0360` (`93.78%` top-1; `4K: 0.0571`, `32K: 0.0566`, vs BF16 eager/sdpa noise floor `0.0256-0.0390`).
- **Self-reported `v0.46.8` vs `CRUCIBLE_EXACT=1` runtime drift (`2026-12-18 23:28`, 16K Markdown, identical weights):**
  - `4,096`: `0.01155 nats`; `8,192`: `0.00246 nats`; `12,288`: `0.02640 nats`; `16,384`: `0.00006 nats`; **32 teacher-forced rows after 16K: mean `0.0256 nats`**.
  - For scale, Mistral 5 Nano runtime drift in `faf` (`0292bd3`): `half-u + bf16` vs `exact + bf16x2` = `0.00046 - 0.00091 nats`; `kv-cache q8` vs `bf16` = `0.00052 - 0.00095 nats`.
  - *Caveat:* measured on `v0.46.8`; newer builds (`bcf7909+`) need fresh `16K-64K` evaluation against an external BF16 teacher.
- **Self-reported `PR #693` (`e3759b93`, `2026-12-30T23:42:55Z`, NemoChonk-Flash-422B, [`receipts/crucible_pr693.json`](receipts/crucible_pr693.json)):**
  - All non-0-ULP WMMA paths are gated on `!NumericsExact()` (active under default `CRUCIBLE_EXACT=0`, bypassed under `CRUCIBLE_EXACT=1`).
  - Across `411` held-out tokens (**default vs exact on identical weights**): **`mean_kl = 0.043980`**, **`top1_agree = 390/411`** (`94.89%`, **21 argmax mismatches / 5.1%**), 30-layer vision `cosine = 0.99840424`.
- **`--kv-cache-dtype q8-q4_1`** (`CHANGELOG.md:1480-1486`, opt-in) -> `CRUCIBLE_EXACT=1` forces `fp16`.
- **`--tool-loop-guard on`, `--thinking-loop-guard on`, `--thinking-answer-room auto`** (`CHANGELOG.md:189,558,561`) -> off under `CRUCIBLE_EXACT=1`.
- **Non-exact live append** (`CHANGELOG.md:588`): greedy tokens can differ slightly from cold prefill; disabled under `CRUCIBLE_EXACT=1`.

### C. Gaps in `docs/RIVALS.md` and `tools/rival/`
- `RIVALS.md:81` (`0.0230` vs `0.0648`): single unscripted line on **896 positions** from Oct 24-25, 2026, no dataset, no formula, no CI95, against older `Halogen 0.18.14`.
- `RIVALS.md:7-10`: `Gufo 0.22.0` was compiled without optimization flags for a large part of its GPU code, yet remained in the table.
- `RIVALS.md:40` (`D2b`, `112.4 tok/s`): used an unpublished draft head.
- `tools/rival/README.md:44-46, 128`: v2 scoreboard mixes BOS modes (`Gufo` and `FAF` labeled no-BOS, `llama.cpp` labeled BOS; `v2 inserts ID 1 directly`).
- `tools/rival/rivals.json:81`: logs `FAF 3f0a8a1` `warm_ttft_t1 = 15,060 ms` (cold 32K recompute) vs `355.1 ms` on `Gufo v0.45.0`.

### D. Issue Tracker Snapshot (`2026-12-31`)
- **`jaedync/crucible-strix-halo`** (`245` stars, `38` forks, **13 open / 74 closed**):
  - Exactness breaks: `#124` (`Qwen4 FP8 exact` diverged greedy IDs at c=4 vs c=8), `#356` (`CRUCIBLE_STATIC_CACHE=4` changed greedy), `#7` (restore != cold), `#436` (default `--thinking-loop-guard` cost ~10% decode).
  - Dynamic `KvPagePool` / cache / `state-dir`: `#489` (`MaybeContractSegments` PSI loop drained entire pool while host RAM was plentiful), `#684` (snapshot cache died after stream cancel until restart), `#375` (open, idle long conversation recomputed from token 0), `#297` (open, cold pages block neighbor model startup), `#207`, `#199/#200`, `#165/#201/#221/#344`.
  - Regressions / crashes / multi-slot: `#431/#382` (`muse_glimmer` deep prefill hang + `SEGV`), `#216` (-10..18% Flash-Next prefill after `v0.50.0`), `#168` (-30..45% NemoChonk solo decode), `#270/#268/#138/#202` (2-8 configured slots disabled tree MTP, capped spec, broke reuse, slowed prefill), `#267` (34.8s wait for 133 tokens), `#262` (1.76s -> 7.22s at 500K), `#263` (2,047 vs 2,048 tok cliff), `#69` (15-29m GLM-5.3 cold start), `#316` (3.6x slower on `gfx1150`), `#233` (`HTTP 502` on tool call), `#83` (open, watchdog kill).
- **`Cheblan/faf`** (`18` stars, `5` forks, **1 open `#104`** roadmap / **4 closed**: `#101`, `#58`, `#52`, `#46`) and **`Cheblan/faf-archive`** (**8 total**): zero `SEGV`, `OOM`, KV pool drain, or multi-slot greedy divergence issues. *(Scale caveat: Crucible has ~13.6x more stars and 6+ model families, and closes tickets rapidly.)*

---

## 5. Mechanism and Legal Status

- **Mechanism:** not verbatim code copying (0 unique signature hits), but clean-room reimplementation under `Apache-2.0` after Dec 19 (`act_radix.inc` / `AGPL-3.0`), using the exact name, `kZ = 8.5f`, FP64 Act-PCA, FWHT-512, nested 1b/2b planes, and tail audit harness from `docs/SPLIT_RABITQ.md` within 4h 41m, citing 3 arXiv papers with zero credit to `Cheblan/faf`. Separately, `tools/rival` benchmarked a patched `FAF 3f0a8a1` binary (`four-site strip_n guard alignment`) without publishing the `.patch` or linking `Cheblan/faf#29`.
- **DMCA / licensing:** `faf` is `AGPL-3.0`, `crucible` is `Apache-2.0`. No verbatim strings/seeds (`0x5241424954513132`, `RABITQ12`, `surv0`, `u_miss`, `sub_err`) appear in `crucible`. Under `17 U.S.C. § 102(b)`, ideas, formulas, constants (`z = 8.5`), and names are not copyrightable, so **no DMCA claim is valid here**. The right remedy is public timestamp receipts and an external BF16-teacher benchmark.

---

## 6. Reproducing These Checks

- `git ls-remote https://github.com/jaedync/crucible-strix-halo.git HEAD` (initial audit pin: `bcf7909ff348e0cee5d932cd42525b8451c3b671`; post-resolution `HEAD` at `#699`: `4155402594167228d15b9c125a5212d22ebbdcfd`; checked live `2027-01-01`: `263099c4dddd5543a1545a49a677fc8b38b2394f`)
- `gh pr view 697 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr697.json`](receipts/crucible_pr697.json))
- `gh pr view 698 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr698.json`](receipts/crucible_pr698.json))
- `gh pr view 699 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr699.json`](receipts/crucible_pr699.json))
- `gh pr view 705 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr705.json`](receipts/crucible_pr705.json))
- `gh pr view 751 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr751.json`](receipts/crucible_pr751.json))
- `gh pr view 672 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr672.json`](receipts/crucible_pr672.json))
- `gh pr view 441 -R jaedync/crucible-strix-halo` (snapshot: [`receipts/crucible_pr441.json`](receipts/crucible_pr441.json))
- `gh pr view 29 -R Cheblan/faf` (snapshot: [`receipts/faf_pr29.json`](receipts/faf_pr29.json))
- `sha256sum -c receipts/SHA256SUMS` and `sha256sum -c screenshots/SHA256SUMS`
- Local audit scripts & reports: [`audit_similarity.py`](audit_similarity.py), [`SIMILARITY_REPORT.md`](SIMILARITY_REPORT.md), [`SIMILARITY_REPORT_FAF.md`](SIMILARITY_REPORT_FAF.md), [`audit_full_history.py`](audit_full_history.py), [`FULL_HISTORY_AUDIT.md`](FULL_HISTORY_AUDIT.md).
