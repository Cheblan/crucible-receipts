# Full Development History Audit: Term and Timeline Precedence vs `crucible-strix-halo`

Repos scanned: **20**. Commits indexed: **31,126**. Runtime: **2.1s** (1 thread).

> Note: automated term/date precedence summary. Verify every row manually via `git show` before citing publicly (many LLM inference repos work in parallel on new model releases).

## 1. Uncredited Match Counts (0..7d / 72h / 24h before `crucible` commits)

| Repo | <= 24h | <= 72h | <= 7d |
| :--- | ---: | ---: | ---: |
| `basalt` | 3 | 7 | 14 |
| `warpgrid` | 3 | 8 | 12 |
| `libosmos` | 1 | 3 | 6 |
| `faf` | 1 | 3 | 3 |
| `superroc` | 0 | 1 | 2 |
| `gufo` | 1 | 2 | 2 |
| `faf-archive` | 0 | 1 | 2 |
| `talus-public` | 0 | 0 | 1 |
| `HTR-Loom-Serve-DeepSeek` | 1 | 1 | 1 |
| `strix-benchmarks` | 0 | 0 | 1 |
| `SnowLLM` | 0 | 0 | 1 |
| `exllamav3` | 0 | 0 | 1 |

## 2. First Appearance of Key Concepts Preceding `crucible` (sorted by shortest lag)

