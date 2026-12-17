#!/usr/bin/env python3
"""Collect every translatable string (text node or attribute value) from the
Arabic pages, number them once, and record which numbers each page uses.
Writes i18n/keys.json. Re-run only after the Arabic copy is final."""
import json, os, re
from build import PAGES, ROOT
import html as H

ATTRS = ("content", "alt", "aria-label", "placeholder", "title", "data-demo", "value")
strings, index = [], {}
pages = {}
for p in PAGES:
    s = open(os.path.join(ROOT, p + ".html"), encoding="utf-8").read()
    used = []
    def add(v):
        v = H.unescape(v).strip()
        if not v or not any("\u0600" <= c <= "\u06FF" for c in v):
            return
        if v not in index:
            index[v] = len(strings); strings.append(v)
        if index[v] not in used:
            used.append(index[v])
    for seg in re.split(r"(<[^>]*>)", s):
        if seg and not seg.startswith("<"):
            add(seg)
    for m in re.finditer(r'\b(%s)="([^"]*)"' % "|".join(ATTRS), s):
        add(m.group(2))
    pages[p] = used
json.dump({"strings": strings, "pages": pages}, open(os.path.join(ROOT, "i18n", "keys.json"), "w"),
          ensure_ascii=False, indent=0)
print("unique strings:", len(strings))
for p in PAGES: print(p, len(pages[p]))
