"""Wo flimmert es? python3 flimmerkarte.py SZENE AUSGABE.jpg T [T ...]  (aus code/ starten)
Rendert je T drei aufeinanderfolgende Bilder (T, T+1/30, T+2/30), rechnet |B1 - (B0+B2)/2| (zweite Differenz in der Zeit) und legt sie rot
ueber das mittlere Bild. Ruhige Bewegung gibt fast nichts, Flimmern (hell-dunkel-hell) leuchtet rot. Unten: Anteil Punkte > 12 Graustufen."""
import sys, importlib, numpy as np
sys.path.insert(0, ".")
from PIL import Image, ImageDraw
m = importlib.import_module(sys.argv[1]); Z = m.Szene(); out = []
for a in sys.argv[3:]:
    ta = float(a); import drei; B = [np.asarray(drei.bild(Z, ta + k / 30.0 - Z.A0), np.float32) for k in range(3)]
    g = [b.mean(2) for b in B]; d = np.abs(g[1] - 0.5 * (g[0] + g[2])); w = np.clip(d / 20.0, 0, 1)[..., None]
    im = (B[1] * 0.55 * (1 - w) + np.array((255, 30, 30), np.float32) * w + B[1] * 0.45 * (1 - w)).clip(0, 255).astype(np.uint8)
    I_ = Image.fromarray(im); ImageDraw.Draw(I_).text((20, 20), "%s  %.2f s  >12: %.2f %%  Mittel %.2f" % (sys.argv[1], ta, (d > 12).mean() * 100, d.mean()), fill=(255, 255, 0))
    out.append(I_); print("%.2f  >12: %.3f %%  Mittel %.3f" % (ta, (d > 12).mean() * 100, d.mean()), flush=True)
W, H = out[0].size; S = Image.new("RGB", (W, H * len(out)))
for i, o in enumerate(out): S.paste(o, (0, i * H))
S.save(sys.argv[2], quality=88)
