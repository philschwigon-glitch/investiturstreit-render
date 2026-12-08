"""Tempelberg und Stadt Jerusalem um 30 n. Chr. als Modell (schematisch, im Bild als Rekonstruktion zu kennzeichnen).

Einheiten Meter, x Ost, y Nord, z oben; Ursprung = Mitte der Tempelplattform, Plattformhoehe z = 0.
Masse gerundet nach Josephus (Bell. 5,184-247; Ant. 15,380-425), Mischna Middot und den gaengigen Rekonstruktionen
(L. Ritmeyer, The Quest, 2006; Modell im Israel Museum): Plattform rund 300 x 480 m (in Wirklichkeit ein Trapez: W 488, O 470,
N 315, S 280 m – hier als Rechteck), Hallen an W, N, O (zweischiffig, rund 15 m tief), Koenigliche Halle im Sueden (dreischiffig),
Burg Antonia an der Nordwestecke, Tempelhaus 100 Ellen (rund 50 m) hoch mit Eingang nach Osten, davor Altar, Frauenhof, ringsum
die Schranke (Soreg). Hoehen und Einzelheiten sind rekonstruiert; das Gelaende um den Berg ist eine geglaettete Skizze
(Kidrontal, Oelberg, Tyropoion, Oberstadt, Davidsstadt), keine Hoehendaten."""
import math
import numpy as np
from drei import *
import innen as I

# ---- Masse
PX, PY = 150.0, 240.0                 # halbe Plattform
HT = 15.0                             # Tiefe der Hallen
HH = 12.5                             # Saeulenhoehe der Hallen (25 Ellen)
DZ = 13.6                             # Oberkante Hallendach (begehbar)
ST = 33.0                             # Tiefe der Koeniglichen Halle
SH_S, SH_M = 15.0, 27.0               # Hoehe Seitenschiffe / Mittelschiff
# Tempelbezirk (innerer Bereich)
TX0, TX1 = -100.0, -2.0               # Priester-/Israelitenhof (West-Ost)
FX1 = 69.0                            # Frauenhof bis hier
TY0, TY1 = 14.5, 85.5                 # Nord-Sued-Ausdehnung der Hoefe
TYM = (TY0 + TY1) / 2
SOREG = (-116.0, 85.0, -1.0, 101.0)   # Schranke: x0, x1, y0, y1
ALTAR = (-22.0, TYM)
HAUS_X0, HAUS_X1 = -96.0, -43.0       # Tempelhaus (West-Ost), Vorhalle am Ostende
ANT = (-150.0, -38.0, 240.0, 286.0)   # Antonia: x0, x1, y0, y1
KAIPHAS = (-131.5, -150.0)            # Standort im Bild (angenommen): vor der Westhalle, im Suedteil des Hofs

STEIN = (0.80, 0.74, 0.62)
STEIN_D = (0.66, 0.60, 0.50)
PFLASTER = (0.64, 0.60, 0.52)
MARMOR = (0.93, 0.91, 0.85)
GOLD = (0.95, 0.74, 0.28)
DACH = (0.50, 0.42, 0.34)
BURG = (0.58, 0.53, 0.46)


