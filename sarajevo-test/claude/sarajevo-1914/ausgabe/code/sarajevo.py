#!/usr/bin/env python3
"""Gemeinsamer Baustein fuer alle Szenen von "Sarajevo 1914": Karte (Look A2), Kamera, Punkte, Linien,
Beschriftungen, Untertitel, Uhr, automatische Pruefung und Rendern.

Eine Szene ist eine Unterklasse von Scene in einer eigenen Datei (s00_cold_open.py, s01_..., ...).
Aufruf jeder Szenendatei, im Ordner sarajevo-1914:
  python3 ausgabe/code/sXX_name.py stills 5.5 name=27      -> PNG-Standbilder nach ausgabe/standbilder/
  python3 ausgabe/code/sXX_name.py check                   -> Pruefung: Texte im Bild, keine Ueberdeckung
  python3 ausgabe/code/sXX_name.py video                   -> MP4 (Pfad steht in der Szene)
Benoetigt: Pillow, numpy, ffmpeg, Schrift Inter (Pfad in INTER).
"""
import math, os, subprocess, sys, time
from multiprocessing import Pool
import numpy as np
from PIL import ImageFont
QS = int(os.environ.get("SCALE", "1"))                # 2 = 3840x2160: alles wird nativ doppelt so fein gezeichnet (siehe gross.py)
if QS > 1:
    import gross
    gross.Q = QS
    from gross import Image, ImageChops, ImageDraw, ImageFilter
else:
    from PIL import Image, ImageChops, ImageDraw, ImageFilter


def from_logical(arr, mode):
    """Bild aus einem Feld in logischer Groesse (weiche Verlaeufe)."""
    return Image.fromarray(arr, mode, logical=True) if QS > 1 else Image.fromarray(arr, mode)


W, H, FPS = 1920, 1080, 30
INTER = "/usr/share/fonts/opentype/inter/"
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # Ordner sarajevo-1914
DATA = os.path.join(ROOT, "data", "sarajevo-osm.txt")
SKIP_1912 = os.path.join(ROOT, "data", "gebaeude-1912.txt")   # aus abgleich_walny.py; "unbebaut" wird nicht gezeichnet

# ---- Look A2
BG, BUILD, BUILD_LINE, COURT = (10, 15, 25), (30, 40, 58), (52, 66, 90), (13, 19, 31)
WORSHIP, WORSHIP_LINE = (44, 57, 80), (72, 90, 120)
RIVER, RIVER_EDGE, BRIDGE, GREEN = (20, 44, 70), (40, 72, 106), (78, 90, 110), (14, 28, 32)
STREET = (19, 27, 41)
WARM, AMBER, INK, CAR = (255, 222, 168), (255, 184, 70), (14, 18, 28), (236, 240, 248)
ROUTE = (150, 205, 255)                                # Routenlinien
GREY = (92, 102, 122)                                  # Punkt, der seine Chance verpasst hat
TEXT, TEXT_DIM, TEXT_WARM = (226, 232, 244), (198, 208, 226), (255, 236, 205)

# ---- Welt: Dateneinheiten (1e-5 Grad) -> Meter -> Weltpixel
MX = 111320 * math.cos(math.radians(43.858)) * 1e-5   # m je x-Einheit
MY = 110950 * 1e-5                                     # m je y-Einheit
UX0, UX1, UY0, UY1 = -60, 3560, -60, 1215              # gerasterter Ausschnitt
PPM = 2.4 / MX                                         # Weltpixel je Meter
WW, WH = int((UX1 - UX0) * MX * PPM), int((UY1 - UY0) * MY * PPM)
SS = 2
REF_W = 880.0                                          # Bildbreite (Einheiten), bei der Punkte ihre Nenngroesse haben
MARGIN = 40                                            # Mindestabstand von Texten zum Bildrand (Pruefung)

# Standorte (x, Versatz zur Mittellinie in y-Einheiten; + = Nordseite, - = Flussseite), siehe CLAUDE.md.
# Quelle: amtlicher Lageplan von 1914 (Drz. arhiv NR BiH IV-15-2), eingepasst mit abgleich_1914.py.
MEN = [(2088, 8), (2105, 8), (2123, -7), (2145, 8), (2374, -7), (2700, 8)]
# Einmuendungen auf der Nordseite (x von, bis): dort steht niemand, sonst fuehren Wagen durch die Zuschauer
MOUTHS = [(1529, 1544.5), (1638, 1657), (2120, 2130), (2147.5, 2152), (2230, 2234.5), (2258, 2267), (2306.5, 2311), (2378.5, 2396.5), (2523.5, 2541.5)]
PRINCIP_CORNER = (2376.5, 9)                             # nach der Bombe: Ecke Franz-Joseph-Strasse, Nordseite
CAR_GAP_M = 10.4                                       # Meter zwischen den Wagen
ARCHDUKE = 2                                           # dritter Wagen (Index ab 0, vom Kopf der Kolonne)
# Orte in Dateneinheiten
LATIN_CORNER = (2385, 482)                             # Uferstrasse x Franz-Joseph-Strasse (heute Zelenih beretki)
FJ_STREET = [(2385, 482), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2083, 508), (1917, 489)]
TOWN_HALL = (2838, 612)
CAR_HALT = (2388, 483.5)                               # Wagen beim Halt laut amtlichem Lageplan (Nr. 8)
# Princip beim Schuss: Richtung laut Lageplan (Nr. 7: x 2384, y 486), Abstand laut Skript ("five feet", Rand zu Rand
# der Punkte). Der Plan allein loest das nicht auf (Restfehler 1 bis 2 m); die Abweichung zum Planwert ist rund 1 m.
PRINCIP_SHOT = (2385.0, 485.4)
QUAY_EAST = 2850                                       # x, an dem die Kolonne vor dem Rathaus haelt


def wx(ux):
    return (ux - UX0) * MX * PPM


def wy(uy):
    return (UY1 - uy) * MY * PPM


def load(path):
    feats = []
    for no, ln in enumerate(open(path, encoding="utf-8").read().split("\n"), 1):
        if not ln.strip():
            continue
        k, extra, c = ln.split(";", 2)
        nums = list(map(int, c.split(",")))
        pts, x, y = [], 0, 0
        for i in range(0, len(nums), 2):
            x += nums[i]
            y += nums[i + 1]
            pts.append((x, y))
        feats.append((k, extra, pts, no))
    return feats


def bridge_span(pts, extra_m=7.0):
    """Brueckenweg an beiden Enden verlaengert: der Fluss ist als Band fester Breite gezeichnet und sonst breiter als die Bruecke."""
    out = list(pts)
    for a, b in ((0, 1), (-1, -2)):
        dx, dy = (out[a][0] - out[b][0]) * MX, (out[a][1] - out[b][1]) * MY
        n = math.hypot(dx, dy) or 1.0
        out[a] = (out[a][0] + dx / n * extra_m / MX, out[a][1] + dy / n * extra_m / MY)
    return out


def shifted(voice, by, after=0.0):
    """Sprechzeiten nach einem Schnitt in der Tonspur: alles nach 'after' rueckt um 'by' Sekunden vor."""
    return [(a - by if a > after else a, b - by if a > after else b) for a, b in voice]


def _inside(pt, poly):
    x, y = pt
    c = False
    for (x0, y0), (x1, y1) in zip(poly, poly[1:] + poly[:1]):
        if (y0 > y) != (y1 > y) and x < x0 + (x1 - x0) * (y - y0) / (y1 - y0):
            c = not c
    return c


