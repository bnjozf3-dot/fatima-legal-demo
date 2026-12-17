"""Mobile full-length screenshots at 390x844 via Chrome DevTools Protocol (stdlib only)."""
import base64, hashlib, json, os, socket, struct, subprocess, sys, time, urllib.request
from PIL import Image

W, H = 390, 844


class CDP:
    def __init__(self, port=9333):
        self.port = port
        self.p = subprocess.Popen([
            "google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu",
            "--hide-scrollbars", "--remote-debugging-port=%d" % port,
            "--user-data-dir=/tmp/cdp-profile-%d" % port,
            "--window-size=%d,%d" % (W, H), "about:blank"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self._id = 0
        for _ in range(80):
            try:
                data = json.load(urllib.request.urlopen("http://127.0.0.1:%d/json/list" % port))
                pages = [t for t in data if t.get("type") == "page"]
                if pages:
                    break
            except Exception:
                pass
            time.sleep(0.25)
        ws = pages[0]["webSocketDebuggerUrl"]
        path = ws.split(str(port), 1)[1]
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=60)
        key = base64.b64encode(os.urandom(16)).decode()
        req = ("GET %s HTTP/1.1\r\nHost: 127.0.0.1:%d\r\nUpgrade: websocket\r\n"
               "Connection: Upgrade\r\nSec-WebSocket-Key: %s\r\n"
               "Sec-WebSocket-Version: 13\r\n\r\n" % (path, port, key))
        self.sock.sendall(req.encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            buf += self.sock.recv(4096)
        self.buf = buf.split(b"\r\n\r\n", 1)[1]
        self.send("Page.enable")
        self.send("Runtime.enable")
        self.send("Emulation.setDeviceMetricsOverride", {
            "width": W, "height": H, "deviceScaleFactor": 1, "mobile": True})
        self.send("Emulation.setTouchEmulationEnabled", {"enabled": True})

    def _read(self, n):
        while len(self.buf) < n:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise IOError("socket closed")
            self.buf += chunk
        out, self.buf = self.buf[:n], self.buf[n:]
        return out

    def send(self, method, params=None):
        self._id += 1
        msg = {"id": self._id, "method": method}
        if params:
            msg["params"] = params
        raw = json.dumps(msg).encode()
        mask = os.urandom(4)
        n = len(raw)
        head = b"\x81"
        if n < 126:
            head += bytes([0x80 | n])
        elif n < 65536:
            head += bytes([0x80 | 126]) + struct.pack(">H", n)
        else:
            head += bytes([0x80 | 127]) + struct.pack(">Q", n)
        masked = bytes(b ^ mask[i % 4] for i, b in enumerate(raw))
        self.sock.sendall(head + mask + masked)
        while True:
            frame = self._frame()
            if frame.get("id") == self._id:
                return frame

    def _frame(self):
        b1, b2 = self._read(2)
        op = b1 & 0x0F
        ln = b2 & 0x7F
        if ln == 126:
            ln = struct.unpack(">H", self._read(2))[0]
        elif ln == 127:
            ln = struct.unpack(">Q", self._read(8))[0]
        payload = self._read(ln) if ln else b""
        if op == 0x8:
            raise IOError("closed")
        if op == 0x9:
            return self._frame()
        return json.loads(payload.decode())

    def ev(self, expr):
        r = self.send("Runtime.evaluate", {"expression": expr, "returnByValue": True,
                                          "awaitPromise": True})
        return r.get("result", {}).get("result", {}).get("value")

    def goto(self, url, settle=3.0):
        self.send("Page.navigate", {"url": url})
        time.sleep(settle)

    def shot(self, path):
        r = self.send("Page.captureScreenshot", {"format": "png"})
        open(path, "wb").write(base64.b64decode(r["result"]["data"]))

    def close(self):
        try:
            self.sock.close()
        except Exception:
            pass
        self.p.terminate()


def full(url, out, css="", settle=4.0, max_slices=40):
    c = CDP()
    try:
        c.goto(url, settle)
        if css:
            c.ev("(function(){var s=document.createElement('style');s.textContent=%s;document.head.appendChild(s);})()" % json.dumps(css))
        c.ev("document.querySelectorAll('img').forEach(function(i){i.loading='eager';})")
        c.ev("new Promise(function(res){var n=0;function chk(){var im=document.images,d=0;for(var i=0;i<im.length;i++){if(im[i].complete)d++;}if(im.length&&d===im.length)return res(d);if(++n>100)return res(-d);setTimeout(chk,120);}chk();})")
        c.ev("window.scrollTo(0,0)")
        time.sleep(0.8)
        # walk the page so lazy images load
        total = c.ev("document.documentElement.scrollHeight") or H
        y = 0
        while y < total and y < H * 60:
            y += H // 2
            c.ev("window.scrollTo(0,%d)" % y)
            time.sleep(0.25)
        c.ev("window.scrollTo(0,0)")
        time.sleep(1.2)
        prev = -1
        stable = 0
        for _ in range(40):
            h = c.ev("document.documentElement.scrollHeight") or H
            if h == prev:
                stable += 1
                if stable >= 3:
                    break
            else:
                stable = 0
                prev = h
            time.sleep(0.25)
        total = c.ev("document.documentElement.scrollHeight") or H
        tiles = []
        i = 0
        y = 0
        last = -1
        while y < total and i < max_slices:
            y_act = min(y, max(0, total - H))
            if y_act == last:
                break
            last = y_act
            c.ev("window.scrollTo(0,%d)" % y_act)
            time.sleep(0.45)
            p = "/tmp/mob_%d.png" % i
            c.shot(p)
            tiles.append((p, y_act))
            y += H
            i += 1
        im = Image.new("RGB", (W, max(total, H)), "white")
        for p, off in tiles:
            im.paste(Image.open(p).convert("RGB"), (0, off))
        # trim trailing background
        BG = [(247, 245, 240), (255, 255, 255), (0, 0, 0)]
        px = im.load()
        h = im.size[1]
        yy = h - 1
        while yy > 0:
            row = [px[x, yy] for x in range(0, W, 6)]
            if not all(any(abs(p[0]-r) < 8 and abs(p[1]-g) < 8 and abs(p[2]-b) < 8 for r, g, b in BG) for p in row):
                break
            yy -= 1
        im.crop((0, 0, W, min(h, yy + 2))).save(out)
        return Image.open(out).size
    finally:
        c.close()


if __name__ == "__main__":
    url = sys.argv[1]
    out = sys.argv[2]
    css = sys.argv[3] if len(sys.argv) > 3 else ""
    print(full(url, out, css))
