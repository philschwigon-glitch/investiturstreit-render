"""Kontrollbilder des Tempels (Baustein 4): still OUT k mit k = 0 Testfahrt-Blick, 1 von oben (schraeg, von Suedosten), 2 senkrecht,
3 Front vom Frauenhof-Osttor, 4 Suedhof in Kopfhoehe, 5 Priesterhof von Nordosten, 6 Gesamtansicht Tempelberg von Suedosten."""
import numpy as np
from drei import Renderer, run
import hof2, menge, tempel2 as T
import t_fahrt as TF
from fahrt import cam_fest


class S:
    name, out, DUR = "t-tempel", "t-tempel.mp4", 7.0

    def __init__(self):
        self.R = R = Renderer(); self.h = hof2.Hof2(R, menge=40, laeufer=0); R.look.update(belichtung=0.55, fogZ=-30.0)
        self.m = menge.Menge(R, fahrten=[(TF.FAHRT, 0.0, 10.0)]); self.m.plane(TF.FAHRT, 0.0, 10.0)
        hx, hy, _ = T.rahmen((T.HAUS_W + T.HAUS_O) / 2, 0); fx, fy, _ = T.rahmen(T.HAUS_O, 0); ox, oy, _ = T.rahmen(T.FR_O + 40, 0); ax, ay, _ = T.rahmen(T.ALTAR_X, 0)
        nx, ny, _ = T.rahmen(T.ALTAR_X + 45, 55)
        self.cams = [TF.FAHRT.cam(9.67), cam_fest((fx + 230, fy - 170, 150), (fx - 10, fy, 18), 30, 2.0, 9000), cam_fest((ax + 25, ay - 1, 330), (ax + 25, ay, 0), 30, 5.0, 9000),
                     cam_fest((ox + 30, oy, 34), (fx, fy, 28), 40, 1.0, 6000), self._sued(),
                     cam_fest((nx, ny, 40), (ax - 15, ay, 16), 42, 1.0, 6000), cam_fest((520, -560, 260), (0, -20, 10), 30, 5.0, 12000),
                     cam_fest((-30, -150, 1.62), (10, -232, 13), 55, 0.3, 6000), cam_fest((-100, -227.5, 1.62), (60, -226.5, 9), 58, 0.3, 6000),
                     cam_fest((ox + 190, oy - 40, 75), (fx - 10, fy, 26), 32, 2.0, 9000), self._oelberg(hx, hy), self._west(), self._halle()]

    def _west(self):
        import berg as B
        a, b, u, n, lg = T._kante("W"); sm = lg - 19.6; e = a + u * (sm - 46) + n * -11.0; z = a + u * (sm - 14) + n * -4.0; h = float(B.strasse_z(np.array([e[1]]))[0]) + 0.3
        return cam_fest((e[0], e[1], h + 1.7), (z[0], z[1], h - 1.0), 58, 0.3, 6000)

    def _oelberg(self, hx, hy):
        """Totale vom Hang des Oelbergs: Ostmauer ueber dem Kidrontal, darueber das Haus mit der Goldfront zur Kamera."""
        import berg as B
        x, y = 470.0, hy - 150.0; z = float(B.hoehe(np.array([x]), np.array([y]))[0]) + 13.0
        return cam_fest((x, y, z), (hx + 40, hy + 10, 4), 33, 5.0, 12000)

    def _sued(self):
        """Vor der Schranke im Suedhof: Soreg mit Durchlass und Warntafeln, zwoelf Stufen, Chel, Suedtore, dahinter das Haus."""
        x0, x1, y0, y1 = T._soreg_rand(); m = x0 + (x1 - x0) / 4 * 2.5; e = T.rahmen(m + 34, y0 - 26, 0); z = T.rahmen(m - 22, -T.BRA, 0)
        return cam_fest((e[0], e[1], 3.4), (z[0], z[1], 15.0), 60, 0.3, 6000)

    def _halle(self):
        import markt
        a, b, u, n, lg = T._kante("S"); s0, d0, _ = markt._ort(12); e = a + u * (s0 - 3.6) + n * (d0 - 2.9); z = a + u * (s0 + 26) + n * (d0 - 2.6)
        return cam_fest((e[0], e[1], 1.66), (z[0], z[1], 1.05), 64, 0.3, 6000)

    def frame(self, t):
        R, h = self.R, self.h; cam = self.cams[int(t) % len(self.cams)]; tt = 9.67; R.lights = []; R.time = tt; h.setze_blick(0.0); h._lf = []; h._tr = h._treppe(tt)
        volk = self.m.setze(tt, cam); h._st = [volk]; fest = [h.berg, h.saeulen, h.fest, h.antonia] + h.posten
        R.sonne(fest + h.innen_volk + volk + h.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=0.9)
        f = cam.target - cam.eye; f[2] = 0; f /= max(np.linalg.norm(f), 1e-6); nah = cam.eye[2] < 60
        if nah: R.sonne(fest + volk, (cam.eye[0] + f[0] * 26.0, cam.eye[1] + f[1] * 26.0, 0.0), 40.0, size=4096, soft=0.16, stufe=1, tiefe=900.0)
        else: R.sonne(None, stufe=1)
        R.begin(cam, fog=0.0011 if nah else 0.00028); h.draw(cam, tt, kaiphas=False)
        return R.end(None, bloom=0.22, thr=1.5, vig=0.30)


if __name__ == "__main__":
    run(S())
