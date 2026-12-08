"""Gemeinsames der Szenen c13 und c14 (Kuerzel d): Karte mit Umland und Poessneck in der Nahsicht (wie c06: OSM heute,
zwei willkuerlich gewaehlte Haeuser), Hoehe auf dem Gelaendenetz (damit Autos und Figuren auf dem Boden stehen),
Strassenband fuer Fahrten, Wald, Figuren in Uniform und Mantel (allgemeine Modelle, keine Portraets)."""
import math, sys, os
import numpy as np
import mapbox_earcut as earcut
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
from prep import proj
from umland import Umland
import umland
import innen as I, orte

NEAR = (-3600.0, 4800.0, 19900.0, 27100.0)     # feines Gelaende um Poessneck (25 m), wie in c06
MID = (-36000.0, 36000.0, -34000.0, 42000.0)   # mittleres Gelaende des Umlands (150 m)
HANG = {"s": 0.35, "w": -0.6}                  # Ausrichtung der beiden Haeuser (wie in c06)
UNI = dict(coat=(0.36, 0.40, 0.32), legs=(0.30, 0.34, 0.28), hair=(0.20, 0.20, 0.18))

def look(eye, tgt, fov=38.0):
    """Kamera aus Augpunkt und Ziel -> Schluessel fuer campath."""
    e, t = np.asarray(eye, float), np.asarray(tgt, float); d = t - e; L = float(np.linalg.norm(d))
    return (t[0], t[1], t[2], L, math.degrees(math.atan2(d[0], d[1])), -math.degrees(math.asin(d[2] / L)), fov)

def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

def cap(f, col=(0.30, 0.34, 0.27)):
    """Schirmmuetze auf den Kopf der Figur f."""
    hx, hy, hz = f.head; f.revolve([(0.128, 0.0), (0.142, 0.05), (0.0, 0.075)], 12, col, center=(hx - 0.01, hy, hz + 0.085))
    f.box((hx + 0.08, hy - 0.08, hz + 0.075), (hx + 0.19, hy + 0.08, hz + 0.09), (0.08, 0.08, 0.09)); return f

def hat(f, col=(0.22, 0.20, 0.18)):
    """Hut mit Krempe."""
    hx, hy, hz = f.head; f.revolve([(0.19, 0.0), (0.19, 0.012), (0.115, 0.02), (0.105, 0.11), (0.0, 0.12)], 14, col, center=(hx, hy, hz + 0.075)); return f

def officer(**kw):
    """Uniformierter (allgemeines Modell)."""
    a = dict(UNI); a.update(kw); return cap(I.figur(1.78, **a))

def coat_man(col=(0.40, 0.37, 0.30), **kw):
    """Mann in langem Mantel und Hut (allgemeines Modell)."""
    return hat(I.figur(1.80, coat=col, legs=(0.16, 0.16, 0.18), hair=(0.2, 0.18, 0.15), skirt=1, long_hair=0, **kw))

def osm_houses(w, rings, hgt=7.5, roof=(0.30, 0.25, 0.25), wall=(0.36, 0.36, 0.40)):
    g = Geo()
    for x, y in rings:
        z = float(w.height(x.mean(), y.mean())[0]); v = np.stack([x, y], 1).astype(np.float64)
        try: tri = earcut.triangulate_float64(v, np.array([len(v)], np.uint32))
        except Exception: continue
        if len(tri) < 3: continue
        g.tris(np.concatenate([v[tri], np.full((len(tri), 1), z + hgt)], 1).reshape(-1, 3, 3), roof)
        a = np.concatenate([v, np.full((len(v), 1), z - 2.0)], 1); b = a.copy(); b[:, 2] = z + hgt
        g.quads(np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1), wall)
    return g

