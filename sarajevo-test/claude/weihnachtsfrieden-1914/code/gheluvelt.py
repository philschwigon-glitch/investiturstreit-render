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
- Flughoehe des Flugzeugs (58 m, damit es im Bild bleibt), Fahrer der Feldkueche, das umgedrehte Kochgeschirr, der Sanitaeter beim Gefallenen, das Trockengestell und die
  Stauden bei den Briten, zwei MG-Luken in der Muehle, die Leuchtspurlinien (Sinnbild fuer die Schussrichtung), 500 Mann in vier Wellen in der Mulde und 660 hinter dem Huegel
  (Staerken sinnbildlich); im Modell fallen genau 349 (260 vorn, 89 durch das Feuer von hinten) – die Aufteilung ist NICHT belegt.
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
WEGP = np.concatenate([np.stack([np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(P)), P[:, 0]), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(P)), P[:, 1])], 1) for P in FELDWEGE])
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

LAGER = (848.0, -52.0, 962.0, 62.0)                                    # Rastwiese des Vortags noerdlich der Strasse (x0, y0, x1, y1)
TABAK = (-252.0, 48.0, -172.0, 142.0)                                  # Tabakfeld am Hang noerdlich der Strasse
MUEHLE = (-236.0, -102.0); KIRCHE = (-352.0, 64.0); SCHLOSS = (-430.0, 250.0); GRAB_X = 590.0
BRAND = [(-1950.0, 620.0), (-2250.0, -380.0), (-1500.0, -1050.0), (-1650.0, 1500.0)]   # brennende Doerfer am westlichen Horizont (Sinnbilder)
PAL = np.array(((0.43, 0.40, 0.26), (0.33, 0.28, 0.21), (0.33, 0.38, 0.22), (0.31, 0.36, 0.20), (0.39, 0.36, 0.23), (0.28, 0.33, 0.20), (0.41, 0.38, 0.25), (0.33, 0.36, 0.21), (0.32, 0.28, 0.21), (0.35, 0.39, 0.23), (0.31, 0.35, 0.20), (0.37, 0.36, 0.23)))   # Stoppel, Sturzacker, Wintersaat, Weide, Brache, Rueben, Stoppel, Weide, Acker, Klee

def farbe(XX, YY, wege=True):
    """Bodenfarbe als stetige Funktion: flandrische Kleinparzellen (weiche Raine), Weiden in der Mulde, Hofraeume, Wegraender, Bachlauf, Tabakfeld, Rastwiese."""
    c, s = math.cos(0.33), math.sin(0.33); U = XX * c + YY * s + 70.0 * (RS(XX, YY, 260.0, 21) - 0.5) + 16.0 * (RS(XX, YY, 70.0, 23) - 0.5); V = -XX * s + YY * c + 70.0 * (RS(XX, YY, 260.0, 22) - 0.5) + 16.0 * (RS(XX, YY, 70.0, 24) - 0.5)
    bu, bv = 210.0, 150.0; ju, jv = np.floor(U / bu), np.floor(V / bv); quer = hsh(ju, jv, 2.0) < 0.5; nst = 3 + (hsh(ju, jv, 3.0) * 5).astype(int)                       # Block -> 3..7 Streifen, laengs oder quer
    fu = U / bu - ju; fv = V / bv - jv; q = np.where(quer, fu, fv); kq = np.floor(q * nst + 0.35 * (hsh(ju, jv, 4.0) - 0.5)); k = (hsh(ju * 7.0 + kq, jv * 3.0 - kq, 5.0) * len(PAL)).astype(int) % len(PAL)
    C = PAL[k] * (0.90 + 0.20 * hsh(ju + kq, jv - 2 * kq, 9.0))[..., None]; ds = np.abs((q * nst + 0.35 * (hsh(ju, jv, 4.0) - 0.5)) - kq - 0.5); ds = (0.5 - ds) * np.where(quer, bu, bv) / nst
    du = np.minimum(fu, 1 - fu) * bu; dv = np.minimum(fv, 1 - fv) * bv; rain = 1.0 - sst(0.5, 5.5, np.minimum(np.minimum(du, dv), ds)); gras = np.array((0.31, 0.34, 0.20))
    C = C * (1 - 0.8 * rain[..., None]) + gras * 0.8 * rain[..., None]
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
def qt(g, Q, C): g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([C[:, [0, 1, 2]], C[:, [0, 2, 3]]]))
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
LIEG = np.array(((0.0, 0, 1.0, -0.9), (0, 1.0, 0, 0), (-1.0, 0, 0, 0.21), (0, 0, 0, 1.0)))       # aufrecht gebaut -> baeuchlings, Kopf nach +x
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
    if pose in ("fall1", "fall2"): glob = I.tr(0, 0, 0.28 if pose == "fall1" else 0.50) @ I.ry(0.62 if pose == "fall1" else 1.18)
    if glob is not None or ang:
        o = Geo(); I.add(o, g, I.rz(ang) @ (np.eye(4) if glob is None else glob)); return o
    return g
def muendung(pose, k=1.0):
    """Ort der Gewehrmuendung der Mengenfigur (lokal, Blick +x) fuer Muendungsblitze."""
    if pose == "hoch": el = 1.15 * k - 0.22 * (1 - k); return (0.06 + math.cos(el) * 1.2, -0.19, 1.40 + math.sin(el) * 1.2)
    if pose == "knie": return (1.30, -0.19, 1.00)
    if pose == "lieg": return (1.75, -0.07, 0.12)
    return (1.28, -0.19, 1.42)

# ------------------------------------------------------------------------------------------------ Bauten
def kirche():
    g = Geo(); st = np.array((0.62, 0.50, 0.40)); da = (0.26, 0.27, 0.31)                                                 # Backstein, Schiefer; Turm im Westen (-x), Chor im Osten
    g.box((-12, -5.5, -2.0), (12, 5.5, 8.5), st); B.dach(g, 5.5, 12.0, 8.5, 14.0, np.array(da), ue=0.3) if False else None
    g.quads([[(-12.3, -5.9, 8.5), (12.3, -5.9, 8.5), (12.3, 0, 14.0), (-12.3, 0, 14.0)], [(-12.3, 0, 14.0), (12.3, 0, 14.0), (12.3, 5.9, 8.5), (-12.3, 5.9, 8.5)]], da); g.tris([[(12, -5.5, 8.5), (12, 5.5, 8.5), (12, 0, 14.0)], [(-12, 5.5, 8.5), (-12, -5.5, 8.5), (-12, 0, 14.0)]], st)
    g.revolve([(4.6, -2.0), (4.6, 7.5), (0.1, 11.0)], 8, st * 0.97, 0.0, (12.0, 0, 0)); g.box((-18.5, -3.6, -2.0), (-11.5, 3.6, 21.0), st * 0.95); g.revolve([(5.2, 21.0), (3.0, 25.0), (0.9, 35.0), (0.05, 40.0)], 4, da, 0.0, (-15.0, 0, 0))
    for y in (-5.56, 5.56):
        for x in (-8, -3.5, 1, 5.5, 10): g.box((x - 0.7, y - 0.03, 2.6), (x + 0.7, y + 0.03, 6.6), (0.10, 0.11, 0.15))
    for sd in (-1, 1): g.box((-16.0, sd * 3.63 - 0.03, 15.0), (-14.0, sd * 3.63 + 0.03, 18.5), (0.10, 0.10, 0.12))
    g.box((-18.56, -1.0, 15.0), (-18.5, 1.0, 18.5), (0.10, 0.10, 0.12)); g.box((-18.58, -1.1, 0.0), (-18.5, 1.1, 3.2), (0.25, 0.18, 0.12)); return g
def schloss():
    g = Geo(); pu = np.array((0.86, 0.83, 0.74)); da = np.array((0.27, 0.28, 0.33))
    g.box((-17, -7, -2.0), (17, 7, 10.0), pu); g.box((-17.1, -7.1, -2.0), (17.1, 7.1, 0.9), pu * 0.72)
    g.quads([[(-17.5, -7.5, 10.0), (17.5, -7.5, 10.0), (13.0, -2.5, 14.5), (-13.0, -2.5, 14.5)], [(17.5, 7.5, 10.0), (-17.5, 7.5, 10.0), (-13.0, 2.5, 14.5), (13.0, 2.5, 14.5)], [(17.5, -7.5, 10.0), (17.5, 7.5, 10.0), (13.0, 2.5, 14.5), (13.0, -2.5, 14.5)],
             [(-17.5, 7.5, 10.0), (-17.5, -7.5, 10.0), (-13.0, -2.5, 14.5), (-13.0, 2.5, 14.5)], [(-13.0, -2.5, 14.5), (13.0, -2.5, 14.5), (13.0, 2.5, 14.5), (-13.0, 2.5, 14.5)]], da)
    for sx in (-1, 1):
        g.box((sx * 17 - 4, -10.5, -2.0), (sx * 17 + 4, -6.0, 9.0), pu * 0.97); g.revolve([(3.4, -2.0), (3.4, 11.0)], 10, pu * 0.95, 0.0, (sx * 19.0, 8.0, 0)); g.revolve([(3.9, 11.0), (2.0, 14.5), (0.05, 19.0)], 10, da, 0.0, (sx * 19.0, 8.0, 0))
        g.quads([[(sx * 17 - 4.3, -10.8, 9.0), (sx * 17 + 4.3, -10.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)], [(sx * 17 + 4.3, -5.8, 9.0), (sx * 17 - 4.3, -5.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)],
                 [(sx * 17 - 4.3, -5.8, 9.0), (sx * 17 - 4.3, -10.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)], [(sx * 17 + 4.3, -10.8, 9.0), (sx * 17 + 4.3, -5.8, 9.0), (sx * 17, -8.2, 12.0), (sx * 17, -8.2, 12.0)]], da)
    for y, n in ((-7.06, -1), (7.06, 1)):
        for x in np.arange(-14.0, 14.1, 3.5):
            for z in (2.0, 6.0): g.box((x - 0.6, y - 0.03, z), (x + 0.6, y + 0.03, z + 2.2), (0.12, 0.13, 0.17)); g.box((x - 0.72, y - 0.02, z - 0.12), (x + 0.72, y + 0.02, z), pu * 0.8)
    g.box((-2.2, -8.6, -2.0), (2.2, -7.0, 0.6), pu * 0.8); g.box((-1.0, -7.12, 0.6), (1.0, -7.0, 3.4), (0.24, 0.17, 0.11))
    for x in (-10.0, 10.0): g.box((x - 0.5, -0.5, 14.0), (x + 0.5, 0.5, 16.5), (0.50, 0.30, 0.24))
    return g
def muehle():
    """Bockwindmuehle (in Flandern ueblich): Bock aus Kreuzschwellen und Streben, hoelzerner Kasten, Satteldach, Sterz und Treppe; Fluegel getrennt (drehen sich).
    Lokal: Fluegel an der Westseite (-x), Luken nach Osten (+x) – die Angriffsseite. -> (Kasten, Fluegel, Luken, Nabe)."""
    g = Geo(); ho = np.array((0.36, 0.28, 0.19)); dk = np.array((0.22, 0.17, 0.12))
    for a in (0.0, math.pi / 2): c, s = math.cos(a), math.sin(a); g.box((-3.4 * c - 0.2 * s - 0.2 * c, -3.4 * s - 0.2 * c - 0.2 * s, 0.0), (3.4 * c + 0.2 * s + 0.2 * c, 3.4 * s + 0.2 * c + 0.2 * s, 0.45), dk)
    for k in range(4): a = k * math.pi / 2; I.limb(g, (3.0 * math.cos(a), 3.0 * math.sin(a), 0.4), (0.3 * math.cos(a), 0.3 * math.sin(a), 3.6), 0.17, 0.15, dk, 5)
    I.limb(g, (0, 0, 0.0), (0, 0, 4.4), 0.38, 0.34, dk, 8); g.box((-2.6, -2.2, 3.4), (2.6, 2.2, 10.2), ho)
    for z in np.arange(3.9, 10.0, 0.9): g.box((-2.63, -2.23, z), (2.63, 2.23, z + 0.08), ho * 0.78)                              # Bretterfugen
    g.quads([[(-2.9, -2.5, 10.2), (2.9, -2.5, 10.2), (2.9, 0, 12.6), (-2.9, 0, 12.6)], [(-2.9, 0, 12.6), (2.9, 0, 12.6), (2.9, 2.5, 10.2), (-2.9, 2.5, 10.2)]], dk * 0.9); g.tris([[(2.6, -2.2, 10.2), (2.6, 2.2, 10.2), (2.6, 0, 12.4)], [(-2.6, 2.2, 10.2), (-2.6, -2.2, 10.2), (-2.6, 0, 12.4)]], ho)
    luken = [(2.66, -0.9, 8.3), (2.66, 0.9, 5.4)]
    for (x, y, z) in luken: g.box((x - 0.04, y - 0.55, z - 0.42), (x + 0.02, y + 0.55, z + 0.42), (0.05, 0.05, 0.06)); g.box((x - 0.02, y - 0.62, z - 0.52), (x + 0.05, y + 0.62, z - 0.42), dk)
    I.limb(g, (2.6, 0, 4.2), (9.5, 0, 0.5), 0.13, 0.11, dk, 5); g.box((2.6, -0.6, 3.2), (3.6, 0.6, 3.4), dk)                       # Sterz, Podest
    for k in range(7): g.box((3.6 + k * 0.55, -0.55, 2.95 - k * 0.45), (4.1 + k * 0.55, 0.55, 3.05 - k * 0.45), ho * 0.9)         # Treppe
    nabe = (-3.3, 0.0, 8.9); I.limb(g, (-2.6, 0, 8.9), nabe, 0.26, 0.22, dk, 8)
    f = Geo()
    for k in range(4):
        a = k * math.pi / 2; c, s = math.cos(a), math.sin(a); arm = Geo(); arm.box((-0.10, -0.13, 0.0), (0.10, 0.13, 9.6), dk)
        for z in np.arange(1.6, 9.5, 1.3): arm.box((-0.06, 0.0, z), (0.06, 1.9, z + 0.12), ho * 0.9)
        arm.box((-0.05, 1.82, 1.5), (0.05, 1.94, 9.5), ho * 0.9); arm.box((-0.02, 0.12, 1.6), (0.02, 1.84, 9.4), (0.70, 0.66, 0.54)); I.add(f, arm, I.rx(a))
    return g, f, luken, nabe
def gestell(r):
    """Trockengestell fuer Tabak: Pfosten, zwei Stangen, daran dichte Reihen brauner Blattbuendel."""
    g = Geo(); ho = (0.38, 0.30, 0.20)
    for x in (-3.0, 0.0, 3.0): I.limb(g, (x, 0, 0), (x, 0, 2.5), 0.07, 0.06, ho, 5); I.limb(g, (x, -0.9, 0), (x, 0, 1.9), 0.05, 0.05, ho, 4); I.limb(g, (x, 0.9, 0), (x, 0, 1.9), 0.05, 0.05, ho, 4)
    for z in (2.4, 1.5): I.limb(g, (-3.3, 0, z), (3.3, 0, z), 0.045, 0.045, ho, 5)
    for z in (2.35, 1.45):
        for x in np.arange(-3.0, 3.0, 0.5): g.box((x + 0.03, -0.09, z - 0.72 + r.uniform(-0.06, 0.06)), (x + 0.47, 0.09, z), np.array((0.50, 0.36, 0.15)) * r.uniform(0.8, 1.15))
    return g
def feldkueche():
    """Fahrbare Feldkueche („Gulaschkanone“): Protze mit Kutschbock vorn, dahinter der Kesselwagen mit hohem Rauchrohr. Deichsel nach +x. Sitzflaeche z = 1,50; Fussbrett z = 0,86."""
    g = Geo(); gr = np.array((0.33, 0.36, 0.31)); ei = (0.15, 0.15, 0.16)
    g.box((0.55, -0.62, 0.86), (1.50, 0.62, 1.50), gr); g.box((0.55, -0.62, 1.50), (0.62, 0.62, 1.85), gr * 0.9); g.box((1.50, -0.5, 0.80), (1.95, 0.5, 0.86), gr * 0.8)
    for sd in (-1, 1): LF.rad(g, 1.02, sd * 0.86, 0.62); LF.rad(g, -1.25, sd * 0.90, 0.66)
    I.limb(g, (1.02, -0.86, 0.62), (1.02, 0.86, 0.62), 0.04, 0.04, ei, 5); I.limb(g, (-1.25, -0.9, 0.66), (-1.25, 0.9, 0.66), 0.04, 0.04, ei, 5); I.limb(g, (1.5, 0, 0.72), (4.4, 0, 0.95), 0.04, 0.035, HOLZ, 5)
    g.box((-2.3, -0.70, 0.70), (0.45, 0.70, 0.82), gr * 0.85); I.limb(g, (0.45, 0, 0.76), (0.60, 0, 0.90), 0.05, 0.05, ei, 5)
    g.revolve([(0.60, 0.82), (0.62, 1.55), (0.56, 1.66), (0.10, 1.74), (0.0, 1.74)], 14, gr, 0.0, (-0.95, 0, 0)); g.revolve([(0.10, 1.74), (0.07, 1.84), (0.0, 1.85)], 8, ei, 0.0, (-0.95, 0, 0))
    g.box((-2.25, -0.55, 0.82), (-1.62, 0.55, 1.42), gr * 0.9); g.box((-2.27, -0.25, 0.90), (-2.25, 0.25, 1.20), (0.9, 0.45, 0.15), 1.2); I.limb(g, (-1.9, 0, 1.42), (-1.9, 0, 3.1), 0.11, 0.10, ei, 8); g.revolve([(0.15, 3.1), (0.02, 3.3)], 8, ei, 0.0, (-1.9, 0, 0))
    I.limb(g, (1.5, -0.6, 1.5), (1.72, -0.72, 2.05), 0.025, 0.025, ei, 4)                                                    # Laternenarm; Laterne bei (1.72, -0.72, 1.92)
    return g
