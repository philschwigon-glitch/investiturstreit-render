"""Geluveld (Gheluvelt) nach dem Kampf, Ende Oktober / November 1914 – Modell fuer j_rache.py (Vogelperspektive mit Lupen). x = Ost, y = Nord.
Drei Schauplaetze in EINER Landschaft: das zerschossene Dorf an der Strasse Menin–Ypern (Ursprung = Dorfmitte), das angetretene Regiment auf dem Acker suedoestlich
davon (FELD), und westlich des Dorfs die beiden Linien einander gegenueber (SEITEN: Deutsche im Osten, Briten im Westen), je mit Graebern dahinter.
BELEGT (Sprecher): Dorf am 31.10.1914 genommen, Oberst List gefallen; von 3 000 Mann nach vier Tagen 725; Ende November jeder Vierte tot.
ANNAHMEN / SINNBILDER: Dorfgrundriss, Kirche, Schloss und Muehle nur als Ruinen-Sinnbild (kein Ortsplan); der Appell des Regiments auf dem Acker (zeigt die Zahl);
die Bahre mit dem zugedeckten Oberst, die Maenner ohne Muetze und der Feldgeistliche; Krankentraeger, Verbandplatz, Fuhrwerke, Kraehen; Brustwehren aus Sandsaecken,
Graeberreihen dicht hinter beiden Linien (zeigt: beide Seiten haben ihre Toten); der Brite am Grab; Abstand der Linien 60 m; Appellplatz mit Feldkueche, Wagen, Zelten, Verwundeten und dem Schreiber, der Namen streicht;
was von den Fehlenden am Platz liegen bleibt (Rucksack, Muetze, Gewehr) ist ein Sinnbild.
RUNDE 3 (Umbau): Jahreszeit spaeter Herbst (entsaettigte Flur, geschlossene Wolkendecke, kein Sonnenschatten). Das Regiment steht mit der Front nach Norden,
Wenzl im ersten Glied, der Platz links neben ihm ist leer. Zwischen den Linien echte Trichtermulden mit Wasser (Feinnetz), ein flacher Graben mit Aufwurf und EINER
Lage Sandsaecke (Ende Oktober 1914 gab es noch keine ausgebauten Stellungen – Annahme: hastig ausgehobene Schuetzenloecher/-graeben), niedriger Draht.
Graeber laengs zur Linie, Kreuz am Kopfende; das Taefelchen „R.I.P.“ am britischen Kreuz ist ein Sinnbild (keine Namen – der Mann aus der 1. Kompanie bleibt
unbenannt). Fernes Geschuetzfeuer nur als weiches Flackern am Horizont. Im Abteil (Rueckblende) sitzt der Schreiber als Hintergrundfigur am Fenster (abteil.schreiber,
abschaltbar ueber Rache.SCHREIBER). Dass das Regiment Anfang November bereits nach Sueden (Wytschaete/Messines) verlegt war, wird hier nicht gezeigt: der Appell
„bei Gheluvelt“ ist ein Sinnbild fuer die Zahlen des Sprechers. Alle Muetzen sind oben geschlossen (volk.unter_muetze), Wenzl nach messines.wenzl_fig.
Regeln: Wer geht, bewegt die Beine (Gangphase haengt am Weg); alles ist eine reine Funktion der Zeit; Gewalt zurueckhaltend (wer faellt, verschwindet – ein Kreuz entsteht)."""
import math
import numpy as np
from drei import Geo, Cam
import innen as I
import drei as _d
import lechfeld as LF, leben as LB, schwandorf as SW, front, heimat, abteil as AB, messines as MS

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def sma(a, b, x): x = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

FELD = (150.0, -120.0); SEITEN = (-255.0, 60.0); XD, XB = -225.0, -285.0           # Brustwehr der Deutschen / der Briten (x); beide laufen von y = 10 bis 150
GRAB = (62.0, -50.0); LIST = (34.0, -27.0); VERBAND = (-24.0, -15.0)
KHAKI = np.array(front.KHAKI); LEHM = np.array((0.27, 0.22, 0.16))

def kreuz(h=1.30, col=(0.88, 0.80, 0.62)):
    g = Geo(); g.box((-0.07, -0.07, 0.0), (0.07, 0.07, h), col); g.box((-0.07, -0.38, h * 0.64), (0.07, 0.38, h * 0.64 + 0.14), col); return g
def huegel(g, x, y, ang=0.0, col=LEHM):
    b = Geo(); b.sphere((0, 0, 0), 1.0, np.asarray(col) * 1.1, 0.0, 8, 4); I.add(g, b, I.place(x, y, 0.0, ang) @ I.sc(1.0, 0.42, 0.20))

def ruine(g, r, x, y, w, d, hh, ang, kamin=True):
    """Ausgebranntes Haus: Mauern in Zacken abgebrochen, dunkler Grund, Schutt, verkohlte Balken, manchmal steht der Kamin noch."""
    q = Geo(); col = np.array(((0.64, 0.37, 0.29), (0.60, 0.56, 0.48), (0.57, 0.32, 0.26), (0.68, 0.44, 0.33))[int(r.integers(4))]) * r.uniform(0.8, 1.05); ph = r.uniform(0, 6.28)
    for (ax, ay, bx, by) in ((-w / 2, -d / 2, w / 2, -d / 2), (w / 2, -d / 2, w / 2, d / 2), (w / 2, d / 2, -w / 2, d / 2), (-w / 2, d / 2, -w / 2, -d / 2)):
        L = math.hypot(bx - ax, by - ay); n = max(2, int(L / 1.5))
        for k in range(n):
            h = hh * (0.18 + 0.82 * abs(math.sin(k * 0.8 + ph))) * r.uniform(0.75, 1.0); ph += 0.35; u0, u1 = k / n, (k + 1) / n; x0, x1 = ax + (bx - ax) * u0, ax + (bx - ax) * u1; y0, y1 = ay + (by - ay) * u0, ay + (by - ay) * u1
            q.box((min(x0, x1) - 0.22, min(y0, y1) - 0.22, 0.0), (max(x0, x1) + 0.22, max(y0, y1) + 0.22, h), col * r.uniform(0.9, 1.06))
            if h > 3.2 and k % 2: mx, my = (x0 + x1) / 2, (y0 + y1) / 2; q.box((mx - 0.5 - 0.02 * (by != ay), my - 0.5 - 0.02 * (bx != ax), 1.2), (mx + 0.5 + 0.02 * (by != ay), my + 0.5 + 0.02 * (bx != ax), 2.5), (0.06, 0.05, 0.05))   # Fensterhoehle
    q.box((-w / 2 + 0.2, -d / 2 + 0.2, 0.0), (w / 2 - 0.2, d / 2 - 0.2, 0.30), (0.13, 0.11, 0.10))
    for k in range(12): s = r.uniform(0.25, 0.7); px, py = r.uniform(-w / 2 - 2.5, w / 2 + 2.5), r.uniform(-d / 2 - 2.5, d / 2 + 2.5); q.box((px - s, py - s * 0.8, 0.0), (px + s, py + s * 0.8, s * r.uniform(0.5, 1.0)), col * r.uniform(0.7, 0.95))
    for k in range(4): a_ = r.uniform(0, 3.14); px, py = r.uniform(-w / 3, w / 3), r.uniform(-d / 3, d / 3); I.limb(q, (px - 1.8 * math.cos(a_), py - 1.8 * math.sin(a_), 0.35), (px + 1.8 * math.cos(a_), py + 1.8 * math.sin(a_), r.uniform(0.5, 2.4)), 0.11, 0.10, (0.09, 0.08, 0.07), 5)
    if kamin and r.random() < 0.6: q.box((w / 2 - 1.3, -0.45, 0.0), (w / 2 - 0.4, 0.45, hh * 1.25), (0.42, 0.26, 0.20))
    I.add(g, q, I.place(x, y, 0.0, ang))

def stumpf(g, r, x, y):
    """Zerschossener Baum: Stamm, oben gesplittert, ein, zwei Aeste."""
    h = r.uniform(2.2, 5.5); c = (0.20, 0.16, 0.12); I.limb(g, (x, y, 0), (x + r.uniform(-0.3, 0.3), y + r.uniform(-0.3, 0.3), h), 0.24, 0.13, c, 6)
    for k in range(int(r.integers(1, 3))): a_ = r.uniform(0, 6.28); z = h * r.uniform(0.5, 0.9); I.limb(g, (x, y, z), (x + 1.3 * math.cos(a_), y + 1.3 * math.sin(a_), z + r.uniform(0.3, 1.2)), 0.10, 0.05, c, 5)

HAND = ((0.20, 0.07, 0.96), (0.20, -0.07, 0.96))                                      # beide Haende vor dem Leib (fuer reach=)
def muetze_hand(f, col, schirm=None):
    """Die abgenommene Muetze liegt in den TATSAECHLICHEN Haenden (f wurde mit reach=HAND gebaut)."""
    hm = (np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)) / 2; mz = Geo(); mz.revolve([(0.0, -0.035), (0.115, -0.035), (0.125, 0.03), (0.0, 0.04)], 12, tuple(col))
    if schirm is not None: mz.box((0.09, -0.08, -0.035), (0.19, 0.08, -0.02), tuple(schirm))
    I.add(f, mz, I.tr(hm[0] + 0.05, hm[1], hm[2] - 0.02) @ I.ry(1.25)); return f

def _unter_brit(g, zmax=0.93):
    """Alles am Kopf (Haar, Schaedel) im Kopfsystem unter den britischen Muetzendeckel (0,95–1,0 hr) und in die Muetzenwand druecken – VOR dem Anfuegen der Muetze."""
    hr = g.hr; Hd = np.asarray(g.Hd, float); Hi = np.linalg.inv(Hd)
    for k in range(len(g.p)):
        P = np.array(g.p[k], np.float32); L = P.astype(float) @ Hi[:3, :3].T + Hi[:3, 3]; z = L[:, 2] / hr; r = np.hypot(L[:, 0], L[:, 1]) / hr
        m = (z > 0.40) & (z < 1.45) & (r < 1.30)
        if not m.any(): continue
        wand = 0.97 * np.interp(z, [0.40, 0.60, 0.80, 0.95], [1.0, 1.0, 1.2, 1.13]); q = np.where(m & (r > wand), wand / np.maximum(r, 1e-6), 1.0)
        L[:, 0] *= q; L[:, 1] *= q; L[:, 2] = np.where(m & (z > zmax), zmax * hr, L[:, 2]); g.p[k] = (L @ Hd[:3, :3].T + Hd[:3, 3]).astype(np.float32)

