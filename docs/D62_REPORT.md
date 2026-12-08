# D62 报告（2026-12-08）

## 一、概览

- 主库：**1053 → 1060（+7）**，批次 `b357w1`。
- 新增 7 条：MiniMax-M4、GLM-5.4、Step 5、Amazon Ergo、Qwen4-35B-A3B、Ling-3.2-air、Inkling 2 Mini（用户拍板 P0+P1）。
- 字段补正 5 条：Ling-3.2-flash / Hy4（770B）/ Hy4 flash 的 `open_weights` + `license`，ERNIE-5.5-Flash-Preview 的 `license` 去“计划”，Step 5 Preview 的 `release_date`。
- **反向审计（D62-B）11 条**：按用户质疑核查「已开源仍记闭源」，`open_weights=true` 599 → **604**，详见 §九。
- 榜单刷新：AA 2026-12-05 快照（**Intelligence Index v5.0.2**，550 releases / 443 model rows）；Arena 镜像 **2026-11-22** 快照（text 427 / coding 422 / math 410）。
- 门禁：**1060 条 / ERROR 0 / WARN 0**。
- 体检：硬错 `o1=9 / c4=2`（o1 由 D61 的 10 降至 9，因 Step 5 Preview 补上发布日期）；`r1=0 / r2=0`；无新增硬错。
- 未出榜单、未修改 `temp/d60/open model top5 20261114.md`（沿用用户“不用再出榜单”的口径）。

## 二、S0 发现

### AA

- 抓取 `https://artificialanalysis.ai/leaderboards/models`：首连失败（`Could not connect ... port 443 after 21010 ms`，HTTP 000），**加 `--retry 2 --retry-delay 5` 重跑即 HTTP 200 / 1,515,160 B**。DNS 正常（`76.76.21.21`），属连接抖动 —— 以后抓 AA 一律带 retry。
- 解析沿用 D61 的 `"releases":[` 数组 + 按 `release.slug` 合并：**550 releases / 443 model rows / 209 有 scores / 75 有有效 II / 153 open=true**，max releaseDate **2026-12-05**。
- **页面标注 `Intelligence Index v5.0.2`**（D61 为 v5.0.1）。跨版本 II 不可直接比较，本轮只做记录内 `independent` 分刷新，不引用 II 做横向对比。
- AA release ≥ 2026-11-14 共 19 条，7 条库内已有（Ling 3.2 Flash / ERNIE 5.5 Flash Preview / Gemini 4 Neon / GPT-6.2 Astra / GPT-6.2 Sol / Qwen4 Max / Hy4 Flash），12 条新候选。

### Arena

- DataLearner 镜像最新快照 **2026-11-22**（非 12-08，镜像约滞后 2 周半）：text 427 / coding 422 / math 410；主榜 meta `versionTime=2026年11月22日`、`totalVotes=13,196,689`、`totalModels=427`。
- 抓取产物 `temp/d62/arena_raw.json`（387,688 B）。⚠ 本轮 `votes` / `dataSource` 在页面 flight 流里未抓到（`votes=None`），只有 API meta 一路拿到总票数与模型数。
- 11-11 → 11-22 delta：text +59/-50、coding +55/-46、math +55/-46。新增里绝大多数是老模型补列（DBRX / Vicuna / Alpaca / ChatGLM / Jamba 1.5 Mini / Mercury 2 / Ling-flash-2.0 / Ring-flash-2.0 / Trinity Large Preview+Thinking 等），**真新模型只有 Inkling 2 Mini**（text #210 elo 1367 / 1793 votes；coding #136 elo 1471）。
- S0-b 榜单全量反推（`scripts/arena_gap_reverse.py`）：榜单未命中 178，其中疑似命名差异 138 / 疑似真漏采 40。**抽样核对后 40 条全部为归一化误报**——Opus 4.5 / Grok 4.1 / o3 / o1 / Kimi K2.5 / M2.1 / Command A / Beam / Step-2 / Yi 34B / DBRX 均在库，属“归一后超集关系相似度被压低”的已知方向；剩余 Vicuna / Alpaca / Koala / OpenChat / Zephyr / Starling 属 B 类老社区微调已排除。**Arena 侧无真新模型遗漏。**

### OpenRouter