def hof_einfach(r):
    """Flandrischer Hof fuer die Ferne: Wohnhaus und Scheune im Winkel, rote Pfannendaecher."""
    g = Geo(); pu = np.array(((0.86, 0.82, 0.72), (0.70, 0.44, 0.34), (0.80, 0.76, 0.66))[int(r.integers(3))]) * r.uniform(0.92, 1.04); da = np.array(((0.50, 0.26, 0.19), (0.44, 0.25, 0.20), (0.36, 0.30, 0.24))[int(r.integers(3))]); O = {"kamin": []}
    for (x0, y0, x1, y1, hh, c) in ((-5.0, -11.0, 5.0, 2.0, 4.2, pu), (-5.0, 5.0, 14.0, 13.0, 4.8, pu * 0.8)):
        g.box((x0, y0, -3.0), (x1, y1, hh), c); lx = (x1 - x0) > (y1 - y0); f = hh + 0.55 * min(x1 - x0, y1 - y0)
        if lx: ym = (y0 + y1) / 2; g.quads([[(x0 - 0.4, y0 - 0.4, hh), (x1 + 0.4, y0 - 0.4, hh), (x1 + 0.4, ym, f), (x0 - 0.4, ym, f)], [(x0 - 0.4, ym, f), (x1 + 0.4, ym, f), (x1 + 0.4, y1 + 0.4, hh), (x0 - 0.4, y1 + 0.4, hh)]], da); g.tris([[(x1, y0, hh), (x1, y1, hh), (x1, ym, f)], [(x0, y1, hh), (x0, y0, hh), (x0, ym, f)]], c)
        else: xm = (x0 + x1) / 2; g.quads([[(x0 - 0.4, y1 + 0.4, hh), (x0 - 0.4, y0 - 0.4, hh), (xm, y0 - 0.4, f), (xm, y1 + 0.4, f)], [(xm, y1 + 0.4, f), (xm, y0 - 0.4, f), (x1 + 0.4, y0 - 0.4, hh), (x1 + 0.4, y1 + 0.4, hh)]], da); g.tris([[(x0, y0, hh), (x1, y0, hh), (xm, y0, f)], [(x1, y1, hh), (x0, y1, hh), (xm, y1, f)]], c)
    g.box((-0.5, -8.0, 6.0), (0.5, -7.0, 8.2), (0.50, 0.30, 0.24)); O["kamin"].append((0.0, -7.5, 8.2))
    for y in (-8.0, -4.0, 0.0):
        for sx in (-5.03, 5.03): g.box((sx - 0.02, y - 0.5, 1.2), (sx + 0.02, y + 0.5, 2.6), (0.12, 0.13, 0.16))
    return g, O, None
def trage(ph, last=True):
    """Zwei Sanitaeter mit Trage (Blick +x), Gangphase ph; die Holme liegen in ihren Haenden."""
    g = Geo()
    for x in (1.15, -1.15): I.put(g, kerl("trage", ph + (0.5 if x < 0 else 0.0), gewehr=False, gepaeck=False, binde=True), x, 0.0, 0.0)
    for sd in (-1, 1): I.limb(g, (1.30, sd * 0.27, 0.74), (-1.30, sd * 0.27, 0.74), 0.022, 0.022, HOLZ, 5)
    g.box((-0.95, -0.27, 0.735), (0.95, 0.27, 0.755), (0.62, 0.60, 0.50))
    if last: o = Geo(); I.add(o, kerl("ruh", gewehr=False, gepaeck=False), I.tr(0.0, 0.0, 0.75) @ I.sc(1.0, 0.92, 1.0)); I.add(g, o)
    return g

# ------------------------------------------------------------------------------------------------ das Modell
KERN = (-768.0, -480.0, 1248.0, 480.0)                                 # fein gerasterter Boden (4 m); aussen 32 m
FREI = [(LAGER[0] - 12, LAGER[1] - 10, LAGER[2] + 12, LAGER[3] + 12), (-262.0, -118.0, 500.0, 118.0), (TABAK[0] - 6, TABAK[1] - 6, TABAK[2] + 8, TABAK[3] + 6), (MUEHLE[0] - 16, MUEHLE[1] - 14, MUEHLE[0] + 16, MUEHLE[1] + 14)]
T_AUF = 426.0; T_HINTEN = 438.6; T_FEUER = 451.8; T_ENDE = 454.3      # sie stehen auf · die Eigenen kommen · Schuesse in den Ruecken · Abend
class Daten: pass

