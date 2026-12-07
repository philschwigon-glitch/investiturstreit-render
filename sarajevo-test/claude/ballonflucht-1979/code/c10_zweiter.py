"""Der zweite Ballon (12:37-14:22 der Aufnahme), Fassung 2 nach Rueckmeldung 2: Naehen in der Dachkammer (Motor an der
Maschine), Fahrt in den Wald, der Ballon steht, hebt aber nicht ab; Monate der Versuche (Karte, Fahrten); Streit im
Wohnzimmer, die zweite Familie geht; Verbrennen im Ofen; Peter allein; Gasflasche auf den Kopf; Ballon nur fuer vier.
Alle Nahszenen sind Sinnbilder (allgemeine Modelle, keine Portraets); Farbe des Tafts, Flaschenmodell, wer wo stand: angenommen.
Ort der Versuche ist nicht genau ueberliefert: die Fahrt auf der Karte zeigt nur die Richtung (im Bild so gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo
import innen as I, orte, umland

A0, A1 = 756.8, 862.2
C_DRIVE, C_CLEAR, C_MAP, C_ROOM, C_SKY, C_OUT, C_STOVE, C_TOWN, C_TWO, C_RIG, C_WHY, C_JET, C_FOUR = \
    765.6, 768.3, 790.2, 798.8, 811.4, 818.0, 821.4, 824.9, 827.8, 834.5, 846.0, 853.4, 857.3
T_ARGUE, T_ALONE = 803.0, 831.7                 # Wechsel der Haltung im Wohnzimmer (kurze Abblende)
CUTS = (C_DRIVE, C_CLEAR, C_MAP, C_ROOM, T_ARGUE, C_SKY, C_OUT, C_STOVE, C_TOWN, C_TWO, T_ALONE, C_RIG, C_WHY, C_JET, C_FOUR)
AM = (1.0, 0.62, 0.18)
SC = 0.8                                        # zweiter Ballon: 20 m ("20 metres of fabric") = Modell (25 m) x 0,8
TAFF = (0.62, 0.30, 0.22); TAFF2 = (0.70, 0.52, 0.24)      # Taft (Farben angenommen)
HZ = 2000.0
BX = 1.2                                        # Brennerrohr neben der Flasche
NIGHT_ENV = dict(sunDir=(0.3, -0.6, 0.74), sunCol=(0.50, 0.57, 0.76), skyCol=(0.17, 0.20, 0.29), gndCol=(0.05, 0.055, 0.07), stars=1.0)
MAP_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
ROOM_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.30, 0.34, 0.46), skyCol=(0.19, 0.21, 0.28), gndCol=(0.05, 0.05, 0.07), stars=1.0)

# ------------------------------------------------------------------------------------------------ gemeinsame Bausteine (auch c11)
def tree_geo():
    tg = Geo(); col = (0.085, 0.17, 0.145)
    tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
    tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
    return tg

def taff_envelope(gores=40):
    """Huelle des zweiten Ballons: Bahnen in zwei Toenen, Quernaehte, dunkler Saum an der Oeffnung, Scheitelkappe."""
    prof = mo.profile(); n = len(prof) - 1; cols = np.zeros((n, gores, 3), np.float32)
    for g in range(gores): cols[:, g] = (np.array(TAFF) if (g // 2) % 2 == 0 else np.array(TAFF2)) * (0.90 + 0.10 * (g % 2))
    for r in range(n):
        if r % 5 == 4: cols[r] *= 0.80                                              # Quernaht
    cols[0] *= 0.6; cols[-2:] *= 0.7
    emi = np.repeat((np.clip(1.25 - (prof[:-1, 1] - mo.MOUTH_Z) / mo.ENV_H, 0.25, 1.0))[:, None], gores, 1)
    return Geo().revolve(prof, gores, cols, emi)

def free(x, y, r0=30.0):
    """Baumfreie Flaeche: runde Lichtung und eine Wiese, die sich nach Sueden oeffnet (dort steht die Kamera in der Totalen)."""
    return math.hypot(x, y) < r0 or (-110 < y < 0 and abs(x) < 24 + 0.16 * abs(y))

def forest_stage(R, rng, n=4200, rmax=300.0, is_free=free, dense=None):
    """Boden als EIN Netz (Polargitter – keine deckungsgleichen Flaechen, kein Flimmern) und Baeume als Exemplare."""
    rs = list(np.arange(0, 150, 5.0)) + [150, 175, 200, 250, 300, 400, 600, 1000, 2500, 9000]; seg = 72
    cols = np.zeros((len(rs) - 1, seg, 3), np.float32)
    for i in range(len(rs) - 1):
        for j in range(seg):
            r = (rs[i] + rs[i + 1]) / 2; a = (j + 0.5) / seg * 2 * math.pi; x, y = r * math.cos(a), r * math.sin(a)
            k = 0.92 + 0.16 * rng.uniform()
            cols[i, j] = np.array((0.17, 0.25, 0.20) if is_free(x, y, 31.0) else (0.085, 0.12, 0.105)) * k
    ground = R.mesh(Geo().revolve([(r, 0.0) for r in rs], seg, cols, smooth=False))
    inst = []; n2, r2 = dense if dense else (0, 1.0)                               # dense = (Anzahl, Radius): dichter Wald um die Mitte
    while len(inst) < n + n2:
        rm = r2 if len(inst) < n2 else rmax
        a, r = rng.uniform(0, 2 * math.pi), rm * math.sqrt(rng.uniform(0.008, 1)); x, y = r * math.cos(a), r * math.sin(a)
        if is_free(x, y): continue
        inst.append([x, y, 0, rng.uniform(13, 19), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
    return ground, R.mesh(tree_geo(), np.array(inst, np.float32))

def balloon_ropes(sc=SC):
    """Seile von den Eckpfosten der Plattform zum Rand der Oeffnung (je Ecke zwei), dazu die Waescheleine."""
    h = mo.PLATE / 2; out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = math.atan2(sy, sx)
            for da in (-0.32, 0.32): out.append(np.array([[sx * h, sy * h, 1.12], [mo.MOUTH_R * sc * math.cos(a + da), mo.MOUTH_R * sc * math.sin(a + da), mo.MOUTH_Z]], np.float32))
    return out

def stand(g, key, x, y, ang, z=0.0, **kw):
    """Figur aus der Besetzung aufstellen; Rueckgabe: Kopfpunkt in Weltkoordinaten."""
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); c, s = math.cos(ang), math.sin(ang)
    return (x + f.head[0] * c - f.head[1] * s, y + f.head[0] * s + f.head[1] * c, z + f.head[2])

def baby_at(g, x, y, ang, z):
    """Kleinkind auf dem Arm / auf dem Schoss (sitzende kleine Figur)."""
    I.put(g, I.cast("baby", sit=True, seat=0.05, arms=((0.9, 0.6), (0.9, 0.6)), nod=0.2), x, y, z, ang)

def roty(th, c):
    M = np.eye(4); M[0, 0], M[0, 2], M[2, 0], M[2, 2] = math.cos(th), math.sin(th), -math.sin(th), math.cos(th)
    T1 = np.eye(4); T1[:3, 3] = c; T0 = np.eye(4); T0[:3, 3] = -np.array(c)
    return T1 @ M @ T0

def flick(ta):
    """Ruhiges Flackern (kein Flimmern des ganzen Bildes)."""
    return 0.95 + 0.035 * math.sin(ta * 7.3) + 0.015 * math.sin(ta * 17.0)

def drive(R, cam, car, beam, dot, L, s, k=1.0):
    """Auto auf dem Weg L bei Meter s zeichnen (k = Vergroesserung fuer die Fernsicht), dazu Lichtkegel und heller Punkt."""
    p, ang = umland.along(L, s); M = umland.place(p[0], p[1], p[2] - 1.0, ang, k)
    R.draw(car, M); R.draw(beam, M, alpha=0.2, lit=0, depth_write=False)
    if k > 3: R.draw(R.instances(dot, np.array([[p[0], p[1], p[2] + 1.2 * k, 0.9 * k, 1.0, 0.88, 0.6]], np.float32)), emis=1.6, lit=0)
    return p, ang

def street_geo(door_open=True, lit=((0, 0),)):
    """Haus der ersten Familie von der Strasse aus (allgemeines Modell): Gartenweg, Lattenzaun, Laterne, Nachbarhaeuser."""
    g = Geo(); gc = (0.12, 0.15, 0.13)
    g.revolve([(r, 0.0) for r in (0, 4, 8, 14, 22, 40, 80, 200, 600, 3000)], 48, gc, smooth=False)
    g.box((-60, -17.5, 0.0), (60, -13.0, 0.05), (0.15, 0.15, 0.17)); g.box((-60, -13.0, 0.0), (60, -12.7, 0.14), (0.30, 0.30, 0.31))            # Strasse, Bordstein
    g.box((-0.7, -12.7, 0.0), (0.7, -4.0, 0.035), (0.34, 0.31, 0.27))                                                                             # Gartenweg
    for x in np.arange(-22, 22.1, 0.5):                                                                                                         # Lattenzaun mit Tor
        if abs(x) < 0.9: continue
        g.box((x - 0.05, -12.5, 0.0), (x + 0.05, -12.44, 0.95), (0.46, 0.38, 0.28))
    g.box((-22, -12.48, 0.62), (-0.9, -12.455, 0.70), (0.40, 0.33, 0.24)); g.box((0.9, -12.48, 0.62), (22, -12.455, 0.70), (0.40, 0.33, 0.24))
    I.put(g, I.house(lit=lit), 0, 0); I.put(g, I.house(9.5, 8.5, 5.2, (0.48, 0.50, 0.46), (0.22, 0.20, 0.22), lit=((2, 1),)), -17, 1.5); I.put(g, I.house(8.5, 8, 5.9, (0.52, 0.46, 0.42), (0.26, 0.16, 0.14), lit=()), 16.5, 0.5)
    if door_open: g.box((-0.44, -4.085, 0.0), (0.44, -4.075, 2.02), (1.0, 0.80, 0.50), 1.5)                                                                     # offene Haustuer (Licht)
    I.limb(g, (7.5, -13.4, 0.0), (7.5, -13.4, 4.6), 0.07, 0.05, (0.25, 0.26, 0.28), 8); I.limb(g, (7.5, -13.4, 4.6), (7.5, -14.3, 4.75), 0.04, 0.04, (0.25, 0.26, 0.28), 6)   # Laterne
    g.sphere((7.5, -14.3, 4.66), 0.16, (1.0, 0.90, 0.66), 4.0, 8, 6)
    tg = tree_geo()
    for x, y, s in ((-7.5, -8.0, 9.0), (9.5, -6.5, 7.0), (-25, 6, 14), (25, 9, 15), (4, 14, 16), (-9, 13, 15)): I.put(g, tg, x, y, 0, 0, s)
    return g

# ------------------------------------------------------------------------------------------------ Szene
class Zweiter:
    name, out, DUR = "c10-zweiter", "probe-zweiter.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(31); self.w = w = Welt("poessneck")
        px, py = orte.PN[0], orte.PN[1]; self.hp = float(w.height(px, py)[0])
        # ---- Karte: Umland, feines Gelaende um Poessneck (ohne Wald: kein Viereck), Haeuser nur in der Nahsicht
        nb = (-3600.0, 4800.0, 19500.0, 27300.0)
        self.t_near = R.mesh(w.terrain(*nb, 25.0, skirt=8.0, forest=False))
        self.U = U = umland.Umland(R, w, hole=(nb[0] + 50, nb[1] - 50, nb[2] + 50, nb[3] - 50))
        self.houses = R.mesh(w.houses(7.5)); big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        self.route = U.route(orte.HAUS_S, orte.START); self.rlen = umland.length(self.route); self.L_route = R.lines(self.route + np.array([0, 0, 3.0], np.float32))
        self.car = R.mesh(orte.gespann()); self.beam = R.mesh(I.beams()); self.dot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32))
        hs = [(x, y, float(w.height(x, y)[0])) for x, y in (orte.HAUS_S, orte.HAUS_W)]; self.hs = hs
        self.L_apart = R.lines(np.stack([np.linspace(hs[0][k], hs[1][k], 40) for k in range(2)] + [w.height(np.linspace(hs[0][0], hs[1][0], 40), np.linspace(hs[0][1], hs[1][1], 40)) + 30.0], 1))
        self.L_2000 = R.lines([np.array([[px, py, self.hp + z] for z in np.linspace(0, HZ, 200)], np.float32)])
        # ---- Dachkammer
        g, an2 = orte.dachkammer(stoff=TAFF, bahnen=[TAFF, TAFF2, TAFF]); self.an2 = an2
        tz = an2["tisch"][2]
        for k, (x, y, c) in enumerate(((1.45, 1.62, (0.80, 0.20, 0.16)), (1.55, 1.60, (0.85, 0.80, 0.70)), (1.50, 1.72, (0.20, 0.30, 0.55)))):     # Garnrollen
            g.revolve([(0.0, 0.0), (0.022, 0.0), (0.014, 0.055), (0.0, 0.055)], 8, c, center=(x, y, tz))
        g.box((2.72, 1.60, tz), (2.92, 1.612, tz + 0.006), (0.75, 0.75, 0.78)); g.box((2.74, 1.585, tz + 0.006), (2.92, 1.60, tz + 0.012), (0.75, 0.75, 0.78))   # Schere
        g.revolve([(0.0, 0.0), (0.035, 0.0), (0.04, 0.08), (0.0, 0.075)], 10, (0.86, 0.84, 0.78), center=(2.95, 2.15, tz))                                   # Tasse
        I.put(g, I.paper(0.30, 0.42), 1.55, 2.12, tz + 0.002, 0.3)                                                                                           # Schnittmuster
        I.put(g, I.crate(0.5, 0.36, 0.42), 0.55, 1.75); g.box((0.36, 1.62, 0.43), (0.74, 1.88, 0.66), (0.42, 0.30, 0.20)); g.box((0.74, 1.66, 0.47), (0.745, 1.78, 0.62), (0.75, 0.70, 0.55), 0.25)   # Radio auf der Kiste
        g.box((0.745, 1.80, 0.50), (0.75, 1.85, 0.55), (1.0, 0.75, 0.35), 1.5)
        g.box((0.012, 2.30, 1.38), (0.03, 2.86, 2.04), (0.62, 0.60, 0.54)); g.box((0.03, 2.34, 1.74), (0.036, 2.82, 2.00), (0.24, 0.34, 0.30), 0.05); g.box((0.03, 2.34, 1.44), (0.034, 2.82, 1.68), (0.50, 0.48, 0.43))        # Wandkalender (Westwand)
        g.box((1.88, 1.40, 0.0), (2.16, 1.62, 0.05), (0.12, 0.12, 0.13))                                                                                      # Fusspedal
        self.h_gue = stand(g, "guenter", an2["stuhl"][0], an2["stuhl"][1], an2["stuhl"][2], sit=True, arms=((1.0, 0.7), (1.0, 0.7)), lean=0.25, nod=0.35)
        self.h_pet = stand(g, "petra", 3.55, 2.72, -math.pi / 2, arms=((0.75, 0.7), (0.75, 0.7)), nod=0.3)                                             # fuehrt die Bahn nach
        self.attic = R.mesh(g)
        m = Geo(); mb = (0.22, 0.30, 0.42)                                                                # Motor neben dem Handrad (lokal zur Maschine)
        I.limb(m, (0.25, 0.17, 0.065), (0.46, 0.17, 0.065), 0.06, 0.06, mb, 12); m.box((0.25, 0.10, 0.0), (0.46, 0.24, 0.02), (0.14, 0.14, 0.15))
        I.limb(m, (0.20, 0.17, 0.065), (0.25, 0.17, 0.065), 0.022, 0.022, (0.7, 0.7, 0.72), 8)
        for dz in (-1, 1): I.limb(m, (0.215, 0.17, 0.065 + dz * 0.02), (0.215, 0.0, 0.21 + dz * 0.07), 0.005, 0.005, (0.55, 0.42, 0.28), 4)   # Riemen
        g = Geo(); mx, my, mz = an2["maschine"][0], an2["maschine"][1], tz; I.put(g, m, mx, my, mz, math.pi)
        I.limb(g, (mx - 0.46, my - 0.17, tz + 0.05), (mx - 0.60, my - 0.30, tz + 0.01), 0.008, 0.008, (0.1, 0.1, 0.1), 4)                      # Kabel zum Pedal
        I.limb(g, (mx - 0.60, my - 0.30, tz + 0.01), (2.02, 1.52, 0.04), 0.008, 0.008, (0.1, 0.1, 0.1), 4)
        self.motor = R.mesh(g); self.p_motor = (mx - 0.36, my - 0.17, tz + 0.10)
        g = Geo()
        for i in range(7): g.box((0.036, 2.80 - i * 0.066 - 0.05, 1.50), (0.042, 2.80 - i * 0.066, 1.62), (0.86, 0.60, 0.22), 1.3)                   # sieben Tage
        self.days = R.mesh(g)
        g = Geo(); g.box((-0.004, -0.004, 0.0), (0.004, 0.004, 0.07), (0.85, 0.85, 0.88), 0.4); self.needle = R.mesh(g); self.p_needle = (mx + 0.155, my, tz + 0.035)
        # ---- Wohnzimmer
        g, an = orte.wohnzimmer(); self.an = an; tx, ty, tz = an["tisch"]
        I.put(g, I.paper(0.42, 0.60), tx - 0.05, ty + 0.1, tz + 0.012, 0.2); I.put(g, I.book(open_=True), tx + 0.2, ty - 0.45, tz + 0.012, 1.2); I.put(g, I.book((0.2, 0.3, 0.45)), tx - 0.2, ty - 0.5, tz + 0.012, 0.4)
        I.put(g, I.bottle(), tx + 0.25, ty + 0.5, tz + 0.012); I.put(g, I.plate_set(), tx - 0.25, ty + 0.48, tz + 0.012)
        self.room = R.mesh(g); st = an["stuehle"]; so = an["sofa"]; se = an["sessel"]; self.fig = {}; self.kopf = {}
        def F(name, key, x, y, ang, z=0.0, extra=None, **kw):
            g = Geo(); self.kopf[name] = stand(g, key, x, y, ang, z, **kw)
            if extra: extra(g)
            self.fig[name] = R.mesh(g)
        sit = dict(sit=True, arms=((0.95, 0.85), (0.95, 0.85)))
        # Haltung A (798.8-803.0): nichts geht mehr – drei am Tisch, Petra mit den Kleinen auf dem Sofa
        F("peter_a", "peter", st[1][0] + 0.06, st[1][1], st[1][2], lean=0.42, nod=0.55, **sit); F("guenter_a", "guenter", st[3][0] - 0.06, st[3][1], st[3][2], lean=0.05, nod=0.25, turn=-0.5, sit=True, arms=((0.5, 1.6), (0.5, 1.6)))
        F("doris", "doris", se[0], se[1], se[2], sit=True, seat=0.47, arms=((0.55, 1.2), (0.55, 1.2)), nod=0.4, lean=0.1)
        F("petra", "petra", so[1][0], so[1][1], so[1][2], sit=True, seat=0.47, arms=((0.8, 1.2), (0.8, 1.2)), nod=0.25, turn=-0.5, extra=lambda g: baby_at(g, so[1][0] + 0.22, so[1][1], 0.0, 0.52))
        F("sohn", "sohn", so[2][0] + 0.05, so[2][1] - 0.1, so[2][2], sit=True, seat=0.47, arms=((0.4, 0.8), (0.4, 0.8)), nod=0.6, lean=-0.15)
        # Haltung B (803.0-811.4): die beiden Maenner streiten, stehend hinter dem Tisch
        F("peter_b", "peter", 3.05, 3.25, 0.05, arms=((1.25, 0.5), (0.55, 1.1)), lean=0.14, spread=0.25); F("guenter_b", "guenter", 4.45, 3.3, math.pi - 0.1, arms=((0.7, 1.3), (0.7, 1.3)), lean=-0.06, spread=0.55, turn=0.0)
        # Ofen (821.4-824.9): Peter kniet davor, Doris bringt Stoff
        def bundle(x, y, z, s=1.0):
            return lambda g: I.add(g, Geo().sphere((0, 0, 0), 1.0, TAFF, 0.0, 10, 6), I.tr(x, y, z) @ I.sc(0.22 * s, 0.17 * s, 0.11 * s))
        F("peter_o", "peter", 4.3, 3.28, 0.95, kneel=True, arms=((1.15, 0.35), (1.15, 0.35)), lean=0.3, nod=0.2, extra=bundle(4.62, 3.68, 0.60, 0.8))
        F("doris_o", "doris", 3.7, 4.05, -0.25, arms=((0.9, 1.3), (0.9, 1.3)), nod=0.3, extra=bundle(4.0, 3.97, 1.08, 1.2))
        g = Geo()
        for x, y, s in ((3.75, 3.2, 1.1), (3.45, 3.5, 0.8)): I.add(g, Geo().sphere((0, 0, 0), 1.0, TAFF2, 0.0, 10, 6), I.tr(x, y, 0.10 * s) @ I.sc(0.30 * s, 0.24 * s, 0.11 * s))
        I.put(g, I.paper(0.3, 0.42), 4.1, 3.0, 0.02, 0.7); self.heap = R.mesh(g)
        # Haltung C (827.8-831.7): zu zweit am Tisch, zwei Stuehle leer; D (831.7-834.5): Peter allein ueber den Buechern
        F("peter_c", "peter", st[1][0] + 0.06, st[1][1], st[1][2], lean=0.30, nod=0.45, **sit); F("doris_c", "doris", st[0][0] + 0.06, st[0][1], st[0][2], lean=0.1, nod=0.35, turn=0.5, sit=True, arms=((0.6, 1.3), (0.6, 1.3)))
        F("peter_d", "peter", st[1][0] + 0.06, st[1][1], st[1][2], lean=0.36, nod=0.4, sit=True, arms=((1.05, 0.7), (0.6, 1.9)))
        g = Geo(); [I.put(g, I.chair((0.75, 0.62, 0.42)), x, y, 0.001, a) for x, y, a in st[2:]]; self.empty = R.mesh(g)
        # ---- vor dem Haus (818.0-821.4)
        g = street_geo()
        stand(g, "peter", 0.0, -4.45, -math.pi / 2, arms=((0.1, 0.2), (0.1, 0.2)), nod=0.15)
        self.street = R.mesh(g)
        g = Geo(); self.k_gue = stand(g, "guenter", 0.55, -10.6, -math.pi / 2 + 0.1, step=0.8, arms=((0.35, 0.3), (-0.3, 0.3)), nod=0.2)
        stand(g, "petra", -0.25, -9.5, -math.pi / 2, step=-0.6, arms=((0.95, 1.4), (0.2, 0.5)), nod=0.25); baby_at(g, -0.12, -9.72, math.pi / 2 + 0.6, 0.86)
        stand(g, "sohn", 0.42, -9.2, -math.pi / 2 - 0.15, step=0.6, arms=((-0.2, 0.2), (0.4, 0.3)), turn=1.2); self.leaving = R.mesh(g)
        # ---- Lichtung (Versuche), Ballon, Zubehoer
        self.ground, self.trees = forest_stage(R, rng)
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.all8 = R.mesh(mo.people()); self.wetz4 = R.mesh(mo.people([1, 2, 6, 7]))
        self.four = [R.mesh(mo.people([i])) for i in (0, 3, 4, 5)]
        self.ropes = R.lines(balloon_ropes()); self.rails = R.lines(mo.rails())
        self.ropes_hi = R.lines([r + np.array([px, py, self.hp + HZ], np.float32) for r in balloon_ropes() + mo.rails()])
        car = I.car(orte.AUTO, lights=False, people=0); I.put(car, I.trailer(load=0.12), -2.1 - 1.95, 0)
        g = Geo(); I.put(g, car, -9.0, -21.0, 0, 1.05)
        I.put(g, I.crate(0.7, 0.45, 0.4), 3.6, -3.4, 0, 0.4); I.put(g, I.crate(0.5, 0.4, 0.3), -3.2, 3.6, 0, 1.1)
        g.revolve([(0.0, 0.0), (0.10, 0.0), (0.10, 0.22), (0.05, 0.26), (0.0, 0.34)], 8, (0.30, 0.32, 0.30), center=(3.3, -2.7, 0)); g.sphere((3.3, -2.7, 0.2), 0.05, (1.0, 0.85, 0.55), 3.0, 6, 4)   # Sturmlaterne
        self.lantern = (3.3, -2.7, 0.5)
        self.props = R.mesh(g)
        g = Geo(); self.h_cl = {}                                                           # vier Erwachsene bei den Versuchen (wer dabei war: angenommen)
        self.h_cl["peter"] = stand(g, "peter", -1.25, -0.9, 0.6, arms=((1.5, 0.5), (0.4, 0.6)), nod=-0.25)
        self.h_cl["guenter"] = stand(g, "guenter", 2.6, 1.9, math.pi + 0.6, arms=((2.2, 0.3), (2.0, 0.3)), nod=-0.45, lean=-0.08)
        stand(g, "doris", -3.4, -3.0, 0.7, arms=((0.7, 1.6), (0.7, 1.6)), nod=-0.3); stand(g, "petra", 7.5, -6.5, -0.4, arms=((0.2, 0.3), (0.2, 0.3)), turn=-1.1)   # Petra schaut zum Waldrand
        self.adults = R.mesh(g)
        g = Geo()                                                                           # mehr Flaschen, andere Brennstoffe (einzeln zuschaltbar: je 1 Netz)
        for k in range(4): I.put(g, I.gas_bottle(), 2.4 + 0.42 * k, -1.9 - 0.12 * k, 0)
        self.more_b = R.mesh(g); g = Geo()
        g.box((-2.9, -2.2, 0.0), (-2.5, -2.05, 0.48), (0.30, 0.34, 0.26)); g.box((-2.8, -2.17, 0.48), (-2.62, -2.08, 0.54), (0.2, 0.22, 0.18))            # Kanister
        g.box((-3.5, -2.3, 0.0), (-3.1, -2.15, 0.48), (0.34, 0.30, 0.22)); g.box((-3.4, -2.27, 0.48), (-3.22, -2.18, 0.54), (0.2, 0.2, 0.16))
        g.revolve([(0.0, 0.0), (0.29, 0.0), (0.29, 0.86), (0.0, 0.86)], 16, (0.20, 0.30, 0.42), center=(-3.2, -1.3, 0), smooth=False)                      # Fass
        self.more_f = R.mesh(g)
        self.scale20 = R.lines([np.array([[13.0, -2.0, mo.MOUTH_Z], [13.0, -2.0, mo.MOUTH_Z + 20.0]], np.float32)] + [np.array([[12.3, -2.0, mo.MOUTH_Z + z], [13.7, -2.0, mo.MOUTH_Z + z]], np.float32) for z in (0, 5, 10, 15, 20)])
        # ---- Gasflasche (Pruefstand auf der Lichtung), Peter allein
        bx = 0.0; self.bc = (bx, 0.0, 0.9); g = Geo(); red = (0.62, 0.20, 0.16)
        g.revolve([(0.0, 0.40), (0.13, 0.41), (0.15, 0.46), (0.15, 1.28), (0.11, 1.38), (0.045, 1.42), (0.045, 1.50)], 22, red, center=(bx, 0, 0))
        g.revolve([(0.12, 0.34), (0.12, 0.42)], 18, tuple(c * 0.7 for c in red), center=(bx, 0, 0))
        g.box((bx - 0.05, -0.03, 1.50), (bx + 0.05, 0.03, 1.60), (0.72, 0.62, 0.30)); g.box((bx - 0.10, -0.012, 1.56), (bx + 0.10, 0.012, 1.585), (0.2, 0.2, 0.22))
        self.bottle = R.mesh(g)
        g = Geo(); g.revolve([(0.0, 0.47), (0.135, 0.47), (0.135, 1.0), (0.0, 1.0)], 20, (0.16, 0.36, 0.72), 0.5, center=(bx, 0, 0), smooth=False); self.liquid = R.mesh(g)
        g = Geo(); st_ = (0.3, 0.3, 0.33)
        for sx in (-1, 1):
            for sy in (-1, 1): g.box((bx + sx * 0.22 - 0.02, sy * 0.20 - 0.02, 0.0), (bx + sx * 0.22 + 0.02, sy * 0.20 + 0.02, 1.0), st_)
        g.revolve([(0.20, 0.86), (0.24, 0.86), (0.24, 0.90), (0.20, 0.90), (0.20, 0.86)], 20, st_, center=(bx, 0, 0), smooth=False)
        g.revolve([(0.09, 0.0), (0.09, 1.3), (0.12, 1.36), (0.12, 1.45)], 14, (0.26, 0.27, 0.30), center=(bx + BX, 0, 0))
        g.revolve([(0.0, 0.0), (0.26, 0.0), (0.26, 0.04), (0.0, 0.04)], 14, (0.2, 0.2, 0.22), center=(bx + BX, 0, 0), smooth=False)
        I.put(g, I.gas_bottle(), 2.2, 1.3, 0); I.put(g, I.gas_bottle(), 2.62, 1.2, 0); I.put(g, I.crate(0.6, 0.4, 0.3), -0.6, 1.5, 0, 0.5)
        g.box((-0.75, 1.40, 0.30), (-0.45, 1.44, 0.33), (0.6, 0.6, 0.62)); g.box((-0.62, 1.55, 0.30), (-0.52, 1.75, 0.335), (0.5, 0.2, 0.15))               # Werkzeug auf der Kiste
        self.stand_m = R.mesh(g)
        def hose(z0, up):
            return np.array([[bx + BX * u, 0.0, mix(z0, 0.25, u) + up * math.sin(math.pi * u)] for u in np.linspace(0, 1, 40)], np.float32)
        self.h_up = hose(1.60, 0.45); self.h_dn = hose(0.20, -0.12); self.H_up = R.lines([self.h_up]); self.H_dn = R.lines([self.h_dn])
        self.dots = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((400, 7), np.float32)); self.vap = rng.uniform(0, 1, (60, 4))
        g = Geo(); self.k_p1 = stand(g, "peter", -0.72, -0.28, 0.25, kneel=True, arms=((1.25, 0.25), (1.25, 0.25)), lean=0.12, nod=0.1); self.peter_k = R.mesh(g)      # kniet an der Flasche
        g = Geo(); self.k_p2 = stand(g, "peter", -1.9, -0.9, 0.3, arms=((0.3, 0.4), (2.2, 1.1)), lean=-0.12, step=-0.5); self.peter_j = R.mesh(g)                  # weicht vor der Flamme zurueck

    # ------------------------------------------------------------------------------------------------ Kamera
    def cam(self, ta):
        px, py, hp = orte.PN[0], orte.PN[1], self.hp; m = self.an["mitte"]; m2 = self.an2["mitte"]; pm = self.p_motor
        if C_DRIVE <= ta < C_CLEAR:                                                 # faehrt mit dem Wagen
            p, _ = umland.along(self.route, self.s_drive(ta)); u = (ta - C_DRIVE) / (C_CLEAR - C_DRIVE)
            return Cam((p[0], p[1], p[2] + 4), mix(95, 150, u), 204 - 10 * u, 17 + 4 * u)
        K = [(A0, (m2[0], m2[1], 1.0, 7.8, -40, 20)), (760.2, (m2[0], m2[1], 1.0, 6.4, -26, 18)), (761.6, (pm[0] + 0.1, pm[1] + 0.07, pm[2], 2.5, -84, 36)), (763.3, (pm[0] + 0.1, pm[1] + 0.07, pm[2], 2.2, -92, 34)),
             (764.2, (0.03, 2.58, 1.72, 2.2, -99, 3)), (C_DRIVE, (0.03, 2.58, 1.72, 1.8, -99, 3)),
             (C_CLEAR, (0, 0, 5, 48, -8, 5)), (772.2, (0, 0, 10, 62, 2, 2)), (776.9, (0, 0, 11, 72, 10, 1)), (777.9, (-3.6, 0, 2.6, 15, 18, 7)), (781.3, (-2.8, 0, 2.3, 11.0, 26, 6)), (785.0, (-2.6, 0, 2.0, 10.0, 36, 8)),
             (785.1, (0.4, -1.0, 1.4, 12.5, -22, 10)), (C_MAP, (0.2, -1.2, 1.2, 10.5, -4, 12)),
             (C_MAP, (px, py - 9000, hp, 30000, 182, 40)), (C_ROOM, (px, py - 10000, hp, 26000, 176, 36)),
             (C_ROOM, (m[0] + 0.3, m[1], 1.0, 9.2, -34, 22)), (T_ARGUE, (m[0] + 0.5, m[1] + 0.1, 1.0, 8.0, -44, 19)),
             (T_ARGUE, (3.75, 3.0, 1.25, 5.6, -52, 13)), (808.0, (3.75, 3.0, 1.3, 4.6, -40, 11)), (809.2, (1.3, 1.6, 0.95, 4.6, -70, 14)), (C_SKY, (1.1, 1.6, 0.95, 3.9, -62, 12)),
             (C_SKY, (px, py, hp + HZ + 1.0, 6.5, 140, -8)), (813.8, (px, py, hp + HZ + 0.9, 7.5, 156, 10)), (816.4, (px, py, hp + HZ * 0.52, 3600, 174, 3)), (C_OUT, (px, py, hp + HZ * 0.50, 3900, 178, 3)),
             (C_OUT, (0.3, -8.3, 1.25, 12.0, 14, 7)), (C_STOVE, (0.3, -8.8, 1.2, 9.5, 24, 6)),
             (C_STOVE, (4.45, 3.75, 0.7, 3.6, 52, 27)), (C_TOWN, (4.5, 3.78, 0.65, 3.1, 60, 23)),
             (C_TOWN, (px + 250, py - 250, hp, 2500, 20, 42)), (C_TWO, (px + 250, py - 250, hp, 3100, 32, 46)),
             (C_TWO, (m[0] + 0.6, m[1], 0.9, 8.4, -30, 24)), (T_ALONE, (m[0] + 0.8, m[1], 0.9, 7.4, -40, 21)), (T_ALONE, (3.9, 2.1, 0.95, 5.2, -64, 20)), (C_RIG, (3.8, 2.1, 0.95, 4.2, -52, 17)),
             (C_RIG, (0.2, -0.2, 0.9, 13.0, -40, 12)), (838.4, (0.3, 0, 0.95, 7.0, -26, 10)), (843.0, (0.45, 0, 1.0, 4.8, -14, 9)), (C_WHY, (0.5, 0, 1.1, 5.6, -4, 8)),
             (C_WHY, (0.35, 0, 0.95, 3.5, -8, 6)), (850.0, (0.35, 0, 0.95, 3.3, 2, 6)), (C_JET, (0.55, 0, 1.0, 4.4, 8, 6)),
             (C_JET, (0.5, 0, 1.5, 7.5, -30, 6)), (C_FOUR, (0.4, 0, 2.4, 13.0, -18, 3)),
             (C_FOUR, (-6, 0, 8, 46, -12, 4)), (A1, (-3.4, -0.6, 2.6, 13.5, 4, 5))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def s_drive(self, ta):
        return 180.0 + 150.0 * (ta - C_DRIVE)

    def big(self, ta):
        return ramp(ta, 844.2, 844.9) if ta < C_WHY else ramp(ta, 852.8, 854.0)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; px, py, hp = orte.PN[0], orte.PN[1], self.hp
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def name(P3, s, a):
            q = cam.px(P3)
            if q and a > 0: o.text((q[0], q[1] - 62), s, "Inter-Bold.otf", 20, TEXT, a, "m", 2.5)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.3, c + 0.3, 0.3, 0.3) for c in CUTS])
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        R.hide = 0.0; fl = flick(ta)
        # ================================================================= Karte (Fahrt, Monate, zwei Haeuser, 2000 m)
        if (C_DRIVE <= ta < C_CLEAR) or (C_MAP <= ta < C_ROOM) or (C_SKY <= ta < C_OUT) or (C_TOWN <= ta < C_TWO):
            sky = C_SKY <= ta < C_OUT
            R.env.update(**MAP_ENV); R.lights = [((px, py - 3, hp + HZ + 3.5), 12.0, (1.3, 1.1, 0.85))] if sky else []
            R.begin(cam, zs=1.0, z0=0.0, fog=0.00002 if sky else None)
            self.U.ground(); R.draw(self.t_near)
            near = 1 - ramp(d, 6000.0, 11000.0); dc = float(np.linalg.norm(cam.eye - np.array([px, py, hp]))); near = 1.0 if sky else near
            if near > 0:
                town = C_TOWN <= ta < C_TWO
                wd = 1.0 if dc < 1500 else 2.0                                         # Strassen ohne Tiefentest (kein Flimmern am Gelaende), Haeuser danach
                R.line(self.roads_big, (0.62, 0.58, 0.48), 7.0 * wd, 0.6 * near, 0.6, meters=True, depth=False)
                if dc < 5000: R.line(self.roads_small, (0.48, 0.45, 0.38), 4.0 * wd, 0.5 * near * (1 - ramp(dc, 3000.0, 5000.0)), 0.5, meters=True, depth=False)
                R.draw(self.houses, alpha=min(near, 0.9999) if near < 1 else 1.0, glow=tuple((0.10 if town else 0.26) * c for c in (1.0, 0.78, 0.46)))
            self.U.draw(cam, ta=ta, roads=0.0 if sky else 1.0, lights=1.0)
            if ta < C_CLEAR:                                                          # ---- 765.6: hinaus in den Wald
                self.car_at(cam, self.s_drive(ta), 3.0)
                o.tag((self.hs[0][0], self.hs[0][1], self.hs[0][2] + 8), "PÖSSNECK", pulse(ta, C_DRIVE + 0.3, C_CLEAR - 0.3), -150, -90, 26, AMBER, sub="at night, out to the forest")
                o.note("Street layout and roads: today's map (OpenStreetMap) · house chosen at random – not the real address · car: generic model, enlarged", pulse(ta, C_DRIVE + 0.3, C_CLEAR - 0.3))
            elif ta < C_ROOM:                                                         # ---- 790.2: immer wieder hinaus und zurueck
                R.line(self.L_route, AMBER, 2.6, 0.55, 1.2, to=0.62, depth=False)
                u = (ta - 790.3) / 2.1; k = int(u); f = ease(u - k); f = f if k % 2 == 0 else 1 - f; s = 0.62 * self.rlen * f
                if k % 2 == 0: self.car_at(cam, s, d / 260.0)
                else: self.car_at(cam, s, d / 260.0, back=True)
                self.U.labels(o, cam, pulse(ta, C_MAP + 0.4, C_ROOM - 0.3), big=("Pößneck",), skip=("Ziegenrück",))
                bp = self.U.border_pts[int(np.argmin(np.abs(self.U.border_pts[:, 0] - px - 4000) + 1e9 * (self.U.border_pts[:, 1] > py)))]
                o.tag((bp[0], bp[1], bp[2] + 40), "THE BORDER", pulse(ta, C_MAP + 0.6, C_ROOM - 0.3), -120, -46, 26, RED)
                head("FOR MONTHS", pulse(ta, C_MAP + 0.3, C_ROOM - 0.3), "OUT INTO THE FOREST AT NIGHT · AND BACK")
                o.picture("c-fahrt", ta, 794.0, C_ROOM - 0.25, "r", 640, 250, "EVERY DRIVE: SOMEONE COULD STOP THEM")
                o.note("Roads: today's map (OpenStreetMap) · test sites and number of drives are not documented – the route only shows the direction", pulse(ta, C_MAP + 0.5, C_ROOM - 0.4))
            elif sky:                                                                 # ---- 811.4: zweitausend Meter auf einer Stahlplatte
                Mp = np.eye(4); Mp[:3, 3] = (px, py, hp + HZ)
                R.draw(self.platform, Mp, glow=G(811.6, 814.2, 0.45)); R.draw(self.wetz4, Mp, glow=G(C_SKY - 1, 813.0, 0.3))
                R.line(self.ropes_hi, (0.8, 0.8, 0.78), 1.4, 0.8 * (1 - ramp(d, 30.0, 200.0)), 0.4)
                M = np.diag([SC, SC, SC, 1.0]); M[:3, 3] = (px, py, mo.MOUTH_Z * (1 - SC) + hp + HZ)
                R.draw(self.env, M, emis=0.55); far = ramp(ta, 814.4, 816.2)
                Mf = np.diag([0.8, 0.8, 0.5, 1.0]); Mf[:3, 3] = (px, py, hp + HZ + 2.30 * 0.5); R.draw(self.flame, Mf, emis=2.4 * fl, lit=0)
                R.line(self.L_2000, AMBER, 2.4, far, 1.8, dash=40.0, depth=False)
                o.tag((px + 0.7, py - 0.7, hp + HZ + 0.13), "A STEEL PLATE", pulse(ta, 811.8, 814.3), 150, 70, 26, sub="1.4 × 1.4 m · a clothes line as railing")
                q = cam.px((px, py, hp + HZ * 0.5)); a = pulse(ta, 814.8, C_OUT - 0.3)
                if q: o.text((q[0] + 30, q[1] - 30), "2,000 M", "InterDisplay-Bold.otf", 64, AMBER, a, "l", 1.0)
                o.tag((px, py, hp), "PÖSSNECK", pulse(ta, 815.6, C_OUT - 0.3), -130, -40, 22, TEXT_DIM)
                o.note("Platform size and clothes-line railing: from the literature · figures are generic models · position over the town is symbolic · street layout: today's map", pulse(ta, C_SKY + 0.4, C_OUT - 0.4))
            else:                                                                     # ---- 824.9: zwei Haeuser, kein Wort mehr
                cut = ramp(ta, 825.4, 826.8)
                R.line(self.L_apart, AMBER, 2.4, 0.9 * (1 - cut), 1.4, dash=60.0, depth=False)
                I_ = [[h[0], h[1], h[2] + 16, 26.0, 1.0, 0.80, 0.48] for h in self.hs]
                R.draw(R.instances(self.dot, np.array(I_, np.float32)), emis=1.7, lit=0)
                a = pulse(ta, C_TOWN + 0.4, C_TWO - 0.3)
                o.tag((self.hs[0][0], self.hs[0][1], self.hs[0][2] + 16), "THE STRELZYKS", a, -110, -70, 24); o.tag((self.hs[1][0], self.hs[1][1], self.hs[1][2] + 16), "THE WETZELS", a, 110, -70, 24)
                head("THEY STOP SPEAKING", pulse(ta, 825.2, C_TWO - 0.3), "TO EACH OTHER")
                o.note("Street layout: today's map (OpenStreetMap) · houses chosen at random – not the real addresses", a)
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ================================================================= Innenraeume
        if ta < C_DRIVE:                                                              # ---- Dachkammer: Guenter naeht wieder
            R.env.update(**ROOM_ENV); R.lights = [(self.an2["lampe"], 8.5, orte.WARM), ((1.2, 0.6, 1.6), 5.0, (0.20, 0.22, 0.30))]
            R.begin(cam, fog=0.0)
            R.draw(self.attic); R.draw(self.motor, glow=G(760.4, 763.3, 0.7))
            Mn = np.eye(4); Mn[:3, 3] = (self.p_needle[0], self.p_needle[1], self.p_needle[2] + 0.02 * (1 + math.sin(ta * 55.0))); R.draw(self.needle, Mn)
            n = int(np.clip((ta - 763.3) / 0.3, 0, 7))
            if n > 0: R.draw(self.days, count=n * 36)
            o.tag(self.p_motor, "ELECTRIC MOTOR", pulse(ta, 761.0, 763.3), 230, -170, 26, AMBER, sub="on the sewing machine")
            o.plate((X - 22, Y - 16, X + 420, Y + 92), pulse(ta, 763.9, C_DRIVE - 0.3)); head("ONE WEEK", pulse(ta, 763.9, C_DRIVE - 0.3), "THE SECOND BALLOON IS SEWN")
            o.note("Interior and figures are generic models – not the real rooms or people · sewing machine, motor and fabric colours assumed", pulse(ta, A0 + 0.8, C_DRIVE - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        if (C_ROOM <= ta < C_SKY) or (C_STOVE <= ta < C_TOWN) or (C_TWO <= ta < C_RIG):   # ---- Wohnzimmer
            stove = C_STOVE <= ta < C_TOWN; late = ta >= C_TWO
            R.env.update(**ROOM_ENV)
            if stove: R.lights = [((4.72, 3.9, 0.45), 4.2, tuple(1.9 * fl * c for c in (1.0, 0.52, 0.20))), (self.an["lampe"], 9.0, tuple(0.30 * c for c in orte.WARM))]
            else: R.lights = [(self.an["lampe"], 9.0, tuple((0.72 if late else 1.0) * c for c in orte.WARM)), ((0.6, 3.0, 1.5), 4.0, tuple(0.5 * c for c in orte.WARM))]
            R.begin(cam, fog=0.0); R.draw(self.room); f = self.fig
            if stove:
                R.draw(f["peter_o"], glow=tuple(0.10 * c for c in AM)); R.draw(f["doris_o"]); R.draw(self.heap)
            elif late:
                if ta < T_ALONE: R.draw(f["peter_c"]); R.draw(f["doris_c"]); R.draw(self.empty, glow=G(828.2, T_ALONE, 0.16))
                else: R.draw(f["peter_d"], glow=G(T_ALONE + 0.2, C_RIG, 0.32))
            else:
                b = ta >= T_ARGUE
                R.draw(f["peter_b" if b else "peter_a"], glow=G(T_ARGUE + 0.2, 804.8, 0.3)); R.draw(f["guenter_b" if b else "guenter_a"], glow=tuple(max(x, y) for x, y in zip(G(T_ARGUE + 0.2, 804.8, 0.3), G(804.8, 809.0, 0.42))))
                R.draw(f["doris"]); R.draw(f["petra"], glow=G(808.2, C_SKY, 0.45)); R.draw(f["sohn"], glow=G(809.3, C_SKY, 0.45))
                if b:
                    a = pulse(ta, T_ARGUE + 0.4, 808.2); name(self.kopf["peter_b"], "PETER", a); name(self.kopf["guenter_b"], "GÜNTER", a)
            o.note("Interior and figures are generic models – not the real rooms or people", pulse(ta, (C_ROOM if ta < C_SKY else C_STOVE if stove else C_TWO) + 0.4, (C_SKY if ta < C_SKY else C_TOWN if stove else C_RIG) - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        if C_OUT <= ta < C_STOVE:                                                     # ---- vor dem Haus: die zweite Familie geht
            R.env.update(**NIGHT_ENV)
            R.lights = [((0.0, -5.2, 2.3), 9.0, tuple(1.1 * c for c in orte.WARM)), ((7.5, -14.3, 4.4), 16.0, (0.85, 0.80, 0.62)), ((-2, -12, 6), 30.0, (0.22, 0.25, 0.34))]
            R.begin(cam, fog=0.004)
            R.draw(self.street); R.draw(self.leaving, glow=G(818.3, C_STOVE, 0.22))
            o.text((W / 2, 936), "THE WETZELS ARE OUT", "InterDisplay-Bold.otf", 40, TEXT, pulse(ta, 819.6, C_STOVE - 0.3), "m", 2.0)
            o.note("House, street and figures are generic models – not the real places or people", pulse(ta, C_OUT + 0.4, C_STOVE - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        # ================================================================= Lichtung
        R.env.update(**NIGHT_ENV)
        rig = C_RIG <= ta < C_FOUR
        if not rig:                                                                   # ---- Ballon auf der Lichtung
            four = ta >= C_FOUR
            up = 1.0 if four else ramp(ta, 767.0, 771.8)
            jet = 1.0 if four else 0.38 + 0.12 * ramp(ta, 785.2, 789.5)
            b = jet * fl * (1.0 if four else ramp(ta, 767.2, 769.0))
            R.lights = [((0, 0, 3.2), 70.0, tuple(2.3 * b * q for q in (1.0, 0.56, 0.22))), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7)), (self.lantern, 7.0, (0.8, 0.62, 0.36))]
            R.begin(cam, fog=0.0042 if d < 30 else 0.0030, sky=1.0)
            R.draw(self.ground); R.draw(self.trees); R.draw(self.props)
            if four: hgt = wid = SC; lift = 0.25 + 0.18 * math.sin(ta * 1.3) * ramp(ta, C_FOUR, C_FOUR + 2); br = 1.0
            else: hgt = SC * (0.10 + 0.90 * up); wid = SC * (0.75 + 0.25 * up); lift = 0.0; br = 1.0 + 0.010 * math.sin(ta * 1.7) * up
            M = np.diag([wid * br, wid * br, hgt, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - hgt) + lift
            R.draw(self.env, M, emis=0.35 + 0.55 * b, glow=G(772.2, 776.9, 0.22))
            Mp = np.eye(4); Mp[2, 3] = lift; R.draw(self.platform, Mp)
            la = 0.85 * ramp(up, 0.8, 1.0) * (1 - ramp(d, 30.0, 60.0))
            R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, la, 0.4); R.line(self.rails, (0.85, 0.85, 0.80), 1.6, la, 0.5)
            fz = 1.25 if four else 0.34 + 0.12 * ramp(ta, 785.2, 789.5)
            if ta > 767.2:
                Mf = np.diag([1.0 if four else 0.7, 1.0 if four else 0.7, fz, 1.0]); Mf[2, 3] = 2.30 * (1 - fz) + lift; R.draw(self.flame, Mf, emis=(3.2 if four else 2.4) * fl, lit=0)
            if four:
                for m, t0 in zip(self.four, (859.2, 859.5, 859.8, 860.1)): R.draw(m, Mp, glow=tuple(0.5 * q * ramp(ta, t0, t0 + 0.6) for q in AM))
                head("ONLY BIG ENOUGH FOR FOUR", pulse(ta, 859.2, A1), None, TEXT, 44)
                o.note("Symbolic scene · balloon shape and colours assumed · figures are generic models", pulse(ta, C_FOUR + 0.5, A1 - 0.3))
            else:
                R.draw(self.adults, glow=G(777.2, 781.3, 0.16))
                e8 = pulse(ta, 781.5, 785.0, 0.5, 0.3)
                if e8 > 0: R.draw(self.all8, Mp, alpha=0.62 * e8, glow=tuple(0.45 * e8 * q for q in AM))
                if ta >= 785.1:
                    a = ramp(ta, 787.5, 788.1)
                    if a > 0: R.draw(self.more_b, alpha=a if a < 1 else 1.0, glow=G(787.5, 788.8, 0.5))
                    a = ramp(ta, 788.8, 789.4)
                    if a > 0: R.draw(self.more_f, alpha=a if a < 1 else 1.0, glow=G(788.8, C_MAP, 0.5))
                R.line(self.scale20, AMBER, 2.0, pulse(ta, 772.6, 776.8), 1.6, depth=False)
                q = cam.px((13.0, -2.0, mo.MOUTH_Z + 10.0)); a = pulse(ta, 772.8, 776.8)
                if q: o.text((q[0] + 22, q[1] - 20), "20 M OF FABRIC", "InterDisplay-Bold.otf", 34, AMBER, a, "l", 1.0)
                head("FIVE MINUTES", pulse(ta, 769.0, 772.2), "AND THIS TIME THE BALLOON STANDS")
                head("BUT IT DOESN'T LIFT OFF", pulse(ta, 777.3, 785.0), "THE BURNER IS TOO WEAK" if ta > 779.2 else None, RED, 44)
                o.tag((0.0, 0.0, 1.9 + 0.0), "EIGHT PEOPLE", pulse(ta, 782.2, 785.0), 170, -40, 26, AMBER, sub="too heavy for this flame")
                head("THEY KEEP TRYING", pulse(ta, 785.3, C_MAP - 0.3), "FOR MONTHS")
                o.tag((3.0, -2.1, 1.0), "MORE GAS BOTTLES", pulse(ta, 787.6, C_MAP - 0.3), 130, -90, 22); o.tag((-3.2, -1.6, 0.86), "DIFFERENT FUELS", pulse(ta, 788.9, C_MAP - 0.3), -120, -100, 22)
                o.note("Symbolic scene · second balloon: shape and colours assumed · who was present at the tests is assumed · site not documented", pulse(ta, C_CLEAR + 0.5, C_MAP - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        # ---- Peter allein: die Gasflasche
        bx = 0.0; why = C_WHY <= ta < C_JET
        th = math.pi * (ramp(ta, 843.0, 844.3) if ta < C_WHY else ramp(ta, 850.2, 852.6)); big = self.big(ta); moving = 0.02 < th < math.pi - 0.02
        R.lights = [((bx + BX, -0.3, 2.2), 6.0 + 26.0 * big, tuple((0.5 + 2.3 * big) * fl * q for q in (1.0, 0.56, 0.22))), ((bx - 1.2, -2.5, 2.6), 9.0, (0.9, 0.78, 0.60)), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7))]
        R.begin(cam, fog=0.0042, sky=1.0)
        R.draw(self.ground); R.draw(self.trees); R.draw(self.props); R.draw(self.stand_m)
        if not why: R.draw(self.peter_j if (ta >= C_JET or (ta < C_WHY and big > 0.6)) else self.peter_k, glow=G(C_RIG + 0.3, 838.4, 0.25))
        cut = ramp(ta, C_WHY + 0.2, C_WHY + 1.2) if why else 0.0
        if cut > 0 and not moving: R.draw(self.liquid, emis=0.8)
        if cut > 0:
            D = []
            for i in range(60):
                v = self.vap[i]; ang = v[0] * 2 * math.pi; r = 0.11 * math.sqrt(v[1]); z = 1.03 + 0.30 * ((v[2] + ta * 0.12 * (0.5 + v[3])) % 1.0)
                D.append([bx + r * math.cos(ang), r * math.sin(ang), z, 0.008 * (0.0 if moving else 1.0), 0.85, 0.9, 1.0])
            R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=0.22, lit=0)
        R.draw(self.bottle, roty(th, self.bc), alpha=1.0 if cut <= 0 else 1.0 - 0.72 * cut, depth_write=cut <= 0, glow=G(843.0, 845.6, 0.35))
        up = th < 0.02; dn = th > math.pi - 0.02
        if up or dn:
            Hh = self.h_up if up else self.h_dn
            R.line(self.H_up if up else self.H_dn, (0.75, 0.72, 0.66), 2.6, 0.95, 0.5)
            if why or dn:
                n = 10 if up else 46; D = []
                for i in range(n):
                    u = ((i / n) + ta * (0.35 if up else 0.9)) % 1.0; k = u * (len(Hh) - 1); j = int(k); P3 = Hh[j] + (Hh[min(j + 1, len(Hh) - 1)] - Hh[j]) * (k - j)
                    D.append([P3[0], P3[1], P3[2], 0.016 if up else 0.026, *((0.85, 0.9, 1.0) if up else (0.30, 0.62, 1.0))])
                R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=0.6 if up else 1.6, lit=0, alpha=1.0 if why else 0.0)
        sx, sz = mix(0.28, 1.15, big), mix(0.14, 1.9 * (0.94 + 0.06 * math.sin(ta * 11)), big)
        Mf = np.diag([sx, sx, sz, 1.0]); Mf[0, 3] = bx + BX; Mf[2, 3] = 1.45 - 2.30 * sz
        R.draw(self.flame, Mf, emis=(1.6 + 2.0 * big) * fl, lit=0)
        head("JUNE 1979", pulse(ta, 836.4, C_WHY - 0.3), "PETER, ALONE · HE FINDS THE MISTAKE" if ta > 838.5 else "PETER, ALONE")
        o.tag((bx, 0, 0.45 if th > 1.5 else 1.55), "UPSIDE DOWN", pulse(ta, 844.4, C_WHY - 0.3), -150, 60, 26, AMBER, sub="he turns the gas bottle over")
        if why:
            still = 0 if moving else 1
            head("UPRIGHT", pulse(ta, C_WHY + 0.3, 850.1), "ONLY VAPOUR COMES OUT OF THE TOP" if ta > 847.7 else None)
            head("UPSIDE DOWN", pulse(ta, 850.4, C_JET - 0.3), "THE GAS COMES OUT AS LIQUID", (120, 180, 255))
            o.tag((bx + 0.10, 0, 1.18), "VAPOUR", pulse(ta, 847.7, 850.1) * still, 130, -70, 24, TEXT)
            o.tag((bx - 0.10, 0, 0.70), "LIQUID GAS", pulse(ta, 846.6, C_JET - 0.3) * still, -160, 40, 24, (120, 180, 255))
            o.tag((bx + BX, 0, 1.6), "SMALL FLAME", pulse(ta, 848.2, 850.1), 110, -80, 22, TEXT_DIM)
        head("A ROARING JET OF FIRE", pulse(ta, C_JET + 0.3, C_FOUR - 0.3), None, AMBER, 44)
        o.note("Schematic: generic gas bottle, burner pipe and hose – not to scale with the real burner · place and figure are generic models", pulse(ta, C_RIG + 0.5, C_FOUR - 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

    def car_at(self, cam, s, k, back=False):
        R = self.R
        if not back: drive(R, cam, self.car, self.beam, self.dot, self.route, s, k)
        else: drive(R, cam, self.car, self.beam, self.dot, self.route[::-1], self.rlen - s, k)

if __name__ == "__main__":
    run(Zweiter())
