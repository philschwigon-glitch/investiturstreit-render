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


def tisch(i=0, muenzen=True):
    """Holztisch des Wechslers als eigenes Requisit: Ursprung am Boden unter der vorderen Kante (y = -0.38) – um die x-Achse dort kippt er um.
    Dicke Beine, Platte, Muenzstapel (Silber, Gold), Waage, Geldbeutel (Vorlage: Referenzbilder 04, 05)."""
    g = Geo(); rng = np.random.default_rng(i); g.box((-0.70, 0.0, 0.66), (0.70, 0.80, 0.73), HOLZ)
    for sx in (-0.62, 0.52):
        for sy in (0.05, 0.65): g.box((sx, sy, 0), (sx + 0.10, sy + 0.10, 0.66), HOLZ)
    g.box((-0.60, 0.09, 0.30), (0.60, 0.13, 0.36), HOLZ); g.box((-0.60, 0.67, 0.30), (0.60, 0.71, 0.36), HOLZ)
    if muenzen:
        for k in range(14): x, y = -0.56 + 0.115 * (k % 7) + rng.uniform(-0.01, 0.01), 0.20 + 0.16 * (k // 7) + rng.uniform(-0.02, 0.02); g.revolve([(0.036, 0.73), (0.036, 0.73 + rng.uniform(0.03, 0.14))], 8, (0.80, 0.80, 0.78) if k % 3 else (0.80, 0.56, 0.21), T.METALL, (x, y, 0), cap=True)
        g.sphere((-0.30, 0.52, 0.80), 0.10, (0.50, 0.38, 0.26), 0.0, 6, 4)                                                                  # Geldbeutel
    g.box((0.44, 0.38, 0.73), (0.48, 0.42, 1.22), T.BRONZE, T.METALL); g.box((0.24, 0.385, 1.19), (0.68, 0.415, 1.22), T.BRONZE, T.METALL)          # Waage: Staender, Balken, zwei Schalen an Ketten
    for sx in (0.26, 0.66):
        g.revolve([(0.02, 0.90), (0.10, 0.93), (0.105, 0.95)], 10, T.BRONZE, T.METALL, (sx, 0.40, 0), cap=True); g.box((sx - 0.006, 0.394, 0.95), (sx + 0.006, 0.406, 1.19), T.BRONZE, T.METALL)
    return g


def muenze():
    """Einzelne Muenze (liegt flach, Ursprung Mitte unten) – fuer springende und rollende Muenzen (Skript 8:00)."""
    return Geo().revolve([(0.012, 0.0), (0.012, 0.003)], 10, (0.80, 0.80, 0.78), T.METALL, (0, 0, 0), cap=True)


def kaefig():
    """Ein Weidenkaefig mit zwei Tauben (Ursprung Mitte unten): Boden, Deckel, Staebe – einzeln stapel- und kippbar."""
    g = Geo()
    for a_, b_ in (((-0.27, -0.22, 0.0), (0.27, 0.22, 0.03)), ((-0.27, -0.22, 0.37), (0.27, 0.22, 0.40))): g.box(a_, b_, KORB)
    for u in np.linspace(-0.26, 0.26, 7): g.box((u - 0.008, -0.22, 0), (u + 0.008, -0.205, 0.40), KORB); g.box((u - 0.008, 0.205, 0), (u + 0.008, 0.22, 0.40), KORB)
    for v in np.linspace(-0.2, 0.2, 4): g.box((-0.27, v - 0.008, 0), (-0.255, v + 0.008, 0.40), KORB); g.box((0.255, v - 0.008, 0), (0.27, v + 0.008, 0.40), KORB)
    for dx in (-0.09, 0.08): g.sphere((dx, 0, 0.13), 0.07, (0.86, 0.86, 0.88), 0.0, 6, 4); g.sphere((dx + 0.07, 0, 0.19), 0.035, (0.86, 0.86, 0.88), 0.0, 5, 3)
    return g


def schemel():
    """Dreibeiniger Schemel (Ursprung Mitte unten) – Mk 11,15: die Sitze der Taubenhaendler."""
    g = Geo(); g.box((-0.20, -0.18, 0.40), (0.20, 0.18, 0.45), HOLZ)
    for sx, sy in ((-0.17, -0.15), (0.12, -0.15), (-0.02, 0.10)): g.box((sx, sy, 0), (sx + 0.05, sy + 0.05, 0.40), HOLZ)
    return g


def korb():
    return Geo().revolve([(0.16, 0.0), (0.24, 0.20), (0.22, 0.30)], 10, KORB, 0.0, (0, 0, 0), cap=True)


KAEFIGE = ((-0.9, 0), (-0.3, 0), (0.3, 0), (0.9, 0), (-0.6, 0.42), (0.0, 0.42), (0.6, 0.42), (-0.3, 0.84), (0.3, 0.84))     # Stapel eines Taubenstands (x, z)


def wechslertisch(i=0, moebel=True):
    """Stand des Wechslers: Tisch (Requisit), dahinter der sitzende Wechsler (blickt nach -y). moebel=False: nur der Mensch und sein Hocker."""
    g = Geo()
    if moebel: I.put(g, tisch(i), 0, -0.38, 0)
    g.box((-0.20, 0.52, 0.0), (0.20, 0.84, 0.40), HOLZ); I.put(g, G.pilger(200 + 3 * i, sitz=0.40, arme=((0.9, 0.7, 0.05), (0.8, 0.9, 0.05)), fein=1), 0.0, 0.64, 0, -math.pi / 2)
    return g


def taubenstand(i=0, moebel=True):
    """Stand des Taubenhaendlers: gestapelte Weidenkaefige, Schemel, Korb; der Haendler steht dahinter (blickt nach -y)."""
    g = Geo()
    if moebel:
        k = kaefig()
        for (x, z) in KAEFIGE: I.put(g, k, x, 0, z)
        I.put(g, schemel(), 0.92, 0.80, 0); I.put(g, korb(), -1.0, 0.75, 0)
    I.put(g, G.pilger(300 + 3 * i, arme=((0.5, 0.6, 0.05), (0.2, 0.3, 0.05)), fein=1), 0.1, 0.80, 0, -math.pi / 2)
    return g


def _ort(j):
    """Wechseltisch in Joch j: am Nordrand des Mittelschiffs, zwischen den Saeulen; der Wechsler sitzt auf der Nordseite und blickt ins Schiff.
    Der Kaefigstapel desselben Jochs steht 3,2 m weiter (in s)."""
    a, b, u, n, lg = T._kante("S"); s = 4.0 + (lg - 8.0) / 40 * (j + 0.5) - 1.6; return s, T.KS[2] - 1.7, math.atan2(-n[0], n[1])


def halle(seed=3, lose=()):
    """Staende in der Koeniglichen Halle. -> (Geo fest, Schafe [x,y,z,gr,r,g,b,w], Rinder dito, Meidezonen [(x,y,r)]).
    Aufstellung (ANNAHME): am Nordrand des Mittelschiffs in jedem Joch ein Wechseltisch und daneben ein Stapel Taubenkaefige, die Haendler
    dahinter mit Blick ins Schiff, davor Kaeufer; am Suedrand Pferch an Pferch, abwechselnd Laemmer, Rinder, Schafe; dazwischen der Gang.
    lose: Joch-Nummern, deren Tisch und Kaefige NICHT fest eingebaut werden – die Szene zeichnet sie dann selbst (kippen, werfen);
    Ort und Drehung dafuer liefert stand_ort(j)."""
    g = Geo(); rng = np.random.default_rng(seed); a, b, u, n, lg = T._kante("S"); joch = (lg - 8.0) / 40; schafe, rinder, meiden = [], [], []
    def w(s, d): p = a + u * s + n * d; return float(p[0]), float(p[1])
    nord = math.atan2(n[1], n[0])
    def kunden(s, d, k, nr):                                                                                                            # Kaeufer vor dem Stand, dem Haendler zugewandt
        for q in range(k):
            x, y = w(s + (q - (k - 1) / 2) * 0.72 + rng.uniform(-0.12, 0.12), d - rng.uniform(1.15, 1.6))
            I.put(g, G.pilger(nr + q, arme=((0.6, 0.5, 0.05), (0.2, 0.3, 0.05)) if q % 2 == 0 else ((0.2, 0.2, 0.05), (0.2, 0.2, 0.05)), nod=0.12, fein=1), x, y, 0, nord + rng.normal(0, 0.25)); meiden.append((x, y, 0.7))
    for j in range(2, 38):
        s, d, th = _ort(j); x, y = w(s, d); I.put(g, wechslertisch(j, j not in lose), x, y, 0, th); meiden.append((x, y, 1.5)); kunden(s - (0.9 if j == 12 else 0.0), d, 1 if j == 12 else int(rng.integers(1, 4)), 800 + 5 * j)
        x, y = w(s + 3.2, d + 0.15); I.put(g, taubenstand(j, j not in lose), x, y, 0, th); meiden.append((x, y, 1.6)); kunden(s + 3.2, d - 0.2, 0 if j in (12, 13) else int(rng.integers(0, 3)), 1000 + 5 * j)   # die Kaefige vor der Kamera bleiben frei im Blick
        xk, yk = w(s + 1.45, d + 0.5); I.put(g, korb(), xk, yk, 0)
        sm = s + 1.6; art = ("rind", "schaf", "lamm")[j % 3]; s0, s1, d0, d1 = sm - 3.1, sm + 3.1, T.KS[1] + 1.3, T.KS[1] + 5.0                # Pferch an Pferch am Suedrand
        for (sa, sb, da, db) in ((s0, s1, d0, d0 + 0.08), (s0, s1, d1 - 0.08, d1), (s0, s0 + 0.08, d0, d1), (s1 - 0.08, s1, d0, d1)):
            for z in (0.45, 0.95): T.band(g, "S", da, db, z, z + 0.10, HOLZ, sa, sb)
        for ss in np.linspace(s0, s1, 5):
            for dd in (d0, d1 - 0.1): T.band(g, "S", dd, dd + 0.1, 0.0, 1.12, HOLZ, ss - 0.05, ss + 0.05)
        T.band(g, "S", d0 + 0.3, d0 + 0.9, 0.0, 0.35, (0.50, 0.46, 0.40), s0 + 0.4, s0 + 2.2)                                               # Trog
        for i in range(dict(lamm=12, schaf=10, rind=5)[art]):
            x, y = w(rng.uniform(s0 + 0.7, s1 - 0.7), rng.uniform(d0 + 1.0, d1 - 0.5)); gr = dict(lamm=rng.uniform(0.55, 0.66), schaf=rng.uniform(0.85, 1.0), rind=rng.uniform(0.9, 1.0))[art]
            (rinder if art == "rind" else schafe).append((x, y, 0, gr, 1, 1, 1, rng.uniform(0, 6.28)))
        x, y = w(sm, (d0 + d1) / 2); meiden.append((x, y, 3.9))
        x, y = w(s1 - 0.6, d1 + 0.5 if j not in (10, 11, 12) else d0 + 0.6); I.put(g, G.pilger(400 + j, arme=((0.3, 0.3, 0.05), (0.9, 0.6, 0.05)), fein=1), x, y, 0, th + math.pi); meiden.append((x, y, 0.7))   # Haendler am Pferch
        if j % 2 and j not in (13, 15): x, y = w(sm - 1.2, d1 + 0.6); I.put(g, G.pilger(1400 + j, fein=1), x, y, 0, th + rng.normal(0, 0.3)); meiden.append((x, y, 0.7))                         # Kaeufer am Pferch
    for i in range(41):                                                                                                                # Menschen sitzen an den Saeulen (Vorlage: Referenzbilder 06, 07)
        for d, seite in ((T.KS[1], -1), (T.KS[3], -1)):
            if rng.random() > 0.38: continue
            sc = 4.0 + joch * i
            for q in range(int(rng.integers(1, 4))):
                x, y = w(sc + (q - 1) * 0.75 + rng.uniform(-0.1, 0.1), d + seite * (1.25 + rng.uniform(0, 0.25))); wn = math.atan2(n[1], n[0]) * seite + rng.normal(0, 0.5)
                I.put(g, G.pilger(600 + i * 7 + q + int(d * 10), sitz=0.10 if rng.random() < 0.7 else 0.40, nod=rng.uniform(-0.1, 0.15), fein=1), x, y, 0, wn); meiden.append((x, y, 0.8))
    s, d, th = _ort(12)                                                                                                                # Lichtung vor dem Stand, der nah gezeigt wird
    for ds in np.arange(-5.0, 24.0, 2.2): x, y = w(s + ds, d - 3.3); meiden.append((x, y, 1.5))
    for ds in (2.0, 4.5, 7.0, 9.5, 12.0): x, y = w(s + ds, d - 5.2); meiden.append((x, y, 1.6))                                         # freier Blick auf den Schafpferch                                        # der Gang in der Blickachse bleibt frei, das Gedraenge steht an den Staenden
    return g, np.array(schafe, np.float32), np.array(rinder, np.float32), meiden


def stand_ort(j):
    """Ort (x, y) und Drehung des Wechseltischs in Joch j; der Kaefigstapel steht 3,2 m weiter in Laufrichtung der Suedkante."""
    a, b, u, n, lg = T._kante("S"); s, d, th = _ort(j); p = a + u * s + n * d
    return float(p[0]), float(p[1]), th


def weststrasse(seed=8, n=21):
    """Herodianische Strasse an der Westmauer (Platten) mit Ladenzellen AN der Mauer: die Strasse endet 10 Fuss vor der Mauer, in diesem
    Streifen liegen die Laeden (Ritmeyer, BAR 15:6, 1989; faktencheck.md F). Vom Robinson-Bogen nach Norden. Ware ist ANNAHME.
    Regieentscheidung Rueckmeldung 17: Strasse rund 8,5 m breit, 21 Laeden von 3 x 3 m."""
    g = Geo(); rng = np.random.default_rng(seed); a, b, u, nr, lg = T._kante("W"); s_m = lg - 12.0 - 7.6; tuch = ((0.62, 0.22, 0.16), (0.80, 0.70, 0.48), (0.24, 0.32, 0.50), (0.70, 0.52, 0.22))
    def w(s, d): p = a + u * s + nr * d; return float(p[0]), float(p[1])
    def z_(s): P = np.array([w(s, d) for d in (-1.0, -4.5, -8.0, -11.6)]); return max(float(B.strasse_z(np.array([P[0, 1]]))[0]), float(np.median(B.hoehe(P[:, 0], P[:, 1])))) + 0.30   # Strassenhoehe, knapp ueber dem groben Gelaendenetz
    th = math.atan2(-nr[1], -nr[0])
    for i in range(int((n * 3.35 + 60) / 3.0)):                                                                     # Pflaster: grosse Platten, folgt dem Gefaelle
        s0 = s_m + 40.0 - i * 3.0; z0, z1 = z_(s0) + 0.06, z_(s0 - 3.0) + 0.06; c = np.array(T.PFLASTER) * rng.uniform(0.92, 1.04)
        g.quads([[(*w(s0, -0.1), z0), (*w(s0, -11.6), z0), (*w(s0 - 3.0, -11.6), z1), (*w(s0 - 3.0, -0.1), z1)]], tuple(c))
        T.band(g, "W", -11.95, -11.6, min(z0, z1) - 2.0, max(z0, z1) + 0.22, T.STEIN_D, s0 - 3.0, s0)                                # Bordstein zur Talseite
    # Talseite: Haeuserzeile direkt an der Strasse (Ritmeyer zeichnet die Strasse beidseits bebaut; Gestalt ANNAHME) – die Strasse liegt so nicht frei wie ein Steg
    s = s_m + 6.0
    while s > s_m - n * 3.35 - 30.0:
        b_ = rng.uniform(5.0, 11.0); z = z_(s - b_ / 2); hh_ = rng.uniform(3.2, 7.5); t_ = rng.uniform(0.88, 1.0); c = (0.84 * t_, 0.79 * t_, 0.68 * t_)
        T.band(g, "W", -12.0 - rng.uniform(7.0, 12.0), -12.0, z - 14.0, z + hh_, c, s - b_, s - 0.25); T.band(g, "W", -12.06, -12.0, z, z + 2.0, T.DUNKEL, s - b_ / 2 - 0.5, s - b_ / 2 + 0.5)
        s -= b_
    for i in range(n):
        s1 = s_m - 7.8 - i * 3.35; s0 = s1 - 3.35; z = max(z_(s0), z_(s1)) + 0.06; d0, d1 = -3.1, -0.1                                 # Zelle 3 x 3 m licht, Trennwand 0,35
        for (sa, sb) in ((s0, s0 + 0.175), (s1 - 0.175, s1)): T.band(g, "W", d0, d1, z - 2.0, z + 3.3, T.STEIN, sa, sb)                        # Trennwaende
        T.band(g, "W", d0, d1, z + 2.6, z + 3.3, T.STEIN, s0, s1); T.band(g, "W", d0 - 0.25, d1, z + 3.3, z + 3.55, T.STEIN_D, s0 - 0.05, s1 + 0.05)   # Sturz, Dach (obere Strasse)
        T.band(g, "W", d1 - 0.05, d1, z, z + 2.6, T.DUNKEL, s0 + 0.175, s1 - 0.175); T.band(g, "W", d0, d1, z - 2.0, z + 0.05, T.STEIN_D, s0, s1)  # dunkle Rueckwand, Boden
        c = tuch[int(rng.integers(len(tuch)))]; g.quads([[(*w(s0 + 0.2, d0 - 0.05), z + 2.95), (*w(s1 - 0.2, d0 - 0.05), z + 2.95), (*w(s1 - 0.2, d0 - 1.9), z + 2.35), (*w(s0 + 0.2, d0 - 1.9), z + 2.35)]], c)   # Sonnensegel
        for ss in (s0 + 0.25, s1 - 0.3): T.band(g, "W", d0 - 1.9, d0 - 1.82, z, z + 2.37, HOLZ, ss, ss + 0.07)
        zur = math.atan2(nr[1], nr[0])                                                                                              # Kaeufer vor dem Laden (zur Mauer gewandt), Leute auf der Strasse
        for q in range(int(rng.integers(0, 3))): xx, yy = w(s0 + rng.uniform(0.6, 2.8), d0 - rng.uniform(1.0, 1.7)); I.put(g, G.pilger(1700 + 7 * i + q, arme=((0.5, 0.5, 0.05), (0.2, 0.2, 0.05)), fein=1), xx, yy, z, zur + rng.normal(0, 0.3))
        for q in range(int(rng.integers(1, 4))):
            xx, yy = w(s0 + rng.uniform(0.0, 3.3), -rng.uniform(5.6, 10.6)); I.put(g, G.pilger(1900 + 7 * i + q, kind=rng.random() < 0.12, fein=1), xx, yy, z, math.atan2(u[1], u[0]) * 1.0 + (0 if rng.random() < 0.5 else math.pi) + rng.normal(0, 0.25))
        T.band(g, "W", d0 - 1.0, d0 - 0.5, z, z + 0.85, HOLZ, s0 + 0.6, s1 - 0.6)                                                           # Ladentisch mit Ware
        for k in range(4):
            x, y = w(s0 + 0.9 + k * 0.58, d0 - 0.75); art = int(rng.integers(3))
            if art == 0: g.revolve([(0.06, z + 0.85), (0.14, z + 0.98), (0.13, z + 1.15), (0.06, z + 1.24), (0.07, z + 1.30)], 8, (0.66, 0.42, 0.28), 0.0, (x, y, 0))   # Krug
            elif art == 1: g.revolve([(0.12, z + 0.85), (0.17, z + 1.02)], 8, KORB, 0.0, (x, y, 0), cap=True); g.sphere((x, y, z + 1.02), 0.12, (0.72, 0.62, 0.30), 0.0, 6, 3)   # Korb
            else: g.box((x - 0.14, y - 0.10, z + 0.85), (x + 0.14, y + 0.10, z + 0.93), (0.86, 0.80, 0.66))                                 # Brote/Tuch
        x, y = w((s0 + s1) / 2, d0 - 0.15); I.put(g, G.pilger(500 + i * 3, arme=((0.6, 0.5, 0.05), (0.3, 0.4, 0.05)), fein=1), x, y, z, th)
    return g
