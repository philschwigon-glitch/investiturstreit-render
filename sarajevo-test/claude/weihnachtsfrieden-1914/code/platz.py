"""Schauplaetze und Hilfen fuer w04_befehl, w05_ypern, w07_rache (alle SCHEMATISCH, siehe quellen/annahmen-modell.md):
ZoomKarte (Karte von 1914, je Bild neu und geglaettet gezeichnet -> stufenloser Kartenzoom), Platz (Lille, Nachtappell),
Feld (Acker bei Gheluvelt: das Regiment in 12 Bloecken; zwei Seiten gegenueber), Abteil (aufgeschnittenes Wagenabteil).
Jeder Schauplatz liegt eben auf z = 0 an einem eigenen Ort; jede Klasse baut nur ihren eigenen Teil."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, innen as I, front, ort, gemein as KG, heimat, blase
from drei import Geo

LILLE = np.array((9000.0, 0.0)); FELD = np.array((12000.0, 0.0)); SEITEN = FELD + (420.0, 250.0); ABTEIL = np.array((18000.0, 0.0))

# ------------------------------------------------------------------------------------------------ Schrift-Hilfen (auf Bruchteile genau)
_marken = {}
def marke(o, xy, s, size=24, col=drei.TEXT, alpha=1.0, anker="m", fnt="Inter-Bold.otf", sp=2.5, platte=False, rand=None):
    """Schrift an einem Bildpunkt (logische Pixel, Bruchteile erlaubt – kein Springen beim Zoom). anker l/m/r, senkrecht mittig."""
    if alpha <= 0.004 or not s: return
    QS = drei.QS; key = (s, size, tuple(col), fnt, sp, platte, rand, QS)
    if key not in _marken:
        f = drei.font(fnt, size); w = (sum(f.getlength(c) for c in s) + sp * QS * (len(s) - 1)) / QS; pad = 16 if platte else 4; k = KG._Kachel(w + 2 * pad, size * 1.5 + (12 if platte else 4))
        if platte: k.plate((0, 0, w + 2 * pad, size * 1.5 + 12), 0.9, border=rand or (52, 66, 90))
        k.text((pad, size * 0.18 + (6 if platte else 2)), s, fnt, size, col, 1.0, "l", sp, shadow=not platte); _marken[key] = (k.im, w + 2 * pad, size * 1.5 + (12 if platte else 4))
    im, w, h = _marken[key]; x = xy[0] - (w / 2 if anker == "m" else w - (16 if platte else 4) if anker == "r" else (16 if platte else 4)); blase.einsetzen(o, im, x, xy[1] - h / 2, alpha)

def zitat(o, t, zeilen, y, size=58, col=drei.TEXT, alpha=1.0, fnt="Inter-SemiBoldItalic.otf", zeile=1.32, d=0.16):
    """Zitat im Takt des Sprechers: zeilen = [[(Wort, Sekunde), ...], ...]; jedes Wort blendet zu seiner Sekunde weich ein. Mittig um y."""
    if alpha <= 0.004: return
    QS = drei.QS; f = drei.font(fnt, size); lw = f.getlength(" ") / QS; y0 = y - len(zeilen) * size * zeile / 2
    for i, Z in enumerate(zeilen):
        ws = [f.getlength(w) / QS for w, _ in Z]; x = 960.0 - (sum(ws) + lw * (len(Z) - 1)) / 2
        for (w, tw), b in zip(Z, ws):
            a = alpha * drei.ramp(t, tw - d, tw + d) if tw is not None else alpha
            o.text((x, y0 + i * size * zeile), w, fnt, size, col, a, "l", 0.0); x += b + lw

class KartenCam:
    """Ersatz-Kamera fuer KG.schild auf einer Karte: p3 = (Laenge, Breite, egal) -> Bildpunkt."""
    def __init__(self, px): self._px = px
    def px(self, p): q = self._px(p[0], p[1]); return (q[0], q[1], 1.0)

# ------------------------------------------------------------------------------------------------ Karte mit stufenlosem Zoom
class ZoomKarte:
    """Wie gemein.Karte1914.bild, aber schnell genug fuer jedes Bild und zweifach ueberabgetastet (geglaettete Raender wandern beim Zoom ohne Treppen).
    bild(lon0, lat0, breite, farben, fluesse, extra) -> (RGB-Bild, px). extra(d, P, k): eigene Zeichnung in Kartenkoordinaten; P(lonlat-Feld) -> Punkte, k = Pixel je logischem Pixel."""
    SS = 2
    def __init__(self, bereich=(-12.0, 34.0, 40.0, 62.0)):
        K = KG.Karte1914(); self.land = []; a0, a1, b0, b1 = bereich
        for nm, R_ in K.land.items():
            for A in R_:
                if A[:, 0].max() > a0 and A[:, 0].min() < a1 and A[:, 1].max() > b0 and A[:, 1].min() < b1: self.land.append((nm, A, (A[:, 0].min(), A[:, 0].max(), A[:, 1].min(), A[:, 1].max())))
        self.fluss = K.fluss
    def bild(self, lon0, lat0, breite, farben=None, fluesse=(), extra=None, grenzen=1.0):
        W, H = drei.W, drei.H; S = drei.QS * self.SS; c = math.cos(math.radians(lat0)); k = W * S / (breite * c); farben = farben or {}
        hb = breite / 2 * 1.02; hh = H * S / k / 2 * 1.02
        def P(A): A = np.asarray(A, float).reshape(-1, 2); return np.stack([(A[:, 0] - lon0) * c * k + W * S / 2, (lat0 - A[:, 1]) * k + H * S / 2], 1)
        im = Image.new("RGB", (W * S, H * S), (9, 14, 25)); dr = ImageDraw.Draw(im); gr = (34, 42, 58); Z = []
        for nm, A, (x0, x1, y0, y1) in self.land:
            if x1 < lon0 - hb or x0 > lon0 + hb or y1 < lat0 - hh or y0 > lat0 + hh: continue
            f, a = farben.get(nm, (gr, 0.0)); col = tuple(int(round(g + (x * 0.42 - g) * a)) for g, x in zip(gr, f)); rand = tuple(int(round(104 + (x - 104) * a)) for x in f) if a > 0.02 else None
            Z.append(([tuple(q) for q in P(A)], col, rand))
        for Q, col, _ in Z: dr.polygon(Q, fill=col)
        for Q, _, rand in Z:
            if rand is None and grenzen > 0: dr.line(Q + [Q[0]], fill=tuple(int(34 + (v - 34) * grenzen) for v in (92, 108, 136)), width=max(1, int(round(1.3 * S))), joint="curve")
        for Q, _, rand in Z:
            if rand is not None: dr.line(Q + [Q[0]], fill=rand, width=max(2, int(round(2.2 * S))), joint="curve")
        for nm in fluesse:
            for A in self.fluss.get(nm, []): dr.line([tuple(q) for q in P(A)], fill=(58, 84, 122), width=max(2, int(1.6 * S)), joint="curve")
        if extra is not None:
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); extra(ImageDraw.Draw(lay), P, S); im = Image.alpha_composite(im.convert("RGBA"), lay).convert("RGB")
        im = im.reduce(self.SS); q = drei.QS
        return im, (lambda lon, lat: (((lon - lon0) * c * k + W * S / 2) / S, ((lat0 - lat) * k + H * S / 2) / S))

def zoomweg(keys, t, weich=0.45, n=13):
    """Wie _zoomweg, aber ueber ± weich Sekunden gemittelt (Hann-Gewichte): keine Knicke in der Fahrt an den Stuetzen."""
    if weich <= 0: return _zoomweg(keys, t)
    U = np.linspace(-1, 1, n); G = 0.5 + 0.5 * np.cos(np.pi * U); G /= G.sum(); V = np.array([_zoomweg(keys, t + u * weich) for u in U]); V[:, 2] = np.log(V[:, 2]); v = (V * G[:, None]).sum(0)
    return float(v[0]), float(v[1]), float(math.exp(v[2]))

def _zoomweg(keys, t):
    """Kartenfahrt: keys = [(Sekunde, lon, lat, breite)]. Die Breite laeuft weich (Hermite im Logarithmus, ohne Halt an den Stuetzen); die Mitte haengt je
    Abschnitt linear an der Breite (= reiner Zoom auf einen festen Bildpunkt, nichts schwimmt)."""
    T = np.array([k[0] for k in keys], float); V = np.array([k[1:] for k in keys], float); L = np.log(V[:, 2]); t = float(np.clip(t, T[0], T[-1])); i = int(np.clip(np.searchsorted(T, t, "right") - 1, 0, len(T) - 2))
    M = np.zeros_like(L); M[1:-1] = (L[2:] - L[:-2]) / (T[2:] - T[:-2]); h = T[i + 1] - T[i]; u = (t - T[i]) / h; u2, u3 = u * u, u * u * u
    l = (2 * u3 - 3 * u2 + 1) * L[i] + (u3 - 2 * u2 + u) * h * M[i] + (-2 * u3 + 3 * u2) * L[i + 1] + (u3 - u2) * h * M[i + 1]; b = math.exp(l)
    w = (b - V[i, 2]) / (V[i + 1, 2] - V[i, 2]) if abs(V[i + 1, 2] - V[i, 2]) > 0.02 * V[i, 2] else u * u * (3 - 2 * u)
    w = float(np.clip(w, 0.0, 1.0)); return V[i, 0] + (V[i + 1, 0] - V[i, 0]) * w, V[i, 1] + (V[i + 1, 1] - V[i, 1]) * w, b

# ------------------------------------------------------------------------------------------------ Lille: Platz bei Nacht (dritte Nacht, 1 Uhr)
def _laterne(g, x, y, h=4.2):
    """Gaslaterne: Mast, Ausleger, leuchtender Kopf. Rueckgabe: Ort des Lichts."""
    sw = (0.07, 0.08, 0.08); I.limb(g, (x, y, 0.0), (x, y, 0.9), 0.10, 0.07, sw, 10); I.limb(g, (x, y, 0.9), (x, y, h), 0.05, 0.04, sw, 10); g.box((x - 0.22, y - 0.03, h - 0.5), (x + 0.22, y + 0.03, h - 0.45), sw)
    g.box((x - 0.17, y - 0.17, h), (x + 0.17, y + 0.17, h + 0.42), (1.0, 0.80, 0.46), 2.6); g.box((x - 0.21, y - 0.21, h + 0.42), (x + 0.21, y + 0.21, h + 0.48), sw); g.box((x - 0.2, y - 0.2, h - 0.05), (x + 0.2, y + 0.2, h), sw)
    return (x, y, h + 0.2)

def welt(p, x, y, z=0.0, ang=0.0):
    """Punkt in Figurkoordinaten -> Weltpunkt (Gegenstueck zu innen.lokal)."""
    return tuple((I.place(x, y, z, ang) @ np.array([p[0], p[1], p[2], 1.0]))[:3])

def reihen(ox, oy, r, spalten=4, zeilen=3, dx=32.0, dy=17.5, y0=-22.0, richtung=1.0):
    """12 Kompanien zu 250 Mann (25 Rotten x 10 Glieder): Orte (n, 2) und Kompanienummer. Die vorderen Glieder liegen bei y0, die Bloecke wachsen nach +y*richtung."""
    P = []; komp = []
    for b in range(spalten):
        for k in range(zeilen):
            cx = ox + (b - (spalten - 1) / 2) * dx; cy = oy + y0 + richtung * k * dy
            for gl in range(10):
                for ro in range(25): P.append((cx + (ro - 12) * 1.05 + r.uniform(-0.05, 0.05), cy + richtung * gl * 1.25 + r.uniform(-0.05, 0.05))); komp.append(b * zeilen + k)
    return np.array(P), np.array(komp)

class Platz:
    """Ein grosser Stadtplatz in Lille bei Nacht (SCHEMATISCH – kein bestimmter Platz): Pflaster, Giebelhaeuser ringsum, Gaslaternen; das Regiment in 12 Bloecken,
    Blick nach Sueden zum Offizier, der im Schein einer Handlaterne den Befehl verliest."""
    def __init__(self, R):
        self.R = R; r = self.r = np.random.default_rng(1914); ox, oy = LILLE; g = Geo()
        heimat.boden(g, ox - 76, oy - 56, ox + 76, oy + 56, (0.40, 0.39, 0.38), 1.5, 0.0, r, 0.07, col2=(0.33, 0.33, 0.34))
        for (a, b, c, d) in ((-260, -220, 260, -56), (-260, 56, 260, 220), (-260, -56, -76, 56), (76, -56, 260, 56)): heimat.boden(g, ox + a, oy + b, ox + c, oy + d, (0.30, 0.30, 0.31), 12.0, -0.02, r, 0.05)
        ziegel = ((0.52, 0.30, 0.24), (0.60, 0.52, 0.42), (0.46, 0.28, 0.22), (0.66, 0.60, 0.50), (0.56, 0.38, 0.28)); dach = ((0.20, 0.20, 0.23), (0.30, 0.17, 0.14))
        def zeile(x0, x1, y, ang, laengs):
            u = x0
            while u < x1 - 5:
                w = r.uniform(7.0, 10.5); h = r.uniform(10.5, 16.0); d = r.uniform(11, 14); m = u + w / 2
                if laengs: ort.haus(g, ox + m, oy + y + (d / 2 if ang == 0 else -d / 2), 0.0, w, d, h, ang, np.array(ziegel[int(r.integers(5))]) * r.uniform(0.85, 1.05), dach[int(r.integers(2))], True, r)
                else: ort.haus(g, ox + y + (d / 2 if ang == -90 else -d / 2), oy + m, 0.0, w, d, h, ang, np.array(ziegel[int(r.integers(5))]) * r.uniform(0.85, 1.05), dach[int(r.integers(2))], True, r)
                u += w + 0.05
        zeile(-70, 70, 58.0, 0.0, True); zeile(-70, 70, -58.0, 180.0, True); zeile(-50, 50, 78.0, -90.0, False); zeile(-50, 50, -78.0, 90.0, False)
        for i in range(60):                                                                    # Stadt dahinter (nur Daecher im Dunkeln)
            a = r.uniform(0, 2 * math.pi); d = r.uniform(120, 240); ort.haus(g, ox + math.cos(a) * d, oy + math.sin(a) * d * 0.8, 0.0, r.uniform(9, 14), r.uniform(12, 20), r.uniform(10, 17), r.choice([0.0, 90.0]), np.array(ziegel[int(r.integers(5))]) * 0.8, dach[0], False)
        tx, ty = ox + 22.0, oy + 74.0; g.box((tx - 4.5, ty - 4.5, 0), (tx + 4.5, ty + 4.5, 40.0), (0.46, 0.38, 0.32)); g.box((tx - 5.0, ty - 5.0, 40.0), (tx + 5.0, ty + 5.0, 41.0), (0.36, 0.30, 0.26)); g.revolve([(4.4, 0.0), (2.6, 5.0), (2.4, 9.0), (0.05, 20.0)], 8, (0.16, 0.20, 0.22), 0.0, (tx, ty, 41.0))   # Turm (Sinnbild)
        for zz in (22.0, 30.0): g.box((tx - 1.0, ty - 4.56, zz), (tx + 1.0, ty - 4.5, zz + 4.0), (0.05, 0.06, 0.08))
        self.lampen = []
        for (lx, ly) in ((-23.5, -27.5), (8.0, -27.5), (-55.0, -27.5), (40.0, -27.5), (-66, -48), (0, -50), (66, -48), (-66, 48), (-22, 50), (22, 50), (66, 48), (-70, 0), (70, 0), (-33.0, 6.0), (0.0, 6.0), (33.0, 6.0)): self.lampen.append(_laterne(g, ox + lx, oy + ly))
        for (cx, cy, a) in ((-36.0, -36.0, 0.2), (26.0, -38.0, -0.3), (52.0, -34.0, 1.2)):                 # Karren, Kisten
            k = Geo(); k.box((-1.4, -0.7, 0.75), (1.4, 0.7, 0.85), (0.34, 0.26, 0.17)); k.box((-1.4, -0.7, 0.85), (1.4, -0.64, 1.35), (0.36, 0.28, 0.18)); k.box((-1.4, 0.64, 0.85), (1.4, 0.7, 1.35), (0.36, 0.28, 0.18)); k.box((1.4, -0.06, 0.7), (3.2, 0.06, 0.78), (0.30, 0.22, 0.15))
            for sd in (-0.78, 0.78): I.limb(k, (0.0, sd - 0.04, 0.6), (0.0, sd + 0.04, 0.6), 0.6, 0.6, (0.22, 0.17, 0.12), 18)
            k.box((-1.1, -0.5, 0.85), (0.2, 0.5, 1.25), (0.42, 0.36, 0.26)); I.put(g, k, ox + cx, oy + cy, 0.0, a)
        for i in range(9): bx, by = ox - 6.0 + (i % 3) * 0.75, oy - 33.0 - (i // 3) * 0.55; g.box((bx, by, 0.0), (bx + 0.7, by + 0.5, 0.36 + 0.36 * (i % 2)), (0.40, 0.31, 0.19))
        # Offizier auf einer Kiste, Blatt in beiden Haenden; daneben ein Mann mit Handlaterne
        px_, py_ = ox - 10.0, oy - 29.0; g.box((px_ - 0.5, py_ - 0.4, 0.0), (px_ + 0.5, py_ + 0.4, 0.4), (0.40, 0.31, 0.19)); ang = math.radians(110.0)
        of = front.soldat(nah=True, h=1.80, coat=(0.31, 0.34, 0.31), nod=0.28, reach=((0.34, 0.11, 1.26), (0.34, -0.11, 1.26)))
        bl = Geo(); A_, B_ = np.array((0.36, -0.13, 1.16)), np.array((0.43, -0.13, 1.44)); U_ = np.array((0, 0.26, 0)); bl.quads([[A_, A_ + U_, B_ + U_, B_], [A_ + U_, A_, B_, B_ + U_]], (0.93, 0.91, 0.84), 0.55)
        for j in range(9): z = 0.03 + j * 0.028; p0 = A_ + (B_ - A_) * (z / 0.288) + np.array((-0.004, 0.03, 0)); p1 = p0 + (0, 0.20 if j % 4 != 3 else 0.12, 0); bl.quads([[p0, p1, p1 + (B_ - A_) * 0.035, p0 + (B_ - A_) * 0.035]], (0.12, 0.11, 0.11))
        I.add(of, bl, np.eye(4)); I.put(g, of, px_, py_, 0.4, ang); self.offizier = (px_, py_, 0.4 + 1.66); self.blatt = welt((0.40, 0.0, 1.30), px_, py_, 0.4, ang)
        lx, ly = px_ + 0.95, py_ + 0.45; lt = front.soldat(nah=True, h=1.74, reach=((0.30, 0.20, 1.42), None)); la = Geo(); la.box((-0.07, -0.07, -0.26), (0.07, 0.07, -0.04), (1.0, 0.80, 0.44), 3.0); la.box((-0.09, -0.09, -0.04), (0.09, 0.09, 0.0), (0.1, 0.1, 0.1)); la.box((-0.09, -0.09, -0.29), (0.09, 0.09, -0.26), (0.1, 0.1, 0.1))
        I.add(lt, la, I.tr(*lt.hands[0])); I.put(g, lt, lx, ly, 0.0, ang + 0.5); self.hand_lat = welt(np.asarray(lt.hands[0], float) + (0.0, 0.0, -0.15), lx, ly, 0.0, ang + 0.5)
        for (dx_, dy_, a_) in ((2.4, -1.7, 1.8), (3.5, -1.3, 1.9), (1.5, -2.7, 1.7)): I.put(g, front.soldat(h=1.78, coat=(0.31, 0.34, 0.31)), px_ + dx_, py_ + dy_, 0.0, a_)        # Stab
        self.m_platz = R.mesh(g)
        # das Regiment
        self.P, self.komp = reihen(ox, oy, r); n = len(self.P); self.gr = r.uniform(0.93, 1.05, n); self.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 1)) + r.normal(0, 0.02, (n, 3)), 0.86, 1.14); self.sway = r.uniform(0, 6.28, n)
        self.i_wenzl = int(np.where(self.komp == 3)[0][12]); self.gr[self.i_wenzl] = 0.0; p = self.P[self.i_wenzl]                     # zweiter Block von links, erstes Glied, Mitte
        self.m_mann = R.mesh(heimat.gedreht(front.soldat(arms=((0.05, 0.1), (0.05, 0.1))), -math.pi / 2), instances=np.zeros((n, 7), np.float32))
        self.wenzl = (float(p[0]), float(p[1]), 1.62); self.m_wenzl = (R.mesh(front.soldat(wenzl=True, h=1.72 * 0.99, arms=((0.05, 0.1), (0.05, 0.1)))), I.place(p[0], p[1], 0.0, -math.pi / 2))
        k = Geo(); hz = lambda az: 16.0 + 14.0 * float(front._rausch(np.array(az * 30.0), np.array(0.0), 9.0, 51) > 0.5) + 12.0 * float(front._rausch(np.array(az * 30.0), np.array(9.0), 31.0, 52))
        heimat.kamm(k, (ox, oy), 420.0, 0, 360, hz, (0.030, 0.038, 0.060), col_oben=(0.040, 0.050, 0.075), n=360); self.m_kul = R.mesh(k)

    def licht(self, t=0.0):
        """Bedeckte Oktobernacht in der Stadt: kaltes Himmelslicht, dazu vier warme Lichter (Handlaterne + drei Gaslaternen an der Suedseite)."""
        R = self.R; R.env = dict(sunDir=(0.3, -0.4, 0.86), sunCol=(0.30, 0.38, 0.58), skyCol=(0.30, 0.38, 0.62), gndCol=(0.085, 0.10, 0.16), fogCol=(0.026, 0.036, 0.066), zenith=(0.010, 0.016, 0.036), stars=0.0)
        fl = 1.0 + 0.02 * math.sin(t * 2.1) + 0.012 * math.sin(t * 4.7 + 1.0); w = (1.0, 0.66, 0.32)
        R.lights = [(self.hand_lat, 7.0, tuple(c * 2.3 * fl for c in w))] + [(L, 17.0, tuple(c * 1.9 for c in w)) for L in self.lampen[:3]]
    def bild(self, cam, t=0.0, fog=0.0022):
        R = self.R; n = len(self.P); R.shadow(None); R.begin(cam, fog=fog); R.draw(self.m_kul, lit=0.0); R.draw(self.m_platz)
        Pw = self.P + 0.012 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1)
        R.draw(R.instances(self.m_mann, np.concatenate([Pw, np.zeros((n, 1)), self.gr[:, None], self.tint], 1))); R.draw(*self.m_wenzl)

# ------------------------------------------------------------------------------------------------ Acker bei Gheluvelt (nach dem Gefecht)
def _kreuz(h=1.15):
    g = Geo(); c = (0.62, 0.52, 0.36); g.box((-0.045, -0.035, 0.0), (0.045, 0.035, h), c); g.box((-0.32, -0.035, h * 0.62), (0.32, 0.035, h * 0.62 + 0.09), c); return g
def _baum(g, x, y, r, kahl=0.5):
    h = r.uniform(7, 12); I.limb(g, (x, y, 0), (x, y, h * 0.55), 0.26, 0.14, (0.20, 0.16, 0.12), 8)
    for k in range(3): g.sphere((x + r.uniform(-1, 1), y + r.uniform(-1, 1), h * (0.55 + 0.17 * k)), h * r.uniform(0.16, 0.24), np.array((0.34, 0.27, 0.14)) * r.uniform(0.75, 1.15), 0.0, 9, 6)

class Feld:
    """Flandrischer Acker bei Gheluvelt, grauer Spaetherbsttag (SCHEMATISCH): das Regiment tritt in 12 Bloecken an (wie im Schulhof), Blick nach Sueden.
    420 m weiter oestlich dieselbe Flur als Buehne fuer das Schaubild „zwei Seiten gegenueber“ (Feldgrau links/West, Khaki rechts/Ost)."""
    def __init__(self, R):
        self.R = R; r = self.r = np.random.default_rng(1029); ox, oy = FELD; g = Geo(); erde = (0.33, 0.29, 0.21); gras = (0.33, 0.36, 0.21)
        heimat.boden(g, ox - 700, oy - 520, ox + 1100, oy + 1150, erde, 12.0, 0.0, r, 0.08, col2=gras, col3=(0.27, 0.24, 0.18))
        for cx_, cy_ in ((ox, oy + 3.0), (SEITEN[0], SEITEN[1])): heimat.boden(g, cx_ - 75, cy_ - 45, cx_ + 75, cy_ + 45, (0.35, 0.31, 0.23), 1.5, 0.03, r, 0.09, col2=(0.30, 0.31, 0.20))
        for cx_, cy_ in ((ox, oy), (SEITEN[0], SEITEN[1])):
            for i in range(700): x, y = cx_ + r.uniform(-140, 140), cy_ + r.uniform(-90, 110); g.sphere((x, y, 0.03), r.uniform(0.2, 0.5), np.array((0.36, 0.36, 0.20)) * r.uniform(0.7, 1.15), 0.0, 6, 4)     # Grasbueschel, Ruebenkraut
            for sy in (-70.0, 96.0):                                                       # Weg mit Zaun und Baumreihe im Sueden, Hecke im Norden
                for x in np.arange(cx_ - 220, cx_ + 221, 14.0): _baum(g, x + r.uniform(-3, 3), cy_ + sy + r.uniform(-2, 2), r)
            for x in np.arange(cx_ - 120, cx_ + 121, 3.0): g.box((x - 0.05, cy_ - 58.05, 0.0), (x + 0.05, cy_ - 57.95, 1.1), (0.30, 0.24, 0.17))
            for zz in (0.5, 0.95): g.box((cx_ - 120, cy_ - 58.03, zz), (cx_ + 120, cy_ - 57.97, zz + 0.07), (0.30, 0.24, 0.17))
            # das Dorf im Norden: zerschossene Haeuser, Kirchturmstumpf (Sinnbild fuer Gheluvelt)
            for i in range(16):
                x, y = cx_ - 130 + i * 17.0 + r.uniform(-4, 4), cy_ + 150 + r.uniform(-14, 30); h = r.uniform(2.2, 6.0); w_, d_ = r.uniform(7, 10), r.uniform(9, 13); col = np.array((0.42, 0.34, 0.30)) * r.uniform(0.7, 1.1)
                if r.random() < 0.45: ort.haus(g, x, y, 0.0, w_, d_, h, 180.0 + r.uniform(-12, 12), col, (0.20, 0.17, 0.16), False)
                else:
                    g.box((x - w_ / 2, y - d_ / 2, 0), (x - w_ / 2 + 0.4, y + d_ / 2, h), col); g.box((x - w_ / 2, y + d_ / 2 - 0.4, 0), (x + w_ / 2, y + d_ / 2, h * r.uniform(0.5, 1.2)), col * 0.9); g.box((x + w_ / 2 - 0.4, y - d_ / 2, 0), (x + w_ / 2, y + d_ / 2, h * 0.6), col)
            g.box((cx_ + 30, cy_ + 172, 0), (cx_ + 37, cy_ + 179, 15.0), (0.40, 0.36, 0.33)); g.box((cx_ + 30, cy_ + 172, 15.0), (cx_ + 33.5, cy_ + 179, 19.0), (0.40, 0.36, 0.33)); ort.haus(g, cx_ + 33.5, cy_ + 192, 0.0, 9.0, 22.0, 7.0, 0.0, (0.40, 0.36, 0.33), (0.19, 0.17, 0.17), False)
        for (cx, cy, a) in ((ox - 78.0, oy - 40.0, 0.3), (ox + 84.0, oy - 30.0, 2.0)):                 # Karren
            k = Geo(); k.box((-1.4, -0.7, 0.75), (1.4, 0.7, 0.85), (0.34, 0.26, 0.17)); k.box((-1.4, -0.7, 0.85), (1.4, -0.64, 1.35), (0.36, 0.28, 0.18)); k.box((-1.4, 0.64, 0.85), (1.4, 0.7, 1.35), (0.36, 0.28, 0.18)); k.box((1.4, -0.06, 0.7), (3.2, 0.06, 0.78), (0.30, 0.22, 0.15))
            for sd in (-0.78, 0.78): I.limb(k, (0.0, sd - 0.04, 0.6), (0.0, sd + 0.04, 0.6), 0.6, 0.6, (0.22, 0.17, 0.12), 18)
            I.put(g, k, cx, cy, 0.0, a)
        self.m_feld = R.mesh(g); self.m_decke = R.mesh(heimat.wolken(11, 150, 0.12, 1.9))
        k = Geo(); hz = lambda az: 7.0 + 10.0 * float(front._rausch(np.array(az * 16.0), np.array(0.0), 23.0, 61)) + 5.0 * float(front._rausch(np.array(az * 16.0), np.array(3.0), 5.0, 62))
        heimat.kamm(k, (ox + 200, oy + 150), 1500.0, 0, 360, hz, (0.50, 0.53, 0.52), col_oben=(0.44, 0.47, 0.46), n=360); self.m_kul = R.mesh(k)
        # das Regiment: 12 Bloecke, Blick nach Sueden
        self.P, self.komp = reihen(ox, oy, r); n = len(self.P); self.gr = r.uniform(0.93, 1.05, n); self.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 1)) + r.normal(0, 0.02, (n, 3)), 0.86, 1.14); self.sway = r.uniform(0, 6.28, n)
        self.i_wenzl = int(np.where(self.komp == 3)[0][12]); p = self.P[self.i_wenzl]; self.wenzl = (float(p[0]), float(p[1]), 1.62)
        self.m_mann = R.mesh(heimat.gedreht(front.soldat(arms=((0.05, 0.1), (0.05, 0.1))), -math.pi / 2), instances=np.zeros((n, 7), np.float32)); self.m_kreuz = R.mesh(_kreuz(), instances=np.zeros((n, 7), np.float32))
        self.m_wenzl = (R.mesh(front.soldat(wenzl=True, h=1.72 * 0.99, arms=((0.05, 0.1), (0.05, 0.1)))), I.place(p[0], p[1], 0.0, -math.pi / 2))
        # zwei Seiten gegenueber: je 2 Glieder x 16, mit Luecken (dort ein Kreuz)
        sx, sy = SEITEN; D_, B_, KD, KB = [], [], [], []; self.s_links = (sx - 7.6, sy, 1.4); self.s_rechts = (sx + 7.6, sy, 1.4)
        for seite, L, Kz in ((-1, D_, KD), (1, B_, KB)):
            for gl in range(2):
                for i in range(16):
                    p = (sx + seite * (7.0 + gl * 1.3) + r.uniform(-0.05, 0.05), sy + (i - 7.5) * 1.05 + r.uniform(-0.05, 0.05)); leer = r.random() < 0.34
                    (Kz if leer else L).append((p[0], p[1], 0.0, 1.0 if leer else r.uniform(0.94, 1.04), *np.clip(1.0 + r.normal(0, 0.05, 1) + r.normal(0, 0.02, 3), 0.86, 1.14)))
        self.s_d, self.s_b, self.s_kd, self.s_kb = (np.array(a, np.float32) for a in (D_, B_, KD, KB))
        self.m_sd = R.mesh(front.soldat(arms=((0.05, 0.1), (0.05, 0.1))), instances=self.s_d); self.m_sb = R.mesh(heimat.gedreht(front.soldat(deutsch=False, arms=((0.05, 0.1), (0.05, 0.1))), math.pi), instances=self.s_b)
        self.m_skd = R.mesh(_kreuz(), instances=self.s_kd); self.m_skb = R.mesh(_kreuz(), instances=self.s_kb)

    def licht(self):
        """Grauer, dunstiger Tag Ende Oktober/November: kaum Sonne (schwach von Sueden, auf die Gesichter), helles Himmelslicht."""
        self.R.env = dict(sunDir=(0.25, -0.62, 0.74), sunCol=(0.46, 0.45, 0.44), skyCol=(0.62, 0.65, 0.70), gndCol=(0.30, 0.30, 0.31), fogCol=(0.58, 0.60, 0.63), zenith=(0.46, 0.49, 0.54), stars=0.0); self.R.lights = []
    def _grund(self, cam, fog):
        R = self.R; R.shadow(None); R.begin(cam, fog=fog); e = cam.eye; R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.22, lit=0.0, depth_write=False); R.draw(self.m_kul, lit=0.0); R.draw(self.m_feld)
    def bild(self, cam, t=0.0, da=None, kreuz=None, fog=0.0028):
        """da = Feld (n) 0..1: wie sehr jeder Mann noch dasteht (verblasst im Dunst und verschwindet); kreuz = Feld (n) 0..1: Kreuz an seinem Platz."""
        R = self.R; n = len(self.P); self._grund(cam, fog); da = np.ones(n) if da is None else np.asarray(da, float); da = da.copy(); da[self.i_wenzl] = 0.0
        Pw = self.P + 0.012 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1); T = self.tint * (1.0 + 1.25 * (1.0 - np.clip(da, 0, 1)) ** 1.5)[:, None]; s = self.gr * np.clip(da / 0.15, 0.0, 1.0)
        k = s > 0.001; R.draw(R.instances(self.m_mann, np.concatenate([Pw, np.zeros((n, 1)), s[:, None], T], 1)[k])); R.draw(*self.m_wenzl)
        if kreuz is not None:
            k = kreuz > 0.001
            if k.any(): R.draw(R.instances(self.m_kreuz, np.concatenate([self.P, np.zeros((n, 1)), kreuz[:, None], np.ones((n, 3))], 1)[k]))
    def seiten_bild(self, cam, t=0.0, fog=0.0028):
        R = self.R; self._grund(cam, fog)
        for m, A, ph in ((self.m_sd, self.s_d, 0.0), (self.m_sb, self.s_b, 2.0)):
            B = A.copy(); B[:, 0] += 0.012 * np.sin(t * 0.9 + A[:, 1] * 7.0 + ph); B[:, 1] += 0.012 * np.sin(t * 0.63 + A[:, 1] * 11.0 + ph); R.draw(R.instances(m, B))
        R.draw(self.m_skd); R.draw(self.m_skb)

# ------------------------------------------------------------------------------------------------ Wagenabteil (Erinnerung an die Fahrt)
class Abteil:
    """Aufgeschnittener Wagen 3. Klasse (SCHEMATISCH): eine Bankreihe an der Wand, neun Plaetze, Wenzl in der Mitte; Gepaecknetz mit Tornistern.
    Die Nachbarn (self.fort) lassen sich ausblenden – ihre Plaetze bleiben leer."""
    N = 9
    def __init__(self, R):
        self.R = R; r = np.random.default_rng(23); ox, oy = ABTEIL; g = Geo(); holz = (0.46, 0.33, 0.20); dunkel = (0.30, 0.21, 0.13); wand = (0.52, 0.42, 0.28); L = 3.25
        g.box((ox - L, oy - 1.7, -0.12), (ox + L, oy + 0.62, 0.0), (0.26, 0.20, 0.14))
        for i, y in enumerate(np.arange(-1.7, 0.6, 0.23)): g.box((ox - L, oy + y + 0.01, 0.0), (ox + L, oy + y + 0.22, 0.012), np.array((0.36, 0.27, 0.18)) * (0.92 + 0.14 * ((i * 7) % 5) / 5))
        g.box((ox - L, oy + 0.56, 0.0), (ox + L, oy + 0.62, 2.35), wand)
        for i, x in enumerate(np.arange(-L, L, 0.18)): g.box((ox + x + 0.008, oy + 0.545, 0.0), (ox + x + 0.172, oy + 0.56, 1.05), np.array(wand) * (0.86 + 0.16 * ((i * 5) % 7) / 7))                 # Bretterverkleidung
        for sd in (-1, 1): g.box((ox + sd * L - 0.03, oy - 1.7, 0.0), (ox + sd * L + 0.03, oy + 0.62, 2.35), tuple(c * 0.9 for c in wand))
        for x in (-2.44, -0.81, 0.81, 2.44):                                                                                                      # Fenster: heller, dunstiger Tag draussen
            g.box((ox + x - 0.52, oy + 0.535, 1.18), (ox + x + 0.52, oy + 0.56, 1.95), (0.78, 0.82, 0.86), 0.55); g.box((ox + x - 0.58, oy + 0.525, 1.12), (ox + x + 0.58, oy + 0.545, 1.18), dunkel); g.box((ox + x - 0.58, oy + 0.525, 1.95), (ox + x + 0.58, oy + 0.545, 2.01), dunkel)
            for sd in (-0.58, 0.52, -0.03): g.box((ox + x + sd, oy + 0.525, 1.12), (ox + x + sd + 0.06, oy + 0.545, 2.01), dunkel)
        g.box((ox - L + 0.1, oy + 0.02, 0.40), (ox + L - 0.1, oy + 0.50, 0.46), holz); g.box((ox - L + 0.1, oy + 0.47, 0.46), (ox + L - 0.1, oy + 0.53, 1.08), holz)        # Bank
        for i, x in enumerate(np.arange(-L + 0.1, L - 0.1, 0.11)): g.box((ox + x + 0.008, oy + 0.455, 0.50), (ox + x + 0.10, oy + 0.475, 1.06), np.array(holz) * (0.9 + 0.16 * ((i * 3) % 5) / 5))
        for x in np.linspace(-L + 0.2, L - 0.2, 6): g.box((ox + x - 0.03, oy + 0.04, 0.0), (ox + x + 0.03, oy + 0.48, 0.40), dunkel)
        g.box((ox - L + 0.1, oy + 0.16, 2.05), (ox + L - 0.1, oy + 0.56, 2.08), dunkel)                                                              # Gepaeckbrett
        for x in np.linspace(-L + 0.2, L - 0.2, 8): g.box((ox + x - 0.015, oy + 0.16, 1.95), (ox + x + 0.015, oy + 0.18, 2.05), (0.5, 0.42, 0.2))
        self.sitz = [(ox + (i - (self.N - 1) / 2) * 0.66, oy + 0.20) for i in range(self.N)]; self.i_wenzl = 4; self.fort = (2, 3, 5, 7)
        for i, (x, y) in enumerate(self.sitz):                                                                                                       # Tornister mit Mantelrolle ueber jedem Platz
            g.box((x - 0.17, oy + 0.20, 2.08), (x + 0.17, oy + 0.50, 2.40), np.array((0.36, 0.28, 0.18)) * r.uniform(0.85, 1.1)); I.limb(g, (x - 0.2, oy + 0.35, 2.44), (x + 0.2, oy + 0.35, 2.44), 0.07, 0.07, (0.40, 0.42, 0.38), 10)
        def mann(i):
            w = i == self.i_wenzl; f = front.soldat(wenzl=w, h=1.72 * 0.99 if w else r.uniform(1.68, 1.82), sit=True, seat=0.46, nod=0.0 if w else r.uniform(0.0, 0.25), turn=0.0 if w else r.uniform(-0.5, 0.5), arms=((0.45, 1.15), (0.45, 1.15)))
            m = Geo(); I.put(m, f, self.sitz[i][0], self.sitz[i][1], 0.0, -math.pi / 2 + (0.0 if w else r.uniform(-0.12, 0.12))); return m
        for i in range(self.N):
            if i not in self.fort and i != self.i_wenzl: I.add(g, mann(i), np.eye(4))
        self.m_wagen = R.mesh(g); self.m_wenzl = R.mesh(mann(self.i_wenzl)); self.m_fort = [R.mesh(mann(i)) for i in self.fort]; x, y = self.sitz[self.i_wenzl]; self.wenzl = (x, y - 0.05, 1.30); self.mitte = (ox, oy, 1.1)
    def licht(self):
        self.R.env = dict(sunDir=(-0.35, -0.70, 0.62), sunCol=(0.95, 0.88, 0.76), skyCol=(0.46, 0.47, 0.50), gndCol=(0.22, 0.19, 0.16), fogCol=(0.035, 0.055, 0.098), zenith=(0.035, 0.055, 0.098), stars=0.0); self.R.lights = []
    def bild(self, cam, fort=0.0):
        """fort = 0..1: die Nachbarn verblassen."""
        R = self.R; R.shadow(None); R.begin(cam, fog=1e-6); R.draw(self.m_wagen); R.draw(self.m_wenzl)
        if fort < 0.996:
            for m in self.m_fort: R.draw(m, alpha=1.0 - fort)