class Karte:
    """Umland + Poessneck in der Nahsicht. zeichnen: ground(); town(cam); U.draw(cam, ta=…); U.labels(o, cam, …)."""
    def __init__(self, R=None):
        self.R = R = R or Renderer(); self.w = w = Welt("poessneck"); px, py = orte.PN[0], orte.PN[1]; self.hp = float(w.height(px, py)[0])
        x0, x1, y0, y1 = NEAR
        a = w.terrain(x0, x1, y0, y1, 25.0, forest=True).data(); b = w.terrain(x0, x1, y0, y1, 25.0, forest=False).data()      # Wald zum Rand der OSM-Daten weich ausblenden
        ax0, ay0, ax1, ay1 = w.AREAS["poessneck"]; X, Y = a[:, 0], a[:, 1]; s = lambda u: np.clip(u / 900.0, 0, 1) ** 2 * (3 - 2 * np.clip(u / 900.0, 0, 1))
        k = (s(X - ax0) * s(ax1 - X) * s(Y - ay0) * s(ay1 - Y))[:, None]; a[:, 6:9] = b[:, 6:9] * (1 - k) + a[:, 6:9] * k
        self.t_near = R.mesh(a)
        self.U = U = Umland(R, w, hole=(x0 + 30, x1 - 30, y0 + 30, y1 - 30))
        big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        rest = []; self.H = {}
        for k_, P in (("s", orte.HAUS_S), ("w", orte.HAUS_W)): self.H[k_] = (P[0], P[1], float(w.height(P[0], P[1])[0]))
        for ring in w.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]]); cx, cy = x.mean(), y.mean()
            if math.hypot(cx - orte.HAUS_S[0], cy - orte.HAUS_S[1]) < 9.0 or math.hypot(cx - orte.HAUS_W[0], cy - orte.HAUS_W[1]) < 8.0: continue
            rest.append((x, y))
        self.houses = R.mesh(osm_houses(w, rest)); self.home = {}
        for k_ in "sw":
            g = Geo(); x, y, z = self.H[k_]; I.put(g, I.house(lit=((0, 0), (2, 0), (1, 1))), x, y, z - 0.3, HANG[k_], 1.25); self.home[k_] = R.mesh(g)
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]; self.dist_km = float(py - self.bp[1]) / 1000.0
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((40, 7), np.float32))

    def z(self, x, y):
        """Hoehe auf dem gezeichneten Gelaendenetz (Dreiecke des 25-m- bzw. 150-m-Rasters), nicht im Hoehenmodell."""
        x0, x1, y0, y1 = NEAR; st = 25.0
        if not (x0 < x < x1 and y0 < y < y1): x0, x1, y0, y1 = MID; st = 150.0
        i = math.floor((x - x0) / st); j = math.floor((y - y0) / st); u = (x - x0) / st - i; v = (y - y0) / st - j
        h = self.w.height([x0 + i * st, x0 + (i + 1) * st, x0 + (i + 1) * st, x0 + i * st], [y0 + j * st, y0 + j * st, y0 + (j + 1) * st, y0 + (j + 1) * st])
        return float(h[0] + u * (h[1] - h[0]) + v * (h[2] - h[1]) if u >= v else h[0] + u * (h[2] - h[3]) + v * (h[3] - h[0]))

    def on(self, L, lift=0.0):
        """Linienzug (n, >=2) auf das Gelaendenetz legen."""
        L = np.asarray(L, np.float64); return np.array([[p[0], p[1], self.z(p[0], p[1]) + lift] for p in L], np.float32)

    def ribbon(self, L, width=6.0, col=(0.21, 0.21, 0.23), lift=0.12):
        """Strassenband entlang eines Wegs (fuer Nahaufnahmen von Fahrten), mit hellen Raendern."""
        P = self.on(L, lift); d = np.gradient(P[:, :2], axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-6)
        g = Geo()
        for a, b, c, dz in ((-width / 2, width / 2, col, 0.0), (-width / 2 - 0.25, -width / 2 + 0.05, (0.46, 0.46, 0.44), 0.02), (width / 2 - 0.05, width / 2 + 0.25, (0.46, 0.46, 0.44), 0.02)):
            A = P.copy(); A[:, :2] += n * a; A[:, 2] += dz; B = P.copy(); B[:, :2] += n * b; B[:, 2] += dz
            g.quads(np.stack([A[:-1], B[:-1], B[1:], A[1:]], 1), c)
        return g

    def ground(self):
        self.U.ground(); self.R.draw(self.t_near)

    def town(self, cam, glow=0.22, homes=(0.0, 0.0)):
        """Haeuser und Strassen von Poessneck (nur in der Nahsicht, weich ausgeblendet); homes = Aufleuchten der zwei Haeuser."""
        R = self.R; a = 1.0 - ramp(cam.dist, 9000.0, 16000.0)
        if a <= 0: return
        al = 1.0 if a > 0.998 else a
        R.draw(self.houses, alpha=al, glow=tuple(glow * c for c in (1.0, 0.78, 0.46)))
        R.line(self.roads_big, (0.62, 0.58, 0.48), 7.0, 0.55 * a, 0.6, meters=True); R.line(self.roads_small, (0.50, 0.48, 0.42), 4.0, 0.35 * a * (1 - ramp(cam.dist, 2500, 5000)), 0.5, meters=True)
        for k_, h in zip("sw", homes): R.draw(self.home[k_], alpha=al, emis=1.0 + 0.6 * h, glow=tuple(0.5 * h * c for c in (1.0, 0.62, 0.18)))

    def dots(self, D, emis=1.6):
        """Lichtpunkte: Zeilen (x, y, z, groesse, r, g, b)."""
        if len(D): self.R.draw(self.R.instances(self.mark, np.asarray(D, np.float32)), emis=emis, lit=0)

