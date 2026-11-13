# -*- coding: utf-8 -*-
"""
D60 / S2 采集包生成器（2026-11-14）。

范围由用户拍板：P0+P1 五条
  Qwen4-Max Preview / Gemini 4 Hydrogen / Ling 3.2 Flash / Inkling 2 Small / ERNIE 5.5 Flash Preview

证据口径：
  - 官方产品页 / 官方博客 / 官方文档 / 官方 release 页 / HF 仓 / Tinker models.json
  - OpenRouter 11-14 快照仅作交叉印证，不冒充官方刊例价
  - 没查到 = null；CNY 价因库内 currency 必须 USD 且本轮无汇率依据，六价键置 null、数值只进 notes

用法： PYTHONUTF8=1 python scripts/d60_s2_build.py
重复运行会覆盖 5 个产物文件，并把台账里 b354w1 那一行整体替换（不会重复追加）。
"""
import json
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import d59_s2_build as d59  # noqa: E402

d59.COLLECTED_AT = "2026-11-14"
F = d59.F

OUT = ROOT / "incoming" / "models"
LEDGER = ROOT / "docs" / "batch_claim_ledger.jsonl"
BATCH = "b354w1"

COMMON_MI_NOTE = "证据不足的模态一律留 null，不用 false 冒充「官方明确不支持」。"
COMMON_MO_NOTE = "除文本输出外，官方未给出图像/音频/语音输出能力的一手表述，故留 null。"
COMMON_NM_NOTE = "官方未给出原生多模态编码器架构的一手表述，五项均留 null。"


def add(rec, benchmark, score, *, score_type="accuracy", config="default", date="2026-11",
        source_url, source_type, confidence="T0-自报", notes=""):
    rec["benchmarks"]["self_reported"].append({
        "benchmark": benchmark, "score": score, "score_type": score_type,
        "config": config, "date": date, "source_url": source_url,
        "source_type": source_type, "confidence": confidence,
        "gap_to_self_reported": None, "notes": notes,
    })


FACTS = []

# ---------------- 1. Qwen4-Max Preview ----------------
r = F("alibaba:qwen-4-max-preview:base", "Qwen4-Max Preview", "4-Max-Preview", "Alibaba",
      "2026-11-11", ["旗舰", "多模态", "推理增强"],
      "闭源 API (proprietary, API-only)", False, True, False,
      ctx=1048576, maxout=393216,
      purl="https://help.aliyun.com/zh/model-studio/qwen4-max-preview",
      ptype="官方产品页（预览版，仅 Token Plan）", pconf="T0",
      mi={"text": True, "image": True, "video": True},
      mo={"text": True},
      urls=["https://help.aliyun.com/zh/model-studio/qwen4-max-preview"],
      bi="阿里云百炼 2026-11-11 上线 Qwen4-Max Preview（官方产品页 model id `qwen4-max-preview`，页面更新 2026-11-11 20:44）。预览期 2026-11-11 10:00 至 2026-11-25 24:00，仅 Token Plan 可用，未开放按量付费。库内 Qwen 家族无 qwen4 记录（最新为 qwen-3.8 系列），按独立模型立行。⚠ 官方 model id 为 `qwen4-max-preview`；本库三段式按 Qwen 家族既有连字符归一作 `qwen-4-max-preview`。",
      access="API-only 预览版：官方产品页未提供权重下载、本地部署或许可，open_weights=false / api=true / local_deployment=false。仅 Token Plan 订阅调用，不是公开按量 API。",
      arch="官方产品页给出 1,048,576 token 上下文、max_output 393,216、思考模式默认开启、reasoning_effort 支持 low/medium/xhigh；未披露参数量与架构类型 ⇒ 两栏置 null / Unknown，禁止按 Qwen3.8 2.4T A95B 反推。",
      pricing="⛔ 官方产品页未列按量刊例价：预览期仅 Token Plan 订阅制 ⇒ 六个价键与 currency 全置 null。页面只说明预览期 11-11 10:00–11-25 24:00，到期下线；未把 Qwen3.8 价格移植。",
      mi_note="官方产品页明确支持文本、图片、视频输入；音频 / PDF / 代码 / 网页未提，留 null。" + COMMON_MI_NOTE,
      mo_note="仅文本输出有官方依据；代码输出未单列，留 null。" + COMMON_MO_NOTE,
      nm_note=COMMON_NM_NOTE,
      meta="裁定：独立模型，立行（预览版）。S1 三问：是模型 / 是新发布（库内 qwen4 0 条）/ 在范围（2026-11-11）。⚠ 预览期仅到 2026-11-25，到期后需复查是否转正式版或下线；本行按预览版记录，不预设 GA。benchmarks 三数组留空：官方产品页只给规格，未公布基准分；S2 不编造。待复核：参数量 / 架构、Token Plan 具体额度价、预览期结束后的正式版。")