def brite(art=3, muetze=True, **kw):
    """Britischer Infanterist 1914 (neue Figur aus innen.figur + lechfeld.gesicht): Khaki-Rock und -Hose, helles Webkoppel, steife Schirmmuetze."""
    kw.setdefault("h", 1.74); kw.setdefault("coat", tuple(KHAKI)); kw.setdefault("legs", tuple(KHAKI * 0.93)); kw.setdefault("shoes", (0.12, 0.09, 0.07)); kw.setdefault("style", "kurz"); kw.setdefault("skirt", 0)
    g = I.figur(**kw); LF.gesicht(g, art, None, haar=kw.get("hair", (0.25, 0.20, 0.14))); sc = g.s; hr = g.hr; d = Geo()
    d.revolve([(0.205 * sc, 0.235 * sc), (0.212 * sc, 0.24 * sc), (0.212 * sc, 0.285 * sc), (0.205 * sc, 0.29 * sc)], 20, (0.66, 0.62, 0.45)); I.add(g, d, g.T @ I.sc(0.70, 1, 1))
    if muetze: _unter_brit(g)                                                                                       # Runde 15: Haar stach oben durch den flachen Deckel (dunkle Scheibe)
    if muetze: m = Geo(); m.revolve([(hr * 1.0, hr * 0.40), (hr * 1.0, hr * 0.60), (hr * 1.22, hr * 0.80), (hr * 1.15, hr * 0.95), (1e-4, hr * 1.0)], 20, tuple(KHAKI * 0.92)); m.box((hr * 0.7, -hr * 0.6, hr * 0.36), (hr * 1.45, hr * 0.6, hr * 0.41), (0.30, 0.22, 0.14)); I.add(g, m, g.Hd)
    return g

