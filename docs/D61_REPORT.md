# D61 报告（2026-11-19）

## 一、概览

- 主库：**1049 → 1053（+4）**，批次 `b356w1`。
- 新增 4 条：Gemini 4 Neon、GPT-6.2 Astra、GPT-6.2 Sol、Qwen4 Max。
- 榜单刷新：AA 2026-11-19 快照（535 releases / 436 model rows）；Arena 镜像 2026-11-11 快照（text 421 / coding 416 / math 404）。
- 门禁：**1053 条 / ERROR 0 / WARN 0**。
- 体检：硬错 `o1=10 / c4=2`，与 D60 基线一致；`r1=0 / r2=0`；无新增硬错。
- 未出榜单、未修改 `temp/d60/open model top5 20261114.md`（用户明确“不用再出榜单”）。

## 二、S0 发现

### AA

- 抓取 `https://artificialanalysis.ai/leaderboards/models`：HTTP 200 / 1,433,095 B，保存 `temp/d61/aa_leaderboard_20261119.html`。
- **页面结构变化**：旧解析器按 `{"slug":"` 切对象只得到 736 个残缺对象（`isOpenWeights` / `intelligenceIndex` 全空）。当前页为 **535 个 `releases` 对象 + 436 个模型行对象**，模型行含 `release.slug` / `scores`；按 `release.slug` 合并后得 535 releases / 198 有 scores / 146 open=true，max releaseDate **2026-11-18**。
- 规范化产物：`temp/d61/aa_models_20261119.json`（474,065 B）；解析器 `temp/d61/aa_parse_20261119.py`。
- AA 新发布（releaseDate ≥ 2026-11-13）：
  - Gemini 4 Neon（2026-11-18，4 个 effort 变体，II 44.08 / 54.86 / 61.40 / 59.62）。
  - GPT-6.2 Astra（2026-11-17，5 个变体，II 61.56 / 62.14 / 57.00 / 45.65 / 60.09）。
  - GPT-6.2 Sol（2026-11-17，5 个变体，II 55.74 / 52.68 / 57.26 / 40.55 / 54.89）。
  - Astra for Law 6.2（2026-11-17，II null，仅 `harvey-lab-aa=0.2083`）。
  - JoyAI-VL-Preview（2026-11-17，II 28.04，10 个单项分）。
  - Qwen4 Max（2026-11-16，II 42.89，16 个单项分）。
- 旧目标 slug 仍在：MiMo 2.6 Flash/Pro、MiniMax M3.1 Flash、Hy4、Inkling 2 Small。

### Arena

- DataLearner 镜像最新快照 **2026-11-11**（不是 11-19）：text 421 / coding 416 / math 404；主榜 `totalVotes=13,068,143`、`totalModels=421`、`dataSource=LM Arena`。
- 抓取产物 `temp/d61/arena_raw_20261119.json`（384,437 B）。
- 11-11 vs D60 11-08：text/coding 各 +1 个模型，math 不变。新增/改名：
  - text：Gemini 4 Hydrogen (high) 1490 #15；Kimi K3.1 Pro (max) 1485 #24；Beam 1434 #109。
  - coding：Kimi K3.1 Pro (max) 1530 #23；Gemini 4 Hydrogen (High) 1518 #43；Gemma 4 31B 1502 #77；Gemma 4 26B A4B 1483 #111（后两条仅 code 名加 `google-` 前缀）。
  - math：Gemini 4 Hydrogen (High) 1495 #21；Gemma 4 26B A4B 1469 #56；Gemma 4 31B 1467 #59。
  - 移除/改名：Beam 1.0 501B A23B（改名 Beam）、GLM-5V-Turbo、旧 Gemma code 名。
- **无真正新增记录**：Kimi K3.1 Pro、Beam、Gemini 4 Hydrogen、Gemma 4 31B / 26B A4B、GLM-5V-Turbo 均已在库；11-11 只补分。

## 三、S1 范围判定

| 候选 | 判定 | 理由 |
|---|---|---|
| Gemini 4 Neon | **立行** | 官方 11-18 新模型，库内无；Carbon/Hydrogen 之间的独立档，不按 effort 拆行 |
| GPT-6.2 Astra | **立行** | 官方 11-17 新旗舰，库内无；与 GPT-6 Astra 是代际升级 |
| GPT-6.2 Sol | **立行** | 官方 11-17 新中端档，库内无；与 GPT-6.1 Sol 是代际升级 |
| Qwen4 Max | **立行（GA）** | 官方 11-16 GA；库内仅 Qwen4-Max Preview（11-11，无按量价），GA 另立行，不覆盖 Preview |
| JoyAI-VL-Preview | **暂不立行** | AA 有 II 28.04，但官方仅品牌页，无该模型 model card / 定价 / 发布稿 |
| Astra for Law 6.2 | **暂不立行** | OpenAI 有 legal 垂直页，但 AA 仅 1 个 `harvey-lab-aa` 分、II null；与 GPT-6.2 Astra 同价，疑似领域变体 |
| GPT-6.2 `-pro` 档 | **不立行** | OpenRouter 明确 same underlying model + `reasoning.mode=pro` 服务档，按 D53 口径只进 notes |

