"""Der dritte Ballon (19:11-21:00 der Aufnahme), Fassung 2 nach Rueckmeldung 2: die Menschen und die ganze Karte zeigen.
Ablauf (im Takt der Mitschrift): beide Familien wieder im Wohnzimmer -> vor dem Haus: groesser als alles zuvor, 1.250 m2 als
ausgelegte Flaeche -> Einkaeufe: Auto faehrt aus Poessneck (Strassennetz), Bild vom Einkauf, dann das ganze Land mit Fahrten
und Kaufpunkten -> Dachkammer: Guenter naeht Tag und Nacht -> der Flickenballon neben dem Haus (gedacht, 25 m) -> Blick zum
Himmel -> Karte: Wind aus Norden -> Westradio im Wohnzimmer -> 15. September: Gewitter, Nordwind -> letzter Stich um 22 Uhr
-> das Paket wird verladen.
Sinnbilder (im Bild gekennzeichnet): Zimmer, Haus, Figuren, Wagen = allgemeine Modelle; Kaufpunkte = groessere Staedte der DDR
(die wirklichen Laeden sind hier nicht belegt); Fahrwege = heutiges Strassennetz; Groesse des Ballons fuer vier angenommen."""
import math, sys, os, json
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, LL
from prep import proj
import modelle as mo, innen as I, orte, umland
from umland import Umland

A0, A1 = 1150.8, 1260.6
C_OUT, C_BUY, C_SEW, C_BAL, C_SKY, C_WIND, C_RADIO, C_SEP, C_LAST, C_PACK = 1155.6, 1162.1, 1192.5, 1206.7, 1210.9, 1216.8, 1225.5, 1236.0, 1246.1, 1253.8
CUTS = (C_OUT, C_BUY, C_SEW, C_BAL, C_SKY, C_WIND, C_RADIO, C_SEP, C_LAST, C_PACK)
AM = (1.0, 0.62, 0.18)
PAL = [tuple(float(v) for v in c) for c in mo.PALETTE]
PN = orte.PN
SC = 0.8                                                   # Ballon fuer vier: 20 m (angenommen), der neue: 25 m
B_OLD, B_NEW = (22.0, 13.0), (46.0, 13.0)                  # Standorte der gedachten Ballone neben dem Haus
CARPET = (-6.0, 44.0, -36.0, -11.0)                        # 50 m x 25 m = 1.250 m2
HX, HY = 0.0, 6.0                                          # Haus der Kulisse (Front nach Sueden)
CHIM = (HX + 2.25, HY, 9.9)
# weitere Staedte der DDR fuer die Kaufpunkte (Sinnbild): Laenge, Breite
MORE = [(12.13, 54.09), (11.41, 53.63), (14.33, 51.76), (12.24, 51.84), (13.06, 52.40), (14.55, 52.34), (13.26, 53.56), (13.09, 54.31), (14.99, 51.15), (11.05, 51.90),
        (10.79, 51.50), (10.32, 50.98), (10.70, 50.95), (13.36, 50.92), (12.80, 51.19), (11.86, 51.78), (13.29, 51.43), (14.43, 51.18), (11.44, 53.90), (12.55, 52.41), (12.33, 50.60)]
CHIPS = [("TAFFETA", (0.62, 0.30, 0.22), 1176.7), ("UMBRELLA FABRIC", (0.24, 0.34, 0.56), 1178.6), ("TENT NYLON", (0.86, 0.60, 0.16), 1179.8), ("BED SHEETS", (0.82, 0.80, 0.72), 1180.9)]

def fig(g, key, x, y, ang, z=0.0, **kw):
    """Figur aus der Besetzung aufstellen; Rueckgabe: Punkt ueber dem Kopf."""
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); return (x, y, z + float(f.head[2]) + 0.24)

def tree(g, x, y, h=9.0, seed=0):
    rng = np.random.default_rng(seed); I.limb(g, (x, y, 0), (x, y, h * 0.45), 0.22, 0.14, (0.16, 0.12, 0.09), 6)
    for k in range(3):
        sp = Geo().sphere((0, 0, 0), 1.0, tuple(c * rng.uniform(0.8, 1.1) for c in (0.07, 0.13, 0.10)), 0.0, 10, 7)
        I.add(g, sp, I.tr(x + rng.uniform(-0.8, 0.8), y + rng.uniform(-0.8, 0.8), h * (0.5 + 0.2 * k)) @ I.sc(h * 0.30, h * 0.30, h * 0.26))

def bundle(colors=PAL, w=1.0, d=1.3, h=0.55):
    """Die zusammengelegte Huelle als verschnuertes Paket (Sinnbild), Mitte unten im Ursprung."""
    g = Geo(); n = 6
    for i in range(n):
        for j in range(3): g.box((-w / 2 + 0.01 * i, -d / 2 + d / 3 * j, h / n * i), (w / 2 - 0.01 * i, -d / 2 + d / 3 * (j + 1), h / n * (i + 1)), tuple(c * 0.9 for c in colors[(i * 3 + j * 5) % len(colors)]))
    for y in (-d / 4, d / 4): g.box((-w / 2 - 0.012, y - 0.015, 0.0), (w / 2 + 0.012, y + 0.015, h + 0.012), (0.78, 0.74, 0.62))
    return g

def aussen():
    """Kulisse vor dem Haus (flach, Sinnbild): Wiese, Strasse, das Haus mit Garage, Nachbarhaeuser, Zaun, Laterne, Baeume, Wagen mit Haenger."""
    g = Geo(); g.quads([[(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)]], (0.17, 0.23, 0.21))
    g.box((-900, -9.0, 0.0), (900, -3.6, 0.03), (0.20, 0.20, 0.22)); g.box((-900, -3.6, 0.0), (900, -2.5, 0.09), (0.30, 0.30, 0.31))
    I.put(g, I.house(garage=True, lit=((0, 0), (2, 0))), HX, HY); g.box((HX - 0.6, -2.5, 0.0), (HX + 0.6, HY - 4.0, 0.05), (0.24, 0.23, 0.22))
    for k, (x, y, a, lit) in enumerate(((-24, 7, 0, ((2, 1),)), (-46, 6, 0, ()), (-70, 8, 0, ((0, 0),)), (-96, 6, 0, ()), (-34, -20, math.pi, ((1, 1),)), (-60, -21, math.pi, ()), (-88, -20, math.pi, ((0, 1),)))):
        I.put(g, I.house(w=8.0 + k % 3, d=7.5, h=5.2 + 0.3 * (k % 2), col=tuple(c * (0.85 + 0.08 * (k % 3)) for c in (0.50, 0.48, 0.43)), lit=lit), x, y, 0, a)
    for x in np.arange(-10.0, 12.01, 2.0):                                             # Gartenzaun (Luecke am Weg)
        if abs(x - HX) < 1.1: continue
        g.box((x - 0.05, -2.36, 0.0), (x + 0.05, -2.26, 1.0), (0.34, 0.30, 0.24))
    for x0, x1 in ((-10.0, HX - 1.0), (HX + 1.0, 12.0)):
        for z in (0.35, 0.80): g.box((x0, -2.33, z), (x1, -2.29, z + 0.07), (0.40, 0.36, 0.28))
    I.limb(g, (9.5, -3.0, 0), (9.5, -3.0, 4.6), 0.07, 0.05, (0.22, 0.23, 0.25), 6); g.box((9.2, -3.9, 4.55), (9.8, -2.9, 4.65), (0.22, 0.23, 0.25)); g.sphere((9.5, -3.7, 4.48), 0.14, (1.0, 0.85, 0.55), 5.0, 8, 6)
    for k, (x, y, h) in enumerate(((-12, 14, 10), (13, 16, 9), (-8, 22, 12), (4, 26, 11), (-36, 18, 10), (-58, 20, 12), (74, 30, 13), (88, 12, 11), (70, -44, 12), (-18, -40, 11), (96, -30, 12), (60, 44, 13), (20, 46, 12), (-80, 34, 12))):
        tree(g, x, y, h, k)
    cg = I.car(orte.AUTO, lights=False, people=0); I.put(cg, I.trailer(), -4.05, 0); I.put(g, cg, -4.0, -6.3)     # wie orte.gespann(), aber Licht aus
    return g

