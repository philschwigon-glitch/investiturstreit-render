"""Umlandkarte: damit die Karte nie nur ein Ausschnitt um Poessneck ist. Gelaende bis 230 km, Strassen nach Klassen (OSM heute:
Korridore Poessneck-Startplatz und Poessneck-Gera; Natural Earth fuer die Fernstrassen), Doerfer als Hausgruppen, Wald und Baumreihen
im Korridor, EINE durchgehende Grenzlinie, Umriss Deutschlands, Ost/West leicht getoent.

Vorgaben seit Rueckmeldung 5 (Regeln C, F, J):
- draw(cam, ta=…): KEINE Staedtelichter (lights=0.0). Wer sie will: lights=1.0 -> ein ruhiger kleiner Punkt je Stadt (kein Haufen).
- labels(o, cam, big=(…)): nur Berlin/Leipzig/Dresden (ORIENT) plus die in big=/only= genannten. Nahkarte mit Nachbarorten:
  labels(o, cam, nah=True) (Auswahl nach Abstand wie frueher) oder only=("Naila", "Hof").
- Grenze: eine Linie – genau (OSM, Thueringen/Bayern), wo vorhanden, sonst Natural Earth, buendig angesetzt (self.grenze).
  self.border / self.inner gibt es weiter (Einzelteile fuer Szenen, die selbst zeichnen) – nie beide zusammen zeichnen.
- Fahrten: Klasse Fahrt (unten) – Wagen auf der Strasse in Fahrtrichtung, gefahrene Strecke hell, Rest gedimmt, Kamera faehrt ruhig mit.

Strassen, Doerfer (Hausgruppen an den OSM-Ortspunkten, Haeuser selbst schematisch), Wald (OSM-Flaechen), Baumreihen (schematisch):
heutiger Stand – im Bild kennzeichnen, z. B. o.note("roads, villages, forest: today's map (© OpenStreetMap contributors) · houses and trees schematic")."""
import json, math, os, types
import numpy as np
import moderngl
from drei import *
from prep import proj

# Name, Laenge, Breite, Einwohner in Tausend (grobe Groessenordnung um 1979), Seite
TOWNS = [("Pößneck", 11.5936, 50.6944, 20, "O"), ("Saalfeld", 11.36, 50.65, 33, "O"), ("Rudolstadt", 11.33, 50.72, 32, "O"), ("Neustadt (Orla)", 11.74, 50.74, 10, "O"),
         ("Triptis", 11.87, 50.735, 5, "O"), ("Schleiz", 11.81, 50.58, 8, "O"), ("Lobenstein", 11.64, 50.45, 5, "O"), ("Ziegenrück", 11.65, 50.615, 1, "O"),
         ("Zeulenroda", 11.98, 50.65, 14, "O"), ("Kahla", 11.59, 50.805, 9, "O"), ("Jena", 11.586, 50.927, 104, "O"), ("Weimar", 11.33, 50.98, 63, "O"),
         ("Erfurt", 11.03, 50.98, 210, "O"), ("Gera", 12.083, 50.878, 123, "O"), ("Plauen", 12.13, 50.495, 78, "O"), ("Zwickau", 12.49, 50.72, 121, "O"),
         ("Karl-Marx-Stadt", 12.92, 50.83, 317, "O"), ("Leipzig", 12.375, 51.34, 563, "O"), ("Halle", 11.97, 51.48, 232, "O"), ("Suhl", 10.69, 50.61, 44, "O"),
         ("Sonneberg", 11.17, 50.36, 29, "O"), ("Naumburg", 11.81, 51.15, 33, "O"), ("Altenburg", 12.43, 50.985, 55, "O"), ("Dresden", 13.74, 51.05, 516, "O"),
         ("Magdeburg", 11.63, 52.13, 289, "O"), ("Berlin", 13.40, 52.52, 3000, "B"),
         ("Naila", 11.70, 50.33, 9, "W"), ("Hof", 11.92, 50.32, 53, "W"), ("Kronach", 11.33, 50.24, 18, "W"), ("Coburg", 10.97, 50.26, 46, "W"),
         ("Bayreuth", 11.58, 49.945, 70, "W"), ("Bamberg", 10.89, 49.89, 71, "W"), ("Nürnberg", 11.08, 49.45, 484, "W"), ("Würzburg", 9.95, 49.79, 128, "W"),
         ("Kassel", 9.48, 51.31, 196, "W"), ("Fulda", 9.68, 50.55, 57, "W"), ("Frankfurt", 8.68, 50.11, 630, "W"), ("München", 11.58, 48.14, 1300, "W"),
         ("Hannover", 9.74, 52.37, 535, "W"), ("Hamburg", 9.99, 53.55, 1650, "W"), ("Köln", 6.96, 50.94, 977, "W"), ("Stuttgart", 9.18, 48.78, 580, "W")]
ORIENT = ("Berlin", "Leipzig", "Dresden")               # Orientierungsstaedte: die einzigen Namen, die labels() von sich aus zeigt
WARM = (1.0, 0.80, 0.50)
SPEED = {"motorway": 28, "trunk": 24, "primary": 20, "secondary": 17, "tertiary": 14, "unclassified": 11, "residential": 8, "living_street": 5, "service": 5, "track": 3.5,
         "motorway_link": 16, "trunk_link": 14, "primary_link": 12, "secondary_link": 11, "tertiary_link": 10}
# Strassenklassen: Typen, Breite (m), Mindestbreite im Bild (px; 0 = blendet mit der Entfernung aus), Farbe, Ausblenden (log10 Abstand)
KLASSEN = [("f", ("service", "track"), 3.0, 0.0, (0.30, 0.29, 0.25), None),
           ("e", ("unclassified", "residential", "living_street"), 4.5, 0.0, (0.40, 0.385, 0.33), None),
           ("d", ("tertiary", "tertiary_link"), 5.5, 1.3, (0.46, 0.44, 0.37), (4.5, 4.8)),
           ("c", ("secondary", "secondary_link"), 6.5, 1.7, (0.55, 0.52, 0.42), (4.75, 5.0)),
           ("b", ("primary", "primary_link", "trunk_link", "motorway_link"), 7.5, 2.1, (0.66, 0.61, 0.47), (5.2, 5.5)),
           ("a", ("motorway", "trunk"), 11.0, 2.6, (0.74, 0.68, 0.52), (5.2, 5.5))]
KL = {t: k[0] for k in KLASSEN for t in k[1]}
ORTSGROESSE = {"town": 46, "village": 16, "hamlet": 6, "isolated_dwelling": 2}
KORRIDOR = (-5600.0, 5000.0, 5200.0, 20600.0)           # Wald aus data/wald-korridor.json (prep_korridor.py): x0, x1, y0, y1

def _tri(G, x, y):
    """Hoehe auf einem Dreiecksnetz wie welt.terrain() (Raster x0, y0, Schritt, Z; Diagonale von unten links nach oben rechts)."""
    x0, y0, st, Z = G; fx, fy = (x - x0) / st, (y - y0) / st
    i = np.clip(np.floor(fx).astype(int), 0, Z.shape[1] - 2); j = np.clip(np.floor(fy).astype(int), 0, Z.shape[0] - 2); u, v = np.clip(fx - i, 0, 1), np.clip(fy - j, 0, 1)
    z00, z10, z11, z01 = Z[j, i], Z[j, i + 1], Z[j + 1, i + 1], Z[j + 1, i]
    return np.where(u >= v, z00 + (z10 - z00) * u + (z11 - z10) * v, z00 + (z11 - z01) * u + (z01 - z00) * v)

def _resample(x, y, step):
    d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
    if d[-1] <= step: return x, y
    s = np.linspace(0, d[-1], int(math.ceil(d[-1] / step)) + 1); return np.interp(s, d, x), np.interp(s, d, y)

def _dp(P, tol):
    """Linienzug vereinfachen (Douglas-Peucker in der Ebene): fuer die Fernsicht, damit eine fein gezackte Linie nicht dicker wirkt als eine grobe."""
    P = np.asarray(P); keep = np.zeros(len(P), bool); keep[[0, -1]] = True; st = [(0, len(P) - 1)]
    while st:
        i, j = st.pop()
        if j - i < 2: continue
        a, b = P[i, :2], P[j, :2]; v = b - a; n = max(float(np.hypot(*v)), 1e-9); q = P[i + 1:j, :2] - a
        dd = np.abs(q[:, 0] * v[1] - q[:, 1] * v[0]) / n if n > 1e-6 else np.hypot(q[:, 0], q[:, 1]); k = int(np.argmax(dd))
        if dd[k] > tol: keep[i + 1 + k] = True; st += [(i, i + 1 + k), (i + 1 + k, j)]
    return P[keep]

