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


# ---------------------------------------------------------------------------------------------- Nahkarte Flandern (Runde 9, Wunsch des Nutzers: „nicht die
# Deutschlandkarte, sondern die nahe von 6:08“): Ausschnitt Ypern–Lille mit Frontlinie, Strassen (gerade Verbindungen, Sinnbild wie in h_lage), Wenzls Weg Lille ->
# Gheluvelt -> Messines. ANNAHME: Frontverlauf grob (Stand November 1914), nur zur Orientierung.
NL0, NL1, NB0, NB1 = 2.62, 3.38, 50.545, 50.90
N_ORTE = dict(lille=("LILLE", (3.06, 50.63)), gheluvelt=("GHELUVELT", (2.994, 50.834)), messines=("MESSINES", (2.895, 50.765)), ypern=("YPRES", (2.885, 50.851)), menin=("MENIN", (3.121, 50.796)),
              armentieres=("ARMENTIÈRES", (2.88, 50.688)), comines=("COMINES", (3.01, 50.765)), wytschaete=("WYTSCHAETE", (2.883, 50.787)))
N_FOLGE = ["lille", "gheluvelt", "messines"]
N_EXTRA = dict(st_yvon=("ST. YVON", (2.9045, 50.7436), "messines"), ploegsteert=("PLOEGSTEERT WOOD", (2.913, 50.7345), "messines"))   # Orte ohne eigenen Punkt im Grund: Wenzls Weg bis zum Bezugsort, dann nur der Ortspunkt (eine Karte fuer den ganzen Film)
N_FRONT = [(2.93, 50.905), (2.985, 50.87), (3.005, 50.838), (2.975, 50.81), (2.925, 50.79), (2.905, 50.765), (2.90, 50.735), (2.905, 50.70), (2.89, 50.665), (2.85, 50.62), (2.82, 50.585), (2.80, 50.54)]
N_STR = [["ypern", "gheluvelt", "menin"], ["ypern", "wytschaete", "messines", "armentieres", "lille"], ["lille", "comines"], ["lille", "menin"], ["comines", "messines"], ["comines", "gheluvelt"]]
_nbasis = {}
def _nxy(lon, lat, k): return ((lon - NL0) / (NL1 - NL0) * BW * k, (NB1 - lat) / (NB1 - NB0) * BH * k)
def _ngrund(k):
    if k not in _nbasis:
        d = json.load(open(os.path.join(drei.ROOT, "data", "europa-1914.json"))); q = 2; kq = k * q; im = Image.new("RGBA", (int(BW * kq), int(BH * kq)), (74, 78, 74, 240)); dr = ImageDraw.Draw(im)
        for name, ringe in d["laender"].items():                                                # Grenze Frankreich/Belgien als helle Linie
            for ring in ringe:
                if any(NL0 < lo < NL1 and NB0 < la < NB1 for lo, la in ring): dr.line([_nxy(lo, la, kq) for lo, la in ring], fill=(150, 152, 140, 150), width=max(1, int(kq * 0.9)))
        for S in N_STR: dr.line([_nxy(*N_ORTE[n][1], kq) for n in S], fill=(128, 130, 120, 255), width=max(1, int(kq * 1.3)), joint="curve")
        F = [_nxy(lo, la, kq) for lo, la in N_FRONT]; dr.line(F, fill=(226, 74, 60, 90), width=max(2, int(kq * 7.0)), joint="curve"); dr.line(F, fill=(226, 74, 60, 255), width=max(2, int(kq * 2.6)), joint="curve")
        f = drei.font("Inter-Bold.otf", 10.5 * kq / drei.QS); f3 = drei.font("Inter-Bold.otf", 10 * kq / drei.QS)
        for n, (nm, (lo, la)) in N_ORTE.items():
            if n in ("comines", "wytschaete"): continue
            x, y = _nxy(lo, la, kq); r = 3.2 * kq; dr.ellipse((x - r, y - r, x + r, y + r), fill=(206, 206, 196, 255), outline=(20, 22, 26, 255))
            dr.text((x + 7 * kq, y) if n not in ("armentieres", "ypern") else (x - 7 * kq, y), nm, font=f, fill=(222, 222, 212, 235), anchor="lm" if n not in ("armentieres", "ypern") else "rm")
        x, y = _nxy(2.80, 50.62, kq); dr.text((x, y), "FRANCE", font=f3, fill=(214, 214, 204, 150), anchor="mm"); x, y = _nxy(3.22, 50.875, kq); dr.text((x, y), "BELGIUM", font=f3, fill=(214, 214, 204, 150), anchor="mm")
        x, y = _nxy(2.76, 50.80, kq); dr.text((x, y), "FRONT", font=f3, fill=(236, 110, 96, 230), anchor="mm")
        _nbasis[k] = im.resize((int(BW * k), int(BH * k)), Image.LANCZOS)
    return _nbasis[k]
def nah(im, ort, a=1.0, t=0.0, ecke="ro", unter=None):
    """Nahkarte Flandern in der Bildecke: ort = lille | gheluvelt | messines (Wenzls Ort, Bernstein, pulsiert), sein Weg von Lille her; sonst wie drauf()."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = _ngrund(k).copy(); dr = ImageDraw.Draw(g); A = (232, 176, 72, 255); ziel = N_EXTRA[ort][2] if ort in N_EXTRA else ort; P = [_nxy(*N_ORTE[n][1], k) for n in N_FOLGE[:N_FOLGE.index(ziel) + 1]]
    if len(P) > 1: dr.line(P, fill=(232, 176, 72, 200), width=max(2, int(2.0 * k)), joint="curve")
    if ort in N_EXTRA: P.append(_nxy(*N_EXTRA[ort][1], k))                                              # Nebenort: Weg endet bei Wenzls Ort, der Punkt zeigt den Schauplatz
    x, y = P[-1]; r = (5.5 + 1.2 * math.sin(t * 2.4)) * k; dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), outline=(232, 176, 72, 150), width=max(1, int(1.4 * k))); dr.ellipse((x - r, y - r, x + r, y + r), fill=A, outline=(20, 22, 26, 255))
    f2 = drei.font("Inter-Bold.otf", 13 * k / drei.QS); name = (N_EXTRA[ort] if ort in N_EXTRA else N_ORTE[ort])[0]
    dr.rectangle((0, g.size[1] - 34 * k, g.size[0], g.size[1]), fill=(20, 22, 26, 240)); dr.text((12 * k, g.size[1] - 17 * k), name, font=f2, fill=A, anchor="lm")
    if unter: dr.text((12 * k + dr.textlength(name + "   ", font=f2), g.size[1] - 17 * k), "·   " + unter, font=f2, fill=(210, 210, 200, 255), anchor="lm")
    dr.rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
    m = int(36 * k); x0 = W - g.size[0] - m if ecke[0] == "r" else m; y0 = m if ecke[1] == "o" else H - g.size[1] - m
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (x0, y0)); return np.asarray(b.convert("RGB"))
