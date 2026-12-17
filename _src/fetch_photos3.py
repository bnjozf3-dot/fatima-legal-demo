import subprocess, os
from PIL import Image

ids = {
 "8731036":"lawbook-desk","7876088":"book-binder","8850742":"lawbook-close",
 "37889825":"books-legal","3927126":"books-shelf","8730785":"lawbook-podium",
 "7643758":"boardroom","35730225":"meeting-modern","36765731":"meeting-modern2",
 "1367274":"boardroom-team","1181615":"glass-meeting","16322154":"books-browse",
 "37587333":"dubai-facade","40447832":"dubai-facade2","31355464":"dubai-building",
 "27277170":"facade-geo","39823306":"facade-color","18435543":"dubai-white",
}
out = "/downloads/ft-legal/assets"
os.makedirs("/tmp/px3", exist_ok=True)
for pid, name in ids.items():
    jpg = "/tmp/px3/%s.jpg" % pid
    if not os.path.exists(jpg):
        subprocess.run(["curl", "-sS", "--max-time", "40", "-o", jpg,
            "https://images.pexels.com/photos/%s/pexels-photo-%s.jpeg?auto=compress&cs=tinysrgb&w=1600" % (pid, pid)],
            check=False)
    try:
        im = Image.open(jpg).convert("RGB")
    except Exception as e:
        print("FAIL", pid, name, e)
        continue
    w, h = im.size
    nw = min(1400, w)
    im = im.resize((nw, int(h * nw / w)), Image.LANCZOS)
    p = "%s/ph-%s.webp" % (out, name)
    im.save(p, "WEBP", quality=80, method=6)
    print("%-16s %dx%d %dKB" % (name, w, h, os.path.getsize(p) // 1024))