def carpet():
    """1.250 m2 Stoff als ausgelegte Flaeche: Bahnen von 1 m Breite in vielen Farben (Vierecke nach x geordnet -> rollt sich aus)."""
    x0, x1, y0, y1 = CARPET; rng = np.random.default_rng(12); rows = int(y1 - y0); cols = int(x1 - x0); col = np.zeros((cols, rows, 3))
    for j in range(rows):
        i = 0
        while i < cols:
            n = int(rng.integers(3, 14)); col[i:i + n, j] = np.array(PAL[int(rng.integers(len(PAL)))]) * rng.uniform(0.8, 1.05); i += n
    g = Geo()
    for i in range(cols):
        for j in range(rows): g.quads([[(x0 + i, y0 + j + 0.04, 0.06), (x0 + i + 1, y0 + j + 0.04, 0.06), (x0 + i + 1, y0 + j + 0.96, 0.06), (x0 + i, y0 + j + 0.96, 0.06)]], tuple(col[i, j]), 0.35)
    return g, rows * cols * 6

def clock_hands(hh, mm, c=(0.03, 1.8, 1.78)):
    out = []
    for ang, L in ((2 * math.pi * ((hh % 12) + mm / 60.0) / 12.0, 0.085), (2 * math.pi * mm / 60.0, 0.13)):
        out.append(np.array([[c[0], c[1], c[2]], [c[0], c[1] - L * math.sin(ang), c[2] + L * math.cos(ang)]], np.float32))   # von Osten gesehen: Sueden = rechts ... Uhr laeuft richtig herum
    return out