class Raster:
    """Gerasterte Karte eines Ausschnitts: dunkel (base), mit leuchtender Uferstrasse (lit), Leuchtmaske (mask)."""

    def __init__(self, feats, skip, gone, quay, ux0, ux1, uy0, uy1, ppu, outline):
        self.ux0, self.ux1, self.uy0, self.uy1, self.ppu = ux0, ux1, uy0, uy1, ppu
        PPM = self.ppm = ppu / MX                           # Rasterpixel je Meter
        WW, WH = self.ww, self.wh = int((ux1 - ux0) * ppu), int((uy1 - uy0) * MY * PPM)
        wx, wy = self.wx, self.wy
        im = Image.new("RGB", (WW * SS, WH * SS), BG)
        d = ImageDraw.Draw(im)
        P = lambda pts: [(wx(x) * SS, wy(y) * SS) for x, y in pts]
        wpx = lambda m: max(1, int(round(m * PPM * SS)))
        for k, e, pts, no in feats:
            if k == "g" and len(pts) > 2:
                d.polygon(P(pts), fill=GREEN)
        for k, e, pts, no in feats:
            if k == "gi" and len(pts) > 2:
                d.polygon(P(pts), fill=BG)
        widths = {"primary": 11, "secondary": 10, "tertiary": 8, "residential": 6, "living_street": 5,
                  "pedestrian": 5, "unclassified": 6, "secondary_link": 6, "tertiary_link": 6}
        for k, e, pts, no in feats:
            if k == "h":
                d.line(P(pts), fill=STREET, width=wpx(widths.get(e.split("|")[0], 5)), joint="curve")
        for k, e, pts, no in feats:
            if k == "w" and e.startswith("river"):
                d.line(P(pts), fill=RIVER_EDGE, width=wpx(31), joint="curve")
                d.line(P(pts), fill=RIVER, width=wpx(28), joint="curve")
            elif k == "w" and e.startswith("stream"):
                d.line(P(pts), fill=RIVER, width=wpx(3), joint="curve")
        for k, e, pts, no in feats:
            if k == "W" and len(pts) > 2:
                d.polygon(P(pts), fill=RIVER)
        for k, e, pts, no in feats:
            parts = e.split("|")
            if k == "h" and len(parts) > 1 and parts[1] == "B":
                d.line(P(bridge_span(pts)), fill=BRIDGE, width=wpx(widths.get(parts[0], 5) + 2))
        for k, e, pts, no in feats:
            if k == "b" and len(pts) > 2 and no not in skip:
                d.polygon(P(pts), fill=WORSHIP if e else BUILD)
                d.line(P(pts), fill=WORSHIP_LINE if e else BUILD_LINE, width=outline * SS, joint="curve")
        for k, e, pts, no in feats:
            if k == "bi" and len(pts) > 2 and not any(_inside(pts[0], g) for g in gone):
                d.polygon(P(pts), fill=COURT)
                d.line(P(pts), fill=BUILD_LINE, width=outline * SS, joint="curve")
        self.base = im.resize((WW, WH), Image.LANCZOS)
        del im, d

        core = Image.new("L", (WW * SS, WH * SS), 0)
        dc = ImageDraw.Draw(core)
        for pts in quay:
            dc.line(P(pts), fill=255, width=wpx(5), joint="curve")
            for p in P(pts):
                r = wpx(5) / 2
                dc.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=255)
        core = core.resize((WW, WH), Image.LANCZOS)
        halo = Image.new("L", (WW, WH), 0)
        dh = ImageDraw.Draw(halo)
        for pts in quay:
            dh.line([(wx(x), wy(y)) for x, y in pts], fill=255, width=int(22 * PPM), joint="curve")
        halo = halo.filter(ImageFilter.GaussianBlur(13 * PPM / 1.36))
        m = np.maximum(np.asarray(core, dtype=np.float32), np.asarray(halo, dtype=np.float32) * 0.6)
        self.mask = Image.fromarray(m.astype(np.uint8), "L")
        self.lit = self.base.copy()
        self.lit.paste(Image.new("RGB", (WW, WH), WARM), (0, 0), self.mask)

    def wx(self, ux):
        return (ux - self.ux0) * self.ppu

    def wy(self, uy):
        return (self.uy1 - uy) * MY * self.ppm

    def box(self, f):
        """Ausschnitt des Rasters, den das Bild f zeigt."""
        bx0 = self.wx(f.cx) - (W / 2) / f.s * self.ppm
        by0 = self.wy(f.cy) - (H / 2) / f.s * self.ppm
        return (bx0, by0, bx0 + W / f.s * self.ppm, by0 + H / f.s * self.ppm)

    def covers(self, box):
        return box[0] >= 0 and box[1] >= 0 and box[2] <= self.ww and box[3] <= self.wh

    def build_crowd(self, world):
        m = Image.new("L", (self.ww * 2, self.wh * 2), 0)
        d = ImageDraw.Draw(m)
        for ux, off, rm, val in world.crowd_points():
            if not self.ux0 - 5 < ux < self.ux1 + 5:
                continue
            x, y = self.wx(ux) * 2, self.wy(world.quay_y(ux) + off / MY) * 2
            r = rm * self.ppm * 2
            d.ellipse([x - r, y - r, x + r, y + r], fill=val)
        self.crowd = m.resize((self.ww, self.wh), Image.LANCZOS)


SEA, LAND_FAR, COAST_LINE = (7, 13, 25), (27, 37, 55), (70, 98, 136)   # Europa-Ansicht; nah an der Stadt hat Land die Farbe des Kartengrunds
COAST = os.path.join(ROOT, "data", "europa-kueste.txt")
BORDERS_1914 = os.path.join(ROOT, "data", "grenzen-1914.txt")     # Staaten von 1914: Name;Laenge,Breite,... je Flaeche
BORDER_LINE = (58, 76, 106)
LON0, LAT0 = 18.4050, 43.8530                          # Ursprung der Dateneinheiten


def lonlat(lon, lat):
    """Laenge/Breite -> Dateneinheiten (dieselbe Projektion wie die Stadtkarte)."""
    return (lon - LON0) * 1e5, (lat - LAT0) * 1e5


class GeoRaster:
    """Kuestenlinien (GSHHG) fuer die Einordnung: Europa oder Balkan, in Dateneinheiten."""

    def __init__(self, tag, box, px_per_deg, regions=()):
        (lo0, la0, lo1, la1) = box
        self.ux0, self.uy1 = lonlat(lo0, la1)
        self.ppu = px_per_deg / 1e5
        self.ppm = self.ppu / MX
        self.ww, self.wh = int((lo1 - lo0) * px_per_deg), int((la1 - la0) * 1e5 * MY * self.ppm)
        land = Image.new("L", (self.ww * 2, self.wh * 2), 0)
        edge = Image.new("L", (self.ww * 2, self.wh * 2), 0)
        d, de = ImageDraw.Draw(land), ImageDraw.Draw(edge)
        for kind, fill in (("L", 255), ("S", 0)):
            for ln in open(COAST, encoding="utf-8"):
                if not ln.startswith(tag + kind + ";"):
                    continue
                v = [float(a) for a in ln.split(";")[1].split(",")]
                pts = [((lonlat(v[i], 0)[0] - self.ux0) * self.ppu * 2, (self.uy1 - lonlat(0, v[i + 1])[1]) * MY * self.ppm * 2) for i in range(0, len(v), 2)]
                if len(pts) > 2:
                    d.polygon(pts, fill=fill)
                    de.line(pts + pts[:1], fill=255, width=3)
        self.land = land.resize((self.ww, self.wh), Image.LANCZOS)
        self.edge = edge.resize((self.ww, self.wh), Image.LANCZOS)
        self.regions, self.border = {}, None
        if regions and os.path.exists(BORDERS_1914):          # Staaten von 1914, an der Kueste auf GSHHG beschnitten
            masks = {n: Image.new("L", (self.ww * 2, self.wh * 2), 0) for n in regions}
            bl = Image.new("L", (self.ww * 2, self.wh * 2), 0)
            for ln in open(BORDERS_1914, encoding="utf-8"):
                if ln.startswith("#") or ";" not in ln:
                    continue
                name, co = ln.strip().split(";")[:2]
                v = [float(a) for a in co.split(",")]
                pts = [((lonlat(v[i], 0)[0] - self.ux0) * self.ppu * 2, (self.uy1 - lonlat(0, v[i + 1])[1]) * MY * self.ppm * 2) for i in range(0, len(v), 2)]
                if len(pts) < 3:
                    continue
                if name in masks:
                    ImageDraw.Draw(masks[name]).polygon(pts, fill=255)
                ImageDraw.Draw(bl).line(pts + pts[:1], fill=255, width=3)
            for n, m in masks.items():
                self.regions[n] = ImageChops.multiply(m.resize((self.ww, self.wh), Image.LANCZOS).filter(ImageFilter.MaxFilter(5)), self.land)   # 2 px weiter: Kuestensaum
            self.border = ImageChops.multiply(bl.resize((self.ww, self.wh), Image.LANCZOS), self.land)

    def wx(self, ux):
        return (ux - self.ux0) * self.ppu

    def wy(self, uy):
        return (self.uy1 - uy) * MY * self.ppm

    box = Raster.box
    covers = Raster.covers


