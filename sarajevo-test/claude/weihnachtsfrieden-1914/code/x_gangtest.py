"""Bewegungstest (18 s, kein Filmteil): echte Bewegungsaufnahmen (code/mocap.py, CMU-Datenbank) auf unseren Figuren.
0–6 s: alter gerechneter Gang neben dem aufgenommenen (Landser, Wenzl, Zivilist) · 6–12 s: Marsch mit Gewehr ueber · 12–18 s: Joggen, Rennen, langsames Gehen, Sturz.
Bodenmarken alle 2 m: daran sieht man, ob ein Fuss rutscht. Aufruf wie jede Szene."""
import math
import numpy as np
import drei, gemein, innen as I, volk as V, mocap
from drei import Cam, Geo, Overlay, AMBER, TEXT
NP = 48
class Szene:
    name = "x_gangtest"; A0 = 0.0; DUR = 18.0; out = "x_gangtest.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); g = Geo(); g.box((-60, -60, -0.1), (60, 60, 0), (0.44, 0.43, 0.38))
        for x in range(-30, 61, 2): g.box((x - 0.02, -8, 0.0), (x + 0.02, 8, 0.004), (0.36, 0.35, 0.31))
        self.m = R.mesh(g); self.F = {}; self.alt = None
        def phasen(nm, f):
            self.F[nm] = [R.mesh(f(k / NP)) for k in range(NP)]
        I.MOCAP = False; I.GANG2 = False; self.zy_alt = I.zyklus(h=1.74); phasen("alt", lambda p: V.landser(None, rucksack=False, nah=True, art=3, walk=p)); I.GANG2 = True; I.MOCAP = True
        phasen("neu", lambda p: V.landser(None, rucksack=False, nah=True, art=3, walk=p))
        phasen("wenzl", lambda p: V.wenzl_soldat(walk=p)); phasen("gew", lambda p: V.landser("schulter", rucksack=True, nah=True, art=7, walk=p, lean=0.04))
        phasen("ziv", lambda p: V.zivil(4, walk=p)); phasen("jog", lambda p: V.landser(None, rucksack=False, nah=True, art=5, walk=p, tempo="jog")); phasen("renn", lambda p: V.landser(None, rucksack=False, nah=True, art=9, walk=p, tempo="fast"))
        phasen("lang", lambda p: V.zivil(2, pose=mocap.pose("langsam", p, 1.0)))
        gemein.licht(R, sonne=(200.0, 40.0)); e = R.env; e["skyCol"] = tuple(c * 1.35 for c in e["skyCol"]); e["gndCol"] = tuple(c * 2.2 for c in e["gndCol"]); R.lights = []
    def frame(self, t):
        R = self.R; v = 1.37; zy = I.zyklus(h=1.74); o = None
        if t < 12.0: cx = -6.0 + v * t; cam = Cam((cx, 0.0, 0.95), 9.5, 0.0 if t < 6.0 else 180.0, 7.0, 30.0)              # die Kamera faehrt mit; ab 6 s von links (Gewehr liegt auf der linken Schulter)
        else: cx = 0.0; cam = Cam((0.0, 0.5, 0.9), 13.5, 0.0, 9.0, 30.0)                                                    # 12–18 s: Kamera steht
        gemein.licht(R, sonne=(200.0, 40.0) if t < 6.0 or t >= 12.0 else (20.0, 40.0))
        R.sonne([self.m], center=(cx, 0, 0), radius=16, soft=0.5); R.begin(cam, fog=0.0); R.draw(self.m); o = Overlay(cam)
        def schild(x, y, name, hell=False):
            p = cam.px((x, y, 2.05)); o.text((p[0], p[1] - 30), name, "Inter-Bold.otf", 24, TEXT if hell else AMBER, 1.0, "m", 3.0)
        def geh(nm, x, y, w, zy_, name=None):
            R.draw(self.F[nm][int(w / zy_ * NP) % NP], I.place(x, y, 0.0, 0.0))
            if name: schild(x, y, name, name.startswith("OLD"))
        if t < 6.0:
            w = v * t; geh("alt", cx - 3.6, 0.0, w, self.zy_alt, "OLD"); geh("neu", cx - 1.2, 0.0, w, zy, "REAL MOTION"); geh("wenzl", cx + 1.2, 0.0, w, I.zyklus(h=1.64), "WENZL"); geh("ziv", cx + 3.6, 0.0, w, I.zyklus(h=1.72), "CIVILIAN")
        elif t < 12.0:
            w = v * t
            for i in range(8): geh("gew", cx - 1.7 + 1.15 * (i // 2), 0.5 - 0.95 * (i % 2), w + 0.37 * (i // 2), zy, "MARCHING WITH RIFLE" if i == 4 else None)
        else:
            u = t - 12.0; vj = mocap.weg("joggen", 1.74 / 1.75) / mocap.dauer("joggen"); vr = mocap.weg("rennen", 1.74 / 1.75) / mocap.dauer("rennen"); vl = mocap.weg("langsam", 1.0) / mocap.dauer("langsam")
            geh("jog", -7.0 + vj * u, 4.5, vj * u, I.zyklus(h=1.74, tempo="jog"), "JOG"); geh("renn", -10.0 + vr * u, 1.5, vr * u, I.zyklus(h=1.74, tempo="fast"), "RUN"); geh("lang", 0.5 + vl * u, -1.0, vl * u, mocap.weg("langsam", 1.0), "SLOW WALK")
            if self.alt is not None: R._svao.pop(id(self.alt[0]), None); R._vbo.pop(id(self.alt[0]), None); self.alt[0].release()
            self.alt = R.mesh(V.landser(None, rucksack=False, nah=True, art=11, pose=mocap.pose("sturz", min(u, mocap.dauer("sturz") - 0.04), 1.74 / 1.75))); R.draw(self.alt, I.place(-4.5, -2.5, 0.0, 0.0)); schild(-4.5, -2.5, "FALL")
        return R.end(o.im, bloom=0.2, thr=1.0, vig=0.2, fade=1.0)
if __name__ == "__main__":
    drei.run(Szene())
