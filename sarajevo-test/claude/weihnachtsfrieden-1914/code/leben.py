"""Leben im Lechfeld-Modell: Kleinigkeiten, die von selbst geschehen (nicht vom Sprecher verlangt), passend zu Ort und Zeit (Oktober 1914).
PLAUSIBEL/ANGENOMMEN, soweit nicht anders vermerkt: Wanderschaeferei auf der Lechfeldheide, Herbstpfluegen und Vieh auf den Fluren westlich der Bahn,
Fuhrwerke auf der Chaussee, Zugverkehr am Bahnhof Lager Lechfeld, berittene Offiziere bei den Kolonnen, Dohlen am Wasserturm, Gaense und Kinder im Dorf
Graben, Doppeldecker ueber der Heide (Flugbetrieb im Lechfeld seit 1912 belegt; Flugzeugmuster angenommen). statisch() stellt feste Dinge ins Weltnetz,
Leben.zeichne() bewegt alles Uebrige nach der Szenenzeit t (Sekunden)."""
import math, numpy as np
import drei, innen as I, front, heimat
from drei import Geo

HOLZ = (0.33, 0.24, 0.15)

def pferd(col=(0.30, 0.20, 0.13), kopf_unten=False):
    """Pferd, Blick +x, Hufe auf z = 0."""
    g = Geo(); c = np.asarray(col, float); g.box((-0.85, -0.25, 0.92), (0.80, 0.25, 1.52), c); g.box((-0.80, -0.27, 1.0), (-0.3, 0.27, 1.56), c * 1.03)
    hp = (1.25, 0, 0.55) if kopf_unten else (1.25, 0, 1.92); I.limb(g, (0.62, 0, 1.40), hp, 0.20, 0.13, c, 6); I.limb(g, hp, (hp[0] + 0.36, 0, hp[2] - 0.22), 0.13, 0.08, c * 0.92, 6)
    I.limb(g, (0.62, 0, 1.55), (hp[0] - 0.1, 0, hp[2] + 0.12), 0.05, 0.04, c * 0.45, 4)                                        # Maehne
    for lx in (-0.68, 0.62):
        for ly in (-0.17, 0.17): I.limb(g, (lx, ly, 0.95), (lx + 0.03, ly, 0.0), 0.075, 0.05, c * 0.85, 5)
    I.limb(g, (-0.85, 0, 1.45), (-1.05, 0, 0.75), 0.06, 0.03, c * 0.4, 4); return g

def reiter(mann):
    g = pferd((0.24, 0.17, 0.12)); g.box((-0.32, -0.27, 1.52), (0.28, 0.27, 1.58), (0.20, 0.14, 0.09)); I.put(g, mann, -0.05, 0.0, 1.42); return g

def schaf(grast=False, dunkel=False):
    g = Geo(); w = np.array((0.40, 0.36, 0.30)) if dunkel else np.array((0.80, 0.77, 0.68)); b = Geo(); b.sphere((0, 0, 0), 0.30, w, 0.0, 8, 6); I.add(g, b, I.tr(0, 0, 0.56) @ I.sc(1.55, 1.0, 0.95))
    g.sphere((0.52, 0, 0.30 if grast else 0.70), 0.115, (0.20, 0.17, 0.15), 0.0, 6, 4)
    for lx in (-0.26, 0.26):
        for ly in (-0.13, 0.13): I.limb(g, (lx, ly, 0.36), (lx, ly, 0.0), 0.04, 0.03, (0.18, 0.16, 0.14), 4)
    return g

def kuh(grast=False):
    g = Geo(); c = np.array((0.52, 0.44, 0.35)); g.box((-0.95, -0.30, 0.72), (0.85, 0.30, 1.36), c); g.box((-0.5, -0.31, 0.74), (0.1, 0.31, 1.0), c * 1.12)       # Braunvieh
    hp = (1.25, 0, 0.42) if grast else (1.25, 0, 1.30); I.limb(g, (0.8, 0, 1.15), hp, 0.17, 0.14, c * 0.95, 6); g.box((hp[0] - 0.1, -0.14, hp[2] - 0.16), (hp[0] + 0.34, 0.14, hp[2] + 0.12), c * 0.9)
    for lx in (-0.78, 0.68):
        for ly in (-0.2, 0.2): I.limb(g, (lx, ly, 0.75), (lx, ly, 0.0), 0.07, 0.055, c * 0.8, 5)
    return g

def gans():
    g = Geo(); b = Geo(); b.sphere((0, 0, 0), 0.16, (0.94, 0.94, 0.92), 0.0, 6, 4); I.add(g, b, I.tr(0, 0, 0.27) @ I.sc(1.5, 1, 1)); I.limb(g, (0.18, 0, 0.32), (0.26, 0, 0.60), 0.04, 0.03, (0.94, 0.94, 0.92), 4)
    g.sphere((0.28, 0, 0.62), 0.045, (0.94, 0.94, 0.92), 0.0, 5, 3); g.box((0.31, -0.015, 0.60), (0.39, 0.015, 0.63), (0.90, 0.55, 0.15)); return g

