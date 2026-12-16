"""Runde 7c: Eisenbahn mit Liebe zum Detail – EINE Lok fuer alle Orte, Raeder und Stangen bewegen sich mit der Fahrt.

Annahmen (kein bestimmtes Vorbild belegt): dreifach gekuppelte Schlepptenderlok mit Vorlaufachse in der Art der bayerischen Personenzugloks um 1900,
schwarzer Kessel, rotes Fahrwerk, Messingdom; dreiachsiger Tender. Wagenanschrift "Bayern" wie bei der K.Bay.Sts.B. ueblich; Nummern erfunden.
Mass: Pufferbohle vorn bei x = 0, Fahrt nach -x, Lok bis 9,6, Tender 10,1 bis 15,8; Schienenoberkante z = 0,10 (wie reise._lok).
Nichts Feineres als ~8 cm (Flimmern in der Ferne)."""
import math
import numpy as np
from drei import Geo
import innen as I
import drei as _drei

SW = (0.10, 0.10, 0.115); SW2 = (0.14, 0.14, 0.155); ROT = (0.44, 0.10, 0.08); MESS = (0.66, 0.52, 0.22); STAHL = (0.42, 0.42, 0.44)
TREIB = ((2.6, 0.85, 0.75), (4.4, 0.85, 0.75), (6.2, 0.85, 0.75)); LAUF = ((0.8, 0.55, 0.45),); TEND = ((11.1, 0.60, 0.50), (12.9, 0.60, 0.50), (14.8, 0.60, 0.50)); YR = 0.78; KURBEL = 0.30


def rad(r, n=10, col=ROT, gegen=False):
    """Speichenrad, Achse laengs y, Mitte im Ursprung. gegen = Gegengewicht (Treibraeder)."""
    q = Geo(); w = 0.07; ri = r * 0.84
    q.revolve([(ri, -w), (r, -w), (r + 0.035, -w * 0.4), (r, w), (ri, w), (ri, -w)], 28, (0.20, 0.20, 0.22), smooth=False); q.revolve([(ri * 0.985, -w * 0.8), (ri * 1.0, -w * 0.8), (ri * 1.0, w * 0.8), (ri * 0.985, w * 0.8)], 28, col, smooth=False)
    q.revolve([(0.0, -w * 1.5), (r * 0.22, -w * 1.5), (r * 0.22, w * 1.5), (0.0, w * 1.5)], 14, col, smooth=False)
    sb = max(0.085, r * 0.11)
    for k in range(n):
        s = Geo(); s.box((r * 0.18, -sb / 2, -w * 0.55), (ri * 0.995, sb / 2, w * 0.55), col); I.add(q, s, I.rz(2 * math.pi * k / n))
    if gegen:
        for a in np.linspace(-0.55, 0.55, 7):
            s = Geo(); s.box((r * 0.50, -r * 0.13, -w * 0.7), (ri * 0.99, r * 0.13, w * 0.7), (0.30, 0.08, 0.07)); I.add(q, s, I.rz(math.pi + a))
    g = Geo(); I.add(g, q, I.rx(math.pi / 2)); return g


def _puffer(g, x, y, z, ri):
    """ri = +1: Puffer zeigt nach +x, -1: nach -x."""
    I.limb(g, (x, y, z), (x + ri * 0.42, y, z), 0.11, 0.09, SW2, 10); I.limb(g, (x + ri * 0.42, y, z), (x + ri * 0.50, y, z), 0.23, 0.23, (0.30, 0.30, 0.32), 14)


def _lampe(g, x, y, z, ri, rot=False):
    g.box((x - 0.12, y - 0.13, z), (x + 0.12, y + 0.13, z + 0.30), SW2); g.box((x - 0.07, y - 0.07, z + 0.30), (x + 0.07, y + 0.07, z + 0.38), SW2)
    xx = x + ri * 0.125; c = (1.0, 0.25, 0.15) if rot else (1.0, 0.86, 0.55)
    g.quads([[(xx, y - 0.09 * ri, z + 0.05), (xx, y + 0.09 * ri, z + 0.05), (xx, y + 0.09 * ri, z + 0.25), (xx, y - 0.09 * ri, z + 0.25)]], c, 0.9)