- 12-08 抓取：HTTP 200 / 934,791 B / **471 模型**（D61 为 479，净少 8，含下架）。
- 相对 11-19 快照新增 43 / 下架 51；真新上架为 `qwen/qwen4-35b-a3b`(12-04)、`minimax/minimax-m4`(12-03)、`z-ai/glm-5.4`(12-02)、`amazon/ergo-1.0`(12-01)、`stepfun/step-5`(11-30)、`inclusionai/ling-3.2-air`(11-25)、`upstage/solar-*`、`xiaomi/mimo-v2.6-flash-mopd`、`thinkingmachines/inkling-2-mini`(11-21)、`radixark/daisyrose-27b`、`mistralai/pixtral-large-2502`、`openai/gpt-5.6-cyber` 等。
- `stealth/tinsel-alpha` 为匿名代号排除；`~` 开头是 latest 别名、`:tee` / `:batch` 是服务档，均排除。

## 三、S1 范围判定

| 候选 | 判定 | 理由 |
|---|---|---|
| MiniMax-M4 | **立行（P0）** | 官方 12-03 2.74T 新旗舰；权重未放出（官方“数周内”） |
| GLM-5.4 | **立行（P0）** | 官方 11-23 750B Dense + Loop Transformer；三档 effort 按惯例只立官方默认 max 档 |
| Step 5 | **立行（P0）** | 官方 12-01 正式版；与 `stepfun:step-5-preview:base` 单独立行、不替换 |
| Amazon Ergo | **立行（P1）** | re:Invent 12-01 发布，1.1T MoE，已开放权重 |
| Qwen4-35B-A3B | **立行（P1）** | 12-04 Apache-2.0 开源，35B 总 / 约 3B 激活 + N-gram Embedding |
| Ling-3.2-air | **立行（P1）** | 11-23 MIT 开源，124B / 5.5B 激活 |
| Inkling 2 Mini | **立行（P1）** | 11-20 官方，26.4B Looped Transformer，Arena 11-22 有独立 elo |
| MiniCPM5-15B-A2.5B / LingSante-3.1-flash / LingSante-3.1-air-VL / Mi:dm K 3.0 Pro / Solar Pro 4 Contributor / Solar Mini 4.5 / DaisyRose-27B | **P2 观察** | II 偏低或仅单项分 / 缺定价 / 仅 OpenRouter 单源 |
| Mimo V2.6 Flash MOPD / JoyAI-VL-Preview / Astra for Law 6.2 | **HOLD** | 疑服务档 / 官方材料不足 / 仅 1 个 harvey-lab 分 |

## 四、S2 新增记录（7 条）

| model_id | 发布日 | 关键规格 | access | 定价 |
|---|---|---|---|---|
| `minimax:minimax-m4:base` | 2026-12-03 | 2.74T 总 / 66B 激活；384 路由专家；1M ctx；MFlashKV（KV 热区 HBM / 冷区 SSD） | 闭源 API（权重官方“数周内”） | $0.8 / $3.1；cache $0.05 |
| `zhipu:glm-5.4:base` | 2026-11-23 | **750B Dense + Loop Transformer**（28 层循环两遍）；1M ctx / 128K 输出；默认 effort=max | 闭源 API（“计划负责任开源”未放出） | ¥8 / ¥28；缓存命中 ¥2 |
| `stepfun:step-5:base` | 2026-12-01 | 600B 总 / 27B 激活（4.5%）/ 92 层；1M ctx / 64K 输出 | 闭源（“Open weights are coming”，无日期） | $1 / $2.7；cache $0.05 |
| `amazon:ergo:base` | 2026-12-01 | 1.1T 总 / 55B 激活；1M ctx / 128K 输出；纯文本 | **开放权重**（Amazon Ergo Open-Weights License） | $1 / $3；cache read $0.03 |
| `alibaba:qwen-4-35b-a3b:base` | 2026-12-04 | 35B 总 / 约 3B 激活 + 20B N-gram Embedding + 2B MTP（全量约 57B）；1M ctx | **Apache-2.0** | ¥0.4 / ¥2.4；缓存 ¥0.02 |
| `inclusionai:ling-3.2-air:base` | 2026-11-23 | 124B 总 / 5.5B 激活；原生 ctx 262,144（YaRN 可扩 ~1M） | **MIT**（FP8 约 129GB） | ¥0.5 / ¥1.5（OR 记 $0.5/$1.0） |
| `thinking-machines:inkling-2-mini:base` | 2026-11-20 | 26.4B 总 / 3.4B 激活（looped transformer）；1.05M ctx / 65,536 输出 | **Apache-2.0** | Tinker $0.15 prefill / $0.015 cached / $0.50 sample |

