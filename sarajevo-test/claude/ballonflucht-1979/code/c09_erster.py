"""Der erste Ballon (10:40-12:37 der Aufnahme), Fassung 3 (Rueckmeldung 5): Rueckfahrt nach Poessneck, Naehen in der Dachkammer
(Zeitstrahl), Verladen bei Nacht, Fahrt nach Sueden (umland.Fahrt: nah, dann Uebersicht), Lichtung, Steinbruch, der Schatten,
alle rennen zum Wagen, die Huelle rutscht vom Haenger, Wohnzimmer (Stoff zu durchlaessig), Ofen, Stoffproben, die drei Stoffe
gross nebeneinander, Fahrt nach Leipzig (Deutschlandkarte ohne Lichter), Einkauf als "Segelclub", der Scheck.
Beim ersten Versuch zeigt die Szene die vier Erwachsenen (der Text sagt nur "they"; wer dabei war, ist nicht belegt).
Einstellungen werden ueberblendet (c08.schnitt), nie ueber Schwarz. Alle Nahszenen sind Sinnbilder und so gekennzeichnet."""
import math, sys, os
from bisect import bisect_right
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
import innen as I, orte, umland as U
import zeit as Z
import welt, blase
from c08_rechnung import Karte, Rechnung, laden, ballen, stapel, verkaeuferin, schnitt, sitz, STOFF1, NOTE_IN, NOTE_MAP, ROOM_ENV, T_HOME

A0, A1 = 640.4, 756.8
C_SEW, C_NIGHT, C_SEW2, C_LOAD, C_MAP, C_KARTE, C_CLEAR, C_QUARRY, C_SHADOW, C_FLEE, C_ROAD, C_LOST = 642.2, 646.5, 649.3, 656.2, 658.7, 662.5, 666.8, 675.8, 682.6, 686.8, 689.5, 694.0
C_ZAUN = 697.6                                  # Rueckmeldung 7 (4:09-4:16): statt noch einmal Wald zwei Alltagsszenen, in denen sie beobachtet werden (C_LOST: Gardine, C_ZAUN: Gartenzaun)
C_ROOM, C_STOVE, C_TEST, C_STOFF, C_MAP2, C_SAIL = 701.9, 708.2, 718.0, 726.8, 736.2, 748.8
VIER = ("peter", "guenter", "doris", "petra")
NOTE_WER = "who took part in the first test is not documented – shown: the four adults"
AM = (1.0, 0.62, 0.18)
SC = 0.8
CLOTH = STOFF1[0]                               # erster Stoff (Farbe angenommen)
TAFT = [(0.70, 0.22, 0.18), (0.20, 0.36, 0.60), (0.80, 0.62, 0.20), (0.24, 0.50, 0.40), (0.78, 0.76, 0.70), (0.52, 0.24, 0.44), (0.84, 0.44, 0.20), (0.30, 0.58, 0.66)]
NIGHT_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.36, 0.52), skyCol=(0.16, 0.19, 0.28), gndCol=(0.04, 0.05, 0.07), stars=1.0)
FIRE = (1.0, 0.52, 0.20)
T_VIER = (744.25, 744.75, 745.25, 745.75)       # "more than four times as far as the border" (743,0–747,5): vier Stuecke nacheinander

# ------------------------------------------------------------------------------------------------ Bausteine
def gores(n_u, n_v, breit=2):
    """Bahnfarben je Feld (n_u, n_v, 3): Streifen laengs, leicht wechselnd (erster Stoff, Farbe angenommen)."""
    C = np.zeros((n_u, n_v, 3), np.float32)
    for j in range(n_v): C[:, j] = np.array(STOFF1[(j // breit) % 2 * 2]) * (0.90 + 0.10 * ((j // breit) % 3) / 2)
    return C

def huelle_breite(x):
    """Halbe Breite der liegenden Huelle x Meter hinter der Oeffnung (zusammengelegt, nicht flach ausgebreitet)."""
    prof = mo.profile(); return 0.50 * np.interp(x, (prof[:, 1] - mo.MOUTH_Z) * SC, prof[:, 0] * SC) + 0.45

def liegende_huelle(n_u=56, n_v=41, seed=5):
    """Die Huelle liegt schlaff am Boden: Oeffnung bei x=0, Scheitel bei x=+19; EIN glattes Netz mit Falten, Bahnen als Tonwerte."""
    from scipy.ndimage import gaussian_filter
    rng = np.random.default_rng(seed); L = mo.ENV_H * SC * 0.97; x = np.linspace(0, L, n_u); w = huelle_breite(x); w[-6:] *= np.linspace(1.0, 0.45, 6); v = np.linspace(-1, 1, n_v)
    X = np.repeat(x[:, None], n_v, 1); Y = w[:, None] * v[None, :]
    fal = 0.10 * np.sin(Y * 3.6 + 1.3 * np.sin(X * 0.8)) + 0.07 * np.sin(X * 2.1 + Y * 1.3) + 0.9 * gaussian_filter(rng.normal(0, 1, X.shape), 2.0)
    Zz = 0.05 + (0.24 + np.clip(fal, -0.16, 0.4)) * (1 - v[None, :] ** 2) ** 0.45
    g = Geo(); I.gitter(g, np.stack([X, Y, Zz], -1), gores(n_u - 1, n_v - 1), 0.10, wrap=False, out=(L / 2, 0, -200.0)); return g

def luftblase(n_u=24, n_v=32):
    """Die Blase heisser Luft an der Oeffnung (halbes Ellipsoid, Einheitsgroesse; wird je Bild skaliert)."""
    a = np.linspace(0.02, math.pi / 2, n_u)[:, None]; b = np.linspace(0, 2 * math.pi, n_v, endpoint=False)[None, :]
    P = np.stack([np.sin(a) * np.cos(b), np.sin(a) * np.sin(b), np.cos(a) * np.ones_like(b)], -1)
    g = Geo(); I.gitter(g, P, gores(n_u - 1, n_v, 2), 0.16, wrap=True, out=(0, 0, -5.0)); return g

def haengende_huelle(sw, n_s=46, n_t=72):
    """Die Huelle haengt schlaff an der Felswand (Scheitel oben bei z=22.6, Oeffnung unten bei z=3.2, Achse x=0, y=0);
    sw = 0..1: die heisse Luft blaeht den unteren Teil etwas auf, die Falten gehen dort auf. Ein glattes Netz, Bahnen als Tonwerte."""
    s = np.linspace(0, 1, n_s); z = 22.6 - 19.4 * s; th = np.linspace(0, 2 * math.pi, n_t, endpoint=False); bell = np.exp(-((s - 0.70) / 0.22) ** 2)
    r0 = 0.45 + 2.15 * s ** 0.70 + 0.95 * sw * bell; r0[-4:] *= np.linspace(0.97, 0.86, 4); f = 0.30 * (1 - 0.7 * sw * bell)
    r = r0[:, None] * (1 + f[:, None] * np.cos(9 * th[None, :] + 2.2 * np.sin(3.1 * s)[:, None]) + 0.07 * np.cos(4 * th[None, :] + 1 + 5 * s[:, None])) / (1 + f[:, None])
    dx = 0.25 * np.sin(2.4 * s)[:, None] * s[:, None]                                    # haengt nicht ganz gerade
    P = np.stack([r * np.cos(th)[None, :] + dx, r * np.sin(th)[None, :] * 0.85, np.repeat(z[:, None], n_t, 1)], -1)
    emi = np.repeat((0.05 + 0.40 * ((s[:-1] + s[1:]) / 2) ** 2)[:, None], n_t, 1)
    g = Geo(); I.gitter(g, P, gores(n_s - 1, n_t, 4), emi, wrap=True); return g

def bruch_hoehe(rng, x0=-96.0, x1=96.0, y0=-70.0, y1=84.0, step=1.2):
    """Steinbruch als EIN Hoehenfeld: Sohle, Nordwand (in der Mitte die hohe glatte Wand, seitlich drei Stufen) und Ostwand; nach
    Westen und Sueden offen (Wald). Rueckgabe: (xs, ys, Z)."""
    from scipy.ndimage import gaussian_filter
    xs = np.arange(x0, x1 + step / 2, step); ys = np.arange(y0, y1 + step / 2, step); X, Y = np.meshgrid(xs, ys)
    n1 = gaussian_filter(rng.normal(0, 1, X.shape), 5.0) * 9.0; n2 = gaussian_filter(rng.normal(0, 1, X.shape), 1.0) * 1.1; n3 = gaussian_filter(rng.normal(0, 1, X.shape), 2.0)
    d = np.maximum(Y - 16.6, X - 36.0) + n1 + n2 * 0.55                                   # Abstand hinter der Wandkante
    lin = lambda a, b: np.clip((d - a) / (b - a), 0, 1)
    stufen = 8.2 * lin(0, 1.5) + 8.0 * lin(6.2, 7.6) + 7.8 * lin(12.2, 13.8); wand = 24.0 * lin(0, 2.4)
    mid = np.exp(-(X / 13.0) ** 4) * (Y > 0); Zz = stufen * (1 - mid) + wand * mid
    Zz = Zz + 0.10 * n3 * 2.0 + 0.5 * n2 * np.clip(Zz / 3.0, 0, 1) * (Zz < 23.0); return xs, ys, Zz

def bruch_netz(xs, ys, Zz, rng):
    """Netz aus dem Hoehenfeld, facettiert; Farbe nach Neigung: Sohle Schotter, Waende Fels mit Schichtbaendern, oben Waldboden."""
    X, Y = np.meshgrid(xs, ys); P = np.stack([X, Y, Zz], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    zc = Q[:, :, 2].mean(1); dz = Q[:, :, 2].max(1) - Q[:, :, 2].min(1); steil = np.clip(dz / 1.6, 0, 1)[:, None]
    band = 0.80 + 0.22 * (0.5 + 0.5 * np.sin(zc * 2.9 + 0.08 * Q[:, 0, 0] + 1.7 * np.sin(zc * 0.9)))
    fels = np.array((0.40, 0.385, 0.36))[None] * band[:, None] * (0.92 + 0.16 * rng.uniform(size=(len(Q), 1)))
    sohle = np.array((0.235, 0.235, 0.225))[None] * (0.88 + 0.24 * rng.uniform(size=(len(Q), 1))); oben = np.array((0.10, 0.145, 0.115))[None] * (0.9 + 0.2 * rng.uniform(size=(len(Q), 1)))
    flach = np.where((zc > 22.5)[:, None], oben, np.where((zc > 3.0)[:, None], fels * 0.80, sohle)); C = flach * (1 - steil) + fels * steil
    return Geo().quads(Q, np.clip(C, 0, 1).astype(np.float32))

def cam_auge(eye, ziel, fov=38.0):
    """Kamera aus Standort und Ziel (fester Standort, Schwenk)."""
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; dist = float(np.linalg.norm(d))
    return Cam(z, dist, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / dist)), fov)

def steh(g, key, x, y, ang, z=0.0, **kw):
    """Figur aus der Besetzung aufstellen (Blick in Richtung ang); reach-Ziele als Weltpunkte in welt=(links, rechts)."""
    welt = kw.pop("welt", None)
    if welt is not None: kw["reach"] = tuple(I.lokal(p, x, y, z, ang) if p is not None else None for p in welt)
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); return f

def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

def tree_row(rng, x, y, z=0.0, lo=13, hi=21):
    return [x, y, z, rng.uniform(lo, hi), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))]

def boden(x0, x1, y0, y1, step, col, rng, amp=0.2, var=0.14, z=0.0):
    """Unebener Boden mit fleckiger Farbe."""
    xs = np.arange(x0, x1 + step / 2, step); ys = np.arange(y0, y1 + step / 2, step); X, Y = np.meshgrid(xs, ys)
    from scipy.ndimage import gaussian_filter
    Z = z + amp * gaussian_filter(rng.normal(0, 1, X.shape), 1.5) * 2.5; P = np.stack([X, Y, Z], -1)
    Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    nz = gaussian_filter(rng.normal(0, 1, (len(ys) - 1, len(xs) - 1)), 1.0).reshape(-1) * 2.0
    C = np.array(col)[None] * (1 + var * nz[:, None] + 0.04 * rng.normal(0, 1, (len(Q), 1)))
    return Geo().quads(Q, np.clip(C, 0, 1).astype(np.float32))

def rock(g, x, y, z, r, rng, col=(0.36, 0.35, 0.34)):
    f_ = rng.uniform(0.75, 1.1); s = Geo().sphere((0, 0, 0), 1.0, tuple(c * f_ for c in col), 0.0, 6, 4)
    I.add(g, s, I.tr(x, y, z + r * 0.3) @ I.rz(rng.uniform(0, 3)) @ I.sc(r * rng.uniform(0.8, 1.4), r * rng.uniform(0.7, 1.2), r * rng.uniform(0.45, 0.8)))

def lump(col, n=7, r=0.5, seed=1, cols=None):
    """Stoffhaufen aus flachen Buckeln, Fuss auf z=0."""
    g = Geo(); rng = np.random.default_rng(seed)
    for i in range(n):
        a = rng.uniform(0, 6.3); d = rng.uniform(0, 0.75) * r; c = np.array(col if cols is None else cols[i % len(cols)]) * rng.uniform(0.86, 1.08)
        s = Geo().sphere((0, 0, 0), 1.0, tuple(c), 0.0, 10, 6); k = rng.uniform(0.55, 1.0)
        I.add(g, s, I.tr(d * math.cos(a), d * math.sin(a), r * 0.32 * k) @ I.rz(a) @ I.sc(r * k, r * 0.75 * k, r * 0.42 * k))
    return g

def flamme(h=1.0, r=0.14):
    g = Geo(); g.revolve([(r * 0.4, 0.0), (r, 0.3 * h), (r * 0.6, 0.7 * h), (0.0, h)], 8, (1.0, 0.55, 0.16), 1.0, smooth=False)
    g.revolve([(r * 0.25, 0.0), (r * 0.5, 0.25 * h), (0.0, 0.6 * h)], 8, (1.0, 0.90, 0.60), 2.0, smooth=False); return g

def brenner():
    """Gasflasche mit Brennerrohr (allgemeines Modell); die Flamme tritt bei (0.75, 0, 0.95) nach +x aus."""
    g = Geo(); I.add(g, I.gas_bottle()); I.limb(g, (0, 0, 1.0), (0.0, 0, 1.12), 0.03, 0.03, (0.3, 0.3, 0.32), 6); I.limb(g, (0.0, 0, 1.10), (0.35, 0, 0.95), 0.012, 0.012, (0.15, 0.15, 0.16), 6)
    I.limb(g, (0.30, 0, 0.95), (0.75, 0, 0.95), 0.06, 0.075, (0.26, 0.27, 0.30), 10)
    for sy in (-0.2, 0.2): I.limb(g, (0.5, 0, 0.92), (0.55, sy, 0.0), 0.012, 0.012, (0.25, 0.25, 0.27), 6)
    return g

def fig(f, x, y, ang, z=0.0):
    s = Geo(); I.put(s, f, x, y, z, ang); return s

