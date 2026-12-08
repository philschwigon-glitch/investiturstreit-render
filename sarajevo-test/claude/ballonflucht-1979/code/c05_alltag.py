"""Alltag und Staatssicherheit (5:47-7:26 der Aufnahme), Fassung 2: eine ganze Stadt bei Nacht als Modell –
Altstadt, Neubauviertel, Fabrik, Kindergarten, Dienststelle der Staatssicherheit, Gefaengnis, die Grenze am Horizont.
Die Stadt ist ein Sinnbild (kein bestimmter Ort, Entfernungen gestaucht); Zahlen stehen nur dort, wo der Sprecher sie nennt."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c04_grenze import tower
import innen
import schnitt as SN

A0, A1 = 346.6, 445.9
T_LIFT = 443.2                                       # ab hier hebt die Kamera steil ab (Uebergang zu Part 2, statt Abblenden)
FH = 2.8
EST = (430.0, 0.0)                                   # Neubauviertel
BLOCKS = [(EST[0] + dx, dy, L, n) for dy, row in ((150, ((-75, 96, 5), (60, 84, 6))), (75, ((-90, 72, 5), (30, 108, 5))), (-5, ((-70, 108, 6), (70, 72, 5))),
                                                     (-85, ((-85, 84, 5), (45, 96, 6))), (-160, ((-60, 108, 5), (75, 60, 5)))) for dx, L, n in row] + \
         [(EST[0] + 190, 110, 36, 11), (EST[0] + 190, -40, 36, 11), (EST[0] + 190, -150, 36, 11)]
DEPTH = 12.0
KG = (EST[0] - 10, -238.0)                           # Kindergarten am Suedrand
FAB = (-470.0, 20.0)                                 # Fabrik
STASI = (150.0, 215.0)
JAIL = (-170.0, 360.0)
FENCE_Y = -1100.0
WARMC = np.array((1.0, 0.76, 0.42)); DARKC = np.array((0.045, 0.06, 0.10)); REDC = np.array((1.0, 0.16, 0.12))
AM = (1.0, 0.62, 0.18)
STREETS = [((-330, 0), (640, 0), 9), ((0, -300), (0, 300), 8), ((-200, 110), (640, 110), 6), ((-200, -110), (640, -110), 6), ((-110, -200), (-110, 300), 6),
           ((110, -200), (110, 300), 6), ((300, -260), (300, 200), 7), ((560, -220), (560, 200), 6), ((-330, -60), (-330, 120), 7), ((300, -200), (640, -200), 6),
           ((-170, 300), (150, 300), 6), ((0, -300), (0, -1000), 6)]

def gable(g, x, y, w, d, h, col, roof, rot=False):
    if rot: w, d = d, w
    g.box((x - w / 2, y - d / 2, 0), (x + w / 2, y + d / 2, h), col)
    if not rot:
        r = h + w * 0.42; P = np.array([[x - w / 2, y - d / 2, h], [x + w / 2, y - d / 2, h], [x + w / 2, y + d / 2, h], [x - w / 2, y + d / 2, h], [x, y - d / 2, r], [x, y + d / 2, r]])
        g.quads([P[[0, 4, 5, 3]], P[[1, 2, 5, 4]]], roof); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], col)
    else:
        r = h + d * 0.42; P = np.array([[x - w / 2, y - d / 2, h], [x + w / 2, y - d / 2, h], [x + w / 2, y + d / 2, h], [x - w / 2, y + d / 2, h], [x - w / 2, y, r], [x + w / 2, y, r]])
        g.quads([P[[0, 1, 5, 4]], P[[2, 3, 4, 5]]], roof); g.tris([P[[1, 2, 5]], P[[3, 0, 4]]], col)

def on_street(x, y, m=0.0):
    for (x0, y0), (x1, y1), w in STREETS:
        if min(x0, x1) - w / 2 - m < x < max(x0, x1) + w / 2 + m and min(y0, y1) - w / 2 - m < y < max(y0, y1) + w / 2 + m: return True
    return False

def town(rng):
    g = Geo(); small = []; lamps = []
    g.quads([[(-16000, -16000, 0), (16000, -16000, 0), (16000, 16000, 0), (-16000, 16000, 0)]], (0.13, 0.19, 0.17))
    for _ in range(260):                                                                   # Felder rings um die Stadt
        x, y = rng.uniform(-2600, 2600), rng.uniform(-1900, 2200); w, d = rng.uniform(90, 260), rng.uniform(70, 200)
        if -700 < x < 800 and -330 < y < 470: continue
        c = np.array([(0.15, 0.22, 0.17), (0.19, 0.22, 0.15), (0.12, 0.18, 0.16), (0.21, 0.21, 0.14)][rng.integers(4)]) * rng.uniform(0.85, 1.1)
        g.quads([[(x, y, 0.02), (x + w, y, 0.02), (x + w, y + d, 0.02), (x, y + d, 0.02)]], c)
    for (x0, y0), (x1, y1), w in STREETS:
        if x0 == x1: g.quads([[(x0 - w / 2, y0, 0.06), (x0 + w / 2, y0, 0.06), (x0 + w / 2, y1, 0.06), (x0 - w / 2, y1, 0.06)]], (0.25, 0.26, 0.28))
        else: g.quads([[(x0, y0 - w / 2, 0.06), (x1, y0 - w / 2, 0.06), (x1, y0 + w / 2, 0.06), (x0, y0 + w / 2, 0.06)]], (0.25, 0.26, 0.28))
        L = math.hypot(x1 - x0, y1 - y0)
        for s in np.arange(15, L - 5, 38.0):
            if y1 < -320: continue
            px, py = x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L; ox, oy = (w / 2 + 1.2, 0) if x0 == x1 else (0, w / 2 + 1.2)
            g.box((px + ox - 0.09, py + oy - 0.09, 0), (px + ox + 0.09, py + oy + 0.09, 6.0), (0.33, 0.34, 0.36)); lamps.append((px + ox, py + oy, 6.2))
    # Marktplatz, Rathaus, Kirche
    g.quads([[(-34, -34, 0.07), (34, -34, 0.07), (34, 34, 0.07), (-34, 34, 0.07)]], (0.30, 0.29, 0.27))
    g.box((-16, 40, 0), (16, 58, 13), (0.56, 0.52, 0.44)); gable(g, 0, 49, 19, 34, 13.0, (0.56, 0.52, 0.44), (0.34, 0.18, 0.15), True)
    g.box((-4, 36, 0), (4, 44, 26), (0.58, 0.54, 0.46)); g.revolve([(5.6, 26.0), (0.0, 38.0)], 4, (0.22, 0.30, 0.28), smooth=False, center=(0, 40, 0)); g.box((-1.6, 35.9, 20), (1.6, 36.0, 23.2), (1.0, 0.9, 0.6), 1.6)
    g.box((-78, 52, 0), (-48, 68, 15), (0.50, 0.48, 0.45)); gable(g, -63, 60, 16, 30, 15.0, (0.50, 0.48, 0.45), (0.26, 0.17, 0.15), True)
    g.box((-90, 54, 0), (-78, 66, 30), (0.50, 0.48, 0.45)); g.revolve([(8.4, 30.0), (0.0, 56.0)], 4, (0.20, 0.27, 0.26), smooth=False, center=(-84, 60, 0))
    # Altstadt: Giebelhaeuser entlang der Strassen
    tones = [(0.58, 0.52, 0.42), (0.52, 0.50, 0.46), (0.60, 0.47, 0.38), (0.48, 0.50, 0.50), (0.62, 0.58, 0.46)]; roofs = [(0.34, 0.17, 0.14), (0.28, 0.16, 0.14), (0.22, 0.20, 0.20)]
    for (x0, y0), (x1, y1), w in STREETS[:6] + STREETS[10:11]:
        L = math.hypot(x1 - x0, y1 - y0); vert = x0 == x1
        for side in (-1, 1):
            s = 8.0
            while s < L - 8:
                hw = rng.uniform(9, 14); hd = rng.uniform(9, 13); px, py = x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L
                cx, cy = (px + side * (w / 2 + 3.5 + hd / 2), py) if vert else (px, py + side * (w / 2 + 3.5 + hd / 2))
                s += hw + rng.uniform(1.0, 5.0)
                if cx > 235 or cx < -215 or abs(cy) > 290 or (abs(cx) < 40 and abs(cy) < 40) or on_street(cx, cy, 5.5): continue
                if (-95 < cx < -40 and 44 < cy < 76) or (abs(cx) < 22 and 30 < cy < 64) or (abs(cx - STASI[0]) < 48 and abs(cy - STASI[1]) < 34) or (abs(cx - JAIL[0]) < 75 and abs(cy - JAIL[1]) < 60): continue
                h = rng.uniform(6, 10.5); col = tuple(np.array(tones[rng.integers(5)]) * rng.uniform(0.85, 1.08))
                gable(g, cx, cy, hw, hd, h, col, roofs[rng.integers(3)], rot=not vert)
                if rng.uniform() < 0.62: small.append((cx + (side * -(hd / 2 + 0.06) if vert else rng.uniform(-hw / 4, hw / 4)), cy + (rng.uniform(-hw / 4, hw / 4) if vert else side * -(hd / 2 + 0.06)), rng.uniform(1.6, h - 1.2), vert))
    # Neubauviertel
    for cx, cy, L, n in BLOCKS:
        h = n * FH
        g.box((cx - L / 2, cy - DEPTH / 2, 0), (cx + L / 2, cy + DEPTH / 2, h), (0.43, 0.44, 0.46)); g.box((cx - L / 2 - 0.3, cy - DEPTH / 2 - 0.3, h), (cx + L / 2 + 0.3, cy + DEPTH / 2 + 0.3, h + 0.5), (0.30, 0.31, 0.33))
        for k in range(1, n): g.box((cx - L / 2 - 0.04, cy - DEPTH / 2 - 0.04, k * FH - 0.06), (cx + L / 2 + 0.04, cy + DEPTH / 2 + 0.04, k * FH + 0.06), (0.33, 0.34, 0.36))
        for x in np.arange(cx - L / 2 + 6, cx + L / 2 - 1, 12.0):
            g.box((x - 1.0, cy - DEPTH / 2 - 0.9, 0), (x + 1.0, cy - DEPTH / 2, 2.5), (0.30, 0.31, 0.34)); g.box((x - 0.5, cy + DEPTH / 2 - 2, h + 0.5), (x + 0.5, cy + DEPTH / 2 - 1, h + 1.6), (0.36, 0.36, 0.38))
        g.quads([[(cx - L / 2, cy - DEPTH / 2 - 5, 0.07), (cx + L / 2, cy - DEPTH / 2 - 5, 0.07), (cx + L / 2, cy - DEPTH / 2 - 3, 0.07), (cx - L / 2, cy - DEPTH / 2 - 3, 0.07)]], (0.27, 0.28, 0.30))
    # Kindergarten mit Spielplatz
    kx, ky = KG
    g.box((kx - 17, ky - 6, 0), (kx + 17, ky + 6, 3.6), (0.54, 0.50, 0.42)); g.box((kx - 17.5, ky - 6.5, 3.6), (kx + 17.5, ky + 6.5, 4.0), (0.30, 0.30, 0.32))
    for x in np.arange(kx - 15, kx + 15.1, 3.0): g.box((x - 0.95, ky - 6.07, 1.0), (x + 0.95, ky - 6.0, 2.7), (1.0, 0.80, 0.48), 0.9)
    g.quads([[(kx - 22, ky - 30, 0.07), (kx + 22, ky - 30, 0.07), (kx + 22, ky - 6, 0.07), (kx - 22, ky - 6, 0.07)]], (0.34, 0.31, 0.25))
    g.box((kx + 9, ky - 20, 0), (kx + 14, ky - 15, 0.35), (0.50, 0.46, 0.32))
    for sx in (kx - 13.0, kx - 9.4): g.box((sx - 0.07, ky - 18.0, 0), (sx + 0.07, ky - 17.86, 2.4), (0.65, 0.26, 0.2))
    g.box((kx - 13.07, ky - 18.0, 2.33), (kx - 9.33, ky - 17.86, 2.47), (0.65, 0.26, 0.2))
    for k in range(4): g.box((kx - 2 + k * 0.9, ky - 21.0, 0), (kx - 1.9 + k * 0.9, ky - 20.9, 1.8), (0.3, 0.45, 0.6))                 # Klettergeruest
    g.box((kx - 2, ky - 21.0, 1.7), (kx + 0.8, ky - 20.9, 1.8), (0.3, 0.45, 0.6))
    # Fabrik: Hallen mit Sheddach, Verwaltungsbau, Schornsteine, Mauer mit Tor
    fx, fy = FAB; brick = (0.40, 0.27, 0.22)
    for i in range(3):
        hx = fx - 60 + i * 0; hy = fy - 95 + i * 80
        g.box((fx - 90, hy - 30, 0), (fx + 30, hy + 30, 11), brick)
        for k in range(8):
            x0 = fx - 90 + k * 15.0; P = np.array([[x0, hy - 30, 11], [x0 + 15, hy - 30, 11], [x0 + 15, hy + 30, 11], [x0, hy + 30, 11], [x0, hy - 30, 16], [x0, hy + 30, 16]])
            g.quads([P[[1, 2, 5, 4]]], (0.24, 0.25, 0.27)); g.quads([P[[0, 4, 5, 3]]], (0.95, 0.80, 0.50), 0.55); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], brick)
    g.box((fx + 44, fy - 30, 0), (fx + 62, fy + 30, 16), (0.46, 0.44, 0.42))
    for cx_, cy_, h_ in ((fx - 110, fy - 60, 62), (fx - 112, fy + 30, 48), (fx - 104, fy + 100, 48)):
        g.revolve([(3.2, 0.0), (2.0, h_), (2.3, h_ + 0.8), (1.6, h_ + 0.8)], 12, (0.44, 0.30, 0.25), center=(cx_, cy_, 0)); g.revolve([(2.4, h_ * 0.86), (2.3, h_ * 0.9)], 12, (0.8, 0.2, 0.15), 0.6, center=(cx_, cy_, 0))
    for y0, y1 in ((fy - 140, fy - 8), (fy + 8, fy + 150)): g.box((fx + 100, y0, 0), (fx + 100.5, y1, 2.6), (0.42, 0.42, 0.43))
    g.box((fx + 99, fy - 9, 0), (fx + 101.5, fy - 7, 4.2), (0.42, 0.42, 0.43)); g.box((fx + 99, fy + 7, 0), (fx + 101.5, fy + 9, 4.2), (0.42, 0.42, 0.43)); g.box((fx + 99.5, fy - 9, 4.2), (fx + 101, fy + 9, 5.4), (0.75, 0.20, 0.16), 0.5)
    # Dienststelle der Staatssicherheit: dunkler Riegel mit Antennenmast
    sx_, sy_ = STASI; dk = (0.30, 0.31, 0.34)
    g.box((sx_ - 36, sy_ - 9, 0), (sx_ + 36, sy_ + 9, 17), dk); g.box((sx_ + 18, sy_ - 28, 0), (sx_ + 36, sy_ - 9, 17), dk); g.box((sx_ - 36.4, sy_ - 9.4, 17), (sx_ + 36.4, sy_ + 9.4, 17.6), (0.2, 0.2, 0.22))
    g.box((sx_ - 0.25, sy_ - 0.25, 17.6), (sx_ + 0.25, sy_ + 0.25, 38), (0.5, 0.5, 0.52))
    for z in (26, 31, 36): g.box((sx_ - 2.4, sy_ - 0.08, z), (sx_ + 2.4, sy_ + 0.08, z + 0.16), (0.5, 0.5, 0.52))
    for k in range(5):
        for x in np.arange(sx_ - 33, sx_ + 33.1, 3.3): g.box((x - 0.9, sy_ - 9.06, 2.0 + k * 3.1), (x + 0.9, sy_ - 9.0, 3.6 + k * 3.1), (0.72, 0.82, 1.0) if int(x * 3 + k * 7) % 3 else (0.05, 0.06, 0.09), 0.9 if int(x * 3 + k * 7) % 3 else 0.0)
    g.sphere((sx_, sy_, 38.4), 0.5, (1.0, 0.15, 0.1), 3.0, 8, 6)
    for x0, x1 in ((sx_ - 44, sx_ + 44),): g.box((x0, sy_ - 36, 0), (x1, sy_ - 35.6, 3.0), (0.38, 0.38, 0.40))
    # Gefaengnis: Mauer, Zellenbau, Ecktuerme
    jx, jy = JAIL; wl = (0.40, 0.39, 0.38)
    for a, b in (((jx - 62, jy - 46), (jx + 62, jy - 45)), ((jx - 62, jy + 45), (jx + 62, jy + 46)), ((jx - 62, jy - 46), (jx - 61, jy + 46)), ((jx + 61, jy - 46), (jx + 62, jy + 46))): g.box((*a, 0), (*b, 6.0), wl)
    g.box((jx - 40, jy - 8, 0), (jx + 40, jy + 8, 13), (0.44, 0.40, 0.36)); g.box((jx - 8, jy - 30, 0), (jx + 8, jy + 30, 13), (0.44, 0.40, 0.36)); gable(g, jx, jy, 17, 82, 13.0, (0.44, 0.40, 0.36), (0.22, 0.20, 0.20), True)
    for k in range(4):
        for x in np.arange(jx - 37, jx + 37.1, 4.2):
            if abs(x - jx) < 9: continue
            g.box((x - 0.5, jy - 8.06, 2.2 + k * 2.9), (x + 0.5, jy - 8.0, 3.1 + k * 2.9), (0.9, 0.75, 0.5) if (int(x * 7 + k) % 5 == 0) else (0.06, 0.07, 0.10), 0.8 if (int(x * 7 + k) % 5 == 0) else 0.0)
    for cx_, cy_ in ((jx - 61.5, jy - 45.5), (jx + 61.5, jy - 45.5), (jx - 61.5, jy + 45.5), (jx + 61.5, jy + 45.5)): tower(g, cx_, cy_, 7.0)
    return g, np.array(small, np.float32), np.array(lamps, np.float32)

def windows():
    W_ = []
    for b, (cx, cy, L, n) in enumerate(BLOCKS):
        for k in range(n):
            for j, x in enumerate(np.arange(cx - L / 2 + 2.0, cx + L / 2 - 1.0, 3.0)): W_.append((x, cy - DEPTH / 2 - 0.07, k * FH + 1.65, b, k, j))
    return np.array(W_, np.float32)

def car(axis):
    g = Geo(); c = (1, 1, 1)
    if axis == 0:
        g.box((-1.75, -0.72, 0.22), (1.75, 0.72, 0.80), c); g.box((-0.95, -0.66, 0.80), (0.75, 0.66, 1.32), (0.75, 0.75, 0.78)); g.box((1.74, -0.6, 0.5), (1.78, 0.6, 0.66), (1.0, 0.9, 0.6), 3.0); g.box((-1.78, -0.6, 0.5), (-1.74, 0.6, 0.64), (1.0, 0.1, 0.05), 1.5)
    else:
        g.box((-0.72, -1.75, 0.22), (0.72, 1.75, 0.80), c); g.box((-0.66, -0.95, 0.80), (0.66, 0.75, 1.32), (0.75, 0.75, 0.78)); g.box((-0.6, 1.74, 0.5), (0.6, 1.78, 0.66), (1.0, 0.9, 0.6), 3.0); g.box((-0.6, -1.78, 0.5), (0.6, -1.74, 0.64), (1.0, 0.1, 0.05), 1.5)
    return g

def figure(x, y, ang, h=1.76, coat=(0.36, 0.38, 0.46), skirt=0):
    g = Geo(); sub = Geo(); mo.person(sub, 0.001, 0.0, h, coat, (0.2, 0.2, 0.24), (0.25, 0.2, 0.14), skirt, z=0); mo._put(g, sub, x, y, 0, ang); return g

class Alltag:
    name, out, DUR = "c05-alltag", "probe-alltag.mp4", SN.dauer(A0, A1)
    # Schlussbild (letztes Bild der Szene, daran schliesst c06 an): senkrechte Draufsicht, Norden oben
    END = (KG[0] - 10.0, FENCE_Y, 0.0, 2500.0, 360.0, 90.0, 30.0)

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(9); self.rng = rng
        g, small, lamps = town(rng); self.town = R.mesh(g); self.lamp_p = lamps
        self.lamps = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.concatenate([lamps, np.full((len(lamps), 1), 0.42), np.tile((1.0, 0.84, 0.56), (len(lamps), 1))], 1).astype(np.float32))
        # Fenster der Altstadt (klein, fest), Fenster der Bloecke (einzeln schaltbar)
        sv = small[small[:, 3] > 0.5]; sh = small[small[:, 3] < 0.5]
        mk = lambda P, geo: R.mesh(geo, np.concatenate([P[:, :3], np.full((len(P), 1), 1.0), np.tile((1.0, 0.78, 0.45), (len(P), 1)) * rng.uniform(0.6, 1.1, (len(P), 1))], 1).astype(np.float32))
        self.sm_v = mk(sv, Geo().box((-0.05, -0.6, -0.6), (0.05, 0.6, 0.6), (1, 1, 1))); self.sm_h = mk(sh, Geo().box((-0.6, -0.05, -0.6), (0.6, 0.05, 0.6), (1, 1, 1)))
        self.win = windows(); n = len(self.win)
        self.wmesh = R.mesh(Geo().box((-0.75, -0.06, -0.7), (0.75, 0.06, 0.7), (1, 1, 1)), np.zeros((n, 7), np.float32))
        self.r1, self.r2, self.wv = rng.uniform(0, 1, n), rng.uniform(0, 1, n), rng.uniform(0.75, 1.1, n)
        self.wtone = np.stack([np.ones(n), rng.uniform(0.92, 1.05, n), rng.uniform(0.75, 1.15, n)], 1)
        # Baeume
        tg = Geo(); col = (0.10, 0.20, 0.15); tg.revolve([(0.04, 0.0), (0.04, 0.35)], 5, (0.16, 0.13, 0.11), smooth=False); tg.sphere((0, 0, 0.66), 0.36, col, 0.0, 8, 5)
        inst = []
        for _ in range(5200):
            x, y = rng.uniform(-900, 900), rng.uniform(-520, 620)
            if on_street(x, y, 3.0) or (abs(x) < 36 and abs(y) < 36): continue
            if any(abs(x - cx) < L / 2 + 4 and abs(y - cy) < DEPTH / 2 + 7 for cx, cy, L, _ in BLOCKS): continue
            if -230 < x < 240 and abs(y) < 295 and rng.uniform() < 0.9: continue
            if abs(x - FAB[0] + 20) < 135 and abs(y - FAB[1]) < 160: continue
            if (abs(x - KG[0]) < 24 and abs(y - KG[1] + 10) < 24) or (abs(x - JAIL[0]) < 66 and abs(y - JAIL[1]) < 50) or (abs(x - STASI[0]) < 46 and abs(y - STASI[1] + 8) < 30): continue
            if (x < -240 or x > 660 or abs(y) > 300) and rng.uniform() < 0.55: continue
            if abs(x - KG[0]) < 60 and y < KG[1] - 28: continue
            inst.append([x, y, 0, rng.uniform(7, 13), *(rng.uniform(0.7, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.1)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32)); print("Fenster", n, "Baeume", len(inst), flush=True)
        # Autos (laufen auf den Strassen), Rauch, Menschen
        self.car_x, self.car_y = R.mesh(car(0), np.zeros((40, 7), np.float32)), R.mesh(car(1), np.zeros((40, 7), np.float32))
        self.cars = [(i, rng.uniform(0, 1), rng.uniform(5, 9) * rng.choice([-1, 1]), np.array([(0.62, 0.64, 0.56), (0.45, 0.55, 0.66), (0.70, 0.62, 0.46), (0.5, 0.3, 0.26)][rng.integers(4)]) * rng.uniform(0.8, 1.1)) for i in list(range(11)) * 3]
        self.smoke = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 8, 5), np.zeros((90, 7), np.float32))
        from c01_teilung import pawn
        self.pawns = R.mesh(pawn(), np.zeros((2600, 7), np.float32))
        fx, fy = FAB; m = 150
        self.work = (rng.uniform(0, 1, m), rng.uniform(-2.6, 2.6, m), rng.uniform(0.8, 1.3, m))
        kx, ky = KG; self.kidpos = np.stack([kx + rng.uniform(-16, 16, 30), ky - rng.uniform(9, 26, 30)], 1); self.kidph = rng.uniform(0, 6.28, 30)
        # „du“ und die drei daneben
        px, py = EST[0] - 6, -30.0
        self.you = R.mesh(figure(px, py, math.pi / 2, 1.78, (0.50, 0.44, 0.30)))
        self.three = [R.mesh(figure(px - 3.6, py + 1.6, 0.3, 1.80, (0.30, 0.36, 0.48))), R.mesh(figure(px + 1.9, py + 3.0, -1.9, 1.66, (0.48, 0.30, 0.34), 1)), R.mesh(figure(px + 5.0, py + 1.0, 2.9, 1.74, (0.30, 0.42, 0.36)))]
        self.pp = [(px, py), (px - 3.6, py + 1.6), (px + 1.9, py + 3.0), (px + 5.0, py + 1.0)]
        # Linien von der Dienststelle zu den Haeusern
        top = np.array([STASI[0], STASI[1], 38.0]); T = []
        for _ in range(46):
            a, r = rng.uniform(0, 6.28), rng.uniform(120, 620); q = np.array([STASI[0] + r * math.cos(a) * 1.15, STASI[1] - 100 + r * math.sin(a) * 0.6, rng.uniform(4, 12)])
            u = np.linspace(0, 1, 16)[:, None]; L = top + (q - top) * u; L[:, 2] += 40 * 4 * u[:, 0] * (1 - u[:, 0]); T.append(L.astype(np.float32))
        self.threads = R.lines(T)
        # Gefangene als Lichter (200.000 = 2000 Lichter)
        i = np.arange(2000); self.pris = np.stack([JAIL[0] - 62 + (i % 80) * 1.57, JAIL[1] + 70 + (i // 80) * 1.57], 1)
        # Grenze am Horizont
        g = Geo(); L = []; FX = 7000.0                                              # die Grenze endet nicht: laeuft beiderseits in den Dunst
        for x in np.arange(-FX, FX + 0.1, 5.0): g.box((x - 0.08, FENCE_Y - 0.08, 0), (x + 0.08, FENCE_Y + 0.08, 3.2), (0.50, 0.52, 0.55))
        for z in np.linspace(0.2, 3.1, 11): L.append(np.array([[-FX, FENCE_Y, z], [FX, FENCE_Y, z]], np.float32))
        for x in np.arange(-6900, 6900.1, 300.0): tower(g, x + 40, FENCE_Y + 30, 9.0)
        g.quads([[(-FX, FENCE_Y - 26, 0.05), (FX, FENCE_Y - 26, 0.05), (FX, FENCE_Y - 4, 0.05), (-FX, FENCE_Y - 4, 0.05)]], (0.42, 0.39, 0.31))
        for x in np.arange(-FX, FX + 0.1, 5.0): g.box((x - 0.08, FENCE_Y - 30.08, 0), (x + 0.08, FENCE_Y - 29.92, 3.2), (0.50, 0.52, 0.55))
        for z in np.linspace(0.2, 3.1, 11): L.append(np.array([[-FX, FENCE_Y - 30, z], [FX, FENCE_Y - 30, z]], np.float32))
        for x in np.arange(-4975, 5000, 50.0): g.box((x - 0.1, FENCE_Y + 13.9, 0), (x + 0.1, FENCE_Y + 14.1, 8.0), (0.4, 0.4, 0.42)); g.sphere((x, FENCE_Y + 14, 8.2), 0.45, (1.0, 0.92, 0.7), 3.0, 8, 5)
        self.fposts, self.fwire = R.mesh(g), R.lines(L); self.fglow = R.lines([np.array([[-FX, FENCE_Y, 3.3], [FX, FENCE_Y, 3.3]], np.float32)])
        self.way = R.lines([np.array([[0, y, 1.0] for y in np.arange(-300, FENCE_Y, -10.0)], np.float32)])
        g = Geo()
        for i, (dx, h, c, sk) in enumerate(((-1.5, 1.30, (0.62, 0.46, 0.20), 0), (-0.4, 1.02, (0.30, 0.44, 0.64), 0), (0.9, 1.16, (0.74, 0.34, 0.30), 1))):
            sub = Geo(); mo.person(sub, 0.001, 0.0, h, c, (0.18, 0.18, 0.22), (0.30, 0.22, 0.13), sk, z=0); mo._put(g, sub, kx + dx, ky - 45.0 - 0.4 * i, 0.0, math.pi / 2)
        self.fkids = R.mesh(g)

    def cam(self, ta, lift=0.0):
        kx, ky = KG; fx, fy = FAB; px, py = self.pp[0]; jx, jy = JAIL
        # Anfang in getrennten Einstellungen statt eines langen Flugs ueber die Bloecke (Schluessel doppelt = harter Schnitt):
        # 1 Anflug auf die Altstadt · 2 Fabriktor ("job") · 3 Blockfassade ("rent") · 4 Kindergarten · 5 tiefer Bogen ueber die Daecher der
        # Altstadt um Kirche, Rathaus und Markt ("settle in … believe") · 6 steil von oben aufs Neubauviertel ("no rich and no poor") · 7 hinab an eine Fassade
        K = [(A0, (150, 0, 20, 1150, 34, 28)), (353.0, (30, 20, 12, 400, -16, 17, 34)), (355.4, (fx + 150, fy, 6, 260, -84, 16)), (357.3, (fx + 118, fy, 4, 120, -78, 11)), (357.65, (fx + 117, fy, 4, 117, -77, 11)),
             (357.65, (EST[0] - 66, -40, 8, 190, 9, 12)), (359.6, (EST[0] - 44, -58, 8, 172, 3, 12)),
             (359.6, (kx, ky - 12, 1.5, 47, -24, 13)), (362.6, (kx, ky - 13, 1.5, 34, -2, 11)),
             (362.6, (-40, 45, 9, 150, 8, 12, 32)), (367.9, (-40, 50, 11, 125, 40, 16, 32)),
             (367.9, (EST[0] + 26, -14, 0, 540, -16, 50, 26)), (370.9, (EST[0] + 26, -14, 0, 500, -4, 47, 26)),
             (372.4, (EST[0] - 70, -5, 8, 120, 6, 7)), (376.8, (EST[0] - 70, -5, 8, 96, -6, 6)),
             (378.6, (STASI[0], STASI[1], 12, 190, 24, 13)), (380.6, (STASI[0], STASI[1], 14, 170, 34, 12)), (384.6, (260, 60, 10, 820, 24, 36)),
             (386.2, (EST[0] - 70, -5, 8, 150, 4, 9)), (387.7, (px + 0.6, py + 1.2, 1.2, 11.5, -12, 16)), (391.8, (px + 0.6, py + 1.2, 1.2, 10.0, 12, 14)),
             (393.6, (px, py, 2, 130, 0, 42)), (397.4, (px, py, 2, 170, 12, 44)),
             (398.8, (jx, jy, 6, 210, 150, 22)), (402.6, (jx, jy, 6, 180, 172, 20)), (404.0, (jx, jy + 60, 0, 240, 180, 44)), (408.9, (jx, jy + 62, 0, 215, 186, 40)),
             (410.8, (0, -420, 10, 1000, 180, 15)), (418.4, (0, -520, 10, 880, 176, 13)),
             (421.0, (90, FENCE_Y + 6, 3, 75, 24, 6)), (434.6, (-60, FENCE_Y + 6, 3, 60, -22, 5)),
             (438.6, (kx, ky - 70, 2.0, 120, 180, 9)), (440.4, (kx - 0.3, ky - 44.5, 1.1, 9.5, 174, 5, 38)), (T_LIFT, (kx - 0.3, ky - 45.0, 0.95, 6.6, 184, 3.5, 38))]
        c = campath([(t - A0, v) for t, v in K], min(ta, T_LIFT) - A0)
        if lift <= 0: return c
        # Abheben: das Auge steigt ueber den Kindern steil auf (Hoehe waechst exponentiell), der Blick bleibt knapp unter der Grenze am
        # Horizont, so dass sie nie aus dem Bild geraet; erst hoch oben zieht die Kamera ueber die Grenze, blickt senkrecht hinab und
        # dreht sich, bis Norden oben ist. lift = 0..1 haengt an der Szenenzeit (laeuft durch die Pause "abheben").
        b = self.END; E0 = c.eye; s_ = lift; h = math.exp(mix(math.log(E0[2]), math.log(b[3]), 1 - (1 - s_) ** 1.8))
        q = ease(ramp(s_, 0.35, 0.85)); ex, ey = mix(E0[0], b[0], q), mix(E0[1], b[1], q)
        dF = math.degrees(math.atan2(h - 3.3, max(abs(ey - FENCE_Y), 1e-3))); off0 = c.el - math.degrees(math.atan2(E0[2] - 3.3, abs(E0[1] - FENCE_Y)))
        el = min(90.0, dF + mix(off0, 7.0, ease(ramp(s_, 0.0, 0.2))) * (1 - ease(ramp(s_, 0.45, 0.85))))
        if s_ >= 0.85: el = 90.0
        az = mix(c.az, b[4], ease(ramp(s_, 0.55, 1.0))); dist = min(h / max(math.sin(math.radians(el)), 1e-3), max(c.dist, 3.0 * h))
        a_, e_ = math.radians(az), math.radians(el); d = np.array([math.sin(a_) * math.cos(e_), math.cos(a_) * math.cos(e_), -math.sin(e_)])
        return Cam(np.array([ex, ey, h]) + d * dist, dist, az, el, mix(c.fov, b[6], ease(s_)))

    def frame(self, t):
        R = self.R; ta, ps, pn = SN.zeit(A0, t); tc = A0 + t                       # tc laeuft auch in einer Pause weiter (Autos, Rauch, Flackern)
        t_l = SN.szenenzeit(A0, T_LIFT); lift = min(1.0, max(0.0, (t - t_l) / max(self.DUR - t_l, 0.1)))
        cam = self.cam(ta, lift); n = len(self.win); d = cam.dist; kx, ky = KG; fx, fy = FAB
        R.env.update(sunDir=(0.35, -0.55, 0.75), sunCol=(0.60, 0.72, 1.0), skyCol=(0.21, 0.26, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        L = sorted(self.lamp_p, key=lambda p: (p[0] - cam.target[0]) ** 2 + (p[1] - cam.target[1]) ** 2)[:3]
        R.lights = [((float(p[0]), float(p[1]), float(p[2])), 38.0, (0.9, 0.72, 0.45)) for p in L] + [((kx, ky - 14, 3.0), 30.0, (0.9, 0.70, 0.42))]
        tx, ty = cam.target[0], cam.target[1]
        if math.hypot(tx - JAIL[0], ty - JAIL[1]) < 120: R.lights = [((JAIL[0] + a, JAIL[1] + b_, 16.0), 120.0, (0.95, 0.85, 0.65)) for a, b_ in ((-50, -36), (50, -36), (-50, 36), (50, 36))]
        elif math.hypot(tx - STASI[0], ty - STASI[1]) < 60: R.lights = [((STASI[0] + a, STASI[1] + b_, 14.0), 110.0, (0.75, 0.82, 1.0)) for a, b_ in ((-40, -45), (40, -45), (0, 40))]
        elif abs(ty - FENCE_Y) < 60: R.lights = [((tx + a, FENCE_Y + 14, 9.0), 90.0, (0.95, 0.88, 0.7)) for a in (-80, -25, 30, 85)]
        if ta > 438.0: R.lights = [((kx, ky - 40.0, 4.0), 30.0, (0.95, 0.75, 0.48)), ((kx, ky - 14, 3.0), 30.0, (0.9, 0.70, 0.42))]
        R.hide = 0.0
        R.begin(cam, fog=0.9 / max(d * 9, 1800.0))
        R.draw(self.town); R.draw(self.trees); R.draw(self.lamps, emis=2.4, lit=0)
        R.draw(self.sm_v, emis=1.1, lit=0); R.draw(self.sm_h, emis=1.1, lit=0)
        # ---- Fenster der Bloecke
        frac = 0.25 + 0.50 * ramp(ta, 347.0, 354.0); lit = self.r1 < frac
        equal = pulse(ta, 367.9, 371.0, 0.6, 0.8); quiet = ramp(ta, 373.3, 376.4)
        bright = (self.wv * (1 - equal) + 0.95 * equal) * (1.25 - 0.66 * quiet); tone = self.wtone * (1 - equal) + equal
        C = np.where(lit[:, None], WARMC[None] * tone * bright[:, None] * 1.25, DARKC[None])
        inf = self.r2 < 0.075 * ramp(ta, 384.5, 389.0)                              # Zutraeger: Anteil ist ein Sinnbild, keine Zahl
        C = np.where(inf[:, None], REDC[None] * (1.5 + 0.4 * np.sin(ta * 3.0 + self.r1[:, None] * 20)), C)
        rent = pulse(ta, 357.7, 359.5, 0.3, 0.5)
        if rent > 0: C = C * (1 + 0.8 * rent)
        R.draw(R.instances(self.wmesh, np.concatenate([self.win[:, :3], np.ones((n, 1), np.float32), C.astype(np.float32)], 1)), emis=1.0, lit=0)
        # ---- Autos
        cx_, cy_ = [], []
        for i, ph, v, col in self.cars:
            (x0, y0), (x1, y1), w = STREETS[i]; Ls = math.hypot(x1 - x0, y1 - y0)
            if y1 < -320: continue
            s = (ph * Ls + abs(v) * tc) % Ls; s = s if v > 0 else Ls - s; off = (w / 4) * (1 if v > 0 else -1)
            if x0 == x1: cy_.append([x0 + off, y0 + s * np.sign(y1 - y0), 0, 1.0 if v * (y1 - y0) > 0 else -1.0, *col])
            else: cx_.append([x0 + s * np.sign(x1 - x0), y0 - off, 0, 1.0 if v * (x1 - x0) > 0 else -1.0, *col])
        if cx_: R.draw(R.instances(self.car_x, np.array(cx_, np.float32)))
        if cy_: R.draw(R.instances(self.car_y, np.array(cy_, np.float32)))
        # ---- Rauch der Schornsteine
        S = []
        for k, (sx, sy, h) in enumerate(((fx - 110, fy - 60, 62), (fx - 112, fy + 30, 48), (fx - 104, fy + 100, 48))):
            for j in range(30):
                u = ((tc * 0.05 + j / 30.0 + k * 0.37) % 1.0); S.append([sx + 46 * u ** 1.3 + 3 * math.sin(j * 2.1 + tc * 0.4), sy + 10 * u + 3 * math.cos(j * 1.3), h + 4 + 34 * u ** 0.7, 2.2 + 7.5 * u, *(np.array((0.34, 0.36, 0.42)) * (1 - 0.6 * u))])
        R.draw(R.instances(self.smoke, np.array(S, np.float32)), emis=0.0, alpha=0.5)
        # ---- Menschen: Schichtwechsel am Fabriktor, Kinder am Kindergarten
        P = []
        ph, off, sp = self.work; wk = pulse(ta, 352.0, 362.0, 1.5, 1.5)
        if wk > 0:
            u = (ph + ta * 0.035 * sp) % 1.0; x = fx + 60 + 190 * u; y = fy + off + 24 * np.clip((u - 0.55) * 2.2, 0, 1) * np.sign(off)
            P.append(np.stack([x, y, np.zeros_like(x), np.full_like(x, 0.95 * wk), *(np.tile(c, len(x)) for c in (0.80, 0.82, 0.90))], 1))
        kd = pulse(ta, 357.0, 366.0, 1.0, 1.5)
        if kd > 0:
            x = self.kidpos[:, 0] + 1.2 * np.sin(ta * 0.9 + self.kidph); y = self.kidpos[:, 1] + 1.2 * np.cos(ta * 0.7 + self.kidph * 1.3)
            P.append(np.stack([x, y, np.zeros_like(x), np.full_like(x, 0.56 * kd), np.full_like(x, 1.0), 0.70 + 0.25 * np.sin(self.kidph), 0.45 + 0.3 * np.cos(self.kidph)], 1))
        if P: R.draw(R.instances(self.pawns, np.concatenate(P).astype(np.float32)), emis=0.35)
        # ---- du und die drei
        if 385.5 < ta < 393.2:                                                     # jede Figur waechst auf ihr Wort aus dem Boden und blendet ein; weiche Bodenschatten
            out = 1 - ramp(ta, 392.6, 393.2); ay = ramp(ta, 385.5, 386.1) * out; W3 = ((386.7, 387.8), (387.8, 389.0), (389.0, 390.4))
            gr = [ease(ramp(ta, a, a + 0.55)) for a, _ in W3]
            innen.schatten(R, cam, [(*self.pp[0], 0.075, 0.50)], 0.7 * ay)
            for k in range(3):
                if gr[k] > 0: innen.schatten(R, cam, [(*self.pp[k + 1], 0.075, 0.50 * (0.5 + 0.5 * gr[k]))], 0.7 * gr[k] * out)
            R.draw(self.you, alpha=ay, glow=G(387.2, 392.0, 0.45))
            for k, (a, b_) in enumerate(W3):
                if gr[k] <= 0: continue
                x, y = self.pp[k + 1]; M = innen.tr(x, y, 0) @ innen.sc(0.9 + 0.1 * gr[k], 0.9 + 0.1 * gr[k], 0.04 + 0.96 * gr[k]) @ innen.tr(-x, -y, 0)
                R.draw(self.three[k], M, alpha=min(1.0, ramp(ta, a, a + 0.25)) * out, glow=tuple(max(x, y) for x, y in zip(G(a + 0.1, b_ + 0.2, 0.22, (1.0, 0.16, 0.12)), G(390.5, 392.2, 0.12, (1.0, 0.16, 0.12)))))
        # ---- Staatssicherheit: Linien in die Stadt
        th = pulse(ta, 380.6, 392.6, 0.4, 1.0)
        if th > 0: R.line(self.threads, RED, 2.0, 0.8 * th, 2.0, to=ramp(ta, 380.8, 385.6), depth=False)
        # ---- Gefangene
        npz = int(2000 * ramp(ta, 405.3, 408.0)); pa = pulse(ta, 405.0, 410.2, 0.3, 0.8)
        if npz > 0 and pa > 0:
            R.draw(R.instances(self.pawns, np.concatenate([self.pris[:npz], np.full((npz, 1), 0.0), np.full((npz, 1), 0.55 * pa), np.tile((1.0, 0.30, 0.22), (npz, 1))], 1).astype(np.float32)), emis=1.2, lit=0)
        # ---- Grenze
        R.draw(self.fposts); R.line(self.fwire, (0.62, 0.66, 0.72), 1.2, 0.7, 0.5)
        fg = max(pulse(ta, 409.4, 446.0, 0.8, 0.1), 0.25 * ramp(ta, 346.6, 348.0))
        R.line(self.fglow, RED, 3.4 + 3.2 * lift, fg, (2.6 - 0.7 * lift) * (0.8 + 0.2 * math.sin(tc * 3.0)), depth=False)   # beim Abheben wird die Grenze zur gluehenden Linie
        wy = pulse(ta, 410.8, 418.6, 0.4, 0.6)
        if wy > 0: R.line(self.way, AMBER, 3.0, wy, 1.8, to=ramp(ta, 411.0, 414.0), dash=22.0, depth=False)
        if ta > 438.0:
            innen.schatten(R, cam, [(kx + dx, ky - 45.0 - 0.4 * i, 0.0, 0.30) for i, dx in enumerate((-1.5, -0.4, 0.9))], 0.5)
            R.draw(self.fkids, glow=G(440.0, 446.0, 0.25))

        # ================================================= Schrift
        o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=50, plate=False):
            if plate and a > 0.004:                                                # dunkle Platte, wo die Schrift ueber hellen Fenstern steht
                wd = max(font("InterDisplay-Bold.otf", size).getlength(s) + 1.0 * QS * (len(s) - 1), (font("Inter-SemiBold.otf", 21).getlength(sub) + 3.0 * QS * (len(sub) - 1)) if sub else 0) / QS
                o.plate((X - 26, Y - 18, X + wd + 30, Y + size + (56 if sub else 22)), a * 0.9)
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=34, y=950):                                   # auf dunkler Platte: steht sonst gelb auf gelben Fenstern
            if a <= 0.004: return
            wd = (sum(font("Inter-Bold.otf", size).getlength(ch) for ch in s) + 3.0 * QS * (len(s) - 1)) / QS
            o.plate((W / 2 - wd / 2 - 30, y - 16, W / 2 + wd / 2 + 30, y + size + 22), a * 0.92)
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        P_ = lambda a, b_, fi=0.35, fo=0.45: pulse(ta, a, b_, fi, fo)
        o.tag((fx + 100, fy, 5.4), "A JOB FOR EVERYONE", P_(355.7, 357.6), 150, -110, 30, AMBER)
        low("RENT COSTS NEXT TO NOTHING", P_(357.7, 359.4), AMBER)
        a = pulse(ta, 359.7, 362.6, 0.45, 0.45); x0 = W - 96 - 620 + (1 - a) ** 2 * 60                       # Platte unter der Bildzeile (lesbar vor hellen Fenstern)
        o.plate((x0 - 6, 190 + 413 + 12, x0 + 626, 190 + 413 + 60), a * 0.9)
        o.picture("kindergarten", ta, 359.7, 362.6, "r", 620, 190, "KINDERGARTEN FOR 9 OUT OF 10 CHILDREN")
        low("A COUNTRY WITH NO RICH AND NO POOR", P_(367.9, 370.8), AMBER, 38)
        o.picture("kueche", ta, 374.3, 376.9, "r", 660, 180)
        head("THE STASI", P_(379.6, 384.6), "THE STATE'S SECRET POLICE", RED, 46)
        o.picture("abhoeren", ta, 380.8, 384.4, "r", 600, 190, "TENS OF THOUSANDS OF OFFICERS")
        head("SECRET INFORMERS", P_(384.7, 391.7), "RED WINDOW = INFORMER (SHARE IS SYMBOLIC)" if ta < 387.6 else None, RED, 42, plate=True)
        for k, (lab, a, b_) in enumerate((("YOUR COLLEAGUE", 386.7, 387.8), ("YOUR NEIGHBOUR", 387.8, 389.0), ("YOUR BEST FRIEND", 389.0, 390.4))):
            q = cam.px((self.pp[k + 1][0], self.pp[k + 1][1], 2.15))
            if q: o.text((q[0], q[1] - 34), lab, "Inter-Bold.otf", 26, RED, P_(a + 0.2, 391.7), "m", 2.0)
        q = cam.px((self.pp[0][0], self.pp[0][1], 2.15))
        if q: o.text((q[0], q[1] - 34), "YOU", "Inter-Bold.otf", 26, AMBER, P_(387.4, 391.7), "m", 2.0)
        o.picture("universitaet", ta, 393.6, 397.5, "r", 640, 190, "NO UNIVERSITY" if ta < 395.7 else "NO UNIVERSITY · NO GOOD JOB")
        head("PRISON" if ta < 400.9 else "PRISON · UP TO 10 YEARS", P_(399.5, 402.7), None, RED, 42)
        o.picture("zelle", ta, 399.5, 402.7, "r", 600, 190)
        head("AROUND 200,000", P_(405.3, 409.1), "LOCKED UP OVER FOUR DECADES · ONE LIGHT = 100 PEOPLE" if ta < 407.7 else "LOCKED UP FOR POLITICAL REASONS OVER FOUR DECADES · ONE LIGHT = 100 PEOPLE", RED, 50)
        for i, (tt, s_) in enumerate(((411.3, "LEAVING WITHOUT PERMISSION"), (413.8, "TRYING TO LEAVE"), (415.8, "EVEN PREPARING TO LEAVE"))):
            a = P_(tt, 418.4)
            o.text((X + 2, 96 + 42 * i), s_, "Inter-Bold.otf", 26, TEXT, a, "l", 3.0); o.text((X + 510, 96 + 42 * i), "= A CRIME", "Inter-Bold.otf", 26, RED, a, "l", 3.0)
        o.tag((0, FENCE_Y, 3.3), "THE BORDER", P_(410.8, 418.4), 170, -70, 30, RED)
        # Zeitachse 1961 – 1979 – 1989
        ax = P_(421.9, 438.4, 0.6, 0.6)
        if ax > 0:
            x0, x1, yy = 330, 1590, 930; xx = lambda yr: x0 + (x1 - x0) * (yr - 1961) / 28.0
            o.plate((x0 - 80, yy - 105, x1 + 210, yy + 75), ax * 0.82)
            o.line([(x0, yy), (x1, yy)], (120, 132, 152), 3.0, ax * 0.8)
            gr = ramp(ta, 429.9, 432.0); xn = xx(1961 + 18 * gr)
            o.line([(x0, yy), (xn, yy)], RED, 7.0, ax * ramp(ta, 429.8, 430.2))
            for yr, lab, t0, col in ((1961, "1961", 429.8, TEXT), (1979, "1979 · NOW", 428.5, AMBER), (1989, "1989", 424.2, TEXT_DIM)):
                a = ax * ramp(ta, t0, t0 + 0.5); o.line([(xx(yr), yy - 14), (xx(yr), yy + 14)], col, 3.0, a); o.text((xx(yr), yy + 26), lab, "Inter-Bold.otf", 26, col, a, "m", 2.0)
            o.text((xx(1989), yy - 62), "WE KNOW: IT COMES DOWN", "Inter-Bold.otf", 22, TEXT_DIM, ax * P_(422.6, 438.4), "m", 2.0)
            o.text((xx(1984), yy - 30), "THEY DON'T  ?  ?  ?", "Inter-Bold.otf", 22, AMBER, ax * P_(426.6, 438.4), "m", 2.0)
            o.text((xx(1970), yy - 34), "18 YEARS", "Inter-Bold.otf", 26, RED, ax * P_(430.8, 438.4), "m", 2.0)
        o.note("Symbolic model town – not a real place; distances compressed (the border was not in sight of most towns)", P_(347.2, 445.4, 0.6, 0.4))
        fade = ramp(t, 0, 0.6)                                                      # kein Abblenden am Schluss: das letzte Bild ist die Draufsicht auf die Grenze
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Alltag())
