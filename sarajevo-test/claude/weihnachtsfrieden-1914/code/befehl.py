"""Lille, dritte Nacht, 1 Uhr frueh (Ende Oktober 1914): das Regiment steht auf dem grossen Platz neben der Boerse, ein Armeebefehl wird verlesen.
Modell fuer die Vogelperspektive mit Lupen (g_befehl.py). Die Stadt ist dieselbe wie am Ende von f_fahrt (umland.stadt, gleiche Zufallsfolge), nur ist der
Platz suedlich der Boerse groesser: vier Blockfelder um die Strassenkreuzung (-8 / -77) sind frei.
BELEGT (Sprecher/Quellen des Films): geweckt um 1 Uhr, angetreten auf einem Platz in Lille, Verlesung des Armeebefehls des Kronprinzen Rupprecht (6. Armee).
ANNAHMEN: welcher Platz (hier: der grosse Platz an der Alten Boerse, Bebauung Sinnbild); die Aufstellung im offenen Viereck (damals ueblich fuer Verlesungen);
wer verliest (ein Offizier, ein Mann haelt die Laterne), berittene Offiziere, Feldwebel mit Laternen, Nachzuegler, Posten, Fuhrwerk, Katze, Buerger an den Fenstern.
Regeln: Wer sich bewegt, bewegt die Beine (Gangphase haengt am Weg); Blatt und Laterne haengen an den tatsaechlichen Haenden; alles ist eine reine Funktion der Zeit."""
import math
import numpy as np
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, stadtleben as SL, muenchen as MU, bauten as B, reise, heimat

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def sma(a, b, x): x = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

X0, X1, Y0, Y1 = -62.1, 80.2, -128.9, -30.2            # der Platz (Hauskanten); Strassen muenden bei x = -8.1 (N, S) und y = -76.9 (W, O) und an den Ecken
MITTE = (9.0, -80.0); LESER = (9.0, -78.0)
NORD, WEST, OST = -math.pi / 2, 0.0, math.pi          # Blickrichtung der drei Bataillone (offenes Viereck, nach Sueden offen)

def boerse(g):
    """Alte Boerse (wie reise._lille, ohne die Schlaefer): vier Fluegel um den Hof, Arkaden, steile Daecher mit Gauben; Belfried dahinter."""
    zg = (0.50, 0.26, 0.20); st = (0.66, 0.58, 0.42); a = 12.0; tf = 6.5; zw = 11.0
    for ang in (0.0, 90.0, 180.0, 270.0):
        q = Geo(); reise.bogenwand(q, -a, a, 0.0, 2 * a, 8, 0.0, 2.9, 4.6, 0.62, st, 0.6); q.box((-a - tf, a + 2.6, 0.0), (a + tf, a + 2.75, 4.6), tuple(c * 0.45 for c in zg)); q.box((-a - 0.3, a + 0.32, 4.2), (a + 0.3, a + 2.7, 4.58), (0.30, 0.25, 0.20))
        q.box((-a - tf, a - 0.25, 4.6), (a + tf, a + tf, zw), zg); q.box((-a, a - 0.42, 4.6), (a, a - 0.25, 5.0), st); q.box((-a, a - 0.42, zw - 0.5), (a, a - 0.2, zw), st)
        for i in range(8):
            u = -a + (i + 0.5) * 3.0
            for fl in range(2):
                z0 = 5.5 + fl * 2.75; q.box((u - 0.62, a - 0.30, z0 - 0.12), (u + 0.62, a - 0.24, z0 + 1.82), st); q.box((u - 0.5, a - 0.33, z0), (u + 0.5, a - 0.29, z0 + 1.7), (0.05, 0.06, 0.09))
                q.box((u - 0.62, a + tf + 0.02, z0 - 0.12), (u + 0.62, a + tf + 0.08, z0 + 1.82), st); q.box((u - 0.5, a + tf + 0.08, z0), (u + 0.5, a + tf + 0.12, z0 + 1.7), (1.0, 0.80, 0.46) if (i * 3 + fl) % 5 == 0 else (0.05, 0.06, 0.09), 1.2 if (i * 3 + fl) % 5 == 0 else 0.0)   # Aussenfenster
            q.box((u - 1.5 - 0.14, a - 0.40, 4.6), (u - 1.5 + 0.14, a - 0.25, zw), st); q.box((u - 0.55, a + 0.5, zw + 0.6), (u + 0.55, a + 2.0, zw + 2.1), zg); q.box((u - 0.4, a + 0.47, zw + 0.9), (u + 0.4, a + 0.5, zw + 1.9), (0.05, 0.06, 0.09))
        for u in (-a - tf + 2.2, a + tf - 2.2, 0.0): q.box((u - 1.1, a + tf, 0.0), (u + 1.1, a + tf + 0.12, 3.0), (0.20, 0.15, 0.11))                         # Laeden und Tor aussen
        dk = (0.16, 0.17, 0.21); q.quads([[(-a - tf, a - 0.5, zw), (a + tf, a - 0.5, zw), (a + tf - 3.4, a + tf / 2, zw + 5.2), (-a - tf + 3.4, a + tf / 2, zw + 5.2)], [(a + tf, a + tf + 0.3, zw), (-a - tf, a + tf + 0.3, zw), (-a - tf + 3.4, a + tf / 2, zw + 5.2), (a + tf - 3.4, a + tf / 2, zw + 5.2)]], dk)
        I.add(g, q, I.rz(math.radians(ang)))
    I.limb(g, (0, 0, 0), (0, 0, 0.5), 1.3, 1.1, st, 12); I.limb(g, (0, 0, 0.5), (0, 0, 2.6), 0.5, 0.42, st, 10)
    g.box((28.0, 30.0, 0.0), (36.0, 38.0, 46.0), (0.42, 0.36, 0.30)); g.revolve([(5.5, 0.0), (3.0, 5.0), (0.1, 14.0)], 8, (0.14, 0.15, 0.18), 0.0, (32.0, 34.0, 46.0))
    for k in range(4): a_ = k * math.pi / 2; g.box((32.0 + 4.05 * math.cos(a_) - 1.0, 34.0 + 4.05 * math.sin(a_) - 1.0, 38.0), (32.0 + 4.05 * math.cos(a_) + 1.0, 34.0 + 4.05 * math.sin(a_) + 1.0, 40.0), (0.92, 0.88, 0.70), 0.9)   # Turmuhr (leuchtendes Zifferblatt)

