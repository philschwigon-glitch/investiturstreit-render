"""Staende als feste Bausteine (Rueckmeldung 13, B). Quellenlage: quellen/faktencheck.md, Abschnitt E.
Koenigliche Halle: Geldwechsler an Tischen (Nordschiff), Taubenhaendler mit Kaefigen (Suedschiff), Pferche mit Laemmern, Schafen
und Rindern (Mittelschiff) – Ort nach B. Mazar / Ritmeyer, Aufstellung ANNAHME. Weststrasse: Ladenreihe an der herodianischen
Strasse unter dem Robinson-Bogen (Grabung Mazar; Reich/Billig)."""
import math
import numpy as np
from drei import Geo
import innen as I
import gestalt as G
import berg as B
import tempel2 as T

HOLZ = (0.46, 0.33, 0.20); KORB = (0.60, 0.48, 0.30)


def tier(art="schaf"):
    """Einfaches Tier aus Kugelformen: 'schaf' (auch Lamm, kleiner aufgestellt) oder 'rind'."""
    lang, breit, hoch, bein, fell, kopf = dict(schaf=(0.36, 0.20, 0.20, 0.28, (0.90, 0.87, 0.80), (0.30, 0.26, 0.22)), rind=(0.78, 0.30, 0.34, 0.62, (0.52, 0.36, 0.24), (0.46, 0.31, 0.21)))[art]
    s = Geo(); s.sphere((0, 0, 0), 1.0, fell, 0.0, 8, 5); d = s.data(); g = Geo(); zc = bein + hoch * 0.7
    I.add(g, d, I.tr(0, 0, zc) @ I.sc(lang, breit, hoch)); g.sphere((lang * 1.05, 0, zc + hoch * 0.25), hoch * 0.50, kopf, 0.0, 6, 4)
    for sx in (-lang * 0.6, lang * 0.6):
        for sy in (-breit * 0.5, breit * 0.5): g.box((sx - 0.035, sy - 0.035, 0), (sx + 0.035, sy + 0.035, bein + 0.05), kopf)
    if art == "rind":
        for sy in (-1, 1): g.revolve([(0.035, 0.0), (0.005, 0.22)], 5, (0.88, 0.85, 0.76), 0.0, (lang * 1.05, sy * 0.13, zc + hoch * 0.55), smooth=False)
    return g


def wechslertisch(i=0):
    """Tisch mit Muenzstapeln und Waage, dahinter ein sitzender Wechsler (blickt nach -y)."""
    g = Geo(); g.box((-0.65, -0.38, 0.66), (0.65, 0.38, 0.72), HOLZ); rng = np.random.default_rng(i)
    for sx in (-0.58, 0.50):
        for sy in (-0.32, 0.25): g.box((sx, sy, 0), (sx + 0.07, sy + 0.07, 0.66), HOLZ)
    for k in range(9): x, y = rng.uniform(-0.5, 0.3), rng.uniform(-0.25, 0.25); g.revolve([(0.024, 0.72), (0.024, 0.72 + rng.uniform(0.015, 0.07))], 8, (0.80, 0.80, 0.78) if k % 3 else (0.80, 0.56, 0.21), T.METALL, (x, y, 0), cap=True)
    g.box((0.44, -0.02, 0.72), (0.47, 0.02, 1.02), T.BRONZE, T.METALL); g.box((0.30, -0.015, 1.00), (0.61, 0.015, 1.02), T.BRONZE, T.METALL)          # Waage
    for sx in (0.32, 0.59): g.revolve([(0.06, 0.84), (0.07, 0.86)], 8, T.BRONZE, T.METALL, (sx, 0, 0), cap=True)
    g.box((-0.20, 0.52, 0.0), (0.20, 0.84, 0.40), HOLZ); I.put(g, G.pilger(200 + 3 * i, sitz=0.40, arme=((0.9, 0.7, 0.05), (0.8, 0.9, 0.05)), fein=1), 0.0, 0.64, 0, -math.pi / 2)
    return g


