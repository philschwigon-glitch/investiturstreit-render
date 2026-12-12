"""w01 · Der Brief (0:00–1:16,6): Unterstand an der Front – Karte nach Schwandorf – Josef Wenzel – Blick ueber die Brustwehr –
zurueck zum 1. August 1914 in Schwandorf – Mobilmachung – wie es dazu kam (Karte) – „THE ENEMY“.
Zeiten = Sekunden der Aufnahme (aus dem Ton gemessen: quellen/wortzeiten-0-100s.json)."""
import math, datetime
import numpy as np
from PIL import Image
import drei, gemein as KG, front, ort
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
    name = "w01_brief"; A0 = 0.0; DUR = 76.2; out = "w01_brief.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); self.O = O = ort.Ort(R); self.K = K(); self._k = {}; self._sonne = False; W = F.W
        self.c_weit = ((F.x0, F.y0, F.z0), 2600.0, 14.0, 33.0, 38.0); self.c_nah = (*W(2.0, 1.0, -1.15), 3.3, 10.0, 9.0, 38.0)
        self.k_a = [(0.0, (*W(2.1, 1.0, -1.2), 7.6, 0.0, 14.0, 38.0)), (9.4, (*W(2.1, 1.0, -1.22), 4.6, 6.5, 11.5, 38.0)), (10.6, (*W(2.0, 1.2, -0.9), 9.0, 8.0, 17.0, 38.0)), (11.6, (*W(0.0, 3.0, 0.0), 150.0, 11.0, 28.0, 38.0)), (12.7, (F.x0, F.y0, F.z0, *self.c_weit[1:]))]
        self.k_e = [(24.4, self.c_nah), (25.6, (*W(1.95, 1.0, -1.12), 3.5, 8.0, 9.0, 38.0)), (28.0, (*W(0.3, 1.6, -0.5), 6.5, -42.0, 12.0, 38.0)), (30.6, (*W(-14.0, 2.0, 0.2), 17.0, -85.0, 5.0, 38.0)), (31.4, (*W(-15.0, 2.0, 0.25), 18.5, -86.0, 5.5, 38.0)),
                    (33.2, (*W(-20.0, 2.0, 0.0), 900.0, -80.0, 30.0, 38.0))]
        na = math.degrees(math.atan2(O.qu[0], O.qu[1])); self.na = na
        self.k_o = [(36.8, (0.0, 0.0, 360.0, 2500.0, 62.0, 21.0, 38.0)), (42.6, (*O.markt(100, 0), 620.0, 56.0, 27.0, 38.0)), (47.4, (*O.markt(118, 2), 150.0, 44.0, 33.0, 38.0)), (53.2, (*O.markt(116, 2), 132.0, 39.0, 34.0, 38.0))]
        self.vor = (O.vor[0], O.vor[1], O.vor[2] + 1.2)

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

    def lupenbild(self, cam):
        self.O.bild(cam); a = self.R.end(None, bloom=0.4, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2; return Image.fromarray(a[:, x0:x0 + h])

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R, F, O = self.R, self.F, self.O; o_karte = []; L1 = L2 = None
        an_front = t < 37.3
        if an_front:
            if self._sonne: R.sonne(()); self._sonne = False
            if t < 12.9: cam = KG.fahrt(self.k_a, t)
            elif t < 24.4: cam = Cam(self.c_nah[:3], self.c_nah[3] + 0.25 * (1 - ramp(t, 19.0, 24.4)), self.c_nah[4] - 2.0 * (1 - ramp(t, 19.0, 24.4)), self.c_nah[5], 38.0)
            else: cam = KG.fahrt(self.k_e, t)
            p = (0.10 + 0.021 * t if t < 13 else 0.44 + 0.018 * (min(t, 24.8) - 19.0)) * F.zeilen; zl = int(p); hand = p - zl
            hand = hand if t < 24.8 else hand * (1 - ramp(t, 24.8, 25.6)) + 0.5 * ramp(t, 24.8, 25.6)
            nod = 0.42 - 0.40 * ease(ramp(t, 24.9, 26.6)); fig = F.schreiber(nod, hand, zl / 8.0)
            F.nachtlicht(1.0); lin = ramp(t, 10.7, 11.9) * (1 - ramp(t, 13.0, 13.2)) + ramp(t, 32.0, 33.0)
            F.bild(cam, t, innen=1.0, linie=lin, schrift=p / F.zeilen, fig=fig, breit=max(0.3, cam.dist * 0.0045))
        else:
            if not self._sonne: O.licht(); O.schatten(); self._sonne = True
            aL1 = ramp(t, 43.0, 44.0) * (1 - ramp(t, 49.0, 49.7)); aL2 = ramp(t, 49.3, 50.1)
            if aL1 > 0: L1 = self.lupenbild(KG.lupencam(O.vor, self.na - 24 + 0.5 * (t - 43), 12.0, 10.5, 1.25, 26.0))
            if aL2 > 0: L2 = self.lupenbild(KG.lupencam(O.wenzel, 90 - O.wenzel_az + 148 - 0.8 * (t - 49.5), 7.0, 5.2, 1.1, 24.0))
            cam = KG.fahrt(self.k_o, t); O.bild(cam)
        o = Overlay(cam); px = None

        # ---- 0–12,6 Unterstand
        a = pulse(t, 7.9, 12.3, 0.4, 0.4)
        if a > 0: KG.tafel(o, "28 DECEMBER 1914", "AT THE FRONT · BELGIUM" if t >= 11.2 else None, a)
        # ---- 12,6–19,6 Karte: der Brief geht nach Schwandorf
        ka = ramp(t, 12.5, 13.1) * (1 - ramp(t, 19.2, 19.8))
        if ka > 0:
            b = ramp(t, 15.9, 16.6); im, px = self.karte("k1a"); im = im if b <= 0 else Image.blend(im, self.karte("k1b")[0], b); self.lege(o, im, ka)
            KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, ka); fp, sp = px(*FRONT_LL), px(*SCHW)
            KG.strich(o, bez(fp, sp, -0.06), ramp(t, 12.9, 14.4), AMBER, 4.0, ka); o.dot(fp, 7, ROT, ka, outline=(255, 255, 255))
            o.text((fp[0] - 16, fp[1] - 46), "THE FRONT", "Inter-Bold.otf", 24, ROT, ka * ramp(t, 12.7, 13.1), "r", 2.5)
            a = ka * ramp(t, 14.3, 14.6); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] - 40), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, a, "l", 2.5)
            bp = px(11.6, 48.55); name(o, (bp[0], bp[1]), "BAVARIA", AMBER, ka * ramp(t, 16.1, 16.5), 24)
            a = ka * ramp(t, 17.2, 17.6); m = bez(fp, sp, -0.06)[20]; o.plate((m[0] - 100, m[1] - 74, m[0] + 100, m[1] - 22), a); o.text((m[0], m[1] - 64), "≈ 700 KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
        # ---- 19,4–24,4 Josef Wenzel
        a = pulse(t, 21.2, 24.5, 0.35, 0.4)
        if a > 0 and an_front: KG.schild(o, np.asarray(F.schreiber(0.42, 0.5, 0.5)[1][:3, 3]) + (0.0, 0.0, 1.30), "JOSEF WENZEL", a, -90, -110, 34, AMBER, "18 YEARS OLD" if t >= 22.95 else None)
        # ---- 24,5–31 zwei Tage vorher: Blick ueber die Brustwehr
        a = pulse(t, 24.6, 31.0, 0.4, 0.5)
        if a > 0: KG.tafel(o, "26 DECEMBER 1914", "TWO DAYS EARLIER", a)
        # ---- 32,4–37,9 zurueck: das Datum laeuft zum 1. August, der Weg des Briefs fuehrt nach Hause
        ka = ramp(t, 32.5, 33.2) * (1 - ramp(t, 37.2, 37.9))
        if ka > 0:
            im, px = self.karte("k1a"); self.lege(o, im, ka); KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, ka * (1 - ramp(t, 33.6, 35.4))); fp, sp = px(*FRONT_LL), px(*SCHW); B = bez(fp, sp, -0.06)
            u = ease(ramp(t, 33.6, 36.0)); KG.strich(o, B, 1.0, AMBER, 3.0, ka * 0.45); q = B[int(round(u * (len(B) - 1)))]; o.dot(tuple(q), 9, AMBER, ka, outline=(255, 255, 255))
            o.dot(sp, 6, AMBER, ka); o.text((sp[0] + 16, sp[1] - 40), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
            d = datetime.date(1914, 12, 28) - datetime.timedelta(days=int(round(149 * u))); s = f"{d.day} {d.strftime('%B').upper()} 1914"
            o.plate((760, 70, 1160, 142), ka); o.text((960, 86), s, "Inter-Bold.otf", 34, AMBER if u >= 1 else TEXT, ka, "m", 2.0, shadow=False)
        # ---- 37,8–52,4 Schwandorf, 1. August 1914
        if not an_front:
            a = pulse(t, 38.0, 44.2, 0.4, 0.4)
            if a > 0: KG.tafel(o, "SCHWANDORF", "SATURDAY, 1 AUGUST 1914" if t >= 40.2 else None, a)
            a = ramp(t, 38.6, 39.2) * (1 - ramp(t, 42.2, 43.0))
            if a > 0: KG.schild(o, O.blasturm, "BLASTURM", a * 0.9, 60, -50, 22, TEXT); KG.schild(o, O.turm, "ST. JAKOB", a * 0.9, -60, -60, 22, TEXT); KG.schild(o, (-430.0, 300.0, 356.0), "NAAB", a * 0.9, -60, 50, 22, TEXT)
            if L1 is not None: KG.lupe(o, L1, (520, 520), 250, o.cam.px(self.vor), 1.0, AMBER, None, None, seite="u", ein=ramp(t, 43.0, 44.0) * (1 - ramp(t, 49.0, 49.7)))
            a = pulse(t, 47.0, 51.2, 0.3, 0.4)
            if a > 0: KG.tafel(o, "MOBILIZATION", "GERMAN EMPIRE · 1 AUGUST 1914", a, farbe=ROT)
            if L2 is not None: KG.lupe(o, L2, (1380, 500), 240, o.cam.px((O.wenzel[0], O.wenzel[1], O.wenzel[2] + 1.2)), 1.0, AMBER, "JOSEF WENZEL", None, seite="u", ein=ramp(t, 49.3, 50.1) * (1 - ramp(t, 51.0, 51.5)))
            # 44,4–47 „all over the country“: Anschlaege im ganzen Reich
            ka = ramp(t, 44.3, 44.9) * (1 - ramp(t, 46.7, 47.3))
            if ka > 0:
                im, px = self.karte("k3"); self.lege(o, im, ka); name(o, px(10.2, 52.9), "GERMAN EMPIRE", GRAU, ka * 0.9, 26)
                for i, q in enumerate(STAEDTE[::-1]):
                    a = ramp(t, 44.8 + 0.038 * i, 44.95 + 0.038 * i)
                    if a > 0: p = px(*q); o.dot(p, 4 + 10 * (1 - a), ROT, ka * a * 0.35); o.dot(p, 4.5, ROT, ka * a, outline=(255, 255, 255) if i == 0 else None)
                p = px(*SCHW); o.text((p[0] + 14, p[1] - 34), "SCHWANDORF", "Inter-Bold.otf", 22, AMBER, ka, "l", 2.0)
        # ---- 52,4–76,6 wie es dazu kam
        ka = ramp(t, 51.1, 51.7)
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
            pf = lambda A, B_, h, t0, col, d=0.9, lu=0.0: pfeil(o, bez(px(*A), px(*B_), h), ease(ramp(t, t0, t0 + d)), col, 4.0, ka * (1 - 0.55 * ramp(t, 69.0, 70.0)), lu)
            pf((16.9, 47.6), (20.3, 44.9), 0.10, 57.2, GRAU)                              # Oesterreich geht gegen Serbien vor
            pf((27.5, 50.6), (21.6, 45.0), -0.12, 59.0, mix(HELL), lu=7.0)                # Russland stellt sich hinter Serbien
            pf((12.6, 51.6), (15.6, 48.6), 0.10, 60.8, GRAU, lu=7.0)                      # Deutschland hinter Oesterreich
            pf((3.2, 47.6), (24.5, 53.6), -0.28, 62.5, mix(HELL), 1.0, lu=7.0)            # Frankreich hinter Russland
            pf((7.4, 50.95), (2.9, 49.95), 0.10, 63.7, GRAU, 1.7)                           # deutsche Truppen durch das neutrale Belgien
            pf((-0.6, 51.9), (2.6, 51.1), -0.15, 67.9, mix(HELL))                         # Grossbritannien
            a = ka * pulse(t, 66.8, 70.5, 0.35, 0.5); p = px(-1.6, 52.9); o.text((p[0], p[1] + 34), "4 AUGUST", "Inter-Medium.otf", 21, TEXT, a, "m", 1.5)
            a = ka * ramp(t, 74.7, 75.0)
            if a > 0: o.plate((690, 930, 1230, 1022), a, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a, "m", 6.0, shadow=False)
        nacht = an_front
        return R.end(o.im if o.used else None, bloom=0.8 if nacht else 0.45, thr=0.8 if nacht else 1.0, vig=0.5 if nacht else 0.35, fade=ramp(t, 0.0, 1.0))

if __name__ == "__main__":
    drei.run(Szene())
