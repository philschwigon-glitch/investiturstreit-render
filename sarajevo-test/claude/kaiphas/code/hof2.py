"""Gemeinsame Kulisse, zweite Fassung: Tempelberg (tempel2), Stadt und Gelaende (stadt2, berg), Menge, Hofgeschehen, Posten, Kaiphas.
Was im Hof zu sehen ist und woher es stammt (Stellen in quellen/konzept-genauigkeit.md):
  Rauch vom Altar (Morgen-Tamid, Ex 29,38-42) · Priester am Altar, Leviten auf den 15 Stufen (m. Tamid 7; m. Middot 2,5) ·
  Wechslertische (m. Schek. 1,3) und Taubenhaendler mit Kaefigen (Mt 21,12; Joh 2,14) in der Koeniglichen Halle – Ort ANNAHME ·
  Laemmer (Joh 2,14) · Lehrer mit Zuhoerern in der Osthalle (Joh 10,23) · Bettler an den Treppen (Apg 3,2) ·
  Posten der Hilfstruppen auf den Hallendaechern (Bell. 2,224; 5,244) · alle im Bezirk barfuss (m. Ber. 9,5).
Die Verteilung der einzelnen Menschen und Staende ist frei gesetzt (ANNAHME)."""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import antike as A
import lage as L
import berg as B
import tempel2 as T
import stadt2

NOTE = "Reconstruction: Josephus, Mishnah Middot, excavations · terrain: elevation data, valleys deepened · houses, crowd, stalls placed freely"
ROT = (1.0, 0.20, 0.12); BERN = (1.0, 0.62, 0.18)
KAIPHAS = (-136.5, -150.0)        # Standort im Bild (ANNAHME): am Rand des Hofs, vor der Westhalle


def sonne(hoehe_grad=15.0, nord=0.08):
    """Sonne Anfang April kurz nach dem Aufgang ueber dem Oelberg: Azimut ~ 85 Grad (knapp noerdlich von Ost)."""
    ox, oy = L.OST; nx, ny = L.NORD; h = math.radians(hoehe_grad); v = np.array([(ox + nx * nord) * math.cos(h), (oy + ny * nord) * math.cos(h), math.sin(h)]); return tuple(v / np.linalg.norm(v))


TAG = dict(sunDir=sonne(), sunCol=(1.16, 0.92, 0.66), skyCol=(0.52, 0.58, 0.70), gndCol=(0.52, 0.46, 0.38), fogCol=(0.66, 0.70, 0.76), zenith=(0.20, 0.34, 0.60), stars=0.0)
_W4 = (0.0, math.pi / 2, math.pi, -math.pi / 2)


def _vier(fn):
    """Ein Figurennetz in vier Blickrichtungen (Exemplare koennen nicht gedreht werden)."""
    out = []
    for w in _W4: g = Geo(); I.put(g, fn(), 0, 0, 0, w); out.append(g)
    return out


def schaf():
    g = Geo(); w = (0.90, 0.87, 0.80); g.sphere((0, 0, 0.42), 1.0, w, 0.0, 8, 5); d = g.data()
    g = Geo(); I.add(g, d, I.tr(0, 0, 0.42) @ I.sc(0.36, 0.20, 0.20) @ I.tr(0, 0, -0.42)); g.sphere((0.36, 0, 0.50), 0.10, (0.30, 0.26, 0.22), 0.0, 6, 4)
    for sx in (-0.2, 0.2):
        for sy in (-0.09, 0.09): g.box((sx - 0.025, sy - 0.025, 0), (sx + 0.025, sy + 0.025, 0.28), (0.30, 0.26, 0.22))
    return g


