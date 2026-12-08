"""Kleine Einschubkarte (2D, auf der Schriftebene): Landflaechen aus Natural Earth 1:110 Mio. (gemeinfrei, data/erde-land.json),
Rechteckprojektion. Fuer Herkunftsboegen, Rom-Linie, Weg aus Aegypten. Grob – nur zur Orientierung, im Bild klein."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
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
