"""k · Die Linie (8:37,4–10:06,2): die Front steht – wer ueber das Feld laeuft, faellt – die Maenner graben sich ein, aus Loechern werden Graeben,
aus Graeben eine Linie – der Platz des Regiments: 10 km suedlich von Ypern, vor Messines – 1 400 von 3 000 – Gefreiter Josef Wenzl, 2. Kompanie –
sein Weg: Abloesung bei Nacht vom Dorf den Hang hinunter – Wasser bis zu den Knien, der Lehm rutscht, Essen nur im Dunkeln – 3–4 Tage unten,
4 Tage oben – was vor ihm liegt: Brustwehr, Draht, Gras, englischer Draht, ihre Brustwehr, ihr Graben – weniger als 100 m von 700 km.
Machart: Vogelperspektive auf das Modell messines.py, Nahes in runden Lupen. Zeiten = Sekunden der Aufnahme (quellen/wortzeiten-178-614s.json), ta = t + A0.

Einstellungen (weich ueberblendet):  1 Feld im Regen, Laeufer fallen (Lupe auf einen von ihnen), Eingraben im Zeitraffer, rote Linie (517,4–530,9) · Karte Ypern–Messines (530,3–537,9)
· 2 Antreten: 1 400 von 3 000, Lupe Wenzl (537,3–550,7) · 3a Weg in der Daemmerung (–554,0) · 3b Abloesung verlaesst das Dorf (–558,0) · 3c Hang und
Muendung, Lupe Wenzl im Gaensemarsch, Leuchtkugel steigt im Bild, alle erstarren (–564,5) · 4 Graben bei Tag: Schnitt-Lupen Wasser / Rutsch / Essentraeger bei Nacht (–576,3) · 5 Takt 3–4 Tage
unten / 4 Tage oben (–581,7) · 6 Fahrt quer ueber das Niemandsland mit Tafeln, Mass „< 100 M“ (–600,5) · 7 Karte der Westfront, 700 km (–606,2, Abblende).

ANNAHMEN (zusaetzlich zu denen in messines.py): Die vier Laeufer und die Schuesse von drueben sind Sinnbild fuer den Satz „wer ueber das Feld laeuft,
stirbt“ (stilisiert, ohne Blut). Das Eingraben ist ein Zeitraffer (Wochen in 7 s); dass Deutsche und Briten zugleich schanzen, ist vereinfacht.
Tafel „FLANDERS · NOVEMBER 1914“ fuer das Erstarren der Front. Der Antreteplatz und die Aufstellung sind ein SCHAUBILD (1 400 besetzte von 3 000
Plaetzen; Wenzl im ersten Glied der 2. Kompanie). Frontverlauf auf der Karte: Linie des Modells, Bogen um Ypern grob; Breite des Regimentsabschnitts
angenommen. Die Abloesung als endloser Gaensemarsch, die Gegenkolonne im zweiten Verbindungsgraben, Leuchtkugel, Essentraeger zu zweit, Ratte,
Schoepfer und Faschinen sind angenommene Alltagsbilder. Der bernsteinfarbene Punkt im Takt-Bild ist eine Marke (kein gehender Mann).
Die drei Graben-Lupen sind SCHNITTBILDER (die vordere Wand ist weggeschnitten, Blick fast waagrecht) – eine Darstellungsform, kein realer Blick.
Unter der Leuchtkugel erstarrt die Kolonne (ab 561,4); Hoehe, Ort und Dauer der Kugel sind angenommen. Karte Ypern: Kanaele, Lys und Strassen
nur grob eingetragen, Kemmelberg (156 m) als Hoehenmarke. Der Wechsel kniend -> stehend in der Schanz-Lupe ist eine Bildblende."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, innen as I, messines as MS
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
K = KG.Karte1914
YPERN = (2.885, 50.851); GHEL = (2.994, 50.834); MESS = (2.897, 50.765)
ll = lambda p: (front.LON0 + p[0] / front.MX, front.LAT0 + p[1] / front.MY)
BOGEN = [(2.89, 50.935), (2.955, 50.905), (2.985, 50.87), (2.965, 50.845), (2.925, 50.832)]                       # Bogen um Ypern, grob (Annahme)
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
ZMAX = 1.35
BLAU_K, WEG_K = (62, 92, 132), (74, 82, 100)
KARTE_LINIEN = (([(2.84, 50.95), (2.858, 50.895), (2.885, 50.851), (2.936, 50.806), (2.965, 50.790), (3.000, 50.768)], BLAU_K, 3.0),                       # Yserkanal, Kanal Ypern–Comines
                ([(2.86, 50.675), (2.93, 50.71), (2.95, 50.75), (3.00, 50.765), (3.04, 50.78), (3.12, 50.795)], BLAU_K, 3.5),                              # Lys
                ([(2.885, 50.851), (2.94, 50.845), (2.994, 50.834), (3.12, 50.797)], WEG_K, 2.0), ([(2.885, 50.851), (2.892, 50.81), (2.882, 50.786), (2.897, 50.765), (2.880, 50.727), (2.88, 50.69)], WEG_K, 2.0),
                ([(2.897, 50.765), (2.953, 50.745), (3.00, 50.765)], WEG_K, 2.0), ([(2.822, 50.770), (2.882, 50.786), (2.953, 50.807)], WEG_K, 2.0))
SCHNITT = ((550.7, 0.4), (554.0, 0.4), (558.0, 0.4), (564.5, 0.4), (576.3, 0.35), (581.7, 0.35))                   # Mitte, halbe Dauer der Ueberblendungen
LAUF = ((0, 519.85, 521.45), (1, 520.15, 522.05), (2, 520.65, 521.95), (3, 520.40, 522.35))                        # die vier Laeufer: Nr, Start, Fall
V_GANG = 0.95                                                                                                      # Abloesung: Schritt im Dunkeln (m/s)

def quad(a):
    h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def name(o, xy, s, col=HELL, alpha=1.0, size=22): o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def le(t, a, b): return ramp(t, a, a + 0.5) * (1 - ramp(t, b - 0.4, b))
def sm(t, a, b): return ease(ramp(t, a, b))
def tau(t):                                                                                     # unter der Leuchtkugel verharrt die Kolonne (Gang bleibt an die Strecke gebunden)
    u = min(1.0, max(0.0, (t - 561.4) / 0.5)); return t if t <= 561.4 else 561.4 + 0.5 * (u - u * u / 2)
def schnittcam(target, dist, az, el, fov, h, oben=1.8):
    """Lupenkamera fuer ein Schnittbild: die Nahebene liegt in der Schnittflaeche (h = waagrechter Abstand Auge–Schnitt), alles davor faellt weg."""
    e = math.radians(el); c = Cam(target, dist, az, el, fov); c.near = max(0.3, h * math.cos(e) + (dist * math.sin(e) - oben) * math.sin(e) - 0.03); c.P = drei.perspective(fov, drei.W / drei.H, c.near, c.far); c.VP = c.P @ c.V; return c
def schild(o, cam, p, s_, a, dx, dy, size, col, **kw):
    """KG.schild, aber nie angeschnitten: naehern sich Tafel oder Ankerpunkt dem Bildrand, blendet sie stetig aus."""
    if a <= 0.004: return
    q = cam.px(p)
    if q is None: return
    w = 0.66 * size * len(s_) + 40; x0 = q[0] + dx - (w if dx < 0 else 0); a = a * ramp(min(x0, q[0]), 15.0, 110.0) * (1 - ramp(max(x0 + w, q[0]), 1810.0, 1905.0))
    KG.schild(o, p, s_, a, dx, dy, size, col, **kw)

def fahrt(keys, t):
    """Kamerafahrt ohne Ueberschwingen (monotone Hermite-Kurve je Groesse; Abstand logarithmisch)."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2)); h = np.diff(T)[:, None]; d = np.diff(V, axis=0) / h
    M = np.zeros_like(V); ok = d[:-1] * d[1:] > 0; w1 = 2 * h[1:] + h[:-1]; w2 = h[1:] + 2 * h[:-1]
    M[1:-1] = np.where(ok, (w1 + w2) / (w1 / np.where(ok, d[:-1], 1.0) + w2 / np.where(ok, d[1:], 1.0)), 0.0)
    hh = T[i + 1] - T[i]; u = (t - T[i]) / hh; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * hh * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * hh * M[i + 1]
    return Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])

