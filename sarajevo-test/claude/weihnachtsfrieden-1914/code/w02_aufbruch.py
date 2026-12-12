"""w02 · Aufbruch (1:16,2–3:01,6): der naechste Englaender ist Hunderte Kilometer weit weg – Einberufung mit 20, Wenzl mit 18 – Abschied am Bahnhof
(„Weihnachten zu Haus“) – 145 Tage – Muenchen: das 16. Bayerische Reserve-Infanterie-Regiment, 2. Kompanie – 3 000 Mann im Schulhof – Muetzen statt
Helme – der Koenig – Lechfeld: Regenmarsch, Gewehre, Unterricht ueber den Feind, Feldgottesdienst.
Zeiten = Sekunden der Aufnahme (Skriptzeiten; im ersten Teil passten sie auf ±0,3 s zum Ton – hier NICHT nachgemessen). ta = t + A0."""
import math, datetime
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, heimat, innen as I
from drei import Cam, Overlay, ramp, pulse, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224)
K = KG.Karte1914
SCHW = (12.109, 49.327); MUC = (11.575, 48.137); LECHF = (10.86, 48.19); DOVER = (1.31, 51.13)

def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def name(o, xy, s, col=HELL, alpha=1.0, size=22):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))

class Szene:
    name = "w02_aufbruch"; A0 = 76.2; DUR = 105.4; out = "w02_aufbruch.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.H = H = heimat.Heimat(R); self.K = K(); self._k = {}; self._sonne = None; r = np.random.default_rng(7)
        W = H.b_wenzl; kr = H.kreide
        mw = H.m_wenzl; self.k_m = [(86.2, (mw[0] + 3.0, mw[1] - 5.5, 1.5, 19.0, 338.0, 17.0, 38.0)), (95.0, (mw[0] + 0.2, mw[1] + 0.5, 1.25, 5.2, 304.0, 13.0, 38.0))]
        self.k_b2 = [(94.6, (-8.0, 1.5, 1.8, 36.0, 97.0, 9.0, 38.0)), (99.4, (-6.0, 0.8, 1.9, 17.0, 118.0, 8.0, 38.0)), (101.2, (kr[0], kr[1], kr[2] + 0.1, 6.4, 168.0, 12.0, 38.0)), (106.4, (kr[0], kr[1], kr[2] + 0.1, 5.6, 176.0, 11.0, 38.0))]
        hx, hy = heimat.HOF; hw = H.h_wenzl
        self.k_h = [(121.4, (hx, hy, 0.0, 300.0, 20.0, 56.0, 38.0)), (126.0, (hx, hy - 5.0, 0.0, 165.0, 9.0, 40.0, 38.0)), (133.0, (hx, hy - 10.0, 0.0, 125.0, -7.0, 33.0, 38.0)), (137.6, (hx - 20.0, hy - 25.0, 1.0, 62.0, 5.0, 24.0, 38.0)),
                    (139.6, (hw[0], hw[1], 1.5, 9.0, 13.0, 14.0, 38.0)), (141.8, (*hw, 2.6, 24.0, 6.0, 38.0)), (147.9, (hw[0], hw[1], hw[2] + 0.06, 1.2, -16.0, 9.0, 38.0))]
        kg = H.koenig
        self.k_k = [(147.9, (kg[0], kg[1], kg[2] - 0.12, 2.1, 200.0, 2.0, 38.0)), (150.3, (kg[0], kg[1] + 0.3, kg[2] - 0.15, 3.2, 216.0, 5.0, 38.0)), (152.5, (kg[0], kg[1] + 7.0, kg[2] - 0.3, 22.0, 268.0, 10.0, 38.0))]
        gw = H.gewehr; un = H.unterricht; st = H.stand; al = H.altar; pf = H.pfarrer                       # Lechfeld bei Tag: drei ruhige Einstellungen, je EINE langsame Bewegung, weich ueberblendet
        self.k_g = [(165.0, (*gw, 9.5, 60.0, 19.0, 38.0)), (171.6, (gw[0], gw[1], gw[2], 6.4, 44.0, 15.0, 38.0))]
        self.k_u = [(170.4, (un[0] + 2.0, un[1] + 1.5, 1.5, 14.0, 6.0, 12.0, 38.0)), (177.4, (un[0] + 19.0, un[1] + 2.0, 1.1, 15.0, 50.0, 10.0, 38.0))]
        self.k_a = [(176.1, (al[0], al[1] - 4.0, 1.5, 30.0, 20.0, 20.0, 38.0)), (181.7, (pf[0], pf[1] - 1.5, pf[2] - 0.2, 11.0, 6.0, 9.0, 38.0))]
        self.regen = np.stack([r.uniform(-200, 2100, 520), r.uniform(0, 1300, 520), r.uniform(0.6, 1.0, 520)], 1)

    def karte(self, key):
        if key not in self._k:
            D, A, RU, Fr, GB, S, B = K.D, K.A, K.RU, K.F, K.GB, K.S, K.B; fl = ("Rhein", "Rhine", "Donau", "Danube")
            if key == "s7": f = {A: (GRAU, 0.6), D: (GRAU, 0.95)}; f.update({k: (ROT, 0.95) for k in (RU, Fr, GB, S, B)}); r = self.K.bild(11.5, 50.2, 54.0, f)
            elif key == "en": r = self.K.bild(6.0, 50.6, 19.0, {D: (GRAU, 0.85), GB: (ROT, 0.95)}, fluesse=fl)
            else: r = self.K.bild(11.3, 48.95, 7.4, {D: (GRAU, 0.55)}, bayern=1.0, fluesse=fl)
            self._k[key] = r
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
    BLENDEN = ((94.7, 0.5), (165.5, 0.6), (171.0, 0.5), (176.75, 0.6))                                   # weiche Ueberblendungen (Mitte, halbe Dauer) statt Schwarzblenden
    def frame(self, t):
        ta = t + self.A0
        for c, h in self.BLENDEN:
            if abs(ta - c) < h:
                u = ease((ta - c + h) / (2 * h)); a = self._frame(ta, c - 1e-3).astype(np.float32); b = self._frame(ta, c + 1e-3).astype(np.float32)
                return (a * (1 - u) + b * u + 0.5).astype(np.uint8)
        return self._frame(ta, ta)
    def _frame(self, t, s):
        R, H = self.R, self.H
        def sonne(wer):
            if self._sonne != wer:
                if wer == "b": H.bahnhof_schatten()
                elif wer == "m": H.melde_schatten()
                elif wer == "h": H.hof_schatten()
                elif wer == "l": H.lech_schatten()
                else: R.sonne(())
                self._sonne = wer
        bloom, vig = 0.45, 0.35
        if s < 94.7:                                                                      # Meldestelle (unter der Karte bis 86,4)
            H.bahnhof_licht(); sonne("m"); cam = KG.fahrt(self.k_m, t); H.melde_bild(cam)
        elif s < 106.2:
            H.bahnhof_licht(); sonne("b"); cam = KG.fahrt(self.k_b2, t); H.bahnhof_bild(cam, t)
        elif s < 147.9:
            H.hof_licht(); sonne("h"); cam = KG.fahrt(self.k_h, t); gr, st = None, 0.0
            for (a, b, m) in ((129.0, 131.15, H.los < 1 / 3), (131.25, 132.95, (H.los > 0.36) & (H.los < 0.62)), (133.05, 137.3, H.los2 < 0.7), (118.0, 121.0, H.komp == 1)):
                s_ = auf(t, a, b, 0.3)
                if s_ > 0: gr, st = m, s_
            H.hof_bild(cam, gr, st, farbe=(1.5, 1.65, 2.0) if 131.2 < t < 133.0 else (1.9, 1.35, 0.45), t=t)
            pa = auf(t, 141.9, 143.9, 0.35)                                                # die Pickelhaube, die sie NICHT bekamen: erscheint ueber Wenzls Kopf und vergeht
            if pa > 0: hw = H.h_wenzl; R.draw(H.m_pickel, I.place(hw[0], hw[1], hw[2] + 0.17 + 0.10 * ramp(t, 143.2, 143.9), -math.pi / 2), alpha=0.6 * pa, emis=0.25, depth_write=False)
        elif s < 152.45:
            H.hof_licht(); sonne("h"); kg = H.koenig; R.lights = [((kg[0] + 0.6, kg[1] + 2.6, kg[2] + 0.4), 7.0, tuple(c * (1 - ramp(t, 150.0, 151.3)) for c in (0.95, 0.85, 0.70)))]; cam = KG.fahrt(self.k_k, t); H.hof_bild(cam, t=t)
        elif s < 165.5:                                                                   # Marsch im Regen, dann Nacht
            n = ramp(t, 161.4, 163.0); H.lech_licht(n); sonne(None); u = ramp(t, 156.0, 165.5); x = heimat.LECH[0] + (t * 30 / H.NP) * H.schritt - 216.0
            cam = Cam((x - 9.0 - 6.0 * u, heimat.LECH[1], 1.25), 13.0 + 12.0 * u, 292.0 - 52.0 * u, 7.0 + 7.0 * u, 38.0); H.lech_bild(cam, t, weg=-216.0, fog=0.006 + 0.003 * n, nacht=n)
        else:
            H.lech_licht(0.0, tag=1.0); sonne("l"); cam = KG.fahrt(self.k_g, t) if s < 171.0 else KG.fahrt(self.k_u, t) if s < 176.75 else KG.fahrt(self.k_a, t); H.lech_bild(cam, None, fog=0.0022, tag=t)
        o = Overlay(cam)
        # ---- 76,2–86,8 Karte: der naechste Englaender
        ka = 1 - ramp(t, 86.3, 87.0)
        if ka > 0:
            b = ease(ramp(t, 76.6, 78.0)); im, px0 = self.karte("s7"); im2, px = self.karte("en"); self.lege(o, im if b <= 0 else Image.blend(im, im2, b), ka)
            a0 = ka * (1 - ramp(t, 76.6, 77.4))
            if a0 > 0:
                for (lo, la, s, col, gr) in ((17.5, 47.3, "AUSTRIA-HUNGARY", GRAU, 22), (20.9, 43.9, "SERBIA", ROT, 18), (30.0, 53.0, "RUSSIA", ROT, 28), (10.3, 51.4, "GERMANY", GRAU, 26), (2.4, 46.9, "FRANCE", ROT, 26), (3.0, 51.85, "BELGIUM", ROT, 18), (-1.6, 52.9, "BRITAIN", ROT, 24)):
                    name(o, px0(lo, la), s, col, a0, gr)
                o.plate((690, 930, 1230, 1022), a0, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a0, "m", 6.0, shadow=False)
            a = ka * ramp(t, 77.6, 78.2); sp = px(*SCHW); dp = px(*DOVER); name(o, px(-1.3, 52.7), "ENGLAND", ROT, a, 30); name(o, px(10.4, 51.4), "GERMANY", GRAU, a, 26)
            o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] + 10), "WENZL · SCHWANDORF", "Inter-Bold.otf", 24, AMBER, a, "l", 2.0)
            B = bez(sp, dp, 0.05); KG.weg(o, B, ease(ramp(t, 80.2, 81.8)), AMBER, ka); KG.ankunft(o, dp, t, 81.7, ROT, ka); a = ka * ramp(t, 81.6, 82.0); m = B[20]
            o.plate((m[0] - 105, m[1] - 80, m[0] + 105, m[1] - 26), a); o.text((m[0], m[1] - 70), f"≈ {int(round(KG.km(SCHW, DOVER) / 10.0)) * 10} KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
            a = ka * ramp(t, 83.6, 84.0); q = px(-1.3, 52.7); o.plate((q[0] - 150, q[1] + 44, q[0] + 150, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 56), "THE ENEMY", "Inter-Bold.otf", 30, ROT, a, "m", 4.0, shadow=False)
        # ---- 86,9–102,6 Bahnhof
        if 86.3 < t < 106.3:
            a = auf(t, 87.0, 94.3); KG.tafel(o, "DRAFT AGE: 20", "GERMAN ARMY, 1914", a)
            a = auf(t, 87.6, 90.8); KG.schild(o, (heimat.MEL[0], heimat.MEL[1] - 0.1, 4.6), "VOLUNTEERS REPORT HERE", a * 0.9, -150, -60, 24, TEXT)
            if t < 94.7:
                a = auf(t, 91.1, 94.1); KG.schild(o, H.m_wenzl, "WENZL", a, 110, -90, 28, AMBER, sub="18" if t < 93.3 else "18 · MOST LIKELY A VOLUNTEER")
            a = auf(t, 95.0, 98.0); KG.tafel(o, "AUGUST 1914", None, a)
            a = auf(t, 100.5, 102.7); KG.tafel(o, "“HOME BY CHRISTMAS”", "THE PROMISE OF THAT SUMMER", a)
            # ---- 102,7–106,3 Zeitstrahl: 145 Tage bis Heiligabend
            za = auf(t, 102.6, 106.4, 0.4)
            if za > 0:
                o.plate((-10, -10, 1930, 1090), 0.86 * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 103.0, 105.4)); tage = int(round(145 * u)); d0 = datetime.date(1914, 8, 1)
                o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(x0, y), (x0 + (x1 - x0) * u, y)], AMBER, 6.0, za)
                for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
                    xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
                o.dot((x0, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 26, AMBER, za, "m", 2.0)
                o.dot((x1, y), 9, AMBER if u >= 1 else HELL, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, AMBER if u >= 1 else HELL, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
                o.text((960, 330), f"{tage}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 500), "DAYS", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)
        # ---- 106,4–121,6 Karte Bayern: Muenchen, das Regiment, die 2. Kompanie
        ka = ramp(t, 106.0, 106.6) * (1 - ramp(t, 121.4, 122.1))
        if ka > 0:
            im, px = self.karte("by"); self.lege(o, im, ka); sp, mp = px(*SCHW), px(*MUC)
            o.dot(sp, 7, AMBER, ka, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] - 14), "SCHWANDORF", "Inter-Bold.otf", 24, AMBER, ka, "l", 2.0); name(o, px(10.6, 49.6), "BAVARIA", AMBER, ka * 0.8, 26)
            Bm = bez(sp, mp, 0.08); um = ease(ramp(t, 107.2, 111.4)); KG.weg(o, Bm, um, AMBER, ka, kopf=False); KG.ankunft(o, mp, t, 111.3, AMBER, ka); q = KG.auf_weg(Bm, um)
            o.dot(q, 15, AMBER, ka * 0.28); o.dot(q, 8, AMBER, ka, outline=(255, 255, 255)); o.plate((q[0] - 128, q[1] - 22, q[0] - 22, q[1] + 22), ka * 0.92); o.text((q[0] - 116, q[1] - 13), "WENZL", "Inter-Bold.otf", 24, AMBER, ka, "l", 2.5, shadow=False); a = ka * ramp(t, 107.0, 107.5); o.dot(mp, 9, TEXT, a, outline=(255, 255, 255)); o.text((mp[0] + 18, mp[1] - 16), "MUNICH", "Inter-Bold.otf", 30, TEXT, a, "l", 2.5)
            a = ka * ramp(t, 106.6, 107.0); o.plate((740, 60, 1180, 126), a); o.text((960, 76), "SEPTEMBER 1914", "Inter-Bold.otf", 30, TEXT, a, "m", 3.0, shadow=False)
            a = ka * auf(t, 109.9, 113.4); KG.tafel(o, "16TH BAVARIAN RESERVE INFANTRY REGIMENT", None, a)
            a = ka * ramp(t, 113.5, 114.1)                                                    # Gliederung: 12 Kompanien – eine davon ist seine. Sonst nichts.
            if a > 0:
                bx, by = 1180.0, 330.0; z2 = ramp(t, 118.8, 119.3); o.plate((bx - 40, by - 80, bx + 560, by + 330), 0.9 * a); o.text((bx + 260, by - 54), "12 COMPANIES", "Inter-Bold.otf", 30, TEXT, a, "m", 4.0, shadow=False)
                for n_ in range(1, 13):
                    x_, y_ = bx + ((n_ - 1) % 4) * 135, by + 10 + ((n_ - 1) // 4) * 80; w2 = (n_ == 2) * z2; d_ = 1.0 - 0.55 * z2 * (n_ != 2)
                    o.plate((x_, y_, x_ + 115, y_ + 62), a * d_, fill=tuple(int(c0 + (c1 - c0) * w2 * 0.6) for c0, c1 in zip((22, 30, 44), AMBER)), border=tuple(int(c0 + (c1 - c0) * w2) for c0, c1 in zip((70, 84, 110), AMBER)))
                    o.text((x_ + 57, y_ + 13), f"{n_}", "Inter-Bold.otf", 30, tuple(int(c0 + (c1 - c0) * w2) for c0, c1 in zip(HELL, (255, 255, 255))), a * d_, "m", 0.0, shadow=False)
                o.text((bx + 260, by + 268), "WENZL · 2ND COMPANY", "Inter-Bold.otf", 28, AMBER, a * z2, "m", 3.0, shadow=False)
        # ---- 121,7–147,7 Schulhof
        if 121.4 < t < 148.0:
            for (a0_, a1_, ti, un) in ((124.5, 128.85, "3,000 MEN", None), (129.0, 131.15, "1 IN 3", "FARMERS"), (131.25, 132.85, "CRAFTSMEN", None), (132.95, 137.2, "7 IN 10", "UNTRAINED")):
                KG.tafel(o, ti, un, auf(t, a0_, a1_, 0.3))
            a = auf(t, 122.4, 128.6); KG.schild(o, (heimat.HOF[0] - 30.0, heimat.HOF[1] + 43.0, 14.0), "MUNICH", a * 0.9, -70, -60, 24, TEXT, sub="A SCHOOL AS BARRACKS")
            hw = H.h_wenzl; a = auf(t, 139.7, 143.4); KG.schild(o, hw, "WENZL", a, 110, -90, 28, AMBER, sub="18 · ONE OF THE YOUNGEST")
            a = auf(t, 143.7, 147.8); KG.schild(o, (hw[0] + 0.02, hw[1] - 0.09, hw[2] + 0.14), "OILCLOTH CAP", a, 130, -80, 28, AMBER, sub="WITH A GRAY COVER")
        # ---- 148,3–152 der Koenig
        if 147.9 <= t < 152.3:
            a = auf(t, 148.3, 152.3); KG.tafel(o, "8 OCTOBER 1914", "THE KING SEES THEM OFF", a); KG.schild(o, H.koenig, "LUDWIG III", a, 110, -70, 28, TEXT, sub="KING OF BAVARIA")
        # ---- 152,1–156,1 Karte: Lechfeld
        ka = ramp(t, 151.9, 152.4) * (1 - ramp(t, 155.9, 156.5))
        if ka > 0:
            im, px = self.karte("by"); self.lege(o, im, ka); mp, lp = px(*MUC), px(*LECHF); o.dot(mp, 8, TEXT, ka, outline=(255, 255, 255)); o.text((mp[0] + 18, mp[1] - 16), "MUNICH", "Inter-Bold.otf", 28, TEXT, ka, "l", 2.5)
            Bl = bez(mp, lp, -0.25); ul = ease(ramp(t, 152.5, 154.2)); KG.weg(o, Bl, ul, AMBER, ka, kopf=False); KG.ankunft(o, lp, t, 154.1, AMBER, ka); q = KG.auf_weg(Bl, ul)
            if ul < 1: o.dot(q, 8, AMBER, ka, outline=(255, 255, 255)); o.text((q[0] + 14, q[1] + 10), "WENZL", "Inter-Bold.otf", 22, AMBER, ka, "l", 2.5)
            a = ka * ramp(t, 153.4, 153.8); o.dot(lp, 9, AMBER, a, outline=(255, 255, 255))
            o.plate((lp[0] - 330, lp[1] - 40, lp[0] - 24, lp[1] + 44), a); o.text((lp[0] - 312, lp[1] - 30), "LECHFELD", "Inter-Bold.otf", 30, AMBER, a, "l", 2.5, shadow=False); o.text((lp[0] - 312, lp[1] + 8), "TRAINING GROUND", "Inter-Medium.otf", 20, TEXT, a, "l", 1.5, shadow=False)
            KG.tafel(o, "10 DAYS", "9–18 OCTOBER 1914" if False else "OF TRAINING", ka * ramp(t, 153.9, 154.3))
        # ---- 156,2–165,3 Marsch
        if 155.9 < t < 165.6:
            self.regnen(o, t, ramp(t, 155.9, 156.5) * (1 - ramp(t, 165.2, 165.6)))
            a = auf(t, 156.5, 158.4); KG.tafel(o, "LECHFELD", None, a)
            a = auf(t, 158.6, 161.7)
            if a > 0:
                u = ease(ramp(t, 158.9, 160.9)); mi = int(round((6.5 + 10.5 * u) * 60 / 5.0)) * 5; o.plate((1560, 60, 1850, 150), a); o.text((1705, 78), f"{mi // 60:02d}:{mi % 60:02d}", "Inter-Bold.otf", 50, AMBER, a, "m", 3.0, shadow=False)
            a = auf(t, 163.5, 165.3); KG.tafel(o, "40 KM", "AT NIGHT", a)
        # ---- 165,7–181,6 Gewehre, Unterricht, Feldgottesdienst
        a = auf(t, 168.5, 170.8); KG.tafel(o, "3 DAYS", "BEFORE DEPARTURE", a)
        if 173.6 < t < 176.2: KG.schild(o, (H.stand[0], H.stand[1] + 24.0, 2.4), "SHOOTING RANGE", auf(t, 174.0, 176.1, 0.3) * 0.9, 80, -70, 24, TEXT)
        a = ramp(t, 180.1, 180.5)
        if a > 0: o.plate((690, 930, 1230, 1022), a, border=ROT); o.text((960, 950), "“HOLY WAR”", "Inter-Bold.otf", 46, ROT, a, "m", 6.0, shadow=False)
        for (z0, z1, key, ll) in ((86.0, 87.0, "en", SCHW), (121.1, 122.1, "by", MUC), (155.5, 156.5, "by", LECHF)):     # Karte -> Ort: der ganze Kartenauftrag waechst um den Ort herum und vergeht
            if z0 < t < z1 and o.used:
                p = self.karte(key)[1](*ll); k_ = o.im.width / 1920.0; sc = math.exp(2.4 * ease(ramp(t, z0, z1)) ** 1.5); cx, cy = p[0] * k_, p[1] * k_
                o.im = o.im.transform(o.im.size, Image.AFFINE, (1 / sc, 0, cx - cx / sc, 0, 1 / sc, cy - cy / sc), Image.BILINEAR)
        fade = 1.0
        for c in (147.9,): fade *= 1.0 - max(0.0, 1.0 - abs(t - c) / 0.3)
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=fade * (1 - ramp(t, 181.3, 181.6)))

if __name__ == "__main__":
    drei.run(Szene())
