"""Pruefszene fuer den Baukasten (innen.py, orte.py) – kein Teil des Films."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I, orte

class T:
    name, out, DUR = "t-kit", "t-kit.mp4", 10.0
    def __init__(s):
        s.R = R = Renderer(); g, s.an = orte.wohnzimmer(); F, s.kopf = orte.familie_am_tisch(s.an)
        for f in F.values(): I.add(g, f)
        x, y, a = s.an["sofa"][1]; I.put(g, I.cast("frank", sit=True, seat=0.47, arms=((0.6, 1.2), (0.6, 1.2)), nod=0.3), x, y, 0, a)
        s.room = R.mesh(g); g, s.an2 = orte.dachkammer(); x, y, a = s.an2["stuhl"]
        I.put(g, I.cast("guenter", sit=True, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.25, nod=0.35), x, y, 0, a); s.attic = R.mesh(g)
        g = Geo(); g.quads([[(-60, -60, 0), (60, -60, 0), (60, 60, 0), (-60, 60, 0)]], (0.14, 0.17, 0.16)); I.add(g, orte.gespann()); I.put(g, I.house(garage=True), 3, 12); I.put(g, I.motorbike(), 6, -3, 0, 0.5)
        I.put(g, I.cast("peter", arms=((0.3, 0.5), (1.3, 0.3)), step=0.7), 3.5, -2.2, 0, 2.6); s.out_ = R.mesh(g); s.beam = R.mesh(I.beams())
    def frame(s, t):
        R = s.R; R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), stars=1.0)
        if t < 3:
            cam = Cam(s.an["mitte"], 9.5 - t, -30 - 15 * t, 20); R.lights = [(s.an["lampe"], 9.0, orte.WARM)]; R.begin(cam, fog=0.0); R.draw(s.room); return R.end(None)
        if t < 5:
            cam = Cam(s.an2["mitte"], 7.5, -30 - 10 * (t - 3), 18); R.lights = [(s.an2["lampe"], 8.0, orte.WARM)]; R.begin(cam, fog=0.0); R.draw(s.attic); return R.end(None)
        cam = Cam((0, 3, 1.0), 22.0, -40 + 30 * (t - 5), 12); R.lights = [((0, -4, 4), 30.0, (1.0, 0.8, 0.55))]; R.begin(cam, fog=0.002); R.draw(s.out_); R.draw(s.beam, alpha=0.12, lit=0); return R.end(None)
if __name__ == "__main__": run(T())