def sample(img, box, fill):
    """Wie Image.resize(box=...), aber der Ausschnitt darf ueber den Bildrand hinausragen (dort: fill)."""
    x0, y0, x1, y1 = box
    ix0, iy0, ix1, iy1 = max(x0, 0.0), max(y0, 0.0), min(x1, float(img.width)), min(y1, float(img.height))
    out = Image.new(img.mode, (W, H), fill)
    if ix1 - ix0 < 0.01 or iy1 - iy0 < 0.01:
        return out
    sx, sy = W / (x1 - x0), H / (y1 - y0)
    px0, py0, px1, py1 = (ix0 - x0) * sx, (iy0 - y0) * sy, (ix1 - x0) * sx, (iy1 - y0) * sy
    a, b, c, e = int(math.floor(px0)), int(math.floor(py0)), int(math.ceil(px1)), int(math.ceil(py1))
    if c <= a or e <= b:
        return out
    # Ausschnitt so erweitern, dass er genau auf das ganzzahlige Zielrechteck faellt
    bx0, by0, bx1, by1 = x0 + a / sx, y0 + b / sy, x0 + c / sx, y0 + e / sy
    if bx0 < 0 or by0 < 0 or bx1 > img.width or by1 > img.height:
        bx0, by0, bx1, by1 = ix0, iy0, ix1, iy1
    out.paste(img.resize((c - a, e - b), Image.LANCZOS, box=(bx0, by0, bx1, by1)), (a, b))
    return out


DETAIL_BOX = (2185, 2585, 380, 590)                    # hochaufgeloester Ausschnitt um die Lateinerbruecke (Kapitel 5 und 6)
DETAIL_PPU = 16.0
DETAIL_W = (240.0, 300.0)                              # Bildbreite: darunter nur Detailraster, darueber nur Hauptraster


class World:
    """Statische Karte (dunkel und mit leuchtender Uferstrasse) und die Mittellinie der Uferstrasse."""

    def __init__(self, path=DATA, skip_path=SKIP_1912, detail=False, geo=False, regions=()):
        feats = load(path)
        skip = set()
        if skip_path and os.path.exists(skip_path):
            for ln in open(skip_path, encoding="utf-8"):
                p = ln.strip().split(";")
                if len(p) > 1 and p[1] == "unbebaut":
                    skip.add(int(p[0]))
        gone = [pts for k, e, pts, no in feats if k == "b" and no in skip]
        self.removed = len(gone)
        quay = [pts for k, e, pts, no in feats if k == "h" and e.endswith("Obala Kulina bana")]
        self.main = Raster(feats, skip, gone, quay, UX0, UX1, UY0, UY1, 2.4, 1)
        box = detail if isinstance(detail, tuple) else DETAIL_BOX
        self.detail = Raster(feats, skip, gone, quay, *box, DETAIL_PPU, 2) if detail else None
        # Einordnung: Balkan (fein) vor Europa (grob); das erste Raster, das den Bildausschnitt deckt, wird benutzt
        self.geo = [GeoRaster("B", (12, 39.5, 25, 48.5), 330, regions), GeoRaster("E", (-13, 28, 56, 64), 80, regions)] if geo else []

        self._quay_segs = quay
        self._river = [pts for k, e, pts, no in feats if k == "w" and e.startswith("river")]
        # Mittellinie: bei zwei Fahrspuren die Mitte zwischen der noerdlichsten und der suedlichsten Spur an jedem x
        segs = [(a, b) for pts in quay for a, b in zip(pts, pts[1:]) if a[0] != b[0]]
        x_lo = min(min(a[0], b[0]) for a, b in segs)
        x_hi = max(max(a[0], b[0]) for a, b in segs)
        qx = np.arange(x_lo, x_hi + 0.5, 1.0)
        qy = np.full(len(qx), np.nan)
        for j, x in enumerate(qx):
            ys = [a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) for a, b in segs
                  if min(a[0], b[0]) <= x <= max(a[0], b[0])]
            if ys:
                qy[j] = (min(ys) + max(ys)) / 2
        ok = ~np.isnan(qy)
        self.qx, self.qy = qx, np.interp(qx, qx[ok], qy[ok])
        self.qs = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(self.qx) * MX, np.diff(self.qy) * MY))])

    def crowd_points(self, x0=1500, x1=2880, n=2400, seed=1914):
        """Zuschauer am Strassenrand als feine Punkte (nur Andeutung, keine Daten): (x, Versatz m, Radius m, Helligkeit)."""
        if not hasattr(self, "_crowd"):
            rnd = np.random.default_rng(seed)
            self._crowd = []
            for _ in range(n):
                ux = rnd.uniform(x0, x1)
                off = rnd.uniform(6.6, 9.4) if rnd.random() < 0.6 else -rnd.uniform(6.4, 8.2)     # Meter; + Nord, - Fluss
                rm, val = rnd.uniform(0.55, 0.95), int(rnd.uniform(120, 230))
                if off > 0 and any(a - 0.5 <= ux <= b + 0.5 for a, b in MOUTHS):
                    continue
                if off < 0:                              # Flussseite: niemand steht im Wasser (Flussband 31 m breit)
                    room = self.river_gap(ux) - rm - 0.4     # so weit von der Strassenmitte ist noch Ufer
                    if room < 3.2:                           # kein Platz neben der Fahrbahn: hier steht niemand
                        continue
                    off = -(room - (-off - 6.4) / 1.8 * min(1.2, room - 3.2))
                self._crowd.append((ux, off, rm, val))
        return self._crowd

    def river_gap(self, ux):
        """Abstand (Meter) von der Mittellinie der Uferstrasse bis zum Rand des gezeichneten Flusses, suedlich von x."""
        px, py = ux * MX, self.quay_y(ux) * MY
        best = 1e9
        for pts in self._river:
            q = np.array(pts, dtype=float) * (MX, MY)
            a, b = q[:-1], q[1:]
            ab = b - a
            t = np.clip(((px - a[:, 0]) * ab[:, 0] + (py - a[:, 1]) * ab[:, 1]) / np.maximum((ab ** 2).sum(axis=1), 1e-9), 0, 1)
            c = a + ab * t[:, None]
            best = min(best, float(np.hypot(c[:, 0] - px, c[:, 1] - py).min()))
        return best - 15.5

    def quay_y(self, ux):
        return float(np.interp(ux, self.qx, self.qy))

    def s_of_x(self, ux):
        """Bogenlaenge (Meter ab dem Westende der Uferstrasse) zu einem x."""
        return float(np.interp(ux, self.qx, self.qs))

    def along(self, s):
        """Punkt auf der Mittellinie bei Bogenlaenge s (Meter)."""
        return float(np.interp(s, self.qs, self.qx)), float(np.interp(s, self.qs, self.qy))


# ------------------------------------------------------------------ Hilfen
def smooth(a, b, t):
    if t <= a:
        return 0.0
    if t >= b:
        return 1.0
    x = (t - a) / (b - a)
    return x * x * (3 - 2 * x)


def smoother(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * x * (x * (x * 6 - 15) + 10)


def ease_out_back(x):
    x = max(0.0, min(1.0, x))
    return 1 + 2.70158 * (x - 1) ** 3 + 1.70158 * (x - 1) ** 2


def window(t, a, b, fade=0.3):
    """1 zwischen a und b, mit weichem Ein- und Ausblenden."""
    return smooth(a, a + fade, t) * (1 - smooth(b - fade, b, t))


def cam_path(keys, t):
    """Kamera aus Schluesselbildern [(t, cx, cy, breite)], weich (Smootherstep) und im Zoom logarithmisch.
    Zwei Schluesselbilder mit derselben Zeit ergeben einen harten Schnitt."""
    if t <= keys[0][0]:
        return keys[0][1:]
    for (t0, x0, y0, w0), (t1, x1, y1, w1) in zip(keys, keys[1:]):
        if t1 <= t0:                                       # zwei Schluesselbilder zur selben Zeit = harter Schnitt
            continue
        if t <= t1:
            k = smoother((t - t0) / (t1 - t0))
            wd = math.exp(math.log(w0) + (math.log(w1) - math.log(w0)) * k)
            if max(w0, w1) > 8 * min(w0, w1):              # grosser Zoom: Mitte wandert mit der Bildbreite, das nahe Ziel bleibt im Bild
                k = (wd - w0) / (w1 - w0)
            return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k, wd
    return keys[-1][1:]


_fonts = {}


class Path:
    """Linienzug in Dateneinheiten, nach Metern parametrisiert."""

    def __init__(self, pts):
        self.x = np.array([p[0] for p in pts], dtype=float)
        self.y = np.array([p[1] for p in pts], dtype=float)
        self.s = np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(self.x) * MX, np.diff(self.y) * MY))])
        self.len = float(self.s[-1])

    def at(self, d):
        return float(np.interp(d, self.s, self.x)), float(np.interp(d, self.s, self.y))


