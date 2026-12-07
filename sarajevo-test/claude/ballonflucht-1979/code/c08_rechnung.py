"""Die Rechnung und der erste Stoffkauf (9:51-10:40 der Aufnahme).
Buehne: Ballon als Plan (auf 20 m verkleinertes Modell fuer 2.000 m3), drei Tennisplaetze als Flaechenvergleich,
Stoffbahn von 850 m. Karte: Poessneck -> Gera (Gelaende und Stadt aus c06)."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
from c06_poessneck import Poessneck, PN

A0, A1 = 590.8, 640.4
CUT1, CUT2 = 612.8, 636.2
GERA = LL(12.083, 50.878)
AM = (1.0, 0.62, 0.18)
SC = 0.8                                        # 25 m -> 20 m: Huelle mit rund 2.000 m3
CX = 26.0                                       # Tennisplaetze neben dem Ballon
SX = -22.0                                      # Stoffbahn

def courts():
    L = []; w, l = 10.97, 23.77
    for i in range(3):
        x0 = CX + i * (w + 3.0); y0 = -l / 2
        L.append(np.array([[x0, y0, 0.05], [x0 + w, y0, 0.05], [x0 + w, y0 + l, 0.05], [x0, y0 + l, 0.05], [x0, y0, 0.05]], np.float32))
        L.append(np.array([[x0, 0, 0.05], [x0 + w, 0, 0.05]], np.float32))
        for sx in (1.37, w - 1.37): L.append(np.array([[x0 + sx, y0, 0.05], [x0 + sx, y0 + l, 0.05]], np.float32))
        for sy in (-6.4, 6.4): L.append(np.array([[x0 + 1.37, sy, 0.05], [x0 + w - 1.37, sy, 0.05]], np.float32))
        L.append(np.array([[x0 + w / 2, -6.4, 0.05], [x0 + w / 2, 6.4, 0.05]], np.float32))
    g = Geo()
    for i in range(3):
        x0 = CX + i * (w + 3.0); g.quads([[(x0, -l / 2, 0.03), (x0 + w, -l / 2, 0.03), (x0 + w, l / 2, 0.03), (x0, l / 2, 0.03)]], (1.0, 0.70, 0.30), 1.0)
    return L, g

class Rechnung:
    name, out, DUR = "c08-rechnung", "probe-rechnung.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        self.rings = R.lines([np.array([[r * math.cos(a), r * math.sin(a), 0.02] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in (5.0, 10.0, 20.0, 40.0)])
        envs, _ = mo.envelope(); self.env = [R.mesh(e) for e in envs]
        self.platform = R.mesh(mo.platform()); self.people = R.mesh(mo.people())
        L, gq = courts(); self.court_l, self.court_f = R.lines(L), R.mesh(gq)
        g = Geo(); g.quads([[(SX, 0, 0.04), (SX + 1.0, 0, 0.04), (SX + 1.0, 1.0, 0.04), (SX, 1.0, 0.04)]], (0.80, 0.76, 0.66), 0.25); self.strip = R.mesh(g)
        g = Geo(); g.revolve([(0.0, -0.6), (0.45, -0.6), (0.45, 0.6), (0.0, 0.6)], 16, (0.72, 0.68, 0.58), smooth=False)
        d = g.data(); P = d[:, :3].copy(); d[:, 0], d[:, 2] = P[:, 2] + SX + 0.5, P[:, 0] + 0.5; N = d[:, 3:6].copy(); d[:, 3], d[:, 5] = N[:, 2], N[:, 0]
        self.roll = R.mesh(d); self.sline = R.lines(np.array([[SX + 0.5, 0, 0.3], [SX + 0.5, 850.0, 0.3]], np.float32))
        px, py = PN[0], PN[1]; n = 120; xs = np.linspace(px, GERA[0], n); ys = np.linspace(py, GERA[1], n)
        self.route = R.lines(np.stack([xs, ys, p.w.height(xs, ys) + 80.0], 1)); self.hg = float(p.w.height(GERA[0], GERA[1])[0])
        self.route_km = float(np.hypot(GERA[0] - px, GERA[1] - py) / 1000.0); print("Poessneck -> Gera Luftlinie: %.1f km" % self.route_km, flush=True)

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; mx, my = (px + GERA[0]) / 2, (py + GERA[1]) / 2
        K = [(A0, (0, 0, 9, 78, -24, 7)), (596.0, (0, 0, 1.4, 10.5, -44, 9)), (598.4, (0, 0, 1.4, 9.5, -30, 8)), (602.0, (0, 0, 12.5, 66, -12, 4)),
             (606.8, (0, 0, 12.5, 62, 6, 5)), (610.4, (22, 0, 5, 108, 22, 30)), (CUT1, (24, 0, 5, 104, 28, 32)),
             (CUT1, (px, py, hp, 3600, 40, 30)), (622.8, (px, py, hp, 3000, 62, 26)), (627.2, (mx, my, hp, 78000, 24, 44)), (CUT2, (mx + 4000, my, hp, 70000, 34, 40)),
             (CUT2, (-6, 20, 4, 95, -40, 12)), (637.2, (-8, 30, 4, 110, -38, 13)), (A1, (SX, 400, 1, 1050, -26, 27))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, p = self.R, self.p; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=50):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=170):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        cut = lambda c: pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4)
        fade = min(ramp(t, 0, 0.5), 1 - cut(CUT1), 1 - cut(CUT2), 1 - ramp(ta, A1 - 0.4, A1))
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        if CUT1 <= ta < CUT2:                                                   # ---------------- Karte
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            know = pulse(ta, 620.6, 624.0, 0.6, 1.0)
            R.draw(p.houses, glow=tuple((0.14 + 0.5 * know) * c for c in (1.0, 0.78, 0.46)))
            R.line(p.roads_big, (0.62, 0.58, 0.48), 7.0, 0.6, 0.6, meters=True)
            if d < 12000: R.line(p.roads_small, (0.46, 0.44, 0.38), 3.0, 0.4, 0.5, meters=True)
            R.line(self.route, AMBER, 3.6, ramp(ta, 624.6, 625.2), 2.0, to=ramp(ta, 624.8, 628.6), dash=800.0, depth=False)
            head("800 m² OF FABRIC TO BUY", pulse(ta, CUT1 + 0.4, 623.4), "ANY SHOP ASSISTANT WILL WONDER WHAT FOR" if ta > 614.4 else None)
            item(0, "IN PÖSSNECK IT CAN'T BE DONE", pulse(ta, 617.8, 623.4), TEXT, 200); item(1, "EVERYBODY KNOWS EVERYBODY", pulse(ta, 621.1, 623.4), AMBER, 200)
            o.tag((PN[0], PN[1], (p.hp + 40) * zs), "PÖSSNECK", pulse(ta, 623.8, CUT2 - 0.4), -120, 80, 30)
            o.tag((GERA[0], GERA[1], (self.hg + 40) * zs), "GERA", pulse(ta, 626.6, CUT2 - 0.4), 120, -90, 34, AMBER, sub="the nearest bigger city · 50 km away")
            head("THE DEPARTMENT STORE", pulse(ta, 629.4, CUT2 - 0.4), None)
            item(0, "“WE'RE FROM A CAMPING CLUB”", pulse(ta, 631.0, CUT2 - 0.4)); item(1, "“WE NEED LINING FOR TENTS”", pulse(ta, 632.8, CUT2 - 0.4))
            item(2, "THE ASSISTANT BELIEVES THEM", pulse(ta, 634.9, CUT2 - 0.4), AMBER)
            o.note("Terrain: Mapzen terrain tiles · Pößneck: © OpenStreetMap contributors (today) · line shows direction, not the road taken (straight line about %d km)" % round(self.route_km), pulse(ta, CUT1 + 0.5, CUT2 - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehne
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        R.lights = [((6, -8, 6), 26.0, (1.2, 0.95, 0.68)), ((-6, -8, 16), 60.0, (0.9, 0.80, 0.66)), ((CX + 17, -6, 12), 60.0, (0.5, 0.45, 0.38))]
        R.hide = 0.0
        R.begin(cam, fog=0.0016 if ta < CUT2 else 0.00045, sky=0.5)
        R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
        if ta < CUT1:
            R.draw(self.platform, glow=G(596.0, 598.4, 0.5)); R.draw(self.people, glow=G(593.8, 596.2, 0.5))
            vol = pulse(ta, 602.2, 606.6, 0.5, 0.8); fab = pulse(ta, 606.8, 612.6, 0.5, 0.5); show = ramp(ta, 599.6, 601.6)
            M = np.diag([SC, SC, SC, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - SC)
            if show > 0:
                for e in self.env:
                    R.draw(e, M, alpha=min(0.9999, show) if show < 1 else 1.0, tint=(0.60, 0.62, 0.66, 0.88), emis=0.0,
                           glow=tuple(v + w for v, w in zip((0.10 * vol, 0.16 * vol, 0.30 * vol), tuple(0.28 * fab * c for c in AM))))
            ct = ramp(ta, 610.3, 611.3)
            R.line(self.court_l, (0.92, 0.94, 0.98), 2.0, ct, 1.4)
            if ct > 0: R.draw(self.court_f, alpha=0.30 * ramp(ta, 610.8, 612.0), lit=0, emis=0.2)
        else:
            L = 850.0 * ramp(ta, 636.5, 639.6)
            M = np.diag([1.0, max(L, 0.01), 1.0, 1.0]); R.draw(self.strip, M, emis=1.0)
            R.line(self.sline, (0.95, 0.88, 0.70), 2.2, 0.9, 1.3, to=L / 850.0)
            Mb = np.diag([SC, SC, SC, 1.0]); Mb[2, 3] = mo.MOUTH_Z * (1 - SC)
            R.draw(self.platform); R.draw(self.people)
            for e in self.env: R.draw(e, Mb, tint=(0.60, 0.62, 0.66, 0.88), emis=0.0)
            R.line(self.court_l, (0.92, 0.94, 0.98), 2.0, 0.8, 1.2)
            Mr = np.eye(4); Mr[1, 3] = L; R.draw(self.roll, Mr)
            for k in range(1, 9):
                q = cam.px((SX + 1.0, k * 100.0, 0.0))
                if q and L >= k * 100: o.text((q[0] + 14, q[1] - 12), f"{k}00 m", "Inter-SemiBold.otf", 18, TEXT_DIM, 1.0, "l", 0.5)
            q = cam.px((SX + 0.5, L, 1.2))
            if q: o.text((q[0], q[1] - 46), f"{int(round(L))} M", "InterDisplay-Bold.otf", 40, AMBER, ramp(ta, 636.6, 637.2), "m", 1.0)
            head("THEY WALK OUT WITH", pulse(ta, CUT2 + 0.4, A1), "850 METRES OF FABRIC", TEXT, 50)
            o.note("Fabric strip shown 1 m wide (width assumed)", pulse(ta, CUT2 + 0.6, A1 - 0.3))
        if ta < CUT1:
            head("TECHNICAL BOOKS, QUIETLY", pulse(ta, A0 + 0.4, 593.4), "THEY DO THE MATH")
            head("WHAT HAS TO FLY", pulse(ta, 593.5, 602.0), None)
            for i, (tt, s) in enumerate(((593.9, "8 PEOPLE"), (596.0, "THE PLATFORM"), (597.2, "THE GAS BOTTLES"))): item(i, s, pulse(ta, tt, 602.0))
            o.text((X + 2, 170 + 42 * 3 + 10), "= 750 KG", "InterDisplay-Bold.otf", 44, AMBER, pulse(ta, 598.7, 602.0), "l", 1.0)
            head("2,000 m³ OF HOT AIR", pulse(ta, 602.3, 606.6), "TO LIFT 750 KG")
            head("800 m² OF FABRIC", pulse(ta, 606.9, CUT1 - 0.4), "FOR THE SHELL" if ta < 610.5 else "ABOUT THREE TENNIS COURTS")
            o.note("Plan model: the later balloon's shape scaled to about 20 m (2,000 m³) · figures are symbols", pulse(ta, 599.8, CUT1 - 0.5))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Rechnung())