def zeitung_ton(U, V, sil=True, hell=(0.80, 0.79, 0.72)):
    """Zeitungsseite (Schema) fuer druck(): Kopfzeile, drei Bildfelder (mit sil=True als Schattenrisse Barometer, Taschenmesser,
    Zange), Textzeilen als Tonwerte. Bildfelder: u-Mitten 0.212 / 0.5 / 0.788, v 0.24 .. 0.65."""
    C = np.tile(np.asarray(hell, np.float32), (len(U), 1)); ink = np.array((0.17, 0.17, 0.19), np.float32); gr = np.array((0.50, 0.50, 0.49), np.float32)
    C[(V > 0.84) & (V < 0.93) & (U > 0.06) & (U < 0.68)] = ink; C[(V > 0.775) & (V < 0.79) & (U > 0.06) & (U < 0.94)] = ink
    C[(V > 0.70) & (V < 0.735) & (U > 0.06) & (U < 0.50)] = gr
    row = (np.floor(V * 46) % 2 == 0) & (V > 0.05) & (V < 0.19); col = ((U - 0.06) % 0.30 < 0.26) & (U > 0.06) & (U < 0.94); C[row & col] = gr
    for i, uc in enumerate((0.212, 0.5, 0.788)):
        a = (U - uc) / 0.129; b = (V - 0.445) / 0.205; m = (np.abs(a) < 1) & (np.abs(b) < 1); C[m] = (0.60, 0.60, 0.57)
        if not sil: continue
        x = a * 0.129 * 0.66; y = b * 0.205 * 0.46                                      # Meter im Bildfeld
        if i == 0: r = np.hypot(x, y); k = ((r > 0.040) & (r < 0.060)) | (r < 0.008) | ((np.abs(x * 0.9 + y * 0.44) < 0.004) & (r < 0.040) & (y > -x))
        elif i == 1: xr = x * 0.94 + y * 0.34; yr = -x * 0.34 + y * 0.94; k = ((xr / 0.075) ** 2 + (yr / 0.011) ** 2 < 1) | ((np.abs(xr + 0.03) < 0.045) & (np.abs(yr) < 0.013))
        else:
            k = np.zeros(len(U), bool)
            for sg in (-1, 1): xr = x * 0.62 + y * 0.78; yr = -x * 0.78 + y * 0.62; yy = yr - sg * 0.16 * xr; k |= (np.abs(xr) < 0.075) & (np.abs(yy) < 0.0075 + 0.004 * (xr > 0.02))
        C[m & k] = (0.20, 0.19, 0.19)
    return C

def blende(scene, t, A0, cuts, h=0.45):
    """Weicher Uebergang statt Schwarzblende: in den letzten h Sekunden vor einem Schnitt wird das laufende Bild in das erste Bild
    der naechsten Einstellung ueberblendet (dieses wird je Schnitt einmal gerechnet und gemerkt). scene.bild(ta) -> RGB-Feld."""
    ta = t + A0; nah = getattr(scene, "_naht", None)
    if nah is None: nah = scene._naht = {}
    for c in cuts:
        hh = h[c] if isinstance(h, dict) else h
        if c - hh <= ta < c:
            if c not in nah: nah[c] = scene.bild(c + 1e-3).astype(np.float32)
            u = (ta - (c - hh)) / hh; u = u * u * (3 - 2 * u); a = scene.bild(ta).astype(np.float32)
            return (a * (1 - u) + nah[c] * u + 0.5).astype(np.uint8)
    return scene.bild(ta)

