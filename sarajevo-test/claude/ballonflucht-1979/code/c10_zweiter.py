"""Der zweite Ballon (12:37-14:22 der Aufnahme): Naehen mit Motor, der Ballon steht, hebt aber nicht ab; Monate der
Versuche; Streit, die Wetzels steigen aus; Peter findet den Fehler (Gasflasche auf den Kopf); Ballon nur fuer vier.
Buehnenbilder sind Sinnbilder; Farbe des Tafts, Flaschenmodell, Stellung der Figuren: angenommen."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c06_poessneck import Poessneck, PN
from c09_erster import sewing, wheel, tree_geo

A0, A1 = 756.8, 862.2
C_CLEAR, C_MAP, C_ARG, C_HIGH, C_BACK, C_BOT, C_WHY, C_FOUR = 765.6, 785.2, 799.0, 811.4, 818.0, 834.6, 846.0, 857.3
CUTS = (C_CLEAR, C_MAP, C_ARG, C_HIGH, C_BACK, C_BOT, C_WHY, C_FOUR)
AM = (1.0, 0.62, 0.18)
SC = 0.8
OX = dict(sew=0.0, clear=200.0, arg=400.0, high=520.0, bot=700.0)
TAFF = (0.62, 0.30, 0.22)                       # Taft (Farbe angenommen)
HZ = 2000.0
BX = 1.2                                        # Brennerrohr neben der Flasche

def taff_envelope(gores=40):
    prof = mo.profile(); cols = np.zeros((len(prof) - 1, gores, 3), np.float32)
    for g in range(gores): cols[:, g] = np.array(TAFF) * (0.86 + 0.14 * (g % 2)) * (1.0, 1.0 + 0.25 * ((g // 2) % 2), 1.0)
    emi = np.repeat((np.clip(1.25 - (prof[:-1, 1] - mo.MOUTH_Z) / mo.ENV_H, 0.25, 1.0))[:, None], gores, 1)
    return Geo().revolve(prof, gores, cols, emi)

def fig(g, i, x, y, ang, carried=False):
    p = mo.PEOPLE[i]; sub = Geo()
    mo.person(sub, 0.001, 0.0, p[2], p[3], p[4], p[5], 0 if carried else p[6], z=0.62 if carried else 0.0, carried=carried)
    mo._put(g, sub, x, y, 0.0, ang)

def roty(th, c):
    M = np.eye(4); M[0, 0], M[0, 2], M[2, 0], M[2, 2] = math.cos(th), math.sin(th), -math.sin(th), math.cos(th)
    T1 = np.eye(4); T1[:3, 3] = c; T0 = np.eye(4); T0[:3, 3] = -np.array(c)
    return T1 @ M @ T0

class Zweiter:
    name, out, DUR = "c10-zweiter", "probe-zweiter.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(31)
        g = Geo(); g.quads([[(-60000, -60000, 0), (60000, -60000, 0), (60000, 60000, 0), (-60000, 60000, 0)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.02] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(OX["sew"], (1.5, 3.0)) + ring(OX["arg"], (2.5, 5.0, 7.5)) + ring(OX["bot"], (1.5, 3.0, 6.0)) + ring(OX["high"], (150, 300, 600, 1200)))
        # Naehmaschine mit Motor
        self.sew = R.mesh(sewing()); self.wheel = R.mesh(wheel())
        g = Geo(); g.box((-0.012, -0.012, 0.0), (0.012, 0.012, 0.10), (0.8, 0.8, 0.82)); self.needle = R.mesh(g)
        g = Geo(); g.revolve([(0.0, -0.11), (0.085, -0.11), (0.085, 0.11), (0.0, 0.11)], 14, (0.22, 0.30, 0.42), smooth=False)
        d = g.data(); P = d[:, :3].copy(); d[:, 1], d[:, 2] = P[:, 2], P[:, 1]; N = d[:, 3:6].copy(); d[:, 4], d[:, 5] = N[:, 2], N[:, 1]
        d[:, 0] += 0.40; d[:, 1] += 0.12; d[:, 2] += 0.50; g2 = Geo(); g2.p.append(d[:, :3]); g2.n.append(d[:, 3:6]); g2.c.append(d[:, 6:9]); g2.e.append(d[:, 9])
        g2.box((0.30, 0.0, 0.40), (0.50, 0.24, 0.42), (0.14, 0.14, 0.15)); self.motor = R.mesh(g2)
        self.belt = R.lines([np.array([[0.40, 0.0, 0.50 - 0.05], [0.40 - 0.16, 0.0, 0.93], [0.40, 0.0, 0.93 + 0.17], [0.40 + 0.16, 0.0, 0.93], [0.40, 0.0, 0.45]], np.float32)])
        self.cable = R.lines([np.array([[0.40, 0.23, 0.50], [0.6, 0.6, 0.02], [1.6, 1.3, 0.02], [2.8, 1.5, 0.02]], np.float32)])
        g = Geo()
        g.quads([[(-2.2, -0.14, 0.765), (-0.2, -0.14, 0.765), (-0.2, 0.14, 0.765), (-2.2, 0.14, 0.765)]], TAFF)
        g.quads([[(-2.2, -0.14, 0.765), (-2.2, 0.14, 0.765), (-2.6, 0.2, 0.0), (-2.6, -0.2, 0.0)]], tuple(c * 0.85 for c in TAFF))
        for i in range(9): g.box((0.9 - 0.02 * i, -0.5 + 0.03 * i, 0.03 * i), (2.3 - 0.02 * i, 0.5 - 0.03 * i, 0.03 * i + 0.03), tuple(c * (0.85 + 0.03 * i) for c in TAFF))
        self.cloth = R.mesh(g)
        # Lichtung
        self.env = R.mesh(taff_envelope())
        tg = tree_geo(); inst = []
        for _ in range(1000):
            a, r = rng.uniform(0, 2 * math.pi), rng.uniform(34, 125)
            inst.append([OX["clear"] + r * math.cos(a), r * math.sin(a), 0, rng.uniform(13, 19), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.revolve([(0.0, 0.0), (130.0, 0.0)], 48, (0.20, 0.28, 0.24), center=(OX["clear"], 0, 0.05), smooth=False); self.ground = R.mesh(g)
        self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.all8 = R.mesh(mo.people()); self.four = R.mesh(mo.people([0, 3, 4, 5])); self.wetz4 = R.mesh(mo.people([1, 2, 6, 7]))
        c = OX["clear"]
        self.ropes = R.lines([r + np.array([c, 0, 0], np.float32) for r in mo.ropes()] + [r + np.array([c, 0, 0], np.float32) for r in mo.rails()])
        self.ropes_hi = R.lines([r + np.array([OX["high"], 0, HZ], np.float32) for r in mo.ropes()] + [r + np.array([OX["high"], 0, HZ], np.float32) for r in mo.rails()])
        self.scale20 = R.lines([np.array([[c + 13.0, -2.0, mo.MOUTH_Z + 0.0], [c + 13.0, -2.0, mo.MOUTH_Z + 20.0]], np.float32)] +
                               [np.array([[c + 12.3, -2.0, mo.MOUTH_Z + z], [c + 13.7, -2.0, mo.MOUTH_Z + z]], np.float32) for z in (0, 5, 10, 15, 20)])
        # Streit
        ax = OX["arg"]; H = math.pi
        g = Geo(); fig(g, 0, ax - 1.0, 0.0, 0.0); self.peter = R.mesh(g)
        g = Geo(); fig(g, 3, ax - 2.5, 0.9, -0.25); fig(g, 4, ax - 2.9, -0.6, 0.2); fig(g, 5, ax - 2.3, -1.5, 0.35); self.strel = R.mesh(g)
        g = Geo(); fig(g, 1, ax + 1.0, 0.0, H); self.guenter = R.mesh(g)
        g = Geo(); fig(g, 2, ax + 2.5, 0.7, H + 0.25); fig(g, 7, ax + 2.5 - 0.20, 0.7 - 0.06, H + 0.25, True); fig(g, 6, ax + 2.4, -0.7, H - 0.3); self.wetz = R.mesh(g)
        self.pos = dict(peter=(ax - 1.0, 0, 2.05), guenter=(ax + 1.0, 0, 2.0), fam=(ax + 2.5, 0.0, 1.95))
        self.gap = R.lines([np.array([[ax, -3.5, 0.03], [ax, 3.5, 0.03]], np.float32)])
        # 2000 m
        hx = OX["high"]
        self.hline = R.lines([np.array([[hx, 0, z] for z in np.linspace(0, HZ, 200)], np.float32)])
        self.hticks = R.lines([np.array([[hx - 40, 0, z], [hx + 40, 0, z]], np.float32) for z in (500, 1000, 1500)])
        g = Geo(); g.box((hx - 7, -5, 0), (hx + 7, 5, 25.0), (0.55, 0.62, 0.78), 0.6); self.house = R.mesh(g)
        # Gasflasche
        bx = OX["bot"]; self.bc = (bx, 0.0, 0.9)
        g = Geo(); red = (0.62, 0.20, 0.16)
        g.revolve([(0.0, 0.40), (0.13, 0.41), (0.15, 0.46), (0.15, 1.28), (0.11, 1.38), (0.045, 1.42), (0.045, 1.50)], 22, red, center=(bx, 0, 0))
        g.revolve([(0.12, 0.34), (0.12, 0.42)], 18, tuple(c * 0.7 for c in red), center=(bx, 0, 0))
        g.box((bx - 0.05, -0.03, 1.50), (bx + 0.05, 0.03, 1.60), (0.72, 0.62, 0.30)); g.box((bx - 0.10, -0.012, 1.56), (bx + 0.10, 0.012, 1.585), (0.2, 0.2, 0.22))
        self.bottle = R.mesh(g)
        g = Geo(); g.revolve([(0.0, 0.47), (0.135, 0.47), (0.135, 1.0), (0.0, 1.0)], 20, (0.16, 0.36, 0.72), 0.5, center=(bx, 0, 0), smooth=False); self.liquid = R.mesh(g)
        g = Geo()
        for sx in (-1, 1):
            g.box((bx + sx * 0.22 - 0.02, -0.22, 0.0), (bx + sx * 0.22 + 0.02, -0.18, 1.0), (0.3, 0.3, 0.33)); g.box((bx + sx * 0.22 - 0.02, 0.18, 0.0), (bx + sx * 0.22 + 0.02, 0.22, 1.0), (0.3, 0.3, 0.33))
        g.revolve([(0.20, 0.86), (0.24, 0.86), (0.24, 0.90), (0.20, 0.90), (0.20, 0.86)], 20, (0.3, 0.3, 0.33), center=(bx, 0, 0), smooth=False)
        g.revolve([(0.09, 0.0), (0.09, 1.3), (0.12, 1.36), (0.12, 1.45)], 14, (0.26, 0.27, 0.30), center=(bx + BX, 0, 0))
        g.revolve([(0.0, 0.0), (0.26, 0.0), (0.26, 0.04), (0.0, 0.04)], 14, (0.2, 0.2, 0.22), center=(bx + BX, 0, 0), smooth=False)
        self.stand = R.mesh(g)
        def hose(z0, up):
            P = []
            for u in np.linspace(0, 1, 40):
                x = bx + BX * u; z = mix(z0, 0.25, u) + up * math.sin(math.pi * u) ** 1.0
                P.append([x, 0.0, z])
            return np.array(P, np.float32)
        self.h_up = hose(1.60, 0.45); self.h_dn = hose(0.20, -0.12)
        self.H_up = R.lines([self.h_up]); self.H_dn = R.lines([self.h_dn])
        self.dotgeo = Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5); self.dots = R.mesh(self.dotgeo, np.zeros((400, 7), np.float32))
        self.vap = rng.uniform(0, 1, (60, 4)); self.mark = R.mesh(self.dotgeo, np.zeros((4, 7), np.float32))
        # Karte
        px, py = PN[0], PN[1]; B = p.w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.spot = np.array([px, self.bp[1] + 10000.0, float(p.w.height(px, self.bp[1] + 10000.0)[0])])
        xs = np.full(120, px); ys = np.linspace(py - 400, self.spot[1], 120); self.l_south = np.stack([xs, ys, p.w.height(xs, ys) + 90.0], 1)
        self.L_south = R.lines(self.l_south); self.L_border = R.lines(B)

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; c, ax, hx, bx = OX["clear"], OX["arg"], OX["high"], OX["bot"]
        K = [(A0, (0.2, 0, 0.8, 4.6, -70, 14)), (760.4, (0.3, 0.1, 0.7, 3.4, -124, 10)), (C_CLEAR, (0.3, 0.1, 0.75, 3.8, -150, 14)),
             (C_CLEAR, (c, 0, 6, 64, -30, 14)), (772.2, (c, 0, 11, 70, -4, 6)), (777.0, (c, 0, 12, 76, 14, 3)), (778.0, (c, 0, 3, 16, 24, 8)), (C_MAP, (c, 0, 2.4, 11, 50, 6)),
             (C_MAP, (px, py - 9000, hp, 46000, 184, 44)), (C_ARG, (px, py - 11000, hp, 42000, 176, 38)),
             (C_ARG, (ax, 0, 1.2, 12.5, -12, 12)), (803.0, (ax, 0, 1.25, 8.5, -4, 7)), (808.0, (ax + 0.4, 0, 1.25, 8.0, 10, 6)), (C_HIGH, (ax + 2.3, 0, 1.1, 5.2, -52, 7)),
             (C_HIGH, (hx, 0, HZ + 1.0, 6.5, -34, -8)), (813.8, (hx, 0, HZ + 0.9, 7.5, -20, 10)), (816.4, (hx, 0, HZ * 0.52, 3600, -6, 3)), (C_BACK, (hx, 0, HZ * 0.50, 3900, -2, 3)),
             (C_BACK, (ax, 0, 1.2, 12.0, 6, 14)), (826.0, (ax + 0.6, 0, 1.0, 13.0, 16, 18)), (831.6, (ax + 0.6, 0, 1.0, 14.0, 20, 20)), (831.7, (ax - 2.6, 0, 1.2, 6.0, -30, 8)), (C_BOT, (ax - 2.6, 0, 1.25, 4.6, -18, 6)),
             (C_BOT, (bx + 0.5, 0, 1.0, 5.0, -24, 10)), (843.0, (bx + 0.55, 0, 1.05, 4.4, -6, 8)), (C_WHY, (bx + 0.6, 0, 1.6, 8.4, 6, 4)),
             (C_WHY, (bx + 0.1, 0, 0.95, 3.4, -10, 6)), (850.0, (bx + 0.1, 0, 0.95, 3.2, 2, 6)), (853.4, (bx + 0.5, 0, 1.0, 5.4, 8, 6)), (C_FOUR, (bx + 0.7, 0, 2.6, 11.0, 16, 2)),
             (C_FOUR, (c, 0, 9, 46, -24, 4)), (A1, (c, 0, 3.6, 13, -6, 5))]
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
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        if C_MAP <= ta < C_ARG:                                                       # ---- Karte: immer wieder hinaus und zurueck
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.draw(p.houses, glow=tuple(0.3 * c for c in (1.0, 0.78, 0.46)))
            R.line(p.roads_big, (0.62, 0.58, 0.48), 7.0, 0.5, 0.6, meters=True)
            pz = lambda P3, up=40.0: (P3[0], P3[1], (P3[2] + up) * zs)
            R.line(self.L_border, RED, 3.4, 1.0, 2.4, depth=False)
            R.line(self.L_south, AMBER, 3.0, 0.8, 1.6, dash=600.0, depth=False)
            u = 0.5 - 0.5 * math.cos((ta - C_MAP) * 2 * math.pi / 3.4); k = int(u * (len(self.l_south) - 1)); c = self.l_south[k]
            R.draw(R.instances(self.mark, np.array([[c[0], c[1], c[2] * zs + 60, 280.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0, zs=1.0)
            head("THEY KEEP TRYING", pulse(ta, C_MAP + 0.4, C_ARG - 0.4), "FOR MONTHS")
            for i, (tt, s) in enumerate(((787.5, "MORE GAS BOTTLES"), (788.8, "DIFFERENT FUELS"), (790.3, "AGAIN AND AGAIN: INTO THE FOREST AT NIGHT · AND BACK"))):
                item(i, s, pulse(ta, tt, C_ARG - 0.4))
            low("EVERY ONE OF THOSE DRIVES IS A DRIVE WHERE SOMEONE COULD STOP THEM", pulse(ta, 794.0, C_ARG - 0.4, 0.3, 0.4), RED, 30, 930)
            o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", pulse(ta, C_MAP + 0.6, C_ARG - 0.4), -170, -30, 28)
            o.tag(pz(self.bp), "THE BORDER", pulse(ta, C_MAP + 0.6, C_ARG - 0.4), 150, 50, 28, RED)
            o.note("Terrain: Mapzen terrain tiles · line shows direction only · test sites and number of drives are not documented precisely", pulse(ta, C_MAP + 0.6, C_ARG - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        night = (C_CLEAR <= ta < C_MAP) or ta >= C_FOUR; high = C_HIGH <= ta < C_BACK
        cold = ramp(ta, 824.9, 827.5) * (1 - ramp(ta, 831.4, 831.8))
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=tuple(c * (1 - 0.4 * cold) for c in (0.55, 0.62, 0.80)), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=1.0 if night or high else 0.0)
        c, ax, hx, bx = OX["clear"], OX["arg"], OX["high"], OX["bot"]
        stand = ramp(ta, 767.4, 772.0)                                                # Ballon richtet sich auf
        jet = 0.0
        if ta >= C_FOUR: jet = 1.0
        fl = 0.85 + 0.15 * math.sin(ta * 23)
        if night:
            b = (0.35 + 0.65 * jet) * fl * (ramp(ta, 767.0, 768.6) if ta < C_MAP else 1.0)
            R.lights = [((c, 0, 3.2), 70.0, tuple(2.2 * b * q for q in (1.0, 0.56, 0.22))), ((c, -30, 30), 90.0, (0.5, 0.55, 0.7))]
        elif high:
            R.lights = [((hx, -3, HZ + 3.5), 12.0, (1.3, 1.1, 0.85))]
        elif ta < C_CLEAR:
            R.lights = [((0.3, -0.9, 1.7), 5.5, (1.5, 1.15, 0.75))]
        elif ta < C_BOT:
            k = 1 - 0.28 * cold
            R.lights = [((ax - 2.6, -3.0, 4.2), 11.0, (1.25 * k, 0.98 * k, 0.70 * k)), ((ax + 2.6, -3.0, 4.2), 11.0, (1.25 * k, 0.98 * k, 0.70 * k)), ((ax, 4.0, 3.0), 12.0, (0.3, 0.3, 0.45))]
        else:
            big = self.big(ta)
            R.lights = [((bx - 1.2, -2.5, 2.6), 9.0, (1.3, 1.1, 0.85)), ((bx + BX, -0.3, 2.2), 10.0, tuple((0.5 + 2.5 * big) * fl * q for q in (1.0, 0.56, 0.22)))]
        R.hide = 12.0 if night else 0.0
        R.begin(cam, fog=0.00001 if high else (0.004 if d < 20 else 0.0022), sky=1.0 if night or high else 0.5)
        R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
        if ta < C_CLEAR:                                                              # ---- Naehmaschine mit Motor
            R.draw(self.sew); R.draw(self.cloth); R.draw(self.motor, glow=G(760.4, 763.2, 0.7))
            R.line(self.belt, (0.75, 0.70, 0.60), 1.6, 0.9, 0.5); R.line(self.cable, (0.3, 0.3, 0.34), 2.0, 0.9, 0.3)
            Mw = np.eye(4); a = ta * 22.0; Mw[1, 1], Mw[1, 2], Mw[2, 1], Mw[2, 2] = math.cos(a), -math.sin(a), math.sin(a), math.cos(a); Mw[:3, 3] = (0.40, 0.0, 0.93)
            R.draw(self.wheel, Mw)
            Mn = np.eye(4); Mn[:3, 3] = (-0.25, 0.0, 0.775 + 0.035 * (1 + math.sin(ta * 60.0))); R.draw(self.needle, Mn)
            head("GÜNTER SEWS AGAIN", pulse(ta, A0 + 0.5, C_CLEAR - 0.4), "THE SECOND BALLOON · TAFFETA")
            item(0, "THIS TIME: AN ELECTRIC MOTOR ON THE MACHINE", pulse(ta, 760.5, C_CLEAR - 0.4)); item(1, "ONE WEEK", pulse(ta, 763.4, C_CLEAR - 0.4), AMBER)
            o.note("Sewing machine and motor: generic models · fabric colour assumed", pulse(ta, A0 + 1, C_CLEAR - 0.5))
        elif ta < C_MAP or ta >= C_FOUR:                                              # ---- Lichtung
            R.draw(self.ground); R.draw(self.trees)
            if ta < C_MAP:
                hgt = SC * (0.10 + 0.90 * stand); wid = SC * (0.75 + 0.25 * stand); lift = 0.0
                breathe = 1.0 + 0.012 * math.sin(ta * 1.7) * stand
            else:
                hgt = wid = SC; lift = 0.6 + 2.6 * ramp(ta, C_FOUR + 0.6, A1); breathe = 1.0
            M = np.diag([wid * breathe, wid * breathe, hgt, 1.0]); M[0, 3] = c; M[2, 3] = mo.MOUTH_Z * (1 - hgt) + lift
            R.draw(self.env, M, emis=0.35 + 0.5 * (0.35 + 0.65 * jet) * fl, glow=G(772.2, 776.9, 0.25))
            Mp = np.eye(4); Mp[0, 3] = c; Mp[2, 3] = lift; R.draw(self.platform, Mp)
            if ta < C_MAP:
                R.draw(self.all8, Mp, glow=G(781.4, C_MAP, 0.5))
                R.line(self.ropes, (0.8, 0.8, 0.78), 1.2, 0.8 * ramp(stand, 0.8, 1.0), 0.4)
                if ta > 767.0:
                    Mf = np.diag([0.7, 0.7, 0.32, 1.0]); Mf[0, 3] = c; Mf[2, 3] = 2.30 * (1 - 0.32); R.draw(self.flame, Mf, emis=2.4 * fl, lit=0)
                R.line(self.scale20, AMBER, 2.0, pulse(ta, 772.6, 777.4), 1.6, depth=False)
                q = cam.px((c + 13.0, -2.0, mo.MOUTH_Z + 10.0)); a = pulse(ta, 772.8, 777.4)
                if q: o.text((q[0] + 22, q[1] - 20), "20 M OF FABRIC", "InterDisplay-Bold.otf", 34, AMBER, a, "l", 1.0)
                head("ONE WEEK LATER: THE FOREST, AT NIGHT", pulse(ta, C_CLEAR + 0.4, 777.0), "THIS TIME THE BALLOON STANDS IN FIVE MINUTES" if ta > 768.4 else None, TEXT, 44)
                head("BUT IT DOESN'T LIFT OFF", pulse(ta, 777.2, C_MAP - 0.4), "THE BURNER IS TOO WEAK" if ta > 779.2 else None, RED, 46)
                low("NOT ENOUGH HEAT TO CARRY EIGHT PEOPLE", pulse(ta, 781.5, C_MAP - 0.4, 0.3, 0.4))
                o.note("Symbolic scene · second balloon: shape and colour assumed", pulse(ta, C_CLEAR + 0.6, C_MAP - 0.5))
            else:
                R.draw(self.four, Mp, glow=tuple(0.5 * q * ramp(ta, 859.4, 860.2) for q in AM))
                Mf = np.diag([1.0, 1.0, 1.3, 1.0]); Mf[0, 3] = c; Mf[2, 3] = 2.30 * (1 - 1.3) + lift; R.draw(self.flame, Mf, emis=3.2 * fl, lit=0)
                head("THE BALLOON CAN FLY", pulse(ta, C_FOUR + 0.4, A1), "BUT IT'S ONLY BIG ENOUGH FOR FOUR" if ta > 859.2 else None, TEXT, 48)
                o.note("Symbolic scene · balloon shape and colour assumed", pulse(ta, C_FOUR + 0.6, A1 - 0.3))
        elif high:                                                                    # ---- 2000 m auf einer Stahlplatte
            Mp = np.eye(4); Mp[0, 3] = hx; Mp[2, 3] = HZ
            R.draw(self.platform, Mp, glow=G(811.6, 814.4, 0.45)); R.draw(self.wetz4, Mp, glow=G(C_HIGH - 1, 813.0, 0.35))
            R.line(self.ropes_hi, (0.8, 0.8, 0.78), 1.2, 0.8, 0.4)
            M = np.diag([SC, SC, SC, 1.0]); M[0, 3] = hx; M[2, 3] = mo.MOUTH_Z * (1 - SC) + HZ
            R.draw(self.env, M, alpha=0.42, emis=0.5, depth_write=False)
            far = ramp(ta, 814.4, 816.2)
            R.line(self.hline, AMBER, 2.4, far, 1.8, dash=40.0, depth=False); R.line(self.hticks, AMBER, 2.0, far, 1.4, depth=False)
            R.draw(self.house, alpha=0.999 * far + 0.0005)
            if far > 0:
                R.draw(R.instances(self.mark, np.array([[hx, 0, HZ + 1.0, 14.0 * far, 1.0, 0.8, 0.45]], np.float32)), emis=1.6, lit=0)
                o.tag((hx, 0, HZ), "THE PLATFORM", pulse(ta, 815.2, C_BACK - 0.4), 120, -30, 24, TEXT, sub="four of the eight are his family")
            head("A STEEL PLATE", pulse(ta, C_HIGH + 0.3, C_BACK - 0.4), "1.4 M × 1.4 M · NO WALLS, A CLOTHES LINE AS A RAILING", TEXT, 48)
            q = cam.px((hx, 0, HZ * 0.5)); a = pulse(ta, 814.8, C_BACK - 0.4)
            if q: o.text((q[0] + 30, q[1] - 30), "2,000 M", "InterDisplay-Bold.otf", 64, AMBER, a, "l", 1.0)
            o.tag((hx, 0, 25.0), "8-storey building", pulse(ta, 815.6, C_BACK - 0.4), -150, -40, 20, TEXT_DIM)
            low("UNDER A BALLOON THAT HAS NEVER FLOWN", pulse(ta, 815.9, C_BACK - 0.4, 0.3, 0.4))
            o.note("Platform size and clothes-line railing: from the literature · figures are symbols", pulse(ta, C_HIGH + 0.5, C_BACK - 0.5))
        elif ta < C_BOT:                                                              # ---- Streit, Ausstieg
            out = ramp(ta, 819.6, 822.0) * 2.6 + ramp(ta, 824.9, 827.6) * 1.6
            Mw = np.eye(4); Mw[0, 3] = out; Ms = np.eye(4); Ms[0, 3] = -ramp(ta, 824.9, 827.6) * 1.6
            alone = ramp(ta, 831.5, 832.3)
            R.draw(self.peter, Ms, glow=tuple(max(a_, b_) for a_, b_ in zip(G(803.1, 808.0, 0.4), tuple(0.5 * alone * q for q in AM))))
            R.draw(self.strel, Ms, alpha=1.0 if alone <= 0 else 1.0 - 0.8 * alone)
            R.draw(self.guenter, Mw, glow=G(803.1, 811.2, 0.45)); R.draw(self.wetz, Mw, glow=G(808.2, C_HIGH, 0.5))
            R.line(self.gap, RED, 2.4, ramp(ta, 819.6, 821.0) * (1 - alone), 2.0, depth=False)
            def name(key, s, a, dxm=0.0):
                P3 = self.pos[key]; q = cam.px((P3[0] + dxm, P3[1], P3[2]))
                if q and a > 0: o.text((q[0], q[1] - 30), s, "Inter-Bold.otf", 21, TEXT, a, "m", 2.5)
            name("peter", "PETER", pulse(ta, C_ARG + 0.6, C_HIGH - 0.4)); name("guenter", "GÜNTER", pulse(ta, C_ARG + 0.6, C_HIGH - 0.4))
            head("NOTHING WORKS", pulse(ta, C_ARG + 0.4, 803.0), "AND THEN IT BREAKS" if ta > 801.2 else None)
            head("THE TWO MEN ARGUE", pulse(ta, 803.2, C_HIGH - 0.4), "GÜNTER NO LONGER BELIEVES PETER'S DESIGN IS SAFE" if ta > 804.8 else None)
            item(0, "HE HAS A WIFE, A FIVE-YEAR-OLD AND A BABY", pulse(ta, 808.3, C_HIGH - 0.4), AMBER)
            head("HE SAYS NO", pulse(ta, C_BACK + 0.3, 824.8), "THE WETZELS ARE OUT" if ta > 819.6 else None, RED, 50)
            item(0, "BOTH FAMILIES DESTROY EVERYTHING THAT COULD GIVE THEM AWAY", pulse(ta, 821.6, 827.7))
            head("THEY STOP SPEAKING TO EACH OTHER", pulse(ta, 825.0, 831.5), "ALL THAT FEAR · AND NOTHING LEFT TO SHOW FOR IT" if ta > 828.0 else None, TEXT, 46)
            head("PETER STRELZYK CARRIES ON ALONE", pulse(ta, 831.9, C_BOT - 0.3), None, TEXT, 46)
            o.note("Model figures – symbols, not portraits", pulse(ta, C_ARG + 0.6, C_BOT - 0.5))
        else:                                                                         # ---- Gasflasche
            why = ta >= C_WHY
            th = math.pi * (ramp(ta, 843.0, 844.3) if not why else ramp(ta, 850.2, 852.6))
            big = self.big(ta); moving = 0.02 < th < math.pi - 0.02
            R.draw(self.stand)
            cut = ramp(ta, C_WHY + 0.2, C_WHY + 1.2) if why else 0.0
            if cut > 0 and not moving: R.draw(self.liquid, emis=0.8)
            if cut > 0:
                D = []
                for i in range(60):
                    v = self.vap[i]; ang = v[0] * 2 * math.pi; r = 0.11 * math.sqrt(v[1]); z = 1.03 + 0.30 * ((v[2] + ta * 0.12 * (0.5 + v[3])) % 1.0)
                    D.append([bx + r * math.cos(ang), r * math.sin(ang), z, 0.008 * (0.0 if moving else 1.0), 0.85, 0.9, 1.0])
                R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=0.22, lit=0)
            R.draw(self.bottle, roty(th, self.bc), alpha=1.0 if cut <= 0 else 1.0 - 0.72 * cut, depth_write=cut <= 0, glow=G(843.0, 845.6, 0.35))
            up = th < 0.02; dn = th > math.pi - 0.02
            if up or dn:
                H = self.h_up if up else self.h_dn
                R.line(self.H_up if up else self.H_dn, (0.75, 0.72, 0.66), 2.6, 0.95, 0.5)
                n = 10 if up else 46; D = []
                for i in range(n):
                    u = ((i / n) + ta * (0.35 if up else 0.9)) % 1.0; k = u * (len(H) - 1); j = int(k); P3 = H[j] + (H[min(j + 1, len(H) - 1)] - H[j]) * (k - j)
                    D.append([P3[0], P3[1], P3[2], 0.016 if up else 0.026, *((0.85, 0.9, 1.0) if up else (0.30, 0.62, 1.0))])
                R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=0.6 if up else 1.6, lit=0)
            fl2 = 0.85 + 0.15 * math.sin(ta * 29)
            sx, sz = mix(0.28, 1.15, big), mix(0.14, 1.9 * (0.92 + 0.08 * math.sin(ta * 13)), big)
            Mf = np.diag([sx, sx, sz, 1.0]); Mf[0, 3] = bx + BX; Mf[2, 3] = 1.45 - 2.30 * sz
            R.draw(self.flame, Mf, emis=(1.6 + 2.0 * big) * fl2, lit=0)
            head("JUNE 1979", pulse(ta, 836.4, C_WHY - 0.4), "HE FINDS THE MISTAKE" if ta > 838.5 else None)
            item(0, "ALMOST EMBARRASSINGLY SIMPLE", pulse(ta, 840.3, C_WHY - 0.4))
            item(1, "HE TURNS THE GAS BOTTLE UPSIDE DOWN", pulse(ta, 843.1, C_WHY - 0.4), AMBER)
            head("WHY?", pulse(ta, C_WHY + 0.3, C_FOUR - 0.4))
            if why:
                a1 = pulse(ta, 846.6, 850.2) * (1 - (1 if moving else 0))
                o.tag((bx + 0.10, 0, 1.18), "VAPOUR", a1, 120, -70, 24, TEXT, sub="at the top · that is all the valve gets")
                o.tag((bx - 0.10, 0, 0.70), "LIQUID GAS", pulse(ta, 846.6, C_FOUR - 0.4) * (0 if moving else 1), -160, 40, 24, (120, 180, 255))
                item(0, "UPRIGHT: ONLY VAPOUR COMES OUT · A SMALL FLAME", pulse(ta, 847.8, C_FOUR - 0.4))
                item(1, "UPSIDE DOWN: THE GAS COMES OUT AS LIQUID", pulse(ta, 850.3, C_FOUR - 0.4), (120, 180, 255))
                item(2, "A ROARING JET OF FIRE", pulse(ta, 853.6, C_FOUR - 0.4), AMBER)
            o.note("Schematic: generic gas bottle, burner pipe and hose · sizes not to scale with the real burner", pulse(ta, C_BOT + 0.6, C_FOUR - 0.5))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

    def big(self, ta):
        return ramp(ta, 844.2, 844.9) if ta < C_WHY else ramp(ta, 852.8, 854.0)

if __name__ == "__main__":
    run(Zweiter())
