# mess.py VIDEO START AUSGABEPRAEFIX [schritt]: Ausreisser (ein Bild weicht von beiden Nachbarn ab) + Kontaktboegen (4x4, alle schritt s)
import sys, subprocess, numpy as np
from PIL import Image, ImageDraw
v, a0, pre = sys.argv[1], float(sys.argv[2]), sys.argv[3]; st = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
W, H = 160, 90
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", v, "-vf", "scale=%d:%d" % (W, H), "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
F = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(F[1:] - F[:-1]).mean((1, 2)); d2 = np.abs(F[2:] - F[:-2]).mean((1, 2))
aus = [(i + 1, d[i], d[i + 1], d2[i]) for i in range(len(d) - 1) if min(d[i], d[i + 1]) > 3.0 and d2[i] < 0.5 * min(d[i], d[i + 1])]
print(v, "Bilder", len(F), "mittl. Aenderung %.2f max %.2f bei %.2f s" % (d.mean(), d.max(), a0 + d.argmax() / 30))
print("Ausreisser:", [(round(a0 + i / 30, 2), round(float(x), 1), round(float(y), 1), round(float(z), 1)) for i, x, y, z in aus][:30])
gr = [(round(a0 + i / 30, 2), round(float(d[i]), 1)) for i in range(len(d)) if d[i] > 12]; print("grosse Spruenge:", gr[:30])
dk = [round(a0 + i / 30, 1) for i in range(0, len(F), 30) if F[i].mean() < 22]; print("sehr dunkel (Mittel<22):", dk)
n = int(len(F) / 30 / st) + 1
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", v, "-vf", "fps=1/%g,scale=480:270" % st, pre + "_%03d.png"])
import glob, os
fs = sorted(glob.glob(pre + "_[0-9][0-9][0-9].png"))
for k in range(0, len(fs), 16):
    s = Image.new("RGB", (1920, 1080)); dr = ImageDraw.Draw(s)
    for i, f in enumerate(fs[k:k + 16]):
        x, y = (i % 4) * 480, (i // 4) * 270; s.paste(Image.open(f), (x, y)); dr.text((x + 6, y + 4), "%.0f" % (a0 + (k + i) * st + st / 2), fill=(255, 255, 0))
    s.save("%s_bogen%02d.jpg" % (pre, k // 16), quality=85)
for f in fs: os.remove(f)
print("Boegen", (len(fs) + 15) // 16)
