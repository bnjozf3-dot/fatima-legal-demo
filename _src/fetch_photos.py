import subprocess, os
from PIL import Image

ids = {
 "5668792":"law-team-a","5673490":"law-team-b","8112162":"meeting-a",
 "4427498":"lawyers-talk","7876093":"lawyer-desk","7841456":"office-group",
 "8428084":"handshake-a","7821947":"handshake-b","5668510":"deal-office",
 "5511094":"office-interior","7841490":"doc-show","8112180":"handshake-c",
 "31413041":"dubai-a","34130500":"dubai-b","35172412":"dubai-c",
 "7841816":"writing","8837506":"handshake-d",
}
out = "/downloads/ft-legal/assets"
os.makedirs("/tmp/px", exist_ok=True)
for pid, name in ids.items():
    jpg = "/tmp/px/%s.jpg" % pid
    if not os.path.exists(jpg):
        subprocess.run(["curl", "-sS", "--max-time", "45", "-o", jpg,
            "https://images.pexels.com/photos/%s/pexels-photo-%s.jpeg?auto=compress&cs=tinysrgb&w=1800" % (pid, pid)],
            check=False)
    try:
        im = Image.open(jpg).convert("RGB")
    except Exception as e:
        print("FAIL", pid, name, e)
        continue
    w, h = im.size
    nw = min(1600, w)
    im = im.resize((nw, int(h * nw / w)), Image.LANCZOS)
    p = "%s/ph-%s.webp" % (out, name)
    im.save(p, "WEBP", quality=82, method=6)
    print("%-16s %dx%d -> %s %dKB" % (name, w, h, im.size, os.path.getsize(p) // 1024))
