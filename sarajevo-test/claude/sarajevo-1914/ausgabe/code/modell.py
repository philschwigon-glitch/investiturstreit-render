#!/usr/bin/env python3
"""Schraege 3D-Ansicht (Modell) aus den Kartendaten, fuer Einblendungen.
Aus den Daten: Grundrisse, Strassen, Lage von Fluss, Bruecken und Uferstrasse, Standorte der Maenner.
Angenommen (nicht aus Quellen): Haushoehen, Fenster, Tiefe und Mauer des Flussbetts, Gehsteigbreite, Figuren, Wagenform.
Test: python3 ausgabe/code/modell.py bild.png ux uy dist az el"""
import math, random, sys, time
import numpy as np
from sarajevo import *
from sarajevo import _inside

H_HOUSE, H_HALL = 11.0, 19.0         # angenommene Hoehen in Metern (Rathaus etwas hoeher), nicht aus den Daten
ROAD_HALF, BANK, RIVER_HALF, DEPTH = 4.8, 9.8, 14.0, 3.8   # Fahrbahn, Abstand der Ufermauer von der Strassenmitte, Fluss, Mauerhoehe (m)
SKY = (9, 13, 22)
GROUND, WALL_LIT, WALL_DARK, ROOF, ROOF_LINE = (14, 19, 31), (58, 73, 100), (27, 36, 55), (40, 52, 75), (74, 92, 122)
WATER, WATER_LINE, STONE, STONE_TOP, ROAD, PAVE = (24, 56, 90), (52, 96, 136), (86, 92, 106), (128, 136, 152), (27, 34, 49), (36, 44, 61)
BRIDGE_DECK, BRIDGE_SIDE = (98, 110, 132), (62, 72, 92)
COATS = [(92, 104, 126), (78, 88, 108), (110, 116, 130), (70, 82, 104), (124, 122, 124), (88, 96, 112), (60, 70, 90), (104, 96, 92), (132, 126, 116)]
SKIN = (198, 178, 160)
POLICE_BLUE = (150, 190, 255)
HALL_A, HALL_B = (176, 140, 92), (138, 92, 64)         # Rathaus: helle und dunkle Streifen (gedaempft)
NEAR = 0.9


def _m(ux, uy):
    return ((ux - 2300.0) * MX, (uy - 457.0) * MY)


def _dense(P, step):
    """Linienzug so unterteilen, dass kein Stueck laenger als step ist."""
    out = [P[0]]
    for a, b in zip(P[:-1], P[1:]):
        n = max(1, int(math.ceil(float(np.hypot(*(b - a))) / step)))
        for i in range(1, n + 1):
            out.append(a + (b - a) * i / n)
    return np.array(out)


def _strip(line, half, z=0.0, lo=None):
    """Band entlang eines Linienzugs: Vierecke (n, 4, 3). lo/half = seitlicher Versatz der beiden Kanten."""
    lo = -half if lo is None else lo
    d = np.gradient(line, axis=0)
    n = np.stack([-d[:, 1], d[:, 0]], axis=1)
    n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
    A, B = line + n * half, line + n * lo
    Q = np.stack([A[:-1], A[1:], B[1:], B[:-1]], axis=1)
    return np.concatenate([Q, np.full(Q.shape[:2] + (1,), z)], axis=2)


def _mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


