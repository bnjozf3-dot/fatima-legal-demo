import json, os
ROOT = "/downloads/ft-legal"
keys = json.load(open(os.path.join(ROOT, "i18n", "keys.json"), encoding="utf-8"))
strings = keys["strings"]
shared = json.load(open(os.path.join(ROOT, "i18n", "_shared.json"), encoding="utf-8"))
for p in keys["pages"]:
    mp = os.path.join(ROOT, "i18n", p + ".json")
    m = dict(shared)
    if os.path.exists(mp):
        m.update(json.load(open(mp, encoding="utf-8")))
    miss = [i for i in keys["pages"][p] if str(i) not in m]
    if not miss:
        continue
    print("==", p)
    for i in miss:
        print("  %d\t%s" % (i, strings[i]))
