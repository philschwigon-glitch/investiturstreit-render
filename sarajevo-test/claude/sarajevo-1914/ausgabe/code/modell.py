#!/usr/bin/env python3
"""Schraege 3D-Ansicht (Modell) aus den Kartendaten, fuer Einblendungen. Nur Grundrisse sind Daten: die Haushoehen sind
angenommen (einheitlich), die Figuren sind Andeutung. Test: python3 ausgabe/code/modell.py bild.png ux uy dist az el"""
import math, random, sys, time
import numpy as np
from sarajevo import *
from sarajevo import _inside

H_HOUSE, H_HALL = 11.0, 19.0         # angenommene Hoehen in Metern (Rathaus etwas hoeher), nicht aus den Daten
GROUND, WALL_LIT, WALL_DARK, ROOF, ROOF_LINE = (12, 17, 28), (52, 66, 92), (24, 32, 50), (38, 50, 72), (70, 88, 118)
WATER, WATER_EDGE, ROAD = (22, 50, 80), (40, 76, 110), (26, 33, 48)
COATS = [(92, 104, 126), (78, 88, 108), (110, 116, 130), (70, 82, 104), (124, 122, 124), (88, 96, 112), (60, 70, 90)]
SKIN = (196, 176, 158)
POLICE_BLUE = (150, 190, 255)


