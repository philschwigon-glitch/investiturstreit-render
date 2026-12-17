"""u_welt · Bauteile fuer u_schicksale (Was aus ihnen wurde) – eigene kleine Innenwelten im Spielzeugstil (innen.py), je Person ein Raum.

  atelier()   Bairnsfather am Zeichentisch (Lampenlicht, Blaetter an der Wand, das Buch auf dem Tisch)
  stube()     Williamson am Schreibtisch (Buecherwand, Lampe, Manuskriptstapel)
  boden()     Dachboden mit Kiste, Notizbuechern, Lichtkegel aus der Dachluke; der Sohn (Rueckenfigur) kniet an der Kiste
  grab()      kleine Schneewelt fuer die Lupe „am Grab“ (Holzkreuz, Erdhuegel, ein Brite von hinten)
Alles ANGENOMMEN (Raeume, Moebel, Licht, Haltungen) – siehe Kopf von u_schicksale.py. Koepfe ohne Gesicht, Haende als Kugel (innen.figur)."""
import math
import numpy as np
import drei, innen as I, front, lechfeld as LF
from drei import Geo

OFF_B = np.array((0.0, 0.0, 0.0)); OFF_W = np.array((30.0, 0.0, 0.0)); OFF_Z = np.array((60.0, 0.0, 0.0)); OFF_G = np.array((90.0, 0.0, 0.0))
PAPIER = (0.90, 0.87, 0.78); BLEI = (0.16, 0.15, 0.15)
KHAKI = front.KHAKI


def _lampe_tisch(g, x, y, z):
    """Schreibtischlampe 1910er (Fuss, Saeule, gruener Glasschirm); Lichtpunkt ~ (x + 0.10, y - 0.06, z + 0.36)."""
    g.revolve([(1e-4, 0.0), (0.075, 0.0), (0.075, 0.018), (0.03, 0.03)], 16, (0.40, 0.30, 0.14), 0.0, (x, y, z))
    I.limb(g, (x, y, z + 0.02), (x, y, z + 0.40), 0.011, 0.011, (0.42, 0.32, 0.15), 8); I.limb(g, (x, y, z + 0.40), (x + 0.10, y - 0.06, z + 0.42), 0.009, 0.009, (0.42, 0.32, 0.15), 6)
    g.revolve([(0.03, 0.0), (0.085, -0.06), (0.10, -0.085)], 18, (0.16, 0.34, 0.22), 0.0, (x + 0.10, y - 0.06, z + 0.44))
    g.sphere((x + 0.10, y - 0.06, z + 0.37), 0.025, (1.0, 0.92, 0.70), 5.0, 10, 6)
    return np.array((x + 0.10, y - 0.06, z + 0.34))


def skizze(seed=3):
    """Strichzeichnung (generisch, KEIN echtes Blatt Bairnsfathers): Grabenrand mit Sandsaecken, Pfaehle mit Draht, eine gebeugte Gestalt mit Muetze im Loch.
    Rueckgabe: Liste von Linienzuegen in Blattkoordinaten (u, v) in Metern, Blatt 0,30 x 0,22, Mitte (0, 0); in Zeichenfolge."""
    r = np.random.default_rng(seed); L = []
    u = np.linspace(-0.13, 0.13, 30); L.append(np.stack([u, -0.03 + 0.008 * np.sin(u * 40.0) + r.normal(0, 0.001, 30)], 1))          # Grabenrand
    for k in range(6): c = -0.11 + 0.045 * k; a = np.linspace(0, 2 * math.pi, 14); L.append(np.stack([c + 0.02 * np.cos(a), -0.025 + 0.009 * np.sin(a)], 1))   # Sandsaecke
    for x in (-0.10, -0.03, 0.06, 0.12): L.append(np.array([(x, -0.01), (x + 0.004, 0.05)]))                                            # Pfaehle
    for k in range(3):
        x = np.linspace(-0.10, 0.12, 40); L.append(np.stack([x, 0.035 + 0.006 * k + 0.004 * np.sin(x * 120 + k)], 1))                     # Draht
    a = np.linspace(0, 2 * math.pi, 18); L.append(np.stack([0.02 + 0.016 * np.cos(a), -0.055 + 0.016 * np.sin(a)], 1))                  # Kopf
    L.append(np.array([(0.0, -0.047), (0.04, -0.047)]))                                                                                  # Muetzenrand
    L.append(np.array([(0.005, -0.07), (-0.01, -0.095), (0.0, -0.105), (0.05, -0.105), (0.055, -0.08), (0.035, -0.068)]))              # gebeugte Schultern
    L.append(np.array([(-0.13, -0.10), (0.13, -0.10)]))                                                                                  # Wasserlinie
    for k in range(5): y = -0.085 - 0.004 * k; L.append(np.array([(-0.12 + 0.01 * k, y), (-0.07 + 0.01 * k, y)]))
    return L


