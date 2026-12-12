"""Die deutsche Stellung vor Messines, Ende November / Anfang Dezember 1914: Regen, Lehm, Wasser im Graben – noch kein Schnee.
Eigener Nahbereich auf dem echten Gelaende (front.Front.h) um denselben Punkt wie graben.py (26.12.), aber nass und lehmig:
 - der deutsche Graben ist ein Netz, das je Bild neu gerechnet werden kann (`band`): Schuetzenloecher wachsen zu Grabenstuecken und zur Linie
   (Graben-Uhr s), eine Wand rutscht ab (rutsch 0..1);
 - Wasser auf der Sohle, Pfuetzen in den Trichtern, Draht, der britische Graben, Weg vom Dorf herunter, Essentraeger, Schanzende.
ANGENOMMEN (quellen/annahmen-modell.md): Verlauf, Tiefe und Ausbau der Graeben; Abstand der Linien an dieser Stelle 90 m („at some points less
than 100 meters“ – graben.py rechnet am selben Ort mit 140–190 m); Wassertiefe 45 cm; Weg der Abloesung; Lichter im Dorf."""
import math
import numpy as np
import drei, innen as I, heimat
from drei import Geo
from front import soldat, _rausch, _sm, MESSINES

AB = 90.0; TIEF = 2.0; WT = 0.45; BU, VB = 9.0, 150.0                     # Abstand der Graeben, Grabentiefe, Wassertiefe, halbe Breite/Laenge des Bands
GRAS = np.array((0.29, 0.34, 0.18)); ACKER = np.array((0.32, 0.26, 0.18)); STOPPEL = np.array((0.39, 0.36, 0.22)); LEHM = np.array((0.47, 0.37, 0.23)); NASS = np.array((0.29, 0.24, 0.17))
HOLZ = (0.27, 0.20, 0.14); WASSER = (0.33, 0.33, 0.30); NP_G = 36; NP_T = 16

def _q(A, k=None):
    A = np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2); A = A[k] if k is not None else A.reshape(-1, 4, A.shape[-1])
    return A[:, [0, 1, 2, 0, 2, 3]].reshape(-1, A.shape[-1])
def _daten(P, C, N, k=None):
    p = _q(P, k); return np.concatenate([p, _q(N, k), _q(C, k), np.zeros((len(p), 1))], 1).astype(np.float32)
def _normal(Z, gv, gu):
    gy_, gx_ = np.gradient(Z, gv, gu); N = np.stack([-gx_, -gy_, np.ones_like(Z)], -1); return N / np.linalg.norm(N, axis=-1, keepdims=True)