def keys(table, t, blur=0.6):
    """Wert aus Stuetzpunkten [(t, wert)], ueber +-blur Sekunden geglaettet (kein Rucken an den Stuetzpunkten)."""
    return float(np.mean(np.interp(np.linspace(t - blur, t + blur, 9), [p[0] for p in table], [p[1] for p in table])))


def font(name, size):
    key = (name, int(size))
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(INTER + name, int(size))
    return _fonts[key]


K = 4  # Ueberabtastung der beweglichen Elemente (Subpixel-genau, kein Ruckeln)
_vig = None


def vignette():
    global _vig
    if _vig is None:
        yy, xx = np.mgrid[0:H, 0:W]
        dd = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
        a = np.clip((dd - 0.62) / 0.8, 0, 1) ** 1.6 * 180
        band = np.clip((yy - (H - 240)) / 240, 0, 1) ** 1.3 * 150      # dunkler Streifen fuer Untertitel
        arr = np.zeros((H, W, 4), dtype=np.uint8)
        arr[..., :3] = (4, 7, 13)
        arr[..., 3] = np.clip(a + band, 0, 235).astype(np.uint8)
        _vig = from_logical(arr, "RGBA")
    return _vig


class Frame:
    """Ein Bild in Arbeit: Projektion und Zeichenbefehle. Alle Positionen in Dateneinheiten."""

    def __init__(self, scene, world, t, collect=None):
        self.scene, self.world, self.t, self.col = scene, world, t, collect
        self.cx, self.cy, self.cw = scene.camera(t)
        self.s = W / (self.cw * MX)                        # Bildpixel je Meter
        self.z = (REF_W / self.cw) ** 0.72                 # Punktgroesse folgt dem Zoom nur gedaempft
        self.img = None
        self.over = None

    # -- Projektion
    def scr(self, ux, uy):
        return W / 2 + (ux - self.cx) * MX * self.s, H / 2 - (uy - self.cy) * MY * self.s

    def quay(self, ux, off=0.0):
        return self.scr(ux, self.world.quay_y(ux) + off)

    def along(self, s_m, off_m=0.0):
        ux, uy = self.world.along(s_m)
        return self.scr(ux, uy + off_m / MY)

    # -- Karte
    def _map(self, r):
        w, sc = self.world, self.scene
        box = r.box(self)
        head = sc.light(self.t)                            # None = ganz hell, sonst x bis zu dem die Strasse leuchtet
        if head is None:
            fr = r.lit.resize((W, H), Image.LANCZOS, box=box)
        else:
            fr = r.base.resize((W, H), Image.LANCZOS, box=box)
            if head > -1e8:
                m = np.asarray(r.mask.resize((W, H), Image.LANCZOS, box=box), dtype=np.float32)
                ux = self.cx + (np.arange(m.shape[1]) * (W / m.shape[1]) - W / 2) / self.s / MX
                ramp = np.clip((head - ux) / 110.0, 0, 1)
                ramp = ramp * ramp * (3 - 2 * ramp)
                fr.paste(Image.new("RGB", (W, H), WARM), (0, 0), Image.fromarray((m * ramp[None, :]).astype(np.uint8), "L"))
        g = sc.glow(self.t)
        if g < 0.999:
            fr = Image.blend(r.base.resize((W, H), Image.LANCZOS, box=box), fr, g)
        ca = sc.crowd(self.t)
        if ca > 0.01:
            if not hasattr(r, "crowd"):
                r.build_crowd(w)
            m = r.crowd.resize((W, H), Image.LANCZOS, box=box).point(lambda v: int(v * 0.5 * ca))
            fr.paste(Image.new("RGB", (W, H), (214, 222, 236)), (0, 0), m)
        return fr

    def _geo(self):
        """Ansicht weit ueber der Stadt: Kuesten, darauf die Stadtkarte als kleiner werdender Ausschnitt."""
        w = self.world
        g = next((g for g in w.geo if g.covers(g.box(self))), w.geo[-1])
        k = smooth(math.log(4000), math.log(120000), math.log(self.cw))          # Land hebt sich erst in der Ferne ab
        land = tuple(int(a + (b - a) * k) for a, b in zip(BG, LAND_FAR))
        fr = Image.new("RGB", (W, H), SEA)
        fr.paste(Image.new("RGB", (W, H), land), (0, 0), sample(g.land, g.box(self), 0))
        if g.border is not None:
            sc = self.scene
            for name, colr, a in sc.regions(self.t):
                if a > 0.01 and name in g.regions:
                    fr.paste(Image.new("RGB", (W, H), colr), (0, 0), sample(g.regions[name], g.box(self), 0).point(lambda v, a=a: int(v * a)))
            b = sc.borders(self.t)
            if b > 0.01:
                fr.paste(Image.new("RGB", (W, H), BORDER_LINE), (0, 0), sample(g.border, g.box(self), 0).point(lambda v: int(v * b)))
        fr.paste(Image.new("RGB", (W, H), COAST_LINE), (0, 0), sample(g.edge, g.box(self), 0).point(lambda v: int(v * 0.8)))
        r = w.main
        x0, y0 = self.scr(UX0, UY1)
        x1, y1 = self.scr(UX1, UY0)
        a = 1 - smooth(math.log(3000), math.log(40000), math.log(self.cw))
        if a > 0.01 and x1 - x0 >= 2 and y1 - y0 >= 2:
            fr2 = sample(r.lit, r.box(self), BG)
            m = Image.new("L", (W, H), 0)                    # weicher Rand, damit kein Rechteck stehen bleibt
            e = min(x1 - x0, y1 - y0) * 0.16
            if x0 > 0 or y0 > 0 or x1 < W or y1 < H:
                ImageDraw.Draw(m).rectangle([x0 + e, y0 + e, x1 - e, y1 - e], fill=int(255 * a))
                m = m.filter(ImageFilter.GaussianBlur(max(1.0, e * 0.6)))
            else:
                m = Image.new("L", (W, H), int(255 * a))
            fr.paste(fr2, (0, 0), m)
        return fr

    def map(self):
        w, sc = self.world, self.scene
        if w.geo and not w.main.covers(w.main.box(self)):
            self.img = self._geo().convert("RGBA")
            return
        k = 0.0
        if w.detail is not None and self.cw < DETAIL_W[1] and w.detail.covers(w.detail.box(self)):
            k = 1 - smooth(DETAIL_W[0], DETAIL_W[1], self.cw)
        if k >= 1:
            fr = self._map(w.detail)
        elif k <= 0:
            fr = self._map(w.main)
        else:
            fr = Image.blend(self._map(w.main), self._map(w.detail), k)
        c = sc.city(self.t)
        if c < 0.999:                                       # Stadt ausgeblendet: nur die leuchtende Linie auf dunklem Grund
            r = w.detail if k >= 1 else w.main
            only = Image.new("RGB", (W, H), BG)
            m = r.mask.resize((W, H), Image.LANCZOS, box=r.box(self))
            u = sc.line_in(self.t) if hasattr(sc, "line_in") else 1.0
            if u < 0.999:                                   # die Linie zieht sich von links nach rechts ins Bild (weiche Kante)
                edge = 320.0
                ma = np.asarray(m, dtype=np.float32)
                ramp = np.clip(((W + edge) * u - np.arange(ma.shape[1]) * (W / ma.shape[1])) / edge, 0.0, 1.0)
                m = Image.fromarray((ma * ramp[None, :]).astype(np.uint8))
            only.paste(Image.new("RGB", (W, H), WARM), (0, 0), m)
            fr = Image.blend(only, fr, c)
        self.img = fr.convert("RGBA")

    # -- Flaechige Elemente, subpixelgenau
    def patch(self, cx, cy, half, fn):
        half = int(math.ceil(half)) + 2
        ix, iy = int(math.floor(cx)) - half, int(math.floor(cy)) - half
        n = 2 * half + 1
        x0, y0, x1, y1 = max(ix, 0), max(iy, 0), min(ix + n, W), min(iy + n, H)
        if x1 <= x0 or y1 <= y0:
            return
        big = Image.new("RGBA", (n * K, n * K), (0, 0, 0, 0))
        fn(ImageDraw.Draw(big), (cx - ix) * K, (cy - iy) * K, K)
        self.img.alpha_composite(big.reduce(K).crop((x0 - ix, y0 - iy, x1 - ix, y1 - iy)), (x0, y0))

    def disc(self, x, y, r, fill, alpha=255):
        self.patch(x, y, r, lambda d, a, b, k: d.ellipse([a - r * k, b - r * k, a + r * k, b + r * k], fill=fill + (int(alpha),)))

    def ring(self, x, y, r, width, color, alpha):
        if alpha < 2 or r < 1:
            return
        wd = max(1, int(round(width * K)))
        self.patch(x, y, r + width, lambda d, a, b, k: d.ellipse([a - r * k, b - r * k, a + r * k, b + r * k],
                                                                  outline=color + (int(alpha),), width=wd))

    def glow(self, x, y, r, color, alpha):
        if alpha < 1:
            return
        r = max(3.0, r)
        q = QS                                              # in echten Pixeln rechnen
        x, y, r, WP, HP = x * q, y * q, r * q, W * q, H * q
        n = int(math.ceil(r)) + 1
        ix, iy = int(math.floor(x)), int(math.floor(y))
        x0, y0 = ix - n, iy - n
        bx0, by0, bx1, by1 = max(x0, 0), max(y0, 0), min(x0 + 2 * n + 1, WP), min(y0 + 2 * n + 1, HP)
        if bx1 <= bx0 or by1 <= by0:
            return
        yy, xx = np.mgrid[-n:n + 1, -n:n + 1].astype(np.float32)
        dd = np.sqrt((xx - (x - ix)) ** 2 + (yy - (y - iy)) ** 2) / r
        arr = np.zeros((2 * n + 1, 2 * n + 1, 4), dtype=np.uint8)
        arr[..., :3] = color
        arr[..., 3] = (np.clip(1 - dd, 0, 1) ** 2.2 * alpha).astype(np.uint8)
        self.img.alpha_composite(Image.fromarray(arr, "RGBA").crop(tuple(v if q == 1 else v / q for v in (bx0 - x0, by0 - y0, bx1 - x0, by1 - y0))), (bx0, by0) if q == 1 else (bx0 / q, by0 / q))

    def note_dot(self, name, x, y, r):
        if self.col is not None and -r < x < W + r and -r < y < H + r:
            self.col["dots"].append((name, x, y, r))

    def man(self, i, x, y, k=1.0, color=AMBER, alpha=1.0, halo=1.0, number=True, scale=1.0):
        """Nummerierter Punkt eines Attentaeters. k = Aufplopp-Faktor, scale = Hervorhebung."""
        z = self.z * scale
        r = 14.5 * z * k
        if r < 0.5 or alpha <= 0.01:
            return
        self.note_dot("Punkt %d" % (i + 1), x, y, 17 * z)
        self.glow(x, y, 44 * z, color, 70 * halo * alpha)
        fs = 17 * z
        na = min(1.0, max(0.0, (fs - 8.5) / 2.5)) * alpha if number else 0.0

        def fn(d, a, b, kk):
            ro = r + 2.5 * z
            d.ellipse([a - ro * kk, b - ro * kk, a + ro * kk, b + ro * kk], fill=INK + (int(255 * alpha),))
            d.ellipse([a - r * kk, b - r * kk, a + r * kk, b + r * kk], fill=color + (int(255 * alpha),))
            if k > 0.6 and na > 0:
                d.text((a, b + 0.5 * kk), str(i + 1), font=font("Inter-Bold.otf", max(8, int(round(fs * kk)))),
                       fill=INK + (int(255 * na),), anchor="mm")
        self.patch(x, y, r + 3 * z, fn)

    def car(self, i, x, y, alpha=1.0, ang=None):
        """Wagen i der Kolonne (0 = erster). Der dritte ist groesser und traegt einen Ring.
        ang = Fahrtrichtung im Bild (Bogenmass): dann laengliche Form statt Punkt."""
        if x < -40 or x > W + 40 or alpha <= 0.01:
            return
        z = self.z
        the_car = i == ARCHDUKE
        r = (7.5 if the_car else 5.6) * z
        self.note_dot("Wagen %d" % (i + 1), x, y, (16.5 if the_car else 7.8) * z)
        self.glow(x, y, 24 * z, CAR, 70 * alpha)
        if ang is None:
            self.disc(x, y, r + 2.2 * z, INK, 255 * alpha)
            self.disc(x, y, r, CAR, 255 * alpha)
        else:
            hl, rw = 0.95 * r, 0.78 * r                      # halbe Laenge bis zur Kappenmitte, halbe Breite
            ux, uy = math.cos(ang), math.sin(ang)

            def fn(d, a, b, k):
                for rr, colr in ((rw + 2.2 * z, INK), (rw, CAR)):
                    p0, p1 = (a - ux * hl * k, b - uy * hl * k), (a + ux * hl * k, b + uy * hl * k)
                    d.line([p0, p1], fill=colr + (int(255 * alpha),), width=max(1, int(round(2 * rr * k))))
                    for q in (p0, p1):
                        d.ellipse([q[0] - rr * k, q[1] - rr * k, q[0] + rr * k, q[1] + rr * k], fill=colr + (int(255 * alpha),))
            self.patch(x, y, hl + rw + 3 * z, fn)
        if the_car:
            self.ring(x, y, 14.5 * z, 2.0 * z, CAR, 245 * alpha)

    def quay_angle(self, s_m):
        """Richtung der Uferstrasse im Bild bei Bogenlaenge s_m."""
        x0, y0 = self.along(s_m - 2.0)
        x1, y1 = self.along(s_m + 2.0)
        return math.atan2(y1 - y0, x1 - x0)

    def motorcade(self, head_s, alpha=1.0, n=6, reverse=False):
        """Kolonne entlang der Uferstrasse; head_s = Bogenlaenge des ersten Wagens. reverse = Fahrt nach Westen."""
        out = []
        for i in range(n):
            s = head_s + (i if reverse else -i) * CAR_GAP_M
            x, y = self.along(s)
            self.car(i, x, y, alpha, self.quay_angle(s))
            out.append((x, y))
        return out

    # -- Linien (Route usw.) auf einer 2-fach ueberabgetasteten Ebene
    def line(self, pts_units, color, width=4.0, alpha=1.0, dash=None, arrow=False, until=1.0):
        """Linienzug in Dateneinheiten. dash = (Strich, Luecke) in Bildpixeln. until = gezeichneter Anteil (0..1)."""
        if alpha <= 0.01 or until <= 0:
            return
        if os.environ.get("LINELOG") and 0.03 < until < 0.97 and alpha > 0.3:      # fuer die Geraeuschspur: wann eine Linie gezogen wird
            with open(os.environ["LINELOG"], "a") as fh:
                fh.write("%.3f\t%.3f\n" % (self.t, until))
        if self.over is None:
            self.over = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(self.over)
        p = [self.scr(*u) for u in pts_units]
        seg = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(p, p[1:])]
        total = sum(seg) * until
        col = color + (int(255 * alpha),)
        wd = max(1, int(round(width * 2)))

        def piece(s0, s1):
            pts, acc = [], 0.0
            for (a, b), L in zip(zip(p, p[1:]), seg):
                if L <= 0:
                    continue
                lo, hi = max(s0, acc), min(s1, acc + L)
                if lo < hi:
                    for s in (lo, hi):
                        k = (s - acc) / L
                        q = ((a[0] + (b[0] - a[0]) * k) * 2, (a[1] + (b[1] - a[1]) * k) * 2)
                        if not pts or pts[-1] != q:
                            pts.append(q)
                acc += L
            if len(pts) > 1:
                d.line(pts, fill=col, width=wd, joint="curve")
                for q in (pts[0], pts[-1]):
                    d.ellipse([q[0] - wd / 2, q[1] - wd / 2, q[0] + wd / 2, q[1] + wd / 2], fill=col)
            return pts
        end = total - (width * 2.2 if arrow else 0)
        if dash:
            # Striche haengen an der Karte, nicht am Bildschirm (kein Wandern beim Zoomen), und laufen langsam in Fahrtrichtung.
            ulen = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(pts_units, pts_units[1:])) or 1.0
            k = sum(seg) / ulen                                   # Bildpixel je Karteneinheit
            per_u = 16.0 * 2 ** round(math.log2(max(1e-9, (dash[0] + dash[1]) / k / 16.0)))
            per = per_u * k
            on = per * dash[0] / (dash[0] + dash[1])
            s = ((self.t * 0.45) % 1.0) * per - per
            last = None
            while s < end:
                if s + on > 0:
                    last = piece(max(s, 0.0), min(s + on, end)) or last
                s += per
        else:
            last = piece(0.0, max(end, 0.01))
        if arrow and total > width * 3:
            tip = piece(total - 0.02, total)                 # nur fuer die Richtung
            a = piece(total - width * 3.2, total - width * 3.1)
            if tip and a:
                tx, ty = tip[-1]
                ax, ay = a[0]
                L = math.hypot(tx - ax, ty - ay) or 1
                nx, ny = (ty - ay) / L, -(tx - ax) / L
                hw = width * 2 * 1.5
                d.polygon([(tx, ty), (ax + nx * hw, ay + ny * hw), (ax - nx * hw, ay - ny * hw)], fill=col)

    def flush_lines(self):
        if self.over is not None:
            self.img.alpha_composite(self.over.reduce(2))
            self.over = None

    # -- Text
    def text(self, name, xy, text, fnt, fill, alpha=1.0, spacing=0.0, anchor="l", shadow=True, check=True):
        """Text mit Laufweite; xy = linke/mittlere/rechte Grundposition (oben). Wird fuer die Pruefung vermerkt."""
        if alpha <= 0.01:
            return None
        d = ImageDraw.Draw(self.img)
        ws = [d.textlength(c, font=fnt) for c in text]
        total = sum(ws) + spacing * (len(text) - 1)
        x, y = xy
        if anchor == "m":
            x -= total / 2
        elif anchor == "r":
            x -= total
        x, y = round(x), round(y)
        bb = d.textbbox((0, y), text, font=fnt)
        box = (x, bb[1], x + total, bb[3])
        a = int(255 * alpha)
        xx = x
        for c, w in zip(text, ws):
            if shadow:
                d.text((xx + 1.5, y + 1.5), c, font=fnt, fill=(4, 7, 13, int(200 * alpha)))
            d.text((xx, y), c, font=fnt, fill=fill + (a,))
            xx += w + spacing
        if check and self.col is not None and alpha > 0.05:
            self.col["texts"].append((name, box))
        return box


