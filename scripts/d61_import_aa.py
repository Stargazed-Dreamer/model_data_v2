# -*- coding: utf-8 -*-
"""D61 · 用 Artificial Analysis 2026-11-19 快照刷新主库 AA 单项分。

与 D60 的区别：
  - 不跳过已有 independent 的记录：对 AA 来源的同一 benchmark 条目做「就地刷新」；
  - 只刷新 source_site=Artificial Analysis（或 source_url 含 artificialanalysis.ai）的条目；
  - 如果同一 benchmark 已有非 AA 来源条目，不追加重复，只跳过并计数；
  - 新记录（independent 为空）按 D60 口径补条目；
  - 只导入 17 个已确认 0-1 且能映射到库内 benchmark 名的键；综合指数与 Elo 类字段不导入。

用法：
  python scripts/d61_import_aa.py [--aa <path>] [--apply]
  缺省 dry-run；--apply 自动备份主库。
"""
import collections
import datetime
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AA_PATH = os.path.join(ROOT, "temp", "d61", "aa_models_20261119.json")
MAIN = os.path.join(ROOT, "model_data_v2.jsonl")
BACKUP_DIR = os.path.join(ROOT, "backups")
COLLECTED = "2026-11-19"
TS = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

BENCH_MAP = {
    "gpqa-diamond": "GPQA Diamond",
    "humanitys-last-exam": "Humanity's Last Exam",
    "critpt": "CritPt",
    "ifbench": "IFBench",
    "artificial-analysis-long-context-reasoning": "LCR (Long-Context Reasoning)",
    "omniscience-accuracy": "Omniscience Accuracy",
    "omniscience-non-hallucination": "Omniscience Non-Hallucination",
    "terminalbench-hard": "Terminal-Bench Hard",
    "tau2-bench": "Tau2-Bench",
    "scicode": "SciCode",
    "terminalbench-2-1": "Terminal-Bench 2.1",
    "mmmu-pro": "MMMU-Pro",
    "terminalbench-4-0": "Terminal-Bench 4.0",
    "apex-agents-aa": "APEX-Agents",
    "aa-analyst-agent": "AnalystAgent",
    "automationbench-aa": "AutomationBench-AA",
    "aime-2025": "AIME 2025",
}

STRIP_SUFFIX = ("-chat", "-instruct", "-it", "-thinking", "-think", "-non-thinking",
                "-none", "-online", "-base", "-bf16", "-fp8")
VENDOR_PREFIX = ("claude", "openai", "google", "deepmind", "anthropic", "meta", "llama",
                 "xai", "mistral", "mixtral", "cohere", "nvidia", "microsoft", "amazon",
                 "alibaba", "qwen", "deepseek", "baidu", "zhipu", "moonshot", "kimi",
                 "tencent", "hunyuan", "huawei", "meituan", "xiaomi", "minimax", "stepfun",
                 "inclusionai", "ibm", "allenai", "liquid", "sakana", "yi", "joy", "joyai")
EFFORT_SUFFIX = re.compile(r"-(minimal|low|medium|high|xhigh|max|default-fallback|"
                           r"with-fallback|non-reasoning|reasoning)$", re.I)


def canon(s):
    """与 d40_aa_import.py / d60_import_aa.py 完全一致的精确归一。"""
    s = (s or "").lower().strip()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"[_/\s]+", "-", s)
    s = re.sub(r"(\d)\.(\d)", r"\1-\2", s)
    s = re.sub(r"[^a-z0-9\u4e00-\u9fff-]", "", s)
    s = re.sub(r"-+", "-", s).strip("-")
    parts = s.split("-")
    while parts and parts[0] in VENDOR_PREFIX:
        parts.pop(0)
    s = "-".join(parts)
    changed = True
    while changed:
        changed = False
        for suf in STRIP_SUFFIX:
            if s.endswith(suf) and len(s) > len(suf) + 2:
                s = s[:-len(suf)].strip("-")
                changed = True
        m = EFFORT_SUFFIX.search(s)
        if m and len(s) > len(m.group(0)) + 2:
            s = s[:m.start()].strip("-")
            changed = True
    return s


def is_aa_entry(e):
    return (e.get("source_site") == "Artificial Analysis"
            or "artificialanalysis.ai" in (e.get("source_url") or ""))


