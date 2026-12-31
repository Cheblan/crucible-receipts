# Грубый скан похожести текста и таймлайнов: `crucible-strix-halo` vs все репы

Проверено реп: **20**. Время работы: **19.8s** (1 поток).

> ВАЖНО: это тупой текстовый фильтр (кандидаты для ручной проверки, НЕ готовые обвинения).

## 1. Уникальные совпадения нетривиальных строк кода (есть в crucible + 1–2 репах)

| Репа | Уникальных совпавших строк |
| :--- | ---: |
| `gufo` | 277 |
| `superroc` | 272 |
| `basalt` | 201 |
| `talus-public` | 170 |
| `warpgrid` | 149 |
| `radiance` | 112 |
| `libstrix` | 56 |
| `libosmos` | 52 |
| `hrx-system` | 51 |
| `SnowLLM` | 39 |
| `faf` | 32 |
| `exllamav3` | 28 |
| `HTR-Loom-Serve-DeepSeek` | 27 |
| `napkin` | 24 |
| `faf-archive` | 22 |
| `strix-benchmarks` | 16 |
| `strix-halo-silicon-atlas` | 3 |
| `strixite` | 2 |
| `halogen-flash-server` | 1 |

## 2. Подряд идущие блоки (>= 3 похожих строк рядом, топ 30)