def card(f, name, cx, top, lines, alpha=1.0, pad=(18, 12), fill=(10, 15, 25), border=(52, 66, 90)):
    """Kleine Tafel mit zentrierten Zeilen [(Text, Schrift, Farbe, Laufweite)]. cx = Mitte, top = Oberkante."""
    if alpha <= 0.01:
        return None
    if os.environ.get("CARDLOG"):                           # fuer die Geraeuschspur: wann welche Tafel zu sehen ist
        with open(os.environ["CARDLOG"], "a") as fh:
            fh.write("%s\t%.3f\t%.3f\n" % (name, f.t, alpha))
    top = top + 12 * (1 - alpha) ** 2                       # gleitet beim Einblenden leicht nach oben
    d = ImageDraw.Draw(f.img)
    sizes = []
    for text, fnt, colr, sp in lines:
        wtot = sum(d.textlength(c, font=fnt) for c in text) + sp * (len(text) - 1)
        asc, desc = fnt.getmetrics()
        sizes.append((wtot, asc + desc))
    wd = max(s[0] for s in sizes) + 2 * pad[0]
    ht = sum(s[1] for s in sizes) + 6 * (len(lines) - 1) + 2 * pad[1]
    x0 = min(max(cx - wd / 2, MARGIN + 4), W - MARGIN - 4 - wd)
    box = (round(x0), round(top), round(x0 + wd), round(top + ht))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rounded_rectangle(box, radius=10, fill=fill + (int(225 * alpha),), outline=border + (int(255 * alpha),), width=2)
    f.img.alpha_composite(lay)
    y = top + pad[1]
    for (text, fnt, colr, sp), (wtot, hh) in zip(lines, sizes):
        f.text(name + "#z", ((box[0] + box[2]) / 2, y), text, fnt, colr, alpha, sp, "m", shadow=False, check=False)
        y += hh + 6
    if f.col is not None and alpha > 0.05:
        f.col["texts"].append((name, box))
    return box


