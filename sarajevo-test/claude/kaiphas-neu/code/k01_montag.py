"""k01 – Montagmorgen im Tempel (0:00–1:27,4). Drehbuch Nr. 1–5: Totale, Kaiphas, Soldaten auf den Daechern, das Gewand in der Antonia,
dreimal Rom, Passah (Karte Aegypten), 100 000 unter den Soldaten.
python3 code/k01_montag.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Renderer, Cam, Overlay, Geo, run, ramp, pulse, campath, ease, ROOT, AMBER, RED, TEXT, TEXT_DIM, QS, W, H
import stadt
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante, kisten, oktaeder
import k_gemein as KG

A0, A1 = 0.0, 87.4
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
        for L, n in zip(stadt.WEGE[:6] + [stadt.TAL_STRASSE[::-1]], (420, 260, 330, 330, 150, 260, 260)):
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
        self.karte = None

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

    def karte_bild(self):
        """Landkarte Aegypten – Judaea (Kuesten von heute, Natural Earth), einmal gezeichnet."""
        if self.karte is not None: return self.karte
        d = json.load(open(os.path.join(ROOT, "data", "karte-levante.json"))); lon0, lat0 = 33.2, 30.25; k = W * QS / 9.6; c = math.cos(math.radians(30.2))
        self.kpx = px = lambda lon, lat: ((lon - lon0) * c * k + W * QS / 2, (lat0 - lat) * k + H * QS / 2)
        im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im)
        for ring in d["land"]: dr.polygon([px(*p) for p in ring], fill=(33, 41, 56))
        for ring in d["land"]: dr.line([px(*p) for p in ring] + [px(*ring[0])], fill=(86, 102, 130), width=2 * QS)
        for ring in d["seen"]: dr.polygon([px(*p) for p in ring], fill=(9, 14, 25), outline=(86, 102, 130))
        for L in d["fluss"]: dr.line([px(*p) for p in L], fill=(64, 92, 132), width=2 * QS)
        dr.rectangle((0, 0, W * QS - 1, H * QS - 1), outline=(9, 14, 25), width=3 * QS)           # Schnittkante des Ausschnitts
        self.karte = im; return im

    def frame(self, t):
        R = self.R; S = self.S; ta = A0 + t; kp = self.kp
        kz = (kp[0], kp[1], kp[2] + 2)
        K = [(0.0, (-40, -60, 40, 1250, 316, 12, 32)), (15.0, (40, -30, 44, 500, 304, 21, 34)),
             (15.0, (*kz, 95, 186, 24, 36)), (27.0, (*kz, 68, 192, 22, 36)),                                # Schnitt auf "at the edge of that court": von Norden, er steht in der Morgensonne
             (31.5, (30, 10, 50, 400, 230, 30, 36)), (36.5, (20, 25, 50, 440, 238, 32, 36)),               # der Blick hebt sich: Hallen im Westen und Sueden
             (45.0, (-70, 225, 58, 340, 300, 24, 36)), (49.5, (-30, 175, 48, 390, 320, 42, 36)), (55.6, (-30, 170, 48, 410, 323, 43, 36)),
             (59.2, (-250, -150, 40, 1750, 346, 40, 34)), (66.2, (-235, -140, 40, 1650, 349, 40, 34)), (71.6, (0, -20, 40, 800, 353, 34, 34)),
             (76.6, (0, -20, 40, 780, 353, 34, 34)), (76.6, (40, -45, 42, 330, 300, 29, 36)), (87.4, (40, -20, 44, 430, 307, 36, 36))]
        cam = campath(K, ta); R.begin(cam, fog=0.00016)
        hell = max(pulse(ta, 30.2, 37.5, 0.3, 1.5), ramp(ta, 81.8, 83.0))                         # Soldaten leuchten
        ar = T_altar = np.array([*Rahmen((0, 0), TA).P(62, 8), HOF + 60]); dr = float(np.linalg.norm(cam.eye - ar))
        S.draw(soldaten=0.0, rauch=0.24 * float(np.clip((dr - 260) / 200, 0, 1)))                 # Rauch blendet aus, wenn die Kamera nah ueber dem Altar steht
        R.draw(R.instances(self.m_w, self.walker(t)))
        n_an = int(len(S.sold) * ramp(ta, 30.2, 35.6)) if ta < 60 else len(S.sold)      # die Soldaten erscheinen erst, als er hinaufsieht – der Reihe nach
        if n_an > 0: R.draw(S.m_sold, count=n_an * S.sold_n)
        if hell > 0 and n_an > 0:
            R.ctx.depth_func = "<="; R.draw(self.m_sold if False else S.m_sold, emis=1.0 + 15.0 * hell, count=n_an * S.sold_n, glow=(0.5 * hell, 0.05 * hell, 0.03 * hell)); R.ctx.depth_func = "<"
            R.draw(self.m_rm, emis=hell, alpha=min(1.0, hell), count=n_an * self.rm_n)
        R.draw(self.m_kp, emis=0.3 + 1.2 * ramp(ta, 16.5, 18.5))
        a = pulse(ta, 16.8, 30.0, 0.8, 1.2); R.line(self.l_kp, BERN, 2.6, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 59.0, 70.5, 0.8, 1.0) * 0.9, 0.0); R.line(self.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 44.0, 58.6, 0.8, 0.8), pulse(ta, 62.6, 70.5, 0.5, 1.0)); R.line(self.l_ant, ROT, 2.6, a, emis=2.4, depth="vorn", vor=0.01)
        hin = ramp(ta, 48.9, 52.4); rueck = ramp(ta, 52.9, 55.3); a = pulse(ta, 48.9, 56.2, 0.3, 0.8)           # hin: Linie waechst; zurueck: sie laeuft heim
        R.line(self.l_weg, BERN, 3.2, a, emis=2.2, to=hin * (1 - rueck) if rueck > 0 else hin, depth="vorn", vor=0.01)
        a = ramp(ta, 82.0, 83.5); R.line(self.l_ring, ROT, 3.0, a * 0.9, emis=2.4, depth="vorn", vor=0.01)
        # dreimal Rom
        a = pulse(ta, 59.2, 70.5, 0.4, 1.0)
        if a > 0:
            P, u = self.steuer; s = (np.arange(self.nm) * (u[-1] / self.nm) + 22.0 * (ta - 59.2)) % u[-1]; x = np.interp(s, u, P[:, 0]); y = np.interp(s, u, P[:, 1])
            sc = 5.0 * a * np.clip(s / 40, 0, 1) * np.clip((u[-1] - s) / 200, 0, 1) * (s < 60 + 260 * (ta - 59.2))
            R.draw(R.instances(self.m_mz, np.concatenate([np.stack([x, y, S.G.h(x, y) + 4, sc], 1), np.ones((self.nm, 3))], 1)))
        R.line(self.l_amt, ROT, 3.0, pulse(ta, 60.8, 70.5, 0.3, 1.0), emis=2.4, to=ramp(ta, 60.8, 62.2), depth="vorn", vor=0.01)
        R.line(self.l_kleid, ROT, 3.0, pulse(ta, 63.1, 70.5, 0.3, 1.0), emis=2.4, to=ramp(ta, 63.1, 64.4), depth="vorn", vor=0.01)
        a = ramp(ta, 77.0, 79.5)
        if a > 0: R.draw(self.m_li, emis=a * (1.0 + 0.0))

        o = Overlay(cam); G = S.G; hz = lambda p, dz=0: (p[0], p[1], float(G.h(p[0], p[1])) + dz)
        o.text((96, 930), "JERUSALEM", "Inter-Bold.otf", 44, TEXT, pulse(ta, 0.9, 8.5, 0.6, 0.8), "l", 6.0)
        o.text((98, 986), "MONDAY MORNING  ·  PASSOVER WEEK, AROUND AD 30", "Inter-Medium.otf", 20, TEXT_DIM, pulse(ta, 1.3, 8.5, 0.6, 0.8), "l", 2.0)
        o.tag((15, 0, 100), "THE TEMPLE", pulse(ta, 1.8, 13.5, 0.5, 0.8), dx=-90, dy=-110, size=24)
        o.tag((kp[0], kp[1], kp[2] + 2.0), "CAIAPHAS", pulse(ta, 19.3, 29.6, 0.4, 0.8), dx=90, dy=-110, size=30, fill=AMBER, sub="high priest" if ta >= 21.4 else None, dot=False)
        o.tag((-120, 60, HOF + 16), "ROMAN SOLDIERS", pulse(ta, 33.5, 39.0, 0.4, 0.8), dx=70, dy=-120, size=24, fill=RED, sub="on the colonnade roofs")
        o.tag(self.ant, "ANTONIA FORTRESS", max(pulse(ta, 45.4, 58.8, 0.4, 0.6), pulse(ta, 63.1, 70.5, 0.4, 1.0) * 0), dx=80, dy=-80, size=24, fill=RED, sub="Roman garrison")
        m = self.wegp[int(len(self.wegp) * 0.55)]
        o.tag(tuple(m), "7 DAYS BEFORE EACH FESTIVAL", pulse(ta, 48.9, 56.0, 0.4, 0.8), dx=-90, dy=90, size=22, fill=AMBER, dot=False)
        o.picture("gewand", ta, 40.6, 48.4, where="l", width=640, y=250, caption="THE HIGH PRIEST'S VESTMENTS", credit="AI illustration · not a photograph")
        P, u = self.steuer; q = P[np.searchsorted(u, 330)]
        o.tag(hz(q, 6), "TAXES", pulse(ta, 59.4, 70.5, 0.3, 1.0), dx=-60, dy=-80, size=24, fill=RED, sub="to Rome")
        o.tag(self.pal, "THE OFFICE", pulse(ta, 61.4, 70.5, 0.3, 1.0), dx=-70, dy=70, size=24, fill=RED, sub="high priests named by the governor")
        o.tag(self.ant, "THE VESTMENTS", pulse(ta, 63.6, 70.5, 0.3, 1.0), dx=80, dy=-70, size=24, fill=RED, sub="under Roman lock")
        o.tag((kp[0], kp[1], kp[2] + 2.0), "CAIAPHAS", pulse(ta, 59.6, 70.5, 0.4, 1.0), dx=90, dy=40, size=20, fill=AMBER, dot=False)
        a = ramp(ta, 77.2, 77.7); o.text((96, 912), "≈ 100,000", "Inter-Bold.otf", 56, AMBER, a, "l", 3.0); o.text((98, 986), "PILGRIMS IN THE CITY FOR THE FESTIVAL", "Inter-Medium.otf", 20, TEXT, a, "l", 2.0)
        o.tag((-120, 60, HOF + 16), "ROMAN SOLDIERS", ramp(ta, 83.0, 83.6), dx=-70, dy=-110, size=24, fill=RED)
        # Karte: Aegypten -> Jerusalem
        ka = pulse(ta, 71.5, 76.9, 0.7, 0.5)
        if ka > 0:
            im = self.karte_bild().convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True; px = lambda lo, la: tuple(v / QS for v in self.kpx(lo, la))
            o.text((px(30.3, 28.9)[0], px(30.3, 28.9)[1]), "EGYPT", "Inter-Bold.otf", 40, TEXT, ka * ramp(ta, 72.2, 72.8), "m", 8.0)
            a_, b_ = np.array(px(31.9, 30.55)), np.array(px(35.23, 31.78)); u_ = np.linspace(0, 1, 60)[:, None]; mid = (a_ + b_) / 2 + np.array([40, 210])
            C = (1 - u_) ** 2 * a_ + 2 * u_ * (1 - u_) * mid + u_ ** 2 * b_; n = max(2, int(60 * ramp(ta, 73.2, 75.6)))
            if ta > 73.2:
                for i in range(0, n - 1, 2): o.line([tuple(C[i]), tuple(C[i + 1])], AMBER, 3.0, ka)
            o.dot(tuple(a_), 5, AMBER, ka * ramp(ta, 72.6, 73.0)); o.dot(tuple(b_), 6, AMBER, ka * ramp(ta, 75.2, 75.7))
            o.text((b_[0] + 18, b_[1] - 34), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, ka * ramp(ta, 75.2, 75.7), "l", 3.0)
            o.text((96, 986), "TODAY'S COASTLINES  ·  THE ROUTE IS NOT KNOWN", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)
        # Uhr
        ua = ramp(ta, 11.0, 11.8)
        KG.uhr(o, 1, ua, marke=(5, "PASSOVER", ramp(ta, 13.4, 13.9)), spanne=(1, 5, "4 DAYS", pulse(ta, 11.9, 20.0, 0.3, 1.0), ramp(ta, 11.9, 13.3)))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 0.0, 0.9))

if __name__ == "__main__": run(Szene())
