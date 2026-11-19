# -*- coding: utf-8 -*-
"""D61 · Arena 11-11 变体补充：把榜单「只有 max/high 档」的两个默认档记录补上。

背景：`d60_import_arena_elo.py` 的保守变体规则是「主库无 thinking 标记 ⇒ 只取
无变体条」。但这两条记录本身就是默认 thinking 档，且榜单只发布了该档：
  - `google:gemini-4-hydrogen:base`：官方默认 high（thinking levels low/medium/high/xhigh），
    Arena 11-11 仅列 `Gemini 4 Hydrogen (high)`；
  - `moonshot:kimi-k3.1-pro:base`：官方 FAQ 明确 always thinking、默认 max，
    Arena 11-11 仅列 `Kimi K3.1 Pro (max)`。
因此按显式白名单追加，不做通用放宽；notes 写明“base 记录按该默认档代表”。

用法：python scripts/d61_import_arena_supplement.py [--raw <path>] [--apply]
缺省 dry-run；--apply 自动备份主库。
"""
import datetime
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "temp", "d61", "arena_raw_20261119.json")
MAIN = os.path.join(ROOT, "model_data_v2.jsonl")
BACKUP_DIR = os.path.join(ROOT, "backups")
SNAPSHOT = "2026-11-11"
TS = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")

TARGETS = {
    "google:gemini-4-hydrogen:base": {
        "text": "Gemini 4 Hydrogen (high)",
        "coding": "Gemini 4 Hydrogen (High)",
        "math": "Gemini 4 Hydrogen (High)",
    },
    "moonshot:kimi-k3.1-pro:base": {
        "text": "Kimi K3.1 Pro (max)",
        "coding": "Kimi K3.1 Pro (max)",
    },
}

CAT_URL = {
    "text": "https://www.datalearner.com/leaderboards/external/text-generation",
    "coding": "https://www.datalearner.com/leaderboards/external/text-generation-coding",
    "math": "https://www.datalearner.com/leaderboards/external/math-generation",
}


def parse_ci(ci):
    if not ci:
        return None
    m = re.search(r"([\d.]+)", str(ci))
    return float(m.group(1)) if m else None


def main():
    apply = "--apply" in sys.argv
    raw_path = RAW
    if "--raw" in sys.argv:
        i = sys.argv.index("--raw")
        if i + 1 < len(sys.argv):
            raw_path = sys.argv[i + 1]
    raw = json.load(open(raw_path, encoding="utf-8"))
    rows = [json.loads(l) for l in open(MAIN, encoding="utf-8") if l.strip()]
    by_id = {r.get("model_id"): r for r in rows}

    plan = []
    for mid, cats in TARGETS.items():
        r = by_id.get(mid)
        if not r:
            print(f"SKIP missing record {mid}")
            continue
        arena = r.setdefault("benchmarks", {}).setdefault("arena_elo", [])
        for cat, name in cats.items():
            hit = next((x for x in raw[cat]["rows"] if x.get("modelName") == name), None)
            if not hit:
                print(f"SKIP missing row {cat} / {name}")
                continue
            if any(e.get("sub_benchmark") == cat and e.get("date") == SNAPSHOT for e in arena):
                print(f"SKIP exists {mid} / {cat} / {SNAPSHOT}")
                continue
            variant = "max" if "(max)" in name.lower() else "high"
            plan.append((r, cat, hit, variant))

    for r, cat, hit, variant in plan:
        entry = {
            "sub_benchmark": cat,
            "score": float(hit.get("score")),
            "date": SNAPSHOT,
            "source_url": CAT_URL[cat],
            "source_type": "LMArena 镜像（DataLearner），原始来源 LM Arena",
            "confidence": "T1",
            "is_primary": True,
            "rank": hit.get("rank"),
            "votes": hit.get("votes"),
            "ci_95": parse_ci(hit.get("ci")),
            "notes": (f"Arena Elo 原始分（Bradley-Terry），快照 {SNAPSHOT}（DataLearner 镜像 LM Arena）；"
                      f"榜单内排名第 {hit.get('rank')} / 该类别共 {len(raw[cat]['rows'])} 条；"
                      f"变体口径：主库 base 记录即默认 {variant} 档（官方/榜单只发布该档），"
                      f"按该档代表记录；不是另立 variant 行；来源为第三方镜像，非一手 arena.ai。"),
        }
        r["benchmarks"]["arena_elo"].append(entry)
        print(f"ADD {r.get('model_id')} / {cat} / elo={entry['score']} rank={entry['rank']} votes={entry['votes']}")

    print(f"TOTAL {len(plan)}")
    if not apply:
        print("[dry-run] 未写入。加 --apply 生效。")
        return
    os.makedirs(BACKUP_DIR, exist_ok=True)
    bk = os.path.join(BACKUP_DIR, f"model_data_v2.pre-d61-arena-supplement-{TS}.jsonl")
    shutil.copy2(MAIN, bk)
    with open(MAIN, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in rows) + "\n")
    print(f"[apply] 写入 {len(plan)} 条 | 备份 -> {os.path.relpath(bk, ROOT)}")


if __name__ == "__main__":
    main()