r["architecture"]["reasoning_model"] = True
FACTS.append(r)

# ---------------- 2. Gemini 4 Hydrogen ----------------
r = F("google:gemini-4-hydrogen:base", "Gemini 4 Hydrogen", "4 Hydrogen", "Google",
      "2026-11-12", ["中端", "推理增强", "多模态", "工具调用增强"],
      "闭源 API (proprietary, API-only)", False, True, False,
      ctx=1048576, maxout=1048576,
      pin=1.5, pout=7.5,
      purl="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
      ptype="官方发布公告", pconf="T0",
      mi={"text": True, "image": True, "audio": True, "video": True, "pdf": True, "code": True},
      mo={"text": True, "code": True},
      urls=["https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
            "https://openrouter.ai/google/gemini-4-hydrogen"],
      bi="Google 2026-11-12 官方博客发布 Gemini 4 Hydrogen。官方定位为 Gemini 4 代的快速执行档，与 Carbon / Argon 分工：Carbon / Argon 做深度长程推理，Hydrogen 做日常编码与 agentic 执行；不是 Argon 的后继。1M 输入 / 最高 1M 输出、$1.50/$7.50 全窗口统一价；AA 默认 high 51、xhigh 54；Terminal-Bench 4.1 57.0%。库内已有 argon（09-30）/ carbon（10-28），Hydrogen 为同代并列档，按独立模型立行。",
      access="仅 Gemini API / AI Studio / Gemini app 等托管服务；官方博客无开放权重表述，open_weights=false / api=true / local_deployment=false。",
      arch="官方未披露参数量与架构细节 ⇒ architecture_type / backbone_type 置 Unknown。官方博客：1M token 输入、最高 1M token 输出、thinking levels 含 low/medium/high/xhigh（默认 high，最高 xhigh）；max_output 取 1,048,576。knowledge_cutoff 未列，null。",
      pricing="官方博客明示 $1.50 input / $7.50 output per 1M tokens，整个 1M 窗口统一价。OpenRouter 挂牌另有 cache_read $0.075 / cache_write $0.0833 / batch 50%，未在官方博客逐项核对 ⇒ 六价键只填 input/output，缓存与 batch 置 null，数值在本栏留痕。",
      mi_note="官方博客称可综合 dense PDFs、spreadsheets、charts、audio、recorded video 生成带引用的报告，故 text/image/audio/video/pdf=true；code 作为文本子模态=true；web 未提，null。",
      mo_note="官方定位 coding / agentic execution，输出文本与代码；图像 / 音频 / 语音输出未提，null。" + COMMON_MO_NOTE,
      nm_note=COMMON_NM_NOTE,
      meta="裁定：独立模型，立行。官方原文明确 Hydrogen 与 Carbon / Argon 分工，不是 Argon 的变体。S1 三问通过。⚠ 官方博客日期 11-12（Google 当地），北京 11-13 上线；release_date 取官方日期。benchmarks 采用官方博客自报表；AA Index 51/54 为指数口径，按库内 0–1 归一为 0.51/0.54；Vending-Bench 2 $14,549 为金额口径，不写入 score，仅在此留痕。待复核：官方 API 文档的 max output / 模态细节、缓存价。")
