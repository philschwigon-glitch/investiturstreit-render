"""w08 · Die Linie (8:37,4–10:06,0): die Front steht – Schuetzenloecher werden Graeben, Graeben eine Linie – das Regiment vor Messines,
1 400 Mann – Gefreiter Josef Wenzl, 2. Kompanie – sein Weg: Abloesung bei Nacht vom Dorf den Hang hinunter, Wasser, Lehm, Essen nur im Dunkeln,
3–4 Tage Graben / 4 Tage Dorf – was vor ihm liegt: Brustwehr, Draht, Gras, englischer Draht, ihre Brustwehr, ihr Graben – weniger als 100 m.
Zeiten = Sekunden der Aufnahme nach quellen/wortzeiten-178-614s.json. ta = t + A0. Schauplatz: stellung.py (Regen, Lehm, kein Schnee)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, stellung
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT, TEXT_DIM

ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
K = KG.Karte1914
YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); MESS = (2.897, 50.765)
ll = lambda p: (front.LON0 + p[0] / front.MX, front.LAT0 + p[1] / front.MY)
# Front bei Ypern Ende 1914: im Sueden die Linie des Modells (front._D), der Bogen um Ypern grob ergaenzt (Annahme)
BOGEN = [(2.89, 50.935), (2.955, 50.905), (2.985, 50.87), (2.965, 50.845), (2.925, 50.832)]
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
ZMAX = 4.75                                                                     # Karte von Ypern wird auf den Massstab des Gelaendebilds vergroessert

def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def name(o, xy, s, col=HELL, alpha=1.0, size=22):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def sm(t, a, b): return ease(ramp(t, a, b))

def fahrt(keys, t):
    """Kamerafahrt wie KG.fahrt, aber ohne Ueberschwingen (monotone Hermite-Kurve je Groesse; Abstand logarithmisch): zwischen weit
    auseinanderliegenden Schluesselbildern (5 m -> 700 m) taucht die Kamera sonst kurz in den Boden."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2)); h = np.diff(T)[:, None]; d = np.diff(V, axis=0) / h
    M = np.zeros_like(V); ok = d[:-1] * d[1:] > 0; w1 = 2 * h[1:] + h[:-1]; w2 = h[1:] + 2 * h[:-1]
    M[1:-1] = np.where(ok, (w1 + w2) / (w1 / np.where(ok, d[:-1], 1.0) + w2 / np.where(ok, d[1:], 1.0)), 0.0)
    hh = T[i + 1] - T[i]; u = (t - T[i]) / hh; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * hh * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * hh * M[i + 1]
    return Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])

