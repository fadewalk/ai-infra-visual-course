#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""课程更新日志生成器（Hugo + OINK 版）。

用法：
    python3 tools/gen_changelog.py                            # 只用本仓提交历史
    python3 tools/gen_changelog.py --upstream /tmp/upstream    # 追加上游动态

产物：hugo/content/changelog/index.md + body.txt，样式与正文按课程页的统一规则作用域化。
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lesson_page  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BUNDLE = ROOT / 'hugo' / 'content' / 'changelog'

UPSTREAM_URL = 'https://github.com/ForceInjection/AI-fundamentals'
UPSTREAM_SITE = 'https://fadewalk.github.io/AI-fundamentals/'

PALETTE = ['#2563eb', '#059669', '#d97706', '#7c3aed', '#0891b2', '#dc2626']

TYPE_META = {
    'feat': ('功能', '#059669'),
    'docs': ('文档', '#2563eb'),
    'fix': ('修复', '#dc2626'),
    'chore': ('维护', '#6b7280'),
    'other': ('其他', '#d97706'),
}

CSS = """
:root{
  --bg:#f6f7f9; --fg:#1a1d23; --muted:#5c6470; --card:#ffffff; --border:#e2e5ea;
  --blue:#2563eb; --green:#059669; --orange:#d97706; --red:#dc2626; --chip:#eef1f5;
}
.clog-day{font-size:13.5px;margin:22px 0 6px;color:var(--fg);font-weight:600}
.clog-card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:4px 16px}
.clog-row{display:flex;gap:10px;align-items:baseline;padding:7px 0;border-bottom:1px dashed var(--border)}
.clog-row:last-child{border-bottom:none}
.clog-sha{font-size:11px;color:var(--muted);white-space:nowrap;text-decoration:none}
.clog-tag{font-size:11px;border-radius:999px;padding:0 9px;white-space:nowrap;border:1px solid currentColor}
.clog-desc{font-size:13.5px}
.clog-foot{margin-top:40px;padding-top:12px;border-top:1px solid var(--border);font-size:12px;color:var(--muted)}
"""


def git_log(cwd='.'):
    out = subprocess.run(
        ['git', 'log', '--date=short', '--pretty=format:%ad%x09%h%x09%s'],
        capture_output=True, text=True, cwd=cwd).stdout
    entries = []
    for line in out.splitlines():
        parts = line.split('\t', 2)
        if len(parts) != 3:
            continue
        date, sha, subj = parts
        m = re.match(r'^(\w+)(?:\(([^)]*)\))?:\s*(.*)', subj)
        entries.append({
            'date': date,
            'sha': sha,
            'typ': m.group(1) if m else 'other',
            'scope': (m.group(2) if m else '') or '',
            'desc': html.escape(m.group(3) if m else subj),
        })
    return entries


def page_count():
    return len(list((ROOT / 'hugo' / 'content').glob('**/body.txt')))


def _by_date(entries):
    grouped = {}
    for e in entries:
        grouped.setdefault(e['date'], []).append(e)
    return grouped


def _rows(entries):
    rows = []
    for e in entries:
        label, color = TYPE_META.get(e['typ'], TYPE_META['other'])
        scope = ''
        if e['typ'] == 'other':
            scope = '<span style="color:var(--muted)">[%s]</span> ' % html.escape(e['typ'])
        rows.append(
            '<div class="clog-row"><span class="clog-sha">%s</span>'
            '<span class="clog-tag" style="color:%s">%s</span>'
            '<span class="clog-desc">%s%s</span></div>' % (e['sha'], color, label, scope, e['desc']))
    return '\n'.join(rows)


def render_up(entries):
    if not entries:
        return ''
    out = ['<h2>📡 上游知识库动态</h2>',
           '<p style="font-size:12px;color:var(--muted);margin:0 0 12px">上游 '
           'ForceInjection/AI-fundamentals 最近 80 条提交——「哪些是新增」以这里为准；'
           '深入阅读走 <a href="%s">镜像站</a>（源文件零改动、导航增强）。</p>' % UPSTREAM_SITE]
    grouped = _by_date(entries)
    for date in sorted(grouped, reverse=True):
        rows = []
        for e in grouped[date]:
            scope = e['scope'] or e['typ']
            color = PALETTE[sum(ord(c) for c in scope) % len(PALETTE)]
            rows.append(
                '<div class="clog-row">'
                '<a class="clog-sha" href="%s/commit/%s">%s</a>'
                '<span class="clog-tag" style="color:%s">%s</span>'
                '<span class="clog-desc">%s</span></div>'
                % (UPSTREAM_URL, e['sha'], e['sha'], color, html.escape(scope), e['desc']))
        out.append('<p class="clog-day">%s</p>' % date)
        out.append('<div class="clog-card">%s</div>' % '\n'.join(rows))
    return '\n'.join(out)


def render_body(entries, up_entries):
    grouped = _by_date(entries)
    parts = ['<p style="font-size:13px;color:var(--muted)">本站 %d 个提交 · 最近更新 %s · '
             '当前 %d 个页面 · 上游动态 %d 条</p>'
             % (len(entries), entries[0]['date'] if entries else '–', page_count(), len(up_entries))]
    up = render_up(up_entries)
    if up:
        parts.append(up)

    parts.append('<h2>本站更新</h2>')
    for date in sorted(grouped, reverse=True):
        parts.append('<p class="clog-day">%s</p>' % date)
        parts.append('<div class="clog-card">%s</div>' % _rows(grouped[date]))

    parts.append('<p class="clog-foot">本页由 <code>tools/gen_changelog.py</code> 从 git 提交历史'
                 '自动生成；课程更新后运行该脚本重新生成。</p>')
    return '\n'.join(parts)


def main():
    up_path = None
    if '--upstream' in sys.argv:
        up_path = sys.argv[sys.argv.index('--upstream') + 1]

    entries = git_log()
    up_entries = git_log(cwd=up_path)[:80] if up_path else []

    front = {
        'title': '更新日志',
        'linkTitle': '更新日志',
        'description': '本站提交历史与上游知识库动态，由 git 历史自动生成。',
        'weight': 220,
        'type': 'docs',
        'page_width': 'normal',
        'pager': False,
        'toc_hide': True,
        'aliases': ['/changelog.html'],
    }
    lines = ['---']
    for key, value in front.items():
        if isinstance(value, bool):
            lines.append('%s: %s' % (key, 'true' if value else 'false'))
        elif isinstance(value, int):
            lines.append('%s: %d' % (key, value))
        elif isinstance(value, list):
            lines.append('%s:' % key)
            lines.extend('  - %s' % json.dumps(v, ensure_ascii=False) for v in value)
        else:
            lines.append('%s: %s' % (key, json.dumps(value, ensure_ascii=False)))
    lines += ['---', '', '{{< raw-lesson >}}', '']

    BUNDLE.mkdir(parents=True, exist_ok=True)
    (BUNDLE / 'index.md').write_text('\n'.join(lines), encoding='utf-8')
    (BUNDLE / 'body.txt').write_text(
        lesson_page.wrap(CSS, render_body(entries, up_entries)), encoding='utf-8')

    print('changelog: 本站 %d 提交 / 上游 %d 条 / %d 页'
          % (len(entries), len(up_entries), page_count()))


if __name__ == '__main__':
    main()
