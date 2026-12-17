import os, glob
from PIL import Image, ImageDraw, ImageFont

files = sorted(glob.glob("/downloads/ft-legal/assets/ph-*.webp"))
cols, cw, ch = 4, 400, 300
rows = (len(files) + cols - 1) // cols
sheet = Image.new("RGB", (cols * cw, rows * (ch + 26)), "white")
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
except Exception:
    font = ImageFont.load_default()
for i, f in enumerate(files):
    im = Image.open(f).convert("RGB")
    im.thumbnail((cw - 8, ch - 8))
    x = (i % cols) * cw + (cw - im.width) // 2
    y = (i // cols) * (ch + 26)
    sheet.paste(im, (x, y))
    d.text(((i % cols) * cw + 8, y + ch), os.path.basename(f).replace("ph-", "").replace(".webp", ""), fill="black", font=font)
sheet.save("/downloads/contact.jpg", quality=88)
print(sheet.size, len(files))
