#!/usr/bin/env python3
"""Re-run gen_keys and remap every i18n map (pages + shared) from old indices to new."""
import glob, json, os, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

prev = json.load(open("i18n/keys.json", encoding="utf-8"))["strings"]
maps = {}
for f in sorted(os.listdir("i18n")):
    if f.endswith(".json") and f != "keys.json":
        maps[f] = json.load(open("i18n/" + f, encoding="utf-8"))
shutil.copy("i18n/keys.json", "/tmp/keys_prev.json")

subprocess.run([sys.executable, "gen_keys.py"], check=True)
new = json.load(open("i18n/keys.json", encoding="utf-8"))["strings"]
pos = {s: i for i, s in enumerate(new)}

lost_total = 0
for f, m in maps.items():
    out = {}
    lost = []
    for k, v in m.items():
        i = int(k)
        if i < len(prev):
            s = prev[i]
            if s in pos:
                out[str(pos[s])] = v
            else:
                lost.append(s)
    json.dump(out, open("i18n/" + f, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    lost_total += len(lost)
    if lost:
        print("%-18s dropped %d: %s" % (f, len(lost), [s[:40] for s in lost[:4]]))
print("strings:", len(prev), "->", len(new), "| dropped total:", lost_total)