def vogel(ang, auf):
    """Kraehe/Dohle im Flug, Flugrichtung ang; auf = Fluegel oben."""
    g = Geo(); c = (0.07, 0.07, 0.08); g.box((-0.22, -0.05, -0.04), (0.20, 0.05, 0.05), c); dz = 0.16 if auf else -0.10
    g.tris([[(0.10, 0.04, 0.0), (-0.12, 0.04, 0.0), (-0.04, 0.52, dz)], [(-0.12, -0.04, 0.0), (0.10, -0.04, 0.0), (-0.04, -0.52, dz)], [(-0.12, 0.04, 0.0), (0.10, 0.04, 0.0), (-0.04, 0.52, dz)], [(0.10, -0.04, 0.0), (-0.12, -0.04, 0.0), (-0.04, -0.52, dz)]], c)
    return heimat.gedreht(g, ang)

def lok():
    """Kleine bayerische Schlepptenderlok (Sinnbild), Fahrtrichtung +x, Schienen auf z = 0.3."""
    g = Geo(); gr = (0.10, 0.20, 0.15); sw = (0.08, 0.08, 0.09); I.limb(g, (-1.5, 0, 2.3), (4.2, 0, 2.3), 1.05, 1.05, gr, 14); g.box((-4.0, -1.4, 1.1), (-1.5, 1.4, 3.9), gr); g.box((-4.1, -1.5, 3.9), (-1.4, 1.5, 4.05), sw)
    g.box((-4.0, -1.3, 0.9), (4.6, 1.3, 1.3), sw); I.limb(g, (3.3, 0, 3.2), (3.3, 0, 4.5), 0.28, 0.36, sw, 8); I.limb(g, (1.2, 0, 3.2), (1.2, 0, 3.8), 0.4, 0.3, front.MESSING, 8)
    for wx in (-3.0, -0.6, 1.2, 3.0):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 1.0), (wx, sy + 0.08, 1.0), 0.75 if abs(wx) < 2 else 0.5, 0.75 if abs(wx) < 2 else 0.5, (0.40, 0.10, 0.08), 12)
    g.box((-10.0, -1.35, 1.0), (-4.6, 1.35, 3.1), gr); g.box((-9.7, -1.1, 3.1), (-5.0, 1.1, 3.4), (0.05, 0.05, 0.05))                                              # Tender mit Kohle
    for wx in (-9.0, -7.3, -5.6):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 0.85), (wx, sy + 0.08, 0.85), 0.5, 0.5, (0.40, 0.10, 0.08), 10)
    return g

def waggon(art):
    g = Geo()
    if art == "p": g.box((-5.2, -1.4, 1.0), (5.2, 1.4, 3.6), (0.14, 0.28, 0.18)); g.box((-5.3, -1.5, 3.6), (5.3, 1.5, 3.85), (0.60, 0.60, 0.58)); [g.box((-4.6 + k * 1.15, s_ * 1.41, 2.2), (-3.9 + k * 1.15, s_ * 1.43, 3.1), (0.75, 0.80, 0.85)) for k in range(9) for s_ in (-1, 1)]
    else: g.box((-4.3, -1.35, 1.0), (4.3, 1.35, 3.5), (0.42, 0.24, 0.18)); g.box((-4.4, -1.45, 3.5), (4.4, 1.45, 3.75), (0.25, 0.25, 0.27)); [g.box((-1.1, s_ * 1.36, 1.1), (1.1, s_ * 1.39, 3.2), (0.33, 0.19, 0.14)) for s_ in (-1, 1)]
    for wx in (-3.0, 3.0):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 0.75), (wx, sy + 0.08, 0.75), 0.45, 0.45, (0.15, 0.15, 0.16), 10)
    return g