def sitzend(fig_fn, px, py, ang, tip, hand_off=(-0.06, -0.05, 0.06), **kw):
    """Sitzende Figur, die mit der rechten Hand an tip (Weltpunkt) schreibt/zeichnet; Stift von der Hand zur Spitze. -> Geo in Weltlage."""
    c, s = math.cos(-ang), math.sin(-ang); d = np.asarray(tip, float) - (px, py, 0.0); loc = np.array((c * d[0] - s * d[1], s * d[0] + c * d[1], d[2]))
    hand = loc + np.asarray(hand_off, float)
    f = fig_fn(reach=(kw.pop("links", (0.45, 0.20, 0.78)), tuple(hand)), **kw)
    hr = np.asarray(f.hands[1], float); I.limb(f, hr + (-0.02, -0.03, 0.08), loc, 0.005, 0.0025, (0.14, 0.10, 0.07))
    g = Geo(); I.add(g, f, I.place(px, py, 0.0, ang)); return g


# ------------------------------------------------------------------------------------------------ Bairnsfather
def bairns_fig(**kw):
    """Bairnsfather wie in n_begegnung (gleicher Kopf, Haar), hier ohne Wollmuetze und Fellweste: khaki Feldrock, sitzend."""
    g = front.soldat(deutsch=False, muetze=False, nah=None, h=1.78, shoes=(0.20, 0.14, 0.09), sit=True, seat=0.47, legs_fwd=0.40, **kw); LF.gesicht(g, 24, None, haar=(0.22, 0.16, 0.10)); return g

