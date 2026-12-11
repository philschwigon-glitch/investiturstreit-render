"""Jerusalem um das Jahr 30 als EIN Modell. Einheiten Meter, x Ost, y Nord, Ursprung = Felsendom (siehe prep.py),
z = Hoehe ueber Meer minus Z0. Lage des Tempelbergs und der Schauplaetze: gemessen in der Ordnance Survey 1865
(quellen/extern), Baumasse: quellen/faktencheck-tempel-recherche.md. Angenommenes: quellen/annahmen-modell.md.
"""
import math, os
import numpy as np
from scipy.ndimage import gaussian_filter
from drei import Geo, ROOT

Z0 = 700.0
ELLE = 0.525
HOF = 38.0                                    # Hofniveau des Tempelbergs (738 m)
# Ecken der Plattform (OS 1865)
SW, SO, NO, NW = (-65.0, -237.0), (223.0, -185.0), (167.0, 278.0), (-155.0, 243.0)
PLATT = np.array([SW, SO, NO, NW])
TA = math.radians(6.9)                        # Tempelachse: y' laeuft wie die Ostmauer (6,9 Grad westlich von Nord)
# Schauplaetze (x, y)
GOLGATHA = (-545.0, 58.0); COENACULUM = (-596.0, -710.0); GETHSEMANE = (407.0, 144.0); SILOAH = (-38.0, -832.0)
KAIPHAS = (-570.0, -620.0)                    # Annahme: Kuppe der Oberstadt (armenische Ueberlieferung); kein Befund
KAIPHAS_DREH = 0.12                           # Drehung des Hauses (Rahmen(KAIPHAS, KAIPHAS_DREH)): x' zeigt zum Tor (Ostseite)
KAIPHAS_TOR = (-546.2, -617.1, 0.0)           # Tor des Hauses zur Gasse (x, y, Boden); z setzt Gelaende()
KAIPHAS_HOF = (-570.0, -620.0, 0.0)           # Mitte des Innenhofs (Feuer der Knechte, Mk 14,54); z setzt Gelaende()
KAIPHAS_SAAL = (-571.8, -605.1, 0.0)          # Mitte des Saals im Obergeschoss des Nordfluegels (Fussboden 4,7 m ueber dem Hof); z setzt Gelaende()
HANNAS = (-309.0, -312.0)                     # 'Palatial Mansion' im Herodianischen Viertel (Ritmeyer: Haus des Hannas; Zuweisung offen)
PALAST = (-740.0, -560.0, -612.0, -215.0)     # x0, y0, x1, y1 Palast des Herodes / Praetorium (Lage: Zitadelle und suedlich davon)
PALAST_PLATZ = (-610.0, -341.0, -566.0, -277.0)   # gepflasterter Platz vor dem Osttor des Palasts (angenommen; 'Lithostrotos', Joh 19,13)
PALAST_TERRASSE = (-605.0, -309.0, 0.0)       # Standplatz einer Figur auf der Terrasse ueber dem Platz; z setzt Gelaende() (Hoehe des Platzes + 3,2 m)
PALAST_HOF = (-586.0, -309.0, 0.0)            # Mitte des Platzes davor (fuer eine Menge); z setzt Gelaende()
BETHANIEN = (2300.0, -767.0)                  # el-Azarije am Osthang des Oelbergs, 15 Stadien von Jerusalem (Joh 11,18)
BETHPHAGE = (1330.0, -175.0)                  # am Weg ueber den Oelberg (Mk 11,1); genaue Lage unbekannt

STEIN = np.array([0.86, 0.81, 0.72]); STEIN_D = np.array([0.72, 0.67, 0.58]); MARMOR = np.array([0.97, 0.96, 0.93])
GOLD = np.array([0.93, 0.64, 0.20]); FEUER0 = np.array([1.0, 0.55, 0.18]); HOLZ = np.array([0.42, 0.30, 0.19]); PFLASTER = np.array([0.80, 0.77, 0.70]); ERDE = np.array([0.52, 0.46, 0.36])

_rng = np.random.default_rng(30)

# ---------------------------------------------------------------------------------------------------------
OPHEL = 38.0 - 19.5      # Platz vor den Hulda-Toren (718,5 m): 6,5 m unter den Torschwellen (725 m)

class Gelaende:
    def __init__(self):
        d = np.load(os.path.join(ROOT, "data", "gelaende.npz")); self.r, self.d = float(d["r"]), float(d["d"])
        z = gaussian_filter(d["z"].astype(float), 1.6) - Z0
        g = np.arange(-self.r, self.r + 1, self.d); X, Y = np.meshgrid(g, g)
        inn = inpoly(X, Y, PLATT, 12.0)                       # unter der Plattform bleibt der Fels unter dem Hof
        z = np.where(inn, np.minimum(z, HOF - 3.0), z)
        for L, br in TAELER:                                   # Taeler auf den Stand um 30 vertiefen (heute verfuellt), siehe quellen/recherche-gelaende.md
            z = z - senke(X, Y, z, g, np.asarray(L, float), br)
        for (mx, my, rr, tief) in MULDEN:
            d = np.hypot(X - mx, Y - my) * (1 + 0.18 * np.sin(np.arctan2(Y - my, X - mx) * 5 + 1.0)); z = z - np.round(tief * np.clip(1.25 - d / rr, 0, 1) ** 0.6 * (d < rr * 1.25) / 3.2) * 3.2   # Abbaustufen
        z = np.where(inn, np.minimum(z, HOF - 3.0), z)
        d_ = np.asarray(SO, float) - np.asarray(SW, float); L_ = float(np.hypot(*d_)); e_ = d_ / L_        # Platz vor der Suedmauer: der heutige Schutt lag um 30 nicht
        xs_ = (X - SW[0]) * e_[0] + (Y - SW[1]) * e_[1]; ys_ = -(X - SW[0]) * e_[1] + (Y - SW[1]) * e_[0]
        wx = np.clip((xs_ - 5) / 25, 0, 1) * np.clip((240 - xs_) / 25, 0, 1); wy = np.clip((ys_ + 95) / 40, 0, 1) * (ys_ < 14)
        z = np.where((wx * wy) > 0, z - (wx * wy) * np.maximum(z - OPHEL, 0), z)
        m_ = (xs_ > -6) & (xs_ < 248) & (ys_ > -80) & (ys_ < 14); z = np.where(m_, np.minimum(z, OPHEL - 0.7), z)          # unter dem Pflaster liegt das Gelaende sicher tiefer
        global PALAST_TERRASSE, PALAST_HOF
        j0 = int(round((-360 + self.r) / self.d)); i0 = int(round((-700 + self.r) / self.d)); zb = float(z[j0, i0]) + 1.5          # Palast: Podium (siehe palast())
        m_ = (X > PALAST[0] - 12) & (X < PALAST[2] + 12) & (Y > PALAST[1] - 12) & (Y < PALAST[3] + 30); z = np.where(m_, np.minimum(z, zb - 0.8), z)
        a_, b_, c_, d_ = PALAST_PLATZ; m_ = (X > a_ - 1) & (X < c_ + 1) & (Y > b_ - 1) & (Y < d_ + 1); self.zplatz = zp = float(np.median(z[m_]))
        m_ = (X > a_ - 12) & (X < c_ + 12) & (Y > b_ - 12) & (Y < d_ + 12); z = np.where(m_, np.minimum(z, zp - 0.6), z)
        PALAST_TERRASSE = (PALAST_TERRASSE[0], PALAST_TERRASSE[1], zp + 3.2); PALAST_HOF = (PALAST_HOF[0], PALAST_HOF[1], zp)
        cx, cy, hx, hy, a = TEICHE[4]                          # Teich noerdlich des Palasts: Umgebung auf eine Hoehe bringen (am Hang stand er sonst als 20 m hoher leerer Kasten)
        dd = np.maximum(np.maximum(np.abs(X - cx) - hx - 14, np.abs(Y - cy) - hy - 14), 0.0); w = np.clip(1 - dd / 45.0, 0, 1); w = w * w * (3 - 2 * w)
        lvl = float(np.median(z[(np.abs(X - cx) < hx + 9) & (np.abs(Y - cy) < hy + 9)])); z = z + w * (lvl - z)
        self.sohle = []
        for (cx, cy, hx, hy, a) in TEICHE:                     # Teiche: Boden einebnen
            c_, s_ = math.cos(a), math.sin(a); lx = (X - cx) * c_ + (Y - cy) * s_; ly = -(X - cx) * s_ + (Y - cy) * c_
            m = (np.abs(lx) < hx + 7) & (np.abs(ly) < hy + 7); f = float(z[m].min()) - 3.0 if m.any() else 0.0; z = np.where(m, f, z); self.sohle.append(f)
        self.z = z; self.g = g; self.zs = gaussian_filter(z, 30.0, mode="nearest")                    # geglaettet: Ansatz fuer das Fernland
        self.Eo, Lo = kante(SO, NO); self.xo = Lo * 0.47
        global KAIPHAS_TOR, KAIPHAS_HOF, KAIPHAS_SAAL
        Rk = Rahmen(KAIPHAS, KAIPHAS_DREH); zk = float(self.h(*KAIPHAS)) + 0.3; f3 = lambda q, z_: (float(q[0]), float(q[1]), z_)
        KAIPHAS_TOR = f3(Rk.P(24.0, 0.0), zk); KAIPHAS_HOF = f3(Rk.P(0.0, 0.0), zk); KAIPHAS_SAAL = f3(Rk.P(0.0, 15.0), zk + 4.7)

    def _bil(self, z, x, y):
        u = np.clip((x + self.r) / self.d, 0, len(self.g) - 1.001); v = np.clip((y + self.r) / self.d, 0, len(self.g) - 1.001)
        i = u.astype(int); j = v.astype(int); fu = u - i; fv = v - j
        return z[j, i] * (1 - fu) * (1 - fv) + z[j, i + 1] * fu * (1 - fv) + z[j + 1, i] * (1 - fu) * fv + z[j + 1, i + 1] * fu * fv

    def h(self, x, y):
        """Gelaendehoehe. Innerhalb von +-r das vermessene Raster; ausserhalb frei fortgesetzt (fernland). An der Osttreppe ist der Hang
        so weit abgetragen, dass die Stufen frei liegen."""
        x = np.asarray(x, float); y = np.asarray(y, float); z = self._bil(self.z, x, y)
        dout = np.maximum(np.maximum(np.abs(x), np.abs(y)) - self.r, 0.0)
        if np.any(dout > 0):
            w = np.clip(dout / 800.0, 0, 1); w = w * w * (3 - 2 * w); z = z * (1 - w) + w * (self._bil(self.zs, x, y) + fernland(x, y, dout, self.r))
        nah = (np.abs(x - 205) < 70) & (np.abs(y - 10) < 75)
        if np.any(nah):
            E = self.Eo; xs = (x - E.o[0]) * E.c + (y - E.o[1]) * E.s - self.xo; ys = -(x - E.o[0]) * E.s + (y - E.o[1]) * E.c
            st = HOF - 9.5 - 0.5 * np.clip(-7.0 - xs, 0, 30) - 0.45 * np.clip(-6.5 - ys, 0, 6) * ((xs > -52) & (xs < -27))      # Oberflaeche von Absatz, Lauf und Stufen zum Weg
            dd = np.hypot(np.maximum(np.maximum(-47.0 - xs, xs - 9.0), 0), np.maximum(np.maximum(-13.0 - ys, ys - 6.0), 0))
            z = np.where(nah, np.minimum(z, st - 0.9 + 0.55 * np.maximum(dd - 5.0, 0) + 1e3 * (ys > 10.0)), z)    # auch ein Stueck hinter der Mauerflucht: sonst zieht das Netz einen Keil 'Sand' ueber die unteren Stufen
        return z

def fernland(x, y, dout, r):
    """Zuschlag zur geglaetteten Randhoehe ausserhalb des vermessenen Rasters. Frei (nur der grosse Zug stimmt): im Westen, Norden und Sueden
    Bergland auf gleicher Hoehe, nach Osten Abfall durch die Wueste Juda zum Jordangraben (rund 45 m je km), von Wadis zerfurcht."""
    a = np.clip(dout / 1500.0, 0, 1)
    hz = 34 * np.sin(x * 0.0021 + 1.3 * np.sin(y * 0.0013 + 0.5)) * np.sin(y * 0.0017 + 0.9) + 20 * np.sin(x * 0.0043 + 2.0) * np.sin(y * 0.0051 + 0.8 * np.sin(x * 0.002)) + 7 * np.sin(x * 0.011 + y * 0.004) * np.sin(y * 0.013)
    ost = np.clip(x - r, 0, None); wadi = 1 - np.abs(np.sin(y * 0.0024 + 0.7 * np.sin(x * 0.0013) + 1.0))
    return a * hz - 0.045 * ost - np.clip(ost / 2500.0, 0, 1) * 55 * wadi ** 2 + 0.006 * np.clip(-x - r, 0, None)

# Talachsen: (x, y, Sohlenhoehe um 30 in m ue. M.), dazu die halbe Breite der Eintiefung. Werte: quellen/recherche-gelaende.md, Tabelle 7
TAELER = [([(330, 420, 690), (305, 100, 677), (292, 0, 675), (272, -250, 666), (205, -420, 650), (150, -548, 638), (95, -750, 626), (50, -950, 612), (50, -1250, 598), (80, -1700, 580)], 70.0),   # Kidron
          ([(-230, 330, 738), (-160, 100, 724), (-113, -135, 714), (-106, -238, 711), (-80, -500, 683), (-48, -700, 655), (-32, -825, 634), (0, -880, 625), (50, -950, 612)], 50.0),             # Tyropoeon
          ([(-640, -160, 760), (-470, -105, 741), (-300, -118, 727), (-170, -130, 717)], 42.0),                                                                                               # Quertal
          ([(-20, 560, 738), (45, 376, 729), (150, 300, 703), (212, 238, 688), (300, 100, 678)], 48.0),                                                                                        # Bethzeita-Tal
          ([(-860, -300, 748), (-842, -499, 733), (-800, -800, 703), (-620, -1040, 668), (-300, -1150, 634), (50, -1250, 598)], 65.0),                                                         # Hinnom
          ([(-175, 318, 740), (-40, 334, 738)], 24.0)]                                                                                                                                         # Graben noerdlich der Antonia
MULDEN = [(-545.0, 58.0, 75.0, 13.0)]                     # alter Steinbruch bei Golgatha: Umland 5-12 m unter der Felskuppe (761 m)

def senke(X, Y, z, g, L, breite):
    """Eintiefung entlang einer Talachse: an der Achse bis auf die Sohlenhoehe, nach aussen weich auslaufend."""
    d = np.full(X.shape, 1e9); zt = np.zeros(X.shape)
    for a, b in zip(L[:-1], L[1:]):
        ab = b[:2] - a[:2]; u = np.clip(((X - a[0]) * ab[0] + (Y - a[1]) * ab[1]) / max(ab @ ab, 1e-9), 0, 1)
        dd = np.hypot(X - a[0] - ab[0] * u, Y - a[1] - ab[1] * u); m = dd < d; d = np.where(m, dd, d); zt = np.where(m, a[2] + (b[2] - a[2]) * u - Z0, zt)
    w = np.exp(-(d / breite) ** 2)
    return np.maximum(0.0, z - zt) * w * (d < breite * 3) * np.clip(1.0 - (np.maximum(0, d - breite * 0.3) / (breite * 2.7)) * 0.0, 0, 1) * 0.92

def inpoly(x, y, P, rand=0.0):
    """Punkt im Vieleck (gerade-ungerade). rand > 0: Vieleck vorher um rand vom Schwerpunkt aus vergroessert (grob)."""
    P = np.asarray(P, float)
    if rand: c = P.mean(0); d = P - c; P = c + d * (1 + rand / np.linalg.norm(d, axis=1, keepdims=True))
    x = np.asarray(x, float); y = np.asarray(y, float); inside = np.zeros(x.shape, bool)
    for (x0, y0), (x1, y1) in zip(P, np.roll(P, -1, 0)):
        c = ((y0 > y) != (y1 > y)) & (x < (x1 - x0) * (y - y0) / (y1 - y0 + 1e-12) + x0)
        inside ^= c
    return inside

def dist_linie(x, y, L):
    """Kleinster Abstand der Punkte (x, y) zum Linienzug L."""
    L = np.asarray(L, float); x = np.asarray(x, float); y = np.asarray(y, float); d = np.full(x.shape, 1e9)
    for a, b in zip(L[:-1], L[1:]):
        ab = b - a; u = np.clip(((x - a[0]) * ab[0] + (y - a[1]) * ab[1]) / max(ab @ ab, 1e-9), 0, 1)
        d = np.minimum(d, np.hypot(x - a[0] - ab[0] * u, y - a[1] - ab[1] * u))
    return d

# ---------------------------------------------------------------------------------------------------------
def kisten(g, cx, cy, hx, hy, ang, z0, z1, col, emi=0.0, boden=False):
    """Viele gedrehte Quader auf einmal. Mitte (cx, cy), halbe Seiten (hx, hy), Winkel ang (Bogenmass, gegen den Uhrzeiger)."""
    cx, cy, hx, hy, ang, z0, z1 = [np.atleast_1d(np.asarray(a, float)) for a in (cx, cy, hx, hy, ang, z0, z1)]
    if len(cx) == 0: return g
    n = max(len(a) for a in (cx, cy, hx, hy, ang, z0, z1))
    cx, cy, hx, hy, ang, z0, z1 = [np.broadcast_to(a, (n,)) for a in (cx, cy, hx, hy, ang, z0, z1)]
    c, s = np.cos(ang), np.sin(ang); V = np.zeros((n, 8, 3))
    for k, (sx, sy, top) in enumerate([(-1, -1, 0), (1, -1, 0), (1, 1, 0), (-1, 1, 0), (-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)]):
        lx, ly = sx * hx, sy * hy
        V[:, k, 0] = cx + lx * c - ly * s; V[:, k, 1] = cy + lx * s + ly * c; V[:, k, 2] = z1 if top else z0
    F = [[4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]] + ([[0, 3, 2, 1]] if boden else [])
    Q = V[:, F].reshape(-1, 4, 3)
    col = np.asarray(col, np.float32)
    if col.ndim == 2: col = np.repeat(col, len(F), 0)
    e = np.asarray(emi, np.float32)
    if e.ndim == 1: e = np.repeat(e, len(F), 0)
    g.quads(Q, col, e); return g

def oktaeder(g, cx, cy, cz, rx, rz, col, emi=0.0):
    cx, cy, cz, rx, rz = [np.atleast_1d(np.asarray(a, float)) for a in (cx, cy, cz, rx, rz)]; n = len(cx)
    rx = np.broadcast_to(rx, (n,)); rz = np.broadcast_to(rz, (n,)); cz = np.broadcast_to(cz, (n,)); C = np.stack([cx, cy, cz], 1)
    D = np.array([[1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0]], float); T = []
    for k in range(4):
        a = C + D[k] * rx[:, None]; b = C + D[(k + 1) % 4] * rx[:, None]
        up = C + np.array([0, 0, 1.0]) * rz[:, None]; dn = C - np.array([0, 0, 1.0]) * rz[:, None]
        T.append(np.stack([a, b, up], 1)); T.append(np.stack([b, a, dn], 1))
    T = np.concatenate(T, 0); col = np.asarray(col, np.float32)
    if col.ndim == 2: col = np.tile(col, (8, 1))
    g.tris(T, col, emi); return g

def kugeln(g, cx, cy, cz, rx, rz, col, seg=7, ringe=4):
    """Viele flachgedrueckte Kugeln (Baumkronen) mit glatten Normalen."""
    th = np.linspace(-math.pi / 2, math.pi / 2, ringe + 1); ph = np.linspace(0, 2 * math.pi, seg + 1)
    U = np.stack([np.cos(th)[:, None] * np.cos(ph)[None], np.cos(th)[:, None] * np.sin(ph)[None], np.repeat(np.sin(th)[:, None], seg + 1, 1)], -1)
    Q = np.stack([U[:-1, :-1], U[:-1, 1:], U[1:, 1:], U[1:, :-1]], 2).reshape(-1, 4, 3); T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0)   # (k,3,3)
    n = len(cx); S = np.stack([rx, rx, rz], 1)[:, None, None, :]; C = np.stack([cx, cy, cz], 1)[:, None, None, :]
    P = (T[None] * S + C).reshape(-1, 3, 3); N = np.broadcast_to(T[None], (n,) + T.shape).reshape(-1, 3, 3)
    col = np.asarray(col, np.float32)
    if col.ndim == 2: col = np.repeat(col, len(T), 0)
    g.tris(P, col, 0.0, N); return g

WEG_HUB = 0.10; WEG_NAH = 1050.0             # Wegbaender im Nahbereich (|x|, |y| < 1050 m): 0,10 m ueber der gezeichneten Gelaendeflaeche; draussen 0,35 m (grobe Maschen)
def band_mitte(L):
    """Mittellinie eines Wegbands: alle 5 m abgetastet, dreimal 1-2-1 geglaettet (so zeichnet band())."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], max(2, int(s[-1] / 5.0)) + 1); P = np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1)
    for _ in range(3): P[1:-1] = (P[:-2] + P[1:-1] * 2 + P[2:]) / 4
    return P

def weg_hub(x, y, hub=0.35, nah=WEG_HUB):
    """Hub eines Wegbands ueber der gezeichneten Gelaendeflaeche: nah (Stadt und Umgebung) 0,10 m, jenseits von 1,1 km der alte Wert."""
    r = np.maximum(np.abs(np.asarray(x, float)), np.abs(np.asarray(y, float))); w = np.clip((r - WEG_NAH) / 50.0, 0, 1); return nah + (hub - nah) * w

def band(g, G, L, breite, col, hub=0.35, netz=False, nah=None):
    """Weg als Band auf dem Gelaende. netz=True: nie unter der gezeichneten Gelaendeflaeche (siehe netz_h) – noetig fuer alles jenseits von 1,1 km.
    nah=None: wie bisher (Raender alle 5 m auf max(Rand, Mitte) + hub).  nah=Hub (z. B. WEG_HUB): im Nahbereich liegt das Band alle 1,25 m und in drei
    Spuren (Rand, Mitte, Rand) genau 'nah' ueber der GEZEICHNETEN Gelaendeflaeche – Figuren auf weg_h() stehen dann nur noch 'nah' tief, auf weg_z() gar nicht."""
    H = (lambda x_, y_: np.maximum(G.h(x_, y_), netz_h(G, x_, y_))) if netz else G.h
    P = band_mitte(L)
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    A = P + nrm * breite / 2; B = P - nrm * breite / 2
    za = np.maximum(H(A[:, 0], A[:, 1]), H(P[:, 0], P[:, 1])) + hub; zb = np.maximum(H(B[:, 0], B[:, 1]), H(P[:, 0], P[:, 1])) + hub
    if nah is None:
        A3 = np.column_stack([A, za]); B3 = np.column_stack([B, zb])
        g.quads(np.stack([B3[:-1], B3[1:], A3[1:], A3[:-1]], 1), col); return g
    k = np.arange(len(P)); kf = np.linspace(0, len(P) - 1, (len(P) - 1) * 4 + 1); ip = lambda V: np.stack([np.interp(kf, k, V[:, i]) for i in range(V.shape[1])], 1)
    Af, Bf, Pf = ip(A), ip(B), ip(P); zaf = np.interp(kf, k, za); zbf = np.interp(kf, k, zb)
    w = np.clip((np.maximum(np.abs(Pf[:, 0]), np.abs(Pf[:, 1])) - WEG_NAH) / 50.0, 0, 1)                 # 0 = nah, 1 = fern (alte Regel)
    Hn = lambda Q: np.maximum(G.h(Q[:, 0], Q[:, 1]), netz_h(G, Q[:, 0], Q[:, 1])) + nah
    z_a = Hn(Af) * (1 - w) + zaf * w; z_b = Hn(Bf) * (1 - w) + zbf * w; z_m = Hn(Pf) * (1 - w) + (zaf + zbf) / 2 * w
    A3 = np.column_stack([Af, z_a]); B3 = np.column_stack([Bf, z_b]); M3 = np.column_stack([Pf, z_m])
    g.quads(np.stack([B3[:-1], B3[1:], M3[1:], M3[:-1]], 1), col); g.quads(np.stack([M3[:-1], M3[1:], A3[1:], A3[:-1]], 1), col); return g

# Wege vor der Stadt (Verlauf frei nach dem Gelaende; Richtungen: Jericho/Bethanien, Bethlehem, Joppe, Damaskus)
WEGE = [[(209.6, -6.5), (236, -4), (266, 30), (300, 80), (366, 136), (372, 190), (440, 205), (560, 175), (760, 90), (1000, -40), (1300, -260), (1700, -500), (2600, -900)],      # Osttor - Gethsemane - Oelberg - Bethanien/Jericho
        [(-15, -972), (30, -1100), (40, -1400), (-60, -1900), (-200, -2900)],                                                            # vom Tor bei Siloah nach Sueden
        [(-750, -215), (-900, -160), (-1200, -60), (-1700, 60), (-2900, 300)],                                                           # nach Joppe
        [(-470, 440), (-480, 700), (-460, 1000), (-420, 1500), (-380, 2900)],                                                            # nach Norden (Damaskus)
        [(-436, -150), (-470, -60), (-497, 40), (-520, 200), (-560, 420), (-640, 800)],                                                  # vom Gennath-Tor an Golgatha vorbei
        [(-672, -872), (-760, -900), (-830, -760), (-900, -500), (-1300, -700), (-2200, -1600)],                                         # vom Essenertor nach Bethlehem/Hebron
        [(158, -318), (230, -330), (300, -200), (300, 80)],
        [(366, 136), (374, 138)]]                                                                              # Kidrontor - Talweg

_WEGNETZ = []
def wegnetz():
    """Alle Wegbaender des Modells als (Mittellinie wie gezeichnet, Breite): Wege vor der Stadt, Fernwege, Strassen und Gassen, Dorfwege."""
    bx, by = BETHANIEN; px, py = BETHPHAGE
    dorfwege = ([(bx - 8, by + 6), (bx - 25, by + 45), (bx + 5, by + 80)], [(bx + 12, by - 6), (bx + 30, by - 55), (bx + 70, by - 95)], [(bx - 90, by + 20), (bx - 30, by + 30), (bx + 60, by + 25), (bx + 110, by + 5)], [(1296, -256), (px - 12, py - 30), (px, py + 20)])
    return [(L, 5.0) for L in WEGE] + [(WEG_GETHSEMANE, 5.0), (TAL_STRASSE, 8.0), (OST_WEST, 5.0)] + [(L, 4.6) for L in GASSEN] + [(L, 7.0) for L in FERNWEGE] + [(L, 3.0) for L in dorfwege]

def weg_frei(x, y, rand=1.5):
    """True, wo (x, y) NICHT auf einem Weg liegt: Abstand zur Mittellinie > halbe Wegbreite + rand (rand: Zahl oder Feld, z. B. Kronenradius).
    Rueckmeldung 7: nichts darf quer ueber einem Weg liegen oder darauf stehen (Feldmauern, Bloecke, Baeume, Zelte)."""
    from scipy.spatial import cKDTree
    if not _WEGNETZ:
        for b in sorted(set(b_ for _, b_ in wegnetz())):
            Q = []
            for L, b_ in wegnetz():
                if b_ != b: continue
                P = band_mitte(L); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); t = np.arange(0, u[-1] + 0.4, 0.4); Q.append(np.stack([np.interp(t, u, P[:, 0]), np.interp(t, u, P[:, 1])], 1))
            _WEGNETZ.append((cKDTree(np.concatenate(Q)), b))
    x = np.asarray(x, float); y = np.asarray(y, float); ok = np.ones(x.shape, bool)
    if x.size == 0: return ok
    Q = np.stack([x.ravel(), y.ravel()], 1); rand = np.broadcast_to(np.asarray(rand, float), x.shape)
    for T, b in _WEGNETZ: ok &= T.query(Q)[0].reshape(x.shape) > b / 2 + rand
    return ok

def haus_im_weg(x, y, hx, hy, dreh, rand=0.3):
    """True fuer Rechtecke (Mitte, halbe Seiten, Drehung), deren Umriss in einen Weg ragt (12 Punkte des Umrisses geprueft)."""
    c, s = np.cos(dreh), np.sin(dreh); im = np.zeros(np.shape(x), bool)
    for u, v in ((-1, -1), (0, -1), (1, -1), (1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-0.5, -1), (0.5, -1), (-0.5, 1), (0.5, 1), (-1, -0.5), (-1, 0.5), (1, -0.5), (1, 0.5)):
        im |= ~weg_frei(x + u * hx * c - v * hy * s, y + u * hx * s + v * hy * c, rand)
    return im

class Rahmen:
    """Gedrehtes Achsenkreuz: Ursprung o, x' in Richtung Winkel a."""
    def __init__(self, o, a): self.o = np.asarray(o, float); self.a = a; self.c, self.s = math.cos(a), math.sin(a)
    def P(self, x, y): return self.o[0] + x * self.c - y * self.s, self.o[1] + x * self.s + y * self.c
    def kiste(self, g, x0, y0, z0, x1, y1, z1, col, emi=0.0):
        cx, cy = self.P((x0 + x1) / 2, (y0 + y1) / 2)
        return kisten(g, cx, cy, abs(x1 - x0) / 2, abs(y1 - y0) / 2, self.a, z0, z1, col, emi)
    def saeulen(self, g, xs, ys, z0, z1, r, col):
        X, Y = np.meshgrid(np.atleast_1d(xs), np.atleast_1d(ys)); cx, cy = self.P(X.ravel(), Y.ravel())
        kisten(g, cx, cy, r, r, self.a + math.pi / 4, z0, z1, col); kisten(g, cx, cy, r, r, self.a, z0, z1, col)   # achteckig
        kisten(g, cx, cy, r * 1.35, r * 1.35, self.a, z1 - 0.9, z1, col)                                              # Kapitell