def lok(raeder=True, fuehrer=True):
    g = Geo()
    # Rahmen, Pufferbohle, Puffer, Haken, Lampen
    g.box((0.06, -1.22, 0.80), (9.6, 1.22, 1.14), ROT); g.box((-0.10, -1.40, 0.84), (0.06, 1.40, 1.34), ROT); g.box((-0.26, -0.10, 0.98), (-0.10, 0.10, 1.16), SW2)
    for sd in (-1, 1): _puffer(g, -0.10, sd * 0.87, 1.08, -1); _lampe(g, 0.02, sd * 0.92, 1.34, -1)
    # Rauchkammer mit Tuer, Sattel, Kessel mit Baendern, Stehkessel
    I.limb(g, (0.36, 0, 2.28), (1.95, 0, 2.28), 1.00, 1.00, SW, 26); I.limb(g, (0.24, 0, 2.28), (0.36, 0, 2.28), 0.84, 0.98, SW2, 26); I.limb(g, (0.20, 0, 2.28), (0.24, 0, 2.28), 0.50, 0.84, SW2, 26); g.sphere((0.17, 0, 2.28), 0.11, MESS, 0.0, 10, 6)
    g.box((0.70, -0.75, 1.14), (1.75, 0.75, 1.55), SW); I.limb(g, (1.95, 0, 2.28), (7.0, 0, 2.28), 0.94, 0.94, (0.085, 0.09, 0.10), 26)
    for xb in (2.02, 3.30, 4.70, 6.05): I.limb(g, (xb - 0.05, 0, 2.28), (xb + 0.05, 0, 2.28), 0.955, 0.955, (0.36, 0.30, 0.16), 26)
    g.box((6.15, -1.02, 1.14), (7.02, 1.02, 3.02), SW)
    # Schlot, Dampfdom (Messing), Sanddom, Sicherheitsventile, Pfeife
    I.limb(g, (1.2, 0, 3.12), (1.2, 0, 3.30), 0.36, 0.26, SW2, 16); I.limb(g, (1.2, 0, 3.30), (1.2, 0, 3.98), 0.24, 0.21, SW, 16); I.limb(g, (1.2, 0, 3.98), (1.2, 0, 4.12), 0.21, 0.31, SW2, 16)
    I.limb(g, (4.0, 0, 3.10), (4.0, 0, 3.50), 0.40, 0.38, MESS, 18); g.revolve([(0.38, 0.0), (0.34, 0.14), (0.22, 0.26), (0.02, 0.31)], 18, MESS, 0.0, (4.0, 0, 3.50)); I.limb(g, (2.75, 0, 3.12), (2.75, 0, 3.42), 0.30, 0.24, SW2, 14); g.sphere((2.75, 0, 3.42), 0.24, SW2, 0.0, 12, 6)
    for sd in (-1, 1): I.limb(g, (5.45, sd * 0.16, 3.14), (5.45, sd * 0.16, 3.52), 0.07, 0.055, MESS, 8)
    I.limb(g, (6.6, 0.0, 3.02), (6.6, 0.0, 3.40), 0.06, 0.05, MESS, 8); g.sphere((6.6, 0, 3.43), 0.085, MESS, 0.0, 8, 5)
    # Umlauf, Zylinder, Windleitblech gibt es 1914 nicht
    for sd in (-1, 1):
        g.box((0.10, min(sd * 0.92, sd * 1.40), 1.52), (7.0, max(sd * 0.92, sd * 1.40), 1.60), SW2)
        I.limb(g, (0.95, sd * 1.20, 0.98), (2.10, sd * 1.20, 0.98), 0.37, 0.37, SW, 16); I.limb(g, (0.88, sd * 1.20, 0.98), (0.95, sd * 1.20, 0.98), 0.30, 0.37, SW2, 16); g.box((0.95, min(sd * 0.95, sd * 1.25), 1.30), (2.10, max(sd * 0.95, sd * 1.25), 1.52), SW)
        g.box((2.10, sd * 1.20 - 0.06, 0.90), (3.05, sd * 1.20 + 0.06, 1.06), STAHL)                                                               # Gleitbahn des Kreuzkopfs
        for (xw, zw, rw) in TREIB: g.box((xw - rw * 0.9, min(sd * 0.92, sd * 1.30), 1.60), (xw + rw * 0.9, max(sd * 0.92, sd * 1.30), 1.68), SW)        # Radkaesten
    # Fuehrerhaus: Seitenwaende mit Fenster und Einstieg, Stirnwand mit runden Fenstern, Dach mit Ueberstand
    for sd in (-1, 1):
        ya, yb = min(sd * 1.34, sd * 1.40), max(sd * 1.34, sd * 1.40)
        g.box((7.0, ya, 1.14), (8.45, yb, 2.40), SW); g.box((7.0, ya, 3.12), (9.6, yb, 3.48), SW); g.box((7.0, ya, 2.40), (7.22, yb, 3.12), SW); g.box((8.25, ya, 2.40), (8.45, yb, 3.12), SW); g.box((9.44, ya, 1.14), (9.6, yb, 3.12), SW)
        g.box((8.45, ya, 1.14), (9.44, yb, 1.95), SW)                                                                                             # Einstieg: halbhohe Tuer
        g.box((7.22, min(sd * 1.35, sd * 1.41), 2.36), (8.25, max(sd * 1.35, sd * 1.41), 2.44), MESS)                                                 # Fensterbrett (Messingleiste)
        I.limb(g, (8.50, sd * 1.43, 1.30), (8.50, sd * 1.43, 2.60), 0.04, 0.04, STAHL, 6)                                                           # Griffstange (kurz, nah am Blech)
        g.box((8.5, min(sd * 1.05, sd * 1.45), 0.50), (9.4, max(sd * 1.05, sd * 1.45), 0.58), SW2)                                                  # Tritt
        q = Geo(); q.revolve([(0.001, 0.0), (0.24, 0.0), (0.24, 0.02), (0.001, 0.02)], 14, (0.34, 0.44, 0.54), 0.14, smooth=False); I.add(g, q, I.tr(6.985, sd * 0.72, 2.95) @ I.ry(-math.pi / 2))
    g.box((7.0, -1.34, 1.14), (7.06, 1.34, 3.48), SW); g.box((7.0, -1.34, 1.14), (9.6, 1.34, 1.24), (0.16, 0.13, 0.10)); g.box((7.06, -1.0, 1.24), (7.5, 1.0, 2.6), (0.10, 0.09, 0.09))
    g.box((7.20, -0.22, 1.75), (7.52, 0.22, 2.05), (1.0, 0.55, 0.20), 0.9)                                                                        # Feuertuer glueht
    g.box((6.80, -1.52, 3.48), (9.85, 1.52, 3.56), SW2); g.box((6.90, -1.05, 3.56), (9.75, 1.05, 3.64), SW2)
    if fuehrer:                                                                                                                              # Lokfuehrer lehnt im Fenster (Sinnbild, immer links in Fahrtrichtung = Suedseite am Rhein)
        for sd in (-1,):
            kp = (7.75, sd * 1.30, 2.86); g.sphere(kp, 0.115, (0.78, 0.60, 0.48), 0.0, 12, 8); g.revolve([(0.125, 0.0), (0.125, 0.07), (0.09, 0.10), (0.0, 0.11)], 12, (0.12, 0.13, 0.17), 0.0, (kp[0], kp[1], kp[2] + 0.04))
            I.limb(g, (7.75, sd * 1.22, 2.36), (7.75, sd * 1.24, 2.76), 0.20, 0.13, (0.14, 0.16, 0.22), 10); I.limb(g, (7.60, sd * 1.30, 2.62), (7.95, sd * 1.44, 2.46), 0.055, 0.05, (0.14, 0.16, 0.22), 8)
    # Tender: Rahmen, Kasten mit Bord, Kohle, Wasserdeckel, Puffer, Schlusslicht, Kupplung zur Lok
    g.box((9.6, -0.25, 0.86), (10.1, 0.25, 1.02), SW2); g.box((9.55, -1.0, 1.14), (10.15, 1.0, 1.22), (0.16, 0.13, 0.10))
    g.box((10.1, -1.22, 0.80), (15.8, 1.22, 1.12), ROT); g.box((10.1, -1.36, 1.12), (15.8, 1.36, 2.62), (0.08, 0.085, 0.095)); gruen = (0.10, 0.15, 0.13)
    for sd in (-1, 1): g.box((10.1, min(sd * 1.36, sd * 1.42), 2.56), (15.8, max(sd * 1.36, sd * 1.42), 2.70), SW2); g.box((10.3, min(sd * 1.365, sd * 1.385), 1.30), (15.6, max(sd * 1.365, sd * 1.385), 2.40), gruen)
    g.box((15.74, -1.40, 0.84), (15.90, 1.40, 1.34), ROT)
    for sd in (-1, 1): _puffer(g, 15.90, sd * 0.87, 1.08, 1)
    _lampe(g, 15.80, -0.95, 1.36, 1, rot=True)
    rng = np.random.default_rng(5)
    import natur
    for k in range(9): natur.ballen(g, np.array((10.6 + (k % 5) * 0.62 + rng.uniform(-0.1, 0.1), (k // 5 - 0.5) * 1.0 + rng.uniform(-0.3, 0.3), 2.62 + rng.uniform(0.0, 0.14))), rng.uniform(0.55, 0.75), (0.07, 0.065, 0.065), rng, 10, 6, 0.30, 0.55, 0.5)
    g.box((10.2, -1.25, 2.56), (13.6, 1.25, 2.64), (0.05, 0.05, 0.055)); g.box((13.6, -1.36, 2.56), (15.8, 1.36, 2.66), SW2); I.limb(g, (14.8, 0, 2.66), (14.8, 0, 2.80), 0.30, 0.30, SW, 14)
    for (xw, zw, rw) in TEND:
        for sd in (-1, 1): g.box((xw - 0.20, min(sd * 0.92, sd * 1.10), zw - 0.16), (xw + 0.20, max(sd * 0.92, sd * 1.10), zw + 0.22), SW2); g.box((xw - 0.62, min(sd * 0.96, sd * 1.06), zw + 0.22), (xw + 0.62, max(sd * 0.96, sd * 1.06), zw + 0.34), (0.16, 0.16, 0.17))   # Achslager und Blattfeder
    if raeder: I.add(g, fahrwerk(0.0), np.eye(4))
    return g


def _teile():
    return {"t": rad(0.75, 10, ROT, True), "l": rad(0.45, 8, ROT), "e": rad(0.50, 8, ROT)}


def _stangen(th):
    """Kuppel- und Treibstange je Seite fuer den Radwinkel th (rechte Seite um 90 Grad versetzt)."""
    g = Geo()
    for sd in (-1, 1):
        a = th + (math.pi / 2 if sd > 0 else 0.0); dx, dz = KURBEL * math.sin(a), KURBEL * math.cos(a); y = sd * (YR + 0.17)
        g.box((TREIB[0][0] + dx - 0.14, y - 0.035, 0.85 + dz - 0.075), (TREIB[2][0] + dx + 0.14, y + 0.035, 0.85 + dz + 0.075), STAHL)
        for (xw, zw, rw) in TREIB: I.limb(g, (xw + dx, y - 0.07, zw + dz), (xw + dx, y + 0.07, zw + dz), 0.11, 0.11, (0.30, 0.30, 0.32), 10)
        px, pz = TREIB[1][0] + dx, 0.85 + dz; Lt = 2.05; kx = px - math.sqrt(max(Lt * Lt - (pz - 0.98) ** 2, 0.01)); y2 = sd * (YR + 0.27)
        I.limb(g, (kx, y2, 0.98), (px, y2, pz), 0.065, 0.065, STAHL, 6); g.box((kx - 0.16, y2 - 0.07, 0.86), (kx + 0.16, y2 + 0.07, 1.10), (0.30, 0.30, 0.32)); I.limb(g, (1.9, y2, 0.98), (kx, y2, 0.98), 0.045, 0.045, (0.62, 0.62, 0.64), 6)
    return g


def fahrwerk(weg, T=None):
    """Raeder und Stangen als EIN Netz fuer den zurueckgelegten Weg (m, Fahrt nach -x)."""
    T = T or _teile(); g = Geo(); th = -weg / 0.75
    for (xw, zw, rw) in TREIB:
        for sd in (-1, 1): I.add(g, T["t"], I.tr(xw, sd * YR, zw) @ I.ry(th + (math.pi / 2 if sd > 0 else 0.0)))
    for (L_, key) in ((LAUF, "l"), (TEND, "e")):
        for (xw, zw, rw) in L_:
            for sd in (-1, 1): I.add(g, T[key], I.tr(xw, sd * YR, zw) @ I.ry(-weg / rw + xw))
    I.add(g, _stangen(th), np.eye(4)); return g


class Fahrwerk:
    """Haelt die Radteile und baut das Fahrwerk je Bild neu (altes Netz wird freigegeben)."""
    def __init__(self, R): self.R = R; self.T = _teile(); self.alt = None
    def zeichne(self, M0, weg):
        R = self.R
        if self.alt is not None:
            sv = R._svao.pop(id(self.alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(self.alt[0]), None); self.alt[0].release()
            if vbo is not None: vbo.release()
        self.alt = R.mesh(fahrwerk(weg, self.T)); R.draw(self.alt, M0)


def wagen_zier(g, L, art="p", na=5, y1=1.35, z0=1.05, z1=3.25, col=None):
    """Kleinteile an einem zweiachsigen Wagen (x = 0..L): Puffer mit Tellern, Achslager, Blattfedern, Zughaken; Personenwagen: Lueftersauger je Abteil,
    Tuergriffe, Gurtleiste; Gueterwagen: Schraegstreben, Zettelkasten."""
    for xb, ri in ((0.0, -1), (L, 1)):
        g.box((min(xb, xb + ri * 0.10), -1.30, 0.86), (max(xb, xb + ri * 0.10), 1.30, 1.22), (0.13, 0.12, 0.12)); g.box((min(xb + ri * 0.10, xb + ri * 0.26), -0.09, 0.96), (max(xb + ri * 0.10, xb + ri * 0.26), 0.09, 1.12), SW2)
        for sd in (-1, 1): _puffer(g, xb + ri * 0.10, sd * 0.87, 1.04, ri)
    for xw in ((1.9, L - 1.9) if art == "p" else (1.8, L - 1.8)):
        for sd in (-1, 1):
            g.box((xw - 0.19, min(sd * 0.90, sd * 1.08), 0.44), (xw + 0.19, max(sd * 0.90, sd * 1.08), 0.80), SW2); g.box((xw - 0.70, min(sd * 0.94, sd * 1.04), 0.80), (xw + 0.70, max(sd * 0.94, sd * 1.04), 0.92), (0.17, 0.17, 0.18))
            for dx in (-0.70, 0.62): g.box((xw + dx, min(sd * 0.94, sd * 1.04), 0.90), (xw + dx + 0.08, max(sd * 0.94, sd * 1.04), 1.05), (0.13, 0.13, 0.14))
            I.limb(g, (xw, sd * 0.66, 0.60), (xw, sd * 0.90, 0.60), 0.10, 0.10, (0.20, 0.20, 0.22), 8)
    if art == "p":
        a = L / na
        for i in range(na):
            xm = (i + 0.5) * a; I.limb(g, (xm, 0, z1 + 0.34), (xm, 0, z1 + 0.52), 0.13, 0.13, (0.24, 0.24, 0.25), 10); I.limb(g, (xm, 0, z1 + 0.52), (xm, 0, z1 + 0.58), 0.20, 0.16, (0.20, 0.20, 0.21), 10)
            for sd in (-1, 1): g.box((xm + 0.30, min(sd * (y1 + 0.005), sd * (y1 + 0.06)), 1.78), (xm + 0.44, max(sd * (y1 + 0.005), sd * (y1 + 0.06)), 1.88), MESS)
        for sd in (-1, 1):
            for xs in (0.05, L - 0.17): g.box((xs, min(sd * (y1 + 0.005), sd * (y1 + 0.05)), z0), (xs + 0.12, max(sd * (y1 + 0.005), sd * (y1 + 0.05)), z1), tuple(np.asarray(col, float) * 0.72) if col is not None else (0.10, 0.16, 0.11))
    else:
        c = np.asarray(col if col is not None else (0.40, 0.25, 0.17), float) * 0.80; m = L / 2
        for sd in (-1, 1):
            ya, yb = min(sd * (y1 + 0.005), sd * (y1 + 0.045)), max(sd * (y1 + 0.005), sd * (y1 + 0.045))
            for (xa, xb) in ((0.10, m - 1.15), (m + 1.15, L - 0.10)):
                za, zb = (z0 + 0.12, z1 - 0.12) if xa < m else (z1 - 0.12, z0 + 0.12); yo = sd * (y1 + 0.045); yi = sd * (y1 + 0.005); b = 0.085
                P = [(xa, za - b), (xa + 0.16, za - b), (xb, zb + b), (xb - 0.16, zb + b)] if za < zb else [(xa, za + b), (xb - 0.16, zb - b), (xb, zb - b), (xa + 0.16, za + b)]      # echte Schraegstrebe (Brett 16 cm), nicht getreppt
                F = [(px, yo, pz) for (px, pz) in P]; F = F if sd < 0 else F[::-1]; g.quads([F], tuple(c))
                for k in range(4):
                    (ax, az), (bx, bz) = P[k], P[(k + 1) % 4]; Q = [(ax, yo, az), (bx, yo, bz), (bx, yi, bz), (ax, yi, az)]; g.quads([Q if sd > 0 else Q[::-1]], tuple(c * 0.8))
            if _drei.LOOK: yk = sd * (y1 + 0.085); g.box((0.5, min(yi, yk), z0 + 0.45), (0.95, max(yi, yk), z0 + 0.80), (0.12, 0.11, 0.10))   # Runde 9: der Kasten lag in derselben Ebene wie die Schraegstrebe (Flimmern) -> 4 cm davor
            else: g.box((0.5, ya, z0 + 0.45), (0.95, yb, z0 + 0.80), (0.12, 0.11, 0.10))                                                                # Zettelkasten
    return g