class Szene:
    name = "k_linie"; A0 = 517.4; DUR = 88.8; out = "k_linie.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = MS.Messines(R); self.K = K(); self._k = {}; r = np.random.default_rng(8)
        gx = self.gx = float(W.gx(MS.YW)); bx = self.bx = float(W.bx(MS.YW)); YW = MS.YW; mi = self.mi = (gx + bx) / 2; zb = self.zb = float(W.H(gx, YW)); mx, my = MS.MX, MS.MY; fx, fy = MS.FELD; zf = float(W.H(fx, fy)); wf = W.wenzl_feld
        self.k1 = [(517.4, (gx - 14.0, 1022.0, zb, 70.0, 8.0, 40.0, 36.0)), (519.7, (gx - 6.5, 1022.5, zb, 38.0, 10.0, 36.0, 36.0)), (522.6, (gx - 6.0, 1020.0, zb, 35.0, 12.0, 35.0, 36.0)), (525.7, (gx - 3.0, 1015.0, zb, 37.0, 10.0, 34.0, 36.0)),
                   (528.0, (gx - 6.0, 1042.0, zb, 72.0, 6.0, 30.0, 36.0)), (529.7, (gx - 20.0, 1060.0, zb, 250.0, 2.0, 52.0, 36.0)), (531.2, (-520.0, 1050.0, zb, 1700.0, 0.0, 75.0, 36.0)), (533.6, (-500.0, 1050.0, zb, 1900.0, 0.0, 76.0, 36.0))]
        self.k2 = [(533.6, (fx - 9, fy, zf, 104.0, 270.0, 40.0, 38.0)), (538.0, (fx - 9, fy, zf, 102.0, 270.0, 40.0, 38.0)), (545.6, (fx - 9, fy - 2, zf, 95.0, 270.0, 40.0, 38.0)), (547.4, (wf[0] - 9, wf[1] + 9, zf, 60.0, 270.0, 38.0, 38.0)), (551.2, (wf[0] - 9, wf[1] + 9, zf, 55.0, 270.0, 38.0, 38.0))]
        self.weit = (-470.0, 1010.0, 42.0)
        zd = float(W.H(mx, my)); sj = self.sj = float(W.w_ab[1][np.argmax(W.w_ab[0][:, 0] < MS.XG + 0.7)]); self.wnr = int(round((sj - 1.2 - V_GANG * tau(563.8)) / 1.7))
        wa = W.w_ab; azw = math.degrees(math.atan2(wa[0][60][0] - wa[0][0][0], wa[0][60][1] - wa[0][0][1])) + 180.0 + 32.0; ia, ib = int(np.argmax(wa[1] > 76.0)), int(np.argmax(wa[1] > 98.0))
        im_ = (ia + ib) // 2; self.k3b = [(553.5, (wa[0][ia][0], wa[0][ia][1], wa[2][ia] + 3.0, 60.0, azw - 25.0, 12.0, 38.0)), (554.6, (wa[0][ia][0], wa[0][ia][1], wa[2][ia] + 2.6, 58.0, azw - 22.0, 13.0, 38.0)), (556.6, (wa[0][im_][0], wa[0][im_][1], wa[2][im_] + 1.0, 46.0, azw + 1.0, 24.0, 38.0)), (558.5, (wa[0][ib][0], wa[0][ib][1], wa[2][ib] + 1.0, 43.0, azw + 5.0, 23.0, 38.0))]
        self.k3c = [(557.5, (-560.0, 1012.0, float(W.H(-560.0, 1012.0)), 360.0, 272.0, 27.0, 38.0)), (560.6, (gx + 15.0, MS.YAB - 5.0, zb, 64.0, 276.0, 34.0, 38.0)), (562.6, (gx + 2.0, MS.YAB + 5.0, zb + 3.0, 70.0, 280.0, 14.0, 38.0)), (565.0, (gx + 1.0, MS.YAB + 5.0, zb + 3.0, 66.0, 281.0, 13.0, 38.0))]
        self.k4 = [(564.0, (gx - 2.5, YW + 5.0, zb, 36.0, 14.0, 44.0, 36.0)), (569.9, (gx - 1.5, YW + 7.5, zb, 31.0, 13.0, 44.0, 36.0)), (573.6, (gx - 0.5, YW + 12.0, zb, 33.0, 12.0, 44.0, 36.0)), (576.8, (gx + 9.0, 1030.0, zb, 52.0, 10.0, 46.0, 36.0))]
        z1 = zb + 0.4
        self.k6 = [(581.2, (gx + 0.3, YW, z1, 16.0, 180.0, 22.0, 36.0)), (582.6, (gx + 0.1, YW, z1, 17.0, 180.0, 22.0, 36.0)), (584.6, (gx - 1.6, YW, z1, 20.0, 180.0, 22.0, 36.0)), (586.7, (gx - 15.5, YW, z1, 30.0, 180.0, 24.0, 36.0)), (589.5, (mi, YW, z1, 33.0, 180.0, 25.0, 36.0)),
                   (592.5, (bx + 15.5, YW, z1, 30.0, 180.0, 24.0, 36.0)), (594.3, (bx + 2.2, YW, z1, 22.0, 180.0, 22.0, 36.0)), (595.9, (bx + 0.2, YW, z1, 20.0, 180.0, 22.0, 36.0)), (598.3, (mi, YW - 12.0, z1, 150.0, 180.0, 40.0, 36.0)),
                   (600.5, (mi, YW - 12.0, z1, 168.0, 180.0, 42.0, 36.0)), (605.6, (-400.0, 1000.0, z1, 2600.0, 180.0, 70.0, 36.0))]
        self.regen = np.stack([r.uniform(-200, 2100, 520), r.uniform(0, 1300, 520), r.uniform(0.6, 1.0, 520)], 1)
        L = [ll(p) for p in W.fern_d]; self.linie = BOGEN + [p for p in L if 50.70 < p[1] < 50.826]
        zm = zb + 3.0; self.l_mass = R.lines([np.array(((gx - 1.3, YW, zm), (bx + 1.3, YW, zm))), np.array(((gx - 1.3, YW - 3, zm), (gx - 1.3, YW + 3, zm))), np.array(((bx + 1.3, YW - 3, zm), (bx + 1.3, YW + 3, zm)))])
        self.p_wehr = (gx - 1.5, YW, zb + 0.85); self.p_draht = (gx - 15.5, YW, zb + 1.1); self.p_gras = (mi + 7.0, YW, zb + 0.1); self.p_bdraht = (bx + 15.5, YW, zb + 1.1); self.p_bwehr = (bx + 1.5, YW, zb + 0.85); self.p_bgraben = (bx, YW, zb - 0.5)

    # ------------------------------------------------------------------------------------------------ Helfer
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
    def regen_a(self, cam, nacht=0.0): return float(np.clip(1.25 - cam.dist / 500.0, 0.25, 1.0)) * (1 - 0.45 * nacht) * 0.75
    def ende(self, o, nacht=0.0): return self.R.end(o.im if o.used else None, bloom=0.42 + 0.25 * nacht, thr=1.0 - 0.15 * nacht, vig=0.32 + 0.12 * nacht, fade=1.0)
    def lbild(self, t=None):
        im = quad(self.R.end(None, bloom=0.4, thr=1.0, vig=0.0, fade=1.0))
        if t is not None:                                                                        # Regen auch in der Lupe (Strichlage als Funktion der Zeit)
            d = ImageDraw.Draw(im, "RGBA"); n = im.size[0]; P = self.regen[:70]; y = (P[:, 1] / 1300.0 + t * 1.5 * P[:, 2]) % 1.2 - 0.1; x = (P[:, 0] + 200.0) / 2300.0 + (y - 0.5) * 0.14
            for xx, yy, k in zip(x, y, P[:, 2]): d.line([(xx * n, yy * n), ((xx + 0.012 * k) * n, (yy + 0.085 * k) * n)], fill=(215, 222, 232, int(95 * k)), width=max(1, int(n * 0.0035)))
        return im
    def lupe(self, o, cam, bild, p3, ein, titel=None, unter=None, mitte=(1490, 360), r=235, seite="l"):
        if bild is None or ein <= 0.004: return
        an = cam.px(p3)
        if an is not None: KG.lupe(o, bild, mitte, r, anker=(an[0], an[1]), titel=titel, unter=unter, seite=seite, ein=ein)
    def leben(self, cam, t, nacht=0.0, eimer=True, dorf=True):
        W = self.W; W.stellung(t, cam, nacht, eimer=eimer); W.rauch(t, nacht, dorf=dorf); W.voegel(t, cam, nacht); W.fuhrwerk(t)

    # ------------------------------------------------------------------------------------------------ 1 · Feld, Eingraben, Karte
    def s_feld(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k1, t); s = None if t < 522.6 else (t - 522.6) * 0.85; gr = 0.0 if s is None else s; lb = None; pl = (self.gx + 0.25, MS.YW, self.zb); e1 = le(t, 522.9, 525.8)
        W.licht(0.0); R.sonne([W.m_mitte, W.m_dorf], center=(self.gx - 20.0, 1012.0, self.zb), radius=170.0, soft=2.5, staerke=0.42); W._schatten = None
        def bild(c, ueb=None):
            W.welt(c, t, 0.0, grab=gr); W.schanzen(s, t, LAUF, tempo=1.0 if t < 525.9 else 1.5, ueb=ueb)
        if e1 > 0:                                                                               # Lupe; der Wechsel kniend -> stehend wird als Bildblende gerechnet (kein Sprung)
            lc = Cam((pl[0] - 0.1, pl[1], pl[2] + 0.35), 5.4, 28.0, 17.0, 24.0); ue = 0.0 if s is None else float(MS.s1(0.43, 0.57, float(W.grab(s, MS.YW))))
            if 0.0 < ue < 1.0: bild(lc, 0); la_ = self.lbild(t); bild(lc, 1); lb = Image.blend(la_, self.lbild(t), ue)
            else: bild(lc); lb = self.lbild(t)
        eL = le(t, 519.75, 522.55); lt = ("DIGGING IN", "WHEREVER THEY LIE"); la = (pl[0], pl[1], pl[2] + 0.4)
        if eL > 0:                                                                               # Lupe auf einen der vier Laeufer: springt auf, laeuft, faellt (Ort wie in schanzen())
            nr, ts, tf = LAUF[1]; xe, yl, _ = W.tote[nr]; xs_ = xe + 4.6 * (tf - ts); xl = xs_ if t < ts else max(xe, xs_ - 4.6 * (t - ts)); zl = float(W.H(xl, yl))
            bild(Cam((xl - 0.6, yl, zl + 0.8), 8.6, 16.0, 11.0, 24.0)); lb = self.lbild(t); e1 = eL; lt = ("IN THE OPEN", "WHOEVER RUNS, FALLS"); la = (xl, yl, zl + 1.0)
        bild(cam); a = sm(t, 528.9, 530.1); a0 = 0.8 * ramp(t, 517.5, 517.9) * (1 - sm(t, 518.8, 519.9))
        if a0 > 0: R.line(W.l_rot, (1.0, 0.16, 0.12), 3.6, a0, emis=1.5, depth=False)
        if a > 0: R.line(W.l_rot, (1.0, 0.16, 0.12), 3.6, a * (0.35 + 0.65 * sm(cam.dist, 150.0, 400.0)), emis=1.5, depth=False); R.line(W.l_rot_nah, (1.0, 0.16, 0.12), 3.6, a * (1 - sm(cam.dist, 150.0, 400.0)) * 0.9, emis=1.5, depth=False)
        o = Overlay(cam); ka = ramp(t, 530.3, 531.0); self.regnen(o, t, self.regen_a(cam) * (1 - ka)); self.lupe(o, cam, lb, la, e1, lt[0], lt[1])
        KG.tafel(o, "THE FRONT STANDS STILL", "FLANDERS · NOVEMBER 1914", auf(t, 517.8, 522.3) * (1 - ka))
        KG.tafel(o, "HOLES · TRENCHES · ONE LINE", "WEEKS IN SECONDS", auf(t, 526.2, 530.4) * (1 - ka))
        self.karte_yp(o, t, ka)
        return self.ende(o)

    def karte_yp(self, o, t, ka1):
        """530,3–537,9 Karte: der Platz des Regiments in der Linie – 10 km suedlich von Ypern, vor Messines; am Ende hinein nach Messines."""
        if ka1 <= 0.004: return
        z = math.exp(math.log(ZMAX) * sm(t, 536.3, 537.9)); im, px0 = self.karte("yp"); mp0 = np.array(px0(*MESS)); QS = drei.QS; c = mp0 + (np.array((960.0, 540.0)) - mp0) / z
        if z > 1.0005: w, h = 1920 * QS / z, 1080 * QS / z; im = im.resize(im.size, Image.BILINEAR, box=(c[0] * QS - w / 2, c[1] * QS - h / 2, c[0] * QS + w / 2, c[1] * QS + h / 2))
        px = lambda lo, la: tuple((np.array(px0(lo, la)) - c) * z + (960.0, 540.0)); self.lege(o, im, ka1); zt = ka1
        for (L_, col_, br_) in KARTE_LINIEN: KG.strich(o, KG.glatt([px(*p) for p in L_], 2), 1.0, col_, br_, ka1 * 0.8)             # Kanaele, Lys, Strassen (grob)
        q_ = px(2.905, 50.826); o.text((q_[0] + 8, q_[1] - 4), "CANAL", "Inter-Medium.otf", 13, (96, 128, 170), zt * 0.9, "l", 1.5); q_ = px(3.045, 50.772); o.text((q_[0], q_[1] + 8), "LYS", "Inter-Medium.otf", 13, (96, 128, 170), zt * 0.9, "l", 1.5)
        q_ = px(2.815, 50.779); o.line([(q_[0] - 11, q_[1] + 7), (q_[0], q_[1] - 9), (q_[0] + 11, q_[1] + 7), (q_[0] - 11, q_[1] + 7)], (150, 158, 172), 2.0, ka1 * 0.8); o.text((q_[0] + 16, q_[1] + 8), "156 M", "Inter-Medium.otf", 13, (150, 158, 172), zt * 0.8, "l", 1.0)
        Lp = KG.glatt([px(*p) for p in self.linie], 3); KG.strich(o, Lp, 1.0, ROT, 4.0, ka1); q = px(2.925, 50.884)
        for (lo, la, s_) in ((2.994, 50.834, "GHELUVELT"), (2.882, 50.786, "WYTSCHAETE"), (3.008, 50.763, "COMINES"), (2.880, 50.727, "PLOEGSTEERT"), (2.987, 50.873, "ZONNEBEKE"), (2.953, 50.807, "HOLLEBEKE"), (2.822, 50.770, "KEMMEL"), (2.953, 50.745, "WARNETON"), (2.892, 50.810, "ST. ELOI")):
            q_ = px(lo, la); o.dot(q_, 4, (150, 158, 172), ka1 * 0.8); o.text((q_[0] + 10, q_[1] - 9), s_, "Inter-Medium.otf", 15, (150, 158, 172), zt * 0.8, "l", 1.5); name(o, (q[0] + 120, q[1] - 14), "FRONT LINE", ROT, zt, 20)
        name(o, px(2.80, 50.80), "BRITISH", KHAKI, zt * 0.9, 22); name(o, px(3.03, 50.775), "GERMAN", GRAU, zt * 0.9, 22); name(o, px(3.06, 50.868), "BELGIUM", HELL, zt * 0.45, 20)
        yp, mp = px(*YPERN), px(*MESS); o.dot(yp, 8, TEXT, ka1, outline=(255, 255, 255)); o.text((yp[0] - 18, yp[1] - 18), "YPRES", "Inter-Bold.otf", 30, TEXT, zt, "r", 2.5)
        sek = [px(*p) for p in self.linie if 50.754 < p[1] < 50.777]; a = ka1 * ramp(t, 530.9, 531.5); KG.strich(o, sek, 1.0, AMBER, 7.0, a); o.dot(mp, 6 + 16 * (1 - ramp(t, 531.0, 532.2)), AMBER, a * 0.3)       # Abschnitt des Regiments
        a = zt * ramp(t, 531.2, 531.6); o.text((mp[0] + 26, mp[1] + 26), "16TH BAVARIAN RESERVE INFANTRY REGIMENT", "Inter-Medium.otf", 19, AMBER, a * (1 - ramp(t, 535.2, 535.6)), "l", 1.5)
        a = zt * ramp(t, 533.3, 533.7); xm = yp[0] - 64; o.line([(xm, yp[1]), (xm, mp[1])], HELL, 2.0, a * 0.9)
        for yy in (yp[1], mp[1]): o.line([(xm - 9, yy), (xm + 9, yy)], HELL, 2.0, a * 0.9)
        ym = (yp[1] + mp[1]) / 2; o.plate((xm - 150, ym - 28, xm - 16, ym + 28), a); o.text((xm - 83, ym - 17), "10 KM", "Inter-Bold.otf", 30, TEXT, a, "m", 2.0, shadow=False)
        a = ka1 * ramp(t, 535.7, 536.1); o.dot(mp, 7, AMBER, a, outline=(255, 255, 255)); o.plate((mp[0] + 20, mp[1] - 30, mp[0] + 232, mp[1] + 30), a); o.text((mp[0] + 38, mp[1] - 19), "MESSINES", "Inter-Bold.otf", 32, AMBER, a, "l", 2.5, shadow=False)

    # ------------------------------------------------------------------------------------------------ 2 · 1 400 von 3 000, Wenzl
    def s_antreten(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k2, t); glut = sm(t, 546.1, 547.0); leer = sm(t, 543.2, 544.1); lb = None; e1 = le(t, 546.7, 550.5); wf = W.wenzl_feld
        W.licht(0.0); W.schatten((MS.FELD[0] - 10.0, MS.FELD[1], 60.0), 150.0)
        def bild(c, gl, lu=False):
            W.welt(c, t, 0.0); W.rauch(t, 0.0); W.fuhrwerk(t); W.antreten(t, gl, leer, lupe=lu)
        if e1 > 0: bild(Cam((wf[0], wf[1] + 0.04, wf[2] + 1.47), 2.5, 256.0, 2.0, 24.0), 0.0, True); lb = self.lbild(t)
        bild(cam, glut); a = leer * (1 - ramp(t, 546.0, 546.6))
        if a > 0: R.line(W.l_halb, HELL, 2.6, a, depth=False)
        o = Overlay(cam); ka = (1 - ramp(t, 537.3, 537.9)) if t < 540 else 0.0
        self.regnen(o, t, self.regen_a(cam) * (1 - ka)); self.karte_yp(o, t, ka)
        KG.tafel(o, "REPLACEMENTS", None, auf(t, 538.0, 540.9))
        a = auf(t, 541.0, 546.2, 0.4); KG.tafel(o, "1,400 MEN", "EARLY DECEMBER 1914", a * (1 - ramp(t, 543.2, 543.6))); KG.tafel(o, "1,400 MEN", "OF 3,000 · NOT EVEN HALF", a * ramp(t, 543.2, 543.6))
        if leer > 0: q = (MS.FELD[0] + 16.0 - 12.5 * MS.RANG, MS.FELD[1] - 3 * MS.BLOCK, wf[2] + 0.3); KG.schild(o, q, "HALF", leer * (1 - ramp(t, 546.0, 546.6)), -70, -50, 24, HELL, dot=False)
        self.lupe(o, cam, lb, (wf[0], wf[1], wf[2] + 1.5), e1, "LANCE CORPORAL JOSEF WENZL", "2ND COMPANY")
        return self.ende(o)

    # ------------------------------------------------------------------------------------------------ 3a / 5 · der Weg; der Takt
    def s_weg(self, t):
        R, W = self.R, self.W; takt = t > 570.0; nacht = 0.30 if takt else 0.85 * sm(t, 550.6, 554.2); cam = Cam(self.weit, 900.0 - 5.0 * (t - (576.3 if takt else 550.7)), 90.0, 31.0, 38.0)
        W.licht(nacht); W.schatten((-300.0, 1010.0, 50.0), 800.0); W.welt(cam, t, nacht); self.leben(cam, t, nacht)
        to = 1.0 if takt else sm(t, 551.0, 553.5); al = 0.95 if takt else auf(t, 550.9, 555.0, 0.3)
        R.line(W.l_weg, AMBER, 9.0, 0.25 * al, emis=1.2, to=to, depth=False); R.line(W.l_weg, AMBER, 4.0, al, emis=1.6, to=to, depth=False)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht)); Wg = W.w_ab; Lw = float(Wg[1][-1]); pd = W.auf_weg(Wg, 0.0); pt = W.auf_weg(Wg, Lw - 14.0); pd = (pd[0], pd[1], pd[2] + 3.0); pt = (pt[0], pt[1], pt[2] + 3.0)
        if not takt:
            KG.schild(o, pd, "MESSINES", auf(t, 551.2, 555.0), 110, -30, 28, TEXT); KG.schild(o, pt, "FRONT TRENCH", auf(t, 553.0, 555.0), 90, -70, 26, TEXT); KG.tafel(o, "WENZL'S ROUTE", "EVERY FEW DAYS", auf(t, 551.0, 554.6))
        else:
            u = 1.0 - sm(t, 577.9, 578.7) + sm(t, 580.2, 581.3); x, y, z, _ = W.auf_weg(Wg, 6.0 + (Lw - 20.0) * u); q = cam.px((x, y, z + 3.0)); h1 = 1 - ramp(t, 577.9, 578.3) + ramp(t, 580.9, 581.3); h2 = ramp(t, 578.3, 578.7) * (1 - ramp(t, 580.2, 580.6)); a = auf(t, 576.0, 582.2, 0.3)
            mixc = lambda hh: tuple(int(c0 + (c1 - c0) * hh) for c0, c1 in zip((150, 158, 172), AMBER))
            KG.schild(o, pt, "3–4 DAYS", a, 130, -70, 34, mixc(h1), sub="FRONT TRENCH"); KG.schild(o, pd, "4 DAYS", a, 130, -30, 34, mixc(h2), sub="VILLAGE · REST")
            if q is not None: o.dot((q[0], q[1]), 22, AMBER, 0.25 * a); o.dot((q[0], q[1]), 11, AMBER, a, outline=(255, 255, 255))
            KG.tafel(o, "THE RHYTHM", "DOWN · UP · DOWN AGAIN", a)
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 3b · Abloesung verlaesst das Dorf
    def s_dorf(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k3b, t); nacht = 0.88
        W.licht(nacht); R.lights = [((p[0], p[1], p[2]), 16.0, (1.0, 0.62, 0.28)) for p in W.fenster[:4]]
        W.schatten((MS.MX - 100.0, MS.MY, 80.0), 420.0); W.welt(cam, t, nacht); self.leben(cam, t, nacht); W.kolonne(W.w_ab, t, cam, 700.0, v=V_GANG, atem=t); W.kolonne(W.w_auf, t, cam, 700.0, v=V_GANG)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht)); KG.tafel(o, "RELIEF ONLY AT NIGHT", "MESSINES · THE VILLAGE ON THE RIDGE", auf(t, 554.2, 558.6))
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 3c · den Hang hinunter in den vordersten Graben
    def s_hang(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k3c, t); nacht = 0.88; lb = None; e1 = le(t, 560.4, 564.3); lk = W.leuchtkugel(t - 561.2, (self.gx - 72.0, MS.YAB + 16.0))
        tt = tau(t); s = V_GANG * tt + self.wnr * 1.7; wo = W.auf_weg(W.w_ab, s); fein = (wo[0], wo[1], 11.0)
        def bild(c, rad):
            W.welt(c, t, nacht); self.leben(c, t, nacht); W.kolonne(W.w_ab, tt, c, rad, v=V_GANG, wenzl=self.wnr, fein=fein); W.kolonne(W.w_auf, tt, c, rad, v=V_GANG)
            if lk is not None: W.leuchtkugel_bild()
        W.licht(nacht)
        if lk is None: W.schatten((-600.0, 1020.0, 40.0), 430.0)
        else:                                                                                    # hartes kaltes Licht von der Leuchtkugel, Schatten wandern mit ihr
            p, k = lk; c0 = np.array((self.gx, MS.YAB, self.zb)); d = np.array(p) - c0; d /= np.linalg.norm(d); E = R.env; kw = MS.s1(0.25, 1.5, W._lk[2]); d = np.array(E["sunDir"]) * (1 - kw) + d * kw; d /= np.linalg.norm(d); c0 = np.array((-600.0, 1020.0, 40.0)) * (1 - kw) + c0 * kw; E["sunDir"] = tuple(d); E["sunCol"] = tuple(a_ * (1 - k) + b_ * k for a_, b_ in zip(E["sunCol"], (0.80, 0.88, 1.02)))
            E["skyCol"] = tuple(a_ * (1 - 0.35 * k) for a_ in E["skyCol"]); R.lights = [(p, 150.0, (0.7 * k, 0.78 * k, 0.9 * k))]; R.sonne([W.m_dorf, W.m_klein, W.m_moebel, W.m_feld, W.m_mitte, W.m_gd, W.m_gb, W.m_komm], center=tuple(c0), radius=430.0 - 300.0 * kw, soft=2.5 - 1.9 * kw, staerke=0.42 + 0.56 * k); W._schatten = None
        if e1 > 0:                                                                               # Lupe: aufgehellt (erst schwaches Nachtlicht, dann das kalte Licht der Kugel von vorn oben)
            kk = 0.0 if lk is None else lk[1]; L0 = R.lights; R.lights = list(L0)[:3] + [((wo[0] - 2.6, wo[1] + 0.4, wo[2] + 3.4), 9.0, tuple(v * (0.55 + 0.75 * kk) for v in (0.62, 0.70, 0.84)))]
            bild(Cam((wo[0], wo[1], wo[2] + 1.0), 6.2, 96.0, 26.0, 24.0), 40.0); lb = self.lbild(t); R.lights = L0
        bild(cam, 480.0)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht)); KG.tafel(o, "DOWN THE SLOPE", "THROUGH THE COMMUNICATION TRENCH", auf(t, 558.3, 563.9))
        self.lupe(o, cam, lb, (wo[0], wo[1], wo[2] + 1.6), e1, "WENZL", "INTO THE FRONT TRENCH", mitte=(1500, 310), seite="u")
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 4 · im Graben: Wasser, Lehm, Essen bei Nacht
    def s_graben(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k4, t); nacht = 0.88 * sm(t, 573.1, 574.0); gx, zb = self.gx, self.zb; zf = zb + 0.04 - MS.TIEF_F; xr = float(W.gx(MS.YR)); q = W.auf_weg(W.w_ab, self.sj - 7.6 + 0.62 * (t - 574.0)); mitte = (1490, 360); seite = "l"
        eA, eB, eC = le(t, 565.0, 569.9), le(t, 570.2, 573.5), le(t, 573.6, 576.2); lb = None; nxl, nyl = -math.sin(q[3]), math.cos(q[3]); nxl, nyl = (nxl, nyl) if nyl > 0 else (-nxl, -nyl)
        def bild(c, sn=None):
            W.welt(c, t, nacht); self.leben(c, t, nacht)
            if sn: R.draw(W.tmp[sn], I.tr(0, 0, 0))
            W.wenzl_wasser(t - 564.0); W.rutsch(t - 570.4); W.ratte(t, MS.YW + 16.0)
            if nacht > 0.05: W.traeger(t)
        W.licht(nacht); W.schatten((gx, MS.YW + 10.0, zb), 80.0); R.lights = [((q[0] - 0.3, q[1] + 0.25, q[2] + 0.45), 4.5, (1.0 * nacht, 0.68 * nacht, 0.32 * nacht))] + ([((q[0] - 1.5 * nxl, q[1] - 1.5 * nyl, q[2] + 2.2), 7.0, (0.42 * nacht, 0.46 * nacht, 0.56 * nacht))] if eC > 0 else []) if nacht > 0.05 else []        # abgeblendete Laterne des vorderen Traegers
        if eA > 0: W.schnitt(MS.YW - 1.7, "sA"); bild(schnittcam((gx - 0.30, MS.YW, zf + 1.0), 6.4, 0.0, 9.0, 24.0, 6.4 * math.cos(math.radians(9.0)) - 1.7), "sA"); lb = self.lbild(t); pa = (gx, MS.YW, zf + 1.5); ti = ("KNEE-DEEP IN WATER", "FOR DAYS"); ein = eA
        elif eB > 0: W.schnitt(MS.YR - 1.75, "sA"); bild(schnittcam((xr + 0.42, MS.YR + 0.1, zf + 0.95), 6.6, 4.0, 12.0, 24.0, 6.6 * math.cos(math.radians(12.0)) - 1.85), "sA"); lb = self.lbild(t); pa = (xr + 0.4, MS.YR, zf + 1.2); ti = ("THE CLAY WON'T HOLD", "WALLS CAVE IN"); ein = eB
        elif eC > 0:
            mitte = (440, 380); seite = "r"; nx, ny = -math.sin(q[3]), math.cos(q[3]); sg = 1.0 if ny > 0 else -1.0; nx, ny = sg * nx, sg * ny; W.schnitt_k(q[0] - 0.42 * nx, q[1] - 0.42 * ny, q[2], q[3])
            bild(schnittcam((q[0], q[1], q[2] + 0.95), 6.2, math.degrees(math.atan2(nx, ny)), 4.0, 24.0, 6.2 * math.cos(math.radians(4.0)) - 0.33, oben=0.55), "schnittk"); lb = self.lbild(t); pa = (q[0], q[1], q[2] + 1.6); ti = ("FOOD CARRIERS", "ONLY AFTER DARK"); ein = eC
        bild(cam)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht))
        if lb is not None: self.lupe(o, cam, lb, pa, ein, ti[0], ti[1], mitte=mitte, seite=seite)
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 6 / 7 · was vor ihm liegt; 700 km
    def s_quer(self, t):
        R, W = self.R, self.W; cam = fahrt(self.k6, t); W.licht(0.0); W.schatten((self.mi, MS.YW, self.zb), 130.0); W.welt(cam, t, 0.0); self.leben(cam, t, 0.0); W.wenzl_wasser(t - 564.0); W.rutsch(9.0); W.ratte(t, MS.YW + 1.0, 7.0, 6.0)
        am = auf(t, 597.5, 601.0, 0.4)
        if am > 0: R.line(self.l_mass, AMBER, 3.4, am, emis=1.6, depth=False)
        o = Overlay(cam); ka2 = ramp(t, 600.5, 601.2); self.regnen(o, t, self.regen_a(cam) * (1 - ka2))
        KG.schild(o, W.wenzl_kopf, "WENZL", auf(t, 581.9, 584.4), 120, -110, 26, AMBER)
        for (a0, a1, p, s, col, dx, dy) in ((584.4, 586.9, self.p_wehr, "PARAPET", TEXT, 40, -150), (585.9, 588.3, self.p_draht, "BARBED WIRE", TEXT, 60, -130), (587.6, 591.6, self.p_gras, "NO MAN'S LAND", HELL, -30, -170), (591.5, 594.6, self.p_bdraht, "BRITISH WIRE", KHAKI, -60, -130),
                                        (593.8, 596.6, self.p_bwehr, "BRITISH PARAPET", KHAKI, 110, -165), (594.8, 596.9, self.p_bgraben, "BRITISH TRENCH", KHAKI, -120, -95)):
            schild(o, cam, p, s, auf(t, a0, a1, 0.3), dx, dy, 30, col)
        KG.schild(o, (self.mi, MS.YW, self.zb + 3.0), "< 100 M", am, 0, -64, 42, AMBER, dot=False)
        if am > 0: KG.schild(o, (self.gx + 9.0, MS.YW, self.zb + 1.0), "GERMAN", am * 0.9, -70, 90, 24, GRAU, dot=False); KG.schild(o, (self.bx - 9.0, MS.YW, self.zb + 1.0), "BRITISH", am * 0.9, 70, 90, 24, KHAKI, dot=False)
        if ka2 > 0:                                                                                           # 600,5–606,2 die ganze Front: 700 km – und hier weniger als 100 m
            im, px = self.karte("wf"); self.lege(o, im, ka2); Lp = KG.glatt([px(*p) for p in WESTFRONT], 2); KG.strich(o, Lp, sm(t, 600.7, 602.2), ROT, 4.5, ka2)
            name(o, px(9.3, 50.6), "GERMANY", GRAU, ka2, 28); name(o, px(2.6, 48.3), "FRANCE", HELL, ka2 * 0.8, 28); name(o, px(4.9, 50.75), "BELGIUM", HELL, ka2 * 0.8, 19)
            q = px(2.75, 51.14); o.text((q[0] - 16, q[1] - 34), "NORTH SEA", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 600.8, 601.1), "r", 2.0); q = px(7.10, 47.45); o.text((q[0], q[1] + 16), "SWISS BORDER", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 601.9, 602.2), "m", 2.0)
            a = ka2 * ramp(t, 601.3, 601.7); q = px(4.5, 48.75); o.plate((q[0] - 120, q[1] + 30, q[0] + 120, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 44), "700 KM", "Inter-Bold.otf", 40, ROT, a, "m", 3.0, shadow=False)
            a = ka2 * ramp(t, 602.8, 603.2); q = px(*MESS); o.dot(q, 7 + 18 * (1 - ramp(t, 602.8, 603.8)), AMBER, a * 0.35); o.dot(q, 7, AMBER, a, outline=(255, 255, 255))
            o.line([(q[0] + 8, q[1] - 6), (q[0] + 70, q[1] - 60)], AMBER, 2.0, a); o.plate((q[0] + 70, q[1] - 100, q[0] + 300, q[1] - 22), a, border=AMBER); o.text((q[0] + 185, q[1] - 86), "< 100 M", "Inter-Bold.otf", 40, AMBER, a, "m", 2.0, shadow=False)
        return self.ende(o)

    # ------------------------------------------------------------------------------------------------ Bild
    def shot(self, t):
        for k, (m, _) in enumerate(SCHNITT):
            if t < m: return k
        return len(SCHNITT)
    def frame(self, t):
        t = t + self.A0; S = (lambda x: self.s_feld(x) if x < 533.6 else self.s_antreten(x), self.s_weg, self.s_dorf, self.s_hang, self.s_graben, self.s_weg, self.s_quer); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d:
                w = ease((t - (m - d)) / (2 * d)); A = S[k](t).astype(np.float32); B = S[k + 1](t).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[self.shot(t)](t)
        f = ramp(t, self.A0, self.A0 + 0.3) * (1 - ramp(t, self.A0 + self.DUR - 0.4, self.A0 + self.DUR))
        if f < 0.999: a = (a.astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
