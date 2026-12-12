"""Schauplatz Gheluvelt, 28./29. Oktober 1914 – SCHEMATISCH (siehe quellen/annahmen-modell.md).
Eigenes, sanft gewelltes Gelaende nach dem Satz des Kompaniefuehrers (von Ost nach West): Huegel – Senke mit Hecken und Gehoeften – naechster Hang –
Dorf mit Windmuehle. Das Relief ist gegenueber der Wirklichkeit ueberhoeht (Huegel ~24 m, Hang ~30 m), damit das Schaubild lesbar ist.
Einheiten: Meter, x Ost, y Nord; das Dorf liegt bei x ~ -450, der Huegel bei x ~ +260, das Lager des Vortags bei x ~ +1650, Graeber bei x ~ +950.
Enthaelt: Gelaende, Dorf, Muehle, Tabakfeld mit Briten, Graeber, Lager, Flugzeug, Feldkueche, Marschkolonne, Angriff (Exemplar-Netze, Zustand stetig aus der Zeit),
Pickelhauben-Truppe, Feuerschein, Licht-/Nebelverlauf ueber die ganze Szene (Zeiten = Sekunden der Aufnahme)."""
import math
import numpy as np
from PIL import Image, ImageFilter
import drei, innen as I, front, ort, heimat
from drei import Geo, Cam
from front import _rausch, _sm

LAGER_X = 1650.0; GRAB_X = 950.0; HUEGEL_X = 260.0; DORF_X = -450.0
MUEHLE = (-325.0, 130.0); TABAK = (-285.0, -205.0, -100.0, -20.0)          # x0, x1, y0, y1
FELDGRAU_HELM = (0.37, 0.39, 0.32)

def yr(x):
    """Verlauf der Strasse (Ost–West)."""
    return 30.0 * np.sin(np.asarray(x, float) / 420.0)

def hoehe(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    z = 8.0 + 24.0 * np.exp(-((x - HUEGEL_X) / 125.0) ** 2) * (0.9 + 0.1 * np.cos(y / 260.0)) + 30.0 * _sm(-x, 30.0, 340.0) - 3.0 * np.exp(-((x + 10.0) / 90.0) ** 2)
    z = z + 2.4 * (_rausch(x, y, 230.0, 51) - 0.5) + 0.7 * (_rausch(x, y, 60.0, 52) - 0.5) + 5.0 * _sm(x, 600.0, 1400.0) * (np.sin(x / 310.0) * 0.5 + 0.5)
    return z

def richtung(az, el):
    a, e = math.radians(az), math.radians(el); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))

def kopien(g, sub, P, S=None, F=None):
    """Viele Kopien eines kleinen Netzes (ohne Drehung) an die Orte P setzen; S = Groesse je Kopie, F = Farbfaktor je Kopie (n,3)."""
    d = sub.data(); n = len(P)
    if n == 0: return
    D = np.tile(d[None], (n, 1, 1)); P = np.asarray(P, np.float32)
    if S is not None: D[:, :, :3] *= np.asarray(S, np.float32)[:, None, None]
    D[:, :, :3] += P[:, None, :]
    if F is not None: D[:, :, 6:9] *= np.asarray(F, np.float32)[:, None, :]
    D = D.reshape(-1, 10); g.p.append(D[:, :3]); g.n.append(D[:, 3:6]); g.c.append(D[:, 6:9]); g.e.append(D[:, 9])

def pickelhaube(hr, col=FELDGRAU_HELM):
    """Helm mit Spitze (im Feld mit grauem Stoffueberzug) in Kopfkoordinaten (x = vorn, z = oben, Ursprung = Kopfmitte)."""
    m = Geo()
    m.revolve([(hr * 1.06, hr * 0.22), (hr * 1.08, hr * 0.55), (hr * 0.98, hr * 0.90), (hr * 0.66, hr * 1.14), (hr * 0.20, hr * 1.24), (hr * 0.15, hr * 1.30), (hr * 0.085, hr * 1.36), (hr * 0.06, hr * 1.66), (0.004, hr * 1.86)], 24, col)
    m.box((hr * 0.70, -hr * 0.74, hr * 0.20), (hr * 1.55, hr * 0.74, hr * 0.29), tuple(c * 0.8 for c in col))        # Vorderschirm
    m.box((-hr * 1.50, -hr * 0.74, hr * 0.10), (-hr * 0.70, hr * 0.74, hr * 0.19), tuple(c * 0.8 for c in col))      # Nackenschirm
    m.revolve([(hr * 1.085, hr * 0.26), (hr * 1.10, hr * 0.31), (hr * 1.085, hr * 0.36)], 24, tuple(c * 0.7 for c in col))
    return m

def pickel_soldat(**kw):
    """Preussisch/wuerttembergisch/saechsischer Infanterist: wie front.soldat, aber mit Pickelhaube (einfache Helmvariante)."""
    f = front.soldat(muetze=False, **kw); I.add(f, pickelhaube(f.hr), f.Hd); return f

def gepaeck(f, gewehr=True):
    """Tornister mit Mantelrolle; Gewehr umgehaengt (senkrecht am Ruecken)."""
    ge = Geo(); ge.box((-0.16, -0.17, 0.98), (-0.02, 0.17, 1.38), (0.36, 0.28, 0.18)); ge.box((-0.2, -0.2, 1.38), (-0.02, 0.2, 1.47), (0.40, 0.40, 0.36))
    if gewehr: I.limb(ge, (-0.20, -0.20, 0.62), (-0.13, -0.17, 1.86), 0.026, 0.016, (0.24, 0.16, 0.10), 6)
    I.add(f, ge, np.eye(4)); return f

