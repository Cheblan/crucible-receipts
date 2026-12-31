# Грубый скан похожести текста и таймлайнов: `faf` vs внешние репы (без `faf-archive` и `strixite`)

Проверено реп: **18**. Время: **18.3s** (1 поток).

## 1. Уникальные совпадения нетривиальных строк кода

| Репа | Уникальных совпавших строк |
| :--- | ---: |
| `warpgrid` | 68 |
| `crucible-strix-halo` | 64 |
| `radiance` | 60 |
| `superroc` | 60 |
| `basalt` | 46 |
| `gufo` | 40 |
| `HTR-Loom-Serve-DeepSeek` | 27 |
| `libstrix` | 22 |
| `talus-public` | 12 |
| `libosmos` | 9 |
| `napkin` | 6 |
| `hrx-system` | 5 |
| `exllamav3` | 4 |
| `halogen-flash-server` | 2 |
| `SnowLLM` | 2 |
| `strix-benchmarks` | 1 |
| `strix-halo-silicon-atlas` | 1 |

## 2. Подряд идущие блоки (>= 3 похожих строк рядом, топ 25)

### `HTR-Loom-Serve-DeepSeek` `src/dsv41_vision.cpp:90` ↔ `faf` `serve/tokenizer.cpp:76` (4 строк)
```cpp
// 90 <-> 76
52,53,54,55,56,57,58,59,60,61,-1,-1,-1,-2,-1,-1,
// 92 <-> 78
15,16,17,18,19,20,21,22,23,24,25,-1,-1,-1,-1,-1,
// 93 <-> 79
-1,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,
// 94 <-> 80
41,42,43,44,45,46,47,48,49,50,51,-1,-1,-1,-1,-1,
```
### `warpgrid` `src/vision_preprocess.hpp:68` ↔ `faf` `serve/tokenizer.cpp:76` (4 строк)
```cpp
// 68 <-> 76
52,53,54,55,56,57,58,59,60,61,-1,-1,-1,-2,-1,-1,
// 70 <-> 78
15,16,17,18,19,20,21,22,23,24,25,-1,-1,-1,-1,-1,
// 71 <-> 79
-1,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,
// 72 <-> 80
41,42,43,44,45,46,47,48,49,50,51,-1,-1,-1,-1,-1,
```
### `crucible-strix-halo` `tests/deepseekv41/test_deepseekv41_gpu_parity.hip:71` ↔ `faf` `tools/test_mistral5_paged_kv.cpp:45` (3 строк)
```cpp
// 71 <-> 45
dot += static_cast<double>(a[i]) * static_cast<double>(b[i]);
// 72 <-> 46
na += static_cast<double>(a[i]) * static_cast<double>(a[i]);
// 73 <-> 47
nb += static_cast<double>(b[i]) * static_cast<double>(b[i]);
```
### `crucible-strix-halo` `tests/deepseekv41/test_deepseekv41_vision_gpu.hip:91` ↔ `faf` `tools/test_mistral5_paged_kv.cpp:45` (3 строк)
```cpp
// 91 <-> 45
dot += static_cast<double>(a[i]) * static_cast<double>(b[i]);
// 92 <-> 46
na += static_cast<double>(a[i]) * static_cast<double>(a[i]);
// 93 <-> 47
nb += static_cast<double>(b[i]) * static_cast<double>(b[i]);
```
### `libosmos` `src/text/chat_qwen.c:23` ↔ `faf` `serve/chat_template.cpp:46` (3 строк)
```cpp
// 23 <-> 46
"<function=example_function_name>\n<parameter=example_parameter_1>\nvalue_1\n</parameter>\n"
// 24 <-> 47
"<parameter=example_parameter_2>\nThis is the value for the second parameter\nthat can span\nmultiple lines\n"
// 25 <-> 48
"</parameter>\n</function>\n</tool_call>\n\n<IMPORTANT>\nReminder:\n- Function calls MUST follow the specified "
```
### `superroc` `src/cli/serve/http_server.cpp:1240` ↔ `faf` `tools/test_support.hpp:113` (3 строк)
```cpp
// 1240 <-> 113
json::Value model = json::Value::object();
// 1251 <-> 113
json::Value model = json::Value::object();
// 1260 <-> 113
json::Value model = json::Value::object();
```
### `superroc` `tests/models/qwen38_flash_next/rocmfp4_gpu_test.cpp:76` ↔ `faf` `tools/test_mistral5_paged_kv.cpp:45` (3 строк)
```cpp
// 76 <-> 45
dot += static_cast<double>(a[i]) * static_cast<double>(b[i]);
// 77 <-> 46
na += static_cast<double>(a[i]) * static_cast<double>(a[i]);
// 78 <-> 47
nb += static_cast<double>(b[i]) * static_cast<double>(b[i]);
```
### `warpgrid` `src/json.hpp:74` ↔ `faf` `tools/test_support.hpp:64` (3 строк)
```cpp
// 74 <-> 64
out.push_back((char)(0xC0 | (cp >> 6)));
// 75 <-> 65
out.push_back((char)(0x80 | (cp & 0x3F)));
// 75 <-> 69
out.push_back((char)(0x80 | (cp & 0x3F)));
```
### `warpgrid` `src/tokenizer.hpp:238` ↔ `faf` `serve/tokenizer.cpp:78` (3 строк)
```cpp
// 238 <-> 78
15,16,17,18,19,20,21,22,23,24,25,-1,-1,-1,-1,-1,
// 239 <-> 79
-1,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,
// 240 <-> 80
41,42,43,44,45,46,47,48,49,50,51,-1,-1,-1,-1,-1,
```

