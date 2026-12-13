"""Geluveld (Gheluvelt) nach dem Kampf, Ende Oktober / November 1914 – Modell fuer j_rache.py (Vogelperspektive mit Lupen). x = Ost, y = Nord.
Drei Schauplaetze in EINER Landschaft: das zerschossene Dorf an der Strasse Menin–Ypern (Ursprung = Dorfmitte), das angetretene Regiment auf dem Acker suedoestlich
davon (FELD), und westlich des Dorfs die beiden Linien einander gegenueber (SEITEN: Deutsche im Osten, Briten im Westen), je mit Graebern dahinter.
BELEGT (Sprecher): Dorf am 31.10.1914 genommen, Oberst List gefallen; von 3 000 Mann nach vier Tagen 725; Ende November jeder Vierte tot.
ANNAHMEN / SINNBILDER: Dorfgrundriss, Kirche, Schloss und Muehle nur als Ruinen-Sinnbild (kein Ortsplan); der Appell des Regiments auf dem Acker (zeigt die Zahl);
die Bahre mit dem zugedeckten Oberst, die Maenner ohne Muetze und der Feldgeistliche; Krankentraeger, Verbandplatz, Fuhrwerke, Kraehen; Brustwehren aus Sandsaecken,
Graeberreihen dicht hinter beiden Linien (zeigt: beide Seiten haben ihre Toten); der Brite am Grab; Abstand der Linien 60 m; Appellplatz mit Feldkueche, Wagen, Zelten, Verwundeten und dem Schreiber, der Namen streicht;
was von den Fehlenden am Platz liegen bleibt (Rucksack, Muetze, Gewehr) ist ein Sinnbild.
Regeln: Wer geht, bewegt die Beine (Gangphase haengt am Weg); alles ist eine reine Funktion der Zeit; Gewalt zurueckhaltend (wer faellt, verschwindet – ein Kreuz entsteht)."""
import math
import numpy as np
from drei import Geo, Cam
import innen as I
import lechfeld as LF, leben as LB, schwandorf as SW, front, heimat, abteil as AB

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

def brite(art=3, muetze=True, **kw):
    """Britischer Infanterist 1914 (neue Figur aus innen.figur + lechfeld.gesicht): Khaki-Rock und -Hose, helles Webkoppel, steife Schirmmuetze."""
    kw.setdefault("h", 1.74); kw.setdefault("coat", tuple(KHAKI)); kw.setdefault("legs", tuple(KHAKI * 0.93)); kw.setdefault("shoes", (0.12, 0.09, 0.07)); kw.setdefault("style", "kurz"); kw.setdefault("skirt", 0)
    g = I.figur(**kw); LF.gesicht(g, art, None, haar=kw.get("hair", (0.25, 0.20, 0.14))); sc = g.s; hr = g.hr; d = Geo()
    d.revolve([(0.205 * sc, 0.235 * sc), (0.212 * sc, 0.24 * sc), (0.212 * sc, 0.285 * sc), (0.205 * sc, 0.29 * sc)], 20, (0.66, 0.62, 0.45)); I.add(g, d, g.T @ I.sc(0.70, 1, 1))
    if muetze: m = Geo(); m.revolve([(hr * 1.0, hr * 0.40), (hr * 1.0, hr * 0.60), (hr * 1.22, hr * 0.80), (hr * 1.15, hr * 0.95), (0.004, hr * 1.0)], 20, tuple(KHAKI * 0.92)); m.box((hr * 0.7, -hr * 0.6, hr * 0.36), (hr * 1.45, hr * 0.6, hr * 0.41), (0.30, 0.22, 0.14)); I.add(g, m, g.Hd)
    return g

