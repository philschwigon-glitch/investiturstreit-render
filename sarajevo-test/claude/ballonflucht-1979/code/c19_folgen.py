"""Die Folgen (26:09-28:08 der Aufnahme), Fassung 2: Verhaftung vor dem Haus, Zellen; neue Regeln (Laden mit Gasflaschen und
Stoffballen, gesperrter Flugplatz), die Grenze ohne Ende, die leere Dachkammer; Zutraeger ueber die Grenze, das beobachtete
Wohnzimmer im Westen, Schweiz; die Toten als Lichter auf der ganzen Karte; Zelle und Zellenfenster (1 Fenster = 100 Menschen);
1989: Strasse voller Menschen, die Grenze oeffnet sich, ein Land, zurueck nach Poessneck; Schlusswort an der Lichtung.
Zahlen wie im Text: mind. 327 (innerdeutsche Grenze; Studie Forschungsverbund SED-Staat, FU Berlin 2017), mind. 140
(Berliner Mauer; ZZF Potsdam / Stiftung Berliner Mauer), ueber 200 (Ostsee, Grenzen anderer Ostblockstaaten), rund 200.000.
Alle Nahszenen sind allgemeine Modelle (keine echten Orte, keine Portraets); Lage der Lichter auf der Karte: Sinnbild."""
import math, sys, os
import numpy as np
import moderngl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from prep import proj
import modelle as mo
import innen as I
import orte
import c04_grenze
import f_gemein as F
from f_gemein import AM, RD, NAILA

A0, A1 = 1569.0, 1687.7
C_CELL, C_RULE, C_AIR, C_LOCK, C_SEW, C_INF, C_HOME, C_SWISS, C_EIGHT, C_NUM, C_PRIS, C_BLOCK = 1575.6, 1582.3, 1590.5, 1593.8, 1597.4, 1600.9, 1605.4, 1607.8, 1611.0, 1615.5, 1637.2, 1640.2
C_89, C_OPEN, C_ONE, C_PN, C_END = 1647.0, 1660.5, 1665.3, 1668.6, 1672.2
SOFT = (C_RULE, C_LOCK, C_INF, C_EIGHT, C_NUM, C_PRIS, C_89, C_OPEN, C_ONE, C_END)       # Ortswechsel: kurze Abblende; sonst harte Schnitte
BLUE = (150, 195, 255); SWISS = tuple(float(v) for v in proj(8.2, 46.8))

def haeuser(g, rng, xs, hmin=5.0, hmax=7.6, lit_p=0.3, y0=10.4):
    cols = [(0.56, 0.52, 0.44), (0.50, 0.50, 0.47), (0.60, 0.50, 0.40), (0.47, 0.50, 0.50), (0.60, 0.57, 0.46)]
    for x in xs:
        for sy in (-1, 1):
            lit = tuple((int(c), int(f)) for c in range(3) for f in range(2) if rng.uniform() < lit_p)
            I.put(g, I.house(rng.uniform(9.5, 12.5), 8.0, rng.uniform(hmin, hmax), tuple(np.array(cols[rng.integers(5)]) * rng.uniform(0.85, 1.05)), lit=lit), x + rng.uniform(-1, 1), sy * y0, 0, 0 if sy > 0 else math.pi)

def strasse(rng, xs, **kw):
    g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.10, 0.13, 0.13)); g.quads([[(-600, -3.4, 0.03), (600, -3.4, 0.03), (600, 3.4, 0.03), (-600, 3.4, 0.03)]], (0.21, 0.22, 0.24))
    for sy in (-1, 1): g.quads([[(-600, sy * 3.4, 0.05), (600, sy * 3.4, 0.05), (600, sy * 5.2, 0.05), (-600, sy * 5.2, 0.05)][::sy]], (0.30, 0.30, 0.31))
    haeuser(g, rng, xs, **kw); return g

def laterne(g, x, y):
    I.limb(g, (x, y, 0), (x, y, 5.2), 0.07, 0.05, (0.3, 0.31, 0.33), 6); g.sphere((x, y - 0.2 * np.sign(y), 5.3), 0.14, (1.0, 0.85, 0.55), 1.6, 8, 6)

