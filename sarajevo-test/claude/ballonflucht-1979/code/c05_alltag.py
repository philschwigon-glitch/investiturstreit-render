"""Alltag und Staatssicherheit (5:47-7:26 der Aufnahme): eine Wohnsiedlung bei Nacht als Modell.
Die Siedlung ist ein Sinnbild (kein bestimmter Ort); Zahlen stehen nur dort, wo der Sprecher sie nennt."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo

A0, A1 = 346.6, 445.9
FH = 2.8                                             # Geschosshoehe
BLD = [(0.0, 52.0, 84.0, 11), (-62.0, -8.0, 54.0, 5), (64.0, -4.0, 54.0, 5)]     # Mitte x, y, Laenge, Geschosse
DEPTH = 12.0
KG = (0.0, -62.0)                                    # Kindergarten
FENCE_Y = -150.0
WARMC = np.array((1.0, 0.76, 0.42)); DARKC = np.array((0.045, 0.06, 0.10)); REDC = np.array((1.0, 0.16, 0.12))

def scenery():
    g = Geo(); rng = np.random.default_rng(4)
    g.quads([[(-500, -500, 0), (500, -500, 0), (500, 500, 0), (-500, 500, 0)]], (0.16, 0.22, 0.20))
    for x0, y0, x1, y1 in ((-140, -34, 140, -28), (-4, -140, 4, 44), (-100, 30, 100, 34), (-140, -124, 140, -116)):       # Wege, Strasse
        g.quads([[(x0, y0, 0.05), (x1, y0, 0.05), (x1, y1, 0.05), (x0, y1, 0.05)]], (0.27, 0.28, 0.30))
    for cx, cy, L, n in BLD:
        h = n * FH
        g.box((cx - L / 2, cy - DEPTH / 2, 0), (cx + L / 2, cy + DEPTH / 2, h), (0.43, 0.44, 0.46))
        g.box((cx - L / 2 - 0.3, cy - DEPTH / 2 - 0.3, h), (cx + L / 2 + 0.3, cy + DEPTH / 2 + 0.3, h + 0.5), (0.30, 0.31, 0.33))
        for k in range(1, n):                                                       # Plattenfugen
            g.box((cx - L / 2 - 0.04, cy - DEPTH / 2 - 0.04, k * FH - 0.06), (cx + L / 2 + 0.04, cy + DEPTH / 2 + 0.04, k * FH + 0.06), (0.33, 0.34, 0.36))
        for x in np.arange(cx - L / 2 + 6, cx + L / 2 - 1, 12.0):                   # Hauseingaenge
            g.box((x - 1.0, cy - DEPTH / 2 - 0.9, 0), (x + 1.0, cy - DEPTH / 2, 2.5), (0.30, 0.31, 0.34))
    kx, ky = KG
    g.box((kx - 15, ky - 6, 0), (kx + 15, ky + 6, 3.4), (0.50, 0.47, 0.40)); g.box((kx - 15.4, ky - 6.4, 3.4), (kx + 15.4, ky + 6.4, 3.8), (0.30, 0.30, 0.32))
    for x in np.arange(kx - 13, kx + 13.1, 3.25): g.box((x - 0.8, ky - 6.06, 1.1), (x + 0.8, ky - 6.0, 2.5), (0.85, 0.66, 0.40), 0.35)
    g.quads([[(kx - 16, ky - 20, 0.06), (kx + 16, ky - 20, 0.06), (kx + 16, ky - 6, 0.06), (kx - 16, ky - 6, 0.06)]], (0.36, 0.33, 0.26))  # Hof (Sand)
    g.box((kx + 9, ky - 16, 0), (kx + 12, ky - 13, 0.35), (0.46, 0.42, 0.30))                                                  # Sandkasten
    for sx in (kx - 12.0, kx - 9.6):                                                                                             # Schaukel
        g.box((sx - 0.06, ky - 15.0, 0), (sx + 0.06, ky - 14.88, 2.2), (0.6, 0.25, 0.2))
    g.box((kx - 12.06, ky - 15.0, 2.14), (kx - 9.54, ky - 14.88, 2.26), (0.6, 0.25, 0.2))
    for x, y in [(-90, -30), (-30, -30), (30, -30), (90, -30), (-60, -120), (0, -120), (60, -120), (0, 30)]:                   # Laternen
        g.box((x - 0.08, y - 0.08, 0), (x + 0.08, y + 0.08, 5.2), (0.35, 0.36, 0.38)); g.sphere((x, y, 5.3), 0.32, (1.0, 0.86, 0.60), 2.6, 8, 6)
    for i in range(9):                                                                                                           # geparkte Autos (Kaesten)
        x = -110 + i * 13 + rng.uniform(-2, 2); c = tuple(rng.uniform(0.75, 1.1) * np.array(((0.55, 0.58, 0.50), (0.42, 0.50, 0.58), (0.62, 0.56, 0.44))[i % 3]))
        if abs(x) < 8: continue
        g.box((x - 1.7, -114.6, 0.25), (x + 1.7, -113.2, 0.80), c); g.box((x - 0.9, -114.5, 0.80), (x + 0.8, -113.3, 1.30), tuple(v * 0.8 for v in c))
    return g

def windows():
    """Fenster der Suedseiten: Ort (x, y, z), Haus, Geschoss, Achse."""
    W_ = []
    for b, (cx, cy, L, n) in enumerate(BLD):
        xs = np.arange(cx - L / 2 + 2.0, cx + L / 2 - 1.0, 3.0)
        for k in range(n):
            for j, x in enumerate(xs): W_.append((x, cy - DEPTH / 2 - 0.07, k * FH + 1.65, b, k, j))
    return np.array(W_, np.float32)

def trees(rng):
    tg = Geo(); col = (0.10, 0.20, 0.15)
    tg.revolve([(0.04, 0.0), (0.04, 0.35)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.sphere((0, 0, 0.66), 0.36, col, 0.0, 8, 5)
    inst = []
    for _ in range(420):
        x, y = rng.uniform(-260, 260), rng.uniform(-135, 260)
        if any(abs(x - cx) < L / 2 + 5 and abs(y - cy) < DEPTH / 2 + 7 for cx, cy, L, n in BLD): continue
        if abs(x - KG[0]) < 20 and abs(y - KG[1] + 6) < 20: continue
        if abs(x) < 7 or abs(y + 31) < 6 or abs(y + 120) < 8 or abs(y - 32) < 5: continue
        if abs(x) < 150 and -110 < y < 30 and rng.uniform() < 0.72: continue
        inst.append([x, y, 0, rng.uniform(7, 12), *(rng.uniform(0.7, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.1)]))])
    return tg, np.array(inst, np.float32)

def kids(n, y, x0, dx, glow_idx):
    a, b = Geo(), Geo(); rng = np.random.default_rng(2)
    coats = [(0.30, 0.44, 0.64), (0.74, 0.34, 0.30), (0.62, 0.46, 0.20), (0.30, 0.50, 0.36), (0.55, 0.40, 0.60)]
    for i in range(n):
        g = a if i in glow_idx else b; sub = Geo()
        mo.person(sub, 0.001, 0.0, rng.uniform(1.02, 1.18), coats[i % 5], (0.18, 0.18, 0.22), (0.30, 0.22, 0.13), int(i % 3 == 1), z=0)
        mo._put(g, sub, x0 + i * dx, y + rng.uniform(-0.3, 0.3), 0.0, -math.pi / 2)        # schauen nach Sueden (zur Kamera)
    return a, b

class Alltag:
    name, out, DUR = "c05-alltag", "probe-alltag.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(9); self.rng = rng
        self.scene = R.mesh(scenery())
        tg, inst = trees(rng); self.trees = R.mesh(tg, inst)
        self.win = windows(); n = len(self.win)
        self.wmesh = R.mesh(Geo().box((-0.75, -0.06, -0.7), (0.75, 0.06, 0.7), (1, 1, 1)), np.zeros((n, 7), np.float32))
        self.r1, self.r2, self.wv = rng.uniform(0, 1, n), rng.uniform(0, 1, n), rng.uniform(0.75, 1.1, n)
        self.wtone = np.stack([np.ones(n), rng.uniform(0.92, 1.05, n), rng.uniform(0.75, 1.15, n)], 1)
        # "du" und drei Fenster daneben
        f = lambda b, k, j: int(np.where((self.win[:, 3] == b) & (self.win[:, 4] == k) & (self.win[:, 5] == j))[0][0])
        self.you = f(1, 2, 8); self.near = [f(1, 2, 7), f(1, 3, 8), f(1, 2, 10)]
        ka, kb = kids(10, KG[1] - 10.5, KG[0] - 6.3, 1.4, set(range(9))); self.kids9, self.kid1 = R.mesh(ka), R.mesh(kb)
        # Zaun im Vordergrund (Sinnbild der Grenze) und zwei Kinder dahinter
        g = Geo(); L = []
        for x in np.arange(-120, 120.1, 3.0): g.box((x - 0.06, FENCE_Y - 0.06, 0), (x + 0.06, FENCE_Y + 0.06, 3.2), (0.50, 0.52, 0.55))
        for z in np.linspace(0.2, 3.1, 13): L.append(np.array([[-120, FENCE_Y, z], [120, FENCE_Y, z]], np.float32))
        for x in np.arange(-120, 120.1, 0.5): L.append(np.array([[x, FENCE_Y, 0.1], [x, FENCE_Y, 3.1]], np.float32))
        self.fposts, self.fwire = R.mesh(g), R.lines(L)
        g = Geo()
        for i, (x, h, c, sk) in enumerate(((-1.6, 1.30, (0.62, 0.46, 0.20), 0), (-0.5, 1.02, (0.30, 0.44, 0.64), 0), (0.9, 1.16, (0.74, 0.34, 0.30), 1))):
            sub = Geo(); mo.person(sub, 0.001, 0.0, h, c, (0.18, 0.18, 0.22), (0.30, 0.22, 0.13), sk, z=0)
            mo._put(g, sub, x + 1.8, FENCE_Y + 3.0 + 0.4 * i, 0.0, -math.pi / 2)
        self.fkids = R.mesh(g)

    def cam(self, ta):
        wx, wy, wz = self.win[self.you][:3]; kx, ky = KG
        K = [(A0, (0, 0, 10, 340, 22, 30)), (353.2, (0, 10, 14, 235, 6, 15)), (355.6, (0, 10, 14, 228, 2, 14)),
             (359.4, (kx, ky - 10.5, 0.8, 17, -24, 15)), (362.6, (kx, ky - 10.5, 0.8, 15, -4, 13)),
             (367.6, (0, 20, 14, 215, -14, 13)), (376.8, (0, 26, 15, 205, 8, 11)),
             (384.4, (wx, wy, wz, 62, 14, 5)), (391.8, (wx, wy, wz, 44, -8, 3)),
             (396.0, (0, 20, 14, 225, -10, 13)), (418.4, (0, 20, 14, 262, 10, 18)),
             (422.2, (0, FENCE_Y, 2.2, 46, 0, 4)), (438.4, (1.4, FENCE_Y + 1.5, 1.3, 22, -8, 3)), (A1, (1.4, FENCE_Y + 2.6, 0.95, 9.5, -14, 2.5))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); n = len(self.win)
        R.env.update(sunDir=(0.35, -0.55, 0.75), sunCol=(0.60, 0.72, 1.0), skyCol=(0.21, 0.26, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
        R.lights = [((-30, -30, 5.3), 34.0, (0.9, 0.72, 0.45)), ((30, -30, 5.3), 34.0, (0.9, 0.72, 0.45)), ((0, -74, 3.0), 26.0, (0.9, 0.70, 0.42)), ((0, FENCE_Y + 4, 3.0), 16.0, (0.55, 0.45, 0.32))]
        R.hide = 0.0
        R.begin(cam, fog=0.9 / max(cam.dist * 10, 1500.0))
        R.draw(self.scene); R.draw(self.trees)
        # ---- Fenster
        frac = 0.22 + 0.50 * ramp(ta, 347.0, 354.0)
        lit = self.r1 < frac
        equal = pulse(ta, 367.9, 371.0, 0.6, 0.8)                                 # "no rich and no poor": alle gleich
        quiet = ramp(ta, 373.3, 376.4) * (1 - 0.0)                                # "keep your mouth shut": gedaempft
        bright = (self.wv * (1 - equal) + 0.95 * equal) * (1.25 - 0.62 * quiet)
        tone = self.wtone * (1 - equal) + equal
        C = np.where(lit[:, None], WARMC[None] * tone * bright[:, None] * 1.25, DARKC[None])
        inf = self.r2 < 0.075 * ramp(ta, 380.8, 388.0)                             # Zutraeger: Anteil ist ein Sinnbild, keine Zahl
        infk = np.clip((0.075 * ramp(ta, 380.8, 388.0) - self.r2) * 60, 0, 1)[:, None] * (1 - ramp(ta, 416.5, 418.5))
        C = C * (1 - infk) + (REDC[None] * 1.7) * infk
        you = pulse(ta, 383.6, 418.0, 0.6, 1.0); gone = ramp(ta, 398.8, 400.2)
        C[self.you] = C[self.you] * (1 - you) + (np.array((1.0, 0.70, 0.25)) * 2.2 * (1 - gone) + DARKC * gone) * you
        for i, tt in zip(self.near, (385.4, 387.9, 388.9)):
            u = ramp(ta, tt, tt + 0.5) * (1 - ramp(ta, 416.5, 418.5)); C[i] = C[i] * (1 - u) + REDC * 2.0 * u
        inst = np.concatenate([self.win[:, :3], np.ones((n, 1), np.float32), C.astype(np.float32)], 1)
        R.draw(R.instances(self.wmesh, inst), lit=0, emis=0.0)
        # ---- Kinder
        kg = pulse(ta, 359.6, 362.6, 0.4, 0.6)
        R.draw(self.kids9, glow=tuple(0.5 * kg * c for c in (1.0, 0.62, 0.18))); R.draw(self.kid1)
        # ---- Zaun
        fz = ramp(ta, 418.6, 420.6)
        if fz > 0:
            R.draw(self.fkids, glow=tuple(0.45 * pulse(ta, 439.9, A1 + 2, 0.5, 0.5) * c for c in (1.0, 0.62, 0.18)))
            R.draw(self.fposts)
            R.line(self.fwire, (0.70, 0.74, 0.80), 1.5, 0.9 * fz, 0.8)

        # ============================ Schrift
        o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=56):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=196):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        head("DID EVERYBODY WANT OUT?", pulse(ta, 347.2, 353.2), "NO" if ta > 350.6 else None)
        head("A PLACE YOU CAN LIVE", pulse(ta, 353.5, 371.0), None)
        for i, (tt, s) in enumerate(((355.7, "EVERYBODY HAS A JOB"), (357.4, "RENT COSTS NEXT TO NOTHING"), (359.6, "9 OUT OF 10 CHILDREN: A PLACE IN KINDERGARTEN"))):
            item(i, s, pulse(ta, tt, 367.8), AMBER if i == 2 and ta < 362.8 else TEXT, 176)
        item(0, "SOME TRULY BELIEVE IN THE IDEA:", pulse(ta, 364.8, 371.0), TEXT_DIM, 176)
        item(1, "NO RICH AND NO POOR", pulse(ta, 367.9, 371.0), TEXT, 176)
        head("THE PRICE", pulse(ta, 371.2, 377.0), "KEEP YOUR MOUTH SHUT" if ta > 373.3 else None, AMBER)
        head("THE STASI", pulse(ta, 377.3, 391.8), "SECRET POLICE", RED)
        item(0, "TENS OF THOUSANDS OF OFFICERS", pulse(ta, 380.9, 391.8)); item(1, "FAR MORE SECRET INFORMERS", pulse(ta, 383.4, 391.8), RED)
        wp = lambda i, dz=0.0: tuple(self.win[i][:3] + np.array([0, -0.1, dz]))
        o.tag(wp(self.you), "YOU", pulse(ta, 384.2, 392.0), -90, 70, 26, AMBER)
        for i, tt, s, dx, dy in zip(self.near, (385.4, 387.9, 388.9), ("YOUR COLLEAGUE?", "YOUR NEIGHBOUR?", "YOUR BEST FRIEND?"), (-120, -60, 120), (-40, -110, -60)):
            o.tag(wp(i), s, pulse(ta, tt, 392.0), dx, dy, 24, RED)
        o.text((W / 2, 930), "YOU NEVER KNOW", "Inter-Bold.otf", 34, TEXT, pulse(ta, 390.4, 392.2, 0.3, 0.4), "m", 4.0)
        head("SAY THE WRONG THING", pulse(ta, 392.2, 402.6), None)
        for i, (tt, s, c) in enumerate(((393.6, "NO UNIVERSITY", TEXT), (395.4, "NO GOOD JOB", TEXT), (398.9, "SAY IT OUT LOUD: PRISON, UP TO 10 YEARS", RED))):
            item(i, s, pulse(ta, tt, 402.6), c, 176)
        a = pulse(ta, 402.9, 411.0); num = int(round(200000 * ramp(ta, 404.4, 406.6) / 1000.0)) * 1000
        head(("AROUND " if num >= 200000 else "") + f"{num:,}", a, "LOCKED UP FOR POLITICAL REASONS · OVER FOUR DECADES", TEXT, 72)
        head("YOU CAN'T SIMPLY LEAVE", pulse(ta, 409.4, 418.4), None)
        for i, (tt, s) in enumerate(((411.4, "LEAVING WITHOUT PERMISSION: A CRIME"), (413.9, "TRYING TO: A CRIME"), (415.6, "PREPARING TO: A CRIME"))):
            item(i, s, pulse(ta, tt, 418.4), RED if i == 2 else TEXT, 176)
        # Zeitachse 1961 - 1979 - 1989
        a = pulse(ta, 421.6, A1 + 2, 0.6, 0.5)
        if a > 0:
            x0, x1, y = 420.0, 1500.0, 170.0; xs = lambda yr: x0 + (x1 - x0) * (yr - 1961) / 28.0
            know = pulse(ta, 421.9, 426.4, 0.5, 0.9)                                # "we know": Stueck nach 1979 sichtbar, dann nicht mehr
            o.line([(x0, y), (xs(1979), y)], TEXT, 3.0, a)
            for i in range(14):                                                    # Zukunft: gestrichelt
                xa = xs(1979) + (x1 - xs(1979)) * i / 14.0; o.line([(xa + 4, y), (xa + (x1 - xs(1979)) / 14.0 - 8, y)], TEXT_DIM, 2.0, a * (0.25 + 0.75 * know))
            for yr, col, al in ((1961, TEXT, 1.0), (1979, AMBER, 1.0), (1989, TEXT, know)):
                o.dot((xs(yr), y), 8 if yr == 1979 else 6, col, a * al); o.text((xs(yr), y - 54), str(yr), "InterDisplay-Bold.otf", 34, col, a * al, "m", 1.0)
            o.text((xs(1961), y + 22), "THE WALL GOES UP", "Inter-SemiBold.otf", 17, TEXT_DIM, a, "m", 2.0)
            o.text((xs(1989), y + 22), "THE BORDER COMES DOWN", "Inter-SemiBold.otf", 17, TEXT_DIM, a * know, "m", 2.0)
            o.text((xs(1989), y + 22), "?", "InterDisplay-Bold.otf", 34, TEXT_DIM, a * ramp(ta, 426.4, 427.2), "m", 1.0)
            o.text((xs(1979), y + 22), "NOW", "Inter-SemiBold.otf", 17, AMBER, a * ramp(ta, 425.5, 426.2), "m", 2.0)
            b = a * ramp(ta, 429.8, 430.6)
            o.line([(x0, y + 62), (x0, y + 74), (xs(1979), y + 74), (xs(1979), y + 62)], AMBER, 2.0, b)
            o.text(((x0 + xs(1979)) / 2, y + 84), "18 YEARS", "Inter-Bold.otf", 26, AMBER, b, "m", 3.0)
        o.text((W / 2, 940), "EVERY YEAR IT GETS TIGHTER", "Inter-Bold.otf", 32, TEXT, pulse(ta, 432.1, 434.7, 0.3, 0.4), "m", 3.0)
        o.text((W / 2, 940), "NOBODY EXPECTS IT TO OPEN AGAIN", "Inter-Bold.otf", 32, TEXT, pulse(ta, 434.9, 438.5, 0.3, 0.4), "m", 3.0)
        o.text((W / 2, 940), "YOUR CHILDREN WILL GROW UP BEHIND THAT FENCE", "Inter-Bold.otf", 32, TEXT, pulse(ta, 439.9, 445.7, 0.3, 0.4), "m", 3.0)
        o.text((W / 2, 988), "AND THEIR CHILDREN TOO", "Inter-SemiBold.otf", 24, AMBER, pulse(ta, 443.3, 445.7, 0.3, 0.4), "m", 3.0)
        o.note("Model housing estate – a symbol, not a real place · share of red windows is illustrative, not a statistic", pulse(ta, 347.5, 418.0))
        fade = min(ramp(t, 0, 0.6), 1 - ramp(t, self.DUR - 0.4, self.DUR))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.8, fade=fade)

if __name__ == "__main__":
    run(Alltag())
