#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把单文件课程 HTML 拆成可嵌入 Hugo 正文的片段。

课程页原本是「自带全部样式与脚本的独立页面」。迁到 Hugo + OINK 后，版式由主题负责，
页面只保留交互组件。本模块做三件事：

1. 抽取 ``<style>``，把选择器统一挂到 ``.lesson`` 作用域下，避免与主题 / Bootstrap 撞名；
2. 删掉 ``html / body / h1..h6 / p / table`` 这类「整页排版」规则，字号与行距交还主题；
3. 清洗 ``<body>``：去掉面包屑、上下篇、nav.js，并把站内 ``*.html`` 链接改写成新路由。
"""
import html
import re
import posixpath

# 作用域类的名字，与 layouts/_shortcodes/raw-lesson.html 里的容器保持一致。
SCOPE = '.lesson'

# 这些选择器管的是「整页排版」，迁移后由 OINK 的 .td-content 负责。
DROP_SELECTORS = {
    'html', 'body', '*',
    'a', 'a:hover', 'a:visited', 'a:focus',
    'h1', 'h2', 'h3', 'h4', 'h5', 'h6',
    'p', 'ul', 'ol', 'li', 'dl', 'dt', 'dd',
    'table', 'thead', 'tbody', 'tfoot', 'tr', 'th', 'td', 'caption',
    'code', 'pre', 'kbd', 'samp', 'img', 'hr', 'blockquote',
    'strong', 'b', 'em', 'i', 'small', 'sup', 'sub', 'figure', 'figcaption',
    '.wrap', '.crumbs', '.crumbs a', '.subtitle', '.nav', '.nav a', '.foot a',
}

# 页面里硬编码的调色板 → 主题令牌。深浅色由 OINK 的 data-bs-theme 决定，页面不再自己写一套。
VAR_MAP = {
    'bg': 'var(--bs-body-bg)',
    'fg': 'var(--bs-body-color)',
    'muted': 'var(--bs-secondary-color)',
    'card': 'color-mix(in srgb, var(--bs-body-color) 4%, var(--bs-body-bg))',
    'border': 'var(--bs-border-color)',
    'chip': 'color-mix(in srgb, var(--bs-body-color) 9%, var(--bs-body-bg))',
    'blue': 'var(--td-accent)',
    'green': 'var(--bs-success)',
}


def _matching_brace(css, i):
    depth = 0
    while i < len(css):
        if css[i] == '{':
            depth += 1
        elif css[i] == '}':
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return -1


def _iter_rules(css):
    i, n = 0, len(css)
    while i < n:
        if css[i].isspace():
            i += 1
            continue
        if css.startswith('/*', i):
            j = css.find('*/', i + 2)
            i = n if j < 0 else j + 2
            continue
        j = css.find('{', i)
        if j < 0:
            break
        k = _matching_brace(css, j)
        if k < 0:
            break
        yield css[i:j].strip(), css[j + 1:k]
        i = k + 1


def _split_selectors(prelude):
    parts, depth, cur = [], 0, ''
    for ch in prelude:
        if ch in '([':
            depth += 1
        elif ch in ')]':
            depth -= 1
        if ch == ',' and depth == 0:
            parts.append(cur)
            cur = ''
        else:
            cur += ch
    parts.append(cur)
    return [p.strip() for p in parts if p.strip()]


def _remap_vars(body):
    def sub(match):
        name = match.group(1)
        if name in VAR_MAP:
            return '--%s: %s;' % (name, VAR_MAP[name])
        return match.group(0)

    return re.sub(r'--([\w-]+)\s*:\s*([^;{}]+);', sub, body)


def transform_css(css):
    """选择器作用域化 + 变量映射；深色模式整段交给主题。"""
    out = []
    for prelude, body in _iter_rules(css):
        low = prelude.lower()
        if low.startswith('@'):
            if 'prefers-color-scheme' in low:
                continue  # 主题的 data-bs-theme 接管深浅色
            if low.startswith('@media') or low.startswith('@supports') or low.startswith('@container'):
                inner = transform_css(body)
                if inner.strip():
                    out.append('%s{\n%s\n}' % (prelude, inner))
                continue
            out.append('%s{%s}' % (prelude, body))  # @keyframes / @font-face 等原样保留
            continue

        selectors = []
        for sel in _split_selectors(prelude):
            if sel in DROP_SELECTORS:
                continue
            if sel in (':root', SCOPE):
                selectors.append(SCOPE)
            elif sel.startswith(SCOPE):
                selectors.append(sel)
            else:
                selectors.append(SCOPE + ' ' + sel)
        if not selectors:
            continue

        is_root = prelude.strip() == ':root'
        out.append(',\n'.join(selectors) + '{' + _remap_vars(body).strip() + '}' if is_root
                   else ',\n'.join(selectors) + '{' + body.strip() + '}')
    return '\n'.join(out)


_LINK_RE = re.compile(r'(href|src)=(["\'])([^"\']+)\2', re.I)


def rewrite_links(fragment, page_path):
    """站内 ``*.html`` 链接 → 新的目录式路由；外链、锚点、协议链接不动。"""
    base_dir = posixpath.dirname(page_path)

    def sub(match):
        attr, quote, url = match.group(1), match.group(2), match.group(3)
        if re.match(r'^(https?:|mailto:|tel:|#|javascript:|data:|//)', url, re.I):
            return match.group(0)
        path, _, frag = url.partition('#')
        path, _, query = path.partition('?')
        if not path.endswith('.html'):
            return match.group(0)
        target = posixpath.normpath(posixpath.join(base_dir, path))
        new = target[:-5]
        if new.endswith('/index'):
            new = new[: -len('/index')]
        elif new == 'index':
            new = ''
        url = '/' + new.strip('/')
        if url != '/':
            url += '/'
        if query:
            url += '?' + query
        if frag:
            url += '#' + frag
        return '%s=%s%s%s' % (attr, quote, url, quote)

    return _LINK_RE.sub(sub, fragment)


_CHROME_PATTERNS = [
    r'\s*<div class="crumbs">.*?</div>',          # 面包屑
    r'\s*<div class="nav">.*?</div>',             # 上下篇
    r'\s*<script src="[^"]*quiz\.js[^"]*"></script>',  # 通用测验脚本由 Hugo 布局统一注入
    r'\s*<script src="[^"]*nav\.js[^"]*"></script>',  # 旧站导航脚本
    r'\s*<script src="[^"]*search\.js"[^>]*></script>',  # 统一概念搜索由 Hugo 布局注入
    r'\s*<h1[^>]*>.*?</h1>',                      # 标题交给 front matter
    r'\s*<p class="subtitle">.*?</p>',            # 导语交给 description
]


def extract(html_text, page_path):
    """返回 (title, subtitle, css, body)。"""
    title = ''
    m = re.search(r'<h1[^>]*>(.*?)</h1>', html_text, re.S)
    if m:
        title = re.sub(r'<[^>]+>', '', m.group(1)).strip()
    if not title:
        m = re.search(r'<title>(.*?)</title>', html_text, re.S)
        if m:
            title = re.sub(r'\s*·\s*AI Infra 可视化学习课程\s*$', '', m.group(1)).strip()
    title = html.unescape(title)

    subtitle = ''
    m = re.search(r'<p class="subtitle">(.*?)</p>', html_text, re.S)
    if m:
        subtitle = re.sub(r'<[^>]+>', '', m.group(1)).strip()

    css = ''
    m = re.search(r'<style[^>]*>(.*?)</style>', html_text, re.S)
    if m:
        css = m.group(1)

    m = re.search(r'<body[^>]*>(.*)</body>', html_text, re.S)
    body = m.group(1) if m else ''

    for pat in _CHROME_PATTERNS:
        body = re.sub(pat, '', body, count=1, flags=re.S)
    body = rewrite_links(body, page_path).strip()

    return title, subtitle, css, body


def wrap(css, body):
    """拼成最终写入 body.txt 的片段。"""
    scoped = transform_css(css) if css.strip() else ''
    parts = []
    if scoped.strip():
        parts.append('<style>\n%s\n</style>' % scoped)
    parts.append(body)
    return '\n'.join(parts) + '\n'
