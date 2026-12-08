"""Technikbeweis (Regie T1-T3): zehn Sekunden in Kopfhoehe durch die Menge im Suedhof, ein Zug, kein Schnitt.
Zu pruefen: Fuesse am Boden, niemand schrumpft oder verschwindet, die Kamera geht durch eine Gasse, kein Flimmern,
gut ein Drittel geht auf festen Wegen, alle anderen bewegen sich sichtbar."""
import os, time as _t
import numpy as np
from drei import Renderer, run
import hof2, menge
from fahrt import Fahrt

HOEHE = 1.62
FAHRT = Fahrt([(0.0, (-64.0, -163.6, HOEHE), (40.0, -160.0, 2.2), 46.0),
               (3.5, (-59.3, -163.5, HOEHE), (40.0, -150.0, 2.6), 46.0),
               (7.0, (-54.2, -163.25, HOEHE), (30.0, -110.0, 5.0), 45.0),
               (10.0, (-50.5, -162.8, HOEHE), (10.0, -60.0, 9.0), 44.0)], near=0.30, far=6000.0)


class S:
    name, out, DUR = "t-fahrt", "t-fahrt.mp4", 10.0

    def __init__(self):
        self.R = R = Renderer(); st = _t.time(); self.h = h = hof2.Hof2(R, menge=40, laeufer=0); R.look.update(belichtung=0.55, fogZ=-30.0)
        self.m = menge.Menge(R, fahrten=[(FAHRT, 0.0, self.DUR)]); print("Menge:", self.m.n, "gehen:", self.m.ng, "Feinheit:", self.m.plane(FAHRT, 0.0, self.DUR), "Aufbau %.0f s" % (_t.time() - st))
        print("Fahrt: groesster Schwenk %.1f Grad/s, groesste Fahrt %.2f m/s" % FAHRT.pruefe())

    def frame(self, t):
        R, h = self.R, self.h; cam = FAHRT.cam(t); R.lights = []; R.time = t; h.setze_blick(0.0); h._lf = []; h._tr = h._treppe(t)
        volk = self.m.setze(t, cam); h._st = [volk]; fest = [h.berg, h.saeulen, h.fest, h.antonia] + h.posten
        R.sonne(fest + h.innen_volk + volk + h.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=0.9)                # weite Karte je Bild: die Menge geht
        f = cam.target - cam.eye; f[2] = 0; f /= np.linalg.norm(f); mitte = (cam.eye[0] + f[0] * 26.0, cam.eye[1] + f[1] * 26.0, 0.0)
        R.sonne(fest + volk, mitte, 40.0, size=4096, soft=0.16, stufe=1, tiefe=900.0)                                    # nahe Karte, auf dem Texelraster eingerastet
        R.begin(cam, fog=0.0011); h.draw(cam, t, kaiphas=False)
        return R.end(None, bloom=0.22, thr=1.5, vig=0.30)


if __name__ == "__main__":
    run(S())
