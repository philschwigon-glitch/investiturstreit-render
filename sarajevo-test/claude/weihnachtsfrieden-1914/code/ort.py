"""Schwandorf in der Oberpfalz, Sommer 1914 (echtes Gelaende, data/gelaende-schwandorf.npz; Meter um 49,3270 N / 12,1090 O, x Ost, y Nord).
Belegt: Gelaende (Naabtal im Westen, Weinberg im Osten), dass es Marktplatz, Pfarrkirche St. Jakob und Blasturm gibt.
ANGENOMMEN (quellen/annahmen-modell.md): Lauf der Naab im Talboden, Grundriss des Markts und der Gassen, Aussehen aller Haeuser –
der Stadtplan ist SCHEMATISCH (die Kartendaten waren hier nicht abrufbar)."""
import math, os
import numpy as np
import drei
from drei import Geo
import innen as I
from front import _sm, _rausch, _glatt, augen
from PIL import Image, ImageDraw, ImageFont

def _schrift(groesse, fett=True):
    for p in ("/usr/share/fonts/truetype/unifrakturmaguntia/UnifrakturMaguntia.ttf",) if fett == "fraktur" else ():
        if os.path.exists(p): return ImageFont.truetype(p, groesse)
    for p in ("/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf" if fett else "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if os.path.exists(p): return ImageFont.truetype(p, groesse)
    return ImageFont.load_default()
def blatt(w, h, zeilen, spalten=0, seed=1, rahmen=True):
    """Druckblatt als Graustufenbild (w x h Bildpunkte). zeilen = [(Text, Groesse, fett, Abstand danach)] oder ("-", 0, 0, Abstand) fuer eine Linie;
    spalten > 0: der Rest wird mit Spalten aus Textbalken gefuellt (unleserlicher Fliesstext)."""
    im = Image.new("L", (w, h), 255); d = ImageDraw.Draw(im); y = int(h * 0.05); r = np.random.default_rng(seed)
    if rahmen: d.rectangle((int(w * 0.03), int(h * 0.022), int(w * 0.97), int(h * 0.978)), outline=0, width=max(2, w // 160))
    for txt, gr, fett, ab in zeilen:
        if txt == "-": d.line((w * 0.10, y, w * 0.90, y), fill=0, width=max(2, w // 200)); y += int(ab * h); continue
        f = _schrift(int(gr * w), fett); b = d.textbbox((0, 0), txt, font=f); d.text(((w - (b[2] - b[0])) / 2 - b[0], y - b[1]), txt, fill=0, font=f); y += (b[3] - b[1]) + int(ab * h)
    if spalten:
        x0, x1 = w * 0.09, w * 0.91; sw = (x1 - x0) / spalten; lh = max(5, int(h * 0.017)); yy = y
        while yy < h * 0.93:
            for c in range(spalten):
                x = x0 + c * sw + sw * 0.05; e = x0 + (c + 1) * sw - sw * 0.05
                while x < e - 6: l = min(r.uniform(0.06, 0.22) * sw, e - x); d.rectangle((x, yy, x + l, yy + lh * 0.42), fill=0); x += l + sw * 0.035
            yy += lh
    return im
DRUCK_TEXTUR = __import__("os").environ.get("DRUCK_ALT") is None
def druck(g, im, O, U, V, N, papier=(0.92, 0.89, 0.78), tinte=(0.09, 0.08, 0.08), emi=0.25, hub=0.006):
    """Druckbild als Geometrie: Papier-Rechteck (Ecke O oben links, U = ganze Breite, V = ganze Hoehe nach unten, N = Normale) und die Schrift
    als flache Rechtecke je Bildzeile (Laufstrecken dunkler Punkte) knapp davor."""
    O, U, V, N = (np.asarray(x, float) for x in (O, U, V, N))
    if DRUCK_TEXTUR:                                                                             # Runde 12 (Nutzer: Zeitungen/Anschlag flimmern): EIN Rechteck mit Textur (Mipmaps) statt Rechtecke je Bildzeile
        t = 1.0 - np.asarray(im.convert("L") if hasattr(im, "convert") else im, np.float32) / 255.0; pa, ti = np.asarray(papier, np.float32), np.asarray(tinte, np.float32)
        g.decal(O, U, V, drei.druckbild(pa * (1 - t[..., None]) + ti * t[..., None]), emi, N, True, papier); return 1
    A = np.asarray(im) < 128; H, W = A.shape
    g.quads([[O, O + V, O + U + V, O + U], [O, O + U, O + U + V, O + V]], papier, emi); Q = []; P0 = O + N * hub
    j = 0
    while j < H:
        k = j + 1
        while k < H and k - j < 3 and np.array_equal(A[k], A[j]): k += 1                       # gleiche Zeilen zusammenfassen
        d = np.diff(np.concatenate([[0], A[j].astype(np.int8), [0]])); a = np.where(d == 1)[0]; b = np.where(d == -1)[0]
        for x0, x1 in zip(a, b): p = P0 + U * (x0 / W) + V * (j / H); q4 = [p, p + V * ((k - j) / H), p + U * ((x1 - x0) / W) + V * ((k - j) / H), p + U * ((x1 - x0) / W)]; Q.append(q4); Q.append(q4[::-1])
        j = k
    if Q: g.quads(Q, tinte)
    return len(Q)

M0, M1 = np.array((-160.0, 55.0)), np.array((95.0, -64.0))            # Achse des Marktplatzes: unten (West) -> oben (Ost, zur Kirche)
NAAB = [(-560, 4000), (-520, 3000), (-640, 2200), (-500, 1500), (-380, 900), (-430, 300), (-380, -200), (-470, -800), (-620, -1500), (-520, -2300), (-640, -3200), (-560, -4000)]
BLASTURM = (330.0, 95.0); KIRCHE = (150.0, -90.0)

def haus(g, x, y, z, w, d, h, ang, col, roof, fenster=True, r=None, seiten=False):
    """Giebelhaus: First laengs d, Giebel nach vorn/hinten (lokal -y = vorn). ang in Grad."""
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    def T(p): return (x + p[0] * c - p[1] * s, y + p[0] * s + p[1] * c, z + p[2])
    a, b = w / 2, d / 2; f = h + 0.48 * w; col = np.asarray(col, float); dk = col * 0.88
    g.quads([[T((-a, -b, -1.5)), T((a, -b, -1.5)), T((a, -b, h)), T((-a, -b, h))], [T((a, b, -1.5)), T((-a, b, -1.5)), T((-a, b, h)), T((a, b, h))]], col)
    g.quads([[T((a, -b, -1.5)), T((a, b, -1.5)), T((a, b, h)), T((a, -b, h))], [T((-a, b, -1.5)), T((-a, -b, -1.5)), T((-a, -b, h)), T((-a, b, h))]], dk)
    g.tris([[T((-a, -b, h)), T((a, -b, h)), T((0, -b, f))], [T((a, b, h)), T((-a, b, h)), T((0, b, f))]], col)
    o = 0.3; g.quads([[T((-a - o, -b - o, h - 0.15)), T((0, -b - o, f + 0.02)), T((0, b + o, f + 0.02)), T((-a - o, b + o, h - 0.15))], [T((0, -b - o, f + 0.02)), T((a + o, -b - o, h - 0.15)), T((a + o, b + o, h - 0.15)), T((0, b + o, f + 0.02))]], roof)
    if fenster:
        n = max(2, int(w / 2.6)); gl = (0.07, 0.08, 0.11); lit = (1.0, 0.76, 0.42)
        for fl in range(int((h - 1.0) / 2.9)):
            for i in range(n):
                u = -a + (i + 0.5) * w / n; zz = 1.3 + fl * 2.9; an = r is not None and r.random() < 0.10
                P = [T((u - 0.45, -b - 0.04, zz)), T((u + 0.45, -b - 0.04, zz)), T((u + 0.45, -b - 0.04, zz + 1.35)), T((u - 0.45, -b - 0.04, zz + 1.35))]; g.quads([P], lit if an else gl, 1.2 if an else 0.0)
        if seiten:
            m = max(2, int(d / 2.8))
            for fl in range(int((h - 1.0) / 2.9)):
                for i in range(m):
                    v = -b + (i + 0.5) * d / m; zz = 1.3 + fl * 2.9
                    g.quads([[T((a + 0.04, v - 0.42, zz)), T((a + 0.04, v + 0.42, zz)), T((a + 0.04, v + 0.42, zz + 1.3)), T((a + 0.04, v - 0.42, zz + 1.3))], [T((-a - 0.04, v + 0.42, zz)), T((-a - 0.04, v - 0.42, zz)), T((-a - 0.04, v - 0.42, zz + 1.3)), T((-a - 0.04, v + 0.42, zz + 1.3))]], gl)

def buerger(frau=False, hut=True, r=None, **kw):
    """Buerger von 1914: Mann in dunklem Anzug mit Hut oder Schiebermuetze, Frau mit langem Rock."""
    r = r or np.random.default_rng(0); d = r.uniform(0.8, 1.15)
    if frau: kw.setdefault("coat", tuple(c * d for c in r.choice([(0.42, 0.36, 0.34), (0.30, 0.33, 0.42), (0.50, 0.46, 0.40)]))); kw.setdefault("skirt", 1); kw.setdefault("h", r.uniform(1.56, 1.66)); kw.setdefault("long_hair", False)
    else: kw.setdefault("coat", tuple(c * d for c in r.choice([(0.24, 0.24, 0.27), (0.40, 0.30, 0.20), (0.26, 0.32, 0.44), (0.46, 0.40, 0.30), (0.52, 0.34, 0.22), (0.34, 0.38, 0.32), (0.50, 0.44, 0.36)]))); kw.setdefault("legs", tuple(c * 0.75 for c in (0.30, 0.29, 0.30))); kw.setdefault("h", r.uniform(1.66, 1.80))
    kw.setdefault("style", "kurz"); g = augen(I.figur(**kw)); hd = np.asarray(g.head, float); s = kw["h"] / 1.75
    if hut and not frau:
        hc = tuple(c * 0.8 for c in kw["coat"]); g.revolve([(0.17 * s, 0.070 * s), (0.105 * s, 0.078 * s), (0.10 * s, 0.17 * s), (0.02 * s, 0.18 * s)], 16, hc, 0.0, tuple(hd))
    elif frau: g.sphere((hd[0] - 0.06 * s, hd[1], hd[2] + 0.07 * s), 0.07 * s, (0.26, 0.18, 0.12), 0.0, 10, 8)                      # Haarknoten
    return g

class Ort:
    def __init__(self, R):
        self.R = R; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-schwandorf.npz")); self.Z = d["z"].astype(float); self.r = float(d["r"]); self.d = float(d["d"])
        self.naab = _glatt(NAAB, 4); self.ax = (M1 - M0) / np.linalg.norm(M1 - M0); self.qu = np.array((-self.ax[1], self.ax[0])); self.ml = float(np.linalg.norm(M1 - M0)); self.az = math.degrees(math.atan2(self.ax[1], self.ax[0]))
        self.rng = np.random.default_rng(1914); self._gelaende(); self._stadt(); self._leute()

    def h(self, x, y):
        x = np.asarray(x, float); y = np.asarray(y, float); n = self.Z.shape[0] - 1
        u = np.clip((x + self.r) / self.d, 0, n - 1e-6); v = np.clip((y + self.r) / self.d, 0, n - 1e-6); i = np.floor(u).astype(int); j = np.floor(v).astype(int); fu, fv = u - i, v - j
        Z = self.Z; return Z[j, i] * (1 - fu) * (1 - fv) + Z[j, i + 1] * fu * (1 - fv) + Z[j + 1, i] * (1 - fu) * fv + Z[j + 1, i + 1] * fu * fv
    def markt(self, s, q, dz=0.0):
        """Punkt auf dem Markt: s = Meter laengs der Achse (0 unten), q = quer (+ = links der Achse/Nordseite)."""
        p = M0 + self.ax * s + self.qu * q; return (float(p[0]), float(p[1]), float(self.h(p[0], p[1])) + dz)
    def _dnaab(self, X, Y):
        P = self.naab; return np.abs(X - np.interp(Y, P[::-1, 1], P[::-1, 0]))
    def dichte(self, X, Y):
        """Bebauung 1914 (rund 7 000 Einwohner): dichter Kern um den Markt, lockere Raender, nichts im Fluss, wenig am Steilhang."""
        dk = np.hypot((X + 20) / 1.25, Y + 20); return np.exp(-(dk / 330.0) ** 2) * (self._dnaab(X, Y) > 55) * (self.h(X, Y) < 395)

    def _gelaende(self):
        R = self.R; st = 2; Z = self.Z[::st, ::st].copy(); n = Z.shape[0]; g = np.linspace(-self.r, self.r, n); X, Y = np.meshgrid(g, g); D = self.d * st
        dn = self._dnaab(X, Y); Z -= 1.6 * (1 - _sm(dn, 14.0, 30.0)) * (Z < 362)
        a = _rausch(X, Y, 210.0, 4); b = _rausch(X, Y, 60.0, 6); feld = np.where((a < 0.33)[..., None], np.array([0.60, 0.50, 0.24]), np.where((a < 0.66)[..., None], np.array([0.30, 0.42, 0.17]), np.array([0.40, 0.46, 0.20])))   # reifes Korn, Wiese, Kleefeld
        wald = _sm(Z, 386.0, 404.0) * (_rausch(X, Y, 300.0, 8) > 0.25); C = feld * (0.85 + 0.25 * b)[..., None]; C = C * (1 - wald[..., None]) + np.array([0.11, 0.21, 0.10]) * (0.8 + 0.4 * b)[..., None] * wald[..., None]
        aue = (1 - _sm(dn, 30.0, 160.0))[..., None]; C = C * (1 - 0.7 * aue) + np.array([0.26, 0.40, 0.17]) * 0.7 * aue
        st_ = np.clip(self.dichte(X, Y) * 1.6, 0, 1)[..., None]; C = C * (1 - 0.8 * st_) + np.array([0.62, 0.57, 0.47]) * 0.8 * st_
        ws = (dn < 15.0)[..., None]; C = np.where(ws, np.array([0.20, 0.30, 0.38]), C); self.wald = (X[wald > 0.5], Y[wald > 0.5])
        P = np.stack([X, Y, Z], -1); gg = Geo(); Q = np.stack([P[:-1, :-1], P[:-1, 1:], P[1:, 1:], P[1:, :-1]], 2).reshape(-1, 4, 3); CQ = np.stack([C[:-1, :-1], C[:-1, 1:], C[1:, 1:], C[1:, :-1]], 2).reshape(-1, 4, 3)
        gg.tris(np.concatenate([Q[:, [0, 1, 2]], Q[:, [0, 2, 3]]]), np.concatenate([CQ[:, [0, 1, 2]], CQ[:, [0, 2, 3]]]))
        r = self.r; F = 60000.0; zr = 356.0; cr = (0.33, 0.40, 0.20)
        for (p, q, c_, d_) in (((-F, -F), (F, -F), (F, -r), (-F, -r)), ((-F, r), (F, r), (F, F), (-F, F)), ((-F, -r), (-r, -r), (-r, r), (-F, r)), ((r, -r), (F, -r), (F, r), (r, r))):
            gg.quads([[(*p, zr), (*q, zr), (*c_, zr), (*d_, zr)]], cr)
        self.m_gel = R.mesh(gg)
        L = self.naab; self.l_naab = R.lines(np.stack([L[:, 0], L[:, 1], self.h(L[:, 0], L[:, 1]) + 0.4], 1))

    def _stadt(self):
        R = self.R; r = self.rng; g = Geo(); WAND = [(0.80, 0.74, 0.60), (0.74, 0.66, 0.52), (0.84, 0.80, 0.70), (0.70, 0.60, 0.50), (0.78, 0.70, 0.62), (0.66, 0.64, 0.56)]; DACH = [(0.50, 0.24, 0.17), (0.44, 0.22, 0.16), (0.38, 0.21, 0.17), (0.30, 0.20, 0.18)]
        self.breite = lambda s: 30.0 - 14.0 * (s / self.ml)                                                               # Markt: unten 30 m breit, oben 16 m
        PASTELL = [(0.92, 0.80, 0.52), (0.86, 0.64, 0.46), (0.94, 0.88, 0.72), (0.74, 0.60, 0.44), (0.88, 0.70, 0.62), (0.62, 0.74, 0.60), (0.92, 0.72, 0.50), (0.68, 0.76, 0.84), (0.96, 0.84, 0.60), (0.80, 0.52, 0.42)]
        MARKISE = [(0.72, 0.20, 0.16), (0.20, 0.42, 0.30), (0.22, 0.34, 0.56), (0.80, 0.56, 0.16)]; LADEN = [(0.22, 0.40, 0.28), (0.36, 0.24, 0.16), (0.24, 0.32, 0.46), (0.55, 0.20, 0.16)]; BLUME = [(0.85, 0.18, 0.16), (0.92, 0.50, 0.60), (0.95, 0.85, 0.30)]
        for seite in (1, -1):                                                                                            # zwei geschlossene Hauszeilen, Giebel zum Platz
            s = -4.0
            while s < self.ml + 4:
                w = r.uniform(7.5, 11.0); dd = r.uniform(12, 17); hh = r.uniform(6.6, 9.4); q = seite * (self.breite(np.clip(s, 0, self.ml)) / 2 + dd / 2); x, y, z = self.markt(s + w / 2, q)
                lit = tuple((int(c), int(f)) for c in range(3) for f in range(3) if r.random() < 0.16)
                I.put(g, I.house(w, dd, hh, tuple(np.array(PASTELL[r.integers(len(PASTELL))]) * r.uniform(0.94, 1.04)), DACH[r.integers(len(DACH))], lit=lit), x, y, z - 0.35, math.radians(self.az + (0 if seite == 1 else 180)))
                e = Geo(); yv = -dd / 2                                                                   # Zutaten an der Marktfront: Markise, Fensterlaeden, Blumenkaesten, Ladenschild
                if r.random() < 0.5:
                    f1 = MARKISE[r.integers(len(MARKISE))]; n_ = max(6, int((w - 1.6) / 0.42)); bw = (w - 1.6) / n_
                    for i in range(n_):
                        xa, xb = -w / 2 + 0.8 + i * bw, -w / 2 + 0.8 + (i + 1) * bw; c_ = f1 if i % 2 == 0 else (0.93, 0.90, 0.82); Q = [(xa, yv - 0.06, 2.62), (xb, yv - 0.06, 2.62), (xb, yv - 1.45, 2.12), (xa, yv - 1.45, 2.12)]
                        e.quads([Q, Q[::-1]], c_); F_ = [(xa, yv - 1.45, 2.12), (xb, yv - 1.45, 2.12), (xb, yv - 1.45, 1.92), (xa, yv - 1.45, 1.92)]; e.quads([F_, F_[::-1]], c_)
                    for xs in (-w / 2 + 0.85, w / 2 - 0.85): e.box((xs - 0.025, yv - 1.43, 0.0), (xs + 0.025, yv - 1.38, 2.12), (0.20, 0.18, 0.16))
                else:
                    lad = LADEN[r.integers(len(LADEN))]
                    for fl in range(2):
                        for c in range(3):
                            xm = -w / 2 + (c + 0.5) * w / 3; z_ = 1.0 + fl * 2.7
                            if z_ + 1.4 > hh or (fl == 0 and c == 1): continue
                            for sd in (-1, 1): e.box((xm + sd * 0.66 - 0.21 * (sd < 0), yv - 0.045, z_), (xm + sd * 0.66 + 0.21 * (sd > 0), yv - 0.005, z_ + 1.3), lad)
                            if fl == 1 and r.random() < 0.6: e.box((xm - 0.5, yv - 0.24, z_ - 0.20), (xm + 0.5, yv - 0.05, z_ - 0.04), (0.34, 0.22, 0.15)); [e.sphere((xm + dx_, yv - 0.15, z_ + 0.02), 0.10, BLUME[r.integers(len(BLUME))], 0.0, 6, 4) for dx_ in (-0.34, -0.11, 0.12, 0.35)]
                if r.random() < 0.35: e.box((-1.5, yv - 0.07, 2.75), (1.5, yv - 0.01, 3.15), (0.20, 0.24, 0.20)); e.box((-1.42, yv - 0.085, 2.86), (1.42, yv - 0.07, 3.04), (0.86, 0.78, 0.52))     # Ladenschild (ohne Schrift)
                I.put(g, e, x, y, z - 0.35, math.radians(self.az + (0 if seite == 1 else 180)))
                s += w + 0.12
        # Anschlagtafel mitten auf dem Markt (zwei Pfosten, Bretterwand, kleines Dach), Gesicht nach Westen (zur tiefen Sonne und zur Kamera)
        SB = 96.0; self.SB = SB; bx, by, bz = self.markt(SB, 0.0, 0.12); c, s_ = self.ax; ql = self.qu; self.tafel = (bx, by, bz)
        def Pb(q, zz, o=0.0, B=(bx, by, bz), A=(float(c), float(s_)), Ql=(float(ql[0]), float(ql[1]))): return np.array((B[0] + Ql[0] * q - A[0] * o, B[1] + Ql[1] * q - A[1] * o, B[2] + zz))
        for q in (-1.55, 1.55): I.limb(g, Pb(q, 0.0, -0.06), Pb(q, 2.95, -0.06), 0.075, 0.07, (0.26, 0.18, 0.12))
        for i, q in enumerate(np.arange(-1.5, 1.5, 0.25)): g.quads([[Pb(q, 1.0), Pb(q, 2.8), Pb(q + 0.252, 2.8), Pb(q + 0.252, 1.0)], [Pb(q + 0.252, 1.0, -0.05), Pb(q + 0.252, 2.8, -0.05), Pb(q, 2.8, -0.05), Pb(q, 1.0, -0.05)]], np.array((0.34, 0.23, 0.15)) * r.uniform(0.85, 1.1))
        g.quads([[Pb(-1.75, 2.86, 0.22), Pb(1.75, 2.86, 0.22), Pb(1.75, 3.04, -0.08), Pb(-1.75, 3.04, -0.08)], [Pb(-1.75, 3.04, -0.08), Pb(1.75, 3.04, -0.08), Pb(1.75, 2.86, -0.30), Pb(-1.75, 2.86, -0.30)]], (0.30, 0.17, 0.14))
        self.anschlag = tuple(float(v) for v in Pb(0.0, 1.93, 0.02)); self.vor = self.markt(SB - 3.0, 0.0)
        for sl, sq in ((30, 9), (62, -8), (86, 8.2), (112, -7.2), (140, 6.4), (170, -5.8), (205, 5.2)):                   # Gaslaternen
            x, y, z = self.markt(sl, sq, 0.12); I.limb(g, (x, y, z), (x, y, z + 3.3), 0.06, 0.04, (0.10, 0.11, 0.11)); g.box((x - 0.17, y - 0.17, z + 3.3), (x + 0.17, y + 0.17, z + 3.75), (0.95, 0.86, 0.60), 0.5); g.revolve([(0.26, 0.0), (0.03, 0.22)], 4, (0.10, 0.11, 0.11), 0.0, (x, y, z + 3.75))
        for sl, sq in ((48, 0.0), (84, -5.6), (108, 5.0), (150, 0.0)):                                                   # Linden
            x, y, z = self.markt(sl, sq, 0.1); I.limb(g, (x, y, z), (x, y, z + 3.4), 0.22, 0.15, (0.28, 0.20, 0.13))
            for k in range(7): a_ = k * 0.9; rr_ = 1.3 if k < 6 else 0.0; g.sphere((x + math.cos(a_) * rr_, y + math.sin(a_) * rr_, z + 4.6 + (1.5 if k == 6 else 0.5 * math.sin(k * 2.1))), 1.75 if k < 6 else 2.0, np.array((0.20, 0.31, 0.13)) * r.uniform(0.85, 1.15), 0.0, 10, 7)
        # uebrige Stadt: Gassen laengs und quer zum Markt (leicht geschwungen), Haeuser in Zeilen an den Gassen, Hoefe/Gaerten dahinter (SCHEMATISCH)
        hs = []; ERDE = np.array((0.66, 0.61, 0.50)); L2 = lambda s_, q_: M0 + self.ax * s_ + self.qu * q_
        def gasse(f, u0, u1, breit):
            U = np.arange(u0, u1 + 0.1, 6.0); P = np.array([f(u) for u in U]); T_ = np.gradient(P, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; N_ = np.stack([-T_[:, 1], T_[:, 0]], 1)
            ok = np.array([float(self.dichte(p[0], p[1])) > 0.05 for p in P])
            for k in range(len(U) - 1):
                if not (ok[k] and ok[k + 1]): continue
                a_, b_ = P[k] - N_[k] * breit / 2, P[k + 1] - N_[k + 1] * breit / 2; c_, d_ = P[k + 1] + N_[k + 1] * breit / 2, P[k] + N_[k] * breit / 2
                g.quads([[(*a_, float(self.h(*a_)) + 0.10), (*b_, float(self.h(*b_)) + 0.10), (*c_, float(self.h(*c_)) + 0.10), (*d_, float(self.h(*d_)) + 0.10)]], ERDE * r.uniform(0.96, 1.03))
            for seite in (1, -1):
                u = u0 + r.uniform(0, 6)
                while u < u1:
                    w = r.uniform(7.0, 11.5); d_ = r.uniform(8.5, 12.5); k = int(np.clip((u + w / 2 - u0) / 6.0, 0, len(U) - 1)); p = np.array(f(u + w / 2)) + N_[k] * seite * (breit / 2 + 1.2 + d_ / 2); u += w + (r.uniform(0.0, 1.2) if r.random() < 0.7 else r.uniform(5, 14))
                    x, y = float(p[0]), float(p[1]); dch = float(self.dichte(x, y))
                    if r.random() > dch * 2.6 + 0.04 or dch < 0.02: continue
                    q = p - M0; s_, q_ = float(q @ self.ax), float(q @ self.qu)
                    if -22 < s_ < self.ml + 22 and abs(q_) < self.breite(np.clip(s_, 0, self.ml)) / 2 + 24: continue
                    if (x - KIRCHE[0]) ** 2 + (y - KIRCHE[1]) ** 2 < 36 ** 2 or (x - BLASTURM[0]) ** 2 + (y - BLASTURM[1]) ** 2 < 14 ** 2: continue
                    if any((x - a) ** 2 + (y - b) ** 2 < 10.5 ** 2 for a, b in hs): continue
                    hs.append((x, y)); th = math.degrees(math.atan2(T_[k][1], T_[k][0])); trauf = r.random() < 0.72; hh = r.uniform(4.8, 7.8) * (1.0 + 0.25 * dch)
                    ang = (th - 90 if trauf else th + (180 if seite == 1 else 0)) + r.uniform(-3, 3); col = np.array((PASTELL if r.random() < 0.35 else WAND)[r.integers(6)]) * r.uniform(0.9, 1.05)
                    haus(g, x, y, float(self.h(x, y)), d_ if trauf else w, w if trauf else d_, hh, ang, col, DACH[r.integers(len(DACH))], fenster=True, r=r, seiten=True)
                    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang)); kx_, ky_ = x + 1.2 * ca - 2.0 * (-sa), y + 1.2 * sa - 2.0 * ca; kz_ = float(self.h(x, y)) + hh        # Kamin
                    g.box((kx_ - 0.35, ky_ - 0.35, kz_), (kx_ + 0.35, ky_ + 0.35, kz_ + 0.48 * (d_ if trauf else w) * 0.75 + 0.9), (0.52, 0.36, 0.30))
        for i_, q0 in enumerate((48, -48, 96, -96, 150, -150, 210, -210, 280, -280, 360, -360)):
            ph = r.uniform(0, 6.28); am = r.uniform(4, 10); gasse(lambda u, q0=q0, ph=ph, am=am: L2(u, q0 + am * math.sin(u / 95.0 + ph)), -620, 760, 5.5 if i_ < 4 else 4.5)
        for i_, s0 in enumerate((-36, -100, -170, -250, -340, -440, 30, 100, 170, self.ml + 36, self.ml + 100, self.ml + 175, self.ml + 260, self.ml + 350, self.ml + 450)):
            ph = r.uniform(0, 6.28); am = r.uniform(3, 9)
            for (u0, u1) in ((-560, -24), (24, 560)) if 0 < s0 < self.ml else ((-560, 560),): gasse(lambda u, s0=s0, ph=ph, am=am: L2(s0 + am * math.sin(u / 80.0 + ph), u), u0, u1, 5.0 if i_ in (0, 9) else 4.2)
        self.haeuser = np.array(hs)
        # Pfarrkirche St. Jakob (Langhaus, Turm mit Spitzhelm) am oberen Ende; Blasturm (Wachturm am Hang)
        kx, ky = KIRCHE; kz = float(self.h(kx, ky)); haus(g, kx, ky, kz, 16.0, 40.0, 13.0, self.az + 90, (0.86, 0.82, 0.72), (0.42, 0.22, 0.17), fenster=False)
        tx, ty = kx - self.ax[0] * 24, ky - self.ax[1] * 24; g.box((tx - 4, ty - 4, kz - 2), (tx + 4, ty + 4, kz + 30), (0.84, 0.80, 0.70)); g.revolve([(5.4, 0.0), (4.2, 2.0), (1.4, 12.0), (0.05, 20.0)], 4, (0.24, 0.30, 0.28), 0.0, (tx, ty, kz + 30)); self.turm = (tx, ty, kz + 34)
        for z_ in (kz + 13.0, kz + 21.5, kz + 29.6): g.box((tx - 4.18, ty - 4.18, z_), (tx + 4.18, ty + 4.18, z_ + 0.35), (0.72, 0.68, 0.58))                      # Gesimse
        for (nx, ny) in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ux, uy = -ny, nx; P_ = lambda a_, o_, z_: (tx + nx * (4.0 + o_) + ux * a_, ty + ny * (4.0 + o_) + uy * a_, z_)
            def kb(a0, a1, z0_, z1_, o_, col):
                p, q = P_(a0, 0.0, z0_), P_(a1, o_, z1_); g.box(tuple(np.minimum(p, q)), tuple(np.maximum(p, q)), col)
            for a_ in (-1.5, 1.5): kb(a_ - 0.6, a_ + 0.6, kz + 23.0, kz + 27.4, 0.06, (0.16, 0.14, 0.13))                                                # Schalloeffnungen
            kb(-1.9, 1.9, kz + 15.2, kz + 19.0, 0.08, (0.20, 0.18, 0.16)); kb(-1.7, 1.7, kz + 15.4, kz + 18.8, 0.12, (0.93, 0.90, 0.80))                     # Zifferblatt
            kb(-0.07, 0.07, kz + 17.1, kz + 18.5, 0.16, (0.12, 0.11, 0.10)); kb(-0.07, 1.0, kz + 17.03, kz + 17.17, 0.16, (0.12, 0.11, 0.10))               # Zeiger (etwa 7 Uhr abends, vereinfacht)
        bx, by = BLASTURM; bz = float(self.h(bx, by)); g.box((bx - 4.2, by - 4.2, bz - 2), (bx + 4.2, by + 4.2, bz + 17), (0.74, 0.70, 0.60)); g.revolve([(6.6, 0.0), (0.05, 8.5)], 4, (0.46, 0.23, 0.17), 0.0, (bx, by, bz + 17)); self.blasturm = (bx, by, bz + 20)
        # Markt: Pflaster (duenne Platte folgt dem Gelaende), Brunnen, Anschlagtafel
        for s in np.arange(-6, self.ml + 6, 6.0):
            b = self.breite(np.clip(s, 0, self.ml)) / 2 + 0.5; P = [self.markt(s, -b, 0.12), self.markt(s + 6, -b, 0.12), self.markt(s + 6, b, 0.12), self.markt(s, b, 0.12)]; g.quads([P], np.array((0.70, 0.66, 0.58)) * r.uniform(0.97, 1.03))
        fx, fy, fz = self.markt(66.0, 0.0, 0.12); g.revolve([(2.4, 0.0), (2.4, 0.7), (2.1, 0.7), (2.1, 0.25), (0.3, 0.25), (0.3, 2.6), (0.05, 3.0)], 10, (0.60, 0.58, 0.54), 0.0, (fx, fy, fz)); self.brunnen = (fx, fy, fz)
        self.m_stadt = R.mesh(g)
        # die Bekanntmachung (Wortlaut sinngemaess nach dem Mobilmachungsbefehl vom 1.8.1914; Gestaltung angenommen) und ein zweiter Zettel
        g = Geo(); N = -np.array((self.ax[0], self.ax[1], 0.0)); U = -np.array((self.qu[0], self.qu[1], 0.0)); Vv = np.array((0.0, 0.0, -1.0))
        im = blatt(760, 1040, [("Bekanntmachung.", 0.092, True, 0.022), ("-", 0, 0, 0.03), ("Mobilmachung", 0.128, True, 0.014), ("befohlen.", 0.104, True, 0.04), ("-", 0, 0, 0.035), ("Erster Mobilmachungstag:", 0.064, True, 0.018), ("2. August 1914.", 0.094, True, 0.05)], spalten=1, seed=3)
        self.n_druck = druck(g, im, Pb(0.56, 2.68, 0.03), U * 1.12, Vv * 1.53, N, papier=(0.74, 0.70, 0.59), emi=0.0)
        im = blatt(420, 560, [("Amtliches", 0.11, True, 0.03), ("-", 0, 0, 0.03)], spalten=2, seed=5); druck(g, im, Pb(-0.72, 2.45, 0.03), U * 0.66, Vv * 0.88, N, papier=(0.66, 0.62, 0.50), emi=0.0)
        self.m_anschlag = R.mesh(g)
        tg = Geo(); tg.revolve([(0.22, 0.0), (0.18, 2.6)], 6, (0.30, 0.22, 0.15)); tg.sphere((0, 0, 5.4), 3.2, (0.20, 0.36, 0.16), 0.0, 8, 6)
        pts = []; wx, wy = self.wald; k = r.choice(len(wx), min(len(wx), 5200), replace=False)
        for x, y in zip(wx[k] + r.uniform(-10, 10, len(k)), wy[k] + r.uniform(-10, 10, len(k))): pts.append((x, y, r.uniform(1.6, 2.6)))
        while len(pts) < 5900:
            x, y = r.uniform(-1500, 1300), r.uniform(-1500, 1500)
            if 0.03 < float(self.dichte(x, y)) < 0.75 and np.min((self.haeuser[:, 0] - x) ** 2 + (self.haeuser[:, 1] - y) ** 2) > 100 and abs(float((np.array((x, y)) - M0) @ self.qu)) > 45: pts.append((x, y, r.uniform(0.9, 1.5)))
        for y in np.arange(-3900, 3900, 22.0):                                                                           # Erlen und Weiden am Ufer
            for sd in (-1, 1):
                if r.random() < 0.55: x = float(np.interp(y, self.naab[::-1, 1], self.naab[::-1, 0])) + sd * r.uniform(19, 30); pts.append((x, y, r.uniform(0.9, 1.5)))
        pts = np.array(pts); self.m_baum = R.mesh(tg, instances=np.concatenate([pts[:, :2], self.h(pts[:, 0], pts[:, 1])[:, None] - 0.3, pts[:, 2:3], np.ones((len(pts), 3)) * r.uniform(0.8, 1.15, (len(pts), 1))], 1))

    def _leute(self):
        """Menschen auf dem Markt: eine Traube im Halbkreis vor der Anschlagtafel (Ruecken zur Kamera), Einzelne und Paare am Rand; Wenzl mit der Zeitung."""
        R = self.R; r = self.rng; self.volk = []; SB = self.SB
        typen = [R.mesh(buerger(r=r)) for _ in range(4)] + [R.mesh(buerger(r=r, arms=((0.25, 0.5), (0.1, 0.2)))), R.mesh(buerger(frau=True, r=r)), R.mesh(buerger(frau=True, r=r)), R.mesh(buerger(r=r, hut=False)),
                 R.mesh(buerger(r=r, arms=((0.0, 0.0), (1.0, 1.7)))), R.mesh(buerger(frau=True, r=r, arms=((0.5, 1.2), (0.5, 1.2)))), R.mesh(buerger(r=r, h=1.45, hut=False))]
        zur = lambda x, y: math.atan2(self.tafel[1] - y, self.tafel[0] - x)
        for reihe, (ab, n_) in enumerate(((2.1, 5), (3.1, 7), (4.2, 8), (5.4, 7))):                                      # vier lockere Boegen vor der Tafel; die Mitte bleibt fuer die Kamera frei
            for i in range(n_):
                w = (i - (n_ - 1) / 2) * (0.30 if reihe < 2 else 0.24) + r.uniform(-0.05, 0.05)
                if abs(w) < 0.17: continue
                d_ = ab + r.uniform(-0.2, 0.2); x, y, z = self.markt(SB - d_ * math.cos(w), d_ * math.sin(w) * 1.15, 0.13)
                if math.hypot(x - self.markt(SB - 3.3, -2.5)[0], y - self.markt(SB - 3.3, -2.5)[1]) < 0.8: continue
                self.volk.append((typen[r.integers(len(typen))], I.place(x, y, z, zur(x, y) + r.uniform(-0.1, 0.1))))
        for i in range(60):
            s = r.uniform(6, self.ml - 6); q = r.uniform(-1, 1) * (self.breite(s) / 2 - 2.0); x, y, z = self.markt(s, q, 0.13)
            if (SB - 7.5 < s < SB + 2 and abs(q) < 6.5) or math.hypot(x - self.brunnen[0], y - self.brunnen[1]) < 4.5: continue
            self.volk.append((typen[r.integers(len(typen))], I.place(x, y, z, zur(x, y) + r.uniform(-0.3, 0.3) if r.random() < 0.65 else r.uniform(0, 6.283))))
        # Wenzl, 18: Jacke, Schiebermuetze, die Zeitung in beiden Haenden – steht rechts vorn am Rand der Traube
        wx, wy, wz = self.markt(SB - 3.3, -2.5, 0.13); self.wenzel = (wx, wy, wz); zu = zur(wx, wy) - 0.25
        f = augen(I.figur(h=1.70, coat=(0.36, 0.31, 0.24), legs=(0.20, 0.19, 0.18), hair=(0.70, 0.54, 0.28), style="kurz", reach=((0.36, 0.25, 1.20), (0.36, -0.25, 1.20)), nod=0.42), True)
        m = Geo(); hr = f.hr; m.revolve([(hr * 0.98, hr * 0.42), (hr * 1.10, hr * 0.74), (hr * 0.9, hr * 1.02), (0.01, hr * 1.10)], 18, (0.27, 0.25, 0.21)); m.box((hr * 0.7, -hr * 0.62, hr * 0.42), (hr * 1.5, hr * 0.62, hr * 0.50), (0.20, 0.18, 0.15)); I.add(f, m, f.Hd)
        hl, hr_ = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); mm = (hl + hr_) / 2                        # Zeitung: Blatt zwischen den Haenden, zum Leser geneigt
        O = mm + (0.20, 0.29, 0.20); U = np.array((0.0, -0.58, 0.0)); Vv = np.array((-0.20, 0.0, -0.36)); N = np.cross(Vv, U); N /= np.linalg.norm(N)
        N = N if N[2] > 0 else -N
        im = blatt(900, 640, [("Schwandorfer Tagblatt", 0.070, True, 0.012), ("-", 0, 0, 0.02), ("Wie es zum Kriege kam.", 0.060, True, 0.03)], spalten=4, seed=9, rahmen=False)
        druck(f, im, O, U, Vv, N, papier=(0.78, 0.75, 0.66), emi=0.0, hub=0.003)
        # Bild in der Zeitung: eine kleine Europakarte (gleicher Ausschnitt wie die Buendniskarte der Szene) – die Kamera faehrt hinein, die Karte wird zur grossen Karte
        import gemein; kim = gemein.Karte1914().bild(11.5, 50.2, 54.0, {})[0].convert("L").resize((128, 72), Image.LANCZOS); A_ = np.asarray(kim, float); lo, hi = np.percentile(A_, 2), np.percentile(A_, 98); A_ = np.clip((A_ - lo) / max(1.0, hi - lo), 0, 1)
        u0, u1, v0, v1 = 0.20, 0.80, 0.40, 0.40 + 0.60 * 0.58 * 9 / 16 / float(np.linalg.norm(Vv)); Ob = O + U * u0 + Vv * v0; Ub = U * (u1 - u0); Vb = Vv * (v1 - v0)
        f.quads([[Ob - Ub * 0.03 - Vb * 0.05 + N * 0.004, Ob - Ub * 0.03 + Vb * 1.05 + N * 0.004, Ob + Ub * 1.03 + Vb * 1.05 + N * 0.004, Ob + Ub * 1.03 - Vb * 0.05 + N * 0.004]], (0.15, 0.13, 0.11)); Q = [[] for _ in range(5)]
        St = np.minimum((A_ * 5).astype(int), 4)
        for j in range(72):
            d_ = np.concatenate([[True], St[j, 1:] != St[j, :-1], [True]]); ix = np.where(d_)[0]
            for x0, x1 in zip(ix[:-1], ix[1:]): p = Ob + N * 0.005 + Ub * (x0 / 128) + Vb * (j / 72); Q[St[j, x0]].append([p, p + Vb / 72, p + Ub * ((x1 - x0) / 128) + Vb / 72, p + Ub * ((x1 - x0) / 128)])
        for k_, qq in enumerate(Q):
            if qq: f.quads(qq, tuple(np.array((0.26, 0.23, 0.19)) + (np.array((0.80, 0.77, 0.68)) - np.array((0.26, 0.23, 0.19))) * (k_ / 4.0)))
        self.zbild = (Ob + Ub / 2 + Vb / 2, N, float(np.linalg.norm(Vb)))
        self.zeitung = (O + U / 2 + Vv / 2, N); self.m_wenzel = (R.mesh(f), I.place(wx, wy, wz, zu)); self.wenzel_az = math.degrees(zu); self.wenzel_M = I.place(wx, wy, wz, zu)

    def licht(self, sel=21.0):
        """Samstagabend, 1. August (gegen 19 Uhr Ortszeit): tiefe Sonne im Westnordwesten."""
        import gemein; gemein.licht(self.R, sonne=(291.0, sel)); e = self.R.env; e["skyCol"] = tuple(c * k for c, k in zip(e["skyCol"], (2.3, 1.75, 1.25))); e["gndCol"] = tuple(c * k for c, k in zip(e["gndCol"], (2.8, 2.2, 1.7))); e["sunCol"] = tuple(c * 1.15 for c in e["sunCol"]); self.R.lights = []
    def schatten(self):
        self.R.sonne([self.m_stadt, self.m_gel], center=(0, 0, 370), radius=1100.0, soft=1.0)
    def bild(self, cam, fog=None, leute=True):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog)
        R.draw(self.m_gel); R.draw(self.m_stadt); R.draw(self.m_baum); R.draw(self.m_anschlag)
        R.line(self.l_naab, (0.36, 0.52, 0.66), 30.0, 0.9, emis=0.9, meters=True, depth="vorn", vor=0.6)
        if leute:
            for m, M in self.volk: R.draw(m, M)
            R.draw(*self.m_wenzel)
