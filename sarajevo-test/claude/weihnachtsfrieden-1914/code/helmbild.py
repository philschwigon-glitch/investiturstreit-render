"""Bildtafel "keine Helme": links die Pickelhaube (rot durchgestrichen), rechts die Wachstuchmuetze mit grauem Ueberzug, die das Regiment stattdessen bekam.
Rueckmeldung des Nutzers: Der Hinweis soll als BILD zu sehen sein, waehrend die Kamera zum Koenig faehrt.
ANNAHME: Form der Muetze vereinfacht (niedriger runder Kopf, kleiner Schirm, grauer Ueberzug); belegt ist nur "Wachstuchmuetzen mit grauem Ueberzug statt Helmen"."""
import numpy as np
from PIL import Image, ImageDraw
import drei

_B = {}
def _tafel(k):
    if k in _B: return _B[k]
    q = 3; W, H = int(430 * k), int(236 * k); im = Image.new("RGBA", (W * q, H * q), (20, 22, 26, 236)); d = ImageDraw.Draw(im); s = k * q
    A = (232, 176, 72, 255); hell = (214, 214, 204, 255); P = lambda pts, ox, oy: [(ox + x * s, oy + y * s) for x, y in pts]
    # Pickelhaube (Seitenansicht, Blick nach links)
    ox, oy = 108 * s, 128 * s; led = (34, 34, 38, 255); mess = (196, 158, 72, 255)
    d.pieslice((ox - 50 * s, oy - 52 * s, ox + 50 * s, oy + 52 * s), 180, 360, fill=led, outline=(90, 90, 96, 255), width=int(1.5 * s))
    d.polygon(P([(-50, 0), (-74, 12), (-70, 17), (-46, 8)], ox, oy), fill=led, outline=(90, 90, 96, 255)); d.polygon(P([(50, 0), (66, 20), (60, 23), (44, 6)], ox, oy), fill=led, outline=(90, 90, 96, 255))
    d.rectangle((ox - 50 * s, oy - 3 * s, ox + 50 * s, oy + 4 * s), fill=mess); d.polygon(P([(-7, -50), (7, -50), (2, -86), (-2, -86)], ox, oy), fill=mess); d.ellipse((ox - 11 * s, oy - 56 * s, ox + 11 * s, oy - 46 * s), fill=mess)
    d.polygon(P([(-40, -30), (-28, -40), (-18, -28), (-28, -12)], ox, oy), fill=mess)
    d.line(P([(-80, -92), (80, 30)], ox, oy), fill=(214, 60, 48, 255), width=int(7 * s)); d.line(P([(80, -92), (-80, 30)], ox, oy), fill=(214, 60, 48, 255), width=int(7 * s))
    # Pfeil
    d.line(P([(196, 118), (232, 118)], 0, 0), fill=hell, width=int(4 * s)); d.polygon(P([(232, 108), (248, 118), (232, 128)], 0, 0), fill=hell)
    # Wachstuchmuetze mit grauem Ueberzug
    ox, oy = 330 * s, 128 * s; gr = (128, 132, 122, 255); gr2 = (104, 108, 100, 255)
    d.polygon(P([(-44, 0), (-40, -44), (40, -44), (44, 0)], ox, oy), fill=gr, outline=(170, 172, 162, 255)); d.ellipse((ox - 41 * s, oy - 52 * s, ox + 41 * s, oy - 36 * s), fill=(146, 150, 140, 255), outline=(170, 172, 162, 255))
    d.rectangle((ox - 44 * s, oy - 6 * s, ox + 44 * s, oy + 3 * s), fill=gr2); d.polygon(P([(-44, 0), (-66, 10), (-62, 15), (-40, 6)], ox, oy), fill=(30, 30, 34, 255), outline=(90, 90, 96, 255))
    f = drei.font("Inter-Bold.otf", 19 * s / drei.QS); f2 = drei.font("Inter-Bold.otf", 14 * s / drei.QS)
    d.text((W * q / 2, 24 * s), "CAPS INSTEAD OF HELMETS", font=f, fill=A, anchor="mm")
    d.text((108 * s, 178 * s), "SPIKED HELMET", font=f2, fill=hell, anchor="mm"); d.text((108 * s, 196 * s), "NONE LEFT", font=f2, fill=(214, 90, 78, 255), anchor="mm")
    d.text((330 * s, 178 * s), "OILCLOTH CAP", font=f2, fill=hell, anchor="mm"); d.text((330 * s, 196 * s), "GRAY COVER", font=f2, fill=A, anchor="mm")
    d.rectangle((0, 0, W * q - 1, H * q - 1), outline=(150, 152, 140, 255), width=int(1.2 * s))
    _B[k] = im.resize((W, H), Image.LANCZOS); return _B[k]

def drauf(im, a=1.0, ueber=None):
    """im = fertiges Bild (H, W, 3); Tafel links unten ueber der Schriftzeile; a = Deckkraft; ueber = kleine Zeile ueber der Tafel (Rueckblende, z. B. "EARLIER · MUNICH, 8 OCTOBER")."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = _tafel(k * 1.4).copy()
    if ueber:
        hh = int(34 * k); g2 = Image.new("RGBA", (g.size[0], g.size[1] + hh), (0, 0, 0, 0)); g2.paste(g, (0, hh)); d = ImageDraw.Draw(g2); d.rectangle((0, 0, g.size[0] - 1, hh), fill=(20, 22, 26, 236), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
        d.text((14 * k, hh / 2), ueber, font=drei.font("Inter-Bold.otf", 14 * k / drei.QS), fill=(210, 210, 200, 255), anchor="lm"); g = g2
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (int(36 * k), H - g.size[1] - int(36 * k))); return np.asarray(b.convert("RGB"))
