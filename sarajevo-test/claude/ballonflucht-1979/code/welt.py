"""Welt fuer "Ballonflucht 1979": Gelaende aus Hoehendaten (Mapzen/AWS Terrain Tiles), Wald/Strassen/Haeuser aus
OpenStreetMap (heutiger Stand), Landesgrenze Thueringen/Bayern (= innerdeutsche Grenze in diesem Abschnitt),
Laenderflaechen 1960 (historical-basemaps). Alles in Metern um den Startplatz (siehe prep.py)."""
import json, math, os
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from PIL import Image, ImageDraw
import mapbox_earcut as earcut
from drei import Geo, ROOT, NIGHT
from prep import proj, LON0, LAT0, R

ZIEL = (11.670306, 50.331306)        # Landung September bei Naila (Angabe des Nutzers: 50°19'52.7"N, 11°40'13.1"E)

def inv(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    rho = np.maximum(np.hypot(x, y), 1e-9); c = rho / R; p0 = math.radians(LAT0)
    lat = np.arcsin(np.clip(np.cos(c) * math.sin(p0) + y * np.sin(c) * math.cos(p0) / rho, -1, 1))
    lon = math.radians(LON0) + np.arctan2(x * np.sin(c), rho * math.cos(p0) * np.cos(c) - y * math.sin(p0) * np.sin(c))
    return np.degrees(lon), np.degrees(lat)

class Dem:
    def __init__(self, name):
        d = np.load(f"{ROOT}/data/dem-{name}.npz"); self.h = d["h"].astype(np.float32); self.lat = d["lat"]; self.lon = d["lon"]
    def inside(self, lon, lat):
        return (lon > self.lon[1]) & (lon < self.lon[-2]) & (lat < self.lat[1]) & (lat > self.lat[-2])
    def sample(self, lon, lat):
        col = (lon - self.lon[0]) / (self.lon[1] - self.lon[0])
        row = np.interp(lat, self.lat[::-1], np.arange(len(self.lat))[::-1])
        return map_coordinates(self.h, [row, col], order=1, mode="nearest")

class Welt:
    AREAS = {"start": (-2700.0, -3200.0, 3200.0, 3600.0), "poessneck": (-2600.0, 21300.0, 3850.0, 25800.0)}

    def __init__(self, area="start"):
        self.dems = [Dem("start"), Dem("ziel"), Dem("region"), Dem("weit")]
        self.osm = json.load(open(f"{ROOT}/data/osm-{area}.json")); self.area = area
        self._wald()
        self.h0 = float(self.height(0, 0)[0])

    def height(self, x, y):
        x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float))
        lon, lat = inv(x, y); out = np.zeros(lon.shape, np.float32); done = np.zeros(lon.shape, bool)
        for d in self.dems:
            m = d.inside(lon, lat) & ~done
            if m.any(): out[m] = d.sample(lon[m], lat[m]); done |= m
        out[~done] = 0.0
        return out

    # Wald als Raster (4 m) im Bereich der geladenen OSM-Daten
    def _wald(self):
        (self.wx0, self.wy0, self.wx1, self.wy1), self.wres = self.AREAS[self.area], 4.0
        w, h = int((self.wx1 - self.wx0) / self.wres), int((self.wy1 - self.wy0) / self.wres)
        im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
        def P(g):
            x, y = proj([p[0] for p in g], [p[1] for p in g])
            return list(zip((x - self.wx0) / self.wres, (self.wy1 - y) / self.wres))
        for g in self.osm["wald"]:
            if len(g) > 2: d.polygon(P(g), fill=255)
        for g in self.osm["wald_loch"]:
            if len(g) > 2: d.polygon(P(g), fill=0)
        self.wald = np.asarray(im, np.float32) / 255
        self.wald_soft = gaussian_filter(self.wald, 4)

    def forest(self, x, y, soft=False):
        x, y = np.atleast_1d(np.asarray(x, float)), np.atleast_1d(np.asarray(y, float))
        c = (x - self.wx0) / self.wres; r = (self.wy1 - y) / self.wres
        a = self.wald_soft if soft else self.wald
        v = map_coordinates(a, [r, c], order=1, mode="constant", cval=0.0)
        return v

    # ---------------------------------------------------------------------------------------------------
    def terrain(self, x0, x1, y0, y1, step, hole=None, canopy=0.0, tree_r=0.0, skirt=0.0, forest=True):
        xs = np.arange(x0, x1 + step * 0.5, step); ys = np.arange(y0, y1 + step * 0.5, step)
        X, Y = np.meshgrid(xs, ys); Z = self.height(X, Y)
        F = self.forest(X, Y, soft=True) if forest else np.zeros_like(X)
        rr = np.hypot(X, Y)
        if canopy:
            Z = Z + canopy * F * np.clip((rr - tree_r) / 60.0, 0, 1)
        # Farbe: Feld / Wald, leichte Unruhe, Hoehe leicht aufgehellt
        rng = np.random.default_rng(3); nz = gaussian_filter(rng.normal(0, 1, X.shape), 1.2)
        field = np.array([0.24, 0.33, 0.30]); wood = np.array([0.045, 0.10, 0.09])
        C = field[None, None] * (1 - F[..., None]) + wood[None, None] * F[..., None]
        C = C * (1 + 0.10 * nz[..., None]) * (0.86 + 0.28 * np.clip((Z[..., None] - 350) / 450, 0, 1))
        P = np.stack([X, Y, Z], -1)
        gy, gx = np.gradient(Z, step)
        N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
        def q(A): return np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
        QP, QN, QC = q(P), q(N), q(C)
        if hole is not None:
            hx0, hx1, hy0, hy1 = hole; c = QP.mean(1)
            keep = ~((c[:, 0] > hx0) & (c[:, 0] < hx1) & (c[:, 1] > hy0) & (c[:, 1] < hy1))
            QP, QN, QC = QP[keep], QN[keep], QC[keep]
        g = Geo()
        T = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
        g.tris(T(QP), T(QC), 0.0, T(QN))
        if skirt:
            for edge in (P[0], P[-1], P[:, 0], P[:, -1]):
                lo = edge.copy(); lo[:, 2] -= skirt
                Q = np.stack([edge[:-1], edge[1:], lo[1:], lo[:-1]], 1)
                g.quads(Q, wood * 0.8)
        return g

    def trees(self, radius, spacing=5.6, clear=30.0, seed=1):
        rng = np.random.default_rng(seed)
        xs = np.arange(-radius, radius, spacing); X, Y = np.meshgrid(xs, xs)
        X = X + rng.uniform(-0.45, 0.45, X.shape) * spacing; Y = Y + rng.uniform(-0.45, 0.45, X.shape) * spacing
        r = np.hypot(X, Y)
        m = (r < radius + 40) & (r > clear) & (self.forest(X, Y) > 0.5)
        m &= rng.uniform(0, 1, X.shape) < np.clip((radius + 40 - r) / 80.0, 0, 1) + 0.0
        x, y = X[m], Y[m]; z = self.height(x, y)
        s = rng.uniform(12, 21, len(x)) * np.where(np.hypot(x, y) < clear + 18, 0.8, 1.0)
        tint = rng.uniform(0.75, 1.25, (len(x), 1)) * np.array([[1.0, 1.0, 1.0]]) * np.stack([rng.uniform(0.9, 1.1, len(x)), np.ones(len(x)), rng.uniform(0.9, 1.15, len(x))], 1)
        inst = np.concatenate([x[:, None], y[:, None], z[:, None], s[:, None], tint], 1).astype(np.float32)
        g = Geo(); col = (0.085, 0.17, 0.145)
        g.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
        g.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False)
        g.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
        return g, inst

    def drape(self, lonlat, lift=0.5, step=None):
        x, y = proj([p[0] for p in lonlat], [p[1] for p in lonlat])
        if step:
            d = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(y)))])
            if d[-1] > step:
                s = np.arange(0, d[-1] + step, step); x, y = np.interp(s, d, x), np.interp(s, d, y)
        return np.stack([x, y, self.height(x, y) + lift], 1)

    def roads(self):
        big, small = [], []
        for typ, name, g in self.osm["strassen"]:
            (small if typ in ("track", "residential", "path") else big).append(self.drape(g, 0.35, 25.0))
        return big, small

    def houses(self, hgt=6.5):
        g = Geo()
        for ring in self.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]])
            z = float(self.height(x.mean(), y.mean())[0])
            v = np.stack([x, y], 1).astype(np.float64)
            try: tri = earcut.triangulate_float64(v, np.array([len(v)], np.uint32))
            except Exception: continue
            if len(tri) < 3: continue
            top = np.concatenate([v[tri], np.full((len(tri), 1), z + hgt)], 1).reshape(-1, 3, 3)
            g.tris(top, (0.30, 0.25, 0.25))
            a = np.concatenate([v, np.full((len(v), 1), z - 2.0)], 1); b = a.copy(); b[:, 2] = z + hgt
            g.quads(np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1), (0.36, 0.36, 0.40))
        return g

    def border(self, step=60.0):
        L = json.load(open(f"{ROOT}/data/grenze-th-by.json"))[0]
        return self.drape(L, 2.0, step)

    def countries(self, z=0.0):
        """Flaechen (flach): 'ost', 'west', 'berlin' aus Natural Earth, 'rest' = uebriges Europa (historical-basemaps 1960)."""
        out = {"ost": Geo(), "west": Geo(), "berlin": Geo(), "rest": Geo()}; self.rings = {"ost": [], "west": [], "berlin": []}
        def add(key, poly):
            vs, ends = [], []
            for ring in poly:
                x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]])
                vs.append(np.stack([x, y], 1)); ends.append(sum(len(v) for v in vs))
            v = np.concatenate(vs).astype(np.float64)
            tri = earcut.triangulate_float64(v, np.array(ends, np.uint32))
            if len(tri) < 3: return
            P = np.concatenate([v[tri], np.full((len(tri), 1), z)], 1).reshape(-1, 3, 3)
            out[key].tris(P, (1.0, 1.0, 1.0), 0.0, np.broadcast_to(np.array([0, 0, 1.0], np.float32), P.shape))
            if key in self.rings: self.rings[key].append(np.concatenate([vs[0], vs[0][:1]]))
        for key, polys in json.load(open(f"{ROOT}/data/deutschland-ne.json")).items():
            for poly in polys: add(key, poly)
        for name, polys in json.load(open(f"{ROOT}/data/laender-1960.json")):
            if "Germany" in name: continue
            for poly in polys: add("rest", poly)
        return out

    def inner_border(self, z=0.0):
        """Innerdeutsche Grenze: gemeinsame Kanten der oestlichen und westlichen Laender (Natural Earth)."""
        key = lambda p: (round(float(p[0]), 0), round(float(p[1]), 0))
        west = {key(p) for r in self.rings["west"] for p in r}
        lines = []
        for r in self.rings["ost"]:
            cur = []
            for p in r:
                if key(p) in west: cur.append(p)
                else:
                    if len(cur) > 1: lines.append(np.array(cur))
                    cur = []
            if len(cur) > 1: lines.append(np.array(cur))
        return [np.concatenate([l, np.full((len(l), 1), z)], 1) for l in lines]

    # ---------------------------------------------------------------------------------------------------
    # Kartenplatten (Kapitel 1): Flaechen als Bloecke mit Seitenwaenden
    def slab(self, polys, z0, z1):
        g = Geo(); rings = []
        for poly in polys:
            vs, ends = [], []
            for ring in poly:
                x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]])
                vs.append(np.stack([x, y], 1)); ends.append(sum(len(v) for v in vs))
            v = np.concatenate(vs).astype(np.float64)
            tri = earcut.triangulate_float64(v, np.array(ends, np.uint32))
            if len(tri) < 3: continue
            P = np.concatenate([v[tri], np.full((len(tri), 1), z1)], 1).reshape(-1, 3, 3)
            g.tris(P, (1.0, 1.0, 1.0), 0.0, np.broadcast_to(np.array([0, 0, 1.0], np.float32), P.shape))
            for r in vs:
                a = np.concatenate([r, np.full((len(r), 1), z0)], 1); b = a.copy(); b[:, 2] = z1
                g.quads(np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1), (0.62, 0.62, 0.62))
                rings.append(np.concatenate([np.concatenate([r, r[:1]]), np.full((len(r) + 1, 1), z1)], 1))
        return g, rings

    def zones(self, z0=0.0, z1=7000.0):
        d = json.load(open(f"{ROOT}/data/zonen.json"))
        out = {k: self.slab(d[k], z0, z1) for k in ("us", "uk", "fr", "su")}
        gr = []
        for L in d["grenze"]:
            x, y = proj([p[0] for p in L], [p[1] for p in L]); gr.append(np.stack([x, y, np.full(len(x), z1)], 1))
        return out, gr

    def berlin(self, z0=7000.0, z1=7900.0):
        d = json.load(open(f"{ROOT}/data/berlin.json"))
        out = {k: self.slab(d[k], z0, z1) for k in ("us", "uk", "fr", "su")}
        m = np.array(d["mauer"]); x, y = proj(m[:, 0], m[:, 1])
        return out, np.stack([x, y, np.full(len(x), z1)], 1), m[:, 2].astype(bool)

