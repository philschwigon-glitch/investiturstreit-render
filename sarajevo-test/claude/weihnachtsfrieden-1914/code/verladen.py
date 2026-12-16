"""Verladung in der Nacht zum 21. Oktober 1914 am Bahnhof Lager Lechfeld – im Lechfeld-Modell (lechfeld.py), fuer die Vogelperspektive mit Lupe.
BELEGT: Abfahrt in den fruehen Morgenstunden des 21.10. vom Gueterbahnhof; die Taschen voll Aepfel, Zigaretten, Suessigkeiten (Liebesgaben).
ANGENOMMEN: Ablauf (Schlangen an den Wagentueren, wartende Zuege, Laternen), wer die Gaben reichte (hier: Maedchen und Frauen aus dem Ort), die Szene Wenzl – Maedchen.
Regel: Wer sich bewegt, bewegt die Beine; der Apfel haengt an den tatsaechlichen Haenden.
Runde „beste Qualitaet“: echte Naheinstellung statt Lupe – das Paar Wenzl/Maedchen steht in der Gasse zwischen zwei Schlangen im Profil zur Kamera (Azimut ~285),
daneben ein zweites Paar (eine Frau reicht einem Kameraden Zigaretten – ANGENOMMEN); Handlaterne auf einer Kiste, damit man die Gesichter erkennt; die Frauen mit
Koerben gehen in den Gassen (frueher liefen sie quer durch die Schlangen); Verladerampen (Bohlen) an jeder Wagentuer, die Schlange steigt darauf hinauf;
der Zug ist derselbe wie auf der ganzen Fahrt (transport.py: Lok und Personenwagen am Bahnsteig, Huellen ueber den abgestellten Gueterwagen)."""
import math
import volk as VK                                                               # volk.landser = lechfeld.landser mit geschlossener Muetze (kein Loch im Deckel, Haar unter der Muetze)
import numpy as np
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, stadtleben as SL

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)

import drei as _drei
def _laterne(g, x, y, z):
    """Runde 7c: Petroleum-/Gaslaterne am Ausleger: Boden, vier Stege, leuchtendes Glas, Blechdach mit Abzug (Annahme: uebliche Bahnhofslaterne)."""
    dk = (0.13, 0.14, 0.13); g.box((x - 0.15, y - 0.15, z), (x + 0.15, y + 0.15, z + 0.04), dk); g.box((x - 0.11, y - 0.11, z + 0.04), (x + 0.11, y + 0.11, z + 0.36), (1.0, 0.80, 0.46), 2.0)
    for (sx, sy) in ((-1, -1), (1, -1), (1, 1), (-1, 1)): g.box((x + sx * 0.13 - 0.022, y + sy * 0.13 - 0.022, z + 0.04), (x + sx * 0.13 + 0.022, y + sy * 0.13 + 0.022, z + 0.36), dk)
    g.revolve([(0.24, 0.0), (0.07, 0.16), (0.07, 0.24), (0.11, 0.25), (0.001, 0.30)], 4, dk, 0.0, (x, y, z + 0.36), smooth=False)

