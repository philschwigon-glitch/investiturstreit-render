"""Die Rechnung und der erste Stoffkauf (9:51-10:40 der Aufnahme), Fassung 2.
Wohnzimmer (Buecher, Skizze) -> Kamera faehrt in die Rechnung: Ballon als Plan (auf 20 m verkleinertes Modell fuer 2.000 m3),
drei Tennisplaetze als Flaechenvergleich. Ladentheke (allgemeines Modell) mit misstrauischen Blicken, Poessneck von oben mit
Umland, Fahrt nach Gera ueber das Strassennetz (OSM heute), Kaufhaus in Gera, Rueckfahrt beginnt (laeuft in c09 weiter).
Dieses Modul stellt ausserdem die Karte (Klasse Karte) und die Ladenkulisse (laden) fuer c09 bereit."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo
import innen as I, orte, umland as U

A0, A1 = 590.8, 640.4
C_PLAN, C_SHOP, C_TOWN, C_GERA, C_OUT, C_BACK = 595.0, 612.8, 617.6, 629.4, 636.5, 638.5
CUTS = (C_PLAN, C_SHOP, C_TOWN, C_GERA, C_OUT, C_BACK)
AM = (1.0, 0.62, 0.18)
SC = 0.8                                        # 25 m -> 20 m: Huelle mit rund 2.000 m3
CX = 26.0                                       # Tennisplaetze neben dem Ballon
STOFF1 = [(0.66, 0.60, 0.50), (0.60, 0.56, 0.48), (0.70, 0.64, 0.52), (0.56, 0.52, 0.46)]           # erster Stoff (Farbe angenommen)
BUNT = [(0.62, 0.24, 0.20), (0.22, 0.34, 0.52), (0.70, 0.56, 0.22), (0.30, 0.46, 0.36), (0.66, 0.62, 0.54), (0.46, 0.26, 0.40), (0.76, 0.44, 0.22), (0.34, 0.38, 0.44)]
NOTE_IN = "Interior and figures are generic models – not the real rooms or people"

# ------------------------------------------------------------------------------------------------ Karte (auch fuer c09)
class Karte:
    """Poessneck mit Umland: weites Gelaende, Staedte, Strassen, Grenze (umland.Umland); OSM-Haeuser nur in der Nahsicht."""
    def __init__(self, R=None):
        self.R = R = R or Renderer(); self.w = w = Welt("poessneck"); px, py = orte.PN[0], orte.PN[1]; self.hp = float(w.height(px, py)[0])
        cx, cy = 600.0, 23500.0
        self.um = U.Umland(R, w, hole=(cx - 4150, cx + 4150, cy - 3550, cy + 3550))
        self.t_near = R.mesh(w.terrain(cx - 4200, cx + 4200, cy - 3600, cy + 3600, 25.0, forest=False))
        self.houses = R.mesh(w.houses(7.5)); big, small = w.roads(); self.r_big, self.r_small = R.lines(big), R.lines(small)
        self.car = R.mesh(orte.gespann(haenger=False)); self.rig = R.mesh(orte.gespann()); self.beam = R.mesh(I.beams())
        self.dot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32))
        B = w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]           # Grenze genau suedlich

    def grenzpunkt(self, cam, want=(0.5, 0.80)):
        """Bildpunkt auf der Grenze (fuer die Beschriftung): der sichtbare Punkt, der want (Anteil von W, H) am naechsten liegt."""
        best = None; zs = self.zs(cam)
        for p in self.um.border_pts[::40]:
            q = cam.px((p[0], p[1], p[2] * zs))
            if not q or not (160 < q[0] < W - 160 and 120 < q[1] < H - 90): continue
            e = (q[0] - want[0] * W) ** 2 + (q[1] - want[1] * H) ** 2
            if best is None or e < best[0]: best = (e, (q[0], q[1] - 34))
        return best[1] if best else None

    def zs(self, cam):
        return 1.0 + 1.2 * ramp(math.log10(cam.dist), 3.9, 4.4)

    def draw(self, cam, ta, glow=0.16, **kw):
        R = self.R; d = cam.dist; ld = math.log10(d)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
        R.hide = 0.0; R.lights = []
        R.begin(cam, zs=self.zs(cam), z0=0.0)
        self.um.ground(); R.draw(self.t_near)
        near = 1 - ramp(ld, 4.0, 4.35)
        if near > 0:
            R.draw(self.houses, alpha=min(near, 0.9999) if near < 1 else 1.0, glow=tuple(glow * c for c in (1.0, 0.78, 0.46)))
            R.line(self.r_big, (0.66, 0.62, 0.50), 7.0, 0.65 * near, 0.6, meters=True)
            R.line(self.r_small, (0.48, 0.46, 0.40), 3.0, 0.4 * near * (1 - ramp(ld, 3.6, 3.95)), 0.5, meters=True)
        self.um.draw(cam, ta=ta, **kw)

    def wagen(self, cam, p, ang, haenger=False, k0=1.0):
        """Auto auf der Karte: nah als Modell (mit der Entfernung vergroessert), fern als heller Punkt mit Lichtkegel."""
        R = self.R; d = cam.dist; k = k0 * float(np.clip(d / 150.0, 1.0, 46.0)); M = U.place(p[0], p[1], p[2], ang, k)
        R.draw(self.rig if haenger else self.car, M, glow=(0.05, 0.05, 0.04))
        kb = max(k, d / 240.0); R.draw(self.beam, U.place(p[0], p[1], p[2] + 0.3 * k, ang, kb), alpha=0.16, lit=0, depth_write=False)
        a = ramp(d, 1500.0, 5000.0)
        if a > 0:
            R.draw(R.instances(self.dot, np.array([[p[0], p[1], p[2] + d * 0.004, d * 0.0055, 1.0, 0.86, 0.55]], np.float32)), emis=2.2, lit=0, alpha=min(a, 0.9999) if a < 1 else 1.0)

# ------------------------------------------------------------------------------------------------ Laden (auch fuer c09)
def ballen(col, r=0.10, L=0.46):
    """Stoffballen, Achse laengs y, liegt auf z=0."""
    g = Geo(); g.revolve([(0.0, -L / 2), (r, -L / 2), (r, L / 2), (0.0, L / 2)], 10, col, smooth=False)
    g.revolve([(0.0, -L / 2 - 0.004), (r * 0.35, -L / 2 - 0.004)], 8, (0.80, 0.76, 0.66), smooth=False); g.revolve([(0.0, L / 2 + 0.004), (r * 0.35, L / 2 + 0.004)], 8, (0.80, 0.76, 0.66), smooth=False)
    out = Geo(); I.add(out, g, I.tr(0, 0, r) @ I.rx(math.pi / 2)); return out

def stapel(farben, n=4, L=1.3, r=0.11, seed=2):
    """Pyramide aus Ballen (Achse laengs x), Fuss auf z=0, Mitte im Ursprung."""
    g = Geo(); rng = np.random.default_rng(seed); k = 0
    for row in range(n):
        for i in range(n - row):
            y = (i - (n - row - 1) / 2) * 2.05 * r; z = row * 1.78 * r
            b = ballen(tuple(np.array(farben[k % len(farben)]) * rng.uniform(0.9, 1.08)), r, L * rng.uniform(0.92, 1.0)); k += 1
            I.add(g, b, I.tr(rng.uniform(-0.03, 0.03), y, z) @ I.rz(math.pi / 2))
    return g

def laden(farben=BUNT, seed=3):
    """Stoffabteilung eines Kaufhauses (allgemeines Modell), 9 x 6,4 m, offen nach Sueden und Osten. Theke laengs x.
    Rueckgabe: (Geo, Anker). Anker: 'verk' (x, y, winkel) hinter der Theke, 'kunden' [(x, y, winkel)], 'gaffer', 'theke' (Mitte, Hoehe),
    'kasse', 'lampe', 'mitte', 'tuer'."""
    w, d, h = 9.0, 6.4, 3.1; rng = np.random.default_rng(seed)
    g = I.room(w, d, h, wall=(0.58, 0.58, 0.50), floor=(0.33, 0.31, 0.27), pattern=None, door=("w", 1.6))
    for i in range(int(w / 0.9) + 1):                                              # Linoleum: helle Fugen
        g.box((i * 0.9 - 0.006, 0, 0.012), (i * 0.9 + 0.006, d, 0.014), (0.42, 0.40, 0.36))
    wd = I.WOOD; dk = I.WOOD_D
    # Regal an der Nordwand mit Ballen
    y0 = d - 0.52; xs = np.arange(0.5, 8.6, 1.32); zb = (0.12, 0.78, 1.44, 2.10)
    g.box((0.5, y0, 0), (xs[-1], d, 0.12), dk); g.box((0.5, y0, 2.74), (xs[-1], d, 2.80), wd)
    for x in xs: g.box((x - 0.025, y0, 0), (x + 0.025, d, 2.80), wd)
    for z in zb[1:]: g.box((0.5, y0, z - 0.02), (xs[-1], d, z + 0.02), wd)
    for x in xs[:-1]:
        for z in zb:
            r = rng.uniform(0.085, 0.11); n = int(1.22 / (2.1 * r)); rows = 2 if rng.uniform() < 0.75 else 1
            for row in range(rows):
                for i in range(n - row):
                    if rng.uniform() < 0.08: continue
                    c = tuple(np.array(farben[rng.integers(len(farben))]) * rng.uniform(0.8, 1.1))
                    I.put(g, ballen(c, r, 0.46), x + 0.07 + r + (i + 0.5 * row) * 2.1 * r, y0 + 0.26, z + 0.02 + row * 1.8 * r)
    # Theke
    g.box((1.8, 3.5, 0), (7.2, 4.2, 0.88), (0.46, 0.40, 0.30)); g.box((1.74, 3.44, 0.88), (7.26, 4.26, 0.93), wd)
    for x in np.arange(1.8, 7.21, 0.9): g.box((x - 0.02, 3.488, 0.06), (x + 0.02, 3.5, 0.84), dk)
    g.box((1.8, 3.47, 0.0), (7.2, 3.5, 0.10), dk)
    # Kasse (mechanisch), Massstab, Schere, aufgerollter Stoff
    kx, ky = 6.75, 3.86
    g.box((kx - 0.20, ky - 0.20, 0.93), (kx + 0.20, ky + 0.20, 1.10), (0.30, 0.31, 0.33)); g.box((kx - 0.20, ky + 0.02, 1.10), (kx + 0.20, ky + 0.20, 1.30), (0.34, 0.35, 0.37))
    g.quads([[(kx - 0.18, ky - 0.19, 1.10), (kx + 0.18, ky - 0.19, 1.10), (kx + 0.18, ky + 0.02, 1.24), (kx - 0.18, ky + 0.02, 1.24)]], (0.22, 0.22, 0.24))
    for i in range(5):
        for j in range(3): g.box((kx - 0.15 + i * 0.065, ky - 0.17 + j * 0.06, 1.115 + j * 0.04), (kx - 0.11 + i * 0.065, ky - 0.13 + j * 0.06, 1.13 + j * 0.04), (0.82, 0.80, 0.72))
    g.box((kx - 0.16, ky + 0.06, 1.30), (kx + 0.16, ky + 0.18, 1.36), (0.80, 0.78, 0.66), 0.3); I.limb(g, (kx + 0.20, ky + 0.1, 1.2), (kx + 0.30, ky + 0.1, 1.26), 0.012, 0.012, (0.6, 0.6, 0.62), 6)
    g.box((4.1, 3.56, 0.932), (5.1, 3.60, 0.945), (0.84, 0.70, 0.34))                                        # Meterstab
    I.put(g, I.cloth(1.6, 0.56, farben[0], 0.012, 5, 16, 6), 3.95, 3.92, 0.925); I.put(g, ballen(farben[0], 0.10, 0.60), 3.86, 3.92, 0.93)
    # Preisschilder, Wanduhr, Stuhl, Lampen
    for x in (1.2, 3.8, 6.4): g.box((x, y0 - 0.012, 2.80), (x + 0.5, y0 - 0.004, 2.98), (0.86, 0.84, 0.74), 0.15)
    uhr = Geo().revolve([(0.0, 0.0), (0.20, 0.0), (0.21, 0.035), (0.0, 0.04)], 20, (0.88, 0.86, 0.78), 0.25); I.add(g, uhr, I.tr(0.012, 4.6, 2.45) @ I.ry(math.pi / 2))
    I.put(g, I.lamp_ceiling(h, (0.92, 0.90, 0.80), 0.45), 3.0, 2.6); I.put(g, I.lamp_ceiling(h, (0.92, 0.90, 0.80), 0.45), 6.4, 2.6)
    for k, (x, y) in enumerate(((0.75, 5.2), (8.3, 4.9))):                                                    # stehende Ballen in den Ecken
        for i in range(4): g.revolve([(0.0, 0.0), (0.09, 0.0), (0.09, 1.45), (0.0, 1.45)], 10, tuple(np.array(farben[(i + k) % len(farben)]) * 0.95), center=(x + 0.2 * (i % 2), y + 0.21 * (i // 2), 0.012), smooth=False)
    an = dict(verk=(4.5, 4.78, -math.pi / 2), kunden=[(4.05, 2.98, math.pi / 2), (4.95, 2.98, math.pi / 2)], gaffer=[(7.7, 2.3, 2.5), (1.5, 2.6, 0.5), (6.6, 4.85, -2.3)],
              theke=(4.5, 3.85, 0.93), kasse=(kx, ky, 1.2), lampe=(4.5, 2.7, 2.35), mitte=(4.5, 3.6, 1.15), tuer=(0.3, 1.6, 0.0), groesse=(w, d))
    return g, an

def verkaeuferin(**kw):
    a = dict(h=1.66, coat=(0.62, 0.70, 0.80), legs=(0.20, 0.18, 0.20), hair=(0.30, 0.24, 0.20), skirt=1, long_hair=0); a.update(kw); return I.figur(**a)

# ------------------------------------------------------------------------------------------------ Plan
def courts():
    L = []; w, l = 10.97, 23.77; g = Geo(); net = Geo()
    for i in range(3):
        x0 = CX + i * (w + 3.0); y0 = -l / 2
        L.append(np.array([[x0, y0, 0.06], [x0 + w, y0, 0.06], [x0 + w, y0 + l, 0.06], [x0, y0 + l, 0.06], [x0, y0, 0.06]], np.float32))
        for sx in (1.37, w - 1.37): L.append(np.array([[x0 + sx, y0, 0.06], [x0 + sx, y0 + l, 0.06]], np.float32))
        for sy in (-6.4, 6.4): L.append(np.array([[x0 + 1.37, sy, 0.06], [x0 + w - 1.37, sy, 0.06]], np.float32))
        L.append(np.array([[x0 + w / 2, -6.4, 0.06], [x0 + w / 2, 6.4, 0.06]], np.float32))
        g.quads([[(x0, -l / 2, 0.03), (x0 + w, -l / 2, 0.03), (x0 + w, l / 2, 0.03), (x0, l / 2, 0.03)]], (1.0, 0.70, 0.30), 1.0)
        for sx in (-0.9, w + 0.9): net.box((x0 + sx - 0.05, -0.05, 0), (x0 + sx + 0.05, 0.05, 1.07), (0.75, 0.76, 0.80))
        net.box((x0 - 0.9, -0.012, 0.86), (x0 + w + 0.9, 0.012, 0.93), (0.92, 0.93, 0.96), 0.3)
        for x in np.arange(x0 - 0.9, x0 + w + 0.9, 0.45): net.box((x, -0.006, 0.05), (x + 0.03, 0.006, 0.86), (0.55, 0.58, 0.64))
        for z in np.arange(0.15, 0.86, 0.22): net.box((x0 - 0.9, -0.006, z), (x0 + w + 0.9, 0.006, z + 0.025), (0.55, 0.58, 0.64))
    return L, g, net

def wire(sc):
    """Ballon als Drahtmodell (Bahnnaehte und Ringe)."""
    prof = mo.profile(); L = []; z0 = mo.MOUTH_Z * (1 - sc)
    for a in np.linspace(0, 2 * math.pi, 16, endpoint=False): L.append(np.stack([prof[:, 0] * sc * math.cos(a), prof[:, 0] * sc * math.sin(a), prof[:, 1] * sc + z0], 1).astype(np.float32))
    th = np.linspace(0, 2 * math.pi, 65)
    for k in range(3, len(prof), 4): L.append(np.stack([prof[k, 0] * sc * np.cos(th), prof[k, 0] * sc * np.sin(th), np.full(65, prof[k, 1] * sc + z0)], 1).astype(np.float32))
    return L

class Rechnung:
    name, out, DUR = "c08-rechnung", "probe-rechnung.mp4", A1 - A0

    def __init__(self):
        self.k = k = Karte(); self.R = R = k.R; rng = np.random.default_rng(8)
        # ---- Wohnzimmer: Buecher, Papier, Skizze
        g, an = orte.wohnzimmer(); self.an = an; F, self.kopf = orte.familie_am_tisch(an)
        tx, ty, tz = an["tisch"]; tz = 0.76
        for x, y, a, c in ((tx - 0.30, 1.62, 0.1, (0.42, 0.18, 0.15)), (tx + 0.30, 1.60, 3.2, (0.18, 0.28, 0.40)), (tx - 0.26, 2.42, -0.2, (0.24, 0.36, 0.26))): I.put(g, I.book(c, open_=True), x, y, tz, a)
        for i, c in enumerate(((0.45, 0.20, 0.16), (0.20, 0.30, 0.42), (0.52, 0.44, 0.24), (0.26, 0.36, 0.28))): I.put(g, I.book(c), tx + 0.24, 2.52, tz + i * 0.036, 0.3 * i - 0.4)
        for x, y, a in ((tx + 0.28, 2.08, 0.25), (tx - 0.02, 1.38, 1.45), (tx - 0.3, 2.0, -0.1)): I.put(g, I.paper(), x, y, tz + 0.001, a)
        I.limb(g, (tx + 0.18, 1.86, tz + 0.012), (tx + 0.34, 1.92, tz + 0.012), 0.005, 0.005, (0.80, 0.62, 0.20), 6)                 # Bleistift
        I.put(g, I.bottle(), tx - 0.33, 2.62, tz)
        g.revolve([(0.0, 0.0), (0.04, 0.0), (0.045, 0.09), (0.0, 0.085)], 10, (0.80, 0.84, 0.86), 0.1, center=(tx - 0.2, 2.25, tz))
        self.room = R.mesh(g); self.fam = {n: R.mesh(f) for n, f in F.items()}
        sh = Geo(); I.put(sh, I.paper(0.30, 0.42, (0.80, 0.78, 0.68), 0.10), tx, 2.0, tz + 0.002); self.sheet = R.mesh(sh); self.sheet_p = (tx, 2.0, tz + 0.01)
        z = tz + 0.007; th = np.linspace(0, 2 * math.pi, 33); cy0 = 2.07; sk = []
        sk.append(np.stack([tx + 0.075 * np.cos(th), cy0 + 0.085 * np.sin(th) * 0.9, np.full(33, z)], 1))                         # Huelle
        sk += [np.array([[tx - 0.055, cy0 - 0.055, z], [tx - 0.014, 1.905, z]]), np.array([[tx + 0.055, cy0 - 0.055, z], [tx + 0.014, 1.905, z]])]
        sk.append(np.array([[tx - 0.02, 1.905, z], [tx + 0.02, 1.905, z], [tx + 0.02, 1.875, z], [tx - 0.02, 1.875, z], [tx - 0.02, 1.905, z]]))
        for a in (-0.5, 0.0, 0.5): sk.append(np.stack([tx + 0.075 * np.sin(a) * np.cos(th[:17] - math.pi / 2), cy0 + 0.0765 * np.sin(th[:17] - math.pi / 2), np.full(17, z)], 1))
        for k_, yy in enumerate((1.845, 1.83, 1.815)): sk.append(np.array([[tx - 0.11, yy, z], [tx - 0.11 + 0.10 + 0.03 * k_, yy, z]]))    # Rechenzeilen
        sk.append(np.array([[tx + 0.10, cy0 - 0.08, z], [tx + 0.10, cy0 + 0.08, z]]))
        self.sketch = R.lines([s.astype(np.float32) for s in sk])
        # ---- Plan
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.075, 0.10, 0.155)); self.floor = R.mesh(g)
        G1 = [np.array([[x, -70, 0.02], [x, 70, 0.02]], np.float32) for x in np.arange(-70, 110.1, 1.0) if x % 5] + [np.array([[-70, y, 0.02], [110, y, 0.02]], np.float32) for y in np.arange(-70, 70.1, 1.0) if y % 5]
        G5 = [np.array([[x, -70, 0.02], [x, 70, 0.02]], np.float32) for x in np.arange(-70, 110.1, 5.0)] + [np.array([[-70, y, 0.02], [110, y, 0.02]], np.float32) for y in np.arange(-70, 70.1, 5.0)]
        self.grid1, self.grid5 = R.lines(G1), R.lines(G5)
        envs, _ = mo.envelope(); self.env = [R.mesh(e) for e in envs]; self.wire = R.lines(wire(SC))
        self.platform = R.mesh(mo.platform()); self.people = R.mesh(mo.people())
        L, gq, net = courts(); self.court_l, self.court_f, self.net = R.lines(L), R.mesh(gq), R.mesh(net)
        g = Geo(); I.put(g, I.cast("peter", arms=((0.3, 0.4), (0.1, 0.2))), CX + 5.5, -6.0, 0, 1.2); self.scale_fig = R.mesh(g)
        zt = (mo.MOUTH_Z + mo.ENV_H) * SC + mo.MOUTH_Z * (1 - SC)
        self.dim = R.lines([np.array([[-11.5, 0, 0.05], [-11.5, 0, zt]], np.float32), np.array([[-12.3, 0, 0.05], [-10.7, 0, 0.05]], np.float32), np.array([[-12.3, 0, zt], [-10.7, 0, zt]], np.float32)]); self.zt = zt
        # ---- Laden
        g, la = laden(); self.la = la
        self.shop = R.mesh(g); self.pile = R.mesh(stapel(STOFF1, 5, 1.35, 0.115)); self.pile_small = R.mesh(stapel(STOFF1, 3, 1.3, 0.11))
        def fig(f, pos, turn=0.0):
            s = Geo(); I.put(s, f, pos[0], pos[1], 0, pos[2] + turn); return s
        vx, vy, va = la["verk"]; k1, k2 = la["kunden"]; g1, g2, g3 = la["gaffer"]
        g = Geo(); I.add(g, fig(verkaeuferin(arms=((0.75, 1.0), (0.2, 0.3)), lean=0.05, nod=0.18, turn=-0.25), (vx + 0.1, vy - 0.22, va))); self.v1 = R.mesh(g)
        g = Geo(); I.add(g, fig(I.cast("peter", arms=((0.9, 0.7), (0.2, 0.2)), nod=0.05), k1)); self.c1 = R.mesh(g)
        g = Geo()
        I.add(g, fig(I.figur(h=1.60, coat=(0.40, 0.34, 0.30), hair=(0.62, 0.60, 0.58), skirt=1, long_hair=0, turn=0.5, nod=0.05, arms=((0.5, 1.6), (0.1, 0.2))), g1))
        I.add(g, fig(I.figur(h=1.74, coat=(0.30, 0.32, 0.30), hair=(0.18, 0.15, 0.13), turn=-0.4, arms=((0.1, 0.2), (0.4, 1.3))), g2))
        I.add(g, fig(verkaeuferin(hair=(0.50, 0.34, 0.20), turn=0.5, arms=((0.3, 1.2), (0.3, 1.2))), g3)); self.stare = R.mesh(g)
        g = Geo(); I.add(g, fig(verkaeuferin(arms=((0.85, 0.9), (0.85, 0.9)), lean=0.10, nod=0.22), (vx, vy - 0.25, va))); self.v2 = R.mesh(g)
        g = Geo(); I.add(g, fig(I.cast("peter", arms=((0.8, 0.8), (0.15, 0.2)), nod=0.08, turn=-0.15), k1)); I.add(g, fig(I.cast("guenter", arms=((0.15, 0.2), (0.7, 1.0)), nod=0.1, turn=0.2), k2)); self.c2 = R.mesh(g)
        g = Geo()                                                                                  # hinaus: beide tragen Ballen zur Tuer
        for key, (x, y, a), st in (("peter", (2.4, 1.75, math.pi * 0.97), 0.8), ("guenter", (3.9, 2.1, math.pi * 0.95), -0.7)):
            f = I.cast(key, arms=((0.75, 1.15), (0.75, 1.15)), step=st, lean=0.08); s = Geo(); I.add(s, f)
            for j, (bx, bz, br) in enumerate(((0.34, 1.24, 0.10), (0.40, 1.43, 0.09))): I.add(s, ballen(STOFF1[j], br, 0.9), I.tr(bx, 0, bz))
            I.put(g, s, x, y, 0, a)
        self.c3 = R.mesh(g)
        g = Geo(); cart = Geo(); cart.box((-0.7, -0.4, 0.16), (0.7, 0.4, 0.22), I.WOOD_L)                # Karren mit dem Rest an der Tuer
        for sx in (-0.5, 0.5):
            for sy in (-0.42, 0.42): I.add(cart, I.wheel(0.11, 0.05), I.tr(sx, sy, 0.11))
        I.limb(cart, (0.7, -0.3, 0.22), (0.95, -0.3, 0.95), 0.015, 0.015, (0.3, 0.3, 0.32), 6); I.limb(cart, (0.7, 0.3, 0.22), (0.95, 0.3, 0.95), 0.015, 0.015, (0.3, 0.3, 0.32), 6); I.limb(cart, (0.95, -0.3, 0.95), (0.95, 0.3, 0.95), 0.015, 0.015, (0.3, 0.3, 0.32), 6)
        I.add(cart, stapel(STOFF1, 4, 1.2, 0.11, 6), I.tr(0, 0, 0.22)); I.put(g, cart, 1.25, 1.2, 0, 0.5); self.cart = R.mesh(g); self.cart_p = (1.25, 1.2, 1.1)
        # ---- Fahrt
        self.L = L = k.um.route(orte.PN, orte.GERA); self.Ltot = U.length(L); self.trail = R.lines(L + np.array([0, 0, 30.0], np.float32)); self.Lb = L[::-1].copy()
        self.hg = float(k.w.height(orte.GERA[0], orte.GERA[1])[0]); print("Poessneck -> Gera ueber die Strasse: %.1f km" % (self.Ltot / 1000), flush=True)

    # Fahrt hin (623.8-629.2) und Beginn der Rueckfahrt (ab 638.8; c09 fuehrt sie bis 642.0 zu Ende)
    def s_hin(self, ta): return self.Ltot * ease((ta - 623.8) / 5.4)
    @staticmethod
    def s_back(ta, Ltot): return Ltot * ease((ta - 638.8) / 3.2)

    def cam(self, ta):
        px, py, hp = orte.PN[0], orte.PN[1], self.k.hp; an, la = self.an, self.la; tx, ty = an["tisch"][:2]; mx, my = (px + orte.GERA[0]) / 2, (py + orte.GERA[1]) / 2
        c1 = U.along(self.L, self.s_hin(625.3))[0]; cb = U.along(self.Lb, self.s_back(A1, self.Ltot))[0]; lx, ly, lz = la["mitte"]
        K = [(A0, (2.9, 2.0, 1.0, 9.2, -30, 21)), (593.2, (3.8, 2.0, 0.9, 5.0, -44, 30)), (C_PLAN, (tx, 2.0, 0.78, 1.25, -62, 60)),
             (C_PLAN, (0, 0, 1.0, 7.5, -62, 56)), (598.6, (0, 0, 1.3, 9.0, -34, 9)), (600.2, (0, 0, 1.4, 10.0, -28, 9)), (602.6, (0, 0, 10.5, 62, -14, 5)),
             (606.8, (0, 0, 10.5, 58, 6, 6)), (610.6, (22, 0, 4, 104, 22, 30)), (C_SHOP, (24, 0, 4, 100, 28, 32)),
             (C_SHOP, (lx + 1.9, ly - 0.1, lz + 0.1, 8.2, -42, 16)), (C_TOWN, (lx + 1.7, ly + 0.3, lz + 0.2, 6.8, -30, 13)),
             (C_TOWN, (px, py, hp, 4200, 24, 36)), (623.6, (px, py, hp, 5600, 46, 31)), (625.3, (c1[0], c1[1], hp, 11000, 52, 33)),
             (627.6, (mx, my - 4000, hp, 80000, 26, 44)), (C_GERA, (mx - 3000, my - 13000, hp, 125000, 16, 50)),
             (C_GERA, (lx, ly, lz, 8.6, -22, 17)), (634.6, (lx + 0.2, ly + 0.3, lz + 0.15, 5.4, -46, 13)), (C_OUT, (lx + 0.3, ly + 0.4, lz + 0.15, 5.0, -52, 12)),
             (C_OUT, (2.6, 1.9, 1.0, 7.4, -68, 14)), (C_BACK, (2.3, 1.8, 1.0, 6.4, -58, 12)),
             (C_BACK, (mx - 3000, my - 10000, hp, 115000, 14, 48)), (A1, (cb[0], cb[1], hp, 42000, 8, 42))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def innen(self, cam, lamp, power=9.0, fog=0.0):
        R = self.R
        R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.34, 0.46), skyCol=(0.17, 0.18, 0.24), gndCol=(0.05, 0.05, 0.07), stars=0.6)
        R.hide = 0.0; R.lights = [(lamp, power, orte.WARM)]; R.begin(cam, fog=fog)

    def frame(self, t):
        R, k = self.R, self.k; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); an, la = self.an, self.la
        fade = min([ramp(t, 0, 0.5)] + [1 - pulse(ta, c - 0.35, c + 0.35, 0.35, 0.35) for c in CUTS])       # kein Abblenden am Ende: die Fahrt laeuft in c09 weiter
        G = lambda a, b, kk=0.5: tuple(c * kk * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        if ta < C_PLAN:                                                         # ---------------- Wohnzimmer: Buecher und Skizze
            self.innen(cam, an["lampe"], 9.0 - 5.0 * ramp(ta, 592.8, C_PLAN)); R.draw(self.room)
            for n, m in self.fam.items(): R.draw(m)
            R.draw(self.sheet, glow=tuple(0.16 * ramp(ta, 592.6, 594.6) * c for c in AM), emis=1.0)
            R.line(self.sketch, (0.03, 0.05, 0.16), 0.009, 1.0, 1.0, meters=True)
            o.note(NOTE_IN, pulse(ta, A0 + 0.5, C_PLAN - 0.4))
        elif ta < C_SHOP:                                                       # ---------------- die Rechnung als Plan
            R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=0.0)
            R.lights = [((6, -8, 6), 26.0, (1.2, 0.95, 0.68)), ((-6, -8, 16), 60.0, (0.9, 0.80, 0.66)), ((CX + 17, -6, 12), 60.0, (0.5, 0.45, 0.38))]; R.hide = 0.0
            R.begin(cam, fog=0.0016, sky=0.4); R.draw(self.floor)
            ga = 1 - ramp(d, 30.0, 70.0); R.line(self.grid1, (0.40, 0.52, 0.76), 1.0, 0.22 * ga, 0.7); R.line(self.grid5, (0.42, 0.54, 0.80), 1.3, 0.34, 0.8)
            R.draw(self.platform, glow=G(596.0, 598.5, 0.55)); R.draw(self.people, glow=G(594.6, 596.2, 0.5))
            vol = pulse(ta, 602.2, 606.6, 0.5, 0.8); fab = pulse(ta, 606.8, 612.6, 0.5, 0.5); show = ramp(ta, 600.2, 602.0)
            M = np.diag([SC, SC, SC, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - SC)
            if show > 0:
                for e in self.env:
                    R.draw(e, M, alpha=min(0.9999, show) if show < 1 else 1.0, tint=(0.52, 0.58, 0.70, 0.90), emis=0.0,
                           glow=tuple(v + w_ for v, w_ in zip((0.10 * vol, 0.16 * vol, 0.30 * vol), tuple(0.30 * fab * c for c in AM))))
                R.line(self.wire, (0.80, 0.88, 1.0), 1.3, 0.5 * show, 1.2); R.line(self.dim, TEXT, 1.6, show * (1 - ramp(ta, 609.8, 610.6)), 1.2)
            ct = ramp(ta, 610.2, 611.0)
            if ct > 0:
                R.line(self.court_l, (0.92, 0.94, 0.98), 2.0, ct, 1.4); R.draw(self.net, alpha=min(ct, 0.9999) if ct < 1 else 1.0); R.draw(self.scale_fig, alpha=min(ct, 0.9999) if ct < 1 else 1.0)
                R.draw(self.court_f, alpha=0.32 * ramp(ta, 610.6, 612.0), lit=0, emis=0.2)
            o.tag((0.0, 0.0, 2.0), "8 PEOPLE", pulse(ta, 594.8, 601.6), 150, -150, 28)
            o.tag((0.7, -0.7, 0.6), "THE PLATFORM · THE GAS BOTTLES", pulse(ta, 596.1, 601.6), 150, 40, 24)
            a = pulse(ta, 598.7, 602.0, 0.3, 0.4); o.text((W / 2, 150), "750 KG", "InterDisplay-Bold.otf", 84, AMBER, a, "m", 2.0); o.text((W / 2, 250), "TO LIFT", "Inter-SemiBold.otf", 24, TEXT_DIM, a, "m", 4.0)
            o.tag((6.5, 0, 14.0), "2,000 m³ OF HOT AIR", pulse(ta, 602.4, 606.6), 110, -60, 32, (150, 200, 255))
            q = cam.px((-11.5, 0, self.zt / 2))
            if q: o.text((q[0] - 16, q[1] - 12), "about 20 m", "Inter-SemiBold.otf", 19, TEXT_DIM, show * (1 - ramp(ta, 609.8, 610.6)), "r", 0.5)
            o.tag((5.6, -4, 9.0), "800 m² OF FABRIC", pulse(ta, 607.0, 610.4), 120, 60, 32, AMBER)
            q = cam.px((CX + 18.5, 30.0, 0.0))
            if q: a = pulse(ta, 610.7, C_SHOP - 0.3); o.text((q[0], q[1] - 78), "800 m² OF FABRIC", "InterDisplay-Bold.otf", 40, AMBER, a, "m", 1.0); o.text((q[0], q[1] - 30), "ABOUT THREE TENNIS COURTS", "Inter-SemiBold.otf", 22, TEXT, a, "m", 3.0)
            o.note("Plan model: the later balloon's shape scaled to about 20 m (2,000 m³) · figures are symbols", pulse(ta, 600.2, C_SHOP - 0.4))
        elif ta < C_TOWN:                                                       # ---------------- Ladentheke: alle schauen
            self.innen(cam, la["lampe"], 11.0); R.draw(self.shop)
            tx_, ty_, tz_ = la["theke"]; R.draw(self.pile, U.place(2.85, ty_, tz_, 0.0), glow=G(C_SHOP + 0.3, C_TOWN, 0.22))
            R.draw(self.v1, glow=G(614.2, C_TOWN, 0.16)); R.draw(self.c1); R.draw(self.stare, glow=G(615.2, C_TOWN, 0.12))
            o.picture("b-verkaeuferin", ta, 613.7, C_TOWN - 0.25, "r", 640, 150)
            o.text((W / 2 - 330, 950), "What does anyone need that much for?", "Inter-SemiBold.otf", 32, TEXT, pulse(ta, 614.6, C_TOWN - 0.3, 0.3, 0.3), "m", 0.5)
            o.note("Shop, counter and figures are generic models", pulse(ta, C_SHOP + 0.5, C_TOWN - 0.4))
        elif ta < C_GERA or ta >= C_BACK:                                       # ---------------- Karte: Poessneck, Fahrt nach Gera / zurueck
            know = pulse(ta, 620.4, 624.4, 0.8, 1.2); k.draw(cam, ta, glow=0.16 + 0.55 * know); zs = k.zs(cam)
            if ta < C_GERA:
                s = self.s_hin(ta); p, ang = U.along(self.L, s); R.line(self.trail, AMBER, 3.0, 0.9 * ramp(ta, 623.8, 624.4), 1.8, to=s / self.Ltot, depth=False)
                if ta > 623.3: k.wagen(cam, p, ang)
            else:
                s = self.s_back(ta, self.Ltot); p, ang = U.along(self.Lb, s); R.line(self.trail, AMBER, 3.0, 0.9, 1.8, to=1 - s / self.Ltot, depth=False); k.wagen(cam, p, ang)
            k.um.labels(o, cam, big=("Pößneck", "Gera") if ta > 626.4 else ("Pößneck",), skip=() if d > 9000 else ("Pößneck",))
            if d <= 9000: o.tag((orte.PN[0], orte.PN[1], (k.hp + 30) * zs), "PÖSSNECK", pulse(ta, C_TOWN + 0.4, 625.0), -130, -110, 34, AMBER, sub="everybody knows everybody" if ta > 621.0 else "it can't be done here")
            q = cam.px((orte.GERA[0], orte.GERA[1], self.hg * zs))
            if q and ta < C_GERA: o.text((q[0], q[1] + 16), "about 50 km by road", "Inter-SemiBold.otf", 20, TEXT, pulse(ta, 627.5, C_GERA - 0.3), "m", 0.5)
            if q and ta >= C_BACK: o.text((q[0], q[1] + 34), "850 m of fabric on board", "Inter-SemiBold.otf", 20, TEXT, ramp(ta, C_BACK + 0.3, C_BACK + 0.8), "m", 0.5)
            qb = k.grenzpunkt(cam)
            if qb and d > 60000: o.text((qb[0], qb[1]), "THE BORDER", "Inter-Bold.otf", 20, RED, ramp(d, 60000, 80000) * (pulse(ta, 627.0, C_GERA - 0.3) if ta < C_GERA else 1.0), "m", 3.0)
            o.note("Roads: today's map (© OpenStreetMap contributors) · the road actually taken is not known · street layout of Pößneck: today's map", pulse(ta, C_TOWN + 0.5, C_GERA - 0.4) if ta < C_GERA else ramp(ta, C_BACK + 0.4, C_BACK + 0.9))
        elif ta < C_OUT:                                                        # ---------------- Kaufhaus in Gera
            self.innen(cam, la["lampe"], 11.0); R.draw(self.shop)
            tx_, ty_, tz_ = la["theke"]; R.draw(self.pile, U.place(2.85, ty_, tz_, 0.0), glow=G(630.0, C_OUT, 0.14))
            R.draw(self.v2, glow=G(634.8, C_OUT, 0.34)); R.draw(self.c2, glow=G(631.0, 634.4, 0.14))
            o.text((96, 92), "GERA · THE DEPARTMENT STORE", "Inter-Bold.otf", 26, TEXT, pulse(ta, C_GERA + 0.4, 631.3), "l", 3.0)
            o.text((W / 2, 930), "“We're from a camping club.”" if ta < 632.7 else "“We're from a camping club. We need lining for tents.”", "Inter-SemiBold.otf", 34, TEXT, pulse(ta, 630.9, 634.6, 0.3, 0.3), "m", 0.5)
            o.text((W / 2, 930), "The assistant believes them.", "Inter-SemiBold.otf", 34, AMBER, pulse(ta, 634.8, C_OUT - 0.25, 0.3, 0.3), "m", 0.5)
            o.note("Shop, counter and figures are generic models – not the real store or people", pulse(ta, C_GERA + 0.5, C_OUT - 0.4))
        else:                                                                   # ---------------- hinaus mit 850 Metern
            self.innen(cam, la["lampe"], 11.0); R.draw(self.shop)
            tx_, ty_, tz_ = la["theke"]; R.draw(self.pile_small, U.place(2.85, ty_, tz_, 0.0)); R.draw(self.v2)
            R.draw(self.c3, glow=G(C_OUT + 0.2, C_BACK, 0.16)); R.draw(self.cart, glow=G(C_OUT + 0.2, C_BACK, 0.2))
            o.tag(self.cart_p, "850 METRES OF FABRIC", pulse(ta, C_OUT + 0.4, C_BACK - 0.3), -200, -40, 34, AMBER)
            o.note("Shop, counter and figures are generic models · fabric colour assumed", pulse(ta, C_OUT + 0.4, C_BACK - 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Rechnung())
