"""w07 · Rache (7:46,6–8:37,4): zwei Tage spaeter ist das Dorf genommen, Oberst List ist tot – nach vier Tagen stehen von 3 000 Mann noch 725 –
Ende November ist jeder Vierte tot – fast jeder kennt einen, der im Zug neben ihm sass und nicht mehr da ist – wer einen Schuldigen sucht, findet ihn
gegenueber; drueben ist es nicht anders – der Kreislauf der Vergeltung – 30 Tage bis Heiligabend.
Zeiten = Sekunden der Aufnahme nach quellen/wortzeiten-178-614s.json. ta = t + A0."""
import math, datetime
import numpy as np
import drei, gemein as KG, platz, blase
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT

ROT, GRAU, KHAKI, HELL = KG.ROT_T, KG.FELDGRAU_T, KG.KHAKI_T, (206, 212, 224); STRASSE = (150, 160, 178)
K = KG.Karte1914
YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); MENIN = (3.121, 50.796); ZAND = (2.98, 50.812); BECE = (3.025, 50.853)
# Front bei Gheluvelt: vorher oestlich des Dorfs (ANGENOMMEN), nachher der Verlauf WESTFRONT aus w01_brief.py (Ausschnitt)
VOR = [(2.99, 50.96), (3.035, 50.90), (3.045, 50.845), (3.025, 50.80), (2.94, 50.74), (2.89, 50.69)]; NACH = [(2.99, 50.96), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.90, 50.74), (2.89, 50.69)]
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def c4(col, a): return (*col, int(round(255 * min(1.0, max(0.0, a)))))

