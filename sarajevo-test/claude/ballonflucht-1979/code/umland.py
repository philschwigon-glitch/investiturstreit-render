"""Umlandkarte: damit die Karte nie nur ein Ausschnitt um Poessneck ist. Gelaende bis 230 km, Nachbarstaedte als
Lichterhaufen mit Namen, Strassen (OSM heute: Korridore Poessneck-Startplatz und Poessneck-Gera; Natural Earth fuer die
Fernstrassen), innerdeutsche Grenze durchgehend, Umriss Deutschlands, Ost/West leicht getoent.
Fahrten: route() sucht den Weg ueber das Strassennetz (heutiger Stand – im Bild als solcher kennzeichnen)."""
import json, math, os
import numpy as np
import moderngl
from drei import *
from prep import proj

# Name, Laenge, Breite, Einwohner in Tausend (grobe Groessenordnung um 1979, nur fuer die Lichtermenge), Seite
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
WARM = (1.0, 0.80, 0.50)
SPEED = {"motorway": 28, "trunk": 24, "primary": 20, "secondary": 17, "tertiary": 14, "unclassified": 11, "residential": 8, "living_street": 5, "service": 5, "track": 3.5,
         "motorway_link": 16, "trunk_link": 14, "primary_link": 12, "secondary_link": 11, "tertiary_link": 10}

