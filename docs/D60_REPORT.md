# D60 报告（2026-11-14）

## 一、概览

- 主库：**1043 → 1048（+5）**，批次 `b354w1`。
- 门禁：**ERROR 0 / WARN 0**（全库 1048 条）。
- 体检：`r1=0 / r2=0`；硬错 `o1=10`、`c4=2`，与 D59 基线一致，无新增硬错。
- 采集范围：用户拍板 **P0+P1 五条**。
- 附带交付：`temp/d60/open_model_top5_20261114.md`（开源模型综合 / 编程前五查询报告）。

## 二、S0 发现

- **S0-a 差集**：OpenRouter 11-11 快照 469 → 11-14 快照 471，新增 10 条；剔除路由 / 服务档 / 免费档 / 已排除项后余 8 条候选。
- **S0-b 榜单全量反推（必做）**：`d39_fetch_arena_leaderboard.py` 抓到的 Arena 快照仍为 **2026-11-08**，与 D59 同一份，Arena 侧未更新；`arena_gap_reverse.py` 得 `real_gap 50 / naming_diff 130`（D59 为 52/129，少 2 条因 D59 新增 15 条已匹配）。**本轮 S0-b 无新增候选**。
- 榜单侧照出两条旧漏：`Inkling 2 Small`（rank 151，D59 只把 `:free` 档当服务档剔除，整条模型漏采）、`Qwen4-Plus`（rank 266，但 9-22 云栖官宣、截至 10-22 未开放，只能观察）。

## 三、S1 候选复核

`candidate_diff.py` 工具判定：NEW 2 / CHECK_VARIANT 4 / EXISTS 2；人工逐条复核后结论如下。

| # | 候选 | 厂商 | 发布日 | 工具判定 | 人工判定 | 优先级 |
|---|---|---|---|---|---|---|
| 1 | Qwen4-Max Preview | Alibaba | 2026-11-11 | NEW | 立独立行（预览版） | P0 |
| 2 | Gemini 4 Hydrogen | Google | 2026-11-12 | CHECK_VARIANT | 立独立行（同代并列档） | P0 |
| 3 | Ling 3.2 Flash | InclusionAI | 2026-11-06 | CHECK_VARIANT | 立独立行（3.2 新版本） | P1 |
| 4 | Inkling 2 Small | Thinking Machines | 2026-11-05 | CHECK_VARIANT | 立独立行（第二代 594B/17B） | P1 |
| 5 | ERNIE 5.5 Flash Preview | Baidu | 2026-11-11 | EXISTS（按名误判） | 立独立行（Base=预训练，Preview=后训练） | P1 |
| 6 | SWE-2 Flash | Cognition | 2026-11-04 | EXISTS（按名误判） | 同族变体待判 | P2（缓采） |
| 7 | GPT-6 Cyber | OpenAI | 2026-11-06 | CHECK_VARIANT | cyber 专化模型待判 | P2（缓采） |
| 8 | KT Mi:dm K 3.0 Pro | KT | 2026-11-05（OR 上架） | NEW | 新厂商是否主流待判 | P2（缓采） |

**明确排除**：Motif 3（已在库 2026-08-19，OR 11-02 只是上架滞后）、Particle-1（D59 用户拍板「边界项都不要」）、`:batch` / `:free` 服务档、Pareto 26.10 Preview（多 LLM composite/路由非模型）、Seedream 5.5 与 MiniMax H3-Image（图像生成类，库内实测 0 条纯图像生成模型）、Qwen4-Plus / Flash / 27B（未开放，只能观察）。

## 四、S2 采集结果（5 条）

| model_id | 发布日 | 关键规格 | access | 定价 |
|---|---|---|---|---|
| `alibaba:qwen-4-max-preview:base` | 2026-11-11 | 1M ctx / max_output 393,216；文本+图片+视频；思考默认开启，effort low/medium/xhigh | 闭源 API，仅 Token Plan；预览期 11-11 10:00–11-25 24:00 | 无按量价，六键 null |
| `google:gemini-4-hydrogen:base` | 2026-11-12 | 1M 输入 / 最高 1M 输出；AA high 51 / xhigh 54；Terminal-Bench 4.1 57.0% | 闭源 API | $1.50 / $7.50 USD |
| `inclusionai:ling-3.2-flash:base` | 2026-11-06 | 560B/25B MoE；1M ctx；原生图像+文本+视频输入 | API 已上线；权重未放出（HF 无仓） | $0.30 / $0.90（T1，媒体转述官方） |
| `thinking-machines:inkling-2-small:base` | 2026-11-05 | 594B/17B MoE；1M 训练上下文；text+image；variable effort | **开放权重 Apache-2.0**（HF 仓已上线）；Tinker/第三方 API；本地可部署 | $0.30 / $1.00，cached $0.03 USD |
| `baidu:ernie-5.5-flash-preview:base` | 2026-11-11 | 280B/14B MoE；1M ctx；>200 tokens/s | API 已上千帆；权重 11-25 前 Apache-2.0 | 官方 CNY 分时价，因库内 currency 必须 USD 且无汇率依据，六键 null、数值进 notes |

