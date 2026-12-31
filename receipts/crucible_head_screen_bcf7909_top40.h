// GPU-quantized 2-bit front-ordered EXL3 lm_head screen + sparse exact EXL3 block-128 rescore.
// Lives inside engine/exl3/ to preserve the EXL3 format seam (Wht128 and svh stay in engine/exl3/).
// Off unconditionally under CRUCIBLE_EXACT=1, LoRA, grammar, logprobs, unrestricted top_k=0, or tight UMA.
#pragma once

#include <algorithm>
#include <cstddef>
#include <cstdint>
#include <stdexcept>
#include <vector>

#include <hip/hip_fp16.h>
#include <hip/hip_runtime.h>

#include "head_screen_api.h"
#include "head_screen_confidence.h"
#include "../gfx1151/common.h"

#if !defined(MODULAR_BUILD) || defined(MODULAR_HEAD_SCREEN_TU)
#include "../gfx1151/prefill_wmma.h"
#include "exl3.h"
#include "front_order.h"
#endif

namespace crucible {

// Inkling keeps its K6 head in engine order. The physical stride includes 1,030 padding rows.
inline constexpr int kHeadScreenDimInkling2 = 36 * kHeadScreenGroupSize;
inline constexpr int kHeadScreenInkling2Tokens = 200058;
inline constexpr int kHeadScreenInkling2Stride = 201088;

constexpr bool HeadScreenSupportsEngineOrder(int I, int O, int K) {
  return I == kHeadScreenDimInkling2 && O == kHeadScreenInkling2Stride && K == 6;
}

#if !defined(MODULAR_BUILD) || defined(MODULAR_HEAD_SCREEN_TU)

// Exact EXL3 input transform for R rows: xh[r] = fp16(WHT128(fp16(fp16(src[r]) * suh)) * kHadNorm).
// Empty argument packs keep the original kernel descriptors when confidence is off.
template <bool Conf = false, class... Extra>
