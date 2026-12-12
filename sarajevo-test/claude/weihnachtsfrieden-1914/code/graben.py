"""Die deutsche Stellung bei Tag (26. Dezember 1914), von aussen gesehen: gewundener Graben mit Schulterwehren, Sandsaecke mit Schnee,
Posten auf dem Auftritt (Blick nach Westen), Laufroste, Drahtpfaehle, Trichter, kahle Baeume, zerschossenes Gehoeft, drueben die britische Linie.
Eigener Nahbereich fuer die Tagszene (die Nachtszene mit dem aufgeschnittenen Unterstand bleibt in front.py). Gelaendehoehen aus front.Front.h.
Belegt/angenommen: quellen/annahmen-modell.md (Verlauf, Abstand und Ausbau der Graeben sind Annahmen; Frost und duenner Schnee nach den Berichten)."""
import math
import numpy as np
import drei, innen as I
from drei import Geo
from front import soldat, _rausch, _sm, ERDE

SONNE = (-0.8596, -0.4963, 0.1219)                                     # Richtung zur Sonne: Azimut 240 Grad, 7 Grad hoch
SCHNEE = np.array((0.86, 0.89, 0.95)); ERDE_T = np.array((0.34, 0.27, 0.21)); SACK = np.array((0.50, 0.45, 0.36)); HOLZ = (0.30, 0.22, 0.15)

