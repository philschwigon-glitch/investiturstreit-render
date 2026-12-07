"""Der erste Ballon (10:40-12:37 der Aufnahme): Naehen, Fahrt in den Wald, der Stoff haelt die Luft nicht,
Steinbruch, Flucht, Verbrennen, Neuanfang mit Taft aus Leipzig, der Scheck.
Buehnenbilder sind Sinnbilder (Naehmaschine, Lichtung, Steinbruch, Stoffproben, Ofen, Scheck); Karte aus c06."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
from c06_poessneck import Poessneck, PN

A0, A1 = 640.4, 756.8
C_ENV, C_MAP, C_CLEAR, C_QUARRY, C_TEST, C_MAP2, C_CHECK = 651.2, 656.2, 666.8, 675.8, 701.9, 736.2, 752.6
CUTS = (C_ENV, C_MAP, C_CLEAR, C_QUARRY, C_TEST, C_MAP2, C_CHECK)
AM = (1.0, 0.62, 0.18)
LEIPZIG = LL(12.375, 51.340)
SC = 0.8
OX = dict(sew=0.0, env=80.0, clear=200.0, quarry=360.0, test=480.0, oven=500.0, check=600.0)      # Orte der Buehnenbilder (x)
CLOTH = (0.66, 0.60, 0.50)                      # erster Stoff (Farbe angenommen)

def plain_envelope(gores=40):
    """Huelle Bahn fuer Bahn (Dreiecke in Reihenfolge der Bahnen, damit sie stueckweise wachsen kann)."""
    prof = mo.profile(); a = np.linspace(0, 2 * math.pi, gores + 1); T = []; C = []
    for g in range(gores):
        c = np.array(CLOTH) * (0.90 + 0.10 * (g % 2))
        for r in range(len(prof) - 1):
            p = lambda rr, aa: (prof[rr, 0] * math.cos(a[aa]), prof[rr, 0] * math.sin(a[aa]), prof[rr, 1])
            q = [p(r, g), p(r, g + 1), p(r + 1, g + 1), p(r + 1, g)]
            T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; C += [c, c]
    return Geo().tris(np.array(T), np.array(C), 0.15), len(T) * 3

def sewing():
    g = Geo(); iron = (0.10, 0.10, 0.11); wood = (0.40, 0.28, 0.17)
    g.box((-0.55, -0.24, 0.72), (0.55, 0.24, 0.76), wood)
    for sx in (-0.5, 0.5):
        g.box((sx - 0.02, -0.22, 0.0), (sx + 0.02, -0.18, 0.72), iron); g.box((sx - 0.02, 0.18, 0.0), (sx + 0.02, 0.22, 0.72), iron)
        g.box((sx - 0.015, -0.2, 0.10), (sx + 0.015, 0.2, 0.14), iron); g.box((sx - 0.015, -0.2, 0.45), (sx + 0.015, 0.2, 0.49), iron)
    g.box((-0.5, -0.02, 0.10), (0.5, 0.02, 0.13), iron)
    g.box((-0.30, -0.09, 0.76), (0.34, 0.09, 0.80), iron)                                     # Maschinenfuss
    g.box((0.20, -0.07, 0.80), (0.34, 0.07, 1.02), iron)                                      # Saeule
    g.box((-0.26, -0.055, 0.96), (0.34, 0.055, 1.05), iron)                                   # Arm
    g.box((-0.30, -0.05, 0.86), (-0.20, 0.05, 1.05), iron)                                    # Kopf
    for x in (-0.12, 0.02, 0.14): g.box((x, -0.057, 0.985), (x + 0.07, -0.055, 1.025), (0.75, 0.62, 0.30), 0.6)   # Goldzier
    return g

def wheel():
    g = Geo(); iron = (0.13, 0.13, 0.14)
    for a in np.linspace(0, math.pi, 4, endpoint=False):
        c, s = math.cos(a), math.sin(a); g.quads([[(0.0, -0.17 * c - 0.012 * s, -0.17 * s + 0.012 * c), (0.0, 0.17 * c - 0.012 * s, 0.17 * s + 0.012 * c), (0.0, 0.17 * c + 0.012 * s, 0.17 * s - 0.012 * c), (0.0, -0.17 * c + 0.012 * s, -0.17 * s - 0.012 * c)]], iron)
    ring = Geo().revolve([(0.165, -0.02), (0.185, -0.02), (0.185, 0.02), (0.165, 0.02), (0.165, -0.02)], 28, iron, smooth=False)
    d = ring.data(); P = d[:, :3].copy(); d[:, 0], d[:, 2] = P[:, 2], P[:, 0]; N = d[:, 3:6].copy(); d[:, 3], d[:, 5] = N[:, 2], N[:, 0]
    return np.concatenate([g.data(), d])

def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

class Erster:
    name, out, DUR = "c09-erster", "probe-erster.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(21); self.rng = rng
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.02] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(OX["sew"], (1.5, 3.0)) + ring(OX["env"], (10, 20, 30)) + ring(OX["test"], (2.5, 5.0)) + ring(OX["oven"], (2.5,)) + ring(OX["check"], (2.0, 4.0)))
        # Naehmaschine
        self.sew = R.mesh(sewing()); self.wheel = R.mesh(wheel())
        g = Geo(); g.box((-0.012, -0.012, 0.0), (0.012, 0.012, 0.10), (0.8, 0.8, 0.82)); self.needle = R.mesh(g)
        g = Geo(); g.box((-0.28, -0.16, 0.0), (0.28, 0.16, 0.025), (0.12, 0.12, 0.13)); self.pedal = R.mesh(g)
        g = Geo()
        g.quads([[(-2.2, -0.14, 0.765), (-0.2, -0.14, 0.765), (-0.2, 0.14, 0.765), (-2.2, 0.14, 0.765)]], CLOTH)             # Bahn auf dem Tisch
        g.quads([[(-2.2, -0.14, 0.765), (-2.2, 0.14, 0.765), (-2.6, 0.2, 0.0), (-2.6, -0.2, 0.0)]], tuple(c * 0.85 for c in CLOTH))
        for i in range(7): g.box((0.9 - 0.02 * i, -0.5 + 0.03 * i, 0.03 * i), (2.3 - 0.02 * i, 0.5 - 0.03 * i, 0.03 * i + 0.03), tuple(c * (0.85 + 0.03 * i) for c in CLOTH))   # Stapel
        self.cloth = R.mesh(g)
        eg, self.en = plain_envelope(); self.penv = R.mesh(eg)
        # Lichtung, Steinbruch
        tg = tree_geo(); inst = []
        for _ in range(900):
            a, r = rng.uniform(0, 2 * math.pi), rng.uniform(40, 120)
            inst.append([OX["clear"] + r * math.cos(a), r * math.sin(a), 0, rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        for _ in range(700):
            x, y = rng.uniform(-110, 110), rng.uniform(-70, 110)
            if abs(x) < 34 and -70 < y < 16: continue
            z = 24.0 if y > 16 and abs(x) < 50 else 0.0
            if y > 16 and abs(x) >= 50 and abs(x) < 58: continue
            inst.append([OX["quarry"] + x, y, z, rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.revolve([(0.0, 0.0), (125.0, 0.0)], 48, (0.20, 0.28, 0.24), center=(OX["clear"], 0, 0.05), smooth=False)
        g.revolve([(0.0, 0.0), (125.0, 0.0)], 48, (0.24, 0.25, 0.26), center=(OX["quarry"], 0, 0.05), smooth=False)
        qx = OX["quarry"]; rock = (0.36, 0.35, 0.34)
        for i in range(14):                                                                     # Felswand aus versetzten Bloecken
            x0 = qx - 50 + i * 7.2; dz = rng.uniform(-1.5, 1.5); dy = rng.uniform(-1.2, 1.2)
            g.box((x0, 16 + dy, 0), (x0 + 7.4, 60, 24 + dz), tuple(c * rng.uniform(0.85, 1.1) for c in rock))
            g.box((x0 + 1, 14.6 + dy, 0), (x0 + 5, 17 + dy, rng.uniform(4, 11)), tuple(c * rng.uniform(0.8, 1.0) for c in rock))
        self.ground = R.mesh(g)
        self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        sub = Geo(); mo.person(sub, 0.001, 0.0, 1.8, (0.05, 0.05, 0.06), (0.04, 0.04, 0.05), (0.04, 0.04, 0.04), 0, z=0.0)
        g = Geo(); mo._put(g, sub, qx - 33.0, -6.0, 0.0, 0.3); self.shadow = R.mesh(g)
        self.tear = R.lines(np.array([[qx - 0.5 + 0.8 * math.sin(i * 1.7), -30.0, 0.3 + 0.0 * i] if False else [qx - 14 + i * 1.4, -22 + 1.2 * math.sin(i * 2.1), 0.5] for i in range(21)], np.float32))
        # Stoffproben, Heissluft-Punkte, Ofen
        g = Geo(); tx = OX["test"]
        self.sw = []
        for i, (dx, col) in enumerate(((-3.2, CLOTH), (0.0, (0.20, 0.24, 0.34)), (3.2, (0.62, 0.30, 0.22)))):
            f = Geo()
            for sx in (-1, 1):
                f.box((tx + dx + sx * 1.0 - 0.03, -1.03, 0), (tx + dx + sx * 1.0 + 0.03, -0.97, 1.6), (0.3, 0.3, 0.32)); f.box((tx + dx + sx * 1.0 - 0.03, 0.97, 0), (tx + dx + sx * 1.0 + 0.03, 1.03, 1.6), (0.3, 0.3, 0.32))
            f.box((tx + dx - 1.0, -1.0, 1.58), (tx + dx + 1.0, 1.0, 1.61), col)
            f.revolve([(0.22, 0.0), (0.26, 0.25), (0.10, 0.30)], 10, (0.2, 0.2, 0.22), center=(tx + dx, 0, 0))
            f.revolve([(0.07, 0.0), (0.12, 0.22), (0.0, 0.5)], 8, (1.0, 0.6, 0.2), 2.5, center=(tx + dx, 0, 0.3), smooth=False)
            self.sw.append(R.mesh(f))
        self.sw_x = [tx - 3.2, tx, tx + 3.2]
        self.dotgeo = Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5); self.dots = R.mesh(self.dotgeo, np.zeros((400, 7), np.float32))
        self.dph = rng.uniform(0, 1, (3, 120)); self.dxy = rng.uniform(-0.8, 0.8, (3, 120, 2))
        ox = OX["oven"]; g = Geo()
        g.box((ox - 0.5, -0.4, 0.0), (ox + 0.5, 0.4, 1.3), (0.16, 0.16, 0.18)); g.box((ox - 0.56, -0.46, 1.3), (ox + 0.56, 0.46, 1.38), (0.12, 0.12, 0.13))
        g.box((ox - 0.3, -0.42, 0.45), (ox + 0.3, -0.40, 0.95), (1.0, 0.50, 0.14), 3.0)                                            # Feuertuer (offen, Glut)
        g.revolve([(0.11, 1.38), (0.11, 4.2)], 10, (0.14, 0.14, 0.15), center=(ox + 0.25, 0.15, 0))
        for i in range(6): g.box((ox - 2.6 + 0.04 * i, -1.9 + 0.05 * i, 0.04 * i), (ox - 1.2, -1.0, 0.04 * i + 0.04), tuple(c * (0.8 + 0.04 * i) for c in CLOTH))
        self.oven = R.mesh(g)
        g = Geo(); g.box((-0.25, -0.18, 0.0), (0.25, 0.18, 0.02), CLOTH); self.piece = R.mesh(g)
        # Scheck
        cx = OX["check"]; g = Geo()
        g.box((cx - 1.5, -0.7, 0.0), (cx + 1.5, 0.7, 0.03), (0.86, 0.88, 0.82))
        for y, x0, x1 in ((0.35, -1.3, 0.3), (0.05, -1.3, 0.9), (-0.25, -1.3, 0.0)): g.box((cx + x0, y - 0.012, 0.03), (cx + x1, y + 0.012, 0.034), (0.25, 0.28, 0.34))
        g.box((cx + 0.55, 0.30, 0.03), (cx + 1.3, 0.52, 0.034), (0.62, 0.66, 0.72))
        self.check = R.mesh(g)
        g = Geo(); g.box((cx + 0.3, -0.52, 0.031), (cx + 1.3, -0.32, 0.036), (0.75, 0.10, 0.08), 1.0); self.sign = R.mesh(g)
        # Karte: Linien
        px, py = PN[0], PN[1]; B = p.w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.spot = np.array([px, self.bp[1] + 10000.0, float(p.w.height(px, self.bp[1] + 10000.0)[0])])
        def line(a, b, n=120, lift=90.0):
            xs = np.linspace(a[0], b[0], n); ys = np.linspace(a[1], b[1], n); return np.stack([xs, ys, p.w.height(xs, ys) + lift], 1)
        self.l_south = line((px, py - 400), self.spot); self.L_south = R.lines(self.l_south); self.L_10 = R.lines(line(self.spot, self.bp))
        self.L_border = R.lines(B); self.L_way = R.lines(line((px, py), self.bp)); self.L_lpz = R.lines(line((px, py), LEIPZIG, 200, 250.0))
        self.d_lpz = float(np.hypot(LEIPZIG[0] - px, LEIPZIG[1] - py) / 1000); print("Poessneck -> Leipzig Luftlinie: %.0f km" % self.d_lpz, flush=True)
        self.mark = R.mesh(self.dotgeo, np.zeros((4, 7), np.float32))

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; e, c, q, tx, ov, ck = OX["env"], OX["clear"], OX["quarry"], OX["test"], OX["oven"], OX["check"]
        mx, my = (px + LEIPZIG[0]) / 2, (py + LEIPZIG[1]) / 2
        K = [(A0, (0, 0, 0.85, 5.2, -24, 13)), (646.4, (-0.1, 0, 0.9, 3.3, -56, 11)), (C_ENV, (0.2, 0, 0.8, 4.4, -80, 14)),
             (C_ENV, (e, 0, 11, 66, -30, 4)), (C_MAP, (e, 0, 11, 60, 14, 6)),
             (C_MAP, (px, py - 4000, hp, 30000, 182, 40)), (663.2, (px, self.spot[1] - 2000, hp, 30000, 176, 33)), (C_CLEAR, (px, self.spot[1] - 5000, hp, 26000, 172, 30)),
             (C_CLEAR, (c - 2, 0, 2, 50, -34, 24)), (C_QUARRY, (c - 2, 0, 2, 42, 16, 19)),
             (C_QUARRY, (q, 4, 10, 70, -18, 8)), (682.6, (q, 6, 10, 60, 6, 7)), (684.6, (q - 30, -5, 2, 26, -50, 7)), (686.8, (q - 30, -5, 2, 22, -56, 6)),
             (690.0, (q, -18, 2, 62, 10, 22)), (C_TEST, (q, -20, 1, 50, 30, 26)),
             (C_TEST, (tx - 3.2, 0, 1.4, 7.0, -20, 10)), (707.8, (tx - 3.2, 0, 1.5, 6.0, 12, 8)), (708.6, (ov - 0.6, -0.6, 0.9, 7.5, -30, 12)), (717.4, (ov - 0.4, -0.5, 0.9, 6.0, 8, 10)),
             (719.6, (tx, 0, 1.4, 13.5, -14, 14)), (729.0, (tx, 0, 1.4, 12.5, 8, 12)), (731.0, (tx + 3.0, 0, 1.4, 7.5, 20, 10)), (C_MAP2, (tx + 3.2, 0, 1.4, 6.5, 30, 9)),
             (C_MAP2, (px, py, hp, 60000, 0, 50)), (741.0, (mx, my - 12000, hp, 240000, 0, 56)), (C_CHECK, (mx, my - 14000, hp, 250000, 6, 54)),
             (C_CHECK, (ck, 0, 0.1, 6.5, -20, 42)), (A1, (ck + 0.5, -0.2, 0.1, 4.6, 6, 34))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, p = self.R, self.p; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=50):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=170):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        is_map = C_MAP <= ta < C_CLEAR or C_MAP2 <= ta < C_CHECK
        if is_map:
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4) + 3.0 * ramp(math.log10(d), 4.9, 5.3)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.draw(p.houses, glow=tuple(0.3 * c for c in (1.0, 0.78, 0.46)))
            if d < 60000: R.line(p.roads_big, (0.62, 0.58, 0.48), 7.0, 0.5, 0.6, meters=True)
            pz = lambda P3, up=40.0: (P3[0], P3[1], (P3[2] + up) * zs)
            if ta < C_CLEAR:
                R.line(self.L_south, AMBER, 3.4, 1.0, 2.0, to=ramp(ta, 658.6, 662.8), dash=600.0, depth=False)
                u = ramp(ta, 658.6, 662.8); k = min(len(self.l_south) - 1, int(u * (len(self.l_south) - 1))); c = self.l_south[k]
                R.draw(R.instances(self.mark, np.array([[c[0], c[1], c[2] * zs + 60, 260.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.5, lit=0, zs=1.0)
                gb = ramp(ta, 663.2, 664.4)
                R.line(self.L_border, RED, 3.4, gb, 2.4, depth=False); R.line(self.L_10, (1.0, 0.86, 0.6), 2.6, gb, 1.8, to=ramp(ta, 663.6, 665.6), dash=350.0, depth=False)
                head("END OF APRIL 1978", pulse(ta, C_MAP + 0.4, C_CLEAR - 0.4), "AT NIGHT, THE SHELL ON A TRAILER")
                o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", pulse(ta, C_MAP + 0.6, C_CLEAR - 0.4), 130, -60, 28)
                mid = cam.px(pz(self.l_south[60], 300)); a = pulse(ta, 659.0, C_CLEAR - 0.4)
                if mid: o.text((mid[0] + 24, mid[1] - 16), "30 KM SOUTH", "InterDisplay-Bold.otf", 36, AMBER, a, "l", 1.0)
                o.tag(pz(self.spot), "A FOREST CLEARING", pulse(ta, 661.6, C_CLEAR - 0.4), -150, -40, 28, sub="exact spot not known · shown 10 km from the border")
                o.tag(pz(self.bp), "THE BORDER", pulse(ta, 663.6, C_CLEAR - 0.4), 150, 50, 28, RED, sub="only 10 km away")
                o.note("Terrain: Mapzen terrain tiles · line shows direction, not the road taken · the first test site is not documented precisely", pulse(ta, C_MAP + 0.6, C_CLEAR - 0.5))
            else:
                R.line(self.L_border, RED, 3.0, 1.0, 2.2, depth=False)
                R.line(self.L_way, RED, 3.0, ramp(ta, 743.6, 744.2), 2.0, to=ramp(ta, 743.8, 745.4), dash=2500.0, depth=False)
                R.line(self.L_lpz, AMBER, 4.0, 1.0, 2.2, to=ramp(ta, 737.6, 741.6), depth=False)
                head("FOR TAFFETA THEY GO FURTHER", pulse(ta, C_MAP2 + 0.4, 748.6), "TO LEIPZIG" if ta > 738.6 else None)
                o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", pulse(ta, C_MAP2 + 0.5, C_CHECK - 0.4), -120, 20, 26)
                o.tag(pz((LEIPZIG[0], LEIPZIG[1], 120.0)), "LEIPZIG", pulse(ta, 739.0, C_CHECK - 0.4), 120, -60, 32, AMBER, sub="160 km north (as told)" if ta > 740.2 else None)
                o.tag(pz(self.bp), "THE BORDER", pulse(ta, 743.8, C_CHECK - 0.4), 150, 30, 26, RED, sub="the one they are trying to reach")
                low("MUCH FURTHER THAN THE BORDER THEY WANT TO CROSS", pulse(ta, 743.9, 748.7, 0.3, 0.4), TEXT, 30, 985)
                item(0, "“WE'RE A SAILING CLUB”", pulse(ta, 748.9, C_CHECK - 0.4), TEXT, 110); item(1, "“WE NEED CLOTH FOR SAILS”", pulse(ta, 750.2, C_CHECK - 0.4), TEXT, 110)
                o.note("Straight-line distance Pößneck–Leipzig is about %d km; “160 km” is the figure given in the narration" % round(self.d_lpz), pulse(ta, 739.5, C_CHECK - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehnenbilder
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=0.0 if ta < C_CLEAR or ta >= C_TEST else 1.0)
        burn = pulse(ta, 669.0, 675.6, 0.4, 0.6) * (0.85 + 0.15 * math.sin(ta * 23)); qb = pulse(ta, 678.6, 686.9, 0.8, 0.3) * (0.85 + 0.15 * math.sin(ta * 21))
        fire = 0.8 + 0.2 * math.sin(ta * 17)
        R.lights = [((0.3, -0.9, 1.7), 5.5, (1.5, 1.15, 0.75)), ((OX["clear"] - 9, 0, 3.0), 60.0, tuple(2.0 * burn * c for c in (1.0, 0.56, 0.22))),
                    ((OX["quarry"], 6, 4.0), 60.0, tuple(2.0 * qb * c for c in (1.0, 0.56, 0.22))),
                    ((OX["oven"], -1.6, 0.8), 7.0, tuple(1.6 * fire * c for c in (1.0, 0.5, 0.2))) if ta > 706 and ta < 719.6 else ((OX["test"], -3, 4.0), 14.0, (1.1, 0.95, 0.75)) if ta >= C_TEST else ((OX["env"], -20, 20), 70.0, (0.9, 0.82, 0.7))]
        if ta >= C_CHECK: R.lights[0] = ((OX["check"], -1.5, 2.5), 8.0, (1.4, 1.2, 0.95))
        R.hide = 12.0 if C_CLEAR <= ta < C_TEST else 0.0
        R.begin(cam, fog=0.004 if d < 20 else 0.0022, sky=0.5 if ta < C_CLEAR or ta >= C_TEST else 1.0)
        R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
        if ta < C_ENV:                                                               # ---- Naehmaschine
            R.draw(self.sew, glow=G(641.9, 645.2, 0.3)); R.draw(self.cloth)
            run_ = 1.0
            Mw = np.eye(4); a = ta * 9.0; Mw[1, 1], Mw[1, 2], Mw[2, 1], Mw[2, 2] = math.cos(a), -math.sin(a), math.sin(a), math.cos(a); Mw[:3, 3] = (0.40, 0.0, 0.93)
            R.draw(self.wheel, Mw)
            Mn = np.eye(4); Mn[:3, 3] = (-0.25, 0.0, 0.775 + 0.035 * (1 + math.sin(ta * 27.0))); R.draw(self.needle, Mn)
            Mp = np.eye(4); b = 0.14 * math.sin(ta * 9.0); Mp[0, 0], Mp[0, 2], Mp[2, 0], Mp[2, 2] = math.cos(b), math.sin(b), -math.sin(b), math.cos(b); Mp[:3, 3] = (0.0, 0.0, 0.14)
            R.draw(self.pedal, Mp, glow=G(645.3, 646.8, 0.5))
            head("BACK IN PÖSSNECK", pulse(ta, A0 + 0.3, C_ENV - 0.4), "GÜNTER SEWS")
            for i, (tt, s) in enumerate(((642.2, "A 40-YEAR-OLD SEWING MACHINE"), (645.3, "WITH A FOOT PEDAL"), (646.7, "AT NIGHT, WHEN THE NEIGHBOURS ARE ASLEEP"), (649.2, "FOR TWO WEEKS"))):
                item(i, s, pulse(ta, tt, C_ENV - 0.4), AMBER if i == 3 else TEXT, 200)
            o.note("Sewing machine: generic model of an old treadle machine", pulse(ta, A0 + 1, C_ENV - 0.5))
        elif ta < C_MAP:                                                             # ---- die Huelle entsteht
            M = np.diag([SC, SC, SC, 1.0]); M[0, 3] = OX["env"]; M[2, 3] = mo.MOUTH_Z * (1 - SC) - 2.4
            n = int(self.en * ramp(ta, C_ENV - 0.6, 654.6)) // 6 * 6
            R.draw(self.penv, M, count=n, emis=0.6)
            head("STRIP AFTER STRIP", pulse(ta, C_ENV + 0.4, C_MAP - 0.4), "END OF APRIL: THE SHELL IS FINISHED" if ta > 653.0 else None)
            o.note("First balloon: shape and colour assumed", pulse(ta, C_ENV + 0.5, C_MAP - 0.5))
        elif ta < C_QUARRY:                                                          # ---- Lichtung: wie ein nasses Zelt
            R.draw(self.ground); R.draw(self.trees)
            puff = 0.07 + 0.10 * pulse(ta, 669.2, 673.4, 1.4, 1.6) * (0.8 + 0.2 * math.sin(ta * 2.2))
            c = OX["clear"]; M = np.zeros((4, 4)); M[3, 3] = 1
            M[0, 2] = SC; M[1, 1] = SC; M[2, 0] = -puff * SC; M[0, 3] = c - 12.0; M[2, 3] = 9.5 * puff * SC + 0.25       # Achse z -> x, flach am Boden
            R.draw(self.penv, M, emis=0.25 + 0.8 * burn)
            Mp = np.eye(4); Mp[0, 3] = c - 11.0; R.draw(self.platform, Mp)
            if burn > 0.02:
                Mf = np.zeros((4, 4)); Mf[3, 3] = 1; Mf[0, 2] = 0.7; Mf[1, 1] = 1; Mf[2, 0] = -1; Mf[0, 3] = c - 11.0 - 1.6; Mf[2, 3] = 1.9
                R.draw(self.flame, Mf, emis=3.0 * burn, lit=0)
            head("A FOREST CLEARING", pulse(ta, C_CLEAR + 0.4, 670.6), "THEY SPREAD THE FABRIC OUT" if ta < 669.0 else "THEY LIGHT THE BURNER")
            head("IT JUST LIES THERE", pulse(ta, 670.9, C_QUARRY - 0.4), "LIKE A WET TENT" if ta > 672.8 else None)
            o.note("Symbolic scene · figures left out", pulse(ta, C_CLEAR + 0.6, C_QUARRY - 0.5))
        elif ta < C_TEST:                                                            # ---- Steinbruch
            R.draw(self.ground); R.draw(self.trees); q = OX["quarry"]
            flee = ramp(ta, 686.8, 688.4); torn = ramp(ta, 690.4, 692.4)
            if torn <= 0:
                hgt = SC * (1 - 0.93 * flee); M = np.diag([SC, 0.22 * SC, hgt, 1.0]); M[0, 3] = q; M[1, 3] = 12.5 - 20 * flee; M[2, 3] = mo.MOUTH_Z * (1 - hgt) - 1.5 * (1 - flee)
                R.draw(self.penv, M, emis=0.25 + 0.7 * qb)
                Mp = np.eye(4); Mp[0, 3] = q; Mp[1, 3] = 12.5; R.draw(self.platform, Mp, alpha=1.0 if flee < 0.5 else 0.999 * (1 - flee) * 2 + 0.0005)
                if qb > 0.02:
                    Mf = np.eye(4); Mf[0, 3] = q; Mf[1, 3] = 12.5; Mf[2, 2] = 0.5; Mf[2, 3] = 1.2; R.draw(self.flame, Mf, emis=3.0 * qb, lit=0)
            else:
                for sgn, (c0, c1) in ((-1, (0, self.en // 2)), (1, (self.en // 2, self.en))):
                    M = np.diag([SC, SC, 0.06 * SC, 1.0]); M[0, 3] = q + sgn * 3.5 * torn; M[1, 3] = -22.0; M[2, 3] = 0.1
                    if sgn < 0: R.draw(self.penv, M, count=c1 // 6 * 6)
                    else:
                        M2 = M.copy(); M2[0, 0] *= -1; M2[0, 3] = q + 3.5 * torn; R.draw(self.penv, M2, count=c1 // 2 // 6 * 6 if False else self.en // 2 // 6 * 6)
                R.line(self.tear, RED, 2.6, torn, 2.2, depth=False)
            sh = pulse(ta, 683.1, 687.2, 0.5, 0.5)
            if sh > 0: R.draw(self.shadow, alpha=min(0.999, sh), glow=(0.8 * sh, 0.10 * sh, 0.07 * sh))
            head("ONE MORE TRY: A QUARRY", pulse(ta, C_QUARRY + 0.4, 682.6), "HANGING DOWN A ROCK FACE, MAYBE IT FILLS BETTER" if ta > 678.9 else None, TEXT, 46)
            head("A SHADOW AT THE EDGE OF THE TREES", pulse(ta, 683.2, 689.4), "THEY GRAB EVERYTHING AND RACE OFF" if ta > 686.8 else None, RED, 44)
            head("ON THE WAY", pulse(ta, 689.6, 694.0), "THE BALLOON SLIDES OFF THE TRAILER AND TEARS APART" if ta > 690.4 else None, TEXT, 46)
            head("WAS ANYONE REALLY THERE?", pulse(ta, 694.2, C_TEST - 0.4), "THEY NEVER FIND OUT" if ta < 697.3 else "FROM NOW ON THEY CAN'T BE SURE NOBODY SAW THEM", TEXT, 46)
            o.note("Symbolic scene: quarry, rock face and figure are generic models", pulse(ta, C_QUARRY + 0.6, C_TEST - 0.5))
        elif ta < C_CHECK:                                                           # ---- Stoff, Ofen, Proben
            oven = 708.2 <= ta < 719.0
            three = ramp(ta, 721.6, 723.4)
            R.draw(self.oven)
            R.draw(self.sw[0], glow=G(704.2, 707.9, 0.3))
            if three > 0:
                R.draw(self.sw[1], alpha=min(0.9999, three) if three < 1 else 1.0, glow=G(726.9, 729.3, 0.4))
                R.draw(self.sw[2], alpha=min(0.9999, three) if three < 1 else 1.0, glow=G(729.6, C_MAP2, 0.45))
            D = []
            for i in range(3):
                if i > 0 and three <= 0: continue
                u = (self.dph[i] + ta * 0.45) % 1.0; z = 0.5 + 3.4 * u
                if i > 0: z = np.minimum(z, 1.5 - 0.0 * u); sx = 1.0 + 1.6 * np.clip((0.5 + 3.4 * u - 1.2) / 2.5, 0, 1)        # dichter Stoff: Luft staut sich darunter
                else: sx = 1.0
                xy = self.dxy[i] * (np.array([1.0, 1.0]) * (sx if np.isscalar(sx) else sx[:, None]))
                k = 0.03 * np.sin(np.pi * u) ** 0.5 * (three if i > 0 else 1.0)
                D.append(np.stack([self.sw_x[i] + xy[:, 0] * 0.9, xy[:, 1] * 0.9, z, k, np.full(120, 1.0), np.full(120, 0.72), np.full(120, 0.36)], 1))
            R.draw(R.instances(self.dots, np.concatenate(D)), emis=0.35, lit=0)
            if oven:
                for k in range(3):
                    u = ((ta - 708.6) * 0.5 + k / 3.0) % 1.0
                    M = np.eye(4); M[:3, 3] = (mix(OX["oven"] - 1.7, OX["oven"], u), mix(-1.5, -0.55, u), 0.3 + 0.9 * math.sin(math.pi * u) * 0.6 + 0.4 * u)
                    R.draw(self.piece, M, alpha=0.999 * min(1.0, 4 * (1 - u), 6 * u) + 0.0005)
            head("THE PROBLEM WAS THE FABRIC", pulse(ta, C_TEST + 0.3, 708.1), "TOO POROUS · THE HOT AIR GOES STRAIGHT THROUGH" if ta > 704.2 else None, TEXT, 46)
            head("MONTHS OF WAGES: GONE", pulse(ta, 708.4, 717.6), "PETER BURNS WHAT'S LEFT IN HIS FURNACE" if ta > 711.3 else None, TEXT, 46)
            low("PIECE BY PIECE · IT TAKES WEEKS", pulse(ta, 714.1, 717.6, 0.3, 0.4))
            head("THEY START OVER", pulse(ta, 718.2, C_MAP2 - 0.4), "THIS TIME THEY TEST FIRST" if ta > 719.6 else None, TEXT, 46)
            item(0, "WHICH FABRIC HOLDS THE AIR AND STANDS THE HEAT?", pulse(ta, 722.0, 726.8), TEXT, 176)
            q1 = cam.px((self.sw_x[1], 0, 2.1)); q2 = cam.px((self.sw_x[2], 0, 2.1)); q0 = cam.px((self.sw_x[0], 0, 2.1))
            if q0: o.text((q0[0], q0[1] - 40), "THE FIRST FABRIC", "Inter-Bold.otf", 20, TEXT_DIM, pulse(ta, 722.4, C_MAP2 - 0.4) * three, "m", 2.0)
            if q1:
                a = pulse(ta, 726.9, C_MAP2 - 0.4); o.text((q1[0], q1[1] - 62), "UMBRELLA FABRIC", "Inter-Bold.otf", 22, TEXT, a, "m", 2.0)
                o.text((q1[0], q1[1] - 34), "best" if ta < 729.4 else "best · too expensive", "Inter-Medium.otf", 17, TEXT_DIM, a, "m", 0.5)
            if q2:
                a = pulse(ta, 730.4, C_MAP2 - 0.4); o.text((q2[0], q2[1] - 62), "TAFFETA", "Inter-Bold.otf", 24, AMBER, a, "m", 2.0)
                o.text((q2[0], q2[1] - 34), "thin, tight, synthetic", "Inter-Medium.otf", 17, TEXT_DIM, a * ramp(ta, 733.0, 733.6), "m", 0.5)
            o.note("Symbolic test rig · fabric colours assumed", pulse(ta, C_TEST + 0.6, C_MAP2 - 0.5))
        else:                                                                        # ---- Scheck
            R.draw(self.check); R.draw(self.sign, emis=1.0 + 2.5 * pulse(ta, 754.6, A1, 0.4, 0.2), alpha=0.999 * ramp(ta, 753.6, 754.6) + 0.0005)
            head("THEY PAY PART OF IT BY CHEQUE", pulse(ta, C_CHECK + 0.4, A1), "WITH THEIR NAME ON IT" if ta > 754.4 else None, TEXT, 46)
            low("HOLD ON TO THAT", pulse(ta, 756.0, A1 + 1, 0.3, 0.3), RED, 34)
            o.note("Cheque: generic model", pulse(ta, C_CHECK + 0.6, A1 - 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Erster())