| Concept | Lag to closest | First source (UTC) | Closest source (UTC) | `crucible` (UTC) | Credit |
| :--- | ---: | :--- | :--- | :--- | :---: |
| **`mxfp4`** | 1.1h | `hrx-system` `d3f1545fee` (2026-10-01 04:22) | `faf-archive` `d8f2dbf` (2026-12-17 20:50) | `968e5590` (2026-12-17 21:57): release: v0.46.0 (NemoChonk-Nano-95B-A7B Q8_G64/MXFP4 plugin | **NO** |
| **`split-rabitq`** | 17.6h | `faf` `03a5147` (2026-12-29 19:27) | `faf` `03a5147` (2026-12-29 19:27) | `dc8bf176` (2026-12-30 13:01): feat(head-screen): add clean-room subspace-deflated Split-Ra | **NO** |
| **`rabitq`** | 17.6h | `faf` `03a5147` (2026-12-29 19:27) | `faf` `03a5147` (2026-12-29 19:27) | `dc8bf176` (2026-12-30 13:01): feat(head-screen): add clean-room subspace-deflated Split-Ra | **NO** |
| **`subspace-deflated`** | 17.6h | `faf` `03a5147` (2026-12-29 19:27) | `faf` `03a5147` (2026-12-29 19:27) | `dc8bf176` (2026-12-30 13:01): feat(head-screen): add clean-room subspace-deflated Split-Ra | **NO** |
| **`markov`** | 19.1h | `libosmos` `e9d7f5dc` (2026-10-30 21:34) | `HTR-Loom-Serve-DeepSeek` `3a3d60e` (2026-12-29 15:08) | `1de4944e` (2026-12-30 10:15): perf: compact certified EXL3 head support and fuse DSpark Ma | **NO** |
| **`sage`** | 19.9h | `SnowLLM` `b34863a` (2026-08-06 12:28) | `warpgrid` `9ca3881` (2026-12-03 21:21) | `88a5a688` (2026-12-04 17:13): fix: v0.42.1 (register DFlash2 serve error texts in server/e | **NO** |
| **`lora`** | 47.4h | `radiance` `91127395` (2026-10-17 01:52) | `libosmos` `9896ff56` (2026-12-08 21:20) | `51eb9f75` (2026-12-10 20:42): release: v0.44.1 (Qwen4 C12 batched MTP, Issue #43 model ID, | **NO** |
| **`tool_reference`** | 47.8h | `gufo` `9faf2a84` (2026-11-26 21:09) | `libosmos` `903a4d53` (2026-12-26 17:20) | `d64cd514` (2026-12-28 17:08): feat: accept context_management, defer_loading, and tool_ref | **NO** |
| **`lookup`** | 53.4h | `gufo` `7b58f50e` (2026-08-19 15:05) | `superroc` `c48fe89` (2026-12-06 20:49) | `a420dacf` (2026-12-09 02:11): perf: add adaptive DFlash2 verify depth and remove drafter o | **NO** |
| **`ignore_eos`** | 66.9h | `halogen-flash-server` `47ceb43` (2026-11-06 10:32) | `napkin` `ce964ae` (2026-12-23 03:52) | `ecba6456` (2026-12-25 22:44): feat: add native ignore_eos support and NemoChonk thinking-o | **NO** |
| **`engram`** | 91.7h | `halogen-flash-server` `8457131` (2026-09-09 04:01) | `warpgrid` `53d4208` (2026-12-11 18:38) | `391d5e64` (2026-12-15 14:23): release: v0.44.30 DeepSeek-V4.1 prefill and batch routing fi | **NO** |
| **`suff`** | 97.8h | `gufo` `c362049c` (2026-09-27 18:26) | `strix-benchmarks` `2c32cad` (2026-12-17 20:05) | `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemo | **NO** |
| **`dfly`** | 101.4h | `basalt` `cfbf4e0d8` (2026-11-18 13:23) | `warpgrid` `f7216d2` (2026-12-24 21:27) | `e62ef170` (2026-12-29 02:51): feat: batch Hy4.1-Flash DFly2 speculative drafting and guard | **NO** |
| **`dflash2`** | 197.4h | `gufo` `5dea0dff` (2026-08-28 00:48) | `basalt` `0f578db2e` (2026-11-26 11:52) | `88a5a688` (2026-12-04 17:13): fix: v0.42.1 (register DFlash2 serve error texts in server/e | **NO** |
| **`kv_page_pool`** | 205.8h | `faf` `965a68f` (2026-12-10 08:14) | `faf-archive` `965a68f` (2026-12-10 08:14) | `e2fb9ab8` (2026-12-18 22:03): feat(runtime): add unified dynamic paged KV pool core, spill | **NO** |
| **`fp8`** | 243.2h | `hrx-system` `a146dbcf84` (2026-10-01 00:53) | `warpgrid` `268d8c0` (2026-11-24 11:02) | `abd08000` (2026-12-04 14:15): docs: generalize README to EXL3 and FP8 models and add Qwen4 | **NO** |
| **`dflash`** | 244.1h | `gufo` `72d8b860` (2026-08-26 09:35) | `warpgrid` `a0c1994` (2026-11-24 13:04) | `88a5a688` (2026-12-04 17:13): fix: v0.42.1 (register DFlash2 serve error texts in server/e | **NO** |
| **`mall`** | 248.0h | `gufo` `416004e6` (2026-08-26 16:56) | `strix-benchmarks` `a1f03cd` (2026-12-15 22:05) | `f73f40d3` (2026-12-26 06:07): fix(runtime): formally verify Qwen4 paged KV pool and harden | **NO** |
| **`radix`** | 271.3h | `gufo` `ec86c44e` (2026-09-16 15:02) | `radiance` `a40249a8` (2026-11-28 14:18) | `568f70f6` (2026-12-09 21:37): fix(glm5next): O(N) radix DSA top-K, zero-alloc batched deco | **NO** |
| **`dspark`** | 327.8h | `gufo` `b243d5f6` (2026-09-01 22:10) | `warpgrid` `e5590a8` (2026-11-24 11:19) | `6f55eedb` (2026-12-08 03:06): feat: wire Inkling 2 Mini plugin ABI, 1M UMA CLI fit, and DS | **NO** |
| **`head-screen`** | 355.0h | `basalt` `b9f7b7371` (2026-11-20 15:31) | `warpgrid` `213952f` (2026-12-15 17:59) | `dc8bf176` (2026-12-30 13:01): feat(head-screen): add clean-room subspace-deflated Split-Ra | **NO** |
| **`banner`** | 576.7h | `gufo` `f783fedb` (2026-09-29 23:54) | `basalt` `eb66f6489` (2026-11-29 06:12) | `2851f622` (2026-12-23 06:55): feat(cli,server): multi-model sidecar setup, ready-banner mo | **NO** |
| **`mxfp8`** | 715.7h | `hrx-system` `d3f1545fee` (2026-10-01 04:22) | `warpgrid` `b6162cc` (2026-11-24 13:13) | `f079e1a5` (2026-12-24 08:54): perf(nemochonk): native BF16/MXFP8 TileProduct prefill overl | **NO** |
| **`atem`** | 776.6h | `basalt` `2e1b66adc` (2026-10-06 20:10) | `hrx-system` `19d5dd59d6` (2026-10-16 06:38) | `4521d611` (2026-11-17 15:11): fix: install.sh --tag check is an if statement (shellcheck 0 | **NO** |
| **`exl3`** | 1245.7h | `exllamav3` `031966be` (2026-10-01 17:09) | `exllamav3` `031966be` (2026-10-01 17:09) | `636e324b` (2026-11-22 14:49): feat: v0.38.1 | **NO** |
| **`fuzzer`** | 1434.8h | `hrx-system` `60f0a8690d` (2026-10-20 03:13) | `hrx-system` `60f0a8690d` (2026-10-20 03:13) | `e2fb9ab8` (2026-12-18 22:03): feat(runtime): add unified dynamic paged KV pool core, spill | **NO** |
| **`peft`** | 1770.1h | `radiance` `39dfaf63` (2026-10-17 01:52) | `radiance` `39dfaf63` (2026-10-17 01:52) | `bedee5ab` (2026-12-29 20:00): feat(layers): add unified internal transformer PEFT LoRA hos | **NO** |

## 3. Top Strongest Commit Pairs (0..7d before `crucible`, score >= 14)

| Score | Lag | Credit | Source -> Crucible (UTC) | Shared tokens |
| ---: | ---: | :---: | :--- | :--- |
| 34.4 | 17.6h | NO | **`faf`** `03a5147` (2026-12-29 19:27): Replace lm_head_2s with Subspace-Deflated Split-RaBitQ verify head (z=8.5)<br>**`crucible`** `dc8bf176` (2026-12-30 13:01): feat(head-screen): add clean-room subspace-deflated Split-RaBitQ for sampled dec | `rabitq, split-rabitq, subspace-deflated` |
| 26.6 | 81.1h | NO | **`basalt`** `1df58a0a8` (2026-12-25 17:47): hy4flash: add Hy4.1-flash Q6_K/Q5_K conversion and DFly2.1 drafting (#4492)<br>**`crucible`** `e62ef170` (2026-12-29 02:51): feat: batch Hy4.1-Flash DFly2 speculative drafting and guard PassWait (#592) | `1-flash, dfly, dfly2, drafting` |
| 24.9 | 47.8h | NO | **`libosmos`** `903a4d53` (2026-12-26 17:20): api: read Claude Code's system turns, xhigh effort and tool_reference results on<br>**`crucible`** `d64cd514` (2026-12-28 17:08): feat: accept context_management, defer_loading, and tool_reference on /v1/messag | `messages, sage, tool_reference` |
| 23.2 | 97.0h | NO | **`warpgrid`** `6b10955` (2026-12-20 01:04): close(task): Refactor and generalize DFlash2 speculative drafting engine into sh<br>**`crucible`** `1feec45c` (2026-12-24 02:02): feat(nemochonk): add configurable lossless DFlash2 speculative drafting (#364) | `dflash, dflash2, drafting, speculative` |
| 23.2 | 125.6h | NO | **`superroc`** `a2ea8e0` (2026-12-18 20:24): tests: Glimmer's family entry no longer refuses speculative decoding (DFlash2 dr<br>**`crucible`** `1feec45c` (2026-12-24 02:02): feat(nemochonk): add configurable lossless DFlash2 speculative drafting (#364) | `dflash, dflash2, drafting, speculative` |
| 20.8 | 54.4h | NO | **`warpgrid`** `85b1c4d` (2026-12-26 20:29): close(task): Hy4.1-flash FITQ2 CUDA v0.12.1 drafted (DFly2.1 k=4/5) and multi-sl<br>**`crucible`** `e62ef170` (2026-12-29 02:51): feat: batch Hy4.1-Flash DFly2 speculative drafting and guard PassWait (#592) | `1-flash, dfly, dfly2` |
| 20.8 | 82.4h | NO | **`libosmos`** `534676b4` (2026-12-25 16:29): install: wire SHA-256-pinned lossless hy4.1-flash INT4 pack with osmos-picks.bin<br>**`crucible`** `e62ef170` (2026-12-29 02:51): feat: batch Hy4.1-Flash DFly2 speculative drafting and guard PassWait (#592) | `1-flash, dfly, dfly2` |
| 20.0 | 13.0h | NO | **`warpgrid`** `31f0303` (2026-12-29 01:44): close(task): feat(server): add Anthropic /v1/messages API, /v1/messages/count_to<br>**`crucible`** `f5745cd5` (2026-12-29 14:42): test(formal): verify Anthropic Messages streaming and JSON replies with Quint (# | `anthropic, messages, sage` |
| 20.0 | 69.6h | NO | **`libosmos`** `55b33263` (2026-12-26 17:04): api,serve: harden thinking-budget state machine and Anthropic /v1/messages edge <br>**`crucible`** `f5745cd5` (2026-12-29 14:42): test(formal): verify Anthropic Messages streaming and JSON replies with Quint (# | `anthropic, messages, sage` |
| 19.3 | 90.9h | NO | **`libosmos`** `4692b01b` (2026-12-19 15:02): v0.33.0: Meta Muse-Glimmer-1.5-30B (W4A8 FQ4, 1M Q4_1 KV, DFlash-2 B=16, ViT-G/1<br>**`crucible`** `d643bbb7` (2026-12-23 09:54): feat(muse_glimmer): add Meta Muse-Glimmer-1.5-30B EXL3 and DFlash2 plugin (#333) | `5-30b, dflash, muse-glimmer-1` |
| 19.2 | 102.3h | NO | **`talus-public`** `0a38378` (2026-12-10 04:00): talus-setup: each model's setup speeds name the run they come from; Qwen4-35B-A3<br>**`crucible`** `e15f11a6` (2026-12-14 10:16): release: v0.44.24 (Qwen4 DFlash2/lookup, GLM-5.3 K=2/3/4 unlock, Rank-2 ablation | `dflash, dflash2, doctor` |
| 19.1 | 25.8h | NO | **`warpgrid`** `b05d613` (2026-12-28 18:54): close(task): perf(qwen4-rocm): Strix Halo gfx1151 Wave 1 hill-climb (NVFP4 dedup<br>**`crucible`** `8bb0d27d` (2026-12-29 20:41): feat(spec-train): add TorchSpec v2 dedup, TSV2 segment store, and Qwen4 DFlash2  | `dedup, dflash, dflash2` |
| 18.6 | 2.7h | NO | **`basalt`** `53000a601` (2026-12-07 22:05): community: Qwen4-35B-A3B abliterated NVFP4, RTX 5070 12 GiB, single card (decode<br>**`crucible`** `d01ed04e` (2026-12-08 00:49): chore: v0.43.0 unified zero-Python binary release packaging and version pins (#3 | `ablit, abliterat` |
| 18.6 | 83.9h | NO | **`basalt`** `81a624dee` (2026-12-01 21:20): community: Flash-Next IQ3_S-abliterated on one RTX 5090 (Ryzen 5 3600, 40.3 GB/s<br>**`crucible`** `7136831b` (2026-12-05 09:16): feat: v0.42.8 (Qwen4 abliterated mode, EXL3 K7/K8 vision, batch exactness docs) | `ablit, abliterat` |
| 18.6 | 103.5h | NO | **`basalt`** `7f9c6fb04` (2026-12-14 15:15): community: Qwen4-35B-A3B NVFP4 abliterated row (shu05, RTX 5090 + i9-12900K) (#2<br>**`crucible`** `ed227a0f` (2026-12-18 22:44): feat: add Mistral 5 Nano runtime abliteration and --ablate CLI (#153) | `ablit, abliterat` |
| 18.6 | 103.9h | NO | **`basalt`** `7f9c6fb04` (2026-12-14 15:15): community: Qwen4-35B-A3B NVFP4 abliterated row (shu05, RTX 5090 + i9-12900K) (#2<br>**`crucible`** `62371e39` (2026-12-18 23:07): chore: release v0.48.0 (#154) | `ablit, abliterat` |
| 18.6 | 35.5h | NO | **`warpgrid`** `568cd81` (2026-12-21 22:22): perf(rocm): optimize Muse-Glimmer-1.5-30B-NVFP4 decode, M<=16 fused GEMV, HIP gr<br>**`crucible`** `d643bbb7` (2026-12-23 09:54): feat(muse_glimmer): add Meta Muse-Glimmer-1.5-30B EXL3 and DFlash2 plugin (#333) | `dflash, dflash2, muse-glimmer-1` |
| 18.1 | 3.0h | NO | **`warpgrid`** `df3d8d4` (2026-12-15 23:34): close(story): Wire DeepSeek-V4.1-Flash vision encoder (EXL3 6-bit + FP8/BF16) on<br>**`crucible`** `ef36ebe6` (2026-12-16 02:32): release: v0.44.31 DeepSeek-V4.1-Flash-1214, native FP4/FP8 1M KV, standalone slu | `deepseek-v4, exl3, fp8` |
| 17.9 | 76.7h | NO | **`warpgrid`** `3b038d3` (2026-12-24 03:49): close(bug): Fix Gemma 4 GGUF SentencePiece metaspace leak and EdgeTpuExternalDra<br>**`crucible`** `3fcba637` (2026-12-27 08:29): feat(server): add runaway repetition circuit breaker for held tool calls (#490) | `breaker, circuit` |
| 17.8 | 31.0h | NO | **`basalt`** `6823144d8` (2026-12-22 19:04): qwen4exp: reuse captured batch graph for solo DFlash2 drafting on WDDM (#2322)<br>**`crucible`** `1feec45c` (2026-12-24 02:02): feat(nemochonk): add configurable lossless DFlash2 speculative drafting (#364) | `dflash, dflash2, drafting` |
| 17.7 | 35.8h | NO | **`basalt`** `5c016e051` (2026-12-07 23:18): convert: --sections-from copies dflash2 and leaves out an MTP layer whose hyper-<br>**`crucible`** `f4462f35` (2026-12-09 11:05): chore: merge perf/qwen4-dflash2-fp8 (91960fa) | `dflash, dflash2, fp8` |
| 17.7 | 66.8h | NO | **`warpgrid`** `6574514` (2026-12-06 16:16): perf(qwen4-cuda): RTX PRO 6000 sm_120a Wave-2 climb (+13-14% c=1, +31% c=32/+20%<br>**`crucible`** `f4462f35` (2026-12-09 11:05): chore: merge perf/qwen4-dflash2-fp8 (91960fa) | `dflash, dflash2, fp8` |
| 17.4 | 23.9h | NO | **`warpgrid`** `6b10955` (2026-12-20 01:04): close(task): Refactor and generalize DFlash2 speculative drafting engine into sh<br>**`crucible`** `268f43ac` (2026-12-21 00:56): perf: reuse contiguous Qwen4 KV and batch short speculative prefixes (#250) | `dflash, dflash2, speculative` |
| 17.4 | 36.4h | NO | **`gufo`** `072d5398` (2026-12-22 13:37): test(speculative): cover the DFlash2 ring bookkeeping with pinned rows (#2345)<br>**`crucible`** `1feec45c` (2026-12-24 02:02): feat(nemochonk): add configurable lossless DFlash2 speculative drafting (#364) | `dflash, dflash2, speculative` |
| 17.4 | 52.5h | NO | **`superroc`** `a2ea8e0` (2026-12-18 20:24): tests: Glimmer's family entry no longer refuses speculative decoding (DFlash2 dr<br>**`crucible`** `268f43ac` (2026-12-21 00:56): perf: reuse contiguous Qwen4 KV and batch short speculative prefixes (#250) | `dflash, dflash2, speculative` |
| 17.3 | 36.9h | NO | **`warpgrid`** `141566b` (2026-12-07 13:29): perf(metal): Qwen4 Wave-3 ragged prefill, batched DFlash2 verify, opt-in NVFP4 h<br>**`crucible`** `bc49f59b` (2026-12-09 02:25): fix: make adaptive DFlash2 trimming opt-in and deduplicate helper | `dflash, dflash2, opt-in` |
| 16.7 | 101.4h | NO | **`basalt`** `3518ca6be` (2026-12-05 04:28): qwen4exp DFlash2 batch draft: one launch for every block's q/k preparation and r<br>**`crucible`** `91960fad` (2026-12-09 09:54): fix: harden DFlash2 Q8 load cleanup and launch preconditions | `dflash, dflash2, launch` |
| 16.4 | 2.1h | NO | **`basalt`** `37ad2d995` (2026-12-30 08:09): deepseek41: keep DSpark markov_w1 in mapped host RAM with per-slot staging (#508<br>**`crucible`** `1de4944e` (2026-12-30 10:15): perf: compact certified EXL3 head support and fuse DSpark Markov prefix (#669) | `dspark, markov` |
| 16.4 | 19.1h | NO | **`HTR-Loom-Serve-DeepSeek`** `90fa0ab` (2026-12-29 15:08): Wave 20B: DSpark 1-graph capture + fused RoPE/Attn BF16 + 128-row Markov Q4 v2 (<br>**`crucible`** `1de4944e` (2026-12-30 10:15): perf: compact certified EXL3 head support and fuse DSpark Markov prefix (#669) | `dspark, markov` |
| 16.4 | 6.0h | NO | **`libosmos`** `fe87ba7e` (2026-12-08 20:13): oracle: DFlash2's reference in the repo - the taps' capture and the drafter in t<br>**`crucible`** `a420dacf` (2026-12-09 02:11): perf: add adaptive DFlash2 verify depth and remove drafter overhead | `dflash, dflash2, drafter` |
| 16.4 | 14.2h | NO | **`gufo`** `8702d350` (2026-12-08 11:57): perf(qwen4exp): share one DFlash2 drafter pass between sampled sessions (#1775)<br>**`crucible`** `a420dacf` (2026-12-09 02:11): perf: add adaptive DFlash2 verify depth and remove drafter overhead | `dflash, dflash2, drafter` |
| 16.4 | 104.0h | NO | **`warpgrid`** `40df191` (2026-12-04 18:11): perf(qwen4): capture DFlash2 drafter in CUDA Graph (103.5 tok/s @ 19K)<br>**`crucible`** `a420dacf` (2026-12-09 02:11): perf: add adaptive DFlash2 verify depth and remove drafter overhead | `dflash, dflash2, drafter` |
| 16.4 | 116.1h | NO | **`basalt`** `1191ff8c1` (2026-12-04 06:02): docs: the models table names Qwen4-35B-A3B's --drafter dflash2<br>**`crucible`** `a420dacf` (2026-12-09 02:11): perf: add adaptive DFlash2 verify depth and remove drafter overhead | `dflash, dflash2, drafter` |
| 14.5 | 38.7h | NO | **`faf`** `7a5f83d` (2026-12-20 07:14): perf(serve): reuse suffix lookup tokens when re-rendering chat (#121)<br>**`crucible`** `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemochonk-prime (#289) | `suff, suffix` |
| 14.5 | 38.7h | NO | **`faf-archive`** `7a5f83d` (2026-12-20 07:14): perf(serve): reuse suffix lookup tokens when re-rendering chat (#121)<br>**`crucible`** `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemochonk-prime (#289) | `suff, suffix` |
| 14.5 | 50.4h | NO | **`basalt`** `8f17a38f0` (2026-12-28 10:56): serve: echo the repaired completion prompt and suffix<br>**`crucible`** `770e35c5` (2026-12-30 13:19): feat(sched): add expert-locality grouping, image-prefix admission, Premix evicti | `suff, suffix` |
| 14.5 | 61.7h | NO | **`faf`** `cd62695` (2026-12-27 23:40): Keep the WebUI help fixture in sync with the adaptive suffix flag<br>**`crucible`** `770e35c5` (2026-12-30 13:19): feat(sched): add expert-locality grouping, image-prefix admission, Premix evicti | `suff, suffix` |
| 14.5 | 91.2h | NO | **`basalt`** `4aebcf9ac` (2026-12-18 02:40): tests: drop the suffix drafter test's unused file reader and simulation<br>**`crucible`** `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemochonk-prime (#289) | `suff, suffix` |
| 14.5 | 97.8h | NO | **`strix-benchmarks`** `2c32cad` (2026-12-17 20:05): Use FastAsFuck’s shipped two-stage heads and suffix drafting defaults<br>**`crucible`** `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemochonk-prime (#289) | `suff, suffix` |
| 14.5 | 99.8h | NO | **`warpgrid`** `79a7a93` (2026-12-17 18:07): close(story): DeepSeek-V4.1 exact decoder suffix prefill (encoder-only early chu<br>**`crucible`** `636ed3b0` (2026-12-21 21:53): feat(server): rename -canon suffix to -prime and enable nemochonk-prime (#289) | `suff, suffix` |
| 14.5 | 157.8h | NO | **`faf-archive`** `139d698` (2026-12-23 23:31): fix(parity,qwen4,bench): extend T<=16 AR==MTP==suffix parity, newline-free Qwen4<br>**`crucible`** `770e35c5` (2026-12-30 13:19): feat(sched): add expert-locality grouping, image-prefix admission, Premix evicti | `suff, suffix` |
| 14.5 | 163.9h | NO | **`SnowLLM`** `4eb6d1e` (2026-12-23 17:27): Limit Qwen4 MTP query projection to the prefill suffix<br>**`crucible`** `770e35c5` (2026-12-30 13:19): feat(sched): add expert-locality grouping, image-prefix admission, Premix evicti | `suff, suffix` |
| 14.5 | 41.6h | YES | **`exllamav3`** `eea4fb61` (2026-12-19 22:02): Followup #802: Reuse rocm_is_gfx12(device) helper, add 3-dword 32-bit dq8_5bits <br>**`crucible`** `535dfe8f` (2026-12-21 15:36): fix(exl3): guard 32-bit weight and activation extents in FrontPrefill (#275) | `32-bit, exl3` |
| 14.3 | 24.0h | NO | **`basalt`** `aaec0942c` (2026-12-15 02:35): docs: link the published DeepSeek-V4.1-Flash-1214 UD-IQ1_M pack<br>**`crucible`** `ef36ebe6` (2026-12-16 02:32): release: v0.44.31 DeepSeek-V4.1-Flash-1214, native FP4/FP8 1M KV, standalone slu | `1-flash-1214, deepseek-v4` |
| 14.2 | 98.1h | NO | **`exllamav3`** `811e8a39` (2026-12-25 00:48): Merge PR #846: HyV4Flash DFly: add Hy4.1-flash DFly2-LC MTP support<br>**`crucible`** `e62ef170` (2026-12-29 02:51): feat: batch Hy4.1-Flash DFly2 speculative drafting and guard PassWait (#592) | `1-flash, dfly` |
| 14.1 | 68.5h | NO | **`basalt`** `d086187ae` (2026-12-26 05:19): serve: propagate producer timeouts in Python streaming sessions<br>**`crucible`** `a09ddbdb` (2026-12-29 01:52): fix: stop UMA gathers on producer errors and wait timeouts (#599) | `producer, timeouts` |
| 14.0 | 123.3h | NO | **`libosmos`** `19d47fc8` (2026-12-13 19:29): test_recur_q4x_taps_gpu: a first shard whose table shard is absent opened as the<br>**`crucible`** `ee47d1a2` (2026-12-18 22:45): deepseekv41: accept nested external_engram/ shard layout (#152) | `engram, shard` |