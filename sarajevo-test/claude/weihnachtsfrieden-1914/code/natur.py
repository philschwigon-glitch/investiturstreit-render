"""Runde 7: Baeume, Buesche, Hecken und Dampfballen als weiche, knubbelige Formen mit Farbverlauf (oben licht und warm, unten dunkel) statt kantiger Kugeln.
Annahmen: Baumarten sind nicht einzeln belegt – Laubbaeume als allgemeine Form (Linde/Obstbaum/Ulme), Pappeln als schlanke Saeule; Farben je Jahreszeit von der Szene vorgegeben."""
import math
import numpy as np
from drei import Geo
import innen as I

GRUEN = ((0.21, 0.37, 0.14), (0.25, 0.41, 0.16), (0.18, 0.33, 0.13), (0.29, 0.42, 0.17), (0.23, 0.36, 0.11))          # Sommer
HERBST = ((0.52, 0.43, 0.17), (0.58, 0.39, 0.14), (0.42, 0.43, 0.18), (0.62, 0.47, 0.15), (0.47, 0.30, 0.13), (0.34, 0.38, 0.16))
RINDE = (0.27, 0.20, 0.14)
EMI = 0.10                                                                      # etwas Eigenlicht: Laub ist durchscheinend, die Schattenseite wird nie schwarz

def ballen(g, c, r, col, rng, seg=14, ri=9, kn=0.20, sz=0.86, oben=1.0):
    """Knubbeliger Ballen mit glatten Normalen. Farbe je Ecke: unten dunkel und kuehl, oben licht und warm, leicht gefleckt."""
    th = np.linspace(-math.pi / 2, math.pi / 2, ri + 1); ph = np.linspace(0, 2 * math.pi, seg + 1); TH, PH = np.meshgrid(th, ph, indexing="ij")
    D = np.stack([np.cos(TH) * np.cos(PH), np.cos(TH) * np.sin(PH), np.sin(TH)], -1); d = np.ones(TH.shape)
    for _ in range(9):
        v = rng.normal(size=3); v /= np.linalg.norm(v); d += kn * rng.uniform(0.4, 1.0) * np.exp(2.6 * (D @ v - 1.0))
    d[:, -1] = d[:, 0]; d[0] = d[0].mean(); d[-1] = d[-1].mean()
    P = D * d[..., None] * np.array((r, r, r * sz)) + np.asarray(c, float)
    N = np.cross(np.gradient(P, axis=1), np.gradient(P, axis=0)); N[0] = (0, 0, -1); N[-1] = (0, 0, 1); l = np.linalg.norm(N, axis=-1, keepdims=True); N = np.where(l > 1e-9, N / np.maximum(l, 1e-9), D)
    N = np.where((N * D).sum(-1, keepdims=True) < 0, -N, N); N = N * 0.6 + D * 0.4; N /= np.linalg.norm(N, axis=-1, keepdims=True)                  # etwas zur Kugel hin: weicher Schattenverlauf
    t = (D[..., 2] * 0.5 + 0.5); col = np.asarray(col, float); fl = 1.0 + 0.10 * np.sin(PH * 3.0 + rng.uniform(0, 6)) * np.cos(TH * 4.0 + rng.uniform(0, 6))
    C = col[None, None] * ((0.74 + 0.42 * t * oben) * fl)[..., None] * (1.0 + (t[..., None] - 0.5) * np.array((0.16, 0.06, -0.14)))
    q = lambda X: np.stack([X[:-1, :-1], X[:-1, 1:], X[1:, 1:], X[1:, :-1]], 2).reshape(-1, 4, 3); Q, CQ, NQ = q(P), q(C), q(N)
    g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]), EMI, N=np.concatenate([NQ[:, [0, 1, 2]], NQ[:, [0, 2, 3]]]).astype(np.float32))

