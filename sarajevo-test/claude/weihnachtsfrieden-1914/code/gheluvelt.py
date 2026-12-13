"""Geluveld (Gheluvelt), 28./29. Oktober 1914 – EIN Landschaftsmodell oestlich des Dorfes fuer die Vogelperspektive mit Lupen (Szene i_gheluvelt.py).
x = Ost, y = Nord, z = oben; Ursprung in der Mulde an der Strasse Menin–Ypern. Angriffsrichtung von Osten (+x) nach Westen (-x).

BELEGT (Sprechertext/Regimentsgeschichte): Dorf an der Strasse Menin–Ypern mit Kirche, Schloss und Windmuehle; Angriff des bayer. R.I.R. 16 am Morgen des 29.10.1914
von Osten im dichten Nebel; Maschinengewehre in der Muehle, britische Berufssoldaten in einem Tabakfeld; Wuerttemberger und Sachsen schiessen von hinten, weil das
Regiment Muetzen mit grauem Ueberzug statt Pickelhauben traegt; 349 Tote. Am Vortag ein beschossenes deutsches Flugzeug, verirrte Feldkueche, Nachtmarsch auf
brennende Doerfer zu, frische Graeber mit Helmen an der Strasse.

ANNAHMEN (ortsueblich bzw. zur Verdeutlichung, NICHT vermessen):
- Gelaende: Hoehen ueberhoeht (Huegel 12 m, Dorfruecken 15 m; in Wirklichkeit flachere Wellen). Lage von Huegel, Mulde, Bach, Hecken, Gehoeften sinnbildlich nach dem
  Satz des Kompaniefuehrers; kein Stadtplan des Dorfes. Die Strasse laeuft im Modell etwa West–Ost (in Wirklichkeit WNW–OSO).
- Genaue Lage von Muehle (hier: am Ostrand des Dorfes suedlich der Strasse, Bockwindmuehle) und Tabakfeld (hier: am Hang noerdlich der Strasse, mit Trockengestellen).
- Rastplatz des Vortags, Feldweg der Feldkueche und Graeber liegen im Ostteil DESSELBEN Modells (der wirkliche Marsch war laenger: vier Stunden).
- Flugzeugtyp (Doppeldecker mit Zugpropeller, Eisernes Kreuz unter und auf den Fluegeln), Zahl und Stellung der Maschinengewehre, Aufstellung der Briten,
  Formation der Schuetzenlinien, Wetter des Vortags (grau, trocken), Sanitaeter mit Laternen am Abend, Postkarten-Schreiber.
- Die Lupen-Momente (Wenzl liegt, der Kompaniefuehrer weist ueber den Huegel) sind gestellt; der Wortlaut des Satzes ist ueberliefert.
Gewalt ist stilisiert: Getroffene fallen und liegen ruhig, kein Blut."""
import math
import numpy as np
from drei import Geo
import innen as I, front, heimat, gemein as KG
import lechfeld as LF, leben as LB, bauten as B, schwandorf as SW

