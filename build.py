#!/usr/bin/env python3
"""Build script: inject shared chrome (WhatsApp FAB + language switch + hreflang)
into the Arabic pages at the project root, and generate the English pages in /en/
from per-page string maps in i18n/<page>.json.

Arabic pages are the source of truth. Run after every edit:
    python3 build.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = ["index", "services", "about", "contact"]

DOMAIN = open(os.path.join(ROOT, "domain.txt")).read().strip().rstrip("/")

# ---------------------------------------------------------------- shared chrome
SVG = open(os.path.join(ROOT, "wa-glyph.svg")).read().strip()

WA_NUMBER = "971502959998"
WA_BASE = "https://wa.me/" + WA_NUMBER
MSG_AR = ("السلام عليكم، وصلت إلى موقع فاطمة للاستشارات القانونية "
          "وأرغب في الاستفسار عن خدمة قانونية.")
MSG_EN = ("Hello, I came from the Fatima for Legal Consultant website "
          "and would like to ask about a legal matter.")
HREF_AR = ("https://wa.me/971502959998?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85+%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C+%D9%88%D8%B5%D9%84%D8%AA+%D8%A5%D9%84%D9%89+%D9%85%D9%88%D9%82%D8%B9+%D9%81%D8%A7%D8%B7%D9%85%D8%A9+%D9%84%D9%84%D8%A7%D8%B3%D8%AA%D8%B4%D8%A7%D8%B1%D8%A7%D8%AA+%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%D8%A9+%D9%88%D8%A3%D8%B1%D8%BA%D8%A8+%D9%81%D9%8A+%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D9%81%D8%B3%D8%A7%D8%B1+%D8%B9%D9%86+%D8%AE%D8%AF%D9%85%D8%A9+%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%D8%A9.")
HREF_EN = ("https://wa.me/971502959998?text=Hello%2C+I+came+from+the+Fatima+for+Legal+Consultant+website+and+would+like+to+ask+about+a+legal+matter.")


def wa_anchor(href, msg, label):
    msg = msg.replace("&", "&amp;").replace('"', "&quot;")
    return ('<a class="wa-fab" href="%s" data-wa="%s" data-msg="%s" '
            'target="_blank" rel="noopener" aria-label="%s">%s</a>'
            % (href, WA_BASE, msg, label, SVG))


WA_AR = wa_anchor(HREF_AR, MSG_AR, "تواصل مع المكتب على واتساب")
WA_EN = wa_anchor(HREF_EN, MSG_EN, "Message the office on WhatsApp")

SWITCH_AR = ('<div class="lang-switch" role="group" aria-label="اللغة">'
             '<span class="lang-on" aria-current="true">عربي</span>'
             '<a href="{en}" hreflang="en" lang="en">English</a></div>')
SWITCH_EN = ('<div class="lang-switch" role="group" aria-label="Language">'
             '<a href="{ar}" hreflang="ar" lang="ar">عربي</a>'
             '<span class="lang-on" aria-current="true">English</span></div>')

HREFLANG = ('<link rel="alternate" hreflang="ar" href="{d}{ar}">\n'
            '<link rel="alternate" hreflang="en" href="{d}{en}">\n'
            '<link rel="alternate" hreflang="x-default" href="{d}{ar}">')

TAG = re.compile(r"<[^>]*>")


def ar_url(p):
    return "/" if p == "index" else "/%s.html" % p


def en_url(p):
    return "/en/" if p == "index" else "/en/%s.html" % p


def strip_injected(html):
    html = re.sub(r'\n?<a class="wa-fab".*?</a>', "", html, flags=re.S)
    html = re.sub(r'\n?\s*<div class="lang-switch".*?</div>', "", html, flags=re.S)
    html = re.sub(r'\n?<link rel="alternate"[^>]*>', "", html)
    return html


def inject(html, page):
    html = strip_injected(html)
    ar, en = ar_url(page), en_url(page)
    html = html.replace("</head>", HREFLANG.format(d=DOMAIN, ar=ar, en=en) + "\n</head>", 1)
    html = html.replace('<div class="header-actions">',
                        '<div class="header-actions">\n      ' + SWITCH_AR.format(en=en), 1)
    html = html.replace("</body>", WA_AR + "\n</body>", 1)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*"',
                  lambda m: m.group(1) + DOMAIN + ar + '"', html)
    return html


# ---------------------------------------------------------------- text mapping
def apply_map(html, mapping):
    """Replace exact text nodes and exact attribute values."""
    parts = re.split(r"(<[^>]*>)", html)
    missing = []
    for i, seg in enumerate(parts):
        if not seg or seg.startswith("<"):
            continue
        key = seg.strip()
        if key and any("\u0600" <= c <= "\u06FF" for c in key):
            if key in mapping:
                lead = seg[:len(seg) - len(seg.lstrip())]
                trail = seg[len(seg.rstrip()):]
                parts[i] = lead + mapping[key] + trail
            else:
                missing.append(key)

    out = "".join(parts)

    def attr_sub(m):
        name, val = m.group(1), m.group(2)
        if val in mapping:
            return '%s="%s"' % (name, mapping[val])
        return m.group(0)

    out = re.sub(r'\b(content|alt|aria-label|placeholder|title|data-demo|value)="([^"]*)"',
                 attr_sub, out)
    return out, missing


def to_english(html, page, mapping):
    ar, en = ar_url(page), en_url(page)
    body = html.replace(SWITCH_AR.format(en=en), "@@SWITCH@@")
    body = body.replace(WA_AR, "@@WAFAB@@")
    body, missing = apply_map(body, mapping)
    body = body.replace('<html lang="ar" dir="rtl">', '<html lang="en" dir="ltr">')
    body = body.replace('content="ar_AE"', 'content="en_AE"')
    body = re.sub(r'(<meta property="og:url" content="[^"]*?)' + re.escape(ar) + '"',
                  lambda m: m.group(1) + "/en/" + ("" if page == "index" else page + ".html") + '"', body)
    # every relative internal link on an English page points at its English twin
    body = body.replace('href="/en/', 'href="@@EN@@').replace('href="/', 'href="/en/')
    body = body.replace('href="@@EN@@', 'href="/en/').replace('href="/en/en/', 'href="/en/')
    # assets stay at the site root, only pages live under /en/
    for a in ('assets/', 'favicon.png', 'styles.css'):
        body = body.replace('href="/en/' + a, 'href="/' + a)
    body = body.replace(
        '<!-- نموذج عرض: سطران فقط عند التسليم — وسم robots هنا إلى index, follow، وملف robots.txt إلى Allow: / -->',
        '<!-- Demo build: two lines to change at handover - the robots meta here to index, follow, and robots.txt to Allow: / -->')
    body = body.replace("@@SWITCH@@", SWITCH_EN.format(ar=ar))
    body = body.replace("@@WAFAB@@", WA_EN)
    return body, missing


def main():
    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    keys = json.load(open(os.path.join(ROOT, "i18n", "keys.json"), encoding="utf-8"))
    shared = json.load(open(os.path.join(ROOT, "i18n", "_shared.json"), encoding="utf-8"))
    strings = keys["strings"]
    report = []
    for p in PAGES:
        src = os.path.join(ROOT, p + ".html")
        html = open(src, encoding="utf-8").read()
        html = inject(html, p)
        open(src, "w", encoding="utf-8").write(html)

        mpath = os.path.join(ROOT, "i18n", p + ".json")
        if not os.path.exists(mpath):
            continue
        m = dict(shared)
        m.update(json.load(open(mpath, encoding="utf-8")))
        missing_keys = [i for i in keys["pages"][p] if str(i) not in m]
        mapping = {strings[int(k)]: v for k, v in m.items() if int(k) < len(strings)}
        out, missing = to_english(html, p, mapping)
        open(os.path.join(ROOT, "en", p + ".html"), "w", encoding="utf-8").write(out)
        report.append((p, len(missing_keys), missing_keys[:8], missing[:4]))

    for p, n, k, m in report:
        print("%-12s missing-in-map:%d %s | untranslated:%s" % (p, n, k, m))

    robots = ("# نموذج عرض تجريبي — غير مفتوح للفهرسة حتى يُسلَّم للعميل.\n"
              "# عند الإطلاق الفعلي: استبدل Disallow: / بـ Allow: /، واجعل وسم robots في الصفحات index, follow.\n"
              "User-agent: *\nDisallow: /\n\nSitemap: %s/sitemap.xml\n" % DOMAIN)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(robots)

    urls = []
    for p in PAGES:
        pr = "1.0" if p == "index" else "0.8"
        urls.append("  <url><loc>%s%s</loc><priority>%s</priority></url>" % (DOMAIN, ar_url(p), pr))
        urls.append("  <url><loc>%s%s</loc><priority>%s</priority></url>" % (DOMAIN, en_url(p), pr))
    sm = ('<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(sm)


if __name__ == "__main__":
    main()