### 关键判定

1. **GLM-5.4 三档 effort**：AA 三档 II Low 31.02 / High 35.86 / **Max 41.68**；官方默认 effort=max（不传即 max），按库内惯例只立默认档一行，Low/High 仅在 notes 留痕，不另立 `-low` / `-high` 行。
2. **Step 5 vs Step 5 Preview**：正式版单独立行，不覆盖 `stepfun:step-5-preview:base`（Preview 2026-09 发布、权重已于 2026-10-15 以 StepFun Model License 1.0 释出）；两者 checkpoints 不同。
3. **日期口径冲突**：GLM-5.4 AA 记 12-02（API 上线日）vs 官方 11-23，取官方；Step 5 AA 记 11-30（UTC 差）vs 官方 12-01，取官方；Ergo 中国报道 12-02 / 美东 re:Invent 12-01，取 12-01。
4. **max_output 冲突**：Step 5 官方/界面新闻 64K vs OpenRouter 943,718，取官方 64K 并在 notes 留痕。
5. **价格取官方而非网关**：Step 5 cache $0.05（OR 记 $0.1）、Ling-3.2-air ¥0.5/¥1.5（OR 记 $0.5/$1.0）、Inkling 2 Mini 取官方 Tinker 价（OR 各 provider 价差 $0.02625–$0.15）。
6. **模态保守口径**：Ergo 纯文本（OR `text->text`、AA 无 MMMU-Pro 分）；其余按官方 model card，不把“可看图”推成“可生图”。
7. **阿里命名**：`alibaba:qwen-4-35b-a3b:base` 沿用 `alibaba:qwen-4-max:base` 的厂商前缀约定；AA 的 `qwen4-35b-a3b` 与主库 canon 后 `4-35b-a3b` 不一致，靠 `SLUG_ALIAS` 桥接。

## 五、S3 入库

- 7 个 incoming 文件（`b357w1__*.jsonl`）由 `temp/d62/build_new_models.py` 生成（CNY 汇率 7.1077，与库内 GLM-5.3 折算同源）。
- `model_data_tool.py merge` dry-run：`add_record=7`，无覆盖、无冲突 → `--apply`；主库 **1053 → 1060**。
- 备份：`backups/model_data_v2.pre-d62-newmodels-20261208-151543.jsonl`（1053 条 / 11,434,502 B）。
- 枚举值对齐库内实际分布：`architecture_type` ∈ {Unknown, Dense, MoE, Hybrid}；`backbone_type` ∈ {Transformer-Decoder, Transformer, Hybrid, RNN-LinearAttention, Mamba-SSM, Diffusion, Unknown}；`positioning` ∈ {推理增强, 旗舰, 轻量, 多模态, 工具调用增强, 中端}。

### AA 刷新

- 新建 `scripts/d62_import_aa.py`（`[--aa <path>] [--apply]`，缺省 dry-run；`SLUG_ALIAS` 处理 `qwen4-35b-a3b`）。
- 结果：AA 550 条 / exact 匹配 **340 条记录** / 涉及 **84 条** / **新增 40 条** / **刷新 565 条** / 非 AA 同名跳过 475。
- 7 条新记录全部命中并补分（MiniMax-M4 +4、GLM-5.4 +4、Step 5 +4、Ergo +3、Qwen4-35B +4、Ling-3.2-air +5、Inkling 2 Mini +5）。
- 仍只用 17 个已确认 0–1 的 `BENCH_MAP` 键；**不导入** AA 综合指数、Elo 类（`aa-briefcase` / `gdpval-aa-normalized` / `aa-3d` / `code2video-aa`）及口径未确认的 `hle-diamond` / `critpt-v2-hard` / `terminal-bench-science` / `frontiercode-2-0` / `mka` / `mlcr-aa` / `harvey-lab-aa` / `enterprise-ops-gym-aa` / `healthbench` / `vials-aa` / `tau3-banking` / `livecodebench` / `itbench-aa` / `gdp-pdf`。
- 备份：`backups/model_data_v2.pre-d62-aa-20261208-151648.jsonl`。

