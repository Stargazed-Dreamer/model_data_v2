# CHANGELOG

本变更日志记录 `model_data` 工作区数据集与可视化的演进。版本号采用 `D<轮次>` 形式，对齐整改轮。

- **D40 遗留待拍板（D41 全部结清）**：~~5 条 arena 段位错置~~ → **D41 移除 4 条**（实为 4 条，D40 报告标题「5 条」系笔误）；~~`bytedance:dola-seed-2-0-pro:base` 信息过薄是否保留~~ → **D41 裁定保留**并结构化补录 arena 三榜；~~vendor 大小写混乱~~ → **D41 统一为首字母大写品牌式**（229→198 种）；~~Qwen 命名双轨~~ → **D41 统一为 `qwen-3-*`**（40 条）；~~license 余 46 条空白~~ → **D41 留档** `docs/LICENSE_GAP_BACKLOG.md`。本行已无未结项。
- **Wave-1 遗留待拍板（D40 全部结清）**：~~Gemma 4（2026-04-16，5 尺寸，Apache 2.0）与 Step 3.7 Flash（2026-05-28，198B/11B MoE VLM）属漏采待批~~ → **已在库**（`google:gemma-4-*` 6 条 / `stepfun:step-3-7-flash:base` 2026-05-29）；~~Cohere Parse 5 待批~~ → **D38 移除、D39 用户终裁维持移除**；~~Qwen3.7-Plus 思考档仍无独立口径证据~~ → **已在库**（`alibaba:qwen3-7-plus:base` 与 `alibaba:qwen3-7-plus-none:base`，2026-06-01）。本行已无未结项。

- **D42 遗留待拍板（D43 全部结清）**：~~① s1 家族三兄弟语义不自洽~~ → **D43 拍板版本+参数式**（`s1-1`→`s1.1-1.5b`、`s1-32b`→`s1.1-32b`）；~~② luxia-21-4b / olmo-3-32b / minicpm 两类结构问题~~ → **D43 按官方名落改**（`luxia-2.1-4b-alignment`、`olmo-3.1-32b-instruct`、`minicpm-1b`/`minicpm-2b`）；~~③ vendor 别名 z-ai-zhipu-ai-tsinghua-university vs zhipu~~ → **D43 统一为 `zhipu`**（3 条改挂 + glm-4.5/glm-4.6 重复档案合并，937→935）；~~④ 台账 google-deepmind-google 前缀漂移~~ → **D43 台账 models 一次归位 186 处**（86 批次，0 歧义）。本行已无未结项。
- **D44 遗留待拍板（D45+D46 全部结清）**：~~漏采线索 22 条待 S1 拍板~~ → **D45 采 9 / D46 复筛后采 6、排除 7 + dspark 身份核验并入**（22 条全部处置完毕，candidate_diff NEW 6→2 且剩余均为排除项）；~~fillplan 66 条抽验后写 import 落库~~ → **D45 落库 55 条**（ctx 8 / arch 48，只为空值补，抽验与 HF config 一致）；backlog 948 条存量长尾 → **仍开放**（缓采已清零，优先级降低）。
- **D47 遗留待拍板（D48 全部结清）**：~~gated 12 条（Llama/Gemma ctx）~~ → **D48 核实为误报**（8 月采集时已填，本轮 T1 官方源独立复核 14/14 与库内一致，零写入）；~~apertus ×2 价格~~ → 维持（creator「Swiss AI Initiative」识别不了，留官方价）；~~minicpm-4 license/ctx 冲突值待核~~ → **仍开放**；~~r2 基准名 14 簇~~ → **D48 归一 41 处**（残留 7 簇为新采集带入，下轮续）。
- **D49 遗留待拍板（D50 全部结清）**：~~gpt-6-astra-pro 核实~~ → **定论不采**（OR 官方描述：与 GPT-6 Astra 同模型 + reasoning.mode=pro 服务档，库内 astra 记录已加防重留痕）；~~minicpm-4 冲突值待核~~ → **已核**（license 官方标注 apache-2.0，原 MIT 系误读已改；ctx 维持 32768 原生口径）；~~c5 批注方案~~ → **已落地**（13 条轻量档 MoE 加口径批注）。

- **D50 遗留待拍板（D51 结清 1 项）**：~~DeepSeek news 入口失效需换探测方式~~ → **D51 已解**（机制查明：`/news/` 与任意 `/news/newsXXXXXX` 均返回同一份 48 KB Docusaurus 客户端壳，HTTP 200 是假信号；替代入口 = `api-docs.deepseek.com/sitemap.xml` 枚举 + 单篇详情取正文，已写回 `跟踪源清单.md` §B2）；~~qa_outliers 扩容至 31 项~~ → **D52 已做**（16 → 31 项）。
- **D51 遗留待拍板（D52 全部结清）**：~~xAI 更名 SpaceXAI 是否做 vendor 归一~~ → **D52 已做**（21 条 `basic_info.vendor` 显示名 xAI→SpaceXAI，`model_id` 前缀 `xai:` 保留；判据 = 库内 295 条「前缀 ≠ vendor 显示名」反例）；~~`muse-spark-1.3` 家族行定价疑为 contributor 刊例误读~~ → **D52 证实并改判**；~~`glm-5.3-max` 漏项是否补派~~ → **D52 立行入库**（b347w1），并把 S0 口径升级为「差集式 + 榜单全量反推」双轨。**另 D51 Note 的「S0 方法学缺口」同轮闭环**。

- **D52 遗留待拍板（D53 未涉及，2 项仍开放）**：~~库内 32 条 `pricing.confidence=T0` 却挂非官方源的系统性归因缺陷~~ → **仍开放**（D52 已在 notes 留痕，建议专项）；~~backlog 948 条存量长尾补全~~ → **仍开放**（D52 C4 未选）。
- **D56 遗留待拍板（8 项开放，`docs/D56_REPORT.md` §4）**：`gemini-4-argon` 型号名待 Google 一手页确认（ai.google.dev 本环境不可达）；`qwen-3.5-plus` 的 rd 2026-02-15 为快照推导值；`alibaba:qwen-3.5-flash:base` 的 Epoch AI 三条跑分原始 Model version 实为 qwen3.5-plus（疑似历史错配，建议另案核查）；`cognition:swe-2` 的 ctx / max_output 官方未列；`stepfun:step-5-preview` 承诺 2026-10-15 放权重（兑现后需重采 access/license）；`sensetime:sensenova-6.8-flash-lite` 定价待官方付费档上线；`bytedance` 4 条因文档页 JS 渲染只能定 T1；**arenaofbias / galbands 与库内 LMArena Elo 的能力偏差分析未做**（可另起一轮）。

## [D65] - 2026-12-27

**用户触发的新模型巡检（增量采集）**：主库 **1065 → 1072（+7）**；门禁 **ERROR 0 / WARN 0**；`r1=0 / r2=0`；Arena 镜像刷新到 **2026-12-17** 快照并补 **341 条 arena_elo / 117 条记录**。详见 `docs/D65_REPORT.md`。

### Added

- **Claude Opus 5.6**（2026-12-21，1M ctx / 128K 输出；$4 / $20，cached $0.20，cache_write $5，batch $2/$10；闭源 API；官方自报 FrontierCode 2.0 Main 57.6% / TB 4.1 73.0% / TB-Science 0.1 79.3% / AA II v5.1 65）。
- **Claude Sonnet 5.6**（2026-12-21，1M ctx / 128K 输出；$2 / $10，cached $0.10，cache_write $2.50，batch $1/$5；官方自报 52.1% / 67.9% / 74.9% / AA II v5.1 59；官方定为 claude.ai Free plan 新默认模型）。
- **Gemini Helium**（2026-12-18，1,048,576 ctx；$1.50 / $7.50，cached $0.075，batch $0.75/$3.75；**官方 Standard 档 Free Tier 三栏均 Free of charge ⇒ free_tier.available=true**；**Arena 2026-12-17 三榜 elo text 1496 / coding 1549 / math 1504**；官方自报 AutomationBench 1.5 52.0%、AA II v5.1 xhigh 55、HLE-Diamond 64.7%）。
- **Kimi K3.2 Flash**（2026-12-22，1,048,576 ctx；**官方仅人民币刊例价 ¥2 / ¥8、cached ¥0.04 / 缓存写 ¥2(5min)/¥4(1h)，本轮无可核实汇率 ⇒ 六价键按执行细则 #10 全 null + currency null，原始价留 pricing.notes**；官方自报 APEX-Agents 76.2 / GPQA-Diamond 93.2 / MMMU-Pro 83.9 / OSWorld V2.1 82.1）。
- **INTELLECT-4**（2026-12-18，**284B 总 / 13B 激活 MoE**，1M ctx；Apache-2.0；$0.10 / $0.40；官方称以 DeepSeek-V4-Flash 基座全流程后训练、原生递归语言模型 RLM）。
- **GPT-6.2 Cyber**（2026-12-21，1,050,000 ctx；$40 / $200；**准入受限：Daybreak select customers，含 Amazon Bedrock**；官方自报 ExploitBench Plus ACE 82.7%）。
- **Tencent Hy4.1 Flash**（**官方确无发布日 ⇒ release_date=null + notes**；12B 激活、1,048,576 ctx、65,536 输出；开放权重 `tencent/Hy4.1-flash`；$0.035 / $0.1405、cached $0.0015；**全规格为镜像口径 T1/T2，official 页本轮读不到**）。
- 批次 `b360w1` 已登记（362 → 363），`submitted_files` 7 个。

### Changed

- `model_data_v2.jsonl` **341 条记录**补入 Arena Elo 2026-12-17 快照（`scripts/d60_import_arena_elo.py --snapshot 2026-12-17`，text 431 / coding 425 / math 414，总票 13,505,968）。
- `moonshot:kimi-k3.2-flash:base` 的 release_date 由 null 补为 **2026-12-22**（官方 Kimi 官网研究页条目日期，T0）；其 `OSWorld V2.1` 基准名改用库内既有写法，消除 `r2` 大小写漂移簇。

### 已知源不可达（留待下轮）

- **Artificial Analysis**：`curl` HTTP 000 / `Recv failure: Connection was reset`（retry 4 次 + HTTP/1.1 + IPv4 全失败）⇒ **7 条新记录 `independent` 数组暂空**，下轮重采。
- **huggingface.co**：`schannel: failed to receive handshake` ⇒ HF 类来源改走 ModelScope 镜像。
- `platform.openai.com/docs/pricing` 403、`hy.tencent.ai` 200 但仅 6,893 B 前端 SPA 壳（既有「腾讯混元 SPA 假信号」惯例）。

## [D64] - 2026-12-17

**D63 遗留 4 项拍板落地（合改 + 删 + 扩 + 补）**：主库 **1068 → 1065（删 4，增 1）**；门禁 **ERROR 0 / WARN 0**，硬错 `o1=9 / c4=2` 持平。详见 `docs/D64_REPORT.md`。

### Added

- **Nanbeige4.3-33B**（`nanbeige-llm-lab:nanbeige4.3-33b:base`，2026-10-24 HF 建仓，Apache-2.0；Dense 33.12B、52 层、524,288 ctx / 262,144 输出；开放权重 `api=null`；AA 单项分 +9）。批次 `b359w1` 已登记（361 → 362）。
- `scripts/d64_import_aa.py`：`BENCH_MAP` 由 17 键扩到 **24 键**（+ terminalbench-4-1 / terminal-bench-science / hle-diamond / frontiercode-2-0 / critpt-v2-hard / livecodebench / tau3-banking）；AA 2026-12-17 快照重导：exact 匹配 123 条记录 / 涉及 2 条 / 新增 9 / 刷新 1 / 未变 598 / 非 AA 同名跳过 849。

### Changed

- `mbzuai:hybrid-phi-mamba-1.5b:base`：access 实改 open_weights=true / api=false / local_deployment=true；license null → MIT；`access.notes` / `pricing.notes` 改写，notes 与 source_urls 补 HF `goombalab/Hybrid-Phi-Mamba` 证据。
- 6 条备注补注：GPT-6.3 Astra（cutoff 2026-05-18 官方页确认）、Muse Ember 1.1（官方博客存在）、DeepSeek-V4.1-Flash-1214（HF 全量 763.2B 口径）、Nex N3-Flash-Preview（官方确认）、SignGemma（SL2T 承接、未开源）、Step 5（max_output 64K 闭环）。
- `baidu:ernie-4.5-300b-a47b:base` 的 AA `LiveCodeBench` 条目随新键命中刷新为 2026-12-17 快照（0.467 → 0.4667）。

### Removed

- `naver:llama-{7b,13b,33b,65b}:base` 4 条（无官方来源；dry-run 列清单后删除，完整记录留档 `temp/d64/deleted_naver_llama_records.jsonl`）。

## [D63] - 2026-12-17

**AA 改版后导入 + 新增 8 条（P0+P1）**：AA 页面改版为 `initialModels` 单层数组（299 条，无 `releaseDate`），新解析器 `temp/d63/aa_parse.py` + 新脚本 `scripts/d63_import_aa.py`：exact 匹配 122 条记录、涉及 86 条、新增 19 条 / 刷新 579 条（8 条新模型中 6 条补上 AA 单项分，MAI Code 2 / 2.1 无 AA 单项分）；Arena（DataLearner 镜像）仍为 2026-11-22 快照，本轮不导入；主库 **1060 → 1068（+8）**；门禁 **ERROR 0 / WARN 0**，硬错 `o1=9 / c4=2` 持平；字段补全：更正 `deepseek:deepseek-v4.1-flash:1017` 的 open_weights 口径（实为 true / MIT，上轮口误）。详见 `docs/D63_REPORT.md`。

### Added

- **GPT-6.3 Astra**（2026-12-11，1.05M ctx / 128K 输出；$8 / $40，cached $0.40，cache_write $10，batch $4/$20；闭源 API；AA 六档 II Low 43.24 / Med 57.24 / High 61.05 / Xhigh 62.17 / Max 64.03 / Persistent 62.96，只取 Max 单项分）。
- **Muse Ember 1.1**（2026-12-08，1,048,576 ctx / 524,288 输出；$0.07 / $0.35，cached $0.002；闭源；较 1.0 降价 30%）。
- **DeepSeek-V4.1-Flash-1214**（2026-12-14，552B 总 / 16B 激活 MoE，1,048,576 ctx；**MIT 开源**，HF `deepseek-ai/DeepSeek-V4.1-Flash-1214`；$0.3 / $1.2，cached $0.006）。
- **MAI Code 2**（2026-11-17，2800B 总 / 77B 激活 MoE，1.05M ctx / 128K 输出；闭源，GitHub Copilot；list $1 / $5，促销 $0.5/$2.5 至 2027-05-17）。
- **MAI Code 2.1**（2026-12-10，922K ctx，其余 Unknown；闭源，未 rollout、无定价）。
- **Nex N3-Flash-Preview**（2026-12-12，266B 总 / 13B 激活 MoE，1M ctx；权重未公布，基座 N3-266B-Base 为 Apache-2.0）。
- **Nanbeige4.3-3B**（2026-12-08 HF 建仓，3B non-embedding / 22 层 looped transformer，524,288 ctx；**Apache-2.0**）。
- **Solar Mini 4.5**（2026-12-03，34B 总 / 3B 激活 MoE，524,288 ctx；闭源 API + On-premises；$0.10 / $0.40，cached $0.01，促销 $0.03/$0.12 至 2027-01-06）。
- 批次 `b358w1` 已登记（360 → 361），`submitted_files` 8 个。

### Changed

- `scripts/d63_import_aa.py` 新增（缺省 dry-run；`SLUG_TARGET_RESTRICT["v4-1-flash"]` 只写 `deepseek:deepseek-v4.1-flash:1214`，防同 canon 的 base / -max / 1017 行被写分）。
- `docs/跟踪源清单.md` 补 D63 两段：AA 改版为 `initialModels` 单层数组 / 无 `releaseDate`；Arena 仍 11-22，本轮不导。
- `model_data_v2.jsonl` +8；`docs/batch_claim_ledger.jsonl` +1；新增 `docs/D63_REPORT.md`、`scripts/d63_import_aa.py`。

## [D62] - 2026-12-08

**榜单刷新 + 新增 7 条 + 字段补正 5 条**：AA 2026-12-05 快照（**Intelligence Index v5.0.2**，550 releases / 443 model rows）匹配 340 条记录、新增 40 条 / 刷新 565 条、涉及 84 条记录；Arena 镜像 2026-11-22（text 427 / coding 422 / math 410）补 335 条 / 115 条记录；主库 **1053 → 1060（+7）**；门禁 **ERROR 0 / WARN 0**，硬错 `o1` 由 10 降至 9、`c4=2` 持平。详见 `docs/D62_REPORT.md`。

### Added

- **MiniMax-M4**（2026-12-03，2.74T 总 / 66B 激活 / 384 路由专家、1M ctx、MFlashKV；$0.8 / $3.1、cache $0.05；权重官方“数周内”，暂 `open_weights=false`）。
- **GLM-5.4**（官方 2026-11-23，750B Dense + Loop Transformer、1M ctx / 128K 输出、默认 effort=max；¥8 / ¥28、缓存 ¥2；三档 effort 按惯例只立 max 档，Low 31.02 / High 35.86 仅入 notes）。
- **Step 5**（官方 2026-12-01，600B 总 / 27B 激活 / 92 层、1M ctx / 64K 输出；$1 / $2.7、cache $0.05；闭源，与 `stepfun:step-5-preview:base` 分列不覆盖）。
- **Amazon Ergo**（2026-12-01，1.1T 总 / 55B 激活 / 纯文本、1M ctx / 128K 输出；$1 / $3；**开放权重**，Amazon Ergo Open-Weights License）。
- **Qwen4-35B-A3B**（2026-12-04，35B 总 / 约 3B 激活 + 20B N-gram Embedding + 2B MTP、1M ctx；**Apache-2.0**；¥0.4 / ¥2.4、缓存 ¥0.02）。
- **Ling-3.2-air**（2026-11-23，124B 总 / 5.5B 激活、原生 ctx 262,144；**MIT**；¥0.5 / ¥1.5）。
- **Inkling 2 Mini**（2026-11-20，26.4B 总 / 3.4B 激活 looped transformer、1.05M ctx / 65,536 输出；**Apache-2.0**；Tinker $0.15 / $0.015 / $0.50；Arena 11-22 text 1367 / coding 1471）。
- 批次 `b357w1` 已登记（359 → 360），`submitted_files` 7 个。

### Changed

- **字段补正 5 条**（本轮联网复核）：`inclusionai:ling-3.2-flash:base`、`tencent:hunyuan-hy4:base`、`tencent:hunyuan-hy4-flash:base` 的 `open_weights` / `local_deployment` 由 false 改 **true**、`license` 由 null 改 **MIT** / **Tencent Hy License**（依据 2026-12-07 Ling-3.2-flash 开源、Hy4 与 Hy4 flash 分别于 11 月底 / 11-18 开源）；`baidu:ernie-5.5-flash-preview:base` 的 `open_weights` 改 true、license 去掉“计划 11-25”字样改 **Apache-2.0**（11-23 已上架 HF）；`stepfun:step-5-preview:base` 的 `release_date` 由 null 改 **2026-09-18**（AA 口径，09-20 说留痕）。三条 `open_weights` 变更同步重写 `access.notes`，避免与“未放出 / API-only”矛盾。
- `scripts/d62_import_aa.py` 新增（缺省 dry-run，`SLUG_ALIAS` 处理 `qwen4-35b-a3b` slug 差异）；`temp/d62/patch_fields.py` 新增（5 条字段补正，缺省 dry-run）。
- `docs/跟踪源清单.md` 补 D62 两段：AA 抓取必须带 `--retry 2 --retry-delay 5`（首连 21s 超时）、II v5.0.2 不跨版本比；Arena 11-22 行数据在 `d[board]["rows"]`、本轮 `votes` 未取到。
- `model_data_v2.jsonl` +7；`docs/batch_claim_ledger.jsonl` +1；新增 `docs/D62_REPORT.md`、7 个 `incoming/models/b357w1__*.jsonl`。

### Fixed（D62-B · 同日反向审计）

- 用户质疑「国内基本都开源，是否有老模型已开源却仍记闭源」，对 438 条 `open_weights=false` + 23 条 `=null` 反向审计，改 **11 条**（`open_weights` true 599 → **604**、false 438 → 434）：
  - `inclusionai:ling-3.1-flash:base` false→**true + MIT**（2026-10-15 官方开源，HF 三仓）；
  - `inclusionai:ling-3.0-flash-sante:base` null→**true + MIT**（HF 已有独立仓）；
  - `microsoft:wizardlm-2-70b:base` false→**true**（与同系列 7B/8x22B 一致）；
  - `mistral:ministral-8b:base` / `:2410` false→**true + MRL 0.1**（MRL 口径与 Mistral Large 2 系统一）。