class Szene:
    name = "w08_linie"; A0 = 517.4; DUR = 88.6; out = "w08_linie.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R, fein=False); self.S = S = stellung.Stellung(R, F); self.K = K(); self._k = {}; r = np.random.default_rng(8)
        P = S.P; wb = S.w_brust; uc = lambda v: float(S.uc(v)); ub = lambda v: float(S.ub(v)); mx, my = front.MESSINES
        self.k1 = [(517.4, (*P(uc(2.0), 2.0), 27.0, 62.0, 27.0, 38.0)), (523.2, (*P(uc(3.0), 3.0), 21.0, 68.0, 27.0, 38.0)), (527.6, (*P(uc(5.0), 5.0), 30.0, 74.0, 31.0, 38.0)), (529.3, (*P(0.0, 10.0), 130.0, 70.0, 40.0, 38.0)), (530.9, (*P(-20.0, 0.0), 1500.0, 60.0, 52.0, 38.0))]
        self.hoch = (mx + 489.0, my + 936.0, float(F.h(mx, my))); self.D0 = 1080 * 3.24 / (2 * math.tan(math.radians(19.0)))
        self.k2 = [(539.4, (*self.hoch, self.D0, 0.0, 90.0, 38.0)), (542.6, (*P(220.0, 160.0), 1500.0, 9.0, 58.0, 38.0)), (545.0, (*P(8.0, 12.0), 130.0, 16.0, 35.0, 38.0)), (546.8, (*wb, 6.4, 18.0, 23.0, 38.0)), (550.6, (*wb, 4.8, 18.0, 21.0, 38.0)),
                   (553.6, (*P(70.0, 12.0), 170.0, 48.0, 21.0, 38.0)), (556.3, (*P(450.0, 30.0), 620.0, 76.0, 9.0, 38.0)), (560.0, (*P(380.0, 30.0), 720.0, 78.0, 10.5, 38.0)), (562.7, (*P(60.0, 8.0), 170.0, 54.0, 18.0, 38.0)),
                   (564.8, (*wb, 7.0, 30.0, 24.0, 38.0)), (569.6, (*wb, 5.2, 18.0, 22.0, 38.0)), (571.6, (*P(uc(6.0) + 0.1, 5.8, -1.0), 6.6, 8.0, 27.0, 38.0)), (573.3, (*P(uc(6.4) + 0.3, 6.4, -0.9), 7.4, 5.0, 28.0, 38.0)),
                   (575.6, (*P(uc(7.0) + 3.0, 7.5, 0.3), 11.5, 0.0, 19.0, 38.0)), (578.6, (*P(uc(6.0) + 2.0, 6.5, 0.0), 14.0, -3.0, 23.0, 38.0)), (581.8, (*P(uc(4.5) - 0.8, 5.0, -0.4), 12.5, 1.0, 18.0, 38.0)),
                   (584.6, (*P(uc(5.0) - 2.6, 5.5, 0.2), 12.0, 0.0, 16.0, 38.0)), (586.5, (*P(uc(6.0) - 15.0, 6.0, 0.5), 19.0, 0.0, 17.0, 38.0)), (589.6, (*P(-45.0, 6.0, 0.0), 30.0, 0.0, 18.0, 38.0)),
                   (592.5, (*P(ub(6.0) + 15.0, 6.0, 0.5), 19.0, 0.0, 17.0, 38.0)), (594.1, (*P(ub(6.0) + 2.4, 6.0, 0.2), 13.0, 0.0, 16.0, 38.0)), (595.7, (*P(ub(6.0), 6.0, -0.5), 12.0, 0.0, 19.0, 38.0)),
                   (598.6, (*P(-45.0, 12.0), 150.0, 0.0, 31.0, 38.0)), (600.5, (*P(-45.0, 14.0), 170.0, 0.0, 34.0, 38.0)), (605.0, (*P(-45.0, 6.0), 700.0, 0.0, 58.0, 38.0))]
        self.regen = np.stack([r.uniform(-200, 2100, 520), r.uniform(0, 1300, 520), r.uniform(0.6, 1.0, 520)], 1)
        L = [ll(p) for p in F.dl]; self.linie = BOGEN + [p for p in L if 50.70 < p[1] < 50.826]                      # Frontlinie der Karte (Nord -> Sued)

    def karte(self, key):
        if key not in self._k:
            if key == "yp": self._k[key] = self.K.bild(2.93, 50.805, 0.42, {K.B: (HELL, 0.10), K.F: (HELL, 0.10)})
            else: self._k[key] = self.K.bild(5.3, 49.3, 11.6, {K.D: (GRAU, 0.75)}, fluesse=("Rhein", "Rhine"))
        return self._k[key]
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    def regnen(self, o, t, a):
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.regen
        y = (P[:, 1] + t * 1900.0 * P[:, 2]) % 1300.0 - 110.0; x = P[:, 0] + (y - 500.0) * 0.16
        for xx, yy, k in zip(x, y, P[:, 2]): L = 70.0 * k; d.line([(xx * QS, yy * QS), ((xx + L * 0.16) * QS, (yy + L) * QS)], fill=(205, 212, 224, int(70 * a * k)), width=max(1, int(1.6 * QS * k)))
        o.im.alpha_composite(lay); o.used = True

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        t = t + self.A0; R, S, F = self.R, self.S, self.F
        z = math.exp(math.log(ZMAX) * sm(t, 537.0, 539.4))                                                   # Vergroesserung der Ypern-Karte
        nacht = sm(t, 552.0, 555.0) * (1 - sm(t, 564.0, 566.6)) + sm(t, 572.9, 574.6) * (1 - sm(t, 579.6, 581.5))
        S.licht(nacht); punkt = None; kopf = None
        if t < 534.0:                                                                                        # 1 · freies Feld, die Maenner graben sich ein
            cam = fahrt(self.k1, t); S.bild(cam, s=t - 523.2, fertig=False, linie=sm(t, 528.8, 529.9), boden=sm(t, 528.2, 529.6), bildnr=int(round(t * 30)))
        else:
            cam = Cam(self.hoch, self.D0 * ZMAX / z, 0.0, 90.0, 38.0) if t < 539.4 else fahrt(self.k2, t)
            nah = float(np.clip((cam.dist - 30.0) / 70.0, 0, 1)); wa = sm(t, 559.6, 560.2) * nah * (1 - ramp(t, 564.6, 565.4)); pa = ramp(t, 560.6, 560.9) * nah * (1 - ramp(t, 564.6, 565.0)); pu = sm(t, 560.8, 564.2)
            if pa > 0: q = S.weg_ort(pu); punkt = (q[0], q[1], q[2] + 0.8, pa)
            tr = (46.0 + 1.15 * (t - 575.0), ramp(t, 573.3, 574.3) * (1 - ramp(t, 579.6, 580.6))) if 573.3 < t < 580.6 else None
            kopf = S.bild(cam, rutsch=sm(t, 570.6, 573.6), nacht=nacht, linie=float(np.clip((cam.dist - 180.0) / 500.0, 0, 1)) * (1 - ramp(t, 552.0, 553.0)), weg=sm(t, 559.6, 561.0), weg_a=wa, punkt=punkt, traeger=tr,
                          mass=auf(t, 598.0, 600.9, 0.4))
        o = Overlay(cam)
        ka1 = ramp(t, 530.2, 530.9) * (1 - ramp(z, 2.0, ZMAX)); ka2 = ramp(t, 600.5, 601.2)
        self.regnen(o, t, (1 - max(ka1, ka2)) * float(np.clip(1.25 - cam.dist / 500.0, 0.2, 1.0)) * (1 - 0.45 * nacht) * 0.9)
        # ---- 530,7–539 Karte: der Platz des Regiments in der Linie, 10 km suedlich von Ypern, vor Messines
        if ka1 > 0:
            im, px0 = self.karte("yp"); mp0 = np.array(px0(*MESS)); QS = drei.QS; c = mp0 + (np.array((960.0, 540.0)) - mp0) / z
            if z > 1.0005: w, h = 1920 * QS / z, 1080 * QS / z; im = im.resize(im.size, Image.BILINEAR, box=(c[0] * QS - w / 2, c[1] * QS - h / 2, c[0] * QS + w / 2, c[1] * QS + h / 2))
            px = lambda lo, la: tuple((np.array(px0(lo, la)) - c) * z + (960.0, 540.0)); self.lege(o, im, ka1); zt = ka1 * (1 - ramp(z, 1.0, 1.6))
            Lp = [px(*p) for p in self.linie]; KG.strich(o, Lp, 1.0, ROT, 4.0, ka1); q = px(2.925, 50.884); name(o, (q[0] + 120, q[1] - 14), "FRONT LINE", ROT, zt, 20)
            name(o, px(2.80, 50.80), "BRITISH", KHAKI, zt * 0.9, 22); name(o, px(3.03, 50.775), "GERMAN", GRAU, zt * 0.9, 22); name(o, px(3.06, 50.868), "BELGIUM", HELL, zt * 0.45, 20)
            yp, gp, mp = px(*YPERN), px(*GHEL), px(*MESS); o.dot(yp, 8, TEXT, ka1, outline=(255, 255, 255)); o.text((yp[0] - 18, yp[1] - 18), "YPRES", "Inter-Bold.otf", 30, TEXT, zt, "r", 2.5)
            a = zt * (1 - 0.5 * ramp(t, 532.4, 533.0)); o.dot(gp, 6, AMBER, a); o.text((gp[0] + 14, gp[1] - 34), "GHELUVELT", "Inter-Bold.otf", 21, AMBER, a, "l", 2.0)
            B = bez(gp, mp, -0.16); KG.strich(o, B, 1.0, AMBER, 3.0, ka1 * 0.35 * ramp(t, 530.8, 531.1)); e = KG.strich(o, B, sm(t, 530.9, 532.7), AMBER, 4.0, ka1)
            sek = [px(*p) for p in self.linie if 50.754 < p[1] < 50.777]; KG.strich(o, sek, 1.0, AMBER, 7.0, ka1 * ramp(t, 532.2, 532.8))                    # Abschnitt des Regiments (Breite angenommen)
            if e is not None: o.dot(e, 9, AMBER, ka1, outline=(255, 255, 255))
            a = zt * ramp(t, 532.8, 533.2); xm = yp[0] - 60; o.line([(xm, yp[1]), (xm, mp[1])], HELL, 2.0, a * 0.9)
            for yy in (yp[1], mp[1]): o.line([(xm - 9, yy), (xm + 9, yy)], HELL, 2.0, a * 0.9)
            ym = (yp[1] + mp[1]) / 2; o.plate((xm - 150, ym - 28, xm - 16, ym + 28), a); o.text((xm - 83, ym - 17), "10 KM", "Inter-Bold.otf", 30, TEXT, a, "m", 2.0, shadow=False)
            a = ka1 * ramp(t, 535.9, 536.3) * (1 - ramp(z, 2.4, 3.6)); o.plate((mp[0] + 20, mp[1] - 30, mp[0] + 232, mp[1] + 30), a); o.text((mp[0] + 38, mp[1] - 19), "MESSINES", "Inter-Bold.otf", 32, AMBER, a, "l", 2.5, shadow=False)
        # ---- 538,4–545,7 Staerke: 1 400 Mann – nicht einmal die Haelfte
        a = auf(t, 538.4, 545.8, 0.4)
        if a > 0:
            x0, y0, bw = 96.0, 968.0, 600.0; o.plate((70, 836, 800, 1024), 0.9 * a); o.text((x0, 850), "16TH BAVARIAN RESERVE INFANTRY REGIMENT", "Inter-Medium.otf", 20, HELL, a, "l", 1.5, shadow=False)
            a1 = a * ramp(t, 541.0, 541.4); o.text((x0, 884), "1,400 MEN", "Inter-Bold.otf", 44, AMBER, a1, "l", 2.0, shadow=False); o.text((x0 + 330, 904), "EARLY DECEMBER 1914", "Inter-Medium.otf", 21, TEXT, a * ramp(t, 539.6, 540.0), "l", 1.0, shadow=False)
            o.plate((x0, y0, x0 + bw, y0 + 24), a, fill=(22, 30, 44), border=(120, 134, 160), radius=3); f = 1400.0 / 3000.0 * sm(t, 540.9, 542.3)
            if f > 0.004: o.plate((x0, y0, x0 + bw * f, y0 + 24), a, fill=AMBER, border=AMBER, radius=3)
            o.text((x0 + bw + 14, y0 - 2), "3,000", "Inter-Bold.otf", 22, HELL, a, "l", 1.0, shadow=False); a2 = a * ramp(t, 543.2, 543.6); o.line([(x0 + bw / 2, y0 - 8), (x0 + bw / 2, y0 + 32)], TEXT, 2.5, a2); o.text((x0 + bw / 2 + 8, y0 + 28), "HALF", "Inter-Medium.otf", 17, TEXT, a2, "l", 1.5, shadow=False)
        # ---- 546–550,5 Gefreiter Josef Wenzl, 2. Kompanie
        KG.schild(o, S.wenzl, "LANCE CORPORAL JOSEF WENZL", auf(t, 546.9, 550.7), 130, -150, 30, AMBER, sub="2ND COMPANY")
        # ---- 550,7–581 sein Weg
        KG.tafel(o, "RELIEF", "AT NIGHT", auf(t, 554.3, 557.6))
        KG.schild(o, S.dorf, "MESSINES", auf(t, 556.0, 559.7), -90, -80, 30, TEXT)
        if punkt is not None: KG.schild(o, punkt[:3], "WENZL", punkt[3] * (1 - ramp(t, 563.5, 564.0)), 80, -70, 26, AMBER, dot=False)
        if kopf is not None: KG.schild(o, kopf, "FOOD CARRIERS", auf(t, 574.0, 576.2), 90, -90, 26, TEXT)
        a = auf(t, 576.0, 581.5, 0.4)
        if a > 0:                                                                                           # Takt: 3–4 Tage Graben, 4 Tage Dorf, wieder hinunter
            A_, B_ = np.array((740.0, 990.0)), np.array((1180.0, 900.0)); o.plate((560, 846, 1360, 1040), 0.9 * a); o.line([tuple(A_), tuple(B_)], (120, 134, 160), 4.0, a)
            u = sm(t, 578.0, 579.2) * (1 - sm(t, 580.1, 581.1)); q = A_ + (B_ - A_) * u; h1 = 1 - ramp(t, 577.9, 578.3) + ramp(t, 580.9, 581.2); h2 = ramp(t, 578.9, 579.3) * (1 - ramp(t, 580.1, 580.5))
            for (p, s1, s2, hh, an, dx) in ((A_, "3–4 DAYS", "TRENCH", h1, "r", -26), (B_, "4 DAYS", "VILLAGE", h2, "l", 26)):
                col = tuple(int(c0 + (c1 - c0) * hh) for c0, c1 in zip(HELL, AMBER)); o.dot(tuple(p), 7, (120, 134, 160), a); o.text((p[0] + dx, p[1] - 36), s1, "Inter-Bold.otf", 32, col, a, an, 2.0, shadow=False); o.text((p[0] + dx, p[1] + 6), s2, "Inter-Medium.otf", 20, TEXT, a, an, 2.0, shadow=False)
            o.dot(tuple(q), 11, AMBER, a, outline=(255, 255, 255))
        # ---- 581–600 was vor ihm liegt
        KG.schild(o, S.wenzl, "WENZL", auf(t, 581.9, 584.2), 110, -120, 26, AMBER)
        for (a0, a1, p, s, col, dx) in ((584.4, 586.0, S.p_wehr, "PARAPET", TEXT, -90), (586.1, 587.8, S.p_draht, "BARBED WIRE", TEXT, 90), (592.1, 593.7, S.p_bdraht, "BRITISH WIRE", KHAKI, 90), (593.8, 595.05, S.p_bwehr, "BRITISH PARAPET", KHAKI, 90), (595.1, 597.0, S.p_bgraben, "BRITISH TRENCH", KHAKI, 90)):
            KG.schild(o, p, s, auf(t, a0, a1, 0.25), dx, -110, 30, col)
        KG.schild(o, S.p_mass, "< 100 M", auf(t, 598.3, 600.9, 0.3), 0, -70, 40, AMBER, dot=False)
        # ---- 600,6–606 die ganze Front: 700 km – und hier weniger als 100 m
        if ka2 > 0:
            im, px = self.karte("wf"); self.lege(o, im, ka2); Lp = [px(*p) for p in WESTFRONT]; KG.strich(o, Lp, sm(t, 600.7, 602.0), ROT, 4.5, ka2)
            name(o, px(9.3, 50.6), "GERMANY", GRAU, ka2, 28); name(o, px(2.6, 48.3), "FRANCE", HELL, ka2 * 0.8, 28); name(o, px(4.9, 50.75), "BELGIUM", HELL, ka2 * 0.8, 19)
            q = px(2.75, 51.14); o.text((q[0] - 16, q[1] - 34), "NORTH SEA", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 600.8, 601.1), "r", 2.0); q = px(7.10, 47.45); o.text((q[0], q[1] + 16), "SWISS BORDER", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 601.8, 602.1), "m", 2.0)
            a = ka2 * ramp(t, 601.3, 601.7); q = px(4.5, 48.75); o.plate((q[0] - 120, q[1] + 30, q[0] + 120, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 44), "700 KM", "Inter-Bold.otf", 40, ROT, a, "m", 3.0, shadow=False)
            a = ka2 * ramp(t, 602.8, 603.2); q = px(*MESS); o.dot(q, 7 + 18 * (1 - ramp(t, 602.8, 603.8)), AMBER, a * 0.35); o.dot(q, 7, AMBER, a, outline=(255, 255, 255))
            o.line([(q[0] + 8, q[1] - 6), (q[0] + 70, q[1] - 60)], AMBER, 2.0, a); o.plate((q[0] + 70, q[1] - 100, q[0] + 300, q[1] - 22), a, border=AMBER); o.text((q[0] + 185, q[1] - 86), "< 100 M", "Inter-Bold.otf", 40, AMBER, a, "m", 2.0, shadow=False)
        fade = ramp(t, self.A0, self.A0 + 0.3) * (1 - ramp(t, self.A0 + self.DUR - 0.3, self.A0 + self.DUR))
        return R.end(o.im if o.used else None, bloom=0.45 + 0.25 * nacht, thr=1.0 - 0.15 * nacht, vig=0.35 + 0.12 * nacht, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