class Strassenfahrt(U.Fahrt):
    """Nahsicht-Fahrt GENAU auf dem gezeichneten Strassenband (Rueckmeldung 7, 3:33: "nicht ganz sauber auf der Strasse").
    Ursache vorher: umland.route() glaettet den Weg (24 m), das Band entsteht aber aus den ungeglaetteten, zweimal neu abgetasteten
    OSM-Linien – der Wagen wanderte bis 2,7 m quer zur Bandmitte (rechte Raeder ueber dem Rand) und stand bis 12 Grad schraeg zur
    Strasse; ausserdem lag er waagerecht auf hz + 0,97, waehrend das Band der Hangneigung folgt. Jetzt:
    - Mittellinie = die Linie, aus der das Band gebaut ist (im Fenster um die gezeigte Strecke; davor/danach weich in den alten Weg),
      nur 4 m geglaettet (rundet die 18-m-Knicke des Bandes aus, bleibt < 0,3 m an der Bandmitte);
    - Wagen auf der rechten Spur (Viertel der Bandbreite), Richtung = Sehne Hinterachse–Vorderachse auf dieser Spurlinie;
    - Hoehe, Nicken und Wanken aus der Bandflaeche unter den vier Raedern (dieselben Dreiecke wie das gezeichnete Band);
    - der Haenger ist eigenes Netz: haengt an der Kupplung, seine Achse laeuft auf der Spurlinie nach, Raeder auf dem Band.
    Fernsicht (Punkt auf der Karte) bleibt umland.Fahrt."""
    FENSTER = 700.0
    GLATT = float(os.environ.get("GLATT", "7.0"))                                  # Meter: rundet die Knicke der Bandmitte aus

    def __init__(self, um, a, b, t0, t1, vor=0.25, kmh=60.0, people=4, **kw):
        from scipy.ndimage import gaussian_filter1d
        L0 = np.asarray(um.route(a[:2], b[:2]), np.float64)[:, :2]; d0 = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(L0, axis=0).T))]); ln = float(d0[-1])
        s0 = vor * ln; s1 = min(ln, s0 + kmh / 3.6 * (t1 - t0)); w0, w1 = max(0.0, s0 - self.FENSTER), min(ln, s1 + self.FENSTER)
        u = np.arange(w0, w1, 1.0); Q = np.stack([np.interp(u, d0, L0[:, 0]), np.interp(u, d0, L0[:, 1])], 1); tq = np.arctan2(np.gradient(Q[:, 1]), np.gradient(Q[:, 0]))
        # die Baender in diesem Fenster, so wie umland._band sie baut (18-m-Stuetzpunkte, Normalen aus np.gradient, Hoehe = hz am Rand + lift)
        lo, hi = Q.min(0) - 60.0, Q.max(0) + 60.0; S = []; T = []; off = 0
        for x, y in um._rl:
            if len(x) < 2: continue
            kc = int(um._rp[off, 3]); off += len(x)
            if x.max() < lo[0] or x.min() > hi[0] or y.max() < lo[1] or y.min() > hi[1]: continue
            xb, yb = U._resample(x, y, 18.0); tx, ty = np.gradient(xb), np.gradient(yb); n = np.maximum(np.hypot(tx, ty), 1e-6); nx, ny = -ty / n, tx / n
            hw = U.KLASSEN[kc][2] * 0.5; lift = 0.70 + 0.05 * kc; lx, ly, rx, ry = xb + nx * hw, yb + ny * hw, xb - nx * hw, yb - ny * hw
            A = np.stack([lx, ly, um.hz(lx, ly) + lift], 1); B = np.stack([rx, ry, um.hz(rx, ry) + lift], 1)
            S.append(np.stack([xb[:-1], yb[:-1], xb[1:], yb[1:], np.full(len(xb) - 1, hw)], 1)); T += [np.stack([B[:-1], B[1:], A[1:]], 1), np.stack([B[:-1], A[1:], A[:-1]], 1)]
        S = np.concatenate(S); self.tri = np.concatenate(T); ax, ay = S[:, 0], S[:, 1]; dx, dy = S[:, 2] - ax, S[:, 3] - ay; L2 = dx * dx + dy * dy + 1e-9; sa = np.arctan2(dy, dx)
        C = Q.copy(); HW = np.full(len(Q), 2.25); ok = np.zeros(len(Q), bool)
        for i, (p, w) in enumerate(zip(Q, tq)):                                       # auf die Bandmitte loten (nur Baender, die in Fahrtrichtung laufen)
            t = np.clip(((p[0] - ax) * dx + (p[1] - ay) * dy) / L2, 0, 1); qx, qy = ax + t * dx, ay + t * dy; e = np.hypot(p[0] - qx, p[1] - qy)
            e = np.where(np.abs((sa - w + math.pi / 2) % math.pi - math.pi / 2) < math.radians(35.0), e, 1e9); j = int(np.argmin(e))
            if e[j] < 8.0: C[i] = (qx[j], qy[j]); HW[i] = S[j, 4]; ok[i] = True
        self.treffer = float(ok.mean())
        C = np.stack([gaussian_filter1d(C[:, 0], self.GLATT, mode="nearest"), gaussian_filter1d(C[:, 1], self.GLATT, mode="nearest")], 1)
        g = (np.minimum(ramp_v(u, w0, w0 + 200.0), 1 - ramp_v(u, w1 - 200.0, w1)))[:, None]; C = Q * (1 - g) + C * g
        L = np.concatenate([L0[d0 < w0 - 6.0], C, L0[d0 > w1 + 6.0]])
        super().__init__(um, a, b, t0, t1, vor=vor, kmh=kmh, people=people, haenger=True, L=L, **kw)
        n0 = int(np.count_nonzero(d0 < w0 - 6.0)); dn = self.d[n0:n0 + len(C)]
        self._sw, self._off = dn, gaussian_filter1d(np.where(HW >= 2.5, HW / 2.0, 0.0), 15.0, mode="nearest") * g[:, 0]   # Spurversatz nach rechts (Viertel der Breite)
        R = um.R; self.wagen = R.mesh(orte.gespann(haenger=False, people=people)); self.anh = R.mesh(I.trailer())

    def spurpunkt(self, s):
        """Punkt auf der rechten Fahrspur nach s Metern (x, y)."""
        e = 0.6; a, b = self.at(s - e), self.at(s + e); t = (b - a)[:2]; t /= max(np.linalg.norm(t), 1e-9); p = self.at(s)[:2]
        return p + np.array([t[1], -t[0]]) * float(np.interp(s, self._sw, self._off, left=0.0, right=0.0))

    def band_z(self, x, y):
        """Hoehe der gezeichneten Bandflaeche unter (x, y) (oberstes Band); neben dem Band: Gelaende + 0,85."""
        T = self.tri; a, b, c = T[:, 0], T[:, 1], T[:, 2]; v0, v1 = (b - a)[:, :2], (c - a)[:, :2]; v2 = np.array([x, y]) - a[:, :2]
        den = v0[:, 0] * v1[:, 1] - v1[:, 0] * v0[:, 1]; den = np.where(np.abs(den) < 1e-9, 1e-9, den)
        u = (v2[:, 0] * v1[:, 1] - v1[:, 0] * v2[:, 1]) / den; v = (v0[:, 0] * v2[:, 1] - v2[:, 0] * v0[:, 1]) / den; m = (u >= -1e-4) & (v >= -1e-4) & (u + v <= 1 + 1e-4)
        if not m.any(): return float(self.um.hz(x, y)[0]) + 0.85
        return float((a[m, 2] + u[m] * (b[m, 2] - a[m, 2]) + v[m] * (c[m, 2] - a[m, 2])).max())

    FEDER = ((-2.4, 1.0), (-1.2, 2.0), (0.0, 3.0), (1.2, 2.0), (2.4, 1.0))        # Federung: Hoehe/Nicken/Wanken ueber knapp 5 m Fahrweg gemittelt (die Bandflaeche hat alle 18 m einen Knick)

    def achsen(self, s):
        """Wagen nach s Metern: (Ursprung xy, Richtung, Hoehe am Ursprung, Steigung laengs, Steigung quer) aus den vier Radaufstandspunkten."""
        h, v = self.spurpunkt(s - 1.22), self.spurpunkt(s + 1.28); ang = math.atan2(v[1] - h[1], v[0] - h[0]); ca, sa = math.cos(ang), math.sin(ang); o = h + (v - h) * (1.22 / 2.5)
        z = [self.band_z(o[0] + ca * lx - sa * ly, o[1] + sa * lx + ca * ly) for lx, ly in ((1.28, 0.72), (1.28, -0.72), (-1.22, 0.72), (-1.22, -0.72))]
        zv, zh = (z[0] + z[1]) / 2, (z[2] + z[3]) / 2; return o, ang, zh + (zv - zh) * (1.22 / 2.5), (zv - zh) / 2.5, ((z[0] + z[2]) - (z[1] + z[3])) / 2 / 1.44

    def lage(self, ta):
        """-> (Matrix Wagen, Matrix Haenger, Schattenflecken): alle Raeder auf dem Band, Haenger an der Kupplung."""
        s = self.s(ta); o, ang, zb, _, _ = self.achsen(s); F = [(w,) + self.achsen(s + e)[2:] for e, w in self.FEDER]; W_ = sum(f[0] for f in F)
        zo, nick, wank = (sum(f[0] * f[k_] for f in F) / W_ for k_ in (1, 2, 3))
        Mw = I.tr(o[0], o[1], zo + 0.012) @ I.rz(ang) @ I.ry(-math.atan(nick)) @ I.rx(math.atan(wank))
        ku = (Mw @ np.array([-2.13, 0.0, 0.46, 1.0]))[:3]; ax = self.spurpunkt(s - 2.13 - 2.02 - 0.03); ah = math.atan2(ku[1] - ax[1], ku[0] - ax[0]); cb, sb = math.cos(ah), math.sin(ah)
        ac = ku[:2] - 2.02 * np.array([cb, sb]); Z = [(w, self.band_z(ac[0] + e * cb - sb * 0.82, ac[1] + e * sb + cb * 0.82), self.band_z(ac[0] + e * cb + sb * 0.82, ac[1] + e * sb - cb * 0.82)) for e, w in self.FEDER]
        zl2, zr2 = (sum(q[0] * q[k_] for q in Z) / W_ for k_ in (1, 2)); za = (zl2 + zr2) / 2 + 0.012
        n2 = math.atan2(ku[2] - 0.46 - za, 2.02); w2 = math.atan2(zl2 - zr2, 1.64); Rt = I.rz(ah) @ I.ry(-n2) @ I.rx(w2); ot = ku - (Rt @ np.array([1.92, 0.0, 0.46, 0.0]))[:3]
        Mt = I.tr(*ot) @ Rt
        return Mw, Mt, [(o[0], o[1], zb, 3.0, 1.55, ang), (ac[0], ac[1], za, 1.9, 1.35, ah)]

    def draw(self, cam, ta, a=1.0, fern=None, **kw):
        if fern or cam.dist > 150.0: return super().draw(cam, ta, a=a, fern=fern, **kw)
        if a <= 0.003: return
        R = self.um.R; hd = R.hide; R.hide = 0.0; Mw, Mt, fl = self.lage(ta); al = 1.0 if a > 0.98 else a
        I.schatten(R, cam, fl, 0.6 * a, hub=0.03)
        R.draw(self.wagen, Mw, zs=1.0, glow=(0.05, 0.05, 0.04), alpha=al); R.draw(self.anh, Mt, zs=1.0, glow=(0.05, 0.05, 0.04), alpha=al)
        R.draw(self.kegel, Mw, zs=1.0, alpha=0.15 * a, lit=0, depth_write=False); R.hide = hd

class Kartenfahrt(U.Fahrt):
    """Fahrt als Lichtpunkt auf der Karte; der Lichtkegel blendet nach der Ankunft weich aus (er zeigte sonst am Ziel stehend weiter
    in die letzte Fahrtrichtung). Sonst unveraendert umland.Fahrt."""
    def draw(self, cam, ta, a=1.0, **kw):
        if a <= 0.003: return
        R = self.um.R; an = 1 - ramp(ta, self.t1 - 0.2, self.t1 + 0.6)
        if not hasattr(self, "_leer"): self._leer = R.mesh(Geo().tris([[(0, 0, 0), (0, 0, 0), (0, 0, 0)]], (0, 0, 0), 0.0)); self._kegel = self.kegel_f
        self.kegel_f = self._leer; super().draw(cam, ta, a=a, **kw); self.kegel_f = self._kegel
        if an <= 0.003 or not kw.get("fern"): return
        d = max(cam.dist, 1.0); s = self.s(ta); zs, z0 = getattr(R, "zs", 1.0), getattr(R, "z0", 0.0); r = d * 0.0034; kl = d * 0.0048; p = self.at(s); q = self.at(s + kl * 7.0)
        ang = math.atan2(q[1] - p[1], q[0] - p[0]) if s + kl * 2 < self.len else self.richtung(s, kl * 3)
        R.ctx.disable(moderngl.DEPTH_TEST); R.draw(self._kegel, U.place(p[0], p[1], z0 + (p[2] - z0) * zs + r * 1.2, ang, kl), zs=1.0, alpha=0.24 * a * an, lit=0, depth_write=False)
        R.draw(self.punkt, U.place(p[0], p[1], z0 + (p[2] - z0) * zs + r * 1.2, 0.0, r), zs=1.0, alpha=min(a, 0.999), lit=0, emis=1.35, depth_write=False); R.ctx.enable(moderngl.DEPTH_TEST)   # Punkt noch einmal: liegt ueber dem Kegel

def ramp_v(x, a, b):
    u = np.clip((np.asarray(x, np.float64) - a) / max(b - a, 1e-9), 0.0, 1.0); return u * u * (3 - 2 * u)

