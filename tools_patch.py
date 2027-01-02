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
