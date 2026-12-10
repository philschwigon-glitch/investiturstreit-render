"""k13 – Freitag frueh: vom Haus des Hohepriesters zum Praetorium (16:11,0–17:28,4). Die Nacht ist fuer Kaiphas noch nicht gewonnen: nur der
Praefekt darf hinrichten (Joh 18,31; Josephus, Bell. 2.117). Die Anklage, die Rom versteht: "Messias" = Koenig = Aufruehrer. Sechs Uhr, die Sonne
geht ueber dem Oelberg auf; der Zug fuehrt den Gefangenen durch die Oberstadt nach Norden zum Palast des Herodes am Westrand der Stadt (nicht zur
Antonia, wo der Kreuzweg heute beginnt). Am Tor bleiben die Priester draussen (Joh 18,28: Reinheit vor dem Fest), nur der Gefangene wird
hineingefuehrt, Pilatus kommt heraus (Joh 18,29) und geht zwischen beiden hin und her.
ANFANG: exakt K_12_13 = (-420, -480, 70, 900, 250, 40, 36) im Morgengrauen (Sonne 5 Grad unter dem Horizont), keine Blende.
ENDE:   K_13_14 (siehe _kamera; Blick von Ost-Suedost auf Terrasse und Platz, frueher Morgen): Pilatus oben an der Bruestung, die Priester unten
        auf dem Platz, der Gefangene IM Palast (blaue Marke hinter dem Tor) – so sagt es der Text ("inside the palace: the accused").
ANNAHMEN (im Bild als "assumed" gekennzeichnet, wo es darauf ankommt):
  - Weg des Zugs nicht ueberliefert; im Modell zwischen den Haeusern gesucht (keine Figur geht durch ein Haus). Der Sprecher nennt 500 m;
    die Laenge im Modell steht im Protokoll (print) und im Bericht.
  - Lage des Hauses des Kaiphas (stadt.KAIPHAS) und Form von Platz, Terrasse, Treppen, Tor des Palasts (stadt.palast) angenommen;
    Praetorium = Palast des Herodes ist die heute ueberwiegende Ansicht (Fundamente: Zitadelle/Kishle/Armenischer Garten), nicht gesichert.
  - Zahl und Tracht der Priester und Wachen, der Richterstuhl (bema, Joh 19,13) auf der Terrasse, die Uebergabe an roemische Soldaten am Fuss
    der Treppe: frei gestaltet. Dass Pilatus mehrmals hinein- und herausgeht, steht in Joh 18,29.33.38; 19,4.9.13.
python3 code/k13_pilatus_weg.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import heapq, math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import Rahmen
import innen
import k_gemein as KG

A0, A1 = 971.0, 1048.4       # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "the last blue dot …" 971,1 – "… between the two." 1048,0
BERN = (1.0, 0.72, 0.27); GRUEN = (70, 190, 120)
SONNE_AZ = 97.0
def sonne_el(ta): return float(np.interp(ta, [971.0, 988.0, 995.0, 1000.0, 1012.0, 1048.4], [-5.0, -3.2, -0.6, 2.6, 8.0, 15.0]))
T_LOS = 999.2                # "they lead him out of the high priest's house"
T_FUSS, T_TOR = 1030.4, 1039.6       # der Gefangene am Fuss der Treppe / im Tor
PX_KEYS = [(1030.0, -613.4), (1034.1, -613.4), (1038.9, -604.35), (1042.4, -604.35), (1045.0, -609.4), (1045.3, -609.4), (1048.0, -604.35), (1060.0, -604.35)]   # Pilatus: x auf der Terrasse


def glatt_s(keys, ta, b=0.7):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def _laenge(P): P = np.asarray(P, float); return float(np.sum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1)))


def soldat(walk=None):
    """Wie KG.soldat_figur (rote Tunika, Kettenhemd, Helm, Schild, Lanze), aber auch im Gehen (walk = Phase 0..1)."""
    rot = (0.72, 0.12, 0.09); sx, sy = 0.24, -0.27
    g = innen.figur(h=1.74, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), walk=walk,
                    reach=((0.17, 0.30, 1.06), (sx - 0.045, sy, 1.12)))
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))
    hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.56), 0.0, 18, 10), innen.tr(hd[0] - hr * 0.08, hd[1], hd[2] + hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.58, 0.16, 0.10), 0.0, 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.70, 0.62, 0.36), 0.0, 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))
    innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)
    return g

def pilatus(walk=None, **kw):
    """Pilatus (Ritterstand) wie in k02: weisse Tunika mit zwei schmalen Purpurstreifen (angustus clavus), roter Mantel ueber der linken Schulter;
    bartlos, kurzes Haar."""
    weiss = (0.94, 0.93, 0.88); purpur = (0.45, 0.10, 0.38); mantel = (0.56, 0.13, 0.10); orig = innen.figur
    def fig(**k2):
        g = orig(**k2); s_ = k2.get("h", 1.75) / 1.75
        for k in (-1, 1):
            P = [(g.T @ np.array([x_ * s_, k * y_ * s_, z_ * s_, 1.0]))[:3] for (x_, y_, z_) in ((0.118, 0.060, 0.55), (0.142, 0.068, 0.40), (0.148, 0.074, 0.22), (0.150, 0.078, 0.10))]
            for a_, b_ in zip(P, P[1:]): innen.limb(g, a_, b_, 0.014, 0.014, purpur, 6)
        return g
    innen.figur = fig
    try:
        if walk is None: kw.setdefault("arms", ((0.05, 0.3), (0.05, 0.3)))
        f = KG.gewandfigur(1.76, weiss, bart=None, haar=(0.26, 0.21, 0.16), saum=purpur, ueberwurf=mantel, walk=walk, sandalen=(0.34, 0.22, 0.14), **kw)
    finally: innen.figur = orig
    return f

def gefangener(walk=None):
    """Jesus, die Haende vorn gebunden (wie in k11)."""
    j = KG.jesus_figur(walk=walk, reach=((0.235, 0.050, 0.90), (0.235, -0.050, 0.90)), nod=0.08); seil = (0.72, 0.60, 0.38)
    for dx in (-0.028, 0.0, 0.028): innen.limb(j, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, seil, 12)
    innen.limb(j, (0.25, 0.0, 0.95), (0.25, 0.0, 0.855), 0.022, 0.022, seil, 8); return j

def wache(walk=None, **kw):
    return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=walk, sandalen=(0.30, 0.2, 0.13), **kw)

PRIESTER = [dict(kleid=(0.90, 0.88, 0.80), kopf=(0.93, 0.91, 0.85), kopfart="turban", bart=(0.62, 0.60, 0.58), ueberwurf=(0.30, 0.34, 0.48)),
            dict(kleid=(0.82, 0.78, 0.66), kopf=(0.40, 0.30, 0.42), bart=(0.24, 0.20, 0.16), ueberwurf=(0.56, 0.30, 0.24)),
            dict(kleid=(0.93, 0.92, 0.86), kopf=(0.86, 0.84, 0.78), kopfart="tuch", bart=(0.72, 0.70, 0.66), mantel=(0.36, 0.30, 0.22))]
def priester(i, walk=None, **kw):
    a = dict(PRIESTER[i]); kl = a.pop("kleid"); a.update(kw); return KG.gewandfigur(1.68 + 0.03 * i, kl, walk=walk, sandalen=(0.30, 0.2, 0.13), **a)


class Szene:
    name = "k13"; DUR = A1 - A0; out = "k13_pilatus_weg.mp4"

    def __init__(self):
        hs = stadt.haeuser
        def haeuser_merken(g, G): hs(g, G); self._ghaus = g
        stadt.haeuser = haeuser_merken
        try: self.W = Wt = KG.Welt()
        finally: stadt.haeuser = hs
        self.R = R = Wt.R; self.S = Wt.S; self.G = G = Wt.G
        self.Rk = Rahmen(stadt.KAIPHAS, stadt.KAIPHAS_DREH); self.zk = float(G.h(*stadt.KAIPHAS)) + 0.3
        self.zp = zp = float(G.zplatz); self.zt = zp + 3.2; self.x1 = stadt.PALAST[2]; self.yT = stadt.PALAST_TERRASSE[1]
        self._route(); self._ensemble(); self._kulisse(); self._kamera()
        self.p_m = KG.Punkte(Wt, 24); self.p_b = KG.Punkte(Wt, 2)

    # -------------------------------------------------------------------------------------------- Boden
    def boden(self, x, y):
        """Hoehe, auf der eine Figur steht: Gelaende, Platz, Treppe (Suedseite), Terrasse."""
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; x1 = self.x1; yT = self.yT; zp, zt = self.zp, self.zt
        if x < x1 - 0.3: return zt + 0.04
        if x <= x1 + 9.0 and abs(y - yT) <= 13.0: return zt + 0.04
        if x <= x1 + 4.5:
            for sg in (-1, 1):
                d = sg * (y - yT) - 13.0
                if 0.0 < d <= 5.6: return zt - 0.4 * (int(d / 0.8) + 1)
        if a_ - 2 <= x <= c_ and b_ <= y <= d_: return zp + 0.03
        z = float(self.G.h(x, y)) + 0.05
        if x < c_ + 3.0 and b_ <= y <= d_: u = (x - c_) / 3.0; return zp + 0.03 + (z - zp - 0.03) * u
        kx, ky = (x - stadt.KAIPHAS[0]) * self.Rk.c + (y - stadt.KAIPHAS[1]) * self.Rk.s, -(x - stadt.KAIPHAS[0]) * self.Rk.s + (y - stadt.KAIPHAS[1]) * self.Rk.c
        if kx < 29.0 and abs(ky) < 20: return self.zk
        if kx < 33.8 and abs(ky) < 20: return max(z, self.zk - (kx - 29.0) / 4.8 * 1.6)
        return z

    # -------------------------------------------------------------------------------------------- der Weg zwischen den Haeusern (ANNAHME)
    def _route(self):
        G = self.G; Rk = self.Rk; D = self._ghaus.data(); T = D[:, :3].reshape(-1, 3, 3).astype(float); N = D[::3, 3:6]
        X0, X1, Y0, Y1, d = -700.0, -440.0, -670.0, -250.0, 1.0; nx, ny = int((X1 - X0) / d), int((Y1 - Y0) / d); occ = np.zeros((ny, nx), bool)
        c = T.mean(1); k = (N[:, 2] > 0.5) & (c[:, 0] > X0 - 5) & (c[:, 0] < X1 + 5) & (c[:, 1] > Y0 - 5) & (c[:, 1] < Y1 + 5); T = T[k]; c = c[k]
        k = c[:, 2] > G.h(c[:, 0], c[:, 1]) + 1.2; T = T[k]                                  # Daecher, Mauerkronen, Treppen, Baumkronen = belegt
        e = np.maximum(np.linalg.norm(T[:, 0] - T[:, 1], axis=1), np.maximum(np.linalg.norm(T[:, 1] - T[:, 2], axis=1), np.linalg.norm(T[:, 2] - T[:, 0], axis=1)))
        for n in (2, 4, 8, 16, 32, 64):
            m = (e <= 0.7 * n) & (e > 0.7 * n / 2 if n > 2 else True); Tm = T[m]
            if not len(Tm): continue
            for i in range(n + 1):
                for j in range(n + 1 - i):
                    u, v = i / n, j / n; p = Tm[:, 0] * (1 - u - v) + Tm[:, 1] * u + Tm[:, 2] * v
                    ix = ((p[:, 0] - X0) / d).astype(int); iy = ((p[:, 1] - Y0) / d).astype(int); ok = (ix >= 0) & (ix < nx) & (iy >= 0) & (iy < ny); occ[iy[ok], ix[ok]] = True
        XX, YY = np.meshgrid(X0 + (np.arange(nx) + 0.5) * d, Y0 + (np.arange(ny) + 0.5) * d)
        kx = (XX - stadt.KAIPHAS[0]) * Rk.c + (YY - stadt.KAIPHAS[1]) * Rk.s; ky = -(XX - stadt.KAIPHAS[0]) * Rk.s + (YY - stadt.KAIPHAS[1]) * Rk.c
        occ |= (np.abs(kx) < 25.5) & (np.abs(ky) < 23.0); occ |= XX < self.x1 + 0.5                       # Haus des Kaiphas, Palast
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; occ |= (XX < c_) & ((YY < b_) | (YY > d_)) & (XX > a_ - 3) & (np.abs(YY - (b_ + d_) / 2) < (d_ - b_) / 2 + 2)
        def dil(o): q = o.copy(); q[1:] |= o[:-1]; q[:-1] |= o[1:]; q[:, 1:] |= o[:, :-1]; q[:, :-1] |= o[:, 1:]; return q
        o1 = dil(occ); dist = np.full(occ.shape, 5.0); o = o1.copy()
        for r_ in range(1, 5): dist[o & (dist > r_ - 0.5)] = np.minimum(dist[o & (dist > r_ - 0.5)], r_ - 1.0); o = dil(o)
        dist[o1] = 0.0
        start = Rk.P(31.0, 0.0); ziel = (c_ + 4.0, self.yT)
        def zelle(p): return (int((p[1] - Y0) / d), int((p[0] - X0) / d))
        s, z = zelle(start), zelle(ziel)
        for (iy, ix) in (s, z): o1[max(0, iy - 3):iy + 4, max(0, ix - 3):ix + 4] = False; dist[max(0, iy - 3):iy + 4, max(0, ix - 3):ix + 4] = np.maximum(dist[max(0, iy - 3):iy + 4, max(0, ix - 3):ix + 4], 2.0)
        if os.environ.get("K13_DBG"): Image.fromarray((np.stack([occ, o1, np.zeros_like(occ)], 2)[::-1] * 255).astype(np.uint8)).resize((nx * 3, ny * 3), Image.NEAREST).save(os.environ["K13_DBG"]); print("k13 dbg", occ.mean(), o1.mean(), s, z, flush=True)
        kost = 1.0 + 2.4 / (dist + 0.6); best = {s: 0.0}; vor = {}; H = [(0.0, s)]; nb = [(-1, 0, 1.0), (1, 0, 1.0), (0, -1, 1.0), (0, 1, 1.0), (-1, -1, 1.414), (-1, 1, 1.414), (1, -1, 1.414), (1, 1, 1.414)]
        while H:
            f, p = heapq.heappop(H)
            if p == z: break
            gp = best[p]
            if f > gp + math.hypot(p[0] - z[0], p[1] - z[1]) + 1e-6: continue
            for dy, dx, w in nb:
                q = (p[0] + dy, p[1] + dx)
                if not (0 <= q[0] < ny and 0 <= q[1] < nx) or o1[q]: continue
                if dy and dx and (o1[p[0] + dy, p[1]] or o1[p[0], p[1] + dx]): continue
                gq = gp + w * kost[q]
                if gq < best.get(q, 1e18): best[q] = gq; vor[q] = p; heapq.heappush(H, (gq + math.hypot(q[0] - z[0], q[1] - z[1]), q))
        assert z in vor, "k13: kein Weg zwischen den Haeusern gefunden"
        L = [z]
        while L[-1] != s: L.append(vor[L[-1]])
        P = np.array([(X0 + (ix + 0.5) * d, Y0 + (iy + 0.5) * d) for iy, ix in L[::-1]])
        for _ in range(3): P[1:-1] = (P[:-2] + 2 * P[1:-1] + P[2:]) / 4.0                      # Treppchen des Rasters glaetten (bleibt in der Gassenmitte)
        hof = [tuple(Rk.P(9.0, 0.0)), tuple(Rk.P(16.0, 0.0)), tuple(stadt.KAIPHAS_TOR[:2]), tuple(Rk.P(27.5, 0.0))]
        self.pE = (c_ - 2.0, self.yT); self.pB = (c_ - 14.0, self.yT)                          # Eintritt auf den Platz; hier trennen sich die Wege
        R_ = np.concatenate([np.array(hof), P, np.array([self.pE, self.pB])]); self.route, _ = KG.weg(R_, 1.0); self.LB = _laenge(self.route)
        self.L_tor = _laenge(np.array(hof[:3])); print("k13 Weg: Tor des Kaiphas bis Platzmitte %.0f m (Sprecher: 500 m)" % (self.LB - self.L_tor + 8.0), flush=True)
        z3 = np.array([self.boden(x, y) for x, y in self.route]); self.route3 = np.concatenate([self.route, z3[:, None]], 1); self.l_weg = self.R.lines(self.route3 + np.array([0, 0, 1.2]))

    # -------------------------------------------------------------------------------------------- wer geht wohin
    def _ensemble(self):
        Wt = self.W; R = self.R; x1 = self.x1; yT = self.yT
        self.XL = x1 + 13.0                                                         # die Linie, die die Priester nicht ueberschreiten (vor Terrasse und Treppen)
        yS = yT - 13.0 - 5.6                                                        # Fuss der Suedtreppe
        self.yL0, self.yL1 = yS - 2.0, yT + 13.0 + 5.6 + 2.0
        xw = x1 + 1.55                                                              # Gang auf der Terrasse zwischen Mauer und Saeulen
        tail = [(self.XL + 4.0, yS + 3.0), (x1 + 7.5, yS - 3.6), (x1 + 2.3, yS - 3.4), (x1 + 2.0, yS), (x1 + 2.0, yT - 13.0), (xw, yT - 10.5), (xw, yT - 1.6), (x1 + 0.4, yT), (x1 - 2.6, yT)]
        tail = np.concatenate([KG.glatt(np.array([self.pB] + tail[:3]), 2), np.array(tail[3:5]), KG.glatt(np.array(tail[4:]), 2)[1:]])
        self.jp = np.concatenate([self.route[:-1], KG.weg(tail, 0.5)[0]]); jl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.jp, axis=0), axis=1))])
        def s_bei(p): k = np.where(jl > self.LB - 1)[0]; return float(jl[k[int(np.argmin(np.hypot(self.jp[k, 0] - p[0], self.jp[k, 1] - p[1])))]])
        self.sF = s_bei((x1 + 2.0, yS)); self.sO = s_bei((x1 + 2.0, yT - 13.0)); self.sG = s_bei((x1 + 0.2, yT)); self.sEnd = float(jl[-1]); self.sLin = self.sF - 3.3
        v = 2.3; self.skeys = [(T_LOS - 30.0, 0.0), (T_LOS, 0.0), (1013.0, self.sF - 25.0 - 6.5 * v * 1.0), (1019.5, self.sF - 25.0), (T_FUSS, self.sF), (T_TOR, self.sG), (T_TOR + 1.4, self.sEnd), (1070.0, self.sEnd)]
        # Geher
        G_ = lambda fn, steh=None: KG.Geher(Wt, fn, n=12, schritt=1.4, steh=steh)
        self.g_jesus = G_(gefangener, gefangener(None)); self.g_wache = G_(wache, wache(None, arms=((0.05, 0.3), (0.05, 0.3))))
        self.g_kai = G_(lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), KG.kaiphas_figur(nod=-0.10)); self.g_rom = G_(soldat, soldat(None)); self.g_pil = G_(pilatus, pilatus(None))
        self.g_pr = [G_(lambda ph, i=i: priester(i, ph), priester(i, None, arms=((0.05, 0.3), (0.05, 0.3)), nod=-0.04 * i)) for i in range(3)]
        self.m_pil_zeig = R.mesh(pilatus(None, arms=((0.05, 0.3), (0.95, 0.35)), nod=0.10))
        # die Priester: Platz in der Gruppe vor der Linie (Blick zur Terrasse), Abstand hinter der Spitze, Art
        r = np.random.default_rng(13); xk = self.XL + 3.6; self.kspot = (xk, yT - 0.5)
        spots = [(xk, yT - 0.5, 5.0, "k"), (xk + 1.5, yT + 2.3, 6.2, 0), (xk + 1.3, yT - 3.2, 6.6, 1), (xk + 3.4, yT + 0.6, 8.0, 2), (xk + 3.1, yT + 4.6, 9.0, 1), (xk + 3.3, yT - 5.4, 9.4, 0),
                 (xk + 5.4, yT - 2.2, 10.8, 2), (xk + 5.6, yT + 2.8, 11.6, 0), (xk + 7.4, yT - 5.0, 13.4, 1), (xk + 8.0, yT + 5.6, 15.0, "w"), (xk + 8.4, yT - 8.6, 15.4, "w")]
        self.priester = []
        for (x, y, off, art) in spots:
            P = np.concatenate([self.route, KG.weg(np.array([self.pB, (x, y)]), 0.5)[0][1:]]); g = self.g_kai if art == "k" else self.g_wache if art == "w" else self.g_pr[art]
            self.priester.append((g, P, _laenge(P), off, r.uniform(-0.55, 0.55), art))

    def s_von(self, ta): return glatt_s(self.skeys, ta, 0.5)

    def _auf(self, P, s, lat=0.0, lat_aus=None):
        q, w = KG.auf_weg(P, s)
        if lat_aus is not None: lat = lat * (1.0 - ramp(s, lat_aus - 6.0, lat_aus))
        x, y = q[0] - math.sin(w) * lat, q[1] + math.cos(w) * lat; return x, y, self.boden(x, y), w

    def leute(self, ta):
        """Alle Bewegten dieses Bildes: Liste (name, Geher, x, y, z, ang, strecke, steht, farbe_marke)."""
        s = self.s_von(ta); out = []; dunkel = (0.50, 0.46, 0.56)
        if ta < T_TOR + 1.2:                                                         # der Gefangene (bis er im Tor verschwindet)
            x, y, z, w = self._auf(self.jp, s); out.append(("jesus", self.g_jesus, x, y, z, w, s, s <= 0.01, KG.BLAU))
        for k, sg in enumerate((1.0, -1.0)):                                         # zwei Tempelwachen neben ihm; sie bleiben vor der Linie
            sw = min(s + 0.2, self.sLin - 1.6 * k); x, y, z, w = self._auf(self.jp, sw, 0.8 * sg, None if s < self.sLin - 8 else None)
            out.append((f"wache{k}", self.g_wache, x, y, z, w, sw, s + 0.2 >= self.sLin - 1.6 * k or s <= 0.01, dunkel))
        for k in range(2):                                                           # zwei Soldaten uebernehmen ihn am Fuss der Treppe: einer vor, einer hinter ihm
            if ta >= T_TOR + 1.6 + 0.6 * k: continue
            if k == 0: sr = max(self.sF + 0.9, s + 1.25); lat = -1.25 * (1.0 - ramp(sr, self.sF + 0.9, self.sF + 2.6))
            else: sr = max(self.sF - 0.5, s - 1.25); lat = 1.35 * (1.0 - ramp(sr, self.sF - 0.5, self.sF + 1.2))
            steht = (sr <= self.sF + 0.9 + 1e-3) if k == 0 else (sr <= self.sF - 0.5 + 1e-3); x, y, z, w = self._auf(self.jp, min(sr, self.sEnd), lat)
            if steht: w = w + math.pi * (1.0 - ramp(s, self.sF - 9.0, self.sF - 2.0)) * (1 if k == 0 else -1)      # sie schauen ihm entgegen
            out.append((f"rom{k}", self.g_rom, x, y, z, w, sr, steht, (0.85, 0.16, 0.10)))
        for i, (g, P, L, off, lat, art) in enumerate(self.priester):
            si = float(np.clip(s - off, 0.0, L)); x, y, z, w = self._auf(P, si, lat, L); steht = si >= L - 0.02 or si <= 0.01
            if si > L - 2.5: w = w + ((math.pi - w + math.pi) % (2 * math.pi) - math.pi) * ease(ramp(si, L - 2.5, L - 0.05))          # am Ende: Blick zur Terrasse (Westen)
            out.append((f"pr{i}", g, x, y, z, w, si, steht, dunkel if art != "k" else (0.95, 0.90, 0.78)))
        return out

    def pil(self, ta):
        """Pilatus: (x, y, z, ang, strecke, steht, sichtbar, zeigt)."""
        x = glatt_s(PX_KEYS, ta, 0.30); v = glatt_s(PX_KEYS, ta + 0.1, 0.30) - glatt_s(PX_KEYS, ta - 0.1, 0.30)
        wd = ease(ramp(ta, 1042.0, 1042.7)) * (1.0 - ease(ramp(ta, 1044.9, 1045.6))); st = float(np.trapz(np.abs(np.gradient([glatt_s(PX_KEYS, t_, 0.30) for t_ in np.linspace(1030.0, ta, 60)])))) if ta > 1030 else 0.0
        return x, self.yT, self.zt + 0.04, math.pi * wd, st, abs(v) < 0.02, x > self.x1 - 1.2, 1039.2 < ta < 1042.0

    # -------------------------------------------------------------------------------------------- was am Palast steht
    def _kulisse(self):
        R = self.R; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo()
        for (x, y, a) in ((x1 + 0.9, yT - 3.3, 0.0), (x1 + 0.9, yT + 3.3, 0.0), (x1 + 8.0, yT - 11.6, 0.0), (x1 + 8.0, yT + 11.6, 0.0)): innen.put(g, soldat(None), x, y, zt, a)           # Wachen am Tor und an den Ecken der Terrasse
        for (x, y, a) in ((x1 + 6.2, yT + 13.0 + 6.6, 0.15), (x1 + 3.4, yT + 13.0 + 6.9, -0.1)): innen.put(g, soldat(None), x, y, zp, a)                                           # an der Nordtreppe
        # Richterstuhl (bema; ANNAHME): flaches Podest mit Klappstuhl (sella curulis) auf der Terrasse, noerdlich der Mitte
        bx, by = x1 + 6.3, yT + 5.6; innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        self.m_kul = R.mesh(g); self.bema = (bx, by, zt + 1.4)
        P = [(x1 + 0.6, self.yL0, zp + 0.06), (self.XL, self.yL0, zp + 0.06), (self.XL, self.yL1, zp + 0.06), (x1 + 0.6, self.yL1, zp + 0.06)]
        self.l_lin = R.lines(np.array(KG.weg(np.array(P), 0.5)[0]))
        self.l_hin = R.lines(np.array([(x1 + 0.3, yT, zt + 0.07), (x1 + 8.2, yT, zt + 0.07)]))
        self.tor = (x1 - 0.1, yT, zt + 1.3); self.petrus = (*self.Rk.P(29.5, 3.0), self.zk - 1.2)

    # -------------------------------------------------------------------------------------------- Kamera: EINE Fahrt, einmal um die Oberstadt
    def _kamera(self):
        zp = self.zp; H = stadt.PALAST_HOF; x1 = self.x1; yT = self.yT
        self.K_12_13 = (-420.0, -480.0, 70.0, 900.0, 250.0, 40.0, 36.0)
        self.K_13_14 = (H[0] - 6.0, H[1], zp + 2.6, 52.0, 291.0, 24.0, 36.0)
        k = self.K_13_14
        self.keys = [(A0, (-420, -480, 70, 900, 610, 40, 36)), (976.5, (-480, -470, 70, 820, 588, 38, 36)), (981.8, (-610, -420, 75, 640, 562, 34, 36)), (988.0, (-610, -440, 75, 660, 524, 27, 36)),
                     (994.0, (-590, -460, 80, 700, 482, 17, 36)), (998.6, (-570, -480, 84, 700, 458, 12.5, 36)), (1002.5, (-560, -560, 72, 380, 440, 33, 36)), (1007.0, (-575, -440, 72, 420, 418, 38, 36)),
                     (1011.6, (-330, -230, 60, 1500, 397, 42, 36)), (1016.6, (-640, -390, 75, 540, 350, 42, 36)), (1020.2, (-594, yT - 3, zp + 2, 92, 318, 32, 36)),
                     (1023.4, (x1 + 15, yT - 4, zp + 1.6, 46, 301, 23, 36)), (1027.4, (x1 + 12, yT - 9, zp + 1.6, 42, 296, 21, 36)), (1031.8, (x1 + 7, yT - 13, zp + 2.6, 36, 300, 22, 36)),
                     (1036.2, (x1 + 7, yT - 2, zp + 3.6, 31, 297, 20, 36)), (1040.2, (x1 + 11, yT - 1, zp + 2.6, 40, 293, 22, 36)), (1044.4, (x1 + 8, yT, zp + 3.2, 37, 295, 22, 36)), (A1, k)]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Bilder
    def figuren(self, ta, hell, heller=1.0, cam=None):
        R = self.R; hell(heller)
        for (name, g, x, y, z, w, st, steht, col) in self.leute(ta):
            if cam is not None and float(np.hypot(cam.eye[0] - x, cam.eye[1] - y)) > 520: continue
            g.draw(x, y, z, w, st, stehend=steht)
        x, y, z, w, st, steht, da, zeigt = self.pil(ta)
        if da:
            if zeigt: R.draw(self.m_pil_zeig, M=innen.place(x, y, z, w))
            else: self.g_pil.draw(x, y, z, w, st, stehend=steht)
        R.draw(self.m_kul); hell(1.0)

    def welt(self, cam, ta, t, **kw):
        return self.W.bild(cam, t, sonne=(SONNE_AZ, sonne_el(ta)), volk=False, kaiphas=False, wege=False, himmel_=True, **kw)

    def bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.12, cam)
        s = self.s_von(ta); L = self.leute(ta); J = L[0] if L and L[0][0] == "jesus" else None
        # der Weg und die Marken (aus der Ferne): blaue Marke im Ring der dunklen
        wa = 0.40 * pulse(ta, T_LOS - 0.4, 1019.0, 0.8, 2.0)
        if wa > 0: R.line(self.l_weg, BERN, 2.0, wa, emis=1.2, to=float(np.clip(s / self.LB, 0, 1)), dash=0.0, depth="vorn", vor=0.02)
        ref = np.array(J[2:5]) if J else np.array(self.tor); d = float(np.linalg.norm(cam.eye - ref)); fern = float(np.clip((d - 70.0) / 90.0, 0, 1)); gr = float(np.clip(d / 190.0, 0.55, 7.5)) * fern
        am = ramp(ta, T_LOS - 1.0, T_LOS + 0.3)
        if gr > 0.01 and am > 0:
            P = [(x, y, z + 1.9) for (n_, g, x, y, z, w, st, steht, col) in L if n_ != "jesus" and not n_.startswith("rom")]; C = [col for (n_, g, x, y, z, w, st, steht, col) in L if n_ != "jesus" and not n_.startswith("rom")]
            R.ctx.depth_func = "1"; self.p_m.draw(P, 0.42 * gr * am, np.array(C), emis=0.5, alpha=0.30)
            if J: self.p_b.draw([(J[2], J[3], J[4] + 2.4)], 1.0 * gr * am, KG.BLAU, emis=0.8, alpha=0.5)
            R.ctx.depth_func = "<"; self.p_m.draw(P, 0.42 * gr * am, np.array(C), emis=0.8)
            if J: self.p_b.draw([(J[2], J[3], J[4] + 2.4)], 1.0 * gr * am, KG.BLAU, emis=1.1)
        ab = 1.0 - ramp(ta, 971.6, 973.6)                                                                          # "the last blue dot has gone dark"
        if ab > 0: R.ctx.depth_func = "1"; self.p_b.draw([self.petrus + np.array([0, 0, 3.0])], 4.2 * ab, KG.BLAU, emis=0.9 * ab, alpha=0.8 * ab); R.ctx.depth_func = "<"
        al = pulse(ta, 1021.8, A1 + 5, 0.8, 0.5)                                                                   # die Linie vor Terrasse und Treppen
        if al > 0: R.line(self.l_lin, BERN, 3.0, 0.85 * al, emis=1.3, to=ease(ramp(ta, 1021.8, 1023.4)), dash=0.0, depth="vorn", vor=0.02)
        ah = pulse(ta, 1044.6, A1 + 5, 0.5, 0.5)
        if ah > 0: R.line(self.l_hin, BERN, 2.5, 0.7 * ah, emis=1.2, dash=0.0, depth="vorn", vor=0.02)
        ai = ramp(ta, T_TOR + 0.6, T_TOR + 1.8)                                                                    # der Gefangene ist drinnen: blaue Marke hinter dem Tor
        if ai > 0:
            q = (self.x1 - 5.0, self.yT, self.zt + 1.6); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.75 * ai, KG.BLAU, emis=0.9, alpha=0.75); R.ctx.depth_func = "<"
        self.W.schluss(cam, t, 0.25)
        return R.end(None, bloom=0.6, thr=0.95, vig=0.38)

    def lupe_priester(self, ta, t):
        p = (self.kspot[0] + 1.2, self.kspot[1], self.zp); lc = KG.lupencam(p, 143.0 - 8.0 * ramp(ta, 1023.4, 1030.4), 8.0, 9.0, 1.15, 30)
        def extra(hell): self.figuren(ta, hell, 1.7); self.R.line(self.l_lin, BERN, 3.0, 0.85, emis=1.3, dash=0.0)
        return self.W.lupenbild(lc, t, extra=extra, sonne=(SONNE_AZ, sonne_el(ta)), volk=False, kaiphas=False, wege=False, himmel_=True)

    def lupe_pilatus(self, ta, t):
        x, y, z, w, st, steht, da, zeigt = self.pil(ta); p = (self.x1 + 7.2, y, z); lc = KG.lupencam(p, 288.0 + 6.0 * ramp(ta, 1035.0, 1042.0), 5.0, 8.2, 1.25, 28)
        def extra(hell): self.figuren(ta, hell, 1.25)
        return self.W.lupenbild(lc, t, extra=extra, sonne=(SONNE_AZ, sonne_el(ta)), volk=False, kaiphas=False, wege=False, himmel_=True)

    def frame(self, t):
        R = self.R; ta = A0 + t; cam = self.kamera(ta)
        a1 = pulse(ta, 1023.6, 1030.2, 0.6, 0.6); a2 = pulse(ta, 1035.2, 1042.0, 0.6, 0.6); L1 = L2 = None
        if a1 > 0: L1 = self.lupe_priester(ta, t)
        if a2 > 0: L2 = self.lupe_pilatus(ta, t)
        arr = self.bild_haupt(cam, ta, t)
        o = Overlay(cam); self.schrift(o, cam, ta, L1, a1, L2, a2)
        KG.uhr(o, 5, 1.0, zusatz="DAWN" if ta < 997.1 else "6 A.M.")
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k12 endet auf K_12_13, k14 beginnt auf K_13_14

    # -------------------------------------------------------------------------------------------- Schrift
    def schrift(self, o, cam, ta, L1, a1, L2, a2):
        G = self.G; x1 = self.x1; yT = self.yT; zp = self.zp; zt = self.zt; K = stadt.KAIPHAS
        KG.schild(o, (self.petrus[0], self.petrus[1], self.petrus[2] + 6), "THE LAST OF THE ELEVEN", (1.0 - ramp(ta, 972.4, 974.0)), dx=110, dy=-90, size=26, fill=KG.BLAU_T, dot=False)
        KG.schild(o, (K[0], K[1], self.zk + 12), "HOUSE OF THE HIGH PRIEST", pulse(ta, 974.0, 977.6, 0.4, 0.5) + pulse(ta, T_LOS - 0.2, 1003.2, 0.4, 0.5), dx=-120, dy=-130, size=28, fill=AMBER, sub="location assumed")
        pm = ((stadt.PALAST[0] + x1) / 2, (stadt.PALAST[1] + stadt.PALAST[3]) / 2, zp + 26)
        KG.schild(o, pm, "PONTIUS PILATE", pulse(ta, 980.4, 986.6, 0.4, 0.5), dx=-60, dy=-150, size=30, fill=RED, sub="Roman prefect · at the festival in Herod's palace")
        KG.tafel(o, "DEATH SENTENCE: ONLY THE PREFECT", "John 18:31  ·  Josephus, Jewish War 2.117", pulse(ta, 977.4, 986.4, 0.4, 0.5))
        # die Anklage, die Rom versteht
        ap = pulse(ta, 982.4, 996.8, 0.5, 0.6)
        if ap > 0:
            x0, y0, w, h = 70, 640, 760, 250; o.plate((x0, y0, x0 + w, y0 + h), 0.88 * ap)
            o.text((x0 + 28, y0 + 20), "THE CHARGE", "Inter-Medium.otf", 20, TEXT_DIM, ap, "l", 2.0, shadow=False); o.text((x0 + 430, y0 + 20), "FOR ROME", "Inter-Medium.otf", 20, TEXT_DIM, ap, "l", 2.0, shadow=False)
            o.line([(x0 + 24, y0 + 56), (x0 + w - 24, y0 + 56)], TEXT_DIM, 1.5, 0.6 * ap)
            b1 = ap * ramp(ta, 983.0, 983.6); b2 = ap * ramp(ta, 984.4, 985.0); dim = 1.0 - 0.45 * ramp(ta, 987.0, 988.0)
            o.text((x0 + 28, y0 + 78), "BLASPHEMY", "Inter-Bold.otf", 32, TEXT, b1 * dim, "l", 1.5, shadow=False); o.text((x0 + 430, y0 + 78), "NO CASE", "Inter-Bold.otf", 32, TEXT_DIM, b2 * dim, "l", 1.5, shadow=False)
            c1 = ap * ramp(ta, 987.2, 987.8); c2 = ap * ramp(ta, 988.2, 988.8); c3 = ap * ramp(ta, 993.4, 994.0)
            o.text((x0 + 28, y0 + 158), "MESSIAH", "Inter-Bold.otf", 32, AMBER, c1, "l", 1.5, shadow=False); o.text((x0 + 222, y0 + 158), "=  KING", "Inter-Bold.otf", 32, AMBER, c2, "l", 1.5, shadow=False)
            o.text((x0 + 430, y0 + 158), "REBELLION", "Inter-Bold.otf", 32, RED, c3, "l", 1.5, shadow=False)
            h_ = ap * ramp(ta, 995.5, 996.0)
            if h_ > 0: o.line([(x0 + 672, y0 + 176), (x0 + 686, y0 + 192), (x0 + 714, y0 + 158)], RED, 5.0, h_)
        # der Weg
        a = pulse(ta, 1001.2, 1009.2, 0.5, 0.6)
        if a > 0: KG.tafel(o, "ABOUT 500 M", "north through the upper city  ·  route assumed", a, breite=560)
        KG.schild(o, (-470, -500, 78), "UPPER CITY", pulse(ta, 1001.6, 1005.4, 0.35, 0.5), dx=120, dy=-120, size=26, sub="empty streets")
        KG.schild(o, pm, "HEROD'S PALACE", pulse(ta, 1005.8, 1009.4, 0.4, 0.4), dx=-40, dy=-150, size=28, fill=RED, sub="the prefect's residence in Jerusalem")
        an = stadt.kante(stadt.NW, stadt.NO)[0].P(54.0, 22.0)
        KG.schild(o, (an[0], an[1], stadt.HOF + 34), "WAY OF THE CROSS TODAY", pulse(ta, 1009.6, 1014.0, 0.4, 0.5), dx=70, dy=-120, size=26, fill=TEXT_DIM, sub="starts here  ·  later tradition")
        KG.schild(o, pm, "THE PRAETORIUM", pulse(ta, 1010.4, 1014.0, 0.4, 0.4), dx=-60, dy=-130, size=28, fill=AMBER, sub="most likely here")
        KG.schild(o, pm, "FOUNDATIONS EXCAVATED", pulse(ta, 1014.4, 1019.0, 0.4, 0.5), dx=-80, dy=-150, size=28, fill=AMBER, sub="Citadel  ·  Kishle  ·  Armenian Garden")
        # am Tor
        KG.schild(o, (self.XL, self.yL0 + 4.0, zp + 0.1), "WOULD NOT ENTER", pulse(ta, 1024.4, 1030.6, 0.4, 0.5), dx=-200, dy=150, size=28, fill=AMBER, sub="ritual purity before the festival  ·  John 18:28")
        if L1 is not None: KG.lupe(o, L1, (1500, 350), 225, cam.px((self.kspot[0], self.kspot[1], zp + 1.6)), 1.0, AMBER, "THE PRIESTS STOP OUTSIDE", None, seite="u", ein=a1)
        Lt = self.leute(ta)
        if Lt and Lt[0][0] == "jesus":
            j = Lt[0]; KG.schild(o, (j[2], j[3], j[4] + 1.95), "THE PRISONER", pulse(ta, 1030.8, 1034.6, 0.3, 0.4), dx=-150, dy=-100, size=26, fill=KG.BLAU_T, dot=False)
        if L2 is not None:
            px = self.pil(ta); KG.lupe(o, L2, (400, 400), 225, cam.px((px[0], px[1], px[2] + 1.6)) if px[6] else cam.px(self.tor), 1.0, RED, "PONTIUS PILATE", "comes out to them  ·  John 18:29", seite="u", ein=a2)
        KG.schild(o, (self.kspot[0] + 3.0, self.kspot[1], zp + 2.0), "OUTSIDE: THE ACCUSERS", pulse(ta, 1038.9, A1 + 5, 0.4, 0.5) * (1.0 - 0.0), dx=120, dy=130, size=28, fill=AMBER, dot=False)
        KG.schild(o, (x1 - 0.2, yT, zt + 3.6), "INSIDE: THE ACCUSED", pulse(ta, 1042.2, A1 + 5, 0.4, 0.5), dx=-170, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        KG.quelle(o, "JOHN 18:28–29", pulse(ta, 1022.4, A1 + 5, 0.5, 0.3))


if __name__ == "__main__": run(Szene())