def druck(w, h, ton, nx=64, ny=48, emi=0.0, woelb=None):
    """Bedrucktes Blatt als EINE Flaeche (kein Flimmern): Rechteck w x h in der xy-Ebene (Mitte im Ursprung), ton(u, v) -> Farbe
    je Feld (u, v = 0..1 Felder als Arrays; Rueckgabe (n, 3))."""
    X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, nx + 1), np.linspace(-h / 2, h / 2, ny + 1)); Z = np.zeros_like(X) if woelb is None else woelb(X, Y)
    P = np.stack([X, Y, Z], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    U, V = np.meshgrid((np.arange(nx) + 0.5) / nx, (np.arange(ny) + 0.5) / ny); C = np.asarray(ton(U.ravel(), V.ravel()), np.float32)
    return Geo().quads(Q, C, emi)

def felder(U, V, grund, bloecke):
    """Hilfe fuer druck(): Grundton + Rechtecke [(u0, v0, u1, v1, farbe)] -> Farben."""
    C = np.tile(np.asarray(grund, np.float32), (len(U), 1))
    for u0, v0, u1, v1, col in bloecke: C[(U >= u0) & (U < u1) & (V >= v0) & (V < v1)] = col
    return C

def waldboden(r=26.0, n=96, seed=5, col=(0.13, 0.19, 0.15), weit=900.0):
    """Waldboden als EINE Flaeche mit Tonwerten (frueher lagen 260 Flecken deckungsgleich auf z = 0: das flimmerte)."""
    from scipy.ndimage import gaussian_filter
    rng = np.random.default_rng(seed); x = np.linspace(-r, r, n + 1); X, Y = np.meshgrid(x, x); P = np.stack([X, Y, np.zeros_like(X)], -1)
    Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    a = gaussian_filter(rng.normal(0, 1, (n, n)), 2.2); b = gaussian_filter(rng.normal(0, 1, (n, n)), 6.0); k = 1.0 + 0.9 * a / np.abs(a).max() * 0.35 + 0.5 * b / np.abs(b).max() * 0.4
    xc = (x[:-1] + x[1:]) / 2; XC, YC = np.meshgrid(xc, xc); f = np.clip((r - np.maximum(np.abs(XC), np.abs(YC))) / 6.0, 0, 1); k = 1.0 + (k - 1.0) * f   # zum Rand in den Grundton
    C = (np.asarray(col, np.float32)[None] * k.reshape(-1, 1)).astype(np.float32); g = Geo().quads(Q, C)
    for x0, x1, y0, y1 in ((-weit, weit, r, weit), (-weit, weit, -weit, -r), (-weit, -r, -r, r), (r, weit, -r, r)):                      # stumpf angesetzt, nicht darunter
        g.quads([[(x0, y0, 0.0), (x1, y0, 0.0), (x1, y1, 0.0), (x0, y1, 0.0)]], col)
    return g

def cone_mesh():
    """Lichtkegel: Spitze im Ursprung, Achse +x, Laenge 1, Endradius 1 (mit cone_M platzieren; alpha um 0.1, lit=0)."""
    c = Geo().revolve([(0.0, 0.0), (1.0, 1.0)], 20, (1.0, 0.95, 0.76), 0.0, smooth=False); m = Geo(); I.add(m, c, I.ry(math.pi / 2)); return m

def cone_M(a, b, r):
    a, b = np.asarray(a, float), np.asarray(b, float); v = b - a; L = float(np.linalg.norm(v)); x = v / L
    y = np.cross((0, 0, 1.0) if abs(x[2]) < 0.9 else (1.0, 0, 0), x); y /= np.linalg.norm(y); z = np.cross(x, y)
    M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x * L, y * r, z * r, a; return M

def heap(w=14.0, d=9.0, h=1.5, stripes=((0.62, 0.30, 0.22),), seed=3, nx=84, ny=54):
    """Zusammengefallene Ballonhuelle als Stoffhaufen (Mitte im Ursprung)."""
    from scipy.ndimage import gaussian_filter
    rng = np.random.default_rng(seed); X, Y = np.meshgrid(np.linspace(-w / 2, w / 2, nx), np.linspace(-d / 2, d / 2, ny))
    th = np.arctan2(Y / d, X / w); r = np.hypot(X / (w / 2), Y / (d / 2)) * (1 + 0.14 * np.sin(3 * th + 1.0) + 0.08 * np.sin(7 * th))
    mask = np.clip(1 - r ** 2.2, 0, 1) ** 0.6; b = gaussian_filter(rng.normal(0, 1, X.shape), 5); b = (b - b.min()) / (b.max() - b.min())
    Z = h * mask * (0.45 + 0.55 * b) + (0.09 * np.sin(X * 4.1 + 1.0) * np.cos(Y * 3.3) + 0.06 * np.sin((X + Y) * 7.0) + 0.10) * mask ** 0.5
    P = np.stack([X, Y, Z], -1); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3)
    k = (np.floor((X + 1.2 * np.sin(Y * 0.8)) / 0.55).astype(int) % len(stripes))[:-1, :-1].reshape(-1); C = np.asarray(stripes, np.float32)[k]
    keep = (mask[:-1, :-1] + mask[1:, 1:] + mask[:-1, 1:] + mask[1:, :-1]).reshape(-1) > 0.02
    return Geo().quads(Q[keep], C[keep])