r["architecture"]["reasoning_model"] = True
add(r, "SWE-sweep", 0.135, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表；厂商自报，未独立复现。")
add(r, "Terminal-Bench 4.1", 0.570, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表；cheating adjusted。")
add(r, "Agents' Last Exam v1.1", 0.716, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表。")
add(r, "AutomationBench-AA", 0.761, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表。")
add(r, "OSWorld", 0.776, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表；offline subset。")
add(r, "Multimodal Knowledge Agent (MKA)", 0.534, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表；Clio WSR accuracy。")
add(r, "Chartography", 0.666, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表。")
add(r, "Terminal-Bench-Science 0.1", 0.514, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表。")
add(r, "HLE-Diamond", 0.588, source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客 benchmark 表。")
add(r, "AA Intelligence Index", 0.51, score_type="index", config="high",
    source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客称默认 high 档 51（vs Argon 50）；按库内 0–1 归一记 0.51。")
add(r, "AA Intelligence Index", 0.54, score_type="index", config="xhigh",
    source_url="https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/",
    source_type="官方发布公告（自报）", notes="官方博客称最高 xhigh 档 54；按库内 0–1 归一记 0.54。")
FACTS.append(r)

# ---------------- 3. Ling 3.2 Flash ----------------
r = F("inclusionai:ling-3.2-flash:base", "Ling 3.2 Flash", "3.2-Flash", "InclusionAI",
      "2026-11-06", ["旗舰", "多模态", "推理增强", "工具调用增强"],
      None, False, True, False,
      tp=560.0, ap=25.0, atype="MoE", ctx=1048576,
      pin=0.30, pout=0.90,
      purl="http://m.toutiao.com/group/7704844775387791906/",
      ptype="行业媒体转述官方发布", pconf="T1",
      mi={"text": True, "image": True, "video": True},
      mo={"text": True},
      nm={"input_image": True, "input_video": True},
      urls=["https://developer.ant-ling.com/zh-CN/docs/models/ling/",
            "http://m.toutiao.com/group/7704844775387791906/",
            "https://developer.ant-ling.com/zh-CN/docs/models/price/"],
      bi="蚂蚁百灵 2026-11-06 发布 Ling-3.2-flash。官方文档页给出 560B 总 / 25B 激活、1M 上下文、原生图像 / 文本 / 视频输入；IT之家与搜狐转述官方发布，前两周免费。库内已有 ling-3.1-flash（09-30，560B/25B 纯文本），3.2 是新一代原生多模态模型，按独立版本立行。⚠ 日期：官方文档页元数据 11-05，官方团队 11-06 宣布，取 11-06；OpenRouter 11-13 才上架 :free 档，属上架滞后，不是发布日。",
      access="截至 2026-11-14，官方 API 已上线（developer.ant-ling.com，兼容 OpenAI / Anthropic 协议），但官方未公布 3.2 权重 checkpoint；HuggingFace inclusionAI 组织未取到 Ling-3.2-flash 仓库，故 open_weights=false / local_deployment=false，api=true。license 置 null：官方未公布 3.2 权重许可，不照抄 3.1 的 MIT。",
      arch="官方文档：560B 总 / 25B 激活 MoE、1M 上下文；原生多模态（图像、文本、视频），官方称「从架构层面原生融合视觉与语言能力，不依赖外挂视觉模块」⇒ architecture_type=MoE。backbone_type 置 Unknown：官方未给主干结构一手表述。max_output_tokens / knowledge_cutoff 官方未列，null。",
      pricing="⚠ 官方价目表（developer.ant-ling.com/zh-CN/docs/models/price/）只列 Ling-3.1-flash 的 ¥2.00/¥6.00，未列 Ling-3.2-flash；官方页面称 3.2 上线前两周免费（11-06 起约至 11-19），后价未上表。IT之家转述官方发布口径 $0.30/$0.90 per 1M，本行按该口径填 input/output，cached_input 无来源置 null，confidence=T1。⛔ 未把 OpenRouter :free 档当刊例价。",
      mi_note="官方文档明确支持图像、文本、视频输入，据此 text/image/video=true；音频 / PDF / 代码 / 网页未提，null。",
      mo_note="仅文本输出有官方依据；代码输出未单列，null。",
      nm_note="官方明写原生融合视觉与语言、支持图像/视频输入，故 input_image / input_video=true；input_audio 官方未提，null；输出侧无图像/音频，null。",
      meta="裁定：独立模型，立行。S1 三问：是模型 / 是新版本（3.2 vs 库内 3.1）/ 在范围（11-06）。⚠ 权重未放出：官方文档称 Ling 系列开源，但 3.2 尚无 HF 仓 / 许可；按「当前事实」记 open_weights=false，待权重发布后重采。benchmarks 用官方自报三项（OmniDocBench 1.5 92.21、ZEROBench Sub 43.71、Vision2Web 85.86）；DesignArena 1238 Elo 不写入 score。待复核：3.2 权重许可、后价、max output、知识截止日。")
r["architecture"]["reasoning_model"] = True
r["pricing"]["free_tier"] = {"available": True, "rpm": None, "rpd": None, "tpm": None,
                              "notes": "官方上线前两周免费（2026-11-06 起约至 11-19）；后价未上官方价目表。"}
add(r, "OmniDocBench 1.5", 0.9221, source_url="http://m.toutiao.com/group/7704844775387791906/",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方发布自报；对比 Claude Opus 5 (max) 90.56。")
add(r, "ZEROBench (Sub)", 0.4371, source_url="http://m.toutiao.com/group/7704844775387791906/",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方发布自报；对比 Claude Opus 5 (max) 39.52。")
add(r, "Vision2Web", 0.8586, source_url="http://m.toutiao.com/group/7704844775387791906/",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方发布自报；对比 Claude Opus 5 (max) 80.20。")
FACTS.append(r)

# ---------------- 4. Inkling 2 Small ----------------
r = F("thinking-machines:inkling-2-small:base", "Inkling 2 Small", "2-Small",
      "Thinking Machines Lab, Inc.", "2026-11-05",
      ["旗舰", "多模态", "推理增强", "工具调用增强"],
      "Apache 2.0", True, True, True,
      tp=594.0, ap=17.0, atype="MoE", btype="Transformer", ctx=1048576,
      pin=0.30, pout=1.00, pcached=0.03,
      purl="https://tinker-docs.thinkingmachines.ai/tinker/models.json",
      ptype="官方定价页", pconf="T0",
      mi={"text": True, "image": True, "audio": False, "video": False, "code": True},
      mo={"text": True, "code": True, "image": False, "audio": False, "speech": False},
      nm={"input_image": True, "input_audio": False, "input_video": False,
          "output_image": False, "output_audio": False},
      urls=["https://thinkingmachines.ai/news/inkling-2-small/",
            "https://huggingface.co/thinkingmachines/Inkling-2-Small",
            "https://tinker-docs.thinkingmachines.ai/tinker/models.json",
            "https://developers.cloudflare.com/workers-ai/models/inkling-2-small/"],
      bi="Thinking Machines Lab 2026-11-05 发布 Inkling 2 Small（第二代，594B/17B MoE，text + image，variable effort，1M 训练上下文）。官方新闻页称先以闭源权重在 Tinker 上线、计划 external safety testing 后以 Apache-2.0 开放；截至 2026-11-14，HF `thinkingmachines/Inkling-2-Small` 已上线、license=apache-2.0、含 NVFP4 / MXFP8 checkpoint ⇒ 权重已兑现。库内只有 inkling-small-xhigh（07-30，276B/12B），2 Small 为独立第二代，立行。",
      access="HF 官方仓 thinkingmachines/Inkling-2-Small 直读 200、license=apache-2.0、开放权重；Tinker / Cloudflare / 第三方推理均可 API；本地支持 SGLang / vLLM / TokenSpeed / Unsloth / HF ⇒ open_weights=true / api=true / local_deployment=true。",
      arch="HF model card：594B 总 / 17B 激活、48 层 decoder-only transformer + sparse MoE、原生多模态（text + image）、NVFP4 / MXFP8。官方新闻页称 1M context（训练 / 评测 1M trajectory），Tinker 当前仅 64K / 256K 服务档 ⇒ context_window_tokens 记 1,048,576，服务上限在本栏与 pricing.notes 留痕。architecture_type=MoE、backbone_type=Transformer；max_output / knowledge_cutoff 官方未列，null；reasoning_model=true（variable effort）。",
      pricing="Tinker 官方 models.json：Inkling 2 Small 64K prefill $0.30 / cached $0.03 / sample $1.00；256K 同 prefill/sample，train $3.00；64K train $1.50。另 Cloudflare Workers AI 同价 $0.30/$1.00、ctx 1,048,576 交叉印证。主字段 input/output/cached_input 取 Tinker 64K 档；long_context 置 null（256K 同价，无阶梯）。",
      mi_note="HF model card：accepts text and image inputs；audio / video 不支持（model card 明确仅 text + image），故 false；pdf / web 未提 null；code 作为文本子模态 true（model card 称 multiple coding languages / coding assistants）。",
      mo_note="model card：generates text outputs；code 作为文本输出 true；image / audio / speech false。",
      nm_note="model card 称 multimodal autoregressive transformer、image 经 hierarchical patch encoder；input_image=true；input_audio / input_video=false（不支持）；输出侧 false。",
      meta="裁定：独立模型，立行。S1 三问通过。★ 权重状态更新：官方新闻页 11-05 说「intend to make weights available next week」，HF 仓已在 11-14 上线（apache-2.0），故 open_weights 记 true；这解决了 D59 只把 :free 档当服务档剔除的漏采。⚠ 上下文口径冲突：model card / 新闻页 1M，Tinker 服务 64K/256K；本行标称 1M，服务上限在 arch / pricing notes 留痕，不把 Tinker 64K 当模型上限。benchmarks 取官方新闻页自报表；AA-Briefcase 1527 / GDPVal-AA 1630 为 Elo，不写入 score。待复核：max output、知识截止日、Tinker 1M 服务档。")
r["architecture"]["reasoning_model"] = True
add(r, "AA Index v5.0", 0.306, score_type="index", config="xhigh",
    source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）",
    notes="官方新闻页 benchmark 表：AA Index v5.0 30.6（xhigh, temp 1.0, 1M trajectory）；按库内 0–1 归一记 0.306。")
add(r, "FrontierCode v2.0", 0.254, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "DeepSWE v1.1", 0.721, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "Terminal Bench Science v0.1", 0.057, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "Vibe Code Bench v1.1", 0.816, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "SWEBench Pro v2 (Hard)", 0.863, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh；全表第二高。")
add(r, "JobBench", 0.705, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "HLE-Diamond", 0.287, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "AA-LCR v1.1", 0.833, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "LongBench v2", 0.706, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
add(r, "MMMU Pro (Standard 10)", 0.816, source_url="https://thinkingmachines.ai/news/inkling-2-small/",
    source_type="官方发布公告（自报）", notes="官方新闻页 benchmark 表；xhigh。")
FACTS.append(r)

# ---------------- 5. ERNIE 5.5 Flash Preview ----------------
r = F("baidu:ernie-5.5-flash-preview:base", "ERNIE 5.5 Flash Preview", "5.5-Flash-Preview",
      "Baidu", "2026-11-11", ["中端", "推理增强", "工具调用增强"],
      "Apache-2.0（计划 2026-11-25 开放权重）", False, True, False,
      tp=280.0, ap=14.0, atype="MoE", ctx=1048576,
      purl="https://www.ithome.com/1/026/197.htm",
      ptype="行业媒体转述官方发布", pconf="T1",
      mi={"text": True},
      mo={"text": True, "code": True},
      urls=["https://ernie.baidu.com/release/",
            "https://www.ithome.com/1/026/197.htm",
            "https://finance.sina.com.cn/stock/t/2026-11-12/doc-iniynppc3804383.shtml"],
      bi="百度 2026-11-11 发布 ERNIE 5.5 Flash Preview（ERNIE-5.5-Flash-Base 的首个后训练版）。官方 release 页列 11-11；S0 原记 11-13 是百度世界大会报道日，按官方 11-11 修正。280B 总 / 14B 激活、1M ctx、>200 tokens/s；API 已上线百度智能云千帆；官方宣布 2026-11-25 前以 Apache-2.0 开源权重。库内已有 D59 采的 ernie-5.5-flash-base（11-05，预训练 Base），Preview 是后训练 checkpoint，按独立模型立行。",
      access="API 已上线百度智能云千帆（api=true）；截至 2026-11-14 权重未放出，官方宣布 2026-11-25 前 Apache-2.0 开源 ⇒ open_weights=false / local_deployment=false；license 记官方计划。⛔ 未把 Base 的自定义许可移植。",
      arch="官方 / 媒体：280B 总 / 14B 激活 sparse MoE、1M ctx、>200 tokens/s；architecture_type=MoE；backbone_type 置 Unknown（官方未给主干结构）。max_output_tokens / knowledge_cutoff 官方未列，null；reasoning_model 官方未明确，null。",
      pricing="⚠ 官方公布 CNY 分时价（每百万 token）：高峰 input 2 / cached 0.2 / output 8；空闲 1 / 0.1 / 4；2026-11-30 前 5 折（高峰 1/0.1/4，空闲 0.5/0.05/2）。因库内 pricing.currency 必须 USD、本轮无汇率依据 ⇒ 六个价键与 currency 全置 null，CNY 数值仅在本栏留痕，不擅自折算。",
      mi_note="官方定位编程 / 3D / 知识工作 / 内容创作，文本输入有依据；图像 / 音频 / 视频 / PDF 未提，null。",
      mo_note="文本输出有依据；官方主打编程，代码作为文本子模态 true；图像 / 音频 / 语音未提，null。",
      nm_note=COMMON_NM_NOTE,
      meta="裁定：独立模型，立行。S1 三问：是模型 / 是新 checkpoint（Base=预训练，Preview=后训练，官方 release 页分列两条）/ 在范围（11-11）。⚠ 日期修正：S0 记 11-13 是百度世界大会报道日；官方 release 页与多家媒体均记 11-11，取 11-11。⚠ 与 D59 Base 的关系：Base 是开放权重预训练 checkpoint（自定义许可），Preview 是 API 后训练版，权重 11-25 才 Apache-2.0；两者许可 / 开放状态 / 训练阶段不同，不合并。benchmarks 取官方自报（Terminal-Bench 4.0 46.5、AutomationBench-AA 61.9、SpreadsheetBench V2 36.4）；CodeArena WebDev 1668 为 Elo，不写入。待复核：最大输出、知识截止、11-25 权重发布后的 access / license。")
add(r, "Terminal-Bench 4.0", 0.465, source_url="https://finance.sina.com.cn/stock/t/2026-11-12/doc-iniynppc3804383.shtml",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方 benchmark 图/媒体转述；对比 DeepSeek-V4.1-Flash-1017 42.0。")
add(r, "AutomationBench-AA", 0.619, source_url="https://finance.sina.com.cn/stock/t/2026-11-12/doc-iniynppc3804383.shtml",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方 benchmark 图/媒体转述；对比 Claude Opus 5.5 58.7。")
add(r, "SpreadsheetBench V2", 0.364, source_url="https://finance.sina.com.cn/stock/t/2026-11-12/doc-iniynppc3804383.shtml",
    source_type="行业媒体转述官方发布（自报）", confidence="T1",
    notes="官方 benchmark 图/媒体转述；对比 GLM-5.3 29.7。")
FACTS.append(r)


def main():
    assert len(FACTS) == 5, len(FACTS)
    OUT.mkdir(parents=True, exist_ok=True)
    written = []
    for rec in FACTS:
        mid = rec["model_id"]
        fname = BATCH + "__" + mid.replace(":", "__") + ".jsonl"
        path = OUT / fname
        path.write_text(json.dumps(rec, ensure_ascii=False, separators=(",", ":"), allow_nan=False),
                        encoding="utf-8")
        written.append("incoming/models/" + fname)

    led_lines = [l for l in LEDGER.read_text(encoding="utf-8").splitlines() if l.strip()]
    kept = [l for l in led_lines if not (json.loads(l).get("batch_id") == BATCH)]
    now = datetime.now().astimezone().isoformat(timespec="seconds")
    entry = {
        "batch_id": BATCH, "vendor": "multi",
        "models": [r["model_id"] for r in FACTS],
        "status": "submitted", "claimed_by": "doubao-main-d60",
        "claimed_at": now, "wave": 1, "round": "D60",
        "notes": "用户拍板 P0+P1 五条（Qwen4-Max Preview / Gemini 4 Hydrogen / Ling 3.2 Flash / Inkling 2 Small / ERNIE 5.5 Flash Preview）。证据为官方产品页、官方博客、官方文档、官方 release 页、HF 仓与 Tinker models.json；OpenRouter 11-14 快照仅交叉印证。ERNIE Preview 与 Base 分列（Base=预训练开放权重，Preview=后训练 API 版，权重 11-25 才 Apache-2.0）；Inkling 2 Small 的 Apache-2.0 权重已在 HF 上线，按开放权重记。",
        "submitted_at": now,
        "submitted_files": written,
    }
    kept.append(json.dumps(entry, ensure_ascii=False))
    LEDGER.write_text("\n".join(kept) + "\n", encoding="utf-8")

    print("产物", len(written), "条 ->", OUT)
    for w in written:
        print("  ", w)
    print("台账", BATCH, "已登记；条目数", len(led_lines), "->", len(kept))


if __name__ == "__main__":
    main()