def doppeldecker():
    """Doppeldecker von 1914 (Sinnbild, Rumpf mit Zugpropeller), Flugrichtung +x. Leinen hell, Eisernes Kreuz auf dem Oberfluegel."""
    g = Geo(); le = (0.84, 0.80, 0.66); ho = (0.50, 0.36, 0.20)
    for z in (0.0, 1.7): g.box((-0.2, -6.0, z), (1.5, 6.0, z + 0.10), le)
    for y in (-4.6, -2.3, 2.3, 4.6):
        for x in (0.0, 1.3): I.limb(g, (x, y, 0.1), (x, y, 1.7), 0.04, 0.04, ho, 4)
    I.limb(g, (2.3, 0, 0.6), (-4.6, 0, 0.75), 0.42, 0.14, le, 8); g.box((-5.3, -1.8, 0.74), (-4.2, 1.8, 0.80), le); g.box((-5.3, -0.03, 0.78), (-4.5, 0.03, 1.75), le); g.sphere((0.3, 0, 1.1), 0.2, (0.3, 0.22, 0.15), 0.0, 6, 4)
    for s_ in (-0.8, 0.8): I.limb(g, (0.8, s_, 0.0), (1.0, s_, -1.1), 0.04, 0.04, ho, 4); I.limb(g, (1.0, s_ - 0.06, -1.1), (1.0, s_ + 0.06, -1.1), 0.36, 0.36, (0.12, 0.12, 0.13), 10)
    for y in (-4.4, 4.4): g.box((0.25, y - 0.75, 1.805), (1.05, y + 0.75, 1.815), (0.06, 0.06, 0.07)); g.box((0.35, y - 0.20, 1.816), (0.95, y + 0.20, 1.826), (0.06, 0.06, 0.07))   # Balkenkreuz als Rechteck mit hellem Rand ersetzt: schlichtes Kreuz
    return g

