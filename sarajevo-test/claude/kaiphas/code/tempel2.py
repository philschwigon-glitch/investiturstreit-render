"""Tempelberg um 30 n. Chr., zweite Fassung: echtes Trapez (lage.py), Mauern mit Quaderlagen (berg.py), Hallen, Koenigliche Halle,
innerer Bezirk nach Mischna Middot (Masse) und Josephus, Bell. 5,184-247 (Hallen, Fassade, Stufen, Antonia).
Elle = 0,525 m (Ritmeyer). Entscheidungen bei widerspruechlichen Quellen: quellen/entscheidungen.md.
Der innere Bezirk hat eigene Koordinaten (Ursprung = Mitte des Allerheiligsten = Fels unter dem Felsendom, +x = Osten, Achse
senkrecht zur Ostmauer wie bei Ritmeyer); H_M bringt ihn in den Rahmen."""
import math
import numpy as np
from drei import Geo
import innen as I
import lage as L
import berg as B

E = 0.525
MARMOR = (0.84, 0.83, 0.79); STEIN = B.STEIN; STEIN_D = (0.74, 0.69, 0.58); PFLASTER = (0.66, 0.61, 0.52); GOLD = (1.0, 0.78, 0.30); BLATTGOLD = (0.78, 0.58, 0.24); WEISS = (0.93, 0.915, 0.875)
ZIEGEL = (0.66, 0.39, 0.27); BRONZE = (0.72, 0.50, 0.22); ZEDER = (0.38, 0.30, 0.24); DUNKEL = (0.08, 0.07, 0.06); BURG = (0.70, 0.65, 0.55)
SW, SO, NO, NW = L.ECKEN
KANTEN = dict(S=(SW, SO), O=(SO, NO), N=(NO, NW), W=(NW, SW))
HT = 30 * E                 # Tiefe der Doppelhallen (Bell. 5,190: 30 Ellen)
HH = 25 * E                 # Saeulenhoehe (25 Ellen)
DACH = HH + 1.4             # Oberkante Hallendach (begehbar; dort stehen die Posten)
HH_O = 16 * E               # Osthalle niedriger (Middot 2,4; Regieentscheidung Rueckmeldung 17); 16 Ellen sind ANNAHME


def hh(k): return HH_O if k == "O" else HH


def dach(k): return hh(k) + 1.4

MAUER = 4.6                 # Staerke der Umfassungsmauer
KS = (MAUER, MAUER + 9.1, MAUER + 9.1 + 13.7, MAUER + 9.1 + 13.7 + 9.1)   # Koenigliche Halle: Saeulenreihen (Abstand von der Suedkante)
KH_S, KH_M = 15.2, 30.5     # Hoehe Seitenschiffe / Mittelschiff (Ant. 15,415: 50 Fuss, Mittelschiff doppelt)

# ---- innerer Bezirk: Lage und Hoehen
PHI = -math.atan2(NO[0] - SO[0], NO[1] - SO[1])
_F = L.rahmen(35.23540, 31.77805)                                       # Kuppel des Felsendoms (nur auf die Bogensekunde genau)
WEST = 63 * 0.525                                                       # Bezirk nach Westen: Ostrand 116 Ellen zwischen Frauenhof und Ostmauer-Innenkante (faktencheck-tempel-recherche.md, 3; Ritmeyers Plan)
H0 = (float(_F[0]) - WEST * math.cos(PHI), float(_F[1]) - WEST * math.sin(PHI))
H_M = I.tr(H0[0], H0[1], 0.0) @ I.rz(PHI)
_Hi = np.linalg.inv(H_M)
AZ_W, AZ_O = -38 * E, 149 * E          # Azara (187 Ellen, m. Middot 5,1): 11 hinter dem Haus, 100 Haus, 22, Altar 32, 11 Priester, 11 Israel
BR = 67.5 * E                          # halbe Breite (135 Ellen)
FR_O = AZ_O + 135 * E                  # Ostende des Frauenhofs
Z_HEL = 12 * 0.5 * E; Z_FRAU = Z_HEL; Z_ISR = Z_FRAU + 15 * 0.5 * E; Z_PRI = Z_ISR + 2.5 * E; Z_HAUS = Z_PRI + 6 * E     # Middot 2,3: 12 Stufen je 1/2 Elle; 2,5: 15 Stufen; 2,6: 2,5 Ellen; 4,6: Fundament 6 Ellen
HAUS_W, HAUS_O = -27 * E, 73 * E       # Tempelhaus 100 Ellen lang (m. Middot 4,7); Ursprung = Mitte des Allerheiligsten: 10 + 6 + 6 + 5 Ellen bis zur Westwand
HAUS_H = 100 * E
ALTAR_X = HAUS_O + 22 * E + 16 * E
STUFEN_B = 12 * 0.5 * E                # zwoelf Stufen, Tritt je eine halbe Elle (Middot 2,3)
SOREG_D = E * 10 + STUFEN_B + 3.0      # Abstand der Schranke von der Hofmauer


def lokal(x, y):
    """Rahmen -> Koordinaten des inneren Bezirks."""
    x, y = np.asarray(x, float), np.asarray(y, float); return _Hi[0, 0] * x + _Hi[0, 1] * y + _Hi[0, 3], _Hi[1, 0] * x + _Hi[1, 1] * y + _Hi[1, 3]


def rahmen(x, y, z=0.0):
    p = H_M @ np.array([x, y, z, 1.0]); return float(p[0]), float(p[1]), float(p[2])


def _kante(k):
    a, b = np.array(KANTEN[k], float); d = b - a; lg = float(np.linalg.norm(d)); u = d / lg; return a, b, u, np.array([-u[1], u[0]]), lg


PFLASTER_M, SAEULE_M = 20.0, 30.0      # weitere Marken (Rueckmeldung 32): Pflaster 20 + Ton der Platte + 2 x (0 neutral, 1 warm, 2 kuehl); Saeulen 30
STUFE = 10.0                # Marke im Leuchtkanal: Stufenkoerper - der Shader glaettet Tritt und Setzstufe in der Ferne zu einer Flaeche (Rueckmeldung 31, P1-P3)
def _mitt(a, b): return tuple((x + y) / 2 for x, y in zip(a, b))


def band(g, k, d0, d1, z0, z1, col, s0=0.0, s1=None, emi=0.0):
    """Quader entlang der Kante k, von d0 bis d1 nach innen eingerueckt, zwischen s0 und s1 entlang der Kante."""
    a, b, u, n, lg = _kante(k); s1 = lg if s1 is None else s1
    P = [a + u * s0 + n * d0, a + u * s1 + n * d0, a + u * s1 + n * d1, a + u * s0 + n * d1]
    v = np.array([[*p, z0] for p in P] + [[*p, z1] for p in P]); f = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]]
    g.quads(v[f], col, emi); return g


def in_halle(x, y):
    """True unter einem Hallendach (W, N, O: HT tief; S: Koenigliche Halle)."""
    x, y = np.asarray(x, float), np.asarray(y, float); r = np.zeros(np.broadcast(x, y).shape, bool)
    for k, tiefe in (("W", HT), ("N", HT), ("O", HT), ("S", KS[3] + 1.0)):
        a, b, u, n, lg = _kante(k); r |= ((x - a[0]) * n[0] + (y - a[1]) * n[1]) < tiefe
    return r


# Treppenausgaenge der Hulda-Tunnel im Hof (noerdlich der Koeniglichen Halle): (Abstand s entlang der Suedkante, Breite)
TUNNEL = ((91.0, 12.8), (199.0, 15.0))      # Doppeltor ~ 91 m von der SW-Ecke, Dreifachtor ~ 82 m von der SO-Ecke
T_D0, T_D1 = KS[3] + 6.0, KS[3] + 30.0      # Oeffnung im Pflaster (Abstand von der Suedkante)


def im_schacht(x, y, rand=0.0):
    a, b, u, n, lg = _kante("S"); x, y = np.asarray(x, float), np.asarray(y, float); s = (x - a[0]) * u[0] + (y - a[1]) * u[1]; d = (x - a[0]) * n[0] + (y - a[1]) * n[1]
    r = np.zeros(s.shape, bool)
    for s0, w in TUNNEL: r |= (np.abs(s - s0) < w / 2 + rand) & (d > T_D0 - rand) & (d < T_D1 + rand)
    return r