def taubenstand(i=0):
    """Gestapelte Weidenkaefige mit Tauben, Haendler steht dahinter (blickt nach -y)."""
    g = Geo()
    for (x, y, z) in ((-0.9, 0, 0), (-0.3, 0, 0), (0.3, 0, 0), (0.9, 0, 0), (-0.6, 0, 0.42), (0.0, 0, 0.42), (0.6, 0, 0.42), (-0.3, 0, 0.84), (0.3, 0, 0.84)):
        for a, b in (((x - 0.27, y - 0.22, z), (x + 0.27, y + 0.22, z + 0.03)), ((x - 0.27, y - 0.22, z + 0.37), (x + 0.27, y + 0.22, z + 0.40))): g.box(a, b, KORB)
        for u in np.linspace(-0.26, 0.26, 7):
            g.box((x + u - 0.008, y - 0.22, z), (x + u + 0.008, y - 0.205, z + 0.40), KORB); g.box((x + u - 0.008, y + 0.205, z), (x + u + 0.008, y + 0.22, z + 0.40), KORB)
        for dx in (-0.09, 0.08): g.sphere((x + dx, y, z + 0.13), 0.07, (0.86, 0.86, 0.88), 0.0, 6, 4); g.sphere((x + dx + 0.07, y, z + 0.19), 0.035, (0.86, 0.86, 0.88), 0.0, 5, 3)
    I.put(g, G.pilger(300 + 3 * i, arme=((0.5, 0.6, 0.05), (0.2, 0.3, 0.05)), fein=1), 0.1, 0.80, 0, -math.pi / 2)
    g.box((0.72, 0.62, 0.40), (1.12, 0.98, 0.45), HOLZ)                                        # Schemel des Taubenhaendlers (Mk 11,15: "Sitze")
    for sx, sy in ((0.75, 0.65), (1.05, 0.65), (0.90, 0.92)): g.box((sx, sy, 0), (sx + 0.05, sy + 0.05, 0.40), HOLZ)
    return g


def halle(seed=3):
    """Staende in der Koeniglichen Halle. -> (Geo fest, Schafe [x,y,z,gr,r,g,b,w], Rinder dito, Meidezonen [(x,y,r)])."""
    g = Geo(); rng = np.random.default_rng(seed); a, b, u, n, lg = T._kante("S"); joch = (lg - 8.0) / 40; schafe, rinder, meiden = [], [], []
    th = math.atan2(n[0], -n[1])                                                   # Haendler auf der Suedseite, Blick nach Norden zum Hof
    def w(s, d): p = a + u * s + n * d; return float(p[0]), float(p[1])
    k = 0
    for j in range(3, 38):
        s = 4.0 + joch * (j + 0.5)
        if j % 2 == 0: x, y = w(s, T.KS[2] + 5.4); I.put(g, wechslertisch(j), x, y, 0, th); meiden.append((x, y, 1.7))                       # Wechsler im Nordschiff
        else: x, y = w(s, T.KS[0] + 3.2); I.put(g, taubenstand(j), x, y, 0, th); meiden.append((x, y, 1.9))                                   # Tauben im Suedschiff
        if j % 3 == 1:                                                                                                                     # Pferche im Mittelschiff
            art = ("lamm", "schaf", "rind")[k % 3]; k += 1; s0, s1, d0, d1 = s - 2.6, s + 2.6, T.KS[1] + 2.2, T.KS[1] + 6.4
            for (sa, sb, da, db) in ((s0, s1, d0, d0 + 0.08), (s0, s1, d1 - 0.08, d1), (s0, s0 + 0.08, d0, d1), (s1 - 0.08, s1, d0, d1)):
                for z in (0.45, 0.95): T.band(g, "S", da, db, z, z + 0.10, HOLZ, sa, sb)
            for ss in np.linspace(s0, s1, 5):
                for dd in (d0, d1 - 0.1): T.band(g, "S", dd, dd + 0.1, 0.0, 1.12, HOLZ, ss - 0.05, ss + 0.05)
            for dd in np.linspace(d0, d1 - 0.1, 3)[1:-1]:
                for ss in (s0, s1 - 0.1): T.band(g, "S", dd, dd + 0.1, 0.0, 1.12, HOLZ, ss, ss + 0.1)
            T.band(g, "S", d0 + 0.3, d0 + 0.9, 0.0, 0.35, (0.50, 0.46, 0.40), s0 + 0.4, s0 + 2.2)                                           # Trog
            for i in range(dict(lamm=9, schaf=7, rind=3)[art]):
                x, y = w(rng.uniform(s0 + 0.7, s1 - 0.7), rng.uniform(d0 + 1.2, d1 - 0.6)); gr = dict(lamm=rng.uniform(0.55, 0.66), schaf=rng.uniform(0.85, 1.0), rind=rng.uniform(0.9, 1.0))[art]
                (rinder if art == "rind" else schafe).append((x, y, 0, gr, 1, 1, 1, rng.uniform(0, 6.28)))
            x, y = w(s, (d0 + d1) / 2); meiden.append((x, y, 3.9))
            x, y = w(s1 + 0.7, d1 + 0.5); I.put(g, G.pilger(400 + j, arme=((0.3, 0.3, 0.05), (0.9, 0.6, 0.05)), fein=1), x, y, 0, th + math.pi)  # Haendler am Pferch
    return g, np.array(schafe, np.float32), np.array(rinder, np.float32), meiden


