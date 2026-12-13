"""a_brief (neue Machart ab 36,6 s: Schwandorf aus der Vogelperspektive mit Lupen; schwandorf.py + stadtleben.py). Sonst wie w01:
Der Brief (0:00–1:16,6): Unterstand an der Front – Karte nach Schwandorf – Josef Wenzel – Blick ueber die Brustwehr –
zurueck zum 1. August 1914 in Schwandorf – Mobilmachung – wie es dazu kam (Karte) – „THE ENEMY“.
Zeiten = Sekunden der Aufnahme (aus dem Ton gemessen: quellen/wortzeiten-0-100s.json)."""
import math, datetime
import numpy as np
from PIL import Image
import drei, gemein as KG, front, graben, schwandorf as SW, stadtleben as SL
from drei import Cam, Overlay, ramp, pulse, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224)
K = KG.Karte1914
FRONT_LL = (front.LON0 + front.UNTERSTAND[0] / front.MX, front.LAT0 + front.UNTERSTAND[1] / front.MY); SCHW = (12.109, 49.327)
# Westfront Ende 1914, grob (Kueste – Ypern – Arras – Noyon – Reims – Verdun – Vogesen – Schweizer Grenze); Naeherung, siehe annahmen-modell.md
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
STAEDTE = [(13.40, 52.52), (11.58, 48.14), (9.99, 53.55), (6.96, 50.94), (8.68, 50.11), (13.74, 51.05), (12.37, 51.34), (9.18, 48.78), (11.08, 49.45), (9.73, 52.37), (8.80, 53.08), (20.51, 54.71), (17.03, 51.11), (14.55, 53.43),
           (18.65, 54.35), (7.75, 48.58), (6.18, 49.12), (10.13, 54.32), (11.63, 52.13), (7.47, 51.51), (6.78, 51.23), (8.40, 49.01), (9.93, 49.79), (12.10, 49.02), (10.90, 48.37), (16.93, 52.41), (11.03, 50.98), (8.24, 50.08), (7.01, 51.46),
           (10.52, 52.27), (13.06, 52.40), (12.13, 54.09), (9.48, 51.31), (7.63, 51.96), (8.53, 52.03), (12.92, 50.83), (19.02, 50.26), (18.00, 53.12), (21.0, 53.78), (7.60, 50.36), (6.08, 50.78), (10.0, 48.40), (8.47, 49.49), (12.109, 49.327)]

def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def pfeil(o, P, anteil, col, breite=4.0, alpha=1.0, luecke=0.0):
    if anteil <= 0.02 or alpha <= 0.004: return
    P = np.asarray(P, float); e = KG.strich(o, P, anteil, col, breite, alpha, luecke); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); u = s[-1] * min(1.0, anteil)
    q = np.array((np.interp(max(0.0, u - 8.0), s, P[:, 0]), np.interp(max(0.0, u - 8.0), s, P[:, 1]))); d = np.array(e) - q; d /= max(1e-6, np.linalg.norm(d)); n = np.array((-d[1], d[0])); L = 5.0 * breite
    sp = np.array(e) + d * L * 0.55; a, b = np.array(e) - d * L * 0.45 + n * L * 0.5, np.array(e) - d * L * 0.45 - n * L * 0.5
    lay = o._layer(); from PIL import ImageDraw; ImageDraw.Draw(lay).polygon([tuple(v * drei.QS) for v in (sp, a, b)], fill=(*col, int(255 * alpha))); o.im.alpha_composite(lay); o.used = True
def name(o, xy, s, col=HELL, alpha=1.0, size=22):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)