def main():
    apply = "--apply" in sys.argv
    aa_path = AA_PATH
    if "--aa" in sys.argv:
        i = sys.argv.index("--aa")
        if i + 1 < len(sys.argv):
            aa_path = sys.argv[i + 1]

    aa = json.load(open(aa_path, encoding="utf-8"))
    rows = [json.loads(l) for l in open(MAIN, encoding="utf-8") if l.strip()]

    aa_by = {}
    for o in aa:
        c = canon(o.get("slug") or "")
        if not c:
            continue
        prev = aa_by.get(c)
        if prev is None or (o.get("intelligenceIndex") or -1) > (prev.get("intelligenceIndex") or -1):
            aa_by[c] = o

    main_by = collections.defaultdict(dict)
    for r in rows:
        mid = r.get("model_id") or ""
        fam = mid.split(":")[1] if ":" in mid else mid
        fn = (r.get("basic_info") or {}).get("full_name") or ""
        for src in (fam, fn):
            c = canon(src)
            if c:
                main_by[c][id(r)] = r

    pairs = {}
    multi = []
    for c, o in aa_by.items():
        for r in main_by.get(c, {}).values():
            rid = id(r)
            prev = pairs.get(rid)
            if prev is None or (o.get("intelligenceIndex") or -1) > (prev[1].get("intelligenceIndex") or -1):
                if prev is not None:
                    multi.append((r.get("model_id"), prev[1].get("slug"), o.get("slug")))
                pairs[rid] = (r, o, c)

    added = updated = unchanged = skipped_non_aa = 0
    records_changed = 0
    detail = []
    for rid, (r, o, c) in pairs.items():
        ind = (r.get("benchmarks") or {}).get("independent")
        if ind is None:
            r.setdefault("benchmarks", {})["independent"] = []
            ind = r["benchmarks"]["independent"]
        # 只有本来 independent 为空的记录才允许新增条目；已有其它独立分来源的记录
        # 只刷新 AA 来源同名条目，避免在已有非 AA 分上叠一层 AA 分造成重复/误配。
        allow_add = not ind
        rec_add = rec_upd = rec_skip = 0
        for key, bname in BENCH_MAP.items():
            v = (o.get("scores") or {}).get(key)
            if not isinstance(v, (int, float)) or not (0 <= v <= 1):
                continue
            url = f"https://artificialanalysis.ai/models/{o.get('slug')}"
            new = {
                "benchmark": bname,
                "score": round(float(v), 4),
                "score_type": "accuracy",
                "config": f"AA {COLLECTED} 快照",
                "date": COLLECTED,
                "source_url": url,
                "source_type": "独立评测平台",
                "source_site": "Artificial Analysis",
                "confidence": "T1",
                "gap_to_self_reported": None,
                "notes": (f"Artificial Analysis 榜单快照（抓取日 {COLLECTED}；AA 为滚动更新，"
                          f"无固定评测日）；AA 模型页：{url}；本条目只取 0-1 单项分，"
                          f"不含 AA 综合指数；同一 benchmark 的旧快照/自报分未合并，"
                          f"跨源不可直接混比。"),
            }
            ent = next((e for e in ind if e.get("benchmark") == bname and is_aa_entry(e)), None)
            if ent is not None:
                if any(ent.get(k) != new[k] for k in ("score", "date", "config", "source_url", "notes")):
                    ent.update(new)
                    updated += 1
                    rec_upd += 1
                else:
                    unchanged += 1
            elif not allow_add:
                # 已有其它独立来源，且没有同名 AA 条目：不追加，避免重复/误配。
                skipped_non_aa += 1
                rec_skip += 1
            elif any(e.get("benchmark") == bname for e in ind):
                # 本记录 independent 原本为空，理论上不会命中；留作防御。
                skipped_non_aa += 1
                rec_skip += 1
            else:
                ind.append(new)
                added += 1
                rec_add += 1
        if rec_add or rec_upd:
            records_changed += 1
            detail.append((r.get("model_id"), rec_add, rec_upd, rec_skip, o.get("slug")))

    print(f"AA 条数: {len(aa)} | exact 匹配记录: {len(pairs)}")
    print(f"涉及记录: {records_changed} | 新增条目: {added} | 刷新条目: {updated} | 未变: {unchanged} | 非 AA 同名跳过: {skipped_non_aa}")
    if multi:
        print(f"⚠ 一记录命中多个 AA slug（已取 II 最高者）{len(multi)} 组（前 10）:")
        for mid, old, new in multi[:10]:
            print(f"  {mid}: {old} / {new}")
    print("--- 变更记录（前 15）---")
    for mid, a, u, s, slug in sorted(detail, key=lambda x: x[0])[:15]:
        print(f"  {mid[:48]:50s} +{a:2d} 刷新{u:2d} 跳过{s:2d}  (AA slug={slug})")

    if not apply:
        print("[dry-run] 未写入。加 --apply 生效。")
        return

    os.makedirs(BACKUP_DIR, exist_ok=True)
    bk = os.path.join(BACKUP_DIR, f"model_data_v2.pre-d61-aa-{TS}.jsonl")
    shutil.copy2(MAIN, bk)
    with open(MAIN, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n")
    print(f"[apply] 写入新增 {added} / 刷新 {updated} | 备份 -> {os.path.relpath(bk, ROOT)}")


if __name__ == "__main__":
    main()