def counter(f, states, alpha=1.0, title="", title_alpha=0.0):
    """Sechs kleine Punkte oben links: states = [(Farbe, Deckkraft)] je Mann. Zeigt, wie viele Chancen offen sind."""
    if alpha <= 0.01:
        return
    x0, y0, dx, r = 96, 96, 34, 10
    lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, (colr, a) in enumerate(states):
        cx, cy = (x0 + i * dx) * 2, y0 * 2
        d.ellipse([cx - 2 * r - 5, cy - 2 * r - 5, cx + 2 * r + 5, cy + 2 * r + 5], fill=INK + (int(255 * alpha * min(1, a * 3)),))
        d.ellipse([cx - 2 * r, cy - 2 * r, cx + 2 * r, cy + 2 * r], outline=GREY + (int(255 * alpha),), width=3)
        if a > 0.01:
            d.ellipse([cx - 2 * r, cy - 2 * r, cx + 2 * r, cy + 2 * r], fill=colr + (int(255 * alpha * a),))
    f.img.alpha_composite(lay.reduce(2))
    if f.col is not None:
        f.col["texts"].append(("Zaehler", (x0 - r - 3, y0 - r - 3, x0 + 5 * dx + r + 3, y0 + r + 3)))
    if False and title and title_alpha > 0.01:             # Titel unter den Punkten entfaellt (Rueckmeldung 12.12.2026)
        f.text("Zaehler-Titel", (x0 - r, y0 + 26), title, font("Inter-SemiBold.otf", 19), TEXT_DIM, alpha * title_alpha, 3, "l")


