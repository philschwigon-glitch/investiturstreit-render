"""Verladung in der Nacht zum 21. Oktober 1914 am Bahnhof Lager Lechfeld – im Lechfeld-Modell (lechfeld.py), fuer die Vogelperspektive mit Lupe.
BELEGT: Abfahrt in den fruehen Morgenstunden des 21.10. vom Gueterbahnhof; die Taschen voll Aepfel, Zigaretten, Suessigkeiten (Liebesgaben).
ANGENOMMEN: Ablauf (Schlangen an den Wagentueren, wartende Zuege, Laternen), wer die Gaben reichte (hier: Maedchen und Frauen aus dem Ort), die Szene Wenzl – Maedchen.
Regel: Wer sich bewegt, bewegt die Beine; der Apfel haengt an den tatsaechlichen Haenden."""
import math
import numpy as np
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, stadtleben as SL

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)

class Verladen:
    TZ = 3.6; NP = 16
    def __init__(self, W):
        self.W = W; R = self.R = W.R; r = np.random.default_rng(2110); g = Geo(); bx = LF.BAHN; self.xt = bx + 5.95                         # Wagenwand (Ostseite) des haltenden Zugs
        self.tueren = [404.3 + 9.6 * k for k in range(5, 15)]; self.lampen = []
        for y in np.arange(447.0, 546.0, 14.0):                                                                                          # Laternen an Masten laengs der Verladestelle
            x = self.xt + 7.2; I.limb(g, (x, y, 0.0), (x, y, 4.2), 0.07, 0.05, (0.16, 0.17, 0.16), 5); I.limb(g, (x, y, 4.2), (x - 0.9, y, 4.35), 0.04, 0.04, (0.16, 0.17, 0.16), 4); g.box((x - 1.08, y - 0.16, 3.9), (x - 0.72, y + 0.16, 4.3), (1.0, 0.82, 0.50), 2.2); self.lampen.append((x - 0.9, float(y), 3.9))
        for k in range(22):                                                                                                               # Kisten, Tornisterreihen, Gewehrpyramiden
            x, y = self.xt + r.uniform(9.0, 16.0), r.uniform(446.0, 544.0); s = r.uniform(0.5, 0.9); g.box((x - s, y - s * 0.6, 0.0), (x + s, y + s * 0.6, s * 0.9), np.array((0.40, 0.32, 0.20)) * r.uniform(0.8, 1.1))
        self.block = []                                                                                                                   # wartende Zuege (je 3 Glieder), Blick zum Zug
        for (y0, n) in ((449.0, 16), (478.0, 18), (512.0, 18)):
            for gl in range(3):
                for k in range(n): self.block.append((self.xt + 11.5 + gl * 1.2 + r.uniform(-0.06, 0.06), y0 + k * 0.95 + r.uniform(-0.06, 0.06), 0.0, r.uniform(0.94, 1.05), *np.clip(1.0 + r.normal(0, 0.05, 3), 0.86, 1.14)))
        self.m_block = R.mesh(I_gedreht(LF.mann(None), math.pi), instances=np.array(self.block, np.float32))
        for k in range(26):                                                                                                               # Zuschauer aus dem Ort am Rand
            x, y = self.xt + r.uniform(17.5, 21.0), r.uniform(448.0, 544.0); v = int(r.choice([0, 2, 2, 3, 4])); I.put(g, SL.buerger(v), x, y, 0.0, math.pi + r.uniform(-0.4, 0.4), 0.72 if v == 4 else r.uniform(0.94, 1.04))
        self.m_fest = R.mesh(g); self.m_st = R.mesh(LF.mann(None)); self.m_ge = [R.mesh(LF.mann(k / self.NP)) for k in range(self.NP)]; self.m_fr = [[R.mesh(SL.buerger(v, 2 * math.pi * k / self.NP)) for k in range(self.NP)] for v in (2, 3)]
        self.wenzl = (self.xt + 6.2, 495.5, 0.0); self.tmp = {}
        self.geber = [np.array(((self.xt + 3.0, 447.0), (self.xt + 3.4, 543.0), (self.xt + 5.2, 543.0), (self.xt + 4.8, 447.0))), np.array(((self.xt + 9.6, 448.0), (self.xt + 9.9, 542.0), (self.xt + 10.6, 542.0), (self.xt + 10.4, 448.0)))]   # Frauen gehen mit Koerben die Schlangen entlang

    def lichter(self):
        self.R.lights = [(p, 13.0, (2.3, 1.65, 0.9)) for p in self.lampen]
    def _mesh(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = R.mesh(geo); self.tmp[name] = m; R.draw(m, M)
    def auf_weg(self, P, s):
        n = len(P); L = np.hypot(*(np.roll(P, -1, 0) - P).T); s = s % L.sum(); k = 0
        while s > L[k]: s -= L[k]; k += 1
        a, b = P[k], P[(k + 1) % n]; e = (b - a) / L[k]; return a[0] + e[0] * s, a[1] + e[1] * s, math.atan2(e[1], e[0])

    def moment(self, u):
        """Lupe (Umlauf 9 s): das Maedchen hebt den Apfel (1,0–2,2), Wenzl greift zu (2,0–3,2), nimmt ihn (3,4), steckt ihn ein (3,6–5,2), nickt; sie laechelt, knickst leicht.
        Wenzl steht im Ursprung, Blick +x; das Maedchen 0,78 m vor ihm, Blick -x."""
        u = u % 9.0; heb = sm(1.0, 2.2, u) * (1 - sm(3.6, 4.6, u)); greif = sm(2.0, 3.2, u) * (1 - sm(3.6, 5.0, u)); hat = u >= 3.4; steck = sm(3.6, 5.2, u) * (1 - sm(7.6, 8.6, u))
        md = I.figur(h=1.38, coat=(0.80, 0.78, 0.72), legs=(0.30, 0.24, 0.30), hair=(0.42, 0.28, 0.16), skirt=1, style="zopf", nod=-0.18 + 0.10 * sm(4.0, 4.6, u) * (1 - sm(5.2, 6.0, u)), lean=0.04 * heb,
                     reach=(None, (0.20 + 0.16 * heb, -0.10, 0.86 + 0.30 * heb)) if heb > 0.02 else None); LF.gesicht(md, art=9, haar=(0.42, 0.28, 0.16)); kb = Geo(); hl = np.asarray(md.hands[0], float)
        kb.revolve([(0.0, 0.0), (0.13, 0.0), (0.17, 0.16), (0.15, 0.17), (0.12, 0.02), (0.0, 0.02)], 12, (0.56, 0.42, 0.22), 0.0, tuple(hl + (0.0, 0.0, -0.20)))                # Korb am linken Arm
        for k in range(6): kb.sphere(tuple(hl + (0.07 * math.cos(k * 1.1), 0.07 * math.sin(k * 1.1), -0.07 + 0.02 * (k % 2))), 0.042, (0.74, 0.20, 0.14) if k % 2 else (0.70, 0.60, 0.20), 0.0, 6, 4)
        I.add(md, kb, np.eye(4)); M2 = I.tr(0.78, 0.0, 0.0) @ I.rz(math.pi); ziel = (0.36, -0.06, 1.14)                                                                         # Treffpunkt der Haende in Wenzls Koordinaten
        wz = LF.landser(None, rucksack=True, wenzl=True, nah=True, art=2, h=1.71, nod=0.22 * greif + 0.16 * steck, lean=0.05 * greif,
                        reach=(None, tuple(np.array(ziel) * greif + np.array((0.16, -0.20, 0.92)) * (1 - greif) * (1 if greif > 0 else 0) + np.array((0.10, -0.23, 0.90)) * 0)) if (greif > 0.02 and steck < 0.02) or (greif > 0.02 and u < 3.6) else ((None, (0.10 + 0.10 * (1 - steck), -0.24, 0.93 + 0.12 * (1 - steck))) if steck > 0.02 else None))
        for sd in (-1, 1): wz.sphere((0.10, sd * 0.19, 0.93), 0.075, tuple(LF.FG * 0.95), 0.0, 8, 5)                                                                             # prall gefuellte Rocktaschen
        ap = Geo(); p = (M2 @ np.append(np.asarray(md.hands[1], float) + (0.0, 0.0, 0.05), 1.0))[:3] if not hat else np.asarray(wz.hands[1], float) + (0.0, 0.0, 0.05)
        zeig = heb > 0.3 or (hat and steck < 0.9); ap.sphere(tuple(p) if zeig else (0.0, 0.0, -5.0), 0.04, (0.78, 0.18, 0.12), 0.0, 8, 6)
        return wz, md, M2, ap

    def bild(self, t, nah=False):
        R, W = self.R, self.W; TZ = self.TZ; c = math.floor(t / TZ); u = t - c * TZ; R.draw(self.m_fest); R.draw(self.m_block)
        for d, yd in enumerate(self.tueren):                                                                                              # Schlange je Wagentuer: im Takt rueckt jeder einen Platz auf, der Vorderste steigt ein
            ud = (t + d * 0.47 * TZ) % TZ; cd = math.floor((t + d * 0.47 * TZ) / TZ); e = LB._trap(ud, 1.2, 0.25); n = 9 + (d * 5) % 4
            for k in range(n + 1):
                x1 = self.xt + 0.55 + 0.85 * k; x0 = x1 + 0.85; x = x0 + (x1 - x0) * e; pid = cd + k + d * 31; gr = 0.94 + 0.11 * LB._h(pid, 3.0); y = yd + 0.10 * math.sin(pid * 1.7); z = 0.0
                if k == 0: z = 1.0 * sm(0.3, 1.0, e); x = x0 + (self.xt - 0.8 - x0) * e                                                           # steigt in den Wagen (Wagenboden 1 m)
                if k == n: x = x0 + 3.0 * (1 - e)                                                                                           # tritt aus dem wartenden Zug ans Ende
                m = self.m_ge[int(e * (2 if k < n else 4) * self.NP) % self.NP] if 0.03 < e < 0.97 else self.m_st; R.draw(m, I.place(x, y, z, math.pi) @ I.sc(gr, gr, gr))
        for j in range(10):                                                                                                               # Frauen und Maedchen mit Koerben (Liebesgaben)
            P = self.geber[j % 2]; Lg = float(np.hypot(*(np.roll(P, -1, 0) - P).T).sum()); s = t * 0.95 + j * Lg / 5.0 + 3.0 * j; x, y, w = self.auf_weg(P, s)
            if nah and math.hypot(x - self.wenzl[0], y - self.wenzl[1]) < 2.2: continue
            R.draw(self.m_fr[j % 2][int((s / 1.3 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, w, 0.80 if j % 3 == 0 else 1.0))
        wz, md, M2, ap = self.moment(t); M = I.place(*self.wenzl, 0.35); self._mesh("wz", wz, M); self._mesh("md", md, M @ M2); self._mesh("ap", ap, M)

def I_gedreht(f, ang):
    g = Geo(); I.add(g, f, I.rz(ang)); return g