class Gheluvelt:
    NP = 16; NS = 12; CAP = 1300
    def __init__(self, R, seed=29):
        self.R = R; self.r = np.random.default_rng(seed); self._m = {}; self.tmp = {}; self.batch = {}; self.blitze = []; self.orte = []
        self._welt(); self._baeume(); self._leute(); self._bewegtes(); self._orte(); self.art = "tag"; self._aus = []

    # -------------------------------------------------------------------------------------------- Aufbau
    def frei(self, x, y, rad=0.0, strasse=7.0):
        if any(x0 - rad < x < x1 + rad and y0 - rad < y < y1 + rad for (x0, y0, x1, y1) in FREI): return False
        if abs(y - sy(x)) < strasse + rad or abs(x - float(np.interp(y, QUER[:, 1], QUER[:, 0]))) < strasse - 1 + rad: return False
        if abs(x - float(np.interp(y, BACH[:, 1], BACH[:, 0]))) < 2.5 + rad * 0.3: return False
        if rad > 3.0 and np.hypot(WEGP[:, 0] - x, WEGP[:, 1] - y).min() < 7.0 + rad * 0.5: return False
        return all((x - a) ** 2 + (y - b) ** 2 > (rad + c) ** 2 for a, b, c in self.orte)
    def _hof(self, g, x, y, ang, einfach=False):
        r = self.r; hf, O, _ = B.bauernhof(r, licht=False) if not einfach else hof_einfach(r); z = hz(x, y); M = I.tr(x, y, z) @ I.rz(ang); I.add(g, hf, M); d = hf.data(); lo, hi = d[:, :2].min(0), d[:, :2].max(0)
        so = Geo(); so.box((lo[0] - 0.4, lo[1] - 0.4, -3.0), (hi[0] + 0.4, hi[1] + 0.4, 0.04), (0.38, 0.34, 0.27)); I.add(g, so, M); self.orte.append((x, y, 21.0))
        for q in O.get("kamin", []): self.kamine.append(tuple((M @ np.array((*q[:3], 1.0)))[:3]))
        for k in range(int(r.integers(4, 8))):
            a = r.uniform(0, 6.28); d_ = r.uniform(17, 27); self.obst.append((x + d_ * math.cos(a), y + d_ * math.sin(a)))
        if r.random() < 0.7: a = r.uniform(0, 6.28); hx, hy = x + 24 * math.cos(a), y + 24 * math.sin(a); g.revolve([(0.0, 0.0), (2.6, 0.0), (2.9, 1.6), (1.6, 3.6), (0.0, 4.4)], 10, np.array((0.62, 0.52, 0.26)) * r.uniform(0.85, 1.05), 0.0, (hx, hy, hz(hx, hy) - 0.1)); self.orte.append((hx, hy, 4.0))
    def _hecke(self, g, P, hoch=1.0):
        r = self.r; L = float(np.hypot(*np.diff(np.asarray(P, float), axis=0).T).sum()); P = np.asarray(P, float)
        for s in np.arange(0.0, L, 2.5):
            x, y, _ = auf_linie(P, s)
            if not self.frei(x, y, 0.0, 5.0): continue
            c = np.array(((0.25, 0.30, 0.15), (0.34, 0.31, 0.15), (0.22, 0.27, 0.14), (0.40, 0.30, 0.14))[int(r.integers(4))]) * r.uniform(0.85, 1.12); b = Geo(); b.sphere((0, 0, 0), 1.0, c, 0.0, 6, 4)
            I.add(g, b, I.tr(x + r.uniform(-0.3, 0.3), y + r.uniform(-0.3, 0.3), hz(x, y) + 0.55 * hoch) @ I.sc(r.uniform(1.5, 1.9), r.uniform(1.4, 1.8), r.uniform(1.0, 1.5) * hoch)); self.sch_b.append((x, y, 1.2))
    def _dorf(self, g, cx, cy, wk, L, kirche_=True, n_seite=1):
        """Strassendorf (Sinnbild) um (cx, cy)."""
        r = self.r; e = np.array((math.cos(wk), math.sin(wk))); nn = np.array((-e[1], e[0])); self.orte.append((cx, cy, L * 0.9))
        for s in np.arange(-L + 8, L - 8, 13.0):
            for sd in (-1, 1):
                if r.random() < 0.22: continue
                w_, d_, hh = r.uniform(7.5, 10.0), r.uniform(10, 15), r.uniform(4.6, 6.4); p = np.array((cx, cy)) + e * (s + r.uniform(-2, 2)) + nn * sd * (2.6 + d_ / 2 + r.uniform(1.5, 4.0))
                hs, kk = SW.stadthaus(r, w_, d_, hh, np.array(((0.74, 0.44, 0.34), (0.66, 0.38, 0.30), (0.84, 0.80, 0.70), (0.70, 0.42, 0.34), (0.80, 0.74, 0.62))[int(r.integers(5))]) * r.uniform(0.9, 1.05), ((0.52, 0.28, 0.20), (0.34, 0.33, 0.36), (0.46, 0.25, 0.19))[int(r.integers(3))])
                M_ = I.tr(p[0], p[1], hz(p[0], p[1])) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)); I.add(g, hs, M_); self.kamine += [tuple((M_ @ np.array((*q, 1.0)))[:3]) for q in kk]
        if kirche_: k = np.array((cx, cy)) + nn * 26.0; I.add(g, kirche(), I.tr(k[0], k[1], hz(k[0], k[1])) @ I.rz(wk) @ I.sc(0.8, 0.8, 0.8))
        for i in range(22): a_ = r.uniform(0, 6.28); d_ = r.uniform(20, L * 0.9); self.laub.append((cx + math.cos(a_) * d_, cy + math.sin(a_) * d_, r.uniform(0.8, 1.2)))

    def _welt(self):
        R, r = self.R, self.r; g = Geo(); self.kamine = []; self.obst = []; self.laub = []; self.pappel = []; self.weide = []; self.sch_b = []
        X = np.arange(KERN[0], KERN[2] + 1, 4.0); Y = np.arange(KERN[1], KERN[3] + 1, 4.0); Q, C = gitter(g, X, Y, rand=8); qt(g, Q, C)
        X = np.arange(-3840.0, 3841.0, 32.0); Q, C = gitter(g, X, X); m = Q[:, :, 0].mean(1); n = Q[:, :, 1].mean(1); ok = ~((m > KERN[0]) & (m < KERN[2]) & (n > KERN[1]) & (n < KERN[3])); qt(g, Q[ok], C[ok])
        pfl = (0.44, 0.42, 0.38); band3(g, STRASSE[(STRASSE[:, 0] > -3300) & (STRASSE[:, 0] < 3300)], 7.0, pfl, 0.10, r); band3(g, QUER[np.abs(QUER[:, 1]) < 3000], 5.0, (0.45, 0.41, 0.34), 0.11, r)
        # Geluveld: Haeuser an der Strasse Menin–Ypern und an der Querstrasse, Kirche, Schloss mit Park, Muehle
        self.orte += [(KIRCHE[0], KIRCHE[1], 26.0), (SCHLOSS[0], SCHLOSS[1], 34.0), (-330.0, 22.0, 9.0)]; self.dorf = p3(-330.0, 22.0, 9.0)
        def zeile(P, s0, s1, tiefe=1.0):
            Lp = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
            for sd in (-1, 1):
                s = s0
                while s < s1:
                    w_ = r.uniform(7.0, 10.5); d_ = r.uniform(9.5, 14.0); hh = r.uniform(4.4, 7.2); x, y, wk = auf_linie(P, s + w_ / 2); nx, ny = -math.sin(wk), math.cos(wk); ab = 3.5 + 2.5 + d_ / 2 + r.uniform(0.3, 2.0)
                    px, py = x + nx * sd * ab, y + ny * sd * ab; s += w_ + r.uniform(0.4, 4.5)
                    if r.random() < 0.10 or any((px - a) ** 2 + (py - b) ** 2 < (c + 5.0) ** 2 for a, b, c in self.orte) or px > -262: continue
                    hs, kk = SW.stadthaus(r, w_, d_, hh, np.array(((0.70, 0.42, 0.33), (0.64, 0.37, 0.30), (0.86, 0.82, 0.72), (0.74, 0.46, 0.36), (0.80, 0.74, 0.62), (0.60, 0.36, 0.30))[int(r.integers(6))]) * r.uniform(0.9, 1.05), ((0.52, 0.28, 0.20), (0.34, 0.33, 0.36), (0.46, 0.25, 0.19))[int(r.integers(3))])
                    M_ = I.tr(px, py, hz(px, py)) @ I.rz(wk + (math.pi / 2 if sd < 0 else -math.pi / 2)); I.add(g, hs, M_); self.kamine += [tuple((M_ @ np.array((*q, 1.0)))[:3]) for q in kk]; self.orte.append((px, py, 6.5))
                    if r.random() < 0.5: self.obst.append((px + nx * sd * (d_ / 2 + r.uniform(5, 12)), py + ny * sd * (d_ / 2 + r.uniform(5, 12))))
        sL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(STRASSE, axis=0).T))]); s_a = float(np.interp(-560.0, STRASSE[:, 0], sL)); s_b = float(np.interp(-262.0, STRASSE[:, 0], sL)); zeile(STRASSE, s_a, s_b)
        qL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(QUER, axis=0).T))]); zeile(QUER, float(np.interp(-170.0, QUER[:, 1], qL)), float(np.interp(-14.0, QUER[:, 1], qL))); zeile(QUER, float(np.interp(60.0, QUER[:, 1], qL)), float(np.interp(200.0, QUER[:, 1], qL)))
        I.add(g, kirche(), I.tr(KIRCHE[0], KIRCHE[1], hz(*KIRCHE)) @ I.rz(0.12)); self.turm = (KIRCHE[0] - 15.0, KIRCHE[1] - 1.8, hz(*KIRCHE) + 40.0)
        I.add(g, schloss(), I.tr(SCHLOSS[0], SCHLOSS[1], hz(*SCHLOSS)) @ I.rz(0.5))
        tx, ty = SCHLOSS[0] + 46.0, SCHLOSS[1] - 34.0; tz = hz(tx, ty) + 0.14; a = np.linspace(0, 2 * math.pi, 25); g.tris([[(tx, ty, tz), (tx + 19 * math.cos(a[i]), ty + 11 * math.sin(a[i]), tz), (tx + 19 * math.cos(a[i + 1]), ty + 11 * math.sin(a[i + 1]), tz)] for i in range(24)], (0.25, 0.31, 0.36)); self.orte.append((tx, ty, 18.0))
        for i in range(70):                                                                                               # Parkbaeume um das Schloss
            a_ = r.uniform(0, 6.28); d_ = r.uniform(36, 105); x, y = SCHLOSS[0] + d_ * math.cos(a_), SCHLOSS[1] + 20 + d_ * math.sin(a_) * 0.85
            if self.frei(x, y, 2.0): self.laub.append((x, y, r.uniform(1.0, 1.5)))
        kast, flg, luk, nabe = muehle(); mz = hz(*MUEHLE); a = np.linspace(0, 2 * math.pi, 21); g.tris([[(MUEHLE[0], MUEHLE[1], mz + 0.9), (MUEHLE[0] + 7 * math.cos(a[i]), MUEHLE[1] + 7 * math.sin(a[i]), mz - 0.4), (MUEHLE[0] + 7 * math.cos(a[i + 1]), MUEHLE[1] + 7 * math.sin(a[i + 1]), mz - 0.4)] for i in range(20)], (0.36, 0.36, 0.22))
        Mm = I.tr(MUEHLE[0], MUEHLE[1], mz + 0.85); I.add(g, kast, Mm); self.m_fluegel = R.mesh(flg); self.nabe = tuple((Mm @ np.array((*nabe, 1.0)))[:3]); self.luken = [tuple((Mm @ np.array((*q, 1.0)))[:3]) for q in luk]; self.muehle = (MUEHLE[0], MUEHLE[1], mz + 7.5)
        # Tabakfeld: stehengebliebene Reihen, Trockengestelle, offener Trockenschuppen
        x0, y0, x1, y1 = TABAK
        for x in np.arange(x0 + 3, x1 - 2, 3.2):
            if int((x - x0) / 3.2) % 5 in (1, 2) or x > x1 - 5.5 or abs(x - (x1 - 26.0)) < 2.4: continue
            for y in np.arange(y0 + 2, y1 - 4, 5.0):
                if abs(x - (x0 + 30)) < 9 and abs(y - (y0 + 46)) < 26: continue
                z = hz(x, y + 2.3); g.box((x - 0.32, y, z - 0.6), (x + 0.32, y + 4.6, z + r.uniform(0.38, 0.62)), np.array((0.30, 0.33, 0.16)) * r.uniform(0.85, 1.15))
        self.gestelle = [(x0 + 30.0, y0 + 26.0 + k * 9.0) for k in range(5)] + [(x0 + 58.0, y0 + 20.0), (x0 + 58.0, y0 + 74.0)]
        for (x, y) in self.gestelle: I.add(g, gestell(r), I.tr(x, y, hz(x, y) - 0.05))
        sx_, sy_ = x0 + 9.0, y1 + 9.0; sz = hz(sx_, sy_); g.box((sx_ - 7, sy_ - 3.5, sz - 1.5), (sx_ + 7, sy_ + 3.5, sz + 0.1), (0.36, 0.32, 0.25))
        for a_ in (-6.6, 0, 6.6):
            for b_ in (-3.1, 3.1): I.limb(g, (sx_ + a_, sy_ + b_, sz), (sx_ + a_, sy_ + b_, sz + 3.2), 0.14, 0.12, HOLZ, 5)
        g.quads([[(sx_ - 7.5, sy_ - 4, sz + 3.2), (sx_ + 7.5, sy_ - 4, sz + 3.2), (sx_ + 7.5, sy_, sz + 5.4), (sx_ - 7.5, sy_, sz + 5.4)], [(sx_ - 7.5, sy_, sz + 5.4), (sx_ + 7.5, sy_, sz + 5.4), (sx_ + 7.5, sy_ + 4, sz + 3.2), (sx_ - 7.5, sy_ + 4, sz + 3.2)]], (0.44, 0.26, 0.20)); g.box((sx_ - 6.4, sy_ - 0.2, sz + 1.6), (sx_ + 6.4, sy_ + 0.2, sz + 3.1), (0.48, 0.35, 0.15))
        self.briten = np.array([(x1 - 2.0 + 1.2 * math.sin(k * 1.3), y0 + 4.0 + k * 2.15) for k in range(40)] + [(x1 - 26.0 + 1.0 * math.sin(k * 2.1), y0 + 8.0 + k * 3.3) for k in range(24)])
        # Gehoefte: in der Mulde beiderseits der Angriffsbahn, um den Rastplatz, im Umland
        for (x, y, a_) in ((42.0, 150.0, 0.3), (158.0, 166.0, 1.9), (112.0, -158.0, 2.6), (-18.0, -176.0, 0.9), (30.0, 290.0, 4.0), (196.0, -300.0, 5.2), (-80.0, 240.0, 2.2), (232.0, 345.0, 1.0), (-120.0, -300.0, 3.3),
                           (790.0, 150.0, 1.2), (1040.0, -18.0, 4.4), (858.0, -196.0, 0.2), (1000.0, 180.0, 2.9), (640.0, 110.0, 5.0), (700.0, -190.0, 3.7), (480.0, 190.0, 0.6), (520.0, -210.0, 2.0), (1130.0, -300.0, 1.4)):
            self._hof(g, x, y, a_)
        for (cx, cy, wk, L, ki) in ((1560.0, -160.0, -0.12, 80.0, True), (-1250.0, 760.0, 0.4, 90.0, True), (300.0, -1250.0, 1.2, 80.0, True), (700.0, 1150.0, 2.0, 90.0, True), (2300.0, 700.0, 0.8, 80.0, True), (-900.0, -1500.0, 0.2, 70.0, True),
                                (1500.0, 1700.0, 0.3, 70.0, False), (2200.0, -1300.0, 1.0, 80.0, True), (-2700.0, 1500.0, 0.5, 80.0, True)) + tuple((b[0], b[1], 0.3 + k, 95.0, True) for k, b in enumerate(BRAND)):
            self._dorf(g, cx, cy, wk, L, ki)
        for k in range(260):
            x, y = r.uniform(-3000, 3000), r.uniform(-3000, 3000)
            if self.frei(x, y, 34.0): self._hof(g, x, y, r.uniform(0, 6.28), einfach=not (KERN[0] - 150 < x < KERN[2] + 150 and KERN[1] - 250 < y < KERN[3] + 250) or k % 3 > 0)
        # Hecken: um Hoefe und an Feldgrenzen (die Angriffsbahn bleibt frei), Kopfweiden am Bach, Allee an der Strasse
        for (P, hh) in (([(215, -300), (212, -126)], 1.0), ([(212, 126), (220, 300)], 1.0), ([(-44, -260), (-40, -124)], 1.0), ([(-40, 124), (-48, 270)], 1.0), ([(-60, 126), (228, 122)], 1.1), ([(-56, -124), (232, -126)], 1.1), ([(130, 190), (128, 420)], 1.0),
                        ([(-170, -126), (-60, -124)], 1.0), ([(-160, 124), (-60, 126)], 1.0), ([(300, 126), (480, 130)], 1.0), ([(300, -128), (470, -122)], 1.0), ([(x0 - 6, y0 - 5), (x1 + 5, y0 - 5)], 0.9), ([(x0 - 5, y1 + 5), (x1 + 6, y1 + 5)], 0.9),
                        ([(LAGER[0] - 14, LAGER[1] - 12), (LAGER[0] - 16, LAGER[3] + 14), (LAGER[2] - 40, LAGER[3] + 16)], 1.0), ([(LAGER[2] + 14, LAGER[1] + 30), (LAGER[2] + 14, LAGER[3] + 14)], 1.0)):
            self._hecke(g, P, hh)
        for k in range(170):
            x, y = r.uniform(KERN[0] - 300, KERN[2] + 300), r.uniform(KERN[1] - 400, KERN[3] + 400); w = float(r.choice([0.33, 0.33 + math.pi / 2])) + r.uniform(-0.1, 0.1); L = r.uniform(40, 130)
            if r.random() < 0.35:
                for s in np.arange(0, L, 8.0):
                    px, py = x + math.cos(w) * s, y + math.sin(w) * s
                    if self.frei(px, py, 3.0): self.pappel.append((px, py, r.uniform(0.85, 1.15)))
            else: self._hecke(g, [(x, y), (x + math.cos(w) * L, y + math.sin(w) * L)], r.uniform(0.8, 1.2))
        bL = float(np.hypot(*np.diff(BACH, axis=0).T).sum())
        for s in np.arange(0, bL, 13.0):
            x, y, w = auf_linie(BACH, s + r.uniform(-3, 3)); sd = 1 if int(s / 13) % 2 else -1; x += -math.sin(w) * sd * 3.4; y += math.cos(w) * sd * 3.4
            if abs(y - sy(x)) > 9 and not (-118 < y < 118 and int(s / 13) % 3): self.weide.append((x, y, r.uniform(0.85, 1.15)))
        for s in np.arange(float(np.interp(-2600.0, STRASSE[:, 0], sL)), float(np.interp(2900.0, STRASSE[:, 0], sL)), 14.0):
            x, y, w = auf_linie(STRASSE, s)
            for sd in (-1, 1):
                px, py = x - math.sin(w) * sd * 7.2, y + math.cos(w) * sd * 7.2
                if -560 < px < -262 or r.random() < 0.12 or abs(px - float(np.interp(py, QUER[:, 1], QUER[:, 0]))) < 8 or (GRAB_X - 6 < px < GRAB_X + 22 and sd < 0): continue
                self.pappel.append((px, py, r.uniform(0.9, 1.2)))
        # Graeber an der Strasse (Suedseite): Erdhuegel, Holzkreuz, darauf ein Helm
        self.graeber = []
        for k in range(6):
            x = GRAB_X + k * 2.7; y = sy(x) - 7.6 - 0.25 * math.sin(k * 2.0); z = hz(x, y); e = Geo(); e.sphere((0, 0, 0), 1.0, np.array((0.30, 0.24, 0.17)) * r.uniform(0.9, 1.1), 0.0, 10, 6); I.add(g, e, I.tr(x, y - 1.15, z) @ I.sc(0.62, 1.20, 0.34))
            g.box((x - 0.05, y - 0.045, z), (x + 0.05, y + 0.045, z + 1.22), (0.52, 0.43, 0.30)); g.box((x - 0.36, y - 0.04, z + 0.82), (x + 0.36, y + 0.04, z + 0.93), (0.52, 0.43, 0.30))
            kopfzeug(g, I.tr(x, y, z + 1.19) @ I.rz(-math.pi / 2 + r.uniform(-0.5, 0.5)) @ I.ry(r.uniform(-0.12, 0.12)), "pickel"); self.graeber.append((x, y, z))
        # Kleinigkeiten: Wagen und Gewehrpyramiden am Rastplatz, Feldkreuz, Viehtraenke, Holzstoesse
        self.pyr = []
        for k in range(20):
            x, y = r.uniform(LAGER[0] + 8, LAGER[2] - 8), r.uniform(LAGER[1] + 8, LAGER[3] - 8); self.pyr.append((x, y)); z = hz(x, y)
            for j in range(4): a_ = j * math.pi / 2 + 0.4; I.limb(g, (x + 0.42 * math.cos(a_), y + 0.42 * math.sin(a_), z), (x + 0.03 * math.cos(a_), y + 0.03 * math.sin(a_), z + 1.2), 0.024, 0.014, (0.26, 0.17, 0.10), 5)
        self.wagen = []
        for k in range(5): x = LAGER[0] + 18 + k * 13.0; y = sy(x) + 10.5; LF.wagen(g, x, y, math.pi + 0.05 * math.sin(k), r, "plane" if k % 2 else "kisten", pferde=2 if k < 3 else 0); self._heben(g, x, y); self.wagen.append((x, y))
        x, y = 128.0, -27.0; z = hz(x, y); g.box((x - 0.09, y - 0.09, z), (x + 0.09, y + 0.09, z + 3.4), (0.30, 0.22, 0.14)); g.box((x - 0.7, y - 0.07, z + 2.55), (x + 0.7, y + 0.07, z + 2.72), (0.30, 0.22, 0.14)); g.box((x - 0.5, y - 0.4, z), (x + 0.5, y + 0.4, z + 0.5), (0.55, 0.53, 0.50))
        self.m_welt = R.mesh(g); print('Welt: %d Dreiecke' % (sum(len(a) for a in g.p) // 3))
        # Horizont: dunstige Baumkulisse
        k = Geo(); heimat.kamm(k, (0, 0), 3700.0, 0, 360, lambda az: 30.0 + 16.0 * math.sin(az * 0.21) + 9.0 * math.sin(az * 0.83 + 1.0) + 5.0 * math.sin(az * 2.9), (0.36, 0.40, 0.42), n=540, fuss=-40.0, col_oben=(0.52, 0.56, 0.60)); self.m_kul = R.mesh(k); self.m_decke = R.mesh(heimat.wolken(11, 80, 0.32, 1.5))
        # Nebelschicht: gewelltes Netz, wird mehrfach uebereinander gezeichnet
        n = Geo(); X = np.arange(-2700.0, 2701.0, 36.0); XX, YY = np.meshgrid(X, X); Z = 1.5 * (RS(XX, YY, 170.0, 71) - 0.5) + 1.0 * (RS(XX, YY, 60.0, 72) - 0.5); P = np.stack([XX, YY, Z], -1); C = (0.96 + 0.06 * RS(XX, YY, 240.0, 73))[..., None] * np.ones(3)
        qt(n, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3), np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)); self.m_nebel = R.mesh(n)
    def _heben(self, g, x, y, rad=6.0):
        """Das zuletzt mit z = 0 eingefuegte Teil (LF.wagen) auf Gelaendehoehe heben."""
        g.p[-1] = g.p[-1] + np.array((0, 0, hz(x, y) + 0.02), np.float32)

    def _baeume(self):
        R, r = self.R, self.r
        for k in range(2600):                                                                                             # Einzelbaeume, Baumgruppen (im Kernbereich dichter)
            x, y = (r.uniform(-3300, 3300), r.uniform(-3300, 3300)) if k < 1700 else (r.uniform(KERN[0] - 200, KERN[2] + 300), r.uniform(KERN[1] - 300, KERN[3] + 300))
            if self.frei(x, y, 4.0): self.laub.append((x, y, r.uniform(0.8, 1.35)))
        for (cx, cy, rx_, ry_, n) in ((-1250.0, 1250.0, 420.0, 300.0, 520), (900.0, 1800.0, 380.0, 260.0, 380), (-400.0, -1900.0, 450.0, 280.0, 420), (2300.0, -500.0, 300.0, 380.0, 380), (-2500.0, -1500.0, 400.0, 400.0, 380), (360.0, 620.0, 70.0, 50.0, 40), (-620.0, -330.0, 60.0, 50.0, 34)):   # Waelder
            for k in range(n):
                a_ = r.uniform(0, 6.28); d_ = math.sqrt(r.random()); x, y = cx + rx_ * d_ * math.cos(a_), cy + ry_ * d_ * math.sin(a_)
                if self.frei(x, y, 2.0): self.laub.append((x, y, r.uniform(1.0, 1.6)))
        for (x, y) in self.obst:
            if self.frei(x, y, 1.0): self.laub.append((x, y, r.uniform(0.5, 0.7)))
        def inst(L):
            A = np.array(L); return np.concatenate([A[:, :2], H(A[:, 0], A[:, 1])[:, None] - 0.15, A[:, 2:3], np.clip(1.0 + r.normal(0, 0.09, (len(A), 3)), 0.78, 1.22)], 1).astype(np.float32)
        def krone(c0, hh, rr, n, rs):
            g = Geo(); I.limb(g, (0, 0, 0), (rs.uniform(-0.2, 0.2), rs.uniform(-0.2, 0.2), hh), 0.26, 0.15, (0.27, 0.21, 0.15), 6)
            for k in range(n):
                a = rs.uniform(0, 6.283); d = rs.uniform(0.0, 0.75) * rr; z = hh + rs.uniform(-0.25, 0.9) * rr; s = rs.uniform(0.5, 0.72) * rr; b = Geo(); b.sphere((0, 0, 0), 1.0, np.array(c0) * (0.80 + 0.45 * (z - hh + 0.25 * rr) / (1.15 * rr)) * rs.uniform(0.92, 1.08), 0.0, 7, 5)
                I.add(g, b, I.tr(d * math.cos(a), d * math.sin(a), z) @ I.sc(s, s, s * 0.82))
            return g
        A = inst(self.laub); self.m_laub = []; farben = ((0.47, 0.37, 0.14), (0.34, 0.37, 0.16), (0.54, 0.31, 0.12), (0.27, 0.33, 0.15), (0.50, 0.42, 0.17))                 # Ende Oktober: gelb, braun, noch etwas Gruen
        for v in range(5): self.m_laub.append(R.mesh(krone(farben[v], 4.6, 3.1, 7, np.random.default_rng(40 + v)), instances=A[v::5]))
        pg = Geo(); I.limb(pg, (0, 0, 0), (0, 0, 4.0), 0.22, 0.16, (0.27, 0.21, 0.15), 6)
        for (z, sx_, sz_) in ((7.0, 1.5, 4.2), (11.5, 1.25, 4.4), (15.0, 0.8, 2.6)): b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.50, 0.44, 0.16)) * (0.8 + z * 0.02), 0.0, 7, 5); I.add(pg, b, I.tr(0, 0, z) @ I.sc(sx_, sx_, sz_))
        self.m_pappel = R.mesh(pg, instances=inst(self.pappel))
        wg = Geo(); I.limb(wg, (0, 0, 0), (0.1, 0, 2.3), 0.42, 0.34, (0.30, 0.25, 0.19), 7); wg.sphere((0.1, 0, 2.45), 0.55, (0.28, 0.23, 0.17), 0.0, 7, 4); rs = np.random.default_rng(3)
        for k in range(11): a = k * 0.571 * 2 + rs.uniform(-0.2, 0.2); e = rs.uniform(0.5, 1.1); I.limb(wg, (0.1, 0, 2.5), (0.1 + 1.9 * math.cos(a) * math.cos(e), 1.9 * math.sin(a) * math.cos(e), 2.5 + 2.6 * math.sin(e)), 0.05, 0.02, (0.52, 0.44, 0.20), 4)
        b = Geo(); b.sphere((0, 0, 0), 1.0, (0.46, 0.44, 0.20), 0.0, 7, 5); I.add(wg, b, I.tr(0.1, 0, 4.1) @ I.sc(1.9, 1.9, 1.25)); self.m_weide = R.mesh(wg, instances=inst(self.weide))
        sg = Geo()                                                                                                        # Schattenwerfer (nur fuer R.sonne): Kronen im Kernbereich, Hecken
        for (x, y, s) in self.laub + [(p[0], p[1], 1.6) for p in self.pappel]:
            if KERN[0] - 100 < x < KERN[2] + 200 and KERN[1] - 200 < y < KERN[3] + 200: z = hz(x, y); b = Geo(); b.sphere((0, 0, 0), 1.0, (0, 0, 0), 0.0, 6, 4); I.add(sg, b, I.tr(x, y, z + 6.0 * s) @ I.sc(3.0 * s, 3.0 * s, 3.4 * s)); sg.box((x - 0.2, y - 0.2, z), (x + 0.2, y + 0.2, z + 5 * s), (0, 0, 0))
        self.m_sch = R.mesh(sg)

    def _leute(self):
        r = np.random.default_rng(1028); D = self.lager = Daten(); Z = []                                                # Rastplatz: Gruppen um die spaeteren Feuerstellen
        while len(Z) < 60:
            x, y = r.uniform(LAGER[0] + 5, LAGER[2] - 5), r.uniform(LAGER[1] + 5, LAGER[3] - 5)
            if all(math.hypot(x - a, y - b) > 10.3 for a, b in Z) and all(math.hypot(x - a, y - b) > 3.5 for a, b in self.pyr): Z.append((x, y))
        self.feuer = np.array(Z); P = []; W = []
        for (cx, cy) in Z:
            n = int(r.integers(12, 17))
            for k in range(n):
                a = 2 * math.pi * k / n + r.uniform(-0.15, 0.15); d = r.uniform(1.9, 2.6) if k % 3 else r.uniform(3.2, 4.6); x, y = cx + d * math.cos(a), cy + d * math.sin(a)
                if all(math.hypot(x - a_, y - b_) > 0.9 for a_, b_ in self.pyr): P.append((x, y)); W.append(a + math.pi + r.uniform(-0.3, 0.3))
        D.P = np.array(P); n = len(P); D.z = H(D.P[:, 0], D.P[:, 1]); D.wk = (np.round(np.array(W) / (math.pi / 3)).astype(int)) % 6; u = r.random(n); D.tag = np.where(u < 0.42, 0, np.where(u < 0.86, 1, 2)); u2 = r.random(n)          # 0 sitzt, 1 steht, 2 liegt
        D.abend = np.where(D.tag == 0, 0, np.where(u2 < 0.25, 0, 2)); D.gr = r.uniform(0.94, 1.06, n); D.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14) * r.uniform(0.9, 1.1, (n, 1)); D.t_hoch = 374.35 + r.uniform(0.0, 0.9, n); D.h = r.random(n)
        self.sk_lager = D.P
        K = self.kol = Daten(); K.a = np.repeat(np.arange(170), 4) * 1.25 + r.uniform(-0.08, 0.08, 680); K.b = (np.tile(np.arange(4), 170) - 1.5) * 0.92 + r.uniform(-0.06, 0.06, 680); K.gr = r.uniform(0.94, 1.06, 680); K.tint = np.clip(1.0 + r.normal(0, 0.05, (680, 3)), 0.86, 1.14)
        self.sL = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(STRASSE, axis=0).T))])
        # Gefecht: hintere Gruppe (liegt hinter dem Huegel, steht auf, geht bis ueber die Kuppe), vordere Wellen (Mulde/Hang), die Pickelhauben von hinten
        def gruppe(n): d = Daten(); d.n = n; d.gr = r.uniform(0.94, 1.06, n); d.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14) * r.uniform(0.88, 1.04, (n, 1)); d.h = r.random(n); d.h2 = r.random(n); d.ph = r.random(n); return d
        A = self.hinten = gruppe(660); row = np.repeat(np.arange(6), 110); c = np.tile(np.arange(110), 6); A.x0 = 362.0 + row * 6.0 + r.uniform(-0.7, 0.7, 660); A.y = -66.0 + c * 1.2 + r.uniform(-0.3, 0.3, 660) + 0.6 * (row % 2); A.row = row
        A.tup = T_AUF + row * 0.10 + r.uniform(0.0, 0.55, 660); A.v = r.uniform(2.7, 3.3, 660); A.xh = 327.0 + row * 6.4 + r.uniform(-1.6, 1.6, 660); A.tf = np.full(660, 1e9); ix = np.argsort(-(row + r.uniform(0, 2.2, 660)))[:89]; A.tf[ix] = T_FEUER + 0.15 + r.uniform(0, 1.0, 89) ** 1.3 * 2.2
        A.kn = A.h2 < 0.62
        F = self.vorn = gruppe(500); wl = np.repeat(np.arange(4), 125); c = np.tile(np.arange(125), 4); F.x0 = np.array((128.0, 168.0, 208.0, 248.0))[wl] + r.uniform(-4, 4, 500); F.y = -93.0 + c * 1.5 + r.uniform(-0.5, 0.5, 500); F.v = r.uniform(2.3, 2.9, 500)
        F.tf = np.full(500, 1e9); ix = r.permutation(500)[:260]; F.tf[ix] = 427.5 + r.uniform(0, 1, 260) ** 0.85 * 10.6 + wl[ix] * 0.25; F.tl = np.where(F.tf > 1e8, 432.0 + r.uniform(0, 6.0, 500), 1e9)
        Pk = self.pickel = gruppe(190); ln = np.repeat(np.arange(2), 95); c = np.tile(np.arange(95), 2); Pk.x0 = 441.0 + ln * 7.0 + r.uniform(-0.8, 0.8, 190); Pk.y = -70.0 + c * 1.5 + r.uniform(-0.3, 0.3, 190) + 0.7 * ln; Pk.xh = Pk.x0 - 44.0 + r.uniform(-1.2, 1.2, 190); Pk.v = r.uniform(3.2, 3.6, 190); Pk.ln = ln
        self.wenzl = (373.6, -9.0, hz(373.6, -9.0)); self.fuehrer = (371.2, -8.0, hz(371.2, -8.0)); frei_ = (np.hypot(A.x0 - 372.8, A.y + 8.6) < 3.0) & (A.row < 4); A.x0[frei_] += 400.0                    # Platz fuer die Lupenfiguren (diese Maenner fehlen)
        A.weg = A.x0 > 700.0; self.schreiber = (380.4, 22.0, hz(380.4, 22.0)); fr2 = np.hypot(A.x0 - 380.4, A.y - 22.0) < 1.9; A.weg |= fr2; A.weg |= np.abs(A.y + 3.0) < 0.8; A.tint = A.tint * 0.80                 # Gasse fuer den Melder; feldgrau dunkel gegen den hellen Dunst
        # Sanitaeter am Abend: Wege (Start, Ziel), Tragen und Einzelne mit Laterne
        self.sani = [((350.0, -17.0), (316.0, -3.0), 0.0), ((320.0, 23.0), (347.0, 13.0), 3.0), ((354.0, 25.0), (326.0, 31.0), 6.0), ((314.0, -11.0), (341.0, -21.0), 0.0), ((140.0, -60.0), (40.0, -30.0), 5.0), ((300.0, -50.0), (352.0, -12.0), 9.0), ((90.0, 70.0), (180.0, 30.0), 2.0)]
        self.sani_e = [((326.0, -26.0), (346.0, 2.0), 2.0), ((312.0, 22.0), (338.0, 34.0), 5.0), ((342.0, 10.0), (306.0, -22.0), 1.0), ((210.0, -20.0), (160.0, 48.0), 4.0), ((60.0, 10.0), (-20.0, 40.0), 0.0), ((318.0, 44.0), (286.0, 70.0), 6.0), ((-60.0, -40.0), (-120.0, 0.0), 3.0)]
        self.kniender = (338.6, 6.2)                                                                                       # Lupe am Schluss: Sanitaeter kniet bei einem Gefallenen

    def _bewegtes(self):
        R = self.R; r = np.random.default_rng(77); Z = lambda n: np.zeros((n, 7), np.float32)
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 8, 6); self.m_rauch = R.mesh(d); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.42, 0.22), 3.2, 8, 6); self.m_blitz = R.mesh(fl); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.5), 3.0, 8, 6); self.m_blitz_w = R.mesh(fl)
        la = Geo(); la.sphere((0, 0, 0), 0.5, (1.0, 0.78, 0.40), 4.0, 8, 6); self.m_laterne = R.mesh(la); fe = Geo(); fe.revolve([(0.0, 0.0), (0.30, 0.05), (0.22, 0.35), (0.05, 0.80), (0.0, 0.95)], 7, (1.0, 0.55, 0.16), 3.0); self.m_flamme = R.mesh(fe)
        sc = Geo(); a = np.linspace(0, 2 * math.pi, 25)
        for j, rr in enumerate(np.linspace(1.0, 0.06, 26) ** 1.25): sc.tris([[(0, 0, j * 0.004), (rr * math.cos(a[i]), rr * math.sin(a[i]), j * 0.004), (rr * math.cos(a[i + 1]), rr * math.sin(a[i + 1]), j * 0.004)] for i in range(24)], (1.0, 0.55, 0.22), 1.0)
        self.m_schein = R.mesh(sc)
        hz_ = Geo()
        for k in range(5): a_ = k * 1.257; I.limb(hz_, (0.42 * math.cos(a_), 0.42 * math.sin(a_), 0.04), (-0.1 * math.cos(a_), -0.1 * math.sin(a_), 0.30), 0.05, 0.04, (0.20, 0.14, 0.09), 5)
        self.m_holz = R.mesh(hz_, instances=np.concatenate([self.feuer, H(self.feuer[:, 0], self.feuer[:, 1])[:, None], np.ones((len(self.feuer), 4))], 1).astype(np.float32))
        flg = LB.doppeldecker(); kr = Geo()                                                                              # Eisernes Kreuz (Tatzenkreuz) auf weissem Feld: auf dem Oberfluegel und UNTER dem Unterfluegel, am Seitenruder
        def tatze(cx, cy, z, s, nz):
            q = []
            for k in range(4):
                a_ = k * math.pi / 2; c, s_ = math.cos(a_), math.sin(a_); P = [(0.0, 0.0), (1.0, -0.62), (1.0, 0.62)]; q.append([(cx + s * (px * c - py * s_), cy + s * (px * s_ + py * c), z) for px, py in (P if nz > 0 else P[::-1])])
            return q
        for y in (-4.3, 4.3):
            kr.box((-0.15, y - 0.82, 1.802), (1.45, y + 0.82, 1.812), (0.93, 0.92, 0.88)); kr.tris(tatze(0.65, y, 1.824, 0.72, 1), (0.04, 0.04, 0.05)); kr.box((-0.15, y - 0.82, -0.012), (1.45, y + 0.82, -0.002), (0.93, 0.92, 0.88)); kr.tris(tatze(0.65, y, -0.024, 0.72, -1), (0.04, 0.04, 0.05))
        I.add(flg, kr); self.m_flug = R.mesh(flg); pr = Geo(); pr.revolve([(0.0, 0.0), (1.25, 0.0)], 14, (0.5, 0.45, 0.35)); self.m_prop = R.mesh(pr)
        self.NG = 12; self.m_paar = []; self.m_ross = []
        for k in range(self.NG):
            ph = 2 * math.pi * k / self.NG; pg = Geo()
            for sy_, cc, dd in ((-0.45, (0.36, 0.26, 0.17), 0.0), (0.45, (0.22, 0.16, 0.12), 1.1)): I.put(pg, LB.pferd(cc, geschirr=True, gang=ph + dd), 0.0, sy_, 0.03 * abs(math.sin(ph + dd)))
            self.m_paar.append(R.mesh(pg)); self.m_ross.append(R.mesh(LB.pferd((0.24, 0.17, 0.12), gang=ph)))
        self.m_kueche0 = R.mesh(feldkueche()); fk = feldkueche(); I.put(fk, kerl("sitz", gewehr=False, gepaeck=False), 0.86, 0.0, 1.47); self.m_kueche = R.mesh(fk)
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, r, "plane", pferde=0); I.put(wg, LF.mann(sitz=True, col=(0.30, 0.27, 0.24), hut=(0.25, 0.22, 0.2)), 1.2, 0.0, 1.9); self.m_karren = R.mesh(wg)
        self.m_reiter = R.mesh(LB.reiter(LF.mann(sitz=True, gepaeck=False, gewehr=False)))
        self.vog = [[R.mesh(LB.vogel(k * math.pi / 4, a), instances=Z(60)) for a in (True, False)] for k in range(8)]; self.vP = (r.uniform(0, 6.3, 60), r.uniform(0.5, 1.3, 60), r.uniform(-7, 7, 60), r.uniform(0, 6.3, 60), r.uniform(0.8, 1.2, 60))
        KF = ((0.86, 0.84, 0.78), (0.32, 0.20, 0.14), (0.20, 0.18, 0.17)); self.kO = np.array([(40.0 + r.uniform(-40, 40), -230.0 + r.uniform(-40, 40)) for _ in range(9)] + [(690.0 + r.uniform(-30, 30), 40.0 + r.uniform(-30, 30)) for _ in range(7)] + [(990.0 + r.uniform(-25, 25), -160.0 + r.uniform(-25, 25)) for _ in range(6)])
        self.h_kuehe = LB.Herde(R, lambda v, kopf, gang, amp: LB.kuh(kopf, gang, amp, farbe=KF[v]), len(self.kO), r, farben=3, tempo=0.6, schritt=0.95, T=(16.0, 34.0), streu=4.0, gr=(0.94, 1.06), kopf_geh=0.3, schau=0.2)
        self.h_ross = LB.Herde(R, lambda v, kopf, gang, amp: LB.pferd(((0.30, 0.20, 0.13), (0.44, 0.32, 0.20))[v], kopf, gang, amp=amp), 4, r, farben=2, tempo=0.8, schritt=1.2, T=(18.0, 36.0), streu=5.0, gr=(0.95, 1.03), kopf_geh=0.25, schau=0.3)
        self.m_trage = [R.mesh(trage(k / 8.0)) for k in range(8)]; self.m_sani = [R.mesh(kerl("geh", k / 8.0, gewehr=False, gepaeck=False, binde=True)) for k in range(8)]; self.m_sani_k = R.mesh(kerl("knie", gewehr=False, gepaeck=False, binde=True, k=0.0))
        self.wegl = None

    # -------------------------------------------------------------------------------------------- Licht
    #          Sonne/Mond-Richtung      Sonnenfarbe          Himmelslicht         Bodenlicht           Horizont/Dunst       Zenit                Sterne Decke Kulisse Dunst
    LICHT = {"tag": ((-0.45, -0.66, 0.44), (1.45, 1.22, 0.92), (0.42, 0.48, 0.60), (0.26, 0.26, 0.27), (0.72, 0.75, 0.80), (0.48, 0.55, 0.68), 0.0, 0.60, 1.0, 0.00034),
             "abend": ((-0.93, -0.28, 0.13), (0.90, 0.50, 0.26), (0.40, 0.42, 0.56), (0.23, 0.22, 0.24), (0.62, 0.42, 0.36), (0.17, 0.22, 0.40), 0.15, 0.30, 0.55, 0.00040),
             "nacht": ((0.42, -0.50, 0.62), (0.50, 0.58, 0.82), (0.22, 0.26, 0.42), (0.09, 0.10, 0.14), (0.085, 0.085, 0.13), (0.016, 0.026, 0.064), 0.9, 0.0, 0.10, 0.00038),
             "nebel": ((0.86, -0.30, 0.36), (1.30, 1.04, 0.76), (0.60, 0.64, 0.76), (0.37, 0.37, 0.39), (0.78, 0.74, 0.72), (0.50, 0.58, 0.72), 0.0, 0.35, 0.12, 0.0011),
             "danach": ((-0.95, -0.22, 0.14), (1.05, 0.64, 0.40), (0.80, 0.76, 0.82), (0.45, 0.43, 0.44), (0.70, 0.56, 0.50), (0.30, 0.34, 0.52), 0.05, 0.45, 0.8, 0.00060)}
    def licht(self, art, hell=1.0):
        """art: tag (28.10., grauer Herbsttag) | abend | nacht | nebel (Morgen des 29.10.; hell 0..1 = Daemmerung -> Tag) | danach (Abend des 29.10.)."""
        sd, sc, sk, gn, fo, ze, st, self.decke, self.kul, self.fogd = self.LICHT[art]; self.art = art; k = hell if art == "nebel" else 1.0; b = np.array((0.80, 0.90, 1.12)) * (1 - k) + k                 # frueh: blaeulich
        self.R.env = dict(sunDir=sd, sunCol=tuple(np.array(sc) * k), skyCol=tuple(np.array(sk) * (0.32 + 0.68 * k) * b), gndCol=tuple(np.array(gn) * (0.32 + 0.68 * k) * b), fogCol=tuple(np.array(fo) * (0.30 + 0.70 * k) * b), zenith=tuple(np.array(ze) * (0.28 + 0.72 * k) * b), stars=st)
        if art != "tag": self.R.sonne(())
    def schatten(self, center, radius=420.0):
        if not hasattr(self, "m_sk"): self.m_sk = self.R.mesh(heimat.schattenkoerper([(p[0], p[1], z) for p, z, t in zip(self.lager.P, self.lager.z, self.lager.tag) if t == 1], 1.7))
        self.R.sonne([self.m_welt, self.m_sch, self.m_sk], center=center, radius=radius, soft=1.6, staerke=0.55)

    # -------------------------------------------------------------------------------------------- Hilfen
    def _mesh(self, name, geo, M=None, **kw):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M, **kw)
    def netz(self, pose, kopf="muetze", ph=0.0, ang=math.pi, k=1.0):
        key = (pose, kopf, round(float(ph), 4), round(float(ang), 3), round(float(k), 2))
        if key not in self._m: self._m[key] = self.R.mesh(kerl(pose, ph, kopf, k=k, ang=ang, col=KH if kopf == "brit" else None, gepaeck=pose not in ("ruh", "sitz")), instances=np.zeros((self.CAP, 7), np.float32))
        return key
    def stell(self, key, x, y, z, gr, tint):
        """Exemplare fuer das Netz key vormerken (x, y, z, Groesse, Farbe)."""
        if len(x): self.batch.setdefault(key, []).append(np.concatenate([np.stack([x, y, z, gr], 1), tint], 1))
    def raus(self):
        R = self.R
        for key, L in self.batch.items(): R.draw(R.instances(self._m[key], np.concatenate(L)[:self.CAP]))
        self.batch = {}
    def _frm(self, x, y):
        """Maske: frei von den Kreisen, in denen ausgearbeitete Lupenfiguren stehen."""
        ok = np.ones(len(x), bool)
        for a in getattr(self, "_aus", []) or []: ok &= np.hypot(x - a[0], y - a[1]) > a[2]
        return ok
    def flug(self, ta):
        """Das Flugzeug des Vortags: von Nordosten ueber den Rastplatz (375,9 s genau darueber). -> (x, y, z, Winkel)."""
        cx, cy = (LAGER[0] + LAGER[2]) / 2, (LAGER[1] + LAGER[3]) / 2; d = 30.0 * (ta - 375.9); return (cx - 0.80 * d, cy - 0.60 * d, hz(cx, cy) + 58.0 + 2.0 * math.sin(ta * 0.9), math.atan2(-0.60, -0.80))
    def kueche(self, ta):
        s = 62.0 + 1.25 * (ta - 377.0); x, y, w = auf_linie(IRRWEG, s); return x, y, hz(x, y) + 0.04, w, s
    def kopf(self, ta):
        """Marschkolonne der Nacht: Bogenlaenge der Spitze auf der Strasse."""
        return float(np.interp(560.0, STRASSE[:, 0], self.sL)) - 1.45 * (ta - 384.6)
    def auf_strasse(self, s, q=0.0):
        s = np.asarray(s, float); x = np.interp(s, self.sL, STRASSE[:, 0]); y = np.interp(s, self.sL, STRASSE[:, 1]); x2 = np.interp(s + 2.0, self.sL, STRASSE[:, 0]); y2 = np.interp(s + 2.0, self.sL, STRASSE[:, 1]); tx, ty = (x2 - x) / 2.0, (y2 - y) / 2.0
        return x - ty * q, y + tx * q, np.arctan2(ty, tx)

    # -------------------------------------------------------------------------------------------- Menschen
    def _lager(self, ta, abend):
        D = self.lager; ro = D.abend if abend else D.tag; ok = self._frm(D.P[:, 0], D.P[:, 1])
        kk = np.clip((ta - D.t_hoch) / 0.30, 0, 1) * (1 - np.clip((ta - 377.2 - 0.9 * D.h) / 0.4, 0, 1)); st = np.where(kk < 0.25, 0, np.where(kk < 0.8, 1, 2))
        for w in range(6):
            ang = w * math.pi / 3; mk = (D.wk == w) & ok
            for rolle, pose in ((0, "sitz"), (2, "ruh")):
                m = mk & (ro == rolle); self.stell(self.netz(pose, ang=ang), D.P[m, 0], D.P[m, 1], D.z[m], D.gr[m], D.tint[m] * (np.array((1.75, 1.30, 0.90)) if abend else 1.0))
            if abend: continue
            for s_, (pose, k) in enumerate((("steh", 1.0), ("hoch", 0.45), ("hoch", 1.0))):
                m = mk & (ro == 1) & (st == s_); self.stell(self.netz(pose, ang=ang, k=k), D.P[m, 0], D.P[m, 1], D.z[m], D.gr[m], D.tint[m])
            m = mk & (ro == 1) & (st == 2) & (((ta + 7.0 * D.h) / 1.25) % 1.0 < 0.07) & (ta < 377.2)
            if m.any(): mu = muendung("hoch"); c, s = math.cos(ang), math.sin(ang); self.blitze += [(x + mu[0] * c - mu[1] * s, y + mu[0] * s + mu[1] * c, z + mu[2], 0.20, 1) for x, y, z in zip(D.P[m, 0], D.P[m, 1], D.z[m])]
    def _kolonne(self, ta, cam):
        K = self.kol; R = self.R; s = self.kopf(ta) + K.a; x, y, w = self.auf_strasse(s, K.b); z = H(x, y) + 0.14; k = int(((1.45 * ta / 1.55) % 1.0) * self.NP) % self.NP
        self.stell(self.netz("geh", ph=k / self.NP), x, y, z, K.gr, K.tint); L = []
        for i in range(0, 680, 68): L.append((float(x[i]) - 0.3, float(y[i]) - 0.75, float(z[i]) + 0.95))
        for p in L: R.draw(self.m_laterne, I.place(p[0], p[1], p[2], 0.0, 0.36), lit=0.0)
        L.sort(key=lambda p: (p[0] - cam.target[0]) ** 2 + (p[1] - cam.target[1]) ** 2); R_l = [((p[0], p[1], p[2] + 0.6), 17.0, (2.3, 1.6, 0.8)) for p in L[:4]]
        d = 1.45 * ta
        for (off, q) in ((-9.0, 0.0), (120.0, -3.1)):                                                                      # Offiziere zu Pferd
            rx_, ry_, rw = self.auf_strasse(self.kopf(ta) + off, q); M = I.place(float(rx_), float(ry_), hz(rx_, ry_) + 0.14, float(rw) + math.pi); R.draw(self.m_ross[int(d / 1.7 * self.NG) % self.NG], M); R.draw(self.m_reiter, M)
        for off in (226.0, 240.0):                                                                                        # Fahrzeuge am Schluss
            rx_, ry_, rw = self.auf_strasse(self.kopf(ta) + off, 0.0); an = float(rw) + math.pi; z_ = hz(rx_, ry_) + 0.14; R.draw(self.m_karren, I.place(float(rx_), float(ry_), z_, an)); R.draw(self.m_paar[int(d / 1.7 * self.NG) % self.NG], I.place(float(rx_) + math.cos(an) * 3.25, float(ry_) + math.sin(an) * 3.25, z_, an))
        return R_l
    def _gefecht(self, ta, nur_tote=False, pickel=True):
        NS = self.NS; W = math.pi
        def fallen(d, x, y, m0, kopf="muetze"):                                                                           # Getroffene: zwei Zwischenbilder, dann liegen sie still
            z = H(x, y); dt = ta - d.tf
            for (pose, a, b) in (("fall1", 0.0, 0.2), ("fall2", 0.2, 0.42)):
                m = m0 & (dt >= a) & (dt < b); self.stell(self.netz(pose, kopf), x[m], y[m], z[m], d.gr[m], d.tint[m])
            for v, ang in enumerate((W - 0.5, W, W + 0.45)):
                m = m0 & (dt >= 0.42) & ((d.h * 3).astype(int) == v); self.stell(self.netz("tot", kopf, ang=ang), x[m], y[m], z[m], d.gr[m], d.tint[m] * (1.2 if nur_tote else 1.0))
        A = self.hinten; t2 = A.tup + 0.7; tm = (A.x0 - A.xh) / A.v; x = A.x0 - np.clip(ta - t2, 0, tm) * A.v; y = A.y; z = H(x, y); ok = ~A.weg; tot = ta >= A.tf
        ok = ok & self._frm(x, y)
        fallen(A, x, y, ok & tot)
        if not nur_tote:
            lebt = ok & ~tot; m = lebt & (ta < A.tup); self.stell(self.netz("lieg"), x[m], y[m], z[m], A.gr[m], A.tint[m])
            m = lebt & (ta >= A.tup) & (ta < t2); self.stell(self.netz("knie", k=0.0), x[m], y[m], z[m], A.gr[m], A.tint[m])
            geht = lebt & (ta >= t2) & (ta < t2 + tm); ph = (((A.x0 - x) / 2.3 + A.ph) % 1.0 * NS).astype(int) % NS
            for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", ph=k / NS), x[m], y[m], z[m], A.gr[m], A.tint[m])
            halt = lebt & (ta >= t2 + tm); m = halt & A.kn; self.stell(self.netz("knie"), x[m], y[m], z[m], A.gr[m], A.tint[m]); m = halt & ~A.kn; self.stell(self.netz("lieg"), x[m], y[m], z[m], A.gr[m], A.tint[m])
        F = self.vorn; te = np.minimum(F.tf, F.tl); x = F.x0 - F.v * np.maximum(0.0, np.minimum(ta, te) - T_AUF - 0.8 * F.h); y = F.y; z = H(x, y); tot = ta >= F.tf
        if ta >= T_AUF:                                                                                                    # vorher liegt das ganze Regiment hinter dem Huegel
            fallen(F, x, y, tot)
            if not nur_tote:
                m = ~tot & ((ta >= F.tl) | (ta < T_AUF + 0.8 * F.h)); self.stell(self.netz("lieg"), x[m], y[m], z[m], F.gr[m], F.tint[m]); geht = ~tot & (ta < F.tl) & (ta >= T_AUF + 0.8 * F.h); ph = (((F.x0 - x) / 2.3 + F.ph) % 1.0 * NS).astype(int) % NS
                for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", ph=k / NS), x[m], y[m], z[m], F.gr[m], F.tint[m])
        if pickel and not nur_tote and ta > T_HINTEN - 0.6:
            P = self.pickel; tm = (P.x0 - P.xh) / P.v; x = P.x0 - np.clip(ta - T_HINTEN, 0, tm) * P.v; y = P.y; z = H(x, y); geht = ta < T_HINTEN + tm; ph = (((P.x0 - x) / 2.3 + P.ph) % 1.0 * NS).astype(int) % NS; dk = P.tint * 0.74
            nah_ = self._frm(x, y); geht = geht & nah_
            for k in range(NS): m = geht & (ph == k); self.stell(self.netz("sturm", "pickel", ph=k / NS), x[m], y[m], z[m], P.gr[m], dk[m])
            halt = (ta >= T_HINTEN + tm) & nah_; m = halt & (P.ln == 0); self.stell(self.netz("knie", "pickel"), x[m], y[m], z[m], P.gr[m], dk[m]); m2 = halt & (P.ln == 1); self.stell(self.netz("ziel", "pickel"), x[m2], y[m2], z[m2], P.gr[m2], dk[m2])
            if ta >= T_FEUER:
                f = halt & (((ta - T_FEUER + 1.5 * P.h) / 1.5) % 1.0 < 0.07) & ((ta - T_FEUER + 1.5 * P.h) > 1.5 * P.h)
                self.blitze += [(xx - 1.30, yy + 0.19, zz + (1.0 if l == 0 else 1.42), 0.22, 0) for xx, yy, zz, l in zip(x[f], y[f], z[f], P.ln[f])]
    def _briten(self, ta, feuer):
        Bp = self.briten; n = len(Bp); z = H(Bp[:, 0], Bp[:, 1]); ok = self._frm(Bp[:, 0], Bp[:, 1])
        self.stell(self.netz("lieg", "brit", ang=0.0), Bp[ok, 0], Bp[ok, 1], z[ok], np.ones(ok.sum()), np.ones((ok.sum(), 3)))
        if feuer:
            h = hsh(np.arange(n), 3.0); f = ((ta + 9.0 * h) / 1.7) % 1.0 < 0.05; self.blitze += [(xx + 1.80, yy - 0.07, zz + 0.16, 0.22, 0) for xx, yy, zz in zip(Bp[f, 0], Bp[f, 1], z[f])]
            for i, p in enumerate(self.luken):
                if int(ta * 15) % 2 == i % 2 and math.sin(ta * 1.9 + i * 2.2) > -0.35: self.blitze.append((p[0] + 0.5, p[1], p[2], 0.42, 0))

    # -------------------------------------------------------------------------------------------- Bild
    def bild(self, cam, ta, art, nebel=0.0, fog=None, moment=None, aus=None, weg=None, glut=1.0, lichtk=1.0):
        """Ein Bild der Welt. art wie licht(); nebel 0..1 = Staerke der Nebelschichten; moment = Name der Lupenhandlung, die ausgearbeitet mitgezeichnet wird;
        aus = (x, y, Radius): dort keine Mengenfiguren (Platz fuer die ausgearbeiteten); weg = 0..1 Fortschritt der gezeichneten Angriffslinie."""
        R = self.R; self._cam = cam; self._aus = [] if aus is None else ([aus] if np.ndim(aus[0]) == 0 else list(aus)); self.blitze = []; lichter = []; e = cam.eye; fo = np.array(R.env["fogCol"])
        mo = () if moment is None else ((moment,) if isinstance(moment, str) else tuple(moment)); R.lights = []; R.begin(cam, fog=self.fogd if fog is None else fog)
        R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=self.decke, lit=0.0, depth_write=False); R.draw(self.m_kul, lit=0.0, alpha=self.kul)
        if art in ("nacht", "abend"): self._braende(ta, 1.0 if art == "nacht" else 0.35)
        lichter = [(l[0], l[1], tuple(np.array(l[2]) * lichtk)) for l in self._lichter(ta, art, cam)]; R.lights = lichter[:4]; p = R.prog; L = (R.lights + [((0, 0, 0), 1.0, (0, 0, 0))] * 4)[:4]; Tp = np.zeros(3) if R._auto is None else -R._auto[:3, 3]
        p["pl"].write(np.array([[l[0][0] - Tp[0], l[0][1] - Tp[1], l[0][2] - Tp[2], l[1]] for l in L], "f4").tobytes()); p["plc"].write(np.array([l[2] for l in L], "f4").tobytes())
        R.draw(self.m_welt); R.draw(self.m_nah)
        if art == "nacht": self._brandherde(ta, 1.0)
        for m in self.m_laub: R.draw(m)
        R.draw(self.m_pappel); R.draw(self.m_weide)
        R.draw(self.m_fluegel, I.tr(*self.nabe) @ I.rx(0.5 + (0.22 * ta if art in ("tag", "abend") else 0.0)))
        tg = cam.target; nahb = cam.dist < 900
        if art == "tag":
            self._lager(ta, False); fx, fy, fz, fw = self.flug(ta); M = I.place(fx, fy, fz, fw); R.draw(self.m_flug, M); R.draw(self.m_prop, M @ I.tr(2.36, 0, 0.6) @ I.ry(math.pi / 2), alpha=0.35, depth_write=False)
            d = 1.25 * (ta - 360.0); x, y, w = self.auf_strasse(float(np.interp(340.0, STRASSE[:, 0], self.sL)) + d, -1.6); z = hz(x, y) + 0.14; R.draw(self.m_karren, I.place(float(x), float(y), z, float(w))); R.draw(self.m_paar[int(d / 1.7 * self.NG) % self.NG], I.place(float(x) + math.cos(w) * 3.25, float(y) + math.sin(w) * 3.25, z, float(w)))
            d = 1.6 * (ta - 360.0); x, y, w = self.auf_strasse(float(np.interp(1010.0, STRASSE[:, 0], self.sL)) - d, 1.7); M = I.place(float(x), float(y), hz(x, y) + 0.14, float(w) + math.pi); R.draw(self.m_ross[int(d / 1.7 * self.NG) % self.NG], M); R.draw(self.m_reiter, M)
        if art == "abend":
            self._lager(ta, True); x, y, z, w, s = self.kueche(ta); R.draw(self.m_kueche0 if "kueche" in mo else self.m_kueche, I.place(x, y, z, w)); R.draw(self.m_paar[int(s / 1.7 * self.NG) % self.NG], I.place(x + math.cos(w) * 3.25, y + math.sin(w) * 3.25, z, w))
            lp = (I.place(x, y, z, w) @ np.array((1.72, -0.72, 1.92, 1.0)))[:3]; R.draw(self.m_laterne, I.place(lp[0], lp[1], lp[2], 0.0, 0.34), lit=0.0); ch = (I.place(x, y, z, w) @ np.array((-1.9, 0.0, 3.3, 1.0)))[:3]
            for j in range(6): u = (ta * 0.35 + j / 6.0) % 1.0; R.draw(self.m_rauch, I.place(ch[0] - 1.25 * 2.9 * u * math.cos(w) + 1.0 * u, ch[1] - 1.25 * 2.9 * u * math.sin(w), ch[2] + 3.5 * u, 0.0, 0.25 + 1.3 * u), alpha=0.30 * (1 - u), depth_write=False)
        if art in ("tag", "abend", "danach") and nahb:
            self.h_kuehe.zeichne(ta, lambda i, t: self.kO[i], z=hz, nah=(tg[0], tg[1], 700.0)) if art != "danach" else None
            wx = self.wagen[4]; self.h_ross.zeichne(ta, (lambda i, t: (wx[0] + 16.0 + 7.0 * i, wx[1] + 14.0 + 3.0 * (i % 2))) if art != "danach" else (lambda i, t: (236.0 + 13.0 * i, 78.0 + 6.0 * (i % 2))), z=hz)
        if art == "nacht": lichter_k = self._kolonne(ta, cam)
        if art in ("nebel", "angriff"): self._gefecht(ta); self._briten(ta, art == "angriff" and ta > 427.3)
        if art == "danach": self._gefecht(T_ENDE + 5.0, nur_tote=True); self._sanitaeter(ta)
        self.raus()
        for m_ in mo: getattr(self, "mo_" + m_)(ta, cam)
        if art in ("tag", "nebel", "angriff", "danach"): self._voegel(ta, art)
        if art in ("tag", "abend", "danach") and nahb: self._kaminrauch(ta, tg, 1.0 if art == "tag" else 0.6)
        if art in ("abend",): self._feuer(ta)
        if nebel > 0.004:
            for k in range(240): R.draw(self.m_nebel, I.tr(((k * 53.0 + 0.45 * ta) % 72.0) - 36.0, (k * 29.0) % 36.0 - 18.0, -5.5 + 0.028 * k), alpha=0.0115 * nebel, lit=0.0, depth_write=False, tint=(*np.clip(fo * 1.06, 0, 1), 1.0))
        if weg is not None and weg > 0.0:
            if self.wegl is None: X = np.linspace(398.0, -322.0, 180); Y = -6.0 + 9.0 * np.sin((X - 40.0) / 95.0) + 14.0 * sst(-120.0, -320.0, X); self.wegp = np.stack([X, Y, H(X, Y) + 1.4], 1); self.wegl = R.lines(self.wegp)
            R.line(self.wegl, (1.0, 0.33, 0.27), 9.0, alpha=0.20, emis=1.6, meters=True, to=weg, depth="vorn", vor=0.25); R.line(self.wegl, (1.0, 0.36, 0.28), 2.6, alpha=0.95, emis=2.2, meters=True, to=weg, depth="vorn", vor=0.25)
        if art == "angriff" and 427.4 < ta < T_HINTEN + 1.0: self._leuchtspur(ta)
        e_ = np.asarray(cam.eye, float)
        for (x, y, z, s, rot) in self.blitze: R.draw(self.m_blitz_w if rot == 1 else self.m_blitz, I.place(x, y, z, 0.0, s * (1.0 if cam.dist < 40 else max(1.0, float(np.linalg.norm(e_ - (x, y, z))) / 75.0))), lit=0.0)
        self._aus = []

    def _lichter(self, ta, art, cam):
        tg = cam.target; L = []
        if art == "abend":
            x, y, z, w, s = self.kueche(ta); lp = (I.place(x, y, z, w) @ np.array((1.72, -0.72, 1.92, 1.0)))[:3]; L.append((tuple(lp), 15.0, (2.4, 1.7, 0.85))); F = sorted(self.feuer.tolist(), key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2)
            for i, p in enumerate(F[:3]): fl = 1.0 + 0.10 * math.sin(ta * 5.1 + i * 2.0) + 0.06 * math.sin(ta * 8.3 + i); L.append(((p[0], p[1], hz(*p) + 0.9), 13.0, (1.5 * fl, 0.82 * fl, 0.30 * fl)))
            if math.hypot(tg[0] - x, tg[1] - y) > 60.0: L = L[1:] + [L[0]]
        elif art == "nacht":
            K = self.kol; s = self.kopf(ta) + K.a[::68]; x, y, w = self.auf_strasse(s, K.b[::68]); P = sorted([(float(a) - 0.3, float(b) - 0.75, hz(a, b) + 1.7) for a, b in zip(x, y)], key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2); L = [(p, 17.0, (2.3, 1.6, 0.8)) for p in P[:4]]
        elif art == "danach":
            P = sorted(self._laternen(ta), key=lambda p: (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2); L = [((p[0], p[1], p[2] + 0.3), 15.0, (2.4, 1.7, 0.85)) for p in P[:4]]
        return L
    def _braende(self, ta, k):
        R = self.R
        for i, b in enumerate(BRAND):
            z = hz(*b)
            for (rad, al) in ((120.0, 0.016), (260.0, 0.008)): fl = 1.0 + 0.06 * math.sin(ta * 2.3 + i * 1.7 + rad); R.draw(self.m_schein, I.tr(b[0] + 40.0, b[1], z + 16.0) @ I.ry(math.pi / 2) @ I.sc(rad * 0.62 * fl, rad * 1.7 * fl, 1.0), alpha=al * k, lit=0.0, depth_write=False)
    def _brandherde(self, ta, k):
        R = self.R
        for i, b in enumerate(BRAND):
            z = hz(*b)
            for j in range(7):
                a = j * 0.9 + i; d = 18.0 + 13.0 * (j % 3); fl = 0.75 + 0.25 * math.sin(ta * (3.1 + 0.4 * j) + j * 2.0 + i) + 0.12 * math.sin(ta * 7.7 + j); R.draw(self.m_flamme, I.place(b[0] + d * math.cos(a), b[1] + d * math.sin(a), z + 3.0, 0.0, 1.0) @ I.sc(9.0, 9.0, 15.0 * fl), lit=0.0, emis=k)
            for j in range(8): u = (ta * 0.05 + j / 8.0) % 1.0; R.draw(self.m_rauch, I.place(b[0] - 60.0 * u, b[1] + 30.0 * u, z + 20.0 + 110.0 * u, 0.0, 10.0 + 26.0 * u), alpha=0.22 * (1 - u) * k, depth_write=False, tint=(0.20, 0.13, 0.11, 0.85))
    def _feuer(self, ta):
        R = self.R; R.draw(self.m_holz)
        for i, p in enumerate(self.feuer):
            z = hz(*p); fl = 0.8 + 0.14 * math.sin(ta * 5.1 + i * 2.0) + 0.08 * math.sin(ta * 8.3 + i * 1.3); R.draw(self.m_flamme, I.place(p[0], p[1], z + 0.08, i * 1.0, 1.0) @ I.sc(0.85, 0.85, 0.9 * fl), lit=0.0)
            R.draw(self.m_schein, I.place(p[0], p[1], z + 0.07, 0.0, 5.6 + 0.4 * fl), alpha=0.014, lit=0.0, depth_write=False)
    def _voegel(self, ta, art):
        R = self.R; cx, cy, hh, rad = {"tag": (640.0, 60.0, 34.0, 70.0), "nebel": (330.0, 10.0, 26.0, 60.0), "angriff": (-330.0, 60.0, 48.0, 80.0), "danach": (150.0, 20.0, 30.0, 90.0)}[art]; a0, rr, dz, fz_, sp = self.vP; n = len(a0)
        a = a0 + 0.30 * ta * sp; x = cx + rad * rr * np.cos(a); y = cy + rad * rr * np.sin(a) * 0.8; z = hz(cx, cy) + hh + dz + 2.0 * np.sin(ta * 0.7 + fz_); k = np.round((a + math.pi / 2) / (math.pi / 4)).astype(int) % 8; auf_ = np.sin(ta * 9.0 + fz_) > 0
        for kk in range(8):
            for f in (0, 1):
                m = (k == kk) & (auf_ == (f == 0))
                if m.any(): R.draw(R.instances(self.vog[kk][f], np.concatenate([np.stack([x[m], y[m], z[m], np.full(m.sum(), 1.5)], 1), np.ones((m.sum(), 3))], 1)))
    def _kaminrauch(self, ta, tg, k):
        R = self.R; K = [p for p in self.kamine if (p[0] - tg[0]) ** 2 + (p[1] - tg[1]) ** 2 < 600.0 ** 2][::2][:26]
        for i, p in enumerate(K):
            for j in range(5): u = (ta * 0.14 + j / 5.0 + i * 0.13) % 1.0; R.draw(self.m_rauch, I.place(p[0] + 5.0 * u * u * 3, p[1] + 2.0 * u * u * 3, p[2] + 0.5 + 8.0 * u, 0.0, 0.4 + 2.2 * u), alpha=0.26 * (1 - u) * k, depth_write=False)
    def _leuchtspur(self, ta):
        """Feuer von Muehle und Tabakfeld: kurze Leuchtstriche, die die Bahn entlanglaufen, und Erdspritzer, wo sie einschlagen (keine durchgehenden Linien)."""
        R = self.R
        if not hasattr(self, "spur"):
            r = np.random.default_rng(8); self.spur = []; self.spz = []
            for i in range(40):
                a = self.luken[i % 2] if i % 3 else p3(TABAK[2] - 1.0, TABAK[1] + r.uniform(5, 85), 0.4); x, y = r.uniform(95, 260), r.uniform(-95, 95); e = (x, y, hz(x, y) + 0.3); self.spur.append(R.lines(np.array([a, e]))); self.spz.append(e)
        for i in range(40):
            u = (ta * 1.6 + hsh(i, 2.0) * 7.0) % 2.4                                                                       # 0..1 Flug (0,62 s), danach Pause
            if u < 1.0: R.line(self.spur[i], (1.0, 0.62, 0.40), 1.1, alpha=0.75, emis=2.2, frm=max(0.0, u - 0.035), to=u)
            elif u < 1.55:
                v = (u - 1.0) / 0.55; e = self.spz[i]
                for j in range(3): R.draw(self.m_rauch, I.place(e[0] + 0.25 * j * v * math.cos(i + 2.1 * j), e[1] + 0.25 * j * v * math.sin(i + 2.1 * j), e[2] + (0.9 + 0.3 * j) * v * (1.3 - v), 0.0, 0.10 + 0.32 * v), alpha=0.55 * (1 - v), depth_write=False, tint=(0.36, 0.28, 0.20, 0.9))
    def _laternen(self, ta):
        L = []
        for (a, b, off) in self.sani_e:
            d = 0.85 * (ta - 448.0 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; w = math.atan2(b[1] - a[1], b[0] - a[0]); L.append((x + 0.25 * math.cos(w) + 0.27 * math.sin(w), y + 0.25 * math.sin(w) - 0.27 * math.cos(w), hz(x, y) + 0.62))
        k = self.kniender; L.append((k[0] + 1.25, k[1] + 0.75, hz(*k) + 0.22))
        for (a, b, off) in self.sani: d = 0.8 * (ta - 448.0 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; w = math.atan2(b[1] - a[1], b[0] - a[0]); L.append((x + 1.55 * math.cos(w) - 0.36 * math.sin(w), y + 1.55 * math.sin(w) + 0.36 * math.cos(w), hz(x, y) + 0.62))
        return L
    def _sanitaeter(self, ta):
        R = self.R
        for (a, b, off) in self.sani:
            d = 0.8 * (ta - 448.0 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; R.draw(self.m_trage[int(d / 1.55 * 8) % 8], I.place(x, y, hz(x, y), math.atan2(b[1] - a[1], b[0] - a[0])))
        for (a, b, off) in self.sani_e:
            d = 0.85 * (ta - 448.0 + off); L_ = math.hypot(b[0] - a[0], b[1] - a[1]); u = min(1.0, d / L_); x, y = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u; R.draw(self.m_sani[int(d / 1.55 * 8) % 8], I.place(x, y, hz(x, y), math.atan2(b[1] - a[1], b[0] - a[0])))
        if not self._aus: k = self.kniender; R.draw(self.m_sani_k, I.place(k[0], k[1], hz(*k), 2.2))
        for p in self._laternen(ta): R.draw(self.m_laterne, I.place(p[0], p[1], p[2], 0.0, 0.34 if self._cam.dist > 40 else 0.16), lit=0.0)

    # -------------------------------------------------------------------------------------------- Lupen: ausgearbeitete Figuren, je Bild neu gebaut (reine Funktion der Zeit)
    def _orte(self):
        """Orte der Lupenhandlungen (x, y, Radius ohne Mengenfiguren) und feiner Boden dort."""
        F = self.feuer; c = np.array(((LAGER[0] + LAGER[2]) / 2, (LAGER[1] + LAGER[3]) / 2)); i = int(np.argmin(np.hypot(*(F - (c + (-18.0, -22.0))).T))); j = int(np.argmin(np.hypot(*(F - (c + (24.0, -34.0))).T)))
        bx, by = self.briten[16:20].mean(0); self.MO = dict(schuss=(F[i, 0], F[i, 1], 5.2), hunger=(F[j, 0], F[j, 1], 3.0), befehl=(372.8, -8.6, 3.0), karte=(self.schreiber[0], self.schreiber[1], 2.2), tabak=(float(bx), float(by), 5.0),
                                                        muetzen=(331.0, 21.0, 4.2), pickel=(398.5, 21.0, 3.6), sani=(self.kniender[0], self.kniender[1], 2.6), graeber=(GRAB_X + 6.7, sy(GRAB_X + 6.7) - 8.0, 0.0))
        g = Geo()
        # Der Huegel, auf dem das Regiment liegt: ein zusammenhaengendes feines Bodenstueck (nasses Gras, Ackerfurchen, zertretene Stellen) statt einzelner Flecken
        X = np.arange(312.0, 418.01, 0.5); Y = np.arange(-52.0, 52.01, 0.5); XX, YY = np.meshgrid(X, Y); C0 = farbe(XX, YY); n1 = RS(XX, YY, 1.3, 81); n2 = RS(XX + 40, YY - 70, 0.55, 82); n3 = RS(XX - 90, YY + 15, 4.5, 83); n4 = RS(XX, YY, 34.0, 85)
        fu = np.sin(2 * np.pi * YY / 1.4 + 5.0 * RS(XX, YY, 9.0, 84)) * np.clip((n4 - 0.42) * 5.0, 0, 1); C = C0 * (1.0 + 0.20 * (n1 - 0.5) + 0.16 * (n2 - 0.5) + 0.075 * fu)[..., None]; m = (np.clip((n3 - 0.60) * 4.0, 0, 1) * 0.28)[..., None]
        C = C * (1 - m) + np.array((0.45, 0.42, 0.26)) * (0.92 + 0.16 * n2)[..., None] * m; f = sst(0.0, 8.0, np.minimum(np.minimum(XX - 312.0, 418.0 - XX), np.minimum(YY + 52.0, 52.0 - YY)))[..., None]; C = C0 * (1 - f) + C * f; P = np.stack([XX, YY, H(XX, YY) + 0.045], -1)
        qt(g, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3), np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3))
        A = self.hinten; rs = np.random.default_rng(9); frei_ = ((377.6, -13.0), (383.6, -9.5), (377.6, 16.5))                                            # abgelegte Tornister hinter jeder sechsten Rotte
        for i in range(0, A.n, 6):
            x, y = float(A.x0[i]) + rs.uniform(2.3, 2.8), float(A.y[i]) + rs.uniform(-0.3, 0.3)
            if A.weg[i] or abs(y) > 48.0 or min(math.hypot(x - a, y - b) for a, b in frei_) < 1.3: continue
            b = Geo(); b.box((-0.15, -0.17, 0.0), (0.15, 0.17, 0.14), (0.42, 0.33, 0.22)); b.box((-0.18, -0.20, 0.14), (0.18, 0.20, 0.20), (0.36, 0.38, 0.40)); I.add(g, b, self._boden(x, y, rs.uniform(0, 6.28), 0.05))
        for k, y in enumerate((-64.0, -47.0, -31.0, -17.0, 9.0, 24.0, 41.0, 58.0)):                                                                       # Kopfweiden auf der Kuppe (Schemen im Dunst)
            x = 304.0 + 6.0 * math.sin(k * 1.9); z = hz(x, y); hh = 2.2 + 0.5 * math.sin(k * 2.7); I.limb(g, (x, y, z - 0.1), (x + 0.15, y, z + hh), 0.30, 0.25, (0.30, 0.25, 0.18), 7)
            b = Geo(); b.sphere((0, 0, 0), 1.0, (0.47, 0.47, 0.23), 0.0, 8, 5); I.add(g, b, I.tr(x + 0.15, y, z + hh + 0.9) @ I.sc(1.6, 1.7, 1.15))
        for (x, y, _) in self.MO.values():
            if 318.0 < x < 412.0 and abs(y) < 45.0: continue
            X = np.arange(x - 10.0, x + 10.01, 0.4); Y = np.arange(y - 10.0, y + 10.01, 0.4); XX, YY = np.meshgrid(X, Y); C0 = farbe(XX, YY); n1 = RS(XX, YY, 1.3, 81); n2 = RS(XX + 40, YY - 70, 0.55, 82); n3 = RS(XX - 90, YY + 15, 4.5, 83)
            C = C0 * (1.0 + 0.22 * (n1 - 0.5) + 0.18 * (n2 - 0.5))[..., None]; m = (np.clip((n3 - 0.56) * 4.0, 0, 1) * 0.5)[..., None]; C = C * (1 - m) + np.array((0.45, 0.42, 0.26)) * (0.92 + 0.16 * n2)[..., None] * m
            f = sst(10.0, 5.5, np.hypot(XX - x, YY - y))[..., None]; C = C0 * (1 - f) + C * f; P = np.stack([XX, YY, H(XX, YY) + 0.045], -1); d = np.hypot(XX - x, YY - y); ok = (np.stack([d[:-1, :-1], d[:-1, 1:], d[1:, 1:], d[1:, :-1]], 2).max(2) < 10.0).reshape(-1)
            qt(g, np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)[ok], np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)[ok])
        tx, ty, _ = self.MO["tabak"]; I.add(g, gestell(self.r), I.tr(tx - 4.6, ty + 0.5, hz(tx - 4.6, ty + 0.5) - 0.05) @ I.rz(math.pi / 2)); rs = np.random.default_rng(5)
        for k in range(26):
            x, y = tx + rs.uniform(-6.5, 2.2), ty + rs.uniform(-6.5, 6.5)
            if np.hypot(self.briten[:, 0] - x + 0.5, self.briten[:, 1] - y).min() < 1.0 or abs(x - tx + 4.6) < 0.8 or x > tx - 1.3: continue
            z = hz(x, y); hh = rs.uniform(0.9, 1.4); I.limb(g, (x, y, z), (x, y, z + hh), 0.03, 0.02, (0.36, 0.38, 0.18), 5)
            for j in range(6): a = j * 2.4 + k; zz = z + hh * (0.25 + 0.13 * j); b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.36, 0.40, 0.17)) * rs.uniform(0.8, 1.15) if j < 4 else (0.50, 0.42, 0.18), 0.0, 6, 3); I.add(g, b, I.tr(x + 0.22 * math.cos(a), y + 0.22 * math.sin(a), zz) @ I.rz(a) @ I.ry(0.5) @ I.sc(0.26, 0.11, 0.025))
        self.m_nah = self.R.mesh(g)
    def _boden(self, x, y, ang, dz=0.0):
        """Matrix: Figur am Ort, dem Hang in Blickrichtung angepasst (Liegende schweben sonst an einem Ende)."""
        c, s = math.cos(ang), math.sin(ang); st = float(H(x + c, y + s) - H(x - c, y - s)) / 2.0; return I.place(x, y, hz(x, y) + dz, ang) @ I.ry(-math.atan(st))
    def _blitz(self, p, s=0.075): self.blitze.append((p[0], p[1], p[2], s, 1))

    def mo_schuss(self, ta, cam):
        """28.10.: vier Mann schiessen auf das Flugzeug, ein Unteroffizier erkennt das Kreuz und winkt ab (377,0)."""
        cx, cy, _ = self.MO["schuss"]; fx, fy, fz, fw = self.flug(375.5); wk = math.atan2(fy - cy, fx - cx) + 0.5; g = Geo()
        for i, (dx, dy, art, bart, t0, da) in enumerate(((0.0, 0.0, 3, None, 374.5, 0.0), (1.5, 1.0, 5, "schnauz", 374.8, 0.12), (-1.0, 1.7, 7, None, 375.1, -0.15), (0.7, -1.6, 8, None, 374.65, 0.06))):
            k = sm(t0, t0 + 0.55, ta) * (1 - sm(377.15 + 0.22 * i, 377.95 + 0.22 * i, ta)); schau = sm(372.5 + 0.2 * i, 373.3 + 0.2 * i, ta); el = 1.02; d = np.array((math.cos(el), 0.08, math.sin(el))); rec = 0.0; fl = False
            for n in range(2):
                tj = t0 + 0.85 + 1.25 * n
                if tj < 377.05 and ta >= tj: rec = max(rec, math.exp(-(ta - tj) * 9.0)); fl = fl or ta - tj < 0.07
            r1 = np.array((0.12, -0.16, 1.34)) - d * 0.045 * rec; l1 = r1 + d * 0.33; r0 = np.array((0.22, -0.17, 1.00)); l0 = np.array((0.47, 0.03, 1.15)); rr = r0 + (r1 - r0) * k; ll = l0 + (l1 - l0) * k
            f = nah("muetze", art, bart=bart, rucksack=False, h=1.72 + 0.03 * (i % 3), lean=-0.14 * k, nod=-0.50 * schau * (1 - 0.3 * k), reach=(tuple(ll), tuple(rr)), turn=0.25 * (1 - k) * schau); x, y = cx + dx, cy + dy; M = I.place(x, y, hz(x, y), wk + da); I.add(g, f, M)
            a, b = gewehr98(g, f.hands[0], f.hands[1], M)
            if fl: self._blitz(b)
        w = sm(377.0, 377.3, ta) * (1 - sm(380.0, 380.6, ta)); zeig = sm(373.2, 373.8, ta) * (1 - sm(374.6, 375.0, ta)); arm = max(w, zeig)
        f = nah("muetze", 12, bart="schnauz", rucksack=False, h=1.77, hair=(0.30, 0.20, 0.12), nod=-0.45 * sm(372.6, 373.2, ta) * (1 - 0.8 * w), turn=0.9 * w, lean=-0.06,
                reach=((0.30 + 0.05 * w, 0.24 + 0.16 * w * math.sin(ta * 8.0), 1.50 + 0.30 * arm), (0.25, -0.30 - 0.16 * w * math.sin(ta * 8.0), 1.80) if w > 0.02 else None) if arm > 0.02 else None)
        x, y = cx - 1.7, cy - 0.9; I.add(g, f, I.place(x, y, hz(x, y), wk - 0.35))
        for (dx, dy, a_) in ((2.4, -0.6, 0.4), (-2.3, 0.2, 2.0), (0.4, 2.9, 4.0)): x, y = cx + dx, cy + dy; z = hz(x, y); g.box((x - 0.17, y - 0.15, z), (x + 0.17, y + 0.15, z + 0.30), (0.47, 0.46, 0.36)); I.limb(g, (x - 0.2, y + 0.19, z + 0.30), (x + 0.2, y + 0.19, z + 0.30), 0.045, 0.045, (0.40, 0.42, 0.40), 6)   # abgelegte Rucksaecke
        self._mesh("mo_schuss", g)
    def mo_kueche(self, ta, cam):
        """Abend: der Fahrer der Feldkueche sucht den Weg (schaut nach links und rechts, Zuegel in den Haenden)."""
        x, y, z, w, s = self.kueche(ta); M = I.place(x, y, z, w); f = nah("muetze", 21, bart="schnauz", rucksack=False, sit=True, seat=0.64, turn=0.75 * math.sin((ta - 377.0) * 0.95), nod=-0.05, lean=0.10, reach=((0.40, 0.11, 0.98), (0.40, -0.11, 0.98)))
        g = Geo(); Mf = M @ I.tr(1.12, 0.0, 0.86); I.add(g, f, Mf)
        for i, sd in enumerate((1, -1)): h_ = (Mf @ np.append(np.asarray(f.hands[i], float), 1.0))[:3]; I.limb(g, h_, (M @ np.array((4.7, sd * 0.45, 1.50, 1.0)))[:3], 0.008, 0.008, (0.20, 0.14, 0.09), 4)
        self._mesh("mo_kueche", g)
    def mo_hunger(self, ta, cam):
        """Abend: drei Mann am Feuer; einer dreht das leere Kochgeschirr um, einer stochert in der Glut, einer zieht die Knie an."""
        cx, cy, _ = self.MO["hunger"]; g = Geo(); B_ = ((0.26, 0.28), (0.50, -0.02)); kipp = sm(382.0, 382.9, ta)
        for i, a in enumerate((0.5, 2.5, 4.4)):
            x, y = cx + 1.55 * math.cos(a), cy + 1.55 * math.sin(a); M = self._boden(x, y, a + math.pi)
            if i == 0: f = nah("muetze", 31, rucksack=False, sit=True, seat=0.03, beine=B_, lean=0.20, nod=0.32 - 0.25 * sm(383.0, 383.6, ta), reach=((0.42, 0.075, 0.50), (0.42, -0.075, 0.50)))
            elif i == 1: f = nah("muetze", 33, bart="schnauz", rucksack=False, sit=True, seat=0.03, beine=B_, lean=0.26, nod=0.25, reach=(None, (0.62 + 0.04 * math.sin(ta * 2.1), -0.12, 0.40 + 0.03 * math.sin(ta * 2.1 + 1.0))))
            else: f = nah("muetze", 35, rucksack=False, sit=True, seat=0.03, beine=B_, lean=0.30, nod=0.42, reach=((0.40, 0.05, 0.42), (0.38, -0.05, 0.36)))
            I.add(g, f, M)
            if i == 0:
                hl = (M @ np.append(np.asarray(f.hands[0], float), 1.0))[:3]; hr_ = (M @ np.append(np.asarray(f.hands[1], float), 1.0))[:3]; c = (hl + hr_) / 2; t_ = Geo(); t_.revolve([(0.0, -0.06), (0.062, -0.06), (0.066, 0.06), (0.056, 0.06), (0.052, -0.05), (0.0, -0.05)], 10, (0.36, 0.37, 0.36)); I.add(g, t_, I.tr(*c) @ I.rz(a + math.pi) @ I.ry(math.pi * kipp) @ I.sc(1.0, 0.72, 1.0))
            if i == 1: h_ = (M @ np.append(np.asarray(f.hands[1], float), 1.0))[:3]; e = np.array((cx + 0.15 * math.cos(a), cy + 0.15 * math.sin(a), hz(cx, cy) + 0.10)); d = e - h_; I.limb(g, h_ - d * 0.25, e, 0.014, 0.010, (0.22, 0.15, 0.10), 5)
        self._mesh("mo_hunger", g)
    def mo_befehl(self, ta, cam):
        """29.10. frueh: Wenzl liegt hinter dem Huegel; der Kompaniefuehrer kniet vor den Maennern, spricht (404,1) und weist ueber die Kuppe nach Westen (406,7)."""
        g = Geo(); wx, wy, _ = self.wenzl; fx, fy, _ = self.fuehrer; hor = sm(403.6, 404.4, ta)
        I.add(g, liegend("muetze", 2, wenzl=True, ziel=False, kopf_hoch=0.30 * hor, turn=0.0, h=1.71), self._boden(wx, wy, math.pi, 0.0)); M = self._boden(wx + 0.25, wy - 0.45, math.pi); gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), M)   # sein Gewehr liegt neben ihm
        for (dx, dy, art, bart, tu) in ((0.4, 1.7, 41, "schnauz", 0.3), (-0.2, 3.3, 43, None, 0.4)):
            f = liegend("muetze", art, bart=bart, ziel=True, kopf_hoch=0.15 * hor, turn=tu * hor); M = self._boden(wx + dx, wy + dy, math.pi); I.add(g, f, M); gewehr98(g, f.hands[0], f.hands[1], M)
        zeig = sm(406.7, 407.5, ta) * (1 - sm(409.6, 410.4, ta)); red = sm(404.1, 404.5, ta) * (1 - sm(409.0, 409.4, ta))
        f = nah("muetze", 45, bart="schnauz", rucksack=False, h=1.79, hair=(0.33, 0.25, 0.16), kneel=True, lean=0.22 + 0.04 * red * math.sin(ta * 3.1), nod=-0.12 + 0.05 * red * math.sin(ta * 5.3), turn=0.95 - 1.75 * sm(407.3, 407.9, ta) * (1 - sm(408.4, 409.0, ta)),
                reach=((0.36, 0.13, 0.56), (0.10, -0.52 - 0.10 * zeig, 0.62 + 0.42 * zeig) if zeig > 0.02 else (0.36, -0.13, 0.56 + 0.03 * red * math.sin(ta * 4.0))))
        d = Geo(); sc = f.s; d.box((0.125 * sc, -0.07 * sc, 0.36 * sc), (0.165 * sc, 0.07 * sc, 0.44 * sc), (0.08, 0.08, 0.09)); d.box((-0.02 * sc, 0.20 * sc, 0.05 * sc), (0.10 * sc, 0.235 * sc, 0.22 * sc), (0.25, 0.16, 0.10)); I.add(f, d, f.T)   # Fernglas, Pistolentasche
        I.add(g, f, I.place(fx, fy, hz(fx, fy), -math.pi / 2)); self._mesh("mo_befehl", g)
    def mo_leben(self, ta, cam):
        """Hinter dem Huegel, vor dem Angriff (ANNAHME, Hintergrundleben): einer betet kniend (Muetze abgelegt), einer isst Brot, ein Unteroffizier geht geduckt die Reihe ab, ein Melder laeuft durch die Gasse."""
        g = Geo(); x, y = 377.6, -13.0; f = nah("bar", 61, rucksack=True, kneel=True, lean=0.16, nod=0.42 + 0.04 * math.sin(ta * 0.9), reach=((0.25, 0.03, 0.80), (0.25, -0.03, 0.80)), haar=(0.20, 0.15, 0.10)); I.add(g, f, self._boden(x, y, math.pi))
        kopfzeug(g, I.place(x - 0.55, y - 0.45, hz(x - 0.55, y - 0.45) + 0.02, 1.0) @ I.tr(0, 0, -0.036), "muetze", r=0.112)
        for (x, y, art, ph) in ((383.6, -9.5, 65, 0.0), (377.6, 16.5, 67, 1.7)):
            k = 0.5 + 0.5 * math.sin(ta * 1.3 + ph); k = k * k * (3 - 2 * k); f = nah("muetze", art, rucksack=True, sit=True, seat=0.03, beine=((0.26, 0.30), (0.50, -0.02)), lean=0.16, nod=0.18,
                                                                                       reach=((0.30, 0.12, 0.40), tuple(np.array((0.30, -0.10, 0.42)) * (1 - k) + np.array((0.19, -0.04, 0.66)) * k)))
            M = self._boden(x, y, math.pi + 0.4); I.add(g, f, M); b = Geo(); b.box((-0.06, -0.035, -0.03), (0.06, 0.035, 0.03), (0.60, 0.44, 0.24)); I.add(g, b, M @ I.tr(*(np.asarray(f.hands[1], float) + (0.02, 0.0, 0.03))))
        x, y = (378.0, -38.0 + 1.1 * (ta - 394.0)) if ta < 414.0 else (384.0, 4.0 + 1.1 * (ta - 419.5)); d = 1.1 * ta
        f = nah("muetze", 63, bart="schnauz", rucksack=False, walk=(d / 1.44) % 1.0, tempo="walk", lean=0.40, nod=-0.25, h=1.76); I.add(g, f, I.place(x, y, hz(x, y), math.pi / 2))
        if ta < 410.0:
            d = 3.3 * max(0.0, 402.5 - ta); x = 371.5 + d
            f = nah("muetze", 69, rucksack=False, walk=(d / 2.3) % 1.0, tempo="jog", lean=0.12) if d > 0 else nah("muetze", 69, rucksack=False, lean=0.10, nod=0.15); I.add(g, f, I.place(x, -3.0, hz(x, -3.0), math.pi if d > 0 else -math.pi / 2))
        elif ta > 419.0:
            d = 3.3 * (ta - 419.0); x = 371.5 + d; f = nah("muetze", 69, rucksack=False, walk=(d / 2.3) % 1.0, tempo="jog", lean=0.12); I.add(g, f, I.place(x, -3.0, hz(x, -3.0), 0.0))
        self._mesh("mo_leben", g)
    def mo_karte(self, ta, cam):
        """Vor dem Aufstehen: einer schreibt eine Feldpostkarte auf dem Knie (das Geruecht)."""
        x, y, _ = self.schreiber; g = Geo(); wk = 3.6; M = self._boden(x, y, wk); ws = 0.012 * math.sin(ta * 9.0) + 0.02 * math.sin(ta * 1.7)
        f = nah("muetze", 51, rucksack=False, sit=True, seat=0.03, beine=((0.26, 0.30), (0.50, -0.02)), lean=-0.20, nod=0.55, reach=((0.33, 0.10, 0.50), (0.36 + ws, -0.02 + 0.5 * ws, 0.51))); I.add(g, f, M)
        t_ = Geo(); t_.box((-0.44, -0.18, 0.0), (-0.24, 0.18, 0.40), (0.42, 0.33, 0.22)); t_.box((-0.47, -0.21, 0.40), (-0.21, 0.21, 0.47), (0.36, 0.38, 0.40)); I.add(g, t_, M)   # der Tornister, an dem er lehnt
        k = Geo(); k.box((-0.075, -0.05, -0.004), (0.075, 0.05, 0.004), (0.90, 0.86, 0.72)); c = np.asarray(f.hands[0], float) * 0.45 + np.asarray(f.hands[1], float) * 0.55 + (0.0, 0.0, -0.035); I.add(g, k, M @ I.tr(*c) @ I.ry(-0.35)); hr_ = np.asarray(f.hands[1], float); I.add(g, _stab(hr_ + (0.02, 0.0, 0.07), hr_ + (-0.01, 0.01, -0.045), 0.006, (0.75, 0.62, 0.20)), M)
        Mg = self._boden(x + 0.15, y + 0.75, wk); gewehr98(g, (0.75, 0, 0.06), (0.25, 0, 0.06), Mg)
        f2 = liegend("muetze", 53, bart="schnauz", ziel=False, kopf_hoch=0.25, turn=0.7); I.add(g, f2, self._boden(x - 0.2, y - 1.25, math.pi + 0.5)); self._mesh("mo_karte", g)
    def mo_muehle(self, ta, cam):
        """Maschinengewehre in den Luken der Muehle (Wassermantel, Muendungsfeuer, Schuetze im Dunkel)."""
        g = Geo()
        for i, p in enumerate(self.luken):
            an = int(ta * 15) % 2 == i % 2 and math.sin(ta * 1.9 + i * 2.2) > -0.35; j = 0.012 * math.sin(ta * 90.0) if an else 0.0; a = np.array((p[0] - 0.05, p[1] - 0.22, p[2] - 0.10 + j)); d = np.array((0.99, 0.02 * math.sin(ta * 0.9 + i), -0.12)); d /= np.linalg.norm(d)
            I.limb(g, a, a + d * 0.62, 0.052, 0.052, (0.27, 0.29, 0.24), 8); I.limb(g, a + d * 0.60, a + d * 0.72, 0.022, 0.030, (0.12, 0.12, 0.13), 6); h_ = Geo(); h_.sphere((0, 0, 0), 0.105, HAUT * 0.8, 0.0, 8, 6); Hd = I.tr(p[0] + 0.0, p[1] + 0.20, p[2] + 0.16); I.add(g, h_, Hd); kopfzeug(g, Hd, "brit")
            for q in range(3): u = (ta * 0.9 + q / 3.0 + i * 0.4) % 1.0; self.R.draw(self.m_rauch, I.place(a[0] + 0.9 + 0.8 * u, a[1] + 0.5 * u, a[2] + 0.1 + 0.9 * u, 0.0, 0.12 + 0.5 * u), alpha=0.22 * (1 - u), depth_write=False)
        self._mesh("mo_muehle", g)
    def mo_tabak(self, ta, cam):
        """Britische Berufssoldaten im Tabakfeld: liegend, khaki, Schirmmuetze; schiessen und repetieren (rechte Hand am Kammerstengel)."""
        g = Geo()
        for i in range(16, 20):
            x, y = self.briten[i]; u = ((ta + 0.63 * i) / 2.1) % 1.0; lad = sm(0.10, 0.22, u) * (1 - sm(0.42, 0.56, u)); rec = math.exp(-u * 2.1 * 9.0)
            f = liegend("brit", 60 + i, bart="schnauz" if i % 2 else None, ziel=True, lade=lad, rueck=0.03 * rec); M = self._boden(x, y, 0.06 * math.sin(i * 2.0)); I.add(g, f, M); a, b = gewehr98(g, f.hl0, f.hr0, M, lang=1.13, holz=(0.34, 0.22, 0.12))
            if u < 0.035: self._blitz(b)
        self._mesh("mo_tabak", g)
    def mo_muetzen(self, ta, cam):
        """Auf der Kuppe: Bayern mit der runden grauen Muetze, von hinten gesehen; ab 451,8 treffen sie die Schuesse der eigenen Leute."""
        cx, cy, _ = self.MO["muetzen"]; g = Geo()
        for i, (dx, dy, pose, art, tf) in enumerate(((0.0, 0.0, "k", 71, 452.3), (0.5, 1.15, "k", 72, 1e9), (-0.4, -1.15, "k", 73, 1e9), (0.9, -2.3, "l", 74, 453.4), (0.2, 2.3, "k", 75, 1e9))):
            x, y = cx + dx, cy + dy; dt = ta - tf; um = sm(452.5, 453.1, ta) if i in (2,) else 0.0
            if dt > 0.30 or (pose == "l" and dt > 0): I.add(g, liegend("muetze", art, ziel=False, kopf_hoch=-0.5, tot=True), self._boden(x - 0.45, y, math.pi + 0.3 * (i - 1))); continue
            if pose == "l": f = liegend("muetze", art, ziel=True, rucksack=False); M = self._boden(x, y, math.pi)
            else:
                fa = sm(0.0, 0.30, dt); f = nah("muetze", art, rucksack=False, kneel=True, lean=0.08 + 0.85 * fa, nod=0.5 * fa, turn=1.15 * um, reach=((0.42, -0.05, 1.00), (0.13, -0.17, 0.96)) if um < 0.02 and dt < 0 else ((0.10, 0.45, 1.25 + 0.25 * um + 0.08 * math.sin(ta * 9.0)), None) if um > 0.02 else None); M = I.place(x, y, hz(x, y), math.pi)
            I.add(g, f, M)
            if dt < 0 and um < 0.02: gewehr98(g, f.hands[0], f.hands[1], M)
        self._mesh("mo_muetzen", g)
    def mo_pickel(self, ta, cam):
        """Die von hinten Kommenden: Pickelhaube mit Ueberzug; sie laufen heran, halten, legen an und schiessen (451,8)."""
        cx, cy, _ = self.MO["pickel"]; g = Geo(); v = 3.4; cyc = 2.0 * I.GAITS["jog"][0]
        for i, (dx, dy, art, bart) in enumerate(((0.0, 0.0, 81, "schnauz"), (0.8, 1.7, 82, None), (-0.5, -1.8, 83, None))):
            xh = cx + dx; y = cy + dy; t1 = 451.35 + 0.08 * i; x = xh + max(0.0, t1 - ta) * v; an = sm(t1, t1 + 0.4, ta); rec = 0.0; fl = False
            for n in range(3):
                tj = T_FEUER + 0.1 + 0.45 * i + 1.3 * n
                if ta >= tj: rec = max(rec, math.exp(-(ta - tj) * 9.0)); fl = fl or ta - tj < 0.07
            if an <= 0.0: f = nah("pickel", art, bart=bart, walk=((xh - x) / cyc + 0.3 * i) % 1.0, tempo="jog", reach=((0.40, 0.04, 1.16), (0.16, -0.17, 0.98)), h=1.75)
            else: r1 = np.array((0.14 - 0.04 * rec, -0.18, 1.37)); l1 = np.array((0.46 - 0.04 * rec, -0.07, 1.40)); r0 = np.array((0.16, -0.17, 0.98)); l0 = np.array((0.40, 0.04, 1.16)); f = nah("pickel", art, bart=bart, step=0.45, lean=0.08 * an, nod=0.06 * an, reach=(tuple(l0 + (l1 - l0) * an), tuple(r0 + (r1 - r0) * an)), h=1.75)
            M = I.place(x, y, hz(x, y), math.pi); I.add(g, f, M); a, b = gewehr98(g, f.hands[0], f.hands[1], M)
            if fl: self._blitz(b)
        self._mesh("mo_pickel", g)
    def mo_sani(self, ta, cam):
        """Abend: ein Sanitaeter kniet bei einem Gefallenen, legt ihm die Hand auf die Schulter, senkt den Kopf; die Muetze liegt daneben."""
        x, y, _ = self.MO["sani"]; g = Geo(); Mt = self._boden(x + 0.50, y - 0.02, math.pi - 0.25); I.add(g, liegend("bar", 91, ziel=False, kopf_hoch=-0.5, tot=True, haar=(0.36, 0.27, 0.15)), Mt); greif = sm(459.8, 460.9, ta) * (1 - sm(462.6, 463.6, ta))
        kopfzeug(g, I.place(x - 0.85, y - 0.50, hz(x - 0.85, y - 0.50) + 0.02, 1.0) @ I.tr(0, 0, -0.036), "muetze", r=0.112)
        ziel = I.lokal((Mt @ np.array((0.48, 0.20, 0.36, 1.0)))[:3], x, y + 0.72, hz(x, y + 0.72), -math.pi / 2 - 0.2)
        f = nah("muetze", 93, bart="schnauz", rucksack=False, kneel=True, lean=0.38 + 0.22 * greif, nod=0.30 + 0.30 * sm(462.8, 463.8, ta), reach=(None, tuple(np.array((0.20, -0.20, 0.55)) * (1 - greif) + np.array(ziel) * greif)) if greif > 0.02 else None)
        d = Geo(); sc = f.s; d.box((-0.06 * sc, 0.20 * sc, 0.02 * sc), (0.10 * sc, 0.26 * sc, 0.20 * sc), (0.90, 0.90, 0.86)); d.box((-0.01 * sc, 0.26 * sc, 0.06 * sc), (0.05 * sc, 0.265 * sc, 0.16 * sc), (0.78, 0.12, 0.10)); d.box((-0.04 * sc, 0.26 * sc, 0.09 * sc), (0.08 * sc, 0.265 * sc, 0.13 * sc), (0.78, 0.12, 0.10)); I.add(f, d, f.T)   # Verbandtasche mit rotem Kreuz
        I.add(g, f, I.place(x, y + 0.72, hz(x, y + 0.72), -math.pi / 2 - 0.2)); self._mesh("mo_sani", g)