def atelier():
    """Zimmer 4,4 x 3,6 m (Sued- und Ostwand offen), Fenster nach Norden (Abend), Tisch am Fenster, Zeichnungen an der Westwand.
    -> dict mit Geo (statisch), Orten (Lampe, Blatt, Buch, Figur)."""
    o = OFF_B; g = Geo(); r = np.random.default_rng(16)
    I.add(g, I.room(4.4, 3.6, 2.7, wall=(0.60, 0.54, 0.42), floor=(0.34, 0.24, 0.16), open_=("s", "e"), pattern=(0.53, 0.46, 0.33), window=("n", 1.55, 1.0)), I.tr(*o))
    I.add(g, I.rug(2.0, 1.4, (0.36, 0.20, 0.14)), I.tr(o[0] + 1.6, o[1] + 2.2, 0.0))
    tx, ty, th = o[0] + 1.55, o[1] + 3.05, 0.74; I.add(g, I.table(1.35, 0.78, th, I.WOOD_D), I.tr(tx, ty, 0.0)); I.add(g, I.chair(I.WOOD), I.tr(tx, ty - 0.82, 0.0) @ I.rz(-math.pi / 2))
    lampe = _lampe_tisch(g, tx - 0.50, ty + 0.22, th)
    bl = np.array((tx + 0.06, ty - 0.10, th + 0.004)); g.box((bl[0] - 0.165, bl[1] - 0.12, th), (bl[0] + 0.165, bl[1] + 0.12, th + 0.004), PAPIER)            # Zeichenblatt
    g.box((bl[0] - 0.20, bl[1] - 0.15, th - 0.001), (bl[0] + 0.20, bl[1] + 0.15, th + 0.0015), (0.30, 0.22, 0.14))                                          # Zeichenbrett darunter
    buch = np.array((tx + 0.48, ty + 0.10, th)); g.box((buch[0] - 0.085, buch[1] - 0.12, th), (buch[0] + 0.085, buch[1] + 0.12, th + 0.032), (0.46, 0.12, 0.10))
    g.box((buch[0] - 0.080, buch[1] - 0.115, th + 0.004), (buch[0] + 0.088, buch[1] + 0.115, th + 0.028), (0.86, 0.82, 0.70))                                 # Seitenschnitt
    for k in range(3): g.box((tx - 0.58 + 0.03 * k, ty - 0.25 + 0.01 * k, th + 0.002 * k), (tx - 0.32 + 0.03 * k, ty - 0.06 + 0.01 * k, th + 0.002 * k + 0.0015), (0.86 - 0.03 * k, 0.83 - 0.03 * k, 0.74))   # Stapel Blaetter
    g.revolve([(1e-4, 0.0), (0.028, 0.0), (0.03, 0.045), (0.012, 0.055), (0.012, 0.07), (1e-4, 0.07)], 12, (0.10, 0.12, 0.16), 0.0, (tx + 0.30, ty + 0.25, th))  # Tintenfass
    # Zeichnungen an der Westwand (5 Blaetter, gepinnt) und ein Bord
    wand = []
    for k, (yy, zz, w_, h_) in enumerate(((0.9, 1.62, 0.30, 0.22), (1.32, 1.70, 0.26, 0.20), (1.72, 1.58, 0.30, 0.22), (1.15, 1.28, 0.24, 0.18), (1.58, 1.24, 0.28, 0.20))):
        c = np.array(PAPIER) * r.uniform(0.92, 1.0); p = (o[0] + 0.005, o[1] + yy, zz); g.box((p[0], p[1] - w_ / 2, p[2] - h_ / 2), (p[0] + 0.006, p[1] + w_ / 2, p[2] + h_ / 2), tuple(c))
        g.sphere((p[0] + 0.008, p[1], p[2] + h_ / 2 - 0.02), 0.008, (0.55, 0.15, 0.12), 0.0, 6, 4); wand.append((p, w_, h_))
    g.box((o[0], o[1] + 2.6, 1.55), (o[0] + 0.22, o[1] + 3.4, 1.58), I.WOOD_D)
    for k in range(9): c = I.BUCH[k % len(I.BUCH)]; y0 = o[1] + 2.65 + 0.07 * k; g.box((o[0] + 0.03, y0, 1.58), (o[0] + 0.20, y0 + 0.055, 1.58 + 0.20 + 0.03 * math.sin(k)), c)
    # Ofen in der Ecke (Nordwest), Kohlenkasten
    g.revolve([(1e-4, 0.0), (0.24, 0.0), (0.24, 0.9), (0.20, 0.98), (1e-4, 1.0)], 18, (0.18, 0.17, 0.17), 0.0, (o[0] + 0.45, o[1] + 3.1, 0.0)); I.limb(g, (o[0] + 0.45, o[1] + 3.1, 1.0), (o[0] + 0.45, o[1] + 3.1, 2.7), 0.06, 0.06, (0.16, 0.15, 0.15), 10)
    return dict(geo=g, lampe=lampe, blatt=bl, buch=buch, tisch=(tx, ty, th), figur=(tx + 0.02, ty - 0.80, math.pi / 2), wand=wand)

def zeichnungen(R, blatt, wand):
    """Linien: die Skizze auf dem Tisch (waechst) und kleine Skizzen auf den Wandblaettern (fertig)."""
    S = skizze(3); P = [np.stack([blatt[0] + s[:, 0], blatt[1] + s[:, 1], np.full(len(s), blatt[2] + 0.0015)], 1) for s in S]
    W = []
    for k, (p, w_, h_) in enumerate(wand):
        for s in skizze(5 + k): W.append(np.stack([np.full(len(s), p[0] + 0.008), p[1] - s[:, 0] * w_ / 0.30, p[2] + s[:, 1] * h_ / 0.22], 1))
    return R.lines(P), R.lines(W)