class Umland:
    def __init__(self, R, w, terrain=True, hole=None, hole_mid=(-36000, 36000, -34000, 42000)):
        """w: welt.Welt. terrain=True legt weites Gelaende ohne Wald an (hole = Aussparung fuer das feine Gelaende der Szene)."""
        self.R, self.w = R, w
        if terrain:
            x0, x1, y0, y1 = hole_mid
            self.t_mid = R.mesh(w.terrain(x0, x1, y0, y1, 150.0, hole=hole, forest=False))
            self.t_wide = R.mesh(w.terrain(-230000, 230000, -230000, 230000, 1000.0, hole=(x0 + 500, x1 - 500, y0 + 500, y1 - 500), forest=False))
        C = w.countries(0.0); self.c = {k: R.mesh(C[k]) for k in ("ost", "west", "rest", "berlin")}
        self.inner = R.lines(w.inner_border(0.0)); B = w.border(); self.border_pts = B; self.border = R.lines(B)
        self.outline = R.lines([np.concatenate([r, np.zeros((len(r), 1))], 1) for k in ("ost", "west") for r in w.rings[k]])
        # Staedte
        rng = np.random.default_rng(4); self.towns = {}; P = []
        for name, lo, la, pop, side in TOWNS:
            x, y = proj(lo, la); x, y = float(x), float(y); z = float(w.height(x, y)[0]); self.towns[name] = (x, y, z, pop, side)
            n = int(np.clip(pop * 1.6, 10, 420)); r = 260.0 * math.sqrt(pop)
            q = rng.normal(0, 1, (n, 2)) * r * 0.5; zz = w.height(x + q[:, 0], y + q[:, 1])
            P.append(np.stack([x + q[:, 0], y + q[:, 1], zz + 12.0, rng.uniform(0.6, 1.3, n), np.full(n, float(pop))], 1))
        self.lp = np.concatenate(P).astype(np.float32)
        self.lmesh = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((len(self.lp), 7), np.float32))
        # Strassen
        self._seg = []; fern = []
        p = f"{ROOT}/data/strassen-fern.json"
        if os.path.exists(p):
            for g in json.load(open(p)):
                x, y = proj([q[0] for q in g], [q[1] for q in g]); fern.append(np.stack([x, y, w.height(x, y) + 25.0], 1))
        self.fern = R.lines(fern) if fern else None
        big, small = [], []
        for f in ("strassen-umland.json", "osm-poessneck.json", "osm-start.json"):
            p = f"{ROOT}/data/{f}"
            if not os.path.exists(p): continue
            for row in json.load(open(p))["strassen"]:
                typ, g = row[0], row[2]
                if typ not in SPEED: continue
                self._seg.append((typ, g))
                if f == "strassen-umland.json": (big if typ in ("motorway", "trunk", "primary", "secondary") else small).append(w.drape(g, 4.0, 60.0))
        self.big = R.lines(big) if big else None; self.small = R.lines(small) if small else None
        self._graph = None

    # ------------------------------------------------------------------ zeichnen
    def ground(self, a=1.0):
        self.R.draw(self.t_wide, alpha=a); self.R.draw(self.t_mid, alpha=a)

    def draw(self, cam, a=1.0, ta=0.0, tint=0.13, roads=1.0, lights=1.0, border=1.0, outline=1.0):
        """Nach dem Gelaende aufrufen. tint = Ost/West-Toenung in der Fernsicht (ab rund 25 km Abstand)."""
        R = self.R; d = cam.dist; ld = math.log10(max(d, 1.0))
        far = ramp(ld, 4.5, 5.0); full = ramp(ld, 5.15, 5.6)
        if tint > 0 and far > 0:
            R.ctx.disable(moderngl.DEPTH_TEST)
            for k, c in (("rest", (0.02, 0.03, 0.05)), ("west", (0.10, 0.30, 0.55)), ("ost", (0.70, 0.22, 0.16)), ("berlin", (0.30, 0.30, 0.36))):
                R.draw(self.c[k], lit=0, tint=(*c, 1), zs=1, alpha=min(a * far * ((0.55 if k == "rest" else tint) * (1 - full) + full), 0.9999), depth_write=False)
            R.ctx.enable(moderngl.DEPTH_TEST)
        if roads > 0:
            if self.fern is not None: R.line(self.fern, (0.74, 0.68, 0.52), 2.2, 0.55 * a * roads * ramp(ld, 3.9, 4.3) * (1 - ramp(ld, 5.2, 5.5)), 0.7, depth=False)
            near = 1 - ramp(ld, 4.75, 5.0)
            if self.big is not None and near > 0: R.line(self.big, (0.74, 0.68, 0.52), 2.4, 0.7 * a * roads * near, 0.7, depth=False)
            sm = 1 - ramp(ld, 4.2, 4.5)
            if self.small is not None and sm > 0: R.line(self.small, (0.55, 0.52, 0.44), 1.4, 0.45 * a * roads * sm, 0.5, depth=False)
        if outline > 0 and far > 0: R.line(self.outline, (0.62, 0.70, 0.82), 1.6, 0.5 * a * far * outline, 0.6, depth=False)
        if border > 0:
            pu = 0.85 + 0.15 * math.sin(ta * 3.0); k = ramp(ld, 4.6, 4.9)
            if k < 1: R.line(self.border, RED, 3.2, a * border * (1 - k), 2.3 * pu, depth=False)
            if k > 0 or True: R.line(self.inner, RED, 3.0, a * border * max(k, 0.55), 2.0 * pu, depth=False)
        if lights > 0:
            lo = ramp(ld, 3.75, 4.15)                                    # nah: die Stadt selbst ist als Modell da
            if lo > 0:
                s = np.clip(d * 0.0022, 14.0, 2600.0); vis = self.lp[:, 4] >= (0 if d < 90e3 else 15 if d < 250e3 else 60)
                P = self.lp[vis]; tw = 0.82 + 0.18 * np.sin(ta * 2.2 + P[:, 0] * 0.01)
                I = np.concatenate([P[:, :3], (P[:, 3:4] * s), np.tile(WARM, (len(P), 1)) * tw[:, None]], 1).astype(np.float32)
                R.draw(R.instances(self.lmesh, I), emis=1.5 * lights, lit=0, alpha=a * lo)

    def labels(self, o, cam, a=1.0, only=None, skip=(), size=22, big=()):
        """Stadtnamen; Auswahl nach Abstand der Kamera (nah: alle, fern: nur grosse)."""
        d = cam.dist; lim = 0 if d < 45e3 else 9 if d < 110e3 else 50 if d < 300e3 else 250
        for name, (x, y, z, pop, side) in self.towns.items():
            if name in skip or (only is not None and name not in only) or (only is None and pop < lim): continue
            q = cam.px((x, y, z))
            if not q or not (60 < q[0] < W - 60 and 70 < q[1] < H - 60): continue
            hot = name in big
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