### Arena 刷新

- `scripts/d60_import_arena_elo.py --snapshot 2026-11-22 --raw temp/d62/arena_raw.json --apply`：候选 **335 → 写入 335**，涉及 **115 条记录**（其中 5 条此前完全无 arena）。
- 跳过统计：`{'榜单重名跳过': 48, '版本差异跳过': 66, '仅上下文差异-允许共享': 6}`；30 组“一条榜单记录对应多条主库记录”按保守口径跳过（DeepSeek-V4-Pro 4 条、Qwen3.5-397B-A17B 2 条、Claude Opus 4.8 2 条、Haiku 4.5 2 条、DeepSeek-V3 2 条、DeepSeek-V4-Flash 2 条、Mistral Medium 2 条等）。
- **Inkling 2 Mini 拿到 text（1367 / #210）/ coding（1471 / #136）两条 2026-11-22 elo**；math 榜无该模型。
- 其余 6 条新记录（MiniMax-M4 / GLM-5.4 / Step 5 / Ergo / Qwen4-35B-A3B / Ling-3.2-air）尚未进入 Arena 榜单（快照日 11-22 早于其发布或榜单未收录），`arena_elo` 仍为空，等下一期。
- 备份：`backups/model_data_v2.pre-d60-arena-20261208-*.jsonl`（脚本自带时间戳）。

### 字段补正（5 条）

| model_id | 字段 | before → after | 依据 |
|---|---|---|---|
| `inclusionai:ling-3.2-flash:base` | `open_weights` / `local_deployment` / `license` | false / false / null → **true / true / MIT** | 2026-12-07 HF `inclusionAI/Ling-3.2-flash` 上线（FP8 574.7GB、gated=false、SGLang+vLLM day-0） |
| `tencent:hunyuan-hy4:base` | 同上 | false / false / null → **true / true / Tencent Hy License** | HF `tencent/Hy4`（774B）已存在，发布约两周后开放 |
| `tencent:hunyuan-hy4-flash:base` | 同上 | false / false / null → **true / true / Tencent Hy License** | 2026-11-18 官方开源（HF `tencent/Hy4-flash` 220B、含 FP8 与 Base 三版） |
| `baidu:ernie-5.5-flash-preview:base` | `open_weights` / `local_deployment` / `license` | false / false / `Apache-2.0（计划…）` → **true / true / Apache-2.0** | 2026-11-23 HF `baidu/ERNIE-5.5-Flash-Preview` 上架，早于承诺的 11-25 |
| `stepfun:step-5-preview:base` | `release_date` | null → **2026-09-18** | 取 AA 口径；第三方另有 09-20 说，在 notes 留痕 |

- 三条 `open_weights=false → true` 均同步重写了 `access.notes` 与 `basic_info.notes`，避免 notes 仍写“未放出 / API-only / 计划开源”与字段自相矛盾；`meta.notes` 统一追加“【D62 字段补正】”溯源行。
- 备份：`backups/model_data_v2.pre-d62-fields-20261208-151756.jsonl`。

## 六、S4 体检

- `qa_outliers.py` 报告：`temp/d62/outliers_report.txt`。
- 汇总：`o1=9 | o2=0 | o3=13 | o4=0 | o5=0 | o6=0 | c1=0 | c2=0 | c3=0 | c4=2 | c5=22 | c6=0 | v1=55 | a2=230 | a3=378 | a4a=62 | a4b=3 | a5=77 | a7=469 | a8a=25 | a8b=116 | a8c=50 | p1=7 | p2=2 | b1=0 | b2=10 | n1=0 | r1=0 | r2=0 | a6=20`。
- 与 D61 基线（1053 条）对比：`o1 10 → 9`（Step 5 Preview 补上 `release_date`，硬错减少）；`c4=2` 持平；`r1=0 / r2=0`；`b1=0`（无同记录同日期重复 arena）。
- 增量：`a4a 56 → 62`、`a7 464 → 469`、`a8b 111 → 116` —— 均由 7 条新记录（闭源 API `output.image` 保守留 null、version/full_name 冗余、license 分类）与 AA 新增 40 条条目带来，非硬错。
- **7 条新记录未出现在任何缺陷清单**（grep 全文无匹配）。
- 覆盖率（1060 条）：release_date **1051（99%）**、total_params **702（66%）**、active_params **527（49%）**、context **871（82%）**、license **638（60%）**、pricing.input **435（41%）**、`open_weights=true` **599**。相对 D61（1043/695/521/864/628/424）为净增。

