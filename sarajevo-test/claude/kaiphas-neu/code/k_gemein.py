"""Gemeinsames der Kaiphas-Szenen: Licht (Morgen/Nacht), die Uhr der Woche, Hilfen fuer Wege und Boegen."""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw
import drei
from drei import ramp, pulse

def licht(R, art="morgen", saz=84.0, sel=25.0):
    if art == "nacht":
        R.env = dict(sunDir=(0.55, -0.45, 0.60), sunCol=(0.34, 0.43, 0.64), skyCol=(0.065, 0.09, 0.16), gndCol=(0.02, 0.025, 0.04),
                     fogCol=(0.040, 0.058, 0.105), zenith=(0.010, 0.018, 0.045), stars=1.0)   # Vollmond (Pessach = 14. Nisan)
    else:                                         # Morgen im April: Sonne tief im Osten, warm; Schatten kuehl
        a, e = math.radians(saz), math.radians(sel)
        R.env = dict(sunDir=(math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)), sunCol=(1.20, 0.96, 0.70),
                     skyCol=(0.25, 0.31, 0.47), gndCol=(0.14, 0.13, 0.14), fogCol=(0.74, 0.68, 0.64), zenith=(0.24, 0.37, 0.62), stars=0.0)

TAGE = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
UX0, UY, UDX = 1920 - 70 - 7 * 84, 64, 84

def _mix(a, b, u): return tuple(int(round(x + (y - x) * u)) for x, y in zip(a, b))

def uhr(o, tag, alpha=1.0, zusatz=None, marke=None, spanne=None, rot=0.0):
    """rot (0..1): Klammer und Marke in Rot und etwas groesser (der Blick soll kurz nach oben gehen).
    Die Uhr der Woche: der laufende Tag in Bernstein. marke = (tag, "TEXT", alpha) beschriftet einen anderen Tag;
    spanne = (tag_a, tag_b, "TEXT", alpha, anteil) zieht eine Klammer von a nach b (anteil 0..1 = wie weit gezogen)."""
    if alpha <= 0.004: return
    x0, y = UX0, UY; HV = _mix(drei.AMBER, drei.RED, rot)
    tief = max(marke[2] if marke is not None else 0.0, spanne[3] if spanne is not None else 0.0, 1.0 if zusatz else 0.0)
    o.plate((x0 - 26, y - 22, 1920 - 44, y + 46 + 58 * tief), 0.88 * alpha)                    # Tafel waechst mit: nichts schwebt frei
    o.line([(x0, y + 28), (x0 + 7 * UDX, y + 28)], drei.TEXT_DIM, 1.2, 0.5 * alpha)
    for i, s in enumerate(TAGE):
        x = x0 + i * UDX; on = i == tag; mk = marke is not None and marke[0] == i and marke[2] > 0.5
        col = drei.AMBER if on else (drei.TEXT if mk else drei.TEXT_DIM)
        o.text((x, y - 8), s, "Inter-Bold.otf" if on or mk else "Inter-Medium.otf", 19, col, alpha, "m", 1.0, shadow=False)
        o.dot((x, y + 28), 5.5 if on else (4.5 if mk else 3.0), col, alpha)
    if zusatz: o.text((x0 + tag * UDX, y + 58), zusatz, "Inter-Medium.otf", 15, drei.AMBER, alpha, "m", 1.0)
    if spanne is not None and spanne[3] > 0.004:
        a, b, txt, al, u = spanne; xa, xb = x0 + a * UDX, x0 + a * UDX + (b - a) * UDX * u; yy = y + 28
        o.line([(xa, yy), (xb, yy)], HV, 3.0 + 2.0 * rot, al * alpha)
        if u > 0.6: o.text(((xa + x0 + b * UDX) / 2 - 20, y + 44), txt, "Inter-Bold.otf", 15 + 3 * rot, HV, al * alpha * ramp(u, 0.6, 1.0), "m", 1.5)
    if marke is not None and marke[2] > 0.004:
        xm = x0 + marke[0] * UDX; o.line([(xm, y + 34), (xm, y + 70)], HV, 2.0 + rot, alpha * marke[2]); o.dot((xm, y + 28), 6.5 + 3 * rot, HV, alpha * marke[2])
        o.text((xm, y + 76), marke[1], "Inter-Bold.otf", 17 + 4 * rot, HV, alpha * marke[2], "m", 2.0, shadow=False)

