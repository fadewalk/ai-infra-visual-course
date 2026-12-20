#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成课程站概念搜索索引 hugo/static/search-index.json。

覆盖：课程页（来自 assets/nav.js 的 CH / EXTRA）+ 术语图鉴 90 条。
同时把根目录 assets/search.js 同步到 hugo/static/assets/search.js。
"""
import html
import json
import re
import shutil
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HUGO = ROOT / 'hugo'
OUT = HUGO / 'static' / 'search-index.json'
SEARCH_JS_SRC = ROOT / 'assets' / 'search.js'
SEARCH_JS_DST = HUGO / 'static' / 'assets' / 'search.js'

CAT_NAME = {
    'hw': '硬件与互连',
    'prog': 'GPU 编程',
    'train': '训练',
    'infer': '推理',
    'ops': '调度与运维',
}
ASCII_WORD = re.compile(r'[A-Za-z][A-Za-z0-9_./:+-]{1,32}')


def unique(items, limit=None):
    out, seen = [], set()
    for x in items:
        x = re.sub(r'\s+', ' ', html.unescape(str(x))).strip()
        if not x:
            continue
        k = x.lower()
        if k in seen:
            continue
        seen.add(k)
        out.append(x)
        if limit and len(out) >= limit:
            break
    return out


def clean_text(s):
    s = re.sub(r'<[^>]+>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()


def load_nav():
    script = r"""
const fs = require('fs');
const src = fs.readFileSync(process.argv[1], 'utf8');
const chStart = src.indexOf('function P(');
const stagesStart = src.indexOf('var STAGES');
const stagesEnd = src.indexOf('];', stagesStart) + 2;
const extraStart = src.indexOf('var EXTRA');
const extraEnd = src.indexOf('];', extraStart) + 2;
const code = src.slice(chStart, stagesStart) + src.slice(stagesStart, stagesEnd) + src.slice(extraStart, extraEnd);
const fn = new Function('UP', 'ROOT', code + ';return {CH: CH, STAGES: STAGES, EXTRA: EXTRA};');
process.stdout.write(JSON.stringify(fn('https://github.com/ForceInjection/AI-fundamentals/blob/main/', '/')));
"""
    out = subprocess.run(['node', '-e', script, str(ROOT / 'assets' / 'nav.js')], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def load_terms():
    script = r"""
