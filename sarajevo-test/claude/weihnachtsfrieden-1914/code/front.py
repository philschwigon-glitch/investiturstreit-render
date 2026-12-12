"""Das Hauptmodell: der Frontabschnitt Messines – St. Yvon – Ploegsteert im Dezember 1914 (echtes Gelaende, data/gelaende-front.npz).
Einheiten: Meter um (50,7560 N; 2,8950 O), x Ost, y Nord, z = Hoehe ueber Meer.

Belegt: Gelaende (heutige Oberflaeche), Lage der Orte. ANGENOMMEN (quellen/annahmen.md): genauer Verlauf beider Stellungen, Lage und
Aussehen des Unterstands, Aussehen der Ruinen. Der Unterstand liegt als aufgeschnittenes Erdmodell im Gelaende (Schnittgrube davor)."""
import math, os
import numpy as np
import drei
from drei import Geo
import innen as I

LAT0, LON0 = 50.7560, 2.8950
MX, MY = 111320.0 * math.cos(math.radians(LAT0)), 110900.0
def xy(lat, lon): return ((lon - LON0) * MX, (lat - LAT0) * MY)

MESSINES = xy(50.7655, 2.8980); WIJTSCHATE = xy(50.7855, 2.8815); ST_YVON = xy(50.7436, 2.9045); PLOEGSTEERT_WALD = xy(50.7330, 2.8930)
UNTERSTAND = (-780.0, 1000.0)                     # im vordersten deutschen Graben westlich von Messines (Annahme)
# deutsche vorderste Linie von Nord nach Sued (Annahme nach allgemeiner Lage Ende 1914: westlich von Wijtschate und Messines, oestlich von St. Yvon)
_D = [xy(50.8300, 2.9050), xy(50.8100, 2.8930), xy(50.7960, 2.8700), xy(50.7860, 2.8660), xy(50.7760, 2.8770)] + [(UNTERSTAND[0], UNTERSTAND[1] + d) for d in (220.0, 90.0, -90.0, -220.0)] + \
     [xy(50.7560, 2.8890), xy(50.7480, 2.8990), xy(50.7436, 2.9075), xy(50.7350, 2.9130), xy(50.7240, 2.9130), xy(50.7050, 2.9200), xy(50.6850, 2.9000)]
FELDGRAU = (0.34, 0.37, 0.33); KHAKI = (0.50, 0.43, 0.27); ERDE = (0.21, 0.165, 0.12); LEHM = (0.30, 0.24, 0.16); HOLZ = (0.33, 0.24, 0.15); STROH = (0.36, 0.30, 0.17)

def _glatt(L, n=3):
    L = np.asarray(L, float)
    for _ in range(n):
        Q = np.empty((2 * len(L) - 2, 2)); Q[0::2] = 0.75 * L[:-1] + 0.25 * L[1:]; Q[1::2] = 0.25 * L[:-1] + 0.75 * L[1:]; L = np.concatenate([L[:1], Q, L[-1:]])
    return L
def _sm(x, a, b): u = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return u * u * (3 - 2 * u)
def _rausch(x, y, zelle, seed=0):
    """Wertrauschen 0..1 (weich) auf Zellen der Groesse `zelle`."""
    gx, gy = np.asarray(x) / zelle, np.asarray(y) / zelle; ix, iy = np.floor(gx).astype(int), np.floor(gy).astype(int); fx, fy = gx - ix, gy - iy
    def hsh(i, j): return np.modf(np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453)[0] % 1.0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    return (hsh(ix, iy) * (1 - fx) + hsh(ix + 1, iy) * fx) * (1 - fy) + (hsh(ix, iy + 1) * (1 - fx) + hsh(ix + 1, iy + 1) * fx) * fy

