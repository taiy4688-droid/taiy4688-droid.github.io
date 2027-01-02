# -*- coding: utf-8 -*-
"""Keep the three free tool pages and six topic collection pages linked after build_site.py + seo_patch.py run."""
import os
import re
from datetime import date

SITE = "https://taiy4688-droid.github.io"
LASTMOD = "2027-01-02"
TOOLS = [
    (SITE + "/tools/whatsapp-link-generator.html", "WhatsApp 客服链接怎么生成？带预填消息的 wa.me 链接生成器", "输入国家区号和手机号，生成可复制的 WhatsApp 客服链接，支持预填询价、物流或售后消息。"),
    (SITE + "/tools/channel-checklist.html", "独立站客服渠道怎么接？网站聊天组件与多渠道接入检查清单", "逐项核对网站聊天、邮件、WhatsApp、Telegram 与海外社媒承接，自动统计进度并导出报告。"),
    (SITE + "/tools/response-time-calculator.html", "客服响应时间怎么算？首响与多轮响应统计计算器", "按两个时间点计算首次响应，也能统计多轮回复的平均值、中位数、最慢一次和达标率。"),
]
TOPICS = [
    (SITE + "/topics/chatdet-website-chat-widget.html", "独立站客服怎么接入网站聊天组件？ChatDet 安装设置教程合集", "25 篇已校验原文：Shopify、Wix Studio、Next.js、Laravel、ASP.NET Core 等建站场景的 ChatDet 网站聊天组件安装与验收教程。"),
    (SITE + "/topics/chatdet-multi-channel-inbox.html", "多渠道客服收件箱怎么选？ChatDet 平台支持与统一收件箱合集", "25 篇已校验原文：Telegram、WhatsApp、Messenger、Instagram、YouTube 评论与邮件渠道盘点、收件箱对比选型和避坑清单。"),
    (SITE + "/topics/chatdet-customer-management-visitor-journey.html", "独立站客户管理怎么做？ChatDet 访客轨迹、客户资料与跟进合集", "30 篇已校验原文：从网站访客来源、询盘承接到客户资料、负责人、状态和回访管理，梳理 ChatDet 客户跟进实操。"),
    (SITE + "/topics/pocket-translate-account-management.html", "外贸多平台账号怎么统一接待和翻译？口袋翻译账号管理与聊天翻译合集", "30 篇已校验原文：口袋翻译多平台账号配置、工作区盘点、多开浏览器对比与多语言客服避坑。"),
    (SITE + "/topics/pocket-translate-multi-account-reception-pitfalls.html", "外贸多账号接待怎么减少漏单和翻译误差？口袋翻译实战与避坑合集", "30 篇已校验原文：口袋翻译多平台工作区配置、多语言聊天翻译、账号分组交接与常见避坑问答。"),
    (SITE + "/topics/chatdet-pocket-translate-comparison.html", "在线客服系统怎么选？ChatDet、口袋翻译与共享邮箱、网页多开对比合集", "30 篇已校验原文：ChatDet 对比共享邮箱，口袋翻译对比网页多开，按渠道、翻译、分工和交接场景选型。"),
]

ROUND_PAGES_Z = (
    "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"
)


def ensure_topic_pages():
    import base64, json, zlib
    raw = zlib.decompress(base64.b64decode(ROUND_PAGES_Z))
    pages = json.loads(raw.decode("utf-8"))
    os.makedirs("topics", exist_ok=True)
    n = 0
    for name, html in pages.items():
        path = os.path.join("topics", name)
        old = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        if old == html:
            continue
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        n += 1
    return n


def patch_sitemap():
    path = "sitemap.xml"
    if not os.path.exists(path):
        return 0
    xml = open(path, encoding="utf-8").read()
    have = set(re.findall(r"<loc>(.*?)</loc>", xml))
    add = [u for u, _, _ in TOOLS if u not in have]
    add += [u for u, _, _ in TOPICS if u not in have]
    if not add:
        return 0
    items = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (u, LASTMOD) for u in add)
    if "</urlset>" in xml:
        xml = xml.replace("</urlset>", items + "</urlset>")
        open(path, "w", encoding="utf-8").write(xml)
        return len(add)
    return 0


def _topic_card(url, title, desc):
    href = url.replace(SITE + "/", "")
    return '<div class="card"><h2><a href="%s">%s</a></h2><p>%s</p></div>' % (href, title, desc)


def patch_index():
    path = "index.html"
    if not os.path.exists(path):
        return 0
    html = open(path, encoding="utf-8").read()
    orig = html
    html = html.replace("https://www.chatdet.com/", "https://www.chatdet.net/")
    html = html.replace("口袋翻译 KdChat：", "口袋翻译：")
    html = re.sub(r"<p>联系：[^<]*</p>\s*", "", html)
    if "tools/whatsapp-link-generator.html" not in html:
        cards = "<h2>免费小工具</h2>\n"
        for url, title, desc in TOOLS:
            cards += _topic_card(url, title, desc) + "\n"
        anchor = "<h2>系列文章</h2>"
        if anchor in html:
            html = html.replace(anchor, cards + anchor, 1)
    if "<h2>主题合集</h2>" not in html:
        cards = "<h2>主题合集</h2>\n" + "\n".join(_topic_card(*t) for t in TOPICS) + "\n"
        for anchor in ("<h2>免费小工具</h2>", "<h2>系列文章</h2>"):
            if anchor in html:
                html = html.replace(anchor, cards + anchor, 1)
                break
    else:
        missing = [t for t in TOPICS if t[0].replace(SITE + "/", "") not in html]
        if missing:
            cards = "\n".join(_topic_card(*t) for t in missing) + "\n"
            m = re.search(r"\n?<h2>(?:免费小工具|系列文章)</h2>", html)
            if m:
                html = html[:m.start()] + "\n" + cards + html[m.start():]
            else:
                html = html.replace("<h2>主题合集</h2>", "<h2>主题合集</h2>\n" + cards, 1)
    if html != orig:
        open(path, "w", encoding="utf-8").write(html)
        return 1
    return 0


if __name__ == "__main__":
    p = ensure_topic_pages()
    a = patch_sitemap()
    b = patch_index()
    print("tools_patch: pages +%d, sitemap +%d, index %s" % (p, a, "patched" if b else "skipped"))