FG = np.array(front.FELDGRAU); KH = np.array(front.KHAKI); HAUT = np.array(I.SKIN); HOLZ = (0.33, 0.24, 0.15)
MZ = (0.50, 0.50, 0.45); UEBERZUG = (0.46, 0.46, 0.37)                 # Muetzenueberzug R.I.R. 16 · schilfgruener Helmueberzug der anderen
def sst(a, b, x): x = np.clip((np.asarray(x, float) - a) / (b - a), 0.0, 1.0); return x * x * (3 - 2 * x)
def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def hsh(a, b=0.0, c=0.0): x = np.sin(np.asarray(a, float) * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return x - np.floor(x)
RS = front._rausch

# ------------------------------------------------------------------------------------------------ Gelaende
def H(x, y):
    """Hoehe (m): Huegel bei x = 330, Mulde mit Bach bei x = 70, Gegenhang, Dorfruecken ab x = -290; sanfte Wellen bis zum Horizont."""
    x = np.asarray(x, float); y = np.asarray(y, float)
    h = 12.0 * np.exp(-((x - 330.0) / 120.0) ** 2 - (y / 430.0) ** 2) + 15.0 * sst(-70.0, -290.0, x) * (1.0 - 0.45 * sst(-650.0, -1700.0, x)) * (0.82 + 0.18 * np.exp(-(y / 600.0) ** 2))
    h = h - 2.2 * np.exp(-((x - 70.0) / 85.0) ** 2) + 3.0 * sst(560.0, 1250.0, x) + 4.4 * (RS(x, y, 520.0, 3) - 0.5) + 1.8 * (RS(x, y, 190.0, 4) - 0.5)
    return h
def hz(x, y): return float(H(x, y))
def p3(x, y, dz=0.0): return (float(x), float(y), hz(x, y) + dz)

STRASSE = KG.glatt(np.array([(-3600.0, 420.0), (-1700.0, 215.0), (-900.0, 105.0), (-430.0, 30.0), (-250.0, 8.0), (0.0, -14.0), (330.0, -40.0), (700.0, -70.0), (1100.0, -108.0), (1900.0, -200.0), (3600.0, -420.0)]), 2)
QUER = KG.glatt(np.array([(-390.0, -3400.0), (-350.0, -900.0), (-338.0, -300.0), (-330.0, 22.0), (-318.0, 330.0), (-280.0, 950.0), (-200.0, 3400.0)]), 2)      # Strasse Zandvoorde – Beselare durch das Dorf
IRRWEG = KG.glatt(np.array([(868.0, -90.0), (884.0, -128.0), (930.0, -205.0), (1010.0, -300.0), (1065.0, -420.0), (1180.0, -560.0), (1400.0, -700.0)]), 2)       # der falsche Weg der Feldkueche
FELDWEGE = [IRRWEG, KG.glatt(np.array([(120.0, -20.0), (128.0, 60.0), (150.0, 150.0), (135.0, 300.0), (160.0, 520.0)]), 2), KG.glatt(np.array([(20.0, -16.0), (10.0, -110.0), (-25.0, -230.0), (-10.0, -420.0)]), 2),
            KG.glatt(np.array([(905.0, -92.0), (900.0, -20.0), (915.0, 110.0), (960.0, 260.0), (940.0, 520.0)]), 2), KG.glatt(np.array([(560.0, -62.0), (540.0, 80.0), (585.0, 240.0), (560.0, 480.0)]), 2),
            KG.glatt(np.array([(-330.0, 150.0), (-380.0, 175.0), (-415.0, 215.0)]), 1)]
BACH = KG.glatt(np.array([(40.0, -700.0), (62.0, -420.0), (84.0, -210.0), (70.0, -60.0), (66.0, 60.0), (88.0, 220.0), (60.0, 420.0), (95.0, 700.0)]), 2)
def sy(x): return float(np.interp(x, STRASSE[:, 0], STRASSE[:, 1]))
def auf_linie(P, s):
    """Punkt und Richtung bei Bogenlaenge s (m) auf dem Linienzug P."""
    L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); s = float(np.clip(s, 0.0, L[-1] - 1e-3)); k = int(np.searchsorted(L, s, "right") - 1); k = min(k, len(P) - 2); u = (s - L[k]) / (L[k + 1] - L[k])
    d = P[k + 1] - P[k]; return P[k, 0] + d[0] * u, P[k, 1] + d[1] * u, math.atan2(d[1], d[0])
def abstand(XX, YY, P, bis=60.0):
    """Abstand jedes Punkts zum Linienzug P (nur nahe Punkte genau, sonst `bis`)."""
    D = np.full(XX.shape, bis, float); a = P[:-1]; b = P[1:]
    for (ax, ay), (bx, by) in zip(a, b):
        m = (XX > min(ax, bx) - bis) & (XX < max(ax, bx) + bis) & (YY > min(ay, by) - bis) & (YY < max(ay, by) + bis)
        if not m.any(): continue
        px, py = XX[m] - ax, YY[m] - ay; dx, dy = bx - ax, by - ay; u = np.clip((px * dx + py * dy) / (dx * dx + dy * dy), 0, 1); D[m] = np.minimum(D[m], np.hypot(px - u * dx, py - u * dy))
    return D

