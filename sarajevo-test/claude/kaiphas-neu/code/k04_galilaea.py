"""k04 – Die Hoffnung hat einen Namen (4:09,2–5:26,3). Drehbuch Nr. 11–13: Landkarte Galilaea (100 km, Nazareth, von Dorf zu Dorf, 5 000),
der Weg nach Sueden (Jericho 25 km, Bethanien 3 km), gestern der Einzug vom Oelberg, heute morgen kommt er wieder durchs Osttor.
Zeiten aus der Tonspur (quellen/wortzeiten-84-640s.json).
python3 code/k04_galilaea.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, SO, NO, kante
import innen
import k_gemein as KG

A0, A1 = 249.2, 326.3
BERN = (1.0, 0.72, 0.27); ROT = (1.0, 0.33, 0.27); BT = KG.BLAU_T
J = (35.23, 31.78); NAZ = (35.30, 32.70); JER = (35.46, 31.86); BET = (35.26, 31.77)
# der blaue Punkt in Galilaea: (Zeit, Laenge, Breite) – Reihenfolge der Orte ist frei gewaehlt ("von Dorf zu Dorf"), keine Reiseroute
REISE = [(254.9, *NAZ), (255.9, *NAZ), (257.0, 35.35, 32.63), (257.5, 35.35, 32.63), (258.7, 35.34, 32.75), (259.3, 35.34, 32.75), (260.8, 35.515, 32.825), (261.4, 35.515, 32.825),
         (262.8, 35.575, 32.88), (264.0, 35.575, 32.88), (265.2, 35.63, 32.91), (266.4, 35.63, 32.91), (267.4, 35.60, 32.895), (268.2, 35.60, 32.895), (270.0, 35.71, 32.90), (281.0, 35.71, 32.90)]
DOERFER = [("NAIN", 35.35, 32.63, "r"), ("CANA", 35.34, 32.75, "r"), ("MAGDALA", 35.515, 32.825, "l"), ("CAPERNAUM", 35.575, 32.88, "l"), ("BETHSAIDA", 35.63, 32.91, "r")]
SUED = [(35.71, 32.90), (35.66, 32.78), (35.585, 32.70), (35.57, 32.45), (35.56, 32.15), (35.53, 31.95), JER]        # durchs Jordantal (schematisch)
V0 = (35.25, 32.25, 4.4); V1 = (35.47, 32.80, 1.25); V2 = (35.35, 32.20, 3.0); V3 = (35.36, 31.83, 0.70)

def _mix(A, B, u): return tuple(a + (b - a) * u for a, b in zip(A[:2], B[:2])) + (math.exp(math.log(A[2]) + (math.log(B[2]) - math.log(A[2])) * u),)

class Szene:
    name = "k04"; DUR = A1 - A0; out = "k04_galilaea.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S; G = Wt.G
        # Weg der Gruppe: Bethanien – Oelberg – Kidron – Treppe am Osttor – Tor – Hof
        L = np.array(stadt.WEGE[0][::-1], float); L = L[1:]; L = np.concatenate([[[2300.0, -767.0]], L]); P, u = KG.weg(L, 4.0); z = G.h(P[:, 0], P[:, 1]) + 0.6
        Eo, Lo = kante(SO, NO); xo = Lo * 0.47; ZT = HOF - 9.5; self.Eo = Eo; self.xo = xo
        tor = [(*Eo.P(xo - 36, -2.6), ZT - 14.5), (*Eo.P(xo - 7, -2.6), ZT + 0.3), (*Eo.P(xo, -2.6), ZT + 0.3), (*Eo.P(xo, 1.5), ZT + 0.3), (*Eo.P(xo, 17), HOF + 0.3), (*Eo.P(xo - 6, 26), HOF + 0.3), (*Eo.P(xo - 20, 31), HOF + 0.3), (*Eo.P(xo - 90, 31), HOF + 0.3)]   # im Hof nach Sueden, Richtung Koenigshalle (zwischen Osthalle und Terrasse sind nur ~35 m)
        Q = np.concatenate([np.stack([P[:, 0], P[:, 1], z], 1), KG.weg(tor, 1.0)[0]]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q[:, :2], axis=0), axis=1))])
        self.Q, self.s = Q, s; self.n_str = len(P)
        self.s_kamm = float(s[np.argmin(np.hypot(Q[:, 0] - 1000, Q[:, 1] + 40))]); self.s_fuss = float(s[len(P) - 1]); self.s_tor = float(s[len(P) + 60]); self.s_ende = float(s[-1])
        self.l_str = R.lines(Q[:len(P)] + np.array([0, 0, 1.0])); self.bet = tuple(Q[0]); self.tor3 = (*Eo.P(xo, 0), HOF + 4)
        self.l_3km = R.lines(KG.bogen((Q[0][0], Q[0][1], Q[0][2] + 10), (60.0, 0.0, HOF + 70), 260, 80))
        # Bethanien: ein kleines Dorf am Weg (Lage und Groesse angenommen; im Stadtmodell steht dort nichts)
        rb = np.random.default_rng(12); g = Geo(); n = 46; x = Q[0][0] + rb.normal(0, 55, n) + 30; y = Q[0][1] + rb.normal(0, 45, n) - 50; k = np.hypot(x - Q[0][0], y - Q[0][1]) > 14; x, y = x[k], y[k]; n = len(x)
        hz = G.h(x, y); stadt.kisten(g, x, y, rb.uniform(3.5, 6, n), rb.uniform(3, 5, n), rb.uniform(0, 3.1, n), hz - 2, hz + rb.uniform(3, 5.5, n), (np.array([0.80, 0.74, 0.62])[None] * rb.uniform(0.85, 1.08, n)[:, None]).astype(np.float32))
        self.m_bet = R.mesh(g); self.grab = (Q[0][0] + 95, Q[0][1] - 20, float(G.h(Q[0][0] + 95, Q[0][1] - 20)) + 2)
        self.pk = KG.Punkte(Wt, 16); self.menge = KG.Punkte(Wt, 900); r = np.random.default_rng(5)
        k = np.sort(r.integers(int(np.searchsorted(s, self.s_kamm)) + 20, len(P) - 4, 900)); d = Q[np.minimum(k + 1, len(Q) - 1), :2] - Q[k, :2]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        lat = r.uniform(5, 16, 900) * r.choice([-1, 1], 900); x = Q[k, 0] - d[:, 1] * lat; y = Q[k, 1] + d[:, 0] * lat
        self.mg = np.stack([x, y, G.h(x, y) + 1.2], 1); self.mg_s = s[k]
        # Lupe: Jesus vorn, Juenger dahinter (Figuren im Ursprung, Blick +x); ein paar Pilger am Rand
        g = Geo(); innen.put(g, KG.jesus_figur(walk=0.18), 0, 0, 0, 0)
        for i, (x, y) in enumerate([(-1.3, 0.75), (-1.5, -0.7), (-2.6, 0.1), (-3.0, 1.2), (-3.2, -1.1), (-4.3, 0.5), (-4.6, -0.6), (-5.6, 1.0), (-5.9, -0.2), (-6.9, 0.6), (-7.2, -0.9), (-8.3, 0.0)]):
            innen.put(g, KG.pilger_figur(i, 1.62 + 0.03 * (i % 5), walk=0.1 + 0.17 * i), x, y, 0, 0.0)
        for i, (x, y, a) in enumerate([(1.5, 4.6, -1.9), (0.2, 5.2, -1.5), (-2.5, -5.0, 1.4), (-3.6, -5.4, 1.7), (-6.5, 5.0, -1.2)]): innen.put(g, KG.pilger_figur(i + 2, frau=i % 2 == 1), x, y, 0, a)
        self.m_grp = R.mesh(g)
        # Staub-Schwarm auf der Karte: Versatz (Grad) und Verzug je Punkt
        self.sw = r.normal(0, 1.0, (900, 2)); self.sw_lag = r.uniform(0.05, 1.3, 900); self.sw_r = r.uniform(0.3, 1.0, 900) ** 0.6

    # ---------------------------------------------------------------------------------------------------
    def ort(self, s):
        Q, S_ = self.Q, self.s; return np.array([np.interp(s, S_, Q[:, k]) for k in range(3)])

    def gruppe_s(self, ta):
        """Bogenlaenge der Spitze: gestern Bethanien -> Kamm (297,9) -> Fuss der Treppe (313,0); heute morgen Treppe -> Tor -> Hof."""
        if ta < 316.5:
            return float(np.interp(ta, [295.0, 295.6, 297.9, 305.6, 313.0], [0.0, 0.0, self.s_kamm, self.s_kamm + 0.42 * (self.s_fuss - self.s_kamm), self.s_fuss]))
        return float(np.interp(ta, [318.3, 320.6, 322.3, 326.3, 330.0], [self.s_fuss - 30, self.s_tor - 8, self.s_tor + 32, self.s_tor + 48, self.s_tor + 62]))

    def reise(self, ta):
        T = [k[0] for k in REISE]; i = int(np.clip(np.searchsorted(T, ta, "right") - 1, 0, len(T) - 2)); u = ease(ramp(ta, T[i], T[i + 1]))
        return (REISE[i][1] + (REISE[i + 1][1] - REISE[i][1]) * u, REISE[i][2] + (REISE[i + 1][2] - REISE[i][2]) * u)

    def landkarte(self, o, ta):
        ka = 1.0 - ramp(ta, 286.5, 287.6)
        if ka <= 0: return 0.0
        v = _mix(V0, V1, ease(ramp(ta, 255.3, 257.0))); v = _mix(v, V2, ease(ramp(ta, 278.1, 280.3))); v = _mix(v, V3, ease(ramp(ta, 283.0, 285.4)))
        im, px = self.W.karte.bild(*v); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        nah = ramp(ta, 255.6, 257.0) * (1 - ramp(ta, 278.1, 279.4)); weit = 1 - nah; sued = ramp(ta, 283.4, 285.2); QS = drei.QS
        def name(lo, la, s, a, col=TEXT, size=22, seite="r", r=4.5, dy=-12, dx=12, sp=2.0):
            q = px(lo, la); o.dot(q, r, col, a * ka); o.text((q[0] + (dx if seite == "r" else -dx), q[1] + dy), s, "Inter-Bold.otf", size, col, a * ka, "l" if seite == "r" else "r", sp)
        # Namen der Landschaft
        q = px(35.38, 33.03); o.text(q, "GALILEE", "Inter-Bold.otf", 40, TEXT, ka * ramp(ta, 249.9, 250.5) * weit * (1 - ramp(ta, 281.5, 283.0)), "m", 10.0)
        q = px(35.07, 32.98); o.text(q, "GALILEE", "Inter-Bold.otf", 34, TEXT_DIM, ka * nah * 0.9, "m", 12.0)
        q = px(35.59, 32.80); o.text(q, "SEA OF", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0); o.text((q[0], q[1] + 20), "GALILEE", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0)
        q = px(35.60, 32.30); o.text(q, "JORDAN", "Inter-Medium.otf", 16, (120, 150, 195), ka * ramp(ta, 279.6, 280.4) * (1 - sued), "l", 2.0)
        q = px(35.42, 31.50); o.text(q, "DEAD SEA", "Inter-Medium.otf", 15, (120, 150, 195), ka * weit * (1 - nah) * (1 - sued) * (1 - ramp(ta, 254.5, 255.5) * (1 - ramp(ta, 279.6, 280.4))), "r", 2.0)
        q = px(35.0, 31.62); o.text(q, "JUDAEA", "Inter-Bold.otf", 30, TEXT_DIM, ka * ramp(ta, 279.6, 280.4) * (1 - sued) * 0.9, "m", 10.0)
        # 100 km: Jerusalem – Nazareth (Luftlinie ~ 103 km)
        a = pulse(ta, 251.3, 256.0, 0.2, 0.8)
        if a > 0:
            A_, B_ = px(*J), px(*NAZ); KG.strich(o, [A_, B_], ease(ramp(ta, 251.4, 252.8)), AMBER, 3.0, a * ka, luecke=7)
            m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a2 = a * ka * ramp(ta, 252.3, 252.8); o.plate((m[0] + 22, m[1] - 26, m[0] + 196, m[1] + 26), 0.9 * a2); o.text((m[0] + 38, m[1] - 17), "≈ 100 KM", "Inter-Bold.otf", 28, AMBER, a2, "l", 1.5, shadow=False)
        name(*J, "JERUSALEM", (1 - nah), AMBER, 26, r=6, seite="l" if sued > 0.5 else "r", dy=-30, dx=14, sp=2.5)   # wie das letzte Bild von k03
        name(*NAZ, "NAZARETH", ramp(ta, 254.8, 255.2) * (1 - ramp(ta, 281.5, 283.0)), TEXT, 24 + 4 * nah, seite="l", r=5.5)
        for i, (s, lo, la, se) in enumerate(DOERFER): name(lo, la, s, nah * ramp(ta, 256.4 + 0.15 * i, 257.0 + 0.15 * i) * 0.85, TEXT_DIM, 17, seite=se, r=3.2, dy=-10)
        # Schwarm: erst Dutzende, dann Tausende
        b = np.array(px(*self.reise(ta))); ab = ramp(ta, 254.9, 255.3) * (1 - ramp(ta, 279.0, 280.4))
        n = int(np.interp(ta, [260.8, 261.6, 263.6, 265.6, 270.5], [0, 14, 60, 420, 900])); aS = ka * (1 - ramp(ta, 278.3, 279.8))
        if n > 0 and aS > 0:
            rad = np.interp(ta, [260.8, 263.6, 265.6, 270.5], [10, 16, 34, 58]); lay = o._layer(); d = ImageDraw.Draw(lay); c = (*AMBER, int(215 * aS))
            for i in range(n):
                q = px(*self.reise(ta - self.sw_lag[i])); x = (q[0] + self.sw[i, 0] * rad * self.sw_r[i] * 0.55) * QS; y = (q[1] + self.sw[i, 1] * rad * self.sw_r[i] * 0.55) * QS; rr = 1.9 * QS
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=c)
            o.im.alpha_composite(lay)
        # der Weg nach Sueden: Jordantal – Jericho (282,4) – Bethanien (286,4)
        a = ka * ramp(ta, 280.6, 281.0)
        if a > 0:
            Pp = KG.glatt([px(*q) for q in SUED]); e = KG.strich(o, Pp, ease(ramp(ta, 281.0, 282.4)), BT, 4.0, a)
            P2 = KG.glatt([px(*q) for q in [JER, (35.40, 31.83), (35.32, 31.79), BET]]); e2 = KG.strich(o, P2, ease(ramp(ta, 285.6, 286.4)), BT, 4.0, a)
            b = np.array(e2 or e or b); ab = max(ab, a)
            name(*JER, "JERICHO", ramp(ta, 282.3, 282.6), TEXT, 26, r=5.5)
            a2 = a * pulse(ta, 283.3, 286.6, 0.2, 0.3)
            if a2 > 0:
                A_, B_ = px(*JER), px(*J); KG.strich(o, [A_, B_], ease(ramp(ta, 283.4, 284.3)), AMBER, 3.0, a2, luecke=7); m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a3 = a2 * ramp(ta, 283.9, 284.3)
                o.plate((m[0] - 80, m[1] - 70, m[0] + 80, m[1] - 22), 0.9 * a3); o.text((m[0], m[1] - 62), "≈ 25 KM", "Inter-Bold.otf", 26, AMBER, a3, "m", 1.5, shadow=False)
            name(*BET, "BETHANY", ramp(ta, 285.7, 286.0), TEXT, 24, r=5.0, dy=10)
        if ab > 0:
            o.dot(tuple(b), 13 + 3 * math.sin(ta * 5), BT, ab * ka * 0.25); o.dot(tuple(b), 8.0, BT, ab * ka, outline=(240, 246, 255))
            a = ka * pulse(ta, 258.5, 267.6, 0.3, 0.5)
            if a > 0:
                o.line([(b[0] - 8, b[1] - 10), (b[0] - 60, b[1] - 64)], BT, 2.0, a * 0.9); w = 318
                o.plate((b[0] - 60 - w, b[1] - 90, b[0] - 60, b[1] - 38), 0.9 * a); o.text((b[0] - 60 - w + 18, b[1] - 81), "JESUS OF NAZARETH", "Inter-Bold.otf", 26, BT, a, "l", 1.5, shadow=False)
            a = ka * pulse(ta, 276.6, 279.0, 0.3, 0.5)                                               # "... wanted to make him king"
            if a > 0: o.plate((b[0] - 62, b[1] - 128, b[0] + 62, b[1] - 80), 0.9 * a); o.text((b[0], b[1] - 119), "KING?", "Inter-Bold.otf", 26, AMBER, a, "m", 3.0, shadow=False)
        a = ka * pulse(ta, 270.2, 278.2, 0.3, 0.5); KG.tafel(o, "5,000", "followed him out into the wilderness", a, gross=56)
        KG.quelle(o, "AS TOLD IN THE GOSPELS  ·  MARK 6  ·  JOHN 6" if ta < 276.4 else "JOHN 6:15", a)
        o.text((1824, 1036), "TODAY'S COASTLINES  ·  ROUTES SCHEMATIC", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9 * ramp(ta, 249.5, 250.2), "r", 1.5)
        return ka

    def kamera(self, ta):
        b = self.bet; kp = self.W.kp
        return KG.fahrt([(249.2, (1180, -385, 0, 4000, 286, 60, 38)), (286.5, (1180, -385, 0, 4000, 286, 60, 38)), (290.8, (1800, -560, 0, 1700, 288, 40, 37)), (295.0, (2050, -660, -20, 1150, 290, 31, 36)),
                         (298.2, (1050, -80, 60, 1200, 284, 25, 34)), (302.5, (700, 80, 50, 900, 278, 23, 35)), (307.0, (470, 150, 30, 640, 274, 22, 36)), (312.6, (270, 40, 22, 430, 271, 23, 36)),
                         (316.5, (235, 0, 30, 400, 270, 27, 36)), (320.2, (190, -8, HOF, 340, 271, 36, 36)), (323.0, (172, -14, HOF, 290, 272, 46, 36)), (326.3, (165, -20, HOF, 270, 273, 52, 36)), (328.0, (163, -22, HOF, 265, 273, 53, 36))], ta)

    def frame(self, t):
        Wt = self.W; R = self.R; ta = A0 + t; cam = self.kamera(ta); Eo, xo = self.Eo, self.xo
        sg = self.gruppe_s(ta); gp = self.ort(sg); v = self.ort(sg + 2.0) - self.ort(sg - 2.0); ang = math.atan2(v[1], v[0])
        aL = pulse(ta, 322.0, 326.3, 0.4, 0.2); L1 = None
        if aL > 0:
            M = innen.place(gp[0], gp[1], HOF + 0.03, ang)
            def extra(hell): hell(2.1); R.draw(self.m_grp, M=M); hell(1.0)
            L1 = Wt.lupenbild(KG.lupencam((gp[0] + math.cos(ang) * -1.2, gp[1] + math.sin(ang) * -1.2, HOF), 90 - math.degrees(ang) + 180 - 20 + 8 * ramp(ta, 322.0, 326.3), 6.0, 8.5, 1.0, fov=26), t, extra=extra, volk=False)
        sold = max(pulse(ta, 312.3, 316.6, 0.5, 1.2), 0.0)
        hell = Wt.bild(cam, t, sold=sold)
        R.draw(self.m_bet)
        a = pulse(ta, 292.6, 296.0, 0.3, 0.8)
        if a > 0: Wt.marke(self.grab, 9.0, BERN, emis=a)
        # 3 km: Bethanien – Tempel
        a = pulse(ta, 287.5, 294.6, 0.3, 0.8); R.line(self.l_3km, BERN, 2.2, a, emis=2.0, dash=45.0, to=ease(ramp(ta, 287.7, 288.9)), depth="vorn", vor=0.3)
        a = pulse(ta, 295.0, 314.6, 0.6, 1.0); R.line(self.l_str, KG.BLAU, 2.4, a * 0.55, emis=1.8, depth="vorn", vor=0.05, to=float(np.clip(sg / self.s_fuss, 0, 1)))
        d = float(np.linalg.norm(cam.eye - gp))
        # die Menge saeumt den Weg (305,6–312), Lichter gehen auf, wenn die Spitze naht
        aM = pulse(ta, 305.0, 314.8, 0.3, 1.2)
        if aM > 0:
            k = self.mg_s < sg + 110 + 300 * ramp(ta, 305.6, 308.0); gr = np.clip((sg + 110 + 300 * ramp(ta, 305.6, 308.0) - self.mg_s) / 60, 0, 1) * d * 0.0042
            self.menge.draw(self.mg[k], gr[k] * 0.8, BERN, emis=0.5 * aM)
        # Jesus (gross, blau) und zwoelf dahinter
        aG = max(pulse(ta, 294.8, 314.6, 0.4, 1.2), ramp(ta, 318.3, 318.9))
        if aG > 0:
            ab = max(1.6, d * 0.011); P = [gp + np.array([0, 0, 0.4])]; G = [max(2.2, d * 0.0105)]
            for i in range(12):
                q = self.ort(max(0.0, sg - ab * (1.4 + 0.75 * i))); w = self.ort(max(0.0, sg - ab * (1.4 + 0.75 * i)) + 1.0) - q; n = np.array([-w[1], w[0]]) / max(1e-6, math.hypot(w[0], w[1]))
                P.append(q + np.array([*(n * ab * 0.42 * (1 if i % 2 else -1)), 0.3])); G.append(max(1.2, d * 0.0058))
            self.pk.draw(np.array(P), np.array(G) * aG, KG.BLAU, emis=0.3)
        a = pulse(ta, 320.0, 326.3, 0.5, 0.1); R.line(Wt.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        Wt.schluss(cam, t)

        o = Overlay(cam); kp = Wt.kp
        b3 = (self.bet[0], self.bet[1], self.bet[2] + 12)
        KG.schild(o, b3, "BETHANY", pulse(ta, 287.2, 298.0, 0.4, 0.6), dx=-90, dy=-110, size=30, sub="≈ 3 KM from the temple" if ta >= 288.6 else None)
        KG.schild(o, (60.0, 0.0, HOF + 70), "THE TEMPLE", pulse(ta, 287.6, 296.0, 0.4, 0.6), dx=-80, dy=-90, size=24, fill=AMBER)
        KG.schild(o, (1000.0, -40.0, 92.0), "MOUNT OF OLIVES", pulse(ta, 296.6, 304.5, 0.4, 0.6), dx=-100, dy=100, size=26)
        KG.schild(o, self.grab, "THE TOMB", pulse(ta, 292.8, 296.0, 0.3, 0.6), dx=110, dy=-60, size=24, fill=AMBER)
        KG.quelle(o, "JOHN 11", pulse(ta, 290.6, 295.0, 0.3, 0.4))
        if aG > 0 and ta < 315:
            KG.schild(o, tuple(gp + np.array([0, 0, 2 + d * 0.012])), "JESUS", pulse(ta, 297.9, 312.0, 0.4, 0.6), dx=90, dy=-80, size=28, fill=BT, sub="on a donkey" if ta >= 299.2 else None, dot=False)
        KG.quelle(o, "ZECHARIAH 9:9", pulse(ta, 302.2, 307.2, 0.3, 0.5))
        KG.quelle(o, "MARK 11  ·  JOHN 12", pulse(ta, 307.6, 314.6, 0.3, 0.5))
        KG.schild(o, self.tor3, "EAST GATE", pulse(ta, 318.5, 322.0, 0.4, 0.5), dx=-60, dy=-120, size=24)
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 320.0, 326.3, 0.4, 0.2), dx=-110, dy=110, size=26, fill=AMBER, dot=False)
        if L1 is not None: KG.lupe(o, L1, (1330, 740), 200, o.cam.px(tuple(gp + np.array([0, 0, 2.0]))), aL, BT, "JESUS OF NAZARETH", "with twelve followers from Galilee", seite="u")
        self.landkarte(o, ta)
        gestern = 295.0 <= ta < 317.4
        KG.uhr(o, 0 if gestern else 1, ramp(ta, 250.3, 251.0), marke=(5, "PASSOVER", 1.0))   # k03 endet ohne Uhr
        if gestern: o.text((KG.UX0 - 14, KG.UY + 46), "YESTERDAY", "Inter-Bold.otf", 16, AMBER, ramp(ta, 295.0, 295.4), "l", 1.5, shadow=False)
        elif ta >= 317.4: o.text((KG.UX0 + KG.UDX, KG.UY + 46), "THIS MORNING", "Inter-Bold.otf", 16, AMBER, ramp(ta, 317.4, 317.8), "m", 1.5, shadow=False)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=1.0 - ramp(ta, 325.9, 326.3))

if __name__ == "__main__": run(Szene())
