# D64 报告（2026-12-17 晚）

## 一、概览

- 主库：**1068 → 1065（删 4，增 1）**；新增批次 `b359w1`（Nanbeige4.3-33B 1 条）。
- 用户拍板 4 项全部落地：
  1. **合改**：`mbzuai:hybrid-phi-mamba-1.5b:base` 字段实改（access / license）＋ 6 条备注补注；
  2. **删**：`naver:llama-{7b,13b,33b,65b}:base` 4 条（dry-run 列清单后删除，留档 `temp/d64/deleted_naver_llama_records.jsonl`）；
  3. **扩**：AA `BENCH_MAP` 由 17 键扩到 **24 键**（新增 7 个 0–1 键），`scripts/d64_import_aa.py` 重导：exact 匹配 123 条记录 / 涉及 **2 条** / **新增 9 条 / 刷新 1 条** / 未变 598 / 非 AA 同名跳过 849；
  4. **补**：补采 **Nanbeige4.3-33B**（`nanbeige-llm-lab:nanbeige4.3-33b:base`，2026-10-24，Apache-2.0），补上 AA 单项分 9 条。
- 门禁：**1065 条 / ERROR 0 / WARN 0**。
- 体检：`o1=9 / c4=2` 等硬错持平；`v1 56→57`、`a7 477→478` 为补采 Nanbeige 33B 新增（同型口径，同 3B 记录）。
- 未出榜单。

## 二、合改（字段修正 + 备注补注）

| model_id | 动作 | 依据 |
|---|---|---|
| `mbzuai:hybrid-phi-mamba-1.5b:base` | `access`：open_weights false→**true**、api true→**false**、local_deployment null→**true**；`license` null→**MIT**；改写 `access.notes` / `pricing.notes`，`meta.notes` 补注，`meta.source_urls` 增 HF 仓 | HF `goombalab/Hybrid-Phi-Mamba`（created 2024-07-23，license mit，gated=false，config.json + pytorch_model.bin；d_model 2048 / 24 层） |
| `openai:gpt-6.3-astra:base` | `meta.notes` / `architecture.notes` 补注：cutoff 获官方页确认 | OpenAI 官方模型页：knowledge_cutoff 2026-05-18（May 18, 2026）；1,050,000 ctx / 922,000 max input / 128,000 max output；$8/$40、cached $0.40、cache write $10 与记录一致 |
| `meta:muse-ember-1.1:base` | `meta.notes` 补注：官方博客存在、定价转述一致；confidence 维持 T3 | Meta 官方研究博客《Muse Ember 1.1: Pushing the Intelligence-Efficiency Frontier》（research.meta.ai，2026-12-08）；$0.07/$0.35、cached $0.002、12-15 前免费、取消 200K 长上下文溢价 |
| `deepseek:deepseek-v4.1-flash:1214` | `meta.notes` / `architecture.notes` 补注：全量参数 763.2B 口径 | HF safetensors total=763,205,315,794（≈763.2B，含 552B 主干 + 196B Engram 等）；记录 total_params_b=552 为主干口径，与 1017 一致 |
| `nex-agi:nex-n3-flash-preview:base` | `meta.notes` 补注：官方文字确认基座开源 / Flash-Preview 后训练档 | 官网 nex.sii.edu.cn + arXiv 2612.19608（266B/13B；N3-266B-Base / Phase3 Apache-2.0） |
| `google:signgemma:base` | `meta.notes` 补注；`meta.source_urls` 增 DeepMind 博客 | HF 搜 signgemma 仍 0 结果；DeepMind 2026-08-12 发布 SL2T（手语→文本，Pixel 11 Gboard / Live Transcribe，无开放权重、无 API） |
| `stepfun:step-5:base` | `meta.notes` / `architecture.notes` 补注 + `meta.source_urls` 增阿里云百炼页：max_output 64K 闭环 | 阿里云百炼 `stepfun/step-5` 模型页：最大输出长度 65536（思考模式同 65536）；OpenRouter 943,718 不采 |

- 备份：`backups/model_data_v2.pre-d64-20261217-215018.jsonl`（改前 1068 条）。
- 改后逐条核对：仅上述 7 条 + 新增 1 条 + 删除 4 条发生变化（与备份逐字段 diff 确认）。