def soldat(deutsch=True, muetze=True, mantel=True, **kw):
    """Soldat im Holzspielzeug-Stil. Deutsche des Regiments: Feldgrau und Wachstuchmuetze mit grauem Ueberzug (keine Helme)."""
    col = FELDGRAU if deutsch else KHAKI; kw.setdefault("coat", col); kw.setdefault("legs", tuple(c * 0.86 for c in col)); kw.setdefault("shoes", (0.10, 0.08, 0.07)); kw.setdefault("style", "kurz")
    g = I.figur(**kw); hd = np.asarray(g.head, float); s = kw.get("h", 1.75) / 1.75
    if muetze:                                                                 # flache Muetze: grauer Ueberzug, kleiner Schirm nach vorn (+x)
        tp = (0.42, 0.43, 0.41) if deutsch else tuple(c * 0.95 for c in KHAKI)
        g.revolve([(0.098 * s, 0.045 * s), (0.106 * s, 0.075 * s), (0.110 * s, 0.125 * s), (0.02 * s, 0.135 * s)], 18, tp, 0.0, (hd[0], hd[1], hd[2]))
        g.box((hd[0] + 0.07 * s, hd[1] - 0.07 * s, hd[2] + 0.050 * s), (hd[0] + 0.155 * s, hd[1] + 0.07 * s, hd[2] + 0.062 * s), (0.10, 0.10, 0.10))
    return g