### 关键判定

1. **Qwen4-Max Preview**：官方 model id `qwen4-max-preview`，本库三段式按 Qwen 家族既有连字符归一为 `qwen-4-max-preview`。预览期只到 11-25，到期后需复查转正式版或下线。
2. **Gemini 4 Hydrogen**：官方原文明确与 Carbon / Argon 分工，Hydrogen 是快速执行档，不是 Argon 的变体；日期取 Google 官方 11-12（北京 11-13 上线）。
3. **Ling 3.2 Flash**：官方文档页元数据 11-05、官方团队 11-06 宣布，取 11-06；OR 11-13 才上架 `:free` 档，属上架滞后。权重尚未放出，`open_weights=false`，license 留 null，不照抄 3.1 的 MIT。
4. **Inkling 2 Small**：官方新闻页 11-05 说「intend to make weights available next week」；截至 11-14，HF `thinkingmachines/Inkling-2-Small` 已上线、license=apache-2.0 ⇒ 按开放权重记。上下文口径冲突：model card/新闻页 1M，Tinker 服务 64K/256K；标称记 1M，服务上限进 notes。
5. **ERNIE 5.5 Flash Preview**：S0 原记 11-13 是百度世界大会报道日；官方 release 页与媒体均记 11-11，按 11-11 修正。Base（11-05，预训练）与 Preview（11-11，后训练）分列两条，不合并。

## 五、S3 合并

- Dry run：`add_record=5`，无覆盖、无冲突。
- Apply：主库 1043 → 1048；`model_data_tool.py` 自动备份。
- 全库门禁：1048 条 / ERROR 0 / WARN 0。
- `candidate_diff` 复跑 5 条：**EXISTS 5 / NEW 0**；ERNIE 的 closest 因名称 token 全重合命中 `ernie-5.5-flash-base`，人工确认 Preview 独立行已在库。

## 六、S4 体检

- `qa_outliers.py`：27 项注册 + r1/r2/a6 跨记录 + v3 覆盖率 = 31 项。
- 汇总：`o1=10`、`c4=2`、`r1=0`、`r2=0`；其余项与 D59 基线同量级，无新增硬错。
- 报告：`temp/d60/d60_qa_outliers.md`。

## 七、S5 发布

- 批次台账：`b354w1` 已登记（356 → 357），`submitted_files` 5 个。
- 本轮新增 / 修改：`model_data_v2.jsonl`、`docs/batch_claim_ledger.jsonl`、`scripts/d60_s2_build.py`、`CHANGELOG.md`、`docs/D60_REPORT.md`、5 个 `incoming/models/b354w1__*.jsonl`。
- commit：`873cd85` 已创建（10 files / +384）。
- ⚠ **push 未完成**：本机 DNS 无法解析 `github.com`（系统 DNS / 223.5.5.5 / 8.8.8.8 均超时；`git push` 报 `Could not resolve host`）。`main` 当前领先 `origin/main`，待网络恢复后重推。

## 八、遗留与待复核

- **Ling 3.2 Flash**：权重许可 / 后价 / max output / 知识截止日待补；官方价目表未列 3.2，现价按 T1 媒体口径。
- **ERNIE 5.5 Flash Preview**：11-25 权重发布后需重采 `open_weights` / `license`；最大输出、知识截止待补；CNY 价未折 USD。
- **Qwen4-Max Preview**：参数量 / 架构、Token Plan 具体额度价待补；11-25 预览期结束后复查正式版。
- **Gemini 4 Hydrogen**：官方 API 文档的 max output / 模态 / 缓存价待复核（当前缓存价来自 OpenRouter）。
- **S0-b**：Arena 11-08 快照已补导入（329 条 / 112 条记录）；下轮仍需重新抓取，P2 三条（SWE-2 Flash / GPT-6 Cyber / KT Mi:dm K 3.0 Pro）未采。
- **D59 遗留**：`meituan:longcat-2.5` 发布日 null、`zhipu:glm-5.3-flashx-legal` 日期/权重口径、讯飞 Spark X2.6 定价、Anthropic release-notes 地区封锁复测、Hy4 GA 权重、Meta/Google 官方域可达性、丁类 4 条。

## 九、数据源修复（2026-11-14，补录，不新增模型）

**背景**：D60 排名附件把 `temp/d40_aa_models.json` 当作 AA 10-30 快照，并把主库 arena 说成 11-08；实际该 AA 文件是 09-14 基线副本（735 条 / 截止 09-07），主库 arena 主体是 09-02、09-25 少量，11-08 未导入。本轮只补数据，不改排名文件、不新增模型。

### 9.1 Arena 2026-11-08