# ------------------------------------------------------------------------------------------------ Williamson
def will_fig(**kw):
    """Henry Williamson in den 1930er Jahren: Zivil (Tweedjacke, helles Hemd), Haar wie in l_stimmen, sitzend."""
    return I.figur(h=1.76, coat=(0.36, 0.30, 0.22), legs=(0.24, 0.22, 0.20), hair=(0.30, 0.22, 0.14), style="kurz", sit=True, seat=0.47, legs_fwd=0.40, shoes=(0.18, 0.12, 0.08), **kw)

def stube():
    """Arbeitszimmer 4,6 x 3,8 m (Sued/Ost offen): Buecherwand an der Westwand, Schreibtisch quer, Fenster nach Norden (Nacht), Lampe."""
    o = OFF_W; g = Geo()
    I.add(g, I.room(4.6, 3.8, 2.7, wall=(0.44, 0.50, 0.42), floor=(0.30, 0.21, 0.14), open_=("s", "e"), pattern=(0.38, 0.44, 0.36), window=("n", 2.9, 1.0)), I.tr(*o))
    I.add(g, I.rug(2.4, 1.6, (0.30, 0.16, 0.12)), I.tr(o[0] + 1.9, o[1] + 1.9, 0.0))
    I.add(g, I.wall_unit(3.2, 2.3, tv=False, col=I.WOOD_D), I.tr(o[0] + 0.0, o[1] + 1.9, 0.0))
    tx, ty, th = o[0] + 1.75, o[1] + 2.55, 0.76; I.add(g, I.table(1.5, 0.80, th, I.WOOD_D), I.tr(tx, ty, 0.0)); I.add(g, I.chair(I.WOOD), I.tr(tx, ty - 0.84, 0.0) @ I.rz(-math.pi / 2))
    lampe = _lampe_tisch(g, tx + 0.52, ty + 0.20, th)
    bl = np.array((tx - 0.04, ty - 0.12, th + 0.003)); g.box((bl[0] - 0.105, bl[1] - 0.15, th), (bl[0] + 0.105, bl[1] + 0.15, th + 0.003), PAPIER)
    for k in range(7): g.box((tx - 0.62 + 0.004 * k, ty + 0.02 - 0.003 * k, th + 0.005 * k), (tx - 0.40 + 0.004 * k, ty + 0.30 - 0.003 * k, th + 0.005 * k + 0.004), (0.88 - 0.015 * k, 0.85 - 0.015 * k, 0.76))   # Manuskriptstapel
    for k, c in enumerate(((0.30, 0.20, 0.14), (0.22, 0.30, 0.26), (0.50, 0.38, 0.20))): g.box((tx + 0.28, ty - 0.30 + 0.0 * k, th + 0.035 * k), (tx + 0.46, ty - 0.05, th + 0.035 * k + 0.032), c)   # drei Buecher
    g.revolve([(1e-4, 0.0), (0.028, 0.0), (0.03, 0.045), (0.012, 0.055), (0.012, 0.07), (1e-4, 0.07)], 12, (0.10, 0.12, 0.16), 0.0, (tx + 0.25, ty + 0.25, th))
    I.add(g, I.armchair((0.40, 0.26, 0.18)), I.tr(o[0] + 3.4, o[1] + 1.3, 0.0) @ I.rz(math.pi * 0.8))
    return dict(geo=g, lampe=lampe, blatt=bl, tisch=(tx, ty, th), figur=(tx - 0.02, ty - 0.82, math.pi / 2), regal=(o[0] + 0.3, o[1] + 1.9, 1.5))


