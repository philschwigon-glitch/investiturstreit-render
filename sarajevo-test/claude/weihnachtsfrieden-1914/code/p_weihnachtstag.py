# -*- coding: utf-8 -*-
"""p_weihnachtstag – 25. Dezember 1914, Niemandsland bei St. Yvon (Filmzeit 1101,5–1196,7 s, Dauer 95,2 s).

ZEITLEISTE (Sprecher v2, an pausen.json gemessen; v2 = srt + 1,28 s in diesem Abschnitt)
 1101,85 "in the morning – the sky is cloudless and the ground is frozen white"   -> E0 weiter Frostmorgen, tiefe Sonne, leeres Feld
 1106,5  "first heads appear above the edge on both sides"                        -> E1 deutsche Brustwehr, Koepfe tauchen auf; Lupe: britische Linie
 1109,9  "then they climb out"                                                    -> E1 sie steigen heraus und gehen los
 1111,7  "the first thing they do is fetch the dead from December 19th"           -> E2 Traegerpaare mit zugedeckten Toten
 1115,7  "men from Somerset and Hampshire and Saxons too"                         -> E2 Schilder an den Traegern
 1119,6  "that day both sides bury their fallen in the same field"                -> E3 Graeberreihen, Schanzende beider Seiten
 1123,9  "Henry Williamson stands at a fresh German grave"                        -> E4 Williamson am Grab
 1127,6  "on the wooden cross it says: for fatherland and freedom" (bis 1131,1)   -> E4 Lupe auf die Kreuzinschrift
 1131,9  "many years later he tells how he said to a German ... god was on their side" (bis 1139,6) -> Sprechblase Brite (Kreuz + Schirmmuetze)
 1140,3  "the German answered that god was on the German side"                    -> Sprechblase Deutscher (Kreuz + Feldmuetze)
 1143,8  "... comrade, let's not quarrel on Christmas Day" (bis 1149,1)           -> Sprechblase Deutscher (Tannenbaum), Hand ausgestreckt
 1150,3  "Bairnsfather is right in the middle of it, in a sheepskin coat ..."     -> E5 Bairnsfather und der Leutnant
 1156,15 "with a pair of wire cutters he snips two buttons ..." (bis 1162,85)     -> E5 Lupe: Zange, Knoepfe, Tausch
 1163,6  "two months ago in the fog at Gheluvelt a cap was enough ..." (bis 1168,5) -> E6 Einsatzbild Gheluvelt (graue Muetze im Nebel)
 1169,2  "now they're giving each other pieces of their uniforms as presents"     -> E6 zwei tauschen die Muetzen
 1173,2  "a German fetches a camera and they line up together"                    -> E7 Stativkamera, gemischte Reihe
 1176,7  "one of Bairnsfather's gunners used to be a barber ... kneels patiently" -> E8 Haarschnitt
 1183,6  "and in Zehmisch's diary for this day it says"                           -> E9 Tafel Zehmisch
 1187,1  "a couple of Englishmen brought a football out of their trench and soon a lively game was underway" -> E9 zwei Briten bringen den Ball, einige kicken
 1193,2  "how wonderful and how strange, he writes" (bis ~1196,4)                 -> E9 Kamera steigt, weites Feld; Abblende
 (Der naechste Satz "less than 3 km north, in front of Messines ..." beginnt nach der Pause 1196,4–1197,0 und gehoert zu q_messines.)

ANNAHMEN (historisch belegt ist nur, was der Sprecher sagt)
 - Gelaende: das Wintergraben-Modell (graben.py, Abschnitt vor Messines) steht fuer St. Yvon, ~3 km suedlich; Linienabstand im Modell 190 m
   (bei St. Yvon stellenweise deutlich weniger). Wenzl und seine Posten (m_leute) werden NICHT gezeichnet – er ist nicht hier.
 - Vormittagssonne im Suedsuedosten (Azimut 163 Grad, 9 Grad hoch), wolkenlos (Sprecher: "cloudless", "frozen white").
 - Ort, Anordnung und Zahl aller Gruppen, Graeber und Kreuze; die Toten zugedeckt auf Tragen (kein Blut, nichts zu sehen).
 - Kleidung vereinfacht: keine Maentel; Sachsen mit Feldmuetze, Briten mit Schirmmuetze; Bairnsfather mit hellem Fellmantel und Wollmuetze.
 - Williamsons Gespraech ist eine spaete Erinnerung (Tafel "TOLD MANY YEARS LATER"); die Blasen zeigen nur Zeichen, keinen Wortlaut.
   Kreuzinschrift nach seinem Bericht: "Für Vaterland und Freiheit".
 - Der deutsche Offizier (Leutnant) mit Schirm an der Muetze; Aussehen der Zange, der Kamera (Kasten auf Stativ) angenommen.
 - "Pieces of their uniforms": gezeigt als Muetzentausch zweier Maenner (Tausch von Kopfbedeckungen ist fuer den Tag allgemein belegt, dieses Paar ist angenommen).
 - Fussball: nur was Zehmisch/der Sprecher sagt – zwei Briten bringen einen Ball, einige Maenner kicken. Wer mitspielt (hier gemischt), kein Tor, kein Ergebnis.
 - Einsatzbild Gheluvelt: gezeichnete Erinnerung (graue runde Muetze im Nebel), keine neue Aussage.
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import drei, front, graben, innen as I, messines as MS, heimat, gemein as KG, blase, lageplan
from drei import Geo, Overlay, ramp, ease

A0, DUR = 1101.5, 95.2
KH = np.array(front.KHAKI); FG = np.array(front.FELDGRAU)
SONNE = (0.2888, -0.9445, 0.1564)                                   # Richtung zur Sonne: Azimut 163 Grad, 9 Grad hoch (Vormittag; genau laengs der Ackerfurchen von graben.py – quer dazu zeichnete sie helle und dunkle Streifen)
CU, CV = -92.0, -46.0                                               # Mitte des Geschehens im Niemandsland (Grabenkoordinaten u, v)
KHK = (0.43, 0.39, 0.28)                                            # Khaki, etwas entsaettigt: in der warmen Morgensonne wurde das Modell-Khaki gelb
ERDE = (0.30, 0.25, 0.20); HOLZ = (0.50, 0.38, 0.24); DECKE = (0.47, 0.45, 0.42)
GRENZEN = [1101.5, 1106.3, 1111.5, 1119.4, 1123.6, 1149.7, 1163.2, 1172.8, 1176.4, 1183.3, 1196.7]
BX, BY = -14.0, 4.0                                                 # Bairnsfather
FX, FY = 3.6, 3.0                                                   # der Haarschnitt
UEB = 0.32                                                          # halbe Dauer der weichen Ueberblendung zwischen zwei Einstellungen

def sm(a, b, x):
    x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def auf(t, a, b, d=0.4): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))

# ------------------------------------------------------------------------------------------------------------------ Figuren
def kappe(f, deutsch, schirm=None, hoch=1.06):
    """Muetze im Kopfsystem (wie front.soldat): deutsch = runde Feldmuetze mit rotem Vorstoss, sonst khaki Schirmmuetze. -> Geo (noch nicht aufgesetzt)."""
    hr = f.hr; s = f.s; m = Geo(); col = tuple(FG) if deutsch else KHK; gr = (0.43, 0.45, 0.42) if deutsch else tuple(c * 0.92 for c in KHK); h = hoch
    m.revolve([(hr * 1.0, hr * 0.40), (hr * 1.01, hr * 0.78 * h)], 20, gr); m.revolve([(hr * 1.01, hr * 0.78 * h), (hr * 1.07, hr * 1.00 * h), (hr * 1.05, hr * 1.09 * h), (hr * 0.5, hr * 1.15 * h), (1e-4, hr * 1.16 * h)], 20, col)
    if deutsch: m.revolve([(hr * 1.065, hr * 0.985 * h), (hr * 1.085, hr * 1.005 * h), (hr * 1.06, hr * 1.025 * h)], 20, front.PASPEL)
    if schirm is None: schirm = not deutsch
    if schirm: m.box((hr * 0.8, -hr * 0.7, hr * 0.36), (hr * 1.55, hr * 0.7, hr * 0.44), (0.10, 0.09, 0.08) if deutsch else (0.20, 0.17, 0.12))
    return m
def brit(muetze=True, **kw):
    kw.setdefault("h", 1.74); kw.setdefault("coat", KHK); kw.setdefault("legs", tuple(c * 0.86 for c in KHK)); f = front.soldat(deutsch=False, muetze=False, nah=False, **kw)
    if muetze: I.add(f, kappe(f, False), f.Hd)
    return f
def deut(art=3, muetze=True, **kw):
    f = MS.landser(None, rucksack=False, art=art, nah=False, muetze=False, **kw)
    if muetze: I.add(f, kappe(f, True), f.Hd)
    return f
def leutnant(**kw):
    f = MS.landser(None, rucksack=False, art=6, nah=False, muetze=False, h=1.78, **kw); I.add(f, kappe(f, True, schirm=True, hoch=1.14), f.Hd); return f
def bairnsfather(**kw):
    """Fellmantel (hell, zottig) und Wollmuetze, wie der Sprecher ihn beschreibt."""
    f = front.soldat(deutsch=False, muetze=False, nah=False, h=1.76, coat=(0.80, 0.76, 0.66), legs=tuple(c * 0.86 for c in KHK), **kw); hr = f.hr; s = f.s; m = Geo(); wolle = (0.40, 0.35, 0.24)
    m.revolve([(hr * 1.07, hr * 0.30), (hr * 1.09, hr * 0.52), (hr * 1.03, hr * 0.56), (hr * 1.02, hr * 0.80), (hr * 0.86, hr * 1.08), (hr * 0.5, hr * 1.24), (1e-4, hr * 1.29)], 18, wolle); m.sphere((0, 0, hr * 1.30), hr * 0.20, tuple(c * 1.1 for c in wolle), 0.0, 8, 6); I.add(f, m, f.Hd)
    z = Geo(); r = np.random.default_rng(5)
    for k in range(80):
        a = r.uniform(0, 2 * math.pi); h = r.uniform(0.04, 0.55); rr = float(np.interp(h, [0.04, 0.28, 0.44, 0.55], [0.200, 0.205, 0.225, 0.200])) * s; c = r.uniform(0.70, 0.86)
        z.sphere((0.80 * rr * math.cos(a), 0.94 * rr * math.sin(a), h * s), r.uniform(0.045, 0.055) * s, (c, c * 0.96, c * 0.84), 0.0, 7, 5)
    I.add(f, z, f.T); return f
def graeber(u, deutsch, art=3):
    """Schanzender mit dem Spaten (Umlauf u = 0..1), nach messines.graeber – fuer beide Seiten."""
    c = math.cos(2 * math.pi * u); s_ = math.sin(2 * math.pi * u); st = 0.5 - 0.5 * c
    hr = (0.26 + 0.06 * st, -0.12, 0.98 - 0.26 * st + 0.10 * max(0.0, s_)); hl = (0.50 + 0.10 * st, 0.06, 0.66 - 0.34 * st); kw = dict(lean=0.26 + 0.30 * st, nod=0.25, step=0.5, reach=(hl, hr))
    f = deut(art, **kw) if deutsch else brit(**kw); MS.spaten(f, f.hands[1], f.hands[0], 0.95, 0.24, 0.17); return f
def trage(ph, deutsch):
    """Zwei Traeger hintereinander (Blick +x), zwischen ihnen die Trage mit einem zugedeckten Toten. Holme aus den tatsaechlichen Haenden."""
    g = Geo(); H = []
    for k, x in enumerate((1.12, -1.12)):
        kw = dict(walk=ph + 0.5 * k, tempo="schleichen", reach=((0.02, 0.27, 0.80), (0.02, -0.27, 0.80)), nod=0.12, h=1.75 - 0.03 * k)
        f = deut(4 + 3 * k, **kw) if deutsch else brit(**kw); H.append([np.asarray(h, float) + (x, 0, 0) for h in f.hands]); I.put(g, f, x, 0.0, 0.0, 0.0)
    for j in (0, 1):
        a, b = H[0][j], H[1][j]; e = (a - b) / np.linalg.norm(a - b); I.limb(g, b - e * 0.10, a + e * 0.10, 0.022, 0.022, HOLZ, 6)
    a = 0.5 * (H[0][0] + H[0][1]); b = 0.5 * (H[1][0] + H[1][1]); m = 0.5 * (a + b); L = 0.5 * float(np.linalg.norm(a - b)) - 0.16
    g.box((m[0] - L, -0.25, m[2] - 0.02), (m[0] + L, 0.25, m[2] + 0.015), (0.52, 0.47, 0.36)); d = Geo(); d.sphere((0, 0, 0), 1.0, DECKE, 0.0, 14, 8); I.add(g, d, I.tr(m[0], 0, m[2] + 0.13) @ I.sc(L * 0.92, 0.25, 0.17)); return g
def kreuz(g, x, y, z, h=0.85, b=0.52, tafel=False):
    """Holzkreuz, Vorderseite nach Sueden; Balken 9 cm (nichts Duenneres – flimmert sonst)."""
    g.box((x - 0.045, y - 0.03, z - 0.25), (x + 0.045, y + 0.03, z + h), HOLZ); g.box((x - b / 2, y - 0.032, z + h * 0.66), (x + b / 2, y + 0.032, z + h * 0.66 + 0.09), HOLZ)
    if tafel: g.box((x - 0.33, y - 0.045, z + h * 0.66 - 0.085), (x + 0.33, y - 0.03, z + h * 0.66 + 0.175), (0.62, 0.50, 0.34))

def _zeichen_gott(deutsch):
    def fn(d, P, linie, s):
        linie([(-0.52, -0.82), (-0.52, 0.42)]); linie([(-0.88, -0.40), (-0.16, -0.40)])                                          # Kreuz
        if deutsch:                                                                                                               # runde Feldmuetze mit rotem Band
            d.rounded_rectangle([*P(0.08, -0.34), *P(0.96, 0.10)], radius=int(0.12 * s), fill=(104, 112, 104)); d.rectangle([*P(0.11, 0.10), *P(0.93, 0.34)], fill=blase.ROT)
        else:                                                                                                                     # Schirmmuetze
            d.rounded_rectangle([*P(0.04, -0.36), *P(0.84, 0.08)], radius=int(0.14 * s), fill=(150, 128, 78)); d.rectangle([*P(0.10, 0.08), *P(0.78, 0.28)], fill=(120, 102, 62)); d.polygon([P(0.50, 0.28), P(1.02, 0.36), P(1.0, 0.50), P(0.50, 0.42)], fill=(60, 50, 38))
    return fn
def _zeichen_tanne(d, P, linie, s):
    for a, b, w in ((-0.82, -0.30, 0.34), (-0.50, 0.10, 0.50), (-0.14, 0.52, 0.66)): d.polygon([P(0.0, a), P(w, b), P(-w, b)], fill=blase.GRUEN)
    d.rectangle([*P(-0.09, 0.52), *P(0.09, 0.80)], fill=(110, 80, 50)); x, y = P(0.0, -0.84); r = 0.10 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=blase.BERN)
blase.EXTRA["p_gott_brit"] = _zeichen_gott(False); blase.EXTRA["p_gott_dt"] = _zeichen_gott(True); blase.EXTRA["p_tanne"] = _zeichen_tanne

def gheluvelt_bild(n=560):
    """Einsatzbild 'Gheluvelt im Nebel' (gezeichnet): Kopf und Schultern mit runder grauer Muetze, im Dunst verschwimmend."""
    im = Image.new("RGB", (n, n), (150, 154, 158)); d = ImageDraw.Draw(im)
    for k in range(9): y = int(n * (0.30 + 0.085 * k)); d.rectangle([0, y, n, n], fill=(150 - 5 * k, 154 - 5 * k, 156 - 5 * k))
    for x, s_ in ((0.16, 0.50), (0.84, 0.44), (0.66, 0.36)):                                                                      # kahle Staemme im Nebel
        d.rectangle([int(n * (x - 0.016 * s_ * 2)), int(n * 0.05), int(n * (x + 0.016 * s_ * 2)), n], fill=(128, 132, 135))
    c = (88, 94, 92); cx = 0.47 * n
    d.ellipse([cx - 0.34 * n, 0.70 * n, cx + 0.34 * n, 1.30 * n], fill=c); d.ellipse([cx - 0.125 * n, 0.41 * n, cx + 0.125 * n, 0.72 * n], fill=(120, 112, 104))
    d.rounded_rectangle([cx - 0.142 * n, 0.33 * n, cx + 0.142 * n, 0.475 * n], radius=int(0.035 * n), fill=(100, 106, 102)); d.rectangle([cx - 0.136 * n, 0.435 * n, cx + 0.136 * n, 0.475 * n], fill=(120, 60, 52))
    im = im.filter(ImageFilter.GaussianBlur(n * 0.012)); v = Image.new("RGB", (n, n), (176, 180, 184)); return Image.blend(im, v, 0.30)

# ------------------------------------------------------------------------------------------------------------------ Szene
class Szene:
    name = "p_weihnachtstag"; A0 = A0; DUR = DUR; out = "p_weihnachtstag.mp4"

    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.G = G = graben.Graben(R, F, furchen=False); self.tmp = {}; self.x0, self.y0 = G.x0, G.y0
        self.m_hauch = R.dampf(0.97); self.gh = gheluvelt_bild(); self._zc = {}
        self._graeber(); self._volk(); self._foto(); self._rauchorte = [(float(G.uc(v)) + 2.5, v) for v in (-96.0, -22.0, 34.0)]

    # ---- Ort
    def z(self, u, v):
        k = (round(u, 2), round(v, 2)); h = self._zc.get(k)
        if h is None: h = self._zc[k] = float(self.G.z(u, v))
        return h
    def W(self, du, dv, dz=0.0):
        """Weltpunkt aus Versatz zur Mitte des Geschehens."""
        u, v = CU + du, CV + dv; return (self.x0 + u, self.y0 + v, self.z(u, v) + dz)
    def put(self, g, f, du, dv, ang=0.0, dz=0.0):
        p = self.W(du, dv, dz); I.put(g, f, p[0], p[1], p[2], ang)
    def frei(self, du, dv, rand=1.5):
        return all(math.hypot(CU + du - u, CV + dv - v) > w + rand for u, v, w in self.G.krater)

    # ---- feste Dinge
    def _graeber(self):
        """Zwei Reihen frischer Graeber (Erde auf dem Reif), Kreuze am Nordende; das letzte Grab der vorderen Reihe ist das deutsche Grab, an dem Williamson steht."""
        g = Geo(); r = np.random.default_rng(3); self.grab = []
        for q in range(2):
            for i in range(6):
                du, dv = -8.6 + 2.6 * i, 12.0 + 3.6 * q; offen = q == 1 and i < 2; z = self.z(CU + du, CV + dv); x, y = self.x0 + CU + du, self.y0 + CV + dv; self.grab.append((du, dv, offen))
                if offen:                                                                      # hier wird noch gegraben: dunkle Grube (flach aufgelegt) und Aushub daneben
                    m = Geo(); m.sphere((0, 0, 0), 1.0, (0.17, 0.14, 0.11), 0.0, 14, 6); I.add(g, m, I.tr(x, y, z - 0.02) @ I.sc(0.46, 0.98, 0.07)); m = Geo(); m.sphere((0, 0, 0), 1.0, ERDE, 0.0, 12, 6); I.add(g, m, I.tr(x - 0.95, y, z - 0.05) @ I.sc(0.42, 0.85, 0.30)); continue
                m = Geo(); c = r.uniform(0.92, 1.08); m.sphere((0, 0, 0), 1.0, tuple(k * c for k in ERDE), 0.0, 14, 7); I.add(g, m, I.tr(x, y, z - 0.06) @ I.sc(0.48, 1.0, 0.34)); kreuz(g, x, y + 1.08, z, tafel=(q == 0 and i == 5), h=0.95 if (q == 0 and i == 5) else 0.82)
        for du, dv, a in ((-11.6, 13.2, 1.45), (-11.9, 16.4, 1.62)):                           # zwei abgestellte Tragen: Tote, die noch auf ihr Grab warten (zugedeckt)
            p = self.W(du, dv); t = Geo(); t.box((-0.95, -0.25, 0.10), (0.95, 0.25, 0.135), (0.52, 0.47, 0.36)); d = Geo(); d.sphere((0, 0, 0), 1.0, DECKE, 0.0, 14, 8); I.add(t, d, I.tr(0, 0, 0.26) @ I.sc(0.88, 0.25, 0.17))
            for sy in (-0.27, 0.27): I.limb(t, (-1.2, sy, 0.10), (1.2, sy, 0.10), 0.022, 0.022, HOLZ, 6)
            I.put(g, t, p[0], p[1], p[2], a)
        self.m_grab = self.R.mesh(g)
        du, dv, _ = self.grab[5]; self.wgrab = (du, dv); p = self.W(du, dv + 1.08); h = 0.95; s = Geo()                # Inschrift (nur im Lupenbild gezeichnet – zu fein fuer die Ferne)
        for k, zeile in enumerate(("Für Vaterland", "und Freiheit")):
            heimat.schrift(s, zeile, 0.062, (p[0], p[1] - 0.047, p[2] + h * 0.66 + 0.055 - 0.105 * k), (1, 0, 0), (0, 0, 1), (0.10, 0.08, 0.06))
        self.m_schrift = self.R.mesh(s); self.kreuzpunkt = (p[0], p[1] - 0.05, p[2] + h * 0.66 + 0.045)

    def _volk(self):
        """Stehende Gruppen im Niemandsland (fest): je ein Brite und ein Deutscher, Haendedruck, Geben und Nehmen, Zuhoeren."""
        g = Geo(); r = np.random.default_rng(11); orte = []; self.volk = []
        sperr = [(4.4, 11.0, 6.0), (-2.0, 14.0, 12.5), (BX, BY, 4.5), (-6.0, -10.0, 4.0), (-20.0, -21.5, 8.5), (FX, FY, 4.5), (-26.0, -4.0, 11.0), (-12.0, 14.5, 3.0), (-1.2, -5.6, 4.0), (0.4, -1.8, 4.0), (7.0, 4.0, 4.0), (6.0, 7.0, 3.5), (BX - 0.5, BY - 8.5, 4.0), (BX, BY - 4.5, 4.0), (-0.5, -17.5, 4.0), (-2.8, -14.0, 3.5), (-12.0, -32.0, 4.0), (-14.5, -28.0, 4.0), (5.0, -4.0, 3.0)]
        sperr += [(a + 0.37 * d, b - 0.92 * d, 3.2) for a, b in ((4.4, 10.5), (BX, BY), (-6.0, -10.0), (FX, FY), (-20.0, -21.5)) for d in (4.5, 9.0, 13.5)]   # niemand, dessen langer Schatten auf die Hauptfiguren faellt
        n = 0
        while len(orte) < 17 and n < 4000:
            n += 1; du, dv = r.uniform(-44, 12), r.uniform(-32, 28)
            if not self.frei(du, dv, 2.0) or du > 16.0 - 6.0 - 0.41 * (4.4 - dv) or any(math.hypot(du - a, dv - b) < c for a, b, c in sperr) or any(math.hypot(du - a, dv - b) < 4.2 for a, b in orte): continue
            orte.append((du, dv)); a = r.uniform(0, 2 * math.pi); d = r.uniform(0.80, 0.98); art = r.integers(0, 4); e = np.array((math.cos(a), math.sin(a)))
            for k in (0, 1):
                kw = dict(nod=r.uniform(0.0, 0.12), turn=r.uniform(-0.2, 0.2), lean=r.uniform(0.0, 0.06))
                if art == 0: kw["reach"] = (None, (d / 2, 0.0, 1.02))                                                      # Haendedruck
                elif art == 1: kw["reach"] = ((None, (0.42, -0.10, 1.14)) if k == 0 else ((0.36, 0.10, 1.10), None))        # einer gibt, einer nimmt
                elif art == 2 and k == 0: kw["reach"] = (None, (0.14, -0.10, 1.50))                                        # Zigarette am Mund
                deutsch = (k == 0) == (len(orte) % 2 == 0); f = deut(int(r.integers(1, 9)), h=r.uniform(1.68, 1.80), **kw) if deutsch else brit(h=r.uniform(1.68, 1.80), **kw)
                q = np.array((du, dv)) + e * (d / 2) * (-1 if k == 0 else 1); self.put(g, f, q[0], q[1], a + (0 if k == 0 else math.pi)); self.volk.append((q[0], q[1], a + (0 if k == 0 else math.pi)))
            if r.random() < 0.45:                                                                                         # ein Dritter hoert zu
                b = a + math.pi / 2; q = np.array((du, dv)) + 0.95 * np.array((math.cos(b), math.sin(b))); deutsch = bool(r.integers(0, 2)); kw = dict(nod=0.05, turn=r.uniform(-0.3, 0.3))
                self.put(g, deut(int(r.integers(1, 9)), **kw) if deutsch else brit(**kw), q[0], q[1], b + math.pi)
        self.m_volk = self.R.mesh(g)

    def _foto(self):
        """Gruppe vor der Kamera: hinten sechs stehend, vorn vier kniend, Briten und Deutsche gemischt; zwei Plaetze bleiben fuer die, die noch dazutreten."""
        g = Geo(); self.fg = (-22.0, -20.0); self.fd = np.array((0.769, -0.639)); self.fe = np.array((0.639, 0.769)); ang = math.atan2(self.fd[1], self.fd[0]); self.fang = ang
        for i in range(6):
            if i in (0, 5): continue
            q = np.array(self.fg) + self.fe * (i - 2.5) * 0.66; f = deut(1 + i, h=1.72 + 0.02 * (i % 3)) if i % 2 else brit(h=1.72 + 0.02 * (i % 3)); self.put(g, f, q[0], q[1], ang)
        for i in range(4):
            q = np.array(self.fg) + self.fe * (i - 1.5) * 0.72 + self.fd * 0.85; kw = dict(kneel=True, lean=0.10, reach=((0.30, 0.12, 0.62), (0.30, -0.12, 0.62)))
            self.put(g, brit(**kw) if i % 2 else deut(5 + i, **kw), q[0], q[1], ang)
        self.fp = np.array(self.fg) + self.fd * 6.0; k = Geo(); k.box((-0.16, -0.13, 1.18), (0.16, 0.13, 1.42), (0.20, 0.14, 0.09)); k.box((0.16, -0.085, 1.22), (0.27, 0.085, 1.38), (0.09, 0.08, 0.08)); k.sphere((0.28, 0, 1.30), 0.045, (0.55, 0.60, 0.68), 0.2, 10, 6)
        for a in (0.0, 2.1, 4.2): I.limb(k, (0.0, 0.0, 1.18), (0.50 * math.cos(a), 0.50 * math.sin(a), 0.0), 0.026, 0.024, HOLZ, 6)
        q = self.fp - self.fd * 0.0; self.put(g, k, q[0], q[1], ang + math.pi)
        self.m_foto = self.R.mesh(g); self.m_platz = self.R.mesh(self._platz())

    def _platz(self):
        """Runde 10 (Nutzer 6:59: ein echtes Fussballfeld in den Schnee gezeichnet): Seitenlinien und Mittellinie als festgetretene Spur im Schnee
        (5 cm ueber dem Boden, 18 cm breit), Mittelkreis, Tore aus je zwei Muetzen. ANGENOMMEN: Form und Groesse (16 x 12 m, ein Bolzplatz)."""
        g = Geo(); C = (0.66, 0.68, 0.74); u0, u1, v0, v1 = -33.5, -17.5, -10.0, 2.5; um = (u0 + u1) / 2; vm = (v0 + v1) / 2
        def spur(P, b=0.18):
            for (a1, c1), (a2, c2) in zip(P[:-1], P[1:]):
                L = math.hypot(a2 - a1, c2 - c1); n = max(1, int(L / 0.8)); e = ((c1 - c2) / L * b / 2, (a2 - a1) / L * b / 2)
                for i in range(n):
                    p1 = (a1 + (a2 - a1) * i / n, c1 + (c2 - c1) * i / n); p2 = (a1 + (a2 - a1) * (i + 1) / n, c1 + (c2 - c1) * (i + 1) / n)
                    Q = [self.W(p1[0] - e[0], p1[1] - e[1], 0.05), self.W(p2[0] - e[0], p2[1] - e[1], 0.05), self.W(p2[0] + e[0], p2[1] + e[1], 0.05), self.W(p1[0] + e[0], p1[1] + e[1], 0.05)]
                    g.quads(np.array([Q], np.float32), C)
        spur([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)]); spur([(um, v0), (um, v1)])
        spur([(um + 1.8 * math.cos(a), vm + 1.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 17)])
        for uu in (u0, u1):                                                                     # Tore: je zwei Muetzen im Schnee
            for dv in (-1.6, 1.6):
                p = self.W(uu, vm + dv, 0.0); m = Geo(); m.revolve([(0.11, 0.0), (0.11, 0.07), (0.0, 0.08)], 12, (0.36, 0.38, 0.33) if uu < um else (0.44, 0.38, 0.24)); I.add(g, m, I.tr(*p))
        return g

    def _mesh(self, name, geo):
        R = self.R; alt = self.tmp.pop(name, None)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = self.tmp[name] = R.mesh(geo); return m

    # ---- bewegte Figuren je Einstellung -> (Geo, Merkpunkte)
    def akt(self, k, ta):
        g = Geo(); P = {}; G = self.G
        if k == 1:                                                                             # Koepfe ueber der Brustwehr, dann heraus
            for i, dv in enumerate((-8.2, -5.6, -3.1, -0.4, 2.3, 4.9, 7.6)):
                v = CV + dv; uc = float(G.uc(v)); t1 = 1106.6 + 0.33 * ((i * 3) % 7); t2 = 1109.9 + 0.22 * ((i * 5) % 7); zs = self.z(uc - 0.54, v); zb = self.z(uc - 2.5, v)
                a = sm(t1, t1 + 1.1, ta); c = sm(t2, t2 + 1.5, ta); w = max(0.0, ta - (t2 + 1.2)) * 0.95
                if w <= 0: u = uc - 0.54 - 1.96 * c; z = zs - 0.82 * (1 - a) + (zb - zs) * c; f = deut(1 + i, lean=0.10 * (1 - a) + 0.55 * math.sin(math.pi * c), nod=0.25 * (1 - a) - 0.3 * math.sin(math.pi * c), step=0.6 * math.sin(math.pi * c), turn=0.25 * math.sin(i * 1.7) * (1 - c))
                else: u = uc - 2.5 - w; z = self.z(round(u, 1), v) * 0.0 + float(G.z(u, v)); f = deut(1 + i, walk=w / 1.45 + 0.13 * i, tempo="schleichen")
                I.put(g, f, self.x0 + u, self.y0 + v, z, math.pi)
        elif k == 11:                                                                          # Lupenbild: britische Linie
            for i, dv in enumerate((-4.6, -1.9, 0.9, 3.4)):
                v = CV + 6.0 + dv; ub = float(G.ub(v)); t1 = 1107.0 + 0.4 * ((i * 3) % 4); t2 = 1110.0 + 0.25 * i; zs = self.z(ub + 0.4, v); zb = self.z(ub + 2.6, v); a = sm(t1, t1 + 1.1, ta); c = sm(t2, t2 + 1.5, ta)
                I.put(g, brit(lean=0.10 * (1 - a) + 0.5 * math.sin(math.pi * c), nod=0.2 * (1 - a), step=0.6 * math.sin(math.pi * c)), self.x0 + ub + 0.4 + 2.2 * c, self.y0 + v, zs + 0.95 * a + (zb - zs - 0.95) * c, 0.0)
        elif k == 2:                                                                           # Traeger mit den Toten; andere gehen ins Feld
            for j, (a, b, deutsch, s0) in enumerate((((-1.0, -5.0), (-15.0, 9.0), True, 1.0), ((-6.0, -18.0), (-18.0, 7.0), False, 1.5))):
                a, b = np.array(a), np.array(b); e = (b - a) / np.linalg.norm(b - a); s = s0 + 0.80 * (ta - 1111.5); q = a + e * s; ang = math.atan2(e[1], e[0]); self.put(g, trage(s / 1.30 + 0.3 * j, deutsch), q[0], q[1], ang); P["trage%d" % j] = self.W(q[0], q[1], 2.0)
            for j, (a, b, deutsch, s0) in enumerate((((10.0, 16.0), (-12.0, 6.0), True, 2.0), ((12.0, 12.5), (-10.0, 3.0), True, 0.0), ((-30.0, -4.0), (-8.0, 2.0), False, 1.0), ((-32.5, -1.5), (-10.0, 4.0), False, 2.4), ((6.0, 22.0), (-14.0, 12.0), True, 1.0))):
                a, b = np.array(a), np.array(b); e = (b - a) / np.linalg.norm(b - a); s = s0 + 1.05 * (ta - 1111.5); q = a + e * s; kw = dict(walk=s / 1.5 + 0.21 * j, tempo="walk"); self.put(g, deut(2 + j, **kw) if deutsch else brit(**kw), q[0], q[1], math.atan2(e[1], e[0]))
        if k in (3, 4, 9):                                                                     # zwei schanzen an den offenen Graebern, Seite an Seite
            for j, (du, dv, _) in enumerate(self.grab[6:8]): self.put(g, graeber(((ta + 0.9 * j) / 2.6) % 1.0, j == 0, 7), du + 0.0, dv - 1.45, math.pi / 2)
        if k == 3:                                                                             # eine Trage kommt an
            a, b = np.array((2.0, 0.0)), np.array((-9.0, 9.0)); e = (b - a) / np.linalg.norm(b - a); s = 0.80 * (ta - 1118.6); q = a + e * s; self.put(g, trage(s / 1.30, False), q[0], q[1], math.atan2(e[1], e[0]))
            for du, dv, ang, deutsch in ((-6.0, 10.0, 1.5, True), (-3.4, 10.2, 1.62, False), (2.0, 10.1, 1.5, True)): self.put(g, deut(5, nod=0.45, lean=0.06, reach=((0.16, 0.05, 0.92), (0.16, -0.05, 0.92))) if deutsch else brit(nod=0.45, lean=0.06, reach=((0.16, 0.05, 0.92), (0.16, -0.05, 0.92))), du, dv, ang)
        if k in (4, 41):                                                                       # Williamson und ein Deutscher am Grab
            du, dv = self.wgrab; d1 = sm(1131.4, 1133.2, ta); red_w = sm(1133.3, 1134.0, ta) * (1 - sm(1139.2, 1139.9, ta)); red_d = sm(1140.2, 1140.8, ta) * (1 - sm(1148.8, 1149.4, ta)); hand = sm(1146.3, 1147.3, ta)
            # Runde 10 (Nutzer 6:10: wirklich die Haende geben): beide machen einen halben Schritt aufeinander zu, drehen sich gerade zueinander, die rechten Haende treffen sich in der Mitte
            pw0, pd0 = np.array((du - 0.35, dv - 1.75)), np.array((du + 1.05, dv - 1.55)); e = (pd0 - pw0) / np.linalg.norm(pd0 - pw0); a0 = math.atan2(e[1], e[0]); st = sm(1145.4, 1146.6, ta)
            pw = pw0 + e * 0.32 * st; pd = pd0 - e * 0.30 * st; sep = float(np.linalg.norm(pd - pw)); vf = sep / 2 - 0.02
            aw = (math.pi / 2 - 1.15 * d1) * (1 - st) + a0 * st; ad = (math.pi / 2 + 1.35 * d1) * (1 - st) + (a0 + math.pi) * st; sch = 0.03 * math.sin(ta * 9.0) * sm(1147.2, 1147.6, ta) * (1 - sm(1149.0, 1149.6, ta))
            kww = dict(walk=round(0.32 * st / 1.44, 4)) if 0.01 < st < 0.99 else {}; kwd = dict(walk=round(0.30 * st / 1.44, 4)) if 0.01 < st < 0.99 else {}
            rw = (None, (0.34 + 0.05 * red_w * math.sin(ta * 2.6), -0.14, 1.12)) if hand < 0.02 else (None, (0.34 + (vf - 0.34) * hand, -0.14 + 0.13 * hand, 1.12 - 0.12 * hand + sch))
            f = brit(nod=0.38 * (1 - d1) + 0.03 * red_w * math.sin(ta * 2.1), lean=0.05, turn=-0.25 * d1 * (1 - st), reach=((0.18, 0.05, 0.92), (0.18, -0.05, 0.92)) if red_w < 0.02 and hand < 0.02 else rw, h=1.76, **kww)
            self.put(g, f, pw[0], pw[1], aw); P["wil"] = self.W(pw[0], pw[1], 1.92)
            rd = (None, (0.30 + 0.05 * red_d * math.sin(ta * 2.4) + (vf - 0.30) * hand, -0.12 + 0.11 * hand, 1.10 - 0.10 * hand + sch)) if red_d > 0.02 else None
            f = deut(2, nod=0.30 * (1 - d1) + 0.03 * red_d * math.sin(ta * 2.3), turn=0.2 * d1 * (1 - st), reach=rd, h=1.73, **kwd)
            self.put(g, f, pd[0], pd[1], ad); P["dt"] = self.W(pd[0], pd[1], 1.89)
            if hand > 0.5: self._hd = (np.asarray(self.W(*pw)), np.asarray(self.W(*pd)))
        if k in (5, 51):                                                                       # Bairnsfather und der Leutnant
            g1 = sm(1156.2, 1157.2, ta) * (1 - sm(1159.9, 1160.5, ta)); sn = max(math.exp(-((ta - 1158.0) / 0.16) ** 2), math.exp(-((ta - 1159.5) / 0.16) ** 2)); g2 = sm(1160.3, 1161.3, ta); ab1 = ta > 1158.0; ab2 = ta > 1159.5; D = 0.80
            hr = (0.22 + 0.36 * g1, -0.16 + 0.12 * g1, 0.95 + (0.30 if not ab1 else 0.16) * g1); hl = (0.20 + 0.24 * g2, 0.14, 0.98 + 0.10 * g2)
            f = bairnsfather(reach=(hl, hr), nod=0.10 + 0.12 * g1, lean=0.04 + 0.05 * g1); h = np.asarray(f.hands[1], float); auf_ = 0.045 * (1 - sn)                           # Drahtschere in der Rechten: zwei Schenkel, zwei kurze Backen
            for sg in (1, -1): I.limb(f, h + (-0.10, 0, sg * 0.035), h + (0.06, 0, sg * 0.01), 0.012, 0.012, (0.45, 0.10, 0.08), 5); I.limb(f, h + (0.06, 0, sg * 0.01), h + (0.14, 0, sg * auf_), 0.013, 0.008, (0.30, 0.31, 0.33), 5)
            if g2 > 0.02:
                hl_ = np.asarray(f.hands[0], float)
                for sy in (-0.022, 0.022): f.sphere(tuple(hl_ + (0.02, sy, 0.045)), 0.016, (0.80, 0.62, 0.22), 0.25, 8, 6)
            self.put(g, f, BX, BY, 0.0); P["bf"] = self.W(BX, BY, 1.98)
            f = leutnant(reach=((0.20 + 0.24 * g2, 0.14 - 0.28 * g2, 1.02 + 0.0 * g2), None) if g2 > 0.02 else None, nod=0.22 * g1 + 0.1 * g2)
            if ab1 or ab2:                                                                     # die abgeschnittenen Knoepfe fehlen: dunkle Stellen am Rock (Faden)
                for z_, on in ((1.31, ab1), (1.17, ab2)):
                    if on: f.sphere((0.158, 0.0, z_), 0.017, (0.16, 0.17, 0.16), 0.0, 8, 6)
            self.put(g, f, BX + D, BY, math.pi); P["lt"] = self.W(BX + D, BY, 1.98)
        if k == 6:                                                                             # zwei tauschen die Muetzen
            t = ta - 1169.3; D = 0.95; r1 = sm(0.0, 0.5, t) * (1 - sm(0.5, 1.2, t)); ex = sm(0.5, 1.2, t) * (1 - sm(1.8, 2.5, t)); nimm = sm(1.0, 1.7, t) * (1 - sm(1.8, 2.6, t)); kopf = sm(1.8, 2.6, t) * (1 - sm(2.8, 3.4, t)); F_ = []
            for j, deutsch in enumerate((False, True)):
                rr = (0.10 + 0.32 * ex, -0.13 - 0.05 * ex, 0.95 + 0.72 * r1 + 0.20 * ex) if (r1 > 0.02 or ex > 0.02) else None; ll = None
                if kopf > 0.02: ll = (0.10 + 0.0 * kopf, 0.13, 1.10 + 0.57 * kopf)
                elif nimm > 0.02: ll = (0.10 + 0.43 * nimm, 0.13 + 0.05 * nimm, 0.95 + 0.20 * nimm)
                kw = dict(reach=(ll, rr), nod=0.08, h=1.74); f = deut(3, muetze=False, **kw) if deutsch else brit(muetze=False, **kw); F_.append(f)
            for j, f in enumerate(F_):
                o = F_[1 - j]; eigen = kappe(f, j == 1); fremd = kappe(f, j == 0); hr = f.hr
                if t < 0.5: I.add(f, eigen, f.Hd)
                elif t < 1.8: I.add(f, eigen, I.tr(*(np.asarray(f.hands[1], float) + (0.02, 0, -hr * 0.55))))
                elif t < 2.6: I.add(f, fremd, I.tr(*(np.asarray(f.hands[0], float) + (0.02, 0, -hr * 0.55 - 0.5 * hr * kopf * 0))))
                else: I.add(f, fremd, f.Hd)
                self.put(g, f, -6.0 + (D if j else 0.0), -10.0 + (0.0 if j else 0.0), math.pi if j else 0.0)
            P["tausch"] = self.W(-6.0 + D / 2, -10.0, 1.95)
        if k == 7:                                                                             # der Fotograf; zwei treten noch in die Reihe
            f = deut(8, lean=0.22, nod=0.2, reach=((0.36, 0.12, 1.26), (0.36, -0.12, 1.26))); q = self.fp + self.fd * 0.52; self.put(g, f, q[0], q[1], self.fang + math.pi)
            for j, i in enumerate((0, 5)):
                ziel = np.array(self.fg) + self.fe * (i - 2.5) * 0.66; von = ziel + self.fe * (4.2 if i else -4.2) + self.fd * 1.6; u = sm(1172.6 + 0.5 * j, 1175.4 + 0.5 * j, ta); u_lin = (ta - (1172.6 + 0.5 * j)) / 2.8; q = von + (ziel - von) * u; e = ziel - von
                steht = u > 0.985; ang = math.atan2(e[1], e[0]) * (1 - sm(0.9, 1.0, u)) + self.fang * sm(0.9, 1.0, u); kw = dict() if steht else dict(walk=float(np.linalg.norm(e)) * u / 1.45, tempo="schleichen")
                self.put(g, brit(**kw) if j else deut(4, **kw), q[0], q[1], ang)
        if k == 8:                                                                             # der Kanonier, frueher Friseur, schneidet einem knienden Deutschen das Haar
            w = ta * 3.2; f = deut(5, muetze=False, kneel=True, nod=0.22, lean=0.04, reach=((0.26, 0.11, 0.56), (0.26, -0.11, 0.56))); self.put(g, f, FX, FY, -2.2)
            e = np.array((math.cos(-2.2), math.sin(-2.2))); q = np.array((FX, FY)) - e * 0.52; sch = 0.5 + 0.5 * math.sin(w * 2.0); sw = 0.10 * math.sin(ta * 0.9)
            b = brit(nod=0.42, lean=0.14, reach=((0.36, 0.10 + sw, 1.20), (0.40, -0.04 + sw, 1.26 + 0.02 * math.sin(ta * 1.3)))); h = np.asarray(b.hands[1], float); hl = np.asarray(b.hands[0], float)
            for sg in (1, -1): I.limb(b, h + (0.0, 0, 0.0), h + (0.13, sg * 0.022 * sch, 0.01), 0.008, 0.005, (0.72, 0.74, 0.78), 5)
            b.box(tuple(hl + (-0.01, -0.012, -0.05)), tuple(hl + (0.10, 0.012, 0.0)), (0.16, 0.12, 0.08))                         # Kamm in der Linken
            self.put(g, b, q[0], q[1], -2.2); P["friseur"] = self.W(q[0], q[1], 1.95)
        if k == 9:                                                                             # der Ball
            B, bz = self.ball(ta); heim = [(-30.5, -2.0, False), (-28.0, -7.5, False), (-22.0, -1.0, True), (-21.0, -7.0, True), (-25.5, 0.5, False)]
            for j, (hu, hv, deutsch) in enumerate(heim):
                q, weg, ziel = self.spieler(j, ta); e = ziel - q; ang = math.atan2(e[1], e[0]) if np.linalg.norm(e) > 0.05 else 0.0; v_ = float(np.linalg.norm(self.spieler(j, ta + 0.1)[0] - self.spieler(j, ta - 0.1)[0])) / 0.2
                kw = dict(walk=weg / (2.2 if v_ > 1.7 else 1.45), tempo="jog" if v_ > 1.7 else "walk") if v_ > 0.25 else dict(turn=0.0)
                if j == 0 and ta < 1190.0: kw["reach"] = (None, (0.16, -0.30, 1.08))                                             # der Ball unterm Arm
                f = deut(2 + j, **kw) if deutsch else brit(**kw)
                if j == 0 and ta < 1190.0: hd = np.asarray(f.hands[1], float); f.sphere(tuple(hd + (0.0, 0.03, 0.06)), 0.11, (0.42, 0.26, 0.14), 0.0, 14, 9)
                self.put(g, f, q[0], q[1], ang)
            if ta >= 1190.0: p = self.W(B[0], B[1], 0.11 + bz); g.sphere(p, 0.11, (0.42, 0.26, 0.14), 0.0, 14, 9)
            for j, (su, sv, deutsch) in enumerate(((-31.0, -11.4, True), (-29.6, -11.7, False), (-26.8, -11.3, True), (-23.9, -11.6, False), (-21.6, -11.3, True), (-19.4, -11.5, False), (-24.6, 3.9, True), (-28.2, 4.0, False))):   # Runde 10: Zuschauer am Rand, freuen sich (Arme hoch)
                jb = max(0.0, math.sin(ta * 1.1 + j * 1.9)) ** 4 * sm(1190.4, 1191.4, ta); a_ = round(1.20 * jb, 2); b_ = round(0.2 + 2.1 * jb, 2); kw = dict(arms=((a_, b_), (a_, b_)), turn=round(0.15 * math.sin(ta * 0.5 + j), 2))
                self.put(g, deut(10 + j, **kw) if deutsch else brit(**kw), su, sv, math.pi / 2 if sv < 0 else -math.pi / 2)
            P["ball"] = self.W(-26.0, -4.0, 2.0)
        return g, P

    # Ball und Spieler: geschlossene Formeln (jedes Bild einzeln berechenbar)
    KICK = [(1190.0, (-28.6, -3.6)), (1190.9, (-27.6, -4.2)), (1192.1, (-22.6, -2.4)), (1193.4, (-22.2, -6.2)), (1194.7, (-27.4, -6.6)), (1195.9, (-25.6, -0.6)), (1197.4, (-22.4, -2.0))]
    WER = [0, 0, 2, 3, 1, 4, 2]
    def ball(self, ta):
        K = self.KICK
        if ta <= K[0][0]: return np.array(K[0][1]), 0.0
        for (t0, a), (t1, b) in zip(K[:-1], K[1:]):
            if ta <= t1:
                u = (ta - t0) / (t1 - t0); w = 1 - (1 - u) ** 1.6; d = math.hypot(b[0] - a[0], b[1] - a[1]); return np.array(a) + (np.array(b) - np.array(a)) * w, 0.10 * d * 4 * w * (1 - w) * (0.5 if d < 2 else 1.0)
        return np.array(K[-1][1]), 0.0
    def _spur(self, j):
        """Wegpunkte eines Spielers: (Zeit, Ort). Die beiden Briten kommen mit dem Ball von Westen; dann laeuft jeder zu 'seinem' Abstoss und sonst locker zum Ball hin."""
        heim = [(-30.5, -2.0), (-28.0, -7.5), (-22.0, -1.0), (-21.0, -7.0), (-25.5, 0.5)][j]; S = []
        if j == 0: S += [(1183.3, (-36.4, -3.0)), (1189.8, (-29.2, -3.6))]
        elif j == 1: S += [(1183.3, (-36.0, -4.3)), (1189.8, (-28.9, -5.0)), (1190.8, (-28.2, -6.6))]
        else: S += [(1183.3, heim), (1190.4, heim)]
        for i, (t, p) in enumerate(self.KICK[1:], 1):
            if self.WER[i] == j: S.append((t - 0.08, (p[0] + (0.35 if p[0] < -25 else -0.35), p[1] + 0.1)))
            else: S.append((t, (heim[0] + 0.30 * (p[0] - heim[0]), heim[1] + 0.30 * (p[1] - heim[1]))))
        return S
    def spieler(self, j, ta):
        c = self._zc.get(("sp", j))
        if c is None:
            S = self._spur(j); T = np.arange(1183.0, 1198.0, 0.05); X = np.interp(T, [s[0] for s in S], [s[1][0] for s in S]); Y = np.interp(T, [s[0] for s in S], [s[1][1] for s in S]); kern = np.hanning(17); kern /= kern.sum()
            X = np.convolve(np.pad(X, 8, mode="edge"), kern, "valid"); Y = np.convolve(np.pad(Y, 8, mode="edge"), kern, "valid"); L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]); c = self._zc[("sp", j)] = (T, X, Y, L)
        T, X, Y, L = c; q = np.array((np.interp(ta, T, X), np.interp(ta, T, Y))); w = float(np.interp(ta, T, L)); v = np.array((np.interp(ta + 0.25, T, X), np.interp(ta + 0.25, T, Y))) - np.array((np.interp(ta - 0.25, T, X), np.interp(ta - 0.25, T, Y)))
        if np.linalg.norm(v) > 0.22: ziel = q + v
        else: B, _ = self.ball(ta); ziel = B
        return q, w, ziel

    # ---- Kamera
    def kam(self, k, ta):
        a, b = GRENZEN[k], GRENZEN[k + 1]; u = (ta - (a - UEB)) / ((b + UEB) - (a - UEB)); u = min(1.0, max(0.0, u)); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5                 # weich an den Enden, kaum Spitzentempo
        G = self.G; uc = float(G.uc(CV))
        K = {0: ((22.0, 0.0, 1.0, 80.0, 141.0, 6.0, 40.0), (24.0, 0.0, 1.0, 75.0, 138.5, 5.6, 40.0)),
             1: ((uc - CU - 2.4, 0.0, 0.75, 13.5, 66.0, 2.6, 34.0), (uc - CU - 2.9, 0.0, 0.80, 12.2, 64.0, 3.0, 34.0)),
             2: ((-8.5, -6.5, 1.0, 18.0, 1.0, 10.0, 34.0), (-10.6, -3.4, 1.0, 17.0, -4.0, 9.6, 34.0)),
             3: ((-2.2, 13.4, 0.8, 23.0, -20.0, 10.0, 30.0), (-1.2, 13.7, 0.8, 21.5, -17.0, 9.6, 30.0)),
             4: ((4.75, 11.4, 1.10, 9.6, -20.0, 5.6, 27.0), (4.75, 11.4, 1.12, 8.2, -15.0, 5.2, 27.0)),
             5: ((BX + 0.4, BY, 1.10, 8.6, 6.0, 6.0, 30.0), (BX + 0.4, BY, 1.14, 7.6, 11.0, 5.6, 30.0)),
             6: ((-5.5, -9.6, 1.05, 12.5, -32.0, 8.6, 30.0), (-5.5, -9.8, 1.08, 11.0, -27.0, 8.0, 30.0)),
             7: ((-21.0, -20.6, 1.0, 14.6, -38.0, 8.6, 30.0), (-21.2, -20.4, 1.0, 14.0, -36.0, 8.2, 30.0)),
             8: ((FX - 0.25, FY - 0.15, 1.0, 7.4, -54.0, 6.0, 30.0), (FX - 0.25, FY - 0.15, 1.02, 6.7, -48.0, 5.6, 30.0)),
             9: ((-26.5, -4.0, 0.9, 14.5, -72.0, 9.0, 34.0), (-22.0, -3.5, 0.9, 29.0, -64.0, 13.0, 34.0))}[k]
        if k == 9: u = sm(1191.6, 1197.4, ta)                                                 # lange nah am Ball, erst zum Schlusssatz ruhig zurueck und hinauf
        p = [x + (y - x) * u for x, y in zip(*K)]; t = self.W(p[0], p[1], p[2]); return drei.Cam(t, p[3], p[4], p[5], p[6])
    SCH = {0: (20.0, 0.0, 300.0), 1: (80.0, 0.0, 60.0), 2: (-9.0, -2.0, 48.0), 3: (-2.0, 12.0, 45.0), 4: (4.5, 11.0, 26.0), 5: (BX, BY, 22.0), 6: (-5.5, -9.0, 34.0), 7: (-21.0, -20.0, 30.0), 8: (FX, FY, 22.0), 9: (-14.0, -3.0, 95.0), 11: (-92.0, 6.0, 40.0), 41: (4.5, 11.0, 26.0), 51: (BX, BY, 22.0)}

    # ---- ein Durchgang: Welt zeichnen -> Bild (ohne Schrift)
    def licht(self):
        self.R.env = dict(sunDir=SONNE, sunCol=(1.50, 1.14, 0.82), skyCol=(0.54, 0.64, 0.86), gndCol=(0.47, 0.48, 0.53), fogCol=(0.88, 0.89, 0.93), zenith=(0.26, 0.46, 0.86), stars=0.0, wolken=0.0); self.R.lights = []
    def welt(self, k, ta, cam, schrift=False):
        R = self.R; G = self.G; self.licht(); ks = k if k < 10 else k // 10; g, P = self.akt(k, ta); fest = [G.m_band, G.m_feld, G.m_ausbau, G.m_feld2]; dyn = self._mesh("akt%d" % k, g) if len(g.p) else None
        if ks >= 3: fest += [self.m_grab]
        if ks >= 4: fest += [self.m_volk]
        if ks >= 6: fest += [self.m_foto]
        if ks >= 9: fest += [self.m_platz]
        du, dv, rad = self.SCH[k]; c = self.W(du, dv); R.sonne(fest + ([dyn] if dyn is not None else []), center=c, radius=rad, soft=0.5 if rad > 100 else 0.16)
        R.shadow(None); R.begin(cam, fog=0.9 / max(cam.dist * 9.0, 300.0)); e = np.array(cam.eye, float); D = 0.8 * cam.far; p = e + np.array(SONNE) * D
        for rad_, al, em in [(900.0 * 0.945 ** q, 0.011 + 0.0011 * q, 1.0 + 0.02 * q) for q in range(44)] + [(70.0, 1.0, 3.4)]:
            R.draw(G.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad_ * D / 6000.0), alpha=al, emis=em, lit=0.0, depth_write=False)
        R.draw(G.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum)
        for m in fest: R.draw(m)
        if dyn is not None: R.draw(dyn)
        if schrift: R.draw(self.m_schrift)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
        if a > 0.01: R.line(G.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
        for i, (u, v) in enumerate(self._rauchorte):                                           # duenner Rauch aus drei Unterstaenden hinter der deutschen Linie, steigt fast senkrecht (windstill, Frost)
            z0 = float(G.z(u, v)) if ("r", i) not in self._zc else self._zc[("r", i)]; self._zc[("r", i)] = z0
            for j in range(9):
                q = (ta * 0.055 + j / 9.0 + 0.37 * i) % 1.0; R.draw(self.m_hauch, I.place(self.x0 + u + 1.6 * q * q + 0.25 * math.sin(ta * 0.3 + j * 2.1) * q, self.y0 + v + 0.5 * q, z0 + 0.4 + 11.0 * q, 0.0, 0.30 + 1.5 * q), alpha=0.20 * min(1.0, q * 7) * (1 - q) ** 1.2, lit=0.0, emis=0.82, depth_write=False)
        if ks in (4, 5, 6, 8) and k < 10:                                                      # Atem in der Kaelte bei den Sprechenden
            for i, key in enumerate(("wil", "dt", "bf", "lt", "tausch", "friseur")):
                if key not in P: continue
                x, y, z = P[key]; q = (ta * 0.33 + 0.41 * i) % 1.0
                if q < 0.6: q /= 0.6; R.draw(self.m_hauch, I.place(x + 0.05 * math.sin(i * 2.0), y - 0.12 - 0.16 * q, z - 0.30 + 0.10 * q, 0.0, 0.04 + 0.11 * q), alpha=0.16 * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
        return P
    def durchgang(self, k, ta):
        cam = self.kam(k, ta); P = self.welt(k, ta, cam); im = self.R.end(None, bloom=0.42, thr=1.0, vig=0.30, fade=1.0); return im, cam, P
    def lupenbild(self, k, ta, cam, schrift=False):
        self.welt(k, ta, cam, schrift); li = Image.fromarray(self.R.end(None, bloom=0.30, thr=1.0, vig=0.0, fade=1.0)); w, h = li.size; return li.crop(((w - h) // 2, 0, (w + h) // 2, h))

    # ---- Bild
    def frame(self, t):
        ta = t + A0; k = max(0, min(9, int(np.searchsorted(GRENZEN, ta, side="right")) - 1)); lup = None
        # Lupenbilder zuerst (eigener Durchgang)
        if k == 1 and 1106.9 < ta < 1111.45:
            v = CV + 6.0; ub = float(self.G.ub(v)); p = (self.x0 + ub + 1.6, self.y0 + v, self.z(ub + 2.6, v) + 1.25); lup = (self.lupenbild(11, ta, drei.Cam(p, 8.5, 258.0, 5.0, 28.0)), None, "THE BRITISH LINE", "190 M ACROSS THE FIELD", auf(ta, 1107.0, 1111.4, 0.5), drei.TEXT)
        if k == 4 and 1127.2 < ta < 1131.7:
            lup = (self.lupenbild(41, ta, drei.Cam(self.kreuzpunkt, 2.3, -6.0, 3.0, 24.0), True), self.kreuzpunkt, "“FÜR VATERLAND UND FREIHEIT”", "FOR FATHERLAND AND FREEDOM", auf(ta, 1127.3, 1131.6, 0.5), drei.AMBER)
        im, cam, P = None, None, {}
        if k == 5 and 1156.2 < ta < 1163.05:
            _, P5 = self.akt(51, ta) if False else (None, None); kp = self.W(BX + 0.80 * 0.55, BY, 1.20); zu = sm(1159.9, 1160.6, ta)
            lc = drei.Cam((kp[0], kp[1], kp[2] - 0.10 * zu), 2.7, 8.0, 4.0, 24.0); lup = (self.lupenbild(51, ta, lc), kp, "WIRE CUTTERS" if ta < 1160.2 else "TWO BUTTONS EACH", "TWO BUTTONS OFF THE LIEUTENANT'S COAT" if ta < 1160.2 else "A SWAP", auf(ta, 1156.3, 1163.0, 0.5), drei.AMBER)
        im, cam, P = self.durchgang(k, ta)
        # weiche Ueberblendung zur Nachbareinstellung
        for j, gr in ((k - 1, GRENZEN[k]), (k + 1, GRENZEN[k + 1])):
            if 0 <= j <= 9 and abs(ta - gr) < UEB:
                w = ease((ta - (gr - UEB)) / (2 * UEB)); w = (1 - w) if j > k else w                 # w = Anteil DIESER Einstellung
                im2, _, _ = self.durchgang(j, ta); im = (im.astype(np.float32) * w + im2.astype(np.float32) * (1 - w) + 0.5).astype(np.uint8); break
        else: w = 1.0
        o = Overlay(cam); self.schrift(o, ta, k, cam, P, w, lup)
        if k == 6: a = auf(ta, 1163.7, 1168.7, 0.5) * w; KG.lupe(o, self.gh, (1560, 320), 190, col=drei.RED, titel="GHELUVELT · LATE OCTOBER", unter="A GREY CAP IN THE FOG", seite="l", ein=a) if a > 0.004 else None
        im = lageplan.nah(im, "st_yvon", auf(ta, 1102.0, 1106.5, 0.5), ta, "ro", "25 DEC 1914")      # die gemeinsame Nahkarte oben rechts, solange die Totale steht (danach braucht die Lupe den Platz)
        if o.used:
            b = Image.fromarray(im).convert("RGBA"); ov = o.im if o.im.size == b.size else o.im.resize(b.size, Image.LANCZOS); b.alpha_composite(ov); im = np.asarray(b.convert("RGB"))
        f = ramp(ta, A0 + 0.05, A0 + 0.75) * (1 - ramp(ta, A0 + DUR - 0.55, A0 + DUR - 0.05))
        if f < 0.999: im = (im.astype(np.float32) * f + 0.5).astype(np.uint8)
        return im

    def schrift(self, o, ta, k, cam, P, w, lup):
        if lup is not None and lup[4] > 0.004:
            an = cam.px(lup[1]) if lup[1] is not None else None; kw = dict(anker=(an[0], an[1])) if an is not None else {}
            KG.lupe(o, lup[0], (1540, 330), 215, titel=lup[2], unter=lup[3], seite="l", ein=lup[4] * w, col=lup[5], **kw)
        KG.tafel(o, "ST. YVON · 25 DECEMBER 1914", "NO MAN'S LAND · CHRISTMAS MORNING", auf(ta, 1102.4, 1109.6, 0.5))
        KG.tafel(o, "THE DEAD OF 19 DECEMBER", "LYING BETWEEN THE LINES SINCE THE ATTACK", auf(ta, 1112.3, 1123.2, 0.5))
        if k == 2 and "trage1" in P:
            KG.schild(o, P["trage1"], "SOMERSET LIGHT INFANTRY", auf(ta, 1115.8, 1119.3, 0.4) * w, dx=-250, dy=-90, size=26, sub="HAMPSHIRE REGIMENT"); KG.schild(o, P["trage0"], "SAXONS", auf(ta, 1117.3, 1119.3, 0.4) * w, dx=60, dy=-80, size=26)
        if k == 4 and "wil" in P:
            KG.schild(o, P["wil"], "HENRY WILLIAMSON", auf(ta, 1124.1, 1131.2, 0.4) * w, dx=-330, dy=-70, size=28, sub="LONDON RIFLE BRIGADE · AGE 19")
            blase.zeichne(o, cam, P["wil"], "p_gott_brit", auf(ta, 1134.2, 1139.8, 0.4) * w, seite="l", gross=1.5); blase.zeichne(o, cam, P["dt"], "p_gott_dt", auf(ta, 1140.5, 1143.5, 0.4) * w, seite="r", gross=1.5)
            blase.zeichne(o, cam, P["dt"], "p_tanne", auf(ta, 1145.0, 1149.2, 0.4) * w, seite="r", gross=1.5)
        KG.tafel(o, "TOLD MANY YEARS LATER", "HENRY WILLIAMSON'S RECOLLECTION", auf(ta, 1132.1, 1149.3, 0.5))
        if k == 5 and "bf" in P: KG.schild(o, P["bf"], "BRUCE BAIRNSFATHER", auf(ta, 1150.5, 1155.9, 0.4) * w, dx=-360, dy=-60, size=28, sub="ROYAL WARWICKSHIRE REGIMENT"); KG.schild(o, P["lt"], "GERMAN LIEUTENANT", auf(ta, 1157.0, 1162.6, 0.4) * w * 0.0, dx=80, dy=-60, size=24)
        if k == 6 and "tausch" in P: KG.schild(o, P["tausch"], "CAPS SWAPPED", auf(ta, 1170.2, 1172.6, 0.4) * w, dx=-230, dy=-70, size=26)
        if k == 8 and "friseur" in P: KG.schild(o, P["friseur"], "MACHINE-GUNNER", auf(ta, 1177.0, 1183.0, 0.4) * w, dx=-320, dy=-50, size=26, sub="A BARBER BEFORE THE WAR")
        KG.tafel(o, "KURT ZEHMISCH · DIARY", "134TH SAXON INFANTRY · 25 DECEMBER 1914", auf(ta, 1183.9, 1195.6, 0.5))


if __name__ == "__main__":
    drei.run(Szene())