class Szene:
    name = "w07_rache"; A0 = 466.6; DUR = 50.8; out = "w07_rache.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = platz.Feld(R); self.Ab = Ab = platz.Abteil(R); self.Z = platz.ZoomKarte(); self._k = {}; R.sonne(()); r = np.random.default_rng(725)
        n = len(F.P); bleibt = np.zeros(n, bool); bleibt[r.choice(np.delete(np.arange(n), F.i_wenzl), 724, replace=False)] = True; bleibt[F.i_wenzl] = True; self.bleibt = bleibt   # 725 stehen noch (Wenzl unter ihnen)
        self.weg_t = np.where(bleibt, 1e9, 474.7 + 1.75 * r.random(n)); weg = np.where(~bleibt)[0]; tot = r.choice(weg, 750, replace=False)                              # jeder Vierte: 750 Kreuze
        self.kreuz_t = np.full(n, 1e9); self.kreuz_t[tot] = 479.5 + 1.0 * r.random(750)
        fx, fy = platz.FELD; W = F.wenzl
        self.k_f = [(471.3, (fx, fy + 6.0, 0.0, 620.0, 6.0, 78.0, 38.0)), (474.0, (fx, fy + 4.0, 0.0, 175.0, 12.0, 44.0, 38.0)), (477.6, (fx - 2.0, fy + 2.0, 0.0, 150.0, 16.0, 38.0, 38.0)), (479.6, (W[0] + 4.0, W[1] + 8.0, 0.5, 58.0, 21.0, 23.0, 38.0)), (482.3, (W[0] + 2.0, W[1] + 5.0, 0.8, 40.0, 27.0, 15.0, 38.0))]
        ax, ay, az = Ab.mitte; w = Ab.wenzl
        self.k_a = [(481.8, (ax, ay, az + 0.05, 8.6, -9.0, 7.0, 38.0)), (486.5, (w[0], ay, az + 0.1, 6.6, -3.0, 5.0, 38.0)), (490.4, (w[0], ay, az + 0.12, 5.4, 3.0, 4.0, 38.0))]
        sx, sy = platz.SEITEN
        self.k_s = [(490.2, (sx - 4.0, sy, 1.2, 15.0, -26.0, 11.0, 38.0)), (495.2, (sx, sy + 1.0, 1.0, 27.0, 0.0, 20.0, 38.0)), (499.0, (sx + 1.5, sy + 1.0, 1.0, 25.0, 8.0, 18.0, 38.0)), (502.6, (sx + 5.5, sy, 1.1, 16.0, 26.0, 12.0, 38.0)),
                    (506.0, (sx, sy + 1.0, 1.0, 28.0, 0.0, 21.0, 38.0)), (517.5, (sx, sy + 1.0, 1.0, 25.5, 0.0, 20.0, 38.0))]

    def karte(self, u):
        """Nahkarte Gheluvelt (Ausschnitt wie am Ende von w05); u = 0..1: die Front rueckt ueber das Dorf nach Westen."""
        key = int(round(u * 30))
        if key not in self._k:
            u = key / 30.0; L = KG.glatt([(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u) for a, b in zip(VOR, NACH)], 3)
            def extra(d, P, k):
                for S in ([YPERN, GHEL, MENIN], [ZAND, GHEL, BECE]): d.line([tuple(q) for q in P(S)], fill=c4(HELL, 0.7), width=int(round(3.4 * k)), joint="curve")
                for S in ([YPERN, (2.987, 50.873)], [BECE, (2.987, 50.873)], [ZAND, (3.008, 50.765)], [YPERN, (2.897, 50.765)]): d.line([tuple(q) for q in P(S)], fill=c4(STRASSE, 0.5), width=int(round(2.4 * k)))
                d.line([tuple(q) for q in P(L)], fill=c4(ROT, 1.0), width=int(round(4.0 * k)), joint="curve")
                for q, r_ in ((YPERN, 6.5), (GHEL, 6.0), (ZAND, 3.0), (BECE, 3.0)): p = P(q)[0]; d.ellipse((p[0] - r_ * k, p[1] - r_ * k, p[0] + r_ * k, p[1] + r_ * k), fill=c4(HELL, 1.0), outline=c4((10, 15, 25), 1.0), width=int(2 * k))
            self._k[key] = self.Z.bild(2.994, 50.829, 0.335, {}, extra=extra)
        return self._k[key]

    def frame(self, t):
        ta = t + self.A0; R, F, Ab = self.R, self.F, self.Ab; t = ta
        if t < 482.0:
            F.licht(); cam = KG.fahrt(self.k_f, t); da = 1.0 - np.clip((t - self.weg_t) / 0.9, 0.0, 1.0); kz = np.clip((t - self.kreuz_t) / 0.6, 0.0, 1.0); kz = kz * kz * (3 - 2 * kz)
            F.bild(cam, t, da, kz, fog=0.0010 + 0.0030 * (1 - ramp(t, 471.3, 473.6)))
        elif t < 490.3:
            Ab.licht(); cam = KG.fahrt(self.k_a, t); Ab.bild(cam, ramp(t, 488.7, 489.9))
        else:
            F.licht(); cam = KG.fahrt(self.k_s, t); F.seiten_bild(cam, t, fog=0.0016)
        o = Overlay(cam)
        # ---- 466,6–472,4 Karte: das Dorf ist genommen, Oberst List ist tot
        ka = 1 - ramp(t, 471.5, 472.6)
        if ka > 0:
            im, px = self.karte(ease(ramp(t, 467.4, 468.7))); im = im.convert("RGBA"); im.putalpha(int(round(255 * ka))); o.im.alpha_composite(im); o.used = True; kc = platz.KartenCam(px); o.cam = kc
            q = px(*YPERN); platz.marke(o, (q[0] - 14, q[1] - 18), "YPRES", 20, HELL, ka, "r"); q = px(*GHEL); o.dot((q[0] + 12, q[1] + 10), 8.5, AMBER, ka, outline=(255, 255, 255)); platz.marke(o, (q[0] + 26, q[1] + 30), "WENZL", 18, AMBER, ka, "l")
            KG.schild(o, (*GHEL, 0), "GHELUVELT", ka * auf(t, 466.8, 469.3, 0.3), 80, -80, 30, TEXT, sub="TAKEN" if t > 468.0 else None)
            KG.schild(o, (GHEL[0] + 0.004, GHEL[1] - 0.003, 0), "† COLONEL LIST", ka * ramp(t, 469.6, 470.0), 90, -80, 30, HELL, sub="REGIMENT COMMANDER"); o.cam = cam
        # ---- 472,4–481,9 Acker: 3 000 -> 725, jeder Vierte
        if 472.0 < t < 482.0:
            n = int((self.weg_t > t).sum()); fertig = t > 476.5
            KG.tafel(o, f"{n:,}", "STILL STANDING" if fertig else "MEN", auf(t, 473.2, 478.3, 0.3), breite=300, gross=44)
            KG.schild(o, F.wenzl, "WENZL", auf(t, 476.7, 478.5, 0.3), 110, -90, 28, AMBER)
            KG.tafel(o, "1 IN 4", "DEAD BY THE END OF NOVEMBER", auf(t, 479.6, 481.9, 0.3), gross=44)
        # ---- 482–490,3 im Zug
        if 482.0 <= t < 490.3:
            KG.tafel(o, "ON THE TRAIN", "OCTOBER", auf(t, 485.3, 488.6, 0.3)); KG.schild(o, Ab.wenzl, "WENZL", auf(t, 486.4, 489.9, 0.3), 120, -150, 28, AMBER)
        # ---- 490,3–513,6 zwei Seiten, der Kreislauf
        if t >= 490.3:
            L = cam.px(F.s_links); Rr = cam.px(F.s_rechts)
            a = auf(t, 494.0, 496.6, 0.3)                                                    # der Schuldige: gegenueber
            if a > 0:
                u = ease(ramp(t, 494.0, 495.0)); x0, x1 = L[0] + 40, Rr[0] - 40; y = (L[1] + Rr[1]) / 2 - 10; xe = x0 + (x1 - x0) * u
                blase.fein(o, x0 - 20, y - 30, x1 + 30, y + 30, lambda d, P: (d.line([P(x0, y), P(xe, y)], fill=c4(ROT, a), width=int(6 * P.k)), d.polygon([P(xe + 22, y), P(xe - 4, y - 15), P(xe - 4, y + 15)], fill=c4(ROT, a))))
            KG.schild(o, (F.s_rechts[0] + 0.8, F.s_rechts[1] + 8.4, 1.8), "THE ENGLISH SIDE", auf(t, 499.0, 503.6, 0.3), 70, -90, 28, KHAKI)
            ua, ub = ease(ramp(t, 505.2, 506.5)), ease(ramp(t, 507.1, 508.4)); a = ramp(t, 505.1, 505.4) * (1 - ramp(t, 513.5, 514.0))
            if a > 0 and ua > 0:                                                             # Kreislauf: zwei Pfeile, ein Licht laeuft ruhig um
                cx, cy = (L[0] + Rr[0]) / 2, (L[1] + Rr[1]) / 2 - 30; rx = (Rr[0] - L[0]) / 2 - 30; ry = rx * 0.50; lauf = ramp(t, 508.6, 509.4); ph = ((t - 505.2) / 3.4) % 1.0
                def E(w): return (cx - math.cos(w) * rx, cy - math.sin(w) * ry)                # w = 0: links, pi: rechts (oben herum), 2 pi: wieder links (unten herum)
                def ring(d, P):
                    for (w0, w1, u_) in ((0.10, math.pi - 0.16, ua), (math.pi + 0.10, 2 * math.pi - 0.16, ub)):
                        if u_ <= 0: continue
                        we = w0 + (w1 - w0) * u_; Wl = np.linspace(w0, we, 60); d.line([P(*E(w)) for w in Wl], fill=c4(ROT, 0.95 * a), width=int(7 * P.k), joint="curve")
                        p = np.array(E(we)); v = np.array(E(we + 0.01)) - p; v /= np.linalg.norm(v); nn = np.array((-v[1], v[0])); d.polygon([P(*(p + v * 26)), P(*(p - v * 4 + nn * 16)), P(*(p - v * 4 - nn * 16))], fill=c4(ROT, a))
                    if lauf > 0:
                        for j in range(14):
                            w = 2 * math.pi * (ph - j * 0.012); wm = w % (2 * math.pi)
                            if (0.10 < wm < math.pi - 0.16) or (math.pi + 0.10 < wm < 2 * math.pi - 0.16): q = P(*E(w)); rr = (9.0 - j * 0.45) * P.k; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=(255, 214, 200, int(255 * a * lauf * (1 - j / 14.0))))
                blase.fein(o, cx - rx - 40, cy - ry - 40, cx + rx + 40, cy + ry + 40, ring, ss=2)
        # ---- 513,7–517,4 Zeitstrahl: 30 Tage bis Heiligabend
        za = ramp(t, 513.6, 514.1)
        if za > 0:
            o.plate((-10, -10, 1930, 1090), 0.86 * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 513.9, 514.8)); stand = 115.0 * u; d0 = datetime.date(1914, 8, 1); xs = x0 + (x1 - x0) * stand / 145.0
            o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(x0, y), (xs, y)], AMBER, 6.0, za)
            for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
                xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
            o.dot((x0, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 26, HELL, za, "m", 2.0)
            o.dot((x1, y), 9, HELL, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, HELL, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
            a = za * ramp(t, 514.6, 514.9); blase.fein(o, xs - 14, y - 14, xs + 14, y + 14, lambda d, P: d.ellipse((*P(xs - 10, y - 10), *P(xs + 10, y + 10)), fill=c4(AMBER, za), outline=c4((255, 255, 255), za), width=int(2 * P.k)))
            o.text((xs, y + 64), "24 NOVEMBER", "Inter-Bold.otf", 26, AMBER, a, "m", 2.0)
            o.text((960, 300), f"{int(round(145 - stand))}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 470), "DAYS", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)
        fade = KG.blende(t, self.A0, self.A0 + self.DUR, 0.3)
        for c in (482.0, 490.3): fade *= 1.0 - max(0.0, 1.0 - abs(t - c) / 0.3)
        return R.end(o.im if o.used else None, bloom=0.4, thr=1.0, vig=0.38, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
