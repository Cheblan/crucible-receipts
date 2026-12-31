# Аудит заимствований и точности: `jaedync/crucible-strix-halo` vs `Cheblan/faf` (+ `faf-archive`)

Дата сбора: **2026-12-31** (UTC-даты коммитов проверены через GitHub API и локальные git-репозитории).
Снимок `crucible-strix-halo`: `306c40b` (`main`, Apache-2.0).
Снимок `Cheblan/faf`: `0292bd3` (`origin/main`, AGPL-3.0).

---

## 1. Главный эпизод: `Subspace-Deflated Split-RaBitQ` (4 ч 41 мин, 0 кредитов)

### Таймлайн (UTC)

| Дата / время (UTC) | Репозиторий | Коммит / PR | Описание |
| :--- | :--- | :--- | :--- |
| `2026-12-29 19:33` | `Cheblan/faf` | `3ee9138` (**PR #93**) | *Replace `lm_head_2s` with Subspace-Deflated Split-RaBitQ verify head* (`z = 8.5`, `~2^-52`, Act-PCA subspace deflation, nested Stage 0/2, exact Q8 rescore + full-Q8 fallback) |
| `2026-12-30 05:25` | `Cheblan/faf` | `45f4ed7` (**PR #98**) | `abliter8-ai/feat/rabitq-tail-audit`: 3-Halo `3.256T` pairs/stage (`6.512T` total stage evals) tail audit |
| `2026-12-30 08:20` | `Cheblan/faf` | `92ebaf2` (**PR #100**) | **`docs/SPLIT_RABITQ.md`**: полная техническая записка с математикой, `gfx1151` пайплайном и данными аудита |
| `2026-12-30 13:01` | `jaedync/crucible-strix-halo` | `dc8bf17` (**PR #672**) | **`feat(head-screen): add clean-room subspace-deflated Split-RaBitQ for sampled decode`** |

### Что совпадает 1 в 1 (и отсутствует в базовом `gufo`)
В `PR #672` (`dc8bf17`) и `engine/exl3/rabitq_policy.h`:
- Дословное название: **`Subspace-Deflated Split-RaBitQ`**
- Константа порога: **`kZ = 8.5f`** (`engine/exl3/rabitq_policy.h:11`)
- **FP64 orthonormal activation-PCA subspace deflation** (вместо одного mean-вектора)
- **3-round orthogonal 512-point FWHT rotation**
- **Nested 1-bit Stage 0 / 2-bit Stage 2 Split-RaBitQ residual bounds**
- **Standalone tail audit harness** (`bench/rabitq/`, `bench/rabitq_pca.py`)
- Exact Stage 3 rescore + full-head fallback

### Атрибуция в `PR #672`
- Проверены тело `PR #672`, сообщение коммита `dc8bf17` и grep по всему дереву `crucible-strix-halo`.
- Указано **только**: `derived from arXiv:2405.12497, arXiv:2409.09913, and arXiv:2610.02652`.
- **0 упоминаний** `Cheblan/faf`, `PR #93`, `PR #98`, `PR #100`, `docs/SPLIT_RABITQ.md`.
- При этом `crucible-strix-halo` знает о существовании `faf`: в `tools/rival/README.md:45` прямо забенчен `FAF 3f0a8a1`.

### Почему `v2:<PCA file>` у Crucible ещё не в дефолте
- Смержен 30 дек в `13:01 UTC`.
- В `engine/switches.h:64`: работает только для **single-row** EXL3 и Nano decode (нет батчинга/мультислота).
- Требует внешний ручной `v2:<PCA file>` без авто-генерации/поставляемого кэша.
- Нет эквивалента 21-часового аудита на триллионах пар.

---

## 2. Полный паттерн совпадений по датам (`faf-archive` / `faf` -> `crucible-strix-halo`)

| Фича | `faf-archive` / `faf` (раньше) | `crucible-strix-halo` (позже) | Лаг | Кредит `faf` |
| :--- | :--- | :--- | :---: | :---: |
| **Two-Stage Act-PCA `lm_head`** (`draft2s`/`lm2s`) | `2026-11-27 19:29 UTC` (`faf-archive` **PR #10**) | `2026-12-15` (`head_screen`, `fe67437`) / `2026-12-30` (`v2:<PCA>`, **PR #672**) | 18-33 дня | 0 |
| **`Panel16` / `ExpertPanel` / `DensePanel`** | `2026-12-05 / 12-06` (`faf-archive` **PR #22, #23**) | `2026-12-17` (`v0.46.0`, `CHANGELOG.md:1022`) | 11 дней | 0 |
| **`KvPagePool`** (разные реализации: static slab vs dynamic segments) | `2026-12-10 08:14 UTC` (`faf-archive` `965a68f`) | `2026-12-18 22:03 UTC` (`e2fb9ab8`, **PR #151**) | 8.6 дня | 0 |
| **Mid-prefill recurrent / GDN checkpoints** | `2026-12-10 11:27 UTC` (`faf-archive` **PR #57, #58**) | `2026-12-24 00:12 UTC` (`0e82cb1`, **PR #362**, по **#347** от `raidzx`) | 14 дней | 0 *(фичреквест юзера, снято как обвинение)* |
| **Exact periodic `tool-loop-guard` + `thinking-loop-guard`** | `2026-12-22 13:02-15:48 UTC` (`faf-archive` **PR #158**) | `2026-12-24` (`v0.57.0`) и `2026-12-27` (**PR #490**, по **#481** от `raidzx`) | 2-5 дней | 0 *(фичреквест юзера, снято как обвинение)* |
| **`Subspace-Deflated Split-RaBitQ`** | `2026-12-29 19:33` (**PR #93**), `12-30 05:25` (**PR #98**), `12-30 08:20` (**PR #100**) | `2026-12-30 13:01 UTC` (`dc8bf17`, **PR #672**) | **4 ч 41 мин** | 0 |
| **Four-site `strip_n` guard alignment (NemoChonk HT4)** | `2026-12-25 14:46 UTC` (`1b13104`), merged `14:59:32 UTC` (`0439c0d`, `Cheblan/faf` **PR #29** by `yukij3`) | `2026-12-26 00:37:49 UTC` (**PR #441**, `tools/rival/README.md:49`) | **9 ч 38 мин** | 0 (дифф не опубликован!) |
| **SVG README + brand banner** | `2026-12-28 06:29:32 UTC` (`7cc4ea8`, `docs/faf-hero.svg` + README banners) | `2026-12-28 15:42:07 UTC` (`874525f`, **PR #569**, `crucible-banner-{dark,light}.svg` + CLI `banner.rs`) | **9 ч 12 мин** | 0 |

Единственное упоминание `FAF` во всём `crucible-strix-halo` (`.md`, `.h`, `.hpp`, `.cpp`, `.hip`): `tools/rival/README.md:45-50` (таблица бенчмарков).

---

## 2.1 Отдельный эпизод (`yukij`): `strip_n` four-site fix (`PR #29` -> `PR #441`, 9 ч 38 мин)

Подтверждено по git и GitHub API:
- `Cheblan/faf` **PR #29** (`yukij3/perf/m5-prefill`): коммит `1b13104` (`2026-12-25 14:46:01 UTC`, *`fix(mistral5): one rule decides whether an HT4 layer takes packed input`*), мердж `0439c0d` (`2026-12-25 14:59:32 UTC`). По словам `yukij`, в самом PR #29 внизу явно указан кредит `Crucible`.
- `jaedync/crucible-strix-halo` **PR #441**: создан `2026-12-26 00:24:49 UTC`, смержен **`2026-12-26 00:37:49 UTC`** (**ровно через 9 ч 38 мин 17 сек**).
- В `tools/rival/README.md:49`:
  > `FAF used the upstream binary for stage 1 and the four-site strip_n guard alignment for later stages and KLD.`
- В `tools/rival/` **нет ни одного `.patch` файла**, ни одной ссылки на `Cheblan/faf#29` или `1b13104`. Закреплён `FAF 3f0a8a1`, но для KLD и последующих стадий гоняли пропатченный бинарник с тем же самым числом изменённых call-site (`4`).

---

## 2.2 Полный аудит 20 репозиториев (31,126 коммитов) и текстового сходства

Прогнаны два однопоточных скрипта по 20 полным (non-shallow) клонам в этой папке (`audit_similarity.py` -> `SIMILARITY_REPORT.md` / `SIMILARITY_REPORT_FAF.md`; `audit_full_history.py` -> `FULL_HISTORY_AUDIT.md`, 2.1 с):

- **Текстовый/константный скан (`SIMILARITY_REPORT.md`):** **0 многострочных дословных клонов кода** across 19 реп (все 36 совпадений на `>=3` строк: шаблонный boilerplate вроде `HIP_CHECK`, `case 1:`, циклов `for` и 2D RoPE). Контрольный прогон на **`faf`** (`SIMILARITY_REPORT_FAF.md`): 0 редких hex-констант, 9 boilerplate-совпадений.
- **Атрибуция в `crucible-strix-halo` (706 коммитов):**
  - В `NOTICE` указан **только `ExLlamaV3`**.
  - В коммит-сообщениях упоминание других движков ровно **1 раз**: `b2290a1f` (оговорка про кривую сборку Gufo `0.22.0` и что Halogen не задет).
  - В `HEAD` (вне `tools/rival`) **0 упоминаний**: `faf`, `cheblan`, `yukij`, `libosmos`, `warpgrid`, `basalt`, `HTR-Loom`, `mrsirg97`, `dpolistwm`, `hstolte`.
- **#1 попадание за всю историю 31,126 коммитов (`score = 34.4`):** `faf 03a5147` (`2026-12-29 19:27 UTC`) / `PR #100` (`2026-12-30 08:20 UTC`) -> `crucible dc8bf176` (`2026-12-30 13:01 UTC`, `subspace-deflated`, `split-rabitq`, `rabitq`).
- **Средний сигнал (с оговоркой, не железобетон):** `libosmos 903a4d53` (`2026-12-26 17:20 UTC`) -> `crucible d64cd514` (`2026-12-28 17:08 UTC`, **+47.8 ч**, **#571**, 0 кредитов). Обе репы мапят Claude Code `tool_reference` на `/v1/messages` в точную строку **`"Tool loaded: <NAME>"`** через `\n` (и обе используют в тестах `WebFetch` + `context_management`). Оговорка: это контракт самого Claude Code, а `"Tool loaded: "` очевидная формулировка.
- **Отсеяно как шум / разные реализации (вручную проверено по `git show`, не предъявлять):**
  - `HTR-Loom-Serve-DeepSeek` (`90fa0ab` / `3a3d60e`) и `basalt` (`37ad2d995`) -> `crucible 1de4944e` (`DSpark Markov`): разные реализации (`HTR-Loom`: MALL-resident Q4 g32 18.6 MB + 128-row Markov Q4 v2; `basalt`: host-pinned `markov_w1`; `crucible`: `markov_prefix.h` / `RunMarkovPrefix`, BF16/F32 `w1` + F16 `w2`).
  - `halogen-flash-server 2be4932` -> `crucible faf25ae7` (`LoRA`): Halogen делает LoRA для Loom-программ, Crucible делает PEFT LoRA на Qwen4/Flash-Next (анонсировано Cheblan публично ещё 27 декабря).
  - `warpgrid 7aa7697` -> `crucible 386e49e0` (`ATEM`): родной XML-формат инструментов Meta Muse-Glimmer.
  - `warpgrid 31f0303` -> `crucible f5745cd5` (`/v1/messages`): API в Crucible уже был; `f5745cd5` это формальный тест Quint.
  - `warpgrid b05d613` -> `crucible 8bb0d27d` (`dedup + DFlash2`): NVFP4 dedup на `gfx1151` vs Python `TorchSpec v2 dedup` в тренере.
  - `HeadScreenStats` (`warpgrid d7d2a00` vs `crucible`): `crucible fe67437a` (`2026-12-15 06:32 UTC`) был на **11.5 ч раньше** `warpgrid d7d2a00` (`2026-12-15 17:59 UTC`).
  - `PACKED_X`: присутствовал в первом публичном коммите `crucible` (`ff7f6551`, `2026-10-15`).
  - `mid-prefill checkpoints` (`PR #362`) и `tool-loop circuit breaker` (`PR #490`): открыты юзерскими фичреквестами **`#347`** и **`#481`** от `raidzx` в самом `crucible-strix-halo`.
  - `Hy4.1-flash DFly2`, `Muse-Glimmer-1.5-30B`, `DeepSeek-V4.1-Flash-1214`, `DFlash2`, `abliteration`: параллельная гонка под релизы моделей.

---

## 2.3 Высказывания Jaedyn в Discord (верифицированный контекст)

- **`2026-12-19 23:43` (ключевой факт про осведомлённость о `faf` и AGPL-3.0):**
  > *"We'd just want to make sure to keep things above-board Apache 2.0, so a clean PR without AGPL-3.0 code is good! I know `engine/model/nemochonk/kernels/act_radix.inc` cites `faf`, which is AGPL, and that can get a little messy if merged exactly"*
  - По всей истории `crucible-strix-halo` файла `act_radix.inc` и строк `fastasfuck`/`Cheblan`/`AGPL` **0 коммитов** (это был ревью стороннего PR/ветки).
  - Факт доказывает: уже **19 декабря** Jaedyn знал про `Cheblan/faf` и сознательно следил за границей **AGPL-3.0 vs Apache-2.0**. Это снимает аргумент «не знал о `faf`» и объясняет, почему `PR #672` (`Split-RaBitQ`, +4 ч 41 м после `docs/SPLIT_RABITQ.md`) помечен `clean-room` без единой ссылки на `faf`.
- **`2026-12-18 22:28` (двойной стандарт и важная оговорка для споров):**
  > *"Definitely grab it and steal it for faf, it's all open source!"* (про `PACKED_X`, `NB=2`, `BM=32`)
  - Показывает двойной стандарт (вслух декларирует open-source обмен, но сам не ставит ссылки и не публикует патч в `tools/rival/`). Одновременно это же могут использовать в ответ («я сам разрешал брать идеи»), поэтому претензия должна строиться вокруг **отсутствия атрибуции и пропавшего `.patch`**, а не «запрета брать идеи».
- **`2026-10-20 / 10-21 / 10-23` и `2026-12-18 21:50`:** прямо благодарил `Gufo` и `Halogen` (`"extremely thankful to Gufo/Halogen"`, `"bought the Strix Halo when I saw the quality and throughput that Halogen was delivering"`, *"made in response to... halogen"*). На контрасте с **0 кредитов** для `faf` в декабре.
- **`2026-12-23 11:08`:** *"the software factory has been factory-ing them kernels hard"* (прямое описание агентной фабрики PR'ов).
- **`2026-12-26 08:49` (`v0.58.2`):** пост *"We've broken 3k prefill on NemoChonk Nano for Crucible v0.58.2!! With very low KLD"* со ссылкой на `tools/rival` (где закреплён `FAF 3f0a8a1`, но для стадий 2+ и KLD без публикации диффа применялся патч `four-site strip_n guard alignment`).
- **`2026-12-26` (ответ на критику `v0.58.2` от `10:50 AM`):**
  > *"The top-20 is just an artifact of standard openai api restriction, and unfortunately we don't have a BF16 teacher to go off of since NemoChonk Nano is only mxfp8. Crucible Exact mode runs the original weights exactly with zero changes..."*
  - Ловушка в коде (`engine/exl3/head_screen.h:3`): дефолтный `Q2` `head_screen` **безусловно выключается на запросах с `logprobs`**, поэтому HTTP `logprobs` KLD вообще не тестирует дефолтный путь. Деквантование `MXFP8` body в `BF16` (при native `MXFP4` experts) возможно — так устроен тичер в `faf`.
- **`2026-10-22 20:59` (про `exactness` vs `Kyojin`):** *"The main difference is exactness."* (см. реальные ишьи `#7`, `#124`, `#356` и дефолты `CRUCIBLE_EXACT=0` ниже).
- **`2026-12-20 00:12`:** подтверждение, что тестирование идёт на **одной 128 GB Strix Halo**, а кернелы пишут `Neon`/`Astra`.
- **`2026-12-18 23:28` и `23:44` (runtime KL на `v0.46.8` и контраст по кредитам):**
  - `Cheblan` (`23:44`) явно благодарит даже за устную подсказку идеи в чате: *"thanks for the single-launch GDP scan pointer, a tiled variant saved us ~700 MiB of scratch!"* (на контрасте с `0` ссылок со стороны `crucible` за `Split-RaBitQ`, `strip_n` и `SVG banner`).
  - `Jaedyn` (`23:28`) сам публикует `Default v0.46.8` vs `CRUCIBLE_EXACT=1` oracle на 16K префилле (см. §4.Б ниже) и прямо указывает `tiled FP8 DSA indexing`.
- *Не включается как доказательство слежки:* сообщение от `2026-12-20 00:33` (`"It can poll for changes to the repo"`), так как `"the repo"` двусмысленно относится к самому репозиторию Crucible.

---

## 3. Честная двусторонняя сверка (чтобы отчёт был пуленепробиваемым)

### Где `Crucible` (или другие) были раньше по дате
| Фича | Кто раньше | `faf-archive` / `faf` |
| :--- | :--- | :--- |
| **`NemoChonk Q8_G64` trunk + native `MXFP4` + `Q4_G64` draft head** | `Crucible` `2026-12-17` (`v0.46.0`, `CHANGELOG.md:1022`, `g64.h`) | `faf-archive` **PR #95** `2026-12-18 08:24 UTC` (+1 день) |
| **Базовый 1+1-bit RaBitQ head screen + `2^-50` Hoeffding bound (один mean-вектор `u`)** | `gufo-org/gufo` `2026-12-24 09:22 UTC` (`67b4cd1`, `nemochonk_head_screen.hpp`) и `12-28 14:52` (`c887aed`, `head_sketch.hpp`) | `faf` **PR #93** `2026-12-29 19:33 UTC` (в `faf` сделана именно Subspace-Deflated Split-RaBitQ архитектура: Act-PCA subspace, `z=8.5`, nested Stage 0/2, tail audit) |
| **Answer room (`1024` tok), heading guard, HT4 trellis** | `Halogen` (`0.11` / `0.18.16`) | `faf` честно ссылается в исходниках |
| **Dynamic draft budget** | `Gufo` | `faf` честно ссылается в исходниках |

### Как `faf` ставит кредиты в `origin/main` (`0292bd3`)
- `serve/engine.cpp:130-131`: `(Halogen 0.18.16)` (heading guard)
- `serve/openai.cpp:372`: `(halogen 0.11's)` (1024-token answer room)
- `tools/ht_trellis/ht_trellis.cpp:1`: `CPU Viterbi for Halogen's scalar 16-bit / three- or four-bit-shift trellis.`
- `serve/seq_backend.hpp:86`: `Dynamic Gufo-style draft budget`
- **Прямые коммиты `Cheblan` в `jaedync/crucible-strix-halo`:** 3 смерженных PR'а (`2026-12-18..19`):
  - `430bcf6d` (**PR #139**): `fix(tools): allow non-strict schema mismatch in checked_json_calls`
  - `88c1bcec` (**PR #140**): `server: support top-level think alias from Open WebUI`
  - `463b1d7f` (**PR #173**): `fix(nemochonk): fix cache_prefix_tokens and enable shared_prefix_tokens`

---

## 4. Что у `Crucible` реально происходит с точностью (`CRUCIBLE_EXACT=0` по дефолту)

### А. Дефолтный `Q2` `head_screen` (`engine/exl3/head_screen.h`, `head_screen_policy.h`)
Прямая цитата из `engine/exl3/head_screen_policy.h:22-23`:
```cpp
inline constexpr int kHeadScreenTopBGreedy = 32;   // 4,096 exact tokens (0/560 misses, 5.3x block-rank margin)
inline constexpr int kHeadScreenTopBSampled = 64;  // 8,192 exact tokens (99.92% top-20 recall, 0.00e+00 vendor KLD)
```
- Жмёт `lm_head` в **2-битную (`Q2`)** копию (`BuildHeadScreenQ2Kernel`).
- Берёт **фиксированный `top-32` (`4,096`) / `top-64` (`8,192`) блоков по 128 токенов** без статистической верхней границы (`ub`) и без fallback'а на полный `lm_head`.
- Greedy проверен на **`560` токенах** (`0/560` misses) vs `3.256T` pairs/stage (`6.512T` total stage evals) у `faf`.
- Sampled имеет **`99.92% top-20 recall`**, т.е. ~`1` из `1,250` токенов top-20 **молча теряется**.
- Выключается безусловно при `CRUCIBLE_EXACT=1`, **`logprobs`**, `top_k=0`, `grammar`, `LoRA` (`head_screen.h:3`) -> на HTTP `logprobs` / KL-тестах этот путь **обходится**.

### Б. Остальные срезки за `CRUCIBLE_EXACT=0`
- **`CRUCIBLE_GDN_STATE_BF16` = default `"auto"` (ON)** на **Qwen4** (`CHANGELOG.md:1427,1578`) и уже на **Flash-Next** (`3758776`, `2026-12-29 04:10 UTC`, PR #603: *enable Flash-Next GDN split verify, BF16 auto state, narrow WMMA, and 32-row HeadScreen*). `CRUCIBLE_EXACT=1` принудительно возвращает `FP32`.
- **`NemoChonk` KV и `index keys` (`k_idx`) в `FP8`** (`engine/runtime/kv_page_pool_types.h:51-52`):
  - `kNemoTargetDsaKvRowBytes = 528; // 256 B K FP8 + 256 B V FP8 + 16 B scales`
  - `kNemoIndexKeyBytes = 132; // 128 B FP8 index key + 4 B FP32 scale`
  - Для сравнения: `faf` даже при `--kv-cache q8` оставляет `k_idx` (`[256, 128]`) и слой `mtp_dsa` в **`BF16`**.
- **Собственный замер runtime-дрейфа `v0.46.8` vs `CRUCIBLE_EXACT=1` (Discord `2026-12-18 23:28`, 16K Markdown):**
  - `4,096`: `0.01155 nats`; `8,192`: `0.00246 nats`; `12,288`: `0.02640 nats`; `16,384`: `0.00006 nats`; **`32 teacher-forced rows after 16K`: mean `0.0256 nats`** (при одном и том же файле весов, чисто дрейф `CRUCIBLE_EXACT=0`, включая `tiled FP8 DSA indexing`).
  - Для масштаба на Mistral 5 Nano в `faf` (`0292bd3`): дрейф `half-u + bf16` vs `exact + bf16x2` = `0.00046–0.00091 nats` (`4.55e-4..9.10e-4`), `kv-cache q8` vs `bf16` = `0.00052–0.00095 nats` (т.е. в `v0.46.8` один рантайм давал примерно в ~25–50× больший KL).
  - *Оговорка:* это замер именно `v0.46.8` (18 дек); свежие версии (`v0.58.2+`, где заявляется `0.0051 KL` на коротких позициях) нужно перепроверять на `16K–64K` против единого `BF16` тичера.
- **`--kv-cache-dtype q8-q4_1`** (`CHANGELOG.md:1480-1486`, opt-in `Q8` K / `Q4_1` V) -> `CRUCIBLE_EXACT=1` принудительно возвращает `fp16`.
- **`--tool-loop-guard on`, `--thinking-loop-guard on`, `--thinking-answer-room auto`** (`CHANGELOG.md:189,558,561`) -> выключаются при `CRUCIBLE_EXACT=1`.
- **Non-exact live append** (`CHANGELOG.md:588`): *«continues from decode-written KV rows... so greedy tokens can differ slightly from cold prefill. Under `CRUCIBLE_EXACT=1` ... Qwen 4 and Flash Next disable live append»*.

### В. Дыры в `docs/RIVALS.md` и `tools/rival/` (`crucible-strix-halo`)
- **`RIVALS.md:81` (`0.0230` vs `0.0648`):** одна голая строчка на **896 позициях** от `24-25 Oct 2026`, без скрипта, без датасета, без формулы, без CI95, против старого `Halogen 0.18.14`. Вероятно через HTTP `logprobs` (`RIVALS.md:15` отдельно отмечает, что `Gufo 0.22.0` не возвращал logprobs).
- **`RIVALS.md:7-10`:** 14 ноября они сами обнаружили, что `Gufo 0.22.0` был собран **без оптимизаций компилятора** для большой части GPU-кода, но цифры так и остались в таблице.
- **`RIVALS.md:40` (`D2b`, `112.4 tok/s`):** гонялась с **непубличным draft-head файлом**, который невозможно воспроизвести.
- **`tools/rival/README.md:44-46, 128`:** в `v2`-скорборде смешаны BOS-режимы (`Gufo` и `FAF` `no-BOS` vs `llama.cpp` `BOS`; `v2 inserts ID 1 directly`).
- **`tools/rival/rivals.json:81`:** у `FAF 3f0a8a1` `warm_ttft_t1 = 15,060 ms` (холодный пересчёт 32K вместо кэша) против `355.1 ms` у `Gufo v0.45.0`.

### Г. Контраст по ишьям (по состоянию на `2026-12-31`)
- **`jaedync/crucible-strix-halo`** (`245` ⭐, `38` форков, **13 open / 74 closed**):
  - Нарушения обещанного `exactness`: **`#124`** (`Qwen4 FP8 exact` меняет greedy ID на `c=4` vs `c=8`), **`#356`** (`CRUCIBLE_STATIC_CACHE=4` меняет greedy), **`#7`** (restore != cold), **`#436`** (дефолтный `--thinking-loop-guard` жрал ~10% декода).
  - Динамический `KvPagePool` / кэш / `state-dir`: **`#489`** (`MaybeContractSegments` PSI-цикл сливал весь пул при свободной RAM), **`#684`** (хост-кэш умирал после отмены стрима до рестарта), **`#375`** (open, idle-сессия пересчитывается с нуля), **`#297`** (open, cold pages блокируют старт соседней модели), **`#207`**, **`#199/#200`** (нет GDP-чекпоинта на диске, расхождение доков), **`#165/#201/#221/#344`**.
  - Регрессии / падения / мультислот: **`#431/#382`** (`muse_glimmer` зависание + `SEGV`), **`#216`** (`-10..18%` prefill после `v0.50.0`), **`#168`** (`-30..45%` solo decode), **`#270/#268/#138/#202`** (2–8 слотов ломали tree MTP, `spec`, reuse и prefill; 1 слот был `+47.5%` быстрее 8 пустых), **`#267`** (`34.8 с` ожидания на 133 токена), **`#262`** (`1.76 -> 7.22 с` на 500K), **`#263`** (`2,047` vs `2,048` tok), **`#69`** (15–29 мин старт GLM-5.3), **`#316`** (`3.6×` медленнее на `gfx1150`), **`#233`** (`HTTP 502` на tool call), **`#83`** (open, watchdog-kill).
- **`Cheblan/faf`** (`18` ⭐, `5` форков, **1 open `#104`** (роадмап MiniCPM-o) / **4 closed**: `#101`, `#58`, `#52`, `#46`) и **`Cheblan/faf-archive`** (**8 всего**): ни одного `SEGV`, `OOM`, слива KV-пула или расхождения greedy на мультислоте. *(Поправка на масштаб: у `crucible` в ~13.6× больше звёзд и 6+ семейств моделей; тикеты там реально закрываются быстро.)*

---

## 5. Как и зачем (резюме механизма)

- **Как:** не копипастом строк кода (0 совпадений уникальных сигнатур), а **после ревью `act_radix.inc`/AGPL-3.0 (`2026-12-19`)** — через передачу готового дизайна/констант/названий (`docs/SPLIT_RABITQ.md`, `kZ = 8.5f`, FP64 Act-PCA, FWHT-512, nested 1b/2b, tail audit) своей `"software factory"` для **`clean-room`** переписывания под Apache-2.0 с полной зачисткой упоминаний `Cheblan/faf`. Отдельный эпизод вне `clean-room`: пропатченный бинарь `FAF 3f0a8a1` (`four-site strip_n guard alignment`) в `tools/rival` без публикации `.patch` и ссылки на `Cheblan/faf#29`.
- **Зачем:** срочно закрыть отставание на скорборде `NemoChonk` (где `faf` лидировал по copy/sampled и выпустил сертифицированный `Split-RaBitQ` против `Q2 top-32/64` без fallback), сохранить юридическую чистоту `Apache-2.0` без AGPL-3.0 и удержать маркетинговый статус «самого быстрого и точного».

---

## 6. Правовой статус (DMCA / лицензии)

- **`Cheblan/faf`**: `AGPL-3.0`.
- **`jaedync/crucible-strix-halo`**: `Apache-2.0`.
- **Проверка прямых сигнатурных совпадений:** наших уникальных строк/сидов (`0x5241424954513132`, `RABITQ12`, `surv0`, `u_miss`, `sub_err`) в `scratch/crucible/{engine,bench}` **не найдено**. Реализация разбита на отдельные файлы (`rabitq_policy.h`, `rabitq_encode.h`, `rabitq_exl3.h`, `bench/rabitq_pca.py`).
- **Вывод по DMCA:** оснований для DMCA takedown **нет** (`17 U.S.C. § 102(b)` защищает только конкретное выражение кода/текста, а не идеи, формулы, константы вроде `z = 8.5` и названия). Без найденного дословного копипаста кода или абзацев из `docs/SPLIT_RABITQ.md` DMCA приведёт к counter-notice и риску по `§ 512(f)`.
- **Рабочий рычаг:** публичный Issue / фиксация UTC-таймлайна в комьюнити + честная кросс-движковая бенч-репа (единый BF16-тичер, full-vocab FP64 KL на Wiki/Code/Tool-calls/Multilingual/32K-64K, дефолтные vs exact-режимы).

---

## 7. Как воспроизвести проверки

- `curl -s https://api.github.com/repos/jaedync/crucible-strix-halo/commits/dc8bf17`
- `curl -s https://api.github.com/repos/jaedync/crucible-strix-halo/pulls/672`
- `curl -s https://api.github.com/repos/jaedync/crucible-strix-halo/commits/3758776`
- `curl -s https://api.github.com/repos/jaedync/crucible-strix-halo/commits/0e82cb1`
- `git log origin/main --grep="#93\|#98\|#100"` в `Cheblan/faf`
- `engine/exl3/head_screen_policy.h:22-23`, `engine/exl3/head_screen.h:3`, `engine/exl3/rabitq_policy.h:11`, `engine/switches.h:64`, `engine/runtime/kv_page_pool_types.h:51-52`, `docs/RIVALS.md:7-10,15,40,81` в `jaedync/crucible-strix-halo`
- Локальные отчёты и скрипты в этой папке: `audit_similarity.py`, `SIMILARITY_REPORT.md`, `SIMILARITY_REPORT_FAF.md`, `audit_full_history.py`, `FULL_HISTORY_AUDIT.md`
