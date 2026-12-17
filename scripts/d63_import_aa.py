# -*- coding: utf-8 -*-
"""D63 · 用 Artificial Analysis 2026-12-17 快照（页面已改版为 initialModels 单层结构）刷新主库 AA 单项分。

与 D62 的区别：
  1) 数据源路径 / COLLECTED 日期 / 备份前缀；
  2) AA 页面 2026-12-17 改版：`releases` 数组与 `releaseDate` 字段消失，改为 `initialModels`
     单层数组（299 条模型行，同 slug 多档 suffix 如 Low/Medium/.../Max），故快照页日期
     直接取抓取日 2026-12-17（页面已无可读的发布日）；配对仍按 slug canon 取 II 最高档；
  3) 新增 SLUG_TARGET_RESTRICT：AA 改版后 `deepseek-v4-1-flash` 只挂 1214 这一代
     （名称 "DeepSeek V4.1 Flash 1214 (Max)"），但主库 base / 1017 / 1214 三行 canon 相同，
     必须限定只写主库 1214 行，避免把 1214 的分数写到 base / 1017；
  4) 其余口径完全沿用 D62（就地刷新 AA 来源条目、不追加非 AA 同名分、不导综合指数 / Elo 类）。

用法：
  python scripts/d63_import_aa.py [--aa <path>] [--apply]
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
AA_PATH = os.path.join(ROOT, "temp", "d63", "aa_models.json")
MAIN = os.path.join(ROOT, "model_data_v2.jsonl")
BACKUP_DIR = os.path.join(ROOT, "backups")
COLLECTED = "2026-12-17"
AA_SNAPSHOT_PAGE = "2026-12-17"  # AA 改版后无 releaseDate 字段，快照页日期取抓取日
TS = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

# slug canon 后 -> 额外可匹配的主库家族 canon（仅用于已知的命名差异）
SLUG_ALIAS = {}

# slug canon 后 -> 只允许写入的 model_id 白名单（命中多行同 canon 时的定向约束）
# 注意：canon 会剥掉 VENDOR_PREFIX（deepseek 在列），所以 slug "deepseek-v4-1-flash" 的 canon 是
# "v4-1-flash"（不是 "deepseek-v4-1-flash"）；且 EFFORT_SUFFIX 会把 `-max` 尾缀剥掉，导致
# deepseek-v4.1-flash:base / :1017 / :1214 / -max:base 四行同 canon，必须限定只写 1214 行。
SLUG_TARGET_RESTRICT = {
    "v4-1-flash": {"deepseek:deepseek-v4.1-flash:1214"},
}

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

NEW_IDS = (
    "openai:gpt-6.3-astra:base",
    "meta:muse-ember-1.1:base",
    "deepseek:deepseek-v4.1-flash:1214",
    "microsoft:mai-code-2:base",
    "microsoft:mai-code-2.1:base",
    "nex-agi:nex-n3-flash-preview:base",
    "nanbeige-llm-lab:nanbeige4.3-3b:base",
    "upstage:solar-mini-4.5:base",
)


def canon(s):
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
        targets = [c] + [a for a in SLUG_ALIAS.get(c, []) if a in main_by]
        restrict = SLUG_TARGET_RESTRICT.get(c)
        for tc in targets:
            for r in main_by.get(tc, {}).values():
                if restrict is not None and r.get("model_id") not in restrict:
                    continue
                rid = id(r)
                prev = pairs.get(rid)
                if prev is None or (o.get("intelligenceIndex") or -1) > (prev[1].get("intelligenceIndex") or -1):
                    if prev is not None:
                        multi.append((r.get("model_id"), prev[1].get("slug"), o.get("slug")))
                    pairs[rid] = (r, o, tc)

    added = updated = unchanged = skipped_non_aa = 0
    records_changed = 0
    detail = []
    for rid, (r, o, c) in pairs.items():
        ind = (r.get("benchmarks") or {}).get("independent")
        if ind is None:
            r.setdefault("benchmarks", {})["independent"] = []
            ind = r["benchmarks"]["independent"]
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
                skipped_non_aa += 1
                rec_skip += 1
            elif any(e.get("benchmark") == bname for e in ind):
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
    print("--- 本轮新增的 8 条 ---")
    for mid in NEW_IDS:
        d = [x for x in detail if x[0] == mid]
        print(f"  {mid:44s} {'+%d 刷新%d (slug=%s)' % (d[0][1], d[0][2], d[0][4]) if d else 'NO MATCH'}")

    if not apply:
        print("[dry-run] 未写入。加 --apply 生效。")
        return

    os.makedirs(BACKUP_DIR, exist_ok=True)
    bk = os.path.join(BACKUP_DIR, f"model_data_v2.pre-d63-aa-{TS}.jsonl")
    shutil.copy2(MAIN, bk)
    with open(MAIN, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n")
    print(f"[apply] 写入新增 {added} / 刷新 {updated} | 备份 -> {os.path.relpath(bk, ROOT)}")


if __name__ == "__main__":
    main()