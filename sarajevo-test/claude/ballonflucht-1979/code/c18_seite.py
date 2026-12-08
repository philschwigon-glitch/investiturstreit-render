"""Auf welcher Seite? (23:57-26:09 der Aufnahme), Fassung 3 (Rueckmeldung 5): die acht auf der Lichtung am Landeplatz, die Maenner
gehen los (Gehzyklus); was auf dem Spiel steht (Grenze mit Suchscheinwerfern UND Suchtrupps zu Fuss, die Huelle in den Baeumen,
die Muetter mit den Kindern; Karte beider Staaten ohne Lichter); Hinweise als Nahszenen (kleine Felder, Typenschild,
Polizeiwagen – die Strassenszene 1517,5-1538,8 ist unveraendert); die Karte zieht zurueck (18 km, 28 Minuten, klare Rangfolge);
die acht liegen sich in den Armen.
Kein Flimmern mehr: gleitender Ursprung (f_gemein.begin), Gehzyklen statt vier Haltungen, Lichtung statt schrumpfender Baeume.
Texte: nur Benennungen. Uebergaenge: Ueberblendungen (f_gemein.blende). Wald, Felder, Hof, Strasse, Wagen und Figuren sind
allgemeine Modelle (keine Portraets, kein bestimmtes Fabrikat) und im Bild so gekennzeichnet."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I
import zeit as Z
import f_gemein as F
from f_gemein import AM, RD, NAILA, LOB

A0, A1 = 1437.5, 1569.0
C_HIDE, C_EAST, C_BACK, C_KIDS, C_WEST, C_FIELD, C_SMALL, C_BIG, C_GOOD = 1445.5, 1449.6, 1459.8, 1466.4, 1473.8, 1485.8, 1492.0, 1496.0, 1500.6
C_FARM, C_ROAD, C_RUN, C_MAP, C_JOY = 1503.3, 1517.5, 1538.8, 1550.1, 1565.4
CUTS = (C_HIDE, (C_EAST, 0.35), (C_BACK, 0.35), C_KIDS, (C_WEST, 0.4), (C_FIELD, 0.4), C_SMALL, C_BIG, C_GOOD, (C_FARM, 0.35), (C_ROAD, 0.35), (C_MAP, 0.4), (C_JOY, 0.4))   # Ueberblendungen (C_RUN bleibt ein harter Schnitt wie bisher)
T_GO, T_IN, T_HUG = 1447.4, 1567.0, 1568.0                              # die Maenner gehen los; sie sind zurueck; Umarmung
BLUE = (150, 195, 255)

class Seite:
    name, out, DUR = "c18-seite", "probe-seite.mp4", A1 - A0

    def __init__(self):
        self.co, self.um = co, um = F.welt(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(91)
        self.zl = zl = F.Ziel(R, w, co); self.Z = zl.Z; self.zh = zl.zh; self.L = float(np.hypot(*self.Z)); self.dirv = self.Z / self.L
        s = np.linspace(0, self.L, 200); xs, ys = self.dirv[0] * s, self.dirv[1] * s; self.L_track = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.nh = float(w.height(NAILA[0], NAILA[1])[0]); self.lobh = float(w.height(LOB[0], LOB[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((24, 7), np.float32))
        B = w.border(); i0 = int(np.argmin(np.hypot(B[:, 0] - self.dirv[0] * 8900, B[:, 1] - self.dirv[1] * 8900))); self.bx = B[i0]
        self.lamps = [B[i0 + k * 30 + 11] for k in range(-9, 10) if 0 <= i0 + k * 30 + 11 < len(B)]; self.cone = [R.mesh(g) for g in F.kegel()]
        self.trupps = F.Trupps(R, np.asarray(B, float), i0)
        # ---- Landeplatz: Frauen und Kinder kauern bei den Bueschen, die beiden Maenner; lokale Koordinaten um den Landeplatz
        g = Geo(); k = Geo()
        I.put(g, I.cast("petra", kneel=True, reach=((0.30, 0.14, 0.70), (0.30, -0.10, 0.58)), lean=0.25, nod=0.4), 6.6, -2.2, 0, -1.0); I.put(k, I.cast("baby", sit=True, seat=0.0, legs_fwd=0.28, reach=((0.16, 0.10, 0.46), (0.16, -0.10, 0.46)), nod=0.2), 6.90, -2.50, 0.40, 2.14)
        I.put(g, I.cast("doris", kneel=True, reach=((0.36, 0.32, 0.72), (0.30, -0.10, 0.60)), lean=0.3, nod=0.2, turn=-0.6), 7.5, -3.3, 0, -1.4); I.put(k, I.cast("sohn", kneel=True, arms=((0.8, 1.7), (0.8, 1.7)), lean=0.4, nod=0.5), 7.05, -2.95, 0, -0.9)
        I.put(k, I.cast("frank", kneel=True, arms=((0.5, 0.6), (1.2, 0.5)), lean=0.2, turn=0.7), 5.6, -3.6, 0, -0.5); I.put(k, I.cast("andreas", sit=True, seat=0.0, reach=((0.36, 0.12, 0.40), (0.36, -0.12, 0.40)), lean=0.3, nod=0.3), 6.3, -4.3, 0, -1.2)
        self.women, self.kids = R.mesh(g), R.mesh(k); self.camp = [(6.6, -2.2), (7.5, -3.3), (7.05, -2.95), (5.6, -3.6), (6.3, -4.3)]
        g = Geo(); I.put(g, I.cast("guenter", sit=True, seat=0.0, reach=((0.50, 0.10, 0.20), (0.46, -0.12, 0.26)), lean=0.45, nod=0.5), 3.6, -4.9, 0, 0.5); self.guenter0 = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", kneel=True, reach=(I.lokal((3.55, -4.78, 0.80), 4.5, -5.35, 0, 2.6), (0.28, -0.14, 0.62)), lean=0.2, nod=0.3), 4.5, -5.35, 0, 2.6); self.peter0 = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", turn=1.0, arms=((0.25, 0.3), (0.5, 0.5))), 4.4, -5.6, 0, -0.32); I.put(g, I.cast("guenter", turn=0.8, step=0.15), 2.9, -4.9, 0, -0.32); self.men_up = R.mesh(g)
        self.geh = {k_: F.Geher(R, k_, "walk") for k_ in ("peter", "guenter")}; self.lauf = {k_: F.Geher(R, k_, "jog") for k_ in ("peter", "guenter")}
        g, _ = F.acht(0.0, wer=("doris", "frank", "andreas", "petra", "sohn", "baby")); self.wait = R.mesh(g); g, _ = F.acht(1.0); self.hug = R.mesh(g)
        self.go = {k_: F.gang(R, k_, lean=0.22, nod=-0.05) for k_ in ("peter", "guenter")}                    # alte Folgen: nur noch Feld/Hof/Strasse
        self.duck = {k_: R.mesh(I.cast(k_, kneel=True, arms=((1.0, 0.6), (0.5, 0.8)), lean=0.3, turn=t_)) for k_, t_ in (("peter", 0.15), ("guenter", -0.1))}
        self.plate_look = R.mesh(I.cast("peter", kneel=True, arms=((1.45, 0.3), (0.5, 0.6)), lean=0.25, nod=0.1)); self.guard = R.mesh(I.cast("guenter", arms=((0.3, 0.5), (0.2, 0.3)), turn=1.1, step=0.2))
        # ---- Buehnen (allgemeine Modelle): Feldflur, Grossfeld, Hof, Strasse
        base = lambda: Geo().quads([[(-9000, -9000, -0.02), (9000, -9000, -0.02), (9000, 9000, -0.02), (-9000, 9000, -0.02)]], (0.10, 0.135, 0.125))
        tg = F.tree_geo()
        g = base(); cols = [(0.20, 0.26, 0.16), (0.30, 0.29, 0.17), (0.15, 0.24, 0.17), (0.25, 0.22, 0.15), (0.34, 0.33, 0.21), (0.17, 0.21, 0.13)]; x = -620.0; edges = []
        while x < 620:
            wd = rng.uniform(22, 55); y = -420.0 + rng.uniform(0, 40)
            while y < 60:
                ln = rng.uniform(70, 170); y1 = min(y + ln, 62.0); c = np.array(cols[rng.integers(6)]) * rng.uniform(0.85, 1.12)
                g.quads([[(x + 0.8, y + 0.8, 0.0), (x + wd - 0.8, y + 0.8, 0.0), (x + wd - 0.8, y1 - 0.8, 0.0), (x + 0.8, y1 - 0.8, 0.0)]], c)
                edges.append(np.array([[x, y, 0.08], [x + wd, y, 0.08], [x + wd, y1, 0.08], [x, y1, 0.08], [x, y, 0.08]], np.float32)); y += ln
            x += wd
        self.fields = R.mesh(g); self.edges = R.lines(edges)
        inst = [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(-900, 900, 5200), 70 + 520 * rng.uniform(0, 1, 5200) ** 1.5)] + [F.tree_inst(rng, x_, y_, 0.0, 6, 11) for x_, y_ in zip(rng.uniform(-900, 900, 260), rng.uniform(-900, -440, 260))]
        self.f_trees = R.mesh(tg, np.array(inst, np.float32))
        def strip(x_):
            g_ = Geo(); g_.quads([[(x_ - 0.14, y_, 0.06), (x_ + 0.14, y_, 0.06), (x_ + 0.14, y_ + 2.2, 0.06), (x_ - 0.14, y_ + 2.2, 0.06)] for y_ in np.arange(-400, 400, 3.6)], (0.5, 0.08, 0.06)); return R.mesh(g_)
        self.line_a = strip(5.0); self.line_b = strip(-13.0)
        g = base(); g.quads([[(-7000, -7000, 0.0), (7000, -7000, 0.0), (7000, 7000, 0.0), (-7000, 7000, 0.0)]], (0.23, 0.25, 0.15)); self.big = R.mesh(g)
        self.furrow = R.lines([np.array([[-7000, y, 0.05], [7000, y, 0.05]], np.float32) for y in np.arange(-1500, 3000, 9.0)])
        g = Geo(); dk = (0.32, 0.12, 0.10); g.box((-2.0, -0.9, 0.55), (1.6, 0.9, 1.9), (0.58, 0.16, 0.13)); g.box((1.6, -0.8, 0.55), (2.6, 0.8, 1.35), dk); g.box((0.2, -0.85, 1.9), (1.5, 0.85, 2.9), (0.10, 0.14, 0.20)); g.box((0.1, -0.9, 2.9), (1.6, 0.9, 3.0), dk)
        for sx, r in ((-1.0, 0.85), (2.0, 0.5)):
            for sy in (-1, 1): I.add(g, I.wheel(r, 0.4), I.tr(sx, sy * 1.15, r))
        self.tractor = R.mesh(g)
        # Hof: Scheune, Wohnhaus, Haenger mit Typenschild (ohne lesbaren Namen)
        g = base(); g.quads([[(-30, -22, 0.0), (30, -22, 0.0), (30, 22, 0.0), (-30, 22, 0.0)]], (0.22, 0.21, 0.19))
        I.put(g, I.house(16.0, 10.0, 5.0, (0.36, 0.27, 0.19), (0.24, 0.15, 0.13), lit=()), -3.0, 11.0); I.put(g, I.house(9.0, 8.0, 5.6, lit=()), 17.0, 9.0)
        g.box((-6.0, 5.9, 0.0), (0.0, 6.0, 3.6), (0.26, 0.19, 0.13)); c = (0.22, 0.36, 0.26)
        g.box((-2.2, -1.0, 0.9), (2.2, 1.0, 1.05), (0.3, 0.3, 0.32)); g.box((-2.2, -1.0, 1.05), (2.2, -0.94, 1.9), c); g.box((-2.2, 0.94, 1.05), (2.2, 1.0, 1.9), c); g.box((-2.2, -1.0, 1.05), (-2.14, 1.0, 1.9), c); g.box((2.14, -1.0, 1.05), (2.2, 1.0, 1.9), c)
        I.limb(g, (2.2, 0, 0.95), (3.7, 0, 0.6), 0.04, 0.04, (0.3, 0.3, 0.32), 6)
        for sx in (-1.0, 1.0):
            for sy in (-1, 1): I.add(g, I.wheel(0.45, 0.2), I.tr(sx, sy * 1.12, 0.45))
        I.limb(g, (8.0, 4.5, 0), (8.0, 4.5, 4.6), 0.07, 0.05, (0.3, 0.31, 0.33), 6); g.sphere((8.0, 4.5, 4.7), 0.16, (1.0, 0.85, 0.55), 1.6, 8, 6)
        for _ in range(5): I.put(g, F.bush(rng, 1.1), rng.uniform(-22, -9), rng.uniform(-9, 3))
        self.farm = R.mesh(g)
        g = Geo(); g.box((-0.5, -1.02, 1.30), (0.5, -1.0, 1.62), (0.92, 0.88, 0.70), 0.5)
        for k_ in range(2): g.box((-0.38, -1.03, 1.50 - 0.12 * k_), (0.38 - 0.25 * k_, -1.025, 1.55 - 0.12 * k_), (0.15, 0.15, 0.17))
        self.plate = R.mesh(g)
        # Strasse
        g = base(); g.quads([[(-2500, -3.1, 0.0), (2500, -3.1, 0.0), (2500, 3.1, 0.0), (-2500, 3.1, 0.0)]], (0.19, 0.19, 0.21))
        for x_ in np.arange(-400, 900, 9.0): g.box((x_, -0.06, 0.0), (x_ + 4.0, 0.06, 0.012), (0.62, 0.62, 0.58))
        for x_ in np.arange(-300, 800, 25.0): g.box((x_ - 0.05, 3.9, 0), (x_ + 0.05, 4.0, 0.9), (0.75, 0.75, 0.72)); g.box((x_ - 0.06, 3.88, 0.6), (x_ + 0.06, 3.9, 0.85), (0.9, 0.2, 0.15), 0.4)
        for bx_, by_, s_ in ((11.6, -4.7, 1.0), (12.6, -5.5, 1.1), (13.4, -6.4, 0.9), (3.0, -6.6, 1.1), (-3.0, -5.4, 1.2), (19.0, -6.2, 1.3), (24.0, -5.5, 1.0)): I.put(g, F.bush(rng, s_), bx_, by_)
        self.road = R.mesh(g)
        inst = [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(-700, 1200, 4200), -(9.5 + 400 * rng.uniform(0, 1, 4200) ** 1.6))] + [F.tree_inst(rng, x_, y_, 0.0) for x_, y_ in zip(rng.uniform(140, 1200, 1500), 8 + 300 * rng.uniform(0, 1, 1500) ** 1.5)]
        self.r_trees = R.mesh(tg, np.array(inst, np.float32))
        g = I.car((0.88, 0.88, 0.84), people=2); gr = (0.14, 0.40, 0.25)
        g.box((-1.25, -0.795, 0.42), (0.75, 0.795, 0.84), gr); g.box((1.0, -0.76, 0.80), (2.02, 0.76, 0.875), gr); self.car = R.mesh(g)
        self.beacon = R.mesh(Geo().revolve([(0.09, 1.40), (0.09, 1.55), (0.0, 1.58)], 10, (0.25, 0.45, 1.0), 2.0, center=(-0.3, 0, 0))); self.beams = R.mesh(I.beams(34.0))
        self.officer = R.mesh(I.figur(1.80, coat=(0.20, 0.36, 0.26), legs=(0.16, 0.20, 0.17), hair=(0.85, 0.85, 0.80), arms=((0.9, 0.9), (0.2, 0.3))))
        self.off_geh = F.Geher(R, None, "walk", h=1.80, coat=(0.20, 0.36, 0.26), legs=(0.16, 0.20, 0.17), hair=(0.85, 0.85, 0.80))

    # ---------------------------------------------------------------------------------------- Wege
    def carx(self, ta):
        return 16.0 + 260.0 * (1 - ramp(ta, 1518.0, 1541.6)) ** 2.0

    def men_site(self, ta):
        """Die beiden Maenner am Landeplatz (lokal): Ort, Richtung, Weg."""
        u = ramp(ta, 1447.4, 1451.0) if ta < C_EAST else 1.0
        if C_BACK <= ta < C_KIDS: u = 1.0 + 0.5 * (ta - C_BACK) / (C_KIDS - C_BACK)
        s = 26.0 * u; a = -0.32
        return [(4.4 + s * math.cos(a) + dx, -5.6 + s * math.sin(a) + dy, a, s + ph) for dx, dy, ph in ((0, 0, 0.0), (-1.5, 0.7, 0.6))]

    def cam(self, ta):
        zx, zy = self.Z; zh = self.zh; az = math.degrees(math.atan2(self.dirv[0], self.dirv[1])); cx = self.carx(ta)
        K = [(A0, (zx - 2, zy - 1, zh + 9, 62, 24, 9)), (1443.0, (zx + 5.6, zy - 3.6, zh + 1.0, 12.5, 18, 9)), (C_HIDE, (zx + 5.4, zy - 3.8, zh + 1.0, 11.0, 6, 8)),
             (C_HIDE, (zx + 6.4, zy - 3.2, zh + 0.9, 9.0, -40, 10)), (C_EAST, (zx + 9.5, zy - 4.5, zh + 1.0, 15.0, -60, 12)),
             (C_EAST, (self.bx[0] + 2600, self.bx[1] + 300, 900, 5200, az + 62, 9)), (C_BACK, (self.bx[0] + 800, self.bx[1], 900, 4300, az + 80, 8)),
             (C_BACK, (zx + 24, zy - 11, zh + 5.5, 36, -72, 8)), (C_KIDS, (zx + 30, zy - 13, zh + 5.0, 32, -66, 9)),
             (C_KIDS, (zx + 6.5, zy - 3.1, zh + 0.75, 6.4, -30, 8)), (C_WEST, (zx + 6.5, zy - 3.1, zh + 0.75, 5.4, -52, 9)),
             (C_WEST, (-70000, 80000, 0, 760000, 0, 84)), (C_FIELD, (-60000, 70000, 0, 690000, 0, 86)),
             (C_FIELD, (-4, 0, 1.1, 21, 30, 9)), (C_SMALL, (0, 0, 1.1, 18, 14, 10)),
             (C_SMALL, (14, -40, 0, 70, 6, 24)), (C_BIG, (20, -110, 0, 330, 0, 36)),
             (C_BIG, (0, 40, 0, 120, 14, 12)), (C_GOOD, (0, 70, 0, 170, 4, 15)),
             (C_GOOD, (30, -120, 0, 340, -4, 38)), (C_FARM, (34, -110, 0, 300, -10, 34)),
             (C_FARM, (1.0, -1.0, 1.3, 19, 22, 11)), (1509.6, (0.1, -1.4, 1.35, 5.2, 4, 5)), (1512.6, (0.2, -1.4, 1.35, 5.6, -8, 6)), (C_ROAD, (2.0, -1.0, 1.4, 17, -34, 12)),
             (C_ROAD, (18, -3.4, 1.3, 16.5, 84, 7)), (1529.3, (17, -3.2, 1.2, 14.0, 80, 6)), (C_RUN, (15, -2.8, 1.2, 12.5, 74, 7)),
             (C_RUN, (13.0, -0.8, 1.1, 15, 18, 9)), (C_MAP, (13.2, -0.5, 1.2, 12, 4, 8)),
             (C_MAP, (zx, zy, zh, 4200, 4, 34)), (1556.6, (zx * 0.9, zy * 0.75, zh, 17000, 0, 40)), (1562.2, (zx * 0.6, zy * 0.55, zh, 46000, 0, 46)), (C_JOY, (-5000, 22000, 0, 150000, 0, 58)),
             (C_JOY, (zx + 6.4, zy - 4.0, zh + 1.1, 11.5, 150, 8)), (A1, (zx + 6.4, zy - 4.0, zh + 1.1, 9.5, 136, 9))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def beams_border(self, ta, cam):
        R = self.R
        for i, Lp in enumerate(self.lamps):
            a = i * 1.3 + ta * (0.35 + 0.05 * (i % 5)); tl = 0.75 + 0.45 * math.sin(a * 0.8 + i)
            dv = np.array([math.sin(tl) * math.cos(a), math.sin(tl) * math.sin(a), math.cos(tl)]); Mb = np.eye(4); ex = np.cross(dv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dv, ex)
            Mb[:3, 0], Mb[:3, 1], Mb[:3, 2], Mb[:3, 3] = ex, ey, dv, (Lp[0], Lp[1], Lp[2])
            for k, cm in enumerate(self.cone): R.draw(cm, Mb, alpha=(0.34, 0.20, 0.09)[k], lit=0, emis=1.0)
        R.draw(R.instances(self.mark, np.array([[Lp[0], Lp[1], Lp[2] + 10, 26.0, 1.0, 0.95, 0.8] for Lp in self.lamps], np.float32)), emis=2.0, lit=0)

    # ---------------------------------------------------------------------------------------- Bild
    def frame(self, t):
        R, co, um, zl = self.R, self.co, self.um, self.zl; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; zx, zy = self.Z; zh = self.zh
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=950):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.3, c + 0.3, 0.3, 0.3) for c in SOFT])
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.lights = []
        Lm = lambda x, y, z, a: zl.M @ I.place(x, y, z, a)
        site = ta < C_EAST or C_BACK <= ta < C_WEST or ta >= C_JOY

        if site:                                                                      # ---- Landeplatz im Wald
            joy = ta >= C_JOY
            R.hide = 9.0
            R.lights = [((zx + 5, zy - 7, zh + 4.5), 20.0, (0.50, 0.56, 0.75) if not joy else (1.0, 0.78, 0.5)), ((zx + 7, zy - 1, zh + 3.0), 9.0, (0.30, 0.34, 0.46)), ((zx + 34, zy - 16, zh + 4.0), 16.0, (0.45, 0.50, 0.68))]
            R.begin(cam, fog=0.9 / 2600.0)
            zl.ground(); zl.wrack(emis=0.42, glow=G(C_BACK + 0.2, 1462.6, 0.22))
            if joy:
                R.draw(self.joy, zl.M, glow=tuple(c * 0.12 for c in AM))
                u = ramp(ta, C_JOY - 0.2, C_JOY + 1.6)
                if u < 1:
                    for k_, (dx, dy) in (("peter", (0, 0)), ("guenter", (1.3, 0.4))):
                        s = 9.0 * (1 - u); R.draw(F.schritt(self.run[k_], 9.0 * u + dx, 2.2), Lm(6.0 + dx + s * 0.95, -5.4 + dy - s * 0.3, 0, math.pi - 0.3))
                else: R.draw(self.joy_men, zl.M)
                pass                                                     # Bild f-umarmung weggelassen (zeigt nicht die acht: sechs Personen, ein Maedchen)
                low("THEY RUN BACK INTO THE FOREST · SHOUTING IT TO THE OTHERS", P(C_JOY + 0.3, A1, 0.3, 0.3), AMBER, 28, 985)
            else:
                R.draw(self.women, zl.M, glow=G(1445.6, 1447.5, 0.4)); R.draw(self.kids, zl.M, glow=tuple(max(a_, b_) for a_, b_ in zip(G(1445.6, 1447.5, 0.4), G(1468.8, C_WEST, 0.45, RD))))
                if ta < 1447.4:
                    R.draw(self.guenter0, zl.M, glow=G(1439.6, 1442.4, 0.5, RD)); R.draw(self.peter0, zl.M)
                elif not (C_KIDS <= ta):
                    for k_, (u_, v_, a_, s_) in zip(("peter", "guenter"), self.men_site(ta)):
                        R.draw(F.schritt(self.go[k_], s_), Lm(u_, v_, float(zl.h(u_, v_)[0]) - zh, a_), glow=G(1447.7, C_EAST, 0.3))
                if ta < C_HIDE:
                    head("ALL EIGHT ARE ALIVE", P(A0 + 0.4, C_HIDE - 0.1), "GÜNTER HAS HURT HIS LEG · HE CAN STILL WALK" if ta > 1439.6 else None, TEXT, 48)
                    low("BUT WHICH SIDE ARE THEY ON?", P(1443.2, C_HIDE - 0.1, 0.3, 0.3), AMBER, 38)
                elif ta < C_EAST: low("THE WOMEN AND CHILDREN HIDE · THE TWO MEN SET OFF", P(C_HIDE + 0.2, C_EAST - 0.3), TEXT, 30)
                elif ta < C_KIDS: low("THE BALLOON IS HANGING IN THE TREES · RIGHT BEHIND THEM", P(C_BACK + 0.2, C_KIDS - 0.2), RED, 30)
                else:
                    o.picture("zelle", ta, C_KIDS + 0.2, 1470.4, "r", 560, 240, "PRISON FOR THE PARENTS")
                    low("AND THE CHILDREN GET TAKEN AWAY", P(1468.8, C_WEST - 0.3), RED, 32, 930); low("INTO A STATE HOME · OR TO ANOTHER FAMILY", P(1470.6, C_WEST - 0.3), TEXT, 26, 980)
            o.note("Forest, clearing and figures are generic models (positions assumed) – not portraits", P(A0 + 0.6, C_EAST - 0.4, 0.4, 0.4) if ta < C_EAST else P(C_BACK + 0.4, C_WEST - 0.4, 0.4, 0.4) if ta < C_WEST else P(C_JOY + 0.4, A1 - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_EAST <= ta < C_BACK:                                                     # ---- wenn das noch der Osten ist: die Grenze sucht
            R.begin(cam, fog=0.9 / 60000.0)
            co.ground(9000.0); um.draw(F.fern(13000.0), ta=ta, tint=0.0, outline=0.0, roads=0.5, lights=0.0); self.li.draw(22.0, ta)
            self.beams_border(ta, cam)
            head("IF THIS IS STILL THE EAST", P(1452.0, C_BACK - 0.3), "THE ALARM WENT OUT HALF AN HOUR AGO" if ta > 1453.8 else None, RED, 46)
            low("SOLDIERS ALONG THIS BORDER ARE LOOKING FOR A BALLOON", P(1456.5, C_BACK - 0.3), TEXT, 30)
            o.note("Position, number and reach of the searchlights are assumed", P(C_EAST + 0.5, C_BACK - 0.4, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_WEST <= ta < C_FIELD:                                                    # ---- wenn es der Westen ist: zwei Staaten, ein Volk
            R.begin(cam, sky=0.0)
            um.draw(cam, ta=ta, tint=1.0, roads=0.0, lights=0.6)
            gw = P(1476.8, 1480.6, 0.4, 1.0); gb = P(1480.5, C_FIELD, 0.5, 0.4)
            R.ctx.disable(__import__("moderngl").DEPTH_TEST)
            if gw > 0: R.draw(um.c["west"], lit=0, tint=(0.35, 0.60, 0.95, 1), alpha=0.45 * gw, depth_write=False)
            if gb > 0:
                for k_ in ("west", "ost"): R.draw(um.c[k_], lit=0, tint=(1.0, 0.70, 0.30, 1), alpha=0.30 * gb, depth_write=False)
            R.ctx.enable(__import__("moderngl").DEPTH_TEST); R.line(um.inner, RED, 3.2, 1.0, 2.2, depth=False)
            for p_, s_, c_ in (((-215000, -40000, 0), "WEST GERMANY", BLUE), ((85000, 175000, 0), "EAST GERMANY", (255, 170, 150))):
                q = cam.px(p_)
                if q: o.text((q[0], q[1]), s_, "Inter-Bold.otf", 26, c_, P(C_WEST + 0.4, C_FIELD - 0.3), "m", 4.0)
            head("IF THIS IS THE WEST", P(C_WEST + 0.2, C_FIELD - 0.3), "THEY'RE FREE" if ta > 1475.2 else None, AMBER, 48)
            low("WEST GERMANY DOESN'T SEND ANYBODY BACK", P(1476.8, 1480.4), TEXT, 30); low("THEY AREN'T FOREIGNERS · THEY'RE SIMPLY GERMANS", P(1480.5, 1484.0), TEXT, 30)
            low("CITIZENS FROM THE MOMENT THEY ARRIVE", P(1484.1, C_FIELD - 0.3), AMBER, 30)
            o.note("East / West Germany from today's state borders (Natural Earth) · Berlin shown separately", P(C_WEST + 0.5, C_FIELD - 0.4, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if ta >= C_MAP:                                                               # ---- die Karte zieht zurueck
            far = ramp(math.log10(d), 4.85, 5.45); zs = (1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)) * (1.0 - 0.999 * far)
            R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far)
            co.ground(d, 1.0); um.draw(cam, ta=ta, tint=0.3); self.li.draw(float(np.clip(d * 0.0022, 10.0, 110.0)), ta, a=1 - ramp(math.log10(d), 4.6, 4.9))
            R.line(self.L_track, AMBER, 3.2, P(1556.0, A1 + 1), 1.8, to=ramp(ta, 1556.4, 1561.0), dash=300.0, depth=False)
            R.draw(R.instances(self.mark, np.array([[zx, zy, zh * zs + 30, d / 110.0, 1.0, 0.85, 0.5], [0, 0, co.h0 * zs + 30, d / 160.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0, zs=1.0)
            um.labels(o, cam, 0.9, skip=("Naila",), big=("Pößneck",) if d > 30000 else ())
            if d < 40000: self.li.labels(o, cam, 0.8, zs)
            head("NOW THE MAP CAN FINALLY PULL BACK", P(C_MAP + 0.3, 1559.4), "THE RED LINE IS BEHIND THEM · BY SEVERAL KILOMETRES" if ta > 1553.0 else None, TEXT, 44)
            head("18 KM · 28 MINUTES", P(1559.6, C_JOY - 0.2), "AFTER A YEAR AND A HALF" if ta > 1562.9 else None, AMBER, 56)
            o.tag((zx, zy, (zh + 30) * zs), "WHERE THEY LANDED", P(C_MAP + 0.5, 1562.0), -150, 60, 26, AMBER)
            o.tag((NAILA[0], NAILA[1], (self.nh + 30) * zs), "NAILA", P(1556.8, C_JOY - 0.2), 130, 50, 30, BLUE, sub="a small town in Bavaria")
            o.tag((self.bx[0], self.bx[1], (self.bx[2] + 30) * zs), "THE BORDER", P(1553.0, 1562.0), 170, -40, 28, RED)
            o.tag((0, 0, (co.h0 + 30) * zs), "THE CLEARING", P(1557.6, 1563.0), -150, -40, 24)
            if far > 0.2:
                for p_, s_, c_ in (((-150000, -60000, 0), "WEST GERMANY", BLUE), ((60000, 120000, 0), "EAST GERMANY", (255, 170, 150))):
                    q = cam.px(p_)
                    if q: o.text((q[0], q[1]), s_, "Inter-Bold.otf", 24, c_, ramp(far, 0.2, 0.6) * P(1562.0, C_JOY - 0.2), "m", 4.0)
            o.note("Terrain: Mapzen terrain tiles · roads: today's map · track = straight line between launch and landing site · East / West from today's state borders", P(C_MAP + 0.5, C_JOY - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehnen: Feld, Hof, Strasse
        if ta < C_FARM:
            east = C_BIG <= ta < C_GOOD
            R.lights = [((-8.0 + 1.3 * (ta - C_FIELD) + 2, -6, 5.0), 18.0, (0.55, 0.62, 0.85))] if ta < C_SMALL else []
            R.begin(cam, fog=0.9 / (2200.0 if d < 100 else 5200.0))
            if east:
                R.draw(self.big); R.line(self.furrow, (0.13, 0.15, 0.09), 1.6, 0.9, 0.6, meters=True); R.draw(self.tractor, I.place(-14, 31, 0, 0.0)); R.draw(self.tractor, I.place(60, 148, 0, 0.0))
                head("IN THE EAST, FIELDS ARE ENORMOUS", P(C_BIG + 0.2, C_GOOD - 0.2), "THE FARMS BELONG TO THE STATE" if ta > 1498.2 else None, RED, 44)
            else:
                R.draw(self.fields); R.draw(self.f_trees)
                good = P(C_GOOD, C_FARM, 0.4, 0.3); R.line(self.edges, AMBER, 2.0, max(P(1493.8, C_BIG, 0.6, 0.2), good) * 0.9, 1.6, depth=False)
                x = -8.0 + 1.3 * (ta - C_FIELD) if ta < C_GOOD else 16.0 + 1.3 * (ta - C_GOOD)
                for k_, (dx, dy) in (("peter", (0, 0)), ("guenter", (-1.6, 0.9))):
                    R.draw(F.schritt(self.go[k_], x + dx * 0.4), I.place(x + dx, dy, 0, 0.0), glow=tuple(c * (0.25 if d > 40 else 0.0) for c in AM))
                if d > 40: R.draw(R.instances(self.mark, np.array([[x, 0.4, 3.2, d / 150.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
                if ta < C_SMALL:
                    fl = math.sin((ta - C_FIELD) * 2.4) > 0; a = P(1486.6, C_SMALL - 0.2)
                    R.draw(self.line_a, glow=tuple(c / 255 * 1.8 * a * (0.95 if fl else 0.08) for c in RED)); R.draw(self.line_b, glow=tuple(c / 255 * 1.8 * a * (0.08 if fl else 0.95) for c in RED))
                    low("WHICH SIDE OF THE LINE IS THIS FIELD ON?", P(1486.6, 1489.9), TEXT, 32); low("AND THEY CAN'T SEE THE LINE", P(1490.0, C_SMALL - 0.2, 0.3, 0.3), RED, 34)
                elif ta < C_BIG: head("THEY LOOK FOR CLUES", P(C_SMALL + 0.2, C_BIG - 0.2), "THE FIELDS HERE ARE SMALL" if ta > 1493.6 else None, TEXT, 44)
                else: head("SMALL FIELDS", P(C_GOOD + 0.2, C_FARM - 0.3), "THAT'S A GOOD SIGN", AMBER, 44)
            o.note("Generic model of fields and figures – not the real fields", P(C_FIELD + 0.5, C_FARM - 0.4, 0.4, 0.4))
        elif ta < C_ROAD:
            R.lights = [((8.0, 4.5, 4.4), 17.0, (0.9, 0.72, 0.46)), ((0.0, -3.5, 2.2), 7.0, (0.55, 0.55, 0.62))]
            R.begin(cam, fog=0.9 / 1500.0)
            R.draw(self.farm); R.draw(self.plate, glow=G(1506.4, 1513.6, 0.4))
            R.draw(self.plate_look, I.place(-0.75, -2.0, 0, math.pi / 2 + 0.3), glow=G(1506.4, 1509.6, 0.12)); R.draw(self.guard, I.place(1.9, -3.2, 0, -1.9))
            head("THEY COME TO A FARM", P(C_FARM + 0.3, 1509.6), "ON THE MACHINERY: A BRAND NAME THAT DOESN'T EXIST IN THE EAST" if ta > 1506.2 else None, TEXT, 44)
            low("ANOTHER GOOD SIGN", P(1509.9, 1512.2, 0.3, 0.3), AMBER, 36); low("BUT A SIGN ISN'T PROOF", P(1512.3, C_ROAD - 0.3), RED, 36, 930); low("A WRONG GUESS HERE COSTS THEM EVERYTHING", P(1514.0, C_ROAD - 0.3), TEXT, 26, 982)
            o.note("Generic farmyard, trailer and nameplate (the brand is not shown) · figures: generic models", P(C_FARM + 0.5, C_ROAD - 0.4, 0.4, 0.4))
        else:
            cx = self.carx(ta); seen = ramp(ta, 1529.3, 1531.6); run_ = ramp(ta, 1540.6, 1543.4)
            R.hide = 7.0 if ta < C_RUN else 0.0
            R.lights = [((cx - 9.0, 0, 1.4), 38.0, (1.5, 1.4, 1.1)), ((10, -4.5, 3.0), 9.0, (0.40, 0.45, 0.62)), ((cx + 1.0, -2.5, 3.0), 8.0, tuple(c * seen for c in (0.7, 0.72, 0.8)))]
            R.begin(cam, fog=0.9 / 1400.0)
            R.draw(self.road); R.draw(self.r_trees)
            Mc = I.place(cx, 0.9, 0, math.pi)
            R.draw(self.car, Mc, tint=(0.02, 0.02, 0.03, 0.9 * (1 - seen)), glow=G(1538.9, 1541.5, 0.22)); R.draw(self.beacon, Mc, emis=0.3 + 0.7 * seen, lit=0)
            if ta >= 1543.0: R.draw(self.officer, I.place(cx - 0.3, -0.75, 0, math.pi + 0.5))
            for k_, (x0, y0, x1, y1) in (("peter", (9.3, -5.3, 11.6, -1.2)), ("guenter", (10.5, -6.2, 12.5, -2.5))):
                if run_ <= 0: R.draw(self.duck[k_], I.place(x0, y0, 0, 0.35), glow=G(1520.9, 1526.2, 0.2))
                else:
                    x, y = mix(x0, x1, run_), mix(y0, y1, run_); m = self.run[k_] if run_ < 1 else [self.go[k_][0]]
                    R.draw(F.schritt(m, 6.0 * run_, 2.0), I.place(x, y, 0, math.atan2(y1 - y0, x1 - x0) if run_ < 1 else 0.25))
            R.draw(self.beams, Mc, alpha=0.11, lit=0)
            if ta < C_RUN:
                o.picture("f-scheinwerfer", ta, 1521.4, 1529.0, "l", 600, 250)
                head("ON THE ROAD: HEADLIGHTS", P(C_ROAD + 0.3, 1521.2), None, TEXT, 44)
                head("HIDE · OR STEP OUT?", P(1523.4, 1529.1), "IF IT'S THE WRONG CAR, IT'S OVER" if ta > 1526.4 else None, AMBER, 44)
                head("IT'S A POLICE CAR", P(1531.0, C_RUN - 0.1), "IN THE EAST, THE POLICE DRIVE CARS THAT ARE MADE IN THE EAST" if ta > 1533.0 else None, TEXT, 44)
            else:
                head("THIS ONE IS AN AUDI", P(C_RUN + 0.1, 1544.9), "THEY RUN OUT INTO THE ROAD" if ta > 1540.6 else None, AMBER, 48)
                o.text((W / 2, 880), "“ARE WE IN THE WEST?”", "InterDisplay-Bold.otf", 52, TEXT, P(1545.1, C_MAP - 0.3), "m", 2.0)
                o.text((W / 2, 956), "“OF COURSE. WHERE ELSE?”", "InterDisplay-Bold.otf", 52, AMBER, P(1548.0, C_MAP - 0.3), "m", 2.0)
            o.note("Generic models: road, figures and patrol car (not a model of the real car) · dialogue as narrated", P(C_ROAD + 0.5, C_MAP - 0.4, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Seite())
