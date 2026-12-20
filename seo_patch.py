# -*- coding: utf-8 -*-
"""构建后补丁：
1) 把专题页 / FAQ / 文章总览 / 09-12 / s4-01 / s4-02 补进 sitemap（build_site.py 只写 8 篇）；
2) 首页注入内链区块；
3) 给 01-08 每篇文章注入“相关阅读”内链块，拉通新文章的抓取路径。
可重复执行，不会重复插入。
"""
import os
import re
from datetime import date

SITE = "https://taiy4688-droid.github.io"
MARKER = '<section class="seo-extra">'
REL_MARK = '<!-- related-seo -->'

EXTRA = [
    (SITE + "/articles/", "全部文章（31 篇）"),
    (SITE + "/topics/whatsapp-fanyi.html", "WhatsApp 聊天翻译 5 种方案对比"),
    (SITE + "/topics/duopingtai-kefu.html", "多平台客服统一收件箱落地指南"),
    (SITE + "/faq.html", "出海客服常见问题 20 问"),
    (SITE + "/articles/s4-01.html", "外贸客服常用英文话术有哪些？询价、催付款、物流延误、退款 4 个场景 20 句模板（2026）"),
    (SITE + "/articles/s4-02.html", "在线客服系统免费试用怎么测？3 天测完 7 项功能的检查清单（2026）"),
    (SITE + "/articles/s4-03.html", "跨境电商退换货政策怎么写？英文模板 + 减少纠纷的 5 个细节（2026）"),
    (SITE + "/articles/s4-04.html", "跨境电商聊天翻译总翻车？人名、尺码、地址、颜色 4 类字段的校对清单（2026）"),
    (SITE + "/articles/s4-05.html", "跨境电商黑五网一客服怎么备战？旺季前 2 周要做的 6 件事（2026）"),
    (SITE + "/articles/s4-06.html", "客服离职交接怎么做？聊天记录、在跟客户、账号权限 3 步交接清单（2026）"),
    (SITE + "/articles/s4-07.html", "跨境电商售后回访怎么做？提高复购的 5 个时机与回访话术模板（2026）"),
    (SITE + "/articles/s4-08.html", "跨境电商客服招聘怎么招？JD、面试题与 30 天培训计划（2026）"),
    (SITE + "/articles/s4-09.html", "客服满意度调查怎么设计？CSAT 问卷、NPS 与回访问卷模板（2026）"),
    (SITE + "/articles/s4-10.html", "外贸电话和视频会议话术怎么说？开场、报价、结束 12 句英文模板（2026）"),
    (SITE + "/articles/s4-11.html", "客服早会怎么开？15 分钟站会流程、5 个必看数据与周例会模板（2026）"),
    (SITE + "/articles/s4-12.html", "YouTube 视频评论怎么回复？外贸工厂用评论接询盘的 5 个做法（2026）"),
    (SITE + "/articles/s4-13.html", "跨境客服远程办公怎么管？居家客服团队必设的 6 个在线客服系统规则（2026）"),
    (SITE + "/articles/s4-14.html", "WhatsApp 换电脑聊天记录怎么迁移？外贸客服不丢客户的 5 步（2026）"),
    (SITE + "/articles/s4-15.html", "客户问「Are you a factory or trading company?」怎么回？5 种英文回答思路（2026）"),
    (SITE + "/articles/s4-16.html", "WhatsApp 阿拉伯语怎么翻译？中东客户沟通 5 个细节（2026）"),
    (SITE + "/articles/s4-17.html", "外贸客户要公司简介英文怎么写？5 段式模板与常见错误（2026）"),
    (SITE + "/articles/s4-18.html", "外贸客户问 HS 编码怎么回复？海关编码查询与 5 个常见误区（2026）"),
    (SITE + "/articles/s4-19.html", "跨境电商多店铺客服怎么统一管理？5 个收件箱设置不漏消息（2026）"),
    (SITE + "/articles/12.html", "免费在线客服系统怎么选：隐藏限制清单"),
    (SITE + "/articles/11.html", "WhatsApp 翻译软件怎么选：6 类方案对比"),
    (SITE + "/articles/10.html", "跨境客服首响时间怎么降：5 个动作"),
    (SITE + "/articles/09.html", "外贸 WhatsApp 客户不回消息：7 个跟进节奏"),
]

