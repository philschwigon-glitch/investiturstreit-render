"""Der erste Ballon (10:40-12:37 der Aufnahme), Fassung 2: Rueckfahrt nach Poessneck, Naehen in der Dachkammer, Verladen bei Nacht,
Fahrt nach Sueden (Strassennetz OSM heute), Lichtung, Steinbruch, der Schatten, Flucht, Verbrennen im Ofen, Stoffproben am
Esstisch, Fahrt nach Leipzig (Deutschlandkarte), Einkauf als "Segelclub", der Scheck.
Alle Nahszenen sind Sinnbilder (allgemeine Modelle, keine echten Raeume, Orte oder Personen) und im Bild so gekennzeichnet."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
import innen as I, orte, umland as U
from c08_rechnung import Karte, Rechnung, laden, ballen, stapel, verkaeuferin, STOFF1, NOTE_IN

A0, A1 = 640.4, 756.8
C_SEW, C_NIGHT, C_SEW2, C_LOAD, C_MAP, C_CLEAR, C_QUARRY, C_SHADOW, C_FLEE, C_LOST = 642.2, 646.5, 649.3, 656.2, 658.7, 666.8, 675.8, 682.6, 686.8, 694.0
C_ROOM, C_STOVE, C_TEST, C_MAP2, C_SAIL, C_CHECK = 701.9, 708.2, 718.0, 736.2, 748.8, 752.8
CUTS = (C_SEW, C_NIGHT, C_SEW2, C_LOAD, C_MAP, C_CLEAR, C_QUARRY, C_SHADOW, C_FLEE, C_LOST, C_ROOM, C_STOVE, C_TEST, C_MAP2, C_SAIL, C_CHECK)
AM = (1.0, 0.62, 0.18)
SC = 0.8
CLOTH = STOFF1[0]                               # erster Stoff (Farbe angenommen)
TAFT = [(0.70, 0.22, 0.18), (0.20, 0.36, 0.60), (0.80, 0.62, 0.20), (0.24, 0.50, 0.40), (0.78, 0.76, 0.70), (0.52, 0.24, 0.44), (0.84, 0.44, 0.20), (0.30, 0.58, 0.66)]
NIGHT_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.36, 0.52), skyCol=(0.16, 0.19, 0.28), gndCol=(0.04, 0.05, 0.07), stars=1.0)
FIRE = (1.0, 0.52, 0.20)

# ------------------------------------------------------------------------------------------------ Bausteine
def plain_envelope(gores=40):
    """Huelle des ersten Ballons, Bahn fuer Bahn (Form und Farbe angenommen)."""
    prof = mo.profile(); a = np.linspace(0, 2 * math.pi, gores + 1); T = []; C = []
    for g in range(gores):
        c = np.array(STOFF1[g % 2 * 2]) * (0.92 + 0.08 * (g % 3) / 2)
        for r in range(len(prof) - 1):
            p = lambda rr, aa: (prof[rr, 0] * math.cos(a[aa]), prof[rr, 0] * math.sin(a[aa]), prof[rr, 1])
            q = [p(r, g), p(r, g + 1), p(r + 1, g + 1), p(r + 1, g)]
            T += [[q[0], q[1], q[2]], [q[0], q[2], q[3]]]; C += [c, c]
    return Geo().tris(np.array(T), np.array(C), 0.12)

def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

def tree_row(rng, x, y, z=0.0, lo=13, hi=21):
    return [x, y, z, rng.uniform(lo, hi), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))]

def boden(x0, x1, y0, y1, step, col, rng, amp=0.2, var=0.14, z=0.0):
    """Unebener Boden mit fleckiger Farbe."""
    xs = np.arange(x0, x1 + step / 2, step); ys = np.arange(y0, y1 + step / 2, step); X, Y = np.meshgrid(xs, ys)
    from scipy.ndimage import gaussian_filter
    Z = z + amp * gaussian_filter(rng.normal(0, 1, X.shape), 1.5) * 2.5; P = np.stack([X, Y, Z], -1)
    Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    nz = gaussian_filter(rng.normal(0, 1, (len(ys) - 1, len(xs) - 1)), 1.0).reshape(-1) * 2.0
    C = np.array(col)[None] * (1 + var * nz[:, None] + 0.04 * rng.normal(0, 1, (len(Q), 1)))
    return Geo().quads(Q, np.clip(C, 0, 1).astype(np.float32))

def rock(g, x, y, z, r, rng, col=(0.36, 0.35, 0.34)):
    f_ = rng.uniform(0.75, 1.1); s = Geo().sphere((0, 0, 0), 1.0, tuple(c * f_ for c in col), 0.0, 6, 4)
    I.add(g, s, I.tr(x, y, z + r * 0.3) @ I.rz(rng.uniform(0, 3)) @ I.sc(r * rng.uniform(0.8, 1.4), r * rng.uniform(0.7, 1.2), r * rng.uniform(0.45, 0.8)))

def lump(col, n=7, r=0.5, seed=1, cols=None):
    """Stoffhaufen aus flachen Buckeln, Fuss auf z=0."""
    g = Geo(); rng = np.random.default_rng(seed)
    for i in range(n):
        a = rng.uniform(0, 6.3); d = rng.uniform(0, 0.75) * r; c = np.array(col if cols is None else cols[i % len(cols)]) * rng.uniform(0.86, 1.08)
        s = Geo().sphere((0, 0, 0), 1.0, tuple(c), 0.0, 10, 6); k = rng.uniform(0.55, 1.0)
        I.add(g, s, I.tr(d * math.cos(a), d * math.sin(a), r * 0.32 * k) @ I.rz(a) @ I.sc(r * k, r * 0.75 * k, r * 0.42 * k))
    return g

def flamme(h=1.0, r=0.14):
    g = Geo(); g.revolve([(r * 0.4, 0.0), (r, 0.3 * h), (r * 0.6, 0.7 * h), (0.0, h)], 8, (1.0, 0.55, 0.16), 1.0, smooth=False)
    g.revolve([(r * 0.25, 0.0), (r * 0.5, 0.25 * h), (0.0, 0.6 * h)], 8, (1.0, 0.90, 0.60), 2.0, smooth=False); return g

def brenner():
    """Gasflasche mit Brennerrohr (allgemeines Modell); die Flamme tritt bei (0.75, 0, 0.95) nach +x aus."""
    g = Geo(); I.add(g, I.gas_bottle()); I.limb(g, (0, 0, 1.0), (0.0, 0, 1.12), 0.03, 0.03, (0.3, 0.3, 0.32), 6); I.limb(g, (0.0, 0, 1.10), (0.35, 0, 0.95), 0.012, 0.012, (0.15, 0.15, 0.16), 6)
    I.limb(g, (0.30, 0, 0.95), (0.75, 0, 0.95), 0.06, 0.075, (0.26, 0.27, 0.30), 10)
    for sy in (-0.2, 0.2): I.limb(g, (0.5, 0, 0.92), (0.55, sy, 0.0), 0.012, 0.012, (0.25, 0.25, 0.27), 6)
    return g

def fig(f, x, y, ang, z=0.0):
    s = Geo(); I.put(s, f, x, y, z, ang); return s

class Erster:
    name, out, DUR = "c09-erster", "probe-erster.mp4", A1 - A0

    def __init__(self):
        self.k = k = Karte(); self.R = R = k.R; rng = np.random.default_rng(21); um = k.um; w = k.w; px, py = orte.PN[0], orte.PN[1]
        tg = tree_geo(); self.penv = R.mesh(plain_envelope()); self.flame = R.mesh(flamme()); self.beam = R.mesh(I.beams()); self.rig = R.mesh(orte.gespann())
        self.dots = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((400, 7), np.float32))
        # ---- Karte: Rueckfahrt von Gera, Fahrt nach Sueden, Leipzig
        self.Lg = um.route(orte.PN, orte.GERA); self.Lgt = U.length(self.Lg); self.Lb = self.Lg[::-1].copy(); self.trail_g = R.lines(self.Lg + np.array([0, 0, 30.0], np.float32))
        bp = k.bp; self.spot = np.array([px, bp[1] + 10000.0]); self.Ls = Ls = um.route(orte.HAUS_W, self.spot); self.Lst = U.length(Ls); self.trail_s = R.lines(Ls + np.array([0, 0, 30.0], np.float32))
        self.spot3 = Ls[-1].astype(float); n = 60; xs = np.linspace(self.spot3[0], bp[0], n); ys = np.linspace(self.spot3[1], bp[1], n); self.L10 = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        ys = np.linspace(py, bp[1], 80); xs = np.linspace(px, bp[0], 80); self.Lbord = R.lines(np.stack([xs, ys, w.height(xs, ys) + 200.0], 1)); self.bkm = float(np.hypot(px - bp[0], py - bp[1]) / 1000)
        way = [(11.5936, 50.6944), (11.74, 50.74), (11.87, 50.735), (11.86, 50.89), (11.90, 50.97), (11.99, 51.10), (11.98, 51.20), (12.18, 51.29), (12.375, 51.34)]
        P = np.array([LL(*q)[:2] for q in way]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); u = np.linspace(0, s[-1], 400)
        from scipy.ndimage import gaussian_filter1d
        x = gaussian_filter1d(np.interp(u, s, P[:, 0]), 6.0, mode="nearest"); y = gaussian_filter1d(np.interp(u, s, P[:, 1]), 6.0, mode="nearest")
        self.Ll = np.stack([x, y, w.height(x, y) + 120.0], 1).astype(np.float32); self.Llt = U.length(self.Ll); self.trail_l = R.lines(self.Ll)
        self.d_lpz = float(np.hypot(orte.LEIPZIG[0] - px, orte.LEIPZIG[1] - py) / 1000)
        print("Poessneck -> Lichtung ueber die Strasse: %.1f km, Leipzig Luftlinie %.0f km, Grenze %.1f km" % (self.Lst / 1000, self.d_lpz, self.bkm), flush=True)
        # ---- Dachkammer
        g, an = orte.dachkammer(stoff=CLOTH, bahnen=STOFF1); self.an2 = an; iron = (0.10, 0.10, 0.11)
        for sx in (-0.5, 0.5):                                                               # Tretgestell unter dem Tisch
            x = 2.2 + sx
            for y0 in (1.62, 2.16): g.box((x - 0.015, y0, 0.0), (x + 0.015, y0 + 0.03, 0.71), iron)
            g.box((x - 0.012, 1.62, 0.10), (x + 0.012, 2.19, 0.13), iron); g.box((x - 0.012, 1.62, 0.44), (x + 0.012, 2.19, 0.47), iron)
            I.limb(g, (x, 1.64, 0.13), (x, 2.17, 0.44), 0.01, 0.01, iron, 5); I.limb(g, (x, 2.17, 0.13), (x, 1.64, 0.44), 0.01, 0.01, iron, 5)
        g.box((1.7, 1.88, 0.11), (2.7, 1.92, 0.14), iron)
        I.limb(g, (2.52, 1.9, 0.36), (2.38, 1.93, 0.78), 0.006, 0.006, (0.45, 0.32, 0.2), 5)                # Riemen
        g.box((0.02, 1.2, 1.25), (0.30, 2.4, 1.28), I.WOOD); g.box((0.05, 1.3, 1.28), (0.27, 1.75, 1.50), (0.42, 0.30, 0.20)); g.box((0.271, 1.34, 1.33), (0.275, 1.52, 1.46), (0.80, 0.74, 0.56), 0.5)   # Bord mit Radio
        g.box((0.271, 1.58, 1.36), (0.275, 1.70, 1.44), (0.25, 0.22, 0.2)); I.put(g, I.bottle((0.30, 0.30, 0.34)), 0.16, 2.0, 1.28); I.put(g, I.book((0.3, 0.4, 0.3)), 0.16, 2.22, 1.28, 0.2)
        uhr = Geo().revolve([(0.0, 0.0), (0.15, 0.0), (0.16, 0.03), (0.0, 0.035)], 18, (0.90, 0.88, 0.80), 0.3); I.add(g, uhr, I.tr(0.012, 0.75, 1.75) @ I.ry(math.pi / 2))
        g.box((0.05, 0.742, 1.75), (0.054, 0.758, 1.87), (0.1, 0.1, 0.1)); g.box((0.05, 0.75, 1.742), (0.054, 0.80, 1.758), (0.1, 0.1, 0.1))                  # Zeiger: halb zwei nachts (angenommen)
        g.box((0.012, 2.75, 1.25), (0.02, 3.05, 1.70), (0.86, 0.84, 0.76), 0.1); g.box((0.02, 2.77, 1.56), (0.024, 3.03, 1.68), (0.62, 0.22, 0.18))            # Wandkalender
        for i, c in enumerate(((0.7, 0.2, 0.2), (0.2, 0.3, 0.6), (0.8, 0.7, 0.3), (0.9, 0.9, 0.85))): g.revolve([(0.0, 0.0), (0.022, 0.0), (0.022, 0.05), (0.0, 0.05)], 8, c, center=(1.50 + 0.06 * i, 2.18, 0.758))
        g.revolve([(0.0, 0.0), (0.04, 0.0), (0.04, 0.24), (0.025, 0.27), (0.0, 0.27)], 10, (0.30, 0.42, 0.50), center=(3.0, 2.16, 0.758)); g.revolve([(0.0, 0.0), (0.035, 0.0), (0.04, 0.07), (0.0, 0.065)], 10, (0.86, 0.84, 0.78), center=(2.88, 2.05, 0.758))
        for i in range(5): g.revolve([(0.0, 0.0), (0.10, 0.0), (0.10, 1.5), (0.0, 1.5)], 10, tuple(np.array(STOFF1[i % 4]) * 0.95), center=(0.22 + 0.21 * (i % 2), 3.25 - 0.20 * i, 0.012), smooth=False)   # Ballen an der Wand
        I.put(g, I.cloth(1.9, 1.1, STOFF1[1], 0.07, 4, 20, 10), 2.9, 0.75, 0.0, 0.5); I.put(g, lump(CLOTH, 6, 0.55, 3, STOFF1), 1.1, 0.75)
        x, y, a = an["stuhl"]; I.put(g, I.cast("guenter", sit=True, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.25, nod=0.35), x, y + 0.04, 0, a); self.attic = R.mesh(g)
        g = Geo(); g.box((2.0, 1.56, 0.0), (2.4, 1.86, 0.025), (0.13, 0.13, 0.14)); g.box((2.18, 1.56, 0.02), (2.22, 1.60, 0.11), iron); self.pedal = R.mesh(g)
        wh = Geo()
        for a in np.linspace(0, math.pi, 4, endpoint=False): I.limb(wh, (0, -0.19 * math.cos(a), -0.19 * math.sin(a)), (0, 0.19 * math.cos(a), 0.19 * math.sin(a)), 0.008, 0.008, (0.16, 0.16, 0.17), 5)
        ring = Geo().revolve([(0.185, -0.015), (0.205, -0.015), (0.205, 0.015), (0.185, 0.015), (0.185, -0.015)], 28, (0.14, 0.14, 0.15), smooth=False); I.add(wh, ring, I.ry(math.pi / 2)); self.wheel = R.mesh(wh)
        self.heap = R.mesh(lump(CLOTH, 16, 1.0, 9, STOFF1)); self.mach_p = an["maschine"]
        # ---- Strasse bei Nacht (allgemeine Kulisse)
        g = Geo(); g.quads([[(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)]], (0.09, 0.12, 0.11))
        g.quads([[(-400, -12, 0.03), (400, -12, 0.03), (400, -5, 0.03), (-400, -5, 0.03)]], (0.17, 0.17, 0.19)); g.quads([[(-400, -5, 0.06), (400, -5, 0.06), (400, -3.4, 0.06), (-400, -3.4, 0.06)]], (0.24, 0.24, 0.25))
        tones = [(0.56, 0.52, 0.44), (0.50, 0.50, 0.48), (0.58, 0.48, 0.40), (0.46, 0.50, 0.50), (0.60, 0.56, 0.46)]; inst = []
        for i, hx in enumerate((-70, -47, -24, 0, 24, 47, 70)):
            I.put(g, I.house(9.0 if i % 2 else 8.2, 8.0, 5.6 if i != 2 else 5.0, tones[i % 5], (0.30, 0.17, 0.14) if i % 3 else (0.22, 0.20, 0.20), lit=(), garage=(hx == 0)), hx, 4.0)
            for x in np.arange(hx - 9.5, hx + 9.6, 1.9):                                      # Gartenzaun mit Tor
                if abs(x - hx) < 1.2: continue
                g.box((x - 0.04, -3.1, 0), (x + 0.04, -3.0, 0.95), (0.30, 0.28, 0.24)); g.box((x, -3.07, 0.3), (x + 1.9, -3.03, 0.38), (0.34, 0.32, 0.27)); g.box((x, -3.07, 0.7), (x + 1.9, -3.03, 0.78), (0.34, 0.32, 0.27))
            inst.append(tree_row(rng, hx + 11.5, 9 + rng.uniform(-2, 3), 0, 6, 9))
        self.lamps = []
        for lx in (-58, -13, 34, 81):
            I.limb(g, (lx, -4.2, 0), (lx, -4.2, 5.2), 0.06, 0.04, (0.30, 0.31, 0.33), 6); I.limb(g, (lx, -4.2, 5.2), (lx, -5.6, 5.5), 0.03, 0.03, (0.30, 0.31, 0.33), 6); g.sphere((lx, -5.6, 5.4), 0.16, (1.0, 0.86, 0.6), 2.2, 8, 6); self.lamps.append((lx, -5.6, 5.2))
        for _ in range(500):
            x, y = rng.uniform(-160, 160), rng.uniform(16, 110); inst.append(tree_row(rng, x, y))
        self.street = R.mesh(g); self.street_trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.box((-0.5, -0.36, 6.45), (0.5, -0.33, 7.55), (1.0, 0.80, 0.46), 2.6); g.box((-0.02, -0.38, 6.45), (0.02, -0.36, 7.55), (0.3, 0.26, 0.2)); g.box((-0.5, -0.38, 6.98), (0.5, -0.36, 7.02), (0.3, 0.26, 0.2)); self.attic_win = R.mesh(g)
        g = Geo(); I.put(g, lump(CLOTH, 9, 0.72, 4, STOFF1), -6.2, -8.0, 0.95)                      # Buendel auf dem Haenger, die beiden heben an
        I.add(g, fig(I.cast("peter", arms=((1.25, 0.5), (1.25, 0.5)), lean=0.18, step=0.3), -6.3, -9.25, math.pi / 2)); I.add(g, fig(I.cast("guenter", arms=((1.3, 0.4), (1.3, 0.4)), lean=0.15, step=-0.3), -6.0, -6.75, -math.pi / 2)); self.load = R.mesh(g)
        # ---- Lichtung
        cr = lambda th: 30 + 5 * math.sin(3 * th + 1) + 3 * math.sin(5 * th)
        g = boden(-150, 150, -150, 150, 3.0, (0.15, 0.22, 0.16), rng, 0.12, 0.16)
        inst = []
        while len(inst) < 1500:
            x, y = rng.uniform(-140, 140), rng.uniform(-140, 140); r = math.hypot(x, y); th = math.atan2(y, x)
            if r < cr(th) or (abs(y - 0.57 * x - (-2.0)) < 3.2 and x < -18): continue
            inst.append(tree_row(rng, x, y, 0, 13 if r > cr(th) + 8 else 7, 21 if r > cr(th) + 8 else 13))
        for _ in range(60):
            th = rng.uniform(0, 6.3); r = cr(th) - rng.uniform(1, 7); inst.append(tree_row(rng, r * math.cos(th), r * math.sin(th), 0, 1.0, 2.6))
        self.clear_trees = R.mesh(tg, np.array(inst, np.float32))
        for th, r in ((0.4, 22), (2.2, 24), (4.9, 23), (5.6, 20)):                                    # Baumstuempfe, Holzstapel
            g.revolve([(0.0, 0.0), (0.32, 0.0), (0.28, 0.45), (0.0, 0.46)], 9, (0.30, 0.22, 0.15), center=(r * math.cos(th), r * math.sin(th), 0.1))
        for row in range(3):
            for i in range(4 - row): I.limb(g, (14.0, -22.0 + (i + 0.5 * row) * 0.5, 0.35 + row * 0.42), (18.5, -21.2 + (i + 0.5 * row) * 0.5, 0.35 + row * 0.42), 0.24, 0.22, (0.34, 0.24, 0.16), 8)
        for _ in range(26): th = rng.uniform(0, 6.3); r = rng.uniform(8, 29); rock(g, r * math.cos(th), r * math.sin(th), 0.1, rng.uniform(0.15, 0.4), rng, (0.30, 0.31, 0.30))
        I.put(g, brenner(), -9.2, 0.0, 0.12); I.put(g, I.crate(), -11.0, -1.6, 0.1, 0.4); I.put(g, I.gas_bottle(), -11.2, 0.9, 0.1); g.sphere((-11.0, -1.6, 0.62), 0.09, (1.0, 0.85, 0.55), 3.0, 8, 6)
        I.add(g, fig(I.cast("peter", kneel=True, arms=((1.1, 0.5), (0.9, 0.7)), lean=0.2, nod=0.2), -9.7, -0.85, 0.5, 0.1))
        I.add(g, fig(I.cast("guenter", arms=((1.5, 0.4), (1.5, 0.4)), lean=0.1, nod=0.1), -7.6, 1.9, -1.2, 0.1))
        self.clearing = R.mesh(g); self.clear_car = U.place(-21.0, -13.5, 0.15, 0.52)
        # ---- Steinbruch
        g = boden(-150, 150, -150, 150, 3.0, (0.23, 0.23, 0.22), rng, 0.10, 0.12); rk = (0.36, 0.35, 0.34)
        def block(x0, x1, y0, y1, z0, z1):
            f_ = rng.uniform(0.82, 1.1); c = tuple(v * f_ for v in rk); g.box((x0, y0, z0), (x1, y1, z1), c)
            for z in np.arange(z0 + rng.uniform(0.8, 2.0), z1 - 0.3, rng.uniform(1.6, 2.6)): g.box((x0 - 0.06, y0 - 0.07, z), (x1 + 0.06, y0 + 0.5, z + rng.uniform(0.12, 0.3)), tuple(v * 0.72 for v in c))
        x = -60.0
        while x < 60:                                                                         # Nordwand in drei Stufen, in der Mitte die hohe Wand
            wd = rng.uniform(4.5, 8.0); mid = -11 < x + wd / 2 < 11
            if mid: block(x, x + wd, 16 + rng.uniform(-0.5, 0.5), 70, 0, 24 + rng.uniform(-0.6, 0.6))
            else:
                for tier, (yf, z0, z1) in enumerate(((16, 0, 8.5), (21.5, 8.5, 16.5), (27, 16.5, 24))): block(x, x + wd, yf + rng.uniform(-0.9, 0.9), 70, z0 - (1 if tier else 0), z1 + rng.uniform(-0.8, 0.8))
            x += wd
        y = -34.0
        while y < 16:                                                                         # Ostwand
            wd = rng.uniform(4.5, 8.0)
            for tier, (xf, z0, z1) in enumerate(((36, 0, 8.5), (41.5, 8.5, 16.5), (47, 16.5, 24))):
                f_ = rng.uniform(0.82, 1.1); c = tuple(v * f_ for v in rk); xx = xf + rng.uniform(-0.9, 0.9); g.box((xx, y, z0 - (1 if tier else 0)), (110, y + wd, z1 + rng.uniform(-0.8, 0.8)), c)
                for z in np.arange(z0 + 1.2, z1 - 0.3, 2.2): g.box((xx - 0.07, y - 0.05, z), (xx + 0.5, y + wd + 0.05, z + 0.2), tuple(v * 0.72 for v in c))
            y += wd
        for _ in range(520):                                                                  # Geroell am Wandfuss, Bloecke
            if rng.uniform() < 0.7: x, y = rng.uniform(-58, 36), 16 - abs(rng.normal(0, 2.2)) - 0.3
            else: x, y = 36 - abs(rng.normal(0, 2.2)) - 0.3, rng.uniform(-34, 16)
            if abs(x) < 4 and y > 10: continue
            rock(g, x, y, 0.1 + max(0, (y - 13.5)) * 0.5 if x < 33 else 0.1, rng.uniform(0.2, 0.9), rng)
        for _ in range(40): rock(g, rng.uniform(-45, 30), rng.uniform(-30, 10), 0.1, rng.uniform(0.2, 1.3), rng)
        for tier_y, z in ((18.5, 8.5), (24, 16.5)):
            for _ in range(60):
                x = rng.uniform(-58, 58)
                if abs(x) > 12: rock(g, x, tier_y + rng.uniform(0, 2), z, rng.uniform(0.2, 0.6), rng)
        I.put(g, mo.platform(), 0.0, 12.4, 0.1); I.put(g, I.crate(), 3.4, 9.6, 0.1, 0.3); g.sphere((3.4, 9.6, 0.62), 0.09, (1.0, 0.85, 0.55), 3.0, 8, 6); I.put(g, I.gas_bottle(), -2.6, 13.2, 0.1)
        inst = []
        while len(inst) < 1300:
            x, y = rng.uniform(-150, 150), rng.uniform(-150, 150)
            if -34 < x < 36 and y < 16: continue
            z = 24.0 if (y >= 30 and -60 < x < 60) or (x >= 50 and -34 < y < 16) else 0.0
            if z == 0 and ((y >= 15 and -62 < x < 62) or (x >= 35 and y < 18)): continue
            inst.append(tree_row(rng, x, y, z))
        self.quarry = R.mesh(g); self.quarry_trees = R.mesh(tg, np.array(inst, np.float32))
        self.ropes = R.lines([np.array([[sx * 5.5, 14.4, 21.0], [sx * 7.5, 17.0, 24.6]], np.float32) for sx in (-0.5, 0.5)] + [np.array([[0, 14.4, 22.6], [0, 17.0, 24.6]], np.float32)])
        g = Geo(); I.add(g, fig(I.cast("peter", arms=((2.3, 0.3), (2.3, 0.3)), nod=-0.3), -2.4, 11.4, 1.2, 0.1)); I.add(g, fig(I.cast("guenter", kneel=True, arms=((1.2, 0.5), (1.0, 0.6)), lean=0.15), 1.5, 11.6, 2.4, 0.1)); self.q_men = R.mesh(g)
        g = Geo(); f = I.cast("peter", arms=((0.15, 0.2), (1.25, 0.25)), turn=0.25, step=0.3); I.add(g, fig(f, -12.0, -5.2, math.pi - 0.05, 0.1)); I.add(g, fig(I.cast("guenter", kneel=True, arms=((1.2, 0.5), (1.0, 0.6)), lean=0.15, turn=1.2), 1.5, 11.6, 2.4, 0.1)); self.q_men2 = R.mesh(g)
        self.torch_p = (-12.55, -4.95, 1.42)
        g = Geo(); g.tris([[(0, 0, 0), (27, -2.4, -1.1), (27, 2.4, -1.1)], [(0, 0, 0), (27, -2.4, 0.9), (27, 2.4, 0.9)]], (0.95, 0.95, 0.85), 1.0); self.torch = R.mesh(g)
        g = Geo(); I.add(g, fig(I.figur(h=1.82, coat=(0.035, 0.035, 0.04), legs=(0.03, 0.03, 0.035), hair=(0.03, 0.03, 0.03)), -36.5, -7.0, 0.1, 0.1)); self.shadow = R.mesh(g); self.shadow_p = (-36.5, -7.0, 1.2)
        # ---- Waldweg (Flucht)
        g = boden(-320, 320, -90, 90, 3.0, (0.11, 0.15, 0.12), rng, 0.10, 0.14)
        g.quads([[(-320, -2.7, 0.55), (320, -2.7, 0.55), (320, 2.7, 0.55), (-320, 2.7, 0.55)]], (0.20, 0.19, 0.17))
        for sy in (-0.8, 0.8): g.quads([[(-320, sy - 0.25, 0.57), (320, sy - 0.25, 0.57), (320, sy + 0.25, 0.57), (-320, sy + 0.25, 0.57)]], (0.26, 0.25, 0.22))
        for _ in range(160): rock(g, rng.uniform(-300, 300), rng.choice((-1, 1)) * rng.uniform(2.8, 4.2), 0.5, rng.uniform(0.1, 0.3), rng, (0.26, 0.26, 0.25))
        inst = []
        while len(inst) < 2600:
            x, y = rng.uniform(-300, 300), rng.uniform(-85, 85)
            if abs(y) < 5.2: continue
            inst.append(tree_row(rng, x, y, 0.3))
        self.road = R.mesh(g); self.road_trees = R.mesh(tg, np.array(inst, np.float32)); self.RZ = 0.56
        self.bundle = R.mesh(lump(CLOTH, 9, 0.95, 4, STOFF1))
        self.torn = [R.mesh(I.cloth(4.6, 2.3, STOFF1[i], 0.10, 11 + i, 22, 10, stripes=STOFF1)) for i in range(2)]
        g = Geo(); I.add(g, fig(I.cast("peter", arms=((0.1, 0.2), (0.1, 0.2)), turn=0.0), -26.8, -1.3, math.pi, self.RZ)); I.add(g, fig(I.cast("guenter", kneel=True, arms=((1.0, 0.6), (0.8, 0.8)), lean=0.2, nod=0.3), -27.3, 1.5, math.pi + 0.7, self.RZ)); self.lost_men = R.mesh(g)
        # ---- Wohnzimmer: Proben am Tisch, Ofen
        g, an = orte.wohnzimmer(); self.an = an; tx, ty = an["tisch"][:2]; tz = 0.76
        g2 = Geo(); st = an["stuehle"]
        I.put(g2, I.cast("peter", sit=True, arms=((1.0, 0.8), (1.0, 0.8)), lean=0.2, nod=0.25), st[0][0] + 0.06, st[0][1], 0, st[0][2]); I.put(g2, I.cast("guenter", sit=True, arms=((0.95, 0.9), (0.6, 1.3)), lean=0.15, nod=0.2), st[2][0] - 0.06, st[2][1], 0, st[2][2])
        I.put(g2, I.cast("doris", arms=((0.4, 1.4), (0.4, 1.4)), nod=0.25), 3.25, 2.95, 0, -0.75); I.put(g2, I.cast("petra", sit=True, arms=((0.9, 0.9), (0.9, 0.9)), lean=0.1, nod=0.2), st[3][0] - 0.06, st[3][1], 0, st[3][2])
        self.room = R.mesh(g); self.room_people = R.mesh(g2)
        self.fy = [1.52, 2.0, 2.48]; self.fx = tx; self.fz = tz + 0.26; self.frames = []
        for y, col in zip(self.fy, (CLOTH, (0.16, 0.18, 0.24), TAFT[0])):
            f = Geo()
            for sx in (-1, 1):
                for sy in (-1, 1): f.box((tx + sx * 0.14 - 0.006, y + sy * 0.14 - 0.006, tz), (tx + sx * 0.14 + 0.006, y + sy * 0.14 + 0.006, tz + 0.27), (0.5, 0.5, 0.52))
            f.box((tx - 0.15, y - 0.15, tz + 0.255), (tx + 0.15, y + 0.15, tz + 0.262), col)
            f.revolve([(0.0, 0.0), (0.035, 0.0), (0.035, 0.012), (0.012, 0.012), (0.012, 0.09), (0.0, 0.09)], 8, (0.86, 0.84, 0.76), center=(tx, y, tz)); self.frames.append(R.mesh(f))
        self.cflame = R.mesh(flamme(0.06, 0.012)); self.dph = rng.uniform(0, 1, (3, 110)); self.dxy = rng.uniform(-1, 1, (3, 110, 2))
        g = Geo(); I.add(g, fig(I.cast("peter", kneel=True, arms=((1.25, 0.35), (1.0, 0.6)), lean=0.22, nod=0.15), 4.22, 4.12, -0.36)); I.put(g, I.cloth(0.5, 0.35, CLOTH, 0.03, 3, 8, 5), 4.50, 4.0, 0.42, -0.36); self.stove_man = R.mesh(g)
        self.pile = R.mesh(lump(CLOTH, 14, 0.6, 12, STOFF1)); self.pile_p = (4.3, 3.12)
        # ---- Laden in Leipzig, Scheck
        g, la = laden(TAFT, 7); self.la = la; self.shop = R.mesh(g); vx, vy, va = la["verk"]; k1, k2 = la["kunden"]; tx_, ty_, tz_ = la["theke"]
        g = Geo(); I.put(g, verkaeuferin(arms=((0.85, 0.9), (0.85, 0.9)), lean=0.10, nod=0.22, hair=(0.46, 0.32, 0.18)), vx - 0.2, vy - 0.25, 0, va)
        I.put(g, I.cast("guenter", arms=((0.15, 0.2), (0.7, 1.0)), nod=0.1, turn=0.2), k2[0] + 0.25, k2[1], 0, k2[2]); I.add(g, stapel(TAFT, 4, 1.3, 0.11, 5), I.tr(2.6, ty_ + 0.1, tz_)); self.shop_a = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", arms=((0.8, 0.8), (0.15, 0.2)), nod=0.08, turn=-0.15), k1[0], k1[1], 0, k1[2]); self.peter_a = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", arms=((0.2, 0.3), (1.05, 0.55)), lean=0.32, nod=0.35), 3.60, k1[1] - 0.05, 0, k1[2]); self.peter_b = R.mesh(g)
        cx, cy, cz = 3.62, 3.535, tz_ + 0.002; self.chk_p = (cx, cy, cz); g = Geo(); g.box((cx - 0.11, cy - 0.05, cz), (cx + 0.11, cy + 0.05, cz + 0.002), (0.80, 0.86, 0.78), 0.15)
        for dy, x0, x1 in ((0.025, -0.095, 0.02), (0.005, -0.095, 0.06), (-0.015, -0.095, 0.0)): g.box((cx + x0, cy + dy - 0.0015, cz + 0.002), (cx + x1, cy + dy + 0.0015, cz + 0.0026), (0.25, 0.28, 0.34))
        g.box((cx + 0.045, cy + 0.018, cz + 0.002), (cx + 0.10, cy + 0.04, cz + 0.0026), (0.60, 0.66, 0.70)); I.limb(g, (cx + 0.10, cy - 0.06, cz + 0.035), (cx + 0.055, cy - 0.032, cz + 0.004), 0.004, 0.002, (0.1, 0.1, 0.14), 6); self.cheque = R.mesh(g)
        g = Geo(); g.box((cx + 0.0, cy - 0.04, cz + 0.002), (cx + 0.095, cy - 0.027, cz + 0.003), (0.80, 0.10, 0.08), 1.0); self.sign = R.mesh(g)

    # ------------------------------------------------------------------ Bewegungen
    def s_sued(self, ta): return self.Lst * ease((ta - 659.0) / 6.4)
    def s_lpz(self, ta): return self.Llt * ease((ta - 737.2) / 4.6)
    @staticmethod
    def flee_x(ta):
        if ta < 690.6: return -120.0 + 26.0 * (ta - C_FLEE)
        u = min((ta - 690.6) / 2.0, 1.0); return -120.0 + 26.0 * 3.8 + 52.0 * (u - u * u / 2)

    def cam(self, ta):
        k = self.k; px, py, hp = orte.PN[0], orte.PN[1], k.hp; an, an2, la = self.an, self.an2, self.la
        if C_FLEE <= ta < C_LOST:
            x = self.flee_x(ta); u = ramp(ta, 690.6, 693.0); bx = self.flee_x(690.4) - 7.0
            return Cam((mix(x + 3.0, bx, u), mix(-3.2, -1.0, u), 1.6), mix(12.5, 14.0, u), 84 + 5 * math.sin((ta - C_FLEE) * 0.8) - 150 * 0 - 30 * u, 9 + 3 * u)
        if ta < C_SEW:                                                               # Kamera folgt dem Wagen bis vor das Haus
            u = ease((ta - A0) / (C_SEW - A0)); p = U.along(self.Lb, Rechnung.s_back(ta, self.Lgt))[0]
            return Cam((p[0], p[1], hp), math.exp(mix(math.log(42000), math.log(3200), u)), mix(8, -6, u), mix(42, 36, u))
        if C_MAP <= ta < C_CLEAR:
            u = ease((ta - 659.2) / 4.4); v = ease((ta - 662.8) / 3.6); p = U.along(self.Ls, self.s_sued(ta))[0]
            return Cam((p[0], p[1] - 5000 * v, hp), math.exp(mix(math.log(4800), math.log(34000), u)), mix(152, 178, u), mix(38, 33, u))
        cb = U.along(self.Lb, Rechnung.s_back(A0, self.Lgt))[0]; c1 = U.along(self.Ls, self.s_sued(661.2))[0]; sp = self.spot3
        mx, my = px + 30000, py + 150000; m2 = an2["mitte"]; lx, ly, lz = la["mitte"]; tx = an["tisch"][0]
        K = [(A0, (cb[0], cb[1], hp, 42000, 8, 42)), (C_SEW, (px + 200, py, hp, 3000, -6, 36)),
             (C_SEW, (m2[0], m2[1], m2[2], 7.6, -28, 21)), (C_NIGHT, (2.2, 1.8, 0.85, 3.7, -64, 15)),
             (C_NIGHT, (0, 2, 4.4, 50, -14, 7)), (C_SEW2, (0.4, 0, 6.6, 19, -3, 3)),
             (C_SEW2, (2.7, 1.9, 0.9, 6.6, -74, 25)), (C_LOAD, (2.6, 1.9, 0.9, 6.0, -38, 19)),
             (C_LOAD, (-5.0, -7.6, 1.2, 13, -40, 13)), (C_MAP, (-5.6, -7.8, 1.2, 9.5, -24, 10)),
             (C_MAP, (px + 300, py, hp, 4800, 152, 38)), (661.2, (c1[0], c1[1], hp, 9000, 170, 33)), (663.6, (px, (py + sp[1]) / 2 - 4000, hp, 54000, 180, 37)), (C_CLEAR, (sp[0], sp[1] - 3500, hp, 27000, 176, 31)),
             (C_CLEAR, (-4, 0, 1.5, 40, -32, 20)), (670.6, (-8.4, 0.4, 1.2, 12.5, 14, 10)), (C_QUARRY, (-5, 0, 1.5, 27, 32, 14)),
             (C_QUARRY, (0, 8, 9, 80, -16, 9)), (C_SHADOW, (0, 10, 9.5, 56, 8, 7)),
             (C_SHADOW, (-22, -4.4, 1.9, 24, -80, 6)), (C_FLEE, (-28, -5.6, 1.9, 15, -84, 5)),
             (C_LOST, (-30, 0, 1.5, 13, -70, 12)), (C_ROOM, (-37, 0, 1.9, 23, -86, 6)),
             (C_ROOM, (tx, 1.75, 0.98, 4.4, -38, 23)), (C_STOVE, (tx, 1.58, 1.0, 2.3, -54, 20)),
             (C_STOVE, (4.3, 3.5, 0.65, 4.3, 44, 17)), (713.2, (4.6, 3.75, 0.6, 2.9, 58, 12)), (C_TEST, (4.5, 3.7, 0.65, 3.6, 68, 15)),
             (C_TEST, (tx, 2.0, 1.0, 4.8, -34, 25)), (727.0, (tx, 2.0, 1.0, 3.1, -50, 22)), (C_MAP2, (tx, 2.2, 1.0, 2.5, -62, 20)),
             (C_MAP2, (px, py, hp, 30000, 0, 50)), (741.6, (mx, my, 0, 720000, 0, 68)), (743.6, (mx, my, 0, 720000, 0, 68)), (747.4, (px + 22000, py + 26000, 0, 250000, 4, 60)), (C_SAIL, (px + 22000, py + 26000, 0, 240000, 6, 60)),
             (C_SAIL, (lx + 1.9, ly - 0.1, lz + 0.1, 8.2, -42, 16)), (C_CHECK, (lx + 1.7, ly + 0.3, lz + 0.2, 6.8, -32, 13)),
             (C_CHECK, (self.chk_p[0], 3.55, 1.05, 3.4, -60, 26)), (755.6, (self.chk_p[0], self.chk_p[1], 0.95, 1.0, -82, 52)), (A1, (self.chk_p[0], self.chk_p[1], 0.95, 0.9, -86, 54))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def innen(self, cam, lamp, power=9.0, extra=()):
        R = self.R; R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.34, 0.46), skyCol=(0.17, 0.18, 0.24), gndCol=(0.05, 0.05, 0.07), stars=0.6)
        R.hide = 0.0; R.lights = [(lamp, power, orte.WARM)] + list(extra); R.begin(cam, fog=0.0)

    def aussen(self, cam, lights, hide=0.0, fog=0.004, dark=1.0):
        R = self.R; e = dict(NIGHT_ENV); e["sunCol"] = tuple(c * dark for c in e["sunCol"]); e["skyCol"] = tuple(c * dark for c in e["skyCol"]); R.env.update(**e)
        R.hide = hide; R.lights = list(lights); R.begin(cam, fog=fog)

    def rauch(self, i, y, through, ta, a=1.0):
        """Heissluft als Punkte: geht durch den Stoff (through) oder staut sich darunter."""
        u = (self.dph[i] + ta * 0.5) % 1.0; z0 = 0.76 + 0.10; top = self.fz
        if through: z = z0 + 0.62 * u; sp = 0.06 + 0.05 * u
        else: z = np.minimum(z0 + 0.62 * u, top - 0.012 - 0.02 * self.dph[(i + 1) % 3]); sp = 0.06 + 0.22 * np.clip((z0 + 0.62 * u - top) / 0.4, 0, 1)
        xy = self.dxy[i] * (sp if np.isscalar(sp) else sp[:, None]); kk = 0.0065 * np.sin(np.pi * u) ** 0.5 * a
        return np.stack([self.fx + xy[:, 0], y + xy[:, 1], z, kk, np.full(110, 1.0), np.full(110, 0.70), np.full(110, 0.34)], 1)

    def frame(self, t):
        R, k = self.R, self.k; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); an, an2, la = self.an, self.an2, self.la
        fade = min([1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.3, c + 0.3, 0.3, 0.3) for c in CUTS])      # kein Aufblenden: die Rueckfahrt kommt aus c08
        G = lambda a, b, kk=0.5: tuple(c * kk * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        cap = lambda s, a, col=TEXT, y=940, size=34: o.text((W / 2, y), s, "Inter-SemiBold.otf", size, col, a, "m", 0.5)
        flick = 0.85 + 0.15 * math.sin(ta * 23) * math.sin(ta * 7.3)
        if ta < C_SEW:                                                               # ---- zurueck nach Poessneck
            k.draw(cam, ta, glow=0.2); s = Rechnung.s_back(ta, self.Lgt); p, ang = U.along(self.Lb, s)
            R.line(self.trail_g, AMBER, 3.0, 0.9, 1.8, to=1 - s / self.Lgt, depth=False); k.wagen(cam, p, ang)
            k.um.labels(o, cam, big=("Pößneck",))
            o.note("Roads: today's map (© OpenStreetMap contributors) · the road actually taken is not known · street layout of Pößneck: today's map", 1 - ramp(ta, C_SEW - 0.5, C_SEW))
        elif ta < C_NIGHT or C_SEW2 <= ta < C_LOAD:                                  # ---- Dachkammer
            self.innen(cam, an2["lampe"], 8.5); R.draw(self.attic, glow=(0, 0, 0)); R.draw(self.pedal, glow=G(645.2, 646.6, 0.6))
            a = ta * 7.0; M = I.tr(2.56, 1.9, 0.36) @ I.rx(a); R.draw(self.wheel, M)
            if ta >= C_SEW2:
                s = 0.30 + 0.62 * ramp(ta, C_SEW2, 655.0); R.draw(self.heap, I.tr(3.6, 2.75, 0.0) @ I.sc(s, s, s), glow=G(654.4, C_LOAD, 0.18))
                cap("Strip after strip · for two weeks", pulse(ta, 649.6, 654.2, 0.3, 0.3)); cap("End of April: the shell is finished", pulse(ta, 654.5, C_LOAD - 0.25, 0.3, 0.3), AMBER)
            else:
                cap("A 40-year-old sewing machine" if ta < 645.3 else "A 40-year-old sewing machine – with a foot pedal", pulse(ta, 642.7, C_NIGHT - 0.25, 0.3, 0.3), TEXT, 960)
            o.note("Attic, sewing machine and figure are generic models – not the real room or person · fabric colour assumed", pulse(ta, (C_SEW if ta < C_NIGHT else C_SEW2) + 0.4, (C_NIGHT if ta < C_NIGHT else C_LOAD) - 0.4))
        elif ta < C_MAP:                                              # ---- Strasse bei Nacht / Verladen
            load = ta >= C_LOAD
            L = [(self.lamps[1], 16.0, (0.9, 0.74, 0.5)), (self.lamps[2], 16.0, (0.9, 0.74, 0.5)), (self.lamps[0], 16.0, (0.9, 0.74, 0.5))]
            if load: L = [((-6.5, -5.2, 2.4), 9.0, (0.8, 0.66, 0.46)), ((3.5, -8.0, 0.8), 14.0, (0.8, 0.76, 0.6)), (self.lamps[1], 16.0, (0.9, 0.74, 0.5))]
            self.aussen(cam, L, 0.0, 0.003, 1.5); R.draw(self.street); R.draw(self.street_trees)
            if not load: R.draw(self.attic_win, emis=0.9 + 0.1 * flick)
            else:
                M = U.place(-2.1, -8.0, 0.03, 0.0); R.draw(self.rig, M); R.draw(self.beam, M, alpha=0.12, lit=0, depth_write=False); R.draw(self.load)
            if not load: cap("At night, when the neighbours are asleep", pulse(ta, C_NIGHT + 0.3, C_SEW2 - 0.25, 0.3, 0.3), TEXT, 960)
            o.note("Generic street and houses – not the real address · figures are generic models", pulse(ta, (C_LOAD if load else C_NIGHT) + 0.4, (C_MAP if load else C_SEW2) - 0.4))
        elif ta < C_CLEAR:                                                           # ---- Karte: 30 km nach Sueden
            k.draw(cam, ta, glow=0.2); zs = k.zs(cam); s = self.s_sued(ta); p, ang = U.along(self.Ls, s)
            R.line(self.trail_s, AMBER, 3.0, 0.9 * ramp(ta, 659.0, 659.6), 1.8, to=s / self.Lst, depth=False); k.wagen(cam, p, ang, haenger=True)
            R.line(self.L10, (1.0, 0.86, 0.6), 2.6, ramp(ta, 663.4, 664.0), 1.8, to=ramp(ta, 663.6, 665.4), dash=350.0, depth=False)
            k.um.labels(o, cam, big=("Pößneck",), skip=() if d > 9000 else ("Pößneck",))
            sp = self.spot3; o.tag((sp[0], sp[1], sp[2] * zs), "A FOREST CLEARING", pulse(ta, 662.2, C_CLEAR - 0.3), -150, -70, 28, AMBER, sub="exact spot not known")
            q = cam.px(((sp[0] + k.bp[0]) / 2, (sp[1] + k.bp[1]) / 2, sp[2] * zs))
            if q: o.text((q[0] + 22, q[1] - 14), "only 10 km", "Inter-Bold.otf", 26, TEXT, pulse(ta, 664.2, C_CLEAR - 0.3), "l", 1.0)
            qb = k.grenzpunkt(cam, (0.62, 0.30))
            if qb: o.text((qb[0], qb[1]), "THE BORDER", "Inter-Bold.otf", 22, RED, pulse(ta, 663.4, C_CLEAR - 0.3), "m", 3.0)
            o.note("Roads: today's map (© OpenStreetMap contributors) · route and test site are not documented – shown 10 km from the border, as told", pulse(ta, C_MAP + 0.4, C_CLEAR - 0.4))
        elif ta < C_QUARRY:                                                          # ---- Lichtung: wie ein nasses Zelt
            burn = pulse(ta, 669.4, C_QUARRY, 0.5, 0.3) * flick
            self.aussen(cam, [((-11.0, -1.6, 1.0), 13.0, (1.0, 0.8, 0.5)), ((-7.4, 0, 1.3), 34.0, tuple(1.8 * burn * c for c in FIRE)), ((-13, -9, 1.5), 22.0, (0.7, 0.68, 0.56))], 9.0, 0.003, 1.5)
            R.draw(self.clearing); R.draw(self.clear_trees); R.draw(self.rig, self.clear_car); R.hide = 0.0; R.draw(self.beam, self.clear_car, alpha=0.05, lit=0, depth_write=False)
            lay = ramp(ta, C_CLEAR - 0.5, 668.6); puff = 0.05 + 0.09 * pulse(ta, 669.8, 674.6, 1.6, 1.8) * (0.8 + 0.2 * math.sin(ta * 2.2))
            M = np.zeros((4, 4)); M[3, 3] = 1; L_ = SC * (0.25 + 0.75 * lay); M[0, 2] = L_; M[1, 1] = SC; M[2, 0] = -puff * SC; M[0, 3] = -7.0 - mo.MOUTH_Z * L_; M[2, 3] = 10.0 * puff * SC + 0.22
            R.draw(self.penv, M, emis=0.4 + 1.2 * burn)
            if burn > 0.02: R.draw(self.flame, I.tr(-8.45, 0, 1.07) @ I.ry(math.pi / 2) @ I.sc(1.6, 1.6, 1.5 + 0.3 * flick), emis=3.0 * burn, lit=0)
            cap("It just lies there – like a wet tent", pulse(ta, 671.0, C_QUARRY - 0.25, 0.3, 0.3), TEXT, 960)
            o.note("Symbolic scene: clearing, burner and figures are generic models · shape and colour of the first balloon assumed", pulse(ta, C_CLEAR + 0.4, C_QUARRY - 0.4))
        elif ta < C_FLEE:                                                            # ---- Steinbruch, dann der Schatten
            sh = ta >= C_SHADOW; qb_ = (pulse(ta, 678.4, C_FLEE, 0.8, 0.3) * flick) * (0.35 if sh else 1.0)
            sweep = math.atan2(self.shadow_p[1] - self.torch_p[1], self.shadow_p[0] - self.torch_p[0]) + 0.34 * math.cos((ta - C_SHADOW) * 1.45) * (1 - ramp(ta, 685.2, 686.0)) if sh else 0.0
            hit = max(0.0, 1 - abs(sweep - math.atan2(self.shadow_p[1] - self.torch_p[1], self.shadow_p[0] - self.torch_p[0])) / 0.16) if sh else 0.0
            L = [((0, 12.2, 3.0), 46.0, tuple(2.0 * qb_ * c for c in FIRE)), ((3.4, 9.6, 1.0), 12.0, (1.0, 0.8, 0.5))]
            if sh: tp = self.torch_p; L.append(((tp[0] + 22 * math.cos(sweep), tp[1] + 22 * math.sin(sweep), 2.0), 26.0, (0.85, 0.85, 0.74)))
            self.aussen(cam, L, 0.0, 0.0015 if not sh else 0.004, 1.3 if sh else 2.0)
            R.draw(self.quarry); R.draw(self.quarry_trees); R.hide = 0.0
            hang = ramp(ta, C_QUARRY - 0.5, 678.6); hgt = SC * (0.2 + 0.8 * hang); M = np.diag([0.5 * SC, 0.14 * SC, hgt, 1.0]); M[1, 3] = 14.3; M[2, 3] = 23.2 - (mo.MOUTH_Z + mo.ENV_H) * hgt
            R.draw(self.penv, M, emis=0.4 + 1.1 * qb_); R.line(self.ropes, (0.7, 0.66, 0.56), 0.05, 0.9, 0.8, meters=True)
            if qb_ > 0.02: R.draw(self.flame, I.tr(0, 12.4, 2.4) @ I.sc(1.5, 1.5, 1.6 + 0.3 * flick), emis=3.0 * qb_, lit=0)
            if not sh: R.draw(self.q_men)
            else:
                R.draw(self.q_men2); tp = self.torch_p; R.draw(self.torch, I.tr(*tp) @ I.rz(sweep), alpha=0.045, lit=0, depth_write=False)
                R.draw(self.shadow, glow=tuple(c * (0.02 + 0.10 * hit) for c in (0.8, 0.85, 1.0)))
                o.picture("b-schatten", ta, 683.6, C_FLEE - 0.2, "r", 600, 150)
            cap("One more try – hanging down a rock face", pulse(ta, 676.2, C_SHADOW - 0.25, 0.3, 0.3), TEXT, 960)
            o.note("Symbolic scene: quarry, rock face and figures are generic models – the real place is not shown", pulse(ta, C_QUARRY + 0.4, C_FLEE - 0.4))
        elif ta < C_ROOM:                                                            # ---- Flucht auf dem Waldweg, der Ballon reisst
            lost = ta >= C_LOST; x = self.flee_x(min(ta, C_LOST)); z = self.RZ; M = U.place(x, 0, z, 0.0)
            L = [((x + 12, 0, 1.5), 30.0, (0.85, 0.82, 0.66)), ((x - 7.5, 0, 1.0), 7.0, (0.9, 0.12, 0.08))]
            if lost: L = [((-27.5, 0.2, 1.3), 10.0, (0.85, 0.78, 0.6)), ((x - 7.5, 0, 1.0), 9.0, (0.9, 0.12, 0.08))]
            self.aussen(cam, L, 4.5, 0.008 if not lost else 0.012, 1.3); R.draw(self.road); R.draw(self.road_trees); R.hide = 0.0
            if not lost or True: R.draw(self.rig, M); R.draw(self.beam, M, alpha=0.14, lit=0, depth_write=False)
            sl = ramp(ta, 690.4, 691.5); torn = ramp(ta, 691.2, 692.8); bx0 = x - 4.15; bx1 = self.flee_x(690.4) - 7.0
            if torn < 1:
                s_ = 1 - 0.5 * torn; R.draw(self.bundle, I.tr(mix(bx0, bx1, sl), 0.3 * sl, mix(z + 0.82, z + 0.05, sl)) @ I.sc(1.0, 1.0, s_), alpha=1.0 if torn <= 0 else 0.999 * (1 - torn) + 0.0005)
            if torn > 0:
                for i, sg in enumerate((-1, 1)):
                    R.draw(self.torn[i], I.tr(bx1 + sg * (0.4 + 1.5 * torn) + (-4.6 if sg < 0 else 0), 0.4 * sg, z + 0.02) @ I.rz(0.12 * sg), alpha=min(0.9999, torn) if torn < 1 else 1.0, glow=G(691.4, 693.8, 0.12))
            if lost: R.draw(self.lost_men)
            o.picture("b-flucht", ta, 687.4, 690.3, "r", 600, 150)
            cap("The balloon slides off the trailer – and tears apart", pulse(ta, 691.0, C_LOST - 0.25, 0.3, 0.3), TEXT, 960)
            cap("Was anyone really there?", pulse(ta, 694.4, 697.2, 0.3, 0.3), TEXT, 960); cap("From now on they can't be sure nobody saw them", pulse(ta, 697.4, C_ROOM - 0.25, 0.3, 0.3), RED, 960)
            o.note("Symbolic scene: forest road, car and figures are generic models", pulse(ta, C_FLEE + 0.4, C_ROOM - 0.4))
        elif ta < C_MAP2:                                                            # ---- Wohnzimmer: der Stoff, der Ofen, die Proben
            stove = C_STOVE <= ta < C_TEST; fire = 0.8 + 0.2 * math.sin(ta * 17) * math.sin(ta * 5.1)
            if stove: self.innen(cam, an["lampe"], 3.2, [((4.62, 3.9, 0.45), 4.6, tuple(2.4 * fire * c for c in FIRE))])
            else: self.innen(cam, an["lampe"], 9.0)
            R.draw(self.room)
            if stove:
                R.draw(self.stove_man); s = 1.0 - 0.62 * ramp(ta, 713.6, C_TEST - 0.3); R.draw(self.pile, I.tr(self.pile_p[0], self.pile_p[1], 0.01) @ I.sc(s, s, s), glow=G(708.4, 711.2, 0.2))
                cap("Months of wages – gone", pulse(ta, 708.5, 711.1, 0.3, 0.3), TEXT, 960); cap("Piece by piece. It takes weeks.", pulse(ta, 714.1, C_TEST - 0.25, 0.3, 0.3), TEXT, 960)
            else:
                R.draw(self.room_people); three = ramp(ta, 721.6, 723.0) if ta >= C_TEST else 0.0; D = []
                tight = ta >= C_TEST
                for i in range(3):
                    al = 1.0 if i == 0 else three
                    if al <= 0: continue
                    gl = G(704.2, 708.0, 0.35) if i == 0 else G(726.9, 729.3, 0.45) if i == 1 else G(730.0, C_MAP2, 0.5)
                    dim = (0.2, 0.2, 0.22, 0.55 * ramp(ta, 729.4, 730.2)) if i == 1 else (0, 0, 0, 0)
                    R.draw(self.frames[i], alpha=min(al, 0.9999) if al < 1 else 1.0, glow=gl, tint=dim)
                    R.draw(self.cflame, I.tr(self.fx, self.fy[i], 0.76 + 0.09), emis=2.5 * al, lit=0); D.append(self.rauch(i, self.fy[i], i == 0, ta, al))
                R.draw(R.instances(self.dots, np.concatenate(D)), emis=0.8, lit=0)
                if not tight: cap("Too porous – the hot air goes straight through", pulse(ta, 704.3, C_STOVE - 0.25, 0.3, 0.3), TEXT, 960)
                else:
                    cap("Umbrella fabric would be best" if ta < 729.4 else "Umbrella fabric would be best – too expensive", pulse(ta, 726.9, 730.2, 0.3, 0.3), TEXT, 960)
                    cap("Taffeta – thin, tight, synthetic" if ta > 733.0 else "Taffeta", pulse(ta, 730.5, C_MAP2 - 0.25, 0.3, 0.3), AMBER, 960)
                    cap("This time they test first", pulse(ta, 719.6, 723.6, 0.3, 0.3), TEXT, 960)
            o.note(NOTE_IN + " · test set-up and fabric colours are symbolic", pulse(ta, C_ROOM + 0.4, C_MAP2 - 0.4))
        elif ta < C_SAIL:                                                            # ---- Karte: nach Leipzig
            k.draw(cam, ta, glow=0.2, tint=0.16); zs = k.zs(cam); s = self.s_lpz(ta); p, ang = U.along(self.Ll, s)
            R.line(self.trail_l, AMBER, 3.6, 0.95 * ramp(ta, 737.2, 737.8), 2.0, to=s / self.Llt, depth=False); k.wagen(cam, (p[0], p[1], p[2] - 100.0), ang)
            R.line(self.Lbord, RED, 3.4, ramp(ta, 743.6, 744.2), 2.2, to=ramp(ta, 743.8, 745.4), depth=False)
            k.um.labels(o, cam, big=("Leipzig",) if ta > 739.0 else (), skip=("Pößneck", "Gera", "Halle", "Naumburg", "Altenburg", "Jena", "Neustadt (Orla)", "Kahla", "Triptis", "Ziegenrück"))
            k.um.labels(o, cam, only=("Pößneck",), big=("Pößneck",))
            q = cam.px((orte.LEIPZIG[0], orte.LEIPZIG[1], 120.0 * zs))
            if q: o.text((q[0] + 44, q[1] + 6), "160 km north (as told)", "Inter-SemiBold.otf", 20, TEXT, pulse(ta, 740.3, C_SAIL - 0.3), "l", 0.5)
            q = cam.px(((orte.PN[0] + k.bp[0]) / 2, (orte.PN[1] + k.bp[1]) / 2, 400.0 * zs))
            if q: o.text((q[0] - 18, q[1] - 12), "the border they want to reach: about 35 km", "Inter-SemiBold.otf", 20, TEXT, pulse(ta, 744.4, C_SAIL - 0.3), "r", 0.5)
            far = ramp(d, 300000, 500000) * pulse(ta, 739.6, 746.0, 0.6, 0.6)
            for nm, lo, la_, col in (("EAST GERMANY", 12.9, 52.75, (236, 170, 160)), ("WEST GERMANY", 9.1, 51.0, (170, 200, 235))):
                q = cam.px(LL(lo, la_))
                if q: o.text((q[0], q[1]), nm, "Inter-Bold.otf", 22, col, far * 0.85, "m", 5.0)
            o.note("Route drawn approximately along today's motorway · straight-line distance Pößneck–Leipzig is about %d km; “160 km” is the figure given in the narration · borders: today's federal states" % round(self.d_lpz), pulse(ta, C_MAP2 + 0.5, C_SAIL - 0.4))
        else:                                                                        # ---- Leipzig: "Segelclub", der Scheck
            chk = ta >= C_CHECK; self.innen(cam, la["lampe"], 11.0); R.draw(self.shop); R.draw(self.shop_a, glow=G(749.0, C_CHECK, 0.10))
            R.draw(self.peter_b if chk else self.peter_a); R.draw(self.cheque, glow=G(753.2, 754.6, 0.3) if chk else (0, 0, 0))
            if chk: R.draw(self.sign, emis=1.0 + 3.0 * pulse(ta, 754.6, A1 + 1, 0.4, 0.2), alpha=0.999 * ramp(ta, 754.0, 754.8) + 0.0005)
            else:
                o.picture("b-segelclub", ta, 749.0, C_CHECK - 0.2, "r", 640, 150)
                o.text((W / 2 - 330, 950), "“We're a sailing club. We need cloth for sails.”", "Inter-SemiBold.otf", 32, TEXT, pulse(ta, 749.2, C_CHECK - 0.25, 0.3, 0.3), "m", 0.5)
            if chk:
                cap("A cheque – with their name on it", pulse(ta, 754.2, A1, 0.3, 0.3), TEXT, 960)
            o.note("Leipzig store, counter, cheque and figures are generic models", pulse(ta, C_SAIL + 0.4, A1 - 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Erster())
