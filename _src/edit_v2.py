#!/usr/bin/env python3
"""Editorial redesign: services -> rows, add the fields band under the hero."""
import re, os, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
html = open("index.html", encoding="utf-8").read()

# ---------- 1. services: cards -> editorial rows ----------
start = html.index('<div class="svc-cards">')
end = html.index('<div class="svc-actions">')
block = html[start:end]
cards = re.findall(r'<article class="svc-card">(.*?)</article>', block, re.S)
rows = ['<ol class="svc-rows">']
for i, c in enumerate(cards, 1):
    ico = re.search(r'<span class="svc-icon">(.*?)</span>', c, re.S).group(1)
    title = re.search(r'<h3>(.*?)</h3>', c, re.S).group(1).strip()
    desc = re.search(r'<p>(.*?)</p>', c, re.S).group(1).strip()
    rows.append(
        '          <li><a class="svc-row" href="/services.html">'
        '<span class="svc-ico">%s</span>'
        '<span class="svc-title">%s</span>'
        '<span class="svc-desc">%s</span></a></li>' % (ico, title, desc))
rows.append('        </ol>\n        ')
html = html[:start] + "\n        ".join(rows) + html[end:]
print("services rows:", len(cards))

# ---------- 2. fields band under the hero ----------
band_items = ["عقود الشركات", "نزاع تجاري", "إنشاء ومقاولات", "عمل وإقامة",
              "ملكية فكرية", "عقار وإيجار", "ميراث وتركة", "تأمين", "وكالة"]
parts = []
for i, t in enumerate(band_items):
    if i:
        parts.append("<i></i>")
    parts.append("<span>%s</span>" % t)
band = ('\n  <section class="fields-band" aria-label="مجالات العمل">\n'
        '    <div class="wrap"><div class="fields-track">%s</div></div>\n'
        '  </section>' % "".join(parts))

hstart = html.index('<section class="hero">')
hend = html.index("\n  </section>", hstart) + len("\n  </section>")
html = html[:hend] + band + html[hend:]
open("index.html", "w", encoding="utf-8").write(html)
print("band inserted; index bytes:", len(html))
