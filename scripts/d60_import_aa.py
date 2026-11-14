# -*- coding: utf-8 -*-
"""D60 · 导入 Artificial Analysis 2026-11-14 快照的 0-1 单项分。

背景：D60 抓到当前 AA 榜单页（981 条模型，页面标注
`Artificial Analysis Intelligence Index v5.0.1`），旧 `temp/d40_aa_models.json`
只是 09-14 基线副本（内容截止 2026-09-07），不能当 10-30 快照使用。

本脚本只做一件事：把当前 AA 的 **0-1 单项跑分**补进主库 `benchmarks.independent`。
口径（保守）：
  ① 仅 exact 匹配（canon 完全相等），不做 fuzzy；避免 command-a-plus 类误配。
  ② 只补 `independent` 为空的记录；另外对 D60 目标模型（MiMo 2.6 / M3.1 /
     Hy4 / Inkling 2）做定向补录，即使已有一条 T3 私榜分也补 AA 单项分。
  ③ 不导入 `intelligenceIndex` / `omniscience` 等复合指数：它们不是 0-1 准确率，
     混入会污染跨模型对比；综合指数只留在 AA 原始快照中，另行标注版本。
  ④ 不导入 Elo 类字段（aa-briefcase / gdpval-aa-normalized / aa-3d / code2video-aa）。
  ⑤ 只导入能明确映射到库内已有 benchmark 名的键。

用法：
  python scripts/d60_import_aa.py [--aa <path>] [--apply]
  缺省 dry-run；--apply 前自动备份主库。
"""
import json
import os
import re
import sys
import shutil
import datetime
import collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AA_PATH = os.path.join(ROOT, 'temp', 'd60', 'aa_models_20261114.json')
MAIN = os.path.join(ROOT, 'model_data_v2.jsonl')
BACKUP_DIR = os.path.join(ROOT, 'backups')
COLLECTED = '2026-11-14'
TS = datetime.datetime.now().strftime('%Y%m%d-%H%M%S')

TARGETS = {
    'xiaomi:mimo-v2.6-pro:base',
    'xiaomi:mimo-v2.6-flash:base',
    'minimax:minimax-m3.1-flash:base',
    'tencent:hunyuan-hy4-preview:base',
    'tencent:hunyuan-hy4:base',
    'thinking-machines:inkling-2-small:base',
}

# 只收能明确映射到库内已有 benchmark 名、且值域确为 0-1 的 AA scores 键。
# 不收录：gdpval-aa-normalized（-402~1866）、aa-briefcase（0~1816）、
#         aa-3d / code2video-aa（Elo 类）、gdp-pdf / hle-diamond / critpt-v2-hard /
#         terminal-bench-science / frontiercode* / tau3-banking / livecodebench /
#         healthbench* / mlcr-aa / mka / vials-aa / itbench-aa（口径未确认或非同名）。
BENCH_MAP = {
    'gpqa-diamond': 'GPQA Diamond',
    'humanitys-last-exam': "Humanity's Last Exam",
    'critpt': 'CritPt',
    'ifbench': 'IFBench',
    'artificial-analysis-long-context-reasoning': 'LCR (Long-Context Reasoning)',
    'omniscience-accuracy': 'Omniscience Accuracy',
    'omniscience-non-hallucination': 'Omniscience Non-Hallucination',
    'terminalbench-hard': 'Terminal-Bench Hard',
    'tau2-bench': 'Tau2-Bench',
    'scicode': 'SciCode',
    'terminalbench-2-1': 'Terminal-Bench 2.1',
    'mmmu-pro': 'MMMU-Pro',
    'terminalbench-4-0': 'Terminal-Bench 4.0',
    'apex-agents-aa': 'APEX-Agents',
    'aa-analyst-agent': 'AnalystAgent',
    'automationbench-aa': 'AutomationBench-AA',
    'aime-2025': 'AIME 2025',
}

STRIP_SUFFIX = ('-chat', '-instruct', '-it', '-thinking', '-think', '-non-thinking',
                '-none', '-online', '-base', '-bf16', '-fp8')
VENDOR_PREFIX = ('claude', 'openai', 'google', 'deepmind', 'anthropic', 'meta', 'llama',
                 'xai', 'mistral', 'mixtral', 'cohere', 'nvidia', 'microsoft', 'amazon',
                 'alibaba', 'qwen', 'deepseek', 'baidu', 'zhipu', 'moonshot', 'kimi',
                 'tencent', 'hunyuan', 'huawei', 'meituan', 'xiaomi', 'minimax', 'stepfun',
                 'inclusionai', 'ibm', 'allenai', 'liquid', 'sakana', 'yi')
EFFORT_SUFFIX = re.compile(r'-(minimal|low|medium|high|xhigh|max|default-fallback|'
                           r'with-fallback|non-reasoning|reasoning)$', re.I)


def canon(s):
    """与 d40_aa_import.py 完全一致的精确归一；只用于 exact 匹配。"""
    s = (s or '').lower().strip()
    s = re.sub(r'\(.*?\)', ' ', s)
    s = re.sub(r'[_/\s]+', '-', s)
    s = re.sub(r'(\d)\.(\d)', r'\1-\2', s)
    s = re.sub(r'[^a-z0-9\u4e00-\u9fff-]', '', s)
    s = re.sub(r'-+', '-', s).strip('-')
    parts = s.split('-')
    while parts and parts[0] in VENDOR_PREFIX:
        parts.pop(0)
    s = '-'.join(parts)
    ch = True
    while ch:
        ch = False
        for suf in STRIP_SUFFIX:
            if s.endswith(suf) and len(s) > len(suf) + 2:
                s = s[:-len(suf)].strip('-')
                ch = True
        m = EFFORT_SUFFIX.search(s)
        if m and len(s) > len(m.group(0)) + 2:
            s = s[:m.start()].strip('-')
            ch = True
    return s