def baum(rng, h=8.0, kr=3.0, farben=GRUEN, fein=2, form="rund", stamm=RINDE, x=0.0, y=0.0, z=0.0, g=None):
    """Laubbaum: Stamm bis h (Kronenansatz), Astgabel, Krone (Halbmesser kr) aus vielen ueberlappenden Ballen. fein 2 = nah, 1 = mittel, 0 = fern (wenige Flaechen).
    form: rund | hoch | breit. Liefert das Netz (oder setzt in g an x, y, z)."""
    t = Geo(); c0 = np.array(farben[int(rng.integers(len(farben)))]) * rng.uniform(0.90, 1.10); sx = {"rund": (1.0, 1.0), "hoch": (0.78, 1.35), "breit": (1.25, 0.80)}[form]
    nx, ny = rng.uniform(-0.05, 0.05, 2) * h; rs = max(0.10, 0.028 * (h + 2.2 * kr)); seg = (8, 6, 5)[2 - fein]
    I.limb(t, (0, 0, 0), (nx * 0.5, ny * 0.5, h * 0.55), rs * 1.25, rs * 0.92, stamm, seg); I.limb(t, (nx * 0.5, ny * 0.5, h * 0.55), (nx, ny, h + kr * 0.25), rs * 0.92, rs * 0.55, stamm, seg)
    cz = h + kr * 0.80 * sx[1]
    if fein >= 1:
        for k in range(4 if fein == 2 else 3):
            a = k * 1.7 + rng.uniform(0, 0.8); I.limb(t, (nx, ny, h - 0.05 * kr), (nx + 0.62 * kr * sx[0] * math.cos(a), ny + 0.62 * kr * sx[0] * math.sin(a), h + 0.50 * kr * sx[1]), rs * 0.50, rs * 0.22, stamm, 5)
    n = (5, 10, 18)[fein]; sg = ((12, 8), (13, 9), (16, 11))[fein]
    ballen(t, (nx, ny, cz), kr * 0.70, c0 * 0.90, rng, sg[0], sg[1], 0.16, sz=0.9 * sx[1] / sx[0] if form != "rund" else 0.9)
    for k in range(n):
        a = k * 2.399 + rng.uniform(-0.3, 0.3); e = math.asin(np.clip(-0.55 + 1.5 * (k + 0.5) / n, -1, 1)); rr = kr * 0.66 * math.cos(e) * sx[0]; s = kr * rng.uniform(0.36, 0.50) * (1.15 if fein == 0 else 1.0)
        ballen(t, (nx + rr * math.cos(a), ny + rr * math.sin(a), cz + kr * 0.62 * math.sin(e) * sx[1]), s, c0 * rng.uniform(0.90, 1.12) * (0.92 + 0.14 * (k / n)), rng, sg[0], sg[1])
    if g is None and (x or y or z): g = Geo()
    if g is not None: I.put(g, t, x, y, z, rng.uniform(0, 6.283)); return g
    return t

def pappel(rng, h=16.0, farbe=(0.16, 0.27, 0.12), fein=1, g=None, x=0.0, y=0.0, z=0.0):
    """Saeulenpappel: schlanke, leicht unregelmaessige Krone aus gestapelten Ballen."""
    t = Geo(); c0 = np.array(farbe) * rng.uniform(0.88, 1.12); I.limb(t, (0, 0, 0), (0, 0, h * 0.35), 0.020 * h, 0.014 * h, (0.20, 0.16, 0.12), 6); n = 7 if fein else 4
    for k in range(n):
        u = k / (n - 1); r = h * (0.050 + 0.042 * math.sin(math.pi * (0.20 + 0.72 * u))) * rng.uniform(0.92, 1.08); ballen(t, (rng.uniform(-0.01, 0.01) * h, rng.uniform(-0.01, 0.01) * h, h * (0.24 + 0.68 * u)), r, c0 * (0.90 + 0.14 * u) * rng.uniform(0.94, 1.06), rng, 12, 10, 0.22, sz=1.55)
    if g is not None: I.put(g, t, x, y, z, rng.uniform(0, 6.283)); return g
    return t

def busch(rng, r=1.0, farben=GRUEN, fein=1, g=None, x=0.0, y=0.0, z=0.0):
    t = Geo(); c0 = np.array(farben[int(rng.integers(len(farben)))]) * rng.uniform(0.82, 1.05) * 0.92; n = 5 if fein else 3
    for k in range(n):
        a = k * 2.399 + rng.uniform(0, 1); d = r * 0.42 * (k > 0); ballen(t, (d * math.cos(a), d * math.sin(a), r * rng.uniform(0.42, 0.62)), r * rng.uniform(0.50, 0.68), c0 * rng.uniform(0.92, 1.10), rng, 12 if fein else 8, 8 if fein else 6, 0.20, sz=0.9)
    if g is not None: I.put(g, t, x, y, z, rng.uniform(0, 6.283)); return g
    return t

def hecke(g, a, b, rng, h=1.6, breite=1.3, farben=GRUEN, luecken=0.08, z=lambda x, y: 0.0):
    """Hecke von a nach b: Reihe verschieden grosser Buesche, hier und da eine Luecke oder ein Baeumchen – keine gleichfoermige Wurst."""
    a = np.asarray(a, float); b = np.asarray(b, float); L = float(np.linalg.norm(b - a)); s = 0.0
    while s < L:
        r = breite * rng.uniform(0.55, 1.0); p = a + (b - a) * (s / L) + rng.normal(0, 0.12 * breite, 2)
        if rng.random() > luecken:
            if rng.random() < 0.07: baum(rng, h * rng.uniform(1.2, 1.8), h * rng.uniform(0.9, 1.3), farben, 1, g=g, x=p[0], y=p[1], z=z(*p))
            else:
                t = busch(rng, r, farben, 1); I.add(g, t, I.tr(p[0], p[1], z(*p)) @ I.rz(rng.uniform(0, 6.283)) @ I.sc(1.0, 1.0, h / (1.15 * r) * rng.uniform(0.8, 1.1)))
        s += r * rng.uniform(1.0, 1.5)

def dampf(rng, hell=0.95):
    """Dampfballen (Einheitsgroesse) fuer Lok- und Kaminrauch: rund, weich, oben hell."""
    g = Geo(); ballen(g, (0, 0, 0), 1.0, (hell, hell, hell * 1.01), rng, 18, 12, 0.22, sz=0.92, oben=0.55); return g
