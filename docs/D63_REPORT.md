# D63 报告（2026-12-17）

## 一、概览

- 主库：**1060 → 1068（+8）**，批次 `b358w1`。
- 新增 8 条（用户拍板「采 P0+P1，边界项不要」）：GPT-6.3 Astra、Muse Ember 1.1、DeepSeek-V4.1-Flash-1214（P0）；MAI Code 2、MAI Code 2.1、Nex N3-Flash-Preview、Nanbeige4.3-3B、Solar Mini 4.5（P1）。
- 榜单：**AA 页面改版**（`initialModels` 单层数组，299 条），新解析器解析后导入：exact 匹配 122 条记录 / 涉及 86 条 / **新增 19 条 / 刷新 579 条**；**Arena（DataLearner 镜像）仍是 2026-11-22 快照，本轮不导入**。
- 门禁：**1068 条 / ERROR 0 / WARN 0**。
- 体检：硬错 `o1=9 / c4=2` 持平，`r1=0 / r2=0`，无新增硬错；新增疑点全部来自 8 条新记录（a7 ×8 等，均为口径差/知情保留）。
- 数据问题补全（承接用户「把数据问题补一下」）：8 条新模型补齐 AA 单项分；更正上一轮口误（`deepseek:deepseek-v4.1-flash:1017` 实际 `open_weights=true` / MIT，不是 null）。
- 未出榜单。

## 二、S0 发现

### AA

- 页面再次改版：D61/D62 的 `"releases":[` 数组与 `releaseDate` 字段均消失，只剩一个 **`"initialModels":[` 数组**（299 条模型行：294 有 scores / 139 有效 II / 180 open），仍是 **Intelligence Index v5.0.2**。旧 D62 解析器对 D63 页面返回 0；新解析器 `temp/d63/aa_parse.py`，产物 `temp/d63/aa_models.json`（313,484 B）。
- 新模型全部 `releaseDate=null`（改版后不再提供）。
- 相对 D62（550 releases）新 slug 8 个：`gpt-6-3-astra`（Low 43.24 / Medium 57.24 / High 61.05 / Xhigh 62.17 / **Max 64.03** / Persistent 62.96）、`mai-code-2`、`mai-code-2-1`（均无 scores）、`muse-ember-1-1`（II 40.76）、`nanbeige4-3-3b`（II 14.89，open）、`nex-n3-flash-preview`（II 30.32）、`reflection-beam-2-0-pre-rl-checkpoint`（II 31.42，边界项未采）、`solar-mini-4-5`（II 24.45）。

### Arena（DataLearner 镜像）

- 仍为 **2026-11-22 快照**（text 427 / coding 422 / math 410），与 D62 逐行几乎一致，仅大小写（`(xHigh)`→`(xhigh)`）与新增 `orgCode` 字段差异 ⇒ **本轮不导入 Arena**。

### OpenRouter

- 12-17 抓取：**472 模型**（D62 471；+16/−15）。
- 真新模型 3 个：`openai/gpt-6.3-astra`(12-11)、`meta/muse-ember-1.1`(12-08)、`deepseek/deepseek-v4.1-flash-1214`(12-14)；其余新增为 `lyria-4`（音乐）/`gemini-nano-banana-3`（图像）/`juice-1`/`scaledown/toolcall-fast:free` 等非对话模型与 `:batch`/`:tee`/`:free` 变体。
- 下架 15 个，含 `tencent/hy4-preview`、`tencent/hy3`、`openai/o3`、`openai/gpt-5-pro`、`stealth/tinsel-alpha` 等。

## 三、S1 范围判定