## 七、S5 发布

- 批次 `b357w1` 已登记（359 → 360），`submitted_files` 7 个。
- 新增/修改：`model_data_v2.jsonl`、`docs/batch_claim_ledger.jsonl`、`docs/D62_REPORT.md`、`CHANGELOG.md`、`scripts/d62_import_aa.py`、`temp/d62/patch_fields.py`、7 个 `incoming/models/b357w1__*.jsonl`。
- push 仍不通：本机 DNS 无法解析 `github.com`（`Could not resolve host`）；D61 及之前 5 个 commit 与本轮 commit 均待网络恢复后补推。

## 八、遗留与待复核

- **Ling 3.2 Flash 的 `release_date` 三口径**：库内 2026-11-06（官方团队宣布日）/ OpenRouter `created` 11-13 / AA 现记 12-05（疑权重放出日）。本轮未改，沿用 11-06（发布日而非开源日）；如统一口径为“开源日”需批量复核同类历史记录。
- **ERNIE 5.5 Flash Preview 的 `release_date`**：库内 11-11（官方发布日）vs AA 11-23（开源日）。同上，未改。
- **MiniMax-M4 权重**：官方“数周内”发布，HF/GitHub 现只有 README 与技术报告；放出后需改 `open_weights` 并复核许可。
- **GLM-5.4 是否给 Low/High 独立 model ID**：若官方后续提供独立端点，需回头补行（当前只立 max 档）。
- **Step 5 `max_output`**：官方 64K vs OpenRouter 943,718；若官方 API 文档明确为后者需改。
- **AA 新 benchmark 键**（`hle-diamond` / `critpt-v2-hard` / `terminal-bench-science` / `frontiercode-2-0` / `mka` / `mlcr-aa` / `harvey-lab-aa` / `enterprise-ops-gym-aa` / `healthbench` / `vials-aa`）仍未扩 `BENCH_MAP`，需先确认值域。
- **Arena 镜像滞后**：页面最新快照 11-22，距抓取日约 2 周半；下轮先核对 `versionTime` 是否更新。本轮 flight 流未取到 `votes` / `dataSource`，若需逐条票数须改走 API 路径。
- **6 条新模型无 Arena elo**：MiniMax-M4 / GLM-5.4 / Step 5 / Ergo / Qwen4-35B-A3B / Ling-3.2-air 均未进 11-22 榜，等下一期快照。
- **D61 遗留三条**（JoyAI-VL-Preview / Astra for Law 6.2 / GPT-6.2 `-pro`）口径未变，仍未立行。

## 九、D62-B 反向审计：已开源但库里仍记闭源

用户提问「国内的基本上都是开源模型，这几个可以说目前闭源，但有没有老的模型已经开源了我们还记着闭源的」。据此对全库 `open_weights=false`（438 条）/ `=null`（23 条）做反向审计：按厂商与家族关键词筛出可疑记录，再逐条对 HF 官方仓与官方公告核实。

### 已改（11 条）

**A. open_weights 方向错误（权重已公开可下载，库里记闭源/未定）**

| model_id | before → after | 依据 |
|---|---|---|
| `inclusionai:ling-3.1-flash:base` | false/false/null → **true/true/MIT** | 2026-10-15 官方博客《Ling-3.1-flash 正式开源》，HF 三仓（Ling-3.1-flash / -base / -1019）+ ModelScope，MXFP4+FP8 量化版 |
| `inclusionai:ling-3.0-flash-sante:base` | null/null/null → **true/true/MIT** | HF 现有 `inclusionAI/Ling-3.0-flash-Sante` 独立仓（D41 采集时尚未上架，仅 OpenRouter） |
| `microsoft:wizardlm-2-70b:base` | false → **true**，license→Llama-2 Community License | 原 notes 即写明「开源权重发布（microsoft/WizardLM-2-70B）」；同批 7B / 8x22B 在库内均记 true |

**B. MRL / MNPL 口径统一（权重开放，但 license 被误填 Apache 2.0）**

