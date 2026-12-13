"""Pruefbild: Mengenfiguren und der Herden-Baukasten (Bildfolge), ohne Welt. Aufruf: python3 t_gang.py OUT.jpg"""
import sys, math; sys.path.insert(0, '.')
from PIL import Image
import drei, leben, lechfeld as LF, innen as I, numpy as np, gemein as KG
from drei import Cam, Geo
R = drei.Renderer(); g = Geo(); g.box((-40, -40, -0.1), (40, 40, 0), (0.36, 0.38, 0.24))
for k, kw in enumerate((dict(), dict(phase=0.0), dict(phase=0.25), dict(phase=0.5), dict(sitz=True), dict(liegt=True), dict(muetze=False, gepaeck=False, gewehr=False), dict(col=(0.17, 0.20, 0.34), hose=(0.62, 0.17, 0.14), hut=(0.66, 0.15, 0.13), gepaeck=False, gewehr=False))): I.put(g, LF.mann(**kw), -20.0, -4.0 + k * 1.1, 0.0, -0.4)
I.put(g, leben.hund(), -18.0, -4.0); I.put(g, leben.hund(gang=1.0), -18.0, -3.0); I.put(g, leben.huhn(), -18.0, -2.0); I.put(g, leben.huhn(1.0), -18.0, -1.5); I.put(g, leben.kuh(0.25, 1.0, joch=True), -18.0, 1.0)
m = R.mesh(g); R.env = dict(R.env, sunDir=(-0.50, -0.70, 0.33), sunCol=(1.78, 1.38, 0.94), skyCol=(0.40, 0.48, 0.64), gndCol=(0.26, 0.26, 0.27)); R.sonne([m], center=(0, 0, 0), radius=30, soft=0.5)
r = np.random.default_rng(3); H = leben.Herde(R, lambda v, kopf, gang, amp: leben.schaf(kopf, v == 1, gang, amp), 9, r, farben=2); O = [(r.uniform(-5, 5), r.uniform(-4, 4)) for _ in range(9)]
ims = []
cam = KG.lupencam((-19.0, -0.5, 0.0), 250, 14, 11.0, 0.9, 30); R.begin(cam, fog=0.0); R.draw(m); ims.append(Image.fromarray(R.end(None, bloom=0.2, thr=1.0, vig=0.0, fade=1.0)).resize((960, 540)))
for t in np.arange(0.0, 11 * 0.6, 0.6):
    cam = Cam((0, 0, 0), 22, 20, 28, 30); R.begin(cam, fog=0.0); R.draw(m); H.zeichne(float(t) + 40.0, lambda i, tt: O[i]); ims.append(Image.fromarray(R.end(None, bloom=0.2, thr=1.0, vig=0.0, fade=1.0)).resize((960, 540)))
im = Image.new('RGB', (1920, 540 * 6))
for i, a in enumerate(ims): im.paste(a, ((i % 2) * 960, (i // 2) * 540))
im.save(sys.argv[1], quality=88)