class Stellung:
    def __init__(self, R, F):
        self.R, self.F = R, F; self.x0, self.y0 = F.x0, F.y0; r = np.random.default_rng(1914); self.gr = (-160.0, 60.0, -180.0, 180.0)
        self.krater = [(u, v, c) for u, v, c in zip(r.uniform(-AB + 14, -15, 12), r.uniform(-170, 170, 12), r.uniform(1.5, 3.4, 12))] + [(r.uniform(14, 50), r.uniform(-170, 170), r.uniform(1.4, 2.6)) for _ in range(5)]
        vh = []; v = -146.0                                                                   # Schuetzenloecher: wo die Maenner gerade liegen
        while v < 146.0: vh.append(v); v += r.uniform(6.5, 10.5)
        vh = np.array(vh); vh[int(np.argmin(np.abs(vh - 4.5)))] = 4.5; self.vh = vh; n = len(vh)
        self.th = r.uniform(0.0, 1.3, n); self.tk = np.where(np.arange(n - 1) % 3 == 1, 6.1, 4.1) + r.uniform(-0.25, 0.25, n - 1)      # Beginn je Loch, Schluss je Luecke (Graben-Uhr)
        i = np.argsort(-F.bl[:, 1]); self._bly = -F.bl[i, 1][::-1]; self._blx = F.bl[i, 0][::-1]
        self._boden(); self._wasser(); self._draht(r); self._leute(r); self._feld(r); self._weg(); self._schanzer(r); self._traeger()
        self.m_decke = R.mesh(heimat.wolken(8, 150, 0.55, 1.9)); k = Geo(); c = (self.x0 + 300.0, self.y0)
        heimat.kamm(k, c, 5200.0, 0, 360, lambda az: 40.0 + 14.0 * float(_rausch(np.array(az * 30.0), np.array(0.0), 37.0, 41)), (0.36, 0.40, 0.37), n=300, fuss=0.0, col_oben=(0.31, 0.35, 0.33)); self.m_kul = R.mesh(k)
        g = Geo(); g.sphere((0, 0, 0), 1.0, tuple(c / 255 for c in drei.AMBER), 1.6, 16, 10); self.m_punkt = R.mesh(g)

    # ------------------------------------------------------------------------------------------- Verlauf und Profil
    def uc(self, v):
        """Ost-Versatz der deutschen Grabenmitte: gerade Buchten von ~7 m, dazwischen Schulterwehren (Versatz 3,4 m), dazu ein weiter Bogen."""
        v = np.asarray(v, float); p = ((v - 0.5) / 22.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0)); w = 1.0 - _sm(np.abs(v), 105.0, 150.0)
        return -1.7 + 3.4 * z + w * (5.0 * np.sin(v / 67.0) + 2.5 * np.sin(v / 29.0 + 1.0) - 2.5 * math.sin(1.0))
    def ub(self, v):
        v = np.asarray(v, float); p = ((v + 6.0) / 26.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0)); w = 1.0 - _sm(np.abs(v), 60.0, 172.0)
        fern = np.interp(-(self.y0 + v), self._bly, self._blx) - self.x0
        return -1.5 + 3.0 * z + w * (-AB + 3.0 * np.sin(v / 33.0)) + (1 - w) * fern
    def grab(self, s, v):
        """Wie weit der Graben an der Stelle v ausgehoben ist (0..1) zur Graben-Uhr s (Sekunden seit dem ersten Spatenstich); s None = fertig."""
        v = np.asarray(v, float)
        if s is None: return np.ones_like(v)
        tief = _sm((s - self.th) / 5.6, 0.0, 1.0) ** 0.9; halb = np.diff(self.vh) / 2 + 1.3; L = 0.9 + (halb - 0.9) * _sm(s, self.tk - 1.2, self.tk)
        D = v[..., None] - self.vh; ext = np.where(D >= 0, np.append(L, 3.0), np.insert(L, 0, 3.0)); return (_sm(ext - np.abs(D), 0.0, 1.2) * tief).max(-1)
    def profil(self, d, g=1.0, sl=0.0):
        """Hoehe relativ zum Gelaende quer zum deutschen Graben (d < 0 = Westen, Feindseite): Sohle, Auftritt, Brustwehr (Erdwall), Rueckenwehr.
        sl = abgerutschte Rueckwand (0..1): die Wand weicht zurueck, der Lehm liegt als Zunge im Graben."""
        de = d - 1.3 * sl * _sm(d, 0.0, 0.9)
        z = -TIEF * (1 - _sm(np.abs(de), 0.85, 1.35)) * g; z = z * (1 - 0.86 * sl * _sm(d, -0.7, 1.7)) + 0.62 * ((d > -0.95) & (d < -0.35)) * g
        return z + 0.75 * np.exp(-((d + 2.6) / 1.15) ** 2) * g ** 0.7 + 0.30 * np.exp(-((d - 2.4) / 0.9) ** 2) * g * (1 - 0.8 * sl)
    def _krater(self, U, V):
        z = np.zeros_like(U)
        for a, c, w in self.krater:
            q = ((U - a) ** 2 + (V - c) ** 2) / (w * w); z = z - 0.32 * w * np.exp(-q) + 0.10 * w * np.exp(-((np.sqrt(q) - 1.25) / 0.32) ** 2)
        return z
    def grund(self, U, V):
        """Nasse Felder im Spaetherbst: Wiese, Stoppel, gepfluegter Acker in grossen Schlaegen; zwischen den Linien Gras."""
        ca, sa = math.cos(0.42), math.sin(0.42); w_ = _rausch(U, V, 400.0, 21); p = (U * ca + V * sa) / 260.0 + 0.5 * w_; q = (-U * sa + V * ca) / 140.0 + 0.6 * _rausch(U + 77, V, 500.0, 22); q = q + 0.5 * (np.floor(p) % 2); a = np.modf(np.abs(np.sin(np.floor(p) * 127.1 + np.floor(q) * 311.7) * 43758.5453))[0]
        b = _rausch(U + 900, V - 300, 90.0, 2); c = _rausch(U, V, 14.0, 3); e = _rausch(U + 40, V + 70, 2.3, 4)
        C = np.where((a < 0.36)[..., None], ACKER, np.where((a < 0.68)[..., None], GRAS, STOPPEL)); zw = (_sm(U, -AB - 14.0, -AB + 4.0) * (1 - _sm(U, -8.0, 2.0)) * (1 - _sm(np.abs(V), 220.0, 330.0)))[..., None]
        C = C * (1 - zw) + GRAS * (0.98 + 0.10 * b)[..., None] * zw; return C * (0.74 + 0.26 * b + 0.16 * c + 0.14 * e)[..., None]
    def _rand(self, U, V):
        u0, u1, v0, v1 = self.gr; return _sm(np.minimum(np.minimum(U - u0, u1 - U), np.minimum(V - v0, v1 - V)), 0.0, 12.0)

    def _boden(self):
        """Band am deutschen Graben (0,25 x 0,5 m, wird neu gerechnet), Feld 0,5 m (fest, mit britischem Graben und Trichtern), Umland 20 m bis 4,6 km."""
        F, R = self.F, self.R; u0, u1, v0, v1 = self.gr
        gu = np.arange(u0, u1 + 0.01, 0.5); gv = np.arange(v0, v1 + 0.01, 0.5); U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; b = U - self.ub(V); n2 = _rausch(U + 50, V, 1.3, 7)
        rel = -1.75 * (1 - _sm(np.abs(b), 0.8, 1.3)) + 0.6 * np.exp(-((b - 2.4) / 1.1) ** 2) + 0.25 * np.exp(-((b + 2.2) / 0.9) ** 2) + self._krater(U, V)
        Z = F.h(X, Y) + rel * self._rand(U, V); C = self.grund(U, V)
        inn = (1 - _sm(np.abs(b), 1.2, 1.7))[..., None]; C = C * (1 - inn) + LEHM * 0.78 * (0.8 + 0.35 * n2)[..., None] * inn
        auf = (np.exp(-((b - 2.4) / 1.4) ** 2) * 0.85 + np.exp(-((b + 2.2) / 1.2) ** 2) * 0.6)[..., None]; C = C * (1 - auf) + LEHM * (0.8 + 0.35 * n2)[..., None] * auf
        for a, c, w in self.krater:
            q = np.sqrt((U - a) ** 2 + (V - c) ** 2) / w; k = (1 - _sm(q, 0.3, 1.5))[..., None]; C = C * (1 - k) + NASS * (0.8 + 0.3 * n2)[..., None] * k
        k = ~((np.abs(U[:-1, :-1] + 0.25) < BU) & (np.abs(V[:-1, :-1] + 0.25) < VB)); self.m_feld = R.mesh(_daten(np.stack([X, Y, Z], -1), C, _normal(Z, gv, gu), k))
        gu = np.arange(-BU, BU + 0.01, 0.25); gv = np.arange(-VB, VB + 0.01, 0.5); U, V = np.meshgrid(gu, gv); self._gu, self._gv = gu, gv; self._bV = gv
        self._bX, self._bY = self.x0 + U, self.y0 + V; self._bZ = F.h(self._bX, self._bY); self._bd = U - self.uc(V); self._bn = _rausch(U + 50, V, 1.3, 7); self._bC = self.grund(U, V)
        self._brv = _sm(VB - np.abs(gv), 0.0, 14.0)[:, None]; self.vs = 7.2; self._bsl = np.exp(-((gv - self.vs) / 2.0) ** 4)[:, None]; self._key = None
        self.m_band = R.mesh(self._band_daten(None, 0.0)); self._vbo = R._vbo[id(self.m_band[0])]
        D = F.d; E = 4600.0; gu = np.arange(-E, E + 1, D); gv = np.arange(-E, E + 1, D); U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; Z = F.h(X, Y); C = self.grund(U, V) * 0.98
        k = ~(((U[:-1, :-1] + D / 2) > u0) & ((U[:-1, :-1] + D / 2) < u1) & ((V[:-1, :-1] + D / 2) > v0) & ((V[:-1, :-1] + D / 2) < v1))
        d = _daten(np.stack([X, Y, Z], -1), C, _normal(Z, gv, gu), k); g = Geo(); zr = float(np.mean([Z[0].mean(), Z[-1].mean(), Z[:, 0].mean(), Z[:, -1].mean()])) - 2.0; W = 90000.0
        a, b, c, e = gu[0] + self.x0, gu[-1] + self.x0, gv[0] + self.y0, gv[-1] + self.y0
        g.quads([[(-W, -W, zr), (W, -W, zr), (W, c, zr), (-W, c, zr)], [(-W, e, zr), (W, e, zr), (W, W, zr), (-W, W, zr)], [(-W, c, zr), (a, c, zr), (a, e, zr), (-W, e, zr)], [(b, c, zr), (W, c, zr), (W, e, zr), (b, e, zr)]], (0.31, 0.31, 0.20))
        self.m_um = R.mesh(np.concatenate([d, g.data()]))
        z3 = lambda L, dz: np.stack([L[:, 0], L[:, 1], F.h(L[:, 0], L[:, 1]) + dz], 1); L = F._dicht(F.dl, 6.0); B = F._dicht(F.bl, 6.0)
        v = L[:, 1] - self.y0; Lr = L.copy(); Lr[:, 0] += np.where(np.abs(v) < VB, self._glatt_uc(v), 0.0); self.l_rot = R.lines(z3(Lr, 1.2))                   # rote Linie: folgt im Nahbereich dem Graben
        self.l_boden = R.lines([z3(P, 0.15) for P in (L[L[:, 1] > self.y0 + 141.0], L[L[:, 1] < self.y0 - 141.0], B[B[:, 1] > self.y0 + 171.0], B[B[:, 1] < self.y0 - 171.0]) if len(P) > 1])

    def _band_daten(self, s, sl):
        g = (self.grab(s, self._bV)[:, None]) * self._brv; d = self._bd; w = sl * self._bsl; n = (0.8 + 0.35 * self._bn)[..., None]
        Z = self._bZ + self.profil(d, g, w); C = self._bC
        for wt, col in ((0.5 * np.exp(-(d / 5.5) ** 2) * _sm(g, 0.0, 0.6), NASS), ((np.exp(-((d + 2.6) / 1.5) ** 2) * 0.9 + np.exp(-((d - 2.4) / 1.3) ** 2) * 0.7) * _sm(g, 0.0, 0.5), LEHM),
                        ((1 - _sm(np.abs(d - 1.3 * w * _sm(d, 0.0, 0.9)), 1.25, 1.8)) * _sm(g, 0.0, 0.2), LEHM * 0.76), (0.9 * w * np.exp(-((d - 0.9) / 1.5) ** 2), LEHM * 1.22)):
            wt = wt[..., None]; C = C * (1 - wt) + col * n * wt
        return _daten(np.stack([self._bX, self._bY, Z], -1), C, _normal(Z, self._gv, self._gu))
    def band(self, s=None, sl=0.0):
        """Den deutschen Graben auf den Stand (Graben-Uhr s, Rutschung sl) bringen; rechnet nur, wenn sich etwas geaendert hat."""
        key = (None if s is None else round(float(s), 4), round(float(sl), 4))
        if key != self._key: self._vbo.write(self._band_daten(s, sl).tobytes()); self._key = key
    def z(self, u, v, s=None):
        """Bodenhoehe am deutschen Graben (Band) bzw. im Feld."""
        u = np.asarray(u, float); v = np.asarray(v, float); h = self.F.h(self.x0 + u, self.y0 + v)
        return float(h + self.profil(u - self.uc(v), self.grab(s, v) * _sm(VB - np.abs(v), 0.0, 14.0)) if abs(float(u)) < BU else h + self._krater(u, v))
    def P(self, u, v, dz=0.0):
        return (self.x0 + u, self.y0 + v, float(self.F.h(self.x0 + u, self.y0 + v)) + dz)
    def _pfad(self, fn, off, v0, v1, schritt):
        vv = np.arange(v0, v1, 0.05); uu = fn(vv) + off; s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))]); q = np.arange(0, s[-1], schritt)
        return np.interp(q, s, uu), np.interp(q, s, vv)

    def _wasser(self):
        """Stehendes Wasser auf der Grabensohle (ruhige Flaeche) und Pfuetzen in den Trichtern."""
        F = self.F; v = np.arange(-VB + 16.0, VB - 15.9, 0.5); u = self.uc(v); z = F.h(self.x0 + u, self.y0 + v) - TIEF + WT; g = Geo()
        A = np.stack([self.x0 + u - 1.34, self.y0 + v, z], 1); B = np.stack([self.x0 + u + 1.34, self.y0 + v, z], 1); g.quads(np.stack([A[:-1], B[:-1], B[1:], A[1:]], 1), WASSER); self.m_wasser = self.R.mesh(g)
        g = Geo(); n = 18
        for a, c, w in self.krater:
            zz = float(F.h(self.x0 + a, self.y0 + c)) - 0.20 * w; P = [(self.x0 + a + math.cos(t_) * 0.72 * w, self.y0 + c + math.sin(t_) * 0.72 * w, zz) for t_ in np.linspace(0, 2 * math.pi, n, endpoint=False)]
            g.tris([[(self.x0 + a, self.y0 + c, zz), P[k], P[(k + 1) % n]] for k in range(n)], WASSER)
        self.m_pfuetze = self.R.mesh(g)

    def _draht(self, r):
        """Drahtverhau vor beiden Graeben: drei Reihen Holzpfaehle, Draehte als Linien (blenden mit der Entfernung aus)."""
        g = Geo(); dr = [[], []]
        for n, (fn, sgn) in enumerate(((self.uc, -1), (self.ub, 1))):
            for off in (13.0, 16.0, 19.0):
                u, v = self._pfad(fn, sgn * off, -172.0 + off * 0.3, 172.0, 3.4); P = []
                for a, b_ in zip(u, v):
                    a += r.uniform(-0.5, 0.5); b_ += r.uniform(-0.6, 0.6); zz = self.z(a, b_); h_ = r.uniform(0.95, 1.2); x, y = self.x0 + a, self.y0 + b_
                    g.box((x - 0.045, y - 0.045, zz - 0.2), (x + 0.045, y + 0.045, zz + h_), HOLZ); P.append((x, y, zz + h_ - 0.08))
                P = np.array(P); dr[n] += [P, P - (0, 0, 0.42)]
                if off < 19: Q = P.copy(); Q[1::2, 0] += sgn * 3.0; Q[1::2, 2] -= 0.5; dr[n].append(Q)
        self.l_draht = self.R.lines(dr[0] + dr[1]); self.m_pfahl = self.R.mesh(g)
        self.p_draht = self.P(float(self.uc(6.0)) - 16.0, 6.0, 1.0); self.p_bdraht = self.P(float(self.ub(6.0)) + 16.0, 6.0, 1.0)

    def _leute(self, r):
        """Besatzung: die Maenner stehen auf der Sohle im Wasser, Koepfe unter der Brustwehr; einige sitzen auf dem Auftritt. Wenzl in der Bucht bei v = 4,5."""
        g = Geo(); F = self.F; haar = lambda: tuple(c * r.uniform(0.7, 1.2) for c in (0.30, 0.22, 0.13)); v = -72.0; n = 0
        gew = Geo(); I.limb(gew, (0.0, 0.0, 0.0), (0.0, 0.0, 1.02), 0.030, 0.022, (0.26, 0.17, 0.10), 8); I.limb(gew, (0.0, 0.0, 0.95), (0.0, 0.0, 1.25), 0.012, 0.012, (0.16, 0.16, 0.18), 6)
        while v < 72.0:
            v += r.uniform(2.2, 4.6); p = ((v - 0.5) / 22.0) % 1.0
            if not ((0.05 < p < 0.31) or (0.55 < p < 0.81)) or abs(v - 4.5) < 1.5 or abs(v - self.vs) < 2.4: continue
            uc = float(self.uc(v)); zf = float(F.h(self.x0 + uc, self.y0 + v)) - TIEF; n += 1
            if n % 4 == 0: f = soldat(h=r.uniform(1.68, 1.80), sit=True, seat=0.64, lean=0.25, nod=0.2, arms=((0.6, 1.2), (0.6, 1.2)), hair=haar()); I.put(g, f, self.x0 + uc - 0.72, self.y0 + v, zf, r.uniform(-0.2, 0.2))
            else:
                f = soldat(h=r.uniform(1.68, 1.80), lean=r.uniform(0.02, 0.14), nod=r.uniform(0.0, 0.2), arms=((0.15, 0.4), (0.1, 0.3)), turn=r.uniform(-0.4, 0.4), hair=haar()); I.put(g, f, self.x0 + uc + r.uniform(-0.15, 0.45), self.y0 + v, zf, r.choice([math.pi, math.pi / 2, -math.pi / 2]) + r.uniform(-0.3, 0.3))
                if n % 3 == 1: I.add(g, gew, I.place(self.x0 + uc - 0.42, self.y0 + v + 0.5, zf + 0.62, 0.0) @ I.ry(-0.22))
        tom = [soldat(deutsch=False, h=r.uniform(1.70, 1.80), arms=((0.15, 0.3), (0.1, 0.2)), turn=r.uniform(-0.3, 0.3), lean=0.06) for _ in range(3)]
        for v in np.arange(-70.0, 70.0, 4.2):
            vv = v + r.uniform(-1.2, 1.2); u = float(self.ub(vv)) + r.uniform(-0.2, 0.3); I.put(g, tom[int(r.integers(3))], self.x0 + u, self.y0 + vv, float(F.h(self.x0 + u, self.y0 + vv)) - 1.75, r.choice([0.0, math.pi / 2, -math.pi / 2]) + r.uniform(-0.3, 0.3))
        self.m_leute = self.R.mesh(g)
        uc = float(self.uc(4.5)); x, y = self.x0 + uc - 0.12, self.y0 + 4.5; zf = float(F.h(x, y)) - TIEF; self.w_fuss = (x, y, zf)
        f = soldat(h=1.70, lean=0.05, nod=0.05, arms=((0.22, 0.5), (0.18, 0.4)), hair=(0.30, 0.22, 0.13)); g = Geo(); I.put(g, f, x, y, zf, -1.89); self.m_wenzl = self.R.mesh(g)
        self.wenzl = (x, y, zf + 1.66); self.w_brust = (x, y, zf + 1.15)
        self.p_wehr = self.P(uc - 2.6, 6.0, 0.75); ub = float(self.ub(6.0)); self.p_bwehr = self.P(ub + 2.4, 6.0, 0.6); self.p_bgraben = self.P(ub, 6.0, -0.6); self.p_rutsch = (self.x0 + float(self.uc(self.vs)) + 0.6, self.y0 + self.vs, zf + 0.9)
        m = 10.0; a = self.P(float(self.uc(m)), m, 1.7); b = self.P(float(self.ub(m)), m, 1.7); self.p_mass = tuple((np.array(a) + np.array(b)) / 2)
        self.l_mass = self.R.lines([np.array([a, b]), np.array([a, (a[0], a[1], a[2] - 1.6)]), np.array([b, (b[0], b[1], b[2] - 1.6)])]); self.mass_m = abs(a[0] - b[0])

    def _feld(self, r):
        """Kahle Baeume, Kopfweiden, Stuempfe; zwei beschaedigte Gehoefte hinter der Linie (Annahme); schwache Lichter im Dorf (Annahme)."""
        g = Geo(); rinde = (0.19, 0.16, 0.13); F = self.F
        def baum(x, y, z, s, seed):
            q = np.random.default_rng(seed); h_ = q.uniform(3.2, 5.0) * s; I.limb(g, (x, y, z - 0.3), (x + q.uniform(-0.2, 0.2), y + q.uniform(-0.2, 0.2), z + h_), 0.17 * s, 0.10 * s, rinde, 8)
            for _ in range(int(q.integers(4, 7))):
                a = q.uniform(0, 6.283); l_ = q.uniform(1.3, 2.6) * s; z1 = z + h_ * q.uniform(0.55, 1.0); e = (x + math.cos(a) * l_ * 0.75, y + math.sin(a) * l_ * 0.75, z1 + l_ * 0.75); I.limb(g, (x, y, z1), e, 0.075 * s, 0.035 * s, rinde, 6)
                for _ in range(2): a2 = a + q.uniform(-0.9, 0.9); l2 = l_ * q.uniform(0.4, 0.7); I.limb(g, e, (e[0] + math.cos(a2) * l2 * 0.7, e[1] + math.sin(a2) * l2 * 0.7, e[2] + l2 * 0.7), 0.035 * s, 0.014 * s, rinde, 5)
        n = 0
        while n < 130:
            u, v = (r.uniform(-AB - 60, 58), r.uniform(-175, 175)) if n < 16 else (r.uniform(-AB - 600, 900), r.uniform(-600, 600))
            if abs(u - float(self.uc(v))) < 11 or abs(u - float(self.ub(v))) < 9 or (-AB + 8 < u < -10 and n >= 5) or any((u - a) ** 2 + (v - c) ** 2 < (w + 2) ** 2 for a, c, w in self.krater): continue
            z = float(F.h(self.x0 + u, self.y0 + v)); n += 1
            if n % 4 == 0: I.limb(g, (self.x0 + u, self.y0 + v, z - 0.2), (self.x0 + u + 0.1, self.y0 + v, z + r.uniform(0.6, 1.5)), 0.17, 0.14, rinde, 8)
            else: baum(self.x0 + u, self.y0 + v, z, r.uniform(0.8, 1.35), 100 + n)
        zie = np.array((0.42, 0.31, 0.26))
        for (du, dv) in ((150.0, -120.0), (260.0, 110.0), (420.0, -60.0)):
            ax, ay = self.x0 + du, self.y0 + dv; z = float(F.h(ax, ay))
            def wand(x0_, y0_, x1_, y1_, hs):
                for i, h_ in enumerate(hs):
                    a = i / len(hs); b = (i + 1) / len(hs); p0 = (ax + x0_ + (x1_ - x0_) * a, ay + y0_ + (y1_ - y0_) * a); p1 = (ax + x0_ + (x1_ - x0_) * b, ay + y0_ + (y1_ - y0_) * b); d = 0.22
                    g.box((min(p0[0], p1[0]) - d, min(p0[1], p1[1]) - d, z - 0.4), (max(p0[0], p1[0]) + d, max(p0[1], p1[1]) + d, z + h_), tuple(zie * r.uniform(0.9, 1.08)))
            wand(-6, -4.5, 6, -4.5, (3.0, 3.2, 2.1, 1.2, 2.6, 3.1, 1.6, 0.8)); wand(-6, -4.5, -6, 4.5, (3.0, 4.4, 5.6, 4.6, 3.2, 1.4)); wand(6, -4.5, 6, 1.5, (0.8, 1.9, 1.1, 0.5)); wand(-6, 4.5, 1.0, 4.5, (1.4, 2.4, 1.0, 0.6))
        self.m_feld2 = self.R.mesh(g); g = Geo(); mx, my = MESSINES
        for _ in range(9): a = r.uniform(0, 6.283); q = r.uniform(40, 260); x, y = mx + q * math.cos(a), my + q * math.sin(a); g.sphere((x, y, float(F.h(x, y)) + r.uniform(2.0, 4.5)), 2.2, (1.0, 0.72, 0.36), 2.2, 8, 6)
        self.m_licht = self.R.mesh(g); self.dorf = (mx - 40.0, my, float(F.h(mx, my)) + 16.0)

    def _weg(self):
        """Weg der Abloesung vom Dorf den Hang hinunter in den vordersten Graben (Annahme): Linie und Bogenlaenge."""
        F = self.F; mx, my = MESSINES[0] - self.x0, MESSINES[1] - self.y0; e = float(self.uc(4.5))
        L = np.array([(mx - 60, my), (mx - 330, my - 25), (560, 8), (330, -22), (150, -4), (50, 10), (14, 5.5), (e + 1.6, 4.6), (e - 0.1, 4.5)])
        Q = L.copy()
        for _ in range(3):
            N = np.empty((2 * len(Q) - 2, 2)); N[0::2] = 0.75 * Q[:-1] + 0.25 * Q[1:]; N[1::2] = 0.25 * Q[:-1] + 0.75 * Q[1:]; Q = np.concatenate([Q[:1], N, Q[-1:]])
        s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); q = np.arange(0, s[-1], 4.0); u, v = np.interp(q, s, Q[:, 0]), np.interp(q, s, Q[:, 1])
        z = F.h(self.x0 + u, self.y0 + v) + 0.6; self.wg = np.stack([self.x0 + u, self.y0 + v, z], 1); self.wg_s = q; self.l_weg = self.R.lines(self.wg)
    def weg_ort(self, a):
        """Ort auf dem Weg beim Anteil a (0 = Dorf, 1 = Graben), stetig."""
        s = float(np.clip(a, 0, 1)) * self.wg_s[-1]; return np.array([np.interp(s, self.wg_s, self.wg[:, k]) for k in range(3)])

    def _schanzer(self, r):
        """Schanzende Maenner (einer je Loch): NP_G Phasen eines Spatenstichs; vorher liegen sie flach im Feld."""
        self.m_grab = []; self._pack = Geo(); I.rbox(self._pack, (-0.17, -0.2, 0.0), (0.17, 0.2, 0.34), (0.36, 0.28, 0.18), 0.05); I.rbox(self._pack, (-0.2, -0.22, 0.34), (0.2, 0.22, 0.44), (0.40, 0.41, 0.37), 0.05)
        self._gew = Geo(); I.limb(self._gew, (0.0, 0.0, 0.0), (1.02, 0.0, 0.0), 0.030, 0.022, (0.26, 0.17, 0.10), 8); I.limb(self._gew, (0.95, 0.0, 0.0), (1.25, 0.0, 0.0), 0.012, 0.012, (0.16, 0.16, 0.18), 6)
        for k in range(NP_G):
            a = 0.5 - 0.5 * math.cos(2 * math.pi * k / NP_G); a = a * a * (3 - 2 * a); tip = np.array((0.78 - 0.22 * a, 0.02 + 0.55 * a, 0.02 + 0.85 * a)); h = np.array((-0.45, -0.05 - 0.45 * a, 0.90 - 0.40 * a)); h /= np.linalg.norm(h)
            f = soldat(h=1.74, lean=0.72 - 0.40 * a, nod=0.25 - 0.2 * a, reach=(tuple(tip + h * 0.56), tuple(tip + h * 1.04)), step=0.35)
            I.limb(f, tip + h * 0.2, tip + h * 1.18, 0.018, 0.018, (0.42, 0.30, 0.18), 6); I.limb(f, tip, tip + h * 0.28, 0.085, 0.07, (0.30, 0.31, 0.33), 6)
            if 0.25 < a < 0.97: f.sphere(tuple(tip + h * 0.12 + (0, 0, 0.07)), 0.085, tuple(LEHM * 0.8), 0.0, 6, 4)
            self.m_grab.append(self.R.mesh(f))
        f = soldat(h=1.74, arms=((2.6, 0.5), (2.6, 0.5))); self.m_liegt = self.R.mesh(f); n = len(self.vh)
        g = Geo()
        for i, v in enumerate(self.vh):
            u = float(self.uc(v)) + 3.6 + r.uniform(-0.4, 0.6); x, y = self.x0 + u, self.y0 + v + r.uniform(-1.0, 1.0); zz = float(self.F.h(x, y)); w = r.uniform(0, 3.1)
            I.add(g, self._pack, I.place(x, y, zz, w)); I.add(g, self._gew, I.place(x + 0.5, y + 0.3, zz + 0.05, w + 1.0))
        self.m_gepaeck = self.R.mesh(g)
        self.g_ang = math.pi / 2 + r.uniform(-0.35, 0.35, n); self.g_ph = r.integers(0, NP_G, n); self.g_du = r.uniform(-0.15, 0.25, n)
    def schanzer(self, s, bild):
        """Die Maenner zur Graben-Uhr s zeichnen (bild = Bildnummer fuer die Spatenphase)."""
        R = self.R
        for i, v in enumerate(self.vh):
            if abs(v) > VB - 12: continue
            si = s - self.th[i]; u = float(self.uc(v)) + self.g_du[i]; z = float(self.F.h(self.x0 + u, self.y0 + v)) - TIEF * float(_sm(si / 5.6, 0.0, 1.0) ** 0.9) * float(_sm(VB - abs(v), 0.0, 14.0))
            if si < 0.0:
                a = float(_sm(si, -0.7, 0.0)); R.draw(self.m_liegt if a < 0.55 else self.m_grab[0], I.place(self.x0 + u, self.y0 + v, z + 0.13 * (1 - a), math.pi + (self.g_ang[i] - math.pi) * a) @ I.ry(math.pi / 2 * (1 - a)))
            else: R.draw(self.m_grab[(bild + int(self.g_ph[i])) % NP_G], I.place(self.x0 + u, self.y0 + v, z, self.g_ang[i]))

    def _traeger(self):
        """Essentraeger: gehende Soldaten mit Kesseln (NP_T Schrittphasen), kommen bei Dunkelheit hinter der Rueckenwehr entlang nach Sueden."""
        self.m_trag = []; self.zyk = I.zyklus(None, "walk", 1.74)
        for k in range(NP_T):
            f = soldat(h=1.74, walk=k / NP_T, lean=0.10, nod=0.15)
            for hd in f.hands:
                c = (float(hd[0]), float(hd[1]), float(hd[2]) - 0.40); f.revolve([(0.001, 0.0), (0.13, 0.0), (0.14, 0.30), (0.001, 0.31)], 12, (0.30, 0.32, 0.33), 0.0, c); I.limb(f, (c[0], c[1], c[2] + 0.30), tuple(hd), 0.008, 0.008, (0.2, 0.2, 0.2), 4)
            self.m_trag.append(self.R.mesh(f))
        vv = np.arange(60.0, -40.0, -0.1); uu = 5.2 + 0.5 * np.sin(vv / 9.0) + self._glatt_uc(vv)
        self._tw = (np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))]), uu, vv)
    def _glatt_uc(self, v):
        """Grabenverlauf ohne die Schulterwehren (fuer Wege neben dem Graben)."""
        v = np.asarray(v, float); w = 1.0 - _sm(np.abs(v), 105.0, 150.0); return w * (5.0 * np.sin(v / 67.0) + 2.5 * np.sin(v / 29.0 + 1.0) - 2.5 * math.sin(1.0))
    def traeger_ort(self, weg):
        s, uu, vv = self._tw; u = float(np.interp(weg, s, uu)); v = float(np.interp(weg, s, vv)); u2 = float(np.interp(weg + 0.5, s, uu)); v2 = float(np.interp(weg + 0.5, s, vv))
        return u, v, math.atan2(v2 - v, u2 - u)
    def traeger(self, weg, alpha=1.0):
        """Drei Traeger; weg = Meter, die der erste seit v = 60 gegangen ist. Rueckgabe: Kopf des ersten (fuer ein Schild)."""
        kopf = None
        for k in range(3):
            w = weg - 2.4 * k
            if w < 0: continue
            u, v, ang = self.traeger_ort(w); z = float(self.F.h(self.x0 + u, self.y0 + v)); self.R.draw(self.m_trag[int(w / self.zyk * NP_T + 5 * k) % NP_T], I.place(self.x0 + u, self.y0 + v, z, ang), alpha=alpha)
            if k == 0: kopf = (self.x0 + u, self.y0 + v, z + 1.8)
        return kopf

    # ------------------------------------------------------------------------------------------- Licht und Bild
    def licht(self, nacht=0.0):
        """Regentag im Spaetherbst: geschlossene Wolkendecke, graues Licht ohne Schatten. nacht 0..1: bedeckte Nacht (blau, lesbar gehalten)."""
        tag = dict(sunCol=(0.62, 0.61, 0.60), skyCol=(0.80, 0.84, 0.90), gndCol=(0.38, 0.39, 0.40), fogCol=(0.60, 0.63, 0.67), zenith=(0.47, 0.51, 0.57))
        nt = dict(sunCol=(0.38, 0.48, 0.74), skyCol=(0.30, 0.40, 0.66), gndCol=(0.10, 0.13, 0.19), fogCol=(0.10, 0.145, 0.24), zenith=(0.035, 0.05, 0.11))
        e = {k: tuple(a + (b - a) * nacht for a, b in zip(tag[k], nt[k])) for k in tag}; e["sunDir"] = (0.3, -0.5, 0.81); e["stars"] = 0.0; self.R.env = e; self.R.lights = []
    def bild(self, cam, s=None, rutsch=0.0, nacht=0.0, fertig=True, linie=0.0, boden=1.0, weg=0.0, weg_a=0.0, punkt=None, traeger=None, mass=0.0, bildnr=0, fog=None):
        """Ein Bild. s = Graben-Uhr (None = fertige Stellung), fertig = Besatzung/Wasser/Draht zeichnen, linie = rote Frontlinie, boden = dunkle
        Grabenlinie ausserhalb des Nahbereichs, weg/weg_a = Anteil und Deckkraft der Wegspur, punkt = Weltort des Bernsteinpunkts, traeger = Weg der Essentraeger."""
        R, F = self.R, self.F; self.band(s, rutsch); R.shadow(None); R.begin(cam, fog=fog if fog is not None else 0.9 / max(cam.dist * 9.0, 420.0)); e = cam.eye
        R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.5 * (1 - 0.5 * nacht), lit=0.0, depth_write=False, tint=(0.05, 0.07, 0.12, 0.93 * nacht)); R.draw(self.m_kul, lit=0.0, alpha=0.9 * (1 - 0.8 * nacht))
        R.draw(self.m_um); R.draw(F.m_ort, tint=(0.46, 0.40, 0.36, 0.45)); R.draw(F.m_baum); R.draw(self.m_feld); R.draw(self.m_band); R.draw(self.m_feld2); R.draw(self.m_pfuetze)
        if nacht > 0.02: R.draw(self.m_licht, emis=nacht, lit=0.0)
        if fertig:
            R.draw(self.m_wasser); R.draw(self.m_pfahl); R.draw(self.m_leute); R.draw(self.m_wenzl)
            a = 0.8 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
            if a > 0.01: R.line(self.l_draht, (0.17, 0.16, 0.17), 0.03, a, emis=1.0, meters=True, depth=True)
        else: self.schanzer(s, bildnr); R.draw(self.m_gepaeck)
        kopf = self.traeger(*traeger) if traeger is not None else None
        if boden > 0.01: R.line(self.l_boden, (0.20, 0.16, 0.12), 2.6, 0.95 * boden, emis=1.0, meters=True, depth="vorn", vor=0.25)
        if linie > 0.01: R.line(self.l_rot, (1.0, 0.30, 0.24), max(1.2, cam.dist * 0.0045), 0.9 * linie, emis=2.6, meters=True, depth="vorn", vor=0.3)
        if weg_a > 0.01: R.line(self.l_weg, drei.AMBER, max(0.5, cam.dist * 0.0045), 0.95 * weg_a, emis=2.0, meters=True, to=weg, depth="vorn", vor=0.3)
        if mass > 0.01: R.line(self.l_mass, drei.AMBER, 3.0, mass, emis=2.0, depth=False)
        if punkt is not None:
            d = float(np.linalg.norm(np.asarray(cam.eye) - punkt[:3])); R.draw(self.m_punkt, I.place(punkt[0], punkt[1], punkt[2], 0.0, 0.009 * d), lit=0.0, alpha=float(punkt[3]) if len(punkt) > 3 else 1.0)
        return kopf