class Folgen:
    name, out, DUR = "c19-folgen", "probe-folgen.mp4", A1 - A0

    def __init__(self):
        self.co, self.um = co, um = F.welt(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(19)
        alt = c04_grenze.Renderer; c04_grenze.Renderer = lambda: R
        try: self.gr = c04_grenze.Grenze()
        finally: c04_grenze.Renderer = alt
        self.zl = zl = F.Ziel(R, w, co, line=False); self.Z = zl.Z; self.zh = zl.zh; self.nh = float(w.height(NAILA[0], NAILA[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32)); self.many = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((7000, 7), np.float32))
        man = lambda **kw: I.figur(1.78, coat=(0.17, 0.18, 0.22), legs=(0.13, 0.13, 0.16), hair=(0.20, 0.17, 0.14), **kw)
        # ---- Verhaftung: Strasse bei Nacht (kein bestimmter Ort)
        g = strasse(rng, [k * 13.5 for k in range(-9, 12)], lit_p=0.12); laterne(g, 7.0, 4.2); laterne(g, -30.0, 4.2); laterne(g, 44.0, 4.2)
        I.put(g, I.car((0.10, 0.11, 0.13), people=1), 10.2, 2.3, 0, 0.0); self.town = R.mesh(g)
        g = Geo(); I.put(g, I.figur(1.76, coat=(0.74, 0.74, 0.70), legs=(0.20, 0.20, 0.24), hair=(0.26, 0.20, 0.14), arms=((0.5, 0.4), (0.5, 0.4)), step=0.6, nod=0.35, turn=0.5), 4.6, 4.4, 0.05, 0.12); self.brother = R.mesh(g); self.brother_head = (4.6, 4.4, 2.0)
        g = Geo(); I.put(g, man(arms=((0.2, 0.3), (1.0, 0.9)), step=0.6), 4.9, 5.0, 0.05, 0.12); I.put(g, man(arms=((1.0, 0.9), (0.2, 0.3)), step=-0.5, turn=-0.5), 4.4, 3.75, 0.05, 0.12); self.agents = R.mesh(g)
        # ---- Zellen
        g = Geo(); wall = (0.40, 0.41, 0.42)
        for k in range(2):
            x0 = k * 2.7; I.put(g, I.room(2.5, 3.3, 2.6, wall=wall, floor=(0.27, 0.26, 0.25), open_=("s", "e") if k else ("s",), pattern=None), x0, 0)
            g.box((x0 + 0.08, 0.7, 0.0), (x0 + 0.85, 2.7, 0.42), (0.30, 0.31, 0.34)); g.box((x0 + 0.08, 0.7, 0.42), (x0 + 0.85, 2.7, 0.50), (0.46, 0.45, 0.40))
            g.box((x0 + 0.95, 3.27, 1.75), (x0 + 1.55, 3.29, 2.2), (0.10, 0.14, 0.24), 0.5)
            for b in np.arange(x0 + 1.02, x0 + 1.55, 0.13): g.box((b, 3.24, 1.75), (b + 0.025, 3.27, 2.2), (0.12, 0.12, 0.13))
        g.box((2.5, 0, 0), (2.7, 3.3, 2.6), wall); self.cells = R.mesh(g)
        g = Geo(); I.put(g, I.figur(1.66, coat=(0.44, 0.45, 0.50), legs=(0.3, 0.3, 0.33), hair=(0.30, 0.22, 0.14), skirt=1, sit=True, seat=0.50, arms=((0.9, 1.2), (0.9, 1.2)), lean=0.5, nod=0.6), 0.62, 1.7, 0, 0.0)
        I.put(g, I.figur(1.78, coat=(0.44, 0.45, 0.50), legs=(0.3, 0.3, 0.33), hair=(0.18, 0.15, 0.12), sit=True, seat=0.50, arms=((1.0, 0.5), (1.0, 0.5)), lean=0.6, nod=0.5), 3.32, 1.5, 0, 0.0); self.inmates = R.mesh(g)
        # ---- Laden: Gasflaschen, Stoffballen, Verkaeuferin mit Buch, Kunde, ein Mann an der Tuer
        g = I.room(6.4, 4.6, 2.7, wall=(0.60, 0.58, 0.48), pattern=None, door=("w", 1.2)); g.box((1.2, 2.5, 0), (5.4, 3.1, 0.95), I.WOOD); g.box((1.15, 2.45, 0.95), (5.45, 3.15, 1.0), I.WOOD_L)
        for z in (0.5, 1.15, 1.8): g.box((0.4, 4.3, z), (6.0, 4.58, z + 0.04), I.WOOD_D)
        self.shop = R.mesh(g); g = Geo()
        for k in range(5): I.put(g, I.gas_bottle(1.0), 0.55 + k * 0.38, 3.75 + 0.18 * (k % 2), 0)
        self.bottles = R.mesh(g); g = Geo(); fc = [(0.70, 0.22, 0.18), (0.20, 0.36, 0.62), (0.86, 0.62, 0.18), (0.80, 0.78, 0.70), (0.22, 0.48, 0.34), (0.55, 0.24, 0.42)]
        for j, z in enumerate((1.19, 1.84)):
            for k in range(9): I.limb(g, (2.6 + k * 0.36, 4.50, z + 0.13), (2.6 + k * 0.36, 4.50 - 0.001, z + 0.13), 0.0, 0.0, fc[0]) if False else I.add(g, Geo().revolve([(0.0, 0.0), (0.13, 0.0), (0.13, 0.30), (0.0, 0.30)], 10, tuple(np.array(fc[(k + j * 2) % 6]) * rng.uniform(0.9, 1.1))), I.tr(2.75 + k * 0.34, 4.44, z + 0.13) @ I.ry(math.pi / 2) @ I.tr(0, 0, -0.15))
        I.put(g, I.cloth(1.5, 0.8, fc[1], 0.02, 3), 3.4, 2.8, 1.0); self.rolls = R.mesh(g)
        g = Geo(); I.put(g, I.book(open_=True), 2.0, 2.8, 1.0, 0.2); self.ledger = R.mesh(g)
        g = Geo(); I.put(g, I.figur(1.66, coat=(0.80, 0.80, 0.84), legs=(0.2, 0.2, 0.22), hair=(0.36, 0.26, 0.14), skirt=1, arms=((1.1, 0.7), (0.3, 0.3)), nod=0.4, lean=0.15), 2.05, 3.5, 0, -math.pi / 2)
        I.put(g, I.figur(1.74, coat=(0.40, 0.33, 0.24), legs=(0.2, 0.2, 0.22), hair=(0.3, 0.24, 0.16), arms=((1.2, 0.5), (0.2, 0.3)), turn=-0.2), 3.3, 1.9, 0, math.pi / 2); self.people = R.mesh(g)
        g = Geo(); I.put(g, man(arms=((0.3, 1.2), (0.3, 1.2)), turn=0.35), 0.75, 1.3, 0, 0.35); self.watcher = R.mesh(g)
        # ---- Flugplatz
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.16, 0.13)); g.quads([[(-900, 14, 0.02), (900, 14, 0.02), (900, 34, 0.02), (-900, 34, 0.02)]], (0.15, 0.20, 0.15))
        g.box((14, 40, 0), (34, 54, 5.5), (0.42, 0.44, 0.46)); g.box((15, 39.9, 0), (33, 40, 4.6), (0.20, 0.21, 0.24)); wh = (0.82, 0.82, 0.78)
        I.limb(g, (-3.4, 9, 1.0), (3.2, 9, 1.35), 0.22, 0.52, wh, 10); I.limb(g, (3.2, 9, 1.35), (4.3, 9, 1.3), 0.52, 0.2, wh, 10); g.box((1.4, 3.6, 1.82), (2.9, 14.4, 1.94), wh); g.box((-3.5, 7.4, 1.0), (-2.7, 10.6, 1.08), wh); g.box((-3.5, 8.95, 1.0), (-2.6, 9.05, 2.2), wh)
        for sy in (-1, 1): I.add(g, I.wheel(0.25, 0.12), I.tr(2.0, 9 + sy * 1.1, 0.25)); I.limb(g, (2.0, 9 + sy * 1.1, 0.25), (2.2, 9 + sy * 0.4, 1.0), 0.03, 0.03, (0.3, 0.3, 0.3), 5)
        for x in np.arange(-300, 301, 4.0): g.box((x - 0.05, -0.05, 0), (x + 0.05, 0.05, 1.5), (0.5, 0.52, 0.55))
        g.box((-1.2, -0.12, 1.1), (1.2, -0.08, 2.0), (0.86, 0.84, 0.78), 0.3); self.air = R.mesh(g)
        self.air_x = R.lines([np.array([[-1.0, -0.14, 1.2], [1.0, -0.14, 1.9]], np.float32), np.array([[-1.0, -0.14, 1.9], [1.0, -0.14, 1.2]], np.float32)])
        self.air_f = R.lines([np.array([[-300, 0, z], [300, 0, z]], np.float32) for z in (0.5, 1.0, 1.45)]); g = Geo(); I.put(g, man(arms=((1.3, 0.3), (0.2, 0.3)), step=0.3), 2.2, -0.8, 0, math.pi / 2 + 0.5); self.air_man = R.mesh(g)
        # ---- Dachkammer, Wohnzimmer im Westen (dieselben Kulissen wie zu Hause: Sinnbild)
        g, self.an2 = orte.dachkammer(); self.attic = R.mesh(g)
        g, self.an = orte.wohnzimmer(); fam, _ = orte.familie_am_tisch(self.an, ("peter", "doris", "frank", "andreas"))
        for f in fam.values(): I.add(g, f)
        self.living = R.mesh(g); g = Geo(); I.put(g, man(arms=((0.3, 1.2), (0.3, 1.2))), 6.7, 2.7, -0.3, math.pi + 0.15); self.spy = R.mesh(g)
        # ---- die acht (wie am Ende von c18)
        g = Geo()
        for key, x, y, a, kw in (("petra", 6.3, -2.4, -0.7, dict(arms=((1.0, 1.2), (1.0, 1.2)))), ("doris", 7.4, -3.4, -1.0, dict(arms=((0.9, 0.6), (0.2, 0.3)))), ("frank", 5.4, -3.3, -0.9, {}), ("andreas", 6.7, -4.3, -1.3, {}), ("sohn", 6.9, -2.95, -0.9, {}),
                                 ("peter", 8.2, -4.4, -1.6, dict(arms=((0.2, 0.3), (0.9, 0.5)))), ("guenter", 4.9, -4.6, -0.6, {})):
            I.put(g, I.cast(key, **kw), x, y, 0, a)
        I.put(g, I.cast("baby", sit=True, seat=0.0, arms=((1.2, 0.6), (1.2, 0.6))), 6.48, -2.55, 0.86, -0.7); self.eight = R.mesh(g)
        # ---- die Toten: Lichter auf der Karte (Lage sinnbildlich, Anzahl wie im Text)
        Lb = [np.asarray(l)[:, :2] for l in w.inner_border(0.0)]; seg = np.concatenate([np.concatenate([l[:-1], l[1:]], 1) for l in Lb]); ln = np.hypot(seg[:, 2] - seg[:, 0], seg[:, 3] - seg[:, 1])
        pick = rng.choice(len(seg), 327, p=ln / ln.sum()); u = rng.uniform(0, 1, (327, 1)); self.d1 = seg[pick, :2] * (1 - u) + seg[pick, 2:] * u + rng.normal(0, 5000, (327, 2))
        self.d1 = self.d1[np.argsort(-self.d1[:, 1])]; bx, by = proj(13.30, 52.50); a = rng.uniform(0, 6.28, 140); r = rng.uniform(12000, 24000, 140); self.d2 = np.stack([bx + r * np.cos(a), by + r * np.sin(a)], 1)
        lo = rng.uniform(10.9, 13.9, 130); la = np.where(lo < 12.4, rng.uniform(54.42, 54.95, 130), rng.uniform(54.72, 55.05, 130)); x, y = proj(lo, la); sea = np.stack([x, y], 1)
        cz = np.array([proj(*p) for p in ((12.15, 50.28), (12.55, 49.85), (13.0, 49.3), (13.85, 48.78), (14.7, 48.6), (15.5, 48.95), (16.9, 48.65), (17.1, 48.0), (16.5, 47.4))], float); k = rng.integers(0, len(cz) - 1, 70); u = rng.uniform(0, 1, (70, 1))
        self.d3 = np.concatenate([sea, cz[k] * (1 - u) + cz[k + 1] * u + rng.normal(0, 6000, (70, 2))]); self.ber = (float(bx), float(by)); self.sea = (float(np.mean(x)), float(np.mean(y)))
        # ---- Zellenfenster: 2000 Fenster = rund 200.000 Menschen
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.09, 0.10, 0.11)); P = []
        for b in range(4):
            y0 = b * 46.0; g.box((-112, y0, 0), (112, y0 + 12, 17.5), (0.30, 0.30, 0.31)); g.box((-113, y0 - 0.5, 17.5), (113, y0 + 12.5, 18.2), (0.20, 0.20, 0.21))
            for fl in range(5):
                for c in range(100): P.append((-110 + c * 2.2 + 1.1, y0 - 0.12, 2.6 + fl * 3.1))
        g.box((-130, -40, 0), (-129.6, 190, 5.0), (0.26, 0.26, 0.27)); g.box((129.6, -40, 0), (130, 190, 5.0), (0.26, 0.26, 0.27)); g.box((-130, -40.4, 0), (130, -40, 5.0), (0.26, 0.26, 0.27))
        self.block = R.mesh(g); self.wp = np.array(P, np.float32); self.wo = rng.permutation(2000)
        self.win = R.mesh(Geo().box((-1, -0.1, -1), (1, 0.1, 1), (1, 1, 1), 1.0), np.zeros((2000, 7), np.float32))
        # ---- 1989: Strasse voller Menschen (allgemeine Stadt), Grenzuebergang
        g = strasse(rng, [k * 13.5 for k in range(-14, 30)], hmin=11.0, hmax=15.0, lit_p=0.45, y0=13.0)
        for x in range(-150, 380, 36): laterne(g, float(x), 6.0); laterne(g, float(x) + 18, -6.0)
        self.city = R.mesh(g); n = 6000; self.cx = rng.uniform(-170, 380, n); self.cy = rng.uniform(-6.6, 6.6, n); self.cs = rng.uniform(1.5, 1.85, n); self.cp = rng.uniform(0, 6.28, n)
        self.ct = rng.uniform(0.16, 0.42, (n, 1)) * np.array([[1.0, 1.0, 1.15]]) * rng.uniform(0.8, 1.2, (n, 3)); self.order = np.argsort(self.cx + rng.normal(0, 60, n))[::-1]
        self.crowd = R.mesh(F.crowd_geo(), np.zeros((n, 7), np.float32))
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.15, 0.13)); g.quads([[(-2500, -4.5, 0.03), (2500, -4.5, 0.03), (2500, 4.5, 0.03), (-2500, 4.5, 0.03)]], (0.21, 0.22, 0.24))
        g.quads([[(2, -3000, 0.02), (60, -3000, 0.02), (60, 3000, 0.02), (2, 3000, 0.02)]], (0.20, 0.21, 0.18)); cw = (0.62, 0.62, 0.60)
        for sy in (-1, 1): g.box((-0.12, min(sy * 5.5, sy * 3000), 0), (0.12, max(sy * 5.5, sy * 3000), 3.4), cw); I.limb(g, (0, sy * 5.5, 3.5), (0, sy * 3000, 3.5), 0.2, 0.2, (0.5, 0.5, 0.5), 8); g.box((-0.3, sy * 5.5 - 0.3, 0), (0.3, sy * 5.5 + 0.3, 3.8), (0.4, 0.4, 0.42))
        for y in np.arange(-2400, 2401, 300.0): c04_grenze.tower(g, 26.0, y + 40.0)
        for y in np.arange(-1200, 1201, 40.0):
            if abs(y) > 10: I.limb(g, (40, y, 0), (40, y, 7), 0.08, 0.06, (0.3, 0.3, 0.32), 5); g.sphere((40, y, 7.1), 0.25, (1.0, 0.9, 0.7), 2.0, 6, 4)
        g.box((6, 6, 0), (14, 11, 3.2), (0.52, 0.52, 0.50)); g.box((7, 5.95, 1.2), (13, 6.0, 2.4), (1.0, 0.85, 0.55), 1.2); self.gate = R.mesh(g)
        g = Geo(); g.box((-0.08, 0.0, -0.08), (0.08, 9.6, 0.08), (0.9, 0.9, 0.88))
        for k in range(0, 9, 2): g.box((-0.085, k * 1.0 + 0.2, -0.085), (0.085, k * 1.0 + 1.2, 0.085), (0.85, 0.15, 0.12), 0.4)
        self.boom = R.mesh(g); n = 2600; self.gx = rng.uniform(3.5, 150, n) ** 1.0; self.gy = rng.uniform(-4.2, 4.2, n) * (1 + self.gx / 60.0).clip(1, 2.2); self.gv = rng.uniform(1.6, 3.6, n); self.gs = rng.uniform(1.5, 1.85, n)
        self.gt = rng.uniform(0.2, 0.5, (n, 1)) * rng.uniform(0.8, 1.2, (n, 3)); self.crowd2 = R.mesh(F.crowd_geo(), np.zeros((n, 7), np.float32))
        # ---- Schluss
        ad, ki = F.gruppe_plattform(); self.adults, self.kids8 = R.mesh(ad), R.mesh(ki); self.rails, self.ropes = R.lines(mo.rails()), R.lines(mo.ropes())
        self.swiss = R.lines([np.stack([np.linspace(NAILA[0], SWISS[0], 60), np.linspace(NAILA[1], SWISS[1], 60), np.zeros(60)], 1)])

    def cam(self, ta):
        zx, zy = self.Z; zh = self.zh; h0 = self.co.h0; a2 = self.an2; an = self.an; PN = orte.PN
        K = [(A0, (6, 3.5, 2.5, 30, 84, 6)), (1572.6, (4.6, 4.2, 1.4, 12, 62, 6)), (C_CELL, (4.6, 4.3, 1.4, 10, 48, 6)),
             (C_CELL, (2.6, 1.6, 1.2, 9.5, 12, 20)), (C_RULE, (2.6, 1.6, 1.2, 8.0, -8, 16)),
             (C_RULE, (3.2, 2.6, 1.2, 10.5, -30, 20)), (1585.2, (1.8, 3.3, 1.0, 6.2, -22, 16)), (1587.4, (1.8, 3.3, 1.0, 5.8, -14, 15)), (1587.5, (3.4, 3.2, 1.25, 7.0, -10, 14)), (C_AIR, (3.0, 3.0, 1.25, 7.4, -32, 15)),
             (C_AIR, (2, 5, 1.6, 24, 24, 9)), (C_LOCK, (1.5, 4.5, 1.5, 19, 10, 8)),
             (C_LOCK, (150, -200, 4, 330, 6, 13)), (C_SEW, (150, 60, 4, 300, 2, 15)),
             (C_SEW, (*a2["mitte"], 7.6, -26, 20)), (C_INF, (*a2["maschine"], 4.6, -44, 16)),
             (C_INF, (zx * 0.8, zy * 0.42, 600, 30000, 0, 46)), (C_HOME, (zx * 0.9, zy * 0.62, 600, 21000, 4, 44)),
             (C_HOME, (an["mitte"][0] + 0.9, an["mitte"][1] - 0.3, 1.0, 10.0, -52, 16)), (C_SWISS, (an["mitte"][0] + 1.1, an["mitte"][1] - 0.3, 1.0, 9.2, -60, 15)),
             (C_SWISS, (-150000, -260000, 0, 900000, 0, 86)), (C_EIGHT, (-170000, -290000, 0, 840000, 0, 86)),
             (C_EIGHT, (zx + 6.5, zy - 3.6, zh + 1.1, 8.5, -36, 7)), (C_NUM, (zx + 6.5, zy - 3.6, zh + 1.2, 11.5, -58, 10)),
             (C_NUM, (-40000, 130000, 0, 880000, 0, 84)), (1623.4, (10000, 190000, 0, 1050000, 0, 85)), (C_PRIS, (20000, 150000, 0, 1150000, 0, 86)),
             (C_PRIS, (0.7, 1.6, 1.1, 6.4, 10, 14)), (C_BLOCK, (0.7, 1.6, 1.1, 5.4, -4, 12)),
             (C_BLOCK, (-40, 6, 9, 60, 24, 6)), (C_89, (0, 70, 9, 330, 12, 22)),
             (C_89, (-40, 0, 6, 60, 82, 12)), (1655.0, (40, 0, 7, 120, 86, 17)), (C_OPEN, (110, 0, 8, 190, 90, 22)),
             (C_OPEN, (6, 0, 3.5, 58, 78, 12)), (C_ONE, (2, 0, 3.0, 44, 96, 10)),
             (C_ONE, (-60000, 100000, 0, 1000000, 0, 86)), (C_PN, (-40000, 60000, 0, 900000, 0, 86)),
             (C_PN, (PN[0], PN[1], 300, 120000, 0, 60)), (C_END, (PN[0], PN[1], 300, 13000, 0, 46)),
             (C_END, (0, 0, h0 + 13, 62, 30, 6)), (1680.0, (0, 0, h0 + 14, 70, 58, 8)), (A1, (0, 0, h0 + 26, 96, 84, 6))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def karte(self, cam, ta, east=(0.26, 0.11, 0.10), west=(0.07, 0.14, 0.25), border=1.0, lights=0.5):
        R, um = self.R, self.um
        R.begin(cam, sky=0.0); R.ctx.disable(moderngl.DEPTH_TEST)
        for k, c in (("rest", (0.035, 0.045, 0.07)), ("west", west), ("ost", east), ("berlin", (0.16, 0.16, 0.19))): R.draw(um.c[k], lit=0, tint=(*c, 1), depth_write=False)
        R.ctx.enable(moderngl.DEPTH_TEST)
        R.line(um.outline, (0.62, 0.70, 0.82), 1.6, 0.5, 0.6, depth=False); R.line(um.inner, RED, 3.2, border, 2.2, depth=False)
        if lights > 0: um.draw(cam, ta=ta, tint=0.0, roads=0.0, border=0.0, outline=0.0, lights=lights)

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
        def over(p, s, a, col, sub=None, dy=-60):
            q = cam.px(p)
            if q:
                o.text((q[0], q[1] + dy), s, "InterDisplay-Bold.otf", 34, col, a, "m", 1.5)
                if sub: o.text((q[0], q[1] + dy + 42), sub, "Inter-SemiBold.otf", 19, TEXT, a, "m", 1.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 2.2, A1 - 0.1)] + [1 - pulse(ta, c - 0.3, c + 0.3, 0.3, 0.3) for c in SOFT])
        dots = lambda xy, n, col, sz, z=0.0, em=1.5: R.draw(R.instances(self.many, np.concatenate([xy[:n], np.full((n, 1), z), np.full((n, 1), sz), np.tile(col, (n, 1))], 1).astype(np.float32)), emis=em, lit=0) if n > 0 else None
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.lights = []
        end = lambda **kw: R.end(o.im if o.used else None, bloom=1.0, fade=fade, **kw)

        if ta < C_CELL:                                                               # ---- Verhaftung
            R.lights = [((7.0, 4.0, 5.0), 17.0, (1.0, 0.8, 0.5)), ((-30, 4, 5), 15.0, (1.0, 0.8, 0.5)), ((44, 4, 5), 15.0, (1.0, 0.8, 0.5)), ((3.5, 2.5, 2.0), 6.0, (0.45, 0.45, 0.55))]
            R.begin(cam, fog=0.004); R.draw(self.town); R.draw(self.brother, glow=G(1573.6, C_CELL, 0.3)); R.draw(self.agents)
            head("EAST GERMANY REACTS WITHIN HOURS", P(A0 + 0.4, C_CELL - 0.1), "THREE HOURS AFTER THE LANDING" if ta > 1571.9 else None, RED, 46)
            o.tag(self.brother_head, "PETER'S BROTHER", P(1573.6, C_CELL - 0.1), -120, -70, 26, TEXT, sub="arrested")
            o.picture("f-verhaftung", ta, 1572.2, C_CELL, "r", 600, 300)
            o.note("Generic street, car and figures – not the real place or people", P(A0 + 0.5, C_CELL - 0.2, 0.4, 0.3))
        elif ta < C_RULE:                                                             # ---- Zellen
            R.lights = [((1.2, 1.2, 2.2), 5.5, (0.62, 0.66, 0.80)), ((3.9, 1.2, 2.2), 5.5, (0.62, 0.66, 0.80))]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.cells); R.draw(self.inmates, glow=G(1577.1, 1580.0, 0.18, RD))
            head("HIS SISTER AND HER HUSBAND", P(C_CELL + 0.1, C_RULE - 0.3), "SENTENCED TO 2½ YEARS IN PRISON" if ta > 1577.1 else None, TEXT, 44)
            low("THEY KNEW NOTHING ABOUT IT", P(1580.1, C_RULE - 0.3, 0.3, 0.3), AMBER, 36)
            o.note("Generic cells and figures – not the real place or people", P(C_CELL + 0.3, C_RULE - 0.4, 0.4, 0.4))
        elif ta < C_AIR:                                                              # ---- Laden
            R.lights = [((3.2, 2.2, 2.3), 9.5, orte.WARM)]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.shop); R.draw(self.bottles, glow=G(1585.2, 1587.5, 0.4)); R.draw(self.ledger, glow=G(1585.6, 1587.5, 0.5)); R.draw(self.rolls, glow=G(1587.5, C_AIR, 0.3))
            R.draw(self.people); R.draw(self.watcher, glow=G(1588.6, C_AIR, 0.45, RD))
            head("THEN THE STATE CHANGES ITS RULES", P(C_RULE + 0.3, C_AIR - 0.2), None, TEXT, 44)
            low("GAS BOTTLES HAVE TO BE REGISTERED", P(1585.2, 1587.4), TEXT, 30); low("ANYONE WHO BUYS A LOT OF FABRIC GETS CHECKED", P(1587.5, C_AIR - 0.2), TEXT, 30)
            o.note("Generic shop and figures", P(C_RULE + 0.4, C_AIR - 0.3, 0.4, 0.3))
        elif ta < C_LOCK:                                                             # ---- Flugplatz
            R.lights = [((2, -3, 4), 16.0, (0.55, 0.6, 0.8))]
            R.begin(cam, fog=0.9 / 1500.0); R.draw(self.air); R.draw(self.air_man); R.line(self.air_f, (0.62, 0.66, 0.72), 1.4, 0.8, 0.6); R.line(self.air_x, RED, 0.09, ramp(ta, 1591.6, 1592.2), 2.4, meters=True)
            head("THEN THE STATE CHANGES ITS RULES", P(C_AIR, C_LOCK - 0.2), None, TEXT, 44); low("SMALL AIRFIELDS NEAR THE BORDER ARE SHUT DOWN", P(C_AIR + 0.2, C_LOCK - 0.2), TEXT, 30)
            o.note("Generic airfield", P(C_AIR + 0.3, C_LOCK - 0.3, 0.4, 0.3))
        elif ta < C_SEW:                                                              # ---- die Grenze, ohne Ende
            self.gr.draw3d(352.0, cam, path=False); R.env.update(F.MOON)
            head("A WHOLE COUNTRY LOCKS ITSELF A LITTLE TIGHTER", P(C_LOCK + 0.2, C_SEW - 0.2), None, AMBER, 42)
            o.note("Schematic model of the border strip (not to scale)", P(C_LOCK + 0.3, C_SEW - 0.3, 0.4, 0.3))
        elif ta < C_INF:                                                              # ---- Dachkammer
            R.lights = [(self.an2["lampe"], 8.0, orte.WARM)]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.attic)
            low("BECAUSE OF TWO FAMILIES AND A SEWING MACHINE", P(C_SEW + 0.2, C_INF - 0.3), TEXT, 32)
            o.note("Interior is a generic model – not the real room", P(C_SEW + 0.3, C_INF - 0.3, 0.4, 0.3))
        elif ta < C_HOME:                                                             # ---- Karte: Zutraeger ueber die Grenze
            zs = 2.0; R.begin(cam, zs=zs, z0=0.0); co.ground(d); um.draw(cam, ta=ta, tint=0.0); D = []
            for k, (sx, sy) in enumerate(((-9000, 6000), (2000, 9000), (9000, 3000))):
                u = ease(ramp(ta, 1602.6 + 0.4 * k, 1605.2 + 0.2 * k)); ex, ey = NAILA[0] + (k - 1) * 1300, NAILA[1] + 900 + 500 * (k % 2); D.append([mix(sx, ex, u), mix(sy, ey, u), 900 * zs, d / 150.0, *RD])
            R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.6, lit=0, zs=1.0, alpha=ramp(ta, 1602.4, 1603.0))
            um.labels(o, cam, 0.8, skip=("Naila",))
            head("AND THE STASI DON'T LET GO", P(C_INF + 0.3, C_HOME - 0.2), "INFORMERS ARE SENT ACROSS THE BORDER" if ta > 1603.4 else None, RED, 46)
            o.tag((NAILA[0], NAILA[1], (self.nh + 30) * zs), "NAILA", P(C_INF + 0.5, C_HOME - 0.2), 130, 50, 30, BLUE)
            o.note("Symbolic: number and routes of the informers are not shown as they were · roads: today's map", P(C_INF + 0.5, C_HOME - 0.3, 0.4, 0.3))
        elif ta < C_SWISS:                                                            # ---- Wohnzimmer im Westen, beobachtet
            R.lights = [(self.an["lampe"], 9.0, orte.WARM)]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.living); R.draw(self.spy, glow=tuple(c * 0.55 for c in RD))
            low("TO WATCH BOTH FAMILIES IN THE WEST", P(C_HOME + 0.1, C_SWISS - 0.2, 0.2, 0.3), RED, 32)
            o.note("Symbolic scene · interior and figures are generic models – not the real rooms or people", P(C_HOME + 0.2, C_SWISS - 0.2, 0.3, 0.3))
        elif ta < C_EIGHT:                                                            # ---- Schweiz
            self.karte(cam, ta); R.line(self.swiss, AMBER, 3.4, 1.0, 2.0, to=ramp(ta, C_SWISS + 0.3, C_SWISS + 1.8), dash=16000.0, depth=False)
            R.draw(R.instances(self.mark, np.array([[NAILA[0], NAILA[1], 0, d / 150.0, 1.0, 0.85, 0.5], [SWISS[0], SWISS[1], 0, d / 150.0 * ramp(ta, C_SWISS + 1.6, C_SWISS + 2.0), 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
            over((SWISS[0], SWISS[1], 0), "SWITZERLAND", P(C_SWISS + 0.8, C_EIGHT - 0.2), TEXT, None, 34); over((NAILA[0], NAILA[1], 0), "NAILA", P(C_SWISS + 0.2, C_EIGHT - 0.2), BLUE, None, -64)
            low("THE STRELZYKS EVENTUALLY MOVE ON TO SWITZERLAND", P(C_SWISS + 0.2, C_EIGHT - 0.2), TEXT, 30, 990)
            o.note("Symbolic line · East / West Germany from today's state borders (Natural Earth)", P(C_SWISS + 0.3, C_EIGHT - 0.3, 0.4, 0.3))
        elif ta < C_NUM:                                                              # ---- die acht
            R.hide = 9.0; R.lights = [((zx + 11, zy - 8, zh + 4.5), 20.0, (1.0, 0.80, 0.55)), ((zx + 8, zy - 1, zh + 3.0), 9.0, (0.4, 0.4, 0.5))]
            R.begin(cam, fog=0.9 / 2600.0); zl.ground(); zl.wrack(emis=0.42); R.draw(self.eight, zl.M, glow=tuple(c * 0.10 for c in AM))
            head("THESE EIGHT MADE IT", P(C_EIGHT + 0.2, C_NUM - 0.2), "MOST PEOPLE WHO TRIED DIDN'T" if ta > 1612.8 else None, TEXT, 48)
            o.note("Generic models – not portraits", P(C_EIGHT + 0.3, C_NUM - 0.3, 0.4, 0.3))
        elif ta < C_PRIS:                                                             # ---- die Toten auf der ganzen Karte
            self.karte(cam, ta, lights=0.0); sz = d / 300.0
            dots(self.d1, int(327 * ramp(ta, 1615.7, 1621.0)), AM, sz); dots(self.d2, int(140 * ramp(ta, 1621.6, 1623.4)), AM, sz); dots(self.d3, int(200 * ramp(ta, 1623.6, 1629.6)), AM, sz)
            over((-235000, 60000, 0), "AT LEAST 327", P(1616.6, C_PRIS - 0.3), AMBER, "along this border", 0)
            over((self.ber[0] + 200000, self.ber[1] + 30000, 0), "AT LEAST 140", P(1621.6, C_PRIS - 0.3), AMBER, "at the Berlin Wall", 0)
            over((self.sea[0] + 345000, self.sea[1] - 10000, 0), "MORE THAN 200", P(1623.6, C_PRIS - 0.3), AMBER, "in the Baltic Sea · at other Eastern borders", 0)
            low("THE YOUNGEST VICTIM IS SIX MONTHS OLD", P(1631.4, C_PRIS - 0.3), TEXT, 32, 925); low("THE OLDEST IS 81", P(1634.4, C_PRIS - 0.3), TEXT, 32, 975)
            o.note("One light = one person, positions symbolic · figures as narrated (at least 327: FU Berlin study 2017; at least 140: ZZF Potsdam / Berlin Wall Foundation)", P(C_NUM + 0.5, C_PRIS - 0.3, 0.4, 0.3))
        elif ta < C_BLOCK:                                                            # ---- eine Zelle
            R.lights = [((1.2, 1.2, 2.2), 5.5, (0.62, 0.66, 0.80)), ((3.9, 1.2, 2.2), 5.5, (0.3, 0.32, 0.4))]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.cells); R.draw(self.inmates)
            head("AROUND 200,000 PEOPLE GO TO PRISON", P(C_PRIS + 0.2, C_89 - 0.3), None, RED, 46)
            o.note("Generic cells and figures", P(C_PRIS + 0.3, C_BLOCK - 0.1, 0.4, 0.2))
        elif ta < C_89:                                                               # ---- Zellenfenster
            R.begin(cam, fog=0.9 / 2500.0); R.draw(self.block); n = int(2000 * ramp(ta, C_BLOCK - 0.2, 1644.6)); idx = self.wo[:max(n, 1)]; Pw = self.wp[idx]
            R.draw(R.instances(self.win, np.concatenate([Pw, np.full((len(Pw), 1), 0.42), np.tile((1.0, 0.72, 0.38), (len(Pw), 1))], 1).astype(np.float32)), emis=1.6, lit=0)
            head("AROUND 200,000 PEOPLE GO TO PRISON", P(C_PRIS + 0.2, C_89 - 0.3), "FOR POLITICAL REASONS · IN THOSE 40 YEARS", RED, 46)
            low("MANY OF THEM ONLY BECAUSE THEY WANTED TO LEAVE", P(1643.2, C_89 - 0.3, 0.3, 0.4), TEXT, 32)
            o.note("Symbolic: one lit window = 100 people · estimate as narrated", P(C_BLOCK + 0.3, C_89 - 0.4, 0.4, 0.4))
        elif ta < C_OPEN:                                                             # ---- 1989: die Strasse
            R.lights = [((cam.target[0], 0, 9), 60.0, (0.8, 0.62, 0.4))]
            R.begin(cam, fog=0.9 / 900.0); R.draw(self.city)
            n = int(6000 * (0.03 + 0.97 * ramp(ta, 1651.5, 1658.6))); idx = self.order[:n]; x = self.cx[idx] + 0.9 * (ta - C_89) + 0.3 * np.sin(ta * 1.3 + self.cp[idx]); y = self.cy[idx]
            R.draw(R.instances(self.crowd, np.concatenate([np.stack([x, y, np.full(n, 0.03), self.cs[idx]], 1), self.ct[idx]], 1).astype(np.float32)))
            m = idx[::3]; dots(np.stack([self.cx[m] + 0.9 * (ta - C_89) + 0.3 * np.sin(ta * 1.3 + self.cp[m]) + 0.18, self.cy[m]], 1), len(m), (1.0, 0.72, 0.3), 0.07, 1.25, 2.2)
            head("TEN YEARS AFTER THAT NIGHT", P(C_89 + 0.2, C_OPEN - 0.2), "PEOPLE IN EAST GERMANY TAKE TO THE STREETS" if ta > 1651.9 else None, TEXT, 46)
            low("HUNDREDS OF THOUSANDS OF THEM", P(1655.1, 1657.4), AMBER, 32); low("AND THIS TIME, NO TANKS COME", P(1657.5, C_OPEN - 0.2), TEXT, 32)
            o.note("Generic city street · the crowd is symbolic (not to scale)", P(C_89 + 0.4, C_OPEN - 0.3, 0.4, 0.3))
        elif ta < C_ONE:                                                              # ---- die Grenze oeffnet sich
            op = ramp(ta, 1662.6, 1664.2); R.lights = [((10, 0, 7), 40.0, (0.9, 0.8, 0.6)), ((40, 0, 7), 40.0, (0.8, 0.7, 0.5))]
            R.begin(cam, fog=0.9 / 2600.0); R.draw(self.gate); R.draw(self.boom, I.tr(0.6, -5.2, 1.05) @ I.rx(1.45 * op))
            go = np.maximum(ta - 1663.2, 0.0); x = self.gx - self.gv * go * 2.2; y = self.gy * np.clip((np.abs(x) + 3) / 14.0, 0.75, 1.0) if True else self.gy
            y = np.where(np.abs(x) < 6, np.clip(y, -4.0, 4.0), y)
            R.draw(R.instances(self.crowd2, np.concatenate([np.stack([x, y, np.full(len(x), 0.03), self.gs], 1), self.gt], 1).astype(np.float32)))
            dots(np.stack([x[::3] + 0.18, y[::3]], 1), len(x[::3]), (1.0, 0.72, 0.3), 0.07, 1.25, 2.2)
            head("9 NOVEMBER 1989", P(C_OPEN + 0.2, C_ONE - 0.2), "THE BORDER OPENS" if ta > 1663.4 else None, AMBER, 56)
            o.note("Generic model of a border crossing · the crowd is symbolic", P(C_OPEN + 0.3, C_ONE - 0.3, 0.4, 0.3))
        elif ta < C_PN:                                                               # ---- ein Land
            u = ramp(ta, C_ONE + 0.4, C_ONE + 2.2); one = (0.13, 0.17, 0.24); mx = lambda c: tuple(mix(a_, b_, u) for a_, b_ in zip(c, one))
            self.karte(cam, ta, east=mx((0.26, 0.11, 0.10)), west=mx((0.07, 0.14, 0.25)), border=1 - u, lights=0.8)
            over((-60000, 110000, 0), "GERMANY", u * P(C_ONE, C_PN - 0.2), TEXT, None, 0)
            low("A YEAR LATER, THERE'S ONE GERMANY AGAIN", P(C_ONE + 0.2, C_PN - 0.2), TEXT, 32)
            o.note("Outline from today's state borders (Natural Earth)", P(C_ONE + 0.3, C_PN - 0.3, 0.4, 0.3))
        elif ta < C_END:                                                              # ---- zurueck nach Poessneck
            far = ramp(math.log10(d), 4.85, 5.45); zs = (1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)) * (1.0 - 0.999 * far)
            R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far); co.ground(d); um.draw(cam, ta=ta, tint=0.0, border=0.0)
            um.labels(o, cam, 0.9, big=("Pößneck",))
            low("THE STRELZYKS MOVE BACK HOME TO PÖSSNECK", P(C_PN + 0.2, C_END - 0.2), AMBER, 32)
            o.note("Terrain: Mapzen terrain tiles · roads: today's map", P(C_PN + 0.3, C_END - 0.3, 0.4, 0.3))
        else:                                                                         # ---- Schluss: die Lichtung, der Ballon steigt
            h0 = co.h0; up = 30.0 * ramp(ta, 1679.0, A1 + 4.0) ** 1.6; flick = 0.86 + 0.14 * math.sin(ta * 23.0) * math.sin(ta * 7.3); fire = 0.75 * flick
            R.hide = 14.0; R.lights = [((0, 0, h0 + up + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))), ((0, 0, h0 + up + 2.6), 9.0, tuple(c * fire for c in (1.0, 0.7, 0.4)))]
            R.begin(cam); co.ground(d); R.draw(co.trees); R.hide = 0.0
            M = np.eye(4); M[2, 3] = h0 + up
            for e in co.env: R.draw(e, M, emis=0.10 + 0.9 * fire)
            R.draw(co.platform, M); R.draw(self.adults, M); R.draw(self.kids8, M)
            Mf = M.copy(); fz = 0.6 + 0.4 * fire; Mf[2, 2] = fz; Mf[2, 3] = h0 + up + 2.30 * (1 - fz); R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes()); R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.ropes, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
            head("DECADES LATER", P(C_END + 0.3, A1 - 1.6, 0.6, 0.8), "GÜNTER WETZEL IS ASKED IF HE'D DO IT AGAIN", TEXT, 40)
            low("HE'S GLAD THEY MADE THAT CHOICE", P(1676.8, 1681.8, 0.6, 0.6), TEXT, 30); low("BUT KNOWING WHAT HE KNOWS TODAY, HE WOULDN'T", P(1679.6 + 2.3, 1685.2, 0.6, 0.6) if False else P(1682.0, 1685.2, 0.6, 0.6), TEXT, 30)
            low("IT WAS FAR TOO DANGEROUS · HE JUST DIDN'T SEE IT BACK THEN", P(1685.4, A1 - 1.2, 0.6, 0.8), AMBER, 28)
            o.note("Paraphrased from the narration, not a verbatim quote · model at the launch clearing, figures generic", P(C_END + 0.5, A1 - 1.6, 0.4, 0.6))
        return end()

if __name__ == "__main__":
    run(Folgen())