- **license 纠正 5 条**：`mistral-large:2407` / `:2411` / `mistral-large-2` / `mistral-large-2.1` 的 `Apache 2.0` → **`Mistral Research License (MRL 0.1)`**；`mistral:codestral:base` → **`MNPL-0.1`**。HF 仓 license 标签本就分别是 `mrl` / `mnpl`。
- `meituan:longcat-2.5:base` 的 `license` null → **MIT**（官方开源公告与模型卡）。
- 核实后维持闭源：ERNIE X1 / ERNIE 5.0-5.1、SenseNova 6.8 Flash、Hunyuan-T1 / Hunyuan 2.0 / HunyuanVision 系、Step-1/2/1o、LongCat-2.5 Preview、GLM-4/4-Plus、abab 系、豆包 Seed 系、阿里 Max/Plus/Turbo 线等。
- **口径声明**：`open_weights` 按「权重能否公开下载」判定，商用/地区限制记在 `license`（Gemma Terms、Llama Community、MRL、MNPL 同此）。
- 待跟踪：`stepfun:step-5`（"Open weights are coming"）、`tencent:hunyuan-vision-1.5-thinking`、`zhipu:glm-5.4`（"计划负责任开源"）、`minimax:minimax-m4`（"数周内"）。

### 未采 / 待拍板

- **P2 观察（7 条）**：MiniCPM5-15B-A2.5B（II 10.85、价格 0）、LingSante-3.1-flash（仅 1 分）、LingSante-3.1-air-VL（仅 OpenRouter）、Mi:dm K 3.0 Pro（II 10.58、无定价）、Solar Pro 4 Contributor、Solar Mini 4.5、DaisyRose-27B。
- **HOLD（3 条）**：Mimo V2.6 Flash MOPD（疑服务档）、JoyAI-VL-Preview（官方材料不足）、Astra for Law 6.2（仅 1 个 harvey-lab 分）。
- **GLM-5.4 Low/High 档**：若官方后续给独立 model ID 再补行。

## [D61] - 2026-11-19

**榜单刷新 + 新增 4 条**：AA 2026-11-19 快照（535 releases / 436 model rows）刷新 562 条已有 AA 条目、涉及 76 条记录；Arena 镜像 2026-11-11（text 421 / coding 416 / math 404）补 326 条 / 111 条记录，另补 5 条默认档（Gemini 4 Hydrogen high ×3、Kimi K3.1 Pro max ×2）⇒ 331 条 / 113 条记录；主库 **1049 → 1053（+4）**；门禁 **ERROR 0 / WARN 0**，硬错与 D60 基线一致。详见 `docs/D61_REPORT.md`。

### Added

- **Gemini 4 Neon**（2026-11-18，1M ctx / 四档 thinking / $3 / $15、cached $0.15；官方称 AA II xhigh 61、Vals #2、Agent Arena #2）。
- **GPT-6.2 Astra**（2026-11-17，ctx 1,050,000 / max output 128,000 / $8 / $40、cache $0.4 / write $10 / batch $4 / $20；AA II 62.14）。
- **GPT-6.2 Sol**（2026-11-17，ctx 1,050,000 / max output 128,000 / $2 / $10、cache $0.1 / write $2.5 / batch $1 / $5；AA II 57.26）。
- **Qwen4 Max**（2026-11-16 GA，2.4T 总参 / 71B 激活 + 328B N-gram Embedding、1M ctx、max output 262,144；$1.5 / $4.5；与 Qwen4-Max Preview 分列，不覆盖 Preview）。
- 批次 `b356w1` 已登记（358 → 359），`submitted_files` 4 个。

### Changed

- `scripts/d61_import_aa.py` 新增：对已有 AA 来源同名条目做 in-place 刷新（旧快照不追加），只刷新 `source_site=Artificial Analysis` 条目；仍只导 17 个 0–1 单项分键，不导综合指数/Elo。
- `docs/跟踪源清单.md` 更正 AA 页面结构（535 releases + 436 model rows，按 `release.slug` 合并）与 Arena 11-11 快照口径。
- `model_data_v2.jsonl` +4；`docs/batch_claim_ledger.jsonl` +1；新增 `docs/D61_REPORT.md`、4 个 `incoming/models/b356w1__*.jsonl`。

### 未采 / 待拍板

- **JoyAI-VL-Preview**（AA II 28.04）：官方仅品牌页，无具体 model card / 定价，暂不立行。
- **Astra for Law 6.2**（AA 仅 `harvey-lab-aa=0.2083`、II null）：疑似 GPT-6.2 Astra 的 legal 垂直变体，暂不立行。
- **GPT-6.2 `-pro` 档**：OpenRouter 明确 same underlying model + `reasoning.mode=pro` 服务档，不立行。

## [D60] - 2026-11-14

**增量更新：S0 双轨扫描 + S1 拍板 + S2 采 5 条**：主库 **1043 → 1048（+5）**；门禁 **ERROR 0 / WARN 0**、`r1=r2=0`；无新增硬错。详见 `docs/D60_REPORT.md`。

### Added

- **P0 2 条**：Qwen4-Max Preview（11-11，1M ctx / 393,216 max output / 文本+图片+视频，仅 Token Plan、预览期到 11-25，无按量价六键 null）；Gemini 4 Hydrogen（11-12，1M 输入/输出、$1.50/$7.50、AA 51/54、Terminal-Bench 4.1 57.0%，官方定位为 Carbon/Argon 的快速执行档而非 Argon 后继）。
- **P1 3 条**：Ling 3.2 Flash（11-06，560B/25B MoE、1M、原生图/文/视频，API 已上线但权重未放出 ⇒ `open_weights=false`，定价 $0.30/$0.90 为 T1 转述）；Inkling 2 Small（11-05，594B/17B MoE、text+image、1M 训练上下文，HF `thinkingmachines/Inkling-2-Small` 已上线 Apache-2.0 ⇒ `open_weights=true`，Tinker $0.30/$1.00、cached $0.03）；ERNIE 5.5 Flash Preview（11-11，280B/14B MoE、1M、>200 tok/s，API 上千帆，权重 11-25 前 Apache-2.0 ⇒ 当前 `open_weights=false`；与 D59 Base 分列）。
- **批次** `b354w1` 已登记（`docs/batch_claim_ledger.jsonl` 356 → 357），`submitted_files` 5 个。
- **附带报告** `temp/d60/open model top5 20261114.md`：当时用的是**旧 AA 副本**（`temp/d40_aa_models.json`，735 条 / 内容截止 2026-09-07），不是 AA 10-30 快照；该报告未重算，数据源问题见 `temp/d60/data_source_correction_20261114.md`。

### Changed

- `model_data_v2.jsonl` +5；`docs/batch_claim_ledger.jsonl` +1；新增 `scripts/d60_s2_build.py`、`docs/D60_REPORT.md`、5 个 `incoming/models/b354w1__*.jsonl`。

### 数据源修复（补录，不新增模型）

- **Arena**：`temp/d39_arena_raw.json` 实为 **2026-11-08** 快照（text 420 / coding 415 / math 404；`meta=null`），用 `scripts/d60_import_arena_elo.py --snapshot 2026-11-08` 补 **329 条 / 112 条记录**；MiMo Pro/Flash 各 3 条、Inkling 2 text/coding 2 条；主库 arena 日期补齐 11-08。
- **AA**：`temp/d40_aa_models.json` 是 09-14 基线副本（735 条 / 截止 09-07），不是 10-30 快照；当前 AA 页 **981 条 / 截止 11-12 / Intelligence Index v5.0.1**。用 `scripts/d60_import_aa.py` 补 **261 条 0–1 单项分 / 31 条记录**（MiMo Pro/Flash 各 9、M3.1 9、Hy4 GA 4、Inkling 2 10；Hy4 Preview 未收录）。
- **口径**：AA 综合指数仍不写入 `benchmarks.independent`（C-2“复合指数不导”）；当前 II v5.0.1 只留在 `temp/d60/aa_models_20261114.json` 与 `.meta.json`，避免与 v4.1.1 混比。
- **验收**：全库 **1048 / ERROR 0 / WARN 0**；QA 与补前一致（`o1=10 / c4=2 / r1=r2=0 / b2=10`）；备份 `backups/model_data_v2.pre-d60-arena-20261114-150949.jsonl`、`backups/model_data_v2.pre-d60-aa-20261114-151005.jsonl`。

### 补录（2026-11-16）

- **Hy4 flash**：`tencent:hunyuan-hy4-flash:base`（2026-11-16，224B 总参含 64B Engram / 12B 激活，1M 上下文、最大输入 960K / 输出 64K，原生多模态、图片理解；API-only，官方计划开源但未给日期 ⇒ `open_weights=false` / `license=null`；USD `$0.070 / $0.281 / $0.003`，CNY `¥0.5 / ¥2 / ¥0.02` 入 notes；benchmarks 三数组留空，未把第三方 TB4.0 19.2 当 independent）。
- 主库 **1048 → 1049**；门禁 **ERROR 0 / WARN 0**；QA 硬错与 D60 基线一致，`a4a=52`（+1，`output.image` 按保守口径留 null，非硬错）。
- 批次 `b355w1` 已登记（357 → 358）；incoming `b355w1__tencent__hunyuan-hy4-flash__base.jsonl`。

### 口径与验收

- **5/5 单文件门禁 ERROR 0/WARN 0**；全库 **1048 / 0 / 0**；`qa_outliers` `r1=0 / r2=0`，硬错 `o1=10 / c4=2` 与 D59 基线一致，无新增硬错。
- **ERNIE CNY 价不折 USD**：官方分时价高峰 2/0.2/8、空闲 1/0.1/4 元每百万 token（11-30 前 5 折）仅写 `pricing.notes`，六价键与 currency 全 null——库内 `currency` 必须 USD，本轮无汇率依据，不擅自折算。
- **Ling 3.2 定价 T1**：官方价目表只列 3.1（¥2/¥6），3.2 上线前两周免费、后价未上表；$0.30/$0.90 来自媒体转述官方发布，`confidence=T1`。
- **Inkling 上下文口径**：model card/新闻页称 1M，Tinker 当前仅 64K/256K 服务档；标称记 1,048,576，服务上限在 `architecture.notes` / `pricing.notes` 留痕。
- **Qwen4 benchmarks 留空**：官方产品页只给规格、未公布跑分，S2 不编造。
- **P2 未采**：SWE-2 Flash / GPT-6 Cyber / KT Mi:dm K 3.0 Pro 留待下轮；Qwen4-Plus 官宣未开放，继续观察。

## [D59] - 2026-11-11

**增量更新：S0 双轨扫描 + S1 拍板 + S2 补采 15 条**（Qoder 会话 `29afb6cb` 06:32 报错 145 断在 S2 准备阶段，WorkBuddy 按 `qoder-takeover` 导包接手补跑 S2→S5）：主库 **1028 → 1043（+15）**；丙类 4 条字段更新已落库；门禁 **ERROR 0 / WARN 0**、`r1=r2=0`。详见 `docs/D59_REPORT.md`。

### Added

- **甲 7 条（本轮新发布）**：Claude Fable 5.2 / Mythos 5.2（11-09，官方新闻稿 $8/$40；Mythos 按库内 `mythos-5.1` 独立行先例立行）、Hy4 GA（11-04，**判定不同 checkpoint 立行**，GA 权重未放出故 `open_weights=false`，不照抄 preview 的 Apache-2.0）、Muse Ember（11-09，Meta 全域 000 走 T2/T3 降级）、Ripple-65B-Preview（**新厂商 Ricursive Intelligence 首条**，65B Dense / Apache-2.0）、ERNIE-5.5-Flash-Base（11-05，台账补漏，OR 只有 Preview）、LongCat-2.5 GA（**发布日三口径冲突留 null**）。
- **乙 8 条（上轮漏采）**：Gemini 4 Carbon（Arena 文本榜 #1 / elo 1527，反推工具误配到 `gemini-4-argon` 判 naming_diff，人工复核提出）、LFM3-1.7B（只采文本版）、GLM-5.3-FlashX-Legal、Spark X2.6（云端版）、openPangu-2.0 Pro / Flash（分立两行）、LongCat-2.0（D38 查证却漏采至今）、Moondream 3.1（**新厂商首条**，日期修正为 07-07）。
- **新厂商前缀 ×2**：`ricursive`（Ricursive Intelligence，官方域 ricursive.com，⛔ 与 Recursive Flint 是两家）、`moondream`。
- **文档修订**：`docs/跟踪源清单.md` 补「D59 复测结果」段（腾讯混元 200 只回 6,893 B SPA 壳 ⇒ 不能定 T0；新增 `www.minimax.cn/news` 与 `docs.bigmodel.cn/sitemap.xml` 两条可用入口；Anthropic news 200 正文完整）；`docs/增量更新工作流.md` 第 182 行「Claude Mythos 5.1 未入库」过时句保留历史并加更正注。

### Changed

- 丙类 4 条字段更新（Qoder 落库）：`kimi-k3.1-pro` / `step-5-preview` 权重兑现（后者许可文件实为 `LICENSE.txt` 而非 `LICENSE`，且 `release_date` 继续留 null），`gpt-6.1-terra` / `glm-5.3-flash` 补服务档防重（FlashX 依据升级为 T0 官方 Model Code）。
- 批次 `b353w1` 已登记（`docs/batch_claim_ledger.jsonl` 355 → 356），`submitted_files` 15 个。

### 口径与验收

- ⛔ **9 条定价六键 + `currency` 全 null**：OpenRouter 转售价不冒充官方刊例价，数值只进 `pricing.notes` 留痕；仅 Fable 5.2 / LongCat-2.0 有官方一手价填 T0，Muse Ember / Mythos 5.2 / Gemini 4 Carbon 按转述或交叉印证填 T3/T1。
- 验收：15/15 单文件门禁 ERROR 0/WARN 0；全库 **1043 / 0 / 0**；与 `HEAD` 逐条比对，**既有 1024 行逐字节未动**（变化的 4 条恰为丙类字段更新）、`benchmarks` 数组零缩水；`qa_outliers` `r1=0 / r2=0`，硬错 `11→12`（+1 仅 `meituan:longcat-2.5:base` 发布日留 null，属知情保留）。
- `candidate_diff` 复跑 18 条甲乙候选：NEW 3（恰为用户剔除的 Particle-1 / Recursive Flint / Elorian Glimpse）、EXISTS 14、CHECK_VARIANT 1（Hy4 GA 按名误配 preview，实已立行 `tencent:hunyuan-hy4:base`）。
- ★ **复验驳回一条**：S0 结论「`docs.anthropic.com/en/release-notes/api` 从 200 退化为地区封锁跳转」在 `temp/d59/` 无对应快照、无法复验（`anthropic_news.html` 里 28 处 `region` 均为 HTML `role="region"` 属性）⇒ 未写回常驻文档，下轮 S0 前单独复测。

## [D58] - 2026-11-04

把**我们跟踪的非官方榜统一收成「小众榜」**（用户口径：小众榜 = 一类非官方榜，**是跑分排行下拉里的一个分组，不是独立页面**）：
①**致知**（个人长期追踪榜）的分数入主库 → 新增 benchmark `致知·逻辑榜` / `致知·视觉榜`，**38 个模型各 +1 条 independent 跑分（2159 → 2197）**，记录数不变 **1028**；
②**atmeplz / galbands** 只在页面呈现（**不入主库**），随下拉切换，未匹配行标「未收录」。
门禁 **ERROR 0 / WARN 0** 与基线一致。详见 `docs/D58_REPORT.md`。

### Added

- **跑分源 ×2（新分组「小众榜」）**：`致知·逻辑榜`（logic 2026-11，31 条）/ `致知·视觉榜`（vision 2025-11，7 条），score = 站点「中位分数 ÷ 100」，`config` = `<榜期> 月榜 · <站点档位>`，`source_type=独立第三方评测（其它）`、**confidence=T3**（私有题库 28 题、不公开、不可复核；极限分/实测成本/耗时/Token 写进 notes）。合并批次 `d58_zhizhi_202611`，`union_by_key`（主键 benchmark,config,date）不覆盖既有条目。
- **小众榜分组（跑分深度 / 跑分排行）**：跑分排行下拉改为 **`<optgroup>` 按组分组**（独立评测 / Arena 子榜 / **小众榜**），小众榜下共 **12 个榜**：
  - 致知 2 个（逻辑 30 条 / 视觉 7 条，来自主库 independent）
  - **atmeplz 5 个**（综合 + 文字/前端/后端/知识方向，2026-09-11 快照）
  - **galbands 5 个**（综合 / 同人 / 原创 / 长程 / 翻译，2026-10-09 快照）
  - 表格对未匹配行显示站点原名 + **未收录** 标记（不可点开档案），已收录行可直连档案抽屉；工具栏显示该榜口径说明与未收录条数。
- **外部榜数据**：`viz/data/niche/{atmeplz,galbands,arenaofbias}/<date>/` 存原始快照；`scripts/build_niche_boards.py` 归一为 `viz/data/niche/sources.json`（含匹配结果与缺口），`build_leaderboard()` 读取合并，不进主库。
- **数据快照**：`viz/data/niche/zhizhi/2026-11/{logic,code_v3,vision}.csv`（含成本/耗时/Token/档位列）随仓库入库；导入脚本 `scripts/d58_zhizhi_import.py`（显式别名裁定 57 条 + 模糊阈值 0.86）。
- **跟踪源清单 C-5**：新增抓取要点与覆盖基线（logic 35/39=89.7%、code_v3 19/19=100%、vision 8/20=40%）。

### Notes

- **`code_v3` 有意不入主库**：站点只发任务级评级（Pass / `4/A+(341.72)` / Failed / Skip），**自身不出合成分**（`benchmark-domain.js` 仅排序用等级序）。自造「等级指数」= 引入无出处数值分且与百分比口径混层，故只在页面呈现评级；若站点日后发总分再补录。
- **身份粒度**：一律落该型号 base 记录、档位进 `config`（第三方档位不构成新立行依据）；唯一例外 `GPT-5.6 Luna (max)` → `openai:gpt-5.6-luna-max:base`（该家族无 base 记录）。
- **同型号多行取中位分最高者**（如 Opus 5.5 `xhigh` 与 `xhigh w/ refuse`）——被丢弃行仍在站点 CSV 快照里可查。
- **缺口 16 行**：`openPangu-2.0-Pro/-Flash`、`LongCat-2.0`、`Spark X2.6`（2026 新模型，**建议进 S0**）+ 13 个 2025 年老视觉/非主线型号（`Seed-1.6` 系、`GLM-4.5V`、`Step-3`、`qwen-vl-max`、`hunyuan-*-vision 0619`、`SenseNova-V6`、`ERNIE 4.5 Turbo VL`），后者不在采集口径内，不为对齐榜单补采。
- **模糊匹配踩坑留痕**：`Gemini 3.7 Flash` 被 0.94 相似度误配到 `gemini-3.8-flash`，已改显式裁定 → 再次印证「高分≠正确，别名表必须逐条过目」（D53 同款教训）。
- **「小众榜」是分组不是页面（口径修订）**：初版做成了侧边栏独立页；用户澄清「小众榜是那些非官方的榜，我们跟踪好几个，不是要作为一个独立入口」后改为下拉分组，独立页与 `GET /api/niche` 已撤除。
- **atmeplz / galbands 不入主库**：前者是「客户端 × 档位」的端到端工程产出（D53 已裁定不构成立行依据），后者是 OpenRouter 目录镜像的 RP 竞技场（混入大量非前沿/聚合器路由，D55 定为发现源）。两者只在页面呈现，`scripts/build_niche_boards.py` 生成 `sources.json`，主库 1028 条不变。
- **外部榜匹配只做确定性判定**（不用相似度）：①清洗后精确相等；②「型号+档位」唯一命中（主库常把档位拆成独立行）；③白名单后缀（`-high/-none/-max/-preview/日期/参数量`）且全库唯一；④人工裁定表（`gemini40930`→`gemini-4-argon` 等 3 条）。为此**故意放过** `Claude Sonnet 5→5.5`、`MiMo-V2.5→Pro` 这类「差一点」的名字——宁可标未收录，也不误标。命中率：galbands 综合 93/124（75%）、atmeplz 18/31（58%）、arenaofbias 42/59（71%）。

## [D57] - 2026-10-31

D56（10-11）以来 19 天窗口的**新主线模型全量补采** + Qwen3-VL 存量缺口首批。记录数 **1015 → 1028（+13）**；另 3 条变体挂现有记录 notes（不立行）。**门禁 ERROR 0 / WARN 0**（源文件 13/13 同样 0/0）；qa_outliers **硬错零增长**（o1=9 / c4=2 不变，其余硬错 0）、**r1=0 / r2=0**（修 9 处基准名异写）。详见 `docs/D57_REPORT.md`。

### Added（13 条，batch `b352w1`）