LAGER = (835.0, -55.0, 985.0, 95.0)                                    # Rastwiese des Vortags noerdlich der Strasse (x0, y0, x1, y1)
TABAK = (-252.0, 48.0, -172.0, 142.0)                                  # Tabakfeld am Hang noerdlich der Strasse
MUEHLE = (-236.0, -102.0); KIRCHE = (-352.0, 64.0); SCHLOSS = (-430.0, 250.0); GRAB_X = 590.0
BRAND = [(-1950.0, 620.0), (-2250.0, -380.0), (-1500.0, -1050.0), (-1650.0, 1500.0)]   # brennende Doerfer am westlichen Horizont (Sinnbilder)
PAL = np.array(((0.45, 0.41, 0.26), (0.31, 0.25, 0.185), (0.33, 0.38, 0.22), (0.31, 0.36, 0.20), (0.39, 0.36, 0.23), (0.27, 0.33, 0.20), (0.42, 0.39, 0.25), (0.33, 0.36, 0.21), (0.29, 0.24, 0.18), (0.35, 0.39, 0.23)))   # Stoppel, Sturzacker, Wintersaat, Weide, Brache, Rueben, Stoppel, Weide, Acker, Klee

def farbe(XX, YY, wege=True):
    """Bodenfarbe als stetige Funktion: flandrische Kleinparzellen (weiche Raine), Weiden in der Mulde, Hofraeume, Wegraender, Bachlauf, Tabakfeld, Rastwiese."""
    c, s = math.cos(0.33), math.sin(0.33); U = XX * c + YY * s + 46.0 * (RS(XX, YY, 210.0, 21) - 0.5); V = -XX * s + YY * c + 46.0 * (RS(XX, YY, 210.0, 22) - 0.5)
    bu, bv = 96.0, 62.0; iu, iv = np.floor(U / bu), np.floor(V / bv); k = (hsh(iu, iv, 5.0) * len(PAL)).astype(int) % len(PAL); C = PAL[k] * (0.90 + 0.20 * hsh(iu, iv, 9.0))[..., None]
    du = np.minimum(U / bu - iu, 1 - (U / bu - iu)) * bu; dv = np.minimum(V / bv - iv, 1 - (V / bv - iv)) * bv; rain = 1.0 - sst(0.5, 6.0, np.minimum(du, dv)); gras = np.array((0.30, 0.34, 0.19))
    C = C * (1 - 0.75 * rain[..., None]) + gras * 0.75 * rain[..., None]
    mulde = np.exp(-((XX - 70.0) / 110.0) ** 2) * sst(900.0, 500.0, np.abs(YY)); wi = np.array((0.30, 0.37, 0.20)) * (0.92 + 0.16 * RS(XX, YY, 30.0, 31))[..., None]; C = C * (1 - 0.7 * mulde[..., None]) + wi * 0.7 * mulde[..., None]
    C = C * (0.90 + 0.12 * RS(XX, YY, 75.0, 11) + 0.08 * RS(XX, YY, 13.0, 12))[..., None]
    x0, y0, x1, y1 = TABAK; tb = sst(x0 - 5, x0 + 4, XX) * sst(x1 + 5, x1 - 4, XX) * sst(y0 - 5, y0 + 4, YY) * sst(y1 + 5, y1 - 4, YY); C = C * (1 - tb[..., None]) + np.array((0.34, 0.29, 0.19)) * (0.92 + 0.14 * RS(XX, YY, 9.0, 41))[..., None] * tb[..., None]
    x0, y0, x1, y1 = LAGER; lg = sst(x0 - 16, x0 + 10, XX) * sst(x1 + 16, x1 - 10, XX) * sst(y0 - 14, y0 + 8, YY) * sst(y1 + 16, y1 - 10, YY); C = C * (1 - lg[..., None]) + np.array((0.34, 0.38, 0.21)) * (0.90 + 0.18 * RS(XX, YY, 17.0, 42))[..., None] * lg[..., None]
    dorf = np.clip(np.exp(-((XX + 345.0) / 150.0) ** 2 - ((YY - 30.0) / 120.0) ** 2) * 1.5, 0, 1) * (0.55 + 0.45 * RS(XX, YY, 40.0, 51)); C = C * (1 - 0.6 * dorf[..., None]) + np.array((0.40, 0.36, 0.27)) * 0.6 * dorf[..., None]
    if wege:
        erde = np.array((0.42, 0.37, 0.28)); d = np.minimum(abstand(XX, YY, STRASSE), abstand(XX, YY, QUER)); k_ = (1 - sst(4.0, 13.0, d))[..., None] * 0.75; C = C * (1 - k_) + erde * (0.93 + 0.12 * RS(XX, YY, 6.0, 61))[..., None] * k_
        for P in FELDWEGE: d = abstand(XX, YY, P); k_ = (1 - sst(1.2, 5.5, d))[..., None] * 0.85; C = C * (1 - k_) + erde * 0.95 * k_
        d = abstand(XX, YY, BACH); k_ = (1 - sst(1.5, 7.0, d))[..., None]; C = C * (1 - 0.8 * k_) + np.array((0.24, 0.30, 0.20)) * 0.8 * k_; k_ = (1 - sst(0.4, 3.0, d))[..., None]; C = C * (1 - k_) + np.array((0.27, 0.32, 0.35)) * k_
    return C