# ------------------------------------------------------------------------------------------------ Dachboden (Zehmisch)
def boden():
    """Dachboden 6 x 4 m: Dielen, Satteldach (First in x-Richtung, 3,2 m), Sparren, Dachluke ueber der Kiste, abgedeckte alte Moebel, Kisten.
    Die Suedseite des Dachs ist aufgeschnitten (Einblick). -> dict mit Geo, Kiste (Ort, Deckelachse), Luke."""
    o = OFF_Z; g = Geo(); r = np.random.default_rng(46); L, B, Hf = 6.0, 4.0, 3.0
    for i in range(int(L / 0.16)):                                                                                   # Dielen
        x0 = o[0] + i * 0.16; c = np.array((0.36, 0.27, 0.18)) * r.uniform(0.82, 1.08); g.box((x0, o[1], -0.04), (x0 + 0.155, o[1] + B, 0.0), tuple(c))
    nz = lambda y: Hf * (1.0 - abs(y - B / 2) / (B / 2)) + 0.35                                                       # Dachflaeche (Kniestock 0,35 m)
    # Nordseite (geschlossen): Dachhaut innen (Bretter) mit Luke; Giebelwaende Ost/West
    for i in range(int(L / 0.20)):
        x0 = o[0] + i * 0.20
        if 2.3 < i * 0.20 < 3.1: continue                                                                             # Lukenoeffnung
        c = np.array((0.30, 0.22, 0.15)) * r.uniform(0.85, 1.1); g.quads([[(x0, o[1] + B / 2, nz(B / 2)), (x0 + 0.20, o[1] + B / 2, nz(B / 2)), (x0 + 0.20, o[1] + B, 0.35), (x0, o[1] + B, 0.35)]], tuple(c))
    for x0, x1, y0, y1 in ((2.3, 3.1, B / 2, B / 2 + 0.55), (2.3, 3.1, B / 2 + 1.35, B)):                              # Bretter ober- und unterhalb der Luke
        g.quads([[(o[0] + x0, o[1] + y0, nz(y0)), (o[0] + x1, o[1] + y0, nz(y0)), (o[0] + x1, o[1] + y1, nz(y1)), (o[0] + x0, o[1] + y1, nz(y1))]], (0.30, 0.22, 0.15))
    yl0, yl1 = B / 2 + 0.55, B / 2 + 1.35                                                                            # Luke: Glas als helle Flaeche
    g.quads([[(o[0] + 2.3, o[1] + yl0, nz(yl0) + 0.02), (o[0] + 3.1, o[1] + yl0, nz(yl0) + 0.02), (o[0] + 3.1, o[1] + yl1, nz(yl1) + 0.02), (o[0] + 2.3, o[1] + yl1, nz(yl1) + 0.02)]], (0.80, 0.84, 0.90), 1.2)
    for x in (0.0, L):                                                                                                # Giebel
        g.tris([[(o[0] + x, o[1], 0.0), (o[0] + x, o[1] + B, 0.0), (o[0] + x, o[1] + B / 2, nz(B / 2))]], (0.50, 0.44, 0.36)); g.quads([[(o[0] + x, o[1], 0.0), (o[0] + x, o[1] + B, 0.0), (o[0] + x, o[1] + B, 0.35), (o[0] + x, o[1], 0.35)]], (0.50, 0.44, 0.36))
    for k in range(7):                                                                                                # Sparren (beide Seiten), Pfette, Kehlbalken
        x = o[0] + 0.1 + k * 0.97
        for y_ in ((B / 2, B), (B / 2, 0.0)): I.limb(g, (x, o[1] + y_[0], nz(B / 2) - 0.06), (x, o[1] + y_[1], 0.30), 0.06, 0.06, (0.34, 0.24, 0.15), 6)
        g.box((x - 0.05, o[1] + 0.9, 2.05), (x + 0.05, o[1] + B - 0.9, 2.15), (0.32, 0.23, 0.15))
    I.limb(g, (o[0], o[1] + B / 2, nz(B / 2) - 0.08), (o[0] + L, o[1] + B / 2, nz(B / 2) - 0.08), 0.08, 0.08, (0.30, 0.21, 0.14), 6)
    I.limb(g, (o[0] + 4.4, o[1] + 1.4, 0.0), (o[0] + 4.4, o[1] + 1.4, nz(1.4) - 0.05), 0.07, 0.07, (0.32, 0.23, 0.15), 6)  # Stuetze
    # alte Sachen: abgedeckter Sessel, Koffer, Kisten, Bilderrahmen, Korb
    tuch = (0.66, 0.63, 0.56)
    s = Geo(); s.revolve([(1e-4, 0.0), (0.50, 0.0), (0.48, 0.55), (0.36, 0.95), (0.10, 1.05), (1e-4, 1.06)], 16, tuch); I.add(g, s, I.tr(o[0] + 4.9, o[1] + 2.6, 0.0) @ I.sc(1.0, 0.85, 1.0))
    for (x, y, w_, d_, h_, c) in ((1.0, 2.9, 0.7, 0.45, 0.4, (0.32, 0.24, 0.16)), (1.1, 2.9, 0.6, 0.4, 0.78, (0.40, 0.30, 0.18)), (5.2, 1.0, 0.6, 0.5, 0.5, (0.26, 0.20, 0.14)), (0.8, 1.2, 0.5, 0.36, 0.3, (0.42, 0.32, 0.20))):
        z0 = 0.4 if h_ > 0.7 else 0.0; I.add(g, I.crate(w_, d_, h_ - z0, c), I.tr(o[0] + x, o[1] + y, z0))
    g.box((o[0] + 5.5, o[1] + 1.95, 0.0), (o[0] + 5.53, o[1] + 2.65, 0.55), (0.40, 0.30, 0.18)); g.box((o[0] + 5.48, o[1] + 2.02, 0.07), (o[0] + 5.495, o[1] + 2.58, 0.48), (0.55, 0.52, 0.46))
    # die Kiste (offen spaeter): Truhe 0,80 x 0,46 x 0,40 unter der Luke; Notizbuecher darin
    kx, ky = o[0] + 2.7, o[1] + 2.55; kw, kd, kh = 0.80, 0.46, 0.40; holz = (0.38, 0.26, 0.15); dk = (0.28, 0.19, 0.11)
    g.box((kx - kw / 2, ky - kd / 2, 0.0), (kx + kw / 2, ky - kd / 2 + 0.025, kh), holz); g.box((kx - kw / 2, ky + kd / 2 - 0.025, 0.0), (kx + kw / 2, ky + kd / 2, kh), holz)
    g.box((kx - kw / 2, ky - kd / 2, 0.0), (kx - kw / 2 + 0.025, ky + kd / 2, kh), holz); g.box((kx + kw / 2 - 0.025, ky - kd / 2, 0.0), (kx + kw / 2, ky + kd / 2, kh), holz)
    g.box((kx - kw / 2, ky - kd / 2, 0.0), (kx + kw / 2, ky + kd / 2, 0.03), dk)
    for x in (-kw / 2 + 0.06, kw / 2 - 0.06): g.box((kx + x - 0.02, ky - kd / 2 - 0.006, 0.0), (kx + x + 0.02, ky - kd / 2, kh), dk)
    hefte = []
    for k in range(6):                                                                                                # kleine Notizbuecher, gestapelt
        c = ((0.18, 0.20, 0.16), (0.30, 0.18, 0.12), (0.16, 0.16, 0.20))[k % 3]; x = kx - 0.22 + 0.15 * (k % 3); y = ky - 0.05 + 0.10 * (k // 3); z = 0.03 + 0.022 * (k // 3)
        g.box((x - 0.055, y - 0.08, z), (x + 0.055, y + 0.08, z + 0.02), c); g.box((x - 0.050, y - 0.075, z + 0.003), (x + 0.058, y + 0.075, z + 0.017), (0.80, 0.76, 0.64)); hefte.append((x, y, z + 0.02))
    deckel = Geo(); deckel.box((0.0, -kw / 2, 0.0), (kd, kw / 2, 0.04), holz); deckel.box((0.0, -kw / 2 + 0.05, 0.04), (kd, -kw / 2 + 0.09, 0.05), dk); deckel.box((0.0, kw / 2 - 0.09, 0.04), (kd, kw / 2 - 0.05, 0.05), dk)
    luke = np.array((o[0] + 2.7, o[1] + B / 2 + 0.95, nz(B / 2 + 0.95)))
    return dict(geo=g, deckel=deckel, kiste=(kx, ky, kh, kw, kd), hefte=hefte, luke=luke, nz=nz)

def sohn_fig(u_greif=0.0, heben=0.0):
    """Der Sohn (Rueckenfigur, aelterer Mann in Strickjacke), kniet vor der Kiste; u_greif 0..1 = Hand geht in die Kiste, heben 0..1 = hebt ein Heft vor die Brust."""
    rz = np.array((0.42, -0.10, 0.62)) * (1 - u_greif) + np.array((0.56, -0.05, 0.30)) * u_greif; rz = rz * (1 - heben) + np.array((0.36, -0.05, 0.95)) * heben
    lz = np.array((0.40, 0.18, 0.60)) * (1 - heben) + np.array((0.36, 0.06, 0.95)) * heben
    f = I.figur(h=1.74, coat=(0.30, 0.31, 0.28), legs=(0.22, 0.21, 0.22), hair=(0.62, 0.60, 0.58), style="kurz", kneel=True, lean=0.25 + 0.15 * u_greif * (1 - heben), nod=0.30, reach=(tuple(lz), tuple(rz)))
    if heben > 0.02:
        h = (np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)) / 2; f.box((h[0] - 0.02, h[1] - 0.08, h[2] - 0.055), (h[0] + 0.0, h[1] + 0.08, h[2] + 0.055), (0.18, 0.20, 0.16))
    elif u_greif > 0.6:
        h = np.asarray(f.hands[1], float); f.box((h[0] - 0.055, h[1] - 0.08, h[2] - 0.02), (h[0] + 0.055, h[1] + 0.08, h[2]), (0.18, 0.20, 0.16))
    return f