- **Meta ×1**：`meta:muse-wonder:base`（rd 2026-10-12，ctx 1,048,576，$4/$20/cached $0.20；参数量官方未披露；Arena 三榜 #3/#8/#23，T3＝官方定价页不可达，价取 OpenRouter）。
- **OpenAI ×1**：`openai:gpt-6.1-terra:base`（rd 2026-10-26，ctx 1,050,000、max_out 128K，$1/$5/cached $0.05/batch $0.5-2.5；12 条官方自报，T1）。
- **Moonshot ×1**：`moonshot:kimi-k3.1-pro:base`（rd 2026-10-23，**2800B 总 / 104B 激活 MoE**，ctx 1,048,576，$2/$10/cached $0.20，33 条自报，**T0**；权重承诺 11-04 前释出，采集时 open_weights=false）。
- **Mistral ×1**：`mistral:mistral-large-4:base`（rd 2026-10-27，**1050B / 49B MoE**，ctx 1,000,000，$0.70/$2.10，**Mistral Ecosystem Open-Weight License（modified MIT）**，T1；参数量三口径已留痕）。
- **MiniMax ×1**：`minimax:minimax-m3.1-flash:base`（rd 2026-10-19，**428B / 23B MoE**，ctx 1,000,000，$0.15/$0.60/cached $0.015，**T0**）。
- **DeepSeek ×1**：`deepseek:deepseek-v4.1-flash:1017`（rd 2026-10-17，552B / 16B，ctx 1,048,576、max_out 393,216，$0.30/$1.20（空闲减半），MIT，**T0**；与 09-10 版的差异与"定价不变"均留痕）。
- **NVIDIA ×1**：`nvidia:nemotron-3.5-super-vl:base`（rd 2026-10-15，**120B / 12B MoE**，ctx 1,000,000，$0.15/$0.50/cached $0.02，OpenMDW-1.1，36 条自报）。
- **Inception Labs ×1**：`inception-labs:mercury-3:base`（rd 2026-10-19，**diffusion-based LM**，ctx 1,000,000，$0.20/$0.70/cached $0.02（首发 5 折 0.10/0.35），**T0**）。
- **Reflection AI ×1**（新厂商首条）：`reflection:beam-1.0-501b-a23b:base`（rd 2026-10-16，**501.3B / 23.4B MoE**，ctx 1,048,576，Apache-2.0，**T0**；官方 API 免费公测无刊例价 ⇒ pricing 全 null）。
- **Alibaba ×4**（Qwen3-VL 存量缺口首批）：`qwen-3-vl-235b-a22b:instruct` / `:thinking`（rd **2025-09-23**）与 `qwen-3-vl-30b-a3b:instruct` / `:thinking`（rd **2025-10-04**），均 235B/22B 与 30B/3B、ctx 1,000,000（256K 原生 + 扩展）、Apache-2.0、**T0**。⚠ 日期按官方 GitHub News 更正，非媒体推测的 2026-10。

### Changed

- **基准名大小写归一 9 处**（否则跨记录检查 r2 由 0 变 9）：`SWE-bench Pro`→`SWE-Bench Pro`、`tau2-bench telecom`→`Tau2-bench Telecom`、`CharXiv reasoning`→`CharXiv Reasoning`、`AA-Omniscience accuracy`→`AA-Omniscience Accuracy`（nemotron-3.5-super-vl）；`GDP.pdf`→`GDP.PDF`、`MMMU-Pro (w/ python)`→`MMMU-Pro (w/ Python)`、`CharXiv (RQ, w/ python)`→`CharXiv (RQ, w/ Python)`（kimi-k3.1-pro）；`Vals Finance Agent V2`→`Vals Finance Agent v2`（muse-wonder）；`τ³-bench Banking`→`τ³-Bench Banking`（mercury-3）。主库与 `incoming/` 源文件同步修改。
- **3 条变体挂现有记录 notes**（用户裁决不立行）：Muse Spark Open → `meta:muse-spark:base`；LFM2.5-24B-A2B → `liquid:lfm2.5-8b-a1b:base`；Ling-3.1-flash-1019 → `inclusionai:ling-3.1-flash:base`。

### 观察清单（未采）

Unbiased Pareto 26.9/26.10（疑聚合路由）、Particle-1（DeepSeek 衍生）、Elorian Glimpse、Moondream 3.1、Recursive Flint、PrismML Ternary Bonsai；智谱 GLM-5.4/5.5 与小米新模型截至 10-30 未发布。

## [D56] - 2026-10-11

D55 检出的前沿缺口**全量采集**（用户裁决「全部采」）。记录数 **995 → 1015（+20）**；**门禁 ERROR 0 / WARN 0**（源文件 20/20 同样 0/0）；qa_outliers **r1=0 / r2=0**，`o1` **5→9**（+4 为官方未标注发布日，按红线留 null），`c5` 19→20（`ling-3.1-flash` 轻量档 + 560B 总参，稀疏 MoE 疑点级）。详见 `docs/D56_REPORT.md`。

### Added（20 条，batch `b351w1`）

- **Google ×2**：`google:gemini-4-argon:base`（**Gemini 4 世代首发**，rd 2026-09-30、ctx 1M、max_out 1M、$2/$10/cached $0.10 推广价，T1）；`google:gemini-3.5-flash-lite:base`（rd 2026-07-21、ctx 1,048,576、$0.30/$2.50/cached $0.03 + batch $0.15/$1.25，价 T1 / 规格 T3）。
- **ByteDance ×4**：`seed-2.1-pro`（ctx 1,048,576、¥6/¥30 折算 $0.8911/$4.4557）、`seed-2.1-lite`（$0.1188/$0.4010）、`seed-2.0-lite`（ctx 262,144、$0.0891/$0.5347）、`seed-2.0-mini`（$0.0297/$0.2970）——均为 T1（火山方舟文档页 JS 渲染，正文不可直访），`seed-2.1-lite` / `seed-2.0-lite` / `seed-2.0-mini` 三条 release_date 官方未标注 ⇒ **null**。
- **Liquid AI ×2**：`liquid:lfm2.5-8b-a1b`（8B/A1.5B、ctx 131,072、LFM Open License 1.0）、`liquid:lfm2.5-vl-3b`（3.1B dense VLM、ctx 32,768）——**T0**，各带 10 / 19 项官方自报跑分。
- **Poolside ×2**：`poolside:laguna-xs-2.1`（33B/A3B、ctx 262,144）与 `poolside:laguna-s-2.1`（118B/A8B、ctx 1,048,576），OpenMDW-1.1，$0.10/$0.20，**T0**。
- **其余 10 条**：`anthropic:claude-haiku-5.5`（rd 2026-10-07、ctx 1M、$0.10/$0.50，T1）、`alibaba:qwen-3.5-plus`（**T0**，ctx 1M、思维链 81,920、$0.115/$0.688 + cache_write/batch 齐）、`meituan:longcat-2.5-preview`（**T0**，官方页自带 USD 栏 $0.30/$1.20）、`stepfun:step-5-preview`（**T0**，ctx 1M、$1.00/$2.70）、`sensetime:sensenova-6.8-flash-lite`（**T0**，SenseNova 6.8 版本号经官方域 + GitHub 组织双重确证，定价全 null＝付费档未上线）、`inclusionai:ling-3.1-flash`（560B/A25B、ctx 1M/体验期 262,144、$0.30/$0.90，T1）、`cognition:swe-2`（**T0**，Kimi K3 2.8T 基座 RL 后训练、$3/$15、首个支持推理力度档位的 SWE 模型）、`nvidia:nemotron-3-nano-omni-30b-a3b`（**T0**，31B/A3B、原生视听文、NVIDIA Open Model License）、`china-telecom:xing4.0-29b-a4b`（**存疑项核属实**，中国电信星辰、29B/A4B、Apache-2.0）、`sha-ai-lab:atria-dawn-preview`（**存疑项核属实**，上海 AI Lab Atria 系列、744B/A40B、MIT、ctx 256K）。

### 别名裁定（不落库）

- `gpt-6-chat`（galbands #5）→ **`openai:gpt-6-sol:base`**（库内已有）：官方发布说明「Plus/Pro/Business/Enterprise use GPT‑6 Sol; Free and Go use GPT‑6 Luna」，ChatGPT 侧「GPT-6」非独立模型；`chat-latest` 为滚动别名。⚠ 反证 techpulse.press 称的 plain `gpt-6`（10M/$5/$25）含伪造 API 参数且与官方时间线冲突，**未采**。
- `Doubao Seed Evolving`（arenaofbias + galbands #14）→ **`bytedance:seed-2.1-pro:base`**（本轮新建）：官方「统一 Model ID 自动获取最新版本」的滚动入口，非独立 checkpoint；价格与 2.1-pro 同轴。

### Changed

- **基准名大小写归一 4 处**（否则跨记录检查 r2 由 0 变 3）：`SWE-bench Pro`→`SWE-Bench Pro`（atria-dawn-preview）、`Tau3-Bench`→`TAU3-Bench`（xing4.0）、`BFCL V4`→`BFCLv4`（lfm2.5-vl-3b）、`BFCL v4`→`BFCLv4`（atria-dawn-preview）。主库与 `incoming/` 源文件**同步**修改。
- `cognition:swe-2` 的 `architecture.notes` 修正「Kimi K33」笔误为「Kimi K3」（官方原句其余 12 处均为 K3）。

### Notes

- ⚠ **`o1` 5→9 的增量须解释**：4 条新增命中全部是「官方未标注发布日」留 null（`seed-2.1-lite` / `seed-2.0-lite` / `seed-2.0-mini` / `step-5-preview`），属 `o1` 定义内命中，**非数据缺陷**。
- 人民币定价统一按 **1 USD = 6.7330 CNY**（外汇交易中心 2026-10-09 中间价）折算，原价写入各条 `pricing.notes`，未静默改单位。
- 本轮 `huggingface.co` 全程不可达（hf-mirror 302 回原站），所有 HF 侧参数改由厂商官方文档 / 模型卡正文取得并逐条写明降档理由。

## [D55] - 2026-10-10

接入两个新私榜为 **S0 发现源**（用户「也可以作为来源」），**本轮无数据变更**（主库维持 995 条）。`docs/跟踪源清单.md` §C 新增 **C-3 arenaofbias**（真端点 `api.arenaofbias.icu/api/bootstrap`，978 KB / 59 模型 / 927 works；**不含票矩阵故无法离线复算 Elo**，只作发现源不作排行源）与 **C-4 galbands**（`/api/leaderboard` + `/api/models`，396 模型 / 五榜；行名带 `Vendor: ` 前缀，比对前须剥）。收录对齐：arenaofbias 40/59 = 67.8%，galbands 综合评分榜 98/124 = 79.0%。产出 ~22 条前沿缺口候选 → **D56 全量采集**。详见 `docs/D55_REPORT.md`。

## [D54] - 2026-10-10

用户交付清单（`F:\project_temp\localAgent\temp\model_ctx_gap_20261010\GAP_LIST.md`）：**ctx 缺口补缺 + 聚合商别名裁定**（触发源 = localAgent `wip_chat_3directions` 要接「压缩主动触发」）。记录数 **993 → 995（+2）**，门禁 **ERROR 0 / WARN 0**；qa_outliers **r1=0 / r2=0**，硬错 `o1=5`（**4→5**，见下）/ `c4=2`。**6 条清单：5 条解决、1 条无法映射。** 详见 `docs/D54_REPORT.md`，消费方回填答复见 `temp/model_ctx_gap_20261010/GAP_LIST_ANSWER.md`。

### Added

- **`sha-ai-lab:intern-s2-preview:base`（b350w1）** —— 上海AI实验室 Intern-S2 **35B-A3B** 科学多模态基座（预览档）。**identity 裁定**：localAgent 在用的裸名 `Shanghai_AI_Laboratory/Intern-S2-Preview` **≠** 库内 `intern-s2-397b`，两者 config 架构不同（`intern_s2_preview` hidden 2048/40 层/256 专家 **vs** `qwen3_5_moe` hidden 4096/60 层/512 专家）⇒ 独立成行。rd 2026-05-15（ModelScope 建仓日）、ctx **262144**、total 35B（官方 README）、active null（官方未披露）、Hybrid（`layer_types` = linear×3 + full×1）、Apache-2.0、含独立时序模块 `ts_config` 与 MTP 层。
- **`sapiens-ai:agnes-2.5-flash:base`（b350w1）** —— Sapiens AI/Agnes AI 文本模型。**identity 裁定**：**独立模型**，非 `agnes-2.5-pro-beta` 的别名 —— 官方描述 Flash 为 *"Generally available upgrade of Agnes 2.0 Flash"*，Pro 才是 pro-beta 的商业稳定版。ctx **512000**、max_output **65536**、定价（list）**$0.05 / $0.15 / cached $0.005**（当前价 $0 限时免费，同时覆盖 `agnes-3.0-flash`）、闭源 API、reasoning true。

### Changed

- **`nvidia:nemotron-3.5-lightning:base` 补 `context_window_tokens`：null → 1000000**（本记录唯一空字段）。证据 = NVIDIA 官方 HF 模型卡 `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` 逐字 *"Context Length | Up to 1M tokens (for single H100 deployment, we use 256K)"*；该仓 `config.json` 的 `max_position_embeddings=262144` 只是 BF16 单卡部署默认（官方 README 明示 1M 需 8×H100/GB200/B200），沿用库内同系列 Nano/Super/Ultra 的 1,000,000 口径。取证段落写入 `architecture.notes` / `meta.notes`。

### 别名裁定（不落库，产出映射表）

- `nemotron-3.5-lightning-free`（opencode）→ `nvidia:nemotron-3.5-lightning:base`，ctx **1000000**（`-free` = 免费额度**服务档**，按 D51–D53 口径不立行）。
- `deepseek-flash`（opencode zen go）→ `deepseek:deepseek-v4.1-flash:base`，ctx **1048576**（依据 OpenRouter `~deepseek/deepseek-flash-latest` 的 `alias_target`；两候选 ctx 同值故取值无歧义）。
- `gpt-5.6-luna`（ice/renice）→ `openai:gpt-5.6-luna:base`（无法确认时兜底 `-max`），ctx **1050000**（库内四变体 ctx 全同）。
- `big-pickle`（opencode zen）→ **无法映射**：官方匿名 stealth 模型，无 model 目录/模型卡，库内与主流聚合源 0 命中 ⇒ 不入库、不给 ctx。

### Notes

- ⚠ **`o1` 4→5 的增量须解释**：新增命中 = `sapiens-ai:agnes-2.5-flash:base`（官方页未标注发布/上线日、AA 无此模型页 ⇒ 按「查不到=null、不伪造」留空）。属 `o1` 类别「官方未公告的新模型」的定义内命中，**非数据缺陷**；待官方给出日期后补。
- §4 全库层面 `context_window_tokens` 缺口**未处理**（清单标「非本任务必需」）：现库 **187/995（18.8%）** 缺失，top = `google`(13)/`microsoft`(6)/`alibaba`(5)/`openai`(5)…。
- 顺带发现的额外缺口（本轮未采，仅登记）：`sha-ai-lab:intern-s2-preview-397b`、`sapiens-ai:agnes-2.5-pro`（GA）、`sapiens-ai:agnes-3.0-flash` / `agnes-3.0-flash-max`。
- 采集提示词加固建议：本机 HF 直连需先 `unset HTTP_PROXY HTTPS_PROXY`（本轮 1 个 subagent 因死代理返回 000，改用 hf-mirror 绕过）。

## [D53] - 2026-10-01

用户拍板（原文「这几个待条件全要。另外这里有一个私榜…我认为可信度较高，请你假设它是权威信源…对比一下，看看有多大的偏差，包括收录情况和能力排行评分情况」）：**D 类 12 条真候选采集入库 + 私榜对标分析**。记录数 **982 → 993（+11）**，门禁 **ERROR 0 / WARN 0**；qa_outliers **r1=0 / r2=0**，硬错为既有存量 `o1=4` / `c4=2`。详见 `docs/D53_REPORT.md`。

### Added

- **D 类 11 行入库（`b349w1`）**，来源 = D52 C1「Arena 榜单全量反推」四分类的 **D 类真候选**：
  - `openai:gpt-5.3:base` —— GPT-5.3 通用（Chat/Instant 形态），rd 2026-03-03、ctx 128K、**$1.75/$14/$0.175**（T0 官方帮助中心价目表）、elo text 1450/coding 1498/math 1431；**已过期**（官方弃用页 2026-05-08 弃用、2026-08-10 关停，替代 `gpt-5.6-sol`）。
  - `openai:gpt-5-pro:base` —— rd 2025-08-07、ctx 400K、**$15/$120**（batch $7.5/$60，cache 均 null；T1 两源交叉）、elo text 1435；**已过期**（官方标 Deprecated，计划退役 2026-12-11、API 仍可调）。
  - `baidu:ernie-5.0:base` —— 文心 5.0（**MoE 2.4T**），rd 2025-11-13、ctx 128K、**$0.89/$3.56**（¥ 刊例折算，T0）、elo text 1449；命名**归一去 `Preview` 后缀**（沿用 D52 `ERNIE-5.1-Preview` 先例）。
  - `zhipu:glm-5v-turbo:base` —— rd 2026-04-02、ctx 200K、**$0.7418/$3.2641/$0.178**（国内刊例折算，T0；国际 Z.ai $1.2/$4.0 留痕）、elo text 1433/coding 1488/math 1437；`open_weights=false` **经 HF 官方组织直查确认**。
  - `amazon:nova-2-lite:base` —— rd 2025-12-02、ctx **1M**、**$0.33/$2.75/$0.0825**（us-east-1 In-Region；global CRIS $0.30/$2.50 留痕）、elo text 1335/coding 1393/math 1332。
  - `stepfun:step-1o-turbo:base` —— `Step-1o Turbo Vision`，rd 2025-02-14、ctx 32768、**$0.3709/$1.1869/$0.0742**（T0）、elo text 1320；命名不挂 `-vision`（与库内 stepfun 主名口径一致）。
  - **`reka` 厂商节点首次建立（3 行）**：`reka:reka-core-20240904:base`（$2/$6，elo text 1288/coding 1316/math 1246）、`reka:reka-flash-20240904:base`（21B Dense，$0.8/$2，elo text 1272/coding 1292/math 1232）、`reka:reka-flash-21b-20240226:base`（21B Dense，$0.8/$2，elo text 1227）；三者均**闭源**（Reka 开放权重始于 2025 年 Flash 3 系）且**均已退役**（官方 Gateway 下架 + AA 明示 deprecated）⇒ `verification_status=已过期`。
  - `cohere:aya-vision-32b:base` / `cohere:aya-vision-8b:base` —— rd 2025-03-04、ctx 16K、pricing 全 null（无官方刊例价）、license **CC-BY-NC 4.0（含 Cohere Labs 可接受使用政策）**、elo text 1267 / 1223。

### Changed

- **`-online` 变体裁定为「不立行」（新增服务档判例）**：Arena 榜上 `reka-flash-21b-20240226-online`（text r322 elo 1234）与 base（r327 elo 1227）**各有独立 elo**，但经裁定为**同一模型的联网检索/在线服务配置**（服务档）⇒ 只进 `reka-flash-21b-20240226` 的 `meta.notes` 防重。判据：① LMSYS 原始榜表该行「知识截止」列写 `Online` 且来源链指向 Reka HTTP API 文档；② 官方文档逐字 `use_search_engine: Optional, boolean, whether to use a search engine.`（同一 `model_name: "reka-flash"` 的请求级参数，无独立 model id / 定价 / model card）；③ explainx.ai 官网链同指该 API 页。**在 D51「effort 档立行」之外多划一条边界：非 effort 档的服务配置即使有独立 elo 也不立行**。
- **`glm-5v-turbo` 的 HF 降级声明修正**：采集时 `curl huggingface.co` 返 HTTP 000（**代理未清所致的假阴性**）；本轮 `unset` 后直访成功，全站搜 `GLM-5V-Turbo`/`5V-Turbo`/`glm-5v` **命中 0 个官方仓库**、官方组织 `zai-org` 下无 `GLM-5V` 系 ⇒ `open_weights=false` 与「无开放权重」**确认成立**，作为【后续独立复核】追加进 `meta.notes`。

### Fixed

- **`reka-core-20240904` / `reka-flash-20240904` 补 `pricing.effective_date`**：原带门禁 **WARN 1**（有定价缺生效日；全库 379 条有价记录零缺失 ⇒ 硬约束）。官方页未标价生效日 ⇒ 按库内惯例（D47）取采集核对日 **2026-10-01**，与同厂商 `reka-flash-21b` 条目同口径。
- **基准名大小写归一（消 qa `r2` 回归）**：`reka-flash-21b-20240226` 的 `MT-bench` / `Perception-test` 归一为 **`MT-Bench`**（库内 24 条一律大写 B）/ **`Perception-Test`**（与同源同分的 `reka-core/-flash 20240904` 条目一致，同为 arXiv:2404.12387 Table 5）⇒ `r2` **2 → 0**。