REL_LINKS = [
    ("../articles/09.html", "外贸 WhatsApp 客户不回消息？7 个跟进节奏与话术模板"),
    ("../articles/10.html", "跨境客服首响时间怎么降？5 个动作"),
    ("../articles/11.html", "WhatsApp 翻译软件怎么选？6 类方案对比"),
    ("../articles/12.html", "免费在线客服系统怎么选？隐藏限制清单"),
    ("../articles/s4-01.html", "外贸客服常用英文话术有哪些？4 个场景 20 句模板"),
    ("../articles/s4-02.html", "在线客服系统免费试用怎么测？3 天测完 7 项功能检查清单"),
    ("../articles/s4-03.html", "跨境电商退换货政策怎么写？英文模板 + 5 个细节"),
    ("../articles/s4-04.html", "跨境电商聊天翻译总翻车？4 类字段校对清单"),
    ("../articles/s4-05.html", "跨境电商黑五网一客服怎么备战？旺季前 2 周要做的 6 件事"),
    ("../articles/s4-06.html", "客服离职交接怎么做？3 步交接清单"),
    ("../articles/s4-07.html", "跨境电商售后回访怎么做？5 个时机与回访话术模板"),
    ("../articles/s4-08.html", "跨境电商客服招聘怎么招？JD、面试题与 30 天培训计划"),
    ("../articles/s4-09.html", "客服满意度调查怎么设计？CSAT 问卷、NPS 与回访问卷模板"),
    ("../articles/s4-10.html", "外贸电话和视频会议话术怎么说？开场、报价、结束 12 句英文模板"),
    ("../articles/s4-11.html", "客服早会怎么开？15 分钟站会流程、5 个必看数据与周例会模板"),
    ("../articles/s4-12.html", "YouTube 视频评论怎么回复？外贸工厂用评论接询盘的 5 个做法"),
    ("../articles/s4-13.html", "跨境客服远程办公怎么管？居家客服团队必设的 6 条在线客服系统规则"),
    ("../articles/s4-14.html", "WhatsApp 换电脑聊天记录怎么迁移？外贸客服不丢客户的 5 步"),
    ("../articles/s4-15.html", "客户问「Are you a factory or trading company?」怎么回？5 种英文回答思路"),
    ("../articles/s4-16.html", "WhatsApp 阿拉伯语怎么翻译？中东客户沟通 5 个细节"),
    ("../articles/s4-17.html", "外贸客户要公司简介英文怎么写？5 段式模板与常见错误"),
    ("../articles/s4-18.html", "外贸客户问 HS 编码怎么回复？海关编码查询与 5 个常见误区"),
    ("../articles/s4-19.html", "跨境电商多店铺客服怎么统一管理？5 个收件箱设置不漏消息"),
    ("../topics/whatsapp-fanyi.html", "WhatsApp 聊天翻译 5 种方案对比"),
    ("../faq.html", "出海客服常见问题 20 问"),
]


def patch_sitemap():
    path = "sitemap.xml"
    if not os.path.exists(path):
        return 0
    xml = open(path, encoding="utf-8").read()
    have = set(re.findall(r"<loc>(.*?)</loc>", xml))
    add = [(u, t) for u, t in EXTRA if u not in have and
           (not "/articles/" in u or u.endswith("/") or os.path.exists(u.replace(SITE + "/", "")))]
    if not add:
        return 0
    items = "".join('<url><loc>%s</loc><lastmod>%s</lastmod></url>' % (u, date.today().isoformat()) for u, _ in add)
    if "</urlset>" in xml:
        xml = xml.replace("</urlset>", items + "</urlset>")
        open(path, "w", encoding="utf-8").write(xml)
    return len(add)


def patch_index():
    path = "index.html"
    if not os.path.exists(path):
        return 0
    html = open(path, encoding="utf-8").read()
    if MARKER in html:
        return 0
    lis = "".join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in EXTRA)
    block = ('<section class="seo-extra"><h2>按问题找答案</h2><ul>' + lis + '</ul></section>')
    if "</body>" in html:
        html = html.replace("</body>", block + "\n</body>", 1)
        open(path, "w", encoding="utf-8").write(html)
        return 1
    return 0


def patch_articles():
    count = 0
    adir = "articles"
    if not os.path.isdir(adir):
        return 0
    lis = "".join('<li><a href="%s">%s</a></li>' % (u, t) for u, t in REL_LINKS)
    block = (REL_MARK + '<section class="related-seo"><h3>相关阅读</h3><ul>' + lis + '</ul></section>')
    for name in sorted(os.listdir(adir)):
        if not re.match(r"^0[1-8]\.html$", name):
            continue
        p = os.path.join(adir, name)
        html = open(p, encoding="utf-8").read()
        if REL_MARK in html:
            continue
        if "</article>" in html:
            html = html.replace("</article>", block + "</article>", 1)
            open(p, "w", encoding="utf-8").write(html)
            count += 1
    return count


if __name__ == "__main__":
    a = patch_sitemap()
    b = patch_index()
    c = patch_articles()
    print("seo_patch: sitemap +%d, index %s, articles %d" % (a, "patched" if b else "skipped", c))
