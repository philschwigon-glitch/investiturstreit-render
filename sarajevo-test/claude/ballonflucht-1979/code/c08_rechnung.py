"""Die Rechnung und der erste Stoffkauf (9:51-10:40 der Aufnahme), Fassung 3 (Rueckmeldung 5).
Wohnzimmer (Buecher, Skizze) -> Ueberblendung in die Rechnung: Ballon als Plan (auf 20 m verkleinertes Modell fuer 2.000 m3),
drei Tennisplaetze als Flaechenvergleich. Ladentheke (allgemeines Modell) mit misstrauischen Blicken, Poessneck von oben mit
Umland, Fahrt nach Gera (umland.Fahrt: erst nah in echtem Tempo, dann Uebersicht), Kaufhaus in Gera, Rueckfahrt beginnt
(laeuft in c09 weiter). Einstellungen werden ueberblendet (schnitt()), nie ueber Schwarz.
Dieses Modul stellt ausserdem Karte, Ladenkulisse, sitz() und schnitt() fuer c09 bereit."""
import math, sys, os, bisect, types
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo
import innen as I, orte, umland as U
import blase
from c06_poessneck import Leben, plus

A0, A1 = 590.8, 640.4
C_PLAN, C_SHOP, C_TOWN, C_NAH, C_FERN, C_GERA, C_OUT, C_BACK = 595.0, 612.8, 617.6, 623.5, 626.4, 629.6, 636.5, 638.6
T_HOME = 642.0                                  # Ende der Rueckfahrt (in c09)
AM = (1.0, 0.62, 0.18)
SC = 0.8                                        # 25 m -> 20 m: Huelle mit rund 2.000 m3
CX = 26.0                                       # Tennisplaetze neben dem Ballon
TW, TL_ = 10.97, 23.77                          # Tennisplatz (Doppelfeld) in Metern – massstaeblich
FL = 800.0 / (3 * TW)                           # Laenge der Stoffflaeche: 800 m2 auf der Breite von drei Plaetzen (24,31 m; drei Plaetze = 782 m2)
T_BAHN = (608.3, 610.0)                         # die 800 m2 legen sich Bahn fuer Bahn neben den Ballon ("…800 square meters of fabric" bis 610,08)
T_PLATZ = (610.65, 611.10, 611.55)              # "that's about three tennis courts" (610,6–612,4): die drei Plaetze nacheinander
STOFF1 = [(0.66, 0.60, 0.50), (0.60, 0.56, 0.48), (0.70, 0.64, 0.52), (0.56, 0.52, 0.46)]           # erster Stoff (Farbe angenommen)
BUNT = [(0.62, 0.24, 0.20), (0.22, 0.34, 0.52), (0.70, 0.56, 0.22), (0.30, 0.46, 0.36), (0.66, 0.62, 0.54), (0.46, 0.26, 0.40), (0.76, 0.44, 0.22), (0.34, 0.38, 0.44)]
NOTE_IN = "Interior and figures are generic models – not the real rooms or people"
NOTE_MAP = "Roads, villages: today's map (© OpenStreetMap contributors) · houses and trees schematic · the road actually taken is not known"
MAP_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
ROOM_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.34, 0.46), skyCol=(0.17, 0.18, 0.24), gndCol=(0.05, 0.05, 0.07), stars=0.6)

# ------------------------------------------------------------------------------------------------ Schnitt, Sitzen (auch fuer c09)
def schnitt(sz, t, X=0.5):
    """Bild zur Szenenzeit t. sz.T = Anfangszeiten der Einstellungen (Aufnahmezeit), sz.shot(i, ta) rendert Einstellung i –
    auch bis X/2 ausserhalb ihrer Zeit. An jeder Grenze wird X Sekunden ueberblendet (Regel H: kein Schwarzbild, kein Aufploppen)."""
    ta = t + sz.A0; T = sz.T; i = min(max(0, bisect.bisect_right(T, ta) - 1), len(T) - 1); im = sz.shot(i, ta)
    if i + 1 < len(T) and ta > T[i + 1] - X / 2: j, c = i + 1, T[i + 1]
    elif i > 0 and ta < T[i] + X / 2: j, c = i - 1, T[i]
    else: return im
    u = ramp(ta, c - X / 2, c + X / 2); other = sz.shot(j, ta); a, b = (im, other) if j > i else (other, im)
    return (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)

def sitz(g, key, stuhl, links=None, rechts=None, vor=0.06, **kw):
    """Figur auf einen Stuhl (x, y, winkel) setzen. links/rechts = Weltpunkt, den die Hand beruehrt (Mitte der Hand, also rund
    5 cm ueber der Flaeche), oder None = Hand im Schoss. Rueckgabe: Figur (mit .head in Figurkoordinaten)."""
    x, y, a = stuhl; fx, fy = x + vor * math.cos(a), y + vor * math.sin(a); s = I.CAST[key]["h"] / 1.75; hz = 0.46 + 0.09 * s
    lap = lambda sd: (0.24 * s, sd * 0.11 * s, hz + 0.115 * s)
    r = tuple(I.lokal(p, fx, fy, 0, a) if p is not None else lap(sd) for p, sd in ((links, 1), (rechts, -1)))
    f = I.cast(key, sit=True, reach=r, **kw); I.put(g, f, fx, fy, 0, a); return f

