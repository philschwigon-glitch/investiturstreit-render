"""Schwandorf in der Oberpfalz, Samstagabend 1. August 1914 – fuer die Vogelperspektive neu gebaut (ersetzt ort.py in der neuen Machart).
Meter um 49,3270 N / 12,1090 O, x Ost, y Nord (wie data/gelaende-schwandorf.npz).
BELEGT (Lage): Gelaende (Hoehendaten), Lauf der Naab, Strassennetz und Hausgrundrisse der Altstadt, Marktplatz, Pfarrkirche St. Jakob, Blasturm, Bahnhof –
aus heutigen Kartendaten (data/schwandorf-osm.json, OpenStreetMap). ANGENOMMEN (quellen/annahmen-modell.md): welche der heutigen Haeuser 1914 standen
(genommen: Altstadtkern, Streifen zum Bahnhof, wenige Einzelhaeuser; grosse Hallen entfallen), Hoehen, Farben, Daecher, Gaerten, Aussehen von Kirche und Blasturm,
alle Menschen, Tiere und Fuhrwerke."""
import math, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import drei
from drei import Geo
import innen as I
import bauten as B
from front import _rausch

MARKT = ((-131.0, 300.0), (-103.0, 368.0), (-45.0, 440.0))                       # Achse des Marktplatzes von Suedwest nach Nordost (zur Kirche)
KIRCHE = (-21.0, 455.0); BLASTURM = (16.0, 351.0); BAHNHOF = (-356.0, -46.0); KERN = (-90.0, 380.0)
X0, X1, Y0, Y1 = -720.0, 520.0, -130.0, 830.0                                    # feiner Boden (2-m-Raster)
OHNE = ("Naabuferstraße", "Adenauerbrücke")                                        # eindeutig neuzeitliche Strassen
PASTELL = [(0.92, 0.82, 0.58), (0.86, 0.68, 0.50), (0.93, 0.89, 0.76), (0.78, 0.66, 0.50), (0.88, 0.74, 0.66), (0.70, 0.78, 0.66), (0.92, 0.76, 0.56), (0.74, 0.80, 0.86), (0.95, 0.86, 0.66), (0.84, 0.60, 0.50)]
PUTZ = [(0.84, 0.79, 0.66), (0.78, 0.72, 0.60), (0.88, 0.85, 0.76), (0.74, 0.66, 0.56), (0.82, 0.76, 0.68), (0.72, 0.70, 0.62)]
DACH = [(0.50, 0.25, 0.18), (0.45, 0.23, 0.17), (0.40, 0.22, 0.18), (0.34, 0.21, 0.19), (0.52, 0.29, 0.20)]
LADEN = [(0.22, 0.40, 0.28), (0.36, 0.24, 0.16), (0.24, 0.32, 0.46), (0.55, 0.20, 0.16)]

def rechteck(P):
    """Kleinstes umschliessendes Rechteck eines Grundrisses -> (Mitte x, y, Breite, Tiefe, Winkel): Tiefe = lange Seite, lokal +y."""
    P = np.asarray(P, float); best = None
    for k in range(len(P) - 1):
        e = P[k + 1] - P[k]; L = np.hypot(*e)
        if L < 0.5: continue
        u = e / L; v = np.array((-u[1], u[0])); a = P @ u; b = P @ v; fl = (a.max() - a.min()) * (b.max() - b.min())
        if best is None or fl < best[0]: best = (fl, u, v, a.min(), a.max(), b.min(), b.max())
    if best is None: return None
    _, u, v, a0, a1, b0, b1 = best; c = u * (a0 + a1) / 2 + v * (b0 + b1) / 2; w, d = a1 - a0, b1 - b0
    if w > d: u, v = v, -u; w, d = d, w                                           # lokal y = lange Seite
    return (float(c[0]), float(c[1]), float(w), float(d), math.atan2(v[1], v[0]) - math.pi / 2)