class Front:
    def __init__(self, R, fein=True):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-front.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"])
        self.x0, self.y0 = UNTERSTAND; self.z0 = float(self.h(self.x0, self.y0)); self.HALB = 60.0
        self.dl = _glatt(_D, 3)                     # am Unterstand gerade Nord–Sued
        nrm = np.zeros_like(self.dl); t = np.gradient(self.dl, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nrm[:, 0], nrm[:, 1] = t[:, 1], -t[:, 0]   # links der Suedrichtung = Westen
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.dl, axis=0), axis=1))])
        ab = 150.0 + 110.0 * _rausch(s, s * 0, 900.0, 5)                                                         # Abstand der Linien 150–260 m (Annahme)
        self.bl = self.dl + nrm * ab[:, None] * np.sign(-nrm[:, 0])[:, None] * 1.0
        self._gelaende(); self._orte()
        z3 = lambda L, dz: np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + dz], 1)
        self.l_deutsch = R.lines(z3(self._dicht(self.dl), 1.2)); self.l_brit = R.lines(z3(self._dicht(self.bl), 1.2))
        if fein: self._flicken(); self._kasten()

    def h(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1
        u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv
    def _dicht(self, L, schritt=25.0):
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L, axis=0), axis=1))]); u = np.arange(0, s[-1], schritt)
        return np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1)

    def farbe(self, x, y):
        """Winterfelder bei Nacht/Regen: Acker, Stoppel, Wiese in grossen Schlaegen; nahe den Stellungen zerwuehlt."""
        a = _rausch(x, y, 260.0, 1); b = _rausch(x + 900, y - 300, 90.0, 2); c = _rausch(x, y, 14.0, 3)
        col = np.where((a < 0.36)[..., None], np.array([0.200, 0.160, 0.115]), np.where((a < 0.68)[..., None], np.array([0.165, 0.205, 0.125]), np.array([0.235, 0.215, 0.135])))
        return col * (0.86 + 0.20 * b + 0.10 * c)[..., None]

    def _gelaende(self):
        R = self.R; st = 2; Z = self.Z[::st, ::st]; n = Z.shape[0]; g = np.linspace(-self.r, self.r, n); X, Y = np.meshgrid(g, g); D = self.d * st
        P = np.stack([X, Y, Z], -1); C = self.farbe(X, Y)
        mx = (X[:-1, :-1] + D / 2); my = (Y[:-1, :-1] + D / 2); H = self.HALB
        self.hx = (math.floor((self.x0 - H + self.r) / D) * D - self.r, math.ceil((self.x0 + H + self.r) / D) * D - self.r); self.hy = (math.floor((self.y0 - H + self.r) / D) * D - self.r, math.ceil((self.y0 + H + self.r) / D) * D - self.r)
        k = ~((mx > self.hx[0]) & (mx < self.hx[1]) & (my > self.hy[0]) & (my < self.hy[1]))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        gg = Geo(); gg.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        zr = float(np.mean([Z[0].mean(), Z[-1].mean(), Z[:, 0].mean(), Z[:, -1].mean()])); r = self.r; F = 70000.0; cr = (0.185, 0.185, 0.125)      # Schuerze bis zum Horizont
        for (a, b, c_, d_) in (((-F, -F), (F, -F), (F, -r), (-F, -r)), ((-F, r), (F, r), (F, F), (-F, F)), ((-F, -r), (-r, -r), (-r, r), (-F, r)), ((r, -r), (F, -r), (F, r), (r, r))):
            gg.quads([[(*a, zr - 3), (*b, zr - 3), (*c_, zr - 3), (*d_, zr - 3)]], cr)
        self.m_gel = R.mesh(gg)

    def _orte(self):
        """Doerfer als Ruinen (Annahme), Wald von Ploegsteert, Hauptstrassen."""
        R = self.R; r = np.random.default_rng(14); g = Geo()
        for (cx, cy), n_, rad in ((MESSINES, 90, 330.0), (WIJTSCHATE, 70, 300.0), (ST_YVON, 14, 110.0)):
            for _ in range(n_):
                a = r.uniform(0, 6.283); q = rad * math.sqrt(r.uniform(0, 1)); x, y = cx + q * math.cos(a), cy + q * math.sin(a); z = float(self.h(x, y)); w, dd = r.uniform(7, 14), r.uniform(6, 10)
                hh = r.uniform(1.6, 6.5); col = np.array((0.33, 0.25, 0.20)) * r.uniform(0.8, 1.15)
                g.box((x - w / 2, y - dd / 2, z - 0.5), (x + w / 2, y + dd / 2, z + hh), col)
                if r.random() < 0.5: g.box((x - w / 2, y - dd / 2, z + hh), (x - w / 2 + 0.6, y + dd / 2, z + hh + r.uniform(1.0, 3.5)), col * 0.9)      # stehengebliebene Giebelwand
        mx, my = MESSINES; z = float(self.h(mx, my)); g.box((mx - 9, my - 22, z), (mx + 9, my + 22, z + 9), (0.36, 0.30, 0.25)); g.box((mx - 5, my + 22, z), (mx + 5, my + 32, z + 21), (0.34, 0.28, 0.24))   # Kirche/Kloster, Turmstumpf
        self.m_ort = R.mesh(g)
        tg = Geo(); tg.revolve([(0.16, 0.0), (0.14, 2.2)], 6, (0.16, 0.12, 0.09)); tg.revolve([(1.9, 2.0), (1.5, 5.0), (0.7, 8.5), (0.05, 10.5)], 8, (0.10, 0.12, 0.09))      # kahler Winterbaum (dunkle Krone)
        wx, wy = PLOEGSTEERT_WALD; pts = []
        while len(pts) < 5200:
            x, y = wx + r.uniform(-1150, 1150), wy + r.uniform(-700, 650)
            if ((x - wx) / 1150) ** 2 + ((y - wy) / 700) ** 2 < 1: pts.append((x, y))
        for (cx, cy), n_, rad in ((MESSINES, 60, 420.0), (WIJTSCHATE, 60, 420.0), (ST_YVON, 25, 180.0)):
            for _ in range(n_): a = r.uniform(0, 6.283); q = rad * math.sqrt(r.uniform(0.2, 1)); pts.append((cx + q * math.cos(a), cy + q * math.sin(a)))
        pts = np.array(pts); self.baeume = np.concatenate([pts, self.h(pts[:, 0], pts[:, 1])[:, None], r.uniform(0.8, 1.5, len(pts))[:, None], np.ones((len(pts), 3))], 1)
        self.m_baum = R.mesh(tg, instances=self.baeume)
        S = [[MESSINES, (-2200, 600), (-5200, 300), (-9000, 0)], [MESSINES, xy(50.752, 2.899), ST_YVON, xy(50.727, 2.884), (-1500, -9000)], [MESSINES, WIJTSCHATE, xy(50.81, 2.875), (-1200, 9000)], [MESSINES, (3000, 1400), (9000, 2000)]]
        self.l_str = R.lines([np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + 0.6], 1) for L in (self._dicht(_glatt(s, 2), 30.0) for s in S)])

    # ------------------------------------------------------------------------------------------- Nahbereich um den Unterstand
    def profil(self, u, v):
        """Hoehe relativ zum Gelaende im Nahbereich (u Ost, v Nord vom Unterstand): Graben mit Brustwehr (Westen = Feindseite) und Rueckenwehr."""
        off = 2.2 * _sm(np.abs(v), 11.0, 15.0) * np.sign(np.sin(v / 8.5)); uu = u - off
        gr = -1.9 * (1 - _sm(np.abs(uu), 0.75, 1.05)); bw = 0.50 * np.exp(-((uu + 1.9) / 0.75) ** 2); rw = 0.28 * np.exp(-((uu - 1.8) / 0.7) ** 2)
        tr = sum(-0.9 * np.exp(-(((u - a) / c) ** 2 + ((v - b) / c) ** 2)) for a, b, c in ((-22, 14, 3.2), (-31, -18, 4.0), (-14, 33, 2.6), (17, -30, 3.4), (-40, 40, 3.0)))   # Granattrichter
        return gr + bw + rw + tr

    def _flicken(self):
        """Gelaende 0,5 m fein im Loch des groben Netzes; davor (Sueden) die Schnittgrube, in der die Kamera steht."""
        R = self.R; D = 0.5; gx = np.arange(self.hx[0], self.hx[1] + D / 2, D); gy = np.arange(self.hy[0], self.hy[1] + D / 2, D); X, Y = np.meshgrid(gx, gy); U, V = X - self.x0, Y - self.y0
        rand = np.minimum(np.minimum(X - self.hx[0], self.hx[1] - X), np.minimum(Y - self.hy[0], self.hy[1] - Y)); w = _sm(rand, 0.0, 8.0)        # am Rand ins grobe Gelaende uebergehen
        flach = _sm(np.maximum(np.abs(U) - 8.0, np.maximum(-V - 14.0, V - 9.0)), 6.0, 0.0)                                                              # um den Kasten herum eben (z0)
        Zg = self.h(X, Y); Zb = Zg * (1 - flach) + self.z0 * flach
        grube = 3.3 * _sm(V, -14.0, -5.0) * (V < 0.01) * _sm(np.abs(U), 11.0, 8.2)
        Z = Zb + (self.profil(U, V) * (V > 0.01) - grube) * w
        C = self.farbe(X, Y) * (0.80 + 0.25 * _rausch(X, Y, 1.7, 9))[..., None]; nah = np.exp(-(U / 14.0) ** 2)[..., None]; C = C * (1 - 0.55 * nah) + np.array(ERDE) * 0.9 * (0.55 * nah)       # zerwuehlte Erde an der Stellung
        C = np.where((grube > 0.2)[..., None], np.array(ERDE) * 0.8, C)
        P = np.stack([X, Y, Z], -1); mu, mv = U[:-1, :-1] + D / 2, V[:-1, :-1] + D / 2; k = ~((np.abs(mu) < 8.0) & (mv > 0.0) & (mv < 9.0))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        r = np.random.default_rng(3); dr = []                                                                                                      # Drahtverhau 14–22 m vor der Brustwehr
        for v in np.arange(-56, 57, 3.5):
            for u in (-15.0, -18.5, -22.0):
                uu, vv = u + r.uniform(-0.6, 0.6), v + r.uniform(-0.8, 0.8); z = float(np.interp(0, [0], [0])) + float(self.h(self.x0 + uu, self.y0 + vv))
                g.box((self.x0 + uu - 0.04, self.y0 + vv - 0.04, z - 0.2), (self.x0 + uu + 0.04, self.y0 + vv + 0.04, z + 1.1), (0.22, 0.17, 0.12)); dr.append((self.x0 + uu, self.y0 + vv, z + 1.0))
        dr = np.array(dr).reshape(-1, 3, 3); L = [dr[:, i] for i in range(3)] + [np.stack([dr[j, i % 3] for i, j in enumerate(range(len(dr)))]) for _ in range(1)] + [np.stack([dr[j, (i + 1) % 3] - (0, 0, 0.45) for i, j in enumerate(range(len(dr)))])]
        self.l_draht = R.lines(L); self.m_flick = R.mesh(g)

    def W(self, u, v, w=0.0): return (self.x0 + u, self.y0 + v, self.z0 + w)

    def _kasten(self):
        """Der aufgeschnittene Erdblock: u -8..8 (Ost), v 0..9 (Nord), Schnittflaeche bei v = 0 (Blick von Sueden). Graben |u| < 0,7, Sohle -1,9;
        Unterstand in der Rueckwand: u 0,7..3,6, v 0..2,5, w -1,9..-0,25."""
        R = self.R; g = Geo(); x0, y0, z0 = self.x0, self.y0, self.z0; r = np.random.default_rng(5); T = -3.3; e = 0.02
        def kb(u0, u1, v0, v1, w0, w1, col, emi=0.0): g.box((x0 + u0, y0 + v0, z0 + w0), (x0 + u1, y0 + v1, z0 + w1), col, emi)
        ob = tuple(c * 0.95 for c in (0.19, 0.17, 0.12))
        for (u0, u1, v0, v1, w0, w1) in ((-8, -0.7, e, 9, T, 0), (-0.7, 0.7, e, 9, T, -1.9), (0.7, 8, e, 9, T, -1.9), (3.6, 8, e, 9, -1.9, 0), (0.7, 3.6, 2.5, 9, -1.9, 0), (0.7, 3.6, e, 2.5, -0.25, 0)):
            kb(u0, u1, v0, v1, w0, w1, ob)
        def schnitt(u0, u1, w0, w1):                                                                                                               # Schnittflaeche: Erdschichten (oben Humus, darunter Lehm)
            n = max(2, int((u1 - u0) / 0.5)); us = np.linspace(u0, u1, n + 1); ws = np.linspace(w0, w1, max(2, int((w1 - w0) / 0.3)) + 1); Q = []; Cq = []
            for a, b in zip(us[:-1], us[1:]):
                for c_, d_ in zip(ws[:-1], ws[1:]):
                    Q.append([(x0 + a, y0, z0 + c_), (x0 + b, y0, z0 + c_), (x0 + b, y0, z0 + d_), (x0 + a, y0, z0 + d_)]); m = (c_ + d_) / 2
                    base = np.array((0.15, 0.12, 0.09)) if m > -0.35 else np.array(LEHM) * (0.92 if (int((m + 4) / 0.45) % 2) else 1.0); Cq.append(base * r.uniform(0.9, 1.1))
            g.quads(Q, np.array(Cq))
        for a in ((-8, -0.7, T, 0), (-0.7, 0.7, T, -1.9), (0.7, 8, T, -1.9), (3.6, 8, -1.9, 0), (0.7, 3.6, -0.25, 0)): schnitt(*a)
        for v in np.arange(0.15, 9.0, 0.52):                                                                                                      # Brustwehr: Sandsaecke und Erde (Westen), Rueckenwehr
            for lage, (uu, ww) in enumerate(((-1.45, 0.0), (-2.0, 0.0), (-1.72, 0.2), (-1.1, 0.02))):
                I.rbox(g, (x0 + uu - 0.27, y0 + v, z0 + ww), (x0 + uu + 0.27, y0 + v + 0.47, z0 + ww + 0.21), np.array((0.36, 0.31, 0.22)) * r.uniform(0.85, 1.1), 0.06)
        kb(1.1, 2.6, 2.6, 9, 0, 0.26, ERDE); kb(-3.2, -2.2, e, 9, 0, 0.16, ERDE)
        kb(-0.7, -0.28, e, 9, -1.9, -1.45, tuple(c * 1.1 for c in LEHM))                                                                           # Schuetzenauftritt
        kb(-0.28, 0.7, e, 9, -1.9, -1.80, (0.09, 0.10, 0.11), 0.0)                                                                                 # Wasser/Schlamm auf der Sohle
        for v in np.arange(0.3, 9.0, 0.36): kb(-0.24, 0.62, v, v + 0.24, -1.80, -1.75, np.array(HOLZ) * r.uniform(0.8, 1.1))                       # Laufrost
        for u in (-0.72, 0.66):                                                                                                                    # Faschinen/Bretter an den Waenden
            for v in np.arange(0.2, 9.0, 1.6): kb(u, u + 0.06, v, v + 0.1, -1.9, -0.1, HOLZ)
        self.m_kasten = R.mesh(g)
        # ---- Unterstand (eigenes Netz: wirft Schatten im Kerzenlicht)
        g = Geo(); kb(0.72, 3.58, e, 2.48, -1.9, -1.84, STROH)                                                                                     # Strohschuette
        for u in (0.80, 3.48):
            for v in (0.12, 2.36): I.limb(g, (x0 + u, y0 + v, z0 - 1.9), (x0 + u, y0 + v, z0 - 0.38), 0.07, 0.065, HOLZ)                             # Stempel
        for v in np.arange(0.12, 2.5, 0.28): I.limb(g, (x0 + 0.62, y0 + v, z0 - 0.33), (x0 + 3.62, y0 + v, z0 - 0.33), 0.075, 0.07, np.array(HOLZ) * r.uniform(0.8, 1.1))   # Deckbalken
        for w in np.arange(-1.8, -0.5, 0.26): kb(3.50, 3.56, 0.1, 2.4, w, w + 0.22, np.array(HOLZ) * r.uniform(0.75, 1.0))                         # Bretterwand hinten
        kb(0.74, 3.5, 2.40, 2.46, -1.84, -0.42, tuple(c * 0.8 for c in LEHM))
        tx, ty = 2.05, 1.05; self.tisch = self.W(tx, ty, -1.84 + 0.55)                                                                             # Kiste als Tisch, Kerze, Blatt
        I.put(g, I.crate(0.62, 0.46, 0.55, HOLZ), x0 + tx, y0 + ty, z0 - 1.84, 0.0); I.put(g, I.crate(0.44, 0.40, 0.38, tuple(c * 0.9 for c in HOLZ)), x0 + tx - 0.62, y0 + ty, z0 - 1.84, 0.0)
        kz = z0 - 1.84 + 0.55; kx, ky = x0 + tx + 0.20, y0 + ty + 0.13
        g.revolve([(0.045, 0.0), (0.045, 0.012), (0.012, 0.014), (0.012, 0.10)], 12, (0.86, 0.82, 0.70), 0.25, (kx, ky, kz)); self.kerze = (kx, ky, kz + 0.14)
        I.limb(g, (x0 + 3.3, y0 + 0.5, z0 - 1.84), (x0 + 3.47, y0 + 0.5, z0 - 0.62), 0.022, 0.016, (0.24, 0.17, 0.10)); kb(3.2, 3.42, 1.9, 2.3, -1.84, -1.5, (0.30, 0.31, 0.27))   # Gewehr an der Wand, Tornister
        self.m_bude = R.mesh(g)
        g = Geo(); g.sphere(self.kerze, 0.016, (1.0, 0.78, 0.42), 9.0, 8, 6); g.sphere((self.kerze[0], self.kerze[1], self.kerze[2] + 0.02), 0.009, (1.0, 0.9, 0.6), 12.0, 8, 6); self.m_flamme = R.mesh(g)
        self.blatt_o = (x0 + tx - 0.06, y0 + ty - 0.03, kz + 0.004); g = Geo(); g.box((self.blatt_o[0] - 0.105, self.blatt_o[1] - 0.15, kz), (self.blatt_o[0] + 0.105, self.blatt_o[1] + 0.15, kz + 0.003), (0.86, 0.83, 0.74), 0.10); self.m_blatt = R.mesh(g)
        # Schriftzeilen auf dem Blatt (unleserlich; der Wortlaut des Originals liegt nicht vor): 9 Zeilen quer zum Schreiber (er sitzt westlich, schaut nach Osten)
        Ln = []
        for i in range(9):
            yy = self.blatt_o[1] + 0.125 - i * 0.028; xs = np.linspace(-0.085, 0.085 - (0.05 if i == 8 else 0.0), 60)
            Ln.append(np.stack([self.blatt_o[0] + 0.0 * xs + (0.092 - i * 0.021) * 0 + 0.0, 0 * xs + yy, 0 * xs + kz + 0.0045], 1) + np.stack([0.004 * np.sin(xs * 420 + i), xs * 0, xs * 0], 1) + np.stack([xs * 0, xs * 0, xs * 0], 1))
        # Zeilen laufen in y (von +y nach -y aus Sicht des Schreibers von links nach rechts), untereinander in +x … neu aufbauen:
        Ln = []
        for i in range(9):
            xx = self.blatt_o[0] - 0.082 + i * 0.0195; ys = np.linspace(0.125, -0.125 + (0.09 if i == 8 else 0.0), 70)
            Ln.append(np.stack([xx + 0.0035 * np.sin(ys * 400 + 1.7 * i) * (0.6 + 0.4 * np.sin(ys * 57 + i)), self.blatt_o[1] + ys, 0 * ys + kz + 0.0045], 1))
        self.l_schrift = R.lines(Ln); self.zeilen = 9
        self.sitz = (x0 + tx - 0.62, y0 + ty, z0 - 1.84); self._fig = {}

    def schreiber(self, nod=0.42, hand=0.5, zeile=0.3):
        """Der Schreiber (sitzt auf der kleinen Kiste, Blick nach Osten zum Tisch). hand 0..1 = Lauf der Hand ueber die Zeile, zeile 0..1 = wie weit unten."""
        key = (round(nod, 2), round(hand * 14), round(zeile * 8))
        if key not in self._fig:
            hy = 0.11 - 0.22 * (key[1] / 14.0); hx = 0.50 + 0.15 * (key[2] / 8.0)
            f = soldat(h=1.70, sit=True, seat=0.38, lean=0.30 - 0.22 * max(0.0, 0.42 - nod), nod=key[0], reach=((0.52, 0.17, 0.585), (hx, hy, 0.60)), hair=(0.30, 0.22, 0.13), legs_fwd=0.36)
            hr = np.asarray(f.hands[1], float); I.limb(f, hr + (0.0, 0.0, 0.02), hr + (0.045, -0.01, -0.035), 0.006, 0.003, (0.12, 0.10, 0.08))           # Bleistift
            if len(self._fig) > 400: self._fig.clear()
            self._fig[key] = self.R.mesh(f)
        return self._fig[key], I.place(self.sitz[0], self.sitz[1], self.sitz[2], 0.0)

    # ------------------------------------------------------------------------------------------- Zeichnen
    def nachtlicht(self, hell=1.0):
        """Bedeckte Dezembernacht (27./28.12.: Regen): kein Mond, keine Sterne, schwaches kaltes Himmelslicht."""
        self.R.env = dict(sunDir=(0.3, -0.4, 0.86), sunCol=tuple(c * hell for c in (0.40, 0.52, 0.80)), skyCol=tuple(c * hell for c in (0.20, 0.27, 0.46)), gndCol=tuple(c * hell for c in (0.064, 0.080, 0.128)),
                          fogCol=(0.024, 0.034, 0.062), zenith=(0.008, 0.013, 0.030), stars=0.0)
    def kerzenlicht(self, t, staerke=1.0):
        fl = 1.0 + 0.05 * math.sin(t * 9.1) + 0.035 * math.sin(t * 23.0 + 1.0)
        self.R.lights = [(self.kerze, 5.5, tuple(c * 1.75 * fl * staerke for c in (1.0, 0.60, 0.26)))]
    def bild(self, cam, t, innen=1.0, fern=1.0, linie=1.0, schrift=1.0, fig=None, fog=None, brit=0.35, breit=9.0):
        """Ein Bild der Front. innen = Anteil Kerzenlicht/Innenlicht (Unterstand), fern = grobes Gelaende und Orte zeichnen, linie = rote Frontlinie."""
        R = self.R; self.kerzenlicht(t, innen)
        if fig is None: fig = self.schreiber()
        if innen > 0: R.shadow(self.kerze, [fig, self.m_bude, self.m_kasten], dir=(-0.35, 0.0, -1.0), fov=165.0, soft=0.035, far=8.0)
        else: R.shadow(None)
        R.begin(cam, fog=fog, innen=innen if innen > 0 else False)
        if fern > 0: R.draw(self.m_gel); R.draw(self.m_ort); R.draw(self.m_baum); R.line(self.l_str, (0.42, 0.44, 0.50), 5.0, 0.35 * fern, meters=True, depth="vorn", vor=0.3)
        R.draw(self.m_flick); R.draw(self.m_kasten); R.draw(self.m_bude); R.draw(self.m_blatt); R.draw(fig[0], fig[1]); R.draw(self.m_flamme, emis=min(1.0, innen * 1.2 + 0.25))
        R.line(self.l_draht, (0.30, 0.30, 0.33), 1.2, 0.8, depth=True)
        if schrift > 0: R.line(self.l_schrift, (0.10, 0.09, 0.12), 0.0035, 1.0, meters=True, to=schrift, depth="vorn", vor=0.002)
        if linie > 0:
            R.line(self.l_deutsch, (1.0, 0.30, 0.24), breit, 0.9 * linie, emis=2.6, meters=True, depth="vorn", vor=0.3)
            R.line(self.l_brit, (0.80, 0.70, 0.46), breit * 0.7, brit * linie, emis=1.2, meters=True, depth="vorn", vor=0.3, dash=30.0)