| 候选 | 判定 | 理由 |
|---|---|---|
| GPT-6.3 Astra | **立行（P0）** | OpenAI 12-11 官方发布，1.05M ctx，闭源 API |
| Muse Ember 1.1 | **立行（P0）** | Meta 12-08 发布，较 1.0 降价 30%，闭源 |
| DeepSeek-V4.1-Flash-1214 | **立行（P0）** | DeepSeek 12-14 更新，**MIT 开源**（HF 同日建仓） |
| MAI Code 2 | **立行（P1）** | 微软 11-17 发布，2800B/77B MoE，GitHub Copilot 提供 |
| MAI Code 2.1 | **立行（P1）** | 微软 12-10 更新，Coding Agent Index 53（+14） |
| Nex N3-Flash-Preview | **立行（P1）** | 上海创智学院（SII）12-12 发布，266B/13B MoE |
| Nanbeige4.3-3B | **立行（P1）** | 12-08 HF 开源，Apache-2.0，3B looped transformer |
| Solar Mini 4.5 | **立行（P1）** | Upstage 12-03 正式版，34B/3B MoE，闭源 |
| Google Lyria 4 / Nano Banana 3 / MagicPath Juice 1 / ScaleDown Toolcall-Fast / Reflection Beam 2.0 | **边界项，不采** | 音乐 / 图像 / 设计 / 工具调用约束模型，非对话模型或非主榜模型（用户「边界项不要」） |

## 四、S2 新增记录（8 条）

| model_id | 发布日 | 关键规格 | access | 定价 |
|---|---|---|---|---|
| `openai:gpt-6.3-astra:base` | 2026-12-11 | 1.05M ctx / 128K 输出；cutoff 2026-05-18；text+image+audio+video+pdf | 闭源 API | $8 / $40；cached $0.40；cache_write $10；batch $4/$20；长上下文阈值 272,000 |
| `meta:muse-ember-1.1:base` | 2026-12-08 | 1,048,576 ctx / 524,288 输出；六档 effort（默认 max）；text/image/audio/video/pdf | 闭源 | $0.07 / $0.35；cached $0.002（T3，promo 12-08~12-15 免费） |
| `deepseek:deepseek-v4.1-flash:1214` | 2026-12-14 | 552B 总 / 16B 激活 MoE；1,048,576 ctx / 393,216 输出；vision_config | **开放权重 MIT**（HF） | $0.3 / $1.2；cached $0.006（PEAK，OFF-PEAK 半价） |
| `microsoft:mai-code-2:base` | 2026-11-17 | 2800B 总 / 77B 激活 MoE；1.05M ctx / 128K 输出；cutoff 2026-08；五档 effort | 闭源（GitHub Copilot） | list $1 / $5，cached $0.05；促销 $0.5/$2.5 至 2027-05-17 |
| `microsoft:mai-code-2.1:base` | 2026-12-10 | 922,000 ctx（AA）；其余 Unknown/null；reasoning true | 闭源（未 rollout，api=null） | 无公开定价 |
| `nex-agi:nex-n3-flash-preview:base` | 2026-12-12 | 266B 总 / 13B 激活 MoE；1,048,576 ctx | 闭源（权重未公布；基座 N3-266B-Base 为 Apache-2.0） | 无公开定价 |
| `nanbeige-llm-lab:nanbeige4.3-3b:base` | 2026-12-08（HF 建仓日） | 3B non-embedding（safetensors 4.17B）；22 层 looped transformer；524,288 ctx / 131,072 输出 | **Apache-2.0**（HF） | 无公开定价 |
| `upstage:solar-mini-4.5:base` | 2026-12-03（Preview 11-23） | 34B 总 / 3B 激活 MoE；524,288 ctx / 131,072 输出；cutoff 2026-08 | 闭源 API + On-premises | $0.10 / $0.40；cached $0.01；促销 $0.03/$0.12 至 2027-01-06 |

### 关键判定