def _haus(g, x, y, z, ang, w, d, h, col, roof, lit):
    """Schlichtes Haus mit Satteldach (First laengs der Breite w), optional ein warmes Fenster zur Strasse."""
    c, s = math.cos(ang), math.sin(ang); T = lambda px, py, pz: (x + c * px - s * py, y + s * px + c * py, z + pz)
    a, b = w / 2, d / 2; V = [T(-a, -b, -1.5), T(a, -b, -1.5), T(a, b, -1.5), T(-a, b, -1.5), T(-a, -b, h), T(a, -b, h), T(a, b, h), T(-a, b, h)]
    g.quads([[V[0], V[1], V[5], V[4]], [V[1], V[2], V[6], V[5]], [V[2], V[3], V[7], V[6]], [V[3], V[0], V[4], V[7]]], col)
    r = h + d * 0.42; F0, F1 = T(-a, 0, r), T(a, 0, r); o = 0.35
    g.quads([[T(-a - o, -b - o, h - 0.2), T(a + o, -b - o, h - 0.2), T(a + o, 0, r + 0.05), T(-a - o, 0, r + 0.05)], [T(a + o, b + o, h - 0.2), T(-a - o, b + o, h - 0.2), T(-a - o, 0, r + 0.05), T(a + o, 0, r + 0.05)]], roof)
    g.tris([[V[4], V[7], F0], [V[6], V[5], F1]], col)
    if lit: g.quads([[T(-0.9, -b - 0.06, 1.0), T(0.2, -b - 0.06, 1.0), T(0.2, -b - 0.06, 2.1), T(-0.9, -b - 0.06, 2.1)]], (1.0, 0.74, 0.42), 1.0)