### Note

- **私榜对标（用户任务②，假定 `atmeplz.github.io/ai-test-prompt` 为权威信源）**：**收录** —— 30 个基础模型库内**已收 23 个（76.7%）**，未匹配 7 条中 2 条匿名（`stealth`，非采）、2 条实为已收（`DSV4F0731`=缩写、`DSV4F-VE-ocgo`=同族），**真缺口仅 2–3 条**（`gpt-5.6-cyber`、`seed-2.1-pro`、待核 `gpt-5.6-sol-0829`）。**排行** —— 可比 14 样本上私榜总分 vs 库内 LMArena text elo **Spearman ρ=+0.767**（同测文字能力 ρ=+0.653），**11/14 位移 ≤3 位**、最大 6 位，方向零反转；结构性差异源于私榜含**工程题**（后端强的 `glm-5.3-flash` 被抬高、纯对话强的 `muse-spark-1.2` 被压低），属尺子差异非数据错误。**厂商面** —— 私榜 17 个 vendor 库内已覆盖 16 个（仅匿名 `stealth` 无）。**库内短板** —— 全库 elo 覆盖率 **256/993 = 25.8%**（`arena_elo` 共 740 条）。
- **本轮新发现（待议）**：① 门禁 `validate_model_data.py` **不校验** `arena_elo[].sub_benchmark` 枚举（写成 `"LMArena text"` 仍回 ERROR 0，本批靠人工复核抓到）；② `open_weights` 的 HF 核验受网络影响，假阴性会写成错误降级声明（建议把「先 `unset` 代理并自证 curl 返回码」写进采集提示词）；③ `gpt-5-pro` 仅「Deprecated 未退役」却记 `已过期`，口径偏严（存疑留痕，本轮不动）。

## [D52] - 2026-10-01

用户拍板（原文「A 全 / B 全 / C 前三 / 按序开始做」）：**D51 三遗留清账 + S0 口径升级 + 体检器扩容 + G3/G4 处置**。记录数 **977 → 982（+5）**，门禁 **ERROR 0 / WARN 0**；qa_outliers **r1=0 / r2=0**，硬错为既有存量 `o1=4` / `c4=2`。详见 `docs/D52_REPORT.md`。

### Added

- **`zhipu:glm-5.3-max:base`（B3，补 D51 漏项）**：取值依据 = Arena 2026-09-25 快照三榜独立 elo（text r24 **1480** / coding r29 **1522** / math r16 **1497**，`thinkingMode=max`）；按「独立测量身份」口径立行（b347w1）。其余字段继承同族 `zhipu:glm-5.3:base`（753B/40B MoE、ctx 1M、$1.1255/$3.9394/$0.2814、MIT）。
- **G3 立行 4 条（C3，b348w1）**：
  - `baai:arex-2:base` —— 27.36B Dense 多模态 agent 模型（Qwen3.8-27B 基座 + linear/full 混合注意力），ctx 262144，6 条自报（GAIA 0.922 / BrowseComp 0.84 等），ModelScope 官方卡 **T0**。
  - `fireworks:ember-1:base` —— Fireworks 自研（官方「Fireworks Research」），MoE **2.78T**，基座 Kimi K3 后训练；ctx 1048576，$3.0/$15.0/$0.3，官方博客 + 模型页 **T0**；首次立 `fireworks` 厂商节点。
  - `inclusionai:realtime-venus:base` —— 9B 原生全模态（any-to-any，SigLIP2 + Whisper-Medium + 离散语音 token），ctx 40960，**25 条**自报（arXiv:2609.13814 Table 2–8），Apache-2.0。
  - `perceptron:perceptron-mk1.5:base` —— 具身 agent 模型，ctx 36864，$0.15/$1.5/$0.0375，官方模型卡 **T0**（跑分因官方以图片发布、经媒体转述标 `T0-自报-转述`）；首次立 `perceptron` 厂商节点。
- **补录 62 个历史采集文件（2026-10-01 追加指令）**：`incoming/models/` 顶层磁盘 414 个 vs 已跟踪 352 个 ⇒ D44 起各平台普遍漏 `git add -f`（`.gitignore:32` 的 `/incoming/models/*.jsonl` 整类排除），原始采集证据未进版本库。一次性补齐（62 files / 0.57 MiB）后 **414 = 414**；其中 **13 个为同物旧拼写版本**——D42 归一拼写（点号版）之前的连字符拼写产物，归一化后与库内点号版**全等** ⇒ **非新增模型**（`seed-2-0-code` ↔ `seed-2.0-code`、`nex-n2-5-mini` ↔ `nex-n2.5-mini` 等）。提交 `779197f`。
- **两条非范围剔除登记入 `docs/non_model_records.jsonl`（2026-10-01 追加指令）**：`unbiased:pareto:base`（§23(b) 组合 / 编排体）与 `prism-ml:ternary-bonsai-2-27b:base`（`prompt.md` L41 量化变体）。归档 **8 → 10 行**、既有 8 行**逐字节不变**（前缀比对 True）；新增两条门禁 **0 问题**（初版 1 ERROR「source_type 未在受控枚举」+ 1 WARN「参数量全空未声明未披露」已修），归档整体 ERROR 7→6 / WARN 10→9。

### Changed

- **B1 · xAI → SpaceXAI vendor 归一（21 条）**：只改 `basic_info.vendor` 显示名，`model_id` 前缀 `xai:` **保留**。判据 = 库内存在 295 条「前缀 ≠ vendor 显示名」反例 ⇒ 前缀是**短品牌 slug**、不随厂商改名漂移（避免主键/台账/脚本文档大范围漂移）。同步更新 `docs/prompt.md`（3 处）与 `docs/跟踪源清单.md`（4 处）。
- **B2 · `muse-spark-1.3` 家族定价改判**：base 由 `$0.10/$0.20/$0.01` 改判为 **`$1.25/$4.25/$0.15`**、confidence `T0→T1`、source_url 转 AA、`effective_date 2026-10-01`；1.1/1.2 同批把 confidence 归位（`T0→T1`）并换掉 `m.toutiao.com` 源（金额不变）。决定性证据 = OpenRouter 快照 `meta/muse-spark-1.3-contributor` = `$0.10/$0.20/$0.01`，与库内三值**逐一全等** ⇒ 当年把 contributor 刊例误读成 base 刊例；AA（slug `muse-spark-1-3`）亦给 `$1.25/$4.25/$0.15`。
- **G4 · 组件并入 2 条（不立行）**：`nex-agi:nex-n2.5-max` ← **Nex-N2.5-Max-DSpark**（77.5B / BF16 / draft block 5）、`nex-agi:nex-n2.5-pro` ← **Nex-N2.5-Pro-DFlash**（1.29B / BF16 / draft block 16）。官方 ModelScope/HF README 逐字：「A DSpark **draft model** for speculative decoding with Nex-N2.5-Max」「This repository contains only the draft model. **It is not a standalone language model** … The output distribution is that of Nex-N2.5-Max; the draft model only reduces latency」⇒ 投机解码草稿模型、非独立测量身份（同 D46 `inclusionai:ling-3.0-flash` ← `Ling-3.0-flash-dspark` 判例），关键信息并入 notes。
- **C1 · S0 口径升级为「差集式 + 榜单全量反推」双轨**：D39 的一次性方法（`temp/d39_gap_from_arena.py`，被 temp 清理后方法失传，致后续几轮退回差集式）固化为常驻工具 **`scripts/arena_gap_reverse.py`**，并写进 `增量更新工作流.md` §1.2 标为**必做**（不是可选）；工具新增 `ANON`（匿名/实验代号）与 `LEGACY`（老社区模型）自动打标。
- **C2 · `qa_outliers.py` 扩容 16 → 31 项**：补回 D34 原口径的 `a2`–`a8` / `p1`–`p2` / `b1`–`b2` / `n1` / `a6`（口径来源 = 幸存的 `temp/d34_a_class_report.md` + `temp/d34_scan_a_class.py`），docstring 重写并标注每项来源与本轮校准结论。

### Fixed

- **体检器判据缺陷三处校准（C2 当轮自引入、当轮修正）**：`p1`（初版把嵌入模型误报为「价格半填」——嵌入模型本无输出价；改为跳过**非生成式模型** + 降为「疑点」，命中 16 → 7）/ `p2`（`>=` 改严格 `>`，因 `doubao-function-call-model` 批量价等于标准价有 T0 官方注证，命中 3 → 2）/ `a4b`（pdf 口径差 + 采集缺口，降为「疑点」）。
- **`a8a` 的 `NC ` 误报**：原判据对全部模式做大小写不敏感子串匹配，`'NC '` 会命中**域名里的 "inc "**（实测 `sales@perceptron.inc 获取商业许可` 被判「可能含非商用条款」）⇒ `'NC '` 改为**区分大小写的词边界正则** `\bNC\b`。**影响面实测：全库 0 条**记录仅靠该子串命中 ⇒ 纯消误报、不动基线。
- **r2 漂移当轮归零**：新入库 `inclusionai:realtime-venus` 的 `MMAU-Pro` 与库内 `dots-studio:dots3-note-preview` 的 `MMAU-PRO` 构成「基准名仅大小写异写」簇，使 `r2` 0→1；按**官方名**（arXiv:2508.13992「MMAU-Pro: A Challenging and Comprehensive Benchmark…」+ 项目页 `sonalkum.github.io/mmau-pro`）与库内 **188+ 条 `-Pro` 惯例**（MMLU-Pro 135 / MMMU-Pro 46 / ScreenSpot-Pro / SWE-Pro / KMMLU-Pro…）归一到 `MMAU-Pro`，复检 `r2=0`。

### Note

- **G3 两条剔除（非范围）→ 已登记入 `docs/non_model_records.jsonl`（第 9 / 10 行）**：
  - `unbiased:pareto` —— 命中 §23(b)「模型组合 / ensemble / 路由聚合 / mixture-of-models」。**一手证据**（本轮直取官方，替代原先的第三方转述页）：官方服务条款定义条款逐字「"Pareto" means Company's proprietary **blended AI model** … which **combines outputs from multiple underlying large language models** … and **synthesizes such outputs into a single response**」（`unbiased.ai/terms/`，T0 直读）+ 官网「Under the hood it **runs several models on your request** and keeps the best answer」「**Not a router**」。
  - `prism-ml:ternary-bonsai-2-27b` —— 按 `prompt.md` L41「排除量化变体」剔除。**一手证据更正**（原引「官方博客逐字 Based on Qwen3.8 27B」系二手转述）：HF 官方元数据标签**同时**含 `base_model:Qwen/Qwen3.8-27B` 与 **`base_model:quantized:Qwen/Qwen3.8-27B`**（`quantized:` 由权重上传者自声明）+ README 逐字「Full 27B-class reasoning in **ternary transformer weights**」「**98.2% of FP16 intelligence retained**」「a true **1.72 bits per weight**」+ 该组织下**无 unpacked 原始权重仓**（对照同组织 Bonsai-8B/4B-unpacked 皆存在）。
  - ⚠ **边界留痕**：与库内 `meta:llama-4-maverick-17b-128e-instruct-fp8`（Meta **自家**官方 FP8 版、独立立行）的口径差异（第三方 PTQ 压缩包 vs 发布方正式发布轨）已写进该条 `meta.notes`，供将来统一口径时复核。
- **C1 反推出的 70 条候选已复核完成（四分类）**：**A 已在库 24 / B 非范围 25 / C 同族变体未采 9 / D 真候选 12**（快照 2026-09-25）。原「未命中 216 → 命名差异 146 / 真漏采 70」的粗分类已细化：A 类的差异集中在**档位 / 日期 / 服务后缀**（`GPT-5.2 Chat`=`gpt-5.2:base`、`Opus 4.5`=`claude-opus-4.5-20251101-16k:base`〔原写 32k 为笔误〕）；B 类 = 社区微调 19 + 边界 2 + LMArena **匿名实验快照** 6（`amazon-nova-experimental-chat-*`）；D 类 12 条 = `GPT-5.3 Chat`、`GPT-5-Pro`、`ERNIE 5.0 Preview`、`GLM-5V-Turbo`、`Nova 2 Lite`、`step-1o-turbo-202506`、**Reka AI ×4（库内尚无该厂商节点）**、`C4AI Aya Vision 32B` / `8B`。⚠ 复核中修正首版脚本两处判据缺陷（核心 token 过短致**跨厂商误匹配**、排除表把 Reka/AI21/TII/Databricks 等**厂商主线**误判社区微调），明细 `temp/d52/gap_candidates_final.json`。
- **B2 副产品（未批量改，超本轮范围）**：发现库内 **32 条** `pricing.confidence=T0` 却挂评测平台/非官方源的系统性归因缺陷（含 1.1/1.2 两条），已在 notes 留痕，建议下轮专项。
- **零改动项**：`qwen3.8-27b:free`（D51 第 7 条 G3 候选）D51 已按服务档 notes 留痕处理，本轮不重复。

## [D51] - 2026-09-30

用户触发（原话「看一下这个任务是不是该更新了」）：**16 天空窗后的全量 S0 + G1/G2 增量采集**。记录数 **960 → 977（+17）**，门禁 **ERROR 0 / WARN 0**；qa_outliers 硬错全 0、r1=0、r2=0，**17 条新行未触发任何体检项**。详见 `docs/D51_REPORT.md`。

用户本轮拍板两条口径：① 采集范围 = G1（国际旗舰新代际）+ G2（国产/亚洲新档）；② 变体按**「独立测量身份」分判**——Arena 有独立 elo 的 effort 档立行（沿用 `gpt-5.6-sol-max` / `claude-opus-5-max` / `grok-4.6-high` 先例），OR 自述 `same underlying model`/`same checkpoint` 的服务档只进 notes（沿用 D50 `gpt-6-astra-pro` 判例）。

### Added

- **OpenAI GPT-6 新代际 5 行**：`gpt-6-sol` / `gpt-6-sol-max` / `gpt-6-luna` / `gpt-6-luna-max` / `gpt-6.1-sol`（官方域 403，release_date 定 **T2** 09-22 / 09-29，媒体转述 + OR 同日上架互证，全部 `待验证`）。
- **Anthropic 3 行**：`claude-opus-5.5`（接替 Opus 5）/ `claude-opus-5.5-high`（Arena text rank1 elo 1509）/ `claude-sonnet-5.5`（接替 Sonnet 5）——官方 news 页与 `claude.com/pricing` 直读，**T0**。
- **xAI 2 行**：`grok-4.7` / `grok-4.7-xhigh`（接替 4.6；官方域全 000，日期 **T3** 09-21 多源媒体一致）。
- **Xiaomi 开源权重 2 行**：`mimo-v2.6-pro`（1.02T/42B MoE）/ `mimo-v2.6-flash`（309B/15B，技术报告写 310B 已记分歧）；HF 卡片 + 技术报告 PDF + 厂商自有刊例 API，**T0**，license 两仓分别核实为 MIT。
- **2 行新家族**：`upstage:solar-mini4`（Upstage Console 模型史 `solar-mini4-260922`，**T0**；官方从未写 MoE，`architecture_type=MoE` 系 OR 自述 T2 并分级标注）/ `alibaba:qwen-3.8-omni-flash`（阿里 zh/en 台账 09-17，**T0**，首个原生音视频 agentic Qwen，模态字段全部有官方出处）。
- **3 行已有家族补档**：`anthropic:claude-fable-5-high` / `meta:muse-spark-1.3-max` / `deepseek:deepseek-v4.1-flash-max`；立行判据取自 Arena 09-25 快照的 `modelCode=null` + `thinkingMode` 有值（同榜 31 个 code 名下挂 ≥2 条不同 thinkingMode 的独立 elo ⇒ 榜单按档拆条）。
- **Arena elo 导入 33 条**（`d39_import_arena_elo.py --apply`，幂等）涉及 12 条记录，含 `solar-pro4`、`granite-4.2-*` 等旧行首次补上 elo。

### Changed

- **服务档 notes 留痕 7 项不立行**：主库既有 3 行新增【D51 服务档留痕】notes（`zhipu:glm-5.3`←GLM-5.3-Prime、`zhipu:glm-5.3-flash`←FlashX、`alibaba:qwen-3.8-max`←Max Prime）；新行 notes 另记 `gpt-6-sol-pro` / `gpt-6-luna-pro` / `gpt-6.1-sol-pro` / `mimo-v2.6-pro-ultraspeed` / `qwen3.8-27b:free`。Max Prime 判据为硬证据：阿里云《Prime 模式》文档正文两处「模型支持的能力、使用限制与原版模型相同」，台账 538 个 model ID 无此条目，计费表把 Prime 与「Batch 半价/缓存折扣」并注 ⇒ 计费模式非型号身份。
- **`跟踪源清单.md` 三处更新**：DeepSeek 行的替代入口（sitemap）、Alibaba 台账改为 zh/en 页并标注 **TC 繁体页语言滞后**、§B2 追加 09-30 官方域复测结果（xAI/Meta 仍 000、OpenAI 新增 403 样本）+ OR 464 模型 + AA 收录滞后约 3 周。

### Fixed

- **本轮自引入的基准名漂移**：b343 将 `xai:grok-4.7:base` 的基准名写成 `GDPVal`，与库内 37 条（D40 AA 导入批）主流写法 `GDPval` 不一致，致 qa_outliers `r2` 由 0 升至 1；已按库内主流写法归一（带逐行断言的脚本 `temp/d51_fix_gdpval_case.py`），复检 `r2=0`。

### Note

- **S0 方法学缺口（下轮补）**：本轮差集式发现只覆盖「相对 09-14 基线新增」的条目，`glm-5.3-max` 在 Arena 09-25 榜上有独立 elo（text r24 / coding r29 / math r16）但 09-11 已上榜 ⇒ 差集捞不到，按本轮口径属**应立行的漏项**；同类「基线期已上榜未采」需改用 D39 式全量榜单反推。
- **3 项待用户裁决**（均已 notes 留痕、未擅自处理）：xAI 更名 SpaceXAI 的 vendor 归一、`muse-spark-1.3` 家族行 $0.10/$0.20 疑为 contributor 刊例误读（与 AA/OR 观测 $1.25/$4.25 差 12.5×）、`glm-5.3-max` 漏项是否补派。
- **零改动项**：G3 新厂商 7 条（Perceptron Mk1.5 / Fireworks Ember-1 / PrismML Ternary-Bonsai-2-27B / BAAI AREX-2 / Realtime-Venus / Unbiased Pareto / Qwen3.8-27B free）与 G4 组件并入 2 条（Nex-N2.5 DSpark）本轮按用户点单**未采**，明细留在 `temp/d51_candidates.jsonl`；舍项含 13 条 `NCP_ArchPreview` 训练 checkpoint、`jev-router`（路由聚合）、`space-bunny-alpha`（匿名实验代号）、`aion-3.5` 两型（自述「built on the GLM family」⇒ §3 非模型判定）。

## [D50] - 2026-09-14

用户指令（原文「先把你说的小的做了，然后扫一轮」）：**三件小事清账 + 全量 S0 扫描**。记录数 **959 → 960**，门禁 **ERROR 0 / WARN 0**；qa_outliers r1=0 / r2=0 / 硬错全 0。

### Fixed

- **minicpm-4 license 修正**：官方仓（魔搭 OpenBMB/MiniCPM4-8B）License 字段 = **apache-2.0**，D47 r1 合并保留的主档值「MIT License (ModelBest)」系采集误读，已改（ctx 维持 32768 原生口径，config 带 LongRoPE 但扩展上限无官方数字，donor 131072 不采）。
- **c5 定位口径批注 13 条**：「轻量」按厂商口径指激活参数/家族档位（longcat-flash 560B、v4.1-flash 552B、glm-5.3-flash 320B 等 MoE），非数据矛盾；4 条 family-flagship 官方自述维持不动。
- **gpt-6-astra-pro 防重留痕**：OR 官方描述确证为 GPT-6 Astra 的 pro 推理档服务实例，非独立模型。

### Added

- **`alibaba:qwen-flash-character:base`**（S0 唯一真线索）：角色扮演特化（Qwen 角色扮演系列，qwen-flash 特化版推断留痕）；release_date **2026-01**（修正 S0 单区域视角：01-13 新加坡/北京首发，08-30 仅美区扩展）；动态版 ctx 32,768；美区 $0.034/$0.203；官方无基准发布 → 数组留空。
- **S0 全量扫描无其他新增**：A 层四源（AA/Arena/MS/OR）重抓零新增；B 层阿里云台账/智谱发布记录/Moonshot 文档全部在库；DeepSeek news 页已变为文档页（入口失效记入下轮待办）。

### Note

- **无待办积压**：下次数据来源 = 厂商新发布（S0 用户触发制）。可选未排期：qa_outliers 扩容至 D34 原 31 项口径、DeepSeek news 入口修复。