## 3. Редкие hex-константы (в faf + 1-2 репах)

| Hex | В faf | В других репах |
| :--- | :--- | :--- |

## 4. Топ-50 подозрительных пар коммитов (другая репа -> faf за 0..48 ч)

| Score | Лаг (ч) | Источник -> faf (UTC) | Общие редкие токены |
| ---: | ---: | :--- | :--- |
| 19.6 | 11.9 | **`crucible-strix-halo`** `bedee5ab` (2026-12-29 20:00 UTC): feat(layers): add unified internal transformer PEFT LoRA host loader and validator (#<br>**`faf`** `bb90fe4` (2026-12-30 07:53 UTC): feat(lora): generalize host-only PEFT LoRA loader, validation, config, memory plan, a | `loader, lora, peft` |
| 16.4 | 24.4 | **`libosmos`** `ce612b04` (2026-11-04 02:47 UTC): several conversations at once (maya #587's, ported): substrate-serve --parallel N on <br>**`faf`** `a0856b5` (2026-11-05 03:13 UTC): docs: v0.6.0 - long uptimes (the K/V budget and renewal), image conversations verify  | `alone, budget, conversations` |
| 15.2 | 44.3 | **`warpgrid`** `008f8bc` (2026-12-04 15:46 UTC): test(qualify): add UTF-8 SSE, streaming tool-call, and 14K agentic rollout gates<br>**`faf`** `4e72c7a` (2026-12-06 12:06 UTC): feat(spec): add per-request SuffixAcceptance reset, suffix-min-match=4, and agentic t | `agentic, tool-call` |
| 14.8 | 25.3 | **`basalt`** `5bb7dcc21` (2026-12-24 12:51 UTC): mistral5: group four prompt panels when selecting sparse attention keys<br>**`faf`** `6f0cccc` (2026-12-25 14:07 UTC): perf(mistral5): sparse attention with 16 keys in flight (opt-in, FAF_DSA_TILED=1) | `attention, keys, sparse` |
| 13.8 | 3.3 | **`crucible-strix-halo`** `4b8b738f` (2026-12-30 06:15 UTC): perf(peft): pack GPU LoRA arena and fuse prefill LoRA epilogues (#664)<br>**`faf`** `9221007` (2026-12-30 09:30 UTC): Add GPU runtime support for general PEFT LoRA (qwen4exp/qwen4moe/mistral5) | `lora, peft` |
| 13.8 | 4.5 | **`crucible-strix-halo`** `4b8b738f` (2026-12-30 06:15 UTC): perf(peft): pack GPU LoRA arena and fuse prefill LoRA epilogues (#664)<br>**`faf`** `f221de8` (2026-12-30 10:46 UTC): feat(webui): add HF PEFT LoRA browser and downloader | `lora, peft` |
| 13.8 | 3.2 | **`warpgrid`** `f8cdd7c` (2026-12-07 04:55 UTC): feat(cli): add version reporting (--version/logs/health), lifecycle O_CLOEXEC+fflush,<br>**`faf`** `74d0f79` (2026-12-07 08:09 UTC): feat(webui): browser control panel for profiles, engine lifecycle, metrics and logs | `lifecycle, logs` |
| 13.6 | 1.9 | **`hrx-system`** `83232fa654` (2026-12-15 22:01 UTC): [Loom] Preserve tiny inverse hyperbolics and bound wave64 math<br>**`faf`** `3f3d5ab` (2026-12-15 23:57 UTC): perf(math/gdn): pin v_perm_b32 selector in SGPR and clean wave64 guard | `math, wave64` |
| 13.6 | 25.2 | **`libosmos`** `ae532505` (2026-11-22 23:23 UTC): sampling: top_k (0.15.2) - ops_sample keeps the k most likely (ties to the k-th) befo<br>**`faf`** `3fd3235` (2026-11-24 00:34 UTC): docs(readme): add Hugging Face collection badge and download step, sanitize math | `face, hugging` |
| 13.6 | 36.3 | **`basalt`** `0dc981c8c` (2026-11-22 12:16 UTC): docs: the Inkling 2 Mini pack is Inkling-2-Mini-NVFP4-DQ8.basalt, the DQ name of the <br>**`faf`** `3fd3235` (2026-11-24 00:34 UTC): docs(readme): add Hugging Face collection badge and download step, sanitize math | `face, hugging` |
| 12.8 | 41.5 | **`basalt`** `fb4aadd0e` (2026-12-28 16:55 UTC): serve: conversations a returning image pushes out go to the disk tier<br>**`faf`** `efec4be` (2026-12-30 10:26 UTC): ci(release): keep main image pushes while gating tag images on packages success | `image, pushes` |
| 12.4 | 24.2 | **`libosmos`** `74fb4e1e` (2026-12-18 15:04 UTC): serve: scale vision min_pixels with token_px so Pixtral --vision-tokens 64..83 starts<br>**`faf`** `5b3f67f` (2026-12-19 15:18 UTC): perf(vision): add zero-spill WMMA FlashAttention kernel for Pixtral hd=128 | `pixtral, vision` |
| 12.1 | 3.9 | **`SnowLLM`** `725a3ee` (2026-12-25 17:10 UTC): Keep the Windows page file guides focused on setup<br>**`faf`** `9d534a1` (2026-12-25 21:03 UTC): docs: lead with installation and organize setup, models and client guides | `guides, setup` |
| 12.1 | 6.6 | **`libstrix`** `ba7c8c3` (2026-11-22 21:32 UTC): inkling2_moe: softcapped SwiGLU in the WMMA w13 epilogue<br>**`faf`** `604578a` (2026-11-23 04:06 UTC): feat(kernel): add Q6 F16 WMMA GEMM staging with uint4 LDS epilogue | `epilogue, wmma` |
| 12.0 | 0.4 | **`basalt`** `ca75767e7` (2026-12-18 08:03 UTC): Merge remote-tracking branch 'origin/main' into rebase/2580<br>**`faf`** `a2acba5` (2026-12-18 08:27 UTC): Merge remote-tracking branch 'origin/main' into feat/mistral5 | `origin, remote-tracking` |
| 12.0 | 21.1 | **`warpgrid`** `2c556d6` (2026-12-15 19:45 UTC): Merge remote-tracking branch 'origin/main' into pr-117-fix<br>**`faf`** `71b70af` (2026-12-16 16:52 UTC): Merge remote-tracking branch 'origin/main' into pr45-webui | `origin, remote-tracking` |
| 12.0 | 29.0 | **`libosmos`** `6d4793b4` (2026-12-21 01:28 UTC): cuda: optimize sub-Q4, codebook, and MXFP4 decode/MoE/prefill kernels (0-ULP)<br>**`faf`** `e88c24a` (2026-12-22 06:29 UTC): perf(mistral5): accelerate Q8 Panel16 and MXFP4 grouped prefill (0-ULP) | `0-ulp, mxfp4` |
| 11.9 | 6.2 | **`libosmos`** `92f15b39` (2026-12-15 15:50 UTC): q4x/qsa: keep blocked WMMA indexer active from 512K through 1M context (0 extra VRAM,<br>**`faf`** `815dab7` (2026-12-15 22:02 UTC): perf(ht4): optimize gfx1151 codebook decode, 0-ULP DualSwi/M<=16 decode, and SwiGLU W | `0-ulp, wmma` |
| 11.9 | 7.3 | **`libosmos`** `92f15b39` (2026-12-15 15:50 UTC): q4x/qsa: keep blocked WMMA indexer active from 512K through 1M context (0 extra VRAM,<br>**`faf`** `54d6f39` (2026-12-15 23:07 UTC): perf(ht4): refine WMMA sad_u8 scheduling, guard TileMode=1 stores, and add moe_ht4_de | `0-ulp, wmma` |
| 11.7 | 19.1 | **`gufo`** `ddabc2e8` (2026-12-27 12:52 UTC): test(bench): do not take digits inside a digest for a leaked port (#2635)<br>**`faf`** `1fd71b9` (2026-12-28 07:55 UTC): feat(webui): lock listen address and port inside containers | `inside, port` |
| 11.7 | 30.0 | **`basalt`** `0a44663b1` (2026-12-18 22:06 UTC): mistral5: accelerate SDSA attention, indexer scores/top-k, and MTP draft key sizing (<br>**`faf`** `02225ea` (2026-12-20 04:08 UTC): perf(dsa-indexer): TM=64 register-K scores, coalesced wave-ballot top-k, dynamic MALL | `scores, top-k` |
| 11.5 | 12.4 | **`libosmos`** `ce59da98` (2026-12-04 18:16 UTC): docs: Qwen4-35B-A3B's needle (10/10 + 1/1 at 1M and 512K), session replay and HumanEv<br>**`faf`** `83552f0` (2026-12-05 06:41 UTC): docs(readme): clarify 1M native context on Qwen4-35B-A3B and 262k/512k YaRN on Flash  | `512k, qwen4-35b-a3b` |
| 11.5 | 13.8 | **`basalt`** `50f04cc13` (2026-12-09 00:47 UTC): serve: under the cost planner a drafting slot's chain may make max_window() - 1 draft<br>**`faf`** `95c02c0` (2026-12-09 14:34 UTC): fix(spec): suffix drafting - a chain must beat the head's own rounds, from its full c | `chain, drafting` |
| 11.4 | 2.1 | **`basalt`** `dd86b9364` (2026-12-22 04:25 UTC): kernels: optimize cp.async MXFP4 grouped expert decode<br>**`faf`** `e88c24a` (2026-12-22 06:29 UTC): perf(mistral5): accelerate Q8 Panel16 and MXFP4 grouped prefill (0-ULP) | `grouped, mxfp4` |
| 11.4 | 16.7 | **`basalt`** `e67fd81f3` (2026-12-17 06:46 UTC): kernels: add cp.async shared-memory MXFP4 grouped expert decode kernels (#2859)<br>**`faf`** `3af0844` (2026-12-17 23:27 UTC): perf(mistral5): WMMA GDP chunked, Flash-MQA prefill, BM=128 MXFP4 grouped, revert HT4 | `grouped, mxfp4` |
| 11.4 | 26.8 | **`basalt`** `e67fd81f3` (2026-12-17 06:46 UTC): kernels: add cp.async shared-memory MXFP4 grouped expert decode kernels (#2859)<br>**`faf`** `0507837` (2026-12-18 09:32 UTC): perf(moe): linearize grouped MXFP4 H/X buffers and pipeline BM=128 | `grouped, mxfp4` |
| 11.3 | 2.3 | **`HTR-Loom-Serve-DeepSeek`** `2873df7` (2026-12-22 22:32 UTC): Version 0.0.1: WMMA Adaptive Tree speculation, FullVocab BF16 DSpark, Engram 60/40 LR<br>**`faf`** `70865a6` (2026-12-23 00:48 UTC): perf(multislot): scale batched verify to 64 rows / 16 slots with WMMA draft2s, batche | `adaptive, wmma` |
| 11.2 | 13.2 | **`basalt`** `74660f848` (2026-12-26 08:02 UTC): mistral5: keep small batches on the wide sampler path<br>**`faf`** `127d134` (2026-12-26 21:15 UTC): perf(sampler): sort wide nucleus rows by stable float keys | `sampler, wide` |
| 11.1 | 19.1 | **`warpgrid`** `b01efd8` (2026-11-30 11:12 UTC): feat(metal): implement Apple Metal Inkling2 Vision Tower<br>**`faf`** `8def62c` (2026-12-01 06:19 UTC): docs(readme): document vision input on both endpoints (tower, data: URLs, config, tel | `tower, vision` |
| 11.1 | 44.0 | **`radiance`** `d5b10559` (2026-11-29 10:19 UTC): Merge pull request 'qwen35moe_exl3: EXL3-V3 routed experts with the mad codebook, MTP<br>**`faf`** `8def62c` (2026-12-01 06:19 UTC): docs(readme): document vision input on both endpoints (tower, data: URLs, config, tel | `tower, vision` |