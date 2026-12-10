"""k01 – Montagmorgen im Tempel (0:00–1:25,3). Drehbuch Nr. 1–5: Totale, Kaiphas, Soldaten auf den Daechern, das Gewand in der Antonia,
dreimal Rom, Passah (Karte Aegypten), 100 000 unter den Soldaten.
python3 code/k01_montag.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Renderer, Cam, Overlay, Geo, run, ramp, pulse, campath, ease, ROOT, AMBER, RED, TEXT, TEXT_DIM, QS, W, H
import stadt
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante, kisten, oktaeder
import k_gemein as KG

A0, A1 = 0.0, 85.3          # Zeiten aus der TONSPUR gemessen (Wortzeiten); das Transkript laeuft ab 0:36 rund 2 s nach
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

class Szene:
    name = "k01"; DUR = A1 - A0; out = "k01_montag.mp4"

    def __init__(self):
        self.R = R = Renderer(); KG.licht(R); self.S = S = stadt.Stadt(R); S.schatten(); G = S.G
        T = Rahmen((0, 0), TA); self.kp = kp = (*T.P(161.6, -24.0), HOF + 3.0)                      # Kaiphas: Ostkante der Terrasse um den inneren Bezirk (Morgensonne), ueber dem Hof
        g = Geo(); w = (0.96, 0.95, 0.90)                                                            # weisses Leinen (am Werktag kein Ornat – der liegt in der Antonia)
        kisten(g, kp[0], kp[1], 0.30, 0.22, TA, kp[2], kp[2] + 1.52, w, 1.6); oktaeder(g, np.array([kp[0]]), np.array([kp[1]]), kp[2] + 1.66, 0.15, 0.16, (0.70, 0.55, 0.42), 0.6)
        kisten(g, kp[0], kp[1], 0.17, 0.17, TA, kp[2] + 1.76, kp[2] + 1.90, w, 1.6)
        self.m_kp = R.mesh(g)
        a = np.linspace(0, 2 * math.pi, 49); self.l_kp = R.lines(np.stack([kp[0] + 2.4 * np.cos(a), kp[1] + 2.4 * np.sin(a), np.full(49, kp[2] + 0.12)], 1))
        # Pilger auf den Wegen zur Stadt (bewegt)
        r = np.random.default_rng(3); self.wege = []
        for L, n in zip(stadt.WEGE[:6] + [stadt.TAL_STRASSE[::-1]], (800, 520, 640, 640, 300, 520, 520)):
            P, u = KG.weg(L, 4.0); k = u <= 1500.0; P, u = P[k], u[k]
            self.wege.append((P, u, r.uniform(0, u[-1], n), r.normal(0, 1.5, n), r.uniform(0.9, 1.4, n)))
        nw = sum(len(w_[2]) for w_ in self.wege); pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]])
        self.wt = pal[r.integers(0, len(pal), nw)]; g = Geo(); kisten(g, 0.0, 0.0, 0.30, 0.22, 0.0, 0.0, 1.5, (1, 1, 1)); oktaeder(g, np.array([0.0]), np.array([0.0]), 1.64, 0.15, 0.16, (0.8, 0.62, 0.5))
        self.m_w = R.mesh(g, instances=np.zeros((nw, 7), np.float32))
        # Lichter der Menge (100 000 als Lichter): ein Punkt ueber jeder Figur
        g = Geo(); v = S.volk; kisten(g, v[:, 0], v[:, 1], 0.13, 0.13, 0.0, HOF + 1.95, HOF + 2.2, (1.0, 0.74, 0.34), 3.0); self.m_li = R.mesh(g)
        g = Geo(); sd = S.sold                                                                       # rote Marken ueber den Soldaten (der Reihe nach)
        for i in range(len(sd)): kisten(g, sd[i:i + 1, 0], sd[i:i + 1, 1], 0.55, 0.55, 0.0, sd[i:i + 1, 2] + 2.3, sd[i:i + 1, 2] + 3.4, (1.0, 0.25, 0.2), 7.0)
        self.m_rm = R.mesh(g); self.rm_n = len(g.data()) // len(sd)
        # Antonia: Umriss (rot) – Dachkante und Fuss
        N, Ln = kante(NW, NO); FE = HOF + 10.0; HA = FE + 40 * ELLE; self.N = N; self.HA = HA
        ek = [(-6, 0.5), (114, 0.5), (114, 45), (-6, 45)]
        self.l_ant = R.lines([np.array([[*N.P(x, y), z] for x, y in ek + ek[:1]]) for z in (HA + 0.4, HOF + 0.5)] + [np.array([[*N.P(x, y), HOF + 0.5], [*N.P(x, y), HA + 0.4]]) for x, y in ek])
        self.ant = (*N.P(54, 22), HA + 6)
        # sein Weg zur Festung: Terrasse -> um den inneren Bezirk -> Hof -> Treppe an der Nordhalle
        wp = [kp, (*T.P(168, -24), HOF + 0.5), (*T.P(170, 62), HOF + 0.5), (*T.P(60, 66), HOF + 0.5), (*N.P(70, -40), HOF + 0.5), (*N.P(30, -18), HOF + 0.5), (*N.P(30, -3), HOF + 8), (*N.P(30, 6), FE + 0.6)]
        self.wegp, _ = KG.weg(wp, 2.0); self.l_weg = R.lines(self.wegp)
        # roter Ring: Dachkanten der Hallen
        B = 30 * ELLE; HS = 25 * ELLE; rg = []
        for a_, b_ in [(NO, NW), (NW, SW), (SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        Rs, Ls = kante(SW, SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)]))
        self.l_ring = R.lines(rg)
        # dreimal Rom: Boegen Palast -> Kaiphas, Antonia -> Kaiphas; Muenzen auf der Strasse nach Westen
        pal_ = (-676.0, -300.0, float(G.h(-676, -300)) + 30); self.pal = pal_
        self.l_amt = R.lines(KG.bogen(pal_, (kp[0], kp[1], kp[2] + 3), 150)); self.l_kleid = R.lines(KG.bogen(self.ant, (kp[0], kp[1], kp[2] + 3), 90))
        P, u = KG.weg([(-610, -230), (-742, -215)] + stadt.WEGE[2][1:], 4.0); self.steuer = (P, u); nm = 90
        g = Geo(); kisten(g, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 1.0, (1.0, 0.72, 0.27), 1.6); self.m_mz = R.mesh(g, instances=np.zeros((nm, 7), np.float32)); self.nm = nm
        self.karte = KG.Karte()
        d_ = S.sold[:, :2] - np.array(kp[:2]); w_ = np.degrees(np.arctan2(d_[:, 0], d_[:, 1])); k_ = int(np.argmin(np.abs(w_ - 58) + np.hypot(d_[:, 0], d_[:, 1]) * 0.05))
        self.sold_lab = (float(S.sold[k_, 0]), float(S.sold[k_, 1]), float(S.sold[k_, 2]) + 2.0)       # ein Soldat im Nordosten: dort haengt das Schild im Blick des Kaiphas
        # Rauch ueber dem Altar: Ballen steigen auf, werden groesser und duenner
        g = Geo(); stadt.kugeln(g, np.array([0.0]), np.array([0.0]), np.array([0.0]), np.array([1.0]), np.array([0.9]), np.array([[0.74, 0.72, 0.70]], np.float32), seg=10, ringe=7)
        self.nr = 340; self.m_rk = R.mesh(g, instances=np.zeros((self.nr, 7), np.float32)); rr = np.random.default_rng(11); self.r_ph = rr.random(self.nr); self.r_xy = rr.normal(0, 1.0, (self.nr, 2)); self.r_g = rr.uniform(0.85, 1.2, self.nr)
        self.altar = (*T.P(81.4 - 38 * ELLE, 0), HOF + 11.5)
        g = Geo(); kisten(g, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 1.0, (1.0, 0.72, 0.27), 3.0); self.m_pk = R.mesh(g, instances=np.zeros((1, 7), np.float32))

    # ---------------------------------------------------------------------------------------------------
    def walker(self, t):
        G = self.S.G; out = []
        for (P, u, s0, lat, v) in self.wege:
            s = (s0 - v * t) % u[-1]                                                 # zur Stadt hin (Wege sind von der Stadt weg angelegt)
            x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1]); i = np.clip(np.searchsorted(u, s), 1, len(u) - 1); d = P[i] - P[i - 1]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
            x = x - d[:, 1] * lat; y = y + d[:, 0] * lat
            sc = 1.5 * np.clip(s / 12.0, 0, 1) * np.clip((u[-1] - s) / 40.0, 0, 1)   # am Tor und am fernen Ende klein werden (kein Springen)
            out.append(np.stack([x, y, G.h(x, y) + 0.3, sc], 1))
        return np.concatenate([np.concatenate(out), self.wt], 1)

    def rauch(self, t):
        u = (self.r_ph + t / 34.0) % 1.0; ax, ay, az = self.altar                                    # ein Ballen braucht 34 s bis oben
        x = ax - 34 * u ** 1.6 + self.r_xy[:, 0] * (0.8 + 4 * u); y = ay + 10 * u ** 1.6 + self.r_xy[:, 1] * (0.8 + 4 * u); z = az + 2 + 150 * u ** 1.05
        rad = (4.2 + 6.5 * u ** 0.8) * self.r_g * np.clip(u / 0.03, 0, 1) * np.clip((1 - u) / 0.35, 0, 1) ** 0.6
        gr = (0.42 + 0.62 * u ** 0.7)[:, None] * np.ones(3)[None]; return np.concatenate([np.stack([x, y, z, rad], 1), gr], 1)

    def landkarte(self, o, ta):
        """Drei kurze Blicke auf die Landkarte: Pilgerwege (0:06), Rom (0:56), Aegypten (1:11). Gibt die Deckkraft zurueck."""
        J = (35.23, 31.78)
        k1 = pulse(ta, 6.2, 14.9, 0.6, 0.7); k2 = pulse(ta, 53.3, 57.2, 0.6, 0.5); k3 = pulse(ta, 69.2, 74.5, 0.6, 0.6); ka = max(k1, k2, k3)
        if ka <= 0: return 0.0
        def auf(im):
            im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        def ort(px, lo, la, name, a, col=TEXT, size=24, dx=14, dy=-30, anchor="l", r=5):
            q = px(lo, la); o.dot(q, r, col, a); o.text((q[0] + dx, q[1] + dy), name, "Inter-Bold.otf", size, col, a, anchor, 2.5)
        def mischen(A, B, u): return [a + (b - a) * u for a, b in zip(A, B)]
        if k1 > 0:                                                                 # Stueck fuer Stueck: das Land – Aegypten – Syrien – Rom
            V = (34.6, 31.9, 5.2); VA = (32.9, 31.3, 10.5); VB = (33.6, 33.0, 15.5); VC = (24.6, 36.3, 35.0)
            v = mischen(V, VA, ease(ramp(ta, 8.5, 9.2))); v = mischen(v, VB, ease(ramp(ta, 9.85, 10.45))); v = mischen(v, VC, ease(ramp(ta, 10.85, 11.6)))
            im, px = self.karte.bild(v[0], v[1], v[2]); auf(im)
            for i, (lo, la) in enumerate(((35.57, 32.88), (35.30, 32.70), (34.76, 32.05), (35.45, 31.86), (35.10, 31.53), (34.90, 32.50), (35.9, 32.3), (34.47, 31.5))):     # aus dem ganzen Land
                KG.strich(o, [px(lo, la), px(*J)], ramp(ta, 6.8 + 0.1 * i, 7.9 + 0.1 * i), AMBER, 2.4, k1 * 0.9)
                o.dot(px(lo, la), 3.4, AMBER, k1 * ramp(ta, 6.8 + 0.1 * i, 7.1 + 0.1 * i))
            for nm, L, t0, lab, off in (("EGYPT", [(29.9, 31.2), (32.5, 30.9), (34.3, 31.2), J], 9.1, (30.6, 30.2), (0, 0)),
                                        ("SYRIA", [(36.16, 36.2), (36.5, 34.6), (36.0, 33.0), J], 10.25, (37.6, 35.0), (0, 0)),
                                        ("ROME", [(12.5, 41.9), (15.2, 38.6), (16.5, 36.6), (24.5, 34.3), (33.5, 32.4), J], 11.2, (12.5, 41.9), (16, -40))):
                P = KG.glatt([px(*q) for q in L]); KG.strich(o, P, ease(ramp(ta, t0, t0 + 0.9)), AMBER, 3.0, k1, luecke=7)
                q = px(*lab); a = k1 * ramp(ta, t0 - 0.05, t0 + 0.3)
                if nm == "ROME": o.dot(q, 5.5, AMBER, a)
                o.text((q[0] + off[0], q[1] + off[1]), nm, "Inter-Bold.otf", 30, TEXT, a, "l" if nm == "ROME" else "m", 6.0)
            ort(px, *J, "JERUSALEM", k1, AMBER, 26, r=6)
            o.text((96, 1000), "TODAY'S COASTLINES  ·  ROUTES SCHEMATIC", "Inter-Medium.otf", 16, TEXT_DIM, k1 * 0.9, "l", 1.5)
        elif k2 > 0:                                                               # "... belongs to Rome": die Linie ist unten, wenn er "Rome" sagt (56,0)
            im, px = self.karte.bild(24.4, 36.6, 35.0 - 1.0 * ramp(ta, 53.3, 57.2)); auf(im)
            P = KG.glatt([px(*q) for q in [(12.5, 41.9), (15.2, 38.6), (16.5, 36.6), (24.5, 34.3), (33.5, 32.4), J]])
            a = k2 * ramp(ta, 53.7, 54.1); q = px(*J); o.dot(q, 7, TEXT, a); o.text((q[0] - 18, q[1] + 16), "JUDAEA", "Inter-Bold.otf", 34, TEXT, a, "r", 4.0)
            KG.strich(o, P, ease(ramp(ta, 54.4, 55.9)), RED, 4.0, k2)
            gr = 40 + 8 * pulse(ta, 55.9, 56.9, 0.15, 0.5); ort(px, 12.5, 41.9, "ROME", k2 * ramp(ta, 54.2, 54.5), RED, gr, dx=18, dy=-54, r=8)
            a = k2 * ramp(ta, 55.9, 56.2); o.dot(q, 7, RED, a); o.text((q[0] - 18, q[1] + 60), "ROMAN PROVINCE SINCE AD 6", "Inter-Bold.otf", 20, RED, a, "r", 2.0)
            o.text((96, 1000), "TODAY'S COASTLINES", "Inter-Medium.otf", 16, TEXT_DIM, k2 * 0.9, "l", 1.5)
        else:                                                                      # "... freed the Jews from slavery in Egypt" (Egypt 73,5)
            im, px = self.karte.bild(32.7, 30.6, 10.5 - 0.7 * ramp(ta, 69.2, 74.5)); auf(im)
            q = px(30.3, 29.5); o.text(q, "EGYPT", "Inter-Bold.otf", 46, TEXT, k3 * ramp(ta, 69.8, 70.3), "m", 10.0)
            q = px(31.2, 31.75); o.text(q, "NILE DELTA", "Inter-Medium.otf", 18, TEXT_DIM, k3 * ramp(ta, 69.8, 70.3), "m", 2.0)
            q = px(32.0, 26.9); o.text(q, "NILE", "Inter-Medium.otf", 18, (110, 140, 185), k3 * ramp(ta, 69.8, 70.3), "l", 2.0)
            P = KG.glatt([px(*q) for q in [(31.4, 30.6), (32.9, 29.9), (34.3, 30.0), (35.3, 30.9), J]])
            KG.strich(o, P, ease(ramp(ta, 71.3, 73.4)), AMBER, 3.5, k3, luecke=8); o.dot(tuple(P[0]), 6, AMBER, k3 * ramp(ta, 70.6, 71.0))
            ort(px, *J, "JERUSALEM", k3 * ramp(ta, 73.2, 73.6), AMBER, 28, r=7)
            o.text((96, 1000), "TODAY'S COASTLINES  ·  THE ROUTE OF THE EXODUS IS NOT KNOWN", "Inter-Medium.otf", 16, TEXT_DIM, k3 * 0.9, "l", 1.5)
        return ka

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2); au = (kp[0], kp[1], kp[2] + 1.72); K0 = (-40, -60, 40, 1250, 316, 12, 32)
        if ta < 10.0: return campath([(0.0, K0), (14.0, (-20, -50, 42, 700, 312, 16, 33))], ta)           # Einstieg; ab 6,2 liegt die Landkarte darueber
        if ta < 36.4:                                                                                      # EINE Fahrt: Einstiegsbild – schnell nach vorn – im Bogen um ihn – in seine Augen – Blick ueber die Daecher – hinauf
            return KG.fahrt([(10.0, K0), (14.7, K0), (18.2, (*kz, 330, 292, 24, 34)), (21.2, (*kz, 170, 215, 30, 36)), (24.2, (*kz, 80, 128, 42, 36)),
                             (25.8, KG.blick((au[0], au[1], au[2] + 12), 112, 14, fov=38)), (27.1, KG.blick(au, 104, -19, fov=40)),
                             (29.6, KG.blick(au, 82, -21, fov=40)), (32.2, KG.blick(au, 58, -19, fov=40)), (34.8, KG.blick(au, 32, -13, fov=39)), (36.4, KG.blick(au, 20, -9, fov=38)), (38.0, KG.blick(au, 16, -7, fov=38))], ta)
        if ta < 45.0:                                                                                      # aus seinen Augen hinauf in die Uebersicht (gerade Bahn nach Suedosten, ueber die Osthalle)
            E1 = drei.Cam((38, 112, 48), 560, -46, 36, 36); u = ease(ramp(ta, 36.4, 45.0)); u = u * u * (3 - 2 * u) if False else u
            ey = np.array(au) + (E1.eye - np.array(au)) * (u ** 1.6); az = 20 + (-46 - 20) * ease(ramp(ta, 36.8, 44.2)); el = -9 + (36 + 9) * ease(ramp(ta, 36.6, 44.0))
            d = 20 + 540 * u ** 1.6; return drei.Cam(KG.blick(ey, az, el, d)[:3], d, az, el, 38 - 2 * u)
        if ta < 55.3: return campath([(45.0, (38, 112, 48, 560, -46, 36, 36)), (55.3, (38, 118, 48, 590, -43, 37, 36))], ta)
        if ta < 71.8: return campath([(55.3, (-250, -150, 40, 1750, 346, 40, 34)), (64.0, (-235, -140, 40, 1650, 349, 40, 34)), (71.8, (-150, -95, 40, 1250, 351, 37, 34))], ta)
        return campath([(71.8, (40, -45, 42, 330, 300, 29, 36)), (85.3, (40, -20, 44, 430, 307, 36, 36))], ta)

    def frame(self, t):
        R = self.R; S = self.S; ta = A0 + t; kp = self.kp; P = R.prog
        cam = self.kamera(ta)
        # Schluss: erst alles dunkler ausser den Menschen (100 000), dann alles dunkel ausser den Soldaten
        dk = 1.0 - 0.72 * ramp(ta, 74.3, 75.6); vk = 1.0 - 0.78 * ramp(ta, 79.7, 80.7)               # Welt, Volk
        KG.licht(R); e0 = dict(R.env)
        if dk < 1.0:
            for k_ in ("sunCol", "skyCol", "gndCol"): R.env[k_] = tuple(v * dk for v in e0[k_])
            R.env["fogCol"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["fogCol"]); R.env["zenith"] = tuple(v * (0.35 + 0.65 * dk) for v in e0["zenith"])
        R.begin(cam, fog=0.00016)
        S.draw(volk=0.0, rauch=0.0)
        def hell_(f):
            for k_ in ("sunCol", "skyCol", "gndCol"): P[k_].value = tuple(v * f for v in e0[k_])
        hell_(vk); R.draw(S.m_volk, emis=1.0 + 0.5 * (1 - dk) * vk)                                    # die Menschen bleiben hell
        hell = max(pulse(ta, 31.4, 35.6, 0.4, 0.8), ramp(ta, 79.9, 80.9))                               # Soldaten: immer da, rot wenn von ihnen die Rede ist
        hell_(max(dk, hell)); R.draw(S.m_sold)
        if hell > 0:
            R.ctx.depth_func = "<="; R.draw(S.m_sold, emis=1.0 + 15.0 * hell, glow=(0.5 * hell, 0.05 * hell, 0.03 * hell)); R.ctx.depth_func = "<"
            if ta > 60: R.draw(self.m_rm, emis=hell, alpha=min(1.0, hell))
        hell_(dk); R.draw(R.instances(self.m_w, self.walker(t)))
        nah = float(np.linalg.norm(cam.eye - np.array(kp)))
        if nah > 9.0: R.draw(self.m_kp, emis=0.3 + 1.2 * ramp(ta, 16.5, 18.5))
        a = pulse(ta, 16.4, 25.2, 0.8, 0.8); R.line(self.l_kp, BERN, 2.6, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 46.5, 53.6, 0.8, 0.6), pulse(ta, 57.0, 64.5, 0.6, 0.8)) * 0.9; R.line(self.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 43.7, 53.6, 0.8, 0.6), pulse(ta, 61.0, 64.5, 0.5, 0.8)); R.line(self.l_ant, ROT, 2.6, a, emis=2.4, depth="vorn", vor=0.01)
        hin = ease(ramp(ta, 49.2, 50.7)); rueck = ease(ramp(ta, 51.9, 53.0)); a = pulse(ta, 47.2, 53.6, 0.4, 0.5); kopf = hin * (1 - rueck)   # "he has to go and collect them" 49,1-50,6 · "he hands them back" 52,0-52,9
        R.line(self.l_weg, BERN, 2.0, a * 0.45, emis=1.6, depth="vorn", vor=0.01); R.line(self.l_weg, BERN, 4.0, a, emis=2.4, to=kopf, depth="vorn", vor=0.012)
        if a > 0:
            q = self.wegp[int(round(kopf * (len(self.wegp) - 1)))]; R.draw(R.instances(self.m_pk, np.array([[q[0], q[1], q[2] + 0.5, 5.0, 1, 1, 1]], np.float32)), emis=a)
        a = ramp(ta, 80.0, 81.2); R.line(self.l_ring, ROT, 3.0, a * 0.9, emis=2.4, depth="vorn", vor=0.01)
        # dreimal Rom: "Rome takes the taxes" 57,2 · "Rome decides who gets to be high priest" 58,7 · "and Rome decides when he's allowed to get dressed" 61,1
        a = pulse(ta, 57.2, 64.6, 0.3, 0.8)
        if a > 0:
            Pm, u = self.steuer; s_ = (np.arange(self.nm) * (u[-1] / self.nm) + 22.0 * (ta - 57.2)) % u[-1]; x = np.interp(s_, u, Pm[:, 0]); y = np.interp(s_, u, Pm[:, 1])
            sc = 5.0 * a * np.clip(s_ / 40, 0, 1) * np.clip((u[-1] - s_) / 200, 0, 1) * (s_ < 60 + 420 * (ta - 57.2))
            R.draw(R.instances(self.m_mz, np.concatenate([np.stack([x, y, S.G.h(x, y) + 4, sc], 1), np.ones((self.nm, 3))], 1)))
        R.line(self.l_amt, ROT, 3.0, pulse(ta, 58.7, 64.6, 0.3, 0.8), emis=2.4, to=ramp(ta, 58.7, 59.8), depth="vorn", vor=0.01)
        R.line(self.l_kleid, ROT, 3.0, pulse(ta, 61.1, 64.6, 0.3, 0.8), emis=2.4, to=ramp(ta, 61.3, 62.4), depth="vorn", vor=0.01)
        a = ramp(ta, 74.5, 76.0) * (1 - ramp(ta, 79.7, 80.5))
        if a > 0: hell_(1.0); R.draw(self.m_li, emis=a)
        hell_(dk); ar = np.array(self.altar); ra = 0.42 * float(np.clip((np.linalg.norm(cam.eye - ar) - 140) / 120, 0, 1))      # Rauch zuletzt (durchscheinend)
        if ra > 0: m = R.instances(self.m_rk, self.rauch(t)); R.draw(m, depth_only=True); R.ctx.depth_func = "<="; R.draw(m, alpha=ra); R.ctx.depth_func = "<"

        o = Overlay(cam); G = S.G; hz = lambda p, dz=0: (p[0], p[1], float(G.h(p[0], p[1])) + dz)
        o.text((96, 930), "JERUSALEM", "Inter-Bold.otf", 44, TEXT, pulse(ta, 0.9, 6.2, 0.6, 0.5), "l", 6.0)
        o.text((98, 986), "MONDAY MORNING  ·  PASSOVER WEEK, AROUND AD 30", "Inter-Medium.otf", 20, TEXT, pulse(ta, 1.3, 6.2, 0.6, 0.5), "l", 2.0)
        o.tag((15, 0, 100), "THE TEMPLE", pulse(ta, 1.8, 6.2, 0.5, 0.5), dx=-90, dy=-110, size=26)
        kk = (kp[0], kp[1], kp[2] + 2.0)
        KG.schild(o, kk, "CAIAPHAS", pulse(ta, 19.5, 25.0, 0.4, 0.6), dx=110, dy=-150, size=36, fill=AMBER, sub="high priest" if ta >= 21.0 else None, dot=False)
        KG.schild(o, self.sold_lab, "ROMAN SOLDIERS", pulse(ta, 31.7, 35.8, 0.4, 0.5), dx=-200, dy=150, size=30, fill=RED, sub="armed, on the colonnade roofs" if ta >= 33.2 else None)
        o.picture("gewand", ta, 39.4, 46.6, where="l", width=430, y=120, caption="THE VESTMENTS  ·  AI ILLUSTRATION")
        KG.schild(o, self.ant, "ANTONIA FORTRESS", pulse(ta, 44.5, 53.6, 0.4, 0.5), dx=-110, dy=-70, size=30, fill=RED, sub="Roman garrison")
        KG.schild(o, kk, "CAIAPHAS", pulse(ta, 46.8, 53.6, 0.4, 0.5), dx=120, dy=-50, size=24, fill=AMBER, dot=False)
        m = self.wegp[int(len(self.wegp) * 0.5)]
        KG.schild(o, tuple(m), "7 DAYS BEFORE EACH FESTIVAL", pulse(ta, 47.3, 53.6, 0.4, 0.5), dx=-120, dy=150, size=26, fill=AMBER,
                  sub="he hands them back" if ta >= 51.9 else ("he has to collect them" if ta >= 49.1 else None), dot=False)
        Pm, u = self.steuer; q = Pm[np.searchsorted(u, 330)]
        KG.schild(o, hz(q, 6), "TAXES", pulse(ta, 57.6, 64.6, 0.25, 0.8), dx=-70, dy=-90, size=30, sub="go to ROME", subfill=RED)
        KG.schild(o, self.pal, "THE OFFICE", pulse(ta, 59.3, 64.6, 0.25, 0.8), dx=70, dy=130, size=30, sub="named by the ROMAN GOVERNOR", subfill=RED)
        KG.schild(o, self.ant, "THE VESTMENTS", pulse(ta, 62.0, 64.6, 0.25, 0.8), dx=90, dy=-90, size=30, sub="under ROMAN LOCK", subfill=RED)
        KG.schild(o, kk, "CAIAPHAS", pulse(ta, 57.4, 64.6, 0.4, 0.8), dx=110, dy=60, size=24, fill=AMBER, dot=False)
        a = ramp(ta, 74.6, 75.1) * (1 - 0.0); o.plate((70, 892, 640, 1024), 0.85 * a); o.text((96, 908), "≈ 100,000", "Inter-Bold.otf", 60, AMBER, a, "l", 3.0, shadow=False); o.text((98, 986), "PILGRIMS IN THE CITY FOR THE FESTIVAL", "Inter-Medium.otf", 20, TEXT, a, "l", 2.0, shadow=False)
        KG.schild(o, (-120, 60, HOF + 16), "ROMAN SOLDIERS", ramp(ta, 80.2, 80.8), dx=-70, dy=-130, size=30, fill=RED, sub="right above their heads" if ta >= 82.8 else None)
        self.landkarte(o, ta)
        # Uhr: "in four days" 12,4 · "it's Passover" 13,5 – kurz rot, damit der Blick nach oben geht; noch einmal bei "celebrate Passover" 68,1
        ua = ramp(ta, 12.1, 12.6); rot = max(pulse(ta, 12.4, 16.0, 0.3, 1.2), pulse(ta, 67.9, 69.6, 0.3, 0.8))
        KG.uhr(o, 1, ua, marke=(5, "PASSOVER", ramp(ta, 13.5, 13.9)), spanne=(1, 5, "4 DAYS", pulse(ta, 12.4, 19.0, 0.3, 1.0), ramp(ta, 12.4, 13.3)), rot=rot)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 0.0, 0.9))

if __name__ == "__main__": run(Szene())
