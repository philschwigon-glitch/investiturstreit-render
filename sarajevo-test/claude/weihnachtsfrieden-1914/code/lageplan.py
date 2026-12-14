"""Lageplan in der Bildecke (Rueckmeldung Video 14: „man weiss nicht, wo sie sind – das muss dem Zuschauer zu jeder Zeit klar sein“): kleine Karte Bayern–Flandern
mit Grenzen von 1914 (data/europa-1914.json), Wenzls bisheriger Weg in Bernstein, sein Ort als Punkt mit Namen. Wird auf das FERTIGE Bild gelegt (drauf), nie waehrend
einer bildfuellenden Karte. ANNAHME: Weg als gerade Verbindungen der Stationen (Sinnbild, kein Streckenverlauf)."""
import os, json, math
import numpy as np
from PIL import Image, ImageDraw
import drei
ORTE = dict(schwandorf=("SCHWANDORF", (12.10, 49.33)), muenchen=("MUNICH", (11.575, 48.137)), lechfeld=("LECHFELD CAMP", (10.857, 48.188)), ruedesheim=("RHINE · RÜDESHEIM", (7.92, 49.98)), aachen=("AACHEN", (6.08, 50.78)),
            lille=("LILLE", (3.06, 50.63)), gheluvelt=("GHELUVELT", (2.99, 50.83)), messines=("MESSINES", (2.90, 50.76)))
FOLGE = ["schwandorf", "muenchen", "lechfeld", "ruedesheim", "aachen", "lille", "gheluvelt", "messines"]
L0, L1, B0, B1 = 1.6, 13.9, 46.6, 51.9; BW, BH = 400, 262                                    # Ausschnitt (Grad), Groesse bei 1920 x 1080
_basis = {}
def _xy(lon, lat, k): return ((lon - L0) / (L1 - L0) * BW * k, (B1 - lat) / (B1 - B0) * BH * k)
def _grund(k):
    if k not in _basis:
        d = json.load(open(os.path.join(drei.ROOT, "data", "europa-1914.json"))); q = 2; im = Image.new("RGBA", (int(BW * k * q), int(BH * k * q)), (34, 44, 56, 235)); dr = ImageDraw.Draw(im)
        for name, ringe in d["laender"].items():
            for ring in ringe:
                P = [_xy(lo, la, k * q) for lo, la in ring]
                if len(P) > 2 and any(0 <= x <= im.size[0] and 0 <= y <= im.size[1] for x, y in P): dr.polygon(P, fill=(104, 108, 98, 255) if name == "German Empire" else (70, 73, 72, 255), outline=(168, 170, 160, 255), width=max(1, int(k * q * 0.7)))
        for ring in d["bayern"]: dr.line([_xy(lo, la, k * q) for lo, la in ring], fill=(196, 196, 180, 255), width=max(1, int(k * q * 0.9)))
        for name, stuecke in d["fluss"].items():
            for st in stuecke: dr.line([_xy(lo, la, k * q) for lo, la in st], fill=(92, 128, 160, 255), width=max(1, int(k * q * 1.0)))
        fq = drei.font("Inter-Bold.otf", 11 * k * q / drei.QS)
        for nm, lo, la in (("GERMANY", 9.3, 50.6), ("FRANCE", 4.2, 48.6), ("BELGIUM", 4.6, 50.55), ("BAVARIA", 11.6, 49.15)): dr.text(_xy(lo, la, k * q), nm, font=fq, fill=(214, 214, 204, 200), anchor="mm")
        _basis[k] = im.resize((int(BW * k), int(BH * k)), Image.LANCZOS)
    return _basis[k]
def drauf(im, ort, a=1.0, t=0.0, ecke="ro", unter=None, bis=None):
    """im = fertiges Bild (H, W, 3); ort = Schluessel aus ORTE; a = Deckkraft 0..1; ecke = "ro" | "ru" | "lo" | "lu"; unter = zweite Zeile (z. B. Datum);
    bis = (naechster Ort, Anteil 0..1): der Punkt ist auf dem Weg dorthin."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = _grund(k).copy(); dr = ImageDraw.Draw(g); i = FOLGE.index(ort); P = [_xy(*ORTE[n][1], k) for n in FOLGE[:i + 1]]; A = (232, 176, 72, 255)
    if bis is not None: z = _xy(*ORTE[bis[0]][1], k); P.append((P[-1][0] + (z[0] - P[-1][0]) * bis[1], P[-1][1] + (z[1] - P[-1][1]) * bis[1]))
    if len(P) > 1: dr.line(P, fill=A, width=max(2, int(2.4 * k)), joint="curve")
    for p in P[:-1]: dr.ellipse((p[0] - 2.6 * k, p[1] - 2.6 * k, p[0] + 2.6 * k, p[1] + 2.6 * k), fill=A)
    x, y = P[-1]; r = (5.0 + 1.2 * math.sin(t * 2.4)) * k; dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), outline=(232, 176, 72, 150), width=max(1, int(1.4 * k))); dr.ellipse((x - r, y - r, x + r, y + r), fill=A, outline=(20, 22, 26, 255))
    f = drei.font("Inter-Bold.otf", 19 * k / drei.QS); f2 = drei.font("Inter-Bold.otf", 13 * k / drei.QS)                # drei.font rechnet SCALE selbst ein
    name = ORTE[ort][0] if bis is None else unter or ORTE[ort][0]
    # EINE Zeile "ORT · DATUM", ohne "WENZL" (Rueckmeldung: der Name ergibt dort keinen Sinn)
    dr.rectangle((0, g.size[1] - 34 * k, g.size[0], g.size[1]), fill=(20, 22, 26, 240)); dr.text((12 * k, g.size[1] - 17 * k), name, font=f2, fill=A, anchor="lm")
    if unter and bis is None: dr.text((12 * k + dr.textlength(name + "   ", font=f2), g.size[1] - 17 * k), "·   " + unter, font=f2, fill=(210, 210, 200, 255), anchor="lm")
    dr.rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
    m = int(36 * k); x0 = W - g.size[0] - m if ecke[0] == "r" else m; y0 = m if ecke[1] == "o" else H - g.size[1] - m
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (x0, y0)); return np.asarray(b.convert("RGB"))
