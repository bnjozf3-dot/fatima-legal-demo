import re, os

ROOT = "/downloads/ft-legal"

def splice(page, main_file):
    p = os.path.join(ROOT, page + ".html")
    html = open(p, encoding="utf-8").read()
    new_main = open(os.path.join(ROOT, "_src", main_file), encoding="utf-8").read().rstrip() + "\n"
    start = html.index('<main id="main">')
    end = html.index("</main>") + len("</main>")
    out = html[:start] + new_main.rstrip("\n") + html[end:]
    open(p, "w", encoding="utf-8").write(out)
    print(page, "main replaced:", len(html), "->", len(out))

splice("index", "main_index.html")
splice("about", "main_about.html")

css = open(os.path.join(ROOT, "styles.css"), encoding="utf-8").read()
if "v13 — image-led rhythm" not in css:
    layer = open(os.path.join(ROOT, "_src", "v13.css"), encoding="utf-8").read()
    open(os.path.join(ROOT, "styles.css"), "a", encoding="utf-8").write("\n" + layer)
    print("css appended")
else:
    print("css already present")
