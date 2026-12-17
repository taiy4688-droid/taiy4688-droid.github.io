# -*- coding: utf-8 -*-
"""Build the public GitHub Pages site from the published Telegraph articles."""
import html
import json
import os
import urllib.parse
import urllib.request
from datetime import date

BASE_URL = "https://taiy4688-droid.github.io"
OUT_DIR = "_site"

ARTICLES = [
    ("01", "客服回复慢、翻译成本高、账号到处切：出海团队该怎么把客户接待理顺？", "客服回复慢翻译成本高账号到处切出海团队该怎么把客户接待理顺-12-17"),
    ("02", "一个人做外贸客服，怎么同时接住 WhatsApp、Telegram 和网站询盘？", "一个人做外贸客服怎么同时接住-WhatsAppTelegram-和网站询盘-12-17"),
    ("03", "独立站流量越来越贵，为什么你的询盘总在客服环节流失？", "独立站流量越来越贵为什么你的询盘总在客服环节流失-12-17"),
    ("04", "多平台聊天翻译软件怎么选？外贸团队重点看这 7 个功能", "多平台聊天翻译软件怎么选外贸团队重点看这-7-个功能-12-17"),
    ("05", "WhatsApp/Telegram 多账号管理：客服团队如何避免封号、漏回和客户资料流失？", "WhatsAppTelegram-多账号管理客服团队如何避免封号漏回和客户资料流失-12-17"),
    ("06", "AI 客服机器人不是万能，但这几类重复问题交给它最划算", "AI-客服机器人不是万能但这几类重复问题交给它最划算-12-17"),
    ("07", "从“能聊”到“能成交”：跨境客服的 SCRM 客户跟进怎么做？", "从能聊到能成交跨境客服的-SCRM-客户跟进怎么做-12-17"),
    ("08", "在线客服系统选型清单：中小企业最容易被忽略的 9 个细节", "在线客服系统选型清单中小企业最容易被忽略的-9-个细节-12-17"),
]

TITLE = "ChatDet & 口袋翻译 KdChat｜中文软文系列"
DESC = "面向跨境电商、独立站、外贸 SOHO 与出海客服团队的中文实操文章，覆盖多渠道客服、AI 客服机器人、聊天翻译与 SCRM 客户跟进。"


def render_nodes(nodes):
    out = []
    for node in nodes or []:
        if isinstance(node, str):
            out.append(html.escape(node))
            continue
        tag = node.get("tag", "p")
        children = render_nodes(node.get("children", []))
        attrs = node.get("attrs", {}) or {}
        if tag == "a":
            href = html.escape(attrs.get("href", ""), quote=True)
            out.append(f'<a href="{href}" target="_blank" rel="noopener nofollow">{children}</a>')
        elif tag == "br":
            out.append("<br>")
        elif tag == "hr":
            out.append("<hr>")
        elif tag == "img":
            src = html.escape(attrs.get("src", ""), quote=True)
            out.append(f'<img src="{src}" alt="ChatDet / KdChat" loading="lazy">')
        elif tag in ("p", "h3", "h4", "blockquote", "ul", "ol", "li", "strong", "em", "b", "i", "code", "pre", "figure", "figcaption"):
            out.append(f"<{tag}>{children}</{tag}>")
        else:
            out.append(children)
    return "".join(out)


def fetch_article(path):
    url = "https://api.telegra.ph/getPage/" + urllib.parse.quote(path, safe="") + "?return_content=true"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if not data.get("ok"):
        raise RuntimeError(f"Telegraph API failed for {path}: {data}")
    return data["result"]


def page_html(title, description, body, canonical, jsonld=None):
    extra = ""
    if jsonld:
        extra = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'
    return f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{html.escape(canonical)}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{html.escape(canonical)}">