## [D49] - 2026-09-14

用户三连拍板（OC 并集 / 基准名归一 / 缓采放弃）：**OC 多来源并集 + 基准名归一续 + 缓采清单拍板关闭**。记录 **959 条不变**，门禁 **ERROR 0 / WARN 0**。

### Changed

- **`d48_import_opencompass.py --union`**：OC 与 AA 等来源以 `(benchmark,config,date)` 键共存。落 **109 条基准 / 20 条记录**（glm-5.3、qwen-3.8-max、minimax-m2/m2.5/m3、deepseek-v3.2、r1:0528、step-3.5-flash 等）。新增护栏：反向 flavor（库内 `-high` 变体不配 OC 无标注条目）、基准名对齐库内多数派写法（防 r2 回归）、幂等重跑。
- **r2 归一续 13 处**（SWE-Bench Verified 等，本晚新采集带入的异写）。
- **缓采清单拍板**：具名缓采 8 条中 7 条放弃（schematron ×2 / apodex / g9v3 / quasar / k-exaone-0803 变体 / muse-glimmer 歧义），仅 `gpt-6-astra-pro` 保留待核；**backlog 948 条正式关闭**。安全性依据：`d48_scan_leads.py` 管道可重复，被放弃模型若冒头会自动重捞。

### Note

- **backlog 948 条正式关闭**（原 D44 开放项）——放弃非删除：`temp/d44_msscope_backlog.jsonl` 与 leads 文件仍在，下次扫描自动增量。

## [D48] - 2026-09-14

用户授权夜间自主批（原文「继续更新和抓取…直到没数据或早上八点」，后修订「并发减到3，8:30 收尾，绝对 DDL 9 点」）：**双源漏采 11 模型入库 + 双重复折并 + 三项质检基建**。记录数 **948 → 958**，门禁 **ERROR 0 / WARN 0** 全程保持。subagent 并发 3，五波 15 任务。

### Added

- **11 模型入库（批次 b335/b336/b337-multi，AA/OR 双源漏采扫描 528 条线索 → S1 拍板）**：`sakana:fugu-ultra-v2`/`fugu-max`（**库内首条 Sakana AI**，官方博客 09-11，编排模型按模型收录先例）、`meta:muse-spark-1.3`（09-02，官方刊例）、`alibaba:qwen-3.8-max-0902`（台账页 T0 09-02，2.4T/A95B）、`mbzuai:k2-horizon-375b-a23b`（IFM 新闻稿 09-03）、`inception-labs:mercury-2.5`（扩散 LLM，09-08 带促销价）、`upstage:solar-pro4`（512K，官方与 AA 口径矛盾按官方）、`ibm:granite-4.2-30b`/`-3b`（HF 卡明示 08-25）、`sapiens-ai:agnes-2.5-pro-beta`（**新厂商 Sapiens AI**，新加坡，官方文档 T0，排除智谱代号传闻）、`dots-studio:dots-3-note-preview`（**身份更正：小红书旗下**，280B/A16B 多模态）。11 条中 7 条带官方刊例。
- **`scripts/d48_scan_leads.py`（固化）**：AA+OR 双源 ↔ 主库 canon diff → `temp/d48_leads.jsonl`（528 条线索）。
- **OpenCompass C 层验证可用**（`跟踪源清单.md` 已更新）：cdn 静态 JSON 免鉴权 + 16 期月度快照，覆盖国内旗舰 independent 缺口；探路报告 `temp/d48_opencompass_probe.md`，导入留下轮。

### Changed

- **r2 基准名归一（`scripts/d48_normalize_bench_names.py`）**：多数派写法改写 41 处、撞键合并 0（残留 7 簇为新采集带入）。
- **两次同物折并（D35 口径）**：`lfm-2.5-2.6b`（OR 拼写）折入库内 D42 拼写 `lfm2.5-2.6b`（官方日期 08-04 + 自报 13 条）；`dots-3-note-preview`（连字符）折入库内官方拼写 `dots3-note-preview`（自报 8+43=51）。**重复 id 均未保留**。
- **Arena 快照 09-02 → 09-11**：`d39_import_arena_elo` 幂等导入 24 条新 elo（8 条记录首获 arena 段）。
- **vision-exp 防重留痕**：AA `deepseek-v4-flash-vision`（无 -Exp）核验为库内 exp 条目收录别名，notes 留痕。

- **OpenCompass C 层验证可用并首批落库**（`跟踪源清单.md` 已更新）：`scripts/d48_import_opencompass.py`（学术榜 T1 + v2 综合榜 T2，只补空）落 hunyuan-a13b 6 基准；`scripts/d48_import_oc_deep.py`（16 期历史快照 + mm 榜，动态列）再落 5 条（qwen2-7b / minimax-text-01 / glm-4-32b:0414 / yi-1.5-9b / glm-4-plus）；LongCat 三日期变体共用一条评测按歧义红线整组跳过。国内旗舰 independent 已被 AA 覆盖故本轮收益 6 条——管道固化，后续新模型自动可补。
- **魔搭过夜重扫**：candidates 22→8；`sha-ai-lab:intern-s2-397b:base` 入库（09-13 Intern-S2 正式版旗舰，官方文档 T0：397B MoE 512 专家 Hybrid、256K ctx、Apache-2.0，与 Preview-397B 前后关系已厘清）。**959 条终态**。

### Note

- gated 14 条核实为 D47 误报（ctx 8 月已填），本轮 T1 官方源独立复核 14/14 与库内一致——顺带完成一轮交叉验证。
- qa_outliers 终态：硬错全 0、r1 归零、o1=4（历史空日期）、c5=18（口径疑点）。详见 `docs/D48_REPORT.md`。

## [D47] - 2026-09-13

用户拍板（原文「1234都可，按顺序来」）：**r1 同名处置 + N2.5 日期 + AA 观测价准入 + 双源只补空值**。记录数 **950 → 948**，门禁 **ERROR 0 / WARN 0**（AA 导入当轮引起的 24 条 WARN 已修正归零）。

### Changed

- **r1 三组处置（`scripts/d47_merge_r1.py`）**：A 合并 `alibaba:qwen2.5-coder:base` → `-32b`（真同物，ind 并集 2+3、补 ap/version，epoch 日期冲突留痕）；B 合并 `openbmb-...:minicpm-4-8b` → `modelbest:minicpm-4`（正规 vendor 侧主档；license MIT vs Apache、ctx 32K vs 128K 硬冲突保留主档留痕待核）；C 改名 `glm-5.2-none` full_name →「GLM-5.2（Non-Think）」（思考/非思考两档，D34 先例不合并）。**950 → 948**，qa_outliers r1 归零。
- **N2.5 mini/Pro release_date null → 2026-09 月级**（HF createdAt 锚定 + Max 国资委文佐证，notes 声明待官方精化）。
- **AA 观测价 38 条（`scripts/d47_import_aa_price.py`）**：只补 pricing.input 空，T2 标注。四道护栏 56→38：0/0 占位价 / AA 同 canon 价格歧义 21 键 / flavor 错配 / vendor 等价组（拦 perplexity:r1 ← deepseek-r1）。导入引发的 24 条 WARN（旧「无官方价」标签矛盾 18 + 缺 effective_date 6）当轮修正：source_type 统一「独立评测平台」、effective_date=观测日。
- **OpenRouter knowledge_cutoff 48 条（`scripts/d47_import_openrouter_kc.py`）**：T2 供应商申报值只补空。护栏：vendor 等价组拦 'large' 残片错配（hunyuan-large/yi-large ← mistral-large）+ 日期变体数字串校验（拦 mistral-large:2402 被现役条目污染）。别名表补 `z-ai`=智谱、`x-ai`=xAI。
- **HF 版 fillplan（`scripts/d47_fetch_hf.py`）ctx 8 / arch 9**：19 白名单组织，granite 131072、Solar-Open2 1M、EXAONE-Deep 32K、gpt-oss→MoE、opt-66b→Dense 等；**gated 12 条（meta-llama/gemma 系 401）留人工**。

### Note

- 前后对比：kc 空 777→727、pricing.input 空 637→597、open_weights 空 ctx 59→51、ctx 总空 204→188、r1 同名组 3→0。
- 遗留：gated 12 条待人工；apertus ×2 价格因 creator 不可识别未导；minicpm-4 的 license/ctx 冲突值待核；r2 基准名 14 簇待批处理轮。详见 `docs/D47_REPORT.md`。

## [D46] - 2026-09-13

用户拍板（原文「直接做下一轮，并发加到 3」）：**D44 缓采复筛二批入库 + D34 离群体检器重建**。记录数 **944 → 950**，门禁 **ERROR 0 / WARN 0**。subagent 并发 3（用户放宽），7 个任务分三波。

### Added

- **`scripts/qa_outliers.py`（D34 失传体检器重建版）**：原脚本三处核实不可恢复（回收站系 rm 直删/工作区/git 历史），按 D34 CHANGELOG 留痕口径 + A 类报告方向重建——13 项注册检查 + r1/r2/v3 跨记录检查，`硬错`/`疑点`分级（D34 教训入注：倒挂精度差、知识截止语义均不硬报）。首轮基线：**硬错全 0**，r1=3 组同名簇、r2=13 簇基准名异写、v1=53 缩写对，报告落 `temp/d46_outliers_report.txt`。
- **6 条新模型入库（批次 `b334w1-modelscope`）**：`inclusionai:llada-ui:base`（16.7B MoE **扩散** LLM UI-agent，GitHub release 09-09）、`inclusionai:ui-venus-2-9b:base`（Qwen3.5-9B 微调 GUI agent，arXiv 08-27，license 官方明示待定→null）、`inclusionai:armor-ocr:base`（Qwen3-VL-8B 微调 OCR **权重模型**非管线，三源同日 08-20）、`alibaba:qwen-drive-1.0-4b:base`（驾驶规划 VLM，Qwen3.5-4B 基座+流匹配 expert，发卡 ctx 32K）、`modelbest:mathform-8b:base`（NL→Lean 4 形式化，Qwen3-8B 微调）、`baai:recon2reason-reasoning-4b:base`（**新厂商 BAAI**，空间推理 VLM，Qwen3-VL-4B 微调）。全部过「模型/工具判定」（细则第 10 条 + D37 Parse 教训重点核对 OCR/UI 方向）。

### Changed

- **Ling-3.0-flash-dspark 身份核验后并入不单列**：官方 README 自证为 Ling-3.0-flash 的投机解码 speculator（1.36B/5 层 draft、依附主模型隐状态、无独立能力跑分），按 D35 一行一个测量身份不建条；关键信息 + 「acceptance length 5.29 属吞吐指标」防混淆注记并入 `inclusionai:ling-3.0-flash:base` notes（备份 `backups/model_data_v2.pre-d46-dspark-*.jsonl`）。
- **D44 缓采 13 条复筛**：6 采（上）/ 7 永久排除（MiniCPM5-2B-{SFT,Base,Midtrain}、JustRL-II、Ling-3.0-flash-base-{midtrain,30T} 训练中间产物）。candidate_diff 复扫 **NEW 6 → 2** 且剩余均为排除项——D44 漏采线索 22 条全部处置完毕。

### Note

- 新 6 条零引入硬错（qa_outliers 复扫与基线持平）；r2 基准名大小写簇 13→14（新跑分表带入，入清理清单）。
- license 待回填 +2：llada-ui（官方未披露）、ui-venus-2-9b（官方明示 pending final confirmation）。

## [D45] - 2026-09-13

用户拍板（原文「能继续就继续采集」）：**魔搭补全落库 + D44 漏采线索首批 9 模型采集入库**。记录数 **935 → 944**，门禁 **ERROR 0 / WARN 0**。约束：subagent 并发 ≤2（用户指定），9 个采集 agent 分五波。

### Added

- **9 条新模型入库（批次 `b333w1-modelscope`）**：`deepseek:deepseek-v4.1-flash:base`（552B MoE CED，官方新闻稿 09-10）、`deepseek:deepseek-v4-flash-vision-exp:base`（08-21 发布、09-10 官宣退役→「已过期」）、`inclusionai:ling-3.0-flash:base`（124B/A5.1B KDA+Gated MLA Hybrid）、`inclusionai:ling-3.0-flash-vl:base`（124B/A5.5B 原生视频输入）、`inclusionai:ling-3.0-tiny:base`（7.9B/A1.3B）、`modelbest:minicpm-5-2b:base`（2.52B Dense，GitHub News 09-07）、`nex-agi:nex-n2.5-max:base`（1.6T/A49B，基于 DeepSeek-V4-Pro-Base 后训练，国资委会 09-09 首发文）、`alibaba:qwen-3.8-flash-next:base`（180B=125B LM+51B N-gram+4B MTP /A6B，Gated DeltaNet+QSA Hybrid，原生 262K/YaRN 1M）、`meituan:longcat-flash-lite-sparse:base`（69B/A3B，LSA 稀疏注意力，1M）。
- release_date 全部回官方一手或诚实降级：4 条日级（官方 news 页×2、国资委会文、GitHub News）+ 1 条日级媒体当日转述（标待验证）+ 4 条月级（仅仓库/论文锚点）。2 条 Elo 型绝对分（Codeforces 3471、GDPval-AA 1713）按门禁不入 benchmarks、留 notes。

### Changed

- **魔搭补全落库 55 条（`scripts/d45_import_modelscope.py`，只为空值补）**：`context_window_tokens` 补 8、`architecture_type` 补 48（config.json 结构判据，Hybrid 不导）；抽验 6 条：5 条与 HF config 全等、1 条 gated 按公开规格吻合；MS 仓库 URL 入 source_urls、notes 留痕。
- **口径发现**：config.json `max_position_embeddings` 是**原生标称**，主库口径是**最大可支持**——56 条旁证比对 36 同 / 28 差，差值全为口径差非错误，验证「只为空值补、不覆盖」正确；D44 报告「ctx 可补 64」实为证据可得数，真空值仅 8（详见 `docs/D45_REPORT.md` §一）。
- **D44 候选复扫**：`candidate_diff.py` NEW 11 → 6（入库 9 条全转 EXISTS/CHECK_VARIANT）。

### Note

- N2.5 家族 mini/Pro 的 release_date 仍 null（HF createdAt 09-07/08 属仓库创建日口径，§4 铁律不采，待官方公告）。
- 13 条缓采 + backlog 948 条长尾留存 `temp/d44_msscope_candidates.jsonl` / `d44_msscope_backlog.jsonl`；全库离群体检脚本（D34 31 项口径）待重建，本轮以 9 条新记录针对性体检替代（0 真问题）。
- **subagent 并发 ≤2** 为用户额度约束，后续采集轮沿用。

## [D44] - 2026-09-13

用户触发（原文「魔搭社区有很多模型的参数和信息，你看看我们能不能用上」）：**ModelScope（魔搭）以免鉴权结构化 JSON API 接入跟踪源清单 A 层**。S0 探测轮，**主库零改动**（935 条不变，门禁 ERROR 0 / WARN 0），产物全落 `temp/`。

### Added

- **A 层新源（`跟踪源清单.md` §A-1）**：`PUT /api/v1/dolphin/models`（SortBy 枚举 Default/DownloadsCount/StarsCount/GmtModified，Default 实测最新优先）+ 详情接口 + config.json 仓库文件接口，免鉴权 200。**国内厂商版图首次有结构化发现源**（inclusionAI/OpenBMB/openmoss/01ai/nex-agi 等 OpenRouter 缺失厂商均在魔搭有官方组织）。实测三坑：无组织过滤参数（只能 Name 前缀搜索 + Path 客户端过滤）、组织名大小写敏感（openmoss）、列表 item 的 model_size 常空需补拉详情。
- **`scripts/d44_fetch_modelscope.py`**：22 官方组织白名单 → 2,979 仓库快照 → canon 精确匹配 → 漏采线索 22 条（candidate_diff 判定 NEW 11 / CHECK_VARIANT 10 / EXISTS 1，真缺口含 DeepSeek-V4.1-Flash、Ling-3.0 flash/tiny/VL 本体系、Qwen3.8-Flash-Next、MiniCPM5-2B 系、Nex-N2.5-Max、LongCat-Flash-Lite-Sparse）+ open_weights 空字段补全候选 66 条（ctx 可补 64 / arch_type 可判 55，覆盖全库 67 条 open_weights 空 ctx 的 95%）+ backlog 948 条。dry-run 不写库，`--skip-fetch` 可复用快照。

### Changed

- **`modelscope_model_update/SKILL.md`（兄弟工作区）**：阶段 3 增加 JSON API 快速路径（含 Path 过滤/大小写警告），DOM 选择器（`acss-17aobl4`，自标改版风险）降为兜底；风险条目 1 同步。

### Note

- 口径红线沿用并固化进脚本：CreatedTime=仓库创建日非发布日（§4）、镜像/社区组织不收、量化变体并入不单列（§3）、model_size 是字节数非参数量、匹配仅 canon 精确（D40）。详见 `docs/D44_REPORT.md`。

## [D43] - 2026-09-11

用户拍板四项全选推荐项：**D42 四类结构遗留落改 + zhipu 别名归并 + 台账 models 数组一次归位**。门禁 **ERROR 0 / WARN 0**，记录数 **937 → 935**。

### Changed

- **结构改名 6 条**：`allen-institute-for-ai:s1-1:base` → `s1.1-1.5b:base`、`s1-32b:base` → `s1.1-32b:base`（版本+参数式，与全库惯例一致）；`olmo-3-32b-instruct:base` → `olmo-3.1-32b-instruct:base`（官方发布名 Olmo 3.1，version 字段明写）；`saltlux:luxia-21-4b-alignment:base` → `luxia-2.1-4b-alignment:base`（full_name 明写 2.1）；`modelbest:minicpm-1-2b:base` → `minicpm-1b:base`、`minicpm-2-4b:base` → `minicpm-2b:base`（对齐官方名，精确参数量 1.2B/2.7B 本在 `architecture.total_params_b`）。
- **vendor 别名归并**：`z-ai-zhipu-ai-tsinghua-university`（3 条）→ `zhipu`；其中 `glm-4.5`/`glm-4.6` 与 zhipu 侧重复档案**合并**——以 zhipu 侧为主档（benchmark 带 config/date），长前缀侧独有 benchmark 并入（glm-4.6 的 CC-Bench 胜率、Token 效率；glm-4.5 两侧 14 条同名同分零冲突）、null 字段补值、source_urls 并集、标量冲突保留主档并留痕。**937 → 935**。
- **台账 models 数组一次归位 186 处（86 个批次）**：发现漂移是系统性的（多平台 agent 按批次原始 vendor 串登记 vs 主库 D41 归并口径）。解析链三步、每步要求唯一命中（0 歧义）：family+variant 唯一（131，vendor 漂移）、D42/D43 family 映射后唯一（53，连缀漂移）、同 vendor family 唯一（2，variant 漂移如 `claude-3-haiku:20240307`→`:base`）。`status`/`submitted_files`/批次 `vendor` 字段**逐字段核验零改动**。

### Fixed

- 收尾核验全过：model_id 唯一、9 个旧 id 零残留、`z-ai-zhipu` 前缀零残留、glm-4.6 合并内容抽查、台账 66 条真未入库条目保留原登记（远古批未合并/被拒候选/库内缺口）。

### Note（台账暴露的库内真实缺口，下一轮候选）

`google:gemma-4-31b:base`（基座缺，只有 -it）、`lg:exaone-3.5-r-2.4b`（R 系 2.4B 缺）、`google:gemini-3.6-flash-cyber`（3.5 有 3.6 无）、`meituan:longcat-flash`（仅日期 variant，二选一歧义）、`t-bank:t-pro`（库内只有 t-pro-2.0）等，详见 `docs/D43_REPORT.md` §四。

## [D42] - 2026-09-10

用户触发（原文「点号问题有什么解决方案吗，你设计一下然后一起改了」）：**`model_id` 点号口径统一 —— 小数一律写 `.`**。主库 **937 条不变**（零增删），门禁 **ERROR 0 / WARN 0**。

### Added

- **点号规范（`docs/prompt.md` §6.4 新增强制条款）**：`family` / `variant` 段中，凡**官方名称里的小数点一律写作 `.`**；`-` 只作 token 分隔符，不得代替小数点。
  - 版本号含小数 → 点：`claude-opus-4.5`、`deepseek-v3.1`、`qwen-3.5-max-preview`、`gemini-2.5-pro`
  - 参数量含小数 → 点：`qwen-3-1.7b`、`exaone-3.5-2.4b`、`qwen2.5-1.5b`、`granite-3.0-2b`
  - 非小数点的连字符**一律保留**：快照日期（`2025-09-23`）、整数参数量（`qwen-2-57b-a14b` 的 `A14B`、`minimax-m1-40k`、`deepseek-coder-v2-236b`）、模型名内嵌数字（`baichuan2-13b`、`telechat2-115b`、`llama-2-70b`、`agentar-fin-r1-32b`）
