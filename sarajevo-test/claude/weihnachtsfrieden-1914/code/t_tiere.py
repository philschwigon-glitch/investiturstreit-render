import sys, math; sys.path.insert(0, '.')
from PIL import Image
import drei, leben, innen as I, numpy as np, gemein as KG
from drei import Cam, Geo
R = drei.Renderer(); g = Geo(); g.box((-30, -30, -0.1), (30, 30, 0), (0.36, 0.38, 0.24))
I.put(g, leben.pferd(), 0, 0); I.put(g, leben.pferd((0.55, 0.52, 0.48), kopf_unten=True), 0, 2.2); I.put(g, leben.pferd((0.20, 0.15, 0.11), gang=0.6, geschirr=True), 0, -2.2); I.put(g, leben.pferd((0.44, 0.32, 0.20), gang=2.2), 3.2, -2.2)
I.put(g, leben.schaf(), 3.4, 0.3); I.put(g, leben.schaf(True), 3.4, 1.4); I.put(g, leben.schaf(False, True, gang=1.0), 4.8, 0.8); I.put(g, leben.kuh(), 3.6, 3.2); I.put(g, leben.kuh(True, gang=1.0), 6.4, 3.0)
m = R.mesh(g); R.env = dict(R.env, sunDir=(-0.50, -0.70, 0.33), sunCol=(1.78, 1.38, 0.94), skyCol=(0.40, 0.48, 0.64), gndCol=(0.26, 0.26, 0.27)); R.sonne([m], center=(2, 0, 0), radius=12, soft=0.5)
ims = []
for az in (300, 20):
    cam = KG.lupencam((2.6, 0.5, 0.0), az, 16, 12.5, 0.9, 30); R.begin(cam, fog=0.0); R.draw(m); ims.append(Image.fromarray(R.end(None, bloom=0.2, thr=1.0, vig=0.0, fade=1.0)).resize((960, 540)))
im = Image.new('RGB', (1920, 540)); im.paste(ims[0], (0, 0)); im.paste(ims[1], (960, 0)); im.save(sys.argv[1], quality=90)