class Dritter:
    name, out, DUR = "c15-dritter", "probe-dritter.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt("poessneck"); rng = np.random.default_rng(71); px, py = PN[0], PN[1]; self.hp = float(w.height(px, py)[0])
        # ---------------- Karte: Umland, Poessneck in der Nahsicht
        cx, cy = 600.0, 23500.0
        self.U = U = Umland(R, w, hole=(cx - 4150, cx + 4150, cy - 3550, cy + 3550))
        self.t_near = R.mesh(w.terrain(cx - 4200, cx + 4200, cy - 3600, cy + 3600, 25.0, skirt=8.0, forest=False))
        self.houses = R.mesh(w.houses(7.5)); big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((400, 7), np.float32))
        self.car = R.mesh(orte.gespann(haenger=False, people=1)); self.beam = R.mesh(I.beams())
        self.drive = U.route(orte.HAUS_S, orte.GERA[:2]); self.L_drive = R.lines(self.drive + np.array([0, 0, 6.0], np.float32)); self.dlen = umland.length(self.drive)
        self._purchases(rng)
        self.wn, self.ws = [], []
        by = float(self.bp[1])
        for dx in (-12000, -9000, -6000, -3000, 0, 3000, 6000, 9000, 12000):
            ys = np.linspace(py + 6000, by - 7000, 120); xs = np.full(120, px + dx); P3 = np.stack([xs, ys, w.height(xs, ys) + 900.0], 1)
            self.wn.append(R.lines(P3)); self.ws.append(R.lines(P3[::-1].copy()))
        # ---------------- Wohnzimmer
        g, an = orte.wohnzimmer(); self.an = an; self.room = R.mesh(g)
        g = Geo(); self.k8 = {}
        self.k8["guenter"] = fig(g, "guenter", 1.25, 3.2, -0.25, arms=((0.08, 0.15), (1.05, 0.35)), step=0.5)
        self.k8["petra"] = fig(g, "petra", 0.55, 3.62, -0.15, arms=((1.15, 1.25), (0.9, 1.3)))
        fig(g, "baby", 0.78, 3.50, -0.15, z=0.98, sit=True, seat=0.0, arms=((0.6, 0.6), (0.6, 0.6)))
        fig(g, "sohn", 1.5, 2.5, -0.3, turn=0.5)
        self.k8["peter"] = fig(g, "peter", 2.3, 2.85, math.pi - 0.3, arms=((1.05, 0.35), (0.08, 0.15)), step=-0.4)
        self.k8["doris"] = fig(g, "doris", 3.3, 3.3, math.pi - 0.15, arms=((0.5, 1.3), (0.5, 1.3)))
        x, y, a = an["stuehle"][3]; fig(g, "frank", x + 0.06 * math.cos(a), y, a, sit=True, turn=-0.7, arms=((0.9, 0.8), (0.3, 0.6)))
        x, y, a = an["sofa"][1]; fig(g, "andreas", x, y, a, sit=True, seat=0.47, turn=0.8, arms=((0.5, 0.9), (0.5, 0.9)))
        self.eight = R.mesh(g)
        # Westradio am Couchtisch
        g = Geo(); cxr, cyr, cz = an["couchtisch"]; self.radio_p = (cxr, cyr, cz + 0.18); r = Geo()
        r.box((-0.26, -0.08, 0.0), (0.26, 0.08, 0.30), (0.34, 0.24, 0.16)); r.box((-0.23, -0.083, 0.04), (0.02, -0.08, 0.26), (0.62, 0.56, 0.44))
        for k in range(7): r.box((-0.22, -0.086, 0.06 + 0.028 * k), (0.01, -0.083, 0.068 + 0.028 * k), (0.25, 0.20, 0.14))
        r.box((0.05, -0.083, 0.17), (0.23, -0.08, 0.25), (1.0, 0.80, 0.45), 2.2); r.box((0.13, -0.086, 0.17), (0.135, -0.083, 0.25), (0.8, 0.1, 0.08), 1.0)
        I.limb(r, (0.22, 0.0, 0.30), (0.34, 0.0, 0.78), 0.006, 0.004, (0.8, 0.8, 0.82), 5)
        Mr = I.place(cxr, cyr, cz, 0.55); I.add(g, r, Mr); self.radio = R.mesh(g); tip = (Mr @ np.array([0.34, 0.0, 0.78, 1.0]))[:3]
        self.waves = [R.lines([np.array([[tip[0] + rr * math.cos(a_) * 0.55, tip[1] + rr * math.cos(a_) * 0.34, tip[2] + rr * math.sin(a_)] for a_ in np.linspace(-0.5, 3.6, 48)], np.float32)]) for rr in (0.18, 0.36, 0.54, 0.72)]
        g = Geo(); S = an["sofa"]
        fig(g, "petra", S[0][0], S[0][1], 0.25, sit=True, seat=0.47, lean=0.22, nod=0.25, arms=((0.7, 1.2), (0.7, 1.2)))
        fig(g, "doris", S[1][0], S[1][1], 0.0, sit=True, seat=0.47, lean=0.30, nod=0.25, arms=((0.8, 1.1), (0.8, 1.1)))
        fig(g, "guenter", S[2][0], S[2][1], -0.3, sit=True, seat=0.47, lean=0.34, nod=0.2, arms=((0.9, 0.9), (0.9, 0.9)))
        x, y, a = an["sessel"]; self.k_radio = fig(g, "peter", x, y + 0.05, a, sit=True, seat=0.47, lean=0.42, nod=0.15, arms=((1.15, 0.35), (0.8, 0.9)))
        self.listen = R.mesh(g)
        # ---------------- Dachkammer
        g, an2 = orte.dachkammer(bahnen=PAL); self.an2 = an2
        for k, (x, y, s) in enumerate(((0.55, 1.9, 0.9), (1.0, 3.2, 0.7), (1.75, 3.05, 0.8), (3.2, 3.1, 0.9), (4.1, 2.2, 0.8), (3.5, 2.7, 0.6), (0.45, 2.45, 0.6), (4.15, 1.5, 0.55), (0.5, 0.35, 0.5), (1.1, 0.5, 0.6))):
            hp_ = Geo().sphere((0, 0, 0), 1.0, PAL[(k * 5 + 2) % len(PAL)], 0.0, 12, 8); I.add(g, hp_, I.tr(x, y, 0.15 * s) @ I.rz(k * 0.9) @ I.sc(0.52 * s, 0.38 * s, 0.25 * s))
        for k, (x, y, a) in enumerate(((0.16, 1.25, 0.10), (0.16, 1.55, 0.14), (0.20, 2.9, 0.12), (4.42, 3.0, -0.10), (4.44, 2.6, -0.13), (0.18, 0.9, 0.12))):   # Stoffballen, an die Wand gelehnt
            I.limb(g, (x, y, 0.0), (x - a, y, 1.25), 0.075, 0.075, PAL[(k * 7 + 1) % len(PAL)], 10)
        for k in range(7):                                                              # zugeschnittene Bahnen ueber einer Leine
            x = 2.9 + 0.2 * k; g.quads([[(x, 3.05, 1.55), (x + 0.17, 3.05, 1.55), (x + 0.17, 3.0 - 0.02 * k, 0.55 + 0.05 * (k % 3)), (x, 3.0 - 0.02 * k, 0.55 + 0.05 * (k % 3))]], PAL[(k * 5 + 3) % len(PAL)])
        I.limb(g, (2.8, 3.06, 1.56), (4.5, 3.06, 1.56), 0.008, 0.008, (0.8, 0.78, 0.7), 4)
        ck = Geo().revolve([(0.0, 0.0), (0.17, 0.0), (0.17, 0.02), (0.15, 0.03), (0.0, 0.03)], 24, (0.90, 0.88, 0.80), 0.25); I.add(g, ck, I.tr(0.0, 1.8, 1.78) @ I.ry(math.pi / 2))
        ring = Geo().revolve([(0.15, 0.03), (0.18, 0.03), (0.18, 0.0)], 24, I.WOOD_D); I.add(g, ring, I.tr(0.0, 1.8, 1.78) @ I.ry(math.pi / 2))
        self.kg = fig(g, "guenter", an2["stuhl"][0], an2["stuhl"][1], an2["stuhl"][2], sit=True, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.25, nod=0.35)
        self.attic = R.mesh(g)
        g = Geo()
        for k in range(8): g.revolve([(0.0, 0.0), (0.03, 0.0), (0.022, 0.012), (0.022, 0.058), (0.03, 0.07), (0.0, 0.07)], 10, PAL[(k * 5) % len(PAL)], 0.1, center=(1.45 + 0.085 * (k % 4) + 0.04 * (k // 4), 2.16 - 0.09 * (k // 4), 0.76))
        self.spools = R.mesh(g); self.spool_p = (1.6, 2.12, 0.86)
        g = Geo(); g.box((-0.004, -0.004, 0.0), (0.004, 0.004, 0.075), (0.85, 0.85, 0.88), 0.4); self.needle = R.mesh(g)
        g = Geo(); d = an2["groesse"][1]; n_ = np.array([0.0, -0.62, -0.78]) * 0.03
        g.quads([[np.array(p) + n_ for p in ((1.75, d - 0.62, 1.60), (2.45, d - 0.62, 1.60), (2.45, d - 1.1, 1.98), (1.75, d - 1.1, 1.98))]], (1.0, 1.0, 1.0), 1.0); self.sky_win = R.mesh(g)
        self.hands = {k: R.lines(clock_hands(*k)) for k in ((15, 10), (2, 40), (21, 54), (22, 0))}
        # ---------------- vor dem Haus
        self.set = R.mesh(aussen())
        g = Geo(); g.box((HX - 0.02, HY - 4.10, 6.5), (HX + 0.88, HY - 4.07, 7.5), (1.0, 0.80, 0.46), 2.2); self.attic_win = R.mesh(g)
        cg, self.carpet_n = carpet(); self.carpet = R.mesh(cg)
        envs, _ = mo.envelope(); self.env = [R.mesh(e) for e in envs]; self.platform = R.mesh(mo.platform())
        g = Geo()                                                                       # Blick zum Himmel (kein Wind)
        fig(g, "peter", 2.4, -3.0, -1.25, nod=-0.6, arms=((0.08, 0.15), (2.7, 0.25))); fig(g, "guenter", 3.6, -3.1, -1.75, nod=-0.6, arms=((0.3, 0.9), (0.3, 0.9)))
        self.sky_men = R.mesh(g)
        g = Geo()                                                                       # 15. September: alle schauen nach oben
        fig(g, "peter", 2.2, -3.0, -1.3, nod=-0.65, arms=((0.08, 0.15), (0.08, 0.15))); fig(g, "guenter", 3.5, -3.1, -1.7, nod=-0.6, arms=((2.2, 1.6), (0.08, 0.15)))
        fig(g, "doris", 0.3, -1.4, -1.4, nod=-0.55, arms=((0.6, 1.4), (0.6, 1.4))); fig(g, "petra", -0.9, -3.1, -1.5, nod=-0.5, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", -0.88, -3.32, -1.5, z=0.98, sit=True, seat=0.0)
        fig(g, "frank", 4.8, -3.0, -1.9, nod=-0.6); fig(g, "andreas", 1.0, -3.2, -1.5, nod=-0.55); fig(g, "sohn", 0.1, -3.0, -1.6, nod=-0.6, arms=((2.6, 0.2), (0.08, 0.15)))
        self.sep_all = R.mesh(g)
        g = Geo(); bx, by_ = -7.2, -3.9                                                 # das Paket wird zum Haenger getragen
        fig(g, "peter", bx - 0.98, by_, 0.0, arms=((0.75, 0.75), (0.75, 0.75)), lean=0.12, step=0.3); fig(g, "guenter", bx + 0.98, by_, math.pi, arms=((0.75, 0.75), (0.75, 0.75)), lean=0.12, step=-0.3)
        I.put(g, bundle(), bx, by_, 0.72)
        fig(g, "doris", -1.2, -1.6, -2.3, arms=((0.6, 1.4), (0.6, 1.4))); fig(g, "petra", 0.3, -1.3, -2.5, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", 0.14, -1.46, -2.5, z=0.98, sit=True, seat=0.0)
        fig(g, "frank", -3.4, -3.0, -2.8, step=0.4, arms=((0.9, 0.9), (0.9, 0.9))); I.put(g, I.gas_bottle(0.8), -3.9, -3.2, 0.25, 0.0)
        fig(g, "andreas", 1.3, -1.7, -2.6); fig(g, "sohn", 0.9, -0.9, -2.4, turn=0.3)
        self.pack = R.mesh(g); self.pack_p = (bx, by_, 1.5)
        self.winds = [R.lines([np.array([[x, y, z + 1.5 * math.sin(y * 0.03 + k)] for y in np.linspace(150, -150, 60)], np.float32)]) for k, (x, z) in enumerate(((-34, 14), (-20, 24), (-8, 17), (6, 30), (16, 13), (28, 22), (40, 16), (-48, 28), (54, 30), (0, 40), (-14, 11), (10, 20), (22, 34), (-28, 36), (34, 9), (-4, 27)))]
        self.cloud = [(rng.uniform(-420, 420), rng.uniform(-260, 560), rng.uniform(95, 150), rng.uniform(26, 52)) for _ in range(110)]
        zz = np.linspace(170, 0, 14); self.bolt = [R.lines([np.stack([x0 + np.cumsum(rng.normal(0, 9, 14)), np.full(14, 560.0), zz], 1).astype(np.float32)]) for x0 in (-150.0, 110.0)]

    # ------------------------------------------------------------------ Kaeufe: Wege ueber das Fernstrassennetz (Natural Earth), Punkte in den Staedten
    def _purchases(self, rng):
        from scipy.spatial import cKDTree
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import dijkstra, connected_components
        U, w = self.U, self.w; G = json.load(open(f"{ROOT}/data/strassen-fern.json")); P, E, ends, lid = [], [], [], []
        for k, g in enumerate(G):
            x, y = proj([q[0] for q in g], [q[1] for q in g]); n0 = len(P)
            for i in range(len(g)): P.append((x[i], y[i])); lid.append(k)
            for i in range(len(g) - 1): E.append((n0 + i, n0 + i + 1, math.hypot(x[i + 1] - x[i], y[i + 1] - y[i])))
            ends += [n0, n0 + len(g) - 1]
        P = np.array(P); lid = np.array(lid); T = cKDTree(P)
        for e in ends:                                                                 # Linienenden verknuepfen (die Daten haengen nicht sauber zusammen)
            for j in T.query_ball_point(P[e], 1500.0):
                if lid[j] != lid[e]: E.append((e, j, float(np.hypot(*(P[e] - P[j]))) + 1.0))
        Ia = [a for a, b, _ in E] + [b for a, b, _ in E]; Ja = [b for a, b, _ in E] + [a for a, b, _ in E]; Wt = [c for _, _, c in E] * 2
        A = coo_matrix((Wt, (Ia, Ja)), shape=(len(P), len(P))).tocsr(); _, lab = connected_components(A, directed=False); main = lab == np.bincount(lab).argmax()
        D = self.drive[:, :2].astype(np.float64); dd, jj = cKDTree(P[main]).query(D); i0 = int(np.argmin(dd)); n0 = int(np.flatnonzero(main)[jj[i0]])   # Anschluss: wo der Weg nach Gera die Fernstrasse trifft
        dist, pred = dijkstra(A, indices=n0, return_predecessors=True)
        towns = [(n, v[0], v[1]) for n, v in U.towns.items() if v[4] == "O" and n not in ("Pößneck", "Ziegenrück", "Kahla", "Lobenstein")] + [("Berlin", *U.towns["Berlin"][:2])]
        for lo, la in MORE: x, y, _ = LL(lo, la); towns.append(("", x, y))
        cum = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(D, axis=0).T))]); self.trips = []; pts = []
        for name, x, y in towns:
            dr = np.hypot(D[:, 0] - x, D[:, 1] - y); k = int(np.argmin(dr))
            if dr[k] < 2500.0: path = D[:k + 1]; near = True                          # liegt am gefahrenen Weg (Neustadt, Triptis, Gera)
            else:
                dn = np.where(main, np.hypot(P[:, 0] - x, P[:, 1] - y), 1e18); j = int(np.argmin(dn)); q = [j]
                while q[-1] != n0 and pred[q[-1]] >= 0: q.append(int(pred[q[-1]]))
                path = np.concatenate([D[:i0 + 1], P[q[::-1]], [[x, y]]]); near = False
            self.trips.append(dict(name=name, xy=(x, y), path=path, near=near, s=float(cum[k]) if near else 0.0, km=float(np.hypot(*np.diff(path, axis=0).T).sum()) / 1000.0))
        near = sorted([t for t in self.trips if t["near"]], key=lambda t: t["s"]); far = [t for t in self.trips if not t["near"]]
        for t, ta in zip(near, (1170.2, 1172.1, 1174.3)): t["t1"] = ta
        self.near = near; order = rng.permutation(len(far))
        for n, i in enumerate(order): far[i]["t1"] = 1175.6 + 11.0 * n / max(len(far) - 1, 1)
        for t in self.trips:
            t.setdefault("t1", 1180.0); t["t0"] = t["t1"] - (0 if t["near"] else float(np.clip(t["km"] / 90.0, 1.6, 3.6)))
            z = w.height(t["path"][:, 0], t["path"][:, 1]) + 40.0; t["P3"] = np.concatenate([t["path"], z[:, None]], 1).astype(np.float32); t["line"] = None if t["near"] else self.R.lines(t["P3"])
            for k in range(1 if rng.uniform() < 0.45 else 2 if rng.uniform() < 0.7 else 3):
                pts.append((t["xy"][0] + rng.normal(0, 5000) * (k > 0), t["xy"][1] + rng.normal(0, 5000) * (k > 0), t["t1"] + 1.7 * k))
        self.buy = np.array(pts); self.nb = len(pts); self.bcol = np.array([CHIPS[i % 4][1] for i in range(self.nb)]) * 1.1 + 0.15
        s_t = [(1163.4, 0.0)] + [(t["t1"], t["s"]) for t in near] + [(1178.0, self.dlen)]; self.s_t = (np.array([a for a, _ in s_t]), np.array([b for _, b in s_t]))
        print("Kaufpunkte:", self.nb, "Fahrten:", len(self.trips), "am Weg:", [t["name"] for t in near], flush=True)

    def carpos(self, ta):
        s = float(np.interp(ta, *self.s_t)); p, a = umland.along(self.drive, s); return p, a

    # ------------------------------------------------------------------ Kamera
    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.hp; m = self.an["mitte"]; m2 = self.an2["mitte"]; c = self.carpos(ta)[0]; rp = self.radio_p
        K = [(A0, (m[0] - 0.4, m[1] + 0.3, 1.05, 9.6, -24, 22)), (C_OUT, (m[0] - 0.9, m[1] + 0.5, 1.1, 7.4, -46, 17)),
             (C_OUT, (22, 0, 10, 125, -16, 7)), (1157.9, (20, -6, 8, 120, -8, 13)), (C_BUY, (19, -14, 4, 108, 6, 24)),
             (C_BUY, (px + 2100, py - 300, hp, 5600, 14, 44)), (1165.6, (c[0] + 900, c[1], c[2], 3600, 22, 40)), (1169.9, (c[0], c[1], c[2], 6000, 26, 44)), (1172.6, (c[0], c[1], c[2], 13000, 14, 52)), (1174.5, (c[0], c[1] + 9000, c[2], 70000, 6, 68)),
             (1177.2, (40e3, 195e3, 0, 800e3, 0, 84)), (C_SEW, (48e3, 200e3, 0, 730e3, 0, 84)),
             (C_SEW, (m2[0], m2[1], 1.0, 7.6, -28, 20)), (1198.5, (m2[0], m2[1] + 0.1, 0.95, 5.2, -52, 15)), (1203.4, (m2[0] - 0.2, m2[1] + 0.2, 0.95, 4.6, -66, 12)), (C_BAL, (m2[0], m2[1], 1.0, 8.2, -40, 26)),
             (C_BAL, (28, 6, 13, 100, -34, 4)), (C_SKY, (27, 6, 14, 90, -8, 7)),
             (C_SKY, (2.6, -2.2, 2.3, 11.5, -24, -6)), (C_WIND, (2.9, -2.8, 2.2, 7.0, -50, -13)),
             (C_WIND, (px, py - 9000, hp, 46000, 184, 44)), (C_RADIO, (px, py - 11000, hp, 44000, 178, 40)),
             (C_RADIO, (rp[0] + 0.2, rp[1] + 0.1, 0.85, 6.4, -30, 18)), (C_SEP, (rp[0], rp[1], 0.8, 4.4, -58, 13)),
             (C_SEP, (1, 3, 7.5, 46, -34, -9)), (1239.4, (1, 2, 6.5, 38, -40, -8)), (1242.8, (2.0, -2.2, 2.7, 12.5, -56, -11)), (C_LAST, (HX + 0.6, HY - 3.5, 5.6, 14, -32, -15)),
             (C_LAST, (m2[0], m2[1], 1.0, 6.6, -60, 16)), (C_PACK, (m2[0] - 0.1, m2[1] + 0.1, 1.0, 4.0, -36, 12)),
             (C_PACK, (-6.2, -3.8, 1.2, 15, -42, 10)), (A1, (-7.0, -4.1, 1.1, 8.5, -14, 7))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    # ------------------------------------------------------------------ Bild
    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=46):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=34, y=952):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.35, c + 0.35, 0.35, 0.35) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * max(pulse(ta, a, b, 0.3, 0.8), 0.0) for c in col)
        R.hide = 0.0; R.tiles = []
        if C_BUY <= ta < C_SEW: return self.f_buy(ta, cam, o, P, low, fade)
        if C_WIND <= ta < C_RADIO: return self.f_wind(ta, cam, o, P, head, low, fade)
        inner = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), stars=1.0)
        if ta < C_OUT:                                                                # ---- Wohnzimmer: beide Familien wieder zusammen
            an = self.an; R.env.update(**inner); R.lights = [(an["lampe"], 9.0, orte.WARM), ((1.2, 3.0, 1.9), 6.0, tuple(c * 0.8 for c in orte.WARM))]
            R.begin(cam, fog=0.0); R.draw(self.room); R.draw(self.eight, glow=G(A0 + 0.5, 1153.9, 0.30))
            low("THIS TIME ALL EIGHT HAVE TO FIT", P(A0 + 0.6, C_OUT - 0.4), TEXT, 34)
            o.note("Interior and figures are generic models – not the real rooms or people", P(A0 + 0.6, C_OUT - 0.4, 0.4, 0.4))
        elif C_SEW <= ta < C_BAL or C_LAST <= ta < C_PACK:                            # ---- Dachkammer
            an = self.an2; last = ta >= C_LAST; day = 0.0 if last else 1 - ramp(ta, 1197.0, 1199.0)
            e = dict(inner); e["sunCol"] = tuple(mix(a, b, day) for a, b in zip(inner["sunCol"], (0.75, 0.78, 0.80))); e["skyCol"] = tuple(mix(a, b, day) for a, b in zip(inner["skyCol"], (0.42, 0.46, 0.52))); R.env.update(**e)
            R.lights = [(an["lampe"], 8.0, tuple(c * (1.0 - 0.75 * day) for c in orte.WARM)), ((2.1, 2.9, 1.9), 7.0, tuple(c * day for c in (0.75, 0.85, 1.0)))]
            R.begin(cam, fog=0.0); R.draw(self.attic, glow=G(1203.6, 1206.6, 0.10, (1.0, 0.9, 0.7)))
            R.draw(self.sky_win, emis=1.0, tint=(*[mix(a, b, day) for a, b in zip((0.05, 0.08, 0.16), (0.62, 0.78, 1.0))], 1.0), lit=0)
            R.draw(self.spools, glow=G(1200.9, 1203.3, 0.6))
            Mn = np.eye(4); Mn[:3, 3] = (an["maschine"][0] + 0.155, an["maschine"][1], 0.785 + 0.02 * (1 + math.sin(ta * 55.0))); R.draw(self.needle, Mn, glow=G(1251.0, 1253.6, 0.9))
            hk = (22, 0) if ta >= 1251.0 else (21, 54) if last else (15, 10) if ta < 1198.0 else (2, 40)
            R.line(self.hands[hk], (0.08, 0.08, 0.10), 3.0, 1.0, 0.0)
            ck = cam.px((0.03, 1.8, 1.78))
            if last:
                if ck: o.text((ck[0], ck[1] - 62), "10 P.M." if ta >= 1251.0 else "ALMOST 10 P.M.", "Inter-Bold.otf", 22, AMBER if ta >= 1251.0 else TEXT, P(C_LAST + 0.5, C_PACK - 0.4), "m", 2.0)
                low("THE BALLOON ISN'T FINISHED", P(C_LAST + 0.4, 1248.4), RED, 34); low("THE FINAL STITCH", P(1251.2, C_PACK - 0.4), AMBER, 38)
            else:
                if ck: o.text((ck[0], ck[1] - 62), "DAY" if ta < 1198.0 else "NIGHT", "Inter-Bold.otf", 22, TEXT, P(1196.8, 1203.3), "m", 3.0)
                o.tag(self.kg, "GÜNTER", P(C_SEW + 0.5, 1196.6), -150, -80, 24, TEXT, sub="called in sick – officially: his stomach")
                o.tag(self.spool_p, "MORE THAN 6 KM OF THREAD", P(1200.9, 1203.4), 150, -150, 30, AMBER)
            o.note("Attic, sewing machine and figure are generic models – not the real room or person · fabric colours assumed", P((C_LAST if last else C_SEW) + 0.6, (C_PACK if last else C_BAL) - 0.4, 0.4, 0.4))
        elif C_RADIO <= ta < C_SEP:                                                   # ---- Westradio
            an = self.an; R.env.update(**inner); rp = self.radio_p
            R.lights = [((0.45, 3.0, 1.5), 5.5, tuple(c * 0.9 for c in orte.WARM)), ((rp[0] + 0.3, rp[1] - 0.3, 0.95), 2.6, (1.0, 0.70, 0.35)), (an["lampe"], 9.0, tuple(c * 0.25 for c in orte.WARM))]
            R.begin(cam, fog=0.0); R.draw(self.room); R.draw(self.listen); R.draw(self.radio, glow=G(C_RADIO + 0.5, 1229.2, 0.3))
            for i, wv in enumerate(self.waves):
                u = (ta * 0.7 - i * 0.25) % 1.0; R.line(wv, AMBER, 2.0, 0.8 * math.sin(math.pi * u) * P(C_RADIO + 0.6, C_SEP - 0.4), 1.6, depth=False)
            low("THEY SECRETLY LISTEN TO WEST GERMAN RADIO", P(C_RADIO + 0.5, 1229.2, 0.3, 0.2), TEXT, 34); low("A WEATHER REPORT FOR GLIDER PILOTS", P(1229.4, 1231.9, 0.3, 0.2), AMBER, 34)
            low("AND THEY WAIT", P(1232.0, 1233.2, 0.3, 0.2), TEXT, 34); low("WHILE THE STASI KEEP CHECKING PRESCRIPTIONS", P(1233.4, C_SEP - 0.4), RED, 34)
            o.note("Interior, radio and figures are generic models – not the real room or people", P(C_RADIO + 0.6, C_SEP - 0.4, 0.4, 0.4))
        else: self.f_haus(ta, cam, o, P, G, head, low)
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

    def f_haus(self, ta, cam, o, P, G, head, low):
        """Vor dem Haus: Groessenvergleich und 1.250 m2, der gedachte Ballon, Blick zum Himmel, 15. September, Verladen."""
        R = self.R; sep = C_SEP <= ta < C_LAST; fl = max(pulse(ta, 1237.0, 1237.35, 0.05, 0.25), pulse(ta, 1238.5, 1238.9, 0.05, 0.3), 0.0) if sep else 0.0
        R.env.update(sunDir=(-0.35, -0.45, 0.82), sunCol=tuple(c * (1 + 1.6 * fl) for c in (0.50, 0.60, 0.85)), skyCol=tuple(c * (1 + 1.2 * fl) for c in (0.20, 0.25, 0.37)), gndCol=(0.04, 0.05, 0.07), stars=1.0 - (ramp(ta, C_SEP, C_SEP + 0.1) * (1 - ramp(ta, 1239.5, 1242.0)) if sep else 0.0))
        R.lights = [((9.5, -3.7, 4.3), 17.0, (1.0, 0.82, 0.55)), ((HX, HY - 4.6, 2.5), 7.0, (1.0, 0.75, 0.45))]
        if ta >= C_PACK: R.lights.append(((-7.2, -5.2, 2.6), 7.0, (0.9, 0.8, 0.6)))
        R.begin(cam, fog=0.0035); R.draw(self.set)
        sewing = C_BAL <= ta < C_PACK
        if sewing: R.draw(self.attic_win, emis=1.0 + (0.6 * P(1242.9, C_LAST) if sep else 0.0))
        wind = 0.0
        if ta < C_BUY:                                                                # ---- groesser als alles zuvor, 1.250 m2
            a_o = P(C_OUT + 0.3, C_BUY, 0.5, 0.3); a_n = P(1156.3, C_BUY, 0.9, 0.3)
            Mo = np.diag([SC, SC, SC, 1.0]); Mo[:3, 3] = (B_OLD[0], B_OLD[1], mo.MOUTH_Z * (1 - SC)); Mn = np.eye(4); Mn[:3, 3] = (B_NEW[0], B_NEW[1], 0.0)
            for e in self.env: R.draw(e, Mo, alpha=0.30 * a_o, lit=0, tint=(0.30, 0.38, 0.52, 1.0), depth_write=False)
            for e in self.env: R.draw(e, Mn, alpha=0.50 * a_n, emis=0.8, depth_write=False)
            n = int(self.carpet_n * ramp(ta, 1157.9, 1160.6))
            if n > 0: R.draw(self.carpet, count=n - n % 6, emis=1.0)
            top = lambda b, s: (b[0], b[1], (mo.MOUTH_Z + mo.ENV_H * s) if s == 1.0 else mo.MOUTH_Z * (1 - s) + (mo.MOUTH_Z + mo.ENV_H) * s)
            o.tag(top(B_OLD, SC), "THE BALLOON FOR FOUR", a_o * (1 - ramp(ta, 1157.6, 1158.2)), -90, -40, 22, TEXT_DIM); o.tag(top(B_NEW, 1.0), "THE ONE THEY NEED NOW", a_n * (1 - ramp(ta, 1157.6, 1158.2)), 70, -30, 24, AMBER)
            o.tag((HX, HY, 9.4), "A HOUSE, FOR SCALE", P(1156.6, 1157.8), -120, -60, 20, TEXT_DIM)
            o.tag((CARPET[1], CARPET[2], 0.2), "1,250 M² OF FABRIC", P(1158.2, C_BUY - 0.3), -40, 62, 44, AMBER, sub="about 50 m × 25 m, laid out flat", fnt="InterDisplay-Bold.otf")
            o.note("House and balloons are generic models, shown for scale · size of the earlier balloon assumed · the fabric was never laid out like this", P(C_OUT + 0.6, C_BUY - 0.4, 0.4, 0.4))
        elif ta < C_SKY:                                                              # ---- der Flickenballon (gedacht)
            a_n = P(C_BAL + 0.2, C_SKY, 0.8, 0.3); Mn = np.eye(4); Mn[:3, 3] = (B_NEW[0], B_NEW[1], 0.0)
            R.draw(self.platform, Mn, alpha=0.9999 * a_n)
            for e in self.env: R.draw(e, Mn, alpha=0.72 * a_n, emis=0.95, depth_write=False)
            a = P(1207.0, C_SKY - 0.3); tp, bt = cam.px((B_NEW[0] + 12.5, B_NEW[1], mo.MOUTH_Z + mo.ENV_H)), cam.px((B_NEW[0] + 12.5, B_NEW[1], 0))
            if a > 0 and tp and bt:
                o.line([(tp[0], tp[1]), (bt[0], bt[1])], TEXT, 2.0, a); o.line([(tp[0] - 10, tp[1]), (tp[0] + 10, tp[1])], TEXT, 2.0, a); o.line([(bt[0] - 10, bt[1]), (bt[0] + 10, bt[1])], TEXT, 2.0, a)
                o.text((tp[0] + 26, (tp[1] + bt[1]) / 2 - 44), "25 M TALL", "InterDisplay-Bold.otf", 46, TEXT, a, "l", 1.0); o.text((tp[0] + 26, (tp[1] + bt[1]) / 2 + 14), "4,000 M³", "InterDisplay-Bold.otf", 46, AMBER, P(1208.6, C_SKY - 0.3), "l", 1.0)
            o.tag((HX + 0.4, HY - 4.1, 7.0), "the attic", P(C_BAL + 0.6, C_SKY - 0.4), -90, -70, 20, TEXT_DIM)
            o.note("Shown inflated only for scale – this balloon had never been inflated · house: generic model · colours and panels assumed", P(C_BAL + 0.6, C_SKY - 0.4, 0.4, 0.4))
        elif ta < C_WIND:                                                             # ---- Blick zum Himmel: es fehlt der Wind
            R.draw(self.sky_men, glow=G(C_SKY + 0.4, 1213.2, 0.18))
            low("ONE THING IS STILL MISSING", P(C_SKY + 0.5, C_WIND - 0.4), TEXT, 34)
            o.note("House and figures are generic models · houses chosen at random – not the real addresses", P(C_SKY + 0.6, C_WIND - 0.4, 0.4, 0.4))
        elif sep:                                                                     # ---- 15. September: Gewitter zieht durch, dann Nordwind
            wind = ramp(ta, 1239.6, 1241.2); R.draw(self.sep_all)
            sh = 34.0 * (ta - 1233.0); D = []
            for x, y, z, r in self.cloud: D.append([x, y - sh, z, r, 0.09 + 0.35 * fl, 0.10 + 0.38 * fl, 0.14 + 0.45 * fl])
            R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0)
            for k, b in enumerate(self.bolt): R.line(b, (0.85, 0.9, 1.0), 3.0, max(pulse(ta, (1237.0, 1238.5)[k], (1237.3, 1238.85)[k], 0.04, 0.2), 0.0), 3.0, depth=False)
            for i, wl in enumerate(self.winds):
                u = ((ta * 0.30 + i * 0.37) % 1.0) * 1.35; R.line(wl, AMBER, 5.0, 0.8 * wind * (1 - 0.5 * P(1243.0, C_LAST)), 2.2, to=min(u, 1.0), frm=max(u - 0.35, 0.0))
            head("15 SEPTEMBER 1979", P(C_SEP + 0.4, C_LAST - 0.4), "A THUNDERSTORM PASSES THROUGH" if ta < 1239.8 else "THE FORECAST FROM THE WEST: STEADY WIND FROM THE NORTH", TEXT, 46)
            q = cam.px((0, 150, 24)); a = wind * P(1239.8, C_LAST - 0.4)
            if q and a > 0: o.text((q[0], q[1] - 40), "NORTH", "Inter-Bold.otf", 22, AMBER, a, "m", 4.0)
            o.text((X0 - 2, 92 + 46 + 14 + 44), "JUST ONE PROBLEM: THE BALLOON ISN'T FINISHED", "Inter-Bold.otf", 30, RED, P(1243.0, C_LAST - 0.4), "l", 3.0)
            o.tag((HX + 0.4, HY - 4.1, 7.0), "the attic: still sewing", P(1243.4, C_LAST - 0.4), 120, -60, 22, AMBER)
            o.note("House and figures are generic models · storm and wind streaks are schematic", P(C_SEP + 0.6, C_LAST - 0.4, 0.4, 0.4))
        else:                                                                         # ---- das Paket wird verladen
            R.draw(self.pack, glow=G(1255.8, 1258.2, 0.12))
            o.tag(self.pack_p, "THE BALLOON", P(C_PACK + 0.6, 1258.2), 90, -110, 28, AMBER, sub="never inflated · never tested" if ta > 1255.8 else None)
            low("NOBODY KNOWS IF IT'LL HOLD", P(1258.3, A1, 0.3, 0.3), RED, 36)
            o.note("House, car, figures and the folded envelope are generic models – not the real place or people", P(C_PACK + 0.6, A1 - 0.3, 0.4, 0.3))
        if C_SKY <= ta < C_LAST:                                                      # Rauch aus dem Schornstein: steigt gerade auf / wird nach Sueden getrieben
            D = []
            for k in range(14):
                u = (ta * 0.16 + k / 14.0) % 1.0; D.append([CHIM[0] + 0.5 * math.sin(k * 2.3 + ta * 0.7) * u, CHIM[1] - wind * 26.0 * u ** 0.8 + 0.4 * math.sin(k * 1.7) * u, CHIM[2] + (13.0 - 9.0 * wind) * u, 0.35 + 1.5 * u, 0.30, 0.32, 0.37])
            R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=0.55 * (1 - 0.0), lit=0, alpha=0.5)

    def f_buy(self, ta, cam, o, P, low, fade):
        """Karte: der Wagen faehrt aus Poessneck hinaus, dann das ganze Land – jede Fahrt ein Licht auf der Strasse, jeder Kauf ein Punkt."""
        R, U = self.R, self.U; d = cam.dist; ld = math.log10(d); zs = 1.0 + 1.2 * ramp(ld, 3.9, 4.4)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0); R.lights = []
        R.begin(cam, zs=zs, z0=0.0); U.ground(); R.draw(self.t_near)
        nearA = 1 - ramp(ld, 3.95, 4.25)
        if nearA > 0:
            R.draw(self.houses, alpha=min(nearA, 0.9999) if nearA < 1 else 1.0, glow=tuple(0.22 * c for c in (1.0, 0.78, 0.46)))
            R.line(self.roads_big, (0.62, 0.58, 0.48), 2.0, 0.6 * nearA, 0.6); R.line(self.roads_small, (0.45, 0.43, 0.38), 1.2, 0.35 * nearA * (1 - ramp(ld, 3.6, 3.9)), 0.5)
        U.draw(cam, ta=ta, tint=0.16, lights=1.0 - 0.6 * ramp(ld, 5.0, 5.6))
        R.line(self.L_drive, AMBER, 3.4, 0.85 * (1 - ramp(ld, 4.9, 5.3)), 1.8, to=float(np.interp(ta, *self.s_t)) / self.dlen, depth=False)
        # Fahrten ueber das Land
        D = []
        for tr in self.trips:
            if tr["near"] or ta < tr["t0"]: continue
            u = ramp(ta, tr["t0"], tr["t1"]) if tr["t1"] > tr["t0"] else 1.0
            R.line(tr["line"], AMBER, 2.2, 0.32 + 0.5 * (1 - ramp(ta, tr["t1"], tr["t1"] + 1.5)), 1.5, to=u, depth=False)
            if u < 1.0:
                p, _ = umland.along(tr["P3"], u * tr["km"] * 1000.0); D.append([p[0], p[1], 900.0, d / 210.0, 1.0, 0.9, 0.6])
        n = int((self.buy[:, 2] <= ta).sum())
        if n > 0 or D:
            sel = self.buy[:, 2] <= ta; age = ta - self.buy[sel, 2]; pop = 1.0 + 1.2 * np.clip(1 - age / 0.8, 0, 1); size = np.clip(d / 230.0, 120.0, 3400.0)
            if n > 0: D += np.concatenate([self.buy[sel, :2], np.full((n, 1), 800.0), (size * pop)[:, None], self.bcol[sel]], 1).tolist()
            R.ctx.disable(moderngl.DEPTH_TEST); R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=0.8, lit=0, zs=1.0); R.ctx.enable(moderngl.DEPTH_TEST)
        # der Wagen (vergroessert, damit er auf der Karte zu sehen ist)
        ca = 1 - ramp(ld, 4.6, 5.0)
        if ca > 0 and ta < 1177.5:
            p, ang = self.carpos(ta); s = max(d / 95.0, 1.0); M = umland.place(p[0], p[1], p[2] * zs + 0.4 * s, ang, s)
            R.lights = []; R.draw(self.car, M, zs=1.0, alpha=min(ca, 0.9999) if ca < 1 else 1.0, emis=1.6, glow=(0.20, 0.20, 0.18)); R.draw(self.beam, M, zs=1.0, alpha=0.11 * ca, lit=0, depth_write=False)
        # Schrift
        U.labels(o, cam, P(C_BUY + 0.5, C_SEW - 0.4), skip=("Pößneck",) if d > 60e3 else (), big=("Pößneck",))
        if d > 60e3:
            q = cam.px((PN[0], PN[1], 0)); a = P(1175.5, C_SEW - 0.4)
            if q: o.dot(q, 5, AMBER, a); o.text((q[0] - 14, q[1] - 13), "PÖSSNECK", "Inter-Bold.otf", 20, AMBER, a, "r", 2.0)
        for tr, lab in zip(self.near, ("A FEW METRES HERE", "A FEW METRES THERE", None)):
            if lab: o.tag((tr["xy"][0], tr["xy"][1], float(self.w.height(*tr["xy"])[0]) * zs), lab, pulse(ta, tr["t1"], min(tr["t1"] + 2.4, 1174.6), 0.25, 0.4), 80, -70, 26, AMBER)
        o.picture("e-einkauf", ta, C_BUY + 0.5, 1169.6, "r", 800, 150, "BUY A LOT OF FABRIC – AND SOMEONE WILL NOTICE")
        for i, (s, c, tt) in enumerate(CHIPS):
            a = P(tt, C_SEW - 0.4); y = 792 + 44 * i
            if a > 0: o.plate((X0, y, X0 + 28, y + 28), a, tuple(int(255 * min(v * 1.1 + 0.15, 1.0)) for v in c), (200, 200, 200), 4); o.text((X0 + 44, y - 3), s, "Inter-Bold.otf", 24, TEXT, a, "l", 3.0)
        o.text((X0, 792 - 48), "ANY COLOUR THAT'S ON THE SHELF", "Inter-SemiBold.otf", 20, TEXT_DIM, P(1182.0, C_SEW - 0.4), "l", 3.0)
        o.text((1610, 470), "EVERY DOT IS", "InterDisplay-Bold.otf", 40, AMBER, P(1185.2, C_SEW - 0.4), "m", 2.0); o.text((1610, 522), "ONE PURCHASE", "InterDisplay-Bold.otf", 40, AMBER, P(1185.2, C_SEW - 0.4), "m", 2.0)
        o.note("Dots and trips are symbolic (larger East German towns) – the actual shops are not documented here · roads: today's map (OSM, Natural Earth) · car not to scale", P(C_BUY + 0.6, C_SEW - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    def f_wind(self, ta, cam, o, P, head, low, fade):
        """Karte nach Sueden: der Wind muss aus Norden kommen – sonst traegt er sie tiefer ins Land."""
        R, U = self.R, self.U; d = cam.dist; zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0); R.lights = []
        R.begin(cam, zs=zs, z0=0.0); U.ground(); R.draw(self.t_near); U.draw(cam, ta=ta, tint=0.16)
        good = P(1216.9, 1222.9, 0.4, 0.4); bad = P(1223.0, C_RADIO, 0.3, 0.3)
        for i in range(9):
            u = ((ta * 0.22 + i * 0.37) % 1.0) * 1.3
            if good > 0: R.line(self.wn[i], AMBER, 4.5, good, 2.6, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
            if bad > 0: R.line(self.ws[i], RED, 4.5, bad, 2.6, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
        a = P(C_WIND + 0.6, C_RADIO - 0.4); U.labels(o, cam, a, big=("Pößneck",))
        o.tag((self.bp[0], self.bp[1], (self.bp[2] + 40.0) * zs), "THE BORDER", a, 190, 50, 28, RED)
        head("THE WIND", P(C_WIND + 0.3, C_RADIO - 0.4), "IT HAS TO BLOW FROM THE NORTH", AMBER, 56)
        low("OTHERWISE IT CARRIES THEM DEEPER INTO THE COUNTRY", P(1220.6, C_RADIO - 0.4, 0.3, 0.4), RED, 32)
        o.note("Terrain: Mapzen terrain tiles · roads: today's map · wind arrows are schematic", P(C_WIND + 0.6, C_RADIO - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

X0 = 98

if __name__ == "__main__":
    run(Dritter())