def weststrasse(seed=8, n=30):
    """Herodianische Strasse an der Westmauer (Platten) mit Ladenreihe auf der Talseite, vom Robinson-Bogen nach Norden."""
    g = Geo(); rng = np.random.default_rng(seed); a, b, u, nr, lg = T._kante("W"); s_m = lg - 12.0 - 7.6; tuch = ((0.62, 0.22, 0.16), (0.80, 0.70, 0.48), (0.24, 0.32, 0.50), (0.70, 0.52, 0.22))
    def w(s, d): p = a + u * s + nr * d; return float(p[0]), float(p[1])
    def z_(s): x, y = w(s, -8.0); return float(B.hoehe(np.array([x]), np.array([y]))[0])
    th = math.atan2(nr[1], nr[0])
    for i in range(int((n * 3.7 + 60) / 3.0)):                                                                     # Pflaster: grosse Platten, folgt dem Gefaelle
        s0 = s_m + 40.0 - i * 3.0; z0, z1 = z_(s0) + 0.06, z_(s0 - 3.0) + 0.06; c = np.array(T.PFLASTER) * rng.uniform(0.92, 1.04)
        g.quads([[(*w(s0, -0.2), z0), (*w(s0, -12.9), z0), (*w(s0 - 3.0, -12.9), z1), (*w(s0 - 3.0, -0.2), z1)]], tuple(c))
    for i in range(n):
        s1 = s_m - 7.8 - i * 3.7; s0 = s1 - 3.5; z = min(z_(s0), z_(s1)); d0, d1 = -17.0, -13.0
        T.band(g, "W", d0, d1, z - 2.0, z + 3.3, T.STEIN, s0, s1); T.band(g, "W", d0 - 0.1, d1 + 0.25, z + 3.3, z + 3.55, T.STEIN_D, s0 - 0.05, s1 + 0.05)
        T.band(g, "W", d1, d1 + 0.05, z, z + 2.5, T.DUNKEL, s0 + 0.55, s1 - 0.55)                                                            # offene Front
        c = tuch[int(rng.integers(len(tuch)))]; g.quads([[(*w(s0 + 0.2, d1 + 0.05), z + 2.95), (*w(s1 - 0.2, d1 + 0.05), z + 2.95), (*w(s1 - 0.2, d1 + 1.9), z + 2.35), (*w(s0 + 0.2, d1 + 1.9), z + 2.35)]], c)   # Sonnensegel
        for ss in (s0 + 0.25, s1 - 0.3): T.band(g, "W", d1 + 1.82, d1 + 1.9, z, z + 2.37, HOLZ, ss, ss + 0.07)
        T.band(g, "W", d1 + 0.5, d1 + 1.0, z, z + 0.85, HOLZ, s0 + 0.6, s1 - 0.6)                                                           # Ladentisch mit Ware
        for k in range(4):
            x, y = w(s0 + 0.9 + k * 0.58, d1 + 0.75); art = int(rng.integers(3))
            if art == 0: g.revolve([(0.06, z + 0.85), (0.14, z + 0.98), (0.13, z + 1.15), (0.06, z + 1.24), (0.07, z + 1.30)], 8, (0.66, 0.42, 0.28), 0.0, (x, y, 0))   # Krug
            elif art == 1: g.revolve([(0.12, z + 0.85), (0.17, z + 1.02)], 8, KORB, 0.0, (x, y, 0), cap=True); g.sphere((x, y, z + 1.02), 0.12, (0.72, 0.62, 0.30), 0.0, 6, 3)   # Korb
            else: g.box((x - 0.14, y - 0.10, z + 0.85), (x + 0.14, y + 0.10, z + 0.93), (0.86, 0.80, 0.66))                                 # Brote/Tuch
        x, y = w((s0 + s1) / 2, d1 + 0.15); I.put(g, G.pilger(500 + i * 3, arme=((0.6, 0.5, 0.05), (0.3, 0.4, 0.05)), fein=1), x, y, z, th)
    return g
