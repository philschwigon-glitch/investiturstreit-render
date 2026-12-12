"""w03 · Die Fahrt (3:01,6–5:04,2): Stricke am Lechfeld, ein fertiger Strick mit Schlinge je drei Mann – das GERUECHT von den Fenstern in Belgien –
Verladen in der Nacht zum 21. Oktober, 64 Tage bis Heiligabend – am Rhein unter dem Niederwalddenkmal, „Die Wacht am Rhein“ – ein Mann der
1. Kompanie am Abteilfenster (bleibt UNBENANNT) – vor Aachen der Gegenzug mit britischen Gefangenen – Belgien bei Nacht: gesprengte Bruecke,
Lokwrack, Graeber – Loewen, die ausgebrannte Bibliothek – Lille, Schlaf auf dem Pflaster im Hof der Boerse, von Norden die Geschuetze.
Verbindendes Element ist die Streckenkarte: bernsteinfarbene Strecke von Station zu Station, dann von der Karte hinein in den Ort.
Zeiten = Sekunden der Aufnahme, am Ton gemessen (quellen/wortzeiten-178-614s.json). ta = t + A0."""
import math, datetime
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, reise
from drei import Cam, Overlay, ramp, pulse, ease, AMBER, TEXT

ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
K = KG.Karte1914
# Stationen (Laenge, Breite); die Zwischenpunkte der Strecke sind ANGENOMMEN (Stuttgart, Mannheim, Mainz, Koblenz, Bonn, Dueren, Tienen, Bruessel, Tournai)
ST = dict(lech=(10.86, 48.19), ulm=(9.99, 48.40), rued=(7.90, 49.98), koeln=(6.96, 50.94), aachen=(6.08, 50.78), luett=(5.57, 50.63), loew=(4.70, 50.88), lille=(3.06, 50.63))
WEG = [ST["lech"], ST["ulm"], (9.18, 48.78), (8.47, 49.49), (8.27, 49.99), ST["rued"], (7.60, 50.36), (7.10, 50.73), ST["koeln"], (6.48, 50.80), ST["aachen"], ST["luett"], (4.94, 50.81), ST["loew"], (4.35, 50.85), (3.39, 50.61), ST["lille"]]
MUC = (11.575, 48.137)

def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def name(o, xy, s, col=HELL, alpha=1.0, size=22, anchor="m"):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, anchor, 2.5)
def versetzt(c, dx):
    return Cam((c.target[0] + dx, c.target[1], c.target[2]), c.dist, c.az, c.el, c.fov)