- **判据为「证据驱动」而非人工逐条判断**：对 `family` 中每处「数字-数字」连字符，取左右最大连续数字串 `a`、`b`，**仅当字面串 `a.b` 出现在 `basic_info.full_name` 或 `basic_info.version` 原文中**才判为小数点。天然排除日期、整数参数量、模型名内嵌数字。
- **反例保护**：`qwen-3-8b`（Qwen3-8B，第 3 代 80 亿）`full_name` 不含 `3.8`，不会被误改为 `qwen-3.8b`；`gemma-2-2b`（Gemma 2 2B）同理。
- 脚本 `scripts/d42_dots.py`（归一，含证据池 / 亲缘继承 / 下划线小数点 / 隐式排除 / 碰撞预检）、`scripts/d42_ledger_sync.py`（台账同步）、`scripts/d42_postcheck.py`（收尾自检 5 项）。

### Changed

- **`model_id` 改名 314 family / 317 条记录**（占全库 33.8%），family 含点号 **6 → 318**，重命名碰撞 **0**。证据来源：`full_name` 94 ／ `version` 10 ／ 两者兼有 206 ／ 亲缘继承 3 ／ 人工补录 1。
  - 核心歧义消除：`alibaba:qwen-3-1-7b:base` → `alibaba:qwen-3-1.7b:base`（Qwen3-1.7B 不再可能读成 Qwen3.1-7B）；`alibaba:qwen-3-5-max-preview` → `qwen-3.5-max-preview`（Qwen3.5 世代显式化）
  - 双小数还原：`lg:exaone-3-5-2-4b:base` → `lg:exaone-3.5-2.4b:base`
  - 与无小数版本区分：`anthropic:claude-opus-4-5:20251101` → `claude-opus-4.5:20251101`，同族 `claude-opus-4-20250514-16k`（Opus 4）保持无点号
  - 连缀小数：`openthaigpt-v1-0-0` → `openthaigpt-v1.0.0`（需前瞻匹配才能全部还原）
  - 下划线小数点：`apple:openelm-1-1b:base` → `openelm-1.1b`、`alibaba:qwen-1-8b:base` → `qwen-1.8b`
- 每条改名记录 `meta.notes` 追加 `【D42 点号归一】原 model_id: X → Y`。
- `docs/batch_claim_ledger.jsonl`：**`models` 数组同步 156 处**（覆盖 b304–b332 共 20+ 批次，含其他平台登记的批次）；**`submitted_files` 保持历史文件名不改写**。
- **`docs/prompt.md` §6.4「执行约束（P1 修复）」中「严禁把 v1 连字符 id 纠正为点号风格」的禁令已废止**（与新增点号条款直接冲突），并注明废止理由；保留其原本意图——采集 agent 仍不得自行改写 model_id、不得借改名绕过「同模型须合并而非新建」；**存量归一改由主 agent 在专项轮次执行**。决策表第 6 项同步补入口径。
- **活文档残留旧 id 扫描与裁定**（沿用 D41 约定「历史归档与案例引用不改写」）：`docs/multi_platform_subagent_guide.md` 文件命名示例**同步改写**为 `google:gemini-3.5-flash-minimal:base` 并加 D42 注记（唯一被 agent 照抄的操作型模板）；其余 `docs/WORKBUDDY_AGENT_GUIDE.md` 7 处、`docs/prompt.md` L779、`docs/增量更新工作流.md` L103/L164、`scripts/d21_*`/`d41_*`、`intermediate/*` 均为历史案例/归档/中间态，**保持原样**。裁定明细见 `docs/D42_REPORT.md` §6.4。

### Fixed

- 修正 317 条记录中 `family` 段「小数点被写成连字符」导致的**数字连串不可机械切分**问题（详见 `docs/D42_REPORT.md` §二）。
- 收尾自检 5 项 ALL PASS：`model_id` 唯一性 / 仅点号位变化（逐条验证 `新family.replace('.','-') == 旧family`，且 vendor 与 variant 段未动）/ 数组无缩水 / 记录数与字段数 / 可证伪的连字符残留 0 处。

### Excluded（另行上报，非点号问题）

- `allen-institute-for-ai:s1-1:base` —— s1 家族三兄弟（`s1` / `s1-1` / `s1-32b`）的 `-1` 语义不自洽：full_name 分别为 `s1-32B`(v1.0) / `s1.1-1.5B` / `s1.1-32B`，转成 `s1.1` 会与 `s1-32b` 的读法冲突。属**结构问题**（family 是否编码参数量未定），本轮显式排除。
- `saltlux:luxia-21-4b-alignment:base`（`21` 应为 `2-1`）、`allen-institute-for-ai:olmo-3-32b-instruct:base`（官方发布名 Olmo **3.1** Instruct，HF 仓库 `allenai/Olmo-3.1-32B-Instruct`）、`modelbest:minicpm-1-2b` / `minicpm-2-4b`（family 与 full_name 的参数量互相矛盾）——均为**缺分隔符 / 缺版本位**，非点号转写问题。

### Note

- 归一后 family 数 919 → 917：`z-ai-zhipu-ai-tsinghua-university` 与 `zhipu` 两个 vendor 前缀下同时出现 `glm-4.5` / `glm-4.6`（family 名归一后重合，主键因 vendor 不同而不撞）。属 vendor 别名问题（D41 未合并的多主体联合串同类），非本轮范围。
- 本轮只动 `family` 段：全库 `variant` 段仅 1 条含「数字-数字」（`cohere:command-r-plus:2024-08`，是月份段而非小数点），无需处理。

## [D41] - 2026-09-10

用户触发，D40 报告 §七 五项遗留一次裁定并执行（原文「1. 移除 2. 保留 3. 统一首字母大写 4. 统一qwen-3 5. 留档后续再做」）：**① 移除 arena 段位错置条目 ② `dola-seed` 保留 ③ vendor 命名统一为首字母大写 ④ Qwen 3 世代命名统一为 `qwen-3-*` ⑤ license 缺口留档**。主库 **937 条不变**（本轮零增删记录，全部是字段级整改），门禁 **ERROR 0 / WARN 0**。

### Removed

- **arena 段位错置条目 4 条**（`sub_benchmark` 取值不属 LMArena 标准段位 text/coding/math/vision/webdev，用户裁定「移除」）：

  | model_id | 被删 sub_benchmark | score | 原判断 |
  |---|---|---|---|
  | `baidu:ernie-5-1:base` | `search` | 1223 | 官方博客转述 Arena Search 榜，非库内标准段位 |
  | `google:gemini-3-1-pro-preview-high:base` | `LiveCodeBench Pro` | 2887 | 第三方竞赛级编程榜，非 arena 榜 |
  | `meta:muse-spark:base` | `gdpval` | 1444 | GDPval 办公任务评估，非 arena 榜 |
  | `zhipu:glm-5-2-none:base` | `agent` | 1524 | 媒体博客转述，未经 LMArena 直证；该条为该记录唯一 arena 条目，删后 `arena_elo` 为空 |

  每条 `meta.notes` 均写有 `【D41 arena 段位错置移除】` 留痕（含「如为独立榜单应迁 independent 段」的备注，本轮按裁定直接移除未迁移）。

  > ⚠ **勘误**：D40 报告 §七.1 标题写「5 条」为笔误，正文表格与说明均为 4 条，实际亦为 4 条（已回填勘误注记）。

### Added

- **`bytedance:dola-seed-2-0-pro:base` 结构化补录 arena 三榜**（用户裁定「保留」）。**勘误**：D40 报告 §七.2 描述该记录「仅 arena 数据（text 1456 / coding 1513 / math 1451）」不准确——D40 采集 agent 把这 3 个 Elo 值**只写进了 `meta.notes` 散文**，`benchmarks.arena_elo` 实为空数组。本轮按同一权威快照结构化落地 3 条：
  | sub_benchmark | score | rank | ci_95 | votes | is_primary |
  |---|---|---|---|---|---|
  | text | 1456.0 | 59 | ±3 | 74,277 | true |
  | coding | 1513.0 | 43 | ±6 | 20,711 | false |
  | math | 1451.0 | 66 | ±10 | 4,083 | false |

  来源 `DataLearner 镜像 LM Arena`，快照 `versionTime=2026-09-02`，`confidence=T1`；三项数值已与 `temp/dl_pg_{text,coding,math}.html` 逐项核对，与采集时写入 notes 的散文值完全一致（**无新增事实，仅为已有事实的结构化落地**）。
- **`docs/LICENSE_GAP_BACKLOG.md`（新建）**：第 ⑤ 项「留档后续再做」的产物。明确口径——「license 空白」不是全库 412 条（多数是闭源模型，本就无开源许可证），真实缺口为 **A 类：`open_weights=true` 但 license 空 46 条** + **B 类：`open_weights=null` 且 license 空 16 条**；并附后续补采方法（HF API `tags` 读 `license:` + 同尺寸一致性校验）。

### Changed

- **`basic_info.vendor` 命名统一（261 条 / 86 种源值）**。规则两层：① 同厂商多写法合并为单一品牌名；② 其余首字符为小写 ASCII 字母的值改为品牌惯用写法。
  - **合并效果（按厂商聚合的漏计被消除）**：`Google DeepMind`→`Google`（37+36→**73**）、`Alibaba` 多写法 5 种→`Alibaba`（88→**98**）、`DeepSeek（深度求索）`→`DeepSeek`（29→**37**）、`Meta AI`/`Meta (Meta AI)`→`Meta`（19→**32**）、`Mistral AI`+`mistral`→`Mistral AI`（→**42**）、Zhipu 多写法 4 种→`Zhipu AI`（→**16**）、`allenai`+`allen-institute-for-ai`→`Allen Institute for AI`（→**19**）、`ByteDance Seed Team`/`ByteDance Seed`/`ByteDance (字节跳动)`→`ByteDance`、`Moonshot`/`Moonshot AI (月之暗面)`→`Moonshot AI`、`Sber（…）`3 种→`Sber`、`华为（…）`2 种+`huawei`→`Huawei`、`Xiaomi`/`xiaomi`→`Xiaomi`、`Meituan`/`meituan`→`Meituan`、`tsinghua`/`tsinghua-university`→`Tsinghua University`、`ModelBest` 4 种→`ModelBest`、`qihoo-360` 2 种→`Qihoo 360`、`4paradigm`→`4Paradigm`。
  - **首字母大写（品牌惯用写法，非机械首字母）**：`lg`→`LG`、`tii`→`TII`、`sdaia`→`SDAIA`、`mbzuai`→`MBZUAI`、`lmsys`→`LMSYS`、`iflytek`→`iFlytek`、`stepfun`→`StepFun`、`sambanova`→`SambaNova`、`lighton`→`LightOn`、`nexusflow`→`NexusFlow`、`character-ai`→`Character.AI`、`sha-ai-lab`→`Shanghai AI Laboratory`、`nous`→`Nous Research`、`kunlun`→`Kunlun Tech`、`singapore-ai`→`AI Singapore`、`stability`→`Stability AI`、`voyage`→`Voyage AI`、`princeton`→`Princeton University`、`sk-telecom`→`SK Telecom`、`unicom`→`China Unicom` 等共 86 种源值。
  - **保留品牌自身的小写首字母**：`xAI` 保持 `xAI`（用户选「保留品牌惯用写法」）。
  - **多主体联合串不合并**：含 `+` / `/` / `,` 的联合研发串（如 `Microsoft + NVIDIA（联合开发）`、`RWKV Foundation / EleutherAI / …`）视为「研发主体描述」而非厂商，保持原文本不做合并与改写。
  - 效果：`vendor` 取值 **229 种 → 198 种**；首字母小写 **62 种 → 2 种**（余 `xAI`、`iFlytek`，均为品牌自身写法）。
  - 全 261 条 `basic_info.notes` 均追加 `【D41 vendor 归一】原 vendor: X→Y`。**脚本内置覆盖率断言**：任何首字母小写的 vendor 值若无显式映射即报错，不留静默兜底（该断言曾拦下漏配的 `huawei` / `salesforce`，及映射不一致的 `qihoo-360`→`Qihoo-360`）。
- **`model_id` 前缀归一为小写 slug（56 条）**。按 `docs/prompt.md` §6 / §6.4「vendor 小写 slug」既有规范执行：`Alibaba`13 / `Google`8 / `Cohere`6 / `DeepSeek`4 / `Meta`3 / `IBM`3 / `Microsoft`3 / `ModelBest`3 / `Hugging Face`2 / `Databricks`2 / `Tencent`2 / `xAI`3 / `NVIDIA`1 / `Deep Cogito`1 / `Baidu`1 → 对应小写 slug（`Hugging Face`→`huggingface`（并入既有同名前缀记录）、`Deep Cogito`→`deep-cogito`）。
  - **附带修正 1 处语义错误前缀**：`unknown:yue-ai:base` → `ireader-technology:yue-ai:base`（该记录 `basic_info.vendor` 本为 `IReader Technology（掌阅科技）`，前缀写 `unknown` 属明显缺陷）。
  - 效果：前缀 **207 种 → 192 种**，首字母大写前缀 **14 种 → 0**；重命名碰撞预检 **0 组**。
- **Qwen 3 世代 `model_id` 统一为 `qwen-3-*` 连字符式（40 条 / 39 个 family）**。按用户裁定「统一 qwen-3」，把 `qwen3-*` 全部改为 `qwen-3-*`：`qwen3-235b-a22b`→`qwen-3-235b-a22b`、`qwen3-5-max-preview`→`qwen-3-5-max-preview`、`qwen3-coder-480b-a35b`→`qwen-3-coder-480b-a35b`、`qwen3-embedding`/`qwen3-reranker`→`qwen-3-embedding`/`qwen-3-reranker` 等，与既有 `qwen-3-5-flash` / `qwen-3-6-27b` / `qwen-3-8-max` 三例合流。
  - **⚠ 这是对 D40 处置的反转**：D40 曾把新入库的 `qwen-3-6-plus-preview` 归一为**紧贴式** `qwen3-6-plus-preview`（当时依「紧贴 36 : 连字符 3」的多数惯例）；本轮按用户终裁改为连字符式，该条随本轮一并改回 `qwen-3-6-plus-preview`。
  - 转换后与既有 `qwen-3-*` 无碰撞（已逐条预检；`qwen3-6-27b-none` → `qwen-3-6-27b-none` 与既有 `qwen-3-6-27b` 为不同 family，不冲突）。
  - **未改动的世代**：`qwen-*`（原始 Qwen：`qwen-7b` / `qwen-1-8b` / `qwen-plus` / `qwen-turbo-*`）、`qwen1-5-*`、`qwen2-*` / `qwen2-5-*` / `qwen2-math-*`、`codeqwen1-5-7b` 均按裁定范围（Qwen 3 世代）保持原样。
  - 全 40 条 `meta.notes` 追加 `【D41 命名归一】原 model_id: X→Y（Qwen 3 世代统一为 qwen-3-* 连字符式）`。

### Docs

- `docs/D41_REPORT.md`（新建，本轮报告）；`docs/D40_REPORT.md` §七 加 D41 处置结论与两处勘误（「5 条」→4 条；`dola-seed` 的 arena 实为散文未结构化）。
- `docs/batch_claim_ledger.jsonl`：7 个批次的 `models` 数组按新 `model_id` 同步（`submitted_files` 保持历史文件名不改写）。共 **15 处** model_id 改写（14 处 `qwen3-*`→`qwen-3-*` + 1 处 `unknown:yue-ai`→`ireader-technology:yue-ai`），涉及 b15w2 / b15w3 / b50w1 / b307w1 / b318w1 / b319w2 / b330w1 共 7 个批次。
- `docs/WORKBUDDY_AGENT_GUIDE.md` §20 案例中的 `alibaba:qwen3-coder-480b-a35b` 加注 D41 已改名后的新 id（保留当时原文）。
- `docs/README.md` 索引补 D41 报告与 license 留档。
- 脚本固化到 `scripts/`（可审计 / 可复跑）：`d41_normalize.py`（vendor + 前缀 + Qwen 命名三项归一，含覆盖率断言与碰撞预检）、`d41_dola_arena.py`（dola-seed arena 结构化补录）、`d41_ledger_sync.py`（台账 model_id 同步）、`d41_license_backlog.py`（生成 license 留档）、`d41_postcheck.py`（收尾六项自检）。

### Notes

- **本轮零记录增删、零跑分/定价改动**：仅 `basic_info.vendor`、`model_id`、`meta.notes`、`benchmarks.arena_elo` 四处变动。数组缩水取证 **0 处**，撞键 **0 组**。
- 备份：`backups/model_data_v2.pre-d41-normalize-*.jsonl`（三项归一前）、`backups/model_data_v2.pre-d41-dola-*.jsonl`（dola 补录前）。
- `docs/archive/**`、`CHANGELOG.md` 历史条目中的旧 `model_id` 属**历史留痕，一律不回改**——归档记录反映当时状态，grep 旧 id 命中属预期。
- `incoming/models/**` **提交快照文件一律不改写**（内容与文件名都保留提交当时状态）：它们记录的是「提交时是什么」，主库才是当前真相；`docs/batch_claim_ledger.jsonl` 的 `submitted_files` 亦保持原文件名与之对应。标识变更只体现在主库与台账 `models` 字段。因此 grep 到 `incoming/models/` 下的 `qwen3-*` 文件名属预期，不是残留。
- D40 报告 §七 五项至此**全部结清**。

## [D40] - 2026-09-10

用户触发，四项拍板一次执行（原文「1.是 2.是 3.看看能不能浏览器去连 4. AB的采集也可以一起做了」）：**① arena 快照瘦身 ② D40 候选开采 ③ Artificial Analysis 独立跑分接入 ④ A 类历史缺口 + B 类增量采集并行**。主库 915 → **937 条**（本轮 +22），门禁 **ERROR 0 / WARN 0**。

### Added

- **Artificial Analysis 免鉴权接入 + 独立跑分大批导入（本轮最大增量）**：
  - **第 ③ 项拍板原话是「看看能不能浏览器去连」**——实测**不需要浏览器**：AA 官方 API `/api/v2/data/llms/models` 返 **401（需 key）**，但榜单页 `https://artificialanalysis.ai/leaderboards/models` 200 / 2.75 MB，**644 个模型的全部评测字段内嵌在 Next.js App Router 的 flight 流里**（`self.__next_f.push([1,"…"])`）。沿用 D39 的 flight 流提取法即可直读，比装 Chromium 更省。采集脚本固化 `scripts/d40_fetch_artificial_analysis.py`，产物 `temp/d40_aa_models.json`（735 条，644 带 `releaseDate`，633 带 `intelligenceIndex`）。
  - **导入口径（保守）**：**仅精确匹配**（270 对；模糊匹配曾把 `command-a-plus` 误配到 `qwen-plus`，已弃用）；**仅对 `independent` 为空的记录写入**；`release_date` 仅在主库为月级且 AA 为同 `YYYY-MM` 的日级时才精化；**`intelligenceIndex` / `omniscience` 等复合指数一律不导入**（量程 3.75–53.37，非 0–1 准确率，混入会污染对比）。
  - **结果**：写入 **99 条记录 / +913 条 independent 条目**，43 条 `release_date` 由月级精化到日。
- **Wave-1 增量采集 22 条入库**（批次 `b329w1-openai` / `b330w1-alibaba` / `b331w1-tencent` / `b332w1-deepseek`，4 批次全部 submitted，22 文件单文件门禁 ERROR 0）：
  - OpenAI/Anthropic/Google 6 条：GPT-5.5 Instant、GPT-4.1 Nano、GPT-5 Nano、Claude Mythos 5.1（Wave-1 遗留）、Gemini Advanced 0514、Gemini Pro Dev API；
  - 阿里 5 条：Qwen3.5/3.6/3.7-Max-Preview、Qwen3.6-Plus-Preview、QwQ-32B-Preview；
  - 腾讯 5 条：Hunyuan-Standard-256K / Hunyuan-Standard-20250210 / Hunyuan-Turbo-0110 / Hunyuan-Vision-1.5-Thinking / Hunyuan-Large-Vision；
  - DeepSeek+Xiaomi+美团+字节 6 条：DeepSeek-V4-Flash/Pro-High-Preview、MiMo-V2-Flash、MiMo-V2-Omni、LongCat-Flash-Chat-2602-Exp、DOLA Seed 2.0 Pro。
- **license 权威补全 36 条（A 类历史缺口 #5）**：改走 **HuggingFace API**（`huggingface.co/api/models/{repo}` 的 `tags` 里读 `license:` 标签）作为权威源，取代此前正则从 notes 抽取文本的做法（正则曾把 `HF`、`Under the MIT` 误判为许可证名）。配套**同尺寸一致性校验**：repo 与记录的参数规模 token 取交集，交集为空则拒写——成功拦下 `g42:jais-70b` ← `inception42/jais-13b` 这类错配。结果：写入 36 条 / 3 条尺寸不符拒写 / 11 条 repo 无 license 标签 / 32 条无 repo 可定位。

