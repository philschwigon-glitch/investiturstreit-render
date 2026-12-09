"""Der dritte Ballon (19:11-21:00 der Aufnahme), Fassung 3 nach Rueckmeldung 5.
Ablauf (im Takt der Mitschrift): beide Familien im Wohnzimmer -> vor dem Haus: groesser als alles zuvor, 1.250 m2 als ausgelegte
Flaeche -> das Land (Karte Rot/Blau), kurz das Bild vom Einkauf -> im Laden: ein paar Meter Stoff -> Karte der DDR: Laeden leuchten
nacheinander auf (keine Fahrten, keine Linien) -> „every dot is one purchase“: nur die Karte mit den Punkten -> im Laden: der
Kaeufer geht, niemand merkt ihn sich -> Dachkammer: Guenter naeht Tag und Nacht (Zeitstrahl) -> der Flickenballon neben dem Haus
(gedacht, 25 m) -> Blick zum Himmel -> Karte: Wind aus Norden / aus Sueden -> Westradio im Wohnzimmer (Windkarte) ->
15. September: Gewitter, Nordwind (Zeitstrahl) -> letzter Stich um 22 Uhr -> das Paket wird verladen (c16 setzt dort an).
Einstellungen blenden ineinander ueber (beide Bilder werden gerechnet), kein Schwarzbild.
Sinnbilder (im Bild gekennzeichnet): Zimmer, Laden, Haus, Figuren, Wagen = allgemeine Modelle; Kaufpunkte = groessere Staedte der DDR
(die wirklichen Laeden sind hier nicht belegt); Groesse des Ballons fuer vier angenommen; Windpfeile und Windkarte schematisch."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, LL
import modelle as mo, innen as I, orte, umland, zeit as Z
import blase
from umland import Umland

A0, A1 = 1150.8, 1260.6
C_OUT, C_BUY, C_SHOP, C_MAP, C_SHOP2, C_SEW, C_BAL, C_SKY, C_WIND, C_RADIO, C_SEP, C_LAST, C_PACK = 1155.6, 1162.1, 1165.4, 1169.9, 1187.7, 1192.5, 1206.7, 1210.9, 1216.8, 1225.5, 1236.0, 1246.1, 1253.8
XF = 0.6                                                   # Dauer der Ueberblendung zwischen zwei Einstellungen
AM = (1.0, 0.62, 0.18)
PAL = [tuple(float(v) for v in c) for c in mo.PALETTE]
PN = orte.PN
SC = 0.8                                                   # Ballon fuer vier: 20 m (angenommen), der neue: 25 m
B_OLD, B_NEW = (22.0, 13.0), (46.0, 13.0)                  # Standorte der gedachten Ballone neben dem Haus
CARPET = (-6.0, 44.0, -36.0, -11.0)                        # 50 m x 25 m = 1.250 m2
HX, HY = 0.0, 6.0                                          # Haus der Kulisse (Front nach Sueden)
CHIM = (HX + 2.25, HY, 9.9)
GESPANN = (-4.0, -6.3, 0.0)                                # Wagen mit Haenger vor dem Haus (x, y, Fahrtrichtung)
# weitere Staedte der DDR fuer die Kaufpunkte (Sinnbild): Laenge, Breite
MORE = [(12.13, 54.09), (11.41, 53.63), (14.33, 51.76), (12.24, 51.84), (13.06, 52.40), (14.55, 52.34), (13.26, 53.56), (13.09, 54.31), (14.99, 51.15), (11.05, 51.90),
        (10.79, 51.50), (10.32, 50.98), (10.70, 50.95), (13.36, 50.92), (12.80, 51.19), (11.86, 51.78), (13.29, 51.43), (14.43, 51.18), (11.44, 53.90), (12.55, 52.41), (12.33, 50.60)]
CHIPS = [("TAFFETA", (0.62, 0.30, 0.22), 1176.7), ("UMBRELLA FABRIC", (0.24, 0.34, 0.56), 1178.6), ("TENT NYLON", (0.86, 0.60, 0.16), 1179.8), ("BED SHEETS", (0.82, 0.80, 0.72), 1180.9)]
PACK_K = [(C_PACK, (-8.2, -5.0, 1.2, 15.5, -44, 11)), (A1, (-9.0, -5.4, 1.1, 11.5, -30, 9))]     # Kamera der letzten Einstellung (c16 beginnt mit ihrem Endbild)

def fig(g, key, x, y, ang, z=0.0, **kw):
    """Figur aus der Besetzung aufstellen; Rueckgabe: Punkt ueber dem Kopf."""
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); return (x, y, z + float(f.head[2]) + 0.24)

def tree(g, x, y, h=9.0, seed=0):
    rng = np.random.default_rng(seed); I.limb(g, (x, y, 0), (x, y, h * 0.45), 0.22, 0.14, (0.16, 0.12, 0.09), 6)
    for k in range(3):
        sp = Geo().sphere((0, 0, 0), 1.0, tuple(c * rng.uniform(0.8, 1.1) for c in (0.07, 0.13, 0.10)), 0.0, 10, 7)
        I.add(g, sp, I.tr(x + rng.uniform(-0.8, 0.8), y + rng.uniform(-0.8, 0.8), h * (0.5 + 0.2 * k)) @ I.sc(h * 0.30, h * 0.30, h * 0.26))

def bundle(colors=PAL, w=1.0, d=1.3, h=0.55):
    """Die zusammengelegte Huelle als verschnuertes Paket (Sinnbild), Mitte unten im Ursprung. Lagen stossen stumpf aneinander."""
    g = Geo(); n = 6
    for i in range(n):
        for j in range(3): I.rbox(g, (-w / 2 + 0.012 * i, -d / 2 + d / 3 * j - 0.005, h / n * i - 0.005), (w / 2 - 0.012 * i, -d / 2 + d / 3 * (j + 1) + 0.005, h / n * (i + 1) + 0.005), tuple(c * 0.9 for c in colors[(i * 3 + j * 5) % len(colors)]), 0.02)
    for y in (-d / 4, d / 4): g.box((-w / 2 - 0.02, y - 0.02, -0.02), (w / 2 + 0.02, y + 0.02, h + 0.02), (0.78, 0.74, 0.62))
    return g

def aussen(detail=True):
    """Kulisse vor dem Haus (flach, Sinnbild): Wiese, Strasse, das Haus mit Garage, Nachbarhaeuser, Baeume; detail=True (Nahsicht)
    zusaetzlich Zaun und Laterne – in der Fernsicht wuerden die duennen Teile flimmern."""
    g = Geo(); g.quads([[(-900, -900, 0), (900, -900, 0), (900, 900, 0), (-900, 900, 0)]], (0.17, 0.23, 0.21))
    g.box((-900, -9.0, -0.3), (900, -3.6, 0.03), (0.20, 0.20, 0.22)); g.box((-900, -3.6, -0.3), (900, -2.5, 0.09), (0.30, 0.30, 0.31))
    I.put(g, I.house(garage=True, lit=((0, 0), (2, 0)), detail=detail), HX, HY); g.box((HX - 0.6, -2.5, -0.3), (HX + 0.6, HY - 4.0, 0.05), (0.24, 0.23, 0.22))
    for k, (x, y, a, lit) in enumerate(((-24, 7, 0, ((2, 1),)), (-46, 6, 0, ()), (-70, 8, 0, ((0, 0),)), (-96, 6, 0, ()), (-34, -20, math.pi, ((1, 1),)), (-60, -21, math.pi, ()), (-88, -20, math.pi, ((0, 1),)))):
        I.put(g, I.house(w=8.0 + k % 3, d=7.5, h=5.2 + 0.3 * (k % 2), col=tuple(c * (0.85 + 0.08 * (k % 3)) for c in (0.50, 0.48, 0.43)), lit=lit, detail=False), x, y, 0, a)
    if detail:
        for x in np.arange(-10.0, 12.01, 2.0):                                         # Gartenzaun (Luecke am Weg): Pfosten und zwei kraeftige Riegel
            if abs(x - HX) < 1.1: continue
            g.box((x - 0.06, -2.38, -0.1), (x + 0.06, -2.24, 1.0), (0.34, 0.30, 0.24))
        for x0, x1 in ((-10.0, HX - 1.0), (HX + 1.0, 12.0)):
            for z in (0.30, 0.74): g.box((x0, -2.345, z), (x1, -2.275, z + 0.12), (0.40, 0.36, 0.28))
        I.limb(g, (9.5, -3.0, 0), (9.5, -3.0, 4.6), 0.07, 0.05, (0.22, 0.23, 0.25), 6); g.box((9.2, -3.9, 4.55), (9.8, -2.9, 4.65), (0.22, 0.23, 0.25)); g.sphere((9.5, -3.7, 4.44), 0.14, (1.0, 0.85, 0.55), 5.0, 8, 6)
    for k, (x, y, h) in enumerate(((-12, 14, 10), (13, 16, 9), (-8, 22, 12), (4, 26, 11), (-36, 18, 10), (-58, 20, 12), (74, 30, 13), (88, 12, 11), (70, -44, 12), (-18, -40, 11), (96, -30, 12), (60, 44, 13), (20, 46, 12), (-80, 34, 12))):
        tree(g, x, y, h, k)
    return g

def gespann_dunkel(people=0):
    """Wagen mit Haenger, Licht aus (steht vor dem Haus)."""
    cg = I.car(orte.AUTO, lights=False, people=people); I.put(cg, I.trailer(), -4.05, 0); return cg

def carpet():
    """1.250 m2 Stoff als ausgelegte Flaeche: Bahnen von 1 m Breite in vielen Farben, lueckenlos (keine dunklen Fugen, die in der
    Ferne flimmern); Vierecke nach x geordnet -> rollt sich aus."""
    x0, x1, y0, y1 = CARPET; rng = np.random.default_rng(12); rows = int(y1 - y0); cols = int(x1 - x0); col = np.zeros((cols, rows, 3))
    for j in range(rows):
        i = 0
        while i < cols:
            n = int(rng.integers(3, 14)); col[i:i + n, j] = np.array(PAL[int(rng.integers(len(PAL)))]) * rng.uniform(0.8, 1.05); i += n
    g = Geo()
    for i in range(cols):
        for j in range(rows): g.quads([[(x0 + i, y0 + j, 0.08), (x0 + i + 1, y0 + j, 0.08), (x0 + i + 1, y0 + j + 1, 0.08), (x0 + i, y0 + j + 1, 0.08)]], tuple(col[i, j]), 0.35)
    return g, rows * cols * 6

def clock_hands(hh, mm, c=(0.05, 1.8, 1.78)):
    out = []
    for ang, L in ((2 * math.pi * ((hh % 12) + mm / 60.0) / 12.0, 0.085), (2 * math.pi * mm / 60.0, 0.13)):
        out.append(np.array([[c[0], c[1], c[2]], [c[0], c[1] - L * math.sin(ang), c[2] + L * math.cos(ang)]], np.float32))   # von Osten gesehen: Sueden = rechts ... Uhr laeuft richtig herum
    return out

TUER_Y, TUER_B, TUER_H = 0.95, 0.88, 2.0                   # Ladentuer in der Westwand: Mitte, lichte Breite, Hoehe; Angel an der Nordseite

def tuerblatt():
    """Blatt der Ladentuer (eigenes Netz, damit es aufschwingen kann): Angel im Ursprung, Blatt entlang +x, Scheibe oben, Griff."""
    f = Geo(); bl = (0.72, 0.68, 0.58)
    f.box((0.0, -0.02, 0.01), (TUER_B - 0.012, 0.02, TUER_H - 0.01), bl)
    f.box((0.10, -0.026, 1.05), (TUER_B - 0.11, 0.026, TUER_H - 0.14), (0.10, 0.13, 0.20)); f.box((0.10, -0.026, 0.14), (TUER_B - 0.11, 0.026, 0.92), tuple(c * 0.9 for c in bl))
    f.box((TUER_B - 0.10, -0.06, 0.98), (TUER_B - 0.06, 0.06, 1.10), (0.25, 0.25, 0.27)); return f

def tuer_M(auf=0.0):
    """Lage des Tuerblatts; auf = Oeffnungswinkel (Bogenmass), schwingt nach AUSSEN (Druecktuer)."""
    return I.tr(-0.05, TUER_Y + TUER_B / 2, 0.0) @ I.rz(-math.pi / 2 - auf)

def laden():
    """Stoffgeschaeft (allgemeines Modell): Ladentisch, Regal mit Stoffballen, Kasse, Haengelampe. 5,0 x 3,8 m, offen nach Sueden/Osten.
    Die Tuer in der Westwand ist eine ECHTE Oeffnung (wie im Kaufhaus von c08: niemand geht durch eine Wand); das Blatt ist ein eigenes
    Netz (tuerblatt/tuer_M). Rueckgabe: (Geo, Anker)."""
    w, d, h = 5.0, 3.8, 2.6; wl = (0.58, 0.56, 0.48); g = I.room(w, d, h, wall=wl, floor=(0.33, 0.28, 0.22), pattern=None, open_=("s", "e", "w"))
    y0_, y1_ = TUER_Y - TUER_B / 2, TUER_Y + TUER_B / 2
    for a_, b_ in ((0.0, y0_), (y1_, d + 0.10)):                                         # Westwand (10 cm) beiderseits der Oeffnung, Fussleiste
        g.box((-0.10, a_, 0.0), (0.0, b_, h), wl); g.box((0.0, a_ + (0.07 if a_ > 0 else 0.0), 0.0), (0.018, min(b_, d) - (0.07 if a_ == 0 else 0.0), 0.09), I.WOOD_D)
    g.box((-0.10, y0_, TUER_H), (0.0, y1_, h), wl)                                       # Sturz
    for yy in (y0_ - 0.07, y1_): g.box((-0.10, yy, 0.0), (0.03, yy + 0.07, TUER_H + 0.07), I.WOOD_D)                                       # Zarge
    g.box((-0.10, y0_ - 0.07, TUER_H), (0.03, y1_ + 0.07, TUER_H + 0.07), I.WOOD_D)
    g.box((-2.4, 0.42, -0.3), (-0.10, 2.3, 0.0), (0.21, 0.21, 0.23), 0.05)               # Gehweg vor der Tuer (nur so gross, wie man ihn durch die Tuer sieht)
    I.rbox(g, (1.20, 1.95, 0.0), (4.30, 2.50, 0.90), I.WOOD, 0.02); I.rbox(g, (1.14, 1.89, 0.885), (4.36, 2.56, 0.94), I.WOOD_L, 0.015)      # Ladentisch mit Platte
    for x in (0.95, 2.05, 3.15, 4.25): I.rbox(g, (x - 0.03, d - 0.46, 0.0), (x + 0.03, d - 0.02, 2.25), I.WOOD_D, 0.008)                     # Regal: Wangen
    for z in (0.28, 0.80, 1.32, 1.84): I.rbox(g, (0.93, d - 0.45, z - 0.045), (4.27, d - 0.03, z), I.WOOD_D, 0.008)                          # Boeden
    rng = np.random.default_rng(5)
    for bay in range(3):                                                                # Stoffballen: flache Wickel, je Fach zwei bis drei uebereinander
        for lv, z in enumerate((0.28, 0.80, 1.32, 1.84)):
            zz = z
            for k in range(int(rng.integers(2, 4))):
                hh = float(rng.uniform(0.10, 0.14)); x0 = 1.02 + 1.10 * bay + float(rng.uniform(0.0, 0.08)); c = PAL[int(rng.integers(len(PAL)))]
                I.rbox(g, (x0, d - 0.42 + 0.02 * k, zz), (x0 + float(rng.uniform(0.80, 0.94)), d - 0.07, zz + hh), tuple(v * float(rng.uniform(0.62, 0.86)) for v in c), 0.035); zz += hh - 0.01
    I.rbox(g, (3.70, 2.05, 0.93), (4.10, 2.40, 1.16), (0.20, 0.21, 0.23), 0.03); I.rbox(g, (3.74, 2.02, 1.14), (4.06, 2.20, 1.28), (0.26, 0.27, 0.30), 0.02)    # Kasse
    I.rbox(g, (1.45, 2.10, 0.93), (2.30, 2.36, 1.03), tuple(v * 0.8 for v in CHIPS[0][1]), 0.04)                                           # Ballen auf dem Tisch ...
    I.put(g, I.cloth(1.15, 0.50, tuple(v * 0.8 for v in CHIPS[0][1]), 0.006, 3, nx=14, ny=6), 2.22, 2.22, 0.945)                           # ... und das abgerollte Stueck
    I.put(g, I.lamp_ceiling(2.6, drop=0.22), 2.7, 1.15)
    return g, dict(lampe=(2.7, 1.15, 2.22), groesse=(w, d), mitte=(2.55, 1.85, 1.05), stoff=(2.8, 2.22, 0.99))

def pack_geo():
    """Das Paket wird zum Haenger getragen; die anderen stehen am Gartentor (alle acht). -> (Geo, Bodenpunkte fuer Schatten, Paketpunkt)."""
    g = Geo(); bx, by_ = -11.6, -6.2; S = []
    def F(key, x, y, a, r=0.38, z=0.03, **kw): fig(g, key, x, y, a, z=z, **kw); S.append((x, y, z, r * I.CAST[key]["h"] / 1.75))
    for key, x, a in (("peter", bx - 1.02, 0.0), ("guenter", bx + 1.02, math.pi)):
        F(key, x, by_, a, lean=0.10, step=0.3 if a == 0.0 else -0.3, reach=(I.lokal((bx + (-0.56 if a == 0.0 else 0.56), by_ + (0.30 if a == 0.0 else -0.30), 0.80), x, by_, 0, a), I.lokal((bx + (-0.56 if a == 0.0 else 0.56), by_ - (0.30 if a == 0.0 else -0.30), 0.80), x, by_, 0, a)))
    I.put(g, bundle(), bx, by_, 0.81); S.append((bx, by_, 0.03, 0.8))
    Z9 = 0.09                                                                            # Gehweg
    F("doris", -5.6, -3.1, -2.2, z=Z9, arms=((0.6, 1.4), (0.6, 1.4))); F("petra", -3.9, -3.0, -2.5, z=Z9, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", -3.9 + 0.20 * math.cos(-2.5), -3.0 + 0.20 * math.sin(-2.5), -2.5, z=Z9 + 0.98, sit=True, seat=0.0, legs_fwd=0.30)
    F("frank", -8.3, -3.2, -2.0, z=Z9, step=0.4, reach=((0.30, 0.10, 1.02), (0.30, -0.10, 0.90))); I.put(g, I.gas_bottle(0.8), -8.3 + 0.42 * math.cos(-2.0), -3.2 + 0.42 * math.sin(-2.0), Z9 + 0.20, 0.0)
    F("andreas", -6.8, -3.0, -2.1, z=Z9); F("sohn", -4.8, -3.2, -2.4, z=Z9, turn=0.3)
    return g, S, (bx, by_, 1.5)

def haus_licht(R, fl=0.0, stars=1.0, pack=False):
    """Nachtlicht der Kulisse vor dem Haus (auch von c16 benutzt)."""
    R.env.update(sunDir=(-0.35, -0.45, 0.82), sunCol=tuple(c * (1 + 1.6 * fl) for c in (0.50, 0.60, 0.85)), skyCol=tuple(c * (1 + 1.2 * fl) for c in (0.20, 0.25, 0.37)), gndCol=(0.04, 0.05, 0.07), stars=stars)
    R.lights = [((9.5, -3.7, 4.3), 17.0, (1.0, 0.82, 0.55)), ((HX, HY - 4.6, 2.5), 7.0, (1.0, 0.75, 0.45))]
    if pack: R.lights.append(((-10.8, -7.6, 2.8), 9.0, (0.9, 0.8, 0.6)))
    R.shadow(None)

def pack_bild(R, m, ta, cam=None, o=None, note=1.0):
    """Letzte Einstellung von c15 (Verladen) vollstaendig zeichnen; m = dict(set, attic_win, gesp, pack, schatten). c16 ruft dies fuer
    sein erstes Bild auf, damit der Uebergang zwischen den beiden Dateien eine echte Ueberblendung ist. -> Bild."""
    cam = cam or campath([(t - A0, v) for t, v in PACK_K], ta - A0); o = o or Overlay(cam)
    haus_licht(R, pack=True); R.hide = 0.0; R.tiles = []
    R.begin(cam, fog=0.0035); R.draw(m["set"]); R.draw(m["attic_win"], emis=0.35)
    gx, gy, ga = GESPANN; I.schatten(R, cam, m["schatten"] + [(gx - 2.0, gy, 0.03, 4.6, 1.15, ga)], 0.5, hub=0.07)
    R.draw(m["gesp"], I.place(gx, gy, 0.03, ga)); R.draw(m["pack"], glow=tuple(c * 0.14 * max(pulse(ta, 1255.8, 1258.2, 0.3, 0.8), 0.0) for c in AM))
    o.note("House, car, figures and the folded envelope are generic models – not the real place or people", note)
    return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

class Dritter:
    name, out, DUR = "c15-dritter", "probe-dritter.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt("poessneck"); rng = np.random.default_rng(71); px, py = PN[0], PN[1]; self.hp = float(w.height(px, py)[0])
        # ---------------- Karte: Umland (nur Fernsichten: ohne Doerfer/Wald)
        self.U = U = Umland(R, w, detail=False)
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((400, 7), np.float32))
        self._punkte(rng)
        self.wn, self.ws = [], []; by = float(self.bp[1])
        for dx in (-27500, -22500, -17500, -12500, -7500, -2500, 2500, 7500, 12500, 17500, 22500, 27500):
            ys = np.linspace(py + 16000, by - 14000, 140); xs = np.full(140, px + dx); P3 = np.stack([xs, ys, w.height(xs, ys) + 900.0], 1)
            self.wn.append(R.lines(P3)); self.ws.append(R.lines(P3[::-1].copy()))
        # ---------------- Wohnzimmer: alle acht (vier am Tisch, die Kinder dabei)
        g, an = orte.wohnzimmer(); self.an = an; self.room = R.mesh(g)
        # Mikrobewegung (Rueckmeldung 6, Punkt 27): NL Haltungen je Atemzug (Rumpf wiegt um rund 1 Grad, Koepfe nicken/drehen leicht), jede Figur mit eigener Phase; Haende bleiben per reach liegen
        NL = self.NL = 24; sw = lambda i, ph=0.0: math.sin(2 * math.pi * (i / NL + ph)); self.eight = []; S = an["sofa"]
        Fa = [orte.familie_am_tisch(an, ("peter", "doris", "guenter", "petra"), lean=0.12 + 0.018 * sw(i), nod=0.12 + 0.05 * sw(i, 0.15))[0] for i in range(NL)]
        for i in range(NL):
            g = Geo()
            for k, key in enumerate(("peter", "doris", "guenter", "petra")): I.add(g, Fa[(i + 7 * k) % NL][key])
            fig(g, "frank", 4.05, 3.22, -math.pi / 2, nod=0.25 + 0.04 * sw(i, 0.3), turn=0.14 * sw(i, 0.6), reach=((0.26, 0.12, 0.96), (0.26, -0.12, 0.96)))
            fig(g, "andreas", S[2][0], S[2][1], 0.25, sit=True, seat=0.47, lean=0.10 + 0.014 * sw(i, 0.5), turn=0.3 + 0.14 * sw(i, 0.2), reach=((0.26, 0.10, 0.70), (0.26, -0.10, 0.70)))
            fig(g, "baby", S[0][0] - 0.05, S[0][1] + 0.1, 0.0, sit=True, seat=0.47, legs_fwd=0.30, nod=0.08 * sw(i, 0.7), reach=((0.14, 0.07, 0.58), (0.14, -0.07, 0.58)))
            fig(g, "sohn", 2.55, 0.80, 0.9, sit=True, seat=0.012, lean=0.15, nod=0.2 + 0.07 * sw(i, 0.4), turn=0.18 * sw(i, 0.9), reach=((0.30, 0.12, 0.20), (0.30, -0.12, 0.20)))
            I.put(g, I.bausteine(), 2.95, 1.10, 0.012)
            self.eight.append(R.mesh(g))
        # Westradio auf dem Couchtisch (Teile durchdringen sich um >= 1 cm, nichts ist aufgelegt)
        g = Geo(); cxr, cyr, cz = an["couchtisch"]; cz = 0.45; self.radio_p = (cxr, cyr, cz + 0.18); r = Geo()
        I.rbox(r, (-0.26, -0.08, 0.0), (0.26, 0.08, 0.30), (0.34, 0.24, 0.16), 0.02); I.rbox(r, (-0.225, -0.095, 0.045), (0.02, -0.06, 0.255), (0.62, 0.56, 0.44), 0.012)
        I.rbox(r, (0.055, -0.095, 0.17), (0.225, -0.06, 0.25), (1.0, 0.80, 0.45), 0.01, 2.2)
        for kx in (0.09, 0.19): I.add(r, Geo().revolve([(1e-4, 0.0), (0.026, 0.0), (0.022, 0.022), (1e-4, 0.022)], 14, (0.16, 0.14, 0.12)), I.tr(kx, -0.078, 0.095) @ I.rx(math.pi / 2))
        I.limb(r, (0.22, 0.0, 0.28), (0.34, 0.0, 0.78), 0.008, 0.006, (0.8, 0.8, 0.82), 6)
        Mr = I.place(cxr, cyr, cz - 0.004, 0.55 - math.pi / 2); I.add(g, r, Mr); self.radio = R.mesh(g); self.radio_tip = tuple((Mr @ np.array([0.34, 0.0, 0.78, 1.0]))[:3])
        self.radio_front = tuple((Mr @ np.array([0.14, -0.13, 0.10, 1.0]))[:3])
        self.listen = []                                                              # am Radio: vorgebeugt, dicht beieinander; Mikrobewegung wie oben
        for i in range(NL):
            g = Geo()
            fig(g, "petra", S[0][0], S[0][1], 0.25, sit=True, seat=0.47, lean=0.20 + 0.014 * sw(i), nod=0.2 + 0.04 * sw(i, 0.2), turn=0.08 * sw(i, 0.6), reach=((0.26, 0.11, 0.70), (0.26, -0.11, 0.70)))
            fig(g, "doris", S[1][0], S[1][1], 0.0, sit=True, seat=0.47, lean=0.26 + 0.014 * sw(i, 0.3), nod=0.2 + 0.04 * sw(i, 0.55), reach=((0.30, 0.11, 0.70), (0.30, -0.11, 0.70)))
            fig(g, "guenter", S[2][0], S[2][1], -0.3, sit=True, seat=0.47, lean=0.30 + 0.014 * sw(i, 0.65), nod=0.15 + 0.04 * sw(i, 0.9), turn=0.08 * sw(i, 0.1), reach=((0.34, 0.13, 0.70), (0.34, -0.13, 0.70)))
            x, y, a = an["sessel"]; y += 0.05
            fig(g, "peter", x, y, a, sit=True, seat=0.47, lean=0.40 + 0.010 * sw(i, 0.45), nod=0.15 + 0.05 * sw(i, 0.75), reach=(I.lokal(self.radio_front, x, y, 0, a), (0.30, -0.12, 0.70)))
            self.listen.append(R.mesh(g))
        # ---------------- Laden
        g, self.an3 = laden(); self.shop = R.mesh(g); kol = dict(h=1.62, coat=(0.44, 0.34, 0.26), legs=(0.20, 0.18, 0.18), hair=(0.30, 0.24, 0.18), skirt=1, style="bob")
        vk = dict(h=1.66, coat=(0.84, 0.84, 0.86), legs=(0.22, 0.22, 0.26), hair=(0.42, 0.36, 0.30), skirt=1, style="dutt")
        g = Geo(); x, y, a = 2.75, 2.92, -math.pi / 2                                    # 1: die Verkaeuferin misst ein kurzes Stueck ab, er wartet
        I.put(g, I.figur(lean=0.14, nod=0.3, reach=(I.lokal((3.05, 2.30, 1.01), x, y, 0, a), I.lokal((2.45, 2.30, 1.01), x, y, 0, a)), **vk), x, y, 0, a)
        x, y, a = 2.85, 1.52, math.pi / 2; I.put(g, I.cast("peter", nod=0.15, reach=(None, I.lokal((3.10, 1.97, 1.00), x, y, 0, a))), x, y, 0, a)
        x, y, a = 1.15, 1.05, 0.55; I.put(g, I.figur(turn=0.35, reach=((0.22, 0.10, 0.92), (0.22, -0.08, 0.92)), **kol), x, y, 0, a)
        I.rbox(g, (x + 0.12, y - 0.02, 0.52), (x + 0.42, y + 0.24, 0.86), (0.30, 0.20, 0.14), 0.05)                                       # ihre Einkaufstasche
        self.shop1 = R.mesh(g)
        g = Geo(); x, y, a = 2.2, 3.0, math.pi / 2                                       # 2: sie raeumt den Ballen zurueck, die naechste Kundin ist dran
        I.put(g, I.figur(nod=-0.1, reach=((0.36, 0.20, 1.40), (0.36, -0.20, 1.40)), **vk), x, y, 0, a)
        x, y, a = 3.0, 1.62, math.pi / 2; I.put(g, I.figur(reach=((0.30, 0.12, 1.0), None), **kol), x, y, 0, a)                           # dicht am Tisch: hinter ihr bleibt der Gang frei
        self.shop2 = R.mesh(g); self.blatt = R.mesh(tuerblatt()); self._abgang_plan(); self._geht = (None, None)
        # ---------------- Dachkammer
        g, an2 = orte.dachkammer(bahnen=PAL); self.an2 = an2
        for k, (x, y, s) in enumerate(((0.55, 2.9, 0.9), (1.0, 3.2, 0.7), (3.2, 3.1, 0.9), (4.1, 2.2, 0.8), (4.15, 1.5, 0.55), (0.5, 0.35, 0.5), (1.1, 0.5, 0.6))):
            hp_ = Geo().sphere((0, 0, 0), 1.0, PAL[(k * 5 + 2) % len(PAL)], 0.0, 16, 10); I.add(g, hp_, I.tr(x, y, 0.13 * s) @ I.rz(k * 0.9) @ I.sc(0.52 * s, 0.38 * s, 0.25 * s))
        for k in range(7):                                                              # zugeschnittene Bahnen ueber einer Leine (kraeftige Streifen, stumpf nebeneinander)
            x = 2.95 + 0.2 * k; I.rbox(g, (x, 3.02, 0.55 + 0.05 * (k % 3)), (x + 0.2, 3.06, 1.57), PAL[(k * 5 + 3) % len(PAL)], 0.012)
        I.limb(g, (2.8, 3.04, 1.57), (4.5, 3.04, 1.57), 0.012, 0.012, (0.8, 0.78, 0.7), 6)
        ck = Geo().revolve([(1e-4, 0.0), (0.17, 0.0), (0.17, 0.02), (0.15, 0.03), (1e-4, 0.03)], 24, (0.90, 0.88, 0.80), 0.25); I.add(g, ck, I.tr(0.0, 1.8, 1.78) @ I.ry(math.pi / 2))
        ring = Geo().revolve([(0.165, -0.01), (0.19, -0.01), (0.19, 0.045), (0.165, 0.045)], 24, I.WOOD_D); I.add(g, ring, I.tr(0.0, 1.8, 1.78) @ I.ry(math.pi / 2))
        x, y, a = an2["stuhl"]; mx, my, mz = an2["maschine"]
        f = I.cast("guenter", sit=True, lean=0.22, nod=0.35, reach=(I.lokal((mx - 0.30, my - 0.22, 0.85), x, y, 0, a), I.lokal((mx + 0.28, my - 0.24, 0.85), x, y, 0, a)))
        I.put(g, f, x, y, 0, a); self.kg = (x, y, float(f.head[2]) + 0.24)
        self.attic = R.mesh(g)
        g = Geo()
        for k in range(8): g.revolve([(1e-4, 0.0), (0.03, 0.0), (0.022, 0.012), (0.022, 0.058), (0.03, 0.07), (1e-4, 0.07)], 10, PAL[(k * 5) % len(PAL)], 0.1, center=(1.45 + 0.085 * (k % 4) + 0.04 * (k // 4), 2.16 - 0.09 * (k // 4), 0.758))
        self.spools = R.mesh(g); self.spool_p = (1.6, 2.12, 0.86)
        g = Geo(); g.box((-0.004, -0.004, 0.0), (0.004, 0.004, 0.075), (0.85, 0.85, 0.88), 0.4); self.needle = R.mesh(g)
        g = Geo(); d = an2["groesse"][1]
        kk = (2.3 + 0.3 - 1.15) / 1.5; zq = lambda y: 1.15 + (d - y) * kk - 0.065
        g.quads([[(1.76, d - 0.63, zq(d - 0.63)), (2.44, d - 0.63, zq(d - 0.63)), (2.44, d - 1.09, zq(d - 1.09)), (1.76, d - 1.09, zq(d - 1.09))]], (1.0, 1.0, 1.0), 1.0); self.sky_win = R.mesh(g)
        self.hands = {k: R.lines(clock_hands(*k)) for k in ((15, 10), (2, 40), (21, 54), (22, 0))}
        # ---------------- vor dem Haus
        self.set = R.mesh(aussen(True)); self.set_far = R.mesh(aussen(False)); self.gesp = R.mesh(gespann_dunkel())
        g = Geo(); g.box((HX - 0.02, HY - 4.13, 6.5), (HX + 0.88, HY - 4.07, 7.5), (1.0, 0.80, 0.46), 2.2); self.attic_win = R.mesh(g)
        cg, self.carpet_n = carpet(); self.carpet = R.mesh(cg)
        envs, _ = mo.envelope(); self.env = [R.mesh(e) for e in envs]; self.platform = R.mesh(mo.platform())
        g = Geo(); self.sh_sky = [(2.4, -3.0, 0.09, 0.38), (3.6, -3.1, 0.09, 0.38)]         # Blick zum Himmel (kein Wind)
        fig(g, "peter", 2.4, -3.0, -1.25, z=0.09, nod=-0.6, arms=((0.08, 0.15), (2.7, 0.25))); fig(g, "guenter", 3.6, -3.1, -1.75, z=0.09, nod=-0.6, arms=((0.3, 0.9), (0.3, 0.9)))
        self.sky_men = R.mesh(g)
        g = Geo(); self.sh_sep = []                                                      # 15. September: alle schauen nach oben
        def F(key, x, y, a, **kw): fig(g, key, x, y, a, z=0.09 if y < -2.5 else 0.05 if abs(x - HX) < 0.6 else 0.0, **kw); self.sh_sep.append((x, y, 0.09 if y < -2.5 else 0.0, 0.38 * I.CAST[key]["h"] / 1.75))
        F("peter", 2.2, -3.0, -1.3, nod=-0.65); F("guenter", 3.5, -3.1, -1.7, nod=-0.6, arms=((2.2, 1.6), (0.08, 0.15)))
        F("doris", 0.3, -1.4, -1.4, nod=-0.55, arms=((0.6, 1.4), (0.6, 1.4))); F("petra", -0.9, -3.1, -1.5, nod=-0.5, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", -0.88, -3.30, -1.5, z=1.07, sit=True, seat=0.0, legs_fwd=0.30)
        F("frank", 4.8, -3.0, -1.9, nod=-0.6); F("andreas", 1.0, -3.2, -1.5, nod=-0.55); F("sohn", 0.1, -3.0, -1.6, nod=-0.6, arms=((2.6, 0.2), (0.08, 0.15)))
        self.sep_all = R.mesh(g)
        g, S, self.pack_p = pack_geo(); self.pack = R.mesh(g); self.sh_pack = S
        self.winds = [R.lines([np.array([[x, y, z + 1.5 * math.sin(y * 0.03 + k)] for y in np.linspace(150, -150, 60)], np.float32)]) for k, (x, z) in enumerate(((-34, 14), (-20, 24), (-8, 17), (6, 30), (16, 13), (28, 22), (40, 16), (-48, 28), (54, 30), (0, 40), (-14, 11), (10, 20), (22, 34), (-28, 36), (34, 9), (-4, 27)))]
        self.cloud = [(rng.uniform(-420, 420), rng.uniform(-260, 560), rng.uniform(95, 150), rng.uniform(26, 52)) for _ in range(110)]
        zz = np.linspace(170, 0, 14); self.bolt = [R.lines([np.stack([x0 + np.cumsum(rng.normal(0, 9, 14)), np.full(14, 560.0), zz], 1).astype(np.float32)]) for x0 in (-150.0, 110.0)]
        self.SHOTS = [(A0, self.s_wohn), (C_OUT, self.s_gross), (C_BUY, self.s_land), (C_SHOP, self.s_laden), (C_MAP, self.s_karte), (C_SHOP2, self.s_laden), (C_SEW, self.s_dach), (C_BAL, self.s_ballon),
                      (C_SKY, self.s_himmel), (C_WIND, self.s_wind), (C_RADIO, self.s_radio), (C_SEP, self.s_sep), (C_LAST, self.s_dach), (C_PACK, self.s_pack)]

    # ------------------------------------------------------------------ Kaufpunkte: Laeden in groesseren Staedten der DDR (Sinnbild), keine Wege
    def _punkte(self, rng):
        U = self.U; T = {n: v for n, v in U.towns.items() if v[4] == "O"}; warm = (1.0, 0.90, 0.66)
        reg = ["Gera", "Leipzig", "Jena", "Zwickau", "Weimar", "Halle"]; beat = (1170.3, 1171.7, 1172.9, 1173.5, 1174.1, 1174.6)      # here / there / shop to shop / town to town
        pts = [(T[n][0], T[n][1], t, warm) for n, t in zip(reg, beat)]
        rest = [(v[0], v[1]) for n, v in T.items() if n not in reg + ["Pößneck", "Ziegenrück", "Kahla", "Lobenstein", "Triptis", "Neustadt (Orla)", "Schleiz"]] + [tuple(U.towns["Berlin"][:2])] + [tuple(LL(lo, la)[:2]) for lo, la in MORE]
        rest = [rest[i] for i in rng.permutation(len(rest))]; n1 = 12
        for (x, y), t in zip(rest[:n1], np.linspace(1174.9, 1176.4, n1)): pts.append((x, y, float(t), warm))                             # all over the country
        k = n1
        for name, col, t in CHIPS:                                                                                                    # die vier Stoffe aufs Wort
            for j in range(3): pts.append((*rest[k], t + 0.32 * j, tuple(min(1.0, c * 1.15 + 0.12) for c in col))); k += 1
        G = np.concatenate([np.asarray(g)[:, :2] for g in (U.grenze_pts if isinstance(U.grenze_pts, (list, tuple)) else [U.grenze_pts])])
        extra = list(rest[k:])
        for (x, y) in rest[:22]:                                                                                                      # zweiter Kauf in derselben Gegend (nicht nah an der Grenze)
            if np.hypot(G[:, 0] - x, G[:, 1] - y).min() > 30000.0: a = rng.uniform(0, 6.283); r = rng.uniform(5000, 9000); extra.append((x + r * math.cos(a), y + r * math.sin(a)))
        for (x, y), t in zip(extra, np.linspace(1181.3, 1183.6, len(extra))):                                                         # any colour that's on the shelf
            c = PAL[int(rng.integers(len(PAL)))]; pts.append((x, y, float(t), tuple(min(1.0, v * 1.1 + 0.15) for v in c)))
        self.buy = np.array([(p[0], p[1], p[2]) for p in pts]); self.bcol = np.array([p[3] for p in pts]); self.nb = len(pts)
        print("Kaufpunkte:", self.nb, flush=True)

    # ------------------------------------------------------------------ Bild: Einstellungen blenden ineinander ueber
    def cam(self, ta):
        return self._cam

    def frame(self, t):
        ta = t + A0; S = self.SHOTS; i = max([k for k in range(len(S)) if ta >= S[k][0]] or [0]); h = XF / 2
        self._ix = i; img = S[i][1](ta)
        j = i - 1 if (i > 0 and ta < S[i][0] + h) else i + 1 if (i + 1 < len(S) and ta > S[i + 1][0] - h) else None
        if j is not None:
            c = S[max(i, j)][0]; u = ease((ta - (c - h)) / XF); self._ix = j; other = S[j][1](ta); a, b = (other, img) if j < i else (img, other)
            img = (a.astype(np.float32) * (1 - u) + b.astype(np.float32) * u + 0.5).astype(np.uint8)
        f = ramp(t, 0, 0.5)                                                             # nur der Szenenanfang blendet aus Schwarz ein; das Ende geht in c16 ueber
        return img if f >= 1 else (img.astype(np.float32) * f).astype(np.uint8)

    def _P(self, ta):
        return lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)

    def _G(self, ta):
        return lambda a, b, k=0.5, col=AM: tuple(c * k * max(pulse(ta, a, b, 0.3, 0.8), 0.0) for c in col)

    INNER = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), stars=1.0)

    def _start(self, ta, K):
        R = self.R; cam = campath([(t - A0, v) for t, v in K], ta - A0); self._cam = cam; R.hide = 0.0; R.tiles = []; return R, cam, Overlay(cam), self._P(ta), self._G(ta)

    # ---- Wohnzimmer: beide Familien wieder zusammen, alle acht
    def s_wohn(self, ta):
        an = self.an; m = an["mitte"]; R, cam, o, P, G = self._start(ta, [(A0, (m[0] - 0.2, m[1] + 0.1, 1.0, 9.4, -30, 22)), (C_OUT, (m[0] - 0.1, m[1] + 0.1, 1.0, 8.4, -38, 20))])
        acht = self.eight[int((ta - A0) / 4.8 * self.NL) % self.NL]
        R.env.update(**self.INNER); orte.licht(R, an, [self.room, acht])
        R.begin(cam, fog=0.0, innen=True); R.draw(self.room); R.draw(acht, glow=G(A0 + 0.6, 1153.9, 0.10))
        o.note("Interior and figures are generic models – not the real rooms or people", P(A0 + 0.6, C_OUT + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    # ---- Abgang aus dem Laden (Rueckmeldung 7, Block 5: "laeuft sehr komisch heraus")
    # Vorher: 0,72 m/s bei 0,74 m Schrittlaenge (Zeitlupe), 12 feste Haltungen (ruckt, Fuesse rutschen bis 12 cm), Start im Koerper der
    # Kundin, linker Arm starr, Halt mit gespreizten Beinen vor der geschlossenen Tuer. Jetzt: der Weg fuehrt hinter der Kundin vorbei durch
    # die Tuer; Tempo mit weichem Anlauf, die Schrittphase folgt dem WEG (Standfuss bleibt liegen, auch wenn die Schritte laenger/kuerzer
    # werden), linker Arm schwingt gegengleich, er drueckt die Tuer mit der Linken auf und geht hinaus. Jede Haltung wird je Bild gerechnet.
    GANG = (0.66, 0.60, 0.10, 0.05, 0.30, 0.30, 0.04)                                 # Schritt 0,68 m (bei 1,80 m), sonst wie innen.GAITS["walk"]; Arme dezent
    AB_T0, AB_V, AB_VT = C_SHOP2 - 0.20, 1.15, 0.85                                   # Losgehen, Gehtempo, Tempo an der Tuer (m/s)
    AB_S, AB_E = (3.95, 1.00), (0.0, 0.88)                                            # Start (am Tischende bei der Kasse) -> Tuermitte; danach geradeaus weiter
    AB_REACH, AB_AUF = 0.60, math.radians(88)                                          # Hand vor dem Koerper beim Druecken; Tuer ganz offen

    def _abgang_plan(self):
        """Tabelle ueber die Zeit (1/120 s): Weg, Schrittphase, Schrittmass k, Armhebung, Tuerwinkel."""
        s_ = I.CAST["peter"]["h"] / 1.75; Ls0, duty = self.GANG[0] * s_, self.GANG[1]; dt = 1 / 120.0; n = int(6.5 / dt)
        (x0, y0), (x1, y1) = self.AB_S, self.AB_E; L0 = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L0, (y1 - y0) / L0; self.ab_dir = (ux, uy, math.atan2(uy, ux))
        s_brems = (x0 - 0.57 - 0.55) / abs(ux); kf = lambda v: 0.15 + 0.85 * math.sqrt(max(v, 0.0) / self.AB_V)
        T = np.zeros((n, 6)); s = 0.0; ph = 0.1; k = kf(0.0); th = 0.0; t_c = t_r = None; om = 0.0
        for i in range(n):
            t = i * dt; v = min(self.AB_V * ease(t / 0.8), self.AB_V - (self.AB_V - self.AB_VT) * ease((s - s_brems) / 0.5))
            m = [1 - 2 * u / duty for u in ((ph % 1.0), ((ph + 0.5) % 1.0)) if u < duty]                    # Standfuesse: wo im Abrollen
            k2 = k if len(m) > 1 else k + min(max(kf(v) - k, -3.0 * dt), 3.0 * dt)                        # Schrittmass aendert sich nur, solange EIN Fuss steht -> kein Rutschen
            ph += max(0.0, (v * dt + duty * Ls0 * (k2 - k) * (sum(m) / len(m) if m else 0.0)) / (2 * Ls0 * k2)); k = k2; s += v * dt
            bx = x0 + ux * s
            if t_c is None and bx - self.AB_REACH <= -0.03: t_c = t
            if t_c is not None and t_r is None:                                                           # Hand liegt am Blatt: der Winkel folgt der Hand
                th2 = math.atan(max(0.0, -0.03 - (bx - self.AB_REACH)) / 0.74); om = (th2 - th) / dt; th = th2
                if th >= math.radians(30): t_r = t; th_r, om_r = th, om
            elif t_r is not None:                                                                         # losgelassen: schwingt aus (Hermite, Anfangstempo passt)
                q = min((t - t_r) / 0.7, 1.0); th = th_r * (2 * q ** 3 - 3 * q ** 2 + 1) + om_r * 0.7 * (q ** 3 - 2 * q ** 2 + q) + self.AB_AUF * (3 * q ** 2 - 2 * q ** 3)
            T[i] = (s, ph, k, 0.0, th, v)
        tt = np.arange(n) * dt; T[:, 3] = [min(ease((t - (t_c - 0.45)) / 0.45), 1 - ease((t - t_r) / 0.55)) for t in tt]   # Arm heben vor der Tuer, danach senken
        self.ab_T, self.ab_dt = T, dt
        print("Abgang: Tuer bei %.2f, losgelassen %.2f, Weg am Ende %.2f m" % (self.AB_T0 + t_c, self.AB_T0 + t_r, s), flush=True)

    def _abgang(self, ta):
        """-> (Netz der Figur, Matrix, Matrix des Tuerblatts) fuer die Aufnahmezeit ta."""
        T = self.ab_T; q = min(max((ta - self.AB_T0) / self.ab_dt, 0.0), len(T) - 1.001); i = int(q); f_ = q - i; s, ph, k, arm, th, v = T[i] * (1 - f_) + T[i + 1] * f_
        ux, uy, w_ = self.ab_dir; Mg = I.place(self.AB_S[0] + ux * s, self.AB_S[1] + uy * s, 0.0, w_); key = round(q, 2)
        if self._geht[0] != key:
            if self._geht[1] is not None:                                                                 # altes Netz freigeben (je Bild ein neues)
                vao = self._geht[1][0]; vbo = self.R._vbo.pop(id(vao), None); sv = self.R._svao.pop(id(vao), None); vao.release()
                for b in (sv, vbo):
                    if b is not None: b.release()
            G_ = self.GANG; duty = G_[1]; u = ph % 1.0; fx = (1 - 2 * u / duty) if u < duty else (-1 + 2 * ease((u - duty) / (1 - duty)))      # linker Fuss: -1 hinten .. +1 vorn
            sw = -G_[4] * k * fx + 0.08; li = (sw + (1.22 - sw) * arm, G_[5] + (0.38 - G_[5]) * arm)                                         # links: schwingt gegen das linke Bein / drueckt die Tuer
            f = I.cast("peter", walk=ph, tempo=(G_[0] * k, duty, G_[2] * math.sqrt(k), G_[3] * k, G_[4], G_[5], G_[6]), arms=(li, (0.45 + 0.03 * k * fx, 1.45)), nod=0.03)
            h_ = np.asarray(f.hands[1], float); I.rbox(f, (h_[0] - 0.16, h_[1] - 0.02, h_[2] - 0.10), (h_[0] + 0.14, h_[1] + 0.20, h_[2] + 0.06), (0.62, 0.52, 0.36), 0.03)   # das kleine Paket unter dem Arm
            self._geht = (key, self.R.mesh(f))
        return self._geht[1], Mg, tuer_M(th)

    # ---- Laden: ein paar Meter Stoff (1) / der Kaeufer geht, niemand merkt ihn sich (2)
    def s_laden(self, ta):
        an = self.an3; m = an["mitte"]; zwei = ta > 1180.0
        K = [(C_SHOP2, (m[0] - 0.2, m[1] - 0.2, 1.05, 7.6, -40, 18)), (C_SEW, (m[0] - 0.5, m[1] - 0.3, 1.05, 7.0, -48, 17))] if zwei else [(C_SHOP, (m[0], m[1], 1.05, 8.0, -24, 20)), (C_MAP, (m[0] + 0.2, m[1] + 0.2, 1.05, 6.2, -32, 17))]
        R, cam, o, P, G = self._start(ta, K); R.env.update(**self.INNER)
        if zwei:
            gm, Mg, Mt = self._abgang(ta)
            orte.licht(R, an, [self.shop, self.shop2, (gm, Mg), (self.blatt, Mt)]); R.begin(cam, fog=0.0, innen=True); R.draw(self.shop); R.draw(self.shop2); R.draw(self.blatt, Mt); R.draw(gm, Mg)
        else:
            Mt = tuer_M(0.0); orte.licht(R, an, [self.shop, self.shop1, (self.blatt, Mt)]); R.begin(cam, fog=0.0, innen=True); R.draw(self.shop, glow=G(1167.4, 1169.6, 0.05)); R.draw(self.blatt, Mt); R.draw(self.shop1)
            # Wortwechsel als Sinnbild (Rueckmeldung 7): er fragt nach Zeltstoff, sie nickt – was gesagt wurde, ist nicht ueberliefert (steht in der Fussnote)
            blase.wechsel(o, cam, ta, [(1166.1, 1168.0, (2.85, 1.52, 1.84), "zelt", "l"), (1167.7, C_MAP - 0.25, (2.75, 2.92, 1.74), "haken", "r")], gross=0.9)
        o.note("Shop and figures are generic models – not a real shop or real people · what was said is not documented", P((C_SHOP2 if zwei else C_SHOP) + 0.3, (C_SEW if zwei else C_MAP) + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    # ---- Karte: das Land (mit dem Bild vom Einkauf)
    def _karte(self, cam, ta):
        R, U = self.R, self.U; zs = 1.0 + 1.2 * ramp(math.log10(cam.dist), 3.9, 4.4)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0); R.lights = []; R.shadow(None)
        R.begin(cam, zs=zs, z0=0.0); U.ground(); U.draw(cam, ta=ta, tint=0.16); return zs

    def s_land(self, ta):
        R, cam, o, P, G = self._start(ta, [(C_BUY, (215e3, 200e3, 0, 800e3, 0, 84)), (C_SHOP, (205e3, 200e3, 0, 740e3, 0, 84))])
        self._karte(cam, ta); a = P(C_BUY - 0.3, C_SHOP + 0.3, 0.4, 0.4)
        self.U.labels(o, cam, a, big=("Pößneck",))
        o.picture("e-einkauf", ta, C_BUY + 0.4, C_SHOP - 0.1, "r", 620, 230)
        o.note("Map: today's federal states stand in for the two German states", a)
        return R.end(o.im if o.used else None, bloom=1.0)

    # ---- Karte der DDR: Laeden leuchten nacheinander auf; danach nur noch die Punkte
    def s_karte(self, ta):
        px, py = PN[0], PN[1]
        R, cam, o, P, G = self._start(ta, [(C_MAP, (px + 60e3, py + 55e3, 0, 330e3, 0, 82)), (1176.6, (60e3, 215e3, 0, 800e3, 0, 84)), (C_SHOP2, (62e3, 216e3, 0, 770e3, 0, 84))])
        self._karte(cam, ta); d = cam.dist; sel = self.buy[:, 2] <= ta; n = int(sel.sum())
        if n > 0:
            age = ta - self.buy[sel, 2]; pop = 1.0 + 1.3 * np.clip(1 - age / 0.7, 0, 1); calm = 1.0 + 0.35 * max(pulse(ta, 1185.2, 1186.6, 0.35, 0.6), 0.0); size = d / 250.0
            D = np.concatenate([self.buy[sel, :2], np.full((n, 1), 800.0), (size * pop * calm)[:, None], self.bcol[sel]], 1)
            R.ctx.disable(moderngl.DEPTH_TEST); R.draw(R.instances(self.mark, D.astype(np.float32)), emis=0.85, lit=0, zs=1.0); R.ctx.enable(moderngl.DEPTH_TEST)
            for (x, y, t0), c in zip(self.buy[sel], self.bcol[sel]):                    # Aufleuchten: ein Ring, der sich oeffnet und verblasst
                u = (ta - t0) / 0.9
                if u < 1.0:
                    q = cam.px((x, y, 800.0))
                    if q: rr = 9 + 26 * u; o.line([(q[0] + rr * math.cos(a_), q[1] + rr * math.sin(a_)) for a_ in np.linspace(0, 2 * math.pi, 33)], tuple(int(255 * v) for v in c), 2.5, (1 - u) ** 1.5)
        a = P(C_MAP - 0.3, C_SHOP2 + 0.3, 0.4, 0.4)
        self.U.labels(o, cam, a, big=("Pößneck",)); self.U.labels(o, cam, a * (1 - ramp(ta, 1175.0, 1176.5)), only=("Gera",))
        for i, (s, c, tt) in enumerate(CHIPS):                                          # die vier Stoffe (Benennung der Punktfarben), aufs Wort; danach wieder weg
            al = pulse(ta, tt, 1183.4, 0.3, 0.6); y = 800 + 44 * i
            if al > 0: o.plate((X0, y, X0 + 28, y + 28), al, tuple(int(255 * min(v * 1.15 + 0.12, 1.0)) for v in c), (200, 200, 200), 4); o.text((X0 + 44, y - 3), s, "Inter-Bold.otf", 24, TEXT, al, "l", 3.0)
        al = P(1185.0, C_SHOP2 - 0.2, 0.4, 0.4)
        if al > 0: o.dot((W / 2 - 122, 968), 7, AMBER, al); o.text((W / 2 - 100, 952), "= ONE PURCHASE", "Inter-Bold.otf", 26, TEXT, al, "l", 3.0)
        o.note("Dots are symbolic (larger East German towns) – the individual shops are not documented here", a)
        return R.end(o.im if o.used else None, bloom=1.0)

    # ---- Dachkammer: Tag und Nacht an der Naehmaschine (1) / der letzte Stich um 22 Uhr (2)
    def s_dach(self, ta):
        an = self.an2; m2 = an["mitte"]; last = ta > 1230.0; day = 0.0 if last else 1 - ramp(ta, 1197.0, 1199.0)
        K = [(C_LAST, (m2[0], m2[1], 1.0, 6.4, -58, 16)), (C_PACK, (m2[0] - 0.1, m2[1] + 0.1, 1.0, 4.6, -40, 13))] if last else [(C_SEW, (m2[0], m2[1], 1.0, 7.4, -30, 20)), (C_BAL, (m2[0] - 0.1, m2[1] + 0.1, 0.95, 5.4, -54, 15))]
        R, cam, o, P, G = self._start(ta, K); e = dict(self.INNER)
        e["sunCol"] = tuple(mix(a, b, day) for a, b in zip(e["sunCol"], (0.75, 0.78, 0.80))); e["skyCol"] = tuple(mix(a, b, day) for a, b in zip(e["skyCol"], (0.42, 0.46, 0.52))); R.env.update(**e)
        orte.licht(R, an, [self.attic], kraft=1.0 - 0.55 * day); R.lights = R.lights[:3] + [((2.1, 2.7, 1.95), 7.5, tuple(c * day * 0.9 for c in (0.75, 0.85, 1.0)))]
        R.begin(cam, fog=0.0, innen=True); R.draw(self.attic, glow=G(1203.6, 1206.6, 0.06, (1.0, 0.9, 0.7)))
        R.draw(self.sky_win, emis=1.0, tint=(*[mix(a, b, day) for a, b in zip((0.05, 0.08, 0.16), (0.62, 0.78, 1.0))], 1.0), lit=0)
        R.draw(self.spools, glow=G(1200.9, 1203.3, 0.6))
        Mn = np.eye(4); Mn[:3, 3] = (an["maschine"][0] + 0.155, an["maschine"][1], 0.795 + 0.012 * (1 + math.sin(ta * 55.0))); R.draw(self.needle, Mn, glow=G(1251.0, 1253.6, 0.9))
        hk = (22, 0) if ta >= 1251.0 else (21, 54) if last else (15, 10) if ta < 1198.0 else (2, 40)
        R.line(self.hands[hk], (0.08, 0.08, 0.10), 3.0, 1.0, 0.0)
        if last:
            ck = cam.px((0.03, 1.8, 1.78))
            if ck: o.text((ck[0], ck[1] - 62), "10 P.M.", "Inter-Bold.otf", 24, AMBER, P(1251.0, C_PACK + 0.3), "m", 2.0)
        else:
            o.tag(self.kg, "GÜNTER", P(C_SEW + 0.4, 1196.6), -150, -80, 24, TEXT)
            o.text((W / 2, 948), "MORE THAN 6 KM OF THREAD", "Inter-Bold.otf", 30, AMBER, P(1200.9, 1203.6), "m", 3.0)
            # Zeitstrahl: wo sind wir? Nach dem Fund (20. Juli) und der Zeitungsseite (Mitte August); die Jetzt-Marke wandert in den Spaetsommer
            Z.zeitstrahl(o, ta, 1193.0, 1200.4, [Z.M("fund", 1193.3, sub="BALLOON FOUND", kurz=True), Z.M("zeitung", 1193.8, sub="IN THE NEWSPAPER", kurz=True)], jetzt=(Z.D["juli_e"], Z.dez(1979, 9, 8), 1194.6, 1199.6, "AUGUST – SEPTEMBER"), jetzt_sub="BALLOON 3 IS SEWN", von=Z.FENSTER["sommer"][0], bis=Z.FENSTER["sommer"][1])
        if not (1192.8 < ta < 1200.8): o.note("Attic, sewing machine and figure are generic models – not the real room or person · fabric colours assumed", P((C_LAST if last else 1200.8) - 0.3, (C_PACK if last else C_BAL) + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    # ---- vor dem Haus
    def _haus(self, cam, ta, fl=0.0, stars=1.0, pack=False):
        R = self.R; haus_licht(R, fl, stars, pack); R.begin(cam, fog=0.0035); R.draw(self.set if cam.dist < 60 else self.set_far)
        gx, gy, ga = GESPANN; I.schatten(R, cam, [(gx - 2.0, gy, 0.03, 4.6, 1.15, ga)], 0.5, hub=0.07); R.draw(self.gesp, I.place(gx, gy, 0.03, ga))

    def _rauch(self, ta, wind=0.0):
        D = []                                                                         # Rauch aus dem Schornstein: steigt gerade auf / wird nach Sueden getrieben
        for k in range(14):
            u = (ta * 0.16 + k / 14.0) % 1.0; D.append([CHIM[0] + 0.5 * math.sin(k * 2.3 + ta * 0.7) * u, CHIM[1] - wind * 26.0 * u ** 0.8 + 0.4 * math.sin(k * 1.7) * u, CHIM[2] + (13.0 - 9.0 * wind) * u, 0.35 + 1.5 * u, 0.30, 0.32, 0.37])
        self.R.draw(self.R.instances(self.mark, np.array(D, np.float32)), emis=0.55, lit=0, alpha=0.5)

    def s_gross(self, ta):
        """Groesser als alles zuvor: der Ballon fuer vier neben dem neuen, dann 1.250 m2 als Flaeche."""
        R, cam, o, P, G = self._start(ta, [(C_OUT, (22, -2, 9, 122, -14, 9)), (C_BUY, (19, -12, 5, 108, 2, 22))])
        self._haus(cam, ta); a_o = P(C_OUT - 0.2, C_BUY + 0.4, 0.5, 0.3); a_n = P(1156.3, C_BUY + 0.4, 0.9, 0.3)
        Mo = np.diag([SC, SC, SC, 1.0]); Mo[:3, 3] = (B_OLD[0], B_OLD[1], mo.MOUTH_Z * (1 - SC)); Mn = np.eye(4); Mn[:3, 3] = (B_NEW[0], B_NEW[1], 0.0)
        n = int(self.carpet_n * ramp(ta, 1157.9, 1160.6))
        if n > 0: R.draw(self.carpet, count=n - n % 6, emis=1.0)
        for e in self.env: R.draw(e, Mo, alpha=0.30 * a_o, lit=0, tint=(0.30, 0.38, 0.52, 1.0), depth_write=False)
        for e in self.env: R.draw(e, Mn, alpha=0.50 * a_n, emis=0.8, depth_write=False)
        top = lambda b, s: (b[0], b[1], mo.MOUTH_Z * (1 - s) + (mo.MOUTH_Z + mo.ENV_H) * s)
        off = 1 - ramp(ta, 1157.6, 1158.2)
        o.tag(top(B_OLD, SC), "BALLOON FOR FOUR", a_o * off, -90, -40, 22, TEXT_DIM); o.tag(top(B_NEW, 1.0), "FOR EIGHT", a_n * off, 70, -30, 24, AMBER)
        o.tag((CARPET[1], CARPET[2], 0.2), "1,250 M² OF FABRIC", P(1158.2, C_BUY + 0.3), -40, 62, 44, AMBER, sub="about 50 m × 25 m", fnt="InterDisplay-Bold.otf")
        o.note("House and balloons are generic models, shown for scale · size of the earlier balloon assumed · the fabric was never laid out like this", P(C_OUT - 0.2, C_BUY + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    def s_ballon(self, ta):
        """Der Flickenballon neben dem Haus (gedacht): 25 m, 4.000 m3."""
        R, cam, o, P, G = self._start(ta, [(C_BAL, (28, 6, 13, 100, -32, 4)), (C_SKY, (27, 6, 14, 92, -12, 6))])
        self._haus(cam, ta); R.draw(self.attic_win, emis=1.0)
        a_n = P(C_BAL - 0.3, C_SKY + 0.4, 0.5, 0.3); Mn = np.eye(4); Mn[:3, 3] = (B_NEW[0], B_NEW[1], 0.0)
        R.draw(self.platform, Mn, alpha=0.9999 * a_n)
        for e in self.env: R.draw(e, Mn, alpha=0.72 * a_n, emis=0.95, depth_write=False)
        a = P(1206.9, C_SKY + 0.3); tp, bt = cam.px((B_NEW[0] + 12.5, B_NEW[1], mo.MOUTH_Z + mo.ENV_H)), cam.px((B_NEW[0] + 12.5, B_NEW[1], 0))
        if a > 0 and tp and bt:
            o.line([(tp[0], tp[1]), (bt[0], bt[1])], TEXT, 2.0, a); o.line([(tp[0] - 10, tp[1]), (tp[0] + 10, tp[1])], TEXT, 2.0, a); o.line([(bt[0] - 10, bt[1]), (bt[0] + 10, bt[1])], TEXT, 2.0, a)
            o.text((tp[0] + 26, (tp[1] + bt[1]) / 2 - 44), "25 M TALL", "InterDisplay-Bold.otf", 46, TEXT, a, "l", 1.0); o.text((tp[0] + 26, (tp[1] + bt[1]) / 2 + 14), "4,000 M³", "InterDisplay-Bold.otf", 46, AMBER, P(1208.6, C_SKY + 0.3), "l", 1.0)
        o.note("Shown inflated only for scale – this balloon had never been inflated · house: generic model · colours and panels assumed", P(C_BAL - 0.2, C_SKY + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    def s_himmel(self, ta):
        """Blick zum Himmel: es fehlt der Wind (der Rauch steigt gerade auf)."""
        R, cam, o, P, G = self._start(ta, [(C_SKY, (2.6, -2.2, 2.3, 11.5, -26, -6)), (C_WIND, (2.9, -2.7, 2.2, 8.0, -46, -12))])
        self._haus(cam, ta); R.draw(self.attic_win, emis=1.0); I.schatten(R, cam, self.sh_sky, 0.5, hub=0.05)
        R.draw(self.sky_men, glow=G(C_SKY + 0.4, 1213.2, 0.10)); self._rauch(ta, 0.0)
        o.note("House and figures are generic models · houses chosen at random – not the real addresses", P(C_SKY - 0.2, C_WIND + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    def s_sep(self, ta):
        """15. September: ein Gewitter zieht durch, dann steter Wind aus Norden; unter dem Dach wird noch genaeht."""
        R, cam, o, P, G = self._start(ta, [(C_SEP, (1, 3, 7.5, 46, -34, -9)), (1241.2, (1, 2, 6.5, 36, -40, -8)), (C_LAST, (HX + 0.6, HY - 3.2, 5.0, 15, -34, -13))])
        fl = max(pulse(ta, 1237.0, 1237.35, 0.05, 0.25), pulse(ta, 1238.5, 1238.9, 0.05, 0.3), 0.0)
        self._haus(cam, ta, fl, 1.0 - (ramp(ta, C_SEP - 0.2, C_SEP + 0.2) * (1 - ramp(ta, 1239.5, 1242.0))))
        R.draw(self.attic_win, emis=1.0 + 1.0 * P(1243.0, C_LAST + 0.5, 0.6, 0.3)); wind = ramp(ta, 1239.6, 1241.2)
        I.schatten(R, cam, self.sh_sep, 0.45, hub=0.05); R.draw(self.sep_all)
        sh = 34.0 * (ta - 1233.0); D = []
        for x, y, z, r in self.cloud: D.append([x, y - sh, z, r, 0.09 + 0.35 * fl, 0.10 + 0.38 * fl, 0.14 + 0.45 * fl])
        R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0)
        for k, b in enumerate(self.bolt): R.line(b, (0.85, 0.9, 1.0), 3.0, max(pulse(ta, (1237.0, 1238.5)[k], (1237.3, 1238.85)[k], 0.04, 0.2), 0.0), 3.0, depth=False)
        for i, wl in enumerate(self.winds):
            u = ((ta * 0.30 + i * 0.37) % 1.0) * 1.35; R.line(wl, AMBER, 5.0, 0.8 * wind * (1 - 0.6 * ramp(ta, 1243.0, 1245.0)), 2.2, to=min(u, 1.0), frm=max(u - 0.35, 0.0))
        self._rauch(ta, wind)
        q = cam.px((0, 150, 24)); a = wind * P(1239.8, 1243.4)
        if q and a > 0: o.text((min(max(q[0], 140), W - 140), max(q[1] - 40, 70)), "NORTH", "Inter-Bold.otf", 22, AMBER, a, "m", 4.0)
        Z.zeitstrahl(o, ta, 1236.2, 1243.2, [Z.M("fund", 1236.2, sub="BALLOON FOUND", kurz=True), Z.M("zeitung", 1236.2, sub="IN THE NEWSPAPER", kurz=True)], jetzt=(Z.D["zeitung"] + 0.065, Z.D["gewitter"], 1236.3, 1237.6, "15 SEPTEMBER"), jetzt_sub="WIND FROM THE NORTH", von=Z.FENSTER["sommer"][0], bis=Z.FENSTER["sommer"][1])
        if ta > 1243.4: o.note("House and figures are generic models · storm and wind streaks are schematic", P(1243.4, C_LAST + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

    def s_pack(self, ta):
        cam = campath([(t - A0, v) for t, v in PACK_K], ta - A0); self._cam = cam
        return pack_bild(self.R, dict(set=self.set, attic_win=self.attic_win, gesp=self.gesp, pack=self.pack, schatten=self.sh_pack), ta, cam, Overlay(cam), ramp(ta, C_PACK - 0.2, C_PACK + 0.4))

    # ---- Karte: der Wind muss aus Norden kommen – sonst traegt er sie tiefer ins Land
    def s_wind(self, ta):
        px, py, hp = PN[0], PN[1], self.hp; by = float(self.bp[1])
        R, cam, o, P, G = self._start(ta, [(C_WIND, (px, py - 15000, hp, 66000, 0, 52)), (C_RADIO, (px, py - 17000, hp, 60000, 0, 50))])
        zs = self._karte(cam, ta); good = P(1216.9, 1222.9, 0.4, 0.4); bad = P(1223.0, C_RADIO + 0.3, 0.3, 0.3); d = cam.dist
        for i in range(len(self.wn)):
            u = ((ta * 0.20 + i * 0.37) % 1.0) * 1.3
            if good > 0: R.line(self.wn[i], AMBER, 3.6, good * 0.9, 2.4, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
            if bad > 0: R.line(self.ws[i], RED, 3.6, bad * 0.9, 2.4, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
        # ein Ballon als Zeichen: treibt mit dem Nordwind ueber die Grenze / mit dem Suedwind tiefer ins Land (schematisch)
        x0, y0 = px + 5000.0, by + 12000.0; k = d * 0.0030
        for al, yy in ((good, y0 - (12000.0 + 7500.0) * ease(ramp(ta, 1218.2, 1222.6))), (bad, y0 + 15000.0 * ease(ramp(ta, 1223.1, 1225.6)))):
            if al > 0.01:
                z = float(self.w.height(x0, yy)[0]) * zs + 600.0; M = np.diag([k, k, k, 1.0]); M[:3, 3] = (x0, yy, z)
                for e in self.env: R.draw(e, M, zs=1.0, alpha=min(al, 0.9999) if al < 1 else 1.0, emis=0.9, lit=0)
        a = P(C_WIND - 0.3, C_RADIO + 0.3, 0.4, 0.4); self.U.labels(o, cam, a, big=("Pößneck",), zs=zs)
        o.tag((self.bp[0], self.bp[1], (self.bp[2] + 40.0) * zs), "BORDER", a, 190, 50, 24, RED)
        q = cam.px((px - 21000, py + 15000, 900.0 * zs))
        if q: o.text((q[0], q[1] - 34), "NORTH WIND", "Inter-Bold.otf", 22, AMBER, good, "l", 3.0)
        q = cam.px((px - 21000, by - 13000, 900.0 * zs))
        if q: o.text((q[0], q[1] + 12), "SOUTH WIND", "Inter-Bold.otf", 22, RED, bad, "l", 3.0)
        o.note("Terrain: Mapzen terrain tiles · wind arrows and balloon are schematic", a)
        return R.end(o.im if o.used else None, bloom=1.0)

    # ---- Westradio: der Segelflug-Wetterbericht (Radio leuchtet, Windkarte)
    def s_radio(self, ta):
        an = self.an; rp = self.radio_p
        R, cam, o, P, G = self._start(ta, [(C_RADIO, (rp[0] + 0.3, rp[1] + 0.1, 0.85, 6.4, -34, 18)), (C_SEP, (rp[0] + 0.1, rp[1], 0.8, 5.0, -50, 14))])
        hoer = self.listen[int((ta - C_RADIO) / 5.2 * self.NL) % self.NL]
        R.env.update(**self.INNER); orte.licht(R, an, [self.room, hoer, self.radio], kraft=0.50); on = P(C_RADIO + 0.2, C_SEP + 0.5, 0.5, 0.4); fl = 0.85 + 0.15 * math.sin(ta * 3.1)
        R.lights = R.lights[:3] + [((rp[0] + 0.25, rp[1] - 0.30, 0.80), 2.8, tuple(c * 1.3 * on * fl for c in (1.0, 0.70, 0.35)))]
        R.begin(cam, fog=0.0, innen=True); R.draw(self.room); R.draw(hoer); R.draw(self.radio, emis=0.4 + 0.9 * on * fl, glow=tuple(c * 0.10 * on for c in AM))
        a = P(1229.4, C_SEP + 0.2, 0.5, 0.4); q = cam.px(self.radio_tip)
        if a > 0 and q: wetterkarte(o, q, a, ta)
        o.note("Interior, radio and figures are generic models – not the real room or people · wind chart is schematic", P(C_RADIO - 0.2, C_SEP + 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85)

def wetterkarte(o, q, a, ta):
    """Kleine Windkarte, die aus der Antenne des Radios aufsteigt (schematisch): Isobaren, Pfeile aus Norden."""
    w, h = 340, 236; x0 = min(max(q[0] + 70, 40), W - w - 40); y0 = max(q[1] - h - 150, 60); sl = (1 - a) * 24
    o.line([(q[0], q[1]), (x0 + 16, y0 + h + sl)], (150, 160, 180), 1.5, a * 0.6); y0 += sl
    o.plate((x0, y0, x0 + w, y0 + h), a * 0.92)
    for k in range(4): o.line([(x0 + 18 + (w - 36) * u, y0 + 48 + 46 * k + 16 * math.sin(u * 3.4 + k * 0.9)) for u in np.linspace(0, 1, 28)], (96, 110, 138), 1.6, a * 0.8)
    o.text((x0 + w / 2, y0 + 10), "N", "Inter-Bold.otf", 20, TEXT_DIM, a, "m", 1.0, shadow=False)
    for i in range(4):
        ax = x0 + 62 + 72 * i; dr = 10 * ((ta * 0.6 + i * 0.3) % 1.0); ay0 = y0 + 58 + 14 * (i % 2) + dr; ay1 = ay0 + 96
        o.line([(ax, ay0), (ax, ay1)], AMBER, 3.5, a); o.line([(ax - 10, ay1 - 13), (ax, ay1), (ax + 10, ay1 - 13)], AMBER, 3.5, a)

X0 = 98

if __name__ == "__main__":
    run(Dritter())
