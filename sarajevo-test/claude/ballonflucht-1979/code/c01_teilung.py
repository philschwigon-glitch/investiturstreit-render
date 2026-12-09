"""Kapitel 1 (1:08-4:36): 1945, vier Zonen, Berlin, zwei Staaten, Abwanderung, 1953, Mauerbau, die lange Grenze.
Zeiten im Code sind Sekunden der Aufnahme (ta); die Szene beginnt bei A0."""
import math, sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, LL, ribbon, ROOT

A0 = 68.2
H = 7000.0                                   # Dicke der Kartenplatten
COL = dict(us=(0.20, 0.42, 0.74), uk=(0.16, 0.52, 0.50), fr=(0.44, 0.36, 0.72), su=(0.66, 0.23, 0.19))
GREY, WESTC, RESTC = (0.27, 0.30, 0.35), (0.17, 0.39, 0.62), (0.085, 0.115, 0.17)
WARM = (1.0, 0.80, 0.50)
G0 = (-175e3, 35e3)                          # Bildmitte Deutschland

RUINS = [(13.40, 52.52), (9.99, 53.55), (6.96, 50.94), (13.74, 51.05), (7.01, 51.46), (7.47, 51.51), (8.68, 50.11), (11.08, 49.45),
         (11.58, 48.14), (9.18, 48.78), (9.73, 52.37), (9.48, 51.31), (8.80, 53.08), (11.63, 52.13), (12.37, 51.34), (9.93, 49.79),
         (8.70, 48.89), (6.77, 51.23), (8.47, 49.49), (10.13, 54.32), (12.92, 50.83)]
EAST = [(13.45, 52.52), (12.37, 51.34), (11.97, 51.48), (11.63, 52.13), (13.74, 51.05), (14.99, 51.15), (11.59, 50.93), (12.08, 50.88),
        (12.33, 51.62), (12.00, 51.36), (12.10, 54.09), (12.92, 50.83), (12.56, 52.41), (14.33, 51.76), (11.03, 50.98), (13.06, 52.40),
        (12.34, 52.60), (14.82, 51.29), (13.08, 54.31), (11.41, 53.63), (12.50, 50.72), (12.24, 51.84), (11.55, 51.53), (10.79, 51.50),
        (14.55, 52.34), (11.47, 53.89), (11.33, 50.98)]
TANKS = [0, 1, 2, 3, 4, 5, 6, 7]             # Berlin, Leipzig, Halle, Magdeburg, Dresden, Goerlitz, Jena, Gera
WESTCITY = [(9.99, 53.55), (9.73, 52.37), (9.48, 51.31), (8.68, 50.11), (11.08, 49.45), (6.96, 50.94), (7.47, 51.51), (9.18, 48.78), (11.58, 48.14), (8.80, 53.08)]
GI = float(os.environ.get("GI", 0.85))
CORRIDOR = [(9.99, 53.55), (9.73, 52.37), (8.68, 50.11)]           # die drei Luftkorridore: Hamburg, Hannover, Frankfurt
BERLIN, WBERLIN, MOSCOW = (13.40, 52.52), (13.30, 52.50), (37.62, 55.75)
# gemeldete Zuzuege aus der SBZ/DDR je Jahr (Notaufnahmeverfahren), 1961 bis 13. August
YEARS = [(1949, 129245), (1950, 197788), (1951, 165648), (1952, 182393), (1953, 331390), (1954, 184198), (1955, 252870),
         (1956, 279189), (1957, 261622), (1958, 204092), (1959, 143917), (1960, 199188), (1961, 155402)]

PICS = [(76.5, 78.7), (100.3, 107.6), (109.7, 115.4), (134.1, 140.5), (152.6, 157.3), (161.0, 167.4), (181.2, 201.1), (211.3, 217.1)]
# Rueckmeldung 7, Block 4: die zwei Stufen in Berlin als Bilder (erst Stacheldraht, dann Mauer), genau auf die Saetze 254,4 / 258,4.
# Die Bilder gibt es erst nach Freigabe des Nutzers (Higgsfield); solange sie fehlen, bleibt die Szene wie bisher.
STUFEN = [("stacheldraht", 254.4, 258.3, "FIRST: BARBED WIRE"), ("mauerbau", 258.3, 264.0, "THEN: THE WALL")]
STUFEN = [x for x in STUFEN if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "bilder", x[0] + ".png"))]
if len(STUFEN) == 2: PICS.append((254.4, 264.0))
# Staedte zur Orientierung (Name, Ort); die ersten acht von EAST sind die Orte mit Panzern 1953
CITIES = [("Hamburg", (9.99, 53.55)), ("Hanover", (9.73, 52.37)), ("Cologne", (6.96, 50.94)), ("Frankfurt", (8.68, 50.11)), ("Munich", (11.58, 48.14)),
          ("Berlin", (13.40, 52.52)), ("Leipzig", (12.37, 51.34)), ("Dresden", (13.74, 51.05))]
TOWNS53 = ["Berlin", "Leipzig", "Halle", "Magdeburg", "Dresden", "Görlitz", "Jena", "Gera"]
LENS = 2.2                                   # West-Berlin wird fuer die Abwanderung ueber Berlin um 1 + LENS vergroessert gezeigt

def tank():
    g = Geo(); c = (0.30, 0.35, 0.27)
    g.box((-0.5, -0.27, 0.0), (0.5, -0.13, 0.16), (0.16, 0.18, 0.16)); g.box((-0.5, 0.13, 0.0), (0.5, 0.27, 0.16), (0.16, 0.18, 0.16))
    g.box((-0.46, -0.22, 0.08), (0.46, 0.22, 0.24), c)
    g.revolve([(0.17, 0.24), (0.15, 0.36), (0.05, 0.38)], 10, tuple(x * 1.1 for x in c), cap=True)
    g.box((0.10, -0.025, 0.28), (0.78, 0.025, 0.33), tuple(x * 0.9 for x in c))
    g.box((0.30, -0.20, 0.22), (0.50, 0.20, 0.27), tuple(x * 0.85 for x in c)); g.box((-0.50, -0.20, 0.20), (-0.34, 0.20, 0.30), tuple(x * 0.8 for x in c))
    for sy in (-0.275, 0.268):
        for k in range(5): g.box((-0.42 + k * 0.2, sy, 0.02), (-0.30 + k * 0.2, sy + 0.007, 0.14), (0.28, 0.31, 0.27))
    g.box((-0.06, -0.06, 0.381), (0.06, 0.06, 0.385), (1.0, 0.16, 0.12), 1.4)
    return g

def pawn():
    """Spielfigur fuer Menschen (damit sie sich von den Geldpunkten unterscheiden)."""
    g = Geo().revolve([(0.0, 0.0), (0.55, 0.0), (0.20, 1.45), (0.0, 1.5)], 8, (1, 1, 1), 1.0)
    g.sphere((0, 0, 1.85), 0.42, (1, 1, 1), 1.0, 8, 5)
    return g

def arrow():
    """Flacher Pfeil von x = 0 bis 1 (Breite 1), wird je Pfeil skaliert."""
    g = Geo(); n = np.broadcast_to(np.array([0, 0, 1.0], np.float32), (3, 3, 3))
    P = np.array([[(0, -0.28, 0), (0.72, -0.28, 0), (0.72, 0.28, 0)], [(0, -0.28, 0), (0.72, 0.28, 0), (0, 0.28, 0)], [(0.72, -0.62, 0), (1.0, 0, 0), (0.72, 0.62, 0)]], np.float32)
    g.tris(P, (1, 1, 1), 1.0, n); return g

