"""k06 – Die Tische (7:34,1–8:51,6). Drehbuch Nr. 17–19: der Weg zum Altar beginnt an den Staenden; Jesus geht zu den Staenden, wirft
die Tische um (im grossen Bild und in der Lupe); Kaiphas schaut hinauf zu den Soldaten; die Menge greift nicht an – sie sammelt sich um ihn.
python3 code/k06_tische.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]          (t = Sekunden der Aufnahme - 454,1)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt, innen
from stadt import HOF, SW, SO, kante, kisten
import k_gemein as KG

A0, A1 = 454.1, 531.6        # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27); HOLZ = (0.46, 0.33, 0.21)
TY = 48.9                    # Reihe der eigenen Tische (Abstand von der Suedmauer, m): freier Streifen zwischen Kaefigen (x 133-136, 164-167) und Pferch (ab y 53)
T1 = (474.9, 1.5); T2 = (480.9, 1.2)                                      # Tisch 1 / 2: Beginn und Dauer des Kippens

def stueck(keys, t):
    """Stueckweise Bewegung mit weichem An- und Abbremsen: keys = [(zeit, wert), …]."""
    T = [k[0] for k in keys]
    if t <= T[0]: return np.asarray(keys[0][1], float)
    if t >= T[-1]: return np.asarray(keys[-1][1], float)
    i = int(np.searchsorted(T, t, "right") - 1); a, b = np.asarray(keys[i][1], float), np.asarray(keys[i + 1][1], float)
    return a + (b - a) * ease((t - T[i]) / (T[i + 1] - T[i]))

def von(eye, tgt, fov=36.0):
    """Schluesselbild (Ziel, Abstand, az, el, fov) aus Augpunkt und Ziel."""
    d = np.asarray(tgt, float) - np.asarray(eye, float); L = float(np.linalg.norm(d))
    return (*tgt, L, math.degrees(math.atan2(d[0], d[1])) % 360, math.degrees(math.asin(-d[2] / L)), fov)

class Szene:
    name = "k06"; DUR = A1 - A0; out = "k06_tische.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; S = Wt.S; G = S.G; T = Wt.T; kp = self.kp = Wt.kp
        Rs, Ls = kante(SW, SO); self.Rs = Rs; self.ang = Rs.a
        F = self.F = lambda x, y, z=0.0: np.array([*Rs.P(x, y), HOF + z])
        self.au = np.array([kp[0], kp[1], kp[2] + 1.72])
        # ---- Weg der Familie rueckwaerts: Altar <- Osttor des inneren Bezirks <- Hof <- Staende
        aussen = [F(152, 61, 0.6), F(176, 96, 0.6), np.array([*T.P(180, -62), HOF + 0.6]), np.array([*T.P(180, 0), HOF + 0.6]), np.array([*T.P(166, 0), HOF + 3.4])]
        self.l_aus = R.lines(KG.weg(aussen, 2.0)[0]); self.l_inn = R.lines(KG.weg([aussen[-1], np.array([*T.P(120, 0), HOF + 4.0]), np.array(Wt.altar) + (0, 0, 1.0)], 2.0)[0])
        self.gabel = aussen[2]
        # ---- "take their cut": Boegen von den Staenden zu den Haeusern der Priesterfamilien in der Oberstadt
        self.haus = [np.array([*p, float(G.h(*p)) + 9.0]) for p in (stadt.HANNAS, stadt.KAIPHAS)]
        self.bg = [KG.bogen(F(x, 44, 3.0), h, 110 + 40 * k, 60) for x in (70, 215) for k, h in enumerate(self.haus)]
        self.l_bg = [R.lines(b) for b in self.bg]; self.p_mz = KG.Punkte(Wt, 64)
        # ---- eigene Tische (kippbar), Hocker, Kaefige
        g = Geo(); g.box((-0.95, -0.42, 0.72), (0.95, 0.42, 0.80), HOLZ); g.box((-0.80, -0.30, 0.0), (0.80, 0.30, 0.72), tuple(c * 0.7 for c in HOLZ)); self.m_tisch = R.mesh(g)
        g = Geo(); g.box((-0.5, -0.2, 0.80), (0.1, 0.16, 0.85), (0.92, 0.80, 0.45), 0.6); g.box((0.3, -0.1, 0.80), (0.7, 0.2, 0.84), (0.92, 0.80, 0.45), 0.6); self.m_geld = R.mesh(g)
        self.tx = [156.4, 153.2, 141.2, 138.4]                                # Tisch 1 und 2 kippen, 3 und 4 bleiben stehen
        g = Geo(); g.box((-0.18, -0.18, -0.21), (0.18, 0.18, 0.21), tuple(c * 1.15 for c in HOLZ)); self.m_hocker = R.mesh(g)
        self.hocker = [(148.6, 49.7, 482.55), (146.6, 49.7, 483.1)]          # x, y, Zeit des Tritts
        g = Geo(); g.box((-0.32, -0.26, -0.20), (0.32, 0.26, 0.20), tuple(c * 1.25 for c in HOLZ)); g.box((-0.14, -0.10, 0.20), (0.12, 0.10, 0.215), (0.92, 0.92, 0.90)); self.m_kaefig = R.mesh(g)
        self.kaefig = [(147.3, 0), (147.3, 1), (146.45, 0), (146.45, 1), (145.6, 0), (144.75, 0)]
        r = np.random.default_rng(6)
        self.kf = [(483.6 + 0.22 * i + 0.1 * r.random(), 0.95 + 0.5 * lv + 0.3 * r.random(), r.uniform(-0.25, 0.25)) for i, (x, lv) in enumerate(self.kaefig)]
        # ---- Muenzen (springen ueber das Pflaster) und Tauben (fliegen auf)
        nm = 150; self.mz = []
        for (t0, du), x in zip((T1, T2), self.tx[:2]):
            self.mz.append(dict(t=t0 + 0.72 * du + r.uniform(0, 0.25, nm), p=np.stack([x + r.uniform(-0.9, 0.9, nm), np.full(nm, TY - 0.55) - r.uniform(0, 0.3, nm)], 1),
                                v=np.stack([r.normal(0, 1.5, nm), -r.uniform(0.6, 4.6, nm) * np.where(r.random(nm) < 0.2, -0.6, 1.0)], 1), vz=r.uniform(0.8, 3.4, nm), g=r.uniform(0.09, 0.13, nm)))
        self.p_mzn = KG.Punkte(Wt, 2 * nm)
        nt = 14; self.tb = dict(p=np.stack([r.uniform(144.6, 147.5, nt), np.full(nt, TY - 0.6)], 1), t=484.0 + r.uniform(0, 1.2, nt), v=np.stack([r.normal(0, 2.0, nt), r.uniform(1.0, 4.5, nt), r.uniform(2.6, 4.6, nt)], 1))
        self.p_tb = KG.Punkte(Wt, nt, emi=0.8)
        # ---- Schafe und Rinder (Kugeln): laufen vor ihm her aus dem Streifen in den Hof
        g = Geo(); stadt.kugeln(g, np.array([0.0]), np.array([0.0]), np.array([0.0]), np.array([1.0]), np.array([0.72]), np.array([[1.0, 1.0, 1.0]], np.float32), seg=10, ringe=6)
        na = 15; self.m_tier = R.mesh(g, instances=np.zeros((na, 7), np.float32)); rind = np.arange(na) < 3
        self.tier = dict(a=np.stack([r.uniform(137.2, 143.0, na), r.uniform(50.7, 52.6, na)], 1), b=np.stack([r.uniform(130.0, 140.3, na), r.uniform(54.2, 60.8, na)], 1), t=487.0 + r.uniform(0, 0.9, na),
                         d=r.uniform(2.4, 3.4, na), s=np.where(rind, 0.92, 0.50), c=np.where(rind[:, None], np.array([[0.42, 0.28, 0.18]]), np.array([[0.88, 0.85, 0.78]]) * r.uniform(0.85, 1.05, (na, 1))))
        # ---- Jesus (blau) und die Zwoelf: Klotzfiguren im grossen Bild, Figuren in der Lupe
        self.Jc = F(Ls / 2, 100.0)                                           # wo er im Hof steht und spricht (k07 schliesst hier an: Rs.P(Ls/2, 100))
        j0 = np.array([*T.P(178, -72)]); f2 = lambda x, y: F(x, y)[:2]
        self.jk = [(466.2, j0), (469.7, f2(163.0, 63.0)), (470.6, f2(162.4, 52.8)), (471.3, f2(158.5, 50.7)), (474.1, f2(158.5, 50.7)), (474.7, f2(156.4, 49.85)), (477.4, f2(156.4, 49.85)),
                   (480.5, f2(153.2, 49.85)), (482.25, f2(153.2, 49.85)), (482.65, f2(149.5, 50.45)), (483.2, f2(147.5, 50.4)), (483.7, f2(146.3, 49.8)), (486.1, f2(146.3, 49.8)),
                   (486.9, f2(144.3, 51.2)), (490.4, f2(141.0, 52.5)), (494.1, f2(141.0, 52.5)), (495.4, f2(142.6, 58.0)), (498.6, self.Jc[:2])]
        self.zk = self.jk[:13] + [(495.2, f2(146.3, 49.8)), (495.9, f2(143.4, 53.0)), (496.7, f2(142.6, 60.0)), (499.4, self.Jc[:2])]     # die Zwoelf bleiben stehen, als er die Tiere treibt
        self.blick_k = ([465.5, 471.3, 474.6, 477.4, 478.6, 480.4, 482.2, 482.7, 483.7, 486.0, 487.0, 490.5, 494.0, 498.0], [-110, -135, -90, -90, -180, -90, -90, -180, -110, -110, -200, -210, -270, -300])
        self.zoff = np.stack([r.uniform(-2.5, 2.5, 12), r.uniform(1.4, 2.85, 12)], 1); self.zlag = 0.15 + 0.07 * np.arange(12)
        self.p_blau = KG.Punkte(Wt, 13, figur=True)
        arme = ((1.25, 0.35), (1.25, 0.35))
        self.m_jes = R.mesh(KG.jesus_figur()); self.m_jes2 = R.mesh(KG.gewandfigur(1.70, (0.80, 0.74, 0.62), bart=(0.20, 0.15, 0.11), guertel=(0.46, 0.34, 0.22), haar=(0.18, 0.13, 0.09), arms=arme))
        self.m_pil = [R.mesh(KG.pilger_figur(i)) for i in range(4)]
        # ---- Haendler: stehen hinter ihren Tischen (Suedseite), weichen zurueck und laufen weg
        self.hd = [(156.4, T1[0] + 0.15, 9.0), (153.2, T2[0] + 0.1, -4.5), (146.9, 483.5, -6.0), (145.3, 483.8, 7.5), (141.2, 491.0, -7.0), (138.4, 491.2, -9.0)]      # x, Zeit, Fluchtweg entlang der Reihe
        self.p_hd = KG.Punkte(Wt, len(self.hd), figur=True); self.hd_c = np.array([[0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.76, 0.66, 0.50], [0.66, 0.40, 0.30]])
        # ---- die Menge: weicht zurueck (491), sammelt sich um ihn (ab 519,7 – erst die Nahen, dann die Fernen)
        v = S.volk + r.uniform(0.45, 0.9, S.volk.shape) * r.choice([-1, 1], S.volk.shape); ys = -(v[:, 0] - SW[0]) * Rs.s + (v[:, 1] - SW[1]) * Rs.c
        d = np.hypot(v[:, 0] - self.Jc[0], v[:, 1] - self.Jc[1]); k = np.where((ys > 63.0) & (d < 105) & (d > 3.8))[0]; k = k[np.argsort(d[k])][:2800]; n = len(k)
        self.gh = v[k]; dd = d[k]; rk = np.arange(n) / n; w = (self.gh - self.Jc[:2]) / dd[:, None]; rho = np.sqrt(3.9 ** 2 + (25.0 ** 2 - 3.9 ** 2) * rk) + r.uniform(-0.3, 0.3, n); rho = np.minimum(rho, dd)
        gt = self.Jc[:2] + w * rho[:, None]; ty = -(gt[:, 0] - SW[0]) * Rs.s + (gt[:, 1] - SW[1]) * Rs.c; low = ty < 63.4                  # nicht in die Pferche
        gt[low] += np.stack([-Rs.s * (63.4 - ty[low] + r.uniform(0, 1.5, low.sum())), Rs.c * (63.4 - ty[low] + r.uniform(0, 1.5, low.sum()))], 1); self.gt = gt
        self.g_s = 519.7 + 5.0 * rk ** 0.8; self.g_d = 1.5 + np.hypot(*(gt - self.gh).T) / 22.0
        fl = F(137.5, 60.0)[:2]; df = np.hypot(self.gh[:, 0] - fl[0], self.gh[:, 1] - fl[1]); self.g_fl = (self.gh - fl) / np.maximum(df, 1e-6)[:, None] * (np.clip(1 - df / 24.0, 0, 1) * 9.0)[:, None]
        self.g_ft = 490.8 + r.uniform(0, 0.8, n); pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.g_c = pal[r.integers(0, 6, n)]
        self.p_g = KG.Punkte(Wt, n, figur=True); self.p_gl = KG.Punkte(Wt, n)
        # ---- Soldat fuer die Lupe: im Suedosten, wohin Kaiphas hinaufschaut
        d_ = S.sold[:, :2] - np.array(kp[:2]); w_ = np.degrees(np.arctan2(d_[:, 0], d_[:, 1])) % 360; self.sold_k = int(np.argmin(np.abs(w_ - 118) + np.hypot(d_[:, 0], d_[:, 1]) * 0.05))
        self.sold_lab = (float(S.sold[self.sold_k, 0]), float(S.sold[self.sold_k, 1]), float(S.sold[self.sold_k, 2]) + 2.0)
        self.E1 = self.au + np.array([15.0, 60.0, 150.0]); self.K5 = von(self.E1, self.Jc + (0, 0, 2)); self.K6 = (*(self.Jc + (0, 0, 2)), 300, 215, 57, 36); self.E2 = Cam(self.K6[:3], *self.K6[3:]).eye

    # ---------------------------------------------------------------------------------------------------
    def jesus(self, ta): return stueck(self.jk, ta)
    def richtung(self, ta): return self.ang + math.radians(float(np.interp(ta, *self.blick_k)))

    def zwoelf(self, ta):
        P = np.array([stueck(self.zk, ta - l) for l in self.zlag]); c, s = math.cos(self.ang), math.sin(self.ang); o = self.zoff
        return P + np.stack([o[:, 0] * c - o[:, 1] * s, o[:, 0] * s + o[:, 1] * c], 1)

    def haendler(self, ta):
        out = []
        for x, t0, lauf in self.hd:
            y = TY - 1.05 - 0.55 * ease((ta - t0) / 0.45); xx = x + lauf * ease((ta - t0 - 0.9) / 2.6); out.append(self.F(xx, y, 0.03))
        return np.array(out)

    def kipp(self, ta, t0, du):
        u = (ta - t0) / du
        if u <= 0: return 0.0
        if u < 1: return math.pi / 2 * u ** 2.2
        return math.pi / 2 - math.radians(5.0) * math.exp(-7 * (u - 1) * du) * abs(math.sin(11 * (u - 1) * du))

    def muenzen(self, ta):
        out = []; c, s = math.cos(self.ang), math.sin(self.ang)
        for m in self.mz:
            tau = ta - m["t"]; k = tau > 0
            if not k.any(): continue
            tau = tau[k]; vz = m["vz"][k].copy(); z0 = np.full(len(tau), 0.82); z = np.zeros(len(tau)); rest = tau.copy()
            for _ in range(5):                                               # Wurf, dann Spruenge mit halber Kraft
                tf = (vz + np.sqrt(vz ** 2 + 19.6 * z0)) / 9.8; fl = rest < tf; z = np.where(fl & (rest >= 0), z0 + vz * rest - 4.9 * rest ** 2, z)
                rest = np.where(fl, -1.0, rest - tf); vz = 0.45 * np.sqrt(vz ** 2 + 19.6 * z0); z0 = np.zeros(len(tau))
            d = m["v"][k] * (0.9 * (1 - np.exp(-tau / 0.9)))[:, None]; fx = m["p"][k, 0] + d[:, 0]; fy = np.maximum(m["p"][k, 1] + d[:, 1], 47.45)
            px, py = self.Rs.P(fx, fy); out.append(np.stack([px, py, HOF + 0.05 + np.maximum(z, 0), m["g"][k]], 1))
        return np.concatenate(out) if out else np.zeros((0, 4))

    def zeug(self, ta, hell, lupe=False):
        """Tische, Geld, Hocker, Kaefige, Muenzen, Tauben, Tiere – im grossen Bild und in der Lupe gleich."""
        R = self.R; F = self.F; a = self.ang
        for i, x in enumerate(self.tx):
            th = self.kipp(ta, *((T1, T2)[i])) if i < 2 else 0.0; p = F(x, TY, 0.05)
            M = innen.place(p[0], p[1], p[2], a) @ innen.tr(0, -0.42, 0) @ innen.rx(th) @ innen.tr(0, 0.42, 0); R.draw(self.m_tisch, M=M)
            if th < 0.5: R.draw(self.m_geld, M=M)
        for x, y, t0 in self.hocker:
            u = ease((ta - t0) / 0.7); p = F(x - 1.2 * u, y + 1.6 * u, 0.24 - 0.03 * u + 0.25 * math.sin(math.pi * u)); R.draw(self.m_hocker, M=innen.place(p[0], p[1], p[2], a + 0.6 * u) @ innen.rx(-math.pi / 2 * u))
        for (x, lv), (t0, weit, dx) in zip(self.kaefig, self.kf):
            u = min(1.0, max(0.0, (ta - t0) / 0.85)); zi = 0.25 + 0.42 * lv; zf = 0.25 if lv else 0.31; th = (math.pi if lv else math.pi / 2) * u
            p = F(x + dx * u, TY - weit * u ** 0.8, zi + (zf - zi) * u ** 2 + 0.22 * math.sin(math.pi * u) * (1 - u)); R.draw(self.m_kaefig, M=innen.place(p[0], p[1], p[2], a) @ innen.rx(th))
        mz = self.muenzen(ta)
        if len(mz): self.p_mzn.draw(mz[:, :3], mz[:, 3] * (0.55 if lupe else 1.5), (1.0, 0.84, 0.42), emis=0.22 if lupe else 1.0)
        tau = ta - self.tb["t"]; k = (tau > 0) & (tau < 4.5)
        if k.any():
            tt = tau[k]; q = self.tb["p"][k] + self.tb["v"][k, :2] * tt[:, None] + np.stack([np.sin(tt * 3 + np.arange(k.sum())) * 0.4, np.zeros(k.sum())], 1); px, py = self.Rs.P(q[:, 0], q[:, 1])
            self.p_tb.draw(np.stack([px, py, HOF + 0.8 + self.tb["v"][k, 2] * tt], 1), (0.11 if lupe else 0.30) * (1 - tt / 4.5) + 0.04, (0.95, 0.95, 0.93), emis=0.15 if lupe else 0.7)
        tr_ = self.tier; u = np.clip((ta - tr_["t"]) / tr_["d"], 0, 1); u = 1 - (1 - u) ** 2.2; q = tr_["a"] + (tr_["b"] - tr_["a"]) * u[:, None]
        q = q + 0.12 * np.stack([np.sin(ta * 1.3 + np.arange(len(u))), np.cos(ta * 1.1 + np.arange(len(u)) * 2)], 1); px, py = self.Rs.P(q[:, 0], q[:, 1])
        I = np.concatenate([np.stack([px, py, HOF + 0.30 + tr_["s"] * 0.72 + 0.07 * np.abs(np.sin(ta * 9 + np.arange(len(u)))) * (u > 0) * (u < 1), tr_["s"]], 1), tr_["c"]], 1)
        R.draw(R.instances(self.m_tier, I.astype(np.float32)))

    def figuren(self, ta, lupe, camdist=85.0):
        R = self.R; j = self.jesus(ta); z = self.zwoelf(ta); hd = self.haendler(ta); ri = self.richtung(ta)
        if lupe:
            stoss = (T1[0] - 0.5 < ta < T1[0] + T1[1] + 0.6) or (T2[0] - 0.4 < ta < T2[0] + T2[1] + 0.6)
            R.draw(self.m_jes2 if stoss else self.m_jes, M=innen.place(j[0], j[1], HOF + 0.03, ri))
            for i in range(12): R.draw(self.m_pil[i % 4], M=innen.place(z[i, 0], z[i, 1], HOF + 0.03, self.ang - math.pi / 2 + 0.25 * math.sin(i * 2.1)))
            for i in range(len(hd)): R.draw(self.m_pil[(i + 1) % 4], M=innen.place(hd[i, 0], hd[i, 1], HOF + 0.03, self.ang + math.pi / 2))
            return
        a = ramp(ta, 464.6, 465.4)
        if a <= 0: return
        P = np.concatenate([[[j[0], j[1], HOF + 0.03]], np.concatenate([z, np.full((12, 1), HOF + 0.03)], 1)]); gr = np.concatenate([[1.3], np.full(12, 1.12)]) * a
        self.p_blau.draw(P, gr, np.concatenate([[[0.30, 0.52, 1.0]], np.tile([[0.50, 0.66, 0.95]], (12, 1))]), emis=1.0)
        s = float(np.clip(camdist / 75.0, 0.5, 3.2)) * a; self.W.marke((j[0], j[1], HOF + 2.5 + 0.6 * s), s, KG.BLAU, emis=0.3)
        self.p_hd.draw(hd, 1.12, self.hd_c)

    def menge(self, ta):
        fl = np.array([ease((ta - t) / 1.6) for t in self.g_ft])[:, None]; u = np.clip((ta - self.g_s) / self.g_d, 0, 1); u = u * u * (3 - 2 * u)
        h = self.gh + self.g_fl * fl; P = h + (self.gt - h) * u[:, None]; Pz = np.concatenate([P, np.full((len(P), 1), HOF + 0.02)], 1)
        self.p_g.draw(Pz, 1.12, self.g_c)
        k = (u > 0.97) & (np.arange(len(u)) % 2 == 0)
        if k.any(): L = Pz[k].copy(); L[:, 2] = HOF + 2.0; self.p_gl.draw(L, 0.26, (1.0, 0.74, 0.34), emis=0.35)

    def kamera(self, ta):
        F = self.F; au = self.au; S1 = F(154.5, 50.0, 1.0); Jz = self.Jc + (0, 0, 2)
        if ta < 500.8:
            m = F(146.5, 50.6, 1.0)
            return KG.fahrt([(454.1, (70, -80, 40, 430, 268, 40, 36)), (459.8, (60, -92, 40, 455, 266, 40, 36)), (463.4, (-130, -240, 40, 1080, 258, 36, 35)), (465.3, (-124, -234, 40, 1050, 257, 36, 35)),
                             (468.4, (30, -170, 40, 360, 222, 34, 36)), (471.3, (*S1, 85, 185, 32, 36)), (483.0, (*F(151.5, 50.0, 1.0), 84, 181, 32, 36)), (494.1, (*m, 88, 177, 32, 36)),
                             (497.6, (*(0.5 * (m + Jz)), 150, 196, 40, 36)), (500.8, self.K5)], ta)
        if ta < 504.6:                                                        # hinunter in seine Augen (gerade Augbahn von Norden oben). Von seinem Platz sieht er die Tische nicht – nur den Suedosten des Hofs
            u = ease(ramp(ta, 500.8, 504.6)); w = 1 - (1 - u) ** 1.6; ey = self.E1 + (au - self.E1) * w; az = self.K5[4] + (160 - self.K5[4]) * ease(ramp(ta, 500.8, 504.5))
            el = self.K5[5] + (1 - self.K5[5]) * ease(ramp(ta, 500.9, 504.5)); d = self.K5[3] + (20 - self.K5[3]) * w; return Cam(KG.blick(ey, az, el, d)[:3], d, az, el, 36 + 4 * u)
        if ta < 512.4:                                                        # "he's looking up" 505,0: hinauf zu den Daechern im Suedosten
            az = 160 + (118 - 160) * ease(ramp(ta, 504.9, 509.6)); el = 1 + (-15 - 1) * ease(ramp(ta, 504.9, 508.0)); return Cam(KG.blick(au, az, el, 20.0)[:3], 20.0, az, el, 40)
        if ta < 519.5:                                                        # aus seinen Augen hinauf ueber den Suedhof
            u = ease(ramp(ta, 512.4, 519.5)); w = u ** 1.6; ey = au + (self.E2 - au) * w; az = 118 + (215 - 118) * ease(ramp(ta, 512.6, 519.4)); el = -15 + (57 + 15) * ease(ramp(ta, 512.5, 519.2))
            d = 20 + 280 * w; return Cam(KG.blick(ey, az, el, d)[:3], d, az, el, 40 - 4 * u)
        return campath([(519.5, self.K6), (531.6, (*Jz, 272, 221, 57, 36))], ta)

    def frame(self, t):
        R = self.R; Wt = self.W; S = Wt.S; ta = A0 + t; kp = self.kp; F = self.F
        cam = self.kamera(ta); sold = ramp(ta, 506.6, 507.4) * (1 - 0.5 * ramp(ta, 514.0, 519.0))
        # Lupen: der kippende Tisch aus der Naehe; ein Soldat auf dem Dach
        aL1 = pulse(ta, 472.0, 489.2, 0.5, 0.6); aL2 = pulse(ta, 507.3, 512.3, 0.4, 0.5); L1 = L2 = None
        if aL1 > 0:
            f = stueck([(479.4, (157.0, 49.2)), (480.7, (153.7, 49.2)), (482.3, (153.7, 49.2)), (483.6, (146.7, 49.1))], ta); p = F(f[0], f[1], 0.0)
            def extra(hell): hell(1.15); self.zeug(ta, hell, lupe=True); self.figuren(ta, True)
            L1 = Wt.lupenbild(KG.lupencam(p, 249 + 4 * ramp(ta, 472.0, 489.2), 10.0, 7.6, 0.95), t, extra=extra)
        if aL2 > 0:
            sd = S.sold[self.sold_k]; d_ = sd[:2] - np.array(kp[:2]) * 0.25; az_ = math.degrees(math.atan2(d_[0], d_[1]))
            L2 = Wt.lupenbild(KG.lupencam(sd, az_ + 24 - 6 * ramp(ta, 507.3, 512.3), -4.0, 6.4, 1.15), t, sold=0.25, nah=Wt.soldaten_nah(self.sold_k), ohne_klotz=True)
        hell = Wt.bild(cam, t, sold=sold)
        hell(1.0); self.zeug(ta, hell); self.menge(ta); self.figuren(ta, False, float(np.linalg.norm(cam.eye - np.array([*self.jesus(ta), HOF]))))
        # Weg zum Altar: leuchtet vom Altar her rueckwaerts auf (454,4-456,6); bei "doesn't go inward" noch einmal blass
        a = max(pulse(ta, 454.3, 460.4, 0.3, 0.8), 0.45 * pulse(ta, 465.3, 470.2, 0.4, 0.8)); u = ramp(ta, 454.4, 456.6)
        if a > 0:
            R.line(self.l_inn, BERN, 3.2, a, emis=2.2, frm=1 - min(1.0, u / 0.35), depth=False); R.line(self.l_aus, BERN, 3.2, a, emis=2.2, frm=1 - max(0.0, (u - 0.35) / 0.65), depth="vorn", vor=0.02)
        a = pulse(ta, 460.2, 465.2, 0.3, 0.6)                                 # "... take their cut" (463): die Boegen sind bei 462,9 angekommen
        if a > 0:
            to = ramp(ta, 460.3, 462.9); P = []
            for b, l in zip(self.bg, self.l_bg):
                R.line(l, BERN, 2.6, a * 0.9, emis=2.2, to=to, depth="vorn", vor=0.02)
                for k in range(12):
                    v = (k / 12 + 0.22 * (ta - 460.3)) % 1.0
                    if v < to: P.append(b[int(v * (len(b) - 1))])
            if P: self.p_mz.draw(np.array(P), cam.dist / 230.0, BERN, emis=0.5 * a)
            for h in self.haus: Wt.marke(h, cam.dist / 110.0 * ramp(ta, 462.2, 462.9), BERN, emis=0.6 * a)
        hell(1.0); Wt.schluss(cam, t)

        o = Overlay(cam)
        o.tag(np.array(Wt.altar) + (0, 0, 3), "THE ALTAR", pulse(ta, 454.5, 459.6, 0.4, 0.6), dx=70, dy=-90, size=26)
        KG.schild(o, F(150, 44, 4), "THE STALLS", pulse(ta, 456.2, 465.0, 0.35, 0.6), dx=-90, dy=70 if ta < 461 else 150, size=30, fill=AMBER, sub="where every sacrifice starts" if ta < 460.0 else None)
        KG.schild(o, self.haus[0], "THE HIGH-PRIESTLY FAMILIES", pulse(ta, 462.6, 465.2, 0.3, 0.5), dx=-60, dy=-110, size=28, fill=AMBER, sub="their houses in the Upper City")
        j = self.jesus(ta); jp = (j[0], j[1], HOF + 2.2)
        KG.schild(o, jp, "JESUS", pulse(ta, 465.5, 471.6, 0.4, 0.5), dx=90, dy=-90, size=30, fill=KG.BLAU_T, sub="and the twelve", dot=False)
        if L1 is not None: KG.lupe(o, L1, (400, 650), 215, o.cam.px(jp), aL1, KG.BLAU_T, "JESUS OF NAZARETH", None, seite="u")
        a = pulse(ta, 496.6, 502.1, 0.3, 0.5)                                 # sein Ruf (Quellentext): "house of prayer" 496,7 · "den of thieves" 499,0
        if a > 0:
            o.plate((70, 868, 1010, 1024), 0.85 * a); o.text((96, 886), "“MY HOUSE SHALL BE CALLED A HOUSE OF PRAYER", "Inter-Bold.otf", 30, TEXT, a, "l", 1.2, shadow=False)
            o.text((96, 934), "BUT YOU HAVE MADE IT A DEN OF ROBBERS.”", "Inter-Bold.otf", 30, AMBER, a * ramp(ta, 499.0, 499.4), "l", 1.2, shadow=False); o.text((98, 986), "MARK 11:17", "Inter-Medium.otf", 19, TEXT_DIM, a, "l", 1.5, shadow=False)
        if L2 is not None: KG.lupe(o, L2, (420, 690), 185, o.cam.px(self.sold_lab), aL2, RED, "ROMAN SOLDIERS", "on the colonnade roofs", seite="u")
        KG.schild(o, (self.Jc[0], self.Jc[1], HOF + 3), "JESUS", pulse(ta, 518.6, 531.3, 0.5, 0.4), dx=150, dy=-170, size=28, fill=KG.BLAU_T, dot=False)
        KG.tafel(o, "MARK 11:18", "“the whole crowd was spellbound by his teaching”", pulse(ta, 527.3, 531.3, 0.4, 0.4), gross=30)
        KG.uhr(o, 1, 1.0, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 454.1, 454.5) * (1 - ramp(ta, 531.2, 531.6)))

if __name__ == "__main__": run(Szene())
