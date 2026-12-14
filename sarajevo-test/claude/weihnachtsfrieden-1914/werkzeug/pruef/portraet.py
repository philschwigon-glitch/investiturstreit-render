"""portraet.py ZIEL.jpg  -> Kopf gross: Wenzl und zwei Kameraden, je von vorn, schraeg, von der Seite (auf Augenhoehe). Aus code/ aufrufen.
Zum Beurteilen der Kopfform und der Gesichter, bevor gerendert wird."""
import sys, math; sys.path.insert(0, ".")
import numpy as np
from PIL import Image
import drei, innen as I, lechfeld as LF
from drei import Cam, Geo
R = drei.Renderer()
R.env.update(sunDir=(0.62, -0.55, 0.56), sunCol=(1.10, 1.03, 0.92), skyCol=(0.50, 0.55, 0.64), gndCol=(0.36, 0.34, 0.31), fogCol=(0.62, 0.64, 0.66), zenith=(0.50, 0.56, 0.66), stars=0.0)
bd = Geo(); bd.box((-6, -6, -0.02), (6, 6, 0.0), (0.42, 0.40, 0.34)); m_bd = R.mesh(bd)
fig = [R.mesh(LF.landser(wenzl=True, art=3, rucksack=False)), R.mesh(LF.landser(art=5, rucksack=False, hair=(0.20, 0.15, 0.10))), R.mesh(LF.landser(art=8, bart="schnauz", rucksack=False, hair=(0.13, 0.10, 0.08)))]
reihen = []
for m in fig:
    zeile = []
    for az in (0.0, 38.0, 90.0):                                # Figur blickt nach +x; Kamera: von vorn = Blick nach -x (az 270)
        cam = Cam((0.0, 0.0, 1.60), 1.15, 270.0 - az, 2.0, 24.0); R.begin(cam, fog=0.0); R.draw(m_bd); R.draw(m, I.place(0, 0, 0, 0)); im = Image.fromarray(R.end(bloom=0.3, vig=0.2)); w, h = im.size
        zeile.append(im.crop((w // 2 - h // 2, 0, w // 2 + h // 2, h)).resize((560, 560), Image.LANCZOS))
    reihen.append(zeile)
g = Image.new("RGB", (560 * 3, 560 * len(reihen)))
for r, z in enumerate(reihen):
    for c, b in enumerate(z): g.paste(b, (c * 560, r * 560))
g.save(sys.argv[1], quality=92)