def wechslertisch(i=0):
    """Niedriger Tisch mit Muenzstapeln, dahinter ein sitzender Wechsler."""
    g = Geo(); holz = (0.46, 0.33, 0.20); g.box((-0.55, -0.35, 0.62), (0.55, 0.35, 0.68), holz)
    for sx in (-0.48, 0.42):
        for sy in (-0.28, 0.22): g.box((sx, sy, 0), (sx + 0.06, sy + 0.06, 0.62), holz)
    rng = np.random.default_rng(i)
    for k in range(7): x, y = rng.uniform(-0.4, 0.4), rng.uniform(-0.22, 0.22); g.revolve([(0.022, 0.68), (0.022, 0.68 + rng.uniform(0.01, 0.06))], 8, (0.80, 0.80, 0.78), 0.1, (x, y, 0), cap=True)
    g.box((-0.20, 0.50, 0.0), (0.20, 0.82, 0.40), holz); I.put(g, A.pilger(200 + 3 * i, sit=True, seat=0.40, arms=((0.9, 0.7), (0.8, 0.9))), 0.0, 0.62, 0, -math.pi / 2)
    return g


def taubenstand(i=0):
    """Gestapelte Weidenkaefige mit Tauben, Haendler steht dahinter."""
    g = Geo(); korb = (0.60, 0.48, 0.30)
    for (x, y, z) in ((-0.5, 0, 0), (0.1, 0, 0), (0.7, 0, 0), (-0.2, 0, 0.42), (0.4, 0, 0.42), (0.1, 0, 0.84)):
        for a, b in (((x - 0.26, y - 0.22, z), (x + 0.26, y + 0.22, z + 0.03)), ((x - 0.26, y - 0.22, z + 0.37), (x + 0.26, y + 0.22, z + 0.40))): g.box(a, b, korb)
        for u in np.linspace(-0.25, 0.25, 7):
            g.box((x + u - 0.008, y - 0.22, z), (x + u + 0.008, y - 0.205, z + 0.40), korb); g.box((x + u - 0.008, y + 0.205, z), (x + u + 0.008, y + 0.22, z + 0.40), korb)
        g.sphere((x, y, z + 0.13), 0.07, (0.86, 0.86, 0.88), 0.0, 6, 4); g.sphere((x + 0.07, y, z + 0.19), 0.035, (0.86, 0.86, 0.88), 0.0, 5, 3)
    I.put(g, A.pilger(300 + 3 * i, arms=((0.5, 0.6), (0.2, 0.3))), 0.1, 0.75, 0, -math.pi / 2)
    return g