class Szene:
    name = "a_brief"; A0 = 0.0; DUR = 76.2; out = "a_brief.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.S = S = SW.Schwandorf(R); self.L = SL.Stadtleben(S); self.G = G = graben.Graben(R, F); self.K = K(); self._k = {}; self._sonne = None; W = F.W
        bl = F.blatt_o; self.c_weit = ((F.x0, F.y0, F.z0), 320.0, 4.0, 33.0, 38.0); self.c_halb = (*W(1.76, 1.05, -0.84), 1.85, -75.0, 8.0, 38.0)   # c_weit nicht weiter hinaus: in grosser Hoehe flimmern Draht und Bodenkoernung
        # 0–9: Grossaufnahme der schreibenden Hand, Rueckfahrt bis zur Halbnahen von vorn; dann hinaus durch die Schnittflaeche und hoch
        self.k_a = [(0.0, (bl[0] + 0.05, bl[1] - 0.02, bl[2], 0.50, 90.0, 72.0, 38.0)), (2.8, (bl[0] + 0.04, bl[1] - 0.03, bl[2], 0.56, 84.0, 66.0, 38.0)), (5.3, (*W(1.98, 1.03, -1.10), 0.95, 42.0, 36.0, 38.0)),
                    (7.9, (*W(1.80, 1.04, -0.90), 1.75, -12.0, 13.0, 38.0)),
                    (9.6, (*W(1.9, 1.02, -1.0), 2.7, -45.0, 7.0, 38.0)), (11.0, (*W(2.2, 1.0, -1.2), 6.6, -22.0, 12.0, 38.0)), (12.0, (*W(0.0, 3.0, 0.0), 45.0, -6.0, 24.0, 38.0)), (12.8, (F.x0, F.y0, F.z0, *self.c_weit[1:])), (14.3, (F.x0, F.y0, F.z0, 2600.0, 0.0, 66.0, 38.0))]   # ruhig hinaus: Schwenk < ~16 Grad/s
        # 24,5–33: der 26. Dezember bei Tag – nah vor Wenzl und den Posten an der Brustwehr (von vorn, schraeg), dann zurueck und hoch, bis beide Linien zu sehen sind
        # (Blick ueber die Schulter nach Westen in die tiefe Sonne; dann EIN ruhiger Bogen: die Kamera kreist nach links und steigt, bis beide Linien zu sehen sind)
        g = G.wenzl; da = (math.sin(math.radians(252.0)), math.cos(math.radians(252.0)))
        self.k_e = [(24.4, (g[0] + da[0] * 5.0, g[1] + da[1] * 5.0, g[2] - 0.05, 7.3, 252.0, 3.0, 38.0)), (27.4, (g[0] + da[0] * 6.0, g[1] + da[1] * 6.0 - 1.0, g[2] - 0.4, 15.0, 241.0, 11.0, 38.0)),
                    (29.2, (F.x0 - 14.0, F.y0 - 6.0, F.z0, 70.0, 228.0, 26.0, 38.0)), (31.0, (F.x0 - 62.0, F.y0 - 5.0, F.z0, 190.0, 210.0, 42.0, 38.0)), (33.3, (F.x0 - G.ab / 2, F.y0, F.z0, 330.0, 190.0, 54.0, 38.0))]
        self.brit = G.p_brit; self.deut = G.p_deutsch
        P = S.markt; self.k_o = [(43.2, (*P(0.47), 165.0, 32.0, 38.0, 36.0)), (52.4, (*P(0.45), 135.0, 40.0, 36.0, 36.0))]; self.fl_o = KG.Kartenflug(SCHW, (SW.KERN[0], SW.KERN[1], 365.0), (7.6, 50.25), 13.5, (P(0.47), 165.0, 32.0, 38.0, 36.0), b_karte=(45000.0, 9000.0)); self.KF = {K.D: (GRAU, 0.55), K.B: (HELL, 0.25)}   # EINE Bewegung: aus der Karte hinab ueber die Stadt bis ueber den Markt (Vogelperspektive)
        tf = self.L.tafeln[1]; self.c_plakat = KG.lupencam((tf[0] + tf[3] * 0.4, tf[1] + tf[4] * 0.4, tf[2]), math.degrees(math.atan2(-tf[3], -tf[4])) + 14.0, 11.0, 9.5, 1.75, 24.0)
        b = self.L.wenzl_blick; self.c_wenzl = KG.lupencam(self.L.wenzl, math.degrees(math.atan2(-math.cos(b), -math.sin(b))) - 72.0, 7.0, 4.2, 0.95, 24.0)

    def l_plakat(self, t): return ramp(t, 44.3, 44.9) * (1 - ramp(t, 48.1, 48.7))
    def l_wenzl(self, t): return ramp(t, 48.8, 49.4) * (1 - ramp(t, 51.3, 51.9))
    # ------------------------------------------------------------------------------------------------ Karten (einmal gezeichnet, dann nur geblendet)
    def karte(self, key):
        if key not in self._k:
            D, A, RU, Fr, GB, S, B = K.D, K.A, K.RU, K.F, K.GB, K.S, K.B; fl = ("Rhein", "Rhine", "Donau", "Danube")
            if key in ("k1a", "k1b"): r = self.K.bild(7.6, 50.25, 13.5, {D: (GRAU, 0.55), B: (HELL, 0.25)}, bayern=1.0 if key == "k1b" else 0.0, fluesse=fl)
            elif key == "k3": r = self.K.bild(11.6, 51.2, 24.0, {D: (GRAU, 0.85)}, fluesse=fl)
            else:
                n = int(key[1:]); f = {}
                if n >= 1: f[A] = (GRAU, 0.6); f[S] = (HELL, 0.8)
                if n >= 2: f[RU] = (HELL, 0.7)
                if n >= 3: f[D] = (GRAU, 0.95)
                if n >= 4: f[Fr] = (HELL, 0.7)
                if n >= 5: f[B] = (HELL, 0.8)
                if n >= 6: f[GB] = (HELL, 0.7)
                if n >= 7: f.update({k: (ROT, 0.95) for k in (RU, Fr, GB, S, B)})
                r = self.K.bild(11.5, 50.2, 54.0, f)
            self._k[key] = r
        return self._k[key]
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R, F, G = self.R, self.F, self.G; lupe = None; an_front = t < 37.0; tag = 24.5 <= t < 37.0
        if an_front:
            if tag:
                G.licht()
                if self._sonne != "g": G.schatten(); self._sonne = "g"
                cam = KG.fahrt(self.k_e, t); G.bild(cam)
            else:
                if self._sonne: R.sonne(()); self._sonne = None
                if t < 16.0: cam = KG.fahrt(self.k_a, t)                                        # Wechsel zur Halbnahen erst unter der deckenden Karte
                else: u = ramp(t, 19.0, 24.5); cam = Cam(self.c_halb[:3], self.c_halb[3] - 0.18 * u, self.c_halb[4] + 3.0 * u, self.c_halb[5], 38.0)
                p = 0.125 + 0.019 * min(t, 9.0) + 0.006 * max(t - 9.0, 0.0)                                                            # bei 0 s steht „Liebe Eltern! Es klingt kaum g…“
                F.nachtlicht(1.0); F.bild(cam, t, innen=1.0, linie=ramp(t, 11.7, 12.5), schrift=p, fig=F.schreiber(0.40, p), breit=max(0.3, cam.dist * 0.0045), kerze=float(np.clip(0.42 + 0.2 * cam.dist, 0.5, 1.0)))
        else:
            S, Lb = self.S, self.L; S.licht(24.0, 225.0); tw = t - 30.0; zu = t - 31.0
            if self._sonne != "o": R.sonne([S.m_stadt, S.m_fein, Lb.m_klein], center=(SW.KERN[0], SW.KERN[1], 365.0), radius=520.0, soft=0.5); self._sonne = "o"
            for (ein, lc) in ((self.l_plakat(t), self.c_plakat), (self.l_wenzl(t), self.c_wenzl)):                       # Lupe zuerst (eigene Kamera), dann das Hauptbild
                if ein > 0.004: S.bild(lc, tw, fog=0.0002); Lb.bild(tw, zu); a_ = R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0); a_ = np.clip(a_.astype(np.float32) * (1.45 if lc is self.c_wenzl else 1.0), 0, 255).astype(np.uint8); h_, w_ = a_.shape[:2]; lupe = Image.fromarray(a_[:, (w_ - h_) // 2:(w_ - h_) // 2 + h_])
            fl = self.fl_o.stand(KG.sanft(ramp(t, 35.9, 43.2))) if t < 43.2 else None; cam = fl[0] if fl else KG.fahrt(self.k_o, t); S.bild(cam, tw); Lb.bild(tw, zu)
        o = Overlay(cam); px = None

        # ---- 0–12,6 Unterstand
        a = pulse(t, 7.9, 12.3, 0.4, 0.4)
        if a > 0: KG.tafel(o, "28 DECEMBER 1914", "AT THE FRONT · BELGIUM" if t >= 11.2 else None, a)
        # ---- 12,6–19,6 Karte: der Brief geht nach Schwandorf
        ka = ramp(t, 12.5, 13.3) * (1 - ramp(t, 19.2, 19.8))
        if ka > 0:
            b = ramp(t, 15.9, 16.6); im, px = self.karte("k1a"); im = im if b <= 0 else Image.blend(im, self.karte("k1b")[0], b); self.lege(o, im, ka)
            KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, ka); fp, sp = px(*FRONT_LL), px(*SCHW); B = bez(fp, sp, -0.06)
            o.dot(fp, 7, ROT, ka, outline=(255, 255, 255)); o.text((fp[0] - 16, fp[1] - 46), "THE FRONT", "Inter-Bold.otf", 24, ROT, ka * ramp(t, 13.5, 13.9), "r", 2.5)
            z = ease(ramp(t, 12.5, 14.1))                                                 # die Karte kommt aus dem Unterstand heraus: erst gross um den Frontpunkt in Bildmitte, dann ruhig auf ihren Platz
            if z < 1: KG.zoom(o, fp, math.exp(1.6 * (1 - z)), (960 + (fp[0] - 960) * z, 540 + (fp[1] - 540) * z))
            KG.weg(o, B, ease(ramp(t, 14.0, 15.6)), AMBER, ka); KG.ankunft(o, sp, t, 15.5, AMBER, ka)
            a = ka * ramp(t, 15.5, 15.8); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.plate((sp[0] + 14, sp[1] - 52, sp[0] + 236, sp[1] - 8), a * 0.9); o.text((sp[0] + 28, sp[1] - 44), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, a, "l", 2.5, shadow=False)
            bp = px(11.6, 48.55); name(o, (bp[0], bp[1]), "BAVARIA", AMBER, ka * ramp(t, 16.1, 16.5), 24)
            a = ka * ramp(t, 17.2, 17.6); m = bez(fp, sp, -0.06)[20]; o.plate((m[0] - 100, m[1] - 74, m[0] + 100, m[1] - 22), a); o.text((m[0], m[1] - 64), "≈ 700 KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
        # ---- 19,4–24,4 Josef Wenzel
        a = pulse(t, 21.2, 24.5, 0.35, 0.4)
        if a > 0: KG.tafel(o, "JOSEF WENZL", "18 YEARS OLD" if t >= 22.95 else None, a)
        # ---- 24,5–31 zwei Tage vorher: Blick ueber die Brustwehr
        a = pulse(t, 24.6, 31.0, 0.4, 0.5)
        if a > 0: KG.tafel(o, "26 DECEMBER 1914", "TWO DAYS EARLIER", a)
        if tag:
            a = pulse(t, 25.5, 28.6, 0.35, 0.4); KG.schild(o, G.wenzl, "WENZL", a, -90, -80, 26, AMBER)
            a = pulse(t, 28.7, 32.2, 0.4, 0.4); KG.schild(o, self.deut, "GERMAN LINE", a, 80, 60, 30, GRAU); KG.schild(o, self.brit, "BRITISH LINE", a * ramp(t, 30.3, 30.7), -250, -60, 30, KG.KHAKI_T)
        # ---- 32,4–37,9 zurueck: das Datum laeuft zum 1. August, der Weg des Briefs fuehrt nach Hause
        fl = self.fl_o.stand(KG.sanft(ramp(t, 35.9, 43.2))); ka = ramp(t, 32.5, 33.2) * ease(ramp(fl[1][2] * 111320.0 * self.fl_o.c, 2000.0, 3800.0))
        if ka > 0:
            im, px = self.karte("k1a") if t <= 35.9 else self.K.bild(*fl[1], self.KF, bayern=ramp(t, 36.2, 37.2), fluesse=("Rhein", "Rhine", "Donau", "Danube")); bm = fl[1][2] * 111320.0 * self.fl_o.c; q_ = px(*SCHW); KG.karte_legen(o, im, ramp(t, 32.5, 33.2) * ease(ramp(bm, 2000.0, 3800.0)), (q_[0], q_[1], 2000.0 / bm * 1920.0, fl[2])); ka = ka * (1 - ramp(t, 38.7, 39.2)); KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, ka * (1 - ramp(t, 33.6, 35.4))); fp, sp = px(*FRONT_LL), px(*SCHW); B = bez(fp, sp, -0.06)
            u = ease(ramp(t, 33.6, 36.0)); KG.strich(o, B, 1.0, AMBER, 3.0, ka * 0.45); q = KG.auf_weg(B, u); o.dot(q, 16, AMBER, ka * 0.28 * (1 - ramp(t, 35.9, 36.2))); o.dot(q, 8, AMBER, ka, outline=(255, 255, 255))
            KG.ankunft(o, sp, t, 35.9, AMBER, ka); o.dot(sp, 6, AMBER, ka); o.text((sp[0] + 16, sp[1] - 40), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
            d = datetime.date(1914, 12, 28) - datetime.timedelta(days=int(round(149 * u))); s = f"{d.day} {d.strftime('%B').upper()} 1914"
            kd = ramp(t, 32.5, 33.2) * (1 - ramp(t, 38.6, 39.4)); o.plate((760, 70, 1160, 142), kd); o.text((960, 86), s, "Inter-Bold.otf", 34, AMBER if u >= 1 else TEXT, kd, "m", 2.0, shadow=False)
        # ---- 37,8–52,4 Schwandorf, 1. August 1914
        if not an_front:
            a = pulse(t, 39.6, 44.2, 0.4, 0.4)
            if a > 0: KG.tafel(o, "SCHWANDORF", "SATURDAY, 1 AUGUST 1914", a)
            a = ramp(t, 41.0, 41.5) * (1 - ramp(t, 43.0, 43.6))
            if a > 0: S = self.S; KG.schild(o, S.p3(*SW.BLASTURM, 26.0), "BLASTURM", a * 0.9, 60, -50, 22, TEXT); KG.schild(o, S.turmuhr, "ST. JAKOB", a * 0.9, -60, -60, 22, TEXT); KG.schild(o, S.p3(-330.0, 480.0, 1.0), "NAAB", a * 0.9, -60, 50, 22, TEXT)
            if lupe is not None:
                if self.l_plakat(t) > 0.004: an = cam.px(self.L.tafeln[1][5]); KG.lupe(o, lupe, (1500, 340), 225, anker=(an[0], an[1]), titel="MOBILIZATION ORDERED", unter="POSTED ACROSS THE EMPIRE · 1 AUGUST", seite="l", ein=self.l_plakat(t), col=ROT)
                else: w_ = self.L.wenzl; an = cam.px((w_[0], w_[1], w_[2] + 1.0)); KG.lupe(o, lupe, (1500, 340), 205, anker=(an[0], an[1]), titel="JOSEF WENZL", unter="18 · SUMMER 1914", seite="l", ein=self.l_wenzl(t))
        # ---- 52,4–76,6 wie es dazu kam
        ka = ramp(t, 51.5, 52.1)
        if ka > 0:
            T = [56.7, 58.6, 60.25, 61.95, 65.3, 67.85, 71.2]; n = sum(1 for x in T if t >= x); im, px = self.karte(f"s{n}")
            if n > 0:
                b = ramp(t, T[n - 1], T[n - 1] + (2.6 if n == 7 else 0.5))
                if b < 1: im = Image.blend(self.karte(f"s{n - 1}")[0], im, b)
            self.lege(o, im, ka)
            sj = px(18.41, 43.86); a = ka * ramp(t, 52.2, 52.6); o.dot(sj, 5 + 16 * (1 - ramp(t, 52.2, 53.2)), AMBER, a * 0.4); o.dot(sj, 6, AMBER, a, outline=(255, 255, 255))
            a2 = a * (1 - ramp(t, 68.5, 69.3)); o.plate((sj[0] - 246, sj[1] + 10, sj[0] - 18, sj[1] + 88), a2); o.text((sj[0] - 230, sj[1] + 18), "SARAJEVO", "Inter-Bold.otf", 28, AMBER, a2, "l", 2.0, shadow=False); o.text((sj[0] - 230, sj[1] + 56), "28 JUNE 1914", "Inter-Medium.otf", 21, TEXT, a2, "l", 1.0, shadow=False)
            rot = ramp(t, 71.2, 73.8); mix = lambda c: tuple(int(x + (y - x) * rot) for x, y in zip(c, ROT))
            for (lo, la, s, t0, col, gr) in ((17.5, 47.3, "AUSTRIA-HUNGARY", 56.7, GRAU, 22), (20.9, 43.9, "SERBIA", 57.7, mix(HELL), 18), (30.0, 53.0, "RUSSIA", 58.6, mix(HELL), 28), (10.3, 51.4, "GERMANY", 60.25, GRAU, 26), (2.4, 46.9, "FRANCE", 61.95, mix(HELL), 26),
                                         (3.0, 51.85, "BELGIUM", 65.4, mix(HELL), 18), (-1.6, 52.9, "BRITAIN", 67.85, mix(HELL), 24)):
                p = px(lo, la); name(o, p, s, col, ka * ramp(t, t0, t0 + 0.4), gr)
            pf = lambda A, B_, h, t0, col, d=0.9, lu=0.0: pfeil(o, bez(px(*A), px(*B_), h), ease(ramp(t, t0, t0 + d)), col, 4.0, ka * (1 - 0.55 * ramp(t, 69.0, 70.0)) * (1 - ramp(t, 75.2, 76.0)), lu)
            pf((16.9, 47.6), (20.3, 44.9), 0.10, 57.2, GRAU)                              # Oesterreich geht gegen Serbien vor
            pf((27.5, 50.6), (21.6, 45.0), -0.12, 59.0, mix(HELL), lu=7.0)                # Russland stellt sich hinter Serbien
            pf((12.6, 51.6), (15.6, 48.6), 0.10, 60.8, GRAU, lu=7.0)                      # Deutschland hinter Oesterreich
            pf((3.2, 47.6), (24.5, 53.6), -0.28, 62.5, mix(HELL), 1.0, lu=7.0)            # Frankreich hinter Russland
            pf((7.4, 50.95), (2.9, 49.95), 0.10, 63.7, GRAU, 1.7)                           # deutsche Truppen durch das neutrale Belgien
            pf((-0.6, 51.9), (2.6, 51.1), -0.15, 67.9, mix(HELL))                         # Grossbritannien
            a = ka * pulse(t, 66.8, 70.5, 0.35, 0.5); p = px(-1.6, 52.9); o.text((p[0], p[1] + 34), "4 AUGUST", "Inter-Medium.otf", 21, TEXT, a, "m", 1.5)
            a = ka * ramp(t, 74.7, 75.0)
            if a > 0: o.plate((690, 930, 1230, 1022), a, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a, "m", 6.0, shadow=False)
        nacht = an_front and not tag
        return R.end(o.im if o.used else None, bloom=0.8 if nacht else 0.45, thr=0.8 if nacht else 1.0, vig=0.5 if nacht else 0.35, fade=ramp(t, 0.0, 1.0) * (1.0 - pulse(t, 24.2, 24.8, 0.3, 0.3)))

if __name__ == "__main__":
    drei.run(Szene())
