"""Drei Spuren (17:45-19:11 der Aufnahme): die Wetzels sind wieder dabei; die Stasi verfolgt den Stoff (Leipzig, Scheck),
die Schilddruesentabletten (800.000 Rezepte) und drei Fundstuecke (Barometer, Taschenmesser, Zange) in der Zeitung.
Alle Gegenstaende sind Sinnbilder (keine Nachbildung der echten Stuecke oder der echten Zeitungsseite)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
from c06_poessneck import Poessneck, PN

A0, A1 = 1064.6, 1150.8
C_MAP, C_PILL, C_GRID, C_OBJ, C_BURN, C_END = 1076.5, 1094.0, 1101.0, 1110.9, 1136.3, 1143.5
CUTS = (C_MAP, C_PILL, C_GRID, C_OBJ, C_BURN, C_END)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
LEIPZIG = LL(12.375, 51.340)
XP, XG, XO, XB = 100.0, 300.0, 500.0, 700.0
NX, NY = 90, 56

def rot(sub, x, y, z, ang):
    g = Geo(); mo._put(g, sub, x, y, z, ang); return g

def add(g, sub):
    g.p += sub.p; g.n += sub.n; g.c += sub.c; g.e += sub.e

class Spuren:
    name, out, DUR = "c14-spuren", "probe-spuren.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(61); w = p.w
        px, py = PN[0], PN[1]; by = float(p.bp[1]); self.land = np.array([px + 500.0, by + 400.0, float(w.height(px + 500.0, by + 400.0)[0])])
        g = Geo(); g.quads([[(-60000, -60000, -0.01), (60000, -60000, -0.01), (60000, 60000, -0.01), (-60000, 60000, -0.01)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.004] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(XP, (0.15, 0.3, 0.6)) + ring(XO, (0.5, 1.0, 2.0)) + ring(XB, (3.0, 6.0, 9.0)))
        def line(a, b, n=200, lift=250.0):
            xs = np.linspace(a[0], b[0], n); ys = np.linspace(a[1], b[1], n); return np.stack([xs, ys, w.height(xs, ys) + lift], 1)
        self.L_lpz = R.lines(line(self.land, LEIPZIG)); self.L_border = R.lines(w.border())
        self.d_lpz = float(np.hypot(LEIPZIG[0] - self.land[0], LEIPZIG[1] - self.land[1]) / 1000); print("Landeplatz -> Leipzig Luftlinie: %.0f km" % self.d_lpz, flush=True)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((6, 7), np.float32))
        ends = [LEIPZIG[:2], (px - 60000, py + 25000), (px + 55000, py - 5000)]
        self.L_tr = [R.lines(line(e, (px, py), 160, 120.0)) for e in ends]
        # Tablettenpackung
        g = Geo(); g.box((XP - 0.06, -0.035, 0.0), (XP + 0.06, 0.035, 0.018), (0.86, 0.86, 0.82)); g.box((XP - 0.06, -0.035, 0.018), (XP - 0.02, 0.035, 0.0185), (0.20, 0.42, 0.66))
        for k in range(3): g.box((XP - 0.005, 0.015 - 0.014 * k, 0.018), (XP + 0.05 - 0.01 * k, 0.019 - 0.014 * k, 0.0185), (0.3, 0.3, 0.34))
        sub = Geo(); sub.box((-0.05, -0.028, 0.0), (0.05, 0.028, 0.003), (0.70, 0.72, 0.76))
        for i in range(5):
            for j in range(2): sub.revolve([(0.0, 0.007), (0.006, 0.006), (0.0075, 0.003)], 10, (0.95, 0.95, 0.92), center=(-0.036 + 0.018 * i, -0.012 + 0.024 * j, 0), smooth=True)
        add(g, rot(sub, XP + 0.10, -0.075, 0.0, 0.5)); self.pill = R.mesh(g)
        # Rezepte
        g = Geo(); g.box((-0.42, -0.28, 0.0), (0.42, 0.28, 0.02), (0.80, 0.82, 0.86)); g.box((-0.34, 0.12, 0.02), (0.10, 0.17, 0.022), (0.35, 0.38, 0.45)); g.box((-0.34, -0.02, 0.02), (0.30, 0.01, 0.022), (0.45, 0.48, 0.55))
        ix, iy = np.meshgrid(np.arange(NX), np.arange(NY)); self.cx = (XG - NX / 2 + ix.ravel() + 0.5).astype(np.float32); self.cy = ((iy.ravel() - NY / 2 + 0.5) * 0.7).astype(np.float32)
        self.cards = R.mesh(g, np.zeros((NX * NY, 7), np.float32)); self.jit = rng.uniform(0.85, 1.05, NX * NY).astype(np.float32)
        self.one = int(np.argmin(np.abs(self.cx - (XG + 0.36 * NX)) + np.abs(self.cy - 6.0)))
        # Fundstuecke und Zeitungsseite
        brass = (0.72, 0.58, 0.28); steel = (0.72, 0.74, 0.78); self.ox = [XO - 0.19, XO, XO + 0.19]; oy = -0.035
        g = Geo(); g.revolve([(0.0, 0.0), (0.062, 0.0), (0.062, 0.026), (0.052, 0.030), (0.0, 0.030)], 28, brass, center=(self.ox[0], oy, 0.005), smooth=False)
        g.revolve([(0.0, 0.0312), (0.050, 0.0312)], 28, (0.93, 0.92, 0.86), center=(self.ox[0], oy, 0.005), smooth=False)
        for a in np.linspace(0.5, 2.64, 9): g.box((self.ox[0] + 0.040 * math.cos(a) - 0.002, oy + 0.040 * math.sin(a) - 0.002, 0.0365), (self.ox[0] + 0.040 * math.cos(a) + 0.002, oy + 0.040 * math.sin(a) + 0.002, 0.037), (0.15, 0.15, 0.17))
        sub = Geo(); sub.box((0.0, -0.0015, 0.0), (0.042, 0.0015, 0.001), (0.12, 0.12, 0.14)); add(g, rot(sub, self.ox[0], oy, 0.0375, 1.9))
        g.revolve([(0.008, 0.0), (0.012, 0.0), (0.012, 0.004), (0.008, 0.004), (0.008, 0.0)], 12, brass, center=(self.ox[0], oy + 0.07, 0.005), smooth=False); self.baro = R.mesh(g)
        sub = Geo(); sub.box((-0.045, -0.011, 0.0), (0.045, 0.011, 0.012), (0.50, 0.16, 0.12)); sub.box((0.040, -0.009, 0.004), (0.050, 0.009, 0.008), steel)
        sub.tris(np.array([[(0.045, -0.008, 0.007), (0.115, -0.002, 0.007), (0.045, 0.008, 0.007)]]), steel)
        self.knife = R.mesh(rot(sub, self.ox[1] - 0.03, oy, 0.005, 0.35))
        sub = Geo()
        for sgn in (-1, 1):
            arm = Geo(); arm.box((-0.085, -0.006, 0.0), (0.0, 0.006, 0.008), (0.62, 0.14, 0.12)); arm.box((0.0, -0.006, 0.0), (0.035, 0.006, 0.008), steel); arm.box((0.035, -0.006, 0.0), (0.075, 0.003, 0.008), steel)
            d = arm.data(); d[:, 1] *= sgn; a2 = Geo(); a2.p.append(d[:, :3]); a2.n.append(d[:, 3:6] * np.array([1, sgn, 1], np.float32)); a2.c.append(d[:, 6:9]); a2.e.append(d[:, 9])
            add(sub, rot(a2, 0.0, 0.0, 0.004 * (sgn > 0), sgn * 0.16))
        sub.revolve([(0.0, 0.0), (0.007, 0.0), (0.007, 0.014), (0.0, 0.014)], 10, (0.3, 0.3, 0.33), center=(0.012, 0, 0), smooth=False)
        self.pliers = R.mesh(rot(sub, self.ox[2], oy, 0.005, 0.9))
        g = Geo(); paper = (0.78, 0.78, 0.72); ink = (0.16, 0.16, 0.18)
        g.box((XO - 0.33, -0.23, 0.0), (XO + 0.33, 0.23, 0.004), paper); g.box((XO - 0.29, 0.155, 0.004), (XO + 0.12, 0.195, 0.0045), ink); g.box((XO - 0.29, 0.125, 0.004), (XO + 0.29, 0.129, 0.0045), ink)
        for x in self.ox: g.box((x - 0.085, oy - 0.085, 0.004), (x + 0.085, oy + 0.105, 0.0045), (0.62, 0.62, 0.58))
        for k in range(6):
            for x in self.ox: g.box((x - 0.085, -0.150 - 0.011 * k, 0.004), (x + 0.085 - 0.03 * (k == 5), -0.146 - 0.011 * k, 0.0045), (0.42, 0.42, 0.44))
        self.page = R.mesh(g)
        # Ofen und Auto
        g = Geo(); ox = XB - 4.0
        g.box((ox - 0.5, -0.4, 0.0), (ox + 0.5, 0.4, 1.3), (0.16, 0.16, 0.18)); g.box((ox - 0.56, -0.46, 1.3), (ox + 0.56, 0.46, 1.38), (0.12, 0.12, 0.13))
        g.box((ox - 0.3, -0.42, 0.45), (ox + 0.3, -0.40, 0.95), (1.0, 0.50, 0.14), 3.0); g.revolve([(0.11, 1.38), (0.11, 4.2)], 10, (0.14, 0.14, 0.15), center=(ox + 0.25, 0.15, 0)); self.oven = R.mesh(g)
        g = Geo(); cx = XB + 2.5; body = (0.50, 0.60, 0.66)
        g.box((cx - 2.05, -0.80, 0.32), (cx + 2.05, 0.80, 0.86), body); g.box((cx - 1.0, -0.72, 0.86), (cx + 0.9, 0.72, 1.36), (0.14, 0.18, 0.24)); g.box((cx - 1.04, -0.74, 1.36), (cx + 0.94, 0.74, 1.42), body)
        for sx in (-1.3, 1.3):
            for sy in (-0.82, 0.70): g.box((cx + sx - 0.30, sy, 0.0), (cx + sx + 0.30, sy + 0.12, 0.60), (0.06, 0.06, 0.07))
        for sy in (-0.6, 0.6): g.box((cx + 2.05, sy - 0.12, 0.60), (cx + 2.07, sy + 0.12, 0.74), (1.0, 0.95, 0.75), 1.5)
        self.car = R.mesh(g)

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; L = self.land; mx, my = (L[0] + LEIPZIG[0]) / 2, (L[1] + LEIPZIG[1]) / 2
        K = [(A0, (0, 0.2, 1.05, 12.5, 16, 9)), (1068.0, (0, 0.2, 1.05, 10.5, 4, 7)), (C_MAP, (0, 0.2, 1.1, 11.5, -12, 9)),
             (C_MAP, (L[0], L[1] + 2000, hp, 14000, 0, 40)), (1081.0, (L[0], L[1] + 6000, hp, 30000, 0, 46)), (1088.0, (mx, my - 10000, hp, 300000, 0, 56)), (C_PILL, (mx, my - 14000, hp, 310000, 5, 54)),
             (C_PILL, (XP + 0.03, -0.02, 0.01, 0.62, -30, 30)), (C_GRID, (XP + 0.04, -0.03, 0.01, 0.42, 10, 38)),
             (C_GRID, (XG - 20, 0, 0, 34, -24, 30)), (1108.0, (XG + 4, 0, 0, 70, 6, 44)), (C_OBJ, (XG + 24, 4, 0, 30, 14, 36)),
             (C_OBJ, (XO, -0.03, 0.02, 0.95, -22, 26)), (1118.8, (XO, -0.03, 0.02, 0.80, 14, 30)), (1124.0, (XO, 0.0, 0.0, 1.15, 4, 62)), (1130.6, (XO, 0.0, 0.0, 1.05, -4, 66)),
             (1133.6, (XO - 0.19, -0.03, 0.02, 0.50, -10, 50)), (C_BURN, (XO - 0.19, -0.03, 0.02, 0.40, 4, 44)),
             (C_BURN, (XB - 3.6, -0.4, 0.9, 7.5, -24, 10)), (1139.3, (XB - 3.2, -0.4, 0.9, 6.4, -6, 9)), (1139.4, (XB + 2.5, 0, 0.7, 10.5, 30, 12)), (C_END, (XB + 2.5, 0, 0.7, 9.0, 52, 10)),
             (C_END, (px, py, hp, 120000, 0, 52)), (A1, (px, py, hp, 9000, 14, 40))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, p = self.R, self.p; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def num(s, a):
            o.text((W - 96, 92), s, "InterDisplay-Bold.otf", 30, AMBER, a, "r", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        if C_MAP <= ta < C_PILL or ta >= C_END:                                       # ---- Karten
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4) + 3.0 * ramp(math.log10(d), 4.9, 5.3)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.draw(p.houses, glow=tuple(0.3 * c for c in (1.0, 0.78, 0.46)))
            if d < 60000: R.line(p.roads_big, (0.62, 0.58, 0.48), 7.0, 0.5, 0.6, meters=True)
            R.line(self.L_border, RED, 3.0, 1.0, 2.2, depth=False)
            pz = lambda P3, up=40.0: (P3[0], P3[1], (P3[2] + up) * zs)
            if ta < C_PILL:
                L = self.land
                R.draw(R.instances(self.mark, np.array([[L[0], L[1], L[2] * zs + 40, d / 120.0, 1.0, 0.4, 0.3]], np.float32)), emis=1.6, lit=0, zs=1.0)
                R.line(self.L_lpz, RED, 4.0, 1.0, 2.2, to=ramp(ta, 1081.2, 1088.4), depth=False)
                num("TRAIL 1 OF 3", P(C_MAP + 0.4, C_PILL - 0.4))
                head("FIRST: THE FABRIC", P(C_MAP + 0.4, C_PILL - 0.4), "NOT EVERY SHOP SELLS THAT MUCH TAFFETA" if ta > 1078.0 else None, TEXT, 48)
                item(0, "THE INVESTIGATORS TRACE IT ON THE MAP", P(1080.9, C_PILL - 0.4))
                item(1, "TO A DEPARTMENT STORE IN LEIPZIG", P(1088.7, C_PILL - 0.4))
                item(2, "THE ONE WHERE TWO MEN PAID BY CHEQUE", P(1091.1, C_PILL - 0.4), RED)
                o.tag(pz(L), "THE LANDING SITE", P(C_MAP + 0.5, C_PILL - 0.4), 130, 60, 26, RED)
                o.tag(pz((LEIPZIG[0], LEIPZIG[1], 120.0)), "LEIPZIG", P(1087.6, C_PILL - 0.4), 120, -60, 32, AMBER, sub="160 km north (as told)")
                o.note("Straight-line distance from the border south of Pößneck to Leipzig is about %d km; “160 km” is the figure given in the narration · landing site approximate" % round(self.d_lpz), P(C_MAP + 0.6, C_PILL - 0.5, 0.4, 0.4))
            else:
                for i, Lt in enumerate(self.L_tr):
                    R.line(Lt, RED, 3.2, 1.0, 2.0, to=ramp(ta, C_END + 0.8 + 0.5 * i, 1149.6), depth=False)
                head("AND HE KNOWS IT ISN'T ENOUGH", P(C_END + 0.3, A1), "SOONER OR LATER ONE OF THOSE THREE TRAILS ENDS AT HIS FRONT DOOR" if ta > 1146.3 else None, TEXT, 46)
                o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", P(1147.4, A1), 130, -60, 30)
                o.note("Symbolic lines · they end in the town centre, not at a real address", P(C_END + 0.5, A1 - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.52, 0.58, 0.76), skyCol=(0.17, 0.20, 0.28), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        R.hide = 0.0
        if ta < C_MAP:                                                                # ---- die acht sind wieder zusammen
            R.lights = [((-2.6, -3.0, 4.2), 11.0, (1.25, 0.98, 0.70)), ((2.6, -3.0, 4.2), 11.0, (1.25, 0.98, 0.70)), ((0, 4.0, 3.0), 12.0, (0.3, 0.3, 0.45))]
            R.begin(cam, fog=0.012, sky=0.5)
            R.draw(p.floor); R.line(p.rings, (0.45, 0.52, 0.66), 1.4, 0.5, 0.6)
            back = ramp(ta, A0 + 0.6, 1067.6); M = np.eye(4); M[0, 3] = 3.2 * (1 - back)
            for key in p.cast:
                wz = key in ("guenter", "petra", "sohn", "baby")
                R.draw(p.cast[key], M if wz else None, glow=G(A0 + 0.5, 1068.0, 0.45) if wz else (0, 0, 0))
            head("BY THE END OF JULY", P(A0 + 0.5, 1068.0), "THE WETZELS ARE BACK IN", TEXT, 48)
            head("THE STASI THROW EVERYTHING AT IT", P(1068.2, C_MAP - 0.4), "THEY'VE GOT MORE TO GO ON THAN THE FAMILIES WOULD LIKE" if ta > 1071.1 else None, RED, 46)
            low("THREE TRAILS", P(1074.1, C_MAP - 0.4, 0.3, 0.4), AMBER, 44)
            o.note("Model figures – symbols, not portraits", P(A0 + 0.6, C_MAP - 0.5, 0.4, 0.4))
        elif ta < C_GRID:                                                             # ---- Tabletten
            R.lights = [((XP - 0.3, -0.5, 0.6), 2.2, (1.5, 1.3, 1.0))]
            R.begin(cam, fog=0.02, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.2, 0.45, 0.6)
            R.draw(self.pill, glow=G(1096.4, 1100.8, 0.18))
            num("TRAIL 2 OF 3", P(C_PILL + 0.4, C_OBJ - 0.4))
            head("SECOND: AT THE LANDING SITE", P(C_PILL + 0.4, C_GRID - 0.4), "A PACK OF THYROID PILLS" if ta > 1096.4 else None, TEXT, 48)
            item(0, "YOU ONLY GET THOSE WITH A PRESCRIPTION", P(1098.6, C_GRID - 0.4), AMBER)
            o.note("Generic model of a pill pack", P(C_PILL + 0.6, C_GRID - 0.5, 0.4, 0.4))
        elif ta < C_OBJ:                                                              # ---- 800.000 Rezepte
            R.lights = []
            R.begin(cam, fog=0.003, sky=0.5)
            R.draw(self.floor)
            front = XG - NX / 2 + NX * 0.62 * ramp(ta, C_GRID + 0.6, C_OBJ)
            dx = self.cx - front; k = np.where(dx < -1.5, 0.34, np.where(dx < 1.0, 2.4, 0.85)) * self.jit
            col = np.stack([k * np.where(np.abs(dx + 0.25) < 1.25, 1.0, 0.92), k * np.where(np.abs(dx + 0.25) < 1.25, 0.8, 0.96), k * np.where(np.abs(dx + 0.25) < 1.25, 0.5, 1.05)], 1)
            one = P(1108.6, C_OBJ, 0.5, 0.3) * (0.75 + 0.25 * math.sin(ta * 6))
            if one > 0: col[self.one] = (1.0 + 3.0 * one, 0.7 + 1.2 * one, 0.3)
            D = np.concatenate([self.cx[:, None], self.cy[:, None], np.zeros((NX * NY, 1), np.float32), np.ones((NX * NY, 1), np.float32), col.astype(np.float32)], 1).astype(np.float32)
            R.draw(R.instances(self.cards, D), emis=0.55)
            num("TRAIL 2 OF 3", P(C_PILL + 0.4, C_OBJ - 0.4))
            head("SO THE STASI HAVE PRESCRIPTIONS CHECKED", P(C_GRID + 0.3, C_OBJ - 0.4), "ACROSS THE WHOLE REGION" if ta > 1103.0 else None, TEXT, 46)
            o.text((W / 2, 900), "800,000", "InterDisplay-Bold.otf", 110, AMBER, P(1105.8, C_OBJ - 0.4), "m", 2.0)
            low("THEY'RE LOOKING FOR ONE NAME", P(1108.6, C_OBJ - 0.4, 0.3, 0.4), TEXT, 32, 1010)
            o.tag((float(self.cx[self.one]), float(self.cy[self.one]), 0.1), "ONE OF THEM", one, 80, -70, 24, AMBER)
            o.note("Symbolic: each card stands for many prescriptions", P(C_GRID + 0.6, C_OBJ - 0.5, 0.4, 0.4))
        elif ta < C_BURN:                                                             # ---- Barometer, Messer, Zange; Zeitung
            R.lights = [((XO - 0.4, -0.8, 0.9), 3.0, (1.5, 1.3, 1.0))]
            R.begin(cam, fog=0.02, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.2, 0.45 * (1 - ramp(ta, 1119.0, 1120.0)), 0.6)
            pg = ramp(ta, 1119.3, 1120.8)
            if pg > 0: R.draw(self.page, alpha=0.9999 * pg if pg < 1 else 1.0)
            own = P(1133.8, C_BURN, 0.4, 0.3)
            for m, t0, t1 in ((self.baro, 1114.8, 1116.1), (self.knife, 1116.2, 1117.1), (self.pliers, 1117.2, 1119.0)):
                a = ramp(ta, t0 - 0.3, t0 + 0.3); gl = G(t0, t1, 0.3)
                if m is self.baro: gl = tuple(max(a_, b_) for a_, b_ in zip(gl, tuple(0.16 * own * c for c in RD)))
                if a > 0: R.draw(m, alpha=0.9999 * a if a < 1 else 1.0, glow=gl)
            num("TRAIL 3 OF 3", P(C_OBJ + 0.4, 1130.6))
            head("THIRD: THREE THINGS LEFT BEHIND IN THE FOREST", P(C_OBJ + 0.3, 1119.0), None, TEXT, 44)
            for i, (tt, s) in enumerate(((1114.8, "A BAROMETER"), (1116.2, "A POCKET KNIFE"), (1117.2, "A PAIR OF PLIERS"))):
                q = cam.px((self.ox[i], -0.035 + 0.11, 0.03)); a = P(tt, 1119.0)
                if q: o.text((q[0], q[1] - 40), s, "Inter-Bold.otf", 22, TEXT, a, "m", 2.5)
            head("MID-AUGUST 1979", P(1119.3, 1130.6), "THE REGIONAL NEWSPAPER PUTS THEM IN FRONT OF EVERYONE" if ta > 1120.5 else None, TEXT, 46)
            for i, (tt, s) in enumerate(((1124.0, "WHO KNOWS THESE THINGS?"), (1125.8, "WHO HAS SEEN THEM AT A COLLEAGUE'S?"), (1127.6, "AT A NEIGHBOUR'S? IN A FRIEND'S TOOLBOX?"))):
                o.text((W / 2, 880 + 42 * i), s, "Inter-Bold.otf", 28, AMBER if i == 0 else TEXT, P(tt, 1130.6), "m", 3.0)
            o.plate((70, 74, 1010, 176), P(1130.8, C_BURN - 0.4) * 0.9)
            head("IN PÖSSNECK, PETER OPENS THE PAPER", P(1130.8, C_BURN - 0.4), "HE'S LOOKING AT HIS OWN BAROMETER" if ta > 1133.8 else None, RED if ta > 1133.8 else TEXT, 46)
            o.note("Generic models · the page is a schematic, not a reproduction of the newspaper", P(C_OBJ + 0.6, C_BURN - 0.5, 0.4, 0.4))
        else:                                                                         # ---- verbrennen, Auto verkaufen
            fire = 0.8 + 0.2 * math.sin(ta * 17)
            R.lights = [((XB - 4.0, -1.6, 0.8), 7.0, tuple(1.8 * fire * c for c in (1.0, 0.5, 0.2))), ((XB + 2.5, -4, 4.0), 14.0, (1.1, 0.95, 0.75))]
            R.begin(cam, fog=0.006, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
            R.draw(self.oven); sold = ramp(ta, 1141.2, 1143.2)
            R.draw(self.car, alpha=1.0 if sold <= 0 else 1.0 - 0.8 * sold)
            head("HE BURNS EVERYTHING THAT'S STILL IN THE HOUSE", P(C_BURN + 0.3, 1139.3), None, TEXT, 46)
            head("HE EVEN SELLS HIS CAR", P(1139.5, C_END - 0.4), "IN CASE SOMEBODY SAW IT NEAR THE FOREST" if ta > 1141.1 else None, TEXT, 46)
            o.note("Symbolic scene: furnace and car are generic models", P(C_BURN + 0.6, C_END - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Spuren())