def statisch(g, W, r):
    """Feste Kleinigkeiten ins Weltnetz stellen (vor R.mesh). Setzt Orte fuer kleine Lupen an W."""
    import lechfeld as LF
    B = heimat.boden
    # Pferdetraenke am Wasserwerk
    g.box((-12.0, -24.6, 0.0), (-4.0, -23.6, 0.62), HOLZ); g.box((-11.8, -24.4, 0.5), (-4.2, -23.8, 0.60), (0.36, 0.44, 0.50)); I.limb(g, (-3.4, -24.1, 0.0), (-3.4, -24.1, 1.5), 0.07, 0.06, (0.2, 0.2, 0.22), 6)
    for k in range(5): I.put(g, pferd(((0.30, 0.20, 0.13), (0.20, 0.15, 0.11), (0.44, 0.32, 0.20), (0.55, 0.52, 0.48), (0.28, 0.19, 0.12))[k], kopf_unten=(k % 3 != 2)), -11.0 + k * 1.6, -26.3, 0.0, math.pi / 2)
    for k in (0, 1): I.put(g, LF.landser(None, rucksack=False, nah=False, arms=((0.6, 0.6), (0.2, 0.3))), -12.6 + k * 9.6, -26.6, 0.0, math.pi / 2 - 0.5 + k)
    W.traenke_p = (-8.0, -25.6, 0.0)
    # Rast am Rand des Exerzierplatzes: Gewehrpyramiden, Sitzende, einer raucht
    rx0, ry0 = LF.EX[0] + 96.0, LF.EX[3] - 13.0
    for k in range(10):
        px, py = rx0 + k * 4.2, ry0
        for a in range(3): an = a * 2.094 + 0.4; I.limb(g, (px + 0.42 * math.cos(an), py + 0.42 * math.sin(an), 0.1), (px - 0.03 * math.cos(an), py - 0.03 * math.sin(an), 1.25), 0.022, 0.012, (0.30, 0.19, 0.11), 5)
        for j in range(4): I.put(g, LF.mann(sitz=True), px - 1.2 + j * 0.8 + r.uniform(-0.1, 0.1), py - 2.2 - (j % 2) * 0.9, 0.0, math.pi / 2 + r.uniform(-0.6, 0.6))
    W.rast_p = (rx0 + 16.8, ry0 - 2.4, 0.0)
    # Waescheleinen im Gefangenenlager (zwischen den Baracken nahe der Nahgruppe)
    fy = W.franz_p[1]
    for k in range(5):
        x0 = LF.MSTR + 26.0 + k * 13.0; y0 = fy + (0.8 if k % 2 else -1.0)
        for xx in (x0, x0 + 9.0): I.limb(g, (xx, y0, 0), (xx, y0, 2.0), 0.05, 0.05, HOLZ, 4)
        g.box((x0, y0 - 0.01, 1.9), (x0 + 9.0, y0 + 0.01, 1.92), (0.75, 0.72, 0.62))
        for j in range(int(r.integers(3, 7))): u = x0 + 0.5 + j * 1.3; g.box((u, y0 - 0.015, 1.15 + r.uniform(0, 0.25)), (u + r.uniform(0.6, 1.0), y0 + 0.015, 1.9), ((0.92, 0.92, 0.88), (0.80, 0.82, 0.86), (0.62, 0.17, 0.14), (0.20, 0.24, 0.40))[int(r.integers(4))])
    # Nachzuegler am Heideweg: einer sitzt und hat den Stiefel aus, der Kamerad wartet (belegt ist nur: die Maersche waren die anstrengendsten Tage)
    nx, ny = 640.0, LF.MARSCH_Y - 6.4; W.fuss_p = (nx, ny, 0.0)
    I.put(g, LF.landser(None, rucksack=True, sit=True, seat=0.22, legs_fwd=0.36, lean=0.35, nod=0.4, arms=((1.0, 0.6), (1.0, 0.6))), nx, ny, 0.0, math.pi / 2 + 0.3); g.box((nx + 0.5, ny + 0.5, 0.0), (nx + 0.62, ny + 0.78, 0.34), (0.10, 0.08, 0.07))
    I.put(g, LF.landser("fuss", turn=-0.6), nx - 1.2, ny + 0.6, 0.0, 0.2); g.box((nx - 0.5, ny - 0.9, 0.0), (nx + 0.3, ny - 0.5, 0.25), (0.47, 0.46, 0.36))
    # Graben: Dorfbrunnen, Misthaufen, Gartenzaeune, Holzstapel
    bx, by = -1967.0, 640.0; g.revolve([(1.5, 0.0), (1.5, 0.7), (1.3, 0.7), (1.3, 0.55)], 12, (0.62, 0.60, 0.56), center=(bx, by, 0)); g.revolve([(1.3, 0.5), (0.0, 0.5)], 12, (0.36, 0.44, 0.50), center=(bx, by, 0)); I.limb(g, (bx, by, 0), (bx, by, 2.2), 0.12, 0.10, HOLZ, 6); I.limb(g, (bx, by, 1.8), (bx + 0.9, by, 1.5), 0.04, 0.04, (0.2, 0.2, 0.22), 4)
    W.brunnen = (bx, by, 0.0)
    for i, h in enumerate(W.hoefe):
        dx, dy = h[2] - h[0], h[3] - h[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; vx, vy = -uy, ux
        if i % 3 == 0: m = Geo(); m.sphere((0, 0, 0), 1.0, (0.30, 0.23, 0.13), 0.0, 7, 4); I.add(g, m, I.tr(h[2] + ux * 15 + vx * 7, h[3] + uy * 15 + vy * 7, 0.0) @ I.sc(2.6, 2.0, 0.8))
        if i % 4 == 1:
            for k in range(3): g.box((h[2] - vx * 8 - 1.6, h[3] - vy * 8 - 0.5 + k * 0.0, 0.0), (h[2] - vx * 8 + 1.6, h[3] - vy * 8 + 0.5, 1.3), (0.55, 0.43, 0.27))
        for sd in (-1, 1):                                                                                                    # Lattenzaun vor dem Haus
            for k in range(7): px, py = h[0] + ux * 0.6 + vx * sd * (2.0 + k * 1.3), h[1] + uy * 0.6 + vy * sd * (2.0 + k * 1.3); g.box((px - 0.05, py - 0.05, 0.0), (px + 0.05, py + 0.05, 1.0), (0.42, 0.34, 0.24))
    # Flur: frisch gepfluegter Streifen, Viehweide mit Zaun, Schaeferkarren und Pferch auf der Heide
    W.acker = (-560.0, -262.0, -300.0, -214.0); B(g, W.acker[0], W.acker[1], W.acker[2], -236.0, (0.24, 0.18, 0.13), 3.0, 0.045, r, 0.10)
    W.weide = (-470.0, -150.0, -330.0, -40.0); B(g, *W.weide, (0.345, 0.365, 0.215), 6.0, 0.045, r, 0.07, col2=(0.40, 0.38, 0.23))
    for (u0, v0, u1, v1) in ((W.weide[0], W.weide[1], W.weide[2], W.weide[1]), (W.weide[2], W.weide[1], W.weide[2], W.weide[3]), (W.weide[2], W.weide[3], W.weide[0], W.weide[3]), (W.weide[0], W.weide[3], W.weide[0], W.weide[1])):
        n_ = int(math.hypot(u1 - u0, v1 - v0) / 3.5)
        for i in range(n_): px, py = u0 + (u1 - u0) * i / n_, v0 + (v1 - v0) * i / n_; g.box((px - 0.06, py - 0.06, 0.0), (px + 0.06, py + 0.06, 1.2), (0.40, 0.32, 0.22))
        g.box((min(u0, u1) - 0.04, min(v0, v1) - 0.04, 0.85), (max(u0, u1) + 0.04, max(v0, v1) + 0.04, 0.95), (0.40, 0.32, 0.22))
    W.pferch = (930.0, 330.0)
    for k in range(28): a0 = k * 2 * math.pi / 28; px, py = W.pferch[0] + 11 * math.cos(a0), W.pferch[1] + 11 * math.sin(a0); g.box((px - 0.05, py - 0.05, 0.0), (px + 0.05, py + 0.05, 1.0), (0.45, 0.36, 0.24)); g.box((px - 1.2 * abs(math.sin(a0)) - 0.03, py - 1.2 * abs(math.cos(a0)) - 0.03, 0.55), (px + 1.2 * abs(math.sin(a0)) + 0.03, py + 1.2 * abs(math.cos(a0)) + 0.03, 0.65), (0.45, 0.36, 0.24))
    g.box((W.pferch[0] + 14, W.pferch[1] - 1.0, 0.5), (W.pferch[0] + 17, W.pferch[1] + 1.0, 2.0), (0.36, 0.40, 0.30)); g.quads([[(W.pferch[0] + 13.8, W.pferch[1] - 1.2, 2.0), (W.pferch[0] + 17.2, W.pferch[1] - 1.2, 2.0), (W.pferch[0] + 17.2, W.pferch[1], 2.6), (W.pferch[0] + 13.8, W.pferch[1], 2.6)], [(W.pferch[0] + 17.2, W.pferch[1] + 1.2, 2.0), (W.pferch[0] + 13.8, W.pferch[1] + 1.2, 2.0), (W.pferch[0] + 13.8, W.pferch[1], 2.6), (W.pferch[0] + 17.2, W.pferch[1], 2.6)]], (0.25, 0.25, 0.27))
    for sx in (14.6, 16.4):
        for sy in (-1.1, 1.05): I.limb(g, (W.pferch[0] + sx, W.pferch[1] + sy, 0.5), (W.pferch[0] + sx, W.pferch[1] + sy + 0.06, 0.5), 0.5, 0.5, (0.2, 0.15, 0.1), 10)
    # Bahnhof: Kisten, Strohballen, Gepaeckkarren am Gueterschuppen
    bhx, bhy = W.bahnhof[0], 650.0
    for k in range(14): g.box((bhx - 4 + (k % 5) * 1.7, bhy + (k // 5) * 1.5, 0.0), (bhx - 2.6 + (k % 5) * 1.7, bhy + 1.2 + (k // 5) * 1.5, 0.9 + 0.5 * (k % 2)), np.array((0.62, 0.52, 0.28)) * r.uniform(0.85, 1.1) if k % 3 else np.array((0.48, 0.38, 0.22)))

class Leben:
    def __init__(self, W):
        import lechfeld as LF
        self.W = W; R = self.R = W.R; r = self.r = np.random.default_rng(1914); self.LF = LF; Z = lambda n: np.zeros((n, 7), np.float32)
        # Schafherde, Schaefer, Hund
        self.nS = 150; self.schafe = [R.mesh(schaf(False), instances=Z(self.nS)), R.mesh(heimat.gedreht(schaf(False), math.pi), instances=Z(self.nS)), R.mesh(heimat.gedreht(schaf(True), 0.6), instances=Z(self.nS)), R.mesh(heimat.gedreht(schaf(True, True), 2.6), instances=Z(self.nS))]
        self.sO = np.stack([r.normal(0, 26, self.nS), r.normal(0, 15, self.nS)], 1); self.sA = r.integers(0, 4, self.nS); self.sA[r.random(self.nS) < 0.45] = 2; self.sP = r.uniform(0, 6.3, self.nS); self.sG = r.uniform(0.85, 1.1, self.nS)
        self.m_schaefer = R.mesh(self._schaefer()); hu = Geo(); hu.box((-0.35, -0.11, 0.28), (0.30, 0.11, 0.52), (0.12, 0.10, 0.09)); hu.box((0.26, -0.08, 0.42), (0.52, 0.08, 0.62), (0.12, 0.10, 0.09)); I.limb(hu, (-0.35, 0, 0.5), (-0.6, 0, 0.66), 0.03, 0.02, (0.12, 0.10, 0.09), 4)
        for lx in (-0.26, 0.2):
            for ly in (-0.08, 0.08): I.limb(hu, (lx, ly, 0.3), (lx, ly, 0.0), 0.03, 0.025, (0.12, 0.10, 0.09), 4)
        self.m_hund = R.mesh(hu)
        # Voegel: 8 Richtungen x 2 Fluegelstellungen
        self.vog = [[R.mesh(vogel(k * math.pi / 4, a), instances=Z(120)) for a in (True, False)] for k in range(8)]
        self.schwaerme = [(0.0, 0.0, 44.0, 16.0, 26, 0.42), (-430.0, -240.0, 14.0, 34.0, 30, 0.30), (120.0, -700.0, 30.0, 60.0, 22, 0.22), (-1980.0, 640.0, 26.0, 40.0, 18, 0.28), (700.0, -300.0, 40.0, 90.0, 14, 0.16)]   # x, y, Hoehe, Radius, Zahl, Winkelgeschw.
        self.vP = [(r.uniform(0, 6.3, n), r.uniform(0.5, 1.3, n), r.uniform(-6, 6, n), r.uniform(0, 6.3, n), r.uniform(0.8, 1.2, n)) for (_, _, _, _, n, _) in self.schwaerme]
        # Fuhrwerke, Reiter, Zug, Pfluggespann, Vieh, Gaense, Flugzeug
        rr = np.random.default_rng(7); self.m_wagen = []
        for last in ("kisten", "plane", "plane", "heu"):
            g = Geo(); LF.wagen(g, 0.0, 0.0, 0.0, rr, "plane" if last == "heu" else last)
            if last == "heu": h = Geo(); h.sphere((0, 0, 0), 1.0, (0.66, 0.56, 0.28), 0.0, 8, 5); I.add(g, h, I.tr(-0.2, 0, 1.9) @ I.sc(2.1, 1.05, 0.95))
            I.put(g, LF.mann(sitz=True, col=(0.30, 0.27, 0.24) if last == "heu" else LF.FG, hut=(0.25, 0.22, 0.2) if last == "heu" else None), 1.2, 0.0, 1.45 if last == "kisten" else 1.9); self.m_wagen.append(R.mesh(g))
        self.m_reiter = R.mesh(reiter(LF.mann(sitz=True, gepaeck=False, gewehr=False)))
        fkg = Geo(); fkg.box((-1.2, -0.7, 0.7), (1.0, 0.7, 1.6), (0.30, 0.32, 0.30)); I.limb(fkg, (-0.6, 0, 1.6), (-0.6, 0, 3.0), 0.13, 0.11, (0.16, 0.16, 0.17), 8)
        for sy_ in (-0.9, 0.84): I.limb(fkg, (0.0, sy_, 0.6), (0.0, sy_ + 0.06, 0.6), 0.6, 0.6, (0.2, 0.15, 0.1), 12)
        for sy_ in (-0.45, 0.45): I.put(fkg, pferd(), 3.2, sy_, 0.0)
        I.limb(fkg, (1.0, 0, 0.9), (2.4, 0, 1.0), 0.04, 0.04, HOLZ, 4); self.m_fkueche = R.mesh(fkg)
        zg = Geo(); I.add(zg, lok(), I.tr(0, 0, 0.3)); x = -15.6
        for art in ("p", "p", "g", "g", "g", "g", "g", "g"): I.add(zg, waggon(art), I.tr(x, 0, 0.3)); x -= (11.2 if art == "p" else 9.4)
        self.m_zug = R.mesh(heimat.gedreht(zg, -math.pi / 2))                                                                   # faehrt nach Sueden (-y) ein
        pf = Geo()
        for sy_ in (-0.45, 0.45): I.put(pf, pferd((0.36, 0.26, 0.17) if sy_ < 0 else (0.22, 0.16, 0.12)), 2.4, sy_, 0.0)
        I.limb(pf, (0.9, 0, 0.9), (-0.9, 0, 0.35), 0.035, 0.035, HOLZ, 4); pf.box((-1.3, -0.08, 0.0), (-0.7, 0.08, 0.42), (0.25, 0.25, 0.27)); I.limb(pf, (-1.0, 0, 0.4), (-1.9, 0, 1.0), 0.03, 0.03, HOLZ, 4)
        I.put(pf, LF.mann(0.2, col=(0.34, 0.30, 0.26), hut=(0.22, 0.2, 0.18), gepaeck=False, gewehr=False), -2.2, 0.0, 0.0); self.m_pflug = R.mesh(pf)
        self.nK = 16; self.kuehe = [R.mesh(heimat.gedreht(kuh(a), w), instances=Z(self.nK)) for a, w in ((False, 0.4), (True, 2.2), (True, -1.3))]; we = W.weide; self.kO = np.stack([r.uniform(we[0] + 8, we[2] - 8, self.nK), r.uniform(we[1] + 8, we[3] - 8, self.nK)], 1); self.kA = r.integers(0, 3, self.nK); self.kP = r.uniform(0, 6.3, self.nK)
        self.nG = 11; self.gaense = [R.mesh(heimat.gedreht(gans(), a), instances=Z(self.nG)) for a in (0.0, math.pi / 2, math.pi, -math.pi / 2)]
        self.m_flug = R.mesh(doppeldecker()); pr = Geo(); pr.revolve([(0.0, 0.0), (1.2, 0.0)], 14, (0.5, 0.45, 0.35)); self.m_prop = R.mesh(pr)
        self.kinder = R.mesh(heimat.gedreht(LF.mann(0.15, col=(0.42, 0.33, 0.26), muetze=False, gepaeck=False, gewehr=False, haar=(0.55, 0.42, 0.22)), math.pi / 2), instances=Z(12)), R.mesh(heimat.gedreht(LF.mann(0.65, col=(0.42, 0.33, 0.26), muetze=False, gepaeck=False, gewehr=False, haar=(0.55, 0.42, 0.22)), math.pi / 2), instances=Z(12))
        self.kam = [(p[0] + q[0], p[1] + q[1], q[2]) for p, q in zip([b for b in W.baracken for _ in (0,)], W.kamin_b)][::3] + list(W.kamine)

    def _schaefer(self):
        LF = self.LF; g = LF.mann(None, col=(0.22, 0.24, 0.30), hut=(0.16, 0.14, 0.13), gepaeck=False, gewehr=False); g.box((-0.26, -0.26, 1.66), (0.30, 0.26, 1.685), (0.16, 0.14, 0.13)); I.limb(g, (0.32, -0.3, 0.0), (0.26, -0.28, 2.0), 0.02, 0.02, HOLZ, 4)
        g.box((-0.16, -0.22, 0.55), (0.14, 0.22, 0.9), (0.20, 0.22, 0.28)); return g

    def schaefer_ort(self, t, nacht=0.0):
        hx, hy = self.herde(t); return (hx - 34.0, hy - 12.0, 0.3)
    def herde(self, t): return (880.0 + 0.10 * t + 14 * math.sin(t * 0.021), 150.0 - 0.05 * t + 9 * math.sin(t * 0.017 + 1.0))
    def zug(self, t):
        """Kopf des Zuges (y): faehrt von Norden ein und haelt am Bahnsteig (ab t = 75 s steht er)."""
        u = min(1.0, max(0.0, t / 75.0)); return 560.0 + 520.0 * (1 - u) ** 2
    def flieger(self, t):
        a = 0.6 + 0.045 * t; return (900.0 + 560.0 * math.cos(a), -350.0 + 560.0 * math.sin(a), 150.0 + 8 * math.sin(t * 0.3), a + math.pi / 2)

    def zeichne(self, cam, t, nacht=0.0, kol=()):
        R, W, LF = self.R, self.W, self.LF; I_ = R.instances
        def ex(m, P, gr=None, tint=None, z=None):
            n = len(P)
            if n: R.draw(I_(m, np.concatenate([P[:, :2], (np.zeros((n, 1)) if z is None else np.asarray(z).reshape(n, 1)), (np.ones((n, 1)) if gr is None else np.asarray(gr).reshape(n, 1)), np.ones((n, 3)) if tint is None else tint], 1)))
        tag = nacht < 0.5
        # Schafe: die Herde zieht langsam, Einzelne wandern ein wenig; nachts im Pferch
        hx, hy = self.herde(t) if tag else W.pferch; ko = 1.0 if tag else 0.28
        P = np.stack([hx + self.sO[:, 0] * ko + 2.2 * np.sin(t * 0.11 + self.sP), hy + self.sO[:, 1] * ko + 2.2 * np.cos(t * 0.09 + self.sP * 1.7)], 1)
        for a in range(4): ex(self.schafe[a], P[self.sA == a], self.sG[self.sA == a])
        wa = 2.4 + 0.9 * math.sin(t * 0.21); wb = 2.4 + 0.9 * math.sin((t + 0.1) * 0.21); dx, dy = hx + 44 * math.cos(wa) * ko, hy + 26 * math.sin(wa) * ko; R.draw(self.m_hund, I.place(dx, dy, 0.03 * abs(math.sin(t * 9)), math.atan2(26 * math.sin(wb) - 26 * math.sin(wa), 44 * math.cos(wb) - 44 * math.cos(wa)) if abs(math.cos(t * 0.21)) > 0.05 else 0.0))
        # Voegel
        if tag:
            je = {}
            for (cx, cy, h, rad, n, om), (ph, rf, dz, fl, sp) in zip(self.schwaerme, self.vP):
                if cy == -240.0: cx = self.pflug(t)[0] - 6.0                                                                    # Kraehen folgen dem Pflug
                a = ph + om * sp * t; x = cx + rad * rf * np.cos(a); y = cy + rad * rf * 0.8 * np.sin(a) + 3 * np.sin(a * 2.3); z = h + dz + 1.5 * np.sin(t * 0.7 + fl); ri = (np.round((a + math.pi / 2 + 0.2 * np.sin(a * 2.3)) / (math.pi / 4)).astype(int)) % 8; au = np.sin(t * 9.0 + fl) > 0
                for k in range(8):
                    for b_, sel in ((0, au & (ri == k)), (1, ~au & (ri == k))):
                        if sel.any(): je.setdefault((k, b_), []).append(np.stack([x[sel], y[sel], z[sel]], 1))
            for (k, b_), L in je.items(): Q = np.concatenate(L); ex(self.vog[k][b_], Q, z=Q[:, 2])
        # Fuhrwerke auf der Chaussee und dem Heideweg (Schritttempo), Reiter und Feldkueche bei den Kolonnen
        if tag:
            for i, (off, ri, mi) in enumerate(((0.0, 1, 0), (900.0, 1, 3), (2100.0, 1, 1), (400.0, -1, 2), (1700.0, -1, 3), (2600.0, -1, 0))):
                y = -1700.0 + ((off + 1.5 * t * ri) % 4200.0); R.draw(self.m_wagen[mi], I.place(LF.CHAUS + 1.9 * ri, y, 0.0, ri * math.pi / 2))
            R.draw(self.m_wagen[1], I.place(LF.STR, -700.0 + 1.4 * t, 0.0, math.pi / 2))
        for nm, x, y in kol:
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]; an = math.atan2(s, c)
            if abs(x - LF.STR) < 1 or abs(x - LF.MSTR) < 1: continue
            R.draw(self.m_reiter, I.place(x + c * 5.0 - s * 0.0, y + s * 5.0, 0.04 * abs(math.sin(t * 5.9)), an))
            if nm == "o" and x > 800: R.draw(self.m_fkueche, I.place(x - c * 88.0, y - s * 88.0, 0.0, an))
        # Zug faehrt ein; Dampf
        zy = self.zug(t); R.draw(self.m_zug, I.place(LF.BAHN + 4.5, zy, 0.0))
        v = abs(self.zug(t + 0.5) - zy) * 2
        for j in range(10):
            u = ((t * (0.5 + 0.05 * v) + j / 10.0) % 1.0); R.draw(W.m_rauch, I.place(LF.BAHN + 4.5 - 3.0 * u * u, zy - 3.3 + u * (4.0 + 2.2 * v), 4.9 + 7.0 * u, 0.0, 0.6 + 3.0 * u), alpha=(0.5 if v > 0.5 else 0.28) * (1 - u) * (1 - 0.7 * nacht), depth_write=False)
        # Pfluggespann, Kuehe, Gaense
        if tag:
            px, py, ri = self.pflug(t); R.draw(self.m_pflug, I.place(px, py, 0.0, 0.0 if ri > 0 else math.pi))
            Pk = self.kO + np.stack([1.8 * np.sin(t * 0.03 + self.kP), 1.8 * np.cos(t * 0.025 + self.kP)], 1)
            for a in range(3): ex(self.kuehe[a], Pk[self.kA == a])
            bx, by, _ = W.brunnen; u = (t * 0.035) % 1.0; cx, cy = bx + 16.0 * math.cos(u * 6.283), by - 9.0 + 7.0 * math.sin(u * 6.283); wi = u * 6.283 + math.pi / 2; k = int(round(wi / (math.pi / 2))) % 4
            Pg = np.array([(bx + 16.0 * math.cos(u * 6.283 - 0.055 * j) + 0.25 * math.sin(j * 2.1), by - 9.0 + 7.0 * math.sin(u * 6.283 - 0.055 * j) + 0.25 * math.cos(j * 1.7)) for j in range(self.nG)]); ex(self.gaense[k], Pg, z=0.02 * np.abs(np.sin(t * 7 + np.arange(self.nG))))
        # Kinder laufen in Graben neben der Kolonne her
        for nm, x, y in kol:
            if x < -1900 and tag:
                Pc = np.array([(x - 4.2 - (j % 2) * 0.9 + 0.3 * math.sin(t * 2 + j), y - 2.0 - j * 3.1 + 0.6 * math.sin(t * 1.3 + j * 2.0)) for j in range(7)]); k = int(t * 3.4) % 2; ex(self.kinder[k], Pc[::2], gr=np.full(4, 0.66)); ex(self.kinder[1 - k], Pc[1::2], gr=np.full(3, 0.72))
                R.draw(self.m_hund, I.place(x - 6.0, y + 3.0 + 1.5 * math.sin(t * 1.1), 0.03 * abs(math.sin(t * 9)), math.pi / 2))
        # Doppeldecker ueber der Heide
        if tag:
            fx, fy, fz, fa = self.flieger(t); M = I.tr(fx, fy, fz) @ I.rz(fa) @ I.rx(-0.22); R.draw(self.m_flug, M); R.draw(self.m_prop, M @ I.tr(2.35, 0, 0.6) @ I.ry(math.pi / 2), alpha=0.35, depth_write=False)
        # Rauch aus den Barackenkaminen (jede dritte Baracke ist geheizt)
        e = cam.eye
        for i, p in enumerate(self.kam):
            if (p[0] - e[0]) ** 2 + (p[1] - e[1]) ** 2 > 420.0 ** 2: continue
            for j in range(4):
                u = ((t * 0.13 + j / 4.0 + i * 0.37) % 1.0); R.draw(W.m_rauch, I.place(p[0] - 5.0 * u * u * 3, p[1] + 2.5 * u * u * 3, p[2] + 6.0 * u, 0.0, 0.35 + 1.9 * u), alpha=0.26 * (1 - u) * (1 - 0.6 * nacht), depth_write=False)

    def pflug(self, t):
        a = self.W.acker; L = a[2] - a[0] - 24.0; d = (60.0 + 0.9 * t) % (2 * L); ri = 1 if d < L else -1; x = a[0] + 12.0 + (d if d < L else 2 * L - d); return (x, -235.0 + 0.0, ri)
