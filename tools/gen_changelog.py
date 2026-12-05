#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""课程更新日志生成器
用法：python3 tools/gen_changelog.py
从 git 提交历史生成 changelog.html（与站点同风格）。课程更新后运行一次即可。
"""
import subprocess, html, re, glob, os, sys

UPSTREAM_URL = 'https://github.com/ForceInjection/AI-fundamentals'
UPSTREAM_SITE = 'https://fadewalk.github.io/AI-fundamentals/'

def git_log(cwd='.'):
    out = subprocess.run(
        ['git','log','--date=short','--pretty=format:%ad%x09%h%x09%s'],
        capture_output=True, text=True, cwd=cwd).stdout
    entries=[]
    for line in out.splitlines():
        parts=line.split('\t',2)
        if len(parts)!=3: continue
        date,sha,subj=parts
        m=re.match(r'^(\w+)(?:\(([^)]*)\))?:\s*(.*)',subj)
        typ=m.group(1) if m else 'other'
        desc=m.group(3) if m else subj
        entries.append({'date':date,'sha':sha,'typ':typ,'scope':(m.group(2) if m else ''),'desc':html.escape(desc)})
    return entries

def page_count():
    return len([f for f in glob.glob('**/*.html',recursive=True) if '.git' not in f])

TYPE_META={
    'feat':('功能','#059669'),
    'docs':('文档','#2563eb'),
    'fix':('修复','#dc2626'),
    'chore':('维护','#6b7280'),
    'other':('其他','#d97706'),
}

def render(entries, n_pages, up_section='', up_count=0):
    by_date={}
    for e in entries: by_date.setdefault(e['date'],[]).append(e)
    sections=''
    for date in sorted(by_date,reverse=True):
        items=''
        for e in by_date[date]:
            tm=TYPE_META.get(e['typ'],TYPE_META['other'])
            scope=f'<span style="color:var(--muted)">[{html.escape(e["typ"])}]</span> ' if e['typ']=='other' else ''
            items+=(f'<div style="display:flex;gap:10px;align-items:baseline;padding:7px 0;border-bottom:1px dashed var(--border)">'
                    f'<span style="font-size:11px;color:var(--muted);white-space:nowrap">{e["sha"]}</span>'
                    f'<span style="font-size:11px;border-radius:999px;padding:0 9px;border:1px solid {tm[1]};color:{tm[1]};white-space:nowrap">{tm[0]}</span>'
                    f'<span style="font-size:13.5px">{scope}{e["desc"]}</span></div>')
        sections+=(f'<h2 style="font-size:16px;margin:26px 0 6px">{date}</h2>'
                   f'<div style="background:var(--card);border:1px solid var(--border);border-radius:12px;padding:6px 16px">{items}</div>')
    latest=entries[0]['date'] if entries else '–'
    return f'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>更新日志 · AI Infra 可视化学习课程</title>
<style>
  :root{{
    --bg:#f6f7f9; --fg:#1a1d23; --muted:#5c6470; --card:#ffffff; --border:#e2e5ea;
    --blue:#2563eb; --green:#059669; --orange:#d97706; --red:#dc2626; --chip:#eef1f5;
  }}
  @media (prefers-color-scheme: dark){{
    :root{{ --bg:#1b212b; --fg:#dce2ea; --muted:#9aa5b1; --card:#242c38; --border:#3b4654; --chip:#2b3440; }}
  }}
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--bg);color:var(--fg);font-family:system-ui,-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.7}}
  .wrap{{max-width:900px;margin:0 auto;padding:20px 16px 72px}}
  a{{color:var(--blue);text-decoration:none}}
  a:hover{{text-decoration:underline}}
  .hero{{padding:28px 0 14px;border-bottom:1px solid var(--border);margin-bottom:6px}}
  .hero h1{{font-size:26px;margin:0 0 6px}}
  .hero p{{color:var(--muted);font-size:13px;margin:0}}
  @media(max-width:720px){{
    .wrap{{padding:14px 12px 56px}}
    .hero h1{{font-size:22px}}
  }}
</style>
</head>
<body>
<div class="wrap">
  <div class="hero">
    <h1>课程更新日志</h1>
    <p>本站 {len(entries)} 个提交 · 最近更新 {latest} · 当前 {n_pages} 个页面 · 上游动态 {up_count} 条 · <a href="index.html">← 返回课程目录</a></p>
  </div>
  {up_section}
  {sections}
  <p style="margin-top:40px;font-size:12px;color:var(--muted);border-top:1px solid var(--border);padding-top:12px">本页由 <code>tools/gen_changelog.py</code> 从 git 提交历史自动生成；课程更新后运行 <code>python3 tools/gen_changelog.py</code> 重新生成并提交。</p>
</div>
</body>
</html>'''

def render_up(entries):
    if not entries: return ''
    PALETTE=['#2563eb','#059669','#d97706','#7c3aed','#0891b2','#dc2626']
    by_date={}
    for e in entries: by_date.setdefault(e['date'],[]).append(e)
    out=['<h2 id="upstream" style="font-size:17px;margin:28px 0 4px">📡 上游知识库动态</h2>',
         '<p style="font-size:12px;color:var(--muted);margin:0 0 12px">上游 ForceInjection/AI-fundamentals 最近 80 条提交——「哪些是新增」以这里为准；深入阅读走 <a href="' + UPSTREAM_SITE + '">镜像站</a>（源文件零改动、导航增强）。</p>']
    for date in sorted(by_date,reverse=True):
        items=''
        for e in by_date[date]:
            sc=e['scope'] or e['typ']
            color=PALETTE[sum(ord(c) for c in sc)%len(PALETTE)]
            items+=(f'<div style="display:flex;gap:10px;align-items:baseline;padding:7px 0;border-bottom:1px dashed var(--border)">'
                    f'<a href="' + UPSTREAM_URL + '/commit/' + e['sha'] + f'" style="font-size:11px;color:var(--muted);white-space:nowrap">{e["sha"]}</a>'
                    f'<span style="font-size:11px;border-radius:999px;padding:0 9px;border:1px solid ' + color + ';color:' + color + f';white-space:nowrap">{sc}</span>'
                    f'<span style="font-size:13.5px">{e["desc"]}</span></div>')
        out.append(f'<h3 style="font-size:13.5px;margin:16px 0 4px;color:var(--fg)">{date}</h3>')
        out.append('<div style="background:var(--card);border:1px solid var(--border);border-radius:12px;padding:6px 16px">' + items + '</div>')
    return '\n'.join(out)

if __name__=='__main__':
    up_path=None
    if '--upstream' in sys.argv:
        up_path=sys.argv[sys.argv.index('--upstream')+1]
    entries=git_log()
    up_entries=git_log(cwd=up_path)[:80] if up_path else []
    html=render(entries,page_count(),render_up(up_entries),len(up_entries))
    with open('changelog.html','w') as f:
        f.write(html)
    print(f'changelog.html generated: site {len(entries)} commits, upstream {len(up_entries)} entries, {page_count()} pages')