# ------------------------------------------------------------------------------------------------ ausgearbeitete Figuren fuer die Lupen
def _stab(a, b, r, col): g = Geo(); I.limb(g, a, b, r, r * 0.7, col, 5); return g
def nah(kopf="muetze", art=1, wenzl=False, bart=None, rucksack=True, haar=None, **kw):
    """Ausgearbeitete Figur (innen.figur + lechfeld.gesicht mit FESTER art): kopf = "muetze" (R.I.R. 16) | "pickel" (Helm mit schilfgruenem Ueberzug) | "brit" (khaki, Schirmmuetze) | "bar"."""
    if haar is not None: kw["hair"] = haar
    if kopf == "brit":
        kw.setdefault("h", 1.74); kw.setdefault("shoes", (0.20, 0.14, 0.09)); g = front.soldat(deutsch=False, muetze=False, nah=None, **kw); LF.gesicht(g, art, bart, haar=kw.get("hair", (0.24, 0.17, 0.10))); sc = g.s; d = Geo(); gurt = (0.66, 0.62, 0.46)
        ring = Geo(); ring.revolve([(0.204 * sc, 0.232 * sc), (0.210 * sc, 0.238 * sc), (0.210 * sc, 0.290 * sc), (0.204 * sc, 0.296 * sc)], 20, gurt); I.add(g, ring, g.T @ I.sc(0.70, 1, 1))
        for sd in (1, -1):
            d.box((-0.02 * sc, sd * 0.10 * sc, 0.30 * sc), (0.150 * sc, sd * 0.14 * sc, 0.575 * sc), gurt)
            for k_ in range(2): d.box(((0.120 - k_ * 0.02) * sc, sd * (0.05 + k_ * 0.06) * sc - 0.025 * sc, 0.225 * sc), ((0.172 - k_ * 0.026) * sc, sd * (0.05 + k_ * 0.06) * sc + 0.025 * sc, 0.31 * sc), gurt)
        if rucksack: d.box((-0.29 * sc, -0.15 * sc, 0.27 * sc), (-0.125 * sc, 0.15 * sc, 0.52 * sc), tuple(c * 0.9 for c in gurt))
        I.add(g, d, g.T); kopfzeug(g, g.Hd, "brit", r=g.hr); return g
    g = LF.landser(None, rucksack=rucksack, wenzl=wenzl, nah=True, muetze=(kopf == "muetze"), art=art, bart=bart, **kw)
    if kopf == "pickel":
        hr = g.hr; c = np.array(UEBERZUG); m = Geo(); m.revolve([(hr * 1.05, hr * 0.34), (hr * 1.07, hr * 0.62), (hr * 0.97, hr * 0.92), (hr * 0.66, hr * 1.14), (hr * 0.28, hr * 1.25), (hr * 0.20, hr * 1.30)], 20, c)
        m.revolve([(hr * 0.26, hr * 1.24), (hr * 0.22, hr * 1.36), (hr * 0.10, hr * 1.46), (hr * 0.075, hr * 1.92), (0.003, hr * 2.08)], 10, c * 1.05)
        for (dx, ry_, sx_) in ((1.02, 0.42, 0.50), (-1.00, -0.55, 0.62)): s_ = Geo(); s_.sphere((0, 0, 0), 1.0, c * 0.88, 0.0, 10, 4); I.add(m, s_, I.tr(hr * dx, 0, hr * 0.32) @ I.ry(ry_) @ I.sc(hr * sx_, hr * 0.80, hr * 0.07))
        m.box((hr * 1.04, -hr * 0.16, hr * 0.56), (hr * 1.09, hr * 0.16, hr * 0.80), (0.62, 0.16, 0.13)); I.add(g, m, g.Hd)                                    # rote Regimentsnummer auf dem Ueberzug (angedeutet)
    return g
