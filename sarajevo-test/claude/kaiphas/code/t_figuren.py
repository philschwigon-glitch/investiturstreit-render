"""Pruefszene fuer antike.py: Kaiphas (zivil), Priester, Levit, Hoherpriester im Ornat, Hilfssoldat, Pilger, Kinder, Mengenfiguren."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import antike as A

class T:
    name, out, DUR = "t-figuren", "t-figuren.mp4", 8.0
    def __init__(s):
        s.R = R = Renderer(); g = Geo(); g.box((-12, -8, -0.2), (12, 8, 0), (0.80, 0.76, 0.67)); s.boden = R.mesh(g)
        g = Geo(); a = -1.57
        for k, f in enumerate((A.kaiphas(), A.priester(), A.priester(levit=True), A.hoherpriester(), A.soldat())): I.put(g, f, -4.6 + k * 1.0, 1.2, 0, a)
        for i in range(8): I.put(g, A.pilger(i), 0.6 + i * 0.85, 1.2, 0, a)
        for i in range(2): I.put(g, A.pilger(30 + i, kind=True), 7.5 + i * 0.7, 1.2, 0, a)
        for i in range(6): I.put(g, A.pilger(10 + i, walk=i / 6), -4.0 + i * 1.3, -0.6, 0, 0.0)
        for k, art in enumerate(("mann", "mantel", "frau", "mann")): I.put(g, A.masse(art), 4.6 + k * 0.8, -0.6, 0, a, 1.0 if k < 3 else 0.7)
        s.fig = R.mesh(g)
        R.env.update(sunDir=(0.5, -0.6, 0.55), sunCol=(1.02, 0.88, 0.70), skyCol=(0.44, 0.52, 0.64), gndCol=(0.46, 0.41, 0.33), fogCol=(0.64, 0.70, 0.78), zenith=(0.22, 0.36, 0.60), stars=0.0)
        R.sonne([s.fig], (0, 0, 0), 12.0, size=4096)
    def frame(s, t):
        R = s.R; cams = [Cam((1.5, 0.3, 0.95), 11.5, 0, 8, 40), Cam((-2.6, 1.2, 1.0), 4.6, 0, 6, 40), Cam((3.6, 1.2, 1.0), 5.0, 0, 6, 40), Cam((-0.8, -0.6, 1.0), 6.0, 0, 6, 40)]
        cam = cams[int(t) % 4]; R.lights = []
        R.begin(cam); R.draw(s.boden); R.draw(s.fig)
        return R.end(None, bloom=0.4)
if __name__ == "__main__": run(T())
