"""k03 – Was fuer Kaiphas auf dem Spiel steht (2:44,5–4:09,2). Drehbuch Nr. 9–10: die Rechnung (Rom kommt), drei Vorgaenger,
das Pulverfass, das Warten auf den Messias, drei Zutaten, ein Licht im Norden; Uebergabe an k04 unter der Landkarte.
python3 code/k03_einsatz.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, ELLE, NW, NO, kante
import k_gemein as KG

A0, A1 = 164.5, 249.2          # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

class Szene:
    name = "k03"; DUR = A1 - A0; out = "k03_einsatz.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; T = Wt.T; self.kp = kp = Wt.kp
        N, Ln = kante(NW, NO); self.N = N; FE = HOF + 10.0; HA = FE + 40 * ELLE
        ek = [(-6, 0.5), (114, 0.5), (114, 45), (-6, 45)]
        self.l_ant = R.lines([np.array([[*N.P(x, y), z] for x, y in ek + ek[:1]]) for z in (HA + 0.4, HOF + 0.5)] + [np.array([[*N.P(x, y), HOF + 0.5], [*N.P(x, y), HA + 0.4]]) for x, y in ek])
        self.ant = (*N.P(54, 22), HA + 6)
        # "Rome comes": rote Marken stroemen aus der Antonia (Treppen an der Nordhalle) in den Hof
        r = np.random.default_rng(5); n = 520; self.nr = n; k = r.choice(len(S.volk), n, replace=False); self.ziel = S.volk[k]
        sx = r.uniform(15, 95, n); self.start = np.stack(N.P(sx, np.full(n, -19.0)), 1)
        d = np.linalg.norm(self.ziel - self.start, axis=1); self.verz = 0.2 + 3.2 * (d / d.max()) + r.uniform(0, 0.5, n)
        self.rote = KG.Punkte(Wt, n)
        # "they take the temple": innerer Bezirk und Heiligtum rot umrissen
        iz = [(-36, -55), (172, -55), (172, 55), (-36, 55)]
        self.l_tmp = R.lines([np.array([[*T.P(x, y), HOF + 1.2] for x, y in iz + iz[:1]])])
        d_ = S.sold[:, :2] - np.array(T.P(215, -125)); self.sold_o = S.sold[int(np.argmin(np.hypot(d_[:, 0], d_[:, 1])))]     # ein Soldat auf der Osthalle (Schild OCCUPATION)
        self.menge = (*T.P(150, -120), HOF + 3)
        self.blau = KG.Punkte(Wt, 1); self.nord = (-60.0, 2500.0, float(S.G.h(-60, 2500)) + 20); self.l_blau = R.lines([np.array([[-60.0, 2500.0, self.nord[2] + h] for h in (0, 120, 240, 360)])])
        B = 30 * ELLE; HS = 25 * ELLE; rg = []                                               # roter Ring: Dachkanten der Hallen (wie k01)
        for a_, b_ in [(NO, NW), (NW, stadt.SW), (stadt.SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        Rs, Ls = kante(stadt.SW, stadt.SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)])); self.l_ring = R.lines(rg)

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2); T = self.W.T
        def au(x, y, h): return (*T.P(x, y), HOF + h)
        return KG.fahrt([(164.5, (*kz, 210, 335, 30, 36)), (168.6, (*kz, 250, 341, 31, 36)), (172.6, (40, 70, 46, 600, 350, 37, 36)), (181.6, (40, 76, 46, 620, 356, 38, 36)),
                         (190.6, (40, 10, 42, 640, 415, 50, 36)), (195.8, (40, 0, 42, 600, 432, 52, 36)), (198.8, (*T.P(60, -125), HOF, 270, 440, 30, 37)),
                         (201.5, KG.blick(au(-95, -125, 48), 443, 15, fov=38)), (214.0, KG.blick(au(-40, -125, 38), 444, 12, fov=38)), (228.5, KG.blick(au(25, -125, 38), 444, 12, fov=38)),
                         (237.6, KG.blick(au(45, -125, 42), 442, 13, fov=38)), (240.6, (60, -40, 50, 330, 404, 24, 36)), (243.6, (0, 500, 40, 1500, 364, 16, 34)), (249.2, (0, 560, 40, 1650, 360, 18, 34))], ta)

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp
        cam = self.kamera(ta)
        ww = pulse(ta, 170.6, 181.9, 0.8, 0.6)                                              # die Rechnung: "if a revolt breaks out … Rome comes"
        ruhe = ramp(ta, 239.1, 242.5)                                                        # "all that's missing …": es wird still
        dk = 1.0 - 0.45 * ww - 0.32 * ruhe - 0.3 * pulse(ta, 190.9, 196.4, 0.8, 0.8); tot = ramp(ta, 175.0, 176.4)
        li = max(pulse(ta, 169.3, 181.5, 0.8, 0.4) * (1 - tot), pulse(ta, 190.9, 239.6, 0.8, 1.5) * 0.9)
        vk = (1.0 - 0.6 * tot * ww) * (1.0 - 0.45 * ruhe)
        sold = max(ww, pulse(ta, 190.9, 196.6, 0.5, 0.8), pulse(ta, 232.6, 239.0, 0.3, 0.8))
        aL = max(pulse(ta, 165.0, 169.6, 0.4, 0.5), pulse(ta, 177.9, 181.6, 0.4, 0.4)); L1 = None
        if aL > 0: L1 = Wt.lupenbild(KG.lupencam(kp, 250, 5.0, 6.6, 1.02), t, kaiphas=2.3)
        hell = Wt.bild(cam, t, dk=dk, vk=vk, sold=sold, lichter=li)
        if ww > 0 and ta >= 171.3:                                                           # rote Marken aus der Antonia
            u = np.clip((ta - 171.4 - self.verz) / 2.6, 0, 1); u = u * u * (3 - 2 * u); P = self.start + (self.ziel - self.start) * u[:, None]
            hell(1.0); self.rote.draw(np.concatenate([P, np.full((self.nr, 1), HOF + 0.3)], 1), 2.6 * (u > 0) * ww, (1.0, 0.22, 0.17), emis=ww)
            R.line(self.l_ant, ROT, 2.8, ww * ramp(ta, 171.2, 171.6), emis=2.4, depth="vorn", vor=0.01)
            R.line(self.l_tmp, ROT, 4.0, ww, emis=2.6, to=ramp(ta, 176.5, 177.3), depth="vorn", vor=0.01)
        a = max(pulse(ta, 164.6, 170.0, 0.4, 0.6), pulse(ta, 199.0, 202.5, 0.5, 0.8)); R.line(Wt.l_kp, BERN, 2.8, a, emis=2.2, depth="vorn", vor=0.02)
        a = pulse(ta, 177.9, 181.6, 0.3, 0.5); R.line(Wt.l_kp, ROT, 3.2, a, emis=2.4, depth="vorn", vor=0.02)
        a = ramp(ta, 243.9, 244.5)
        if a > 0:
            hell(1.0); self.blau.draw([self.nord], 30.0 * a * (1 + 0.12 * math.sin(ta * 5)), KG.BLAU, emis=2.0)
            R.line(self.l_blau, KG.BLAU, 3.0, 0.8 * a, emis=3.0, depth="vorn", vor=0.3)
        R.line(self.l_ring, ROT, 3.0, 0.9 * pulse(ta, 191.2, 196.6, 0.6, 0.8), emis=2.4, depth="vorn", vor=0.01)
        hell(dk); Wt.schluss(cam, t)

        o = Overlay(cam); kk = (kp[0], kp[1], kp[2] + 2.0)
        if L1 is not None:
            weg = ramp(ta, 180.2, 180.6); m = (1480, 600)
            KG.lupe(o, L1, m, 185, o.cam.px(kk), aL, RED if ta > 177 else AMBER, "CAIAPHAS", "high priest", seite="u")
            if weg > 0:
                for s_ in (1, -1): KG.strich(o, [(m[0] - 131, m[1] - 131 * s_), (m[0] + 131, m[1] + 131 * s_)], weg, RED, 7.0, aL)
        KG.schild(o, self.ant, "ANTONIA FORTRESS", ww * pulse(ta, 171.4, 176.3, 0.3, 0.4), dx=-90, dy=-70, size=28, fill=RED, sub="Roman garrison")
        # drei Vorgaenger: Zeitleiste AD 15–36 (Josephus, Ant. 18.33–35: der Praefekt Valerius Gratus setzt in drei Jahren drei Hohepriester ab)
        a = pulse(ta, 182.0, 190.6, 0.35, 0.5)
        if a > 0:
            x0, x1, y0 = 260, 1660, 640; o.plate((x0 - 60, y0 - 46, x1 + 60, y0 + 372), 0.93 * a); X = lambda j: x0 + 40 + (j - 15) * (x1 - x0 - 80) / 21.0
            o.text((x0 - 30, y0 - 22), "HIGH PRIESTS IN JERUSALEM", "Inter-Bold.otf", 30, TEXT, a, "l", 2.5, shadow=False)
            o.text((x1 + 30, y0 - 22), "appointed and removed by the Roman governor", "Inter-Bold.otf", 24, RED, a, "r", 0.8, shadow=False)
            ya = y0 + 300; o.line([(X(15), ya), (X(36), ya)], TEXT_DIM, 1.5, a * 0.8)
            for j in (15, 18, 20, 25, 30, 36):
                o.line([(X(j), ya - 5), (X(j), ya + 5)], TEXT_DIM, 1.5, a * 0.8); o.text((X(j), ya + 10), f"AD {j}", "Inter-Medium.otf", 21, TEXT_DIM, a, "m", 1.0, shadow=False)
            for i, (nm, j0, t0) in enumerate((("ISHMAEL", 15, 182.5), ("ELEAZAR", 16, 183.0), ("SIMON", 17, 183.5))):
                b = a * ramp(ta, t0, t0 + 0.3); yy = y0 + 62 + i * 50
                o.line([(X(j0) + 3, yy), (X(j0 + 1) - 3, yy)], TEXT, 20, b * 0.9); o.line([(X(j0 + 1) - 3, yy - 16), (X(j0 + 1) - 3, yy + 16)], RED, 5, b)
                o.text((X(j0 + 1) + 16, yy - 15), nm, "Inter-Bold.otf", 25, TEXT, b, "l", 1.5, shadow=False); o.text((X(j0 + 1) + 30 + 20 * len(nm), yy - 13), "≈ 1 year", "Inter-Medium.otf", 22, TEXT_DIM, b, "l", 0.5, shadow=False)
            g_ = ease(ramp(ta, 185.6, 187.4)); b = a * ramp(ta, 185.5, 185.8); yy = y0 + 62 + 3 * 50 + 8
            if b > 0:
                o.line([(X(18) + 3, yy), (X(18) + 3 + (X(36) - X(18) - 6) * max(g_, 0.02), yy)], AMBER, 24, b)
                o.text((X(18) + 3, yy + 22), "CAIAPHAS", "Inter-Bold.otf", 30, AMBER, b, "l", 2.0, shadow=False)
                o.text((X(36), yy + 24), "AD 18 – 36", "Inter-Bold.otf", 26, AMBER, b * ramp(g_, 0.9, 1.0), "r", 1.0, shadow=False)
                c = a * ramp(ta, 187.5, 187.9); o.line([(X(30), yy - 24), (X(30), ya)], TEXT, 2.0, c); o.text((X(30), yy - 54), "NOW · AD 30", "Inter-Bold.otf", 22, TEXT, c, "m", 1.5, shadow=False)
            KG.quelle(o, "JOSEPHUS  ·  ANTIQUITIES 18.33–35  ·  YEARS APPROXIMATE", a, y=y0 + 336)
        KG.tafel(o, "MESSIAH", "Hebrew mashiach – “the anointed one”", pulse(ta, 214.9, 221.6, 0.35, 0.6))
        # drei Zutaten, aufs Wort
        KG.schild(o, (self.sold_o[0], self.sold_o[1], self.sold_o[2] + 2), "OCCUPATION", pulse(ta, 232.7, 239.2, 0.25, 0.6), dx=-150, dy=-120, size=32, fill=RED)
        a = pulse(ta, 234.5, 239.2, 0.25, 0.6); xm = KG.UX0 + 5 * KG.UDX
        if a > 0: o.plate((xm - 330, 196, xm + 44, 252), 0.9 * a); o.text((xm - 310, 208), "FESTIVAL OF FREEDOM", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5, shadow=False); o.line([(xm, 196), (xm, 172)], AMBER, 2.0, a)
        KG.schild(o, self.menge, "HOPE OF A KING", pulse(ta, 236.7, 239.2, 0.25, 0.6), dx=-170, dy=120, size=32, fill=AMBER)
        # Uebergabe an k04: Landkarte, nur Jerusalem
        ka = ramp(ta, 248.5, 249.1)
        if ka > 0:
            im, px = Wt.karte.bild(35.25, 32.25, 4.4); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            q = px(35.23, 31.78); o.dot(q, 6, AMBER, ka); o.text((q[0] + 14, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
        rot = max(pulse(ta, 222.6, 226.5, 0.3, 0.8), pulse(ta, 234.5, 236.5, 0.2, 0.6))                    # "every year at Passover" · "a festival of liberation"
        KG.uhr(o, 1, 1.0 - ka, marke=(5, "PASSOVER", 1.0), rot=rot)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 164.5, 164.9))

if __name__ == "__main__": run(Szene())