class Model:
    def __init__(self, world):
        self.w = world
        feats = load(DATA)
        skip = set()
        if os.path.exists(SKIP_1912):
            for ln in open(SKIP_1912, encoding="utf-8"):
                p = ln.strip().split(";")
                if len(p) > 1 and p[1] == "unbebaut":
                    skip.add(int(p[0]))
        self.build = []
        roads, bridges, river = [], [], []
        widths = {"primary": 11, "secondary": 10, "tertiary": 8, "residential": 6, "living_street": 5, "pedestrian": 5}
        for k, e, pts, no in feats:
            parts = e.split("|")
            if k == "b" and len(pts) > 2 and no not in skip:
                P = np.array([_m(*p) for p in pts])
                if np.allclose(P[0], P[-1]):
                    P = P[:-1]
                if len(P) < 3:
                    continue
                area = 0.5 * float(np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1]))
                if area < 0:
                    P = P[::-1]                                  # gegen den Uhrzeigersinn: Aussenseite rechts der Kante
                hall = _inside(TOWN_HALL, pts)
                c = P.mean(axis=0)
                self.build.append((P, c, H_HALL if hall else H_HOUSE, (2 if hall else 1 if e else 0), float(np.max(np.linalg.norm(P - c, axis=1))), no))
            elif k == "h" and not e.endswith("Obala Kulina bana"):
                L = np.array([_m(*p) for p in (bridge_span(pts, 4.0) if len(parts) > 1 and parts[1] == "B" else pts)])
                if len(parts) > 1 and parts[1] == "B":
                    bridges.append((_dense(L, 6.0), widths.get(parts[0], 5) + 2))
                else:
                    roads.append(_strip(_dense(L, 8.0), widths.get(parts[0], 5) / 2, 0.0))
            elif k == "w" and e.startswith("river"):
                river.append(_dense(np.array([_m(*p) for p in pts]), 3.0))
        self.roads = np.concatenate(roads)
        # Uferstrasse: Mittellinie, Gehsteige, Fahrbahn
        qx = np.arange(float(world.qx[0]), float(world.qx[-1]), 3.0)
        self.quay = np.array([_m(x, world.quay_y(x)) for x in qx])
        self.pave = _strip(self.quay, 11.0, 0.0, -BANK)
        self.lane = _strip(self.quay, ROAD_HALF, 0.0)
        # Flussbett: Nordufer = Ufermauer an der Uferstrasse, Suedufer = Flussmitte + halbe Breite (wie in der Karte)
        R = np.concatenate(river)
        d = np.gradient(self.quay, axis=0)
        n = np.stack([-d[:, 1], d[:, 0]], axis=1)
        n /= np.linalg.norm(n, axis=1, keepdims=True)           # zeigt nach Norden
        dist = np.array([float(np.min(np.hypot(R[:, 0] - q[0], R[:, 1] - q[1]))) for q in self.quay])
        north = self.quay - n * BANK
        south = self.quay - n * np.maximum(dist + RIVER_HALF, BANK + 12.0)[:, None]
        bed = np.stack([north[:-1], north[1:], south[1:], south[:-1]], axis=1)
        beds = [np.concatenate([bed, np.zeros(bed.shape[:2] + (1,))], axis=2)]
        x_lo, x_hi = self.quay[0, 0], self.quay[-1, 0]
        for L in river:                                          # jenseits der Uferstrasse: Band um die Flussmitte
            for part in (L[L[:, 0] < x_lo + 2], L[L[:, 0] > x_hi - 2]):
                if len(part) > 2:
                    beds.append(_strip(part, RIVER_HALF, 0.0))
        self.bed = np.concatenate(beds)
        self.edges = np.concatenate([_strip(north, 0.35, 0.0, -0.35), _strip(south, 0.35, 0.0, -0.35)])    # Mauerkronen
        self.bridges = [(_strip(L, wd / 2, 0.3), _strip(L, wd / 2, 0.3)) for L, wd in bridges]
        self.bridge_lines = bridges
        # Haeuser nahe der Uferstrasse: niemand steht in einer Wand
        qmin, qmax = self.quay.min(axis=0) - 40, self.quay.max(axis=0) + 40
        self._near = [(P, P.min(axis=0), P.max(axis=0)) for P, c, h, k, rad, no in self.build
                      if qmin[0] < c[0] < qmax[0] and qmin[1] < c[1] < qmax[1] and float(np.min(np.hypot(self.quay[:, 0] - c[0], self.quay[:, 1] - c[1]))) < rad + 16]
        # Baulinie: Abstand der vordersten Fassade je Strassenabschnitt (Nordseite). In Luecken und Ruecksprungen stehen die
        # Zuschauer nicht tiefer als die Nachbarhaeuser, sonst sieht es aus, als staenden sie im Haus.
        def _first(ux):
            a = 5.4
            while a <= 12.0:
                if self.blocked(*self.side(ux, a)):
                    return a
                a += 0.4
            return 12.0
        prof = [_first(1500 + 3 * k) for k in range(462)]
        def _line(ux):
            k = int(round((ux - 1500) / 3.0))
            return min(prof[max(0, k - 6):k + 7] or [12.0])
        rnd = random.Random(1914)
        self.crowd = []
        grid = {}
        pts = [(ux, off) for ux, off, rm, val in world.crowd_points()]
        for _ in range(2600):                                    # zweite Reihe, nur im Modell
            pts.append((rnd.uniform(1500, 2880), rnd.uniform(6.0, 10.6) if rnd.random() < 0.6 else -rnd.uniform(5.9, 8.8)))
        for ux, off in pts:
            if off > 0 and any(a - 0.5 <= ux <= b + 0.5 for a, b in MOUTHS):
                continue
            off = self.free(ux, off)
            if off is None:
                continue
            if off > 0:
                off = max(5.5, min(off, _line(ux) - 0.4))
            x, y = self.side(ux, off)
            rec = (x, y, rnd.randrange(len(COATS)), rnd.choice("hhhhccffswwk"), rnd.uniform(1.55, 1.82))
            cell = (int(x // 0.6), int(y // 0.6))                # Mindestabstand 0,55 m: zwei Figuren stecken nie ineinander,
            if any(math.hypot(x - q[0], y - q[1]) < 0.55        # sonst springt bei einer Kamerafahrt eine vor die andere
                   for gx in (-1, 0, 1) for gy in (-1, 0, 1) for q in grid.get((cell[0] + gx, cell[1] + gy), ())):
                continue
            grid.setdefault(cell, []).append((x, y))
            self.crowd.append(rec)
        self.crowd_xy = np.array([(c[0], c[1]) for c in self.crowd])
        self._hidden = {}

    def blocked(self, x, y, pad=0.0):
        for P, lo, hi in self._near:
            if lo[0] - pad <= x <= hi[0] + pad and lo[1] - pad <= y <= hi[1] + pad:
                X, Y = P[:, 0], P[:, 1]
                X2, Y2 = np.roll(X, -1), np.roll(Y, -1)
                cut = ((Y > y) != (Y2 > y)) & (x < (X2 - X) * (y - Y) / (Y2 - Y + 1e-12) + X)
                if int(cut.sum()) % 2:
                    return True
        return False

    def free(self, ux, off):
        """Seitlicher Abstand, bei dem die Figur noch vor der Fassade steht (None: kein Platz)."""
        sgn = 1.0 if off > 0 else -1.0
        ok, a = None, 5.4
        while a <= abs(off) + 1.2:
            if self.blocked(*self.side(ux, sgn * a)):
                break
            ok = a
            a += 0.4
        if ok is None or ok - 0.9 < 5.4:
            return None if ok is None or ok < 6.4 else sgn * 5.5
        return sgn * min(abs(off), ok - 0.9)

    def man_at(self, i):
        off = self.free(MEN[i][0], MEN[i][1] * MY * 0.92)
        return self.side(MEN[i][0], off if off is not None else (5.6 if MEN[i][1] > 0 else -5.6))

    def side(self, ux, off_m):
        """Punkt neben der Mittellinie der Uferstrasse (off_m in Metern, + Nord), in Modellmetern."""
        w = self.w
        x0, y0 = _m(ux - 2, w.quay_y(ux - 2))
        x1, y1 = _m(ux + 2, w.quay_y(ux + 2))
        n = math.hypot(x1 - x0, y1 - y0)
        cx, cy = _m(ux, w.quay_y(ux))
        return cx - (y1 - y0) / n * off_m, cy + (x1 - x0) / n * off_m

    # ------------------------------------------------------------------ Kamera
    def cam(self, target, dist, az, el, size, fov=38.0):
        tx, ty = _m(*target)
        a, e = math.radians(az), math.radians(el)
        T = np.array([tx, ty, 1.0])
        C = T + dist * np.array([-math.cos(e) * math.sin(a), -math.cos(e) * math.cos(a), math.sin(e)])
        fw = (T - C) / np.linalg.norm(T - C)
        r = np.cross(fw, [0, 0, 1.0]); r /= np.linalg.norm(r)
        u = np.cross(r, fw)
        F = (size[0] / 2) / math.tan(math.radians(fov) / 2)
        return C, r, u, fw, F, size, np.stack([r, u, fw], axis=1), dist

    @staticmethod
    def proj(cam, P):
        """P: (n,3) -> Bildpunkte (n,2), Tiefe (n,). Ohne Beschnitt (nur fuer Punkte vor der Kamera)."""
        C, r, u, fw, F, size = cam[:6]
        V = np.asarray(P, dtype=float) - C
        z = V @ fw
        zz = np.maximum(z, 0.3)
        return np.stack([size[0] / 2 + F * (V @ r) / zz, size[1] / 2 - F * (V @ u) / zz], axis=1), z

    @staticmethod
    def _screen(cam, Q):
        F, size = cam[4], cam[5]
        return [(size[0] / 2 + F * q[0] / q[2], size[1] / 2 - F * q[1] / q[2]) for q in Q]

    def poly(self, d, cam, P, fill, outline=None, width=1):
        """Vieleck im Raum zeichnen, an der Nahebene sauber beschnitten."""
        Q = (np.asarray(P, dtype=float) - cam[0]) @ cam[6]
        if Q[:, 2].min() < NEAR:
            if Q[:, 2].max() < NEAR:
                return
            out = []
            for a, b in zip(Q, np.roll(Q, -1, axis=0)):
                if a[2] >= NEAR:
                    out.append(a)
                if (a[2] >= NEAR) != (b[2] >= NEAR):
                    out.append(a + (b - a) * (NEAR - a[2]) / (b[2] - a[2]))
            if len(out) < 3:
                return
            Q = out
        pts = self._screen(cam, Q)
        d.polygon(pts, fill=fill)
        if outline is not None:
            d.line(pts + pts[:1], fill=outline, width=width)

    def quads(self, d, cam, Q, fill, T, R, dz=0.0, fog=True):
        """Viele Bodenvierecke (n,4,3): Auswahl um das Ziel, Beschnitt, optional Dunst nach Entfernung."""
        c = Q[:, :, :2].mean(axis=1)
        Q = Q[(np.abs(c[:, 0] - T[0]) < R) & (np.abs(c[:, 1] - T[1]) < R)]
        if not len(Q):
            return
        if dz:
            Q = Q + np.array([0, 0, dz])
        V = (Q.reshape(-1, 3) - cam[0]) @ cam[6]
        V = V.reshape(-1, 4, 3)
        F, (sw, sh) = cam[4], cam[5]
        for q in V[np.argsort(-V[:, :, 2].mean(axis=1))]:
            z = q[:, 2]
            if z.max() < NEAR:
                continue
            col = self.fog(fill, float(z.mean()), cam) if fog else fill
            if z.min() >= NEAR:
                x = sw / 2 + F * q[:, 0] / z
                y = sh / 2 - F * q[:, 1] / z
                if x.max() < 0 or x.min() > sw or y.max() < 0 or y.min() > sh:
                    continue
                d.polygon(list(zip(x.tolist(), y.tolist())), fill=col)
            else:
                out = []
                for a, b in zip(q, np.roll(q, -1, axis=0)):
                    if a[2] >= NEAR:
                        out.append(a)
                    if (a[2] >= NEAR) != (b[2] >= NEAR):
                        out.append(a + (b - a) * (NEAR - a[2]) / (b[2] - a[2]))
                if len(out) >= 3:
                    d.polygon(self._screen(cam, out), fill=col)

    @staticmethod
    def fog(col, depth, cam):
        """Dunst: weit Entferntes geht in die Himmelsfarbe ueber (nur fuer die Tiefenwirkung)."""
        if isinstance(col, int):
            return col
        k = min(0.82, max(0.0, (depth - cam[7] * 1.6) / (cam[7] * 4.5 + 60)))
        return _mix(col, SKY, k) if k > 0.01 else col

    # ------------------------------------------------------------------ Figuren (flach, der Kamera zugewandt)
    @staticmethod
    def figure(d, x, y, s, coat, kind, outline=None, noarm=0):
        """Stehende Figur: Fusspunkt (x, y), s = Bildpixel je Meter mal Koerpergroesse."""
        if kind == "k":                                          # Kind
            s *= 0.68
            kind = "c"

        def poly(pts, fill):
            d.polygon([(x + px * s, y - py * s) for px, py in pts], fill=fill, outline=outline)
        dark = tuple(int(c * 0.62) for c in coat)
        if kind == "w":                                          # langer Rock, Hut
            poly([(-0.17, 0), (0.17, 0), (0.11, 0.52), (0.13, 0.80), (-0.13, 0.80), (-0.11, 0.52)], coat)
        else:
            poly([(-0.10, 0), (-0.01, 0), (-0.01, 0.46), (0.01, 0.46), (0.01, 0), (0.10, 0), (0.12, 0.46), (-0.12, 0.46)], dark)
            poly([(-0.13, 0.36), (0.13, 0.36), (0.15, 0.80), (-0.15, 0.80)], coat)
            if noarm >= 0:
                poly([(-0.19, 0.42), (-0.14, 0.42), (-0.14, 0.80), (-0.17, 0.80)], dark)       # Arme (noarm: -1 linker, +1 rechter fehlt)
            if noarm <= 0:
                poly([(0.19, 0.42), (0.14, 0.42), (0.14, 0.80), (0.17, 0.80)], dark)
        r = 0.075 * s
        hx, hy = x, y - 0.885 * s
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=SKIN, outline=outline)
        if kind == "h":                                          # Hut mit Krempe
            poly([(-0.13, 0.925), (0.13, 0.925), (0.13, 0.945), (0.075, 0.945), (0.07, 1.02), (-0.07, 1.02), (-0.075, 0.945), (-0.13, 0.945)], dark)
        elif kind == "s":                                        # Strohhut
            poly([(-0.14, 0.925), (0.14, 0.925), (0.14, 0.945), (0.075, 0.945), (0.075, 0.995), (-0.075, 0.995), (-0.075, 0.945), (-0.14, 0.945)], (188, 172, 132))
        elif kind == "c":                                        # Schirmmuetze
            poly([(-0.08, 0.925), (0.14, 0.925), (0.14, 0.94), (0.08, 0.945), (0.07, 0.99), (-0.075, 0.99)], dark)
        elif kind == "f":                                        # Fes
            poly([(-0.065, 0.93), (0.065, 0.93), (0.055, 1.02), (-0.055, 1.02)], (132, 56, 52))
        elif kind == "w":
            poly([(-0.17, 0.93), (0.17, 0.93), (0.17, 0.95), (0.08, 0.955), (0.06, 1.0), (-0.06, 1.0), (-0.08, 0.955), (-0.17, 0.95)], (150, 146, 140))

    @staticmethod
    def bust(d, x, y, s, coat, hat, skin=SKIN):
        """Sitzende Person im Wagen: Schultern, Kopf, Hut. (x, y) = Sitzhoehe, s = Bildpixel je Meter."""
        d.polygon([(x - 0.24 * s, y), (x + 0.24 * s, y), (x + 0.2 * s, y - 0.42 * s), (x - 0.2 * s, y - 0.42 * s)], fill=coat)
        r = 0.115 * s
        hy = y - 0.56 * s
        d.ellipse([x - r, hy - r, x + r, hy + r], fill=skin)
        if hat == "plume":                                       # Generalshut mit gruenen Federn
            d.polygon([(x - 0.15 * s, hy - 0.06 * s), (x + 0.15 * s, hy - 0.06 * s), (x + 0.11 * s, hy - 0.2 * s), (x - 0.11 * s, hy - 0.2 * s)], fill=(40, 46, 60))
            d.ellipse([x - 0.17 * s, hy - 0.34 * s, x + 0.17 * s, hy - 0.14 * s], fill=(96, 150, 104))
        elif hat == "lady":                                      # breiter weisser Hut
            d.ellipse([x - 0.27 * s, hy - 0.2 * s, x + 0.27 * s, hy - 0.04 * s], fill=(240, 238, 228))
            d.ellipse([x - 0.13 * s, hy - 0.27 * s, x + 0.13 * s, hy - 0.1 * s], fill=(226, 224, 214))
        else:                                                    # Schirmmuetze
            d.polygon([(x - 0.13 * s, hy - 0.05 * s), (x + 0.13 * s, hy - 0.05 * s), (x + 0.11 * s, hy - 0.17 * s), (x - 0.11 * s, hy - 0.17 * s)], fill=tuple(int(c * 0.6) for c in coat))

    # ------------------------------------------------------------------ Wagen (offener Tourenwagen, einfache Form)
    def car(self, d, cam, x, y, ang, archduke, SSA, dmg=0.0, lift=0.0):
        ca, sa = math.cos(ang), math.sin(ang)

        def W(lx, ly, lz):
            return (x + ca * lx - sa * ly, y + sa * lx + ca * ly, lz + (lift if lz > 0.05 else 0.0))
        body, trim = ((66, 78, 100), WARM) if archduke else ((52, 62, 82), (120, 132, 156))
        if dmg > 0:                                              # beschaedigt: russgeschwaerzt
            body, trim = _mix(body, (24, 22, 24), 0.8 * dmg), _mix(trim, (60, 50, 44), dmg)
        C = cam[0]
        parts = []                                               # (Entfernung, Zeichenfunktion)

        def box(x0, x1, y0, y1, z0, z1, col, line=None):
            cx, cy, _ = W((x0 + x1) / 2, (y0 + y1) / 2, 0)
            faces = [([(x0, y0), (x1, y0)], (0, -1)), ([(x1, y0), (x1, y1)], (1, 0)), ([(x1, y1), (x0, y1)], (0, 1)), ([(x0, y1), (x0, y0)], (-1, 0))]

            def fn():
                for (a, b), (nx, ny) in faces:
                    wnx, wny = ca * nx - sa * ny, sa * nx + ca * ny
                    px, py, _ = W(*a, 0)
                    if wnx * (C[0] - px) + wny * (C[1] - py) <= 0:
                        continue
                    k = 0.62 + 0.38 * max(0.0, wnx * 0.55 - wny * 0.83)
                    self.poly(d, cam, [W(*a, z0), W(*b, z0), W(*b, z1), W(*a, z1)], tuple(int(c * k) for c in col))
                self.poly(d, cam, [W(x0, y0, z1), W(x1, y0, z1), W(x1, y1, z1), W(x0, y1, z1)], tuple(min(255, int(c * 1.12)) for c in col), line, SSA)
            parts.append((math.hypot(cx - C[0], cy - C[1]), fn))

        def wheel(lx, ly):
            cx, cy, _ = W(lx, ly, 0)

            def fn():
                for rad, col in ((0.44, (16, 18, 24)), (0.30, (150, 124, 72)), (0.09, (40, 44, 54))):
                    self.poly(d, cam, [W(lx + rad * math.cos(a), ly, 0.44 + rad * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 18, endpoint=False)], col)
            parts.append((math.hypot(cx - C[0], cy - C[1]) - 0.3, fn))

        def person(lx, ly, coat, hat):
            px, py, _ = W(lx, ly, 0)

            def fn():
                p, z = self.proj(cam, [[px, py, 1.12]])
                if z[0] > NEAR + 0.5:
                    self.bust(d, float(p[0][0]), float(p[0][1]), cam[4] / float(z[0]), coat, hat)
            parts.append((math.hypot(px - C[0], py - C[1]) - 0.1, fn))
            return fn

        # Reihenfolge fest: Schatten, Raeder hinten, Karosserie, dann Lehne, Insassen und Scheibe von hinten nach vorn,
        # die kameranahe Bordwand noch einmal davor (die Insassen sitzen im Wagen), zuletzt die Raeder vorn
        self.poly(d, cam, [W(-2.7, -1.0, 0.03), W(2.4, -1.0, 0.03), W(2.4, 1.0, 0.03), W(-2.7, 1.0, 0.03)], (10, 12, 18))
        side = 1.0 if (-sa) * (C[0] - x) + ca * (C[1] - y) > 0 else -1.0        # Kamera links (+) oder rechts (-) vom Wagen
        for lx in (-1.55, 1.6):
            wheel(lx, -0.98 * side)
        for _, fn in parts:
            fn()
        parts.clear()
        box(-2.3, 1.1, -0.85, 0.85, 0.42, 1.12, body, trim)      # Wanne
        box(1.1, 2.3, -0.62, 0.62, 0.42, 1.22, body, trim)       # Motorhaube
        box(2.3, 2.42, -0.5, 0.5, 0.5, 1.2, (168, 136, 72))      # Kuehler (Messing)
        box(-2.72, -2.3, -0.8, 0.8, 0.9, 1.34, (34, 40, 54))     # zurueckgeklapptes Verdeck
        for _, fn in sorted(parts, key=lambda p: -p[0]):
            fn()
        parts.clear()
        dark = [(58, 64, 80), (70, 74, 86)]
        # Reihenfolge NICHT nach Entfernung (Lehne und Koepfe liegen fast gleich weit: das flimmerte beim Umkreisen),
        # sondern fest: von der kamerafernen Sitzreihe zur nahen, in jeder Reihe erst die ferne Seite
        box(-0.6, -0.45, -0.8, 0.8, 1.12, 1.42, (40, 46, 60))    # Lehne vorn
        lehne = parts.pop()[1]
        fa_, fb_ = person(0.15, 0.4, dark[0], "cap"), person(0.15, -0.4, dark[1], "cap")       # Fahrer und Beifahrer
        if archduke:
            ra_ = person(-1.6, 0.4, (96, 136, 190), "plume")     # Franz Ferdinand: blauer Rock, gruene Federn
            rb_ = person(-1.6, -0.4, (236, 234, 226), "lady")    # Sophie: weisses Kleid, weisser Hut
        else:
            ra_, rb_ = person(-1.6, 0.4, dark[1], "cap"), person(-1.6, -0.4, dark[0], "cap")
        parts.clear()
        front = ca * (C[0] - x) + sa * (C[1] - y) > 0             # Kamera vor dem Wagen?

        def screen():
            fr = [W(1.08, -0.8, 1.12), W(1.08, -0.8, 1.86), W(1.08, 0.8, 1.86), W(1.08, 0.8, 1.12)]
            p, z = self.proj(cam, fr)
            if z.min() > NEAR + 0.5:
                d.line([tuple(q) for q in p], fill=(168, 136, 72), width=max(1, int(cam[4] / float(z.mean()) * 0.05)))
        vorn = [fb_, fa_] if side > 0 else [fa_, fb_]
        hinten = [rb_, ra_] if side > 0 else [ra_, rb_]
        for fn in (hinten + [lehne] + vorn + [screen]) if front else ([screen] + vorn + [lehne] + hinten):
            fn()
        k = 0.62 + 0.38 * max(0.0, (-sa * side) * 0.55 - (ca * side) * 0.83)
        self.poly(d, cam, [W(-2.3, 0.85 * side, 0.8), W(1.1, 0.85 * side, 0.8), W(1.1, 0.85 * side, 1.14), W(-2.3, 0.85 * side, 1.14)], tuple(int(c * k) for c in body), trim, SSA)
        parts.clear()
        for lx in (-1.55, 1.6):
            wheel(lx, 0.98 * side)
        for _, fn in parts:
            fn()

    # ------------------------------------------------------------------ Haeuser
    def house(self, d, cam, P, h, kind, mark, SSA, depth):
        C = cam[0]
        n = len(P)
        sun = (0.55, -0.83)                                      # Lichtrichtung in der Ebene (nur fuer die Wandtoenung)
        hall = kind == 2
        detail = hall or depth < 150
        front = []
        for i in range(n):
            j = (i + 1) % n
            ex, ey = P[j] - P[i]
            nx, ny = ey, -ex                                      # Aussennormale (Ring gegen den Uhrzeigersinn)
            if nx * (C[0] - P[i][0]) + ny * (C[1] - P[i][1]) <= 0:
                continue
            L = math.hypot(ex, ey) or 1.0
            k = 0.5 + 0.5 * max(0.0, (nx * sun[0] + ny * sun[1]) / L)
            front.append((i, j, L, k))
        for i, j, L, k in front:
            a, b = P[i], P[j]
            if hall:                                             # waagrechte Streifen
                zs = np.arange(0.0, h + 0.01, 1.05)
                for s, (z0, z1) in enumerate(zip(zs[:-1], list(zs[1:-1]) + [h])):
                    col = self.fog(tuple(int(c * (0.62 + 0.38 * k)) for c in (HALL_A if s % 2 else HALL_B)), depth, cam)
                    self.poly(d, cam, [(a[0], a[1], z0), (b[0], b[1], z0), (b[0], b[1], z1), (a[0], a[1], z1)], col)
            else:
                self.poly(d, cam, [(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], h), (a[0], a[1], h)], self.fog(_mix(WALL_DARK, WALL_LIT, k), depth, cam))
                if detail:                                       # Sockel und Gesims: gliedern die Fassade (angenommen)
                    base = _mix(WALL_DARK, WALL_LIT, k)
                    self.poly(d, cam, [(a[0], a[1], 0), (b[0], b[1], 0), (b[0], b[1], 0.9), (a[0], a[1], 0.9)], self.fog(tuple(int(c * 0.74) for c in base), depth, cam))
                    self.poly(d, cam, [(a[0], a[1], h - 0.55), (b[0], b[1], h - 0.55), (b[0], b[1], h), (a[0], a[1], h)], self.fog(tuple(min(255, int(c * 1.22)) for c in base), depth, cam))
            if detail and L > 3.2:                               # Fenster (angenommen, gleichmaessig)
                ux, uy = (b - a) / L
                if hall:
                    rows, wd, ht, pitch = [2.2, 7.6, 13.0], 1.3, 3.2, 3.3
                else:
                    rows, wd, ht, pitch = [1.2 + 3.3 * f for f in range(int((h - 1.5) // 3.3))], 1.05, 1.7, 2.9
                m = int((L - 1.0) // pitch)
                if m < 1:
                    continue
                pane = self.fog(tuple(int(c * (0.34 if hall else 0.5)) for c in (HALL_B if hall else _mix(WALL_DARK, WALL_LIT, k))), depth, cam)
                step = L / m
                for r0 in rows:
                    for q in range(m):
                        s0 = (q + 0.5) * step - wd / 2
                        x0, y0, x1, y1 = a[0] + ux * s0, a[1] + uy * s0, a[0] + ux * (s0 + wd), a[1] + uy * (s0 + wd)
                        if hall:                                 # Bogenfenster
                            xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
                            self.poly(d, cam, [(x0, y0, r0), (x1, y1, r0), (x1, y1, r0 + ht - 0.6), (xm + (x1 - xm) * 0.6, ym + (y1 - ym) * 0.6, r0 + ht - 0.15),
                                               (xm, ym, r0 + ht), (xm + (x0 - xm) * 0.6, ym + (y0 - ym) * 0.6, r0 + ht - 0.15), (x0, y0, r0 + ht - 0.6)], pane)
                        else:
                            self.poly(d, cam, [(x0, y0, r0), (x1, y1, r0), (x1, y1, r0 + ht), (x0, y0, r0 + ht)], pane)
        roof = [(p[0], p[1], h) for p in P]
        if hall:
            self.poly(d, cam, roof, self.fog((70, 78, 96), depth, cam), WARM if mark else STONE_TOP, 2 * SSA if mark else SSA)
            for i in range(n):                                   # Zinnen rundum
                a, b = P[i], P[(i + 1) % n]
                L = float(np.hypot(*(b - a)))
                m = int(L // 2.2)
                for q in range(m):
                    s0, s1 = (q + 0.25) / m, (q + 0.75) / m
                    pa, pb = a + (b - a) * s0, a + (b - a) * s1
                    self.poly(d, cam, [(pa[0], pa[1], h), (pb[0], pb[1], h), (pb[0], pb[1], h + 1.0), (pa[0], pa[1], h + 1.0)], self.fog(HALL_A, depth, cam))
            c = P.mean(axis=0)                                   # Kuppel ueber der Halle (sechseckig, angenommene Masse)
            hexa = [(c[0] + 6.5 * math.cos(t), c[1] + 6.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 6, endpoint=False)]
            for i in range(6):
                a, b = hexa[i], hexa[(i + 1) % 6]
                if (b[1] - a[1]) * (C[0] - a[0]) - (b[0] - a[0]) * (C[1] - a[1]) > 0:
                    self.poly(d, cam, [(a[0], a[1], h), (b[0], b[1], h), (b[0], b[1], h + 4.5), (a[0], a[1], h + 4.5)], self.fog((120, 132, 150), depth, cam))
            self.poly(d, cam, [(q[0], q[1], h + 4.5) for q in hexa], self.fog((150, 160, 176), depth, cam), STONE_TOP, SSA)
        else:
            self.poly(d, cam, roof, self.fog((56, 64, 86) if kind == 1 else ROOF, depth, cam), self.fog(ROOF_LINE, depth, cam), SSA)

    def hidden(self, cut):
        """Haeuser zwischen Kamera und Ziel fuer die Einstellungen cut = [(ux, uy, Abstand, Azimut, Hoehe), ...].
        Die Auswahl gilt fuer die ganze Kamerafahrt, damit beim Zoomen kein Haus verschwindet."""
        key = tuple(tuple(round(float(v), 1) for v in c) for c in cut)
        if key not in self._hidden:
            out = set()
            for c5 in cut:
                C = self.cam((c5[0], c5[1]), c5[2], c5[3], c5[4], (100, 100))[0]
                T = np.array(_m(c5[0], c5[1]))
                span = float(np.hypot(T[0] - C[0], T[1] - C[1]))
                axis = (T - C[:2]) / max(span, 1e-6)
                for P, c, h, kind, rad, no in self.build:
                    al = float((c - C[:2]) @ axis)
                    if kind != 2 and -rad < al < span - 4.0 and abs(float((c - C[:2]) @ (-axis[1], axis[0]))) < rad + 5.0 + 0.16 * max(al, 0.0):
                        out.add(no)
            self._hidden[key] = out
        return self._hidden[key]

    # ------------------------------------------------------------------ Bild
    def render(self, size, target, dist, az, el, men=(), cars=None, police=(), crowd=1.0, glow=1.0, mark=False, cut=None, sparks=(), SSA=2, blast=None, wreck=None):
        """men auch (Index, hervorgehoben, grau 0..1, (ux, uy) oder None); cars auch Liste von Bogenlaengen;
        sparks = [(ux, uy, Hoehe m, Radius m, Farbe, Deckkraft)] leuchtende Punkte (Bombe, Explosion). size = (Breite, Hoehe). men = [(Index, hervorgehoben 0..1)], cars = Bogenlaenge des ersten Wagens, police = [(ux, off_m)]."""
        Wd, Hd = size[0] * SSA, size[1] * SSA
        cam = self.cam(target, dist, az, el, (Wd, Hd))
        C = cam[0]
        T = np.array(_m(*target))
        R = dist * 3.2 + 90
        im = Image.new("RGB", (Wd, Hd), GROUND)
        d = ImageDraw.Draw(im)
        hz, _ = self.proj(cam, [C + np.array([cam[3][0], cam[3][1], 0.0]) * 5000.0])      # Horizont: darueber Himmel
        if hz[0][1] > 0:
            d.rectangle([0, 0, Wd, hz[0][1]], fill=SKY)
            hy, band = float(hz[0][1]), 0.22 * Hd                # Dunst am Horizont
            for k in range(24):
                d.rectangle([0, hy - band * (k + 1) / 24, Wd, hy - band * k / 24], fill=_mix((30, 42, 68), SKY, (k / 24) ** 0.7))
        self.quads(d, cam, self.roads, ROAD, T, R)
        self.quads(d, cam, self.pave, PAVE, T, R)
        # Flussbett: durch die Oeffnung auf Strassenhoehe sieht man Mauer und Wasser
        mask = Image.new("L", (Wd, Hd), 0)
        self.quads(ImageDraw.Draw(mask), cam, self.bed, 255, T, R, fog=False)
        hole = Image.new("RGB", (Wd, Hd), STONE)                  # Mauer in drei Lagen, nach unten dunkler
        hd = ImageDraw.Draw(hole)
        self.quads(hd, cam, self.bed, _mix(STONE, GROUND, 0.28), T, R, dz=-DEPTH * 0.34)
        self.quads(hd, cam, self.bed, _mix(STONE, GROUND, 0.52), T, R, dz=-DEPTH * 0.68)
        self.quads(hd, cam, self.bed, WATER_LINE, T, R, dz=-DEPTH + 0.25, fog=False)
        self.quads(hd, cam, self.bed, WATER, T, R, dz=-DEPTH)
        im.paste(hole, (0, 0), mask)
        d = ImageDraw.Draw(im)
        self.quads(d, cam, self.edges, STONE_TOP, T, R)
        for deck, _ in self.bridges:
            self.quads(d, cam, deck, BRIDGE_DECK, T, R)
        for L, wd in self.bridge_lines:                          # Gelaender
            for s in (-1, 1):
                self.quads(d, cam, _strip(L, s * wd / 2 + 0.25, 0.32, s * wd / 2 - 0.25), STONE_TOP, T, R)
        # leuchtende Fahrbahn der Uferstrasse
        gl = Image.new("L", (Wd, Hd), 0)
        self.quads(ImageDraw.Draw(gl), cam, self.lane, 255, T, R, fog=False)
        if glow > 0.01:
            _, zt = self.proj(cam, [[T[0], T[1], 0]])
            soft = gl.filter(ImageFilter.GaussianBlur(max(2.0, cam[4] / float(zt[0]) * 3.0))).point(lambda v: int(v * 0.30 * glow))
            im.paste(Image.new("RGB", (Wd, Hd), WARM), (0, 0), soft)
        d = ImageDraw.Draw(im)
        self.quads(d, cam, self.lane, _mix((112, 104, 92), WARM, 0.22 + 0.5 * glow), T, R)
        items = []
        hidden = self.hidden(cut) if cut is not None else ()
        for P, c, h, kind, rad, no in self.build:
            if abs(c[0] - T[0]) < R + rad and abs(c[1] - T[1]) < R + rad:
                if no in hidden:                                 # verstellt den Blick aufs Ziel (fuer die ganze Einstellung fest)
                    continue
                items.append((float(np.hypot(c[0] - C[0], c[1] - C[1])), "b", (P, h, kind)))
        mpos = [(_m(*mm[3]) if len(mm) > 3 and mm[3] is not None else self.man_at(mm[0])) for mm in men]
        bl = [(it[0], it[2][0]) for it in items]                 # gezeichnete Haeuser: (Tiefe, Grundriss)
        if bl:
            b_d = np.array([b[0] for b in bl])
            b_ang = [np.arctan2(P[:, 1] - C[1], P[:, 0] - C[0]) for _, P in bl]
            b_mid = np.array([math.atan2(P[:, 1].mean() - C[1], P[:, 0].mean() - C[0]) for _, P in bl])
            b_half = np.array([float(np.max(np.abs((a - m + np.pi) % (2 * np.pi) - np.pi))) for a, m in zip(b_ang, b_mid)])

        def behind(x, y, depth):
            """Steht der Punkt aus Kamerasicht hinter der Wand eines Hauses, das spaeter gemalt wuerde (Hausmitte weiter weg),
            wird er vor diesem Haus gemalt: das Haus verdeckt ihn, statt dass er davor zu stehen scheint."""
            if not bl:
                return depth
            dx, dy = x - C[0], y - C[1]
            ang = math.atan2(dy, dx)
            cand = np.nonzero((b_d > depth) & (np.abs((b_mid - ang + np.pi) % (2 * np.pi) - np.pi) <= b_half))[0]
            out = depth
            for j in cand:
                P = bl[j][1]
                X, Y = P[:, 0], P[:, 1]
                X2, Y2 = np.roll(X, -1), np.roll(Y, -1)
                den = dx * (Y2 - Y) - dy * (X2 - X)
                den = np.where(np.abs(den) < 1e-9, 1e-9, den)
                tt = ((X - C[0]) * (Y2 - Y) - (Y - C[1]) * (X2 - X)) / den
                uu = ((X - C[0]) * dy - (Y - C[1]) * dx) / den
                if bool(np.any((tt > 0.0) & (tt < 0.985) & (uu >= 0.0) & (uu <= 1.0))):
                    out = max(out, float(b_d[j]) + 0.01)
            return out
        if crowd > 0.01:
            near = np.nonzero((np.abs(self.crowd_xy[:, 0] - T[0]) < R * 0.8) & (np.abs(self.crowd_xy[:, 1] - T[1]) < R * 0.8))[0]
            for i in near:
                x, y, ci, kind, hh = self.crowd[i]
                if any(math.hypot(x - mx, y - my) < 0.95 for mx, my in mpos):
                    continue                                     # niemand steht einem nummerierten Mann auf den Fuessen
                tag = None
                if blast is not None:                            # Explosion: wer nah steht, liegt danach am Boden (Darstellung, keine Quelle)
                    bxm, bym = _m(blast[0], blast[1])
                    db = math.hypot(x - bxm, y - bym)
                    if db < 13.0 and (i * 7919) % 100 < 100 * (1 - db / 13.0) ** 0.6:
                        tag = ("f", min(1.0, blast[2]), (x - bxm) / max(0.5, db))
                items.append((behind(x, y, math.hypot(x - C[0], y - C[1])), "c", (x, y, COATS[ci], kind, hh, tag)))
        for ux, off in police:
            x, y = self.side(ux, off)
            items.append((math.hypot(x - C[0], y - C[1]), "c", (x, y, POLICE_BLUE, "c", 1.78, "p")))
        for mm in men:
            i, hl = mm[0], mm[1]
            x, y = _m(*mm[3]) if len(mm) > 3 and mm[3] is not None else self.man_at(i)
            items.append((math.hypot(x - C[0], y - C[1]) - 0.5, "m", (i, x, y, hl, mm[2] if len(mm) > 2 else 0.0, mm[4] if len(mm) > 4 else 0.0, mm[5] if len(mm) > 5 else None)))
        if cars is not None:
            for j, sj in enumerate(cars if isinstance(cars, (list, tuple)) else [cars - j * CAR_GAP_M for j in range(6)]):
                if isinstance(sj, (list, tuple)):                # frei gesetzter Wagen: (ux, uy, Richtung im Bogenmass, Erzherzog?)
                    x, y = _m(sj[0], sj[1])
                    items.append((math.hypot(x - C[0], y - C[1]), "a", (ARCHDUKE if sj[3] else -1, x, y, sj[2])))
                    continue
                ux, uy = self.w.along(sj)
                ux2, uy2 = self.w.along(sj + 1.0)
                x, y = _m(ux, uy)
                x2, y2 = _m(ux2, uy2)
                items.append((math.hypot(x - C[0], y - C[1]), "a", (j, x, y, math.atan2(y2 - y, x2 - x))))
        items.sort(key=lambda it: -it[0])
        for depth, kind, v in items:
            if kind == "b":
                self.house(d, cam, v[0], v[1], v[2], mark, SSA, depth)
            elif kind == "c":
                x, y, coat, fk, hh, tag = v
                p, z = self.proj(cam, [[x, y, 0.0]])
                if z[0] < 1.6:
                    continue
                s = cam[4] / float(z[0]) * hh
                sx, sy = float(p[0][0]), float(p[0][1])
                if sx < -s or sx > Wd + s or sy < -0.2 * s or sy > Hd + 1.2 * s or s < 2.5:
                    continue
                if isinstance(tag, tuple):                       # gestuerzt: kippt und liegt
                    k = tag[1]
                    coat = self.fog(coat, depth, cam)
                    if k < 0.999:
                        bw_, bh_ = int(2.6 * s) + 4, int(1.3 * s) + 4
                        tmp = Image.new("RGBA", (bw_, bh_), (0, 0, 0, 0))
                        self.figure(ImageDraw.Draw(tmp), bw_ / 2, bh_ - 2, s, coat, fk)
                        tmp = tmp.rotate(-82.0 * k * (1 if tag[2] >= 0 else -1), center=(bw_ / 2, bh_ - 2), resample=Image.BICUBIC)
                        im.paste(tmp, (int(sx - bw_ / 2), int(sy - bh_ + 2)), tmp)
                    else:
                        sg = 1 if tag[2] >= 0 else -1
                        d.ellipse([sx - 0.5 * s, sy - 0.02 * s, sx + 0.5 * s, sy + 0.1 * s], fill=(8, 11, 18))
                        d.rounded_rectangle([sx - 0.42 * s, sy - 0.2 * s, sx + 0.42 * s, sy + 0.02 * s], radius=0.09 * s, fill=coat)
                        d.ellipse([sx + sg * 0.42 * s - 0.11 * s, sy - 0.22 * s, sx + sg * 0.42 * s + 0.11 * s, sy], fill=(214, 190, 164))
                    continue
                if tag is None:
                    coat = self.fog(coat if crowd >= 1 else _mix(GROUND, coat, crowd), depth, cam)
                    vis = smooth(0.38 * dist, 0.62 * dist, depth)     # nah an der Kamera: weich ausblenden, kein Umschalten
                    if vis < 0.03:
                        continue
                    if vis < 0.97:
                        bw_, bh_ = int(0.5 * s) + 4, int(1.12 * s) + 4
                        tmp = Image.new("RGBA", (bw_, bh_), (0, 0, 0, 0))
                        self.figure(ImageDraw.Draw(tmp), bw_ / 2, bh_ - 2, s, coat, fk)
                        im.paste(tmp, (int(sx - bw_ / 2), int(sy - bh_ + 2)), tmp.getchannel("A").point(lambda v: int(v * vis)))
                        continue
                d.ellipse([sx - 0.2 * s, sy - 0.05 * s, sx + 0.2 * s, sy + 0.05 * s], fill=(8, 11, 18))
                self.figure(d, sx, sy, s, coat, fk, outline=INK if tag else None)
                if tag:                                          # Polizist: Zeiger ueber dem Kopf
                    r = max(5.0 * SSA, 0.11 * s)
                    d.polygon([(sx, sy - 1.16 * s), (sx - r, sy - 1.16 * s - 1.5 * r), (sx + r, sy - 1.16 * s - 1.5 * r)], fill=POLICE_BLUE, outline=INK)
            elif kind == "m":
                i, x, y, hl, gr, zm, aim = v
                body = _mix(AMBER, (104, 112, 130), gr)
                p, z = self.proj(cam, [[x, y, zm]])
                if z[0] < 1.6:
                    continue
                s = cam[4] / float(z[0]) * 1.78
                sx, sy = float(p[0][0]), float(p[0][1])
                if abs(zm) < 0.05:
                    d.ellipse([sx - 0.34 * s, sy - 0.09 * s, sx + 0.34 * s, sy + 0.09 * s], fill=(92, 64, 22))
                side = 0
                if aim is not None and aim[2] > 0.01:            # zielender Arm (ux, uy, 0..1): ersetzt den haengenden Arm dieser Seite
                    tx, ty = _m(aim[0], aim[1])
                    L = max(0.1, math.hypot(tx - x, ty - y))
                    ex, ey = (tx - x) / L, (ty - y) / L
                    k = aim[2]
                    q, _ = self.proj(cam, [[x + ex * 0.62, y + ey * 0.62, zm + 1.30], [x + ex * 0.84, y + ey * 0.84, zm + 1.31]])
                    side = 1 if q[0][0] >= sx else -1
                self.figure(d, sx, sy, s, body, "c" if i % 2 else "h", outline=INK, noarm=side)
                if side:
                    dark = tuple(int(c * 0.62) for c in body)
                    shx, shy = sx + side * 0.155 * s / 1.0, sy - 0.775 * s          # Schulter
                    h0 = (sx + side * 0.165 * s, sy - 0.43 * s)                      # Hand haengend
                    hx_, hy_ = h0[0] + (float(q[0][0]) - h0[0]) * k, h0[1] + (float(q[0][1]) - h0[1]) * k
                    wa = max(3, int(0.07 * s))
                    d.line([(shx, shy), (hx_, hy_)], fill=INK, width=wa + 2 * SSA)
                    d.line([(shx, shy), (hx_, hy_)], fill=dark, width=wa)
                    r = 0.04 * s
                    if k > 0.5:                                  # Pistole in der Hand, zeigt zum Ziel
                        tx_, ty_ = hx_ + (float(q[1][0]) - float(q[0][0])), hy_ + (float(q[1][1]) - float(q[0][1]))
                        d.line([(hx_, hy_), (tx_, ty_)], fill=(16, 18, 24), width=max(3, int(0.05 * s)))
                    d.ellipse([hx_ - r, hy_ - r, hx_ + r, hy_ + r], fill=SKIN, outline=INK)
                if hl > 0.01:                                    # Nummer ueber dem Kopf
                    r = max(11.0 * SSA, 0.20 * s) * (0.6 + 0.4 * hl)
                    by = sy - 1.42 * s - r
                    d.line([(sx, sy - 1.08 * s), (sx, by + r)], fill=AMBER, width=max(2, int(0.03 * s)))
                    d.ellipse([sx - r - 2 * SSA, by - r - 2 * SSA, sx + r + 2 * SSA, by + r + 2 * SSA], fill=INK)
                    d.ellipse([sx - r, by - r, sx + r, by + r], fill=body)
                    d.text((sx, by + r * 0.04), str(i + 1), font=font("Inter-Bold.otf", max(8, int(r * 1.25))), fill=INK, anchor="mm")
            else:
                j, x, y, ang = v
                hit = wreck[1] if wreck and wreck[0] == j else 0.0   # getroffener Wagen: wird angehoben, zur Seite gedrueckt und verdreht
                hop = math.sin(math.pi * min(1.0, hit * 1.6)) if hit < 0.625 else 0.0
                self.car(d, cam, x - 0.5 * hit * math.sin(ang), y + 0.5 * hit * math.cos(ang), ang + 0.22 * hit, j == ARCHDUKE, SSA, dmg=hit, lift=0.45 * hop)
        if sparks:
            lay = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0))
            dl = ImageDraw.Draw(lay)
            for ux, uy, hm, rm, colr, al in sparks:
                x, y = _m(ux, uy)
                p, z = self.proj(cam, [[x, y, hm]])
                if z[0] < 1.0 or al <= 0.01:
                    continue
                r = cam[4] / float(z[0]) * rm
                sx, sy = float(p[0][0]), float(p[0][1])
                for k in range(6, 0, -1):                        # weicher Schein, heller Kern
                    rr = r * (1 + 0.5 * k)
                    dl.ellipse([sx - rr, sy - rr, sx + rr, sy + rr], fill=colr + (int(255 * al * 0.10),))
                dl.ellipse([sx - r, sy - r, sx + r, sy + r], fill=colr + (int(255 * al),))
            im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
        return im.resize(size, Image.LANCZOS)


def man_xy(world, i):
    """Standort eines Mannes im Modell, in Karteneinheiten (fuer die Kamera)."""
    x, y = model(world).man_at(i)
    return x / MX + 2300.0, y / MY + 457.0


def lerp5(A, B, u):
    """Kamerafahrt zwischen zwei Einstellungen (ux, uy, Abstand m, Azimut, Hoehenwinkel), weich."""
    k = smoother(u)
    return tuple(a + (b - a) * k for a, b in zip(A, B))


_pics = {}


def picture(path, size, crop=None):
    key = (path, size, crop)
    if key not in _pics:
        im = Image.open(os.path.join(ROOT, path)).convert("RGB")
        if crop:
            im = im.crop(crop)
        k = max(size[0] / im.width, size[1] / im.height)
        im = im.resize((max(size[0], int(im.width * k + 0.5)), max(size[1], int(im.height * k + 0.5))), Image.LANCZOS)
        x, y = (im.width - size[0]) // 2, (im.height - size[1]) // 4
        _pics[key] = im.crop((x, y, x + size[0], y + size[1]))
    return _pics[key]


def inset(f, name, box, alpha, cam5, title, note=None, portrait=None, **opts):
    """3D-Einblendung als Tafel: box = (x, y, Breite, Hoehe) des Bildes; darunter der Titel (leer = Tafel ohne Schriftzeile).
    note wird seit dem 12.12.2026 nicht mehr gezeichnet (Hinweise wie "Model · … assumed" stehen in der Videobeschreibung).
    portrait = (Bilddatei, Bildunterschrift, Deckkraft[, Seitenverhaeltnis, Hoehe als Anteil]): Bild unten rechts in der Tafel."""
    if alpha <= 0.01:
        return
    x, y, bw, bh = box
    y = int(round(y + 14 * (1 - alpha) ** 2))                # gleitet beim Einblenden leicht nach oben
    im = model(f.world).render((bw, bh), (cam5[0], cam5[1]), cam5[2], cam5[3], cam5[4], **opts).convert("RGBA")
    if portrait and portrait[2] > 0.01:
        asp, sc = (portrait[3] if len(portrait) > 3 else 0.8), (portrait[4] if len(portrait) > 4 else 0.46)
        pw, ph = int(bh * sc * asp), int(bh * sc)
        pic = picture(portrait[0], (pw, ph), portrait[5] if len(portrait) > 5 else None).convert("RGBA")
        cap = 26 if portrait[1] else 0                       # Zeile unter dem Bild nur, wenn sie etwas benennt
        fr = Image.new("RGBA", (pw + 8, ph + 8 + cap), (8, 12, 20, 255))
        fr.paste(pic, (4, 4))
        dd = ImageDraw.Draw(fr)
        dd.rectangle([0, 0, pw + 7, ph + 7 + cap], outline=AMBER + (255,), width=2)
        if cap:
            dd.text(((pw + 8) / 2, ph + 18), portrait[1], font=font("Inter-SemiBold.otf", 14), fill=TEXT, anchor="mm")
        fr.putalpha(fr.getchannel("A").point(lambda v: int(v * portrait[2])))
        im.alpha_composite(fr, (bw - pw - 8 - 14, bh - ph - 8 - cap - 14))
    im = Image.composite(im, Image.new("RGBA", (bw, bh), (4, 7, 14, 255)), _vig((bw, bh)))        # dunkler Rand: lenkt den Blick in die Mitte
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    foot = 46 if title else 10
    ImageDraw.Draw(lay).rectangle([x - 10, y - 10, x + bw + 10, y + bh + foot], fill=(8, 12, 20, int(244 * alpha)), outline=BUILD_LINE + (int(255 * alpha),), width=2)
    f.img.alpha_composite(lay)
    im.putalpha(int(255 * alpha))
    f.img.alpha_composite(im, (x, y))
    if f.col is not None:
        f.col["texts"].append((name, (x - 10, y - 10, x + bw + 10, y + bh + foot)))
    if title:
        f.text(name + "#a", (x, y + bh + 11), title, font("Inter-SemiBold.otf", 19), TEXT, alpha, 3, "l", shadow=False, check=False)


_vigs = {}


def _vig(size):
    if size not in _vigs:
        w_, h_ = size
        yy, xx = np.mgrid[0:h_, 0:w_]
        r = np.hypot((xx - w_ / 2) / (w_ / 2), (yy - h_ / 2) / (h_ / 2))
        _vigs[size] = from_logical((255 * (1 - 0.42 * np.clip((r - 0.62) / 0.8, 0, 1) ** 1.6)).astype(np.uint8), "L")
    return _vigs[size]


def sweep(a, b, n=5):
    """Feste Liste von Einstellungen zwischen a und b (fuer cut=): gilt fuer die ganze Fahrt."""
    return [lerp5(a, b, i / (n - 1)) for i in range(n)]


_models = {}


def model(world):
    if id(world) not in _models:
        _models[id(world)] = Model(world)
    return _models[id(world)]


if __name__ == "__main__":
    a = sys.argv
    w = World()
    m = model(w)
    t0 = time.time()
    im = m.render((960, 600), (float(a[2]), float(a[3])), float(a[4]), float(a[5]), float(a[6]),
                  men=[(i, 1.0) for i in range(6)], cars=w.s_of_x(MEN[0][0]) - 22.0 if len(a) < 8 else float(a[7]), police=[(2160, 5.6), (2060, -5.4)], mark=True)
    print("%.2f s" % (time.time() - t0))
    im.save(a[1])