def label(f, name, x, y, text, fname, size, fill, alpha=1.0, spacing=0.0, anchor="m", check=True):
    """Beschriftung, die mit der Karte wandert: subpixelgenau (3-fach ueberabgetastet), damit sie nicht ruckelt.
    x, y = Bildposition der Mitte (anchor m), linken (l) oder rechten (r) Kante; y = vertikale Mitte."""
    if alpha <= 0.01:
        return None
    Q = 3
    fnt = font(fname, round(size * Q))
    ws = [fnt.getlength(c) for c in text]
    total = (sum(ws) + spacing * Q * (len(text) - 1)) / Q
    x0 = x - total / 2 if anchor == "m" else (x - total if anchor == "r" else x)
    hh = size * 1.3
    ix, iy = math.floor(x0) - 3, math.floor(y - hh / 2) - 3
    wd, ht = int(total) + 8, int(hh) + 8
    big = Image.new("RGBA", (wd * Q, ht * Q), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    for dx, dy, colr in ((1.5, 1.5, (4, 7, 13, int(210 * alpha))), (0, 0, fill + (int(255 * alpha),))):
        xx = (x0 - ix + dx) * Q
        for c, w_ in zip(text, ws):
            d.text((xx, (y - iy + dy) * Q), c, font=fnt, fill=colr, anchor="lm")
            xx += w_ + spacing * Q
    small = big.reduce(Q)
    bx0, by0, bx1, by1 = max(ix, 0), max(iy, 0), min(ix + wd, W), min(iy + ht, H)
    if bx1 > bx0 and by1 > by0:
        f.img.alpha_composite(small.crop((bx0 - ix, by0 - iy, bx1 - ix, by1 - iy)), (bx0, by0))
    box = (x0, y - size * 0.42, x0 + total, y + size * 0.42)
    if check and f.col is not None and alpha > 0.05:
        f.col["texts"].append((name, box))
    return box


def nix(*a, **k):
    """Platzhalter fuer gestrichene Einblendungen (Rueckmeldung 12.12.2026: Text, den der Sprecher ohnehin sagt, entfaellt)."""
    return (0, 0, 0, 0)


OSM_CREDIT = "Map data © OpenStreetMap contributors"


class Scene:
    """Basisklasse. Eine Szene legt Text, Zeitplan, Kamera und Zeichnung fest."""
    name = "szene"
    out = "ausgabe/szene.mp4"
    # Zeitplan: ALLE Zeitpunkte einer Szene stehen in ihrer Datei im Abschnitt "Zeitplan".
    WPS = 2.6                 # Platzhalter-Tempo: Woerter je Sekunde (156 pro Minute)
    LEAD, PAUSE, TAIL = 0.7, 0.4, 0.9
    CAP_FADE = 0.25
    FADE_IN = 0.0             # Aufblende aus Schwarz (nur Cold Open)
    FADE_OUT = 0.0            # Abblende nach Schwarz am Ende (nur letzte Szene)
    SCRIPT = []               # [(Text, Absatzende?)], \n fuer zweizeilige Untertitel
    CAPTION_TIMES = None      # [(Start, Ende)] aus der Sprachaufnahme; ersetzt das Platzhalter-Tempo
    # Sprachaufnahme: VOICE = [(Start, Ende)] je Untertitel in Sekunden der Gesamtaufnahme, AUDIO0 = Beginn der Szene
    # in der Aufnahme, LENGTH = Laenge der Szene. Daraus entstehen CAPTION_TIMES; DUR ist dann genau LENGTH.
    VOICE, AUDIO0, LENGTH = None, 0.0, None
    GEO = False               # Kuestenlinien Europas laden (Zoom hinaus zur Einordnung)
    WORDS = "woerter-fassung4.json"   # Wortzeiten der Aufnahme in audio/
    DETAIL = False            # hochaufgeloesten Ausschnitt um die Lateinerbruecke laden (Nahaufnahmen)
    SUBTITLES = False         # Sprechertext unten einblenden (seit 6.12.2026 aus; Untertitel liegen als .srt bei)
    HOLD = {}                 # {Untertitel-Index: zusaetzliche Sekunden Pause danach} fuer Bildereignisse ohne Text

    def __init__(self):
        self.CAPTIONS = []
        if self.VOICE:
            v = self.VOICE
            self.CAPTION_TIMES = [(max(0.0, a - self.AUDIO0 - 0.1),
                                   min(b - self.AUDIO0 + 0.35, (v[i + 1][0] - self.AUDIO0 - 0.14) if i + 1 < len(v) else 1e9))
                                  for i, (a, b) in enumerate(v)]
        t = self.LEAD
        for i, (text, end) in enumerate(self.SCRIPT):
            if self.CAPTION_TIMES:
                self.CAPTIONS.append((self.CAPTION_TIMES[i][0], self.CAPTION_TIMES[i][1], text))
                t = self.CAPTION_TIMES[i][1] + self.PAUSE
                continue
            dur = len(text.split()) / self.WPS
            self.CAPTIONS.append((t, t + dur, text))
            t += dur + (self.PAUSE if end else 0.0) + self.HOLD.get(i, 0.0)
        self.WORDT = None
        wf = os.path.join(ROOT, "audio", self.WORDS)
        if self.VOICE and os.path.exists(wf):               # Sprechzeit jedes Worts (szenenbezogen) fuer die Hervorhebung
            import json
            allw = json.load(open(wf, encoding="utf-8"))
            self.WORDT = []
            for (a, b), (_, _, text) in zip(self.VOICE, self.CAPTIONS):
                ww = [w[0] for w in allw if a - 0.05 <= w[0] <= b + 0.05] or [a]
                n = len(text.split())
                self.WORDT.append([ww[round(j * (len(ww) - 1) / max(1, n - 1))] - self.AUDIO0 for j in range(n)])
        self.DUR = math.ceil((t - self.PAUSE + self.TAIL) * FPS) / FPS
        if self.LENGTH:
            self.DUR = round(self.LENGTH * FPS) / FPS
        self.C = [c[0] for c in self.CAPTIONS]     # Startzeiten
        self.E = [c[1] for c in self.CAPTIONS]     # Endzeiten
        self.timing()
        self._credit_t0 = {}                       # Hinweis unten links: nur kurz beim ersten Erscheinen (Rueckmeldung 12.12.2026)
        tt = 0.0
        while tt <= self.DUR:
            cr = self.credit(tt)
            if cr is None:
                cr = (OSM_CREDIT, self.clock(tt)[2])
            if cr[1] > 0.3 and cr[0] not in self._credit_t0:
                self._credit_t0[cr[0]] = tt
            tt += 0.2

    CREDIT_SECONDS = 4.5      # so lange steht ein Daten-/Kartenhinweis nach seinem ersten Erscheinen
    CREDIT_OSM = False        # den OpenStreetMap-Hinweis zeigt nur die erste Szene des Films (kurz), sonst die Beschreibung

    def timing(self):
        """Hier legt die Szene ihre Bildereignisse fest, bezogen auf self.C / self.E."""

    def camera(self, t):
        return 2300.0, 457.0, 1096.0

    def light(self, t):
        return None

    def city(self, t):
        """Sichtbarkeit der Stadt (0 = nur die leuchtende Linie auf dunklem Grund)."""
        return 1.0

    def credit(self, t):
        """(Text, Deckkraft) des Datenhinweises unten links; None = wie die Uhr."""
        return None

    REGIONS = ()              # Namen aus data/grenzen-1914.txt, die als Flaechen gebraucht werden

    def regions(self, t):
        """[(Name, Farbe, Deckkraft)]: Staaten von 1914, die in der Europa-Ansicht gefuellt werden."""
        return []

    def borders(self, t):
        """Deckkraft der Grenzlinien von 1914 in der Europa-Ansicht."""
        return 0.0

    def glow(self, t):
        """Staerke des Leuchtens der Uferstrasse (1 = voll). In Nahaufnahmen gedaempft, sonst fuellt es das Bild."""
        return 1.0

    def crowd(self, t):
        """Deckkraft der Zuschauer am Strassenrand (0 = keine)."""
        return 0.0

    def clock(self, t):
        """(Vorsatz, Uhrzeit, Deckkraft). Vorsatz z. B. "AFTER" fuer ungefaehre Zeiten."""
        return "", "10:00", 1.0

    def draw(self, f):
        """Elemente auf der Karte (unter der Vignette)."""

    def draw_top(self, f):
        """Beschriftungen ueber der Vignette."""

    # -- ein Bild
    def render(self, world, t, collect=None):
        f = Frame(self, world, t, collect)
        f.map()
        self.draw(f)
        f.flush_lines()
        f.img.alpha_composite(vignette())
        self.draw_top(f)
        f.flush_lines()
        pre, clk, ha = self.clock(t)
        if ha > 0.01:
            d = ImageDraw.Draw(f.img)
            fc = font("InterDisplay-Bold.otf", 76)
            d.text((W - 84, 60), clk, font=fc, fill=(255, 240, 214, int(255 * ha)), anchor="ra")
            bb = d.textbbox((W - 84, 60), clk, font=fc, anchor="ra")
            if collect is not None:
                collect["texts"].append(("Uhr", bb))
            if pre:
                f.text("Uhr-Vorsatz", (bb[0] - 16, 104), pre, font("Inter-SemiBold.otf", 21), TEXT_DIM, ha * 0.92, 3, "r")
            f.text("Datum", (W - 86, 148), "SARAJEVO · 28 JUNE 1914", font("Inter-SemiBold.otf", 21), TEXT_DIM, ha * 0.92, 3, "r", shadow=False)
        cr = self.credit(t)
        osm, oa = cr if cr else (OSM_CREDIT, ha)
        c0 = self._credit_t0.get(osm)
        oa = 0.0 if c0 is None or (osm == OSM_CREDIT and not self.CREDIT_OSM) else oa * window(t, c0 - 0.2, c0 + self.CREDIT_SECONDS, 0.6)
        if oa > 0.01:
            d = ImageDraw.Draw(f.img)
            fo = font("Inter-Medium.otf", 16)
            d.text((84, H - 50), osm, font=fo, fill=(150, 160, 180, int(190 * oa)), anchor="ls")
            if collect is not None:
                collect["texts"].append(("Kartenhinweis", d.textbbox((84, H - 50), osm, font=fo, anchor="ls")))
        d = ImageDraw.Draw(f.img)
        cap = font("Inter-Medium.otf", 38)
        for ci, (a0, a1, text) in enumerate(self.CAPTIONS if self.SUBTITLES else ()):
            if a0 - 0.05 <= t <= a1 + 0.05:
                al = smooth(a0, a0 + self.CAP_FADE, t) * (1 - smooth(a1 - self.CAP_FADE, a1, t))
                if al < 0.02:
                    continue
                base, d = f.img, None
                lay = Image.new("RGBA", (W, 220), (0, 0, 0, 0))     # eigene Ebene: nur so blendet der Text wirklich weich ein und aus
                d = ImageDraw.Draw(lay)
                OY = H - 220
                lines = text.split("\n")
                y = 220 - 122 - (len(lines) - 1) * 26
                wi = 0
                for ln in lines:
                    d.text((W / 2 + 2, y + 2), ln, font=cap, fill=(0, 0, 0, 210), anchor="mm")
                    if self.WORDT is None:
                        d.text((W / 2, y), ln, font=cap, fill=(246, 248, 252, 255), anchor="mm")
                    else:                                    # gesprochene Woerter hell, kommende gedaempft
                        x = W / 2 - d.textlength(ln, font=cap) / 2
                        for wd in ln.split(" "):
                            k = smooth(self.WORDT[ci][wi] - 0.12, self.WORDT[ci][wi] + 0.06, t)
                            colr = tuple(int(u + (v - u) * k) for u, v in zip((150, 160, 182), (250, 251, 255)))
                            d.text((x, y), wd, font=cap, fill=colr + (255,), anchor="lm")
                            x += d.textlength(wd + " ", font=cap)
                            wi += 1
                    if collect is not None:
                        bb = d.textbbox((W / 2, y), ln, font=cap, anchor="mm")
                        collect["texts"].append(("Untertitel", (bb[0], bb[1] + OY, bb[2], bb[3] + OY)))
                    y += 52
                if al < 0.999:
                    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * al)))
                f.img.alpha_composite(lay, (0, OY))
        out = f.img.convert("RGB")
        if self.FADE_IN > 0 and t < self.FADE_IN:
            out = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), out, smooth(0.0, self.FADE_IN, t))
        if self.FADE_OUT > 0 and t > self.DUR - self.FADE_OUT:
            out = Image.blend(out, Image.new("RGB", (W, H), (0, 0, 0)), smooth(self.DUR - self.FADE_OUT, self.DUR - 0.1, t))
        return out