def gitter(g, X, Y, wege=True, dz=0.0, rand=None):
    XX, YY = np.meshgrid(X, Y); Z = H(XX, YY) + dz; C = farbe(XX, YY, wege)
    if rand is not None:                                                # Randknoten auf die Gerade des groben Nachbarnetzes legen (keine Risse)
        n = rand
        for A in (Z[0], Z[-1], Z[:, 0], Z[:, -1]):
            i = np.arange(len(A)); k0 = (i // n) * n; k1 = np.minimum(k0 + n, len(A) - 1); u = (i - k0) / n; A[:] = A[k0] * (1 - u) + A[k1] * u
    P = np.stack([XX, YY, Z], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
    return Q, CQ
def band3(g, P, breite, col, lift=0.10, r=None, schritt=5.0):
    """Strassenband, das dem Gelaende folgt (Raender je auf eigener Hoehe + lift)."""
    Pd, _ = KG.weg(P, schritt) if False else (None, None); L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); s = np.arange(0.0, L[-1], schritt); A = np.stack([np.interp(s, L, P[:, 0]), np.interp(s, L, P[:, 1])], 1)
    T = np.gradient(A, axis=0); T /= np.maximum(1e-6, np.linalg.norm(T, axis=1))[:, None]; N = np.stack([-T[:, 1], T[:, 0]], 1) * breite / 2; Lf = A - N; Rt = A + N; M = A
    zl = H(Lf[:, 0], Lf[:, 1]) + lift; zr = H(Rt[:, 0], Rt[:, 1]) + lift; zm = np.maximum(H(M[:, 0], M[:, 1]) + lift + 0.05, (zl + zr) / 2 + 0.05); col = np.asarray(col, float); Q = []; C = []
    for i in range(len(A) - 1):
        f = 1.0 if r is None else r.uniform(0.95, 1.05)
        Q.append([(*Lf[i], zl[i]), (*Lf[i + 1], zl[i + 1]), (*M[i + 1], zm[i + 1]), (*M[i], zm[i])]); Q.append([(*M[i], zm[i]), (*M[i + 1], zm[i + 1]), (*Rt[i + 1], zr[i + 1]), (*Rt[i], zr[i])]); C += [col * f, col * f]
    g.quads(Q, np.array(C))

# ------------------------------------------------------------------------------------------------ Mengenfigur
LIEG = np.array(((0.0, 0, 1.0, -0.9), (0, 1.0, 0, 0), (-1.0, 0, 0, 0.17), (0, 0, 0, 1.0)))       # aufrecht gebaut -> baeuchlings, Kopf nach +x
RUECK = np.array(((0.0, 0, -1.0, 0.9), (0, 1.0, 0, 0), (1.0, 0, 0, 0.16), (0, 0, 0, 1.0)))       # aufrecht gebaut -> auf dem Ruecken, Kopf nach -x
def kopfzeug(g, Hd, kopf, r=0.108, col=None, haar=(0.25, 0.20, 0.14), seg=9):
    """Kopfbedeckung im Kopfsystem Hd (Ursprung Kopfmitte, +x Gesicht): "muetze" = Wachstuchmuetze mit grauem Ueberzug (R.I.R. 16), "pickel" = Pickelhaube mit Ueberzug,
    "brit" = britische Schirmmuetze (khaki), "bar" = ohne."""
    k = r / 0.108; m = Geo()
    if kopf == "muetze":
        m.revolve([(0.114 * k, 0.040 * k), (0.126 * k, 0.118 * k), (0.118 * k, 0.140 * k), (0.004, 0.146 * k)], seg, MZ); m.revolve([(0.116 * k, 0.036 * k), (0.118 * k, 0.060 * k)], seg, tuple(c * 0.86 for c in MZ))
        s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.10, 0.10, 0.11), 0.0, 6, 3); I.add(m, s_, I.tr(0.118 * k, 0, 0.048 * k) @ I.sc(0.075 * k, 0.095 * k, 0.013 * k))
    elif kopf == "pickel":
        c = np.array(UEBERZUG if col is None else col); d = Geo(); d.sphere((0, 0, 0), 1.0, c, 0.0, seg, 6); I.add(m, d, I.tr(0, 0, 0.035 * k) @ I.sc(0.124 * k, 0.122 * k, 0.118 * k))
        for (dx, sx_) in ((0.105, 0.085), (-0.105, 0.095)): s_ = Geo(); s_.sphere((0, 0, 0), 1.0, c * 0.90, 0.0, 6, 3); I.add(m, s_, I.tr(dx * k, 0, 0.012 * k) @ I.ry(0.35 if dx > 0 else -0.45) @ I.sc(sx_ * k, 0.105 * k, 0.014 * k))
        m.revolve([(0.040 * k, 0.140 * k), (0.030 * k, 0.165 * k), (0.016 * k, 0.185 * k), (0.012 * k, 0.262 * k), (0.002, 0.285 * k)], 7, c * 1.04)
    elif kopf == "brit":
        c = KH * 0.95 if col is None else np.array(col); m.revolve([(0.112 * k, 0.035 * k), (0.114 * k, 0.085 * k), (0.156 * k, 0.118 * k), (0.150 * k, 0.136 * k), (0.004, 0.142 * k)], seg, c)
        s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.22, 0.16, 0.10), 0.0, 6, 3); I.add(m, s_, I.tr(0.125 * k, 0, 0.040 * k) @ I.ry(0.25) @ I.sc(0.075 * k, 0.10 * k, 0.013 * k))
    else:
        d = Geo(); d.sphere((0, 0, 0), 1.0, haar, 0.0, 8, 5); I.add(m, d, I.tr(-0.012 * k, 0, 0.028 * k) @ I.sc(0.108 * k, 0.110 * k, 0.095 * k))
    I.add(g, m, Hd); return g

