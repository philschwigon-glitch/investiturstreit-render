"""Kleine Einschubkarte (2D, auf der Schriftebene): Landflaechen aus Natural Earth 1:110 Mio. (gemeinfrei, data/erde-land.json),
Rechteckprojektion. Fuer Herkunftsboegen, Rom-Linie, Weg aus Aegypten. Grob – nur zur Orientierung, im Bild klein."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageChops
from drei import *

ORTE = dict(jerusalem=(35.235, 31.778), rom=(12.485, 41.893), alexandria=(29.92, 31.20), antiochia=(36.16, 36.20), memphis=(31.25, 29.85), sinai=(33.6, 29.3))
_cache = {}


class Karte:
    def __init__(self, box, lon0, lon1, lat0, lat1):
        """box = (x0, y0, x1, y1) in logischen Pixeln; Kartenausschnitt in Grad."""
        self.box = box; self.g = (lon0, lon1, lat0, lat1); x0, y0, x1, y1 = box; w, h = int((x1 - x0) * QS), int((y1 - y0) * QS)
        key = (box, self.g, QS)
        if key not in _cache:
            im = Image.new("RGBA", (w, h), (9, 14, 26, 255)); d = ImageDraw.Draw(im)
            for poly in json.load(open(os.path.join(ROOT, "data", "erde-land.json"))):
                for ring in poly[:1]:
                    P = [self._p(lo, la, False) for lo, la in ring]
                    xs = [p[0] for p in P]; ys = [p[1] for p in P]
                    if max(xs) < 0 or min(xs) > w or max(ys) < 0 or min(ys) > h: continue
                    d.polygon(P, fill=(34, 46, 68, 255), outline=(70, 88, 120, 255))
            _cache[key] = im
        self.land = _cache[key]

    def _p(self, lon, lat, logisch=True):
        lon0, lon1, lat0, lat1 = self.g; x0, y0, x1, y1 = self.box
        u = (lon - lon0) / (lon1 - lon0); v = (lat1 - lat) / (lat1 - lat0)
        if logisch: return (x0 + u * (x1 - x0), y0 + v * (y1 - y0))
        return (u * (x1 - x0) * QS, v * (y1 - y0) * QS)

    def zeichne(self, o, a):
        if a <= 0.004: return
        x0, y0, x1, y1 = self.box
        lay = o._layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle(((x0 - 6) * QS, (y0 - 6) * QS, (x1 + 6) * QS, (y1 + 6) * QS), 10 * QS, fill=(6, 10, 18, int(235 * a)), outline=(120, 140, 175, int(255 * a)), width=max(1, 2 * QS))
        im = self.land.copy(); im.putalpha(int(255 * a)); lay.alpha_composite(im, (int(x0 * QS), int(y0 * QS))); o.im.alpha_composite(lay); o.used = True

    def punkt(self, o, ort, a, col=AMBER, r=6.0, name=None, dx=12, dy=-10, size=18):
        p = self._p(*ORTE[ort]) if isinstance(ort, str) else self._p(*ort); o.dot(p, r, col, a, outline=(4, 7, 14))
        if name: o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", size, TEXT, a, "l" if dx >= 0 else "r", 1.5)
        return p

    def bogen(self, o, a_ort, b_ort, u, a, col=AMBER, hub=0.18, breite=3.0, punkte=False):
        """Bogen von a nach b, gezeichnet bis zum Anteil u (0..1)."""
        if a <= 0.004 or u <= 0: return
        A = np.array(self._p(*(ORTE[a_ort] if isinstance(a_ort, str) else a_ort))); B = np.array(self._p(*(ORTE[b_ort] if isinstance(b_ort, str) else b_ort)))
        M = (A + B) / 2 + np.array([0, -hub * np.linalg.norm(B - A)]); n = 40; k = max(2, int(n * min(u, 1.0)) + 1)
        P = [tuple((1 - s) ** 2 * A + 2 * s * (1 - s) * M + s * s * B) for s in np.linspace(0, min(u, 1.0), k)]
        if punkte:
            for q in P[::3]: o.dot(q, breite * 0.8, col, a)
        else: o.line(P, col, breite, a)
        o.dot(P[-1], breite * 1.6, col, a)


class Vollkarte:
    """Karte ueber das ganze Bild mit freiem Ausschnitt (Zoom), fuer den Uebergang Modell -> Karte (Rueckmeldung 29 M6).
    Land hell, Meer dunkel. Alles in EINER Ebene mit einer Deckkraft (keine halbtransparente Platte ohne Inhalt, Rueckmeldung 30 K1)."""
    MEER, LAND, RAND = (10, 16, 30), (58, 68, 88), (112, 128, 158)
    TOTES_MEER = [(35.5, 31.76), (35.57, 31.6), (35.58, 31.35), (35.48, 31.08), (35.4, 31.1), (35.38, 31.35), (35.42, 31.6), (35.47, 31.76)]
    GALILAEA = [(35.55, 32.88), (35.63, 32.82), (35.64, 32.74), (35.58, 32.7), (35.53, 32.76), (35.52, 32.84)]
    # Provinz Iudaea ab 6 n. Chr. (Judaea, Samaria, Idumaea), grob: Kueste von Dor bis vor Gaza, im Osten Jordan und Totes Meer
    IUDAEA = [(34.5, 32.62), (35.3, 32.52), (35.56, 32.4), (35.56, 31.76), (35.5, 31.6), (35.45, 31.35), (35.42, 31.1), (35.0, 31.02), (34.3, 31.3), (34.0, 31.6), (34.2, 32.2)]   # nach Westen bis ins Meer: die Kuestenlinie der Karte begrenzt die Flaeche

    def __init__(self):
        self.polys = [np.array(p[0], float) for p in json.load(open(os.path.join(ROOT, "data", "erde-land.json")))]
        self.box = [(p[:, 0].min(), p[:, 0].max(), p[:, 1].min(), p[:, 1].max()) for p in self.polys]

    def setze(self, lon, lat, breite):
        h = breite * 9.0 / 16.0 * 0.84; self.g = (lon - breite / 2, lon + breite / 2, lat - h / 2, lat + h / 2); self.ppg = 1920.0 / breite

    def _p(self, lon, lat):
        lon0, lon1, lat0, lat1 = self.g; return ((lon - lon0) / (lon1 - lon0) * 1920.0, (lat1 - lat) / (lat1 - lat0) * 1080.0)

    def zeichne(self, o, a, provinz=0.0, rot=(214, 58, 46)):
        if a <= 0.004: return
        lon0, lon1, lat0, lat1 = self.g; im = Image.new("RGBA", o.im.size, self.MEER + (255,)); d = ImageDraw.Draw(im); mk = Image.new("L", o.im.size, 0); dm = ImageDraw.Draw(mk); q = lambda P: [(x * QS, y * QS) for x, y in (self._p(lo, la) for lo, la in P)]
        for p, b in zip(self.polys, self.box):
            if b[1] < lon0 or b[0] > lon1 or b[3] < lat0 or b[2] > lat1: continue
            qp = q(p); d.polygon(qp, fill=self.LAND + (255,), outline=self.RAND + (255,)); dm.polygon(qp, fill=255)
        if self.ppg > 60:
            for see in (self.TOTES_MEER, self.GALILAEA): d.polygon(q(see), fill=self.MEER + (255,), outline=self.RAND + (255,)); dm.polygon(q(see), fill=0)
            d.line(q([(35.58, 32.7), (35.56, 32.3), (35.54, 32.0), (35.5, 31.76)]), fill=self.RAND + (255,), width=max(1, int(1.5 * QS)))
        if provinz > 0.004:
            lay = Image.new("RGBA", o.im.size, (0, 0, 0, 0)); ImageDraw.Draw(lay).polygon(q(self.IUDAEA), fill=rot + (int(175 * provinz),)); lay.putalpha(ImageChops.multiply(lay.getchannel("A"), mk)); im.alpha_composite(lay)
        if a < 0.996: im.putalpha(int(255 * a))
        o.im.alpha_composite(im); o.used = True

    def bogen(self, o, A, B, u, a, col, hub=0.16, breite=4.0):
        """Bogen von A nach B (Grad), gezeichnet bis zum Anteil u; Rueckgabe: Funktion s -> Bildpunkt auf dem Bogen."""
        A_, B_ = np.array(self._p(*A)), np.array(self._p(*B)); M = (A_ + B_) / 2 + np.array([0, -hub * np.linalg.norm(B_ - A_)]); f = lambda s: tuple((1 - s) ** 2 * A_ + 2 * s * (1 - s) * M + s * s * B_)
        if a > 0.004 and u > 0:
            P = [f(s) for s in np.linspace(0, min(u, 1.0), max(2, int(48 * min(u, 1.0)) + 1))]; o.line(P, col, breite, a); o.dot(P[-1], breite * 1.5, col, a)
        return f