class Umland:
    def __init__(self, R, w, terrain=True, hole=None, hole_mid=(-36000, 36000, -34000, 42000), detail=True):
        """w: welt.Welt. terrain=True legt weites Gelaende ohne Wald an (hole = Aussparung fuer das feine Gelaende der Szene).
        terrain=False: die Szene bringt ihr Gelaende mit (Welt aus c00: fein bis ±2960 m, dann dasselbe 150-m-Raster).
        detail=False spart Doerfer, Wald und Baeume (schnellerer Start fuer reine Fernkarten)."""
        self.R, self.w = R, w
        x0, x1, y0, y1 = hole_mid
        self.hole = hole if hole is not None else ((-2960.0, 2960.0, -2960.0, 2960.0) if not terrain else None)
        if terrain:
            self.t_mid = R.mesh(w.terrain(x0, x1, y0, y1, 150.0, hole=hole, forest=False))
            self.t_wide = R.mesh(w.terrain(-230000, 230000, -230000, 230000, 1000.0, hole=(x0 + 500, x1 - 500, y0 + 500, y1 - 500), forest=False))
        # Hoehen der gezeichneten Netze (fuer hz): 150-m-Raster in der Mitte, 1000 m aussen
        gx, gy = np.arange(x0, x1 + 75.0, 150.0), np.arange(y0, y1 + 75.0, 150.0); X, Y = np.meshgrid(gx, gy); self._gm = (float(x0), float(y0), 150.0, w.height(X, Y).astype(np.float64)); self._gmb = (x0, gx[-1], y0, gy[-1])
        gw = np.arange(-230000, 230500, 1000.0); X, Y = np.meshgrid(gw, gw); self._gw = (-230000.0, -230000.0, 1000.0, w.height(X, Y).astype(np.float64))
        C = w.countries(0.0); self.c = {k: R.mesh(C[k]) for k in ("ost", "west", "rest", "berlin")}
        NE = w.inner_border(0.0); self.inner = R.lines(NE); B = w.border(); self.border_pts = B; self.border = R.lines(B)
        self.grenze_pts = self._eine_grenze(np.asarray(B, np.float64), NE); self.grenze = R.lines(self.grenze_pts)
        self._glod = [(4.9, self.grenze)] + [(ld, R.lines([_dp(L, tol) for L in self.grenze_pts])) for ld, tol in ((5.4, 25.0), (5.9, 80.0), (9.9, 250.0))]   # (bis log10 Abstand, Linie)
        self.outline = R.lines([np.concatenate([r, np.zeros((len(r), 1))], 1) for k in ("ost", "west") for r in w.rings[k]])
        # Staedte: towns[name] = (x, y, z, Einwohner, Seite); lp = alte Lichterhaufen (nur noch fuer f_gemein.Lichter), lp1 = ein Punkt je Stadt
        rng = np.random.default_rng(4); self.towns = {}; P = []; P1 = []
        for name, lo, la, pop, side in TOWNS:
            x, y = proj(lo, la); x, y = float(x), float(y); z = float(w.height(x, y)[0]); self.towns[name] = (x, y, z, pop, side)
            n = int(np.clip(pop * 1.6, 10, 420)); r = 260.0 * math.sqrt(pop)
            q = rng.normal(0, 1, (n, 2)) * r * 0.5; zz = w.height(x + q[:, 0], y + q[:, 1])
            P.append(np.stack([x + q[:, 0], y + q[:, 1], zz + 12.0, rng.uniform(0.6, 1.3, n), np.full(n, float(pop))], 1))
            P1.append([x, y, z + 20.0, 0.55 + 0.22 * math.log10(max(pop, 1.0)), float(pop)])
        self.lp = np.concatenate(P).astype(np.float32); self.lp1 = np.array(P1, np.float32)
        self.lmesh = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((len(self.lp1), 7), np.float32))
        # Strassen
        self._seg = []; kl = {k[0]: [] for k in KLASSEN}; seen = set(); self._rp = []; band = {"f": Geo(), "e": Geo(), "ad": Geo(), "m": Geo()}; self._rl = []; KW = {k[0]: (k[2], k[4]) for k in KLASSEN}           # _rp: Stuetzpunkte (x, y, Richtung, Klasse) fuer Doerfer/Baeume
        for f in ("strassen-umland.json", "osm-poessneck.json", "osm-start.json"):
            p = f"{ROOT}/data/{f}"
            if not os.path.exists(p): continue
            for row in json.load(open(p))["strassen"]:
                typ, g = row[0], row[2]
                if typ not in SPEED or len(g) < 2: continue
                self._seg.append((typ, g)); key = (typ, len(g), round(g[0][0], 5), round(g[0][1], 5), round(g[-1][0], 5), round(g[-1][1], 5))
                if key in seen: continue
                seen.add(key); x, y = proj([q[0] for q in g], [q[1] for q in g]); x, y = _resample(x, y, 40.0)
                kl[KL[typ]].append(np.stack([x, y, self.hz(x, y) + 3.0], 1)); self._band(band, KL[typ], *_resample(x, y, 18.0), *KW[KL[typ]])
                self._rl.append((x, y))
                if len(x) > 1:
                    an = np.arctan2(np.gradient(y), np.gradient(x)); self._rp.append(np.stack([x, y, an, np.full(len(x), "fedcba".index(KL[typ]))], 1))
        self.kl = {k: (R.lines(v) if v else None) for k, v in kl.items()}; self.band = {k: (R.mesh(g) if g.p else None) for k, g in band.items()}; self._rp = np.concatenate(self._rp) if self._rp else np.zeros((0, 4))
        fern = []; p = f"{ROOT}/data/strassen-fern.json"
        if os.path.exists(p):
            from scipy.spatial import cKDTree
            ab = self._rp[self._rp[:, 3] >= 4][:, :2]; tree = cKDTree(ab) if len(ab) else None
            for g in json.load(open(p)):
                x, y = proj([q[0] for q in g], [q[1] for q in g]); x, y = _resample(x, y, 600.0); L = np.stack([x, y, w.height(x, y) + 25.0], 1)
                keep = np.ones(len(L), bool) if tree is None else tree.query(L[:, :2])[0] > 1600.0       # wo die genaue OSM-Strasse liegt, entfaellt die grobe (keine Doppellinien)
                i = 0
                while i < len(L):
                    if not keep[i]: i += 1; continue
                    j = i
                    while j < len(L) and keep[j]: j += 1
                    if j - i > 1: fern.append(L[i:j])
                    i = j
        self.fern = R.lines(fern) if fern else None
        self._graph = None; self.detail = False; self._inst = {}
        if detail:
            try: self._detail()
            except Exception as e: print("umland: Detail entfaellt (%s)" % e, flush=True)

    # ------------------------------------------------------------------ Hoehe, Grenze
    def hz(self, x, y):
        """Hoehe der GEZEICHNETEN Gelaendeflaeche (grobes Netz ausserhalb der feinen Aussparung) – damit Wagen, Haeuser und Strassen aufliegen."""
        x, y = np.atleast_1d(np.asarray(x, np.float64)), np.atleast_1d(np.asarray(y, np.float64)); b = self._gmb
        z = np.where((x >= b[0]) & (x <= b[1]) & (y >= b[2]) & (y <= b[3]), _tri(self._gm, x, y), _tri(self._gw, x, y))
        if self.hole is not None:
            h = self.hole; m = (x > h[0]) & (x < h[1]) & (y > h[2]) & (y < h[3])
            if m.any(): z = z.copy(); z[m] = self.w.height(x[m], y[m])
        return z

    def _band(self, band, k, x, y, wm, col):
        """Strasse als Band auf dem Gelaende (Nahsicht: liegt richtig in der Perspektive), mit dunklem Rand darunter."""
        if len(x) < 2: return
        tx, ty = np.gradient(x), np.gradient(y); n = np.maximum(np.hypot(tx, ty), 1e-6); nx, ny = -ty / n, tx / n; i = "fedcba".index(k); g = band[k if k in "fe" else "ad"]
        for hw, c, lift in ((wm * 0.5 + 0.75, (0.075, 0.085, 0.085), 0.40), (wm * 0.5, col, 0.70 + 0.05 * i)):
            lx, ly, rx, ry = x + nx * hw, y + ny * hw, x - nx * hw, y - ny * hw; A = np.stack([lx, ly, self.hz(lx, ly) + lift], 1); B = np.stack([rx, ry, self.hz(rx, ry) + lift], 1)
            Q = np.stack([B[:-1], B[1:], A[1:], A[:-1]], 1); g.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0), c, 0.0, np.broadcast_to(np.array([0, 0, 1.0], np.float32), (len(Q) * 2, 3, 3)))
        # Markierung (nur Nahsicht, nur im Korridor Poessneck–Startplatz): Mittellinie gestrichelt, Randlinien
        if k in "bcd" and x.min() > -6000 and x.max() < 6000 and y.min() > -6000 and y.max() < 27600:
            d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))]); gm = band["m"]; up = np.array([0, 0, 1.0], np.float32); lz = 0.70 + 0.05 * i + 0.05; wc = (0.62, 0.61, 0.56)
            def strip(s0, s1, off, hwd):
                P = [np.stack([np.interp(s_, d, x) + np.interp(s_, d, nx) * (off + e), np.interp(s_, d, y) + np.interp(s_, d, ny) * (off + e)], 1) for s_ in (s0, s1) for e in (-hwd, hwd)]
                P = [np.concatenate([q, (self.hz(q[:, 0], q[:, 1]) + lz)[:, None]], 1) for q in P]; Q = np.stack([P[0], P[2], P[3], P[1]], 1)
                gm.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]], 0), wc, 0.0, np.broadcast_to(up, (len(Q) * 2, 3, 3)))
            s0 = np.arange(3.0, d[-1] - 4.0, 9.0)
            if len(s0): strip(s0, s0 + 3.0, 0.0, 0.07)
            if k in "bc" and d[-1] > 12:
                e = np.arange(0.0, d[-1], 9.0); e = np.append(e, d[-1])
                for off in (-(wm * 0.5 - 0.3), wm * 0.5 - 0.3): strip(e[:-1], e[1:], off, 0.06)

    def _eine_grenze(self, B, NE):
        """Eine Linie: genaue Grenze (OSM) + die Natural-Earth-Linie nur dort, wo die genaue fehlt, an deren Enden buendig angesetzt."""
        from scipy.spatial import cKDTree
        tree = cKDTree(B[:, :2]); ends = (B[0], B[-1]); out = [B.astype(np.float32)]
        end_of = lambda p: min(ends, key=lambda e: math.hypot(e[0] - p[0], e[1] - p[1]))
        def lay(P):
            x, y = _resample(P[:, 0], P[:, 1], 400.0); return np.stack([x, y, self.w.height(x, y) + 2.0], 1).astype(np.float32)
        for L in NE:
            L = np.asarray(L, np.float64)[:, :2]; near = np.nonzero(tree.query(L)[0] < 2500.0)[0]
            if len(near) == 0: out.append(lay(L)); continue
            i0, i1 = int(near[0]), int(near[-1]); A, C = L[:i0], L[i1 + 1:]
            if len(A) >= 1: out.append(lay(np.concatenate([A, [end_of(L[i0])[:2]]])))
            if len(C) >= 1: out.append(lay(np.concatenate([[end_of(L[i1])[:2]], C])))
        return out

    # ------------------------------------------------------------------ Doerfer, Wald, Baeume
    def _detail(self):
        from scipy.spatial import cKDTree
        from scipy.ndimage import gaussian_filter, distance_transform_edt
        from PIL import Image, ImageDraw
        R, w = self.R, self.w; rng = np.random.default_rng(11); rp = self._rp
        hole = self.hole; inhole = (lambda x, y: (x > hole[0]) & (x < hole[1]) & (y > hole[2]) & (y < hole[3])) if hole is not None else (lambda x, y: np.zeros(np.shape(x), bool))
        # --- echte Grundrisse (OSM heute) fuer das Gebiet, das die Szene NICHT selbst geladen hat; Rahmen beider Gebiete merken
        boxes = []; self.stadt = None
        for area in ("poessneck", "start"):
            p = f"{ROOT}/data/osm-{area}.json"
            if not os.path.exists(p): continue
            H = json.load(open(p))["haeuser"] if area != w.area else w.osm["haeuser"]
            c = np.array([np.mean(r, axis=0) for r in H if len(r) > 3]); cx, cy = proj(c[:, 0], c[:, 1]); boxes.append((cx.min(), cx.max(), cy.min(), cy.max()))
            if area != w.area: self.stadt = R.mesh(type(w).houses(types.SimpleNamespace(osm={"haeuser": H}, height=self.hz)))
        inbox = lambda x, y: any(b[0] - 150 < x < b[1] + 150 and b[2] - 150 < y < b[3] + 150 for b in boxes)
        # --- Doerfer: Hausgruppen entlang der Strassen am OSM-Ortspunkt (Haeuser schematisch), dazu helle Siedlungsflecken fuer die Mittelsicht
        orte = {}
        for f in ("strassen-umland.json", "osm-poessneck.json", "osm-start.json"):
            p = f"{ROOT}/data/{f}"
            if os.path.exists(p):
                for o in json.load(open(p)).get("orte", []):
                    if o[0] in ORTSGROESSE: orte[(o[1], round(o[2], 3), round(o[3], 3))] = o
        tree = cKDTree(rp[:, :2]) if len(rp) else None; g = Geo(); fl = Geo(); self.doerfer = []
        fein = cKDTree(np.concatenate([np.stack(_resample(x, y, 7.0), 1) for x, y in self._rl])) if self._rl else None; frei = lambda hx, hy: fein is None or fein.query((hx, hy))[0] > 11.5   # kein Haus auf der Strasse
        putz = [(0.50, 0.47, 0.40), (0.46, 0.44, 0.40), (0.54, 0.50, 0.42), (0.42, 0.42, 0.42), (0.50, 0.44, 0.36)]; dach = [(0.13, 0.14, 0.17), (0.15, 0.15, 0.18), (0.11, 0.12, 0.15), (0.27, 0.15, 0.12)]
        def fleck(hx, hy, an, r=15.0):                                             # Mittelsicht: jedes Haus als kleiner heller Fleck (statt Lichtern)
            c, s_ = math.cos(an) * r, math.sin(an) * r; z = float(self.hz(hx, hy)[0]) + 3.0
            fl.quads([[(hx - c + s_, hy - s_ - c, z), (hx + c + s_, hy + s_ - c, z), (hx + c - s_, hy + s_ + c, z), (hx - c - s_, hy - s_ + c, z)]], (0.47, 0.45, 0.42))
        for typ, name, lo, la, *_ in orte.values():
            x, y = (float(v) for v in proj(lo, la)); n = ORTSGROESSE[typ]; r = 62.0 * math.sqrt(n)
            if inbox(x, y) or inhole(x, y): continue
            self.doerfer.append((name, x, y, n)); placed = []
            if tree is not None:
                idx = [i for i in tree.query_ball_point((x, y), r) if rp[i, 3] <= 3]; rng.shuffle(idx)
                for i in idx:
                    if len(placed) >= n: break
                    side = rng.choice((-1.0, 1.0)); off = rng.uniform(11.0, 17.0); an = rp[i, 2]; hx, hy = rp[i, 0] - math.sin(an) * off * side, rp[i, 1] + math.cos(an) * off * side
                    if any(math.hypot(hx - q[0], hy - q[1]) < 21.0 for q in placed) or not frei(hx, hy): continue
                    placed.append((hx, hy, an + (math.pi if side < 0 else 0.0)))
            vers = 0
            while len(placed) < n and vers < 400:
                q = rng.normal(0, 1, 2) * r * 0.45; hx, hy = x + q[0], y + q[1]; vers += 1
                if not any(math.hypot(hx - p_[0], hy - p_[1]) < 21.0 for p_ in placed) and frei(hx, hy): placed.append((hx, hy, rng.uniform(0, math.pi)))
            for hx, hy, an in placed:
                fleck(hx, hy, an); _haus(g, hx, hy, float(self.hz(hx, hy)[0]), an, rng.uniform(8.5, 13.0), rng.uniform(7.0, 9.0), rng.uniform(3.6, 6.2), putz[rng.integers(len(putz))], dach[rng.integers(len(dach))], rng.uniform() < 0.3)
        for name, (x, y, z, pop, side) in self.towns.items():                     # Staedte der Liste: nur der Fleck (ausser dort, wo die Szene ein Stadtmodell hat)
            if name == "Pößneck" or inhole(x, y): continue
            for q in rng.normal(0, 1, (int(np.clip(pop * 2.5, 16, 260)), 2)) * 95.0 * math.sqrt(pop): fleck(x + q[0], y + q[1] * 0.8, rng.uniform(0, 3.14), 22.0 if pop > 40 else 17.0)
        self.haeuser = R.mesh(g) if g.p else None; self.flecken = R.mesh(fl) if fl.p else None
        # --- Wald (OSM-Flaechen heute): Raster 20 m ueber dem Korridor Poessneck–Startplatz
        self.wald = self.baeume = self.allee = None; polys, loch = [], []
        for f in ("osm-poessneck.json", "osm-start.json", "wald-korridor.json"):
            p = f"{ROOT}/data/{f}"
            if os.path.exists(p): d = json.load(open(p)); polys += d["wald"]; loch += d["wald_loch"]
        res = 20.0; fx0, fx1, fy0, fy1 = -6000.0, 6000.0, -6000.0, 27600.0; nx, ny = int((fx1 - fx0) / res), int((fy1 - fy0) / res)
        im = Image.new("L", (nx, ny), 0); dr = ImageDraw.Draw(im)
        def PX(gm):
            x, y = proj([p[0] for p in gm], [p[1] for p in gm]); return list(zip((x - fx0) / res, (y - fy0) / res))
        for gm in polys:
            if len(gm) > 2: dr.polygon(PX(gm), fill=255)
        for gm in loch:
            if len(gm) > 2: dr.polygon(PX(gm), fill=0)
        F = gaussian_filter(np.asarray(im, np.float32) / 255.0, 1.2)                # F[j, i]: j = y, i = x
        road = np.ones((ny, nx), bool); i = ((rp[:, 0] - fx0) / res).astype(int); j = ((rp[:, 1] - fy0) / res).astype(int); m = (i >= 0) & (i < nx) & (j >= 0) & (j < ny) & (rp[:, 3] >= 1); road[j[m], i[m]] = False
        D = distance_transform_edt(road) * res                                     # Abstand zur naechsten Strasse (ohne Feldwege)
        road[j[~m & (i >= 0) & (i < nx) & (j >= 0) & (j < ny)], i[~m & (i >= 0) & (i < nx) & (j >= 0) & (j < ny)]] = False; D0 = distance_transform_edt(road) * res   # … mit Feldwegen
        fo = lambda x, y: F[np.clip(((y - fy0) / res).astype(int), 0, ny - 1), np.clip(((x - fx0) / res).astype(int), 0, nx - 1)] * ((x > fx0) & (x < fx1) & (y > fy0) & (y < fy1))
        cov = np.zeros((ny, nx), np.float32)                                       # Wald ist nur in den drei Datenrahmen bekannt: zum Rand weich und unregelmaessig auslaufen lassen (kein Viereck)
        for bx0, bx1, by0, by1 in [KORRIDOR] + [(A[0], A[2], A[1], A[3]) for A in type(w).AREAS.values()]:
            cov[max(int((by0 - fy0) / res), 0):int((by1 - fy0) / res), max(int((bx0 - fx0) / res), 0):int((bx1 - fx0) / res)] = 1.0
        cov = gaussian_filter(cov, 18.0) + 0.9 * gaussian_filter(rng.normal(0, 1, cov.shape).astype(np.float32), 14.0) * 14.0; F = F * np.clip((cov - 0.55) / 0.3, 0, 1)
        self.forest = fo
        # Kronendach als Flaeche (50-m-Raster auf dem gezeichneten Gelaende, 7 m darueber)
        st = 50.0; gx, gy = np.arange(fx0, fx1 + 1, st), np.arange(fy0, fy1 + 1, st); X, Y = np.meshgrid(gx, gy); F0 = F; F = gaussian_filter(F, 2.2); Fg = fo(X.ravel(), Y.ravel()).reshape(X.shape); F = F0; Z = self.hz(X.ravel(), Y.ravel()).reshape(X.shape) + 7.0
        sm = np.clip((Fg - 0.25) / 0.5, 0, 1); sm = sm * sm * (3 - 2 * sm)
        dg = D0[np.clip(((Y - fy0) / res).astype(int), 0, ny - 1), np.clip(((X - fx0) / res).astype(int), 0, nx - 1)]; dn = D[np.clip(((Y - fy0) / res).astype(int), 0, ny - 1), np.clip(((X - fx0) / res).astype(int), 0, nx - 1)]; Z = Z - 7.0 + 0.15 + 6.8 * sm * np.clip((dn - 75.0) / 55.0, 0, 1) * np.clip((dg - 25.0) / 50.0, 0, 1)   # an Strassen liegt das Kronendach am Boden (Schneise)
        nz = gaussian_filter(rng.normal(0, 1, X.shape), 1.0); fld = np.array([0.24, 0.33, 0.30])[None, None] * (0.86 + 0.28 * np.clip((Z[..., None] - 350) / 450, 0, 1))
        Cc = fld * (1 - sm[..., None]) + np.array([0.050, 0.105, 0.092])[None, None] * (1 + 0.22 * nz[..., None]) * sm[..., None]; Pg = np.stack([X, Y, Z], -1)
        q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
        QP, QC = q(Pg), q(Cc); QF = q(Fg[..., None])[:, :, 0]; c = QP.mean(1); keep = (QF.max(1) > 0.27) & ~inhole(c[:, 0], c[:, 1])
        if keep.any():
            QP, QC = QP[keep], QC[keep]; T = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0); gg = Geo(); TP = T(QP)
            gg.tris(TP, T(QC), 0.0, np.broadcast_to(np.array([0, 0, 1.0], np.float32), TP.shape)); self.wald = R.mesh(gg)
        # Baeume: Nadelwald beiderseits der Strassen (bis 240 m), Baumreihen an Landstrassen im Offenen (schematisch)
        sp = 27.0; xs, ys = np.arange(fx0, fx1, sp), np.arange(fy0, fy1, sp); X, Y = np.meshgrid(xs, ys); X = (X + rng.uniform(-0.45, 0.45, X.shape) * sp).ravel(); Y = (Y + rng.uniform(-0.45, 0.45, Y.shape) * sp).ravel()
        dd = D[np.clip(((Y - fy0) / res).astype(int), 0, ny - 1), np.clip(((X - fx0) / res).astype(int), 0, nx - 1)]
        m = (fo(X, Y) > 0.5) & (dd > 9.0) & (dd < 240.0) & ~inhole(X, Y) & (rng.uniform(0, 1, len(X)) < np.clip(1.25 - dd / 260.0, 0.25, 1.0))
        x, y = X[m], Y[m]; nb = len(x)
        if len(x):
            s = rng.uniform(13, 21, len(x)); tint = rng.uniform(0.75, 1.25, (len(x), 1)) * np.stack([rng.uniform(0.9, 1.1, len(x)), np.ones(len(x)), rng.uniform(0.9, 1.15, len(x))], 1)
            tg = Geo(); col = (0.085, 0.17, 0.145); tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False); tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 6, col, smooth=False)
            tg.revolve([(0.17, 0.5), (0.0, 1.0)], 6, tuple(c * 1.12 for c in col), smooth=False)
            self._inst["baeume"] = np.concatenate([x[:, None], y[:, None], self.hz(x, y)[:, None], s[:, None], tint], 1).astype(np.float32); self.baeume = R.mesh(tg, self._inst["baeume"])
        A = []; m = (rp[:, 3] >= 2) & (rp[:, 3] <= 4) & (rp[:, 0] > fx0) & (rp[:, 0] < fx1) & (rp[:, 1] > fy0) & (rp[:, 1] < fy1); Q = rp[m]
        if len(Q):
            ph = np.sin(Q[:, 0] * 0.0021 + 1.3) * np.sin(Q[:, 1] * 0.0017) + 0.35 * np.sin(Q[:, 0] * 0.011 + Q[:, 1] * 0.007)     # nur streckenweise Baumreihen
            dorf = cKDTree(np.array([(d_[1], d_[2]) for d_ in self.doerfer])) if self.doerfer else None
            ok = (ph > -0.05) & (fo(Q[:, 0], Q[:, 1]) < 0.3) & ~inhole(Q[:, 0], Q[:, 1])
            if dorf is not None: ok &= dorf.query(Q[:, :2])[0] > 260.0
            for k_, (x, y, an, kc) in enumerate(Q[ok]):
                if inbox(x, y): continue
                side = 1.0 if k_ % 2 else -1.0; off = 7.0 + 1.2 * kc; A.append((x - math.sin(an) * off * side + rng.uniform(-1.5, 1.5), y + math.cos(an) * off * side + rng.uniform(-1.5, 1.5)))
        if A:
            A = np.array(A); s = rng.uniform(8.5, 12.5, len(A)); tint = rng.uniform(0.8, 1.2, (len(A), 1)) * np.ones((1, 3))
            tg = Geo(); tg.revolve([(0.035, 0.0), (0.03, 0.45)], 5, (0.17, 0.14, 0.11), smooth=False); tg.sphere((0, 0, 0.68), 0.36, (0.10, 0.19, 0.13), 0.0, 7, 5)
            self._inst["allee"] = np.concatenate([A, self.hz(A[:, 0], A[:, 1])[:, None], s[:, None], tint], 1).astype(np.float32); self.allee = R.mesh(tg, self._inst["allee"])
        # Waldrand als Baumwand: dichte Reihe dicht an der Strasse (zusaetzlich zu den lockeren Baeumen dahinter)
        self.rand = None; sp = 11.0; xs, ys = np.arange(fx0, fx1, sp), np.arange(fy0, fy1, sp); X, Y = np.meshgrid(xs, ys); X = (X + rng.uniform(-0.4, 0.4, X.shape) * sp).ravel(); Y = (Y + rng.uniform(-0.4, 0.4, Y.shape) * sp).ravel()
        dd = D[np.clip(((Y - fy0) / res).astype(int), 0, ny - 1), np.clip(((X - fx0) / res).astype(int), 0, nx - 1)]; m = (dd > 8.0) & (dd < 42.0); X, Y, dd = X[m], Y[m], dd[m]
        m = (fo(X, Y) > 0.5) & ~inhole(X, Y) & (fein.query(np.stack([X, Y], 1))[0] > 7.5 if fein is not None else True); X, Y = X[m], Y[m]
        if len(X) > 26000: i = rng.choice(len(X), 26000, replace=False); X, Y = X[i], Y[i]
        if len(X):
            s = rng.uniform(12, 19, len(X)); tint = rng.uniform(0.7, 1.2, (len(X), 1)) * np.stack([rng.uniform(0.9, 1.1, len(X)), np.ones(len(X)), rng.uniform(0.9, 1.15, len(X))], 1)
            tg = Geo(); col = (0.085, 0.17, 0.145); tg.revolve([(0.03, 0.0), (0.03, 0.2)], 4, (0.16, 0.13, 0.11), smooth=False); tg.revolve([(0.25, 0.16), (0.0, 1.0)], 6, col, smooth=False)
            self._inst["rand"] = np.concatenate([X[:, None], Y[:, None], self.hz(X, Y)[:, None], s[:, None], tint], 1).astype(np.float32); self.rand = R.mesh(tg, self._inst["rand"])
        # Felder (zwei Toene in Streifen), Leitpfosten, Zaunpfaehle, Strommasten – nur Nahsicht, schematisch
        self.felder = self.pfosten = self.masten = None; Q = rp[(rp[:, 3] >= 1) & (rp[:, 3] <= 4) & (rp[:, 0] > fx0 + 400) & (rp[:, 0] < fx1 - 400) & (rp[:, 1] > fy0 + 400) & (rp[:, 1] < fy1 - 400)]
        gf = Geo(); occ = np.zeros((ny, nx), bool); PF = []; MA = []; up = np.array([0, 0, 1.0], np.float32); dq = dorf.query(Q[:, :2])[0] if (dorf is not None and len(Q)) else np.full(len(Q), 1e9)
        toene = [((0.265, 0.345, 0.285), (0.215, 0.300, 0.265)), ((0.285, 0.320, 0.235), (0.245, 0.285, 0.215)), ((0.225, 0.330, 0.270), (0.200, 0.290, 0.250)), ((0.250, 0.300, 0.250), (0.225, 0.275, 0.235))]
        for k_ in range(0, len(Q), 4):                                              # alle rund 160 m ein Versuch je Strassenseite (belegte Flaechen entfallen)
            x, y, an, kc = Q[k_]; wm = KLASSEN[int(kc)][2]
            if dq[k_] < 230.0 or inbox(x, y) or inhole(x, y): continue
            for side in (-1.0, 1.0):
                t = np.array([math.cos(an), math.sin(an)]); n = np.array([-math.sin(an), math.cos(an)]) * side; L = rng.uniform(110, 240); Dp = rng.uniform(90, 210); o0 = wm / 2 + rng.uniform(5.0, 9.0)
                ns, nd = max(int(L / 14.0), 4), max(int(Dp / 45.0), 2); u = np.linspace(-L / 2, L / 2, ns + 1) * side; v = np.linspace(o0, o0 + Dp, nd + 1); U_, V_ = np.meshgrid(u, v)
                PX, PY = x + t[0] * U_ + n[0] * V_, y + t[1] * U_ + n[1] * V_; ii, jj = ((PX - fx0) / res).astype(int), ((PY - fy0) / res).astype(int)
                if ii.min() < 0 or jj.min() < 0 or ii.max() >= nx or jj.max() >= ny or occ[jj, ii].any() or fo(PX.ravel(), PY.ravel()).max() > 0.25 or fein.query(np.stack([PX.ravel(), PY.ravel()], 1))[0].min() < 4.5: continue
                i0, i1, j0, j1 = ii.min(), ii.max(), jj.min(), jj.max(); occ[jj, ii] = True; occ[((PY + PY.mean()) / 2 - fy0).astype(int) // int(res), ((PX + PX.mean()) / 2 - fx0).astype(int) // int(res)] = True     # grob belegt: keine zwei Felder uebereinander
                PZ = self.hz(PX.ravel(), PY.ravel()).reshape(PX.shape) + 0.30; P3 = np.stack([PX, PY, PZ], -1); Qd = np.stack([P3[:-1, :-1], P3[:-1, 1:], P3[1:, 1:], P3[1:, :-1]], 2).reshape(-1, 4, 3)
                ta_, tb_ = toene[rng.integers(len(toene))]; cc = np.tile(np.where((np.arange(ns) % 2 == 0)[:, None], np.array(ta_), np.array(tb_)), (nd, 1)) * rng.uniform(0.92, 1.06)
                TT = np.concatenate([Qd[:, [0, 1, 2]], Qd[:, [0, 2, 3]]], 0); gf.tris(TT, np.concatenate([cc, cc], 0), 0.0, np.broadcast_to(up, TT.shape))
                if rng.uniform() < 0.45:                                           # Zaunpfaehle an der Strassenseite des Feldes
                    for uu in np.arange(-L / 2, L / 2, 7.0): PF.append((x + t[0] * uu + n[0] * (o0 - 1.0), y + t[1] * uu + n[1] * (o0 - 1.0), 1.15, 0.30, 0.25, 0.20))
        for k_ in range(len(Q)):                                                    # Leitpfosten alle 40 m (Stuetzpunkte der Strassen), Masten streckenweise alle 80 m
            x, y, an, kc = Q[k_]
            if inbox(x, y) or inhole(x, y) or kc < 2: continue
            wm = KLASSEN[int(kc)][2]; nxy = (-math.sin(an), math.cos(an))
            if dq[k_] > 120.0:
                for side in (-1.0, 1.0): PF.append((x + nxy[0] * side * (wm / 2 + 1.1), y + nxy[1] * side * (wm / 2 + 1.1), 1.0, 0.80, 0.80, 0.76))
            if k_ % 2 == 0 and math.sin(x * 0.0013 + 0.7) * math.sin(y * 0.0011 + 2.1) > 0.25 and fo(np.array([x]), np.array([y]))[0] < 0.3:
                MA.append((x + nxy[0] * (wm / 2 + 9.0), y + nxy[1] * (wm / 2 + 9.0)))
        if gf.p: self.felder = R.mesh(gf)
        if PF:
            PF = np.array(PF); tg = Geo(); tg.box((-0.06, -0.06, 0.0), (0.06, 0.06, 1.0), (1.0, 1.0, 1.0))
            self.pfosten = R.mesh(tg, np.concatenate([PF[:, :2], self.hz(PF[:, 0], PF[:, 1])[:, None] + 0.3, PF[:, 2:3], PF[:, 3:6]], 1).astype(np.float32))
        if MA:
            MA = np.array(MA); tg = Geo(); c = (0.20, 0.16, 0.12); tg.revolve([(0.016, 0.0), (0.011, 1.0)], 5, c, smooth=False); tg.box((-0.13, -0.008, 0.90), (0.13, 0.008, 0.915), c); tg.box((-0.008, -0.13, 0.90), (0.008, 0.13, 0.915), c)
            self._inst["masten"] = np.concatenate([MA, self.hz(MA[:, 0], MA[:, 1])[:, None], np.full((len(MA), 1), 8.5), np.ones((len(MA), 3))], 1).astype(np.float32); self.masten = R.mesh(tg, self._inst["masten"])
        print("umland: Felder %d Dreiecke, Pfosten %d, Masten %d, Waldrand %d" % (sum(len(q) for q in gf.p) // 3, len(PF), len(MA), len(X)), flush=True)
        self.detail = True
        print("umland: Doerfer %d, Baeume %d + %d" % (len(self.doerfer), nb, len(A)), flush=True)

    def lichten(self, cams, radius=12.0, kopf=3.0, ueber=0.0):
        """Feste Sichtschneise statt R.hide (Rueckmeldung 7: kein Baum darf schrumpfen, verschwinden oder im Boden versinken):
        Baeume, Baumreihen, Waldrand und Masten, die einer der Kameras die Sicht auf ihr Ziel naehmen, werden EINMAL entfernt.
        cams = Liste von Cam, z. B. welt.sichtachsen(lambda t: fahrt.cam(t, dist=40, el=14, seite=28), t0, t1) – oder kurz
        fahrt.sichtfrei(dist=40, el=14, seite=28). Im __init__ der Szene aufrufen; beim Zeichnen bleibt R.hide = 0."""
        import welt; n = 0
        for key in ("baeume", "allee", "rand", "masten"):
            inst = self._inst.get(key)
            if inst is None or not len(inst): continue
            keep = welt.freihalten(inst, cams, radius, kopf, ueber)
            if keep.all(): continue
            n += int((~keep).sum()); self._inst[key] = inst[keep]; setattr(self, key, self.R.instances(getattr(self, key), self._inst[key]))
        print("umland: Sichtschneise, %d Baeume/Masten entfernt" % n, flush=True); return n

    # ------------------------------------------------------------------ zeichnen
    def ground(self, a=1.0):
        self.R.draw(self.t_wide, alpha=a); self.R.draw(self.t_mid, alpha=a)

    def strassen(self, cam, a=1.0):
        """Strassen allein (falls eine Szene danach eigene Haeuser zeichnet; dann draw(..., roads=0)). Klassen verschieden breit und hell;
        deckend gezeichnet (keine Perlen an den Knicken); schmale Klassen blenden mit der Entfernung aus, statt zu flimmern."""
        R = self.R; d = max(cam.dist, 1.0); ld = math.log10(d); P = getattr(cam, "P", None); fs = float(P[1, 1]) if P is not None else 2.904; mpx = fs * 540.0 / d   # px je Meter am Ziel
        if a <= 0: return
        em = mix(0.95, 0.72, ramp(ld, 4.3, 4.8))                                   # in der Ferne alle Strassen gleich zurueckhaltend
        if self.fern is not None: R.line(self.fern, KLASSEN[4][4], 2.0, a * ramp(ld, 3.9, 4.3) * (1 - ramp(ld, 5.2, 5.5)), em, depth=False)
        mk = a * (1 - ramp(d, 380.0, 750.0))
        nah = 1 - ramp(ld, 3.85, 4.1); dep = ld < 3.85                              # Nahsicht: Baender auf dem Gelaende; fern: Linien mit Mindestbreite
        if nah > 0:
            for k, wm in (("f", 3.0), ("e", 4.5), ("ad", 7.0)):
                al = a * nah * (ramp(wm * mpx, 0.6, 1.7) if k != "ad" else 1.0)
                if self.band[k] is not None and al > 0.003: R.draw(self.band[k], alpha=min(al, 1.0), lit=0.55, emis=0.0, tint=(0.085, 0.095, 0.125, getattr(self, "asphalt", 0.55) * (1 - ramp(d, 200.0, 700.0))))
        if mk > 0.003 and self.band["m"] is not None: R.draw(self.band["m"], alpha=min(mk, 1.0), lit=0.55, emis=0.0)
        for k, typen, wm, minpx, col, aus in KLASSEN:
            ln = self.kl[k]
            if ln is None or minpx <= 0: continue
            al = a * (1 - ramp(ld, *aus)) * (1 - 0.999 * ramp(wm * mpx, minpx * 1.3, minpx * 2.6))   # wo das Band breiter ist als die Linie, uebernimmt das Band
            if al <= 0.003: continue
            cc = tuple(mix(c_, f_, ramp(ld, 4.3, 4.8)) for c_, f_ in zip(col, KLASSEN[4][4])); mp = mix(minpx, min(minpx, 2.0), ramp(ld, 4.5, 5.0))
            R.line(ln, cc, mp, al, em, depth=dep)

    def draw(self, cam, a=1.0, ta=0.0, tint=0.13, roads=1.0, lights=0.0, border=1.0, outline=1.0, orte=1.0, natur=1.0):
        """Nach dem Gelaende aufrufen. tint = Ost/West-Toenung in der Fernsicht (ab rund 25 km Abstand).
        lights: Vorgabe 0 = KEINE Staedtelichter; 1.0 = je Stadt ein ruhiger kleiner Punkt. border: eine Linie (genau + grob, buendig).
        orte = Doerfer (nah Hausgruppen, mittel Siedlungsflecken), natur = Wald und Baeume im Korridor Poessneck–Startplatz.
        cam braucht nur .dist (Ersatzkamera f_gemein.fern() geht weiter)."""
        R = self.R; d = cam.dist; ld = math.log10(max(d, 1.0))
        far = ramp(ld, 4.5, 5.0); full = ramp(ld, 5.15, 5.6); hd = R.hide
        if self.detail and natur > 0 and self.wald is not None:
            wa = a * natur * (1 - ramp(ld, 4.2, 4.55))
            if wa > 0.003: R.draw(self.wald, alpha=min(wa, 1.0))
        if tint > 0 and far > 0:
            R.ctx.disable(moderngl.DEPTH_TEST)
            for k, c in (("rest", (0.02, 0.03, 0.05)), ("west", (0.08, 0.22, 0.40)), ("ost", (0.52, 0.17, 0.13)), ("berlin", (0.30, 0.30, 0.36))):
                R.draw(self.c[k], lit=0, tint=(*c, 1), zs=1, alpha=min(a * far * ((0.55 if k == "rest" else tint) * (1 - full) + full), 0.9999), depth_write=False)
            R.ctx.enable(moderngl.DEPTH_TEST)
        hs = 1 - ramp(ld, 3.78, 4.05)                                           # Haeuser/Baeume nur bis rund 10 km
        nf = 1 - ramp(d, 1600.0, 3200.0); np_ = 1 - ramp(d, 500.0, 1100.0)        # Felder bis rund 2,5 km, Pfosten/Masten bis rund 800 m
        if self.detail and natur > 0 and nf > 0 and self.felder is not None: R.draw(self.felder, alpha=min(a * natur * nf, 1.0))
        if self.detail and orte > 0 and self.flecken is not None:
            fa = a * orte * 0.5 * (1 - hs) * (1 - ramp(ld, 4.85, 5.1))
            if fa > 0.003:
                R.ctx.disable(moderngl.DEPTH_TEST); R.draw(self.flecken, lit=0.6, alpha=min(fa, 0.99), depth_write=False); R.ctx.enable(moderngl.DEPTH_TEST)
        if roads > 0: self.strassen(cam, a * roads)
        if self.detail and hs > 0:
            if orte > 0:
                for m in (self.haeuser, self.stadt):
                    if m is not None: R.draw(m, alpha=min(a * orte * hs, 1.0))
            if natur > 0:
                for m in (self.baeume, self.allee):
                    if m is not None: R.draw(m, alpha=min(a * natur * hs, 1.0))
                wr = 1 - ramp(d, 1500.0, 3000.0)
                if self.rand is not None and wr > 0: R.draw(self.rand, alpha=min(a * natur * wr, 1.0))
                if np_ > 0:
                    for m in (self.pfosten, self.masten):
                        if m is not None: R.draw(m, alpha=min(a * natur * np_, 1.0))
        if outline > 0 and far > 0: R.line(self.outline, (0.62, 0.70, 0.82), 1.6, 0.5 * a * far * outline, 0.6, depth=False)
        if border > 0:
            pu = 0.93 + 0.07 * math.sin(ta * 2.0); R.line(next(g for lim, g in self._glod if ld < lim), RED, 3.2, a * border, 2.2 * pu, depth="vorn", vor=0.5)
        if lights > 0:
            lo = ramp(ld, 3.75, 4.15) * (1 - 0.5 * ramp(ld, 5.2, 5.6))            # nah: die Stadt selbst ist als Modell da
            if lo > 0:
                P = self.lp1[self.lp1[:, 4] >= (0 if d < 90e3 else 15 if d < 250e3 else 60)]; s = float(np.clip(d * 0.0021, 8.0, 2400.0))
                I = np.concatenate([P[:, :3], P[:, 3:4] * s, np.tile(WARM, (len(P), 1))], 1).astype(np.float32)
                R.hide = 0.0; R.draw(R.instances(self.lmesh, I), emis=0.85 * min(lights, 1.0), lit=0, alpha=min(a * lo * min(lights, 1.0), 0.999), depth_write=False); R.hide = hd

    def labels(self, o, cam, a=1.0, only=None, skip=(), size=22, big=(), nah=False, zs=1.0):
        """Stadtnamen. Vorgabe: nur Berlin, Leipzig, Dresden (ORIENT) und die in big= genannten (Bernstein, groesser).
        only=(…): genau diese (plus big). nah=True: Nachbarorte nach Abstand der Kamera wie frueher (nah alle, fern nur grosse).
        zs = Ueberhoehung des Reliefs der Szene (R.begin(cam, zs=…)), damit die Namen am Ort sitzen."""
        d = cam.dist; lim = 0 if d < 45e3 else 9 if d < 110e3 else 50 if d < 300e3 else 250
        for name, (x, y, z, pop, side) in self.towns.items():
            hot = name in big
            if name in skip: continue
            if not hot:
                if only is not None:
                    if name not in only: continue
                elif nah:
                    if pop < lim: continue
                elif name not in ORIENT: continue
            q = cam.px((x, y, z * zs))
            if not q or not (60 < q[0] < W - 60 and 70 < q[1] < H - 60): continue
            o.text((q[0], q[1] - (30 if hot else 24)), name.upper(), "Inter-Bold.otf", size + (8 if hot else 0), AMBER if hot else (TEXT if side != "W" else (170, 200, 235)), a * (1.0 if hot else 0.8), "m", 2.0)

    # ------------------------------------------------------------------ Fahrten
    def _build(self):
        from scipy.sparse import coo_matrix
        idx = {}; pts = []; I, J, Wt = [], [], []
        def nid(p):
            k = (round(p[0], 5), round(p[1], 5))
            if k not in idx: idx[k] = len(pts); pts.append(p)
            return idx[k]
        for typ, g in self._seg:
            x, y = proj([q[0] for q in g], [q[1] for q in g]); ids = [nid(q) for q in g]
            for i in range(len(g) - 1):
                if ids[i] == ids[i + 1]: continue
                t = math.hypot(x[i + 1] - x[i], y[i + 1] - y[i]) / SPEED[typ]; I += [ids[i], ids[i + 1]]; J += [ids[i + 1], ids[i]]; Wt += [t, t]
        n = len(pts); self._graph = coo_matrix((Wt, (I, J)), shape=(n, n)).tocsr()
        x, y = proj([p[0] for p in pts], [p[1] for p in pts]); self._nodes = np.stack([x, y], 1)

    def route(self, a, b, lift=1.2, step=12.0):
        """Weg von a=(x, y) nach b ueber das Strassennetz -> Punkte (n, 3) mit gleichmaessigem Abstand, geglaettet."""
        from scipy.sparse.csgraph import dijkstra
        from scipy.ndimage import gaussian_filter1d
        if self._graph is None: self._build()
        from scipy.sparse.csgraph import connected_components
        if not hasattr(self, "_main"):
            n, lab = connected_components(self._graph, directed=False); self._main = lab == np.bincount(lab).argmax()
        near = lambda p: int(np.argmin(np.where(self._main, np.hypot(self._nodes[:, 0] - p[0], self._nodes[:, 1] - p[1]), 1e18)))
        ia, ib = near(a), near(b)
        dist, pred = dijkstra(self._graph, indices=ia, return_predecessors=True)
        path = [ib]
        while path[-1] != ia: path.append(int(pred[path[-1]]))
        P = self._nodes[path[::-1]]; s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))])
        u = np.arange(0, s[-1], step); x = gaussian_filter1d(np.interp(u, s, P[:, 0]), 2.0, mode="nearest"); y = gaussian_filter1d(np.interp(u, s, P[:, 1]), 2.0, mode="nearest")
        return np.stack([x, y, self.w.height(x, y) + lift], 1).astype(np.float32)