class Erster:
    name, out, DUR = "c09-erster", "probe-erster.mp4", A1 - A0
    A0 = A0
    T = [A0, C_SEW, C_NIGHT, C_SEW2, C_LOAD, C_MAP, C_KARTE, C_CLEAR, C_QUARRY, C_SHADOW, C_FLEE, C_ROAD, C_LOST, C_ZAUN, C_ROOM, C_STOVE, C_TEST, C_STOFF, C_MAP2, C_SAIL]
    NAMEN = ("rueck", "naehen", "nacht", "naehen2", "verladen", "fahrt", "karte", "lichtung", "bruch", "schatten", "rennen", "weg", "gardine", "zaun", "zimmer", "ofen", "test", "stoffe", "leipzig", "segel")
    CAR_Q = (-3.0, -13.0, math.pi)                  # Gespann im Steinbruch (Front nach Westen)
    CAM_W = (-36.0, -6.5, 1.9)                      # fester Kamerastandort am Waldweg
    BX = -41.0                                      # hier bleibt die Huelle auf dem Waldweg liegen

    def __init__(self):
        self.k = k = Karte(); self.R = R = k.R; rng = np.random.default_rng(21); um = k.um; px, py = orte.PN[0], orte.PN[1]
        tg = tree_geo(); self.flame = R.mesh(flamme()); self.beam = R.mesh(I.beams()); self.rig0 = R.mesh(orte.gespann(people=0)); self.rig4 = R.mesh(orte.gespann(people=4))
        self.dots = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((400, 7), np.float32))
        # ---- Karte: Rueckfahrt von Gera, Fahrt nach Sueden (nah + Uebersicht), Leipzig
        self.rueck = Rechnung.rueckfahrt(um)
        bp = k.bp; spot = (px, bp[1] + 10000.0)
        self.nah = Strassenfahrt(um, orte.HAUS_W, spot, t0=C_MAP - 0.3, t1=C_KARTE + 0.3, vor=float(os.environ.get("VOR", "0.30")), kmh=60, people=4)   # Wagen genau auf dem gezeichneten Band (Rueckmeldung 7)
        self.nah.sichtfrei(dist=float(os.environ.get("DIST", "38")), el=float(os.environ.get("EL", "13")), seite=float(os.environ.get("SEITE", "30")))   # feste Sichtschneise statt R.hide (kein Baum schrumpft mehr)
        self.fern = Kartenfahrt(um, orte.HAUS_W, spot, t0=C_KARTE - 0.3, t1=665.2, vor=0.45, bis=1.0, mesh=self.nah.mesh)
        self.spot3 = sp = self.fern.P[-1].astype(float); n = 60; xs = np.linspace(sp[0], bp[0], n); ys = np.linspace(sp[1], bp[1], n); self.L10 = R.lines(np.stack([xs, ys, um.hz(xs, ys) + 40.0], 1))
        ys = np.linspace(py, bp[1], 80); xs = np.linspace(px, bp[0], 80); self.Lbord = R.lines(np.stack([xs, ys, um.hz(xs, ys) + 200.0], 1)); self.bkm = float(np.hypot(px - bp[0], py - bp[1]) / 1000)
        way = [(11.5936, 50.6944), (11.74, 50.74), (11.87, 50.735), (11.86, 50.89), (11.90, 50.97), (11.99, 51.10), (11.98, 51.20), (12.18, 51.29), (12.375, 51.34)]
        P = np.array([LL(*q)[:2] for q in way]); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); u = np.linspace(0, s[-1], 400)
        from scipy.ndimage import gaussian_filter1d
        x = gaussian_filter1d(np.interp(u, s, P[:, 0]), 6.0, mode="nearest"); y = gaussian_filter1d(np.interp(u, s, P[:, 1]), 6.0, mode="nearest")
        self.lpz = Kartenfahrt(um, orte.PN, orte.LEIPZIG, t0=C_MAP2 - 0.3, t1=742.8, vor=0.10, bis=1.0, haenger=False, L=np.stack([x, y], 1), mesh=self.rueck.mesh)
        self.d_lpz = float(np.hypot(orte.LEIPZIG[0] - px, orte.LEIPZIG[1] - py) / 1000)
        # Punkt 40: die 35 km bis zur Grenze viermal an der Strecke nach Leipzig abtragen. Die Karte ist nicht im Verhaeltnis des Textes
        # (Grenze 32 km Luftlinie, Strecke gezeichnet rund 117 km): die vier Stuecke sind je 35/160 der GEZEICHNETEN Strecke – so bleibt,
        # wie im Text, nach viermal ein Rest ("more than four times"). Steht so auch im Bildhinweis.
        fz = self.lpz; self.Lvier = []; self.vier_m = []; self.vier_t = []
        for i_ in range(4):
            u = np.linspace(i_ * 35.0 / 160.0, (i_ + 1) * 35.0 / 160.0, 60) * fz.len; Q = np.stack([np.interp(u, fz.d, fz.P[:, c_]) for c_ in range(2)], 1)
            self.Lvier.append(R.lines(np.stack([Q[:, 0], Q[:, 1], um.hz(Q[:, 0], Q[:, 1]) + 260.0], 1))); self.vier_m.append(Q[30])
            d_ = Q[-1] - Q[-3]; n_ = np.array([-d_[1], d_[0]]) / (np.hypot(*d_) + 1e-9) * 3200.0; e_ = np.stack([Q[-1] - n_, Q[-1] + n_])
            self.vier_t.append(R.lines(np.stack([e_[:, 0], e_[:, 1], um.hz(e_[:, 0], e_[:, 1]) + 260.0], 1)))
        print("Poessneck -> Lichtung ueber die Strasse: %.1f km, Leipzig Luftlinie %.0f km, Grenze %.1f km" % (self.fern.len / 1000, self.d_lpz, self.bkm), flush=True)
        # ---- Dachkammer (orte.dachkammer + Zutaten; alles stumpf aufgesetzt oder klar getrennt)
        g, an = orte.dachkammer(stoff=CLOTH, bahnen=STOFF1); self.an2 = an; iron = (0.10, 0.10, 0.11)
        for sx in (-0.5, 0.5):                                                               # Tretgestell unter dem Tisch
            x = 2.2 + sx
            for y0 in (1.62, 2.16): g.box((x - 0.015, y0, 0.0), (x + 0.015, y0 + 0.03, 0.71), iron)
            g.box((x - 0.012, 1.62, 0.10), (x + 0.012, 2.19, 0.13), iron); g.box((x - 0.012, 1.62, 0.44), (x + 0.012, 2.19, 0.47), iron)
            I.capsule(g, (x, 1.64, 0.13), (x, 2.17, 0.44), 0.01, 0.01, iron, 8); I.capsule(g, (x, 2.17, 0.13), (x, 1.64, 0.44), 0.01, 0.01, iron, 8)
        g.box((1.7, 1.88, 0.11), (2.7, 1.92, 0.14), iron)
        I.capsule(g, (2.52, 1.9, 0.36), (2.38, 1.93, 0.74), 0.006, 0.006, (0.45, 0.32, 0.2), 6)                # Riemen
        for x in (3.75, 4.35):                                                               # Bock, ueber den die Stoffbahn vom Tisch weiterlaeuft
            for sy in (-1, 1): I.capsule(g, (x, 1.95 + sy * 0.34, 0.0), (x, 1.95 + sy * 0.10, 0.72), 0.022, 0.022, I.WOOD_D, 8)
            I.capsule(g, (x, 1.55, 0.73), (x, 2.35, 0.73), 0.028, 0.028, I.WOOD, 10)
        g.box((0.02, 1.2, 1.25), (0.30, 2.4, 1.28), I.WOOD); g.box((0.05, 1.3, 1.28), (0.27, 1.75, 1.50), (0.42, 0.30, 0.20)); g.box((0.27, 1.34, 1.33), (0.282, 1.52, 1.46), (0.80, 0.74, 0.56), 0.5)   # Bord mit Radio
        g.box((0.27, 1.58, 1.36), (0.282, 1.70, 1.44), (0.25, 0.22, 0.2)); I.put(g, I.bottle((0.30, 0.30, 0.34)), 0.16, 2.0, 1.28); I.put(g, I.book((0.3, 0.4, 0.3)), 0.16, 2.22, 1.28, 0.2)
        uhr = Geo().revolve([(1e-4, 0.0), (0.15, 0.0), (0.16, 0.03), (1e-4, 0.035)], 24, (0.90, 0.88, 0.80), 0.3); I.add(g, uhr, I.tr(0.0, 0.75, 1.75) @ I.ry(math.pi / 2))
        g.box((0.03, 0.74, 1.75), (0.047, 0.76, 1.87), (0.1, 0.1, 0.1)); g.box((0.03, 0.75, 1.74), (0.047, 0.81, 1.76), (0.1, 0.1, 0.1))                    # Zeiger: halb zwei nachts (angenommen)
        g.box((0.0, 2.75, 1.25), (0.02, 3.05, 1.70), (0.86, 0.84, 0.76), 0.1); g.box((0.02, 2.77, 1.56), (0.03, 3.03, 1.68), (0.62, 0.22, 0.18))            # Wandkalender
        for i, c in enumerate(((0.7, 0.2, 0.2), (0.2, 0.3, 0.6), (0.8, 0.7, 0.3), (0.9, 0.9, 0.85))): g.revolve([(1e-4, 0.0), (0.022, 0.0), (0.022, 0.05), (1e-4, 0.05)], 10, c, center=(1.50 + 0.06 * i, 2.18, 0.75))
        g.revolve([(1e-4, 0.0), (0.04, 0.0), (0.04, 0.24), (0.025, 0.27), (1e-4, 0.27)], 12, (0.30, 0.42, 0.50), center=(1.52, 1.62, 0.75))
        for i in range(5): g.revolve([(1e-4, 0.0), (0.10, 0.0), (0.10, 1.5), (1e-4, 1.5)], 12, tuple(np.array(STOFF1[i % 4]) * 0.95), center=(0.22 + 0.21 * (i % 2), 3.25 - 0.20 * i, 0.0), smooth=False)   # Ballen an der Wand
        I.put(g, I.cloth(1.9, 1.1, STOFF1[1], 0.07, 4, 20, 10), 2.9, 0.75, 0.03, 0.5); I.put(g, lump(CLOTH, 6, 0.55, 3, STOFF1), 1.1, 0.75)
        self.attic = R.mesh(g)
        g = Geo(); sitz(g, "guenter", an["stuhl"], (1.98, 1.74, 0.81), (2.50, 1.80, 0.91), vor=0.04, lean=0.22, nod=0.35); self.sewer = R.mesh(g)
        g = Geo(); g.box((2.0, 1.56, 0.0), (2.4, 1.86, 0.025), (0.13, 0.13, 0.14)); g.box((2.18, 1.56, 0.02), (2.22, 1.60, 0.11), iron); self.pedal = R.mesh(g)
        wh = Geo()
        for a in np.linspace(0, math.pi, 4, endpoint=False): I.capsule(wh, (0, -0.19 * math.cos(a), -0.19 * math.sin(a)), (0, 0.19 * math.cos(a), 0.19 * math.sin(a)), 0.008, 0.008, (0.16, 0.16, 0.17), 6)
        ring = Geo().revolve([(0.185, -0.015), (0.205, -0.015), (0.205, 0.015), (0.185, 0.015), (0.185, -0.015)], 28, (0.14, 0.14, 0.15), smooth=False); I.add(wh, ring, I.ry(math.pi / 2)); self.wheel = R.mesh(wh)
        self.heap = R.mesh(lump(CLOTH, 16, 1.0, 9, STOFF1)); self.mach_p = an["maschine"]
        # ---- Strasse bei Nacht (allgemeine Kulisse)
        g = Geo(); g.quads([[(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)]], (0.09, 0.12, 0.11))
        g.box((-400, -12, -0.5), (400, -5, 0.06), (0.17, 0.17, 0.19)); g.box((-400, -5, -0.5), (400, -3.4, 0.16), (0.24, 0.24, 0.25))
        tones = [(0.56, 0.52, 0.44), (0.50, 0.50, 0.48), (0.58, 0.48, 0.40), (0.46, 0.50, 0.50), (0.60, 0.56, 0.46)]; inst = []
        for i, hx in enumerate((-70, -47, -24, 0, 24, 47, 70)):
            I.put(g, I.house(9.0 if i % 2 else 8.2, 8.0, 5.6 if i != 2 else 5.0, tones[i % 5], (0.30, 0.17, 0.14) if i % 3 else (0.22, 0.20, 0.20), lit=(), garage=(hx == 0), detail=abs(hx) < 30), hx, 4.0)
            for x in np.arange(hx - 9.5, hx + 9.6, 1.9):                                      # Gartenzaun mit Tor (Pfosten und zwei kraeftige Riegel)
                if abs(x - hx) < 1.2: continue
                g.box((x - 0.05, -3.12, 0), (x + 0.05, -3.0, 0.98), (0.30, 0.28, 0.24)); g.box((x, -3.09, 0.28), (x + 1.9, -3.03, 0.42), (0.34, 0.32, 0.27)); g.box((x, -3.09, 0.66), (x + 1.9, -3.03, 0.80), (0.34, 0.32, 0.27))
            inst.append(tree_row(rng, hx + 11.5, 9 + rng.uniform(-2, 3), 0, 6, 9))
        self.lamps = []
        for lx in (-58, -13, 34, 81):
            I.capsule(g, (lx, -4.2, 0), (lx, -4.2, 5.2), 0.06, 0.05, (0.30, 0.31, 0.33), 8); I.capsule(g, (lx, -4.2, 5.2), (lx, -5.6, 5.5), 0.04, 0.04, (0.30, 0.31, 0.33), 8); g.sphere((lx, -5.6, 5.4), 0.16, (1.0, 0.86, 0.6), 2.2, 10, 8); self.lamps.append((lx, -5.6, 5.2))
        for _ in range(500):
            x, y = rng.uniform(-160, 160), rng.uniform(16, 110); inst.append(tree_row(rng, x, y))
        self.street = R.mesh(g); self.street_trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.box((-0.5, -0.40, 6.45), (0.5, -0.33, 7.55), (1.0, 0.80, 0.46), 2.6); g.box((-0.03, -0.43, 6.45), (0.03, -0.40, 7.55), (0.3, 0.26, 0.2)); g.box((-0.5, -0.43, 6.97), (0.5, -0.40, 7.03), (0.3, 0.26, 0.2)); self.attic_win = R.mesh(g)
        # Verladen: die Maenner heben das Buendel auf den Haenger, die Frauen halten Ausschau
        g = Geo(); I.put(g, lump(CLOTH, 9, 0.72, 4, STOFF1), -6.2, -8.0, 0.95)
        steh(g, "peter", -6.3, -9.12, math.pi / 2, welt=((-6.52, -8.66, 1.22), (-6.08, -8.66, 1.22)), lean=0.14, step=0.25)
        steh(g, "guenter", -6.05, -6.88, -math.pi / 2, welt=((-5.85, -7.34, 1.22), (-6.28, -7.34, 1.22)), lean=0.12, step=-0.25)
        steh(g, "doris", 1.9, -4.3, math.pi, turn=0.9, arms=((0.15, 0.3), (0.35, 1.3))); steh(g, "petra", -1.4, -6.55, -2.2, turn=-0.7, arms=((0.2, 0.3), (0.2, 0.3)))
        self.load = R.mesh(g); self.load_sh = [(-6.3, -9.12, 0.06, 0.38), (-6.05, -6.88, 0.06, 0.38), (1.9, -4.3, 0.16, 0.36), (-1.4, -6.55, 0.06, 0.36), (-4.1, -8.0, 0.06, 4.6, 1.15, 0.0)]
        # ---- Lichtung
        cr = lambda th: 30 + 5 * math.sin(3 * th + 1) + 3 * math.sin(5 * th)
        g = boden(-150, 150, -150, 150, 3.0, (0.15, 0.22, 0.16), rng, 0.05, 0.16)
        inst = []
        while len(inst) < 1500:
            x, y = rng.uniform(-140, 140), rng.uniform(-140, 140); r = math.hypot(x, y); th = math.atan2(y, x)
            if r < cr(th) or (abs(y - 0.57 * x - (-2.0)) < 3.2 and x < -18): continue
            inst.append(tree_row(rng, x, y, 0, 13 if r > cr(th) + 8 else 7, 21 if r > cr(th) + 8 else 13))
        for _ in range(60):
            th = rng.uniform(0, 6.3); r = cr(th) - rng.uniform(1, 7); inst.append(tree_row(rng, r * math.cos(th), r * math.sin(th), 0, 1.0, 2.6))
        self.ti_clear = np.array(inst, np.float32); self.clear_trees = R.mesh(tg, self.ti_clear)
        for th, r in ((0.4, 24), (2.2, 24), (4.9, 23), (5.6, 22)):                                    # Baumstuempfe, Holzstapel
            g.revolve([(1e-4, 0.0), (0.32, 0.0), (0.28, 0.45), (1e-4, 0.46)], 10, (0.30, 0.22, 0.15), center=(r * math.cos(th), r * math.sin(th), 0.05))
        for row in range(3):
            for i in range(4 - row): I.capsule(g, (14.0, -22.0 + (i + 0.5 * row) * 0.5, 0.35 + row * 0.42), (18.5, -21.2 + (i + 0.5 * row) * 0.5, 0.35 + row * 0.42), 0.24, 0.22, (0.34, 0.24, 0.16), 10)
        for _ in range(26):
            th = rng.uniform(0, 6.3); r = rng.uniform(14, 29); rock(g, r * math.cos(th), r * math.sin(th), 0.05, rng.uniform(0.15, 0.4), rng, (0.30, 0.31, 0.30))
        I.put(g, brenner(), -9.2, 0.0, 0.08); I.put(g, I.crate(), -11.0, -1.9, 0.06, 0.4); I.put(g, I.gas_bottle(), -11.2, 1.0, 0.06); g.sphere((-11.0, -1.9, 0.60), 0.09, (1.0, 0.85, 0.55), 3.0, 10, 8)
        self.clearing = R.mesh(g); self.clear_car = U.place(-21.0, -13.5, 0.08, 0.52)
        hw = lambda xl: float(huelle_breite(xl)); g = Geo(); Z0 = 0.08
        steh(g, "peter", -9.75, -0.95, 0.55, Z0, kneel=True, welt=((-9.22, -0.06, 1.16), (-9.05, -0.30, 1.02)), lean=0.2, nod=0.2)        # am Brenner
        steh(g, "guenter", -6.6, -hw(0.3) - 0.62, math.pi / 2, Z0, welt=((-6.85, -hw(0.3) - 0.10, 0.55), (-6.35, -hw(0.3) - 0.10, 0.55)), lean=0.45, nod=0.1)   # haelt den Rand der Oeffnung – auf der Kameraseite (Rueckmeldung 7, 3:49: hinter der Flamme war er nicht zu sehen)
        steh(g, "doris", -1.5, -hw(5.5) - 0.62, math.pi / 2, Z0, welt=((-1.75, -hw(5.5) - 0.12, 0.50), (-1.25, -hw(5.5) - 0.12, 0.50)), lean=0.48, nod=0.1)   # zieht die Bahn glatt
        steh(g, "petra", 3.6, hw(10.6) + 0.85, -1.9, Z0, arms=((0.2, 0.3), (0.5, 1.5)), nod=0.15, turn=0.3)                                 # schaut zu, Hand am Mund
        self.clear_people = R.mesh(g)
        self.clear_sh = [(-9.75, -0.95, Z0, 0.45), (-6.6, -hw(0.3) - 0.62, Z0, 0.38), (-1.5, -hw(5.5) - 0.62, Z0, 0.38), (3.6, hw(10.6) + 0.85, Z0, 0.36), (-21.0 - 2.0 * math.cos(0.52), -13.5 - 2.0 * math.sin(0.52), Z0, 4.6, 1.15, 0.52)]
        self.lieg = R.mesh(liegende_huelle()); self.blase = R.mesh(luftblase())
        # ---- Steinbruch (ein Hoehenfeld) und die haengende Huelle
        xs, ys, Zq = bruch_hoehe(rng); self.quarry_floor = R.mesh(bruch_netz(xs, ys, Zq, rng))
        from scipy.interpolate import RegularGridInterpolator
        hq_ = RegularGridInterpolator((ys, xs), Zq, bounds_error=False, fill_value=0.0); self.hq = hq = lambda x, y: float(hq_((y, x)))
        g = Geo(); n = 0
        while n < 420:                                                                        # Geroell am Wandfuss
            x, y = rng.uniform(-60, 40), rng.uniform(-36, 22); z = hq(x, y)
            if not (0.25 < max(hq(x, y + 2.5), hq(x + 2.5, y)) and z < 1.2) or (abs(x) < 3.5 and y > 11): continue
            rock(g, x, y, z - 0.05, rng.uniform(0.2, 0.9), rng); n += 1
        for _ in range(46): x, y = rng.uniform(-45, 30), rng.uniform(-30, 9); rock(g, x, y, hq(x, y) - 0.05, rng.uniform(0.2, 1.1), rng)
        self.HY = 12.7; zp = hq(0, 12.3)
        I.put(g, mo.platform(), 0.0, 12.3, zp + 0.05); I.put(g, I.crate(), 3.4, 9.6, hq(3.4, 9.6), 0.3); g.sphere((3.4, 9.6, hq(3.4, 9.6) + 0.54), 0.09, (1.0, 0.85, 0.55), 3.0, 10, 8); I.put(g, I.gas_bottle(), -3.4, 12.9, hq(-3.4, 12.9))
        self.quarry = R.mesh(g); inst = []
        while len(inst) < 1500:
            x, y = rng.uniform(-150, 150), rng.uniform(-150, 150); z = hq(x, y) if (-94 < x < 94 and -68 < y < 82) else (24.0 if (y > 30 or x > 50) and y > -40 else 0.0)
            if (-36 < x < 38 and -36 < y < 18) or (0.6 < z < 22.8) or (abs(x) < 16 + 0.42 * (18 - y) and -120 < y < 18): continue     # auch die Sichtschneise der Kamera bleibt frei
            inst.append(tree_row(rng, x, y, z - 0.2))
        self.quarry_trees = R.mesh(tg, np.array(inst, np.float32))
        zt = hq(0, 19.5); self.ropes = R.lines([np.array([[0, self.HY, 22.5], [sx * 3.2, 18.6, hq(sx * 3.2, 19.5) + 0.3]], np.float32) for sx in (-1, 0, 1)])
        self.hang = [R.mesh(haengende_huelle(sw)) for sw in np.linspace(0, 1, 13)]
        g = Geo(); QP = dict(peter=(-3.7, 9.3), guenter=(2.6, 10.6), doris=(-7.4, 4.6), petra=(6.6, 5.2)); zq = lambda key: hq(*QP[key])
        steh(g, "peter", *QP["peter"], 1.05, zq("peter"), arms=((2.2, 0.4), (2.2, 0.4)), nod=-0.3)                       # greift nach oben in die Huelle
        steh(g, "guenter", *QP["guenter"], 2.6, zq("guenter"), kneel=True, arms=((1.2, 0.5), (1.0, 0.6)), lean=0.15)   # am Brenner
        steh(g, "doris", *QP["doris"], 0.9, zq("doris"), arms=((0.2, 0.3), (0.2, 0.3)), nod=-0.25); steh(g, "petra", *QP["petra"], 2.2, zq("petra"), arms=((0.3, 1.4), (0.3, 1.4)), nod=-0.25)
        self.q_all = R.mesh(g); self.q_sh = [(*QP[k_], zq(k_), 0.38) for k_ in VIER]
        # der Schatten: Peter mit der Lampe am Rand, die anderen erstarren
        SP = dict(peter=(-12.0, -5.2), guenter=(-8.6, 4.4), doris=(-5.0, 0.5), petra=(-2.5, -3.0)); self.SP = SP; zs_ = lambda key: hq(*SP[key]); g = Geo()
        fp = steh(g, "peter", *SP["peter"], math.pi - 0.05, zs_("peter"), arms=((0.15, 0.2), (1.25, 0.25)), turn=0.25, step=0.3)
        hd = fp.hands[1]; c_, s_ = math.cos(math.pi - 0.05), math.sin(math.pi - 0.05); self.torch_p = (SP["peter"][0] + hd[0] * c_ - hd[1] * s_, SP["peter"][1] + hd[0] * s_ + hd[1] * c_, zs_("peter") + hd[2])
        steh(g, "guenter", *SP["guenter"], math.pi + 0.35, zs_("guenter"), arms=((0.25, 0.3), (0.15, 0.2)), lean=0.06, turn=-0.2, step=0.2)
        steh(g, "doris", *SP["doris"], math.pi - 0.3, zs_("doris"), arms=((0.3, 1.5), (0.3, 1.5)), turn=0.2); steh(g, "petra", *SP["petra"], math.pi + 0.2, zs_("petra"), arms=((0.2, 0.3), (0.5, 1.6)), turn=-0.2)
        self.q_freeze = R.mesh(g); self.qf_sh = [(*SP[k_], zs_(k_), 0.38) for k_ in VIER]
        g = Geo(); g.tris([[(0, 0, 0), (27, -2.4, -1.1), (27, 2.4, -1.1)], [(0, 0, 0), (27, -2.4, 0.9), (27, 2.4, 0.9)]], (0.95, 0.95, 0.85), 1.0); self.torch = R.mesh(g)
        zy, gs = I.gangphasen(None, 12, "schleichen", h=1.82, coat=(0.035, 0.035, 0.04), legs=(0.03, 0.03, 0.035), hair=(0.03, 0.03, 0.03), skin=(0.05, 0.05, 0.055), shoes=(0.02, 0.02, 0.02)); self.shadow = (zy, [R.mesh(x) for x in gs])
        self.shadow_p = (-36.5, -7.0, 1.2)
        # alle rennen zum Wagen (Laufzyklus); die Maenner tragen, was sie greifen konnten
        self.gait = {}
        for key in VIER:
            kw = dict(arms=((0.85, 1.0), (0.85, 1.0)), lean=0.10) if key == "guenter" else {}
            zy, gs = I.gangphasen(key, 12, "fast", **kw)
            if key == "guenter":
                for s_ in gs: I.add(s_, lump(CLOTH, 7, 0.42, 6, STOFF1), I.tr(0.46, 0, 1.02))
            self.gait[key] = (zy, [R.mesh(x) for x in gs])
        cx, cy, ca = self.CAR_Q; self.RUN = [("peter", SP["peter"], (-5.9, -12.3), 4.6), ("doris", SP["doris"], (-3.9, -11.5), 4.4), ("petra", SP["petra"], (-2.3, -11.4), 3.6), ("guenter", SP["guenter"], (1.3, -11.2), 5.6)]
        # ---- Waldweg (Flucht)
        g = boden(-320, 320, -90, 90, 3.0, (0.11, 0.15, 0.12), rng, 0.10, 0.14)
        g.box((-320, -2.7, -1.0), (320, 2.7, 0.55), (0.20, 0.19, 0.17))
        for sy in (-0.8, 0.8): g.box((-320, sy - 0.25, 0.0), (320, sy + 0.25, 0.58), (0.26, 0.25, 0.22))
        for _ in range(160): rock(g, rng.uniform(-300, 300), rng.choice((-1, 1)) * rng.uniform(2.9, 4.2), 0.5, rng.uniform(0.1, 0.3), rng, (0.26, 0.26, 0.25))
        inst = []
        while len(inst) < 2600:
            x, y = rng.uniform(-300, 300), rng.uniform(-85, 85)
            if abs(y) < 5.2: continue
            inst.append(tree_row(rng, x, y, 0.3))
        self.ti_road = np.array(inst, np.float32); self.road = R.mesh(g); self.road_trees = R.mesh(tg, self.ti_road); self.RZ = RZ = 0.58
        self.bundle = R.mesh(lump(CLOTH, 9, 0.95, 4, STOFF1))
        self.torn = [R.mesh(I.cloth(4.6, 2.3, STOFF1[i], 0.10, 11 + i, 22, 10, stripes=STOFF1)) for i in range(2)]
        bx = self.BX; g = Geo(); LP = [("peter", bx - 3.0, -1.5, math.pi + 0.15), ("guenter", bx + 1.2, 1.55, -2.0), ("doris", bx - 1.2, 1.75, math.pi - 0.3), ("petra", bx + 2.6, -1.7, 2.3)]
        steh(g, *LP[0], RZ, arms=((0.1, 0.2), (0.1, 0.2)), turn=0.15); steh(g, *LP[1], RZ, kneel=True, arms=((1.0, 0.6), (0.8, 0.8)), lean=0.2, nod=0.3)
        steh(g, *LP[2], RZ, arms=((0.3, 1.5), (0.3, 1.5)), turn=0.1); steh(g, *LP[3], RZ, arms=((0.2, 0.3), (0.2, 0.3)), nod=0.35)
        self.lost = R.mesh(g); self.lost_sh = [(x, y, RZ, 0.38) for _, x, y, _ in LP]
        # ---- Alltag danach (Rueckmeldung 7, 4:09-4:16): "they can't be sure that nobody saw them" – zwei ruhige Nahszenen, in denen
        # sie beobachtet werden. 1) Abends auf der Strasse: Peter geht am Nachbarhaus vorbei, hinter der Gardine steht jemand.
        # 2) Im Garten: Petra haengt Waesche auf, das Nachbarpaar schaut ueber den Zaun. Allgemeine Modelle, im Bild gekennzeichnet.
        wx, wz0, ww_, wh_ = 24.0 - 8.2 / 2 + 0.5 * 8.2 / 3, 1.0, 1.1, 1.3; self.win_p = (wx, -0.1, wz0 + wh_ + 0.25); fr = (0.80, 0.78, 0.72)   # Erdgeschossfenster links am Haus bei x=24 (Front y=0)
        g = Geo(); g.box((wx - ww_ / 2 + 0.01, -0.100, wz0 + 0.01), (wx + ww_ / 2 - 0.01, -0.094, wz0 + wh_ - 0.01), (1.0, 0.80, 0.50), 1.15)             # erleuchtete Scheibe
        dk = (0.02, 0.02, 0.025); sx_ = wx + 0.225                                                                                              # Gestalt: Kopf und Schultern, dunkel vor dem Licht
        hd = Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 14, 10); I.add(g, hd, I.tr(sx_, -0.107, wz0 + 1.02) @ I.sc(0.105, 0.005, 0.125))
        g.box((sx_ - 0.045, -0.112, wz0 + 0.84), (sx_ + 0.045, -0.102, wz0 + 0.93), dk)
        sh_ = Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 16, 8); I.add(g, sh_, I.tr(sx_, -0.107, wz0 + 0.52) @ I.sc(0.20, 0.005, 0.30)); g.box((sx_ - 0.20, -0.112, wz0 + 0.012), (sx_ + 0.20, -0.102, wz0 + 0.52), dk)
        vor = (0.86, 0.84, 0.76)                                                                                                               # Gardine links (fest), Fensterkreuz
        g.box((wx - ww_ / 2 + 0.01, -0.125, wz0 + 0.01), (wx - ww_ / 2 + 0.30, -0.115, wz0 + wh_ - 0.01), vor, 0.55)
        g.box((wx - 0.04, -0.145, wz0), (wx + 0.04, -0.130, wz0 + wh_), fr); g.box((wx - ww_ / 2, -0.143, wz0 + wh_ * 0.60), (wx + ww_ / 2, -0.130, wz0 + wh_ * 0.60 + 0.07), fr)
        self.watch = R.mesh(g)
        g = Geo(); n_ = 15; uu = np.linspace(0.0, 0.52, n_); of = -0.120 - 0.004 * np.sin(np.linspace(0, 4 * 2 * math.pi, n_))                 # Gardine rechts: wird ein Stueck zur Seite gezogen
        I.gitter(g, np.array([[(wx + 0.03 + u, o_, wz0 + 0.01) for u, o_ in zip(uu, of)], [(wx + 0.03 + u, o_, wz0 + wh_ - 0.01) for u, o_ in zip(uu, of)]]), vor, 0.55, wrap=False, out=(wx, 5.0, 1.5)); self.gardine = R.mesh(g)
        self.pass_ = []                                                                                                                        # Peter geht vorbei, der Kopf wendet sich allmaehlich zum Fenster
        for tn in np.linspace(0.05, 0.60, 6):
            zy, gs = I.gangphasen("peter", 24, "walk", turn=float(tn), nod=0.04); self.pass_.append([R.mesh(x) for x in gs])
        self.pass_zy = zy
        # Garten: Zaun laengs x bei y=3, Waescheleine bei y=0.2, Nachbarhaus dahinter
        g = boden(-60, 60, -40, 70, 2.5, (0.12, 0.17, 0.13), rng, 0.03, 0.12); lat = (0.36, 0.33, 0.27)
        for x in np.arange(-16.0, 16.01, 2.0): g.box((x - 0.05, 2.95, 0), (x + 0.05, 3.05, 1.12), (0.30, 0.27, 0.22))
        for z_ in (0.30, 0.82): g.box((-16.0, 3.05, z_), (16.0, 3.09, z_ + 0.07), (0.32, 0.29, 0.24))
        for x in np.arange(-15.9, 15.95, 0.16): g.box((x, 3.09, 0.08), (x + 0.09, 3.115, 1.02 + 0.03 * math.sin(x * 7.0)), tuple(c * (0.92 + 0.12 * math.sin(x * 3.1)) for c in lat))
        I.put(g, I.house(9.0, 8.0, 5.6, (0.54, 0.50, 0.43), (0.28, 0.17, 0.14), lit=((2, 0),)), 7.5, 12.5); I.put(g, I.house(8.2, 8.0, 5.0, (0.50, 0.50, 0.47), (0.22, 0.20, 0.20), lit=((2, 1),)), -17.0, 13.5)
        g.box((6.9, 3.0, 0.0), (8.1, 8.5, 0.04), (0.30, 0.29, 0.27))                                                                           # Gartenweg der Nachbarn
        for px_ in (-2.7, 2.7):                                                                                                                # Waeschepfaehle (T-Form) und zwei Leinen
            I.capsule(g, (px_, 0.2, 0.0), (px_, 0.2, 1.86), 0.035, 0.03, (0.34, 0.35, 0.37), 10); I.capsule(g, (px_, -0.12, 1.84), (px_, 0.52, 1.84), 0.022, 0.022, (0.34, 0.35, 0.37), 8)
        for ly in (0.2, 0.5): I.capsule(g, (-2.7, ly, 1.82), (2.7, ly, 1.82), 0.006, 0.006, (0.80, 0.78, 0.70), 6, ends=(False, False))
        def tuch(x0, x1, y_, z1, col, seed):                                                                                                   # haengendes Waeschestueck mit weichen Falten
            r2 = np.random.default_rng(seed); nx_ = 13; xs_ = np.linspace(x0, x1, nx_); zs_2 = np.linspace(1.815, z1, 7); ph = r2.uniform(0, 6)
            P = np.array([[(x_, y_ + 0.035 * (1.815 - z_) * math.sin(x_ * 9.0 + ph), z_) for x_ in xs_] for z_ in zs_2]); I.gitter(g, P, tuple(c_ * 0.72 for c_ in col), 0.0, wrap=False, out=((x0 + x1) / 2, -30.0, 1.2))
        tuch(-2.35, -0.95, 0.2, 0.62, (0.80, 0.79, 0.74), 1); tuch(-0.80, -0.22, 0.2, 1.05, (0.62, 0.68, 0.76), 2); tuch(-2.2, -1.3, 0.5, 0.95, (0.74, 0.66, 0.50), 3); tuch(-1.1, -0.5, 0.5, 1.2, (0.80, 0.79, 0.74), 4)
        tuch(0.12, 0.66, 0.2, 1.12, (0.72, 0.42, 0.34), 5)                                                                                     # das Stueck, das sie gerade anklammert
        I.put(g, I.crate(0.62, 0.42, 0.30, (0.62, 0.50, 0.32)), 1.45, -0.75, 0.0, 0.3); I.put(g, lump((0.80, 0.79, 0.74), 5, 0.26, 7, [(0.80, 0.79, 0.74), (0.62, 0.68, 0.76), (0.74, 0.66, 0.50)]), 1.45, -0.75, 0.22)
        self.hof = R.mesh(g); inst = []
        for _ in range(420):
            x, y = rng.uniform(-150, 150), rng.uniform(55, 150); inst.append(tree_row(rng, x, y))
        for x, y in ((-9.5, 9.5), (15.5, 8.0), (-28.0, 6.0), (22.0, 16.0)): inst.append(tree_row(rng, x, y, 0, 6, 9))
        self.hof_trees = R.mesh(tg, np.array(inst, np.float32))
        self.NB = [(3.25, 3.50, math.atan2(-0.32 - 3.50, 0.40 - 3.25)), (4.45, 3.50, math.atan2(-0.32 - 3.50, 0.40 - 4.45))]          # beide sind Petra zugewandt
        self.hof_c = {}                                                                                                                       # Haltungen je Bild, bei Bedarf gebaut (siehe hof_leute)
        self.hof_sh = [(0.40, -0.32, 0.03, 0.36), (1.05, 0.0, 0.03, 0.26), (3.25, 3.50, 0.03, 0.36), (4.45, 3.50, 0.03, 0.38)]
        # ---- Wohnzimmer: Proben am Tisch (alle vier lehnen sich zurueck, Haende im Schoss), Ofen
        g, an = orte.wohnzimmer(); self.an = an; tx, ty = an["tisch"][:2]; tz = 0.76
        F, _ = orte.familie_am_tisch(an, haende="schoss", nod=0.18); self.room = R.mesh(g); self.room_people = [R.mesh(f) for f in F.values()]
        self.fy = [1.52, 2.0, 2.48]; self.fx = tx; self.fz = tz + 0.26; self.frames = []
        for y, col in zip(self.fy, (CLOTH, (0.16, 0.18, 0.24), TAFT[0])):
            f = Geo()
            for sx in (-1, 1):
                for sy in (-1, 1): I.capsule(f, (tx + sx * 0.14, y + sy * 0.14, tz), (tx + sx * 0.14, y + sy * 0.14, tz + 0.262), 0.008, 0.008, (0.5, 0.5, 0.52), 8)
            I.rbox(f, (tx - 0.16, y - 0.16, tz + 0.255), (tx + 0.16, y + 0.16, tz + 0.27), col, 0.004)
            f.revolve([(1e-4, 0.0), (0.035, 0.0), (0.035, 0.012), (0.012, 0.012), (0.012, 0.09), (1e-4, 0.09)], 10, (0.86, 0.84, 0.76), center=(tx, y, tz)); self.frames.append(R.mesh(f))
        self.cflame = R.mesh(flamme(0.06, 0.012)); self.dph = rng.uniform(0, 1, (3, 110)); self.dxy = rng.uniform(-1, 1, (3, 110, 2))
        g = Geo(); steh(g, "peter", 4.20, 4.10, -0.36, kneel=True, welt=((4.60, 4.12, 0.62), (4.66, 3.92, 0.50)), lean=0.22, nod=0.15)
        I.put(g, I.cloth(0.34, 0.22, CLOTH, 0.02, 3, 6, 4), 4.60, 3.86, 0.40, -0.2); self.stove_man = R.mesh(g)
        self.pile = R.mesh(lump(CLOTH, 14, 0.6, 12, STOFF1)); self.pile_p = (4.25, 3.05)
        # ---- die drei Stoffe gross nebeneinander (Planraum)
        g = Geo(); g.quads([[(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)]], (0.075, 0.10, 0.155)); self.floor = R.mesh(g)
        self.grid = R.lines([np.array([[x, -12, 0.01], [x, 12, 0.01]], np.float32) for x in np.arange(-12, 12.1, 0.5)] + [np.array([[-12, y, 0.01], [12, y, 0.01]], np.float32) for y in np.arange(-12, 12.1, 0.5)])
        self.SX = (-1.55, 0.0, 1.55); self.SZ = 1.05; self.swatch = []
        for col in (CLOTH, (0.17, 0.19, 0.26), TAFT[0]):
            f = Geo(); I.put(f, I.cloth(1.1, 1.1, col, 0.012, 3, 14, 14), -0.55, 0.0, self.SZ - 0.02)
            for sx in (-1, 1):
                for sy in (-1, 1): I.capsule(f, (sx * 0.56, sy * 0.56, 0.0), (sx * 0.56, sy * 0.56, self.SZ + 0.03), 0.016, 0.016, (0.52, 0.53, 0.56), 10)
            f.revolve([(1e-4, 0.0), (0.10, 0.0), (0.10, 0.10), (0.03, 0.12), (0.03, 0.20), (1e-4, 0.20)], 16, (0.30, 0.31, 0.34)); self.swatch.append(R.mesh(f))
        self.sflame = R.mesh(flamme(0.30, 0.055)); self.sph = rng.uniform(0, 1, (3, 130)); self.sxy = rng.uniform(-1, 1, (3, 130, 2))
        # ---- Laden in Leipzig, Scheck
        g, la = laden(TAFT, 7); self.la = la; self.shop = R.mesh(g); vx, vy, va = la["verk"]; k1, k2 = la["kunden"]; tx_, ty_, tz_ = la["theke"]; th_ = tz_ + 0.05
        g = Geo(); pv = (vx - 0.2, vy - 0.25, va)
        f = verkaeuferin(reach=(I.lokal((pv[0] + 0.30, 4.10, th_), pv[0], pv[1], 0, va), I.lokal((pv[0] - 0.30, 4.10, th_), pv[0], pv[1], 0, va)), lean=0.10, nod=0.22, hair=(0.46, 0.32, 0.18)); I.put(g, f, pv[0], pv[1], 0, va)
        self.kopf_v = (pv[0], pv[1] - 0.16, 1.76); self.kopf_k = (k2[0] + 0.25, k2[1] - 0.09, 1.86)                       # Scheitelpunkte fuer die Sprechblasen (Guenter spricht)
        steh(g, "guenter", k2[0] + 0.25, k2[1] - 0.12, k2[2], arms=((0.15, 0.2), (0.7, 1.0)), nod=0.1, turn=0.2); I.add(g, stapel(TAFT, 4, 1.3, 0.11, 5), I.tr(2.6, ty_ + 0.1, tz_)); self.shop_a = R.mesh(g)
        cx, cy, cz = 3.66, 3.555, tz_; self.chk_p = (cx, cy, cz + 0.006); X0 = 3.62; self.peter_x = X0; self.peter_seq = []
        s = I.CAST["peter"]["h"] / 1.75
        for u in np.linspace(0, 1, 11):                                                        # Peter beugt sich vor und unterschreibt (weiche Folge von Haltungen)
            r_hang = np.array((0.06, -0.27 * s, 0.84 * s)); r_chk = np.array(I.lokal((cx + 0.060, cy - 0.070, cz + 0.085), X0, k1[1], 0, k1[2])); v = ease(u)
            g = Geo(); f = I.cast("peter", reach=(I.lokal((X0 - 0.30, 3.56, th_), X0, k1[1], 0, k1[2]), tuple(r_hang * (1 - v) + r_chk * v + np.array((0.10 * math.sin(math.pi * v), 0, 0.10 * math.sin(math.pi * v))))), lean=0.05 + 0.15 * v, nod=0.08 + 0.42 * v, turn=-0.15 * (1 - v))
            I.put(g, f, X0, k1[1], 0, k1[2]); self.peter_seq.append(R.mesh(g))
        g = Geo(); g.box((cx - 0.11, cy - 0.05, cz), (cx + 0.11, cy + 0.05, cz + 0.006), (0.80, 0.86, 0.78), 0.15)
        I.capsule(g, (cx + 0.040, cy - 0.062, cz + 0.085), (cx + 0.004, cy - 0.030, cz + 0.012), 0.005, 0.003, (0.1, 0.1, 0.14), 8); self.cheque = R.mesh(g); zl = cz + 0.012
        self.chk_lines = R.lines([np.array([[cx + x0, cy + dy, zl], [cx + x1, cy + dy, zl]], np.float32) for dy, x0, x1 in ((0.030, -0.095, 0.02), (0.012, -0.095, 0.04), (0.036, 0.05, 0.10), (0.022, 0.05, 0.10), (-0.040, -0.095, 0.0))])
        # Feste Sichtschneisen statt R.hide (Rueckmeldung 7): Baeume, die in einer Einstellung zwischen Kamera und Ziel stuenden, fehlen von
        # Anfang an – kein Baum schrumpft oder versinkt mehr, wenn die Kamera schwenkt oder der Wagen vorbeifaehrt.
        for name_, key_, mesh_, rad_ in (("lichtung", "ti_clear", "clear_trees", 9.0), ("weg", "ti_road", "road_trees", 4.5)):
            i_ = self.NAMEN.index(name_); keep = welt.freihalten(getattr(self, key_), welt.sichtachsen(lambda t, n=name_: self.cam_shot(n, t), self.T[i_] - 0.3, self.T[i_ + 1] + 0.3, 0.05), rad_)
            setattr(self, mesh_, R.instances(getattr(self, mesh_), getattr(self, key_)[keep])); print("Sichtschneise %s: %d Baeume entfernt" % (name_, int((~keep).sum())), flush=True)
        uu = np.linspace(0, 1, 90); self.sign = R.lines(np.stack([cx - 0.090 + 0.088 * uu, cy - 0.026 + 0.008 * np.sin(uu * 38) * (0.4 + 0.6 * np.sin(uu * 7.0) ** 2) + 0.004 * uu, np.full(90, zl)], 1))   # Unterschrift: nur ein Schnoerkel, kein lesbarer Name

        self.bord_p, self.bord_dy = self.grenz_anker(self.k, lambda t: self.cam_shot("karte", t), 663.6, C_CLEAR + 0.25, (0.62, 0.30))       # braucht cam_shot: erst am Ende

    @staticmethod
    def grenz_anker(k, camfn, t0, t1, want, halb=100.0):
        """Fester Platz fuer eine Beschriftung der Grenze -> (Weltpunkt, Abstand nach oben in px). Der Punkt bleibt ueber die ganze
        Einblendzeit im Bild (mit Rand) und liegt nahe der Bildstelle want (Anteil von W, H); bevorzugt wird ein Stueck, an dem die Linie
        unter der Schrift flach laeuft, und der Abstand ist so gross, dass die Schrift (halbe Breite halb) die Linie nie beruehrt.
        Einmal im __init__ bestimmt – die Schrift laeuft dann nur noch weich mit der Kamera mit, sie wechselt den Punkt nie."""
        P = np.concatenate([np.asarray(L, np.float64)[::4] for L in k.um.grenze_pts]); cams = [camfn(t) for t in np.linspace(t0, t1, 9)]; Q = []
        for c in cams:
            X = np.concatenate([P[:, :2], P[:, 2:3] * k.zs(c), np.ones((len(P), 1))], 1) @ c.VP.T; w = np.where(X[:, 3] > 1e-6, X[:, 3], np.nan)
            Q.append(np.stack([(X[:, 0] / w + 1) / 2 * W, (1 - X[:, 1] / w) / 2 * H], 1))
        Q = np.array(Q); ok = np.all(np.isfinite(Q).all(2) & (Q[:, :, 0] > 240) & (Q[:, :, 0] < W - 240) & (Q[:, :, 1] > 170) & (Q[:, :, 1] < H - 120), 0); best = None
        for i in np.nonzero(ok)[0]:
            hoch = max(float(np.nanmax(np.where(np.abs(q[:, 0] - q[i, 0]) < halb, q[i, 1] - q[:, 1], 0.0))) for q in Q)       # so weit steigt die Linie neben dem Punkt ueber ihn
            e = float(((Q[:, i, 0] - want[0] * W) ** 2 + (Q[:, i, 1] - want[1] * H) ** 2).mean()) + (6.0 * hoch) ** 2
            if best is None or e < best[0]: best = (e, P[i].copy(), hoch + 30.0)
        return (best[1], best[2]) if best else (np.array(k.bp, float), 34.0)

    # ------------------------------------------------------------------ Bewegungen
    @staticmethod
    def car_x(ta):
        """Wagen auf dem Waldweg: 80 km/h, bremst ab 690.9."""
        if ta < 690.9: return -66.0 + 22.0 * (ta - 689.2)
        u = min((ta - 690.9) / 2.4, 1.0); return -66.0 + 22.0 * 1.7 + 22.0 * 2.4 * (u - u * u / 2)

    def laeufer(self, ta):
        """[(Netz, Matrix, (x, y, z))] der vier Rennenden zur Zeit ta."""
        out = []
        for key, a, b, v in self.RUN:
            a, b = np.array(a), np.array(b); L = float(np.linalg.norm(b - a)); weg = min(max(v * (ta - (C_FLEE - 0.35)), 0.0), L); p = a + (b - a) * weg / L; w = math.atan2(b[1] - a[1], b[0] - a[0])
            zy, ms = self.gait[key]; z = self.hq(p[0], p[1]); out.append((ms[int(weg / zy * 12) % 12], I.place(p[0], p[1], z, w), (p[0], p[1], z)))
        return out

    def cam(self, ta):
        i = min(max(0, bisect_right(self.T, ta) - 1), len(self.T) - 1); return self.cam_shot(self.NAMEN[i], ta)

    def cam_shot(self, name, ta):
        k = self.k; px, py, hp = orte.PN[0], orte.PN[1], k.hp; an, an2, la = self.an, self.an2, self.la; sp = self.spot3
        mx, my = px + 30000, py + 150000; m2 = an2["mitte"]; lx, ly, lz = la["mitte"]; tx = an["tisch"][0]; cp = self.chk_p
        if name == "rueck": return Rechnung.rueck_cam(hp, ta)
        if name == "fahrt": return self.nah.cam(ta, dist=float(os.environ.get("DIST", "38")), el=float(os.environ.get("EL", "13")), seite=float(os.environ.get("SEITE", "30")))
        if name == "rennen":
            u = ramp(ta, C_FLEE - 0.25, C_ROAD + 0.25); return cam_auge((9.0, 5.0, 2.8), (mix(-5.0, -2.5, u), mix(-1.5, -9.5, u), 1.1))
        if name == "weg":
            u = ramp(ta, 690.4, 691.7); x = min(self.car_x(ta), self.car_x(690.5)); return cam_auge(self.CAM_W, (mix(x + 0.5, self.BX, u), 0.0, mix(1.25, 0.7, u)))
        K = dict(naehen=[(C_SEW - 0.25, (m2[0], m2[1], m2[2], 7.6, -28, 21)), (C_NIGHT + 0.25, (2.2, 1.8, 0.85, 3.9, -62, 16))],
                 nacht=[(C_NIGHT - 0.25, (0, 2, 4.4, 50, -14, 7)), (C_SEW2 + 0.25, (0.4, 0, 6.2, 21, -4, 4))],
                 naehen2=[(C_SEW2 - 0.25, (2.7, 1.9, 0.9, 6.6, -72, 25)), (C_LOAD + 0.25, (2.6, 1.9, 0.9, 6.0, -40, 20))],
                 verladen=[(C_LOAD - 0.25, (-4.6, -7.4, 1.2, 14, -42, 13)), (C_MAP + 0.25, (-5.2, -7.6, 1.2, 10.5, -26, 10))],
                 karte=[(C_KARTE - 0.25, (px, (py + sp[1]) / 2 - 3000, hp, 56000, 180, 38)), (C_CLEAR + 0.25, (sp[0], sp[1] - 3500, hp, 30000, 176, 32))],
                 lichtung=[(C_CLEAR - 0.25, (-1, 0, 1.5, 42, -32, 21)), (670.8, (-7.6, 0.3, 1.1, 13.5, 16, 12)), (C_QUARRY + 0.25, (-3, 0, 1.5, 28, 34, 15))],
                 bruch=[(C_QUARRY - 0.25, (0, 8, 8.5, 58, -14, 8)), (C_SHADOW + 0.25, (0, 9.5, 6.4, 33, 7, 6))],          # naeher als bisher: alle vier sind als Menschen zu erkennen
                 schatten=[(C_SHADOW - 0.25, (-13, -1.5, 1.8, 30, -70, 7)), (C_FLEE + 0.25, (-14, -2.0, 1.8, 27.5, -72, 6.5))],  # ruhiger, weiter Ausschnitt: alle vier bleiben im Bild
                 gardine=[(C_LOST - 0.25, (17.7, -2.6, 1.75, 10.5, 12, 5)), (C_ZAUN + 0.25, (18.3, -2.2, 1.8, 8.6, 17, 5))],
                 zaun=[(C_ZAUN - 0.25, (2.3, 1.9, 1.45, 7.8, 24, 1.5)), (C_ROOM + 0.25, (2.6, 2.2, 1.45, 6.8, 28, 1.0))],
                 zimmer=[(C_ROOM - 0.25, (tx, 1.75, 0.98, 4.6, -38, 23)), (C_STOVE + 0.25, (tx, 1.58, 1.0, 2.5, -54, 20))],
                 ofen=[(C_STOVE - 0.25, (4.3, 3.5, 0.65, 4.3, 44, 17)), (713.2, (4.6, 3.75, 0.6, 3.0, 58, 12)), (C_TEST + 0.25, (4.5, 3.7, 0.65, 3.6, 68, 15))],
                 test=[(C_TEST - 0.25, (tx, 2.0, 1.0, 4.9, -34, 25)), (C_STOFF + 0.25, (tx, 2.0, 1.0, 3.2, -50, 22))],
                 stoffe=[(C_STOFF - 0.25, (0, 0, 0.72, 5.3, 0, 14)), (C_MAP2 + 0.25, (0.15, 0, 0.72, 4.7, 4, 12))],
                 leipzig=[(C_MAP2 - 0.25, (px + 8000, py + 30000, 0, 150000, 0, 56)), (741.6, (mx, my, 0, 640000, 0, 66)), (743.4, (mx, my, 0, 640000, 0, 66)), (747.6, (px + 22000, py + 26000, 0, 250000, 4, 60)), (C_SAIL + 0.25, (px + 22000, py + 26000, 0, 242000, 5, 60))],
                 segel=[(C_SAIL - 0.25, (lx + 1.9, ly - 0.1, lz + 0.1, 8.2, -42, 16)), (752.2, (lx + 0.9, ly + 0.2, lz + 0.15, 6.2, -34, 14)), (754.6, (cp[0] - 0.03, cp[1], cp[2] + 0.03, 1.35, -52, 58)), (A1, (cp[0] - 0.04, cp[1], cp[2], 0.80, -58, 64))])[name]
        return campath(K, ta)

    def innen(self, cam, an, netze, kraft=1.0, extra=None):
        R = self.R; R.env.update(**ROOM_ENV); R.hide = 0.0; orte.licht(R, an, netze, kraft)
        if extra is not None: R.lights = R.lights[:3] + [extra]
        R.begin(cam, fog=0.0, innen=True)

    def aussen(self, cam, lights, hide=0.0, fog=0.004, dark=1.0):
        R = self.R; e = dict(NIGHT_ENV); e["sunCol"] = tuple(c * dark for c in e["sunCol"]); e["skyCol"] = tuple(c * dark for c in e["skyCol"]); R.env.update(**e)
        R.hide = hide; R.lights = list(lights)[:4]; R.begin(cam, fog=fog)

    def hof_leute(self, ta):
        """Gartenszene (Rueckmeldung 7, Nacharbeit): Petra klammert EIN Waeschestueck an (Arme einmal ruhig hoch, klammern, sinken), haelt
        inne und dreht den Kopf leicht zu den Nachbarn; der Sohn schaut zur Mutter; die Nachbarn stehen ruhig (sie: eine Hand am Zaun,
        er: Arme verschraenkt), ihre Koepfe folgen kaum merklich – jede Figur mit eigenem Takt. Netze je Bild (1/30 s) im Zwischenspeicher."""
        R, C = self.R, self.hof_c; k = int(round((ta - C_ZAUN) * 30)); t_ = C_ZAUN + k / 30.0; out = []
        if ("p", k) not in C:
            def hand(lo, hi, t0):                                                                  # Weg einer Hand: haengt -> Leine -> haengt, vorn am Koerper vorbei
                u = ease(ramp(t_, t0, t0 + 1.0)) * (1 - ease(ramp(t_, t0 + 1.75, t0 + 2.7))); w = 0.010 * math.sin((t_ - t0) * 10.0) * pulse(t_, t0 + 1.05, t0 + 1.7, 0.2, 0.2)
                return (mix(lo[0], hi[0], u), mix(lo[1], hi[1], u) + 0.10 * math.sin(math.pi * u), mix(lo[2], hi[2], u) + w), u
            pl, ul = hand((0.16, -0.27, 0.66), (0.16, 0.2, 1.80), 697.45); pr, ur = hand((0.64, -0.27, 0.66), (0.62, 0.2, 1.80), 697.62); dr = ease(ramp(t_, 700.15, 701.05))   # dr: sie wendet sich den Nachbarn zu
            g = Geo(); steh(g, "petra", 0.40, -0.32, math.pi / 2 - 0.22 * dr, welt=(pl, pr), turn=-0.80 * dr, nod=0.05 - 0.17 * max(ul, ur)); C[("p", k)] = R.mesh(g)
            q = int(round(8 * max(ul, ur)))
            if ("s", q) not in C:                                                                  # der Fuenfjaehrige schaut zur Mutter hoch, der Blick folgt ihren Haenden
                g = Geo(); steh(g, "sohn", 1.05, 0.0, math.atan2(-0.32, 0.40 - 1.05), nod=-0.24 - 0.012 * q, arms=((0.3, 0.3), (0.2, 0.2))); C[("s", q)] = R.mesh(g)
            C[("ps", k)] = C[("s", q)]
        out += [C[("p", k)], C[("ps", k)]]
        for j, (x_, y_, a_) in enumerate(self.NB):
            tn = (0.07 * math.sin(0.8 * (ta - 697.0)), 0.05 * math.sin(0.55 * (ta - 695.3)))[j]; q = int(round(tn / 0.008))
            if ("n", j, q) not in C:
                if j == 0: f = I.figur(h=1.60, coat=(0.36, 0.30, 0.30), hair=(0.60, 0.58, 0.56), skirt=1, style="dutt", nod=0.03, lean=0.05, turn=q * 0.008,
                                       arms=((0.08, 0.15), (0.0, 0.0)), reach=(None, I.lokal((x_ - 0.30, 3.14, 1.16), x_, y_, 0, a_)))             # Nachbarin: eine Hand auf dem Zaun
                else: f = I.figur(h=1.76, coat=(0.28, 0.30, 0.30), hair=(0.30, 0.28, 0.26), nod=0.04, lean=-0.02, turn=q * 0.008,
                                  reach=((0.21, -0.07, 1.20), (0.23, 0.09, 1.13)))                                                                  # Nachbar: Arme verschraenkt
                g = Geo(); I.put(g, f, x_, y_, 0.0, a_); C[("n", j, q)] = R.mesh(g)
            out.append(C[("n", j, q)])
        return out

    def rauch(self, ph, xy0, x, y, z0, top, through, ta, hub=0.62, breit=0.06, korn=0.0065, a=1.0):
        """Heissluft als Punkte: geht durch den Stoff (through) oder staut sich darunter und quillt seitlich weg."""
        u = (ph + ta * 0.5) % 1.0; n = len(ph)
        if through: z = z0 + hub * u; sp = breit * (1 + 0.8 * u)
        else: z = np.minimum(z0 + hub * u, top - 0.03 * hub * (1 + ph[::-1])); sp = breit + breit * 3.6 * np.clip((z0 + hub * u - top) / (0.65 * hub), 0, 1)
        xy = xy0 * (sp if np.isscalar(sp) else sp[:, None]); kk = korn * np.sin(np.pi * u) ** 0.5 * a
        return np.stack([x + xy[:, 0], y + xy[:, 1], z, kk, np.full(n, 1.0), np.full(n, 0.70), np.full(n, 0.34)], 1)

    def frame(self, t):
        self.fade = 1 - ramp(t + A0, A1 - 0.3, A1); return schnitt(self, t)       # kein Aufblenden: die Rueckfahrt kommt aus c08

    def shot(self, i, ta):
        name = self.NAMEN[i]; R, k = self.R, self.k; cam = self.cam_shot(name, ta); d = cam.dist; o = Overlay(cam); an, an2, la = self.an, self.an2, self.la; hq = self.hq
        G = lambda a, b, kk=0.5: tuple(c * kk * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        flick = 0.85 + 0.15 * math.sin(ta * 23) * math.sin(ta * 7.3)
        if name == "rueck":                                                          # ---- zurueck nach Poessneck
            Rechnung.rueck_bild(k, self.rueck, cam, ta, o)
        elif name in ("naehen", "naehen2"):                                          # ---- Dachkammer
            two = name == "naehen2"; Mw = I.tr(2.56, 1.9, 0.36) @ I.rx(ta * 7.0); s = 0.30 + 0.62 * ramp(ta, C_SEW2, 655.0); Mh = I.tr(3.75, 2.85, 0.0) @ I.sc(s, s, s)
            self.innen(cam, an2, [self.attic, self.sewer, self.pedal] + ([(self.heap, Mh)] if two else [])); R.draw(self.attic); R.draw(self.sewer)
            R.draw(self.pedal, glow=G(645.2, 646.8, 0.6)); R.draw(self.wheel, Mw)
            if two:
                R.draw(self.heap, Mh, glow=G(654.4, C_LOAD, 0.16))
                Z.faden(o, ta, 650.4, C_LOAD + 0.1, ["idee", Z.S("ballon1", 653.3)], zahl="7 WEEKS SINCE THE DECISION")      # "by the end of April" ab 653,4; 7. Maerz -> Ende April = 7 Wochen
            else:
                mp = self.mach_p; o.tag((mp[0], mp[1], mp[2] + 0.28), "SEWING MACHINE · 40 YEARS OLD", pulse(ta, 643.6, C_NIGHT), 90, -110, 22)
                o.tag((2.2, 1.68, 0.05), "FOOT PEDAL", pulse(ta, 645.3, C_NIGHT), 110, 60, 22, AMBER)
                o.note("Attic, sewing machine and figure are generic models – not the real room or person · fabric colour assumed", pulse(ta, C_SEW + 0.3, C_NIGHT - 0.2))
        elif name == "nacht":                                                        # ---- nachts: nur das Dachfenster ist hell
            L = [(self.lamps[1], 16.0, (0.9, 0.74, 0.5)), (self.lamps[2], 16.0, (0.9, 0.74, 0.5)), (self.lamps[0], 16.0, (0.9, 0.74, 0.5))]
            self.aussen(cam, L, 0.0, 0.003, 1.6); R.draw(self.street); R.draw(self.street_trees); R.draw(self.attic_win, emis=0.9 + 0.1 * flick)
            o.note("Generic street and houses – not the real address", pulse(ta, C_NIGHT + 0.3, C_SEW2 - 0.2))
        elif name == "verladen":                                                     # ---- Verladen bei Nacht
            L = [((-6.5, -5.2, 2.4), 10.0, (0.85, 0.70, 0.48)), ((3.5, -8.0, 0.8), 14.0, (0.8, 0.76, 0.6)), (self.lamps[1], 18.0, (0.9, 0.74, 0.5))]
            self.aussen(cam, L, 0.0, 0.003, 1.7); R.draw(self.street); I.schatten(R, cam, self.load_sh, 0.5, hub=0.03); R.draw(self.street_trees)
            M = U.place(-2.1, -8.0, 0.06, 0.0); R.draw(self.rig0, M); R.draw(self.beam, M, alpha=0.10, lit=0, depth_write=False); R.draw(self.load)
            o.note("Generic street and houses – not the real address · figures are generic models · " + NOTE_WER, pulse(ta, C_LOAD + 0.3, C_MAP - 0.2))
        elif name == "fahrt":                                                        # ---- unterwegs nach Sueden (echtes Tempo)
            k.draw(cam, ta, hide=0.0, lights=[self.nah.licht(ta)]); self.nah.draw(cam, ta)
            o.note(NOTE_MAP.replace("villages:", "villages, forest:"), pulse(ta, C_MAP, C_KARTE))
        elif name == "karte":                                                        # ---- Uebersicht: die Lichtung, 10 km vor der Grenze
            k.draw(cam, ta, glow=0.2); zs = k.zs(cam); self.fern.draw(cam, ta, fern=True); sp = self.spot3
            R.line(self.L10, (1.0, 0.92, 0.74), 2.4, ramp(ta, 663.4, 664.0), 1.6, to=ramp(ta, 663.6, 665.4), dash=350.0, depth=False)
            tw = k.um.towns["Pößneck"]; q = cam.px((tw[0], tw[1], tw[2] * zs))          # wie um.labels, aber zum Bildrand hin weich aus (um.labels schaltet 60 px vor dem Rand hart ab)
            if q: o.text((q[0], q[1] - 30), "PÖSSNECK", "Inter-Bold.otf", 30, AMBER, 1 - ramp(q[1], H - 230, H - 90), "m", 2.0)
            o.tag((sp[0], sp[1], sp[2] * zs), "FOREST CLEARING", pulse(ta, 663.3, C_CLEAR + 0.2), -150, -70, 26, AMBER, sub="exact spot not known")
            q = cam.px(((sp[0] + k.bp[0]) / 2, (sp[1] + k.bp[1]) / 2, sp[2] * zs))
            if q: o.text((q[0] + 22, q[1] - 14), "10 KM", "Inter-Bold.otf", 26, TEXT, pulse(ta, 664.6, C_CLEAR + 0.2), "l", 2.0)
            # "THE BORDER" haengt an EINEM festen Punkt der Grenze (Rueckmeldung 7, 3:40: das Wort sprang – k.grenzpunkt waehlt je Bild den
            # Grenzpunkt, der einer Bildstelle am naechsten liegt, und wechselte waehrend der Kamerafahrt von Stuetzpunkt zu Stuetzpunkt).
            qb = cam.px((self.bord_p[0], self.bord_p[1], self.bord_p[2] * zs))
            if qb: o.text((qb[0], qb[1] - self.bord_dy), "THE BORDER", "Inter-Bold.otf", 20, RED, pulse(ta, 663.6, C_CLEAR + 0.2), "m", 3.0)
            o.note(NOTE_MAP + " · test site not documented – shown 10 km from the border, as told", pulse(ta, C_KARTE, C_CLEAR))
        elif name == "lichtung":                                                     # ---- Lichtung: die Huelle bleibt liegen
            burn = pulse(ta, 669.4, C_QUARRY + 0.3, 0.5, 0.3) * flick
            self.aussen(cam, [((-11.0, -1.9, 1.0), 13.0, (1.0, 0.8, 0.5)), ((-7.4, 0, 1.3), 34.0, tuple(1.8 * burn * c for c in FIRE)), ((-13, -9, 1.5), 22.0, (0.7, 0.68, 0.56)), ((4, 6, 5.0), 30.0, (0.30, 0.34, 0.44))], 0.0, 0.003, 1.9)
            R.draw(self.clearing); I.schatten(R, cam, self.clear_sh, 0.5, hub=0.10); R.draw(self.clear_trees)
            R.draw(self.rig0, self.clear_car); R.draw(self.beam, self.clear_car, alpha=0.05, lit=0, depth_write=False); R.draw(self.clear_people, glow=G(667.0, 669.2, 0.07))
            lay = ramp(ta, C_CLEAR - 0.6, 668.8); puff = pulse(ta, 669.9, C_QUARRY + 0.4, 1.8, 1.0) * (0.75 + 0.25 * math.sin(ta * 1.9))
            R.draw(self.lieg, I.tr(-7.0, 0, 0.10) @ I.sc(0.30 + 0.70 * lay, 1, 1), emis=0.15 + 0.9 * burn)
            if puff > 0.01: R.draw(self.blase, I.tr(-4.3, 0, 0.14) @ I.sc(2.7 * (0.75 + 0.25 * puff), 1.15 + 0.35 * puff, 0.02 + 1.05 * puff), emis=0.15 + 1.5 * burn)
            if burn > 0.02: R.draw(self.flame, I.tr(-8.45, 0, 1.03) @ I.ry(math.pi / 2) @ I.sc(1.5, 1.5, 1.2 + 0.25 * flick), emis=3.0 * burn, lit=0)
            o.note("Symbolic scene: clearing, burner and figures are generic models · shape and colour of the first balloon assumed · " + NOTE_WER, pulse(ta, C_CLEAR + 0.3, C_QUARRY - 0.2))
        elif name in ("bruch", "schatten"):                                          # ---- Steinbruch, dann der Schatten
            sh = name == "schatten"; qb_ = pulse(ta, 678.4, C_FLEE + 0.3, 0.8, 0.3) * flick * (0.45 if sh else 1.0); tp = self.torch_p
            dir0 = math.atan2(self.shadow_p[1] - tp[1], self.shadow_p[0] - tp[0]); sweep = dir0 + 0.34 * math.cos((ta - C_SHADOW) * 1.45) * (1 - ramp(ta, 685.2, 686.0)); hit = max(0.0, 1 - abs(sweep - dir0) / 0.16) if sh else 0.0
            L = [((0, 12.4, 3.4), 46.0, tuple(2.0 * qb_ * c for c in FIRE)), ((3.4, 9.6, 1.0), 13.0, (1.0, 0.8, 0.5)), ((0, -6, 14.0), 60.0, (0.30, 0.34, 0.46))]
            if sh: L.append(((tp[0] + 22 * math.cos(sweep), tp[1] + 22 * math.sin(sweep), 2.0), 26.0, (0.85, 0.85, 0.74)))
            self.aussen(cam, L, 0.0, 0.0015 if not sh else 0.003, 1.9 if sh else 2.2)
            Mq = U.place(self.CAR_Q[0], self.CAR_Q[1], hq(*self.CAR_Q[:2]), self.CAR_Q[2])
            R.draw(self.quarry_floor); I.schatten(R, cam, (self.qf_sh if sh else self.q_sh) + [(self.CAR_Q[0] + 2.0, self.CAR_Q[1], hq(*self.CAR_Q[:2]), 4.6, 1.15, self.CAR_Q[2])], 0.5, hub=0.12); R.draw(self.quarry); R.draw(self.quarry_trees)
            sw = pulse(ta, 678.6, C_FLEE + 0.3, 2.4, 0.3) * (0.8 + 0.2 * math.sin(ta * 1.6))
            R.draw(self.hang[int(round(sw * 12))], I.tr(0, self.HY, 0), emis=0.35 + 2.2 * qb_); R.line(self.ropes, (0.7, 0.66, 0.56), 0.05, 0.9, 0.8, meters=True)
            if qb_ > 0.02: R.draw(self.flame, I.tr(0, 12.3, hq(0, 12.3) + 1.25) @ I.sc(1.4, 1.4, 1.5 + 0.3 * flick), emis=3.0 * qb_, lit=0)
            R.draw(self.rig0, Mq)                                                    # der Wagen mit Haenger steht von Anfang an im Bruch
            if not sh: R.draw(self.q_all, glow=G(676.0, 678.4, 0.08))
            else:
                R.draw(self.q_freeze)
                R.draw(self.torch, I.tr(*tp) @ I.rz(sweep), alpha=0.045, lit=0, depth_write=False)
                zy, ms = self.shadow; weg = 0.55 * (ta - C_SHADOW + 0.3); sx, sy = self.shadow_p[0] + 0.3, self.shadow_p[1] - 1.6 + weg
                R.draw(ms[int(weg / zy * 12) % 12], I.place(sx, sy, hq(sx, sy), math.pi / 2), glow=tuple(c * (0.02 + 0.10 * hit) for c in (0.8, 0.85, 1.0)))
            o.note("Symbolic scene: quarry, rock face and figures are generic models – the real place is not shown · " + NOTE_WER, pulse(ta, C_QUARRY + 0.3, C_FLEE - 0.2))
        elif name == "rennen":                                                       # ---- alle rennen zum Wagen
            cx, cy, ca = self.CAR_Q; Mc = U.place(cx, cy, hq(cx, cy), ca); run = self.laeufer(ta)
            L = [((cx - 9, cy, 1.5), 26.0, (0.85, 0.82, 0.66)), ((3.4, 9.6, 1.0), 13.0, (1.0, 0.8, 0.5)), ((0, -4, 12.0), 50.0, (0.34, 0.38, 0.50)), ((cx + 7, cy, 1.0), 7.0, (0.9, 0.12, 0.08))]
            self.aussen(cam, L, 0.0, 0.003, 2.0); R.draw(self.quarry_floor)
            I.schatten(R, cam, [(p[0], p[1], p[2], 0.38) for _, _, p in run] + [(cx + 2.0, cy, hq(cx, cy), 4.6, 1.15, ca)], 0.5, hub=0.12)
            R.draw(self.quarry); R.draw(self.quarry_trees); R.draw(self.rig0, Mc); R.draw(self.beam, Mc, alpha=0.12, lit=0, depth_write=False)
            for m, M, _ in run: R.draw(m, M)
            o.note("Symbolic scene: quarry and figures are generic models · " + NOTE_WER, pulse(ta, C_FLEE + 0.2, C_ROAD - 0.1))
        elif name == "weg":                                                          # ---- Waldweg: die Huelle rutscht vom Haenger und reisst
            lost = False; z = self.RZ; bx1 = self.BX
            if not lost:
                x = self.car_x(ta); M = U.place(x, 0, z, 0.0)
                L = [((x + 12, 0, 1.5), 30.0, (0.85, 0.82, 0.66)), ((x - 7.2, 0, 0.5), 4.5, (0.55, 0.07, 0.05)), ((bx1, -2, 6.0), 22.0, (0.34, 0.38, 0.50))]
                self.aussen(cam, L, 0.0, 0.006, 1.9); R.draw(self.road); R.draw(self.road_trees)
                R.draw(self.rig4, M); R.draw(self.beam, M, alpha=0.14, lit=0, depth_write=False)
            else:
                x = bx1 + 13.0; M = U.place(x, 0, z, 0.0)
                L = [((bx1 - 1, 0.2, 1.6), 11.0, (0.85, 0.78, 0.6)), ((x - 7.0, 0, 1.0), 10.0, (0.9, 0.14, 0.09)), ((bx1, -2, 6.0), 24.0, (0.34, 0.38, 0.50)), ((x + 12, 0, 1.5), 30.0, (0.85, 0.82, 0.66))]
                self.aussen(cam, L, 0.0, 0.008, 1.9); R.draw(self.road); I.schatten(R, cam, self.lost_sh, 0.45, hub=0.05); R.draw(self.road_trees); R.hide = 0.0
                R.draw(self.rig0, M); R.draw(self.beam, M, alpha=0.10, lit=0, depth_write=False)
            # Ablauf ohne Durchblenden (alles deckend, keine Einzeldreiecke, kein Farbsprung): das Paket rutscht hinten vom Haenger (690,4–691,4,
            # "slides off the trailer"), landet auf dem Weg und sackt zusammen; es teilt sich in zwei Haelften, aus denen sich nach vorn und nach
            # hinten je eine Bahn herauszieht (bis 693,0, "and tears apart"). Die Haelften werden dabei flach und verschwinden unter ihrer Bahn.
            sl = ramp(ta, 690.4, 691.4); aus = ramp(ta, 691.3, 692.8); weit = ramp(ta, 691.6, 693.0); bx0 = self.car_x(ta) - 4.15; gl = G(691.4, 693.8, 0.12)
            fall = sl * sl; kipp = 0.30 * math.sin(math.pi * min(sl * 1.15, 1.0))                # hinten ueber die Kante: erst weg, dann hinunter, dabei kurz gekippt
            hell = tuple(g_ + 0.20 * aus * c_ for g_, c_ in zip(gl, (1.0, 0.97, 0.90)))          # das Paket naehert sich der Helligkeit der offen liegenden Bahn
            sx, sy, sz = mix(0.10, 1.0, aus), mix(0.45, 1.0, aus), mix(0.10, 1.0, aus); nah = mix(-0.25, 1.9, weit)        # nahes Ende der Bahn: erst unter dem Paket, am Ende 1,9 m daneben
            for j, sg in enumerate((-1, 1)):
                if aus <= 0 and j: break                                                 # vor dem Aufprall: ein Paket
                mx = bx1 + sg * (nah + 1.5 * sx) * aus                                  # Haelfte wandert mit ihrer Bahn mit
                R.draw(self.bundle, I.tr(mix(bx0, mx, sl), 0.3 * sl + 0.4 * sg * aus, mix(z + 0.82, z + 0.05, fall)) @ I.ry(-kipp) @ I.sc(1.0 - 0.15 * aus, 1.0 - 0.2 * aus, 1.0 - 0.95 * aus), glow=hell)
                if aus > 0: R.draw(self.torn[j], I.tr(bx1 + (nah if sg > 0 else -nah - 4.6 * sx), 0.4 * sg * aus, z + 0.08) @ I.rz(0.12 * sg * aus) @ I.sc(sx, sy, sz), glow=gl)
            if lost: R.draw(self.lost)
            o.note("Symbolic scene: forest road, car and figures are generic models · " + NOTE_WER, pulse(ta, C_ROAD + 0.2, C_ROOM - 0.2))
        elif name == "gardine":                                                      # ---- Alltag: abends auf der Strasse, hinter der Gardine steht jemand
            L = [((17.5, -7.0, 3.2), 11.0, (0.62, 0.66, 0.80)), (self.lamps[2], 18.0, (0.9, 0.74, 0.5)), (self.lamps[1], 18.0, (0.9, 0.74, 0.5))]
            self.aussen(cam, L, 0.0, 0.003, 1.7); R.draw(self.street); R.draw(self.street_trees)
            zug = 1.0 - 0.72 * ease(ramp(ta, 694.5, 695.6)); xr = self.win_p[0] + 0.55                                    # die Gardine wird zur Seite gerafft (bleibt im Rahmen)
            R.draw(self.watch, emis=0.9); R.draw(self.gardine, I.tr(xr, 0, 0) @ I.sc(zug, 1, 1) @ I.tr(-xr, 0, 0), emis=0.85)
            weg = 1.15 * (ta - (C_LOST - 0.3)); x = 14.2 + weg; tn = ramp(ta, 694.9, 696.4) * (len(self.pass_) - 1)
            I.schatten(R, cam, [(x, -4.2, 0.17, 0.36)], 0.45, hub=0.03); R.draw(self.pass_[int(round(tn))][int(weg / self.pass_zy * 24) % 24], I.place(x, -4.2, 0.16, 0.0))
            o.note("Symbolic everyday scene: generic street, houses and figures – not real places or people", pulse(ta, C_LOST + 0.3, C_ZAUN - 0.2))
        elif name == "zaun":                                                         # ---- Alltag: Waesche aufhaengen, die Nachbarn schauen ueber den Zaun
            env0 = dict(R.env); L = [((0.5, -5.5, 2.6), 12.0, (0.42, 0.36, 0.30)), ((7.0, 7.0, 2.2), 9.0, (0.8, 0.62, 0.40))]            # frueher Abend: Himmel am Horizont warm, oben kuehl, deutlich mehr Grundlicht
            R.env.update(sunDir=(-0.75, -0.45, 0.35), sunCol=(0.95, 0.74, 0.56), skyCol=(0.62, 0.68, 0.86), gndCol=(0.20, 0.20, 0.22), fogCol=(0.50, 0.40, 0.38), zenith=(0.15, 0.22, 0.40), stars=0.0)
            R.hide = 0.0; R.lights = L; R.begin(cam, fog=0.006); R.draw(self.hof); I.schatten(R, cam, self.hof_sh, 0.40, hub=0.04); R.draw(self.hof_trees)
            for m_ in self.hof_leute(ta): R.draw(m_)
            R.env.clear(); R.env.update(env0)
            o.note("Symbolic everyday scene: generic garden and figures – not real places or people", pulse(ta, C_ZAUN + 0.3, C_ROOM - 0.2))
        elif name in ("zimmer", "ofen", "test"):                                     # ---- Wohnzimmer: der Stoff, der Ofen, die Proben
            if name == "ofen":
                fire = 0.8 + 0.2 * math.sin(ta * 17) * math.sin(ta * 5.1); s = 1.0 - 0.62 * ramp(ta, 713.6, C_TEST - 0.3); Mp = I.tr(self.pile_p[0], self.pile_p[1], 0.0) @ I.sc(s, s, s)
                R.env.update(**ROOM_ENV); R.hide = 0.0; orte.licht(R, an, [self.room, self.stove_man, (self.pile, Mp)], 0.55)
                R.lights = R.lights[:2] + [((4.28, 4.00, 0.92), 2.0, tuple(0.7 * fire * c for c in FIRE)),        # Punkt 30: nahes warmes Licht vor Gesicht und Schultern (statt der schwachen Eckaufhellung)
                                           ((4.50, 3.95, 0.50), 5.6, tuple(2.6 * fire * c for c in FIRE))]         # das Feuer selbst: staerker und weiter als bisher
                R.begin(cam, fog=0.0, innen=True)
                R.draw(self.room); R.draw(self.stove_man, glow=tuple(0.05 * fire * c for c in FIRE)); R.draw(self.pile, Mp, glow=G(708.4, 711.2, 0.16))
            else:
                self.innen(cam, an, [self.room] + self.room_people + self.frames[:1 if name == "zimmer" else 3]); R.draw(self.room)
                for m in self.room_people: R.draw(m)
                three = ramp(ta, 721.6, 723.0) if name == "test" else 0.0; D = []
                for j in range(3):
                    al = 1.0 if j == 0 else three
                    if al <= 0: continue
                    R.draw(self.frames[j], alpha=min(al, 0.9999) if al < 1 else 1.0, glow=G(704.2, 708.0, 0.30) if j == 0 else (0, 0, 0))
                    R.draw(self.cflame, I.tr(self.fx, self.fy[j], 0.76 + 0.09), emis=2.5 * al, lit=0); D.append(self.rauch(self.dph[j], self.dxy[j], self.fx, self.fy[j], 0.86, self.fz, j == 0, ta, a=al))
                R.draw(R.instances(self.dots, np.concatenate(D)), emis=0.8, lit=0)
                if name == "zimmer": o.tag((self.fx, self.fy[0], self.fz + 0.02), "TENT LINING", pulse(ta, 704.4, C_STOVE), 120, -150, 22)
            o.note(NOTE_IN + " · test set-up and fabric colours are symbolic", pulse(ta, self.T[i] + 0.3, self.T[i + 1] - 0.2))
        elif name == "stoffe":                                                       # ---- die drei Stoffe gross nebeneinander; der gewaehlte leuchtet auf
            R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.20, 0.23, 0.32), gndCol=(0.05, 0.055, 0.07), stars=0.0)
            R.lights = [((0, -4.5, 4.0), 14.0, (1.1, 0.92, 0.70)), ((-4, -3, 3.0), 10.0, (0.6, 0.55, 0.48)), ((4, -3, 3.0), 10.0, (0.6, 0.55, 0.48))]; R.hide = 0.0
            R.begin(cam, fog=0.004, sky=0.4); R.draw(self.floor); R.line(self.grid, (0.42, 0.54, 0.80), 1.2, 0.26, 0.8)
            teuer = ramp(ta, 729.5, 730.3); wahl = ramp(ta, 730.5, 731.3); D = []
            aus = (ramp(ta, C_STOFF + 0.6, C_STOFF + 1.6), teuer, 0.0); gl = ((0, 0, 0), G(727.0, 729.5, 0.25), tuple(c * (0.55 * wahl + 0.10 * wahl * math.sin(ta * 3.0)) for c in AM))
            for j, x in enumerate(self.SX):
                R.draw(self.swatch[j], I.tr(x, 0, 0), glow=gl[j], tint=(0.10, 0.12, 0.17, 0.55 * aus[j]))
                R.draw(self.sflame, I.tr(x, 0, 0.20), emis=2.5, lit=0); D.append(self.rauch(self.sph[j], self.sxy[j], x, 0.0, 0.45, self.SZ, j == 0, ta, hub=1.5, breit=0.13, korn=0.017))
            R.draw(R.instances(self.dots, np.concatenate(D)), emis=0.8, lit=0)
            for j, (x, nm, sub, t0, t1, col) in enumerate(zip(self.SX, ("TENT LINING", "UMBRELLA FABRIC", "TAFFETA"), ("too porous", "too expensive", "thin · tight · synthetic"), (C_STOFF + 0.6, 729.6, 733.2), (C_STOFF + 0.1, C_STOFF + 0.2, C_STOFF + 0.3), (TEXT, TEXT, AMBER))):
                q = cam.px((x, -0.62, 0.0))
                if not q: continue
                hot = j == 2 and wahl > 0; dimm = 1.0 - 0.45 * aus[j]
                o.text((q[0], q[1] + 30), nm, "Inter-Bold.otf", 36, AMBER if hot else col if j < 2 else TEXT, ramp(ta, t1, t1 + 0.5) * dimm, "m", 2.5)
                o.text((q[0], q[1] + 80), sub, "Inter-SemiBold.otf", 24, AMBER if j == 2 else TEXT_DIM, ramp(ta, t0, t0 + 0.5), "m", 1.0)
            o.note("Symbolic test set-up · fabric colours assumed", pulse(ta, C_STOFF + 0.3, C_MAP2 - 0.2))
        elif name == "leipzig":                                                      # ---- Karte: nach Leipzig (ohne Lichter, wenige Namen)
            k.draw(cam, ta, glow=0.2, tint=0.16); zs = k.zs(cam); self.lpz.draw(cam, ta, a=ramp(ta, C_MAP2 - 0.2, C_MAP2 + 0.4), fern=True)
            R.line(self.Lbord, (1.0, 0.72, 0.30), 4.2, ramp(ta, 743.1, 743.4), 1.7 + 1.0 * pulse(ta, 743.1, 744.3, 0.2, 0.6), to=ramp(ta, 743.1, 743.8), depth=False)   # die 35 km bis zur Grenze leuchten auf …
            for i_, t0 in enumerate(T_VIER):                                         # … und werden viermal an der Strecke nach Leipzig abgetragen
                a_ = ramp(ta, t0, t0 + 0.12)
                if a_ <= 0: continue
                R.line(self.Lvier[i_], (1.0, 0.72, 0.30) if i_ % 2 == 0 else (1.0, 0.93, 0.78), 4.2, a_, 1.7 + 1.0 * pulse(ta, t0, t0 + 0.8, 0.15, 0.5), to=ramp(ta, t0, t0 + 0.36), depth=False)
                R.line(self.vier_t[i_], (1.0, 0.95, 0.85), 2.4, ramp(ta, t0 + 0.30, t0 + 0.42), 1.6, depth=False)
            for nm_, hot in (("Pößneck", True), ("Leipzig", True), ("Berlin", False)):   # wie um.labels, aber am Bildrand weich ein/aus (um.labels schaltet am Rand hart: "BERLIN" ploppte oben auf und wieder weg)
                tw = k.um.towns[nm_]; q = cam.px((tw[0], tw[1], tw[2] * zs))
                if q: o.text((q[0], q[1] - (30 if hot else 24)), nm_.upper(), "Inter-Bold.otf", 30 if hot else 22, AMBER if hot else TEXT, (1.0 if hot else 0.8) * ramp(q[1], 30, 70) * (1 - ramp(q[1], H - 60, H - 30)) * ramp(q[0], 20, 60) * (1 - ramp(q[0], W - 60, W - 20)), "m", 2.0)
            q = cam.px((orte.LEIPZIG[0], orte.LEIPZIG[1], 120.0 * zs))
            if q: o.text((q[0] + 96, q[1] - 31), "160 KM", "Inter-Bold.otf", 24, TEXT, pulse(ta, 740.4, C_SAIL + 0.2), "l", 2.0)
            q = cam.px(((orte.PN[0] + k.bp[0]) / 2, (orte.PN[1] + k.bp[1]) / 2, 400.0 * zs))
            if q: o.text((q[0] - 18, q[1] - 12), "35 KM TO THE BORDER", "Inter-Bold.otf", 22, TEXT, pulse(ta, 743.5, C_SAIL + 0.2, 0.25), "r", 2.0)
            for i_, t0 in enumerate(T_VIER):
                q = cam.px((self.vier_m[i_][0], self.vier_m[i_][1], 400.0 * zs))
                if q: o.text((q[0] + (4 if i_ == 0 else 16), q[1] - (46 if i_ == 0 else 12)), "%d ×" % (i_ + 1), "Inter-Bold.otf", 21, AMBER if i_ % 2 == 0 else TEXT, pulse(ta, t0 + 0.2, C_SAIL + 0.2, 0.2), "l", 1.0)
            o.note("Route approximate · straight line Pößneck–Leipzig about %d km; “160 km” is the narration's figure · segments: each 35/160 of the drawn route, not to map scale" % round(self.d_lpz), pulse(ta, C_MAP2 + 0.3, C_SAIL - 0.2))
        else:                                                                        # ---- Leipzig: "Segelclub", der Scheck (eine Kamerafahrt)
            v = ramp(ta, 752.3, 753.9) * 10.0; j = int(min(v, 9.999)); pm = self.peter_seq[int(round(v))]
            self.innen(cam, la, [self.shop, self.shop_a, pm, self.cheque]); R.draw(self.shop); R.draw(self.shop_a, glow=G(749.0, 752.4, 0.10)); R.draw(pm)
            ck = ramp(ta, 752.0, 752.6); R.draw(self.cheque, alpha=min(ck, 0.9999) if ck < 1 else 1.0, glow=G(753.2, 754.8, 0.25))
            near = ck * (1 - ramp(d, 3.0, 5.0)); R.line(self.chk_lines, (0.25, 0.30, 0.40), 0.0022, 0.9 * near, 0.6, meters=True)
            sg = ramp(ta, 754.3, 755.9); hot = ramp(ta, 755.6, 756.4)
            R.line(self.sign, tuple(mix(a_, b_, hot) for a_, b_ in zip((0.10, 0.12, 0.30), (1.0, 0.25, 0.12))), 0.0028, near, 0.8 + 2.4 * hot, meters=True, to=sg)
            o.picture("b-segelclub", ta, 749.1, 752.3, "r", 560, 130)
            # Wortwechsel als Sprechblasen mit Symbol: "they're a sailing club and they need cloth for sails" -> Segelboot; die Verkaeuferin nimmt es hin -> Haken
            blase.wechsel(o, cam, ta, [(749.2, 751.6, self.kopf_k, "segel", "l"), (751.0, 752.5, self.kopf_v, "haken", "r")], gross=1.2)
            o.note("Leipzig store, counter, cheque and figures are generic models · the signature is a scribble, not a real name", pulse(ta, C_SAIL + 0.3, A1 - 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=self.fade)

if __name__ == "__main__":
    run(Erster())