def _m(ux, uy):
    return ((ux - 2300.0) * MX, (uy - 457.0) * MY)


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
        self.build, self.roads, self.river, self.bridges = [], [], [], []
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
                self.build.append((P, P.mean(axis=0), H_HALL if hall else H_HOUSE, (2 if hall else 1 if e else 0), float(np.max(np.linalg.norm(P - P.mean(axis=0), axis=1)))))
            elif k == "h":
                if len(parts) > 1 and parts[1] == "B":
                    self.bridges.append((np.array([_m(*p) for p in bridge_span(pts, 4.0)]), widths.get(parts[0], 5) + 2))
                else:
                    self.roads.append((np.array([_m(*p) for p in pts]), widths.get(parts[0], 5)))
            elif k == "w" and e.startswith("river"):
                self.river.append(np.array([_m(*p) for p in pts]))
        self.quay = np.array([_m(x, world.quay_y(x)) for x in np.arange(float(world.qx[0]), float(world.qx[-1]), 3.0)])
        rnd = random.Random(1914)
        self.crowd = []
        for ux, off, rm, val in world.crowd_points():
            x, y = self.side(ux, off)
            self.crowd.append((x, y, rnd.randrange(len(COATS)), rnd.choice("hhhccfsw"), rnd.uniform(1.55, 1.82)))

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
        return C, r, u, fw, F, size

    @staticmethod
    def proj(cam, P):
        """P: (n,3) -> Bildpunkte (n,2), Tiefe (n,)."""
        C, r, u, fw, F, size = cam
        V = np.asarray(P, dtype=float) - C
        z = V @ fw
        zz = np.maximum(z, 0.5)
        return np.stack([size[0] / 2 + F * (V @ r) / zz, size[1] / 2 - F * (V @ u) / zz], axis=1), z

    def strip(self, d, cam, line, half, fill, z=0.0, R=None, T=None):
        """Band entlang eines Linienzugs am Boden."""
        for a, b in zip(line[:-1], line[1:]):
            if T is not None and (abs(a[0] - T[0]) > R and abs(b[0] - T[0]) > R or abs(a[1] - T[1]) > R and abs(b[1] - T[1]) > R):
                continue
            dx, dy = b - a
            n = math.hypot(dx, dy)
            if n < 1e-6:
                continue
            nx, ny = -dy / n * half, dx / n * half
            ex, ey = dx / n * 0.6, dy / n * 0.6                  # kleine Ueberlappung gegen Fugen
            q = [(a[0] - ex + nx, a[1] - ey + ny, z), (b[0] + ex + nx, b[1] + ey + ny, z), (b[0] + ex - nx, b[1] + ey - ny, z), (a[0] - ex - nx, a[1] - ey - ny, z)]
            p, zc = self.proj(cam, q)
            if zc.min() > 1.0:
                d.polygon([tuple(v) for v in p], fill=fill)

    # ------------------------------------------------------------------ Figuren (flach, der Kamera zugewandt)
    @staticmethod
    def figure(d, x, y, s, coat, kind, outline=None):
        """Stehende Figur: Fusspunkt (x, y), s = Bildpixel je Meter mal Koerpergroesse."""
        def poly(pts, fill):
            d.polygon([(x + px * s, y - py * s) for px, py in pts], fill=fill, outline=outline)
        dark = tuple(int(c * 0.62) for c in coat)
        if kind == "w":                                          # langer Rock, Kopftuch
            poly([(-0.17, 0), (0.17, 0), (0.11, 0.52), (0.13, 0.80), (-0.13, 0.80), (-0.11, 0.52)], coat)
        else:
            poly([(-0.10, 0), (-0.01, 0), (-0.01, 0.46), (0.01, 0.46), (0.01, 0), (0.10, 0), (0.12, 0.46), (-0.12, 0.46)], dark)
            poly([(-0.13, 0.36), (0.13, 0.36), (0.15, 0.80), (-0.15, 0.80)], coat)
        r = 0.075 * s
        hx, hy = x, y - 0.885 * s
        d.ellipse([hx - r, hy - r, hx + r, hy + r], fill=SKIN, outline=outline)
        if kind == "h":                                          # Hut mit Krempe
            poly([(-0.13, 0.925), (0.13, 0.925), (0.13, 0.945), (0.075, 0.945), (0.07, 1.02), (-0.07, 1.02), (-0.075, 0.945), (-0.13, 0.945)], dark)
        elif kind == "c":                                        # Schirmmuetze
            poly([(-0.08, 0.925), (0.14, 0.925), (0.14, 0.94), (0.08, 0.945), (0.07, 0.99), (-0.075, 0.99)], dark)
        elif kind == "f":                                        # Fes
            poly([(-0.065, 0.93), (0.065, 0.93), (0.055, 1.02), (-0.055, 1.02)], (122, 54, 50))
        elif kind == "w":
            poly([(-0.09, 0.84), (0.09, 0.84), (0.085, 0.95), (0.0, 0.985), (-0.085, 0.95)], dark)
            d.ellipse([hx - r * 0.75, hy - r * 0.7, hx + r * 0.75, hy + r * 0.85], fill=SKIN)

    # ------------------------------------------------------------------ Bild
    def render(self, size, target, dist, az, el, men=(), cars=None, police=(), crowd=1.0, glow=1.0, mark=False, SSA=2):
        """size = (Breite, Hoehe). men = [(Index, hervorgehoben 0..1)], cars = Bogenlaenge des ersten Wagens, police = [(ux, off_m)]."""
        Wd, Hd = size[0] * SSA, size[1] * SSA
        cam = self.cam(target, dist, az, el, (Wd, Hd))
        C = cam[0]
        T = np.array(_m(*target))
        R = dist * 2.6 + 60
        im = Image.new("RGB", (Wd, Hd), GROUND)
        d = ImageDraw.Draw(im)
        for line, wd in self.roads:
            self.strip(d, cam, line, wd / 2, ROAD, 0.0, R, T)
        for line in self.river:
            self.strip(d, cam, line, 15.5, WATER_EDGE, 0.0, R, T)
        for line in self.river:
            self.strip(d, cam, line, 14.0, WATER, 0.0, R, T)
        for line, wd in self.bridges:
            self.strip(d, cam, line, wd / 2, (96, 108, 130), 0.3, R, T)
        if glow > 0.01:                                          # leuchtende Uferstrasse
            gl = Image.new("L", (Wd, Hd), 0)
            self.strip(ImageDraw.Draw(gl), cam, self.quay, 9.0, 255, 0.0, R, T)
            _, zt = self.proj(cam, [[T[0], T[1], 0]])
            gl = gl.filter(ImageFilter.GaussianBlur(max(2.0, cam[4] / float(zt[0]) * 3.6))).point(lambda v: int(v * 0.36 * glow))
            im.paste(Image.new("RGB", (Wd, Hd), WARM), (0, 0), gl)
            d = ImageDraw.Draw(im)
            core = tuple(int(g + (c - g) * (0.2 + 0.5 * glow)) for g, c in zip((120, 110, 96), WARM))
            self.strip(d, cam, self.quay, 3.4, core, 0.05, R, T)
        items = []
        for P, c, h, worship, rad in self.build:
            if abs(c[0] - T[0]) < R + rad and abs(c[1] - T[1]) < R + rad:
                items.append((float(np.hypot(c[0] - C[0], c[1] - C[1])) + 0.0, "b", (P, h, worship)))
        if crowd > 0.01:
            for x, y, ci, kind, hh in self.crowd:
                if abs(x - T[0]) < R * 0.75 and abs(y - T[1]) < R * 0.75:
                    items.append((math.hypot(x - C[0], y - C[1]), "c", (x, y, COATS[ci], kind, hh, None)))
        for ux, off in police:
            x, y = self.side(ux, off)
            items.append((math.hypot(x - C[0], y - C[1]), "c", (x, y, POLICE_BLUE, "c", 1.78, "p")))
        for i, hl in men:
            x, y = self.side(MEN[i][0], MEN[i][1] * MY * 0.92)
            items.append((math.hypot(x - C[0], y - C[1]) - 0.5, "m", (i, x, y, hl)))
        if cars is not None:
            for j in range(6):
                ux, uy = self.w.along(cars - j * CAR_GAP_M)
                ux2, uy2 = self.w.along(cars - j * CAR_GAP_M + 1.0)
                x, y = _m(ux, uy)
                x2, y2 = _m(ux2, uy2)
                items.append((math.hypot(x - C[0], y - C[1]), "a", (j, x, y, math.atan2(y2 - y, x2 - x))))
        items.sort(key=lambda it: -it[0])
        sun = np.array([0.55, -0.83])                            # Lichtrichtung in der Ebene (nur fuer die Wandtoenung)
        for _, kind, v in items:
            if kind == "b":
                P, h, worship = v
                n = len(P)
                base = np.concatenate([P, np.zeros((n, 1))], axis=1)
                top = np.concatenate([P, np.full((n, 1), h)], axis=1)
                pb, zb = self.proj(cam, base)
                pt, zt_ = self.proj(cam, top)
                if min(zb.min(), zt_.min()) < 1.5:
                    continue
                for i in range(n):
                    j = (i + 1) % n
                    ex, ey = P[j] - P[i]
                    nx, ny = ey, -ex                              # Aussennormale (Ring gegen den Uhrzeigersinn)
                    if nx * (C[0] - P[i][0]) + ny * (C[1] - P[i][1]) <= 0:
                        continue
                    ln = math.hypot(nx, ny) or 1.0
                    k = 0.5 + 0.5 * max(0.0, (nx * sun[0] + ny * sun[1]) / ln)
                    colr = tuple(int(a + (b - a) * k) for a, b in zip(WALL_DARK, WALL_LIT))
                    d.polygon([tuple(pb[i]), tuple(pb[j]), tuple(pt[j]), tuple(pt[i])], fill=colr)
                roof = [tuple(q) for q in pt]
                if worship == 2 and mark:                       # Rathaus hervorgehoben
                    d.polygon(roof, fill=(96, 92, 88))
                    d.line(roof + roof[:1], fill=WARM, width=2 * SSA)
                else:
                    d.polygon(roof, fill=(54, 62, 84) if worship == 1 else ROOF)
                    d.line(roof + roof[:1], fill=ROOF_LINE, width=SSA)
            elif kind == "c":
                x, y, coat, fk, hh, tag = v
                p, z = self.proj(cam, [[x, y, 0.0]])
                if z[0] < 2.0:
                    continue
                s = cam[4] / float(z[0]) * hh
                if tag is None and crowd < 1:
                    coat = tuple(int(GROUND[i] + (coat[i] - GROUND[i]) * crowd) for i in range(3))
                sx, sy = float(p[0][0]), float(p[0][1])
                d.ellipse([sx - 0.2 * s, sy - 0.05 * s, sx + 0.2 * s, sy + 0.05 * s], fill=(8, 11, 18))
                self.figure(d, sx, sy, s, coat, fk, outline=INK if tag else None)
            elif kind == "m":
                i, x, y, hl = v
                p, z = self.proj(cam, [[x, y, 0.0]])
                if z[0] < 2.0:
                    continue
                s = cam[4] / float(z[0]) * 1.78
                sx, sy = float(p[0][0]), float(p[0][1])
                d.ellipse([sx - 0.34 * s, sy - 0.09 * s, sx + 0.34 * s, sy + 0.09 * s], fill=(92, 64, 22))
                self.figure(d, sx, sy, s, AMBER, "c" if i % 2 else "h", outline=INK)
                if hl > 0.01:                                    # Nummer ueber dem Kopf
                    r = max(11.0 * SSA, 0.20 * s) * (0.6 + 0.4 * hl)
                    by = sy - 1.42 * s - r
                    d.line([(sx, sy - 1.08 * s), (sx, by + r)], fill=AMBER, width=max(2, int(0.03 * s)))
                    d.ellipse([sx - r - 2 * SSA, by - r - 2 * SSA, sx + r + 2 * SSA, by + r + 2 * SSA], fill=INK)
                    d.ellipse([sx - r, by - r, sx + r, by + r], fill=AMBER)
                    d.text((sx, by + r * 0.04), str(i + 1), font=font("Inter-Bold.otf", max(8, int(r * 1.25))), fill=INK, anchor="mm")
            else:
                j, x, y, ang = v
                L, B, hh = (5.2, 2.0, 1.5) if j == ARCHDUKE else (4.4, 1.8, 1.4)
                ca, sa = math.cos(ang), math.sin(ang)
                box = [(x + ca * a - sa * b, y + sa * a + ca * b) for a, b in ((-L / 2, -B / 2), (L / 2, -B / 2), (L / 2, B / 2), (-L / 2, B / 2))]
                pb, zb = self.proj(cam, [(q[0], q[1], 0.25) for q in box])
                pt, _ = self.proj(cam, [(q[0], q[1], hh) for q in box])
                if zb.min() < 2.0:
                    continue
                for a in range(4):
                    b = (a + 1) % 4
                    d.polygon([tuple(pb[a]), tuple(pb[b]), tuple(pt[b]), tuple(pt[a])], fill=(132, 138, 152))
                d.polygon([tuple(q) for q in pt], fill=CAR, outline=INK)
        return im.resize(size, Image.LANCZOS)


