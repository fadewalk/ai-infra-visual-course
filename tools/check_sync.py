#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查「上游 Markdown → 本站可视化页」的同步状态（定时巡检用）。

对应关系不手写：本站每页底部「延伸阅读」链到上游原文，从 HTML 里抽链接即可。
判定不靠时间戳（上游常年全仓格式化，时间戳会天天报红），而是给每个被引用的
上游文件记一个内容哈希基线，之后哈希变了才算「上游改过、本站该跟进」。

用法：
    python3 tools/check_sync.py --init     # 建立/刷新基线（首次或确认追平后）
    python3 tools/check_sync.py            # 巡检：有变化就打印并返回 1
    python3 tools/check_sync.py --all      # 附带报告上游有、本站整块没覆盖的分区
    python3 tools/check_sync.py --json     # 机器可读
    python3 tools/check_sync.py --upstream /path/to/AI-fundamentals
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_UPSTREAM = ROOT.parent / 'ai-fundamentals-docs'
STATE = ROOT / '.sync-state.json'
UP_PATTERNS = [
    re.compile(r'''https://github\.com/ForceInjection/AI-fundamentals/blob/main/([^"'\s)#]+?\.md)'''),
    re.compile(r'https://fadewalk\.github\.io/AI-fundamentals/([^"\'\s)#]+?)\.html'),
]
IGNORE_DIRS = {'hugo', 'img', 'tools', '.github', '.git', 'node_modules', 'papers'}


def digest(path):
    h = hashlib.sha1()
    h.update(path.read_bytes())
    return h.hexdigest()[:16]


def pages():
    for f in sorted(ROOT.glob('*/*.html')):
        yield f


def upstream_refs(html):
    refs = set()
    for pat in UP_PATTERNS:
        for m in pat.finditer(html):
            ref = m.group(1).strip()
            if ref.startswith('http'):
                continue
            refs.add(ref if ref.endswith('.md') else ref + '.md')
    return refs


def scan(upstream):
    """返回 {上游路径: set(引用它的页面)}"""
    refs = {}
    for page in pages():
        for ref in upstream_refs(page.read_text(encoding='utf-8', errors='ignore')):
            refs.setdefault(ref, set()).add(str(page.relative_to(ROOT)))
    return refs


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--upstream', default=str(DEFAULT_UPSTREAM))
    ap.add_argument('--init', action='store_true')
    ap.add_argument('--json', action='store_true')
    ap.add_argument('--all', action='store_true')
    args = ap.parse_args()

    upstream = Path(args.upstream).expanduser().resolve()
    if not upstream.is_dir():
        sys.exit('上游仓库不存在：%s（用 --upstream 指定 clone 路径）' % upstream)

    refs = scan(upstream)
    current = {}
    missing = []
    for ref in sorted(refs):
        p = upstream / ref
        if p.is_file():
            current[ref] = digest(p)
        else:
            missing.append(ref)

    state = {}
    if STATE.exists():
        state = json.loads(STATE.read_text(encoding='utf-8'))
    base = state.get('files', {})

    if args.init or not base:
        STATE.write_text(json.dumps({
            'upstream_sha': state.get('upstream_sha'),
            'files': current,
        }, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print('基线已建立：%d 个上游文件，%d 个页面引用' % (len(current), len(set().union(*refs.values())) if refs else 0))
        return 0

    changed, added = [], []
    for ref, h in current.items():
        if ref not in base:
            added.append(ref)
        elif base[ref] != h:
            changed.append(ref)

    uncovered = {}
    if args.all:
        covered = {r.split('/')[0] for r in current}
        for d in sorted(p for p in upstream.iterdir() if p.is_dir()):
            if d.name in IGNORE_DIRS or d.name.startswith('.'):
                continue
            if d.name not in covered:
                n = len(list(d.rglob('*.md')))
                if n:
                    uncovered[d.name] = n

    if args.json:
        print(json.dumps({'changed': changed, 'added': added,
                          'missing': missing, 'uncovered': uncovered},
                         ensure_ascii=False, indent=1))
    else:
        if changed:
            print('上游改过、本站待跟进：%d 个文件' % len(changed))
            for ref in changed:
                print('  %s  →  %s' % (ref, ', '.join(sorted(refs[ref]))))
        else:
            print('巡检通过：%d 个上游引用均无变化' % len(current))
        if added:
            print('\n新引用（页面新加的链接，已记入基线）：%d' % len(added))
        if missing:
            print('\n上游已删除/改名（页面链接失效）：')
            for ref in missing:
                print('  %s  →  %s' % (ref, ', '.join(sorted(refs[ref]))))
        if uncovered:
            print('\n上游有、本站整块未覆盖：')
            for k, v in uncovered.items():
                print('  %-24s %d 篇' % (k, v))

    # 巡检模式不写盘，避免把「待跟进」悄悄吞掉；确认追平后再 --init
    return 1 if changed else 0


if __name__ == '__main__':
    sys.exit(main())