### `superroc` `src/core/rocm_fp4/superroc_fp4_gemv_q8.hip:8324` ↔ `crucible` `engine/model/deepseekv41/gpu_model.h:525` (7 строк)
```cpp
// 8324 <-> 525
case 1: launch.template operator()<1>(); break;
// 8325 <-> 527
case 2: launch.template operator()<2>(); break;
// 8326 <-> 529
case 3: launch.template operator()<3>(); break;
// 8327 <-> 531
case 4: launch.template operator()<4>(); break;
// 8328 <-> 532
case 5: launch.template operator()<5>(); break;
// 8329 <-> 533
case 6: launch.template operator()<6>(); break;
// 8330 <-> 534
case 7: launch.template operator()<7>(); break;
```
### `superroc` `src/core/rocm_fp4/superroc_fp4_gemv_q8.hip:8324` ↔ `crucible` `engine/model/deepseekv41/decode_fused.h:315` (5 строк)
```cpp
// 8324 <-> 315
case 1: launch.template operator()<1>(); break;
// 8325 <-> 316
case 2: launch.template operator()<2>(); break;
// 8326 <-> 317
case 3: launch.template operator()<3>(); break;
// 8327 <-> 318
case 4: launch.template operator()<4>(); break;
// 8328 <-> 319
case 5: launch.template operator()<5>(); break;
```
### `basalt` `src/kernels/cuda/router.cu:639` ↔ `crucible` `engine/model/deepseekv41/decode_fused.h:315` (4 строк)
```cpp
// 639 <-> 315
case 1: launch.template operator()<1>(); break;
// 640 <-> 316
case 2: launch.template operator()<2>(); break;
// 641 <-> 317
case 3: launch.template operator()<3>(); break;
// 642 <-> 318
case 4: launch.template operator()<4>(); break;
```
### `basalt` `src/kernels/cuda/router.cu:639` ↔ `crucible` `engine/model/deepseekv41/gpu_model.h:525` (4 строк)
```cpp
// 639 <-> 525
case 1: launch.template operator()<1>(); break;
// 640 <-> 527
case 2: launch.template operator()<2>(); break;
// 641 <-> 529
case 3: launch.template operator()<3>(); break;
// 642 <-> 531
case 4: launch.template operator()<4>(); break;
```
### `basalt` `tools/convert/test_convert_glm5next.py:568` ↔ `crucible` `tests/test_crucible_cli.py:327` (4 строк)
```cpp
// 568 <-> 327
with self.assertRaises(SystemExit) as cm:
// 574 <-> 327
with self.assertRaises(SystemExit) as cm:
// 580 <-> 327
with self.assertRaises(SystemExit) as cm:
// 586 <-> 327
with self.assertRaises(SystemExit) as cm:
```
### `basalt` `tools/convert/test_convert_glm5next.py:568` ↔ `crucible` `tools/tests/test_route_bias_fit.py:395` (4 строк)
```cpp
// 568 <-> 395
with self.assertRaises(SystemExit) as cm:
// 574 <-> 395
with self.assertRaises(SystemExit) as cm:
// 580 <-> 395
with self.assertRaises(SystemExit) as cm:
// 586 <-> 395
with self.assertRaises(SystemExit) as cm:
```
### `gufo` `src/models/nemochonk_nano/tests/oracle/nemochonk_vision_reference.py:89` ↔ `crucible` `tests/nemochonk/test_vision_parity.py:66` (4 строк)
```cpp
// 89 <-> 66
freqs = 1.0 / (theta ** (torch.arange(0, dim, 2).float() / dim))
// 92 <-> 69
freqs_h = torch.outer(h, freqs[::2]).float()
// 93 <-> 70
freqs_w = torch.outer(w, freqs[1::2]).float()
// 101 <-> 75
return torch.view_as_real(torch.polar(torch.ones_like(freqs_2d), freqs_2d))
```
### `SnowLLM` `tests/test_build_wheel.py:138` ↔ `crucible` `bench/suite/test_gate_process.py:42` (4 строк)
```cpp
// 138 <-> 42
self.assertNotEqual(result.returncode, 0)
// 145 <-> 42
self.assertNotEqual(result.returncode, 0)
// 151 <-> 42
self.assertNotEqual(result.returncode, 0)
// 159 <-> 42
self.assertNotEqual(result.returncode, 0)
```
### `SnowLLM` `tests/test_build_wheel.py:138` ↔ `crucible` `tests/test_bench_build.py:47` (4 строк)
```cpp
// 138 <-> 47
self.assertNotEqual(result.returncode, 0)
// 145 <-> 47
self.assertNotEqual(result.returncode, 0)
// 151 <-> 47
self.assertNotEqual(result.returncode, 0)
// 159 <-> 47
self.assertNotEqual(result.returncode, 0)
```
### `superroc` `src/models/inkling2/dspark/dspark_gpu.hip:385` ↔ `crucible` `engine/model/glm5next/gpu_head_screen.h:245` (4 строк)
```cpp
// 385 <-> 245
const int i = static_cast<int>(blockIdx.x * blockDim.x + threadIdx.x);
// 393 <-> 245
const int i = static_cast<int>(blockIdx.x * blockDim.x + threadIdx.x);
// 401 <-> 245
const int i = static_cast<int>(blockIdx.x * blockDim.x + threadIdx.x);
// 413 <-> 245
const int i = static_cast<int>(blockIdx.x * blockDim.x + threadIdx.x);
```
### `superroc` `tests/models/qwen/hip/moe_routed_f16_repeat_test.cpp:896` ↔ `crucible` `bench/gdn_verify.hip:410` (4 строк)
```cpp
// 896 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
// 902 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
// 912 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
// 917 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
```
### `warpgrid` `src/pp_comm.hpp:5116` ↔ `crucible` `engine/runtime/tap_segment_writer.h:746` (4 строк)
```cpp
// 5116 <-> 746
for (size_t i = 0; i < entries.size(); ++i) {
// 5123 <-> 746
for (size_t i = 0; i < entries.size(); ++i) {
// 5132 <-> 746
for (size_t i = 0; i < entries.size(); ++i) {
// 5144 <-> 746
for (size_t i = 0; i < entries.size(); ++i) {
```
### `warpgrid` `src/pp_comm.hpp:5116` ↔ `crucible` `engine/runtime/state_disk_io.h:259` (4 строк)
```cpp
// 5116 <-> 259
for (size_t i = 0; i < entries.size(); ++i) {
// 5123 <-> 259
for (size_t i = 0; i < entries.size(); ++i) {
// 5132 <-> 259
for (size_t i = 0; i < entries.size(); ++i) {
// 5144 <-> 259
for (size_t i = 0; i < entries.size(); ++i) {
```
### `basalt` `serve/tests/test_documents.py:249` ↔ `crucible` `tests/test_crucible_machine.py:103` (3 строк)
```cpp
// 249 <-> 103
with self.assertRaises(ValueError) as e:
// 256 <-> 103
with self.assertRaises(ValueError) as e:
// 259 <-> 103
with self.assertRaises(ValueError) as e:
```
### `basalt` `serve/tests/test_documents.py:681` ↔ `crucible` `tests/test_crucible_machine.py:103` (3 строк)
```cpp
// 681 <-> 103
with self.assertRaises(ValueError) as e:
// 686 <-> 103
with self.assertRaises(ValueError) as e:
// 691 <-> 103
with self.assertRaises(ValueError) as e:
```
### `basalt` `tools/convert/test_from_exl3.py:314` ↔ `crucible` `tests/test_crucible_cli.py:327` (3 строк)
```cpp
// 314 <-> 327
with self.assertRaises(SystemExit) as cm:
// 318 <-> 327
with self.assertRaises(SystemExit) as cm:
// 328 <-> 327
with self.assertRaises(SystemExit) as cm:
```
### `basalt` `tools/convert/test_from_exl3.py:314` ↔ `crucible` `tools/tests/test_route_bias_fit.py:395` (3 строк)
```cpp
// 314 <-> 395
with self.assertRaises(SystemExit) as cm:
// 318 <-> 395
with self.assertRaises(SystemExit) as cm:
// 328 <-> 395
with self.assertRaises(SystemExit) as cm:
```
### `gufo` `src/ext/extension_manager/src/model/arguments.rs:19` ↔ `crucible` `rust/crucible-server/src/draft_capture/mod.rs:66` (3 строк)
```cpp
// 19 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 27 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 39 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/ext/extension_manager/src/model/arguments.rs:19` ↔ `crucible` `rust/crucible-server/src/pro/strategy.rs:8` (3 строк)
```cpp
// 19 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 27 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 39 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/families/qwen/qwen4exp_engine/rocm/kernels_small_gemm.hip.cpp:432` ↔ `crucible` `engine/model/inkling2/gpu_slot_attention.h:62` (3 строк)
```cpp
// 432 <-> 62
launch.template operator()<true, true>();
// 439 <-> 68
launch.template operator()<true, false>();
// 441 <-> 70
launch.template operator()<false, false>();
```
### `gufo` `src/formats/png/src/decode.rs:18` ↔ `crucible` `rust/crucible-server/src/draft_capture/mod.rs:66` (3 строк)
```cpp
// 18 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 24 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 30 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/formats/png/src/decode.rs:18` ↔ `crucible` `rust/crucible-server/src/pro/strategy.rs:8` (3 строк)
```cpp
// 18 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 24 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 30 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/serving/embed/src/request.rs:4` ↔ `crucible` `rust/crucible-server/src/draft_capture/mod.rs:66` (3 строк)
```cpp
// 4 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 8 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 19 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/serving/embed/src/request.rs:4` ↔ `crucible` `rust/crucible-server/src/pro/strategy.rs:8` (3 строк)
```cpp
// 4 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 8 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 19 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/serving/text/generation_parse/src/config.rs:8` ↔ `crucible` `rust/crucible-server/src/draft_capture/mod.rs:66` (3 строк)
```cpp
// 8 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 19 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 26 <-> 66
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `gufo` `src/serving/text/generation_parse/src/config.rs:8` ↔ `crucible` `rust/crucible-server/src/pro/strategy.rs:8` (3 строк)
```cpp
// 8 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 19 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
// 26 <-> 8
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
```
### `libosmos` `oracle/ref.py:87` ↔ `crucible` `tests/deepseekv41/test_deepseekv41_reference_parity.py:163` (3 строк)
```cpp
// 87 <-> 163
freqs = 1.0 / (base ** (torch.arange(0, dim, 2, dtype=torch.float32) / dim))
// 93 <-> 170
ramp = ((torch.arange(dim // 2, dtype=torch.float32) - low) / max(high - low, 1e-3)).clamp(0, 1)
// 95 <-> 172
freqs = freqs / factor * (1 - smooth) + freqs * smooth
```
### `superroc` `src/core/rocm_fp4/superroc_fp4_gemv_q8.hip:2987` ↔ `crucible` `engine/model/deepseekv41/decode_fused.h:315` (3 строк)
```cpp
// 2987 <-> 315
case 1: launch.template operator()<1>(); break;
// 2988 <-> 316
case 2: launch.template operator()<2>(); break;
// 2989 <-> 317
case 3: launch.template operator()<3>(); break;
```
### `superroc` `src/core/rocm_fp4/superroc_fp4_gemv_q8.hip:2987` ↔ `crucible` `engine/model/deepseekv41/gpu_model.h:525` (3 строк)
```cpp
// 2987 <-> 525
case 1: launch.template operator()<1>(); break;
// 2988 <-> 527
case 2: launch.template operator()<2>(); break;
// 2989 <-> 529
case 3: launch.template operator()<3>(); break;
```
### `superroc` `tests/models/qwen/hip/moe_routed_f16_repeat_test.cpp:1220` ↔ `crucible` `bench/gdn_verify.hip:400` (3 строк)
```cpp
// 1220 <-> 400
HIP_CHECK(hipStreamCreateWithFlags(&stream, hipStreamNonBlocking));
// 1227 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
// 1231 <-> 410
HIP_CHECK(hipStreamSynchronize(stream));
```

## 3. Редкие hex-константы (в crucible + 1–2 репах, топ 40)

| Hex | В crucible | В других репах |
| :--- | :--- | :--- |
| `0x04034b50` | `tests/test_sec_tools_fetch_and_leak.py:624` | `radiance`:`core/format/torch_zip.cpp:100` |
| `0x0c080604` | `engine/model/nemochonk/linear.hip:75` | `HTR-Loom-Serve-DeepSeek`:`tools/kernelgen/gen_b1.py:1427` |
| `0x3fe0000000000000` | `rust/crucible-server/src/metrics_py_vectors.rs:69` | `hrx-system`:`loom/src/loom/transforms/math/elementwise_program.c:524` |
| `0x3ff0000000000000` | `rust/crucible-server/src/metrics_py_vectors.rs:16` | `hrx-system`:`loom/py/loom/format/bytecode/reader_test.py:2322` |
| `0xfedcba9876543210` | `rust/crucible-server/tests/draft_capture.rs:80` | `hrx-system`:`libamdf/cts/gpu/util/program_atomic_fixture.h:33` |
| `0x02014b50` | `tests/test_sec_tools_fetch_and_leak.py:629` | `basalt`:`serve/tests/test_documents.py:698`, `radiance`:`core/format/torch_zip.cpp:67` |
| `0x06054b50` | `tests/test_sec_tools_fetch_and_leak.py:633` | `basalt`:`serve/tests/test_documents.py:700`, `radiance`:`core/format/torch_zip.cpp:41` |
| `0x3b603b60` | `ref/exl3_ref.py:114` | `exllamav3`:`tests/kernels/portability/test_ptx_portable.py:45`, `libosmos`:`oracle/exl3_torch.py:66` |
| `0x3f000000` | `tests/test_kv_raw_window.py:7` | `basalt`:`tools/convert/quant_codecs.py:78`, `hrx-system`:`loom/src/loom/transforms/math/elementwise_program.c:96` |
| `0x3f808000` | `tests/test_fetch_qwen4_mtp_bf16.py:418` | `basalt`:`tools/convert/test_checkpoint.py:818`, `radiance`:`tests/ref_test.cpp:4831` |
| `0x3f818000` | `tests/test_fetch_qwen4_mtp_bf16.py:419` | `basalt`:`tools/convert/test_checkpoint.py:818`, `radiance`:`tests/ref_test.cpp:4832` |
| `0x64006400` | `engine/layers/prefill_moe_tile.h:277` | `HTR-Loom-Serve-DeepSeek`:`tools/kernelgen/gen_htr_w11_loom.py:39`, `napkin`:`kernels/native/gfx1151/f3_saida/w8a16_device.h:53` |
| `0x7f800001` | `bench/moe_sg_engine.hip:13` | `basalt`:`include/basalt/kernels/bf16_bits.hpp:32`, `talus-public`:`include/strata/kernels/bf16_bits.hpp:33` |
| `0x7ff0000000000000` | `rust/crucible-server/src/metrics_py_vectors.rs:67` | `basalt`:`tools/convert/fp8_fp4_codecs.py:68`, `hrx-system`:`loom/py/loom/format/cxx/context.py:908` |

## 4. Топ-60 подозрительных пар коммитов (другая репа -> crucible за 0..48 ч)

| Score | Лаг (ч) | Источник -> Crucible (UTC) | Общие редкие токены |
| ---: | ---: | :--- | :--- |
| 17.8 | 17.6 | **`faf`** `03a5147` (2026-12-29 19:27 UTC): Replace lm_head_2s with Subspace-Deflated Split-RaBitQ verify head (z=8.5)<br>**`crucible`** `dc8bf176` (2026-12-30 13:01 UTC): feat(head-screen): add clean-room subspace-deflated Split-RaBitQ for sampled decode ( | `split-rabitq, subspace-deflated` |
| 16.5 | 39.5 | **`warpgrid`** `6a65243` (2026-12-21 22:52 UTC): close(task): Optimize ROCm NemoChonk EXL3 prefill on gfx1151 (GPU-grouped WMMA MoE) [<br>**`crucible`** `27806dca` (2026-12-23 14:25 UTC): perf(muse_glimmer): optimize EXL3 decode, WMMA prefill, attention, and HIP Graphs (#3 | `exl3, optimize, wmma` |
| 14.9 | 47.8 | **`libosmos`** `903a4d53` (2026-12-26 17:20 UTC): api: read Claude Code's system turns, xhigh effort and tool_reference results on /v1/<br>**`crucible`** `d64cd514` (2026-12-28 17:08 UTC): feat: accept context_management, defer_loading, and tool_reference on /v1/messages (# | `messages, tool_reference` |
| 14.6 | 12.0 | **`warpgrid`** `7aa7697` (2026-12-28 16:31 UTC): close(task): fix(muse): normalize ATEM tool names against declared tools and verify c<br>**`crucible`** `75758d26` (2026-12-29 04:29 UTC): fix(server,chat,tools): align safetensors caps, Muse-Glimmer ignore_eos, template I/O | `chat, template, tools` |
| 14.5 | 30.6 | **`basalt`** `0cb6cfb59` (2026-12-26 16:25 UTC): hy4flash: retain the late attention projections during read-ahead<br>**`crucible`** `ecafd9e2` (2026-12-27 23:04 UTC): perf(hy4flash): reuse attention tiles and pair EXL3 decode projections (#503) | `attention, hy4flash, projections` |
| 14.3 | 24.0 | **`basalt`** `aaec0942c` (2026-12-15 02:35 UTC): docs: link the published DeepSeek-V4.1-Flash-1214 UD-IQ1_M pack<br>**`crucible`** `ef36ebe6` (2026-12-16 02:32 UTC): release: v0.44.31 DeepSeek-V4.1-Flash-1214, native FP4/FP8 1M KV, standalone slugs an | `1-flash-1214, deepseek-v4` |
| 13.7 | 7.7 | **`basalt`** `122099d45` (2026-12-23 02:10 UTC): community: add Muse-Glimmer-1.5-30B Q8_0 on RTX 5090 (#4151)<br>**`crucible`** `d643bbb7` (2026-12-23 09:54 UTC): feat(muse_glimmer): add Meta Muse-Glimmer-1.5-30B EXL3 and DFlash2 plugin (#333) | `5-30b, muse-glimmer-1` |
| 13.4 | 9.8 | **`warpgrid`** `7aa7697` (2026-12-28 16:31 UTC): close(task): fix(muse): normalize ATEM tool names against declared tools and verify c<br>**`crucible`** `386e49e0` (2026-12-29 02:20 UTC): fix(chat,pro): enforce linear parsers, iterative ATEM XML, NemoChonk caps, and -pro b | `atem, chat` |
| 13.4 | 16.2 | **`warpgrid`** `7035b07` (2026-12-15 18:00 UTC): feat(jetson): integrated memory, NVMe expert streaming & Q3/Q2 v1-v3 optimizations<br>**`crucible`** `77ac2899` (2026-12-16 10:12 UTC): release: v0.44.32 Flash-Next decode optimizations, operational hardening, NVMe doctor | `nvme, optimizations` |
| 13.3 | 35.8 | **`exllamav3`** `d5b32501` (2026-12-24 18:23 UTC): Merge PR #787: Support user-only prompts in the chat template inspector<br>**`crucible`** `53fd6519` (2026-12-26 06:14 UTC): feat(hy4flash): add Hy4.1-flash EXL3 schema, pack inspector, oracle, HIP parity, and  | `chat, inspector` |
| 13.1 | 13.0 | **`warpgrid`** `31f0303` (2026-12-29 01:44 UTC): close(task): feat(server): add Anthropic /v1/messages API, /v1/messages/count_tokens,<br>**`crucible`** `f5745cd5` (2026-12-29 14:42 UTC): test(formal): verify Anthropic Messages streaming and JSON replies with Quint (#635) | `anthropic, messages` |
| 12.9 | 38.3 | **`basalt`** `8d428d5fa` (2026-12-26 17:15 UTC): community: GLM-5.3-Flash UD-Q4_K_XL on RTX 5090 + RTX 5080 (peer) (#4562)<br>**`crucible`** `45c6dc5a` (2026-12-28 07:34 UTC): docs: verify GLM-5.3-Flash guides, unified paged KV, and module charter (#536) | `3-flash, glm-5` |
| 12.7 | 7.5 | **`warpgrid`** `f812da9` (2026-12-29 01:49 UTC): close(bug): Keep chat completion JSON and streaming deltas valid UTF-8 [c805f3ff-0cf7<br>**`crucible`** `e71dd22c` (2026-12-29 09:21 UTC): fix(chat): preserve XML call deltas across splits and close streams at EOF (#623) | `chat, deltas` |
| 12.6 | 13.5 | **`warpgrid`** `7e81380` (2026-12-27 22:01 UTC): close(task): Harden text/fenced tool_call quoted-string parsing and Muse ATEM / think<br>**`crucible`** `4a9650d5` (2026-12-28 11:29 UTC): fix: harden HTTP header parsing, framing, per-client rate limits, reply ownership, an | `harden, parsing` |
| 12.6 | 19.0 | **`libosmos`** `f6fceac6` (2026-12-27 16:30 UTC): chat,api: harden cross-dialect tool-call parsing, schema coercion, and namespaces<br>**`crucible`** `4a9650d5` (2026-12-28 11:29 UTC): fix: harden HTTP header parsing, framing, per-client rate limits, reply ownership, an | `harden, parsing` |
| 12.5 | 19.1 | **`HTR-Loom-Serve-DeepSeek`** `90fa0ab` (2026-12-29 15:08 UTC): Wave 20B: DSpark 1-graph capture + fused RoPE/Attn BF16 + 128-row Markov Q4 v2 (-0.26<br>**`crucible`** `1de4944e` (2026-12-30 10:15 UTC): perf: compact certified EXL3 head support and fuse DSpark Markov prefix (#669) | `dspark, markov` |
| 12.5 | 31.1 | **`basalt`** `6b17f8be0` (2026-12-18 12:56 UTC): serve: re-advertise tools found by tool_search, keeping their namespace<br>**`crucible`** `34b3b8d2` (2026-12-19 20:03 UTC): feat(responses): accept Codex namespace tools and omit default cached web search (#18 | `namespace, tools` |
| 12.4 | 21.4 | **`basalt`** `eaa4a0a75` (2026-12-27 13:28 UTC): grammar: keep call control tokens out of open JSON strings<br>**`crucible`** `4788c69e` (2026-12-28 10:50 UTC): fix: keep split control strings in client content as text (#560) | `control, strings` |
| 12.4 | 7.0 | **`halogen-flash-server`** `2be4932` (2026-12-29 16:49 UTC): 0.27.0: LoRA adapters on Loom programs, picked per request; more room for reasoning i<br>**`crucible`** `faf25ae7` (2026-12-29 23:52 UTC): feat: validate and size PEFT LoRA adapters and expose their identity (#657) | `adapters, lora` |
| 12.4 | 27.8 | **`gufo`** `8c393860` (2026-12-28 20:03 UTC): feat(nemochonk): support per-request LoRA adapters for NemoChonk Nano (#2639)<br>**`crucible`** `faf25ae7` (2026-12-29 23:52 UTC): feat: validate and size PEFT LoRA adapters and expose their identity (#657) | `adapters, lora` |
| 12.3 | 1.9 | **`hrx-system`** `7834310bd6` (2026-12-17 22:35 UTC): [Runtime] Honor grapheme and prefix rules in Precompiled normalization<br>**`crucible`** `8dd81630` (2026-12-18 00:31 UTC): release: v0.46.1 (NemoChonk native prefix cache & in-slot resume, default coupled sam | `normalization, prefix` |
| 12.3 | 29.2 | **`warpgrid`** `c882dea` (2026-12-07 20:34 UTC): close(story): Address EPIC review findings: comparison identity, server version, samp<br>**`crucible`** `e6f95c9f` (2026-12-09 01:48 UTC): fix: resolve Round 1 review findings for BF16 ik_pool and persistent decode | `findings, review` |
| 12.3 | 29.4 | **`warpgrid`** `c882dea` (2026-12-07 20:34 UTC): close(story): Address EPIC review findings: comparison identity, server version, samp<br>**`crucible`** `5b789e9a` (2026-12-09 01:57 UTC): fix: resolve Round 1 review findings for 16-stream concurrency prep | `findings, review` |
| 12.2 | 22.0 | **`libosmos`** `c6183c71` (2026-12-13 19:29 UTC): dflash2: v0.29.0 rebase hardening and causal tiled/multi-lane 0-ULP parity tests<br>**`crucible`** `049762bb` (2026-12-14 17:30 UTC): release: v0.44.26 (GLM-5.3 MTP-7/WMMA MLA, calibrated Qwen4 DFlash2/GDN/HC, updater h | `dflash2, hardening` |
| 12.1 | 40.8 | **`hrx-system`** `2aa946bf1f` (2026-12-18 22:48 UTC): [Runtime] Reduce tokenizer split and BPE word lookup costs (#4112)<br>**`crucible`** `ab1b98a5` (2026-12-20 15:36 UTC): perf: reduce DeepSeek V4.1 startup, expert load and checkpoint costs (#217) | `costs, reduce` |
| 11.9 | 25.8 | **`warpgrid`** `b05d613` (2026-12-28 18:54 UTC): close(task): perf(qwen4-rocm): Strix Halo gfx1151 Wave 1 hill-climb (NVFP4 dedup, Del<br>**`crucible`** `8bb0d27d` (2026-12-29 20:41 UTC): feat(spec-train): add TorchSpec v2 dedup, TSV2 segment store, and Qwen4 DFlash2 QAT r | `dedup, dflash2` |
| 11.9 | 14.9 | **`libosmos`** `e1095b3b` (2026-12-29 02:13 UTC): Harden DONE parsing, --draft-widths validation, draft.h, and fq4_mat_bytes<br>**`crucible`** `4bd6959c` (2026-12-29 17:07 UTC): fix(cli): harden UMA weight validation, memory-fit bounds, and fail-closed admission  | `harden, validation` |
| 11.8 | 22.1 | **`basalt`** `d6c2ee391` (2026-12-22 00:10 UTC): qwen4: cover wide windows across the selection threshold<br>**`crucible`** `cf650a51` (2026-12-22 22:18 UTC): perf(deepseekv41): add 7-63 row wide decode kernels and 0.5 DSpark confidence thresho | `threshold, wide` |
| 11.8 | 20.2 | **`libosmos`** `eb10daa2` (2026-12-04 04:26 UTC): docs: 0.23.0 MiniCPM5 benchmarks, README tables, CHANGELOG, and charts<br>**`crucible`** `66bd6f77` (2026-12-05 00:37 UTC): feat: v0.42.6 (reproducible 4K-to-1M benchmark charts and tables, bench_prompts.py) | `charts, tables` |
| 11.8 | 4.4 | **`basalt`** `86f1358da` (2026-12-14 17:00 UTC): community: add DeepSeek-V4.1-Flash STQ-2.750bpw RTX PRO 6000 Max-Q runs (v0.7.3) (#26<br>**`crucible`** `eb6961d8` (2026-12-14 21:27 UTC): release: v0.44.27 (DeepSeek-V4.1-Flash 5th bundled plugin and 4-to-5 upgrade bridge)  | `1-flash, deepseek-v4` |
| 11.8 | 13.5 | **`basalt`** `86f1358da` (2026-12-14 17:00 UTC): community: add DeepSeek-V4.1-Flash STQ-2.750bpw RTX PRO 6000 Max-Q runs (v0.7.3) (#26<br>**`crucible`** `fe67437a` (2026-12-15 06:32 UTC): release: v0.44.28 (DeepSeek-V4.1-Flash README mainline, five-family head_screen, Flas | `1-flash, deepseek-v4` |
| 11.8 | 19.9 | **`warpgrid`** `3596a05` (2026-12-14 01:33 UTC): docs(benchmarks): add v0.8.5 DeepSeek-V4.1-Flash EXL3 3.07 bpw + Cold-MoE numbers<br>**`crucible`** `eb6961d8` (2026-12-14 21:27 UTC): release: v0.44.27 (DeepSeek-V4.1-Flash 5th bundled plugin and 4-to-5 upgrade bridge)  | `1-flash, deepseek-v4` |
| 11.8 | 29.0 | **`warpgrid`** `3596a05` (2026-12-14 01:33 UTC): docs(benchmarks): add v0.8.5 DeepSeek-V4.1-Flash EXL3 3.07 bpw + Cold-MoE numbers<br>**`crucible`** `fe67437a` (2026-12-15 06:32 UTC): release: v0.44.28 (DeepSeek-V4.1-Flash README mainline, five-family head_screen, Flas | `1-flash, deepseek-v4` |
| 11.7 | 7.6 | **`libosmos`** `df95305b` (2026-12-22 20:13 UTC): docs: refresh AMD Strix Halo Muse-Glimmer-1.5 charts and README tables for v0.35.4<br>**`crucible`** `c58d571a` (2026-12-23 03:49 UTC): docs(benchmarks): refresh unified v0.53.0 five-family sweep and SVG charts (#321) | `charts, refresh` |
| 11.7 | 23.8 | **`libosmos`** `2948bfd2` (2026-12-24 19:45 UTC): docs: refresh Blackwell (1x & 2x RTX 5090) tables and charts for v0.37.1<br>**`crucible`** `931e6caa` (2026-12-25 19:33 UTC): docs(benchmarks): refresh unified v0.58.2 five-family sweep and SVG charts (#435) | `charts, refresh` |
| 11.6 | 5.6 | **`basalt`** `faaf72df1` (2026-12-09 15:35 UTC): qwen4exp: bucket zero-doorbell batch graphs and fix warm budget<br>**`crucible`** `b117e4d1` (2026-12-09 21:10 UTC): fix(glm5next): enforce 1.76 GiB UMA slot budget, warm MTP KV, and harden GPU runtime | `budget, warm` |
| 11.6 | 8.2 | **`warpgrid`** `3236ff6` (2026-12-29 12:17 UTC): close(task): nemochonk: page CUDA KV via shared block tables and harden paged paths (<br>**`crucible`** `2a294215` (2026-12-29 20:27 UTC): fix(engine): harden GLM-5.3 paged KV, DeepSeek-V4.1 expert store, and BatchSession Op | `harden, paged` |
| 11.5 | 22.5 | **`libosmos`** `34cdcd24` (2026-12-21 19:23 UTC): engine: harden all 8 model families, multi-GPU paths, and state serialization (v0.35.<br>**`crucible`** `b2eadbfd` (2026-12-22 17:53 UTC): fix(tools): harden drifted tool-call recovery, stop boundaries, and null client field | `families, harden` |
| 11.5 | 17.9 | **`libosmos`** `f6fceac6` (2026-12-27 16:30 UTC): chat,api: harden cross-dialect tool-call parsing, schema coercion, and namespaces<br>**`crucible`** `7a347fbe` (2026-12-28 10:24 UTC): fix: harden regex grammar limits, responses tool caps, and schema budgets (#559) | `harden, schema` |
| 11.5 | 25.1 | **`libosmos`** `f6fceac6` (2026-12-27 16:30 UTC): chat,api: harden cross-dialect tool-call parsing, schema coercion, and namespaces<br>**`crucible`** `17cd0822` (2026-12-28 17:38 UTC): fix: harden KLD reference staging, checkpoints, schema, and Qwen4 file reads (#574) | `harden, schema` |
| 11.5 | 30.6 | **`basalt`** `e7e233555` (2026-12-28 04:38 UTC): serve: preserve strict tool schemas on Messages and Responses<br>**`crucible`** `bd9ca03c` (2026-12-29 11:13 UTC): fix(server): bound raw-text anyOf DAG expansion and validate strict tool roots (#627) | `strict, tool` |
| 11.4 | 35.5 | **`warpgrid`** `568cd81` (2026-12-21 22:22 UTC): perf(rocm): optimize Muse-Glimmer-1.5-30B-NVFP4 decode, M<=16 fused GEMV, HIP graphs,<br>**`crucible`** `d643bbb7` (2026-12-23 09:54 UTC): feat(muse_glimmer): add Meta Muse-Glimmer-1.5-30B EXL3 and DFlash2 plugin (#333) | `dflash2, muse-glimmer-1` |
| 11.2 | 8.8 | **`faf`** `95c02c0` (2026-12-09 14:34 UTC): fix(spec): suffix drafting - a chain must beat the head's own rounds, from its full c<br>**`crucible`** `92f7b09a` (2026-12-09 23:23 UTC): perf(glm5next): multi-step MTP spec=3 draft chain, 2-block kpool rollback, and switch | `chain, spec` |
| 11.2 | 8.8 | **`faf-archive`** `95c02c0` (2026-12-09 14:34 UTC): fix(spec): suffix drafting - a chain must beat the head's own rounds, from its full c<br>**`crucible`** `92f7b09a` (2026-12-09 23:23 UTC): perf(glm5next): multi-step MTP spec=3 draft chain, 2-block kpool rollback, and switch | `chain, spec` |
| 11.1 | 8.2 | **`radiance`** `da52bc85` (2026-10-23 11:24 UTC): review fixes of the block drafter's short block (independent review)<br>**`crucible`** `a8ab654a` (2026-10-23 19:36 UTC): fix: review fixes for --min-thinking-tokens and --host | `fixes, review` |
| 11.1 | 4.8 | **`basalt`** `04a67742d` (2026-12-26 09:39 UTC): qwen4exp: a slot's thinking temperature of 0 counts as greedy<br>**`crucible`** `82a49262` (2026-12-26 14:27 UTC): fix: keep greedy decode fast with the thinking loop guard (#463) | `greedy, thinking` |