# ------------------------------------------------------------------------------------------------ Karte (auch fuer c09)
class Karte:
    """Poessneck mit Umland (umland.Umland: Gelaende, Strassen, Doerfer, EINE Grenzlinie, keine Staedtelichter);
    Haeuser von Poessneck (OSM heute) nur in der Nahsicht, weich ausgeblendet."""
    def __init__(self, R=None):
        self.R = R = R or Renderer(); self.w = w = Welt("poessneck"); px, py = orte.PN[0], orte.PN[1]
        self.um = um = U.Umland(R, w); self.hp = float(um.hz(px, py)[0])
        self.houses = R.mesh(Welt.houses(types.SimpleNamespace(osm=w.osm, height=um.hz)))
        B = w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]           # Grenze genau suedlich

    def grenzpunkt(self, cam, want=(0.5, 0.80)):
        """Bildpunkt auf der Grenze (fuer die Beschriftung): der sichtbare Punkt, der want (Anteil von W, H) am naechsten liegt."""
        best = None; zs = self.zs(cam)
        for p in (q_ for L in self.um.grenze_pts for q_ in L[::40]):
            q = cam.px((p[0], p[1], p[2] * zs))
            if not q or not (160 < q[0] < W - 160 and 120 < q[1] < H - 90): continue
            e = (q[0] - want[0] * W) ** 2 + (q[1] - want[1] * H) ** 2
            if best is None or e < best[0]: best = (e, (q[0], q[1] - 34))
        return best[1] if best else None

    def zs(self, cam):
        return 1.0 + 1.2 * ramp(math.log10(cam.dist), 3.9, 4.4)

    def draw(self, cam, ta, glow=0.16, hide=0.0, lights=(), **kw):
        R = self.R; d = cam.dist; ld = math.log10(d)
        R.env.update(**MAP_ENV); R.hide = hide; R.lights = list(lights)
        far = ramp(ld, 4.85, 5.45); R.begin(cam, zs=self.zs(cam), z0=0.0, sky=1.0 - far)
        self.um.ground(); near = 1 - ramp(ld, 3.78, 4.05)
        if near > 0: R.draw(self.houses, alpha=min(near, 0.9999) if near < 1 else 1.0, glow=tuple(glow * c for c in (1.0, 0.78, 0.46)))
        self.um.draw(cam, ta=ta, **kw)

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

TUER_Y, TUER_B, TUER_H = 1.6, 1.5, 2.10        # Ladentuer in der Westwand: Mitte, lichte Breite (zwei Fluegel), lichte Hoehe

