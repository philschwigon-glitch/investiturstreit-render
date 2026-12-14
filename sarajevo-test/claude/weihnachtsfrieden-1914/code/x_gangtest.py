"""Bewegungstest Gang (12 s, kein Filmteil): oben der ALTE Gang (Scherenschritt), darunter der NEUE (abrollender Fuss, Kniebeuge, Armschwung, Becken/Schultern) –
je ein Landser ohne Gepaeck, dazu unten Wenzl, ein Zivilist und eine Marschgruppe mit Gewehr im neuen Gang. Feste Kamera von der Seite. Aufruf wie jede Szene."""
import math
import numpy as np
import drei, gemein, innen as I, volk as V
from drei import Cam, Geo, Overlay, AMBER, TEXT
NP = 32
class Szene:
    name = "x_gangtest"; A0 = 0.0; DUR = 12.0; out = "x_gangtest.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); g = Geo(); g.box((-60, -60, -0.1), (60, 60, 0), (0.44, 0.43, 0.38))
        for x in range(-30, 31, 2): g.box((x - 0.02, -8, 0.0), (x + 0.02, 8, 0.004), (0.36, 0.35, 0.31))          # Bodenmarken alle 2 m: daran sieht man, ob ein Fuss rutscht
        self.m = R.mesh(g); self.F = {}
        def phasen(nm, f):
            self.F[nm] = [R.mesh(f(k / NP)) for k in range(NP)]
        I.GANG2 = False; phasen("alt", lambda p: V.landser(None, rucksack=False, nah=True, art=3, walk=p)); I.GANG2 = True
        phasen("neu", lambda p: V.landser(None, rucksack=False, nah=True, art=3, walk=p))
        phasen("wenzl", lambda p: V.wenzl_soldat(walk=p)); phasen("gew", lambda p: V.landser("schulter", rucksack=True, nah=True, art=7, walk=p, lean=0.04))
        phasen("ziv", lambda p: V.zivil(4, walk=p))
        gemein.licht(R, sonne=(200.0, 40.0)); e = R.env; e["skyCol"] = tuple(c * 1.35 for c in e["skyCol"]); e["gndCol"] = tuple(c * 2.2 for c in e["gndCol"]); R.lights = []
    def frame(self, t):
        R = self.R; v = 1.30; zy = I.zyklus(h=1.74); cx = -6.0 + v * t; cam = Cam((cx, 0.0, 0.95), 9.5, 0.0, 7.0, 30.0)                      # die Kamera faehrt mit (Bodenmarken ziehen vorbei)
        gemein.licht(R, sonne=(200.0, 40.0) if t < 6.0 else (20.0, 40.0))
        if t >= 6.0: cam = Cam((cx, 0.0, 0.95), 9.5, 180.0, 7.0, 30.0)                                                              # von links: Gewehr liegt auf der linken Schulter
        R.sonne([self.m], center=(cx, 0, 0), radius=14, soft=0.5); R.begin(cam, fog=0.0); R.draw(self.m); o = Overlay(cam)
        def geh(nm, dx, y, zy_=zy, name=None):
            w = v * t; R.draw(self.F[nm][int(w / zy_ * NP) % NP], I.place(cx + dx, y, 0.0, 0.0))
            if name: p = cam.px((cx + dx, y, 2.05)); o.text((p[0], p[1] - 30), name, "Inter-Bold.otf", 24, TEXT if name == "OLD" else AMBER, 1.0, "m", 3.0)
        if t < 6.0:                                                                                                                       # erste Haelfte: Einzelne, alt neben neu
            geh("alt", -3.6, 0.0, name="OLD"); geh("neu", -1.2, 0.0, name="NEW"); geh("wenzl", 1.2, 0.0, I.zyklus(h=1.64), "NEW · WENZL"); geh("ziv", 3.6, 0.0, name="NEW · CIVILIAN")
        else:                                                                                                                             # zweite Haelfte: Marsch mit Gewehr, drei Rotten
            for i in range(8): geh("gew", -1.7 + 1.15 * (i // 2), 0.5 - 0.95 * (i % 2), name="NEW · MARCHING WITH RIFLE" if i == 4 else None)
        return R.end(o.im, bloom=0.2, thr=1.0, vig=0.2, fade=1.0)
if __name__ == "__main__":
    drei.run(Szene())
