import subprocess, os
from PIL import Image

ids = {
 "10347163":"woman-office-a","10347134":"woman-office-b","10347162":"woman-office-c",
 "8937937":"woman-office-d","6457513":"women-talk","10041256":"woman-portrait",
 "7964204":"docs-table","7731351":"doc-sign","8441808":"doc-hold",
 "8730980":"docs-review","8292838":"writing-doc","8837564":"docs-discuss",
 "22725910":"lobby-a","7534185":"lobby-b","5511103":"reception",
 "36923562":"lobby-c","30769537":"lobby-d","7750095":"lobby-e",
}
out = "/downloads/ft-legal/assets"
os.makedirs("/tmp/px2", exist_ok=True)
for pid, name in ids.items():
    jpg = "/tmp/px2/%s.jpg" % pid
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
    print("%-16s %dx%d %dKB" % (name, w, h, os.path.getsize(p) // 1024))
