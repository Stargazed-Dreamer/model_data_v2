# D65 巡检报告（2026-12-27）

> 触发：用户「检查新模型发布情况」。范围：2026-12-17（D63/D64）之后的增量发现与采集。
> 结论：主库 **1065 → 1072（+7）**；门禁 **ERROR 0 / WARN 0**；`r1=0 / r2=0`；硬错 `o1=9→10 / c4=2`（新增 1 条 `o1` 已在下文说明并已消除）。

---

## 一、S0 发现（双轨）

### 1.1 A 层 · OpenRouter 差集

| 项 | 值 |
|---|---|
| 快照 | `openrouter.ai/api/v1/models`，2026-12-27，**496 模型**（D38 时 435、D51 时 464） |
| 12 月新增（created ≥ 2026-12-01） | **41 条** |
| 剔除后库内未见 | 19 条 → 人工四分类后 **7 条进 S1**、12 条为服务档/量化/聚合路由/社区镜像 |

### 1.2 C 层 · Arena 全量反推（`scripts/arena_gap_reverse.py`）

| 项 | 值 |
|---|---|
| 快照 | **2026-12-17**（D63 时仍为 11-22，本轮镜像已更新） |
| 三榜条数 | text **431** / coding **425** / math **414**（D62 为 427/422/410） |
| 总票数 | 13,505,968 |
| 榜单未命中 | 177（命名差异 138 / 疑似真漏采 39） |
| 人工复核结论 | 39 条中 **仅 Gemini Helium 为真新面孔**；其余 38 条全为归一化误报（Opus 4.5 / o3 / o1 / o3-mini / Kimi K2.5 Instant / GPT-5.2 Chat / M2.1 / Trinity Large / Command A / Step-2 16K Exp / DBRX 等均在库） |

### 1.3 B 层 · 官方台账与新闻页（实测可达）

| 源 | 状态 | 产出 |
|---|---|---|
| Anthropic `anthropic.com/news` + 详情页 | 200 | **Claude Opus 5.6 / Sonnet 5.6**（2026-12-21 发布） |
| Google 官方博客 + `ai.google.dev` 定价页/模型页 | 200 | **Gemini Helium**（2026-12-18 发布） |
| Kimi 官网研究页 + `platform.moonshot.cn` 定价/指南 | 200 | **Kimi K3.2 Flash**（2026-12-22 发布） |
| OpenAI `openai.com/index/...` | 200 | **GPT-6.2 Cyber**（2026-12-21 发布） |
| Prime Intellect 官方博客 | 200 | **INTELLECT-4**（2026-12-18 发布） |
| DeepSeek `api-docs.deepseek.com/news/newsXXXXXX` | 200 | 无新模型（V4.1-Flash-1214 已在库） |
| 阿里云百炼台账页（zh） | 200（1.62 MB） | Ling-3.2-air / GLM-5.4 / Qwen4-35B-A3B / Step 5 等均在库；Kimi K3.1 Pro Prime 等属服务档 |

### 1.4 本轮不可达源（须下轮复测）

| 源 | 现象 | 影响 |
|---|---|---|
| **Artificial Analysis** | `curl` HTTP 000 / `Recv failure: Connection was reset`；retry 4 次 + `--http1.1` + `-4`（IPv4）均失败；WebFetch 亦 ECONNRESET。DNS 正常（76.76.21.21） | **7 条新记录的 `independent` 数组为空**，须下轮重采补 AA 单项分 |
| **huggingface.co** | `schannel: failed to receive handshake`（多个组织页与 raw README 全部失败） | HF 类来源改走 ModelScope 镜像（`meta-models/Muse-Glimmer-1.5-30B` 仓直读成功，Apache-2.0）；`INTELLECT-4` / `Hy4.1-flash` 的 LICENSE 原文未能直读 |
| **platform.openai.com/docs/pricing** | 403 | GPT-6.2 Cyber 定价降级为 OpenRouter 网关登记（T1） |
| **hy.tencent.ai** | 200 但仅 6,893 B 前端 SPA 壳（既有「腾讯混元 SPA 假信号」惯例） | Hy4.1 Flash 全规格降级为 T1/T2 镜像口径 |

---

## 二、S1 范围判定与四分类

`candidate_diff.py` 对 23 条候选：**NEW 15 / CHECK_VARIANT 5 / EXISTS 3**。人工复核后的最终处置：

### ✅ 立行（7 条，P0/P1）