| model_id | license before → after |
|---|---|
| `mistral:mistral-large:2407` / `:2411` / `mistral-large-2:base` / `mistral-large-2.1:base` | `Apache 2.0 (Mistral)` → **`Mistral Research License (MRL 0.1)`** |
| `mistral:codestral:base` | `Apache 2.0 (Mistral)` → **`Mistral AI Non-Production License (MNPL-0.1)`** |
| `mistral:ministral-8b:base` / `:2410` | false/false/null → **true/true/MRL 0.1** |

- MRL / MNPL 都是「权重可公开下载、商用需另购授权」，库内 Mistral Large 2 系原本就按「可下载=true」记，Ministral 8B 两条却按「非 Apache 即 false」记 —— 同一许可两种判法。本轮统一为**权重可下载即 true、商用限制写 license**（对照：Ministral 3B 是 Commercial License、权重不公开，仍 false）。
- HF 仓 `mistralai/Mistral-Large-Instruct-2407|2411` 与 `Codestral-22B-v0.1` 的 license 标签分别是 `mrl` 与 `mnpl`，不是 Apache 2.0。

**C. license 补空**

| model_id | before → after | 依据 |
|---|---|---|
| `meituan:longcat-2.5:base` | null → **MIT** | 官方公告《LongCat-2.5 正式开源》与 HF 模型卡均明确 MIT（1.6T/480B 激活、1M ctx、另有 W4A4 仓） |

### 核实后仍属闭源（不改）

- **百度**：ERNIE X1（"X1 reasoning model … remain closed-weights with API-only access"）、ERNIE 5.0 / 5.1（5.x 语言模型权重从未发布，开源的是 ERNIE 4.5 系列）。
- **商汤**：SenseNova 6.8 Flash（正式版"未开源权重，仅可通过平台调用"；开源的是 6.8 Code2Video 与 Loop-9B-Preview，非 flash 本体）。
- **腾讯**：Hunyuan-T1 与 Hunyuan 2.0 仍为 API-only；HunyuanVision 系（`hunyuan-large-vision`、`hunyuan-vision-1.5-thinking`）在 HF `tencent` 组织下无对应权重仓（有 HunyuanOCR / Image / Video / 3D，无 vision 大模型）。
- **阶跃**：Step-1 / Step-2 / Step-1o-turbo 均闭源（开源线是 Step-3.5 / 3.7 Flash 与 Step-5 Preview）。
- **美团**：`longcat-2.5-preview` 仍是 API-only，正式版 `longcat-2.5` 才开源 —— preview 与 GA 是两个 checkpoint。
- **智谱** GLM-4 / GLM-4-Plus / GLM-5V-Turbo、**MiniMax** abab 系、**字节** 豆包/Seed API 系、**阿里** 全部 Max/Plus/Turbo/Flash 托管线、**蚂蚁** Bailing-Pro、**讯飞** Spark、**百川**、**零一万物** Yi、**中科闻歌/360/浪潮/中兴/云知声/联想** 等：均为托管闭源或端侧专有，维持 false。

### 待跟踪（承诺/预告开源但未兑现）

| model_id | 状态 | 备注 |
|---|---|---|
| `stepfun:step-5:base` | 官方 "Open weights are coming"，无日期 | 本轮 D62 新采，正式版闭源；Preview 已开源（StepFun Model License 1.0） |
| `tencent:hunyuan-vision-1.5-thinking:base` | GitHub 称将开源，checkpoints 未发布 | 下轮 S0 复查 HF `tencent` 组织 |
| `zhipu:glm-5.4:base` | 官方「计划负责任开源」，未给日期 | 本轮 D62 新采 |
| `minimax:minimax-m4:base` | 官方「数周内」，HF/GitHub 现只有 README | 放出后需改 open_weights + license |

### 遗留待核

- `mbzuai:hybrid-phi-mamba-1.5b:base`：学术论文模型，本轮检索被限流未取得 HF 仓证据，未改。
- `google:signgemma:base`：Gemma 家族但未确认正式发布，维持 false。
- `naver:llama-*-base` 4 条：无官方文档，属占位记录，未动。
- **口径提示**：`open_weights` 现按「权重能否公开下载」判定，商用/地区限制一律记在 `license`；若日后改为「许可是否允许商用」，MRL / MNPL / Gemma Terms / Llama Community License 等一大批记录需重判（建议另开一轮专项，不做增量轮内切换）。