class Rache:
    NP = 16
    def __init__(self, R):
        self.R = R; self.r = np.random.default_rng(3110); self.tmp = {}; self._sch = None
        self._welt(); self._feld(); self._seiten(); self._leben(); self.A = AB.Abteil(R); self._abteil()

    # ------------------------------------------------------------------------------------------------ Boden: EINE Flaeche, weiche Uebergaenge
    def farbe(self, XX, YY, nass=None):
        """Herbstliches Flandern: Gewanne (Wiese, Stoppel, Acker, Rueben) als stetige Funktion – Nachbarfelder laufen ueber einige Meter ineinander; Schlamm um Dorf und Linien."""
        PAL = np.array(((0.36, 0.46, 0.22), (0.70, 0.62, 0.34), (0.31, 0.24, 0.18), (0.47, 0.52, 0.27), (0.62, 0.56, 0.34), (0.29, 0.40, 0.21), (0.37, 0.28, 0.20), (0.42, 0.48, 0.24)))
        PAL = (PAL * 0.50 + PAL.mean(1)[:, None] * np.array((1.0, 0.96, 0.84)) * 0.50) * 0.84                      # Spaetherbst: stumpf, nass, grau-gruen (Farbverlauf des Films)
        wx = XX + 22.0 * np.sin(YY * 0.011); wy = YY + 18.0 * np.sin(XX * 0.009 + 1.0); u = (wx * 0.94 + wy * 0.34) / 78.0; v = (-wx * 0.34 + wy * 0.94) / 46.0
        iu = np.floor(u - 0.5); fu = sma(0.44, 0.56, u - 0.5 - iu)[..., None]; iv = np.floor(v - 0.5); fv = sma(0.41, 0.59, v - 0.5 - iv)[..., None]
        def pc(a, b): return PAL[np.clip((LF._hash(a, b, 3) * 8).astype(int), 0, 7)] * (0.90 + 0.20 * LF._hash(a, b, 9))[..., None]
        C = (pc(iu, iv) * (1 - fu) + pc(iu + 1, iv) * fu) * (1 - fv) + (pc(iu, iv + 1) * (1 - fu) + pc(iu + 1, iv + 1) * fu) * fv
        m = np.exp(-((XX / 150.0) ** 2 + (YY / 70.0) ** 2)); m = np.maximum(m, np.exp(-(((XX - SEITEN[0]) / 60.0) ** 2 + ((YY - 80.0) / 95.0) ** 2)))
        m = np.clip(m * 1.2, 0, 1)[..., None] * 0.72; C = C * (1 - m) + (LEHM * 1.25)[None, None] * m
        m = (0.85 * np.clip(1.25 * np.exp(-(((XX - FELD[0]) / 80.0) ** 2 + ((YY - FELD[1] + 5) / 60.0) ** 2)), 0, 1))[..., None]; C = C * (1 - m) + np.array((0.31, 0.31, 0.21))[None, None] * m      # Appellplatz: zertretene Wiese
        s = (1 - sma(2.6, 6.0, np.abs(YY - 4.0 * np.sin(XX * 0.006))))[..., None] * 0.9; C = C * (1 - s) + np.array((0.41, 0.37, 0.31))[None, None] * s
        kr = np.zeros_like(XX)
        for (x, y, rad) in self.krater: kr += np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (rad * rad * 1.6))
        C = C * (1 - 0.30 * np.clip(kr, 0, 1))[..., None]
        if nass is not None: C = C * (1 - 0.42 * nass)[..., None] + (LEHM * 0.62)[None, None] * (0.42 * nass)[..., None]
        if nass is not None and _d.LOOK:                                                                              # Runde 7f: der Feinbereich zeigt Korn – Schollen, zertretene Grasreste, nasse Flecken (vorher eine glatte Flaeche)
            h1 = LF._hash(np.round(XX / 0.5), np.round(YY / 1.0), 21); h2 = LF._hash(np.floor(XX / 2.3), np.floor(YY / 3.1), 23); gr = ((h2 > 0.62) * (1 - np.clip(nass * 3.0, 0, 1)) * 0.30)[..., None]
            C = (C * (1 - gr) + np.array((0.30, 0.33, 0.19))[None, None] * gr) * (0.86 + 0.26 * h1 + 0.08 * (h2 - 0.5))[..., None]
        return C * (0.95 + 0.07 * LF._hash(np.floor(XX / 5.0), np.floor(YY / 5.0), 5) + 0.04 * np.sin(XX * 0.21) * np.sin(YY * 0.17))[..., None]

    PX = (-335.0, -175.0); PY = (-15.0, 175.0); TIEF = 0.75                                                           # Feinbereich um die beiden Linien (echte Trichter, Graben, Aufwurf)
    def xt(self, name, y): x0, sg = (XD, 1.0) if name == "d" else (XB, -1.0); return x0 + 1.6 * np.sin(np.asarray(y, float) * 0.11 + (0.0 if sg > 0 else 1.0)) + sg * 0.95
    def hz(self, X, Y):
        """Gelaendehoehe im Feinbereich: Trichter (Mulde + aufgeworfener Rand), flacher Schuetzengraben hinter niedriger Brustwehr, Aushub dahinter. Ausserhalb 0."""
        X, Y = np.broadcast_arrays(np.asarray(X, float), np.asarray(Y, float)); h = np.zeros(X.shape)
        for (x, y, rad) in self.krater_p: r = np.hypot(X - x, Y - y) / rad; h += -0.40 * rad * np.clip(1 - r * r, 0, None) + 0.15 * rad * np.exp(-((r - 1.12) / 0.24) ** 2) * (r > 0.8)
        my = sma(6.0, 9.0, Y) * (1 - sma(151.0, 154.0, Y))
        for name, sg in (("d", 1.0), ("b", -1.0)):
            d = (X - self.xt(name, Y)) * sg; h += my * (-self.TIEF * (1 - sma(0.45, 0.80, np.abs(d))) + 0.30 * np.exp(-((d + 1.25) / 0.55) ** 2) + 0.20 * np.exp(-((d - 1.6) / 0.6) ** 2))
        rand = np.minimum(np.minimum(X - self.PX[0], self.PX[1] - X), np.minimum(Y - self.PY[0], self.PY[1] - Y)); return h * sma(0.0, 5.0, rand)
    def _welt(self):
        R = self.R; r = self.r; g = Geo(); self.rauch = []; baeume = []
        K = [(r.normal(0, 95), r.normal(0, 40), r.uniform(2.0, 4.5)) for k in range(70)] + [(r.uniform(XB + 8, XD - 8), r.uniform(-10, 170), r.uniform(1.6, 3.4)) for k in range(26)] + [(r.uniform(-480, 480), r.uniform(-420, 420), r.uniform(2.0, 4.0)) for k in range(48)]
        self.krater = [k for k in K if math.hypot(k[0] - FELD[0], k[1] - FELD[1]) > 85 and not (abs(k[0] - XD) < 8 or abs(k[0] - XB) < 8 or XD + 2 < k[0] < XD + 34 or XB - 34 < k[0] < XB - 2)]
        PX, PY = self.PX, self.PY; inp = lambda x, y, m=0.0: PX[0] + m < x < PX[1] - m and PY[0] + m < y < PY[1] - m
        self.krater_p = [k for k in self.krater if inp(k[0], k[1], 8.0)]; self.krater = [k for k in self.krater if not inp(k[0], k[1])]
        st = 5.0; xs = np.arange(-640.0, 640.0 + st, st); XX, YY = np.meshgrid(xs, xs); bo = Geo(); xm, ym = (XX[:-1, :-1] + XX[1:, 1:]) / 2, (YY[:-1, :-1] + YY[1:, 1:]) / 2
        MS._netz(bo, np.stack([XX, YY, np.zeros_like(XX)], -1), self.farbe(XX, YY), ~((xm > PX[0]) & (xm < PX[1]) & (ym > PY[0]) & (ym < PY[1])))
        XX, YY = np.meshgrid(np.arange(PX[0], PX[1] + 0.25, 0.5), np.arange(PY[0], PY[1] + 0.5, 1.0)); ZZ = self.hz(XX, YY); MS._netz(bo, np.stack([XX, YY, ZZ], -1), self.farbe(XX, YY, nass=np.clip(-ZZ / 0.5, 0, 1)))
        for (x, y, rad) in self.krater_p:                                                                                               # Wasser steht in den Trichtern
            rw = rad * 0.70; a = np.linspace(0, 2 * math.pi, 15); zw = -0.40 * rad * 0.51; bo.tris([[(x, y, zw), (x + rw * math.cos(a[i]), y + rw * math.sin(a[i]), zw), (x + rw * math.cos(a[i + 1]), y + rw * math.sin(a[i + 1]), zw)] for i in range(14)], (0.34, 0.36, 0.38))
        bo.quads([[(-3000, -3000, -0.08), (3000, -3000, -0.08), (3000, 3000, -0.08), (-3000, 3000, -0.08)]], (0.34, 0.32, 0.22)); self.m_boden = R.mesh(bo)
        for (x, y, rad) in self.krater:                                                                                                 # Trichter: aufgeworfener Rand, dunkler Grund (Wasser)
            g.revolve([(rad * 0.55, 0.05), (rad * 0.85, 0.13), (rad * 1.3, 0.035)], 12, LEHM * r.uniform(0.74, 0.92), 0.0, (x, y, 0.0)); g.revolve([(0.0, 0.05), (rad * 0.56, 0.05)], 10, (0.13, 0.13, 0.13), 0.0, (x, y, 0.0))
        def frei(x, y, rad=3.0): return (abs(y - 4.0 * math.sin(x * 0.006)) > 5.5 + rad and math.hypot(x - FELD[0], y - FELD[1]) > 75 + rad and not (XB - 62 < x < XD + 62 and -15 < y < 175) and math.hypot(x - GRAB[0], y - GRAB[1]) > 20 + rad and math.hypot(x - LIST[0], y - LIST[1]) > 9 + rad)
        self.frei = frei
        # Dorf an der Strasse: fast alles Ruine
        for sd in (-1, 1):
            x = -118.0
            while x < 122.0:
                w = float(r.uniform(8, 12)); d = float(r.uniform(9, 14)); y = sd * (7.5 + d / 2 + r.uniform(0, 2.5)) + 4.0 * math.sin(x * 0.006); x += w / 2
                if math.hypot(x - LIST[0], y - LIST[1]) > 13 and math.hypot(x - VERBAND[0], y - VERBAND[1]) > 9 and r.random() < 0.9:
                    if r.random() < 0.82: ruine(g, r, x, y, w, d, float(r.uniform(4.5, 7.5)), float(r.uniform(-0.08, 0.08))); self.rauch.append((x, y, 3.0)) if r.random() < 0.35 else None
                    else: hs, kk = SW.stadthaus(r, w, d, float(r.uniform(4.6, 6.0)), np.array((0.74, 0.68, 0.58)) * r.uniform(0.85, 1.0), (0.44, 0.25, 0.19)); I.add(g, hs, I.place(x, y, 0.0, (0.0 if sd < 0 else math.pi) + math.pi))
                x += w / 2 + float(r.uniform(1.5, 6.0))
        for k in range(16):                                                                                                             # zweite Reihe, Scheunen
            x, y = float(r.uniform(-110, 110)), float(r.choice([-1, 1]) * r.uniform(30, 52))
            if frei(x, y, 8): ruine(g, r, x, y, float(r.uniform(7, 11)), float(r.uniform(8, 14)), float(r.uniform(3.5, 6.0)), float(r.uniform(0, 3.14)))
        cx, cy = 28.0, 36.0; ruine(g, r, cx, cy + 6, 12.0, 26.0, 9.5, 0.0, kamin=False); g.box((cx - 3.6, cy - 14.5, 0.0), (cx + 3.6, cy - 7.3, 15.0), (0.56, 0.52, 0.46)); g.box((cx - 3.6, cy - 14.5, 15.0), (cx + 0.4, cy - 10.0, 19.5), (0.54, 0.50, 0.44)); g.box((cx - 3.6, cy - 14.5, 19.5), (cx - 1.6, cy - 12.6, 22.5), (0.52, 0.48, 0.42)); self.kirche = (cx, cy - 11.0, 20.0)
        for k in range(9): s = r.uniform(0.5, 1.3); g.box((cx + r.uniform(-8, 8) - s, cy - 16 + r.uniform(-4, 3) - s, 0.0), (cx + r.uniform(-8, 8) + s, cy - 16 + r.uniform(-4, 3) + s, s), np.array((0.52, 0.48, 0.42)) * r.uniform(0.8, 1.0))
        self.rauch += [(cx, cy + 8, 5.0), (cx + 2, cy, 6.0)]
        sx, sy = 122.0, 78.0; ruine(g, r, sx, sy, 26.0, 13.0, 10.5, 0.1); ruine(g, r, sx - 19, sy + 5, 8.0, 8.0, 12.0, 0.1, kamin=False); self.rauch += [(sx, sy, 6.0), (sx + 6, sy + 2, 6.0)]                                # Schloss (Ruine) im Park
        for k in range(34): a_ = r.uniform(0, 6.28); d_ = r.uniform(22, 60); px, py = sx + d_ * math.cos(a_), sy + d_ * math.sin(a_) * 0.8; (stumpf(g, r, px, py) if r.random() < 0.55 else baeume.append((px, py, 0.0, r.uniform(0.9, 1.4), *np.array((1.5, 1.0, 0.5)) * r.uniform(0.8, 1.1))))
        mx, my = 150.0, -24.0; g.revolve([(4.2, 0.0), (3.2, 3.5), (2.6, 4.2)], 10, (0.44, 0.40, 0.34), 0.0, (mx, my, 0.0))                                                         # Muehle: nur der Stumpf steht
        for k in range(5): a_ = k * 1.3; I.limb(g, (mx + 1.5 * math.cos(a_), my + 1.5 * math.sin(a_), 3.6), (mx + 5.5 * math.cos(a_), my + 5.5 * math.sin(a_), 0.4 + 1.2 * (k % 2)), 0.14, 0.12, (0.20, 0.16, 0.12), 5)
        # Verbandplatz: ein Haus, das noch steht, Rotkreuzfahne, Wartende
        vx, vy = VERBAND; hs, kk = SW.stadthaus(r, 9.0, 12.0, 5.2, (0.76, 0.72, 0.62), (0.42, 0.24, 0.18)); I.add(g, hs, I.place(vx, vy - 2.0, 0.0, math.pi)); I.limb(g, (vx + 6.0, vy + 5.0, 0.0), (vx + 6.0, vy + 5.0, 5.0), 0.06, 0.04, (0.8, 0.8, 0.78), 5)
        g.box((vx + 6.05, vy + 4.98, 3.8), (vx + 7.65, vy + 5.02, 4.9), (0.94, 0.94, 0.92)); g.box((vx + 6.65, vy + 4.95, 4.0), (vx + 7.05, vy + 5.05, 4.7), (0.80, 0.12, 0.10)); g.box((vx + 6.5, vy + 4.95, 4.2), (vx + 7.2, vy + 5.05, 4.5), (0.80, 0.12, 0.10))
        for k in range(7): I.put(g, LF.mann(None, gepaeck=False, gewehr=False, sitz=(k % 3 == 0), muetze=k % 2 == 0), vx + 5.5 + 1.1 * k, vy + 6.5 + 0.5 * math.sin(k * 2.0) - (0.0 if k % 3 else 0.0), 0.0 if k % 3 else -0.02, -math.pi / 2 + 0.3 * math.sin(k))
        for k in range(4): g.box((vx + 4.6 + 1.3 * (k % 2), vy + 8.6 + 0.0 * k, 0.0), (vx + 5.4 + 1.3 * (k % 2), vy + 9.3, 0.42 + 0.0 * k), (0.40, 0.32, 0.20))
        # Graeberfeld bei der Kirche (waechst), Feldgeistlicher, Totengraeber
        gx, gy = GRAB; self.grab = []
        for i in range(5):
            for j in range(12): x, y = gx - 14 + j * 2.5, gy + 6 - i * 3.2; huegel(g, x, y); self.grab.append((x - 0.95, y, 0.0, 1.0, 1.0, 1.0, 1.0))
        self.n_grab0 = 26; px, py = gx - 14 + 2 * 2.5 + 1.2, gy + 6 - 2 * 3.2 - 1.6; I.put(g, LF.pfarrer_ev(arms=((0.9, 1.5), (0.9, 1.5)), nod=0.3), px, py, 0.0, math.pi / 2)
        for k in range(7): I.put(g, MS.landser(None, rucksack=False, nah=False, muetze=False, nod=0.35, h=float(r.uniform(1.66, 1.82))), px - 3.0 + k * 1.0, py - 1.6 - 0.3 * (k % 2), 0.0, math.pi / 2 + 0.2 * (3 - k) / 3)
        for k in range(3): x, y = gx + 4 + 2.6 * k, gy - 9.5; f = LF.mann(None, gepaeck=False, gewehr=False, muetze=k != 1); I.limb(f, (0.25, -0.24, 0.0), (0.12, -0.24, 1.25), 0.025, 0.025, (0.36, 0.27, 0.17), 5); f.box((0.20, -0.33, 0.0), (0.30, -0.15, 0.28), (0.25, 0.25, 0.26)); I.put(g, f, x, y, 0.0, 1.2 + k); huegel(g, x + 1.0, y + 0.9, 0.5, LEHM * 0.85)
        # der tote Oberst (zugedeckt auf der Bahre), Maenner ohne Muetze, ein Offizier gruesst
        lx, ly = LIST; g.box((lx - 1.15, ly - 0.36, 0.16), (lx + 1.15, ly + 0.36, 0.22), (0.50, 0.46, 0.36))
        for sd in (-1, 1): I.limb(g, (lx - 1.4, ly + sd * 0.36, 0.20), (lx + 1.4, ly + sd * 0.36, 0.20), 0.03, 0.03, (0.36, 0.27, 0.17), 5); g.box((lx - 1.1, ly + sd * 0.36 - 0.03, 0.0), (lx - 1.0, ly + sd * 0.36 + 0.03, 0.18), (0.36, 0.27, 0.17)); g.box((lx + 1.0, ly + sd * 0.36 - 0.03, 0.0), (lx + 1.1, ly + sd * 0.36 + 0.03, 0.18), (0.36, 0.27, 0.17))
        DK = (0.62, 0.62, 0.56); g.box((lx - 1.05, ly - 0.44, 0.225), (lx + 1.05, ly + 0.44, 0.26), DK); g.box((lx - 1.05, ly - 0.47, 0.06), (lx + 1.05, ly - 0.44, 0.26), DK); g.box((lx - 1.05, ly + 0.44, 0.06), (lx + 1.05, ly + 0.47, 0.26), DK)                    # die Decke haengt ueber die Holme
        for sd in (-1, 1): g.box((lx + 0.92, ly + sd * 0.10 - 0.06, 0.26), (lx + 1.04, ly + sd * 0.10 + 0.06, 0.52), (0.10, 0.09, 0.08))                                                                 # die Stiefel sehen hervor
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, DK, 0.0, 14, 7); I.add(g, d_, I.tr(lx, ly, 0.36) @ I.sc(1.02, 0.34, 0.17)); d_ = Geo(); d_.sphere((0, 0, 0), 1.0, DK, 0.0, 10, 6); I.add(g, d_, I.tr(lx - 0.80, ly, 0.42) @ I.sc(0.20, 0.19, 0.15))
        I.limb(g, (lx - 0.45, ly + 0.05, 0.545), (lx + 0.55, ly - 0.03, 0.535), 0.018, 0.012, (0.70, 0.70, 0.72), 5); g.box((lx - 0.52, ly - 0.02, 0.52), (lx - 0.44, ly + 0.12, 0.57), (0.74, 0.58, 0.24))                 # sein Degen auf der Decke
        for k, (dx, dy, w) in enumerate(((-0.6, 1.5, -1.45), (0.5, 1.6, -1.6), (1.5, 1.4, -1.9), (-1.6, 1.3, -1.2), (2.3, 0.3, 3.0), (-2.4, 0.2, 0.1))):
            I.put(g, muetze_hand(MS.landser(None, rucksack=k % 2 == 0, nah=True, art=50 + k, bart="schnauz" if k == 1 else None, muetze=False, nod=0.40, h=1.68 + 0.03 * k, hair=((0.70, 0.56, 0.30), (0.40, 0.27, 0.14), (0.10, 0.09, 0.08))[k % 3], reach=HAND), (0.47, 0.46, 0.36), (0.12, 0.11, 0.10)), lx + dx, ly + dy, 0.0, w)
        I.put(g, MS.landser(None, rucksack=False, nah=True, art=58, bart="schnauz", h=1.80, reach=(None, (0.12, -0.16, 1.66))), lx - 2.3, ly - 1.0, 0.0, 0.42)                                                      # gruesst
        # Umland: Hecken, Pappelreihen, Hofruinen, Schober, Stuempfe, Pfahlreihen
        for k in range(120):
            x, y = float(r.uniform(-600, 600)), float(r.uniform(-560, 560)); w = float(r.choice([0.0, math.pi / 2]) + r.uniform(-0.15, 0.15)); L = float(r.uniform(40, 140)); pap = r.random() < 0.35
            for s in np.arange(0, L, 8.0 if pap else 3.2):
                px, py = x + math.cos(w) * s, y + math.sin(w) * s
                if not frei(px, py, 2.0) or abs(px) < 130 and abs(py) < 60: continue
                if pap:
                    if r.random() < 0.35: stumpf(g, r, px, py)
                    else: I.limb(g, (px, py, 0), (px, py, 3.0), 0.16, 0.12, (0.26, 0.20, 0.14), 5); hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.42, 0.36, 0.14)) * r.uniform(0.85, 1.1), 0.0, 7, 5); I.add(g, hs, I.tr(px, py, 8.0) @ I.sc(1.4, 1.4, 6.0))
                else: hs = Geo(); hs.sphere((0, 0, 0), 1.0, np.array((0.30, 0.29, 0.14)) * r.uniform(0.8, 1.15), 0.0, 6, 4); I.add(g, hs, I.tr(px, py, 0.7) @ I.sc(r.uniform(1.4, 2.0), r.uniform(1.2, 1.7), r.uniform(1.0, 1.5)))
        for k in range(46):
            x, y = float(r.uniform(-580, 580)), float(r.uniform(-540, 540))
            if not frei(x, y, 14) or (abs(x) < 140 and abs(y) < 70): continue
            if k % 3 == 0: g.revolve([(0.0, 0.0), (2.6, 0.0), (2.9, 1.6), (1.6, 3.6), (0.0, 4.4)], 10, np.array((0.60, 0.50, 0.26)) * r.uniform(0.85, 1.05), 0.0, (x, y, 0.0))
            else:
                ruine(g, r, x, y, float(r.uniform(8, 13)), float(r.uniform(9, 16)), float(r.uniform(4, 6.5)), float(r.uniform(0, 3.14))); ruine(g, r, x + 14, y + 6, 7.0, 10.0, 4.0, float(r.uniform(0, 3.14)), kamin=False)
                if r.random() < 0.4: self.rauch.append((x, y, 3.0))
                for i in range(5): baeume.append((x + r.uniform(-22, 22), y + r.uniform(-22, 22), 0.0, r.uniform(0.6, 1.0), *np.array((1.4, 0.95, 0.5)) * r.uniform(0.8, 1.1)))
        for k in range(70):
            x, y = float(r.uniform(-300, 300)), float(r.uniform(-200, 200))
            if frei(x, y, 3) and not (abs(y) < 9): stumpf(g, r, x, y)
        for k in range(120):
            x, y = float(r.uniform(-600, 600)), float(r.uniform(-560, 560))
            if frei(x, y, 5) and not (abs(x) < 130 and abs(y) < 55): baeume.append((x, y, 0.0, r.uniform(0.8, 1.3), *np.array((1.45, 1.0, 0.5)) * r.uniform(0.75, 1.1)))
        for x in np.arange(-560, 560, 16.0):                                                                                            # Chausseebaeume, viele zerschossen
            for sd in (-1, 1):
                y = 4.0 * math.sin(x * 0.006) + sd * 6.6
                if abs(x) < 125: continue
                if r.random() < 0.5: stumpf(g, r, float(x), y)
                else: baeume.append((float(x), y, 0.0, r.uniform(1.0, 1.3), *np.array((1.4, 1.0, 0.5)) * r.uniform(0.8, 1.1)))
        self.g = g; self.baeume = baeume

    # ------------------------------------------------------------------------------------------------ das Regiment auf dem Acker: 12 Kompanien je 250
    def _feld(self):
        R = self.R; r = self.r; g = self.g; P = [];
        for b in range(3):
            for k in range(4):
                for gl in range(10):
                    for ro in range(25): P.append((FELD[0] + (b - 1) * 33.0 + (ro - 12) * 1.05, FELD[1] + 30.0 - k * 17.5 - gl * 1.25))
        n = len(P); self.P = np.array(P) + r.uniform(-0.06, 0.06, (n, 2)); self.n = n; self.gr = r.uniform(0.93, 1.05, n); self.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 1)) + r.normal(0, 0.02, (n, 3)), 0.86, 1.14); self.sway = r.uniform(0, 6.28, n)
        self.i_wenzl = 1 * 1000 + 0 * 250 + 0 * 25 + 12; p = self.P[self.i_wenzl]; self.wenzl = (float(p[0]), float(p[1]), 0.0); nb = self.i_wenzl - 1                                # Wenzl: vorderes Glied der 5. Kompanie; der Mann rechts neben ihm fehlt
        bleibt = np.zeros(n, bool); kand = np.delete(np.arange(n), [self.i_wenzl, nb]); bleibt[r.choice(kand, 724, replace=False)] = True; bleibt[self.i_wenzl] = True; self.bleibt = bleibt
        self.weg_t = np.where(bleibt, 1e9, 476.35 + 1.4 * r.random(n)); weg = np.where(~bleibt)[0]; weg = weg[weg != nb]; tot = np.concatenate([r.choice(weg, 749, replace=False), [nb]])                       # jeder Vierte: 750 Kreuze
        self.kreuz_t = np.full(n, 1e9); self.kreuz_t[tot] = 481.2 + 1.5 * r.random(750); self.weg_t[nb] = 477.2; self.kreuz_t[nb] = 482.3
        self.m_mann = R.mesh(heimat.gedreht(LF.mann(None), math.pi / 2), instances=np.zeros((n, 7), np.float32))
        self.m_fein = None
        if _d.LOOK:                                                                                                                    # Runde 7f: Feinboden um Wenzl (die Nahaufnahme stand auf dem 5-m-Raster = glatte Flaeche): zertretene Wiese mit Schollen, 4 cm ueber dem Grobboden, Rand laeuft aus
            def platzf(X, Y):                                                                                                         # Runde 9: Farbe des ruhigen Appellplatzes (auch Grundton des Feinbodens, damit dieser nicht als braunes Rechteck im Feld steht)
                q1 = LF._hash(np.floor(X / 3.0), np.floor(Y / 2.0), 41); q2 = LF._hash(np.round(X), np.round(Y), 43); gasse = np.exp(-(((np.abs(X - FELD[0]) - 16.5) / 3.0) ** 2))[..., None] * 0.35
                c1 = (np.array((0.325, 0.33, 0.215))[None, None] * (1 - gasse) + (LEHM * 0.95)[None, None] * gasse) * (0.955 + 0.06 * q1 + 0.03 * q2)[..., None]
                rp = np.clip(np.minimum(np.minimum(X - (FELD[0] - 78.0), FELD[0] + 78.0 - X), np.minimum(Y - (FELD[1] - 52.0), FELD[1] + 56.0 - Y)) / 16.0, 0, 1)[..., None]; rp = rp * rp * (3 - 2 * rp); return self.farbe(X, Y) * (1 - rp) + c1 * rp
            sf = 0.3; XF, YF = np.meshgrid(np.arange(p[0] - 34.0, p[0] + 34.0 + sf, sf), np.arange(p[1] - 26.0, p[1] + 30.0 + sf, sf)); C0 = platzf(XF, YF)
            h1 = LF._hash(np.round(XF / sf), np.round(YF / sf), 31); h2 = LF._hash(np.floor(XF / 1.7), np.floor(YF / 2.1), 33); h3 = LF._hash(np.floor(XF / 0.9), np.floor(YF / 0.6), 35)
            mud = ((h2 > 0.58) * 0.20)[..., None]; C1 = (C0 * (1 - mud) + (LEHM * 1.0)[None, None] * mud) * (0.90 + 0.17 * h1 + 0.06 * (h3 - 0.5))[..., None]
            rd = np.clip(np.minimum(np.minimum(XF - XF.min(), XF.max() - XF), np.minimum(YF - YF.min(), YF.max() - YF)) / 14.0, 0, 1)[..., None]; rd = rd * rd * (3 - 2 * rd); fb = Geo(); MS._netz(fb, np.stack([XF, YF, np.full_like(XF, 0.08)], -1), C0 * (1 - rd) + C1 * rd); self.m_fein = R.mesh(fb)
            # Runde 9 (Nutzer: „Untergrund nicht sauber“): der ganze Appellplatz als ruhige, zertretene Wiese im 1-m-Raster (4 cm ueber dem fleckigen 5-m-Grobboden), Rand laeuft aus
            XP, YP = np.meshgrid(np.arange(FELD[0] - 78.0, FELD[0] + 78.5, 1.0), np.arange(FELD[1] - 52.0, FELD[1] + 56.5, 1.0))
            pb = Geo(); MS._netz(pb, np.stack([XP, YP, np.full_like(XP, 0.04)], -1), platzf(XP, YP)); self.m_platz = R.mesh(pb)
        dw = np.hypot(self.P[:, 0] - p[0], self.P[:, 1] - p[1]); self.nah = (dw < 6.5) & (np.arange(n) != self.i_wenzl); self.nah_v = np.arange(n) % 5                                   # um Wenzl: ausgearbeitete Maenner (fuenf Koepfe), als Exemplare
        self.m_nah = [R.mesh(heimat.gedreht(MS.landser("fuss", art=(21, 34, 47, 5, 68)[v], bart="schnauz" if v in (1, 4) else None, h=(1.76, 1.80, 1.73, 1.78, 1.75)[v], turn=(0.0, 0.12, -0.10, 0.05, -0.06)[v], nod=(0.05, 0.14, 0.0, 0.2, 0.08)[v]), math.pi / 2), instances=np.zeros((int((self.nah & (self.nah_v == v)).sum()), 7), np.float32)) for v in range(5)]
        self.m_wz = R.mesh(heimat.gedreht(MS.wenzl_fig("fuss"), math.pi / 2)); self.m_kreuz = R.mesh(heimat.gedreht(kreuz(), 0.0), instances=np.zeros((n, 7), np.float32))
        rs = Geo(); I.rbox(rs, (-0.24, -0.19, 0.0), (0.20, 0.19, 0.26), (0.45, 0.44, 0.34), 0.06); rs.box((-0.25, -0.10, 0.04), (-0.235, 0.10, 0.20), (0.30, 0.20, 0.12)); rs.revolve([(0.0, 0.0), (0.118, 0.0), (0.123, 0.085), (0.118, 0.095), (0.0, 0.098)], 14, (0.50, 0.50, 0.45), 0.0, (-0.02, 0.0, 0.26)); I.limb(rs, (-0.55, 0.32, 0.05), (0.70, 0.26, 0.05), 0.04, 0.035, (0.30, 0.20, 0.12), 5)
        self.m_rest = R.mesh(rs, instances=np.zeros((n, 7), np.float32)); self._lager(g, r)                                           # was vom Fehlenden am Platz bleibt: Rucksack, Muetze, Gewehr
        fx, fy = FELD[0], FELD[1] + 36.0                                                                                               # vor der Front: Offizier mit der Liste, Schreiber, zwei Offiziere, ein Pferd
        f = MS.landser(None, rucksack=False, nah=True, art=61, bart="schnauz", h=1.80, nod=0.3, reach=((0.30, 0.10, 1.22), (0.30, -0.10, 1.22))); f.box((0.28, -0.13, 1.20), (0.32, 0.13, 1.42), (0.90, 0.88, 0.80)); I.put(g, f, fx, fy, 0.0, -math.pi / 2)
        I.put(g, MS.landser(None, rucksack=False, nah=True, art=62, h=1.72), fx + 1.4, fy + 0.4, 0.0, -math.pi / 2 - 0.3); I.put(g, MS.landser(None, rucksack=False, nah=True, art=63, h=1.76, bart="schnauz"), fx - 1.6, fy + 0.6, 0.0, -math.pi / 2 + 0.3)
        I.put(g, LB.pferd((0.30, 0.20, 0.13), kopf_unten=True), fx + 19.0, fy + 3.0, 0.0, 2.6); I.put(g, MS.landser(None, rucksack=False, nah=False), fx + 20.6, fy + 2.4, 0.0, 2.9)

    def _lager(self, g, r):
        """Hintergrundleben am Appellplatz (ANNAHME): Feldkueche mit Schlange, Bagagewagen, Zelte aus Zeltbahnen, Strohhaufen, Verwundete auf Kisten, Tisch des Schreibers."""
        fx, fy = FELD; kx, ky = fx - 64.0, fy - 6.0
        g.box((kx - 0.9, ky - 0.6, 0.55), (kx + 0.9, ky + 0.6, 1.25), (0.30, 0.33, 0.29)); g.revolve([(0.42, 0.0), (0.44, 0.18), (0.30, 0.24)], 12, (0.20, 0.20, 0.20), 0.0, (kx - 0.3, ky, 1.25)); I.limb(g, (kx + 0.6, ky, 1.25), (kx + 0.6, ky, 2.7), 0.09, 0.08, (0.15, 0.15, 0.15), 6)
        for sd in (-1, 1): I.limb(g, (kx, ky + sd * 0.66, 0.55), (kx, ky + sd * 0.76, 0.55), 0.55, 0.55, (0.26, 0.20, 0.14), 12)
        I.limb(g, (kx + 0.9, ky, 0.75), (kx + 2.6, ky, 0.35), 0.04, 0.04, (0.30, 0.22, 0.14), 5); self.rauch.insert(0, (kx + 0.6, ky, 2.8)); I.put(g, LF.mann(None, gepaeck=False, gewehr=False, muetze=False), kx - 0.3, ky - 1.15, 0.0, math.pi / 2)
        for k in range(9): I.put(g, LF.mann(None, gepaeck=False, gewehr=False), kx - 1.6 - 0.85 * k, ky - 1.5 + 0.12 * math.sin(k * 1.7), 0.0, 0.15 * math.sin(k * 2.3))
        for k in range(3): LF.wagen(g, fx + 60.0 + 1.5 * math.sin(k * 2.0), fy - 22.0 + 13.0 * k, math.pi / 2 + 0.12 * math.sin(k * 3.0), np.random.default_rng(40 + k), last=("plane", "kisten", "plane")[k], pferde=2 if k != 1 else 0)
        for k in range(3): I.put(g, LB.pferd(((0.30, 0.20, 0.13), (0.20, 0.16, 0.13), (0.46, 0.36, 0.24))[k], kopf_unten=True), fx + 67.0 + 2.2 * k, fy - 6.0 + 0.8 * k, 0.0, 1.2 + 0.5 * k)
        for k in range(10):                                                                                                              # Zelte aus zusammengeknoepften Zeltbahnen, dazwischen Stroh
            x, y = fx - 62.0 + (k % 5) * 4.6 - (30.0 if _d.LOOK else 0.0), fy + 20.0 + (k // 5) * 5.4 + 0.4 * math.sin(k * 2.1); g.revolve([(1.55, 0.0), (0.0, 1.35)], 4, np.array((0.55, 0.50, 0.34)) * r.uniform(0.9, 1.08), 0.0, (x, y, 0.0))
        for k in range(7):
            x, y = fx - 66.0 + r.uniform(0, 26), fy + 13.0 + r.uniform(-1.5, 1.5)
            if _d.LOOK:                                                                                                                  # Strohschuetten als niedrige, unregelmaessige Haufen bei den Zelten (waren grellgelbe Scheiben mitten in der Aufstellung)
                x -= 30.0; q = Geo(); q.sphere((0, 0, 0), 1.0, np.array((0.60, 0.53, 0.30)) * r.uniform(0.88, 1.04), 0.0, 9, 5); I.add(g, q, I.tr(x, y, 0.0) @ I.rz(r.uniform(0, 3.1)) @ I.sc(r.uniform(0.9, 1.3), r.uniform(0.6, 0.9), r.uniform(0.28, 0.40)))
            else: g.revolve([(0.0, 0.0), (1.1, 0.0), (0.9, 0.35), (0.0, 0.55)], 9, np.array((0.78, 0.67, 0.34)) * r.uniform(0.9, 1.05), 0.0, (x, y, 0.0))
        vx, vy = fx + 52.0, fy + 30.0; I.limb(g, (vx - 2.0, vy + 2.0, 0.0), (vx - 2.0, vy + 2.0, 3.6), 0.05, 0.04, (0.8, 0.8, 0.78), 5); g.box((vx - 1.95, vy + 1.98, 2.6), (vx - 0.65, vy + 2.02, 3.5), (0.94, 0.94, 0.92)); g.box((vx - 1.45, vy + 1.95, 2.75), (vx - 1.15, vy + 2.05, 3.35), (0.80, 0.12, 0.10)); g.box((vx - 1.6, vy + 1.95, 2.92), (vx - 1.0, vy + 2.05, 3.18), (0.80, 0.12, 0.10))
        for k in range(8):                                                                                                               # Leichtverwundete sitzen auf Kisten und warten
            x, y = vx + 1.3 * (k % 4), vy - 1.6 * (k // 4); g.box((x - 0.30, y - 0.25, 0.0), (x + 0.22, y + 0.25, 0.44), (0.42, 0.33, 0.21)); I.put(g, LF.mann(None, gepaeck=False, gewehr=False, sitz=True, muetze=k % 3 != 0), x, y, 0.0, -math.pi / 2 + 0.3 * math.sin(k * 1.9))
        tx, ty = fx - 14.0, fy + 39.0; self.tisch = (tx, ty); g.box((tx - 0.45, ty - 0.75, 0.74), (tx + 0.45, ty + 0.75, 0.78), (0.46, 0.35, 0.22))                                    # Tisch des Schreibers, Listen, Kiste als Sitz
        for (dx, dy) in ((-0.38, -0.68), (0.38, -0.68), (-0.38, 0.68), (0.38, 0.68)): g.box((tx + dx - 0.035, ty + dy - 0.035, 0.0), (tx + dx + 0.035, ty + dy + 0.035, 0.74), (0.40, 0.30, 0.19))
        g.box((tx - 0.22, ty - 0.30, 0.78), (tx + 0.20, ty + 0.06, 0.787), (0.93, 0.91, 0.84)); g.box((tx - 0.20, ty + 0.22, 0.78), (tx + 0.20, ty + 0.52, 0.80), (0.88, 0.85, 0.76)); g.box((tx - 0.95, ty - 0.24, 0.0), (tx - 0.50, ty + 0.24, 0.46), (0.42, 0.33, 0.21))
        for k in range(6): g.box((tx - 0.17, ty - 0.27 + 0.05 * k, 0.787), (tx + 0.15, ty - 0.255 + 0.05 * k, 0.790), (0.25, 0.23, 0.22))
    def schreiber(self, t):
        """Der Schreiber streicht Namen aus der Liste: die rechte Hand faehrt eine Zeile entlang, hebt ab, setzt bei der naechsten an. Stift aus der tatsaechlichen Hand."""
        tx, ty = self.tisch; z = (t * 0.8) % 1.0; zl = int(t * 0.8) % 6; zug = sma(0.15, 0.60, z); ab = sma(0.62, 0.75, z) * (1 - sma(0.88, 1.0, z))
        f = MS.landser(None, False, False, True, art=64, bart="schnauz", sit=True, seat=0.46, lean=0.16, nod=0.42, h=1.72, reach=((0.46, 0.34, 0.83), (0.40 + 0.10 * zug, -0.22 + 0.045 * zl, 0.86 + 0.05 * ab)))
        h = np.asarray(f.hands[1], float); I.limb(f, tuple(h + (0.0, 0.0, 0.05)), (h[0] + 0.03, h[1] + 0.01, h[2] - 0.065), 0.007, 0.005, (0.80, 0.62, 0.20), 5)
        g = Geo(); I.put(g, f, tx - 0.72, ty, 0.0, 0.0); self._mesh("schr", g, np.eye(4)); return self.tmp["schr"]

    # ------------------------------------------------------------------------------------------------ die beiden Seiten
    def _seiten(self):
        R = self.R; r = self.r; g = self.g; self.S = {}; dr = []; T = self.TIEF; H = lambda x, y: float(self.hz(x, y))
        SCH = dict(d=[54, 62, 50, 58], b=[56, 48, 60, 52]); OPF = dict(b=[59, 51, 63, 55], d=[60, 52, 64, 56])                                # Schuetzen und Getroffene im nahen Teil der Linien (gross im Bild)
        def schuetze(f):                                                                                                                # Gewehr aus den tatsaechlichen Haenden, liegt auf der Brustwehr
            hl, hr = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); e = (hl - hr) / np.linalg.norm(hl - hr); I.limb(f, tuple(hr - e * 0.28), tuple(hl + e * 0.52), 0.024, 0.014, (0.28, 0.18, 0.10), 6); return f
        for name, x0, sg, col in (("d", XD, 1.0, None), ("b", XB, -1.0, KHAKI)):                                                             # sg = Richtung nach hinten (weg vom Gegner)
            for y in np.arange(8.0, 152.0, 0.62):                                                                                         # niedrige Brustwehr: eine Lage Sandsaecke auf dem Aufwurf, leicht geschwungen
                xx = float(self.xt(name, y)) - sg * 1.05 + r.uniform(-0.06, 0.06); b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.44, 0.40, 0.29)) * r.uniform(0.8, 1.1), 0.0, 6, 4); I.add(g, b, I.tr(xx, y, H(xx, y) + 0.13) @ I.sc(0.40, 0.36, 0.19))
            ys = np.arange(10.0, 150.0, 1.7); n = len(ys); P = np.stack([self.xt(name, ys) + r.uniform(-0.08, 0.08, n), ys + r.uniform(-0.25, 0.25, n)], 1); w = math.pi if sg > 0 else 0.0
            f = LF.mann(None, gewehr=False) if col is None else MS.brite(None, gewehr=False); I.limb(f, (0.18, -0.22, 1.40), (1.0, -0.10, 1.42), 0.022, 0.016, (0.26, 0.17, 0.10), 5)                # Gewehr auf der Brustwehr
            fein = (np.abs(ys - 101.0) < 9.0)                                                                                             # nahe der Kamera: ausgearbeitete Schuetzen (als Exemplare, damit auch sie fehlen koennen)
            kw = dict(lean=0.16, nod=-0.04, reach=((0.52, -0.02, 1.37), (0.24, -0.16, 1.36)))
            ff = schuetze(MS.landser(None, rucksack=False, art=31, h=1.74, **kw) if col is None else brite(art=5, h=1.74, **kw))
            m = R.mesh(heimat.gedreht(f, w), instances=np.zeros((n, 7), np.float32)); mf = R.mesh(heimat.gedreht(ff, w), instances=np.zeros((int(fein.sum()), 7), np.float32))
            gx0 = x0 + sg * 11.0; G = [(gx0 + sg * i * 3.0, 16.0 + j * 2.6) for i in range(6) for j in range(52)]; order = r.permutation(len(G)); G = [G[k] for k in order]; G[150:] = sorted(G[150:], key=lambda p: abs(p[1] - 104.0) + 0.3 * abs(p[0] - gx0))
            for (x, y) in G[:210]: huegel(g, x, y, 0.0, LEHM * (1.0 if sg > 0 else 0.95))                                                    # Grabhuegel laengs x, das Kreuz am Kopfende (auf der vom Gegner abgewandten Seite)
            for k in range(36): x, y = x0 + sg * r.uniform(3.5, 8.5), r.uniform(8, 152); g.box((x - 0.4, y - 0.3, 0.0), (x + 0.4, y + 0.3, 0.4), np.array((0.40, 0.32, 0.20)) * r.uniform(0.8, 1.1))                  # Kisten, Gepaeck hinter der Linie
            for k in range(11):
                x, y = x0 + sg * r.uniform(4, 8.5), 12.0 + k * 12.5 + r.uniform(-3, 3)
                if abs(y - 101.0) > 9: I.put(g, LF.mann(None, gewehr=False) if col is None else MS.brite(None, gewehr=False), x, y, 0.0, r.uniform(0, 6.28)) if k % 2 else I.put(g, LF.mann(None, sitz=True, gewehr=False) if col is None else MS.brite(None, sitz=True, gewehr=False), x, y, 0.0, r.uniform(0, 6.28))
            self.S[name] = dict(x0=x0, sg=sg, P=P, m=m, mf=mf, fein=fein, gr=r.uniform(0.94, 1.05, n), tint=np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14), G=np.array(G), n0=150, m_kreuz=R.mesh(heimat.gedreht(kreuz(), 0.0), instances=np.zeros((len(G), 7), np.float32)))
            pf = []
            for k in range(48):                                                                                                         # Drahthindernis vor der Brustwehr: zwei Pfahlreihen, Draht im Zickzack und laengs
                x, y = x0 - sg * (9.0 + 2.0 * (k % 2)) + r.uniform(-0.3, 0.3), 9.0 + k * 3.0 + r.uniform(-0.4, 0.4); z = H(x, y); I.limb(g, (x, y, z), (x + r.uniform(-0.08, 0.08), y, z + 1.15), 0.06, 0.05, (0.30, 0.24, 0.17), 4); pf.append((x, y, z))
            pf = np.array(pf)
            for hh in (1.08, 0.62): dr.append(pf + (0, 0, hh)); dr.append(pf[0::2] + (0, 0, hh - 0.1)); dr.append(pf[1::2] + (0, 0, hh - 0.2))
        self.l_draht = R.lines(dr)
        # Trauernde: zwei Deutsche an einem Grab (einer ohne Muetze); drueben ein Brite, die Muetze in den Haenden
        d = self.S["d"]; k0 = int(np.argmin(np.hypot(d["G"][:150, 0] - (XD + 20.0), d["G"][:150, 1] - 101.0))); gp = d["G"][k0]; self.d_grab = (float(gp[0]), float(gp[1]))
        I.put(g, muetze_hand(MS.landser(None, rucksack=False, nah=True, art=71, muetze=False, nod=0.4, h=1.74, hair=(0.30, 0.20, 0.12), reach=HAND), (0.47, 0.46, 0.36), (0.12, 0.11, 0.10)), gp[0] + 0.8, gp[1] + 1.2, 0.0, -1.1); I.put(g, MS.landser("fuss", rucksack=True, nah=True, art=72, bart="schnauz", nod=0.3, h=1.78), gp[0] + 0.25, gp[1] + 2.1, 0.0, -1.3)
        dn = np.hypot(d["G"][:150, 0] - (gp[0] - 4.5), d["G"][:150, 1] - (gp[1] - 2.5)); dn[k0] = 1e9; self.nebel_i = np.argsort(dn)[:7]                              # „die aus dem Nebel“: sieben Kreuze nahe der Kamera
        b = self.S["b"]; k0 = int(np.argmin(np.hypot(b["G"][:b["n0"], 0] - (XB - 14.0), b["G"][:b["n0"], 1] - 100.0))); gp = b["G"][k0]; self.brit = (float(gp[0]) - 0.75, float(gp[1]) + 1.25, 0.0); self.brit_grab = (float(gp[0]), float(gp[1]))
        f = muetze_hand(brite(art=4, muetze=False, hair=(0.46, 0.30, 0.16), nod=0.36, h=1.76, reach=HAND), KHAKI * 0.92, (0.30, 0.22, 0.14)); I.put(g, f, self.brit[0], self.brit[1], 0.0, -2.07)     # steht seitlich am Kreuz, die Muetze in den Haenden
        I.put(g, brite(art=6, h=1.70, nod=0.25, arms=((0.05, 0.2), (0.05, 0.2))), self.brit[0] + 1.5, self.brit[1] + 1.5, 0.0, -2.2)
        kx = float(gp[0]) - 0.95 - 0.07; g.box((kx - 0.012, gp[1] - 0.23, 0.40), (kx, gp[1] + 0.23, 0.70), (0.90, 0.88, 0.80))                              # Taefelchen am Kreuz (Westseite): nur „R.I.P.“ und eine unleserliche Zeile (kein erfundener Name)
        heimat.schrift(g, "R.I.P.", 0.105, (kx - 0.018, gp[1], 0.555), (0.0, -1.0, 0.0), (0.0, 0.0, 1.0), (0.10, 0.09, 0.08)); g.box((kx - 0.018, gp[1] - 0.05, 0.475), (kx - 0.012, gp[1] + 0.16, 0.495), (0.22, 0.20, 0.19)); g.box((kx - 0.018, gp[1] - 0.17, 0.475), (kx - 0.012, gp[1] - 0.08, 0.495), (0.22, 0.20, 0.19))
        # Schuesse des Kreislaufs: (Zeit, wer schiesst, Schuetze, Grab drueben, wer dort fehlt)
        self.schuss = []
        for q, (t0, wer) in enumerate(((506.9, "d"), (509.1, "b"), (510.9, "d"), (511.8, "b"), (512.6, "d"), (513.3, "b"), (513.9, "d"), (514.4, "b"))):
            o_ = "b" if wer == "d" else "d"; self.schuss.append((t0, wer, SCH[wer][q // 2], self.S[o_]["n0"] + q // 2, OPF[o_][q // 2]))

    # ------------------------------------------------------------------------------------------------ Leben
    def _leben(self):
        R = self.R; r = self.r; g = self.g; NP = self.NP
        self.m_welt = R.mesh(g); self.m_baum = R.mesh(SW.laubbaum(np.random.default_rng(8), 1.0), instances=np.array(self.baeume, np.float32)); self.m_grab = R.mesh(heimat.gedreht(kreuz(), 0.0), instances=np.zeros((len(self.grab), 7), np.float32))
        self.m_ge = [R.mesh(LF.mann(k / NP)) for k in range(NP)]; self.m_trage = [[], []]
        for last in (0, 1):                                                                                                             # Krankentraeger: zwei Mann, Trage an den (kaum pendelnden) Haenden
            for k in range(NP):
                t_ = Geo()
                for dx, ph in ((1.15, k / NP), (-1.15, (k / NP + 0.5) % 1.0)): I.add(t_, LF.mann(ph, gepaeck=False, gewehr=False, amp=0.55), I.tr(dx, 0, 0))
                for sd in (-1, 1): I.limb(t_, (-1.35, sd * 0.235, 0.86), (1.45, sd * 0.235, 0.86), 0.022, 0.022, (0.36, 0.27, 0.17), 5)
                t_.box((-0.95, -0.235, 0.85), (1.0, 0.235, 0.875), (0.62, 0.60, 0.50))
                if last: d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.40, 0.41, 0.37), 0.0, 10, 6); I.add(t_, d_, I.tr(0.0, 0, 0.98) @ I.sc(0.85, 0.22, 0.13)); t_.sphere((0.72, 0, 1.0), 0.10, tuple(LF.HAUT), 0.0, 6, 4)
                self.m_trage[last].append(R.mesh(t_))
        self.tr_weg = [np.array(((-150.0, -5.7), (-90.0, -4.66), (-30.0, -3.3), (-25.0, -7.0), (-31.0, -4.3), (-90.0, -5.6), (-150.0, -6.6))),          # Krankentraeger bleiben am suedlichen Strassenrand (frei von Truemmern), Wende am Verbandplatz
                       np.array(((70.0, -1.0), (30.0, -1.9), (-15.0, -3.0), (-21.0, -7.0), (-14.0, -3.9), (30.0, -2.8), (70.0, -1.9)))]
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, np.random.default_rng(3), last="plane", pferde=0); self.m_wagen = R.mesh(wg); self.m_ross = [R.mesh(LB.pferd((0.30, 0.20, 0.13), gang=2 * math.pi * k / 12, geschirr=True)) for k in range(12)]; self.m_kutscher = R.mesh(LF.mann(None, gepaeck=False, gewehr=False, sitz=True))
        self.m_vogel = [R.mesh(LB.vogel(0.0, a)) for a in (True, False)]; d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.93, 0.93, 0.92), 0.0, 8, 6); self.m_rauch = R.dampf(0.93) if _d.LOOK else R.mesh(d_); self.rauch = self.rauch[:16]
        b_ = Geo(); b_.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.55), 4.0, 8, 6); self.m_blitz = R.mesh(b_)
        self.m_decke = R.mesh(heimat.wolken(8, 150, 0.55, 1.9)); fl = Geo(); fl.sphere((0, 0, 0), 1.0, (1.0, 0.80, 0.55), 3.0, 10, 6); self.m_schein = R.mesh(fl)
        self.kol = np.array(((250.0, -9.0 + 2.5), (-118.0, -7.0 + 2.5), (-118.0, -4.6 + 2.5), (250.0, -6.6 + 2.5)))                                # Kolonne auf der Strasse (Ersatz rueckt durchs Dorf)

    def _abteil(self):
        """Erinnerung (Lupe): das helle Abteil aus abteil.py, Wenzl auf der Bank, neben ihm der Kamerad – der dann fehlt. Mitreisende mit geschlossenem Muetzendeckel;
        am Fenster gegenueber schreibt der Mann aus der 1. Kompanie (UNBENANNT, Aussehen = abteil.schreiber) in sein Heft – nur Hintergrund (SCHREIBER = False nimmt ihn heraus)."""
        f = MS.landser(None, False, False, True, art=12, bart="schnauz", sit=True, seat=0.46, lean=0.06, turn=0.75, nod=0.05, h=1.78, reach=(None, (0.36, -0.02, 0.86))); h = np.asarray(f.hands[1], float); f.sphere(tuple(h + (0.0, 0.0, 0.07)), 0.045, (0.78, 0.18, 0.12), 0.0, 8, 6)       # haelt Wenzl einen Apfel hin
        g = Geo(); I.put(g, f, -0.86, -0.50, 0.0, 0.0); self.m_kam = self.R.mesh(g); f = Geo()
        if not self.SCHREIBER: I.put(f, MS.landser(None, False, False, True, art=5, sit=True, seat=0.46, lean=-0.12, nod=0.42, turn=-0.5, arms=((0.12, 0.5), (0.12, 0.5))), 0.86, 0.72, 0.0, math.pi)
        I.put(f, MS.landser(None, False, False, True, art=2, bart="schnauz", sit=True, seat=0.46, lean=0.10, turn=0.9, arms=((0.5, 1.2), (0.35, 0.9))), -0.86, 0.75, 0.0, 0.0)
        I.put(f, MS.landser(None, False, False, True, art=7, sit=True, seat=0.46, lean=0.05, turn=0.5, nod=0.15, arms=((0.15, 0.6), (0.15, 0.6))), 0.86, -0.35, 0.0, math.pi); self.m_leute = self.R.mesh(f)
    SCHREIBER = True
    def abteil_bild(self, t, fort, kam=True):
        """fort = 0..1: der Kamerad verblasst, sein Platz bleibt leer; Wenzl sieht erst zu ihm, dann auf den leeren Platz und senkt den Kopf."""
        R = self.R; A = self.A; OFF = AB.OFF; env, lights = R.env, R.lights
        R.env = dict(sunDir=(-0.25, -0.75, 0.6), sunCol=(1.15, 1.0, 0.82), skyCol=(0.62, 0.62, 0.66), gndCol=(0.36, 0.30, 0.24), fogCol=(0.86, 0.82, 0.74), zenith=(0.78, 0.80, 0.84), stars=0.0); R.lights = [((0.0, 1.0 + OFF, 1.6), 3.2, (1.0, 0.88, 0.66))]
        u = sm(487.0, 492.0, t); R.begin(Cam((-0.55, -0.15 + OFF, 1.05), 3.7 - 0.4 * u, -50.0 + 2.0 * u, 10.0, 34.0), fog=0.0); O = I.tr(0.0, OFF, 0.0)
        R.draw(A.m_himmel, O, lit=0.0, tint=(0.80, 0.84, 0.90, 1.0)); x = -((t * 3.5) % 60.0); R.draw(A.m_land, I.tr(x, OFF, 0), lit=0.0); R.draw(A.m_land, I.tr(x + 60.0, OFF, 0), lit=0.0); R.draw(A.m, O); R.draw(self.m_leute, O)
        if self.SCHREIBER: self._mesh("asch", AB.schreiber(t), I.place(0.86, 0.72 + OFF, 0.0, math.pi)); m, M = self.tmp["asch"]; R.draw(m, M)
        w = MS.wenzl_fig(None, False, True, sorge=0.8 * sm(0.5, 1.0, fort), sit=True, seat=0.46, lean=0.04 + 0.10 * fort, turn=-0.70, nod=0.02 + 0.20 * sm(0.5, 1.0, fort), arms=((0.35, 1.0), (0.35, 1.0))); g = Geo(); I.put(g, w, -0.86, 0.14, 0.0, 0.0); self._mesh("aw", g, O); m, M = self.tmp["aw"]; R.draw(m, M)
        if kam: R.draw(self.m_kam, O)                                                       # das Verblassen mischt die Szene aus zwei Bildern (mit / ohne Kamerad)
        self._env = (env, lights)
    def zurueck(self): self.R.env, self.R.lights = self._env

    # ------------------------------------------------------------------------------------------------ je Bild
    def _mesh(self, name, geo, M):
        R = self.R; alt = self.tmp.get(name)
        if alt is not None:
            sv = R._svao.pop(id(alt[0][0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0][0]), None); alt[0][0].release()
            if vbo is not None: vbo.release()
        self.tmp[name] = (R.mesh(geo), M)
    def auf_weg(self, P, s):
        n = len(P); L = np.hypot(*(np.roll(P, -1, 0) - P).T); s = s % L.sum(); k = 0
        while s > L[k]: s -= L[k]; k += 1
        a, b = P[k], P[(k + 1) % n]; e = (b - a) / L[k]; return a[0] + e[0] * s, a[1] + e[1] * s, math.atan2(e[1], e[0])
    def licht(self, dunkel=0.0):
        """Bedeckter Spaetherbsthimmel (Farbverlauf des Films: Oktober/November grau-gruen, wenig Licht). dunkel 0..1 = gegen Abend."""
        k = 1.0 - 0.45 * dunkel; self.R.env = dict(sunDir=(-0.45, -0.62, 0.64), sunCol=(0.74 * k, 0.74 * k, 0.76 * k), skyCol=(0.60 * k, 0.63 * k, 0.68 * k), gndCol=(0.30 * k, 0.30 * k, 0.29 * k), fogCol=(0.66 * k, 0.69 * k, 0.72 * k), zenith=(0.52 * k, 0.56 * k, 0.62 * k), stars=0.0); self.R.lights = []
    def schatten(self, center, radius=260.0):
        key = (tuple(np.round(center, 0)), radius)
        if self._sch != key: self.R.sonne([self.m_welt], center=center, radius=radius, soft=1.8 if _d.LOOK else 2.4, staerke=0.72 if _d.LOOK else 0.6); self._sch = key

    def stand_feld(self, t):
        """-> Groesse der Maenner und der Kreuze auf dem Acker (0..1)."""
        da = 1.0 - np.clip((t - self.weg_t) / 0.8, 0.0, 1.0); kz = np.clip((t - self.kreuz_t) / 0.6, 0.0, 1.0); return da * da * (3 - 2 * da), kz * kz * (3 - 2 * kz)
    def stand_seiten(self, t):
        """Kreislauf: je Schuss fehlt drueben ein Mann, ein Kreuz waechst. -> {Seite: (Hoehe der Maenner, Zahl/Groesse Kreuze)}"""
        out = {}
        for name in ("d", "b"):
            S = self.S[name]; gm = np.full(len(S["P"]), -self.TIEF); kz = np.zeros(len(S["G"])); kz[:S["n0"]] = 1.0
            for (t0, wer, i_s, i_g, i_o) in self.schuss:
                if wer != name: gm[i_o] = -self.TIEF - 1.95 * sm(t0 + 0.12, t0 + 0.75, t); kz[i_g] = sm(t0 + 0.5, t0 + 1.2, t)
            out[name] = (gm, kz)
        return out
    def wenzl_bild(self, t):
        """Wenzl im ersten Glied: je Bild neu (Miene, Kopf). Erst gerade, dann wendet er den Kopf zum leeren Platz links neben sich und senkt ihn."""
        sorge = sm(483.6, 485.6, t); dreh = sm(487.4, 488.9, t) * (1 - 0.55 * sm(490.6, 492.0, t)); senk = sm(489.6, 491.4, t)
        f = MS.wenzl_fig("fuss", sorge=0.9 * sorge, blick=0.6 * dreh, turn=0.62 * dreh, nod=0.03 + 0.10 * dreh + 0.22 * senk, lean=0.015 * math.sin(t * 0.9)); self._mesh("wz", f, I.place(self.wenzl[0], self.wenzl[1], 0.0, math.pi / 2)); return self.tmp["wz"]
    def fernfeuer(self, t, cam, az0, k=1.0):
        """Ferne Front: lautloses, weiches Flackern tief am Horizont unter der Wolkendecke (unregelmaessig, klein, weit weg) – viele duenne Schichten, keine Kugel."""
        R = self.R; e = cam.eye
        for j in range(5):
            f = max(0.0, math.sin(t * (1.3 + 0.37 * j) + 2.1 * j)) ** 6 * (0.5 + 0.5 * math.sin(t * 0.23 + j)) + 0.6 * max(0.0, math.sin(t * (2.9 + 0.5 * j) + j * j)) ** 14
            if f < 0.02: continue
            a = math.radians(az0 + (-34.0, -15.0, 3.0, 19.0, 37.0)[j] + 4.0 * math.sin(0.11 * t + j)); d = 2300.0 + 260.0 * j; p = (e[0] + d * math.sin(a), e[1] + d * math.cos(a), 14.0)
            for i in range(7): R.draw(self.m_schein, I.tr(*p) @ I.sc(90.0 + 55.0 * i, 90.0 + 55.0 * i, 16.0 + 9.0 * i), alpha=0.030 * f * k * (1 - i / 8.0), lit=0.0, depth_write=False)
    def bild(self, cam, t, fog=0.0011, wenzl=0.0, nebel=0.0, nah=False, feuer=None, dunkel=0.0):
        """wenzl = 0..1: Wenzl leuchtet bernsteinfarben (nur in der Totale); nah=True: Wenzl je Bild neu (Miene), Atemwolken; nebel = 0..1: einige deutsche Kreuze leuchten (die aus dem Nebel);
        feuer = Azimut des fernen Flackerns (None = keins)."""
        R = self.R; self.licht(dunkel); R.shadow(None); R.begin(cam, fog=fog); e = cam.eye
        R.draw(self.m_decke, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.95, lit=0.0, depth_write=False)
        if feuer is not None: self.fernfeuer(t, cam, feuer)
        R.draw(self.m_boden); R.draw(self.m_welt); R.draw(self.m_baum); n = self.n
        if getattr(self, "m_platz", None) is not None: R.draw(self.m_platz)
        if getattr(self, "m_fein", None) is not None: R.draw(self.m_fein)
        da, kz = self.stand_feld(t); T = self.tint.copy(); gr = self.gr * da; fern = ~self.nah; gr_f = gr.copy(); gr_f[self.nah] = 0.0; gr_f[self.i_wenzl] = 0.0
        Pw = self.P + 0.010 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1); R.draw(R.instances(self.m_mann, np.concatenate([Pw, np.zeros((n, 1)), gr_f[:, None], T], 1)))
        for v in range(5): s_ = self.nah & (self.nah_v == v); R.draw(R.instances(self.m_nah[v], np.concatenate([Pw[s_], np.zeros((int(s_.sum()), 1)), (gr[s_] * (0.97 + 0.04 * self.gr[s_]))[:, None], np.ones((int(s_.sum()), 3))], 1)))
        if nah:
            m_, M_ = self.wenzl_bild(t); R.draw(m_, M_)
            for j in range(3):                                                                                                          # Atem in der Kaelte (Wenzl und zwei Nachbarn)
                u = (t * 0.33 + 0.37 * j) % 1.0; q = self.wenzl if j == 0 else (self.wenzl[0] + (1.05, -2.1)[j - 1], self.wenzl[1] - 0.0, 0.0)
                if u < 0.45:
                    for i in range(3): R.draw(self.m_rauch, I.place(q[0] + 0.02 * i, q[1] + 0.17 + (0.30 + 0.08 * i) * u, 1.455 + (0.06 + 0.03 * i) * u, 0.0, 0.022 + (0.07 + 0.02 * i) * u), alpha=0.11 * (1 - u / 0.45), depth_write=False)
        else: R.draw(self.m_wz, I.place(self.wenzl[0], self.wenzl[1], 0.0, 0.0), tint=(1.0, 0.72, 0.28, 0.55 * wenzl))
        R.draw(R.instances(self.m_kreuz, np.concatenate([self.P, np.zeros((n, 1)), kz[:, None], np.ones((n, 3))], 1))); R.draw(R.instances(self.m_rest, np.concatenate([self.P + (0.0, 0.1), np.zeros((n, 1)), ((1 - da) * (1 - kz))[:, None], np.ones((n, 3))], 1)))
        if t < 494.0: m_, M_ = self.schreiber(t); R.draw(m_, M_)
        ng = min(len(self.grab), self.n_grab0 + max(0.0, (t - 463.6) / 1.6)); G = np.array(self.grab, np.float32); G[:, 3] = np.clip(ng - np.arange(len(G)), 0, 1); R.draw(R.instances(self.m_grab, G))             # das Graeberfeld waechst
        for name, (gm, kz2) in self.stand_seiten(t).items():
            S = self.S[name]; P = S["P"]; A = np.concatenate([P, gm[:, None], S["gr"][:, None], S["tint"]], 1); fe = S["fein"]; Af = A[fe].copy(); A[fe, 3] = 0.0; R.draw(R.instances(S["m"], A)); Af[:, 4:] = 1.0; R.draw(R.instances(S["mf"], Af)); Tk = np.ones((len(kz2), 3))
            if name == "d" and nebel > 0: Tk[self.nebel_i] = 1 + (np.array((3.2, 2.2, 0.7)) - 1) * nebel
            R.draw(R.instances(S["m_kreuz"], np.concatenate([S["G"] + (S["sg"] * 0.95, 0.0), np.zeros((len(kz2), 1)), kz2[:, None], Tk], 1)))
        if cam.dist < 160.0: R.line(self.l_draht, (0.22, 0.21, 0.22), 1.5, 0.85 * (1.0 - float(np.clip((cam.dist - 60.0) / 100.0, 0.0, 1.0))), depth=True)
        for (t0, wer, i_s, i_g, i_o) in self.schuss:                                                                                    # Muendungsfeuer
            u = (t - t0) / 0.16
            if 0.0 <= u < 1.0: S = self.S[wer]; p = S["P"][i_s]; R.draw(self.m_blitz, I.place(p[0] - S["sg"] * 1.25, p[1] - S["sg"] * 0.1, 0.70, 0.0, 0.20 * (1 - 0.5 * u)), alpha=0.95 * (1 - u), lit=0.0, depth_write=False)
        for j, Pw_ in enumerate(self.tr_weg):                                                                                           # Krankentraeger: hin leer, zurueck mit dem Verwundeten
            for q in range(2):
                L = float(np.hypot(*(np.roll(Pw_, -1, 0) - Pw_).T).sum()); s = (1.15 * t + j * 31.0 + q * L / 2) % L; x, y, w = self.auf_weg(Pw_, s); voll = s < L * 0.5
                R.draw(self.m_trage[int(voll)][int((s / 1.5 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, w))
        for k in range(22):                                                                                                             # Ersatz marschiert in Doppelreihe durchs Dorf nach Westen
            for sd in (0, 1): s = 1.25 * t + k * 1.6; x = 250.0 - (s % 368.0); y = 4.0 * math.sin(x * 0.006) - 1.2 + sd * 1.3; R.draw(self.m_ge[int((s / 1.5 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, math.pi))
        for (x0, v, ph, yy, w) in ((-260.0, 1.3, 0.0, 2.6, 0.0), (300.0, -1.25, 40.0, -3.2, math.pi), (-420.0, 1.2, 150.0, 2.4, 0.0)):                # Fuhrwerke auf der Strasse
            s = ph + abs(v) * t; x = x0 + (s % 520.0) * (1 if v > 0 else -1); y = 4.0 * math.sin(x * 0.006) + yy + (2.2 if v > 0 else -2.2); c = math.cos(w); R.draw(self.m_wagen, I.place(x, y, 0.0, w)); R.draw(self.m_kutscher, I.place(x + 1.2 * c, y, 1.48, w)); kk = int((s / 2.2 % 1.0) * 12) % 12
            for sd in (-0.45, 0.45): R.draw(self.m_ross[(kk + (3 if sd > 0 else 0)) % 12], I.place(x + 3.25 * c, y + sd, 0.0, w))
        for j in range(26):                                                                                                             # Kraehen ueber dem Feld und ueber dem Niemandsland
            cx, cy = ((FELD[0] - 60, FELD[1] + 40) if j % 2 else (SEITEN[0], SEITEN[1])) if j % 3 else (20.0, 10.0); a = t * 0.38 + j * 0.9; rr = 40.0 + 14.0 * math.sin(t * 0.17 + j * 1.9) + 8.0 * math.sin(j * 5.1)
            R.draw(self.m_vogel[int((t * 4.0 + j * 0.37) % 1.0 > 0.5)], I.place(cx + rr * math.cos(a) * 1.4, cy + rr * math.sin(a), 22.0 + 6.0 * math.sin(t * 0.3 + j) + 3.0 * math.sin(j * 3.7), a + math.pi / 2, 0.9))
        for i, p in enumerate(self.rauch):                                                                                              # Rauch aus den Truemmern, vom Westwind verweht
            for j in range(7): u = ((t * 0.055 + j / 7.0 + i * 0.37) % 1.0); w_ = 1.2 * math.sin(t * 0.5 + j * 2.1 + i); R.draw(self.m_rauch, I.place(p[0] + 26.0 * u * u + w_ * u, p[1] + 7.0 * u * u, p[2] + 16.0 * u, 0.0, 1.2 + 5.0 * u), alpha=0.34 * min(1.0, u * 8) * (1 - u) ** 1.3, lit=0.9, depth_write=False)
