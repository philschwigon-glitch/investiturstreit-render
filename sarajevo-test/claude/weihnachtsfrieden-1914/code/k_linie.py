"""k · Die Linie (8:39,0–10:07,8 der Aufnahme): die Front steht – wer ueber das Feld laeuft, faellt – die Maenner graben sich ein, aus Loechern werden
Graeben, aus Graeben eine Linie – der Platz des Regiments: 10 km suedlich von Ypern, vor Messines – 1 400 von 3 000 – Gefreiter Josef Wenzl,
2. Kompanie – sein Weg: Abloesung bei Nacht vom Dorf den Hang hinunter – Wasser bis zu den Knien, der Lehm rutscht, Essen nur im Dunkeln –
3–4 Tage unten, 4 Tage oben – was vor ihm liegt: Brustwehr, Draht, Gras, englischer Draht, ihre Brustwehr, ihr Graben – weniger als 100 m von 700 km.
ZEITEN: A0 = 519,0 (neue Sprecherdatei, alles 1,6 s spaeter). Die Stichwortzeiten IM CODE sind die der frueheren Aufnahme (ts = Aufnahmesekunde − DT,
DT = 1,6; Quelle quellen/wortzeiten-178-614s.json) – so bleiben sie mit den Uhren in messines.py (schanzen, antreten, traeger) im Takt.

Einstellungen (Aufnahmesekunden; fuenf lange Einstellungen, vier weiche Ueberblendungen, EINE Lupe):
 1  519,0–539,5  Feld im Regen, tief und nah, Blick die Linie entlang nach Norden: vier Laeufer springen auf und fallen – hinab zu den Schanzenden
                 (Loecher -> Graben, Zeitraffer) – Kran hinauf, rote Linie – Karte Ypern–Messines (nur leicht gezoomt), „10 KM“, „NOVEMBER 1914“.
 2  539,5–552,5  Antreteplatz (Schaubild 3 000 Plaetze): Ersatz rueckt ein, „1,400 MEN · EARLY DECEMBER 1914“, die fehlende Haelfte als Schemen,
                 2. Kompanie glimmt – dann EINE Fahrt hinab zu Wenzl im ersten Glied (frontal, zuletzt Dreiviertelprofil), Schild am Oberkoerper.
 3  552,5–560,1  Nacht: hinter der Abloesung her durch die Dorfstrasse (ueber die Schulter), Kran hinauf – der Weg den Hang hinab glimmt auf,
                 am Horizont flackert fernes Geschuetzfeuer.
 4  560,1–566,2  hinter Wenzl im Verbindungsgraben bis zur Muendung in den vordersten Graben; die Leuchtkugel steigt ueber dem Niemandsland,
                 alle erstarren (kaltes Licht und Schatten werden eingeblendet, kein Umschalten).
 5  566,2–582,9  SCHNITTBILD im Graben (Kamera blickt nach Sueden, die Erde vor ihr ist weggeschnitten): Wenzl bis zu den Knien im Wasser, haucht in die
                 Haende – langsame Rueckfahrt zur Rutschstelle (Wand gibt nach, einer stemmt eine Faschine dagegen) – es wird Nacht, Lupe: Essentraeger –
                 kleines Profil-Schaubild „3–4 DAYS / 4 DAYS“ – Fahrt zurueck zu Wenzl.
 6  582,9–607,8  aus Wenzls Augenhoehe ueber seine Schulter: nur die Erdwand – Kran ueber die Brustwehr, den Draht, den Grasstreifen, den englischen
                 Draht bis vor ihre Brustwehr – hinauf: „< 100 M“ – Karte der Westfront „700 KM“ – ruhiges Schlussbild, Abblende (0,65 s).
Uebergaben: Anfang = Aufblende aus Schwarz (1,2 s; j_rache endet mit Abblende). Ende = Kartenbild steht ab 604,8 still, Abblende 607,15–607,75.

ANNAHMEN (zusaetzlich zu denen in messines.py): Die vier Laeufer sind Sinnbild fuer den Satz „wer ueber das Feld laeuft, stirbt“ (stilisiert,
ohne Blut, keine Schuetzen im Bild). Das Eingraben ist ein Zeitraffer (Wochen in 7 s); dass Deutsche und Briten zugleich schanzen, ist vereinfacht.
Der Antreteplatz ist ein SCHAUBILD (1 400 besetzte von 3 000 Plaetzen; Wenzl im ersten Glied der 2. Kompanie) – die Zahlen sind die des Sprechers.
Frontverlauf auf der Karte: Linie des Modells, Bogen um Ypern grob; Breite des Regimentsabschnitts angenommen. Messines und Wytschaete waren seit
1. 11. 1914 in deutscher Hand (en.wikipedia „Battle of Messines (1914)“, „Capture of Wytschaete“: 6. bayer. Reserve-Division); dass das Dorf
Messines als Ruhequartier „oben“ diente, folgt dem Sprechertext. Abloesung als Gaensemarsch, Leuchtkugel (Ort, Hoehe, Dauer), fernes Geschuetzfeuer,
Essentraeger zu zweit, Ratte, Schoepfer, Faschinen, Leiter und der Karren im Niemandsland sind angenommene Alltagsbilder. Draht im Dezember 1914:
niedrige Pfahlreihen und Spanische Reiter (noch keine tiefen Verhaue). Das Schaubild zum Takt ist ein Schema (kein massstaebliches Profil).
Karte Ypern: Kanaele, Lys und Strassen nur grob eingetragen, Kemmelberg (156 m) als Hoehenmarke.
RUNDE 12: grosse Karte 535 ohne Kanaele/Strassen/Nebendoerfer, dafuer Gheluvelt und der Weg Gheluvelt -> Messines („EARLY NOVEMBER“, Bogen nur sinngemaess).
Kleine Karten: 520–531 lagekarte (Front, Ypern, Weg, Regiment bei Messines), 541–549 und 553–569 lageplan.abschnitt. 571: kein Schnitt mehr – der Lehm rutscht
3 m vor Wenzl (RUTSCH_Y; Lage ANNAHME), die Kamera schwenkt ruhig hin und zurueck. 578–581: Lagerfeuer im Dorf (s_rast; ANNAHME Ort/Feuer/Kameraden, belegt ist nur
„vier Tage oben im Dorf“), das Takt-Schaubild steht groesser in der Bildmitte oben. Gefallene im Feld aus tote.py.
RUNDE 14: Sektorkarte oben rechts 553,4–602 durchgehend (Luecke nur unter der Lupe 575–578) mit Kamera-Marke (Punkt = Blickziel, schematisch auf Weg/Niemandsland
abgebildet, Sichtkegel = Blickrichtung; kamera_lage/marke); bei „the village“ (= Messines, Wort 557,56) leuchtet das Dorf auf. Am Feuer haelt Wenzl das Kochgeschirr
mit beiden Haenden und trinkt einmal langsam daraus (ANNAHME: heisser Kaffee), der Kamerad links waermt die Haende ueber den Knien.
RUNDE 17: (3) die vier Laeufer (521,4–524 Film) haben in JEDER Phase ein Gewehr: liegend neben der rechten Hand, beim Aufstehen aufgenommen, im Lauf vorgehalten
(Haende wie tote._lauf), beim Sturz faellt es wie bisher neben sie (messines.schanzen). (4) Kameraflug 552,6–560,25 (Code; Film 554,2–561,85) als ein gleichmaessiger
Verlauf (_k3_glatt), Aufblick zur Leuchtkugel ueber 560,4–564,0 statt doppelt geglaettet ueber 2,2 s (cam_muend). Gemessen (Bildpunkt-Verschiebung je Bild, Median
des Bodens): vorher bis 50 px, jetzt hoechstens ~23 px; Drehung vorher bis 20°/s, jetzt hoechstens ~7,5°/s."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, innen as I, messines as MS
from drei import Cam, Overlay, Geo, ramp, ease, AMBER, TEXT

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
SEITE = 0.95 if drei.LOOK else 0.0                                                                                # m: beide Kolonnen halten sich rechts (zwei Linien, 1,9 m Abstand)
NAH_AUS = 531.9                                                                                                     # Filmsekunde: ab hier fuellt die Karte Ypern–Messines das Bild
DT = 1.6                                                                                                           # Stichwortzeiten unten = Aufnahmesekunde − DT (die neue Sprecherdatei beginnt 1,6 s spaeter)
SCHNITT = ((550.9, 0.55), (560.25, 0.15), (564.6, 0.5), (581.3, 0.55))                                                # Mitte, halbe Dauer der vier weichen Ueberblendungen
LAUF = ((0, 519.85, 521.45), (1, 520.15, 522.05), (2, 520.65, 521.95), (3, 520.40, 522.35))                        # die vier Laeufer: Nr, Start, Fall
RUTSCH_Y = MS.YW - 3.0 if drei.LOOK else None                                                      # Runde 12: Lehm rutscht 3 m vor Wenzl (im selben Bild)
N_RAST = 24                                                                                                        # Runde 14: Stufen der Trink-Bewegung am Feuer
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

class Szene:
    name = "k_linie"; A0 = 519.0; DUR = 88.8; out = "k_linie.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = MS.Messines(R); self.K = K(); self._k = {}; r = np.random.default_rng(8)
        gx = self.gx = float(W.gx(MS.YW)); bx = self.bx = float(W.bx(MS.YW)); YW = MS.YW; mi = self.mi = (gx + bx) / 2; zb = self.zb = float(W.H(gx, YW)); fx, fy = MS.FELD; zf = float(W.H(fx, fy)); wf = W.wenzl_feld
        # 1 · tief ueber dem Feld, Blick nach Norden die Linie entlang: Laeufer von rechts nach links – hinab zu den Schanzenden – Kran hinauf zur Linie – Karte
        self.k1 = [(517.4, (gx - 10.0, 1022.0, zb, 58.0, 8.0, 22.0, 36.0)), (519.7, (gx - 7.0, 1022.5, zb + 0.5, 24.0, 10.0, 11.0, 36.0)), (522.4, (gx - 6.5, 1021.0, zb + 0.5, 22.0, 12.0, 11.0, 36.0)), (525.4, (gx + 0.2, 1005.5, zb + 0.3, 8.5, 22.0, 14.0, 34.0)),
                   (527.3, (gx, 1006.5, zb + 0.3, 9.5, 20.0, 15.0, 34.0)), (529.0, (gx - 6.0, 1040.0, zb, 110.0, 6.0, 34.0, 36.0)), (530.3, (gx - 20.0, 1060.0, zb, 420.0, 2.0, 56.0, 36.0)), (531.4, (-520.0, 1050.0, zb, 1700.0, 0.0, 75.0, 36.0)), (533.6, (-500.0, 1050.0, zb, 1900.0, 0.0, 76.0, 36.0))]
        # 2 · Antreteplatz von vorn, dann EINE Fahrt hinab zu Wenzl im ersten Glied (frontal -> Dreiviertelprofil)
        wz = wf[2] + 1.47 * MS.WENZL_H / 1.75
        self.k2 = [(533.6, (fx - 9, fy, zf, 104.0, 270.0, 34.0, 38.0)), (538.0, (fx - 9, fy, zf, 100.0, 270.0, 33.0, 38.0)), (543.4, (fx - 9, fy - 2, zf, 92.0, 270.0, 32.0, 38.0)), (546.0, (wf[0] - 6, wf[1] + 4, zf + 0.5, 40.0, 268.0, 22.0, 38.0)),
                   (549.3, (wf[0], wf[1] + 0.04, wz, 2.7, 266.0, 3.0, 30.0)), (551.6, (wf[0], wf[1] + 0.04, wz, 2.5, 250.0, 3.0, 30.0))]
        # 3 · Nacht: hinter der Abloesung her aus dem Dorf, Kran hinauf – vor ihr der Hang und der Weg
        wa = W.w_ab; self.sj = float(wa[1][np.argmax(wa[0][:, 0] < MS.XG + 0.7)]); self.wnr = int(round((self.sj - 1.2 - V_GANG * tau(563.8)) / 1.7))
        def pk(s, hoch, dist, daz, el, fov=40.0): x, y, z, w = W.auf_weg(wa, s); return (x, y, z + hoch, dist, 90.0 - math.degrees(w) + daz, el, fov)
        # Runde 10 (Nutzer 3:02–3:08: die Kamera fliegt ueber die Leute nach vorn, kein Schnitt): hoch ueber dem Weg hinab bis zu Wenzl, Uebergabe an s_muend bei gleicher Kamera
        def mk(t, dist=None, el=None):
            wo = self.wenzl_ort(t); c = self.cam_muend(t, wo); return (c.target[0], c.target[1], c.target[2], c.dist if dist is None else dist, c.az, c.el if el is None else el, c.fov)
        self.k3 = [(550.0, pk(140.0, 1.5, 9.0, 0.0, 9.0)), (552.6, pk(150.0, 1.5, 12.0, 4.0, 12.0)), (554.6, pk(260.0, 1.0, 150.0, 3.0, 30.0)), (556.6, pk(560.0, 1.0, 330.0, 3.0, 36.0)),
                   (558.4, pk(880.0, 1.0, 170.0, 6.0, 28.0)), (559.6, mk(559.6, 22.0, 18.0)), (560.25, mk(560.25))]
        self.k3 = self._k3_glatt()                                                                     # Runde 17: dieselbe Fahrt, gleichmaessig (siehe _k3_glatt)
        # 6 · aus Wenzls Augenhoehe: Erdwand – Kran ueber Brustwehr, Draht, Gras, englischen Draht bis vor ihren Graben – hinauf: < 100 m – Karte 700 km
        zg = zb; z0 = zb + 0.04 - MS.TIEF_F; B = MS.blick
        self.k6 = [(580.6, B((gx + 1.9, YW - 1.6, z0 + 2.35), 306.0, 28.0, 3.0, 40.0)), (583.7, B((gx + 2.0, YW - 1.5, z0 + 2.45), 300.0, 25.0, 3.0, 40.0)), (585.7, B((gx + 2.0, YW - 1.2, z0 + 3.5), 286.0, 12.0, 4.0, 40.0)), (587.6, B((gx - 2.0, YW - 0.6, zg + 4.4), 273.0, 12.0, 8.0, 40.0)),
                   (590.6, B((gx - 22.0, YW, zg + 7.0), 270.0, 13.0, 20.0, 40.0)), (593.0, B((gx - 42.0, YW, zg + 9.0), 270.0, 15.0, 30.0, 40.0)), (595.4, B((gx - 56.0, YW, zg + 10.0), 270.0, 17.0, 34.0, 40.0)), (596.4, B((gx - 57.0, YW, zg + 10.2), 270.0, 17.0, 34.0, 40.0)),
                   (598.6, (mi, YW, zb + 0.4, 150.0, 270.0, 40.0, 36.0)), (600.5, (mi, YW, zb + 0.4, 168.0, 270.0, 42.0, 36.0)), (605.6, (-400.0, 1000.0, zb, 2600.0, 270.0, 70.0, 36.0))]
        self.regen = np.stack([r.uniform(-200, 2100, 520), r.uniform(0, 1300, 520), r.uniform(0.6, 1.0, 520)], 1)
        L = [ll(p) for p in W.fern_d]; self.linie = BOGEN + [p for p in L if 50.70 < p[1] < 50.826]
        zm = zb + 3.0; self.l_mass = R.lines([np.array(((gx - 1.3, YW, zm), (bx + 1.3, YW, zm))), np.array(((gx - 1.3, YW - 3, zm), (gx - 1.3, YW + 3, zm))), np.array(((bx + 1.3, YW - 3, zm), (bx + 1.3, YW + 3, zm)))])
        self.p_wehr = (gx - 1.5, YW + 2.0, zb + 0.85); self.p_draht = (gx - 15.5, YW, zb + 1.1); self.p_gras = (mi + 7.0, YW, zb + 0.1); self.p_bdraht = (bx + 15.5, YW, zb + 1.1); self.p_bwehr = (bx + 1.5, YW + 3.0, zb + 0.85); self.p_bgraben = (bx, YW - 3.0, zb - 0.5)
        self.feuer = [(MS.XB - 2600.0 - 900.0 * r.random(), 1000.0 + 1500.0 * (i - 2.5) + 300.0 * r.random(), 0.7 + 0.9 * r.random(), 6.28 * r.random(), 90.0 + 80.0 * r.random()) for i in range(6)]; self._yc = None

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
        if t is not None:
            d = ImageDraw.Draw(im, "RGBA"); n = im.size[0]; P = self.regen[:70]; y = (P[:, 1] / 1300.0 + t * 1.5 * P[:, 2]) % 1.2 - 0.1; x = (P[:, 0] + 200.0) / 2300.0 + (y - 0.5) * 0.14
            for xx, yy, k in zip(x, y, P[:, 2]): d.line([(xx * n, yy * n), ((xx + 0.012 * k) * n, (yy + 0.085 * k) * n)], fill=(215, 222, 232, int(95 * k)), width=max(1, int(n * 0.0035)))
        return im
    def leben(self, cam, t, nacht=0.0, eimer=True, dorf=True):
        W = self.W; W.stellung(t, cam, nacht, eimer=eimer); W.rauch(t, nacht, dorf=dorf); W.voegel(t, cam, nacht); W.fuhrwerk(t)
    def fernfeuer(self, t, staerke=1.0):
        """Geschuetzfeuer weit hinter der englischen Linie: nur ein weiches Flackern am Horizont (duenne Schichten, kein Koerper)."""
        R, W = self.R, self.W
        for (x, y, f, ph, gr) in self.feuer:
            k = max(0.0, math.sin(t * f + ph)) ** 10 * (0.6 + 0.4 * math.sin(t * 17.0 * f + ph)) * staerke
            if k < 0.02: continue
            z = float(W.H(x, y))
            for i in range(26): R.draw(W.m_blitz, I.place(x, y, z, 0.0, gr * 0.5 * 1.085 ** i) @ I.sc(1.0, 1.0, 0.32), alpha=0.016 * k * (1 - i / 27.0) ** 1.3, lit=0.0, emis=1.0, tint=(1.0, 0.72, 0.42, 0.8), depth_write=False)

    # ------------------------------------------------------------------------------------------------ 1 · Feld, Eingraben, Karte
    def s_feld(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k1, t); s = None if t < 522.6 else (t - 522.6) * 0.85; gr = 0.0 if s is None else s
        ue = None if s is None else float(MS.s1(0.43, 0.57, float(W.grab(s, MS.YW))))
        def voll(ueb=None):
            W.licht(0.0); R.sonne([W.m_mitte, W.m_dorf], center=(self.gx - 20.0, 1012.0, self.zb), radius=170.0, soft=2.5, staerke=0.42); W._schatten = None
            W.welt(cam, t, 0.0, grab=gr); W.schanzen(s, t, LAUF, tempo=1.0 if t < 525.9 else 1.5, tempo_ab=525.9, ueb=ueb, nah=(cam.target[0], cam.target[1], 45.0) if cam.dist < 60.0 else None)
            a = sm(t, 528.9, 530.1); a0 = 0.8 * ramp(t, 517.5, 517.9) * (1 - sm(t, 518.8, 519.9))
            if a0 > 0: R.line(W.l_rot, (1.0, 0.16, 0.12), 3.6, a0, emis=1.5, depth=False)
            if a > 0: R.line(W.l_rot, (1.0, 0.16, 0.12), 3.6, a * (0.35 + 0.65 * sm(cam.dist, 150.0, 400.0)), emis=1.5, depth=False); R.line(W.l_rot_nah, (1.0, 0.16, 0.12), 3.6, a * (1 - sm(cam.dist, 150.0, 400.0)) * 0.9, emis=1.5, depth=False)
            o = Overlay(cam); ka = ramp(t, 530.3, 531.0); self.regnen(o, t, self.regen_a(cam) * (1 - ka))
            KG.tafel(o, "THE FRONT STANDS STILL", "FLANDERS · NOVEMBER 1914", auf(t, 517.8, 522.3) * (1 - ka))
            KG.tafel(o, "HOLES · TRENCHES · ONE LINE", "WEEKS IN SECONDS", auf(t, 526.2, 530.4) * (1 - ka))
            self.karte_yp(o, t, ka); return self.ende(o)
        return voll()                                                                            # Pruefrunde: kniend -> stehend jetzt als Zwischenhaltung in MS.schanzen(nah=...) statt Bildblende (Doppelfigur 526,2 s)

    def karte_yp(self, o, t, ka1):
        """530,3–537,9 Karte: der Platz des Regiments in der Linie – 10 km suedlich von Ypern, vor Messines; am Ende leicht hinein nach Messines."""
        if ka1 <= 0.004: return
        z = math.exp(math.log(ZMAX) * sm(t, 535.6, 537.9)); im, px0 = self.karte("yp"); mp0 = np.array(px0(*MESS)); QS = drei.QS; c = mp0 + (np.array((960.0, 540.0)) - mp0) / z
        if z > 1.0005: w, h = 1920 * QS / z, 1080 * QS / z; im = im.resize(im.size, Image.BILINEAR, box=(c[0] * QS - w / 2, c[1] * QS - h / 2, c[0] * QS + w / 2, c[1] * QS + h / 2))
        px = lambda lo, la: tuple((np.array(px0(lo, la)) - c) * z + (960.0, 540.0)); self.lege(o, im, ka1); zt = ka1
        # Runde 12 (Nutzer, 2:43: „Geluveld fehlt; viele unerklaerte Linien rot/blau/grau; Camel/Wytschaete/Hollebeke unklar – stattdessen Weg: von wo nach wo“):
        # Kanaele, Strassen, Hoehe 156 m und die Nebendoerfer sind weg. Neu: Gheluvelt und der Weg des Regiments Gheluvelt -> Messines (Anfang November, Linie
        # nur sinngemaess als Bogen; der genaue Marschweg ist nicht dargestellt).
        Lp = KG.glatt([px(*p) for p in self.linie], 3); KG.strich(o, Lp, 1.0, ROT, 4.0, ka1); q = px(2.925, 50.884); name(o, (q[0] + 120, q[1] - 14), "FRONT LINE", ROT, zt, 20)
        gq = px(*GHEL); o.dot(gq, 6, AMBER, ka1 * 0.9, outline=(255, 255, 255)); o.text((gq[0] + 14, gq[1] - 12), "GHELUVELT", "Inter-Bold.otf", 20, AMBER, zt * 0.95, "l", 2.0)
        o.text((gq[0] + 14, gq[1] + 12), "29–31 OCTOBER", "Inter-Medium.otf", 14, HELL, zt * 0.85, "l", 1.5)
        u = sm(t, 531.6, 533.6); wg = [tuple(p_) for p_ in bez(np.array(gq, float), np.array(px(*MESS), float), hoch=0.18, n=40)]; n_ = max(2, int(len(wg) * u))
        if u > 0.01:
            KG.strich(o, wg[:n_], 1.0, AMBER, 9.0, ka1 * 0.22); KG.strich(o, wg[:n_], 1.0, AMBER, 4.0, ka1 * 0.95)
            e = np.array(wg[n_ - 1]); d_ = e - np.array(wg[n_ - 2]); d_ = d_ / max(1e-6, float(np.hypot(*d_))); nn = np.array((-d_[1], d_[0]))
            o.line([tuple(e - 14 * d_ + 8 * nn), tuple(e), tuple(e - 14 * d_ - 8 * nn)], AMBER, 4.0, ka1 * 0.95)
            mq = np.array(wg[len(wg) // 2]); o.text((mq[0] + 18, mq[1] + 4), "EARLY NOVEMBER", "Inter-Medium.otf", 15, AMBER, zt * ramp(t, 532.4, 532.9), "l", 1.5)
        name(o, px(2.80, 50.80), "BRITISH", KHAKI, zt * 0.9, 22); name(o, px(3.03, 50.775), "GERMAN", GRAU, zt * 0.9, 22); name(o, px(3.06, 50.868), "BELGIUM", HELL, zt * 0.45, 20); name(o, px(2.99, 50.712), "FRANCE", HELL, zt * 0.45, 20)   # Runde 12: die graue Linie ist die Grenze
        yp, mp = px(*YPERN), px(*MESS); o.dot(yp, 8, TEXT, ka1, outline=(255, 255, 255)); o.text((yp[0] - 18, yp[1] - 18), "YPRES", "Inter-Bold.otf", 30, TEXT, zt, "r", 2.5)
        sek = [px(*p) for p in self.linie if 50.754 < p[1] < 50.777]; a = ka1 * ramp(t, 530.9, 531.5); KG.strich(o, sek, 1.0, AMBER, 7.0, a); o.dot(mp, 6 + 16 * (1 - ramp(t, 531.0, 532.2)), AMBER, a * 0.3)
        a = zt * ramp(t, 531.2, 531.6); o.text((mp[0] + 26, mp[1] + 26), "16TH BAVARIAN RESERVE INFANTRY REGIMENT", "Inter-Medium.otf", 19, AMBER, a * (1 - ramp(t, 535.2, 535.6)), "l", 1.5)
        a = zt * ramp(t, 533.3, 533.7); xm = yp[0] - 64; o.line([(xm, yp[1]), (xm, mp[1])], HELL, 2.0, a * 0.9)
        for yy in (yp[1], mp[1]): o.line([(xm - 9, yy), (xm + 9, yy)], HELL, 2.0, a * 0.9)
        ym = (yp[1] + mp[1]) / 2; o.plate((xm - 150, ym - 28, xm - 16, ym + 28), a); o.text((xm - 83, ym - 17), "10 KM", "Inter-Bold.otf", 30, TEXT, a, "m", 2.0, shadow=False)
        a = ka1 * ramp(t, 535.7, 536.1); o.dot(mp, 7, AMBER, a, outline=(255, 255, 255)); o.plate((mp[0] + 20, mp[1] - 30, mp[0] + 232, mp[1] + 30), a); o.text((mp[0] + 38, mp[1] - 19), "MESSINES", "Inter-Bold.otf", 32, AMBER, a, "l", 2.5, shadow=False)
        KG.tafel(o, "THE REGIMENT'S PLACE IN THE LINE", "NOVEMBER 1914", ka1 * auf(t, 531.0, 537.4))

    # ------------------------------------------------------------------------------------------------ 2 · 1 400 von 3 000, Wenzl
    def s_antreten(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k2, t); nah = sm(t, 547.2, 548.6); glut = sm(t, 546.1, 547.0) * (1 - nah); leer = sm(t, 543.2, 544.1) * (1 - sm(t, 546.6, 548.0)); wf = W.wenzl_feld
        W.licht(0.0); W.schatten((MS.FELD[0] - 10.0, MS.FELD[1], 60.0), 150.0)
        W.welt(cam, t, 0.0); W.rauch(t, 0.0); W.fuhrwerk(t); W.antreten(t, glut, leer); a = leer * (1 - ramp(t, 546.0, 546.6))
        if a > 0: R.line(W.l_halb, HELL, 2.6, a, depth=False)
        o = Overlay(cam); ka = (1 - ramp(t, 537.3, 537.9)) if t < 540 else 0.0
        self.regnen(o, t, self.regen_a(cam) * (1 - ka)); self.karte_yp(o, t, ka)
        KG.tafel(o, "REPLACEMENTS", None, auf(t, 538.0, 540.9))
        a = auf(t, 541.0, 546.6, 0.4); KG.tafel(o, "1,400 MEN", "EARLY DECEMBER 1914", a * (1 - ramp(t, 543.2, 543.6))); KG.tafel(o, "1,400 MEN", "OF 3,000 · NOT EVEN HALF", a * ramp(t, 543.2, 543.6))
        if leer > 0: q = (MS.FELD[0] + 16.0 - 12.5 * MS.RANG, MS.FELD[1] - 3 * MS.BLOCK, wf[2] + 0.3); KG.schild(o, q, "HALF", leer * (1 - ramp(t, 546.0, 546.6)), -70, -50, 24, HELL, dot=False)
        KG.schild(o, (wf[0] + 0.12, wf[1], wf[2] + 1.12), "LANCE CORPORAL JOSEF WENZL", auf(t, 548.3, 551.6), 150, 190, 28, AMBER, sub="2ND COMPANY · EARLY DECEMBER 1914")
        return self.ende(o)

    # ------------------------------------------------------------------------------------------------ 3 · Nacht: die Abloesung verlaesst das Dorf
    def s_dorf(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k3, t); nacht = 0.88; tg = cam.target
        W.licht(nacht); R.lights = [((p[0], p[1], p[2]), 16.0, (1.0, 0.62, 0.28)) for p in W.fenster[:4]]
        W.schatten((MS.MX - 100.0, MS.MY, 80.0), 420.0); W.welt(cam, t, nacht); self.fernfeuer(t); self.leben(cam, t, nacht)
        W.kolonne(W.w_ab, tau(t), cam, 700.0, v=V_GANG, atem=tau(t), fein=(tg[0], tg[1], 13.0) if cam.dist < 40 else None, seite=SEITE, **({"wenzl": self.wnr} if t > 558.0 else {})); W.kolonne(W.w_auf, t, cam, 700.0, v=V_GANG, seite=SEITE)
        to = sm(t, 554.4, 557.6); al = auf(t, 554.4, 559.3, 0.8)
        R.line(W.l_weg, AMBER, 9.0, 0.22 * al, emis=1.2, to=to, depth=False); R.line(W.l_weg, AMBER, 4.0, 0.9 * al, emis=1.6, to=to, depth=False)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht)); Wg = W.w_ab; pt = W.auf_weg(Wg, float(Wg[1][-1]) - 14.0)
        schild(o, cam, (pt[0], pt[1], pt[2] + 3.0), "FRONT TRENCH", auf(t, 556.4, 559.0), 90, -80, 26, TEXT)
        KG.tafel(o, "WENZL'S ROUTE", "FROM MESSINES DOWN TO THE FRONT TRENCH", auf(t, 551.0, 554.0)); KG.tafel(o, "RELIEF ONLY AT NIGHT", "MESSINES · THE VILLAGE ON THE RIDGE", auf(t, 554.2, 558.8))
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 4 · hinter Wenzl in den vordersten Graben; Leuchtkugel
    def wenzl_ort(self, t):
        W = self.W; tt = tau(t); s = V_GANG * tt + self.wnr * 1.7; wo = W.auf_weg(W.w_ab, s); f_ = SEITE * min(1.0, max(0.0, (wo[0] - MS.KX - 2.0) / 10.0)); return (wo[0] + f_ * math.sin(wo[3]), wo[1] - f_ * math.cos(wo[3]), wo[2], wo[3])
    def _k3_glatt(self, P=420.0, pe=0.4, sp=1.6):
        """Runde 17 (Nutzer 3:04–3:12: Kameraflug „noch geschmeidiger“): statt sieben Schluesselbildern mit wechselndem Tempo (Ziel lief 55 -> 170 -> 100 m/s, der Abstieg
        170 m -> 22 m in 1,2 s; gemessen bis 50 px Bildpunkt-Verschiebung je Bild) EIN Verlauf von 552,6 bis 560,25: ln(Abstand) = Start/Ende weich verbunden plus
        ein sin²-Buckel (Gipfel 420 m bei 40 % der Zeit), das Ziel wandert den Abloesungsweg entlang mit Tempo ~ Abstand^1,6 (oben schnell, nah langsam), Neigung
        und Azimut weich; die letzten 30 % gleitet das Ziel auf den Punkt ueber Wenzl, an dem cam_muend uebernimmt. Gemessen: hoechstens ~22 px je Bild, Drehung
        <= 10°/s (vorher 50 px, 14,6°/s). Stichwortzeiten (Tafeln, Weg-Glimmen, Schild) unveraendert."""
        W = self.W; wa = W.w_ab; T0, T1 = 552.6, 560.25; c1 = self.cam_muend(T1, self.wenzl_ort(T1)); l0, l1 = math.log(12.0), math.log(c1.dist); H = math.log(P) - 0.5 * (l0 + l1)
        uu = np.linspace(0.0, 1.0, 801); wp = lambda u: u ** (math.log(0.5) / math.log(pe)); D = np.exp(l0 + (l1 - l0) * np.array([ease(x) for x in uu]) + H * np.sin(math.pi * wp(uu)) ** 2)
        G = np.concatenate([[0.0], np.cumsum((D[1:] ** sp + D[:-1] ** sp) / 2)]); G /= G[-1]; K3 = [self.k3[0]]
        for t in np.linspace(T0, T1, 32):
            u = min(1.0, (t - T0) / (T1 - T0)); d = float(np.interp(u, uu, D)); g = float(np.interp(u, uu, G)); sw = V_GANG * tau(t) + self.wnr * 1.7; x, y, z, _ = W.auf_weg(wa, 150.0 + (sw - 150.0) * g)
            wo = self.wenzl_ort(t); xw, yw, _, _ = W.auf_weg(wa, sw); k = ease((u - 0.7) / 0.3); x += k * (wo[0] - xw + 0.4); y += k * (wo[1] - yw - 0.1); z += 1.5 + 0.75 * k
            K3.append((float(t), (x, y, z, d, 263.8 + (c1.az - 263.8) * ease(u), 12.0 + (c1.el - 12.0) * ease(u) + 15.0 * math.sin(math.pi * wp(u)) ** 2, 40.0 + 2.0 * ease(u))))
        return K3
    def cam_muend(self, t, wo):
        u = ramp(t, 560.4, 564.0)                                                                    # Runde 17: drei.ramp ist schon weich (vorher ease(ramp) ueber 2,2 s = doppelt geglaettet -> bis 20°/s beim Aufblick zur Leuchtkugel; jetzt <= ~6,5°/s)
        return Cam((wo[0] + 0.4, wo[1] - 0.1, wo[2] + 2.25), 9.5 - 1.5 * sm(t, 557.8, 561.0), 277.0 + 5.0 * sm(t, 557.8, 564.0), 15.0 - 12.5 * u, 42.0)
    def s_muend(self, t):
        R, W = self.R, self.W; nacht = 0.88; lk = W.leuchtkugel(t - 561.2, (self.gx - 80.0, MS.YAB + 9.0))
        tt = tau(t); wo = self.wenzl_ort(t); fein = (wo[0], wo[1], 12.0)
        cam = self.cam_muend(t, wo)
        W.licht(nacht)
        if lk is None: W.schatten((-600.0, 1020.0, 40.0), 430.0)
        else:                                                                                    # kaltes Licht der Leuchtkugel, weich eingeblendet; Schatten wandern mit ihr
            p, k = lk; c0 = np.array((self.gx, MS.YAB, self.zb)); d = np.array(p) - c0; d /= np.linalg.norm(d); E = R.env; kw = MS.s1(0.25, 1.5, W._lk[2]); d = np.array(E["sunDir"]) * (1 - kw) + d * kw; d /= np.linalg.norm(d); c0 = np.array((-600.0, 1020.0, 40.0)) * (1 - kw) + c0 * kw; E["sunDir"] = tuple(d); E["sunCol"] = tuple(a_ * (1 - k) + b_ * k for a_, b_ in zip(E["sunCol"], (0.80, 0.88, 1.02)))
            E["skyCol"] = tuple(a_ * (1 - 0.35 * k) for a_ in E["skyCol"]); R.lights = [(p, 150.0, (0.7 * k, 0.78 * k, 0.9 * k))]; R.sonne([W.m_dorf, W.m_klein, W.m_moebel, W.m_feld, W.m_mitte, W.m_gd, W.m_gb, W.m_komm], center=tuple(c0), radius=430.0 - 300.0 * kw, soft=2.5 - 1.9 * kw, staerke=0.42 + 0.56 * k); W._schatten = None
        W.welt(cam, t, nacht); self.fernfeuer(t, 1.0 if lk is None else 1 - lk[1]); self.leben(cam, t, nacht); W.kolonne(W.w_ab, tt, cam, 300.0, v=V_GANG, wenzl=self.wnr, fein=fein, atem=tt, seite=SEITE); W.kolonne(W.w_auf, tt, cam, 300.0, v=V_GANG, seite=SEITE)
        if lk is not None: W.leuchtkugel_bild()
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht)); KG.tafel(o, "DOWN THE SLOPE", "THROUGH THE COMMUNICATION TRENCH", auf(t, 558.6, 561.2))
        KG.schild(o, (wo[0], wo[1], wo[2] + 1.15), "WENZL", auf(t, 559.3, 561.3), 150, -40, 24, AMBER)
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 5 · im Graben (Schnittbild): Wasser, Lehm, Essen bei Nacht, der Takt
    def s_graben(self, t):
        # Runde 9 (Nutzer 9:38–9:42 „einige Fehler“): die Rueckfahrt lief 4,8 s lang mit der Schnittebene durch Schulterwehren und Waende (dunkle Schnittflaechen fuellten das Bild). Jetzt: weiche Ueberblendung zurueck zu Wenzl.
        if not drei.LOOK: return self._graben(t, None)
        v = (sm(t, 576.5, 577.3) - sm(t, 580.0, 580.6)) if drei.LOOK else 0.0                    # Runde 12 (Nutzer 3:27–3:28): oben im Dorf am Feuer – dann wieder unten
        if v >= 0.999: return self.s_rast(t)
        if v > 0.001: a_ = self._graben(t, 0.0).astype(np.float32); b_ = self.s_rast(t).astype(np.float32); return (a_ * (1 - v) + b_ * v + 0.5).astype(np.uint8)
        return self._graben(t, 0.0)                                                              # Runde 12 (Nutzer 3:19: „kein Schnitt“): die Wand gibt jetzt NEBEN Wenzl nach (RUTSCH_Y), die Kamera bleibt und schwenkt ruhig hin
        u = sm(t, 570.3, 571.4) - sm(t, 577.3, 578.5)                                            # ebenso die Hinfahrt (dort lief die Schnittebene durch Treppe und Wand)
        if u <= 0.0: return self._graben(t, 0.0)
        if u >= 1.0: return self._graben(t, 1.0)
        a_ = self._graben(t, 0.0).astype(np.float32); b_ = self._graben(t, 1.0).astype(np.float32); return (a_ * (1 - u) + b_ * u + 0.5).astype(np.uint8)

    def _graben(self, t, rueck):
        R, W = self.R, self.W; nacht = 0.88 * sm(t, 573.1, 574.6); gx, zb = self.gx, self.zb; zf = zb + 0.04 - MS.TIEF_F; A_ = 1.7; weg = MS.YR + 1.75 - MS.YW - A_
        yc = MS.YW + A_ + weg * ((sm(t, 568.9, 572.6) - sm(t, 576.4, 581.2)) if rueck is None else rueck); ty = yc - A_; tx = float(W.gx(ty)) - 0.30; q = W.auf_weg(W.w_ab, self.sj - 7.6 + 0.62 * (t - 574.0)); eC = le(t, 573.7, 576.3); lb = None
        sw = (sm(t, 569.4, 572.4) - sm(t, 575.0, 578.0)) if drei.LOOK else 0.0                   # Runde 12: ruhiger Schwenk zur nachgebenden Wand und zurueck (statt Ueberblendung)
        sd_, se_ = 6.4 + 1.2 * sw, 9.0 + 22.0 * sw; cam = schnittcam((tx + 0.55 * sw, ty - 3.0 * sw, zf + 0.9 - 0.45 * sw), sd_, 180.0 - 8.0 * sw, se_, 24.0, sd_ * math.cos(math.radians(se_)) - A_ - 3.0 * sw)   # ueber Wenzls Kopf hinweg auf die Wand
        def bild(c, sn):
            W.welt(c, t, nacht); self.leben(c, t, nacht); R.draw(W.tmp[sn], I.tr(0, 0, 0)); W.wenzl_wasser(t - 564.0); W.rutsch(t - 571.5, RUTSCH_Y); W.ratte(t, MS.YW + 6.0)
            if nacht > 0.05: W.traeger(t)
        W.licht(nacht); W.schatten((gx, MS.YW + 10.0, zb), 80.0)
        if nacht > 0.05: R.lights = [((q[0] - 0.3, q[1] + 0.25, q[2] + 0.45), 4.5, (1.0 * nacht, 0.68 * nacht, 0.32 * nacht))] + ([((q[0], q[1] + 1.5, q[2] + 2.2), 7.0, (0.42 * nacht, 0.46 * nacht, 0.56 * nacht))] if eC > 0 else [])
        if eC > 0:                                                                               # einzige Lupe der Szene: die Essentraeger kommen HINTER der Kamera durch den Verbindungsgraben
            nx, ny = -math.sin(q[3]), math.cos(q[3]); sg = 1.0 if ny > 0 else -1.0; nx, ny = sg * nx, sg * ny; W.schnitt_k(q[0] - 0.42 * nx, q[1] - 0.42 * ny, q[2], q[3])
            bild(schnittcam((q[0], q[1], q[2] + 0.95), 6.2, math.degrees(math.atan2(nx, ny)), 4.0, 24.0, 6.2 * math.cos(math.radians(4.0)) - 0.33, oben=0.55), "schnittk"); lb = self.lbild(t)
        sn = "sB" if rueck == 1.0 else "sA"                                                      # zwei Schnittflaechen im Vorrat (Ueberblendung braucht beide je Bild)
        if rueck is None or sn not in W.tmp or self._yc is None or abs(self._yc - yc) > 1e-4:
            if rueck is None or sn not in W.tmp: W.schnitt(yc, sn)
            if rueck is None: self._yc = yc
        bild(cam, sn)
        o = Overlay(cam); self.regnen(o, t, self.regen_a(cam, nacht))
        KG.tafel(o, "KNEE-DEEP IN WATER", "FOR DAYS", auf(t, 565.0, 569.6)); KG.tafel(o, "THE CLAY WON'T HOLD", "WALLS CAVE IN", auf(t, 570.4, 573.5))
        if lb is not None: KG.lupe(o, lb, (1570, 330), 215, titel="FOOD CARRIERS", unter="ONLY AFTER DARK", seite="u", ein=eC)
        self.takt(o, t, auf(t, 576.2, 581.9, 0.4))
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ 5b · Runde 12: vier Tage oben im Dorf (Lagerfeuer, Essen)
    def _rast_netze(self):
        """Einmal gebaut: Wenzl sitzend mit dem Kochgeschirr (12 Loeffel-Phasen), zwei Kameraden, Feuerstelle, Flamme. ANNAHME: Rast im Freien an einem
        Feuer zwischen den Ruinen von Messines (belegt ist nur „vier Tage oben im Dorf“; Ruhequartiere waren meist Keller/Ruinen)."""
        if hasattr(self, "_rast"): return self._rast
        import i_nah; R, W = self.R, self.W; BS = i_nah.B_SITZ; ph = []
        # Runde 14 (Nutzer 3:28: „Handbewegungen, vor allem rechter Arm, sehr komisch“): statt Loeffeln in 12 ruckelnden Stufen (6,5 je s, Ellbogen fielen in die Knie)
        # haelt Wenzl das Kochgeschirr mit BEIDEN Haenden vor der Brust (waermt sich daran) und fuehrt es EINMAL langsam zum Mund (ANNAHME: heisser Kaffee).
        # u = 0 vor der Brust ... 1 am Mund; 24 Stufen, Auswahl ueber eine weiche Zeitkurve (s_rast); Ellbogen nach aussen/unten neben die Knie.
        for k in range(N_RAST):
            u = k / (N_RAST - 1); c = (0.42 - 0.05 * u, 0.0, 0.58 + 0.19 * u); tilt = 0.55 * u * u
            hl = (c[0] - 0.01, 0.088, c[2] - 0.01); hr = (c[0] - 0.01, -0.088, c[2] - 0.01); po = ((-0.10, 0.65, -1.0), (-0.10, -0.65, -1.0))
            f = MS.wenzl_fig(None, rucksack=False, muetze=True, sit=True, seat=0.03, beine=BS, lean=0.20 - 0.06 * u, nod=0.30 - 0.36 * u, reach=(hl, hr), pole=po); g = Geo(); I.add(g, f, np.eye(4))
            m = (np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)) / 2; ax = np.array((-math.sin(tilt), 0.0, math.cos(tilt)))
            I.limb(g, m - ax * 0.055, m + ax * 0.065, 0.064, 0.066, (0.30, 0.30, 0.31), 14); I.limb(g, m + ax * 0.063, m + ax * 0.068, 0.067, 0.067, (0.40, 0.40, 0.41), 14)   # Kochgeschirr (ANNAHME Form), Rand heller
            ph.append(R.mesh(g))
        k1 = MS.landser(None, rucksack=False, nah=True, art=5, bart="schnauz", sit=True, seat=0.03, beine=BS, lean=0.26, nod=0.3, reach=((0.50, 0.11, 0.62), (0.50, -0.11, 0.62)), pole=((-0.2, 0.8, -0.8), (-0.2, -0.8, -0.8)))   # Runde 14: Haende ueber den Knien zum Feuer (vorher Ellbogen in den Knien)
        k2 = MS.landser(None, rucksack=False, nah=True, art=9, sit=True, seat=0.03, beine=BS, lean=0.18, nod=0.12, reach=((0.30, 0.20, 0.62), (0.50, -0.10, 0.40)))
        g = Geo()
        for j in range(9): a_ = j * 2 * math.pi / 9; I.limb(g, (0.42 * math.cos(a_), 0.42 * math.sin(a_), 0.06), (0.42 * math.cos(a_ + 0.6), 0.42 * math.sin(a_ + 0.6), 0.06), 0.08, 0.08, (0.40, 0.38, 0.35), 6)   # Steinkranz
        for j in range(4): a_ = j * 1.6; I.limb(g, (0.30 * math.cos(a_), 0.30 * math.sin(a_), 0.05), (-0.22 * math.cos(a_), -0.22 * math.sin(a_), 0.16), 0.035, 0.03, (0.20, 0.14, 0.09), 5)     # Holzscheite
        g.box((-0.7, -0.25, 0.0), (-0.4, 0.25, 0.32), (0.42, 0.34, 0.22))                         # Munitionskiste als Sitz/Tisch
        # Pruefrunde (Flamme war ein glatter gelber 8-Kant-Kegel): Flammenzunge = weissgelber Kern (deckend) in einer orangen Huelle (halbdurchsichtig), 14 Seiten, Tropfenform
        prof = [(0.0, 0.0), (0.075, 0.025), (0.095, 0.09), (0.085, 0.17), (0.060, 0.26), (0.030, 0.35), (0.0, 0.42)]
        kern = Geo(); kern.revolve([(r_ * 0.55, h_ * 0.72) for (r_, h_) in prof], 14, (1.0, 0.88, 0.55), 2.6); huelle = Geo(); huelle.revolve(prof, 14, (1.0, 0.42, 0.08), 2.2)
        fu = Geo(); fu.sphere((0, 0, 0), 0.018, (1.0, 0.62, 0.22), 3.0, 6, 4)
        self._rast = (ph, R.mesh(k1), R.mesh(k2), R.mesh(g), (R.mesh(kern), R.mesh(huelle), R.mesh(fu))); return self._rast
    def s_rast(self, t):
        R, W = self.R, self.W; ph, k1, k2, ring, fl = self._rast_netze(); nacht = 0.88
        x, y, z, w = W.auf_weg(W.w_ab, 7.0); fx, fy = x + 1.6 * math.sin(w), y - 1.6 * math.cos(w); fz = float(W.H(fx, fy)) + 0.02
        cam = Cam((fx, fy, fz + 0.55), 4.6 - 0.3 * sm(t, 577.8, 581.0), 90.0 - math.degrees(w) + 150.0 + 6.0 * sm(t, 577.8, 581.0), 14.0, 40.0)
        W.licht(nacht); fk = 0.85 + 0.10 * math.sin(t * 9.1) + 0.06 * math.sin(t * 13.7); R.lights = [((fx, fy, fz + 0.5), 7.0, (1.1 * fk, 0.62 * fk, 0.28 * fk))]
        W.schatten((fx, fy, fz), 40.0); W.welt(cam, t, nacht); self.fernfeuer(t)
        R.draw(ring, I.place(fx, fy, fz, 0.0)); m_kern, m_huelle, m_funke = fl
        for j, (dx, dy, gr, f1, f2, p0) in enumerate(((0.0, 0.0, 1.30, 2.1, 5.3, 0.0), (0.09, 0.05, 0.95, 2.7, 6.1, 1.7), (-0.07, 0.08, 0.85, 2.4, 4.7, 3.1), (-0.04, -0.09, 0.90, 3.0, 5.9, 4.4), (0.08, -0.06, 0.70, 2.2, 6.6, 5.6))):   # fuenf Zungen, eigene Phasen, ruhig
            hj = gr * (0.82 + 0.12 * math.sin(t * f1 + p0) + 0.06 * math.sin(t * f2 + 2.0 * p0)); bj = 1.0 + 0.10 * math.sin(t * f2 * 0.7 + p0)
            M = I.place(fx + dx, fy + dy, fz + 0.06, p0 + 0.3 * math.sin(t * 0.9 + p0)) @ I.rx(0.10 * math.sin(t * f1 * 0.8 + p0)) @ I.ry(0.12 * math.sin(t * f1 * 0.6 + 1.3 * p0) - 0.05) @ I.sc(gr * bj, gr * bj, hj)
            R.draw(m_kern, M, lit=0.0); R.draw(m_huelle, M, lit=0.0, alpha=0.62, depth_write=False)
        for j in range(4):                                                                       # wenige Funken: steigen, treiben, verloeschen
            u = (t * 0.55 + j * 0.27 + 0.13 * math.sin(j * 3.7)) % 1.0
            if u < 0.9: R.draw(m_funke, I.place(fx + 0.06 * math.sin(j * 2.1) + 0.12 * u * math.sin(t * 1.3 + j), fy + 0.06 * math.cos(j * 2.1) + 0.10 * u, fz + 0.45 + 1.3 * u, 0.0, 1.0 - 0.6 * u), lit=0.0, alpha=1.0 - u / 0.9, depth_write=False)
        us = sm(t, 577.6, 579.0) - sm(t, 579.6, 580.9)                                            # ein langsamer Schluck mitten in der Einstellung
        for (m, ang, r_) in ((ph[int(round(us * (N_RAST - 1)))], 0.3, 1.15), (k1, 2.4, 1.1), (k2, 4.3, 1.2)):                 # Wenzl und zwei Kameraden im Kreis, Blick zum Feuer
            px_, py_ = fx + r_ * math.cos(ang), fy + r_ * math.sin(ang); R.draw(m, I.place(px_, py_, float(W.H(px_, py_)) + 0.02, ang + math.pi))
        for j in range(3): u = (t * 0.5 + j / 3.0) % 1.0; R.draw(W.m_rauch, I.place(fx + 0.3 * u, fy + 0.1 * u, fz + 0.7 + 1.6 * u, 0.0, 0.10 + 0.32 * u), alpha=0.12 * (1 - u) * min(1.0, 4.0 * u), depth_write=False)
        o = Overlay(cam); self.regnen(o, t, 0.5 * self.regen_a(cam, nacht)); wq = (fx + 1.15 * math.cos(0.3), fy + 1.15 * math.sin(0.3), fz + 1.02)
        KG.schild(o, wq, "WENZL", auf(t, 578.6, 580.2, 0.3), 300, 70, 24, AMBER, sub="FOUR DAYS UP IN MESSINES")   # Runde 14: Schild nach rechts oben (stand ueber dem Kameraden links – der wurde fuer Wenzl gehalten)
        self.takt(o, t, 1.0); return self.ende(o, nacht)

    def takt(self, o, t, a):
        """Kleines Schaubild: Hang im Profil – oben das Dorf (Ruhe), unten der vordere Graben; die Marke wandert hinauf und wieder hinab."""
        if a <= 0.004: return
        x0, y0, w, h = (600, 70, 720, 270) if drei.LOOK else (1180, 150, 640, 250); o.plate((x0, y0, x0 + w, y0 + h), a * 0.92); xs = np.linspace(0, 1, 60); prof = lambda u: 0.78 - 0.50 * (1 - np.cos(np.pi * np.clip((u - 0.18) / 0.62, 0, 1))) / 2
        P = [(x0 + 40 + (w - 80) * u, y0 + 40 + (h - 110) * float(prof(u)) + (14 if 0.10 < u < 0.14 else 0)) for u in xs]; o.line(P, HELL, 2.5, a * 0.9)
        for k in range(3): bxh = x0 + w - 150 + 34 * k; byh = P[-8][1]; o.line([(bxh, byh), (bxh, byh - 20), (bxh + 11, byh - 31), (bxh + 22, byh - 20), (bxh + 22, byh)], HELL, 2.0, a * 0.8)
        u = sm(t, 577.9, 578.9) - sm(t, 580.0, 580.9); um = 0.12 + 0.74 * u; q = (x0 + 40 + (w - 80) * um, y0 + 40 + (h - 110) * float(prof(um)) - 9 + (14 if u < 0.01 else 0)); h1 = 1 - u; mixc = lambda hh: tuple(int(c0 + (c1 - c0) * hh) for c0, c1 in zip((150, 158, 172), AMBER))
        o.dot(q, 20, AMBER, 0.25 * a); o.dot(q, 9, AMBER, a, outline=(255, 255, 255))
        o.text((x0 + 36, y0 + h - 58), "3–4 DAYS", "Inter-Bold.otf", 30, mixc(h1), a, "l", 2.0, shadow=False); o.text((x0 + 36, y0 + h - 24), "FRONT TRENCH", "Inter-Medium.otf", 17, HELL, a * 0.9, "l", 1.5, shadow=False)
        o.text((x0 + w - 36, y0 + h - 58), "4 DAYS", "Inter-Bold.otf", 30, mixc(1 - h1), a, "r", 2.0, shadow=False); o.text((x0 + w - 36, y0 + h - 24), "MESSINES · REST", "Inter-Medium.otf", 17, HELL, a * 0.9, "r", 1.5, shadow=False)

    # ------------------------------------------------------------------------------------------------ 6 · was vor ihm liegt; 700 km
    def s_quer(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k6, t); W.licht(0.0); W.schatten((self.mi, MS.YW, self.zb), 130.0); W.welt(cam, t, 0.0); self.leben(cam, t, 0.0); W.wenzl_wasser(t - 564.0); W.rutsch(9.0, RUTSCH_Y); W.ratte(t, MS.YW + 4.0, 7.0, 6.0)
        am = auf(t, 597.5, 601.0, 0.4)
        if am > 0: R.line(self.l_mass, AMBER, 3.4, am, emis=1.6, depth=False)
        o = Overlay(cam); ka2 = ramp(t, 600.5, 601.2); self.regnen(o, t, self.regen_a(cam) * (1 - ka2)); wk = W.wenzl_kopf
        KG.schild(o, (wk[0], wk[1], wk[2] - 0.5), "WENZL", auf(t, 581.6, 583.6), 190, -60, 26, AMBER); KG.tafel(o, "A WALL OF EARTH", None, auf(t, 582.0, 584.4))
        for (a0, a1, p, s, col, dx, dy) in ((584.4, 586.6, self.p_wehr, "PARAPET", TEXT, 150, 40), (585.7, 589.0, self.p_draht, "BARBED WIRE", TEXT, -170, -90), (587.9, 591.6, self.p_gras, "A STRIP OF GRASS", HELL, 120, -110), (591.5, 594.6, self.p_bdraht, "ENGLISH WIRE", KHAKI, -170, -90),
                                        (593.8, 597.0, self.p_bwehr, "THEIR PARAPET", KHAKI, 150, -90), (595.0, 597.2, self.p_bgraben, "THEIR TRENCH", KHAKI, -190, -60)):
            schild(o, cam, p, s, auf(t, a0, a1, 0.3), dx, dy, 28, col)
        KG.schild(o, (self.mi, MS.YW, self.zb + 3.0), "< 100 M", am, 150, -20, 42, AMBER, dot=False)
        if am > 0: KG.schild(o, (self.gx + 9.0, MS.YW, self.zb + 1.0), "GERMAN", am * 0.9, -150, -70, 24, GRAU, dot=False); KG.schild(o, (self.bx - 9.0, MS.YW, self.zb + 1.0), "BRITISH", am * 0.9, -150, -60, 24, KHAKI, dot=False)
        if ka2 > 0:                                                                                           # 600,5–606,2 die ganze Front: 700 km – und hier weniger als 100 m
            im, px = self.karte("wf"); self.lege(o, im, ka2); Lp = KG.glatt([px(*p) for p in WESTFRONT], 2); KG.strich(o, Lp, sm(t, 600.7, 602.2), ROT, 4.5, ka2)
            name(o, px(9.3, 50.6), "GERMANY", GRAU, ka2, 28); name(o, px(2.6, 48.3), "FRANCE", HELL, ka2 * 0.8, 28); name(o, px(4.9, 50.75), "BELGIUM", HELL, ka2 * 0.8, 19)
            q = px(2.75, 51.14); o.text((q[0] - 16, q[1] - 34), "NORTH SEA", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 600.8, 601.1), "r", 2.0); q = px(7.10, 47.45); o.text((q[0], q[1] + 16), "SWISS BORDER", "Inter-Medium.otf", 20, HELL, ka2 * ramp(t, 601.9, 602.2), "m", 2.0)
            a = ka2 * ramp(t, 601.3, 601.7); q = px(4.5, 48.75); o.plate((q[0] - 120, q[1] + 30, q[0] + 120, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 44), "700 KM", "Inter-Bold.otf", 40, ROT, a, "m", 3.0, shadow=False)
            a = ka2 * ramp(t, 602.8, 603.2); q = px(*MESS); o.dot(q, 7 + 18 * (1 - ramp(t, 602.8, 603.8)), AMBER, a * 0.35); o.dot(q, 7, AMBER, a, outline=(255, 255, 255))
            o.line([(q[0] + 8, q[1] - 6), (q[0] + 70, q[1] - 60)], AMBER, 2.0, a); o.plate((q[0] + 70, q[1] - 100, q[0] + 300, q[1] - 22), a, border=AMBER); o.text((q[0] + 185, q[1] - 86), "< 100 M", "Inter-Bold.otf", 40, AMBER, a, "m", 2.0, shadow=False)
            o.text((q[0] + 185, q[1] - 40), "DECEMBER 1914", "Inter-Medium.otf", 15, HELL, a, "m", 1.5, shadow=False)
        return self.ende(o)

    # ------------------------------------------------------------------------------------------------ Runde 14: Kamera-Marke auf der Sektorkarte
    def kamera_lage(self, t):
        """Wo die Kamera zur Stichwortzeit t (Aufnahme − DT) hinsieht, auf der schematischen Sektorkarte (lageplan.abschnitt): (ort, weg, u, az, kegel).
        weg = "hin" (Dorf -> Graben) | "her" (Graben -> Dorf) | None; u = Anteil auf dem Weg; az = Blickrichtung (Grad, 0 = Nord); kegel = Deckkraft des Sichtkegels.
        Kartenachsen: oben = Osten (Dorf), unten = Westen (britische Linie), rechts = Norden. Reine Funktion der Zeit, baut nichts."""
        W = self.W; QW, SW = W.w_ab[0], W.w_ab[1]
        if t < SCHNITT[1][0]:                                                                    # 3 · Nacht ueber dem Weg: Blickziel auf den Weg abgebildet
            c = MS.fahrt(self.k3, t); i = int(np.argmin(np.sum((QW - c.target[:2]) ** 2, 1))); return ("graben_dt2", "hin", min(1.0, float(SW[i]) / self.sj), c.az, 1.0)
        if t < SCHNITT[2][0]:                                                                    # 4 · hinter Wenzl bis zur Muendung
            wo = self.wenzl_ort(t); c = self.cam_muend(t, wo); return ("graben_dt2", "hin", min(1.0, (V_GANG * tau(t) + self.wnr * 1.7) / self.sj), c.az, 1.0)
        if t < SCHNITT[3][0]:                                                                    # 5 · im Graben – oben im Dorf am Feuer – wieder hinab
            v = sm(t, 576.5, 577.3) - sm(t, 580.0, 580.6); ka = abs(2.0 * v - 1.0)               # Sichtkegel blendet ueber die Ueberblendung hinweg aus und wieder ein
            if v >= 0.5:
                x, y, z, w = W.auf_weg(W.w_ab, 7.0); az = 90.0 - math.degrees(w) + 150.0 + 6.0 * sm(t, 577.8, 581.0)
            else: sw = (sm(t, 569.4, 572.4) - sm(t, 575.0, 578.0)) if drei.LOOK else 0.0; az = 180.0 - 8.0 * sw
            hoch, runter = sm(t, 576.4, 577.4), sm(t, 579.9, 580.9)
            if runter > 0.0: return ("graben_dt2", "hin", runter, az, ka)
            if hoch > 0.0: return ("dorf", "her", hoch, az, ka)
            return ("graben_dt2", "hin", 1.0, az, ka)
        c = MS.fahrt(self.k6, t); g = float(np.clip((self.gx - c.target[0]) / (self.gx - self.bx), 0.0, 1.0))                # 6 · ueber die Brustwehr ins Niemandsland
        return ((0.63, 0.43 + 0.26 * g), None, 1.0, c.az, 1.0)
    def marke(self, im, a, t, ort, weg, u, az, ka):
        """Sichtkegel (Bernstein, weich) am Kamerapunkt der Sektorkarte und, bei „the village“, ein Aufleuchten des Dorfes. Lage/Groesse wie lageplan.abschnitt (Ecke ro)."""
        import lageplan as LP; H, Wd = im.shape[:2]; k = Wd / 1920.0; w_, h_ = int(LP.BW * k), int(LP.BH * k); m = int(36 * k); x0, y0 = Wd - w_ - m, m
        pt = lambda p: (LP.ORTE_A[p] if isinstance(p, str) else p)
        if weg:                                                                                  # derselbe Punkt wie in abschnitt (Bogenlaenge in Kartenpixeln)
            Q = [(pt(p)[0] * w_, pt(p)[1] * h_) for p in weg]; s = np.concatenate([[0], np.cumsum([math.dist(Q[i], Q[i + 1]) for i in range(len(Q) - 1)])]); L = s[-1] * min(1.0, max(0.0, u)); px, py = Q[-1]
            for i in range(len(Q) - 1):
                if s[i + 1] >= L: f_ = (L - s[i]) / max(s[i + 1] - s[i], 1e-6); px, py = Q[i][0] + (Q[i + 1][0] - Q[i][0]) * f_, Q[i][1] + (Q[i + 1][1] - Q[i][1]) * f_; break
        else: px, py = pt(ort)[0] * w_, pt(ort)[1] * h_
        q = 3; lay = Image.new("RGBA", (w_ * q, h_ * q), (0, 0, 0, 0)); dr = ImageDraw.Draw(lay)
        dl = (557.3 <= t <= 560.2)
        if ka > 0.01:
            d = (math.cos(math.radians(az)), -math.sin(math.radians(az))); n = (-d[1], d[0]); hb = math.radians(30.0); puls = 0.85 + 0.15 * math.sin(t * 2.4)
            for j in range(6):                                                                   # weicher Kegel: sechs Faecher, innen kraeftiger
                L_ = (40.0 - 5.0 * j) * k * q; al = int(44 * ka * puls); poly = [(px * q, py * q)]
                for e in np.linspace(-hb, hb, 9): poly.append(((px + math.cos(e) * d[0] * L_ / q + math.sin(e) * n[0] * L_ / q) * q, (py + math.cos(e) * d[1] * L_ / q + math.sin(e) * n[1] * L_ / q) * q))
                dr.polygon(poly, fill=(255, 214, 140, al))
            r_ = (5.5 + 1.2 * math.sin(t * 2.4)) * k * q; dr.ellipse((px * q - r_, py * q - r_, px * q + r_, py * q + r_), fill=(232, 176, 72, 255), outline=(20, 22, 26, 255), width=max(1, int(k * q)))   # Punkt wie in abschnitt wieder obenauf
        if dl:                                                                                   # „the village“: das Dorf leuchtet auf (Hof + zwei Ringe, die sich ausbreiten)
            gx_, gy_ = LP.A_DORF[0] * w_ * q, LP.A_DORF[1] * h_ * q; e = ramp(t, 557.3, 557.7) * (1 - ramp(t, 559.4, 560.2))
            for j in range(5): r_ = (22 - 3.5 * j) * k * q; dr.ellipse((gx_ - r_, gy_ - r_ * 0.8, gx_ + r_, gy_ + r_ * 0.8), fill=(255, 196, 96, int(30 * e)))
            for j in range(2):
                f_ = ((t - 557.3) / 1.1 + j * 0.5) % 1.0; r_ = (10 + 26 * f_) * k * q; dr.ellipse((gx_ - r_, gy_ - r_ * 0.8, gx_ + r_, gy_ + r_ * 0.8), outline=(255, 210, 120, int(230 * e * (1 - f_))), width=max(2, int(2.2 * k * q)))
        lay = lay.resize((w_, h_), Image.LANCZOS)
        if a < 1.0: lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
        b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(lay, (x0, y0)); return np.asarray(b.convert("RGB"))

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0                                                           # Lageplan in der Ecke; weg, solange die Karte Ypern–Messines das Bild fuellt
        if not drei.LOOK:
            a = ramp(ta, 520.4, 521.2) * (1 - ramp(ta, 528.0, 528.8)) + ramp(ta, 541.0, 541.8) * (1 - ramp(ta, 548.0, 548.8))
            return lageplan.drauf(im, "messines", a, ta, "ro", unter="NOVEMBER 1914" if ta < 541.0 else "DECEMBER 1914")
        # Runde 12 (Nutzer: kleine Karte zu weit weg, unerklaerte Linien; „immer zeigen, von wo nach wo, wer wo ist“): eng gezoomte Lagekarte statt Flandern-Karte.
        a = ramp(ta, 520.4, 521.2) * (1 - ramp(ta, NAH_AUS - 0.8, NAH_AUS))
        if a > 0.004:
            import lagekarte as LK; plan = LK.Plan((2.935, 50.810), 19.0)
            E = [("linie", self.linie, (226, 64, 52), 2.6, "FRONT", (6, -10)), ("ort", YPERN, "YPRES", True, "o"), ("ort", GHEL, "GHELUVELT", False, "r"),
                 ("text", (2.865, 50.79), "BRITISH", (196, 176, 128), 10.0), ("text", (2.985, 50.775), "GERMAN", (170, 180, 176), 10.0),
                 ("weg", [GHEL, (2.95, 50.79), MESS], sm(ta, 521.4, 525.0)), ("punkt", MESS, AMBER, "16TH BAV. RES. · MESSINES", "r")]
            im = LK.drauf(im, a, ta, plan, E, "ro", "THE LINE", "NOVEMBER 1914")
        b = ramp(ta, 541.0, 541.8) * (1 - ramp(ta, 548.0, 548.8))                                                       # Ersatz tritt im Dorf an: Sektorkarte mit dem Dorf
        if b > 0.004: im = lageplan.abschnitt(im, b, ta, "dorf", unter="DECEMBER 1914 · IN THE VILLAGE")
        # Runde 14 (Nutzer 3:02: „in der Karte oben rechts soll immer aufleuchten, wo sich die Kamera gerade befindet“; 3:05 „the village“): die Sektorkarte steht jetzt
        # durchgehend von 553,4 bis 602 (nur waehrend der Lupe „FOOD CARRIERS“ 575–578 weg, die an derselben Stelle steht). Punkt = Blickziel der Kamera, auf den
        # Weg Dorf -> Graben bzw. ueber das Niemandsland abgebildet; dazu ein weicher Sichtkegel in Blickrichtung. Bei „the village“ (Wort 557,56) leuchtet das Dorf auf.
        b = ramp(ta, 553.4, 554.2) * (1 - ramp(ta, 574.5, 575.3)) + ramp(ta, 578.2, 578.9) * (1 - ramp(ta, 601.3, 602.0))
        if b > 0.004:
            ort, weg, u, az, ka = self.kamera_lage(ta - DT); WEG = ["dorf"] + lageplan.A_LAUF[1:]; wg = {"hin": WEG, "her": WEG[::-1]}.get(weg)
            x = ramp(ta, 581.6, 582.2)
            def karte(un): return self.marke(lageplan.abschnitt(im, b, ta, ort, weg=wg, u=u, unter=un), b, ta, ort, wg, u, az, ka)
            if x <= 0.0: im = karte("DECEMBER 1914")
            elif x >= 1.0: im = karte("LESS THAN 100 M")
            else: im = (karte("DECEMBER 1914").astype(np.float32) * (1 - x) + karte("LESS THAN 100 M").astype(np.float32) * x + 0.5).astype(np.uint8)
        return im
    def _frame(self, t):
        t = t + self.A0 - DT; S = (lambda x: self.s_feld(x) if x < 533.6 else self.s_antreten(x), self.s_dorf, self.s_muend, self.s_graben, self.s_quer); a = None; n = len(SCHNITT)
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d:
                w = ease((t - (m - d)) / (2 * d)); A = S[k](t).astype(np.float32); B = S[k + 1](t).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[sum(1 for (m, _) in SCHNITT if t >= m)](t)
        t0 = self.A0 - DT; f = ramp(t, t0 + 0.05, t0 + 1.25) * (1 - ramp(t, t0 + self.DUR - 0.7, t0 + self.DUR - 0.05))
        if f < 0.999: a = (a.astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