# ------------------------------------------------------------------------------------------------ Grab (Lupe Williamson)
def grab():
    """Schneefeld 40 x 40 m, Erdhuegel mit Holzkreuz, dahinter ein Graben als dunkles Band; Williamson (khaki, Schirmmuetze) steht davor, Ruecken zur Kamera."""
    import p_weihnachtstag as PW
    o = OFF_G; g = Geo(); g.quads([[(o[0] - 60, o[1] - 60, 0.0), (o[0] + 60, o[1] - 60, 0.0), (o[0] + 60, o[1] + 60, 0.0), (o[0] - 60, o[1] + 60, 0.0)]], (0.86, 0.89, 0.95))
    h = Geo(); h.sphere((0, 0, 0), 1.0, (0.30, 0.24, 0.18), 0.0, 14, 8); I.add(g, h, I.tr(o[0], o[1] + 1.6, 0.0) @ I.sc(0.55, 1.0, 0.22))
    PW.kreuz(g, o[0], o[1] + 0.55, 0.0, 0.85, 0.52, True)
    for k in range(3): x = o[0] - 4.0 + 3.6 * k; I.add(g, h, I.tr(x, o[1] + 2.2 + 0.4 * k, 0.0) @ I.sc(0.5, 0.95, 0.2)); PW.kreuz(g, x, o[1] + 1.2 + 0.4 * k, 0.0, 0.8, 0.48)
    g.box((o[0] - 60, o[1] + 22, -0.3), (o[0] + 60, o[1] + 24, 0.25), (0.42, 0.36, 0.30))
    f = front.soldat(deutsch=False, nah=True, h=1.76, hair=(0.30, 0.22, 0.14), nod=0.25, arms=((0.15, 0.3), (0.15, 0.3))); I.add(g, f, I.place(o[0] + 0.55, o[1] - 0.8, 0.0, math.pi / 2 + 0.15))
    return dict(geo=g, kreuz=(o[0], o[1] + 0.55, 0.7))