def pflaster(seed=2, feld=0.75):
    """Hofpflaster aus grossen Platten in Bahnen (Josephus, Bell. 5,192: der offene Hof mit Steinen aller Art gepflastert). Plattenmass
    nach dem herodianischen Strassenpflaster an der Suedwestecke (Platten rund 3 x 1,5 m, s. quellen/tempel-quellen.md): Bahnen 1,5 m
    breit, Platten 2,25-3,75 m lang, im Verband versetzt. Dass der Hof so gepflastert war wie die Strasse, ist ANNAHME.
    Keine Fugen als Geometrie (die wuerden in der Ferne flimmern) – das Muster entsteht nur aus dem Ton der Platten, dazu Staub in
    grossen weichen Flecken. Unter den Schaechten ausgespart."""
    g = Geo(); rng = np.random.default_rng(seed); xs = np.arange(-165, 165, feld); ys = np.arange(-252, 252, feld); nb = 2
    bahn = (np.arange(len(ys)) // nb); platte = np.zeros((len(ys), len(xs)), int); nr = 0
    for r in range(bahn.max() + 1):
        z = np.zeros(len(xs), int); i = -int(rng.integers(0, 6))
        while i < len(xs):
            l = int(rng.integers(3, 6)); z[max(i, 0):i + l] = nr; nr += 1; i += l
        platte[bahn == r] = z[None]
    ton_p = rng.uniform(0.87, 1.05, nr); warm = rng.random(nr); farbe = np.array(PFLASTER)[None] * ton_p[:, None] * np.where(warm[:, None] < 0.14, np.array([[1.03, 0.97, 0.90]]), np.where(warm[:, None] > 0.90, np.array([[0.96, 0.98, 1.01]]), 1.0))
    X, Y = np.meshgrid(xs + feld / 2, ys + feld / 2); ok = L.in_plattform(X, Y, 2.2) & ~im_schacht(X, Y, -0.2)
    staub = 1.0 + 0.05 * np.sin(X * 0.041 + 1.9 * np.sin(Y * 0.023)) * np.sin(Y * 0.037 + 1.4 * np.sin(X * 0.019 + 1.0)) + 0.025 * np.sin(X * 0.13 + Y * 0.09)
    # Ton und Faerbung der Platte stehen als Marke im Leuchtkanal, der Shader setzt sie ein und blendet sie in der Ferne auf den Mittelton
    # (Rueckmeldung 32: Platten unter wenigen Bildpunkten flimmern sonst als Karomuster); in der Farbe bleibt nur der grossflaechige Staub.
    marke = (PFLASTER_M + ton_p + 2.0 * np.where(warm < 0.14, 1.0, np.where(warm > 0.90, 2.0, 0.0)))[platte][ok]
    ton = (np.array(PFLASTER)[None, None] * staub[..., None])[ok]; X, Y = X[ok], Y[ok]; h = feld / 2
    Q = np.stack([np.stack([X - h, Y - h, 0 * X], 1), np.stack([X + h, Y - h, 0 * X], 1), np.stack([X + h, Y + h, 0 * X], 1), np.stack([X - h, Y + h, 0 * X], 1)], 1)
    g.quads(Q, ton, marke); return g


def saeule(seg=14):
    """Einheitssaeule (Hoehe 1): Basis, Schaft mit leichter Schwellung, korinthisches Kapitell (vereinfacht als Kelch), Deckplatte."""
    g = Geo(); r = 0.056
    g.box((-r * 1.5, -r * 1.5, 0), (r * 1.5, r * 1.5, 0.022), MARMOR, SAEULE_M)
    g.revolve([(r * 1.35, 0.022), (r * 1.38, 0.04), (r * 1.12, 0.055), (r * 1.2, 0.07), (r, 0.085), (r * 1.0, 0.35), (r * 0.86, 0.885), (r * 0.92, 0.895), (r * 0.9, 0.91), (r * 1.25, 0.955), (r * 1.42, 0.975)], seg, MARMOR, SAEULE_M, smooth=True)
    g.box((-r * 1.55, -r * 1.55, 0.975), (r * 1.55, r * 1.55, 1.0), MARMOR, SAEULE_M)
    return g


def saeulen():
    """Instanzen [x, y, z, hoehe, r, g, b] aller Hallensaeulen."""
    out = []; w = (1.0, 1.0, 1.0)
    for k in ("W", "N", "O"):
        a, b, u, n, lg = _kante(k); n_s = int(lg / 4.6)
        for d in (MAUER + (HT - MAUER) / 2, HT - 0.9):
            for i in range(n_s + 1):
                p = a + u * (lg * i / n_s) + n * d
                if L.in_plattform(p[0], p[1], HT - 1.5) or abs(d - (HT - 0.9)) < 0.01 and L.in_plattform(p[0], p[1], HT - 2.0) or d < HT - 1.0 and L.in_plattform(p[0], p[1], 8.0):
                    if not in_ks(p[0], p[1]): out.append((p[0], p[1], 0.0, hh(k), *w))
    a, b, u, n, lg = _kante("S"); n_s = 40                                                 # Koenigliche Halle: 162 Saeulen in vier Reihen (die vierte in der Wand)
    for j, d in enumerate(KS):
        for i in range(n_s + (1 if j < 2 else 0)):
            p = a + u * (4.0 + (lg - 8.0) * i / (n_s - (0 if j < 2 else 1))) + n * (d + (0.5 if j == 0 else 0.0)); out.append((p[0], p[1], 0.0, KH_S - 1.3, *w))
    return np.array(out, np.float32)


def in_ks(x, y):
    a, b, u, n, lg = _kante("S"); return ((x - a[0]) * n[0] + (y - a[1]) * n[1]) < KS[3] + 1.5


def hallen():
    """Mauerkrone innen, Hallendaecher mit Bruestung, Koenigliche Halle (Daecher, Lichtgaden), Zederndecken."""
    g = Geo()
    for k in ("W", "N", "O"):
        h_, d_ = hh(k), dach(k)
        band(g, k, 0.12, MAUER, -1.0, B.HALLE_Z_O if k == "O" else B.HALLE_Z, STEIN)           # Mauer (Innenseite und Krone)
        band(g, k, MAUER, HT + 0.5, h_, h_ + 0.5, ZEDER); band(g, k, MAUER, HT + 0.7, h_ + 0.5, d_, STEIN_D)      # Decke, Dachplatte
        band(g, k, HT + 0.2, HT + 0.7, d_, d_ + 0.9, STEIN)                                     # Bruestung zum Hof
        band(g, k, HT - 1.7, HT + 0.4, h_ - 1.3, h_, MARMOR)                                     # Gebaelk ueber der vorderen Reihe
    band(g, "S", 0.12, MAUER, -1.0, KH_S + 2.4, STEIN)
    for d0, d1 in ((MAUER, KS[1]), (KS[2], KS[3] + 0.8)):
        band(g, "S", d0, d1, KH_S - 1.3, KH_S - 0.8, ZEDER); band(g, "S", d0, d1 + 0.2, KH_S - 0.8, KH_S, STEIN_D)
    band(g, "S", KS[3] - 0.9, KS[3] + 1.0, KH_S - 1.3 - 1.2, KH_S - 1.3, MARMOR); band(g, "S", KS[3] + 0.5, KS[3] + 1.0, KH_S, KH_S + 0.9, STEIN)
    a, b, u, n, lg = _kante("S"); joch = (lg - 8.0) / 40
    for d in KS[1:3]:
        # Obergaden des Mittelschiffs: Wand mit rechteckigen Fenstern zwischen Pilastern (Rueckmeldung 17 b; Ant. 15,415: die Vorderwand
        # des hoeheren Mittelschiffs mit eingebundenen Saeulen). Fenstermass ANNAHME.
        za, zb = KH_S + 0.6, KH_M - 1.6; f0, f1, fw = za + 3.6, za + 9.4, 2.7
        band(g, "S", d - 0.8, d + 0.8, KH_S - 1.3 - 1.2, za, MARMOR)                                # Gebaelk ueber den Saeulen
        band(g, "S", d - 0.55, d + 0.55, za, f0, MARMOR); band(g, "S", d - 0.55, d + 0.55, f1, zb, MARMOR)   # Bruestungszone, Sturzzone
        band(g, "S", d - 0.70, d + 0.70, f0 - 0.35, f0, WEISS); band(g, "S", d - 0.70, d + 0.70, za, za + 0.5, WEISS)   # Sohlbankgesims, Sockel
        band(g, "S", d - 0.8, d + 0.8, zb, KH_M - 0.9, MARMOR); band(g, "S", d - 1.0, d + 1.0, KH_M - 1.25, KH_M - 0.9, WEISS)   # Gebaelk, Kranzgesims
        for i in range(41):
            sc = 4.0 + joch * i; s0 = max(0.0, sc - (joch - fw) / 2); s1 = min(lg, sc + (joch - fw) / 2)
            band(g, "S", d - 0.55, d + 0.55, f0, f1, MARMOR, s0, s1)                               # Wandfeld zwischen den Fenstern
            band(g, "S", d - 0.85, d + 0.85, za + 0.5, zb - 0.7, WEISS, sc - 0.55, sc + 0.55)      # Pilaster
            band(g, "S", d - 0.95, d + 0.95, zb - 0.7, zb, WEISS, sc - 0.70, sc + 0.70)            # Kapitell
            if i < 40:
                for ss in (sc + joch / 2 - fw / 2 - 0.18, sc + joch / 2 + fw / 2): band(g, "S", d - 0.62, d + 0.62, f0, f1 + 0.3, WEISS, ss, ss + 0.18)   # Gewaende
                band(g, "S", d - 0.62, d + 0.62, f1, f1 + 0.3, WEISS, sc + joch / 2 - fw / 2, sc + joch / 2 + fw / 2)                                      # Sturz
    band(g, "S", KS[1] - 1.2, KS[2] + 1.2, KH_M - 0.9, KH_M - 0.4, ZEDER); band(g, "S", KS[1] - 1.4, KS[2] + 1.4, KH_M - 0.4, KH_M, STEIN_D)
    # Kassettendecke aus Zeder (Ant. 15,416: Decken mit tief geschnitztem Holzwerk; Form der Kassetten nach Referenzbild 07 – ANNAHME)
    balken = (0.30, 0.23, 0.18)
    for d0, d1, zc in ((MAUER, KS[1], KH_S - 1.3), (KS[2], KS[3], KH_S - 1.3), (KS[1], KS[2], KH_M - 0.9)):
        nq = int(lg / 2.28)
        for i in range(nq + 1): s_ = lg * i / nq; band(g, "S", d0 + 0.3, d1 - 0.3, zc - (0.55 if i % 3 == 0 else 0.30), zc, balken, max(0.0, s_ - 0.16), min(lg, s_ + 0.16))
        nl = max(2, int(round((d1 - d0) / 2.3)))
        for k in range(1, nl): d = d0 + (d1 - d0) * k / nl; band(g, "S", d - 0.14, d + 0.14, zc - 0.30, zc, balken)
    # Flachdach, begehbar (Ant. 15,412; Peleg-Barkat 2018: keine Dachziegel in Herodes' Bauten) – kein Ziegel- oder Giebeldach
    for s0, s1 in ((0.0, 1.2), (lg - 1.2, lg)): band(g, "S", MAUER, KS[3] + 0.8, 0.0, KH_S, STEIN, s0, s1); band(g, "S", KS[1] - 0.8, KS[2] + 0.8, KH_S, KH_M, STEIN, s0, s1)   # Stirnwaende
    for d in (KS[1] - 1.4, KS[2] + 0.9): band(g, "S", d, d + 0.5, KH_M, KH_M + 0.9, STEIN)                                                # Bruestung des oberen Dachs
    return g


def schuschan():
    """Schuschan-Tor in der Ostmauer, in der Achse des Heiligtums (Middot 1,3: das Osttor, darauf die Burg Susa abgebildet; 2,4: der Priester
    auf dem Oelberg sieht ueber die niedrige Ostmauer durch die Tore in den Eingang des Hauses). Gestalt ANNAHME: einfaches Tor mit Gewaende und
    Sturz, kleiner Torbau ueber der Mauerkrone, aussen ein Absatz und eine Treppe an der Mauer hinab nach Sueden."""
    g = Geo(); a, b, u, n, lg = _kante("O"); p = np.array(rahmen(FR_O + 60.0, 0.0)[:2]); s0 = float((p - a) @ u); bw, bh = 2.6, 6.0; zk = B.HALLE_Z_O
    band(g, "O", -0.5, MAUER + 0.3, 0.0, bh, DUNKEL, s0 - bw, s0 + bw)                               # Durchgang
    for sg in (-1, 1): band(g, "O", -0.8, MAUER + 0.5, 0.0, bh + 0.6, MARMOR, s0 + sg * bw - (0.9 if sg < 0 else 0.0), s0 + sg * bw + (0.9 if sg > 0 else 0.0))   # Gewaende
    band(g, "O", -0.9, MAUER + 0.6, bh, bh + 1.3, MARMOR, s0 - bw - 1.3, s0 + bw + 1.3); band(g, "O", -1.1, MAUER + 0.8, bh + 1.3, bh + 1.7, WEISS, s0 - bw - 1.6, s0 + bw + 1.6)
    band(g, "O", -0.6, MAUER + 0.4, zk, zk + 3.4, STEIN, s0 - bw - 3.0, s0 + bw + 3.0); band(g, "O", -0.9, MAUER + 0.7, zk + 3.4, zk + 3.9, WEISS, s0 - bw - 3.3, s0 + bw + 3.3)   # Torbau ueber der Krone
    band(g, "O", -5.0, 0.0, -30.0, 0.0, STEIN, s0 - bw - 3.0, s0 + bw + 3.0); band(g, "O", -5.0, -4.6, 0.0, 1.0, STEIN, s0 - bw - 3.0, s0 + bw + 3.0)                         # Absatz mit Bruestung
    for i in range(60): s1 = s0 - bw - 3.0 - i * 0.45; band(g, "O", -3.2, 0.0, -34.0, -(i + 1) * 0.2, STEIN if i % 2 else STEIN_D, s1 - 0.47, s1)                              # Treppe an der Mauer hinab
    return g


def schaechte():
    """Treppen aus den Hulda-Tunneln: Schacht mit Bruestung, Stufen steigen nach Norden zum Hof."""
    g = Geo(); a, b, u, n, lg = _kante("S"); tief = 5.0
    for s0, w in TUNNEL:
        st = 20; ln = T_D1 - T_D0
        for i in range(st):                                                                    # Stufen
            d0 = T_D0 + ln * i / st; band(g, "S", d0, d0 + ln / st + 0.02, -tief - 1.0, -tief + tief * (i + 1) / st, STEIN_D, s0 - w / 2, s0 + w / 2, STUFE)
        for (sa, sb, da, db) in ((s0 - w / 2 - 0.5, s0 - w / 2, T_D0 - 0.5, T_D1), (s0 + w / 2, s0 + w / 2 + 0.5, T_D0 - 0.5, T_D1), (s0 - w / 2 - 0.5, s0 + w / 2 + 0.5, T_D0 - 0.5, T_D0)):
            band(g, "S", da, db, -tief - 1.0, 1.0, STEIN, sa, sb)                              # Wangen und Bruestung
        band(g, "S", T_D0 - 0.45, T_D0 - 0.05, -tief - 1.0, 0.0, DUNKEL, s0 - w / 2, s0 + w / 2)   # dunkle Tunnelmuendung
    return g


GOLD_M = (1.0, 0.74, 0.27); SILBER = (0.80, 0.80, 0.78); METALL = -1.0      # Emission < 0 = Metall (Glanzlicht, Himmelsspiegelung) im Shader
RT = 24 * E                               # Tiefe des Kammerrings im Norden und Sueden (nach Ritmeyers Plan)
BRA = BR + RT                             # halbe Breite des Bezirks aussen
Z_MAUER = 40 * E                          # Mauerkrone: aussen 40 Ellen ueber dem Hof, innen 25 (Bell. 5,196)
TORE_X = tuple(AZ_W + 187 * E * f for f in (0.13, 0.60, 0.83))    # drei Tore je Seite in die Azara, eines in den Frauenhof (Bell. 5,198)
FENSTER = (0.16, 0.14, 0.12)


SCHATTEN = (0.40, 0.38, 0.35)


HAUS_T = (0.95, 0.925, 0.86)                # das Haus: weisser Stein (Bell. 5,223), eine Spur waermer als reines Weiss
KALK_W = (0.93, 0.89, 0.80)                # warmer heller Kalkstein der Bezirksmauern (wie Hallen und Umfassung, nur heller)


def _quader(g, p, q, aus, za, zb, seed, ton=KALK_W, vor=0.02, lage=2 * E):
    """Quaderhaut vor einer glatten Wand (eigene Koordinaten des Bezirks): glatte, laengliche Quader (Lage zwei Ellen = 1,05 m, 2 bis 5 m lang),
    die Fuge nur als feine Schattenlinie (2 cm), kaum Streuung im Ton. aus = Aussenrichtung (x, y). Fugenbild ANNAHME (Rueckmeldung 19)."""
    p, q = np.array(p, float), np.array(q, float); o = np.array(aus, float); u = q - p; lg = float(np.linalg.norm(u))
    if lg < 0.6 or zb - za < 0.8: return
    u /= lg; rng = np.random.default_rng(abs(int(seed)) + 1); t = np.array(ton); f = 0.01; Q, C = [], []
    def quad(s0, s1, z0, z1, d, c):
        a0, a1 = p + u * s0 + o * d, p + u * s1 + o * d; qd = [(a0[0], a0[1], z0), (a1[0], a1[1], z0), (a1[0], a1[1], z1), (a0[0], a0[1], z1)]
        Q.append(qd if -u[1] * o[0] + u[0] * o[1] < 0 else qd[::-1]); C.append(c)
    quad(0, lg, za, zb, vor, t * 0.80)                                                           # Fugengrund (heller: Fugen unter Pixelgroesse flimmern sonst, Rueckmeldung 29)
    n = max(1, int(round((zb - za) / lage))); h = (zb - za) / n
    for k in range(n):
        s = -rng.uniform(0, 2.5)
        while s < lg:
            w = rng.uniform(2.0, 5.0); s0, s1 = max(s, 0.0), min(s + w, lg); s += w
            if s1 - s0 > 0.05: quad(s0 + f, s1 - f, za + k * h + f, za + (k + 1) * h - f, vor + 0.012, t * (1 + rng.normal(0, 0.012)) * (1.0 + 0.008 * (-1) ** k))
    g.quads(np.array(Q), np.array(C))


def _lbox(g, x0, x1, y0, y1, z0, z1, col, emi=0.0):
    if col is FENSTER: return                                                                # keine Fensteroeffnungen an Bezirk und Haus: kein Quellengrund (Rueckmeldung 19)
    g.box((min(x0, x1), min(y0, y1), z0), (max(x0, x1), max(y0, y1), z1), col, emi)


def _wand(g, x0, y0, x1, y1, z0, z1, luecken=(), d=1.3, col=MARMOR):
    """Mauer von (x0,y0) nach (x1,y1) (achsparallel), mit Luecken [(mitte, breite)] entlang der Laufachse."""
    lang_x = abs(x1 - x0) > abs(y1 - y0); a0, a1 = (x0, x1) if lang_x else (y0, y1); teile = []; pos = min(a0, a1)
    for m, w in sorted(luecken): teile.append((pos, m - w / 2)); pos = m + w / 2
    teile.append((pos, max(a0, a1)))
    for p, q in teile:
        if q - p < 0.05: continue
        if lang_x: _lbox(g, p, q, y0 - d, y0 + d, z0, z1, col)
        else: _lbox(g, x0 - d, x0 + d, p, q, z0, z1, col)


def _torhaus(g, mitte, f, s, achse, z0, z1=None, breit=15 * E, hoch=30 * E, haus=30 * E, tiefe=30 * E, turm=45 * E, fluegel=GOLD_M, saeulen=True, stufen=5):
    """Torhaus nach Bell. 5,201-203: Fluegel 30 x 15 Ellen, mit Gold und Silber beschlagen, offen; Torraum 30 Ellen, turmartig ueber 40 Ellen,
    innen zwei Saeulen von 12 Ellen Umfang. Form (Quaderbau, Gesims, zurueckgesetztes Obergeschoss, kleine Fenster) nach Ritmeyers Modell.
    mitte = Lage entlang der Mauer, f = Aussenflucht, s = Richtung nach innen (+1/-1), achse 'y' = Mauer laeuft in x. z0 Schwelle, z1 Boden innen."""
    z1 = z0 if z1 is None else z1; hw, hb, T = haus / 2, breit / 2, tiefe
    def P(a, d, z): return (mitte + a, f + s * d, z) if achse == "y" else (f + s * d, mitte + a, z)
    def bx(a0, a1, d0, d1, za, zb, col, emi=0.0): p, q = P(a0, d0, za), P(a1, d1, zb); _lbox(g, p[0], q[0], p[1], q[1], za, zb, col, emi)
    zc = z0 + hoch + 3 * E; zt = z0 + turm
    bx(-hw, -hb, 0, T, z0 - 3.0, zc, MARMOR); bx(hb, hw, 0, T, z0 - 3.0, zc, MARMOR); bx(-hb, hb, 0, T, z0 + hoch, zc, MARMOR)          # Pfeiler, Sturz
    bx(-hw - 0.45, hw + 0.45, -0.45, T + 0.45, zc, zc + 0.7, WEISS)                                                                    # Gesims
    bx(-hw + 1.0, hw - 1.0, 1.0, T - 1.0, zc + 0.7, zt, MARMOR); bx(-hw + 0.6, hw - 0.6, 0.6, T - 0.6, zt, zt + 0.6, WEISS)             # Obergeschoss, Kranz
    def Q(a0, d0, a1, d1, za, zb, od, oa=0.0):                                                                                          # Quaderhaut; od/oa = Aussenrichtung in (d, a)
        o = P(oa, od, 0); m = P(0, 0, 0); _quader(g, P(a0, d0, 0)[:2], P(a1, d1, 0)[:2], (o[0] - m[0], o[1] - m[1]), za, zb, int(abs(mitte) * 7 + abs(f) * 3 + a0 * 5 + d0 + za))
    for sa in (-1, 1):
        Q(sa * (hb + 1.4), 0, sa * hw, 0, z0, z0 + hoch + 1.5, -1); Q(sa * hw, 0, sa * hw, min(T, 4.0), z0, zc, 0, sa)
        bx(sa * hb, sa * (hb - 0.04), 0.3, T, z0, z0 + hoch, SCHATTEN)                                                                  # Laibung im Schatten
    Q(-hw, 0, hw, 0, z0 + hoch + 1.5, zc, -1); Q(-hw + 1.0, 1.0, hw - 1.0, 1.0, zc + 0.7, zt, -1); bx(-hb, hb, 0.3, T, z0 + hoch - 0.06, z0 + hoch, SCHATTEN)
    bx(-hw + 0.6, hw - 0.6, 0.6, 0.95, zt + 0.6, zt + 1.5, WEISS); bx(-hw + 0.6, -hw + 0.95, 0.6, T - 0.6, zt + 0.6, zt + 1.5, WEISS); bx(hw - 0.95, hw - 0.6, 0.6, T - 0.6, zt + 0.6, zt + 1.5, WEISS)   # Brustwehr
    for sa in (-1, 1): bx(sa * hb, sa * (hb + 1.0), -0.28, 0.0, z0, z0 + hoch + 1.0, WEISS)                                             # Gewaende
    bx(-hb - 1.0, hb + 1.0, -0.28, 0.0, z0 + hoch, z0 + hoch + 1.0, WEISS); bx(-hb - 1.4, hb + 1.4, -0.45, 0.0, z0 + hoch + 1.0, z0 + hoch + 1.5, WEISS)
    for d, e in ((-0.11, 0.0), (T, T + 0.04)):                                                                                          # kleine Fenster aussen und innen
        for sa in (-1, 1):
            for zf in (z0 + 0.42 * hoch, z0 + 0.80 * hoch): bx(sa * (hb + hw) / 2 - 0.35, sa * (hb + hw) / 2 + 0.35, d, e, zf, zf + 0.8, FENSTER)
    for d, e in ((0.89, 1.0), (T - 1.0, T - 0.96)):
        for a in np.linspace(-hw + 3.0, hw - 3.0, 4): bx(a - 0.35, a + 0.35, d, e, (zc + zt) / 2 - 0.1, (zc + zt) / 2 + 0.8, FENSTER)
    for k in range(stufen): bx(-hb - 1.2, hb + 1.2, -(stufen - k) * 0.34, 0.0, z0 - 1.0 - 2.0, z0 - 1.0 + (k + 1) * 0.2, STEIN_D, STUFE)       # Stufen vom Hel zur Schwelle
    if z1 > z0 + 0.05:                                                                                                                  # Treppe im Torraum hinauf zum inneren Hof
        n = int(math.ceil((z1 - z0) / 0.19)); d0, d1 = 2.2, T - 2.0
        for k in range(n): bx(-hb, hb, d0 + (d1 - d0) * k / n, T + 0.02, z0 - 0.5, z0 + (z1 - z0) * (k + 1) / n, STEIN_D if k % 2 else STEIN)
    bx(-hb, hb, 0, 2.2 if z1 > z0 + 0.05 else T, z0 - 3.0, z0, PFLASTER)
    L_ = hb - 0.15; ca, sn = math.cos(math.radians(62)), math.sin(math.radians(62))                                                    # Fluegel: 62 Grad nach innen geoeffnet
    for sa in (-1, 1):
        a0, dd0 = sa * hb, 0.5; a1, dd1 = a0 - sa * L_ * ca, dd0 + L_ * sn; zb = max(z0, z1 if dd0 > 2.2 else z0)
        g.quads([[P(a0, dd0, z0), P(a1, dd1, z0), P(a1, dd1, z0 + hoch), P(a0, dd0, z0 + hoch)]], fluegel, METALL)
        na, nd = sa * sn * 0.04, ca * 0.04                                                                                              # Baender (Silber) beidseitig
        for off in (1, -1):
            for u in (0.10, 0.36, 0.62, 0.88):
                zq = z0 + u * hoch; g.quads([[P(a0 + off * na, dd0 + off * nd, zq - 0.28), P(a1 + off * na, dd1 + off * nd, zq - 0.28), P(a1 + off * na, dd1 + off * nd, zq + 0.28), P(a0 + off * na, dd0 + off * nd, zq + 0.28)]], SILBER, METALL)
    if saeulen:                                                                                                                         # zwei Saeulen (12 Ellen Umfang = 2 m dick) vor der Innenseite
        h = min(z0 + hoch - z1, 11.0)
        for sa in (-1, 1):
            p = P(sa * (hb + 1.5), T + 1.6, 0); g.revolve([(1.15, z1), (1.15, z1 + 0.5), (1.0, z1 + 0.8), (0.9, z1 + h - 0.9), (1.2, z1 + h - 0.3), (1.25, z1 + h)], 16, WEISS, 0.0, (p[0], p[1], 0))
        bx(-hb - 3.0, hb + 3.0, T, T + 3.0, z1 + h, z1 + h + 1.1, WEISS)


def _kammern(g, x0, x1, s, top, tore):
    """Kammerring an der Nord- oder Suedseite (s = +1 Nord): Quaderbau mit Gesims, zurueckgesetztem Obergeschoss und kleinen Fenstern (nach Ritmeyers Modell)."""
    zc = Z_HEL + (top - Z_HEL) * 0.60; teile = []; pos = x0
    for m in sorted(tore): teile.append((pos, m - 15 * E + 0.2)); pos = m + 15 * E - 0.2
    teile.append((pos, x1))
    for p, q in teile:
        if q - p < 0.5: continue
        _lbox(g, p, q, s * BR, s * BRA, 0.0, zc, MARMOR); _lbox(g, p - 0.2, q + 0.2, s * (BR - 0.3), s * (BRA + 0.35), zc, zc + 0.6, WEISS)
        _lbox(g, p, q, s * BR, s * (BRA - 0.9), zc + 0.6, top, MARMOR); _lbox(g, p - 0.2, q + 0.2, s * (BR - 0.3), s * (BRA - 0.6), top, top + 0.5, WEISS)
        _quader(g, (p, s * BRA), (q, s * BRA), (0, s), 0.0, zc, int(p * 3 + s)); _quader(g, (p, s * (BRA - 0.9)), (q, s * (BRA - 0.9)), (0, s), zc + 0.6, top, int(p * 5 + s))
        _lbox(g, p, q, s * (BRA - 1.3), s * (BRA - 0.95), top + 0.5, top + 1.5, WEISS)                                                    # Brustwehr
        n = max(1, int((q - p) / 5.2))
        for i in range(n):
            x = p + (q - p) * (i + 0.5) / n
            for zf in (Z_HEL + 2.2, Z_HEL + (zc - Z_HEL) * 0.62): _lbox(g, x - 0.33, x + 0.33, s * BRA, s * (BRA + 0.11), zf, zf + 0.75, FENSTER)
            _lbox(g, x - 0.33, x + 0.33, s * (BRA - 0.9), s * (BRA - 0.79), (zc + top) / 2, (zc + top) / 2 + 0.75, FENSTER)
        if i % 3 == 1: pass


def bezirk():
    """Innerer Bezirk in eigenen Koordinaten (wird mit H_M aufgestellt)."""
    g = Geo(); W, O, F = AZ_W, AZ_O, FR_O; hel = 10 * E; top = Z_MAUER
    # zwoelf Stufen ringsum (je 1/2 Elle hoch und tief), darauf der Chel, 10 Ellen breit (Middot 2,3); die Tore liegen auf der Hoehe des Chel
    for k in range(12): e = hel + STUFEN_B - k * 0.5 * E; _lbox(g, W - e, F + e, -BRA - e, BRA + e, -0.5, Z_HEL * (k + 1) / 12, _mitt(STEIN, STEIN_D), STUFE)      # eine Farbe: abwechselnd helle und dunkle Stufen flimmern in der Ferne als Streifen
    _lbox(g, W - hel, F + hel, -BRA - hel, BRA + hel, 0.0, Z_HEL, PFLASTER)
    # Fussboeden
    _lbox(g, O, F, -BR, BR, 0, Z_FRAU, PFLASTER); _lbox(g, O - 11 * E, O, -BR, BR, 0, Z_ISR, PFLASTER); _lbox(g, W, O - 11 * E, -BR, BR, 0, Z_PRI, PFLASTER)
    # Kammerring Nord und Sued mit Torhaeusern; Mauern West und Ost
    xf_ = (O + F) / 2; saeul = saeule(10)
    for sy in (-1, 1):
        _kammern(g, W - 1.3, F + 1.3, sy, top, TORE_X + (xf_,))
        for x in TORE_X: _torhaus(g, x, sy * (BRA + 3 * E), -sy, "y", Z_HEL, Z_PRI if x < O - 11 * E - 8 else Z_ISR, stufen=0)
        _torhaus(g, xf_, sy * (BRA + 3 * E), -sy, "y", Z_HEL, Z_FRAU, saeulen=False, stufen=0)
        # innen: einfache Halle zwischen den Toren, vor den Kammern (Bell. 5,200)
        for x in np.arange(W + 3.0, O - 11 * E - 1.0, 4.4):
            if min(abs(x - t) for t in TORE_X) < 15 * E + 2.6: continue
            I.add(g, saeul, I.tr(x, sy * (BR - 3.6), Z_PRI) @ I.sc(7.6, 7.6, 7.6))
        pos = W
        for m in sorted(TORE_X) + [O - 11 * E + 15 * E]:
            a, b = pos, min(m - 15 * E - 0.2, O - 11 * E)
            if b - a > 1.0: _lbox(g, a, b, sy * (BR - 4.3), sy * BR, Z_PRI + 7.6, Z_PRI + 8.3, WEISS); _lbox(g, a, b, sy * (BR - 4.5), sy * (BR - 4.1), Z_PRI + 8.3, Z_PRI + 8.9, WEISS)
            pos = m + 15 * E + 0.2
    _wand(g, W, -BRA, W, BRA, 0.0, top); _lbox(g, W - 1.6, W + 1.6, -BRA - 0.3, BRA + 0.3, top, top + 0.5, WEISS)
    _quader(g, (W - 1.3, -BRA), (W - 1.3, BRA), (-1, 0), 0.0, top, 11); _lbox(g, W - 1.3, W - 0.95, -BRA, BRA, top + 0.5, top + 1.5, WEISS)
    for sy in (-1, 1): _quader(g, (F + 1.3, sy * 15 * E), (F + 1.3, sy * BRA), (1, 0), 0.0, top - 2.0, 13 + sy)
    _wand(g, F, -BRA, F, BRA, 0.0, top - 2.0, [(0.0, 30 * E - 0.4)]); _torhaus(g, 0.0, F + 3 * E, -1, "x", Z_HEL, Z_FRAU, tiefe=20 * E, saeulen=False, stufen=0)      # Osttor des Frauenhofs
    for sy in (-1, 1): _lbox(g, F - 1.6, F + 1.6, sy * 15 * E, sy * (BRA + 0.3), top - 2.0, top - 1.5, WEISS)
    # Nikanortor (korinthische Bronze, 50 Ellen hoch, Tueren 40; Bell. 5,201.204), 15 halbrunde Stufen (Middot 2,5)
    _wand(g, O, -BR, O, BR, Z_FRAU, top + 1.0, [(0.0, 34 * E - 0.4)]); _torhaus(g, 0.0, O + 2.2, -1, "x", Z_ISR, Z_ISR, breit=20 * E, hoch=40 * E, haus=34 * E, tiefe=4.4, turm=50 * E, fluegel=BRONZE, saeulen=False, stufen=0)
    g.revolve(sum([[(4.6 + (15 - k) * 0.62, Z_FRAU + (Z_ISR - Z_FRAU) * k / 15), (4.6 + (15 - k) * 0.62, Z_FRAU + (Z_ISR - Z_FRAU) * (k + 1) / 15)] for k in range(15)], []) + [(0.01, Z_ISR)],
              40, STEIN, STUFE, (O + 2.2, 0, 0), smooth=False)
    # Frauenhof: vier Eckkammern (40 Ellen, ohne Dach), Saeulengang mit Empore an drei Seiten
    k40 = 40 * E
    for cx, cy in ((O, -BR), (O, BR - k40), (F - k40, -BR), (F - k40, BR - k40)):
        for (a, b, c, d) in ((cx, cx + k40, cy, cy + 0.6), (cx, cx + k40, cy + k40 - 0.6, cy + k40), (cx, cx + 0.6, cy, cy + k40), (cx + k40 - 0.6, cx + k40, cy, cy + k40)):
            _lbox(g, a, b, c, d, Z_FRAU, Z_FRAU + 7.0, MARMOR)
    def stuetze(x, y, h=6.2): I.add(g, saeul, I.tr(x, y, Z_FRAU) @ I.sc(h, h, h))
    for y in (-BR + 6.0, BR - 6.0):
        for x in np.arange(O + k40 + 2.0, F - k40 - 1.0, 4.2):
            if abs(x - xf_) > 5.0: stuetze(x, y)
        _lbox(g, O + k40, F - k40, min(y, np.sign(y) * BR), max(y, np.sign(y) * BR), Z_FRAU + 6.2, Z_FRAU + 6.7, MARMOR)                     # Empore (m. Middot 2,5)
    for y in np.arange(-BR + k40 + 2.0, BR - k40 - 1.0, 4.2):
        if abs(y) > 5.5: stuetze(F - 6.0, y)
    _lbox(g, F - 6.0, F, -BR + k40, -5.5, Z_FRAU + 6.2, Z_FRAU + 6.7, MARMOR); _lbox(g, F - 6.0, F, 5.5, BR - k40, Z_FRAU + 6.2, Z_FRAU + 6.7, MARMOR)
    # Trennung Israel/Priester: Stufen mit dem Podium der Leviten (Duchan; Middot 2,6)
    for k in range(3): _lbox(g, O - 11 * E - 1.0 + k * 0.33, O - 11 * E, -BR + 2, BR - 2, Z_ISR, Z_ISR + (3 - k) * (Z_PRI - Z_ISR) / 3, STEIN_D, STUFE)
    # Altar (m. Middot 3,1: 32 Ellen, gestuft, 10 hoch; unbehauene Steine, geweisst), Rampe von Sueden 32 x 16 Ellen
    ax = ALTAR_X; z = Z_PRI; weiss = (0.84, 0.83, 0.80)
    for (h0, h1, s) in ((0, 1 * E, 16 * E), (1 * E, 6 * E, 15 * E), (6 * E, 9 * E, 14 * E)): _lbox(g, ax - s, ax + s, -s, s, z + h0, z + h1, weiss)
    for sx in (-1, 1):
        for sy in (-1, 1): _lbox(g, ax + sx * 14 * E - 0.26, ax + sx * 14 * E + 0.26, sy * 14 * E - 0.26, sy * 14 * E + 0.26, z + 9 * E, z + 10 * E, weiss)     # Hoerner
    _lbox(g, ax - 12 * E, ax + 12 * E, -12 * E, 12 * E, z + 9 * E, z + 9 * E + 0.12, (0.20, 0.17, 0.15))                                                   # Feuerstelle
    g.quads([[(ax - 8 * E, -16 * E - 32 * E, z), (ax + 8 * E, -16 * E - 32 * E, z), (ax + 8 * E, -15 * E, z + 9 * E), (ax - 8 * E, -15 * E, z + 9 * E)],
             [(ax + 8 * E, -16 * E - 32 * E, z), (ax + 8 * E, -15 * E, z), (ax + 8 * E, -15 * E, z + 9 * E), (ax + 8 * E, -16 * E - 32 * E, z)],
             [(ax - 8 * E, -15 * E, z), (ax - 8 * E, -16 * E - 32 * E, z), (ax - 8 * E, -16 * E - 32 * E, z), (ax - 8 * E, -15 * E, z + 9 * E)]], weiss)
    g.revolve([(1.3, z), (1.5, z + 0.5), (0.5, z + 0.8), (0.5, z + 1.4), (1.6, z + 1.9), (1.6, z + 2.2)], 16, BRONZE, METALL * 0.6, (HAUS_O + 11 * E, -9.0, 0))   # Becken (Middot 3,6: zwischen Vorhalle und Altar, nach Sueden)
    # Schlachtplatz noerdlich des Altars (Middot 3,5; 5,2): 8 Ellen frei, 24 Ringe in sechs Reihen, Tische, acht Zwergsaeulen mit Balken
    y0 = 16 * E + 8 * E
    for i in range(6):
        for j in range(4): g.revolve([(0.22, z), (0.22, z + 0.06)], 8, (0.30, 0.28, 0.26), 0.0, (ax - 6.5 + i * 2.6, y0 + 1.0 + j * 3.6, 0))
    for i in range(4): _lbox(g, ax - 6 + i * 3.4, ax - 6 + i * 3.4 + 2.0, y0 + 16.5, y0 + 17.5, z, z + 0.85, MARMOR)
    for i in range(8): _lbox(g, ax - 6.5 + i * 1.9, ax - 6.5 + i * 1.9 + 0.4, y0 + 20.0, y0 + 20.4, z, z + 1.7, STEIN_D)
    _lbox(g, ax - 6.7, ax + 7.4, y0 + 20.05, y0 + 20.35, z + 1.7, z + 1.95, ZEDER)
    # niedrige Schranke um Haus und Altar (eine Elle; Bell. 5,226)
    for (a, b, c, d) in ((HAUS_W - 3, ax + 22 * E, -BR + 6.2, -BR + 6.5), (HAUS_W - 3, ax + 22 * E, BR - 6.5, BR - 6.2)): _lbox(g, a, b, c, d, z, z + E, WEISS)
    tempelhaus(g)
    return g


def _goldplatten(g, x, y0, y1, z0, z1, feld=5 * E, seed=0, col=GOLD_M):
    """Goldplatten auf einer Ostwand: jede Platte um wenige Grad anders geneigt, damit das Glanzlicht ueber die Flaeche wandert."""
    rng = np.random.default_rng(seed); ny = max(1, int(round((y1 - y0) / feld))); nz = max(1, int(round((z1 - z0) / feld))); Q = []; C = []
    for i in range(ny):
        for j in range(nz):
            a, b = y0 + (y1 - y0) * i / ny + 0.03, y0 + (y1 - y0) * (i + 1) / ny - 0.03; c, d = z0 + (z1 - z0) * j / nz + 0.03, z0 + (z1 - z0) * (j + 1) / nz - 0.03
            ty, tz = rng.normal(0, 0.05, 2); hy, hz = (b - a) / 2, (d - c) / 2
            Q.append([(x + 0.06 - ty * hy - tz * hz, a, c), (x + 0.06 + ty * hy - tz * hz, b, c), (x + 0.06 + ty * hy + tz * hz, b, d), (x + 0.06 - ty * hy + tz * hz, a, d)])
            C.append(np.array(col) * rng.uniform(0.93, 1.05))
    g.quads([[(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)]], tuple(np.array(col) * 0.7), METALL * 0.5); g.quads(Q, np.array(C), METALL)


def tempelhaus(g):
    """Das Heiligtum (eigene Koordinaten des Bezirks, Front nach Osten bei HAUS_O). Quellen im Wortlaut: quellen/faktencheck.md, Abschnitt D.
    100 Ellen lang, Oberkante 100 Ellen ueber dem Priesterhof, das Fundament von 6 Ellen eingeschlossen (Middot 4,6). Front 100 x 100 Ellen,
    dahinter 70 breit ("wie ein Loewe", Middot 4,7; Bell. 5,207). Rueckteil: unten die Seitenkammern in drei Geschossen bis 60 Ellen, darueber der
    schmalere Oberbau, 40 Ellen hoeher (Bell. 5,220-221). Oeffnung der Vorhalle 70 x 25 Ellen ohne Tueren (Bell. 5,208), inneres Tor 55 x 16 mit
    Vorhang (5,211-212), Weinstock (5,210; Middot 3,8). Front mit Goldplatten, sonst weisser Stein, goldene Spiesse auf dem Dach (5,222-224).
    ANNAHME: Gesimse zwischen den Geschossen, Fensterschlitze der Zellen, Ecklisenen, vier Halbsaeulen der Front (Bar-Kochba-Muenzen, Ritmeyer),
    Breite des Oberbaus = Schiff 20 + zwei Mauern zu 6 Ellen."""
    zh = Z_HAUS; top = Z_PRI + HAUS_H; vt = 22 * E; xf = HAUS_O; xr = HAUS_O - vt; hb = 50 * E; rb = 35 * E; ob = 16 * E; W = WEISS; schatten = (0.80, 0.78, 0.74)
    dach = top - 4 * E; zl = Z_PRI + 51 * E; xo = HAUS_W + 11 * E        # Middot 4,6: 6 + 40 + 5 = 51 Ellen bis ueber die Zellen, darueber das Obergemach
    # zwoelf Stufen ueber die ganze Front: je eine halbe Elle hoch, Tritt eine Elle, Absaetze von drei Ellen (Middot 3,6)
    lauf = [0.0]
    for k in range(12): lauf.append(lauf[-1] + E + (2 * E if k % 3 == 2 and k < 11 else 0.0))
    for k in range(12): _lbox(g, xf, xf + lauf[-1] - lauf[k], -hb, hb, Z_PRI, Z_PRI + (k + 1) * (zh - Z_PRI) / 12, _mitt(W, schatten), STUFE)
    # Fundament (6 Ellen massiv)
    _lbox(g, HAUS_W - 0.4, xr, -rb - 0.4, rb + 0.4, Z_PRI, zh, schatten); _lbox(g, xr - 0.4, xf, -hb - 0.4, hb + 0.4, Z_PRI, zh, schatten)
    # Rueckteil unten: drei Kammergeschosse, jedes leicht zurueckgesetzt, Gesims ueber jedem, Fensterschlitze je Zelle (Middot 4,3: 15 + 15 + 8)
    hg = (zl - zh - 1.2) / 3
    for k in range(3):
        r = k * 0.45; za, zb = zh + k * hg, zh + (k + 1) * hg
        _lbox(g, HAUS_W + r, xr, -rb + r, rb - r, za, zb, W)
        for sy in (-1, 1): _quader(g, (HAUS_W + r + 1.3, sy * (rb - r)), (xr, sy * (rb - r)), (0, sy), za, zb - 1.25, 20 + k * 2 + sy, HAUS_T)
        _quader(g, (HAUS_W + r, -rb + r + 1.3), (HAUS_W + r, rb - r - 1.3), (-1, 0), za, zb - 1.25, 29 + k, HAUS_T)
        _lbox(g, HAUS_W + r - 0.55, xr, -rb + r - 0.55, rb - r + 0.55, zb - 0.75, zb, W); _lbox(g, HAUS_W + r - 0.3, xr, -rb + r - 0.3, rb - r + 0.3, zb - 1.25, zb - 0.75, schatten)   # Gesims mit Schattenfuge
        for i in range(15):
            x = HAUS_W + r + 2.0 + (xr - HAUS_W - r - 3.0) * (i + 0.5) / 15
            for sy in (-1, 1): _lbox(g, x - 0.22, x + 0.22, sy * (rb - r), sy * (rb - r + 0.11), za + hg * 0.38, za + hg * 0.38 + 1.5, FENSTER)
        for i in range(8):
            y = (-rb + r + 2.0) + (2 * rb - 2 * r - 4.0) * (i + 0.5) / 8; _lbox(g, HAUS_W + r - 0.11, HAUS_W + r, y - 0.22, y + 0.22, za + hg * 0.38, za + hg * 0.38 + 1.5, FENSTER)
        for (x, y) in ((HAUS_W + r, -rb + r), (HAUS_W + r, rb - r)): _lbox(g, x - 0.25, x + 1.3, y - 0.25 if y < 0 else y - 1.3, y + 1.3 if y < 0 else y + 0.25, za, zb - 1.25, W)   # Ecklisenen
    r = 0.9; _lbox(g, HAUS_W + r, xr, -rb + r, rb - r, zl - 1.2, zl, W)
    for (a, b, c, d) in ((HAUS_W + r, xr, -rb + r, -rb + r + 0.5), (HAUS_W + r, xr, rb - r - 0.5, rb - r), (HAUS_W + r, HAUS_W + r + 0.5, -rb + r, rb - r)): _lbox(g, a, b, c, d, zl, zl + 1.3, W)   # Bruestung der Kammerdaecher
    # Oberbau: schmaler, 40 Ellen hoeher; Lisenen, Gebaelk, Bruestung
    _lbox(g, xo, xr, -ob, ob, zl - 1.0, dach, W)
    for sy in (-1, 1): _quader(g, (xo, sy * ob), (xr, sy * ob), (0, sy), zl + 1.3, dach - 4.5 * E, 50 + sy, HAUS_T)
    _quader(g, (xo, -ob), (xo, ob), (-1, 0), zl + 1.3, dach - 4.5 * E, 53, HAUS_T)
    for x in np.linspace(xo, xr - 3 * E, 6):
        for sy in (-1, 1): _lbox(g, x, x + 3 * E, sy * ob, sy * (ob + 0.4), zl, dach - 4.5 * E, W)
    for y in np.linspace(-ob, ob - 3 * E, 3): _lbox(g, xo - 0.4, xo, y, y + 3 * E, zl, dach - 4.5 * E, W)
    _lbox(g, xo - 0.45, xr, -ob - 0.45, ob + 0.45, dach - 4.5 * E, dach - 4.5 * E + 0.5, schatten); _lbox(g, xo - 0.7, xr, -ob - 0.7, ob + 0.7, dach - 4.5 * E + 0.5, dach - 1.2 * E, W)
    _lbox(g, xo - 1.1, xr, -ob - 1.1, ob + 1.1, dach - 1.2 * E, dach, W)
    # Front: Baukoerper 100 x 100 Ellen mit Oeffnung
    op, oh = 10 * E, 40 * E; wd = 5 * E; iw = 20 * E                                                # Oeffnung der Vorhalle 40 x 20 Ellen (Middot 3,7)
    _lbox(g, xr, xf, -hb, -iw, zh, dach, W); _lbox(g, xr, xf, iw, hb, zh, dach, W)
    for sy in (-1, 1): _quader(g, (xr, sy * hb), (xf, sy * hb), (0, sy), zh, dach, 40 + sy, HAUS_T); _quader(g, (xr, sy * rb), (xr, sy * hb), (-1, 0), zh, dach, 43 + sy, HAUS_T)
    _lbox(g, xf - wd, xf, -iw, -op, zh, dach, W); _lbox(g, xf - wd, xf, op, iw, zh, dach, W); _lbox(g, xf - wd, xf, -op, op, zh + oh, dach, W)
    _lbox(g, xr, xf - wd, -iw, iw, zh + 80 * E, dach, W); _lbox(g, xr, xr + 6 * E, -iw, iw, zh, zh + 80 * E, W)
    # Inneres der Vorhalle: Wand um das Tor ganz vergoldet, Tor 16 x 55 Ellen, Vorhang, Weinstock
    xi = xr + 6 * E; th, tw = 20 * E, 5 * E                                                         # Tor des Heiligen 20 x 10 Ellen (Middot 4,1)
    _goldplatten(g, xi + 0.03, -iw, -tw - 1.0, zh, zh + 80 * E, seed=5); _goldplatten(g, xi + 0.03, tw + 1.0, iw, zh, zh + 80 * E, seed=6); _goldplatten(g, xi + 0.03, -tw - 1.0, tw + 1.0, zh + th + 1.0, zh + 80 * E, seed=7)
    _lbox(g, xi, xi + 0.30, -tw - 1.0, -tw, zh, zh + th + 1.0, GOLD_M, METALL); _lbox(g, xi, xi + 0.30, tw, tw + 1.0, zh, zh + th + 1.0, GOLD_M, METALL); _lbox(g, xi, xi + 0.30, -tw - 1.0, tw + 1.0, zh + th, zh + th + 1.0, GOLD_M, METALL)
    farben = ((0.17, 0.22, 0.56), (0.90, 0.87, 0.80), (0.68, 0.13, 0.12), (0.42, 0.14, 0.40))        # Blau, Leinen, Scharlach, Purpur (Bell. 5,212-213)
    zonen = ((0.00, 0.06, 2), (0.06, 0.09, 1), (0.09, 0.38, 3), (0.38, 0.41, 1), (0.41, 0.72, 0), (0.72, 0.75, 1), (0.75, 0.94, 3), (0.94, 0.97, 1), (0.97, 1.0, 2))
    for u0, u1, f in zonen: _lbox(g, xi + 0.06, xi + 0.16, -tw, tw, zh + u0 * th, zh + u1 * th, farben[f])                          # Vorhang: breite ruhige Zonen statt Muster (Kanalstil)
    for sy in (-1, 1): _lbox(g, xi + 0.30, xi + 0.50, sy * (tw + 1.6), sy * (tw + 2.0), zh, zh + th + 5.0, GOLD_M, METALL)          # Weinstock: zwei Staemme, Ranke, Trauben (mannshoch)
    _lbox(g, xi + 0.30, xi + 0.50, -tw - 2.0, tw + 2.0, zh + th + 4.6, zh + th + 5.0, GOLD_M, METALL)
    for i in range(9):
        y = -tw - 1.2 + i * (2 * tw + 2.4) / 8; zt = zh + th + 3.0 + 0.7 * math.sin(i * 2.4)
        for k, (dz, rr) in enumerate(((0.0, 0.50), (-0.62, 0.42), (-1.15, 0.30))): g.sphere((xi + 0.55, y, zt + dz), rr, GOLD_M, METALL, 8, 6)
        g.sphere((xi + 0.5, y + 0.75, zt + 1.3), 0.38, (0.86, 0.66, 0.26), METALL, 6, 4)
    # Front aussen: Goldplatten, vier Halbsaeulen, Gebaelk, fuenf Eichenbalken ueber der Oeffnung (Middot 3,7)
    gf = xf + 0.02; ze = zh + 82 * E
    _goldplatten(g, gf, -hb, -op - 1.2, zh, ze, seed=1); _goldplatten(g, gf, op + 1.2, hb, zh, ze, seed=2); _goldplatten(g, gf, -op - 1.2, op + 1.2, zh + oh + 10.5 * E, ze, seed=3)
    g.quads([[(gf, -op - 1.2, zh + oh), (gf, op + 1.2, zh + oh), (gf, op + 1.2, zh + oh + 10.5 * E), (gf, -op - 1.2, zh + oh + 10.5 * E)]], tuple(np.array(GOLD_M) * 0.8), METALL * 0.6)
    for y in (-44 * E, -22 * E, 22 * E, 44 * E):
        g.revolve([(2.4 * E, zh), (2.4 * E, zh + 1.0), (2.0 * E, zh + 1.4), (2.0 * E, zh + 30 * E), (1.7 * E, ze - 6 * E), (2.2 * E, ze - 5 * E), (3.0 * E, ze - 1 * E), (3.1 * E, ze)], 18, (0.84, 0.60, 0.24), METALL, (gf, y, 0), smooth=True)
    _lbox(g, gf - 0.2, gf + 1.6, -hb - 0.4, hb + 0.4, ze, ze + 3.5 * E, W); _lbox(g, gf - 0.2, gf + 2.1, -hb - 0.7, hb + 0.7, ze + 3.5 * E, ze + 5 * E, W)
    _goldplatten(g, gf, -hb, hb, ze + 5 * E, dach, seed=4)
    for k in range(5): _lbox(g, gf, gf + 0.45, -op - (k + 1) * E, op + (k + 1) * E, zh + oh + k * 2 * E + 0.3, zh + oh + k * 2 * E + 0.3 + E, ZEDER)      # fuenf Eichenbalken, 22 bis 30 Ellen lang, dazwischen je eine Steinlage (Middot 3,7)
    _lbox(g, gf, gf + 0.35, -op - 1.2, -op, zh, zh + oh, GOLD_M, METALL); _lbox(g, gf, gf + 0.35, op, op + 1.2, zh, zh + oh, GOLD_M, METALL)
    # Flanken und Ruecken des Frontbaus: Gesimse in den Hoehen der Kammergeschosse, Kranzgesims
    for sy in (-1, 1):
        for k in range(3): zb = zh + (k + 1) * hg; _lbox(g, xr, xf, sy * hb, sy * (hb + 0.5), zb - 0.75, zb, W)
        _lbox(g, xr - 0.5, xf, sy * hb, sy * (hb + 0.8), ze, ze + 5 * E, W); _lbox(g, xr - 0.5, xr, sy * ob, sy * hb, ze, ze + 5 * E, W)
        for x in (xr, xf - 3 * E): _lbox(g, x, x + 3 * E, sy * hb, sy * (hb + 0.4), zh, ze, W)
    # Daecher: Bruestung (3 Ellen) und goldene Spiesse (Middot 4,6: Rabenwehr; Bell. 5,224)
    sp = []
    for (x0, x1, y0, y1) in ((xo, xr, -ob, ob), (xr, xf, -hb, hb)):
        for (a, b_, c, d) in ((x0, x1, y0, y0 + 0.5), (x0, x1, y1 - 0.5, y1), (x0, x0 + 0.5, y0, y1), (x1 - 0.5, x1, y0, y1)): _lbox(g, a, b_, c, d, dach, dach + 3 * E, W)
        for x in np.arange(x0 + 0.25, x1, 1.05): sp += [(x, y0 + 0.25, dach + 3 * E), (x, y1 - 0.25, dach + 3 * E)]
        for y in np.arange(y0 + 0.25, y1, 1.05): sp += [(x0 + 0.25, y, dach + 3 * E), (x1 - 0.25, y, dach + 3 * E)]
        for x in np.arange(x0 + 2.0, x1 - 1.5, 2.1):
            for y in np.arange(y0 + 2.0, y1 - 1.5, 2.1): sp.append((x, y, dach))
    for i, (x, y, z) in enumerate(sp): g.revolve([(0.11, z), (0.015, z + 1.25)], 4, GOLD_M, METALL, (x, y, 0), smooth=False)
    return g


def _soreg_rand():
    e = SOREG_D; return AZ_W - e, FR_O + e, -BRA - e, BRA + e


def schranke():
    """Soreg: huefthohe Steinschranke (3 Ellen, Bell. 5,193) mit Durchgaengen; an jedem Durchgang eine Warntafel (Instanzpunkte)."""
    g = Geo(); x0, x1, y0, y1 = _soreg_rand(); h = 0.875; tafeln = []                    # 10 Handbreit (Middot 2,3)
    def lauf(a, b, fest, achse, n):
        """n Durchlaesse, gleichmaessig verteilt (zusammen 13: Middot 2,3 nennt dreizehn Breschen); an jedem eine Warntafel."""
        st = (b - a) / n; teile = [(a, a + st / 2 - 1.6)] + [(a + st * (k + 0.5) + 1.6, a + st * (k + 1.5) - 1.6) for k in range(n - 1)] + [(b - st / 2 + 1.6, b)]
        for p, q in teile:
            if achse == "x": _lbox(g, p, q, fest - 0.16, fest + 0.16, 0, h, MARMOR); _lbox(g, p, q, fest - 0.24, fest + 0.24, h, h + 0.10, WEISS)
            else: _lbox(g, fest - 0.16, fest + 0.16, p, q, 0, h, MARMOR); _lbox(g, fest - 0.24, fest + 0.24, p, q, h, h + 0.10, WEISS)
            for u in np.arange(p, q + 0.01, 2.4):                                              # Pfosten
                if achse == "x": _lbox(g, u - 0.2, u + 0.2, fest - 0.22, fest + 0.22, 0, h + 0.22, MARMOR)
                else: _lbox(g, fest - 0.22, fest + 0.22, u - 0.2, u + 0.2, 0, h + 0.22, MARMOR)
        for k in range(n):
            m = a + st * (k + 0.5)
            for sg in (-1, 1): tafeln.append((m + sg * 2.0, fest) if achse == "x" else (fest, m + sg * 2.0))
    lauf(x0, x1, y0, "x", 4); lauf(x0, x1, y1, "x", 4); lauf(y0, y1, x0, "y", 2); lauf(y0, y1, x1, "y", 3)
    for (x, y) in tafeln: _lbox(g, x - 0.35, x + 0.35, y - 0.35, y + 0.35, 0, 1.25, MARMOR); _lbox(g, x - 0.37, x + 0.37, y - 0.37, y + 0.37, 1.25, 1.85, (0.90, 0.86, 0.78))
    return g, [rahmen(x, y, 1.55) for x, y in tafeln]


def suedtreppe():
    """Stufen vor dem Doppeltor (64 m breit, 30 Stufen) und dem Dreifachtor (15 m), Vorplatz, Tore in der Suedmauer.
    Schwelle des Doppeltors ~ 12 m unter dem Hof (heute 725,6 m)."""
    g = Geo(); a, b, u, n, lg = _kante("S"); zs = -12.4
    for s0, w, tb, tn in ((TUNNEL[0][0], 64.0, 12.8, 2), (TUNNEL[1][0], 15.0, 15.0, 3)):
        for i in range(30):
            band(g, "S", -(i + 1) * 0.62, 0.0, -40.0, zs - i * 0.21, _mitt(STEIN, STEIN_D), s0 - w / 2, s0 + w / 2, STUFE)
        vor = (B.HALLE_Z - zs) * 0.04 + 0.12                                                   # so weit steht die geboeschte Mauer an der Schwelle vor der Flucht
        for j in range(tn):                                                                   # Toroeffnungen: die Mauer ist dort offen (berg.umfassung), dahinter der dunkle Gang
            c = s0 + (j - (tn - 1) / 2) * (tb / tn + 0.6); hb = tb / tn / 2
            band(g, "S", 4.0, 4.3, zs - 1.0, zs + 8.0, DUNKEL, c - hb - 3.0, c + hb + 3.0)       # Dunkel im Gang
            band(g, "S", -vor - 0.3, 4.0, zs - 0.6, zs, STEIN_D, c - hb - 0.3, c + hb + 0.3)     # Schwelle und Boden
            band(g, "S", -vor + 0.15, 4.0, zs + 6.0, zs + 6.4, DUNKEL, c - hb - 0.3, c + hb + 0.3)   # Decke
            for sx in (-1, 1): band(g, "S", -vor - 0.12, 4.0, zs, zs + 6.0, SCHATTEN, c + sx * hb - (0.3 if sx > 0 else 0.0), c + sx * hb + (0.0 if sx > 0 else 0.3))   # Laibung
            for sx in (-1, 1): band(g, "S", -vor - 0.22, -vor + 0.3, zs, zs + 6.0, MARMOR, c + sx * (hb + 0.35) - 0.35, c + sx * (hb + 0.35) + 0.35)                    # Gewaende
            band(g, "S", -vor - 0.30, -vor + 0.3, zs + 6.0, zs + 7.3, MARMOR, c - hb - 0.9, c + hb + 0.9)                                                                  # Sturz
    # Vorplatz vor den Treppen (Ophel): gepflasterte Terrasse von 30 m Tiefe auf einer Stuetzmauer aus Quadern, Bruestung; darauf zwischen den
    # Treppen zwei niedrige Bauten (Tauchbaeder; Lage nach den Grabungen Mazar, Gestalt ANNAHME). Davor faellt der Hang frei zur Unterstadt ab.
    zp = zs - 30 * 0.21 + 0.02; d0, d1 = -30 * 0.62 - 30.0, -30 * 0.62; s0, s1 = 24.0, lg - 14.0; rng = np.random.default_rng(31)
    band(g, "S", d0, d1, -34.0, zp, PFLASTER, s0, s1)
    def pt(s_, d_): q = a + u * s_ + n * d_; return (float(q[0]), float(q[1]))
    zu = lambda x, y: float(B.hoehe(np.array([x]), np.array([y]))[0])
    B.quadermauer(g, pt(s0, d0), pt(s1, d0), zu, zp + 1.0, rng, aussen=-1.0); B.quadermauer(g, pt(s1, d0), pt(s1, d1), zu, zp + 1.0, rng, aussen=-1.0); B.quadermauer(g, pt(s0, d1), pt(s0, d0), zu, zp + 1.0, rng, aussen=-1.0)
    band(g, "S", d0, d0 + 0.6, zp, zp + 1.0, STEIN, s0, s1)
    for sa, sb in ((TUNNEL[0][0] + 40.0, TUNNEL[0][0] + 62.0), (TUNNEL[0][0] + 70.0, TUNNEL[0][0] + 88.0)):
        if sb < TUNNEL[1][0] - 12.0:
            band(g, "S", d1 - 16.0, d1 - 3.0, zp, zp + 4.2, STEIN, sa, sb); band(g, "S", d1 - 16.3, d1 - 2.7, zp + 4.2, zp + 4.6, STEIN_D, sa - 0.3, sb + 0.3)
            band(g, "S", d1 - 16.06, d1 - 16.0, zp, zp + 2.4, DUNKEL, (sa + sb) / 2 - 0.9, (sa + sb) / 2 + 0.9)
            band(g, "S", d1 - 10.4, d1 - 8.6, zp, zp + 2.4, DUNKEL, sa - 0.06, sa); band(g, "S", d1 - 10.4, d1 - 8.6, zp, zp + 2.4, DUNKEL, sb, sb + 0.06)   # Tueren an beiden Schmalseiten
    return g


def robinson():
    """Robinson-Bogen an der Suedwestecke: Treppe (keine Bruecke) von der Talstrasse hinauf in die Koenigliche Halle.
    Bogen 15,2 m breit, Pfeiler 13 m vor der Mauer; um 30 neu oder noch im Bau (Muenzen 17/18 n. Chr. unter dem Fundament).
    Gestalt nach Ritmeyer und Skizze 03_Rundgang/04: massiver Pfeiler mit Ladennischen, dicker Bogen mit Keilsteinen, die Treppe laeuft auf
    gestuften Pfeilern mit Bogennischen nach Sueden hinab, Bruestungen beidseits (Einzelformen ANNAHME)."""
    g = Geo(); a, b, u, n, lg = _kante("W"); s_m = lg - 12.0 - 7.6; zstr = float(B.hoehe(np.array([SW[0] - 8.0]), np.array([SW[1] + 20.0]))[0]); hell = (0.90, 0.85, 0.74)
    def quader(s0, s1, d0, d1, z0, z1, col=STEIN): band(g, "W", d0, d1, z0, z1, col, s0, s1)
    quader(s_m - 7.6, s_m + 7.6, -18.0, -13.0, zstr - 3, 1.1)                                    # Pfeiler, 5 m stark, bis zur Bruestung
    quader(s_m - 8.0, s_m + 8.0, -18.3, -12.7, zstr - 3, zstr + 0.6, STEIN_D); quader(s_m - 7.9, s_m + 7.9, -18.25, -12.75, -1.9, -1.4, hell)   # Sockel, Gesims
    for i in range(4): quader(s_m - 6.6 + i * 3.5, s_m - 4.2 + i * 3.5, -18.12, -17.95, zstr, zstr + 3.0, DUNKEL); quader(s_m - 6.9 + i * 3.5, s_m - 3.9 + i * 3.5, -18.2, -18.0, zstr + 3.0, zstr + 3.5, hell)
    for i in range(16):                                                                        # Bogen als Keilsteinfolge, 1,6 m stark, darueber massiv bis zur Fahrbahn
        t0, t1 = math.pi * i / 16, math.pi * (i + 1) / 16; d0, d1 = -6.5 - 6.5 * math.cos(t0), -6.5 - 6.5 * math.cos(t1); z0 = -9.6 + 6.5 * min(math.sin(t0), math.sin(t1))
        quader(s_m - 7.6, s_m + 7.6, min(d0, d1), max(d0, d1), z0, -1.2, STEIN if i % 2 else hell)
    quader(s_m - 7.6, s_m + 7.6, -18.0, 0.0, -1.4, 0.0, PFLASTER)                                # Fahrbahn auf Hofhoehe
    for s in (s_m - 7.6, s_m + 7.0): quader(s, s + 0.6, -18.0, 0.0, 0.0, 1.1); quader(s - 0.1, s + 0.7, -18.1, 0.0, 1.1, 1.3, hell)   # Bruestung mit Abdeckung
    band(g, "W", -0.3, 0.1, 0.0, 7.0, DUNKEL, s_m - 3.0, s_m + 3.0)                             # Tor in die Koenigliche Halle
    for sg in (-1, 1): band(g, "W", -0.7, 0.0, 0.0, 7.6, MARMOR, s_m + sg * 3.0 - (0.8 if sg < 0 else 0), s_m + sg * 3.0 + (0.8 if sg > 0 else 0))
    band(g, "W", -0.8, 0.0, 7.0, 8.2, MARMOR, s_m - 4.2, s_m + 4.2)
    nst = 46; h = -zstr                                                                        # Treppe: vom Pfeiler nach Sueden hinab, 7 m breit
    for i in range(nst):
        s0 = s_m + 7.6 + i * 0.62; quader(s0, s0 + 0.64, -18.0, -11.0, zstr - 3, -(i + 1) * h / nst, STEIN if i % 2 else STEIN_D)
        for d0 in (-18.0, -11.5): quader(s0, s0 + 0.64, d0, d0 + 0.5, -(i + 1) * h / nst, -(i + 1) * h / nst + 1.25, STEIN)          # Bruestung, steigt mit
    for k in range(5):                                                                         # gestufte Pfeiler mit Bogennischen an der Strassenseite
        s0 = s_m + 9.0 + k * 5.4; zt = -(k * 5.4 / 0.62 + 6) * h / nst
        if zt - zstr > 2.6:
            quader(s0, s0 + 1.3, -18.35, -18.0, zstr - 3, zt + 0.4, hell); quader(s0 + 1.9, s0 + 4.6, -18.1, -17.95, zstr, min(zstr + 3.2, zt - 1.2), DUNKEL)
    return g


def antonia():
    """Burg Antonia (Bell. 5,238-246): Fels 50 Ellen, Bau 40 Ellen, vier Ecktuerme (50 Ellen, Suedost 70), Treppen zu den Hallen.
    Grundriss umstritten (Benoit: nur das Felsplateau ~ 120 x 45 m; Ritmeyer/Netzer groesser) – hier das Felsplateau. ANNAHME."""
    g = Geo(); x0, x1, y0, y1 = NW[0], NW[0] + 118.0, NW[1] + 0.5, NW[1] + 62.0; fels = 9.0; hb = fels + 40 * E          # Tiefe 62 m: groessere Lesart (Ritmeyer/Netzer), ANNAHME
    g.box((x0 - 2, y0, -30), (x1 + 2, y1 + 2, fels), (0.66, 0.62, 0.54))                          # Felssockel, glatt verkleidet
    g.box((x0, y0, fels), (x1, y1, hb), BURG); g.box((x0 + 14, y0 + 12, hb - 0.4), (x1 - 14, y1 - 12, hb + 0.1), (0.50, 0.46, 0.40))
    for k in range(int((x1 - x0) / 2.4)):
        if k % 2 == 0:
            for y in (y0, y1 - 0.8): g.box((x0 + k * 2.4, y, hb), (x0 + k * 2.4 + 2.4, y + 0.8, hb + 1.5), BURG)
    tuerme = []
    for (cx, cy, ht) in ((x0 + 8, y0 + 8, 40 * E + 50 * E * 0.5), (x0 + 8, y1 - 8, 40 * E + 50 * E * 0.5), (x1 - 8, y1 - 8, 40 * E + 50 * E * 0.5), (x1 - 8, y0 + 8, 40 * E + 70 * E * 0.5)):   # Tuerme ueberragen den Bau deutlich; Bell. 5,242 nennt 50 und 70 Ellen, der Bezugspunkt ist offen (ANNAHME: halb ueber dem Dach)
        g.box((cx - 8, cy - 8, fels), (cx + 8, cy + 8, fels + ht), tuple(c * 0.97 for c in BURG)); tuerme.append((cx, cy, fels + ht))
        for i in range(7):
            if i % 2 == 0:
                for (p, q) in (((cx - 8 + i * 2.3, cy - 8), (cx - 8 + i * 2.3 + 2.3, cy - 7.2)), ((cx - 8 + i * 2.3, cy + 7.2), (cx - 8 + i * 2.3 + 2.3, cy + 8)), ((cx - 8, cy - 8 + i * 2.3), (cx - 7.2, cy - 8 + i * 2.3 + 2.3)), ((cx + 7.2, cy - 8 + i * 2.3), (cx + 8, cy - 8 + i * 2.3 + 2.3))):
                    g.box((p[0], p[1], fels + ht), (q[0], q[1], fels + ht + 1.5), BURG)
    # Fenster im Suedostturm, hofseitig (Rueckmeldung 31, P6: die Kamera fliegt hinein). Lage und Groesse ANNAHME.
    cx, cy, zt = tuerme[3]; zf = zt - 8.0
    g.box((cx - 1.0, cy - 8.06, zf - 1.4), (cx + 1.0, cy - 7.0, zf + 1.4), DUNKEL)
    for xa, xb, za, zb in ((cx - 1.35, cx - 1.0, zf - 1.4, zf + 1.4), (cx + 1.0, cx + 1.35, zf - 1.4, zf + 1.4), (cx - 1.5, cx + 1.5, zf + 1.4, zf + 1.85), (cx - 1.5, cx + 1.5, zf - 1.75, zf - 1.4)):
        g.box((xa, cy - 8.22, za), (xb, cy - 7.9, zb), MARMOR)
    # zwei Treppen hinab auf die Daecher der West- und Nordhalle (Bell. 5,243; Apg 21,35.40)
    for i in range(14): g.box((x0 + 6.0, y0 - (i + 1) * 0.45, DACH), (x0 + 10.0, y0 - i * 0.45, DACH + (hb - DACH) * 0 + (14 - i) * 0.30), STEIN_D, STUFE)
    for i in range(14): g.box((x1 - 10.0, y0 - (i + 1) * 0.45, DACH), (x1 - 6.0, y0 - i * 0.45, DACH + (14 - i) * 0.30), STEIN_D, STUFE)
    return g, tuerme


def hof_frei(x, y, rand=1.2):
    """True, wo im Aussenhof Menschen stehen koennen (auch unter den Hallen), ausserhalb der Schranke und der Schaechte."""
    x, y = np.asarray(x, float), np.asarray(y, float); lx, ly = lokal(x, y); e = SOREG_D + rand
    return L.in_plattform(x, y, MAUER + rand) & ~((lx > AZ_W - e) & (lx < FR_O + e) & (np.abs(ly) < BRA + e)) & ~im_schacht(x, y, rand + 0.6)


def dachposten(abstand=8.0):
    """Standplaetze der Posten auf den Hallendaechern: (x, y, z, blickwinkel zum Hof). W, N, O und Nordkante der Koeniglichen Halle."""
    out = []
    for k, d, z in (("W", HT - 0.6, DACH), ("N", HT - 0.6, DACH), ("O", HT - 0.6, dach("O")), ("S", KS[3] - 0.2, KH_S)):
        a, b, u, n, lg = _kante(k); m = int((lg - 50) / abstand)
        for i in range(m + 1):
            p = a + u * (25 + (lg - 50) * i / m) + n * d; out.append((p[0], p[1], z, math.atan2(n[1], n[0])))
    return out


if __name__ == "__main__":
    from drei import *
    def von(e, z, fov=40):
        e, z = np.array(e, float), np.array(z, float); d = z - e; l = float(np.linalg.norm(d)); return Cam(z, l, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / l)), fov)
    class S:
        name, out, DUR = "t-tempel2", "t-tempel2.mp4", 10.0
        def __init__(self):
            self.R = R = Renderer(); self.M = []; import stadt2; self.st = stadt2.Stadt(R)
            self.M.append(R.mesh(B.gelaende(-900, 1100, -1100, 900, 10.0))); self.M.append(R.mesh(B.gelaende(-3200, 3400, -3200, 3000, 50.0, loch=(-900, 1100, -1100, 900), glatt=2)))
            g = B.umfassung(); I.add(g, pflaster()); I.add(g, hallen()); I.add(g, schaechte()); I.add(g, suedtreppe()); I.add(g, robinson()); I.add(g, antonia()[0])
            I.add(g, bezirk(), H_M); I.add(g, schranke()[0], H_M); self.M.append(R.mesh(g)); self.saeulen = R.mesh(saeule(), saeulen())
            print("Dreiecke Tempelberg:", len(g.data()) // 3, "Saeulen:", len(saeulen()))
            ox, oy = L.OST; nx, ny = L.NORD; s = np.array([ox * 0.92 + nx * 0.08, oy * 0.92 + ny * 0.08, 0.38]); s /= np.linalg.norm(s)
            self.sd = s
            R.env.update(dict(sunDir=tuple(s), sunCol=(1.02, 0.88, 0.70), skyCol=(0.44, 0.52, 0.64), gndCol=(0.46, 0.41, 0.33), fogCol=(0.64, 0.70, 0.78), zenith=(0.22, 0.36, 0.60), stars=0.0))
        def frame(self, t):
            R = self.R; hx, hy, _ = rahmen(ALTAR_X, 0)
            if not hasattr(self, "_s"): R.sonne([self.M[2], self.saeulen] + self.st.schatten, (-250, -150, 0), 900.0); self._s = 1
            cams = [von((700, -1500, 800), (-250, -200, 0)), von((-1500, -700, 520), (-200, -100, 0)), von((900, 150, 110), (0, 0, 20), 36), von((-640, -230, 60), (hx - 60, hy, 20), 40),
                    von((-95, -150, 1.7), (hx - 45, hy, 30), 55), von((-250, -900, 60), (-100, -260, 0), 40), von((-100, 120, 60), (-110, 262, 22), 45), von((-120, -190, 1.7), (-40, -230, 9), 55)]
            cam = cams[int(t) % len(cams)]; R.begin(cam, fog=0.9 / 9000.0)
            for m in self.M: R.draw(m)
            R.draw(self.saeulen); self.st.draw()
            return R.end(None, bloom=0.4)
    run(S())