def along(L, s):
    """Punkt und Fahrtrichtung (Winkel um z) nach s Metern auf dem Weg L (Abstand der Punkte beliebig)."""
    L = np.asarray(L, np.float64); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(L[:, :2], axis=0), axis=1))]); s = float(np.clip(s, 0, d[-1] - 1e-3))
    i = int(np.searchsorted(d, s, side="right") - 1); i = min(i, len(L) - 2); f = (s - d[i]) / max(d[i + 1] - d[i], 1e-6)
    p = L[i] + (L[i + 1] - L[i]) * f; j0, j1 = max(i - 2, 0), min(i + 3, len(L) - 1)
    return p, math.atan2(L[j1, 1] - L[j0, 1], L[j1, 0] - L[j0, 0])

def length(L):
    return float(np.linalg.norm(np.diff(np.asarray(L)[:, :2], axis=0), axis=1).sum())

def place(x, y, z, ang, s=1.0):
    """Modellmatrix: um z drehen, verschieben (fuer Auto, Haenger, Figuren)."""
    c, s_ = math.cos(ang) * s, math.sin(ang) * s; M = np.eye(4); M[0, 0], M[0, 1], M[1, 0], M[1, 1], M[2, 2] = c, -s_, s_, c, s; M[:3, 3] = (x, y, z); return M