def laden(farben=BUNT, seed=3, tuer="zu"):
    """Stoffabteilung eines Kaufhauses (allgemeines Modell), 9 x 6,4 m, offen nach Sueden und Osten. Theke laengs x.
    tuer = "zu" | "auf": zweifluegelige Tuer in der Westwand als ECHTE Oeffnung (Rueckmeldung 7: niemand geht durch eine Wand);
    "auf" = beide Fluegel nach aussen aufgeschlagen, dahinter der Flur.
    Rueckgabe: (Geo, Anker). Anker: 'verk' (x, y, winkel) hinter der Theke, 'kunden' [(x, y, winkel)], 'gaffer', 'theke' (Mitte, Hoehe),
    'kasse', 'lampe', 'mitte', 'tuer'."""
    w, d, h = 9.0, 6.4, 3.1; rng = np.random.default_rng(seed); wall = (0.58, 0.58, 0.50)
    g = I.room(w, d, h, wall=wall, floor=(0.33, 0.31, 0.27), pattern=None, open_=("s", "e", "w"))
    wd = I.WOOD; dk = I.WOOD_D
    # Westwand mit Tueroeffnung (Wand 10 cm dick), Zarge, zwei Fluegel, Flur dahinter
    y0_, y1_ = TUER_Y - TUER_B / 2, TUER_Y + TUER_B / 2; wdk = tuple(c * 0.8 for c in wall)
    for a_, b_ in ((0.0, y0_), (y1_, d)):
        g.box((-0.10, a_, 0.0), (0.0, b_, h), wall); g.box((0.0, a_ + (0.07 if a_ > 0 else 0.0), 0.0), (0.018, b_ - (0.07 if a_ == 0 else 0.0), 0.09), dk)      # Wandstuecke, Fussleiste
    g.box((-0.10, y0_, TUER_H), (0.0, y1_, h), wall)                                                              # Sturz
    for yy in (y0_ - 0.07, y1_): g.box((-0.10, yy, 0.0), (0.03, yy + 0.07, TUER_H + 0.07), dk)                    # Zarge
    g.box((-0.10, y0_ - 0.07, TUER_H), (0.03, y1_ + 0.07, TUER_H + 0.07), dk)
    blatt = (0.72, 0.68, 0.58); glas = (0.10, 0.13, 0.20); bw_ = TUER_B / 2
    def fluegel(M):
        f = Geo(); f.box((0.0, -0.02, 0.01), (bw_ - 0.01, 0.02, TUER_H - 0.01), blatt)                            # Blatt entlang +x ab der Angel
        f.box((0.10, -0.026, 1.05), (bw_ - 0.11, 0.026, TUER_H - 0.14), glas); f.box((0.10, -0.026, 0.14), (bw_ - 0.11, 0.026, 0.92), tuple(c * 0.9 for c in blatt))
        f.box((bw_ - 0.09, -0.06, 0.98), (bw_ - 0.05, 0.06, 1.10), (0.25, 0.25, 0.27)); I.add(g, f, M)
    if tuer == "auf":                                                                                             # nach aussen (in den Flur) aufgeschlagen, 96 Grad
        fluegel(I.tr(-0.07, y0_, 0) @ I.rz(math.pi / 2 + math.radians(96))); fluegel(I.tr(-0.07, y1_, 0) @ I.rz(-math.pi / 2 - math.radians(96)))
    else:
        fluegel(I.tr(-0.05, y0_, 0) @ I.rz(math.pi / 2)); fluegel(I.tr(-0.05, y1_, 0) @ I.rz(-math.pi / 2))
    g.box((-4.2, y0_ - 1.6, -0.3), (-0.10, y1_ + 1.6, 0.0), (0.26, 0.25, 0.22), 0.10)                             # Flur: Boden, Rueckwand, Seitenwaende (schwach eigenhell: kein schwarzes Loch)
    g.box((-4.3, y0_ - 1.6, 0.0), (-4.2, y1_ + 1.6, h), (0.40, 0.40, 0.36), 0.14)
    for yy in (y0_ - 1.7, y1_ + 1.6): g.box((-4.2, yy, 0.0), (-0.10, yy + 0.1, h), (0.40, 0.40, 0.36), 0.12)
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
    g.box((4.1, 3.56, 0.93), (5.1, 3.60, 0.95), (0.84, 0.70, 0.34))                                         # Meterstab (stumpf auf der Platte)
    I.put(g, I.cloth(1.6, 0.50, farben[0], 0.012, 5, 16, 6), 3.95, 3.95, 0.937); I.put(g, ballen(farben[0], 0.10, 0.60), 3.86, 3.95, 0.93)
    # Preisschilder, Wanduhr, Stuhl, Lampen
    for x in (1.2, 3.8, 6.4): g.box((x, y0 - 0.02, 2.80), (x + 0.5, y0, 2.98), (0.86, 0.84, 0.74), 0.15)
    uhr = Geo().revolve([(0.0, 0.0), (0.20, 0.0), (0.21, 0.035), (0.0, 0.04)], 20, (0.88, 0.86, 0.78), 0.25); I.add(g, uhr, I.tr(0.012, 4.6, 2.45) @ I.ry(math.pi / 2))
    I.put(g, I.lamp_ceiling(h, (0.92, 0.90, 0.80), 0.45), 3.0, 2.6); I.put(g, I.lamp_ceiling(h, (0.92, 0.90, 0.80), 0.45), 6.4, 2.6)
    for k, (x, y) in enumerate(((0.75, 5.2), (8.3, 4.9))):                                                    # stehende Ballen in den Ecken
        for i in range(4): g.revolve([(0.0, 0.0), (0.09, 0.0), (0.09, 1.45), (0.0, 1.45)], 10, tuple(np.array(farben[(i + k) % len(farben)]) * 0.95), center=(x + 0.2 * (i % 2), y + 0.21 * (i // 2), 0.0), smooth=False)
    an = dict(verk=(4.5, 4.78, -math.pi / 2), kunden=[(4.05, 2.98, math.pi / 2), (4.95, 2.98, math.pi / 2)], gaffer=[(7.7, 2.3, 2.5), (1.5, 2.6, 0.5), (6.6, 4.85, -2.3)],
              theke=(4.5, 3.85, 0.93), kasse=(kx, ky, 1.2), lampe=(4.5, 2.7, 2.35), mitte=(4.5, 3.6, 1.15), tuer=(0.3, 1.6, 0.0), groesse=(w, d))
    return g, an

def verkaeuferin(**kw):
    a = dict(h=1.66, coat=(0.62, 0.70, 0.80), legs=(0.20, 0.18, 0.20), hair=(0.30, 0.24, 0.20), skirt=1, long_hair=0); a.update(kw); return I.figur(**a)

# ------------------------------------------------------------------------------------------------ Plan
def courts():
    """Drei massstaebliche Tennisplaetze (23,77 x 10,97 m, Doppelfeld mit Einzellinien, Aufschlagfeldern und Netz) Seite an Seite –
    zusammen 782 m2 – und darunter die Stoffflaeche von 800 m2 (gleiche Breite, 24,31 m lang: steht an beiden Enden 27 cm ueber).
    Rueckgabe: ([Linien je Platz], Stoffflaeche als Bahnen (je Bahn 6 Ecken, in x geordnet: draw(count=…) rollt sie aus), [Netz je Platz], Zahl der Bahnen)."""
    w, l = TW, TL_; LL_ = []; nets = []; z = 0.07
    for i in range(3):
        x0 = CX + i * w; y0 = -l / 2; L = []
        L.append(np.array([[x0, y0, z], [x0 + w, y0, z], [x0 + w, y0 + l, z], [x0, y0 + l, z], [x0, y0, z]], np.float32))
        for sx in (1.37, w - 1.37): L.append(np.array([[x0 + sx, y0, z], [x0 + sx, y0 + l, z]], np.float32))
        for sy in (-6.4, 6.4): L.append(np.array([[x0 + 1.37, sy, z], [x0 + w - 1.37, sy, z]], np.float32))
        L.append(np.array([[x0 + w / 2, -6.4, z], [x0 + w / 2, 6.4, z]], np.float32)); LL_.append(L)
        net = Geo()
        for sx in (0.25, w - 0.25): net.box((x0 + sx - 0.05, -0.05, 0), (x0 + sx + 0.05, 0.05, 1.07), (0.75, 0.76, 0.80))        # Pfosten (hier knapp innerhalb, weil die Plaetze aneinanderstossen)
        net.box((x0 + 0.25, -0.012, 0.86), (x0 + w - 0.25, 0.012, 0.93), (0.92, 0.93, 0.96), 0.3)
        for x in np.arange(x0 + 0.25, x0 + w - 0.25, 0.45): net.box((x, -0.006, 0.05), (x + 0.03, 0.006, 0.86), (0.55, 0.58, 0.64))
        for zz in np.arange(0.15, 0.86, 0.22): net.box((x0 + 0.25, -0.006, zz), (x0 + w - 0.25, 0.006, zz + 0.025), (0.55, 0.58, 0.64))
        nets.append(net)
    g = Geo(); nb = 30; xs = np.linspace(CX, CX + 3 * w, nb + 1)                                 # Stoff: 30 Bahnen in zwei Toenen
    for k in range(nb): g.quads([[(xs[k], -FL / 2, 0.03), (xs[k + 1], -FL / 2, 0.03), (xs[k + 1], FL / 2, 0.03), (xs[k], FL / 2, 0.03)]], (1.0, 0.70, 0.30) if k % 2 == 0 else (0.90, 0.60, 0.24), 1.0)
    return LL_, g, nets, nb

def wire(sc):
    """Ballon als Drahtmodell (Bahnnaehte und Ringe)."""
    prof = mo.profile(); L = []; z0 = mo.MOUTH_Z * (1 - sc)
    for a in np.linspace(0, 2 * math.pi, 16, endpoint=False): L.append(np.stack([prof[:, 0] * sc * math.cos(a), prof[:, 0] * sc * math.sin(a), prof[:, 1] * sc + z0], 1).astype(np.float32))
    th = np.linspace(0, 2 * math.pi, 65)
    for k in range(3, len(prof), 4): L.append(np.stack([prof[k, 0] * sc * np.cos(th), prof[k, 0] * sc * np.sin(th), np.full(65, prof[k, 1] * sc + z0)], 1).astype(np.float32))
    return L

class Rechnung:
    name, out, DUR = "c08-rechnung", "probe-rechnung.mp4", A1 - A0
    A0 = A0
    T = [A0, C_PLAN, C_SHOP, C_TOWN, C_NAH, C_FERN, C_GERA, C_OUT, C_BACK]
    NAMEN = ("wohn", "plan", "laden", "stadt", "nah", "fern", "gera", "raus", "rueck")

    # Rueckfahrt Gera -> Poessneck (638.6-642.0): beginnt hier und laeuft in c09 zu Ende – beide Szenen nutzen dieselben Funktionen
    @staticmethod
    def rueckfahrt(um):
        return U.Fahrt(um, orte.GERA, orte.PN, t0=C_BACK - 0.3, t1=T_HOME, vor=0.38, bis=1.0, haenger=False)

    @staticmethod
    def rueck_cam(hp, ta):
        px, py = orte.PN[:2]; gx, gy = orte.GERA[:2]; u = ease((ta - (C_BACK - 0.3)) / (T_HOME + 0.3 - C_BACK + 0.3))
        return Cam((mix((px + gx) / 2, px + 6000, u), mix((py + gy) / 2 - 2000, py + 1500, u), hp), math.exp(mix(math.log(82000), math.log(40000), u)), mix(18, 10, u), mix(47, 44, u))

    @staticmethod
    def rueck_bild(k, F, cam, ta, o, a=1.0):
        """Karte der Rueckfahrt zeichnen (c08-Ende und c09-Anfang identisch)."""
        k.draw(cam, ta, glow=0.2); F.draw(cam, ta, a=a, fern=True); zs = k.zs(cam)
        k.um.labels(o, cam, only=("Pößneck", "Gera"), big=("Pößneck",), zs=zs)
        o.note(NOTE_MAP, a)

    def __init__(self):
        self.k = k = Karte(); self.R = R = k.R; um = k.um
        # ---- Wohnzimmer: Buecher, Papier, Skizze; alle vier schauen auf das Blatt (Haende greifen sauber: reach)
        g, an = orte.wohnzimmer(); self.an = an; st = an["stuehle"]; tx, ty = an["tisch"][:2]; tz = 0.76; hz = tz + 0.05
        I.put(g, I.book((0.42, 0.18, 0.15), open_=True), tx - 0.27, 2.36, tz, 0.08); I.put(g, I.book((0.18, 0.28, 0.40), open_=True), tx + 0.26, 1.50, tz, 3.2)
        for i, c in enumerate(((0.45, 0.20, 0.16), (0.20, 0.30, 0.42), (0.52, 0.44, 0.24), (0.26, 0.36, 0.28))): I.put(g, I.book(c), tx + 0.02, 2.58, tz + i * 0.035, 0.3 * i - 0.4)
        I.put(g, I.paper(), tx + 0.30, 2.42, tz, 0.12); I.put(g, I.paper(), tx - 0.30, 1.50, tz, -0.15)
        I.capsule(g, (tx + 0.21, 1.86, tz + 0.006), (tx + 0.33, 1.93, tz + 0.006), 0.006, 0.006, (0.80, 0.62, 0.20), 8)                # Bleistift
        I.put(g, I.bottle(), tx - 0.05, 1.40, tz)
        g.revolve([(1e-4, 0.0), (0.04, 0.0), (0.045, 0.09), (1e-4, 0.085)], 12, (0.80, 0.84, 0.86), 0.1, center=(tx + 0.10, 1.36, tz))
        F = {}
        for key, i, li, re, kw in (("peter", 0, (tx - 0.19, 1.84, hz), None, dict(lean=0.20, nod=0.30, turn=0.35)),
                                   ("doris", 1, (tx - 0.30, 2.47, hz + 0.02), (tx - 0.30, 2.25, hz + 0.02), dict(lean=0.14, nod=0.30, turn=-0.25)),
                                   ("guenter", 2, None, (tx + 0.20, 1.90, hz), dict(lean=0.20, nod=0.30, turn=-0.35)),
                                   ("petra", 3, None, None, dict(lean=0.10, nod=0.25, turn=0.30))):
            f = Geo(); sitz(f, key, st[i], li, re, **kw); F[key] = f
        self.room = R.mesh(g); self.fam = [R.mesh(f) for f in F.values()]
        self.leben = Leben(R)                                                                 # Mikrobewegungen (Punkt 27): gleiche Haltung, Haende bleiben am Blatt
        for m, (key, i, li, re, kw) in zip(self.fam, (("peter", 0, (tx - 0.19, 1.84, hz), None, dict(lean=0.20, nod=0.30, turn=0.35)),
                                                      ("doris", 1, (tx - 0.30, 2.47, hz + 0.02), (tx - 0.30, 2.25, hz + 0.02), dict(lean=0.14, nod=0.30, turn=-0.25)),
                                                      ("guenter", 2, None, (tx + 0.20, 1.90, hz), dict(lean=0.20, nod=0.30, turn=-0.35)),
                                                      ("petra", 3, None, None, dict(lean=0.10, nod=0.25, turn=0.30)))):
            def bau(d, key=key, i=i, li=li, re=re, kw=kw):
                f = Geo(); sitz(f, key, st[i], li, re, **plus(kw, d)); return f
            self.leben.add(m, bau)
        sh = Geo(); sh.box((tx - 0.15, 1.79, tz), (tx + 0.15, 2.21, tz + 0.008), (0.84, 0.82, 0.72), 0.10); self.sheet = R.mesh(sh)
        z = tz + 0.018; th = np.linspace(0, 2 * math.pi, 33); cy0 = 2.07; sk = []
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
        L, gq, nets, self.bahnen = courts(); self.court_l, self.court_f, self.net = [R.lines(l_) for l_ in L], R.mesh(gq), [R.mesh(n_) for n_ in nets]
        g = Geo(); I.put(g, I.cast("peter", arms=((0.3, 0.4), (0.1, 0.2))), CX + 5.5, -9.2, 0, 1.2); self.scale_fig = R.mesh(g)      # ein Mensch als Massstab (steht im Aufschlagfeld)
        zt = (mo.MOUTH_Z + mo.ENV_H) * SC + mo.MOUTH_Z * (1 - SC)
        self.dim = R.lines([np.array([[-11.5, 0, 0.05], [-11.5, 0, zt]], np.float32), np.array([[-12.3, 0, 0.05], [-10.7, 0, 0.05]], np.float32), np.array([[-12.3, 0, zt], [-10.7, 0, zt]], np.float32)]); self.zt = zt
        # ---- Laden
        g, la = laden(); self.la = la; self.shop_auf = R.mesh(laden(tuer="auf")[0])                    # "raus": dieselbe Kulisse mit offener Tuer
        self.shop = R.mesh(g); self.pile = R.mesh(stapel(STOFF1, 5, 1.35, 0.115)); self.pile_small = R.mesh(stapel(STOFF1, 3, 1.3, 0.11))
        def fig(f, pos, turn=0.0):
            s = Geo(); I.put(s, f, pos[0], pos[1], 0, pos[2] + turn); return s
        vx, vy, va = la["verk"]; k1, k2 = la["kunden"]; g1, g2, g3 = la["gaffer"]; th_ = la["theke"][2] + 0.05      # Handhoehe auf der Theke
        hand = lambda p, pos: I.lokal(p, pos[0], pos[1], 0, pos[2])
        pv = (vx + 0.1, vy - 0.22, va); g = Geo()                                                                    # Poessneck: Verkaeuferin stutzt, Kunde zeigt auf den Stapel
        I.add(g, fig(verkaeuferin(reach=(hand((vx + 0.32, 4.08, th_), pv), None), arms=((0.2, 0.3), (0.2, 0.3)), lean=0.04, nod=0.10, turn=-0.25), pv)); self.v1 = R.mesh(g)
        g = Geo(); I.add(g, fig(I.cast("peter", reach=(hand((k1[0] - 0.14, 3.62, th_), k1), None), arms=((0.2, 0.2), (0.2, 0.2)), nod=0.05, turn=0.25), k1)); self.c1 = R.mesh(g)
        g = Geo()
        I.add(g, fig(I.figur(h=1.60, coat=(0.40, 0.34, 0.30), hair=(0.62, 0.60, 0.58), skirt=1, style="dutt", turn=0.5, nod=0.05, arms=((0.5, 1.6), (0.1, 0.2))), g1))
        I.add(g, fig(I.figur(h=1.74, coat=(0.30, 0.32, 0.30), hair=(0.18, 0.15, 0.13), turn=-0.4, arms=((0.1, 0.2), (0.4, 1.3))), g2))
        I.add(g, fig(verkaeuferin(hair=(0.50, 0.34, 0.20), turn=0.5, arms=((0.3, 1.2), (0.3, 1.2))), g3)); self.stare = R.mesh(g)
        pv = (vx, vy - 0.25, va); g = Geo()                                                                          # Gera: sie rollt den Stoff aus, beide Haende auf der Theke
        I.add(g, fig(verkaeuferin(reach=(hand((vx + 0.30, 4.10, th_), pv), hand((vx - 0.30, 4.10, th_), pv)), lean=0.10, nod=0.22), pv)); self.v2 = R.mesh(g)
        self.v2n = [self.v2]                                                                                         # Nicken (Kopf senkt sich etwas, Haende bleiben auf der Theke)
        for nd in (0.27, 0.33, 0.39, 0.44):
            g = Geo(); I.add(g, fig(verkaeuferin(reach=(hand((vx + 0.30, 4.10, th_), pv), hand((vx - 0.30, 4.10, th_), pv)), lean=0.10 + (nd - 0.22) * 0.15, nod=nd), pv)); self.v2n.append(R.mesh(g))
        self.kopf_v = (pv[0], pv[1] - 0.16, 1.66 + 0.10); self.kopf_k = (k1[0], k1[1] + 0.03, 1.80 + 0.10); self.kopf_v1 = (vx + 0.1, vy - 0.30, 1.66 + 0.10)   # Scheitelpunkte fuer die Sprechblasen
        g = Geo(); I.add(g, fig(I.cast("peter", reach=(hand((k1[0] - 0.16, 3.62, th_), k1), None), arms=((0.2, 0.2), (0.15, 0.2)), nod=0.08, turn=-0.15), k1))
        I.add(g, fig(I.cast("guenter", arms=((0.15, 0.2), (0.7, 1.0)), nod=0.1, turn=0.2), (k2[0], k2[1] - 0.12, k2[2]))); self.c2 = R.mesh(g)
        self.walk = {}                                                                             # hinaus: beide GEHEN mit Ballen auf den Armen zur Tuer
        for key in ("peter", "guenter"):
            zy, gs = I.gangphasen(key, 24, "walk", arms=((0.75, 1.15), (0.75, 1.15)), lean=0.04)
            for s_ in gs:
                for j, (bx, bz, br) in enumerate(((0.34, 1.26, 0.10), (0.40, 1.45, 0.09))): I.add(s_, ballen(STOFF1[j], br, 0.9), I.tr(bx, 0, bz))
            self.walk[key] = (zy, [R.mesh(s_) for s_ in gs])
        g = Geo(); cart = Geo(); cart.box((-0.7, -0.4, 0.16), (0.7, 0.4, 0.22), I.WOOD_L)                # Karren mit dem Rest an der Tuer
        for sx in (-0.5, 0.5):
            for sy in (-0.42, 0.42): I.add(cart, I.wheel(0.11, 0.05), I.tr(sx, sy, 0.11))
        for sy in (-0.3, 0.3): I.capsule(cart, (0.7, sy, 0.22), (0.95, sy, 0.95), 0.015, 0.015, (0.3, 0.3, 0.32), 8)
        I.capsule(cart, (0.95, -0.3, 0.95), (0.95, 0.3, 0.95), 0.015, 0.015, (0.3, 0.3, 0.32), 8)
        I.add(cart, stapel(STOFF1, 4, 1.2, 0.11, 6), I.tr(0, 0, 0.22)); I.put(g, cart, 1.55, 0.50, 0, 0.30); self.cart = R.mesh(g); self.cart_p = (1.55, 0.50, 1.1)     # steht neben dem Weg zur Tuer, nicht darin
        # ---- Fahrten (umland.Fahrt): nah in echtem Tempo (Wagen ist schon unterwegs), dann Uebersicht, dann Rueckfahrt
        self.nah = U.Fahrt(um, orte.PN, orte.GERA, t0=C_NAH - 0.3, t1=C_FERN + 0.3, vor=float(os.environ.get("VOR", "0.118")), kmh=70, haenger=False)
        self.fern = U.Fahrt(um, orte.PN, orte.GERA, t0=C_FERN - 0.3, t1=C_GERA, vor=0.42, bis=1.0, haenger=False, mesh=self.nah.mesh)
        self.nah.sichtfrei(dist=float(os.environ.get("DIST", "40")), el=float(os.environ.get("EL", "14")), seite=float(os.environ.get("SEITE", "28")))   # feste Sichtschneise statt R.hide: kein Baum schrumpft mehr, wenn der Wagen vorbeifaehrt
        self.rueck = Rechnung.rueckfahrt(um); self.hg = float(um.hz(orte.GERA[0], orte.GERA[1])[0])
        print("Poessneck -> Gera ueber die Strasse: %.1f km" % (self.fern.len / 1000), flush=True)

    def cam(self, ta):
        i = min(max(0, bisect.bisect_right(self.T, ta) - 1), len(self.T) - 1); return self.cam_shot(self.NAMEN[i], ta)

    def cam_shot(self, name, ta):
        px, py, hp = orte.PN[0], orte.PN[1], self.k.hp; an, la = self.an, self.la; tx = an["tisch"][0]; mx, my = (px + orte.GERA[0]) / 2, (py + orte.GERA[1]) / 2; lx, ly, lz = la["mitte"]
        if name == "nah": return self.nah.cam(ta, dist=float(os.environ.get("DIST", "40")), el=float(os.environ.get("EL", "14")), seite=float(os.environ.get("SEITE", "28")))
        if name == "rueck": return Rechnung.rueck_cam(hp, ta)
        K = dict(wohn=[(A0, (2.9, 2.0, 1.0, 9.2, -30, 21)), (593.0, (3.8, 2.0, 0.9, 5.0, -44, 30)), (C_PLAN + 0.25, (tx, 2.0, 0.80, 1.5, -62, 58))],
                 plan=[(C_PLAN - 0.25, (0, 0, 1.0, 7.5, -62, 56)), (598.6, (0, 0, 1.3, 9.0, -34, 9)), (600.2, (0, 0, 1.4, 10.0, -28, 9)), (602.6, (0, 0, 10.5, 62, -14, 5)),
                       (606.8, (0, 0, 10.5, 58, 6, 6)), (610.3, (25, 0, 3, 92, 14, 44)), (C_SHOP + 0.25, (26.5, 0, 3, 86, 18, 47))],   # ab 606,8: hoch und steil auf Stoffflaeche und Plaetze, der Ballon bleibt als Massstab im Bild
                 laden=[(C_SHOP - 0.25, (lx + 1.9, ly - 0.1, lz + 0.1, 8.4, -42, 16)), (C_TOWN + 0.25, (lx + 1.7, ly + 0.3, lz + 0.2, 6.8, -30, 13))],
                 stadt=[(C_TOWN - 0.25, (px, py, hp, 4200, 24, 36)), (C_NAH + 0.25, (px + 300, py + 100, hp, 5600, 42, 32))],
                 fern=[(C_FERN - 0.25, (mx, my - 9000, hp, 92000, 21, 46)), (C_GERA + 0.25, (mx - 1500, my - 12000, hp, 108000, 17, 48))],
                 gera=[(C_GERA - 0.25, (lx, ly, lz, 8.6, -22, 17)), (634.6, (lx + 0.2, ly + 0.3, lz + 0.15, 5.6, -46, 13)), (C_OUT + 0.25, (lx + 0.3, ly + 0.4, lz + 0.15, 5.2, -52, 12))],
                 raus=[(C_OUT - 0.25, (2.6, 1.9, 1.0, 7.6, -66, 14)), (C_BACK + 0.25, (2.3, 1.8, 1.0, 6.6, -58, 12))])[name]
        return campath(K, ta)

    def innen(self, cam, an, netze, kraft=1.0):
        R = self.R; R.env.update(**ROOM_ENV); R.hide = 0.0; orte.licht(R, an, netze, kraft); R.begin(cam, fog=0.0, innen=True)

    def frame(self, t):
        self.fade = ramp(t, 0, 0.3); return schnitt(self, t)                    # Ende ohne Abblende: die Rueckfahrt laeuft in c09 weiter

    def shot(self, i, ta):
        name = self.NAMEN[i]; R, k = self.R, self.k; cam = self.cam_shot(name, ta); d = cam.dist; o = Overlay(cam); an, la = self.an, self.la
        G = lambda a, b, kk=0.5: tuple(c * kk * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        if name == "wohn":                                                      # ---------------- Wohnzimmer: Buecher und Skizze
            self.leben.update(ta, self.fam); self.innen(cam, an, [self.room, self.sheet] + self.fam); R.draw(self.room)
            for m in self.fam: R.draw(m)
            R.draw(self.sheet, glow=tuple(0.16 * ramp(ta, 592.6, 594.6) * c for c in AM), emis=1.0)
            R.line(self.sketch, (0.03, 0.05, 0.16), 0.009, 1.0, 1.0, meters=True)
            o.note(NOTE_IN, pulse(ta, A0 + 0.5, C_PLAN - 0.2))
        elif name == "plan":                                                    # ---------------- die Rechnung als Plan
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
            bu = ramp(ta, *T_BAHN)                                                # die 800 m2 legen sich als Bahnen neben den Ballon …
            if bu > 0: R.draw(self.court_f, alpha=0.62, lit=0, emis=0.42 + 0.20 * pulse(ta, T_BAHN[0], T_PLATZ[0], 0.4, 0.8), count=6 * int(round(bu * self.bahnen)))
            for i_, t0 in enumerate(T_PLATZ):                                     # … und darauf, aufs Wort, drei Tennisplaetze im selben Massstab
                ct = ramp(ta, t0, t0 + 0.22)
                if ct <= 0: continue
                R.line(self.court_l[i_], (0.96, 0.97, 1.0), 2.4, ct, 1.5 + 1.2 * pulse(ta, t0, t0 + 0.7, 0.15, 0.45)); R.draw(self.net[i_], alpha=min(ct, 0.9999) if ct < 1 else 1.0)
            ct = ramp(ta, T_PLATZ[0], T_PLATZ[0] + 0.3)
            if ct > 0: R.draw(self.scale_fig, alpha=min(ct, 0.9999) if ct < 1 else 1.0)
            o.tag((0.0, 0.0, 2.0), "8 PEOPLE", pulse(ta, 595.2, 601.6), 150, -150, 26)
            o.tag((0.7, -0.7, 0.6), "PLATFORM · GAS BOTTLES", pulse(ta, 596.1, 601.6), 150, 40, 22)
            a = pulse(ta, 598.8, 602.0, 0.3, 0.4); o.text((W / 2, 170), "750 KG", "InterDisplay-Bold.otf", 60, AMBER, a, "m", 2.0)
            o.tag((6.5, 0, 14.0), "2,000 m³ HOT AIR", pulse(ta, 603.0, 606.6), 110, -60, 30, (150, 200, 255))
            q = cam.px((-11.5, 0, self.zt / 2))
            if q: o.text((q[0] - 16, q[1] - 12), "about 20 m", "Inter-SemiBold.otf", 19, TEXT_DIM, show * (1 - ramp(ta, 609.8, 610.6)), "r", 0.5)
            o.tag((5.6, -4, 9.0), "800 m² FABRIC", pulse(ta, 607.6, 609.4), 120, 60, 30, AMBER)
            q = cam.px((CX + 1.5 * TW, FL / 2 + 7.0, 0.0))
            if q:
                o.text((q[0], q[1] - 62), "800 m²", "InterDisplay-Bold.otf", 44, AMBER, pulse(ta, 609.2, C_SHOP - 0.2), "m", 1.0)
                o.text((q[0], q[1] - 8), "≈ 3 TENNIS COURTS", "Inter-SemiBold.otf", 24, TEXT, pulse(ta, T_PLATZ[2] + 0.1, C_SHOP - 0.2, 0.25), "m", 3.0)
            q = cam.px((CX + 1.5 * TW, -FL / 2 - 4.0, 0.0))
            if q: o.text((q[0], q[1]), "each 23.77 × 10.97 m – to scale", "Inter-Medium.otf", 18, TEXT_DIM, pulse(ta, T_PLATZ[1], C_SHOP - 0.2, 0.3), "m", 0.5)
            o.note("Plan model: the later balloon's shape scaled to about 20 m (2,000 m³) · figures are symbols", pulse(ta, 600.2, C_SHOP - 0.2))
        elif name == "laden":                                                   # ---------------- Ladentheke: alle schauen
            tx_, ty_, tz_ = la["theke"]; Mp = U.place(2.85, ty_, tz_, 0.0)
            self.innen(cam, la, [self.shop, (self.pile, Mp), self.v1, self.c1, self.stare]); R.draw(self.shop)
            R.draw(self.pile, Mp, glow=G(C_SHOP + 0.3, C_TOWN, 0.20))
            R.draw(self.v1, glow=G(614.2, C_TOWN, 0.14)); R.draw(self.c1); R.draw(self.stare, glow=G(615.2, C_TOWN, 0.12))
            blase.zeichne(o, cam, self.kopf_v1, "frage", pulse(ta, 614.7, 617.3, 0.25, 0.3), "r", 1.2)                       # "…any shop assistant will wonder what somebody needs that much for"
            o.note("Shop, counter and figures are generic models", pulse(ta, C_SHOP + 0.3, C_TOWN - 0.2))
        elif name == "stadt":                                                   # ---------------- Poessneck: jeder kennt jeden
            know = pulse(ta, 620.9, 623.6, 0.8, 0.8); k.draw(cam, ta, glow=0.16 + 0.55 * know); zs = k.zs(cam)
            o.tag((orte.PN[0], orte.PN[1], (k.hp + 30) * zs), "PÖSSNECK", pulse(ta, C_TOWN + 0.3, C_NAH), -130, -110, 32, AMBER)
            o.note(NOTE_MAP + " · street layout of Pößneck: today's map", pulse(ta, C_TOWN + 0.3, C_NAH - 0.1))
        elif name == "nah":                                                     # ---------------- unterwegs nach Gera (echtes Tempo)
            k.draw(cam, ta, hide=0.0, lights=[self.nah.licht(ta)]); self.nah.draw(cam, ta)
            o.note(NOTE_MAP, pulse(ta, C_NAH, C_FERN))
        elif name == "fern":                                                    # ---------------- Uebersicht: Poessneck -> Gera
            k.draw(cam, ta, glow=0.2); zs = k.zs(cam); self.fern.draw(cam, ta, fern=True)
            k.um.labels(o, cam, only=("Pößneck", "Gera"), big=("Pößneck", "Gera"), zs=zs)
            q = cam.px((orte.GERA[0], orte.GERA[1], self.hg * zs))
            if q: o.text((q[0], q[1] + 22), "50 KM", "Inter-Bold.otf", 22, TEXT, pulse(ta, 627.6, C_GERA + 0.2), "m", 2.0)
            qb = k.grenzpunkt(cam)
            if qb: o.text((qb[0], qb[1]), "THE BORDER", "Inter-Bold.otf", 18, RED, 0.9 * pulse(ta, C_FERN + 0.2, C_GERA + 0.2), "m", 3.0)
            o.note(NOTE_MAP + " · 46 km on today's roads", pulse(ta, C_FERN, C_GERA))
        elif name == "gera":                                                    # ---------------- Kaufhaus in Gera
            tx_, ty_, tz_ = la["theke"]; Mp = U.place(2.85, ty_, tz_, 0.0)
            self.innen(cam, la, [self.shop, (self.pile, Mp), self.v2, self.c2]); R.draw(self.shop)
            nick = pulse(ta, 635.0, 635.9, 0.35, 0.45); vm = self.v2n[int(round(nick * (len(self.v2n) - 1)))]                  # "the assistant believes them": ein einzelnes, ruhiges Nicken
            R.draw(self.pile, Mp, glow=G(630.0, C_OUT, 0.12)); R.draw(vm, glow=G(634.8, C_OUT, 0.24)); R.draw(self.c2, glow=G(631.0, 634.4, 0.12))
            # Wortwechsel als Sprechblasen mit Symbol (Rueckmeldung 7, 3:06): "…from a camping club … lining for tents" -> Zelt; "the assistant believes them" -> Haken
            blase.wechsel(o, cam, ta, [(631.15, 634.5, self.kopf_k, "zelt", "l"), (634.95, 636.35, self.kopf_v, "haken", "r")], gross=1.2)
            o.text((96, 92), "GERA · DEPARTMENT STORE", "Inter-Bold.otf", 24, TEXT, pulse(ta, C_GERA + 0.3, 633.0), "l", 3.0)
            o.note("Shop, counter and figures are generic models – not the real store or people", pulse(ta, C_GERA + 0.3, C_OUT - 0.2))
        elif name == "raus":                                                    # ---------------- hinaus mit 850 Metern
            tx_, ty_, tz_ = la["theke"]; Mp = U.place(2.85, ty_, tz_, 0.0); weg = 0.4 + 1.15 * (ta - C_OUT + 0.3); Mw = []
            # Rueckmeldung 7 (3:12): beide gehen hintereinander MITTIG durch die offene Tuer (lichte Breite 1,5 m, Ballen 0,9 m) – nichts streift
            bahn = lambda x: TUER_Y + 0.5 * ease(min(max((x - 1.4) / 3.2, 0.0), 1.0))
            for key, x0 in (("peter", 3.15), ("guenter", 4.85)):
                zy, ms = self.walk[key]; x = x0 - weg; Mw.append((ms[int(weg / zy * 24) % 24], I.place(x, bahn(x), 0.0, math.atan2(bahn(x - 0.25) - bahn(x + 0.25), -0.5))))
            self.innen(cam, la, [self.shop_auf, (self.pile_small, Mp), self.v2, self.cart] + Mw); R.draw(self.shop_auf)
            R.draw(self.pile_small, Mp); R.draw(self.v2); R.draw(self.cart, glow=G(C_OUT + 0.2, C_BACK, 0.16))
            for m, M in Mw: R.draw(m, M, glow=G(C_OUT + 0.2, C_BACK, 0.10))
            o.tag(self.cart_p, "850 m OF FABRIC", pulse(ta, 637.4, C_BACK), -200, -60, 30, AMBER)
            o.note("Shop, counter and figures are generic models · fabric colour assumed", pulse(ta, C_OUT + 0.3, C_BACK - 0.2))
        else:                                                                   # ---------------- Rueckfahrt (laeuft in c09 weiter)
            Rechnung.rueck_bild(k, self.rueck, cam, ta, o, ramp(ta, C_BACK - 0.2, C_BACK + 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=self.fade)

if __name__ == "__main__":
    run(Rechnung())