def spur(keys, t):
    """Wie gemein.fahrt, gibt aber die sieben Werte zurueck (zum Mischen mit bewegten Zielen)."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
    D = (V[1:] - V[:-1]) / (T[1:] - T[:-1])[:, None]; M = np.zeros_like(V); m = (V[2:] - V[:-2]) / (T[2:] - T[:-2])[:, None]
    M[1:-1] = np.where(D[:-1] * D[1:] > 0, np.sign(m) * np.minimum(np.abs(m), 3.0 * np.minimum(np.abs(D[:-1]), np.abs(D[1:]))), 0.0)       # kein Ueberschwingen
    h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * h * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * h * M[i + 1]; v[3] = math.exp(v[3]); return v
def mischen(a, b, u):
    a = np.array(a, float); b = np.array(b, float); v = a + (b - a) * u; v[3] = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * u); return v
def kamera(v): return Cam(v[:3], v[3], v[4], v[5], v[6])

def _env(saz, sel, sun, sky, gnd, fogc, zen, wolke):
    return dict(sunDir=np.array(richtung(saz, sel)), sunCol=np.array(sun), skyCol=np.array(sky), gndCol=np.array(gnd), fogCol=np.array(fogc), zenith=np.array(zen), wolke=wolke)
TAG = _env(215, 28, (1.00, 0.95, 0.85), (0.50, 0.55, 0.64), (0.30, 0.30, 0.30), (0.74, 0.78, 0.84), (0.42, 0.52, 0.70), 0.7)
ABEND = _env(250, 10, (1.12, 0.88, 0.64), (0.44, 0.47, 0.60), (0.25, 0.23, 0.23), (0.88, 0.62, 0.42), (0.26, 0.34, 0.56), 0.45)
NACHT = _env(270, 12, (0.85, 0.42, 0.16), (0.20, 0.26, 0.42), (0.07, 0.08, 0.12), (0.035, 0.04, 0.065), (0.012, 0.018, 0.04), 0.0)
DAEMMER = _env(125, 22, (0.14, 0.15, 0.17), (0.58, 0.61, 0.68), (0.36, 0.37, 0.40), (0.56, 0.59, 0.64), (0.52, 0.55, 0.60), 0.0)
NEBEL = _env(140, 26, (0.10, 0.10, 0.10), (0.60, 0.62, 0.66), (0.34, 0.35, 0.37), (0.70, 0.72, 0.75), (0.64, 0.66, 0.70), 0.0)
SCHAU = _env(140, 32, (0.80, 0.76, 0.68), (0.52, 0.55, 0.62), (0.30, 0.30, 0.31), (0.72, 0.75, 0.80), (0.56, 0.62, 0.72), 0.35)
ABEND2 = _env(243, 12, (1.15, 0.80, 0.52), (0.44, 0.48, 0.62), (0.24, 0.23, 0.24), (0.84, 0.68, 0.56), (0.30, 0.40, 0.64), 0.6)
LICHT = [(370.8, TAG, 0.00012), (373.0, TAG, 0.0004), (378.0, TAG, 0.0005), (380.0, ABEND, 0.0008), (383.94, ABEND, 0.0008), (383.95, NACHT, 0.0030), (394.4, NACHT, 0.0030), (394.75, DAEMMER, 0.8), (395.1, DAEMMER, 0.8), (395.7, DAEMMER, 0.05),
         (401.0, DAEMMER, 0.05), (403.6, SCHAU, 0.00015), (418.8, SCHAU, 0.00015), (421.3, NEBEL, 0.05), (427.6, NEBEL, 0.05), (430.2, NEBEL, 0.016), (441.0, NEBEL, 0.016), (444.0, NEBEL, 0.011), (453.6, NEBEL, 0.011), (456.0, ABEND2, 0.0006), (466.7, ABEND2, 0.0006)]
T_NACHT = (383.95, 394.95); Y_SCHNITT = -118.0; ZS = 1.8

def teilen(d, yc):
    """Netzdaten an y = yc in Nord- und Suedteil trennen (nach Dreiecksmitte)."""
    T = np.asarray(d, np.float32).reshape(-1, 3, 10); m = T[:, :, 1].mean(1) >= yc; return T[m].reshape(-1, 10), T[~m].reshape(-1, 10)

class Gefecht:
    K = 12; NP = 32
    def __init__(self, R):
        self.R = R; self.r = np.random.default_rng(2910); self._abschnitt = None
        self._gelaende(); self._welt(); self._figuren(); self._truppen(); self._geraet(); self._linien()

    # ------------------------------------------------------------------------------------------- Gelaende
    def farbe(self, X, Y):
        """Herbstfelder in Schlaegen (Stoppel, Wiese, Acker, Rueben); das Tabakfeld als dunkle Erde."""
        i = np.floor((X + 0.3 * Y) / 150.0); j = np.floor((Y - 0.22 * X) / 95.0); hsh = np.modf(np.abs(np.sin(i * 127.1 + j * 311.7) * 43758.5453))[0]
        cols = np.array([(0.56, 0.50, 0.29), (0.33, 0.42, 0.21), (0.34, 0.27, 0.19), (0.25, 0.37, 0.20), (0.48, 0.46, 0.26), (0.30, 0.38, 0.19)]); C = cols[np.minimum((hsh * 6).astype(int), 5)]
        b = _rausch(X + 300, Y - 100, 40.0, 62); c = _rausch(X, Y, 9.0, 63); C = C * (0.86 + 0.18 * b + 0.10 * c)[..., None]
        tb = ((X > TABAK[0] - 3) & (X < TABAK[1] + 3) & (Y > TABAK[2] - 3) & (Y < TABAK[3] + 3))[..., None]; C = np.where(tb, np.array((0.30, 0.25, 0.17)) * (0.9 + 0.2 * c)[..., None], C)
        return C
    def _gelaende(self):
        st = 6.0; X, Y = np.meshgrid(np.arange(-1100.0, 2300.1, st), np.arange(-700.0, 700.1, st)); Z = hoehe(X, Y); P = np.stack([X, Y, Z], -1); C = self.farbe(X, Y)
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        F = 60000.0; cr = (0.36, 0.38, 0.22)
        for (a, b, c_, d_, z) in (((-F, -F), (F, -F), (F, -700), (-F, -700), 8.0), ((-F, 700), (F, 700), (F, F), (-F, F), 8.0), ((-F, -700), (-1100, -700), (-1100, 700), (-F, 700), 36.0), ((2300, -700), (F, -700), (F, 700), (2300, 700), 9.0)):
            g.quads([[(*a, z - 4), (*b, z - 4), (*c_, z - 4), (*d_, z - 4)]], cr)
        dn, ds = teilen(g.data(), Y_SCHNITT); self.m_gel = self.R.mesh(dn); self.m_gel_s = self.R.mesh(ds)
        w = Geo(); xs = np.arange(-1100.0, 2300.1, 6.0); zt = hoehe(xs, Y_SCHNITT); c1 = np.array((0.50, 0.41, 0.27)); c2 = np.array((0.22, 0.18, 0.14)); hum = np.array((0.20, 0.17, 0.11))
        for (o0, o1, ca, cb) in ((0.0, -0.8, hum, hum), (-0.8, None, c1, c2)):
            za = zt + o0; zb = (zt + o1) if o1 is not None else np.full_like(zt, -40.0); P_ = np.stack([np.stack([xs[:-1], np.full(len(xs) - 1, Y_SCHNITT), zb[:-1]], 1), np.stack([xs[1:], np.full(len(xs) - 1, Y_SCHNITT), zb[1:]], 1), np.stack([xs[1:], np.full(len(xs) - 1, Y_SCHNITT), za[1:]], 1), np.stack([xs[:-1], np.full(len(xs) - 1, Y_SCHNITT), za[:-1]], 1)], 1)
            w.tris(np.concatenate([P_[:, [0, 1, 2]], P_[:, [0, 2, 3]]]), np.concatenate([np.tile(np.stack([cb, cb, ca])[None], (len(P_), 1, 1)), np.tile(np.stack([cb, ca, ca])[None], (len(P_), 1, 1))]))
        self.m_wand = self.R.mesh(w)
        k = Geo(); hz = lambda az: 16.0 + 26.0 * float(_rausch(np.array(az * 30.0), np.array(0.0), 37.0, 71)) + 14.0 * float(_rausch(np.array(az * 30.0), np.array(5.0), 9.0, 72))
        heimat.kamm(k, (600.0, 0.0), 2900.0, 0, 360, hz, (0.30, 0.33, 0.20), col_oben=(0.36, 0.33, 0.18), n=360, fuss=-10.0); self.m_kamm = self.R.mesh(k)
        self.m_decke = self.R.mesh(heimat.wolken(11, 150, 0.45, 1.9))

    # ------------------------------------------------------------------------------------------- feste Dinge
    def _welt(self):
        R = self.R; r = self.r; g = Geo(); weg = (0.50, 0.44, 0.34)
        def band(L, b, col, dz=0.10):                                                                   # Weg: Streifen auf dem Gelaende
            L = np.asarray(L, float); t = np.gradient(L, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); n = np.stack([-t[:, 1], t[:, 0]], 1); A = L + n * b / 2; B = L - n * b / 2
            PA = np.concatenate([A, (hoehe(A[:, 0], A[:, 1]) + dz)[:, None]], 1); PB = np.concatenate([B, (hoehe(B[:, 0], B[:, 1]) + dz)[:, None]], 1)
            c = np.asarray(col) * (0.92 + 0.16 * _rausch(L[:, 0], L[:, 1], 7.0, 81))[:, None]; cq = (c[:-1] + c[1:]) / 2
            g.quads(np.stack([PB[:-1], PB[1:], PA[1:], PA[:-1]], 1), cq)
        xs = np.arange(-1100.0, 2300.1, 3.0); band(np.stack([xs, yr(xs)], 1), 5.5, weg)
        ys = np.arange(-420.0, 420.1, 3.0); band(np.stack([np.full_like(ys, -470.0) + 12.0 * np.sin(ys / 200.0), ys], 1), 5.0, weg, 0.14)                 # Querstrasse im Dorf (Kreuzung)
        self.gabel = np.array((1700.0, float(yr(1700.0)))); self.weg_dir = np.array((math.cos(math.radians(52)), math.sin(math.radians(52))))                   # Feldweg, auf den die Kueche geraet
        s_ = np.arange(0.0, 700.0, 3.0); band(self.gabel[None] + s_[:, None] * self.weg_dir[None], 3.2, (0.44, 0.38, 0.28), 0.14)
        # Baeume (Herbst), Pappeln an der Strasse (Nordseite)
        def baumnetz(col):
            b = Geo(); I.limb(b, (0, 0, -0.5), (0, 0, 4.0), 0.26, 0.17, (0.27, 0.20, 0.14), 7); b.sphere((0, 0, 6.2), 3.3, col, 0.0, 10, 7); b.sphere((1.5, 0.8, 5.0), 2.2, tuple(c * 0.9 for c in col), 0.0, 8, 6); return b
        arten = [baumnetz(c) for c in ((0.62, 0.42, 0.15), (0.52, 0.48, 0.18), (0.27, 0.36, 0.17), (0.66, 0.52, 0.18))]
        P = [[] for _ in arten]; n = 0
        while n < 330:
            x, y = r.uniform(-1080, 2280), r.uniform(-680, 680)
            if abs(y - float(yr(x))) < 10 or (-430 < x < 540 and -240 < y < 170) or (1540 < x < 1900 and -110 < y < 260) or (860 < x < 1060 and -80 < y < 60): continue
            if (x - self.gabel[0]) * self.weg_dir[1] - (y - self.gabel[1]) * self.weg_dir[0] > -14 and abs((x - self.gabel[0]) * self.weg_dir[1] - (y - self.gabel[1]) * self.weg_dir[0]) < 14 and x > 1690: continue
            P[int(r.integers(len(arten)))].append((x, y, float(hoehe(x, y)))); n += 1
        for a, p in zip(arten, P): p = np.array(p); kopien(g, a, p, r.uniform(0.75, 1.3, len(p)), r.uniform(0.85, 1.12, (len(p), 3)))
        pap = Geo(); I.limb(pap, (0, 0, -0.5), (0, 0, 5.0), 0.22, 0.14, (0.27, 0.20, 0.14), 7); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.50, 0.47, 0.17), 0.0, 10, 8); I.add(pap, s_, I.tr(0, 0, 10.0) @ I.sc(1.5, 1.5, 6.5))
        px_ = np.concatenate([np.arange(470.0, 880.0, 26.0), np.arange(1080.0, 1560.0, 26.0), np.arange(-330.0, -40.0, 26.0)]); kopien(g, pap, np.stack([px_, yr(px_) + 7.5, hoehe(px_, yr(px_) + 7.5)], 1), r.uniform(0.85, 1.15, len(px_)), r.uniform(0.88, 1.1, (len(px_), 3)))
        # Hecken in der Senke
        heck = Geo(); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.20, 0.30, 0.14), 0.0, 7, 5); I.add(heck, s_, I.tr(0, 0, 0.8) @ I.sc(1.2, 1.2, 1.15)); H_ = []
        for (xa, ya, xb, yb) in ((-105, -330, -95, -150), (-100, -110, -108, 60), (-98, 100, -90, 330), (-25, -300, -30, -40), (-32, 20, -24, 260), (55, -340, 48, -170), (50, -130, 58, 90), (52, 130, 60, 340), (125, -250, 118, -30), (120, 30, 128, 280),
                                 (-105, -150, 55, -170), (-30, 60, 50, 90), (-100, 250, 60, 235), (50, -20, 125, -30), (-30, -40, 50, -45)):
            nn = int(math.hypot(xb - xa, yb - ya) / 1.5)
            for u in np.linspace(0, 1, nn):
                x, y = xa + (xb - xa) * u + r.uniform(-0.25, 0.25), ya + (yb - ya) * u + r.uniform(-0.25, 0.25)
                if abs(y - float(yr(x))) > 5: H_.append((x, y, float(hoehe(x, y))))
        H_ = np.array(H_); kopien(g, heck, H_, r.uniform(0.8, 1.25, len(H_)), r.uniform(0.8, 1.2, (len(H_), 3)))
        # Gehoefte in der Senke: Wohnhaus, Scheune, Hofmauer
        zie = (0.60, 0.36, 0.28); dach = (0.52, 0.25, 0.17); self.hoefe = []
        for (hx, hy, an) in ((10.0, 150.0, 10.0), (-65.0, -150.0, 80.0), (85.0, -95.0, 0.0), (0.0, -260.0, 95.0), (85.0, 300.0, 20.0), (-70.0, 205.0, 100.0)):
            z = float(hoehe(hx, hy)); ort.haus(g, hx, hy, z, 8.0, 15.0, 3.6, an, np.array(zie) * r.uniform(0.9, 1.1), dach, fenster=True, r=None, seiten=True)
            c, s = math.cos(math.radians(an)), math.sin(math.radians(an)); bx, by = hx + 16 * c - 4 * s, hy + 16 * s + 4 * c; ort.haus(g, bx, by, float(hoehe(bx, by)), 9.0, 19.0, 4.4, an + 90.0, (0.40, 0.30, 0.20), (0.40, 0.30, 0.20) if r.random() < 0.5 else dach, fenster=False)
            self.hoefe.append((hx, hy, z + 6.0))
        # Dorf Gheluvelt: Haeuser an der Strasse und an der Querstrasse, Kirche
        putz = ((0.78, 0.72, 0.60), (0.62, 0.38, 0.30), (0.70, 0.46, 0.34), (0.84, 0.80, 0.70))
        for x in np.arange(-690.0, -355.0, 15.0):
            for sd in (1, -1):
                if abs(x + 470.0) < 10 or r.random() < 0.12: continue
                y = float(yr(x)) + sd * (11.0 + r.uniform(0, 2.5)); ort.haus(g, x, y, float(hoehe(x, y)), r.uniform(7, 9.5), r.uniform(9, 12), r.uniform(3.4, 6.2), 0.0 if sd < 0 else 180.0, np.array(putz[int(r.integers(4))]) * r.uniform(0.9, 1.06), dach, fenster=True, r=None, seiten=True)
        for y in np.arange(-300.0, 300.1, 16.0):
            for sd in (1, -1):
                if abs(y - float(yr(-470.0))) < 22 or r.random() < 0.2: continue
                x = -470.0 + 12.0 * math.sin(y / 200.0) + sd * (11.0 + r.uniform(0, 2.5)); ort.haus(g, x, y, float(hoehe(x, y)), r.uniform(7, 9.5), r.uniform(9, 12), r.uniform(3.4, 5.6), 90.0 if sd < 0 else -90.0, np.array(putz[int(r.integers(4))]) * r.uniform(0.9, 1.06), dach, fenster=True, r=None, seiten=True)
        kx, ky = -525.0, 52.0; kz = float(hoehe(kx, ky)); ort.haus(g, kx, ky, kz, 13.0, 30.0, 9.0, 90.0, (0.62, 0.52, 0.44), (0.30, 0.30, 0.34), fenster=False)
        g.box((kx + 15.0, ky - 3.6, kz - 1.5), (kx + 22.2, ky + 3.6, kz + 24.0), (0.60, 0.50, 0.42)); g.revolve([(5.2, 0.0), (0.05, 15.0)], 4, (0.30, 0.30, 0.34), 0.0, (kx + 18.6, ky, kz + 24.0), smooth=False)
        self.dorf = (-450.0, 0.0, float(hoehe(-450.0, 0.0)) + 10.0); self.kirche = (kx + 18.6, ky, kz + 36.0)
        # Tabakfeld: Reihen grosser Stauden (Nord–Sued), dazwischen britische Berufssoldaten, liegend, Front nach Osten
        st = Geo(); s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.30, 0.40, 0.16), 0.0, 6, 4); I.add(st, s_, I.tr(0, 0, 0.40) @ I.sc(0.33, 0.33, 0.42)); I.add(st, s_, I.tr(0, 0, 0.85) @ I.sc(0.23, 0.23, 0.32))
        xs = np.arange(TABAK[0], TABAK[1] - 2.5, 2.6); ys = np.arange(TABAK[2], TABAK[3] + 0.1, 1.0); XX, YY = np.meshgrid(xs, ys); XX = XX.ravel() + r.uniform(-0.12, 0.12, XX.size); YY = YY.ravel() + r.uniform(-0.15, 0.15, YY.size)
        kopien(g, st, np.stack([XX, YY, hoehe(XX, YY)], 1), r.uniform(0.75, 1.15, XX.size), np.stack([r.uniform(0.8, 1.15, XX.size), r.uniform(0.85, 1.15, XX.size), r.uniform(0.7, 1.0, XX.size)], 1))
        b = Geo(); self.briten = []
        for i in range(34):
            x = TABAK[1] + 2.2 + 1.9 * (i % 2) + r.uniform(-0.2, 0.2); y = TABAK[2] + 3.0 + i * 2.2; z = float(hoehe(x, y))
            f = front.soldat(deutsch=False, h=r.uniform(1.70, 1.80), arms=((2.75, 0.25), (2.85, 0.35)), nod=-0.55); gw = Geo(); I.limb(gw, (0.05, -0.10, 1.25), (0.16, -0.06, 2.45), 0.03, 0.016, (0.26, 0.17, 0.10), 6); I.add(f, gw, np.eye(4))
            I.add(b, f, I.tr(x - 1.0, y, float(hoehe(x - 1.0, y)) + 0.16) @ I.ry(math.pi / 2 + math.atan((float(hoehe(x - 1.0, y)) - float(hoehe(x + 0.7, y))) / 1.7))); self.briten.append((x + 1.45, y - 0.06, z + 0.30))
        self.m_brit = R.mesh(b); self.briten = np.array(self.briten); self.tabak = ((TABAK[0] + TABAK[1]) / 2, (TABAK[2] + TABAK[3]) / 2, float(hoehe(-245.0, -60.0)))
        # Graeber am Weg: frischer Erdhuegel, Holzkreuz, darauf ein Helm
        helm = pickelhaube(0.125, (0.16, 0.16, 0.15)); self.graeber = []
        for i in range(8):
            x = GRAB_X - 26.0 + i * 7.2 + r.uniform(-0.6, 0.6); y = float(yr(x)) - 6.6 + r.uniform(-0.5, 0.5); z = float(hoehe(x, y)); e = Geo(); e.sphere((0, 0, 0), 1.0, np.array((0.36, 0.27, 0.18)) * r.uniform(0.9, 1.1), 0.0, 10, 6)
            I.add(g, e, I.tr(x, y, z) @ I.sc(1.15, 0.55, 0.30)); kx_ = x - 1.25; g.box((kx_ - 0.045, y - 0.045, z - 0.2), (kx_ + 0.045, y + 0.045, z + 1.15), (0.50, 0.40, 0.26)); g.box((kx_ - 0.04, y - 0.36, z + 0.72), (kx_ + 0.04, y + 0.36, z + 0.81), (0.50, 0.40, 0.26))
            I.add(g, helm, I.tr(kx_, y, z + 1.15 - 0.03) @ I.rz(r.uniform(-2.6, -1.4)) @ I.ry(r.uniform(-0.12, 0.12))); self.graeber.append((kx_, y, z + 1.2))
        dn, ds = teilen(g.data(), Y_SCHNITT); self.m_welt = R.mesh(dn); self.m_welt_s = R.mesh(ds)
        # Windmuehle (Turmmuehle, gemauert), Fluegel nach Osten; Luken nach Suedosten
        m = Geo(); mx, my = MUEHLE; mz = float(hoehe(mx, my)); m.revolve([(4.3, -1.5), (4.1, 0.0), (2.9, 11.0)], 16, (0.66, 0.58, 0.50), 0.0, (mx, my, mz)); m.revolve([(3.15, 11.0), (2.6, 12.6), (0.1, 14.2)], 16, (0.26, 0.24, 0.24), 0.0, (mx, my, mz))
        fl = Geo(); nab = np.array((3.5, 0.0, 11.6)); I.limb(fl, (1.0, 0, 11.6), tuple(nab), 0.22, 0.18, (0.25, 0.20, 0.15), 8)
        for q in range(4):
            a = math.radians(28.0 + 90.0 * q); d = np.array((0.0, math.cos(a), math.sin(a))); e = np.array((0.0, -math.sin(a), math.cos(a))); I.limb(fl, tuple(nab), tuple(nab + d * 10.5), 0.11, 0.07, (0.30, 0.24, 0.17), 6)
            for u in np.arange(2.2, 10.4, 0.8): I.limb(fl, tuple(nab + d * u), tuple(nab + d * u + e * 1.9), 0.035, 0.035, (0.34, 0.27, 0.19), 4)
            I.limb(fl, tuple(nab + d * 2.2 + e * 1.9), tuple(nab + d * 10.2 + e * 1.9), 0.04, 0.04, (0.34, 0.27, 0.19), 4)
        I.add(m, fl, I.tr(mx, my, mz) @ I.rz(-math.radians(125.0)))
        self.luken = []
        for (az_, zz) in ((133.0, 4.2), (152.0, 7.6)):
            rr = 4.1 - 1.2 * zz / 11.0 + 0.04; a = math.radians(az_); p = np.array((mx + math.sin(a) * rr, my + math.cos(a) * rr, mz + zz)); t_ = np.array((math.cos(a), -math.sin(a), 0.0)); o_ = np.array((math.sin(a), math.cos(a), 0.0))
            m.quads([[p - t_ * 0.5 - (0, 0, 0.45), p + t_ * 0.5 - (0, 0, 0.45), p + t_ * 0.5 + (0, 0, 0.45), p - t_ * 0.5 + (0, 0, 0.45)]], (0.05, 0.05, 0.06)); self.luken.append(p + o_ * 0.5)
        self.m_muehle = R.mesh(m); self.muehle = (mx, my, mz + 7.0)
        # Feuerschein im Westen (Nachtmarsch): leuchtendes Band am Horizont + dunkle Umrisse davor
        f = Geo(); c0 = np.array((GRAB_X, 0.0)); A = np.radians(np.linspace(222, 318, 140)); RR = 2500.0; T_ = []; C_ = []
        st_ = lambda az: 0.22 + 0.78 * math.exp(-((az - 264) / 15.0) ** 2) + 0.6 * math.exp(-((az - 292) / 11.0) ** 2) + 0.5 * math.exp(-((az - 240) / 10.0) ** 2)
        for i in range(len(A) - 1):
            Pq = []; Cq = []
            for a in (A[i], A[i + 1]):
                s = st_(math.degrees(a)); x, y = c0[0] + math.sin(a) * RR, c0[1] + math.cos(a) * RR; Pq.append(((x, y, -10.0), (x, y, 30.0 + 90.0 * s), (x, y, 120.0 + 330.0 * s))); Cq.append((np.array((1.0, 0.42, 0.10)) * s, np.array((0.55, 0.15, 0.04)) * s, np.array(NACHT["fogCol"]) * 0.6))
            for lv in (0, 1):
                T_ += [[Pq[0][lv], Pq[1][lv], Pq[1][lv + 1]], [Pq[0][lv], Pq[1][lv + 1], Pq[0][lv + 1]]]; C_ += [[Cq[0][lv], Cq[1][lv], Cq[1][lv + 1]], [Cq[0][lv], Cq[1][lv + 1], Cq[0][lv + 1]]]
        f.tris(np.array(T_), np.array(C_)); self.m_feuer = R.mesh(f)
        u = Geo(); q = np.random.default_rng(5)
        for i in range(150):
            a = math.radians(q.uniform(224, 316)); d = 2350.0; x, y = c0[0] + math.sin(a) * d, c0[1] + math.cos(a) * d; w = q.uniform(14, 34); h_ = q.uniform(14, 38) * (1.6 if i % 9 == 0 else 1.0); u.box((x - 3, y - w / 2, -10), (x + 3, y + w / 2, h_), (0.012, 0.012, 0.016))
            if i % 3 == 0: u.sphere((x, y + w, h_ * 0.9), q.uniform(16, 30), (0.012, 0.014, 0.016), 0.0, 8, 6)
            if i % 25 == 3: u.box((x - 3, y - 5, 0), (x + 3, y + 5, 95.0), (0.012, 0.012, 0.016)); u.revolve([(8.0, 0.0), (0.1, 50.0)], 4, (0.012, 0.012, 0.016), 0.0, (x, y, 95.0), smooth=False)
        self.m_umriss = R.mesh(u)

    # ------------------------------------------------------------------------------------------- Figuren (Exemplar-Netze)
    def _figuren(self):
        R = self.R; N = 260; leer = np.zeros((N, 7), np.float32); self.schritt = I.zyklus(None, "walk", 1.74)
        self.gang_b = []; self.gang_p = []
        for k in range(self.NP):
            self.gang_b.append(R.mesh(heimat.gedreht(gepaeck(front.soldat(h=1.74, walk=k / self.NP, lean=0.10, nod=0.06)), math.pi), instances=leer))
            self.gang_p.append(R.mesh(heimat.gedreht(gepaeck(pickel_soldat(h=1.74, walk=k / self.NP, lean=0.10, nod=0.02)), math.pi), instances=leer))
        self.kipp = []                                                                                 # 0 = liegt (Kopf nach Westen, Gesicht zum Boden) ... K-1 = steht
        for k in range(self.K):
            u = k / (self.K - 1); a = 2.7 * (1 - u) + 0.15 * u; f = gepaeck(front.soldat(h=1.74, arms=((a, 0.3), (a + 0.1, 0.35)), nod=-0.5 * (1 - u) + 0.06 * u, lean=0.10 * u))
            g = Geo(); I.add(g, f, I.tr(0, 0, 0.17 * (1 - u)) @ I.ry(-(math.pi / 2 - 0.13) * (1 - u)) @ I.rz(math.pi)); self.kipp.append(R.mesh(g, instances=leer))   # liegend: Kopf hangaufwaerts (die Haenge steigen hier nach Westen)
        self.ziel = []                                                                                 # Lager: Gewehr hochreissen (Front nach Norden)
        for k in range(8):
            u = k / 7.0; a = 0.5 + 1.75 * u; f = front.soldat(h=1.74, arms=((a, 0.25), (a, 0.5)), nod=-0.25 - 0.3 * u, lean=-0.08 * u); d = np.array((math.sin(a), 0.0, -math.cos(a))); s0 = np.array((0.06, -0.16, 1.40)); gw = Geo()
            I.limb(gw, tuple(s0 - d * 0.15), tuple(s0 + d * 1.15), 0.03, 0.017, (0.26, 0.17, 0.10), 6); I.add(f, gw, np.eye(4)); self.ziel.append(R.mesh(heimat.gedreht(f, math.pi / 2), instances=leer))
        self.muendung = np.array((0.16, 0.06 + math.sin(2.25) * 1.15, 1.40 - math.cos(2.25) * 1.15))  # Muendung bei erhobenem Gewehr (Front Norden)
        self.sitz = R.mesh(heimat.gedreht(front.soldat(h=1.74, sit=True, seat=0.14, legs_fwd=0.3, arms=((0.5, 1.2), (0.5, 1.2)), nod=0.3), 0.5), instances=leer)
        b = Geo(); b.sphere((0, 0, 0), 1.0, (1.0, 0.80, 0.42), 3.0, 8, 6); self.m_blitz = R.mesh(b, instances=np.zeros((400, 7), np.float32)); self.m_blitz1 = R.mesh(b)
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.80, 0.80, 0.82), 0.0, 10, 7); self.m_dampf = R.mesh(d)

    def _truppen(self):
        r = np.random.default_rng(1914)
        # Lager des Vortags: lockerer Haufen suedlich der Strasse
        cx = LAGER_X; cy = float(yr(cx)) - 46.0; gx, gy = np.meshgrid(np.arange(-42.0, 42.1, 4.4), np.arange(-18.0, 18.1, 3.6)); n = gx.size
        x = cx + gx.ravel() + r.uniform(-1.3, 1.3, n); y = cy + gy.ravel() + r.uniform(-1.1, 1.1, n); self.lager = dict(x=x, y=y, z=hoehe(x, y), gr=r.uniform(0.95, 1.04, n), los=r.random(n), ph=r.random(n), per=r.uniform(1.7, 3.1, n), tint=np.clip(1 + r.normal(0, 0.04, (n, 3)), 0.9, 1.1))
        self.lager_mitte = (cx, cy, float(hoehe(cx, cy)))
        s = Geo()
        for xx, yy, zz in zip(x, y, self.lager["z"]): s.box((xx - 0.2, yy - 0.2, zz), (xx + 0.2, yy + 0.2, zz + 1.7), (0, 0, 0))
        self.m_lagerschatten = self.R.mesh(s)
        # Marschkolonne (Nacht): 4 breit, 56 Reihen, nach Westen
        a, b = np.meshgrid(np.arange(56), np.arange(4)); n = a.size; self.kol = dict(dx=a.ravel() * 1.3 + r.uniform(-0.06, 0.06, n), dy=(b.ravel() - 1.5) * 0.95 + r.uniform(-0.05, 0.05, n), gr=r.uniform(0.95, 1.04, n))
        def weg1(tau): return 1.2 * tau + 7.0 * (1.0 - np.exp(-tau / 5.0))                             # erst im Laufschritt, dann langsamer
        def weg2(tau): return 1.3 * tau
        def trupp(x0, y0, t_auf, tf, weg, seed):
            q = np.random.default_rng(seed); n = len(x0); return dict(x0=np.asarray(x0, float), y0=np.asarray(y0, float), gr=q.uniform(0.95, 1.04, n), t_auf=np.asarray(t_auf, float), tf=np.asarray(tf, float), weg=weg, tint=np.clip(1 + q.normal(0, 0.04, (n, 3)), 0.9, 1.1))
        # B1 = das Regiment hinter dem Huegel: 4 Reihen zu 60 Mann, liegen bis ~426,3
        j, i = np.meshgrid(np.arange(60), np.arange(4)); n = j.size; x0 = 334.0 + 7.0 * i.ravel() + r.uniform(-0.8, 0.8, n); y0 = -110.0 + 3.0 * j.ravel() + r.uniform(-0.5, 0.5, n)
        t_auf = 426.25 + r.uniform(0.0, 1.0, n); los = r.random(n); tf = np.where(los < 0.11, r.uniform(430.0, 437.5, n), np.where(los < 0.21, r.uniform(451.95, 453.3, n), 1e9))
        self.iw = 3; t_auf[self.iw] = 426.5; tf[self.iw] = 1e9; self.B1 = trupp(x0, y0, t_auf, tf, weg1, 1); self.B1["gr"][self.iw] = 0.99
        # B2 = Maenner, die vor dem Tabakfeld aus dem Nebel kommen
        n = 48; x0 = r.uniform(-152.0, -112.0, n); y0 = r.uniform(-112.0, -8.0, n); tf = np.where(r.random(n) < 0.4, r.uniform(435.6, 438.6, n), 1e9); self.B2 = trupp(x0, y0, np.full(n, -1e9), tf, weg2, 2); self.B2["start"] = 430.0
        # P = Wuerttemberger und Sachsen (Pickelhaube), ruecken von hinten (Osten) nach
        j, i = np.meshgrid(np.arange(44), np.arange(4)); n = j.size; x0 = 378.0 + 6.5 * i.ravel() + r.uniform(-0.7, 0.7, n); y0 = -100.0 + 3.6 * j.ravel() + r.uniform(-0.6, 0.6, n)
        self.P = trupp(x0, y0, np.full(n, -1e9), np.full(n, 1e9), weg2, 3); self.P["start"] = 438.0
        x, y, z, _, _, _ = self.stand(self.B1, 398.0); self.wenzl = (float(x[self.iw]) - 1.5, float(y[self.iw]), float(hoehe(x[self.iw] - 1.5, y[self.iw])) + 0.42)
        f = gepaeck(front.soldat(wenzl=True, h=1.72, arms=((2.35, 1.0), (2.45, 1.0)), nod=-1.0)); g = Geo(); sl = math.atan((float(hoehe(x[self.iw] - 1.7, y[self.iw])) - float(z[self.iw])) / 1.7); I.add(g, f, I.tr(float(x[self.iw]), float(y[self.iw]), float(z[self.iw]) + 0.17) @ I.ry(-(math.pi / 2 - sl)) @ I.rz(math.pi)); self.m_wenzl = self.R.mesh(g)
        # Muetze am Boden (Schlussbild) neben einem der Gefallenen auf dem Huegel
        x, y, z, k, _, _ = self.stand(self.B1, 460.0); lie = np.where(k == 0)[0]; i0 = lie[int(np.argmin(np.abs(y[lie] + 60.0) + np.abs(x[lie] - 300.0)))]
        f = front.soldat(h=1.74); self.muetze_ort = (float(x[i0]) - 2.6, float(y[i0]) - 1.1, float(hoehe(x[i0] - 2.6, y[i0] - 1.1)))
        m = Geo(); hr = f.hr; gr = (0.43, 0.45, 0.42)
        m.revolve([(hr * 0.975, 0.0), (hr * 0.985, hr * 0.36)], 24, gr); m.revolve([(hr * 0.985, hr * 0.36), (hr * 1.05, hr * 0.58), (hr * 1.03, hr * 0.67), (hr * 0.5, hr * 0.73), (0.004, hr * 0.74)], 24, front.FELDGRAU); m.revolve([(hr * 1.045, hr * 0.565), (hr * 1.065, hr * 0.585), (hr * 1.04, hr * 0.605)], 24, front.PASPEL)
        self.m_muetze = (self.R.mesh(m), I.tr(*self.muetze_ort) @ I.tr(0, 0, 0.02) @ I.ry(0.12))

    def stand(self, T, ta):
        """Ort und Zustand eines Trupps zur Zeit ta: x, y, z, Kippstufe k (0 = liegt … K-1 = aufrecht), Schrittphase, Gefallen-Maske."""
        K = self.K; t0 = np.maximum(T["t_auf"] + 0.9, T.get("start", -1e9)); s = T["weg"](np.maximum(ta - t0, 0.0)); gef = ta >= T["tf"]; s = np.where(gef, T["weg"](np.maximum(T["tf"] - t0, 0.0)), s)
        x = T["x0"] - s; y = T["y0"]; u = np.clip((ta - T["t_auf"]) / 0.9, 0, 1); u = np.where(gef, 1 - np.clip((ta - T["tf"]) / 0.75, 0, 1), u); u = u * u * (3 - 2 * u)
        return x, y, hoehe(x, y), np.round(u * (K - 1)).astype(int), np.floor(s / self.schritt * self.NP).astype(int) % self.NP, gef
    def zeichne_trupp(self, T, ta, gang, alpha=1.0):
        R = self.R; x, y, z, k, ph, gef = self.stand(T, ta); inst = np.concatenate([np.stack([x, y, z, T["gr"]], 1), T["tint"]], 1)
        if T is self.B1 and ta < T["t_auf"][self.iw]: inst[self.iw, 3] = 0.0; R.draw(self.m_wenzl)
        for kk in np.unique(k):
            m = k == kk
            if kk < self.K - 1: R.draw(R.instances(self.kipp[kk], inst[m]))
            elif alpha > 0.01:
                for p in np.unique(ph[m]): R.draw(R.instances(gang[p], inst[m & (ph == p)]), alpha=alpha)

    # ------------------------------------------------------------------------------------------- Flugzeug, Feldkueche
    def _geraet(self):
        R = self.R; g = Geo(); lein = (0.78, 0.74, 0.60); holz = (0.42, 0.30, 0.18)
        I.limb(g, (-4.6, 0, 0.55), (2.4, 0, 0.45), 0.22, 0.55, lein, 10); I.limb(g, (2.4, 0, 0.45), (3.1, 0, 0.45), 0.5, 0.3, (0.30, 0.30, 0.32), 10)
        for z in (0.0, 1.75): g.box((0.3, -6.6, z), (2.0, 6.6, z + 0.10), lein)
        for sy in (-5.2, -2.4, 2.4, 5.2):
            for sx in (0.5, 1.8): I.limb(g, (sx, sy, 0.1), (sx, sy, 1.75), 0.035, 0.035, holz, 5)
        g.box((-4.9, -2.0, 0.55), (-3.8, 2.0, 0.62), lein); g.quads([[(-4.9, 0, 0.6), (-3.9, 0, 0.6), (-4.2, 0, 1.7), (-4.9, 0, 1.6)]], lein)
        for sy in (-0.9, 0.9): I.limb(g, (1.2, sy, 0.0), (1.4, sy, -1.0), 0.03, 0.03, holz, 5); I.limb(g, (1.4, sy - 0.07, -1.0), (1.4, sy + 0.07, -1.0), 0.36, 0.36, (0.12, 0.12, 0.12), 12)
        def kreuz(c, u, v, gr, n_):
            c, u, v, n_ = (np.asarray(a, float) for a in (c, u, v, n_)); h = gr / 2
            g.quads([[c - u * h - v * h + n_ * 0.006, c + u * h - v * h + n_ * 0.006, c + u * h + v * h + n_ * 0.006, c - u * h + v * h + n_ * 0.006]], (0.95, 0.95, 0.92), 0.45)
            for (d, e) in ((u, v), (v, u), (-u, v), (-v, u)): g.quads([[c + n_ * 0.014 - e * 0.07 * gr, c + n_ * 0.014 + d * 0.44 * gr - e * 0.22 * gr, c + n_ * 0.014 + d * 0.44 * gr + e * 0.22 * gr, c + n_ * 0.014 + e * 0.07 * gr]], (0.03, 0.03, 0.03))
        for sy in (-4.9, 4.9): kreuz((1.15, sy, 0.0), (1, 0, 0), (0, 1, 0), 1.55, (0, 0, -1)); kreuz((1.15, sy, 1.85), (1, 0, 0), (0, 1, 0), 1.55, (0, 0, 1))
        for sy in (-1, 1): kreuz((-2.2, sy * 0.40, 0.52), (1, 0, 0), (0, 0, 1), 0.62, (0, sy, 0))
        self.m_flug = R.mesh(g); p = Geo(); a = np.linspace(0, 2 * math.pi, 25); p.tris([[(0, 0, 0), (0, math.cos(a[i]) * 1.25, math.sin(a[i]) * 1.25), (0, math.cos(a[i + 1]) * 1.25, math.sin(a[i + 1]) * 1.25)] for i in range(24)], (0.25, 0.22, 0.18)); self.m_prop = R.mesh(p)
        # Feldkueche: zweiraedriger Karren mit Kessel und Schornstein, ein Pferd, Fahrer; 12 Schrittphasen des Pferds
        self.m_kueche = []; eis = (0.20, 0.22, 0.21); fell = (0.34, 0.24, 0.16)
        for k in range(12):
            ph = 2 * math.pi * k / 12; q = Geo(); q.box((-1.0, -0.55, 0.75), (0.7, 0.55, 1.35), (0.30, 0.33, 0.28)); I.limb(q, (-0.35, 0, 1.35), (-0.35, 0, 1.75), 0.46, 0.46, eis, 14); I.limb(q, (-0.35, 0, 1.75), (-0.35, 0, 1.83), 0.48, 0.30, eis, 14)
            I.limb(q, (-0.80, 0, 1.35), (-0.80, 0, 2.75), 0.085, 0.075, (0.10, 0.10, 0.10), 8); I.limb(q, (-0.80, 0, 2.75), (-0.80, 0, 2.83), 0.12, 0.12, (0.10, 0.10, 0.10), 8)
            for sy in (-0.68, 0.68):
                I.limb(q, (-0.2, sy - 0.04, 0.62), (-0.2, sy + 0.04, 0.62), 0.62, 0.62, (0.24, 0.18, 0.12), 14)
                for a_ in np.arange(0, math.pi, math.pi / 4) + ph * 0.5: I.limb(q, (-0.2 - math.cos(a_) * 0.6, sy + 0.05 * np.sign(sy), 0.62 - math.sin(a_) * 0.6), (-0.2 + math.cos(a_) * 0.6, sy + 0.05 * np.sign(sy), 0.62 + math.sin(a_) * 0.6), 0.03, 0.03, (0.34, 0.26, 0.17), 4)
                I.limb(q, (0.7, sy * 0.6, 0.95), (3.1, sy * 0.6, 1.05), 0.03, 0.03, holz, 5)
            I.capsule(q, (1.5, 0, 1.25), (2.9, 0, 1.30), 0.36, 0.33, fell, 12); I.capsule(q, (2.9, 0, 1.40), (3.45, 0, 1.95), 0.20, 0.15, fell, 10); I.capsule(q, (3.4, 0, 1.98), (3.85, 0, 1.80), 0.14, 0.10, fell, 10)
            for (lx, sy, o) in ((1.6, 0.18, 0.0), (1.6, -0.18, math.pi), (2.85, 0.18, math.pi), (2.85, -0.18, 0.0)): sw = 0.32 * math.sin(ph + o); I.limb(q, (lx, sy, 1.05), (lx + sw * 0.5, sy, 0.55), 0.09, 0.07, fell, 6); I.limb(q, (lx + sw * 0.5, sy, 0.55), (lx + sw * 0.75 - 0.08 * max(0.0, math.cos(ph + o)), sy, 0.0), 0.06, 0.05, tuple(c * 0.7 for c in fell), 6)
            I.limb(q, (1.5, 0, 1.3), (1.25, 0, 0.75), 0.05, 0.02, (0.12, 0.10, 0.08), 5)
            I.add(q, front.soldat(h=1.72, sit=True, seat=0.40, arms=((0.9, 0.6), (0.9, 0.6))), I.tr(0.35, 0, 1.0)); self.m_kueche.append(R.mesh(q))

    def flug_ort(self, ta):
        cx, cy, cz = self.lager_mitte; return np.array((cx + 30.0 * (376.9 - ta), cy + 60.0, cz + 40.0 + 0.5 * math.sin(ta * 0.8)))
    def kueche_ort(self, ta):
        s = 14.0 + 1.5 * (ta - 379.0); p = self.gabel + self.weg_dir * s; return np.array((p[0], p[1], float(hoehe(p[0], p[1])) + 0.12)), s

    # ------------------------------------------------------------------------------------------- Linien: Angriffspfeil, Schussbahnen
    def _linien(self):
        R = self.R; r = np.random.default_rng(77)
        xs = np.arange(345.0, -455.1, -4.0); self.pfeil_x = xs; self.pfeil_y = -108.0; self.l_pfeil = R.lines(np.stack([xs, np.full_like(xs, self.pfeil_y), hoehe(xs, self.pfeil_y) + 2.0], 1))
        L = []
        for i in range(9): a = self.luken[i % 2]; x = r.uniform(170, 300); y = -110 + 180 * (i + 0.5) / 9 + r.uniform(-8, 8); L.append(np.array([a, (x, y, float(hoehe(x, y)) + 1.0)]))
        self.l_mg = [R.lines(L[0::3]), R.lines(L[1::3]), R.lines(L[2::3])]
        L = []
        for i, b in enumerate(self.briten): x = b[0] + r.uniform(95, 150); y = b[1] + r.uniform(-14, 14); L.append(np.array([b, (x, y, float(hoehe(x, y)) + 1.1)]))
        self.l_brit = [R.lines(L[0::3]), R.lines(L[1::3]), R.lines(L[2::3])]
        xb, yb, zb, kb, _, _ = self.stand(self.B1, 452.0); xp, yp, zp, _, _, _ = self.stand(self.P, 452.3); ziel = np.where((self.B1["tf"] > 451.0) & (self.B1["tf"] < 1e8))[0]; L = []; self.rueck_blitz = []
        for i in ziel[::2]:
            j = int(np.argmin(np.abs(yp - yb[i]) + 0.05 * np.abs(xp - xp.min()) + r.uniform(0, 6, len(yp)))); a = (xp[j] - 0.8, yp[j] - 0.15, zp[j] + 1.25); L.append(np.array([a, (xb[i], yb[i], zb[i] + 1.15)])); self.rueck_blitz.append(a)
        self.l_rueck = [R.lines(L[0::3]), R.lines(L[1::3]), R.lines(L[2::3])]; self.rueck_blitz = np.array(self.rueck_blitz)

    # ------------------------------------------------------------------------------------------- Licht und Bild
    def licht(self, ta):
        """Licht und Nebel stetig aus der Zeit; gibt (Nebeldichte, Wolkenanteil, Nachtanteil) zurueck."""
        R = self.R; T = [k[0] for k in LICHT]; ta = float(np.clip(ta, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, ta, "right") - 1, 0, len(T) - 2)); u = (ta - T[i]) / (T[i + 1] - T[i]); u = u * u * (3 - 2 * u); a, b = LICHT[i], LICHT[i + 1]
        e = {k: tuple(float(v) for v in (a[1][k] + (b[1][k] - a[1][k]) * u)) for k in ("sunDir", "sunCol", "skyCol", "gndCol", "fogCol", "zenith")}; e["stars"] = 0.0; R.env = e; R.lights = []
        ab = "ost" if ta < T_NACHT[0] else None if ta < 453.2 else "feld"
        if ab != self._abschnitt:
            if ab == "ost": R.sonne([self.m_welt, self.m_lagerschatten], center=(1720.0, 90.0, 12.0), radius=520.0, soft=0.5)
            elif ab == "feld": R.sonne([self.m_welt, self.m_muehle], center=(200.0, 0.0, 20.0), radius=520.0, soft=0.5)
            else: R.sonne(())
            self._abschnitt = ab
        return math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * u), a[1]["wolke"] + (b[1]["wolke"] - a[1]["wolke"]) * u, 1.0 if T_NACHT[0] <= ta < T_NACHT[1] else 0.0

    def bild(self, cam, ta, pfeil=0.0, pfeil_a=0.0):
        R = self.R; fog, wolke, nacht = self.licht(ta); R.shadow(None); zs = self.zs(ta); sued = 1.0 - drei.ramp(ta, 401.7, 402.9) * (1 - drei.ramp(ta, 419.0, 420.2)); R.begin(cam, zs=zs, z0=0.0, fog=fog); fr = int(round(ta * 30)); AMB = tuple(c / 255 for c in drei.AMBER); ROT = (1.0, 0.33, 0.27)
        if wolke > 0.01: e = cam.eye; R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=wolke, lit=0.0, depth_write=False)
        if nacht:
            na = 1.0 - drei.ramp(ta, 394.25, 394.7); R.draw(self.m_feuer, lit=0.0, emis=1.0, alpha=min(0.998, 0.86 + 0.08 * math.sin(ta * 0.9) + 0.05 * math.sin(ta * 2.3 + 1.0)) * na, depth_write=False)
            if na > 0.01: R.draw(self.m_umriss, lit=0.0, alpha=na)
        R.draw(self.m_kamm); R.draw(self.m_gel); R.draw(self.m_welt); R.draw(self.m_muehle); R.draw(self.m_brit)
        if sued >= 0.999: R.draw(self.m_gel_s); R.draw(self.m_welt_s)
        else: R.draw(self.m_wand)
        if ta < T_NACHT[0]:                                                                       # ---- Vortag: Lager, Flugzeug, Feldkueche
            L = self.lager; n = len(L["x"]); inst = np.concatenate([np.stack([L["x"], L["y"], L["z"], L["gr"]], 1), L["tint"]], 1)
            if ta < 378.6:
                u = np.clip((ta - (374.95 + 0.7 * L["los"])) / 0.35, 0, 1); k = np.round(u * 7).astype(int)
                for kk in np.unique(k): R.draw(R.instances(self.ziel[kk], inst[k == kk]))
                tt = (ta - 375.3) / L["per"] + L["ph"]; a = np.where((u >= 1) & (ta < 377.2 + 0.5 * L["los"]), np.clip(1 - (tt % 1.0) / 0.10, 0, 1), 0.0); m = a > 0.02
                if m.any():
                    B = np.stack([L["x"][m] + self.muendung[0], L["y"][m] + self.muendung[1], L["z"][m] + self.muendung[2], 0.08 + 0.20 * a[m], np.ones(m.sum()), np.ones(m.sum()), np.ones(m.sum())], 1); R.draw(R.instances(self.m_blitz, B), lit=0.0)
            else: xe, ye = L["x"] + 25.0, L["y"] + 17.0; R.draw(R.instances(self.sitz, np.concatenate([np.stack([xe, ye, hoehe(xe, ye), L["gr"]], 1), L["tint"]], 1)))
            if 371.5 < ta < 380.0:
                p = self.flug_ort(ta); M = I.place(p[0], p[1], p[2], math.pi); R.draw(self.m_flug, M); R.draw(self.m_prop, M @ I.tr(3.12, 0, 0.45), alpha=0.35)
            if ta > 378.4:
                p, s = self.kueche_ort(ta); ang = math.atan2(self.weg_dir[1], self.weg_dir[0]); R.draw(self.m_kueche[int(s / 2.2 * 12) % 12], I.place(p[0], p[1], p[2], ang))
                sp = np.array((p[0], p[1], p[2])) + np.array((-0.8 * self.weg_dir[0], -0.8 * self.weg_dir[1], 2.9))
                for k in range(9):
                    u = (ta * 0.22 + k / 9.0) % 1.0; R.draw(self.m_dampf, I.place(sp[0] - self.weg_dir[0] * 3.0 * u + 0.25 * math.sin(k * 2.4), sp[1] - self.weg_dir[1] * 3.0 * u + 0.6 * u, sp[2] + 4.0 * u, 0.0, 0.16 + 0.9 * u), alpha=0.42 * (1 - u) * min(1.0, u * 8), lit=0.7, depth_write=False)
        elif nacht:                                                                               # ---- Nachtmarsch
            s = 1.34 * (ta - 384.0); xh = GRAB_X + 44.0 - s; x = xh + self.kol["dx"]; y = yr(x) + self.kol["dy"]; n = len(x); inst = np.concatenate([np.stack([x, y, hoehe(x, y), self.kol["gr"]], 1), np.ones((n, 3))], 1)
            R.draw(R.instances(self.gang_b[int(s / self.schritt * self.NP) % self.NP], inst)); self.spitze = (xh, float(yr(xh)), float(hoehe(xh, yr(xh))) + 1.6)
        else:                                                                                     # ---- Morgen: Huegel, Angriff, die eigenen von hinten, Abend
            leb = 1.0 - drei.ramp(ta, 453.9, 455.3); self.zeichne_trupp(self.B1, ta, self.gang_b, leb)
            if 430.0 < ta < 441.5: self.zeichne_trupp(self.B2, ta, self.gang_b, 1.0)
            if 438.0 < ta and leb > 0.01: self.zeichne_trupp(self.P, ta, self.gang_p, leb)
            if ta > 453.0: R.draw(*self.m_muetze)
            def puls(k, f=1.1): return 0.18 + 0.82 * max(0.0, math.sin(2 * math.pi * (ta * f + k / 3.0))) ** 2
            a = drei.ramp(ta, 428.5, 429.2) * (1 - drei.ramp(ta, 438.6, 439.6))                    # Maschinengewehre in der Muehle
            if a > 0.01:
                for k, ln in enumerate(self.l_mg): R.line(ln, ROT, 2.2, a * puls(k, 1.5), emis=1.6, depth=True)
                for k, p in enumerate(self.luken): R.draw(self.m_blitz1, I.place(p[0], p[1], p[2], 0.0, 0.22 + 0.20 * puls(k * 1.5, 1.5)), lit=0.0, alpha=min(0.998, a))
                b = a * drei.ramp(ta, 433.6, 434.4)
                for k, ln in enumerate(self.l_brit): R.line(ln, ROT, 1.8, b * puls(k, 0.9), emis=1.6, depth=True)
            a = drei.ramp(ta, 451.7, 452.0) * (1 - drei.ramp(ta, 453.4, 454.0))                    # die eigenen schiessen von hinten
            if a > 0.01:
                for k, ln in enumerate(self.l_rueck):
                    R.line(ln, ROT, 2.2, a * puls(k, 1.3), emis=1.6, depth=True); B = self.rueck_blitz[k::3]
                    R.draw(R.instances(self.m_blitz, np.concatenate([B, np.full((len(B), 1), 0.05 + 0.12 * puls(k, 1.3) * a), np.ones((len(B), 3))], 1)), lit=0.0)
            if pfeil > 0 and pfeil_a > 0.01: R.line(self.l_pfeil, AMB, 6.0, pfeil_a, emis=1.3, meters=True, to=pfeil, depth="vorn", vor=0.06)
        if 0.004 < sued < 0.999: R.draw(self.m_gel_s, alpha=sued); R.draw(self.m_welt_s, alpha=sued)

    def zs(self, ta): return 1.0 + (ZS - 1.0) * drei.ramp(ta, 401.6, 403.4) * (1 - drei.ramp(ta, 418.9, 420.6))
    def pfeil_spitze(self, anteil, d=0.0):
        x = 345.0 - 800.0 * min(1.0, max(0.0, anteil)) + d; return (x, self.pfeil_y, (float(hoehe(x, self.pfeil_y)) + 2.0) * ZS)

    def bueste(self, art, px=360):
        """Kopfbild fuer die Gegenueberstellung der Kopfbedeckungen: (klar, im Nebel) als RGBA-Bilder."""
        R = self.R; f = {"b": lambda: front.soldat(h=1.74), "e": lambda: front.soldat(deutsch=False, h=1.74), "p": lambda: pickel_soldat(h=1.74)}[art](); ang = -math.pi / 2 - 0.85; g = Geo(); I.put(g, f, 0, 0, 0, ang); m = R.mesh(g)
        hd = I.place(0, 0, 0, ang) @ np.array([f.head[0], f.head[1], f.head[2], 1.0]); bg = (0.15, 0.18, 0.24)
        R.env = dict(sunDir=richtung(215, 35), sunCol=(0.95, 0.92, 0.86), skyCol=(0.56, 0.60, 0.68), gndCol=(0.34, 0.34, 0.36), fogCol=bg, zenith=bg, stars=0.0); R.lights = []; R.sonne(()); self._abschnitt = "x"; R.shadow(None)
        R.begin(Cam((hd[0], hd[1], hd[2] + 0.07), 1.2, 0.0, 3.0, 22.0), fog=0.0); R.draw(m); a = np.asarray(R.end(None, bloom=0.0, thr=1.0, vig=0.0, fade=1.0)); h, w = a.shape[:2]
        im = Image.fromarray(a[:, (w - h) // 2:(w + h) // 2]).resize((px * drei.QS, px * drei.QS), Image.LANCZOS).convert("RGBA")
        nb = Image.blend(im.filter(ImageFilter.GaussianBlur(2.2 * drei.QS)), Image.new("RGBA", im.size, (178, 184, 191, 255)), 0.66)
        key = id(m[0]); R._vbo.pop(key, None); R._svao.pop(key, None); return im, nb