class Szene:
    name = "w03_fahrt"; A0 = 181.6; DUR = 122.6; out = "w03_fahrt.mp4"
    def __init__(self):
        self.R = drei.Renderer(); self.W = reise.Reise(self.R); self.K = K(); self._k = None; self._sonne = None; self._blatt = {}
        B = KG.blick
        self.k_l = [(181.6, (-6.0, 7.0, 1.2, 11.5, -14.0, 8.0, 38.0)), (184.6, (-4.2, 6.0, 1.2, 12.5, -9.0, 8.0, 38.0)), (187.6, (0.95, 0.3, 1.16, 5.2, 6.0, 5.0, 38.0)), (195.5, (1.0, 0.3, 1.16, 4.7, 11.0, 4.0, 38.0)), (201.8, (1.2, 0.5, 1.2, 6.2, 15.0, 5.0, 38.0))]
        self.k_g = [(203.6, (-2.0, -5.0, 1.0, 420.0, 0.0, 72.0, 38.0)), (206.3, (-2.0, -5.6, 2.0, 15.0, 8.0, 13.0, 38.0)), (207.3, (-2.0, -6.6, 2.28, 4.3, 12.0, 6.0, 38.0)), (209.9, (-2.0, -6.6, 2.32, 3.0, 17.0, 4.0, 38.0)), (213.3, (-2.0, -6.6, 2.32, 2.8, 19.0, 4.0, 38.0))]
        self.k_r = [(213.0, (70.0, 150.0, 60.0, 2400.0, 0.0, 62.0, 38.0)), (215.2, (70.0, 150.0, 60.0, 2400.0, 0.0, 62.0, 38.0)), (218.6, B((100.0, -75.0, 5.0), -5.0, -13.0, 330.0, 50.0)), (219.6, B((99.0, -74.0, 5.0), -6.0, -13.0, 330.0, 50.0)),
                    (221.6, B((self.xr(221.6) + 31.0, -13.0, 3.0), -14.0, -4.0, 330.0, 40.0)), (223.2, B((self.xr(223.2) + 31.0, -13.0, 3.0), -14.0, -4.0, 330.0, 40.0))]
        self.k_i = [(223.1, B((0.32, -0.80, 2.34), -9.0, -6.0, 3.0)), (242.5, B((0.24, -0.55, 2.36), -7.0, -6.0, 3.0))]                    # im Abteil, bezogen auf die Abteilmitte
        self.k_a = [(244.5, (0.0, -2.5, 0.0, 420.0, 62.0, 72.0, 38.0)), (247.7, B((-20.0, -2.5, 8.5), 90.0, 19.0, 8.0)), (250.4, B((-2.7, -2.5, 2.85), 91.0, 5.0, 8.0)), (251.6, B((-2.68, -2.5, 2.85), 91.2, 4.9, 8.0)),
                    (257.6, B((-2.5, -2.5, 2.85), 93.0, 4.0, 8.0)), (260.7, B((-2.4, -2.5, 2.85), 94.5, 4.0, 8.0))]   # bezogen auf Wenzls Fenster
        self.k_b = [(261.9, (40.0, 0.0, 3.0, 300.0, 0.0, 60.0, 38.0)), (263.2, (34.2, -1.3, 4.9, 9.0, 12.0, 3.0, 38.0)), (265.0, (18.0, -1.3, 4.9, 10.0, 10.0, 3.0, 38.0)), (266.6, (0.0, -20.0, 1.0, 34.0, -8.0, 9.0, 38.0)),
                    (268.5, (-30.0, -12.0, 1.5, 30.0, -4.0, 8.0, 38.0)), (270.4, (-60.0, -11.0, 1.2, 26.0, 2.0, 8.0, 38.0)), (271.8, (-80.0, -11.0, 1.2, 26.0, 4.0, 8.0, 38.0))]
        self.k_w = [(272.5, (0.0, 20.0, 5.0, 420.0, 0.0, 62.0, 38.0)), (274.6, (0.0, 18.0, 6.0, 58.0, 0.0, 7.0, 38.0)), (279.5, (0.0, 26.0, 7.0, 44.0, 3.0, 4.0, 38.0)), (284.8, (0.0, 27.0, 7.5, 34.0, 6.0, 2.0, 38.0)),
                    (286.8, (2.0, 6.0, 4.0, 17.0, 8.0, -7.0, 38.0)), (289.8, (3.0, 8.0, 4.5, 16.0, 10.0, -8.0, 38.0))]
        self.k_h = [(292.0, B((0.0, -50.0, 380.0), 0.0, 82.0, 12.0)), (293.9, B((0.5, -6.0, 42.0), -1.0, 74.0, 12.0)), (294.7, B((1.5, -9.0, 15.0), -3.0, 46.0, 12.0)), (295.5, B((2.0, -10.5, 5.0), -4.0, 22.0, 12.0)), (298.8, B((1.5, -10.2, 3.6), -2.0, 15.0, 12.0)), (301.8, B((0.0, -9.0, 19.5), 0.0, 6.0, 12.0)), (304.3, B((0.0, -8.5, 23.0), 0.0, 3.0, 12.0))]

    # Zuglauf je Ort: x der Lokspitze (m)
    @staticmethod
    def xr(t): return 116.0 - 6.0 * (t - 215.0)                                    # Rhein, 6 m/s
    @staticmethod
    def xa(t): return -41.8 - 4.0 * (t - 250.0)                                     # vor Aachen, 4 m/s (Wenzls Fenster bei x = xa + 41.8)
    @staticmethod
    def xg(t): return 20.0 + 2.5 * (t - 245.0)                                      # Gefangenenzug nach Osten, 2,5 m/s
    @staticmethod
    def xb(t): return -13.8 - 9.0 * (t - 265.0)                                     # Belgien, 9 m/s
    @staticmethod
    def xw(t): return 35.5 - 5.0 * (t - 273.0)                                      # Loewen, 5 m/s

    # ------------------------------------------------------------------------------------------------ Karte
    def karte(self):
        if self._k is None:
            im, px = self.K.bild(7.0, 49.6, 12.0, {K.D: (GRAU, 0.85), K.B: (ROT, 0.30), K.F: (ROT, 0.30)}, fluesse=("Rhein", "Rhine", "Main", "Maas"))
            P = KG.glatt(np.array([px(*p) for p in WEG]), 2); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); f = {}
            for k, p in ST.items(): i = int(np.argmin(np.linalg.norm(P - np.array(px(*p)), axis=1))); f[k] = (s[i] / s[-1], tuple(P[i]))
            self._k = (im, px, P, f)
        return self._k
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    def strecke(self, o, t, ka, von, nach, t0, t1, tz=None, namen=(), tafel=None):
        """Kartenstueck: Strecke bis `von` liegt schon, der Punkt laeuft von t0 bis t1 nach `nach`; ab tz hinein in den Ort (Zoom um die Station, Karte blendet aus)."""
        if ka <= 0.004: return
        im, px, P, f = self.karte(); self.lege(o, im, ka); u0, u1 = f[von][0], f[nach][0]; u = u0 + (u1 - u0) * ease(ramp(t, t0, t1))
        for (lo, la, s, col, gr) in ((9.9, 50.9, "GERMANY", GRAU, 26), (4.75, 50.28, "BELGIUM", ROT, 20), (3.4, 49.35, "FRANCE", ROT, 24)): name(o, px(lo, la), s, col, ka * 0.75, gr)
        name(o, px(7.2, 50.05), "RHINE", (110, 150, 205), ka * 0.9, 17, "r")
        if u > 0: KG.weg(o, P, max(u, 1e-4), AMBER, ka, 4.0, kopf=False)
        for k, (fu, q) in f.items():
            if k == "ulm": continue
            da = fu <= u + 1e-4; ziel = k == nach; a = ka * (1.0 if (da or ziel) else 0.0)
            if a <= 0: continue
            lab = dict(lech="LECHFELD", rued="RÜDESHEIM", koeln="COLOGNE", aachen="AACHEN", luett="LIÈGE", loew="LOUVAIN", lille="LILLE")[k]; hell = ziel or (k == von and u1 == u0)
            o.dot(q, 7 if hell else 5, AMBER if hell else HELL, a, outline=(255, 255, 255) if hell else None)
            oben = k in ("koeln", "loew", "lille", "rued"); li = k in ("lille", "lech"); o.text((q[0] + (-14 if li else 14), q[1] + (-38 if oben else 12)), lab, "Inter-Bold.otf", 26 if hell else 19, AMBER if hell else HELL, a * (1.0 if hell else 0.8), "r" if li else "l", 2.0)
        if von == "lech" and u1 == u0: mp = px(*MUC); o.dot(mp, 5, HELL, ka * 0.8); o.text((mp[0] + 14, mp[1] - 10), "MUNICH", "Inter-Bold.otf", 19, HELL, ka * 0.8, "l", 2.0)
        q = KG.auf_weg(P, u); o.dot(q, 15, AMBER, ka * 0.28); o.dot(q, 7, AMBER, ka, outline=(255, 255, 255))
        if u1 > u0: KG.ankunft(o, f[nach][1], t, t1 - 0.1, AMBER, ka)
        if tz is not None and t > tz[0]:
            e = ease(ramp(t, tz[0], tz[1])); sp = f[nach][1]; KG.zoom(o, sp, math.exp(1.8 * e ** 1.4), (sp[0] + (960 - sp[0]) * e, sp[1] + (540 - sp[1]) * e))

    # ------------------------------------------------------------------------------------------------ Einblendungen
    def geruecht(self, o, t, a):
        """Gedankenbild rechts: was den Maennern ERZAEHLT wird (rot = Feindbild) – als Geruecht gekennzeichnet."""
        if a <= 0.004: return
        QS = drei.QS; x0, y0, x1, y1 = 1150, 150, 1820, 660; o.plate((x0, y0, x1, y1), a, border=ROT); o.plate((x0, y0, x1, y1), a, border=ROT); lay = o._layer(); d = ImageDraw.Draw(lay); A = lambda v: int(255 * a * v)
        for (cx, cy, rr) in ((1112, 706, 17), (1066, 744, 12), (1030, 772, 8)): d.ellipse(((cx - rr) * QS, (cy - rr) * QS, (cx + rr) * QS, (cy + rr) * QS), fill=(10, 15, 25, A(0.9)), outline=(*ROT, A(1.0)), width=2 * QS)
        h1 = 1 - ramp(t, 195.7, 196.3); h2 = ramp(t, 196.1, 196.7)
        if h1 > 0:
            L = lambda pts, w=3, v=1.0: d.line([(x * QS, y * QS) for x, y in pts], fill=(*ROT, A(h1 * v)), width=w * QS)
            gx0, gx1, gy, gt = 1335, 1635, 610, 400; n = 5; P = [(gx0, gy), (gx0, gt)]
            for k in range(n): P += [(gx0 + (k + 0.0) * 30, gt - k * 34), (gx0 + (k + 0.0) * 30, gt - (k + 1) * 34), (gx0 + (k + 1) * 30, gt - (k + 1) * 34)]
            for k in range(n - 1, -1, -1): P += [(gx1 - (k + 1) * 30, gt - (k + 1) * 34), (gx1 - k * 30, gt - (k + 1) * 34), (gx1 - k * 30, gt - k * 34)]
            P += [(gx1, gt), (gx1, gy)]; d.polygon([(x * QS, y * QS) for x, y in P], fill=(40, 20, 22, A(0.9 * h1))); L(P + [P[0]]); L([(1230, gy), (1740, gy)], 2, 0.7)
            fen = [(gx0 + 42 + i * 82, 430 + j * 84) for j in range(2) for i in range(3) if not (j == 1 and i == 1)] + [(gx0 + 124, 318)]
            d.rectangle(((gx0 + 124) * QS, 528 * QS, (gx0 + 176) * QS, gy * QS), fill=(6, 8, 14, A(h1)), outline=(*ROT, A(h1)), width=2 * QS)
            for k, (fx, fy) in enumerate(fen):
                tk = 190.9 + 0.33 * ((k * 3) % 6); gl = ramp(t, tk, tk + 0.25); bl = pulse(t, tk, tk + 0.9, 0.12, 0.6)
                d.rectangle((fx * QS, fy * QS, (fx + 52) * QS, (fy + 62) * QS), fill=(int(6 + 110 * gl), 8, 14, A(h1)), outline=(*ROT, A(h1)), width=2 * QS)
                if bl > 0:
                    cx, cy = fx + 26, fy + 34
                    for q in range(8): an = q * math.pi / 4 + 0.3; d.line([((cx + 10 * math.cos(an)) * QS, (cy + 10 * math.sin(an)) * QS), ((cx + 30 * math.cos(an)) * QS, (cy + 30 * math.sin(an)) * QS)], fill=(255, 190, 150, A(h1 * bl)), width=3 * QS)
                    d.ellipse(((cx - 9) * QS, (cy - 9) * QS, (cx + 9) * QS, (cy + 9) * QS), fill=(255, 230, 200, A(h1 * bl)))
        if h2 > 0:
            gy = 600; xs = [1245, 1365, 1485, 1605, 1725]
            for k, cx in enumerate(xs):
                w = pulse(t, 199.7 + 0.2 * k, 201.6, 0.3, 0.3); col = tuple(int(c0 + (c1 - c0) * w) for c0, c1 in zip((150, 164, 188), ROT)); F = (*col, A(h2)); s = (1.0, 0.94, 0.62, 0.98, 0.9)[k]; hh = 250 * s
                R_ = lambda bx: [(cx + bx[0] * s) * QS, (gy - bx[1] * s) * QS, (cx + bx[2] * s) * QS, (gy - bx[3] * s) * QS]
                d.ellipse(R_((-21, 250, 21, 208)), fill=F)
                if k in (1, 3): d.polygon([((cx - 24 * s) * QS, (gy - 200 * s) * QS), ((cx + 24 * s) * QS, (gy - 200 * s) * QS), ((cx + 46 * s) * QS, gy * QS), ((cx - 46 * s) * QS, gy * QS)], fill=F)       # Frau im langen Rock
                else: d.rounded_rectangle(R_((-30, 202, 30, 96)), 8 * QS, fill=F); d.rectangle(R_((-27, 100, -4, 0)), fill=F); d.rectangle(R_((4, 100, 27, 0)), fill=F)
                if k == 0: d.rectangle(R_((-34, 250, 34, 243)), fill=F); d.rectangle(R_((-20, 268, 20, 243)), fill=F)                                                   # Hut
                if k == 4: d.line([((cx + 40 * s) * QS, (gy - 120 * s) * QS), ((cx + 52 * s) * QS, gy * QS)], fill=F, width=5 * QS); d.polygon([((cx - 30 * s) * QS, (gy - 245 * s) * QS), ((cx + 30 * s) * QS, (gy - 245 * s) * QS), ((cx + 22 * s) * QS, (gy - 262 * s) * QS), ((cx - 22 * s) * QS, (gy - 262 * s) * QS)], fill=F)   # Alter mit Stock und Muetze
            d.line([(1190 * QS, gy * QS), (1780 * QS, gy * QS)], fill=(150, 164, 188, A(h2 * 0.6)), width=2 * QS)
        o.im.alpha_composite(lay); o.used = True
        o.text((x0 + 28, y0 + 20), "THE RUMOUR", "Inter-Bold.otf", 34, ROT, a, "l", 4.0, shadow=False)
        o.text((x1 - 28, y0 + 28), "BELGIUM", "Inter-Medium.otf", 22, HELL, a * h1, "r", 3.0, shadow=False); o.text((x1 - 28, y0 + 28), "THE ENEMY?", "Inter-Bold.otf", 22, ROT, a * h2, "r", 3.0, shadow=False)

    def zeitstrahl(self, o, t, za):
        """64 Tage bis Heiligabend – derselbe Balken wie die 145 Tage in w02 (1 AUG–24 DEC), Stand 21 OCT."""
        if za <= 0.004: return
        o.plate((-10, -10, 1930, 1090), 0.86 * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 210.1, 211.5)); d0 = datetime.date(1914, 8, 1); n = (datetime.date(1914, 10, 21) - d0).days
        tage = int(round(145 - (n + 0) * u)); xm = x0 + (x1 - x0) * (n / 145.0) * u
        o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(xm, y), (x1, y)], AMBER, 6.0, za)
        for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
            xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
        o.dot((x0, y), 7, HELL, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 22, HELL, za * 0.8, "m", 2.0)
        o.dot((x1, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, AMBER, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
        o.dot((xm, y), 10, AMBER, za, outline=(255, 255, 255)); a = za * ramp(t, 211.3, 211.7); o.text((xm, y + 62), "21 OCTOBER", "Inter-Bold.otf", 26, AMBER, a, "m", 2.0)
        o.text((960, 330), f"{tage}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 500), "DAYS TO CHRISTMAS EVE", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)

    def noten(self, o, cam, t, xf, a):
        """Aus den Fenstern steigen Noten (der ganze Zug singt): stetig steigend, weich ein und aus."""
        if a <= 0.004: return
        Z = self.W.zug; lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS
        for i in range(4, 40, 3):
            for k in range(2):
                ph = (t * 0.42 + 0.37 * i + 0.5 * k) % 1.0; q = cam.px((xf + Z.fen[i] + 0.5 * math.sin(i * 1.3 + ph * 4.0), -1.7, 3.3 + 4.2 * ph))
                if q is None or not (-50 < q[0] < 1970): continue
                s = float(np.clip(260.0 / q[2], 0.35, 1.5)); al = int(235 * a * min(1.0, ph * 5) * (1 - ph) ** 0.8); x, y = q[0], q[1]; c = (*TEXT, al)
                d.ellipse(((x - 8 * s) * QS, (y - 6 * s) * QS, (x + 8 * s) * QS, (y + 6 * s) * QS), fill=c); d.line([((x + 7 * s) * QS, y * QS), ((x + 7 * s) * QS, (y - 30 * s) * QS)], fill=c, width=max(1, int(2.6 * s * QS)))
                d.line([((x + 7 * s) * QS, (y - 30 * s) * QS), ((x + 19 * s) * QS, (y - 21 * s) * QS)], fill=c, width=max(1, int(3.4 * s * QS)))
        o.im.alpha_composite(lay); o.used = True

    def blaetter(self, o, t):
        """Papiere des Regiments faechern sich auf (jedes Blatt gleitet weich herein): Sinnbild fuer „every scrap of paper“. Aufschriften ERFUNDEN (Gattungen)."""
        QS = drei.QS
        for k, (ti, dx, dy, an) in enumerate((("Kriegstagebuch", 0, 0, -7.0), ("Stammrolle", 150, 34, 5.0), ("Verlustliste", 40, 190, 3.0), ("Feldpostbrief", 230, 230, -5.0), ("Regimentsbefehl", 110, 390, 8.0))):
            a = ramp(t, 232.5 + 0.8 * k, 233.1 + 0.8 * k) * (1 - ramp(t, 238.3, 238.9))
            if a <= 0.004: continue
            if k not in self._blatt:
                w, h = 330 * QS, 400 * QS; im = Image.new("RGBA", (w, h), (226, 214, 188, 255)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w - 1, h - 1), outline=(120, 104, 80, 255), width=2 * QS)
                d.text((24 * QS, 22 * QS), ti, font=drei.font("LiberationSerif-Bold.ttf", 30), fill=(40, 34, 28, 255)); d.text((24 * QS, 62 * QS), "K. B. Res.-Inf.-Regt. 16", font=drei.font("LiberationSerif-Italic.ttf", 19), fill=(70, 60, 50, 255))
                rr = np.random.default_rng(k)
                for z in range(11): d.line([(24 * QS, (112 + z * 25) * QS), ((24 + rr.uniform(170, 285)) * QS, (112 + z * 25) * QS)], fill=(96, 86, 74, 255), width=max(1, int(2 * QS)))
                self._blatt[k] = im.rotate(an, Image.BICUBIC, expand=True)
            im = self._blatt[k]; e = ease(a); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); lay = Image.blend(lay, im, min(1.0, a * 0.96)); o.im.alpha_composite(lay, (int((1180 + dx + 40 * (1 - e)) * QS), int((150 + dy) * QS))); o.used = True

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        ta = t + self.A0; R, W = self.R, self.W; t = ta; bloom, vig = 0.45, 0.35; xf = 0.0
        def sonne(an):
            if self._sonne != an:
                if an: W.rhein_schatten()
                else: R.sonne(())
                self._sonne = an
        if t < 201.7:
            W.bauen("lech"); W.lech_licht(); sonne(False); cam = KG.fahrt(self.k_l, t); W.lech_bild(cam, t)
        elif t < 213.12:
            W.bauen("gbf"); W.gbf_licht(); sonne(False); cam = KG.fahrt(self.k_g, t); W.gbf_bild(cam, t); bloom, vig = 0.8, 0.5
        elif t < 223.15:
            W.bauen("rhein"); W.rhein_licht(); sonne(True); cam = KG.fahrt(self.k_r, t); xf = self.xr(t); W.rhein_bild(cam, t, xf, wer="wink" if t > 218.0 else "guck")
        elif t < 242.45:
            W.bauen("rhein"); W.rhein_licht(); sonne(True); xab = self.xr(t) + W.zug.S0 + 4 * W.zug.TEIL + reise.LW / 2; cam = versetzt(KG.fahrt(self.k_i, t), xab); W.rhein_bild(cam, t, self.xr(t), abteil=xab); vig = 0.5
        elif t < 260.55:
            W.bauen("aachen"); W.aachen_licht(); sonne(False); xf = self.xa(t); cam = versetzt(KG.fahrt(self.k_a, t), xf + 41.8); W.aachen_bild(cam, t, xf, self.xg(t))
        elif t < 271.65:
            W.bauen("belg"); W.nacht_licht(1.55); sonne(False); cam = KG.fahrt(self.k_b, t); xf = self.xb(t); W.belg_bild(cam, t, xf); bloom, vig = 0.6, 0.5
        elif t < 289.65:
            W.bauen("loewen"); W.nacht_licht(1.75); sonne(False); cam = KG.fahrt(self.k_w, t); xf = self.xw(t); W.loewen_bild(cam, t, xf, glut=0.5 * ramp(t, 282.0, 283.8) * (1 - ramp(t, 288.2, 289.4))); bloom, vig = 0.7, 0.5
        else:
            W.bauen("lille"); W.lille_licht(); sonne(False); cam = KG.fahrt(self.k_h, t); W.lille_bild(cam, t, schein=ramp(t, 298.6, 300.2)); bloom, vig = 0.9, 0.5
        o = Overlay(cam)
        # ---- Karten (zuerst: KG.zoom vergroessert den bisherigen Auftrag)
        for (a0, a1, b0, b1, von, nach, t0, t1, tz) in ((201.0, 201.5, 203.9, 204.5, "lech", "lech", 0.0, 1.0, (203.3, 204.5)), (212.7, 213.1, 215.2, 215.9, "lech", "rued", 213.1, 215.0, (214.7, 215.9)),
                                                        (241.9, 242.4, 244.7, 245.4, "rued", "aachen", 242.6, 244.5, (244.2, 245.4)), (260.0, 260.5, 261.8, 262.5, "aachen", "luett", 260.5, 261.8, (261.5, 262.5)),
                                                        (271.2, 271.6, 272.8, 273.5, "luett", "loew", 271.5, 272.8, (272.5, 273.5)), (289.2, 289.6, 292.5, 293.3, "loew", "lille", 289.8, 291.5, (292.1, 293.3))):
            if a0 < t < b1: self.strecke(o, t, ramp(t, a0, a1) * (1 - ramp(t, b0, b1)), von, nach, t0, t1, tz)
        # ---- 181,6–201,5 Lechfeld: Stricke, Geruecht
        if t < 201.7:
            KG.schild(o, W.l_wenzl, "WENZL", auf(t, 182.3, 184.3), 90, -80, 28, AMBER)
            KG.tafel(o, "1 PER 3 MEN", "A READY-MADE NOOSE · IN ONE COMPANY", auf(t, 186.6, 189.0))
            self.geruecht(o, t, auf(t, 189.2, 201.2, 0.4))
        # ---- 201,8–213 Verladen, Zeitstrahl
        KG.tafel(o, "21 OCTOBER 1914", "EARLY HOURS · FREIGHT STATION", auf(t, 201.8, 206.5))
        if 201.7 <= t < 213.12:
            KG.schild(o, W.g_wenzl, "WENZL", auf(t, 207.0, 209.7), 100, -70, 28, AMBER)
            self.zeitstrahl(o, t, auf(t, 209.9, 213.2, 0.4))
        # ---- 215–223 Rhein
        if 213.12 <= t < 223.15:
            KG.tafel(o, "THE RHINE", "NEAR RÜDESHEIM", auf(t, 215.8, 218.9)); KG.schild(o, W.r_denkmal, "NIEDERWALD MONUMENT", auf(t, 216.5, 219.2), 90, -50, 26, TEXT)
            KG.schild(o, W.r_wenzl, "WENZL", auf(t, 219.6, 221.0), -80, -90, 28, AMBER)
            self.noten(o, cam, t, xf, ramp(t, 220.2, 220.8) * (1 - ramp(t, 222.6, 223.0))); KG.tafel(o, "“DIE WACHT AM RHEIN”", None, auf(t, 221.1, 223.0, 0.3))
        # ---- 223–242 der Mann am Fenster (unbenannt)
        if 223.15 <= t < 242.45:
            KG.tafel(o, "A MAN FROM THE 1ST COMPANY", None, auf(t, 223.7, 228.6)); self.blaetter(o, t)
            p = W.r_mann; KG.schild(o, (p[0] + xab, p[1], p[2]), "?", auf(t, 239.3, 241.9), 150, -20, 44, TEXT)
        # ---- 245–260 vor Aachen
        if 242.45 <= t < 260.55:
            KG.tafel(o, "BRITISH PRISONERS OF WAR", None, auf(t, 247.4, 250.3), farbe=KHAKI); KG.schild(o, W.a_wenzl, "WENZL", auf(t, 250.7, 254.4), -90, -110, 28, AMBER)
        # ---- 262–271 Belgien bei Nacht
        if 260.55 <= t < 271.65:
            KG.schild(o, W.b_wenzl, "WENZL", auf(t, 262.9, 264.9), 90, -90, 28, AMBER)
        # ---- 273–289 Loewen
        if 271.65 <= t < 289.65:
            KG.tafel(o, "LOUVAIN", "AROUND MIDNIGHT", auf(t, 273.4, 276.7)); KG.schild(o, (W.w_bib[0], W.w_bib[1], 14.0), "UNIVERSITY LIBRARY", auf(t, 277.0, 279.7), 90, -70, 26, TEXT)
            KG.tafel(o, "BURNED · AUGUST 1914", "LOUVAIN UNIVERSITY LIBRARY", auf(t, 279.9, 285.0), farbe=ROT); KG.schild(o, W.w_strick, "ROPE", auf(t, 286.2, 289.2), 90, -80, 24, TEXT)
        # ---- 293–304 Lille
        if t >= 289.65:
            KG.tafel(o, "LILLE", "COURTYARD OF THE STOCK EXCHANGE", auf(t, 293.5, 298.7)); KG.schild(o, W.i_wenzl, "WENZL", auf(t, 295.4, 298.5), 90, -90, 28, AMBER)
            KG.schild(o, (0.0, 1500.0, 70.0), "NORTH", auf(t, 300.6, 304.3), 0, -150, 26, TEXT, dot=False)
        fade = ramp(t, self.A0, self.A0 + 0.3) * (1 - ramp(t, self.A0 + self.DUR - 0.3, self.A0 + self.DUR)) * (1.0 - max(0.0, 1.0 - abs(t - 223.15) / 0.3))
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
