"""Pruefszene fuer antike.py: Hoherpriester, Soldat, Pilger (stehend und gehend), Massenfigur."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import antike as A

class T:
    name, out, DUR = "t-figuren", "t-figuren.mp4", 8.0
    def __init__(s):
        s.R = R = Renderer(); g = Geo(); g.box((-8, -8, -0.2), (8, 8, 0), (0.62, 0.58, 0.50)); s.boden = R.mesh(g)
        g = Geo(); I.put(g, A.hoherpriester(nod=-0.3), 0, 0, 0, -1.2); I.put(g, A.soldat(), 1.2, 0, 0, -1.2)
        for i in range(5): I.put(g, A.pilger(i), -1.2 - i * 0.9, 0.3 * (i % 2), 0, -1.2)
        for i in range(4): I.put(g, A.pilger(10 + i, walk=i / 4), -1.0 + i * 1.0, -1.6, 0, 0.0)
        I.put(g, A.masse(), 2.4, 0, 0, -1.2); I.put(g, A.masse(True), 3.1, 0, 0, -1.2)
        s.fig = R.mesh(g)
    def frame(s, t):
        R = s.R; cam = Cam((0, -0.4, 1.0), 7.5, 20 + 6 * t, 12, 38)
        R.env.update(sunDir=(-0.5, -0.4, 0.75), sunCol=(1.0, 0.86, 0.62), skyCol=(0.30, 0.36, 0.48), gndCol=(0.16, 0.14, 0.11), fogCol=(0.10, 0.14, 0.22), zenith=(0.05, 0.09, 0.2), stars=0.0)
        R.lights = []
        R.begin(cam); R.draw(s.boden); R.draw(s.fig)
        return R.end(None, bloom=0.6)
if __name__ == "__main__": run(T())
