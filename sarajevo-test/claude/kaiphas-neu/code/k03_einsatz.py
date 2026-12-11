"""k03 – Was fuer Kaiphas auf dem Spiel steht (2:44,5–4:09,2). Runde 4: Blasen kleiner (BL_G), mehr, an je EINEM Menschen der Menge (leuchtet bernsteinfarben),
subpixelgenau und mit fester Groesse (das fruehere "Ruckeln" der Fahrt ab 3:21 waren die auf ganze Pixel gesetzten, beim Einblenden wachsenden Blasen ueber
einer Fahrt mit nur 0,2–0,6 Pixel je Bild); Zimmer "zu Hause" mit innen.raum, Oellicht, Tuer und gehendem Boten. Drehbuch Nr. 9–10: die Rechnung (Rom kommt), drei Vorgaenger,
das Pulverfass, das Warten auf den Messias, drei Zutaten, ein Licht im Norden; Uebergabe an k04 unter der Landkarte.
python3 code/k03_einsatz.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
from PIL import Image
import stadt
from stadt import HOF, ELLE, NW, NO, kante
import innen, blase
import k_gemein as KG

A0, A1 = 164.5, 249.2; A1K2 = 164.5          # Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json)
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

# ---- Sprechblasen ohne Text: woran die Leute im Hof beim Wort "Messias" denken (eigene Zeichnungen, blase.EXTRA) ----
def _bg(cx, cy, r, a0, a1, n=14, sx=1.0, sy=1.0): return [(cx + math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r * sx, cy + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r * sy) for i in range(n + 1)]
def _krone(d, P, linie, s):
    pts = [(-0.95, 0.62), (-1.05, -0.55), (-0.52, 0.0), (0, -0.85), (0.52, 0.0), (1.05, -0.55), (0.95, 0.62)]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1]); linie([(-0.95, 0.30), (0.95, 0.30)])
    for x, y in ((-1.05, -0.55), (0, -0.85), (1.05, -0.55)): q = P(x, y); r = 0.13 * s; d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.ROT)
def _harfe(d, P, linie, s):                                                      # Leier Davids (Kinnor): der Koenig wie David
    d.polygon([P(-0.62, 0.45), P(0.62, 0.45), P(0.50, 0.92), P(-0.50, 0.92)], fill=blase.BERN)
    linie(_bg(-0.20, -0.20, 0.62, 100, 250, sx=0.9, sy=1.05)[::-1] + [(-0.62, 0.45)]); linie([(0.62, 0.45)] + _bg(0.20, -0.20, 0.62, 80, -70, sx=0.9, sy=1.05))
    linie([(-0.78, -0.72), (0.78, -0.72)]); linie([(-0.62, 0.45), (0.62, 0.45), (0.50, 0.92), (-0.50, 0.92), (-0.62, 0.45)])
    for x in (-0.36, -0.12, 0.12, 0.36): linie([(x, -0.72), (x * 0.8, 0.45)], w=max(1, int(s * 0.06)))
def _horn(d, P, linie, s):                                                       # Salbhorn, aus dem Oel tropft: "der Gesalbte"
    n = 12; au = []; inn = []
    for i in range(n + 1):
        u = i / n; w = math.radians(-20 + 135 * u); cx, cy = 0.30 + math.cos(w) * -0.75 + 0.1, -0.95 + math.sin(w) * 1.0; br = 0.04 + 0.34 * u
        au.append((cx - math.cos(w) * br * -1, cy - math.sin(w) * br)); inn.append((cx + math.cos(w) * br * -1, cy + math.sin(w) * br))
    d.polygon([P(*q) for q in au + inn[::-1]], fill=blase.BERN); linie(au + inn[::-1] + au[:1])
    for i, (x, y) in enumerate(((-0.30, 0.42), (-0.52, 0.72), (-0.18, 0.86))):
        q = P(x, y); r = (0.13 - 0.02 * i) * s; d.polygon([(q[0], q[1] - 2.0 * r), (q[0] + r, q[1]), (q[0] - r, q[1])], fill=blase.BERN); d.ellipse((q[0] - r, q[1] - r, q[0] + r, q[1] + r), fill=blase.BERN)
def _kette(d, P, linie, s):                                                      # gesprengte Kette: Freiheit
    w = max(2, int(s * 0.17))
    for cx, a0, a1 in ((-0.98, 40, 320), (0.98, 220, 500)): linie(_bg(cx, 0.1, 0.36, a0, a1, 16, sx=1.25, sy=0.9), w=w)
    for cx in (-1.0, 1.0): pass
    linie(_bg(-0.42, 0.1, 0.30, 80, 280, 12, sx=1.2, sy=0.9), w=w); linie(_bg(0.42, 0.1, 0.30, -100, 100, 12, sx=1.2, sy=0.9), w=w)
    for q in ([(0, -0.35), (0, -0.85)], [(-0.22, -0.40), (-0.42, -0.82)], [(0.22, -0.40), (0.42, -0.82)]): linie(q, blase.ROT, max(2, int(s * 0.12)))
def _meer(d, P, linie, s):                                                       # der Weg durchs Meer: "wie damals in Aegypten"
    BL = (52, 96, 150); d.polygon([P(-0.28, 0.9), P(0.28, 0.9), P(0.10, -0.55), P(-0.10, -0.55)], fill=blase.BERN)
    for sg in (-1, 1):
        for k in range(3):
            x0 = sg * (0.30 + 0.30 * k); linie([(x0 + sg * 0.02, 0.9)] + [(x0 * (0.45 + 0.55 * (1 - u)) + sg * (0.10 + 0.22 * math.sin(u * 3.2)) * u, 0.9 - 1.75 * u * (1 - 0.12 * k)) for u in (0.3, 0.6, 0.85, 1.0)] + [(sg * (0.16 + 0.34 * k) - sg * 0.22, -0.95 + 0.28 * k)], BL, max(2, int(s * 0.13)))
    for i, y in enumerate((0.62, 0.25, -0.10)): q = P(0.07 * (-1) ** i, y); r = (0.075 - 0.012 * i) * s; d.ellipse((q[0] - r, q[1] - 1.5 * r, q[0] + r, q[1] + 1.5 * r), fill=blase.TINTE)
def _stern(d, P, linie, s):                                                      # der Stern, der aufgeht (4. Mose 24,17) ueber den Huegeln
    pts = [(0.15 + math.cos(math.radians(a)) * r, -0.32 + math.sin(math.radians(a)) * r) for a, r in ((22.5 * i - 90, 0.72 if i % 4 == 0 else (0.46 if i % 2 == 0 else 0.20)) for i in range(16))]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1], w=max(1, int(s * 0.08)))
    linie([(-1.2, 0.92)] + _bg(-0.5, 1.25, 0.75, 205, 335, 10) + _bg(0.65, 1.3, 0.62, 215, 330, 8) + [(1.25, 0.95)])
def _helm(d, P, linie, s):                                                       # der roemische Helm, durchgestrichen
    kup = _bg(0, 0.05, 0.62, 180, 360, 14); d.polygon([P(*q) for q in kup + [(0.62, 0.30), (-0.62, 0.30)]], fill=(150, 152, 160)); linie(kup); linie([(-0.85, 0.30), (0.72, 0.30)])
    d.polygon([P(0.28, 0.32), P(0.58, 0.32), P(0.48, 0.85), P(0.30, 0.70)], fill=(150, 152, 160), outline=blase.TINTE)
    d.polygon([P(*q) for q in _bg(0, 0.02, 0.92, 205, 335, 10) + _bg(0, 0.05, 0.64, 335, 205, 10)], fill=blase.ROT)
    linie([(-0.95, 0.85), (0.95, -0.95)], blase.ROT, max(3, int(s * 0.20)))
def _palme(d, P, linie, s):                                                      # Palmzweig: Siegeszeichen (so auf juedischen Muenzen)
    st = [(-0.75 + 1.5 * u, 0.85 - 1.55 * u - 0.35 * math.sin(u * math.pi)) for u in [i / 10 for i in range(11)]]; linie(st, blase.GRUEN, max(2, int(s * 0.14)))
    for i in range(2, 11):
        x, y = st[i]; L = 0.62 * (1 - 0.045 * i) * (0.6 + 0.4 * min(1, i / 4))
        for a in (150, 255): linie([(x, y), (x + math.cos(math.radians(a - 4 * i)) * L, y + math.sin(math.radians(a - 4 * i)) * L)], blase.GRUEN, max(2, int(s * 0.10)))
def _stab(d, P, linie, s):                                                       # Hirtenstab und Krone: der Hirtenjunge, der Koenig wurde
    linie([(-0.55, 0.95), (-0.55, -0.45)] + _bg(-0.22, -0.45, 0.33, 180, 395, 12), w=max(3, int(s * 0.20)))
    pts = [(0.18, 0.50), (0.12, -0.20), (0.40, 0.10), (0.62, -0.38), (0.84, 0.10), (1.12, -0.20), (1.06, 0.50)]
    d.polygon([P(*q) for q in pts], fill=blase.BERN); linie(pts + pts[:1], w=max(2, int(s * 0.12)))
def _kfrage(d, P, linie, s):                                                     # leerer Thron mit Fragezeichen: Ist es dieses Jahr?
    d.polygon([P(-1.0, -0.85), P(-0.35, -0.85), P(-0.35, 0.15), P(0.05, 0.15), P(0.05, 0.9), P(-1.0, 0.9)], fill=blase.BERN)
    linie([(-1.0, 0.9), (-1.0, -0.85), (-0.35, -0.85), (-0.35, 0.15), (0.05, 0.15), (0.05, 0.9)]); linie([(-1.12, 0.9), (0.2, 0.9)])
    w = max(2, int(s * 0.2)); c = P(0.72, -0.42); r = 0.36 * s; d.arc((c[0] - r, c[1] - r, c[0] + r, c[1] + r), 180, 90, fill=blase.TINTE, width=w); linie([(0.72, -0.06), (0.72, 0.22)], w=w)
    q = P(0.72, 0.62); rr = w * 0.62; d.ellipse((q[0] - rr, q[1] - rr, q[0] + rr, q[1] + rr), fill=blase.TINTE)
blase.EXTRA.update(krone=_krone, harfe=_harfe, horn=_horn, kette=_kette, meer=_meer, stern=_stern, helm=_helm, palme=_palme, stab=_stab, thron=_kfrage)
# ---- weitere Motive (Runde 4): kleiner gezeichnet, deshalb kraeftige Flaechen und wenige Linien ----
def _kr(d, P, x, y, r, s, fill, rand=None, w=1, sy=1.0):
    q = P(x, y); d.ellipse((q[0] - r * s, q[1] - r * s * sy, q[0] + r * s, q[1] + r * s * sy), fill=fill, outline=rand, width=w)
BLAUW = (52, 96, 150); GRAU = (150, 152, 160); HELL = (250, 248, 242); HOLZ = (150, 96, 44); TRAUBE = (112, 62, 132)
def _brot(d, P, linie, s):                                                       # ungesaeuertes Brot (Passa): runder Fladen mit Brandflecken
    lw = max(2, int(s * 0.14)); _kr(d, P, 0, 0.12, 0.98, s, blase.BERN, blase.TINTE, lw, sy=0.74)
    for x, y in ((-0.5, -0.1), (0.05, -0.28), (0.52, 0.0), (-0.22, 0.32), (0.3, 0.42), (-0.62, 0.36), (0.0, 0.08)): _kr(d, P, x, y, 0.085, s, (120, 70, 22))
    linie(_bg(0, 0.12, 0.70, 200, 250, 6, sy=0.74), HELL, max(1, int(s * 0.09)))
def _traube(d, P, linie, s):                                                     # Weintraube: Festwein, Fuelle
    linie([(0.02, -0.52), (0.10, -0.98)], HOLZ, max(2, int(s * 0.13)))
    d.polygon([P(0.10, -0.80), P(0.55, -1.02), P(0.98, -0.70), P(0.62, -0.42)], fill=blase.GRUEN)
    for j, n in enumerate((4, 3, 2, 1)):
        for i in range(n): _kr(d, P, (i - (n - 1) / 2) * 0.42, -0.32 + j * 0.37, 0.235, s, TRAUBE, blase.TINTE, max(1, int(s * 0.06)))
def _rolle(d, P, linie, s):                                                      # Schriftrolle: die Verheissung steht geschrieben
    d.polygon([P(-0.62, -0.62), P(0.62, -0.62), P(0.62, 0.62), P(-0.62, 0.62)], fill=HELL)
    for y in (-0.36, -0.10, 0.16, 0.42): linie([(-0.40, y), (0.40 if y < 0.4 else 0.05, y)], w=max(1, int(s * 0.07)))
    for sg in (-1, 1):
        linie([(sg * 0.78, -0.95), (sg * 0.78, 0.95)], HOLZ, max(3, int(s * 0.30)))
        for y in (-0.95, 0.95): _kr(d, P, sg * 0.78, y, 0.12, s, blase.TINTE)
    linie([(-0.62, -0.62), (0.62, -0.62)], w=max(1, int(s * 0.08))); linie([(-0.62, 0.62), (0.62, 0.62)], w=max(1, int(s * 0.08)))
def _zion(d, P, linie, s):                                                       # Sonne geht ueber dem Berg Zion auf
    for a in range(200, 341, 28): linie([(0.1 + math.cos(math.radians(a)) * 0.70, 0.10 + math.sin(math.radians(a)) * 0.70), (0.1 + math.cos(math.radians(a)) * 1.02, 0.10 + math.sin(math.radians(a)) * 1.02)], blase.BERN, max(2, int(s * 0.12)))
    d.polygon([P(*q) for q in _bg(0.1, 0.10, 0.52, 180, 360, 14)], fill=blase.BERN)
    hg = [(-1.25, 0.92), (-0.85, 0.42), (-0.35, 0.12), (0.45, 0.12), (0.85, 0.50), (1.25, 0.92)]; d.polygon([P(*q) for q in hg], fill=(96, 110, 84))
    d.polygon([P(-0.22, 0.12), P(-0.22, -0.20), P(0.38, -0.20), P(0.38, 0.12)], fill=HELL, outline=blase.TINTE)
    d.polygon([P(0.0, 0.12), P(0.0, -0.06), P(0.16, -0.06), P(0.16, 0.12)], fill=blase.TINTE); linie(hg)
def _loewe(d, P, linie, s):                                                      # der Loewe von Juda (1. Mose 49,9)
    m = [(math.cos(math.radians(a)) * r, 0.02 + math.sin(math.radians(a)) * r) for a, r in ((i * 15.0, 1.0 if i % 2 == 0 else 0.80) for i in range(24))]
    d.polygon([P(*q) for q in m], fill=(168, 96, 22)); linie(m + m[:1], w=max(1, int(s * 0.08)))
    for sg in (-1, 1): _kr(d, P, sg * 0.50, -0.50, 0.19, s, (232, 172, 66), blase.TINTE, max(1, int(s * 0.07)))
    _kr(d, P, 0, 0.06, 0.60, s, (232, 172, 66), blase.TINTE, max(1, int(s * 0.08)), sy=1.05)
    for sg in (-1, 1): _kr(d, P, sg * 0.25, -0.12, 0.085, s, blase.TINTE)
    d.polygon([P(-0.16, 0.14), P(0.16, 0.14), P(0, 0.34)], fill=blase.TINTE); w = max(1, int(s * 0.08))
    linie([(0, 0.34), (0, 0.46)], w=w); linie(_bg(-0.14, 0.44, 0.14, 0, 150, 6), w=w); linie(_bg(0.14, 0.44, 0.14, 180, 30, 6), w=w)
def _esel(d, P, linie, s):                                                       # der Koenig kommt auf einem Esel (Sacharja 9,9)
    G = (128, 120, 110); lw = max(3, int(s * 0.20))
    for x in (-0.58, -0.36, 0.20, 0.42): linie([(x, 0.30), (x + 0.02, 0.95)], G, lw)
    _kr(d, P, -0.08, 0.16, 0.62, s, G, sy=0.50); d.polygon([P(0.30, -0.02), P(0.62, -0.50), P(0.86, -0.36), P(0.52, 0.30)], fill=G)
    d.polygon([P(0.56, -0.62), P(1.12, -0.36), P(1.08, -0.16), P(0.62, -0.22)], fill=G)                    # Kopf
    for dx in (0.0, 0.16): d.polygon([P(0.56 + dx, -0.52), P(0.44 + dx, -1.02), P(0.70 + dx, -0.56)], fill=G, outline=blase.TINTE)   # lange Ohren
    linie([(-0.68, 0.02), (-0.86, 0.46)], G, max(1, int(s * 0.10))); _kr(d, P, 0.86, -0.40, 0.05, s, blase.TINTE)
    k = [(-0.42, -0.42), (-0.47, -0.92), (-0.25, -0.66), (-0.08, -0.98), (0.09, -0.66), (0.31, -0.92), (0.26, -0.42)]; d.polygon([P(*q) for q in k], fill=blase.BERN); linie(k + k[:1], w=max(1, int(s * 0.08)))
def _tempel(d, P, linie, s):                                                     # der Tempel im Glanz: Gott wohnt wieder bei seinem Volk
    for a in range(205, 336, 26): linie([(math.cos(math.radians(a)) * 0.78, -0.12 + math.sin(math.radians(a)) * 0.78), (math.cos(math.radians(a)) * 1.08, -0.12 + math.sin(math.radians(a)) * 1.08)], blase.BERN, max(2, int(s * 0.12)))
    fr = [(-0.86, 0.90), (-0.86, -0.22), (-0.46, -0.22), (-0.46, -0.62), (0.46, -0.62), (0.46, -0.22), (0.86, -0.22), (0.86, 0.90)]
    d.polygon([P(*q) for q in fr], fill=HELL); linie(fr + fr[:1], w=max(1, int(s * 0.09)))
    d.polygon([P(-0.24, 0.90), P(-0.24, -0.06), P(0.24, -0.06), P(0.24, 0.90)], fill=blase.BERN, outline=blase.TINTE)
    linie([(-0.52, -0.62), (0.52, -0.62)], blase.BERN, max(2, int(s * 0.16))); linie([(-1.0, 0.92), (1.0, 0.92)])
def _joch(d, P, linie, s):                                                       # das zerbrochene Joch (Jesaja 9,3)
    lw = max(3, int(s * 0.24)); w2 = max(2, int(s * 0.12))
    for sg in (-1, 1):
        linie([(sg * 0.14, -0.30 + 0.0), (sg * 0.50, -0.52), (sg * 1.02, -0.30)], HOLZ, lw)
        linie([(sg * 0.38, -0.40)] + [(sg * (0.64 + math.cos(math.radians(a)) * 0.27), 0.28 + math.sin(math.radians(a)) * 0.42) for a in range(180, -1, -20)] + [(sg * 0.90, -0.32)], w=w2)
    for q in ([(0, -0.58), (0, -1.0)], [(-0.2, -0.66), (-0.42, -0.98)], [(0.2, -0.66), (0.42, -0.98)]): linie(q, blase.ROT, w2)
def _tor(d, P, linie, s):                                                        # das Gefaengnistor steht offen
    d.polygon([P(-0.95, 0.92), P(-0.95, -0.92), P(0.50, -0.92), P(0.50, 0.92)], fill=(96, 92, 88))
    d.polygon([P(*q) for q in [(-0.66, 0.92), (-0.66, -0.30)] + _bg(-0.22, -0.30, 0.44, 180, 360, 10) + [(0.22, 0.92)]], fill=blase.BERN)
    fl = [(0.22, -0.66), (1.05, -0.92), (1.05, 1.0), (0.22, 0.92)]; d.polygon([P(*q) for q in fl], fill=HELL); linie(fl + fl[:1], w=max(1, int(s * 0.09)))
    for u in (0.25, 0.5, 0.75): x = 0.22 + 0.83 * u; linie([(x, -0.66 - 0.26 * u + 0.06), (x, 0.92 + 0.08 * u - 0.06)], w=max(1, int(s * 0.09)))
    for i, (x, y) in enumerate(((-0.34, 0.66), (-0.12, 0.40), (-0.30, 0.14))): _kr(d, P, x, y, 0.075, s, blase.TINTE, sy=1.5)
def _pyramide(d, P, linie, s):                                                   # Aegypten liegt hinter ihnen: Spuren fuehren fort
    for (x0, x1, yt, c) in ((-1.15, 0.05, -0.62, blase.BERN), (-0.35, 0.60, -0.22, (232, 172, 66))):
        t = [(x0, 0.55), ((x0 + x1) / 2, yt), (x1, 0.55)]; d.polygon([P(*q) for q in t], fill=c); linie(t + t[:1], w=max(1, int(s * 0.09)))
    linie([(-1.25, 0.55), (1.25, 0.55)], w=max(1, int(s * 0.09)))
    for i in range(5): _kr(d, P, 0.10 + i * 0.26, 0.82 - (i % 2) * 0.10, 0.065, s, blase.TINTE, sy=0.8)
    d.polygon([P(1.28, 0.74), P(1.02, 0.56), P(1.02, 0.94)], fill=blase.TINTE)
def _pflug(d, P, linie, s):                                                      # Schwerter zu Pflugscharen (Jesaja 2,4)
    lw = max(2, int(s * 0.17))
    d.polygon([P(-1.22, -0.98), P(-0.98, -1.04), P(-0.40, 0.02), P(-0.66, 0.14)], fill=GRAU, outline=blase.TINTE)                 # Klinge
    linie([(-0.92, 0.30), (-0.22, -0.12)], w=lw); linie([(-0.54, 0.10), (-0.36, 0.44)], HOLZ, lw)                              # Parierstange, Griff
    linie([(-0.20, -0.62), (0.16, -0.62)], blase.ROT, lw); d.polygon([P(0.44, -0.62), P(0.12, -0.86), P(0.12, -0.38)], fill=blase.ROT)   # wird zu
    linie([(0.00, 0.02), (0.56, 0.26), (1.20, 0.10)], HOLZ, max(3, int(s * 0.22))); linie([(0.50, 0.26), (0.30, -0.26)], HOLZ, lw)                 # Pflugbaum, Sterz
    d.polygon([P(0.36, 0.32), P(0.92, 0.32), P(0.20, 1.0)], fill=GRAU, outline=blase.TINTE)                                      # Schar
def _waage(d, P, linie, s):                                                      # Gerechtigkeit
    lw = max(2, int(s * 0.13)); w2 = max(1, int(s * 0.07))
    linie([(0, -0.82), (0, 0.80)], w=lw); linie([(-0.45, 0.88), (0.45, 0.88)], w=lw); linie([(-0.95, -0.66), (0.95, -0.66)], w=lw); _kr(d, P, 0, -0.80, 0.12, s, blase.BERN, blase.TINTE, w2)
    for sg in (-1, 1):
        linie([(sg * 0.95, -0.66), (sg * 0.58, 0.18)], w=w2); linie([(sg * 0.95, -0.66), (sg * 1.24, 0.18)], w=w2)
        sc = [(sg * 0.50, 0.18)] + [(sg * 0.91 + math.cos(math.radians(a)) * 0.41 , 0.18 + math.sin(math.radians(a)) * 0.34) for a in range(180, -1, -20)]
        d.polygon([P(*q) for q in sc], fill=blase.BERN); linie(sc + sc[:1], w=w2)
def _muenze(d, P, linie, s):                                                     # keine Steuer mehr an den Kaiser
    _kr(d, P, 0, 0, 0.92, s, GRAU, blase.TINTE, max(2, int(s * 0.12))); _kr(d, P, 0, 0, 0.72, s, None, (110, 112, 120), max(1, int(s * 0.05)))
    kp = [(-0.10, 0.62), (-0.14, 0.30), (-0.36, 0.22), (-0.26, 0.02), (-0.40, -0.10), (-0.26, -0.20), (-0.22, -0.46), (0.10, -0.60), (0.40, -0.40), (0.44, -0.05), (0.30, 0.25), (0.36, 0.62)]
    d.polygon([P(*q) for q in kp], fill=(96, 98, 108)); linie(_bg(0.12, -0.30, 0.36, 215, 395, 8), blase.GRUEN, max(1, int(s * 0.10)))
    linie([(-0.88, 0.88), (0.88, -0.88)], blase.ROT, max(3, int(s * 0.20)))
def _taube(d, P, linie, s):                                                      # Frieden: die Taube mit dem Oelzweig
    lw = max(1, int(s * 0.08))
    k = [(-1.05, 0.30), (-0.55, 0.02), (0.20, -0.02), (0.55, -0.30), (0.80, -0.30), (0.92, -0.12), (0.72, 0.02), (0.50, 0.42), (-0.10, 0.58), (-0.60, 0.40), (-1.10, 0.62)]
    d.polygon([P(*q) for q in k], fill=HELL); linie(k + k[:1], w=lw)
    fl = [(-0.30, 0.10), (-0.20, -0.95), (0.25, -0.55), (0.42, 0.06)]; d.polygon([P(*q) for q in fl], fill=(226, 222, 212)); linie(fl + fl[:1], w=lw)
    d.polygon([P(0.90, -0.20), P(1.12, -0.12), P(0.90, -0.06)], fill=blase.BERN); _kr(d, P, 0.72, -0.20, 0.045, s, blase.TINTE)
    linie([(1.02, -0.10), (1.25, 0.42)], blase.GRUEN, max(1, int(s * 0.09)))
    for (x, y) in ((1.20, 0.05), (0.98, 0.30), (1.36, 0.30)): _kr(d, P, x, y, 0.10, s, blase.GRUEN, sy=0.6)
def _hirte(d, P, linie, s):                                                      # ein Hirte fuer sein Volk (Hesekiel 34,23)
    lw = max(2, int(s * 0.13))
    d.polygon([P(-0.62, -0.42), P(-0.98, 0.95), P(-0.22, 0.95)], fill=blase.BERN, outline=blase.TINTE); _kr(d, P, -0.62, -0.62, 0.22, s, (224, 180, 140), blase.TINTE, max(1, int(s * 0.07)))
    linie([(-0.12, 0.95), (-0.12, -0.55)] + _bg(0.04, -0.55, 0.16, 180, 400, 8), HOLZ, lw)
    for x in (0.42, 0.90): linie([(x, 0.60), (x, 0.95)], w=lw)
    for (x, y, r) in ((0.42, 0.42, 0.22), (0.66, 0.34, 0.26), (0.90, 0.44, 0.22), (0.66, 0.54, 0.22)): _kr(d, P, x, y, r, s, HELL, blase.TINTE, max(1, int(s * 0.06)))
    _kr(d, P, 0.66, 0.44, 0.24, s, HELL); _kr(d, P, 1.12, 0.28, 0.15, s, blase.TINTE, sy=1.15)
def _quelle(d, P, linie, s):                                                     # lebendiges Wasser: der Krug laeuft ueber
    lw = max(1, int(s * 0.09))
    kg = [(-0.30, -0.98), (0.30, -0.98), (0.24, -0.66), (0.62, -0.20), (0.50, 0.38), (0.22, 0.62), (-0.22, 0.62), (-0.50, 0.38), (-0.62, -0.20), (-0.24, -0.66)]
    for sg in (-1, 1): linie([(sg * 0.22, -0.90), (sg * 0.84, -0.62), (sg * 0.95, 0.02), (sg * 0.60, 0.50)] , BLAUW, max(2, int(s * 0.15)))
    d.polygon([P(*q) for q in kg], fill=blase.BERN); linie(kg + kg[:1], w=lw); linie([(-0.45, -0.05), (0.45, -0.05)], (150, 90, 20), lw)
    for y, k in ((0.80, 1.0), (0.98, 0.72)): linie([(-1.05 * k + 0.26 * i * k, y + (0.07 if i % 2 else -0.07)) for i in range(9)], BLAUW, max(2, int(s * 0.12)))
def _baum(d, P, linie, s):                                                       # jeder unter seinem Weinstock und Feigenbaum (Micha 4,4)
    linie([(0.30, 0.92), (0.30, -0.10)], HOLZ, max(3, int(s * 0.22)))
    for (x, y, r) in ((0.30, -0.50, 0.50), (-0.12, -0.30, 0.36), (0.72, -0.30, 0.36), (0.30, -0.16, 0.36)): _kr(d, P, x, y, r, s, blase.GRUEN)
    for (x, y) in ((0.05, -0.38), (0.52, -0.58), (0.62, -0.18)): _kr(d, P, x, y, 0.08, s, TRAUBE)
    d.polygon([P(-0.95, 0.92), P(-0.82, 0.28), P(-0.48, 0.28), P(-0.30, 0.66), (P(0.02, 0.70)[0], P(0, 0.92)[1])], fill=blase.BERN, outline=blase.TINTE); _kr(d, P, -0.66, 0.08, 0.20, s, (224, 180, 140), blase.TINTE, max(1, int(s * 0.07)))
    linie([(-1.15, 0.94), (1.1, 0.94)], w=max(1, int(s * 0.09)))
def _kronfrage(d, P, linie, s):                                                  # "Ist es dieses Jahr?" – die Krone mit Fragezeichen
    k = [(-1.05, 0.55), (-1.12, -0.30), (-0.72, 0.08), (-0.42, -0.50), (-0.12, 0.08), (0.28, -0.30), (0.21, 0.55)]; d.polygon([P(*q) for q in k], fill=blase.BERN); linie(k + k[:1], w=max(1, int(s * 0.10)))
    w = max(2, int(s * 0.2)); c = P(0.80, -0.36); r = 0.34 * s; d.arc((c[0] - r, c[1] - r, c[0] + r, c[1] + r), 180, 90, fill=blase.ROT, width=w); linie([(0.80, -0.02), (0.80, 0.24)], blase.ROT, w)
    _kr(d, P, 0.80, 0.62, 0.11, s, blase.ROT)
blase.EXTRA.update(brot=_brot, traube=_traube, rolle=_rolle, zion=_zion, loewe=_loewe, esel=_esel, tempel=_tempel, joch=_joch, tor=_tor, pyramide=_pyramide, pflug=_pflug,
                   waage=_waage, muenze=_muenze, taube=_taube, hirte=_hirte, quelle=_quelle, baum=_baum, kronfrage=_kronfrage)
# (Zeit von, bis, Symbol, Form, Seite, Wunschort des Kopfes im Bild) – aufs Wort: celebrating (205) · waiting for someone God has promised (210–212) ·
# the Messiah (215.8) · set his people free (219) · Egypt (220.9) · thousands ask the same thing: is this the year (224–228) · the fuel (230) · occupied (232.9)
BL_G = 1.2                                                                         # Groesse der Blasen (Runde 3: 2.2) – bleibt beim Ein-/Ausblenden gleich
BLASEN = [(203.3, 206.6, "brot", "sprech", "l", (620, 660)), (204.2, 207.6, "traube", "sprech", "r", (1180, 780)), (205.3, 208.6, "harfe", "gedanke", "l", (900, 580)), (206.4, 209.6, "palme", "sprech", "r", (1480, 660)),
          (208.4, 211.6, "rolle", "gedanke", "l", (430, 760)), (209.6, 212.8, "stern", "gedanke", "r", (1040, 700)), (210.6, 213.8, "zion", "gedanke", "l", (700, 880)), (211.6, 214.6, "stab", "gedanke", "r", (1380, 840)),
          (212.4, 215.4, "hirte", "gedanke", "l", (560, 610)), (213.4, 216.4, "quelle", "gedanke", "r", (1620, 700)),
          (214.6, 218.0, "horn", "gedanke", "l", (980, 560)), (215.0, 218.4, "krone", "gedanke", "r", (1260, 660)), (215.8, 219.0, "loewe", "gedanke", "l", (760, 740)), (216.6, 219.8, "esel", "gedanke", "r", (1560, 800)),
          (217.2, 220.4, "tempel", "gedanke", "l", (1080, 900)),
          (218.4, 221.6, "kette", "sprech", "r", (1340, 560)), (219.2, 222.4, "joch", "gedanke", "l", (640, 580)), (220.0, 223.2, "tor", "gedanke", "r", (1700, 640)), (220.6, 223.8, "pyramide", "gedanke", "l", (900, 700)),
          (221.4, 224.6, "meer", "gedanke", "r", (1240, 820)),
          (223.4, 226.8, "thron", "gedanke", "l", (520, 740)), (224.2, 228.8, "kronfrage", "gedanke", "r", (1500, 720)), (224.8, 229.0, "frage", "gedanke", "l", (760, 600)), (225.4, 229.2, "frage", "gedanke", "r", (1100, 640)),
          (226.0, 229.4, "kronfrage", "gedanke", "l", (980, 860)), (226.6, 229.6, "frage", "gedanke", "r", (1360, 900)), (227.2, 229.8, "thron", "gedanke", "l", (1240, 520)), (227.6, 229.8, "frage", "gedanke", "l", (330, 620)),
          (229.9, 232.8, "waage", "gedanke", "l", (640, 720)), (230.5, 233.4, "baum", "gedanke", "r", (1180, 600)), (231.1, 234.0, "taube", "gedanke", "l", (900, 860)), (231.7, 234.5, "muenze", "sprech", "r", (1440, 700)),
          (232.3, 235.0, "helm", "sprech", "l", (420, 640)), (232.9, 235.4, "pflug", "gedanke", "r", (1040, 740))]

def _blase(o, cam, p3, sym, a, seite, form, gross=BL_G):
    """Blase mit der Spitze knapp ueber dem Kopfpunkt p3. Die Kachel hat IMMER dieselbe Groesse (nur die Deckkraft blendet) und wird auf
    Bruchteile eines Bildpunkts genau eingesetzt: sie gleitet mit der Menge mit (kein Springen um ganze Pixel, kein Klemmen am Rand)."""
    if a <= 0.01: return
    q = cam.px(p3)
    if q is None: return
    im, (ax, ay) = blase._kachel(sym, seite, gross, form); blase.einsetzen(o, im, q[0] - ax / drei.QS, q[1] - 4 - ay / drei.QS, min(1.0, float(a)))

# ---- Marktvolk (Runde 5): Kaeufer zwischen Staenden, Kaefigen und Pferchen ----
# Die Grundmenge (stadt.menge) laesst den Streifen der Kaefige und Pferche vor der Koenigshalle frei (47–62 m vor der Suedmauer): dort stand niemand.
# marktvolk() liefert die fehlenden Menschen in Weltkoordinaten; Marktvolk(W) zeichnet sie als Klotzfiguren wie die uebrige Menge (samt Lichtern).
# k05/k06: "import k03_einsatz as K3; self.markt = K3.Marktvolk(W)" und je Bild nach W.bild(...): self.markt.draw(hell, vk, dk, lichter).
def marktvolk(seed=31):
    """-> (xy [n,2] Welt, art [n]): 0 = Schlange am Wechslertisch, 1 = an den Taubenkaefigen, 2 = am Pferchzaun, 3 = bei den Rindern, 4 = in den Gaengen."""
    r = np.random.default_rng(seed); Rs, L = kante(stadt.SW, stadt.SO); X = []; Y = []; A = []
    def dazu(x, y, a): X.extend(np.atleast_1d(x)); Y.extend(np.atleast_1d(y)); A.extend([a] * len(np.atleast_1d(x)))
    pf = [(x0, 53.0, x0 + 9.0, 60.0) for x0 in np.arange(52, L - 60, 31.0)]; kf = [(x0 - 0.6, 49.0, x0 + 3.6, 51.6) for x0 in np.arange(40, L - 50, 31.0)]
    rd = [(x0 + q, w) for x0 in np.arange(52, L - 60, 31.0) for q, w in ((12.0, 56.0), (14.6, 57.5))]
    for x in np.arange(34, L - 34, 4.4):                                             # Schlangen an den Tischen der vorderen Reihe (nach Norden, leicht schief)
        if r.random() < 0.42:
            m = int(r.integers(3, 7)); dazu(x + r.normal(0, 0.18, m) + np.arange(m) * r.normal(0, 0.12), 46.1 + 0.62 * np.arange(m) + r.normal(0, 0.08, m), 0)
    for (a0, b0, a1, b1) in kf:                                                      # Kaeufer vor den Taubenkaefigen (Halbkreis nach Norden)
        m = int(r.integers(5, 9)); w = r.uniform(0.15, 2.99, m); dazu((a0 + a1) / 2 + np.cos(w) * r.uniform(2.6, 4.2, m), b1 - 0.9 + np.sin(w) * r.uniform(1.2, 2.6, m), 1)
    for (a0, b0, a1, b1) in pf:                                                      # am Zaun der Schafpferche, ringsum
        m = int(r.integers(10, 16)); u = r.uniform(0, 2 * (a1 - a0) + 2 * (b1 - b0), m); d = r.uniform(0.45, 1.1, m)
        for ui, di in zip(u, d):
            if ui < a1 - a0: dazu(a0 + ui, b0 - di, 2)
            elif ui < (a1 - a0) + (b1 - b0): dazu(a1 + di, b0 + ui - (a1 - a0), 2)
            elif ui < 2 * (a1 - a0) + (b1 - b0): dazu(a0 + ui - (a1 - a0) - (b1 - b0), b1 + di, 2)
            else: dazu(a0 - di, b0 + ui - 2 * (a1 - a0) - (b1 - b0), 2)
    for (cx, cy) in rd:                                                              # bei den Rindern: Haendler und zwei, drei Kaeufer
        m = int(r.integers(2, 5)); w = r.uniform(0, 6.283, m); dazu(cx + np.cos(w) * r.uniform(2.3, 3.2, m), cy + np.sin(w) * r.uniform(2.3, 3.2, m), 3)
    n = 900; gx = r.uniform(30, L - 30, n); gy = r.uniform(47.2, 62.5, n)             # Gaenge: locker verteilt, kleine Gruppen
    gx = gx + r.normal(0, 0.5, n); gy = gy + r.normal(0, 0.4, n)
    dazu(gx, gy, 4); X = np.array(X, float); Y = np.array(Y, float); A = np.array(A)
    ok = np.ones(len(X), bool)
    for (a0, b0, a1, b1) in pf: ok &= ~((X > a0 - 0.4) & (X < a1 + 0.4) & (Y > b0 - 0.4) & (Y < b1 + 0.4))
    for (a0, b0, a1, b1) in kf: ok &= ~((X > a0 - 0.5) & (X < a1 + 0.5) & (Y > b0 - 0.3) & (Y < b1 + 0.5))
    for (cx, cy) in rd: ok &= np.hypot(X - cx, Y - cy) > 2.0
    ok &= ~((A == 4) & (r.random(len(X)) > 0.62)); X, Y, A = X[ok], Y[ok], A[ok]
    keep = np.ones(len(X), bool); zell = {}                                          # niemand steht in einem anderen (0,55 m Mindestabstand)
    for i in np.argsort(A, kind="stable"):
        c = (int(X[i] / 0.55), int(Y[i] / 0.55)); nb = [zell.get((c[0] + dx, c[1] + dy)) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
        if any(j is not None and math.hypot(X[i] - X[j], Y[i] - Y[j]) < 0.55 for j in nb): keep[i] = False
        else: zell[c] = i
    X, Y, A = X[keep], Y[keep], A[keep]; wx, wy = Rs.P(X, Y); return np.stack([wx, wy], 1), A

class Marktvolk:
    """Die Menschen aus marktvolk() als Klotzfiguren (wie stadt.figuren) und ihre Lichter. draw() NACH W.bild(...) aufrufen."""
    def __init__(self, W, seed=31):
        self.W = W; R = W.R; self.xy, self.art = marktvolk(seed); v = self.xy; n = len(v)
        g = drei.Geo() if hasattr(drei, "Geo") else stadt.Geo(); stadt.figuren(g, v[:, 0], v[:, 1], np.full(n, HOF), np.random.default_rng(seed + 1)); self.m = R.mesh(g)
        g = drei.Geo() if hasattr(drei, "Geo") else stadt.Geo(); stadt.kisten(g, v[:, 0], v[:, 1], 0.13, 0.13, 0.0, HOF + 1.95, HOF + 2.2, (1.0, 0.74, 0.34), 3.0); self.m_li = R.mesh(g)
    def draw(self, hell, vk=1.0, dk=1.0, lichter=0.0):
        R = self.W.R; hell(vk); R.draw(self.m, emis=1.0 + 0.5 * (1 - dk) * vk)
        if lichter > 0: hell(1.0); R.draw(self.m_li, emis=lichter)
        hell(dk)

class Zuhause:
    """Kaiphas zu Hause (Lupe unten links bei "the first reports came from Galilee"): Steinhaus der Oberstadt – Plattenboden, dicke verputzte Mauern,
    Wandnischen mit Oellampe und Krug, Tisch mit Schriftrolle, Lampenstaender (warmes Punktlicht mit Schatten). Die Tuer geht auf, ein Bote GEHT
    herein und bleibt vor dem Tisch stehen; Kaiphas sitzt und dreht den Kopf erst zur Tuer, dann zum Boten. Eigenes Modell hoch ueber der Stadt.
    z = Zuhause(W); im = z.bild(ta)  (VOR W.bild aufrufen);  Zuhause.zeige(o, im, alpha)  – k04 fuehrt das weiter (ta laeuft dort weiter).
    Annahme: Einrichtung frei gestaltet nach den Haeusern des Herodianischen Viertels (Steinboden, Nischen, niedrige Moebel); kein Fund belegt dieses Zimmer."""
    T0 = 247.5; O = (0.0, 0.0, 3000.0); MITTE = (300, 800); RAD = 205
    def __init__(self, W):
        I = innen; self.W = W; R = self.R = W.R
        g = I.raum(5.6, 4.6, 3.0, wand=(0.80, 0.75, 0.64), boden=(0.56, 0.52, 0.46), offen=("s", "e"), tuer=("n", 4.5, 1.0, 2.1), blatt=False,
                   nischen=[("w", 3.55, 0.5, 1.15, 1.70), ("n", 1.5, 0.6, 1.10, 1.75), ("n", 2.9, 0.5, 1.15, 1.70)])
        self.angel = g.tuer; self.m_blatt = R.mesh(I.tuer_antik(1.0 - 0.024, 2.1 - 0.045))
        I.put(g, I.rug(2.7, 1.9, (0.48, 0.20, 0.17)), 2.0, 2.45, 0.0, 0)
        I.put(g, I.table(1.5, 0.8, 0.62, col=(0.36, 0.25, 0.15)), 1.9, 2.5, 0, 0); I.put(g, I.paper(0.24, 0.46, (0.90, 0.84, 0.66)), 1.9, 2.5, 0.63, 0.3)
        for dy in (-0.26, 0.26): I.capsule(g, (1.9 - 0.1, 2.5 + dy, 0.65), (1.9 + 0.1, 2.5 + dy + 0.03, 0.65), 0.03, 0.03, (0.80, 0.72, 0.52))                     # Rollenstaebe
        tl = I.oellampe(); I.put(g, tl, 2.32, 2.24, 0.62, 2.4); I.put(g, I.becher(), 1.62, 2.76, 0.62)
        I.put(g, I.chair((0.36, 0.25, 0.15)), 1.05, 2.5, 0, 0)
        st = I.lampenstaender(1.30); I.put(g, st, 0.62, 3.95); self.lampe = (0.62 + st.flamme[0], 3.95, st.flamme[2])
        nl = I.oellampe(); n0, n1, n2 = g.nischen; I.put(g, nl, n0[0], n0[1], n0[2], 0.0); self.l_n = (n0[0] + 0.08, n0[1], n0[2] + 0.06)
        I.put(g, I.krug(0.36), n1[0], n1[1] - 0.02, n1[2]); I.put(g, I.schale(0.13, "feigen"), n2[0], n2[1] - 0.02, n2[2]); self.l_t = (2.32, 2.24, 0.70)
        I.put(g, I.tisch_niedrig(0.7, 0.36), 4.75, 1.15); I.put(g, I.krug(0.34), 4.75, 1.22, 0.36); I.put(g, I.schale(0.15, "trauben"), 4.62, 0.98, 0.36)
        I.put(g, I.crate(0.9, 0.45, 0.42, (0.40, 0.29, 0.17)), 0.55, 1.0, 0, math.pi / 2)                                                                    # Truhe an der Westwand
        I._kasten(g, (3.2, 5.9, -0.02), (5.8, 6.0, 2.9), (0.86, 0.80, 0.68), 0.9); I._kasten(g, (3.2, 4.99, -0.10), (5.8, 5.9, 0.0), (0.66, 0.61, 0.53), 0.5)   # vor der Tuer: heller Hof (Tageslicht)
        self.m_raum = R.mesh(g); self._k = {}
        kl = dict(kopf=(0.62, 0.52, 0.38), kopfart="tuch", guertel=(0.30, 0.22, 0.15), ueberwurf=(0.46, 0.36, 0.26), sandalen=(0.30, 0.20, 0.13))
        self.bote = KG.Geher(W, lambda ph: KG.gewandfigur(1.70, (0.62, 0.52, 0.40), walk=ph, **kl), n=12,
                             steh=KG.gewandfigur(1.70, (0.62, 0.52, 0.40), arms=((0.9, 1.1), (0.25, 0.5)), nod=0.14, **kl))
        self.weg = np.array([(4.5, 5.7), (4.5, 4.1), (4.2, 3.15), (3.3, 2.62)])
    def _kaiphas(self, turn):
        k = int(round(turn / 0.025))
        if k not in self._k: self._k[k] = self.R.mesh(KG.kaiphas_figur(nod=0.05, turn=k * 0.025, sitz=0.46))
        return self._k[k]
    def bild(self, ta):
        R = self.R; O = self.O; I = innen; u = ta - self.T0; env, li = dict(R.env), list(R.lights); wo = lambda p: (O[0] + p[0], O[1] + p[1], O[2] + p[2])
        R.env = dict(sunDir=(0.45, -0.55, 0.70), sunCol=(0.70, 0.63, 0.54), skyCol=(0.29, 0.28, 0.28), gndCol=(0.13, 0.115, 0.10), fogCol=(0.030, 0.034, 0.050), zenith=(0.030, 0.034, 0.050), stars=0.0)
        cam = drei.Cam((O[0] + 3.0, O[1] + 2.8, O[2] + 0.95), 8.0, 322, 15, 30)
        Lw = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.weg, axis=0), axis=1))]); L = float(Lw[-1])
        s = 1.25 * max(0.0, u - 0.45); s = min(s, L); q, w = KG.auf_weg(self.weg, s); da = s >= L - 0.02                           # Bote: tritt ein, bleibt vor dem Tisch stehen
        if da: w = math.atan2(2.5 - q[1], 1.2 - q[0])
        elif s > L - 0.8: w0 = math.atan2(2.5 - q[1], 1.2 - q[0]); k_ = ease((s - (L - 0.8)) / 0.8); w = w + ((w0 - w + math.pi) % (2 * math.pi) - math.pi) * k_
        auf = 1.85 * ease(ramp(u, 0.0, 0.7)); ax, ay, aw = self.angel; Mb = I.place(O[0] + ax, O[1] + ay, O[2] + 0.03, aw - auf)   # Tuer schwingt nach innen auf
        tn = 0.62 * ease(ramp(u, 0.25, 1.1)) * (1 - 0.72 * ease(ramp(s, L - 1.6, L)))                                              # Kopf erst zur Tuer, dann zum Boten vor dem Tisch
        mk = self._kaiphas(tn); Mk = I.place(O[0] + 1.05, O[1] + 2.5, O[2], 0.0)
        R.lights = [I.oellicht(wo(self.lampe), ta, 0.75, 8.0), I.oellicht(wo(self.l_t), ta, 0.28, 3.5, nr=1), I.oellicht(wo(self.l_n), ta, 0.30, 3.0, nr=2)]
        R.shadow(R.lights[0][0], [(self.m_raum, I.tr(*O)), (mk, Mk)], soft=0.06); R.begin(cam, fog=0.0, innen=True)
        R.draw(self.m_raum, M=I.tr(*O)); R.draw(self.m_blatt, M=Mb)
        self.bote.draw(O[0] + q[0], O[1] + q[1], O[2], w, s, stehend=da); R.draw(mk, M=Mk)
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.shadow(None); R.env, R.lights = env, li; h, w_ = a.shape[:2]; x0 = (w_ - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())
    @classmethod
    def zeige(cls, o, im, alpha):
        KG.lupe(o, im, cls.MITTE, cls.RAD, None, alpha, AMBER, "CAIAPHAS", "at home · news from the north", seite="r")

class Szene:
    name = "k03"; DUR = A1 - A0; out = "k03_einsatz.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; T = Wt.T; self.kp = kp = Wt.kp
        N, Ln = kante(NW, NO); self.N = N; FE = HOF + 10.0; HA = FE + 40 * ELLE
        ek = [(-6, 0.5), (114, 0.5), (114, 45), (-6, 45)]
        self.l_ant = R.lines([np.array([[*N.P(x, y), z] for x, y in ek + ek[:1]]) for z in (HA + 0.4, HOF + 0.5)] + [np.array([[*N.P(x, y), HOF + 0.5], [*N.P(x, y), HA + 0.4]]) for x, y in ek])
        self.ant = (*N.P(54, 22), HA + 6)
        # "Rome comes": rote Marken stroemen aus der Antonia (Treppen an der Nordhalle) in den Hof
        r = np.random.default_rng(5); n = 520; self.nr = n; k = r.choice(len(S.volk), n, replace=False); self.ziel = S.volk[k]
        sx = r.uniform(15, 95, n); self.start = np.stack(N.P(sx, np.full(n, -19.0)), 1)
        d = np.linalg.norm(self.ziel - self.start, axis=1); self.verz = 0.2 + 3.2 * (d / d.max()) + r.uniform(0, 0.5, n)
        self.rote = KG.Punkte(Wt, n)
        # "they take the temple": innerer Bezirk und Heiligtum rot umrissen
        iz = [(-36, -55), (172, -55), (172, 55), (-36, 55)]
        self.l_tmp = R.lines([np.array([[*T.P(x, y), HOF + 1.2] for x, y in iz + iz[:1]])])
        d_ = S.sold[:, :2] - np.array(T.P(215, -125)); self.sold_o = S.sold[int(np.argmin(np.hypot(d_[:, 0], d_[:, 1])))]     # ein Soldat auf der Osthalle (Schild OCCUPATION)
        self.menge = (*T.P(150, -120), HOF + 3)
        self.blau = KG.Punkte(Wt, 1); self.nord = (-60.0, 2500.0, float(S.G.h(-60, 2500)) + 20); self.l_blau = R.lines([np.array([[-60.0, 2500.0, self.nord[2] + h] for h in (0, 120, 240, 360)])])
        B = 30 * ELLE; HS = 25 * ELLE; rg = []                                               # roter Ring: Dachkanten der Hallen (wie k01)
        for a_, b_ in [(NO, NW), (NW, stadt.SW), (stadt.SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        self.heim = Zuhause(Wt); self._med = None
        self.markt = Marktvolk(Wt)
        self.bl = []; rr = np.random.default_rng(11); V = S.volk[rr.choice(len(S.volk), min(len(S.volk), 6000), replace=False)]; besetzt = []
        V = V[[Wt.im_hof(x, y) for x, y in V]]
        def frei(p3, b0, b1):                                                                # keine zwei Blasen uebereinander, solange beide stehen
            for (c0_, c1_, p_, *_r) in self.bl:
                t0, t1 = max(b0, c0_), min(b1, c1_)
                if t1 <= t0: continue
                for tt in (t0, t1):
                    k_ = self.kamera(tt); q1, q2 = k_.px(p3), k_.px(p_)
                    if q1 is not None and q2 is not None and abs(q1[0] - q2[0]) < 150 * BL_G and abs(q1[1] - q2[1]) < 112 * BL_G: return False
            return True
        for (b0, b1, sym, form, seite, ziel) in BLASEN:                                       # je Blase EIN Mensch der Menge, nah an der Kamera, der die ganze Zeit im Bild bleibt
            b1 = b1 + (0.9 if b1 < 223.5 else 0.5 if b0 > 229.7 else 0.0)                    # 3 bis 4 Blasen stehen zugleich; bei "is this the year" mehr
            cm = self.kamera((b0 + b1) / 2); c0, c1 = self.kamera(b0), self.kamera(b1); kand = []
            dd = np.linalg.norm(np.c_[V, np.full(len(V), HOF + 1.8)] - cm.eye, axis=1)
            for i in np.where((dd > 52) & (dd < 135))[0]:
                if i in besetzt: continue
                p3 = (V[i, 0], V[i, 1], HOF + 1.95); q = cm.px(p3)
                if q is not None: kand.append((math.hypot(q[0] - ziel[0], q[1] - ziel[1]), i, p3))
            for (e, i, p3) in sorted(kand)[:400]:
                qa, qb = c0.px(p3), c1.px(p3)
                if qa is None or qb is None or not all(90 < z_[0] < 1830 and 330 < z_[1] < 1050 for z_ in (qa, qb)): continue
                if (b0 < 222.0 and b1 > 214.6 and max(qa[1], qb[1]) > 880 and min(qa[0], qb[0]) < 640) or not frei(p3, b0, b1): continue      # nicht ueber der Tafel MESSIAH
                besetzt.append(i); self.bl.append((b0, b1, p3, sym, form, seite)); break
        self.denker = KG.Punkte(Wt, len(self.bl), figur=True)
        Rs, Ls = kante(stadt.SW, stadt.SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)])); self.l_ring = R.lines(rg)

    def medaillons(self):
        """Die drei Vorgaenger als Figuren (Priesterweiss, verschieden alt), einmal gerendert: runde Bildchen fuer die Zeitleiste."""
        if self._med is None:
            R = self.R; env = dict(R.env); self._med = []; O = (40.0, 0.0, 3000.0)
            wand = innen.room(3.0, 2.0, 3.0, wall=(0.55, 0.52, 0.47), floor=(0.40, 0.37, 0.33), open_=("s", "e", "w"), pattern=None); mw = R.mesh(wand)
            for (h, bart, haut, turn) in ((1.70, (0.66, 0.64, 0.62), (0.30, 0.40, 0.58), 0.25), (1.78, (0.20, 0.16, 0.13), (0.56, 0.24, 0.20), -0.2), (1.66, (0.42, 0.31, 0.22), (0.26, 0.44, 0.36), 0.1)):
                f = KG.kaiphas_figur(nod=0.0, turn=turn, bart=bart, guertel=haut, saum=haut); h = 1.74; m = R.mesh(f)
                R.env = dict(sunDir=(0.35, -0.75, 0.55), sunCol=(1.05, 0.95, 0.82), skyCol=(0.34, 0.33, 0.34), gndCol=(0.16, 0.14, 0.13), fogCol=(0.04, 0.05, 0.08), zenith=(0.04, 0.05, 0.08), stars=0.0)
                R.begin(drei.Cam((O[0] + 1.5, O[1] + 1.2, O[2] + h * 0.84), 2.3, 8, 2, 24), fog=0.0); R.draw(mw, M=innen.tr(*O)); R.draw(m, M=innen.place(O[0] + 1.5, O[1] + 1.2, O[2], -math.pi / 2))
                a = R.end(None, bloom=0.2, thr=1.0, vig=0.0); hh, ww = a.shape[:2]; x0 = (ww - hh) // 2; self._med.append(Image.fromarray(a[:, x0:x0 + hh].copy()))
            R.env = env
        return self._med

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2); T = self.W.T
        def au(x, y, h): return (*T.P(x, y), HOF + h)
        return KG.fahrt([(164.5, (-682, -372, 46, 400, 322, 40, 36)), (170.0, (kz[0] - 20, kz[1] + 10, kz[2] + 6, 330, 340, 33, 36)), (174.4, (40, 70, 46, 600, 350, 37, 36)), (181.6, (40, 76, 46, 620, 356, 38, 36)),
                         (190.6, (40, 10, 42, 640, 415, 50, 36)), (195.8, (40, 0, 42, 600, 432, 52, 36)), (198.8, (*T.P(60, -125), HOF, 270, 440, 30, 37)),
                         (201.5, KG.blick(au(-95, -125, 48), 443, 15, fov=38)), (214.0, KG.blick(au(-40, -125, 38), 444, 12, fov=38)), (228.5, KG.blick(au(25, -125, 38), 444, 12, fov=38)),
                         (237.2, KG.blick(au(45, -125, 42), 442, 13, fov=38)), (240.6, (60, -40, 50, 330, 404, 24, 36)), (244.0, (0, 500, 40, 1500, 364, 16, 34)), (249.2, (0, 560, 40, 1650, 360, 18, 34))], ta)

    UEB = 1.3                                                                                # Anschluss an k02: so lange blendet dessen Schlussbild (Protest vor dem Palast) weich aus

    def _k02(self):
        """k02 auf DERSELBEN Welt (nur fuer die ersten 1,3 s; erst bauen, wenn ein solches Bild verlangt wird). k02 ersetzt beim Aufbau
        KG.licht_misch/KG.himmel – die werden danach zurueckgesetzt (am k02-Ende wirken sie ohnehin nicht)."""
        if getattr(self, "k2", None) is None:
            import k02_damals as K2
            w0, l0, h0 = KG.Welt, KG.licht_misch, KG.himmel; KG.Welt = lambda *a_, **k_: self.W
            try: self.k2 = K2.Szene(); self.k2.brauch("protest")
            finally: KG.Welt, KG.licht_misch, KG.himmel = w0, l0, h0
        return self.k2

    def frame(self, t):
        ta = A0 + t
        if ta >= A0 + self.UEB: return self._frame(t, None)
        u = ease(ramp(ta, A0 + 0.15, A0 + self.UEB)); A = self._frame(t, self._k02())         # erstes Bild = Schlussbild von k02, dann weiche Ueberblendung
        if u <= 0: return A
        B = self._frame(t, None); return np.clip(np.asarray(A, np.float32) * (1 - u) + np.asarray(B, np.float32) * u + 0.5, 0, 255).astype(np.asarray(A).dtype)

    def _frame(self, t, k2):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp
        cam = self.kamera(ta)
        ww = pulse(ta, 170.6, 181.9, 0.8, 0.6)                                              # die Rechnung: "if a revolt breaks out … Rome comes"
        ruhe = ramp(ta, 239.1, 242.5)                                                        # "all that's missing …": nur noch ein Hauch ruhiger – es bleibt heller Tag (6. Runde: wirkte wie Nacht)
        dk = 1.0 - 0.45 * ww - 0.04 * ruhe - 0.3 * pulse(ta, 190.9, 196.4, 0.8, 0.8); tot = ramp(ta, 175.0, 176.4)
        li = max(pulse(ta, 169.3, 181.5, 0.8, 0.4) * (1 - tot), pulse(ta, 190.9, 242.2, 0.8, 2.6) * 0.9)
        vk = (1.0 - 0.6 * tot * ww) * (1.0 - 0.10 * ruhe)
        sold = max(ww, pulse(ta, 190.9, 196.6, 0.5, 0.8), pulse(ta, 232.6, 239.0, 0.3, 0.8))
        aL = max(pulse(ta, 167.6, 170.8, 0.5, 0.5), pulse(ta, 177.9, 181.6, 0.4, 0.4)); L1 = None
        aT = pulse(ta, 182.0, 190.6, 0.35, 0.5); aK = aT * ramp(ta, 185.5, 185.9); aH = ramp(ta, 247.6, 248.2); LH = None
        if aL > 0 or aK > 0: L1 = Wt.kaiphas_lupe(t, seite=128, el=8, dist=7.6)
        if aT > 0: self.medaillons()
        if aH > 0: LH = self.heim.bild(ta)
        hell = Wt.bild(cam, t, dk=dk, vk=vk, sold=sold, lichter=li)
        if k2 is None: self.markt.draw(hell, vk, dk, li)
        else:                                                                                # wie k02 bei 164,5: Menge vor dem Palast, die Getroffenen am Boden, rote Marken
            k2.protest(A1K2, hell, False); rot = k2.pr_rot & (A1K2 >= k2.pr_t)
            if rot.any(): k2.p_pr.draw(k2.pr[rot], np.where(rot, 1.3 + 1.3 * np.clip(1 - (A1K2 - k2.pr_t) / 0.8, 0, 1), 0.0)[rot], np.array([[1.0, 0.20, 0.14]]), emis=0.6)
        if ww > 0 and ta >= 171.3:                                                           # rote Marken aus der Antonia
            u = np.clip((ta - 171.4 - self.verz) / 2.6, 0, 1); u = u * u * (3 - 2 * u); P = self.start + (self.ziel - self.start) * u[:, None]
            hell(1.0); self.rote.draw(np.concatenate([P, np.full((self.nr, 1), HOF + 0.3)], 1), 2.6 * (u > 0) * ww, (1.0, 0.22, 0.17), emis=ww)
            R.line(self.l_ant, ROT, 2.8, ww * ramp(ta, 171.2, 171.6), emis=2.4, depth="vorn", vor=0.01)
            R.line(self.l_tmp, ROT, 4.0, ww, emis=2.6, to=ramp(ta, 176.5, 177.3), depth="vorn", vor=0.01)
        a = max(pulse(ta, 167.2, 170.8, 0.4, 0.6), pulse(ta, 185.5, 190.4, 0.4, 0.4), pulse(ta, 199.0, 202.5, 0.5, 0.8)); R.line(Wt.l_kp, BERN, 2.8, a, emis=2.2, depth="vorn", vor=0.02)
        a = pulse(ta, 177.9, 181.6, 0.3, 0.5); R.line(Wt.l_kp, ROT, 3.2, a, emis=2.4, depth="vorn", vor=0.02)
        a = ramp(ta, 243.9, 244.5)
        if a > 0:
            hell(1.0); self.blau.draw([self.nord], 30.0 * a * (1 + 0.12 * math.sin(ta * 5)), KG.BLAU, emis=2.0)
            R.line(self.l_blau, KG.BLAU, 3.0, 0.8 * a, emis=3.0, depth="vorn", vor=0.3)
        R.line(self.l_ring, ROT, 3.0, 0.9 * pulse(ta, 191.2, 196.6, 0.6, 0.8), emis=2.4, depth="vorn", vor=0.01)
        akt = [(pulse(ta, b0, b1, 0.35, 0.45), p) for (b0, b1, p, *_r) in self.bl if b0 < ta < b1]                                  # wer gerade denkt/spricht, leuchtet bernsteinfarben (Blase gehoert zu IHM)
        if akt: hell(1.0); self.denker.draw([(p[0], p[1], HOF + 0.02) for _, p in akt], [1.5 * (0.9 + 0.1 * a_) for a_, _ in akt], BERN, emis=2.6, alpha=1.0)
        hell(dk); Wt.schluss(cam, t)

        o = Overlay(cam); kk = (kp[0], kp[1], kp[2] + 2.0)
        if L1 is not None and aL > 0:
            weg = ramp(ta, 180.2, 180.6); m = (1480, 600)
            KG.lupe(o, L1, m, 185, o.cam.px(kk), aL, RED if ta > 177 else AMBER, "CAIAPHAS", None, seite="u")
            if weg > 0:
                for s_ in (1, -1): KG.strich(o, [(m[0] - 131, m[1] - 131 * s_), (m[0] + 131, m[1] + 131 * s_)], weg, RED, 7.0, aL)
        KG.schild(o, self.ant, "ANTONIA FORTRESS", ww * pulse(ta, 171.4, 176.3, 0.3, 0.4), dx=-90, dy=-70, size=28, fill=RED, sub="Roman garrison")
        # drei Vorgaenger: Zeitleiste AD 15–36 (Josephus, Ant. 18.33–35: der Praefekt Valerius Gratus setzt in drei Jahren drei Hohepriester ab)
        a = aT
        if a > 0:
            x0, x1, y0 = 260, 1660, 536; yk = y0 + 70 + 3 * 76 + 44; ya = yk + 84
            o.plate((x0 - 60, y0 - 46, x1 + 60, ya + 96), 0.94 * a); X = lambda j: x0 + 40 + (j - 15) * (x1 - x0 - 80) / 21.0
            o.text((x0 - 30, y0 - 22), "HIGH PRIESTS IN JERUSALEM", "Inter-Bold.otf", 30, TEXT, a, "l", 2.5, shadow=False)
            o.text((x0 + 500, y0 - 19), "appointed and removed by the Roman governor", "Inter-Bold.otf", 23, RED, a, "l", 0.8, shadow=False)
            o.line([(X(15), ya), (X(36), ya)], TEXT_DIM, 1.5, a * 0.8)
            for j in (15, 18, 20, 25, 30, 36):
                o.line([(X(j), ya - 5), (X(j), ya + 5)], TEXT_DIM, 1.5, a * 0.8); o.text((X(j), ya + 10), f"AD {j}", "Inter-Medium.otf", 21, TEXT_DIM, a, "m", 1.0, shadow=False)
            for i, (nm, j0, t0) in enumerate((("ISHMAEL", 15, 182.5), ("ELEAZAR", 16, 183.2), ("SIMON", 17, 183.9))):
                b = a * ramp(ta, t0, t0 + 0.3); yy = y0 + 70 + i * 76; mx = X(j0 + 1) + 54; ab = ramp(ta, t0 + 0.75, t0 + 1.0)
                o.line([(X(j0) + 3, yy), (X(j0 + 1) - 3, yy)], TEXT, 20, b * 0.9); o.line([(X(j0 + 1) - 3, yy - 16), (X(j0 + 1) - 3, yy + 16)], RED, 5, b)
                KG.lupe(o, self._med[i], (mx, yy), 35, None, b, RED if ab > 0.5 else TEXT_DIM)                                   # die Person; rot durchgestrichen = abgesetzt
                KG.strich(o, [(mx - 25, yy + 25), (mx + 25, yy - 25)], ab, RED, 5.0, b)
                o.text((mx + 52, yy - 17), nm, "Inter-Bold.otf", 25, TEXT, b, "l", 1.5, shadow=False); o.text((mx + 66 + 20 * len(nm), yy - 15), "≈ 1 year", "Inter-Medium.otf", 22, TEXT_DIM, b, "l", 0.5, shadow=False)
            g_ = ease(ramp(ta, 185.6, 187.4)); b = aK; yy = yk; mk = (X(36) - 60, yk - 150)
            if b > 0:
                o.line([(X(18) + 3, yy), (X(18) + 3 + (X(36) - X(18) - 6) * max(g_, 0.02), yy)], AMBER, 24, b)
                o.line([(mk[0], mk[1] + 80), (mk[0], yy - 12)], AMBER, 2.5, b); KG.lupe(o, L1, mk, 80, o.cam.px(kk), b, AMBER)                                                                   # derselbe Kaiphas, der unten im Hof steht (Linie dorthin)
                o.text((X(18) + 8, yy + 22), "CAIAPHAS", "Inter-Bold.otf", 30, AMBER, b, "l", 2.0, shadow=False)
                o.text((X(36), yy + 24), "18 YEARS", "Inter-Bold.otf", 26, AMBER, b * ramp(g_, 0.9, 1.0), "r", 1.0, shadow=False)
                c = a * ramp(ta, 187.5, 187.9); o.line([(X(30), yy - 24), (X(30), ya)], TEXT, 2.0, c); o.text((X(30), yy - 54), "NOW · AD 30", "Inter-Bold.otf", 22, TEXT, c, "m", 1.5, shadow=False)
            o.text((x0 - 30, ya + 56), "JOSEPHUS  ·  ANTIQUITIES 18.33–35  ·  YEARS APPROXIMATE", "Inter-Medium.otf", 18, TEXT_DIM, a * 0.85, "l", 2.0, shadow=False)
        for (b0, b1, p, sym, form, seite) in self.bl: _blase(o, cam, p, sym, pulse(ta, b0, b1, 0.35, 0.45), seite, form)
        KG.tafel(o, "MESSIAH", "Hebrew mashiach – “the anointed one”", pulse(ta, 214.9, 221.6, 0.35, 0.6))
        # drei Zutaten, aufs Wort
        KG.schild(o, (self.sold_o[0], self.sold_o[1], self.sold_o[2] + 2), "OCCUPATION", pulse(ta, 232.7, 239.2, 0.25, 0.6), dx=-150, dy=-120, size=32, fill=RED)
        a = pulse(ta, 234.5, 239.2, 0.25, 0.6); xm = KG.UX0 + 5 * KG.UDX
        if a > 0: o.plate((xm - 330, 196, xm + 44, 252), 0.9 * a); o.text((xm - 310, 208), "FESTIVAL OF FREEDOM", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5, shadow=False); o.line([(xm, 196), (xm, 172)], AMBER, 2.0, a)
        KG.schild(o, self.menge, "HOPE OF A KING", pulse(ta, 236.7, 239.2, 0.25, 0.6), dx=-170, dy=120, size=32, fill=AMBER)
        # Uebergabe an k04: Landkarte, nur Jerusalem
        ka = ramp(ta, 248.5, 249.1)
        if ka > 0:
            im, px = Wt.karte.bild(35.25, 32.25, 4.4); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            q = px(35.23, 31.78); o.dot(q, 6, AMBER, ka); o.text((q[0] + 14, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, ka, "l", 2.5)
        rot = max(pulse(ta, 222.6, 226.5, 0.3, 0.8), pulse(ta, 234.5, 236.5, 0.2, 0.6))                    # "every year at Passover" · "a festival of liberation"
        fr, f0 = 0.0, 0.0                                                                    # 6. Runde: die Frist kurz wieder zeigen – "doesn't know if he can hold it" · "and this year there is someone"
        for a0_, a1_ in ((199.4, 202.7), (242.8, 245.5)):
            if a0_ - 0.1 < ta < a1_ + 0.1: fr = pulse(ta, a0_, a1_, 0.3, 0.6); f0 = a0_
        sp = (1, 5, "4 DAYS", fr, ramp(ta, f0, f0 + 0.8)) if fr > 0 else None
        KG.uhr(o, 1, (1.0 - ka) * ramp(ta, A0 + 0.3, A0 + 1.3), marke=(5, "PASSOVER", 1.0), spanne=sp, rot=max(rot, 0.8 * fr))   # k02 endet ohne Uhr: sie blendet weich ein
        if LH is not None: Zuhause.zeige(o, LH, aH)                                          # "the first reports came from Galilee": Kaiphas zu Hause (k04 fuehrt das fort)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)

if __name__ == "__main__": run(Szene())