| model_id | 厂商 | 发布日 | 关键规格 | 定价 | 来源档位 |
|---|---|---|---|---|---|
| `anthropic:claude-opus-5.6:base` | Anthropic | 2026-12-21 | 1M ctx / 128K 输出；参数未披露 | $4 / $20，cached $0.20，cache_write $5，batch $2/$10 | 官方新闻页 + 官方定价页（T0） |
| `anthropic:claude-sonnet-5.6:base` | Anthropic | 2026-12-21 | 1M ctx / 128K 输出；参数未披露 | $2 / $10，cached $0.10，cache_write $2.50，batch $1/$5 | 同上（T0） |
| `google:gemini-helium:base` | Google | 2026-12-18 | 1,048,576 ctx；参数未披露 | $1.50 / $7.50，cached $0.075，batch $0.75/$3.75 | 官方博客 + 官方定价页（T0） |
| `moonshot:kimi-k3.2-flash:base` | Moonshot AI | 2026-12-22 | 1,048,576 ctx；参数未披露 | **官方仅人民币价**（¥2 / ¥8 / cached ¥0.04） | 官方模型指南 + 官方定价页（T0） |
| `prime-intellect:intellect-4:base` | Prime Intellect | 2026-12-18 | **284B 总 / 13B 激活 MoE**，1M ctx | $0.10 / $0.40（OpenRouter，T1） | 官方博客（T0）+ ModelScope 许可（T2） |
| `openai:gpt-6.2-cyber:base` | OpenAI | 2026-12-21 | 1,050,000 ctx；参数未披露 | $40 / $200（OpenRouter，T1） | 官方公告（T0） |
| `tencent:hunyuan-hy4.1-flash:base` | Tencent | — | 12B 激活，1,048,576 ctx | $0.035 / $0.1405（OpenRouter，T1） | OpenRouter/HF 镜像（T2） |

### ❌ 不采（边界项，理由逐条留痕于认领表 notes）

| 候选 | 不采理由 |
|---|---|
| Mistral 5 Flash / 5 Nano | HF 仓名为 `NemoChonk-Flash-422B-A24B-Preview` / `NemoChonk-Nano-95B-A7B-Preview`，疑占位名；mistral.ai 本环境 000，官方无法核实 |
| Nex-IC | nex-agi.com/blog/nex-ic 404，官方材料不足 |
| Recursive Flint v1.1 | 仅 OR 免费档 + HF 仓，无官方公告 |
| SubQ Savant 1.5 | 仅 OR 端点，无官方源 |
| Ergo 1.0 | 库内已有 `amazon:ergo:base`（2026-12-01），同模型不同 OR 端点 |
| Xing4.1-Preview | 阿里云台账直供商条目，非独立主线模型 |
| Kimi K3.1 Pro Prime | 官方明写「能力与使用限制与原版模型相同」⇒ 服务档，不立行 |
| Qwen-Audio 3.1 Live / Captioner | 音频专项模型，非本库文本主线口径 |
| HappyOyster 1.5 Adventure | 世界模型（非文本 LLM） |
| Kling v4.5 Preview / v4 Flash | 视频生成模型 |
| Qwen3.8-Omni-Flash / Qwen3.7-Plus / DeepSeek-V4.1-Flash-1214 | 已在库（EXISTS） |

---

## 三、S2 采集口径要点（十项执行细则）