class Rache:
    NP = 16
    def __init__(self, R):
        self.R = R; self.r = np.random.default_rng(3110); self.tmp = {}; self._sch = None
        self._welt(); self._feld(); self._seiten(); self._leben(); self.A = AB.Abteil(R); self._abteil()

    # ------------------------------------------------------------------------------------------------ Boden: EINE Flaeche, weiche Uebergaenge
    def farbe(self, XX, YY):
        """Herbstliches Flandern: Gewanne (Wiese, Stoppel, Acker, Rueben) als stetige Funktion – Nachbarfelder laufen ueber einige Meter ineinander; Schlamm um Dorf und Linien."""
        PAL = np.array(((0.36, 0.46, 0.22), (0.70, 0.62, 0.34), (0.31, 0.24, 0.18), (0.47, 0.52, 0.27), (0.62, 0.56, 0.34), (0.29, 0.40, 0.21), (0.37, 0.28, 0.20), (0.42, 0.48, 0.24)))
        wx = XX + 22.0 * np.sin(YY * 0.011); wy = YY + 18.0 * np.sin(XX * 0.009 + 1.0); u = (wx * 0.94 + wy * 0.34) / 78.0; v = (-wx * 0.34 + wy * 0.94) / 46.0
        iu = np.floor(u - 0.5); fu = sma(0.44, 0.56, u - 0.5 - iu)[..., None]; iv = np.floor(v - 0.5); fv = sma(0.41, 0.59, v - 0.5 - iv)[..., None]
        def pc(a, b): return PAL[np.clip((LF._hash(a, b, 3) * 8).astype(int), 0, 7)] * (0.90 + 0.20 * LF._hash(a, b, 9))[..., None]
        C = (pc(iu, iv) * (1 - fu) + pc(iu + 1, iv) * fu) * (1 - fv) + (pc(iu, iv + 1) * (1 - fu) + pc(iu + 1, iv + 1) * fu) * fv
        m = np.exp(-((XX / 150.0) ** 2 + (YY / 70.0) ** 2)); m = np.maximum(m, np.exp(-(((XX - SEITEN[0]) / 60.0) ** 2 + ((YY - 80.0) / 95.0) ** 2)))
        m = np.clip(m * 1.2, 0, 1)[..., None] * 0.72; C = C * (1 - m) + (LEHM * 1.25)[None, None] * m
        m = (0.85 * np.clip(1.25 * np.exp(-(((XX - FELD[0]) / 80.0) ** 2 + ((YY - FELD[1] + 5) / 60.0) ** 2)), 0, 1))[..., None]; C = C * (1 - m) + np.array((0.37, 0.39, 0.22))[None, None] * m      # Appellplatz: zertretene Wiese
        s = (1 - sma(2.6, 6.0, np.abs(YY - 4.0 * np.sin(XX * 0.006))))[..., None] * 0.9; C = C * (1 - s) + np.array((0.41, 0.37, 0.31))[None, None] * s
        kr = np.zeros_like(XX)
        for (x, y, rad) in self.krater: kr += np.exp(-((XX - x) ** 2 + (YY - y) ** 2) / (rad * rad * 1.6))
        C = C * (1 - 0.30 * np.clip(kr, 0, 1))[..., None]
        return C * (0.95 + 0.07 * LF._hash(np.floor(XX / 5.0), np.floor(YY / 5.0), 5) + 0.04 * np.sin(XX * 0.21) * np.sin(YY * 0.17))[..., None]

    def _welt(self):
        R = self.R; r = self.r; g = Geo(); self.rauch = []; baeume = []
        K = [(r.normal(0, 95), r.normal(0, 40), r.uniform(2.0, 4.5)) for k in range(70)] + [(r.uniform(XB + 8, XD - 8), r.uniform(-10, 170), r.uniform(1.6, 3.4)) for k in range(26)] + [(r.uniform(-480, 480), r.uniform(-420, 420), r.uniform(2.0, 4.0)) for k in range(48)]
        self.krater = [k for k in K if math.hypot(k[0] - FELD[0], k[1] - FELD[1]) > 85 and not (abs(k[0] - XD) < 8 or abs(k[0] - XB) < 8 or XD + 2 < k[0] < XD + 34 or XB - 34 < k[0] < XB - 2)]
        st = 5.0; xs = np.arange(-640.0, 640.0 + st, st); XX, YY = np.meshgrid(xs, xs); bo = Geo(); LF._netz(bo, XX, YY, self.farbe(XX, YY), 0.0)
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
        for k in range(7): I.put(g, LF.landser(None, rucksack=False, nah=False, muetze=False, nod=0.35, h=float(r.uniform(1.66, 1.82))), px - 3.0 + k * 1.0, py - 1.6 - 0.3 * (k % 2), 0.0, math.pi / 2 + 0.2 * (3 - k) / 3)
        for k in range(3): x, y = gx + 4 + 2.6 * k, gy - 9.5; f = LF.mann(None, gepaeck=False, gewehr=False, muetze=k != 1); I.limb(f, (0.25, -0.24, 0.0), (0.12, -0.24, 1.25), 0.025, 0.025, (0.36, 0.27, 0.17), 5); f.box((0.20, -0.33, 0.0), (0.30, -0.15, 0.28), (0.25, 0.25, 0.26)); I.put(g, f, x, y, 0.0, 1.2 + k); huegel(g, x + 1.0, y + 0.9, 0.5, LEHM * 0.85)
        # der tote Oberst (zugedeckt auf der Bahre), Maenner ohne Muetze, ein Offizier gruesst
        lx, ly = LIST; g.box((lx - 1.15, ly - 0.36, 0.16), (lx + 1.15, ly + 0.36, 0.22), (0.50, 0.46, 0.36))
        for sd in (-1, 1): I.limb(g, (lx - 1.4, ly + sd * 0.36, 0.20), (lx + 1.4, ly + sd * 0.36, 0.20), 0.03, 0.03, (0.36, 0.27, 0.17), 5); g.box((lx - 1.1, ly + sd * 0.36 - 0.03, 0.0), (lx - 1.0, ly + sd * 0.36 + 0.03, 0.18), (0.36, 0.27, 0.17)); g.box((lx + 1.0, ly + sd * 0.36 - 0.03, 0.0), (lx + 1.1, ly + sd * 0.36 + 0.03, 0.18), (0.36, 0.27, 0.17))
        DK = (0.62, 0.62, 0.56); g.box((lx - 1.05, ly - 0.44, 0.225), (lx + 1.05, ly + 0.44, 0.26), DK); g.box((lx - 1.05, ly - 0.47, 0.06), (lx + 1.05, ly - 0.44, 0.26), DK); g.box((lx - 1.05, ly + 0.44, 0.06), (lx + 1.05, ly + 0.47, 0.26), DK)                    # die Decke haengt ueber die Holme
        for sd in (-1, 1): g.box((lx + 0.92, ly + sd * 0.10 - 0.06, 0.26), (lx + 1.04, ly + sd * 0.10 + 0.06, 0.52), (0.10, 0.09, 0.08))                                                                 # die Stiefel sehen hervor
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, DK, 0.0, 14, 7); I.add(g, d_, I.tr(lx, ly, 0.36) @ I.sc(1.02, 0.34, 0.17)); d_ = Geo(); d_.sphere((0, 0, 0), 1.0, DK, 0.0, 10, 6); I.add(g, d_, I.tr(lx - 0.80, ly, 0.42) @ I.sc(0.20, 0.19, 0.15))
        I.limb(g, (lx - 0.45, ly + 0.05, 0.545), (lx + 0.55, ly - 0.03, 0.535), 0.018, 0.012, (0.70, 0.70, 0.72), 5); g.box((lx - 0.52, ly - 0.02, 0.52), (lx - 0.44, ly + 0.12, 0.57), (0.74, 0.58, 0.24))                 # sein Degen auf der Decke
        for k, (dx, dy, w) in enumerate(((-0.6, 1.5, -1.45), (0.5, 1.6, -1.6), (1.5, 1.4, -1.9), (-1.6, 1.3, -1.2), (2.3, 0.3, 3.0), (-2.4, 0.2, 0.1))):
            I.put(g, muetze_hand(LF.landser(None, rucksack=k % 2 == 0, nah=True, art=50 + k, bart="schnauz" if k == 1 else None, muetze=False, nod=0.40, h=1.68 + 0.03 * k, hair=((0.70, 0.56, 0.30), (0.40, 0.27, 0.14), (0.10, 0.09, 0.08))[k % 3], reach=HAND), (0.47, 0.46, 0.36), (0.12, 0.11, 0.10)), lx + dx, ly + dy, 0.0, w)
        I.put(g, LF.landser(None, rucksack=False, nah=True, art=58, bart="schnauz", h=1.80, reach=(None, (0.12, -0.16, 1.66))), lx - 2.3, ly - 1.0, 0.0, 0.42)                                                      # gruesst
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
                    for ro in range(25): P.append((FELD[0] + (b - 1) * 33.0 + (ro - 12) * 1.05, FELD[1] - 30.0 + k * 17.5 + gl * 1.25))
        n = len(P); self.P = np.array(P) + r.uniform(-0.06, 0.06, (n, 2)); self.n = n; self.gr = r.uniform(0.93, 1.05, n); self.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 1)) + r.normal(0, 0.02, (n, 3)), 0.86, 1.14); self.sway = r.uniform(0, 6.28, n)
        self.i_wenzl = 1 * 1000 + 0 * 250 + 0 * 25 + 12; p = self.P[self.i_wenzl]; self.wenzl = (float(p[0]), float(p[1]), 0.0); nb = self.i_wenzl - 1                                # Wenzl: vorderes Glied der 5. Kompanie; der Mann rechts neben ihm fehlt
        bleibt = np.zeros(n, bool); kand = np.delete(np.arange(n), [self.i_wenzl, nb]); bleibt[r.choice(kand, 724, replace=False)] = True; bleibt[self.i_wenzl] = True; self.bleibt = bleibt
        self.weg_t = np.where(bleibt, 1e9, 474.95 + 1.3 * r.random(n)); weg = np.where(~bleibt)[0]; weg = weg[weg != nb]; tot = np.concatenate([r.choice(weg, 749, replace=False), [nb]])                       # jeder Vierte: 750 Kreuze
        self.kreuz_t = np.full(n, 1e9); self.kreuz_t[tot] = 479.6 + 1.3 * r.random(750); self.weg_t[nb] = 475.6; self.kreuz_t[nb] = 480.0
        self.m_mann = R.mesh(heimat.gedreht(LF.mann(None), -math.pi / 2), instances=np.zeros((n, 7), np.float32)); self.m_kreuz = R.mesh(heimat.gedreht(kreuz(), 0.0), instances=np.zeros((n, 7), np.float32))
        rs = Geo(); rs.box((-0.24, -0.19, 0.0), (0.20, 0.19, 0.24), (0.70, 0.62, 0.42)); rs.revolve([(0.0, 0.0), (0.13, 0.0), (0.14, 0.06), (0.0, 0.07)], 10, (0.66, 0.66, 0.60), 0.0, (0.0, 0.0, 0.24)); I.limb(rs, (-0.55, 0.32, 0.05), (0.70, 0.26, 0.05), 0.04, 0.035, (0.30, 0.20, 0.12), 5)
        self.m_rest = R.mesh(rs, instances=np.zeros((n, 7), np.float32)); self._lager(g, r)                                           # was vom Fehlenden am Platz bleibt: Rucksack, Muetze, Gewehr
        fx, fy = FELD[0], FELD[1] - 36.0                                                                                               # vor der Front: Offizier mit der Liste, Schreiber, zwei Offiziere, ein Pferd
        f = LF.landser(None, rucksack=False, nah=True, art=61, bart="schnauz", h=1.80, nod=0.3, reach=((0.30, 0.10, 1.22), (0.30, -0.10, 1.22))); f.box((0.28, -0.13, 1.20), (0.32, 0.13, 1.42), (0.90, 0.88, 0.80)); I.put(g, f, fx, fy, 0.0, math.pi / 2)
        I.put(g, LF.landser(None, rucksack=False, nah=True, art=62, h=1.72), fx + 1.4, fy - 0.4, 0.0, math.pi / 2 + 0.3); I.put(g, LF.landser(None, rucksack=False, nah=True, art=63, h=1.76, bart="schnauz"), fx - 1.6, fy - 0.6, 0.0, math.pi / 2 - 0.3)
        I.put(g, LB.pferd((0.30, 0.20, 0.13), kopf_unten=True), fx + 9.0, fy - 3.0, 0.0, 2.6); I.put(g, LF.landser(None, rucksack=False, nah=False), fx + 10.6, fy - 3.6, 0.0, 2.9)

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
            x, y = fx - 62.0 + (k % 5) * 4.6, fy + 20.0 + (k // 5) * 5.4 + 0.4 * math.sin(k * 2.1); g.revolve([(1.55, 0.0), (0.0, 1.35)], 4, np.array((0.55, 0.50, 0.34)) * r.uniform(0.9, 1.08), 0.0, (x, y, 0.0))
        for k in range(7): x, y = fx - 66.0 + r.uniform(0, 26), fy + 13.0 + r.uniform(-1.5, 1.5); g.revolve([(0.0, 0.0), (1.1, 0.0), (0.9, 0.35), (0.0, 0.55)], 9, np.array((0.78, 0.67, 0.34)) * r.uniform(0.9, 1.05), 0.0, (x, y, 0.0))
        vx, vy = fx + 52.0, fy + 30.0; I.limb(g, (vx - 2.0, vy + 2.0, 0.0), (vx - 2.0, vy + 2.0, 3.6), 0.05, 0.04, (0.8, 0.8, 0.78), 5); g.box((vx - 1.95, vy + 1.98, 2.6), (vx - 0.65, vy + 2.02, 3.5), (0.94, 0.94, 0.92)); g.box((vx - 1.45, vy + 1.95, 2.75), (vx - 1.15, vy + 2.05, 3.35), (0.80, 0.12, 0.10)); g.box((vx - 1.6, vy + 1.95, 2.92), (vx - 1.0, vy + 2.05, 3.18), (0.80, 0.12, 0.10))
        for k in range(8):                                                                                                               # Leichtverwundete sitzen auf Kisten und warten
            x, y = vx + 1.3 * (k % 4), vy - 1.6 * (k // 4); g.box((x - 0.30, y - 0.25, 0.0), (x + 0.22, y + 0.25, 0.44), (0.42, 0.33, 0.21)); I.put(g, LF.mann(None, gepaeck=False, gewehr=False, sitz=True, muetze=k % 3 != 0), x, y, 0.0, -math.pi / 2 + 0.3 * math.sin(k * 1.9))
        tx, ty = fx - 9.0, fy - 39.0; self.tisch = (tx, ty); g.box((tx - 0.45, ty - 0.75, 0.74), (tx + 0.45, ty + 0.75, 0.78), (0.46, 0.35, 0.22))                                    # Tisch des Schreibers, Listen, Kiste als Sitz
        for (dx, dy) in ((-0.38, -0.68), (0.38, -0.68), (-0.38, 0.68), (0.38, 0.68)): g.box((tx + dx - 0.035, ty + dy - 0.035, 0.0), (tx + dx + 0.035, ty + dy + 0.035, 0.74), (0.40, 0.30, 0.19))
        g.box((tx - 0.22, ty - 0.30, 0.78), (tx + 0.20, ty + 0.06, 0.787), (0.93, 0.91, 0.84)); g.box((tx - 0.20, ty + 0.22, 0.78), (tx + 0.20, ty + 0.52, 0.80), (0.88, 0.85, 0.76)); g.box((tx - 0.95, ty - 0.24, 0.0), (tx - 0.50, ty + 0.24, 0.46), (0.42, 0.33, 0.21))
        for k in range(6): g.box((tx - 0.17, ty - 0.27 + 0.05 * k, 0.787), (tx + 0.15, ty - 0.255 + 0.05 * k, 0.790), (0.25, 0.23, 0.22))
    def schreiber(self, t):
        """Der Schreiber streicht Namen aus der Liste: die rechte Hand faehrt eine Zeile entlang, hebt ab, setzt bei der naechsten an. Stift aus der tatsaechlichen Hand."""
        tx, ty = self.tisch; z = (t * 0.8) % 1.0; zl = int(t * 0.8) % 6; zug = sma(0.15, 0.60, z); ab = sma(0.62, 0.75, z) * (1 - sma(0.88, 1.0, z))
        f = LF.landser(None, False, False, True, art=64, bart="schnauz", sit=True, seat=0.46, lean=0.16, nod=0.42, h=1.72, reach=((0.46, 0.34, 0.83), (0.40 + 0.10 * zug, -0.22 + 0.045 * zl, 0.86 + 0.05 * ab)))
        h = np.asarray(f.hands[1], float); I.limb(f, tuple(h + (0.0, 0.0, 0.05)), (h[0] + 0.03, h[1] + 0.01, h[2] - 0.065), 0.007, 0.005, (0.80, 0.62, 0.20), 5)
        g = Geo(); I.put(g, f, tx - 0.72, ty, 0.0, 0.0); self._mesh("schr", g, np.eye(4)); return self.tmp["schr"]

    # ------------------------------------------------------------------------------------------------ die beiden Seiten
    def _seiten(self):
        R = self.R; r = self.r; g = self.g; self.S = {}
        for name, x0, sg, col in (("d", XD, 1.0, None), ("b", XB, -1.0, KHAKI)):                                                             # sg = Richtung nach hinten (weg vom Gegner)
            for y in np.arange(8.0, 152.0, 0.62):                                                                                         # Brustwehr aus Sandsaecken (zwei Lagen), leicht geschwungen
                xx = x0 + 1.6 * math.sin(y * 0.11 + (0.0 if sg > 0 else 1.0))
                for lage in range(2): b = Geo(); b.sphere((0, 0, 0), 1.0, np.array((0.50, 0.44, 0.31)) * r.uniform(0.8, 1.1), 0.0, 6, 4); I.add(g, b, I.tr(xx - sg * 0.0 + r.uniform(-0.06, 0.06), y + 0.31 * lage, 0.22 + 0.36 * lage) @ I.sc(0.50, 0.36, 0.22))
            ys = np.arange(10.0, 150.0, 1.7); n = len(ys); P = np.stack([x0 + 1.6 * np.sin(ys * 0.11 + (0.0 if sg > 0 else 1.0)) + sg * 0.95 + r.uniform(-0.1, 0.1, n), ys + r.uniform(-0.25, 0.25, n)], 1)
            f = LF.mann(None, gewehr=False) if col is None else LF.mann(None, col=KHAKI, hut=tuple(KHAKI * 0.9), gewehr=False); I.limb(f, (0.18, -0.22, 1.36), (0.95, -0.10, 1.12), 0.022, 0.016, (0.26, 0.17, 0.10), 5)                # Gewehr auf der Brustwehr
            if col is not None: f.box((0.10, -0.10, 1.70), (0.22, 0.10, 1.72), tuple(KHAKI * 0.75))                                          # Muetzenschirm
            m = R.mesh(heimat.gedreht(f, math.pi if sg > 0 else 0.0), instances=np.zeros((n, 7), np.float32))
            gx0 = x0 + sg * 11.0; G = [(gx0 + sg * i * 3.0, 16.0 + j * 2.6) for i in range(6) for j in range(52)]; order = r.permutation(len(G)); G = [G[k] for k in order]; G[150:] = sorted(G[150:], key=lambda p: abs(p[1] - 104.0) + 0.3 * abs(p[0] - gx0))
            for (x, y) in G[:210]: huegel(g, x, y, math.pi / 2, LEHM * (1.0 if sg > 0 else 0.95))
            for k in range(36): x, y = x0 + sg * r.uniform(3, 8.5), r.uniform(8, 152); g.box((x - 0.4, y - 0.3, 0.0), (x + 0.4, y + 0.3, 0.4), np.array((0.40, 0.32, 0.20)) * r.uniform(0.8, 1.1))                  # Kisten, Gepaeck hinter der Linie
            for k in range(11): x, y = x0 + sg * r.uniform(4, 8.5), 12.0 + k * 12.5 + r.uniform(-3, 3); I.put(g, LF.mann(None, col=LF.FG if col is None else KHAKI, hut=None if col is None else tuple(KHAKI * 0.9), sitz=k % 2 == 0, gewehr=False), x, y, 0.0, r.uniform(0, 6.28))
            self.S[name] = dict(x0=x0, sg=sg, P=P, m=m, gr=r.uniform(0.94, 1.05, n), tint=np.clip(1.0 + r.normal(0, 0.05, (n, 3)), 0.86, 1.14), G=np.array(G), n0=150, m_kreuz=R.mesh(heimat.gedreht(kreuz(), math.pi / 2), instances=np.zeros((len(G), 7), np.float32)))
            for k in range(48):                                                                                                         # Pfaehle des Drahthindernisses vor der Brustwehr
                I.limb(g, (x0 - sg * (9.0 + 2.0 * (k % 2)), 9.0 + k * 3.0, 0.0), (x0 - sg * (9.0 + 2.0 * (k % 2)), 9.0 + k * 3.0, 1.15), 0.06, 0.05, (0.30, 0.24, 0.17), 4)
        # Trauernde: zwei Deutsche ohne Muetze an einem Grab; drueben ein Brite, die Muetze in den Haenden (Lupe)
        d = self.S["d"]; gp = d["G"][3]; I.put(g, LF.landser(None, rucksack=False, nah=True, art=71, muetze=False, nod=0.4, h=1.74), gp[0] + 0.3, gp[1] - 1.5, 0.0, 1.7); I.put(g, LF.landser("fuss", rucksack=True, nah=True, art=72, nod=0.3, h=1.70), gp[0] - 0.6, gp[1] - 1.7, 0.0, 1.4)
        b = self.S["b"]; k0 = int(np.argmin(np.hypot(b["G"][:b["n0"], 0] - (XB - 14.0), b["G"][:b["n0"], 1] - 100.0))); gp = b["G"][k0]; self.brit = (float(gp[0]) + 1.15, float(gp[1]) + 1.2, 0.0); self.brit_grab = (float(gp[0]), float(gp[1]))
        f = muetze_hand(brite(art=4, muetze=False, hair=(0.46, 0.30, 0.16), nod=0.36, h=1.76, reach=HAND), KHAKI * 0.92, (0.30, 0.22, 0.14)); I.put(g, f, self.brit[0], self.brit[1], 0.0, math.pi + 0.37)     # steht seitlich am Grab, die Muetze in den Haenden
        I.put(g, brite(art=6, h=1.70, nod=0.25, arms=((0.05, 0.2), (0.05, 0.2))), self.brit[0] + 1.0, self.brit[1] + 1.1, 0.0, math.pi + 0.6)
        ky = gp[1] + 0.95 - 0.075; g.box((gp[0] - 0.23, ky - 0.012, 0.40), (gp[0] + 0.23, ky, 0.70), (0.90, 0.88, 0.80))                          # Taefelchen am Kreuz: nur „R.I.P.“ und eine unleserliche Zeile (kein erfundener Name)
        heimat.schrift(g, "R.I.P.", 0.105, (gp[0], ky - 0.018, 0.555), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.10, 0.09, 0.08)); g.box((gp[0] - 0.16, ky - 0.018, 0.475), (gp[0] + 0.05, ky - 0.012, 0.495), (0.22, 0.20, 0.19)); g.box((gp[0] + 0.08, ky - 0.018, 0.475), (gp[0] + 0.17, ky - 0.012, 0.495), (0.22, 0.20, 0.19))
        # Schuesse des Kreislaufs: (Zeit, wer schiesst, Schuetze, Grab drueben, wer dort fehlt)
        self.schuss = []
        SCH = dict(d=[54, 62, 50, 58], b=[56, 48, 60, 52]); OPF = dict(b=[59, 51, 63, 55], d=[60, 52, 64, 56])                                # Schuetzen und Getroffene im nahen Teil der Linien (gross im Bild)
        for q, (t0, wer) in enumerate(((505.4, "d"), (507.5, "b"), (509.6, "d"), (510.5, "b"), (511.3, "d"), (512.0, "b"), (512.6, "d"), (513.1, "b"))):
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
        self.m_vogel = [R.mesh(LB.vogel(0.0, a)) for a in (True, False)]; d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.93, 0.93, 0.92), 0.0, 8, 6); self.m_rauch = R.mesh(d_); self.rauch = self.rauch[:16]
        b_ = Geo(); b_.sphere((0, 0, 0), 1.0, (1.0, 0.86, 0.55), 4.0, 8, 6); self.m_blitz = R.mesh(b_)
        self.kol = np.array(((250.0, -9.0 + 2.5), (-118.0, -7.0 + 2.5), (-118.0, -4.6 + 2.5), (250.0, -6.6 + 2.5)))                                # Kolonne auf der Strasse (Ersatz rueckt durchs Dorf)

    def _abteil(self):
        """Erinnerung (Lupe): das helle Abteil aus abteil.py, Wenzl auf der Bank, neben ihm der Kamerad – der dann fehlt."""
        f = LF.landser(None, False, False, True, art=12, bart="schnauz", sit=True, seat=0.46, lean=0.06, turn=0.75, nod=0.05, h=1.76, reach=(None, (0.36, -0.02, 0.86))); h = np.asarray(f.hands[1], float); f.sphere(tuple(h + (0.0, 0.0, 0.07)), 0.045, (0.78, 0.18, 0.12), 0.0, 8, 6)       # haelt Wenzl einen Apfel hin
        g = Geo(); I.put(g, f, -0.86, -0.50, 0.0, 0.0); self.m_kam = self.R.mesh(g)
    def abteil_bild(self, t, fort, kam=True):
        """fort = 0..1: der Kamerad verblasst, sein Platz bleibt leer; Wenzl sieht erst zu ihm, dann auf den leeren Platz und senkt den Kopf."""
        R = self.R; A = self.A; OFF = AB.OFF; env, lights = R.env, R.lights
        R.env = dict(sunDir=(-0.25, -0.75, 0.6), sunCol=(1.15, 1.0, 0.82), skyCol=(0.62, 0.62, 0.66), gndCol=(0.36, 0.30, 0.24), fogCol=(0.86, 0.82, 0.74), zenith=(0.78, 0.80, 0.84), stars=0.0); R.lights = [((0.0, 1.0 + OFF, 1.6), 3.2, (1.0, 0.88, 0.66))]
        u = sm(485.3, 490.3, t); R.begin(Cam((-0.55, -0.15 + OFF, 1.05), 3.7 - 0.4 * u, -50.0 + 2.0 * u, 10.0, 34.0), fog=0.0); O = I.tr(0.0, OFF, 0.0)
        R.draw(A.m_himmel, O, lit=0.0, tint=(0.80, 0.84, 0.90, 1.0)); x = -((t * 3.5) % 60.0); R.draw(A.m_land, I.tr(x, OFF, 0), lit=0.0); R.draw(A.m_land, I.tr(x + 60.0, OFF, 0), lit=0.0); R.draw(A.m, O); R.draw(A.m_leute, O)
        w = LF.landser(None, False, True, True, muetze=False, art=2, sit=True, seat=0.46, h=1.71, lean=0.04 + 0.10 * fort, turn=-0.70, nod=0.02 + 0.20 * sm(0.5, 1.0, fort), arms=((0.35, 1.0), (0.35, 1.0))); g = Geo(); I.put(g, w, -0.86, 0.14, 0.0, 0.0); self._mesh("aw", g, O); m, M = self.tmp["aw"]; R.draw(m, M)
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
    def licht(self):
        self.R.env = dict(sunDir=(-0.45, -0.62, 0.64), sunCol=(1.12, 1.04, 0.92), skyCol=(0.56, 0.59, 0.63), gndCol=(0.27, 0.25, 0.21), fogCol=(0.74, 0.76, 0.78), zenith=(0.60, 0.65, 0.72), stars=0.0); self.R.lights = []
    def schatten(self, center, radius=260.0):
        key = (tuple(np.round(center, 0)), radius)
        if self._sch != key: self.R.sonne([self.m_welt], center=center, radius=radius, soft=2.4, staerke=0.6); self._sch = key

    def stand_feld(self, t):
        """-> Groesse der Maenner und der Kreuze auf dem Acker (0..1)."""
        da = 1.0 - np.clip((t - self.weg_t) / 0.8, 0.0, 1.0); kz = np.clip((t - self.kreuz_t) / 0.6, 0.0, 1.0); return da * da * (3 - 2 * da), kz * kz * (3 - 2 * kz)
    def stand_seiten(self, t):
        """Kreislauf: je Schuss fehlt drueben ein Mann, ein Kreuz waechst. -> {Seite: (Groesse Maenner, Zahl/Groesse Kreuze)}"""
        out = {}
        for name in ("d", "b"):
            S = self.S[name]; gm = np.zeros(len(S["P"])); kz = np.zeros(len(S["G"])); kz[:S["n0"]] = 1.0
            for (t0, wer, i_s, i_g, i_o) in self.schuss:
                if wer != name: gm[i_o] = -1.95 * sm(t0 + 0.12, t0 + 0.75, t); kz[i_g] = sm(t0 + 0.5, t0 + 1.2, t)
            out[name] = (gm, kz)
        return out

    def bild(self, cam, t, fog=0.0011, wenzl=0.0, nebel=0.0):
        """wenzl = 0..1: Wenzl leuchtet bernsteinfarben; nebel = 0..1: einige deutsche Kreuze leuchten (die aus dem Nebel)."""
        R = self.R; self.licht(); R.shadow(None); R.begin(cam, fog=fog); R.draw(self.m_boden); R.draw(self.m_welt); R.draw(self.m_baum); n = self.n
        da, kz = self.stand_feld(t); T = self.tint.copy(); T[self.i_wenzl] = T[self.i_wenzl] * (1 + (np.array((2.3, 1.6, 0.5)) - 1) * wenzl)
        Pw = self.P + 0.010 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1); R.draw(R.instances(self.m_mann, np.concatenate([Pw, np.zeros((n, 1)), (self.gr * da)[:, None], T], 1)))
        R.draw(R.instances(self.m_kreuz, np.concatenate([self.P, np.zeros((n, 1)), kz[:, None], np.ones((n, 3))], 1))); R.draw(R.instances(self.m_rest, np.concatenate([self.P + (0.0, 0.1), np.zeros((n, 1)), ((1 - da) * (1 - kz))[:, None], np.ones((n, 3))], 1)))
        if t < 492.0: m_, M_ = self.schreiber(t); R.draw(m_, M_)
        ng = min(len(self.grab), self.n_grab0 + max(0.0, (t - 462.0) / 1.6)); G = np.array(self.grab, np.float32); G[:, 3] = np.clip(ng - np.arange(len(G)), 0, 1); R.draw(R.instances(self.m_grab, G))             # das Graeberfeld waechst
        for name, (gm, kz2) in self.stand_seiten(t).items():
            S = self.S[name]; P = S["P"]; R.draw(R.instances(S["m"], np.concatenate([P, gm[:, None], S["gr"][:, None], S["tint"]], 1))); Tk = np.ones((len(kz2), 3))
            if name == "d" and nebel > 0: Tk[5:S["n0"]:9] = 1 + (np.array((3.2, 2.2, 0.7)) - 1) * nebel
            R.draw(R.instances(S["m_kreuz"], np.concatenate([S["G"] + (0.0, 0.95), np.zeros((len(kz2), 1)), kz2[:, None], Tk], 1)))
        for (t0, wer, i_s, i_g, i_o) in self.schuss:                                                                                    # Muendungsfeuer
            u = (t - t0) / 0.16
            if 0.0 <= u < 1.0: S = self.S[wer]; p = S["P"][i_s]; R.draw(self.m_blitz, I.place(p[0] - S["sg"] * 1.25, p[1] - S["sg"] * 0.1, 1.12, 0.0, 0.50 * (1 - 0.5 * u)), alpha=0.95 * (1 - u), lit=0.0, depth_write=False)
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