<link rel="stylesheet" href="{{css_path}}">
{extra}
</head>
<body>
<header class="site-header"><a href="{{home_path}}">ChatDet &amp; 口袋翻译 KdChat｜中文软文系列</a></header>
<main class="wrap">
{body}
</main>
<footer class="site-footer">
<p>ChatDet 在线客服系统：<a href="https://www.chatdet.com/" target="_blank" rel="noopener">https://www.chatdet.com/</a></p>
<p>口袋翻译 KdChat：<a href="https://www.kdchat.top/" target="_blank" rel="noopener">https://www.kdchat.top/</a></p>
<p>联系：Shandian｜shandian16555@gmail.com</p>
</footer>
</body>
</html>
"""


CSS = """
:root{--ink:#172033;--muted:#5f6b7a;--line:#e4e8ef;--accent:#0f6bff;--bg:#fff}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.85 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
.site-header{padding:18px 24px;border-bottom:1px solid var(--line);font-weight:700}.site-header a{color:var(--ink);text-decoration:none}
.wrap{max-width:820px;margin:0 auto;padding:38px 22px 60px}h1{font-size:31px;line-height:1.35;margin:0 0 22px}h2,h3,h4{line-height:1.45;margin:1.8em 0 .6em}
p{margin:1em 0}a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}blockquote{border-left:4px solid var(--line);margin:1.2em 0;padding:.2em 1em;color:var(--muted)}
ul,ol{padding-left:1.4em}.card{border:1px solid var(--line);border-radius:12px;padding:18px 20px;margin:14px 0;background:#fafbfe}
.card h2{font-size:20px;margin:0 0 6px}.card p{margin:0;color:var(--muted);font-size:15px}.site-footer{border-top:1px solid var(--line);padding:22px;color:var(--muted);font-size:14px;text-align:center}
.article-meta{color:var(--muted);font-size:14px;margin-bottom:20px}.article-body h3{margin-top:2.2em;font-size:23px}.article-body h4{font-size:19px}.article-body img{max-width:100%;height:auto;border-radius:8px}
.back{margin-top:30px;font-size:15px}
"""


def main():
    os.makedirs(os.path.join(OUT_DIR, "articles"), exist_ok=True)
    with open(os.path.join(OUT_DIR, "style.css"), "w", encoding="utf-8") as f:
        f.write(CSS)

    cards = []
    for num, title, path in ARTICLES:
        data = fetch_article(path)
        actual_title = data.get("title") or title
        content_html = render_nodes(data.get("content", []))
        first_text = ""
        for node in data.get("content", []):
            if isinstance(node, dict) and node.get("tag") == "p":
                parts = []
                for ch in node.get("children", []):
                    if isinstance(ch, str):
                        parts.append(ch)
                first_text += "".join(parts)
                if first_text:
                    break
        desc = first_text[:150] if first_text else DESC
        canonical = f"{BASE_URL}/articles/{num}.html"
        jsonld = {
            "@context": "https://schema.org",
            "@type": "Article",
            "headline": actual_title,
            "description": desc,
            "inLanguage": "zh-CN",
            "datePublished": "2026-12-17",
            "author": {"@type": "Person", "name": "Shandian"},
            "publisher": {"@type": "Organization", "name": "ChatDet & KdChat"},
            "mainEntityOfPage": canonical,
        }
        body = f'<article><h1>{html.escape(actual_title)}</h1><p class="article-meta">ChatDet &amp; KdChat 中文软文系列 · 文章 {num}</p><div class="article-body">{content_html}</div><p class="back"><a href="../index.html">← 返回全部文章</a></p></article>'
        page = page_html(actual_title, desc, body, canonical, jsonld)
        page = page.replace("{css_path}", "../style.css").replace("{home_path}", "../index.html")
        with open(os.path.join(OUT_DIR, "articles", f"{num}.html"), "w", encoding="utf-8") as f:
            f.write(page)
        cards.append(f'<div class="card"><h2><a href="articles/{num}.html">{html.escape(actual_title)}</a></h2><p>{html.escape(desc)}</p></div>')

    index_body = f'<h1>ChatDet &amp; 口袋翻译 KdChat｜中文软文系列</h1><p>{html.escape(DESC)}</p><h2>系列文章</h2>' + "\n".join(cards) + '<p class="back"><a href="index.md">查看 Markdown 目录</a></p>'
    index_page = page_html(TITLE, DESC, index_body, f"{BASE_URL}/")
    index_page = index_page.replace("{css_path}", "style.css").replace("{home_path}", "index.html")
    with open(os.path.join(OUT_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_page)

    with open(os.path.join(OUT_DIR, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}/sitemap.xml\n")

    urls = [f"{BASE_URL}/"] + [f"{BASE_URL}/articles/{num}.html" for num, _, _ in ARTICLES]
    items = "".join(f"<url><loc>{u}</loc><lastmod>{date.today().isoformat()}</lastmod></url>" for u in urls)
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{items}</urlset>\n'
    with open(os.path.join(OUT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    print(f"Built {len(ARTICLES)} articles into {OUT_DIR}/")


if __name__ == "__main__":
    main()