const fs = require('fs');
const h = fs.readFileSync(process.argv[1], 'utf8');
const start = h.indexOf('var T=[');
const end = h.indexOf('\n  ];', start);
if (start < 0 || end < 0) throw new Error('T array not found');
const code = h.slice(start, end + 4) + '; return T;';
process.stdout.write(JSON.stringify(new Function(code)()));
"""
    out = subprocess.run(['node', '-e', script, str(ROOT / 'glossary.html')], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def route(p):
    p = p.strip()
    if p.startswith('http://') or p.startswith('https://'):
        return p
    p = p.lstrip('/')
    if p.endswith('.html'):
        p = p[:-5]
    return p + '/'


def extract_page_keywords(src_path):
    f = ROOT / src_path
    if not f.exists():
        return []
    raw = f.read_text(encoding='utf-8')
    raw = re.sub(r'<script\b[^>]*>.*?</script>', ' ', raw, flags=re.S | re.I)
    raw = re.sub(r'<style\b[^>]*>.*?</style>', ' ', raw, flags=re.S | re.I)
    heads = [clean_text(x) for x in re.findall(r'<h[1-4][^>]*>(.*?)</h[1-4]>', raw, re.S | re.I)]
    pills = [clean_text(x) for x in re.findall(r'<(?:span|div)[^>]*class="[^"]*(?:pill|tag)[^"]*"[^>]*>(.*?)</(?:span|div)>', raw, re.S | re.I)]
    strong = [clean_text(x) for x in re.findall(r'<(?:strong|b)[^>]*>(.*?)</(?:strong|b)>', raw, re.S | re.I)]
    codes = []
    for x in re.findall(r'<code[^>]*>(.*?)</code>', raw, re.S | re.I):
        t = clean_text(x)
        if 2 <= len(t) <= 32 and '\n' not in t and '<' not in t:
            codes.append(t)
    kws = []
    for x in heads + pills + strong + codes:
        if not x or len(x) > 26:
            continue
        if '{' in x or '}' in x or 'function' in x or re.search(r'[，。；！？]', x):
            continue
        kws.append(x)
    # 从大标题和描述中抽英文缩写，保证 vLLM / TTFT / PD 等能命中
    return unique(kws, limit=70)


def build_lesson_entries(nav):
    entries = []
    seen = set()
    order = {p: i for i, p in enumerate([''])}  # noqa

    def add(d, chapter, no, kind):
        p = d.get('p', '')
        if not p or p in seen:
            return
        seen.add(p)
        title = d.get('t', '').strip()
        desc = (d.get('d') or '').strip()
        src = (d.get('src') or '').strip()
        kws = [title, src]
        kws += extract_page_keywords(p)
        kws += ASCII_WORD.findall(title + ' ' + desc + ' ' + src)
        entries.append({
            'id': 'course:lesson:' + route(p).replace('/', ':').strip(':'),
            'site': 'course',
            'type': 'lesson',
            'title': title,
            'sub': (('%s · ' % no) if no else '') + chapter + ' · ' + (kind or d.get('k', '课程')),
            'def': desc,
            'kw': unique(kws, limit=80),
            'path': route(p),
            '_boost': 0.95 + (0.08 if d.get('k') in ('课', '实验') else 0),
        })

    for group in nav.get('CH', []):
        for d in group.get('pages', []):
            if d.get('ref'):
                continue
            add(d, group.get('name', ''), group.get('no', ''), d.get('k', ''))
    for d in nav.get('EXTRA', []):
        if d.get('p') == 'glossary.html':
            continue  # 由术语图鉴条目覆盖
        add(d, '参考', '', d.get('k', '参考'))
    return entries


def build_term_entries():
    terms = load_terms()
    entries = []
    for i, t in enumerate(terms):
        name = t.get('n', '').strip()
        en = t.get('e', '').strip()
        cat = CAT_NAME.get(t.get('c', ''), '术语')
        desc = (t.get('d') or '').strip()
        ana = (t.get('a') or '').strip()
        kws = unique([name, en, cat] + ASCII_WORD.findall(name + ' ' + en), limit=30)
        links = []
        l = (t.get('l') or '').strip()
        if l:
            parts = l.split('|')
            href = parts[0].strip()
            label = parts[1].strip() if len(parts) > 1 else '相关课程'
            if href.startswith('http'):
                links.append({'label': label, 'url': href})
            else:
                links.append({'label': label, 'site': 'course', 'path': route(href)})
        entries.append({
            'id': 'course:term:%d' % i,
            'site': 'course',
            'type': 'term',
            'title': name,
            'sub': '术语图鉴 · ' + cat + (' · ' + en if en else ''),
            'def': desc,
            'why': ana,
            'kw': kws,
            'path': 'glossary/#term-%d' % i,
            'links': links,
            '_boost': 1.08,
        })
    return entries


def main():
    nav = load_nav()
    lessons = build_lesson_entries(nav)
    terms = build_term_entries()
    index = {
        'version': 1,
        'site': 'course',
        'generated': date.today().isoformat(),
        'stats': {'lessons': len(lessons), 'terms': len(terms)},
        'entries': lessons + terms,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(index, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    if SEARCH_JS_SRC.exists():
        SEARCH_JS_DST.parent.mkdir(parents=True, exist_ok=True)
        if (not SEARCH_JS_DST.exists()) or SEARCH_JS_SRC.read_bytes() != SEARCH_JS_DST.read_bytes():
            shutil.copyfile(SEARCH_JS_SRC, SEARCH_JS_DST)
    print('wrote %s: %d lessons, %d terms, %.0f KB' % (
        OUT.relative_to(ROOT), len(lessons), len(terms), OUT.stat().st_size / 1024))


if __name__ == '__main__':
    main()