# ---- Gelaende (Skizze): Hoehe relativ zur Plattform
def gelaende(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    g = lambda cx, cy, sx, sy, h: h * np.exp(-((x - cx) / sx) ** 2 - ((y - cy) / sy) ** 2)
    z = -12.0 + 0.0 * x
    z = z + g(0, 0, 260, 420, 8.0)                                    # Tempelberg-Ruecken (liegt unter der Plattform)
    z = z + g(-560, -150, 260, 520, 46.0)                             # Westhuegel / Oberstadt
    z = z + g(-420, 520, 380, 300, 24.0)                              # Nordwesten
    z = z + g(60, 700, 300, 320, 20.0)                                # Bezetha
    z = z + g(1000, 150, 330, 1500, 86.0)                             # Oelberg (Ruecken Nord-Sued)
    z = z - 52.0 * np.exp(-((x - 300 - 0.10 * (y + 300)) / 115.0) ** 2) * (0.6 + 0.4 / (1 + np.exp((y - 900) / 300.0)))   # Kidrontal
    z = z - 30.0 * np.exp(-((x + 210) / 85.0) ** 2) / (1 + np.exp((y - 250) / 120.0))                                      # Tyropoion
    z = z - 70.0 / (1 + np.exp(-(-y - 760) / 170.0))                  # nach Sueden faellt alles ab (Hinnom)
    z = z - 60.0 / (1 + np.exp(-(-x - 980) / 120.0)) * np.exp(-((y + 300) / 700.0) ** 2)                                   # Hinnomtal im Westen
    z = z - 330.0 / (1 + np.exp(-(x - 2600) / 900.0))                 # hinter dem Oelberg zur Wueste hin abfallend
    z = z + 14.0 * np.sin(x / 310.0 + 1.0) * np.cos(y / 270.0) + 8.0 * np.sin(x / 130.0 - y / 170.0)                       # Huegelland
    return z


def _netz(xs, ys, Z, C):
    X, Y = np.meshgrid(xs, ys); P = np.stack([X, Y, Z], -1)
    gy, gx = np.gradient(Z, ys, xs); N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
    T = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
    g = Geo(); g.tris(T(q(P)), T(q(C.astype(np.float32))), 0.0, T(q(N))); return g


def boden(x0, x1, y0, y1, step, seed=3):
    """Gelaendenetz mit Erdtoenen (Kalkstein, Macchie, Oelbaumhaine am Oelberg)."""
    xs = np.arange(x0, x1 + 0.1, step); ys = np.arange(y0, y1 + 0.1, step); X, Y = np.meshgrid(xs, ys); Z = gelaende(X, Y)
    rng = np.random.default_rng(seed); nz = rng.normal(0, 1, X.shape)
    C = np.zeros(X.shape + (3,)); C[:] = (0.46, 0.42, 0.33)
    gruen = np.clip(0.5 + 0.5 * np.sin(X / 170.0 + 2.0) * np.cos(Y / 140.0 + 1.0) + 0.6 * np.exp(-((X - 760) / 300.0) ** 2), 0, 1)
    C = C * (1 - 0.45 * gruen[..., None]) + np.array((0.28, 0.33, 0.22)) * 0.45 * gruen[..., None]
    C *= (1 + 0.06 * nz[..., None])
    return _netz(xs, ys, Z, C)


# ---- Bauteile
def _saeule(g, x, y, h, r=0.75, seg=8, z0=0.0):
    g.revolve([(r * 1.25, z0), (r * 1.25, z0 + 0.35), (r, z0 + 0.5), (r * 0.9, z0 + h - 0.9), (r * 1.3, z0 + h - 0.45)], seg, MARMOR, 0.0, (x, y, 0), smooth=False)
    g.box((x - r * 1.45, y - r * 1.45, z0 + h - 0.45), (x + r * 1.45, y + r * 1.45, z0 + h), STEIN)


def plattform():
    """Pflaster (grosse Platten, leicht verschieden getoent), Stuetzmauern, Hallen mit Saeulen und begehbaren Daechern, Koenigliche Halle."""
    g = Geo(); rng = np.random.default_rng(2)
    # Pflaster in 6-m-Feldern
    xs = np.arange(-PX, PX + 0.1, 6.0); ys = np.arange(-PY, PY + 0.1, 6.0)
    Q, C = [], []
    for i in range(len(xs) - 1):
        for j in range(len(ys) - 1):
            xm, ym = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            schatten = 0.62 if (abs(xm) > PX - HT or ym > PY - HT or ym < -PY + ST) else 1.0          # unter den Hallendaechern liegt der Boden im Schatten
            Q.append([(xs[i], ys[j], 0), (xs[i + 1], ys[j], 0), (xs[i + 1], ys[j + 1], 0), (xs[i], ys[j + 1], 0)]); C.append(np.array(PFLASTER) * rng.uniform(0.94, 1.05) * schatten)
    g.quads(Q, np.array(C, np.float32))
    # Stuetzmauern (bis 60 m unter die Plattform, damit sie in jedem Tal im Boden stehen) mit Bruestung hinter den Hallen
    w = 3.0; top = DZ + 1.4
    for (a, b) in (((-PX - w, -PY - w, -60), (-PX, PY + w, top)), ((PX, -PY - w, -60), (PX + w, PY + w, top)), ((-PX, PY, -60), (PX, PY + w, top)), ((-PX, -PY - w, -60), (PX, -PY, SH_S + 1.4))):
        g.box(a, b, STEIN)
    # Hallen W, N, O: zwei Saeulenreihen, Dach
    for sx in (-1, 1):
        xa, xb = sx * (PX - 0.0), sx * (PX - HT)
        g.box((min(xa, xb), -PY + ST, HH), (max(xa, xb), PY - HT * (sx < 0) * 0 , DZ), DACH)
        for x in (sx * (PX - HT + 1.2), sx * (PX - HT / 2)):
            for y in np.arange(-PY + ST + 3.0, PY - 2.0, 5.0): _saeule(g, x, y, HH)
    g.box((-PX + HT, PY - HT, HH), (PX - HT, PY, DZ), DACH)
    for y in (PY - HT + 1.2, PY - HT / 2):
        for x in np.arange(-PX + HT + 3.0, PX - HT - 2.0, 5.0): _saeule(g, x, y, HH)
    # niedrige Bruestung an der Hofseite der Daecher (0,5 m) – die Posten stehen dahinter
    for sx in (-1, 1): g.box((sx * (PX - HT) - 0.25, -PY + ST, DZ), (sx * (PX - HT) + 0.25, PY - HT, DZ + 0.5), STEIN)
    g.box((-PX + HT, PY - HT - 0.25, DZ), (PX - HT, PY - HT + 0.25, DZ + 0.5), STEIN)
    # Koenigliche Halle (Sueden): vier Saeulenreihen, Mittelschiff hoeher
    y0 = -PY; a = ST / 3.0
    g.box((-PX, y0, SH_S - 1.1), (PX, y0 + a, SH_S), DACH); g.box((-PX, y0 + 2 * a, SH_S - 1.1), (PX, y0 + ST, SH_S), DACH)
    g.box((-PX, y0 + a, SH_M - 1.2), (PX, y0 + 2 * a, SH_M), DACH)
    g.box((-PX, y0 + a - 0.6, SH_S), (PX, y0 + a, SH_M - 1.2), STEIN); g.box((-PX, y0 + 2 * a, SH_S), (PX, y0 + 2 * a + 0.6, SH_M - 1.2), STEIN)   # Obergaden
    g.box((-PX, y0 + ST - 0.25, SH_S), (PX, y0 + ST + 0.25, SH_S + 0.5), STEIN)
    for k, y in enumerate((y0 + a, y0 + 2 * a, y0 + ST - 1.2)):
        for x in np.arange(-PX + 3.0, PX - 2.0, 5.0): _saeule(g, x, y, SH_S - 1.1, r=0.85)
    return g


def antonia():
    """Burg Antonia an der Nordwestecke: Block mit vier Ecktuermen, der suedoestliche hoeher (Josephus, Bell. 5,238-246)."""
    g = Geo(); x0, x1, y0, y1 = ANT; hb = 24.0
    g.box((x0, y0, -40), (x1, y1, hb), BURG)
    for k in range(int((x1 - x0) / 3)):                                           # Zinnen
        if k % 2 == 0:
            g.box((x0 + k * 3.0, y0, hb), (x0 + k * 3.0 + 3.0, y0 + 1.0, hb + 1.6), BURG); g.box((x0 + k * 3.0, y1 - 1.0, hb), (x0 + k * 3.0 + 3.0, y1, hb + 1.6), BURG)
    for (cx, cy, ht) in ((x0 + 8, y0 + 8, 36.0), (x0 + 8, y1 - 8, 36.0), (x1 - 8, y1 - 8, 36.0), (x1 - 8, y0 + 8, 48.0)):
        g.box((cx - 8, cy - 8, -40), (cx + 8, cy + 8, ht), tuple(c * 0.96 for c in BURG))
        for dx, dy in ((-8, -8), (5.5, -8), (-8, 5.5), (5.5, 5.5)): g.box((cx + dx, cy + dy, ht), (cx + dx + 2.5, cy + dy + 2.5, ht + 1.8), BURG)
    g.box((x1 - 26, y0 - 7, 0), (x1 - 18, y0, 12.0), BURG)                          # Treppenhaus zum Hof (Apg 21,35: Stufen)
    for k in range(10): g.box((x1 - 26, y0 - 7 - (k + 1) * 0.9, 0), (x1 - 18, y0 - 7 - k * 0.9, 2.2 - k * 0.22), STEIN_D)
    return g


TURM = (ANT[1] - 8.0, ANT[2] + 8.0, 48.0)       # hoher Suedostturm: hier liegt im Modell die Kammer mit den Gewaendern (Lage angenommen)


def heiligtum():
    """Innerer Bezirk: Schranke, Terrasse, Hofmauern mit Toren, Frauenhof, Altar, Tempelhaus (T-foermig, Eingang nach Osten)."""
    g = Geo(); sx0, sx1, sy0, sy1 = SOREG; t = 0.3
    # Terrasse (Chel) als flache Stufe innerhalb der Schranke
    g.box((sx0 + 6, sy0 + 6, 0), (sx1 - 6, sy1 - 6, 1.6), STEIN)
    for k in range(4): g.box((sx0 + 6 - (k + 1) * 0.6, sy0 + 6 - (k + 1) * 0.6, 0), (sx1 - 6 + (k + 1) * 0.6, sy1 - 6 + (k + 1) * 0.6, 1.6 - (k + 1) * 0.32), STEIN_D)
    # Schranke (1,5 m), mit Durchgaengen
    for (a, b) in (((sx0, sy0, 0), (sx1, sy0 + t, 1.5)), ((sx0, sy1 - t, 0), (sx1, sy1, 1.5)), ((sx0, sy0, 0), (sx0 + t, sy1, 1.5)), ((sx1 - t, sy0, 0), (sx1, sy1, 1.5))):
        L = max(b[0] - a[0], b[1] - a[1]); n = int(L / 22.0); ax = 0 if b[0] - a[0] > b[1] - a[1] else 1
        for k in range(n):
            u0 = k / n; u1 = (k + 0.86) / n; a2 = list(a); b2 = list(b); a2[ax] = a[ax] + L * u0; b2[ax] = a[ax] + L * u1
            g.box(tuple(a2), tuple(b2), MARMOR)
    z0 = 1.6; hw = 13.0                                                           # Hofmauern
    def mauer(xa, ya, xb, yb, tor=None):
        d = 1.2
        if abs(xb - xa) > abs(yb - ya):
            if tor: g.box((xa, ya - d, z0), (tor - 4, ya + d, z0 + hw), MARMOR); g.box((tor + 4, ya - d, z0), (xb, ya + d, z0 + hw), MARMOR); g.box((tor - 4, ya - d, z0 + 8.5), (tor + 4, ya + d, z0 + hw), MARMOR)
            else: g.box((xa, ya - d, z0), (xb, ya + d, z0 + hw), MARMOR)
        else:
            if tor: g.box((xa - d, ya, z0), (xa + d, tor - 4, z0 + hw), MARMOR); g.box((xa - d, tor + 4, z0), (xa + d, yb, z0 + hw), MARMOR); g.box((xa - d, tor - 4, z0 + 8.5), (xa + d, tor + 4, z0 + hw), MARMOR)
            else: g.box((xa - d, ya, z0), (xa + d, yb, z0 + hw), MARMOR)
    mauer(TX0, TY0, FX1, TY0, tor=(TX1 + FX1) / 2); mauer(TX0, TY1, FX1, TY1, tor=(TX1 + FX1) / 2)
    mauer(TX0, TY0, TX0, TY1); mauer(FX1, TY0, FX1, TY1, tor=TYM); mauer(TX1, TY0, TX1, TY1, tor=TYM)                          # Ostseite: Schoenes Tor; Mitte: Nikanortor
    g.box((TX0, TY0, z0), (FX1, TY1, z0 + 0.25), PFLASTER)
    g.box((TX0, TY0, z0 + 0.25), (TX1, TY1, z0 + 2.2), STEIN)                       # innerer Hof liegt hoeher (15 Stufen)
    for k in range(6): g.box((TX1, TYM - 9, z0 + 0.25), (TX1 + (6 - k) * 0.8, TYM + 9, z0 + 0.25 + (k + 1) * 0.32), STEIN_D)
    zi = z0 + 2.2
    # Altar mit Rampe von Sueden
    ax, ay = ALTAR
    g.box((ax - 8, ay - 8, zi), (ax + 8, ay + 8, zi + 2.4), STEIN_D); g.box((ax - 7, ay - 7, zi + 2.4), (ax + 7, ay + 7, zi + 4.6), STEIN_D)
    g.quads([[(ax - 4, ay - 24, zi), (ax + 4, ay - 24, zi), (ax + 4, ay - 8, zi + 4.6), (ax - 4, ay - 8, zi + 4.6)]], STEIN_D)
    # Tempelhaus: Langhaus 36 m breit, 50 m hoch; Vorhalle 52 m breit
    hz = zi + 3.0; H_ = 50.0
    for k in range(10): g.box((HAUS_X1, TYM - 14, zi), (HAUS_X1 + (10 - k) * 0.7, TYM + 14, zi + (k + 1) * 0.3), MARMOR)
    g.box((HAUS_X0, TYM - 18, zi), (HAUS_X1 - 11, TYM + 18, hz + H_), MARMOR)
    g.box((HAUS_X1 - 11, TYM - 26, zi), (HAUS_X1, TYM + 26, hz + H_), MARMOR)
    g.box((HAUS_X1 - 0.2, TYM - 5.2, hz), (HAUS_X1 + 0.25, TYM + 5.2, hz + 22.0), (0.10, 0.08, 0.07))                        # Portal (offen, dunkel)
    g.box((HAUS_X1 + 0.05, TYM - 7.0, hz + 22.0), (HAUS_X1 + 0.5, TYM + 7.0, hz + 24.0), GOLD, 0.25)
    for sy in (-1, 1): g.box((HAUS_X1 + 0.05, TYM + sy * 6.1 - 0.9, hz), (HAUS_X1 + 0.5, TYM + sy * 6.1 + 0.9, hz + 22.0), GOLD, 0.25)
    for (p0, p1) in (((HAUS_X1 - 11.3, TYM - 26.3), (HAUS_X1 + 0.3, TYM - 25.5)), ((HAUS_X1 - 11.3, TYM + 25.5), (HAUS_X1 + 0.3, TYM + 26.3)), ((HAUS_X1 - 0.5, TYM - 26.3), (HAUS_X1 + 0.3, TYM + 26.3)),
                     ((HAUS_X0 - 0.3, TYM - 18.3), (HAUS_X1 - 11, TYM - 17.5)), ((HAUS_X0 - 0.3, TYM + 17.5), (HAUS_X1 - 11, TYM + 18.3)), ((HAUS_X0 - 0.3, TYM - 18.3), (HAUS_X0 + 0.5, TYM + 18.3))):
        g.box((p0[0], p0[1], hz + H_), (p1[0], p1[1], hz + H_ + 1.6), GOLD, 0.30)                                           # goldener Dachrand (Zinnen/Spitzen vereinfacht)
    for k in range(4): g.box((HAUS_X1 + 0.05, TYM - 20 + k * 0.01, hz + 30.0 + k * 4.2), (HAUS_X1 + 0.35, TYM + 20, hz + 30.6 + k * 4.2), GOLD, 0.2)   # Goldbaender an der Front
    g.box((HAUS_X0 - 0.3, TYM - 18.3, hz + H_ - 6.0), (HAUS_X1 - 11, TYM + 18.3, hz + H_ - 5.4), GOLD, 0.2)
    return g


def stadt(seed=5):
    """Haeuser der Stadt als Exemplare eines Einheitswuerfels (Flachdach): Oberstadt, Unterstadt/Davidsstadt, Neustadt im Nordwesten.
    Rueckgabe (Geo Einheitshaus, Exemplare [x, y, z, groesse, r, g, b]). Lage und Dichte sind eine Skizze."""
    rng = np.random.default_rng(seed)
    h = Geo(); h.box((-0.5, -0.5, -0.6), (0.5, 0.5, 0.42), (1, 1, 1)); h.box((-0.5, -0.5, 0.42), (0.5, -0.42, 0.50), (0.92, 0.92, 0.92)); h.box((-0.5, 0.42, 0.42), (0.5, 0.5, 0.50), (0.92, 0.92, 0.92))
    h.box((0.1, -0.2, 0.42), (0.45, 0.25, 0.62), (0.95, 0.95, 0.95))
    inst = []
    def gebiet(x0, x1, y0, y1, dichte, test):
        step = 13.0
        for x in np.arange(x0, x1, step):
            for y in np.arange(y0, y1, step):
                if rng.random() > dichte: continue
                xx, yy = x + rng.uniform(-3, 3), y + rng.uniform(-3, 3)
                if not test(xx, yy): continue
                if abs(xx) < PX + 14 and -PY - 14 < yy < ANT[3] + 12: continue
                s = rng.uniform(7.5, 12.5); c = np.array((0.72, 0.66, 0.55)) * rng.uniform(0.80, 1.06)
                inst.append([xx, yy, float(gelaende(xx, yy)) + 0.6 * s * 0.0 + 0.55 * s, s, *c])
    gebiet(-780, -175, -700, 230, 0.86, lambda x, y: True)                                                    # Oberstadt
    gebiet(-175, 150, -1000, -250, 0.80, lambda x, y: abs(x - (-20 - 0.12 * (y + 250))) < 150 + 0.05 * (y + 1000))   # Davidsstadt
    gebiet(-620, -160, 230, 520, 0.80, lambda x, y: True)                                                     # Zweites Viertel
    gebiet(-160, 260, 300, 620, 0.35, lambda x, y: y > 300 + 0.2 * x)                                         # Bezetha (locker bebaut)
    return h, np.array(inst, np.float32)


PALAST = (-760.0, -700.0, -120.0, 190.0)   # Herodespalast am Westrand (x0, x1, y0, y1) – Lage nach den Grabungen (Zitadelle/Kischle), Umriss vereinfacht


def mauern():
    """Stadtmauern (Verlauf vereinfacht: Erste Mauer um Oberstadt und Davidsstadt, Zweite Mauer bis zur Antonia), Herodespalast mit drei Tuermen."""
    g = Geo(); col = (0.66, 0.60, 0.50)
    def zug(P, h=9.0, d=2.2, tuerme=70.0):
        for (xa, ya), (xb, yb) in zip(P, P[1:]):
            L = math.hypot(xb - xa, yb - ya); n = max(1, int(L / 12.0)); ang = math.atan2(yb - ya, xb - xa)
            for k in range(n):
                u = (k + 0.5) / n; x, y = xa + (xb - xa) * u, ya + (yb - ya) * u; z = float(gelaende(x, y))
                b = Geo().box((-L / n / 2 - 0.3, -d / 2, -8), (L / n / 2 + 0.3, d / 2, h), col); I.add(g, b, I.tr(x, y, z) @ I.rz(ang))
            for k in range(int(L / tuerme) + 1):
                u = k / max(1, int(L / tuerme)); x, y = xa + (xb - xa) * u, ya + (yb - ya) * u; z = float(gelaende(x, y))
                g.box((x - 4, y - 4, z - 8), (x + 4, y + 4, z + h + 4.5), tuple(c * 0.95 for c in col))
    zug([(-PX, 60), (-300, 70), (-700, 200), (-770, 200), (-790, -300), (-740, -720), (-420, -900), (-60, -1060), (120, -980), (170, -600), (PX + 3, -PY)])
    zug([(-560, 110), (-600, 420), (-330, 540), (-150, 420), (ANT[0], ANT[3])])
    x0, x1, y0, y1 = PALAST; z = float(gelaende((x0 + x1) / 2, (y0 + y1) / 2))
    g.box((x0, y0, z - 10), (x1, y1, z + 12), (0.78, 0.72, 0.60)); g.box((x0 + 12, y0 + 14, z + 12), (x1 - 12, y1 - 14, z + 12.4), (0.36, 0.44, 0.30))
    for k, ht in enumerate((40.0, 34.0, 30.0)): g.box((x1 - 20, y1 + 6 + k * 26, z - 10), (x1, y1 + 26 + k * 26, z + ht), (0.74, 0.68, 0.57))     # Phasael, Hippikus, Mariamne (Hoehen gerundet)
    return g


def hof_frei(x, y, rand=2.5):
    """True, wo im aeusseren Hof Menschen stehen koennen (nicht in Hallen, nicht im inneren Bezirk, nicht vor der Antonia-Treppe)."""
    x = np.asarray(x); y = np.asarray(y)
    ok = (np.abs(x) < PX - HT - rand) & (y > -PY + ST + rand) & (y < PY - HT - rand)
    ok &= ~((x > SOREG[0] - rand) & (x < SOREG[1] + rand) & (y > SOREG[2] - rand) & (y < SOREG[3] + rand))
    return ok


def dachposten(abstand=9.0):
    """Standorte der Posten auf den Hallendaechern: [(x, y, z, blickwinkel)] – an der hofseitigen Kante, Blick in den Hof."""
    P = []
    for y in np.arange(-PY + ST + 8, PY - HT - 4, abstand):
        P.append((-PX + HT - 1.3, y, DZ, 0.0)); P.append((PX - HT + 1.3, y, DZ, math.pi))
    for x in np.arange(-PX + HT + 6, PX - HT - 4, abstand): P.append((x, PY - HT + 1.3, DZ, -math.pi / 2))
    for x in np.arange(-PX + 6, PX - 4, abstand): P.append((x, -PY + ST - 1.3, SH_S, math.pi / 2))
    return P