class Hof2:
    def __init__(self, R, menge=26000, seed=7, laeufer=14, kaiphas_posen=10):
        self.R = R; rng = np.random.default_rng(seed); R.env.update(TAG); kx, ky = KAIPHAS
        self.g_nah = R.mesh(B.gelaende(-900, 1100, -1100, 900, 10.0)); self.g_fern = R.mesh(B.gelaende(-4200, 4400, -4200, 4000, 60.0, loch=(-900, 1100, -1100, 900), glatt=2))
        g = B.umfassung(); I.add(g, T.pflaster()); I.add(g, T.hallen()); I.add(g, T.schaechte()); I.add(g, T.suedtreppe()); I.add(g, T.robinson())
        I.add(g, T.bezirk(), T.H_M); sg, self.tafeln = T.schranke(); I.add(g, sg, T.H_M); self.berg = R.mesh(g)
        ag, self.tuerme = T.antonia(); self.antonia = R.mesh(ag); self.saeulen = R.mesh(T.saeule(), T.saeulen()); self.stadt = stadt2.Stadt(R)
        # ---- Menge im Aussenhof: dicht im Sueden (vor der Koeniglichen Halle) und um den inneren Bezirk, lockerer im Norden
        P = []
        while len(P) < menge * 1.25:
            x = rng.uniform(-160, 160, 30000); y = rng.uniform(-250, 250, 30000); lx, ly = T.lokal(x, y)
            w = np.where(y < -40, 1.0, 0.42) * np.where(T.in_halle(x, y), 0.55, 1.0)
            sa, sb, su, sn, sl = T._kante('S'); dS = (x - sa[0]) * sn[0] + (y - sa[1]) * sn[1]
            ok = T.hof_frei(x, y, 0.8) & (rng.random(30000) < w) & ~self._gasse(x, y) & (np.hypot(x - kx, y - ky) > 2.6) & ~((dS > T.KS[3] + 2.0) & (dS < T.KS[3] + 20.0))
            P += list(zip(x[ok], y[ok]))
        P = np.array(P[:int(menge * 1.25)]); keep = np.ones(len(P), bool)
        from scipy.spatial import cKDTree
        for a, b in cKDTree(P).query_pairs(0.66): keep[b] = False
        P = P[keep][:menge]; n = len(P); self.menge_p = P; self.n_menge = n
        art = rng.choice(4, n, p=[0.30, 0.34, 0.27, 0.09]); richt = rng.integers(4, size=n)                       # mann, mantel, frau, kind
        lx, ly = T.lokal(P[:, 0], P[:, 1]); zum = np.where(rng.random(n) < 0.6, np.round((math.atan2(0, 1) + np.arctan2(T.H0[1] - P[:, 1], T.H0[0] - P[:, 0])) / (math.pi / 2)).astype(int) % 4, richt); richt = zum
        tint = np.where((art == 2)[:, None], np.array(A.FRAUENFARBEN)[rng.integers(len(A.FRAUENFARBEN), size=n)], np.array(A.NATUR)[rng.integers(len(A.NATUR), size=n)]) * rng.uniform(0.88, 1.05, (n, 1))
        gr = np.where(art == 3, rng.uniform(0.62, 0.80, n), np.where(art == 2, rng.uniform(0.88, 0.96, n), rng.uniform(0.94, 1.04, n)))
        inst = np.concatenate([P, np.zeros((n, 1)), gr[:, None], tint], 1).astype(np.float32)
        namen = ("mann", "mantel", "frau", "mann"); self.menge = []
        for a_ in range(4):
            for r_, w_ in enumerate(_W4):
                m = (art == a_) & (richt == r_)
                if m.any(): g = Geo(); I.put(g, A.masse(namen[a_]), 0, 0, 0, w_); self.menge.append(R.mesh(g, inst[m]))
        # ---- Pilger auf der Suedtreppe (steigen zum Doppeltor)
        a, b, u, nrm, lg = T._kante("S"); s0, w = T.TUNNEL[0][0], 64.0; ii = []
        for k in range(520):
            s = s0 + rng.uniform(-w / 2 + 1, w / 2 - 1); i = int(rng.integers(0, 30)); d = -(i + 0.5) * 0.62; p = a + u * s + nrm * d
            ii.append((p[0], p[1], -12.4 - i * 0.21, rng.uniform(0.9, 1.03), *(np.array(A.NATUR[int(rng.integers(len(A.NATUR)))]) * rng.uniform(0.9, 1.05))))
        g = Geo(); I.put(g, A.masse("mantel"), 0, 0, 0, math.pi / 2); self.treppe = R.mesh(g, np.array(ii, np.float32))
        # ---- Staende in und vor der Koeniglichen Halle (Ort ANNAHME): Wechsler, Tauben; Laemmer in Huerden
        fest = Geo(); self.staende = []
        for k in range(26):
            s = 30.0 + k * 8.6 + rng.uniform(-1, 1); d = T.KS[3] + 4.5 + (k % 2) * 3.5; p = a + u * s + nrm * d
            if T.im_schacht(p[0], p[1], 3.0): continue
            I.put(fest, wechslertisch(k) if k % 3 else taubenstand(k), p[0], p[1], 0, math.pi * (k % 2)); self.staende.append((p[0], p[1], "tisch" if k % 3 else "tauben"))
        sch = []
        for (s_, d_) in ((48.0, T.KS[3] + 16.0), (150.0, T.KS[3] + 16.0), (232.0, T.KS[3] + 15.0)):
            c = a + u * s_ + nrm * d_
            for (p0, p1) in (((-4, -2.5), (4, -2.4)), ((-4, 2.4), (4, 2.5)), ((-4, -2.5), (-3.9, 2.5)), ((3.9, -2.5), (4, 2.5))): fest.box((c[0] + p0[0], c[1] + p0[1], 0.0), (c[0] + p1[0], c[1] + p1[1], 0.75), (0.48, 0.36, 0.22))
            for k in range(14): sch.append((c[0] + rng.uniform(-3.4, 3.4), c[1] + rng.uniform(-2.0, 2.0), 0, rng.uniform(0.75, 1.0), 1, 1, 1))
        self.schafe = R.mesh(schaf(), np.array(sch, np.float32)); self.huerden = [tuple(a + u * s_ + nrm * d_) for s_, d_ in ((48.0, T.KS[3] + 16.0),)]
        # ---- Lehrer mit Zuhoerern in der Osthalle (Halle Salomos)
        ao, bo, uo, no_, lgo = T._kante("O"); c = ao + uo * (lgo * 0.42) + no_ * (T.HT * 0.55); self.lehrer_p = (c[0], c[1])
        I.put(fest, A.pilger(77, sit=True, seat=0.45, arms=((1.0, 0.5), (0.4, 0.6))), c[0], c[1], 0, math.atan2(no_[1], no_[0])); fest.box((c[0] - 0.25, c[1] - 0.25, 0), (c[0] + 0.25, c[1] + 0.25, 0.45), (0.80, 0.77, 0.70))
        for k in range(16):
            ang = -1.2 + 2.4 * (k % 8) / 7; r = 2.4 + 1.1 * (k // 8); wx = math.atan2(no_[1], no_[0]) + ang; p = (c[0] + r * math.cos(wx), c[1] + r * math.sin(wx))
            I.put(fest, A.pilger(80 + k, sit=(k < 8), seat=0.12 if k < 8 else 0.46, nod=-0.1), p[0], p[1], 0, wx + math.pi)
        # ---- Bettler an den Treppenausgaengen
        for j, (s_, w_) in enumerate(T.TUNNEL):
            p = a + u * (s_ + w_ / 2 + 1.6) + nrm * (T.T_D1 + 1.5); I.put(fest, A.pilger(120 + j, sit=True, seat=0.10, arms=((1.2, 0.3), (0.2, 0.4)), nod=0.2), p[0], p[1], 0, math.pi / 2)
        # ---- innerer Bezirk: Priester am Altar und auf der Rampe, Leviten auf den halbrunden Stufen, zwei Trompeter, Torwachen
        def li(x, y, z, w, f): px, py, _ = T.rahmen(x, y); I.put(fest, f, px, py, z, w + T.PHI)
        ax = T.ALTAR_X
        for k in range(5): li(ax - 5 + k * 2.4, 4.6 * (-1) ** k, T.Z_PRI + 9 * T.E + 0.12, math.pi if k % 2 else 0.0, A.priester(arms=((0.9, 0.5), (0.9, 0.5))))
        for k in range(3): li(ax, -16 * T.E - 26 * T.E + k * 9 * T.E, T.Z_PRI + 9 * T.E * (k * 9 / 32 + 6 / 32), math.pi / 2, A.priester(walk=k / 3))
        for k in range(8): li(ax + 14 + rng.uniform(-3, 3), rng.uniform(-22, 22), T.Z_PRI, rng.uniform(0, 6.28), A.priester())
        for k in range(12): li(T.AZ_O + 1.2 + 5.2 + 0.62 * (k % 3) * 2, -5.5 + k * 1.0, T.Z_FRAU + (T.Z_ISR - T.Z_FRAU) * (15 - 9 - (k % 3) * 2) / 15, 0.0, A.priester(levit=True, arms=((0.7, 0.9), (0.7, 0.9))))
        for sy in (-1, 1): li(T.AZ_O - 2.0, sy * 6.0, T.Z_ISR, 0.0, A.priester(arms=((1.5, 1.9), (0.2, 0.3))))        # Trompeter am Nikanortor (m. Tamid 7,3)
        for sy in (-1, 1): li(T.FR_O + 3.0, sy * 4.6, T.Z_HEL, 0.0, A.priester(levit=True))                           # Leviten als Torwachen (m. Middot 1,1)
        fi = []
        for k in range(900):                                                                                         # Volk im Frauenhof und im Hof Israels
            x = rng.uniform(T.AZ_O + 14, T.FR_O - 1.5); y = rng.uniform(-T.BR + 1.5, T.BR - 1.5)
            if (abs(x - T.AZ_O) < 21.5 or abs(x - T.FR_O) < 21.5) and abs(abs(y) - T.BR) < 21.5: continue
            px, py, _ = T.rahmen(x, y); fi.append((px, py, T.Z_FRAU, rng.uniform(0.9, 1.02), *(np.array(A.NATUR[int(rng.integers(len(A.NATUR)))]) * rng.uniform(0.9, 1.05))))
        g = Geo(); I.put(g, A.masse("mantel"), 0, 0, 0, math.pi + T.PHI); self.innen_volk = R.mesh(g, np.array(fi, np.float32))
        self.fest = R.mesh(fest)
        # ---- Posten auf den Daechern
        self.posten = []; PP = T.dachposten(); self.posten_p = PP
        for w_ in sorted(set(round(p[3], 3) for p in PP)):
            g = Geo(); I.put(g, A.soldat(), 0, 0, 0, w_); self.posten.append(R.mesh(g, np.array([(x, y, z, 1.0, 1, 1, 1) for x, y, z, w2 in PP if round(w2, 3) == w_], np.float32)))
        # ---- Kaiphas: steht am Rand, Blick in den Hof; "blick" 0..1 hebt den Kopf zu den Daechern
        self.k_ang = 0.35; self.kaiphas = []
        for i in range(kaiphas_posen):
            v = i / (kaiphas_posen - 1); g = Geo(); f = A.kaiphas(nod=0.08 - 0.60 * v, turn=0.10 + 0.30 * v, lean=-0.03 * v, arms=((0.10, 0.25), (0.35, 1.1)))
            I.put(g, f, kx, ky, 0, self.k_ang); self.kaiphas.append(R.mesh(g))
            if i == 0: self.k_kopf = (I.place(kx, ky, 0, self.k_ang) @ np.append(f.teile["kopf"], 1.0))[:3]
        # ---- Gehende in der Gasse vor der Westhalle und quer durch den Suedhof (echter Gehzyklus)
        self.typen = [[R.mesh(A.pilger(40 + i, kind=(i == 5), walk=k / 12)) for k in range(12)] for i in range(6)]; self.laeufer = []
        for j in range(laeufer):
            r2 = np.random.default_rng(100 + j); nord = j % 2 == 0
            self.laeufer.append(dict(typ=j % 6, x=-134.0 + 1.5 * (j % 3) + r2.uniform(-0.3, 0.3), y0=r2.uniform(-190, 60), v=r2.uniform(0.9, 1.25) * (0.8 if j % 6 == 5 else 1.0), dir=1 if nord else -1))
        self.LY0, self.LY1 = -196.0, 70.0
        # ---- Rauch vom Altar: aufsteigende, groesser und duenner werdende Ballen
        self.rauch = R.mesh(Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.58), 0.0, 10, 7)); self.altar = T.rahmen(T.ALTAR_X, 0.0, T.Z_PRI + 9 * T.E)
        # ---- Sonnenschatten: Bauten, Saeulen, Menge, Staende (alles Stehende); einmal
        R.sonne([self.berg, self.antonia, self.saeulen, self.fest, self.innen_volk, self.treppe] + self.menge + self.posten + self.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=1.4)

    @staticmethod
    def _gasse(x, y):
        return (x > -137.5) & (x < -129.5) & (y > -200) & (y < 74)

    def draw(self, cam, t, blick=0.0, glut_kaiphas=0.0, glut_posten=0.0, glut_antonia=0.0, antonia_alpha=1.0):
        R = self.R; R.draw(self.g_fern); R.draw(self.g_nah); self.stadt.draw(); R.draw(self.berg); R.draw(self.saeulen)
        R.draw(self.antonia, glow=tuple(c * 0.5 * glut_antonia for c in ROT))
        hide = R.hide; R.draw(self.fest); R.draw(self.schafe); R.draw(self.innen_volk); R.draw(self.treppe)
        for m in self.menge: R.draw(m)
        R.hide = 0.0
        gp = tuple(c * 0.9 * glut_posten for c in ROT)
        for m in self.posten: R.draw(m, glow=gp, tint=(*ROT, 0.35 * glut_posten))
        k = min(len(self.kaiphas) - 1, max(0, int(round(blick * (len(self.kaiphas) - 1))))); R.draw(self.kaiphas[k], glow=tuple(c * 0.55 * glut_kaiphas for c in BERN))
        for Lf in self.laeufer:
            span = self.LY1 - self.LY0; y = self.LY0 + ((Lf["y0"] - self.LY0 + Lf["dir"] * Lf["v"] * t) % span); ph = (t * Lf["v"] / 1.36 + Lf["y0"]) % 1.0
            R.draw(self.typen[Lf["typ"]][int(ph * 12) % 12], I.place(Lf["x"], y, 0, math.pi / 2 * Lf["dir"]))
        ax, ay, az = self.altar                                                                                     # Rauch zuletzt (durchscheinend)
        for i in range(34):
            u = ((t * 0.045 + i / 34.0) % 1.0); z = az + 0.5 + 150.0 * u ** 1.15; dr = 22.0 * u ** 1.6; r = 1.6 + 13.0 * u
            x = ax - dr * L.OST[0] * 0.0 + dr * 0.55 + 2.2 * math.sin(i * 2.4 + t * 0.21) * u * 4; y = ay + dr * 0.20 + 2.0 * math.cos(i * 1.7 + t * 0.17) * u * 4
            R.draw(self.rauch, I.tr(x, y, z) @ I.sc(r, r, r * 0.85), alpha=0.30 * (1 - u) ** 1.4 * min(1.0, u * 8), depth_write=False)
        R.hide = hide