# ------------------------------------------------------------------ Rendern
G = {}


def _bytes(i):
    return G["scene"].render(G["world"], i / FPS).tobytes()


def _check(i):
    """Prueft ein Bild: Texte im Bild (mit Rand), Texte ueberdecken keine Punkte und einander nicht."""
    t = i / FPS
    col = {"texts": [], "dots": []}
    G["scene"].render(G["world"], t, col)
    bad = []
    for name, (x0, y0, x1, y1) in col["texts"]:
        if x0 < MARGIN or y0 < MARGIN / 2 or x1 > W - MARGIN or y1 > H - MARGIN / 2:
            bad.append(f"{t:6.2f} s  {name}: zu nah am Bildrand oder abgeschnitten")
        for dn, x, y, r in col["dots"]:
            nx, ny = min(max(x, x0), x1), min(max(y, y0), y1)
            if (nx - x) ** 2 + (ny - y) ** 2 < (r + 4) ** 2:
                bad.append(f"{t:6.2f} s  {name} ueberdeckt {dn}")
    tx = col["texts"]
    for a in range(len(tx)):
        for b in range(a + 1, len(tx)):
            (n1, (a0, b0, a1, b1)), (n2, (c0, d0, c1, d1)) = tx[a], tx[b]
            if n1.split("#")[0] != n2.split("#")[0] and a0 < c1 and c0 < a1 and b0 < d1 and d0 < b1:
                bad.append(f"{t:6.2f} s  {n1} ueberdeckt {n2}")
    return bad


def main(scene):
    mode = sys.argv[1] if len(sys.argv) > 1 else "video"
    t0 = time.time()
    world = World(detail=scene.DETAIL, geo=scene.GEO, regions=scene.REGIONS)
    G["scene"], G["world"] = scene, world
    print(f"{scene.name}: Karte in {time.time() - t0:.1f} s ({world.removed} Gebaeude nach Plan 1912 weggelassen), Dauer {scene.DUR:.2f} s", flush=True)
    if mode == "times":
        for i, (a0, a1, text) in enumerate(scene.CAPTIONS):
            print(f"  {i:2d} {a0:6.2f}-{a1:6.2f}  {text.splitlines()[0][:70]}")
        return
    if mode == "stills":
        outdir = os.path.join(ROOT, "ausgabe", "standbilder")
        args = sys.argv[2:]
        if args and args[0].startswith("--dir="):
            outdir = os.path.join(ROOT, args.pop(0)[6:])
        os.makedirs(outdir, exist_ok=True)
        for a in args:
            nm, _, sec = a.rpartition("=")
            fn = os.path.join(outdir, (nm or f"{scene.name}_{float(sec):05.1f}".replace(".", "_")) + ".png")
            scene.render(world, float(sec)).save(fn)
            print("gespeichert", os.path.relpath(fn, ROOT))
        return
    if mode == "sheet":
        ims = [scene.render(world, float(a)).resize((960, 540), Image.LANCZOS) for a in sys.argv[3:]]
        cols = 2
        sh = Image.new("RGB", (960 * cols, 540 * ((len(ims) + 1) // 2)))
        for i, im in enumerate(ims):
            sh.paste(im, ((i % cols) * 960, (i // cols) * 540))
        sh.save(sys.argv[2])
        return
    n = int(round(scene.DUR * FPS))
    if mode == "check":
        with Pool(os.cpu_count()) as pool:
            res = [b for bad in pool.imap(_check, range(0, n, 3), chunksize=8) for b in bad]
        print(f"Pruefung {scene.name}: {len(range(0, n, 3))} Bilder, {len(res)} Verstoesse")
        seen = set()
        for b in res:
            key = b[9:]
            if key not in seen:
                seen.add(key)
                print("  " + b)
        sys.exit(1 if res else 0)
    out = os.path.join(ROOT, os.environ.get("OUTDIR", "") , os.path.basename(scene.out)) if os.environ.get("OUTDIR") else os.path.join(ROOT, scene.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W * QS}x{H * QS}",
           "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-crf", os.environ.get("CRF", "16"), "-preset", os.environ.get("PRESET", "slow"),
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    first, nw = int(os.environ.get("FIRST", "0")), int(os.environ.get("WORKERS", os.cpu_count()))
    n_all, n = n, min(n, int(os.environ.get("LAST", n)))      # LAST=m: nur die Bilder FIRST..m-1 (Stueckelung fuer das Rendern auf vielen Kernen)
    if nw == 0:                                   # im selben Prozess: nur eine Kopie der Karte im Speicher
        for i in range(first, n):
            p.stdin.write(_bytes(i))
            if i % 300 == 0:
                print(f"  Bild {i}/{n}  {time.time() - t0:.0f} s", flush=True)
    else:
      with Pool(nw) as pool:
        for i, b in enumerate(pool.imap(_bytes, range(first, n), chunksize=8)):
            p.stdin.write(b)
            if i % 300 == 0:
                print(f"  Bild {i}/{n}  {time.time() - t0:.0f} s", flush=True)
    p.stdin.close()
    if p.wait() != 0:
        sys.exit("ffmpeg fehlgeschlagen")
    print(f"fertig {scene.out}, Bilder {first}..{n - 1} von {n_all}, {time.time() - t0:.0f} s gesamt")