### Changed

- **arena_elo 快照瘦身（第 ① 项拍板）**：条目 **809 → 633**，同 `(model_id, sub_benchmark)` 仅保留最新 `date` 一条，历史快照移除（D39 遗留副作用就此清账）；同时归一 `is_primary`（仅 `text` 为 `true`，其余 `false`）——初版脚本曾把所有缺失值置 `true`，与库内惯例（text 266 True / coding·math 全 False）不符，已修正。删除前的全量快照存 `backups/model_data_v2.pre-d40-arena-slim-20260910-152340.jsonl`。
- **日期精度**：`release_date` 到日 665 → **709**，到月 245 → 220，缺失 5 → 6（新增仅 `bytedance:dola-seed-2-0-pro:base` 无信源，见下）。
- **跑分覆盖**：`independent` 340（37.2%）→ **450（48.0%）**；条目数 1,050 → **2,011**；完全无跑分 232 → **210**。`self_reported` 条目 4,256 → 4,284；`arena_elo` 条目 809 → 662（瘦身 -147、新增 +29）。
- **license 填充率** 51.0% → **56.0%**。

### Fixed —— 采集件归一（22 个文件全部 ERROR 0 / WARN 0 后方可合并）

E/F/G 组采集 agent 产出的 22 个文件里有 **7 个未过门禁**，逐类修复（修复脚本 `temp/d40_fix_incoming.py` 等，采集原件留档 `temp/d40_incoming_orig/`）：

| 类 | 处数 | 问题 | 处置 |
|---|---|---|---|
| `source_type` 枚举违规 | 25 | agent 自造 `官方发布页（自报）` / `行业媒体转述官方发布` / `LMArena`，不在受控枚举内（D26 起升 ERROR） | 按库内惯例归正：`confidence=T0-自报-转述` 主流配对 `行业媒体转述官方发布（自报）`（169 例） |
| arena 段来源虚假 | 5 组 | `source_url` 指向新闻站（news.qq.com / ithome.com）或上游 `arena.ai`，`rank/votes/ci` 被塞进 `notes` 文本 | **整段以 DataLearner 本地快照（2026-09-02）权威值重建**，补齐 `rank` / `votes` / `ci_95` 独立字段 |
| 日期格式 | 1 | `gemini-pro-dev-api` 的 `release_date='2024'` 非 ISO | 查证 Google 开发者博客：Gemini API 面向开发者开放日 **2023-12-13**，据此改精确到日，`verification_status` 改「已定死」 |
| 字段键名漂移 | 1 | `pricing.long_context` 用 `input_multiplier`/`output_multiplier` | 改规范键 `input`/`output` 绝对价（$2.00/$12.00 per M），乘数留 notes |
| 定价生效日缺失 | 6 | 有定价但无 `pricing.effective_date`（库内基线为 298/298 全有） | 锚定官方发布/版本标签日补齐；仅知月份用 `YYYY-MM` 并在 notes 注明周期（**不伪造到日**） |
| 命名漂移 | 1 | `qwen-3-6-plus-preview` 与同族 `qwen3-6-plus` 及 qwen3-5/6/7-max-preview 不一致 | 归一为 `qwen3-6-plus-preview`（库内 `qwen3-*` 紧贴式 36 : 连字符式 3），台账同步 |

**关键发现：采集 agent 写的 arena 分值与真值有偏差**——`qwen3-7-max-preview` coding 档 agent 记 1526（新闻转述），DataLearner 权威值 **1525**；`qwen3-5-max-preview` text 档记 1464，权威值 **1466**。核对后才写入，未沿用新闻口径。

### 待拍板（留给下一轮）

- **5 条 arena `sub_benchmark` 段位错置**：`search` / `LiveCodeBench Pro` / `gdpval` / `agent`（各 1 条）与 `vision`，其 `sub_benchmark` 取值不在库内主流枚举（text/coding/math/vision/webdev），且其中 4 条的 `source_type` 标为 `LMArena 镜像（DataLearner）` 但实际来源存疑。**属跨段位迁移还是移除，需用户裁定**，本轮未自动处置。
- **`bytedance:dola-seed-2-0-pro:base` 信息过薄**：仅 arena 数据，无 `release_date` / 定价 / 架构（AA 与 OpenRouter 均无此模型），采集 agent 自评「可信度偏低」。是否保留待定。
- **vendor 大小写混乱**：库内并存 `Google` / `google`、`Alibaba` / `Alibaba Cloud` / `Alibaba (Qwen Team)` 等写法，`model_id` 前缀与 `basic_info.vendor` 脱钩（D34 扫描 A7：85 条）。已列入 A 类报告，未批量整改。
- **Qwen 命名双轨**：`qwen3-*`（36）vs `qwen-3-*`（3：`qwen-3-5-flash` / `qwen-3-6-27b` / `qwen-3-8-max`），建议下一轮统一。

### 环境坑（建议入清单 §5）

- **Artificial Analysis 的 API 401 不代表数据拿不到**：榜单页 flight 流里就是完整的 644 模型评测矩阵；直接 `curl --ssl-no-revoke` 即可，**无需装 agent-browser（≈500 MB Chromium）**。
- **DataLearner 的 coding / math 榜没有独立 API**：`/api/leaderboards/external/text-generation-coding` 会返回 HTML 而非 JSON（用 `json.load` 会报 `Expecting value: line 1 column 1`），必须存成 `.html` 后解析表格——且**模型名可能只出现在 `<a href>` / `aria-label` 属性里**（如 Qwen3.6-Max-Preview 行），按可见文本匹配会漏掉整行。

## [D39] - 2026-09-10

用户触发。范围：Cohere Parse 5 终裁 + arena 跑分批量补全 + 榜单反推漏采线索。主库仍 **915 条**（本轮未增删记录），门禁 **ERROR 0 / WARN 0**。

### Added

- **arena_elo 批量补全（本轮主目标）**：从 DataLearner 镜像的 LM Arena 榜单（快照 `2026-09-02`，text 400 / coding 395 / math 383 条）批量补入 **296 条** arena 条目，覆盖 **100 个模型**（其中 **43 个此前完全没有 arena 数据**）。arena 覆盖 172（19.1%）→ **215 条（23.5%）**，条目数 513 → **809**。
- **新数据源接入（免鉴权）**：
  - 主榜 API：`https://www.datalearner.com/api/leaderboards/external/text-generation` —— 直返 JSON（`meta` + `columns` + `data` 400 行），含 `rank` / `modelName` / `modelCode` / `score` / `ci` / `votes` / `organization` / `license` / `thinkingMode`。**端点藏在页面 `<script type="application/ld+json">` 的 `distribution.contentUrl` 里**，不在页面导航中出现。
  - 分类榜（coding / math）：**无独立 API**（404），数据内嵌在 Next.js App Router 的 flight 流（`self.__next_f.push([1,"..."])`，420 个块、约 1.1 MB），需拼接后按括号平衡提取。
  - 图像/视频榜（`image-edit` / `text-to-image` / `image-to-video` / `video-generation`）已探到路径，本轮未采（主库以文本模型为主）。
- **榜单反推漏采线索**：榜单 236 条未被主库命中 → 其中 **84 条疑似真漏采**（另有 152 条疑似"库内已有但命名不同"，difflib 模糊判定不可尽信）。真漏采里高价值的：GPT-5.2 Chat / GPT-5.5 Instant / GPT-5.3 Chat、Qwen3.5/3.6/3.7-Max-Preview（阿里）、ERNIE-5.1-Preview / ERNIE 5.0 Preview（百度）、Grok 4.1 Thinking / grok-4.20-multi-agent-beta、DOLA Seed 2.0 Pro（字节）、Kimi K2.5 Instant（月之暗面）、GLM-5V-Turbo（智谱）、mimo-v2-flash（小米）、hunyuan-vision-1.5-thinking（腾讯）、amazon-nova-experimental-chat-*、OpenAI o1/o3/o4-mini。明细落盘 `temp/d40_arena_gap_raw.json`，待 S0/S1 核实（榜单含匿名实验版代号，不可直接当正式模型采）。

### Removed

- `cohere:parse-v5-0:base` —— **D39 用户终裁：维持移除**。理由（用户口径）：**计费方式与主流不符（按页计费 $1.50/1,000 页，token 六键全 null），不像常规模型**。故 D37 Wave-2 二查的"2.3B 文档 VLM＝真模型"结论在"是否收为模型本体"这一判定上不构成保留依据——模型真伪与"是否符合本库收录口径"是两个层次的问题。回滚脚本 `temp/d38_restore_cohere_parse.py` **作废不再执行**；主库不受影响，隔离档 `docs/non_model_records.jsonl` 第 8 条为最终留档。

### 方法学（本轮新增的两道保守过滤）

批量补 arena 时，两类歧义一律**跳过而非猜测**，宁可留空：

| 过滤 | 触发条件 | 跳过条目 | 理由 |
|---|---|---|---|
| 榜单重名 | 同类别下存在多条同名「无变体标记」条目 | 33 | 榜单自身重名（如 `Claude 3.5 Sonnet` 1374/1343），无法确定对应哪条 |
| 版本差异 | 同一榜单条目被多个主库记录引用，且非仅上下文差异 | 63 | 如 `GPT-4` 被 0314/0613/1106/0125 四个快照共用；共用分数等同伪造 |
| （放行）仅上下文差异 | 同一榜单条目被多记录引用，但去掉 `-32k/-64k` 后完全相同 | 6 | 同模型不同上下文窗口，基准分可共享 |

- 变体口径：主库**无 thinking 标记**只取榜单「无变体标记」条目；主库含 `thinking/think/reasoning` 才取 `(thinking)/(high)/(xhigh)` 条目。
- 追加而非覆盖：沿用库内先例（`alibaba:qwen-3-8-max` 已有 2026-08-25 / 08-06 两个快照），同 `sub_benchmark` 保留多快照序列，靠 `date` 区分。**副作用：arena 条目数从 513 涨到 809，若认为历史快照冗余，可另起一轮做快照瘦身。**

### 环境坑（建议入清单 §5）

- DataLearner 页面是 Next.js App Router，`grep "elo"` 命中数为 0——数据在 flight 流里被转义且分片，必须拼接 `self.__next_f.push([1,"…"])` 后再解析；直接正则找 `"elo"` 会误判为"页面无数据"。
- 榜单 API 端点不在导航链接里，只在 `<script type="application/ld+json">` 的 `distribution.contentUrl` 字段。

## [D38] - 2026-09-10

用户触发。范围：新增源实测 + 跟踪清单固化 + 两个模型查证 + 跑分/日期增强 + Wave-2 采集。主库 900 → **915 条**，门禁 **ERROR 0 / WARN 0**。

### Added

- **Wave-2 候选 16 条全部采集入库**（批次 `b319w2`~`b328w2`，10 个批次全部 submitted）：Qwen3.8 Flash、Qwen3.8 2.4T A95B、Hy-MT2 三兄弟（1.8B/7B/30B-A3B）、Seed 2.1 Turbo、Seed-2.0-Code、Ling 3.0 Flash Sante/Fin、Nex-N2.5 Mini/Pro、Muse Glimmer 30B、Granite 4.2 8B、Sakana Namazu、LFM2.5-2.6B、Dots3-Note Preview。16 个文件单文件门禁均 ERROR 0，合并后无重复 model_id。
- **epoch.ai 本地数据批量导入**：`external_sources/epoch_benchmark_data/`（75 CSV / 2,417 行 / 619 模型）→ 补 **30 条**记录的 `independent` 跑分（原计划 34 条，4 条因无任何来源 URL 被门禁挡下）；`epoch_ai_models` 的 `Publication date` → **298 条** `release_date` 由月级补为日级。
- **新增跟踪源实测并固化 `docs/跟踪源清单.md`**：OpenRouter API（435 模型，带 `created`）与 HuggingFace API 均实测可用；新增「官方台账页映射表」（17 个 URL 批量实测，9 个 200 / 4 个连接失败 / 2 个 404 / OpenAI 403 反爬）。

### Changed

- **日期精度治理**：`release_date` 到日 368 → **665 条**，到月 532 → **245 条**。补日的一律在 `basic_info.notes` 标注「日期取自 epoch.ai Publication date（精度：日），官方发布日待核；原记录精度为月（YYYY-MM）」。
- **跑分覆盖**：`independent` 310（34.4%）→ **340（37.2%）**；完全无跑分 235 → 238（新增 16 条里 3 条暂无跑分）。
- **更新频率**：`docs/增量更新工作流.md` S0 改为**用户触发**，不再写"每周"。

### Removed

- `cohere:parse-v5-0:base` 移出主库、逐字节存入 `docs/non_model_records.jsonl`（第 8 条）。~~**⚠ 存争议**：D37 Wave-2 二查结论为「2.3B 文档 VLM，真模型」，与本轮「文档解析工具→非模型」判定冲突~~ → **D39 用户终裁：维持移除**（理由：计费方式与主流不符，按页计价、token 六键全 null，不像常规模型；见 [D39] Removed）。回滚脚本 `temp/d38_restore_cohere_parse.py` 已作废。

### Fixed

- `bytedance:seed-2-0-code:base` 有定价缺 `pricing.effective_date`（WARN 0 → 1），补 `2026-09-10` 并在 notes 注明"采集观察日，厂商真实调价日未披露"，基线回 WARN 0。

### 环境坑（已入清单 §5）

- 本机 curl 抓 HTTPS 必须加 `--ssl-no-revoke`，否则 `CRYPT_E_NO_REVOCATION_CHECK` 失败（HTTP 000）。此前"huggingface.co 直连必超时"的旧结论系此根因，已修正。
- epoch CSV 分数列名不统一（`Percent correct`/`EM`/`Score`/`Accuracy`…），只认一种会漏掉 97% 数据。
- epoch CSV 的 `Source link` 空时，URL 常藏在 `Source` 列（如 `artificialanalysis.ai`、`arcprize.org`）。

### Added（D37 Wave-2 二查缺口补采，2026-09-06）

用户拍板「二查缺口全补」，并行 8 个采集 agent（分两组、每组 ≤4），原计划 11 条，实际净增 **9 条**，主库 892 → **900 条**，门禁 ERROR 0 / WARN 0 持平：

| model_id | 发布 | 要点 |
|---|---|---|
| `google:gemma-4-e2b:base` | 2026-03-31 | 总 5.1B/有效 2.3B Dense（PLE 有效参数设计）、128K ctx、原生音视频输入、知识截止 2025-01 |
| `google:gemma-4-e4b:base` | 2026-03-31 | 总 8.0B/有效 4.5B，其余同上 |
| `google:gemma-4-12b:base` | 2026-06-03 | 11.95B Dense、256K ctx；官方无"非 Unified 12B"，pre-trained checkpoint |
| `google:gemma-4-12b-unified:base` | 2026-06-03 | **encoder-free** 统一多模态（图像/音频 patch 直投影进 LLM，家族唯一原生音频中尺寸） |
| `stepfun:step-3-7-flash:base` | 2026-05-29 | 198B/11B MoE VLM、256K ctx、三档推理；开源 Apache 2.0 + API ¥1.35/8.1 元折 $0.1992/$1.1949；31 条 T0-自报 |
| `cohere:parse-v5-0:base` | 2026-08-27 | 2.3B 文档 VLM；**按页计价 $1.50/1,000 页**（token 六键 null、unit null，页价存 notes，schema 首例非 token 计价） |
| `google:gemini-3-5-flash-cyber:base` | 2026-07-21 | 安全特化（OSV.dev 700k 漏洞微调）；CodeMender 排他渠道；CyberGym 0.832；定价沿用 3.5 Flash $1.5/$9 |
| `alibaba:qwen3-7-plus:base` | 2026-06 | **思考档**（混合思考单一 API id，enable_thinking 默认 true）；$0.298/$1.192、1M ctx；full_name 加后缀与 -none 行区分 |
| `google:gemma-4-31b:base` | — | **已移除**：主库 init 基线已有 `gemma-4-31b-it`/`-it-minimal`，本采 14 条为 -it 跑分、7 项同名同分构成重复（-it 数据套 base id 身份错配）；采集与既有记录互证一致，留档不提交 |

- **花名册讹误证伪 1 条**：`b317`「Gemini 3.6 Flash Cyber」不存在——7-21 同日发布的 Cyber 实为 **3.5** Flash Cyber（基于 3.5 微调），采集 agent 按「讹误即停」拒绝硬填并给出 DeepMind 官方博客 T0 证据链，批次释放（Wave-1 CHANGELOG 中"3.5/3.6 Cyber 未采"说法据此更正：3.6 Cyber 不存在，3.5 Cyber 本轮已采）。
- **立项盘点失误自纠 1 条**：`b313` gemma-4-26b-a4b 实为 init 基线既有（Wave-2 立项时 Gemma 家族盘点输出截断漏看），本轮独立采集与既有记录全字段互证一致，无需入库。
- **采集侧修正**：Gemma 系 Codeforces Elo/CoVoST BLEU 等 8 条非 0-1 量纲分数按 GDPval 先例撤下进 meta.notes；Parse 的 source_type 归一受控枚举；Step 的 DeepSearchQA 双分数 config 区分（F1/accuracy）；qwen3-7-plus 的 long_context 键名归一。
- **基准名归一（5 处）**：SWE-Bench Verified→**SWE-bench Verified**（Princeton 官方小写 b；与 Scale 官方大写 B 的 SWE-Bench Pro 为两个不同基准、各自官方拼法并存）、GDP.pdf→GDP.PDF。
- 增量质检 d34 扫描与基线持平；台账 `b308w1~b318w1`：9 submitted + b313 互证留档 + b312/b317 释放留痕。

### Added（D37 增量采集轮，2026-09-06）

增量更新工作流（见 `docs/增量更新工作流.md`）首轮实跑，用户拍板 P0+P1 共 **7 个新模型**入库，主库 885 → **892 条**，门禁 ERROR 0 / WARN 0 持平。批次 ledger `b301w1~b307w1`（claimed_by zcode-01，均已 submitted），采集文件已 `add -f` 入库：

| model_id | 发布 | 要点 |
|---|---|---|
| `openai:gpt-6-astra:base` | 2026-09-03 | 新旗舰；$10/$50（cached $1、batch 半价折算）、1.05M ctx/128K out、知识截止 2026-04-30；13 条 T0-自报跑分；首个达 OpenAI Preparedness **Critical** 网络安全阈值的模型 |
| `tencent:hunyuan-hy4-preview:base` | 2026-08-28 | 开源（Apache 2.0）；770B/49B MoE、1M ctx；10 条 T0-自报；API 价 $0.834/$2.501 |
| `anthropic:claude-fable-5-1:base` | 2026-09-01 | $10/$50（cached $0.25）；**Mythos 5.1 = 同一模型权重的宽松护栏 trusted-access 档，经判定不单开记录**，事实写入 notes |
| `google:gemini-3-8-flash:base` | 2026-09-02 | $0.75/$3.75（促销价至 2026-12-31）；1M ctx、知识截止 2026-03；14 条 T0-自报；官方 API 单一 id、thinking 经参数调节（无 -high/-minimal 独立 id） |
| `google:gemini-3-8-flash-cyber:base` | 2026-09-02 | 安全特化变体（专项训练非纯护栏开关，官方称 "2 variants"，判定独立建条，证据链存 notes）；仅 Fairwind 受审渠道；cyber 专属跑分 3 条 |
| `zhipu:glm-5-3-flash:base` | 2026-08-26 | 开源（MIT）+API $0.15/$0.50；320B/18B MoE、1M ctx、原生多模态 |
| `alibaba:qwen3-8-27b:base` | 2026-08 | 开源（Apache 2.0）+百炼 API $0.5/$3.0；27B Dense 原生视觉-语言、262K→YaRN 1M ctx；30 条 T0-自报 |

- **采集侧修正**（门禁拦下后归位）：gemini-3-8-flash 的 GDPval-AA v2 为 Elo 量纲（1545）不适用 0-1 口径，按署不入库、原值留 meta.notes 待口径统一；cyber/glm 的 source_type 用词归一到 D25 受控枚举；gpt-6-astra 的 long_context 键名归一（input_multiplier→input）。
- **基准名大小写归一（26 处）**：SWE-bench Pro→**SWE-Bench Pro**（官方拼法+21 条多数派）、Cybergym→**CyberGym**、GDP.pdf→**GDP.PDF**。
- **增量质检**：d34 扫描 31 项与入库前基线持平（A1/B1/B2/B5 各项无新增）；license 填充率 51.0%→51.3%。
- **Wave-1 遗留待拍板**：P2 二查结果——Gemma 4（2026-04-16，5 尺寸，Apache 2.0）与 Step 3.7 Flash（2026-05-28，198B/11B MoE VLM）均早于采集窗口，属**漏采**待批；Cohere Parse 5 查实为 2.3B 文档 VLM（真模型但按页计价 $1.5/千页）待批；Qwen3.7-Plus 思考档仍无独立口径证据。Cyber 系先例：3.5/3.6 Flash Cyber（2026-07）也在窗口内未采，可并入下一轮。

