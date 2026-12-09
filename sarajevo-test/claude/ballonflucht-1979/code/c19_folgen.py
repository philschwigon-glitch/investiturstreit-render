"""Die Folgen (26:09-28:08 der Aufnahme), Fassung 3 (Rueckmeldung 5): Verhaftung vor dem Haus (sie fuehren ihn ab, Gehzyklus),
Zellen; neue Regeln (Laden mit Gasflaschen und Stoffballen, gesperrter Flugplatz), die Grenze ohne Ende; ein Ermittler mit
Taschenlampe in der verlassenen Dachkammer; Zutraeger ueber die Grenze zu einem ANDEREN Haus im Westen (allgemeines Modell),
dort beobachtet; Schweiz; die acht in den Armen; die Toten als Lichter – die an "anderen Grenzen" liegen an den Aussengrenzen
der Ostblockstaaten (CSSR/Oesterreich, Ungarn/Oesterreich, Bulgarien/Griechenland-Tuerkei) und in der Ostsee; Zelle und
Zellenfenster (1 Fenster = 100 Menschen); 1989: Strasse voller Menschen, die Grenze oeffnet sich, Zeitstrahl 1961-1979-1989-1990,
ein Land, zurueck nach Poessneck; Schluss an der Lichtung.
Zahlen wie im Text: mind. 327 (innerdeutsche Grenze; Studie Forschungsverbund SED-Staat, FU Berlin 2017), mind. 140
(Berliner Mauer; ZZF Potsdam / Stiftung Berliner Mauer), ueber 200 (Ostsee, Grenzen anderer Ostblockstaaten), rund 200.000.
Alle Nahszenen sind allgemeine Modelle (keine echten Orte, keine Portraets); Lage der Lichter auf der Karte: Sinnbild.
Texte nur als Benennung; Uebergaenge als Ueberblendung (f_gemein.blende); gleitender Ursprung am Landeplatz (kein Flimmern).
Rueckmeldung 6: Lichter der Toten im Takt der Zahlen, Pause "opfer" (Stille), Mondlicht in den Zellen, flackernde Kerzen 1989, Familie im
Westhaus von vorn beleuchtet, Pause "abspann" (18 s ruhiges Schlussbild fuer Endkarten, Schwarzblende erst am Ende), Anfang blendet aus c18 ueber."""
import math, sys, os
import numpy as np
import moderngl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from prep import proj
import modelle as mo
import innen as I
import orte
import c04_grenze
import zeit as Z
import f_gemein as F
import schnitt as SN
from f_gemein import AM, RD, NAILA

A0, A1 = 1569.0, 1687.7
C_CELL, C_RULE, C_AIR, C_LOCK, C_SEW, C_INF, C_HOME, C_SWISS, C_EIGHT, C_NUM, C_PRIS, C_BLOCK = 1575.6, 1582.3, 1590.5, 1593.8, 1597.4, 1603.3, 1605.4, 1607.8, 1611.0, 1615.5, 1637.25, 1640.2
C_89, C_OPEN, C_ONE, C_PN, C_END = 1647.0, 1660.5, 1665.3, 1668.6, 1672.2
C_FIG, T_OLD = 1631.25, 1634.4                                                    # "the youngest victim is 6 months old" 1631,4-1634,27; "the oldest is 81" 1634,43-1636,73 (Mitschrift)
CUTS = (C_CELL, (C_RULE, 0.35), C_AIR, (C_LOCK, 0.35), (C_SEW, 0.35), (C_INF, 0.3), (C_HOME, 0.3), (C_SWISS, 0.3), (C_EIGHT, 0.4), (C_NUM, 0.4), (C_FIG, 0.5), (C_PRIS, 0.3), C_BLOCK, (C_89, 0.4), (C_OPEN, 0.4), (C_ONE, 0.4), (C_PN, 0.35), (C_END, 0.45))
WEST = (NAILA[0] - 900.0, NAILA[1] - 700.0)                                       # das Haus im Westen auf der Karte (Lage nur ungefaehr: bei Naila)
BLUE = (150, 195, 255); SWISS = tuple(float(v) for v in proj(8.2, 46.8))
# ---- Schnittplan (Rueckmeldung 6): Pause "opfer" (Stille nach der Karte mit den Toten) und "abspann" (ruhiges Schlussbild fuer die
# Endkarten). tc = durchlaufende Zeit (A0 + Szenenzeit, Pausen eingerechnet), X(ta) rechnet Aufnahmezeit in tc um.
P_OPF, D_OPF = SN.pause("opfer"); P_AB, D_AB = SN.pause("abspann")
X = lambda ta: A0 + SN.szenenzeit(A0, ta)
CUTS_C = tuple((X(c[0]), c[1]) if isinstance(c, tuple) else X(c) for c in CUTS)
XF = 0.7                                                                          # Ueberblendung aus dem letzten Bild von c18 (kein harter Schnitt)
# Die Lichter erscheinen im Takt der gesprochenen Zahlen (Sprechpausen der Aufnahme: "at least 327 people die" 1616,8-1619,85;
# "at least 140" 1621,66-1623,13; "and more than 200 others drown in the Baltic Sea" ab 1623,71; "or die at the borders of other ..." ab 1627,2)
T_327, T_140, T_200, T_OTH = (1617.3, 1619.7), (1621.8, 1623.1), (1624.3, 1626.9), (1627.7, 1630.2)

def vorbild(modul, klasse):
    """Letztes Bild der vorigen Szene (eigener Prozess: GL vertraegt nur eine Welt je Prozess) als RGB-Feld."""
    import subprocess, tempfile, importlib
    from PIL import Image
    m = importlib.import_module(modul); f = os.path.join(tempfile.mkdtemp(), modul + "-ende.png")
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), modul + ".py"), "still", f, "%.4f" % (getattr(m, klasse).DUR - 1 / 30.0)], check=True, stdout=subprocess.DEVNULL)
    return np.asarray(Image.open(f).convert("RGB"), np.float32)

def mondlicht(x0):
    """Kuehler Mondlichtstreifen durchs Gitterfenster einer Zelle (Fenster x0+0,95..1,55 an der Rueckwand, z 1,75..2,2): helle Streifen am
    Boden mit den Schatten der Staebe und blasse Lichtbahnen vom Fenster dorthin. Rueckgabe: (Boden, Bahnen) als Geo, Lichtort."""
    ba = Geo(); bo = Geo(); dx0, dx1, y0, y1 = 0.385, 0.48, 1.52, 1.07; col = (0.62, 0.74, 1.0)
    for a, b in ((0.95, 1.01), (1.055, 1.14), (1.185, 1.27), (1.315, 1.40), (1.445, 1.53)):
        bo.quads([[(x0 + a + dx0, y0, 0.012), (x0 + b + dx0, y0, 0.012), (x0 + b + dx1, y1, 0.012), (x0 + a + dx1, y1, 0.012)]], col, 1.0)
        ba.quads([[(x0 + a, 3.23, 2.2), (x0 + b, 3.23, 2.2), (x0 + b + dx1, y1, 0.03), (x0 + a + dx1, y1, 0.03)]], col, 1.0)
        ba.quads([[(x0 + a, 3.23, 1.75), (x0 + b, 3.23, 1.75), (x0 + b + dx0, y0, 0.03), (x0 + a + dx0, y0, 0.03)]], col, 1.0)
    bo.quads([[(x0 + 0.95, 3.262, 1.75), (x0 + 1.55, 3.262, 1.75), (x0 + 1.55, 3.262, 2.2), (x0 + 0.95, 3.262, 2.2)]], (0.50, 0.62, 0.95), 1.0)     # die Scheibe leuchtet kuehl (2 mm vor der alten Flaeche, hinter den Staeben)
    return bo, ba, (x0 + 1.25 + 0.43, 1.3, 0.5)

def haeuser(g, rng, xs, hmin=5.0, hmax=7.6, lit_p=0.3, y0=10.4):
    cols = [(0.56, 0.52, 0.44), (0.50, 0.50, 0.47), (0.60, 0.50, 0.40), (0.47, 0.50, 0.50), (0.60, 0.57, 0.46)]
    for x in xs:
        for sy in (-1, 1):
            lit = tuple((int(c), int(f)) for c in range(3) for f in range(2) if rng.uniform() < lit_p)
            I.put(g, I.house(rng.uniform(9.5, 12.5), 8.0, rng.uniform(hmin, hmax), tuple(np.array(cols[rng.integers(5)]) * rng.uniform(0.85, 1.05)), lit=lit), x + rng.uniform(-1, 1), sy * y0, 0, 0 if sy > 0 else math.pi)

def strasse(rng, xs, **kw):
    g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.10, 0.13, 0.13)); g.quads([[(-600, -3.4, 0.03), (600, -3.4, 0.03), (600, 3.4, 0.03), (-600, 3.4, 0.03)]], (0.21, 0.22, 0.24))
    for sy in (-1, 1): g.quads([[(-600, sy * 3.4, 0.05), (600, sy * 3.4, 0.05), (600, sy * 5.2, 0.05), (-600, sy * 5.2, 0.05)][::sy]], (0.30, 0.30, 0.31))
    haeuser(g, rng, xs, **kw); return g

def laterne(g, x, y):
    I.limb(g, (x, y, 0), (x, y, 5.2), 0.07, 0.05, (0.3, 0.31, 0.33), 6); g.sphere((x, y - 0.2 * np.sign(y), 5.3), 0.14, (1.0, 0.85, 0.55), 1.6, 8, 6)