## 三、删除（naver:llama-* 4 条）

- 删除前 dry-run 清单（model_id | full_name | vendor | release_date | 记录体积）：

| model_id | full_name | vendor | release_date | 记录体积 |
|---|---|---|---|---:|
| `naver:llama-7b:base` | LLaMA-7B (LoRA finetuned) | Naver | 2023-05-23 | 3,651 B |
| `naver:llama-13b:base` | LLaMA-13B (LoRA finetuned) | Naver | 2023-05-23 | 11,345 B |
| `naver:llama-33b:base` | LLaMA-33B (LoRA finetuned) | Naver | 2023-05-23 | 3,689 B |
| `naver:llama-65b:base` | LLaMA-65B (LoRA finetuned) | Naver | 2023-05-23 | 3,666 B |

- 依据：HF `naver` 组织无 llama 仓；llmmodels.org 仅转述 epoch 并标 "not publicly released"；access.api=true 与自身 notes 矛盾，无任何官方来源。
- 被删 4 条完整记录另存 `temp/d64/deleted_naver_llama_records.jsonl`（可逆留档）。

## 四、扩 BENCH_MAP（17 → 24 键）与 AA 重导

- `scripts/d64_import_aa.py`（基于 d63，数据源沿用 `temp/d63/aa_models.json`，`COLLECTED="2026-12-17"`；备份前缀 `pre-d64-aa`）。
- 新增 7 个 0–1 键（Elo 类 4 键与未纳入的 0–1 键仍不导）：

| AA 键 | 入库 benchmark 名 |
|---|---|
| `terminalbench-4-1` | Terminal-Bench 4.1 |
| `terminal-bench-science` | Terminal-Bench-Science 0.1 |
| `hle-diamond` | HLE-Diamond |
| `frontiercode-2-0` | FrontierCode 2.0 |
| `critpt-v2-hard` | CritPt v2 Hard |
| `livecodebench` | LiveCodeBench |
| `tau3-banking` | Tau3 Banking |

- dry-run / apply 结果（AA 299 条 / exact 匹配 **123 条记录**）：
  - 涉及记录 **2 条** / **新增 9 条** / **刷新 1 条** / 未变 598 / 非 AA 同名跳过 849。
  - `nanbeige-llm-lab:nanbeige4.3-33b:base`：**+9**（Omniscience Accuracy 0.1167 / Omniscience Non-Hallucination 0.8181 / Terminal-Bench 4.0 0.298 / AutomationBench-AA 0.5312 / Terminal-Bench 4.1 0.2929 / Terminal-Bench-Science 0.1 0.0095 / HLE-Diamond 0.069 / FrontierCode 2.0 0.1072 / CritPt v2 Hard 0.155）。
  - `baidu:ernie-4.5-300b-a47b:base`：**刷新 1** —— 其旧 AA 来源 `LiveCodeBench` 条目（2026-08，0.467）因新键命中同名 AA 条目，被刷新为 2026-12-17 快照（0.4667）。其余既有记录因 `independent` 非空且无同名 AA 条目，新键跳过（849）。
- 备份：`backups/model_data_v2.pre-d64-aa-20261217-215102.jsonl`。

## 五、补采：Nanbeige4.3-33B（b359w1）

| 字段 | 值 |
|---|---|
| model_id | `nanbeige-llm-lab:nanbeige4.3-33b:base` |
| release_date | 2026-10-24（HF 建仓日，与 Base 同日） |
| vendor / version | Nanbeige Lab / 4.3 |
| positioning | 旗舰、推理增强、工具调用增强 |
| access | open_weights=true / api=null / local_deployment=true |
| license | Apache-2.0 |
| architecture | Dense / Transformer-Decoder；total_params_b **33.12**（HF safetensors 33,118,977,024；AA 记 33）；52 层 / hidden 7168 / GQA 56 头·8 KV；ctx **524,288**；max_output **262,144**（模型卡推荐值，agentic 推荐 65,536）；reasoning_model=true（enable_thinking 默认 True）；knowledge_cutoff null |
| pricing | 无官方 API 价 → 各价键 null（source_type「开源权重模型核对（无官方 API 刊例价）」） |
| modality | text / code；未声明多模态 |
| 来源 | HF `Nanbeige/Nanbeige4.3-33B`、`Nanbeige/Nanbeige4.3-33B-Base`、AA 模型页 `nanbeige4-3-33b` |