def ring(R, g, x0, y0, x1, y1, z0, z1, w, col, emi=0.0):
    R.kiste(g, x0, y0, z0, x1, y0 + w, z1, col, emi); R.kiste(g, x0, y1 - w, z0, x1, y1, z1, col, emi)
    R.kiste(g, x0, y0 + w, z0, x0 + w, y1 - w, z1, col, emi); R.kiste(g, x1 - w, y0 + w, z0, x1, y1 - w, z1, col, emi)

def kante(A, B):
    A = np.asarray(A, float); B = np.asarray(B, float); d = B - A
    return Rahmen(A, math.atan2(d[1], d[0])), float(np.hypot(*d))

FEIN = (-640.0, -30.0, -470.0, 150.0)        # Fenster um Golgatha, in dem das Gelaendenetz 0,5 m fein ist und der Boden 'gemalt' wird (golgatha_boden)
NETZ = ((1100.0, 5.0, 0.0), (1700.0, 10.0, 0.0), (3500.0, 25.0, 0.3), (13000.0, 100.0, 1.6))     # Ringe des Gelaendenetzes: (halbe Kantenlaenge, Masche, Absenkung) – wie in gelaende_netz()
def netz_h(G, x, y):
    """Hoehe der GEZEICHNETEN Gelaendeflaeche (Dreiecke des Netzes). Weit draussen sind die Maschen 25 und 100 m gross, dort weicht die Flaeche um
    Meter von G.h ab: Wege, Kreuze, Lichter und Figuren in der Ferne gehoeren auf max(G.h, netz_h)."""
    x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float)); r = np.maximum(np.abs(x), np.abs(y)); out = np.full(x.shape, -1e9); inn = 0.0
    for (R_, d, senke_) in NETZ:
        k = (r >= inn - d) & ((r <= R_ + 1e-6) | (R_ == NETZ[-1][0]))
        if np.any(k):
            nmax = 2 * R_ / d - 1; u = (x[k] + R_) / d; v = (y[k] + R_) / d; i = np.clip(np.floor(u), 0, nmax); j = np.clip(np.floor(v), 0, nmax); fu = np.clip(u - i, 0, 1); fv = np.clip(v - j, 0, 1)
            xa = i * d - R_; ya = j * d - R_; z0 = G.h(xa, ya); z1 = G.h(xa + d, ya); z2 = G.h(xa + d, ya + d); z3 = G.h(xa, ya + d)
            out[k] = np.maximum(out[k], np.where(fu >= fv, z0 + fu * (z1 - z0) + fv * (z2 - z1), z0 + fu * (z2 - z3) + fv * (z3 - z0)) - senke_)
        inn = R_
    fz = (x >= FEIN[0]) & (x <= FEIN[2]) & (y >= FEIN[1]) & (y <= FEIN[3])                              # Golgatha: dort ist das Netz 0,5 m fein = G.h
    if np.any(fz): out[fz] = G.h(x[fz], y[fz])
    return out

def weg_h(G, x, y):
    """Hoehe der gezeichneten Gelaendeflaeche unter einem Weg (ohne den Hub des Bandes): fuer Figuren, Kreuze und Lichter entlang WEGE_LANG.
    Wer genau AUF dem Band stehen soll, nimmt weg_z()."""
    return np.maximum(G.h(x, y), netz_h(G, x, y))

def weg_z(G, x, y, hub=0.35):
    """Oberkante eines Wegbands an (x, y) – fuer Figuren, die AUF einem Weg, einer Strasse oder Gasse des Stadtmodells gehen (Stadt.__init__ zeichnet
    alle Baender mit nah=WEG_HUB): gezeichnete Gelaendeflaeche + 0,10 m im Nahbereich, + hub (0,35) jenseits von 1,1 km. Neben dem Weg: weg_h()/G.h."""
    return weg_h(G, x, y) + weg_hub(x, y, hub)

def treppe(g, R, x0, y0, x1, y1, richt, n, zt, dz, col, tief=-40.0, seiten=True):
    """Treppenlauf im Rahmen R auf dem Rechteck [x0, x1] x [y0, y1]. richt = Richtung des Abstiegs ('+x', '-x', '+y', '-y'); n Stufen, jede dz tiefer;
    die oberste Trittflaeche liegt dz unter zt, die Stufentiefe ist Laenge / n. Tritte und Setzstufen bekommen dieselbe Normale (die der Rampe):
    sonst ergeben helle Tritte und dunkle Setzstufen aus der Ferne ein Streifenmuster, das beim Schwenk flimmert. Setzstufen nur leicht dunkler."""
    ax = 0 if richt[1] == "x" else 1; sg = 1.0 if richt[0] == "+" else -1.0; lo, hi = (x0, x1) if ax == 0 else (y0, y1); a0 = lo if sg > 0 else hi; t = (hi - lo) / n
    q0, q1 = (y0, y1) if ax == 0 else (x0, x1); i = np.arange(n); r0 = a0 + sg * t * i; r1 = a0 + sg * t * (i + 1); zi = zt - dz * (i + 1); col = np.asarray(col, float)
    def W(r, q, z):
        r = np.broadcast_to(np.asarray(r, float), (n,)); q = np.full(n, float(q)); wx, wy = R.P(r, q) if ax == 0 else R.P(q, r)
        return np.stack([wx, wy, np.broadcast_to(np.asarray(z, float), (n,))], 1)
    d = (np.array([R.c, R.s]) if ax == 0 else np.array([-R.s, R.c])) * sg; N = np.array([d[0] * dz / t, d[1] * dz / t, 1.0]); N /= np.linalg.norm(N)
    tritt = np.stack([W(r0, q0, zi), W(r1, q0, zi), W(r1, q1, zi), W(r0, q1, zi)], 1)
    setz = np.concatenate([np.stack([W(r0, q0, zi), W(r0, q1, zi), W(r0, q1, zi + dz), W(r0, q0, zi + dz)], 1), np.stack([W(r1, q0, zi - dz), W(r1, q1, zi - dz), W(r1, q1, zi), W(r1, q0, zi)], 1)[-1:]])
    for Q, c, ziel in ((tritt, col, np.array([0, 0, 1.0])), (setz, col * 0.94, np.array([d[0], d[1], 0.0]))):
        nn = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0]); f = (nn @ ziel) < 0; Q[f] = Q[f][:, ::-1]                     # Umlaufsinn nach aussen (der Zeichner dreht sonst die Normale)
        T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0); g.tris(T, c, 0.0, np.broadcast_to(N, T.shape))
    if seiten:
        S = [np.stack([W(r0, q, tief), W(r1, q, tief), W(r1, q, zi), W(r0, q, zi)], 1) for q in (q0, q1)]
        g.quads(np.concatenate(S + [np.stack([W(r1, q0, tief), W(r1, q1, tief), W(r1, q1, zi - dz), W(r1, q0, zi - dz)], 1)[-1:]]), col * 0.97)
    return g

def tiere(g, x, y, z, ang, gr, col, kopf=None):
    """Einfache Vierbeiner (Schaf, Ziege, Rind): Rumpf, Hals, Kopf, vier Beine, Schwanz. gr = Massstab (1 = Schaf, rund 1,9 = Rind), ang = Blickrichtung."""
    x, y, z, ang, gr = [np.atleast_1d(np.asarray(a, float)) for a in (x, y, z, ang, gr)]; n = len(x)
    if n == 0: return g
    ang = np.broadcast_to(ang, (n,)); gr = np.broadcast_to(gr, (n,)); z = np.broadcast_to(z, (n,)); col = np.asarray(col, np.float32)
    if col.ndim == 1: col = np.broadcast_to(col, (n, 3))
    kc = (col * 0.55 if kopf is None else np.broadcast_to(np.asarray(kopf, np.float32), (n, 3))).astype(np.float32); c, s = np.cos(ang), np.sin(ang)
    def teil(lx, ly, hx, hy, z0, z1, cl): kisten(g, x + (lx * c - ly * s) * gr, y + (lx * s + ly * c) * gr, hx * gr, hy * gr, ang, z + z0 * gr, z + z1 * gr, np.asarray(cl, np.float32), boden=True)
    teil(0.0, 0.0, 0.44, 0.17, 0.33, 0.68, col); teil(0.47, 0.0, 0.10, 0.10, 0.48, 0.80, col * 0.96); teil(0.63, 0.0, 0.14, 0.085, 0.60, 0.80, kc)       # Rumpf, Hals, Kopf
    for lx in (-0.33, 0.33):
        for ly in (-0.11, 0.11): teil(lx, ly, 0.045, 0.045, 0.0, 0.36, kc)
    teil(-0.47, 0.0, 0.03, 0.03, 0.34, 0.62, kc); return g

# Durchgaenge im inneren Tempelbezirk. DURCHGAENGE_T: Tempelkoordinaten (Rahmen((0, 0), TA): x' nach Osten in der Achse, y' nach Norden), Bodenhoehe,
# halbe lichte Breite. DURCHGAENGE: dasselbe in Weltkoordinaten (x, y, Boden). Die Schranke (Soreg) hat je vier Luecken im Sueden und Norden (vor den
# Toren der Hoefe) und eine im Osten in der Achse; Schoene Pforte (Osttor des Frauenhofs) und Nikanortor stehen offen.
SOREG_X = (-0.8, 32.3, 65.4, 118.85)
DURCHGAENGE_T = {"soreg_ost": (172.0, 0.0, HOF, 2.0), "schoene_pforte": (154.1, 0.0, HOF + 3.0, 3.6), "nikanor": (81.4, 0.0, HOF + 6.75, 4.2)}
for _i, _x in enumerate(SOREG_X): DURCHGAENGE_T[f"soreg_sued_{_i + 1}"] = (_x, -55.0, HOF, 2.0); DURCHGAENGE_T[f"soreg_nord_{_i + 1}"] = (_x, 55.0, HOF, 2.0)
_T0 = Rahmen((0, 0), TA); DURCHGAENGE = {k_: (float(_T0.P(v_[0], v_[1])[0]), float(_T0.P(v_[0], v_[1])[1]), v_[2]) for k_, v_ in DURCHGAENGE_T.items()}

# ---------------------------------------------------------------------------------------------------------
def gelaende_netz(G):
    """Gelaende: Mitte fein (10 m), aussen grob und bis weit hinter den Rand fortgesetzt (Dunst)."""
    g = Geo(); gitter = {}
    def stueck(xs, ys, senke=0.0, rand=0.0):
        X, Y = np.meshgrid(xs, ys); Z = G.h(X, Y) - senke
        if rand:                                                                                        # feines Stueck: Randhoehen auf die Kanten der groben Maschen (rand m) legen – keine Ritzen
            kx = np.arange(xs[0], xs[-1] + 0.01, rand); ky = np.arange(ys[0], ys[-1] + 0.01, rand)
            for j in (0, -1): Z[j, :] = np.interp(xs, kx, G.h(kx, np.full(len(kx), ys[j])))
            for i in (0, -1): Z[:, i] = np.interp(ys, ky, G.h(np.full(len(ky), xs[i]), ky))
        P = np.stack([X, Y, Z], -1); st = xs[1] - xs[0]; gitter["P"] = P
        gy, gx = np.gradient(Z, st); Nn = np.stack([-gx, -gy, np.ones_like(Z)], -1); Nn /= np.linalg.norm(Nn, axis=-1, keepdims=True); gitter["N"] = Nn
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
        NQ = np.stack([Nn[:-1, :-1], Nn[:-1, 1:], Nn[1:, 1:], Nn[1:, :-1]], 2).reshape(-1, 4, 3)
        m = Q.mean(1); nz = np.cross(Q[:, 1] - Q[:, 0], Q[:, 3] - Q[:, 0]); nz = np.abs(nz[:, 2]) / np.maximum(np.linalg.norm(nz, axis=1), 1e-9)
        f = np.sin(m[:, 0] * 0.013 + 1.7 * np.sin(m[:, 1] * 0.009)) * np.sin(m[:, 1] * 0.011 + 1.3) * 0.5 + 0.5
        f3 = np.sin(m[:, 0] * 0.0041 + 0.8 * np.sin(m[:, 1] * 0.0033 + 2.0)) * np.sin(m[:, 1] * 0.0047 + 0.4) * 0.5 + 0.5
        gruen = np.array([0.40, 0.46, 0.24]); fels = np.array([0.66, 0.61, 0.50]); feld = np.array([0.58, 0.55, 0.34])
        w = np.clip(0.25 + 0.55 * f, 0, 1)[:, None]; c = ERDE[None] * (1 - w) + gruen[None] * w                 # Fruehling: Gruen auf den Haengen
        w3 = (np.clip((f3 - 0.62) / 0.2, 0, 1) * 0.6)[:, None]; c = c * (1 - w3) + feld[None] * w3
        wo = np.clip((m[:, 0] - 1300.0) / 3600.0, 0, 1)[:, None] * (0.75 + 0.25 * f[:, None]); c = c * (1 - wo) + np.array([0.71, 0.64, 0.49])[None] * wo   # nach Osten: Wueste Juda
        nzg = NQ[:, :, 2].mean(1); steil = (np.clip((0.975 - nzg) / 0.16, 0, 1) ** 1.3 * 0.85)[:, None]; c = c * (1 - steil) + fels * steil   # geglaettete Neigung: keine Kachelflecken
        return Q, c, m, NQ
    kern = np.arange(-1100, 1101, 5.0); Q, c, m, NQ = stueck(kern, kern)                               # Stadt und Taeler: 5 m
    st = stadt_maske(m[:, 0], m[:, 1])                                                                  # in der Stadt: heller Gassenboden
    c = np.where(st[:, None], np.array([0.69, 0.67, 0.63])[None] * (0.95 + 0.07 * np.sin(m[:, 0] * 0.9) * np.sin(m[:, 1] * 1.1))[:, None], c)   # Gassen: Pflaster und festgetretener Kalk, grauer als das Umland
    fz = (m[:, 0] > FEIN[0]) & (m[:, 0] < FEIN[2]) & (m[:, 1] > FEIN[1]) & (m[:, 1] < FEIN[3])           # Golgatha: eigenes, feines Stueck (unten)
    glatt(g, Q[~fz], NQ[~fz], c[~fz])
    fx = np.arange(FEIN[0], FEIN[2] + 0.01, 0.5); fy = np.arange(FEIN[1], FEIN[3] + 0.01, 0.5); Q, c, m, NQ = stueck(fx, fy, rand=5.0)
    # 6. Runde: Bodenfarbe an den ECKPUNKTEN rechnen und ueber die Flaeche interpolieren – die 0,5-m-Kacheln sind nah nicht mehr als Pixel zu sehen
    Pv, Nv = gitter["P"], gitter["N"]; ny_, nx_ = Pv.shape[:2]; cq = c.reshape(ny_ - 1, nx_ - 1, 3); cp = np.pad(cq, ((1, 1), (1, 1), (0, 0)), mode="edge")
    cv = (cp[:-1, :-1] + cp[:-1, 1:] + cp[1:, :-1] + cp[1:, 1:]) / 4.0; nb = np.pad(Nv[:, :, 2], 1, mode="edge"); nzv = (nb[:-2, 1:-1] + nb[2:, 1:-1] + nb[1:-1, :-2] + nb[1:-1, 2:] + nb[1:-1, 1:-1]) / 5.0
    dv = golgatha_boden(Pv.reshape(-1, 3), cv.reshape(-1, 3), np.clip((0.972 - nzv.ravel()) / 0.05, 0, 1)).reshape(ny_, nx_, 3)
    CQ = np.stack([dv[:-1, :-1], dv[:-1, 1:], dv[1:, 1:], dv[1:, :-1]], 2).reshape(-1, 4, 3)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]], 0).astype(np.float32), 0.0, np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]], 0))
    fein = np.arange(-1700, 1701, 10.0); Q, c, m, NQ = stueck(fein, fein); ring_ = (np.abs(m[:, 0]) > 1100) | (np.abs(m[:, 1]) > 1100)
    glatt(g, Q[ring_], NQ[ring_], c[ring_])
    mitte = np.arange(-3500, 3501, 25.0); Q, c, m, NQ = stueck(mitte, mitte, 0.3); ring_ = (np.abs(m[:, 0]) > 1680) | (np.abs(m[:, 1]) > 1680)
    glatt(g, Q[ring_], NQ[ring_], c[ring_])
    grob = np.arange(-13000, 13001, 100.0); Q, c, m, NQ = stueck(grob, grob, 1.6)
    aussen = (np.abs(m[:, 0]) > 3400) | (np.abs(m[:, 1]) > 3400)
    glatt(g, Q[aussen], NQ[aussen], c[aussen])
    return g

def glatt(g, Q, NQ, c):
    T = np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0); N = np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]], 0)
    g.tris(T, np.concatenate([c, c], 0).astype(np.float32), 0.0, N)

# Mauern (Linienzuege, Verlauf der Zweiten Mauer angenommen)
GENNATH = (-436.0, -160.0)
MAUER1_N = [(-700, -195), (-560, -185), GENNATH, (-330, -165), (-200, -120), (-97, -89)]
MAUER1_S = [(-742, -205), (-748, -400), (-745, -560), (-720, -720), (-665, -865), (-560, -930), (-400, -975), (-200, -1000), (-15, -965),
            (45, -880), (62, -750), (42, -550), (95, -390), (180, -270), (223, -185)]
MAUER2 = [GENNATH, (-452, 100), (-469, 431), (-400, 490), (-293, 500), (-185, 400), (-118, 300)]
_RG = Rahmen(GENNATH, math.radians(5))         # Torbau des Gennath-Tors (wie tore())
MAUER2_BAU = [_RG.P(7.0, 3.5), (-442.2, -60.0)] + MAUER2[1:]   # GEBAUTER Verlauf: die Zweite Mauer setzt an der Ostflanke des Torbaus an (Bell. 5.146: 'beim Tor Gennath');
                                               # MAUER2 selbst bleibt (Stadtumriss, Abstaende, Zufallsfolgen). Bis zur 4. Runde nur oertlich in k16.
STADT = np.array(MAUER1_N[:3] + MAUER2[1:] + [NW, SW, SO] + MAUER1_S[::-1][1:] + [MAUER1_N[0]])
# Tore: (x, y, Richtung der Mauer in Grad, Name). Namentlich fuer das 1. Jh. belegt: Gennath- und Essenertor; die uebrigen sind angenommen.
TORE = [(-436, -160, 5, "Gennath"), (-665, -865, 125, "Essener"), (-15, -965, 10, "Siloah"), (-742, -215, 90, "Hippikus"), (-469, 431, 80, "Nord"), (150, -312, 55, "Kidron")]
# Teiche: (x, y, halbe Laenge, halbe Breite, Winkel)
TEICHE = [(40, 400, 26.5, 20, 0.12), (45, 348, 23.5, 26, 0.12), (100, 296, 55, 19, 0.11), (-182, 278, 26, 7, -0.6), (-595, -91, 36.5, 21.5, 0.0), (-10, -890, 34, 24, 0.2), (-38, -832, 10, 10, 0.2)]
TAL_MASKE = [(-45, -870), (-70, -800), (-95, -650), (-100, -500), (-100, -360), (-84, -240), (-108, -100), (-150, 150), (-175, 330)]     # alter Verlauf: nur noch Maske des Haeuserrasters (haelt die Zufallsfolge)
TAL_STRASSE = [(-66, -868), (-73, -800)] + TAL_MASKE[2:-1] + [(-158, 232)]     # Rueckmeldung 7: die Strasse lief quer ueber den Teich an der Antonia (endet jetzt an dessen Suedrand) und ueber die Einfassung der Siloah-Teiche (beginnt jetzt westlich davon)
OST_WEST = [(-600, -215), (-440, -195), (-330, -190), (-200, -145), (-110, -112)]
# Gassen, an denen die Kamera entlangfaehrt (Verlauf angenommen): hier stehen keine Haeuser, der Boden ist als Band gezeichnet
GASSEN = [[(138, -304), (100, -268), (40, -250)],                                                              # vom Kidrontor herauf zum Platz vor den Hulda-Toren
          [(-100, -470), (-180, -498), (-300, -540), (-430, -585), (-520, -610), (-541.0, -616.5)],            # von der Talstrasse hinauf in die Oberstadt, bis vor das Tor des Kaiphas
          [(-587.6, -712.9), (-573.6, -708.8), (-557.6, -690.8), (-535.6, -682.8), (-507.6, -660.8), (-502, -636), (-520, -610)]]   # vom Obergemach zur selben Gasse
# Weg nach Gethsemane OHNE den Tempel: innen vor dem Kidrontor – Tor – hinab ins Tal – Talweg – Eingang des Hains (Punktfolge fuer Hin- und Rueckweg)
WEG_GETHSEMANE = [(138.0, -304.0), (150.0, -312.0), (158.0, -318.0), (230.0, -330.0), (300.0, -200.0), (300.0, 80.0), (366.0, 136.0), (375.5, 138.3)]

def stadt_maske(x, y):
    return inpoly(x, y, STADT) & ~inpoly(x, y, PLATT, 4.0)

