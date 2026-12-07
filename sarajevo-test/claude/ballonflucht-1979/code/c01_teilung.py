"""Kapitel 1 (1:08-4:36): 1945, vier Zonen, Berlin, zwei Staaten, Abwanderung, 1953, Mauerbau, die lange Grenze.
Zeiten im Code sind Sekunden der Aufnahme (ta); die Szene beginnt bei A0."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, LL, ribbon

A0 = 68.2
H = 7000.0                                   # Dicke der Kartenplatten
COL = dict(us=(0.20, 0.42, 0.74), uk=(0.16, 0.52, 0.50), fr=(0.44, 0.36, 0.72), su=(0.66, 0.23, 0.19))
GREY, WESTC, RESTC = (0.27, 0.30, 0.35), (0.17, 0.39, 0.62), (0.085, 0.115, 0.17)
WARM = (1.0, 0.80, 0.50)
G0 = (-175e3, 35e3)                          # Bildmitte Deutschland

RUINS = [(13.40, 52.52), (9.99, 53.55), (6.96, 50.94), (13.74, 51.05), (7.01, 51.46), (7.47, 51.51), (8.68, 50.11), (11.08, 49.45),
         (11.58, 48.14), (9.18, 48.78), (9.73, 52.37), (9.48, 51.31), (8.80, 53.08), (11.63, 52.13), (12.37, 51.34), (9.93, 49.79),
         (8.70, 48.89), (6.77, 51.23), (8.47, 49.49), (10.13, 54.32), (12.92, 50.83)]
EAST = [(13.45, 52.52), (12.37, 51.34), (11.97, 51.48), (11.63, 52.13), (13.74, 51.05), (14.99, 51.15), (11.59, 50.93), (12.08, 50.88),
        (12.33, 51.62), (12.00, 51.36), (12.10, 54.09), (12.92, 50.83), (12.56, 52.41), (14.33, 51.76), (11.03, 50.98), (13.06, 52.40),
        (12.34, 52.60), (14.82, 51.29), (13.08, 54.31), (11.41, 53.63), (12.50, 50.72), (12.24, 51.84), (11.55, 51.53), (10.79, 51.50),
        (14.55, 52.34), (11.47, 53.89), (11.33, 50.98)]
TANKS = [0, 1, 2, 3, 4, 5, 6, 7]             # Berlin, Leipzig, Halle, Magdeburg, Dresden, Goerlitz, Jena, Gera
WESTCITY = [(9.99, 53.55), (9.73, 52.37), (9.48, 51.31), (8.68, 50.11), (11.08, 49.45), (6.96, 50.94), (7.47, 51.51), (9.18, 48.78), (11.58, 48.14), (8.80, 53.08)]
CORRIDOR = [(9.99, 53.55), (9.73, 52.37), (8.68, 50.11)]           # die drei Luftkorridore: Hamburg, Hannover, Frankfurt
BERLIN, WBERLIN, MOSCOW = (13.40, 52.52), (13.30, 52.50), (37.62, 55.75)
# gemeldete Zuzuege aus der SBZ/DDR je Jahr (Notaufnahmeverfahren), 1961 bis 13. August
YEARS = [(1949, 129245), (1950, 197788), (1951, 165648), (1952, 182393), (1953, 331390), (1954, 184198), (1955, 252870),
         (1956, 279189), (1957, 261622), (1958, 204092), (1959, 143917), (1960, 199188), (1961, 155402)]

def tank():
    g = Geo(); c = (0.30, 0.35, 0.27)
    g.box((-0.5, -0.27, 0.0), (0.5, -0.13, 0.16), (0.16, 0.18, 0.16)); g.box((-0.5, 0.13, 0.0), (0.5, 0.27, 0.16), (0.16, 0.18, 0.16))
    g.box((-0.46, -0.22, 0.08), (0.46, 0.22, 0.24), c)
    g.revolve([(0.17, 0.24), (0.15, 0.36), (0.05, 0.38)], 10, tuple(x * 1.1 for x in c), cap=True)
    g.box((0.10, -0.025, 0.28), (0.78, 0.025, 0.33), tuple(x * 0.9 for x in c))
    return g

def train(n=5):
    g = Geo()
    for i in range(n + 1):
        x0 = -i * 1.12
        if i == 0:
            g.box((x0 - 1.0, -0.17, 0.05), (x0, 0.17, 0.34), (0.10, 0.11, 0.13)); g.box((x0 - 0.95, -0.14, 0.34), (x0 - 0.62, 0.14, 0.46), (0.08, 0.09, 0.10))
            g.revolve([(0.045, 0.34), (0.06, 0.52)], 8, (0.08, 0.08, 0.09), center=(x0 - 0.2, 0, 0))
            g.box((x0 - 0.02, -0.05, 0.22), (x0 + 0.01, 0.05, 0.30), (1.0, 0.85, 0.5), 3.0)
        else:
            g.box((x0 - 1.0, -0.16, 0.05), (x0, 0.16, 0.36), (0.20, 0.27, 0.22))
            for k in range(6):
                for s in (-0.165, 0.165):
                    g.box((x0 - 0.92 + k * 0.15, min(s, s * 0.99), 0.21), (x0 - 0.83 + k * 0.15, max(s, s * 0.99) + 0.002 * np.sign(s), 0.30), (1.0, 0.82, 0.48), 2.2)
    return g

class Teilung:
    name, out, DUR = "c01-teilung", "probe-teilung.mp4", 276.4 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt()
        R.env.update(sunDir=(-0.45, -0.35, 0.82), sunCol=(0.78, 0.80, 0.86), skyCol=(0.36, 0.39, 0.46), gndCol=(0.10, 0.11, 0.14))
        C = w.countries(-150.0); self.rest = R.mesh(C["rest"])
        Z, gr = w.zones(0.0, H); self.zone = {k: R.mesh(g) for k, (g, r) in Z.items()}; self.zring = {k: R.lines(r) for k, (g, r) in Z.items()}
        B, self.mauer, inner = w.berlin(H, H + 900.0); self.sect = {k: R.mesh(g) for k, (g, r) in B.items()}; self.sring = {k: R.lines(r) for k, (g, r) in B.items()}
        self.grenze = gr[0]; self.gline = R.lines(gr[0] + np.array([0, 0, 250.0])); self.gwall = R.mesh(ribbon(gr[0])); self.gn = (len(gr[0]) - 1) * 6
        # Mauer: Ring um West-Berlin, beginnend mit dem Stueck zwischen Ost- und West-Berlin (laengster Lauf mit Kennung)
        n = len(self.mauer); best, i = (0, 0), 0
        ext = np.concatenate([inner, inner])
        while i < n:
            if ext[i] and not ext[i - 1]:
                j = i
                while ext[j]: j += 1
                if j - i > best[0]: best = (j - i, i)
                i = j
            else: i += 1
        k, i0 = best; ring = np.roll(self.mauer[:-1], -i0, 0); ring = np.concatenate([ring, ring[:1]]) + np.array([0, 0, 60.0])
        seg = np.linalg.norm(np.diff(ring, axis=0), axis=1); self.m_inner = float(seg[:k].sum() / seg.sum()); self.m_km = float(seg.sum() / 1000), float(seg[:k].sum() / 1000)
        self.mline = R.lines(ring); self.mwall = R.mesh(ribbon(ring)); self.mn = (len(ring) - 1) * 6; self.mk = k * 6
        print("Mauer: Ring %.0f km, davon zu Ost-Berlin %.0f km" % self.m_km, flush=True)
        self.dot = Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6)
        self.dots = R.mesh(self.dot, np.zeros((700, 7), np.float32)); self.marks = R.mesh(self.dot, np.zeros((80, 7), np.float32))
        self.tank = R.mesh(tank()); self.train = R.mesh(train())
        self.bar = R.mesh(Geo().box((-0.5, -0.5, 0), (0.5, 0.5, 1), (1, 1, 1)))
        P = lambda ll, z=H: np.array(LL(ll[0], ll[1], z))
        self.P = P; self.pb = P(BERLIN); self.pwb = P(WBERLIN); self.pm = P(MOSCOW, 0.0)
        self.moscow = R.lines(np.linspace(self.pm, P(BERLIN, H + 2000), 40))
        self.rail_a, self.rail_b = P((11.03, 50.98), H + 150), P((9.80, 50.97), H + 150); self.rail = R.lines(np.stack([self.rail_a, self.rail_b]))
        rng = np.random.default_rng(7); self.rng = rng
        E = np.array([P(c) for c in EAST]); Wc = np.array([P(c) for c in WESTCITY]); Co = np.array([P(c) for c in CORRIDOR])
        self.E, self.Ru = E, np.array([P(c) for c in RUINS])
        n = 240; ei = rng.integers(0, len(E), n); jit = lambda k, s: np.concatenate([rng.normal(0, s, (k, 2)), np.zeros((k, 1))], 1)
        s1 = E[ei] + jit(n, 14e3); d = np.linalg.norm(s1[:, None, :2] - Wc[None, :, :2], axis=2); near = np.argsort(d, 1)[:, :3]
        e1 = Wc[near[np.arange(n), rng.integers(0, 3, n)]] + jit(n, 12e3)
        self.f1 = (s1, e1, rng.uniform(0, 1, n), rng.uniform(0.10, 0.16, n), np.zeros(n))
        s2 = E[rng.integers(0, len(E), n)] + jit(n, 14e3); e2 = np.repeat(self.pwb[None], n, 0) + jit(n, 4e3)
        self.f2 = (s2, e2, rng.uniform(0, 1, n), rng.uniform(0.12, 0.18, n), np.zeros(n))
        m = 140; s3 = np.repeat(self.pwb[None], m, 0) + jit(m, 3e3); e3 = Co[rng.integers(0, 3, m)] + jit(m, 8e3)
        self.f3 = (s3, e3, rng.uniform(0, 1, m), rng.uniform(0.16, 0.22, m), np.full(m, 38e3))
        m = 160; e4 = Wc[rng.integers(0, len(Wc), m)] + jit(m, 25e3); s4 = np.stack([np.full(m, -1250e3), rng.uniform(-150e3, 420e3, m), np.full(m, H)], 1)
        self.f4 = (s4, e4, rng.uniform(0, 1, m), rng.uniform(0.20, 0.28, m), np.full(m, 110e3))
        self.bars = [(np.array([-470e3, -170e3 + 46e3 * i, 0.0]), yr, v) for i, (yr, v) in enumerate(YEARS)]
        self.zl = dict(us=P((10.9, 49.35), H), uk=P((8.7, 52.55), H), fr=P((7.45, 49.85), H), su=P((12.55, 51.55), H))

    def cam(self, ta):
        gx, gy = G0; bx, by = self.pb[:2]; W_ = (-300e3, -40e3); E_ = (-70e3, 165e3); tr = (self.rail_a + self.rail_b) / 2
        BV = (-170e3, 110e3, 90e3, 1380e3)
        K = [(68.2, (-40e3, 60e3, 0, 1020e3, 0, 87)), (73.0, (gx, gy, 0, 1320e3, -8, 64)), (80.2, (gx, gy, 0, 1300e3, 8, 57)),
             (87.4, (gx, gy, 0, 1260e3, -6, 54)), (91.0, (bx - 8e3, by, H, 120e3, 18, 50)), (95.4, (bx - 8e3, by, H, 100e3, 50, 46)),
             (98.4, (gx, gy, 0, 1320e3, 10, 60)), (104.0, (gx, gy, 0, 1300e3, 4, 58)), (107.5, (*W_, 0, 1040e3, 18, 52)), (119.2, (*W_, 0, 1000e3, 36, 49)),
             (123.0, (*E_, 0, 700e3, -24, 48)), (130.6, (*E_, 0, 670e3, -40, 46)), (132.6, (760e3, 330e3, 0, 2500e3, -6, 66)), (133.9, (760e3, 330e3, 0, 2550e3, -4, 66)),
             (137.2, (gx, gy, 0, 1320e3, 0, 62)), (148.7, (gx, gy, 0, 1260e3, -12, 56)), (157.2, (gx, gy, 0, 1240e3, 8, 57)),
             (160.2, (tr[0], tr[1], H, 190e3, -24, 30)), (164.6, (tr[0] - 20e3, tr[1], H, 170e3, 6, 27)),
             (168.2, (*BV, -90, 40)), (180.6, (BV[0], BV[1], BV[2], 1340e3, -82, 39)), (185.0, (gx, gy, 0, 1300e3, -30, 54)), (201.0, (gx, gy, 0, 1260e3, -12, 55)),
             (204.6, (*E_, 0, 720e3, -8, 52)), (216.6, (*E_, 0, 680e3, 12, 49)), (219.0, (*BV, -90, 40)), (237.6, (BV[0], BV[1], BV[2], 1320e3, -74, 41)),
             (240.4, (gx, gy, 0, 1320e3, -6, 62)), (249.4, (gx, gy, 0, 1280e3, 4, 60)), (253.4, (bx - 6e3, by - 2e3, H, 96e3, 12, 52)), (260.8, (bx - 6e3, by - 2e3, H, 84e3, 46, 44)),
             (264.4, (gx, gy, 0, 1340e3, 6, 62)), (273.6, (gx + 20e3, gy, 0, 1280e3, -8, 56)), (276.4, (-40e3, 40e3, 0, 560e3, -16, 34))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def flow(self, f, tt, dens, size, col, out):
        s, e, ph, sp, arc = f; n = int(len(s) * min(1.0, max(0.0, dens)))
        if n <= 0: return
        u = (ph[:n] + tt * sp[:n]) % 1.0
        p = s[:n] + (e[:n] - s[:n]) * u[:, None]; p[:, 2] += 900 + arc[:n] * 4 * u * (1 - u)
        k = np.sqrt(np.clip(np.sin(np.pi * u), 0, 1))
        out.append(np.concatenate([p, (size * k)[:, None], np.broadcast_to(np.array(col, np.float32), (n, 3))], 1))

    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); d = cam.dist; P = self.P
        R.hide = 0.0; R.lights = []
        R.begin(cam, sky=0.55)
        R.draw(self.rest, lit=0, tint=(*RESTC, 1))
        # ---- Zonen: Farbe und Anheben beim Nennen
        tz = dict(us=81.3, uk=82.9, fr=84.0, su=85.6)
        two = ramp(ta, 140.6, 142.6)                                          # zwei Staaten: die drei Westzonen werden eine Flaeche
        gw = pulse(ta, 106.0, 119.6, 0.8, 0.8); ge = pulse(ta, 119.6, 133.6, 0.8, 0.8)
        for k in ("su", "uk", "us", "fr"):
            u = ramp(ta, tz[k], tz[k] + 0.9); lift = 9000.0 * pulse(ta, tz[k], tz[k] + 1.9, 0.5, 0.9)
            c = np.array(GREY) * (1 - u) + np.array(COL[k]) * u
            if k != "su": c = c * (1 - two) + np.array(WESTC) * two
            g = (gw if k != "su" else ge) * 0.10
            if k != "su" and ge > 0: c = c * (1 - 0.45 * ge)
            if k == "su" and gw > 0: c = c * (1 - 0.45 * gw)
            M = np.eye(4); M[2, 3] = lift
            R.draw(self.zone[k], M, tint=(*c, 1), glow=(g, g * 0.8, g * 0.6))
            a = 0.55 * (1 - two if k != "su" else 1.0) * ramp(ta, 80.4, 81.2)
            R.line(self.zring[k], (0.04, 0.05, 0.08), 1.6, a, 1.0, lift=lift + 120)
        # ---- Berlin: vier Sektoren
        tb = dict(us=91.9, uk=92.4, fr=92.9, su=91.9)
        if d < 700e3 or True:
            for k in ("su", "us", "uk", "fr"):
                u = ramp(ta, tb[k], tb[k] + 0.6) if k != "su" else 1.0
                c0 = np.array(GREY) * (1 - ramp(ta, tz["su"], tz["su"] + 0.9)) + np.array(COL["su"]) * ramp(ta, tz["su"], tz["su"] + 0.9)
                c = c0 * (1 - u) + np.array(COL[k]) * u if k != 'su' else c0 * (1 + 0.22 * ramp(ta, 88.0, 90.0))
                if k != "su": c = c * (1 - two) + np.array(WESTC) * two
                M = np.eye(4); M[2, 3] = 9000.0 * pulse(ta, tz["su"], tz["su"] + 1.9, 0.5, 0.9) + (1500.0 * pulse(ta, tb[k], tb[k] + 1.2, 0.3, 0.6) if k != "su" else 0)
                R.draw(self.sect[k], M, tint=(*c, 1))
                R.line(self.sring[k], (0.04, 0.05, 0.08), 1.4, 0.6 * ramp(ta, 91.8, 92.4) * (1.0 if d < 400e3 else 0.0), 1.0, lift=60)
        # ---- innerdeutsche Grenze
        gr = ramp(ta, 141.0, 143.0); shut = ramp(ta, 266.9, 274.0)
        if gr > 0:
            opn = pulse(ta, 157.0, 165.5, 0.6, 0.8)
            R.line(self.gline, (1.0, 0.86, 0.80), 2.6, gr * (1 - 0.5 * ramp(ta, 262, 266)), 1.0, dash=7000.0, depth=False)
        if shut > 0:
            R.line(self.gline, RED, 4.5, 1.0, 2.6, to=shut, depth=False)
            M = np.eye(4); M[2, 2] = 16000.0 * ramp(ta, 267.5, 275.0); M[2, 3] = H * (1 - M[2, 2])
            R.draw(self.gwall, M, alpha=0.5, emis=1.3, lit=0, tint=(1.0, 0.30, 0.24, 1), count=int(self.gn * shut) // 6 * 6)
        # ---- Moskau
        a = pulse(ta, 131.0, 135.6, 0.3, 1.2)
        if a > 0: R.line(self.moscow, RED, 3.4, a, 2.4, to=ramp(ta, 131.2, 133.2), depth=False)
        # ---- Zug (schematisch)
        a = pulse(ta, 158.0, 166.0, 0.8, 0.8)
        if a > 0:
            R.line(self.rail, (0.75, 0.70, 0.60), 2.2, 0.7 * a, 1.0)
            u = mix(0.12, 0.92, (ta - 158.0) / 8.0); p = self.rail_a + (self.rail_b - self.rail_a) * u; s = 6500.0 * a
            M = np.diag([-s, -s, s, 1.0]); M[:3, 3] = p
            R.draw(self.train, M, emis=1.4)
        # ---- Panzer 1953
        tk = ramp(ta, 210.4, 213.4); a = pulse(ta, 210.4, 218.4, 0.5, 1.0)
        if a > 0:
            for i in TANKS:
                c = self.E[i]; ang = 0.5 + i * 0.9; off = (60e3 * (1 - tk) + 15e3)
                p = c + np.array([math.cos(ang) * off, math.sin(ang) * off, 0]); s = 36e3 * a
                ca, sa = -math.cos(ang), -math.sin(ang)
                M = np.eye(4); M[:3, 0] = (ca * s, sa * s, 0); M[:3, 1] = (-sa * s, ca * s, 0); M[2, 2] = s; M[:3, 3] = p
                R.draw(self.tank, M)
        # ---- Saeulen: Zuzuege je Jahr
        def bar_t(i):
            if i == 0: return 168.6
            if i == 1: return 173.6
            if i < 4: return 217.2 + 0.5 * (i - 2)
            if i == 4: return 218.4
            return 221.6 + 0.42 * (i - 5)
        bv = pulse(ta, 167.2, 183.6, 0.8, 1.2) + pulse(ta, 216.8, 239.0, 0.8, 1.2); self.bartop = []
        if bv > 0:
            for i, (p, yr, v) in enumerate(self.bars):
                u = ramp(ta, bar_t(i), bar_t(i) + 1.3)
                if u <= 0: continue
                hot = pulse(ta, bar_t(i), bar_t(i) + 3.5, 0.2, 1.5) if i in (0, 1, 4) else 0.0
                h = v / 331390.0 * 290e3 * u * bv; c = mix(np.array((0.90, 0.80, 0.60)), np.array((1.0, 0.62, 0.20)), hot)
                M = np.diag([34e3, 34e3, max(h, 1.0), 1.0]); M[:3, 3] = p
                R.draw(self.bar, M, tint=(*c, 1), emis=0.0, glow=tuple((0.10 + 0.22 * hot) * x for x in (1.0, 0.72, 0.36)))
                self.bartop.append((i, p + np.array([0, 0, h]), u))
        # ---- Mauer in Berlin
        w1 = ramp(ta, 254.4, 258.0); w2 = ramp(ta, 258.4, 260.6); wv = 1 - ramp(ta, 262.0, 264.0) * 0.0
        if w1 > 0:
            to = self.m_inner * w1 + (1 - self.m_inner) * w2
            R.line(self.mline, (0.92, 0.92, 0.95) if w2 <= 0 else RED, 2.2 + 1.8 * w2, 1.0, 1.4 + 1.2 * w2, to=to, dash=0.0 if w2 > 0 else 350.0, depth=False)
            if w2 > 0:
                M = np.eye(4); M[2, 2] = 2200.0 * ramp(ta, 258.4, 259.6); M[2, 3] = (H + 960.0) * (1 - M[2, 2])
                R.draw(self.mwall, M, alpha=0.9, emis=0.5, lit=0, tint=(0.80, 0.80, 0.84, 1), count=int(self.mk + (self.mn - self.mk) * w2) // 6 * 6)
        # ---- Lichtpunkte: Truemmer, Hilfe, Abwanderung, Aufstand
        dots, marks = [], []
        sz = 2900.0 * (d / 1100e3) ** 0.85
        ru = pulse(ta, 76.2, 80.8, 0.5, 0.9)
        if ru > 0:
            fl = 0.75 + 0.25 * np.sin(ta * 9 + np.arange(len(self.Ru)) * 2.1)
            marks.append(np.concatenate([self.Ru + np.array([0, 0, 600.0]), (5200.0 * ru * fl)[:, None], np.broadcast_to(np.array((1.0, 0.45, 0.16), np.float32), (len(self.Ru), 3))], 1))
        up = pulse(ta, 204.8, 215.6, 1.6, 2.4)
        if up > 0:
            n = len(self.E); on = np.clip((ta - 204.8) * 9.0 - np.arange(n), 0, 1); fl = 0.8 + 0.2 * np.sin(ta * 7 + np.arange(n) * 1.7)
            marks.append(np.concatenate([self.E + np.array([0, 0, 600.0]), (6800.0 * up * on * fl)[:, None], np.broadcast_to(np.array((1.0, 0.70, 0.22), np.float32), (n, 3))], 1))
        self.flow(self.f4, ta, pulse(ta, 115.3, 120.4, 1.0, 1.0), sz * 1.1, (1.0, 0.78, 0.30), dots)
        self.flow(self.f1, ta, pulse(ta, 158.5, 204.0, 3.0, 3.0) * (0.45 + 0.55 * ramp(ta, 172.0, 176.0)), sz, WARM, dots)
        late = pulse(ta, 201.0, 251.5, 3.0, 1.6) * (1 - 0.75 * pulse(ta, 210.0, 216.5, 0.8, 0.8))
        self.flow(self.f2, ta, late * (0.45 + 0.25 * ramp(ta, 221.5, 226.0)), sz, WARM, dots)
        self.flow(self.f3, ta, late * 0.8, sz, WARM, dots)
        if marks: R.draw(R.instances(self.marks, np.concatenate(marks)), emis=1.1, lit=0)
        if dots: R.draw(R.instances(self.dots, np.concatenate(dots)), emis=0.45, lit=0)

        # =========================== Schrift
        o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=56):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=176, x=X + 2):
            o.text((x, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def at(p, s, a, size=24, col=TEXT, sub=None, dy=0):
            q = cam.px(p)
            if q is None or a <= 0: return
            o.text((q[0], q[1] - size * 0.6 + dy), s, "Inter-Bold.otf", size, col, a, "m", 4.0)
            if sub: o.text((q[0], q[1] + size * 0.75 + dy), sub, "Inter-Medium.otf", size * 0.66, TEXT_DIM, a, "m", 1.0)
        # Jahr oben rechts
        yr = None
        if ta < 133.9: yr = "1945"
        elif ta < 140.2: yr = str(1945 + int(round(4 * ramp(ta, 134.2, 139.6))))
        elif ta < 173.0: yr = "1949"
        elif ta < 180.8: yr = "1950"
        elif 201.2 <= ta < 221.3: yr = "1953"
        elif 221.3 <= ta < 261.0: yr = str(int(round(mix(1953, 1961, ramp(ta, 221.4, 225.4))))) if ta < 226 else "1961"
        ya = pulse(ta, 68.6, 276.0, 0.6, 0.6) * (0.0 if yr is None else 1.0) * min(1.0, abs(ta - 180.8) / 0.5, abs(ta - 201.2) / 0.5)
        if yr: o.text((W - 96, 78), yr, "InterDisplay-Bold.otf", 76, AMBER if yr in ("1953",) and ta < 221 else TEXT, ya, "r", 2.0)
        # 1945
        head("THE WAR IS OVER", pulse(ta, 69.6, 76.2), "GERMANY STARTED IT · GERMANY LOST IT" if ta > 73.0 else None)
        head("A COUNTRY IN RUINS", pulse(ta, 76.5, 80.3))
        head("FOUR WINNERS", pulse(ta, 80.5, 87.5), "FOUR OCCUPATION ZONES")
        names = dict(us="AMERICAN", uk="BRITISH", fr="FRENCH", su="SOVIET")
        for k in names:
            a = pulse(ta, tz[k] + 0.2, 87.6) + pulse(ta, 97.0, 104.2) * 0.9
            at(self.zl[k] + np.array([0, 0, 9000.0 * pulse(ta, tz[k], tz[k] + 1.9, 0.5, 0.9)]), names[k], a, 25, sub="ZONE")
        head("BERLIN", pulse(ta, 87.7, 93.6), "DEEP INSIDE THE SOVIET ZONE" if ta > 89.5 else "THE CAPITAL")
        if 91.7 < ta < 97:
            a = pulse(ta, 92.0, 96.4, 0.4, 0.6)
            for k, off in (("us", (-2e3, -11e3)), ("uk", (-13e3, 1e3)), ("fr", (-6e3, 12e3)), ("su", (14e3, 3e3))):
                at(self.pb + np.array([off[0], off[1], 900.0]), names[k], a * (1.0 if ta > tb[k] else 0.0), 19)
        o.text((W / 2, 900), "“THIS IS ONLY TEMPORARY”", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 93.9, 97.0), "m", 2.0)
        head("THEY AGREE ON ONE THING", pulse(ta, 97.2, 104.0), "HITLER HAD TO GO" if ta > 100.4 else None)
        # West / Ost
        head("THE WEST", pulse(ta, 106.2, 119.4), "A GERMANY LIKE THEIR OWN COUNTRIES", (140, 190, 255))
        for i, (tt, s) in enumerate(((109.8, "FREE ELECTIONS"), (111.0, "SEVERAL PARTIES"), (112.3, "PRIVATE SHOPS AND COMPANIES"), (115.5, "AMERICAN MONEY TO REBUILD"))):
            item(i, s, pulse(ta, tt, 119.4), AMBER if i == 3 else TEXT, 196)
        head("THE EAST", pulse(ta, 119.8, 133.7), "A GERMANY BUILT LIKE THE SOVIET UNION", (255, 130, 110))
        for i, (tt, s) in enumerate(((123.1, "ONE PARTY DECIDES EVERYTHING"), (125.9, "FACTORIES"), (126.6, "FARMS"), (127.3, "SHOPS"), (128.3, "→ ALL GO TO THE STATE"))):
            item(i, s, pulse(ta, tt, 133.7), RED if i == 4 else TEXT, 196)
        o.tag(self.pm, "MOSCOW", pulse(ta, 131.2, 135.2), -90, -70, 30, RED, sub="where the big decisions are made")
        head("FOUR YEARS OF ARGUMENT", pulse(ta, 134.0, 140.4), "THEN THEY GIVE UP" if ta > 136.7 else None)
        head("TWO GERMAN STATES", pulse(ta, 140.7, 157.2), None)
        a = pulse(ta, 142.9, 157.3)
        at(P((8.1, 50.3), H), "WEST GERMANY", a, 30, sub="Federal Republic of Germany")
        dem = pulse(ta, 149.2, 152.5, 0.3, 0.5)
        at(P((12.9, 51.5), H), "EAST GERMANY", pulse(ta, 144.0, 157.3), 30, sub=None)
        q = cam.px(P((12.9, 51.5), H)); a = pulse(ta, 145.6, 157.3)
        if q and a > 0:
            parts = [("German ", TEXT_DIM), ("Democratic", tuple(int(mix(TEXT_DIM[i], AMBER[i], dem)) for i in range(3))), (" Republic", TEXT_DIM)]
            f = font("Inter-Medium.otf", 20); wd = sum(f.getlength(s) for s, _ in parts) / QS; x = q[0] - wd / 2
            for s, c in parts:
                o.text((x, q[1] + 24), s, "Inter-Medium.otf", 20, c, a, "l", 0.0); x += f.getlength(s) / QS
        o.text((W / 2, 900), "THE ONLY DEMOCRATIC THING IS THE NAME", "Inter-Bold.otf", 32, TEXT, pulse(ta, 149.4, 152.6), "m", 3.0)
        o.text((W / 2, 900), "PEOPLE VOTE · THE RESULT IS SETTLED BEFORE THEY DO", "Inter-Bold.otf", 32, TEXT, pulse(ta, 152.8, 157.3), "m", 3.0)
        head("THE BORDER IS STILL OPEN", pulse(ta, 157.6, 164.5), "GET ON A TRAIN AND GO" if ta > 161.0 else None)
        # Zahlen
        head("EAST → WEST", pulse(ta, 165.0, 180.7), "PEOPLE MOVING, PER YEAR")
        head("1953: 331,000 LEAVE", pulse(ta, 217.4, 221.3), None, AMBER)
        head("2.7 MILLION", pulse(ta, 222.6, 237.6), "LEFT BETWEEN 1949 AND 1961", TEXT, 72)
        for i, top, u in getattr(self, "bartop", []):
            p, yr_, v = self.bars[i]; qb = cam.px(p + np.array([30e3, 0, 0])); qt = cam.px(top)
            lab = {0: "129,000", 1: "ALMOST 200,000", 4: "331,000"}.get(i)
            if qb: o.text((qb[0], qb[1] + 8), str(yr_) if (i in (0, 1, 4) and ta < 225) or (ta >= 225 and i % 2 == 0) else "", "Inter-Bold.otf", 20, TEXT_DIM, u * bv, "m", 0.5)
            if qt and lab: o.text((qt[0], qt[1] - 44), lab, "Inter-Bold.otf", 27, AMBER, u * bv * pulse(ta, bar_t(i) + 0.4, {0: 173.4, 1: 180.7, 4: 225.6}[i], 0.4, 0.5), "m", 1.0)
        item(0, "EVERY SINGLE YEAR:", pulse(ta, 176.6, 180.7), TEXT_DIM, 196)
        item(1, "A WHOLE CITY'S WORTH OF PEOPLE", pulse(ta, 178.3, 180.7), TEXT, 196)
        # Gruende
        head("WHY?", pulse(ta, 180.9, 201.0), None)
        for i, (tt, s) in enumerate(((181.6, "FARMS TAKEN FROM FARMERS"), (185.0, "WORKSHOPS TAKEN FROM CRAFTSMEN"), (187.5, "FAITH OR OPINION CAN MEAN TROUBLE"), (191.3, "NOT ENOUGH FOOD IN THE SHOPS"))):
            item(i, s, pulse(ta, tt, 201.0), TEXT, 176)
        a = pulse(ta, 194.5, 201.0); o.text((X + 2, 176 + 42 * 4 + 24), "ACROSS THE BORDER", "Inter-SemiBold.otf", 21, (140, 190, 255), a, "l", 3.0)
        for i, (tt, s) in enumerate(((197.9, "FULL SHELVES"), (199.4, "RISING WAGES"))):
            item(i, s, pulse(ta, tt, 201.0), (190, 220, 255), 176 + 42 * 4 + 62)
        # 1953
        head("PEOPLE HAVE HAD ENOUGH", pulse(ta, 201.6, 210.4), "PROTESTS IN HUNDREDS OF TOWNS" if ta > 205.2 else None)
        o.text((W / 2, 900), "THEY WANT FREE ELECTIONS", "Inter-Bold.otf", 34, AMBER, pulse(ta, 208.4, 210.6), "m", 3.0)
        head("THE ANSWER: SOVIET TANKS", pulse(ta, 210.7, 217.1), "THE UPRISING IS CRUSHED" if ta > 213.2 else None, RED)
        # 1961
        a = pulse(ta, 225.9, 233.6)
        if a > 0:
            for i in range(6):
                cx, cy = W - 96 - 300 + 60 * i - 15, 250; c = AMBER if i == 0 else (120, 132, 152)
                o.dot((cx, cy - 34), 11, c, a); o.plate((cx - 15, cy - 20, cx + 15, cy + 30), a, c, c, 12)
            o.text((W - 96, 300), "ROUGHLY 1 IN 6", "Inter-Bold.otf", 30, TEXT, a, "r", 3.0)
        o.text((W - 96, 346), "MOSTLY THE YOUNG", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 228.2, 233.6), "r", 3.0)
        o.text((W - 96, 378), "DOCTORS · TEACHERS · ENGINEERS", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 230.6, 233.6), "r", 3.0)
        o.text((W - 96, 222), "NEAR THE END:", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 233.9, 237.7), "r", 3.0)
        o.text((W - 96, 256), "CLOSE TO 1,000 PEOPLE A DAY", "Inter-Bold.otf", 32, AMBER, pulse(ta, 233.9, 237.7), "r", 3.0)
        head("TWO OPTIONS", pulse(ta, 238.2, 249.3), "FOR A STATE PEOPLE ARE RUNNING AWAY FROM")
        item(0, "1   BECOME A PLACE THEY WANT TO STAY", pulse(ta, 240.6, 249.3), TEXT, 196)
        item(1, "2   LOCK THEM IN", pulse(ta, 244.8, 249.3), RED, 196)
        head("13 AUGUST 1961", pulse(ta, 249.7, 260.8), "EAST GERMANY SHUTS THE DOOR IN BERLIN" if ta > 251.6 else "THE NIGHT OF")
        o.text((W / 2, 930), "BARBED WIRE THROUGH THE MIDDLE OF THE CITY", "Inter-Bold.otf", 30, TEXT, pulse(ta, 254.6, 258.3), "m", 3.0)
        o.text((W / 2, 930), "THE BERLIN WALL", "InterDisplay-Bold.otf", 48, RED, pulse(ta, 258.5, 261.2), "m", 3.0)
        a = pulse(ta, 252.6, 261.0)
        at(self.pb + np.array([-11e3, -3e3, 900.0]), "WEST BERLIN", a, 22); at(self.pb + np.array([13e3, 2e3, 900.0]), "EAST BERLIN", a, 22)
        head("THE REAL BORDER", pulse(ta, 264.4, 276.4, 0.5, 0.1), "ALMOST 1,400 KM" if ta > 266.9 else "IS FAR LONGER", RED)
        o.tag(self.grenze[0] + np.array([0, 15e3, 0]), "BALTIC SEA", pulse(ta, 269.4, 276.4, 0.4, 0.1), 110, -70, 26)
        o.tag(self.grenze[-1] + np.array([-25e3, -40e3, 0]), "BAVARIA", pulse(ta, 272.6, 276.4, 0.4, 0.1), -110, 70, 26)
        # Quellenzeilen
        o.note("Zones drawn from today's state borders (Natural Earth); south-west zone line approximate · lands east of the Oder–Neisse line not shown", pulse(ta, 80.6, 87.4) + pulse(ta, 97.2, 133.0))
        o.note("Sectors drawn from today's Berlin districts (Geoportal Berlin)", pulse(ta, 88.5, 96.6) + pulse(ta, 252.0, 261.0))
        o.note("Train schematic · border line from today's state borders", pulse(ta, 158.0, 164.6))
        o.note("Registered arrivals from East Germany per year (West German emergency reception procedure); 1961 up to 13 August", pulse(ta, 168.0, 180.6) + pulse(ta, 217.4, 237.6))
        o.note("Selected centres of the June 1953 uprising · after 1952 most people leave through Berlin", pulse(ta, 203.0, 217.0))
        fade = 1.0
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

if __name__ == "__main__":
    run(Teilung())