def icon(kind):
    """Sinnbilder fuer Fabrik, Hof, Laden und das Parteihaus (Einheit etwa 1)."""
    g = Geo(); w = (0.86, 0.82, 0.74)
    if kind == "fabrik":
        g.box((-0.5, -0.3, 0), (0.5, 0.3, 0.42), w)
        for k in range(3): g.box((-0.5 + k * 0.33, -0.3, 0.42), (-0.5 + k * 0.33 + 0.17, 0.3, 0.62), w)
        g.revolve([(0.09, 0.0), (0.07, 1.25)], 8, (0.75, 0.70, 0.64), center=(0.36, 0.0, 0), cap=True)
    elif kind == "hof":
        g.box((-0.45, -0.28, 0), (0.45, 0.28, 0.38), w); P = []
        for y0, y1 in ((-0.28, 0.28),):
            P += [[(-0.5, -0.32, 0.38), (0.5, -0.32, 0.38), (0.5, 0, 0.75)], [(-0.5, -0.32, 0.38), (0.5, 0, 0.75), (-0.5, 0, 0.75)], [(0.5, 0.32, 0.38), (-0.5, 0.32, 0.38), (-0.5, 0, 0.75)], [(0.5, 0.32, 0.38), (-0.5, 0, 0.75), (0.5, 0, 0.75)]]
        P = np.array(P, np.float32); N = np.cross(P[:, 1] - P[:, 0], P[:, 2] - P[:, 0]); N /= np.linalg.norm(N, axis=1, keepdims=True)
        g.tris(P, (0.70, 0.62, 0.52), 0.0, np.repeat(N[:, None], 3, 1))
        g.revolve([(0.16, 0.0), (0.16, 0.7), (0.0, 0.88)], 10, w, center=(0.72, 0.0, 0))
    elif kind == "laden":
        g.box((-0.4, -0.3, 0), (0.4, 0.3, 0.5), w); g.box((-0.46, -0.48, 0.5), (0.46, 0.34, 0.56), (0.70, 0.62, 0.52))
        g.box((-0.3, -0.31, 0.12), (0.3, -0.30, 0.42), (1.0, 0.85, 0.5), 1.6)
    else:
        g.box((-0.5, -0.4, 0), (0.5, 0.4, 0.9), w); g.box((-0.22, -0.22, 0.9), (0.22, 0.22, 1.9), w)
        g.revolve([(0.03, 1.9), (0.03, 2.5)], 6, w, cap=True)
    return g

def train(n=5):
    g = Geo()
    for i in range(n + 1):
        x0 = -i * 1.12
        if i == 0:
            g.box((x0 - 1.0, -0.17, 0.05), (x0, 0.17, 0.34), (0.10, 0.11, 0.13)); g.box((x0 - 0.95, -0.14, 0.34), (x0 - 0.62, 0.14, 0.46), (0.08, 0.09, 0.10))
            g.revolve([(0.045, 0.34), (0.06, 0.52)], 8, (0.08, 0.08, 0.09), center=(x0 - 0.2, 0, 0))
            g.box((x0 - 0.02, -0.05, 0.22), (x0 + 0.01, 0.05, 0.30), (1.0, 0.85, 0.5), 3.0)
        else:
            g.box((x0 - 1.0, -0.16, 0.05), (x0, 0.16, 0.36), (0.20, 0.27, 0.22))
            for k in range(6):
                for s in (-0.165, 0.165):
                    g.box((x0 - 0.92 + k * 0.15, min(s, s * 0.99), 0.21), (x0 - 0.83 + k * 0.15, max(s, s * 0.99) + 0.002 * np.sign(s), 0.30), (1.0, 0.82, 0.48), 2.2)
    return g

# Rueckmeldung 7, Block 3: der Rueckschnitt bei 238,0-241,6 ist gestrichen (Ballon passt nicht zum Satz); die Liste bleibt leer, der Baustein bleibt.
# Rueckschnitte zum Ballon auf der Lichtung (Rueckmeldung 6, Punkt 2): stumm, der Sprecher laeuft weiter; (ta0, ta1), Blende je 0,3 s.
# 238,0-241,6 = "a state that people are running away from has two options"; davor endet "1,000 people a day" (237,7), danach kommt Punkt 1 (241,8).
RUECK = []
BLENDE = 0.3

def plane():
    """Verkehrsflugzeug als Sinnbild (Laenge 1, Nase nach +x), weiss."""
    g = Geo(); c = (0.95, 0.97, 1.0)
    g.box((-0.5, -0.06, -0.05), (0.40, 0.06, 0.06), c, 1.0); g.box((0.40, -0.04, -0.035), (0.5, 0.04, 0.04), c, 1.0)
    g.box((-0.10, -0.5, -0.012), (0.10, 0.5, 0.012), c, 1.0); g.box((-0.5, -0.2, 0.0), (-0.38, 0.2, 0.02), c, 1.0)
    g.box((-0.5, -0.012, 0.05), (-0.38, 0.012, 0.22), c, 1.0)
    return g