1. **GPT-6.3 Astra 六档 effort**：AA 六档 II Low 43.24 / Medium 57.24 / High 61.05 / Xhigh 62.17 / **Max 64.03** / Persistent 62.96 —— 只取 Max 档，其余进 notes；另有 persistent reasoning beta（最长 24h）。
2. **DeepSeek-V4.1-Flash-1214 为开源**：HF `deepseek-ai/DeepSeek-V4.1-Flash-1214`（created 12-12 / lastModified 12-14，license mit，safetensors 可下）⇒ `open_weights=true / api=true / local_deployment=true / license=MIT`；定价沿用 1017（$0.3/$1.2，PEAK，OFF-PEAK 半价）。
3. **MAI Code 2.1 与 2 分列**：2.1 先不覆盖 2；2.1 尚无官方定价（api=null），2 按 list 价记、促销写 promotions。
4. **AA slug 冲突防护**：`deepseek-v4-1-flash` 的 canon 为 `v4-1-flash`（`deepseek` 在剥前缀表里），且 `-max` 后缀被剥 ⇒ 与库内 `:base`/`-max:base`/`:1017` 同 canon；本轮在 `scripts/d63_import_aa.py` 设 `SLUG_TARGET_RESTRICT["v4-1-flash"] = {"deepseek:deepseek-v4.1-flash:1214"}`，只写 1214 行。
5. **更正上一轮口误**：`deepseek:deepseek-v4.1-flash:1017` 的 `basic_info.access.open_weights` 实际为 **true**、license **MIT**（不是 null）；上轮读错字段（读的是 `basic_info.open_weights`，不存在）。

## 五、S3 入库

- 8 个 incoming 文件（`b358w1__*.jsonl`）由 `temp/d63/build_new_models.py` 生成；逐个 `validate_model_data.py` → ERROR 0 / WARN 0。
- `model_data_tool.py merge` dry-run：`add_record=8`（无覆盖、无冲突）→ `--apply`；主库 **1060 → 1068**。

### AA 刷新

- 新建 `scripts/d63_import_aa.py`（`[--aa <path>] [--apply]`，缺省 dry-run；`COLLECTED="2026-12-17"`；`SLUG_TARGET_RESTRICT`）。
- 结果：AA 299 条 / exact 匹配 **122 条记录** / 涉及 **86 条** / **新增 19 条** / 刷新 579 条 / 非 AA 同名跳过 419。
- 本轮 8 条中 6 条有 AA 单项分：GPT-6.3 Astra +4（Omniscience Acc 0.6537 / Non-Hall 0.36 / MMMU-Pro 0.885 / AutomationBench-AA 0.7617）、Muse Ember 1.1 +3、DeepSeek 1214 +3（Omniscience Acc 0.3877 / Non-Hall 0.3582 / AutomationBench-AA 0.7342）、Nex N3-Flash-Preview +3、Nanbeige4.3-3B +3、Solar Mini 4.5 +3；**MAI Code 2 / 2.1 在 AA 无单项分**（AA 无 scores），未补分。
- 备份：`backups/model_data_v2.pre-d63-aa-20261217-212351.jsonl`。
- 仍只用 17 个已确认 0–1 的 `BENCH_MAP` 键；不导入 AA 综合指数、Elo 类及口径未确认键（`hle-diamond` / `critpt-v2-hard` / `terminal-bench-science` / `frontiercode-2-0` / `mka` / `mlcr-aa` / `harvey-lab-aa` / `enterprise-ops-gym-aa` / `healthbench` / `vials-aa` / `tau3-banking` / `livecodebench` / `itbench-aa` / `gdp-pdf`）。

### Arena 刷新

- 镜像仍 11-22，**本轮不导入 Arena**；无 `pre-d63-arena` 备份。

### 漏采观察（已写入各条 meta.notes，未改口径）

- MAI Code 2 Flash（12B active / 398B total，与 MAI Code 2 同发 11-17）
- Nanbeige4.3-33B（AA slug `nanbeige4-3-33b`，II 20.36，3B 的教师模型）
- Nex N3-266B-Base / Phase3 基座权重（Apache-2.0，HF 2026-12-06 建仓）
- Solar Mini 4.5 Preview（11-23 上线，12-03 被正式版取代）

## 六、S4 体检