## 四、S2 新增记录（4 条）

| model_id | 发布日 | 关键规格 | access | 定价 |
|---|---|---|---|---|
| `google:gemini-4-neon:base` | 2026-11-18 | 1M ctx / max output 943,718（OpenRouter）；四档 thinking；原生多模态 | 闭源 API | $3 / $15；cached $0.15 |
| `openai:gpt-6.2-astra:base` | 2026-11-17 | ctx 1,050,000 / max output 128,000；reasoning mandatory，effort max→low | 闭源 API | $8 / $40；cache $0.4 / write $10；batch $4 / $20 |
| `openai:gpt-6.2-sol:base` | 2026-11-17 | ctx 1,050,000 / max output 128,000；reasoning mandatory，effort max→low | 闭源 API | $2 / $10；cache $0.1 / write $2.5；batch $1 / $5 |
| `alibaba:qwen-4-max:base` | 2026-11-16 | 2.4T 总参 / 71B 激活 + 328B N-gram Embedding；1M ctx；max output 262,144（thinking） | 闭源 API | $1.5 / $4.5；implicit cache $0.075；5-min explicit cache write $1.875 |

### 关键判定

1. **Gemini 4 Neon**：官方博客称 AA II xhigh 61、全球第 3、Vals #2、Agent Arena #2（1336）；官方价 $3/$15、cached $0.15。max output 官方只写 1M context，未单列；取 OpenRouter 943,718，并在 `architecture.notes` 留痕。
2. **GPT-6.2 Astra / Sol**：官方公告称 Astra 较 GPT-6 Astra 的 $10/$50 低 20%，Sol 维持 GPT-6.1 Sol 的 $2/$10；OpenRouter 同日上架，价格互证。`openai.com` 对本机 403，release_date 取官方公告日 11-17；ChatGPT Help Center 记 11-16 为 Work/Codex preview，时区/上线批次差异在 `basic_info.notes` 留痕。
3. **Qwen4 Max**：官方规格 2.4T/71B + 328B N-gram Embedding，Qwen4 新架构 GDN + QSA + Gated Residual；`architecture_type=MoE`、`backbone_type=Hybrid`。官方价 $1.5/$4.5；OpenRouter 同日 $1.425/$4.275（约 95 折），按官方刊例价记，不用网关折扣价覆盖。
4. **模态口径**：Gemini 4 Neon / GPT-6.2 Astra / Sol / Qwen4 Max 的 `output.image` 均按保守口径留 null，不把「可看图」推成「可生图」；由此 QA `a4a` +4。

## 五、S3 合并

- 4 个 incoming 文件（`b356w1__*.jsonl`）单文件门禁均 **ERROR 0 / WARN 0**；`model_data_tool.py merge` 依次 `add_record`，无覆盖、无冲突。
- 主库 **1049 → 1053**；全库门禁 **1053 / ERROR 0 / WARN 0**。
- 备份：`backups/model_data_v2.pre-d61-newmodels-20261119-234205.jsonl`（1049 条）。

### AA 刷新

- `scripts/d61_import_aa.py`：exact 匹配 **330 条记录**；涉及 **76 条记录**；**就地刷新 562 条已有 AA 条目**，为 independent 原本为空的记录新增 **25 条**；非 AA 同名跳过 509 次。
- 只刷新 `source_site=Artificial Analysis` 或 `source_url` 含 `artificialanalysis.ai` 的条目；已有非 AA 独立分的记录不追加 AA 分，避免重复/误配。
- 仍只用 17 个已确认 0–1 的 `BENCH_MAP` 键；**不导入** AA 综合指数 `intelligenceIndex`、Elo 类 `aa-briefcase` / `gdpval-aa-normalized` / `aa-3d` / `code2video-aa`，以及口径未确认的 `hle-diamond` / `critpt-v2-hard` / `terminal-bench-science` / `frontiercode-2-0` / `mka` / `mlcr-aa` / `harvey-lab-aa` / `enterprise-ops-gym-aa` / `healthbench` / `vials-aa`。
- 备份：`backups/model_data_v2.pre-d61-aa-20261119-234336.jsonl`。

### Arena 刷新