class Teilung:
    name, out, DUR = "c01-teilung", "probe-teilung.mp4", 276.4 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt()
        R.env.update(sunDir=(-0.45, -0.35, 0.82), sunCol=(0.78, 0.80, 0.86), skyCol=(0.36, 0.39, 0.46), gndCol=(0.10, 0.11, 0.14))
        C = w.countries(-150.0); self.rest = R.mesh(C["rest"])
        Z, gr = w.zones(0.0, H); self.zone = {k: R.mesh(g) for k, (g, r) in Z.items()}; self.zring = {k: R.lines(r) for k, (g, r) in Z.items()}
        B, self.mauer, inner = w.berlin(H, H + 900.0); self.sect = {k: R.mesh(g) for k, (g, r) in B.items()}; self.sring = {k: R.lines(r) for k, (g, r) in B.items()}
        self.grenze = gr[0]; self.gline = R.lines(gr[0] + np.array([0, 0, 250.0])); self.gwall = R.mesh(ribbon(gr[0])); self.gn = (len(gr[0]) - 1) * 6
        # Mauer: Ring um West-Berlin, beginnend mit dem Stueck zwischen Ost- und West-Berlin (laengster Lauf mit Kennung)
        n = len(self.mauer); best, i = (0, 0), 0
        ext = np.concatenate([inner, inner])
        while i < n:
            if ext[i] and not ext[i - 1]:
                j = i
                while ext[j]: j += 1
                if j - i > best[0]: best = (j - i, i)
                i = j
            else: i += 1
        k, i0 = best; ring = np.roll(self.mauer[:-1], -i0, 0); ring = np.concatenate([ring, ring[:1]]) + np.array([0, 0, 60.0])
        seg = np.linalg.norm(np.diff(ring, axis=0), axis=1); self.m_inner = float(seg[:k].sum() / seg.sum()); self.m_km = float(seg.sum() / 1000), float(seg[:k].sum() / 1000)
        self.mline = R.lines(ring); self.mwall = R.mesh(ribbon(ring)); self.mn = (len(ring) - 1) * 6; self.mk = k * 6
        print("Mauer: Ring %.0f km, davon zu Ost-Berlin %.0f km" % self.m_km, flush=True)
        self.dot = Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6)
        self.dots = R.mesh(self.dot, np.zeros((700, 7), np.float32)); self.marks = R.mesh(self.dot, np.zeros((80, 7), np.float32))
        self.tank = R.mesh(tank()); self.train = R.mesh(train())
        self.bar = R.mesh(Geo().box((-0.5, -0.5, 0), (0.5, 0.5, 1), (1, 1, 1)))
        P = lambda ll, z=H: np.array(LL(ll[0], ll[1], z))
        self.P = P; self.pb = P(BERLIN); self.pwb = P(WBERLIN); self.pm = P(MOSCOW, 0.0)
        self.moscow = R.lines(np.linspace(self.pm, P(BERLIN, H + 2000), 40))
        self.rail_a, self.rail_b = P((11.03, 50.98), H + 150), P((9.80, 50.97), H + 150); self.rail = R.lines(np.stack([self.rail_a, self.rail_b]))
        # Gleis (Rueckmeldung 6, Punkt 24): zwei Schienen und Schwellen, schematisch gerade, laeuft durchs ganze Bild
        ra, rb = self.rail_a, self.rail_b; e = (rb - ra) / np.linalg.norm(rb - ra); nq = np.array([-e[1], e[0], 0.0]); g0, g1 = ra - e * 190e3, rb + e * 190e3
        self.gleis = R.lines([np.stack([g0 + nq * k, g1 + nq * k]) for k in (-700.0, 700.0)])
        self.schwellen = R.lines([np.stack([g0 + e * x - nq * 1150.0, g0 + e * x + nq * 1150.0]) for x in np.arange(0.0, float(np.linalg.norm(g1 - g0)), 2400.0)])
        rng = np.random.default_rng(7); self.rng = rng
        E = np.array([P(c) for c in EAST]); Wc = np.array([P(c) for c in WESTCITY]); Co = np.array([P(c) for c in CORRIDOR])
        self.E, self.Ru = E, np.array([P(c) for c in RUINS])
        n = 240; ei = rng.integers(0, len(E), n); jit = lambda k, s: np.concatenate([rng.normal(0, s, (k, 2)), np.zeros((k, 1))], 1)
        s1 = E[ei] + jit(n, 14e3); d = np.linalg.norm(s1[:, None, :2] - Wc[None, :, :2], axis=2); near = np.argsort(d, 1)[:, :3]
        e1 = Wc[near[np.arange(n), rng.integers(0, 3, n)]] + jit(n, 12e3)
        self.f1 = (s1, e1, rng.uniform(0, 1, n), rng.uniform(0.10, 0.16, n), np.zeros(n))
        s2 = E[rng.integers(0, len(E), n)] + jit(n, 14e3); e2 = np.repeat(self.pwb[None], n, 0) + jit(n, 4e3)
        self.f2 = (s2, e2, rng.uniform(0, 1, n), rng.uniform(0.12, 0.18, n), np.zeros(n))
        # Lupe: Mitte West-Berlins; Ziele der Figuren als Einheitsstreuung (wird mit der Lupe gespreizt)
        self.pl = np.array([*self.mauer[:-1, :2].mean(0), H]); j2 = jit(n, 1.0); j2 /= np.maximum(1.0, np.linalg.norm(j2, axis=1, keepdims=True) / 1.5)
        self.s2, self.j2 = s2, j2
        g3 = jit(150, 4.6e3); g3 /= np.maximum(1.0, np.linalg.norm(g3, axis=1, keepdims=True) / 7.5e3); self.gather = g3
        self.pmid = self.pl + np.array([-150e3, -15e3, 0])
        # Flugrouten (Rueckmeldung 6, Punkt 15): feine Lichtboegen von West-Berlin nach Hamburg, Hannover, Frankfurt (die drei Luftkorridore; Bogen schematisch)
        self.routes = []
        for c in CORRIDOR:
            a_, b_ = self.pl + np.array([0, 0, 3600.0]), P(c, H + 700.0); u = np.linspace(0, 1, 56)[:, None]
            L = a_ + (b_ - a_) * u; L[:, 2] += 0.17 * float(np.linalg.norm(b_ - a_)) * 4 * u[:, 0] * (1 - u[:, 0]); self.routes.append((R.lines(L), b_)); self.route_pts = getattr(self, 'route_pts', []) + [L.astype(np.float64)]; self.plane_m = R.mesh(plane())
        # Ende: Punkt der Grenze nahe dem Startplatz (Thueringen/Bayern); Blickrichtung so, dass die Grenze senkrecht im Bild steht, Ost links
        g2 = gr[0]; i = int(np.argmin(np.hypot(g2[:, 0], g2[:, 1]))); i = min(max(i, 1), len(g2) - 2); tv = g2[i + 1, :2] - g2[i, :2]; tv /= np.linalg.norm(tv)
        east = P((11.58, 50.69))[:2] - (g2[i, :2] + g2[i + 1, :2]) / 2
        if -tv[1] * east[0] + tv[0] * east[1] < 0: tv = -tv
        self.pz = np.array([*(g2[i, :2] + g2[i + 1, :2]) / 2, H]); print('Grenzstueck am Ende: %.0f m' % np.linalg.norm(g2[i + 1, :2] - g2[i, :2]), flush=True); self.az_end = math.degrees(math.atan2(tv[0], tv[1]))
        while self.az_end < -90: self.az_end += 360
        m = 160; e4 = Wc[rng.integers(0, len(Wc), m)] + jit(m, 25e3); s4 = np.stack([np.full(m, -1250e3), rng.uniform(-150e3, 420e3, m), np.full(m, H)], 1)
        self.f4 = (s4, e4, rng.uniform(0, 1, m), rng.uniform(0.20, 0.28, m), np.full(m, 110e3))
        self.bars = [(np.array([-470e3, -300e3 + 66e3 * i, 0.0]), yr, v) for i, (yr, v) in enumerate(YEARS)]
        og, _ = w.slab(json.load(open(f"{ROOT}/data/ostgebiete.json")), 0.0, H); self.ostg = R.mesh(og)
        self.pawn = Geo(); self.pawn = pawn(); self.pawns = R.mesh(self.pawn, np.zeros((900, 7), np.float32))
        self.arrow = R.mesh(arrow())
        AL, SU_ = (0.52, 0.70, 0.98), (0.98, 0.34, 0.26)
        self.arrows = [(P((4.3, 52.3), H + 2500), P((9.6, 53.4), H + 2500), AL, 69.2), (P((4.2, 50.3), H + 2500), P((11.9, 51.4), H + 2500), AL, 69.5), (P((4.6, 48.7), H + 2500), P((11.2, 48.3), H + 2500), AL, 69.8),
                       (P((20.6, 53.9), H + 2500), P((14.9, 53.4), H + 2500), SU_, 69.4), (P((20.4, 52.3), H + 2500), P((14.0, 52.5), H + 2500), SU_, 69.2), (P((19.8, 50.6), H + 2500), P((14.3, 51.1), H + 2500), SU_, 69.7)]
        self.ic = {k: R.mesh(icon(k)) for k in ("fabrik", "hof", "laden", "partei")}
        IC = [("fabrik", (12.37, 51.34)), ("fabrik", (12.92, 50.83)), ("fabrik", (11.63, 52.13)), ("fabrik", (14.33, 51.76)), ("hof", (12.3, 53.6)), ("hof", (13.6, 53.3)), ("hof", (11.2, 51.6)), ("hof", (13.3, 51.9)),
              ("laden", (13.74, 51.05)), ("laden", (11.03, 50.98)), ("laden", (12.10, 54.09)), ("laden", (11.97, 51.48))]
        self.icons = [(k, P(c, H + 300)) for k, c in IC]; self.pparty = P((13.40, 52.52), H + 900)
        self.rays = [R.lines(np.linspace(self.pparty + np.array([0, 0, 52e3]), q + np.array([0, 0, 9e3]), 12)) for _, q in self.icons]
        self.crowd = [(c + np.array([rng.normal(0, 9e3), rng.normal(0, 9e3), 600.0]), i) for i, c in enumerate(E) for _ in range(9)]
        self.city = [(nm, P(c, H + 400)) for nm, c in CITIES]
        self.zl = dict(us=P((10.9, 49.35), H), uk=P((8.7, 52.55), H), fr=P((7.45, 49.85), H), su=P((12.55, 51.55), H))
        self.env0 = dict(R.env); self.co = None                              # Licht dieser Szene (der Rueckschnitt stellt es um)

    def ballon(self, ta, k):
        """Bild der Lichtung aus c00 (Ballon, Brenner brennt, Kamera kreist langsam). Die Szene wird erst beim ersten Rueckschnitt angelegt
        (gleicher Renderer) und nur einmal je Prozess."""
        import c00_cold_open as C0
        if self.co is None:
            alt = C0.Renderer; C0.Renderer = lambda: self.R
            try: self.co = C0.ColdOpen()
            finally: C0.Renderer = alt
            self.env1 = dict(self.R.env)
        co = self.co; a, b = RUECK[k]; u = (ta - a + BLENDE) / (b - a + 2 * BLENDE); h = co.h0
        cam = Cam(np.array([0.0, 0.0, h + 10.5 + 1.5 * u]), 60.0 - 9.0 * u, 312.0 - 20.0 * u, 4.0 - 1.5 * u)
        alt = co.cam; co.cam = lambda t: cam
        self.R.env.update(self.env1)
        try: im = co.frame(55.99 + 0.035 * math.sin(ta * 8.0) * math.sin(ta * 2.9)).copy()   # um 56,0 s in c00: Brenner brennt halb (flackert, ueberstrahlt nicht), nur die Modellzeile als Schrift
        finally: co.cam = alt; self.R.env.update(self.env0)
        return im

    def frame(self, t):
        ta = t + A0
        for k, (a, b) in enumerate(RUECK):
            w_ = min(ramp(ta, a - BLENDE, a), 1 - ramp(ta, b, b + BLENDE))
            if w_ >= 1: return self.ballon(ta, k)
            if w_ > 0:
                x = self.karte(t).astype(np.float32); y = self.ballon(ta, k).astype(np.float32); w_ = ease(w_)
                return (x * (1 - w_) + y * w_ + 0.5).astype(np.uint8)
        return self.karte(t)

    def cam(self, ta):
        gx, gy = G0; bx, by = self.pb[:2]; W_ = (-300e3, -40e3); E_ = (-70e3, 165e3); tr = (self.rail_a + self.rail_b) / 2; mx, my = self.pmid[:2]; zx, zy = self.pz[:2]
        BV = (-170e3, 110e3, 90e3, 1380e3)
        K = [(68.2, (-40e3, 60e3, 0, 1000e3, 0, 87)), (68.5, (-40e3, 60e3, 0, 1000e3, 0, 87)), (71.2, (gx + 90e3, gy + 20e3, 0, 1600e3, -4, 70)), (76.0, (gx + 90e3, gy + 10e3, 0, 1500e3, 4, 62)), (80.2, (gx + 40e3, gy, 0, 1380e3, 8, 57)),
             (87.4, (gx, gy, 0, 1260e3, -6, 54)), (91.0, (bx - 8e3, by, H, 120e3, 18, 50)), (95.4, (bx - 8e3, by, H, 100e3, 50, 46)),
             # Rueckmeldung 6, Punkt 1: keine stehende Draufsicht mehr – langsame Fahrt (Schwenk, Annaeherung) ueber West, dann ueber Ost
             (98.4, (gx, gy, 0, 1400e3, 14, 63)), (104.0, (gx - 20e3, gy, 0, 1260e3, 0, 57)), (107.5, (W_[0] - 20e3, W_[1] - 70e3, 0, 1120e3, 6, 56)), (119.2, (W_[0] + 30e3, W_[1] + 60e3, 0, 800e3, 46, 43)),
             (123.0, (E_[0], E_[1] - 20e3, 0, 800e3, -12, 53)), (130.6, (E_[0] + 10e3, E_[1] + 10e3, 0, 580e3, -52, 40)), (132.6, (760e3, 330e3, 0, 2500e3, -6, 66)), (133.9, (760e3, 330e3, 0, 2550e3, -4, 66)),
             (137.2, (gx, gy, 0, 1320e3, 0, 62)), (148.7, (gx, gy, 0, 1260e3, -12, 56)), (157.2, (gx, gy, 0, 1240e3, 8, 57)),
             (160.2, (tr[0], tr[1], H, 190e3, -24, 30)), (164.6, (tr[0] - 20e3, tr[1], H, 170e3, 6, 27)),
             (168.2, (*BV, -90, 40)), (180.6, (BV[0], BV[1], BV[2], 1340e3, -82, 39)), (185.0, (gx, gy, 0, 1300e3, -30, 54)), (201.0, (gx, gy, 0, 1260e3, -12, 55)),
             (204.6, (*E_, 0, 720e3, -8, 52)), (216.6, (*E_, 0, 680e3, 12, 49)), (219.0, (*BV, -90, 40)), (226.0, (BV[0], BV[1], BV[2], 1350e3, -84, 40)),
             (229.4, (mx, my, 0, 720e3, -50, 46)), (237.6, (mx, my, 0, 680e3, -34, 48)),
             (240.4, (gx, gy, 0, 1320e3, -6, 62)), (249.4, (gx, gy, 0, 1280e3, 4, 60)), (253.4, (bx - 6e3, by - 2e3, H, 96e3, 12, 52)), (260.8, (bx - 6e3, by - 2e3, H, 84e3, 46, 44)),
             (264.4, (gx, gy, 0, 1340e3, 6, 62)), (271.4, (gx + 30e3, gy + 30e3, 0, 1200e3, 0, 58)), (274.1, (zx, zy, 0, 700e3, 22, 60)),
             (276.4, (zx, zy, H, 1.6e3, self.az_end, 89.0))]                    # Sturz auf die Grenze: Uebergang ins Grenzmodell (c04 beginnt in der Aufsicht)
        c = campath([(t - A0, v) for t, v in K], ta - A0)
        sh = max(pulse(ta, a - 0.7, b + 0.2, 1.0, 1.0) for a, b in PICS)        # Karte rueckt nach links, solange rechts ein Bild steht
        if sh <= 0: return c
        a = math.radians(c.az); return Cam(c.target + np.array([math.cos(a), -math.sin(a), 0.0]) * 0.25 * c.dist * sh, c.dist, c.az, c.el, c.fov)

    def flow(self, f, tt, dens, size, col, out):
        s, e, ph, sp, arc = f; n = int(len(s) * min(1.0, max(0.0, dens)))
        if n <= 0: return
        u = (ph[:n] + tt * sp[:n]) % 1.0
        p = s[:n] + (e[:n] - s[:n]) * u[:, None]; p[:, 2] += 900 + arc[:n] * 4 * u * (1 - u)
        k = np.sqrt(np.clip(np.sin(np.pi * u), 0, 1))
        out.append(np.concatenate([p, (size * k)[:, None], np.broadcast_to(np.array(col, np.float32), (n, 3))], 1))

    def karte(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); d = cam.dist; P = self.P; R.env.update(self.env0)
        R.hide = 0.0; R.lights = []
        R.begin(cam, sky=0.55)
        dive = ramp(ta, 274.9, 276.2); NIGHTG = np.array((0.10, 0.15, 0.18))    # im Sturz auf die Grenze: Farben gehen in die Nacht des Grenzmodells ueber
        R.draw(self.rest, lit=0, tint=(*RESTC, 1))
        # ---- Zonen: Farbe und Anheben beim Nennen
        tz = dict(us=81.1, uk=82.5, fr=83.4, su=85.2)
        two = ramp(ta, 140.9, 142.6)                                          # zwei Staaten: die drei Westzonen werden eine Flaeche
        # Rueckmeldung 7, Block 3: die zwei Wege werden auf der Karte gezeigt (kein Rueckschnitt zum Ballon). Beides nur kurz und als Gedanke:
        # Weg 1 (241,8-245,0) das Land wird hell und warm, der Strom nach West-Berlin versiegt; Weg 2 (245,2-247,5) eine rote Linie laeuft einmal um das ganze Land.
        opt1 = pulse(ta, 241.8, 245.0, 0.8, 0.6); opt2 = pulse(ta, 245.2, 247.5, 0.25, 0.5); self.opt1 = opt1
        gw = pulse(ta, 106.0, 119.6, 0.8, 0.8); ge = pulse(ta, 119.6, 133.6, 0.8, 0.8); eb = pulse(ta, 123.1, 125.8, 0.2, 0.5) * (0.5 + 0.5 * math.sin(ta * 9.0))
        tr0 = 1 - ramp(ta, 68.3, 69.8)                                        # Beginn: Farbzustand des letzten Bildes von c00 (Ost rot, West blau, Berlin grau, flach)
        for k in ("su", "uk", "us", "fr"):
            u = ramp(ta, tz[k], tz[k] + 0.4); lift = 9000.0 * pulse(ta, tz[k], tz[k] + 1.6, 0.3, 0.8)
            c = np.array(GREY) * (1 - u) + np.array(COL[k]) * u
            if k != "su": c = c * (1 - two) + np.array(WESTC) * two
            g = (gw if k != "su" else ge) * 0.10
            if k != "su" and ge > 0: c = c * (1 - 0.45 * ge)
            if k == "su" and gw > 0: c = c * (1 - 0.45 * gw)
            if k == "su": c = c * (1 + 0.38 * eb)
            if k == "su": c = mix(c, np.array((0.86, 0.52, 0.30)), 0.55 * opt1) * (1 - 0.22 * opt2)   # Weg 1: das Land hellt auf; Weg 2: es wird dunkler
            c = mix(c, NIGHTG * (1.0 if k == "su" else 1.15), dive)
            if tr0 > 0: c = mix(c, np.array((0.66, 0.27, 0.20) if k == "su" else (0.19, 0.40, 0.62)), tr0)
            M = np.eye(4); M[2, 2] = 1 - 0.98 * tr0; M[2, 3] = lift
            if k == "su": g += 0.16 * opt1
            R.draw(self.zone[k], M, tint=(*c, 1), glow=(g, g * 0.8, g * 0.6))
            a = 0.55 * (1 - two if k != "su" else 1.0) * ramp(ta, 80.4, 81.2)
            R.line(self.zring[k], (0.04, 0.05, 0.08), 1.6, a, 1.0, lift=lift + 120)
        if opt2 > 0: R.line(self.zring["su"], RED, 5.0, opt2, 2.6, to=ramp(ta, 245.2, 246.8), lift=400.0, depth=False)   # Weg 2: eine rote Linie laeuft einmal um das ganze Land
        # ---- Gebiete oestlich von Oder und Neisse: 1945 noch Teil Deutschlands, dann unter polnische/sowjetische Verwaltung
        og = max(ramp(ta, 78.8, 80.6), tr0); c = np.array(GREY) * (1 - og) + np.array((0.36, 0.25, 0.16) if tr0 <= 0 else (0.145, 0.13, 0.135)) * og
        M = np.eye(4); M[2, 2] = 1 - 0.97 * og; R.draw(self.ostg, M, tint=(*c, 1))
        # ---- 1945: die Armeen der Sieger ruecken von beiden Seiten vor (Pfeile sinnbildlich)
        aa = pulse(ta, 69.6, 76.4, 0.6, 0.8)
        if aa > 0:
            for p0, p1, col, t0 in self.arrows:
                u = ease(ramp(ta, t0 + 0.6, t0 + 3.2)); v = (p1 - p0)[:2]; L = float(np.hypot(*v)); e = v / L
                M = np.eye(4); M[:2, 0] = e * L * max(u, 0.02); M[:2, 1] = np.array([-e[1], e[0]]) * 95e3; M[:3, 3] = p0
                R.draw(self.arrow, M, lit=0, tint=(*col, 1), alpha=0.82 * aa, emis=0.0)
        # ---- Berlin: vier Sektoren
        tb = dict(us=91.9, uk=92.4, fr=92.9, su=91.9)
        ln = ramp(ta, 217.4, 219.2) * (1 - ramp(ta, 249.6, 252.4)); late = pulse(ta, 217.3, 253.0, 2.0, 1.6)
        if True:
            for k in ("su", "us", "uk", "fr"):
                u = ramp(ta, tb[k], tb[k] + 0.6) if k != "su" else 1.0
                c0 = np.array(GREY) * (1 - ramp(ta, tz["su"], tz["su"] + 0.9)) + np.array(COL["su"]) * ramp(ta, tz["su"], tz["su"] + 0.9)
                c = c0 * (1 - u) + np.array(COL[k]) * u if k != 'su' else c0 * (1 + 0.22 * ramp(ta, 88.0, 90.0))
                if k != "su": c = c * (1 - two) + np.array(WESTC) * two
                if tr0 > 0: c = mix(c, np.array((0.30, 0.30, 0.36)), tr0)
                M = np.eye(4); M[2, 2] = 1 - 0.98 * tr0; M[2, 3] = 9000.0 * pulse(ta, tz["su"], tz["su"] + 1.9, 0.5, 0.9) + (1500.0 * pulse(ta, tb[k], tb[k] + 1.2, 0.3, 0.6) if k != "su" else 0)
                R.draw(self.sect[k], M, tint=(*c, 1))
                R.line(self.sring[k], (0.04, 0.05, 0.08), 1.4, 0.6 * ramp(ta, 91.8, 92.4) * (1.0 if d < 400e3 else 0.0), 1.0, lift=60)
        # ---- Lupe: West-Berlin als blaue Insel, vergroessert und angehoben (im Bild als "enlarged" gekennzeichnet)
        ML = np.eye(4); sc = 1 + LENS * ln; ML[0, 0] = ML[1, 1] = sc; ML[:2, 3] = self.pl[:2] * (1 - sc); ML[2, 3] = 2600.0 * ln
        if ln > 0:
            bl = 0.5 + 0.5 * math.sin(ta * 2.2); c = np.array(WESTC) * (1.25 + 0.1 * bl)
            for k in ("us", "uk", "fr"): R.draw(self.sect[k], ML, tint=(*c, 1), glow=tuple(x * (0.10 + 0.05 * bl) * ln for x in (0.4, 0.7, 1.0)))
            R.lprog["VP"].write((cam.VP @ ML).T.astype("f4").tobytes())
            R.line(self.mline, (0.62, 0.82, 1.0), 3.0, ln, 2.0, depth=False)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # ---- innerdeutsche Grenze
        gr = ramp(ta, 141.0, 143.0); shut = ramp(ta, 266.9, 273.6)
        if gr > 0:
            opn = pulse(ta, 157.0, 165.5, 0.6, 0.8)
            R.line(self.gline, (1.0, 0.86, 0.80), 2.6, gr * (1 - 0.5 * ramp(ta, 262, 266)), 1.0, dash=7000.0, depth=False)
        if tr0 > 0: R.line(self.gline, RED, 3.0, tr0, 2.0, depth=False)
        cl = pulse(ta, 216.9, 266.9, 1.2, 0.3)
        if cl > 0: R.line(self.gline, RED, 3.2, 0.9 * cl, 1.8, depth=False)
        if shut > 0:
            R.line(self.gline, RED, 4.5, 1.0, 2.6, to=shut, depth=False)
            M = np.eye(4); M[2, 2] = 16000.0 * ramp(ta, 267.5, 274.0) * (1 - 0.9995 * ramp(ta, 274.2, 275.8)); M[2, 3] = H * (1 - M[2, 2])
            R.draw(self.gwall, M, alpha=0.5, emis=1.3, lit=0, tint=(1.0, 0.30, 0.24, 1), count=int(self.gn * shut) // 6 * 6)
        # ---- Ost: eine Partei entscheidet; Fabriken, Hoefe, Laeden gehen an den Staat (Sinnbilder, Orte frei gewaehlt)
        pa = pulse(ta, 122.9, 133.8, 0.5, 0.8)
        if pa > 0:
            bl = 0.5 + 0.5 * math.sin(ta * 5.0)
            M = np.diag([30e3 * pa, 30e3 * pa, 30e3 * pa, 1.0]); M[:3, 3] = self.pparty
            R.draw(self.ic["partei"], M, tint=(0.80, 0.20, 0.16, 1), glow=tuple(x * (0.25 + 0.25 * bl) for x in (1.0, 0.3, 0.2)))
            tk = dict(fabrik=125.8, hof=126.5, laden=127.2)
            for i, (k, q) in enumerate(self.icons):
                u = ease(ramp(ta, tk[k] + 0.08 * (i % 4), tk[k] + 0.5 + 0.08 * (i % 4))) * pa
                if u <= 0: continue
                st = ramp(ta, 128.2 + 0.2 * i, 128.7 + 0.2 * i)
                c = mix(np.array((0.92, 0.84, 0.66)), np.array((0.86, 0.22, 0.17)), st)
                M = np.diag([31e3 * u, 31e3 * u, 31e3 * u, 1.0]); M[:3, 3] = q
                R.draw(self.ic[k], M, tint=(*c, 1), glow=tuple(x * 0.25 * pulse(ta, 128.2 + 0.2 * i, 129.4 + 0.2 * i, 0.2, 0.6) for x in (1.0, 0.3, 0.2)))
                if st > 0: R.line(self.rays[i], RED, 2.2, 0.75 * pa, 1.8, to=st, depth=False)
        # ---- Moskau
        a = pulse(ta, 131.0, 135.6, 0.3, 1.2)
        if a > 0: R.line(self.moscow, RED, 3.4, a, 2.4, to=ramp(ta, 131.2, 133.2), depth=False)
        # ---- Zug (schematisch)
        a = pulse(ta, 161.2, 166.0, 0.8, 0.8)
        if a > 0:
            R.line(self.schwellen, (0.36, 0.31, 0.27), 300.0, 0.95 * a, 1.0, meters=True)
            R.line(self.gleis, (0.86, 0.82, 0.72), 260.0, a, 1.0, meters=True)
            u = mix(0.30, 0.92, (ta - 161.2) / 4.8); p = self.rail_a + (self.rail_b - self.rail_a) * u; s = 6500.0 * a
            M = np.diag([-s, -s, s, 1.0]); M[:3, 3] = p; M[2, 3] -= 0.04 * s                     # Raeder auf den Schienen
            R.draw(self.train, M, emis=1.4)
        # ---- Panzer 1953
        tk = ramp(ta, 211.2, 213.8); a = pulse(ta, 211.2, 217.6, 0.5, 1.0)
        if a > 0:
            for i in TANKS:
                c = self.E[i]; ang = 0.5 + i * 0.9; off = (60e3 * (1 - tk) + 15e3)
                p = c + np.array([math.cos(ang) * off, math.sin(ang) * off, 0]); s = 36e3 * a
                ca, sa = -math.cos(ang), -math.sin(ang)
                M = np.eye(4); M[:3, 0] = (ca * s, sa * s, 0); M[:3, 1] = (-sa * s, ca * s, 0); M[2, 2] = s; M[:3, 3] = p
                R.draw(self.tank, M)
        # ---- Saeulen: Zuzuege je Jahr
        def bar_t(i):
            if i == 0: return 168.6
            if i == 1: return 173.6
            if i < 4: return 217.2 + 0.5 * (i - 2)
            if i == 4: return 218.4
            return 221.6 + 0.42 * (i - 5)
        bv = pulse(ta, 167.2, 183.6, 0.8, 1.2) + pulse(ta, 216.8, 228.2, 0.8, 1.6); self.bartop = []
        if bv > 0:
            for i, (p, yr, v) in enumerate(self.bars):
                u = ramp(ta, bar_t(i), bar_t(i) + 1.3)
                if u <= 0: continue
                hot = pulse(ta, bar_t(i), bar_t(i) + 3.5, 0.2, 1.5) if i in (0, 1, 4) else 0.0
                h = v / 331390.0 * 290e3 * u * bv; c = mix(np.array((0.90, 0.80, 0.60)), np.array((1.0, 0.62, 0.20)), hot)
                M = np.diag([38e3, 38e3, max(h, 1.0), 1.0]); M[:3, 3] = p
                R.draw(self.bar, M, tint=(*c, 1), emis=0.0, glow=tuple((0.10 + 0.22 * hot) * x for x in (1.0, 0.72, 0.36)))
                self.bartop.append((i, p + np.array([0, 0, h]), u))
        # ---- Mauer in Berlin
        w1 = ramp(ta, 254.4, 258.0); w2 = ramp(ta, 258.4, 260.6); wv = 1 - ramp(ta, 262.0, 264.0) * 0.0
        if w1 > 0:
            to = self.m_inner * w1 + (1 - self.m_inner) * w2
            R.line(self.mline, (0.92, 0.92, 0.95) if w2 <= 0 else RED, 2.2 + 1.8 * w2, 1.0, 1.4 + 1.2 * w2, to=to, dash=0.0 if w2 > 0 else 350.0, depth=False)
            if w2 > 0:
                M = np.eye(4); M[2, 2] = 2200.0 * ramp(ta, 258.4, 259.6); M[2, 3] = (H + 960.0) * (1 - M[2, 2])
                R.draw(self.mwall, M, alpha=0.9, emis=0.5, lit=0, tint=(0.80, 0.80, 0.84, 1), count=int(self.mk + (self.mn - self.mk) * w2) // 6 * 6)
        # ---- Lichtpunkte: Truemmer, Hilfe, Abwanderung, Aufstand
        dots, marks = [], []
        sz = 2900.0 * (d / 1100e3) ** 0.85
        ru = pulse(ta, 76.2, 80.8, 0.5, 0.9)
        if ru > 0:
            fl = 0.75 + 0.25 * np.sin(ta * 9 + np.arange(len(self.Ru)) * 2.1)
            marks.append(np.concatenate([self.Ru + np.array([0, 0, 600.0]), (5200.0 * ru * fl)[:, None], np.broadcast_to(np.array((1.0, 0.45, 0.16), np.float32), (len(self.Ru), 3))], 1))
        up = pulse(ta, 205.2, 216.4, 1.2, 2.0)
        if up > 0:
            n = len(self.E); on = np.clip((ta - 205.2) * 9.0 - np.arange(n), 0, 1); fl = 0.8 + 0.2 * np.sin(ta * 7 + np.arange(n) * 1.7)
            marks.append(np.concatenate([self.E + np.array([0, 0, 600.0]), (6800.0 * up * on * fl)[:, None], np.broadcast_to(np.array((1.0, 0.70, 0.22), np.float32), (n, 3))], 1))
        self.flow(self.f4, ta, pulse(ta, 115.3, 120.4, 1.0, 1.0), sz * 1.1, (1.0, 0.78, 0.30), dots)
        ppl = []
        self.flow(self.f1, ta, pulse(ta, 161.0, 203.6, 3.0, 2.6) * (0.45 + 0.55 * ramp(ta, 172.0, 176.0)), sz * 1.25, (1.0, 0.96, 0.88), ppl)
        # ab 1952 ist die Grenze dicht: die Menschen gehen aus dem Roten in die blaue Insel West-Berlin und sammeln sich dort
        if late > 0:
            f2 = (self.s2, self.pl + np.array([0, 0, 2600.0 * ln]) + self.j2 * (4e3 * (1 + LENS * ln)), *self.f2[2:])
            self.flow(f2, ta, late * (0.6 + 0.4 * ramp(ta, 221.5, 226.0)) * (1 - 0.85 * self.opt1), sz * 1.25, (1.0, 0.96, 0.88), ppl)
            n = int(len(self.gather) * min(1.0, max(0.0, (ta - 219.5) / 30.0)))
            if n:
                G = self.pl + np.array([0, 0, 600.0 + 2600.0 * ln]) + self.gather[:n] * (1 + LENS * ln)
                ppl.append(np.concatenate([G, (sz * 1.1 * late * np.clip((ta - 219.5) / 30.0 * len(self.gather) - np.arange(n), 0, 1))[:, None], np.broadcast_to(np.array((0.90, 0.96, 1.0), np.float32), (n, 3))], 1))
        if up > 0:                                                            # Menschenmengen 1953, weichen vor den Panzern zurueck
            sc = ramp(ta, 211.6, 214.4); C = np.array([c + (c - self.E[i]) * 1.6 * sc for c, i in self.crowd]); n = len(C)
            ppl.append(np.concatenate([C, np.full((n, 1), sz * 0.75 * up * (1 - 0.6 * sc)), np.broadcast_to(np.array((1.0, 0.78, 0.36), np.float32), (n, 3))], 1))
        if ppl: R.draw(R.instances(self.pawns, np.concatenate(ppl)[:900]), emis=0.55, lit=0)
        if marks: R.draw(R.instances(self.marks, np.concatenate(marks)), emis=1.1, lit=0)
        if dots: R.draw(R.instances(self.dots, np.concatenate(dots)), emis=0.45, lit=0)
        fl = pulse(ta, 222.6, 249.2, 2.0, 1.2); self.fl = fl
        if fl > 0:
            for k, (ln_, _) in enumerate(self.routes):
                R.line(ln_, (0.78, 0.88, 1.0), 1.6, 0.55 * fl * ramp(ta, 222.6 + 0.5 * k, 224.6 + 0.5 * k), 1.2, to=ramp(ta, 222.6 + 0.5 * k, 225.2 + 0.5 * k))
                Lp = self.route_pts[k]; nL = len(Lp) - 1                         # weisse Flieger ziehen den Bogen entlang nach Westen (Rueckmeldung 7: wieder als Flugzeuge erkennbar)
                for j in range(2):
                    u = ((ta - 223.4) * 0.13 + 0.5 * j + 0.31 * k) % 1.0
                    if ta < 225.2 + 0.5 * k and u > ramp(ta, 222.6 + 0.5 * k, 225.2 + 0.5 * k): continue      # erst fliegen, wo der Bogen schon steht
                    f_ = u * nL; i0 = min(int(f_), nL - 1); p = Lp[i0] + (Lp[i0 + 1] - Lp[i0]) * (f_ - i0); v = Lp[i0 + 1] - Lp[i0]; v /= np.linalg.norm(v)
                    sd = np.cross((0, 0, 1.0), v); sd /= np.linalg.norm(sd); up_ = np.cross(v, sd); s_ = 0.030 * cam.dist * fl * math.sin(math.pi * u) ** 0.4
                    M = np.eye(4); M[:3, 0] = v * s_; M[:3, 1] = sd * s_; M[:3, 2] = up_ * s_; M[:3, 3] = p
                    if s_ > 1.0: R.draw(self.plane_m, M, emis=0.9, lit=0)

        # =========================== Schrift
        o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=42):
            a = a * a * 0.92                                                   # dezent: kleiner, ruhiger einblenden
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 12), sub, "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=176, x=X + 2):
            o.text((x, y0 + 40 * i), s, "Inter-Bold.otf", 24, col, a * 0.92, "l", 3.0)
        def at(p, s, a, size=24, col=TEXT, sub=None, dy=0):
            q = cam.px(p)
            if q is None or a <= 0: return
            o.text((q[0], q[1] - size * 0.6 + dy), s, "Inter-Bold.otf", size, col, a, "m", 4.0)
            if sub: o.text((q[0], q[1] + size * 0.75 + dy), sub, "Inter-Medium.otf", size * 0.66, TEXT_DIM, a, "m", 1.0)
        def plab(q, s, a, size=24, col=TEXT, border=(120, 140, 175), anchor="m", sub=None):
            """Text auf dunkler Platte (Rueckmeldung 6, Punkt 35: nie Rot auf Rot)."""
            if q is None or a <= 0.004: return
            f = font("Inter-Bold.otf", size); wd = (f.getlength(s) + 2.5 * QS * (len(s) - 1)) / QS
            if sub: wd = max(wd, font("Inter-SemiBold.otf", size * 0.7).getlength(sub) / QS + 0.5 * len(sub))
            x0 = q[0] - wd / 2 if anchor == "m" else q[0]; y0 = q[1] - size * 0.6
            o.plate((x0 - 14, y0 - 5, x0 + wd + 14, y0 + size * (2.05 if sub else 1.22) + 7), a * 0.9, (8, 11, 19), border, 7)
            o.text((x0, y0), s, "Inter-Bold.otf", size, col, a, "l", 2.5)
            if sub: o.text((x0, y0 + size * 1.2), sub, "Inter-SemiBold.otf", size * 0.7, (205, 214, 230), a, "l", 0.5)
        def cities(a, names=None, size=17):
            for nm, p in self.city:
                if names and nm not in names: continue
                q = cam.px(p)
                if q is None or a <= 0: continue
                o.dot((q[0], q[1]), 3.2, (225, 232, 245), a * 0.9); o.text((q[0] + 9, q[1] - size * 0.62), nm, "Inter-SemiBold.otf", size, (225, 232, 245), a * 0.9, "l", 0.6)
        # 1945
        at(self.pb + np.array([0, 26e3, 0]), "BERLIN", tr0, 21)                # Name aus dem letzten Bild von c00 blendet mit aus
        head("1945", pulse(ta, 68.9, 76.2, 0.9), "THE WAR IS OVER" if ta > 70.6 else None)
        a = pulse(ta, 71.0, 76.2, 0.7)
        at(P((6.2, 51.3), H + 2500), "WESTERN ALLIES", a, 22, (160, 200, 255)); at(P((18.6, 51.7), H + 2500), "RED ARMY", a, 22, (255, 140, 120))
        o.text((W / 2, 960), "8 MAY 1945 · GERMANY SURRENDERS", "Inter-SemiBold.otf", 24, TEXT_DIM, pulse(ta, 74.6, 76.2, 0.6), "m", 3.0)
        o.picture("truemmer", ta, 76.5, 78.7, "r", 700, 170)
        at(P((17.0, 52.9), 2000.0), "EAST OF THE ODER AND NEISSE", pulse(ta, 79.6, 87.4, 0.8), 22, TEXT, sub="under Polish and Soviet administration")
        names = dict(us="AMERICAN", uk="BRITISH", fr="FRENCH", su="SOVIET")
        for k in names:
            a = pulse(ta, tz[k] + 0.2, 87.6) + pulse(ta, 97.0, 104.2) * 0.9
            at(self.zl[k] + np.array([0, 0, 9000.0 * pulse(ta, tz[k], tz[k] + 1.9, 0.5, 0.9)]), names[k], a, 25, sub="ZONE")
        head("BERLIN", pulse(ta, 88.4, 93.6, 0.7))
        if 91.7 < ta < 97:
            a = pulse(ta, 92.0, 96.4, 0.4, 0.6)
            for k, off in (("us", (-2e3, -11e3)), ("uk", (-13e3, 1e3)), ("fr", (-6e3, 12e3)), ("su", (14e3, 3e3))):
                at(self.pb + np.array([off[0], off[1], 900.0]), names[k], a * (1.0 if ta > tb[k] else 0.0), 19)
        o.text((W / 2, 900), "“ONLY TEMPORARY”", "InterDisplay-Bold.otf", 38, TEXT, pulse(ta, 95.0, 97.0, 0.5), "m", 2.0)
        o.picture("hitler-weg", ta, 100.3, 104.1, "r", 700, 170)
        o.picture("gegenteil", ta, 104.2, 107.6, "r", 700, 170)
        # West / Ost
        head("THE WEST", pulse(ta, 106.4, 119.4, 0.7), None, (140, 190, 255))
        # drei Bilder nacheinander im Takt: free elections 109,8 | several parties 110,9 | shops and companies 112,2
        o.picture("w-wahl", ta, 109.8, 111.2, "r", 700, 170, "FREE ELECTIONS")
        o.picture("w-parteien", ta, 110.9, 112.5, "r", 700, 170, "SEVERAL PARTIES")
        o.picture("w-laden", ta, 112.2, 115.4, "r", 700, 170, "PRIVATE SHOPS AND COMPANIES")
        o.text((W / 2, 960), "AMERICAN AID · MARSHALL PLAN", "Inter-SemiBold.otf", 24, AMBER, pulse(ta, 116.2, 119.4, 0.6), "m", 3.0)
        head("THE EAST", pulse(ta, 119.9, 133.7, 0.7), None, (255, 130, 110))
        a = pulse(ta, 123.2, 133.6, 0.6); q = cam.px(self.pparty + np.array([0, 0, 60e3]))
        if q and a > 0:
            sd = -1 if q[0] > W - 480 else 1                                  # am rechten Bildrand nach links ausweichen
            o.line([(q[0], q[1]), (q[0] + 150 * sd, q[1] - 50)], (255, 150, 135), 2.0, a * 0.9); o.dot((q[0], q[1]), 5.0, (255, 150, 135), a)
            plab((q[0] + 166 if sd > 0 else q[0] - 166 - 245, q[1] - 62), "ONE PARTY", a, 28, (255, 150, 135), (200, 80, 68), "l", sub="decides everything")
        for k, lab, tt in ((0, "FACTORIES", 125.9), (4, "FARMS", 126.6), (8, "SHOPS", 127.3)):
            st = ramp(ta, 128.2 + 0.2 * k, 128.9 + 0.2 * k)                   # geht an den Staat: Rand der Platte wird rot, Schrift bleibt hell
            plab(cam.px(self.icons[k][1] + np.array([0, 0, 66e3])), lab, pulse(ta, tt, 133.6), 25, tuple(int(mix(AMBER[i], TEXT[i], st)) for i in range(3)), tuple(int(mix((150, 130, 90)[i], (230, 84, 70)[i], st)) for i in range(3)))
        o.tag(self.pm, "MOSCOW", pulse(ta, 132.7, 135.2, 0.3), -90, -70, 28, RED)
        o.picture("streit", ta, 134.1, 140.5, "r", 700, 170)
        head("1949", pulse(ta, 139.4, 157.2, 0.7))
        cities(pulse(ta, 143.4, 157.0, 0.8), ("Berlin",))
        a = pulse(ta, 142.9, 157.3)
        at(P((8.1, 50.3), H), "WEST GERMANY", a, 30, sub="Federal Republic of Germany")
        dem = pulse(ta, 149.6, 152.5, 0.3, 0.5)
        at(P((12.9, 51.5), H), "EAST GERMANY", pulse(ta, 144.0, 157.3), 30, sub=None)
        q = cam.px(P((12.9, 51.5), H)); a = pulse(ta, 146.6, 157.3)
        if q and a > 0:
            parts = [("German ", TEXT_DIM), ("Democratic", tuple(int(mix(TEXT_DIM[i], AMBER[i], dem)) for i in range(3))), (" Republic", TEXT_DIM)]
            f = font("Inter-Medium.otf", 20); wd = sum(f.getlength(s) for s, _ in parts) / QS; x = q[0] - wd / 2
            for s, c in parts:
                o.text((x, q[1] + 24), s, "Inter-Medium.otf", 20, c, a, "l", 0.0); x += f.getlength(s) / QS
        o.picture("scheinwahl", ta, 152.6, 157.3, "r", 700, 170)
        o.picture("bahnsteig", ta, 161.0, 167.4, "r", 640, 190)
        # Zahlen
        head("EAST → WEST", pulse(ta, 170.6, 180.7, 0.7), "PEOPLE PER YEAR")
        head("2.7 MILLION", pulse(ta, 223.3, 237.6), "LEFT BETWEEN 1949 AND 1961", TEXT, 58)
        for i, top, u in getattr(self, "bartop", []):
            p, yr_, v = self.bars[i]; qb = cam.px(p + np.array([30e3, 0, 0])); qt = cam.px(top)
            # Rueckmeldung 6, Punkte 16/35: je Saeule immer nur EINE Zahl (erst die gesprochene in Bernstein, danach derselbe Wert in Weiss),
            # groesser, und nur an Saeulen mit Abstand zueinander; 1949 steht links neben der Saeule (frei von der Nachbarin 1950)
            BIG = {0: ("129,000", 173.4), 1: ("ALMOST 200,000", 180.7), 4: ("331,000", 225.6)}
            if qb: o.text((qb[0], qb[1] + 8), str(yr_), "Inter-Bold.otf", 19, TEXT_DIM, u * bv, "m", 0.5)
            if not qt or i not in (0, 1, 4, 7, 12): continue
            xy, anc = ((qt[0] - 30, qt[1] - 6), "r") if i == 0 else ((qt[0], qt[1] - 16), "m")
            if i in BIG and ta < BIG[i][1]:
                o.text((xy[0], xy[1] - 36), BIG[i][0], "Inter-Bold.otf", 32, AMBER, u * bv * pulse(ta, bar_t(i) + 0.4, BIG[i][1], 0.4, 0.5), anc, 1.2)
            else:
                o.text((xy[0], xy[1] - 24), "%d,000" % round(v / 1000), "Inter-Bold.otf", 22, TEXT, u * bv * 0.95 * (ramp(ta, BIG[i][1], BIG[i][1] + 0.5) if i in BIG else 1.0), anc, 0.8)
        # Gruende
        o.picture("enteignung", ta, 181.2, 187.4, "r", 700, 170)
        o.picture("glaube", ta, 187.4, 191.2, "r", 700, 170)
        o.picture("schlange", ta, 191.2, 196.3, "r", 700, 170)
        o.picture("schaufenster", ta, 196.3, 201.1, "r", 700, 170)
        # 1953
        head("1953", pulse(ta, 201.8, 221.3, 0.7))
        for i, nm in enumerate(TOWNS53):
            if nm not in ("Halle", "Gera"): at(self.E[i] + np.array([0, 0, 9e3]), nm, pulse(ta, 205.5 + 0.11 * i, 216.6), 19, dy=-18)
        o.picture("juni-1953", ta, 211.3, 217.1, "r", 640, 190, "17 JUNE 1953")
        for nm, t0, t1, cap in STUFEN: o.picture(nm, ta, t0, t1, "r", 640, 190, cap)
        # 1961
        a = pulse(ta, 225.9, 233.6)
        if a > 0:
            for i in range(6):
                cx, cy = W - 96 - 300 + 60 * i - 15, 250; c = AMBER if i == 0 else (120, 132, 152)
                o.dot((cx, cy - 34), 11, c, a); o.plate((cx - 15, cy - 20, cx + 15, cy + 30), a, c, c, 12)
            o.text((W - 96, 300), "ROUGHLY 1 IN 6", "Inter-Bold.otf", 30, TEXT, a, "r", 3.0)
        o.text((W - 96, 346), "MOSTLY THE YOUNG", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 228.2, 233.6), "r", 3.0)
        o.text((W - 96, 378), "DOCTORS · TEACHERS · ENGINEERS" if ta > 232.2 else ("DOCTORS · TEACHERS" if ta > 231.4 else "DOCTORS"), "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 230.5, 233.6, 0.3), "r", 3.0)
        o.text((W - 96, 222), "NEAR THE END:", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 233.9, 237.7), "r", 3.0)
        o.text((W - 96, 256), "CLOSE TO 1,000 PEOPLE A DAY", "Inter-Bold.otf", 32, AMBER, pulse(ta, 235.2, 237.7, 0.3), "r", 3.0)
        # Weg ueber West-Berlin erklaeren: Grenze dicht, blaue Insel (vergroessert), Flug nach Westdeutschland
        a = pulse(ta, 218.2, 249.4)
        o.tag(self.grenze[int(len(self.grenze) * GI)] + np.array([0, 0, 600.0]), "INNER BORDER", a, -200, 30 + 100 * ramp(ta, 237.6, 240.4), 24, RED, sub="sealed since 1952")
        o.tag(self.pl + np.array([34e3 * ln, -30e3 * ln, 3000.0]), "WEST BERLIN", pulse(ta, 218.8, 249.4, 0.7), 120, 80, 26, (150, 200, 255), sub="the last open door")
        for (ln_, b_), nm in zip(self.routes, ("Hamburg", "Hanover", "Frankfurt")):
            q = cam.px(b_)
            if q: o.text((q[0], q[1] + 8), nm, "Inter-SemiBold.otf", 19, (205, 222, 245), getattr(self, "fl", 0.0) * ramp(ta, 225.0, 226.2) * 0.9, "m", 0.8)
        item(0, "1   BECOME A PLACE PEOPLE WANT TO STAY", pulse(ta, 241.8, 247.2, 0.6), TEXT, 96)
        item(1, "2   LOCK THEM IN", pulse(ta, 245.2, 247.2, 0.5), RED, 96)
        head("13 AUGUST 1961" if ta > 249.5 else "THE NIGHT OF 13 AUGUST", pulse(ta, 247.6, 260.8, 0.7))
        o.text((W / 2, 930), "THE BERLIN WALL", "InterDisplay-Bold.otf", 38, RED, pulse(ta, 259.2, 261.2, 0.6), "m", 3.0)
        a = pulse(ta, 252.6, 261.0)
        at(self.pb + np.array([-11e3, -3e3, 900.0]), "WEST BERLIN", a, 22); at(self.pb + np.array([13e3, 2e3, 900.0]), "EAST BERLIN", a, 22)
        head("ALMOST 1,400 KM", pulse(ta, 267.9, 275.4, 0.7, 0.6), "THE INNER GERMAN BORDER", RED)
        o.tag(self.grenze[0] + np.array([0, 15e3, 0]), "BALTIC SEA", pulse(ta, 269.6, 274.6, 0.4, 0.5), 110, -70, 26)
        o.tag(self.grenze[-1] + np.array([-25e3, -40e3, 0]), "BAVARIA", pulse(ta, 272.4, 275.0, 0.4, 0.5), -110, 70, 26)
        # Quellenzeilen
        o.note("Zones from today's state borders (Natural Earth); south-west zone line approximate · eastern territories: 1920 borders (historical-basemaps), East Prussia approximate · arrows symbolic", pulse(ta, 69.2, 87.4))
        o.note("Zones drawn from today's state borders (Natural Earth); south-west zone line approximate · icons are symbols, places chosen freely", pulse(ta, 97.2, 133.0))
        o.note("Sectors drawn from today's Berlin districts (Geoportal Berlin)", pulse(ta, 88.5, 96.6) + pulse(ta, 252.0, 261.0))
        o.note("Train schematic · border line from today's state borders", pulse(ta, 159.4, 164.6))
        o.note("Registered arrivals from East Germany per year (West German emergency reception procedure); 1961 up to 13 August", pulse(ta, 168.0, 180.6) + pulse(ta, 217.4, 227.4))
        o.note("Selected centres of the June 1953 uprising · figures and tanks are symbols", pulse(ta, 205.4, 217.0))
        o.note("Inner border sealed in 1952: most people now leave through West Berlin · West Berlin enlarged, figures symbolic · flights to West Germany along the three air corridors (arcs schematic, planes symbolic)", pulse(ta, 227.6, 249.4))
        fade = 1.0 - ramp(ta, 275.9, 276.4)
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

if __name__ == "__main__":
    run(Teilung())
