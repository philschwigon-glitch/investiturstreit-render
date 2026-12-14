import sys, glob
from PIL import Image, ImageDraw
d, pre, out = sys.argv[1], sys.argv[2], sys.argv[3]; sel = sys.argv[4:]
f = sorted(glob.glob("%s/%s_*.jpg" % (d, pre)), key=lambda n: float(n.rsplit("_", 1)[1][:-4]))
if sel: f = [n for n in f if n.rsplit("_", 1)[1][:-4] in sel]
for k in range(0, len(f), 9):
    s = Image.new("RGB", (1920, 1080)); dr = ImageDraw.Draw(s)
    for i, n in enumerate(f[k:k + 9]): x, y = (i % 3) * 640, (i // 3) * 360; s.paste(Image.open(n).resize((640, 360)), (x, y)); dr.text((x + 6, y + 4), n.rsplit("_", 1)[1][:-4], fill=(255, 255, 0))
    s.save("%s%d.jpg" % (out, k // 9), quality=86)
print(len(f))