# ---------------------------------------------------------------------------------------------------------------------------
HELL = (1.0, 0.86, 0.62)                                # gefahrene Strecke
MATT = (0.45, 0.41, 0.33)                               # Strecke, die noch vor dem Wagen liegt

class Fahrt:
    """Eine Fahrt ueber das Strassennetz (Regel F): Der Wagen sitzt auf der Strasse, zeigt in Fahrtrichtung (geglaettet), ist beim
    Einblenden schon ein Stueck gefahren (vor), faehrt weich an und bremst weich; die gefahrene Strecke ist eine ruhige helle Linie,
    der Rest gedimmt. Nah: Automodell mit Scheinwerferkegeln; fern (ab rund 5 km Kameraabstand): heller Punkt mit kurzem Lichtkegel,
    der dem Strassenverlauf folgt. Die Kamera faehrt ruhig mit (cam) oder zeigt die ganze Strecke (cam_fern).

    Beispiel (in __init__ der Szene, U = Umland(R, w, …)):
        self.fahrt = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_DRIVE, t1=C_SITE, vor=0.25)            # Karte: ganze Strecke im Zeitraffer
        self.nah = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_NAH, t1=C_NAH + 6, vor=0.55, kmh=70)     # Nahsicht: echtes Tempo
    je Bild (nach R.begin, Gelaende, U.draw):
        cam = self.fahrt.cam_fern(ta)        bzw.  cam = self.nah.cam(ta, dist=70, el=18, seite=30)
        R.begin(cam); U.ground(); U.draw(cam, ta=ta); self.fahrt.draw(cam, ta, a=einblenden)
        p, ang = self.fahrt.pos(ta)          # fuer eigene Zutaten (Schild, Bild der Insassen, Lichtpunkt R.lights)
    Hinweise: vor = Anteil der Strecke, der beim Einsetzen (t0) schon gefahren ist; bis = Anteil am Ende (1 = Ankunft, bremst weich).
    kmh statt bis: echte Geschwindigkeit (Nahsicht) – der Wagen faehrt dann von vor aus (t1 - t0) Sekunden lang mit kmh.
    Rueckfahrt: Fahrt(U, b, a, …). Eigenes Modell: mesh=R.mesh(orte.gespann(haenger=False)). Baeume zwischen Kamera und Wagen:
    NICHT mehr R.hide (Baeume schrumpften im Bild) – einmal im __init__ self.nah.sichtfrei(dist=…, el=…, seite=…) mit denselben
    Werten wie spaeter cam(…) aufrufen: die Baeume in der Sichtachse der mitfahrenden Kamera fehlen dann von Anfang an."""
    def __init__(self, um, a, b, t0, t1, vor=0.25, bis=1.0, kmh=None, mesh=None, haenger=True, people=2, L=None, anfahren=None, bremsen=None):
        self.um = um; R = um.R; self.t0, self.t1 = float(t0), float(t1); self.haenger = bool(haenger)
        L = np.asarray(um.route(a[:2], b[:2]) if L is None else L, np.float64); x, y = L[:, 0], L[:, 1]
        self.P = np.stack([x, y, um.hz(x, y)], 1); self.d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))]); self.len = float(self.d[-1])
        self.spur_m = np.zeros(len(x))                                              # Versatz auf die rechte Fahrspur (Viertel der Strassenbreite; einspurige Wege: Mitte)
        if len(um._rp):
            from scipy.spatial import cKDTree
            from scipy.ndimage import gaussian_filter1d
            kc = um._rp[cKDTree(um._rp[:, :2]).query(np.stack([x, y], 1))[1], 3].astype(int); wd = np.array([KLASSEN[k][2] for k in kc]); self.spur_m = gaussian_filter1d(np.where(wd >= 5.0, wd / 4.0, 0.0), 4.0)
        self.s0 = float(vor) * self.len; self.s1 = min(self.len, self.s0 + kmh / 3.6 * (self.t1 - self.t0)) if kmh else float(bis) * self.len
        self.e_in = (0.18 if vor <= 0 else 0.0) if anfahren is None else anfahren; self.e_out = (0.18 if (self.s1 >= self.len - 1.0) else 0.0) if bremsen is None else bremsen
        self.kmh = (self.s1 - self.s0) / max(self.t1 - self.t0, 1e-6) * 3.6                       # mittleres Tempo im Bild (Karte: Zeitraffer)
        # Spur: ausgeduennt (wenige Knicke), mit Bogenlaenge zum Abschneiden
        n = max(2, int(self.len / 48.0)); u = np.linspace(0, self.len, n + 1); T = np.stack([np.interp(u, self.d, self.P[:, k]) for k in range(3)], 1); T[:, 2] += 3.0
        self._ts = u; self._t3 = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(T, axis=0), axis=1))]); self.spur = R.lines(T)
        if mesh is None:
            import orte; mesh = R.mesh(orte.gespann(haenger=haenger, people=people))
        import innen
        self.mesh = mesh; self.kegel = R.mesh(innen.beams())
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.93, 0.74), 1.0, 12, 8); self.punkt = R.mesh(g)
        g = Geo(); g.tris([[(0.4, 0, 0), (7.0, -1.7, 0), (7.0, 1.7, 0)]], (1.0, 0.86, 0.58), 1.0); g.tris([[(0.4, 0, 0), (4.0, -0.7, 0), (4.0, 0.7, 0)]], (1.0, 0.86, 0.58), 1.0); self.kegel_f = R.mesh(g)

    def s(self, ta):
        """Gefahrene Meter zur Zeit ta (vor t0 rollt der Wagen schon heran, nach t1 steht er bzw. faehrt gleichmaessig weiter)."""
        ei, eo = self.e_in, self.e_out; tot = 1 - ei / 2 - eo / 2; u = (ta - self.t0) / max(self.t1 - self.t0, 1e-6)
        if u <= 0: f = u / tot if ei <= 0 else 0.0
        elif u >= 1: f = 1.0 + ((u - 1) / tot if eo <= 0 else 0.0)
        elif u < ei: f = u * u / (2 * ei) / tot
        elif u > 1 - eo: f = (tot - (1 - u) ** 2 / (2 * eo)) / tot
        else: f = (u - ei / 2) / tot
        return float(np.clip(self.s0 + (self.s1 - self.s0) * f, 0.0, self.len))

    def at(self, s):
        s = float(np.clip(s, 0.0, self.len)); return np.array([np.interp(s, self.d, self.P[:, k]) for k in range(3)])

    def richtung(self, s, glatt=14.0):
        """Fahrtrichtung (Winkel um z) als Sehne ueber ±glatt Meter – folgt der Strasse, ohne zu zittern."""
        a, b = self.at(max(s - glatt, 0.0)), self.at(min(s + glatt, self.len))
        if s - glatt < 0: b = self.at(min(2 * glatt, self.len))
        if s + glatt > self.len: a = self.at(max(self.len - 2 * glatt, 0.0))
        return math.atan2(b[1] - a[1], b[0] - a[0])

    def pos(self, ta, glatt=14.0):
        """-> (Punkt auf dem gezeichneten Gelaende (x, y, z), Fahrtrichtung)."""
        s = self.s(ta); return self.at(s), self.richtung(s, glatt)

    def cam(self, ta, dist=70.0, el=18.0, seite=30.0, fov=38.0, hoehe=1.2):
        """Ruhig mitfahrende Kamera: schaut dem Wagen schraeg von hinten nach (seite = Grad seitlich versetzt, 180 = von vorn).
        Ziel und Blickrichtung sind ueber die Strecke geglaettet, sodass Kurven die Kamera nicht herumreissen."""
        s = self.s(ta); g = max(40.0, dist * 0.45); p = (self.at(s - g) + 2 * self.at(s) + self.at(s + g)) / 4.0
        w = max(350.0, dist * 3.0); a, b = self.at(s - w), self.at(s + w); v = (b - a)[:2]; v /= max(np.linalg.norm(v), 1e-6)
        o = (self.P[-1] - self.P[0])[:2]; o /= max(np.linalg.norm(o), 1e-6); v = v * 0.65 + o * 0.35
        az = 90.0 - math.degrees(math.atan2(v[1], v[0])) + seite; zs, z0 = getattr(self.um.R, "zs", 1.0), getattr(self.um.R, "z0", 0.0)
        return Cam((p[0], p[1], z0 + (p[2] - z0) * zs + hoehe), dist, az, el, fov)

    def sichtfrei(self, radius=12.0, vor=1.0, nach=1.0, dt=0.1, camfn=None, **kw):
        """Sichtschneise fuer die mitfahrende Kamera dieser Fahrt (statt R.hide): kw wie bei cam(…) (dist, el, seite, fov, hoehe)
        oder camfn(ta) -> Cam fuer eine eigene Kamera. vor/nach = Sekunden vor t0 / nach t1 (Ueberblendungen)."""
        import welt; f = camfn or (lambda t: self.cam(t, **kw))
        return self.um.lichten(welt.sichtachsen(f, self.t0 - vor, self.t1 + nach, dt), radius)

    def cam_fern(self, ta, el=52.0, az=0.0, rand=1.0, mit=0.25, fov=38.0):
        """Uebersicht: ganze Strecke im Bild, die Kamera wandert nur leicht mit dem Wagen mit (mit = Anteil)."""
        lo, hi = self.P[:, :2].min(0), self.P[:, :2].max(0); c = (lo + hi) / 2; p = self.at(self.s(ta)); t = c * (1 - mit) + p[:2] * mit
        ext = max(hi[0] - lo[0], (hi[1] - lo[1]) * 1.25, 2000.0); return Cam((t[0], t[1], float(self.P[:, 2].mean())), ext * 2.15 * rand, az + 6.0 * (self.s(ta) / self.len - 0.5), el, fov)

    def draw(self, cam, ta, a=1.0, spur=1.0, fern=None, rest=1.0, gross=1.0):
        """Spur (gefahren hell, Rest gedimmt) und Wagen zeichnen. fern=None: nach Kameraabstand (Modell bis rund 5 km, dann Punkt mit
        Lichtkegel); True/False erzwingt die Darstellung. gross = Zusatzfaktor fuer das Modell in der Mittelsicht. rest=0: Strecke voraus nicht zeigen."""
        R = self.um.R; d = max(cam.dist, 1.0); s = self.s(ta); zs, z0 = getattr(R, "zs", 1.0), getattr(R, "z0", 0.0)
        if a <= 0.003: return
        fr = float(np.interp(s, self._ts, self._t3)) / self.spur[2]; sa = a * spur * ramp(d, 130.0, 520.0)
        if sa > 0.003:
            if rest > 0: R.line(self.spur, MATT, 2.4, sa * rest, 1.0, frm=fr, depth=False)
            R.line(self.spur, HELL, 3.4, sa, 1.25, to=fr, depth=False)
        f = ramp(math.log10(d), 3.6, 3.85) if fern is None else float(bool(fern)); hd = R.hide; R.hide = 0.0
        if f < 1:
            k = float(np.clip(d / 150.0, 1.0, 46.0)) * gross * (1 - f); p = self.at(s); ang = self.richtung(s, 14.0 * max(k, 1.0))
            sv = float(np.interp(s, self.d, self.spur_m)) * (1 - ramp(k, 1.3, 3.0)); p = p + np.array([math.sin(ang), -math.cos(ang), 0.0]) * sv     # rechts fahren (nur solange das Modell massstaeblich ist)
            # Raeder sitzen auf dem Strassenband (Band liegt bis 0,95 m ueber dem Gelaendenetz), weicher Bodenschatten, leichtes Federn
            zb = float(np.asarray(self.um.hz(np.array([p[0]]), np.array([p[1]]))).ravel()[0]) + 0.97
            fed = 0.012 * k * (math.sin(7.3 * ta) + 0.5 * math.sin(13.1 * ta + 1.0)) * min(1.0, abs(self.s(ta + 0.2) - self.s(ta - 0.2)) / 1.5)
            import innen as _I; ca, sa_ = math.cos(ang), math.sin(ang)
            _I.schatten(R, cam, [(p[0], p[1], zb, 3.0 * k, 1.55 * k, ang)] + ([(p[0] - 4.05 * k * ca, p[1] - 4.05 * k * sa_, zb, 1.9 * k, 1.35 * k, ang)] if self.haenger else []), 0.6 * a, hub=0.03 * k)
            M = place(p[0], p[1], z0 + (zb - z0) * zs + 0.02 * k + fed, ang, k)
            R.draw(self.mesh, M, zs=1.0, glow=(0.05, 0.05, 0.04), alpha=1.0 if a > 0.98 else a)
            R.draw(self.kegel, M, zs=1.0, alpha=0.15 * a, lit=0, depth_write=False)
        if f > 0:
            r = d * 0.0034; kl = d * 0.0048; p = self.at(s); q = self.at(s + kl * 7.0); ang = math.atan2(q[1] - p[1], q[0] - p[0]) if s + kl * 2 < self.len else self.richtung(s, kl * 3)
            z = z0 + (p[2] - z0) * zs + r * 1.2
            R.ctx.disable(moderngl.DEPTH_TEST)
            R.draw(self.kegel_f, place(p[0], p[1], z, ang, kl), zs=1.0, alpha=0.24 * a * f, lit=0, depth_write=False)
            R.draw(self.punkt, place(p[0], p[1], z, 0.0, r), zs=1.0, alpha=min(a * f, 0.999), lit=0, emis=1.35, depth_write=False)
            R.ctx.enable(moderngl.DEPTH_TEST)
        R.hide = hd

    def licht(self, ta, staerke=1.0, weite=55.0):
        """Punktlicht vor dem Wagen fuer R.lights (Scheinwerferschein auf Strasse und Baeumen): R.lights = [fahrt.licht(ta)]."""
        s = self.s(ta); p = self.at(s + 9.0); zs, z0 = getattr(self.um.R, "zs", 1.0), getattr(self.um.R, "z0", 0.0)
        return ((p[0], p[1], z0 + (p[2] - z0) * zs + 2.5), weite, tuple(c * 1.6 * staerke for c in (1.0, 0.86, 0.60)))
