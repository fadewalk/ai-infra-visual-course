#!/usr/bin/env python3
"""课程测验体检：检查"看长度/看位置就能猜对"的题目。

规则来自 teach 技能：
- 选项字数尽量一致（本课允许 ±2 字，英文按字符）
- 正确项在 0/1/2 三个位置均匀出现
- 正确项不能总是最长或最短

用法：
    python3 tools/check_quizzes.py            # 只报告
    python3 tools/check_quizzes.py --strict   # 有硬伤时返回 1（可接 CI）
    python3 tools/check_quizzes.py --page 09_inference_system/01_inference_pipeline.html
"""
import argparse
import pathlib
import re
import statistics
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 14 节核心课：3 小时主线，CI 先守住这一圈
CORE_PAGES = [
    '01_hardware_architecture/01_gpu_vs_cpu.html',
    '01_hardware_architecture/02_latency_pyramid.html',
    '04_cloud_native_ai_platform/01_k8s_gpu.html',
    '05_model_training_and_fine_tuning/01_training_loop.html',
    '05_model_training_and_fine_tuning/04_alignment.html',
    '06_llm_theory_and_fundamentals/01_llm_basics.html',
    '06_llm_theory_and_fundamentals/02_transformer.html',
    '07_rag_and_tools/01_rag_basics.html',
    '08_agentic_system/01_agent_basics.html',
    '09_inference_system/01_inference_pipeline.html',
    '09_inference_system/02_parallelism.html',
    'ml_basics/01_ml_map.html',
    'ml_basics/02_neural_network.html',
    'ml_basics/03_rl_basics.html',
]
QUIZ_RE = re.compile(r'<div class="quiz">(.*?)</div>', re.S)
OPT_RE = re.compile(r'<button class="opt"((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>(.*?)</button>', re.S)
TAG_RE = re.compile(r'<[^>]+>')


def clean(text: str) -> str:
    return TAG_RE.sub('', text).strip()


def scan(path: pathlib.Path):
    html = path.read_text(errors='ignore')
    rows = []
    for quiz in QUIZ_RE.findall(html):
        opts = OPT_RE.findall(quiz)
        if len(opts) < 2:
            continue
        items = []
        for attrs, text in opts:
            items.append({
                'len': len(clean(text)),
                'ok': 'data-ok="1"' in attrs,
                'why': 'data-why=' in attrs,
                'text': clean(text),
            })
        if not any(x['ok'] for x in items):
            continue
        correct = next(i for i, x in enumerate(items) if x['ok'])
        c_len = items[correct]['len']
        d_lens = [x['len'] for x in items if not x['ok']]
        ratio = c_len / max(1.0, statistics.mean(d_lens))
        rows.append({
            'correct': correct,
            'ratio': ratio,
            'spread': max(x['len'] for x in items) - min(x['len'] for x in items),
            'lens': [x['len'] for x in items],
            'why': all(x['why'] for x in items),
            'text': items[correct]['text'],
        })
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--strict', action='store_true', help='有硬伤时返回 1')
    ap.add_argument('--page', help='只检查一个源文件，如 09_inference_system/01_inference_pipeline.html')
    ap.add_argument('--core', action='store_true', help='只检查 14 节核心课（42 题）')
    args = ap.parse_args()

    if args.page and args.core:
        print('--page 和 --core 只能二选一')
        return 2
    if args.page:
        files = [ROOT / args.page]
    elif args.core:
        files = [ROOT / p for p in CORE_PAGES]
    else:
        files = sorted(p for p in ROOT.glob('*/*.html') if p.is_file())

    all_rows = []
    bad_pages = []
    for f in files:
        if not f.exists():
            print(f'找不到：{f}')
            return 2
        rows = scan(f)
        if not rows:
            continue
        all_rows.extend(rows)
        worst = max(r['ratio'] for r in rows)
        longest = sum(1 for r in rows if r['ratio'] > 1.6)
        if worst > 2.0 or longest:
            bad_pages.append((worst, str(f.relative_to(ROOT)), len(rows), longest))

    if not all_rows:
        print('没有找到测验。')
        return 0

    total = len(all_rows)
    ratios = [r['ratio'] for r in all_rows]
    max_pos = max(r['correct'] for r in all_rows) + 1
    positions = {i: sum(1 for r in all_rows if r['correct'] == i) for i in range(max_pos)}
    long = sum(1 for r in all_rows if r['ratio'] > 1.3)
    missing_why = sum(1 for r in all_rows if not r['why'])
    spread_bad = sum(1 for r in all_rows if r['spread'] > 2)

    print(f'题目总数：{total}（{len(files)} 个源文件）')
    print(f'正确项/干扰项平均长度比：{statistics.mean(ratios):.2f}（中位数 {statistics.median(ratios):.2f}）')
    print(f'正确项比干扰项平均长 30% 以上：{long} 题（{long / total:.0%}）')
    print('正确项位置分布：' + ' / '.join(f'{i}:{n}（{n / total:.0%}）' for i, n in positions.items()))
    print(f'选项缺 data-why：{missing_why} 题')
    print(f'单题选项长度差 >2 字：{spread_bad} 题')

    if bad_pages:
        print('\n问题最集中的页面：')
        for worst, name, n, cnt in sorted(bad_pages, reverse=True)[:12]:
            print(f'  {worst:4.1f}x  {name}  （{n} 题，{cnt} 题正确项明显最长）')

    hard = (statistics.mean(ratios) > 1.5 or max(positions.values()) / total > 0.6
            or missing_why > 0 or spread_bad > 0)
    if args.strict and hard:
        print('\n未通过：单题选项长度差 >2 字 / 平均长度差过大 / 位置过于集中 / 缺少解释。')
        return 1
    print('\n通过标准：单题选项最大差 ≤2 字，平均长度比 ≤ 1.5，单点位置占比 ≤ 60%，每题有 data-why。')
    return 0


if __name__ == '__main__':
    sys.exit(main())