class Folgen:
    name, out, DUR = "c19-folgen", "probe-folgen.mp4", SN.dauer(A0, A1)

    def __init__(self):
        self.co, self.um = co, um = F.welt(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(19)
        alt = c04_grenze.Renderer; c04_grenze.Renderer = lambda: R
        try: self.gr = c04_grenze.Grenze()
        finally: c04_grenze.Renderer = alt
        self.zl = zl = F.Ziel(R, w, co, line=False); self.Z = zl.Z; self.zh = zl.zh; self.nh = float(w.height(NAILA[0], NAILA[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32)); self.many = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((7000, 7), np.float32))
        man = lambda **kw: I.figur(1.78, coat=(0.17, 0.18, 0.22), legs=(0.13, 0.13, 0.16), hair=(0.20, 0.17, 0.14), **kw)
        # ---- Verhaftung: Strasse bei Nacht (kein bestimmter Ort)
        g = strasse(rng, [k * 13.5 for k in range(-9, 12)], lit_p=0.12); laterne(g, 7.0, 4.2); laterne(g, -30.0, 4.2); laterne(g, 44.0, 4.2)
        I.put(g, I.car((0.10, 0.11, 0.13), people=1), 10.2, 2.3, 0, 0.0); self.town = R.mesh(g)
        g = Geo(); I.put(g, I.figur(1.76, coat=(0.74, 0.74, 0.70), legs=(0.20, 0.20, 0.24), hair=(0.26, 0.20, 0.14), arms=((0.5, 0.4), (0.5, 0.4)), step=0.6, nod=0.35, turn=0.5), 4.6, 4.4, 0.05, 0.12); self.brother = R.mesh(g); self.brother_head = (4.6, 4.4, 2.0)
        g = Geo(); I.put(g, man(arms=((0.2, 0.3), (1.0, 0.9)), step=0.6), 4.9, 5.0, 0.05, 0.12); I.put(g, man(arms=((1.0, 0.9), (0.2, 0.3)), step=-0.5, turn=-0.5), 4.4, 3.75, 0.05, 0.12); self.agents = R.mesh(g)
        # ---- Zellen
        g = Geo(); wall = (0.40, 0.41, 0.42)
        for k in range(2):
            x0 = k * 2.7; I.put(g, I.room(2.5, 3.3, 2.6, wall=wall, floor=(0.27, 0.26, 0.25), open_=("s", "e") if k else ("s",), pattern=None), x0, 0)
            g.box((x0 + 0.08, 0.7, 0.0), (x0 + 0.85, 2.7, 0.42), (0.30, 0.31, 0.34)); g.box((x0 + 0.08, 0.7, 0.42), (x0 + 0.85, 2.7, 0.50), (0.46, 0.45, 0.40))
            g.box((x0 + 0.95, 3.27, 1.75), (x0 + 1.55, 3.29, 2.2), (0.10, 0.14, 0.24), 0.5)
            for b in np.arange(x0 + 1.02, x0 + 1.55, 0.13): g.box((b, 3.24, 1.75), (b + 0.025, 3.27, 2.2), (0.12, 0.12, 0.13))
        self.cells = R.mesh(g)                                                           # KEIN Fuellkasten zwischen den Zellen: die beiden 10-cm-Waende (2,5-2,6 und 2,6-2,7) fuellen die Luecke schon; der Kasten
                                                                                      # lag deckungsgleich auf ihren Flaechen -> die Mittelwand flimmerte (Rueckmeldung 7, 19:08 / 20:10)
        self.mond = []
        for x0 in (0.0, 2.7): bo, ba, lp = mondlicht(x0); self.mond.append((R.mesh(bo), R.mesh(ba), lp))
        g = Geo(); I.put(g, I.figur(1.66, coat=(0.44, 0.45, 0.50), legs=(0.3, 0.3, 0.33), hair=(0.30, 0.22, 0.14), skirt=1, sit=True, seat=0.50, arms=((0.9, 1.2), (0.9, 1.2)), lean=0.5, nod=0.6), 0.62, 1.7, 0, 0.0)
        I.put(g, I.figur(1.78, coat=(0.44, 0.45, 0.50), legs=(0.3, 0.3, 0.33), hair=(0.18, 0.15, 0.12), sit=True, seat=0.50, arms=((1.0, 0.5), (1.0, 0.5)), lean=0.6, nod=0.5), 3.32, 1.5, 0, 0.0); self.inmates = R.mesh(g)
        # ---- Laden: Gasflaschen, Stoffballen, Verkaeuferin mit Buch, Kunde, ein Mann an der Tuer
        g = I.room(6.4, 4.6, 2.7, wall=(0.60, 0.58, 0.48), pattern=None, door=("w", 1.2)); g.box((1.2, 2.5, 0), (5.4, 3.1, 0.95), I.WOOD); g.box((1.15, 2.45, 0.95), (5.45, 3.15, 1.0), I.WOOD_L)
        for z in (0.5, 1.15, 1.8): g.box((0.4, 4.3, z), (6.0, 4.58, z + 0.04), I.WOOD_D)
        self.shop = R.mesh(g); g = Geo()
        for k in range(5): I.put(g, I.gas_bottle(1.0), 0.55 + k * 0.38, 3.75 + 0.18 * (k % 2), 0)
        self.bottles = R.mesh(g); g = Geo(); fc = [(0.70, 0.22, 0.18), (0.20, 0.36, 0.62), (0.86, 0.62, 0.18), (0.80, 0.78, 0.70), (0.22, 0.48, 0.34), (0.55, 0.24, 0.42)]
        for j, z in enumerate((1.19, 1.84)):
            for k in range(9): I.limb(g, (2.6 + k * 0.36, 4.50, z + 0.13), (2.6 + k * 0.36, 4.50 - 0.001, z + 0.13), 0.0, 0.0, fc[0]) if False else I.add(g, Geo().revolve([(0.0, 0.0), (0.13, 0.0), (0.13, 0.30), (0.0, 0.30)], 10, tuple(np.array(fc[(k + j * 2) % 6]) * rng.uniform(0.9, 1.1))), I.tr(2.75 + k * 0.34, 4.44, z + 0.13) @ I.ry(math.pi / 2) @ I.tr(0, 0, -0.15))
        I.put(g, I.cloth(1.5, 0.8, fc[1], 0.02, 3), 3.4, 2.8, 1.0); self.rolls = R.mesh(g)
        g = Geo(); I.put(g, I.book(open_=True), 2.0, 2.8, 1.0, 0.2); self.ledger = R.mesh(g)
        g = Geo(); I.put(g, I.figur(1.66, coat=(0.80, 0.80, 0.84), legs=(0.2, 0.2, 0.22), hair=(0.36, 0.26, 0.14), skirt=1, arms=((1.1, 0.7), (0.3, 0.3)), nod=0.4, lean=0.15), 2.05, 3.5, 0, -math.pi / 2)
        I.put(g, I.figur(1.74, coat=(0.40, 0.33, 0.24), legs=(0.2, 0.2, 0.22), hair=(0.3, 0.24, 0.16), arms=((1.2, 0.5), (0.2, 0.3)), turn=-0.2), 3.3, 1.9, 0, math.pi / 2); self.people = R.mesh(g)
        g = Geo(); I.put(g, man(arms=((0.3, 1.2), (0.3, 1.2)), turn=0.35), 0.75, 1.3, 0, 0.35); self.watcher = R.mesh(g)
        # ---- Flugplatz
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.16, 0.13)); g.quads([[(-900, 14, 0.02), (900, 14, 0.02), (900, 34, 0.02), (-900, 34, 0.02)]], (0.15, 0.20, 0.15))
        g.box((14, 40, 0), (34, 54, 5.5), (0.42, 0.44, 0.46)); g.box((15, 39.9, 0), (33, 40, 4.6), (0.20, 0.21, 0.24)); wh = (0.82, 0.82, 0.78)
        I.limb(g, (-3.4, 9, 1.0), (3.2, 9, 1.35), 0.22, 0.52, wh, 10); I.limb(g, (3.2, 9, 1.35), (4.3, 9, 1.3), 0.52, 0.2, wh, 10); g.box((1.4, 3.6, 1.82), (2.9, 14.4, 1.94), wh); g.box((-3.5, 7.4, 1.0), (-2.7, 10.6, 1.08), wh); g.box((-3.5, 8.95, 1.0), (-2.6, 9.05, 2.2), wh)
        for sy in (-1, 1): I.add(g, I.wheel(0.25, 0.12), I.tr(2.0, 9 + sy * 1.1, 0.25)); I.limb(g, (2.0, 9 + sy * 1.1, 0.25), (2.2, 9 + sy * 0.4, 1.0), 0.03, 0.03, (0.3, 0.3, 0.3), 5)
        for x in np.arange(-300, 301, 4.0): g.box((x - 0.05, -0.05, 0), (x + 0.05, 0.05, 1.5), (0.5, 0.52, 0.55))
        g.box((-1.2, -0.12, 1.1), (1.2, -0.08, 2.0), (0.86, 0.84, 0.78), 0.3); self.air = R.mesh(g)
        self.air_x = R.lines([np.array([[-1.0, -0.14, 1.2], [1.0, -0.14, 1.9]], np.float32), np.array([[-1.0, -0.14, 1.9], [1.0, -0.14, 1.2]], np.float32)])
        self.air_f = R.lines([np.array([[-300, 0, z], [300, 0, z]], np.float32) for z in (0.5, 1.0, 1.45)]); g = Geo(); I.put(g, man(arms=((1.3, 0.3), (0.2, 0.3)), step=0.3), 2.2, -0.8, 0, math.pi / 2 + 0.5); self.air_man = R.mesh(g)
        # ---- Dachkammer (dieselbe Kulisse wie beim Naehen), Ermittler mit Mantel, Hut und Taschenlampe
        g, self.an2 = orte.dachkammer(); self.attic = R.mesh(g)
        self.kegel = R.mesh(Geo().revolve([(0.03, 0.0), (0.42, 1.6)], 20, (1.0, 0.95, 0.80), 1.0))
        # ---- ein ANDERES Haus im Westen (allgemeines Modell, kein echter Ort): Bungalow, Terrasse, Garage, Wagen; gegenueber ein Beobachter
        rw = np.random.default_rng(7); g = Geo(); g.quads([[(-300, -300, 0), (300, -300, 0), (300, 300, 0), (-300, 300, 0)]], (0.12, 0.19, 0.14))
        g.quads([[(-300, -12.5, 0.03), (300, -12.5, 0.03), (300, -6.5, 0.03), (-300, -6.5, 0.03)]], (0.20, 0.21, 0.23)); g.box((-300, -6.5, 0), (300, -5.0, 0.12), (0.34, 0.34, 0.35))
        wh = (0.86, 0.85, 0.80); dk = (0.17, 0.17, 0.19)
        g.box((-7.0, 0.0, 0), (6.0, 8.0, 3.0), wh); g.box((-7.6, -0.9, 3.0), (6.6, 8.6, 3.28), dk); g.box((-5.0, 1.6, 3.28), (4.0, 6.4, 3.9), wh); g.box((-5.5, 1.1, 3.9), (4.5, 6.9, 4.12), dk)   # Flachdach mit Aufsatz
        g.box((6.0, 1.0, 0), (10.2, 7.4, 2.5), (0.74, 0.73, 0.70)); g.box((5.9, 0.7, 2.5), (10.5, 7.7, 2.7), dk); g.box((6.5, 0.90, 0.02), (9.7, 1.0, 2.15), (0.42, 0.30, 0.20))                      # Garage, Holztor
        g.box((-5.6, -0.07, 0.55), (-1.4, 0.0, 2.45), (1.0, 0.80, 0.48), 0.42); g.box((-0.5, -0.07, 0.05), (1.3, 0.0, 2.3), (1.0, 0.84, 0.55), 0.36); g.box((2.6, -0.07, 1.0), (4.6, 0.0, 2.3), (0.07, 0.09, 0.14))   # Panoramafenster, Terrassentuer, Fenster
        for x_ in (-3.5,): g.box((x_ - 0.04, -0.10, 0.55), (x_ + 0.04, -0.07, 2.45), wh)
        g.box((-6.4, -3.6, 0.0), (2.0, 0.0, 0.14), (0.52, 0.50, 0.46)); g.box((-4.2, 3.0, 3.28), (-3.5, 3.7, 4.9), (0.40, 0.28, 0.24))                                                               # Terrasse, Kamin
        I.put(g, I.table(1.5, 0.9, 0.72, (0.80, 0.80, 0.76)), -2.6, -1.9, 0.14)
        for bx_ in np.arange(-13.0, 13.1, 1.3):
            if 5.6 < bx_ < 10.4: continue
            I.put(g, F.bush(rw, 0.8, (0.08, 0.20, 0.12)), bx_, -4.6)
        g.quads([[(6.4, -5.0, 0.04), (9.8, -5.0, 0.04), (9.8, 1.0, 0.04), (6.4, 1.0, 0.04)]], (0.36, 0.36, 0.37)); I.put(g, I.car((0.82, 0.38, 0.14), people=0), 8.1, -2.4, 0.04, math.pi / 2)
        laterne(g, -9.0, -5.6); I.put(g, I.car((0.10, 0.11, 0.13), people=0), -1.5, -11.2, 0.03, 0.0)
        for x_, y_, s_ in ((-11.0, 6.0, 9.0), (12.5, 9.0, 11.0), (-14.0, -1.0, 7.0), (14.0, 2.0, 8.0), (2.0, 14.0, 12.0), (-6.0, 15.0, 10.0)):
            I.add(g, F.tree_geo(), I.tr(x_, y_, 0) @ I.sc(s_, s_, s_))
        self.west = R.mesh(g); g = Geo(); sz = 0.14
        for key, x_, y_, a_, kw in (("peter", -3.45, -1.9, 0.0, {}), ("guenter", -1.75, -1.9, math.pi, {}), ("doris", -2.6, -1.05, -math.pi / 2, {}), ("petra", -2.6, -2.75, math.pi / 2, {})):
            I.put(g, I.chair((0.80, 0.80, 0.76)), x_, y_, sz, a_); I.put(g, I.cast(key, sit=True, lean=-0.06, nod=0.1, reach=((0.40, 0.13, 0.80), (0.24, -0.11, 0.66)), **kw), x_ + 0.05 * math.cos(a_), y_ + 0.05 * math.sin(a_), sz, a_)
        I.put(g, I.cast("frank", arms=((0.2, 0.3), (0.5, 0.6)), turn=0.4), -5.3, -1.2, sz, -0.4); I.put(g, I.cast("andreas", step=0.6, arms=((0.8, 0.5), (0.2, 0.4))), 0.6, -2.6, sz, 2.6)
        I.put(g, I.cast("sohn", step=-0.5, arms=((0.9, 0.6), (0.3, 0.3))), -0.4, -3.0, sz, 0.2); I.put(g, I.cast("baby", sit=True, seat=0.0, legs_fwd=0.28), -4.6, -2.9, sz, 0.6); g.sphere((0.15, -2.85, sz + 0.13), 0.13, (0.85, 0.30, 0.22), 0.0, 14, 9)
        self.west_fam = R.mesh(g)
        g = Geo(); f = man(reach=((0.30, 0.16, 1.05), None), turn=-0.2, lean=0.06); self.hut(f); I.put(g, f, -3.1, -10.2, 0.03, math.pi / 2 - 0.25); self.spy = R.mesh(g)
        # ---- die acht in den Armen (wie am Ende von c18)
        g, _ = F.acht(1.0); self.eight = R.mesh(g)
        # ---- die Toten: Lichter auf der Karte (Lage sinnbildlich, Anzahl wie im Text)
        Lb = [np.asarray(l)[:, :2] for l in w.inner_border(0.0)]; seg = np.concatenate([np.concatenate([l[:-1], l[1:]], 1) for l in Lb]); ln = np.hypot(seg[:, 2] - seg[:, 0], seg[:, 3] - seg[:, 1])
        pick = rng.choice(len(seg), 327, p=ln / ln.sum()); u = rng.uniform(0, 1, (327, 1)); self.d1 = seg[pick, :2] * (1 - u) + seg[pick, 2:] * u + rng.normal(0, 5000, (327, 2))
        self.d1 = self.d1[np.argsort(-self.d1[:, 1])]; bx, by = proj(13.30, 52.50); a = rng.uniform(0, 6.28, 140); r = rng.uniform(12000, 24000, 140); self.d2 = np.stack([bx + r * np.cos(a), by + r * np.sin(a)], 1)
        lo = rng.uniform(10.9, 13.9, 130); la = np.where(lo < 12.4, rng.uniform(54.42, 54.95, 130), rng.uniform(54.72, 55.05, 130)); x, y = proj(lo, la); self.d3 = np.stack([x, y], 1)
        self.ber = (float(bx), float(by)); self.sea = (float(np.mean(x)), float(np.mean(y)))
        # Aussengrenzen der Ostblockstaaten (historical-basemaps 1960, grob): gemeinsame Grenzabschnitte je Laenderpaar
        import json, mapbox_earcut as earcut
        from scipy.spatial import cKDTree
        LD = {n: polys for n, polys in json.load(open(os.path.join(ROOT, "data", "laender-1960.json")))}; ring = {}; self.bloc = {}; lines = []
        def dicht(P, step=4000.0):
            d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P, axis=0).T))]); t = np.arange(0, d[-1], step); return np.stack([np.interp(t, d, P[:, 0]), np.interp(t, d, P[:, 1])], 1)
        for n in ("Czechoslovakia", "Hungary", "Bulgaria", "Poland", "Romania", "Austria", "Greece", "Turkey", "Yugoslavia"):
            gg = Geo(); rr = []
            for poly in LD.get(n, []):
                vs = [np.stack(proj([q[0] for q in r_[:-1]], [q[1] for q in r_[:-1]]), 1) for r_ in poly]; v = np.concatenate(vs).astype(np.float64); tri = earcut.triangulate_float64(v, np.cumsum([len(v_) for v_ in vs]).astype(np.uint32))
                if len(tri) >= 3: Pp = np.concatenate([v[tri], np.zeros((len(tri), 1))], 1).reshape(-1, 3, 3); gg.tris(Pp, (1.0, 1.0, 1.0), 0.0, np.broadcast_to(np.array([0, 0, 1.0], np.float32), Pp.shape))
                rr.append(dicht(np.concatenate([vs[0], vs[0][:1]]))); lines.append(np.concatenate([rr[-1], np.zeros((len(rr[-1]), 1))], 1).astype(np.float32))
            ring[n] = np.concatenate(rr) if rr else np.zeros((0, 2)); self.bloc[n] = R.mesh(gg) if gg.p else None
        self.lands = R.lines(lines); self.d4 = []; self.d4_mid = {}
        for (a_, b_), n_ in ((("Czechoslovakia", "Austria"), 26), (("Hungary", "Austria"), 18), (("Bulgaria", "Greece"), 16), (("Bulgaria", "Turkey"), 10)):
            A_ = ring[a_]; near = A_[cKDTree(ring[b_]).query(A_)[0] < 9000.0] if len(A_) and len(ring[b_]) else np.zeros((0, 2))
            if len(near):
                pk = near[rng.integers(0, len(near), n_)] + rng.normal(0, 7000, (n_, 2)); self.d4.append(pk[np.argsort(pk[:, 0])]); self.d4_mid[(a_, b_)] = near.mean(0)
        self.d4 = np.concatenate(self.d4) if self.d4 else np.zeros((0, 2)); self.n4 = len(self.d4); self.n3 = 200 - self.n4; self.d3 = self.d3[:self.n3]
        self.lname = {n: tuple(float(v) for v in proj(*ll)) for n, ll in (("CZECHOSLOVAKIA", (17.6, 49.35)), ("HUNGARY", (19.6, 47.1)), ("BULGARIA", (25.3, 42.75)), ("POLAND", (19.5, 52.2)), ("ROMANIA", (25.0, 45.9)), ("AUSTRIA", (14.3, 47.45)), ("GREECE", (22.3, 39.9)), ("TURKEY", (29.5, 40.3)), ("YUGOSLAVIA", (19.0, 44.2)))}
        # Fluchtwege (Rueckmeldung 7, 19:58): duenne Linien von der DDR DURCH die CSSR, Ungarn und Bulgarien zu DEREN Grenze nach Westen/Sueden –
        # dort starben die Menschen (nicht an der Grenze DDR-Polen). Verlauf schematisch ueber Prag, Bratislava, Budapest, Sofia.
        def weg(*ll, ziel=None):
            P = [np.array(proj(lo, la), float) for lo, la in ll] + ([np.asarray(ziel, float)] if ziel is not None else []); P = np.array(P)
            for _ in range(3): Q = 0.75 * P[:-1] + 0.25 * P[1:]; R_ = 0.25 * P[:-1] + 0.75 * P[1:]; P = np.concatenate([P[:1], np.stack([Q, R_], 1).reshape(-1, 2), P[-1:]])
            return np.concatenate([P, np.zeros((len(P), 1))], 1).astype(np.float32)
        dd, prag, brat, buda, sofia = (13.6, 51.3), (14.42, 50.08), (17.11, 48.15), (19.05, 47.50), (23.32, 42.70); mid = self.d4_mid
        self.wege = []
        for key, pts, zeit in ((("Czechoslovakia", "Austria"), (dd, prag), (1627.3, 1628.3)), (("Hungary", "Austria"), (dd, prag, brat), (1627.3, 1629.0)),
                               (("Bulgaria", "Greece"), (dd, prag, brat, buda, (21.2, 45.75), (22.9, 44.0), sofia), (1627.3, 1630.0)), (("Bulgaria", "Turkey"), (dd, prag, brat, buda, (21.2, 45.75), (22.9, 44.0), sofia, (24.75, 42.15)), (1627.3, 1630.3))):
            if key in mid: self.wege.append((R.lines([weg(*pts, ziel=mid[key])]), zeit))
        # ---- "the youngest victim is 6 months old, the oldest is 81": zwei stille Figuren im Dunkel (allgemeine Modelle, keine Abbilder)
        g = Geo(); g.quads([[(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)]], (0.035, 0.04, 0.055)); self.fig_boden = R.mesh(g)
        g = Geo(); mx_, my_, ma = -1.05, 0.0, -math.pi / 2 + 0.22                      # Mutter mit dem Saeugling auf dem Arm, Blick gesenkt
        I.put(g, I.figur(1.66, coat=(0.50, 0.44, 0.40), legs=(0.20, 0.20, 0.24), hair=(0.30, 0.22, 0.14), skirt=1, style="dutt", reach=((0.30, 0.13, 1.13), (0.31, -0.10, 1.02)), lean=0.05, nod=0.55, turn=0.12), mx_, my_, 0, ma)
        I.put(g, I.cast("baby", h=0.66, sit=True, seat=0.0, legs_fwd=0.18, lean=0.22, nod=0.25, arms=((0.75, 1.1), (0.75, 1.1))), mx_ + 0.245 * math.cos(ma), my_ + 0.245 * math.sin(ma), 1.02, ma + math.pi)
        self.fig_jung = R.mesh(g); self.fig_jung_p = (mx_ + 0.2 * math.cos(ma), my_ + 0.2 * math.sin(ma), 1.30)
        g = Geo(); ox_, oy_, oa = 1.05, 0.15, -math.pi / 2 - 0.25                      # alter Mensch am Stock, leicht gebeugt
        f = I.figur(1.68, coat=(0.30, 0.31, 0.33), legs=(0.17, 0.17, 0.19), hair=(0.80, 0.80, 0.80), style="kurz", reach=(None, (0.27, -0.23, 0.90)), arms=((0.12, 0.25), (0.3, 0.3)), lean=0.24, nod=0.18, step=0.18)
        hx, hy, hz = f.hands[1]; I.limb(f, (hx + 0.015, hy, hz + 0.05), (hx + 0.10, hy - 0.02, 0.0), 0.014, 0.011, (0.36, 0.25, 0.15), 8); f.sphere((hx + 0.012, hy, hz + 0.055), 0.026, (0.36, 0.25, 0.15), 0.0, 8, 6)
        I.put(g, f, ox_, oy_, 0, oa); self.fig_alt = R.mesh(g); self.fig_alt_p = (ox_, oy_, 1.62)
        rf = np.random.default_rng(81); a = rf.uniform(0, 6.283, 420); r = 4.5 + 70.0 * rf.uniform(0, 1, 420) ** 1.5; self.fig_l = np.stack([r * np.cos(a), r * np.sin(a) + 8.0], 1); self.fig_l = self.fig_l[self.fig_l[:, 1] > 1.6]; self.fig_ph = rf.uniform(0, 6.28, 420)   # nur HINTER den beiden: der Vordergrund bleibt ruhig
        # ---- Zellenfenster: 2000 Fenster = rund 200.000 Menschen
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.09, 0.10, 0.11)); P = []
        for b in range(4):
            y0 = b * 46.0; g.box((-112, y0, 0), (112, y0 + 12, 17.5), (0.30, 0.30, 0.31)); g.box((-113, y0 - 0.5, 17.5), (113, y0 + 12.5, 18.2), (0.20, 0.20, 0.21))
            for fl in range(5):
                for c in range(100): P.append((-110 + c * 2.2 + 1.1, y0 - 0.12, 2.6 + fl * 3.1))
        g.box((-130, -40, 0), (-129.6, 190, 5.0), (0.26, 0.26, 0.27)); g.box((129.6, -40, 0), (130, 190, 5.0), (0.26, 0.26, 0.27)); g.box((-130, -40.4, 0), (130, -40, 5.0), (0.26, 0.26, 0.27))
        self.block = R.mesh(g); self.wp = np.array(P, np.float32); self.wo = rng.permutation(2000)
        self.win = R.mesh(Geo().box((-1, -0.1, -1), (1, 0.1, 1), (1, 1, 1), 1.0), np.zeros((2000, 7), np.float32))
        # ---- 1989: Strasse voller Menschen (allgemeine Stadt), Grenzuebergang
        g = strasse(rng, [k * 13.5 for k in range(-14, 30)], hmin=11.0, hmax=15.0, lit_p=0.45, y0=13.0)
        for x in range(-150, 380, 36): laterne(g, float(x), 6.0); laterne(g, float(x) + 18, -6.0)
        self.city = R.mesh(g); n = 6000; self.cx = rng.uniform(-170, 380, n); self.cy = rng.uniform(-6.6, 6.6, n); self.cs = rng.uniform(1.5, 1.85, n); self.cp = rng.uniform(0, 6.28, n)
        self.ct = rng.uniform(0.26, 0.58, (n, 1)) * np.array([[1.0, 1.0, 1.15]]) * rng.uniform(0.8, 1.2, (n, 3)); self.order = np.argsort(self.cx + rng.normal(0, 60, n))[::-1]
        self.crowd = R.mesh(F.crowd_geo(), np.zeros((n, 7), np.float32))
        g = Geo(); g.quads([[(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)]], (0.11, 0.15, 0.13)); g.quads([[(-2500, -4.5, 0.03), (2500, -4.5, 0.03), (2500, 4.5, 0.03), (-2500, 4.5, 0.03)]], (0.21, 0.22, 0.24))
        g.quads([[(2, -3000, 0.02), (60, -3000, 0.02), (60, 3000, 0.02), (2, 3000, 0.02)]], (0.20, 0.21, 0.18)); cw = (0.62, 0.62, 0.60)
        for sy in (-1, 1): g.box((-0.12, min(sy * 5.5, sy * 3000), 0), (0.12, max(sy * 5.5, sy * 3000), 3.4), cw); I.limb(g, (0, sy * 5.5, 3.5), (0, sy * 3000, 3.5), 0.2, 0.2, (0.5, 0.5, 0.5), 8); g.box((-0.3, sy * 5.5 - 0.3, 0), (0.3, sy * 5.5 + 0.3, 3.8), (0.4, 0.4, 0.42))
        for y in np.arange(-2400, 2401, 300.0): c04_grenze.tower(g, 26.0, y + 40.0)
        for y in np.arange(-1200, 1201, 40.0):
            if abs(y) > 10: I.limb(g, (40, y, 0), (40, y, 7), 0.08, 0.06, (0.3, 0.3, 0.32), 5); g.sphere((40, y, 7.1), 0.25, (1.0, 0.9, 0.7), 2.0, 6, 4)
        g.box((6, 6, 0), (14, 11, 3.2), (0.52, 0.52, 0.50)); g.box((7, 5.95, 1.2), (13, 6.0, 2.4), (1.0, 0.85, 0.55), 1.2); self.gate = R.mesh(g)
        g = Geo(); g.box((-0.08, 0.0, -0.08), (0.08, 9.6, 0.08), (0.9, 0.9, 0.88))
        for k in range(0, 9, 2): g.box((-0.085, k * 1.0 + 0.2, -0.085), (0.085, k * 1.0 + 1.2, 0.085), (0.85, 0.15, 0.12), 0.4)
        self.boom = R.mesh(g); n = 2600; self.gx = rng.uniform(3.5, 150, n) ** 1.0; self.gy = rng.uniform(-4.2, 4.2, n) * (1 + self.gx / 60.0).clip(1, 2.2); self.gv = rng.uniform(1.6, 3.6, n); self.gs = rng.uniform(1.5, 1.85, n)
        self.gt = rng.uniform(0.2, 0.5, (n, 1)) * rng.uniform(0.8, 1.2, (n, 3)); self.crowd2 = R.mesh(F.crowd_geo(), np.zeros((n, 7), np.float32))
        # ---- Schluss
        ad, ki = F.gruppe_plattform(); self.adults, self.kids8 = R.mesh(ad), R.mesh(ki); self.rails, self.ropes = R.lines(mo.rails()), R.lines(mo.ropes())
        self.swiss = R.lines([np.stack([np.linspace(NAILA[0], SWISS[0], 60), np.linspace(NAILA[1], SWISS[1], 60), np.zeros(60)], 1)])
        # Schlussbild: feste Sichtschneisen statt R.hide (Rueckmeldung 7: "Baeume mal da, mal weg") – die Kamera des Schlusses und des Abspanns
        # einmal abtasten; Baeume, die irgendwann vor dem Ballon stuenden, fehlen von Anfang an, alle anderen bleiben stehen.
        def ballonblick(tc, dz=2.0):                                                  # Sichtlinie Auge -> BALLON (im Abspann zielt die Kamera neben den Ballon); dz: Korb (2 m) oder Huelle (14 m)
            ta_, ps_, _ = SN.zeit(A0, tc - A0, A1); return (self.cam(tc).eye, (0.0, 0.0, co.h0 + self.up(min(ta_ + ps_, P_AB + D_AB)) + dz))
        ts_ = np.arange(X(C_END) + 0.01, X(P_AB) + D_AB - 0.05, 0.1)
        co.lichten([ballonblick(float(t)) for t in ts_] + [ballonblick(float(t), 14.0) for t in ts_[::3]], 14.0)

    @staticmethod
    def hut(f, col=(0.13, 0.13, 0.15)):
        """Hut auf den Kopf einer Figur setzen (Krempe und Krone, 1 cm in die Haarkappe versenkt)."""
        hx, hy, hz = f.head; r = f.hr; f.revolve([(1e-4, r * 0.62), (r * 1.75, r * 0.60), (r * 1.78, r * 0.68), (r * 1.08, r * 0.72), (r * 1.02, r * 1.45), (r * 0.80, r * 1.62), (1e-4, r * 1.64)], 24, col, center=(hx, hy, hz)); return f

    def ermittler(self, ta):
        """Der Ermittler in der Dachkammer: kommt herein (Gehzyklus), bleibt vor dem Naehtisch stehen, leuchtet ihn ab.
        Rueckgabe: Geo (Weltlage), Lampenort, Strahlrichtung."""
        t = ta - C_SEW; weg = 0.75 * (min(t, 2.9) - 0.40 * ramp(t, 2.0, 2.9) ** 2); x = 5.35 - weg; y = 1.22; ang = math.pi - 0.10
        steht = ramp(t, 2.6, 3.3); mx, my, mz = self.an2["maschine"]; sw = math.sin((t - 3.0) * 1.5) if t > 3.0 else 0.0
        ziel = np.array([mx - 0.25 + 0.75 * sw * steht, my - 0.05, mz + 0.05]) * steht + np.array([x - 2.2, y + 0.3, 0.3]) * (1 - steht)
        kw = dict(h=1.80, coat=(0.25, 0.26, 0.31), legs=(0.14, 0.14, 0.17), hair=(0.20, 0.17, 0.14), skirt=1, long_hair=0, style="kurz", reach=(None, (0.36, -0.17, 1.12 + 0.10 * steht)), turn=0.25 * steht * sw, nod=0.25 * steht)
        f = I.gang(None, weg, "walk", **kw) if t < 2.9 else I.figur(lean=0.10 * ramp(t, 2.9, 3.4), step=0.15, **kw)
        self.hut(f); M = I.place(x, y, 0.0, ang); hand = (M @ np.append(f.hands[1], 1.0))[:3]; dv = ziel - hand; dv /= np.linalg.norm(dv)
        ex = np.cross(dv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dv, ex); Ml = np.eye(4); Ml[:3, 0], Ml[:3, 1], Ml[:3, 2], Ml[:3, 3] = ex, ey, dv, hand - dv * 0.06
        lampe = Geo().revolve([(0.022, 0.0), (0.022, 0.13), (0.034, 0.15), (0.034, 0.19)], 12, (0.55, 0.56, 0.60)); lampe.sphere((0, 0, 0.185), 0.027, (1.0, 0.95, 0.8), 3.0, 10, 6)
        g = Geo(); I.add(g, f, M); I.add(g, lampe, Ml); return g, hand + dv * 0.19, dv, ziel

    def cam(self, ta):
        zx, zy = self.Z; zh = self.zh; h0 = self.co.h0; a2 = self.an2; PN = orte.PN
        K = [(A0, (6, 3.5, 2.5, 30, 84, 6)), (1572.6, (4.6, 4.2, 1.4, 12, 62, 6)), (C_CELL, (4.6, 4.3, 1.4, 10, 48, 6)),
             (C_CELL, (2.6, 1.6, 1.2, 9.5, 12, 20)), (C_RULE, (2.6, 1.6, 1.2, 8.0, -8, 16)),
             (C_RULE, (3.2, 2.6, 1.2, 10.5, -30, 20)), (1585.2, (2.0, 3.3, 1.05, 6.6, -22, 16)), (1587.0, (2.0, 3.3, 1.05, 6.4, -21, 16)), (1588.9, (3.25, 3.1, 1.15, 7.7, -19, 15)), (C_AIR, (3.3, 3.1, 1.15, 7.9, -18, 15)),   # EINE Einstellung: von den Gasflaschen am Regal entlang zum Stoff (frueher Schnitt mit Seitenwechsel)
             (C_AIR, (2, 5, 1.6, 24, 24, 9)), (C_LOCK, (1.5, 4.5, 1.5, 19, 10, 8)),
             (C_LOCK, (150, -200, 4, 330, 6, 13)), (C_SEW, (150, 60, 4, 300, 2, 15)),
             (C_SEW, (a2["mitte"][0] + 0.5, a2["mitte"][1], 1.0, 8.0, -24, 20)), (C_INF, (a2["maschine"][0] + 0.5, a2["maschine"][1] - 0.3, 0.95, 5.6, -40, 16)),
             (C_INF, (zx * 0.9, zy * 0.62, 600, 74000, 0, 52)), (C_HOME, (WEST[0], WEST[1] + 3000, 600, 46000, 0, 50)),
             (C_HOME, (-1.6, -3.4, 1.5, 15.5, 9, 7)), (C_SWISS, (-1.8, -3.2, 1.5, 13.5, 4, 6)),
             (C_SWISS, (-150000, -260000, 0, 900000, 0, 86)), (C_EIGHT, (-170000, -290000, 0, 840000, 0, 86)),
             (C_EIGHT, (zx + 7.2, zy - 4.4, zh + 1.1, 5.6, -74, 7)), (C_NUM, (zx + 7.0, zy - 4.3, zh + 1.3, 9.0, -92, 11)),
             (C_NUM, (-40000, 130000, 0, 880000, 0, 84)), (1623.4, (10000, 190000, 0, 1050000, 0, 85)), (1626.4, (10000, 190000, 0, 1060000, 0, 85)), (1629.6, (430000, -190000, 0, 2550000, 0, 86)), (C_FIG, (438000, -198000, 0, 2600000, 0, 86)),
             (C_FIG, (0.0, 0.0, 1.02, 5.9, 6, 8)), (C_PRIS, (0.0, 0.0, 1.02, 5.2, 1, 7)),
             (C_PRIS, (0.7, 1.6, 1.1, 6.4, 10, 14)), (C_BLOCK, (0.7, 1.6, 1.1, 5.4, -4, 12)),
             (C_BLOCK, (-40, 6, 9, 60, 24, 6)), (C_89, (0, 70, 9, 330, 12, 22)),
             (C_89, (-40, 0, 6, 60, 82, 12)), (1655.0, (40, 0, 7, 120, 86, 17)), (C_OPEN, (110, 0, 8, 190, 90, 22)),
             (C_OPEN, (6, 0, 3.5, 58, 78, 12)), (C_ONE, (2, 0, 3.0, 44, 96, 10)),
             (C_ONE, (-60000, 100000, 0, 1000000, 0, 86)), (C_PN, (-40000, 60000, 0, 900000, 0, 86)),
             (C_PN, (PN[0], PN[1], 300, 120000, 0, 60)), (C_END, (PN[0], PN[1], 300, 13000, 0, 46)),
             (C_END, (0, 0, h0 + 13, 62, 30, 6)), (1680.0, (0, 0, h0 + 14, 70, 58, 8)), (P_AB, (0, 0, h0 + 26, 96, 84, 6))]
        XA = X(P_AB)
        if ta > XA:                                                                   # Abspann (ta ist hier tc): ruhig weiter – der Ballon rueckt ins linke Drittel, rechts und in der Mitte bleibt Nachthimmel frei
            ps = min(ta - XA, D_AB); u = ease(ps / 9.0); dist = mix(96.0, 150.0, u); az = 84.0 + 0.9 * ps; a = math.radians(az); sx = 0.335 * dist * u
            return Cam((math.cos(a) * sx, -math.sin(a) * sx, h0 + 26.0 + 0.6 * (self.up(P_AB + ps) - self.up(P_AB)) + 8.0 * u), dist, az, mix(6.0, 2.0, u))
        return campath([(X(t) - A0, v) for t, v in K], ta - A0)                       # Schluessel in Aufnahmezeit -> durchlaufende Zeit; Aufruf mit tc

    def up(self, tc):
        """Hoehe des Ballons im Schlussbild; im Abspann steigt er ruhig weiter (4,7 m/s beim Uebergang, dann 1,5 m/s)."""
        f = lambda t: 30.0 * ramp(t, 1679.0, 1691.7) ** 1.6
        if tc <= P_AB: return f(tc)
        t = tc - P_AB; v0 = (f(P_AB) - f(P_AB - 0.05)) / 0.05; return f(P_AB) + 1.5 * t + (v0 - 1.5) * 3.0 * (1 - math.exp(-t / 3.0))

    def karte(self, cam, ta, east=(0.26, 0.11, 0.10), west=(0.07, 0.14, 0.25), border=1.0, bloc=0.0):
        """Flache Karte ohne Lichter: Blau/Rot, Umriss, EINE Grenzlinie. bloc > 0: Ostblockstaaten getoent, Laendergrenzen duenn."""
        R, um = self.R, self.um
        R.begin(cam, sky=0.0); R.ctx.disable(moderngl.DEPTH_TEST)
        for k, c in (("rest", (0.035, 0.045, 0.07)), ("west", west), ("ost", east), ("berlin", (0.16, 0.16, 0.19))): R.draw(um.c[k], lit=0, tint=(*c, 1), depth_write=False)
        if bloc > 0:
            for n, m in self.bloc.items():
                if m is not None and n in ("Czechoslovakia", "Hungary", "Bulgaria", "Poland", "Romania"): R.draw(m, lit=0, tint=(0.20, 0.09, 0.085, 1), alpha=0.9 * bloc, depth_write=False)
        R.ctx.enable(moderngl.DEPTH_TEST)
        if bloc > 0: R.line(self.lands, (0.50, 0.56, 0.66), 1.3, 0.45 * bloc, 0.5, depth=False)
        R.line(um.outline, (0.62, 0.70, 0.82), 1.6, 0.5, 0.6, depth=False); R.line(um._glod[-1][1], RED, 3.0, border, 1.9, depth="vorn", vor=0.5)

    # ---------------------------------------------------------------------------------------- Bild
    def frame(self, t):
        img = F.blende(self.bild, t + A0, CUTS_C)
        if t < XF:                                                                    # Anfang: das letzte Bild von c18 (die acht in den Armen) blendet in die Strasse ueber
            if getattr(self, "_vor", None) is None: self._vor = vorbild("c18_seite", "Seite")
            u = ease(t / XF); img = (self._vor * (1 - u) + np.asarray(img, np.float32) * u + 0.5).astype(np.uint8)
        return img

    def bild(self, tc):
        ta, ps, pn = SN.zeit(A0, tc - A0, A1)                                         # ta = Aufnahmezeit (steht in den Pausen), tc laeuft durch
        tl = ta + ps                                                                  # laeuft in der Pause weiter (Flackern, Schimmern, Steigen)
        R, co, um, zl = self.R, self.co, self.um, self.zl; t = ta - A0; cam = self.cam(tc); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; zx, zy = self.Z; zh = self.zh
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def over(p, s, a, col, sub=None, dy=-60, size=34):
            q = cam.px(p)
            if q:
                o.text((q[0], q[1] + dy), s, "InterDisplay-Bold.otf", size, col, a, "m", 1.5)
                if sub: o.text((q[0], q[1] + dy + size + 8), sub, "Inter-SemiBold.otf", 19, TEXT, a, "m", 1.0)
        fade = (1 - ramp(ps, D_AB - 1.3, D_AB - 0.1)) if pn == "abspann" else (0.0 if ta > P_AB else 1.0)   # erst am Ende des Abspanns ins Schwarz
        dots = lambda xy, n, col, sz, z=0.0, em=1.5: R.draw(R.instances(self.many, np.concatenate([xy[:n], np.full((n, 1), z), np.full((n, 1), sz), np.tile(col, (n, 1))], 1).astype(np.float32)), emis=em, lit=0) if n > 0 else None
        def lichter(xy, zeit, sz, col=AM, em=1.5):                                      # Lichter, die nacheinander aufleuchten (kurzes Aufblitzen), danach ruhig schimmern
            n = len(xy)
            if n == 0: return
            k = np.arange(n); age = tl - (zeit[0] + (zeit[1] - zeit[0]) * k / max(n - 1, 1)); m = age > 0
            if not m.any(): return
            s_ = sz * (1.0 + 0.9 * np.exp(-age[m] / 0.22)) * (1.0 + 0.10 * np.sin(tc * 1.7 + k[m] * 2.4)); q = int(m.sum())
            R.draw(R.instances(self.many, np.concatenate([xy[m], np.zeros((q, 1)), s_[:, None], np.tile(col, (q, 1))], 1).astype(np.float32)), emis=em, lit=0)
        def kerzen(x, y):                                                             # Kerzen in der Menge: jede flackert fuer sich (ruhig, 2-4 Hz), kein gemeinsames Pulsieren
            n = len(x); k = np.arange(n); f = 0.80 + 0.14 * np.sin(tl * (11.0 + 5.0 * np.sin(k * 1.3)) + k * 2.1) + 0.08 * np.sin(tl * 23.0 + k * 0.7)
            R.draw(R.instances(self.many, np.concatenate([np.stack([x, y, np.full(n, 1.25), 0.075 * f], 1), np.stack([np.full(n, 1.0), 0.66 + 0.10 * f, 0.22 + 0.12 * f], 1)], 1).astype(np.float32)), emis=2.4, lit=0)
            R.draw(R.instances(self.many, np.concatenate([np.stack([x, y, np.full(n, 1.22), 0.20 * f], 1), np.tile((1.0, 0.62, 0.22), (n, 1))], 1).astype(np.float32)), emis=0.9, lit=0, alpha=0.16, depth_write=False)
        def mond(k_):                                                                 # Mondlichtstreifen in Zelle k_
            bo, ba, _ = self.mond[k_]; R.draw(bo, emis=0.75, lit=0, alpha=0.50, depth_write=False); R.draw(ba, emis=0.8, lit=0, alpha=0.07, depth_write=False)
        R.env.update(F.MOON); R.tiles = []; R.hide = 0.0; R.lights = []; R.off = None; R.shadow(None)
        end = lambda **kw: R.end(o.im if o.used else None, bloom=1.0, fade=fade, **kw)

        if ta < C_CELL:                                                               # ---- Verhaftung: zwei Maenner fuehren ihn zum Wagen
            R.lights = [((7.0, 4.0, 5.0), 17.0, (1.0, 0.8, 0.5)), ((-30, 4, 5), 15.0, (1.0, 0.8, 0.5)), ((44, 4, 5), 15.0, (1.0, 0.8, 0.5)), ((3.5, 2.5, 2.0), 7.0, (0.50, 0.50, 0.62))]
            R.begin(cam, fog=0.004); R.draw(self.town)
            weg = 0.70 * (ta - A0); x = 1.6 + weg; g = Geo(); dk = dict(h=1.78, coat=(0.17, 0.18, 0.22), legs=(0.13, 0.13, 0.16), hair=(0.20, 0.17, 0.14))
            f = I.gang(None, weg, "schleichen", h=1.76, coat=(0.74, 0.74, 0.70), legs=(0.20, 0.20, 0.24), hair=(0.26, 0.20, 0.14), nod=0.4, reach=((-0.10, 0.10, 0.98), (-0.10, -0.10, 0.98))); I.put(g, f, x, 4.3, 0.05, 0.0); kopf = (x, 4.3, 2.0)
            for sy, ph in ((1, 0.3), (-1, 0.75)):
                a_ = I.gang(None, weg + ph, "schleichen", reach=((0.16, -0.40, 1.16), None) if sy > 0 else (None, (0.16, 0.40, 1.16)), turn=-0.5 * sy, **dk); self.hut(a_) if sy > 0 else None; I.put(g, a_, x - 0.10, 4.3 + sy * 0.56, 0.05, 0.0)
            I.schatten(R, cam, [(x, 4.3, 0.05, 0.42), (x - 0.1, 4.86, 0.05, 0.42), (x - 0.1, 3.74, 0.05, 0.42)], 0.4)
            R.draw(F.frisch(R, "verh", g), glow=G(1573.6, C_CELL + 1, 0.06))
            o.tag(kopf, "PETER'S BROTHER", P(1573.6, C_CELL + 1), -120, -80, 26, TEXT)
            o.text((W - 96, 110), "3 HOURS", "InterDisplay-Bold.otf", 60, AMBER, P(1571.9, C_CELL + 1), "r", 1.0); o.text((W - 98, 182), "AFTER THE LANDING", "Inter-SemiBold.otf", 20, TEXT_DIM, P(1571.9, C_CELL + 1), "r", 4.0)
            o.note("Generic street, car and figures – not the real place or people", P(A0 + 0.5, C_CELL + 1, 0.4, 0.3))
        elif ta < C_RULE:                                                             # ---- Zellen
            R.lights = [((1.2, 1.2, 2.2), 5.5, (0.46, 0.49, 0.60)), ((3.9, 1.2, 2.2), 5.5, (0.46, 0.49, 0.60)), (self.mond[0][2], 3.2, (0.50, 0.66, 1.10)), (self.mond[1][2], 3.2, (0.50, 0.66, 1.10))]   # dunkler, dazu kuehles Mondlicht (Rueckmeldung 6, Punkt 34)
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.cells); R.draw(self.inmates, glow=G(1577.1, 1580.0, 0.10, RD)); mond(0); mond(1)
            head("2½ YEARS IN PRISON", P(1577.1, C_RULE + 1), "PETER'S SISTER AND HER HUSBAND", TEXT, 40)
            o.note("Generic cells and figures – not the real place or people", P(C_CELL + 0.3, C_RULE + 1, 0.4, 0.4))
        elif ta < C_AIR:                                                              # ---- Laden
            R.lights = [((3.2, 2.2, 2.3), 9.5, orte.WARM), ((5.5, 0.5, 2.2), 8.0, tuple(c * 0.35 for c in orte.WARM))]; R.shadow((3.2, 2.2, 2.3), [self.shop, self.people, self.watcher, self.bottles])
            R.begin(cam, fog=0.0, sky=0.0, innen=True); R.draw(self.shop); R.draw(self.bottles, glow=G(1585.2, 1587.5, 0.4)); R.draw(self.ledger, glow=G(1585.6, 1587.5, 0.5)); R.draw(self.rolls, glow=G(1587.5, C_AIR + 1, 0.3))
            R.draw(self.people); R.draw(self.watcher, glow=G(1588.6, C_AIR + 1, 0.30, RD))
            o.tag((1.3, 3.85, 1.15), "GAS BOTTLES", P(1585.2, 1587.4), 120, -110, 24, AMBER, sub="now have to be registered")
            o.tag((4.2, 4.44, 2.0), "FABRIC", P(1587.6, C_AIR + 1), 110, -90, 24, AMBER, sub="large purchases get checked")
            o.note("Generic shop and figures", P(C_RULE + 0.4, C_AIR + 1, 0.4, 0.3))
        elif ta < C_LOCK:                                                             # ---- Flugplatz
            R.lights = [((2, -3, 4), 16.0, (0.55, 0.6, 0.8)), ((2, 9, 6), 22.0, (0.45, 0.5, 0.66))]
            R.begin(cam, fog=0.9 / 1500.0); R.draw(self.air); R.draw(self.air_man); R.line(self.air_f, (0.62, 0.66, 0.72), 1.4, 0.8, 0.6); R.line(self.air_x, RED, 0.09, ramp(ta, 1591.6, 1592.2), 2.4, meters=True)
            o.tag((0.0, -0.1, 2.0), "SMALL AIRFIELD NEAR THE BORDER", P(C_AIR + 0.3, C_LOCK + 1), 130, -100, 24, TEXT, sub="closed")
            o.note("Generic airfield", P(C_AIR + 0.3, C_LOCK + 1, 0.4, 0.3))
        elif ta < C_SEW:                                                              # ---- die Grenze, ohne Ende
            self.gr.draw3d(352.0, cam, path=False); R.env.update(F.MOON)
            o.note("Schematic model of the border strip (not to scale)", P(C_LOCK + 0.3, C_SEW + 1, 0.4, 0.3))
        elif ta < C_INF:                                                              # ---- Dachkammer: ein Ermittler leuchtet den Naehplatz ab
            g, lp, dv, ziel = self.ermittler(ta); m = F.frisch(R, "erm", g); an2 = self.an2
            orte.licht(R, an2, [self.attic, m], kraft=0.62); R.lights = (R.lights + [(tuple(ziel + np.array([0.0, -0.25, 0.35])), 2.6, (1.5, 1.4, 1.15))])[:4]
            R.begin(cam, fog=0.0, sky=0.0, innen=True); R.draw(self.attic); R.draw(m)
            ex = np.cross(dv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dv, ex); Mk = np.eye(4); Mk[:3, 0], Mk[:3, 1], Mk[:3, 2], Mk[:3, 3] = ex, ey, dv, lp
            R.draw(self.kegel, Mk @ I.sc(1, 1, min(float(np.linalg.norm(ziel - lp)) / 1.6, 1.2)), alpha=0.13, lit=0, emis=1.0)
            o.note("Interior and figure are generic models – not the real room or person", P(C_SEW + 0.3, C_INF + 1, 0.4, 0.3))
        elif ta < C_HOME:                                                             # ---- Karte: Zutraeger ueber die Grenze zu einem Haus im Westen
            zs = 2.0; F.begin(R, cam, zs=zs, z0=0.0); co.ground(d); um.draw(cam, ta=0.0, tint=0.34, roads=0.4, lights=0.0); D = []
            for k, (sx, sy) in enumerate(((-9000, 6000), (2000, 9000), (9000, 3000))):
                u = ease(ramp(ta, C_INF - 0.3 + 0.2 * k, C_HOME - 0.1 + 0.1 * k)); ex, ey = WEST[0] + (k - 1) * 1500, WEST[1] + 1600 + 500 * (k % 2); D.append([mix(sx, ex, u), mix(sy, ey, u), 900 * zs, d / 150.0, *RD])
            D.append([WEST[0], WEST[1], 900 * zs, d / 110.0, 1.0, 0.85, 0.5]); R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.6, lit=0, zs=1.0)
            o.tag((WEST[0], WEST[1], 900 * zs), "NAILA", P(C_INF + 0.2, C_HOME + 1), 130, 60, 28, BLUE, sub="West Germany")
            o.tag((D[1][0], D[1][1], 900 * zs), "STASI INFORMERS", P(C_INF + 0.3, C_HOME + 1), -150, -70, 22, RED)
            o.note("Symbolic: number and routes of the informers are not shown as they were · roads: today's map", P(C_INF + 0.3, C_HOME + 1, 0.3, 0.3))
        elif ta < C_SWISS:                                                            # ---- ein anderes Haus im Westen, beobachtet
            R.env.update(sunCol=(0.50, 0.56, 0.78), skyCol=(0.22, 0.26, 0.38))
            R.lights = [((-2.6, -3.6, 2.3), 8.0, tuple(c * 1.25 for c in orte.WARM)), ((0.2, -3.4, 2.0), 6.0, tuple(c * 0.8 for c in orte.WARM)), ((-9.0, -5.8, 5.0), 13.0, (0.55, 0.45, 0.30)), ((-3.0, -12.5, 2.5), 6.0, (0.40, 0.42, 0.55))]   # Terrassenlicht von vorn: die Familie ist nicht mehr nur Silhouette
            R.begin(cam, fog=0.9 / 900.0); R.draw(self.west); R.draw(self.west_fam, glow=(0.05, 0.04, 0.03)); R.draw(self.spy, glow=tuple(c * 0.16 for c in RD))
            o.note("Generic house, garden and figures – not the families' real home in the West", P(C_HOME + 0.2, C_SWISS + 1, 0.3, 0.3))
        elif ta < C_EIGHT:                                                            # ---- Schweiz
            self.karte(cam, ta, border=0.8); R.line(self.swiss, AMBER, 3.4, 1.0, 2.0, to=ramp(ta, C_SWISS + 0.3, C_SWISS + 1.8), dash=16000.0, depth=False)
            R.draw(R.instances(self.mark, np.array([[NAILA[0], NAILA[1], 0, d / 150.0, 1.0, 0.85, 0.5], [SWISS[0], SWISS[1], 0, d / 150.0 * ramp(ta, C_SWISS + 1.6, C_SWISS + 2.0), 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
            over((SWISS[0], SWISS[1], 0), "SWITZERLAND", P(C_SWISS + 0.8, C_EIGHT + 1), TEXT, None, 34); over((NAILA[0], NAILA[1], 0), "NAILA", P(C_SWISS + 0.2, C_EIGHT + 1), BLUE, None, -64)
            o.note("Symbolic line · East / West Germany from today's state borders (Natural Earth)", P(C_SWISS + 0.3, C_EIGHT + 1, 0.4, 0.3))
        elif ta < C_NUM:                                                              # ---- die acht liegen sich in den Armen
            W3 = lambda x, y, z=0.0: (zx + x, zy + y, zh + z)
            R.env.update(sunCol=(0.56, 0.64, 0.86), skyCol=(0.25, 0.29, 0.41), gndCol=(0.08, 0.09, 0.12))
            R.lights = [(W3(12, -7, 5.0), 26.0, (0.95, 0.80, 0.60)), (W3(7, 0, 3.5), 12.0, (0.32, 0.36, 0.48)), (W3(-9, 3, 9.0), 30.0, (0.40, 0.44, 0.56)), (W3(4, -9, 3.0), 12.0, (0.30, 0.33, 0.45))]
            F.begin(R, cam, fog=0.9 / 2600.0); zl.ground(); zl.wrack(emis=0.16, cam=cam)
            I.schatten(R, cam, [(zx + F.G_ORT[0] + 0.3, zy + F.G_ORT[1] - 0.3, zh, 1.1, 1.5, F.G_WINKEL)], 0.45)
            R.draw(self.eight, zl.M, glow=tuple(c * 0.05 for c in AM))
            o.note("Generic models – not portraits", P(C_EIGHT + 0.3, C_NUM + 1, 0.4, 0.3))
        elif C_FIG <= ta < C_PRIS:                                                    # ---- der juengste und der aelteste Tote: zwei stille Figuren, ringsum die Lichter
            la = ease(ramp(tl, T_OLD - 0.1, T_OLD + 1.2)); lj = ease(ramp(tl, C_FIG, C_FIG + 0.9))
            R.env.update(sunCol=(0.10, 0.11, 0.15), skyCol=(0.05, 0.06, 0.09), gndCol=(0.02, 0.02, 0.03))
            R.lights = [((-1.9, -2.6, 2.9), 8.0, tuple(c * 1.7 * lj for c in (0.80, 0.84, 1.0))), ((2.3, -2.4, 2.9), 8.0, tuple(c * (0.10 + 1.6 * la) for c in (0.80, 0.84, 1.0))),
                        ((-1.0, -0.5, 1.35), 1.6, tuple(c * 0.55 * lj for c in (1.0, 0.72, 0.40)))]
            R.begin(cam, fog=0.9 / 90.0, sky=0.0); R.draw(self.fig_boden)
            n = len(self.fig_l); sz_ = 0.042 * (1.0 + 0.12 * np.sin(tc * 1.3 + self.fig_ph[:n]))
            R.draw(R.instances(self.many, np.concatenate([self.fig_l, np.full((n, 1), 0.06), sz_[:, None], np.tile((1.0, 0.72, 0.36), (n, 1))], 1).astype(np.float32)), emis=1.1, lit=0)
            I.schatten(R, cam, [(-1.05, 0.0, 0.0, 0.40)], 0.5 * lj); I.schatten(R, cam, [(1.05, 0.15, 0.0, 0.40)], 0.5 * la)
            R.draw(self.fig_jung); R.draw(self.fig_alt)
            pa = lambda a_: a_ * (1 - ramp(tc, C_PRIS + D_OPF - 0.4, C_PRIS + D_OPF))
            over(self.fig_jung_p, "6 MONTHS", pa(ramp(tl, C_FIG + 0.9, C_FIG + 1.5)), TEXT, None, -190, 32); over(self.fig_alt_p, "81 YEARS", pa(ramp(tl, T_OLD + 0.5, T_OLD + 1.1)), TEXT, None, -130, 32)
            o.note("Generic figures – not portraits of the victims", pa(ramp(tl, C_FIG + 0.6, C_FIG + 1.0)))
        elif ta < C_PRIS:                                                             # ---- die Toten auf der ganzen Karte
            bl = ramp(ta, 1626.4, 1628.2); self.karte(cam, ta, border=0.75, bloc=bl); sz = d / 300.0 * (1 - 0.35 * bl)
            for ln_, (w0, w1) in self.wege: R.line(ln_, (0.96, 0.90, 0.76), 1.7, 0.62 * P(w0, C_PRIS + 1, 0.2, 0.3), 0.55, to=ease(ramp(ta, w0, w1)), depth=False)   # Fluchtwege: duenn, blass, NICHT rot, kein Leuchten
            lichter(self.d1, T_327, sz); lichter(self.d2, T_140, sz); lichter(self.d3, T_200, sz); lichter(self.d4, T_OTH, sz * 1.15)   # im Takt der Zahlen (Rueckmeldung 6, Punkt 13)
            sm = 1 - 0.25 * bl
            over((-235000 - 330000 * bl, 60000 + 60000 * bl, 0), "AT LEAST 327", P(T_327[0] - 0.2, C_PRIS + 1), AMBER, "inner German border" if bl < 0.5 else None, 0, int(34 * sm))
            over((self.ber[0] + 200000 + 330000 * bl, self.ber[1] + 30000 + 150000 * bl, 0), "AT LEAST 140", P(T_140[0] - 0.15, C_PRIS + 1), AMBER, "Berlin Wall" if bl < 0.5 else None, 0, int(34 * sm))
            over((self.sea[0] + 345000 + 260000 * bl, self.sea[1] - 10000 + 120000 * bl, 0), "MORE THAN 200", P(T_200[0] - 0.3, C_PRIS + 1), AMBER, "Baltic Sea · other Eastern Bloc borders", 0, int(34 * sm))
            for n, p_ in self.lname.items():
                q = cam.px((p_[0], p_[1], 0))
                if not q: continue
                if n in ("CZECHOSLOVAKIA", "HUNGARY", "BULGARIA"): o.text((q[0], q[1]), n, "Inter-Bold.otf", 19, (255, 196, 176), bl * 0.95 * P(1627.4, C_PRIS + 1), "m", 3.0)    # die Laender, DURCH die geflohen wurde
                else: o.text((q[0], q[1]), n, "Inter-SemiBold.otf", 13, TEXT_DIM, bl * 0.55 * P(1627.4, C_PRIS + 1), "m", 3.0)
            o.note("One light = one person, positions and escape routes symbolic · figures as narrated (at least 327: FU Berlin study 2017; at least 140: ZZF Potsdam / Berlin Wall Foundation) · country borders of 1960, coarse", P(C_NUM + 0.5, C_PRIS + 1, 0.4, 0.3))
        elif ta < C_BLOCK:                                                            # ---- eine Zelle
            R.lights = [((1.2, 1.2, 2.2), 5.5, (0.50, 0.53, 0.64)), ((3.9, 1.2, 2.2), 5.5, (0.30, 0.32, 0.40)), (self.mond[0][2], 3.2, (0.50, 0.66, 1.10)), (self.mond[1][2], 3.2, (0.40, 0.53, 0.90))]
            R.begin(cam, fog=0.0, sky=0.0); R.draw(self.cells); R.draw(self.inmates); mond(0); mond(1)
            head("≈ 200,000", P(C_PRIS + 0.2, C_89 + 1), "POLITICAL PRISONERS · 1949–1989", RED, 56)
            o.note("Generic cells and figures", P(C_PRIS + 0.3, C_BLOCK + 1, 0.4, 0.2))
        elif ta < C_89:                                                               # ---- Zellenfenster
            R.begin(cam, fog=0.9 / 2500.0); R.draw(self.block); n = int(2000 * ramp(ta, C_BLOCK - 0.2, 1644.6)); idx = self.wo[:max(n, 1)]; Pw = self.wp[idx]
            R.draw(R.instances(self.win, np.concatenate([Pw, np.full((len(Pw), 1), 0.42), np.tile((1.0, 0.72, 0.38), (len(Pw), 1))], 1).astype(np.float32)), emis=1.6, lit=0)
            head("≈ 200,000", P(C_PRIS + 0.2, C_89 + 1), "POLITICAL PRISONERS · 1949–1989", RED, 56)
            o.note("Symbolic: one lit window = 100 people · estimate as narrated", P(C_BLOCK + 0.3, C_89 + 1, 0.4, 0.4))
        elif ta < C_OPEN:                                                             # ---- 1989: die Strasse
            R.lights = [((cam.target[0] + dx, 0, 11), 85.0, (1.25, 0.98, 0.66)) for dx in (-110, -40, 30, 100)]
            R.begin(cam, fog=0.9 / 900.0); R.draw(self.city)
            n = int(6000 * (0.03 + 0.97 * ramp(ta, 1651.5, 1658.6))); idx = self.order[:n]; x = self.cx[idx] + 0.9 * (ta - C_89) + 0.3 * np.sin(ta * 1.3 + self.cp[idx]); y = self.cy[idx]
            R.draw(R.instances(self.crowd, np.concatenate([np.stack([x, y, np.full(n, 0.03), self.cs[idx]], 1), self.ct[idx]], 1).astype(np.float32)))
            m = idx[::3]; kerzen(self.cx[m] + 0.9 * (ta - C_89) + 0.3 * np.sin(ta * 1.3 + self.cp[m]) + 0.18, self.cy[m])
            Z.faden(o, ta, C_89 + 0.1, 1652.6, ["mauer", Z.S("flucht", titel="THE ESCAPE"), Z.S("j89", 1648.8, titel="1989", datum="", wert=1989.75)], zahl="10 YEARS LATER", fenster="mauer", start=1)      # "ten years after that night" 1647,2–1648,7
            head("EAST GERMANY · AUTUMN 1989", P(1652.2, C_OPEN + 1), None, TEXT, 34)
            o.note("Generic city street · the crowd is symbolic (not to scale)", P(1652.8, C_OPEN + 1, 0.4, 0.3))
        elif ta < C_ONE:                                                              # ---- die Grenze oeffnet sich
            op = ramp(ta, 1662.6, 1664.2); R.lights = [((10, 0, 7), 40.0, (0.9, 0.8, 0.6)), ((40, 0, 7), 40.0, (0.8, 0.7, 0.5))]
            R.begin(cam, fog=0.9 / 2600.0); R.draw(self.gate); R.draw(self.boom, I.tr(0.6, -5.2, 1.05) @ I.rx(1.45 * op))
            go = np.maximum(ta - 1663.2, 0.0); x = self.gx - self.gv * go * 2.2; y = self.gy * np.clip((np.abs(x) + 3) / 14.0, 0.75, 1.0)
            y = np.where(np.abs(x) < 6, np.clip(y, -4.0, 4.0), y)
            R.draw(R.instances(self.crowd2, np.concatenate([np.stack([x, y, np.full(len(x), 0.03), self.gs], 1), self.gt], 1).astype(np.float32)))
            kerzen(x[::3] + 0.18, y[::3])
        elif ta < C_PN:                                                               # ---- ein Land
            u = ramp(ta, C_ONE + 1.0, C_ONE + 2.6); one = (0.13, 0.17, 0.24); mx = lambda c: tuple(mix(a_, b_, u) for a_, b_ in zip(c, one))
            self.karte(cam, ta, east=mx((0.26, 0.11, 0.10)), west=mx((0.07, 0.14, 0.25)), border=1 - u)
            over((-60000, 110000, 0), "GERMANY", u * P(C_ONE, C_PN + 1), TEXT, None, 0)
            if ta > 1668.0: o.note("Outline from today's state borders (Natural Earth)", P(1668.3, C_PN + 1, 0.4, 0.3))
        elif ta < C_END:                                                              # ---- zurueck nach Poessneck
            far = ramp(math.log10(d), 4.85, 5.45); zs = (1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)) * (1.0 - 0.999 * far)
            R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far); co.ground(d); um.draw(cam, ta=0.0, tint=0.0, border=0.0, lights=0.0)
            um.labels(o, cam, 0.9 * P(C_PN + 0.3, C_END + 1), only=(), big=("Pößneck",), zs=zs)
            o.note("Terrain: Mapzen terrain tiles · roads: today's map", P(C_PN + 0.3, C_END + 1, 0.4, 0.3))
        else:                                                                         # ---- Schluss: die Lichtung, der Ballon steigt
            h0 = co.h0; up = self.up(tl if ta <= P_AB else P_AB + D_AB); flick = 0.86 + 0.14 * math.sin(tl * 23.0) * math.sin(tl * 7.3); fire = 0.75 * flick
            R.hide = 0.0; R.lights = [((0, 0, h0 + up + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))), ((0, 0, h0 + up + 2.6), 9.0, tuple(c * fire for c in (1.0, 0.7, 0.4)))]
            R.begin(cam); co.ground(d); R.draw(co.trees); R.hide = 0.0
            M = np.eye(4); M[2, 3] = h0 + up
            for e in co.env: R.draw(e, M, emis=0.10 + 0.9 * fire)
            R.draw(co.platform, M); R.draw(self.adults, M, glow=G(1673.7, 1677.0, 0.10)); R.draw(self.kids8, M)
            Mf = M.copy(); fz = 0.6 + 0.4 * fire; Mf[2, 2] = fz; Mf[2, 3] = h0 + up + 2.30 * (1 - fz); R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes()); R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.ropes, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
            head("DECADES LATER", P(C_END + 0.5, 1677.0, 0.6, 0.8), None, TEXT, 34)
            o.note("Model at the launch clearing, figures generic", P(C_END + 0.6, A1 - 1.6, 0.4, 0.6))
        if 1660.4 <= ta < 1669.2:                                                     # ---- Standard-Zeitstrahl ueber Grenzoeffnung und "ein Land"
            Z.faden(o, ta, 1660.5, C_ONE + 0.7, ["mauer", Z.S("flucht", titel="THE ESCAPE"), Z.S("mauerfall", 1661.6, titel_ein=1663.4)], zahl=("THE WALL STOOD FOR 28 YEARS", 1663.9), fenster="mauer")      # Datum ab 1660,7; "the border opens" ab 1663,5; endet mit der Deutschlandkarte
            if ta < C_ONE: o.note("Generic model of a border crossing · the crowd is symbolic", P(C_OPEN + 0.3, C_ONE + 1, 0.4, 0.3)) if False else None
        return end()

if __name__ == "__main__":
    run(Folgen())
