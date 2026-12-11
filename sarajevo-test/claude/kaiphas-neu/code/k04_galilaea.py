"""k04 – Die Hoffnung hat einen Namen (4:09,2–5:26,3). Drehbuch Nr. 11–13: Landkarte Galilaea (100 km, Nazareth, von Dorf zu Dorf, 5 000),
der Weg nach Sueden (Jericho 25 km, Bethanien 3 km), gestern der Einzug vom Oelberg, heute morgen kommt er wieder durchs Osttor.
Zeiten aus der Tonspur (quellen/wortzeiten-84-640s.json).
4. Runde: Der Einzug wird am Hang des Oelbergs in echter Schrittgeschwindigkeit gezeigt – im grossen Bild und in der Lupe dieselben Figuren am
selben Ort (Jesus rittlings auf dem Esel, ein Juenger fuehrt am Strick, die Zwoelf, Volk mit Zweigen und Maenteln). Der Weg am Osttor folgt den
Stufen des Modells; im Hof geht die Gruppe zwischen Osthalle und Schranke nach Sueden (nicht mehr durch Schranke und Chel-Stufen).
python3 code/k04_galilaea.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, SO, NO, kante
import innen
import k_gemein as KG
import k03_einsatz as K3

A0, A1 = 249.2, 326.3
BERN = (1.0, 0.72, 0.27); ROT = (1.0, 0.33, 0.27); BT = KG.BLAU_T
J = (35.23, 31.78); NAZ = (35.30, 32.70); JER = (35.46, 31.86); BET = (35.26, 31.77)
# der blaue Punkt in Galilaea: (Zeit, Laenge, Breite) – Reihenfolge der Orte ist frei gewaehlt ("von Dorf zu Dorf"), keine Reiseroute
# 5. Runde: der Punkt geht UM den See (Westufer: Magdala – Ebene Gennesaret – Kapernaum – Bethsaida), nie ueber Wasser.
MAG = (35.507, 32.825); KAP = (35.572, 32.889); BSD = (35.632, 32.912); WUE = (35.715, 32.895)
REISE = [(254.9, *NAZ), (255.9, *NAZ), (257.0, 35.35, 32.63), (257.5, 35.35, 32.63), (258.7, 35.34, 32.75), (259.3, 35.34, 32.75), (260.8, *MAG), (261.4, *MAG),
         (261.85, 35.510, 32.850), (262.3, 35.530, 32.874), (262.8, *KAP), (264.0, *KAP), (264.6, 35.600, 32.901), (265.2, *BSD), (266.4, *BSD), (266.9, 35.600, 32.901), (267.4, *KAP), (268.2, *KAP),
         (268.8, 35.600, 32.901), (269.3, *BSD), (270.0, *WUE), (281.0, *WUE)]
DOERFER = [("NAIN", 35.35, 32.63, "r"), ("CANA", 35.34, 32.75, "r"), ("MAGDALA", *MAG, "l"), ("CAPERNAUM", *KAP, "l"), ("BETHSAIDA", *BSD, "r")]
SUED = [WUE, (35.705, 32.80), (35.685, 32.715), (35.625, 32.655), (35.585, 32.56), (35.57, 32.42), (35.56, 32.15), (35.53, 31.95), JER]   # oestlich am See vorbei, dann durchs Jordantal (schematisch)
# See Genezareth: eigener Umriss (die Kuestendatei 1:10 Mio. zeichnet ihn zu grob und zu weit nach Norden – Kapernaum laege im Wasser). Ufer von heute, vereinfacht.
SEE = [(35.566, 32.878), (35.590, 32.886), (35.612, 32.887), (35.632, 32.876), (35.644, 32.852), (35.650, 32.815), (35.648, 32.778), (35.640, 32.747), (35.625, 32.723), (35.602, 32.709),
       (35.577, 32.706), (35.561, 32.716), (35.548, 32.740), (35.538, 32.765), (35.530, 32.790), (35.521, 32.810), (35.518, 32.830), (35.524, 32.850), (35.542, 32.867)]
SCHLUSS = (120.0, -90.0, HOF, 285.0, 276.0, 55.0, 36.0)      # letzte Kamera (ab 325,5 s ruhig stehend bis 326,3): von oben auf den Suedhof. 5. Runde: k05 beginnt mit einem bewussten Schnitt (nah bei der Familie)
V0 = (35.25, 32.25, 4.4); V1 = (35.47, 32.80, 1.25); V2 = (35.35, 32.20, 3.0); V3 = (35.36, 31.83, 0.70)

# ------------------------------------------------------------------------------------------------ der Zug (Meter: zurueck, seitlich; links = +)
V_ZUG = 1.15                                                 # m/s: Schritt des Esels
VORN = [(-3.6, -0.85), (-4.9, 0.75)]                         # "die vorangingen" (Mk 11,9): zwei der Zwoelf
HINTEN = [(2.1, 0.80), (2.4, -0.75), (3.6, 0.05), (4.2, 1.25), (4.5, -1.15), (5.7, 0.55), (6.1, -0.60), (7.3, 1.05), (7.6, -0.20)]   # neun dahinter; der zwoelfte fuehrt den Esel
VOLK_H = [(9.6, 0.7), (10.3, -0.9), (11.6, 0.1), (12.4, 1.2), (13.1, -0.6), (14.6, 0.5)]            # Pilger, die sich anschliessen
FUEHRER = (-1.75, -0.62)                                     # rechts vor dem Kopf des Esels (von der Lupenkamera aus hinter dem Tier)
SONNE_M = (84.0, 25.0); SONNE_G = (190.0, 55.0)              # Morgen (Vorgabe der Welt) / gestern um Mittag (Tageszeit des Einzugs nicht ueberliefert; Mk 11,11: bei der Ankunft im Tempel war es schon spaet)

ESEL = (0.55, 0.50, 0.45); SEIL = (0.34, 0.25, 0.16)
MANTEL1 = (0.60, 0.30, 0.22); MANTEL2 = (0.74, 0.64, 0.46); MANTEL3 = (0.40, 0.44, 0.56)
SCHRITT_E = 0.92                                             # m Weg je Gangzyklus des Esels (Fuss am Boden gleitet dann nicht)

def _tuch(g, mitte, lx, ly, col, dreh=0.0, fn=None, seed=1, amp=0.022, nx=15, ny=11, dick=0.022, rand=None):
    """Mantel/Tuch als gefaltete Stoffbahn mit Dicke: liegt um mitte (x, y), halbe Masse lx, ly, gedreht um dreh, auf der Flaeche fn(x, y) -> z."""
    r = np.random.default_rng(seed); U, V = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(-1, 1, ny), indexing="ij")
    kx = 1.0 + 0.06 * np.sin(V * 2.3 + r.uniform(0, 6)); ky = 1.0 + 0.08 * np.sin(U * 2.9 + r.uniform(0, 6))       # unregelmaessiger Rand
    X0 = U * lx * ky; Y0 = V * ly * kx; c, s = math.cos(dreh), math.sin(dreh); X = mitte[0] + X0 * c - Y0 * s; Y = mitte[1] + X0 * s + Y0 * c
    F = amp * (np.sin(U * 4.2 + r.uniform(0, 6)) * np.cos(V * 3.1 + r.uniform(0, 6)) + 0.7 * np.sin(U * 2.2 + V * 5.3 + r.uniform(0, 6))) + amp * 1.7
    kante = np.minimum(1 - np.abs(U), 1 - np.abs(V)); F = F * np.clip(kante / 0.25, 0.0, 1) + dick * np.clip(kante / 0.08, 0.35, 1)
    Z = np.array([[fn(X[i, j], Y[i, j]) for j in range(ny)] for i in range(nx)]) + F
    C = np.empty((nx - 1, ny - 1, 3), np.float32); C[:] = col
    if rand is not None: C[0] = rand; C[-1] = rand                                                               # Streifen an den Schmalseiten
    innen.gitter(g, np.stack([X, Y, Z], -1), C, wrap=False, out=(mitte[0], mitte[1], -1e4))
    return g

def _zweig(g, fuss, spitze, palme=True, seed=0):
    """Zweig (Palmwedel: Mittelrippe mit Fiederblaettern beidseits; sonst Laubzweig) von fuss nach spitze."""
    a = np.asarray(fuss, float); b = np.asarray(spitze, float); d = b - a; L = float(np.linalg.norm(d)); d /= L; q = np.cross(d, (0.3, 0.2, 1.0)); q /= np.linalg.norm(q); o = np.cross(d, q)
    innen.limb(g, tuple(a), tuple(b), 0.011, 0.004, (0.40, 0.36, 0.18), 6); r = np.random.default_rng(seed); gr = [(0.30, 0.46, 0.20), (0.36, 0.52, 0.24), (0.26, 0.40, 0.18)]
    if palme:
        for k in range(9):
            u = 0.30 + 0.70 * k / 8; p = a + d * L * u + o * 0.10 * (u - 0.3) ** 2; ln = 0.30 * (1.05 - 0.75 * abs(u - 0.55))
            for sg in (1, -1):
                e = p + (q * sg * 0.80 + d * 0.50 - o * 0.25) * ln; m = (p + e) / 2
                M = np.eye(4); ax = (e - p) / np.linalg.norm(e - p); n2 = np.cross(ax, d); n2 /= np.linalg.norm(n2); M[:3, 0] = ax * ln / 2; M[:3, 1] = np.cross(n2, ax) * 0.028; M[:3, 2] = n2 * 0.006; M[:3, 3] = m
                innen.add(g, Geo().sphere((0, 0, 0), 1.0, gr[(k + (sg > 0)) % 3], 0.0, 8, 4), M)
    else:
        for k in range(7):
            u = 0.35 + 0.65 * k / 6; p = a + d * L * u + (q * r.normal(0, 0.05) + o * r.normal(0, 0.05))
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, gr[k % 3], 0.0, 8, 5), innen.tr(*p) @ innen.sc(0.085, 0.075, 0.11))
    return g

def esel_e(walk=None):
    """Esel wie KG.esel, aber mit laengerem Schritt (0,92 m je Zyklus), Halfter und Zuegel-Ansatz. Rueckgabe: Geo mit .sitz, .kinn (Ring am Halfter), .Hd."""
    col = ESEL; hell = (0.82, 0.78, 0.72); dk = tuple(c * 0.55 for c in col); E = KG._ell
    g, Hd, (a, b) = KG._vierbeiner(walk, 1.12, 0.80, (0.215, 0.235), 0.72, (0.076, 0.050), col, tuple(c * 0.9 for c in col), (0.20, 0.17, 0.15), (0.40, 0.95, 0.135, 0.095), (0.30, 0.10, 0.55), schritt=SCHRITT_E / 4 / 0.72, hub=0.085)
    E(g, hell, innen.tr(0, 0, 0.72) @ innen.sc(0.44, 0.19, 0.15))
    E(g, col, Hd @ innen.tr(0.10, 0, 0.02) @ innen.sc(0.19, 0.098, 0.115), 16, 10); E(g, hell, Hd @ innen.tr(0.26, 0, -0.005) @ innen.sc(0.095, 0.074, 0.080), 14, 8)
    for side in (1, -1):
        E(g, col, Hd @ innen.tr(-0.03, side * 0.065, 0.10) @ innen.rx(-side * 0.30) @ innen.ry(-0.35) @ innen.tr(0, 0, 0.115) @ innen.sc(0.030, 0.044, 0.125), 10, 8)
        E(g, (0.10, 0.09, 0.08), Hd @ innen.tr(0.17, side * 0.075, 0.045) @ innen.sc(0.020, 0.012, 0.020), 8, 6)
    innen.capsule(g, a + np.array([-0.07, 0, 0.11]), b + np.array([-0.07, 0, 0.07]), 0.030, 0.026, dk, 8)
    innen.capsule(g, (-0.555, 0, 0.92), (-0.63, 0, 0.52), 0.024, 0.018, col, 8); E(g, dk, innen.tr(-0.635, 0, 0.45) @ innen.sc(0.035, 0.035, 0.095), 8, 6)
    # Halfter aus Strick: Nasenriemen, Genickriemen, Backenstuecke
    q = Geo(); q.revolve([(0.086, -0.009), (0.092, 0.0), (0.086, 0.009)], 14, SEIL); innen.add(g, q, Hd @ innen.tr(0.215, 0, -0.003) @ innen.ry(math.pi / 2) @ innen.sc(0.92, 1.0, 1))
    q = Geo(); q.revolve([(0.108, -0.009), (0.114, 0.0), (0.108, 0.009)], 14, SEIL); innen.add(g, q, Hd @ innen.tr(0.015, 0, 0.0) @ innen.ry(math.pi / 2 - 0.25) @ innen.sc(1.08, 0.93, 1))
    P = lambda *v: (Hd @ np.array([*v, 1.0]))[:3]
    for side in (1, -1): innen.limb(g, P(0.215, side * 0.088, 0.0), P(0.03, side * 0.102, -0.02), 0.008, 0.008, SEIL, 6)
    g.sitz = (-0.02, 0.0, 1.035); g.kinn = P(0.20, 0.0, -0.088); g.maul = (P(0.215, 0.090, -0.01), P(0.215, -0.090, -0.01)); g.Hd = Hd; g.hals = (a, b); return g

def seil(g, a, b, hang=0.10, r=0.0075, n=10, col=SEIL):
    a = np.asarray(a, float); b = np.asarray(b, float); P = [a + (b - a) * u - np.array([0, 0, hang * 4 * u * (1 - u)]) for u in np.linspace(0, 1, n + 1)]
    for p, q in zip(P[:-1], P[1:]): innen.limb(g, tuple(p), tuple(q), r, r, col, 6)
    return g

GR_E = 1.08                                                  # grosser Hausesel (Stockmass ~1,13 m)

def reiter(ph=None, turn=0.0, nod=0.05):
    """Jesus rittlings auf dem Esel (Mk 11,7: sie legten ihre Maentel auf das Tier, und er setzte sich darauf). Blick +x, Hufe auf z = 0.
    Die Haende liegen tief vor dem Koerper am Zuegelstrick, der Oberkoerper federt leicht im Takt. .kinn = Ring fuer den Fuehrstrick."""
    e = esel_e(ph); w = 0.0 if ph is None else 2 * math.pi * ph; wip = 0.0 if ph is None else 0.013 * math.sin(2 * w); d = Geo(); innen.add(d, e)
    # zwei Maentel als Decke: quer ueber den Ruecken, haengen an den Flanken herab; der obere ist kuerzer und liegt weiter vorn
    for (x0, x1, tief, col, rand, dr) in ((-0.38, 0.20, 0.44, MANTEL1, tuple(c * 0.72 for c in MANTEL1), 0.026), (-0.29, 0.29, 0.27, MANTEL2, tuple(c * 0.80 for c in MANTEL2), 0.050)):
        nx, nt = 13, 27; P = np.zeros((nx, nt, 3)); C = np.empty((nx - 1, nt - 1, 3), np.float32); C[:] = col; C[:, :2] = rand; C[:, -2:] = rand; C[0] = rand; C[-1] = rand
        for i, x in enumerate(np.linspace(x0, x1, nx)):
            ry_ = 0.215 * (1 - 0.10 * (x / 0.56) ** 2) + dr; rz_ = 0.235 * (1 - 0.10 * (x / 0.56) ** 2) + dr; zc = 0.80 + wip + 0.012
            for j, th in enumerate(np.linspace(-1, 1, nt)):
                tt = th * 1.75; lim = 1.30                                                   # bis lim folgt der Stoff dem Rumpf, darunter haengt er frei
                if abs(tt) <= lim: y = ry_ * math.sin(tt); z = zc + rz_ * math.cos(tt)
                else:
                    sgn = 1 if tt > 0 else -1; ex = (abs(tt) - lim) / (1.75 - lim)
                    y = sgn * (ry_ * math.sin(lim) + 0.006 * math.sin(x * 24) * ex + 0.004 * ex); z = zc + rz_ * math.cos(lim) - ex * tief * (0.90 + 0.07 * math.sin(x * 15 + 1.0))
                P[i, j] = (x, y, z)
        innen.gitter(d, P, C, wrap=False, out=(0, 0, 0.80))
    G_ = GR_E; g = Geo(); innen.add(g, d, innen.sc(G_, G_, G_)); sx = e.sitz[0] * G_; s = 1.74 / 1.75
    hz = 1.035 * G_ - 0.055; hip = hz + 0.09 * s
    hl = (0.37, 0.085, hip + 0.10); hr = (0.37, -0.085, hip + 0.10)                             # Haende ueber dem Widerrist (Figurkoordinaten)
    f = KG.jesus_figur(reiten=hz, reach=(hl, hr), pole=((-0.3, 0.9, -0.6), (-0.3, -0.9, -0.6)), lean=0.05 + (0.0 if ph is None else 0.012 * math.sin(2 * w + 0.8)), nod=nod, turn=turn)
    f = KG._trafo(f, innen.tr(sx, 0, wip * G_)); innen.add(g, f)
    H = [np.asarray(h, float) for h in f.hands]; maul = [np.asarray(m, float) * G_ for m in e.maul]
    for k in (0, 1): seil(g, H[k] + np.array([0.02, 0, -0.01]), maul[k], 0.035, 0.0065, 8)      # Zuegelstrick beidseits des Halses
    innen.limb(g, tuple(H[0] + np.array([0.0, -0.02, 0.0])), tuple(H[1] + np.array([0.0, 0.02, 0.0])), 0.0065, 0.0065, SEIL, 6)
    g.head = f.head; g.hands = f.hands; g.kinn = np.asarray(e.kinn, float) * G_; g.Hd = f.Hd; g.hr = f.hr; return g

BLAUTON = [(0.66, 0.72, 0.84), (0.74, 0.77, 0.84), (0.56, 0.64, 0.80), (0.80, 0.81, 0.84), (0.62, 0.66, 0.74), (0.70, 0.76, 0.88)]   # Juenger: helle, ins Blaue getoente Wolle (Farbcode)
BLAU_M = [(0.30, 0.40, 0.60), None, (0.38, 0.46, 0.62), (0.26, 0.36, 0.56), None, (0.34, 0.42, 0.58)]
def juenger(i, walk=None, **kw):
    """Einer der Zwoelf: Gewand in hellem Blauton, jeder zweite mit dunkelblauem Ueberwurf; Bart/Kopftuch/Groesse wechseln."""
    bart = [(0.22, 0.17, 0.13), (0.30, 0.24, 0.18), (0.16, 0.13, 0.11), (0.36, 0.30, 0.24), None, (0.24, 0.20, 0.16)][i % 6]
    a = dict(bart=bart, guertel=(0.40, 0.32, 0.24), kopf=((0.86, 0.84, 0.80) if i % 3 == 1 else None), kopfart="tuch" if i % 6 == 1 else "bund", ueberwurf=BLAU_M[i % 6], sandalen=(0.32, 0.22, 0.14),
             haarstil="nacken" if i % 2 else "kurz", saum=tuple(c * 0.8 for c in BLAUTON[i % 6]), falten=0.05)
    a.update(kw); return KG.gewandfigur(1.66 + 0.025 * ((i * 5) % 6), BLAUTON[i % 6], walk=walk, **a)

def fuehrer(ph=None):
    """Der Juenger, der den Esel am Strick fuehrt (Annahme; die Texte nennen keinen Fuehrer): geht rechts vor dem Tier, die linke Hand haelt den Strick."""
    return juenger(2, walk=ph, reach=((-0.12, 0.27, 0.93), None), pole=((-0.6, 0.6, -0.3), None), turn=0.18)

ERD = [(0.76, 0.66, 0.50), (0.84, 0.80, 0.70), (0.60, 0.48, 0.36), (0.52, 0.56, 0.44), (0.66, 0.40, 0.30), (0.72, 0.58, 0.40), (0.58, 0.52, 0.46), (0.80, 0.72, 0.60)]
def winker(i, u=0.0, palme=True):
    """Pilger am Wegrand, der einen Zweig schwenkt (Mk 11,8; Joh 12,13 nennt Palmzweige). u = Phase 0..1 des Schwenkens."""
    c = ERD[i % 8]; sw = math.sin(2 * math.pi * u); frau = i % 4 == 2
    a = dict(arms=((2.50 + 0.22 * sw, 0.30 - 0.10 * sw), (0.10, 0.30)), turn=0.25 * sw * 0.3, sandalen=(0.32, 0.22, 0.14), guertel=tuple(x * 0.6 for x in c))
    g = KG.pilger_figur(i, 1.60 + 0.03 * (i % 5), frau=True, **{k: v for k, v in a.items() if k != "guertel"}) if frau else KG.gewandfigur(1.62 + 0.03 * (i % 5), c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, kopfart="tuch" if i % 4 == 1 else "bund", bart=(0.22, 0.17, 0.13) if i % 3 else (0.40, 0.36, 0.32), **a)
    h = np.asarray(g.hands[0], float); t = h + np.array([0.16 + 0.30 * sw, 0.10 * sw, 0.95]); _zweig(g, tuple(h - np.array([0.01, 0, 0.10])), tuple(t), palme, i)
    return g

def jubler(i, u=0.0):
    """Hebt beide Arme (ruft)."""
    sw = math.sin(2 * math.pi * u); c = ERD[(i + 3) % 8]
    return KG.gewandfigur(1.64 + 0.03 * (i % 4), c, kopf=(0.86, 0.82, 0.74) if i % 2 == 0 else None, bart=(0.22, 0.17, 0.13), arms=((2.45 + 0.20 * sw, 0.35), (2.45 - 0.20 * sw, 0.35)), nod=-0.12, sandalen=(0.32, 0.22, 0.14), guertel=tuple(x * 0.6 for x in c))

def leger(i):
    """Kniet auf einem Knie am Wegrand und breitet seinen Mantel auf den Weg (Mk 11,8): Arme nach vorn unten."""
    c = ERD[(i + 5) % 8]
    return KG.gewandfigur(1.66, c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13), kniend="einbein", reach=((0.52, 0.16, 0.30), (0.52, -0.16, 0.30)), lean=0.45, nod=0.25, sandalen=(0.32, 0.22, 0.14))

def traeger(i):
    """Steht mit dem zusammengelegten Mantel ueber den Armen."""
    c = ERD[(i + 1) % 8]; g = KG.gewandfigur(1.66, c, bart=(0.22, 0.17, 0.13) if i % 2 else None, kopf=(0.86, 0.82, 0.74), kopfart="tuch", haltend=True, sandalen=(0.32, 0.22, 0.14)); m = [MANTEL1, MANTEL3, MANTEL2][i % 3]
    h = np.asarray(g.halt, float); q = Geo(); _tuch(q, (0, 0), 0.10, 0.30, m, fn=lambda x, y: 0.03 - 22.0 * x * x - 1.0 * max(0.0, abs(y) - 0.20), seed=i, amp=0.008, nx=9, ny=13, dick=0.02); innen.add(g, q, innen.tr(h[0], h[1], h[2] - 0.02)); return g

def _mix(A, B, u): return tuple(a + (b - a) * u for a, b in zip(A[:2], B[:2])) + (math.exp(math.log(A[2]) + (math.log(B[2]) - math.log(A[2])) * u),)

class Gang:
    """Gehende Figur in n Phasen (wie KG.Geher); merkt sich je Phase einen Punkt der Figur (Hand, Halfterring) fuer den Fuehrstrick."""
    def __init__(self, R, fn, n, schritt, punkt=None):
        self.R = R; self.n = n; self.schritt = schritt; self.m = []; self.p = []
        for i in range(n):
            g = fn(i / n); self.m.append(R.mesh(g)); self.p.append(None if punkt is None else np.asarray(punkt(g), float))
    def draw(self, x, y, z, ang, strecke, gr=1.0, **kw):
        i = int((strecke / self.schritt) % 1.0 * self.n) % self.n; M = innen.place(x, y, z, ang, gr); self.R.draw(self.m[i], M=M, **kw)
        return None if self.p[i] is None else (M @ np.array([*self.p[i], 1.0]))[:3]

def _seil_einheit():
    """Strick von (0,0,0) nach (1,0,0), haengt um 1 durch: wird je Bild zwischen Halfter und Hand gespannt (Matrix mit den Spalten Strecke, quer, Durchhang)."""
    n, m = 14, 6; P = np.zeros((n + 1, m, 3)); r = 0.0085
    for i, u in enumerate(np.linspace(0, 1, n + 1)):
        for j in range(m): w = 2 * math.pi * j / m; P[i, j] = (u, r * math.cos(w), -4 * u * (1 - u) + r * math.sin(w) / 0.11)
    g = Geo(); innen.gitter(g, P, SEIL, wrap=True); return g

class Szene:
    name = "k04"; DUR = A1 - A0; out = "k04_galilaea.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S; G = Wt.G; T = Wt.T
        Eo, Lo = kante(SO, NO); xo = Lo * 0.47; ZT = HOF - 9.5; self.Eo = Eo; self.xo = xo; self.ZT = ZT
        # Oberflaeche des Wegbandes aus stadt.band (5 m breit, 0,35 m ueber dem Gelaende) – damit Esel und Maentel AUF dem Weg stehen
        Lb = np.asarray(stadt.WEGE[0], float); sb = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lb, axis=0), axis=1))]); ub = np.linspace(0, sb[-1], max(2, int(sb[-1] / 5.0)) + 1)
        Pb = np.stack([np.interp(ub, sb, Lb[:, 0]), np.interp(ub, sb, Lb[:, 1])], 1)
        for _ in range(3): Pb[1:-1] = (Pb[:-2] + Pb[1:-1] * 2 + Pb[2:]) / 4
        db = np.gradient(Pb, axis=0); db /= np.maximum(np.linalg.norm(db, axis=1, keepdims=True), 1e-9); nb = np.stack([-db[:, 1], db[:, 0]], 1); Ab = Pb + nb * 2.5; Bb = Pb - nb * 2.5; hc = G.h(Pb[:, 0], Pb[:, 1])
        self.band = (Pb, nb, np.maximum(G.h(Ab[:, 0], Ab[:, 1]), hc) + 0.35, np.maximum(G.h(Bb[:, 0], Bb[:, 1]), hc) + 0.35)
        # Weg der Gruppe: Bethanien – Oelberg – Kidron – zwoelf Stufen – Absatz – 60 Stufen an der Mauer – Osttor – (Durchgang unter der Osthalle,
        # nicht zu sehen) – im Hof zwischen Osthalle und Schranke nach Sueden – Suedhof Richtung Koenigshalle
        L = np.array(stadt.WEGE[0][::-1], float); L = L[1:-1]; L = np.concatenate([[[2300.0, -767.0]], L, [Eo.P(xo - 40.0, -12.6)]]); P, u = KG.weg(L, 4.0); z = G.h(P[:, 0], P[:, 1]) + 0.6
        tor = [Eo.P(xo + a, b) for a, b in ((-40.0, -11.9), (-40.0, -6.5), (-40.0, -3.6), (-38.8, -2.6), (-37.0, -2.6), (-7.0, -2.6), (-1.6, -2.6), (0.0, -1.4), (0.0, 0.0), (0.0, 17.0))]
        hof = [T.P(a, b) for a, b in ((180.0, 4.0), (178.5, -3.0), (178.0, -30.0), (177.0, -56.0), (171.0, -66.0), (156.0, -76.0), (140.0, -83.0), (110.0, -97.0), (80.0, -108.0))]
        P2 = KG.weg(np.array(tor + hof, float), 0.5)[0]; z2 = np.array([self.zfuss(x_, y_) for x_, y_ in P2]) + 0.3
        Q = np.concatenate([np.stack([P[:, 0], P[:, 1], z], 1), np.column_stack([P2, z2])]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q[:, :2], axis=0), axis=1))])
        self.Q, self.s = Q, s; self.n_str = len(P)
        def s_bei(p, ab=0): k = ab + int(np.argmin(np.hypot(Q[ab:, 0] - p[0], Q[ab:, 1] - p[1]))); return float(s[k])
        self.s_kamm = s_bei((1000, -40)); self.s_fuss = float(s[len(P) - 1]); self.s_tor = s_bei(Eo.P(xo, 0.0), len(P)); self.s_hof = s_bei(Eo.P(xo, 17.0), len(P)); self.s_B = s_bei(T.P(140.0, -83.0), len(P))
        self.s_A = s_bei((623, 148)); self.s_E0 = self.s_A - 6.0                             # dieser Abschnitt des Wegs ist frei von Baeumen und Mauern
        self.l_str = R.lines(Q[:len(P)] + np.array([0, 0, 1.0])); self.bet = tuple(Q[0]); self.tor3 = (*Eo.P(xo, 0), HOF + 4)
        self.l_3km = R.lines(KG.bogen((Q[0][0], Q[0][1], Q[0][2] + 10), (60.0, 0.0, HOF + 70), 260, 80))
        self.grab = (Q[0][0] + 95, Q[0][1] - 20, float(G.h(Q[0][0] + 95, Q[0][1] - 20)) + 2)
        self.pk = KG.Punkte(Wt, 16); self.menge = KG.Punkte(Wt, 900); r = np.random.default_rng(5)
        self.markt = K3.Marktvolk(Wt)                                                            # 5. Runde: Kaeufer zwischen den Staenden (wie k03/k05/k06)
        k = np.sort(r.integers(int(np.searchsorted(s, self.s_kamm)) + 20, len(P) - 4, 900)); d = Q[np.minimum(k + 1, len(Q) - 1), :2] - Q[k, :2]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        lat = r.uniform(5, 16, 900) * r.choice([-1, 1], 900); x = Q[k, 0] - d[:, 1] * lat; y = Q[k, 1] + d[:, 0] * lat
        self.mg = np.stack([x, y, G.h(x, y) + 1.2], 1); self.mg_s = s[k]; fern = (self.mg_s < self.s_A - 34) | (self.mg_s > self.s_A + 43); self.mg = self.mg[fern]; self.mg_s = self.mg_s[fern]   # am Ort der Lupe stehen Figuren
        # ---- Darsteller: Esel mit Reiter, Fuehrer mit Strick, die Zwoelf, Pilger
        NE = 24; self.g_reit = Gang(R, reiter, NE, SCHRITT_E * GR_E, punkt=lambda g: g.kinn); self.g_fuehr = Gang(R, fuehrer, 12, 1.4, punkt=lambda g: g.hands[0])
        self.g_jesus = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph), n=12); self.g_j = [KG.Geher(Wt, (lambda ph, i=i: juenger(i, ph)), n=10) for i in range(6)]
        self.g_p = [KG.Geher(Wt, (lambda ph, i=i: KG.pilger_figur(i, 1.62 + 0.03 * i, walk=ph, frau=(i == 1))), n=10) for i in range(3)]; self.m_seil = R.mesh(_seil_einheit())
        # ---- Volk am Weg (rechts = Nordseite dicht; links erst weiter vorn, damit die Lupenkamera frei steht)
        sA = self.s_A; rr = np.random.default_rng(21); NW = 6; self.NW = NW; qA = self.ort(sA)
        try:                                                                                         # Baeume, Mauern, Straeucher des Modells in der Naehe: dort steht niemand
            Vh = np.frombuffer(R._vbo[id(Wt.S.m_baum[0])].read(), np.float32).reshape(-1, 10)[:, :3]; Vh = Vh[(np.abs(Vh[:, 0] - qA[0]) < 95) & (np.abs(Vh[:, 1] - qA[1]) < 95)]; Vh = Vh[Vh[:, 2] > G.h(Vh[:, 0], Vh[:, 1]) + 0.9][:, :2]
        except Exception: Vh = np.zeros((0, 2), np.float32)
        self.hind = Vh
        self.m_wink = [[R.mesh(winker(i, k / NW, palme=(i != 1))) for k in range(NW)] for i in range(5)] + [[R.mesh(jubler(i, k / NW)) for k in range(NW)] for i in range(2)]
        self.m_steh = [R.mesh(KG.pilger_figur(i, 1.60 + 0.03 * i, frau=(i % 3 == 1), kind=(i == 5), sandalen=(0.32, 0.22, 0.14))) for i in range(8)] + [R.mesh(KG.pilger_figur(i + 1, 1.20, kind=True)) for i in range(2)] + [R.mesh(traeger(i)) for i in range(3)]
        self.m_leger = [R.mesh(leger(i)) for i in range(2)]; volk = []; pos = []
        def frei(x, y, dmin=0.62):
            for (px_, py_) in pos:
                if abs(px_ - x) < dmin and abs(py_ - y) < dmin and math.hypot(px_ - x, py_ - y) < dmin: return False
            return True
        def stell(sj, lat, art, nr, dreh=None):
            q = self.ort(sj); w = self.ort(sj + 1) - self.ort(sj - 1); a = math.atan2(w[1], w[0]); se = 1 if lat > 0 else -1; x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat
            if not frei(x, y) or (len(Vh) and float(np.min(np.hypot(Vh[:, 0] - x, Vh[:, 1] - y))) < 1.5): return False
            pos.append((x, y)); ang = a - se * (math.pi / 2 + (rr.normal(0.40, 0.28) if dreh is None else dreh)); volk.append((art, nr, x, y, self.zweg(x, y), ang, sj, float(rr.uniform(0, 1)), float(rr.uniform(0, 1)))); return True
        self.tuecher = []; gm = [Geo() for _ in range(5)]; tuchf = [MANTEL1, MANTEL2, MANTEL3, (0.84, 0.80, 0.70), (0.52, 0.56, 0.44), (0.60, 0.48, 0.36), (0.70, 0.38, 0.26)]
        def band_nr(sj): return int(np.clip((sj - (sA - 1.0)) / 8.0, 0, 4))
        for j in range(8):                                                                           # die ihre Maentel ausbreiten (knien am Wegrand, Mantel vor sich auf dem Weg)
            sj = sA + 2.0 + 4.6 * j + rr.uniform(-1.0, 1.0); se = -1 if (j % 3 or sj < sA + 27) else 1; stell(sj, se * 2.35, "l", j % 2, dreh=rr.normal(0.0, 0.12))
            q = self.ort(sj); w = self.ort(sj + 1) - self.ort(sj - 1); a = math.atan2(w[1], w[0]); lat = se * 1.25; x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat
            _tuch(gm[band_nr(sj)], (x, y), 0.62, 0.50, tuchf[j % 7], a + math.pi / 2 + rr.normal(0, 0.1), self.zweg, seed=40 + j, amp=0.03, rand=tuple(c * 0.75 for c in tuchf[j % 7]))
        n_ = 0
        while n_ < 150:                                                                              # stehendes und winkendes Volk
            sj = sA + rr.uniform(-30, 39); links = (n_ % 5 == 0); row = rr.uniform(0, 1)
            if links and sj < sA + 26: sj = sA + rr.uniform(26, 39)
            lat = (1 if links else -1) * (rr.uniform(2.9, 3.5) if row < 0.50 else rr.uniform(3.9, 5.2) if row < 0.82 else rr.uniform(5.6, 8.0)); u_ = rr.uniform(0, 1)
            art, nr = ("w", int(rr.integers(0, 7))) if (u_ < (0.50 if row < 0.5 else 0.28)) else ("s", int(rr.integers(0, 13)))
            if art == "s" and nr >= 10 and row >= 0.5: nr = int(rr.integers(0, 8))                   # Manteltraeger nur vorn
            if stell(sj, lat, art, nr): n_ += 1
        self.volk = volk
        for j in range(64):                                                                          # Maentel und Zweige auf dem Weg (Mk 11,8)
            sj = sA - 1.0 + rr.uniform(0, 39); q = self.ort(sj); w = self.ort(sj + 1) - self.ort(sj - 1); a = math.atan2(w[1], w[0]); lat = rr.uniform(-1.9, 1.9); x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat; g_ = gm[band_nr(sj)]
            if j % 5 < 2: _tuch(g_, (x, y), rr.uniform(0.60, 0.80), rr.uniform(0.40, 0.52), tuchf[j % 7], a + rr.normal(0, 0.6), self.zweg, seed=j, amp=0.03, rand=tuple(c * 0.75 for c in tuchf[j % 7]))
            else:
                b_ = a + rr.normal(0, 0.9); ln = rr.uniform(0.8, 1.2); z0 = self.zweg(x, y); x1 = x + math.cos(b_) * ln; y1 = y + math.sin(b_) * ln; _zweig(g_, (x, y, z0 + 0.03), (x1, y1, self.zweg(x1, y1) + 0.07), palme=(j % 5 != 4), seed=j)
        self.m_tuch = [R.mesh(g_) for g_ in gm]; self.heim = K3.Zuhause(Wt)                         # Lupe 'Kaiphas zu Hause' aus k03 laeuft weiter
        # ---- im Hof: die Menge weicht um den Weg der Gruppe (weich umgeblendet), sonst Kloetze
        self.p_B = self.ort(self.s_B + 2.0); fr = [(float(q[0]), float(q[1]), 2.4) for q in (self.ort(self.s_B + d_) for d_ in np.arange(-13.0, 14.0, 2.5))]
        for ta_ in (321.9, 323.3, 324.7, 326.1):                                                     # freie Sicht von der Lupenkamera auf die Gruppe
            cl = self.hofcam(ta_); e_ = np.asarray(cl.eye, float); g_ = np.asarray(cl.target, float)
            fr += [(float(g_[0] + (e_[0] - g_[0]) * f_), float(g_[1] + (e_[1] - g_[1]) * f_), 2.2) for f_ in (0.3, 0.5, 0.7, 0.9, 1.05)]
        self.mg_B = Wt.menge_um((float(self.p_B[0]), float(self.p_B[1])), r_nah=14.0, r_frei=2.4, n_max=110, frei=tuple(fr))
        # Staub-Schwarm auf der Karte: Versatz (Grad) und Verzug je Punkt
        self.sw = r.normal(0, 1.0, (900, 2)); self.sw_lag = r.uniform(0.05, 1.3, 900); self.sw_r = r.uniform(0.3, 1.0, 900) ** 0.6

    # ---------------------------------------------------------------------------------------------------
    def ort(self, s):
        Q, S_ = self.Q, self.s; return np.array([np.interp(s, S_, Q[:, k]) for k in range(3)])

    def zfuss(self, x, y):
        """Standhoehe am Osttor: Weg – zwoelf Stufen – unterer Absatz – 60 Stufen an der Mauer – Absatz vor dem Tor – Hof (Masse wie stadt.py).
        Kurz vor jeder Setzstufe hebt sich der Fuss schon (kein Sprung von Stufe zu Stufe)."""
        E = self.Eo; u = (x - E.o[0]) * E.c + (y - E.o[1]) * E.s - self.xo; v = -(x - E.o[0]) * E.s + (y - E.o[1]) * E.c; ZT = self.ZT
        def stufe(weg_, tiefe, dz):                                                                # weg_ = Strecke vom oberen Ende der Treppe abwaerts
            i = math.floor(weg_ / tiefe); f = weg_ / tiefe - i; h = -dz * (i + 1)
            return h + (dz * (1 - ease(f / 0.32)) if f < 0.32 else 0.0)
        if v > 14.0: return HOF + 0.02
        if v > -0.4: return ZT
        if v > -5.6 and u >= -7.0: return ZT
        if v > -5.6 and u >= -37.0: return ZT + stufe(-7.0 - u, 0.5, 0.25)
        if v > -6.5 and -42.5 <= u < -37.0: return ZT - 15.0
        if -11.9 <= v <= -6.5 and -42.6 <= u <= -36.9: return ZT - 15.0 + stufe(-6.5 - v, 0.45, 0.225)
        return self.zweg(x, y)

    def zweg(self, x, y):
        """Hoehe, auf der man bei (x, y) steht: auf dem Wegband dessen Oberflaeche, sonst das Gelaende."""
        Pb, nb, za, zb = self.band; i = int(np.argmin(np.hypot(Pb[:, 0] - x, Pb[:, 1] - y))); j = min(max(i + (1 if i == 0 or (i < len(Pb) - 1 and np.hypot(*(Pb[i + 1] - (x, y))) < np.hypot(*(Pb[i - 1] - (x, y)))) else -1), 0), len(Pb) - 1)
        if j == i: return float(self.W.G.h(x, y))
        d = Pb[j] - Pb[i]; L = float(np.hypot(*d)); u = float(np.clip(np.dot(np.array([x, y]) - Pb[i], d) / L ** 2, 0, 1)); c = Pb[i] + d * u; n = nb[i] + (nb[j] - nb[i]) * u; v = float(np.dot(np.array([x, y]) - c, n))
        if abs(v) > 2.5: return float(self.W.G.h(x, y))
        a = za[i] + (za[j] - za[i]) * u; b = zb[i] + (zb[j] - zb[i]) * u; return float(b + (a - b) * (v + 2.5) / 5.0)

    def gruppe_s(self, ta):
        """Bogenlaenge der Spitze (Jesus). Gestern: Bethanien -> Kamm (297,6) -> Hang (299,0), von da an im echten Schritt des Esels. Heute morgen:
        im Zeitraffer die Stufen hinauf und durchs Tor (320,5), durch den Hof bis in den Suedhof (321,6), von da an im Schritt (1,3 m/s)."""
        if ta < 316.5:
            if ta >= 299.0: return self.s_E0 + V_ZUG * (ta - 299.0)
            return float(np.interp(ta, [295.0, 295.6, 297.6, 299.0], [0.0, 0.0, self.s_kamm, self.s_E0]))
        return float(np.interp(ta, [317.6, 319.2, 320.5, 320.56, 321.6, 331.6], [self.s_fuss - 22, self.s_fuss + 12, self.s_tor, self.s_hof, self.s_B, self.s_B + 13.0]))

    def hofcam(self, ta):
        """Lupenkamera im Suedhof: von Sueden auf die Gruppe (die Morgensonne kommt von rechts), dahinter Terrasse und Heiligtum."""
        # 5. Runde: die Lupenkamera STEHT (fester Ort, die Gruppe geht durchs Bild). Vorher fuhr und schwenkte sie mit – die schmalen Klotzfiguren
        # an der Schattenkante dahinter flimmerten dabei von Bild zu Bild (Rueckmeldung 5, 5:22).
        sg = self.gruppe_s(324.1); q = self.ort(sg - 2.6); v = self.ort(sg + 2.0) - self.ort(sg - 2.0); ang = math.atan2(v[1], v[0])
        return KG.lupencam((q[0], q[1], HOF), 90 - math.degrees(ang) + 180 - 96, 4.5, 15.5, 1.7, fov=30)

    def sonne(self, ta):
        """Sonnenstand: Morgen (wie die Welt) – gestern Nachmittag (295–316) – Morgen. None = Vorgabe der Welt."""
        u = ease(ramp(ta, 292.4, 295.4)) - ease(ramp(ta, 314.8, 317.6))
        if u <= 0: return None
        return (SONNE_M[0] + (SONNE_G[0] - SONNE_M[0]) * u, SONNE_M[1] + (SONNE_G[1] - SONNE_M[1]) * u + 4.0 * math.sin(math.pi * u))

    def schatten_fuer(self, son):
        """Schattenkarte fuer den eigenen Sonnenstand: groesseres Gebiet als die Vorgabe der Welt (bis Bethanien) – sonst entstehen oestlich des
        Oelbergs, ausserhalb der Karte, breite Streifen. Zurueck am Morgen (son None) wird einmal die Karte der Welt wiederhergestellt."""
        Wt = self.W; R = self.R
        if son is None:
            if getattr(self, "_eig", None) is not None: KG.licht(R); Wt.schatten(True); self._eig = None
            return
        KG.licht(R, sonne=son); d = np.array(R.env["sunDir"], float); e = getattr(self, "_eig", None)
        if e is None or float(d @ e) / (np.linalg.norm(d) * np.linalg.norm(e)) < 0.99985:
            R.sonne(Wt.S.netze(), (450.0, -100.0, 30.0), 1950.0, 8192, 1.0); self._eig = d
        Wt._sch = dict(volk=True, dir=d)                                                             # Welt.bild rechnet dann nicht selbst neu

    def stand(self, s, lat, zf):
        q = self.ort(s); w = self.ort(s + 0.6) - self.ort(s - 0.6); a = math.atan2(w[1], w[0]); x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat; return x, y, zf(x, y), a

    def zug(self, s0, zf, reitet, hell_, heller=1.0, sonne=SONNE_M, sichtbar=None):
        """Der Zug: jede Figur einzeln auf dem Weg (Hoehe zf(x, y)), Schrittphase aus dem Weg. reitet: Jesus auf dem Esel, ein Juenger fuehrt am Strick,
        zwei gehen voran, neun folgen, dahinter Pilger; sonst (im Hof) Jesus zu Fuss und die Zwoelf dahinter. Weiche Schlagschatten am Boden."""
        R = self.R; L = [("J", 0.0, 0.0, 0)]
        if reitet: L += [("F", FUEHRER[0], FUEHRER[1], 0)] + [("j", o_, l_, i) for i, (o_, l_) in enumerate(VORN + HINTEN)] + [("p", o_, l_, i) for i, (o_, l_) in enumerate(VOLK_H)]
        else: L += [("j", o_, l_, i) for i, (o_, l_) in enumerate(HINTEN + [(8.7, 0.95), (9.1, -0.55), (10.2, 0.25)])]
        O = [(k, i, s0 - o_, *self.stand(s0 - o_, l_, zf)) for (k, o_, l_, i) in L]
        if sichtbar is not None: O = [o_ for o_ in O if sichtbar(o_[2])]
        az, el = sonne; sx, sy = -math.sin(math.radians(az)), -math.cos(math.radians(az)); ln = min(1.7 / math.tan(math.radians(max(el, 12.0))), 4.5); wa = math.atan2(sy, sx)   # Schatten faellt von der Sonne weg
        F = [(x + sx * ln * 0.42, y + sy * ln * 0.42, z, 0.30 + ln * 0.46, 0.30, wa) for (k, i, s_, x, y, z, a) in O]
        if reitet and O and O[0][0] == "J": k, i, s_, x, y, z, a = O[0]; F[0] = (x + sx * ln * 0.5, y + sy * ln * 0.5, z, 0.55 + ln * 0.5, 0.50, wa)
        hell_(1.0); innen.schatten(R, None, F, 0.30, hub=0.07, ringe=12); hell_(heller); kinn = hand = None
        for (k, i, s_, x, y, z, a) in O:
            if k == "J":
                if reitet: kinn = self.g_reit.draw(x, y, z, a, s_)
                else: self.g_jesus.draw(x, y, z, a, s_)
            elif k == "F": hand = self.g_fuehr.draw(x, y, z, a, s_ + 0.5)
            elif k == "j": self.g_j[i % 6].draw(x, y, z, a, s_ + 0.37 * i)
            else: self.g_p[i % 3].draw(x, y, z, a, s_ + 0.53 * i)
        if kinn is not None and hand is not None:                                                    # Fuehrstrick vom Halfter zur Hand
            d = hand - kinn; n = np.array([-d[1], d[0], 0.0]); n /= max(np.linalg.norm(n), 1e-6); M = np.eye(4); M[:3, 0] = d; M[:3, 1] = n; M[:3, 2] = (0, 0, 0.11); M[:3, 3] = kinn; R.draw(self.m_seil, M=M)
        hell_(1.0)

    def volk_zeichnen(self, ta, t, hell_, heller=1.0):
        """Das Volk am Weg (ab 305,3: 'the crowd got the message'): waechst gestaffelt heran, die mit Zweigen winken; Maentel und Zweige erscheinen
        abschnittsweise vor dem Zug (ab 306,7)."""
        R = self.R; a0 = ramp(ta, 305.3, 305.5) * (1 - ramp(ta, 315.2, 316.2))
        if a0 <= 0: return
        hell_(heller); NW = self.NW; sA = self.s_A
        for k, m in enumerate(self.m_tuch):
            a = ramp(ta, 306.7 + 0.55 * k, 307.4 + 0.55 * k) * a0
            if a > 0: R.draw(m, alpha=a)
        for (art, nr, x, y, z, ang, sj, r1, r2) in self.volk:
            t0 = 305.3 + 1.1 * r1 + (0.9 if art == "l" else 0.0) + 0.012 * max(0.0, sj - sA); gr = ease(ramp(ta, t0, t0 + 0.45)) * (1 - ramp(ta, 315.2, 316.2))
            if gr <= 0.01: continue
            M = innen.place(x, y, z, ang, gr)
            if art == "w": R.draw(self.m_wink[nr][int((t * (1.05 + 0.3 * r2) + r2) % 1.0 * NW) % NW], M=M)
            elif art == "l": R.draw(self.m_leger[nr], M=M)
            else: R.draw(self.m_steh[nr], M=M)
        hell_(1.0)

    def einzug(self, ta, t, hell_, heller=1.0):
        self.volk_zeichnen(ta, t, hell_, heller); self.zug(self.gruppe_s(ta), self.zweg, True, hell_, heller, self.sonne(ta) or SONNE_M)

    SHOTS = [(299.0, 300.9, (80, 70), (7.0, 6.6), (6, 6), 1.20, 30, 0.8),            # von links, fast im Profil: er reitet
             (300.5, 305.7, (221, 216), (11.5, 9.5), (11, 10), 2.3, 32, 1.2),        # von hinten rechts: vor ihnen die Stadt und der Tempel
             (305.3, 309.2, (146, 126), (10.5, 9.0), (15, 13), 1.4, 32, 1.0),         # von hinten links: der Weg vor ihm, Volk, Maentel und Zweige
             (308.8, 314.6, (58, 40), (7.2, 6.0), (7, 6), 1.25, 30, 0.5)]             # von vorn links: nah an Jesus, hinter ihm die Winkenden
    def einzug_lupe(self, ta, t):
        """Lupe des Einzugs: vier Einstellungen, weich ueberblendet (0,4 s). Winkel = Standort der Kamera um die Gruppe, von der Gehrichtung aus nach links."""
        sE = self.gruppe_s(ta); out = None; son = self.sonne(ta); kw = dict(sonne=son, himmel_=False) if son is not None else {}
        for k, (t0, t1, th, di, el, hoch, fov, vor) in enumerate(self.SHOTS):
            if not (t0 <= ta < t1): continue
            u = ease((ta - t0) / (t1 - t0)); q = self.ort(sE + vor); w = self.ort(sE + vor + 1) - self.ort(sE + vor - 1); aw = math.degrees(math.atan2(w[1], w[0])); th_ = th[0] + (th[1] - th[0]) * u
            cam = KG.lupencam((q[0], q[1], self.zweg(q[0], q[1])), 90 - aw + 180 - th_, el[0] + (el[1] - el[0]) * u, di[0] + (di[1] - di[0]) * u, hoch, fov=fov)
            im = self.W.lupenbild(cam, t, extra=lambda hell_: self.einzug(ta, t, hell_, 1.12), wege=False, **kw)
            if out is None: out = im
            else: out = Image.blend(out, im, ease(ramp(ta, t0, self.SHOTS[k - 1][1])))
        return ImageEnhance.Brightness(out).enhance(1.12) if out is not None else None

    def reise(self, ta):
        T = [k[0] for k in REISE]; i = int(np.clip(np.searchsorted(T, ta, "right") - 1, 0, len(T) - 2)); u = ease(ramp(ta, T[i], T[i + 1]))
        return (REISE[i][1] + (REISE[i + 1][1] - REISE[i][1]) * u, REISE[i][2] + (REISE[i + 1][2] - REISE[i][2]) * u)

    def landkarte(self, o, ta):
        ka = 1.0 - ramp(ta, 286.5, 287.6)
        if ka <= 0: return 0.0
        v = _mix(V0, V1, ease(ramp(ta, 255.3, 257.0))); v = _mix(v, V2, ease(ramp(ta, 278.1, 280.3))); v = _mix(v, V3, ease(ramp(ta, 283.0, 285.4)))
        im, px = self.W.karte.bild(*v); QS_ = drei.QS; us = ease(ramp(ta, 249.6, 251.4)); im0 = im.copy() if us < 1 else None; dr = ImageDraw.Draw(im)   # k03 endet mit dem groben See: weich umblenden
        for A in self.W.karte.seen:                                                                   # groben See der Kuestendatei uebermalen, eigenen Umriss zeichnen, Jordan neu
            if abs(A[:, 0].mean() - 35.59) < 0.12 and abs(A[:, 1].mean() - 32.80) < 0.15: dr.polygon([tuple(c * QS_ for c in px(*q)) for q in A], fill=(34, 42, 58), outline=(34, 42, 58), width=3 * QS_)
        for A in self.W.karte.fluss:
            k = (A[:, 0] > 35.3) & (A[:, 0] < 35.9) & (A[:, 1] > 32.55) & (A[:, 1] < 33.05) & ~((A[:, 1] > 32.71) & (A[:, 1] < 32.885))
            for teil in (k & (A[:, 1] >= 32.8), k & (A[:, 1] < 32.8)):
                if teil.sum() > 1: dr.line([tuple(c * QS_ for c in px(*q)) for q in A[teil]], fill=(70, 100, 142), width=max(2, int(1.6 * QS_)))
        Sg = KG.glatt(np.array(SEE + SEE[:1]), 2); dr.polygon([tuple(c * QS_ for c in px(*q)) for q in Sg], fill=(9, 14, 25), outline=(104, 122, 152))
        if im0 is not None: im = Image.blend(im0, im, us)
        im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        nah = ramp(ta, 255.6, 257.0) * (1 - ramp(ta, 278.1, 279.4)); weit = 1 - nah; sued = ramp(ta, 283.4, 285.2); QS = drei.QS
        def name(lo, la, s, a, col=TEXT, size=22, seite="r", r=4.5, dy=-12, dx=12, sp=2.0):
            q = px(lo, la); o.dot(q, r, col, a * ka); o.text((q[0] + (dx if seite == "r" else -dx), q[1] + dy), s, "Inter-Bold.otf", size, col, a * ka, "l" if seite == "r" else "r", sp)
        # Namen der Landschaft
        q = px(35.38, 33.03); o.text(q, "GALILEE", "Inter-Bold.otf", 40, TEXT, ka * ramp(ta, 249.9, 250.5) * weit * (1 - ramp(ta, 281.5, 283.0)), "m", 10.0)
        q = px(35.07, 32.98); o.text(q, "GALILEE", "Inter-Bold.otf", 34, TEXT_DIM, ka * nah * 0.9, "m", 12.0)
        q = px(35.59, 32.80); o.text(q, "SEA OF", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0); o.text((q[0], q[1] + 20), "GALILEE", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0)
        q = px(35.60, 32.30); o.text(q, "JORDAN", "Inter-Medium.otf", 16, (120, 150, 195), ka * ramp(ta, 279.6, 280.4) * (1 - sued), "l", 2.0)
        q = px(35.42, 31.50); o.text(q, "DEAD SEA", "Inter-Medium.otf", 15, (120, 150, 195), ka * weit * (1 - nah) * (1 - sued) * (1 - ramp(ta, 254.5, 255.5) * (1 - ramp(ta, 279.6, 280.4))), "r", 2.0)
        q = px(35.0, 31.62); o.text(q, "JUDAEA", "Inter-Bold.otf", 30, TEXT_DIM, ka * ramp(ta, 279.6, 280.4) * (1 - sued) * 0.9, "m", 10.0)
        # 100 km: Jerusalem – Nazareth (Luftlinie ~ 103 km)
        a = pulse(ta, 251.3, 256.0, 0.2, 0.8)
        if a > 0:
            A_, B_ = px(*J), px(*NAZ); KG.strich(o, [A_, B_], ease(ramp(ta, 251.4, 252.8)), AMBER, 3.0, a * ka, luecke=7)
            m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a2 = a * ka * ramp(ta, 252.3, 252.8); o.plate((m[0] + 22, m[1] - 26, m[0] + 196, m[1] + 26), 0.9 * a2); o.text((m[0] + 38, m[1] - 17), "≈ 100 KM", "Inter-Bold.otf", 28, AMBER, a2, "l", 1.5, shadow=False)
        name(*J, "JERUSALEM", (1 - nah), AMBER, 26, r=6, seite="l" if sued > 0.5 else "r", dy=-30, dx=14, sp=2.5)   # wie das letzte Bild von k03
        name(*NAZ, "NAZARETH", ramp(ta, 254.8, 255.2) * (1 - ramp(ta, 281.5, 283.0)), TEXT, 24 + 4 * nah, seite="l", r=5.5)
        for i, (s, lo, la, se) in enumerate(DOERFER): name(lo, la, s, nah * ramp(ta, 256.4 + 0.15 * i, 257.0 + 0.15 * i) * 0.85, TEXT_DIM, 17, seite=se, r=3.2, dy=-10)
        # Schwarm: erst Dutzende, dann Tausende
        b = np.array(px(*self.reise(ta))); ab = ramp(ta, 254.9, 255.3) * (1 - ramp(ta, 279.0, 280.4))
        n = int(np.interp(ta, [260.8, 261.6, 263.6, 265.6, 270.5], [0, 14, 60, 420, 900])); aS = ka * (1 - ramp(ta, 278.3, 279.8))
        if n > 0 and aS > 0:
            rad = np.interp(ta, [260.8, 263.6, 265.6, 270.5], [10, 16, 34, 58]); lay = o._layer(); d = ImageDraw.Draw(lay); c = (*AMBER, int(215 * aS))
            for i in range(n):
                q = px(*self.reise(ta - self.sw_lag[i])); x = (q[0] + self.sw[i, 0] * rad * self.sw_r[i] * 0.55) * QS; y = (q[1] + self.sw[i, 1] * rad * self.sw_r[i] * 0.55) * QS; rr = 1.9 * QS
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=c)
            o.im.alpha_composite(lay)
        # der Weg nach Sueden: Jordantal – Jericho (282,4) – Bethanien (286,4)
        a = ka * ramp(ta, 280.6, 281.0)
        if a > 0:
            Pp = KG.glatt([px(*q) for q in SUED]); e = KG.strich(o, Pp, ease(ramp(ta, 281.0, 282.4)), BT, 4.0, a)
            P2 = KG.glatt([px(*q) for q in [JER, (35.40, 31.83), (35.32, 31.79), BET]]); e2 = KG.strich(o, P2, ease(ramp(ta, 285.6, 286.4)), BT, 4.0, a)
            b = np.array(e2 or e or b); ab = max(ab, a)
            name(*JER, "JERICHO", ramp(ta, 282.3, 282.6), TEXT, 26, r=5.5)
            a2 = a * pulse(ta, 283.3, 286.6, 0.2, 0.3)
            if a2 > 0:
                A_, B_ = px(*JER), px(*J); KG.strich(o, [A_, B_], ease(ramp(ta, 283.4, 284.3)), AMBER, 3.0, a2, luecke=7); m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a3 = a2 * ramp(ta, 283.9, 284.3)
                o.plate((m[0] - 80, m[1] - 70, m[0] + 80, m[1] - 22), 0.9 * a3); o.text((m[0], m[1] - 62), "≈ 25 KM", "Inter-Bold.otf", 26, AMBER, a3, "m", 1.5, shadow=False)
            name(*BET, "BETHANY", ramp(ta, 285.7, 286.0), TEXT, 24, r=5.0, dy=10)
        if ab > 0:
            o.dot(tuple(b), 13 + 3 * math.sin(ta * 5), BT, ab * ka * 0.25); o.dot(tuple(b), 8.0, BT, ab * ka, outline=(240, 246, 255))
            a = ka * pulse(ta, 258.5, 267.6, 0.3, 0.5)
            if a > 0:
                o.line([(b[0] - 8, b[1] - 10), (b[0] - 60, b[1] - 64)], BT, 2.0, a * 0.9); w = 318
                o.plate((b[0] - 60 - w, b[1] - 90, b[0] - 60, b[1] - 38), 0.9 * a); o.text((b[0] - 60 - w + 18, b[1] - 81), "JESUS OF NAZARETH", "Inter-Bold.otf", 26, BT, a, "l", 1.5, shadow=False)
            a = ka * pulse(ta, 276.6, 279.0, 0.3, 0.5)                                               # "... wanted to make him king"
            if a > 0: o.plate((b[0] - 62, b[1] - 128, b[0] + 62, b[1] - 80), 0.9 * a); o.text((b[0], b[1] - 119), "KING?", "Inter-Bold.otf", 26, AMBER, a, "m", 3.0, shadow=False)
        a = ka * pulse(ta, 270.2, 278.2, 0.3, 0.5); KG.tafel(o, "5,000", "followed him out into the wilderness", a, gross=56)
        KG.quelle(o, "AS TOLD IN THE GOSPELS  ·  MARK 6  ·  JOHN 6" if ta < 276.4 else "JOHN 6:15", a)
        return ka

    def kamera(self, ta):
        g0 = self.ort(self.s_A + 4.0); g1 = self.ort(self.s_A + 11.0)
        if ta >= 325.5: return drei.Cam(SCHLUSS[:3], *SCHLUSS[3:])                                   # 5. Runde: die letzten 0,8 s steht die Kamera
        if ta > 322.6: u = (ta - 322.6) / 2.9; ta = 322.6 + 2.9 * (u + u * u - u * u * u)             # weich auslaufen (Tempo 1 -> 0)
        return KG.fahrt([(249.2, (1180, -385, 0, 4000, 286, 60, 38)), (286.5, (1180, -385, 0, 4000, 286, 60, 38)), (290.8, (1800, -560, 0, 1700, 288, 40, 37)), (295.0, (2050, -660, -20, 1150, 290, 31, 36)),
                         (297.8, (1050, -80, 60, 1200, 284, 25, 34)), (300.8, (g0[0] - 22, g0[1] - 6, g0[2] + 4, 215, 267, 19, 34)), (305.6, (g0[0] - 20, g0[1] - 5, g0[2] + 4, 185, 265, 17.5, 34)), (311.6, (g1[0] - 16, g1[1] - 4, g1[2] + 4, 158, 263, 16, 34)),
                         (314.3, (270, 40, 22, 430, 271, 23, 36)), (316.5, (235, 0, 30, 400, 270, 27, 36)), (320.2, (190, -8, HOF, 340, 271, 36, 36)), (322.6, (172, -28, HOF, 302, 273, 45, 36)), (325.5, SCHLUSS), (326.3, SCHLUSS), (328.0, SCHLUSS)], ta)

    def frame(self, t):
        Wt = self.W; R = self.R; ta = A0 + t; cam = self.kamera(ta)
        sg = self.gruppe_s(ta); gp = self.ort(sg); v = self.ort(sg + 2.0) - self.ort(sg - 2.0); ang = math.atan2(v[1], v[0]); son = self.sonne(ta); skw = dict(sonne=son, himmel_=False) if son is not None else {}
        L1 = L2 = L3 = None; imhof = ta >= 320.9; zhof = lambda x, y: HOF + 0.03; self.schatten_fuer(son)
        aK = 1.0 - ramp(ta, 255.4, 256.2)                                                            # Kaiphas zu Hause: bei 249,2 s voll da (k03 endet damit)
        if aK > 0: L3 = self.heim.bild(ta)
        aE = pulse(ta, 299.0, 313.1, 0.5, 0.6)                                                       # Einzug: Esel, Juenger, Volk, Maentel und Zweige
        if aE > 0: L2 = self.einzug_lupe(ta, t)
        aL = pulse(ta, 321.9, 326.1, 0.45, 0.35)                                                      # im Hof; im grossen Bild bleibt die Menge unveraendert (Kloetze), nur die Lupe zeigt die Nahen als Figuren
        if aL > 0:
            def ex(hell_): self.zug(sg, zhof, False, hell_, 1.35)
            L1 = ImageEnhance.Brightness(Wt.lupenbild(self.hofcam(ta), t, extra=ex, menge=self.mg_B, wege=False)).enhance(1.15)
        sold = max(pulse(ta, 312.3, 316.6, 0.5, 1.2), 0.0)
        d = float(np.linalg.norm(cam.eye - gp)); aN = (1.0 - ramp(d, 300.0, 470.0)) if 298.0 < ta < 316.4 else 0.0    # nah am Zug: Figuren statt Marken
        hell = Wt.bild(cam, t, sold=sold, wege=1.0 - pulse(ta, 298.4, 314.4, 1.4, 1.6), **skw)
        if ta > 286.0: self.markt.draw(hell, 1.0, 1.0, 0.0)
        a = pulse(ta, 292.6, 296.0, 0.3, 0.8)
        if a > 0: Wt.marke(self.grab, 9.0, BERN, emis=a)
        # 3 km: Bethanien – Tempel
        a = pulse(ta, 287.5, 294.6, 0.3, 0.8); R.line(self.l_3km, BERN, 2.2, a, emis=2.0, dash=45.0, to=ease(ramp(ta, 287.7, 288.9)), depth="vorn", vor=0.3)
        # der Weg: die blaue Linie laeuft dem Zug voraus bis an die Treppe am Tor (313,0) – der Zug selbst geht im echten Schritt
        sl = max(sg, float(np.interp(ta, [299.0, 305.6, 313.0], [self.s_E0, self.s_A + 0.42 * (self.s_fuss - self.s_A), self.s_fuss]))) if ta < 316.5 else self.s_fuss
        a = pulse(ta, 295.0, 314.6, 0.6, 1.0); R.line(self.l_str, KG.BLAU, 2.4, a * (0.55 - 0.2 * aN), emis=1.8, depth="vorn", vor=0.05, to=float(np.clip(sl / self.s_fuss, 0, 1)))
        # die Menge saeumt den Weg (305,6–312): Lichter gehen auf, wo die Linie hinkommt; am Ort der Lupe stehen stattdessen die Figuren
        aC = pulse(ta, 305.0, 314.8, 0.3, 1.2)
        if aC > 0:
            vorn = sl + 110 + 300 * ramp(ta, 305.6, 308.0); k = self.mg_s < vorn; gr = np.clip((vorn - self.mg_s) / 60, 0, 1) * max(d, 330.0) * 0.0042 * (1.0 - 0.6 * aN)
            self.menge.draw(self.mg[k], gr[k] * 0.8, BERN, emis=0.5 * aC)
        if aN > 0.02 and ta < 316.4: self.einzug(ta, t, hell, 1.0)
        if imhof and ta >= 321.55: self.zug(sg, zhof, False, hell, 1.3, sichtbar=lambda s_: s_ > self.s_hof + 0.5)
        # Jesus (gross, blau) und zwoelf dahinter als Marken – aus der Ferne; nah am Zug treten die Figuren an ihre Stelle
        aG = max(pulse(ta, 294.8, 314.6, 0.4, 1.2), ramp(ta, 317.5, 318.1)) * (1.0 - 0.999 * aN)
        if aG > 0.002:
            ab = max(1.6, d * 0.011); echt = ramp(ta, 320.7, 321.7) if ta > 316.5 else 0.0; ab = ab + (1.0 - ab) * echt; P = [gp + np.array([0, 0, 0.4])]; Gr = [max(2.2, d * 0.0105) * (1 - 0.35 * echt)]
            for i in range(12):
                si = max(0.0, sg - ab * (1.4 + 0.75 * i)); q = self.ort(si); w = self.ort(si + 1.0) - q; n = np.array([-w[1], w[0]]) / max(1e-6, math.hypot(w[0], w[1])); imtor = self.s_tor - 0.5 < si < self.s_hof + 0.5
                P.append(q + np.array([*(n * ab * 0.42 * (1 if i % 2 else -1)), 0.3])); Gr.append(0.0 if imtor else max(1.2, d * 0.0058) * (1 - 0.35 * echt))
            if self.s_tor - 0.5 < sg < self.s_hof + 0.5: Gr[0] = 0.0
            self.pk.draw(np.array(P), np.array(Gr) * aG, KG.BLAU, emis=0.3)
        a = pulse(ta, 320.0, 326.3, 0.5, 0.1); R.line(Wt.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        Wt.schluss(cam, t)

        o = Overlay(cam); kp = Wt.kp
        b3 = (self.bet[0], self.bet[1], self.bet[2] + 12)
        KG.schild(o, b3, "BETHANY", pulse(ta, 287.2, 298.0, 0.4, 0.6), dx=-90, dy=-110, size=30, sub="≈ 3 KM" if ta >= 288.6 else None)
        KG.schild(o, (60.0, 0.0, HOF + 70), "THE TEMPLE", pulse(ta, 287.6, 296.0, 0.4, 0.6), dx=-80, dy=-90, size=24, fill=AMBER)
        KG.schild(o, (1000.0, -40.0, 92.0), "MOUNT OF OLIVES", pulse(ta, 296.4, 300.2, 0.4, 0.6), dx=-100, dy=100, size=26)
        KG.schild(o, self.grab, "THE TOMB", pulse(ta, 292.8, 296.0, 0.3, 0.6), dx=110, dy=-60, size=24, fill=AMBER)
        KG.quelle(o, "JOHN 11", pulse(ta, 290.6, 295.0, 0.3, 0.4))
        if ta < 315:
            KG.schild(o, tuple(gp + np.array([0, 0, 2.6 + d * 0.012 * (1 - aN)])), "JESUS", pulse(ta, 297.9, 312.6, 0.4, 0.6), dx=-150, dy=-110, size=28, fill=BT, dot=False)
        KG.quelle(o, "ZECHARIAH 9:9", pulse(ta, 302.2, 305.4, 0.3, 0.3))
        KG.quelle(o, "MARK 11  ·  JOHN 12", pulse(ta, 305.6, 314.6, 0.3, 0.5))
        KG.schild(o, self.tor3, "EAST GATE", pulse(ta, 318.3, 321.6, 0.4, 0.5), dx=-60, dy=-120, size=24, sub="gate assumed")
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 320.0, 326.3, 0.4, 0.2), dx=-250, dy=90, size=26, fill=AMBER, dot=False)
        if L1 is not None: KG.lupe(o, L1, (1430, 690), 235, o.cam.px(tuple(gp + np.array([0, 0, 2.0]))), col=BT, titel="JESUS AND THE TWELVE", seite="u", ein=ease(aL))
        if L2 is not None:
            KG.lupe(o, L2, (1545, 690), 262, o.cam.px(tuple(gp + np.array([0, 0, 1.6]))), col=BT, titel="THE ENTRY", seite="u", ein=ease(aE))
        self.landkarte(o, ta)
        if L3 is not None: K3.Zuhause.zeige(o, L3, aK)
        gestern = 295.0 <= ta < 317.4
        KG.uhr(o, 0 if gestern else 1, ramp(ta, 250.3, 251.0), marke=(5, "PASSOVER", 1.0))   # k03 endet ohne Uhr
        if gestern: o.text((KG.UX0 - 14, KG.UY + 46), "YESTERDAY", "Inter-Bold.otf", 16, AMBER, ramp(ta, 295.0, 295.4), "l", 1.5, shadow=False)
        elif ta >= 317.4: o.text((KG.UX0 + KG.UDX, KG.UY + 46), "THIS MORNING", "Inter-Bold.otf", 16, AMBER, ramp(ta, 317.4, 317.8), "m", 1.5, shadow=False)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=1.0)

if __name__ == "__main__": run(Szene())