class Verladen:
    TZ = 3.6; NP = 16; RH = 1.04; NF = 39 if _drei.LOOK else 16
    def __init__(self, W, T=None):
        self.W = W; self.T = T; R = self.R = W.R; r = np.random.default_rng(2110); g = Geo(); bx = LF.BAHN; self.xt = bx + 5.95                         # Wagenwand (Ostseite) des haltenden Zugs
        self.tueren = [404.3 + 9.6 * k for k in range(5, 15)]; self.lampen = []
        for y in np.arange(447.0, 546.0, 14.0):                                                                                          # Laternen an Masten laengs der Verladestelle
            x = self.xt + 7.2; I.limb(g, (x, y, 0.0), (x, y, 4.2), 0.07, 0.05, (0.16, 0.17, 0.16), 5); I.limb(g, (x, y, 4.2), (x - 0.9, y, 4.35), 0.04, 0.04, (0.16, 0.17, 0.16), 4); (g.box((x - 1.08, y - 0.16, 3.9), (x - 0.72, y + 0.16, 4.3), (1.0, 0.82, 0.50), 2.2) if not _drei.LOOK else _laterne(g, x - 0.9, y, 3.86)); self.lampen.append((x - 0.9, float(y), 3.9))
        for k in range(22):                                                                                                               # Kisten, Tornisterreihen, Gewehrpyramiden
            x, y = self.xt + r.uniform(12.0, 16.0), r.uniform(446.0, 544.0); s = r.uniform(0.5, 0.9); g.box((x - s, y - s * 0.6, 0.0), (x + s, y + s * 0.6, s * 0.9), np.array((0.40, 0.32, 0.20)) * r.uniform(0.8, 1.1))
        for yd in self.tueren:                                                                                                           # Verladerampe je Tuer: Bohlen mit Trittleisten, zwei Wangen
            x0, x1 = self.xt + 0.06, self.xt + 2.6
            g.quads([[(x1, yd - 0.6, 0.0), (x1, yd + 0.6, 0.0), (x0, yd + 0.6, self.RH), (x0, yd - 0.6, self.RH)]], (0.46, 0.36, 0.23))
            for sd in (-0.6, 0.6): g.quads([[(x1, yd + sd, 0.0), (x0, yd + sd, self.RH), (x0, yd + sd, 0.0), (x1, yd + sd, 0.0)], [(x1, yd + sd, 0.0), (x0, yd + sd, 0.0), (x0, yd + sd, self.RH), (x1, yd + sd, 0.0)]], (0.30, 0.23, 0.15))
            for k in range(1, 6): xa = x1 - k * 0.42; za = self.RH * k * 0.42 / 2.54; g.box((xa - 0.05, yd - 0.58, za), (xa + 0.05, yd + 0.58, za + 0.09), (0.36, 0.27, 0.17))
        self.block = []                                                                                                                   # wartende Zuege (je 3 Glieder), Blick zum Zug
        for (y0, n) in ((449.0, 16), (478.0, 18), (512.0, 18)):
            for gl in range(3):
                for k in range(n): self.block.append((self.xt + 11.5 + gl * 1.2 + r.uniform(-0.06, 0.06), y0 + k * 0.95 + r.uniform(-0.06, 0.06), 0.0, r.uniform(0.94, 1.05), *np.clip(1.0 + r.normal(0, 0.05, 3), 0.86, 1.14)))
        self.m_block = R.mesh(I_gedreht(LF.mann(None), math.pi), instances=np.array(self.block, np.float32))
        for k in range(26):                                                                                                               # Zuschauer aus dem Ort am Rand
            x, y = self.xt + r.uniform(17.5, 21.0), r.uniform(448.0, 544.0); v = int(r.choice([0, 2, 2, 3, 4])); I.put(g, SL.buerger(v), x, y, 0.0, math.pi + r.uniform(-0.4, 0.4), 0.72 if v == 4 else r.uniform(0.94, 1.04))
        self.m_fest = R.mesh(g); self.m_st = R.mesh(LF.mann(None)); self.m_ge = [R.mesh(LF.mann(k / self.NP)) for k in range(self.NP)]; self.m_fr = [[R.mesh(SL.buerger(v, 2 * math.pi * k / self.NF)) for k in range(self.NF)] for v in (2, 3)]
        if _drei.LOOK:                                                                                                                    # Runde 9 (Rueckmeldung „Laufbewegung beim Einsteigen“): echter Gang aus der Bewegungsaufnahme (langsam), Schrittlaenge = tatsaechlicher Weg je Zyklus -> kein Rutschen; 45 Phasen = 30 Bilder/s
            import mocap; self.GZ = mocap.dauer("langsam"); self.NG = int(round(self.GZ * 30)); v_ = 0.85 / self.TZ
            self.GW = (0.85, (2.2 / self.TZ) * self.GZ, (3.85 / self.TZ) * self.GZ)                                                       # Weg je Gangzyklus: Aufruecken (EIN Doppelschritt) · ueber die Rampe · vom wartenden Zug ans Ende
            # Runde 10 (Nutzer, 3:28: „Beine bewegen sich ganz komisch“): vorher trippelten alle dauernd mit 0,35 m je Doppelschritt. Jetzt stehen die Wartenden und machen im Takt
            # EINEN Doppelschritt von 0,85 m nach vorn; Beginn und Ende bei Phase 0,35 (Fuesse nebeneinander), daher kein Sprung zur Standfigur.
            self.m_gang = [[R.mesh(LF.landser("schulter", rucksack=True, nah=False, h=1.74, pose=mocap.pose("langsam", k / self.NG, 1.74 / 1.75, weg=w_))) for k in range(self.NG)] for w_ in self.GW]
            self.m_steh = R.mesh(LF.landser("schulter", rucksack=True, nah=False, h=1.74))
        self.wenzl = (self.xt + 4.6, 496.3, 0.0); self.w_ang = 1.31; self.paar2 = (self.xt + 2.9, 498.4, 0.0, 2.2); self.tmp = {}                    # Wenzl blickt nach NNO, das Maedchen steht vor ihm: von Osten gesehen im Profil
        kx, ky = self.xt + 5.7, 494.4; g2 = Geo(); g2.box((kx - 0.45, ky - 0.3, 0.0), (kx + 0.45, ky + 0.3, 0.5), (0.42, 0.33, 0.20)); g2.box((kx - 0.47, ky - 0.32, 0.5), (kx + 0.47, ky + 0.32, 0.54), (0.33, 0.25, 0.15))   # Kiste mit Handlaterne
        g2.box((kx - 0.07, ky - 0.07, 0.56), (kx + 0.07, ky + 0.07, 0.60), (0.12, 0.12, 0.12)); g2.box((kx - 0.055, ky - 0.055, 0.60), (kx + 0.055, ky + 0.055, 0.78), (1.0, 0.80, 0.45), 2.4); g2.box((kx - 0.07, ky - 0.07, 0.78), (kx + 0.07, ky + 0.07, 0.83), (0.12, 0.12, 0.12)); self.m_kiste = R.mesh(g2); self.laterne = (kx, ky, 0.72)
        gassen = [0.5 * (a + b) for a, b in zip(self.tueren[:-1], self.tueren[1:]) if abs(0.5 * (a + b) - self.wenzl[1]) > 3.0]                             # Frauen mit Koerben gehen in den Gassen ZWISCHEN den Schlangen (nicht hindurch)
        self.geber = [np.array(((self.xt + 1.6, ym - 0.8), (self.xt + 9.4, ym - 0.5), (self.xt + 9.4, ym + 0.7), (self.xt + 1.6, ym + 0.9))) for ym in gassen]

    def lichter(self, nah=0.0):
        """nah 0..1: die Handlaterne beim Paar (bei 201,6 s aus: die Uebergabe aus der Vorszene bleibt unveraendert)."""
        L = [(p, 13.0, (2.3, 1.65, 0.9)) for p in self.lampen][:4]                                                    # der Renderer rechnet nur vier Punktlichter
        if nah > 0.0 and len(L) == 4 and len(self.lampen) > 4:                                                             # zwei ferne Lampen blenden aus, auf ihren Plaetzen blenden die Handlaterne und die Lampe beim Paar ein (kein Sprung)
            f = 1.0 - min(1.0, nah / 0.4); g = min(1.0, max(0.0, (nah - 0.4) / 0.6)); l5 = self.lampen[4]
            L[0] = (L[0][0], 13.0, (2.3 * f, 1.65 * f, 0.9 * f)) if nah < 0.4 else (self.laterne, 9.0, (1.7 * g, 1.3 * g, 0.75 * g)); L[1] = (L[1][0], 13.0, (2.3 * f, 1.65 * f, 0.9 * f)) if nah < 0.4 else (l5, 13.0, (2.3 * g, 1.65 * g, 0.9 * g))
        self.R.lights = L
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

    def moment(self, u, art=0):
        """Lupe (Umlauf 9 s): das Maedchen hebt den Apfel (1,0–2,2), Wenzl greift zu (2,0–3,2), nimmt ihn (3,4), steckt ihn ein (3,6–5,2), nickt; sie laechelt, knickst leicht.
        Wenzl steht im Ursprung, Blick +x; das Maedchen 0,78 m vor ihm, Blick -x."""
        u = u % 9.0; heb = sm(1.0, 2.2, u) * (1 - sm(3.6, 4.6, u)); greif = sm(2.0, 3.2, u) * (1 - sm(3.6, 5.0, u)); hat = u >= 3.4; steck = sm(3.6, 5.2, u) * (1 - sm(7.6, 8.6, u))
        kl = dict(h=1.38, coat=(0.80, 0.78, 0.72), legs=(0.30, 0.24, 0.30), hair=(0.42, 0.28, 0.16), style="zopf") if art == 0 else dict(h=1.60, coat=(0.27, 0.24, 0.27), legs=(0.22, 0.20, 0.22), hair=(0.50, 0.48, 0.46), style="dutt")
        md = I.figur(skirt=1, **kl, nod=-0.18 + 0.10 * sm(4.0, 4.6, u) * (1 - sm(5.2, 6.0, u)), lean=0.04 * heb,
                     reach=(None, (0.20 + 0.16 * heb, -0.10 + 0.13 * heb, (0.86 + 0.30 * heb) * (1.0 if art == 0 else 1.08))) if heb > 0.02 else None); LF.gesicht(md, art=9 if art == 0 else 16, haar=kl["hair"]); kb = Geo(); hl = np.asarray(md.hands[0], float)
        kb.revolve([(0.0, 0.0), (0.13, 0.0), (0.17, 0.16), (0.15, 0.17), (0.12, 0.02), (0.0, 0.02)], 12, (0.56, 0.42, 0.22), 0.0, tuple(hl + (0.0, 0.0, -0.20)))                # Korb am linken Arm
        for k in range(6): kb.sphere(tuple(hl + (0.07 * math.cos(k * 1.1), 0.07 * math.sin(k * 1.1), -0.07 + 0.02 * (k % 2))), 0.042, (0.74, 0.20, 0.14) if k % 2 else (0.70, 0.60, 0.20), 0.0, 6, 4)
        I.add(md, kb, np.eye(4)); M2 = I.tr(0.78, 0.0, 0.0) @ I.rz(math.pi); ziel = (0.36, -0.06, 1.14 if art == 0 else 1.23)                                                                         # Treffpunkt der Haende in Wenzls Koordinaten
        wz = VK.landser(None, rucksack=True, wenzl=art == 0, nah=True, art=2 if art == 0 else 9, bart=None if art == 0 else "schnauz", h=1.64 if art == 0 else 1.76, nod=0.22 * greif + 0.16 * steck, lean=0.05 * greif,
                        reach=(None, tuple(np.array(ziel) * greif + np.array((0.16, -0.20, 0.92)) * (1 - greif) * (1 if greif > 0 else 0) + np.array((0.10, -0.23, 0.90)) * 0)) if (greif > 0.02 and steck < 0.02) or (greif > 0.02 and u < 3.6) else ((None, (0.10 + 0.10 * (1 - steck), -0.24, 0.93 + 0.12 * (1 - steck))) if steck > 0.02 else None))
        for sd in (-1, 1): wz.sphere((0.10, sd * 0.19, 0.93), 0.075, tuple(LF.FG * 0.95), 0.0, 8, 5)                                                                             # prall gefuellte Rocktaschen
        ap = Geo(); p = (M2 @ np.append(np.asarray(md.hands[1], float) + (0.0, 0.0, 0.05), 1.0))[:3] if not hat else np.asarray(wz.hands[1], float) + (0.0, 0.0, 0.05)
        zeig = heb > 0.3 or (hat and steck < 0.9); p = tuple(p) if zeig else (0.0, 0.0, -5.0)
        if art == 0: ap.sphere(p, 0.04, (0.78, 0.18, 0.12), 0.0, 8, 6)
        else: ap.box((p[0] - 0.035, p[1] - 0.025, p[2] - 0.045), (p[0] + 0.035, p[1] + 0.025, p[2] + 0.035), (0.90, 0.86, 0.74)); ap.box((p[0] - 0.037, p[1] - 0.027, p[2] - 0.01), (p[0] + 0.037, p[1] + 0.027, p[2] + 0.012), (0.62, 0.16, 0.12))   # Zigarettenschachtel mit Banderole
        return wz, md, M2, ap

    def bild(self, t, nah=False):
        R, W = self.R, self.W; TZ = self.TZ; c = math.floor(t / TZ); u = t - c * TZ; R.draw(self.m_fest); R.draw(self.m_block); R.draw(self.m_kiste)
        if self.T is not None: self.T.lechfeld(t, self.xt - 1.40)
        rz = lambda x: self.RH * min(1.0, max(0.0, (self.xt + 2.6 - x) / 2.54))
        for d, yd in enumerate(self.tueren):                                                                                              # Schlange je Wagentuer: im Takt rueckt jeder einen Platz auf, der Vorderste steigt ein
            ud = (t + d * 0.47 * TZ) % TZ; cd = math.floor((t + d * 0.47 * TZ) / TZ); e = ud / TZ; n = 9 + (d * 5) % 4
            for k in range(n + 1):
                x1 = self.xt + 0.55 + 0.85 * k; x0 = x1 + 0.85; pid = cd + k + d * 31; gr = 0.94 + 0.11 * LB._h(pid, 3.0); y = yd + 0.10 * math.sin(pid * 1.7)
                ph = min(1.0, max(0.0, (ud - (TZ - self.GZ * 1.0)) / self.GZ)) if _drei.LOOK else e; x = x0 + (x1 - x0) * (ph if _drei.LOOK else e)
                if k == 0: x = x0 + (self.xt - 0.8 - x0) * e                                                                                 # tritt ueber die Rampe in den Wagen
                z = rz(x)
                if k == n: x = x1 + 3.85 * (1 - e) if _drei.LOOK else x0 + 3.0 * (1 - e)  # Runde 10: endet bei x1 (= Platz n-1 im naechsten Takt; vorher Sprung um 0,85 m)                                                                                         # tritt aus dem wartenden Zug ans Ende
                if _drei.LOOK and 0 < k < n: m = self.m_steh if ph <= 0.0 or ph >= 1.0 else self.m_gang[0][int(round((0.35 + ph) * self.NG)) % self.NG]
                elif _drei.LOOK: m = self.m_gang[1 if k == 0 else 2][int(round((t / self.GZ + (pid * 0.37) % 1.0) * self.NG)) % self.NG]
                else: m = self.m_ge[int(((e + (pid * 0.37) % 1.0) * (1 if k < n else 4)) * self.NP) % self.NP]
                R.draw(m, I.place(x, y, z, math.pi) @ I.sc(gr, gr, gr))
        for j in range(len(self.geber)):                                                                                                  # Frauen und Maedchen mit Koerben (Liebesgaben), je eine in jeder Gasse
            P = self.geber[j]; Lg = float(np.hypot(*(np.roll(P, -1, 0) - P).T).sum()); s = t * 0.95 + j * 7.3; x, y, w = self.auf_weg(P, s)
            R.draw(self.m_fr[j % 2][int((s / 1.3 % 1.0) * self.NF) % self.NF], I.place(x, y, 0.0, w, 0.80 if j % 3 == 0 else 1.0))
        wz, md, M2, ap = self.moment(t); M = I.place(*self.wenzl, self.w_ang); self._mesh("wz", wz, M); self._mesh("md", md, M @ M2); self._mesh("ap", ap, M)
        wz, md, M2, ap = self.moment(t - 1.0, 1); M = I.place(*self.paar2); self._mesh("wz2", wz, M); self._mesh("md2", md, M @ M2); self._mesh("ap2", ap, M)
        for (lx, ly, lz) in self.lampen: R.schein((lx, ly, lz + 0.16), 0.85, (1.0, 0.78, 0.44), 0.26)                                                # Lichthof um die Laternen (ruhig, kein Flackern: Glaslaternen)
        R.schein(self.laterne, 0.34, (1.0, 0.76, 0.40), 0.30)

def I_gedreht(f, ang):
    g = Geo(); I.add(g, f, I.rz(ang)); return g