def ribbon(L, h=1.0):
    """Band entlang eines Linienzugs (je Abschnitt zwei Dreiecke hintereinander, damit es stueckweise wachsen kann)."""
    L = np.asarray(L, np.float32); a, b = L[:-1], L[1:]; ta, tb = a.copy(), b.copy(); ta[:, 2] += h; tb[:, 2] += h
    T = np.stack([a, b, tb, a, tb, ta], 1).reshape(-1, 3, 3)
    return Geo().tris(T, (1.0, 1.0, 1.0), 1.0)

def LL(lon, lat, z=0.0):
    x, y = proj(lon, lat); return (float(x), float(y), z)

# ---------------------------------------------------------------------------------------------------------
# Feste Sichtschneisen statt R.hide (Rueckmeldung 7, Block 2: "Baeume verschwinden / versinken im Boden").
# R.hide liess Exemplare nahe der Sichtlinie Kamera -> Ziel je Bild schrumpfen: bei jedem Schwenk und jeder Fahrt tauchten Baeume
# ab und wieder auf. Stattdessen werden EINMAL beim Bau alle Baeume entfernt, die irgendwann in der Einstellung im Weg stuenden;
# danach bleibt jeder Baum an seinem Ort (R.hide = 0).
def sichtachsen(camfn, t0, t1, dt=0.1, bis=None):
    """Kameras einer Einstellung abtasten -> Liste von Cam. camfn(t) -> Cam; bis = nur Kameras mit Abstand <= bis (m)."""
    out = []
    for t in np.arange(t0, t1 + dt * 0.5, dt):
        c = camfn(float(t))
        if c is not None and (bis is None or c.dist <= bis): out.append(c)
    return out

