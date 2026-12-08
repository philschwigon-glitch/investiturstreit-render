"""Gemeinsame Kulisse: Tempelhof am Morgen mit Pilgermenge, Posten auf den Hallendaechern, Stadt und Gelaende ringsum.
Wird von mehreren Szenen genutzt (c00, c02, c05 ...). Alles Rekonstruktion/Skizze – im Bild so kennzeichnen (NOTE)."""
import math, os
import numpy as np
from drei import *
import innen as I
import antike as A
import tempel as T

NOTE = "Reconstruction after Josephus, Mishnah Middot and modern models · terrain and city schematic · figures generic"
TAG = dict(sunDir=(0.66, -0.40, 0.40), sunCol=(1.05, 0.80, 0.52), skyCol=(0.26, 0.33, 0.46), gndCol=(0.13, 0.11, 0.10),
           fogCol=(0.30, 0.36, 0.47), zenith=(0.10, 0.18, 0.37), stars=0.0)          # fruehes Morgenlicht: warme Sonne tief im Osten, blaue Schatten (Look des Kanals: dunkel, Bernstein/Rot als Akzent)
ROT = (1.0, 0.20, 0.12)
BERN = (1.0, 0.62, 0.18)


class Hof:
    def __init__(self, R, menge=30000, seed=7, kaiphas_posen=12, laeufer=10):
        self.R = R; rng = np.random.default_rng(seed)
        self.g_nah = R.mesh(T.boden(-2600, 2600, -2600, 2600, 26.0)); self.g_fern = R.mesh(T.boden(-26000, 26000, -26000, 26000, 400.0, seed=4))
        self.plattform = R.mesh(T.plattform()); self.antonia = R.mesh(T.antonia()); self.heiligtum = R.mesh(T.heiligtum()); self.mauern = R.mesh(T.mauern())
        hg, hi = T.stadt(); self.stadt = R.mesh(hg, hi)
        # ---- Menge: dicht im Suedhof, lockerer im Norden; Gasse vor der Westhalle (dort gehen die Laeufer), kleiner freier Fleck um Kaiphas
        kx, ky = T.KAIPHAS; P = []
        while len(P) < menge:
            x = rng.uniform(-T.PX + T.HT, T.PX - T.HT, 20000); y = rng.uniform(-T.PY + T.ST, T.PY - T.HT, 20000)
            ok = T.hof_frei(x, y, 1.0) & (rng.random(20000) < np.where(y < 0, 1.0, 0.45)) & ~((x < -125.5) & (y < 40)) & ~(np.hypot(x - kx, y - ky) < 3.0)
            P += list(zip(x[ok], y[ok]))
        P = np.array(P[:menge]); keep = np.ones(len(P), bool)
        from scipy.spatial import cKDTree
        for a, b in cKDTree(P).query_pairs(0.62): keep[b] = False                    # niemand steht in einem anderen
        P = P[keep]; n = len(P); self.n_menge = n
        tint = np.array(A.STOFFE)[rng.integers(len(A.STOFFE), size=n)] * rng.uniform(0.85, 1.08, (n, 1)); gr = rng.uniform(0.90, 1.05, n)
        inst = np.concatenate([P, np.zeros((n, 1)), gr[:, None], tint], 1).astype(np.float32)
        nah = np.hypot(P[:, 0] - kx, P[:, 1] - ky) < 60.0; tuch = rng.random(n) < 0.4
        ms = {False: A.masse(False), True: A.masse(True)}; lo = {False: A.masse(False, 5), True: A.masse(True, 5)}
        self.menge = [R.mesh(ms[k], inst[nah & (tuch == k)]) for k in (False, True)] + [R.mesh(lo[k], inst[~nah & (tuch == k)]) for k in (False, True)]
        self.menge_p = P
        sg = Geo(); a = np.linspace(0, 2 * math.pi, 13)                              # Bodenschatten der nahen Menge als ein Netz (flach, dunkel)
        for x, y in P[nah]:
            sg.tris([[(x, y, 0.05), (x + 0.40 * math.cos(a[i]), y + 0.34 * math.sin(a[i]) - 0.10, 0.05), (x + 0.40 * math.cos(a[i + 1]), y + 0.34 * math.sin(a[i + 1]) - 0.10, 0.05)] for i in range(12)], (0.0, 0.0, 0.0))
        self.menge_schatten = R.mesh(sg)
        # ---- Posten auf den Daechern: je Blickrichtung ein Netz, als Exemplare
        self.posten = []; PP = T.dachposten(); self.posten_p = PP
        for ang in (0.0, math.pi, -math.pi / 2, math.pi / 2):
            g = Geo(); I.put(g, A.soldat(turn=0.0), 0, 0, 0, ang)
            ii = [(x, y, z, 1.0, 1, 1, 1) for x, y, z, w in PP if abs(w - ang) < 0.01]
            self.posten.append(R.mesh(g, np.array(ii, np.float32)))
        # ---- Kaiphas: Stand mit leichter Bewegung; "blick" 0..1 hebt den Kopf zu den Daechern
        self.k_ang = -0.62                                                          # er steht zwischen zwei Saeulen der Westhalle und schaut nach Suedosten in den Hof
        self.kaiphas = []
        for i in range(kaiphas_posen):
            u = i / (kaiphas_posen - 1); g = Geo(); f = A.hoherpriester(nod=0.10 - 0.62 * u, turn=-0.10 - 0.25 * u, lean=-0.03 * u, arms=((0.10, 0.25), (0.12, 0.30)))
            I.put(g, f, kx, ky, 0, self.k_ang); self.kaiphas.append(R.mesh(g))
            if i == 0: self.k_teile = {k: I.place(kx, ky, 0, self.k_ang) @ np.append(v, 1.0) for k, v in f.teile.items()}
        # ---- Laeufer in der Gasse vor der Westhalle (echter Gehzyklus, Schrittlaenge passt zum Weg)
        self.typen = []
        for i in range(6):
            zy, ms_ = None, []
            h = None
            for k in range(12): ms_.append(A.pilger(40 + i, walk=k / 12))
            self.typen.append([R.mesh(m) for m in ms_])
        self.laeufer = []
        for j in range(laeufer):
            typ = j % 6; rng2 = np.random.default_rng(100 + j); nord = j % 2 == 0
            self.laeufer.append(dict(typ=typ, x=-128.3 + 1.5 * (j % 3) + rng2.uniform(-0.3, 0.3) + (0.0 if nord else 0.9), y0=rng2.uniform(-200, 30), v=rng2.uniform(0.95, 1.25), dir=1 if nord else -1,
                                     h=float(np.random.default_rng(1040 + typ).uniform(1.6, 1.75))))
        self.LY0, self.LY1 = -204.0, 36.0

    # -------------------------------------------------------------------------------------------------
    def licht(self, cam, hell=1.0):
        R = self.R; e = dict(TAG); e["sunCol"] = tuple(c * hell for c in TAG["sunCol"]); e["skyCol"] = tuple(c * hell for c in TAG["skyCol"]); R.env.update(e); R.lights = []

    def draw(self, cam, t, blick=0.0, glut_kaiphas=0.0, glut_posten=0.0, glut_antonia=0.0, antonia_alpha=1.0, glut_k_rot=0.0, menge=1.0):
        """Zeichnet die ganze Kulisse (zwischen R.begin und R.end). t = Zeit fuer Bewegung. glut_* = Aufleuchten 0..1."""
        R = self.R; d = cam.dist
        R.draw(self.g_fern, I.tr(0, 0, -6.0)); R.draw(self.g_nah)
        R.draw(self.stadt); R.draw(self.mauern)
        R.draw(self.plattform); R.draw(self.heiligtum)
        ga = tuple(c * 0.55 * glut_antonia for c in ROT)
        if antonia_alpha >= 0.999: R.draw(self.antonia, glow=ga)
        if menge > 0:
            R.draw(self.menge_schatten, alpha=0.38, lit=0.0, depth_write=False)
            for m in self.menge: R.draw(m)
        # Laeufer
        fl = []
        for L in self.laeufer:
            span = self.LY1 - self.LY0; s = (L["y0"] - self.LY0 + L["v"] * t * L["dir"]) % span; y = self.LY0 + s
            zy = 2 * 0.72 * L["h"] / 1.75; ph = int(((L["v"] * t) / zy) * 12) % 12
            if abs(y - T.KAIPHAS[1]) < 1.2 and abs(L["x"] - T.KAIPHAS[0]) < 1.0: continue
            R.draw(self.typen[L["typ"]][ph], I.place(L["x"], y, 0, math.pi / 2 * L["dir"])); fl.append((L["x"], y, 0.0, 0.36))
        kx, ky = T.KAIPHAS; fl.append((kx, ky, 0.0, 0.42))
        if cam.dist < 400: I.schatten(R, cam, fl, 0.45)
        i = blick * (len(self.kaiphas) - 1); i0 = int(min(max(round(i), 0), len(self.kaiphas) - 1))
        gk = tuple(c * 0.50 * glut_kaiphas for c in BERN); gk = tuple(a + b * 0.55 * glut_k_rot for a, b in zip(gk, ROT))
        R.draw(self.kaiphas[i0], glow=gk)
        gp = tuple(c * 0.70 * glut_posten for c in ROT)
        for m in self.posten: R.draw(m, glow=gp)
        if antonia_alpha < 0.999: R.draw(self.antonia, alpha=antonia_alpha, glow=ga)
