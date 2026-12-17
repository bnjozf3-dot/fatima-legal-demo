#!/usr/bin/env python3
"""Remap i18n/_shared.json from old indices to the current keys.json indices."""
import glob, json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)
B = sorted(glob.glob("/tmp/ft-backup-*"))[-1]
old_strings = json.load(open(B + "/i18n/keys.json", encoding="utf-8"))["strings"]
new_strings = json.load(open("i18n/keys.json", encoding="utf-8"))["strings"]
pos = {s: i for i, s in enumerate(new_strings)}
old_shared = json.load(open(B + "/i18n/_shared.json", encoding="utf-8"))
new_shared = {}
lost = []
for k, v in old_shared.items():
    i = int(k)
    if i < len(old_strings):
        s = old_strings[i]
        if s in pos:
            new_shared[str(pos[s])] = v
        else:
            lost.append(s)
json.dump(new_shared, open("i18n/_shared.json", "w", encoding="utf-8"),
          ensure_ascii=False, indent=0)
print("shared:", len(old_shared), "->", len(new_shared), "| dropped:", len(lost))
for s in lost:
    print("  -", s[:80])