def freihalten(inst, cams, radius=14.0, kopf=3.0, ueber=0.0):
    """Welche Exemplare duerfen bleiben? inst: (n, >=4) = x, y, z (Fuss), Hoehe; cams: Liste von Cam oder (Auge, Ziel)-Paaren.
    Ein Exemplar faellt weg, wenn es waagrecht naeher als radius an einer Sichtlinie Auge -> Ziel steht UND die Sichtlinie dort
    nicht hoeher als kopf Meter ueber seinem Wipfel verlaeuft (Kameras hoch ueber dem Wald lassen ihn also stehen).
    ueber = Verlaengerung der Sichtlinie hinter das Ziel in Metern (falls auch der Hintergrund frei sein soll).
    -> Wahrheitsfeld (True = bleibt)."""
    inst = np.asarray(inst, np.float64); keep = np.ones(len(inst), bool)
    if not len(inst): return keep
    x, y, top = inst[:, 0], inst[:, 1], inst[:, 2] + inst[:, 3] + kopf
    for c in cams:
        a, b = (np.asarray(c.eye, float), np.asarray(c.target, float)) if hasattr(c, "eye") else (np.asarray(c[0], float), np.asarray(c[1], float))
        if ueber: n = np.linalg.norm(b - a); b = b + (b - a) / max(n, 1e-6) * ueber
        lo = np.minimum(a[:2], b[:2]) - radius; hi = np.maximum(a[:2], b[:2]) + radius
        m = keep & (x > lo[0]) & (x < hi[0]) & (y > lo[1]) & (y < hi[1])
        if not m.any(): continue
        ab = b[:2] - a[:2]; apx, apy = x[m] - a[0], y[m] - a[1]
        u = np.clip((apx * ab[0] + apy * ab[1]) / max(float(ab @ ab), 1e-6), 0.0, 1.0)
        dl = np.hypot(apx - ab[0] * u, apy - ab[1] * u); zl = a[2] + (b[2] - a[2]) * u
        weg = (dl < radius) & (zl < top[m]); idx = np.nonzero(m)[0]; keep[idx[weg]] = False
    return keep
