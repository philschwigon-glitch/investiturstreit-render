"""Drei Spuren (17:45-19:11 der Aufnahme): die Wetzels sind wieder dabei; die Stasi verfolgt den Stoff (Leipzig, Scheck),
die Schilddruesentabletten (800.000 Rezepte) und drei Fundstuecke (Barometer, Taschenmesser, Zange) in der Zeitung;
Peter sieht die Zeitung, verbrennt alles, verkauft den Wagen; die Spuren laufen auf Poessneck zu.
Rueckmeldung 6, Punkt 7: weniger Schreibtisch – das Suchgebiet zieht sich auf der Karte in drei Schritten wie eine Schlinge um
Poessneck zusammen (gestrichelt, eigener Ton: NICHT die rote Grenzlinie; Lage und Groesse angenommen, im Bild gekennzeichnet),
im Wechsel mit Guenter an der Naehmaschine (warm); das Dienstzimmer ist kuehl und blaeulich ausgeleuchtet.
Dienstzimmer, Gegenstaende, Zeitungsseite, Wohnzimmer, Haus und Figuren sind allgemeine Modelle (keine Nachbildung der
echten Stuecke, Raeume oder Personen); Landeplatz ungefaehr; die Linien auf der Karte sind Sinnbilder."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte
import zeit as Z
from d_gemein import Karte, look, tree_geo, coat_man, blende, druck, felder, zeitung_ton

A0, A1 = 1064.6, 1150.8
C_OFF, C_FAB, C_MAP, C_SHOP, C_PILL, C_GRID, C_OBJ, C_PAPER, C_HOME, C_READ, C_BURN, C_CAR, C_END = 1068.0, 1076.5, 1080.8, 1090.5, 1094.0, 1105.7, 1110.9, 1119.1, 1130.7, 1133.5, 1136.3, 1139.4, 1143.5
# Wechsel aufs Wort (Rueckmeldung 6, Punkt 7): 1071,1 "more to go on than the families would like" -> Guenter naeht; 1074,1 "three trails" -> Karte,
# die Schlinge liegt weit; 1101,1 "prescriptions checked across the whole region" -> Karte, Schlinge enger; 1124,0 "who knows these things" -> Karte,
# Schlinge um Poessneck; 1127,6 "at a neighbour's, in a friend's toolbox" -> Guenter haelt inne und hebt den Kopf
C_SEWA, C_NOOSE1, C_REG, C_NOOSE3, C_SEWB = 1071.0, 1074.0, 1101.0, 1124.0, 1127.6
CUTS = (C_OFF, C_SEWA, C_NOOSE1, C_FAB, C_MAP, C_SHOP, C_PILL, C_REG, C_GRID, C_OBJ, C_NOOSE3, C_SEWB, C_HOME, C_READ, C_BURN, C_CAR, C_END)     # C_PAPER ist kein Schnitt mehr: die Kamera faehrt durch
SU = (1.0, 0.40, 0.64); SU8 = (255, 128, 176)   # Fahndung (Suchgebiet, Spurlinien): kuehles Rosenrot, gestrichelt – klar anders als die EINE rote Grenzlinie
N_LEB, T_LEB = 24, 4.8                          # Mikrobewegung (Punkt 27): 24 Haltungen je Atemzug von 4,8 s
OFF_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.24, 0.34, 0.56), skyCol=(0.13, 0.19, 0.33), gndCol=(0.03, 0.04, 0.07), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14); TAFF = (0.62, 0.30, 0.22)
DX, DY, DZ = 3.0, 2.2, 0.762                    # Schreibtisch im Dienstzimmer (Mitte, Hoehe der Platte)
XG = 300.0; NX, NY = 90, 56                     # Feld der Rezepte (eigene Buehne)
XS, CH = -300.0, 0.92                           # Rueckblende: Laden (eigene Buehne), Hoehe der Ladentheke
PW, PH, PT = 0.62, 0.46, 0.26                   # Zeitung in Peters Haenden: Breite, Hoehe, Neigung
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
        # ---- Schlinge: das Suchgebiet als gestrichelter Ring (Einheitskreis, leicht unrund), per Matrix gesetzt; vier Zustaende (Mitte x, y, Radius) – Sinnbild
        th = np.linspace(0, 2 * math.pi, 361); rr = 1 + 0.05 * np.sin(3 * th + 0.7) + 0.03 * np.sin(5 * th + 2.0)
        self.L_loop = R.lines(np.stack([rr * np.cos(th), rr * np.sin(th), np.zeros(361)], 1))
        self.S_key = [(px + 20000.0, py + 20000.0, 70000.0), (px + 9000.0, py + 6000.0, 40000.0), (px, py, 11000.0), (hs[0], hs[1], 900.0)]
        # ---- Dachkammer: Guenter an der Naehmaschine (allgemeines Modell, wie in c09/c15; Stoff neutral – die bunten Bahnen kommen erst in c15)
        g, an2 = orte.dachkammer(); self.an2 = an2; self.attic = R.mesh(g); x, y, a = an2["stuhl"]; mx, my, mz = an2["maschine"]
        hnd = (I.lokal((mx - 0.30, my - 0.22, 0.85), x, y, 0, a), I.lokal((mx + 0.28, my - 0.24, 0.85), x, y, 0, a))
        def gu(lean, nod, turn=0.0):
            q = Geo(); f = I.cast("guenter", sit=True, lean=lean, nod=nod, turn=turn, reach=hnd); I.put(q, f, x, y, 0, a); self.kg = (x, y, float(f.head[2]) + 0.24); return R.mesh(q)
        self.gu_up = [gu(mix(0.22, 0.06, ease(i / 11)), mix(0.35, -0.10, ease(i / 11)), mix(0.0, -0.85, ease(i / 11))) for i in range(12)]            # haelt inne, hebt den Kopf, horcht
        self.gu_sew = [gu(0.22 + 0.020 * math.sin(2 * math.pi * i / 24), 0.35 + 0.035 * math.sin(2 * math.pi * i / 24)) for i in range(24)]         # wiegt beim Naehen leicht vor und zurueck (Haende bleiben am Stoff)
        g = Geo(); g.box((-0.004, -0.004, 0.0), (0.004, 0.004, 0.075), (0.85, 0.85, 0.88), 0.4); self.needle = R.mesh(g)
        # ---- Wohnzimmer der ersten Familie: alle acht / die Zeitung / am Ofen
        g, an = orte.wohnzimmer(); self.an = an; F, self.kopf = orte.familie_am_tisch(an); self.wz = R.mesh(g)
        # Mikrobewegung (Punkt 27): je Figur N_LEB Haltungen ueber einen Atemzug (Rumpf wiegt um rund 1 Grad, Kopf nickt/dreht leicht), jede mit eigener Phase;
        # die Haende bleiben per reach liegen. Petra (Kind auf dem Schoss) bewegt nur den Kopf.
        N = N_LEB; sw = lambda i, ph=0.0: math.sin(2 * math.pi * (i / N + ph))
        Fa = [orte.familie_am_tisch(an, lean=0.12 + 0.018 * sw(i), nod=0.12 + 0.05 * sw(i, 0.15))[0] for i in range(N)]
        Fb = [orte.familie_am_tisch(an, nod=0.12 + 0.06 * sw(i))[0] for i in range(N)]
        so = an["sofa"]; self.fam1, self.fam2 = [], []
        for i in range(N):
            g = Geo(); I.add(g, Fa[i]["peter"]); I.add(g, Fa[(i + 9) % N]["doris"])
            I.put(g, I.cast("frank", sit=True, seat=0.47, arms=((0.6, 1.2), (0.6, 1.2)), lean=0.1 + 0.016 * sw(i, 0.4), turn=0.4 + 0.10 * sw(i, 0.1)), so[0][0], so[0][1], 0, so[0][2])
            I.put(g, I.cast("andreas", sit=True, seat=0.47, arms=((0.5, 1.0), (0.5, 1.0)), lean=0.014 * sw(i, 0.7), turn=0.2 + 0.14 * sw(i, 0.55)), so[1][0], so[1][1], 0, so[1][2])
            I.put(g, I.cast("sohn", arms=((0.3, 0.6), (0.3, 0.6)), nod=0.06 * sw(i, 0.3), turn=0.22 * sw(i, 0.8)), 2.3, 2.6, 0, -0.4); self.fam1.append(R.mesh(g))
            g = Geo(); I.add(g, Fa[(i + 15) % N]["guenter"]); I.add(g, Fb[(i + 5) % N]["petra"]); x, y, a = an["stuehle"][3]; I.put(g, I.cast("baby", arms=((0.6, 0.6), (0.6, 0.6))), x - 0.34, y + 0.02, 0.62, a); self.fam2.append(R.mesh(g))
        # Zeitung: Peter haelt sie an den Kanten (reach = Kantenmitte + Handradius: nichts geht durchs Papier), Doris schaut ihm ueber die Schulter
        x, y, a = an["stuehle"][0]; x += 0.06; self.PM = Pm = I.place(x, y, 0, a); sn, cs = math.sin(PT), math.cos(PT)
        self.ZM = Pm @ np.array([[0, sn, cs, 0.45], [1, 0, 0, 0], [0, cs, -sn, 1.14], [0, 0, 0, 1.0]])                 # Blatt (xy) -> Welt: x quer, y nach oben (oben weiter weg)
        hand = lambda sy: (0.45 - 0.04 * sn, sy * (PW / 2 + 0.042), 1.14 - 0.04 * cs)
        fold = lambda X, Y: 0.03 * (1 - np.abs(X) / (PW / 2))
        self.paper_fam = []                                                          # Mikrobewegung; ab N: Peter beugt sich ueber das Blatt, Doris rueckt naeher (er erkennt sein Barometer)
        for i in range(N + 1):
            k = 0.0 if i < N else 1.0; g = Geo(); I.put(g, I.cast("peter", sit=True, reach=(hand(1), hand(-1)), lean=0.04 + 0.012 * sw(i) * (1 - k) + 0.07 * k, nod=0.30 + 0.03 * sw(i, 0.2) * (1 - k) + 0.10 * k), x, y, 0, a)
            I.put(g, I.cast("doris", arms=((0.5, 1.9), (0.2, 0.3)), lean=0.12 + 0.014 * sw(i, 0.35) * (1 - k) + 0.07 * k, nod=0.4 + 0.04 * sw(i, 0.5) * (1 - k) + 0.06 * k, turn=0.2), x - 0.55, y + 0.60, 0, a - 0.25)
            so = an["sofa"]; I.put(g, I.cast("frank", sit=True, seat=0.47, reach=((0.24, 0.11, 0.67), (0.24, -0.11, 0.67)), lean=0.12 + 0.014 * sw(i, 0.6), turn=-0.5 + 0.08 * sw(i, 0.1)), so[1][0], so[1][1] - 0.25, 0, so[1][2])
            I.put(g, I.cast("andreas", sit=True, seat=0.47, reach=((0.20, 0.09, 0.64), (0.20, -0.09, 0.64)), lean=0.05 + 0.014 * sw(i, 0.85), turn=-0.6 + 0.10 * sw(i, 0.45)), so[2][0], so[2][1] + 0.05, 0, so[2][2]); self.paper_fam.append(R.mesh(g))
        self.zeitung = R.mesh(druck(PW, PH, lambda U, V: zeitung_ton(U, V, True), 186, 138, woelb=fold))
        hl = lambda U, V: zeitung_ton(0.212 + (U - 0.5) * 0.258, 0.445 + (V - 0.5) * 0.41, True)
        self.z_baro = R.mesh(I.add(Geo(), druck(0.258 * PW, 0.41 * PH, hl, 96, 114), I.tr((0.212 - 0.5) * PW, (0.445 - 0.5) * PH, 0.03 * (1 - 0.576) - 0.006)))
        g = Geo(); I.put(g, I.cast("peter", kneel=True, lean=0.30, nod=0.2, reach=((0.40, 0.20, 0.46), (0.47, -0.04, 0.52))), 4.25, 3.9, 0, 0.0); I.put(g, I.cast("doris", arms=((0.5, 1.7), (0.5, 1.7)), nod=0.3), 3.6, 3.1, 0, 0.6)
        g.box((4.42, 3.42, 0.0), (4.64, 3.72, 0.05), (0.88, 0.86, 0.78)); I.put(g, I.paper(), 4.56, 3.60, 0.06, 0.5)            # Papierstapel (ein Block + ein Blatt, 1 cm Luft)
        I.put(g, I.cloth(0.7, 0.4, TAFF, 0.04, 6), 4.3, 4.15, 0.0, 0.3); self.burn = R.mesh(g)
        # ---- Dienstzimmer der Fahnder (allgemeines Modell)
        g = I.room(6.0, 4.6, wall=(0.44, 0.47, 0.44), floor=(0.30, 0.26, 0.22), pattern=None, window=("n", 5.0, 1.2), door=("w", 3.6))
        I.put(g, I.table(1.9, 0.95, 0.75, I.WOOD_D), DX, DY)
        for x in (0.5, 1.15, 1.8):                                                    # Aktenschraenke
            g.box((x - 0.3, 4.05, 0), (x + 0.3, 4.58, 1.5), (0.36, 0.40, 0.38))
            for z in (0.1, 0.57, 1.04): g.box((x - 0.26, 4.03, z), (x + 0.26, 4.05, z + 0.40), (0.42, 0.46, 0.44)); g.box((x - 0.07, 4.015, z + 0.26), (x + 0.07, 4.03, z + 0.29), (0.7, 0.7, 0.68))
        g.box((2.5, 4.57, 0.95), (4.2, 4.59, 2.15), (0.16, 0.20, 0.24)); g.box((2.5, 4.555, 0.93), (4.2, 4.57, 0.95), I.WOOD_D)                 # Wandkarte mit Nadeln und Faeden
        pins = [(2.5 + rng.uniform(0.15, 1.55), 0.95 + rng.uniform(0.15, 1.05)) for _ in range(12)]
        for x, z in pins: g.sphere((x, 4.56, z), 0.028, (0.9, 0.25, 0.2), 1.0, 8, 6)                                   # nur Nadeln (duenne Faeden flimmerten)
        g.revolve([(0.0, 0.0), (0.09, 0.0), (0.08, 0.02), (0.012, 0.03), (0.012, 0.30)], 10, (0.2, 0.2, 0.22), center=(DX + 0.72, DY + 0.30, DZ)); g.revolve([(0.13, 0.26), (0.05, 0.36)], 12, (0.25, 0.36, 0.30), 0.3, center=(DX + 0.66, DY + 0.26, DZ)); g.sphere((DX + 0.66, DY + 0.26, DZ + 0.27), 0.035, (0.72, 0.86, 1.0), 4.0, 8, 6)
        g.box((DX - 0.56, DY + 0.16, DZ), (DX - 0.31, DY + 0.36, DZ + 0.09), (0.10, 0.10, 0.11)); g.box((DX - 0.58, DY + 0.22, DZ + 0.09), (DX - 0.29, DY + 0.30, DZ + 0.13), (0.10, 0.10, 0.11))    # Telefon
        g.box((DX - 0.83, DY + 0.12, DZ), (DX - 0.61, DY + 0.42, DZ + 0.035), (0.86, 0.84, 0.76))                       # Aktenstapel als ein Block
        I.put(g, I.chair(I.WOOD_D), DX, DY + 0.75, 0, -math.pi / 2); I.put(g, I.lamp_ceiling(col=(0.66, 0.82, 1.0)), 3.0, 2.0)
        suit = lambda c, **kw: I.figur(1.78, coat=c, legs=(0.18, 0.18, 0.20), hair=(0.18, 0.15, 0.12), **kw)
        I.put(g, suit((0.30, 0.31, 0.34), sit=True, reach=((0.34, 0.17, DZ + 0.05), (0.34, -0.17, DZ + 0.05)), lean=0.14, nod=0.35), DX, DY + 0.70, 0, -math.pi / 2)
        I.put(g, suit((0.36, 0.33, 0.28), reach=(I.lokal((DX - 0.72, DY + 0.30, DZ + 0.085), DX - 0.95, DY + 0.80, 0, -0.9), None), arms=((0.2, 0.3), (0.2, 0.3)), lean=0.22, nod=0.3), DX - 0.95, DY + 0.80, 0, -0.9); I.put(g, coat_man(arms=((0.2, 0.3), (0.2, 0.3)), turn=0.4), 1.3, 2.9, 0, -0.3)
        self.office = R.mesh(g)
        # Fundstuecke auf dem Schreibtisch (Ursprung = Tischmitte auf der Platte)
        self.M_d = I.tr(DX, DY - 0.12, DZ); self.fab = R.mesh(I.put(Geo(), I.cloth(0.34, 0.24, TAFF, 0.012, 7, 14, 8), -0.78, 0.0, 0.0))
        g = Geo(); XP = -0.36; g.box((XP - 0.02, -0.035, 0.0), (XP + 0.06, 0.035, 0.018), (0.86, 0.86, 0.82)); g.box((XP - 0.06, -0.035, 0.0), (XP - 0.02, 0.035, 0.018), (0.20, 0.42, 0.66))   # zwei Teile stumpf aneinander
        for k in range(3): g.box((XP - 0.005, 0.014 - 0.014 * k, 0.010), (XP + 0.05 - 0.01 * k, 0.020 - 0.014 * k, 0.0215), (0.3, 0.3, 0.34))
        sub = Geo(); sub.box((-0.05, -0.028, 0.0), (0.05, 0.028, 0.003), (0.70, 0.72, 0.76))
        for i in range(5):
            for j in range(2): sub.revolve([(0.0, 0.007), (0.006, 0.006), (0.0075, 0.003)], 10, (0.95, 0.95, 0.92), center=(-0.036 + 0.018 * i, -0.012 + 0.024 * j, 0), smooth=True)
        add(g, rot(sub, XP + 0.10, -0.075, 0.0, 0.5)); self.pill = R.mesh(g); self.XP = XP
        brass = (0.72, 0.58, 0.28); steel = (0.72, 0.74, 0.78); self.ox = ox = [0.02, 0.21, 0.40]; oy = -0.035
        g = Geo(); g.revolve([(0.0, 0.0), (0.062, 0.0), (0.062, 0.026), (0.052, 0.030)], 28, brass, center=(ox[0], oy, 0.005), smooth=False)
        g.revolve([(0.0, 0.030), (0.052, 0.030)], 28, (0.66, 0.64, 0.56), center=(ox[0], oy, 0.005), smooth=False)                     # Zifferblatt schliesst buendig an den Rand an (nichts aufgelegt)
        for a in np.linspace(0.5, 2.64, 9): g.box((ox[0] + 0.040 * math.cos(a) - 0.002, oy + 0.040 * math.sin(a) - 0.002, 0.030), (ox[0] + 0.040 * math.cos(a) + 0.002, oy + 0.040 * math.sin(a) + 0.002, 0.0385), (0.15, 0.15, 0.17))
        sub = Geo(); sub.box((0.0, -0.0018, -0.006), (0.042, 0.0018, 0.004), (0.12, 0.12, 0.14)); add(g, rot(sub, ox[0], oy, 0.0375, 1.9)); self.baro = R.mesh(g)
        sub = Geo(); sub.box((-0.045, -0.011, 0.0), (0.045, 0.011, 0.012), (0.50, 0.16, 0.12)); sub.box((0.040, -0.009, 0.004), (0.050, 0.009, 0.008), steel)
        sub.tris(np.array([[(0.045, -0.008, 0.007), (0.115, -0.002, 0.007), (0.045, 0.008, 0.007)]]), steel); self.knife = R.mesh(rot(sub, ox[1] - 0.03, oy, 0.005, 0.35))
        sub = Geo()
        for sgn in (-1, 1):
            arm = Geo(); arm.box((-0.085, -0.006, 0.0), (0.0, 0.006, 0.008), (0.62, 0.14, 0.12)); arm.box((0.0, -0.006, 0.0), (0.035, 0.006, 0.008), steel); arm.box((0.035, -0.006, 0.0), (0.075, 0.003, 0.008), steel)
            d = arm.data(); d[:, 1] *= sgn; a2 = Geo(); a2.p.append(d[:, :3]); a2.n.append(d[:, 3:6] * np.array([1, sgn, 1], np.float32)); a2.c.append(d[:, 6:9]); a2.e.append(d[:, 9])
            add(sub, rot(a2, 0.0, 0.0, 0.004 * (sgn > 0), sgn * 0.16))
        sub.revolve([(0.0, 0.0), (0.007, 0.0), (0.007, 0.014), (0.0, 0.014)], 10, (0.3, 0.3, 0.33), center=(0.012, 0, 0), smooth=False); self.pliers = R.mesh(rot(sub, ox[2], oy, 0.005, 0.9))
        # Zeitungsseite auf dem Schreibtisch: EINE Flaeche mit Tonwerten, 8 mm ueber der Platte; die Fundstuecke liegen auf den Bildfeldern
        self.page = R.mesh(I.add(Geo(), druck(0.66, 0.46, lambda U, V: zeitung_ton(U, V, False), 132, 92), I.tr(ox[1], 0.0, 0.008))); self.M_o = self.M_d @ I.tr(0, 0, 0.006)
        # ---- Rueckblende: Ladentheke in Leipzig, einer fuellt den Scheck aus (allgemeines Modell; der Name nur als unleserliche Striche)
        g = Geo(); wd = (0.44, 0.30, 0.18); g.quads([[(XS - 40, -40, 0), (XS + 40, -40, 0), (XS + 40, 40, 0), (XS - 40, 40, 0)]], (0.30, 0.25, 0.20))
        g.box((XS - 4.2, 2.3, 0.0), (XS + 4.2, 2.5, 3.0), (0.56, 0.52, 0.42))                                                   # Rueckwand
        I.rbox(g, (XS - 1.6, 0.0, 0.0), (XS + 1.6, 0.70, CH - 0.04), wd, 0.02); I.rbox(g, (XS - 1.66, -0.05, CH - 0.04), (XS + 1.66, 0.75, CH), tuple(c * 1.25 for c in wd), 0.012)
        rs = np.random.default_rng(7); bolts = [TAFF, (0.24, 0.36, 0.50), (0.70, 0.62, 0.44), (0.30, 0.42, 0.30), (0.56, 0.22, 0.20), (0.74, 0.58, 0.20), (0.36, 0.30, 0.40)]
        for zr in (0.45, 1.05, 1.65, 2.25):                                                                                # Regal mit Stoffballen
            g.box((XS - 3.4, 1.86, zr - 0.05), (XS + 3.4, 2.30, zr), wd)
            xb = XS - 3.3
            while xb < XS + 3.0:
                r_ = rs.uniform(0.09, 0.13); c_ = bolts[rs.integers(len(bolts))]; I.capsule(g, (xb + r_, 1.92, zr + r_), (xb + r_, 2.26, zr + r_), r_, r_, tuple(k * rs.uniform(0.85, 1.1) for k in c_), 12); xb += 2 * r_ + rs.uniform(0.02, 0.2)
        for xr in (XS - 3.45, XS + 3.45): g.box((xr - 0.05, 1.86, 0.0), (xr + 0.05, 2.30, 2.75), wd)
        I.rbox(g, (XS - 1.35, 0.22, CH), (XS - 0.95, 0.60, CH + 0.26), (0.22, 0.24, 0.26), 0.02); I.rbox(g, (XS - 1.32, 0.40, CH + 0.26), (XS - 0.98, 0.58, CH + 0.40), (0.26, 0.28, 0.30), 0.02)   # Kasse
        I.put(g, I.cloth(0.9, 0.5, TAFF, 0.02, 9, 16, 8), XS + 0.55, 0.40, CH, 0.05); I.capsule(g, (XS + 1.42, 0.12, CH + 0.11), (XS + 1.42, 0.62, CH + 0.11), 0.11, 0.11, TAFF, 14)
        I.put(g, I.lamp_ceiling(z=3.0, col=(1.0, 0.80, 0.48), drop=0.9), XS + 0.1, 0.2)
        px_, py_, pa = XS + 0.10, -0.36, math.pi / 2; self.CQ = (XS + 0.03, 0.20)                                                # Scheck: Mitte auf der Theke
        f = I.cast("peter", lean=0.30, nod=0.42, reach=(I.lokal((XS - 0.17, 0.10, CH + 0.05), px_, py_, 0, pa), I.lokal((XS + 0.185, 0.165, CH + 0.06), px_, py_, 0, pa)))
        hr = (I.place(px_, py_, 0, pa) @ np.append(f.hands[1], 1.0))[:3]; I.put(g, f, px_, py_, 0, pa)
        I.limb(g, (hr[0] + 0.02, hr[1] + 0.02, hr[2] + 0.09), (XS + 0.125, 0.172, CH + 0.012), 0.006, 0.003, (0.10, 0.12, 0.30), 8)   # Stift
        I.put(g, I.cast("guenter", arms=((0.15, 0.3), (0.15, 0.3)), nod=0.25, turn=0.5), XS + 0.82, -0.50, 0, math.pi / 2 + 0.25)
        I.put(g, I.figur(1.66, coat=(0.80, 0.78, 0.70), legs=(0.22, 0.20, 0.22), hair=(0.30, 0.20, 0.12), skirt=1, style="dutt", reach=((0.36, 0.16, CH + 0.05), (0.36, -0.16, CH + 0.05)), nod=0.3), XS + 0.25, 1.12, 0, -math.pi / 2)
        self.shop = R.mesh(g)
        def scheck(U, V):
            B = [(0.04, 0.74, 0.40, 0.90, (0.30, 0.36, 0.50)), (0.66, 0.70, 0.96, 0.90, (0.93, 0.93, 0.88)), (0.06, 0.50, 0.94, 0.535, (0.42, 0.44, 0.50)), (0.06, 0.30, 0.60, 0.335, (0.42, 0.44, 0.50)), (0.52, 0.10, 0.94, 0.135, (0.42, 0.44, 0.50))]
            return felder(U, V, (0.78, 0.84, 0.80), B)
        cx, cy = self.CQ; self.cheque = R.mesh(I.add(Geo(), druck(0.22, 0.105, scheck, 56, 28), I.tr(cx, cy, CH + 0.008)))
        g = Geo(); u = np.linspace(0, 1, 34); sx = cx + 0.008 + 0.082 * u; sy = cy - 0.036 + 0.006 * np.sin(u * 37.0) * (0.5 + 0.5 * np.sin(u * 9.0 + 1.0)) + 0.002 * np.sin(u * 5.0)   # Unterschrift: nur Kringel
        for k in range(33): I.limb(g, (sx[k], sy[k], CH + 0.0095), (sx[k + 1], sy[k + 1], CH + 0.0095), 0.0011, 0.0011, (0.10, 0.12, 0.34), 5)
        u = np.linspace(0, 1, 26); sx = cx - 0.095 + 0.105 * u; sy = cy - 0.012 + 0.005 * np.sin(u * 29.0) * (0.5 + 0.5 * np.cos(u * 7.0))                                   # Namenszeile
        for k in range(25): I.limb(g, (sx[k], sy[k], CH + 0.0095), (sx[k + 1], sy[k + 1], CH + 0.0095), 0.0011, 0.0011, (0.10, 0.12, 0.34), 5)
        self.strokes = R.mesh(g)
        # ---- Rezepte (Sinnbild)
        g = Geo(); g.quads([[(XG - 900, -900, -0.01), (XG + 900, -900, -0.01), (XG + 900, 900, -0.01), (XG - 900, 900, -0.01)]], (0.10, 0.13, 0.22)); self.floor = R.mesh(g)
        g = I.add(Geo(), druck(0.84, 0.56, lambda U, V: felder(U, V, (0.80, 0.82, 0.86), [(0.10, 0.70, 0.62, 0.82, (0.35, 0.38, 0.45)), (0.10, 0.44, 0.86, 0.52, (0.45, 0.48, 0.55))]), 7, 9), I.tr(0, 0, 0.03))   # Karte = eine Flaeche
        ix, iy = np.meshgrid(np.arange(NX), np.arange(NY)); self.cx = (XG - NX / 2 + ix.ravel() + 0.5).astype(np.float32); self.cy = ((iy.ravel() - NY / 2 + 0.5) * 0.7).astype(np.float32)
        self.cards = R.mesh(g, np.zeros((NX * NY, 7), np.float32)); self.jit = rng.uniform(0.85, 1.05, NX * NY).astype(np.float32)
        self.one = int(np.argmin(np.abs(self.cx - (XG + 0.36 * NX)) + np.abs(self.cy - 6.0)))
        # ---- vor dem Haus: der Wagen wird verkauft (allgemeines Haus, Front nach -y)
        g = Geo(); g.quads([[(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)]], (0.12, 0.15, 0.14)); g.quads([[(-80, -16.5, 0.01), (80, -16.5, 0.01), (80, -10.5, 0.01), (-80, -10.5, 0.01)]], (0.20, 0.20, 0.22))
        I.put(g, I.house(garage=True, lit=((0, 0), (1, 1))), 0, 0, 0, 0, 1.25)
        for x, sc_ in ((-21, 1.15), (24, 1.3), (-40, 1.2)): I.put(g, I.house(col=(0.44, 0.42, 0.38), lit=()), x, 1.5, 0, 0, sc_)
        for x, y, s_ in ((-9, -3, 8), (-12, 6, 12), (15, 7, 11)): I.put(g, tree_geo(), x, y, 0, 0, s_)
        g.revolve([(0.07, 0.0), (0.05, 4.6)], 8, (0.3, 0.3, 0.32), center=(2.0, -10.9, 0)); g.sphere((2.0, -10.9, 4.75), 0.22, (1.0, 0.85, 0.55), 3.0, 8, 6)
        I.put(g, I.cast("peter", arms=((0.15, 0.3), (0.15, 0.3)), nod=0.1, turn=-0.5), 6.2, -9.9, 0, -0.9)                    # steht am Bordstein und sieht dem Wagen nach
        self.street = R.mesh(g); self.auto = R.mesh(orte.gespann(haenger=False, people=1)); self.beam = R.mesh(I.beams())   # der Kaeufer sitzt schon am Steuer

    def cam(self, ta):
        K = self.K; px, py, hp = orte.PN[0], orte.PN[1], K.hp; L = self.land; LP = orte.LEIPZIG; mx, my = (L[0] + LP[0]) / 2, (L[1] + LP[1]) / 2; an = self.an; hs = K.H["s"]
        dk = lambda x, y, dist, az, el: (DX + x, DY - 0.12 + y, DZ + 0.02, dist, az, el)
        zc = (self.ZM @ np.array([0, 0, 0, 1.0]))[:3]; cq = self.CQ; m2 = self.an2["mitte"]; ma = self.an2["maschine"]
        Kk = [(A0, (3.0, 2.0, 1.0, 8.6, -24, 20)), (C_OFF, (3.1, 2.0, 1.0, 7.8, -40, 18)),
              (C_OFF, (3.0, 2.3, 1.0, 8.6, -24, 22)), (C_SEWA, (3.0, 2.3, 1.0, 7.4, -36, 19)),
              (C_SEWA, (m2[0], m2[1], 1.0, 6.6, -30, 19)), (C_NOOSE1, (m2[0] - 0.1, m2[1] + 0.1, 0.95, 5.2, -48, 15)),
              (C_NOOSE1, (px + 20000, py + 20000, 0, 205000, 0, 56)), (C_FAB, (px + 20000, py + 20000, 0, 195000, 0, 55)),
              (C_FAB, dk(-0.6, 0.0, 1.5, -30, 34)), (C_MAP, dk(-0.62, 0.0, 0.95, -14, 40)),
              (C_MAP, (L[0], L[1] + 3000, 500, 20000, 0, 42)), (1083.9, (L[0], L[1] + 8000, 300, 42000, 0, 46)), (1088.6, (mx, my + 5000, 0, 330000, 0, 58)), (C_SHOP, (mx, my + 9000, 0, 345000, 3, 60)),
              (C_SHOP, look((XS - 2.5, -1.7, 1.95), (XS + 0.15, 0.25, 1.08), 34)), (1092.3, look((XS - 0.40, 0.50, 1.40), (cq[0] + 0.01, cq[1] - 0.02, CH), 34)), (C_PILL, look((XS - 0.34, 0.50, 1.34), (cq[0] + 0.01, cq[1] - 0.02, CH), 34)),
              (C_PILL, dk(-0.3, -0.03, 1.3, -34, 32)), (C_REG, dk(-0.31, -0.03, 0.62, -10, 40)),
              (C_REG, (px + 20000, py + 20000, 0, 195000, 0, 55)), (C_GRID, (px + 14000, py + 12000, 0, 165000, 0, 54)),
              (C_GRID, (XG - 10, 0, 0, 40, -14, 33)), (C_OBJ, (XG + 16, 3, 0, 50, 4, 40)),
              (C_OBJ, dk(0.21, -0.03, 1.25, -26, 30)), (1117.6, dk(0.21, -0.03, 0.88, 8, 36)), (1121.2, dk(0.21, 0.0, 1.22, 4, 60)), (C_NOOSE3, dk(0.21, 0.0, 1.15, 0, 62)),   # eine Fahrt: von den Fundstuecken hinauf auf die Zeitungsseite
              (C_NOOSE3, (px + 14000, py + 12000, 0, 165000, 0, 54)), (C_SEWB, (px + 3000, py + 2500, 0, 82000, 0, 52)),
              (C_SEWB, (ma[0] - 0.1, ma[1] - 0.45, 1.05, 4.6, -64, 13)), (C_HOME, (ma[0] - 0.1, ma[1] - 0.5, 1.10, 3.7, -54, 11)),
              (C_HOME, (3.5, 1.9, 1.05, 7.2, -30, 17)), (C_READ, (3.6, 1.8, 1.08, 5.6, -46, 15)),
              (C_READ, look((self.PM[0, 3] - 0.50, self.PM[1, 3] - 0.56, 1.78), zc, 30)), (C_BURN, look((self.PM[0, 3] - 0.38, self.PM[1, 3] - 0.52, 1.70), zc, 30)),
              (C_BURN, (4.5, 3.6, 0.7, 5.6, -12, 30)), (C_CAR, (4.6, 3.7, 0.65, 4.6, -26, 25)),
              (C_CAR, look((15.5, -20.5, 2.6), (7.0, -11.5, 1.2))), (C_END, look((14.5, -20.0, 2.3), (7.6, -11.8, 1.2))),
              (C_END, (px + 20000, py + 30000, 0, 230000, 0, 54)), (1145.9, (px + 14000, py + 24000, 0, 205000, 0, 54)), (1148.3, (hs[0], hs[1], hs[2], 5000, 10, 40)), (1149.8, (hs[0], hs[1], hs[2], 520, 22, 31)), (A1, (hs[0], hs[1], hs[2], 470, 24, 30))]
        return campath(Kk, ta)

    def frame(self, t):
        return blende(self, t, A0, CUTS)

    def schlinge(self, cam, ta, a=1.0, to=1.0):
        """Suchgebiet als gestrichelter Ring: zieht sich in drei Schritten zusammen (aufs Wort), am Ende um das Haus. -> (Mitte x, y, Radius)"""
        R = self.R; S = self.S_key; v = list(S[0])
        for (t0, t1), s0, s1 in zip(((1101.4, 1105.2), (1124.2, 1127.3), (1144.4, 1148.4)), S[:-1], S[1:]):
            u = ramp(ta, t0, t1)
            if u > 0: v = [mix(s0[0], s1[0], u), mix(s0[1], s1[1], u), math.exp(mix(math.log(s0[2]), math.log(s1[2]), u))]
        if a > 0.003 and to > 0:
            M = np.diag([v[2], v[2], 1.0, 1.0]); M[:3, 3] = (v[0], v[1], 700.0)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes()); R.line(self.L_loop, SU, 3.6, a, 1.45, to=to, dash=2 * math.pi / 132, depth=False); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        return v

    def fahndung(self, cam, ta, o, num, P):
        """Karte der Fahndung (drei Einstellungen): Schlinge + Spurlinien von Leipzig, Gera und dem Landeplatz (Sinnbild, gekennzeichnet)."""
        R, K, U = self.R, self.K, self.U; d = cam.dist; L = self.land; LP, GE = orte.LEIPZIG, orte.GERA
        k = 0 if ta < C_FAB else 1 if ta < C_GRID else 2; t0, t1 = ((C_NOOSE1, C_FAB), (C_REG, C_GRID), (C_NOOSE3, C_SEWB))[k]
        K.town(cam, 0.22, (0.0, 0.0)); U.draw(cam, ta=ta, tint=0.11)
        cx, cy, r = self.schlinge(cam, ta, 0.95, to=ramp(ta, C_NOOSE1 + 0.25, C_NOOSE1 + 1.7))
        f = (0.0, 0.0, 0.0) if k == 0 else (0.42 * ramp(ta, C_REG + 0.1, C_REG + 1.2), 0.42 * ramp(ta, 1103.0, 1104.8), 0.0) if k == 1 else tuple(0.42 * b + (0.80 - 0.42 * b) * ramp(ta, 1124.2, 1127.3) for b in (1, 1, 0))
        for Lt, fi in zip(self.L_tr, f): R.line(Lt, SU, 2.6, 0.9, 1.3, to=fi, dash=d / 85.0, depth=False)
        D = [[L[0], L[1], L[2] + 40, d / 150.0, 1.0, 0.4, 0.3]]
        if k >= 1: D += [[LP[0], LP[1], 150.0, d / 150.0, 0.95, 0.45, 0.55], [GE[0], GE[1], 300.0, d / 150.0 * ramp(ta, 1103.0, 1103.6), 0.95, 0.45, 0.55]]
        K.dots(D); a = P(t0 + 0.3, t1 + 0.6)
        U.labels(o, cam, 0.85, big=("Pößneck",), only=("Leipzig", "Gera") if k else ("Leipzig",))
        q = (cx + r * math.cos(2.45), cy + r * math.sin(2.45), 700.0)
        o.tag(q, "SEARCH AREA", a * ramp(ta, C_NOOSE1 + 1.2, C_NOOSE1 + 1.8), -70, -50, 22, SU8, sub="symbolic · size and position assumed")
        if k == 0: o.tag((L[0], L[1], L[2] + 40), "LANDING SITE", a, 110, 60, 22, RED)
        else:
            num("TRAIL %d OF 3" % (k + 1), a)
            o.tag((LP[0], LP[1], 300.0), "THE FABRIC", a, 70, -50, 22, TEXT); o.tag((GE[0], GE[1], 300.0), "THE PRESCRIPTIONS", a * ramp(ta, 1103.0, 1103.6), 70, 44, 22, TEXT)
            if k == 2: o.tag((L[0], L[1], 300.0), "BAROMETER · KNIFE · PLIERS", a, 70, 50, 22, TEXT)
        o.note("Symbolic: how far the search reached is not documented here – ring and lines (Leipzig, the district town of Gera, the landing site) are illustrative · today's map", P(t0 + 0.4, t1 + 0.6, 0.4, 0.4))

    def bild(self, ta):
        R, K, U = self.R, self.K, self.U; t = ta - A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, col=TEXT_DIM, size=24):                                         # nur Benennungen (Ort, Zeit), klein
            o.text((X, Y), s, "Inter-Bold.otf", size, col, a, "l", 3.0)
        def num(s, a):
            o.text((W - 96, 92), s, "Inter-Bold.otf", 24, AMBER, a, "r", 3.0)
        fade = min(ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1))
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        def end(thr=0.85):
            R.shadow(None); return R.end(o.im if o.used else None, bloom=1.0, thr=thr, fade=fade)
        an = self.an; R.hide = 0.0; R.shadow(None)

        noose = C_NOOSE1 <= ta < C_FAB or C_REG <= ta < C_GRID or C_NOOSE3 <= ta < C_SEWB
        if C_MAP <= ta < C_SHOP or ta >= C_END or noose:                              # ---- Karten (ohne Staedtelichter)
            R.env.update(NIGHT_ENV); R.lights = []; R.begin(cam); K.ground()
            if noose: self.fahndung(cam, ta, o, num, P)
            elif ta < C_SHOP:
                K.town(cam); U.draw(cam, ta=ta, tint=0.11); L = self.land; LP = orte.LEIPZIG
                self.schlinge(cam, ta, 0.7 * ramp(d, 70000.0, 160000.0))
                R.line(self.L_lpz, SU, 3.4, 1.0, 1.5, to=ramp(ta, 1083.9, 1088.7), dash=d / 85.0, depth=False)
                K.dots([[L[0], L[1], L[2] + 40, d / 120.0, 1.0, 0.4, 0.3], [LP[0], LP[1], 150.0, d / 110.0 * ramp(ta, 1088.2, 1088.9), 1.0, 0.7, 0.3]]); U.labels(o, cam, 0.85, skip=("Leipzig",))
                num("TRAIL 1 OF 3", P(C_MAP + 0.4, C_SHOP - 0.4))
                o.tag((L[0], L[1], L[2] + 40), "LANDING SITE", P(C_MAP + 0.5, C_SHOP - 0.4), 110, 60, 22, RED)
                o.tag((LP[0], LP[1], 150.0), "LEIPZIG", P(1088.2, C_SHOP - 0.4), 100, -60, 30, AMBER, sub="160 km north (as told)")
                o.note("Straight line from the approximate landing site to Leipzig is about %d km; “160 km” is the figure given in the narration · today's map" % round(self.d_lpz), P(C_MAP + 0.6, C_SHOP - 0.5, 0.4, 0.4))
            else:
                hot = ramp(ta, 1147.6, 1149.6); K.town(cam, 0.22, (hot, 0.0)); U.draw(cam, ta=ta, tint=0.11)
                self.schlinge(cam, ta, 0.9 * (1 - ramp(ta, 1148.3, 1149.2)))
                for i, Lt in enumerate(self.L_tr): R.line(Lt, SU, 3.0, 1.0, 1.5, to=0.80 + 0.10 * ramp(ta, C_END + 0.3 + 0.3 * i, 1146.0) + 0.10 * ramp(ta, 1147.2, 1148.8), dash=d / 85.0, depth=False)
                hs = K.H["s"]; pu = 0.8 + 0.2 * math.sin(ta * 3.0); K.dots([[hs[0], hs[1], hs[2] + 16, max(d / 110.0, 2.6) * hot, 1.0, 0.25 * pu, 0.18 * pu]], 2.0)
                U.labels(o, cam, 0.85 * ramp(d, 4000, 12000), big=("Pößneck",))
                q = lambda p: (p[0], p[1], 300.0)
                for p_, s_, t0 in ((orte.LEIPZIG, "THE FABRIC", C_END + 0.5), (orte.GERA, "THE PRESCRIPTIONS", C_END + 1.0), (self.land, "BAROMETER · KNIFE · PLIERS", C_END + 1.5)): o.tag(q(p_), s_, P(t0, 1146.4), 70, -50, 22, TEXT)
                o.note("Symbolic ring and lines (Leipzig, the district town of Gera, the landing site) – the search area is assumed · the house is chosen at random – not the real address · today's map", P(C_END + 0.5, A1 - 0.3, 0.4, 0.3))
            return end(0.75)
        if C_SHOP <= ta < C_PILL:                                                     # ---- Rueckblende: der Scheck an der Ladentheke
            R.env.update(IN_ENV); R.lights = [((XS + 0.1, 0.2, 2.05), 9.0, tuple(0.85 * c for c in orte.WARM)), ((XS + 2.5, -2.5, 2.2), 9.0, (0.42, 0.34, 0.24)), ((XS - 2.5, -1.5, 2.0), 8.0, (0.30, 0.26, 0.20))]
            R.shadow((XS + 0.1, 0.2, 2.05), [self.shop], soft=0.05); R.begin(cam, fog=0.0, sky=0.0, innen=True); R.draw(self.shop); R.draw(self.cheque)
            gl = pulse(ta, 1092.2, C_PILL + 1, 0.5, 0.5); R.draw(self.strokes, emis=1.0 + 5.0 * gl, tint=(1.0, 0.62, 0.18, gl), glow=tuple(c * 0.9 * gl for c in AM))
            head("LEIPZIG · EARLIER", P(C_SHOP + 0.3, C_PILL - 0.3))
            o.note("Flashback · shop, cheque and figures are generic models – not the real place or people; the name is deliberately not shown", P(C_SHOP + 0.3, C_PILL - 0.3, 0.3, 0.3))
            im = end().astype(np.float32); gy_ = im @ np.array([0.30, 0.59, 0.11], np.float32)                                    # Rueckblende: entsaettigt, warm getoent
            return np.clip(im * 0.45 + gy_[..., None] * np.array([0.60, 0.54, 0.44], np.float32), 0, 255).astype(np.uint8)
        if C_SEWA <= ta < C_NOOSE1 or C_SEWB <= ta < C_HOME:                          # ---- die Gejagten: Guenter an der Naehmaschine (warmes Licht)
            an2 = self.an2; zwei = ta >= C_SEWB; up = ramp(ta, 1128.9, 1129.9) if zwei else 0.0; mx, my, mz = an2["maschine"]
            gm = self.gu_up[int(round(up * 11))] if up > 0 else self.gu_sew[int((ta - 1128.9) / 3.2 * 24) % 24]
            R.env.update(IN_ENV); orte.licht(R, an2, [self.attic, gm]); R.begin(cam, fog=0.0, innen=True); R.draw(self.attic); R.draw(gm, glow=G(C_SEWA + 0.3, C_NOOSE1, 0.10))
            run = 1.0 - ramp(ta, 1128.6, 1128.9) if zwei else 1.0                         # er haelt inne: die Nadel bleibt oben stehen
            Mn = np.eye(4); Mn[:3, 3] = (mx + 0.155, my, 0.795 + 0.012 * (1 + math.sin(ta * 55.0)) * run + 0.024 * (1 - run)); R.draw(self.needle, Mn)
            if not zwei: o.tag(self.kg, "GÜNTER", P(C_SEWA + 0.4, C_NOOSE1 - 0.3), -150, -80, 24, TEXT)
            o.note("Attic, sewing machine and figure are generic models – not the real room or person · fabric colour assumed", P((C_SEWB if zwei else C_SEWA) + 0.4, (C_HOME if zwei else C_NOOSE1) - 0.3, 0.4, 0.3))
            return end()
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
            o.text((W / 2, 880), "800,000", "InterDisplay-Bold.otf", 96, AMBER, P(1105.8, C_OBJ - 0.4), "m", 2.0)
            o.text((W / 2, 984), "PRESCRIPTIONS", "Inter-Bold.otf", 24, TEXT_DIM, P(1105.8, C_OBJ - 0.4), "m", 4.0)
            o.note("Symbolic: each card stands for many prescriptions", P(C_GRID + 0.6, C_OBJ - 0.5, 0.4, 0.4))
            return end()
        if C_CAR <= ta < C_END:                                                       # ---- der Wagen wird verkauft: der Kaeufer faehrt ihn weg
            R.env.update(NIGHT_ENV); R.lights = [((6.5, -11.5, 3.0), 12.0, (0.95, 0.82, 0.6)), ((2.0, -10.9, 4.4), 13.0, (0.9, 0.78, 0.55))]
            cx_ = 6.8 + 0.5 * 1.9 * max(0.0, ta - 1140.4) ** 2; M = I.place(cx_, -14.9, 0, 0.0)                                   # rechte Fahrspur, faehrt in Blickrichtung an
            R.begin(cam, fog=0.004); R.draw(self.street); I.schatten(R, cam, [(6.2, -9.9, 0.02, 0.40), (cx_, -14.9, 0.02, 2.4, 1.1, 0.0)], 0.5)
            R.draw(self.auto, M); R.draw(self.beam, M, alpha=0.12, lit=0)
            o.note("Symbolic scene: house, car and figures are generic models – not the real address or people", P(C_CAR + 0.3, C_END - 0.4, 0.3, 0.3))
            return end()
        R.env.update(IN_ENV)
        if ta < C_OFF or C_HOME <= ta < C_CAR:                                        # ---- Wohnzimmer der ersten Familie
            fire = 0.8 + 0.2 * math.sin(ta * 17) * math.sin(ta * 5.3); burn = ta >= C_BURN
            if ta < C_OFF:
                il = int((ta - A0) / T_LEB * N_LEB) % N_LEB; f1, f2 = self.fam1[il], self.fam2[il]
                orte.licht(R, an, [self.wz, f1, f2]); R.begin(cam, fog=0.0, innen=True); R.draw(self.wz)
                R.draw(f1); R.draw(f2, glow=G(A0 + 0.5, C_OFF, 0.30))
                pass                                                                    # kein Zeitstrahl mehr (Rueckmeldung 7): 2,6 s reichen nicht, um drei Marken zu lesen; der Strahl stand eben in c13 und kommt bei der Zeitung (1119) wieder
            elif not burn:
                pf = self.paper_fam[N_LEB if ta >= C_READ else int((ta - C_HOME) / T_LEB * N_LEB) % N_LEB]
                orte.licht(R, an, [self.wz, pf, (self.zeitung, self.ZM)]); R.begin(cam, fog=0.0, innen=True); R.draw(self.wz)
                R.draw(pf); R.draw(self.zeitung, self.ZM)
                if ta >= C_READ: R.draw(self.z_baro, self.ZM, glow=G(1133.8, C_BURN + 1, 0.55), emis=1.0 + 0.6 * P(1133.8, C_BURN + 1))
                else: head("PÖSSNECK", P(C_HOME + 0.3, C_READ - 0.3))
            else:
                orte.licht(R, an, [self.wz, self.burn], kraft=0.6); R.lights = R.lights[:3] + [((4.72, 3.9, 0.5), 4.5, tuple(2.2 * fire * c for c in (1.0, 0.5, 0.2)))]
                R.begin(cam, fog=0.0, innen=True); R.draw(self.wz); R.draw(self.burn)
            o.note("Interior, newspaper and figures are generic models – not the real rooms, page or people", P(max(A0, C_HOME if ta > C_OFF else A0) + 0.5, (C_OFF if ta < C_OFF else C_CAR) - 0.4, 0.4, 0.4))
            return end()
        # ---------------------------------------------------------------- Dienstzimmer / Schreibtisch
        close = ta >= C_FAB; M = self.M_d; Mo = self.M_o
        # Licht der Jaeger: kuehl und blaeulich (Neonroehre, Tischlampe kaltweiss) – die Wohnzimmer und die Dachkammer bleiben warm (orte.licht)
        R.env.update(OFF_ENV)
        R.lights = [((3.0, 2.0, 1.75), 11.0, (0.24, 0.34, 0.50)), ((5.6, 0.4, 2.3), 10.0, (0.11, 0.17, 0.29)), ((2.1, 2.5, 2.35), 9.0, (0.08, 0.13, 0.22)), ((DX + 0.5, DY + 0.1, DZ + 0.45), 2.2, (0.08, 0.13, 0.20))]
        R.shadow((3.0, 2.0, 1.75), [self.office, (self.fab, M), (self.pill, M), (self.baro, Mo), (self.knife, Mo), (self.pliers, Mo)], soft=0.05)
        R.begin(cam, fog=0.0, innen=True); R.draw(self.office)
        R.draw(self.fab, M, glow=G(1076.6, C_MAP, 0.22)); R.draw(self.pill, M, glow=G(1096.4, C_GRID, 0.16))
        pg = ramp(ta, 1118.3, 1119.5)
        if pg > 0: R.draw(self.page, M, alpha=0.9999 * pg if pg < 1 else 1.0)
        for m, t0, t1, t2 in ((self.baro, 1114.8, 1116.1, 1124.0), (self.knife, 1116.2, 1117.1, 1125.8), (self.pliers, 1117.2, 1119.0, 1127.6)):          # Zeitung: die drei Stuecke leuchten zu den drei Fragen nacheinander auf
            R.draw(m, Mo, glow=tuple(max(a_, b_) for a_, b_ in zip(G(t0, t1, 0.3), G(t2, t2 + 1.7, 0.3))))
        W3 = lambda x, y, z=0.03: (DX + x, DY - 0.12 + y, DZ + z)
        if close and ta < C_MAP:
            num("TRAIL 1 OF 3", P(C_FAB + 0.3, C_MAP - 0.3)); o.tag(W3(-0.62, 0.0, 0.05), "TAFFETA", P(1078.0, C_MAP - 0.3), 80, -110, 22, TEXT)
        elif C_PILL <= ta < C_GRID:
            num("TRAIL 2 OF 3", P(C_PILL + 0.3, C_GRID - 0.3)); o.tag(W3(self.XP, 0.0), "THYROID PILLS", P(1096.4, C_GRID - 0.3), 80, -110, 22, TEXT, sub="prescription only" if ta > 1098.6 else None)
        elif C_OBJ <= ta < C_HOME:
            num("TRAIL 3 OF 3", P(C_OBJ + 0.3, C_HOME - 0.3))
            for i, (tt, s_) in enumerate(((1114.8, "BAROMETER"), (1116.2, "POCKET KNIFE"), (1117.2, "PLIERS"))): o.tag(W3(self.ox[i], -0.035), s_, P(tt, C_PAPER - 0.6), (-70, 0, 70)[i] or 1, -110 - 30 * (i == 1), 22, TEXT)
            Z.geschichte(o, ta, C_PAPER + 0.1, 1123.7, bisher=[("flug2", "180 M SHORT", C_PAPER + 0.1), ("fund", "BALLOON FOUND", C_PAPER + 0.1)], jetzt=("zeitung", "THE FINDS IN THE NEWSPAPER"), fenster="sommer")
        o.note("Office, objects and newspaper page are generic models – not reproductions of the real items, the real page or real people", P(C_OFF + 0.5, C_NOOSE3 - 0.2, 0.4, 0.4) if ta < C_MAP or ta >= C_PILL else 0)
        R.shadow(None); im = R.end(o.im if o.used else None, bloom=0.45, thr=0.93, fade=fade).astype(np.float32)   # wenig Ueberstrahlung (das Papier soll Papier bleiben); leichte Kuehlung des ganzen Bildes (Jaeger kuehl, Gejagte warm)
        return np.clip(im * np.array([0.90, 0.98, 1.07], np.float32), 0, 255).astype(np.uint8)

if __name__ == "__main__":
    run(Spuren())