- 定位：Nanbeige4.3 系列旗舰教师模型，基于同日建仓的 Nanbeige4.3-33B-Base 后训练，面向复杂编码 / 职业协作；官方表最高 thinking effort：Terminal-Bench 2.1 80.9、Terminal-Bench 4.0 23.8、DeepSWE 65.5、SWE-Bench Pro 60.3、Scicode 52.6、Automation Bench 54.2、JobBench 44.8、GDPval 84.8、Tau3-Bench 48.8、GPQA Diamond 89.5、AIME 2026 95.2、AA-LCR 84.0 等；AA II 20.36、params 33、ctx 524,288、isOpenWeights=true。
- 生成脚本 `temp/d64/build_nanbeige_33b.py` → `incoming/models/b359w1__nanbeige-llm-lab__nanbeige4.3-33b__base.jsonl`，单条 validate ERROR 0 / WARN 0。
- 同批未采（维持 D63 观察，不在用户本轮「补」范围）：MAI Code 2 Flash / Nex N3-266B-Base 系 / Solar Mini 4.5 Preview。

## 六、体检与覆盖率

- `qa_outliers.py` 报告：`temp/d64/qa_outliers.txt`（1065 条）。
- 汇总：`o1=9 | o2=0 | o3=13 | o4=0 | o5=0 | o6=0 | c1=0 | c2=0 | c3=0 | c4=2 | c5=24 | c6=0 | v1=57 | a2=233 | a3=381 | a4a=66 | a4b=3 | a5=77 | a7=478 | a8a=31 | a8b=121 | a8c=49 | p1=7 | p2=2 | b1=0 | b2=10 | n1=0 | r1=0 | r2=0 | a6=20`。
- 与 D63 基线（1068 条）对比：仅 `v1 56→57`、`a7 477→478` 各 +1（Nanbeige 33B 新增，`nanbeige-llm-lab` 前缀与 version 冗余，同 3B 口径）；其余项全部持平。
- 覆盖率（1065 条）：release_date **1056（99%）**、total_params **704（66%）**、active_params **531（49%）**、context **880（82%）**、license **654（61%）**、pricing.input **436（40%）**；`open_weights=true` **608**（+2：hybrid-phi-mamba 修正、Nanbeige33B；删 4 条均为 false）。

## 七、S5 发布

- 批次 `b359w1` 已登记（ledger 361 → 362），`submitted_files` 1 个。
- 新增/修改：`model_data_v2.jsonl`、`docs/batch_claim_ledger.jsonl`、`docs/D64_REPORT.md`、`CHANGELOG.md`、`docs/跟踪源清单.md`、`scripts/d64_import_aa.py`。

## 八、遗留（仍开放）

- MAI Code 2.1 日期 12-10 vs 12-11（保持 12-10）；MAI Code 2 / 2.1 官方模型卡直链未拿到；AA 仍无单项分。
- Nanbeige 发布日取 HF 建仓日（33B 2026-10-24、3B 2026-12-08）。
- AA 仍未映射的 0–1 键（gdp-pdf / healthbench / healthbench-professional / mlcr-aa / harvey-lab-aa / enterprise-ops-gym-aa / itbench-aa / mka / vials-aa / frontierphysics / aa-calendarbench / atlas-finance-aa 等）与 Elo 类 4 键，下轮可议。
- Arena（DataLearner 镜像）仍为 2026-11-22 快照。
- D63 漏采观察 3 条未采：MAI Code 2 Flash / Nex N3-266B-Base 系 / Solar Mini 4.5 Preview。

## 九、口径声明（D64）

- `open_weights` = 权重能否公开下载；商用/地区限制记 `license`。
- AA 只导 0–1 单项分（本轮 BENCH_MAP 24 键）；综合指数（II）不入库，只在 notes。
- 删除为 jsonl 行删除，被删记录留档于 `temp/d64/`；改前备份在 `backups/`。