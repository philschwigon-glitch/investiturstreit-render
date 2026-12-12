"""Schwandorf in der Oberpfalz, Sommer 1914 (echtes Gelaende, data/gelaende-schwandorf.npz; Meter um 49,3270 N / 12,1090 O, x Ost, y Nord).
Belegt: Gelaende (Naabtal im Westen, Weinberg im Osten), dass es Marktplatz, Pfarrkirche St. Jakob und Blasturm gibt.
ANGENOMMEN (quellen/annahmen-modell.md): Lauf der Naab im Talboden, Grundriss des Markts und der Gassen, Aussehen aller Haeuser –
der Stadtplan ist SCHEMATISCH (die Kartendaten waren hier nicht abrufbar)."""
import math, os
import numpy as np
import drei
from drei import Geo
import innen as I
from front import _sm, _rausch, _glatt

M0, M1 = np.array((-160.0, 55.0)), np.array((95.0, -64.0))            # Achse des Marktplatzes: unten (West) -> oben (Ost, zur Kirche)
NAAB = [(-560, 4000), (-520, 3000), (-640, 2200), (-500, 1500), (-380, 900), (-430, 300), (-380, -200), (-470, -800), (-620, -1500), (-520, -2300), (-640, -3200), (-560, -4000)]
BLASTURM = (330.0, 95.0); KIRCHE = (158.0, -78.0)

