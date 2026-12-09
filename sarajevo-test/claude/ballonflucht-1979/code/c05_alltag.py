"""Alltag und Staatssicherheit (5:47-7:26 der Aufnahme), Fassung 3: eine ganze Stadt bei Nacht als Modell, erzaehlt in EINER
durchgehenden Kamerafahrt (Rueckmeldung 7): Werktor -> Wohnblock -> Kindergarten -> Hauptstrasse/Markt -> Neubauviertel ->
Fassade -> Dienststelle der Staatssicherheit -> "du und die drei" -> Gefaengnis -> Flug zur Grenze -> Zaun (Zeitachse) -> Kinder
-> Abheben. Kein Schnitt; die Kamera dreht ueber die ganze Szene im Uhrzeigersinn (Blick anfangs nach Nordwesten, am Schluss nach
Sueden), damit nirgends eine schnelle Kehrtwende noetig ist.

Die Stadt ist ein Sinnbild (kein bestimmter Ort, Entfernungen gestaucht) und im Bild so gekennzeichnet. Zahlen stehen nur dort,
wo der Sprecher sie nennt. Die Alltagsdetails folgen quellen/alltag-ddr-1979.md (nur dort Belegtes; siehe DETAILS unten).

Kein Flimmern: Boden, Felder, Strassen, Gehwege und Lichtflecken sind EINE gemalte Schicht ohne Tiefenpruefung (nichts liegt
deckungsgleich im Tiefenpuffer; die Felder sind ein Flickenteppich ohne Ueberlappung). Feine Details haengen in Gruppen, die mit
der Entfernung zur Kamera ausgeblendet werden.

Pruefen der Fahrt:  python3 code/c05_alltag.py pfad     (Tempo, Schwenktempo, Abstand zu Haeusern/Baeumen/Laternen)

DETAILS (Quelle: quellen/alltag-ddr-1979.md, Abschnitt/Top-25-Nummer):
  Kohlenhaufen mit Holzrutsche ins Kellerfenster, Kohlen-Lkw (Top 1, 18; Abschn. 4) · Rauch nur ueber der Altstadt (Top 2) ·
  wenige Autos, Proportionen Trabant 601 / Wartburg 353 (Top 3; Abschn. 1; Farben nicht belegt -> gedeckte Toene, angenommen) ·
  KONSUM-Leuchtschrift am Markt (Top 4; nur Schriftzug, nicht das K-Zeichen) · rotes Spruchband "30 JAHRE DDR" am Werktor (Top 5) ·
  "Strasse der Besten" hinter dem Tor (Top 6) · gelbe Telefonzelle (Top 7) · grosse Antennen, alle in eine Richtung (Top 8;
  Richtung selbst nicht belegt) · leerstehende Haeuser mit abgeplatztem Putz (Top 10) · Kinderkombination als Flachdach-Typenbau
  mit hoeherem Mittelteil (Top 11) · Krippenwagen (Top 12) · Barkas-Kastenwagen an Dienststelle und Gefaengnis (Top 16) ·
  Dienststelle als unauffaelliges mittelgrosses Haus ohne Antennenmast (Top 17; Abschn. 7) · Wartehalle aus Beton-Fertigteilen
  und Ikarus-Bus (Top 19; Lackierung nicht belegt) · Kleinroller am Werktor (Top 20) · Reck im Wohnhof (Top 21) · Kaufhalle
  (Top 22) · Fahrraeder (Top 23) · runde verzinkte Muelltonnen (Top 24) · Frau mit Kittelschuerze und Beutel (Top 25) ·
  Pfoertnerhaus am Werktor (Abschn. 5) · Zeitungskiosk (Abschn. 3) · Neubauten hoechstens fuenf Geschosse, ein Block im Bau
  (Abschn. 2: Q3A/P2; WBS-70-Hochhaeuser waeren fuer eine Kleinstadt 1979 zu frueh).
  NICHT gebaut, weil dort unbelegt: Litfasssaeule, Waescheplatz/Teppichstange, Warteschlange, Kopfsteinpflaster, Baenke, Handwagen,
  Briefkasten, Haltestellenschild, HO-/VEB-Schriftzug, Polizeiwagen, Fahnen (kein Beflaggungstag), Pionierhalstuecher am Abend."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c04_grenze import tower
import innen
import schnitt as SN
from scipy.interpolate import PchipInterpolator

A0, A1 = 346.6, 445.9
T_LIFT = 443.2                                       # ab hier hebt die Kamera steil ab (Uebergang zu Part 2, statt Abblenden)
FH = 2.8
DEPTH = 12.0
FAB = (-470.0, 20.0); GATE = (FAB[0] + 100.0, FAB[1])   # Fabrik, Werktor (Ostseite der Mauer)
WBL = [(-286.0, 74.0, 60, 5), (-286.0, 128.0, 60, 4)]   # Werkssiedlung: zwei Bloecke am Werk
KG = (-226.0, 44.0)                                  # Kinderkombination (Krippe + Kindergarten)
EST = (430.0, 0.0)                                   # Neubauviertel (hoechstens fuenf Geschosse)
BLOCKS = [(EST[0] + dx, dy, L, n) for dy, row in ((150, ((-75, 96, 5), (60, 84, 5))), (75, ((-90, 72, 5), (30, 108, 4))), (-5, ((-70, 108, 5), (70, 72, 5))),
                                                     (-85, ((-85, 84, 4), (45, 96, 5))), (-160, ((-60, 108, 5), (75, 60, 4)))) for dx, L, n in row] + WBL
SITE = (600.0, 96.0)                                 # Block im Bau
KH = (420.0, -238.0)                                 # Kaufhalle am Suedrand des Neubauviertels
KIDS = (420.0, -283.0)                               # die drei Kinder am Schluss (Wiese am Stadtrand)
STASI = (232.0, 52.0)
JAIL = (362.0, 330.0)
YOU = (360.0, 178.0)                                 # "du" (noerdlich des Blocks 355/150, vor dessen Nordfassade)
FENCE_Y = -1100.0
WAYX = 292.0                                         # Landstrasse zur Grenze
WARMC = np.array((1.0, 0.76, 0.42)); DARKC = np.array((0.045, 0.06, 0.10)); REDC = np.array((1.0, 0.16, 0.12))
AM = (1.0, 0.62, 0.18)
COOL = (0.62, 0.76, 1.0)                             # Faeden der Staatssicherheit: kalt blau (rot leuchtet nur die Grenze)
STREETS = [((-330, 0), (640, 0), 9), ((0, -300), (0, 300), 8), ((-200, 110), (640, 110), 6), ((-200, -110), (640, -110), 6), ((-110, -200), (-110, 300), 6),
           ((110, -200), (110, 300), 6), ((WAYX, -260), (WAYX, 270), 7), ((560, -220), (560, 200), 6), ((-330, -60), (-330, 120), 7), ((WAYX, -200), (640, -200), 6),
           ((-170, 300), (150, 300), 6), ((WAYX, -260), (WAYX, -1000), 6), ((WAYX, 272), (334, 272), 6)]
SKIN = innen.SKIN
OBST = []                                            # Hindernisse fuer die Pruefung der Kamerafahrt: (x0, y0, x1, y1, Hoehe)

# ============================================================================================ Kamerafahrt
def _E(ta, eye, tgt, fov=38.0):
    d = np.subtract(tgt, eye).astype(float); L = float(np.linalg.norm(d))
    return (ta, tgt[0], tgt[1], tgt[2], L, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / L)), fov)

def _O(ta, tx, ty, tz, dist, az, el, fov=38.0):
    return (ta, tx, ty, tz, dist, az, el, fov)

def keys():
    """Schluesselbilder der einen Fahrt. _E: Auge + Blickziel, _O: Ziel, Abstand, Azimut, Hoehenwinkel (wie drei.campath).
    Dazwischen laeuft ein glatter Zug (PCHIP: stetige Geschwindigkeit, kein Ueberschwingen), Abstand logarithmisch."""
    yx, yy = YOU; jx, jy = JAIL; kx, ky = KIDS; F = FENCE_Y + 2.0
    return [
        _E(346.6, (-40, -330, 185), (-300, 30, 0), 37),                    # die Stadt von Suedosten, ruhig auf das Werk zu
        _E(350.4, (-130, -210, 100), (-340, 24, 4), 37),
        _E(353.6, (-198, -122, 36), (-358, 22, 5)),
        _E(356.2, (-214, -98, 26), (-352, 22, 5)),                         # Werktor: "everybody has a job"
        _E(358.6, (-222, -84, 21), (-279, 74, 8)),                         # Wohnblock: "rent"
        _E(361.0, (-232, -52, 11), (-221, 30, 2.5)),                       # Kinderkombination
        _E(363.6, (-240, -18, 5.6), (-221, 30, 1.6)),                      # nah am Spielplatz, langsam weiter
        _E(366.0, (-243, -9, 4.9), (-221, 30, 1.6)),
        CUT,                                                               # Schnitt 1: ins Neubauviertel
        _E(366.0, (196, 236, 96), (400, 120, 8)),                          # Neubauviertel von Nordwesten: "no rich and no poor"
        _E(369.8, (262, 240, 62), (372, 140, 8)),
        _E(373.0, (332, 241, 23), (346, 156, 8)),                          # Nordfassade: "keep your mouth shut"
        _E(376.8, (356, 235, 18.5), (350, 156, 8.5)),
        _E(379.8, (322, 202, 44), (228, 60, 6)),                           # Dienststelle (links der Bildmitte, rechts das Bild)
        _E(382.0, (326, 208, 49), (232, 64, 7)),
        _E(385.6, (348, 234, 57), (300, 100, 8)),                          # zurueck und hoeher: die Faeden reichen in die Stadt
        CUT,                                                               # Schnitt 2: zu "dir" auf dem Hof
        _O(385.6, yx - 0.6, yy - 1.2, 1.2, 12.0, 165, 16),                 # du und die drei
        _O(391.6, yx - 0.6, yy - 1.2, 1.2, 10.0, 190, 14),
        _E(395.4, (yx, 290, 95), (yx, 186, 0)),                            # rueckwaerts hoch: Bild "no university"
        _E(397.8, (jx + 2, 440, 140), (jx, jy - 30, 0)),                   # das Gefaengnis schiebt sich von unten ins Bild
        _O(400.0, jx, jy + 58, 0, 232, 182, 40),
        _O(404.0, jx + 40, jy + 60, 0, 240, 180, 44),                      # Lichterband
        _O(410.0, jx + 40, jy + 62, 0, 215, 185, 40),
        CUT,                                                               # Schnitt 3: Blick zur Grenze
        _E(410.0, (345, 560, 248), (334, F, 3)),                           # ruhiger Gleitflug ueber die Stadt, die Grenze am Horizont
        _E(421.8, (352, 300, 222), (345, F, 3)),
        CUT,                                                               # Schnitt 4: am Zaun
        _E(421.8, (452, F + 46, 7.2), (372, F, 4), 38),                    # am Zaun (von innen), schraeg die Grenze entlang: Zeitachse
        _E(432.4, (426, F + 52, 6.5), (366, F, 4), 38),
        CUT,                                                               # Schnitt 5: die Kinder
        _O(432.4, kx - 0.3, ky + 0.5, 1.1, 17.0, 168, 10),                 # hinter den Kindern, die Grenze am Horizont
        _O(440.6, kx - 0.3, ky + 0.5, 1.1, 9.5, 176, 5),
        _O(T_LIFT, kx - 0.3, ky, 0.95, 7.4, 184, 4),
    ]

CUT = "schnitt"

class _Zug:
    """Ein Stueck Fahrt zwischen zwei Schnitten."""
    def __init__(self, K):
        K = np.array(K, float); az = K[:, 5].copy()
        for i in range(1, len(az)):                                          # Azimut fortlaufend (kuerzester Weg von Schluessel zu Schluessel)
            while az[i] - az[i - 1] > 180: az[i] -= 360
            while az[i] - az[i - 1] < -180: az[i] += 360
        a, e = np.radians(az), np.radians(K[:, 6]); D = np.stack([np.sin(a) * np.cos(e), np.cos(a) * np.cos(e), -np.sin(e)], 1)
        E = K[:, 1:4] - D * K[:, 4:5]; self.T = K[:, 0]
        self.f = [PchipInterpolator(K[:, 0], c) for c in (E[:, 0], E[:, 1], E[:, 2], np.log(K[:, 4]), az, K[:, 6], K[:, 7])]

class Pfad:
    """Auge (x, y, z), Blickrichtung (Azimut, Hoehenwinkel), Abstand zum Blickziel und Bildwinkel laufen je fuer sich als glatter Zug
    durch die Schluesselbilder. Das Auge wird als ORT gefuehrt (nicht als Umlauf um ein Ziel). CUT in keys() = harter Schnitt:
    wenige ruhige Einstellungen statt einer hastigen Fahrt (Rueckmeldung 7: ein Schnitt ist in Ordnung, hastig darf es nicht werden)."""
    def __init__(self):
        Z = [[]]
        for k in keys():
            if k is CUT: Z.append([])
            else: Z[-1].append(k)
        self.Z = [_Zug(z) for z in Z]; self.T = np.array([self.Z[0].T[0], self.Z[-1].T[-1]]); self.cuts = [z.T[0] for z in self.Z[1:]]

    def __call__(self, ta):
        ta = min(max(ta, self.T[0]), self.T[-1]); z = self.Z[sum(1 for c in self.cuts if ta >= c)]
        x, y, z_, ld, az, el, fov = [float(f(ta)) for f in z.f]; dist = math.exp(ld); el = min(el, 89.0)
        a, e = math.radians(az), math.radians(el); d = np.array([math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)])
        return Cam(np.array([x, y, z_]) + d * dist, dist, az, el, fov)

PFAD = Pfad()

def pfad_proben(dt=1 / 30.0):
    ts = np.arange(A0, T_LIFT + 1e-6, dt); C = [PFAD(t) for t in ts]
    return ts, np.array([c.eye for c in C]), np.array([c.target for c in C]), C

# ============================================================================================ Bausteine
def box(g, c0, c1, col, emi=0.0, obst=True):
    g.box(c0, c1, col, emi)
    if obst: OBST.append((min(c0[0], c1[0]), min(c0[1], c1[1]), max(c0[0], c1[0]), max(c0[1], c1[1]), max(c0[2], c1[2])))

def wand(g, P0, U, N):
    """Kaesten in Wandkoordinaten: u entlang der Wand, z hoch, o nach aussen (Fenster, Tueren, Schilder stehen VOR der Wand)."""
    P0, U, N = np.asarray(P0, float), np.asarray(U, float), np.asarray(N, float); Z = np.array([0, 0, 1.0])
    def bx(u0, u1, z0, z1, o0, o1, c, e=0.0):
        a = P0 + U * u0 + Z * z0 + N * o0; b = P0 + U * u1 + Z * z1 + N * o1; g.box(tuple(np.minimum(a, b)), tuple(np.maximum(a, b)), c, e)
    return bx

_GL = {}
def schrift(g, s, P0, N, h, col, emi=0.0, o=0.03, fnt="Inter-Bold.otf"):
    """Schriftzug als flache Rechtecke (Zeilenlaeufe eines gerasterten Schriftbilds), mittig um P0, Hoehe h (Versalhoehe), o vor der Wand."""
    if s not in _GL:
        f = ImageFont.truetype(INTER + fnt, 44); l, t, r, b = f.getbbox(s); im = Image.new("L", (r - l + 4, b - t + 4), 0)
        ImageDraw.Draw(im).text((2 - l, 2 - t), s, font=f, fill=255); _GL[s] = np.asarray(im) > 110
    M = _GL[s]; H_, W_ = M.shape; k = h / H_; P0, N = np.asarray(P0, float), np.asarray(N, float); U = np.array([-N[1], N[0], 0.0]); Z = np.array([0, 0, 1.0]); Q = []
    for r in range(0, H_, 2):
        row = M[r] | M[min(r + 1, H_ - 1)]; x = 0
        while x < W_:
            if row[x]:
                x1 = x
                while x1 < W_ and row[x1]: x1 += 1
                a = P0 + U * ((x - W_ / 2) * k) + Z * ((H_ / 2 - r - 2) * k) + N * o; b = P0 + U * ((x1 - W_ / 2) * k) + Z * ((H_ / 2 - r) * k) + N * o
                Q.append([a, (b[0], b[1], a[2]), b, (a[0], a[1], b[2])]); x = x1
            else: x += 1
    g.quads(Q, col, emi); return W_ * k

def prisma(g, prof, y0, y1, col, emi=0.0):
    """Seitenprofil (x, z) quer ueber die Breite y0..y1 gezogen (Fahrzeugkoerper)."""
    P = np.array(prof, float); n = len(P)
    g.quads([[(P[i][0], y0, P[i][1]), (P[(i + 1) % n][0], y0, P[(i + 1) % n][1]), (P[(i + 1) % n][0], y1, P[(i + 1) % n][1]), (P[i][0], y1, P[i][1])] for i in range(n)], col, emi)
    c = P.mean(0)
    for yy in (y0, y1): g.tris([[(c[0], yy, c[1]), (P[i][0], yy, P[i][1]), (P[(i + 1) % n][0], yy, P[(i + 1) % n][1])] for i in range(n)], col, emi)

def rad(g, x, y, r, wd=0.16, seg=12):
    innen.add(g, Geo().revolve([(1e-4, -wd / 2), (r, -wd / 2), (r, wd / 2), (1e-4, wd / 2)], seg, (0.06, 0.06, 0.07)), innen.tr(x, y, r) @ innen.rx(math.pi / 2))
    innen.add(g, Geo().revolve([(1e-4, -wd / 2 - 0.01), (r * 0.5, -wd / 2 - 0.01), (r * 0.5, wd / 2 + 0.01), (1e-4, wd / 2 + 0.01)], seg, (0.50, 0.50, 0.52)), innen.tr(x, y, r) @ innen.rx(math.pi / 2))

def dreh(geo, ang):
    return innen.add(Geo(), geo, innen.rz(ang))

def pkw(L=3.56, Wd=1.50, Hh=1.44, col=(0.70, 0.68, 0.58), lights=True, kombi=False):
    """Kleinwagen mit kantigem Stufenheck (allgemeines Modell; Proportionen Trabant 601: 3,56 x 1,50 x 1,44 m bzw. Wartburg 353:
    4,22 x 1,64 x 1,50 m). Front = +x, Raeder auf z = 0."""
    g = Geo(); a = L / 2; w = Wd / 2; bz = 0.62 * Hh; gl = (0.07, 0.09, 0.13); dk = tuple(c * 0.7 for c in col)
    prisma(g, [(-a, 0.27), (-a, bz - 0.08), (-a + 0.08, bz), (a - 0.14, bz - 0.04), (a, bz - 0.12), (a, 0.27)], -w, w, col)
    x1, x2, x3, x4 = (-a + (0.10 if kombi else 0.62), -a + (0.22 if kombi else 0.88), a - 1.48, a - 1.10)
    prisma(g, [(x1, bz - 0.01), (x2, Hh - 0.05), (x3, Hh - 0.05), (x4, bz - 0.01)], -w + 0.07, w - 0.07, gl)
    prisma(g, [(x2 - 0.05, Hh - 0.05), (x2, Hh), (x3, Hh), (x3 + 0.05, Hh - 0.05)], -w + 0.06, w - 0.06, col)
    xm = (x2 + x3) / 2
    for sy in (-1, 1):
        g.box((xm - 0.05, sy * (w - 0.075), bz - 0.01), (xm + 0.05, sy * (w - 0.045), Hh - 0.05), col)                 # B-Saeule
        for xx in (-a + 0.74, a - 0.80): rad(g, xx, sy * (w - 0.10), 0.27 if L < 4 else 0.30)
        g.box((a - 0.01, sy * (w - 0.42), bz - 0.30), (a + 0.025, sy * (w - 0.14), bz - 0.14), (1.0, 0.93, 0.70) if lights else (0.78, 0.78, 0.72), 2.6 if lights else 0.0)
        g.box((-a - 0.025, sy * (w - 0.36), bz - 0.28), (-a + 0.01, sy * (w - 0.12), bz - 0.16), (0.85, 0.12, 0.08) if lights else (0.45, 0.08, 0.06), 0.55 if lights else 0.0)
    for sx in (-1, 1): g.box((sx * a - 0.06, -w - 0.01, 0.30), (sx * a + 0.06, w + 0.01, 0.40), (0.62, 0.62, 0.64))                # Stossstangen
    g.box((-a + 0.2, -w + 0.05, 0.16), (a - 0.2, w - 0.05, 0.30), (0.05, 0.05, 0.06))
    return g

def kastenwagen(col=(0.52, 0.55, 0.52)):
    """Frontlenker-Kleintransporter als Kastenwagen (allgemeines Modell; Masse Barkas B 1000: 4,52 x 1,86 x 1,93 m). Front = +x."""
    g = Geo(); a, w = 2.26, 0.93; gl = (0.07, 0.09, 0.13)
    prisma(g, [(-a, 0.36), (-a, 1.86), (-a + 0.1, 1.93), (a - 0.75, 1.93), (a - 0.22, 1.30), (a, 1.02), (a, 0.36)], -w, w, col)
    P = [(a - 0.70, 1.84), (a - 0.24, 1.30)]; g.quads([[(P[0][0] + 0.02, -w + 0.12, P[0][1]), (P[1][0] + 0.02, -w + 0.12, P[1][1]), (P[1][0] + 0.02, w - 0.12, P[1][1]), (P[0][0] + 0.02, w - 0.12, P[0][1])]], gl)
    for sy in (-1, 1):
        g.box((a - 1.45, sy * (w + 0.012), 1.22), (a - 0.86, sy * (w - 0.01), 1.76), gl)
        for xx in (-a + 1.0, a - 0.85): rad(g, xx, sy * (w - 0.12), 0.31, 0.18)
        g.box((a - 0.005, sy * 0.52 - 0.11, 0.78), (a + 0.03, sy * 0.52 + 0.11, 0.98), (0.80, 0.80, 0.72))
    g.box((a - 0.03, -w, 0.36), (a + 0.07, w, 0.48), (0.60, 0.60, 0.62)); g.box((-a + 0.2, -w + 0.06, 0.2), (a - 0.2, w - 0.06, 0.37), (0.05, 0.05, 0.06))
    return g

def lkw(load=True):
    """Pritschen-Lkw mit kurzer Haube (allgemeines Modell; Masse IFA W50 L: 6,53 x 2,50 m), beladen mit Briketts. Front = +x."""
    g = Geo(); col = (0.34, 0.42, 0.50); w = 1.22
    prisma(g, [(1.25, 0.95), (1.25, 2.58), (2.45, 2.58), (2.78, 1.80), (3.26, 1.66), (3.26, 0.95)], -w, w, col)
    g.quads([[(2.47, -w + 0.12, 2.52), (2.79, -w + 0.12, 1.82), (2.79, w - 0.12, 1.82), (2.47, w - 0.12, 2.52)]], (0.07, 0.09, 0.13))
    for sy in (-1, 1): g.box((1.55, sy * (w + 0.012), 1.78), (2.35, sy * (w - 0.01), 2.42), (0.07, 0.09, 0.13))
    g.box((-3.26, -0.5, 0.70), (3.1, 0.5, 0.98), (0.07, 0.07, 0.08)); g.box((-3.26, -1.25, 1.10), (1.15, 1.25, 1.24), (0.30, 0.27, 0.22))
    for (c0, c1) in (((-3.26, -1.25, 1.24), (1.15, -1.19, 1.74)), ((-3.26, 1.19, 1.24), (1.15, 1.25, 1.74)), ((-3.26, -1.25, 1.24), (-3.20, 1.25, 1.74)), ((1.09, -1.25, 1.24), (1.15, 1.25, 1.74))): g.box(c0, c1, (0.36, 0.33, 0.27))
    if load: innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.035, 0.033, 0.035), 0.0, 10, 6), innen.tr(-1.1, 0, 1.30) @ innen.sc(2.0, 1.12, 0.62))
    for sy in (-1, 1):
        rad(g, 2.30, sy * 1.02, 0.50, 0.28); rad(g, -1.65, sy * 1.02, 0.50, 0.30); rad(g, -1.65, sy * 0.72, 0.50, 0.26)
        g.box((3.25, sy * 0.80 - 0.12, 1.12), (3.29, sy * 0.80 + 0.12, 1.34), (0.80, 0.80, 0.72))
    g.box((3.2, -1.2, 0.82), (3.34, 1.2, 0.98), (0.20, 0.20, 0.22))
    return g

def bus():
    """Kastenfoermiger Linienbus, 11 m, drei breite Tueren rechts (allgemeines Modell nach den Massen des Ikarus 260; Lackierung
    nicht belegt -> ein heller, neutraler Ton). Front = +x, Tueren auf der Seite -y. Innenlicht an."""
    g = Geo(); a, w = 5.5, 1.25; col = (0.74, 0.70, 0.58); gl = (0.95, 0.86, 0.62)
    prisma(g, [(-a, 0.42), (-a, 2.92), (-a + 0.15, 3.02), (a - 0.25, 3.02), (a, 2.80), (a, 0.42)], -w, w, col)
    g.box((-a + 0.3, -w + 0.1, 0.2), (a - 0.3, w - 0.1, 0.43), (0.05, 0.05, 0.06))
    for sy in (-1, 1):
        g.box((-a + 0.5, sy * (w + 0.015), 1.42), (a - 0.5, sy * (w - 0.01), 2.36), gl, 0.42)                              # Fensterband, innen beleuchtet
        for xx in np.arange(-a + 1.7, a - 0.6, 1.5): g.box((xx - 0.05, sy * (w + 0.03), 1.40), (xx + 0.05, sy * (w - 0.01), 2.38), col)
        for xx in (-a + 2.3, a - 2.6): rad(g, xx, sy * (w - 0.16), 0.50, 0.28)
    for xx in (a - 1.55, 0.3, -a + 1.2): g.box((xx - 0.65, -w - 0.03, 0.50), (xx + 0.65, -w + 0.01, 2.50), (0.30, 0.31, 0.30)); g.box((xx - 0.025, -w - 0.04, 0.50), (xx + 0.025, -w, 2.50), col)
    g.box((a - 0.01, -w + 0.12, 1.30), (a + 0.03, w - 0.12, 2.46), (0.10, 0.12, 0.16)); g.box((a - 0.03, -w, 0.42), (a + 0.08, w, 0.60), (0.30, 0.30, 0.32))
    for sy in (-1, 1): g.box((a - 0.005, sy * 0.85 - 0.13, 0.78), (a + 0.04, sy * 0.85 + 0.13, 0.98), (1.0, 0.93, 0.70), 1.6)
    return g

def roller(col=(0.52, 0.20, 0.16)):
    """Kleinroller mit Beinschild und breitem Hinterradkotfluegel (allgemeines Modell nach Art der Simson Schwalbe KR 51/1). Front = +x."""
    g = Geo()
    for xx in (-0.58, 0.60): rad(g, xx, 0, 0.26, 0.09, 10)
    prisma(g, [(-0.95, 0.36), (-0.92, 0.62), (-0.30, 0.74), (-0.12, 0.50), (-0.12, 0.30), (-0.80, 0.30)], -0.17, 0.17, col)      # Heck mit Kotfluegel
    g.box((-0.12, -0.14, 0.24), (0.30, 0.14, 0.31), col); prisma(g, [(0.28, 0.24), (0.36, 0.24), (0.50, 0.92), (0.42, 0.92)], -0.20, 0.20, col)   # Trittbrett, Beinschild
    g.box((-0.78, -0.13, 0.74), (-0.22, 0.13, 0.81), (0.08, 0.08, 0.09)); innen.limb(g, (0.47, 0, 0.92), (0.40, 0, 1.06), 0.025, 0.025, (0.5, 0.5, 0.52), 6)
    g.box((0.37, -0.28, 1.04), (0.41, 0.28, 1.08), (0.10, 0.10, 0.11)); g.box((0.50, -0.07, 0.84), (0.56, 0.07, 0.96), (0.85, 0.82, 0.65))
    innen.limb(g, (0.60, 0, 0.26), (0.48, 0, 0.88), 0.022, 0.022, (0.5, 0.5, 0.52), 6)
    return g

def fahrrad(col=(0.16, 0.20, 0.18)):
    """Tourenrad (allgemeines Modell). Front = +x."""
    g = Geo(); r = 0.33
    for xx in (-0.52, 0.52): innen.add(g, Geo().revolve([(r - 0.03, -0.012), (r, -0.012), (r, 0.012), (r - 0.03, 0.012), (r - 0.03, -0.012)], 14, (0.07, 0.07, 0.08)), innen.tr(xx, 0, r) @ innen.rx(math.pi / 2))
    for p0, p1 in (((-0.52, 0, r), (-0.12, 0, 0.30)), ((-0.12, 0, 0.30), (0.30, 0, 0.82)), ((0.30, 0, 0.82), (-0.24, 0, 0.80)), ((-0.24, 0, 0.90), (-0.12, 0, 0.30)), ((-0.52, 0, r), (-0.24, 0, 0.80)), ((0.52, 0, r), (0.34, 0, 0.98))):
        innen.limb(g, p0, p1, 0.016, 0.016, col, 5)
    g.box((-0.34, -0.06, 0.90), (-0.14, 0.06, 0.94), (0.10, 0.08, 0.07)); g.box((0.32, -0.24, 0.97), (0.35, 0.24, 1.0), (0.5, 0.5, 0.52))
    return g

def tonne(g, x, y):
    """Runde verzinkte Muelltonne, 0,86 m."""
    g.revolve([(0.21, 0.0), (0.24, 0.80), (0.25, 0.82), (0.25, 0.86), (0.05, 0.90)], 10, (0.50, 0.52, 0.53), center=(x, y, 0))

def mensch(h=1.72, coat=(0.36, 0.38, 0.46), legs=(0.18, 0.19, 0.23), hair=(0.22, 0.17, 0.12), skirt=0, walk=None, bag=None, arms=(0.0, 0.0), kid=False, seg=9):
    """Schlichte Figur fuer die Mittel- und Fernsicht (Blick +x, Fuesse auf z = 0). walk = Phase 0..1 des Gehzyklus
    (ein Zyklus = 1,44 m Weg bei 1,75 m Groesse); arms = Winkel der Arme nach vorn; bag = Farbe eines Beutels in der Hand."""
    g = Geo(); s = h / 1.75; L = innen.limb; dark = tuple(c * 0.72 for c in coat); a = 0.40 * math.sin(2 * math.pi * walk) if walk is not None else 0.0
    hz = 0.885 * s - (0.03 * s * abs(math.sin(2 * math.pi * walk)) if walk is not None else 0.0)
    for sg in (1, -1):
        an = sg * a; hip = np.array([0.0, sg * 0.095 * s, hz]); kn = hip + 0.44 * s * np.array([math.sin(an), 0, -math.cos(an)])
        bend = 0.55 * max(0.0, -sg * math.cos(2 * math.pi * walk)) * abs(math.sin(2 * math.pi * walk) + 0.3) if walk is not None else 0.0
        ft = kn + 0.42 * s * np.array([math.sin(an - bend), 0, -math.cos(an - bend)])
        L(g, hip, kn, 0.088 * s, 0.070 * s, legs, seg); L(g, kn, ft, 0.070 * s, 0.055 * s, legs, seg)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.10, 0.08, 0.07), 0.0, 8, 5), innen.tr(ft[0] + 0.05 * s, ft[1], ft[2] + 0.02 * s) @ innen.sc(0.12 * s, 0.062 * s, 0.05 * s))
    if skirt: innen.add(g, Geo().revolve([(0.25 * s, 0.46 * s), (0.235 * s, 0.62 * s), (0.19 * s, 0.95 * s)], 12, dark), innen.sc(0.72, 1, 1))
    innen.add(g, Geo().revolve([(0.17 * s, 0.80 * s), (0.185 * s, 0.98 * s), (0.20 * s, 1.18 * s), (0.225 * s, 1.36 * s), (0.20 * s, 1.43 * s), (0.08 * s, 1.50 * s)], 12, coat), innen.sc(0.66, 1, 1))
    for k, sg in enumerate((1, -1)):
        an = -sg * a * 0.8 + arms[k]; sh = np.array([0.0, sg * 0.255 * s, 1.40 * s]); ha = sh + 0.58 * s * np.array([math.sin(an), 0, -math.cos(an)])
        L(g, sh, ha, 0.062 * s, 0.045 * s, dark, seg); g.sphere(tuple(ha), 0.047 * s, SKIN, 0.0, 7, 5)
        if bag is not None and k == 1: g.box((ha[0] - 0.16 * s, ha[1] - 0.05, ha[2] - 0.40 * s), (ha[0] + 0.16 * s, ha[1] + 0.05, ha[2] - 0.03 * s), bag)
    hr = (0.070 * s + 0.050) if kid else 0.108 * s; zc = 1.50 * s + hr * 1.02
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, SKIN, 0.0, 12, 8), innen.tr(0, 0, zc) @ innen.sc(hr * 0.96, hr * 0.92, hr * 1.10))
    th = np.linspace(-0.45 if skirt else 0.05, math.pi / 2, 6)
    innen.add(g, Geo().revolve([(max(1e-4, (hr + 0.016) * math.cos(t)), (hr + 0.016) * 1.10 * math.sin(t)) for t in th], 12, hair), innen.tr(-0.022 * s, 0, zc + 0.008))
    return g

def haus(g, cx, cy, wx, wy, h, col, roof, ridge_x, chim=None, schlot=True):
    """Giebelhaus, First laengs der Strasse; Schornstein am First."""
    x0, x1, y0, y1 = cx - wx / 2, cx + wx / 2, cy - wy / 2, cy + wy / 2; g.box((x0, y0, 0), (x1, y1, h), col)
    if ridge_x:
        r = h + wy * 0.42; P = np.array([[x0, y0, h], [x1, y0, h], [x1, y1, h], [x0, y1, h], [x0, cy, r], [x1, cy, r]])
        g.quads([P[[0, 1, 5, 4]], P[[2, 3, 4, 5]]], roof); g.tris([P[[1, 2, 5]], P[[3, 0, 4]]], col); ch = (cx + wx * 0.22, cy + 0.9)
    else:
        r = h + wx * 0.42; P = np.array([[x0, y0, h], [x1, y0, h], [x1, y1, h], [x0, y1, h], [cx, y0, r], [cx, y1, r]])
        g.quads([P[[0, 4, 5, 3]], P[[1, 2, 5, 4]]], roof); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], col); ch = (cx + 0.9, cy + wy * 0.22)
    if schlot: g.box((ch[0] - 0.38, ch[1] - 0.38, r - 1.4), (ch[0] + 0.38, ch[1] + 0.38, r + 0.9), (0.36, 0.25, 0.21))
    OBST.append((x0, y0, x1, y1, r + 0.9))
    if chim is not None: chim.append((ch[0], ch[1], r + 1.0))
    return r

def on_street(x, y, m=0.0, skip=-1):
    for i, ((x0, y0), (x1, y1), w) in enumerate(STREETS):
        if i == skip: continue
        if min(x0, x1) - w / 2 - m < x < max(x0, x1) + w / 2 + m and min(y0, y1) - w / 2 - m < y < max(y0, y1) + w / 2 + m: return True
    return False

def fassade(g, P0, U, N, ln, h, rng, leer=False, laden=False, keller=None):
    """Strassenfassade eines Altstadthauses: Sockel, Tuer, Fenster mit Rahmen und Kreuz; leer = verfallen (dunkel, Putz ab)."""
    bx = wand(g, P0, U, N); fr = (0.70, 0.68, 0.62) if not leer else (0.36, 0.34, 0.32); n = max(2, int(ln / 3.1)); fl = 2 if h > 7.4 else 1; door = int(rng.integers(n))
    bx(-0.02, ln + 0.02, 0, 0.55, 0, 0.05, (0.30, 0.29, 0.28))
    for k in range(fl):
        for c in range(n):
            u = (c + 0.5) * ln / n; z = 1.15 + k * 2.9
            if k == 0 and c == door:
                bx(u - 0.62, u + 0.62, 0, 2.25, 0, 0.07, fr); bx(u - 0.50, u + 0.50, 0, 2.12, 0, 0.11, (0.22, 0.15, 0.11)); bx(u - 0.8, u + 0.8, 0, 0.16, 0, 0.5, (0.36, 0.35, 0.34)); continue
            if laden and k == 0:
                bx(u - 1.15, u + 1.15, 0.7, 2.5, 0, 0.07, fr); bx(u - 1.05, u + 1.05, 0.8, 2.4, 0, 0.11, (1.0, 0.86, 0.60), 0.85); continue
            on = (not leer) and rng.uniform() < 0.55; cc = np.array((1.0, 0.76, 0.42)) * rng.uniform(0.7, 1.05) if on else np.array((0.045, 0.055, 0.085))
            bx(u - 0.62, u + 0.62, z - 0.08, z + 1.48, 0, 0.06, fr); bx(u - 0.54, u + 0.54, z, z + 1.40, 0, 0.09, tuple(cc), 1.0 if on else 0.0)
            bx(u - 0.03, u + 0.03, z, z + 1.40, 0, 0.115, fr); bx(u - 0.54, u + 0.54, z + 0.86, z + 0.92, 0, 0.115, fr)
            if leer and rng.uniform() < 0.4: bx(u - 0.54, u + 0.54, z, z + 1.40, 0, 0.125, (0.30, 0.24, 0.17))                      # vernagelt
    if leer:                                                                                                             # abgeplatzter Putz: Ziegel schauen heraus
        for _ in range(5):
            u = rng.uniform(0.6, ln - 0.6); z = rng.uniform(0.6, h - 1.2); bx(u - rng.uniform(0.3, 0.9), u + rng.uniform(0.3, 0.9), z, z + rng.uniform(0.4, 1.1), 0, 0.035, (0.36, 0.23, 0.18))
    if keller is not None: bx(keller - 0.4, keller + 0.4, 0.12, 0.50, 0, 0.075, (0.02, 0.02, 0.03))
    return door

# ============================================================================================ die Stadt
def stadt(rng):
    """-> dict: flat (gemalte Bodenschicht), main (alles Hohe), det (Detailgruppen), lamps, small (Leuchtfenster), chim, houses"""
    flat = Geo(); g = Geo(); small = []; lamps = []; chim = []; det = {}; S = dict(flat=flat, main=g, det=det)
    def D(name, x, y, r):
        if name not in det: det[name] = dict(c=(x, y), r=r, g=Geo())
        return det[name]["g"]
    def strD(x): k = int((x + 200) // 80); return D("str%d" % k, (k + 0.5) * 80 - 200, 0, 230)
    def F(x0, y0, x1, y1, col): flat.quads([[(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0)]], col)
    # ---- Boden und Felder: Flickenteppich OHNE Ueberlappung (frueher 260 deckungsgleiche Rechtecke auf einer Hoehe -> Blitzen)
    F(-16000, -16000, 16000, 16000, (0.13, 0.19, 0.17)); tones = [(0.15, 0.22, 0.17), (0.19, 0.22, 0.15), (0.12, 0.18, 0.16), (0.21, 0.21, 0.14)]
    def teile(x0, y0, x1, y1, d):
        w, h = x1 - x0, y1 - y0
        if (w < 300 and h < 230) or d > 8 or (max(w, h) < 480 and rng.uniform() < 0.22):
            if x0 < 900 and x1 > -800 and y0 < 600 and y1 > -400: return                        # Stadtgebiet: Wiese
            if rng.uniform() < 0.24: return                                                    # Wiese
            c = np.array(tones[rng.integers(4)]) * rng.uniform(0.86, 1.08); F(x0 + 3, y0 + 3, x1 - 3, y1 - 3, tuple(c)); return
        u = rng.uniform(0.36, 0.64)
        if w > h * 1.15: teile(x0, y0, x0 + w * u, y1, d + 1); teile(x0 + w * u, y0, x1, y1, d + 1)
        else: teile(x0, y0, x1, y0 + h * u, d + 1); teile(x0, y0 + h * u, x1, y1, d + 1)
    teile(-3400, FENCE_Y + 60, 3400, 2600, 0); teile(-3400, -2600, 3400, FENCE_Y - 50, 0)
    # ---- Strassen, Gehwege, Plaetze
    asph = (0.25, 0.26, 0.28); walk = (0.31, 0.31, 0.31)
    for i, ((x0, y0), (x1, y1), w) in enumerate(STREETS):
        if i in (0, 1, 4, 5):                                                                   # Altstadtstrassen: Gehwege
            if x0 == x1: F(x0 - w / 2 - 2.6, max(y0, -292), x0 + w / 2 + 2.6, min(y1, 292), walk)
            else: F(max(x0, -200), y0 - w / 2 - 2.6, min(x1, 240), y0 + w / 2 + 2.6, walk)
    F(-36, -36, 36, 36, (0.30, 0.29, 0.27))
    for (x0, y0), (x1, y1), w in STREETS:
        if x0 == x1: F(x0 - w / 2, y0, x0 + w / 2, y1, asph)
        else: F(x0, y0 - w / 2, x1, y0 + w / 2, asph)
        L = math.hypot(x1 - x0, y1 - y0)
        for s in np.arange(15, L - 5, 38.0):
            if y1 < -320 or L < 60: continue
            px, py = x0 + (x1 - x0) * s / L, y0 + (y1 - y0) * s / L; ox, oy = (w / 2 + 1.2, 0) if x0 == x1 else (0, w / 2 + 1.2)
            if abs(px + ox) < 30 and abs(py + oy) < 30: continue
            lamps.append((px + ox, py + oy, 6.2))
    lamps += [(-352, 6, 6.2), (-352, 34, 6.2), (-238, 9, 6.2), (20, -22, 6.2), (-22, 22, 6.2), (YOU[0] - 14, YOU[1] + 3, 6.2), (YOU[0] + 16, YOU[1] + 5, 6.2), (JAIL[0] - 46, JAIL[1] - 54, 6.2),
              *[(JAIL[0] + a_, JAIL[1] + b_, 6.2) for a_ in (-52, -28, 28, 52) for b_ in (-34, 34)], (KH[0] - 20, KH[1] - 12, 6.2), (KH[0] + 20, KH[1] - 12, 6.2), (STASI[0] + 20, STASI[1] + 22, 6.2), (-262, 64, 6.2), (-310, 64, 6.2)]
    # Laternen, an denen die Kamera dicht vorbeikaeme oder die in der Sichtlinie einer Naheinstellung stuenden, entfallen
    _ts, _EY, _TG, _CS = pfad_proben(1 / 15.0); _nr = np.array([c.dist < 70 for c in _CS]); keep = []
    for x, y, z in lamps:
        c = np.array([x, y, 5.0]); dxy = np.hypot(_EY[:, 0] - x, _EY[:, 1] - y)
        if ((dxy < 13.0) & (_EY[:, 2] < 14.0)).any(): continue
        ab = _TG[_nr] - _EY[_nr]; ap = c - _EY[_nr]; u = np.clip((ap * ab).sum(1) / np.maximum((ab * ab).sum(1), 1e-6), 0, 1)
        if len(u) and ((np.hypot(*(ap - ab * u[:, None])[:, :2].T) < 2.2) & (u > 0.02) & (u < 0.98)).any(): continue
        keep.append((x, y, z))
    lamps = keep
    for x, y, z in lamps:
        g.box((x - 0.09, y - 0.09, 0), (x + 0.09, y + 0.09, 6.0), (0.33, 0.34, 0.36))
    # ---- Markt: Rathaus, Kirche (wie bisher)
    haus(g, 0, 49, 34, 19, 13.0, (0.56, 0.52, 0.44), (0.34, 0.18, 0.15), True, schlot=False)
    box(g, (-4, 36, 0), (4, 44, 26), (0.58, 0.54, 0.46)); g.revolve([(5.6, 26.0), (0.0, 38.0)], 4, (0.22, 0.30, 0.28), smooth=False, center=(0, 40, 0)); OBST.append((-5, 35, 5, 45, 38.5))
    g.box((-1.6, 35.9, 20), (1.6, 36.0, 23.2), (1.0, 0.9, 0.6), 1.6)
    haus(g, -63, 60, 30, 16, 15.0, (0.50, 0.48, 0.45), (0.26, 0.17, 0.15), True)
    box(g, (-90, 54, 0), (-78, 66, 30), (0.50, 0.48, 0.45)); g.revolve([(8.4, 30.0), (0.0, 56.0)], 4, (0.20, 0.27, 0.26), smooth=False, center=(-84, 60, 0)); OBST.append((-92, 52, -76, 68, 44)); OBST.append((-87, 57, -81, 63, 56.5))
    # ---- Altstadt: Giebelhaeuser in Zeilen an den Strassen
    tones_h = [(0.58, 0.52, 0.42), (0.52, 0.50, 0.46), (0.60, 0.47, 0.38), (0.48, 0.50, 0.50), (0.62, 0.58, 0.46)]; roofs = [(0.34, 0.17, 0.14), (0.28, 0.16, 0.14), (0.22, 0.20, 0.20)]
    H = [(44.5, 21, 13, 26, 7.6, -1, 0, True)]                                             # der Konsum am Markt steht schon
    for si in (0, 1, 2, 3, 4, 5, 10):
        (x0, y0), (x1, y1), w = STREETS[si]; L = math.hypot(x1 - x0, y1 - y0); vert = x0 == x1
        for side in (-1, 1):
            s = 5.0
            while s < L - 6:
                ln = rng.uniform(8, 14); dp = rng.uniform(9, 12); mid = s + ln / 2; px, py = x0 + (x1 - x0) * mid / L, y0 + (y1 - y0) * mid / L; off = w / 2 + 2.6 + dp / 2
                cx, cy = (px + side * off, py) if vert else (px, py + side * off); wx, wy = (dp, ln) if vert else (ln, dp)
                s += ln + (0.0 if rng.uniform() < 0.45 else rng.uniform(1.5, 5.0))
                if cx > 232 or cx < -186 or abs(cy) > 290 or (abs(cx) < 47 and abs(cy) < 47) or on_street(cx, cy, max(wx, wy) / 2 + 2.6, si): continue
                if (-98 < cx < -40 and 40 < cy < 78) or (abs(cx) < 24 and 28 < cy < 68) or (abs(cx - STASI[0]) < 40 and abs(cy - STASI[1]) < 40) or (34 < cx < 54 and 4 < cy < 40): continue
                if any(abs(cx - a[0]) < (wx + a[2]) / 2 + 0.4 and abs(cy - a[1]) < (wy + a[3]) / 2 + 0.4 for a in H): continue
                h = rng.uniform(6, 10.5); col = tuple(np.array(tones_h[rng.integers(5)]) * rng.uniform(0.85, 1.08))
                haus(g, cx, cy, wx, wy, h, col, roofs[rng.integers(3)], not vert, chim)
                H.append((cx, cy, wx, wy, h, si, side, vert))
    S["houses"] = H
    # Strassenfassaden mit Fenstern, Tueren, Verfall: nur an der Hauptstrasse (dort faehrt die Kamera nah vorbei); sonst Leuchtfenster
    k_coal = None
    for i, (cx, cy, wx, wy, h, si, side, vert) in enumerate(H):
        if si == 0 and -190 < cx < 40:
            yf = cy - side * wy / 2; dg = strD(cx)
            leer = (i * 7 + 3) % 9 == 0 and side == -1 or (side == 1 and -128 < cx < -112); kel = None
            if side == 1 and k_coal is None and -160 < cx < -140: k_coal = (cx, yf); kel = wx / 2 + 1.6
            if side == 1: fassade(dg, (cx - wx / 2, yf, 0), (1, 0, 0), (0, -1, 0), wx, h, rng, leer, keller=kel)
            else: fassade(dg, (cx + wx / 2, yf, 0), (-1, 0, 0), (0, 1, 0), wx, h, rng, leer)
        elif rng.uniform() < 0.62:
            if vert: small.append((cx - side * (wx / 2 + 0.06), cy + rng.uniform(-wy / 4, wy / 4), rng.uniform(1.6, h - 1.2), 1))
            else: small.append((cx + rng.uniform(-wx / 4, wx / 4), cy - side * (wy / 2 + 0.06), rng.uniform(1.6, h - 1.2), 0))
    # ---- Kohlen: Haufen auf dem Gehweg, Holzrutsche ins Kellerfenster, Schaufel, der Lkw des Kohlenhaendlers, ein Mann
    if k_coal is not None:
        cx, yf = k_coal; dg = D("kohle", cx, yf - 4, 260); ux = cx + 1.6
        innen.add(dg, Geo().sphere((0, 0, 0), 1.0, (0.030, 0.028, 0.030), 0.0, 12, 6), innen.tr(ux - 0.3, yf - 2.0, 0.0) @ innen.sc(1.5, 1.05, 0.72))
        for _ in range(60):
            a, r_ = rng.uniform(0, 6.28), rng.uniform(0.9, 1.9); bx_, by_ = ux - 0.3 + r_ * math.cos(a) * 1.05, yf - 2.0 + r_ * math.sin(a) * 0.7
            if by_ > yf - 0.15: continue
            dg.box((bx_ - 0.09, by_ - 0.045, 0), (bx_ + 0.09, by_ + 0.045, 0.07), (0.035, 0.032, 0.035))
        P = np.array([[ux - 0.33, yf - 1.25, 0.86], [ux + 0.33, yf - 1.25, 0.86], [ux + 0.33, yf - 0.06, 0.34], [ux - 0.33, yf - 0.06, 0.34]]); dg.quads([P], (0.46, 0.34, 0.20)); dg.quads([P - np.array([0, 0, 0.04])], (0.30, 0.22, 0.13))
        for sx in (-0.33, 0.33): dg.quads([[(ux + sx, yf - 1.25, 0.86), (ux + sx, yf - 0.06, 0.34), (ux + sx, yf - 0.06, 0.46), (ux + sx, yf - 1.25, 0.98)]], (0.40, 0.29, 0.17))
        innen.limb(dg, (ux + 1.3, yf - 0.12, 0.0), (ux + 1.25, yf - 0.05, 1.25), 0.02, 0.02, (0.45, 0.33, 0.20), 6); dg.box((ux + 1.16, yf - 0.16, 0.0), (ux + 1.42, yf - 0.10, 0.30), (0.30, 0.31, 0.33))
        innen.put(dg, mensch(1.74, (0.20, 0.21, 0.24), arms=(0.5, 0.5)), ux - 2.1, yf - 2.1, 0, 0.25)
        S["kohle"] = (ux, yf); S["lkw"] = (cx - 6.5, 3.15)
    # ---- Markt: Konsum mit Leuchtschrift, Telefonzelle, Zeitungskiosk
    dm = D("markt", 20, 10, 320); kc = (0.60, 0.56, 0.46)
    haus(g, 44.5, 21, 13, 26, 7.6, kc, (0.30, 0.17, 0.14), False, chim); bx = wand(dm, (38, 8, 0), (0, 1, 0), (-1, 0, 0))
    bx(0, 26, 0, 0.5, 0, 0.05, (0.30, 0.29, 0.28)); bx(0.6, 25.4, 3.25, 4.25, 0, 0.10, (0.16, 0.19, 0.22))
    for u0, u1 in ((1.2, 7.4), (8.8, 11.2), (12.6, 18.8), (20.0, 24.8)):
        if u1 - u0 < 3: bx(u0, u1, 0, 2.5, 0, 0.07, (0.70, 0.68, 0.62)); bx(u0 + 0.15, u1 - 0.15, 0, 2.38, 0, 0.11, (0.95, 0.84, 0.62), 0.7)
        else: bx(u0, u1, 0.6, 2.7, 0, 0.07, (0.70, 0.68, 0.62)); bx(u0 + 0.12, u1 - 0.12, 0.72, 2.58, 0, 0.11, (1.0, 0.88, 0.64), 0.95)
    for c in range(6): u = 2.6 + c * 4.2; bx(u - 0.6, u + 0.6, 5.0, 6.4, 0, 0.06, (0.70, 0.68, 0.62)); bx(u - 0.52, u + 0.52, 5.08, 6.32, 0, 0.09, (1.0, 0.76, 0.42) if c in (1, 4) else (0.045, 0.055, 0.085), 0.9 if c in (1, 4) else 0.0)
    schrift(dm, "KONSUM", (38, 21, 3.75), (-1, 0, 0), 0.74, (1.0, 0.80, 0.42), 2.2, 0.125)
    S["konsum"] = (38, 21)
    tx, ty = 27.0, 27.5                                                                         # Telefonzelle: gelb, innen beleuchtet
    for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): dm.box((tx + sx * 0.5 - 0.05, ty + sy * 0.5 - 0.05, 0), (tx + sx * 0.5 + 0.05, ty + sy * 0.5 + 0.05, 2.3), (0.84, 0.66, 0.12))
    dm.box((tx - 0.56, ty - 0.56, 2.3), (tx + 0.56, ty + 0.56, 2.5), (0.84, 0.66, 0.12)); dm.box((tx - 0.5, ty - 0.5, 0), (tx + 0.5, ty + 0.5, 0.75), (0.80, 0.63, 0.12)); dm.box((tx - 0.45, ty - 0.45, 0.75), (tx + 0.45, ty + 0.45, 2.3), (1.0, 0.90, 0.62), 0.55)
    kx_, ky_ = 24.0, -25.0                                                                      # Zeitungskiosk: kleine Bude mit Verkaufsklappe
    dm.box((kx_ - 1.6, ky_ - 1.2, 0), (kx_ + 1.6, ky_ + 1.2, 2.45), (0.34, 0.40, 0.36)); dm.box((kx_ - 1.9, ky_ - 1.5, 2.45), (kx_ + 1.9, ky_ + 1.9, 2.60), (0.24, 0.25, 0.26))
    dm.box((kx_ - 1.1, ky_ + 1.2, 1.0), (kx_ + 1.1, ky_ + 1.26, 2.0), (1.0, 0.86, 0.58), 0.8); dm.box((kx_ - 1.2, ky_ + 1.2, 0.90), (kx_ + 1.2, ky_ + 1.55, 0.98), (0.30, 0.30, 0.30))
    OBST.append((kx_ - 2, ky_ - 2, kx_ + 2, ky_ + 2, 2.6))
    for (x, y, a, kw) in ((35.2, 12.5, 2.6, dict(coat=(0.30, 0.36, 0.48))), (34.2, 13.6, -0.6, dict(h=1.64, coat=(0.55, 0.42, 0.62), skirt=1, bag=(0.78, 0.50, 0.22))), (33.8, 24.0, 0.0, dict(h=1.66, coat=(0.36, 0.56, 0.60), skirt=1, bag=(0.30, 0.42, 0.70), hair=(0.45, 0.40, 0.34))),
                         (25.2, -22.6, -1.57, dict(coat=(0.34, 0.32, 0.28))), (28.6, 27.4, 3.14, dict(coat=(0.42, 0.40, 0.34)))):
        innen.put(dm, mensch(**kw), x, y, 0, a)
    S["leute"] = [(35.2, 12.5), (34.2, 13.6), (33.8, 24.0), (25.2, -22.6), (28.6, 27.4)]
    innen.put(dm, roller(), 36.6, 5.4, 0, 1.3); innen.put(dm, fahrrad(), 37.5, 30.2, 0, 1.45); innen.put(dm, fahrrad((0.30, 0.16, 0.14)), 37.5, 31.3, 0, 1.5)
    for (x, y) in ((-152.0, -6.75), (-64.0, 6.75), (-97.0, -6.75), (-20.0, 6.75)): tonne(strD(x), x, y)
    # ---- Grosse Antennen fuer den Westempfang auf Daechern an der Hauptstrasse: alle in EINE Richtung gedreht
    def antenne(dg, x, y, z, hgt=2.6, ang=-0.9):
        innen.limb(dg, (x, y, z), (x, y, z + hgt), 0.035, 0.03, (0.50, 0.50, 0.52), 5); c, s_ = math.cos(ang), math.sin(ang)
        for zz, ln in ((hgt, 1.9), (hgt - 0.55, 1.5)):
            innen.limb(dg, (x - c * ln / 2, y - s_ * ln / 2, z + zz), (x + c * ln / 2, y + s_ * ln / 2, z + zz), 0.022, 0.022, (0.56, 0.56, 0.58), 4)
            for u in np.linspace(-0.5, 0.5, 6 if ln > 1.6 else 5): innen.limb(dg, (x + c * ln * u + s_ * 0.42, y + s_ * ln * u - c * 0.42, z + zz), (x + c * ln * u - s_ * 0.42, y + s_ * ln * u + c * 0.42, z + zz), 0.014, 0.014, (0.56, 0.56, 0.58), 4)
    for i, (cx, cy, wx, wy, h, si, side, vert) in enumerate(H):
        if si == 0 and -190 < cx < 30 and i % 2 == 0: antenne(strD(cx), cx - wx * 0.2, cy, h + wy * 0.42 - 0.1)
    # ---- Neubauviertel und Werkssiedlung
    for bi, (cx, cy, L, n) in enumerate(BLOCKS):
        h = n * FH; box(g, (cx - L / 2, cy - DEPTH / 2, 0), (cx + L / 2, cy + DEPTH / 2, h), (0.43, 0.44, 0.46)); g.box((cx - L / 2 - 0.3, cy - DEPTH / 2 - 0.3, h), (cx + L / 2 + 0.3, cy + DEPTH / 2 + 0.3, h + 0.5), (0.30, 0.31, 0.33))
        for k in range(1, n): g.box((cx - L / 2 - 0.04, cy - DEPTH / 2 - 0.04, k * FH - 0.06), (cx + L / 2 + 0.04, cy + DEPTH / 2 + 0.04, k * FH + 0.06), (0.33, 0.34, 0.36))
        for x in np.arange(cx - L / 2 + 6, cx + L / 2 - 1, 12.0):
            g.box((x - 1.0, cy - DEPTH / 2 - 0.9, 0), (x + 1.0, cy - DEPTH / 2, 2.5), (0.30, 0.31, 0.34)); g.box((x - 0.5, cy + DEPTH / 2 - 2, h + 0.5), (x + 0.5, cy + DEPTH / 2 - 1, h + 1.6), (0.36, 0.36, 0.38))
        F(cx - L / 2, cy - DEPTH / 2 - 5, cx + L / 2, cy - DEPTH / 2 - 3, (0.27, 0.28, 0.30))
    # Block an der Nordfassaden-Einstellung: Antennen, Reck, Muelltonnen, Weg
    bx_, by_, bl_, bn_ = BLOCKS[0]; db = D("hof", YOU[0], YOU[1], 300); F(bx_ - bl_ / 2, by_ + DEPTH / 2 + 2.2, bx_ + bl_ / 2, by_ + DEPTH / 2 + 4.0, (0.27, 0.28, 0.30))
    for x in np.arange(bx_ - bl_ / 2 + 7, bx_ + bl_ / 2 - 3, 9.5): antenne(D("dach", bx_, by_, 330), x, by_ + 2.5, bn_ * FH + 0.5, 3.0)
    rx_, ry_ = YOU[0] + 13.5, YOU[1] - 6.0                                                     # Reck (Turnstange) im Wohnhof
    for sx in (-1.1, 1.1): innen.limb(db, (rx_ + sx, ry_, 0), (rx_ + sx, ry_, 1.75), 0.045, 0.045, (0.42, 0.44, 0.46), 6)
    innen.limb(db, (rx_ - 1.1, ry_, 1.7), (rx_ + 1.1, ry_, 1.7), 0.022, 0.022, (0.60, 0.60, 0.62), 6)
    for k in range(3): tonne(db, bx_ - 18 + k * 0.62, by_ + DEPTH / 2 + 1.0)
    for k in range(2): tonne(db, bx_ + 26 + k * 0.62, by_ + DEPTH / 2 + 1.0)
    # ---- Block im Bau: Rohbau ohne Fenster, Plattenstapel, Turmdrehkran (alles massiv, nichts Duennes)
    sx_, sy_ = SITE; box(g, (sx_ - 30, sy_ - 6, 0), (sx_ + 30, sy_ + 6, 3 * FH), (0.52, 0.52, 0.50)); box(g, (sx_ - 30, sy_ - 6, 3 * FH), (sx_ + 2, sy_ + 6, 4 * FH), (0.52, 0.52, 0.50))
    for k in range(4):
        for x in np.arange(sx_ - 27, sx_ + (0 if k == 3 else 28), 6.0): g.box((x - 1.0, sy_ - 6.03, k * FH + 1.0), (x + 1.0, sy_ - 5.9, k * FH + 2.4), (0.05, 0.06, 0.08))
    for k in range(3): g.box((sx_ + 8, sy_ - 22 + k * 0.01, k * 0.34), (sx_ + 14, sy_ - 19, k * 0.34 + 0.3), (0.56, 0.56, 0.54))
    F(sx_ - 36, sy_ - 26, sx_ + 36, sy_ + 12, (0.24, 0.22, 0.19))
    box(g, (sx_ + 19.3, sy_ - 14.7, 0), (sx_ + 20.7, sy_ - 13.3, 30), (0.62, 0.52, 0.18)); g.box((sx_ + 4, sy_ - 14.5, 29), (sx_ + 28, sy_ - 13.5, 30), (0.62, 0.52, 0.18)); g.box((sx_ + 24, sy_ - 15, 27), (sx_ + 27, sy_ - 13, 29), (0.35, 0.35, 0.36))
    OBST.append((sx_ + 4, sy_ - 15, sx_ + 28, sy_ - 13, 30.5))
    # ---- Kaufhalle: eingeschossiger Flachbau mit Schriftzug
    kx, ky = KH; box(g, (kx - 18, ky - 8, 0), (kx + 18, ky + 8, 4.2), (0.50, 0.50, 0.48)); g.box((kx - 18.6, ky - 8.6, 4.2), (kx + 18.6, ky + 8.6, 4.6), (0.28, 0.29, 0.30))
    dk = D("kauf", kx, ky, 420); bx = wand(dk, (kx + 18, ky - 8, 0), (-1, 0, 0), (0, -1, 0)); F(kx - 22, ky - 16, kx + 22, ky - 8, (0.27, 0.28, 0.30))
    for u in np.arange(2.0, 34.1, 4.0): bx(u - 1.7, u + 1.7, 0.8, 3.0, 0, 0.08, (1.0, 0.88, 0.64) if 12 < u < 20 else (0.80, 0.74, 0.58), 0.9 if 12 < u < 20 else 0.30)
    bx(6, 30, 3.25, 4.1, 0, 0.10, (0.20, 0.22, 0.25)); schrift(dk, "KAUFHALLE", (kx, ky - 8, 3.67), (0, -1, 0), 0.52, (0.95, 0.90, 0.75), 1.3, 0.125)
    for k in range(3): tonne(dk, kx + 19.6, ky - 6 + k * 0.62)
    # ---- Kinderkombination: Flachdach-Typenbau, zwei Geschosse, Mittelteil drei Geschosse; Spielplatz davor
    kx, ky = KG; wl = (0.56, 0.54, 0.48)
    box(g, (kx - 17, ky - 5, 0), (kx + 17, ky + 5, 6.4), wl); g.box((kx - 17.4, ky - 5.4, 6.4), (kx + 17.4, ky + 5.4, 6.75), (0.30, 0.30, 0.32)); box(g, (kx - 5, ky - 6.2, 0), (kx + 5, ky + 6.2, 9.6), (0.52, 0.50, 0.45)); g.box((kx - 5.4, ky - 6.6, 9.6), (kx + 5.4, ky + 6.6, 9.95), (0.30, 0.30, 0.32))
    for k in range(2):
        for x in np.arange(kx - 15.2, kx + 15.3, 2.9):
            if abs(x - kx) < 5.6: continue
            g.box((x - 1.1, ky - 5.08, 1.0 + k * 3.2), (x + 1.1, ky - 5.0, 2.6 + k * 3.2), (0.82, 0.62, 0.36) if k == 0 or int(x) % 3 else (0.06, 0.07, 0.10), 0.42 if k == 0 or int(x) % 3 else 0.0)
    for k in range(3): g.box((kx - 3.6, ky - 6.28, 1.0 + k * 3.2), (kx + 3.6, ky - 6.2, 2.6 + k * 3.2), (0.82, 0.64, 0.38) if k < 2 else (0.06, 0.07, 0.10), 0.40 if k < 2 else 0.0)
    g.box((kx - 0.9, ky - 6.34, 0), (kx + 0.9, ky - 6.2, 2.3), (0.24, 0.20, 0.16))
    F(kx - 21, ky - 33, kx + 21, ky - 5, (0.34, 0.31, 0.25)); dk = D("kg", kx, ky - 18, 260); g.box((kx + 8, ky - 22, 0), (kx + 13.5, ky - 16.5, 0.32), (0.50, 0.46, 0.32)); g.box((kx + 8.3, ky - 21.7, 0.0), (kx + 13.2, ky - 16.8, 0.36), (0.62, 0.56, 0.38))
    for sx in (kx - 14.0, kx - 10.4): innen.limb(dk, (sx, ky - 19, 0), (sx, ky - 19, 2.4), 0.06, 0.06, (0.65, 0.26, 0.2), 6)          # Schaukel
    innen.limb(dk, (kx - 14.0, ky - 19, 2.36), (kx - 10.4, ky - 19, 2.36), 0.05, 0.05, (0.65, 0.26, 0.2), 6)
    for sx in (kx - 13.0, kx - 11.4):
        for dx in (-0.22, 0.22): innen.limb(dk, (sx + dx, ky - 19, 2.36), (sx + dx, ky - 19, 0.55), 0.012, 0.012, (0.4, 0.4, 0.42), 4)
        dk.box((sx - 0.25, ky - 19.12, 0.50), (sx + 0.25, ky - 18.88, 0.55), (0.42, 0.30, 0.18))
    for k in range(4): innen.limb(dk, (kx - 3 + k * 0.9, ky - 23, 0), (kx - 3 + k * 0.9, ky - 23, 1.8), 0.035, 0.035, (0.3, 0.45, 0.6), 6)      # Klettergeruest
    for z in (0.7, 1.25, 1.8): innen.limb(dk, (kx - 3, ky - 23, z), (kx - 0.3, ky - 23, z), 0.03, 0.03, (0.3, 0.45, 0.6), 6)
    for sx in (-0.9, 0.9): innen.limb(dk, (kx + 2.5 + sx, ky - 12, 0), (kx + 2.5 + sx, ky - 12, 1.15), 0.04, 0.04, (0.42, 0.44, 0.46), 6)     # Reck
    innen.limb(dk, (kx + 1.6, ky - 12, 1.1), (kx + 3.4, ky - 12, 1.1), 0.02, 0.02, (0.6, 0.6, 0.62), 6)
    prisma(dk, [(0, 0), (0, 1.3), (0.5, 1.3), (2.6, 0.12), (2.6, 0)], ky - 27.6, ky - 26.8, (0.60, 0.60, 0.58))                  # Rutsche aus Beton
    for arr in dk.p[-3:]: arr[:, 0] += kx - 16.5
    for x in np.arange(kx - 21, kx + 21.1, 2.0):                                                # niedriger Zaun zur Strasse
        dk.box((x - 0.04, ky - 33.04, 0), (x + 0.04, ky - 32.96, 1.0), (0.36, 0.38, 0.36))
    dk.box((kx - 21, ky - 33.03, 0.45), (kx + 21, ky - 32.97, 0.52), (0.36, 0.38, 0.36)); dk.box((kx - 21, ky - 33.03, 0.88), (kx + 21, ky - 32.97, 0.95), (0.36, 0.38, 0.36))
    # Krippenwagen: zwei Baenke gegenueber, vier Raeder, Kleinkinder; Erzieherin schiebt
    wx_, wy_ = kx + 15.0, ky - 9.5; dk.box((wx_ - 0.85, wy_ - 0.42, 0.34), (wx_ + 0.85, wy_ + 0.42, 0.42), (0.42, 0.52, 0.62))
    for sy in (-1, 1): dk.box((wx_ - 0.85, wy_ + sy * 0.42 - 0.03, 0.42), (wx_ + 0.85, wy_ + sy * 0.42 + 0.03, 0.80), (0.42, 0.52, 0.62))
    for sx in (-1, 1):
        dk.box((wx_ + sx * 0.85 - 0.03, wy_ - 0.42, 0.42), (wx_ + sx * 0.85 + 0.03, wy_ + 0.42, 0.80), (0.42, 0.52, 0.62))
        for sy in (-1, 1): rad(dk, wx_ + sx * 0.6, wy_ + sy * 0.46, 0.17, 0.07, 8)
        for sy in (-0.2, 0.2): dk.sphere((wx_ + sx * 0.55, wy_ + sy, 0.92), 0.105, SKIN, 0.0, 8, 6); dk.sphere((wx_ + sx * 0.55, wy_ + sy, 0.68), 0.15, ((0.80, 0.40, 0.30), (0.35, 0.50, 0.70))[sy > 0], 0.0, 8, 6)
    innen.limb(dk, (wx_ + 0.85, wy_, 0.8), (wx_ + 1.25, wy_, 1.0), 0.02, 0.02, (0.5, 0.5, 0.52), 5)
    innen.put(dk, mensch(1.66, (0.62, 0.50, 0.62), skirt=1, arms=(0.9, 0.9), hair=(0.40, 0.28, 0.16)), wx_ + 1.55, wy_, 0, math.pi)
    KD = []; cols = [(0.80, 0.36, 0.30), (0.30, 0.46, 0.70), (0.74, 0.62, 0.24), (0.36, 0.58, 0.42), (0.62, 0.40, 0.62)]
    for (x, y, a, ar) in ((kx + 10.5, ky - 19.5, 0.4, (1.1, 1.1)), (kx + 11.6, ky - 18.2, 2.9, (0.5, 0.9)), (kx + 9.6, ky - 17.6, -1.2, (0.9, 0.3)), (kx - 12.9, ky - 17.2, -1.57, (0.9, 0.9)), (kx - 11.3, ky - 20.6, 1.57, (0.3, 0.3)),
                         (kx - 1.5, ky - 21.6, 1.57, (2.4, 2.4)), (kx - 15.8, ky - 25.8, 0.0, (0.2, 0.2)), (kx + 2.5, ky - 13.2, 1.57, (2.2, 2.2)), (kx + 4.5, ky - 26.0, 2.2, (0.4, 1.6)), (kx + 5.6, ky - 25.2, -0.9, (1.6, 0.4)), (kx - 6.0, ky - 12.0, 0.6, (0.3, 0.3)), (kx - 7.0, ky - 11.2, -2.4, (0.3, 0.8))):
        i = len(KD); innen.put(dk, mensch(1.02 + 0.06 * (i % 4), cols[i % 5], hair=((0.40, 0.30, 0.16), (0.22, 0.17, 0.12), (0.62, 0.52, 0.30))[i % 3], skirt=i % 2, arms=ar, kid=True), x, y, 0, a); KD.append((x, y))
    S["kg_leute"] = KD + [(wx_ + 1.55, wy_)]
    # ---- Fabrik: Hallen mit Sheddach, Verwaltungsbau, Schornsteine, Mauer mit Tor
    fx, fy = FAB; brick = (0.40, 0.27, 0.22)
    for i in range(3):
        hy = fy - 95 + i * 80; box(g, (fx - 90, hy - 30, 0), (fx + 30, hy + 30, 11), brick); OBST.append((fx - 90, hy - 30, fx + 30, hy + 30, 16.5))
        for k in range(8):
            x0 = fx - 90 + k * 15.0; P = np.array([[x0, hy - 30, 11], [x0 + 15, hy - 30, 11], [x0 + 15, hy + 30, 11], [x0, hy + 30, 11], [x0, hy - 30, 16], [x0, hy + 30, 16]])
            g.quads([P[[1, 2, 5, 4]]], (0.24, 0.25, 0.27)); g.quads([P[[0, 4, 5, 3]]], (0.95, 0.80, 0.50), 0.55); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], brick)
    g.box((fx + 30.0, fy - 2.6, 0), (fx + 30.12, fy + 2.6, 4.6), (1.0, 0.84, 0.56), 0.9)                                         # Hallentor, hell
    box(g, (fx + 44, fy + 14, 0), (fx + 62, fy + 74, 16), (0.46, 0.44, 0.42))
    for k in range(4):
        for y in np.arange(fy + 18, fy + 71, 4.0): g.box((fx + 62.0, y - 1.1, 1.6 + k * 3.6), (fx + 62.07, y + 1.1, 3.2 + k * 3.6), (1.0, 0.80, 0.50) if (int(y) + k) % 4 == 0 else (0.05, 0.06, 0.09), 0.8 if (int(y) + k) % 4 == 0 else 0.0)
    S["schlote"] = ((fx - 110, fy - 60, 62), (fx - 112, fy + 30, 48), (fx - 104, fy + 100, 48))
    for cx_, cy_, h_ in S["schlote"]:
        g.revolve([(3.2, 0.0), (2.0, h_), (2.3, h_ + 0.8), (1.6, h_ + 0.8)], 12, (0.44, 0.30, 0.25), center=(cx_, cy_, 0)); OBST.append((cx_ - 3.5, cy_ - 3.5, cx_ + 3.5, cy_ + 3.5, h_ + 1))
    gx, gy = GATE; wc = (0.42, 0.42, 0.43)
    for y0, y1 in ((fy - 140, gy - 8), (gy + 8, fy + 150)): box(g, (gx, y0, 0), (gx + 0.5, y1, 2.6), wc)
    g.box((gx - 1, gy - 9, 0), (gx + 1.5, gy - 7, 4.6), wc); g.box((gx - 1, gy + 7, 0), (gx + 1.5, gy + 9, 4.6), wc)
    F(gx - 70, gy - 5, gx + 37, gy + 5, (0.27, 0.27, 0.28)); F(gx + 2, gy - 40, gx + 37, gy + 60, (0.26, 0.26, 0.27))                # Werkstrasse, Vorplatz
    dt = D("tor", gx, gy, 520)
    dt.box((gx + 0.2, gy - 7, 4.5), (gx + 0.45, gy + 7, 5.75), (0.62, 0.10, 0.09)); schrift(dt, "30 JAHRE DDR", (gx + 0.45, gy, 5.12), (1, 0, 0), 0.62, (0.96, 0.92, 0.80), 0.30, 0.03)   # rotes Spruchband
    dt.box((gx - 6.5, gy + 9.6, 0), (gx - 2.5, gy + 13.2, 2.9), (0.50, 0.48, 0.44)); dt.box((gx - 6.8, gy + 9.3, 2.9), (gx - 2.2, gy + 13.5, 3.1), (0.26, 0.26, 0.28))          # Pfoertnerhaus
    dt.box((gx - 5.6, gy + 9.52, 1.0), (gx - 3.4, gy + 9.6, 2.2), (1.0, 0.86, 0.58), 0.9); dt.box((gx - 2.5, gy + 10.4, 1.0), (gx - 2.42, gy + 12.4, 2.2), (1.0, 0.86, 0.58), 0.9)
    innen.put(dt, mensch(1.76, (0.26, 0.30, 0.30)), gx - 1.6, gy + 6.0, 0, -0.5)
    for k in range(7):                                                                          # "Strasse der Besten": gleich grosse Bildtafeln am Weg
        x = gx - 11 - k * 2.6
        for dx in (-0.5, 0.5): dt.box((x + dx - 0.04, gy + 7.16, 0), (x + dx + 0.04, gy + 7.24, 2.3), (0.34, 0.34, 0.35))
        dt.box((x - 0.75, gy + 7.08, 1.0), (x + 0.75, gy + 7.16, 2.5), (0.60, 0.14, 0.12)); dt.box((x - 0.5, gy + 7.03, 1.45), (x + 0.5, gy + 7.08, 2.35), (0.74, 0.72, 0.66), 0.22); dt.box((x - 0.5, gy + 7.03, 1.12), (x + 0.5, gy + 7.08, 1.36), (0.80, 0.78, 0.70), 0.1)
    hx, hy = gx + 31.0, gy - 26.0                                                               # Wartehalle aus Beton-Fertigteilen (auch das Dach), offen zur Strasse
    dt.box((hx - 0.9, hy - 2.6, 0), (hx + 0.9, hy - 2.45, 2.3), (0.56, 0.56, 0.54)); dt.box((hx - 0.9, hy + 2.45, 0), (hx + 0.9, hy + 2.6, 2.3), (0.56, 0.56, 0.54)); dt.box((hx - 0.9, hy - 2.6, 0), (hx - 0.75, hy + 2.6, 2.3), (0.56, 0.56, 0.54))
    dt.box((hx - 1.1, hy - 2.9, 2.3), (hx + 1.5, hy + 2.9, 2.48), (0.50, 0.50, 0.48)); OBST.append((hx - 1.2, hy - 3, hx + 1.6, hy + 3, 2.5))
    TL = [(hx + 0.3, hy - 1.2, 0.0), (hx + 0.5, hy + 0.4, 0.2), (hx + 2.0, hy + 1.6, -0.3)]
    for k, (x, y, a) in enumerate(TL): innen.put(dt, mensch(1.70 + 0.03 * k, ((0.30, 0.34, 0.44), (0.44, 0.36, 0.30), (0.50, 0.44, 0.56))[k], skirt=k == 2), x, y, 0, a)
    df = D("torfein", gx, gy, 230)
    innen.put(df, roller(), gx + 1.4, gy - 12.0, 0, 1.2); innen.put(df, roller((0.30, 0.38, 0.52)), gx + 1.4, gy - 13.4, 0, 1.25)
    for k in range(4): innen.put(df, fahrrad(((0.16, 0.20, 0.18), (0.30, 0.16, 0.14))[k % 2]), gx + 1.2, gy - 16.5 - k * 0.8, 0, 1.3)
    S["tor_leute"] = [(gx - 1.6, gy + 6.0)] + [(x, y) for x, y, a in TL]
    # ---- Dienststelle der Staatssicherheit: unauffaelliges mittelgrosses Haus (25-50 Mitarbeiter), Hofmauer, wenige helle Fenster
    sx_, sy_ = STASI; dkc = (0.36, 0.36, 0.37)
    box(g, (sx_ - 15, sy_ - 6, 0), (sx_ + 15, sy_ + 6, 10.2), dkc); g.box((sx_ - 15.4, sy_ - 6.4, 10.2), (sx_ + 15.4, sy_ + 6.4, 10.7), (0.20, 0.20, 0.22)); g.box((sx_ - 3, sy_ - 2, 10.7), (sx_ + 3, sy_ + 2, 11.6), (0.22, 0.22, 0.24))
    lit = {(0, 6), (1, 5), (1, 6), (2, 2), (2, 7)}
    for k in range(3):
        for c in range(9):
            x = sx_ - 13.2 + c * 3.3; on = (k, c) in lit
            g.box((x - 0.9, sy_ + 6.0, 1.4 + k * 3.1), (x + 0.9, sy_ + 6.07, 3.0 + k * 3.1), (0.72, 0.82, 1.0) if on else (0.05, 0.06, 0.09), 1.0 if on else 0.0)
        for c in range(3):
            y = sy_ - 3.6 + c * 3.6; on = (k, c) in ((1, 2), (2, 0))
            g.box((sx_ + 15.0, y - 0.9, 1.4 + k * 3.1), (sx_ + 15.07, y + 0.9, 3.0 + k * 3.1), (0.72, 0.82, 1.0) if on else (0.05, 0.06, 0.09), 1.0 if on else 0.0)
    for a, b in (((sx_ - 24, sy_ + 23.6), (sx_ + 8, sy_ + 24)), ((sx_ + 14, sy_ + 23.6), (sx_ + 24, sy_ + 24)), ((sx_ - 24, sy_ - 12), (sx_ - 23.6, sy_ + 24)), ((sx_ + 23.6, sy_ - 12), (sx_ + 24, sy_ + 24)), ((sx_ - 24, sy_ - 12), (sx_ + 24, sy_ - 11.6))): box(g, (*a, 0), (*b, 2.8), (0.40, 0.40, 0.41))
    F(sx_ - 23.6, sy_ - 11.6, sx_ + 23.6, sy_ + 23.6, (0.24, 0.24, 0.25)); F(sx_ + 8, sy_ + 23.6, sx_ + 14, sy_ + 60, asph)
    # ---- Gefaengnis: Mauer, Zellenbau, Ecktuerme, Tor
    jx, jy = JAIL; wl = (0.40, 0.39, 0.38)
    for a, b in (((jx - 62, jy - 46), (jx - 35, jy - 45)), ((jx - 27, jy - 46), (jx + 62, jy - 45)), ((jx - 62, jy + 45), (jx + 62, jy + 46)), ((jx - 62, jy - 46), (jx - 61, jy + 46)), ((jx + 61, jy - 46), (jx + 62, jy + 46))): box(g, (*a, 0), (*b, 6.0), wl)
    g.box((jx - 35, jy - 45.8, 0), (jx - 27, jy - 45.2, 4.6), (0.22, 0.23, 0.25)); g.box((jx - 36, jy - 46.3, 0), (jx - 35, jy - 44.7, 6.8), wl); g.box((jx - 27, jy - 46.3, 0), (jx - 26, jy - 44.7, 6.8), wl)
    box(g, (jx - 8, jy - 30, 0), (jx + 8, jy + 30, 13), (0.44, 0.40, 0.36)); haus(g, jx, jy, 82, 17, 13.0, (0.44, 0.40, 0.36), (0.22, 0.20, 0.20), True, schlot=False)
    for sgn in (-1, 1):
        for k in range(4):
            for x in np.arange(jx - 37, jx + 37.1, 4.2):
                if abs(x - jx) < 9: continue
                on = int(x * 7 + k + sgn) % 5 == 0
                g.box((x - 0.5, jy + sgn * 8.5, 2.2 + k * 2.9), (x + 0.5, jy + sgn * 8.57, 3.1 + k * 2.9), (0.9, 0.75, 0.5) if on else (0.06, 0.07, 0.10), 0.8 if on else 0.0)
    for cx_, cy_ in ((jx - 61.5, jy - 45.5), (jx + 61.5, jy - 45.5), (jx - 61.5, jy + 45.5), (jx + 61.5, jy + 45.5)): tower(g, cx_, cy_, 7.0); OBST.append((cx_ - 2.3, cy_ - 2.3, cx_ + 2.3, cy_ + 2.3, 10.2))
    F(jx - 61, jy - 45, jx + 61, jy + 45, (0.22, 0.23, 0.23)); F(jx - 34, jy - 58, jx - 28, jy - 45, asph)
    S["lamps"] = np.array(lamps, np.float32); S["small"] = np.array(small, np.float32); S["chim"] = np.array(chim, np.float32)
    return S

def windows():
    W_ = []
    for b, (cx, cy, L, n) in enumerate(BLOCKS):
        for sgn in (-1, 1):                                                                       # Sued- und Nordfassade
            for k in range(n):
                for j, x in enumerate(np.arange(cx - L / 2 + 2.0, cx + L / 2 - 1.0, 3.0)): W_.append((x, cy + sgn * (DEPTH / 2 + 0.07), k * FH + 1.65, b, k, j))
    return np.array(W_, np.float32)

def pawn():
    g = Geo().revolve([(0.0, 0.0), (0.55, 0.0), (0.20, 1.45), (0.0, 1.5)], 8, (1, 1, 1), 1.0); g.sphere((0, 0, 1.85), 0.42, (1, 1, 1), 1.0, 8, 5); return g

def figure(x, y, ang, h=1.76, coat=(0.36, 0.38, 0.46), skirt=0):
    g = Geo(); sub = Geo(); mo.person(sub, 0.001, 0.0, h, coat, (0.2, 0.2, 0.24), (0.25, 0.2, 0.14), skirt, z=0); mo._put(g, sub, x, y, 0, ang); return g

def scheiben(col, n=7):
    """Weicher Fleck aus ineinanderliegenden Scheiben (Lichtkreis einer Laterne, Bodenschatten): Radius 1, mit alpha zeichnen."""
    g = Geo(); a = np.linspace(0, 2 * math.pi, 25)
    for k in range(n):
        q = 1.0 - 0.82 * (k / (n - 1)) ** 0.8; g.tris([[(0, 0, 0), (q * math.cos(a[i]), q * math.sin(a[i]), 0), (q * math.cos(a[i + 1]), q * math.sin(a[i + 1]), 0)] for i in range(24)], col)
    return g

# Wege der Gehenden: Eckpunkte (achsparallel). Schichtwechsel am Werktor (aus der Halle zum Tor hinaus und umgekehrt), Altstadt.
def _wege():
    gx, gy = GATE; fx = FAB[0]
    return [
        [(fx + 28, gy - 1.2), (gx + 36.5, gy - 1.2), (gx + 36.5, gy + 96)],                      # aus dem Werk, die Werkstrasse nach Norden
        [(fx + 28, gy + 0.2), (gx + 36.8, gy + 0.2), (gx + 36.8, gy - 13.4), (gx + 150, gy - 13.4)],   # aus dem Werk, zur Hauptstrasse, Richtung Altstadt
        [(fx + 28, gy - 2.6), (gx + 33.6, gy - 2.6), (gx + 33.6, gy - 21.6)],                        # aus dem Werk zur Wartehalle
        [(gx + 37.4, gy + 96), (gx + 37.4, gy + 1.8), (fx + 28, gy + 1.8)],                      # zur Nachtschicht hinein
        [(gx + 150, gy - 14.6), (gx + 38.0, gy - 14.6), (gx + 38.0, gy + 3.2), (fx + 28, gy + 3.2)],
        [(-132, 5.4), (-40, 5.4)], [(-40, -5.5), (-196, -5.5)], [(-36, 6.4), (-36, 30)], [(60, -5.5), (230, -5.5)], [(230, 5.5), (40, 5.5)],
    ]

class Alltag:
    name, out, DUR = "c05-alltag", "probe-alltag.mp4", SN.dauer(A0, A1)
    # Schlussbild (letztes Bild der Szene, daran schliesst c06 an): senkrechte Draufsicht, Norden oben
    END = (410.0, FENCE_Y, 0.0, 2500.0, 180.0, 90.0, 30.0)   # ohne Drehung: gerade hoch, Blick kippt nach unten (keine Schraube)

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(9); self.rng = rng
        S = stadt(rng); self.S = S; self.flat = R.mesh(S["flat"]); self.town = R.mesh(S["main"]); lamps = S["lamps"]; small = S["small"]; self.lamp_p = lamps
        self.det = [(d["c"], d["r"], R.mesh(d["g"])) for d in S["det"].values() if d["g"].p]
        self.lamps = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.concatenate([lamps, np.full((len(lamps), 1), 0.42), np.tile((1.0, 0.84, 0.56), (len(lamps), 1))], 1).astype(np.float32))
        lp = lamps.copy(); lp[:, 2] = 0
        self.pools = R.mesh(scheiben((1.0, 0.80, 0.50), 18), np.concatenate([lp, np.full((len(lp), 1), 11.0), np.ones((len(lp), 3))], 1).astype(np.float32))
        self.blob = R.mesh(scheiben((0.0, 0.0, 0.0), 6), np.zeros((700, 7), np.float32))
        # Fenster der Altstadt (klein, fest), Fenster der Bloecke (einzeln schaltbar, beide Fassaden)
        sv = small[small[:, 3] > 0.5]; sh = small[small[:, 3] < 0.5]
        mk = lambda P, geo: R.mesh(geo, np.concatenate([P[:, :3], np.full((len(P), 1), 1.0), np.tile((1.0, 0.78, 0.45), (len(P), 1)) * rng.uniform(0.6, 1.1, (len(P), 1))], 1).astype(np.float32))
        self.sm_v = mk(sv, Geo().box((-0.05, -0.6, -0.6), (0.05, 0.6, 0.6), (1, 1, 1))); self.sm_h = mk(sh, Geo().box((-0.6, -0.05, -0.6), (0.6, 0.05, 0.6), (1, 1, 1)))
        self.win = windows(); n = len(self.win)
        self.wmesh = R.mesh(Geo().box((-0.75, -0.06, -0.7), (0.75, 0.06, 0.7), (1, 1, 1)), np.zeros((n, 7), np.float32))
        self.r1, self.r2, self.wv = rng.uniform(0, 1, n), rng.uniform(0, 1, n), rng.uniform(0.75, 1.1, n)
        self.wtone = np.stack([np.ones(n), rng.uniform(0.92, 1.05, n), rng.uniform(0.75, 1.15, n)], 1)
        # Fensterkreuze an den Bloecken, an denen die Kamera nah ist (Gruppe blendet mit der Entfernung aus)
        for bi in (0, len(BLOCKS) - 2):
            gk = Geo(); m = self.win[self.win[:, 3] == bi]; sg = np.sign(m[:, 1] - BLOCKS[bi][1])
            for (x, y, z, _, _, _), s_ in zip(m, sg):
                gk.box((x - 0.035, y, z - 0.7), (x + 0.035, y + s_ * 0.075, z + 0.7), (0.24, 0.25, 0.27)); gk.box((x - 0.75, y, z + 0.18), (x + 0.75, y + s_ * 0.075, z + 0.25), (0.24, 0.25, 0.27))
            self.det.append(((BLOCKS[bi][0], BLOCKS[bi][1]), 170.0, R.mesh(gk)))
        # ---- Kamerafahrt abtasten: Baeume aus der Bahn und aus der Sichtlinie der Naheinstellungen nehmen
        ts, EY, TG, CS = pfad_proben(1 / 15.0); self.eyes = EY
        tg = Geo(); col = (0.10, 0.20, 0.15); tg.revolve([(0.04, 0.0), (0.04, 0.35)], 5, (0.16, 0.13, 0.11), smooth=False); tg.sphere((0, 0, 0.66), 0.36, col, 0.0, 8, 5)
        inst = []; kx, ky = KG; near = np.array([c.dist < 260 for c in CS])
        for _ in range(5200):
            x, y = rng.uniform(-900, 900), rng.uniform(-520, 620); sz = rng.uniform(7, 13)
            if on_street(x, y, 3.0) or (abs(x) < 40 and abs(y) < 40): continue
            if any(abs(x - cx) < L / 2 + 4 and abs(y - cy) < DEPTH / 2 + 7 for cx, cy, L, _ in BLOCKS): continue
            if -196 < x < 242 and abs(y) < 296 and rng.uniform() < 0.9: continue
            if abs(x - FAB[0] + 20) < 135 and abs(y - FAB[1]) < 160: continue
            if (-376 < x < -326 and -50 < y < 90) or (abs(x - kx) < 25 and -4 < y < ky + 9) or (abs(x - JAIL[0]) < 66 and abs(y - JAIL[1]) < 50) or (abs(x - STASI[0]) < 27 and abs(y - STASI[1] - 6) < 21): continue
            if (abs(x - JAIL[0]) < 70 and JAIL[1] + 60 < y < JAIL[1] + 118) or (abs(x - KH[0]) < 26 and abs(y - KH[1] + 4) < 16) or (abs(x - SITE[0]) < 40 and abs(y - SITE[1] + 6) < 24): continue
            if (x < -240 or x > 660 or abs(y) > 300) and rng.uniform() < 0.55: continue
            if abs(x - KIDS[0]) < 60 and y < KIDS[1] + 17: continue
            if any(o[0] - 3 < x < o[2] + 3 and o[1] - 3 < y < o[3] + 3 for o in OBST): continue
            c = np.array([x, y, 0.66 * sz]); r = 0.36 * sz
            if (np.linalg.norm(EY - c, axis=1) < r + 5.0).any(): continue                        # Kamera kaeme zu nah
            ab = TG[near] - EY[near]; ap = c - EY[near]; u = np.clip((ap * ab).sum(1) / np.maximum((ab * ab).sum(1), 1e-6), 0, 1)
            if len(u) and (np.linalg.norm(ap - ab * u[:, None], axis=1) < r + 3.0).any(): continue     # Baum stuende in der Sichtlinie
            inst.append([x, y, 0, sz, *(rng.uniform(0.7, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.1)]))])
        self.tree_p = np.array(inst, np.float32); self.trees = R.mesh(tg, self.tree_p); print("Fenster", n, "Baeume", len(inst), "Laternen", len(lamps), "Detailgruppen", len(self.det), flush=True)
        # ---- Fahrzeuge: wenige (1979: 36 Pkw je 100 Haushalte), vier Fahrtrichtungen je Typ
        tones = [(0.72, 0.70, 0.60), (0.56, 0.64, 0.70), (0.62, 0.68, 0.58), (0.74, 0.66, 0.50), (0.60, 0.60, 0.62), (0.50, 0.36, 0.30)]
        self.cm = {}
        for typ, kw in (("t", dict(L=3.56, Wd=1.50, Hh=1.44)), ("w", dict(L=4.22, Wd=1.64, Hh=1.50)), ("tp", dict(L=3.56, Wd=1.50, Hh=1.44, lights=False)), ("wp", dict(L=4.22, Wd=1.64, Hh=1.50, lights=False)), ("tk", dict(L=3.56, Wd=1.51, Hh=1.44, lights=False, kombi=True))):
            base = pkw(col=(1, 1, 1), **kw)
            for d in range(4): self.cm[(typ, d)] = R.mesh(dreh(base, d * math.pi / 2), np.zeros((16, 7), np.float32))
        self.cars = [(i, rng.uniform(0, 1), rng.uniform(6, 9) * (1 if i == 0 else rng.choice([-1, 1])), np.array(tones[rng.integers(6)]) * rng.uniform(0.85, 1.05), "tw"[int(rng.uniform() < 0.3)]) for i in (0, 0, 1, 2, 3, 4, 5, 6, 7, 9)]
        park = [(-171.0, 3.5, 2, 0, "tp"), (-84.0, 3.4, 2, 1, "wp"), (-20.0, -26.0, 1, 3, "tp"), (15.0, 26.5, 3, 0, "tk"), (6.5, -150.0, 1, 2, "tp"), (-104.5, 190.0, 3, 4, "wp"), (116.0, -60.0, 1, 1, "tp"), (104.5, 150, 3, 5, "tp"),
                (GATE[0] + 12.0, GATE[1] + 20.0, 1, 2, "tp"), (GATE[0] + 12.0, GATE[1] + 23.2, 1, 0, "wp"), (GATE[0] + 12.0, GATE[1] + 26.4, 1, 3, "tk"), (-262.0, 61.0, 0, 1, "tp"), (-300.0, 61.0, 0, 5, "wp"),
                (330.0, 138.6, 0, 0, "tp"), (372.0, 138.6, 2, 3, "wp"), (470.0, 138.6, 0, 2, "tp"), (322.0, 63.6, 0, 4, "tp"), (430.0, 63.6, 2, 1, "tk"), (340.0, -16.4, 0, 3, "tp"), (480.0, -16.4, 2, 0, "wp"), (350.0, -96.4, 0, 1, "tp"),
                (400.0, -171.4, 2, 2, "tp"), (KH[0] - 14, KH[1] - 12.5, 0, 4, "wp"), (KH[0] + 8, KH[1] - 12.5, 0, 0, "tp"), (STASI[0] - 12, STASI[1] + 14, 0, 4, "wp"), (JAIL[0] - 40, JAIL[1] - 52, 1, 4, "tp")]
        self.park = [(x, y, d, np.array(tones[c]) * 0.95, typ) for x, y, d, c, typ in park]
        self.van = [R.mesh(dreh(kastenwagen(), a)) for a in (0.0,)]; self.vans = [innen.tr(STASI[0] + 2, STASI[1] + 15, 0), innen.tr(JAIL[0] - 31, JAIL[1] - 56, 0) @ innen.rz(math.pi / 2)]
        self.bus = R.mesh(bus()); self.busM = innen.tr(GATE[0] + 38.3, GATE[1] - 26.0, 0) @ innen.rz(-math.pi / 2)
        self.lkw = R.mesh(lkw()); self.lkwM = innen.tr(*S.get("lkw", (0, 0)), 0) @ innen.rz(math.pi) if "lkw" in S else None
        # ---- Gehende: Phasen eines Gehzyklus x vier Richtungen x Typen, als Exemplare
        self.NP = 8; typs = [dict(coat=(0.30, 0.35, 0.46)), dict(coat=(0.42, 0.38, 0.32), hair=(0.14, 0.12, 0.10)), dict(h=1.64, coat=(0.52, 0.40, 0.56), skirt=1, bag=(0.74, 0.50, 0.24), hair=(0.34, 0.24, 0.14)), dict(coat=(0.34, 0.42, 0.36), h=1.78)]
        self.wm = {}
        for v, kw in enumerate(typs):
            for p in range(self.NP):
                base = mensch(walk=p / self.NP, **kw)
                for d in range(4): self.wm[(v, d, p)] = R.mesh(dreh(base, d * math.pi / 2), np.zeros((20, 7), np.float32))
        W_ = _wege(); self.wege = []
        for P in W_:
            P = np.array(P, float); sl = np.linalg.norm(np.diff(P, axis=0), axis=1); self.wege.append((P, np.concatenate([[0], np.cumsum(sl)])))
        self.geher = []                                                                         # (Weg, Start s0, Tempo, Typ, Bezugszeit)
        for w in range(5):
            Lw = self.wege[w][1][-1]
            for k in range(16 if w < 2 else 9 if w == 2 else 10): self.geher.append((w, rng.uniform(-22, Lw * 0.55) if w < 3 else rng.uniform(-10, Lw * 0.6), rng.uniform(1.25, 1.55), int(rng.integers(4)), 352.0))
        for w in range(5, len(W_)):
            Lw = self.wege[w][1][-1]
            for k in range(3 if Lw > 100 else 1): self.geher.append((w, rng.uniform(0, Lw), rng.uniform(1.2, 1.5), int(rng.integers(4)), None))
        self.smoke = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 8, 5), np.zeros((900, 7), np.float32))
        self.pawns = R.mesh(pawn(), np.zeros((2600, 7), np.float32))
        # „du“ und die drei daneben (Kamera steht noerdlich und blickt nach Sueden: "du" von hinten, die drei ihm zugewandt)
        px, py = YOU
        self.you = R.mesh(figure(px, py, -math.pi / 2, 1.78, (0.50, 0.44, 0.30)))
        self.pp = [(px, py), (px + 3.6, py - 1.6), (px - 1.9, py - 3.0), (px - 5.0, py - 1.0)]
        self.three = [R.mesh(figure(*self.pp[1], 0.3 + math.pi, 1.80, (0.30, 0.36, 0.48))), R.mesh(figure(*self.pp[2], -1.9 + math.pi, 1.66, (0.48, 0.30, 0.34), 1)), R.mesh(figure(*self.pp[3], 2.9 + math.pi, 1.74, (0.30, 0.42, 0.36)))]
        # Faeden von der Dienststelle zu den Haeusern
        top = np.array([STASI[0], STASI[1], 11.6]); T = []
        for _ in range(46):
            a, r = rng.uniform(0, 6.28), rng.uniform(120, 560); q = np.array([STASI[0] + 60 + r * math.cos(a) * 1.1, STASI[1] + 30 + r * math.sin(a) * 0.62, rng.uniform(4, 12)])
            u = np.linspace(0, 1, 16)[:, None]; L = top + (q - top) * u; L[:, 2] += 40 * 4 * u[:, 0] * (1 - u[:, 0]); T.append(L.astype(np.float32))
        self.threads = R.lines(T)
        # Gefangene als Lichter (200.000 = 2000 Lichter)
        i = np.arange(2000); self.pris = np.stack([JAIL[0] - 62 + (i % 80) * 1.57, JAIL[1] + 70 + (i // 80) * 1.57], 1)
        # Grenze am Horizont
        g = Geo(); L = []; FX = 7000.0; FXS = np.concatenate([np.arange(-FX, -1500, 500.0), np.arange(-1500, 2300, 20.0), np.arange(2500, FX + 1, 500.0)])   # Draehte in kurzen Stuecken: ein Stueck, das hinter die Kamera reicht, zeichnet der Linienschattierer nicht
                                                     # die Grenze endet nicht: laeuft beiderseits in den Dunst
        for x in np.arange(-FX, FX + 0.1, 5.0): g.box((x - 0.08, FENCE_Y - 0.08, 0), (x + 0.08, FENCE_Y + 0.08, 3.2), (0.50, 0.52, 0.55))
        for z in np.linspace(0.2, 3.1, 11): L.append(np.array([[x, FENCE_Y, z] for x in FXS], np.float32))
        for x in np.arange(-6900, 6900.1, 300.0): tower(g, x + 40, FENCE_Y + 30, 9.0); OBST.append((x + 37.5, FENCE_Y + 27.5, x + 42.5, FENCE_Y + 32.5, 12.2))
        for x in np.arange(-FX, FX + 0.1, 5.0): g.box((x - 0.08, FENCE_Y - 30.08, 0), (x + 0.08, FENCE_Y - 29.92, 3.2), (0.50, 0.52, 0.55))
        for z in np.linspace(0.2, 3.1, 11): L.append(np.array([[x, FENCE_Y - 30, z] for x in FXS], np.float32))
        for x in np.arange(-4975, 5000, 50.0): g.box((x - 0.1, FENCE_Y + 13.9, 0), (x + 0.1, FENCE_Y + 14.1, 8.0), (0.4, 0.4, 0.42)); g.sphere((x, FENCE_Y + 14, 8.2), 0.45, (1.0, 0.92, 0.7), 3.0, 8, 5)
        self.fposts, self.fwire = R.mesh(g), R.lines(L); self.fglow = R.lines([np.array([[x, FENCE_Y, 3.3] for x in FXS], np.float32)])
        self.strip = R.mesh(Geo().quads([[(-FX, FENCE_Y - 26, 0), (FX, FENCE_Y - 26, 0), (FX, FENCE_Y - 4, 0), (-FX, FENCE_Y - 4, 0)]], (0.42, 0.39, 0.31)))
        self.way = R.lines([np.array([[WAYX, y, 1.0] for y in np.arange(-262, FENCE_Y, -10.0)], np.float32)])
        g = Geo(); kx, ky = KIDS; self.kidp = []
        for i, (dx, h, c, sk) in enumerate(((-1.5, 1.30, (0.62, 0.46, 0.20), 0), (-0.4, 1.02, (0.30, 0.44, 0.64), 0), (0.9, 1.16, (0.74, 0.34, 0.30), 1))):
            sub = Geo(); mo.person(sub, 0.001, 0.0, h, c, (0.18, 0.18, 0.22), (0.30, 0.22, 0.13), sk, z=0); mo._put(g, sub, kx + dx, ky - 0.4 * i, 0.0, -math.pi / 2); self.kidp.append((kx + dx, ky - 0.4 * i))
        self.fkids = R.mesh(g)
        # feste Bodenschatten (Figuren, parkende Wagen)
        fl = [(x, y, 0.42) for x, y in S["leute"] + S["tor_leute"]] + [(x, y, 0.30) for x, y in S["kg_leute"]]
        for x, y, d, c, typ in self.park:
            for o in (-0.9, 0.9): fl.append((x + o * (d % 2 == 0), y + o * (d % 2 == 1), 1.25))
        self.fix_sh = np.array(fl, np.float32)

    # ------------------------------------------------------------------------------------------------ Kamera
    def cam(self, ta, lift=0.0):
        c = PFAD(min(ta, T_LIFT))
        if lift <= 0: return c
        # Abheben: das Auge steigt ueber den Kindern steil auf (Hoehe waechst exponentiell), der Blick bleibt knapp unter der Grenze am
        # Horizont, so dass sie nie aus dem Bild geraet; erst hoch oben zieht die Kamera ueber die Grenze, blickt senkrecht hinab.
        # Die Drehung auf "Norden oben" (160 Grad) verteilt sich jetzt ueber fast das ganze Abheben (frueher 176 Grad in der zweiten
        # Haelfte): eine ruhige Schraube statt eines Wirbels am Schluss. lift = 0..1 haengt an der Szenenzeit (laeuft durch die Pause).
        b = self.END; E0 = c.eye; s_ = lift; h = math.exp(mix(math.log(E0[2]), math.log(b[3]), 1 - (1 - s_) ** 1.8))
        q = ease(ramp(s_, 0.35, 0.85)); ex, ey = mix(E0[0], b[0], q), mix(E0[1], b[1], q)
        dF = math.degrees(math.atan2(h - 3.3, max(abs(ey - FENCE_Y), 1e-3))); off0 = c.el - math.degrees(math.atan2(E0[2] - 3.3, abs(E0[1] - FENCE_Y)))
        el = min(90.0, dF + mix(off0, 7.0, ease(ramp(s_, 0.0, 0.2))) * (1 - ease(ramp(s_, 0.45, 0.85))))
        if s_ >= 0.85: el = 90.0
        u = ramp(s_, 0.06, 0.97); az = mix(c.az, b[4], u); dist = min(h / max(math.sin(math.radians(el)), 1e-3), max(c.dist, 3.0 * h))
        a_, e_ = math.radians(az), math.radians(el); d = np.array([math.sin(a_) * math.cos(e_), math.cos(a_) * math.cos(e_), -math.sin(e_)])
        return Cam(np.array([ex, ey, h]) + d * dist, dist, az, el, mix(c.fov, b[6], ease(s_)))

    def lichter(self, ta, cam):
        """Hoechstens vier Punktlichter; Gruppen blenden ueber die Zeit weich ein und aus (kein Springen bei der Fahrt)."""
        kx, ky = KIDS; jx, jy = JAIL; sx, sy = STASI; tx = cam.target[0]; Z = []
        def zone(a, b, L):
            w = pulse(ta, a, b, 1.2, 1.2)
            if w > 0: Z.append((w, L))
        zone(353.5, 359.2, [((GATE[0] + 8, GATE[1], 7.0), 60.0, (0.95, 0.76, 0.48)), ((GATE[0] + 30, GATE[1] - 22, 6.0), 40.0, (0.9, 0.72, 0.45)), ((-270, 60, 7.0), 48.0, (0.9, 0.72, 0.45)), ((KG[0], KG[1] - 14, 5.0), 40.0, (0.95, 0.74, 0.46))])
        zone(358.6, 364.0, [((KG[0], KG[1] - 16, 6.0), 46.0, (0.60, 0.48, 0.31)), ((KG[0] - 14, KG[1] - 24, 6.0), 36.0, (0.50, 0.40, 0.26)), ((-238, 9, 6.2), 38.0, (0.50, 0.40, 0.26)), ((KG[0] + 14, KG[1] - 10, 6.0), 36.0, (0.50, 0.40, 0.26))])
        zone(376.6, 385.6, [((sx + a, sy + b_, 12.0), 90.0, (0.70, 0.78, 1.0)) for a, b_ in ((-22, 26), (24, 26), (30, -4), (0, 34))])
        zone(384.6, 394.4, [((YOU[0] - 14, YOU[1] + 3, 6.2), 46.0, (0.95, 0.76, 0.48)), ((YOU[0] + 16, YOU[1] + 5, 6.2), 46.0, (0.95, 0.76, 0.48)), ((YOU[0], YOU[1] - 12, 5.0), 34.0, (0.8, 0.66, 0.44))])
        zone(395.6, 411.6, [((jx + a, jy + b_, 16.0), 120.0, (0.95, 0.85, 0.65)) for a, b_ in ((-50, -36), (50, -36), (-50, 36), (50, 36))])
        zone(420.6, 433.6, [((tx + a, FENCE_Y + 14, 9.0), 90.0, (0.95, 0.88, 0.7)) for a in (-80, -25, 30, 85)])
        zone(431.4, 460.0, [((kx, ky + 5.0, 4.0), 30.0, (0.95, 0.75, 0.48)), ((kx, ky + 31, 3.0), 30.0, (0.9, 0.70, 0.42))])
        ws = sum(w for w, _ in Z)
        if ws <= 0.0 or ws < 0.999:                                                       # sonst: die Laternen am Blickziel, weich gewichtet
            f = cam.target if cam.dist < 200 else cam.target; d = np.hypot(self.lamp_p[:, 0] - f[0], self.lamp_p[:, 1] - f[1]); o = np.argsort(d)[:5]; d5 = d[o[4]]
            L = [((float(self.lamp_p[i][0]), float(self.lamp_p[i][1]), 6.2), 38.0, tuple(np.array((0.9, 0.72, 0.45)) * min(1.0, (d5 - d[i]) / max(d5 - d[o[0]], 1e-3) * 1.6))) for i in o[:4]]
            Z.append((max(0.0, 1.0 - ws), L))
        Z.sort(key=lambda z: -z[0]); out = []
        if len(Z) > 1 and Z[1][0] > 0.02:                                                # zwei Gruppen zugleich: je die zwei staerksten Lichter
            for w, L in Z[:2]: out += [(p, r, tuple(c * w for c in col)) for p, r, col in L[:2]]
        else: w, L = Z[0]; out = [(p, r, tuple(c * w for c in col)) for p, r, col in L]
        return out[:4]

    def frame(self, t):
        R = self.R; ta, ps, pn = SN.zeit(A0, t); tc = A0 + t                       # tc laeuft auch in einer Pause weiter (Autos, Rauch, Flackern)
        t_l = SN.szenenzeit(A0, T_LIFT); lift = min(1.0, max(0.0, (t - t_l) / max(self.DUR - t_l, 0.1)))
        cam = self.cam(ta, lift); n = len(self.win); d = cam.dist; fx, fy = FAB; S = self.S; eye = cam.eye
        R.env.update(sunDir=(0.35, -0.55, 0.75), sunCol=(0.60, 0.72, 1.0), skyCol=(0.21, 0.26, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        R.lights = self.lichter(ta, cam)
        R.hide = 0.0
        R.begin(cam, fog=0.9 / max(d * 9, 1800.0))
        # ---- Gehende, Fahrzeuge: Orte zuerst (fuer die Bodenschatten in der gemalten Schicht)
        SH = [self.fix_sh]; WK = {}
        for (w, s0, v, typ, tref) in self.geher:
            P, cs = self.wege[w]; s = s0 + v * (tc - (tref if tref is not None else A0))
            if tref is None: s = s % cs[-1]
            if s < 0 or s >= cs[-1]: continue
            k = int(np.searchsorted(cs, s, side="right") - 1); k = min(k, len(P) - 2); u = (s - cs[k]) / max(cs[k + 1] - cs[k], 1e-6); p = P[k] + (P[k + 1] - P[k]) * u; dv = P[k + 1] - P[k]
            dr = (0 if dv[0] > 0 else 2) if abs(dv[0]) > abs(dv[1]) else (1 if dv[1] > 0 else 3)
            WK.setdefault((typ, dr, int((s / 1.42) % 1.0 * self.NP) % self.NP), []).append([p[0], p[1], 0, 1.0, 1, 1, 1])
        if WK: SH.append(np.array([[q[0], q[1], 0.42] for L in WK.values() for q in L], np.float32))
        CR = {}
        for i, ph, v, col, typ in self.cars:
            (x0, y0), (x1, y1), w = STREETS[i]; Ls = math.hypot(x1 - x0, y1 - y0)
            s = (ph * Ls + abs(v) * tc) % Ls; s = s if v > 0 else Ls - s; off = (w / 4) * (1 if v > 0 else -1)
            if x0 == x1: CR.setdefault((typ, 1 if v > 0 else 3), []).append([x0 + off, y0 + s, 0, 1.0, *col])
            else: CR.setdefault((typ, 0 if v > 0 else 2), []).append([x0 + s, y0 - off, 0, 1.0, *col])
        for x, y, d_, col, typ in self.park: CR.setdefault((typ, d_), []).append([x, y, 0, 1.0, *col])
        mv = [q for (typ, d_), L in CR.items() if typ in "tw" for q in L]
        SH.append(np.array([[q[0] + o * (dd % 2 == 0), q[1] + o * (dd % 2 == 1), 1.25] for (typ, dd), L in CR.items() if typ in "tw" for q in L for o in (-0.9, 0.9)], np.float32).reshape(-1, 3))
        # ---- gemalte Bodenschicht ohne Tiefenpruefung: Boden, Felder, Strassen, Grenzstreifen, Lichtkreise, Bodenschatten
        R.ctx.disable(moderngl.DEPTH_TEST)
        R.draw(self.flat, depth_write=False); R.draw(self.strip, depth_write=False)
        R.draw(self.pools, alpha=0.019, lit=0.0, depth_write=False)
        sh = np.concatenate(SH); m = np.hypot(sh[:, 0] - eye[0], sh[:, 1] - eye[1]) < 420
        if ta > 436.0: sh = np.concatenate([sh[m], np.array([(x, y, 0.32) for x, y in self.kidp], np.float32)]); m = np.ones(len(sh), bool)
        if m.any():
            q = sh[m]; R.draw(R.instances(self.blob, np.concatenate([q[:, :2], np.zeros((len(q), 1)), q[:, 2:3], np.ones((len(q), 3))], 1).astype(np.float32)), alpha=0.11, lit=0.0, depth_write=False)
        if 385.5 < ta < 393.2:                                                     # Schatten von "du" und den dreien (wachsen mit den Figuren)
            out = 1 - ramp(ta, 392.6, 393.2); ay = ramp(ta, 385.5, 386.1) * out; W3 = ((386.7, 387.8), (387.8, 389.0), (389.0, 390.4)); gr = [ease(ramp(ta, a, a + 0.55)) for a, _ in W3]
            innen.schatten(R, cam, [(*self.pp[0], 0.0, 0.50)], 0.7 * ay, hub=0.0)
            for k in range(3):
                if gr[k] > 0: innen.schatten(R, cam, [(*self.pp[k + 1], 0.0, 0.50 * (0.5 + 0.5 * gr[k]))], 0.7 * gr[k] * out, hub=0.0)
        R.ctx.enable(moderngl.DEPTH_TEST)
        # ---- Stadt
        R.draw(self.town); R.draw(self.trees); R.draw(self.lamps, emis=2.4, lit=0)
        R.draw(self.sm_v, emis=1.1, lit=0); R.draw(self.sm_h, emis=1.1, lit=0)
        late = []
        for (c, r, m_) in self.det:                                                # Detailgruppen: mit der Entfernung ausblenden (kein Flimmern in der Ferne)
            a = 1.0 - ramp(math.dist((eye[0], eye[1], eye[2]), (c[0], c[1], 0.0)), r * 0.78, r)
            if a >= 0.999: R.draw(m_)
            elif a > 0.01: late.append((m_, a))
        # ---- Fenster der Bloecke
        frac = 0.25 + 0.50 * ramp(ta, 347.0, 354.0); lit = self.r1 < frac
        equal = pulse(ta, 367.9, 371.0, 0.6, 0.8); quiet = ramp(ta, 373.3, 376.4)
        bright = (self.wv * (1 - equal) + 0.95 * equal) * (1.25 - 0.66 * quiet); tone = self.wtone * (1 - equal) + equal
        C = np.where(lit[:, None], WARMC[None] * tone * bright[:, None] * 1.25, DARKC[None])
        inf = self.r2 < 0.075 * ramp(ta, 384.5, 389.0)                              # Zutraeger: Anteil ist ein Sinnbild, keine Zahl
        C = np.where(inf[:, None], REDC[None] * (1.5 + 0.4 * np.sin(ta * 3.0 + self.r1[:, None] * 20)), C)
        rent = pulse(ta, 357.7, 359.5, 0.3, 0.5)
        if rent > 0: C = C * (1 + 0.35 * rent)
        R.draw(R.instances(self.wmesh, np.concatenate([self.win[:, :3], np.ones((n, 1), np.float32), C.astype(np.float32)], 1)), emis=1.0, lit=0)
        # ---- Fahrzeuge
        for key, L in CR.items(): R.draw(R.instances(self.cm[key], np.array(L, np.float32)))
        for M in self.vans: R.draw(self.van[0], M)
        R.draw(self.bus, self.busM)
        if self.lkwM is not None: R.draw(self.lkw, self.lkwM)
        # ---- Menschen
        for key, L in WK.items(): R.draw(R.instances(self.wm[key], np.array(L, np.float32)))
        # ---- du und die drei
        if 385.5 < ta < 393.2:                                                     # jede Figur waechst auf ihr Wort aus dem Boden und blendet ein
            R.draw(self.you, alpha=ay, glow=G(387.2, 392.0, 0.45))
            for k, (a, b_) in enumerate(W3):
                if gr[k] <= 0: continue
                x, y = self.pp[k + 1]; M = innen.tr(x, y, 0) @ innen.sc(0.9 + 0.1 * gr[k], 0.9 + 0.1 * gr[k], 0.04 + 0.96 * gr[k]) @ innen.tr(-x, -y, 0)
                R.draw(self.three[k], M, alpha=min(1.0, ramp(ta, a, a + 0.25)) * out, glow=tuple(max(x, y) for x, y in zip(G(a + 0.1, b_ + 0.2, 0.22, (1.0, 0.16, 0.12)), G(390.5, 392.2, 0.12, (1.0, 0.16, 0.12)))))
        # ---- Grenze
        R.draw(self.fposts); R.line(self.fwire, (0.62, 0.66, 0.72), 1.2, 0.7, 0.5)
        if ta > 429.0: R.draw(self.fkids, glow=G(440.0, 446.0, 0.25))
        for m_, a in late: R.draw(m_, alpha=a)
        # ---- Rauch: Fabrikschlote, duenn aus den Schornsteinen der Altstadt (Ofenheizung); keiner ueber dem Neubauviertel (Fernheizung)
        Sm = []
        for k, (sx, sy, h) in enumerate(S["schlote"]):
            for j in range(30):
                u = ((tc * 0.05 + j / 30.0 + k * 0.37) % 1.0); Sm.append([sx + 46 * u ** 1.3 + 3 * math.sin(j * 2.1 + tc * 0.4), sy + 10 * u + 3 * math.cos(j * 1.3), h + 4 + 34 * u ** 0.7, 2.2 + 7.5 * u, *(np.array((0.34, 0.36, 0.42)) * (1 - 0.6 * u))])
        R.draw(R.instances(self.smoke, np.array(Sm, np.float32)), emis=0.0, alpha=0.5)
        ch = S["chim"]; dd = np.hypot(ch[:, 0] - eye[0], ch[:, 1] - eye[1]); idx = np.argsort(dd)[:120]; Sm = []
        for i in idx:
            if dd[i] > 420: break
            for j in range(6):
                u = (tc * 0.11 + j / 6.0 + i * 0.173) % 1.0; Sm.append([ch[i][0] + 5.5 * u ** 1.2 + 0.25 * math.sin(i + j * 2.1 + tc * 0.7), ch[i][1] + 1.6 * u, ch[i][2] + 0.2 + 4.6 * u ** 0.8, 0.30 + 1.25 * u, *(np.array((0.46, 0.47, 0.50)) * (1 - 0.75 * u))])
        if Sm: R.draw(R.instances(self.smoke, np.array(Sm, np.float32)), emis=0.0, alpha=0.26 * (1 - ramp(eye[2], 180, 330)) + 0.0)
        # ---- Staatssicherheit: Faeden in die Stadt (kalt blau; rot leuchtet nur die Grenze)
        th = pulse(ta, 380.6, 392.6, 0.4, 1.0)
        if th > 0: R.line(self.threads, COOL, 2.0, 0.8 * th, 1.7, to=ramp(ta, 380.8, 385.6), depth=False)
        # ---- Gefangene
        npz = int(2000 * ramp(ta, 405.3, 408.0)); pa = pulse(ta, 405.0, 410.2, 0.3, 0.8)
        if npz > 0 and pa > 0:
            R.draw(R.instances(self.pawns, np.concatenate([self.pris[:npz], np.full((npz, 1), 0.0), np.full((npz, 1), 0.55 * pa), np.tile((1.0, 0.30, 0.22), (npz, 1))], 1).astype(np.float32)), emis=1.2, lit=0)
        fg = max(pulse(ta, 409.4, 446.0, 0.8, 0.1), 0.25 * ramp(ta, 346.6, 348.0))
        R.line(self.fglow, RED, 3.4 + 3.2 * lift, fg, (2.6 - 0.7 * lift) * (0.92 + 0.08 * math.sin(tc * 2.0)), depth=True if (lift <= 0 and ta < 409.0) else "vorn")   # beim Abheben wird die Grenze zur gluehenden Linie
        wy = pulse(ta, 410.8, 418.6, 0.4, 0.6)
        if wy > 0: R.line(self.way, AMBER, 3.0, wy, 1.8, to=ramp(ta, 411.0, 414.0), dash=22.0, depth=False)

        # ================================================= Schrift
        o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=50, plate=False):
            if plate and a > 0.004:                                                # dunkle Platte, wo die Schrift ueber hellen Fenstern steht
                wd = max(font("InterDisplay-Bold.otf", size).getlength(s) + 1.0 * QS * (len(s) - 1), (font("Inter-SemiBold.otf", 21).getlength(sub) + 3.0 * QS * (len(sub) - 1)) if sub else 0) / QS
                o.plate((X - 26, Y - 18, X + wd + 30, Y + size + (56 if sub else 22)), a * 0.9)
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=34, y=950):                                   # auf dunkler Platte: steht sonst gelb auf gelben Fenstern
            if a <= 0.004: return
            wd = (sum(font("Inter-Bold.otf", size).getlength(ch) for ch in s) + 3.0 * QS * (len(s) - 1)) / QS
            o.plate((W / 2 - wd / 2 - 30, y - 16, W / 2 + wd / 2 + 30, y + size + 22), a * 0.92)
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        P_ = lambda a, b_, fi=0.35, fo=0.45: pulse(ta, a, b_, fi, fo)
        o.tag((GATE[0], GATE[1], 5.9), "A JOB FOR EVERYONE", P_(355.7, 357.6), 150, -110, 30, AMBER)
        low("RENT COSTS NEXT TO NOTHING", P_(357.7, 359.4), AMBER)
        a = pulse(ta, 359.7, 362.6, 0.45, 0.45); x0 = W - 96 - 620 + (1 - a) ** 2 * 60                       # Platte unter der Bildzeile (lesbar vor hellen Fenstern)
        o.plate((x0 - 6, 190 + 413 + 12, x0 + 626, 190 + 413 + 60), a * 0.9)
        o.picture("kindergarten", ta, 359.7, 362.6, "r", 620, 190, "KINDERGARTEN FOR 9 OUT OF 10 CHILDREN")
        low("A COUNTRY WITH NO RICH AND NO POOR", P_(367.9, 370.8), AMBER, 38)
        o.picture("kueche", ta, 374.3, 376.9, "r", 660, 180)
        head("THE STASI", P_(379.6, 384.6), "THE STATE'S SECRET POLICE", RED, 46)
        o.picture("abhoeren", ta, 380.8, 384.4, "r", 600, 190, "TENS OF THOUSANDS OF OFFICERS")
        head("SECRET INFORMERS", P_(384.7, 391.7), "RED WINDOW = INFORMER (SHARE IS SYMBOLIC)" if ta < 387.6 else None, RED, 42, plate=True)
        for k, (lab, a, b_) in enumerate((("YOUR COLLEAGUE", 386.7, 387.8), ("YOUR NEIGHBOUR", 387.8, 389.0), ("YOUR BEST FRIEND", 389.0, 390.4))):
            q = cam.px((self.pp[k + 1][0], self.pp[k + 1][1], 2.15))
            if q: o.text((q[0], q[1] - 34), lab, "Inter-Bold.otf", 26, RED, P_(a + 0.2, 391.7), "m", 2.0)
        q = cam.px((self.pp[0][0], self.pp[0][1], 2.15))
        if q: o.text((q[0], q[1] - 34), "YOU", "Inter-Bold.otf", 26, AMBER, P_(387.4, 391.7), "m", 2.0)
        o.picture("universitaet", ta, 393.6, 397.5, "r", 640, 190, "NO UNIVERSITY" if ta < 395.7 else "NO UNIVERSITY · NO GOOD JOB")
        head("PRISON" if ta < 400.9 else "PRISON · UP TO 10 YEARS", P_(399.5, 402.7), None, RED, 42)
        o.picture("zelle", ta, 399.5, 402.7, "r", 600, 190)
        head("AROUND 200,000", P_(405.3, 409.1), "LOCKED UP OVER FOUR DECADES · ONE LIGHT = 100 PEOPLE" if ta < 407.7 else "LOCKED UP FOR POLITICAL REASONS OVER FOUR DECADES · ONE LIGHT = 100 PEOPLE", RED, 50)
        for i, (tt, s_) in enumerate(((411.3, "LEAVING WITHOUT PERMISSION"), (413.8, "TRYING TO LEAVE"), (415.8, "EVEN PREPARING TO LEAVE"))):
            a = P_(tt, 418.4)
            o.text((X + 2, 96 + 42 * i), s_, "Inter-Bold.otf", 26, TEXT, a, "l", 3.0); o.text((X + 510, 96 + 42 * i), "= A CRIME", "Inter-Bold.otf", 26, RED, a, "l", 3.0)
        o.tag((WAYX, FENCE_Y, 3.3), "THE BORDER", P_(410.8, 418.4), 170, -70, 30, RED)
        # Zeitachse 1961 – 1979 – 1989
        ax = P_(421.9, 438.4, 0.6, 0.6)
        if ax > 0:
            x0, x1, yy = 330, 1590, 930; xx = lambda yr: x0 + (x1 - x0) * (yr - 1961) / 28.0
            o.plate((x0 - 110, yy - 105, x1 + 210, yy + 96), ax * 0.82)
            o.line([(x0, yy), (x1, yy)], (120, 132, 152), 3.0, ax * 0.8)
            gr = ramp(ta, 429.9, 432.0); xn = xx(1961 + 18 * gr)
            o.line([(x0, yy), (xn, yy)], RED, 7.0, ax * ramp(ta, 429.8, 430.2))
            for yr, lab, t0, col in ((1961, "1961", 429.8, TEXT), (1979, "1979 · NOW", 428.5, AMBER), (1989, "1989", 424.2, TEXT_DIM)):
                a = ax * ramp(ta, t0, t0 + 0.5); o.line([(xx(yr), yy - 14), (xx(yr), yy + 14)], col, 3.0, a); o.text((xx(yr), yy + 26), lab, "Inter-Bold.otf", 26, col, a, "m", 2.0)
                sub = {1961: "THE WALL IS BUILT", 1989: "THE WALL OPENS"}.get(yr)                # die Ereignisse benennen (Rueckmeldung 7: Zahlen allein erklaeren nichts)
                if sub: o.text((xx(yr), yy + 62), sub, "Inter-Bold.otf", 17, TEXT_DIM, a, "m", 2.0)
            o.text((xx(1989), yy - 62), "WE KNOW: IT COMES DOWN", "Inter-Bold.otf", 22, TEXT_DIM, ax * P_(422.6, 438.4), "m", 2.0)
            o.text((xx(1984), yy - 30), "THEY DON'T  ?  ?  ?", "Inter-Bold.otf", 22, AMBER, ax * P_(426.6, 438.4), "m", 2.0)
            o.text((xx(1970), yy - 34), "18 YEARS", "Inter-Bold.otf", 26, RED, ax * P_(430.8, 438.4), "m", 2.0)
        o.note("Symbolic model town – not a real place; distances compressed (the border was not in sight of most towns)", P_(347.2, 445.4, 0.6, 0.4))
        fade = ramp(t, 0, 0.6)                                                      # kein Abblenden am Schluss: das letzte Bild ist die Draufsicht auf die Grenze
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

def pruefe(sc):
    """Kamerafahrt pruefen: Tempo, Schwenktempo, Abstand zu Haeusern, Baeumen, Laternen."""
    ts, EY, TG, CS = pfad_proben(1 / 30.0); v = np.linalg.norm(np.diff(EY, axis=0), axis=1) * 30; D = TG - EY; D /= np.linalg.norm(D, axis=1, keepdims=True)
    w = np.degrees(np.arccos(np.clip((D[1:] * D[:-1]).sum(1), -1, 1))) * 30; acc = np.abs(np.diff(v)) * 30
    print("  ta      Auge (x, y, z)            Abstand  az    el   Tempo m/s  Schwenk Grad/s")
    for i in range(0, len(ts) - 1, 15):
        c = CS[i]; print(f"{ts[i]:7.1f}  ({c.eye[0]:7.1f},{c.eye[1]:8.1f},{c.eye[2]:6.1f})  {c.dist:7.1f}  {c.az:5.0f} {c.el:5.1f}   {v[i]:7.1f}   {w[i]:6.1f}")
    print(f"groesstes Tempo {v.max():.0f} m/s bei ta {ts[v.argmax()]:.1f}; groesster Schwenk {w.max():.0f} Grad/s bei ta {ts[w.argmax()]:.1f}; groesste Beschleunigung {acc.max():.0f} m/s2 bei ta {ts[acc.argmax()]:.1f}")
    bad = 0
    for i, e in enumerate(EY):
        for o in OBST:
            if o[0] - 2.0 < e[0] < o[2] + 2.0 and o[1] - 2.0 < e[1] < o[3] + 2.0 and e[2] < o[4] + 1.5: bad += 1; print(f"  !! ta {ts[i]:.2f}: Auge {e.round(1)} in/nahe Hindernis {tuple(round(float(q), 1) for q in o)}"); break
        if e[2] < 1.0: bad += 1; print(f"  !! ta {ts[i]:.2f}: Auge unter 1 m")
    tp = sc.tree_p; dmin = 1e9
    for e in EY[::2]:
        d = np.linalg.norm(tp[:, :3] + np.stack([np.zeros(len(tp)), np.zeros(len(tp)), 0.66 * tp[:, 3]], 1) - e, axis=1) - 0.36 * tp[:, 3]; dmin = min(dmin, d.min())
    lp = sc.lamp_p; dl = 1e9
    for i, e in enumerate(EY):
        if e[2] < 8.0:
            d = np.hypot(lp[:, 0] - e[0], lp[:, 1] - e[1]).min(); dl = min(dl, d)
            if d < 1.5: bad += 1; print(f"  !! ta {ts[i]:.2f}: Laterne {d:.1f} m")
    print(f"kleinster Abstand zu einer Baumkrone {dmin:.1f} m, zu einer Laterne (unter 8 m Hoehe) {dl:.1f} m; Treffer: {bad}")

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "pfad": pruefe(Alltag())
    else: run(Alltag())
