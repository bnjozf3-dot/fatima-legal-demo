#!/usr/bin/env python3
"""Splice the new homepage sections, remap i18n maps, regenerate keys and English."""
import json, os, shutil, subprocess, sys, time

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

# 0. backup
bak = "/tmp/ft-backup-" + time.strftime("%H%M%S")
shutil.copytree(ROOT, bak, ignore=shutil.ignore_patterns("assets"))
print("backup:", bak)

# 1. old english maps as {arabic: english}
old_keys = json.load(open("i18n/keys.json", encoding="utf-8"))
old_strings = old_keys["strings"]
shared = json.load(open("i18n/_shared.json", encoding="utf-8"))


def as_strings(m):
    out = {}
    for k, v in m.items():
        i = int(k)
        if i < len(old_strings):
            out[old_strings[i]] = v
    return out


page_maps = {}
for f in sorted(os.listdir("i18n")):
    if f.endswith(".json") and f not in ("keys.json", "_shared.json"):
        page_maps[f[:-5]] = as_strings(json.load(open("i18n/" + f, encoding="utf-8")))

# 2. splice sections into index.html
html = open("index.html", encoding="utf-8").read()


def replace_section(html, sid, new_block):
    i = html.index('id="%s"' % sid)
    start = html.rindex("<section", 0, i)
    end = html.index("\n  </section>", start) + len("\n  </section>")
    return html[:start] + new_block.rstrip("\n") + html[end:]


for sid, frag in (("approach", "frag_approach.html"),
                  ("faq", "frag_faq.html"),
                  ("team", "frag_team.html")):
    html = replace_section(html, sid, open(frag, encoding="utf-8").read())

offices = open("frag_offices.html", encoding="utf-8").read().rstrip("\n")
i = html.index('id="contact"')
start = html.rindex("<section", 0, i)
html = html[:start] + offices + "\n\n" + html[start:]
open("index.html", "w", encoding="utf-8").write(html)
print("index.html spliced:", len(html), "bytes")

# 3. css
with open("styles.css", "a", encoding="utf-8") as fh:
    fh.write("\n" + open("frag_css.css", encoding="utf-8").read())

# 4. regenerate keys
subprocess.run([sys.executable, "gen_keys.py"], check=True)
new_keys = json.load(open("i18n/keys.json", encoding="utf-8"))
new_strings = new_keys["strings"]
pos = {s: i for i, s in enumerate(new_strings)}

# 5. remap every page map, fill new strings from i18n_new.json
fresh = json.load(open("i18n_new.json", encoding="utf-8"))
shared_map = dict(shared)
unknown = []
for page, m in page_maps.items():
    newmap = {}
    for ar, en in m.items():
        if ar in pos:
            newmap[str(pos[ar])] = en
    json.dump(newmap, open("i18n/%s.json" % page, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0)
    if page == "index":
        for s in new_strings:
            if s in m:
                continue
            if s in fresh:
                newmap[str(pos[s])] = fresh[s]
            elif s in shared_map:
                pass
            else:
                unknown.append(s)
        json.dump(newmap, open("i18n/index.json", "w", encoding="utf-8"),
                  ensure_ascii=False, indent=0)

print("total strings:", len(new_strings), "| index keys:", len(json.load(open("i18n/index.json"))))
print("uncovered new strings:", len(unknown))
for s in unknown:
    print("  -", s[:90])