def cam_von(eye, ziel, fov=38.0):
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; lg = float(np.linalg.norm(d))
    return Cam(z, lg, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / lg)), fov)


if __name__ == "__main__":
    class S:
        name, out, DUR = "t-hof2", "t-hof2.mp4", 10.0
        def __init__(self): self.R = Renderer(); self.h = Hof2(self.R); print("Menge:", self.h.n_menge)
        def frame(self, t):
            R, h = self.R, self.h; kx, ky = KAIPHAS; hx, hy, hz = h.altar; a, b, u, n, lg = T._kante("S"); st = h.staende[4]
            cams = [cam_von((520, -640, 330), (0, -40, 10)), cam_von((60, -200, 4.5), (hx - 40, hy, 30), 50), cam_von((kx + 7.5, ky - 3.0, 1.7), (kx, ky, 1.25), 36),
                    cam_von((st[0] + 4.5, st[1] + 7.0, 1.9), (st[0], st[1], 0.8), 45), cam_von((hx + 100, hy - 10, 30), (hx - 10, hy, 16), 30), cam_von((-70, -330, -6), (-66, -248, -8), 55),
                    cam_von((-150.5, -120, T.DACH + 2.0), (-148, -150, T.DACH + 0.6), 45), cam_von((h.lehrer_p[0] - 9, h.lehrer_p[1] - 6, 2.0), (h.lehrer_p[0], h.lehrer_p[1], 0.9), 45),
                    cam_von((900, 100, 105), (0, 0, 25), 34), cam_von((-120, -175, 1.65), (-150, -120, T.DACH), 50)]
            cam = cams[int(t) % len(cams)]; R.lights = []; R.begin(cam, fog=0.9 / 9000.0); h.draw(cam, t * 3.1); return R.end(None, bloom=0.35)
    run(S())