def lerp5(A, B, u):
    """Kamerafahrt zwischen zwei Einstellungen (ux, uy, Abstand m, Azimut, Hoehenwinkel), weich."""
    k = smoother(u)
    return tuple(a + (b - a) * k for a, b in zip(A, B))


def inset(f, name, box, alpha, cam5, title, note="Model · building heights assumed", **opts):
    """3D-Einblendung als Tafel: box = (x, y, Breite, Hoehe) des Bildes; darunter Titel und Hinweis."""
    if alpha <= 0.01:
        return
    x, y, bw, bh = box
    im = model(f.world).render((bw, bh), (cam5[0], cam5[1]), cam5[2], cam5[3], cam5[4], **opts).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([x - 10, y - 10, x + bw + 10, y + bh + 46], fill=(8, 12, 20, int(244 * alpha)), outline=BUILD_LINE + (int(255 * alpha),), width=2)
    f.img.alpha_composite(lay)
    im.putalpha(int(255 * alpha))
    f.img.alpha_composite(im, (x, y))
    if f.col is not None:
        f.col["texts"].append((name, (x - 10, y - 10, x + bw + 10, y + bh + 46)))
    f.text(name + "#a", (x, y + bh + 11), title, font("Inter-SemiBold.otf", 19), TEXT, alpha, 3, "l", shadow=False, check=False)
    f.text(name + "#b", (x + bw, y + bh + 13), note, font("Inter-Medium.otf", 15), TEXT_DIM, alpha * 0.9, 0.5, "r", shadow=False, check=False)


_models = {}


def model(world):
    if id(world) not in _models:
        _models[id(world)] = Model(world)
    return _models[id(world)]


if __name__ == "__main__":
    a = sys.argv
    w = World()
    t0 = time.time()
    im = model(w).render((960, 600), (float(a[2]), float(a[3])), float(a[4]), float(a[5]), float(a[6]),
                         men=[(i, 1.0) for i in range(6)], cars=w.s_of_x(MEN[0][0]) - 22.0, police=[(2160, 7.5), (2060, -7.0)])
    print("%.2f s" % (time.time() - t0))
    im.save(a[1])