def stadthaus(r, w, d, hh, putz, rot, markt=False, licht=0.0):
    """Buergerhaus, lokal: Giebel bei -y (zur Strasse) und +y, First laengs y. Fenster mit Laeden, Tuer, Kamin; am Markt Ladenfront mit Markise."""
    h = Geo(); a, b = w / 2, d / 2; f = hh + (0.62 if markt else 0.52) * w; putz = np.asarray(putz, float); lad = LADEN[int(r.integers(4))] if r.random() < 0.6 else None
    h.box((-a, -b, -2.0), (a, b, hh), putz); h.box((-a - 0.04, -b - 0.04, -2.0), (a + 0.04, b + 0.04, 0.5), putz * 0.72)
    for e, yy in ((-1, -b), (1, b)): h.tris([[(-a, yy, hh), (a, yy, hh), (0, yy, f)][::-e]], putz)
    B.dach(h, a, b, hh, f, np.asarray(rot, float), ue=0.35)
    ng = max(2, int(w / 2.4)); st = int(max(1, (hh - 0.6) // 2.8))
    for e, yy in ((-1, -b), (1, b)):
        for fl in range(st):
            for i in range(ng):
                x = -a + (i + 0.5) * w / ng
                if fl == 0 and e < 0 and (markt or i == ng // 2): continue
                B.fenster(h, x, yy, 1.15 + fl * 2.8, 0, e, w=0.85, hh=1.35, laden=lad, licht=r.random() < licht)
        if f - hh > 3.2: B.fenster(h, 0.0, yy, hh + 0.5, 0, e, w=0.8, hh=1.1, laden=lad)
    ns = max(1, int(d / 3.4))
    for sd in (-1, 1):
        for fl in range(st):
            for i in range(ns):
                if r.random() < 0.25: continue
                B.fenster(h, sd * a, -b + (i + 0.5) * d / ns, 1.15 + fl * 2.8, sd, 0, w=0.8, hh=1.3, licht=r.random() < licht)
    if markt:                                                                    # Ladenfront: Schaufenster, Tuer, gestreifte Markise oder Ladenschild
        B.tuer(h, 0.0, -b, 0, -1, w=1.1, hh=2.2, col=LADEN[int(r.integers(4))])
        for sd in (-1, 1):
            if a > 2.6: h.quads([[(sd * a * 0.62 - 0.9, -b - 0.05, 0.7), (sd * a * 0.62 + 0.9, -b - 0.05, 0.7), (sd * a * 0.62 + 0.9, -b - 0.05, 2.3), (sd * a * 0.62 - 0.9, -b - 0.05, 2.3)]], B.GLAS); h.box((sd * a * 0.62 - 1.0, -b - 0.09, 2.3), (sd * a * 0.62 + 1.0, -b - 0.03, 2.42), B.RAHMEN)
        if r.random() < 0.55:
            c1 = np.array(((0.72, 0.20, 0.16), (0.20, 0.42, 0.30), (0.22, 0.34, 0.56), (0.80, 0.56, 0.16))[int(r.integers(4))]); n_ = max(6, int((w - 1.0) / 0.45)); bw = (w - 1.0) / n_
            for k in range(n_): x0 = -a + 0.5 + k * bw; h.quads([[(x0, -b - 0.05, 2.95), (x0 + bw, -b - 0.05, 2.95), (x0 + bw, -b - 1.9, 2.45), (x0, -b - 1.9, 2.45)][::-1]], c1 if k % 2 == 0 else (0.93, 0.90, 0.82))
        else: h.box((-a * 0.6, -b - 0.12, 2.75), (a * 0.6, -b - 0.04, 3.2), (0.20, 0.16, 0.12)); h.box((-a * 0.56, -b - 0.14, 2.80), (a * 0.56, -b - 0.11, 3.15), (0.86, 0.78, 0.56))
    else: B.tuer(h, 0.0, -b, 0, -1, w=1.0, hh=2.05)
    kam = []
    for k in range(1 if d < 13 else 2): B.kamin(h, r.uniform(-a * 0.5, a * 0.5), -b + d * (0.3 + 0.4 * k) + r.uniform(-1, 1), hh + 0.4 * (f - hh), f + 0.9, rauch=kam)
    return h, kam

def laubbaum(r, gr=1.0, obst=False, farben=None):
    if drei.LOOK:                                                                                                                 # Runde 7: weiche Krone (natur.baum); die alten Zufallszahlen werden weiter verbraucht, damit der Ort aller Baeume gleich bleibt
        import natur; hh = (2.2 if obst else r.uniform(3.2, 5.0)) * gr; r.integers(4); r.uniform(-0.15, 0.15, 2); rr = (1.7 if obst else r.uniform(2.3, 3.2)) * gr; r.uniform(0, 1, (9 if not obst else 6) * 5)
        return natur.baum(np.random.default_rng(int(hh * 1000 + rr * 77)), hh, rr * 1.12, farben or natur.GRUEN, 1, "breit" if obst else "rund")
    g = Geo(); hh = (2.2 if obst else r.uniform(3.2, 5.0)) * gr; c0 = np.array(((0.20, 0.36, 0.14), (0.24, 0.40, 0.16), (0.17, 0.31, 0.13), (0.28, 0.41, 0.17))[int(r.integers(4))])
    I.limb(g, (0, 0, 0), (r.uniform(-0.15, 0.15), r.uniform(-0.15, 0.15), hh), 0.20 * gr, 0.12 * gr, (0.27, 0.20, 0.14), 6); rr = (1.7 if obst else r.uniform(2.3, 3.2)) * gr
    for k in range(9 if not obst else 6):
        a = r.uniform(0, 6.283); d = r.uniform(0.0, 0.75) * rr; z = hh + r.uniform(-0.2, 0.9) * rr; s = r.uniform(0.5, 0.72) * rr; b = Geo(); b.sphere((0, 0, 0), 1.0, c0 * (0.78 + 0.5 * (z - hh + 0.2 * rr) / (1.1 * rr)) * r.uniform(0.92, 1.08), 0.0, 8, 6)
        I.add(g, b, I.tr(d * math.cos(a), d * math.sin(a), z) @ I.sc(s, s, s * 0.82))
    return g

class Schwandorf:
    def __init__(self, R):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-schwandorf.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"])
        self.osm = json.load(open(os.path.join(drei.ROOT, "data", "schwandorf-osm.json"))); self.rng = np.random.default_rng(1914); self.kamine = []
        self._raster(); self._gelaende(); self._stadt(); self._baeume()

    def h(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1
        u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv
    def p3(self, x, y, dz=0.0): return (float(x), float(y), float(self.h(x, y)) + dz)
    def markt(self, s, q=0.0, dz=0.0):
        """Punkt auf dem Marktplatz: s = 0..1 laengs der Achse (Suedwest -> Kirche), q = Meter quer (+ = links der Achse)."""
        P = np.asarray(MARKT, float); L = np.hypot(*(P[1:] - P[:-1]).T); u = s * L.sum(); k = 0 if u < L[0] else 1; u = u if k == 0 else u - L[0]; e = (P[k + 1] - P[k]) / L[k]; p = P[k] + e * u + np.array((-e[1], e[0])) * q; return self.p3(p[0], p[1], dz)

    def band(self, x, y, breite=120.0):
        """Liegt der Punkt im Streifen zwischen Altstadt und Bahnhof (Bahnhofsviertel, seit 1859)?"""
        bx, by = BAHNHOF; t = ((x + 150) * (bx + 150) + (y - 300) * (by - 300)) / ((bx + 150) ** 2 + (by - 300) ** 2); return 0.0 <= t <= 1.05 and abs((x + 150) * (by - 300) - (y - 300) * (bx + 150)) / math.hypot(bx + 150, by - 300) < breite
    # ------------------------------------------------------------------------------------------------ Raster (1 m) aus dem Stadtplan
    def _raster(self):
        W, H = int(X1 - X0), int(Y1 - Y0); T = lambda p: (p[0] - X0, Y1 - p[1]); o = self.osm
        def bild(): im = Image.new("L", (W, H), 0); return im, ImageDraw.Draw(im)
        iw, dw = bild(); is_, ds = bild(); ih, dh = bild(); ib, db = bild(); im_, dm = bild()
        for w in o["wasser"]:
            P = [T(p) for p in w["p"]]
            if w["art"] == "river": dw.line(P, fill=255, width=26)
            elif w["art"] in ("water", "ufer_outer") and len(P) > 3: dw.polygon(P, fill=255)
        br = {"primary": 9, "secondary": 9, "tertiary": 8, "residential": 6, "unclassified": 6, "living_street": 6, "pedestrian": 6}; self.wege = []
        for w in o["weg"]:
            if w["name"] in OHNE or w["art"] not in br and not (w["art"] == "footway" and w["name"]): continue
            mp = np.asarray(w["p"], float).mean(0); fern = math.hypot(mp[0] - KERN[0], mp[1] - KERN[1]) > 330.0 and not self.band(mp[0], mp[1], 150.0)
            if fern and w["art"] not in ("primary", "secondary", "tertiary"): continue                                                # ausserhalb von Altstadt und Bahnhofsviertel nur die Landstrassen (die Siedlungsstrassen sind neuzeitlich)
            P = [T(p) for p in w["p"]]
            if w["fl"] == "yes" and len(P) > 3: ds.polygon(P, fill=255); dm.polygon(P, fill=255); continue
            ds.line(P, fill=255, width=br.get(w["art"], 3), joint="curve"); self.wege.append(np.asarray(w["p"], float))
            if w["name"] == "Marktplatz": dm.line(P, fill=255, width=16, joint="curve")
        for b in o["bahn"]: db.line([T(p) for p in b], fill=255, width=3)
        for hs in o["haus"]: dh.polygon([T(p) for p in hs["p"]], fill=255)
        def feld(im, bl): a = np.asarray(im.filter(ImageFilter.GaussianBlur(bl)), np.float32) / 255.0; return a[::-1]                # Zeile 0 = Y0
        self.r_wasser = feld(iw, 1.6); self.r_weg = np.maximum(feld(is_, 1.3), feld(im_, 1.5)); self.r_markt = feld(im_, 2.0); self.r_haus = feld(ih, 5.0); self.r_bahn = feld(ib, 1.4); self.r_schotter = feld(ib, 7.0)
    def ras(self, F, x, y):
        i = np.clip((np.asarray(x) - X0).astype(int), 0, F.shape[1] - 1); j = np.clip((np.asarray(y) - Y0).astype(int), 0, F.shape[0] - 1); return F[j, i]

    def _gelaende(self):
        R = self.R; Rn = _rausch
        # ---- grobes Gelaende (20 m) mit Feldern, Wald, Naab – unter dem feinen Stadtboden ausgespart
        st = 2; Z = self.Z[::st, ::st].copy(); n = Z.shape[0]; gk = np.linspace(-self.r, self.r, n); X, Y = np.meshgrid(gk, gk)
        im = Image.new("L", (n, n), 0); dr = ImageDraw.Draw(im); S = lambda p: ((p[0] + self.r) / (self.d * st), n - 1 - (p[1] + self.r) / (self.d * st))
        for w in self.osm["wasser"]:
            if w["art"] == "river": dr.line([S(p) for p in w["p"]], fill=255, width=3)
        nb = np.asarray(im.filter(ImageFilter.GaussianBlur(0.8)), np.float32)[::-1] / 255.0; aue = np.asarray(im.filter(ImageFilter.GaussianBlur(9)), np.float32)[::-1] / 255.0 * 6.0
        a = Rn(X, Y, 210.0, 4); b = Rn(X, Y, 60.0, 6); c = Rn(X, Y, 900.0, 9)
        feld = np.where((a < 0.33)[..., None], np.array([0.56, 0.47, 0.24]), np.where((a < 0.66)[..., None], np.array([0.29, 0.39, 0.17]), np.array([0.38, 0.43, 0.20])))                   # reifes Korn, Wiese, Klee – Anfang August
        aw = np.clip((a - 0.30) / 0.06, 0, 1)[..., None] * (1 - np.clip((a - 0.63) / 0.06, 0, 1)[..., None]); feld = feld * 0.0 + (np.array([0.56, 0.47, 0.24]) * (1 - np.clip((a - 0.30) / 0.06, 0, 1)[..., None]) + np.array([0.29, 0.39, 0.17]) * aw + np.array([0.38, 0.43, 0.20]) * np.clip((a - 0.63) / 0.06, 0, 1)[..., None])
        wald = np.clip((Z - 386.0) / 18.0, 0, 1) * (Rn(X, Y, 300.0, 8) > 0.25); C = feld * (0.85 + 0.25 * b)[..., None] * (0.92 + 0.16 * c)[..., None]; C = C * (1 - wald[..., None]) + np.array([0.11, 0.21, 0.10]) * (0.8 + 0.4 * b)[..., None] * wald[..., None]
        au = np.clip(aue, 0, 1)[..., None]; C = C * (1 - 0.6 * au) + np.array([0.25, 0.38, 0.16]) * 0.6 * au; wn = np.clip(nb * 2.2, 0, 1)[..., None]; C = C * (1 - wn) + np.array([0.21, 0.31, 0.38]) * wn; self.waldp = (X[wald > 0.5], Y[wald > 0.5])
        self.c_grob = C; self.n_grob = n; Z = Z - 0.5; P = np.stack([X, Y, Z], -1); gg = Geo(); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        mx, my = Q[:, :, 0].mean(1), Q[:, :, 1].mean(1); ok = ~((mx > X0 + 40) & (mx < X1 - 40) & (my > Y0 + 40) & (my < Y1 - 40)); Q, CQ = Q[ok], CQ[ok]
        gg.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        r = self.r; F = 60000.0; zr = 356.0; cr = (0.33, 0.40, 0.20)
        for (p, q, c_, d_) in (((-F, -F), (F, -F), (F, -r), (-F, -r)), ((-F, r), (F, r), (F, F), (-F, F)), ((-F, -r), (-r, -r), (-r, r), (-F, r)), ((r, -r), (F, -r), (F, r), (r, r))): gg.quads([[(*p, zr), (*q, zr), (*c_, zr), (*d_, zr)]], cr)
        self.m_grob = R.mesh(gg)
        # ---- feiner Stadtboden (2 m): Strassen, Markt-Pflaster, Hofraum, Gaerten, Ufer, Wasser, Gleise – alles mit weichen Uebergaengen
        s2 = 2.0; gx = np.arange(X0, X1 + s2, s2); gy = np.arange(Y0, Y1 + s2, s2); XX, YY = np.meshgrid(gx, gy); ZZ = self.h(XX, YY)
        wa = self.ras(self.r_wasser, XX, YY); we = self.ras(self.r_weg, XX, YY); mk = self.ras(self.r_markt, XX, YY); ha = self.ras(self.r_haus, XX, YY); ba = self.ras(self.r_bahn, XX, YY); sc = self.ras(self.r_schotter, XX, YY)
        n1 = Rn(XX, YY, 40.0, 31); n2 = Rn(XX + 300, YY - 90, 9.0, 32); n3 = Rn(XX - 700, YY + 40, 3.0, 33); kern = np.exp(-(np.hypot(XX - KERN[0], YY - KERN[1]) / 420.0) ** 2)
        gruen = np.array((0.27, 0.37, 0.17))[None, None] * (0.86 + 0.30 * (n1 - 0.5) + 0.22 * (n2 - 0.5) + 0.14 * (n3 - 0.5))[..., None]; korn = np.array((0.52, 0.45, 0.24))[None, None] * (0.9 + 0.2 * n2)[..., None]
        fl = np.clip((n1 - 0.52) / 0.08, 0, 1)[..., None] * (1 - kern[..., None]); C = gruen * (1 - 0.7 * fl) + korn * 0.7 * fl
        hof = np.clip(ha * 2.6, 0, 1)[..., None] * (0.55 + 0.45 * kern[..., None]); C = C * (1 - hof) + np.array((0.52, 0.46, 0.36))[None, None] * (0.9 + 0.2 * n3)[..., None] * hof
        sch = np.clip(sc * 3.0, 0, 1)[..., None]; C = C * (1 - sch) + np.array((0.42, 0.39, 0.36))[None, None] * (0.92 + 0.16 * n3)[..., None] * sch; gl = np.clip(ba * 1.6, 0, 1)[..., None]; C = C * (1 - gl) + np.array((0.20, 0.19, 0.19))[None, None] * gl
        st_ = np.clip(we * 1.5, 0, 1)[..., None]; C = C * (1 - st_) + np.array((0.66, 0.61, 0.52))[None, None] * (0.93 + 0.14 * n3)[..., None] * st_
        pf = np.clip(mk * 1.4, 0, 1)[..., None]; C = C * (1 - pf) + np.array((0.60, 0.57, 0.52))[None, None] * (0.90 + 0.20 * n3)[..., None] * pf
        w_ = np.clip(wa * 1.5, 0, 1); bruecke = np.clip(we * 2.0, 0, 1); w_ = w_ * (1 - bruecke); ufer = np.clip(wa * 4.0, 0, 1)[..., None] * (1 - w_[..., None]); C = C * (1 - 0.5 * ufer) + np.array((0.33, 0.36, 0.22))[None, None] * 0.5 * ufer
        C = C * (1 - w_[..., None]) + np.array((0.20, 0.30, 0.36))[None, None] * (0.94 + 0.12 * n2)[..., None] * w_[..., None]; ZZ = ZZ - 1.3 * w_
        ra = np.minimum.reduce([XX - X0, X1 - XX, YY - Y0, Y1 - YY]); ZZ = ZZ - 0.5 * (1 - np.clip(ra / 30.0, 0, 1))
        u = (XX + self.r) / (self.d * 2); v = (YY + self.r) / (self.d * 2); i = np.clip(np.floor(u).astype(int), 0, self.n_grob - 2); j = np.clip(np.floor(v).astype(int), 0, self.n_grob - 2); fu = (u - i)[..., None]; fv = (v - j)[..., None]; G_ = self.c_grob
        Cg = G_[j, i] * (1 - fu) * (1 - fv) + G_[j, i + 1] * fu * (1 - fv) + G_[j + 1, i] * (1 - fu) * fv + G_[j + 1, i + 1] * fu * fv; k_ = np.clip((ra - 20.0) / 140.0, 0, 1)[..., None]; k_ = k_ * k_ * (3 - 2 * k_)
        k_ = np.maximum(k_, np.clip(np.maximum(we, wa) * 1.5, 0, 1)[..., None] * np.clip(ra / 30.0, 0, 1)[..., None]); C = C * k_ + Cg * (1 - k_)                                   # zum Rand hin in die Farben des groben Gelaendes uebergehen (kein sichtbares Rechteck); Strassen und Fluss laufen bis fast an den Rand                             # am Rand auf den groben Boden absinken (keine Stufe)
        P = np.stack([XX, YY, ZZ], -1); gf = Geo(); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gf.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]])); self.m_fein = R.mesh(gf)

    def _stadt(self):
        R = self.R; r = self.rng; g = Geo(); P0 = np.asarray(MARKT, float); self.haeuser = []; self.recht = []; B.GLUT.clear()
        def am_markt(x, y): return float(self.ras(self.r_markt, x, y)) > 0.0 or min(np.hypot(x - p[0], y - p[1]) for p in (P0[0], (P0[0] + P0[1]) / 2, P0[1], (P0[1] + P0[2]) / 2, P0[2])) < 34.0
        wp = np.concatenate(self.wege); bx, by = BAHNHOF
        for hs in self.osm["haus"]:
            q = rechteck(hs["p"])
            if q is None: continue
            x, y, w, d, ang = q; fl = w * d; dk = math.hypot(x - KERN[0], y - KERN[1]); name = hs["name"]
            if name in ("St. Jakob", "Blasturm") or w < 3.5 or d < 4.5: continue
            band = self.band(x, y)
            kern = dk < 300.0 and y < 640
            if not (kern and fl < 1500 or band and fl < 1100 or fl < 420 and r.random() < 0.07 and min(x - X0, X1 - x, y - Y0, Y1 - y) > 60): continue                       # Auswahl 1914: ANGENOMMEN
            if float(self.ras(self.r_wasser, x, y)) > 0.4: continue
            i = int(np.argmin(np.hypot(wp[:, 0] - x, wp[:, 1] - y))); vx, vy = wp[i, 0] - x, wp[i, 1] - y; fy = (-math.sin(ang), math.cos(ang))               # lokale +y-Richtung in der Welt; Giebel (-y) zur naechsten Strasse
            if vx * fy[0] + vy * fy[1] > 0: ang += math.pi
            mk = am_markt(x, y); w2, d2 = min(w, 15.0), min(d, 34.0); hh = (r.uniform(7.6, 10.6) if mk else r.uniform(5.2, 8.2) if kern else r.uniform(4.4, 6.6)) * (1.0 if w2 > 6 else 0.8)
            putz = np.array(PASTELL[int(r.integers(len(PASTELL)))] if mk else PUTZ[int(r.integers(len(PUTZ)))]) * r.uniform(0.94, 1.04)
            if w > 15.0:                                                                                                     # breite Bauten: zwei Firste nebeneinander statt eines Riesendachs
                for sd in (-0.25, 0.25):
                    hg, kam = stadthaus(r, w / 2, d2, hh, putz, DACH[int(r.integers(len(DACH)))], False, 0.03); z = float(self.h(x, y)); c_, s_ = math.cos(ang), math.sin(ang); xx, yy = x + sd * w * c_, y + sd * w * s_
                    M = I.tr(xx, yy, z) @ I.rz(ang); I.add(g, hg, M); B.glut(hg, M, 0.10); self.kamine += [tuple((M @ np.array([k[0], k[1], k[2], 1.0]))[:3]) for k in kam]
            else:
                hg, kam = stadthaus(r, w2, d2, hh, putz, DACH[int(r.integers(len(DACH)))], mk, 0.03); z = float(self.h(x, y)); M = I.tr(x, y, z) @ I.rz(ang); I.add(g, hg, M); B.glut(hg, M, 0.10); self.kamine += [tuple((M @ np.array([k[0], k[1], k[2], 1.0]))[:3]) for k in kam]
            self.haeuser.append((x, y, max(w, d) / 2 + 1.0)); self.recht.append((x, y, w / 2, d2 / 2, ang))
        # ---- Pfarrkirche St. Jakob: Langhaus mit Chor, Turm mit Spitzhelm (Aussehen ANGENOMMEN)
        kx, ky = KIRCHE; z = float(self.h(kx, ky)); k = Geo(); st = (0.80, 0.77, 0.70); k.box((-8, -19, -2), (8, 15, 13), st); k.tris([[(-8, -19, 13), (8, -19, 13), (0, -19, 22)], [(8, 15, 13), (-8, 15, 13), (0, 15, 22)]], st); B.dach(k, 8, 17, 13, 22, np.array((0.42, 0.23, 0.18)), ue=0.4)
        k.box((-5.5, 15, -2), (5.5, 24, 11), st); k.tris([[(-5.5, 15, 11), (5.5, 15, 11), (0, 18, 18)], [(5.5, 15, 11), (5.5, 24, 11), (0, 18, 18)], [(5.5, 24, 11), (-5.5, 24, 11), (0, 18, 18)], [(-5.5, 24, 11), (-5.5, 15, 11), (0, 18, 18)]], (0.42, 0.23, 0.18))
        for yy in (-13, -7, -1, 5, 11):
            for sd in (-1, 1): k.quads([[(sd * 8.05, yy - 0.8, 4.0), (sd * 8.05, yy + 0.8, 4.0), (sd * 8.05, yy + 0.8, 10.0), (sd * 8.05, yy - 0.8, 10.0)][::sd]], (0.12, 0.14, 0.20))
        k.box((-4.5, -28, -2), (4.5, -19, 36), (0.76, 0.73, 0.66)); k.box((-4.9, -28.4, 30), (4.9, -18.6, 30.6), (0.60, 0.58, 0.54))
        for (nx, ny) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cx, cy = nx * 4.56, -23.5 + ny * 4.56; tx, ty = -ny, nx; k.quads([[(cx - tx * 1.0, cy - ty * 1.0, 31.5), (cx + tx * 1.0, cy + ty * 1.0, 31.5), (cx + tx * 1.0, cy + ty * 1.0, 34.6), (cx - tx * 1.0, cy - ty * 1.0, 34.6)]], (0.10, 0.10, 0.12))
            k.quads([[(cx - tx * 1.4, cy - ty * 1.4, 24.0), (cx + tx * 1.4, cy + ty * 1.4, 24.0), (cx + tx * 1.4, cy + ty * 1.4, 26.8), (cx - tx * 1.4, cy - ty * 1.4, 26.8)]], (0.90, 0.88, 0.80))
        for zc in (12.0, 21.5): k.box((-4.75, -28.25, zc), (4.75, -18.75, zc + 0.45), (0.62, 0.60, 0.55))                                       # Gesimse und Lichtschlitze am Turmschaft (ANGENOMMEN): von unten als Turm lesbar
        for (nx, ny) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            cx, cy = nx * 4.56, -23.5 + ny * 4.56; tx, ty = -ny, nx
            for z0_ in (7.0, 15.5): k.quads([[(cx - tx * 0.32, cy - ty * 0.32, z0_), (cx + tx * 0.32, cy + ty * 0.32, z0_), (cx + tx * 0.32, cy + ty * 0.32, z0_ + 2.6), (cx - tx * 0.32, cy - ty * 0.32, z0_ + 2.6)]], (0.12, 0.13, 0.17))
        sp = (0.30, 0.36, 0.34); A_ = [(-4.7, -28.2, 36), (4.7, -28.2, 36), (4.7, -18.8, 36), (-4.7, -18.8, 36)]; top = (0, -23.5, 56)
        k.tris([[A_[i], A_[(i + 1) % 4], top] for i in range(4)], sp); I.limb(k, top, (0, -23.5, 58.5), 0.08, 0.05, (0.85, 0.70, 0.25), 5); k.sphere((0, -23.5, 56.6), 0.45, (0.85, 0.70, 0.25), 0.3, 8, 6)
        ang = math.atan2(P0[2][1] - P0[1][1], P0[2][0] - P0[1][0]) - math.pi / 2; I.add(g, k, I.tr(kx, ky, z) @ I.rz(ang)); self.haeuser.append((kx, ky, 26.0)); self.turmuhr = (kx + 23.5 * math.sin(ang), ky - 23.5 * math.cos(ang), z + 25.4)   # Turm steht am Marktende des Langhauses (ANGENOMMEN; so schliesst er den Platz ab)
        # ---- Blasturm: runder Wehrturm mit Kegeldach und Tuermerstube (Aussehen ANGENOMMEN)
        tx_, ty_ = BLASTURM; z = float(self.h(tx_, ty_)); t_ = Geo(); t_.revolve([(4.2, -2.0), (4.0, 14.0), (4.6, 15.0), (4.6, 18.5), (4.9, 18.6)], 18, (0.70, 0.66, 0.58)); t_.revolve([(5.2, 18.5), (0.0, 27.5)], 18, (0.40, 0.22, 0.17))
        for a in range(6): an = a * math.pi / 3; t_.quads([[(4.66 * math.cos(an - 0.12), 4.66 * math.sin(an - 0.12), 16.0), (4.66 * math.cos(an + 0.12), 4.66 * math.sin(an + 0.12), 16.0), (4.66 * math.cos(an + 0.12), 4.66 * math.sin(an + 0.12), 17.5), (4.66 * math.cos(an - 0.12), 4.66 * math.sin(an - 0.12), 17.5)]], (0.10, 0.10, 0.12))
        I.add(g, t_, I.tr(tx_, ty_, z)); self.haeuser.append((tx_, ty_, 6.0))
        self.m_stadt = R.mesh(g); gl = Geo()
        if B.GLUT: gl.quads([q for q in B.GLUT] + [q[::-1] for q in B.GLUT], (1.0, 0.78, 0.42), 1.6)
        self.m_glut = R.mesh(gl) if B.GLUT else None

    def frei(self, x, y, rand=1.5):
        """Ist der Punkt frei (kein Haus, kein Wasser, keine Strasse)?"""
        if float(self.ras(self.r_wasser, x, y)) > 0.05 or float(self.ras(self.r_weg, x, y)) > 0.05 or float(self.ras(self.r_bahn, x, y)) > 0.05: return False
        return all(math.hypot(x - hx, y - hy) > rr * 0.8 + rand for hx, hy, rr in self.haeuser if abs(x - hx) < 40 and abs(y - hy) < 40)
    def wandfern(self, x, y, rand=3.0):
        """Abstand zu jeder Hauswand (echtes Rechteck, nicht der Umkreis) mindestens rand? Fuer Baeume: sonst steht ein Stamm in Markise oder Mauer (Rueckmeldung Video 14)."""
        for hx, hy, a, b, ang in self.recht:
            if abs(x - hx) > 45 or abs(y - hy) > 45: continue
            c, s_ = math.cos(ang), math.sin(ang); lx = (x - hx) * c + (y - hy) * s_; ly = -(x - hx) * s_ + (y - hy) * c
            if abs(lx) < a + rand and abs(ly) < b + rand: return False
        return True
    def _baeume(self):
        R = self.R; r = self.rng; arten = [laubbaum(r, gr) for gr in (0.8, 1.0, 1.25)] + [laubbaum(r, 1.0, obst=True)]; L = [[] for _ in arten]
        n = 0
        while n < 1500:                                                                   # Gaerten, Hoefe, Ufer, Feldraine
            x = r.uniform(X0 + 10, X1 - 10); y = r.uniform(Y0 + 10, Y1 - 10); hsd = float(self.ras(self.r_haus, x, y)); n += 1
            if not self.frei(x, y, 2.5): continue
            ufer = float(self.ras(self.r_wasser, x, y)) > 0.002
            if hsd < 0.03 and not ufer and r.random() < 0.8: continue
            k = 3 if (hsd > 0.05 and r.random() < 0.6) else int(r.integers(3)); L[k].append((x, y, float(self.h(x, y)), r.uniform(0.85, 1.2), r.uniform(0.9, 1.08), r.uniform(0.9, 1.08), r.uniform(0.9, 1.05)))
        vor = sum(len(l) for l in L); L = [[b for b in l if self.wandfern(b[0], b[1], 2.2 + 1.3 * b[3])] for l in L]; self.baum_weg = vor - sum(len(l) for l in L)   # nachtraeglich aussieben (Zufallsfolge bleibt gleich)
        wx, wy = self.waldp; idx = r.choice(len(wx), min(len(wx), 5000), replace=False)
        for i in idx:
            for _ in range(2): x = wx[i] + r.uniform(-10, 10); y = wy[i] + r.uniform(-10, 10); L[int(r.integers(3))].append((x, y, float(self.h(x, y)) - 0.5, r.uniform(1.6, 2.6), 0.62, 0.8, 0.62))
        self.m_baum = [R.mesh(a, instances=np.asarray(l, np.float32)) for a, l in zip(arten, L) if len(l)]
        self._baum_L = (arten, L)
    def baeume_ohne(self, weg):
        """Runde 7c: Baeume entfernen, die einer Einstellung im Weg stehen (weg(x, y) -> True). Die Zufallsfolge der Stadt bleibt, wie sie ist."""
        arten, L = self._baum_L; L = [[b for b in l if not weg(b[0], b[1])] for l in L]; self._baum_L = (arten, L)
        self.m_baum = [self.R.mesh(a, instances=np.asarray(l, np.float32)) for a, l in zip(arten, L) if len(l)]

    def licht(self, sel=17.0, saz=291.0):
        """Samstagabend, 1. August (gegen 19 Uhr Ortszeit): tiefe Sonne im Westnordwesten, warmes Licht, lange Schatten."""
        import gemein; gemein.licht(self.R, sonne=(saz, sel)); e = self.R.env; h = min(1.0, max(0.0, (sel - 22.0) / 18.0)) if drei.LOOK else 0.0                              # Runde 7d: die warme Aufhellung gilt dem Abend; bei hoher Sonne (Bahnhof, Meldestelle) faerbte sie Wiesen gelbgruen und Pflaster weiss
        mix = lambda a_, b_: tuple(x + (y - x) * h for x, y in zip(a_, b_))
        e["skyCol"] = tuple(c * k for c, k in zip(e["skyCol"], mix((2.2, 1.75, 1.3), (1.55, 1.30, 1.02)))); e["gndCol"] = tuple(c * k for c, k in zip(e["gndCol"], mix((2.6, 2.1, 1.7), (1.55, 1.38, 1.18)))); e["sunCol"] = tuple(c * (1.15 - 0.30 * h) for c in e["sunCol"]); self.R.lights = []
    def schatten(self, center=None, radius=520.0):
        c = center or (KERN[0], KERN[1], 365.0); self.R.sonne([self.m_stadt, self.m_fein], center=c, radius=radius, soft=0.6 * radius / 520.0)
    def bild(self, cam, t=0.0, fog=None):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog if fog is not None else 0.5 / max(cam.dist * 4.0, 1400.0))
        R.draw(self.m_grob); R.draw(self.m_fein); R.draw(self.m_stadt)
        if self.m_glut is not None: R.draw(self.m_glut, alpha=0.55, lit=0.0)
        bt = getattr(self, "baum_tint", None)                                                 # Runde 7e: Szenen mit tiefer Abendsonne koennen das Laub abtoenen (sonst neongruen); Vorgabe = unveraendert
        for m in self.m_baum: R.draw(m) if bt is None else R.draw(m, tint=bt)