### Added（增量更新工作流，2026-09-06）

- **`docs/增量更新工作流.md`**：跟进新模型发布的持续循环 SOP——S0 发现（信息源清单）→ S1 范围判定（是否模型/是否新/是否在范围）→ S2 采集（ledger 新批次 + M 型 subagent）→ S3 门禁合并（含三条历史事故硬约束）→ S4 增量质检（门禁基线 + d34 扫描复跑 + 定价量级锚点）→ S5 发布；含每轮固定拍板点与首轮实录。
- **`scripts/candidate_diff.py`**：S1 辅助工具（只读），候选清单 vs 主库差异比对，输出 NEW / CHECK_VARIANT / EXISTS 三档建议（建议不自动处置，处置必经人工）。
- **首轮 Wave-1 发现（窗口 2026-08-20 以来）**：候选 11 条——GPT-6 Astra（09-03，$10/$50）、Hunyuan Hy4 preview（08-28，770B/49B 开源）、Claude Fable 5.1 / Mythos 5.1（09-01）、Gemini 3 系列 9-02 新档、GLM-5.3-Flash、Qwen3.8-27B 等；判定 NEW 2 / CHECK_VARIANT 8 / EXISTS 1。待用户拍板后开 D37 采集轮。

### Fixed（D36 定价错值 + 价格图对数轴，2026-09-06）

用户报告两张价格图被极端值拉爆坐标轴，排查出一处数据错 + 一处图的口径缺陷（备份 `model_data_v2.jsonl.d36bak-20260906-005757`，门禁 ERROR 0 / WARN 0 持平）：

- **gemini-1-0-pro-001 定价千倍错位**：任务给定历史价实为每百万 token 口径（$0.25/M 级），被按「每 1K token」误解再 ×1000 成 $250/$1250（= 8× GPT-4、200× 后继 1.5 Pro，经济上不可能）。input/output/cached_input 三字段除以 1000 归位为 **0.25 / 1.25 / 0.0125**，notes 留网核证据。全库扫描 ×1000 型单位错仅此一条（其余 per-1K 口径记录如 davinci $0.02/1K=$20/M 换算均正确）。
- **价格图对数轴**：象限图（4 象限图）与价格 vs Elo 散点图 x 轴改对数刻度——全库定价中位 $1.1、P95 $15、极值 $75（gpt-4.5-preview，T0 真数据），线性轴把九成点压进左侧 20%。回归同步改为 **Elo ~ log₁₀(price)**（原线性拟合在对数轴上无意义）并标注 R²；免费模型 glm-4-7-flash 对数轴无法绘制，按 $0.01 画并注明。
- **图表工坊对数轴接线修复**：logX/logY 复选框此前从未接到 ECharts 轴类型上（勾选只过滤非正值、轴仍线性），现已真正生效（x/y 轴 type 随勾选切 log/value）。三图均已浏览器实测。

### Changed（D35 同模型双 id 合并，2026-09-06）

D34 体检登记的 7 组「同厂商同名不同 model_id」拍板处置（备份 `model_data_v2.jsonl.d35bak-20260906-001759`）。合并后 891 → **885 条**，门禁 ERROR 0 / WARN 0 持平，C2 扫描（同厂商同名组）清零。

- **6 组合并**（保留 keeper=官方名/数据超集一方；donor 跑分按合并主键只并集不覆盖：self_reported `(benchmark,config,date)`、independent `(benchmark,config,source_site,date)`、arena_elo `(sub_benchmark,date)`；标量字段 donor 只填 null；notes 非空追加「【D35 合并自 …】」段；source_urls 并集）：
  1. `alibaba:qwen2-5-max:base` ← `qwen-max-2025-01-25:base`（并 8 自报 + 3 独立）。⚠️ 上下文冲突网核定案：Qwen2.5-Max API 为 **32,768**（Artificial Analysis / OpenRouter / MCP 文档一致），donor 的 128000 系 datalearner 转述时与 Qwen2.5 开源系列 128K 混淆，弃用并留处置注；
  2. `anthropic:claude-3-haiku:base` ← `:20240307`（并 4 独立评测；填 knowledge_cutoff 2023-08、cache_write 等空字段）；
  3. `anthropic:claude-haiku-4-5:base` ← `:20251001`（并 3 自报 + 3 独立；SWE-bench 0.733 撞键 1 条按 keeper 留用跳过）；
  4. `Cohere:command-r-plus:base` ← `:2024-04`（donor 的首发定价考证与官方博客来源折入 notes；free_tier 等空字段补齐）；
  5. `lg:exaone-deep-2-4b:base` ← `exaone-3-5-r-2-4b:base`（三基准同分实证同模型；并 donor 独有条目）；
  6. `tii:falcon-2-11b:base` ← `falcon-11b:base`（donor notes 自证同物——其 T0 来源即「Falcon 2 11B」官方新闻稿；空骨架 keeper 吸收全部 9 自报 + 2 独立）。
- **1 组改名不合并**：`deepseek:deepseek-v4-pro-none:base` 的 full_name 「DeepSeek-V4-Pro」→「DeepSeek-V4-Pro（Non-Think）」。两记录是同一模型的思考/非思考两种模式（AIME 2025 0.4667 vs 0.9667），合并会销毁数据；-none 后缀即库内 Non-Think 口径（该条 notes 自证），改名仅为消除 full_name 同名混淆。
- 合计并入跑分条目 38（自报 26 + 独立 12），撞键跳过 1，标量填空 15 处，notes 处理 29 处。合并脚本 `temp/d35_merge_dups.py`（dry-run 计划 + 乐观锁断言）。

### Fixed（D34 数据修复，2026-09-05）

用户拍板后对独立体检（`temp/d34_scan_outliers.py`，31 项门禁外检查）发现的 5 类问题修复，备份 `model_data_v2.jsonl.d34bak-20260905-235111`。修复前后门禁均 ERROR 0 / WARN 0 持平；字段级 diff 核对仅预期字段变动（459 处 / 447 条记录）。

- **license 形状拍平（446 条）**：D32 修复项 5 批量补 license 时写成了 `{"name": ...}` 单键 dict（"填充率 51%" 全是该形状），`SCHEMA_BLOCK_KEYS` 只查键不查值类型故门禁静默。全部拍平为字符串。**门禁新增规则 4.5**（WARN）：`basic_info.license` 非 null 且非字符串即报；负对照 ×改前备份命中 446、现库 0。
- **参数量单位硬错（2 条）**：`moonshot:fireworks-kimi-k2p5` total 1.02→1020.0B（notes 自证「总参数1.02T」，T 误写 B）；`deepseek:deepseek-coder-v2-236b` active 21000000000→21.0B（legacy 参数个数写法，同 notes `[原 total_params]` 一类）。
- **MT-Bench 归一错位（1 条）**：`microsoft:wizardlm-2-8x22b` self_reported/MT-Bench 0.0912→0.912（条目 notes 自证 9.12 分，归一误除 100）。
- **qwen3-5 缓存价知情置 null（5 条）**：全家族 `cached_input` 与 output 同值、为 input 的 6~8 倍，作缓存命中单价不可能（阿里云官方规则：缓存命中≈标准输入单价 10%，2026-09-05 网核；全库其余 150+ 条 cached/input 比值均在 0.03~0.5）。采集时计费表第三列语义歧义（"缓存命中/思考同价列"）、存档 raw_pages 未随机器带来，无法核实列归属 → 置 null 知情保留，待官方价格表重核。
- **基准名大小写归一（5 条）**：`Mathvista(mini)`→`MathVista(mini)`（4）、`TAU-Bench Retail`→`TAU-bench Retail`（1，多数派写法）。

**体检中核实后不动的**：release=2022-01 的 2 条属 D31「只要 2022+」边界值；5 条价格早于发布属预发布定价；5 条退役模型无 API 有历史价；llama-4-maverick/hunyuan-large 名字中的参数是激活参数非矛盾；LiveCodeBench Pro Elo 2887 为 D28 知情保留；13 条 Qwen/gemma 系「激活>总参」系名义值 vs 精确值精度差非硬错；160 条「知识截止早于发布」为正常语义（初版判据方向定反，已剔除）。**遗留拍板项**：7 组同厂商同名双 model_id 是否合并（涉及 id 命名空间，未动）。

### Fixed（viz 修复，2026-09-05）

- **可视化 9 个页面空白修复**：`viz/viz_index.html` 甘特图自定义 series 的 `renderItem` 在元素被完全裁剪时返回 `{}`（无 `type`），echarts 内部断言抛 `Error("")`；页面初始化时各分区隐藏（0×0），甘特图矩形必被整体裁剪 → **每次加载必崩**，`refreshAll()` 自第 6 环 `renderTimelinePage()` 起中断，数据质量/数据缺口/厂商碎片/字段总览/图表工坊/明细浏览/跑分排行/Scaling Law/可信度 9 个页面从不渲染。修复两处：`renderItem` 裁剪时改返回合法空组 `{type:'group',children:[]}`；`refreshAll()` 每个渲染函数包 `_safeRender()`（try/catch 隔离，单页失败不再拖垮其他页面）。另修 `scripts/viz_transform.py` `build_lifecycle_gantt()` 重名类目（Claude Haiku 4.5 的 base 与 20251001 两条同 full_name 会互相覆盖 y 轴索引），重名追加 model_id 前缀。
- **echarts.min.js 缺失处置**：`.gitignore` 刻意不入库该文件导致新 clone 上 viz 整页不可用。新增 `scripts/fetch_viz_assets.py` 一键复原（npmmirror→jsdelivr→unpkg 依次尝试），DEPLOY.md §3.5b 补 viz 前置说明。实测 echarts 5.5.1（1.03MB）恢复后 15 个页面全部正常渲染（明细表格 100 行/页、缺口矩阵 345 行、甘特图 120 条）。

### Changed（docs 整理，2026-09-05）

- **docs 目录整理**：20 份已完结阶段的历史文档经 `git mv` 移入 `docs/archive/`（内容零改动）——采集阶段计划 3 份（multi_agent_plan / COLLECTION_PLAN_v2 / TASK_ASSIGNMENT_v2）、v1/v2 时代质检与评估 8 份（TEST_REPORT / clean_v1_log / cleanup_log / validation_v1_baseline / validation_v2_official / DATA_QUALITY_REPORT_v2 / quality_report_20260825 / qa_report）、日级状态快照 3 份（全库状态与下一步_2026-08-25 / 现状盘点_2026-08-27 / 盘点与待改清单）、已结案交接卡 5 份（M型扩容交接 / 收尾状态与交接 / 交接 D16 进行中 / D16 结案 / D19 结案换平台接手卡）、可视化选型方案 1 份（VISUALIZATION_PLAN）。新增 `docs/README.md` 目录索引（含受众标注：WB 平台专属文档单列）与 `docs/archive/README.md` 归档说明；留存文档（WORKBUDDY_AGENT_GUIDE、intermediate/README、.workbuddy 记忆）中指向被移动文档的引用已同步改指 archive 路径。现行规范、GAP_SCAN 报告与数据档案（ledger / 两份隔离档 / memory/）位置不变。

### Added（D33 新增）

- **D33 可视化三模块**：`scripts/viz_transform.py` 新增 `build_leaderboard()` / `build_scaling_law()` / `build_multi_source_conflict()`，前端 `viz/viz_index.html` 在「跑分」组新增三个页面：
  - **跑分排行**：按 benchmark 维度切换 Top 30 总榜（mmlu / gsm8k / gpqa / math / humaneval / aime2025 / swe_bench 独立评测 + arena_text / arena_coding / arena_math Arena Elo 子榜）。
  - **Scaling Law**：参数量 vs 各 benchmark 分数散点 + log-log 拟合线（含 R²）+ 预测 score@7B/70B/700B。
  - **可信度**：同模型同 benchmark 多源一致性扫描，多源组聚合 + 不一致组（差异 ≥5%）+ 各 benchmark 不一致率。

### Fixed（D32 新增）

- **D32 数据修复 8 项**：扫描 5 个未深探方向后修复，门禁 ERROR 0 / WARN 0 持平。
  - **修复项 1**：`arena_elo` 段 14 条 source_type 错位（"独立评测平台" → "LMArena 镜像（DataLearner），原始来源 LM Arena"），涉及 Alibaba Qwen-3-8-Max / Baidu ERNIE-5-1 / Google Gemini-2-5-Pro / Gemma-3-27B / GLM-5-2 等 14 个模型的子榜分。
  - **修复项 2**：4 条 `open_weights=null` 但 `api=true` → `ow=false`（Google DeepMind gemini-3.6-flash-high / kunlun 天工 4.0 / unisound Shanhai 2.0 / Inflection 3.0）。
  - **修复项 3**：4 条 `ow=null` 但 license="闭源 API" → `ow=false`（gemini-1.5-pro-001/002 / gemini-2.5-pro-exp / Moonshot-v1）。
  - **修复项 4**：API-only 厂商 `ow=null` 改 `false` 共 31 条（OpenAI 21 / Anthropic 9 / Google DeepMind 1）。这些厂商明确闭源，`ow=null` 应是 `false`。
  - **修复项 5**：518 条 `ow=true` 但 license 空的批量补 license（按 vendor 推断），两轮共补 **446 条**，license 填充率从 0.9% → **51.0%**。仍 72 条 vendor 长尾保守保留空（Prime Intellect / Deep Cogito / eth-zurich / salesforce / sambanova 等）。
  - **修复项 6**：686 条 `self_reported` 段 `confidence` 空 → 按 source_type 推断（T0-自报 / T0-自报-转述 / T1 / T3），共修 649 条。
  - **修复项 7**：1301 条 `source_type` 空 → 按 source_url 域名推断，共修 1143 条 + 3 条受控枚举违规补丁（independent 段 huggingface.co/github.com → "独立评测平台"；arxiv.org → "学术独立评测"；arena_elo 段 lmarena.ai/datalearner.com → "LMArena 镜像"）。
  - **修复项 8**：44 条 `ow=true` 但 license="Proprietary" 矛盾改开源协议（Apple OpenELM → CC-BY-NC 4.0 / Google Gemma → Apache 2.0 / Cognition Kevin-32B → Apache 2.0 / Moonshot Kimi K2 系列 → Apache 2.0 / OpenAI gpt-oss → Apache 2.0 / xAI Grok-1 → Apache 2.0 / Perplexity R1-1776 → Apache 2.0 / MiniMax M1/M2 → Apache 2.0）。
- **D32 备份**：`model_data_v2.jsonl.bak.D32`（修复前快照）。

### Added（D29-D31 累计）

- **D31 删除 2022 前老模型**：用户要求"只要 2022+ 数据"，扫描 `release_date < 2022-01-01` 共 42 条记录（最早 1959 Pandemonium、最晚 2021 HyperCLOVA），含 GPT-3/T5/RoBERTa/XLNet/GNMT 等历史名模型。从 `model_data_v2.jsonl` 删除，933 → 891 条。门禁验证 ERROR 0 / WARN 0 持平。原文件备份 `model_data_v2.jsonl.bak.20260903_190631`。
- **D31 厂商 × 字段 缺口矩阵**：`scripts/viz_transform.py` 新增 `build_gap_matrix()`，输出 31 厂商 × 19 关键字段 = 438 矩阵点 + 31 厂商诊断 + 401 条待补 todo 清单。前端 `viz/viz_index.html` 在「数据缺口」页追加缺口矩阵热力图（红→黄→绿色阶）、厂商智能诊断卡片（健康度 Top 15）、一键导出待补清单（JSON/CSV/MD 三种格式）。点击单元格复制该格缺失 model_id 清单到剪贴板，点厂商名跳转明细页筛选，点字段 chip 跳转图表工坊。
- **D30 价格性能象限图**：`scripts/viz_transform.py` 新增 `build_price_quadrant()`，以中位价格 × 中位 Elo 分割 4 象限（高性价比 / 低性价比 / 高端 / 低端）+ 线性回归线。前端在「性价比」页追加 4 象限散点图，点击点跳模型档案。
- **D30 模型生命周期甘特图**：`scripts/viz_transform.py` 新增 `build_lifecycle_gantt()`，按 release_date → knowledge_cutoff（缺则用今天兜底）渲染 Top 120 模型生命周期条。颜色按地缘（中国红/美国蓝/欧洲紫/其他灰）。前端在「时间演进」页追加甘特图，含 dataZoom 缩放 + 点击跳档案。
- **D30 4 个新缺口扫描角度**：`temp/d30_gap_scan4.py` 扫描 context_window_effective vs nominal 矛盾、license 填充率按厂商分布、模型代际命名规范（base/large/medium/mini 等）、多厂商合作记录归属（vendor 含 + / & / and / /）。
- **D30 跑分维度缺失扫描**：`temp/d30_bench_dim_scan.py` 扫描 HumanEval / BBH / MuSR / IFEval 4 个严重缺失维度（覆盖分别 19.4% / 10.2% / 0.2% / 0.6%），按厂商分组输出 168 个候选可补模型清单 `temp/d30_top5_filter.py`。
- **D30 arena_elo 来源去集中化**：`temp/d30_arena_add_lmarena.py` 为 170 个有 arena_elo 数据的模型在 `meta.source_urls` 数组追加 `https://lmarena.ai/leaderboard` 一手源（幂等，已含则跳过），缓解 datalearner.com 占 93.7% 的单点风险。
- **D29 数据缺口分析页**：`scripts/viz_transform.py` 新增 `build_gap_analysis()` 输出字段组填充率雷达 + 跑分覆盖热力图 + 字段缺口排行 + 无跑分模型清单。前端新增「数据缺口」页面。
- **D29 厂商碎片化检测视图**：`scripts/viz_transform.py` 新增 `build_vendor_fragmentation()` 输出大小写/空格/连字符变体合并建议 + 厂商气泡图。前端新增「厂商碎片」页面。
- **D29 模型档案抽屉**：`scripts/viz_transform.py` 新增 `build_model_details()` 输出每个模型的完整档案 + 同厂商兄弟 + 相似推荐。前端添加 sticky 全局筛选条 + 档案抽屉组件，支持厂商/定位/开源/价格/参数/日期/Elo/跑分 8 维筛选 + URL hash 状态分享。

### Changed（D28 累计，已结案）

- **厂商大小写归一**：72 条记录的 vendor 大小写 / 空格 / 连字符变体归一，249 → 233 厂商（D28 第十四批）。
- **score_type 归一**：134 种写法 → 126 种，189 条归一（D28 第十一批）。
- **Arena 子榜命名归一**：源数据 17+ 种子榜写法变体归一为 text/coding/math/webdev/vision/search/agent/gdpval（D28 收尾批）。
- **时效性判断标准**：老模型（release_date < 2024-01-01）永久标记「已定死」不参与过期检查；新模型按 collected_at 分级 fresh（< 6 月）/ 可重审（6-12 月）/ 需重审（> 12 月）。影响 135 条老模型 + 744 条新模型（D28 收尾批）。
- **发布日期异常清理**：9 条老模型（< 2024-01-01）标记「已定死」 + 5 条参数量声明修复。

### Fixed（D28 累计，已结案）

- 17 组主键撞车清零（WARN 33 → 16）。
- 13 条 WARN 处置完成（WARN 13 → 7，剩 7 条均为知情保留）。
- LiveCodeBench Pro 从 independent 段移回 arena_elo 段（独立段门禁要求 0-1/0-100 百分制，Elo 分 2887 越界）。
- positioning vs native_multimodal 自洽性修复 80 条。

### Fixed（D31 新增）

- **子榜区隔修复**：`scripts/viz_transform.py` `flatten_record` 的 `arena_elo_max` 主榜分逻辑修复。旧逻辑 `max(elos)` 会把 agent/coding/math 子榜分误当主榜分（GLM-5.2 agent 子榜 1524 来自 blog.csdn.net 非官方源，被显示为主榜分）。新逻辑：1) 优先 `is_primary=true`；2) 否则 sub_benchmark 归一为 `text`/`overall`/空 的；3) 都无则 `None`（避免子榜虚高）。影响 2 个模型（GLM-5.2 / GLM-5.1）失去主榜分，172/170 模型保持原值。新增 `_norm_sub_benchmark()` 辅助函数。

## [D28] - 2026-09-03

D28 整轮 17 批已完成、门禁首次清零（ERROR 0 / WARN 0）。累计修复 610 条记录、8 个 commit 已推送。详见 `docs/GAP_SCAN_REPORT_D28.md`。

## [D16-D27] - 2026-08-26 ~ 2026-09-02

D16-D27 各轮主要工作：跑分段受控枚举归一、字段一致性核查、潜在缺口排查、WARN 记录处置、新角度缺口扫描、分 commit 提交修复。详见各轮交接文档。