def laterne(g, x, y, arme=1, h=4.4):
    """Gaskandelaber; -> Lichtpunkte."""
    I.limb(g, (x, y, 0.0), (x, y, 0.5), 0.16, 0.10, (0.10, 0.11, 0.11), 6); I.limb(g, (x, y, 0.5), (x, y, h), 0.07, 0.05, (0.12, 0.13, 0.13), 5); out = []
    for k in range(arme):
        a = k * 2 * math.pi / arme; dx, dy = (0.0, 0.0) if arme == 1 else (0.75 * math.cos(a), 0.75 * math.sin(a))
        if arme > 1: I.limb(g, (x, y, h - 0.3), (x + dx, y + dy, h - 0.1), 0.035, 0.03, (0.12, 0.13, 0.13), 4)
        g.box((x + dx - 0.17, y + dy - 0.17, h), (x + dx + 0.17, y + dy + 0.17, h + 0.42), (1.0, 0.84, 0.52), 2.2); g.box((x + dx - 0.22, y + dy - 0.22, h + 0.42), (x + dx + 0.22, y + dy + 0.22, h + 0.5), (0.10, 0.11, 0.11)); out.append((x + dx, y + dy, h + 0.2))
    return out

def handlampe(g, p, emi=3.0):
    """Sturmlaterne, haengt unter dem Handpunkt p."""
    x, y, z = p; g.box((x - 0.065, y - 0.065, z - 0.30), (x + 0.065, y + 0.065, z - 0.10), (1.0, 0.80, 0.42), emi); g.box((x - 0.08, y - 0.08, z - 0.10), (x + 0.08, y + 0.08, z - 0.06), (0.10, 0.10, 0.10)); g.box((x - 0.08, y - 0.08, z - 0.34), (x + 0.08, y + 0.08, z - 0.30), (0.10, 0.10, 0.10))
    I.limb(g, (x, y, z - 0.06), (x, y, z + 0.01), 0.012, 0.012, (0.10, 0.10, 0.10), 4)

def hand_mann(phase, amp=1.0):
    """Ort der rechten Hand der Mengenfigur LF.mann in der Gangphase (dieselbe Rechnung wie dort) – daran haengt die Laterne des Feldwebels."""
    a = 0.0 if phase is None else 0.50 * amp * math.sin(2 * math.pi * phase); s_ = -a; el = (math.sin(-s_ * 0.7) * 0.30, -0.24, 1.42 - math.cos(s_ * 0.7) * 0.30)
    return (el[0] + math.sin(-s_ * 0.7 + 0.25) * 0.27, -0.235, el[2] - math.cos(-s_ * 0.7 + 0.25) * 0.27)

def offizier(**kw):
    """Offizier des Regiments: Schirmmuetze, Schnauzbart, kein Gepaeck, Fernglas und Kartentasche."""
    kw.setdefault("h", 1.80); g = LF.landser(None, rucksack=False, nah=True, art=31, bart="schnauz", **kw); s = g.s; d = Geo()
    d.box((0.13 * s, -0.07 * s, 0.36 * s), (0.19 * s, 0.07 * s, 0.46 * s), (0.12, 0.10, 0.09)); d.box((-0.06 * s, 0.20 * s, 0.02 * s), (0.08 * s, 0.24 * s, 0.20 * s), (0.30, 0.20, 0.12))
    for sd in (1, -1): d.box((-0.05 * s, sd * 0.13 * s, 0.584 * s), (0.055 * s, sd * 0.235 * s, 0.596 * s), (0.72, 0.72, 0.70))
    I.add(g, d, g.T); return g