def weg(L, schritt=5.0):
    """Linienzug -> dichte Punkte (gleichmaessig) und Bogenlaenge."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], max(2, int(s[-1] / schritt)) + 1)
    return np.stack([np.interp(u, s, L[:, k]) for k in range(L.shape[1])], 1), u

def bogen(a, b, hoch, n=48):
    """Bogen von a nach b (3D), in der Mitte um `hoch` angehoben."""
    a, b = np.asarray(a, float), np.asarray(b, float); u = np.linspace(0, 1, n)[:, None]
    P = a + (b - a) * u; P[:, 2] += hoch * 4 * u[:, 0] * (1 - u[:, 0]); return P


def schild(o, p3, s, alpha=1.0, dx=70, dy=-60, size=30, fill=drei.TEXT, sub=None, subfill=None, dot=True):
    """Beschriftung an einem Weltpunkt auf dunkler Tafel (gut lesbar ueber hellem Stein). subfill: Farbe der zweiten Zeile (fett)."""
    if alpha <= 0.004: return
    q = o.cam.px(p3)
    if q is None: return
    x, y = q[0], q[1]; tx, ty = x + dx, y + dy; QS = drei.QS
    f1 = drei.font("Inter-Bold.otf", size); w1 = (sum(f1.getlength(c) for c in s) + 1.5 * QS * (len(s) - 1)) / QS; ss = size * 0.74; w2 = 0
    if sub: f2 = drei.font("Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss); w2 = (sum(f2.getlength(c) for c in sub) + 0.8 * QS * (len(sub) - 1)) / QS
    w = max(w1, w2) + 36; h = size * 1.5 + (ss * 1.45 if sub else 0) + 8; bx = tx if dx >= 0 else tx - w
    o.line([(x, y), (tx, ty)], fill, 2.0, alpha * 0.9)
    if dot: o.dot((x, y), 5.0, fill, alpha)
    o.plate((bx, ty - h / 2, bx + w, ty + h / 2), 0.9 * alpha)
    o.text((bx + 18, ty - h / 2 + size * 0.22 + 4), s, "Inter-Bold.otf", size, fill, alpha, "l", 1.5, shadow=False)
    if sub: o.text((bx + 18, ty - h / 2 + size * 1.42 + 4), sub, "Inter-Bold.otf" if subfill else "Inter-Medium.otf", ss, subfill or drei.TEXT_DIM, alpha, "l", 0.8, shadow=False)

class Karte:
    """Landkarte im Kanalstil (dunkel, helle Kuestenlinie). Kuesten von heute (Natural Earth 1:10 Mio.). bild() zeichnet einen Ausschnitt."""
    def __init__(self):
        d = json.load(open(os.path.join(drei.ROOT, "data", "karte-mittelmeer.json")))
        self.land = [np.array(r, float) for r in d["land"]]; self.seen = [np.array(r, float) for r in d["seen"]]; self.fluss = [np.array(r, float) for r in d["fluss"]]
    def bild(self, lon0, lat0, breite):
        """Mitte (lon0, lat0), Bildbreite in Laengengraden. Gibt (Bild RGB in Overlay-Aufloesung, px(lon, lat) in Bildschirm-Pixeln 1920x1080)."""
        W, H, QS = drei.W, drei.H, drei.QS; c = math.cos(math.radians(lat0)); k = W * QS / (breite * c)
        def P(A): return np.stack([(A[:, 0] - lon0) * c * k + W * QS / 2, (lat0 - A[:, 1]) * k + H * QS / 2], 1)
        im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im); kueste = (104, 122, 152)
        def sichtbar(Q): return Q[:, 0].max() > 0 and Q[:, 0].min() < W * QS and Q[:, 1].max() > 0 and Q[:, 1].min() < H * QS
        Ls = [Q for Q in (P(A) for A in self.land) if sichtbar(Q)]
        for Q in Ls: dr.polygon([tuple(q) for q in Q], fill=(34, 42, 58))
        for Q in Ls: dr.line([tuple(q) for q in Q] + [tuple(Q[0])], fill=kueste, width=max(2, int(1.6 * QS)))
        for A in self.seen: dr.polygon([tuple(q) for q in P(A)], fill=(9, 14, 25), outline=kueste)
        for A in self.fluss: dr.line([tuple(q) for q in P(A)], fill=(70, 100, 142), width=max(2, int(1.6 * QS)))
        return im, (lambda lon, lat: (((lon - lon0) * c * k + W * QS / 2) / QS, ((lat0 - lat) * k + H * QS / 2) / QS))

def glatt(L, n=3):
    """Linienzug runden (Chaikin)."""
    L = np.asarray(L, float)
    for _ in range(n):
        Q = np.empty((2 * len(L) - 2, L.shape[1])); Q[0::2] = 0.75 * L[:-1] + 0.25 * L[1:]; Q[1::2] = 0.25 * L[:-1] + 0.75 * L[1:]; L = np.concatenate([L[:1], Q, L[-1:]])
    return L

def strich(o, P, anteil, col, breite=3.0, alpha=1.0, luecke=0.0):
    """Linie in Bildschirm-Pixeln bis `anteil` (0..1) ziehen; luecke > 0 = gestrichelt (Pixel)."""
    if alpha <= 0.004 or anteil <= 0: return None
    P = np.asarray(P, float); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); e = s[-1] * min(1.0, anteil)
    f = lambda u: (float(np.interp(u, s, P[:, 0])), float(np.interp(u, s, P[:, 1])))
    if luecke <= 0:
        k = s < e; o.line([tuple(p) for p in P[k]] + [f(e)], col, breite, alpha)
    else:
        u = 0.0
        while u < e: o.line([f(u), f(min(e, u + luecke * 1.4))], col, breite, alpha); u += luecke * 2.4
    return f(e)


def fahrt(keys, t):
    """Kamerafahrt OHNE Halt an den Schluesselbildern (kubische Hermite-Kurve; Abstand logarithmisch). keys wie campath."""
    T = np.array([k[0] for k in keys], float); V = np.array([list(k[1]) + [38.0] * (7 - len(k[1])) for k in keys], float); V[:, 3] = np.log(V[:, 3])
    t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
    M = np.zeros_like(V); M[1:-1] = (V[2:] - V[:-2]) / (T[2:] - T[:-2])[:, None]
    h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
    v = (2 * u3 - 3 * u2 + 1) * V[i] + (u3 - 2 * u2 + u) * h * M[i] + (-2 * u3 + 3 * u2) * V[i + 1] + (u3 - u2) * h * M[i + 1]
    return drei.Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])

def blick(auge, az, el, d=20.0, fov=38.0):
    """Schluesselbild aus Augpunkt und Blickrichtung (el > 0 = nach unten, wie bei Cam)."""
    a, e = math.radians(az), math.radians(el)
    return (auge[0] + math.sin(a) * math.cos(e) * d, auge[1] + math.cos(a) * math.cos(e) * d, auge[2] - math.sin(e) * d, d, az, el, fov)