class Graben:
    def __init__(self, R, F):
        self.R, self.F = R, F; x0, y0 = F.x0, F.y0; self.x0, self.y0 = x0, y0
        i = int(np.argmin(np.hypot(F.bl[:, 0] - x0, F.bl[:, 1] - y0))); self.ab = float(np.clip(abs(F.bl[i, 0] - x0), 140.0, 190.0))          # Abstand der Linien hier (Annahme, wie front.py)
        r = np.random.default_rng(26)
        self.krater = [(u, v, c) for u, v, c in zip(r.uniform(-self.ab + 14, -13, 34), r.uniform(-190, 190, 34), r.uniform(1.6, 4.2, 34))] + [(r.uniform(9, 45), r.uniform(-180, 180), r.uniform(1.5, 3.0)) for _ in range(9)]
        self._boden(); self._ausbau(r); self._leute(r); self._feld(r)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.62), 1.0, 24, 16); self.m_sonne = R.mesh(g)

    # ------------------------------------------------------------------------------------------- Verlauf und Profil
    def uc(self, v):
        """Ost-Versatz der deutschen Grabenmitte: Feuerbuchten von ~8 m, dazwischen Schulterwehren (Versatz 3,4 m), dazu ein weiter Bogen."""
        v = np.asarray(v, float); p = ((v - 0.5) / 22.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0))
        return -1.7 + 3.4 * z + 5.0 * np.sin(v / 67.0) + 2.5 * np.sin(v / 29.0 + 1.0) - 2.5 * math.sin(1.0)
    def ub(self, v):
        v = np.asarray(v, float); p = ((v + 6.0) / 26.0) % 1.0; z = np.where(p < 0.5, _sm(p, 0.36, 0.5), 1.0 - _sm(p, 0.86, 1.0))
        return -self.ab - 1.5 + 3.0 * z + 7.0 * np.sin(v / 80.0 + 2.0) + 3.0 * np.sin(v / 33.0)
    def rel(self, U, V):
        """Hoehe relativ zum Gelaende: deutscher Graben (Auftritt und Brustwehr im Westen), britischer Graben (Brustwehr im Osten), Trichter."""
        d = U - self.uc(V)
        z = -1.95 * (1 - _sm(np.abs(d), 0.80, 1.20)) + 1.0 * ((d > -0.86) & (d < -0.22)) + 0.22 * np.exp(-((d + 2.1) / 1.0) ** 2) + 0.38 * np.exp(-((d - 2.1) / 0.85) ** 2)
        b = U - self.ub(V); z = z - 1.7 * (1 - _sm(np.abs(b), 0.8, 1.3)) + 0.45 * np.exp(-((b - 2.2) / 1.0) ** 2) + 0.25 * np.exp(-((b + 2.1) / 0.9) ** 2)
        for a, c, w in self.krater:
            q = ((U - a) ** 2 + (V - c) ** 2) / (w * w); z = z - 0.32 * w * np.exp(-q) + 0.10 * w * np.exp(-((np.sqrt(q) - 1.25) / 0.32) ** 2)
        return z
    def farbe(self, U, V):
        n2 = _rausch(U + 50, V, 1.3, 7); C = self.grund(U, V) * (0.96 + 0.05 * n2)[..., None]
        d = U - self.uc(V); b = U - self.ub(V)
        for dd, k in ((d, 1.0), (b, 0.9)):
            inn = (1 - _sm(np.abs(dd), 1.10, 1.50))[..., None]; C = C * (1 - inn) + ERDE_T * (0.75 + 0.3 * n2)[..., None] * inn                          # Grabenwaende und -sohle: Erde
            auf = (np.exp(-((dd - 2.1 * k) / 1.5) ** 2) * 0.55 + np.exp(-((dd + 2.1) / 1.6) ** 2) * 0.35)[..., None] * _sm(n2, 0.2, 0.7)[..., None]
            C = C * (1 - auf) + ERDE_T * 1.15 * auf                                                                                               # Aufwurf: halb verschneit
        pf = (np.exp(-((d - 4.4 - 0.6 * np.sin(V / 9.0)) / 0.45) ** 2) * 0.6)[..., None]; C = C * (1 - pf) + np.array((0.52, 0.50, 0.48)) * pf           # Trampelpfad hinter der Rueckenwehr
        for a, c, w in self.krater:
            q = np.sqrt((U - a) ** 2 + (V - c) ** 2) / w; k = (1 - _sm(q, 0.25, 1.15))[..., None]; C = C * (1 - k) + ERDE_T * (0.72 + 0.25 * n2)[..., None] * k
        return C

    def grund(self, U, V):
        """Duenne Schneedecke: fast weiss, in weiten weichen Flecken schaut Stoppel/Erde durch (schwach, ohne harte Raender)."""
        n1 = 0.6 * _rausch(U, V, 38.0, 4) + 0.4 * _rausch(U + 300, V - 200, 15.0, 6); n3 = _rausch(U, V - 80, 120.0, 2)
        C = SCHNEE * (0.95 + 0.04 * n3)[..., None]; fleck = (0.22 * _sm(n1, 0.52, 0.80))[..., None]; return C * (1 - fleck) + np.array((0.50, 0.47, 0.40)) * fleck
    def _netz(self, gu, gv, loch=None):
        F = self.F; U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; Z = F.h(X, Y) + self.rel(U, V) * self._rand(U, V); C = self.farbe(U, V); P = np.stack([X, Y, Z], -1)
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)
        k = None
        if loch is not None: k = ~loch((U[:-1, :-1] + U[1:, 1:]) / 2, (V[:-1, :-1] + V[1:, 1:]) / 2); Q, CQ = Q[k], CQ[k]
        else: Q, CQ = Q.reshape(-1, 4, 3), CQ.reshape(-1, 4, 3)
        gy_, gx_ = np.gradient(Z, gv, gu); N = np.stack([-gx_, -gy_, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)                # weich schattiert (sonst Saegezaehne an den Grabenwaenden)
        NQ = np.stack([N[:-1, :-1], N[:-1, 1:], N[1:, 1:], N[1:, :-1]], 2); NQ = NQ[k] if loch is not None else NQ.reshape(-1, 4, 3)
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]), N=np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]])); return g
    def _rand(self, U, V):
        u0, u1, v0, v1 = self.gr; return _sm(np.minimum(np.minimum(U - u0, u1 - U), np.minimum(V - v0, v1 - V)), 0.0, 12.0)

    def _boden(self):
        """Drei Netze ohne Ueberlappung: Band am deutschen Graben 0,25 m, Feld 0,5 m, Umland 20 m (an den Rasterlinien der Hoehendaten, damit die Naehte schliessen)."""
        F, R = self.F, self.R; D = F.d / 2.0
        snap = lambda w, o, f: (f((w + o + F.r) / D) * D - F.r) - o
        self.gr = (snap(-self.ab - 90.0, self.x0, math.floor), snap(80.0, self.x0, math.ceil), snap(-220.0, self.y0, math.floor), snap(220.0, self.y0, math.ceil)); u0, u1, v0, v1 = self.gr; B = 14.0
        band = self._netz(np.arange(-B, B + 0.01, 0.25), np.arange(v0, v1 + 0.01, 0.25)); feld = self._netz(np.arange(u0, u1 + 0.01, 0.5), np.arange(v0, v1 + 0.01, 0.5), loch=lambda U, V: np.abs(U) < B)
        self.m_band = R.mesh(band); self.m_feld = R.mesh(feld)
        E = 2400.0; gu = np.arange(snap(-E, self.x0, math.floor), snap(E, self.x0, math.ceil) + 1, D); gv = np.arange(snap(-E, self.y0, math.floor), snap(E, self.y0, math.ceil) + 1, D)
        U, V = np.meshgrid(gu, gv); X, Y = self.x0 + U, self.y0 + V; Z = F.h(X, Y); C = self.grund(U, V) * 0.985; P = np.stack([X, Y, Z], -1)
        k = ~(((U[:-1, :-1] + D / 2) > u0) & ((U[:-1, :-1] + D / 2) < u1) & ((V[:-1, :-1] + D / 2) > v0) & ((V[:-1, :-1] + D / 2) < v1))
        Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2)[k]; CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2)[k]
        g = Geo(); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        zr = float(Z.min()) - 6.0; W = 90000.0; a, b, c, d = gu[0] + self.x0, gu[-1] + self.x0, gv[0] + self.y0, gv[-1] + self.y0; col = tuple(SCHNEE * 0.95)
        g.quads([[(-W, -W, zr), (W, -W, zr), (W, c, zr), (-W, c, zr)], [(-W, d, zr), (W, d, zr), (W, W, zr), (-W, W, zr)], [(-W, c, zr), (a, c, zr), (a, d, zr), (-W, d, zr)], [(b, c, zr), (W, c, zr), (W, d, zr), (b, d, zr)]], col)
        self.m_um = R.mesh(g)

    def z(self, u, v):
        return float(self.F.h(self.x0 + u, self.y0 + v) + self.rel(np.array(u, float), np.array(v, float)) * self._rand(np.array(u, float), np.array(v, float)))
    def _pfad(self, fn, off, v0, v1, schritt):
        """Punkte im Abstand schritt entlang einer Grabenlinie (Versatz off quer): (u, v, Winkel der Laengsrichtung in rad)."""
        vv = np.arange(v0, v1, 0.05); uu = fn(vv) + off; s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))]); q = np.arange(0, s[-1], schritt)
        u, v = np.interp(q, s, uu), np.interp(q, s, vv); du = np.gradient(uu, vv); w = np.arctan2(1.0, np.interp(q, s, du)); return u, v, w

    def _ausbau(self, r):
        """Sandsaecke (mit Schneehaube), Laufroste, Stuetzpfosten, Drahtpfaehle."""
        R = self.R; g = Geo(); sack = []
        for k in range(4):
            b = Geo(); c = SACK * (0.88 + 0.08 * k); I.rbox(b, (-0.27, -0.155, 0.0), (0.27, 0.155, 0.17), c, 0.08); I.rbox(b, (-0.22, -0.115, 0.13), (0.22, 0.115, 0.20), SCHNEE * (0.97 + 0.01 * k), 0.033); sack.append(b)
        for fn, offs, v0, v1 in ((self.uc, (-1.42, -1.74), -150.0, 150.0), (self.ub, (1.45, 1.76), -120.0, 120.0)):
            for j, off in enumerate(offs):
                u, v, w = self._pfad(fn, off, v0 + 0.26 * j, v1, 0.535)
                for a, b_, c in zip(u, v, w):
                    if r.random() < 0.04: continue
                    zz = self.z(a, b_) - 0.03; I.add(g, sack[r.integers(4)], I.place(self.x0 + a, self.y0 + b_, zz, c + r.uniform(-0.12, 0.12)))
                    if j == 0 and r.random() < 0.22: I.add(g, sack[r.integers(4)], I.place(self.x0 + a + (0.16 if fn is self.uc else -0.16) * math.sin(c), self.y0 + b_, zz + 0.16, c + r.uniform(-0.3, 0.3)))
        rost = Geo(); rost.box((-0.62, -0.06, 0.0), (0.62, 0.06, 0.04), (0.36, 0.28, 0.20)); rost.box((-0.62, -0.03, 0.04), (0.62, 0.03, 0.05), tuple(SCHNEE * 0.92))
        u, v, w = self._pfad(self.uc, 0.32, -150.0, 150.0, 0.30)
        for a, b_, c in zip(u, v, w): I.add(g, rost, I.place(self.x0 + a, self.y0 + b_, self.z(a, b_) + 0.01, c + math.pi / 2))
        u, v, w = self._pfad(self.uc, 0.98, -150.0, 150.0, 1.9)                                                                                # Pfosten der Faschinen an der Rueckwand
        for a, b_, c in zip(u, v, w): zz = self.z(a + 0.4, b_); g.box((self.x0 + a - 0.05, self.y0 + b_ - 0.05, zz - 1.9), (self.x0 + a + 0.05, self.y0 + b_ + 0.05, zz + 0.08), HOLZ)
        dr = []
        for fn, sgn, v0, v1 in ((self.uc, -1, -200.0, 200.0), (self.ub, 1, -200.0, 200.0)):
            for off in (13.0, 16.0, 19.0):
                u, v, w = self._pfad(fn, sgn * off, v0 + off * 0.3, v1, 3.4); P = []
                for a, b_ in zip(u, v):
                    a += r.uniform(-0.5, 0.5); b_ += r.uniform(-0.6, 0.6); zz = self.z(a, b_); h_ = r.uniform(0.95, 1.2); x, y = self.x0 + a, self.y0 + b_
                    g.box((x - 0.045, y - 0.045, zz - 0.2), (x + 0.045, y + 0.045, zz + h_), HOLZ); g.box((x - 0.05, y - 0.05, zz + h_), (x + 0.05, y + 0.05, zz + h_ + 0.035), tuple(SCHNEE)); P.append((x, y, zz + h_ - 0.08))
                P = np.array(P); dr += [P, P - (0, 0, 0.42)]
                if off < 19: Q = P.copy(); Q[1::2, 0] += sgn * 3.0; Q[1::2, 2] -= 0.5; dr.append(Q)
        self.l_draht = R.lines(dr); self.m_ausbau = R.mesh(g)

    def _leute(self, r):
        """Posten auf dem Auftritt, Blick nach Westen; alle in EIN Netz gebacken (wirft Sonnenschatten)."""
        g = Geo(); typ = []
        for k in range(6):
            arme = ((0.50, 0.17, 1.26), (0.50, -0.17, 1.26)) if k % 3 == 0 else (((0.50, 0.17, 1.26), None) if k % 3 == 1 else None)    # Unterarme auf der Brustwehr
            typ.append(soldat(wenzl=(k == 0), h=r.uniform(1.69, 1.80), reach=arme, arms=((0.15, 0.3), (0.1, 0.2)), turn=r.uniform(-0.25, 0.25), nod=r.uniform(-0.05, 0.08), hair=tuple(c * r.uniform(0.7, 1.2) for c in (0.30, 0.22, 0.13))))
        gew = Geo(); I.limb(gew, (0.0, 0.0, 0.0), (1.02, 0.0, 0.0), 0.030, 0.022, (0.26, 0.17, 0.10), 8); I.limb(gew, (0.95, 0.0, 0.0), (1.25, 0.0, 0.0), 0.012, 0.012, (0.16, 0.16, 0.18), 6)
        self.wenzl = None; orte = []
        for v in np.arange(-64.0, 64.0, 0.25):
            p = ((v - 0.5) / 22.0) % 1.0
            if not ((0.03 < p < 0.33) or (0.53 < p < 0.83)): continue                                            # nur in den geraden Buchten
            if orte and v - orte[-1] < 1.45: continue
            if abs(v - 4.5) > 0.8 and (r.random() < 0.45 or (0.0 < v - 4.5 < 3.2)): continue
            orte.append(v)
        for n, v in enumerate(orte):
            u = float(self.uc(v)) - 0.56; zz = self.z(u, v); k = 0 if abs(v - 4.5) <= 0.8 and self.wenzl is None else 1 + int(r.integers(5)); w = math.pi + r.uniform(-0.2, 0.2) * (k > 0)
            I.add(g, typ[k], I.place(self.x0 + u, self.y0 + v, zz, w))
            if k == 0: self.wenzl = (self.x0 + u, self.y0 + v, zz + typ[0].Hd[2, 3] if hasattr(typ[0], "Hd") else zz + 1.6)
            if n % 3 == 1: I.add(g, gew, I.place(self.x0 + u - 0.30, self.y0 + v + 0.62, zz + 1.24, math.pi + 0.05) @ I.ry(-0.06))          # Gewehr auf der Brustwehr
        tom = []
        for k in range(3): tom.append(soldat(deutsch=False, h=r.uniform(1.70, 1.80), arms=((0.15, 0.3), (0.1, 0.2)), turn=r.uniform(-0.3, 0.3)))
        for v in np.arange(-70.0, 70.0, 6.5):
            vv = v + r.uniform(-2, 2); u = float(self.ub(vv)) + 0.45; I.add(g, tom[int(r.integers(3))], I.place(self.x0 + u, self.y0 + vv, self.z(u, vv) + 0.75, r.uniform(-0.3, 0.3)))
        self.m_leute = self.R.mesh(g)
        self.p_deutsch = (self.x0 + float(self.uc(-34.0)), self.y0 - 34.0, self.z(float(self.uc(-34.0)) - 2.0, -34.0) + 0.6); self.p_brit = (self.x0 + float(self.ub(-20.0)), self.y0 - 20.0, self.z(float(self.ub(-20.0)) + 2.2, -20.0) + 0.6)

    def _feld(self, r):
        """Kahle Baeume und Stuempfe, zerschossenes Gehoeft zwischen den Linien (Annahme)."""
        g = Geo(); rinde = (0.20, 0.16, 0.13)
        def baum(x, y, z, s, seed):
            q = np.random.default_rng(seed); h_ = q.uniform(3.2, 5.0) * s; I.limb(g, (x, y, z - 0.3), (x + q.uniform(-0.2, 0.2), y + q.uniform(-0.2, 0.2), z + h_), 0.17 * s, 0.10 * s, rinde, 8)
            for _ in range(int(q.integers(4, 7))):
                a = q.uniform(0, 6.283); l_ = q.uniform(1.3, 2.6) * s; z1 = z + h_ * q.uniform(0.55, 1.0); e = (x + math.cos(a) * l_ * 0.75, y + math.sin(a) * l_ * 0.75, z1 + l_ * 0.75); I.limb(g, (x, y, z1), e, 0.075 * s, 0.035 * s, rinde, 6)
                for _ in range(2): a2 = a + q.uniform(-0.9, 0.9); l2 = l_ * q.uniform(0.4, 0.7); I.limb(g, e, (e[0] + math.cos(a2) * l2 * 0.7, e[1] + math.sin(a2) * l2 * 0.7, e[2] + l2 * 0.7), 0.035 * s, 0.014 * s, rinde, 5)
        n = 0
        while n < 150:
            u, v = (r.uniform(-self.ab - 70, 70), r.uniform(-200, 200)) if n < 30 else ((r.uniform(25, 520), r.uniform(-520, 420)) if n < 80 else (r.uniform(-self.ab - 520, -self.ab - 25), r.uniform(-520, 420)))
            if abs(u - float(self.uc(v))) < 7 or abs(u - float(self.ub(v))) < 7 or any((u - a) ** 2 + (v - c) ** 2 < (w + 2) ** 2 for a, c, w in self.krater): continue
            z = self.z(u, v); n += 1
            if n % 4 == 0: I.limb(g, (self.x0 + u, self.y0 + v, z - 0.2), (self.x0 + u + 0.1, self.y0 + v, z + r.uniform(0.6, 1.5)), 0.17, 0.14, rinde, 8)       # abgeschossener Stumpf
            else: baum(self.x0 + u, self.y0 + v, z, r.uniform(0.8, 1.35), 100 + n)
        zie = (0.40, 0.31, 0.27); sn = tuple(SCHNEE)
        for hof, (du, dv) in enumerate(((-self.ab * 0.52, 62.0), (150.0, -150.0), (210.0, -40.0), (120.0, -330.0), (300.0, -230.0), (260.0, 120.0), (-self.ab - 110.0, -90.0), (-self.ab - 190.0, 40.0), (-self.ab - 260.0, -200.0), (-self.ab - 150.0, -330.0))):
            ax, ay = self.x0 + du, self.y0 + dv; z = float(self.F.h(ax, ay))
            if hof == 0: self.hof = (ax, ay, z + 4.0)
            def wand(x0_, y0_, x1_, y1_, hs):
                n_ = len(hs)
                for i, h_ in enumerate(hs):
                    a = i / n_; b = (i + 1) / n_; p0 = (ax + x0_ + (x1_ - x0_) * a, ay + y0_ + (y1_ - y0_) * a); p1 = (ax + x0_ + (x1_ - x0_) * b, ay + y0_ + (y1_ - y0_) * b); d = 0.22
                    c0 = (min(p0[0], p1[0]) - d, min(p0[1], p1[1]) - d, z - 0.4); c1 = (max(p0[0], p1[0]) + d, max(p0[1], p1[1]) + d, z + h_); g.box(c0, c1, tuple(np.array(zie) * r.uniform(0.9, 1.08))); g.box((c0[0] - 0.03, c0[1] - 0.03, z + h_), (c1[0] + 0.03, c1[1] + 0.03, z + h_ + 0.07), sn)
            wand(-6, -4.5, 6, -4.5, (3.0, 3.2, 2.1, 1.2, 2.6, 3.1, 1.6, 0.8)); wand(-6, -4.5, -6, 4.5, (3.0, 4.4, 5.6, 4.6, 3.2, 1.4)); wand(6, -4.5, 6, 1.5, (0.8, 1.9, 1.1, 0.5)); wand(-6, 4.5, 1.0, 4.5, (1.4, 2.4, 1.0, 0.6))
            for k in range(4): I.limb(g, (ax - 5.6, ay - 3.5 + 2.2 * k, z + 3.0), (ax - 1.2 + r.uniform(-1, 1), ay - 3.5 + 2.2 * k + r.uniform(-0.5, 0.5), z + 0.3), 0.07, 0.07, (0.18, 0.14, 0.11), 6)   # heruntergebrochene Sparren
        # Tiefe im Bild (Annahme, sinnbildlich): Pappelreihe an einer Strasse hinter der britischen Linie, Hecken zwischen den Feldern, ein zerschossenes Dorf mit Kirchturmstumpf
        for i in range(46):
            v = -330.0 + i * 15.0 + r.uniform(-2, 2); u = -self.ab - 150.0 + 0.18 * v + r.uniform(-1.5, 1.5); x, y = self.x0 + u, self.y0 + v; z = float(self.F.h(x, y)); h_ = r.uniform(9, 14) * (0.45 if i % 7 == 3 else 1.0)
            I.limb(g, (x, y, z - 0.3), (x, y, z + h_), 0.22, 0.05, rinde, 6)
            for k in range(9): a = r.uniform(0, 6.283); z1 = z + h_ * r.uniform(0.25, 0.95); I.limb(g, (x, y, z1), (x + math.cos(a) * 0.9, y + math.sin(a) * 0.9, z1 + r.uniform(1.4, 2.4)), 0.05, 0.015, rinde, 4)
        for (u0, v0, u1, v1) in ((-self.ab * 0.5 - 30, -160, -self.ab * 0.5 + 20, -40), (-self.ab - 60, -120, -self.ab - 20, 90), (-self.ab - 330, 30, -self.ab - 120, 150), (40, 60, 130, 200), (-self.ab * 0.35, 80, -self.ab * 0.7, 190)):
            n_ = int(math.hypot(u1 - u0, v1 - v0) / 1.3)
            for i in range(n_):
                if r.random() < 0.22: continue                                                                                                      # Luecken: zerschossen
                a = i / n_; x, y = self.x0 + u0 + (u1 - u0) * a + r.uniform(-0.3, 0.3), self.y0 + v0 + (v1 - v0) * a + r.uniform(-0.3, 0.3); z = float(self.F.h(x, y)); rr = r.uniform(0.6, 1.0)
                g.sphere((x, y, z + rr * 0.6), rr, tuple(np.array((0.20, 0.18, 0.15)) * r.uniform(0.85, 1.15)), 0.0, 7, 5); g.sphere((x, y, z + rr * 1.15), rr * 0.72, sn, 0.0, 7, 4)
        dx, dy = self.x0 - self.ab - 420.0, self.y0 - 60.0; dz = float(self.F.h(dx, dy))
        for i in range(26):
            hx, hy = dx + r.uniform(-90, 90), dy + r.uniform(-140, 140); hz = float(self.F.h(hx, hy)); w_, d_, h_ = r.uniform(5, 9), r.uniform(6, 11), r.uniform(2.5, 6.0); c_ = tuple(np.array(zie) * r.uniform(0.85, 1.1))
            g.box((hx - w_ / 2, hy - d_ / 2, hz - 0.4), (hx + w_ / 2, hy + d_ / 2, hz + h_ * 0.55), c_); g.box((hx - w_ / 2, hy - d_ / 2, hz + h_ * 0.55), (hx - w_ / 2 + 0.5, hy + d_ * r.uniform(-0.2, 0.5), hz + h_), c_); g.box((hx - w_ / 2 - 0.1, hy - d_ / 2 - 0.1, hz + h_ * 0.55), (hx + w_ / 2 + 0.1, hy + d_ / 2 + 0.1, hz + h_ * 0.55 + 0.12), sn)
        g.box((dx - 4, dy - 4, dz - 0.4), (dx + 4, dy + 4, dz + 17.0), zie); g.box((dx - 4, dy - 4, dz + 17.0), (dx - 0.5, dy + 1.0, dz + 23.0), zie); g.box((dx - 4.1, dy - 4.1, dz + 17.0), (dx + 4.1, dy + 4.1, dz + 17.15), sn); g.box((dx - 4, dy + 4, dz - 0.4), (dx + 22, dy + 14, dz + 6.0), zie); g.box((dx - 4.1, dy + 3.9, dz + 6.0), (dx + 22.1, dy + 14.1, dz + 6.15), sn)
        self.m_feld2 = self.R.mesh(g)
        import heimat; wk = heimat.wolken(31, n=26, grau=0.15, dicht=1.5); self.m_wolken = self.R.mesh(wk)

    # ------------------------------------------------------------------------------------------- Licht und Bild
    def licht(self):
        """Frostklarer Spaetnachmittag: die Sonne steht tief im Westsuedwesten ueber dem Niemandsland (die Posten schauen ins Licht), warmer Dunst."""
        self.R.env = dict(sunDir=SONNE, sunCol=(1.45, 1.05, 0.70), skyCol=(0.50, 0.57, 0.74), gndCol=(0.42, 0.42, 0.47), fogCol=(0.93, 0.85, 0.79), zenith=(0.44, 0.56, 0.78), stars=0.0); self.R.lights = []
    def schatten(self):
        self.R.sonne([self.m_band, self.m_feld, self.m_ausbau, self.m_leute, self.m_feld2], center=(self.x0 - self.ab / 2, self.y0, self.F.z0), radius=300.0, soft=0.5)
    def bild(self, cam):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.9 / max(cam.dist * 9.0, 260.0))
        e = np.array(cam.eye, float); D = 0.8 * cam.far; p = e + np.array(SONNE) * D                                           # Sonnenscheibe mit Hof im Dunst (ohne Nebel, ohne Tiefe)
        for rad, al, em in [(900.0 * 0.945 ** k, 0.012 + 0.0012 * k, 1.0 + 0.02 * k) for k in range(44)] + [(70.0, 1.0, 3.4)]:                # weicher Hof aus vielen duennen Schalen
            R.draw(self.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad * D / 6000.0), alpha=al, emis=em, lit=0.0, depth_write=False)
        R.draw(self.m_wolken, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.55, lit=0.0, tint=(1.0, 0.90, 0.80, 0.6), depth_write=False)
        R.draw(self.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum); R.draw(self.m_feld); R.draw(self.m_band); R.draw(self.m_ausbau); R.draw(self.m_leute); R.draw(self.m_feld2)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))                                     # duenner Draht flimmert aus der Ferne: ausblenden
        if a > 0.01: R.line(self.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