- `scripts/d60_import_arena_elo.py --snapshot 2026-11-11 --raw temp/d61/arena_raw_20261119.json --apply`：候选 326 → 实际写入 **326 条**，涉及 **111 条记录**；跳过 `{'榜单重名跳过': 51, '版本差异跳过': 66, '仅上下文差异-允许共享': 6}`；当前完全无 arena 的记录 0。
- **默认档补充 5 条**（`scripts/d61_import_arena_supplement.py`）：`google:gemini-4-hydrogen:base` 的 text/coding/math（Arena 仅列 `(high)`，官方默认 high），`moonshot:kimi-k3.1-pro:base` 的 text/coding（官方 always thinking、默认 max，Arena 仅列 `(max)`）。合计 Arena 11-11 写入 **331 条 / 113 条记录**；这是显式白名单，不做通用变体放宽。
- **新增 4 条不在 11-11 Arena 榜单**：Qwen4 Max（11-16）、GPT-6.2 Astra / Sol（11-17）、Gemini 4 Neon（11-18）发布时间均晚于快照日 11-11；AA 11-19 已覆盖，Arena 需等下一期。
- **30 组**「一条榜单记录对应多条主库记录」按保守口径跳过，例如 DeepSeek-V4-Pro（4 条）、Qwen3.5-397B-A17B（2 条）、Claude Opus 4.8（2 条）、Haiku 4.5（2 条）。
- 备份：`backups/model_data_v2.pre-d60-arena-20261119-234347.jsonl`、`backups/model_data_v2.pre-d61-arena-supplement-20261119-234944.jsonl`。

## 六、S4 体检

- `qa_outliers.py` 报告：`temp/d61/outliers_report.txt`。
- 汇总：`o1=10 | o2=0 | o3=13 | o4=0 | o5=0 | o6=0 | c1=0 | c2=0 | c3=0 | c4=2 | c5=22 | c6=0 | v1=55 | a2=230 | a3=375 | a4a=56 | a4b=3 | a5=76 | a7=464 | a8a=25 | a8b=111 | a8c=50 | p1=7 | p2=2 | b1=0 | b2=10 | n1=0 | r1=0 | r2=0 | a6=20`。
- 硬错与 D60 基线一致：`o1=10 / c4=2`；`r1=0 / r2=0`；`b1=0`（无同记录同日期重复 arena）。
- 变化：`a4a 52 → 56`（4 条新记录 `output.image` 保守留 null，非硬错）；`a7 461 → 464`（3 条新记录 version/full_name 冗余，非硬错）；`a8b 111`（4 条闭源 API license 未分类，非硬错）。
- 覆盖率：release_date 1043/1053（99%）；总参 695/1053（66%）；上下文 864/1053（82%）；license 628/1053（59%）；input 价 424/1053（40%）。

## 七、S5 发布

- 批次 `b356w1` 已登记（358 → 359），`submitted_files` 4 个。
- 新增/修改：`model_data_v2.jsonl`、`docs/batch_claim_ledger.jsonl`、`docs/跟踪源清单.md`、`docs/D61_REPORT.md`、`scripts/d61_import_aa.py`、`scripts/d61_import_arena_supplement.py`、`CHANGELOG.md`、4 个 `incoming/models/b356w1__*.jsonl`。
- 本轮改动已提交到 `workspace/model_data` 仓库；`git log -1 --oneline` 可查最新 hash。`main` 领先 `origin/main` 5；push 仍失败：本机 DNS 无法解析 `github.com`（`Could not resolve host`），不是 SSL 证书问题。

## 八、遗留与待复核

- **JoyAI-VL-Preview**：AA 有 II 28.04 / 10 个单项分 / 1M ctx，但官方 `joyai-labs.jd.com` 仅品牌页与产品线介绍，无该具体模型 model card / API 价 / 发布稿；待官方材料齐后再立行。
- **Astra for Law 6.2**：仅 1 个 `harvey-lab-aa=0.2083`、II null；需确认是 GPT-6.2 Astra 的 legal 微调变体还是独立模型，再决定是否立行。
- **AA 新 benchmark 键**：`hle-diamond` / `critpt-v2-hard` / `terminal-bench-science` / `frontiercode-2-0` / `mka` / `mlcr-aa` / `harvey-lab-aa` / `enterprise-ops-gym-aa` / `healthbench` / `vials-aa` 尚未扩 `BENCH_MAP`；需先确认值域与库内 benchmark 名对应，再决定是否导入。
- **Gemini 4 Neon**：官方 API 文档的 max output / 缓存写入价 / 原生多模态细节待复核；当前 max output 来自 OpenRouter。
- **GPT-6.2 Astra / Sol**：`openai.com` 403，官方 API 文档未直读；长上下文倍率、batch 价、web_search 附加费均来自 OpenRouter，标 T1。
- **Qwen4 Max**：官方 model card、PDF 输入口径、batch 价待补；`backbone_type=Hybrid` 依据官方 GDN + QSA 架构描述，若官方 schema 有更精确分类再改。
- **Arena**：11-11 仅补分，不新增记录；30 组多记录共用榜单条目待人工归并；下轮重新抓取时先核对 `meta.versionTime` 是否为 11-11 之后的新快照。