- 原始：`temp/d39_arena_raw.json`（D60 S0-b 已覆盖为 11-08；text 420 / coding 415 / math 404；`meta=null`；日期取自 `temp/d60/arena_gap_raw.json` 的 `snapshot="2026年11月08日"`）。
- 导入：`scripts/d60_import_arena_elo.py --snapshot 2026-11-08 --apply`；新增 **329 条 / 112 条记录**；其中 12 条记录此前完全无 arena。
- 目标：MiMo-V2.6-Pro text 1480 #29 / coding 1538 #13 / math 1482 #35；MiMo-V2.6-Flash 1448 #85 / 1511 #57 / 1468 #58；Inkling 2 Small text 1412 #151 / coding 1486 #106（无 math）。
- 未覆盖：M3.1 / Hy4 / Ling 3.2 / Qwen4-Max / ERNIE 5.5 不在 11-08 三榜；Qwen4-Plus 是另一模型；Gemini 4 Hydrogen 不在榜。
- 备份：`backups/model_data_v2.pre-d60-arena-20261114-150949.jsonl`。

### 9.2 AA 2026-11-14

- 旧文件：`temp/d40_aa_models.json`（735 条 / 362 open / max releaseDate 2026-09-07；SHA256 `323C...BAAA`），与 `temp/d51_baseline/` 副本相同 ⇒ 是旧副本，不是 10-30 快照。
- 当前：`temp/d60/aa_models_20261114.json`（981 条；185 open true / 105 false / 691 null；113 有 II；max releaseDate 2026-11-12；页面标注 `AA Intelligence Index v5.0.1`）。
- 导入：`scripts/d60_import_aa.py --apply`；exact 匹配 329 条记录；新增 **261 条 0–1 单项分 / 31 条记录**；目标 MiMo Pro 9、MiMo Flash 9、M3.1 9、Hy4 GA 4、Inkling 2 10；Hy4 Preview 未匹配（AA 的 `tencent-hy4` 是 GA，Preview 未被收录）。
- 口径：只补 0–1 单项分，**不导入 II v5.0.1**（C-2 复合指数不导）；当前 II 只留原始快照。`scores` 新版字段映射见脚本 `BENCH_MAP`（17 键）；未映射的 `hle-diamond` / `critpt-v2-hard` / `frontiercode*` / `tau3-banking` / `livecodebench` / `healthbench*` 等暂不导入。
- 备份：`backups/model_data_v2.pre-d60-aa-20261114-151005.jsonl`。

### 9.3 验收与未补

- 全库 **1048 / ERROR 0 / WARN 0**；QA 报告 `temp/d60/qa_after_datafix.txt`，汇总与补前 `temp/d60/qa_baseline_before_datafix.txt` 完全一致（`o1=10 / c4=2 / r1=0 / r2=0 / b2=10`），无新增硬错。
- 主库 `benchmarks.independent` 总条数 2458；`benchmarks.arena_elo` 总条数 1069；arena 日期新增 `2026-11-08`（329 条）。
- **未补（源覆盖问题，不是脚本可补）**：M3.1 / Hy4 Preview 无 Arena；Hy4 Preview 无 AA；致知 logic 无 MiMo/Hy4；致知 code_v3 无合成分（D58 不写主库）；galbands/atmeplz/arenaofbias 为 T3 / `in_main=false`；OpenCompass/epoch 不覆盖 Xiaomi/Tencent/M3.1。
- 排名文件 `temp/d60/open model top5 20261114.md` **未修改、未重算**（用户明确“不用再出榜单”）；数据源更正见 `temp/d60/data_source_correction_20261114.md`。

## 十、后续补录：Hy4 flash（2026-11-16，b355w1）

**触发**：用户 2026-11-16 看到腾讯混元 Hy4 flash 发布后要求“补”。

- 记录：`tencent:hunyuan-hy4-flash:base`；`full_name=Tencent Hy4 flash`；`release_date=2026-11-16`；`positioning=中端/多模态/工具调用增强/推理增强`。
- 规格：224B 总参（含 64B Engram）/12B 激活；1M 上下文、最大输入 960K、最大输出 64K；hybrid attention + LatentMoE + Engram；KV cache 为 Hy3 的 1/24、Hy4 的 1/6；解码 >150 tok/s。
- 价格：USD `$0.070 / $0.281 / $0.003`（input/output/cached）；人民币刊例价 `¥0.5 / ¥2 / ¥0.02` 入 `pricing.notes`；11-30 前 TokenHub 5 折、WorkBuddy 免费。
- 开源：`open_weights=false`、`license=null`、`local_deployment=false`；官方明确“计划开源权重”，但未给日期，不照抄 Hy4 preview 的 Apache-2.0。
- 评测：官方 WorkIndex 8 套 + 7 个公开 Agent 基准名称；正文未给完整数值，`benchmarks` 三数组留空；第三方 TB4.0 19.2 未入 `independent`。
- 验收：主库 **1048 → 1049**；门禁 **1049 / ERROR 0 / WARN 0**；QA `o1=10 / c4=2 / r1=r2=0 / b2=10`，`a4a=52`（+1，新记录按保守口径将 `output.image` 留 null，非硬错），`a7` 经 `version=4-flash` 归零。
- 备份：`backups/model_data_v2.pre-hy4flash-20261116-230244.jsonl`（1048 条，无目标记录）。
- 批次：`b355w1` 已登记（357 → 358），`submitted_files` 1 个；incoming `incoming/models/b355w1__tencent__hunyuan-hy4-flash__base.jsonl`。
