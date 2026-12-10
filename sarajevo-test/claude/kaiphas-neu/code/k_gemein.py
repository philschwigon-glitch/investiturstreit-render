"""Gemeinsames der Kaiphas-Szenen: Licht (Morgen/Nacht), die Uhr der Woche, Hilfen fuer Wege und Boegen."""
import math, os
import numpy as np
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

def uhr(o, tag, alpha=1.0, zusatz=None, marke=None, spanne=None):
    """Die Uhr der Woche: der laufende Tag in Bernstein. marke = (tag, "TEXT", alpha) beschriftet einen anderen Tag;
    spanne = (tag_a, tag_b, "TEXT", alpha, anteil) zieht eine Klammer von a nach b (anteil 0..1 = wie weit gezogen)."""
    if alpha <= 0.004: return
    x0, y = UX0, UY
    o.plate((x0 - 26, y - 22, 1920 - 44, y + 46), 0.85 * alpha)
    o.line([(x0, y + 28), (x0 + 7 * UDX, y + 28)], drei.TEXT_DIM, 1.2, 0.5 * alpha)
    for i, s in enumerate(TAGE):
        x = x0 + i * UDX; on = i == tag; mk = marke is not None and marke[0] == i and marke[2] > 0.5
        col = drei.AMBER if on else (drei.TEXT if mk else drei.TEXT_DIM)
        o.text((x, y - 8), s, "Inter-Bold.otf" if on or mk else "Inter-Medium.otf", 19, col, alpha, "m", 1.0, shadow=False)
        o.dot((x, y + 28), 5.5 if on else (4.5 if mk else 3.0), col, alpha)
    if zusatz: o.text((x0 + tag * UDX, y + 58), zusatz, "Inter-Medium.otf", 15, drei.AMBER, alpha, "m", 1.0)
    if spanne is not None and spanne[3] > 0.004:
        a, b, txt, al, u = spanne; xa, xb = x0 + a * UDX, x0 + a * UDX + (b - a) * UDX * u; yy = y + 28
        o.line([(xa, yy), (xb, yy)], drei.AMBER, 3.0, al * alpha)
        if u > 0.6: o.text(((xa + x0 + b * UDX) / 2, y + 58), txt, "Inter-Bold.otf", 15, drei.AMBER, al * alpha * ramp(u, 0.6, 1.0), "m", 1.5)
    if marke is not None and marke[2] > 0.004:
        o.text((x0 + marke[0] * UDX, y + 82), marke[1], "Inter-Bold.otf", 17, drei.TEXT, alpha * marke[2], "m", 2.0)

def weg(L, schritt=5.0):
    """Linienzug -> dichte Punkte (gleichmaessig) und Bogenlaenge."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], max(2, int(s[-1] / schritt)) + 1)
    return np.stack([np.interp(u, s, L[:, k]) for k in range(L.shape[1])], 1), u

def bogen(a, b, hoch, n=48):
    """Bogen von a nach b (3D), in der Mitte um `hoch` angehoben."""
    a, b = np.asarray(a, float), np.asarray(b, float); u = np.linspace(0, 1, n)[:, None]
    P = a + (b - a) * u; P[:, 2] += hoch * 4 * u[:, 0] * (1 - u[:, 0]); return P