def kerl(pose="steh", ph=0.0, kopf="muetze", col=None, gewehr=True, gepaeck=True, k=1.0, ang=0.0, binde=False):
    """Menschenform fuer Exemplar-Mengen, Blick +x (danach um ang gedreht). pose: steh | geh | sturm | hoch (k = 0..1 Gewehr gehoben) | ziel | knie | sitz |
    lieg (baeuchlings im Anschlag) | tot (liegt still, Gesicht nach unten) | ruh (auf dem Ruecken, schlaeft) | fall1 | fall2 | trage (geht, Haende an Griffen)."""
    g = Geo(); col = FG if col is None else np.asarray(col, float); hose = col * 0.84; led = (0.30, 0.20, 0.12); holz = (0.26, 0.17, 0.10)
    hip = 0.92; lean = 0.0; nick = 0.0; hand = [None, None]; gw = None; beine = None; a = 0.0; ampl = 1.0; glob = None; base = pose
    if pose in ("fall1", "fall2"): base = "sturm"; ph = 0.30
    if base in ("geh", "trage"): a = 0.50 * math.sin(2 * math.pi * ph)
    elif base == "sturm": a = 0.66 * math.sin(2 * math.pi * ph); lean = 0.30; hip = 0.88; ampl = 1.5
    elif base == "knie": hip = 0.52; beine = [((0.40, 0.50), (0.40, 0.06)), ((0.10, 0.07), (-0.32, 0.07))]; lean = 0.10
    elif base == "sitz": hip = 0.14; beine = [((0.34, 0.47), (0.56, 0.06)), ((0.36, 0.44), (0.60, 0.06))]; lean = 0.22; nick = 0.15
    T = I.tr(0, 0, hip) @ I.ry(lean)
    def W(p): return (T @ np.array((p[0], p[1], p[2], 1.0)))[:3]
    if base in ("hoch", "ziel", "knie"):
        el = 1.15 * k - 0.22 * (1 - k) if base == "hoch" else 0.0; d = np.array((math.cos(el), 0.0, math.sin(el)))
        if base == "hoch": lean = -0.16 * k; nick = -0.75 * k; T = I.tr(0, 0, hip) @ I.ry(lean)
        S = W((0.06, -0.19, 0.50 - 0.10 * (1 - k if base == "hoch" else 0.0))); bu = S - d * 0.03; hand[1] = bu + d * 0.30 + np.array((0, 0.02, -0.05)); hand[0] = bu + d * 0.66 + np.array((0, 0.12, -0.03)); gw = (bu - d * 0.02, bu + d * 1.23)
    elif base == "sturm": hand[1] = np.array((0.20, -0.17, 0.98)); hand[0] = np.array((0.50, 0.06, 1.16)); d = hand[0] - hand[1]; d /= np.linalg.norm(d); gw = (hand[1] - d * 0.32, hand[1] + d * 0.92)
    elif base == "sitz": hand = [np.array((0.36, 0.15, 0.50)), np.array((0.38, -0.15, 0.47))]
    elif base == "lieg": hand = [np.array((0.10, 0.03, 1.86)), np.array((0.10, -0.15, 1.60))]; d = np.array((0.0, 0.10, 0.99)); d /= np.linalg.norm(d); gw = (np.array((0.07, -0.19, 1.34)), np.array((0.07, -0.19, 1.34)) + d * 1.23); nick = -1.05; glob = LIEG
    elif base == "tot": hand = [np.array((0.09, 0.30, 1.70)), np.array((0.07, -0.30, 1.02))]; gw = (np.array((0.13, -0.50, 0.75)), np.array((0.13, -0.36, 1.97))); nick = 0.1; glob = LIEG
    elif base == "ruh": glob = RUECK; nick = -0.1
    elif base == "trage": hand = [np.array((0.02, 0.27, 0.74)), np.array((0.02, -0.27, 0.74))]
    for i, (sd, s_) in enumerate(((1, a), (-1, -a))):                                                                     # Beine
        hp = (0.0, sd * 0.085, hip)
        if beine is not None: (kx, kz), (fx, fz) = beine[i]; kn = (kx, sd * 0.10, kz); fu = (fx, sd * 0.10, fz)
        else:
            beug = (max(0.0, -math.cos(2 * math.pi * ph) * sd) * 0.5 * ampl) if base in ("geh", "sturm", "trage") else 0.0; sp = sd * 0.03 if base in ("tot", "ruh") else 0.0
            kn = (math.sin(s_) * 0.45, sd * 0.085 + sp, hip - math.cos(s_) * 0.45); fu = (kn[0] + math.sin(s_ - beug) * 0.41, sd * 0.085 + 3 * sp, max(0.06, kn[2] - math.cos(s_ - beug) * 0.41))
        I.limb(g, hp, kn, 0.088, 0.076, hose, 6); I.limb(g, kn, fu, 0.074, 0.066, hose if kopf != "brit" else col * 0.72, 6)
        vx, vz = (1.0, 0.0) if base not in ("lieg", "tot", "ruh") else ((0.0, -1.0) if base == "ruh" else (0.3, 1.0)); vx, vz = (vx, vz) if base != "ruh" else (1.0, 0.0)
        I.limb(g, (kn[0] + (fu[0] - kn[0]) * 0.3, fu[1], kn[2] + (fu[2] - kn[2]) * 0.3), fu, 0.076, 0.068, led, 6); I.limb(g, (fu[0] - 0.03 * vx, fu[1], fu[2] - 0.03 * vz), (fu[0] + 0.15 * vx, fu[1], fu[2] + 0.15 * vz), 0.062, 0.05, led, 5)
    b = Geo(); b.revolve([(0.0, 0.0), (0.150, 0.02), (0.168, 0.16), (0.186, 0.42), (0.170, 0.56), (0.075, 0.63), (0.0, 0.64)], 10, col); I.add(g, b, T @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))                    # Rumpf, Koppel
    r_ = Geo(); r_.revolve([(0.172, 0.13), (0.178, 0.155), (0.172, 0.18)], 10, led); I.add(g, r_, T @ I.tr(0, 0, -0.06) @ I.sc(0.72, 1.12, 1.0))
    for i, sd in enumerate((1, -1)):                                                                                       # Arme
        S = W((0.0, sd * 0.225, 0.50)); s_ = a if sd > 0 else -a
        if hand[i] is None:
            el_ = S + np.array((math.sin(-s_ * 0.7) * 0.30, sd * 0.015, -math.cos(s_ * 0.7) * 0.30)); ha = el_ + np.array((math.sin(-s_ * 0.7 + 0.25) * 0.27, -sd * 0.005, -math.cos(-s_ * 0.7 + 0.25) * 0.27))
        else: el_, ha = I._ik(S, hand[i], 0.30, 0.27, (-0.3, sd * 0.8, -1.0) if base not in ("lieg", "tot") else (-0.6, sd * 1.0, -0.2))
        I.limb(g, S, el_, 0.056, 0.048, col, 5); I.limb(g, el_, ha, 0.048, 0.042, col, 5); g.sphere(tuple(ha), 0.044, HAUT, 0.0, 5, 3)
        if binde and sd > 0: I.limb(g, S + (el_ - S) * 0.45, S + (el_ - S) * 0.75, 0.062, 0.060, (0.92, 0.92, 0.90), 6)
    Hd = T @ I.tr(0.02, 0, 0.68) @ I.ry(nick); h_ = Geo(); h_.sphere((0, 0, 0), 0.108, HAUT, 0.0, 8, 6); I.limb(h_, (0, 0, -0.16), (0, 0, -0.06), 0.055, 0.05, HAUT, 5); I.add(g, h_, Hd); kopfzeug(g, Hd, kopf)
    if gepaeck and base not in ("ruh", "sitz"):
        p_ = Geo(); p_.sphere((0, 0, 0), 1.0, (0.44, 0.42, 0.33) if kopf != "brit" else KH * 0.8, 0.0, 7, 5); I.add(g, p_, T @ I.tr(-0.20, 0, 0.37) @ I.sc(0.10, 0.17, 0.20))
        if kopf != "brit":
            mr = (0.40, 0.41, 0.37); I.limb(g, W((-0.21, -0.17, 0.58)), W((-0.21, 0.17, 0.58)), 0.045, 0.045, mr, 6)
            for sd in (1, -1): I.limb(g, W((-0.21, sd * 0.185, 0.58)), W((-0.21, sd * 0.185, 0.24)), 0.045, 0.042, mr, 6)
    if gewehr:
        if gw is None and base in ("steh", "geh"): gw = (W((0.10, -0.26, 0.06)), W((-0.12, -0.24, 1.06)))
        if gw is not None: I.limb(g, gw[0], gw[1], 0.024, 0.014, holz, 5)
    if pose in ("fall1", "fall2"): glob = I.ry(0.62 if pose == "fall1" else 1.18) @ I.tr(0, 0, -0.02 if pose == "fall1" else -0.05)
    if glob is not None or ang:
        o = Geo(); I.add(o, g, I.rz(ang) @ (np.eye(4) if glob is None else glob)); return o
    return g
def muendung(pose, k=1.0):
    """Ort der Gewehrmuendung der Mengenfigur (lokal, Blick +x) fuer Muendungsblitze."""
    if pose == "hoch": el = 1.15 * k - 0.22 * (1 - k); return (0.06 + math.cos(el) * 1.2, -0.19, 1.40 + math.sin(el) * 1.2)
    if pose == "knie": return (1.30, -0.19, 1.00)
    if pose == "lieg": return (1.75, -0.07, 0.12)
    return (1.28, -0.19, 1.42)