def haus(g, x, y, z, w, d, h, ang, col, roof, fenster=True, r=None):
    """Giebelhaus: First laengs d, Giebel nach vorn/hinten (lokal -y = vorn). ang in Grad."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(p): return (x + p[0] * c - p[1] * s, y + p[0] * s + p[1] * c, z + p[2])
    a, b = w / 2, d / 2; f = h + 0.48 * w; col = np.asarray(col, float); dk = col * 0.88
    g.quads([[T((-a, -b, -1.5)), T((a, -b, -1.5)), T((a, -b, h)), T((-a, -b, h))], [T((a, b, -1.5)), T((-a, b, -1.5)), T((-a, b, h)), T((a, b, h))]], col)
    g.quads([[T((a, -b, -1.5)), T((a, b, -1.5)), T((a, b, h)), T((a, -b, h))], [T((-a, b, -1.5)), T((-a, -b, -1.5)), T((-a, -b, h)), T((-a, b, h))]], dk)
    g.tris([[T((-a, -b, h)), T((a, -b, h)), T((0, -b, f))], [T((a, b, h)), T((-a, b, h)), T((0, b, f))]], col)
    o = 0.3; g.quads([[T((-a - o, -b - o, h - 0.15)), T((0, -b - o, f + 0.02)), T((0, b + o, f + 0.02)), T((-a - o, b + o, h - 0.15))], [T((0, -b - o, f + 0.02)), T((a + o, -b - o, h - 0.15)), T((a + o, b + o, h - 0.15)), T((0, b + o, f + 0.02))]], roof)
    if fenster:
        n = max(2, int(w / 2.6)); gl = (0.07, 0.08, 0.11); lit = (1.0, 0.76, 0.42)
        for fl in range(int((h - 1.0) / 2.9)):
            for i in range(n):
                u = -a + (i + 0.5) * w / n; zz = 1.3 + fl * 2.9; an = r is not None and r.random() < 0.10
                P = [T((u - 0.45, -b - 0.04, zz)), T((u + 0.45, -b - 0.04, zz)), T((u + 0.45, -b - 0.04, zz + 1.35)), T((u - 0.45, -b - 0.04, zz + 1.35))]; g.quads([P], lit if an else gl, 1.2 if an else 0.0)

def buerger(frau=False, hut=True, r=None, **kw):
    """Buerger von 1914: Mann in dunklem Anzug mit Hut oder Schiebermuetze, Frau mit langem Rock."""
    r = r or np.random.default_rng(0); d = r.uniform(0.8, 1.15)
    if frau: kw.setdefault("coat", tuple(c * d for c in r.choice([(0.42, 0.36, 0.34), (0.30, 0.33, 0.42), (0.50, 0.46, 0.40)]))); kw.setdefault("skirt", 1); kw.setdefault("h", r.uniform(1.56, 1.66)); kw.setdefault("long_hair", False)
    else: kw.setdefault("coat", tuple(c * d for c in r.choice([(0.20, 0.20, 0.22), (0.27, 0.23, 0.19), (0.24, 0.26, 0.30), (0.33, 0.30, 0.25)]))); kw.setdefault("legs", (0.17, 0.17, 0.19)); kw.setdefault("h", r.uniform(1.66, 1.80))
    kw.setdefault("style", "kurz"); g = I.figur(**kw); hd = np.asarray(g.head, float); s = kw["h"] / 1.75
    if hut and not frau:
        hc = tuple(c * 0.8 for c in kw["coat"]); g.revolve([(0.17 * s, 0.070 * s), (0.105 * s, 0.078 * s), (0.10 * s, 0.17 * s), (0.02 * s, 0.18 * s)], 16, hc, 0.0, tuple(hd))
    elif frau: g.sphere((hd[0] - 0.06 * s, hd[1], hd[2] + 0.07 * s), 0.07 * s, (0.26, 0.18, 0.12), 0.0, 10, 8)                      # Haarknoten
    return g

class Ort:
    def __init__(self, R):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-schwandorf.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"])
        self.naab = _glatt(NAAB, 4); self.ax = (M1 - M0) / np.linalg.norm(M1 - M0); self.qu = np.array((-self.ax[1], self.ax[0])); self.ml = float(np.linalg.norm(M1 - M0)); self.az = math.degrees(math.atan2(self.ax[1], self.ax[0]))
        self.rng = np.random.default_rng(1914); self._gelaende(); self._stadt(); self._leute()

    def h(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1
        u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv
    def markt(self, s, q, dz=0.0):
        """Punkt auf dem Markt: s = Meter laengs der Achse (0 unten), q = quer (+ = links der Achse/Nordseite)."""
        p = M0 + self.ax * s + self.qu * q; return (float(p[0]), float(p[1]), float(self.h(p[0], p[1])) + dz)
    def _dnaab(self, X, Y):
        P = self.naab; return np.abs(X - np.interp(Y, P[::-1, 1], P[::-1, 0]))
    def dichte(self, X, Y):
        """Bebauung 1914 (rund 7 000 Einwohner): dichter Kern um den Markt, lockere Raender, nichts im Fluss, wenig am Steilhang."""
        dk = np.hypot((X + 20) / 1.25, Y + 20); return np.exp(-(dk / 330.0) ** 2) * (self._dnaab(X, Y) > 55) * (self.h(X, Y) < 395)

    def _gelaende(self):
        R = self.R; st = 2; Z = self.Z[::st, ::st].copy(); n = Z.shape[0]; g = np.linspace(-self.r, self.r, n); X, Y = np.meshgrid(g, g); D = self.d * st
        dn = self._dnaab(X, Y); Z -= 1.6 * (1 - _sm(dn, 14.0, 30.0)) * (Z < 362)
        a = _rausch(X, Y, 210.0, 4); b = _rausch(X, Y, 60.0, 6); feld = np.where((a < 0.33)[..., None], np.array([0.60, 0.50, 0.24]), np.where((a < 0.66)[..., None], np.array([0.30, 0.42, 0.17]), np.array([0.40, 0.46, 0.20])))   # reifes Korn, Wiese, Kleefeld
        wald = _sm(Z, 386.0, 404.0) * (_rausch(X, Y, 300.0, 8) > 0.25); C = feld * (0.85 + 0.25 * b)[..., None]; C = C * (1 - wald[..., None]) + np.array([0.11, 0.21, 0.10]) * (0.8 + 0.4 * b)[..., None] * wald[..., None]
        aue = (1 - _sm(dn, 30.0, 160.0))[..., None]; C = C * (1 - 0.7 * aue) + np.array([0.26, 0.40, 0.17]) * 0.7 * aue
        st_ = np.clip(self.dichte(X, Y) * 1.6, 0, 1)[..., None]; C = C * (1 - 0.8 * st_) + np.array([0.62, 0.57, 0.47]) * 0.8 * st_
        ws = (dn < 15.0)[..., None]; C = np.where(ws, np.array([0.20, 0.30, 0.38]), C); self.wald = (X[wald > 0.5], Y[wald > 0.5])
        P = np.stack([X, Y, Z], -1); gg = Geo(); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gg.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        r = self.r; F = 60000.0; zr = 356.0; cr = (0.33, 0.40, 0.20)
        for (p, q, c_, d_) in (((-F, -F), (F, -F), (F, -r), (-F, -r)), ((-F, r), (F, r), (F, F), (-F, F)), ((-F, -r), (-r, -r), (-r, r), (-F, r)), ((r, -r), (F, -r), (F, r), (r, r))):
            gg.quads([[(*p, zr), (*q, zr), (*c_, zr), (*d_, zr)]], cr)
        self.m_gel = R.mesh(gg)
        L = self.naab; self.l_naab = R.lines(np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + 0.4], 1))

    def _stadt(self):
        R = self.R; r = self.rng; g = Geo(); WAND = [(0.80, 0.74, 0.60), (0.74, 0.66, 0.52), (0.84, 0.80, 0.70), (0.70, 0.60, 0.50), (0.78, 0.70, 0.62), (0.66, 0.64, 0.56)]; DACH = [(0.50, 0.24, 0.17), (0.44, 0.22, 0.16), (0.38, 0.21, 0.17), (0.30, 0.20, 0.18)]
        self.breite = lambda s: 30.0 - 14.0 * (s / self.ml)                                                               # Markt: unten 30 m breit, oben 16 m
        for seite in (1, -1):                                                                                            # zwei geschlossene Hauszeilen, Giebel zum Platz
            s = -4.0
            while s < self.ml + 4:
                w = r.uniform(7.5, 11.5); dd = r.uniform(13, 19); hh = r.uniform(7.2, 10.2); q = seite * (self.breite(np.clip(s, 0, self.ml)) / 2 + dd / 2); x, y, z = self.markt(s + w / 2, q)
                if not (seite == 1 and 118 < s + w / 2 < 150): haus(g, x, y, z, w, dd, hh, self.az + (180 if seite == 1 else 0), np.array(WAND[r.integers(len(WAND))]) * r.uniform(0.92, 1.05), DACH[r.integers(len(DACH))], r=r)
                s += w + 0.15
        # Anschlagwand: glatte Hauswand an der Nordseite (s 118..150 frei = Rathaus, traufstaendig), Anschlag daran
        x, y, z = self.markt(134.0, self.breite(134.0) / 2 + 7.0); haus(g, x, y, z, 14.0, 31.0, 8.6, self.az + 90, (0.82, 0.78, 0.66), (0.44, 0.22, 0.16), fenster=False)
        self.anschlag = self.markt(134.0, self.breite(134.0) / 2 - 0.06, 1.75); self.vor = self.markt(134.0, self.breite(134.0) / 2 - 3.0)
        n = 0; hs = []
        while n < 760:                                                                                                   # uebrige Stadt: Haeuser an schematischen Gassen (parallel/quer zum Markt)
            x, y = r.uniform(-900, 700), r.uniform(-800, 800)
            if r.random() > float(self.dichte(x, y)) * 1.5: continue
            p = np.array((x, y)) - M0; s_, q_ = float(p @ self.ax), float(p @ self.qu)
            if -25 < s_ < self.ml + 25 and abs(q_) < self.breite(np.clip(s_, 0, self.ml)) / 2 + 22: continue
            if any((x - a) ** 2 + (y - b) ** 2 < 14.5 ** 2 for a, b in hs): continue
            hs.append((x, y)); n += 1; w = r.uniform(7, 11); haus(g, x, y, float(self.h(x, y)), w, r.uniform(9, 14), r.uniform(4.6, 7.5), self.az + 90 * r.integers(4) + r.uniform(-8, 8), np.array(WAND[r.integers(len(WAND))]) * r.uniform(0.9, 1.05), DACH[r.integers(len(DACH))], fenster=False)
        self.haeuser = np.array(hs)
        # Pfarrkirche St. Jakob (Langhaus, Turm mit Spitzhelm) am oberen Ende; Blasturm (Wachturm am Hang)
        kx, ky = KIRCHE; kz = float(self.h(kx, ky)); haus(g, kx, ky, kz, 16.0, 40.0, 13.0, self.az + 90, (0.86, 0.82, 0.72), (0.42, 0.22, 0.17), fenster=False)
        tx, ty = kx - self.ax[0] * 25, ky - self.ax[1] * 25; g.box((tx - 4, ty - 4, kz - 2), (tx + 4, ty + 4, kz + 30), (0.84, 0.80, 0.70)); g.revolve([(5.4, 0.0), (4.2, 2.0), (1.4, 12.0), (0.05, 20.0)], 4, (0.24, 0.30, 0.28), 0.0, (tx, ty, kz + 30)); self.turm = (tx, ty, kz + 34)
        bx, by = BLASTURM; bz = float(self.h(bx, by)); g.box((bx - 4.2, by - 4.2, bz - 2), (bx + 4.2, by + 4.2, bz + 17), (0.74, 0.70, 0.60)); g.revolve([(6.6, 0.0), (0.05, 8.5)], 4, (0.46, 0.23, 0.17), 0.0, (bx, by, bz + 17)); self.blasturm = (bx, by, bz + 20)
        # Markt: Pflaster (duenne Platte folgt dem Gelaende), Brunnen, Anschlagtafel
        for s in np.arange(-6, self.ml + 6, 6.0):
            b = self.breite(np.clip(s, 0, self.ml)) / 2 + 0.5; P = [self.markt(s, -b, 0.12), self.markt(s + 6, -b, 0.12), self.markt(s + 6, b, 0.12), self.markt(s, b, 0.12)]; g.quads([P], np.array((0.52, 0.49, 0.43)) * r.uniform(0.96, 1.04))
        fx, fy, fz = self.markt(70.0, 0.0, 0.12); g.revolve([(2.4, 0.0), (2.4, 0.7), (2.1, 0.7), (2.1, 0.25), (0.3, 0.25), (0.3, 2.6), (0.05, 3.0)], 10, (0.60, 0.58, 0.54), 0.0, (fx, fy, fz)); self.brunnen = (fx, fy, fz)
        self.m_stadt = R.mesh(g)
        # der Anschlag: weisses Blatt mit schwarzem Kopf und Zeilen (Wortlaut nicht lesbar – steht in der Tafel)
        g = Geo(); c, s_ = self.ax; nq = -self.qu; ax_, ay_, az_ = self.anschlag
        def Pp(u, v, o): return (ax_ + c * u + nq[0] * o, ay_ + s_ * u + nq[1] * o, az_ + v)
        g.quads([[Pp(-0.9, -0.7, -0.02), Pp(0.9, -0.7, -0.02), Pp(0.9, 0.95, -0.02), Pp(-0.9, 0.95, -0.02)]], (0.30, 0.22, 0.15))       # Brett
        g.quads([[Pp(0.42, -0.60, 0.03), Pp(-0.42, -0.60, 0.03), Pp(-0.42, 0.62, 0.03), Pp(0.42, 0.62, 0.03)]], (0.93, 0.90, 0.80), 0.35)
        g.quads([[Pp(0.33, 0.40, 0.045), Pp(-0.33, 0.40, 0.045), Pp(-0.33, 0.53, 0.045), Pp(0.33, 0.53, 0.045)]], (0.08, 0.08, 0.08))
        for i in range(8): w_ = 0.34 if i < 7 else 0.18; v = 0.28 - i * 0.105; g.quads([[Pp(0.34, v, 0.045), Pp(0.34 - 2 * w_, v, 0.045), Pp(0.34 - 2 * w_, v + 0.035, 0.045), Pp(0.34, v + 0.035, 0.045)]], (0.16, 0.15, 0.15))
        self.m_anschlag = R.mesh(g)
        tg = Geo(); tg.revolve([(0.22, 0.0), (0.18, 2.6)], 6, (0.30, 0.22, 0.15)); tg.sphere((0, 0, 5.4), 3.2, (0.20, 0.36, 0.16), 0.0, 8, 6)
        pts = []; wx, wy = self.wald; k = r.choice(len(wx), min(len(wx), 5200), replace=False)
        for x, y in zip(wx[k] + r.uniform(-10, 10, len(k)), wy[k] + r.uniform(-10, 10, len(k))): pts.append((x, y, r.uniform(1.6, 2.6)))
        while len(pts) < 5900:
            x, y = r.uniform(-1500, 1300), r.uniform(-1500, 1500)
            if 0.03 < float(self.dichte(x, y)) < 0.75 and np.min((self.haeuser[:, 0] - x) ** 2 + (self.haeuser[:, 1] - y) ** 2) > 100 and abs(float((np.array((x, y)) - M0) @ self.qu)) > 45: pts.append((x, y, r.uniform(0.9, 1.5)))
        for y in np.arange(-3900, 3900, 22.0):                                                                           # Erlen und Weiden am Ufer
            for sd in (-1, 1):
                if r.random() < 0.55: x = float(np.interp(y, self.naab[::-1, 1], self.naab[::-1, 0])) + sd * r.uniform(19, 30); pts.append((x, y, r.uniform(0.9, 1.5)))
        pts = np.array(pts); self.m_baum = R.mesh(tg, instances=np.concatenate([pts[:, :2], self.h(pts[:, 0], pts[:, 1])[:, None] - 0.3, pts[:, 2:3], np.ones((len(pts), 3)) * r.uniform(0.8, 1.15, (len(pts), 1))], 1))

    def _leute(self):
        """Menschen auf dem Markt (stehen; die Gruppe vor dem Anschlag schaut zur Wand), dazu der junge Wenzel mit der Zeitung am Brunnen."""
        R = self.R; r = self.rng; self.volk = []; typen = [R.mesh(buerger(r=r)), R.mesh(buerger(r=r, hut=True, arms=((0.25, 0.5), (0.1, 0.2)))), R.mesh(buerger(frau=True, r=r)), R.mesh(buerger(r=r, arms=((0.0, 0.0), (0.9, 1.6)))), R.mesh(buerger(frau=True, r=r, arms=((0.5, 1.2), (0.5, 1.2))))]
        vx, vy, vz = self.vor; wand = math.atan2(self.qu[1], self.qu[0])
        for i in range(17):                                                                                              # Traube vor dem Anschlag, drei lockere Reihen
            reihe = i % 3; u = (i // 3 - 2.5) * 0.95 + r.uniform(-0.25, 0.25); ab = 1.3 + reihe * 0.95 + r.uniform(-0.15, 0.15); x, y, z = self.markt(134.0 + u, self.breite(134.0) / 2 - ab, 0.13)
            self.volk.append((typen[r.integers(len(typen))], I.place(x, y, z, wand + math.atan2(-u * 0.5, ab + 1) * 0.6 + r.uniform(-0.12, 0.12))))
        for i in range(46):
            s = r.uniform(6, self.ml - 6); q = r.uniform(-1, 1) * (self.breite(s) / 2 - 2.2); x, y, z = self.markt(s, q, 0.13)
            if abs(s - 134) < 7 and q > 4 or math.hypot(x - self.brunnen[0], y - self.brunnen[1]) < 5.5: continue
            zu = math.atan2(self.vor[1] - y, self.vor[0] - x) if r.random() < 0.6 else r.uniform(0, 6.283); self.volk.append((typen[r.integers(len(typen))], I.place(x, y, z, zu)))
        # Wenzel, 18: Jacke, Schiebermuetze, die Zeitung in beiden Haenden – steht am Brunnenrand (2,9 m vom Brunnen, Blick zum Anschlag)
        wx, wy, wz = self.markt(78.5, 3.0, 0.13); self.wenzel = (wx, wy, wz); zu = math.atan2(self.vor[1] - wy, self.vor[0] - wx)
        f = I.figur(h=1.70, coat=(0.34, 0.30, 0.24), legs=(0.20, 0.19, 0.18), hair=(0.30, 0.22, 0.13), style="kurz", reach=((0.36, 0.17, 1.22), (0.36, -0.17, 1.22)), nod=0.38)
        hd = np.asarray(f.head, float); f.revolve([(0.115, 0.055), (0.125, 0.085), (0.10, 0.115), (0.02, 0.12)], 16, (0.26, 0.24, 0.20), 0.0, tuple(hd)); f.box((hd[0] + 0.07, hd[1] - 0.07, hd[2] + 0.055), (hd[0] + 0.16, hd[1] + 0.07, hd[2] + 0.067), (0.20, 0.18, 0.15))
        hl, hr = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); m = (hl + hr) / 2                           # Zeitung: aufgeschlagenes Blatt zwischen den Haenden, zum Leser geneigt
        Z = [m + (0.02, -0.27, -0.10), m + (0.02, 0.27, -0.10), m + (0.14, 0.27, 0.22), m + (0.14, -0.27, 0.22)]; f.quads([Z, Z[::-1]], (0.86, 0.84, 0.76), 0.2)
        for i in range(7):
            for sd in (-1, 1): a = m + (0.016 + 0.12 * (0.12 + i * 0.12) - 0.003, sd * 0.04, -0.10 + 0.32 * (0.12 + i * 0.12)); f.quads([[a, a + (0, sd * 0.19, 0), a + (0.004, sd * 0.19, 0.012), a + (0.004, 0, 0.012)][::(1 if sd > 0 else -1)]], (0.2, 0.2, 0.2))
        self.m_wenzel = (R.mesh(f), I.place(wx, wy, wz, zu)); self.wenzel_az = math.degrees(zu)

    def licht(self, sel=30.0):
        """Samstagabend, 1. August (gegen 19 Uhr Ortszeit): tiefe Sonne im Westnordwesten."""
        import gemein; gemein.licht(self.R, sonne=(280.0, sel)); self.R.lights = []
    def schatten(self):
        self.R.sonne([self.m_stadt, self.m_gel], center=(0, 0, 370), radius=1100.0, soft=1.0)
    def bild(self, cam, fog=None, leute=True):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog)
        R.draw(self.m_gel); R.draw(self.m_stadt); R.draw(self.m_baum); R.draw(self.m_anschlag)
        R.line(self.l_naab, (0.36, 0.52, 0.66), 30.0, 0.9, emis=0.9, meters=True, depth="vorn", vor=0.6)
        if leute:
            for m, M in self.volk: R.draw(m, M)
            R.draw(*self.m_wenzel)
