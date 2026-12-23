#!/usr/bin/env python3
"""把全站带 data-ok 的测验抽成 review.html 的内嵌题库。

用法：
    python3 tools/build_review_bank.py          # 重新生成
    python3 tools/build_review_bank.py --check  # CI：题库是否最新
"""
import argparse
import html
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REVIEW = ROOT / 'review.html'
QUIZ_RE = re.compile(r'<div class="quiz">(.*?)</div>', re.S)
OPT_RE = re.compile(r'<button class="opt"((?:[^>"\']|"[^"]*"|\'[^\']*\')*)>(.*?)</button>', re.S)
TAG_RE = re.compile(r'<[^>]+>')
BANK_RE = re.compile(r'(<script id="review-bank" type="application/json">)(.*?)(</script>)', re.S)

SECTIONS = {
    '01_hardware_architecture': '01 硬件',
    '02_gpu_programming': '02 GPU 编程',
    '03_ai_cluster_ops': '03 集群运维',
    '04_cloud_native_ai_platform': '04 云原生平台',
    '05_model_training_and_fine_tuning': '05 训练与微调',
    '06_llm_theory_and_fundamentals': '06 LLM 基础',
    '07_rag_and_tools': '07 RAG 与工具',
    '08_agentic_system': '08 Agent',
    '09_inference_system': '09 推理',
    '10_ai_related_course': '10 相关课程',
    '12_video_generation': '12 视频生成',
    '02_npu_programming': '02 NPU 编程',
    '02_dpu_programming': '02 DPU 编程',
    'cert': '认证备考',
    'interview': '面试',
    'ml_basics': 'ML 基础',
}


def clean(text: str) -> str:
    return html.unescape(TAG_RE.sub('', text)).strip()


def page_title(text: str) -> str:
    m = re.search(r'<title>(.*?)</title>', text, re.S)
    if not m:
        return ''
    title = clean(m.group(1))
    return title.split('——')[0].strip()


def extract() -> list:
    bank = []
    for f in sorted(ROOT.glob('*/*.html')):
        if f.name.startswith('.'):
            continue
        rel = str(f.relative_to(ROOT))
        text = f.read_text(errors='ignore')
        title = page_title(text)
        section = SECTIONS.get(rel.split('/')[0], rel.split('/')[0])
        n = 0
        for quiz in QUIZ_RE.findall(text):
            opts = OPT_RE.findall(quiz)
            if len(opts) < 2:
                continue
            items = []
            for attrs, body in opts:
                why = re.search(r'data-why="([^"]*)"', attrs)
                items.append({
                    't': clean(body),
                    'ok': 'data-ok="1"' in attrs,
                    'why': html.unescape(why.group(1)) if why else '',
                })
            if sum(1 for x in items if x['ok']) != 1:
                continue
            pm = re.search(r'<p[^>]*>(.*?)</p>', quiz, re.S)
            q = clean(pm.group(1)) if pm else ''
            q = re.sub(r'^Q\d+\s*·\s*', '', q)
            if not q:
                continue
            n += 1
            bank.append({
                'id': rel + '#q' + str(n),
                'page': rel,
                'section': section,
                'title': title,
                'q': q,
                'options': items,
            })
    return bank


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true')
    args = ap.parse_args()

    bank = extract()
    payload = json.dumps(bank, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    page = REVIEW.read_text()
    m = BANK_RE.search(page)
    if not m:
        print('review.html 里找不到 review-bank 占位块')
        return 2

    current = m.group(2).strip()
    if args.check:
        if current != payload:
            print(f'题库不是最新：当前 {len(current)} 字符，应为 {len(payload)} 字符')
            print('运行 python3 tools/build_review_bank.py 更新')
            return 1
        print(f'题库已是最新：{len(bank)} 题')
        return 0

    page = page[:m.start(2)] + payload + page[m.end(2):]
    REVIEW.write_text(page)
    print(f'已写入 review.html：{len(bank)} 题，{len(payload)} 字符')
    return 0


if __name__ == '__main__':
    sys.exit(main())