def main():
    apply = '--apply' in sys.argv
    aa_path = AA_PATH
    if '--aa' in sys.argv:
        i = sys.argv.index('--aa')
        if i + 1 < len(sys.argv):
            aa_path = sys.argv[i + 1]

    aa = json.load(open(aa_path, encoding='utf-8'))
    rows = [json.loads(l) for l in open(MAIN, encoding='utf-8') if l.strip()]

    aa_by = {}
    for o in aa:
        c = canon(o.get('slug') or '')
        if not c:
            continue
        prev = aa_by.get(c)
        if prev is None or (o.get('intelligenceIndex') or -1) > (prev.get('intelligenceIndex') or -1):
            aa_by[c] = o

    main_by = collections.defaultdict(dict)
    for r in rows:
        mid = r.get('model_id') or ''
        fam = mid.split(':')[1] if ':' in mid else mid
        fn = (r.get('basic_info') or {}).get('full_name') or ''
        for src in (fam, fn):
            c = canon(src)
            if c:
                main_by[c][id(r)] = r

    # 一条主库记录可能命中多个 AA slug；取 intelligenceIndex 最高者，避免重复补。
    pairs = {}
    multi = []
    for c, o in aa_by.items():
        for r in main_by.get(c, {}).values():
            rid = id(r)
            prev = pairs.get(rid)
            if prev is None or (o.get('intelligenceIndex') or -1) > (prev[1].get('intelligenceIndex') or -1):
                if prev is not None:
                    multi.append((r.get('model_id'), prev[1].get('slug'), o.get('slug')))
                pairs[rid] = (r, o, c)

    plan = []
    for rid, (r, o, c) in pairs.items():
        mid = r.get('model_id') or ''
        ind = (r.get('benchmarks') or {}).get('independent') or []
        if ind and mid not in TARGETS:
            continue
        items = []
        for key, bname in BENCH_MAP.items():
            v = (o.get('scores') or {}).get(key)
            if not isinstance(v, (int, float)) or not (0 <= v <= 1):
                continue
            if any(e.get('benchmark') == bname for e in ind):
                continue
            url = f'https://artificialanalysis.ai/models/{o.get("slug")}'
            items.append({
                'benchmark': bname,
                'score': round(float(v), 4),
                'score_type': 'accuracy',
                'config': f'AA {COLLECTED} 快照',
                'date': COLLECTED,
                'source_url': url,
                'source_type': '独立评测平台',
                'source_site': 'Artificial Analysis',
                'confidence': 'T1',
                'gap_to_self_reported': None,
                'notes': (f'Artificial Analysis 榜单快照（抓取日 {COLLECTED}；AA 为滚动更新，'
                          f'无固定评测日）；AA 模型页：{url}；本条目只取 0-1 单项分，'
                          f'不含 AA 综合指数；同一 benchmark 的旧快照/自报分未合并，'
                          f'跨源不可直接混比。'),
            })
        if items:
            plan.append((r, o, items))

    print(f'AA 条数: {len(aa)} | exact 匹配记录: {len(pairs)}')
    print(f'可补记录: {len(plan)} | 新增 independent 条目: {sum(len(x[2]) for x in plan)}')
    if multi:
        print(f'⚠ 一记录命中多个 AA slug（已取 II 最高者）{len(multi)} 组:')
        for mid, old, new in multi[:10]:
            print(f'  {mid}: {old} / {new}')
    print()
    print('--- 目标模型 ---')
    for r, o, items in plan:
        mid = r.get('model_id') or ''
        if mid in TARGETS:
            print(f'  {mid[:44]:46s} {len(items):2d} 项  (AA slug={o.get("slug")}, II={o.get("intelligenceIndex")})')
            for it in items:
                print(f'      {it["benchmark"]}: {it["score"]}')
    print()
    print('--- 前 12 条记录 ---')
    for r, o, items in sorted(plan, key=lambda x: x[0].get('model_id') or '')[:12]:
        print(f'  {(r.get("model_id") or "")[:44]:46s} +{len(items):2d} 项  (AA slug={o.get("slug")})')

    if not apply:
        print()
        print('[dry-run] 未写入。加 --apply 生效。')
        return

    os.makedirs(BACKUP_DIR, exist_ok=True)
    bk = os.path.join(BACKUP_DIR, f'model_data_v2.pre-d60-aa-{TS}.jsonl')
    shutil.copy2(MAIN, bk)
    n = 0
    for r, o, items in plan:
        b = r.setdefault('benchmarks', {})
        b.setdefault('independent', []).extend(items)
        m = r.setdefault('meta', {})
        su = m.get('source_urls') or []
        u = f'https://artificialanalysis.ai/models/{o.get("slug")}'
        if u not in su:
            su.append(u)
        m['source_urls'] = su
        n += len(items)
    with open(MAIN, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(json.dumps(x, ensure_ascii=False) for x in rows) + '\n')
    print(f'[apply] 写入 independent 条目 {n} 条 | 备份 -> {os.path.relpath(bk, ROOT)}')


if __name__ == '__main__':
    main()
