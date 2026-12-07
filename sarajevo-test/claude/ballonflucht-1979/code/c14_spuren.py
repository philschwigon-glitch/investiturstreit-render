"""Drei Spuren (17:45-19:11 der Aufnahme): die Wetzels sind wieder dabei; die Stasi verfolgt den Stoff (Leipzig, Scheck),
die Schilddruesentabletten (800.000 Rezepte) und drei Fundstuecke (Barometer, Taschenmesser, Zange) in der Zeitung;
Peter sieht die Zeitung, verbrennt alles, verkauft den Wagen; die Spuren laufen auf Poessneck zu.
Dienstzimmer, Gegenstaende, Zeitungsseite, Wohnzimmer, Haus und Figuren sind allgemeine Modelle (keine Nachbildung der
echten Stuecke, Raeume oder Personen); Landeplatz ungefaehr; die Linien auf der Karte sind Sinnbilder."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte
from d_gemein import Karte, look, tree_geo, coat_man, home_group

A0, A1 = 1064.6, 1150.8
C_OFF, C_FAB, C_MAP, C_PILL, C_GRID, C_OBJ, C_PAPER, C_HOME, C_BURN, C_CAR, C_END = 1068.0, 1076.5, 1080.8, 1094.0, 1101.0, 1110.9, 1119.1, 1130.7, 1136.3, 1139.4, 1143.5
CUTS = (C_OFF, C_FAB, C_MAP, C_PILL, C_GRID, C_OBJ, C_PAPER, C_HOME, C_BURN, C_CAR, C_END)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14); TAFF = (0.62, 0.30, 0.22)
DX, DY, DZ = 3.0, 2.2, 0.762                    # Schreibtisch im Dienstzimmer (Mitte, Hoehe der Platte)
XG = 300.0; NX, NY = 90, 56                     # Feld der Rezepte (eigene Buehne)
NIGHT_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
IN_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)

def rot(sub, x, y, z, ang):
    g = Geo(); mo._put(g, sub, x, y, z, ang); return g

def add(g, sub):
    g.p += sub.p; g.n += sub.n; g.c += sub.c; g.e += sub.e

class Spuren:
    name, out, DUR = "c14-spuren", "probe-spuren.mp4", A1 - A0

    def __init__(self):
        self.K = K = Karte(); self.R = R = K.R; self.U = U = K.U; rng = np.random.default_rng(61); w = K.w; px, py = orte.PN[0], orte.PN[1]
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - (px + 500.0)) + 1e9 * (B[:, 1] > py))); self.land = np.array([B[i][0], B[i][1] + 180.0, float(w.height(B[i][0], B[i][1] + 180.0)[0])])
        LPZ, GERA = orte.LEIPZIG, orte.GERA
        def line(a, b, n=200, lift=250.0):
            xs = np.linspace(a[0], b[0], n); ys = np.linspace(a[1], b[1], n); return np.stack([xs, ys, w.height(xs, ys) + lift], 1)
        self.L_lpz = R.lines(line(self.land, LPZ)); self.d_lpz = float(np.hypot(LPZ[0] - self.land[0], LPZ[1] - self.land[1]) / 1000); print("Landeplatz -> Leipzig Luftlinie: %.0f km" % self.d_lpz, flush=True)
        hs = K.H["s"]; self.L_tr = [R.lines(line(e, hs, 200, 150.0)) for e in (LPZ[:2], GERA[:2], self.land[:2])]
        # ---- Wohnzimmer der ersten Familie: alle acht / die Zeitung / am Ofen
        g, an = orte.wohnzimmer(); self.an = an; F, self.kopf = orte.familie_am_tisch(an); self.wz = R.mesh(g)
        g = Geo(); [I.add(g, F[k]) for k in ("peter", "doris")]; so = an["sofa"]
        I.put(g, I.cast("frank", sit=True, seat=0.47, arms=((0.6, 1.2), (0.6, 1.2)), lean=0.1, turn=0.4), so[0][0], so[0][1], 0, so[0][2]); I.put(g, I.cast("andreas", sit=True, seat=0.47, arms=((0.5, 1.0), (0.5, 1.0)), turn=0.2), so[1][0], so[1][1], 0, so[1][2])
        I.put(g, I.cast("sohn", arms=((0.3, 0.6), (0.3, 0.6))), 2.3, 2.6, 0, -0.4); self.fam1 = R.mesh(g)
        g = Geo(); [I.add(g, F[k]) for k in ("guenter", "petra")]; x, y, a = an["stuehle"][3]; I.put(g, I.cast("baby", arms=((0.6, 0.6), (0.6, 0.6))), x - 0.34, y + 0.02, 0.62, a); self.fam2 = R.mesh(g)
        H = home_group(an, "zeitung"); g = Geo(); [I.add(g, f) for f in H.values()]
        x, y, a = an["stuehle"][0]; pg = Geo(); pg.box((-0.02, -0.30, 0.0), (0.0, 0.30, 0.42), (0.84, 0.82, 0.74), 0.25); pg.box((-0.021, -0.26, 0.30), (-0.02, 0.0, 0.36), (0.2, 0.2, 0.22))
        for k in range(3): pg.box((-0.021, -0.25 + 0.17 * k, 0.12), (-0.02, -0.11 + 0.17 * k, 0.25), (0.45, 0.45, 0.42))
        I.add(g, pg, I.tr(x + 0.62, y, 0.80) @ I.ry(-0.45)); self.paper_fam = R.mesh(g)
        g = Geo(); I.put(g, I.cast("peter", kneel=True, lean=0.35, nod=0.2, arms=((1.0, 0.5), (0.8, 0.7))), 4.25, 3.9, 0, 0.0); I.put(g, I.cast("doris", arms=((0.5, 1.7), (0.5, 1.7)), nod=0.3), 3.6, 3.1, 0, 0.6)
        for k in range(4): I.put(g, I.paper(), 4.55 + 0.05 * k, 3.55 - 0.03 * k, 0.02 + 0.006 * k, 0.4 * k)
        I.put(g, I.cloth(0.7, 0.4, TAFF, 0.04, 6), 4.3, 4.15, 0.0, 0.3); self.burn = R.mesh(g)
        # ---- Dienstzimmer der Fahnder (allgemeines Modell)
        g = I.room(6.0, 4.6, wall=(0.44, 0.47, 0.44), floor=(0.30, 0.26, 0.22), pattern=None, window=("n", 5.0, 1.2), door=("w", 3.6))
        I.put(g, I.table(1.9, 0.95, 0.75, I.WOOD_D), DX, DY)
        for x in (0.5, 1.15, 1.8):                                                    # Aktenschraenke
            g.box((x - 0.3, 4.05, 0), (x + 0.3, 4.58, 1.5), (0.36, 0.40, 0.38))
            for z in (0.1, 0.57, 1.04): g.box((x - 0.26, 4.03, z), (x + 0.26, 4.05, z + 0.40), (0.42, 0.46, 0.44)); g.box((x - 0.07, 4.015, z + 0.26), (x + 0.07, 4.03, z + 0.29), (0.7, 0.7, 0.68))
        g.box((2.5, 4.57, 0.95), (4.2, 4.59, 2.15), (0.16, 0.20, 0.24)); g.box((2.5, 4.555, 0.93), (4.2, 4.57, 0.95), I.WOOD_D)                 # Wandkarte mit Nadeln und Faeden
        pins = [(2.5 + rng.uniform(0.15, 1.55), 0.95 + rng.uniform(0.15, 1.05)) for _ in range(12)]
        for x, z in pins: g.sphere((x, 4.56, z), 0.022, (0.9, 0.25, 0.2), 1.0, 6, 4)
        for (x0, z0), (x1, z1) in zip(pins, pins[1:]): I.limb(g, (x0, 4.565, z0), (x1, 4.565, z1), 0.004, 0.004, (0.85, 0.3, 0.25), 4, 0.6)
        g.revolve([(0.0, 0.0), (0.09, 0.0), (0.08, 0.02), (0.012, 0.03), (0.012, 0.30)], 10, (0.2, 0.2, 0.22), center=(DX + 0.72, DY + 0.30, DZ)); g.revolve([(0.13, 0.26), (0.05, 0.36)], 12, (0.25, 0.36, 0.30), 0.3, center=(DX + 0.66, DY + 0.26, DZ)); g.sphere((DX + 0.66, DY + 0.26, DZ + 0.27), 0.035, (1.0, 0.9, 0.65), 4.0, 8, 6)
        g.box((DX + 0.45, DY - 0.36, DZ), (DX + 0.70, DY - 0.16, DZ + 0.09), (0.10, 0.10, 0.11)); g.box((DX + 0.43, DY - 0.30, DZ + 0.09), (DX + 0.72, DY - 0.22, DZ + 0.13), (0.10, 0.10, 0.11))    # Telefon
        for k in range(5): I.put(g, I.paper(), DX - 0.72, DY + 0.26, DZ + 0.004 * k, 0.1 * k)
        I.put(g, I.chair(I.WOOD_D), DX, DY + 0.75, 0, -math.pi / 2); I.put(g, I.lamp_ceiling(col=(0.80, 0.82, 0.74)), 3.0, 2.0)
        suit = lambda c, **kw: I.figur(1.78, coat=c, legs=(0.18, 0.18, 0.20), hair=(0.18, 0.15, 0.12), **kw)
        I.put(g, suit((0.30, 0.31, 0.34), sit=True, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.3, nod=0.35), DX, DY + 0.70, 0, -math.pi / 2)
        I.put(g, suit((0.36, 0.33, 0.28), arms=((0.9, 0.6), (0.2, 0.3)), lean=0.38, nod=0.3), DX - 0.85, DY + 0.72, 0, -0.9); I.put(g, coat_man(arms=((0.2, 0.3), (0.2, 0.3)), turn=0.4), 1.3, 2.9, 0, -0.3)
        self.office = R.mesh(g)
        # Fundstuecke auf dem Schreibtisch (Ursprung = Tischmitte auf der Platte)
        self.M_d = I.tr(DX, DY - 0.12, DZ); self.fab = R.mesh(I.put(Geo(), I.cloth(0.34, 0.24, TAFF, 0.012, 7, 14, 8), -0.78, 0.0, 0.0))
        g = Geo(); XP = -0.36; g.box((XP - 0.06, -0.035, 0.0), (XP + 0.06, 0.035, 0.018), (0.86, 0.86, 0.82)); g.box((XP - 0.06, -0.035, 0.018), (XP - 0.02, 0.035, 0.0185), (0.20, 0.42, 0.66))
        for k in range(3): g.box((XP - 0.005, 0.015 - 0.014 * k, 0.018), (XP + 0.05 - 0.01 * k, 0.019 - 0.014 * k, 0.0185), (0.3, 0.3, 0.34))
        sub = Geo(); sub.box((-0.05, -0.028, 0.0), (0.05, 0.028, 0.003), (0.70, 0.72, 0.76))
        for i in range(5):
            for j in range(2): sub.revolve([(0.0, 0.007), (0.006, 0.006), (0.0075, 0.003)], 10, (0.95, 0.95, 0.92), center=(-0.036 + 0.018 * i, -0.012 + 0.024 * j, 0), smooth=True)
        add(g, rot(sub, XP + 0.10, -0.075, 0.0, 0.5)); self.pill = R.mesh(g); self.XP = XP
        brass = (0.72, 0.58, 0.28); steel = (0.72, 0.74, 0.78); self.ox = ox = [0.02, 0.21, 0.40]; oy = -0.035
        g = Geo(); g.revolve([(0.0, 0.0), (0.062, 0.0), (0.062, 0.026), (0.052, 0.030), (0.0, 0.030)], 28, brass, center=(ox[0], oy, 0.005), smooth=False)
        g.revolve([(0.0, 0.0312), (0.050, 0.0312)], 28, (0.93, 0.92, 0.86), center=(ox[0], oy, 0.005), smooth=False)
        for a in np.linspace(0.5, 2.64, 9): g.box((ox[0] + 0.040 * math.cos(a) - 0.002, oy + 0.040 * math.sin(a) - 0.002, 0.0365), (ox[0] + 0.040 * math.cos(a) + 0.002, oy + 0.040 * math.sin(a) + 0.002, 0.037), (0.15, 0.15, 0.17))
        sub = Geo(); sub.box((0.0, -0.0015, 0.0), (0.042, 0.0015, 0.001), (0.12, 0.12, 0.14)); add(g, rot(sub, ox[0], oy, 0.0375, 1.9)); self.baro = R.mesh(g)
        sub = Geo(); sub.box((-0.045, -0.011, 0.0), (0.045, 0.011, 0.012), (0.50, 0.16, 0.12)); sub.box((0.040, -0.009, 0.004), (0.050, 0.009, 0.008), steel)
        sub.tris(np.array([[(0.045, -0.008, 0.007), (0.115, -0.002, 0.007), (0.045, 0.008, 0.007)]]), steel); self.knife = R.mesh(rot(sub, ox[1] - 0.03, oy, 0.005, 0.35))
        sub = Geo()
        for sgn in (-1, 1):
            arm = Geo(); arm.box((-0.085, -0.006, 0.0), (0.0, 0.006, 0.008), (0.62, 0.14, 0.12)); arm.box((0.0, -0.006, 0.0), (0.035, 0.006, 0.008), steel); arm.box((0.035, -0.006, 0.0), (0.075, 0.003, 0.008), steel)
            d = arm.data(); d[:, 1] *= sgn; a2 = Geo(); a2.p.append(d[:, :3]); a2.n.append(d[:, 3:6] * np.array([1, sgn, 1], np.float32)); a2.c.append(d[:, 6:9]); a2.e.append(d[:, 9])
            add(sub, rot(a2, 0.0, 0.0, 0.004 * (sgn > 0), sgn * 0.16))
        sub.revolve([(0.0, 0.0), (0.007, 0.0), (0.007, 0.014), (0.0, 0.014)], 10, (0.3, 0.3, 0.33), center=(0.012, 0, 0), smooth=False); self.pliers = R.mesh(rot(sub, ox[2], oy, 0.005, 0.9))
        g = Geo(); paper = (0.78, 0.78, 0.72); ink = (0.16, 0.16, 0.18); XO = ox[1]                                      # Zeitungsseite (Schema)
        g.box((XO - 0.33, -0.23, 0.0), (XO + 0.33, 0.23, 0.004), paper); g.box((XO - 0.29, 0.155, 0.004), (XO + 0.12, 0.195, 0.0045), ink); g.box((XO - 0.29, 0.125, 0.004), (XO + 0.29, 0.129, 0.0045), ink)
        for x in ox: g.box((x - 0.085, oy - 0.085, 0.004), (x + 0.085, oy + 0.105, 0.0045), (0.62, 0.62, 0.58))
        for k in range(6):
            for x in ox: g.box((x - 0.085, -0.150 - 0.011 * k, 0.004), (x + 0.085 - 0.03 * (k == 5), -0.146 - 0.011 * k, 0.0045), (0.42, 0.42, 0.44))
        self.page = R.mesh(g)
        # ---- Rezepte (Sinnbild)
        g = Geo(); g.quads([[(XG - 900, -900, -0.01), (XG + 900, -900, -0.01), (XG + 900, 900, -0.01), (XG - 900, 900, -0.01)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        g = Geo(); g.box((-0.42, -0.28, 0.0), (0.42, 0.28, 0.02), (0.80, 0.82, 0.86)); g.box((-0.34, 0.12, 0.02), (0.10, 0.17, 0.022), (0.35, 0.38, 0.45)); g.box((-0.34, -0.02, 0.02), (0.30, 0.01, 0.022), (0.45, 0.48, 0.55))
        ix, iy = np.meshgrid(np.arange(NX), np.arange(NY)); self.cx = (XG - NX / 2 + ix.ravel() + 0.5).astype(np.float32); self.cy = ((iy.ravel() - NY / 2 + 0.5) * 0.7).astype(np.float32)
        self.cards = R.mesh(g, np.zeros((NX * NY, 7), np.float32)); self.jit = rng.uniform(0.85, 1.05, NX * NY).astype(np.float32)
        self.one = int(np.argmin(np.abs(self.cx - (XG + 0.36 * NX)) + np.abs(self.cy - 6.0)))
        # ---- vor dem Haus: der Wagen wird verkauft (allgemeines Haus, Front nach -y)
        g = Geo(); g.quads([[(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)]], (0.12, 0.15, 0.14)); g.quads([[(-80, -16.5, 0.01), (80, -16.5, 0.01), (80, -10.5, 0.01), (-80, -10.5, 0.01)]], (0.20, 0.20, 0.22))
        I.put(g, I.house(garage=True, lit=((0, 0), (1, 1))), 0, 0, 0, 0, 1.25)
        for x, sc_ in ((-21, 1.15), (24, 1.3), (-40, 1.2)): I.put(g, I.house(col=(0.44, 0.42, 0.38), lit=()), x, 1.5, 0, 0, sc_)
        for x, y, s_ in ((-9, -3, 8), (-12, 6, 12), (15, 7, 11)): I.put(g, tree_geo(), x, y, 0, 0, s_)
        g.revolve([(0.07, 0.0), (0.05, 4.6)], 8, (0.3, 0.3, 0.32), center=(2.0, -10.9, 0)); g.sphere((2.0, -10.9, 4.75), 0.22, (1.0, 0.85, 0.55), 3.0, 8, 6)
        I.put(g, I.cast("peter", arms=((0.2, 0.3), (1.2, 0.4)), nod=0.25), 4.6, -9.6, 0, 0.0); I.put(g, I.figur(1.74, coat=(0.40, 0.34, 0.26), arms=((0.2, 0.3), (1.2, 0.4))), 5.75, -9.6, 0, math.pi)
        self.street = R.mesh(g); self.auto = R.mesh(orte.gespann(haenger=False, people=0)); self.auto_M = I.place(7.5, -12.4, 0, 0.12)

    def cam(self, ta):
        K = self.K; px, py, hp = orte.PN[0], orte.PN[1], K.hp; L = self.land; LP = orte.LEIPZIG; mx, my = (L[0] + LP[0]) / 2, (L[1] + LP[1]) / 2; an = self.an; hs = K.H["s"]
        dk = lambda x, y, dist, az, el: (DX + x, DY - 0.12 + y, DZ + 0.02, dist, az, el)
        Kk = [(A0, (*an["mitte"], 9.8, -22, 21)), (C_OFF, (*an["mitte"], 8.8, -42, 18)),
              (C_OFF, (3.0, 2.3, 1.0, 8.6, -24, 22)), (C_FAB, (3.0, 2.3, 1.0, 7.0, -44, 18)),
              (C_FAB, dk(-0.6, 0.0, 1.5, -30, 34)), (C_MAP, dk(-0.62, 0.0, 0.95, -14, 40)),
              (C_MAP, (L[0], L[1] + 3000, 500, 20000, 0, 42)), (1083.9, (L[0], L[1] + 8000, 300, 42000, 0, 46)), (1088.6, (mx, my + 5000, 0, 330000, 0, 58)), (C_PILL, (mx, my + 10000, 0, 350000, 4, 60)),
              (C_PILL, dk(-0.3, -0.03, 1.3, -34, 32)), (C_GRID, dk(-0.31, -0.03, 0.62, -10, 40)),
              (C_GRID, (XG - 20, 0, 0, 34, -24, 30)), (1108.0, (XG + 4, 0, 0, 70, 6, 44)), (C_OBJ, (XG + 24, 4, 0, 30, 14, 36)),
              (C_OBJ, dk(0.21, -0.03, 1.25, -26, 30)), (C_PAPER, dk(0.21, -0.03, 0.85, 12, 36)),
              (C_PAPER, dk(0.21, 0.0, 1.25, 6, 58)), (C_HOME, dk(0.21, 0.0, 1.10, -6, 64)),
              (C_HOME, (3.4, 1.9, 1.05, 7.6, -30, 17)), (C_BURN, (3.5, 1.9, 1.05, 5.6, -52, 14)),
              (C_BURN, (4.4, 3.5, 0.8, 5.6, -10, 20)), (C_CAR, (4.5, 3.6, 0.75, 4.6, -26, 16)),
              (C_CAR, look((13.5, -19.0, 2.4), (5.5, -10.5, 1.2))), (C_END, look((11.5, -18.0, 2.1), (5.6, -10.5, 1.2))),
              (C_END, (px + 20000, py + 30000, 0, 230000, 0, 54)), (1148.0, (hs[0], hs[1], hs[2], 5000, 10, 40)), (A1, (hs[0], hs[1], hs[2], 420, 24, 30))]
        return campath(Kk, ta)

    def frame(self, t):
        R, K, U = self.R, self.K, self.U; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=952):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def num(s, a):
            o.text((W - 96, 92), s, "InterDisplay-Bold.otf", 30, AMBER, a, "r", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.28, c + 0.28, 0.28, 0.28) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        end = lambda thr=0.85: R.end(o.im if o.used else None, bloom=1.0, thr=thr, fade=fade)
        an = self.an; R.hide = 0.0

        if C_MAP <= ta < C_PILL or ta >= C_END:                                       # ---- Karten
            R.env.update(NIGHT_ENV); R.lights = []; R.begin(cam); K.ground()
            if ta < C_PILL:
                K.town(cam); U.draw(cam, ta=ta, tint=0.2); L = self.land; LP = orte.LEIPZIG
                R.line(self.L_lpz, RED, 4.0, 1.0, 2.2, to=ramp(ta, 1083.9, 1088.7), depth=False)
                K.dots([[L[0], L[1], L[2] + 40, d / 120.0, 1.0, 0.4, 0.3], [LP[0], LP[1], 150.0, d / 110.0 * ramp(ta, 1088.2, 1088.9), 1.0, 0.7, 0.3]]); U.labels(o, cam, 0.85, skip=("Leipzig",))
                num("TRAIL 1 OF 3", P(C_MAP + 0.4, C_PILL - 0.4))
                o.plate((70, 74, 900, 176), P(C_MAP + 0.4, C_PILL - 0.4) * 0.8 * ramp(d, 60000, 150000))
                head("THE INVESTIGATORS TRACE IT ON THE MAP", P(C_MAP + 0.4, C_PILL - 0.4), "TO A DEPARTMENT STORE IN LEIPZIG" if ta > 1088.7 else None)
                o.tag((L[0], L[1], L[2] + 40), "THE LANDING SITE", P(C_MAP + 0.5, C_PILL - 0.4), 110, 60, 24, RED)
                o.tag((LP[0], LP[1], 150.0), "LEIPZIG", P(1088.2, C_PILL - 0.4), 100, -60, 32, AMBER, sub="where two men paid by cheque" if ta > 1091.1 else "160 km north (as told)")
                o.note("Straight line from the approximate landing site to Leipzig is about %d km; “160 km” is the figure given in the narration · towns and roads: today's map" % round(self.d_lpz), P(C_MAP + 0.6, C_PILL - 0.5, 0.4, 0.4))
            else:
                hot = ramp(ta, 1147.4, 1150.0); K.town(cam, 0.22, (hot, 0.0)); U.draw(cam, ta=ta, tint=0.2)
                for i, Lt in enumerate(self.L_tr): R.line(Lt, RED, 3.2, 1.0, 2.0, to=ramp(ta, C_END + 0.4 + 0.5 * i, 1147.8), depth=False)
                hs = K.H["s"]; pu = 0.7 + 0.3 * math.sin(ta * 5); K.dots([[hs[0], hs[1], hs[2] + 16, max(d / 90.0, 3.0) * hot, 1.0, 0.25 * pu, 0.18 * pu]], 2.2)
                U.labels(o, cam, 0.85 * ramp(d, 4000, 12000), big=("Pößneck",))
                o.plate((70, 74, 1130, 176), P(C_END + 0.3, A1) * 0.8 * ramp(d, 60000, 150000))
                head("AND HE KNOWS IT ISN'T ENOUGH", P(C_END + 0.3, A1), "SOONER OR LATER ONE OF THOSE THREE TRAILS ENDS AT HIS FRONT DOOR" if ta > 1146.3 else None)
                q = lambda p: (p[0], p[1], 300.0)
                for p_, s_, t0 in ((orte.LEIPZIG, "THE FABRIC", C_END + 0.5), (orte.GERA, "THE PRESCRIPTIONS · THE NEWSPAPER", C_END + 1.0)): o.tag(q(p_), s_, P(t0, 1147.0), 70, -50, 22, TEXT)
                o.note("Symbolic lines (Leipzig, the district town of Gera, the landing site) · the house is chosen at random – not the real address · today's map", P(C_END + 0.5, A1 - 0.3, 0.4, 0.3))
            return end(0.75)
        if C_GRID <= ta < C_OBJ:                                                      # ---- 800.000 Rezepte
            R.env.update(IN_ENV); R.lights = []; R.begin(cam, fog=0.003, sky=0.5); R.draw(self.floor)
            front = XG - NX / 2 + NX * 0.62 * ramp(ta, C_GRID + 0.6, C_OBJ)
            dx = self.cx - front; k = np.where(dx < -1.5, 0.34, np.where(dx < 1.0, 2.4, 0.85)) * self.jit; hl = np.abs(dx + 0.25) < 1.25
            col = np.stack([k * np.where(hl, 1.0, 0.92), k * np.where(hl, 0.8, 0.96), k * np.where(hl, 0.5, 1.05)], 1)
            one = P(1108.6, C_OBJ, 0.5, 0.3) * (0.75 + 0.25 * math.sin(ta * 6))
            if one > 0: col[self.one] = (1.0 + 3.0 * one, 0.7 + 1.2 * one, 0.3)
            D = np.concatenate([self.cx[:, None], self.cy[:, None], np.zeros((NX * NY, 1), np.float32), np.ones((NX * NY, 1), np.float32), col.astype(np.float32)], 1).astype(np.float32)
            R.draw(R.instances(self.cards, D), emis=0.55)
            num("TRAIL 2 OF 3", P(C_GRID + 0.4, C_OBJ - 0.4))
            head("PRESCRIPTIONS CHECKED", P(C_GRID + 0.3, C_OBJ - 0.4), "ACROSS THE WHOLE REGION" if ta > 1103.0 else None)
            o.text((W / 2, 880), "800,000", "InterDisplay-Bold.otf", 110, AMBER, P(1105.8, C_OBJ - 0.4), "m", 2.0)
            low("THEY'RE LOOKING FOR ONE NAME", P(1108.6, C_OBJ - 0.4, 0.3, 0.4), TEXT, 32, 1004)
            o.tag((float(self.cx[self.one]), float(self.cy[self.one]), 0.1), "ONE OF THEM", one, 80, -70, 24, AMBER)
            o.note("Symbolic: each card stands for many prescriptions", P(C_GRID + 0.6, C_OBJ - 0.5, 0.4, 0.4))
            return end()
        if C_CAR <= ta < C_END:                                                       # ---- der Wagen wird verkauft
            R.env.update(NIGHT_ENV); R.lights = [((5.5, -11.5, 3.0), 12.0, (0.95, 0.82, 0.6)), ((2.0, -10.9, 4.4), 13.0, (0.9, 0.78, 0.55))]
            R.begin(cam, fog=0.004); R.draw(self.street); sold = ramp(ta, 1141.2, 1143.2); M = self.auto_M.copy(); M[0, 3] += 26.0 * sold ** 2; R.draw(self.auto, M)
            head("HE EVEN SELLS HIS CAR", P(C_CAR + 0.2, C_END - 0.3), "IN CASE SOMEBODY SAW IT NEAR THE FOREST" if ta > 1141.1 else None)
            o.note("Symbolic scene: house, car and figures are generic models – not the real address or people", P(C_CAR + 0.3, C_END - 0.4, 0.3, 0.3))
            return end()
        R.env.update(IN_ENV)
        if ta < C_OFF or C_HOME <= ta < C_CAR:                                        # ---- Wohnzimmer der ersten Familie
            fire = 0.8 + 0.2 * math.sin(ta * 17) * math.sin(ta * 5.3); burn = ta >= C_BURN
            R.lights = [(an["lampe"], 9.0, tuple(c * (0.55 if burn else 1.0) for c in orte.WARM))] + ([((4.75, 3.9, 0.5), 4.5, tuple(2.2 * fire * c for c in (1.0, 0.5, 0.2)))] if burn else [])
            R.begin(cam, fog=0.0); R.draw(self.wz)
            if ta < C_OFF:
                R.draw(self.fam1); R.draw(self.fam2, glow=G(A0 + 0.5, C_OFF, 0.35))
                head("BY THE END OF JULY", P(A0 + 0.5, C_OFF - 0.3), "THE WETZELS ARE BACK IN")
            elif not burn:
                R.draw(self.paper_fam); o.picture("d-zeitung", ta, 1133.6, C_BURN - 0.2, "r", 640, 190)
                head("IN PÖSSNECK, PETER OPENS THE PAPER", P(C_HOME + 0.3, C_BURN - 0.3), "HE'S LOOKING AT HIS OWN BAROMETER" if ta > 1133.8 else None, TEXT)
            else:
                R.draw(self.burn); head("HE BURNS EVERYTHING THAT'S STILL IN THE HOUSE", P(C_BURN + 0.2, C_CAR - 0.3))
            o.note("Interior and figures are generic models – not the real rooms or people", P(max(A0, C_HOME if ta > C_OFF else A0) + 0.5, (C_OFF if ta < C_OFF else C_CAR) - 0.4, 0.4, 0.4))
            return end()
        # ---------------------------------------------------------------- Dienstzimmer / Schreibtisch
        close = ta >= C_FAB
        R.lights = [((3.0, 2.0, 1.75), 8.0, (1.0, 0.98, 0.86)), ((DX + 0.5, DY + 0.1, DZ + 0.45), 2.2, (0.42, 0.34, 0.22))]
        R.begin(cam, fog=0.0); R.draw(self.office); M = self.M_d
        R.draw(self.fab, M, glow=G(1076.6, C_MAP, 0.22)); R.draw(self.pill, M, glow=G(1096.4, C_GRID, 0.16))
        pg = ramp(ta, C_PAPER - 0.3, C_PAPER + 0.3)
        if pg > 0: R.draw(self.page, M, alpha=0.9999 * pg if pg < 1 else 1.0)
        for m, t0, t1 in ((self.baro, 1114.8, 1116.1), (self.knife, 1116.2, 1117.1), (self.pliers, 1117.2, 1119.0)): R.draw(m, M, glow=G(t0, t1, 0.3))
        W3 = lambda x, y, z=0.03: (DX + x, DY - 0.12 + y, DZ + z)
        if not close:
            head("THE STASI THROW EVERYTHING AT IT", P(C_OFF + 0.3, C_FAB - 0.3), "THEY'VE GOT MORE TO GO ON THAN THE FAMILIES WOULD LIKE" if ta > 1071.1 else None, RED)
            o.picture("d-fahnder", ta, 1071.3, C_FAB - 0.2, "r", 620, 200, "THREE TRAILS" if ta > 1074.1 else None)
        elif ta < C_MAP:
            num("TRAIL 1 OF 3", P(C_FAB + 0.3, C_MAP - 0.3)); head("FIRST: THE FABRIC", P(C_FAB + 0.3, C_MAP - 0.3), "NOT EVERY SHOP SELLS THAT MUCH TAFFETA" if ta > 1078.0 else None)
        elif ta < C_GRID:
            num("TRAIL 2 OF 3", P(C_PILL + 0.3, C_GRID - 0.3)); head("SECOND: AT THE LANDING SITE", P(C_PILL + 0.3, C_GRID - 0.3), "A PACK OF THYROID PILLS" if ta > 1096.4 else None)
            low("YOU ONLY GET THOSE WITH A PRESCRIPTION", P(1098.6, C_GRID - 0.3), AMBER, 30)
        elif ta < C_PAPER:
            num("TRAIL 3 OF 3", P(C_OBJ + 0.3, C_PAPER - 0.3)); head("THIRD: THREE THINGS LEFT BEHIND IN THE FOREST", P(C_OBJ + 0.3, C_PAPER - 0.3))
            for i, (tt, s) in enumerate(((1114.8, "A BAROMETER"), (1116.2, "A POCKET KNIFE"), (1117.2, "A PAIR OF PLIERS"))): o.tag(W3(self.ox[i], -0.035), s, P(tt, C_PAPER - 0.3), (-70, 0, 70)[i] or 1, -110 - 30 * (i == 1), 22, TEXT)
        else:
            num("TRAIL 3 OF 3", P(C_PAPER + 0.3, C_HOME - 0.3)); head("MID-AUGUST 1979", P(C_PAPER + 0.3, C_HOME - 0.3), "THE REGIONAL NEWSPAPER PUTS THEM IN FRONT OF EVERYONE" if ta > 1120.5 else None)
            for i, (tt, s) in enumerate(((1124.0, "WHO KNOWS THESE THINGS?"), (1125.8, "WHO HAS SEEN THEM AT A COLLEAGUE'S?"), (1127.6, "AT A NEIGHBOUR'S? IN A FRIEND'S TOOLBOX?"))):
                o.text((W / 2, 880 + 42 * i), s, "Inter-Bold.otf", 28, AMBER if i == 0 else TEXT, P(tt, C_HOME - 0.3), "m", 3.0)
        o.note("Office, objects and newspaper page are generic models – not reproductions of the real items, the real page or real people", P(C_OFF + 0.5, C_HOME - 0.4, 0.4, 0.4) if ta < C_MAP or ta >= C_PILL else 0)
        return end()

if __name__ == "__main__":
    run(Spuren())
