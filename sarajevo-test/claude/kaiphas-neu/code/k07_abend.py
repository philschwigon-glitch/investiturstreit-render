"""k07 – Die Zwickmuehle und der Abend (8:51,6–9:50,5). Drehbuch Nr. 20–21: zwei Moeglichkeiten (festnehmen / gewaehren lassen), Abend:
der Mann geht ueber den Oelberg hinaus, Nacht: Kaiphas allein, vier Tage.
python3 code/k07_abend.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, TA, SW, SO, Rahmen, kante
import k_gemein as KG

A0, A1 = 531.6, 590.5       # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

class Szene:
    name = "k07"; DUR = A1 - A0; out = "k07_abend.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T; self.kp = kp = Wt.kp
        Rs, Ls = kante(SW, SO); self.J = J = np.array([*Rs.P(Ls / 2, 100.0), HOF])                      # Jesus: Suedhof, vor den Staenden (wie am Ende von k06)
        # Menge um ihn: Scheibe, von innen nach aussen sortiert (waechst "Tag fuer Tag"); nicht in die Staende, nicht in den inneren Bezirk
        r = np.random.default_rng(71); n = 9000; rad = 4.0 + 66.0 * np.sqrt(np.arange(n) / n); w = r.uniform(0, 6.283, n)
        x = J[0] + rad * np.cos(w); y = J[1] + rad * np.sin(w); ys = -(x - SW[0]) * Rs.s + (y - SW[1]) * Rs.c; xl = x * T.c + y * T.s; yl = -x * T.s + y * T.c
        ok = (ys > 64) & ~((xl > -42) & (xl < 180) & (np.abs(yl) < 60)) & stadt.inpoly(x, y, stadt.PLATT) & (stadt.dist_linie(x, y, np.concatenate([stadt.PLATT, stadt.PLATT[:1]])) > 19)
        self.mp = np.stack([x[ok], y[ok], np.full(ok.sum(), HOF + 0.02)], 1); self.mr = rad[ok]; self.mw = w[ok]; m = len(self.mp); self.n0 = int(np.searchsorted(self.mr, 34.0))
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.mc = pal[r.integers(0, 6, m)]; self.mph = r.uniform(0, 6.283, m)
        self.p_fig = KG.Punkte(Wt, m, figur=True); self.p_li = KG.Punkte(Wt, m); self.p_bl = KG.Punkte(Wt, 13); self.p_pl = KG.Punkte(Wt, 4200)
        self.l_kj = R.lines(np.array([[kp[0], kp[1], kp[2] + 2.5], [J[0], J[1], HOF + 4.0]]))
        # sein Weg hinaus: Hof – Osttor – Kidron – ueber den Oelberg
        L = [(J[0], J[1], HOF + 1), (*T.P(190, -78), HOF + 1), (*T.P(197, -12), HOF + 1), (209.6, -6.5, HOF + 1)] + [(a, b, float(G.h(a, b)) + 2.0) for a, b in stadt.WEGE[0][1:9]]
        self.aus, self.aus_u = KG.weg(L, 3.0); self.l_aus = R.lines(self.aus)
        self.oel = (560.0, 175.0, float(G.h(560, 175)) + 8)
        x0, y0, x1, y1 = stadt.PALAST; self.pal = (x1 - 20, (y0 + y1) / 2 + 60, float(G.h(x1 - 20, (y0 + y1) / 2 + 60)) + 28)
        self.l_pil = R.lines(KG.bogen(self.pal, (J[0], J[1], HOF + 6), 170, 64))
        self.jl = (J[0], J[1], HOF + 6.0)

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2)
        return KG.fahrt([(531.6, (110, -70, 42, 500, 322, 36, 36)), (541.0, (110, -70, 42, 465, 320, 36, 36)), (547.4, (-200, -170, 40, 1750, 300, 40, 34)), (550.4, (-205, -170, 40, 1700, 299, 40, 34)),
                         (554.8, (105, -75, 42, 440, 318, 36, 36)), (558.8, (100, -75, 42, 430, 322, 35, 36)), (565.0, (330, 40, 60, 700, 380, 24, 36)), (569.6, (335, 45, 60, 680, 378, 24, 36)),
                         (576.0, (*kz, 300, 382, 24, 36)), (590.5, (*kz, 150, 376, 19, 36))], ta)

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp; J = self.J
        cam = self.kamera(ta)
        nacht = 0.80 * ease(ramp(ta, 558.6, 568.0)); leer = ease(ramp(ta, 558.8, 566.0))                # Abend: es wird dunkel, der Hof leert sich
        unruhe = pulse(ta, 544.0, 551.6, 0.5, 1.0); sold = pulse(ta, 545.2, 551.4, 0.8, 0.9)             # Option 1 (nur gedacht): Unruhe geht von der Menge aus, Soldaten rot
        aL1 = pulse(ta, 532.3, 540.9, 0.4, 0.5); aL2 = pulse(ta, 571.0, 589.9, 0.6, 0.5); L = None
        if aL1 > 0: L = Wt.lupenbild(KG.lupencam(kp, 250 + 6 * ramp(ta, 532.3, 540.9), 5.0, 6.6, 1.02), t, kaiphas=2.3)
        elif aL2 > 0: L = Wt.lupenbild(KG.lupencam(kp, 246 + 10 * ramp(ta, 571.0, 589.9), 5.0, 6.6, 1.02), t, nacht=nacht * 0.8, kaiphas=4.5, volk=False)
        hell = Wt.bild(cam, t, vk=1.0 - 0.9 * leer, sold=sold, nacht=nacht, volk=leer < 0.995)
        # die Menge um ihn (eigene Figuren + Lichter); Option 2: sie waechst Tag fuer Tag (556,2 · 556,9 · 557,6)
        wuchs = (ease(ramp(ta, 556.1, 556.5)) + ease(ramp(ta, 556.8, 557.2)) + ease(ramp(ta, 557.5, 557.9))) / 3.0 * (1 - ramp(ta, 558.6, 560.0))
        rmax = 34.0 + 30.0 * wuchs; g = np.clip((rmax - self.mr) / 3.0, 0, 1) * (1 - leer); k = g > 0.01
        if k.any():
            aus = 1.0 + 0.6 * leer; P = self.mp[k].copy(); P[:, 0] = J[0] + (P[:, 0] - J[0]) * aus; P[:, 1] = J[1] + (P[:, 1] - J[1]) * aus
            hell(1.0 - 0.6 * nacht); self.p_fig.draw(P, 1.12 * g[k], self.mc[k])
            wel = np.clip((ta - 544.0) * 22.0 - self.mr[k], 0, 6) / 6.0 * unruhe                          # rote Welle laeuft von innen nach aussen
            col = np.array(BERN)[None] * (1 - wel[:, None]) + np.array([1.0, 0.22, 0.16])[None] * wel[:, None]
            gr = 0.26 * g[k] * (1.0 + 0.55 * wel * np.sin(ta * 13.0 + self.mph[k])); Q = P.copy(); Q[:, 2] = HOF + 2.05
            la = 0.55 * pulse(ta, 531.0, 562.0, 0.3, 3.0)
            if la > 0: hell(1.0); self.p_li.draw(Q, gr, col, emis=la * (1.0 + 0.8 * unruhe))
        hell(1.0)
        a = pulse(ta, 532.6, 540.9, 0.6, 0.5); R.line(self.l_kp_(), BERN, 2.6, max(a, pulse(ta, 570.4, 590.5, 0.8, 0.1)), emis=2.2, depth="vorn", vor=0.02)
        R.line(self.l_kj, BERN, 2.0, a * 0.7, emis=1.6, to=ease(ramp(ta, 534.2, 535.6)), depth="vorn", vor=0.02)
        # Option 1: "with Pilate ten minutes away" 549,4 – die rote Linie ist da, wenn sein Name faellt
        R.line(self.l_pil, ROT, 3.2, pulse(ta, 547.7, 551.5, 0.2, 0.8), emis=2.4, to=ease(ramp(ta, 547.8, 549.3)), depth="vorn", vor=0.01)
        # die blaue Marke: steht bei der Menge; 561,9 geht hinaus, 564,1 ueber den Huegel nach Osten, verlischt im Dunkeln
        u = ease(ramp(ta, 561.9, 564.2)) * 0.36 + 0.64 * ramp(ta, 564.2, 567.4) ** 1.2; s = u * self.aus_u[-1]; weg_ = 1.0 - ramp(ta, 566.0, 567.6)
        if weg_ > 0:
            def ort(s_): return np.array([np.interp(max(s_, 0.0), self.aus_u, self.aus[:, k_]) for k_ in range(3)])
            gro = 3.2 + 4.5 * ramp(ta, 561.9, 565.0)                                                      # in der Ferne groesser gezeichnet, damit man ihn nicht verliert
            Pb = [ort(s)] + [ort(s - 5.0 - 3.2 * i) + np.array([math.sin(i * 2.4) * 3.0, math.cos(i * 1.7) * 3.0, 0]) for i in range(12)] if u > 0 else \
                 [np.array([J[0], J[1], HOF + 1.0])] + [np.array([J[0] + 4.5 * math.cos(i * 0.5236), J[1] + 4.5 * math.sin(i * 0.5236), HOF + 1.0]) for i in range(12)]
            self.p_bl.draw(np.array(Pb), np.array([gro] + [gro * 0.42] * 12) * weg_, KG.BLAU, emis=0.55)
            R.line(self.l_aus, KG.BLAU, 2.6, 0.8 * ramp(ta, 561.9, 562.4) * weg_, emis=2.0, to=u, frm=max(0.0, u - 0.16), depth="vorn", vor=0.02)
        # Nacht: "every day more pilgrims arrive" 577,4 – Lichter auf den Wegen zur Stadt
        a = ramp(ta, 577.4, 578.6)
        if a > 0:
            Iw = Wt.walker(t); kk = Iw[:, 3] > 0.3; Q = Iw[kk, :3].copy(); Q[:, 2] += 2.4; self.p_pl.draw(Q[:4200], 1.5 * a, (1.0, 0.70, 0.30), emis=1.0)
        Wt.schluss(cam, t, 0.42 * (1 - 0.6 * nacht))

        o = Overlay(cam); kk = (kp[0], kp[1], kp[2] + 2.0)
        if L is not None and aL1 > 0: KG.lupe(o, L, (1560, 600), 170, o.cam.px(kk), aL1, AMBER, "CAIAPHAS", None, seite="u")
        if L is not None and aL1 <= 0: KG.lupe(o, L, (1480, 560), 185, o.cam.px(kk), aL2, AMBER, "CAIAPHAS", "alone" if False else None, seite="u")
        KG.schild(o, self.jl, "JESUS OF NAZARETH", pulse(ta, 534.4, 540.9, 0.4, 0.5), dx=-120, dy=-150, size=30, fill=KG.BLAU_T, sub="and the crowd around him" if ta >= 539.2 else None, dot=False)
        # die zwei Moeglichkeiten – als Gedankenspiel gekennzeichnet
        KG.tafel(o, "OPTION 1  ·  ARREST HIM HERE", "what would follow – a possibility", pulse(ta, 541.2, 551.5, 0.4, 0.5))
        KG.schild(o, self.jl, "REVOLT", pulse(ta, 546.9, 551.4, 0.3, 0.6), dx=140, dy=-120, size=30, fill=RED, dot=False)
        KG.schild(o, self.pal, "PILATE", pulse(ta, 549.4, 551.5, 0.25, 0.6), dx=90, dy=-110, size=30, fill=RED, sub="10 MIN ON FOOT", subfill=RED)
        KG.tafel(o, "OPTION 2  ·  LET HIM GO ON", "what would follow – a possibility", pulse(ta, 551.9, 558.5, 0.4, 0.5))
        KG.schild(o, self.jl, "THE CROWD", pulse(ta, 555.9, 558.5, 0.3, 0.5), dx=-130, dy=-150, size=28, fill=AMBER, sub="bigger every day", dot=False)
        # Abend: nur der Ort wird benannt (Lk 21,37: Oelberg; Mk 11,11: Bethanien – wo genau, bleibt offen)
        KG.schild(o, self.oel, "MOUNT OF OLIVES", pulse(ta, 564.3, 569.6, 0.5, 0.6), dx=-110, dy=-120, size=28, sub="outside the city walls")
        # Nacht: die Bedingungen, aufs Wort
        a1 = pulse(ta, 572.7, 586.2, 0.35, 0.5); a2 = ramp(ta, 575.4, 575.75) * a1
        if a1 > 0:
            o.plate((70, 900, 590, 1024), 0.85 * a1); o.text((96, 916), "1", "Inter-Bold.otf", 32, TEXT_DIM, a1, "l", 0, shadow=False); o.text((136, 916), "QUIETLY", "Inter-Bold.otf", 32, AMBER, a1, "l", 1.5, shadow=False)
            o.text((96, 968), "2", "Inter-Bold.otf", 32, TEXT_DIM, a2, "l", 0, shadow=False); o.text((136, 968), "BEFORE THE FESTIVAL", "Inter-Bold.otf", 32, AMBER, a2, "l", 1.5, shadow=False)
        # Uhr: "four more days to the festival" 554,2 · Tage zaehlen 556–558 · "the night of the festival" 580,2 · "he has four days" 586,6
        sp = max(pulse(ta, 554.2, 558.6, 0.2, 0.6), ramp(ta, 586.6, 586.9)); ant = ramp(ta, 554.2, 555.0) if ta < 570 else ramp(ta, 586.6, 587.5)
        rot = max(pulse(ta, 554.2, 558.6, 0.2, 0.6), pulse(ta, 580.2, 584.6, 0.3, 0.8) * (0.75 + 0.25 * math.sin((ta - 580.2) * 5.0)), ramp(ta, 586.6, 586.9))
        KG.uhr(o, 1, 1.0, marke=(5, "PASSOVER", 1.0), spanne=(1, 5, "4 DAYS", sp, ant), rot=rot)
        for i, tz in ((2, 556.2), (3, 556.9), (4, 557.6)):
            o.dot((KG.UX0 + i * KG.UDX, KG.UY + 28), 7.0, AMBER, pulse(ta, tz, 558.7, 0.15, 0.5))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=KG.blende(ta, A0, A1, 0.45))

    def l_kp_(self): return self.W.l_kp

if __name__ == "__main__": run(Szene())
