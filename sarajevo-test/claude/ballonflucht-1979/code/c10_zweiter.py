"""Der zweite Ballon (12:37-14:22 der Aufnahme), Fassung 3 nach Rueckmeldung 5: Naehen in der Dachkammer (Motor an der
Maschine, eine Woche), Fahrt in den Wald (umland.Fahrt), der Ballon steht, hebt aber nicht ab (alle acht stehen dabei);
Monate der Versuche als Zeitraffer (Mond, Jahreszeiten, wiederholtes Aufrichten), Hin- und Rueckfahrt auf der Karte, ein
Nachbar am erleuchteten Fenster (Sinnbild); Streit im Wohnzimmer, die zweite Familie geht; Verbrennen im Ofen; Peter allein;
Gasflasche auf den Kopf; Ballon nur fuer vier. Einstellungen werden ueberblendet (Klasse Schnitte), nichts ploppt auf.
Alle Nahszenen sind Sinnbilder (allgemeine Modelle, keine Portraets); Farbe des Tafts, Flaschenmodell, wer wo stand: angenommen.
Ort der Versuche ist nicht genau ueberliefert: die Fahrt auf der Karte zeigt nur die Richtung (im Bild so gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo
import types
import innen as I, orte, umland, zeit as Z
import blase
import f_gemein as F
from c06_poessneck import Leben, plus

A0, A1 = 756.8, 862.2
C_DRIVE, C_CLEAR, C_MAP, C_WATCH, C_ROOM, C_SKY, C_OUT, C_STOVE, C_TOWN, C_TWO, C_RIG, C_WHY, C_JET, C_FOUR = \
    765.6, 768.3, 790.2, 794.0, 798.8, 811.4, 818.0, 821.4, 824.9, 827.8, 834.5, 846.0, 853.4, 857.3
T_ARGUE, T_ALONE = 803.0, 831.7                 # Wechsel der Haltung im Wohnzimmer (Ueberblendung)
TL0, TL1, NACHT = 785.2, 790.2, 1.0             # Zeitraffer "for months": fuenf Naechte zu je einer Sekunde
AM = (1.0, 0.62, 0.18)
SC = 0.8                                        # zweiter Ballon: 20 m ("20 metres of fabric") = Modell (25 m) x 0,8
TAFF = (0.62, 0.30, 0.22); TAFF2 = (0.70, 0.52, 0.24)      # Taft (Farben angenommen)
HZ = 2000.0
BX = 1.2                                        # Brennerrohr neben der Flasche
SKY0 = dict(fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
NIGHT_ENV = dict(sunDir=(0.3, -0.6, 0.74), sunCol=(0.50, 0.57, 0.76), skyCol=(0.17, 0.20, 0.29), gndCol=(0.05, 0.055, 0.07), stars=1.0, **SKY0)
MAP_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0, **SKY0)
ROOM_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), stars=1.0, **SKY0)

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

def forest_stage(R, rng, n=4200, rmax=300.0, is_free=free, dense=None, cams=None, radius=5.0):
    """Boden als EIN Netz (Polargitter – keine deckungsgleichen Flaechen, kein Flimmern) und Baeume als Exemplare.
    cams = Kameras (welt.sichtachsen), deren Sichtlinie frei bleiben muss: diese Baeume werden beim Bau weggelassen (statt R.hide)."""
    rs = list(np.arange(0, 150, 5.0)) + [150, 175, 200, 250, 300, 400, 600, 1000, 2500, 9000]; seg = 72
    cols = np.zeros((len(rs) - 1, seg, 3), np.float32)
    for i in range(len(rs) - 1):
        for j in range(seg):
            r = (rs[i] + rs[i + 1]) / 2; a = (j + 0.5) / seg * 2 * math.pi; x, y = r * math.cos(a), r * math.sin(a)
            k = 0.985 + 0.03 * math.sin(x * 0.21 + 1.0) * math.cos(y * 0.17)            # ruhige Tonwerte (kein Strahlenmuster)
            cols[i, j] = np.array((0.17, 0.25, 0.20) if is_free(x, y, 31.0) else (0.085, 0.12, 0.105)) * k
    ground = R.mesh(Geo().revolve([(r, 0.0) for r in rs], seg, cols, smooth=False))
    inst = []; n2, r2 = dense if dense else (0, 1.0)                               # dense = (Anzahl, Radius): dichter Wald um die Mitte
    while len(inst) < n + n2:
        rm = r2 if len(inst) < n2 else rmax
        a, r = rng.uniform(0, 2 * math.pi), rm * math.sqrt(rng.uniform(0.008, 1)); x, y = r * math.cos(a), r * math.sin(a)
        if is_free(x, y): continue
        inst.append([x, y, 0, rng.uniform(13, 19), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
    inst = np.array(inst, np.float32)
    if cams:
        import welt; inst = inst[welt.freihalten(inst, cams, radius=radius, kopf=60.0, ueber=4.0)]
    return ground, R.mesh(tree_geo(), inst)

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

def zu(p, x, y, ang, z=0.0):
    """Weltpunkt p -> Figurkoordinaten (fuer reach=) einer Figur, die bei (x, y, z) mit Winkel ang steht."""
    return I.lokal(p, x, y, z, ang)

BABY_ARM = ((0.30, 0.17, 0.90), (0.27, -0.19, 1.08))          # Petras Haende: unter den Beinen und am Ruecken des Kindes

def baby_lokal(g, z=0.0):
    """Kleinkind quer auf dem Arm (in Figurkoordinaten der Traegerin): sitzt seitlich vor der Brust, nichts steckt im Rumpf."""
    I.put(g, I.cast("baby", sit=True, seat=0.05, legs_fwd=0.30, arms=((0.7, 0.5), (0.7, 0.5)), nod=0.15), 0.27, -0.05, z + 0.88, math.pi / 2)

def mit_baby(g, x, y, ang, z=0.0, **kw):
    """Petra mit dem Kleinkind auf dem Arm."""
    kw.setdefault("reach", BABY_ARM); h = stand(g, "petra", x, y, ang, z, **kw)
    sub = Geo(); baby_lokal(sub); I.put(g, sub, x, y, z, ang); return h

def roty(th, c):
    M = np.eye(4); M[0, 0], M[0, 2], M[2, 0], M[2, 2] = math.cos(th), math.sin(th), -math.sin(th), math.cos(th)
    T1 = np.eye(4); T1[:3, 3] = c; T0 = np.eye(4); T0[:3, 3] = -np.array(c)
    return T1 @ M @ T0

def flick(ta):
    """Ruhiges Flackern (kein Flimmern des ganzen Bildes)."""
    return 0.95 + 0.035 * math.sin(ta * 7.3) + 0.015 * math.sin(ta * 17.0)

def crew4(z=0.16):
    """Die vier der ersten Familie auf der Plattform (stehend, Blick nach aussen): Liste von Geo."""
    out = []
    for key, x, y in (("peter", -0.47, -0.45), ("doris", 0.47, -0.45), ("frank", -0.47, 0.47), ("andreas", 0.47, 0.47)):
        g = Geo(); stand(g, key, x, y, math.atan2(y, x), z, arms=((0.15, 0.25), (0.15, 0.25))); out.append(g)
    return out

WATCH = (2.0, -23.0, 4.35)                                       # Fenster des Nachbarn gegenueber (Mitte)
WX0_, WX1_, WZ0_, WZ1_, WHALB_ = 2.45, 3.55, 3.7, 5.0, 0.60      # Fenster in Hauskoordinaten (x, z), Hoehe der Scheibengardine
W_ZU, W_AUF = WX1_ - 0.25, WX0_ + 0.39                   # Gestalt: ganz hinter der zugezogenen Gardine / im Spalt (eine Schulter bleibt hinter der Gardine)
W_T = (796.2, 797.0, 798.0, 798.75)                              # tritt in den Spalt (0,8 s), sieht hinunter, zieht sich wieder zurueck (0,75 s)

def watcher_fig():
    """Schattenriss am Nachbarfenster (Rueckmeldung 7: nur ein Teil des Oberkoerpers, ein glaubwuerdiger Kopf): flach, dunkel, Mitte bei x = 0 in
    Hauskoordinaten; mit watcher_M(ta) zeichnen. Kopf leicht geneigt (er sieht auf die Strasse hinunter), Hals, abfallende Schultern."""
    g = Geo(); dk = (0.035, 0.03, 0.035); y = -4.0 - 0.125; zs = WZ0_ + WHALB_ + 0.10          # Schulterhoehe: knapp ueber der Scheibengardine
    kopf = I.tr(0.012, y, zs + 0.335) @ I.ry(0.16)
    I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 28, 16), kopf @ I.sc(0.098, 0.010, 0.122))                 # Schaedel
    I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 20, 12), kopf @ I.tr(0.0, 0.0, -0.062) @ I.sc(0.082, 0.010, 0.088))   # Kiefer/Kinn (schmaler)
    for sg in (-1, 1): I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 10, 8), kopf @ I.tr(sg * 0.098, 0.0, -0.012) @ I.sc(0.016, 0.008, 0.030))   # Ohren
    I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 16, 10), I.tr(0.0, y, zs + 0.13) @ I.sc(0.052, 0.010, 0.13))          # Hals
    I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 28, 14), I.tr(0.0, y, zs - 0.10) @ I.sc(0.235, 0.010, 0.17))          # Schultern (fallen zu den Seiten ab)
    I.add(g, Geo().sphere((0, 0, 0), 1.0, dk, 0.0, 28, 14), I.tr(0.0, y, zs - 0.36) @ I.sc(0.215, 0.010, 0.30))          # Rumpf (hinter der Scheibengardine)
    return g

def watcher_M(ta):
    """Die Gestalt gleitet ruhig aus der Deckung der Gardine in den Spalt, bleibt, und zieht sich wieder zurueck (nie ruckartig)."""
    u = ease(ramp(ta, W_T[0], W_T[1])) * (1 - ease(ramp(ta, W_T[2], W_T[3]))); x = mix(W_ZU, W_AUF, u) + 0.012 * math.sin((ta - W_T[1]) * 1.9) * u
    return I.place(5.0, -27.0, 0.0, math.pi) @ I.tr(x, 0.0, -0.02 * (1 - u))

def street_geo(door_open=True, lit=((0, 0),), watcher=False):
    """Haus der ersten Familie von der Strasse aus (allgemeines Modell): Gartenweg, Lattenzaun, Laterne, Nachbarhaeuser, Haeuser
    gegenueber. watcher=True: im Haus gegenueber ein erleuchtetes Fenster mit Gardine und einer Gestalt (Sinnbild)."""
    g = Geo(); gc = (0.12, 0.15, 0.13)
    g.revolve([(r, 0.0) for r in (0, 4, 8, 14, 22, 40, 80, 200, 600, 3000)], 48, gc, smooth=False)
    g.box((-80, -17.5, -0.3), (80, -13.0, 0.05), (0.15, 0.15, 0.17)); g.box((-80, -13.0, -0.3), (80, -12.7, 0.14), (0.30, 0.30, 0.31))          # Strasse, Bordstein
    g.box((-80, -17.8, -0.3), (80, -17.5, 0.14), (0.30, 0.30, 0.31)); g.box((-80, -19.4, -0.3), (80, -17.8, 0.10), (0.22, 0.22, 0.23))          # Bordstein und Gehweg gegenueber
    g.box((-0.7, -12.7, -0.3), (0.7, -4.0, 0.035), (0.34, 0.31, 0.27))                                                                          # Gartenweg
    for x in np.arange(-22, 22.1, 0.5):                                                                                                         # Lattenzaun mit Tor
        if abs(x) < 0.9: continue
        g.box((x - 0.05, -12.5, 0.0), (x + 0.05, -12.44, 0.95), (0.46, 0.38, 0.28))
    g.box((-22, -12.48, 0.62), (-0.9, -12.455, 0.70), (0.40, 0.33, 0.24)); g.box((0.9, -12.48, 0.62), (22, -12.455, 0.70), (0.40, 0.33, 0.24))
    I.put(g, I.house(lit=lit), 0, 0); I.put(g, I.house(9.5, 8.5, 5.2, (0.48, 0.50, 0.46), (0.22, 0.20, 0.22), lit=((2, 1),)), -17, 1.5); I.put(g, I.house(8.5, 8, 5.9, (0.52, 0.46, 0.42), (0.26, 0.16, 0.14), lit=()), 16.5, 0.5)
    if door_open: g.box((-0.44, -4.11, 0.0), (0.44, -4.03, 2.02), (1.0, 0.80, 0.50), 1.5)                                                       # offene Haustuer (Licht; steckt 4 cm in der Tuer)
    I.limb(g, (7.5, -13.4, 0.0), (7.5, -13.4, 4.6), 0.07, 0.05, (0.25, 0.26, 0.28), 8); I.limb(g, (7.5, -13.4, 4.6), (7.5, -14.3, 4.75), 0.04, 0.04, (0.25, 0.26, 0.28), 6)   # Laterne
    g.sphere((7.5, -14.3, 4.66), 0.16, (1.0, 0.90, 0.66), 4.0, 8, 6)
    # Haeuser gegenueber (Front zur Strasse = +y)
    I.put(g, I.house(9.0, 8.0, 5.6, (0.50, 0.47, 0.42), (0.24, 0.17, 0.15), lit=((2, 1),) if watcher else (), detail=False), 5.0, -27.0, 0, math.pi)
    I.put(g, I.house(10.0, 8.5, 5.3, (0.46, 0.48, 0.47), (0.22, 0.20, 0.22), lit=(), detail=False), -14.0, -27.5, 0, math.pi)
    I.put(g, I.house(8.5, 8.0, 5.8, (0.54, 0.48, 0.40), (0.28, 0.17, 0.14), lit=(), detail=False), 23.0, -28.0, 0, math.pi)
    for x in np.arange(-30, 30.1, 0.5):                                                                                                         # Zaun gegenueber
        if abs(x - 5.0) < 0.9: continue
        g.box((x - 0.05, -21.66, 0.0), (x + 0.05, -21.60, 0.9), (0.40, 0.36, 0.30))
    if watcher:                                                                                   # Fenster des Nachbarn (Hauskoordinaten: Front y = -4, nach aussen = -y)
        w_ = Geo(); x0, x1, z0, z1, yw = WX0_, WX1_, WZ0_, WZ1_, -4.0; fr = (0.80, 0.78, 0.72)
        # Schichten von innen nach aussen: Gestalt (watcher_fig, eigenes Netz) – Gardinen – Sprossen. Die Gestalt kann so HINTER der zugezogenen
        # Gardine stehen und in den Spalt treten; die halbhohe Scheibengardine verdeckt den Oberkoerper (man sieht nur Kopf und Schulteransatz).
        for k in range(5):                                                                        # Gardine, zugezogen (Tonwerte als Falten)
            c = (0.62, 0.40, 0.20) if k % 2 == 0 else (0.50, 0.31, 0.15); w_.box((x1 - 0.50 + 0.10 * k, yw - 0.165, z0), (x1 - 0.40 + 0.10 * k, yw - 0.148, z1), c, 0.55)
        for k in range(2):                                                                        # andere Seite: zur Seite gezogen
            c = (0.62, 0.40, 0.20) if k % 2 == 0 else (0.50, 0.31, 0.15); w_.box((x0 + 0.08 * k, yw - 0.165, z0), (x0 + 0.08 + 0.08 * k, yw - 0.148, z1), c, 0.55)
        n_ = 6; xa, xb = x0 + 0.16, x1 - 0.50
        for k in range(n_):                                                                       # Scheibengardine im Spalt (halbe Hoehe), hell
            c = (0.74, 0.66, 0.50) if k % 2 == 0 else (0.64, 0.56, 0.42); w_.box((xa + (xb - xa) * k / n_, yw - 0.162, z0), (xa + (xb - xa) * (k + 1) / n_, yw - 0.150, z0 + WHALB_), c, 0.5)
        w_.box((xa, yw - 0.168, z0 + WHALB_ - 0.012), (xb, yw - 0.146, z0 + WHALB_ + 0.012), (0.50, 0.42, 0.30), 0.3)          # Gardinenstange
        w_.box((x0 - 0.10, yw - 0.22, z0 - 0.10), (x1 + 0.10, yw - 0.03, z0 - 0.03), fr)          # Fensterbank
        w_.box(((x0 + x1) / 2 - 0.035, yw - 0.200, z0), ((x0 + x1) / 2 + 0.035, yw - 0.172, z1), fr); w_.box((x0, yw - 0.196, z0 + 0.78), (x1, yw - 0.176, z0 + 0.85), fr)   # Sprossen davor
        I.put(g, w_, 5.0, -27.0, 0, math.pi)
    tg = tree_geo()
    for x, y, s in ((-7.5, -8.0, 9.0), (9.5, -6.5, 7.0), (-25, 6, 14), (25, 9, 15), (4, 14, 16), (-9, 13, 15), (-6.0, -29.5, 9.0), (14.5, -26, 11), (-24, -30, 14), (10, -36, 15), (-4, -37, 16)): I.put(g, tg, x, y, 0, 0, s)
    return g

def blend(a, b, u):
    if u <= 0.004: return a
    if u >= 0.996: return b
    return (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)

class Schnitte:
    """Gemeinsamer Rahmen fuer c10/c11: die Szene ist eine Liste von Einstellungen SHOTS = [(Beginn, "name")]; jede hat eine
    Methode k_<name>(ta), die ein fertiges Bild liefert und auch XF/2 Sekunden ausserhalb ihres Abschnitts gueltig ist.
    Um jeden Schnitt wird XF Sekunden lang ueberblendet (zwei Bilder gerechnet); nur Anfang und Ende der Szene blenden auf/ab."""
    XF = 0.5

    def frame(self, t):
        ta = t + self.A0; S = self.SHOTS; i = 0
        for k, (t0, _) in enumerate(S):
            if t0 <= ta: i = k
        self.fade = min(ramp(t, 0.0, 0.5), 1 - ramp(ta, self.A1 - 0.5, self.A1)); h = self.XF / 2
        img = getattr(self, "k_" + S[i][1])(ta)
        if i + 1 < len(S) and ta > S[i + 1][0] - h: img = blend(img, getattr(self, "k_" + S[i + 1][1])(ta), ease((ta - S[i + 1][0] + h) / self.XF))
        elif i > 0 and ta < S[i][0] + h: img = blend(getattr(self, "k_" + S[i - 1][1])(ta), img, ease((ta - S[i][0] + h) / self.XF))
        return img

    def fin(self, o, thr=0.85, bloom=1.0):
        self.R.hide = 0.0; self.R.off = None; self.over(o); return self.R.end(o.im if o.used else None, bloom=bloom, thr=thr, fade=self.fade)

    def over(self, o):
        """Schrift, die ueber Schnitte hinweg stehen bleibt (Zeitstrahl)."""
        pass

# ------------------------------------------------------------------------------------------------ Szene
class Zweiter(Schnitte):
    name, out, DUR = "c10-zweiter", "probe-zweiter.mp4", A1 - A0
    A0, A1 = A0, A1
    SHOTS = [(A0, "naeh"), (C_DRIVE, "fahrt"), (C_CLEAR, "licht"), (C_MAP, "karte"), (C_WATCH, "nachbar"), (C_ROOM, "streit_a"), (T_ARGUE, "streit_b"),
             (C_SKY, "hoch"), (C_OUT, "geht"), (C_STOVE, "ofen"), (C_TOWN, "stadt"), (C_TWO, "zwei"), (T_ALONE, "allein"), (C_RIG, "flasche"),
             (C_WHY, "warum"), (C_JET, "strahl"), (C_FOUR, "vier")]

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(31); self.w = w = Welt("poessneck")
        px, py = orte.PN[0], orte.PN[1]
        # ---- Karte: Umland (Strassen, Doerfer, Wald, eine Grenzlinie), Haeuser von Poessneck auf dem gezeichneten Gelaende
        self.U = U = umland.Umland(R, w); self.hp = float(U.hz(px, py)[0])
        self.stadt = R.mesh(Welt.houses(types.SimpleNamespace(osm=w.osm, height=U.hz)))
        self.nah = umland.Fahrt(U, orte.HAUS_S, orte.START, C_DRIVE, C_CLEAR, vor=0.465, kmh=70, people=4)
        self.nah.sichtfrei(dist=44, el=16, seite=32)                                   # Rueckmeldung 7: Baeume bleiben stehen – feste Sichtschneise statt R.hide
        L = np.asarray(U.route(orte.HAUS_S, orte.START), np.float64); dd = np.concatenate([[0], np.cumsum(np.hypot(np.diff(L[:, 0]), np.diff(L[:, 1])))])
        L = L[dd <= 0.62 * dd[-1]]; self.Lk = L                                    # Ort der Versuche unbekannt: nur die Richtung (62 % des Wegs zum spaeteren Startplatz)
        self.hin = umland.Fahrt(U, None, None, C_MAP - 0.3, 792.05, vor=0.22, bis=1.0, L=L, people=4)
        self.rueck = umland.Fahrt(U, None, None, 792.05, C_WATCH + 0.3, vor=0.0, bis=0.86, L=L[::-1], people=4, anfahren=0.12, bremsen=0.0)
        self.dot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32))
        hs = [(x, y, float(U.hz(x, y)[0])) for x, y in (orte.HAUS_S, orte.HAUS_W)]; self.hs = hs
        xs, ys = np.linspace(hs[0][0], hs[1][0], 40), np.linspace(hs[0][1], hs[1][1], 40)
        self.L_apart = R.lines(np.stack([xs, ys, U.hz(xs, ys) + 30.0], 1))
        self.L_2000 = R.lines([np.array([[px, py, self.hp + z] for z in np.linspace(0, HZ, 200)], np.float32)])
        self.L_tick = R.lines([np.array([[px - 60, py, self.hp + z], [px + 60, py, self.hp + z]], np.float32) for z in (500, 1000, 1500, 2000)])

        # ---- Dachkammer
        g, an2 = orte.dachkammer(stoff=TAFF, bahnen=[TAFF, TAFF2, TAFF]); self.an2 = an2; tz = an2["tisch"][2]; mx, my = an2["maschine"][0], an2["maschine"][1]
        g.box((1.52, 1.60, tz), (1.74, 1.615, tz + 0.008), (0.75, 0.75, 0.78)); g.box((1.54, 1.575, tz + 0.004), (1.74, 1.59, tz + 0.012), (0.75, 0.75, 0.78))      # Schere
        g.revolve([(0.0, 0.0), (0.035, 0.0), (0.04, 0.08), (0.0, 0.075)], 10, (0.86, 0.84, 0.78), center=(1.45, 2.18, tz))                                         # Tasse
        I.put(g, I.paper(0.30, 0.42), 1.72, 2.06, tz + 0.004, 0.3)                                                                                                # Schnittmuster
        I.put(g, I.crate(0.5, 0.36, 0.42), 0.55, 1.75); I.rbox(g, (0.36, 1.62, 0.41), (0.74, 1.88, 0.66), (0.42, 0.30, 0.20), 0.02)                                # Radio auf der Kiste
        g.box((0.72, 1.66, 0.47), (0.76, 1.78, 0.62), (0.75, 0.70, 0.55), 0.25); g.box((0.72, 1.80, 0.50), (0.765, 1.85, 0.55), (1.0, 0.75, 0.35), 1.5)
        g.box((0.0, 2.30, 1.38), (0.03, 2.86, 2.04), (0.62, 0.60, 0.54)); g.box((0.01, 2.34, 1.74), (0.045, 2.82, 2.00), (0.24, 0.34, 0.30), 0.05); g.box((0.01, 2.34, 1.44), (0.04, 2.82, 1.68), (0.50, 0.48, 0.43))   # Wandkalender
        I.rbox(g, (1.88, 1.40, 0.0), (2.16, 1.62, 0.05), (0.12, 0.12, 0.13), 0.01)                                                                                 # Fusspedal
        x, y, a = an2["stuhl"]                                                                         # Guenter: Haende vor der Maschine (links auf dem Tisch, rechts auf dem Stoff)
        self.h_gue = stand(g, "guenter", x, y, a, sit=True, lean=0.22, nod=0.35, reach=(zu((mx - 0.20, my - 0.27, tz + 0.05), x, y, a), zu((mx + 0.30, my - 0.24, tz + 0.15), x, y, a)))
        x, y, a = 3.62, 2.78, -math.pi / 2                                                             # Petra fuehrt die Bahn nach: Haende ueber dem Stoff
        self.h_pet = stand(g, "petra", x, y, a, nod=0.3, lean=0.08, reach=(zu((3.80, 2.36, tz + 0.19), x, y, a), zu((3.44, 2.36, tz + 0.19), x, y, a)))
        self.attic = R.mesh(g)
        m = Geo(); mb = (0.22, 0.30, 0.42)                                                             # Motor hinter dem Handrad (lokal zur Maschine, mittig: frei von den Haenden)
        I.limb(m, (0.27, 0.0, 0.065), (0.46, 0.0, 0.065), 0.06, 0.06, mb, 14); I.rbox(m, (0.27, -0.075, -0.012), (0.46, 0.075, 0.02), (0.14, 0.14, 0.15), 0.006)
        I.limb(m, (0.232, 0.0, 0.065), (0.28, 0.0, 0.065), 0.022, 0.022, (0.7, 0.7, 0.72), 10)
        for dz in (-1, 1): I.limb(m, (0.243, 0.0, 0.065 + dz * 0.02), (0.243, 0.0, 0.21 + dz * 0.072), 0.006, 0.006, (0.55, 0.42, 0.28), 5)                        # Riemen
        g = Geo(); I.put(g, m, mx, my, tz, math.pi)
        I.limb(g, (mx - 0.46, my, tz + 0.055), (mx - 0.62, my - 0.10, tz + 0.012), 0.009, 0.009, (0.1, 0.1, 0.1), 5)                                               # Kabel zum Pedal
        I.limb(g, (mx - 0.62, my - 0.10, tz + 0.012), (mx - 0.66, my - 0.42, tz + 0.012), 0.009, 0.009, (0.1, 0.1, 0.1), 5); I.limb(g, (mx - 0.66, my - 0.42, tz + 0.012), (2.02, 1.52, 0.05), 0.009, 0.009, (0.1, 0.1, 0.1), 5)
        self.motor = R.mesh(g); self.p_motor = (mx - 0.365, my, tz + 0.10)
        g = Geo(); g.box((-0.004, -0.004, 0.0), (0.004, 0.004, 0.07), (0.85, 0.85, 0.88), 0.4); self.needle = R.mesh(g); self.p_needle = (mx + 0.155, my, tz + 0.035)
        g = Geo(); cols = np.zeros((10, 20, 3), np.float32)                                            # das fertige Buendel waechst (eine Woche)
        for j in range(20): cols[:, j] = TAFF if (j // 2) % 2 == 0 else tuple(c * 0.86 for c in TAFF)
        g.revolve([(1e-3, -1.0), (0.45, -0.89), (0.78, -0.62), (0.96, -0.26), (1.0, 0.0), (0.96, 0.26), (0.78, 0.62), (0.45, 0.89), (1e-3, 1.0)][:11], 20, cols[:8]); self.bundle = R.mesh(g)

        # ---- Wohnzimmer
        g, an = orte.wohnzimmer(); self.an = an; tx, ty, tz = an["tisch"]
        I.put(g, I.paper(0.42, 0.60), tx - 0.05, ty + 0.1, tz + 0.012, 0.2); I.put(g, I.book(open_=True), tx + 0.2, ty - 0.45, tz + 0.012, 1.2); I.put(g, I.book((0.2, 0.3, 0.45)), tx - 0.2, ty - 0.5, tz + 0.012, 0.4)
        I.put(g, I.bottle(), tx + 0.25, ty + 0.5, tz + 0.012); I.put(g, I.plate_set(), tx - 0.25, ty + 0.48, tz + 0.012)
        self.room = R.mesh(g); st = an["stuehle"]; so = an["sofa"]; se = an["sessel"]; self.fig = {}; self.kopf = {}
        self.leben = Leben(R)                                                                 # Mikrobewegungen (Punkt 27) in den Wohnzimmer-Einstellungen
        def F(name, key, x, y, ang, z=0.0, extra=None, **kw):
            def bau(d):
                g = Geo(); h = stand(g, key, x, y, ang, z, **plus(kw, d))
                if extra: extra(g, x, y, ang)
                return g, h
            g, self.kopf[name] = bau({}); self.fig[name] = R.mesh(g); self.leben.add(self.fig[name], lambda d: bau(d)[0])
        hz_ = lambda key: 0.46 + 0.09 * I.CAST[key]["h"] / 1.75
        schoss = lambda key, d=0.0: ((0.24 + d, 0.11, hz_(key) + 0.12), (0.24 + d, -0.11, hz_(key) + 0.12))                 # Haende im Schoss
        tisch = lambda: ((0.40, 0.13, tz + 0.05), (0.40, -0.13, tz + 0.05))                                               # Haende auf der Tischplatte
        # Haltung A (798.8-803.0): nichts geht mehr – zwei am Tisch, Doris im Sessel, Petra mit den Kleinen und Frank auf dem Sofa, Andreas auf dem Teppich
        F("peter_a", "peter", st[1][0] + 0.06, st[1][1], st[1][2], sit=True, lean=0.34, nod=0.55, reach=tisch())
        F("guenter_a", "guenter", st[3][0] - 0.06, st[3][1], st[3][2], sit=True, lean=-0.12, nod=0.2, turn=-0.5, reach=schoss("guenter"))
        F("doris", "doris", se[0], se[1], se[2], sit=True, seat=0.47, nod=0.4, lean=0.05, reach=schoss("doris", 0.02))
        def lap(g, x, y, ang): I.put(g, I.cast("baby", sit=True, seat=0.05, legs_fwd=0.28, arms=((0.6, 0.5), (0.6, 0.5)), nod=0.2), x + 0.20 * math.cos(ang), y + 0.20 * math.sin(ang), 0.54, ang)
        F("petra", "petra", so[1][0], so[1][1], so[1][2], sit=True, seat=0.47, nod=0.25, turn=-0.5, reach=((0.36, 0.17, 0.80), (0.36, -0.17, 0.80)), extra=lap)
        F("sohn", "sohn", so[2][0] + 0.05, so[2][1] - 0.02, so[2][2], sit=True, seat=0.47, legs_fwd=0.34, arms=((0.4, 0.8), (0.4, 0.8)), nod=0.5, lean=-0.1)
        F("frank", "frank", so[0][0], so[0][1], so[0][2], sit=True, seat=0.47, nod=0.3, turn=0.5, lean=-0.08, reach=schoss("frank", 0.02))
        F("andreas", "andreas", 2.25, 0.80, 0.6, 0.012, sit=True, seat=0.03, nod=0.35, lean=0.1, arms=((0.9, 1.0), (0.9, 1.0)))
        # Haltung B (803.0-811.4): die beiden Maenner streiten, stehend hinter dem Tisch, mit grossen Gesten
        F("peter_b", "peter", 3.05, 3.25, 0.05, lean=0.14, reach=((0.52, 0.30, 1.30), (0.46, -0.34, 1.02)))
        F("guenter_b", "guenter", 4.45, 3.3, math.pi - 0.1, lean=-0.06, turn=0.0, reach=((0.30, 0.52, 1.36), (0.34, -0.50, 0.98)))
        F("guenter_b2", "guenter", 4.45, 3.3, math.pi - 0.1, lean=0.0, turn=0.7, reach=(zu((3.9, 2.95, 1.32), 4.45, 3.3, math.pi - 0.1), (0.16, -0.36, 0.95)))    # zeigt auf die Seinen
        # Ofen (821.4-824.9): Peter kniet davor, Doris bringt Stoff
        def bundle(bx_, by_, bz_, s=1.0):
            return lambda g, x, y, ang: I.add(g, Geo().sphere((0, 0, 0), 1.0, TAFF, 0.0, 14, 8), I.tr(bx_, by_, bz_) @ I.sc(0.22 * s, 0.17 * s, 0.11 * s))
        x, y, a = 4.28, 3.22, 0.85
        F("peter_o", "peter", x, y, a, kneel=True, lean=0.3, nod=0.2, reach=(zu((4.52, 3.80, 0.62), x, y, a), zu((4.72, 3.56, 0.62), x, y, a)), extra=bundle(4.63, 3.69, 0.60, 0.8))
        x, y, a = 3.62, 4.02, -0.15
        F("doris_o", "doris", x, y, a, nod=0.3, reach=(zu((4.02, 4.17, 1.00), x, y, a), zu((4.02, 3.78, 1.00), x, y, a)), extra=bundle(4.04, 3.97, 1.08, 1.2))
        g = Geo()
        for x, y, s in ((3.75, 3.2, 1.1), (3.45, 3.5, 0.8)): I.add(g, Geo().sphere((0, 0, 0), 1.0, TAFF2, 0.0, 14, 8), I.tr(x, y, 0.10 * s) @ I.sc(0.30 * s, 0.24 * s, 0.11 * s))
        I.put(g, I.paper(0.3, 0.42), 4.1, 2.95, 0.02, 0.7); self.heap = R.mesh(g)
        # Haltung C (827.8-831.7): zu zweit am Tisch, zwei Stuehle leer; D (831.7-834.5): Peter allein ueber den Buechern
        F("peter_c", "peter", st[1][0] + 0.06, st[1][1], st[1][2], sit=True, lean=0.26, nod=0.45, reach=tisch())
        F("doris_c", "doris", st[0][0] + 0.06, st[0][1], st[0][2], sit=True, lean=-0.08, nod=0.35, turn=0.5, reach=schoss("doris"))
        x, y, a = st[1][0] + 0.06, st[1][1], st[1][2]
        F("peter_d", "peter", x, y, a, sit=True, lean=0.30, nod=0.4, reach=(zu((tx - 0.12, ty + 0.36, tz + 0.06), x, y, a), zu((tx - 0.10, ty - 0.02, tz + 0.06), x, y, a)))

        # ---- vor dem Haus: die zweite Familie geht (818.0-821.4), der Nachbar am Fenster (794.0-798.8)
        g = street_geo(); stand(g, "peter", 0.0, -4.55, -math.pi / 2, arms=((0.1, 0.2), (0.1, 0.2)), nod=0.15); self.street = R.mesh(g)
        self.zy = {}; self.walk = {}
        for name, key, tempo, kw in (("guenter", "guenter", "walk", {}), ("sohn", "sohn", "walk", {}), ("petra", "petra", "walk", dict(reach=BABY_ARM)),
                                     ("peter_t", "peter", "walk", dict(reach=((0.10, 0.33, 1.66), None))), ("guenter_t", "guenter", "walk", dict(reach=((0.10, 0.33, 1.62), None)))):
            zy, gs = I.gangphasen(key, 12, tempo, **kw)
            if name == "petra": [baby_lokal(q) for q in gs]
            self.zy[name] = zy; self.walk[name] = [R.mesh(q) for q in gs]
        g = street_geo(door_open=False, lit=(), watcher=True); I.put(g, orte.gespann(people=0), 7.6, -15.0, 0.05, 0.0)
        self.n_pts = [(-1.15, -12.15), (8.9, -13.6), (9.5, -13.35), (3.4, -13.8), (4.5, -13.85)]
        x, y = self.n_pts[0]; stand(g, "doris", x, y, -0.4, turn=-1.2, reach=(None, (0.36, -0.12, 1.0)))                 # am Tor, schaut die Strasse hinunter
        x, y = self.n_pts[1]; mit_baby(g, x, y, 2.9, nod=0.2); x, y = self.n_pts[2]; stand(g, "sohn", x, y, 3.0, arms=((0.2, 0.3), (0.2, 0.3)), nod=0.3)
        x, y = self.n_pts[3]; stand(g, "frank", x, y, -1.45, lean=0.12, reach=((0.36, 0.14, 0.98), (0.36, -0.14, 0.98)))  # ziehen die Plane ueber den Haenger
        x, y = self.n_pts[4]; stand(g, "andreas", x, y, -1.7, reach=((0.30, 0.12, 0.95), (0.30, -0.12, 0.95)))
        self.street_n = R.mesh(g); self.watcher = R.mesh(watcher_fig())
        g = Geo(); I.capsule(g, (-1.05, 0.37, 0.0), (1.05, 0.37, 0.0), 0.20, 0.20, TAFF, 16); self.sack = R.mesh(g)        # das zusammengerollte Buendel auf den Schultern

        # ---- Lichtung (Versuche), Ballon, Zubehoer
        self.ground, self.trees = forest_stage(R, rng)
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.four = [R.mesh(q) for q in crew4()]
        self.ropes = R.lines(balloon_ropes()); self.rails = R.lines(mo.rails())
        self.ropes_hi = R.lines([r + np.array([px, py, self.hp + HZ], np.float32) for r in balloon_ropes() + mo.rails()])
        self.car_cl = (-9.0, -21.0, 1.05)
        car = I.car(orte.AUTO, lights=False, people=0); I.put(car, I.trailer(load=0.12), -2.1 - 1.95, 0)
        g = Geo(); I.put(g, car, self.car_cl[0], self.car_cl[1], 0, self.car_cl[2])
        I.put(g, I.crate(0.7, 0.45, 0.4), 3.6, -3.4, 0, 0.4); I.put(g, I.crate(0.5, 0.4, 0.3), -3.2, 3.6, 0, 1.1)
        g.revolve([(1e-3, 0.0), (0.10, 0.0), (0.10, 0.22), (0.05, 0.26), (1e-3, 0.34)], 10, (0.30, 0.32, 0.30), center=(3.3, -2.7, 0)); g.sphere((3.3, -2.7, 0.2), 0.05, (1.0, 0.85, 0.55), 3.0, 8, 6)   # Sturmlaterne
        self.lantern = (3.3, -2.7, 0.5); self.props = R.mesh(g)
        # alle acht stehen dabei (wer wo stand: angenommen); drei Aufstellungen fuer den Zeitraffer
        def gruppe(spec):
            g = Geo(); pts = []; einzeln = []
            for key, x, y, kw in spec:
                a = math.atan2(-y, -x) + kw.pop("da", 0.0); q = Geo()
                if key == "peter_b":   stand(q, "peter", x, y, a, 0.16, nod=-0.2, reach=(zu((-0.12, -0.10, 1.50), x, y, a, 0.16), None))        # auf der Plattform am Brenner
                elif key == "petra":   mit_baby(q, x, y, a, **kw)
                else:                  stand(q, key, x, y, a, **kw)
                I.add(g, q); einzeln.append(q)
                if key != "peter_b": pts.append((x, y, 0.0, 0.38 * I.CAST[key]["h"] / 1.75))
            return R.mesh(g), pts, einzeln
        up_ = dict(arms=((0.25, 0.4), (0.2, 0.3)), nod=-0.4, lean=-0.05)
        A_ = [("peter_b", -0.47, -0.45, {}), ("guenter", 2.7, 1.5, dict(reach=((0.30, 0.20, 1.72), None), nod=-0.45, lean=-0.06)), ("doris", -3.3, -2.6, dict(reach=((0.27, 0.06, 1.14), (0.27, -0.06, 1.14)), nod=-0.3)),
              ("petra", 4.4, -2.9, dict(nod=-0.2)), ("sohn", 4.95, -2.2, dict(arms=((0.2, 0.3), (0.9, 0.5)), nod=-0.4)), ("frank", -4.3, 1.2, dict(up_)), ("andreas", -3.7, 2.4, dict(up_)),
              ("baby", 0, 0, {})]
        self.cl = [gruppe([s for s in A_ if s[0] != "baby"])]
        self.cl_one = [R.mesh(q) for q in self.cl[0][2]]
        B_ = [("peter", -1.9, -1.3, dict(arms=((1.2, 0.5), (0.3, 0.4)), nod=-0.3)), ("guenter", 1.5, -1.8, dict(lean=0.25, reach=((0.45, 0.15, 0.85), (0.45, -0.15, 0.85)))), ("doris", 3.6, 1.6, dict(up_)),
              ("petra", -4.6, -1.0, dict(nod=-0.2)), ("sohn", -5.1, -1.7, dict(nod=-0.3)), ("frank", 2.6, -3.6, dict(up_)), ("andreas", -2.6, 3.2, dict(up_))]
        C_ = [("peter", 1.7, 1.2, dict(lean=0.2, reach=((0.5, 0.12, 1.0), (0.5, -0.12, 1.0)))), ("guenter", -2.2, 1.6, dict(arms=((0.3, 0.5), (1.3, 0.6)), nod=-0.35)), ("doris", -3.9, -2.2, dict(up_)),
              ("petra", 3.9, -3.4, dict(nod=-0.2)), ("sohn", 3.3, -3.9, dict(nod=-0.3)), ("frank", -1.4, -3.3, dict(up_)), ("andreas", 4.6, 0.6, dict(up_))]
        self.cl += [gruppe(B_), gruppe(C_)]
        g = Geo()                                                                           # mehr Flaschen, andere Brennstoffe (einzeln zuschaltbar: je 1 Netz)
        for k in range(4): I.put(g, I.gas_bottle(), 2.4 + 0.42 * k, -1.9 - 0.12 * k, 0)
        self.more_b = R.mesh(g); g = Geo()
        I.rbox(g, (-2.9, -2.2, 0.0), (-2.5, -2.05, 0.48), (0.30, 0.34, 0.26), 0.02); I.rbox(g, (-2.8, -2.17, 0.46), (-2.62, -2.08, 0.54), (0.2, 0.22, 0.18), 0.01)            # Kanister
        I.rbox(g, (-3.5, -2.3, 0.0), (-3.1, -2.15, 0.48), (0.34, 0.30, 0.22), 0.02); I.rbox(g, (-3.4, -2.27, 0.46), (-3.22, -2.18, 0.54), (0.2, 0.2, 0.16), 0.01)
        g.revolve([(1e-3, 0.0), (0.29, 0.0), (0.29, 0.86), (1e-3, 0.86)], 18, (0.20, 0.30, 0.42), center=(-3.2, -1.3, 0), smooth=False)                      # Fass
        self.more_f = R.mesh(g)
        self.scale20 = R.lines([np.array([[13.0, -2.0, mo.MOUTH_Z], [13.0, -2.0, mo.MOUTH_Z + 20.0]], np.float32)] + [np.array([[12.3, -2.0, mo.MOUTH_Z + z], [13.7, -2.0, mo.MOUTH_Z + z]], np.float32) for z in (0, 5, 10, 15, 20)])
        g = Geo(); g.sphere((0, 0, 0), 1.0, (0.96, 0.95, 0.86), 1.0, 24, 14); self.moon = R.mesh(g)

        # ---- Familie Wetzel auf der Stahlplatte in 2000 m (Haltung angenommen)
        g = Geo(); x, y, a = -0.47, -0.42, math.atan2(-0.42, -0.47)
        stand(g, "guenter", x, y, a, 0.16, nod=0.25, lean=0.05, reach=(None, zu((-0.70, -0.70, 1.18), x, y, a, 0.16)))             # eine Hand am Eckpfosten
        mit_baby(g, 0.47, 0.42, math.atan2(0.42, 0.47) + 2.6, 0.16, nod=0.3)
        stand(g, "sohn", 0.42, -0.40, 2.3, 0.16, nod=0.3, arms=((0.9, 0.9), (0.9, 0.9)), lean=0.1); self.wetz = R.mesh(g)

        # ---- Gasflasche: Kippgestell auf der Lichtung, Peter allein
        self.bc = (0.0, 0.0, 0.9); g = Geo(); red = (0.62, 0.20, 0.16); st_ = (0.30, 0.30, 0.33)
        g.revolve([(1e-3, 0.40), (0.13, 0.41), (0.15, 0.46), (0.15, 1.28), (0.11, 1.38), (0.045, 1.42), (0.045, 1.50)], 24, red)
        g.revolve([(0.12, 0.34), (0.12, 0.42)], 18, tuple(c * 0.7 for c in red))
        g.box((-0.05, -0.03, 1.49), (0.05, 0.03, 1.60), (0.72, 0.62, 0.30)); g.box((-0.10, -0.012, 1.55), (0.10, 0.012, 1.585), (0.2, 0.2, 0.22))
        g.revolve([(0.14, 0.84), (0.175, 0.84), (0.175, 0.96), (0.14, 0.96)], 24, st_, smooth=False)                                  # Schelle (dreht mit)
        self.bottle = R.mesh(g)
        g = Geo(); g.revolve([(1e-3, 0.47), (0.135, 0.47), (0.135, 1.0), (1e-3, 1.0)], 20, (0.16, 0.36, 0.72), 0.5, smooth=False); self.liquid = R.mesh(g)
        g = Geo(); g.revolve([(1e-3, 0.90), (0.135, 0.90), (0.135, 1.27), (0.10, 1.365), (0.035, 1.41), (1e-3, 1.41)], 20, (0.16, 0.36, 0.72), 0.5, smooth=False); self.liquid2 = R.mesh(g)   # auf dem Kopf: Fluessigkeit am Ventil
        g = Geo()
        for sy in (-1, 1):                                                                                                           # zwei Boecke, Achse, Kurbel
            for sx in (-1, 1): I.limb(g, (sx * 0.30, sy * 0.28, 0.0), (0.0, sy * 0.28, 0.93), 0.022, 0.022, st_, 8)
            I.limb(g, (0.0, sy * 0.165, 0.9), (0.0, sy * 0.36, 0.9), 0.018, 0.018, (0.5, 0.5, 0.52), 8)
        I.limb(g, (-0.30, -0.28, 0.25), (-0.30, 0.28, 0.25), 0.016, 0.016, st_, 6); I.limb(g, (0.30, -0.28, 0.25), (0.30, 0.28, 0.25), 0.016, 0.016, st_, 6)
        I.limb(g, (0.0, -0.36, 0.9), (0.0, -0.41, 0.9), 0.05, 0.05, (0.2, 0.2, 0.22), 12)                                               # Kurbelgriff
        g.revolve([(0.09, 0.0), (0.09, 1.3), (0.12, 1.36), (0.12, 1.45)], 16, (0.26, 0.27, 0.30), center=(BX, 0, 0))                  # Brennerrohr
        g.revolve([(1e-3, 0.0), (0.26, 0.0), (0.26, 0.04), (1e-3, 0.04)], 16, (0.2, 0.2, 0.22), center=(BX, 0, 0), smooth=False)
        I.put(g, I.gas_bottle(), 2.4, 1.5, 0); I.put(g, I.gas_bottle(), 2.82, 1.4, 0); I.put(g, I.crate(0.6, 0.4, 0.3), -2.7, 1.7, 0, 0.5)
        self.stand_m = R.mesh(g)
        self.dots = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((400, 7), np.float32)); self.vap = rng.uniform(0, 1, (60, 4))
        self.pk = (-0.64, -0.50); a = math.atan2(-0.44 - self.pk[1], 0.0 - self.pk[0])
        g = Geo(); stand(g, "peter", self.pk[0], self.pk[1], a, kneel=True, lean=0.16, nod=0.15, reach=(zu((-0.03, -0.44, 0.95), self.pk[0], self.pk[1], a), None), arms=((0.7, 0.9), (0.7, 0.9)))
        self.peter_k = R.mesh(g)                                                             # kniet an der Kurbel
        self.pj = (-1.9, -0.9); g = Geo(); stand(g, "peter", self.pj[0], self.pj[1], 0.3, lean=-0.14, step=-0.5, reach=((0.30, 0.10, 1.66), None), arms=((0.3, 0.4), (0.5, 0.9)))
        self.peter_j = R.mesh(g)                                                             # weicht vor der Flamme zurueck, Arm vor dem Gesicht

    # ------------------------------------------------------------------------------------------------ Hilfen
    def head(self, o, s, a, sub=None, col=TEXT, size=40):
        o.text((96, 92), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
        if sub: o.text((96, 92 + size + 12), sub, "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 3.0)

    def G(self, ta, a, b, k=0.5):
        return tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)

    def over(self, o):
        ta = self.ta
        Z.geschichte(o, ta, 834.7, 840.6, bisher=[("idee", "THE DECISION", 835.0), ("ballon1", "BALLOON 1 IS SEWN", 835.4)], jetzt=("juni79", "PETER FINDS THE MISTAKE"), oben=["idee"], spannen=[(Z.D["ballon1"] + 0.04, Z.D["juni79"] - 0.04, "≈ BALLOON 2 · MONTHS OF TESTS", 835.9)])

    def frame(self, t):
        self.ta = t + A0; return Schnitte.frame(self, t)

    # ------------------------------------------------------------------------------------------------ Dachkammer
    def k_naeh(self, ta):
        R = self.R; m2 = self.an2["mitte"]; pm = self.p_motor; o = Overlay()
        K = [(A0, (m2[0], m2[1], 1.0, 7.8, -40, 20)), (760.2, (m2[0], m2[1], 1.0, 6.4, -26, 18)), (761.8, (pm[0] + 0.22, pm[1] - 0.05, pm[2], 2.6, -62, 30)), (763.2, (pm[0] + 0.22, pm[1] - 0.05, pm[2], 2.4, -68, 28)),
             (764.5, (m2[0] + 0.25, m2[1] - 0.3, 0.9, 6.2, -36, 19)), (C_DRIVE + 0.4, (m2[0] + 0.25, m2[1] - 0.3, 0.9, 5.9, -40, 18))]
        cam = campath(K, ta); o.cam = cam; R.env.update(**ROOM_ENV)
        wk = ramp(ta, 763.5, 765.3); s = 0.26 + 0.34 * ease(wk)
        Mb = I.tr(3.25, 0.85, 0.40 * s) @ I.sc(1.25 * s, 1.0 * s, 0.42 * s)
        Mn = np.eye(4); Mn[:3, 3] = (self.p_needle[0], self.p_needle[1], self.p_needle[2] + 0.02 * (1 + math.sin(ta * 55.0)))
        orte.licht(R, self.an2, [self.attic, self.motor, (self.bundle, Mb)]); R.begin(cam, fog=0.0, innen=True)
        R.draw(self.attic); R.draw(self.motor, glow=self.G(ta, 760.4, 763.2, 0.6)); R.draw(self.needle, Mn); R.draw(self.bundle, Mb, glow=tuple(0.10 * wk * (1 - ramp(ta, 765.3, 765.8)) * c for c in AM))
        o.tag(self.p_motor, "ELECTRIC MOTOR", pulse(ta, 761.0, 763.2), 200, -150, 24, AMBER)
        a = pulse(ta, 763.5, C_DRIVE - 0.1, 0.3, 0.3)                                # eine Woche: sieben Tage fuellen sich, das Buendel waechst
        if a > 0:
            n = wk * 7.0; x0 = W / 2 - 3.5 * 46 + 5
            o.plate((x0 - 26, 936, x0 + 7 * 46 + 16, 1010), a)
            for k in range(7):
                f = float(np.clip(n - k, 0, 1)); c = tuple(int(mix(60, q, f)) for q in AMBER) if f > 0 else (52, 62, 82)
                o.plate((x0 + k * 46, 950, x0 + k * 46 + 36, 968), a, fill=c, border=c, radius=3)
            o.text((W / 2, 980), "ONE WEEK OF SEWING", "Inter-SemiBold.otf", 17, TEXT_DIM, a, "m", 3.0)
        o.note("Interior and figures are generic models – not the real rooms or people · sewing machine, motor and fabric colours assumed", pulse(ta, A0 + 0.8, 763.2))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ Fahrt hinaus (nah)
    def k_fahrt(self, ta):
        R = self.R; cam = self.nah.cam(ta, dist=44, el=16, seite=32); o = Overlay(cam)
        R.env.update(**MAP_ENV); R.shadow(None); R.hide = 0.0; R.lights = [self.nah.licht(ta)]
        R.begin(cam); self.U.ground(); self.U.draw(cam, ta=ta); self.nah.draw(cam, ta); R.hide = 0.0
        o.note("Roads, villages, forest: today's map (© OpenStreetMap contributors) · houses, trees and car schematic · the route actually driven is not documented", pulse(ta, C_DRIVE + 0.3, C_CLEAR - 0.3))
        return self.fin(o, thr=0.75)

    # ------------------------------------------------------------------------------------------------ Lichtung
    def k_licht(self, ta):
        R = self.R; o = Overlay()
        K = [(C_CLEAR - 0.3, (0, 0, 5, 48, -8, 5)), (772.2, (0, 0, 10, 62, 2, 2)), (776.6, (0, 0, 11, 70, 9, 1)), (778.4, (-2.4, 0, 2.6, 15, 16, 7)), (781.2, (-1.8, 0, 2.3, 11.5, 22, 6)),
             (783.2, (0.2, -0.6, 2.0, 21, 26, 10)), (784.9, (0.2, -0.6, 2.2, 23, 28, 10)), (786.2, (0, 0, 9, 58, 26, 4)), (C_MAP + 0.3, (0, 0, 9, 60, 22, 4))]
        cam = campath(K, ta); o.cam = cam; d = cam.dist; fl = flick(ta); R.shadow(None)
        q = (ta - TL0) / NACHT; tl = 0.0 < q < (TL1 - TL0) / NACHT + 0.3; k = int(max(q, 0)); f = q - k if tl else 0.5
        env = dict(NIGHT_ENV); herbst = schnee = 0.0; arr = 0
        if tl:
            day = max(0.0, math.cos(2 * math.pi * f)) ** 3 * ramp(ta, TL0, TL0 + 0.3) * (1 - ramp(ta, TL1 - 0.2, TL1 + 0.2))        # kurze Daemmerung zwischen den Naechten
            env["fogCol"] = tuple(mix(a, b, 0.5 * day) for a, b in zip(NIGHT, (0.36, 0.33, 0.40))); env["zenith"] = tuple(mix(a, b, 0.5 * day) for a, b in zip(SKY0["zenith"], (0.10, 0.14, 0.26)))
            env["stars"] = 1 - day; env["skyCol"] = tuple(c * (1 + 0.8 * day) for c in NIGHT_ENV["skyCol"])
            herbst = float(np.interp(q, [0.5, 1.4, 2.2, 5.5], [0, 1, 0, 0])); schnee = float(np.interp(q, [1.9, 2.5, 3.3, 4.0], [0, 1, 1, 0])); arr = (k + (1 if f > 0.5 else 0)) % 3 if q > 0.5 else 0
            up = 0.40 + 0.60 * math.sin(math.pi * min(max(f, 0.0), 1.0)) ** 0.7
        else: up = ramp(ta, 765.6, 771.6) if ta < TL0 else 1.0
        R.env.update(**env)
        jet = 0.38 + 0.12 * ramp(ta, 785.2, 789.5); b = jet * fl * ramp(ta, 767.2, 769.0) * (ramp(up, 0.3, 0.6) if tl else 1.0)
        R.lights = [((0, 0, 3.2), 70.0, tuple(2.3 * b * c for c in (1.0, 0.56, 0.22))), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7)), (self.lantern, 7.0, (0.8, 0.62, 0.36))]
        R.begin(cam, fog=0.0042 if d < 30 else 0.0030, sky=1.0)
        if tl:                                                                       # Mond zieht je Nacht einmal ueber den Himmel (im Blickfeld, ueber den Baeumen)
            az = math.radians(cam.az + mix(-17.0, 17.0, f)); el = math.radians(5.0 + 13.0 * math.sin(math.pi * f)); r = 3000.0
            p = cam.eye + r * np.array([math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el)])
            R.draw(self.moon, I.place(p[0], p[1], p[2], 0.0, 42.0), lit=0, emis=1.5, alpha=min(0.999, max(0.0, 7 * f * (1 - f) - 0.25)) * ramp(ta, TL0, TL0 + 0.3) * (1 - ramp(ta, TL1 - 0.2, TL1 + 0.2)), depth_write=False)
        tg = (0.34, 0.25, 0.10, 0.38 * herbst) if herbst > schnee else (0.62, 0.68, 0.80, 0.80 * schnee)
        tt = (0.42, 0.28, 0.08, 0.40 * herbst) if herbst > schnee else (0.70, 0.76, 0.88, 0.42 * schnee)
        R.draw(self.ground, tint=tg); R.draw(self.trees, tint=tt); R.draw(self.props)
        grp, pts, _ = self.cl[arr]; c_, s_ = math.cos(self.car_cl[2]), math.sin(self.car_cl[2])
        I.schatten(R, cam, pts + [(self.car_cl[0] - 2.0 * c_, self.car_cl[1] - 2.0 * s_, 0.0, 4.6, 1.15, self.car_cl[2]), (0.0, 0.0, 0.0, 1.1)], 0.5)
        hgt = SC * (0.10 + 0.90 * up); wid = SC * (0.75 + 0.25 * up); br = 1.0 + 0.010 * math.sin(ta * 1.7) * up
        M = np.diag([wid * br, wid * br, hgt, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - hgt)
        R.draw(self.env, M, emis=0.35 + 0.55 * b, glow=self.G(ta, 772.2, 776.9, 0.22))
        R.draw(self.platform, glow=self.G(ta, 777.4, 781.2, 0.10))
        la = 0.85 * ramp(up, 0.8, 1.0) * (1 - ramp(d, 30.0, 60.0))
        R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, la, 0.4); R.line(self.rails, (0.85, 0.85, 0.80), 1.6, la, 0.5)
        fz = 0.34 + 0.12 * ramp(ta, 785.2, 789.5)
        if b > 0.02:
            Mf = np.diag([0.7, 0.7, fz, 1.0]); Mf[2, 3] = 2.30 * (1 - fz); R.draw(self.flame, Mf, emis=2.4 * fl * min(1.0, b * 3), lit=0)
        if arr == 0 and 781.0 < ta < 785.6:                                          # acht Menschen: leuchten nacheinander auf (Kleinkind auf dem Arm zaehlt mit)
            for i, m in enumerate(self.cl_one): R.draw(m, glow=tuple(0.34 * c * pulse(ta, 781.6 + 0.3 * i, 785.0, 0.25, 0.5) for c in AM))
        else: R.draw(grp, glow=self.G(ta, 777.2, 778.6, 0.10))
        a = ramp(ta, 787.5, 787.9)
        if a > 0: R.draw(self.more_b, alpha=a if a < 1 else 1.0, glow=self.G(ta, 787.5, 788.8, 0.4))
        a = ramp(ta, 788.8, 789.2)
        if a > 0: R.draw(self.more_f, alpha=a if a < 1 else 1.0, glow=self.G(ta, 788.8, C_MAP, 0.4))
        R.line(self.scale20, AMBER, 2.0, pulse(ta, 772.6, 776.6), 1.6, depth=False)
        p = cam.px((13.0, -2.0, mo.MOUTH_Z + 10.0))
        if p: o.text((p[0] + 20, p[1] - 16), "20 M", "InterDisplay-Bold.otf", 34, AMBER, pulse(ta, 772.8, 776.6), "l", 1.0)
        o.tag((6.5 * SC, 0.0, 12.0), "5 MINUTES", pulse(ta, 769.6, 772.2), 150, -30, 22, TEXT)
        o.tag((0.0, 0.0, 2.75), "BURNER", pulse(ta, 779.3, 781.3), 150, -70, 22, AMBER)
        o.tag(self.cl[0][1][0][:2] + (1.95,), "8 PEOPLE", pulse(ta, 783.4, 785.0), 120, -70, 22, AMBER, dot=False)
        o.note("Symbolic scene · second balloon: shape and colours assumed · who stood where is assumed · test site not documented", pulse(ta, C_CLEAR + 0.5, TL0 - 0.2))
        o.note("Time-lapse is symbolic: dates and number of the tests are not documented", pulse(ta, TL0 + 0.2, C_MAP - 0.2))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ Karte: hinaus und zurueck
    def k_karte(self, ta):
        R = self.R; L = self.Lk; c = (L[:, :2].min(0) + L[:, :2].max(0)) / 2; u = (ta - C_MAP) / (C_WATCH - C_MAP)
        cam = Cam((c[0], c[1] - 2500.0, self.hp), mix(33000.0, 30000.0, u), 180.0 + 2.0 * u, 44.0); o = Overlay(cam)
        R.env.update(**MAP_ENV); R.shadow(None); R.lights = []
        R.begin(cam); self.U.ground(); self.U.draw(cam, ta=ta)
        if ta < 792.05: self.hin.draw(cam, ta)
        else: self.rueck.draw(cam, ta, rest=1.0)
        a = pulse(ta, C_MAP, C_WATCH, 0.3, 0.3)
        self.U.labels(o, cam, a, big=("Pößneck",), only=())
        bp = self.U.border_pts[int(np.argmin(np.abs(self.U.border_pts[:, 0] - orte.PN[0] - 4000) + 1e9 * (self.U.border_pts[:, 1] > orte.PN[1])))]
        o.tag((bp[0], bp[1], bp[2] + 40), "THE BORDER", a, -120, -46, 24, RED)
        o.note("Roads: today's map (© OpenStreetMap contributors) · test sites and number of drives are not documented – the route only shows the direction", a)
        return self.fin(o, thr=0.75)

    # ------------------------------------------------------------------------------------------------ Strasse: der Nachbar am Fenster (Sinnbild)
    def k_nachbar(self, ta):
        R = self.R; o = Overlay()
        K = [(C_WATCH - 0.3, (1.4, -14.6, 1.7, 9.4, 180, 8)), (796.0, (1.5, -15.5, 2.0, 9.4, 181, 6)), (798.3, (WATCH[0] - 0.1, WATCH[1], WATCH[2] - 0.15, 7.0, 181, -9)), (C_ROOM + 0.3, (WATCH[0] - 0.1, WATCH[1], WATCH[2] - 0.1, 6.4, 181, -10))]
        cam = campath(K, ta); o.cam = cam; R.env.update(**NIGHT_ENV); R.shadow(None)
        R.lights = [((WATCH[0], WATCH[1] + 0.8, WATCH[2]), 9.0, (1.2, 0.92, 0.55)), ((7.5, -14.3, 4.4), 17.0, (0.62, 0.58, 0.46)), ((-2, -12, 6), 30.0, (0.26, 0.29, 0.38))]
        R.begin(cam, fog=0.004); R.draw(self.street_n); R.draw(self.watcher, watcher_M(ta), lit=0)
        v = 0.55; x1 = 1.9 - v * (ta - C_WATCH); pts = list(self.n_pts) + [(x1, -13.75), (x1 + 1.35, -13.75)]
        I.schatten(R, cam, [(x, y, 0.06, 0.36) for x, y in pts] + [(5.6, -15.0, 0.06, 4.6, 1.15, 0.0)], 0.5)
        for name, x in (("guenter_t", x1), ("peter_t", x1 + 1.35)):                    # die beiden Maenner tragen das Buendel zum Haus (auf der linken Schulter)
            weg = v * (ta - C_WATCH + 3.0); R.draw(self.walk[name][int(weg / self.zy[name] * 12) % 12], I.place(x, -13.75, 0.05, math.pi))
        R.draw(self.sack, I.place(x1 + 0.67, -13.75, 1.64, math.pi))
        o.note("Symbolic scene – no such observer is documented · house, street and figures are generic models", pulse(ta, C_WATCH + 0.4, C_ROOM - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ Wohnzimmer
    def zimmer(self, ta, K, figs, kraft=1.0, extra=(), note=(0, 0), names=(), blasen=()):
        R = self.R; cam = campath(K, ta); o = Overlay(cam); R.env.update(**ROOM_ENV); f = self.fig
        self.leben.update(ta, [f[n] for n, _ in figs])
        orte.licht(R, self.an, [self.room] + [f[n] for n, _ in figs] + list(extra), kraft=kraft); R.begin(cam, fog=0.0, innen=True); R.draw(self.room)
        for n, gl in figs: R.draw(f[n], glow=gl)
        for m in extra: R.draw(m)
        for n, s, a in names:
            p = cam.px(self.kopf[n])
            if p and a > 0: o.text((p[0], p[1] - 84), s, "Inter-Bold.otf", 27, TEXT, a, "m", 2.5)
        blase.wechsel(o, cam, ta, [(t0, t1, self.kopf[n], sym, seite) for t0, t1, n, sym, seite in blasen])       # Wortwechsel als Symbol-Blasen (Rueckmeldung 7)
        o.note("Interior and figures are generic models – not the real rooms or people", pulse(ta, note[0] + 0.4, note[1] - 0.4))
        return self.fin(o)

    def k_streit_a(self, ta):
        m = self.an["mitte"]; Z0 = (0, 0, 0)
        K = [(C_ROOM - 0.3, (m[0] + 0.3, m[1], 1.0, 9.2, -34, 22)), (T_ARGUE + 0.3, (m[0] + 0.5, m[1] + 0.1, 1.0, 8.0, -44, 19))]
        return self.zimmer(ta, K, [(n, Z0) for n in ("peter_a", "guenter_a", "doris", "petra", "sohn", "frank", "andreas")], note=(C_ROOM, T_ARGUE))

    def k_streit_b(self, ta):
        Z0 = (0, 0, 0); G = self.G; zeigt = ta >= 808.3
        K = [(T_ARGUE - 0.3, (3.75, 3.0, 1.25, 6.0, -80, 12)), (807.6, (3.75, 3.0, 1.3, 5.0, -72, 11)), (809.6, (2.5, 2.2, 1.0, 7.2, -66, 15)), (C_SKY + 0.3, (2.3, 2.1, 0.98, 6.6, -62, 14))]
        a = pulse(ta, T_ARGUE + 0.4, 805.1, 0.3, 0.4)                                # Namen nur kurz – danach gehoert der Platz ueber den Koepfen den Sprechblasen
        figs = [("peter_b", G(ta, T_ARGUE + 0.2, 804.8, 0.22)), ("guenter_b2" if zeigt else "guenter_b", tuple(max(x, y) for x, y in zip(G(ta, T_ARGUE + 0.2, 804.8, 0.22), G(ta, 804.8, 808.2, 0.30)))),
                ("doris", Z0), ("petra", G(ta, 808.3, C_SKY, 0.34)), ("sohn", G(ta, 809.3, C_SKY, 0.34)), ("frank", Z0), ("andreas", Z0)]
        # der Streit als Wortwechsel: Peter beharrt auf seinem Ballon – Guenter zweifelt (Fragezeichen), dann sein Nein (im Takt: "no longer believes … is safe")
        bl = ((805.3, 807.5, "peter_b", "ballon", "r"), (806.1, 808.0, "guenter_b", "frage", "l"), (809.7, C_SKY - 0.15, "guenter_b", "nein", "l"))
        return self.zimmer(ta, K, figs, note=(T_ARGUE, C_SKY), names=(("peter_b", "PETER", a), ("guenter_b", "GÜNTER", a)), blasen=bl)

    def k_zwei(self, ta):
        m = self.an["mitte"]; Z0 = (0, 0, 0)
        K = [(C_TWO - 0.3, (m[0] + 0.6, m[1], 0.9, 8.4, -30, 24)), (T_ALONE + 0.3, (m[0] + 0.8, m[1], 0.9, 7.4, -40, 21))]
        return self.zimmer(ta, K, [("peter_c", Z0), ("doris_c", Z0)], note=(C_TWO, T_ALONE))

    def k_allein(self, ta):
        K = [(T_ALONE - 0.3, (3.9, 2.1, 0.95, 5.4, -64, 20)), (C_RIG + 0.3, (3.8, 2.1, 0.95, 4.3, -52, 17))]
        return self.zimmer(ta, K, [("peter_d", self.G(ta, T_ALONE + 0.2, C_RIG, 0.10))], kraft=1.25, note=(T_ALONE, C_RIG))

    def k_ofen(self, ta):
        R = self.R; fl = flick(ta); f = self.fig
        cam = campath([(C_STOVE - 0.3, (4.45, 3.75, 0.7, 3.8, 52, 27)), (C_TOWN + 0.3, (4.5, 3.78, 0.65, 3.2, 60, 23))], ta); o = Overlay(cam); R.env.update(**ROOM_ENV)
        fp = (4.72, 3.72, 0.50)
        R.lights = [(fp, 5.0, tuple(1.7 * fl * c for c in (1.0, 0.52, 0.20))), (self.an["lampe"], 11.0, tuple(0.34 * c for c in orte.WARM)), ((5.2, 0.4, 2.3), 10.0, (0.30, 0.24, 0.17))]
        R.shadow(fp, [f["peter_o"], f["doris_o"], self.heap], dir=(-0.8, -0.45, 0.1), fov=150, soft=0.07)
        R.begin(cam, fog=0.0, innen=True); R.draw(self.room); R.draw(f["peter_o"], glow=tuple(0.06 * c for c in AM)); R.draw(f["doris_o"]); R.draw(self.heap)
        o.note("Interior and figures are generic models – not the real rooms or people", pulse(ta, C_STOVE + 0.4, C_TOWN - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ 2000 m auf einer Stahlplatte
    def k_hoch(self, ta):
        R = self.R; px, py, hp = orte.PN[0], orte.PN[1], self.hp; fl = flick(ta); o = Overlay()
        u = ease(ramp(ta, 813.9, 817.4)); v = ramp(ta, C_SKY - 0.3, 813.9)             # erst nah an der Platte, dann zieht die Kamera zurueck – der Ballon bleibt im Bild
        d = math.exp(mix(math.log(mix(6.5, 7.6, v)), math.log(3800.0), u))
        cam = Cam((px, py, hp + HZ + 1.0 - min(HZ * 0.5, d * 0.27) * u), d, mix(mix(142, 156, v), 177, u), mix(mix(-8, 8, v), 3, u)); o.cam = cam
        R.env.update(**MAP_ENV); R.shadow(None); R.lights = [((px, py - 3, hp + HZ + 3.5), 12.0, (1.3, 1.1, 0.85))]
        F.begin(R, cam, fog=0.00002)                                              # gleitender Ursprung: 24 km vom Kartenursprung und 2000 m hoch -> sonst zittern Ecken (Haarkappe/Kopf)
        self.U.ground(); self.U.draw(cam, ta=ta, roads=ramp(d, 200.0, 1500.0), orte=ramp(d, 200.0, 1500.0), natur=0.0)
        Mp = np.eye(4); Mp[:3, 3] = (px, py, hp + HZ)
        R.draw(self.platform, Mp, glow=self.G(ta, 811.6, 813.9, 0.30)); R.draw(self.wetz, Mp, glow=self.G(ta, C_SKY - 1, 813.0, 0.12))
        R.line(self.ropes_hi, (0.8, 0.8, 0.78), 1.4, 0.8 * (1 - ramp(d, 30.0, 200.0)), 0.4)
        M = np.diag([SC, SC, SC, 1.0]); M[:3, 3] = (px, py, mo.MOUTH_Z * (1 - SC) + hp + HZ)
        R.draw(self.env, M, emis=0.55)
        fa = ramp(d, 300.0, 1500.0)
        if fa > 0: R.draw(R.instances(self.dot, np.array([[px, py, hp + HZ + 10.0, d * 0.0045, 1.0, 0.72, 0.36]], np.float32)), emis=1.5, lit=0, alpha=min(0.999, fa))
        Mf = np.diag([0.8, 0.8, 0.5, 1.0]); Mf[:3, 3] = (px, py, hp + HZ + 2.30 * 0.5); R.draw(self.flame, Mf, emis=2.4 * fl, lit=0)
        far = ramp(ta, 814.6, 816.6)
        R.line(self.L_2000, AMBER, 2.4, far, 1.8, dash=40.0, depth=False); R.line(self.L_tick, AMBER, 2.0, far * ramp(d, 600.0, 2000.0), 1.4, depth=False)
        o.tag((px + 0.7, py - 0.7, hp + HZ + 0.13), "STEEL PLATE", pulse(ta, 811.9, 813.9), 150, 90, 32, AMBER, sub="1.4 × 1.4 m · a clothes line as railing")
        a = pulse(ta, 815.6, C_OUT, 0.5, 0.3)
        p = cam.px((px, py, hp + HZ))
        if p: o.text((p[0] + 34, p[1] - 22), "2,000 M", "InterDisplay-Bold.otf", 54, AMBER, a, "l", 1.0)
        for z in (500, 1000, 1500):
            p = cam.px((px + 60, py, hp + z))
            if p: o.text((p[0] + 44, p[1] - 11), "%s M" % format(z, ","), "Inter-SemiBold.otf", 19, TEXT_DIM, a * ramp(d, 1500.0, 3000.0), "l", 1.5)
        o.tag((px, py, hp), "PÖSSNECK", pulse(ta, 816.2, C_OUT, 0.4, 0.3), -130, -40, 22, TEXT_DIM)
        o.note("Platform size and clothes-line railing: from the literature · figures are generic models · position over the town is symbolic · roads: today's map", pulse(ta, C_SKY + 0.4, C_OUT - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ vor dem Haus: die zweite Familie geht
    def k_geht(self, ta):
        R = self.R; o = Overlay()
        cam = campath([(C_OUT - 0.3, (0.3, -8.3, 1.25, 12.0, 14, 7)), (C_STOVE + 0.3, (0.3, -8.9, 1.2, 9.8, 23, 6))], ta); o.cam = cam; R.env.update(**NIGHT_ENV); R.shadow(None)
        R.lights = [((0.0, -5.2, 2.3), 9.0, tuple(1.1 * c for c in orte.WARM)), ((7.5, -14.3, 4.4), 16.0, (0.85, 0.80, 0.62)), ((-2, -12, 6), 30.0, (0.24, 0.27, 0.36))]
        R.begin(cam, fog=0.004); R.draw(self.street)
        v = 1.05; weg = v * (ta - C_OUT + 3.0); y = -6.6 - v * (ta - C_OUT)
        P = (("guenter", 0.32, y - 0.9), ("petra", -0.30, y), ("sohn", 0.34, y + 0.75))
        I.schatten(R, cam, [(x, yy, 0.05, 0.36) for _, x, yy in P] + [(0.0, -4.55, 0.05, 0.38)], 0.5)
        for name, x, yy in P: R.draw(self.walk[name][int(weg / self.zy[name] * 12) % 12], I.place(x, yy, 0.035, -math.pi / 2), glow=self.G(ta, 818.3, C_STOVE, 0.10))
        o.note("House, street and figures are generic models – not the real places or people", pulse(ta, C_OUT + 0.4, C_STOVE - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ zwei Haeuser, kein Wort mehr
    def k_stadt(self, ta):
        R = self.R; px, py, hp = orte.PN[0], orte.PN[1], self.hp; hs = self.hs
        cam = campath([(C_TOWN - 0.3, (px + 250, py - 250, hp, 2600, 22, 43)), (C_TWO + 0.3, (px + 250, py - 250, hp, 2850, 25, 44))], ta); o = Overlay(cam)
        R.env.update(**MAP_ENV); R.shadow(None); R.lights = []
        R.begin(cam); self.U.ground(); R.draw(self.stadt, glow=(0.03, 0.025, 0.015)); self.U.draw(cam, ta=ta, natur=0.0)
        cut = ramp(ta, 825.3, 826.9)
        R.line(self.L_apart, AMBER, 2.4, 0.9 * (1 - cut), 1.4, dash=60.0, depth=False)
        R.draw(R.instances(self.dot, np.array([[h[0], h[1], h[2] + 16, 24.0, 1.0, 0.80, 0.48] for h in hs], np.float32)), emis=1.7, lit=0)
        a = pulse(ta, C_TOWN + 0.2, C_TWO, 0.3, 0.3)
        o.tag((hs[0][0], hs[0][1], hs[0][2] + 16), "THE STRELZYKS", a, -110, -70, 22); o.tag((hs[1][0], hs[1][1], hs[1][2] + 16), "THE WETZELS", a, 110, -70, 22)
        o.note("Street layout: today's map (© OpenStreetMap contributors) · houses chosen at random – not the real addresses", a)
        return self.fin(o, thr=0.75)

    # ------------------------------------------------------------------------------------------------ Peter allein: die Gasflasche
    def rig(self, ta, K, th, big, cut, peter, glow_b=(0, 0, 0), flow=False):
        R = self.R; cam = campath(K, ta); o = Overlay(cam); fl = flick(ta); R.env.update(**NIGHT_ENV); R.shadow(None)
        pp = self.pk if peter is self.peter_k else self.pj; WF = (1.0, 0.56, 0.22)
        # Punkt 30: die Stichflamme wirft Licht – Hauptlicht in Flammenhoehe (reicht bis zu den Baeumen), dazu ein tiefes Streulicht
        # zwischen Brenner und Peter (Boden, Gesicht, Schultern). Alles mit `big` (Groesse der Flamme) und dem Flackern gekoppelt.
        R.lights = [((BX, -0.3, 2.2 + 2.2 * big), 6.0 + 60.0 * big, tuple((0.5 + 3.0 * big) * fl * c for c in WF)), ((-2.2, -3.2, 3.2), 13.0, (1.05, 0.90, 0.66)), ((0, -30, 30), 90.0, (0.62, 0.68, 0.86)),
                    (((BX + pp[0]) / 2, pp[1] * 0.5 - 0.5, 1.5), 7.0, tuple(0.28 * big * fl * c for c in WF))]
        R.begin(cam, fog=0.0042, sky=1.0); gw = lambda k_: tuple(k_ * big * fl * c for c in WF)
        R.draw(self.ground, glow=gw(0.020)); R.draw(self.trees, glow=gw(0.050)); R.draw(self.props)
        c_, s_ = math.cos(self.car_cl[2]), math.sin(self.car_cl[2])
        I.schatten(R, cam, [(pp[0], pp[1], 0.0, 0.45), (0.0, 0.0, 0.0, 0.45), (BX, 0.0, 0.0, 0.3), (self.car_cl[0] - 2.0 * c_, self.car_cl[1] - 2.0 * s_, 0.0, 4.6, 1.15, self.car_cl[2])], 0.5)
        R.draw(self.stand_m, glow=gw(0.02)); R.draw(peter, glow=tuple(max(a_, b_) for a_, b_ in zip(self.G(ta, C_RIG + 0.3, 838.4, 0.14), gw(0.02))))
        moving = 0.02 < th < math.pi - 0.02; Mb = roty(th, self.bc)
        V = (Mb @ np.array([0.0, 0.0, 1.60, 1.0]))[:3]; B = np.array([BX, 0.0, 0.25]); C = (V + B) / 2 + np.array([0.12, 0.0, mix(0.9, -0.25, th / math.pi)])
        u = np.linspace(0, 1, 110)[:, None]; Hh = (1 - u) ** 2 * V + 2 * u * (1 - u) * C + u ** 2 * B                                     # Schlauch folgt dem Ventil
        D = np.concatenate([Hh, np.full((len(Hh), 1), 0.016), np.tile([[0.62, 0.60, 0.55]], (len(Hh), 1))], 1).astype(np.float32)
        R.draw(R.instances(self.dots, D), emis=0.0, lit=1.0)
        if flow and not moving:                                                       # was durch den Schlauch kommt: wenig Dampf (hell) oder fluessiges Gas (blau, schnell)
            dn = th > 1.5; n = 46 if dn else 10; D = []
            for i in range(n):
                q = ((i / n) + ta * (0.9 if dn else 0.35)) % 1.0; k = q * (len(Hh) - 1); j = int(k); P3 = Hh[j] + (Hh[min(j + 1, len(Hh) - 1)] - Hh[j]) * (k - j)
                D.append([P3[0], P3[1], P3[2], 0.028 if dn else 0.020, *((0.30, 0.62, 1.0) if dn else (0.85, 0.9, 1.0))])
            R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=1.6 if dn else 0.7, lit=0)
        if cut > 0:
            if not moving: R.draw(self.liquid2 if th > 1.5 else self.liquid, Mb if th > 1.5 else None, emis=0.8, alpha=min(0.999, cut))
            if th < 0.02:
                D = []
                for i in range(60):
                    v = self.vap[i]; ang = v[0] * 2 * math.pi; r = 0.11 * math.sqrt(v[1]); z = 1.03 + 0.30 * ((v[2] + ta * 0.12 * (0.5 + v[3])) % 1.0)
                    D.append([r * math.cos(ang), r * math.sin(ang), z, 0.008, 0.85, 0.9, 1.0])
                R.draw(R.instances(self.dots, np.array(D, np.float32)), emis=0.22 * cut, lit=0)
        R.draw(self.bottle, Mb, alpha=1.0 if cut <= 0 else 1.0 - 0.72 * cut, depth_write=cut <= 0, glow=glow_b)
        sx, sz = mix(0.28, 1.15, big), mix(0.14, 1.9 * (0.94 + 0.06 * math.sin(ta * 11)), big)
        Mf = np.diag([sx, sx, sz, 1.0]); Mf[0, 3] = BX; Mf[2, 3] = 1.45 - 2.30 * sz
        R.draw(self.flame, Mf, emis=(1.6 + 2.0 * big) * fl, lit=0)
        o.note("Schematic: generic gas bottle, tilting stand, burner pipe and hose – not the real burner · place and figure are generic models", pulse(ta, C_RIG + 0.5, C_FOUR - 0.4) * (1 - pulse(ta, 834.5, 841.0, 0.2, 0.4)))
        return o, cam, moving

    def k_flasche(self, ta):
        K = [(C_RIG - 0.3, (0.2, 0.0, 0.9, 12.0, -40, 12)), (838.4, (0.3, 0, 0.95, 7.0, -26, 10)), (843.0, (0.45, 0, 1.0, 5.2, -14, 9)), (C_WHY + 0.3, (0.5, 0, 1.1, 5.8, -6, 8))]
        th = math.pi * ease(ramp(ta, 843.0, 844.4)); big = ramp(ta, 844.3, 845.0); o, cam, _ = self.rig(ta, K, th, big, 0.0, self.peter_k, self.G(ta, 843.0, 845.6, 0.25))
        return self.fin(o, 0.85 - 0.05 * big, 1.0 + 0.25 * big)

    def k_warum(self, ta):
        K = [(C_WHY - 0.3, (0.35, 0, 0.95, 3.6, -8, 6)), (850.0, (0.35, 0, 0.95, 3.4, 2, 6)), (C_JET + 0.3, (0.55, 0, 1.0, 4.4, 8, 6))]
        th = math.pi * ease(ramp(ta, 850.2, 852.6)); o, cam, moving = self.rig(ta, K, th, ramp(ta, 852.8, 854.0), ramp(ta, C_WHY, C_WHY + 0.8), self.peter_k, flow=True)
        still = 0.0 if moving else 1.0; blau = (120, 180, 255)
        o.tag((0.10, 0, 1.18), "VAPOUR", pulse(ta, 847.7, 850.1) * still, 150, -90, 22, TEXT)
        o.tag((0.08, 0, 0.66) if th < 1.5 else (0.08, 0, 1.12), "LIQUID GAS", pulse(ta, 846.4, 850.1) if th < 1.5 else pulse(ta, 852.6, C_JET), 150, 150, 22, blau)
        return self.fin(o)

    def k_strahl(self, ta):
        K = [(C_JET - 0.3, (0.5, 0, 1.5, 7.5, -30, 6)), (C_FOUR + 0.3, (0.4, 0, 2.4, 13.0, -18, 3))]
        o, cam, _ = self.rig(ta, K, math.pi, 1.0, 0.0, self.peter_j)
        return self.fin(o, 0.80, 1.25)

    # ------------------------------------------------------------------------------------------------ der Ballon traegt – aber nur vier
    def k_vier(self, ta):
        R = self.R; o = Overlay(); fl = flick(ta)
        cam = campath([(C_FOUR - 0.3, (-5, 0, 8, 44, -12, 4)), (A1, (-3.4, -0.6, 2.8, 14.5, 2, 5))], ta); o.cam = cam; d = cam.dist; R.env.update(**NIGHT_ENV); R.shadow(None)
        R.lights = [((0, 0, 3.2), 70.0, tuple(2.3 * fl * c for c in (1.0, 0.56, 0.22))), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7)), (self.lantern, 7.0, (0.8, 0.62, 0.36))]
        R.begin(cam, fog=0.0042 if d < 30 else 0.0030, sky=1.0)
        R.draw(self.ground); R.draw(self.trees); R.draw(self.props)
        lift = 0.28 + 0.16 * math.sin(ta * 1.3); c_, s_ = math.cos(self.car_cl[2]), math.sin(self.car_cl[2])
        I.schatten(R, cam, [(0.0, 0.0, 0.0, 1.2), (self.car_cl[0] - 2.0 * c_, self.car_cl[1] - 2.0 * s_, 0.0, 4.6, 1.15, self.car_cl[2])], 0.5)
        M = np.diag([SC, SC, SC, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - SC) + lift; R.draw(self.env, M, emis=0.9 * fl)
        Mp = np.eye(4); Mp[2, 3] = lift; R.draw(self.platform, Mp)
        R.lprog["VP"].write((cam.VP @ Mp).T.astype("f4").tobytes()); la = 0.85 * (1 - ramp(d, 30.0, 60.0))
        R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, la, 0.4); R.line(self.rails, (0.85, 0.85, 0.80), 1.6, la, 0.5); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        Mf = np.diag([1.0, 1.0, 1.25, 1.0]); Mf[2, 3] = 2.30 * (1 - 1.25) + lift; R.draw(self.flame, Mf, emis=3.2 * fl, lit=0)
        for m, t0 in zip(self.four, (859.4, 859.8, 860.2, 860.6)): R.draw(m, Mp, glow=tuple(0.36 * c * ramp(ta, t0, t0 + 0.5) * (1 - ramp(ta, 861.4, 862.0)) for c in AM))
        o.note("Symbolic scene · balloon shape and colours assumed · figures are generic models", pulse(ta, C_FOUR + 0.5, A1 - 0.3))
        return self.fin(o)

if __name__ == "__main__":
    run(Zweiter())
