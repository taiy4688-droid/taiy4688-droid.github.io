# -*- coding: utf-8 -*-
"""Keep the three free tool pages and topic collection pages linked after build_site.py + seo_patch.py run."""
import os
import re
from datetime import date

SITE = "https://taiy4688-droid.github.io"
TOOLS = [
    (SITE + "/tools/whatsapp-link-generator.html", "WhatsApp 客服链接怎么生成？带预填消息的 wa.me 链接生成器", "输入国家区号和手机号，生成可复制的 WhatsApp 客服链接，支持预填询价、物流或售后消息。"),
    (SITE + "/tools/channel-checklist.html", "独立站客服渠道怎么接？网站聊天组件与多渠道接入检查清单", "逐项核对网站聊天、邮件、WhatsApp、Telegram 与海外社媒承接，自动统计进度并导出报告。"),
    (SITE + "/tools/response-time-calculator.html", "客服响应时间怎么算？首响与多轮响应统计计算器", "按两个时间点计算首次响应，也能统计多轮回复的平均值、中位数、最慢一次和达标率。"),
]
TOPICS = [
    (SITE + "/topics/chatdet-website-chat-widget.html", "独立站客服怎么接入网站聊天组件？ChatDet 安装设置教程合集", "25 篇已校验原文：Shopify、Wix Studio、Next.js、Laravel、ASP.NET Core 等建站场景的 ChatDet 网站聊天组件安装与验收教程。"),
    (SITE + "/topics/chatdet-multi-channel-inbox.html", "多渠道客服收件箱怎么选？ChatDet 平台支持与统一收件箱合集", "25 篇已校验原文：Telegram、WhatsApp、Messenger、Instagram、YouTube 评论与邮件渠道盘点、收件箱对比选型和避坑清单。"),
    (SITE + "/topics/pocket-translate-account-management.html", "外贸多平台账号怎么统一接待和翻译？口袋翻译账号管理与聊天翻译合集", "30 篇已校验原文：口袋翻译多平台账号配置、工作区盘点、多开浏览器对比与多语言客服避坑。"),
]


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
    items = "".join("<url><loc>%s</loc><lastmod>%s</lastmod></url>" % (u, date.today().isoformat()) for u in add)
    if "</urlset>" in xml:
        xml = xml.replace("</urlset>", items + "</urlset>")
        open(path, "w", encoding="utf-8").write(xml)
        return len(add)
    return 0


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
            href = url.replace(SITE + "/", "")
            cards += '<div class="card"><h2><a href="%s">%s</a></h2><p>%s</p></div>\n' % (href, title, desc)
        anchor = "<h2>系列文章</h2>"
        if anchor in html:
            html = html.replace(anchor, cards + anchor, 1)
    if "topics/chatdet-website-chat-widget.html" not in html:
        cards = "<h2>主题合集</h2>\n"
        for url, title, desc in TOPICS:
            href = url.replace(SITE + "/", "")
            cards += '<div class="card"><h2><a href="%s">%s</a></h2><p>%s</p></div>\n' % (href, title, desc)
        for anchor in ("<h2>免费小工具</h2>", "<h2>系列文章</h2>"):
            if anchor in html:
                html = html.replace(anchor, cards + anchor, 1)
                break
    if html != orig:
        open(path, "w", encoding="utf-8").write(html)
        return 1
    return 0


if __name__ == "__main__":
    a = patch_sitemap()
    b = patch_index()
    print("tools_patch: sitemap +%d, index %s" % (a, "patched" if b else "skipped"))