class Befehl:
    NP = 16; V_LAUF = 2.3; ZYK = 1.55
    def __init__(self, R):
        self.R = R; r = self.r = np.random.default_rng(1028); self.tmp = {}; self._t = None
        self._stadt(); self._platz(); self._regiment(); self._leben(); self._himmel()

    # ------------------------------------------------------------------------------------------------ Stadt (wie umland.stadt, Platz groesser, Fenster am Platz gemerkt)
    def _stadt(self):
        R = self.R; r = np.random.default_rng(11); g = Geo(); kern, weit, licht = 31.0, 330.0, 0.10; alt = (0.0, -78.0, 46.0, 30.0)
        putze = ((0.70, 0.42, 0.34), (0.80, 0.74, 0.62), (0.66, 0.36, 0.30), (0.84, 0.80, 0.70), (0.74, 0.66, 0.52)); rote = ((0.30, 0.31, 0.36), (0.44, 0.24, 0.19), (0.26, 0.27, 0.31))
        gx = [-weit]; gy = [-weit]
        while gx[-1] < weit: gx.append(gx[-1] + r.uniform(52, 96))
        while gy[-1] < weit: gy.append(gy[-1] + r.uniform(46, 84))
        self.fen = []; self.kam = []; self.lam = []
        for i in range(len(gx) - 1):
            for j in range(len(gy) - 1):
                x0, x1, y0, y1 = gx[i] + 4.5, gx[i + 1] - 4.5, gy[j] + 4.5, gy[j + 1] - 4.5; d = 10.5
                for (ax, ay, ex_, ey_, nx_, ny_) in ((x0, y0, 1, 0, 0, -1), (x1, y0, 0, 1, 1, 0), (x1, y1, -1, 0, 0, 1), (x0, y1, 0, -1, -1, 0)):
                    Ls = (x1 - x0) if ex_ else (y1 - y0); s = 0.0
                    while s < Ls - 7.0:
                        L = min(float(r.uniform(7.0, 14.0)), Ls - s); L = L if Ls - s - L > 7.0 else Ls - s; hh = float(r.choice([10.9, 14.2, 14.2, 17.5])); mx = ax + ex_ * (s + L / 2) - nx_ * d / 2; my = ay + ey_ * (s + L / 2) - ny_ * d / 2; s += L
                        if max(abs(mx), abs(my)) < kern + d or (abs(mx - alt[0]) < alt[2] + d / 2 and abs(my - alt[1]) < alt[3] + d / 2): continue
                        if max(abs(mx), abs(my)) < 170: hs = MU.mietshaus(r, L - 0.1, d, hh, np.array(putze[int(r.integers(len(putze)))]) * r.uniform(0.9, 1.05), rote[int(r.integers(3))], laden=r.random() < 0.3, licht=licht)
                        else: hs = Geo(); hs.box((-d / 2, -L / 2 + 0.05, 0.0), (d / 2, L / 2 - 0.05, hh), np.array(putze[int(r.integers(len(putze)))])); B.dach(hs, d / 2, L / 2 - 0.05, hh, hh + 0.42 * d, np.asarray(rote[int(r.integers(3))]), ue=0.2)
                        if X0 - 1 < mx < X1 + 1 and Y0 - 1 < my < Y1 + 1: continue                                                      # der Platz bleibt frei
                        M = I.tr(mx, my, 0.0) @ I.rz(math.atan2(-ny_, -nx_) + math.pi); I.add(g, hs, M)
                        am_platz = (X0 - 22 < mx < X1 + 22 and Y0 - 22 < my < Y1 + 22) and ((nx_ and (mx - MITTE[0]) * nx_ < 0 and Y0 < my < Y1) or (ny_ and (my - MITTE[1]) * ny_ < 0 and X0 < mx < X1))
                        if am_platz:                                                                                                    # Fensterachsen der Platzfront (lokal +x), fuer die Lichter, die angehen
                            n = max(2, int((L - 0.1) / 2.7)); st = int((hh - 1.0) // 3.3)
                            for fl in range(1, st):
                                for k in range(n): self.fen.append((M, d / 2, -(L - 0.1) / 2 + (k + 0.5) * (L - 0.1) / n, 1.5 + fl * 3.3))
                            self.kam.append((mx, my, hh + 0.42 * d + 1.2))
                if max(abs(gx[i]), abs(gy[j])) < 150:
                    px, py = gx[i] + 3.6, gy[j] + 3.6
                    if not (X0 + 2 < px < X1 - 2 and Y0 + 2 < py < Y1 - 2): I.limb(g, (px, py, 0.0), (px, py, 3.6), 0.07, 0.05, (0.12, 0.13, 0.13), 5); g.box((px - 0.17, py - 0.17, 3.6), (px + 0.17, py + 0.17, 4.0), (1.0, 0.85, 0.55), 1.6); self.lam.append((px, py, 3.8))
        boerse(g); self.g_stadt = g

    def _platz(self):
        """Boden als EINE Flaeche (Pflaster des Platzes laeuft weich in die dunkleren Strassen aus, warme Lichthoefe unter den Kandelabern), Kandelaber, Brunnen, Kleinkram."""
        R = self.R; r = self.r; g = self.g_stadt; self.kand = []
        for x in np.arange(X0 + 6, X1 - 4, 22.0):
            for y in (Y0 + 4.5, Y1 - 4.5): self.kand += laterne(g, float(x), y)
        for y in np.arange(Y0 + 22, Y1 - 12, 22.0):
            for x in (X0 + 4.5, X1 - 4.5): self.kand += laterne(g, x, float(y))
        for (x, y) in ((MITTE[0] - 22.0, -104.0), (MITTE[0] + 22.0, -104.0), (MITTE[0], -122.0)): self.kand += laterne(g, x, y, arme=3, h=5.2)
        st = 2.0; xs = np.arange(-200.0, 200.0 + st, st); XX, YY = np.meshgrid(xs, xs); dx = np.abs(XX - (X0 + X1) / 2) - (X1 - X0) / 2; dy = np.abs(YY - (Y0 + Y1) / 2) - (Y1 - Y0) / 2; mk = 1 - sma(-2.0, 5.0, np.maximum(dx, dy))
        hof = 1 - sma(9.0, 13.0, np.maximum(np.abs(XX), np.abs(YY))); n1 = LF._hash(np.floor(XX / 2.0), np.floor(YY / 2.0), 3); n2 = np.sin(XX * 0.11 + 1.3) * np.sin(YY * 0.09 + 0.4)
        C = np.array((0.150, 0.150, 0.160))[None, None] * (1 - mk[..., None]) + np.array((0.34, 0.34, 0.36))[None, None] * mk[..., None]; C = C * (1 - hof[..., None]) + np.array((0.36, 0.36, 0.38))[None, None] * hof[..., None]
        C = C * (0.94 + 0.10 * n1 + 0.05 * n2)[..., None]; gl = np.zeros_like(XX)
        for (lx, ly, _) in self.kand + self.lam: gl += np.exp(-((XX - lx) ** 2 + (YY - ly) ** 2) / 30.0)
        C = C * (1 + np.minimum(gl, 1.4)[..., None] * np.array((1.7, 1.2, 0.6))[None, None]); bo = Geo(); LF._netz(bo, XX, YY, C, 0.0)
        bo.quads([[(-900, -900, -0.06), (900, -900, -0.06), (900, 900, -0.06), (-900, 900, -0.06)]], (0.10, 0.10, 0.11)); self.m_boden = R.mesh(bo)
        bx, by = MITTE[0], -112.0                                                                                                         # Brunnen im Sueden des Platzes
        g.revolve([(3.0, 0.0), (3.0, 0.7), (2.7, 0.7), (2.7, 0.35), (0.0, 0.35)], 16, (0.46, 0.45, 0.42), 0.0, (bx, by, 0.0)); I.limb(g, (bx, by, 0.3), (bx, by, 2.6), 0.45, 0.3, (0.46, 0.45, 0.42), 10); g.sphere((bx, by, 2.9), 0.5, (0.40, 0.42, 0.40), 0.0, 10, 6)
        for k in range(14):                                                                                                             # Faesser, Kisten, Karren an den Hauswaenden
            x = float(r.uniform(X0 + 8, X1 - 8)); y = Y0 + 1.5 + float(r.uniform(0, 1.2)); s = float(r.uniform(0.4, 0.7))
            if k % 2: g.box((x - s, y - s * 0.7, 0.0), (x + s, y + s * 0.7, s * 1.1), np.array((0.34, 0.27, 0.18)) * r.uniform(0.8, 1.1))
            else: g.revolve([(0.32, 0.0), (0.40, 0.45), (0.32, 0.9), (0.0, 0.9)], 10, (0.30, 0.22, 0.14), 0.0, (x, y, 0.0))

    # ------------------------------------------------------------------------------------------------ das Regiment im offenen Viereck
    def _regiment(self):
        R = self.R; r = self.r; g = self.g_stadt; P = []; ang = []; kp = []; hint = []
        for k in range(4):                                                                                                               # Nordseite: 4 Kompanien je 25 Rotten x 10 Glieder
            cx = MITTE[0] + (k - 1.5) * 22.0
            for gl in range(10):
                for ro in range(25): P.append((cx + (ro - 12) * 0.8, -50.0 + gl * 1.1)); ang.append(NORD); kp.append(k); hint.append(gl == 9)
        for b, sg in ((1, -1.0), (2, 1.0)):                                                                                             # West- und Ostseite: je 4 Kompanien, 18 Rotten x 14 Glieder
            for k in range(4):
                cy = -64.0 - k * 16.0
                for gl in range(14):
                    for ro in range(18): P.append((MITTE[0] + sg * (47.0 + gl * 1.1), cy + (ro - 8.5) * 0.8)); ang.append(WEST if sg < 0 else OST); kp.append(4 * b + k); hint.append(gl == 13)
        n = len(P); self.P0 = np.array(P) + r.uniform(-0.07, 0.07, (n, 2)); self.ang = np.array(ang); self.kp = np.array(kp); self.n = n; self.gr = r.uniform(0.93, 1.05, n); self.sway = r.uniform(0, 6.28, n)
        self.tint = np.clip(1.0 + r.normal(0, 0.05, (n, 1)) + r.normal(0, 0.02, (n, 3)), 0.86, 1.14); self.da = np.full(n, -1e9)                # da[i] = Zeit, ab der der Mann steht (Nachzuegler spaeter)
        self.dist = np.hypot(self.P0[:, 0] - LESER[0], self.P0[:, 1] - LESER[1])
        # Wenzl und seine Nachbarn (Lupe): ausgearbeitete Maenner in der Mitte der 2. Kompanie, vordere drei Glieder
        i1 = np.where(self.kp == 1)[0]; self.wenzl = None; self.fig = {}
        for q, idx in enumerate(i1[:75]):
            ro, gl = q % 25, q // 25
            if abs(ro - 12) > 4: continue
            self.gr[idx] = 0.0; p = self.P0[idx]
            if (ro, gl) == (12, 0): self.wenzl = (float(p[0]), float(p[1]), 0.0); I.put(g, LF.landser("schulter", wenzl=True, nah=True, art=2, h=1.71, turn=-0.12), p[0], p[1], 0.0, NORD); continue
            if (ro, gl) in ((13, 0), (10, 0), (15, 0)): self.fig[(ro, gl)] = (float(p[0]), float(p[1])); continue                              # diese drei bewegen sich (je Bild neu gebaut)
            I.put(g, LF.landser("schulter", nah=True, art=40 + q, bart="schnauz" if q % 4 == 1 else None, h=float(r.uniform(1.66, 1.84)), nod=float(r.uniform(0.0, 0.22)), turn=float(r.uniform(-0.3, 0.3))), p[0], p[1], 0.0, NORD + float(r.uniform(-0.08, 0.08)))
        # Feldwebel mit Laterne vor Wenzls Kompanie (steht), Bauch und Schnauzbart
        fx, fy = self.wenzl[0] - 3.3, self.wenzl[1] - 2.1; f = LF.landser(None, rucksack=False, nah=True, art=5, bart="schnauz", h=1.76, reach=(None, (0.30, -0.24, 1.18))); f.sphere((0.10, 0.0, 1.10), 0.17, tuple(LF.FG), 0.0, 10, 6)
        handlampe(f, tuple(np.asarray(f.hands[1], float))); Mf = I.place(fx, fy, 0.0, 0.9); I.add(g, f, Mf); self.l_feldw = tuple((Mf @ np.append(np.asarray(f.hands[1], float) + (0, 0, -0.2), 1.0))[:3])
        # Offiziersgruppe in der Mitte: Leser und Laternentraeger werden je Bild gebaut; dazu Oberst zu Pferd, Adjutant, Hornist, zwei Offiziere
        ox, oy = LESER
        I.put(g, LB.pferd((0.22, 0.16, 0.12)), ox + 5.0, oy - 1.5, 0.0, math.pi / 2 + 0.15); I.put(g, LB.reiter(LF.mann(None, gepaeck=False, gewehr=False, sitz=True)), ox + 5.0, oy - 1.5, 0.0, math.pi / 2 + 0.15)
        I.put(g, offizier(arms=((0.1, 0.25), (0.1, 0.25))), ox + 2.4, oy - 1.0, 0.0, math.pi / 2 - 0.2); I.put(g, LF.landser(None, rucksack=False, nah=True, art=33, h=1.74), ox - 2.6, oy - 1.6, 0.0, math.pi / 2 + 0.3)
        I.put(g, offizier(h=1.74, arms=((-0.25, 0.3), (-0.25, 0.3))), ox + 1.0, oy - 2.6, 0.0, math.pi / 2); I.put(g, offizier(h=1.84), ox - 1.2, oy - 2.9, 0.0, math.pi / 2 + 0.1)
        for (x, y, w, c) in ((MITTE[0] + 15.0, -53.2, NORD, (0.30, 0.20, 0.13)), (MITTE[0] - 43.6, -84.0, WEST, (0.55, 0.52, 0.48)), (MITTE[0] + 43.6, -90.0, OST, (0.30, 0.20, 0.13))):     # Bataillonsfuehrer zu Pferd vor der Front (sehen zur Mitte)
            I.put(g, LB.pferd(c), x, y, 0.0, w); I.put(g, LB.reiter(LF.mann(None, gepaeck=False, gewehr=False, sitz=True)), x, y, 0.0, w)
        for b, (x, y, w) in enumerate(((MITTE[0] - 30.0, -52.4, NORD), (MITTE[0] + 30.0, -52.4, NORD), (MITTE[0] - 44.6, -70.0, WEST), (MITTE[0] - 44.6, -104.0, WEST), (MITTE[0] + 44.6, -68.0, OST), (MITTE[0] + 44.6, -106.0, OST))):
            I.put(g, LF.landser(None, rucksack=False, nah=False), x, y, 0.0, w)                                                              # Zugfuehrer vor der Front
        # Nachzuegler: laufen aus Boerse und Seitenstrassen an ihren Platz im letzten Glied
        hi = np.where(np.array(hint) & (self.gr > 0))[0]; wahl = r.choice(hi, 18, replace=False); self.lauf = []
        for q, idx in enumerate(wahl):
            p = self.P0[idx]; an = 305.0 + 6.5 * q / 17.0 + float(r.uniform(-0.2, 0.2)); a = self.ang[idx]
            if a == NORD: weg = [(float(np.clip(p[0] * 0.25 - 4.0, -9, 9)), -19.5), (p[0], p[1] + 2.2), tuple(p)]
            else: sg = -1.0 if a == WEST else 1.0; weg = [(MITTE[0] + sg * 78.0, -76.9 + float(r.uniform(-2, 2))), (MITTE[0] + sg * 64.2, float(np.clip(p[1], -84, -70))), (MITTE[0] + sg * 64.2, p[1]), tuple(p)]
            W = np.array(weg); L = float(np.hypot(*np.diff(W, axis=0).T).sum()); mehr = self.V_LAUF * (an - 303.4) - L
            if mehr > 0: e = (W[0] - W[1]) / np.hypot(*(W[0] - W[1])); W = np.concatenate([[W[0] + e * mehr], W])                               # schon vor Szenenbeginn unterwegs (kein Auftauchen aus dem Nichts)
            self.lauf.append((int(idx), W, an)); self.da[idx] = an
        ok = self.gr > 0; self.m_sch = None
        self.m_mann = {w: R.mesh(heimat.gedreht(LF.mann(None), w), instances=np.zeros((int((self.ang == w).sum()), 7), np.float32)) for w in (NORD, WEST, OST)}

    # ------------------------------------------------------------------------------------------------ was von selbst geschieht
    def _leben(self):
        R = self.R; r = self.r; g = self.g_stadt; NP = self.NP
        self.m_ge = [R.mesh(LF.mann(k / NP)) for k in range(NP)]; self.m_tri = [R.mesh(LF.mann(k / 8, amp=0.3)) for k in range(8)]; self.m_st = R.mesh(LF.mann(None))
        self.m_fw = []                                                                                                                  # Feldwebel mit Laterne, 16 Gangphasen (Laterne an der Hand)
        for k in range(NP): f = LF.mann(k / NP, gepaeck=False, gewehr=False, amp=0.6); handlampe(f, hand_mann(k / NP, 0.6)); self.m_fw.append(R.mesh(f))
        self.fw_weg = [np.array(((MITTE[0] + 6.0, -51.7), (MITTE[0] + 50.0, -51.7), (MITTE[0] + 50.0, -52.5), (MITTE[0] + 6.0, -52.5))), np.array(((MITTE[0] - 45.5, -58.0), (MITTE[0] - 45.5, -118.0), (MITTE[0] - 44.7, -118.0), (MITTE[0] - 44.7, -58.0))),
                       np.array(((MITTE[0] + 45.5, -118.0), (MITTE[0] + 45.5, -58.0), (MITTE[0] + 44.7, -58.0), (MITTE[0] + 44.7, -118.0)))]
        self.posten = np.array(((30.0, Y0 + 3.2), (72.0, Y0 + 3.2), (72.0, Y0 + 4.2), (30.0, Y0 + 4.2)))                                    # Doppelposten geht an der Suedseite auf und ab
        for (x, y, w) in ((-11.5, Y0 + 2.0, math.pi / 2), (-4.6, Y0 + 2.0, math.pi / 2), (X0 + 2.0, -73.5, 0.0), (X1 - 2.0, -80.4, math.pi), (-12.0, Y1 - 1.5, -math.pi / 2)): I.put(g, LF.landser("fuss", nah=False), x, y, 0.0, w)   # Posten an den Strassenmuendungen
        for k, (x, y, w, v) in enumerate(((X1 - 3.0, Y1 - 2.5, 3.9, 0), (X1 - 3.9, Y1 - 3.2, 3.6, 2), (X0 + 2.6, Y0 + 3.0, 0.8, 3), (X0 + 3.6, Y0 + 2.4, 0.9, 1), (40.0, Y0 + 1.6, 1.6, 0), (-30.0, Y1 - 1.4, -1.5, 2), (-31.0, Y1 - 1.5, -1.4, 4))):
            I.put(g, SL.buerger(v), x, y, 0.0, w, 0.72 if v == 4 else 1.0)                                                                  # Buerger an Ecken und Haustueren
        wg = Geo(); LF.wagen(wg, 0.0, 0.0, 0.0, np.random.default_rng(3), last="plane", pferde=0); self.m_wagen = R.mesh(wg); self.m_ross = [R.mesh(LB.pferd((0.30, 0.20, 0.13), gang=2 * math.pi * k / 12, geschirr=True)) for k in range(12)]
        self.m_kutscher = R.mesh(LF.mann(None, gepaeck=False, gewehr=False, sitz=True))
        kz = Geo(); I.add(kz, LB.hund(None), I.sc(0.42, 0.5, 0.42)); self.m_katze_st = R.mesh(kz); self.m_katze = []
        for k in range(8): kz = Geo(); I.add(kz, LB.hund(2 * math.pi * k / 8), I.sc(0.42, 0.5, 0.42)); self.m_katze.append(R.mesh(kz))
        d_ = Geo(); d_.sphere((0, 0, 0), 1.0, (0.50, 0.52, 0.58), 0.0, 8, 6); self.m_rauch = R.mesh(d_); self.rauch = [self.kam[int(k)] for k in r.choice(len(self.kam), min(12, len(self.kam)), replace=False)]
        # Fenster am Platz: einige leuchten von Anfang an, andere gehen nach und nach an (die Stadt wird wach); hinter manchen steht jemand am Vorhang
        idx = r.choice(len(self.fen), min(64, len(self.fen)), replace=False); self.m_fen = []
        for q, k in enumerate(idx):
            M, a, y, z = self.fen[int(k)]; f = Geo(); w, hh = 1.0, 1.75; col = np.array(((1.0, 0.80, 0.46), (1.0, 0.72, 0.38), (0.96, 0.86, 0.60))[q % 3]) * 0.5
            f.quads([[(a + 0.085, y - w / 2, z), (a + 0.085, y + w / 2, z), (a + 0.085, y + w / 2, z + hh), (a + 0.085, y - w / 2, z + hh)]], col, 3.0)
            for sd in (-1, 1): f.quads([[(a + 0.10, y + sd * w / 2, z), (a + 0.10, y + sd * (w / 2 - 0.26), z), (a + 0.10, y + sd * (w / 2 - 0.20), z + hh), (a + 0.10, y + sd * w / 2, z + hh)]], col * 1.3, 1.2)        # Vorhaenge
            if q % 4 == 0:                                                                                                              # Umriss: jemand schaut hinunter
                dk = (0.05, 0.04, 0.05); yy = y + (0.12 if q % 8 else -0.15); f.quads([[(a + 0.11, yy - 0.24, z), (a + 0.11, yy + 0.24, z), (a + 0.11, yy + 0.20, z + 0.62), (a + 0.11, yy - 0.20, z + 0.62)]], dk)
                f.tris([[(a + 0.11, yy, z + 0.78), (a + 0.11, yy + 0.14 * math.cos(u), z + 0.78 + 0.16 * math.sin(u)), (a + 0.11, yy + 0.14 * math.cos(u + 0.524), z + 0.78 + 0.16 * math.sin(u + 0.524))] for u in np.arange(0, 6.28, 0.524)], dk)
            an = 0.0 if q < 12 else 303.0 + 34.0 * ((q - 12) / 52.0) ** 1.4 + float(r.uniform(-0.6, 0.6)); mm = Geo(); I.add(mm, f, M); self.m_fen.append((R.mesh(mm), an))
        self.m_stadt = R.mesh(g)

    def _himmel(self):
        """Hoehenzug am Horizont und der Feuerschein der Front im Norden (wie am Ende von f_fahrt)."""
        R = self.R; k = Geo(); reise.kamm(k, (0, 0), 1400.0, 0, 360, lambda az: 9.0 + 12.0 * reise.rausch1(az * 30.0, 13.0, 101), (0.028, 0.036, 0.060), n=300); self.m_kul = R.mesh(k); self.m_schein = []
        for (az0, br) in ((-14.0, 17.0), (13.0, 13.0)):
            L_ = []
            for k in range(30):
                hh = 8.0 * 1.11 ** k; u = k / 29.0; c_ = tuple(a_ + (b_ - a_) * u for a_, b_ in zip((1.0, 0.80, 0.52), (0.72, 0.30, 0.20))); bk = br * (0.8 + 0.5 * u)
                q = Geo(); reise.kamm(q, (0, 0), 1500.0, az0 - bk * 2.4, az0 + bk * 2.4, lambda az, hh=hh, bk=bk: 4.0 + hh * math.exp(-((az - az0) / bk) ** 2), c_, n=70, fuss=4.0, col_oben=c_); L_.append(R.mesh(q))
            self.m_schein.append(L_)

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
        a, b = P[k], P[(k + 1) % n]; e = (b - a) / L[k]; return a[0] + e[0] * s, a[1] + e[1] * s, math.atan2(e[1], e[0]), min(s, L[k] - s)

    def leser(self, t):
        """Der Offizier (Blick lokal +x): liest (Kopf folgt den Zeilen) – blickt auf (331,4) – „take revenge“: die Faust (333,3) – „at them“: der Arm weist nach vorn, nach Norden,
        zur Front (336,6) – senkt Arm und Blatt (ab 339). Das Blatt haengt an der linken Hand; solange die rechte mit anfasst, laeuft seine Unterkante zu ihr."""
        auf_ = sm(331.2, 332.0, t); faust = sm(333.0, 333.5, t) * (1 - sm(336.2, 336.7, t)); arm = sm(336.35, 336.85, t) * (1 - sm(339.2, 340.6, t)); frei = max(faust, arm, sm(332.9, 333.3, t) * (1 - sm(340.4, 341.4, t)))
        zeile = 0.0 if auf_ > 0 else 0.09 * math.sin(2 * math.pi * t / 2.6); senk = 0.12 * sm(332.0, 333.2, t)
        hl = (0.34, 0.11, 1.30 - senk); hr0 = np.array((0.34, -0.11, 1.30 - senk)); hf = np.array((0.26, -0.24, 1.42)); ha = np.array((0.60, -0.20, 1.66)); hu = np.array((0.12, -0.26, 0.96))
        if arm > 0: hr = hf * (1 - arm) + ha * arm if t < 338.0 else hu * (1 - arm) + ha * arm
        elif faust > 0: hr = hr0 * (1 - faust) + hf * faust
        else: hr = hr0 * (1 - frei) + hu * frei
        f = offizier(nod=0.30 * (1 - auf_) + 0.04, turn=zeile, lean=0.03 + 0.05 * arm, reach=(hl, tuple(hr))); L_, R_ = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float)
        w = R_ - L_ if frei < 0.02 else np.array((0.0, -0.22, 0.0)); w = w / max(np.linalg.norm(w), 1e-6) * 0.21; u = np.array((0.205, 0.0, 0.20)); p0 = L_ + (0.0, 0.0, -0.03); n_ = np.cross(w, u); n_ /= np.linalg.norm(n_)
        if n_[2] < 0: n_ = -n_                                                                                                           # zeigt zum Gesicht (nach hinten oben)
        bl = Geo(); Q = [p0, p0 + w, p0 + w + u, p0 + u]; bl.quads([Q, Q[::-1]], (0.90, 0.88, 0.80), 0.10)
        for k in range(8):
            v0 = 0.90 - k * 0.10; a0, a1 = (0.22, 0.78) if k == 0 else (0.10, 0.90 - 0.25 * (k == 7)); d0 = 0.020 if k == 0 else 0.010; q = [p0 + w * a0 + u * v0, p0 + w * a1 + u * v0, p0 + w * a1 + u * (v0 + d0 / 0.29), p0 + w * a0 + u * (v0 + d0 / 0.29)]
            bl.quads([[tuple(np.asarray(c) + n_ * 0.004) for c in q]], (0.12, 0.11, 0.11))
        I.add(f, bl, np.eye(4)); return f

    def traeger(self, t):
        """Der Mann mit der Laterne: haelt sie dem Offizier ans Blatt; wird der Arm schwer, wechselt er nicht – er hebt sie nur wieder an."""
        heb = 0.05 * math.sin(2 * math.pi * t / 7.0); f = LF.landser(None, rucksack=True, nah=True, art=8, h=1.70, turn=0.15, nod=0.08, reach=(None, (0.42, -0.10, 1.52 + heb))); h = np.asarray(f.hands[1], float); handlampe(f, tuple(h), 3.4); return f, h + (0.0, 0.0, -0.2)

    def gaehner(self, t):
        """Einer gaehnt: die Hand geht vor den Mund, der Kopf in den Nacken (Umlauf 6,5 s)."""
        u = (t - 303.6) % 6.5; k = sm(0.6, 1.5, u) * (1 - sm(3.0, 3.9, u)); h = 1.77; s = h / 1.75
        return LF.landser("schulter", nah=True, art=17, h=h, nod=-0.20 * k + 0.05, turn=0.1, reach=(None, (0.155 * s * k + 0.02, -0.03 * k - 0.22 * (1 - k), (1.545 * s) * k + 0.80 * (1 - k))) if k > 0.02 else None)
    def knoepfer(self, t):
        """Einer knoepft noch den Rock zu: beide Haende wandern von Knopf zu Knopf nach oben."""
        u = (t - 302.0) % 5.2; z = 1.02 + 0.30 * sm(0.0, 4.2, u) + 0.012 * math.sin(u * 9.0); return LF.landser("schulter", nah=True, art=23, h=1.72, nod=0.42, reach=((0.165, 0.035, z), (0.165, -0.035, z + 0.02)))
    def reiber(self, t):
        """Einer reibt sich die Augen und rueckt die Muetze zurecht."""
        u = (t - 304.9) % 8.0; k = sm(0.4, 1.1, u) * (1 - sm(2.6, 3.4, u)); h = 1.69; s = h / 1.75
        return LF.landser("schulter", nah=True, art=29, bart="schnauz", h=h, nod=0.25 * k, reach=((0.15 * s * k + 0.02, 0.05 * k + 0.22 * (1 - k), 1.63 * s * k + 0.80 * (1 - k) + 0.012 * math.sin(u * 11.0) * k), None) if k > 0.02 else None)

    def lichter(self, t, nah=None):
        """Vier Punktlichter: Laterne am Blatt, dazu die naechsten Laternen (nah = Ort, an dem die Lupe steht)."""
        L = [(self.l_leser, 15.0, (2.6, 1.85, 1.0)), (self.l_feldw, 12.0, (2.2, 1.55, 0.85))] + [(p, 11.0, (2.0, 1.4, 0.75)) for p in self.l_fw]
        if nah is not None: L.sort(key=lambda l: math.hypot(l[0][0] - nah[0], l[0][1] - nah[1]))
        self.R.lights = L[:4]
    def licht(self, hell=1.5):
        self.R.env = dict(sunDir=(0.35, -0.5, 0.80), sunCol=tuple(c * hell for c in (0.42, 0.54, 0.82)), skyCol=tuple(c * hell for c in (0.20, 0.27, 0.46)), gndCol=tuple(c * hell for c in (0.064, 0.080, 0.128)),
                          fogCol=(0.026, 0.038, 0.070), zenith=(0.008, 0.013, 0.032), stars=0.6)

    def vorbereiten(self, t):
        """Alles, was je Bild neu gebaut wird (einmal je Zeitpunkt – die Lupe und das Hauptbild teilen es sich)."""
        if self._t == t: return
        self._t = t; ML = I.place(LESER[0], LESER[1], 0.0, math.pi / 2); self._mesh("leser", self.leser(t), ML)
        MT = I.place(LESER[0] - 0.78, LESER[1] + 0.92, 0.0, -0.95); f, h = self.traeger(t); self._mesh("traeger", f, MT); self.l_leser = tuple((MT @ np.append(h, 1.0))[:3])
        for key, fn in (((13, 0), self.gaehner), ((10, 0), self.knoepfer), ((15, 0), self.reiber)): x, y = self.fig[key]; self._mesh("f%d" % key[0], fn(t), I.place(x, y, 0.0, NORD))
        self.l_fw = []; self._fw = []
        for k, Pw in enumerate(self.fw_weg):
            s = 0.8 * t + 13.0 * k; x, y, w, rand = self.auf_weg(Pw, s); ph = (s / 1.45) % 1.0; self._fw.append((x, y, w, ph)); h = hand_mann(ph, 0.6); c, s_ = math.cos(w), math.sin(w); self.l_fw.append((x + c * h[0] - s_ * h[1], y + s_ * h[0] + c * h[1], h[2] - 0.2))

    def bild(self, cam, t, rot=0.0, schein=1.0, nah=None, fog=0.0016):
        """rot = 0..1: der Befehl laeuft als rote Welle vom Leser aus durch die Glieder (Farbe Rot = Befehl)."""
        R = self.R; self.vorbereiten(t); self.licht(); self.lichter(t, nah); R.shadow(None); R.begin(cam, fog=fog)
        if schein > 0.003:
            for L_, s in zip(self.m_schein, reise.Reise.donner(t)):
                for m in L_: R.draw(m, lit=0.0, alpha=0.036 * s * schein, depth_write=False)
        R.draw(self.m_kul, lit=0.0); R.draw(self.m_boden); R.draw(self.m_stadt)
        for m, an in self.m_fen: R.draw(m, emis=sm(an, an + 0.7, t))
        # das Regiment
        gr = self.gr * (t >= self.da); T = self.tint
        if rot > 0: k = sma(0.0, 14.0, rot * 96.0 - self.dist)[:, None]; T = T * (1 + (np.array((1.75, 0.62, 0.52)) - 1) * 0.8 * k)
        Pw = self.P0 + 0.012 * np.stack([np.sin(t * 0.9 + self.sway), np.sin(t * 0.63 + 1.7 * self.sway)], 1)
        for w, m in self.m_mann.items():
            k = self.ang == w; R.draw(R.instances(m, np.concatenate([Pw[k], np.zeros((int(k.sum()), 1)), gr[k][:, None], T[k]], 1)))
        for name, (m, M) in self.tmp.items(): R.draw(m, M)
        for (idx, W, an) in self.lauf:                                                                                                  # Nachzuegler: Laufschritt bis zum Platz, dort mit kleinen Tritten eindrehen
            if t >= an: continue
            S = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(W, axis=0).T))]); td = 0.7; s = S[-1] - self.V_LAUF * (an - td - t)
            if s < 0: continue
            if s >= S[-1]:
                u = (t - (an - td)) / td; e = W[-1] - W[-2]; w0 = math.atan2(e[1], e[0]); dw = (self.ang[idx] - w0 + math.pi) % (2 * math.pi) - math.pi; R.draw(self.m_tri[int(u * 2 * 8) % 8], I.place(W[-1][0], W[-1][1], 0.0, w0 + dw * sm(0, 1, u)) @ I.sc(*[self.gr[idx]] * 3)); continue
            k = int(np.searchsorted(S, s, "right") - 1); e = (W[k + 1] - W[k]) / (S[k + 1] - S[k]); p = W[k] + e * (s - S[k]); R.draw(self.m_ge[int((s / self.ZYK % 1.0) * self.NP) % self.NP], I.place(p[0], p[1], 0.0, math.atan2(e[1], e[0])) @ I.sc(*[self.gr[idx]] * 3))
        for (x, y, w, ph) in self._fw: R.draw(self.m_fw[int(ph * self.NP) % self.NP], I.place(x, y, 0.0, w))                                # Feldwebel mit Laternen gehen die Front ab
        for j in range(2):                                                                                                              # Doppelposten
            s = 0.75 * t + 0.9 * j; x, y, w, rand = self.auf_weg(self.posten, s); R.draw(self.m_ge[int((s / 1.5 % 1.0) * self.NP) % self.NP], I.place(x, y, 0.0, w))
        s = 1.25 * (t - 300.0); xw = 118.0 - s; yw = -25.7; R.draw(self.m_wagen, I.place(xw, yw, 0.0, math.pi)); R.draw(self.m_kutscher, I.place(xw - 1.2, yw, 1.48, math.pi)); kk = int((s / 2.2 % 1.0) * 12) % 12                 # Fuhrwerk im Schritt in der Strasse vor der Boerse
        for sd in (-0.45, 0.45): R.draw(self.m_ross[(kk + (3 if sd > 0 else 0)) % 12], I.place(xw - 3.25, yw + sd, 0.0, math.pi))
        s = 0.55 * (t - 300.0); Pk = np.array(((MITTE[0] - 30.0, -92.0), (MITTE[0] - 14.0, -116.0))); Lk = float(np.hypot(*(Pk[1] - Pk[0])))                                                              # die Katze schleicht ueber den freien Platz
        if s < Lk: e = (Pk[1] - Pk[0]) / Lk; p = Pk[0] + e * s; R.draw(self.m_katze[int((s / 0.42 % 1.0) * 8) % 8], I.place(p[0], p[1], 0.0, math.atan2(e[1], e[0])))
        else: R.draw(self.m_katze_st, I.place(Pk[1][0], Pk[1][1], 0.0, 2.2))
        for i, p in enumerate(self.rauch):                                                                                              # Kaminrauch im Mondlicht
            for j in range(5): u = ((t * 0.09 + j / 5.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(self.m_rauch, I.place(p[0] + 7.0 * u * u + w_ * u, p[1] + 2.0 * u * u, p[2] + 6.0 * u, 0.0, 0.35 + 1.7 * u), alpha=0.13 * min(1.0, u * 8) * (1 - u) ** 1.5, lit=0.6, depth_write=False)