- `qa_outliers.py` 报告：`temp/d63/qa_outliers.txt`。
- 汇总：`o1=9 | o2=0 | o3=13 | o4=0 | o5=0 | o6=0 | c1=0 | c2=0 | c3=0 | c4=2 | c5=24 | c6=0 | v1=56 | a2=233 | a3=381 | a4a=66 | a4b=3 | a5=77 | a7=477 | a8a=31 | a8b=121 | a8c=49 | p1=7 | p2=2 | b1=0 | b2=10 | n1=0 | r1=0 | r2=0 | a6=20`。
- 与 D62 基线（1060 条）对比：`o1=9` 持平、`c4=2` 持平、`r1=0 / r2=0`、`b1=0`；其余增量来源：
  - 新增 8 条带来的疑点：a7 +8（8 条全部 version 与 full_name 冗余）、a4a +4（GPT-6.3 Astra / Muse Ember 1.1 / DeepSeek 1214 / MAI Code 2）、a8b +4（闭源 license 未分类）、a2 +3（GPT-6.3 Astra / MAI Code 2 / Solar Mini 4.5）、a3 +3（DeepSeek 1214 / MAI Code 2 / Nex N3）、c5 +2（DeepSeek 1214 / Nex N3 定位轻量但 >200B）、v1 +1（`nanbeige-llm-lab` 前缀 vs vendor `Nanbeige Lab`）。
  - 另 a8a +6 / a8b 净 +1 / a8c −1 来自 D62-B 许可口径整改（Mistral MRL/MNPL、LongCat-2.5 MIT 等），非本轮新增。
- **AA 导入未改变任何缺陷项**（pre-AA 与 post-AA 体检结果逐项一致）。
- 覆盖率（1068 条）：release_date **1059（99%）**、total_params **707（66%）**、active_params **531（49%）**、context **879（82%）**、license **652（61%）**、pricing.input **436（40%）**；`open_weights=true` **606**（+2：DeepSeek 1214、Nanbeige4.3-3B）。

## 七、S5 发布

- 批次 `b358w1` 已登记（360 → 361），`submitted_files` 8 个。
- 新增/修改：`model_data_v2.jsonl`、`docs/batch_claim_ledger.jsonl`、`docs/D63_REPORT.md`、`CHANGELOG.md`、`docs/跟踪源清单.md`、`scripts/d63_import_aa.py`。
- **push 已恢复**：本轮 `git push` 成功（`eb6b899..16c4d44 main -> main`），D61 起积压在本地待推的 commit 一并推送；`origin/main..main` = 0。

## 八、遗留与待复核

- **MAI Code 2.1 日期**：官方 12-10 vs 部分站点 12-11，取 12-10 并在 notes 留痕。
- **MAI Code 2 / 2.1 官方模型卡直链未拿到**；AA 无单项分（只有 Coding Agent Index 等），下轮可复查 AA 是否补 scores。
- **Nex N3-Flash-Preview 权重 / API 状态**未获官方文字（基座 N3-266B-Base 为 Apache-2.0 已建仓）。
- **GPT-6.3 Astra knowledge_cutoff 2026-05-18** 为转述来源。
- **Muse Ember 1.1 价格来源为 T3**。
- **DeepSeek 1214 官方公告对权重/MIT 原文未直读**（HF 仓库 + 多家转述证实）。
- **Nanbeige 发布日取 HF 建仓日（12-08）**。
- **AA 新 benchmark 键**仍未扩 `BENCH_MAP`（同上轮未决）。
- **Arena 镜像仍 11-22**：下轮先核对 `versionTime` 是否更新。
- D62 遗留：Ling 3.2 Flash / ERNIE 5.5 Flash Preview 发布日口径、MiniMax-M4 权重、GLM-5.4 Low/High 独立 ID、Step 5 max_output、D61 三条（JoyAI-VL-Preview / Astra for Law 6.2 / GPT-6.2 -pro）均未变。

## 九、口径声明（D63）

- `open_weights` = 权重能否公开下载；商用/地区限制记 `license`（沿 D62-B）。
- AA 只导 17 个 0–1 单项分；综合指数（II）不入库，只在 notes。
- 「边界项不采」：音乐/图像/设计/约束解码工具模型不进主库。
- 本轮未改动任何存量记录的 `open_weights` / `license`（除 AA 条目刷新）。