def mauer(g, G, L, hoehe=9.5, dicke=3.2, turm=75.0, col=STEIN_D, einfach=False, schritt=9.0, luecken=()):
    """Mauer entlang des Linienzugs L. luecken: Tore (x, y, Richtung in Grad, ...) – dort bleibt die Mauer auf 15 m offen (der Torbau steht darin)."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    n = max(2, int(s[-1] / schritt)); u = np.linspace(0, s[-1], n + 1); pt = lambda u_: np.stack([np.interp(u_, s, L[:, 0]), np.interp(u_, s, L[:, 1])], 1); P = pt(u)
    m0 = (P[:-1] + P[1:]) / 2; d0 = P[1:] - P[:-1]; ang0 = np.arctan2(d0[:, 1], d0[:, 0]); cut = []; uf = np.linspace(0, s[-1], int(s[-1]) + 2); Pf = pt(uf)
    for t_ in luecken:
        dd = np.hypot(Pf[:, 0] - t_[0], Pf[:, 1] - t_[1]); j = int(np.argmin(dd)); jj = int(np.argmin(np.hypot(m0[:, 0] - t_[0], m0[:, 1] - t_[1])))
        if dd[j] < 6.0 and abs(math.cos(ang0[jj] - math.radians(t_[2]))) > 0.8: cut.append((uf[j] - 7.5, uf[j] + 7.5))
    u2 = np.unique(np.clip(np.concatenate([u] + [np.array(c_) for c_ in cut]), 0, s[-1])); um = (u2[:-1] + u2[1:]) / 2; ok = (np.diff(u2) > 0.05)
    for (c0, c1) in cut: ok &= ~((um > c0) & (um < c1))
    P2 = pt(u2); a, b = P2[:-1][ok], P2[1:][ok]; m = (a + b) / 2; d = b - a; ang = np.arctan2(d[:, 1], d[:, 0]); ln = np.linalg.norm(d, axis=1)
    za, zb = G.h(a[:, 0], a[:, 1]), G.h(b[:, 0], b[:, 1]); top = np.maximum(za, zb) + hoehe
    kisten(g, m[:, 0], m[:, 1], ln / 2 + 0.3, dicke / 2, ang, np.minimum(za, zb) - 4, top, col)
    if einfach: return
    kisten(g, m[:, 0], m[:, 1], ln / 2 + 0.3, 0.35, ang, top, top + 1.1, col * 0.97)                     # Bruestung (mittig, schmal)
    k = np.arange(0, n, max(1, int(turm / 9.0))); m = m0; ang = ang0; um0 = (u[:-1] + u[1:]) / 2            # Tuerme an den alten Stellen, nur nicht im Tor
    for (c0, c1) in cut: k = k[~((um0[k] > c0 - 9) & (um0[k] < c1 + 9))]
    zt = G.h(m[k, 0], m[k, 1])
    kisten(g, m[k, 0], m[k, 1], 4.6, 4.6, ang[k], zt - 4, zt + hoehe + 4.5, col * 1.03)
    kisten(g, m[k, 0], m[k, 1], 5.0, 5.0, ang[k], zt + hoehe + 4.5, zt + hoehe + 5.6, col)

def tore(g, G):
    """Stadttore: Torbau in der Mauer mit OFFENER Durchfahrt (4,4 m breit, 5 m hoch), Fluegel nach innen aufgeschlagen. Wo das Gelaende im Tor faellt,
    liegen Stufen in der Durchfahrt. Form angenommen (einfacher Torturm)."""
    HZ = np.array([0.30, 0.21, 0.13]); BO = PFLASTER * 0.9
    for (x, y, grad, name) in TORE:
        R = Rahmen((x, y), math.radians(grad)); za, z, zb = [float(G.h(*R.P(0, v))) for v in (-6.5, 0.0, 6.5)]; zh = max(za, z, zb) + 0.15; zl = min(za, zb) - 7
        for sg in (-1, 1): R.kiste(g, sg * 2.2, -4.5, zl, sg * 8.0, 4.5, z + 16.5, STEIN_D * 1.04)
        R.kiste(g, -2.2, -4.5, zh + 5.0, 2.2, 4.5, z + 16.5, STEIN_D * 1.04); R.kiste(g, -8.5, -5, z + 16.5, 8.5, 5, z + 17.7, STEIN_D)
        for sg in (-1, 1): R.kiste(g, -3.0, sg * 4.5, zh + 5.0, 3.0, sg * 4.8, zh + 5.8, STEIN_D * 0.9)                    # Sturz
        if abs(za - zb) > 0.8:                                                                                            # Stufen durch das Tor
            n = max(3, int(round(abs(za - zb) / 0.2))); hub = max(0.15, z + 0.15 - (za + zb) / 2)
            treppe(g, R, -2.2, -6.5, 2.2, 6.5, "-y" if za < zb else "+y", n, max(za, zb) + hub, abs(za - zb) / n, BO, tief=zl)
        else: R.kiste(g, -2.2, -6.5, zl, 2.2, 6.5, zh, BO)
        si = 1.0 if bool(inpoly(*[np.array([q]) for q in R.P(0, 12.0)], STADT)[0]) else -1.0
        for sg in (-1, 1): R.kiste(g, sg * 2.02, si * 2.0, min(za, zb) - 1, sg * 2.16, si * 4.4, zh + 4.7, HZ)              # Fluegel, nach innen offen

def teiche(g, G):
    """Teiche: gemauertes Becken, Umgang mit Bruestung, vier umlaufende Stufen ins Wasser, Wasserspiegel 1,75 m unter dem Umgang (im Fruehjahr gefuellt).
    Form der Einfassung angenommen; die Becken selbst sind belegt (siehe quellen/recherche-stadt.md)."""
    wasser = np.array([0.20, 0.36, 0.42])
    for k, ((cx, cy, hx, hy, a), f) in enumerate(zip(TEICHE, G.sohle)):
        R = Rahmen((cx, cy), a); ex, ey = R.P(np.array([-hx - 9, hx + 9, hx + 9, -hx - 9]), np.array([-hy - 9, -hy - 9, hy + 9, hy + 9])); top = float(np.max(G.h(ex, ey))) + 0.6
        R.kiste(g, -hx - 9, -hy - 9, f - 1, hx + 9, hy + 9, f + 0.05, STEIN * 0.9); ring(R, g, -hx - 9, -hy - 9, hx + 9, hy + 9, f - 1, top, 8.0, STEIN * 0.95)
        for (p0, q0, p1, q1) in ((-hx - 9, -hy - 9, -3, -hy - 8.5), (3, -hy - 9, hx + 9, -hy - 8.5), (-hx - 9, hy + 8.5, -3, hy + 9), (3, hy + 8.5, hx + 9, hy + 9), (-hx - 9, -hy - 8.5, -hx - 8.5, hy + 8.5), (hx + 8.5, -hy - 8.5, hx + 9, hy + 8.5)):
            R.kiste(g, p0, q0, top, p1, q1, top + 0.9, STEIN * 0.9)                                                         # Bruestung mit Zugang an beiden Laengsseiten
        for i in range(4): ring(R, g, -hx - 1 + 0.6 * i, -hy - 1 + 0.6 * i, hx + 1 - 0.6 * i, hy + 1 - 0.6 * i, f, top - 0.4 * (i + 1), 0.6, STEIN * 0.93)   # Stufen ins Wasser
        R.kiste(g, -hx + 1.38, -hy + 1.38, f, hx - 1.38, hy - 1.38, top - 1.75, wasser)
        if k == 4:                                                                                                        # Teich am Palast: Traenken, Baeume, Baenke
            r = np.random.default_rng(64); bx = np.concatenate([np.linspace(-hx - 14, hx + 14, 8)] * 2); by = np.concatenate([np.full(8, -hy - 14.0), np.full(8, hy + 14.0)])
            px, py = R.P(bx + r.uniform(-2, 2, 16), by + r.uniform(-2, 2, 16)); px, py = np.asarray(px), np.asarray(py); z = G.h(px, py); rad = r.uniform(2.6, 3.8, 16)
            kugeln(g, px, py, z + rad * 1.0, rad * 1.1, rad * 0.75, (np.array([0.33, 0.42, 0.27])[None] * (0.85 + 0.3 * r.random(16))[:, None]).astype(np.float32)); kisten(g, px, py, 0.28, 0.28, 0.0, z - 1, z + rad * 0.6, (0.22, 0.17, 0.12))
            for (u_, v_) in ((-hx - 11.5, -8), (-hx - 11.5, 8), (hx + 11.5, -8), (hx + 11.5, 8)):
                qx, qy = R.P(u_, v_); zq = float(G.h(qx, qy)); kisten(g, qx, qy, 0.6, 2.2, a, zq - 1, zq + 0.6, STEIN * 0.92); kisten(g, qx, qy, 0.42, 2.0, a, zq + 0.5, zq + 0.62, wasser)
            for u_ in (-24, -12, 12, 24):
                for v_ in (-hy - 5, hy + 5): R.kiste(g, u_ - 1.2, v_ - 0.3, top, u_ + 1.2, v_ + 0.3, top + 0.45, STEIN * 0.9)

def graeber(g, G):
    """Grabmaeler im Kidrontal (Bene Hezir sicher; 'Zacharias' und 'Absalom' um 30 wahrscheinlich, nicht sicher)."""
    fels = np.array([0.74, 0.69, 0.58])
    x, y = 352, -196; z = float(G.h(x, y)); R = Rahmen((x, y), 0.12); R.kiste(g, -2.7, -2.7, z - 2, 2.7, 2.7, z + 7.5, fels)
    g.revolve([(3.9, z + 7.5), (0.05, z + 12.0)], 4, fels * 0.97, center=(x, y, 0), smooth=False)
    x, y = 337, -115; z = float(G.h(x, y)); R = Rahmen((x, y), 0.12); R.kiste(g, -3.4, -3.4, z - 2, 3.4, 3.4, z + 8.0, fels); R.kiste(g, -3.0, -3.0, z + 8.0, 3.0, 3.0, z + 11.0, fels * 0.98)
    g.revolve([(3.0, z + 11.0), (2.4, z + 13.0), (0.9, z + 17.5), (0.5, z + 19.5), (0.9, z + 20.0)], 12, fels * 0.97, center=(x, y, 0))
    x, y = 353, -172; z = float(G.h(x, y)); R = Rahmen((x, y), 0.12); R.kiste(g, -1.0, -7, z - 2, 6.0, 7, z + 13.0, fels * 0.95)                # Felswand mit Fassade
    R.kiste(g, -1.2, -3.2, z + 6.0, -1.0, 3.2, z + 9.6, (0.10, 0.09, 0.08)); R.saeulen(g, [-1.4], [-1.1, 1.1], z + 6.0, z + 9.2, 0.3, fels)

def zelte(g, G, seed=17):
    """Pilgerlager vor den Mauern (Norden, Nordwesten, Kidron, Oelberg): Zelte aus Ziegenhaar und hellem Tuch. Dichte angenommen."""
    r = np.random.default_rng(seed); n = 5200; x = r.uniform(-1300, 1200, n); y = r.uniform(-1500, 1300, n)
    f = np.sin(x * 0.017 + 2.0) * np.sin(y * 0.019) + np.sin(x * 0.006) * np.sin(y * 0.007 + 1.0)
    ok = ~inpoly(x, y, STADT, 45.0) & ~inpoly(x, y, PLATT, 80.0) & (f > 0.55) & (np.hypot(x + 100, y + 200) < 1500)
    gx, gy = np.gradient(G.z, G.d); sl = np.hypot(G.h(x + 10, y) - G.h(x - 10, y), G.h(x, y + 10) - G.h(x, y - 10)) / 20.0; ok &= sl < 0.22
    for (cx, cy, hx, hy, a) in TEICHE: ok &= np.hypot(x - cx, y - cy) > hx + 25
    ok &= np.hypot(x - GOLGATHA[0], y - GOLGATHA[1]) > 90
    x, y = x[ok], y[ok]; n = len(x); z = G.h(x, y); a = r.uniform(0, 3.14, n)
    col = np.array([[0.22, 0.19, 0.16], [0.30, 0.25, 0.20], [0.70, 0.64, 0.52], [0.56, 0.48, 0.38]])[r.choice(4, n, p=[0.4, 0.25, 0.2, 0.15])]
    c, s_ = np.cos(a), np.sin(a); L = r.uniform(1.6, 2.6, n); B = r.uniform(1.2, 1.7, n); H = r.uniform(1.5, 2.0, n)
    k = weg_frei(x, y, 4.2); x, y, z, c, s_, L, B, H, col = [v[k] for v in (x, y, z, c, s_, L, B, H, col)]; n = len(x)     # kein Zelt auf einem Weg (nach dem Wuerfeln gefiltert)
    P = lambda lx, ly, lz: np.stack([x + lx * c - ly * s_, y + lx * s_ + ly * c, z + lz], 1)
    A0, A1, B0, B1 = P(-L, -B, -0.3), P(L, -B, -0.3), P(-L, B, -0.3), P(L, B, -0.3); F0, F1 = P(-L, 0 * B, H), P(L, 0 * B, H)
    g.quads(np.concatenate([np.stack([A0, A1, F1, F0], 1), np.stack([B1, B0, F0, F1], 1)]), np.concatenate([col, col * 0.92]).astype(np.float32))
    g.tris(np.concatenate([np.stack([A0, F0, B0], 1), np.stack([A1, B1, F1], 1)]), np.concatenate([col * 0.8, col * 0.8]).astype(np.float32))
    return n

# ---------------------------------------------------------------------------------------------------------
def tempelberg(g):
    """Plattform, Hallen, Koenigshalle, innere Hoefe, Altar, Heiligtum, Antonia."""
    # Plattform: Stuetzmauern und Pflaster
    c = PLATT.mean(0); P = PLATT
    top = np.array([[*P[0], HOF], [*P[1], HOF], [*P[2], HOF], [*P[3], HOF]]); g.quads(top[None], PFLASTER)
    for a, b in zip(P, np.roll(P, -1, 0)):
        g.quads(np.array([[[*a, -70], [*b, -70], [*b, HOF], [*a, HOF]]]), STEIN)
        R, L = kante(a, b)
        n = int(L / 6.0); xs = (np.arange(n) + 0.5) * L / n                                              # Pilaster am oberen Mauerteil (Aussenseite)
        cx, cy = R.P(xs, np.full(n, -0.35)); kisten(g, cx, cy, 1.2, 0.35, R.a, HOF - 9, HOF + 15.2, STEIN * 1.03)
    Tp = Rahmen((0, 0), TA); u = np.arange(-260, 300, 6.0); X, Y = np.meshgrid(u, u); px, py = Tp.P(X.ravel(), Y.ravel())
    ok = inpoly(px, py, PLATT) & (dist_linie(px, py, np.concatenate([PLATT, PLATT[:1]])) > 5.0); px, py = px[ok], py[ok]
    # 6. Runde: Felder stossen aneinander (vorher 14 cm breite, verschattete Ritzen = harte schwarze Striche aus der Naehe, Flimmern aus der Ferne);
    # die Felder unterscheiden sich nur noch im Ton, die feinen Plattenfugen (1,6 m) zeichnet der Shader und blendet sie mit der Entfernung aus
    kisten(g, px, py, 3.0, 3.0, TA, HOF - 0.5, HOF + 0.03, (PFLASTER[None] * (0.955 + 0.06 * _rng.random(len(px)))[:, None]).astype(np.float32))
    # Hallen an West-, Nord-, Ostseite (doppelt, 30 Ellen breit, Saeulen 25 Ellen), Flachdach
    B = 30 * ELLE; HS = 25 * ELLE
    for k, (a, b) in enumerate([(NO, NW), (NW, SW), (SO, NO)]):
        R, L = kante(a, b); dz = 0.06 * k
        R.kiste(g, 0, 0, HOF, L, 1.6, HOF + HS + 2.4 + dz, STEIN)                                        # Rueckwand = Aussenmauer
        R.kiste(g, 0, 1.6, HOF + HS + dz, L, B + 0.8, HOF + HS + 1.5 + dz, STEIN * 0.98)                 # Dach
        R.kiste(g, 0, B + 0.3, HOF + HS + 1.5 + dz, L, B + 0.8, HOF + HS + 1.85 + dz, STEIN)              # Bruestung innen
        n = int((L - 2 * B) / 5.2); xs = B + (np.arange(n + 1)) * (L - 2 * B) / n
        R.saeulen(g, xs, [B / 2 + 0.6, B], HOF, HOF + HS, 0.78, MARMOR * 0.97)
    # Koenigshalle im Sueden: drei Schiffe, Mittelschiff hoeher, Flachdach (volle Laenge zwischen den Hallen; siehe Annahmen)
    R, L = kante(SW, SO); x0, x1 = 16.5, L - 16.5; S1, S2, S3 = 11.5, 26.5, 38.0
    R.kiste(g, 0, 0, HOF, L, 1.8, HOF + 17.5, STEIN)
    R.kiste(g, x0, 1.8, HOF + 14.0, x1, S1, HOF + 15.4, STEIN * 0.98); R.kiste(g, x0, S2, HOF + 14.0, x1, S3 + 0.7, HOF + 15.45, STEIN * 0.98)
    R.kiste(g, x0, S1 - 0.6, HOF + 15.4, x1, S1 + 0.6, HOF + 27.0, STEIN); R.kiste(g, x0, S2 - 0.6, HOF + 15.4, x1, S2 + 0.6, HOF + 27.0, STEIN)
    R.kiste(g, x0 - 0.5, S1 - 1.2, HOF + 27.0, x1 + 0.5, S2 + 1.2, HOF + 28.4, STEIN * 0.98)
    R.kiste(g, x0 - 0.6, 1.8, HOF, x0 + 0.6, S3, HOF + 15.4, STEIN); R.kiste(g, x1 - 0.6, 1.8, HOF, x1 + 0.6, S3, HOF + 15.4, STEIN)
    n = int((x1 - x0) / 4.7); xs = x0 + (np.arange(n + 1)) * (x1 - x0) / n
    R.saeulen(g, xs, [S1, S2, S3], HOF, HOF + 14.0, 0.85, MARMOR * 0.97)
    nf = int((x1 - x0) / 9.4); xf = x0 + (np.arange(nf) + 0.5) * (x1 - x0) / nf                          # Obergadenfenster (dunkel, leicht vorgesetzt)
    for yy in (S1 - 0.68, S2 + 0.68):
        cx, cy = R.P(xf, np.full(nf, yy)); kisten(g, cx, cy, 1.1, 0.06, R.a, HOF + 18.5, HOF + 24.0, (0.10, 0.09, 0.08))
    R.kiste(g, 0, 1.8, HOF + 14.0, x0 - 0.6, 16.5, HOF + 15.4, STEIN * 0.98); R.kiste(g, x1 + 0.6, 1.8, HOF + 14.0, L, 16.5, HOF + 15.4, STEIN * 0.98)
    # Suedseite: Hulda-Tore (Schwelle 13 m unter dem Hof), Freitreppe (30 Stufen, 64 m breit: Befund Mazar), Platz, Ritualbaeder – siehe ophel()
    for xa, xb, tb in ((70.5, 134.5, 6.5), (195.0, 210.0, 7.5)):
        R.kiste(g, (xa + xb) / 2 - tb, -0.3, HOF - 13, (xa + xb) / 2 + tb, 0.0, HOF - 7.2, (0.10, 0.09, 0.08))             # Tor (dunkel)
        for u0, u1 in ((-tb - 0.9, -tb), (tb, tb + 0.9)): R.kiste(g, (xa + xb) / 2 + u0, -0.5, HOF - 13, (xa + xb) / 2 + u1, -0.3, HOF - 6.3, MARMOR * 0.9)   # Rahmen
        R.kiste(g, (xa + xb) / 2 - tb - 0.9, -0.5, HOF - 7.2, (xa + xb) / 2 + tb + 0.9, -0.3, HOF - 6.3, MARMOR * 0.9)
        R.kiste(g, (xa + xb) / 2 - 0.5, -0.5, HOF - 13, (xa + xb) / 2 + 0.5, -0.3, HOF - 7.2, MARMOR * 0.9)                # Mittelpfeiler
        R.kiste(g, xa, -4.0, -40, xb, 0.0, HOF - 13, STEIN)                                                                # Absatz vor dem Tor
        treppe(g, R, xa, -31.0, xb, -4.0, "-y", 30, HOF - 13, 6.5 / 30, STEIN)                                              # 30 Stufen (einfarbig, siehe treppe())
        for u0, u1 in ((xa - 1.0, xa), (xb, xb + 1.0)):                                                                    # Wangen: gestufte Bruestung beidseits
            for j in range(6): R.kiste(g, u0, -4.0 - 4.5 * (j + 1), -40, u1, -4.0 - 4.5 * j, HOF - 13 - 6.5 * j / 6 + 0.55, STEIN * 0.96)
    Rw, Lw = kante(NW, SW)
    Rw.kiste(g, Lw - 39 - 15.5, -14.5, -40, Lw - 39, 0, HOF - 0.6, STEIN)                                 # Bogen ueber der Talstrasse
    treppe(g, Rw, Lw - 39, -14.5, Lw - 5, -8.0, "+x", 92, HOF - 0.6, 22.6 / 92, STEIN * 0.985)             # Treppe vom Bogen hinab zur Talstrasse (92 Stufen statt 10 Bloecken)
    for j in range(8):
        for u0, u1 in ((-15.1, -14.5), (-8.0, -7.4)): Rw.kiste(g, Lw - 39 + 4.25 * j, u0, -40, Lw - 39 + 4.25 * (j + 1), u1, HOF - 0.6 - 22.6 * j / 8 + 1.0, STEIN * 0.96)
    wb = Lw - 156.0                                                                                       # Bruecke zur Oberstadt (Wilson-Bogen)
    Rw.kiste(g, wb - 6.5, -105, HOF - 3.0, wb + 6.5, 0, HOF - 0.4, STEIN)
    for yy in (-100, -75, -50, -25): Rw.kiste(g, wb - 6.5, yy - 3, -40, wb + 6.5, yy + 3, HOF - 3.0, STEIN * 0.97)

    # Innerer Bezirk
    T = Rahmen((0, 0), TA); E = ELLE
    CH = MARMOR * 0.95; g.quads(np.array([[(*T.P(-27, -46), HOF + 3.0), (*T.P(163, -46), HOF + 3.0), (*T.P(163, 46), HOF + 3.0), (*T.P(-27, 46), HOF + 3.0)]]), MARMOR * 0.96)   # nur die Deckflaeche: die Seiten laegen in der Ebene der obersten Setzstufe (flimmernde Kante, 5. Runde)
                   # Chel: Terrasse, ringsum 12 Stufen von je einer halben Elle (Middot 2,3)
    for (p0, q0, p1, q1, ri) in ((163, -46, 168.5, 46, "+x"), (-32.5, -46, -27, 46, "-x"), (-27, 46, 163, 51.5, "+y"), (-27, -51.5, 163, -46, "-y")):
        treppe(g, T, p0, q0, p1, q1, ri, 11, HOF + 3.0, 0.25, CH, tief=HOF - 1, seiten=False)
    for (ex_, ey_, sx_, sy_) in ((163, 46, 1, 1), (163, -46, 1, -1), (-27, 46, -1, 1), (-27, -46, -1, -1)):
        for i in range(11): T.kiste(g, ex_, ey_, HOF - 1, ex_ + sx_ * 0.5 * (i + 1), ey_ + sy_ * 0.5 * (i + 1), HOF + 3.0 - 0.25 * (i + 1), CH)
    def stuecke(a_, b_, mitten, hb=2.0):
        p_ = a_; out = []
        for m_ in sorted(mitten): out.append((p_, m_ - hb)); p_ = m_ + hb
        return out + [(p_, b_)]
    SOREG_C = (STEIN + PFLASTER) / 2 * 1.02                                                              # Schranke: 0,9 m breit (vorher 0,4 – aus der Hoehe duenner als ein Bildpunkt, flimmerte) und im Ton naeher am Pflaster
    for (u0, u1) in stuecke(-36, 172, SOREG_X):                                                          # Soreg (Schranke) mit Durchgaengen, Pfosten an den Luecken
        T.kiste(g, u0, -55.25, HOF, u1, -54.35, HOF + 0.9, SOREG_C); T.kiste(g, u0, 54.35, HOF, u1, 55.25, HOF + 0.9, SOREG_C)
    T.kiste(g, -36.25, -55.25, HOF, -35.35, 55.25, HOF + 0.9, SOREG_C)
    for (u0, u1) in stuecke(-55.25, 55.25, (0.0,)): T.kiste(g, 171.35, u0, HOF, 172.25, u1, HOF + 0.9, SOREG_C)
    for xs_ in SOREG_X:
        for sg in (-1, 1):
            for sy_ in (-54.8, 54.8): T.kiste(g, xs_ + sg * 2.0 - 0.25, sy_ - 0.25, HOF, xs_ + sg * 2.0 + 0.25, sy_ + 0.25, HOF + 1.5, MARMOR * 0.92)
    for sg in (-1, 1): T.kiste(g, 171.55, sg * 2.0 - 0.25, HOF, 172.05, sg * 2.0 + 0.25, HOF + 1.5, MARMOR * 0.92)
    ZF = HOF + 3.0; ZA = ZF + 3.75; ZH = ZA + 3.15; HW = 13.5; D = 3.6; y0 = 135 * E / 2
    xa, xn, xe = -16.8, 81.4, 152.3
    T.kiste(g, xa, -y0, ZF - 0.2, xn, y0, ZA, PFLASTER * 1.05)                                           # Boden des Priesterhofs
    W = MARMOR * 0.95
    for sg in (-1, 1):
        ya, yb = sorted((sg * y0, sg * (y0 + D)))
        T.kiste(g, xn + 1.8, ya, ZF - 0.3, xe + D, yb, ZF + HW, W); T.kiste(g, xa - D, ya, ZF - 0.3, xn + 1.8, yb, ZA + HW, W)
        for xt in (xa + 16, (xa + xn) / 2, xn - 16, (xn + xe) / 2 + 2):                                  # Tore Nord/Sued
            zb = ZA if xt < xn else ZF
            T.kiste(g, xt - 7, ya - 1.2, ZF - 0.3, xt + 7, yb + 1.2, zb + HW + 4.0, W * 1.02)
            T.kiste(g, xt - 2.6, sg * (y0 + D + 1.2), zb - 3, xt + 2.6, sg * (y0 + D + 1.45), zb + 10.5, GOLD * 0.55, 0.05)
    ring(T, g, xn + 2.2, -y0 - D - 0.4, xe + D + 0.4, y0 + D + 0.4, ZF + HW - 0.2, ZF + HW + 1.0, D + 0.8, W * 0.94)
    ring(T, g, xa - D - 0.4, -y0 - D - 0.4, xn + 1.4, y0 + D + 0.4, ZA + HW - 0.2, ZA + HW + 1.0, D + 0.8, W * 0.94)
    T.kiste(g, xa - D, -y0 - D, ZF - 0.3, xa, y0 + D, ZA + HW, W)
    for sg in (-1, 1):
        T.kiste(g, xe, sg * 9.0, ZF - 0.3, xe + D, sg * (y0 + D), ZF + HW, W)                            # Ostmauer des Frauenhofs, beidseits des Tors
        T.kiste(g, xn - 1.8, sg * 10.0, ZF - 0.3, xn + 1.8, sg * (y0 + D), ZA + HW, W)                   # Trennmauer Frauenhof / Hof Israels
        T.kiste(g, xe - 1, sg * 3.6, ZF - 0.3, xe + D + 1.5, sg * 9.0, ZF + HW + 5.5, W * 1.02)          # Osttor (Schoene Pforte): zwei Pfeiler, offene Durchfahrt 7,2 x 10,5 m
        T.kiste(g, xe + D + 1.5, sg * 3.45, ZF, xe + D + 5.0, sg * 3.6, ZF + 10.3, GOLD * 0.6, 0.08)       # Fluegel aus korinthischem Erz, nach aussen aufgeschlagen
        T.kiste(g, xn - 3.2, sg * 4.2, ZF - 0.3, xn + 3.2, sg * 10.0, ZA + HW + 7.0, W * 1.02)           # Nikanortor: zwei Pfeiler, offene Durchfahrt 8,4 x 10,5 m
        T.kiste(g, xn - 7.3, sg * 4.05, ZA, xn - 3.2, sg * 4.2, ZA + 10.3, GOLD * 0.7, 0.10)              # Fluegel, nach innen (Westen) aufgeschlagen
    T.kiste(g, xe - 1, -3.6, ZF + 10.5, xe + D + 1.5, 3.6, ZF + HW + 5.5, W * 1.02); T.kiste(g, xe + D + 1.5, -3.6, ZF + 10.5, xe + D + 1.62, 3.6, ZF + 11.7, GOLD * 0.6, 0.08)
    T.kiste(g, xn - 3.2, -4.2, ZA + 10.5, xn + 3.2, 4.2, ZA + HW + 7.0, W * 1.02); T.kiste(g, xn + 3.2, -4.2, ZA + 10.5, xn + 3.32, 4.2, ZA + 11.9, GOLD * 0.7, 0.10)
    T.kiste(g, xn - 4.2, -10.0, ZF, xn + 3.2, 10.0, ZA + 0.03, PFLASTER * 1.05)                           # Schwelle und Boden in der Durchfahrt
    cx, cy = T.P(xn + 3.2, 0)                                                                            # 15 Rundstufen vor dem Nikanortor (Middot 2,5)
    for i in range(15): g.revolve([(13.0 - 0.4 * i, ZF - 0.2), (13.0 - 0.4 * i, ZF + 0.25 * (i + 1))], 28, MARMOR * 0.95, center=(cx, cy, 0), smooth=False, cap=True)
    for sx in (xn + 1.8, xe - 21):                                                                       # vier Eckkammern im Frauenhof (ohne Dach)
        for sy in (-y0, y0 - 21):
            for (a0, b0, a1, b1) in ((0, 0, 21, 0.8), (0, 20.2, 21, 21), (0, 0, 0.8, 21), (20.2, 0, 21, 21)):
                T.kiste(g, sx + a0, sy + b0, ZF, sx + a1, sy + b1, ZF + 6.0, W * 0.98)
    # Altar (32 Ellen im Quadrat, Rampe von Sueden)
    ax = xn - 22 * E - 16 * E
    for i, (hw, zt) in enumerate(((16 * E, 0.55), (15 * E, 3.2), (14 * E, 4.75))): T.kiste(g, ax - hw, -hw, ZA - 0.1, ax + hw, hw, ZA + zt, MARMOR * (0.90 + 0.02 * i))
    for sx in (-1, 1):
        for sy in (-1, 1): T.kiste(g, ax + sx * 14 * E - 0.5, sy * 14 * E - 0.5, ZA + 4.75, ax + sx * 14 * E + 0.5, sy * 14 * E + 0.5, ZA + 5.3, MARMOR * 0.94)
    T.kiste(g, ax - 15 * E - 0.04, -15 * E - 0.04, ZA + 2.3, ax + 15 * E + 0.04, 15 * E + 0.04, ZA + 2.42, (0.60, 0.12, 0.10))      # roter Strich in halber Hoehe (Middot 3:1)
    T.kiste(g, ax - 3.0, -3.0, ZA + 4.75, ax + 3.0, 3.0, ZA + 5.2, (0.16, 0.12, 0.10)); T.kiste(g, ax - 2.0, -2.0, ZA + 5.2, ax + 2.0, 2.0, ZA + 5.9, FEUER0, 3.0)   # Holzstoss und Feuer
    bx, by = T.P(ax - 16 * E - 6.0, -7.0)                                                              # Becken (Kijor) zwischen Vorhalle und Altar, nach Sueden versetzt
    g.revolve([(1.0, ZA), (0.7, ZA + 0.7), (1.5, ZA + 1.3), (1.6, ZA + 1.7)], 12, (0.62, 0.42, 0.20), center=(bx, by, 0)); g.revolve([(1.45, ZA + 1.6), (0.05, ZA + 1.62)], 12, (0.25, 0.38, 0.48), center=(bx, by, 0), smooth=False)
    for i in range(8):                                                                               # Schlachtplatz noerdlich des Altars: Tische, niedrige Pfeiler, Ringe
        T.kiste(g, ax - 9 + 2.6 * i, 14.0, ZA, ax - 7.6 + 2.6 * i, 15.0, ZA + 0.85, MARMOR * 0.97)
        T.kiste(g, ax - 8.6 + 2.6 * i, 18.0, ZA, ax - 8.0 + 2.6 * i, 18.6, ZA + 1.6, MARMOR * 0.9); T.kiste(g, ax - 8.9 + 2.6 * i, 17.7, ZA + 1.6, ax - 7.7 + 2.6 * i, 18.9, ZA + 1.85, (0.35, 0.24, 0.15))
    rx, ry = np.meshgrid(ax - 8 + np.arange(6) * 3.2, 21.5 + np.arange(4) * 2.4); cx, cy = T.P(rx.ravel(), ry.ravel()); kisten(g, cx, cy, 0.22, 0.22, TA, ZA, ZA + 0.12, (0.30, 0.28, 0.26))
    T.kiste(g, ax - 7.5, -14 * E - 19.5, ZA, ax - 6.0, -14 * E - 17.6, ZA + 0.85, MARMOR); T.kiste(g, ax + 6.0, -14 * E - 19.5, ZA, ax + 7.5, -14 * E - 17.6, ZA + 0.85, (0.78, 0.80, 0.84))   # Marmor- und Silbertisch an der Rampe
    r0 = np.array([T.P(ax - 4.2, -14 * E), T.P(ax + 4.2, -14 * E), T.P(ax + 4.2, -14 * E - 16.8), T.P(ax - 4.2, -14 * E - 16.8)])
    rt = np.array([[*r0[0], ZA + 4.75], [*r0[1], ZA + 4.75], [*r0[2], ZA], [*r0[3], ZA]]); rb = rt.copy(); rb[:, 2] = ZA - 0.1
    g.quads(np.array([rt, [rb[0], rt[0], rt[3], rb[3]], [rt[1], rb[1], rb[2], rt[2]]]), MARMOR * 0.93)
    # Heiligtum: Vorhalle 100 Ellen breit und hoch, dahinter 70 Ellen breit, Front nach Osten, Gold an der Front
    xv, xh, xw = xn - 76 * E, xn - 76 * E - 11.0, xn - 176 * E; HT = ZH + 100 * E
    for i in range(12): T.kiste(g, xv, -20, ZA - 0.1, xv + 5.6 - 0.467 * i, 20, ZA + 3.16 * (i + 1) / 12, MARMOR * 0.95)           # 12 Stufen zur Vorhalle (Middot 3,6)
    T.kiste(g, xh, -50 * E, ZA - 0.2, xv, 50 * E, HT, MARMOR)
    T.kiste(g, xw, -35 * E, ZA - 0.2, xh, 35 * E, ZH + 60 * E, MARMOR * 0.985); T.kiste(g, xw + 1.5, -26 * E, ZH + 60 * E, xh, 26 * E, HT - 0.02, MARMOR)
    ring(T, g, xh - 0.5, -50 * E - 0.5, xv + 0.5, 50 * E + 0.5, HT - 1.4, HT + 1.6, 1.0, GOLD, 0.10)        # goldener Kranz
    ring(T, g, xw + 1.0, -26 * E - 0.5, xh - 0.4, 26 * E + 0.5, HT - 1.4, HT + 1.4, 0.9, GOLD, 0.10)
    ring(T, g, xw - 0.4, -35 * E - 0.4, xh - 0.4, 35 * E + 0.4, ZH + 60 * E - 1.0, ZH + 60 * E + 0.9, 0.8, MARMOR * 0.93)
    T.kiste(g, xv, -44 * E, ZH + 1.5, xv + 0.3, 44 * E, HT - 3.5, GOLD, 0.10)                            # Goldfront
    for zz in (ZH + 44 * E, ZH + 72 * E): T.kiste(g, xv + 0.3, -44 * E, zz, xv + 0.75, 44 * E, zz + 1.3, MARMOR * 0.96)   # Gesimse
    T.kiste(g, xv + 0.3, -13 * E, ZH, xv + 0.7, 13 * E, ZH + 43 * E, MARMOR * 0.97)                      # Rahmen des Eingangs
    T.kiste(g, xv + 0.3, -8 * E, ZH + 76 * E, xv + 0.6, 8 * E, ZH + 90 * E, (0.10, 0.08, 0.06))          # Fenster ueber dem Eingang
    for sgn in (-1, 1): T.kiste(g, xh, sgn * 50 * E - 0.3 * (sgn < 0), ZH + 2, xv, sgn * 50 * E + 0.3 * (sgn > 0), HT - 3.5, GOLD * 0.9, 0.06)   # Gold an den Flanken der Vorhalle
    T.kiste(g, xv + 0.7, -10 * E, ZH, xv + 0.85, 10 * E, ZH + 40 * E, (0.42, 0.28, 0.09))                 # offene Vorhalle: Blick auf die Goldwand (im Schatten)
    T.kiste(g, xv + 0.85, -5 * E, ZH, xv + 0.95, 5 * E, ZH + 20 * E, (0.30, 0.16, 0.42))                  # Vorhang (blau, purpur, scharlach, weiss) – vereinfacht
    T.kiste(g, xv + 0.95, -5 * E, ZH + 13 * E, xv + 1.0, 5 * E, ZH + 14.2 * E, (0.62, 0.12, 0.10)); T.kiste(g, xv + 0.95, -5 * E, ZH + 6 * E, xv + 1.0, 5 * E, ZH + 7.2 * E, (0.20, 0.28, 0.62))                 # Eingang 20 x 40 Ellen
    for yy in (-36, -20, 20, 36): T.kiste(g, xv + 0.3, yy * E - 1.1, ZH, xv + 0.9, yy * E + 1.1, HT - 5, MARMOR)
    # Antonia an der Nordwestecke (Groesse angenommen)
    N, Ln = kante(NW, NO); FE = HOF + 10.0; HA = FE + 40 * ELLE
    N.kiste(g, -6, 0.5, -20, 114, 45, FE, STEIN_D * 0.95)                                                  # Felssockel (120 x 45 m, Ritmeyer)
    N.kiste(g, -6, 0.5, FE, 114, 10, HA, STEIN_D); N.kiste(g, -6, 35, FE, 114, 45, HA, STEIN_D)
    N.kiste(g, -6, 10, FE, 5, 35, HA, STEIN_D); N.kiste(g, 103, 10, FE, 114, 35, HA, STEIN_D)
    N.kiste(g, 5, 10, FE, 103, 35, FE + 0.4, PFLASTER * 0.95)
    for (tx, ty, th) in ((-6, 0.5, 50), (100, 0.5, 70), (-6, 31, 50), (100, 31, 50)):
        N.kiste(g, tx - 0.3, ty - 0.3, FE, tx + 14.3, ty + 14.3, FE + th * ELLE, STEIN_D * 1.03); N.kiste(g, tx - 0.5, ty - 0.5, FE + th * ELLE, tx + 14.5, ty + 14.5, FE + th * ELLE + 1.2, STEIN_D)
    for i in range(9): N.kiste(g, 20 + 1.3 * i, -3.5, HOF, 21.3 + 1.3 * i + 1.0, 0.5, HOF + 15.5 - 0.0 - 1.6 * i if False else HOF + 1.2 + 1.55 * i, STEIN_D * 0.98)   # Treppe von der Antonia auf das Hallendach (Bell. 5.243)
    Eo, Lo = kante(SO, NO); Eo.kiste(g, Lo * 0.47 - 5, -0.35, HOF - 9.5, Lo * 0.47 + 5, 0.0, HOF - 1.0, (0.10, 0.09, 0.08))   # Osttor (Susa-Tor) zum Kidron
    Eo.kiste(g, Lo * 0.47 - 7, -5, -40, Lo * 0.47 + 7, 0, HOF - 9.5, STEIN)
    xo = Lo * 0.47; ZT = HOF - 9.5; Eo.kiste(g, xo - 7, -5.5, -40, xo + 7, 0.0, ZT, STEIN)                                 # Absatz vor dem Tor, Bruestung
    Eo.kiste(g, xo - 7, -5.5, ZT, xo + 7, -5.0, ZT + 1.0, STEIN * 0.96); Eo.kiste(g, xo + 6.5, -5.5, ZT, xo + 7, 0.0, ZT + 1.0, STEIN * 0.96)
    treppe(g, Eo, xo - 37, -5.0, xo - 7, 0.0, "-x", 60, ZT, 0.25, STEIN * 0.975)                                           # Lauf nach Sueden an der Mauer entlang (Form angenommen): 60 Stufen
    for i in range(30): Eo.kiste(g, xo - 7 - 1.0 * (i + 1), -5.5, -40, xo - 7 - 1.0 * i, -5.0, ZT - 0.5 * i + 0.9, STEIN * 0.96)   # Wange aussen
    Eo.kiste(g, xo - 42, -6.5, -40, xo - 37, 0.0, ZT - 15.0, PFLASTER * 0.97); Eo.kiste(g, xo - 42.5, -6.5, -40, xo - 42, 0.0, ZT - 14.2, STEIN * 0.96)   # unterer Absatz: hier beginnt der Weg ins Kidrontal

    treppe(g, Eo, xo - 42.5, -11.9, xo - 37, -6.5, "-y", 12, ZT - 15.0, 0.225, STEIN * 0.975)                              # zwoelf Stufen hinaus auf den Weg
    for u0, u1 in ((xo - 43.0, xo - 42.5), (xo - 37.0, xo - 36.5)): Eo.kiste(g, u0, -11.9, -40, u1, -6.5, ZT - 15.0 + 0.5, STEIN * 0.96)

def palast(g, G):
    """Palast des Herodes (an den Festen Sitz des Statthalters), nach Josephus, Bell. 5.176-183: Umfassungsmauer 30 Ellen hoch mit Tuermen,
    zwei grosse Wohnfluegel (Caesareum, Agrippeum) um Saeulenhoefe, dazwischen Gaerten mit Wegen, Kanaelen, Becken mit Wasserspeiern und
    Taubentuermen; am Nordende die drei Tuerme (Bell. 5.161-175) und das Lager der Besatzung (Bell. 5.245; 2.329). Vom Oberbau ist nichts
    erhalten (nur Podium und Stuetzmauern): Aufteilung, Masse, Terrasse und Platz im Osten sind angenommen."""
    x0, y0, x1, y1 = PALAST; zb = float(G.h(-700, -360)) + 1.5; R = Rahmen((0, 0), 0.0); r = np.random.default_rng(52)
    M = MARMOR * 0.96; WA = np.array([0.20, 0.38, 0.44]); GR = np.array([0.38, 0.46, 0.26]); DK = (0.13, 0.10, 0.08); HM = 30 * ELLE; yT = PALAST_TERRASSE[1]
    R.kiste(g, x0, y0, zb - 25, x1, y1, zb, PFLASTER * 0.97)                                                # Podium
    ring(R, g, x0, y0, x1, y1, zb, zb + HM, 2.6, STEIN)                                                     # Umfassungsmauer
    tu = [(tx, ty) for ty in np.linspace(y0, y1, 9)[:-1] for tx in (x0, x1) if not (tx == x1 and abs(ty - yT) < 22)] + [(tx, y0) for tx in np.linspace(x0, x1, 4)[1:-1]]
    for (tx, ty) in tu:
        R.kiste(g, tx - 4.5, ty - 4.5, zb - 25, tx + 4.5, ty + 4.5, zb + HM + 4.0, STEIN * 0.98); R.kiste(g, tx - 4.9, ty - 4.9, zb + HM + 4.0, tx + 4.9, ty + 4.9, zb + HM + 5.0, STEIN * 0.94)
    # Kasernenhof im Norden, hinter den drei Tuermen
    yk = y1 - 50.0
    R.kiste(g, x0 + 2.6, yk, zb, x1 - 2.6, y1 - 2.6, zb + 0.06, PFLASTER * 0.88)
    for (a, c_, sg) in ((x0 + 4, x0 + 15, 1), (x1 - 15, x1 - 4, -1)):
        R.kiste(g, a, yk + 4, zb, c_, y1 - 6, zb + 5.5, STEIN * 1.02); R.kiste(g, a - 0.3, yk + 3.7, zb + 5.5, c_ + 0.3, y1 - 5.7, zb + 6.0, STEIN * 0.95)
        xf = c_ if sg > 0 else a
        for yy in np.arange(yk + 8, y1 - 9, 5.5): R.kiste(g, xf - 0.07, yy - 0.6, zb + 0.06, xf + 0.07, yy + 0.6, zb + 2.3, DK)
    R.kiste(g, x0 + 34, y1 - 11, zb, x1 - 34, y1 - 5, zb + 4.6, STEIN * 1.0); R.kiste(g, x0 + 33.7, y1 - 11.3, zb + 4.6, x1 - 33.7, y1 - 4.7, zb + 5.0, STEIN * 0.94)   # Magazin / Staelle
    R.kiste(g, x0 + 2.6, yk - 1.4, zb, x1 - 2.6, yk, zb + 7.0, STEIN); R.kiste(g, -679, yk - 1.5, zb, -673, yk + 0.1, zb + 4.6, DK)                                 # Quermauer mit Tor
    # die beiden Fluegel
    def fluegel(ya, yb):
        a, c_ = x0 + 12.0, x1 - 12.0; w = 15.0; h1 = 15.5
        ring(R, g, a, ya, c_, yb, zb, zb + h1, w, M)
        ring(R, g, a - 0.4, ya - 0.4, c_ + 0.4, yb + 0.4, zb + h1, zb + h1 + 1.0, 0.8, M * 0.93)                 # Attika
        ring(R, g, a + 0.7, ya + 0.7, c_ - 0.7, yb - 0.7, zb + h1 - 0.1, zb + h1 + 0.03, w - 1.4, PFLASTER * 0.96)  # Dachflaeche
        for (px, py) in ((a, ya), (c_ - w, ya), (a, yb - w), (c_ - w, yb - w)):                                     # Eckbauten
            R.kiste(g, px + 1.0, py + 1.0, zb + h1 - 0.1, px + w - 1.0, py + w - 1.0, zb + h1 + 4.6, M * 0.99); R.kiste(g, px + 0.6, py + 0.6, zb + h1 + 4.6, px + w - 0.6, py + w - 0.6, zb + h1 + 5.3, M * 0.92)
        ia, ic, iya, iyb = a + w, c_ - w, ya + w, yb - w
        R.kiste(g, ia, iya, zb, ic, iyb, zb + 0.08, MARMOR * 0.90)                                                # Hof
        xs = np.arange(ia + 3.6, ic - 3.5, 4.0); ys = np.arange(iya + 3.6, iyb - 3.5, 4.0)
        R.saeulen(g, xs, [iya + 3.6, ys[-1]], zb, zb + 6.5, 0.42, MARMOR); R.saeulen(g, [ia + 3.6, xs[-1]], ys[1:-1], zb, zb + 6.5, 0.42, MARMOR)
        ring(R, g, ia - 0.3, iya - 0.3, ic + 0.3, iyb + 0.3, zb + 6.5, zb + 7.1, 5.0, M * 0.90)                     # Dach der Saeulenhalle
        cx, cy = (ia + ic) / 2, (iya + iyb) / 2
        R.kiste(g, ia + 8.5, iya + 8.5, zb, ic - 8.5, iyb - 8.5, zb + 0.16, GR)                                   # begruenter Hof
        ring(R, g, cx - 14, cy - 5, cx + 14, cy + 5, zb, zb + 0.65, 0.6, M); R.kiste(g, cx - 13.4, cy - 4.4, zb, cx + 13.4, cy + 4.4, zb + 0.45, WA)   # Becken
        R.kiste(g, cx - 0.35, cy - 0.35, zb, cx + 0.35, cy + 0.35, zb + 2.4, (0.45, 0.33, 0.16))                   # bronzener Wasserspeier
        tx = np.array([ia + 12, ic - 12, ia + 12, ic - 12, cx - 22, cx + 22]); ty = np.array([iya + 12, iya + 12, iyb - 12, iyb - 12, cy, cy])
        kugeln(g, tx, ty, np.full(6, zb + 3.4), np.full(6, 2.6), np.full(6, 2.3), np.array([0.27, 0.38, 0.22])); kisten(g, tx, ty, 0.25, 0.25, 0.0, zb, zb + 2.0, (0.25, 0.19, 0.13))
        for xf in (a, c_):                                                                                        # Fensterreihen der Aussenseiten
            for zz in (zb + 4.2, zb + 10.2):
                yy = np.arange(ya + 4, yb - 3, 5.0); kisten(g, np.full(len(yy), xf), yy, 0.07, 0.55, 0.0, zz, zz + 1.8, DK)
        for yf in (ya, yb):
            for zz in (zb + 4.2, zb + 10.2):
                xx = np.arange(a + 4, c_ - 3, 5.0); kisten(g, xx, np.full(len(xx), yf), 0.55, 0.07, 0.0, zz, zz + 1.8, DK)
    yn0, yn1 = yk - 87.0, yk - 5.0; ys0, ys1 = y0 + 38.0, y0 + 120.0
    fluegel(yn0, yn1); fluegel(ys0, ys1)
    # Garten zwischen den Fluegeln
    ga, gb = ys1 + 4.0, yn0 - 4.0; cx, cy = (x0 + x1) / 2, (ga + gb) / 2
    R.kiste(g, x0 + 15.5, ga, zb, x1 - 15.5, gb, zb + 0.10, GR)
    R.kiste(g, cx - 2.5, ga, zb, cx + 2.5, gb, zb + 0.17, PFLASTER * 1.02); R.kiste(g, x0 + 15.5, cy - 2.5, zb, x1 - 15.5, cy + 2.5, zb + 0.19, PFLASTER * 1.0)   # Wege
    for sg in (-1, 1):                                                                                           # Saeulenhallen an West- und Ostmauer
        xa = x0 + 13.5 if sg < 0 else x1 - 13.5; xw = x0 + 2.3 if sg < 0 else x1 - 2.3
        R.saeulen(g, [xa], np.arange(ga + 2, gb - 1, 4.0), zb, zb + 6.0, 0.40, MARMOR); R.kiste(g, min(xw, xa + sg * 0.9), ga, zb + 6.0, max(xw, xa + sg * 0.9), gb, zb + 6.6, M * 0.90)
        R.kiste(g, min(xw, xa + sg * 2.0), ga, zb, max(xw, xa + sg * 2.0), gb, zb + 0.12, PFLASTER * 0.97)
        yc = cy + sg * 17.0                                                                                      # Kanaele
        R.kiste(g, x0 + 22, yc - 1.7, zb, x1 - 22, yc + 1.7, zb + 0.42, M * 0.92); R.kiste(g, x0 + 22.5, yc - 1.2, zb, x1 - 22.5, yc + 1.2, zb + 0.47, WA)
        R.kiste(g, cx - 2.5, yc - 2.2, zb, cx + 2.5, yc + 2.2, zb + 0.75, PFLASTER * 1.02)                           # Steg
        px, py = (x0 + 24, ga + 7) if sg < 0 else (x1 - 24, gb - 7)                                               # Taubenturm
        g.revolve([(2.3, zb), (2.0, zb + 7.0), (2.5, zb + 7.2), (0.1, zb + 8.8)], 12, M * 0.95, center=(px, py, 0), smooth=False)
    g.revolve([(6.0, zb), (6.0, zb + 0.85), (5.3, zb + 0.85), (5.3, zb + 0.5)], 20, M, center=(cx, cy, 0), smooth=False)   # rundes Becken in der Mitte
    g.revolve([(5.3, zb + 0.6), (0.05, zb + 0.61)], 20, WA, center=(cx, cy, 0), smooth=False); R.kiste(g, cx - 0.4, cy - 0.4, zb, cx + 0.4, cy + 0.4, zb + 3.0, (0.45, 0.33, 0.16))
    X, Y = np.meshgrid(np.arange(x0 + 24, x1 - 22, 7.5), [cy - 30, cy - 9, cy + 9, cy + 30]); X, Y = X.ravel(), Y.ravel(); k = (np.abs(X - cx) > 5) & (np.hypot(X - cx, Y - cy) > 10)
    X, Y = X[k], Y[k]; n = len(X); rad = r.uniform(2.3, 3.0, n)
    kugeln(g, X, Y, zb + 1.6 + rad, rad, rad * 0.85, (np.array([0.25, 0.37, 0.21])[None] * (0.85 + 0.3 * r.random(n))[:, None]).astype(np.float32)); kisten(g, X, Y, 0.25, 0.25, 0.0, zb, zb + 2.2, (0.25, 0.19, 0.13))
    yz = np.arange(ga + 5, gb - 4, 7.0); yz = yz[np.abs(yz - cy) > 9]; xz = np.concatenate([np.full(len(yz), cx - 4.2), np.full(len(yz), cx + 4.2)]); yz = np.concatenate([yz, yz])
    kugeln(g, xz, yz, np.full(len(xz), zb + 4.4), np.full(len(xz), 1.05), np.full(len(xz), 4.4), np.array([0.17, 0.27, 0.17]))                # Zypressen am Mittelweg
    # Wirtschaftshof im Sueden
    R.kiste(g, x0 + 6, y0 + 6, zb, x0 + 44, y0 + 18, zb + 6.0, STEIN * 1.03); R.kiste(g, x1 - 50, y0 + 6, zb, x1 - 6, y0 + 16, zb + 5.0, STEIN * 1.01); R.kiste(g, x1 - 50.3, y0 + 5.7, zb + 5.0, x1 - 5.7, y0 + 16.3, zb + 5.4, STEIN * 0.94)
    R.kiste(g, x0 + 5.7, y0 + 5.7, zb + 6.0, x0 + 44.3, y0 + 18.3, zb + 6.4, STEIN * 0.94)
    # die drei Tuerme: Hippikus 25 Ellen im Geviert/80 hoch, Phasael 40/90, Mariamne 20/55 (Josephus)
    for (tx, ty, s, h) in ((x0 + 2, y1 + 3, 13.1, 42), (x0 + 40, y1 + 3, 21, 47), (x1 - 20, y1 + 3, 10.5, 29)):
        R.kiste(g, tx, ty, zb - 25, tx + s, ty + s, zb + h * 0.55, STEIN); R.kiste(g, tx - 0.5, ty - 0.5, zb + h * 0.55, tx + s + 0.5, ty + s + 0.5, zb + h * 0.55 + 1.0, STEIN * 0.95)   # massiver Sockel mit Umgang
        R.kiste(g, tx + 2, ty + 2, zb + h * 0.55 + 1.0, tx + s - 2, ty + s - 2, zb + h, MARMOR * 0.95)
        R.kiste(g, tx + 1.6, ty + 1.6, zb + h, tx + s - 1.6, ty + s - 1.6, zb + h + 1.2, MARMOR * 0.92)
        for zz in (zb + h * 0.55 + 4.0, zb + h * 0.55 + 9.0):
            if zz + 2 < zb + h:
                for q in np.arange(tx + 3.5, tx + s - 3.0, 2.5): R.kiste(g, q - 0.35, ty + 1.93, zz, q + 0.35, ty + s - 1.93, zz + 1.5, DK)
    # Platz vor dem Osttor mit Terrasse (Standort einer Figur: PALAST_TERRASSE; Menge: PALAST_HOF)
    a_, b_, c_, d_ = PALAST_PLATZ; zp = G.zplatz; zt = zp + 3.2
    R.kiste(g, x1 - 1, b_, zp - 12, a_, d_, zp, PFLASTER * 0.95)
    U, V = np.meshgrid(np.arange(a_ + 2, c_, 4.0), np.arange(b_ + 2, d_, 4.0)); U, V = U.ravel(), V.ravel()
    kisten(g, U, V, 2.0, 2.0, 0.0, zp - 12, zp + 0.03, (PFLASTER[None] * (0.93 + 0.10 * r.random(len(U)))[:, None]).astype(np.float32))
    R.kiste(g, x1 - 0.5, yT - 13, zp - 12, x1 + 9, yT + 13, zt, STEIN * 1.02); R.kiste(g, x1 + 0.3, yT - 12.6, zt - 0.2, x1 + 8.5, yT + 12.6, zt + 0.04, MARMOR * 0.92)
    R.kiste(g, x1 + 8.6, yT - 13, zt, x1 + 9, yT + 13, zt + 0.95, STEIN * 0.97)                                    # Bruestung zum Platz
    for sg in (-1, 1):
        for i in range(7):
            ya_ = yT + sg * (13 + 0.8 * i); R.kiste(g, x1 - 0.5, min(ya_, ya_ + sg * 0.8), zp - 12, x1 + 4.5, max(ya_, ya_ + sg * 0.8), zt - 0.4 * (i + 1), STEIN * (0.98 + 0.015 * (i % 2)))
    R.saeulen(g, [x1 + 3.2], yT + np.arange(-10, 10.1, 4.0), zt + 0.04, zt + 7.0, 0.45, MARMOR)
    R.kiste(g, x1 - 0.5, yT - 11.6, zt + 7.0, x1 + 4.3, yT + 11.6, zt + 7.9, M); R.kiste(g, x1 - 0.5, yT - 12.0, zt + 7.9, x1 + 4.7, yT + 12.0, zt + 8.3, M * 0.92)
    R.kiste(g, x1 - 0.2, yT - 2.2, zt + 0.04, x1 + 0.09, yT + 2.2, zt + 4.8, DK)                                    # Tor
    # Torbau (7. Runde; ANNAHME): hinter dem Tor geht das Gebaeude weiter – ein Trakt verbindet die Umfassungsmauer mit dem Ostarm des
    # Nordfluegels (vorher klaffte dort ein 9 m breiter Zwischenraum, 10 m tief unter der Schwelle des Tors). Seine Stirnseiten liegen IN
    # der Mauer bzw. hinter der Attika des Fluegels (keine deckungsgleichen Flaechen); Oberkante unter den Marken der Szenen (zb + 17,5).
    ta_, tb_ = x1 - 13.2, x1 - 1.3; hT = HM + 0.9
    R.kiste(g, ta_, yT - 9.0, zb, tb_, yT + 9.0, zb + hT, M * 0.98); R.kiste(g, ta_ - 0.3, yT - 9.3, zb + hT, tb_ + 0.3, yT + 9.3, zb + hT + 0.35, M * 0.92)
    R.kiste(g, ta_ + 0.5, yT - 8.5, zb + hT + 0.35, tb_ - 0.5, yT + 8.5, zb + hT + 0.42, PFLASTER * 0.96)
    for yf in (yT - 9.0, yT + 9.0):
        for zz in (zb + 4.2, zb + 10.2):
            xx = np.array([x1 - 9.6, x1 - 6.4]); kisten(g, xx, np.full(2, yf), 0.55, 0.07, 0.0, zz, zz + 1.8, DK)

def hausblock(g, G, x, y, hx, hy, dreh, h, ton, r, obergemach=0.0, tuer=0.6, bruestung=0.55, fenster=0.45):
    """Haeuser mit Flachdach, jedes auf einem eigenen Sockel: der Sockel reicht bis unter den tiefsten Punkt des Gelaendes unter dem Haus,
    der Fussboden liegt am hoechsten. Dazu Dachbruestung (Dtn 22,8), Tuer, Fenster, Obergemach bei einem Teil. Gibt die Fussbodenhoehe zurueck."""
    x, y, hx, hy, dreh, h = [np.asarray(a, float) for a in (x, y, hx, hy, dreh, h)]; n = len(x); ton = np.asarray(ton, float)
    if n == 0: return np.zeros(0)
    c, s = np.cos(dreh), np.sin(dreh); Z = [G.h(x, y)]
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): Z.append(G.h(x + sx * hx * c - sy * hy * s, y + sx * hx * s + sy * hy * c))
    Z = np.stack(Z); zlo = Z.min(0); zf = Z.max(0) + 0.15; f32 = lambda a: np.asarray(a, np.float32)
    kisten(g, x, y, hx + 0.3, hy + 0.3, dreh, zlo - 1.5, zf, f32(ton * 0.80))                                    # Sockel aus Bruchstein
    kisten(g, x, y, hx, hy, dreh, zf - 0.2, zf + h, f32(ton))
    kisten(g, x, y, hx - 0.35, hy - 0.35, dreh, zf + h - 0.1, zf + h + 0.012, f32(ton * 0.90))                    # Dachflaeche
    k = r.random(n) < bruestung; t = 0.14
    for (ox, oy, ax, ay) in ((hx - t, 0 * hx, 0 * hx + t, hy), (-(hx - t), 0 * hx, 0 * hx + t, hy), (0 * hx, hy - t, hx - 2 * t, 0 * hx + t), (0 * hx, -(hy - t), hx - 2 * t, 0 * hx + t)):
        kisten(g, (x + ox * c - oy * s)[k], (y + ox * s + oy * c)[k], ax[k], ay[k], dreh[k], (zf + h)[k], (zf + h + 0.6)[k], f32((ton * 0.96)[k]))
    k = r.random(n) < obergemach; ox = r.uniform(-1.2, 1.2, n); oy = r.uniform(-1.2, 1.2, n)
    kisten(g, (x + ox)[k], (y + oy)[k], (hx * 0.45)[k], (hy * 0.5)[k], dreh[k], (zf + h)[k], (zf + h + r.uniform(2.2, 3.2, n))[k], f32((ton * 1.03)[k]))
    k = r.random(n) < tuer; dk = (0.16, 0.13, 0.10)
    kisten(g, (x + c * hx)[k], (y + s * hx)[k], 0.06, 0.5, dreh[k], zf[k], (zf + 1.9)[k], dk)
    vx, vy = x + c * (hx + 0.95), y + s * (hx + 0.95); zv = G.h(vx, vy); k2 = k & (zf - zv > 0.45)                  # Stufe vor der Tuer, wo der Hang abfaellt
    kisten(g, vx[k2], vy[k2], 0.65, 0.8, dreh[k2], zv[k2] - 0.8, (zf - 0.18)[k2], f32((ton * 0.78)[k2]))
    for sg in (-1, 1):
        k = r.random(n) < fenster; off = r.uniform(-0.5, 0.5, n) * hx; zz = zf + np.minimum(h * 0.55, h - 1.3)
        kisten(g, (x + off * c - sg * hy * s)[k], (y + off * s + sg * hy * c)[k], 0.3, 0.05, dreh[k], zz[k], (zz + 0.65)[k], dk)
    return zf


def hausdetails(g, G, x, y, hx, hy, dreh, h, zf, ton, ober, r):
    """Was ein Haus von nah zum Haus macht: Aussentreppe aufs Dach, ummauerter Hof vor der Tuer mit Eingang (teils mit Baum), Pergola mit Matten auf dem
    Dach, Vordach und Sturz an der Tuer. Verteilung frei, in der Oberstadt haeufiger (dort groessere Haeuser, Befund Herodianisches Viertel)."""
    n = len(x); c, s = np.cos(dreh), np.sin(dreh); f32 = lambda a: np.asarray(a, np.float32); O = np.zeros(n)
    P = lambda lx, ly, k: ((x + lx * c - ly * s)[k], (y + lx * s + ly * c)[k])
    px, py = P(hx + 0.04, O, slice(None)); kisten(g, px, py, 0.09, 0.72, dreh, zf + 1.9, zf + 2.14, f32(ton * 1.07))            # Tuersturz
    k = r.random(n) < np.where(ober, 0.50, 0.34); sg = np.where(r.random(n) < 0.5, 1.0, -1.0); ns = 7                        # Aussentreppe an einer Laengsseite
    for i in range(ns):
        px, py = P(-hx + (i + 0.5) * 1.6 * hx / ns, sg * (hy + 0.5), k)
        kisten(g, px, py, (0.8 * hx / ns)[k], 0.5, dreh[k], (zf - 4.0)[k], (zf + h * (i + 1) / ns)[k], f32((ton * 0.86)[k]))
    k = r.random(n) < np.where(ober, 0.38, 0.24); t = r.uniform(3.2, 4.6, n)                                                 # Hof vor der Tuer
    k &= ~haus_im_weg(x + (hx + t / 2) * c, y + (hx + t / 2) * s, t / 2 + 0.2, hy, dreh)                                      # ... aber nie in eine Strasse hinein (Rueckmeldung 7)
    def wand(lx, ly, ax, ay):
        px, py = P(lx, ly, k); z = G.h(px, py); kisten(g, px, py, (ax + O)[k], (ay + O)[k], dreh[k], z - 2.5, zf[k] + 1.9, f32((ton * 0.88)[k]))
    wand(hx + t / 2, hy - 0.13, t / 2, 0.13); wand(hx + t / 2, -(hy - 0.13), t / 2, 0.13); wand(hx + t, (hy + 0.7) / 2, 0.13, (hy - 0.7) / 2); wand(hx + t, -(hy + 0.7) / 2, 0.13, (hy - 0.7) / 2)
    kb = k & (r.random(n) < 0.4); px, py = P(hx + t * 0.55, hy * 0.45, kb); z = G.h(px, py)
    kugeln(g, px, py, z + 2.7, np.full(len(px), 1.5), np.full(len(px), 1.2), (0.31, 0.41, 0.25), seg=6, ringe=3); kisten(g, px, py, 0.13, 0.13, 0.0, z - 1, z + 2.0, (0.24, 0.18, 0.13))
    k = r.random(n) < np.where(ober, 0.22, 0.11); zr = zf + h; tuch = 0.45 * ton + 0.55 * np.array([[0.72, 0.64, 0.46], [0.62, 0.52, 0.36], [0.56, 0.40, 0.30], [0.52, 0.50, 0.40]])[r.integers(0, 4, n)]   # Pergola auf dem Dach
    for (ax, ay) in ((-1, -1), (1, -1), (1, 1), (-1, 1)): px, py = P(ax * hx * 0.42 - hx * 0.25, ay * hy * 0.5, k); kisten(g, px, py, 0.1, 0.1, dreh[k], zr[k], (zr + 2.1)[k], HOLZ * 0.9)
    px, py = P(-hx * 0.25, O, k); kisten(g, px, py, (hx * 0.5)[k], (hy * 0.58)[k], dreh[k], (zr + 2.1)[k], (zr + 2.22)[k], f32(tuch[k]), boden=True)       # Matten auf dem Gestell (keine einzelnen Latten: die flimmern aus der Ferne)
    k = (r.random(n) < 0.2) & ~haus_im_weg(x + (hx + 0.9) * c, y + (hx + 0.9) * s, 0.9, 1.1, dreh); px, py = P(hx + 0.8, O, k); kisten(g, px, py, 0.8, 1.05, dreh[k], (zf + 2.3)[k], (zf + 2.36)[k], f32(tuch[k]), boden=True)   # Vordach
    for sy in (-0.95, 0.95): px, py = P(hx + 1.5, sy + O, k); kisten(g, px, py, 0.08, 0.08, dreh[k], (zf - 2.0)[k], (zf + 2.3)[k], HOLZ * 0.9)

def haus_kaiphas(g, G):
    """Haus des Kaiphas – Lage und Form ANGENOMMEN: reiches Hofhaus der Oberstadt nach dem Muster der ausgegrabenen Haeuser im Herodianischen Viertel
    ('Palatial Mansion': Raeume um einen gepflasterten Hof, Obergeschoss, Zisterne, Ritualbad). Tor zur Gasse im Osten (KAIPHAS_TOR), Innenhof
    (KAIPHAS_HOF; Feuer der Knechte, 'unten im Hof', Mk 14,54.66), Saal im Obergeschoss des Nordfluegels (KAIPHAS_SAAL), Aussentreppe und Galerie."""
    R = Rahmen(KAIPHAS, KAIPHAS_DREH); zk = float(G.h(*KAIPHAS)); F = zk + 0.3; OG = F + 4.7; M2 = MARMOR * 0.93; DK = (0.11, 0.09, 0.07); zu = zk - 8; ST = STEIN * 0.92
    R.kiste(g, -24, -20, zu, 24, -10, zk + 9.5, M2); R.kiste(g, -24, 10, zu, 24, 20, zk + 10.6, M2 * 1.01); R.kiste(g, -24, -10, zu, -14, 10, zk + 9.5, M2 * 0.99)   # Sued-, Nord- (Saal), Westfluegel
    for sg in (-1, 1): R.kiste(g, 14, sg * 2.2, zu, 24, sg * 10, zk + 7.0, M2 * 0.98)                                       # Torfluegel im Osten mit Durchfahrt
    R.kiste(g, 14, -2.2, F + 4.3, 24, 2.2, zk + 7.0, M2 * 0.98); R.kiste(g, -14, -10, zu, 23.97, 10, F, PFLASTER)                # Sturz; Pflaster von Hof und Durchfahrt
    for (a, b, c2, d2, zt) in ((-24, -20, 24, -10, zk + 9.5), (-24, 10, 24, 20, zk + 10.6), (-24, -10, -14, 10, zk + 9.5), (14, -10, 24, 10, zk + 7.0)):   # Daecher mit Bruestung
        ring(R, g, a, b, c2, d2, zt, zt + 0.75, 0.3, M2 * 0.97); R.kiste(g, a + 0.3, b + 0.3, zt, c2 - 0.3, d2 - 0.3, zt + 0.06, PFLASTER * 0.93)
    for (a, b, c2, d2) in ((-24.2, -20.2, 24.2, -20), (-24.2, 20, 24.2, 20.2), (-24.2, -20, -24, 20)): R.kiste(g, a, b, zu, c2, d2, zk + 1.3, ST)                 # Sockel aus Quadern
    for sg in (-1, 1):                                                                                                    # Tor: Gewaende, Sturz, Fluegel nach innen offen
        R.kiste(g, 24, sg * 2.2, zu, 24.4, sg * 3.0, F + 5.1, ST); R.kiste(g, 21.2, sg * 2.04, F, 23.7, sg * 2.17, F + 4.1, HOLZ * 0.85)
        R.kiste(g, 24, sg * 3.0, zu, 24.2, sg * 10, zk + 1.3, ST)
    R.kiste(g, 24, -3.0, F + 4.3, 24.4, 3.0, F + 5.1, ST)
    R.kiste(g, 23.97, -5, zu, 29, 5, F, PFLASTER * 0.97); treppe(g, R, 29, -5, 33.8, 5, "+x", 8, F, 0.2, PFLASTER * 0.95, tief=zu)   # Vorplatz und Stufen zur Gasse
    R.kiste(g, -14.2, 7.0, OG - 0.3, 14.2, 10.2, OG, M2 * 0.95); R.saeulen(g, np.arange(-12, 12.1, 4.0), [7.35], F, OG - 0.3, 0.28, M2)    # Galerie vor dem Saal, auf Saeulen
    R.kiste(g, -12.4, 7.0, OG, 14.2, 7.2, OG + 0.95, M2 * 0.97); R.saeulen(g, np.arange(-12, 12.1, 4.0), [7.35], OG + 0.95, zk + 8.8, 0.18, M2)
    R.kiste(g, -14.2, 6.8, zk + 8.8, 14, 10.2, zk + 9.0, HOLZ * 1.35)                                                          # Schattendach der Galerie
    treppe(g, R, -14.06, -6.8, -12.4, 7.0, "-y", 20, OG, 4.7 / 20, M2 * 0.9, tief=F - 0.5)                                     # Aussentreppe im Hof am Westfluegel
    for j in range(4): R.kiste(g, -12.4, 7.0 - 3.45 * (j + 1), F - 0.5, -12.2, 7.0 - 3.45 * j, OG - 4.7 * j / 4 + 0.9, M2 * 0.95)
    for xx in (-8.0, 0.0, 8.0): R.kiste(g, xx - 0.65, 9.93, F, xx + 0.65, 10.0, F + 2.2, DK)                                 # Tueren und Fenster zum Hof
    for xx in (-6.0, 6.0): R.kiste(g, xx - 0.9, 9.93, OG, xx + 0.9, 10.0, OG + 2.7, DK)
    for xx in (-10.0, -2.0, 2.0, 10.0): R.kiste(g, xx - 0.5, 9.93, OG + 1.2, xx + 0.5, 10.0, OG + 2.6, DK)
    for xx in (-6.0, 6.0): R.kiste(g, xx - 0.65, -10.0, F, xx + 0.65, -9.93, F + 2.2, DK)
    for xx in (-9.0, -3.0, 3.0, 9.0): R.kiste(g, xx - 0.4, -10.0, F + 5.6, xx + 0.4, -9.93, F + 6.8, DK)
    R.kiste(g, -14.0, -9.2, F, -13.93, -7.9, F + 2.2, DK)
    for yy in (-6.0, 6.0): R.kiste(g, 13.93, yy - 0.65, F, 14.0, yy + 0.65, F + 2.2, DK)
    for xx in np.arange(-18, 18.1, 6.0):                                                                                 # kleine Fenster nach aussen, nur oben
        R.kiste(g, xx - 0.35, -20.07, zk + 6.2, xx + 0.35, -20.0, zk + 7.1, DK); R.kiste(g, xx - 0.45, 20.0, zk + 6.4, xx + 0.45, 20.07, zk + 7.8, DK)
    for yy in np.arange(-15, 15.1, 6.0): R.kiste(g, -24.07, yy - 0.35, zk + 6.2, -24.0, yy + 0.35, zk + 7.1, DK)
    for yy in (-6.5, 6.5): R.kiste(g, 24.0, yy - 0.35, zk + 4.7, 24.07, yy + 0.35, zk + 5.5, DK)
    qx, qy = R.P(-8.0, -5.5); g.revolve([(0.95, F), (0.95, F + 0.8), (0.65, F + 0.8)], 12, ST, center=(qx, qy, 0), smooth=False); g.revolve([(0.65, F + 0.55), (0.03, F + 0.56)], 12, (0.07, 0.06, 0.05), center=(qx, qy, 0), smooth=False)   # Zisterne
    ring(R, g, 8.6, -9.6, 13.4, -5.6, F, F + 0.5, 0.4, ST); R.kiste(g, 9.0, -9.2, F - 1, 13.0, -6.0, F + 0.1, (0.20, 0.36, 0.42))    # Ritualbad
    for (jx, jy) in ((-11.0, -9.0), (-9.9, -9.2), (11.5, 5.5), (12.4, 6.1), (3.5, -9.2)): qx, qy = R.P(jx, jy); g.revolve([(0.2, F), (0.42, F + 0.5), (0.3, F + 0.95), (0.16, F + 1.05)], 8, (0.66, 0.46, 0.32), center=(qx, qy, 0))   # Vorratskruege
    for (ax, ay) in ((-16, -18), (-4, -18), (-4, -12), (-16, -12)): R.kiste(g, ax - 0.08, ay - 0.08, zk + 9.5, ax + 0.08, ay + 0.08, zk + 11.7, HOLZ * 0.9)          # Pergola auf dem Suedfluegel
    R.kiste(g, -16.4, -18.4, zk + 11.7, -3.6, -11.6, zk + 11.8, (0.70, 0.62, 0.45))

def haus_obergemach(g, G):
    """Haus mit dem Obergemach (Ort nach der Ueberlieferung, nicht belegt): zweistoeckig, das 'grosse Obergemach' (Mk 14,15) ueber eine Aussentreppe an der
    Nordseite erreichbar, Tuer des Erdgeschosses im Osten. Form angenommen."""
    R = Rahmen(COENACULUM, -0.1); zc = float(G.h(*COENACULUM)); M2 = MARMOR * 0.93; DK = (0.11, 0.09, 0.07); ZO = zc + 4.55
    R.kiste(g, -8, -6, zc - 6, 8, 6, zc + 8.5, M2 * 0.97); ring(R, g, -8.3, -6.3, 8.3, 6.3, zc + 8.5, zc + 9.3, 0.55, M2 * 0.93); R.kiste(g, -7.75, -5.75, zc + 8.4, 7.75, 5.75, zc + 8.62, PFLASTER * 0.95)
    ring(R, g, -8.1, -6.1, 8.1, 6.1, zc + 4.25, ZO, 0.1, M2 * 0.88); ring(R, g, -8.15, -6.15, 8.15, 6.15, zc - 6, zc + 1.0, 0.15, STEIN * 0.92)                # Gurtgesims, Sockel
    for xx in (-5.0, -1.7, 1.7, 5.0): R.kiste(g, xx - 0.55, -6.05, zc + 5.6, xx + 0.55, -6.0, zc + 7.3, DK); R.kiste(g, xx - 0.55, 6.0, zc + 5.6, xx + 0.55, 6.05, zc + 7.3, DK)   # Fenster des Obergemachs
    for yy in (-3.0, 0.0, 3.0): R.kiste(g, 8.0, yy - 0.55, zc + 5.6, 8.05, yy + 0.55, zc + 7.3, DK); R.kiste(g, -8.05, yy - 0.55, zc + 5.6, -8.0, yy + 0.55, zc + 7.3, DK)
    R.kiste(g, 8.0, -2.65, zc + 0.1, 8.22, -1.35, zc + 2.25, DK); R.kiste(g, 8.0, -3.4, zc - 4, 9.7, -0.6, zc + 0.1, STEIN * 0.9); R.kiste(g, 9.7, -3.4, zc - 4, 10.5, -0.6, zc - 0.3, STEIN * 0.88)   # Tuer im Osten, zwei Stufen
    treppe(g, R, -5.0, 6.0, 6.2, 7.4, "+x", 16, ZO, 4.0 / 16, M2 * 0.9, tief=zc - 4); R.kiste(g, -8.0, 6.0, zc - 4, -5.0, 7.4, ZO, M2 * 0.92)                   # Aussentreppe zum Obergemach, Podest
    R.kiste(g, -8.0, 7.4, zc - 4, -5.0, 7.6, ZO + 0.9, M2 * 0.95); R.kiste(g, -8.2, 6.0, zc - 4, -8.0, 7.6, ZO + 0.9, M2 * 0.95)
    for j in range(4): R.kiste(g, -5.0 + 2.8 * j, 7.4, zc - 4, -5.0 + 2.8 * (j + 1), 7.6, ZO - 1.0 * j + 0.9, M2 * 0.95)
    R.kiste(g, -7.3, 6.0, ZO, -6.1, 6.22, ZO + 2.1, DK)                                                                    # Tuer des Obergemachs
    for (ax, ay) in ((2.5, -4.5), (6.8, -4.5), (6.8, 0.0), (2.5, 0.0)): R.kiste(g, ax - 0.07, ay - 0.07, zc + 8.6, ax + 0.07, ay + 0.07, zc + 10.5, HOLZ * 0.9)   # Laubdach auf dem Dach
    R.kiste(g, 2.2, -4.8, zc + 10.5, 7.1, 0.3, zc + 10.58, (0.66, 0.58, 0.42))

def gassen_szenen():
    """Die drei Gassen, die k13 und k16 bis zur 4. Runde oertlich freiraeumten: (Linienzug, Zuschlag zur halben Hausgroesse). Lage wie dort."""
    Rk = Rahmen(KAIPHAS, KAIPHAS_DREH); x1 = PALAST[2]; b_, d_ = PALAST_PLATZ[1], PALAST_PLATZ[3]; xs = x1 + 8.2; Pow = band_mitte(OST_WEST); k = int(np.where(Pow[:, 0] < -447.0)[0][-1])
    L13 = [Rk.P(31, 0), Rk.P(34, 14), (-556, -588), (-580, -570), (xs + 3, -553), (xs, -535), (xs, -440), (xs + 2, b_ - 22), (x1 + 14, b_ - 4)]
    La = [(x1 + 4, d_ + 0.02), (x1 + 4, -240), (x1 + 5.5, -226), (-601.5, -217.6), tuple(Pow[1])]; Lc = [tuple(Pow[k]), (-441.5, -189.5), (-437.6, -179.0), _RG.P(0, -6.5)]
    return [(L13, 2.7), (La, 2.9), (Lc, 7.6)]

HAUS = {}
def haeuser(g, G):
    """Wohnhaeuser mit Flachdach: unten dicht und klein, in der Oberstadt groesser und heller."""
    step = 11.5; xs = np.arange(-800, 300, step); ys = np.arange(-1050, 380, step); X, Y = np.meshgrid(xs, ys); x = X.ravel(); y = Y.ravel()
    n = len(x); x = x + _rng.uniform(-2.2, 2.2, n); y = y + _rng.uniform(-2.2, 2.2, n)
    ok = stadt_maske(x, y) & ~inpoly(x, y, np.array([(PALAST[0] - 14, PALAST[1] - 14), (PALAST[2] + 14, PALAST[1] - 14), (PALAST[2] + 14, PALAST[3] + 40), (PALAST[0] - 14, PALAST[3] + 40)]))
    for L in (MAUER1_N, MAUER1_S, MAUER2): ok &= dist_linie(x, y, L) > 11
    ok &= dist_linie(x, y, TAL_MASKE) > 8; ok &= dist_linie(x, y, OST_WEST) > 7
    ok &= dist_linie(x, y, np.concatenate([PLATT, PLATT[:1]])) > 22
    Rs_, Ls_ = kante(SW, SO); xs_ = (x - SW[0]) * Rs_.c + (y - SW[1]) * Rs_.s; ys_ = -(x - SW[0]) * Rs_.s + (y - SW[1]) * Rs_.c
    ok &= ~((xs_ > 8) & (xs_ < 236) & (ys_ > -66) & (ys_ < 5))                                          # Platz vor den Hulda-Toren
    for (cx, cy, hx_, hy_, a_) in TEICHE: ok &= np.hypot(x - cx, y - cy) > max(hx_, hy_) + 16
    ok &= np.hypot(x - HANNAS[0], y - HANNAS[1]) > 26; ok &= np.hypot(x - KAIPHAS[0], y - KAIPHAS[1]) > 34; ok &= np.hypot(x - COENACULUM[0], y - COENACULUM[1]) > 16
    ok &= _rng.random(n) > 0.06; a_, b_, c_, d_ = PALAST_PLATZ; ok &= ~((x > a_ - 8) & (x < c_ + 7) & (y > b_ - 7) & (y < d_ + 7))
    x, y = x[ok], y[ok]; n = len(x); ober = (x < -230) & (y < -130)
    dreh = 0.25 * np.sin(x * 0.004 + 1.0) + 0.2 * np.sin(y * 0.005) + _rng.normal(0, 0.05, n)
    hx = np.where(ober, _rng.uniform(4.2, 5.6, n), _rng.uniform(3.2, 5.2, n)); hy = np.where(ober, _rng.uniform(4.2, 5.6, n), _rng.uniform(3.2, 5.2, n))
    h = np.where(ober, _rng.uniform(5.5, 9.5, n), _rng.uniform(3.4, 7.5, n))
    pal = np.array([[0.90, 0.87, 0.79], [0.95, 0.93, 0.88], [0.87, 0.80, 0.67], [0.83, 0.79, 0.72], [0.90, 0.83, 0.76]])      # Kalkstein, Kalkputz, Ocker, grau, roetlich
    pu = np.array([[0.80, 0.75, 0.65], [0.87, 0.84, 0.77], [0.76, 0.68, 0.54], [0.72, 0.68, 0.61], [0.79, 0.71, 0.62]])
    idx = _rng.choice(5, n, p=[0.44, 0.17, 0.15, 0.14, 0.10]); ton = (0.86 + 0.14 * _rng.random(n))[:, None] * np.where(ober[:, None], pal[idx], pu[idx]); ton = ton * (1 + _rng.normal(0, 0.02, (n, 3)))
    hausblock(Geo(), G, x, y, hx, hy, dreh, h, ton, _rng, obergemach=0.38)                              # Leerlauf: haelt die Zufallsfolge (und damit alles Spaetere) wie bisher
    Rk = Rahmen(KAIPHAS, KAIPHAS_DREH); kx = (x - KAIPHAS[0]) * Rk.c + (y - KAIPHAS[1]) * Rk.s; ky = -(x - KAIPHAS[0]) * Rk.s + (y - KAIPHAS[1]) * Rk.c
    frei = ~((kx > 18) & (kx < 46) & (np.abs(ky) < 10)) & (np.hypot(x - COENACULUM[0], y - COENACULUM[1]) > 21)     # Vorplatz am Tor des Kaiphas, Platz ums Obergemach
    for L in GASSEN: frei &= dist_linie(x, y, np.asarray(L, float)) > np.maximum(hx, hy) + 2.7
    x, y, hx, hy, dreh, h, ton, ober = [a_[frei] for a_ in (x, y, hx, hy, dreh, h, ton, ober)]; r2 = np.random.default_rng(301)
    # Gassen der Szenen k13 (Kaiphas -> Praetorium) und k16 (Praetorium -> Gennath-Tor), seit der 5. Runde im Modell: Haeuser, die darin stuenden, ruecken
    # INS naechste freie Nachbarhaus (etwas kleiner, also unsichtbar) – Zahl und Reihenfolge der Haeuser (HAUS, Lichter, Zufallsfolgen) bleiben.
    weg = np.zeros(len(x), bool); gr_ = np.maximum(hx, hy)
    for L, rand in gassen_szenen(): weg |= dist_linie(x, y, np.asarray(L, float)) <= gr_ + rand
    weg |= haus_im_weg(x, y, hx + 0.9, hy + 0.9, dreh)                                                   # Rueckmeldung 7: kein Haus (samt Stufen/Anbauten) ragt in eine Strasse oder Gasse
    x, y, hx, hy, dreh, h, ton = [a_.copy() for a_ in (x, y, hx, hy, dreh, h, ton)]; ja = np.where(~weg)[0]
    for i in np.where(weg)[0]:
        j = ja[int(np.argmin(np.hypot(x[ja] - x[i], y[ja] - y[i])))]; x[i], y[i], hx[i], hy[i], dreh[i], h[i], ton[i] = x[j], y[j], hx[j] - 0.06, hy[j] - 0.06, dreh[j], h[j] - 0.5, ton[j]
    z = hausblock(g, G, x, y, hx, hy, dreh, h, ton, r2, obergemach=0.38, tuer=1.0); hausdetails(g, G, x, y, hx, hy, dreh, h, z, ton, ober, r2)
    c, s = np.cos(dreh), np.sin(dreh)
    HAUS.update(x=x + c * (hx + 0.25), y=y + s * (hx + 0.25), z=z, dreh=dreh)
    haus_kaiphas(g, G); haus_obergemach(g, G); M2 = MARMOR * 0.93
    R3 = Rahmen(HANNAS, 0.1); zh = float(G.h(*HANNAS))
    for (a, b, c2, d2, hh) in ((-15, -13, 15, -6, 9.0), (-15, 6, 15, 13, 9.0), (-15, -6, -8, 6, 9.0), (8, -6, 15, 6, 6.5)): R3.kiste(g, a, b, zh - 8, c2, d2, zh + hh, M2)
    R3.kiste(g, -8, -6, zh - 8, 8, 6, zh + 0.3, PFLASTER)
    # Neustadt zwischen dem bisherigen Raster (bis y = 376) und dem Nordbogen der Zweiten Mauer: bis zur 4. Runde leer (Luecke des Rasters, kein Befund).
    # Annahme: dicht bebaut wie die uebrige Neustadt, einzelne Hoefe/Gaerten frei. Eigener Zufallsgenerator, NICHT in HAUS (Indizes bleiben).
    rN = np.random.default_rng(777); X, Y = np.meshgrid(np.arange(-480, -100, step), np.arange(376 + step, 510, step)); x = X.ravel(); y = Y.ravel(); n = len(x)
    x = x + rN.uniform(-2.2, 2.2, n); y = y + rN.uniform(-2.2, 2.2, n); ok = stadt_maske(x, y) & (dist_linie(x, y, MAUER2) > 11) & (dist_linie(x, y, TAL_MASKE) > 8) & (rN.random(n) > 0.10)
    for (cx, cy, hx_, hy_, a_) in TEICHE: ok &= np.hypot(x - cx, y - cy) > max(hx_, hy_) + 16
    x, y = x[ok], y[ok]; n = len(x); dreh = 0.25 * np.sin(x * 0.004 + 1.0) + 0.2 * np.sin(y * 0.005) + rN.normal(0, 0.05, n)
    hx = rN.uniform(3.2, 5.2, n); hy = rN.uniform(3.2, 5.2, n); h = rN.uniform(3.4, 7.5, n); idx = rN.choice(5, n, p=[0.44, 0.17, 0.15, 0.14, 0.10]); ton = (0.86 + 0.14 * rN.random(n))[:, None] * pu[idx] * (1 + rN.normal(0, 0.02, (n, 3)))
    k = ~haus_im_weg(x, y, hx + 0.9, hy + 0.9, dreh); x, y, hx, hy, dreh, h, ton = [v[k] for v in (x, y, hx, hy, dreh, h, ton)]; n = len(x)
    zN = hausblock(g, G, x, y, hx, hy, dreh, h, ton, rN, obergemach=0.38, tuer=1.0); hausdetails(g, G, x, y, hx, hy, dreh, h, zN, ton, np.zeros(n, bool), rN)
    # lockere Bebauung noerdlich ausserhalb der Mauer
    m = 300; x = _rng.uniform(-380, 260, m); y = _rng.uniform(300, 700, m)
    ok = ~inpoly(x, y, STADT) & (dist_linie(x, y, MAUER2) > 25) & ~inpoly(x, y, PLATT, 70.0)
    for (cx, cy, hx_, hy_, a_) in TEICHE: ok &= np.hypot(x - cx, y - cy) > max(hx_, hy_) + 16
    x, y = x[ok], y[ok]; m = len(x)
    hausblock(g, G, x, y, _rng.uniform(3.2, 5, m), _rng.uniform(3.2, 5, m), _rng.uniform(0, 1.5, m), _rng.uniform(3.2, 6, m), (np.array([0.76, 0.69, 0.56]) * (0.85 + 0.15 * _rng.random(m))[:, None]), _rng)

def baeume(g, G):
    """Oelbaeume am Oelberg und im Kidrontal, lockere Baeume um die Stadt, Garten bei Golgatha."""
    n = 7000; x = _rng.uniform(250, 1700, n); y = _rng.uniform(-900, 1100, n)
    f = np.sin(x * 0.011) * np.sin(y * 0.013 + 1.0) + _rng.normal(0, 0.5, n); ok = (f > -0.35) & ~inpoly(x, y, PLATT, 40.0)
    ok &= np.hypot(x - GETHSEMANE[0], y - GETHSEMANE[1]) > 52
    x, y = x[ok], y[ok]
    m = 2600; x2 = _rng.uniform(-1700, 1700, m); y2 = _rng.uniform(-1700, 1700, m)
    ok = ~inpoly(x2, y2, STADT, 25.0) & ~inpoly(x2, y2, PLATT, 60.0) & (_rng.random(m) < 0.7) & (np.hypot(x2 - GOLGATHA[0], y2 - GOLGATHA[1]) > 40)
    for L in (MAUER1_N, MAUER1_S, MAUER2): ok &= dist_linie(x2, y2, L) > 18
    q = 1500; x3 = _rng.uniform(-1100, -100, q); y3 = _rng.uniform(150, 1100, q); k3 = ~inpoly(x3, y3, STADT, 30.0) & (dist_linie(x3, y3, MAUER2) > 20) & (np.hypot(x3 - GOLGATHA[0], y3 - GOLGATHA[1]) > 45)   # Gaerten im Norden (Bell. 5.106-108)
    x2 = np.concatenate([x2, x3]); y2 = np.concatenate([y2, y3]); ok = np.concatenate([ok, k3])
    for (cx, cy, hx_, hy_, a_) in TEICHE: ok &= np.hypot(x2 - cx, y2 - cy) > max(hx_, hy_) + 14
    gx = GOLGATHA[0] + _rng.uniform(-75, -18, 40); gy = GOLGATHA[1] + _rng.uniform(-45, 45, 40)             # Garten westlich des Felsens
    x = np.concatenate([x, x2[ok], gx]); y = np.concatenate([y, y2[ok], gy]); n = len(x); z = G.h(x, y); r = _rng.uniform(2.2, 4.0, n)
    col = np.array([0.33, 0.40, 0.27])[None] * (0.8 + 0.4 * _rng.random(n))[:, None] + np.array([0.05, 0.05, 0.04])[None] * _rng.random(n)[:, None]
    nah = (np.hypot(x - GOLGATHA[0], y - GOLGATHA[1]) < 270) & (x < -440); weg = nah & gol_frei(x, y, pfad=3.5, garten=3.0); fern = ~nah & weg_frei(x, y, np.maximum(1.5, r * 1.1))   # kein Baum auf oder ueber einem Weg; um Golgatha: Oelbaeume statt Kugeln; nichts auf Pfaden, am Fels, im Feldgarten
    kugeln(g, x[fern], y[fern], (z + r * 0.9)[fern], (r * 1.1)[fern], (r * 0.75)[fern], col.astype(np.float32)[fern])
    kisten(g, x[fern], y[fern], 0.28, 0.28, 0.0, (z - 1)[fern], (z + r * 0.5)[fern], (0.22, 0.17, 0.12))
    k = nah & ~weg; oliven(g, G, x[k], y[k], r[k] * 0.9, np.random.default_rng(52))

def gethsemane(g, G, seed=9):
    """Gethsemane ('Oelpresse'): eingefriedeter Olivenhain am Fuss des Oelbergs jenseits des Kidron (Mk 14,32; Joh 18,1 'Garten', in den man
    hineingeht). Oelpresse in/vor einer Felsgrotte (Grotte: Oelgewinnung der spaeten Zeit des Zweiten Tempels, Corbo 1956), Ritualbad (Fund 2014).
    Genaue Lage und Groesse unbekannt – Umriss, Mauer, Baumzahl frei."""
    r = np.random.default_rng(seed); cx, cy = GETHSEMANE; fels = np.array([0.72, 0.67, 0.57]); R = Rahmen((cx, cy), 0.18)
    ecken = [R.P(a, b) for a, b in ((-34, -24), (34, -26), (36, 22), (-30, 26))]; tor = R.P(-32, 0)
    L1 = [R.P(-32, 4), ecken[3], ecken[2], ecken[1], ecken[0], R.P(-33, -4)]                              # Trockenmauer mit Luecke im Westen = Eingang
    mauer(g, G, L1, hoehe=1.5, dicke=0.8, col=fels * 0.9, einfach=True, schritt=3.0)
    for sg in (-4.6, 4.6): px, py = R.P(-32.5, sg); kisten(g, px, py, 0.6, 0.6, R.a, float(G.h(px, py)) - 1, float(G.h(px, py)) + 2.3, fels * 0.95)
    n = 46; ux = r.uniform(-29, 31, n * 3); uy = r.uniform(-21, 19, n * 3); keep = []                     # alte Oelbaeume in lockeren Reihen, Abstand >= 7 m
    for i in range(len(ux)):
        if (ux[i] > 12 and uy[i] > 4) or (ux[i] < -22 and abs(uy[i]) < 5): continue                       # Platz vor der Grotte und am Eingang frei
        if all((ux[i] - ux[j]) ** 2 + (uy[i] - uy[j]) ** 2 > 49 for j in keep): keep.append(i)
    ux, uy = ux[keep][:n], uy[keep][:n]; x, y = R.P(ux, uy); z = G.h(x, y); m = len(x); rad = r.uniform(3.0, 4.4, m)
    r.uniform(0, 3, m); r.uniform(0, 3, m); r.random(m)                                                   # Zufallsfolge wie bisher (k10 zaehlt mit)
    oliven(g, G, x, y, rad * 1.05, np.random.default_rng(seed + 100))                                     # alte Oelbaeume: knorriger, geteilter Stamm, mehrteilige Krone (5. Runde)
    gx, gy = R.P(26, 14); zg = float(G.h(gx, gy)); H = Rahmen((gx, gy), R.a)                              # Felsstufe mit Grottenoeffnung am Hang (Ostseite)
    H.kiste(g, 2, -9, zg - 3, 11, 8, zg + 4.5, fels); H.kiste(g, 4, -7, zg + 4.5, 11, 6, zg + 5.6, fels * 0.96); H.kiste(g, 1.8, -2.6, zg - 0.2, 2.0, 2.6, zg + 2.4, (0.06, 0.05, 0.05))
    px, py = H.P(-5, -1); zp = float(G.h(px, py))                                                         # Oelpresse: runde Wanne, aufrechter Mahlstein, Pressbalken mit Gewichten
    g.revolve([(2.0, zp - 0.3), (2.0, zp + 0.55), (1.6, zp + 0.55), (1.5, zp + 0.25)], 16, fels * 1.03, center=(px, py, 0), smooth=False); g.revolve([(1.5, zp + 0.25), (0.05, zp + 0.27)], 16, fels * 0.8, center=(px, py, 0), smooth=False)
    H2 = Rahmen((px, py), R.a + 0.5); H2.kiste(g, -0.2, 0.3, zp + 0.3, 0.2, 1.7, zp + 1.7, fels * 1.08); H2.kiste(g, -0.08, -1.9, zp + 1.0, 0.08, 1.9, zp + 1.16, HOLZ)
    qx, qy = H.P(-2, 5.5); zq = float(G.h(qx, qy)); H3 = Rahmen((qx, qy), R.a)
    H3.kiste(g, -0.15, -3.2, zq + 1.3, 0.15, 3.2, zq + 1.6, HOLZ); H3.kiste(g, -0.5, 2.4, zq - 0.3, 0.5, 3.4, zq + 1.3, fels); H3.kiste(g, -0.35, -3.3, zq + 0.2, 0.35, -2.7, zq + 1.3, fels * 0.9)
    for i in range(5): H3.kiste(g, -0.7, -1.2 + 0.0, zq - 0.3, 0.7, 0.2, zq + 0.12 * (i + 1), (0.50, 0.42, 0.28)) if i == 4 else None   # Stapel Pressmatten
    mx, my = R.P(22, -18); zm = float(G.h(mx, my)); M_ = Rahmen((mx, my), R.a)                             # Ritualbad: kleines Stufenbecken
    ring(M_, g, -2.6, -2.0, 2.6, 2.0, zm - 1, zm + 0.35, 0.5, fels * 0.95); M_.kiste(g, -2.1, -1.5, zm - 1, 2.1, 1.5, zm - 0.25, (0.20, 0.36, 0.42))
    for i in range(3): M_.kiste(g, -2.1 + 0.7 * i, -1.5, zm - 1, -1.4 + 0.7 * i, 1.5, zm + 0.2 - 0.25 * i, fels * 0.9)

def rausch(x, y, s, k=0):
    """Weiches Zufallsfeld 0..1 (Gitterweite s Meter), ohne Zufallsgenerator – fuer Bodenflecken."""
    u = np.asarray(x, float) / s; v = np.asarray(y, float) / s; i = np.floor(u); j = np.floor(v); fu = u - i; fv = v - j; fu = fu * fu * (3 - 2 * fu); fv = fv * fv * (3 - 2 * fv)
    h = lambda a_, b_: (np.sin(a_ * 127.1 + b_ * 311.7 + k * 74.7) * 43758.5453) % 1.0
    return (h(i, j) * (1 - fu) + h(i + 1, j) * fu) * (1 - fv) + (h(i, j + 1) * (1 - fu) + h(i + 1, j + 1) * fu) * fv

def _stufe(v, a, b): t = np.clip((np.asarray(v, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

GRAB_DREH = 0.3
GARTEN_L = [(4.3, 12.5), (4.3, 1.6), (4.3, -1.6), (4.3, -4.0), (7.5, -6.0), (7.5, -11.0), (21.0, -11.0), (30.0, -6.0), (33.0, 2.0), (32.0, 12.5)]   # Feldgarten vor dem Grab, oertlich (Rahmen des Grabs); Luecke (4.3, +-1.6) = Eingang
def gol_plan():
    """Golgatha, 5. Runde: Rahmen des Grabs, Trampelpfade (Weltkoordinaten), Umriss des Feldgartens. Alles frei angenommen (quellen/annahmen-modell.md)."""
    gx, gy = GOLGATHA; T2 = Rahmen((gx - 40, gy + 16), GRAB_DREH); P = lambda a_, b_: tuple(float(v) for v in T2.P(a_, b_))
    pfade = [np.array([(-492.0, -70.0), P(24, -34), P(19.5, -16.5), P(6, -15), P(3.2, -12.5), P(2.8, -6), P(2.0, -1.9)]),        # von der Strasse zum Grab (= Weg der Frauen in k20)
             np.array([(-499.5, 50.0), (-512.0, 53.0), (-524.0, 55.0), (-534.0, 57.0)]),                                         # von der Strasse zum Fels
             np.array([(-553.0, 63.0), P(28, -22), P(19.5, -16.5)]),                                                             # vom Fels zum Grab
             np.array([(gx - 66.0, gy + 86.0), (-580.0, 120.0), (-552.0, 100.0), (-547.0, 74.0)])]                               # von Norden (Standort der Frauen 'von ferne', k17)
    return T2, pfade, np.array([P(a_, b_) for a_, b_ in GARTEN_L])

def gol_lokal(x, y):
    gx, gy = GOLGATHA; dx = np.asarray(x, float) - (gx - 40); dy = np.asarray(y, float) - (gy + 16); c, s_ = math.cos(GRAB_DREH), math.sin(GRAB_DREH); return dx * c + dy * s_, -dx * s_ + dy * c

def gol_frei(x, y, pfad=3.0, fels=24.0, garten=1.5):
    """True, wo bei Golgatha NICHTS stehen darf: um den Fels (Figuren von k17), Strasse, Trampelpfade, Vorplatz und Fels des Grabs, Feldgarten."""
    T2, pfade, gar = gol_plan(); x = np.asarray(x, float); y = np.asarray(y, float); lx, ly = gol_lokal(x, y)
    zu = (np.hypot(x - GOLGATHA[0], y - GOLGATHA[1]) < fels) | (dist_linie(x, y, np.asarray(WEGE[4], float)) < 6.5) | ((lx > -18) & (lx < 7.5) & (np.abs(ly) < 18)) | inpoly(x, y, gar, garten)
    for L in pfade: zu |= dist_linie(x, y, L) < pfad
    return zu

def golgatha_boden(m, c, steil):
    """Bodenfarbe im feinen Fenster um Golgatha: Flecken aus Gras, trockenem Gras, Erde und Geroell, getretene Erde um den Fels, Trampelpfade,
    staubige Raender der Strasse, Gartenerde mit Beetreihen. m: Mitten der Vierecke, c: Farbe des groben Netzes (am Fensterrand bleibt sie)."""
    x, y = m[:, 0], m[:, 1]; T2, pfade, gar = gol_plan(); lx, ly = gol_lokal(x, y); u = x + 4.0 * np.sin(y * 0.19) + 1.5 * np.sin(y * 0.53 + 1.0); v = y + 4.0 * np.sin(x * 0.17 + 2.0) + 1.5 * np.sin(x * 0.61)   # verzogen: keine Kaestchen
    n1 = rausch(u, v, 9.0, 1) * 0.55 + rausch(u, v, 3.7, 2) * 0.3 + rausch(x, y, 1.3, 6) * 0.15; n2 = rausch(u, v, 17.0, 3); n3 = rausch(u * 0.9 + v * 0.44, v * 0.9 - u * 0.44, 1.7, 4) * 0.65 + rausch(u * 0.8 - v * 0.6, v * 0.8 + u * 0.6, 0.9, 7) * 0.35; n4 = rausch(u, v, 31.0, 5)
    gras = np.array([0.41, 0.47, 0.25]); trocken = np.array([0.63, 0.59, 0.38]); erde = np.array([0.63, 0.55, 0.42]); geroell = np.array([0.72, 0.68, 0.59]); pfad = np.array([0.78, 0.73, 0.62])
    mix = lambda c_, ziel, w_: c_ * (1 - w_[:, None]) + ziel[None] * w_[:, None]
    d = np.repeat(trocken[None], len(x), 0); d = mix(d, gras, _stufe(n1 + 0.3 * (n4 - 0.5), 0.36, 0.64) * 0.85); d = mix(d, erde, _stufe(n2, 0.5, 0.8) * 0.7)
    d = mix(d, geroell, _stufe(n3, 0.62, 0.80) * 0.45 * _stufe(n2, 0.35, 0.6)); d = mix(d, geroell * 0.95, np.clip(steil, 0, 1) * (0.25 + 0.4 * _stufe(n1, 0.3, 0.7)))
    dr = np.hypot(x - GOLGATHA[0], y - GOLGATHA[1]) * (1 + 0.35 * (n1 - 0.5)); d = mix(d, pfad * 0.97, (1 - _stufe(dr, 13.0, 25.0)) * 0.85)                  # um den Fels: festgetreten
    d = mix(d, pfad * 0.95, (1 - _stufe(dist_linie(x, y, band_mitte(WEGE[4])) + 2.0 * (n1 - 0.5), 2.4, 6.0)) * 0.8)                                       # Strassenrand
    d = mix(d, pfad * 0.97, ((lx > -0.5) & (lx < 4.6 + 1.5 * n1) & (np.abs(ly) < 4.5 + 2.0 * n1)) * 0.85)                                                # Vorplatz des Grabs
    dp = np.full(x.shape, 1e9)
    for L in pfade: dp = np.minimum(dp, dist_linie(x, y, L))
    ing = inpoly(x, y, gar); reihe = 0.5 + 0.5 * np.sin((lx - 9.0) / 3.0 * 2 * math.pi + math.pi / 2)
    d = np.where(ing[:, None], np.array([0.53, 0.45, 0.33])[None] * (0.9 + 0.16 * reihe * ((lx > 7.4) & (lx < 30.5)))[:, None], d)                        # Gartenerde
    d = mix(d, pfad, (1 - _stufe(dp + 0.9 * (n1 - 0.5), 0.55, 1.35)) * 0.92)                                                                              # Trampelpfade
    d = d * (0.955 + 0.09 * n3)[:, None]
    wr = _stufe(np.minimum(x - FEIN[0], FEIN[2] - x), 0.0, 32.0) * _stufe(np.minimum(y - FEIN[1], FEIN[3] - y), 0.0, 32.0); d = d * 0.82 + c * 0.18      # weich in das Umland auslaufen (kein helles Rechteck aus der Ferne)
    return c * (1 - wr[:, None]) + d * wr[:, None]

def oliven(g, G, x, y, rad, r, hell=1.0, z=None):
    """Alte Oelbaeume: kurzer, knorriger, geteilter Stamm (versetzte, gedrehte Bloecke und zwei Aeste), breite Krone aus fuenf flachen Ballen in
    silbrigem Olivgruen. x, y: Standorte, rad: Kronenradius (2,2-4,4 m), r: eigener Zufallsgenerator."""
    x = np.atleast_1d(np.asarray(x, float)); y = np.atleast_1d(np.asarray(y, float)); n = len(x)
    if n == 0: return g
    rad = np.broadcast_to(np.asarray(rad, float), (n,)); z = G.h(x, y) if z is None else z; s = rad / 3.3; a0 = r.uniform(0, 6.28, n)
    st = np.array([0.33, 0.27, 0.21]); cs = (st[None] * r.uniform(0.85, 1.12, n)[:, None]).astype(np.float32)
    kisten(g, x, y, 0.36 * s, 0.29 * s, a0, z - 1.0, z + 0.95 * s, cs); kisten(g, x + 0.14 * s * np.cos(a0), y + 0.14 * s * np.sin(a0), 0.27 * s, 0.24 * s, a0 + 0.7, z + 0.8 * s, z + 1.75 * s, cs * 1.05)
    kisten(g, x - 0.22 * s * np.cos(a0 + 1.2), y - 0.22 * s * np.sin(a0 + 1.2), 0.20 * s, 0.17 * s, a0 + 0.3, z - 0.3, z + 0.55 * s, cs * 0.92)                      # Wurzelanlauf
    for k_, (da, ab) in enumerate(((0.4, 0.55), (2.6, 0.5), (4.5, 0.45))):                                                                                 # Aeste zur Krone
        kisten(g, x + ab * s * np.cos(a0 + da), y + ab * s * np.sin(a0 + da), 0.15 * s, 0.13 * s, a0 + da, z + 1.45 * s, z + 2.5 * s, cs * 0.97)
    gr = np.array([0.42, 0.47, 0.33]) * hell; col = (gr[None] * (0.84 + 0.26 * r.random(n))[:, None] + np.array([0.03, 0.03, 0.05])[None] * r.random(n)[:, None]).astype(np.float32)
    kugeln(g, x, y, z + 3.05 * s, rad * 0.62, rad * 0.36, col * 1.06)
    for k_ in range(4):
        da = a0 + k_ * 1.571 + r.uniform(-0.4, 0.4, n); ab = rad * r.uniform(0.42, 0.6, n); rr = rad * r.uniform(0.44, 0.6, n)
        kugeln(g, x + ab * np.cos(da), y + ab * np.sin(da), z + (2.35 + 0.5 * r.random(n)) * s, rr, rr * 0.58, col * (0.9 + 0.05 * k_), seg=7, ringe=4)
    return g

def trockenmauer(g, G, L, hoehe=0.9, dicke=0.55, r=None, col=(0.70, 0.66, 0.57), lagen=3):
    """Trockenmauer aus einzelnen Feldsteinen entlang des Linienzugs L (Weltkoordinaten): 'lagen' Lagen versetzter, leicht verdrehter Steine,
    Oberkante hoehe ueber dem Gelaende AN JEDEM STEIN (folgt dem Hang, keine langen Waende)."""
    r = np.random.default_rng(5) if r is None else r; L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); su = np.concatenate([[0], np.cumsum(seg)]); col = np.asarray(col, float)
    if su[-1] < 0.5: return g
    ch = hoehe / lagen
    for k in range(lagen):
        ln = r.uniform(0.38, 0.78, int(su[-1] / 0.38) + 4); u = np.cumsum(ln) - ln / 2 - r.uniform(0, 0.4); m = (u > 0.15) & (u < su[-1] - 0.15); u, ln = u[m], ln[m]; n = len(u)
        i = np.clip(np.searchsorted(su, u) - 1, 0, len(seg) - 1); t = (u - su[i]) / seg[i]; px = L[i, 0] + (L[i + 1, 0] - L[i, 0]) * t; py = L[i, 1] + (L[i + 1, 1] - L[i, 1]) * t
        w = np.arctan2(L[i + 1, 1] - L[i, 1], L[i + 1, 0] - L[i, 0]) + r.normal(0, 0.09, n); px = px + r.normal(0, 0.035, n); py = py + r.normal(0, 0.035, n); z = G.h(px, py)
        c = (col[None] * r.uniform(0.82, 1.1, n)[:, None] * (1 + r.normal(0, 0.02, (n, 3)))).astype(np.float32)
        kisten(g, px, py, ln * 0.47, dicke / 2 * r.uniform(0.78, 1.06, n), w, z + k * ch - (0.5 if k == 0 else 0.02), z + (k + 1) * ch + r.uniform(-0.05, 0.05, n) * (1.0 if k < lagen - 1 else 1.6), c)
    return g

def felsen(g, cx, cy, hx, hy, ang, z0, z1, col, fase=None, kipp=1.0, seed=0):
    """Felsbloecke statt glatter Quader (6. Runde): wie kisten(), aber mit gebrochener (abgefaster, ungleicher) Oberkante, leicht verzogenem
    Grundriss, schwach gekippter Oberflaeche und Farbwechsel je Flaeche und Block (waermer/grauer, Oberseite heller). Die Oberkante bleibt
    bei z1 (nie hoeher; mit kipp=0 genau eben – fuer Bloecke, auf denen etwas steht). fase = Breite der Bruchkante (Vorgabe aus der Groesse).
    Eigener Zufall aus seed und Anzahl: die Zufallsfolgen der Aufrufer bleiben unveraendert."""
    cx, cy, hx, hy, ang, z0, z1 = [np.atleast_1d(np.asarray(a, float)) for a in (cx, cy, hx, hy, ang, z0, z1)]
    n = max(len(a) for a in (cx, cy, hx, hy, ang, z0, z1))
    if len(cx) == 0: return g
    cx, cy, hx, hy, ang, z0, z1 = [np.broadcast_to(a, (n,)) for a in (cx, cy, hx, hy, ang, z0, z1)]; r = np.random.default_rng(900 + 17 * seed + n)
    col = np.broadcast_to(np.asarray(col, np.float32), (n, 3)); f = np.clip(0.24 * np.minimum(hx, hy), 0.05, 0.42) if fase is None else np.broadcast_to(np.asarray(fase, float), (n,))
    f = np.minimum(f, 0.6 * np.maximum(z1 - z0, 0.05)); c, s_ = np.cos(ang), np.sin(ang); E = np.array([[-1, -1], [1, -1], [1, 1], [-1, 1]], float)
    j0 = r.uniform(0.90, 1.06, (n, 4, 2)); ein = r.uniform(0.55, 1.5, (n, 4)); ab = r.uniform(0.5, 1.3, (n, 4)); dz = r.uniform(0.0, 0.35, (n, 4)) * kipp
    def ring(lx, ly, z): return np.stack([cx[:, None] + lx * c[:, None] - ly * s_[:, None], cy[:, None] + lx * s_[:, None] + ly * c[:, None], z], 2)
    lx0 = E[None, :, 0] * hx[:, None] * j0[:, :, 0]; ly0 = E[None, :, 1] * hy[:, None] * j0[:, :, 1]
    B = ring(lx0, ly0, np.repeat(z0[:, None], 4, 1)); Mi = ring(lx0, ly0, z1[:, None] - f[:, None] * ab)
    lx1 = lx0 - E[None, :, 0] * f[:, None] * ein; ly1 = ly0 - E[None, :, 1] * f[:, None] * ein; T = ring(lx1, ly1, z1[:, None] - f[:, None] * dz)
    k = np.arange(4); k1 = (k + 1) % 4; ton = r.uniform(-1, 1, n)[:, None] * np.array([0.035, 0.0, -0.045])[None]; cb = np.clip(col * (1 + ton), 0, 1)
    fs = r.uniform(0.86, 1.0, (n, 4)); ff = r.uniform(0.93, 1.04, (n, 4))
    g.quads(np.stack([B[:, k], B[:, k1], Mi[:, k1], Mi[:, k]], 2).reshape(-1, 4, 3), (cb[:, None] * fs[:, :, None]).reshape(-1, 3))
    g.quads(np.stack([Mi[:, k], Mi[:, k1], T[:, k1], T[:, k]], 2).reshape(-1, 4, 3), (cb[:, None] * ff[:, :, None]).reshape(-1, 3))
    g.quads(T.reshape(-1, 4, 3), np.clip(cb * r.uniform(1.0, 1.07, n)[:, None] + np.array([0.012, 0.008, 0.0])[None], 0, 1)); return g

def golgatha(g, G):
    """Aufgegebener Steinbruch vor der Zweiten Mauer, als Garten genutzt; stehengelassener Felssporn (sichtbarer Rest 7 x 3 m, 4,8 m hoch;
    Kuppe 761 m); Felsgrab rund 43 m west-nordwestlich (Lage nach der Grabeskirche). Hier: Felssporn und Felsbank des Grabs.
    Bruchkanten, Geroell, Garten, Baeume: golgatha_garten(). Bodenfarben und Pfade: golgatha_boden()."""
    x, y = GOLGATHA; fels = np.array([0.72, 0.67, 0.57]); zf = float(G.h(x, y)); zt = max(761.0 - Z0, zf + 4.8)
    R = Rahmen((x, y), 0.35)
    for (ax_, ay_, az_, bx_, by_, bz_, fc_, fa_) in ((-5.5, -3.2, zf - 3, 5.5, 3.2, zt - 1.6, 1.0, 0.30), (-4.2, -2.2, zt - 1.6, 3.6, 2.4, zt - 0.5, 0.97, 0.22), (-2.6, -1.5, zt - 0.5, 2.6, 1.5, zt, 1.02, 0.10)):   # Stufen wie bisher (Hoehen/Flaechen fuer die Kreuze), Kanten gebrochen
        qx_, qy_ = R.P((ax_ + bx_) / 2, (ay_ + by_) / 2); felsen(g, qx_, qy_, (bx_ - ax_) / 2, (by_ - ay_) / 2, R.a, az_, bz_, fels * fc_, fase=fa_, kipp=0.0, seed=1)
    rf = np.random.default_rng(41); m_ = 70; wa = rf.uniform(0, 6.28, m_); wd = rf.uniform(1.5, 10.5, m_)                                # gebrochener Fels statt Stufenblock: Bloecke, die nach aussen abfallen
    fx, fy = R.P(wd * np.cos(wa) * 1.25, wd * np.sin(wa) * 0.8); fz = zf + (zt - zf) * np.clip(1.08 - wd / 9.5, 0.06, 0.97) * rf.uniform(0.8, 1.0, m_)
    felsen(g, fx, fy, rf.uniform(0.9, 2.4, m_), rf.uniform(0.7, 1.8, m_), rf.uniform(0, 3.14, m_), zf - 3, fz, (fels[None] * rf.uniform(0.88, 1.06, m_)[:, None]).astype(np.float32), seed=2)
    tx, ty = x - 40, y + 16; zg = float(G.h(tx, ty)); T2 = Rahmen((tx, ty), GRAB_DREH); rt = np.random.default_rng(43)                    # Grab: in die Felsbank gehauene Front mit niedriger Oeffnung
    T2.kiste(g, -9, -3.3, zg - 3, 0, 3.3, zg + 3.3, fels * 0.98); T2.kiste(g, -9, -6, zg - 3, -0.5, 6, zg + 3.0, fels * 0.95); T2.kiste(g, 0, -0.55, zg, 0.2, 0.55, zg + 1.25, (0.06, 0.05, 0.05))
    for (y0_, y1_, x1_, h_) in ((-6.2, -4.6, -0.2, 2.5), (-4.8, -3.3, 0.22, 3.0), (3.3, 4.7, 0.18, 2.7), (4.5, 6.3, -0.25, 3.2), (-2.4, 0.6, -0.9, 3.9), (0.4, 3.1, -1.6, 4.3), (-3.2, -1.9, -1.4, 3.6)):   # gebrochene Wand seitlich und ueber der glatten Front
        T2.kiste(g, -6, y0_, zg - 3, x1_, y1_, zg + h_, fels * (0.93 + 0.012 * h_))
    T2.kiste(g, 0, -1.05, zg + 1.46, 0.16, 1.05, zg + 1.9, fels * 0.90); T2.kiste(g, 0, -1.05, zg - 0.3, 0.12, -0.6, zg + 1.46, fels * 0.92); T2.kiste(g, 0, 0.6, zg - 0.3, 0.12, 1.05, zg + 1.46, fels * 0.92)   # gehauener Rahmen
    def bloecke(lx, ly, hx, hy, top, dreh=0.25):
        n = len(lx); px, py = T2.P(lx, ly); zb = G.h(px, py)
        felsen(g, px, py, hx, hy, T2.a + rt.normal(0, dreh, n), np.minimum(zb, zg) - 3.0, top, (fels[None] * rt.uniform(0.88, 1.05, n)[:, None]).astype(np.float32), seed=3)
    n = 16; hx = rt.uniform(0.8, 2.0, n); bloecke(np.minimum(rt.uniform(-8.0, -2.6, n), -2.0 - hx * 1.15), rt.uniform(-5.0, 5.0, n), hx, rt.uniform(0.7, 1.6, n), zg + 3.0 + rt.uniform(0.2, 1.5, n))   # auf der Bank
    for sg in (-1, 1):                                                                                                                   # die Felsbank laeuft seitlich aus
        n = 12; ay = rt.uniform(0, 12, n); hx = rt.uniform(1.6, 3.0, n); lx = np.minimum(rt.uniform(-6.5, -2.0, n), 0.1 - hx * 1.2 - 0.12 * ay)
        bloecke(lx, sg * (6.0 + ay), hx, rt.uniform(1.2, 2.4, n), np.maximum(G.h(*T2.P(lx, sg * (6.0 + ay))), zg) + 3.3 * np.clip(1.02 - ay / 12.5, 0.12, 1) * rt.uniform(0.75, 1.0, n))
    n = 22; lx = rt.uniform(-17.5, -8.0, n); ly = rt.uniform(-14, 14, n)                                                                  # Ruecken: faellt nach hinten ab
    bloecke(lx, ly, rt.uniform(1.4, 2.8, n), rt.uniform(1.2, 2.4, n), np.maximum(G.h(*T2.P(lx, ly)), zg) + 3.4 * np.clip(1.0 - (-lx - 8.0) / 9.0, 0.08, 1) * rt.uniform(0.6, 1.0, n), 0.6)

def golgatha_garten(g, G, seed=47):
    """Golgatha, Landschaft: gebrochene Felskanten an den Stufen des alten Steinbruchs, Geroell, Feldgarten mit Trockenmauer, Beetreihen und
    Oelbaeumen vor dem Grab, Randsteine der Strasse, Buesche. Alles frei angenommen; nichts steht auf Wegen, Pfaden oder um den Fels (gol_frei)."""
    r = np.random.default_rng(seed); gx, gy = GOLGATHA; fels = np.array([0.72, 0.67, 0.57]); T2, pfade, gar = gol_plan()
    # 1) Bruchkanten: an den oberen Kanten der Gelaendestufen sitzen gebrochene Bloecke – Oberkante knapp ueber dem Boden, nie schwebend
    xs = np.arange(FEIN[0] - 30, FEIN[2] + 12, 3.0); ys = np.arange(FEIN[1] - 20, FEIN[3] + 30, 3.0); X, Y = np.meshgrid(xs, ys); x = X.ravel() + r.uniform(-1.2, 1.2, X.size); y = Y.ravel() + r.uniform(-1.2, 1.2, X.size)
    e = 4.0; z = G.h(x, y); zx0, zx1, zy0, zy1 = G.h(x - e, y), G.h(x + e, y), G.h(x, y - e), G.h(x, y + e); lap = (zx0 + zx1 + zy0 + zy1) / 4 - z; ang = np.arctan2(zy1 - zy0, zx1 - zx0); nei = np.hypot(zx1 - zx0, zy1 - zy0) / (2 * e)
    aussen = ~inpoly(x, y, STADT, 14.0) & ~gol_frei(x, y) & (np.hypot(x - gx, y - gy) < 135)
    k = aussen & (lap < -0.24) & (r.random(len(x)) < 0.42); n = int(k.sum()); hx = r.uniform(0.9, 1.9, n); hy = r.uniform(1.3, 2.7, n)
    wk_ = ang[k] + r.normal(0, 0.22, n); ob_ = r.uniform(0.05, 0.5, n); cf_ = (fels[None] * r.uniform(0.86, 1.06, n)[:, None]).astype(np.float32)
    b_ = (ob_ > 0.20) & (lap[k] < -0.30)                                                                # 6. Runde: nur an deutlichen Stufen, kleiner und hoeher aus dem Boden: keine losen Platten mehr
    felsen(g, x[k][b_], y[k][b_], hx[b_] * 0.72, hy[b_] * 0.66, wk_[b_], z[k][b_] - 4.0, z[k][b_] + ob_[b_] + 0.15, cf_[b_], seed=4)
    k = aussen & (nei > 0.27) & (lap > -0.12) & (r.random(len(x)) < 0.0); n = int(k.sum()); hx = r.uniform(0.6, 1.3, n); hy = r.uniform(0.8, 1.9, n)     # einzelne Baenke im Hang
    kisten(g, x[k], y[k], hx, hy, ang[k] + r.normal(0, 0.3, n), z[k] - 3.0, z[k] + nei[k] * hx * 0.9 + r.uniform(0.1, 0.4, n), (fels[None] * r.uniform(0.84, 1.02, n)[:, None]).astype(np.float32))
    # 2) Geroell in Gruppen (klein: stoert keine Figur)
    m = 70; cx = r.uniform(FEIN[0] - 10, FEIN[2], m); cy = r.uniform(FEIN[1] - 10, FEIN[3] + 10, m); q = r.integers(4, 10, m); x = np.repeat(cx, q) + r.normal(0, 1.5, q.sum()); y = np.repeat(cy, q) + r.normal(0, 1.5, q.sum())
    k = ~gol_frei(x, y, pfad=1.6, fels=15.0, garten=0.8) & ~inpoly(x, y, STADT, 6.0); x, y = x[k], y[k]; n = len(x); z = G.h(x, y); gr_ = r.uniform(0.12, 0.36, n)
    felsen(g, x, y, gr_, gr_ * r.uniform(0.6, 1.0, n), r.uniform(0, 3.14, n), z - 0.6, z + gr_ * r.uniform(0.6, 1.1, n), (fels[None] * r.uniform(0.86, 1.08, n)[:, None]).astype(np.float32), seed=5)
    # 3) Feldgarten: Trockenmauer (West = niedrige Sitzmauer gegenueber dem Grab, Luecke = Eingang), Beetreihen, junge Pflanzen
    trockenmauer(g, G, gar[:2], hoehe=0.47, dicke=0.6, r=r, lagen=2); trockenmauer(g, G, gar[2:4], hoehe=0.47, dicke=0.6, r=r, lagen=2)
    trockenmauer(g, G, np.concatenate([gar[3:], gar[:1]]), hoehe=0.85, dicke=0.6, r=r, lagen=3)
    for (a_, b_) in ((4.3, 1.6), (4.3, -1.6)): px, py = T2.P(a_, b_); kisten(g, px, py, 0.36, 0.33, T2.a + 0.1, float(G.h(px, py)) - 0.5, float(G.h(px, py)) + 0.72, fels * 0.9)        # Torsteine
    lx = np.arange(9.0, 30.5, 3.0); ly = np.arange(-9.2, 11.4, 0.8); LX, LY = np.meshgrid(lx, ly); LX = LX.ravel(); LY = LY.ravel(); px, py = T2.P(LX, LY)
    k = inpoly(px, py, gar, -1.4); px, py = px[k], py[k]; z = G.h(px, py)
    kisten(g, px, py, 0.55, 0.42, T2.a, z - 0.3, z + 0.13, (0.45, 0.37, 0.27))                                                             # Beetdamm (folgt dem Boden in 0,8-m-Stuecken)
    n = len(px); pr = r.uniform(0.16, 0.30, n); kp = r.random(n) < 0.86; gp = (np.array([0.36, 0.50, 0.22])[None] * r.uniform(0.8, 1.2, n)[:, None]).astype(np.float32)
    kugeln(g, (px + r.normal(0, 0.1, n))[kp], (py + r.normal(0, 0.1, n))[kp], (z + 0.13 + pr * 0.6)[kp], pr[kp], (pr * 0.8)[kp], gp[kp], seg=5, ringe=3)
    ox, oy = T2.P(np.array([24.0, 28.5, 30.8, 29.5, 23.5]), np.array([10.6, 9.6, 3.0, -4.2, -8.8]))       # Oelbaeume am OSTRAND des Gartens (vor dem Grab bleibt der Blick frei: Kameras von k19/k20)
    oliven(g, G, ox, oy, r.uniform(2.3, 3.2, len(ox)), r)
    # 4) Strasse an der Mauer: Randsteine beidseits, locker gesetzt
    Pm = band_mitte(WEGE[4]); d = np.gradient(Pm, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); kk = np.arange(len(Pm)); kf = np.arange(0, len(Pm) - 1, 0.22)
    qx = np.interp(kf, kk, Pm[:, 0]); qy = np.interp(kf, kk, Pm[:, 1]); nx = np.interp(kf, kk, -d[:, 1]); ny = np.interp(kf, kk, d[:, 0]); sg = np.where(r.random(len(kf)) < 0.5, -1.0, 1.0) * r.uniform(2.75, 3.25, len(kf))
    x = qx + nx * sg; y = qy + ny * sg; k = (y > FEIN[1] - 100) & (y < FEIN[3] + 60) & (r.random(len(x)) < 0.8); x, y = x[k], y[k]; n = len(x); z = G.h(x, y); gr_ = r.uniform(0.16, 0.34, n)
    kisten(g, x, y, gr_ * 1.4, gr_, np.arctan2(ny[k], nx[k]) + 1.57 + r.normal(0, 0.2, n), z - 0.5, z + gr_ * r.uniform(0.7, 1.2, n) + WEG_HUB, (fels[None] * r.uniform(0.9, 1.1, n)[:, None]).astype(np.float32))
    # 5) Buesche und Grasbueschel
    m = 260; x = r.uniform(FEIN[0], FEIN[2], m); y = r.uniform(FEIN[1], FEIN[3], m); k = ~gol_frei(x, y, pfad=2.2, fels=20.0) & (rausch(x, y, 7.0, 1) * 0.6 + rausch(x, y, 2.3, 2) * 0.4 > 0.47); x, y = x[k], y[k]; n = len(x)
    br = r.uniform(0.35, 0.95, n); cb = (np.array([0.33, 0.41, 0.22])[None] * r.uniform(0.8, 1.25, n)[:, None] + np.array([0.08, 0.06, 0.0])[None] * r.random(n)[:, None]).astype(np.float32)
    kugeln(g, x, y, G.h(x, y) + br * 0.45, br, br * 0.62, cb, seg=6, ringe=3)

def ophel(g, G, seed=33):
    """Platz vor den Hulda-Toren: Pflaster, Ritualbaeder zwischen den Treppen (Befund), Bauten an der Mauer und Brunnen (angenommen).
    Gibt Orte fuer stehende Pilger zurueck (Treppen und Platz)."""
    r = np.random.default_rng(seed); R, L = kante(SW, SO); Z = OPHEL
    u = np.arange(12, 232, 3.0); v = np.arange(-62, -2, 3.0); U, V = np.meshgrid(u, v); U, V = U.ravel(), V.ravel()
    k = ~(((U > 69) & (U < 136) | (U > 193.5) & (U < 211.5)) & (V > -32)); cx, cy = R.P(U[k], V[k])
    kisten(g, cx, cy, 1.5, 1.5, R.a, Z - 6, Z + 0.04, (PFLASTER[None] * (0.95 + 0.06 * r.random(k.sum()))[:, None]).astype(np.float32))       # fugenlos (durch Fugen schien das dunkle Gelaende: Flimmern)
    R.kiste(g, 232, -64, -40, 234, -2, Z + 1.0, STEIN); R.kiste(g, 10, -64, -40, 234, -62, Z + 0.5, STEIN)                 # Stuetzmauer im Osten und Sueden
    wasser = np.array([0.20, 0.36, 0.42])
    for i, (bx, by) in enumerate(((146, -10), (160, -10), (174, -10), (146, -24), (160, -24), (174, -24), (186, -17))):    # Ritualbaeder: Becken mit Stufen, niedrige Einfassung
        ring(R, g, bx - 3.4, by - 2.9, bx + 3.4, by + 2.9, Z, Z + 0.9, 0.45, STEIN * 1.02); R.kiste(g, bx - 2.9, by - 2.4, Z - 2, bx + 2.9, by + 2.4, Z - 0.5, wasser)
        for q in range(3): R.kiste(g, bx - 2.9, by + 2.4 - 0.6 * (q + 1), Z - 2, bx - 0.4, by + 2.4 - 0.6 * q, Z - 0.1 - 0.15 * q, STEIN * 0.97)
    for x0 in np.arange(14, 66, 6.5):                                                                                      # Bauten an der Mauer westlich der Treppe (Laeden/Kammern)
        R.kiste(g, x0, -7.0, Z, x0 + 6.0, -0.4, Z + 3.6 + 0.4 * r.random(), STEIN * (0.98 + 0.05 * r.random())); R.kiste(g, x0 + 1.9, -7.12, Z, x0 + 4.1, -7.0, Z + 2.4, (0.13, 0.10, 0.08))
        R.kiste(g, x0 - 0.2, -9.6, Z + 2.7, x0 + 6.2, -7.0, Z + 2.8, (0.74, 0.66, 0.50))                                    # Sonnensegel
    n = 2600; px = r.uniform(14, 230, n); py = r.uniform(-60, -3, n)                                                        # Pilger: auf den Treppen dicht, auf dem Platz locker
    tr = (((px > 71) & (px < 134)) | ((px > 195.5) & (px < 209.5))) & (py > -31)
    ok = tr | ((py < -32) & (r.random(n) < 0.55)) | ((py > -31) & ~((px > 69) & (px < 136)) & ~((px > 193.5) & (px < 211.5)) & (px < 140) & (py < -10) & (r.random(n) < 0.5))
    px, py = px[ok], py[ok]; tr = tr[ok]; pz = np.where(tr, HOF - 13 - 6.5 * np.clip(np.ceil((-py - 4.0) / 0.9), 0, 30) / 30, Z + 0.04)
    wx, wy = R.P(px, py); return wx, wy, pz

def markt(g, seed=21):
    """Markt im Tempel: Wechslertische, Taubenkaefige, Schafpferche, Rinder – vor und in der Koenigshalle (meistvertretene Lage;
    Rinder und Schafe nennt nur Johannes 2,14). Form von Tischen und Kaefigen ist nicht ueberliefert."""
    r = np.random.default_rng(seed); R, L = kante(SW, SO); Z = HOF + 0.03
    xs = np.arange(34, L - 34, 4.4)
    for yy, col in ((40.5, HOLZ), (44.5, HOLZ * 1.1)):                                                 # zwei Reihen Tische vor den Saeulen
        k = r.random(len(xs)) < 0.7; cx, cy = R.P(xs[k], np.full(k.sum(), yy)); n = len(cx)
        kisten(g, cx, cy, 0.95, 0.42, R.a, Z + 0.72, Z + 0.80, (col[None] * (0.9 + 0.2 * r.random(n))[:, None]).astype(np.float32)); kisten(g, cx, cy, 0.8, 0.3, R.a, Z, Z + 0.72, HOLZ * 0.7)
        kk = r.random(n) < 0.55; kisten(g, cx[kk], cy[kk], 0.22, 0.16, R.a, Z + 0.80, Z + 0.86, (0.78, 0.74, 0.62))   # Muenzen (hell)
        kisten(g, cx, cy, 1.5, 1.3, R.a, Z + 2.5, Z + 2.58, (np.array([[0.80, 0.74, 0.60], [0.66, 0.50, 0.38], [0.72, 0.68, 0.60]])[r.integers(0, 3, n)]).astype(np.float32))   # Sonnensegel
        for dx, dy in ((-1.4, -1.2), (1.4, -1.2), (-1.4, 1.2), (1.4, 1.2)):
            px, py = R.P(xs[k] + dx, np.full(k.sum(), yy) + dy); kisten(g, px, py, 0.05, 0.05, R.a, Z, Z + 2.5, HOLZ * 0.8)
    for x0 in np.arange(40, L - 50, 31.0):                                                             # Taubenkaefige gestapelt
        ux = x0 + r.uniform(0, 3, 9); uy = 49.5 + r.uniform(0, 1.6, 9); cx, cy = R.P(ux, uy); st = r.integers(1, 4, 9)
        for lv in range(3):
            m = st > lv; kisten(g, cx[m], cy[m], 0.32, 0.26, R.a, Z + 0.42 * lv, Z + 0.40 + 0.42 * lv, HOLZ * 1.25); kisten(g, cx[m], cy[m], 0.13, 0.10, R.a + 0.4, Z + 0.42 * lv + 0.40, Z + 0.40 + 0.42 * lv + 0.012, (0.90, 0.90, 0.88))
    pf = []
    for x0 in np.arange(52, L - 60, 31.0):                                                             # Pferche mit Schafen, daneben einzelne Rinder
        a0, b0, a1, b1 = x0, 53.0, x0 + 9.0, 60.0; pf.append((a0, b0, a1, b1))
        for (p, q, u, v) in ((a0, b0, a1, b0 + 0.12), (a0, b1 - 0.12, a1, b1), (a0, b0, a0 + 0.12, b1), (a1 - 0.12, b0, a1, b1)): R.kiste(g, p, q, Z + 0.55, u, v, Z + 0.95, HOLZ)
        m = 14; ux = r.uniform(a0 + 0.8, a1 - 0.8, m); uy = r.uniform(b0 + 0.8, b1 - 0.8, m); cx, cy = R.P(ux, uy)
        tiere(g, cx, cy, Z, ux * 7.0, 1.0, (np.array([0.86, 0.83, 0.76])[None] * (0.85 + 0.2 * r.random(m))[:, None]).astype(np.float32), kopf=(0.28, 0.24, 0.20))   # Schafe
        ox, oy = R.P(np.array([x0 + 12.0, x0 + 14.6]), np.array([56.0, 57.5])); tiere(g, ox, oy, Z, R.a + r.uniform(-0.4, 0.4, 2), 1.9, np.array([[0.40, 0.27, 0.18], [0.52, 0.40, 0.28]], np.float32), kopf=(0.30, 0.20, 0.14))   # Rinder
        for (qx, qy) in zip(ox, oy): kisten(g, qx + 1.5 * math.cos(R.a), qy + 1.5 * math.sin(R.a), 0.06, 0.06, 0.0, Z, Z + 1.1, HOLZ * 0.8)          # Pflock
    return pf

OPH = []

def menge(g, G, n=19000, seed=7, gs=None):
    """Festpilger im Hof der Heiden (statisch, fuer Standbilder) und Soldaten auf den Hallendaechern (rot)."""
    r = np.random.default_rng(seed); x = r.uniform(-160, 230, n * 5); y = r.uniform(-240, 280, n * 5); T = Rahmen((0, 0), TA)
    ok = inpoly(x, y, PLATT) & (dist_linie(x, y, np.concatenate([PLATT, PLATT[:1]])) > 19)
    xl = x * T.c + y * T.s; yl = -x * T.s + y * T.c; ok &= ~((xl > -38) & (xl < 174) & (np.abs(yl) < 57))
    Rs, Ls = kante(SW, SO); ys = -(x - SW[0]) * Rs.s + (y - SW[1]) * Rs.c; ok &= ys > 41
    ok &= ~((ys > 47) & (ys < 62))
    dichte = 0.7 + 0.3 * (ys < 220) + 0.3 * np.sin(x * 0.05) * np.sin(y * 0.04); ok &= r.random(len(x)) < dichte
    from drei import Geo; ex = Geo()                                         # Rumpf/Schultern der Hofmenge: ans ENDE (die ersten 54 Eckpunkte je Person bleiben wie frueher)
    x, y = x[ok][:n], y[ok][:n]; figuren(g, x, y, np.full(len(x), HOF), r, extra=ex)
    if OPH: figuren(g, OPH[0], OPH[1], OPH[2], r, voll=False)                  # Platz/Treppe: nur die Grundform (k09 greift ihre 54 Eckpunkte)
    # Soldaten: Dachkante der Hallen (innen), alle ~5 m
    B = 30 * ELLE; HS = 25 * ELLE; sx, sy, sz = [], [], []
    for k, (a, b) in enumerate([(NO, NW), (NW, SW), (SO, NO)]):
        R, L = kante(a, b); u = np.arange(B + 4, L - B - 4, 5.2); px, py = R.P(u, np.full(len(u), B - 0.15)); sx.append(px); sy.append(py); sz.append(np.full(len(u), HOF + HS + 1.5 + 0.06 * k))
    u = np.arange(22, Ls - 22, 5.2); px, py = Rs.P(u, np.full(len(u), 36.5)); sx.append(px); sy.append(py); sz.append(np.full(len(u), HOF + 15.45))
    sx, sy, sz = np.concatenate(sx), np.concatenate(sy), np.concatenate(sz)
    if gs is None: figuren(g, sx, sy, sz, r, rot=True)
    else:                                                                   # eigenes Netz, ein Soldat nach dem anderen (zum Aufleuchten der Reihe nach)
        for i in range(len(sx)): figuren(gs, sx[i:i + 1], sy[i:i + 1], sz[i:i + 1], r, rot=True)
    g.volk_extra = (sum(len(q) for q in g.p), len(x), MENSCH_EXTRA); g.p += ex.p; g.n += ex.n; g.c += ex.c; g.e += ex.e      # (erster Eckpunkt, Personen, Eckpunkte je Person)
    return np.stack([x, y], 1), np.stack([sx, sy, sz], 1)

FEUER = np.array([1.0, 0.58, 0.22])
def lichter(g, G, seed=3):
    """Nacht: Oellampen in der Stadt, Fackeln an den Hallen, Altarfeuer."""
    r = np.random.default_rng(seed); k = r.random(len(HAUS["x"])) < 0.6; x, y, z, a = HAUS["x"][k], HAUS["y"][k], HAUS["z"][k], HAUS["dreh"][k]      # Lampe in Tuer oder Fenster
    kisten(g, x, y, 0.2, 0.55, a, z + 0.9, z + 2.2, FEUER, 9.0)
    for P_ in (KAIPHAS, HANNAS): kisten(g, P_[0], P_[1], 0.5, 0.5, 0.0, float(G.h(*P_)) + 0.3, float(G.h(*P_)) + 0.9, FEUER, 9.0)   # Kohlenfeuer im Hof (Joh 18,18)
    B = 30 * ELLE
    for (a, b) in [(NO, NW), (NW, SW), (SO, NO), (SW, SO)]:
        R, L = kante(a, b); u = np.arange(30, L - 30, 22.0); off = 39.5 if (a, b) == (SW, SO) else B + 1.5
        px, py = R.P(u, np.full(len(u), off)); kisten(g, px, py, 0.3, 0.3, R.a, HOF + 2.2, HOF + 3.0, FEUER, 7.0)
    T = Rahmen((0, 0), TA); ax, ay = T.P(81.4 - 38 * ELLE, 0); kisten(g, ax, ay, 2.2, 2.2, TA, HOF + 11.5, HOF + 13.2, FEUER, 9.0)

def rauch(g, seed=11):
    """Rauchsaeule ueber dem Brandopferaltar: steigt fast gerade, wird nach oben breiter und duenner."""
    r = np.random.default_rng(seed); T = Rahmen((0, 0), TA); ax, ay = T.P(81.4 - 38 * ELLE, 0); z0 = HOF + 6.75 + 4.75
    n = 120; u = np.linspace(0, 1, n); h = 3 + 150 * u ** 1.15
    x = ax - 26 * u ** 1.6 + r.normal(0, 1.0, n) * (1 + 4 * u); y = ay + 9 * u ** 1.6 + r.normal(0, 1.0, n) * (1 + 4 * u)      # leichter Zug nach Westen
    rad = 1.6 + 9.5 * u ** 0.9 + r.uniform(0, 1.5, n); grau = (0.62 + 0.25 * u)[:, None] * np.array([1.0, 0.98, 0.96])[None]
    kugeln(g, x, y, z0 + h, rad, rad * 0.9, grau.astype(np.float32), seg=9, ringe=6)

def fackelzug(g, G, L, n=46, seed=5):
    """Fackeln entlang eines Wegs (z. B. der Trupp zum Garten Gethsemane)."""
    r = np.random.default_rng(seed); L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.sort(r.uniform(0, s[-1], n)); x = np.interp(u, s, L[:, 0]) + r.normal(0, 1.2, n); y = np.interp(u, s, L[:, 1]) + r.normal(0, 1.2, n)
    kisten(g, x, y, 0.22, 0.22, 0.0, G.h(x, y) + 2.0, G.h(x, y) + 2.6, FEUER, 9.0)

MENSCH_EXTRA = 42 * 3        # Eckpunkte je Person in den Zusatzteilen (Rumpf mit Schultern, runder Kopf); die Grundform hat wie frueher 54

def menschen(g, x, y, z, h, a, col, kopf=(0.62, 0.47, 0.36), emi=0.0, extra=None, voll=True, tuch=None):
    """Einfache Menschenform fuer ferne Mengen (6. Runde, statt Kiste + Oktaeder): ausgestelltes Gewand (5-eckiger Kegelstumpf bis zum
    Hals), Kopf (Oktaeder, glatt schattiert, obere Haelfte = Kopftuch/Haar) – das sind wie frueher 10 + 8 Dreiecke = 54 Eckpunkte je Person
    in derselben Blockfolge (30 n Gewand, 24 n Kopf; daran haengen Welt._volkdaten und k09). voll: dazu Rumpf mit Schultern und
    haengenden Armen (6-eckig, 18 Dreiecke) und ein runder Kopf (6 x 3, 24 Dreiecke) – nach g oder, wenn extra gegeben ist, in dieses zweite Geo (Person fuer Person, je
    MENSCH_EXTRA Eckpunkte). x, y, z Fusspunkt, h Scheitelhoehe - 0.04, a Blickwinkel, col (n, 3) Gewandfarbe. Insgesamt 60 Dreiecke."""
    x, y, z, h, a = [np.atleast_1d(np.asarray(v_, float)) for v_ in (x, y, z, h, a)]; n = len(x)
    if n == 0: return g
    z = np.broadcast_to(z, (n,)); h = np.broadcast_to(h, (n,)); a = np.broadcast_to(a, (n,)); col = np.broadcast_to(np.asarray(col, np.float32), (n, 3))
    emi_ = np.broadcast_to(np.asarray(emi, np.float32), (n,)); ca, sa = np.cos(a), np.sin(a); zc = z + h - 0.10; zn = zc - 0.09
    zu = (np.abs(np.sin(x * 12.9898 + y * 78.233) * 43758.5453) % 1.0)                           # Zufall je Person aus dem Ort (keine neue Zufallsfolge)
    def ring(m, rq, rt, zz, dreh=0.0):                                                           # Ellipse: rq quer (Schultern), rt tief; (n, m, 3) und Normalen
        w = np.arange(m) * (2 * math.pi / m) + dreh; e1 = np.ones((n, 1)); lx = np.cos(w)[None] * np.reshape(rt, (-1, 1)) * e1; ly = np.sin(w)[None] * np.reshape(rq, (-1, 1)) * e1
        P = np.stack([x[:, None] + lx * ca[:, None] - ly * sa[:, None], y[:, None] + lx * sa[:, None] + ly * ca[:, None], np.broadcast_to(np.reshape(zz, (-1, 1)), lx.shape)], 2)
        nx = np.cos(w)[None] * np.ones((n, 1)); ny = np.sin(w)[None] * np.ones((n, 1))
        N = np.stack([nx * ca[:, None] - ny * sa[:, None], nx * sa[:, None] + ny * ca[:, None], np.full(nx.shape, 0.28)], 2); return P, N / np.linalg.norm(N, axis=2, keepdims=True)
    def mantel(P0, N0, P1, N1):                                                                  # (n, m, 4, 3): Vierecke zwischen zwei Ringen
        i = np.arange(P0.shape[1]); j = (i + 1) % P0.shape[1]
        return np.stack([P0[:, i], P0[:, j], P1[:, j], P1[:, i]], 2), np.stack([N0[:, i], N0[:, j], N1[:, j], N1[:, i]], 2)
    # Gewand: unten weit, zum Hals schmal (5 Vierecke; Reihenfolge wie bei kisten: erst alle ersten, dann alle zweiten Dreiecke)
    P0, N0 = ring(5, 0.27, 0.22, z, 0.3); P1, N1 = ring(5, 0.075, 0.07, zn, 0.3); Q, NQ = mantel(P0, N0, P1, N1)
    saum = (0.80 + 0.10 * zu)[:, None] * col; CQ = np.stack([saum, saum, col, col], 1)[:, None].repeat(5, 1)      # zum Saum etwas dunkler (Staub, Schatten)
    T = np.concatenate([Q[:, :, [0, 1, 2]].reshape(-1, 3, 3), Q[:, :, [0, 2, 3]].reshape(-1, 3, 3)]); NT = np.concatenate([NQ[:, :, [0, 1, 2]].reshape(-1, 3, 3), NQ[:, :, [0, 2, 3]].reshape(-1, 3, 3)])
    CT = np.concatenate([CQ[:, :, [0, 1, 2]].reshape(-1, 3, 3), CQ[:, :, [0, 2, 3]].reshape(-1, 3, 3)])
    g.tris(T, CT, np.concatenate([np.repeat(emi_, 5)] * 2), NT)
    # Kopf: Oktaeder, glatt; oben Tuch/Haar, unten Haut
    C = np.stack([x, y, zc], 1); rk, rz = (0.085, 0.10) if voll else (0.115, 0.135);    # voll: der runde Kopf (unten) umschliesst das Oktaeder
    kopf = np.broadcast_to(np.asarray(kopf, np.float32), (n, 3))
    if tuch is None:
        hell = col * 0.55 + 0.45 * np.array([0.90, 0.87, 0.80], np.float32); haar = np.array([0.16, 0.12, 0.09], np.float32)[None] * (0.8 + 0.8 * zu)[:, None]
        tuch = np.where((zu < 0.62)[:, None], hell * (0.82 + 0.3 * ((zu * 7.0) % 1.0))[:, None], haar)
    tuch = np.broadcast_to(np.asarray(tuch, np.float32), (n, 3)); T, CT, NT = [], [], []
    D4 = np.array([[1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0]], float); up_ = np.array([0, 0, 1.0])
    for k in range(4):
        d0 = np.stack([D4[k][0] * ca - D4[k][1] * sa, D4[k][0] * sa + D4[k][1] * ca, 0 * ca], 1); k1 = (k + 1) % 4
        d1 = np.stack([D4[k1][0] * ca - D4[k1][1] * sa, D4[k1][0] * sa + D4[k1][1] * ca, 0 * ca], 1); U = np.broadcast_to(up_, (n, 3))
        T.append(np.stack([C + d0 * rk, C + d1 * rk, C + U * rz], 1)); NT.append(np.stack([d0, d1, U], 1)); CT.append(np.stack([kopf if k == 0 else tuch, kopf if k1 == 0 else tuch, tuch], 1))
        T.append(np.stack([C + d1 * rk, C + d0 * rk, C - U * rz], 1)); NT.append(np.stack([d1, d0, -U], 1)); CT.append(np.stack([tuch if k1 == 2 else kopf, tuch if k == 2 else kopf, kopf], 1))
    g.tris(np.concatenate(T), np.concatenate(CT), np.tile(emi_ * 0.5, 8), np.concatenate(NT))
    if voll:                                                                                     # Rumpf: Schultern breit, Arme haengen an (6-eckig), laeuft unten ins Gewand
        ge = g if extra is None else extra; zs = zc - 0.27; zh = z + 0.52 * (h - 0.22); f = ((zn - zh) / np.maximum(zn - z, 1e-6))
        Ph, Nh = ring(6, (0.075 + 0.195 * f) * 1.04, (0.07 + 0.15 * f) * 1.02, zh); Ps, Ns = ring(6, 0.225, 0.125, zs); Q, NQ = mantel(Ph, Nh, Ps, Ns)
        T = np.concatenate([Q[:, :, [0, 1, 2]], Q[:, :, [0, 2, 3]]], 1).reshape(-1, 3, 3); NT = np.concatenate([NQ[:, :, [0, 1, 2]], NQ[:, :, [0, 2, 3]]], 1).reshape(-1, 3, 3)
        i = np.arange(6); j = (i + 1) % 6; H = np.broadcast_to(np.stack([x, y, zn + 0.03], 1)[:, None], (n, 6, 3)); Nu = Ns.copy(); Nu[:, :, 2] = 1.2; Nu /= np.linalg.norm(Nu, axis=2, keepdims=True)
        T2 = np.stack([Ps[:, i], Ps[:, j], H], 2).reshape(-1, 3, 3); NT2 = np.stack([Nu[:, i], Nu[:, j], np.broadcast_to(up_, (n, 6, 3))], 2).reshape(-1, 3, 3)
        TT = np.concatenate([T.reshape(n, 12, 3, 3), T2.reshape(n, 6, 3, 3)], 1).reshape(-1, 3, 3); NN = np.concatenate([NT.reshape(n, 12, 3, 3), NT2.reshape(n, 6, 3, 3)], 1).reshape(-1, 3, 3)
        ge_T = [TT.reshape(n, 18, 3, 3)]; ge_N = [NN.reshape(n, 18, 3, 3)]; ge_C = [np.broadcast_to(col[:, None, None], (n, 18, 3, 3))]
        rr = 0.128; c30 = rr * 0.866; Pa, Na = ring(6, c30, c30, zc - 0.5 * rr * 1.08, math.pi / 6); Pb, Nb = ring(6, c30, c30, zc + 0.5 * rr * 1.08, math.pi / 6)      # runder Kopf: 6 x 3
        Na[:, :, 2] = -0.577; Nb[:, :, 2] = 0.577; Na /= np.linalg.norm(Na, axis=2, keepdims=True); Nb /= np.linalg.norm(Nb, axis=2, keepdims=True)
        Q, NQ = mantel(Pa, Na, Pb, Nb); Zt = np.broadcast_to((C + up_ * rr * 1.08)[:, None], (n, 6, 3)); Zb = np.broadcast_to((C - up_ * rr * 1.08)[:, None], (n, 6, 3)); U6 = np.broadcast_to(up_, (n, 6, 3))
        Tk = np.concatenate([Q[:, :, [0, 1, 2]], Q[:, :, [0, 2, 3]], np.stack([Pb[:, i], Pb[:, j], Zt], 2), np.stack([Pa[:, j], Pa[:, i], Zb], 2)], 1)
        Nk = np.concatenate([NQ[:, :, [0, 1, 2]], NQ[:, :, [0, 2, 3]], np.stack([Nb[:, i], Nb[:, j], U6], 2), np.stack([Na[:, j], Na[:, i], -U6], 2)], 1)
        vorn = np.zeros(6, bool); vorn[5] = True; hint = np.zeros(6, bool); hint[2] = True                     # Viereck 5 = Gesicht, Viereck 2 = Nacken
        cm = np.where(vorn[None, :, None], kopf[:, None], tuch[:, None]); cb = np.where(hint[None, :, None], tuch[:, None], kopf[:, None]); ct = np.broadcast_to(tuch[:, None], (n, 6, 3))
        Ck = np.concatenate([cm, cm, ct, cb], 1)[:, :, None].repeat(3, 2)
        ge_T.append(Tk); ge_N.append(Nk); ge_C.append(Ck)
        ge.tris(np.concatenate(ge_T, 1).reshape(-1, 3, 3), np.concatenate(ge_C, 1).reshape(-1, 3, 3), np.repeat(emi_, 42), np.concatenate(ge_N, 1).reshape(-1, 3, 3))
    return g

def figuren(g, x, y, z, r, rot=False, extra=None, voll=True):
    """Menschen der Menge (statisch). 6. Runde: Menschenform statt Klotz (menschen()); Zufallsfolge, Orte, Hoehen und Farben wie bisher."""
    n = len(x); a = r.uniform(0, 6.28, n); h = r.uniform(1.5, 1.75, n)
    if rot: col = np.tile(np.array([0.78, 0.10, 0.08]), (n, 1)); emi = 0.25
    else:
        pal = np.array([[0.86, 0.82, 0.72], [0.72, 0.62, 0.46], [0.55, 0.44, 0.33], [0.80, 0.76, 0.66], [0.42, 0.42, 0.50], [0.62, 0.36, 0.28]])
        col = pal[r.choice(len(pal), n, p=[0.3, 0.22, 0.16, 0.2, 0.07, 0.05])] * (0.85 + 0.25 * r.random(n))[:, None]; emi = 0.0
    if rot: menschen(g, x, y, z, h, a, col.astype(np.float32), (0.70, 0.66, 0.60), emi, tuch=(0.62, 0.60, 0.58))
    else: menschen(g, x, y, z, h, a, col.astype(np.float32), (0.62, 0.47, 0.36), emi, extra=extra, voll=voll)
    if rot:                                                # Hilfstruppen: ovaler Schild (als Tafel), Lanze
        ca, sa = np.cos(a), np.sin(a)
        kisten(g, x + ca * 0.30 - sa * 0.10, y + sa * 0.30 + ca * 0.10, 0.05, 0.30, a, z + 0.45, z + 1.35, (0.62, 0.20, 0.12), emi)
        kisten(g, x - sa * 0.36, y + ca * 0.36, 0.03, 0.03, a, z, z + 2.35, (0.30, 0.24, 0.18), 0.0)
        kisten(g, x - sa * 0.36, y + ca * 0.36, 0.045, 0.045, a, z + 2.35, z + 2.65, (0.75, 0.75, 0.78), emi)

def mensch_form(col=(1, 1, 1), kopf=(0.8, 0.62, 0.5), h=1.64, tuch=None):
    """Eine Menschenform am Ursprung (fuer Exemplar-Netze: Pilger auf den Wegen, Hofgaenger, KG.Punkte(figur=True)). Geo zurueck."""
    from drei import Geo
    g = Geo(); menschen(g, [0.0], [0.0], [0.0], [h], [0.0], np.array([col], np.float32), kopf, tuch=tuch); return g

# ---------------------------------------------------------------------------------------------------------
# Umland: Doerfer, Terrassen, Haine, Weinberge, Zisternen, Pferche, Fernwege. Nichts davon ist einzeln belegt (ausser der Lage Bethaniens);
# es zeigt, was im 1. Jh. im judaeischen Bergland zwischen den Orten lag. Siehe quellen/annahmen-modell.md.
# Alle Wege laufen bis an den Rand des Gelaendes (+-13 km); keiner endet im Feld.
FERNWEGE = [[(2600, -900), (3100, -1050), (3900, -950), (4800, -1150), (6200, -950), (7800, -1200), (9800, -1000), (12500, -1300), (13000, -1350)],      # weiter nach Jericho
            [(-200, -2900), (-350, -4200), (-900, -6000), (-1700, -8200), (-2000, -10500), (-2150, -13000)],                             # Sueden (Hebron)
            [(-2200, -1600), (-2700, -2600), (-2300, -4500), (-1700, -8200)],                                                           # Bethlehem (muendet in den Weg nach Sueden)
            [(-2900, 300), (-4300, 480), (-6500, 300), (-9500, 700), (-12500, 500), (-13000, 480)],                                     # Joppe
            [(-380, 2900), (-500, 4500), (-300, 7000), (-600, 10500), (-700, 13000)],                                                   # Norden (Damaskus)
            [(-640, 800), (-760, 1150), (-1000, 1700), (-1500, 2300), (-2300, 3000), (-3600, 3700), (-5500, 4300), (-8000, 5200), (-10500, 5700), (-13000, 6400)]]   # vom Gennath-Tor nach Nordwesten (Richtung Beth-Horon/Lydda, Verlauf frei)
# WEGE_LANG[i] = WEGE[i] samt Fortsetzung bis zum Rand (i = 0..5): fuer Lichterketten, Kreuze, Pilgerzuege ueber die ganze sichtbare Laenge. Hoehe: weg_h(G, x, y).
WEGE_LANG = [WEGE[0] + FERNWEGE[0][1:], WEGE[1] + FERNWEGE[1][1:], WEGE[2] + FERNWEGE[3][1:], WEGE[3] + FERNWEGE[4][1:], WEGE[4] + FERNWEGE[5][1:], WEGE[5] + FERNWEGE[2][1:] + FERNWEGE[1][4:]]
DOERFER = [((-2350, -1850), 12, 45), ((-1950, 1000), 9, 40), ((-620, 2500), 14, 50), ((2700, 2650), 18, 60), ((1250, -2300), 10, 40),
           ((-4300, 420), 14, 55), ((-500, -5200), 20, 70), ((-3600, -4300), 12, 50), ((-2500, 5200), 12, 50), ((-1700, -8200), 46, 110)]   # der letzte: Bethlehem (Lage grob)

def dorf(g, G, mitte, n, rad, seed, weg=None, hoefe=0.6):
    """Dorf: kleine Bruchsteinhaeuser mit Flachdach und ummauerten Hoefen (Bauweise nach laendlichen Befunden der Zeit; Grundriss frei)."""
    r = np.random.default_rng(seed); cx, cy = mitte; P = []
    for _ in range(n * 40):
        a = r.uniform(0, 6.283); d = rad * r.random() ** 0.7; q = (cx + d * math.cos(a) * 1.25, cy + d * math.sin(a) * 0.8)
        if weg is not None and float(dist_linie(q[0], q[1], weg)) < 8.0: continue
        if not bool(weg_frei(np.array([q[0]]), np.array([q[1]]), 11.5)[0]): continue                      # Rueckmeldung 7: kein Haus auf einem Weg oder Dorfweg
        if all((q[0] - b[0]) ** 2 + (q[1] - b[1]) ** 2 > 11.5 ** 2 for b in P): P.append(q)
        if len(P) >= n: break
    P = np.array(P); x, y = P[:, 0], P[:, 1]; m = len(x); dreh = r.uniform(-0.3, 0.3, m) + r.choice([0.0, 1.5708, 3.1416, -1.5708], m)
    hx = r.uniform(3.0, 4.6, m); hy = r.uniform(2.8, 4.2, m); h = np.where(r.random(m) < 0.2, r.uniform(5.2, 6.2, m), r.uniform(2.8, 3.6, m))
    ton = np.array([0.80, 0.74, 0.62])[None] * (0.86 + 0.2 * r.random(m))[:, None]; ton[r.random(m) < 0.2] = np.array([0.90, 0.88, 0.82])
    zf = hausblock(g, G, x, y, hx, hy, dreh, h, ton, r, obergemach=0.15)
    k = r.random(m) < hoefe; nk = int(k.sum()); c, s = np.cos(dreh[k]), np.sin(dreh[k]); xk, yk, hk = x[k], y[k], hx[k]; wk = hy[k] + r.uniform(0.3, 1.6, nk); t = r.uniform(4.0, 6.5, nk)
    def wand(lx, ly, ax, ay):
        px = xk + lx * c - ly * s; py = yk + lx * s + ly * c; z = G.h(px, py); kisten(g, px, py, ax, ay, dreh[k], z - 1.5, z + 1.7, np.array([0.70, 0.65, 0.54]))
    wand(hk + t, 0 * t, 0.25, wk); wand(hk + t * 0.72, wk, t * 0.28, 0.25); wand(hk + t / 2, -wk, t / 2, 0.25)       # Hofmauer, an einer Seite mit Eingang
    return x, y, zf

def oelbaeume(g, G, x, y, r, seg=7, ringe=4, stamm=True):
    n = len(x)
    if n == 0: return
    z = G.h(x, y); rad = r.uniform(2.2, 3.8, n); col = (np.array([0.43, 0.49, 0.37])[None] * (0.85 + 0.3 * r.random(n))[:, None]).astype(np.float32)
    k = weg_frei(x, y, np.maximum(1.5, rad * 1.1)); x, y, z, rad, col = x[k], y[k], z[k], rad[k], col[k]     # kein Baum auf oder ueber einem Weg
    kugeln(g, x, y, z + rad * 0.95, rad * 1.1, rad * 0.72, col, seg=seg, ringe=ringe)
    if stamm: kisten(g, x, y, 0.3, 0.3, 0.0, z - 1, z + rad * 0.5, (0.24, 0.19, 0.14))

def terrassen(g, G, r, x, y, stufe=5.0, schritte=9):
    """Trockenmauern von Feldterrassen: von jedem Startpunkt laeuft eine Mauer in 8-m-Stuecken an einer Hoehenlinie entlang."""
    e = 8.0; z0 = np.round(G.h(x, y) / stufe) * stufe; lebt = np.ones(len(x), bool); ri = r.choice([-1.0, 1.0], len(x)); nn = r.integers(3, schritte + 1, len(x))
    col = np.array([0.70, 0.65, 0.54])[None] * (0.9 + 0.16 * r.random(len(x)))[:, None]; A = []; B = []; C = []
    for i in range(schritte + 1):
        gx = (G.h(x + e, y) - G.h(x - e, y)) / (2 * e); gy = (G.h(x, y + e) - G.h(x, y - e)) / (2 * e); sl = np.hypot(gx, gy); lebt &= (sl > 0.07) & (sl < 0.42) & (i <= nn); sl = np.maximum(sl, 0.05)
        dz = np.clip(z0 - G.h(x, y), -3, 3); nx = x + gx / sl * dz / sl; ny = y + gy / sl * dz / sl                     # zurueck auf die Hoehenlinie
        if i > 0: k = lebt & ok0; A.append(np.stack([px[k], py[k]], 1)); B.append(np.stack([nx[k], ny[k]], 1)); C.append(col[k])
        px, py, ok0 = nx, ny, lebt.copy(); x = nx - ri * gy / sl * 8.0; y = ny + ri * gx / sl * 8.0
    A = np.concatenate(A); B = np.concatenate(B); C = np.concatenate(C); d = B - A; ln = np.hypot(d[:, 0], d[:, 1]); k = (ln > 2) & (ln < 14); A, B, C, d, ln = A[k], B[k], C[k], d[k], ln[k]
    k = np.ones(len(A), bool)                                                                             # Rueckmeldung 7: am Weg bleibt eine Luecke (keine Mauer quer ueber einen Weg)
    for u_ in np.linspace(-0.03, 1.03, 9): k &= weg_frei(A[:, 0] + d[:, 0] * u_, A[:, 1] + d[:, 1] * u_, 45.0)    # 45 m: Feldmauern nahe am Weg wirken aus flachem Blick wie Balken quer ueber dem Weg (Rueckmeldung 7, k04 bei 311 s: Mauern 17 und 42 m neben dem Weg)
    A, B, C, d, ln = A[k], B[k], C[k], d[k], ln[k]
    m = (A + B) / 2; z = np.minimum(G.h(A[:, 0], A[:, 1]), G.h(B[:, 0], B[:, 1]))
    kisten(g, m[:, 0], m[:, 1], ln / 2 + 0.2, 0.45, np.arctan2(d[:, 1], d[:, 0]), z - 2.2, z + 0.9, C.astype(np.float32))

def umland(g, G, seed=71):
    r = np.random.default_rng(seed); fels = np.array([0.72, 0.67, 0.57]); W0 = np.asarray(WEGE[0], float); DK = (0.07, 0.06, 0.05)
    alle = [np.asarray(L, float) for L in WEGE + FERNWEGE]; orte = [(BETHANIEN, 125.0), (BETHPHAGE, 70.0)] + [(c_, rd * 1.4) for c_, n_, rd in DOERFER]
    def frei(x, y, weg=7.0, ort=1.0):
        ok = ~inpoly(x, y, STADT, 35.0) & ~inpoly(x, y, PLATT, 70.0) & (np.hypot(x - GETHSEMANE[0], y - GETHSEMANE[1]) > 60) & (np.hypot(x - GOLGATHA[0], y - GOLGATHA[1]) > 90)
        for L in alle: ok &= dist_linie(x, y, L) > weg
        for (c_, rd) in orte: ok &= np.hypot(x - c_[0], y - c_[1]) > rd * ort
        for (tx, ty, hx_, hy_, a_) in TEICHE: ok &= np.hypot(x - tx, y - ty) > max(hx_, hy_) + 20
        return ok
    # Doerfer und ihre Gassen
    dorf(g, G, BETHANIEN, 50, 78.0, 5, W0); dorf(g, G, BETHPHAGE, 16, 40.0, 6, W0)
    for (c_, n_, rd) in DOERFER: dorf(g, G, c_, n_, rd, n_ + 3)
    bx, by = BETHANIEN; px, py = BETHPHAGE
    for L in ([(bx - 8, by + 6), (bx - 25, by + 45), (bx + 5, by + 80)], [(bx + 12, by - 6), (bx + 30, by - 55), (bx + 70, by - 95)], [(bx - 90, by + 20), (bx - 30, by + 30), (bx + 60, by + 25), (bx + 110, by + 5)],
              [(1296, -256), (px - 12, py - 30), (px, py + 20)]): band(g, G, L, 3.0, (0.70, 0.64, 0.52), 0.3)
    for L in FERNWEGE: band(g, G, L, 7.0, (0.73, 0.67, 0.54), 0.6, netz=True)
    # Felsengrab am Ortsrand von Bethanien: Hoehle mit vorgelegtem Stein (Joh 11,38)
    tx, ty = bx - 95, by + 75; zg = float(G.h(tx, ty)); e = 6.0; ga = math.atan2(float(G.h(tx, ty + e) - G.h(tx, ty - e)), float(G.h(tx + e, ty) - G.h(tx - e, ty)))
    T2 = Rahmen((tx, ty), ga + math.pi)                                                                  # x' zeigt hangabwaerts
    T2.kiste(g, -9, -6, zg - 4, 0, 6, zg + 3.6, fels * 0.96); T2.kiste(g, -8, -5, zg + 3.6, -1.5, 5, zg + 4.5, fels * 0.92); T2.kiste(g, 0, -0.55, zg - 0.4, 0.2, 0.55, zg + 1.15, DK)
    T2.kiste(g, 0, -5, zg - 6, 5, 5, zg - 0.4, fels * 0.9)                                                # Vorhof
    qx, qy = T2.P(0.5, 1.5); g.revolve([(0.8, zg - 0.4), (0.8, zg - 0.05)], 14, fels * 1.05, center=(qx, qy, 0), smooth=False, cap=True)
    # Zisternen, Dreschplaetze
    for (qx, qy) in ((bx + 20, by + 28), (bx - 50, by - 20), (bx + 75, by + 40), (px + 10, py - 5), (1800, -470), (2050, -700), (1500, 420), (2600, -500), (-2330, -1840), (-1940, 1010), (2710, 2640)):
        z = float(G.h(qx, qy)); g.revolve([(1.5, z - 1.0), (1.5, z + 0.7), (1.0, z + 0.7)], 12, fels * 1.03, center=(qx, qy, 0), smooth=False); g.revolve([(1.0, z + 0.55), (0.03, z + 0.56)], 12, DK, center=(qx, qy, 0), smooth=False)
        kisten(g, qx + 2.6, qy, 0.5, 1.2, 0.3, z - 0.8, z + 0.55, fels * 0.95)                             # Traenktrog
    for (qx, qy) in ((bx + 130, by + 60), (px - 55, py + 30), (bx - 60, by - 120)):
        z = float(max(G.h(qx + a, qy + b) for a in (-6, 0, 6) for b in (-6, 0, 6))); g.revolve([(6.6, z - 3.0), (6.6, z + 0.25), (0.05, z + 0.32)], 18, (0.78, 0.72, 0.56), center=(qx, qy, 0), smooth=False)
    # Terrassen: dicht am Oelberg und um die Doerfer, lockerer rings um die Stadt
    n = 2600; x = r.uniform(330, 3350, n); y = r.uniform(-2300, 2100, n); k = frei(x, y) & (r.random(n) < np.clip(1.15 - (x - 1800) / 2600.0, 0.25, 1)); terrassen(g, G, r, x[k], y[k])
    n = 2200; x = r.uniform(-3350, 330, n); y = r.uniform(-3350, 3350, n); f = np.sin(x * 0.004 + 1.0) * np.sin(y * 0.005) + 0.4 * np.sin(x * 0.011 + y * 0.007); k = frei(x, y) & (f > -0.1); terrassen(g, G, r, x[k], y[k])
    # Olivenhaine: in Reihen bei den Doerfern, locker auf den Haengen; nach Osten duenner
    for (c_, rd, nn) in ((BETHANIEN, 330.0, 16), (BETHPHAGE, 200.0, 8), ((1750, -330), 160.0, 5), ((2000, 250), 200.0, 6), ((-2350, -1850), 200.0, 5), ((-1950, 1000), 180.0, 5), ((2700, 2650), 220.0, 6)):
        for _ in range(nn):
            a = r.uniform(0, 6.283); d = r.uniform(0.35, 1.0) * rd; mx, my = c_[0] + d * math.cos(a), c_[1] + d * math.sin(a); w = r.uniform(0, 3.14); H = Rahmen((mx, my), w)
            U, V = np.meshgrid(np.arange(-3, 4) * 8.5, np.arange(-2, 3) * 8.5); x, y = H.P(U.ravel() + r.normal(0, 0.7, U.size), V.ravel() + r.normal(0, 0.7, U.size)); x, y = np.asarray(x), np.asarray(y)
            k = frei(x, y, 6.0, 0.75); oelbaeume(g, G, x[k], y[k], r)
    n = 2600; x = r.uniform(1700, 3400, n); y = r.uniform(-3300, 3300, n); k = frei(x, y, 6.0) & (r.random(n) < np.clip(1.2 - (x - 1700) / 1500.0, 0.12, 1)) & (np.sin(x * 0.006) * np.sin(y * 0.007 + 1) > -0.3); oelbaeume(g, G, x[k], y[k], r)
    n = 5200; x = r.uniform(-8500, 3400, n); y = r.uniform(-9500, 9500, n); k = ((np.abs(x) > 1700) | (np.abs(y) > 1700)) & frei(x, y, 8.0) & ((x < 1700) | (np.abs(y) > 3300)) & (np.sin(x * 0.0023 + 1) * np.sin(y * 0.0029) + r.normal(0, 0.4, n) > -0.1)
    oelbaeume(g, G, x[k], y[k], r, seg=5, ringe=3, stamm=False)
    # Weinberge: Mauer, Turm, Kelter (vgl. Mk 12,1), Rebzeilen laengs des Hangs; daneben einzelne Feigenbaeume
    for (mx, my) in ((bx - 170, by + 150), (bx + 150, by - 150), (bx + 40, by + 210), (px + 95, py + 60), (1620, -360), (1900, -640), (-1500, -1500), (-1300, 1900), (700, 1900)):
        e = 10.0; ga = math.atan2(float(G.h(mx, my + e) - G.h(mx, my - e)), float(G.h(mx + e, my) - G.h(mx - e, my))); H = Rahmen((mx, my), ga + math.pi / 2)
        U, V = np.meshgrid(np.arange(-15, 15.1, 5.0), np.arange(-14, 14.1, 2.8)); x, y = H.P(U.ravel(), V.ravel()); z = G.h(x, y)
        kisten(g, x, y, 2.5, 0.45, H.a, z - 0.6, z + 1.05, (np.array([0.27, 0.40, 0.20])[None] * (0.85 + 0.3 * r.random(len(z)))[:, None]).astype(np.float32))
        mauer(g, G, [H.P(a, b) for a, b in ((-19, 2), (-19, 17.5), (19, 17.5), (19, -17.5), (-19, -17.5), (-19, -2))], hoehe=1.2, dicke=0.7, col=fels * 0.9, einfach=True, schritt=3.0)
        qx, qy = H.P(-15.5, 14.0); z = float(G.h(qx, qy)); kisten(g, qx, qy, 1.6, 1.6, H.a, z - 2, z + 5.2, fels * 1.0); kisten(g, qx, qy, 1.9, 1.9, H.a, z + 5.2, z + 5.6, HOLZ * 1.2)     # Waechterturm mit Laubdach
        qx, qy = H.P(15.0, -14.5); z = float(G.h(qx, qy)); kisten(g, qx, qy, 1.6, 1.2, H.a, z - 1, z + 0.35, fels * 1.08); kisten(g, qx, qy, 1.2, 0.8, H.a, z, z + 0.37, (0.30, 0.16, 0.18))  # Kelter
        fx, fy = H.P(r.uniform(-30, 30, 4), np.array([24.0, -25.0, 26.0, -24.0])); fx, fy = np.asarray(fx), np.asarray(fy); z = G.h(fx, fy)
        kugeln(g, fx, fy, z + 3.0, np.full(4, 3.3), np.full(4, 2.5), np.array([0.24, 0.40, 0.18])); kisten(g, fx, fy, 0.3, 0.3, 0.0, z - 1, z + 1.8, (0.30, 0.26, 0.22))
    # Hirten: Pferche aus Lesesteinen, Schafe und Ziegen
    for i, (mx, my) in enumerate(((2650, -620), (2950, -1250), (3100, 200), (2500, 700), (3900, -700), (4800, -1500), (5600, -500), (1900, -1400), (-2600, -900), (-1200, 2700), (3300, 1900))):
        H = Rahmen((mx, my), r.uniform(0, 3.14)); mauer(g, G, [H.P(a, b) for a, b in ((-7, 1.2), (-7, 5), (7, 5), (7, -5), (-7, -5), (-7, -1.2))], hoehe=1.3, dicke=0.8, col=fels * 0.88, einfach=True, schritt=2.5)
        m = 26; u = np.concatenate([r.uniform(-6, 6, 10), r.normal(-22, 9, m - 10)]); v = np.concatenate([r.uniform(-4, 4, 10), r.normal(6, 9, m - 10)]); x, y = H.P(u, v); x, y = np.asarray(x), np.asarray(y); z = G.h(x, y)
        col = np.where((r.random(m) < 0.7)[:, None], np.array([0.86, 0.83, 0.76]), np.array([0.24, 0.20, 0.17])); tiere(g, x, y, z, r.uniform(0, 3.14, m) * 2, 1.0, col.astype(np.float32))
        qx, qy = H.P(-14.0, -3.0); z = float(G.h(qx, qy)); kisten(g, qx, qy, 0.26, 0.2, 0.0, z, z + 1.45, (0.55, 0.44, 0.33)); oktaeder(g, np.array([qx]), np.array([qy]), z + 1.6, 0.14, 0.15, (0.62, 0.47, 0.36))   # Hirte
    # Wueste Juda: Dornstraeucher und Bloecke
    n = 7000; x = r.uniform(1500, 10500, n); y = r.uniform(-9500, 9500, n); k = frei(x, y, 5.0) & (r.random(n) < np.clip(0.25 + (x - 1500) / 2500.0, 0, 1)); x, y = x[k], y[k]; n = len(x); z = G.h(x, y); s = r.uniform(0.7, 1.8, n); w_ = weg_frei(x, y, s + 0.5)
    oktaeder(g, x[w_], y[w_], (z + s * 0.45)[w_], s[w_], (s * 0.7)[w_], (np.array([0.40, 0.41, 0.27])[None] * (0.8 + 0.4 * r.random(n))[:, None]).astype(np.float32)[w_])
    n = 1500; x = r.uniform(1300, 9000, n); y = r.uniform(-8000, 8000, n); k = frei(x, y, 5.0); x, y = x[k], y[k]; n = len(x); z = G.h(x, y); w_ = weg_frei(x, y, 4.0)
    A_ = [r.uniform(0.6, 2.4, n), r.uniform(0.5, 1.8, n), r.uniform(0, 3.14, n), z - 1, z + r.uniform(0.3, 1.4, n), (fels[None] * (0.88 + 0.2 * r.random(n))[:, None]).astype(np.float32)]; kisten(g, x[w_], y[w_], *[v[w_] for v in A_])

def osthang(g, G, seed=88):
    """Hang unter der Ostmauer des Tempels: Felsbloecke, Gestruepp und Lesesteinmauern, damit die Flaeche nicht wie eine Sandboeschung wirkt (frei)."""
    r = np.random.default_rng(seed); Eo, Lo = kante(SO, NO); fels = np.array([0.72, 0.67, 0.57]); n = 3400; u = r.uniform(-60, Lo + 60, n); v = -r.uniform(3.0, 120.0, n); x, y = Eo.P(u, v); x, y = np.asarray(x), np.asarray(y)
    k = (dist_linie(x, y, np.asarray(WEGE[0], float)) > 6) & (dist_linie(x, y, np.asarray(WEGE[6], float)) > 6) & ~((u > G.xo - 56) & (u < G.xo + 13) & (v > -19)) & ~inpoly(x, y, STADT, 6.0)
    x, y = x[k], y[k]; n = len(x); z = G.h(x, y); a = r.random(n); b = a < 0.62; s_ = r.uniform(0.7, 1.9, n); wf = weg_frei(x, y, 2.6); b &= wf
    kugeln(g, x[b], y[b], z[b] + s_[b] * 0.25, s_[b] * 0.75, s_[b] * 0.5, (np.array([0.36, 0.40, 0.25])[None] * (0.8 + 0.4 * r.random(int(b.sum())))[:, None]).astype(np.float32), seg=6, ringe=3)
    b = (a >= 0.62); m = int(b.sum()); w_ = wf[b]; A_ = [r.uniform(0.3, 1.1, m), r.uniform(0.3, 0.8, m), r.uniform(0, 3.14, m), z[b] - 1.5, z[b] + r.uniform(0.15, 0.7, m), (fels[None] * (0.85 + 0.2 * r.random(m))[:, None]).astype(np.float32)]
    kisten(g, x[b][w_], y[b][w_], *[v[w_] for v in A_])
    m = 90; u = r.uniform(-40, Lo + 40, m); v = -r.uniform(14.0, 110.0, m); x, y = Eo.P(u, v); x, y = np.asarray(x), np.asarray(y); k = (dist_linie(x, y, np.asarray(WEGE[0], float)) > 14) & ~((u > G.xo - 60) & (u < G.xo + 16) & (v > -26))
    terrassen(g, G, r, x[k], y[k], stufe=4.0)

# ---------------------------------------------------------------------------------------------------------
class Stadt:
    """Baut alle Netze einmal. draw() zeichnet sie; schatten() setzt die Schattenkarte der Sonne."""
    def __init__(self, R, menschen=True):
        self.R = R; self.G = G = Gelaende()
        g = gelaende_netz(G); self.m_gel = R.mesh(g)
        g = Geo(); tempelberg(g); palast(g, G)
        mauer(g, G, MAUER1_N, turm=63.0, luecken=TORE); mauer(g, G, MAUER1_S, turm=63.0, luecken=TORE); mauer(g, G, MAUER2_BAU, turm=93.0, luecken=TORE)    # Josephus: 60 und 14 Tuerme
        tore(g, G); teiche(g, G); graeber(g, G); gethsemane(g, G); OPH[:] = ophel(g, G)
        self.m_bau = R.mesh(g)
        g = Geo(); haeuser(g, G); self.m_haus = R.mesh(g)
        g = Geo(); baeume(g, G); golgatha(g, G); golgatha_garten(g, G)                                    # Golgatha hier (nicht bei den Bauten): Fels ohne Quaderfugen
        for L in WEGE: band(g, G, L, 5.0, (0.70, 0.64, 0.52), netz=True, nah=WEG_HUB)
        band(g, G, TAL_STRASSE, 8.0, (0.72, 0.67, 0.56), 0.25, nah=WEG_HUB); band(g, G, OST_WEST, 5.0, (0.72, 0.67, 0.56), 0.22, nah=WEG_HUB)
        for L in GASSEN: band(g, G, L, 4.6, (0.72, 0.67, 0.56), 0.2, nah=WEG_HUB)
        self.zelte = zelte(g, G); umland(g, G); osthang(g, G)
        self.m_baum = R.mesh(g)
        g = Geo(); lichter(g, G); self.m_licht = R.mesh(g)
        g = Geo(); fackelzug(g, G, [(209.6, -6.5), (236, -4), (266, 30), (300, 80), (368, 137)]); self.m_fackel = R.mesh(g)
        g = Geo(); rauch(g); self.m_rauch = R.mesh(g)
        self.m_volk = None
        if menschen:
            g = Geo(); gs = Geo(); self.volk, self.sold = menge(g, G, gs=gs); markt(g); self.m_volk = R.mesh(g); self.m_sold = R.mesh(gs)
            self.sold_n = len(gs.data()) // len(self.sold)                  # Eckpunkte je Soldat

    def netze(self): return [m for m in (self.m_gel, self.m_bau, self.m_haus, self.m_baum, self.m_volk, getattr(self, 'm_sold', None)) if m is not None]

    def schatten(self, center=(-150, -250, 30), radius=1500.0, soft=1.0, size=8192):
        self.R.sonne(self.netze(), center, radius, size, soft)

    def draw(self, volk=1.0, nacht=0.0, fackeln=0.0, rauch=0.24, soldaten=1.0):
        R = self.R
        R.draw(self.m_gel); R.stein = 1.0; R.draw(self.m_bau); R.stein = 0.0; R.draw(self.m_haus); R.draw(self.m_baum)
        if self.m_volk is not None and volk > 0:
            R.draw(self.m_volk, emis=volk if volk > 1.0 else 1.0)
            if soldaten > 0: R.draw(self.m_sold, emis=soldaten)
        if nacht > 0: R.draw(self.m_licht, emis=nacht)
        if fackeln > 0: R.draw(self.m_fackel, emis=fackeln)
        if rauch > 0: R.draw(self.m_rauch, depth_only=True); R.ctx.depth_func = "<="; R.draw(self.m_rauch, alpha=rauch); R.ctx.depth_func = "<"
