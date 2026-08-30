#!/usr/bin/env python3
"""
Static site generator for cloudrock.ng.

Renders every page in pages.py into clean HTML with a shared header,
navigation, footer and metadata. No runtime dependency: the output is
plain files ready for Cloudflare Pages.

    python3 _build/build.py

Output goes to the project root (index.html, about/index.html, ...).
"""

import os
import re
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pages import PAGES, SITE, NAV, FOOTER_COLS, TURNSTILE_SCRIPT  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ─────────────────────────── chrome ───────────────────────────

def caret():
    return ('<svg class="caret" viewBox="0 0 24 24" aria-hidden="true">'
            '<path d="M6 9l6 6 6-6"/></svg>')


def nav_html(current):
    out = []
    for i, item in enumerate(NAV):
        if 'children' in item:
            kids = ''.join(
                f'<li><a href="{c["url"]}"><b>{c["label"]}</b>'
                f'<span>{c["blurb"]}</span></a></li>'
                for c in item['children']
            )
            out.append(
                f'<li class="has-menu" data-menu="{i}">'
                f'<button type="button" aria-expanded="false" aria-controls="menu-{i}">'
                f'{item["label"]}{caret()}</button>'
                f'<ul class="submenu" id="menu-{i}">{kids}</ul></li>'
            )
        else:
            cls = ' class="is-current"' if item['url'] == current else ''
            out.append(f'<li{cls}><a href="{item["url"]}">{item["label"]}</a></li>')
    return ''.join(out)


def mobnav_html():
    out = []
    for item in NAV:
        if 'children' in item:
            out.append(f'<div class="grp">{item["label"]}</div>')
            out += [f'<a href="{c["url"]}">{c["label"]}</a>' for c in item['children']]
        else:
            out.append(f'<a href="{item["url"]}">{item["label"]}</a>')
    out.append(f'<a class="btn" href="{SITE["cta_url"]}">{SITE["cta"]}</a>')
    return ''.join(out)


def footer_html():
    cols = ''
    for col in FOOTER_COLS:
        links = ''.join(f'<a href="{u}">{t}</a>' for t, u in col['links'])
        cols += f'<div><h4>{col["title"]}</h4>{links}</div>'
    return f'''<footer class="foot">
  <div class="wrap">
    <div class="foot__top">
      <div class="foot__brand">
        <img src="/assets/cloudrock-logo.png" alt="Cloudrock Technologies" width="200" height="80" loading="lazy">
        <p>{SITE["footer_blurb"]}</p>
      </div>
      <div class="foot__cols">{cols}</div>
    </div>
    <div class="foot__base">
      <p>&copy; <span id="year">2026</span> Cloudrock Technologies. All rights reserved.</p>
      <p>{SITE["address_short"]} &middot; <a href="mailto:{SITE["email"]}">{SITE["email"]}</a></p>
    </div>
  </div>
</footer>'''


def head(page):
    url = SITE['origin'] + page['url']
    title = page['title']
    desc = page['description']
    og = page.get('og_image', SITE['og_image'])
    schema = page.get('schema', '')
    if schema:
        schema = f'\n<script type="application/ld+json">{schema}</script>'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#FFFFFF">
<link rel="canonical" href="{url}">

<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="Cloudrock Technologies">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og}">

<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/favicon.svg">
<link rel="manifest" href="/site.webmanifest">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="/styles.css">{schema}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>'''


def header(page):
    return f'''
<header class="hdr" id="hdr">
  <div class="wrap hdr__inner">
    <a class="logo" href="/" aria-label="Cloudrock Technologies home">
      <img src="/assets/cloudrock-logo.png" alt="Cloudrock Technologies" width="200" height="80">
    </a>
    <ul class="mainnav">{nav_html(page['url'])}</ul>
    <div class="hdr__cta">
      <a class="btn btn--sm" href="{SITE['cta_url']}">{SITE['cta']}</a>
      <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mobnav">
        <span></span><span></span>
      </button>
    </div>
  </div>
  <nav class="mobnav" id="mobnav" aria-label="Mobile" hidden>{mobnav_html()}</nav>
</header>
<main id="main">'''


TAIL = '''</main>
''' + footer_html() + '''
<script src="/app.js" defer></script>
''' + TURNSTILE_SCRIPT + '''
</body>
</html>
'''


# ─────────────────────────── render ───────────────────────────

def render(page):
    return head(page) + header(page) + page['body'] + '\n' + TAIL


def out_path(url):
    if url == '/':
        return os.path.join(ROOT, 'index.html')
    return os.path.join(ROOT, url.strip('/'), 'index.html')


def main():
    written = []
    for page in PAGES:
        path = out_path(page['url'])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        html = render(page)
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(html)
        written.append((page['url'], len(html)))

    # sitemap
    urls = ''.join(
        f'  <url><loc>{SITE["origin"]}{p["url"]}</loc>'
        f'<changefreq>monthly</changefreq>'
        f'<priority>{"1.0" if p["url"] == "/" else "0.8"}</priority></url>\n'
        for p in PAGES
    )
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as fh:
        fh.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                 '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                 + urls + '</urlset>\n')

    print(f'{len(written)} pages written')
    for url, size in written:
        print(f'  {url:<46} {size/1024:6.1f} kb')


if __name__ == '__main__':
    main()
