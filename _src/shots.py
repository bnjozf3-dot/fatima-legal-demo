import subprocess, os, sys, time

def _crop(im):
    w,h=im.size
    px=im.load()
    y=h-1
    while y>0:
        row_white=all(sum(px[x,y])>735 for x in range(0,w,17))
        if not row_white: break
        y-=1
    return im.crop((0,0,w,min(h,y+2)))

from PIL import Image

ROOT = "/downloads/ft-legal"
PAGES = [("index", "home", 6401), ("services", "services", 4858),
         ("about", "about", 6350), ("contact", "contact", 3867)]
H = 2000
HEADER = 66
STEP = H - HEADER

srv = subprocess.Popen([sys.executable, "-m", "http.server", "8899"], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.5)
try:
    for page, name, total in PAGES:
        base = open(os.path.join(ROOT, page + ".html"), encoding="utf-8").read().replace('loading="lazy"', 'loading="eager"')
        shot = os.path.join(ROOT, "_s_%s.html" % page)
        parts = []
        i = 0
        while i * STEP < total:
            if i == 0:
                html = base
            else:
                css = "<style>.site-header,.wa-fab{display:none!important}body{margin-top:-%dpx}</style>" % (i * STEP)
                html = base.replace("</head>", css + "</head>")
            out = "/tmp/seg_%s_%d.png" % (name, i)
            open(shot, "w", encoding="utf-8").write(html)
            subprocess.run(["timeout", "45", "google-chrome", "--headless=new", "--no-sandbox",
                            "--disable-gpu", "--hide-scrollbars", "--run-all-compositor-stages-before-draw",
                            "--virtual-time-budget=15000", "--window-size=1440,%d" % H,
                            "--screenshot=" + out, "http://localhost:8899/_s_%s.html" % page],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            parts.append((out, i))
            i += 1
            if i > 6:
                break
        canvas = Image.new("RGB", (1440, total + HEADER), "white")  # autocrop below
        y = 0
        for out, idx in parts:
            im = Image.open(out).convert("RGB")
            crop = im.crop((0, 0, 1440, H)) if idx == 0 else im.crop((0, HEADER, 1440, H))
            canvas.paste(crop, (0, y))
            y += crop.height
        canvas = canvas.crop((0, 0, 1440, min(total, y)))
        canvas = _crop(canvas)
        canvas.save("/downloads/v14-%s-1440.png" % name)
        print(name, canvas.size)
        os.remove(shot)
finally:
    srv.terminate()