def gewehr98(g, hl, hr_, M=None, lang=1.25, holz=(0.28, 0.18, 0.10)):
    """Gewehr durch die TATSAECHLICHEN Haende (rechte am Kolbenhals, linke am Vorderschaft), in g einfuegen. -> (Kolbenende, Muendung) in Weltkoordinaten."""
    hl = np.asarray(hl, float); hr_ = np.asarray(hr_, float); d = hl - hr_; d /= np.linalg.norm(d); a = hr_ - d * 0.34; b = a + d * lang; w = Geo()
    I.limb(w, a, a + d * 0.30, 0.032, 0.023, holz, 6); I.limb(w, a + d * 0.28, a + d * (lang - 0.30), 0.021, 0.017, holz, 6); I.limb(w, a + d * (lang - 0.34), b, 0.010, 0.009, (0.10, 0.10, 0.11), 5); I.limb(w, a + d * 0.36, a + d * 0.36 + np.array((0, -0.05, 0.0)), 0.008, 0.008, (0.10, 0.10, 0.11), 4)
    M = np.eye(4) if M is None else M; I.add(g, w, M); return (M @ np.append(a, 1.0))[:3], (M @ np.append(b, 1.0))[:3]
LIEG_N = np.array(((0.0, 0, 1.0, -0.9), (0, 1.0, 0, 0), (-1.0, 0, 0, 0.0), (0, 0, 0, 1.0)))
def liegend(kopf="muetze", art=1, ziel=True, kopf_hoch=0.0, turn=0.0, lade=0.0, rueck=0.0, tot=False, dz=0.17, **kw):
    """Ausgearbeitete Figur baeuchlings (Kopf nach +x, Bauch am Boden): Oberkoerper auf die Ellbogen gestuetzt. ziel = im Anschlag (Haende am Gewehr; .hl0/.hr0 = Griffpunkte
    fuer gewehr98, bleiben beim Repetieren (lade) am Gewehr); tot = liegt flach und still, Arme neben dem Koerper. Rueckgabe: fertig gedrehte Geo mit .hands in Liegekoordinaten."""
    hr0 = np.array((-0.105, -0.12, 1.585 - rueck)); hl0 = np.array((-0.105, -0.065, 1.80 - rueck))
    if tot: f = nah(kopf, art, rucksack=kw.pop("rucksack", True), lean=-0.03, nod=0.10, turn=0.9, reach=((0.10, 0.30, 1.52), (0.09, -0.33, 0.95)), pole=((0.6, 0.9, -0.2), (0.6, -0.9, 0.2)), **kw)
    elif ziel: f = nah(kopf, art, lean=-0.25, nod=-0.62 - kopf_hoch, turn=turn - 0.12, reach=(tuple(hl0), tuple(hr0 + lade * np.array((-0.06, -0.03, -0.02)))), pole=((1.0, 0.7, -0.5), (1.0, -0.8, -0.5)), **kw)
    else: f = nah(kopf, art, lean=-0.22, nod=-0.45 - kopf_hoch, turn=turn, reach=((0.06, 0.20, 1.62), (0.06, -0.20, 1.62)), pole=((1.0, 0.8, -0.6), (1.0, -0.8, -0.6)), **kw)
    Mz = LIEG_N.copy(); Mz[2, 3] = dz; o = Geo(); I.add(o, f, Mz); o.hands = [(Mz @ np.append(np.asarray(h_, float), 1.0))[:3] for h_ in f.hands]; o.hl0 = (Mz @ np.append(hl0, 1.0))[:3]; o.hr0 = (Mz @ np.append(hr0, 1.0))[:3]; o.s = f.s; return o