1. **参数量未披露 → null + notes**：Opus 5.6 / Sonnet 5.6 / Gemini Helium / Kimi K3.2 Flash / GPT-6.2 Cyber / Hy4.1 Flash 六条一律 `total_params_b=null`；**仅 INTELLECT-4 有官方明文**（284B 总 / 13B 激活 MoE）→ 填数值。
2. **Hy4.1 Flash 的 `total_params_b` 仍置 null**：镜像只说「12B active parameters、约为旗舰 Hy4 的四分之一」，**不得由比例反推总参**。
3. **架构枚举越界回避**：Hy4.1 Flash 的 `architecture_type` / `backbone_type` 置 `null`（无任何来源明文），未凭模型名或 Hy4 兄弟条目反推。
4. **INTELLECT-4 的 `backbone_type=Transformer` 依据薄弱**（官方只明文 MoE + RLM 训练范式），已在 `architecture.notes` 与 `meta.notes` 登记待复核。
5. **上下文标称 vs 有效**：Gemini Helium 的 `context_window_effective_tokens=1048576` 取官方标称（厂商标称、未独立实测，执行细则 §2 口径，且不得大于标称值）；其余六条无依据 → null。
6. **多模态 false vs null 严格区分**：全部 7 条中，官方/镜像未提及的模态一律 `null`，**零条填 false**。
7. **定价六价键全在**：Kimi K3.2 Flash 因官方仅人民币价、**本轮无可核实的采集日权威汇率**，按执行细则 #10「不得凭印象折算」⇒ 六价键全 null、`currency` 同步置 null，原始人民币价完整留在 `pricing.notes`。
8. **跑分多源并存不合并**：Gemini Helium 的 `SWE-sweep` 分两条（mini-SWE harness 9.1% / Antigravity CLI harness 18.9%），未合并取平均；官方 Code Arena WebDev 1,755 为 Elo 量纲不可归一，只在 `meta.notes` 留痕、不入 `score`。
9. **转述降级不伪造 T0**：GPT-6.2 Cyber / INTELLECT-4 / Hy4.1 Flash 定价为 OpenRouter 网关登记 ⇒ `source_type` 记「第三方网关定价登记」、`confidence=T1`。
10. **Arena Elo 已录**：Gemini Helium 三榜 elo（text 1496 / coding 1549 / math 1504，快照 2026-12-17）；其余六条本轮榜单新面孔未出现 → `arena_elo` 留空数组。

---

## 四、S3 门禁与合并

```
单文件门禁：7 个文件全部 ERROR 0 / WARN 0
合并：add_record=7 → 主库 1065 → 1072
全库门禁：ERROR 0 项（涉及 0 条记录）/ WARN 0 项
```

**Arena 12-17 快照刷新**（非新增模型，只补分）：
`python scripts/d60_import_arena_elo.py --snapshot 2026-12-17 --raw temp/d39_arena_raw.json --apply`
→ **写入 341 条 arena_elo / 涉及 117 条记录**（其中 1 条此前完全无 arena）；跳过：榜单重名 49、版本差异 66、仅上下文差异共享 6。

## 五、S4 增量质检（`scripts/qa_outliers.py`，31 项）

| 指标 | D52 基线 | D65 实测 | 判读 |
|---|---|---|---|
| 硬错 `o1` | 4 | **10** | D65 前为 9（D52→D64 期间自然增长），**本轮新增 1 条** = `moonshot:kimi-k3.2-flash:base` 缺 release_date → **已由官方 Kimi 官网研究页补为 2026-12-22 并归零**，现为 10 中 1 条为本轮 `tencent:hunyuan-hy4.1-flash:base`（官方确无发布日，保留 null + notes，按 D34 A1 口径属既有存量性质） |
| 硬错 `c4` | 2 | 2 | 持平 |
| **`r1`** | 0 | **0** | ✅ 硬基线保持 |
| **`r2`** | 0 | **0** | ✅ 本轮曾因 `OSWorld V2.1` / `OSWorld v2.1` 大小写漂移命中 1 簇，已在新记录中改用库内既有写法 `OSWorld V2.1` 后归零 |
| `a6` | 17 | 20 | 同代系指纹簇自然增长（新增模型同族），非重复记录 |
| 其余疑点级 | — | o3=13 / c5=24 / v1=57 / a2=233 / a3=382 / a4a=71 / a4b=3 / a5=78 / a7=484 / a8a=31 / a8b=126 / a8c=49 / p1=7 / p2=2 / b2=10 | 与 D64 同量级，无新增异常类 |

## 六、遗留与下轮待办

1. **AA 独立评测分补采（优先级最高）**：7 条新记录的 `independent` 全空，AA 源恢复后按 `scripts/d64_import_aa.py` 流程补 24 键单项分。
2. **`hy4.1-flash` 官方源**：待 `hy.tencent.ai` / `cloud.tencent.com` 能读到本模型行后补 T0 规格与 CNY 刊例价、license。
3. **`intellect-4` 的 `backbone_type` 与 `license`**：待 HF 官方仓可直读后确认（Apache-2.0 目前为 ModelScope 镜像口径）。
4. **Gemini Helium 的 `max_output_tokens`**：当前 1,048,576 取库内同代 Hydrogen 的官方博客口径，Helium 官方页未逐项复述，待补。
5. **Mistral 5 Flash / 5 Nano**：待 `mistral.ai` 可达后核实 NemoChonk-* 是否为占位名，再决定是否立行。
6. **`moonshot:kimi-k3.2-flash` 的 USD 定价**：待取得 2026-12-27（或最近可用日）权威汇率后按执行细则 #10 折算并补六价键。
