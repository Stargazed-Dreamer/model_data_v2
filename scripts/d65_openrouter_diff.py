# -*- coding: utf-8 -*-
"""S0-a · OpenRouter 上架日差集扫描（常驻工具，2026-12-27 D65 立规）。

作用：抓 `openrouter.ai/api/v1/models`，按「上架日 >= 截止日」取近期新增，
再用**归一化后的基础名**回查主库，输出「库内未见」清单 —— 这是 S0 发现扫描的
A 层主入口之一（结构化、可 diff、免鉴权）。

为什么要它（不能只看模型总数变化）：OpenRouter 的 `created` 是**上架日**不是
发布日（实测 LongCat-2.0 发布 06-30 / 上架 07-20，滞后 20 天），所以本脚本
只产出**线索**，发布日必须回官方源定档（见 `docs/跟踪源清单.md` §4 日期口径铁律）。
本脚本同时会把已在库的条目剔除，避免把「库内已有模型的另一个服务档」误报成新模型。

用法:
    # ① 抓取（须加 --ssl-no-revoke，否则本机 HTTPS 一律失败）
    curl -sS --ssl-no-revoke --retry 2 --retry-delay 3 --max-time 90 \
         -A "Mozilla/5.0" -o temp/d<轮>/or_models.json \
         "https://openrouter.ai/api/v1/models"
    # ② 扫描
    PYTHONUTF8=1 python scripts/d65_openrouter_diff.py --since 2026-12-01

输出（stdout 表格 + JSON 清单）：
    temp/d<轮>/or_miss.json   —— 库内未见的近期上架条目（含 OR 原始字段）
"""
import argparse
import datetime
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 归一化时要剥掉的「服务档 / 变体标记」修饰词 —— 它们不代表新模型
STRIP_WORDS = (
    'chat', 'preview', 'thinking', 'high', 'low', 'max', 'medium', 'xhigh',
    'instant', 'online', 'free', 'beta', 'exp', 'experimental', 'latest',
    'base', 'pro', 'flash', 'turbo', 'batch', 'tee',
)


def norm(s):
    """归一化模型名：去修饰词 → 只留字母数字小写。"""
    s = re.sub(r'(?i)\b(' + '|'.join(STRIP_WORDS) + r')\b', ' ', s or '')
    return re.sub(r'[^a-z0-9]+', '', s.lower())


def cdate(m):
    """OpenRouter created 字段：整数时间戳或字符串，统一成 YYYY-MM-DD。"""
    c = m.get('created')
    if isinstance(c, (int, float)):
        return datetime.datetime.utcfromtimestamp(c).strftime('%Y-%m-%d')
    return c or ''


def load_main(main_path):
    recs = []
    for line in open(main_path, encoding='utf-8'):
        line = line.strip()
        if line:
            recs.append(json.loads(line))
    return recs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--raw', default=os.path.join(ROOT, 'temp', 'd65', 'or_models.json'),
                    help='OpenRouter models JSON 快照路径')
    ap.add_argument('--main', default=os.path.join(ROOT, 'model_data_v2.jsonl'))
    ap.add_argument('--since', default='2026-12-01', help='只看上架日 >= 此值的条目')
    ap.add_argument('--out', default='', help='库内未见清单的输出 JSON 路径')
    a = ap.parse_args()

    if not os.path.exists(a.raw):
        raise SystemExit(f'快照不存在: {a.raw}\n请先按本文件头部注释的 curl 命令抓取。')

    orj = json.load(open(a.raw, encoding='utf-8'))
    rows = orj.get('data') or []
    recs = load_main(a.main)
    print(f'OpenRouter 模型 {len(rows)} 个；主库 {len(recs)} 条')

    main_norm = set()
    for r in recs:
        b = r.get('basic_info') or {}
        mid = r.get('model_id') or ''
        seg = mid.split(':')[1] if ':' in mid else mid
        for s in (b.get('full_name'), seg, mid):
            if s:
                main_norm.add(norm(s))

    recent = [m for m in rows if cdate(m) >= a.since]
    recent.sort(key=cdate)
    print(f'上架日 >= {a.since}：{len(recent)} 条')

    miss = []
    for m in recent:
        ident = m.get('id') or ''
        base = ident.split('/')[-1]
        if norm(base) in main_norm:
            continue
        miss.append(m)

    print(f'库内未见：{len(miss)} 条\n')
    for m in miss:
        p = m.get('pricing') or {}
        print(f"{cdate(m)}  {m.get('id')}")
        print(f"          ctx={m.get('context_length')} "
              f"in={p.get('prompt')} out={p.get('completion')} "
              f"cache_read={p.get('input_cache_read')} hf={m.get('hugging_face_id')}")

    out = a.out or os.path.join(ROOT, 'temp', 'or_miss.json')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        json.dump(miss, f, ensure_ascii=False, indent=1)
    print(f'\nsaved -> {os.path.relpath(out, ROOT)}')


if __name__ == '__main__':
    sys.exit(main())
