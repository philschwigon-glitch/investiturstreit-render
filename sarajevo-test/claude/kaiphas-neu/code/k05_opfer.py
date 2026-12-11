"""k05 – Eine Pilgerfamilie, das Opfer, das Heiligtum (5:26,3–7:34,1). Drehbuch Nr. 14–16: eine Familie in der Menge (Lupen im vollen Hof),
Karte mit dem Pilgerweg, Wechsler, Laemmerpferch, Tauben, der Tempel als Ringe (Schranke mit Warntafel aus Stein, Frauenhof, Altar),
das Allerheiligste (Grundriss auf Schwarz; Kaiphas geht im Modell durch die Tuer), Schnittbild "zwischen dem Volk und seinem Gott".
3. Runde (quellen/rueckmeldung-3.md): keine gelbe Punktmarke, nichts steht in Tischen oder Stufen.
5. Runde (quellen/rueckmeldung-5.md): Die Szene BEGINNT mit einem Schnitt nah bei der Familie (Blick nach Osten, den Gehenden ins Gesicht; Menschen gegen die
Morgensonne aufgehellt) und faehrt dann hinaus; der Wechsel auf die alte Kamerabahn liegt unter der deckenden Landkarte (335,3). Kaeufer zwischen Staenden und
Pferchen (k03_einsatz.marktvolk; am Stand Figuren, sonst Kloetze; ab 430 s die Kloetze von k03/k06). Ab 451,5 s (unter dem Schnittbild) ist alles Eigene aus,
das Schlussbild ist bildgleich zum Anfang von k06. Text ausgeduennt (Unterzeilen der Lupen und Tafeln). Annahme: Aussehen/Zusammensetzung der Familie frei.
Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json). Wochenuhr: in der Opfer-Szene aus (Entscheidung des Nutzers), ab 7:00 wieder an.
python3 code/k05_opfer.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]Nachbesserung 5. Runde (Anfangsbild): Familie dicht nebeneinander und im Schritt (Vater mit Wanderstab und Buendel, Mutter fuehrt das kleine Kind
an der Hand, das groessere aussen); KEIN Lamm am Anfang – laut Sprecher kauft die Familie es erst am Stand (368 s). Kamera schraeg von vorn auf der
Sonnenseite, geht mit und faehrt ohne Sprung in die alte Totale. Umstehende gemischt (leute_typen/leute_netz: Grueppchen, Blickrichtungen,
Bartfarben, Koerbe, wenige Schafe), Mitgehende/Entgegenkommende mit echten Schritten; Rand der Figurenzone laeuft von 24 bis 40 m aus.
"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM, QS
import stadt, innen
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante
import k_gemein as KG
try: import k03_einsatz as K3                                                # Marktvolk (5. Runde): Kaeufer zwischen Staenden und Pferchen
except Exception: K3 = None

A0, A1 = 326.3, 454.1
BERN = (1.0, 0.72, 0.27)
ZF = HOF + 3.0; ZA = ZF + 3.75; ZH = ZA + 3.15; XN, XE = 81.4, 152.3; Y0 = 135 * ELLE / 2; XV = XN - 76 * ELLE

def ell(g, p, r, col):
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 14, 8), innen.tr(*p) @ innen.sc(*r))

_LAMM = None
def lamm(g, x, y, ang=0.0):
    """Lamm aus der Grundlage (KG.schaf)."""
    global _LAMM
    if _LAMM is None: _LAMM = KG.schaf(lamm=True)
    innen.put(g, _LAMM, x, y, 0.0, ang)


HOLZ = (0.42, 0.29, 0.18); GOLDT = (0.83, 0.62, 0.22)
_T = Rahmen((0, 0), TA)
def TI(x, y):
    """Welt -> Tempelkoordinaten."""
    return x * _T.c + y * _T.s, -x * _T.s + y * _T.c

def zT(x, y):
    """Bodenhoehe im inneren Bezirk (Tempelkoordinaten) nach stadt.py Runde 4 – Stufen als Stufen, damit niemand durch eine Stufe geht."""
    if XV - 1 < x <= XV + 5.6 and abs(y) < 20: return ZA + 3.16 / 12 * sum(x < XV + 5.6 - 0.467 * i for i in range(12))      # 12 Stufen des Heiligtums
    if x <= XN + 3.2 and abs(y) <= Y0: return ZA                                                                           # Priesterhof / Hof Israels / Durchfahrt Nikanortor
    if x <= XE + 5.1 and abs(y) <= Y0:                                                                                     # Frauenhof, 15 Rundstufen vor dem Nikanortor
        r = math.hypot(x - (XN + 3.2), y); return ZF + 0.25 * sum(r < 13.0 - 0.4 * i for i in range(15))
    d = max(x - 163.0, -27.0 - x, abs(y) - 46.0)                                                                           # Chel: Terrasse, ringsum 12 Stufen (0,5 x 0,25 m)
    if d <= 0: return HOF + 3.0
    if d < 5.5: return HOF + 3.0 - 0.25 * (int(d / 0.5) + 1)
    return HOF

def pfad(pts, schritt=0.2, rund=True):
    """Weltpunkte (x, y) -> dichter Weg (n, 3) mit der Bodenhoehe aus zT."""
    L = np.array([(float(q[0]), float(q[1])) for q in pts]); L = KG.glatt(L, 3) if (rund and len(L) > 2) else L; P, u = KG.weg(L, schritt)
    return np.array([[x, y, zT(*TI(x, y))] for x, y in P])

def waage(g, x, y, z):
    m = (0.62, 0.50, 0.26); innen.limb(g, (x, y, z), (x, y, z + 0.42), 0.012, 0.012, m, 6); innen.limb(g, (x - 0.20, y, z + 0.40), (x + 0.20, y, z + 0.40), 0.009, 0.009, m, 6)
    for sx in (-1, 1):
        innen.limb(g, (x + sx * 0.20, y, z + 0.40), (x + sx * 0.20, y, z + 0.17), 0.004, 0.004, m, 4); ell(g, (x + sx * 0.20, y, z + 0.16), (0.075, 0.075, 0.012), m)
    ell(g, (x, y, z + 0.005), (0.07, 0.07, 0.012), m)

_TAUBE = None
def taube(g, x, y, z, an):
    global _TAUBE
    if _TAUBE is None: _TAUBE = KG.taube(gross=1.15, col=(0.93, 0.93, 0.91))
    innen.put(g, _TAUBE, x, y, z, an)

def kaefig(g, cx, cy, z, r):
    """Taubenkaefig 0,8 x 0,56 x 0,44 m aus Staeben, zwei Tauben darin."""
    st = (0.55, 0.42, 0.26); innen.rbox(g, (cx - 0.42, cy - 0.30, z), (cx + 0.42, cy + 0.30, z + 0.04), HOLZ, 0.01); innen.rbox(g, (cx - 0.42, cy - 0.30, z + 0.44), (cx + 0.42, cy + 0.30, z + 0.48), (0.52, 0.38, 0.22), 0.01)
    for u in np.linspace(-0.40, 0.40, 9):
        for py in (-0.28, 0.28): innen.limb(g, (cx + u, cy + py, z + 0.04), (cx + u, cy + py, z + 0.44), 0.008, 0.008, st, 5)
    for u in np.linspace(-0.28, 0.28, 5)[1:-1]:
        for px in (-0.40, 0.40): innen.limb(g, (cx + px, cy + u, z + 0.04), (cx + px, cy + u, z + 0.44), 0.008, 0.008, st, 5)
    taube(g, cx - 0.16, cy + 0.02, z + 0.05, r.uniform(0, 6.3)); taube(g, cx + 0.17, cy - 0.04, z + 0.05, r.uniform(0, 6.3))

# Lage am Stand (lokal: +x entlang der Koenigshalle nach Osten, +y nach Norden in den Hof; die Halle liegt bei -y)
PEN = (-8.6, -1.2, -4.4, 2.0); DOVE = (5.6, 0.3); GRP_T = (-0.1, 1.55); GRP_P = (-6.3, 3.75)
def stand_netz():
    """Unser Stand im Hof vor den Marktreihen: Wechslertisch (Wechsler DAHINTER, Waage und Muenzen darauf), Pferch mit Laemmern, Taubenkaefige."""
    g = Geo(); r = np.random.default_rng(5)
    innen.rbox(g, (-0.95, -0.42, 0.72), (0.95, 0.42, 0.79), HOLZ, 0.02)
    for px in (-0.85, 0.85):
        for py in (-0.34, 0.34): innen.limb(g, (px, py, 0.0), (px, py, 0.72), 0.035, 0.035, tuple(c * 0.8 for c in HOLZ), 8)
    for i in range(26):                                                              # links fremdes Geld (Bronze, gemischt), rechts tyrisches Silber in Stapeln
        ell(g, (r.uniform(-0.80, -0.30), r.uniform(-0.30, 0.30), 0.80), (0.035, 0.035, 0.012), (0.66, 0.46, 0.22) if i % 3 else (0.80, 0.66, 0.30))
    for i in range(5):
        for k in range(2 + i % 3): ell(g, (0.26 + 0.13 * i, 0.10 + 0.07 * (i % 2), 0.80 + 0.022 * k), (0.045, 0.045, 0.012), (0.84, 0.85, 0.88))
    innen.rbox(g, (0.40, -0.34, 0.79), (0.72, -0.12, 0.93), (0.30, 0.20, 0.12), 0.015); waage(g, -0.05, -0.05, 0.79)
    innen.put(g, KG.pilger_figur(4, 1.72), 0.0, -1.0, 0.0, math.pi / 2)                                                   # der Wechsler: 0,58 m hinter der Tischkante
    for dx, dy in ((-1.5, -1.3), (1.5, -1.3), (-1.5, 0.9), (1.5, 0.9)): innen.limb(g, (dx, dy, 0), (dx, dy, 2.5), 0.04, 0.04, tuple(c * 0.8 for c in HOLZ), 6)   # Sonnensegel
    innen.rbox(g, (-1.6, -1.4, 2.5), (1.6, 1.0, 2.56), (0.80, 0.74, 0.60), 0.02)
    x0, y0, x1, y1 = PEN                                                                                                  # Pferch: Pfosten und zwei Holme
    for (a_, b_) in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        for zz in (0.45, 0.85): innen.limb(g, (*a_, zz), (*b_, zz), 0.03, 0.03, HOLZ, 6)
        n = int(max(abs(b_[0] - a_[0]), abs(b_[1] - a_[1])) / 1.05) + 1
        for u in np.linspace(0, 1, n, endpoint=False): innen.limb(g, (a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, 0), (a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, 0.95), 0.04, 0.04, tuple(c * 0.85 for c in HOLZ), 6)
    for (lx, ly, an) in ((-7.9, -0.5, 0.4), (-7.2, 0.9, 2.2), (-6.6, -0.3, 4.9), (-6.0, 1.2, 1.2), (-5.4, 0.1, 3.4), (-7.9, 1.4, 5.6), (-5.1, -0.8, 2.7), (-6.9, -0.9, 0.9), (-5.0, 1.5, 4.2)): lamm(g, lx, ly, an)
    ell(g, (-8.0, 1.2, 0.10), (0.45, 0.35, 0.10), (0.72, 0.62, 0.36))                                                     # Heu
    innen.put(g, KG.pilger_figur(1, 1.70), x1 + 0.75, 0.2, 0.0, math.pi * 0.75)                                           # Haendler neben dem Pferch
    cx, cy = DOVE                                                                                                         # Tauben: Kaefige gestapelt auf einem Bock, daneben am Boden
    innen.rbox(g, (cx - 1.0, cy - 0.36, 0.52), (cx + 1.0, cy + 0.36, 0.58), HOLZ, 0.01)
    for px in (-0.9, 0.9):
        for py in (-0.28, 0.28): innen.limb(g, (cx + px, cy + py, 0.0), (cx + px, cy + py, 0.52), 0.03, 0.03, tuple(c * 0.8 for c in HOLZ), 8)
    for (dx, zz) in ((-0.48, 0.58), (0.48, 0.58), (-0.48, 1.07), (0.48, 1.07), (0.0, 1.56)): kaefig(g, cx + dx, cy, zz, r)
    kaefig(g, cx + 1.7, cy + 0.2, 0.0, r); kaefig(g, cx + 1.7, cy + 0.2, 0.49, r)
    innen.put(g, KG.pilger_figur(5, 1.66), cx - 0.2, cy - 1.0, 0.0, math.pi / 2)
    return g

FAM = ((0.30, -0.42), (0.20, 0.42), (0.58, -1.08), (0.28, 0.88))            # Vater, Mutter, grosses Kind aussen neben dem Vater, kleines Kind an der Hand der Mutter (lokal, +x = Gehrichtung)
def fleisch(g, p):
    """Was die Familie vom Opfer mitnimmt: flache Holzschale mit dem Fleisch, halb mit einem Leinentuch bedeckt (in den Haenden des Vaters)."""
    x, y, z = (float(v) for v in p); sch = Geo(); sch.revolve([(0.0, -0.045), (0.12, -0.04), (0.19, 0.0), (0.205, 0.03), (0.185, 0.03), (0.11, -0.01), (0.0, -0.015)], 16, (0.46, 0.32, 0.19)); innen.add(g, sch, innen.tr(x, y, z))
    for (dx, dy, rx_, ry_, rz_, c) in ((-0.045, 0.04, 0.10, 0.065, 0.055, (0.60, 0.25, 0.20)), (0.06, -0.03, 0.085, 0.07, 0.05, (0.66, 0.30, 0.24)), (0.0, -0.085, 0.07, 0.05, 0.045, (0.55, 0.22, 0.18)), (0.03, 0.09, 0.06, 0.05, 0.04, (0.70, 0.36, 0.28))):
        ell(g, (x + dx, y + dy, z + 0.035), (rx_, ry_, rz_), c)
    ell(g, (x - 0.07, y - 0.02, z + 0.06), (0.12, 0.15, 0.035), (0.90, 0.87, 0.78))                                      # Tuch

ERD = ((0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.50, 0.47, 0.50), (0.66, 0.42, 0.30), (0.58, 0.55, 0.42), (0.70, 0.58, 0.44), (0.88, 0.84, 0.76), (0.45, 0.36, 0.28), (0.62, 0.50, 0.46))
BAERTE = ((0.22, 0.17, 0.13), (0.36, 0.26, 0.17), (0.50, 0.42, 0.34), (0.72, 0.70, 0.66), (0.42, 0.26, 0.15), (0.30, 0.24, 0.20), None)

def familie(walk=None, vater=True, rest=True, traegt=False):
    """Vater (Wanderstab links, Buendel auf dem Ruecken), Mutter mit dem kleinen Kind an der Hand, das groessere Kind geht aussen neben dem Vater."""
    g = Geo(); ph = (lambda k: None if walk is None else (walk + 0.23 * k) % 1.0)
    sw = (lambda k, a=0.36: 0.0 if walk is None else a * math.sin(2 * math.pi * ph(k)))                               # Armschwung im Schritt
    if vater:
        if traegt: v = KG.pilger_figur(0, 1.74, walk=ph(0), haltend=True); fleisch(v, v.halt)
        else:
            v = KG.gewandfigur(1.74, ERD[0], bart=BAERTE[1], kopf=(0.86, 0.82, 0.74), guertel=(0.42, 0.30, 0.20), sandalen=(0.32, 0.22, 0.14), walk=ph(0), haltend="l", turn=0.22)
            h = v.halt; innen.limb(v, (h[0] + 0.03, h[1], 0.0), (h[0] - 0.02, h[1], 1.78), 0.016, 0.014, (0.40, 0.29, 0.17), 8)                         # Wanderstab
        ell(v, (-0.17, 0.0, 1.20), (0.12, 0.19, 0.17), (0.56, 0.46, 0.33)); innen.limb(v, (-0.12, 0.15, 1.12), (0.10, -0.14, 1.44), 0.018, 0.018, (0.40, 0.30, 0.20), 6)   # Buendel, Riemen schraeg ueber die Brust
        innen.put(g, v, *FAM[0])
    if rest:
        dy = FAM[3][1] - FAM[1][1]; hz = 0.70                                                                           # die Haende treffen sich zwischen Mutter und Kind
        innen.put(g, KG.gewandfigur(1.60, (0.66, 0.50, 0.44), kopf=(0.90, 0.86, 0.76), kopfart="tuch", bart=None, mantel=(0.52, 0.40, 0.36), sandalen=(0.32, 0.22, 0.14), walk=ph(1),
                                    arms=((0, 0), (0.08 - sw(1), 0.30)), reach=((0.06, dy / 2 - 0.02, hz), None), turn=0.30, nod=0.10), *FAM[1])
        innen.put(g, KG.gewandfigur(1.02, ERD[6], bart=None, haar=(0.24, 0.17, 0.11), walk=ph(3), arms=((0.08 + sw(3), 0.30), (0, 0)), reach=(None, (0.0, -dy / 2 + 0.02, hz)), turn=-0.25, nod=-0.12), *FAM[3])
        k = KG.gewandfigur(1.34, ERD[2], bart=None, haar=(0.20, 0.14, 0.10), guertel=(0.46, 0.34, 0.22), walk=ph(2), arms=((0.08 + sw(2, 0.45), 0.35), (0.08 - sw(2, 0.45), 0.35)), nod=-0.10)
        ell(k, (-0.13, 0.0, 0.95), (0.08, 0.12, 0.11), (0.60, 0.50, 0.36)); innen.put(g, k, *FAM[2])
    return g

def leute_typen():
    """Stehende Leute fuer das Nahbild: Maenner (Bartfarben, Kopfbedeckungen, Armhaltungen gemischt), Frauen, wenige Kinder; einige tragen Korb oder Krug."""
    def korb(f):
        h = f.halt; k = Geo(); k.revolve([(0.0, -0.10), (0.13, -0.10), (0.19, 0.06), (0.17, 0.06), (0.0, 0.0)], 12, (0.62, 0.48, 0.28)); innen.add(f, k, innen.tr(h[0] + 0.05, h[1], h[2] + 0.02)); return f
    M = []; F = []; K = []
    arme = (None, None, ((0.10, 0.90), (0.10, 0.90)), ((0.30, 1.25), (0.05, 0.30)), None, ((0.05, 0.30), (0.45, 1.35)), None, ((0.15, 1.10), (0.15, 1.10)))
    kopf = (None, (0.86, 0.82, 0.74), (0.80, 0.74, 0.62), None, (0.90, 0.88, 0.82), (0.60, 0.50, 0.40), None, (0.74, 0.70, 0.62))
    for i in range(10):
        kw = dict(bart=BAERTE[i % len(BAERTE)], kopf=kopf[i % 8], kopfart=("tuch" if i % 4 == 2 else "bund"), turn=(-0.5, 0.0, 0.35, 0.0, -0.25, 0.55, 0.0, 0.2, -0.4, 0.0)[i], nod=(0.0, 0.08, 0.0, -0.06, 0.12, 0.0, 0.0, 0.05, 0.0, -0.05)[i])
        if i % 3 == 0: kw["ueberwurf"] = ERD[(i + 4) % len(ERD)]
        if i == 7: M.append(korb(KG.gewandfigur(1.62 + 0.014 * i, ERD[i], haltend=True, **kw)))
        else: M.append(KG.gewandfigur(1.62 + 0.014 * i, ERD[i], arms=arme[i % 8], **kw))
    for i in range(6):
        c = ERD[(i * 3 + 1) % len(ERD)]; kw = dict(kopf=tuple(min(1.0, x * (1.12 if i % 2 else 0.86)) for x in c), kopfart="tuch", bart=None, mantel=tuple(x * (0.8 if i % 2 else 1.08) for x in ERD[(i + 5) % len(ERD)]), turn=(0.4, 0.0, -0.45, 0.0, 0.25, -0.2)[i])
        F.append(korb(KG.gewandfigur(1.56 + 0.012 * i, c, haltend=True, **kw)) if i == 3 else KG.gewandfigur(1.54 + 0.014 * i, c, arms=arme[(i + 2) % 8], **kw))
    for i in range(3): K.append(KG.gewandfigur((1.08, 1.30, 1.20)[i], ERD[(i * 4 + 1) % len(ERD)], bart=None, haar=(0.22, 0.16, 0.11), turn=(0.3, -0.3, 0.0)[i], nod=-0.1))
    return M, F, K

def leute_netz(xy, z, blick, r, typen, tiere=0.0, teile=None):
    """Gemischte Menge an den Orten xy: Gruppen, die einander zugewandt stehen, viele schauen zu blick (Punkt oder Winkel), der Rest irgendwohin; wenige Schafe."""
    M, F, K = typen; g = Geo(); n = len(xy); w = np.zeros(n); frei = np.ones(n, bool)
    for i in r.permutation(n):
        if not frei[i]: continue
        frei[i] = False; q = r.random()
        wb = (blick if np.isscalar(blick) else math.atan2(blick[1] - xy[i, 1], blick[0] - xy[i, 0]))
        if q < 0.42:                                                                                                  # Grueppchen: zwei bis vier, einander zugewandt
            dd = np.hypot(xy[:, 0] - xy[i, 0], xy[:, 1] - xy[i, 1]); nb = [j for j in np.argsort(dd)[1:4] if frei[j] and dd[j] < 1.9][:int(r.integers(1, 4))]
            if nb:
                grp = [i] + nb; c = xy[grp].mean(0)
                for j in grp: frei[j] = False; w[j] = math.atan2(c[1] - xy[j, 1], c[0] - xy[j, 0]) + r.normal(0, 0.25)
                continue
        w[i] = wb + r.normal(0, 0.45) if q < 0.80 else r.uniform(0, 2 * math.pi)
    G = [Geo() for _ in range(teile or 1)]
    for i in range(n):
        g = G[i % len(G)]; q = r.random(); L = K if q < 0.07 else (F if q < 0.40 else M); innen.put(g, L[int(r.integers(0, len(L)))], float(xy[i, 0]), float(xy[i, 1]), z, float(w[i]))
        if tiere and r.random() < tiere:
            sx, sy = xy[i, 0] + 0.75 * math.cos(w[i] + 1.2), xy[i, 1] + 0.75 * math.sin(w[i] + 1.2); dd = np.hypot(xy[:, 0] - sx, xy[:, 1] - sy); dd[i] = 9
            if dd.min() > 0.85: innen.put(g, KG.schaf(lamm=bool(r.random() < 0.4)), float(sx), float(sy), z, float(w[i] + r.normal(0, 0.5)))
    return G if teile else G[0]

BLUT = (0.30, 0.035, 0.035)                                                # dunkles Rot, zurueckhaltend (Flaeche in der Schale, kurzer Guss)

def priester(bart=(0.30, 0.26, 0.22), **kw):
    """Diensttuender Priester: weisses Leinen, weisser Kopfbund, bunte Schaerpe (2. Mose 28,40; Farben der Schaerpe nach Josephus, Ant. 3.154)."""
    return KG.gewandfigur(1.72, (0.95, 0.94, 0.89), kopf=(0.97, 0.96, 0.93), bart=bart, guertel=(0.36, 0.28, 0.60), **kw)

GRIECH = ["ΜΗΘΕΝΑ ΑΛΛΟΓΕΝΗ ΕΙΣΠΟ", "ΡΕΥΕΣΘΑΙ ΕΝΤΟΣ ΤΟΥ ΠΕ", "ΡΙ ΤΟ ΙΕΡΟΝ ΤΡΥΦΑΚΤΟΥ ΚΑΙ", "ΠΕΡΙΒΟΛΟΥ ΟΣ Δ ΑΝ ΛΗ", "ΦΘΗ ΕΑΥΤΩΙ ΑΙΤΙΟΣ ΕΣ", "ΤΑΙ ΔΙΑ ΤΟ ΕΞΑΚΟΛΟΥ", "ΘΕΙΝ ΘΑΝΑΤΟΝ"]
def tafelbild():
    """Die Warninschrift (Fund 1871, Istanbul): Kalksteinplatte ~86 x 57 cm, sieben Zeilen griechische Grossbuchstaben, rot ausgelegt."""
    w, h = 1290, 855; r = np.random.default_rng(3); a = np.clip(np.array([205, 196, 172])[None, None] + r.normal(0, 5, (h, w, 1)) + r.normal(0, 2.5, (h, w, 3)), 0, 255).astype(np.uint8)
    im = Image.fromarray(a, "RGB"); d = ImageDraw.Draw(im); from PIL import ImageFont
    f = drei.font("Inter-Bold.otf", 80 / QS)
    for i, s in enumerate(GRIECH):
        L = f.getlength(s); sp = (w - 110 - L) / max(1, len(s) - 1) if i < 6 else 6.0; x = 55.0
        for c in s:
            d.text((x + 2, 42 + i * 112 + 2), c, font=f, fill=(232, 224, 204)); d.text((x, 42 + i * 112), c, font=f, fill=(142, 38, 28)); x += f.getlength(c) + sp
    d.rectangle([0, 0, w - 1, h - 1], outline=(150, 140, 118), width=8)
    return im

def perspektive(src, quad, size):
    """Bild src so verzerren, dass seine Ecken (ol, or, ur, ul) auf quad (Bildpunkte im Ziel der Groesse size) liegen. Rueckgabe RGBA."""
    w, h = src.size; S = [(0, 0), (w, 0), (w, h), (0, h)]; A = []; B = []
    for (x, y), (u, v) in zip(quad, S):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B += [u, v]
    c = np.linalg.solve(np.array(A, float), np.array(B, float))
    out = src.convert("RGBA").transform(size, Image.PERSPECTIVE, tuple(c), Image.BICUBIC); m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([tuple(q) for q in quad], fill=255); out.putalpha(m)
    return out

NHV = 0.3; NHF = 0.35                                                              # Nahbild: Menschen leicht aufgehellt (die Gesichter liegen im Schatten der Morgensonne)
class Szene:
    name = "k05"; DUR = A1 - A0; out = "k05_opfer.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S; T = self.T = Wt.T
        Eo, Lo = kante(SO, NO); Rs, Ls = kante(SW, SO); self.Rs = Rs; xo = Lo * 0.47
        P3 = lambda q, z: (float(q[0]), float(q[1]), z)
        # unser Stand: im Hof, 6 m noerdlich der Pferche des Marktes (dort stehen im Modell nur Leute)
        self.stand = st = P3(Rs.P(190.0, 66.0), HOF); self.Mst = innen.place(st[0], st[1], HOF + 0.03, Rs.a); self.m_stand = R.mesh(stand_netz())
        loc = self.loc = lambda x, y, z=0.0: tuple(float(v) for v in (self.Mst @ np.array([x, y, z, 1.0]))[:3])
        self.az_s = 180 - math.degrees(Rs.a); self.a_sued = Rs.a - math.pi / 2                                          # Blick nach Sueden (zur Halle) / Gehrichtung dorthin
        self.p_tisch = loc(0, 0); self.p_lamm = loc(-6.5, 0.4); self.p_taube = loc(DOVE[0] + 0.3, DOVE[1])
        # Wege der Familie (Ursprung der Gruppe; Vater vorn links). Stufen ueber zT.
        pa, pb = loc(17, 19), loc(9.5, 12); gt = loc(*GRP_T); gp = loc(*GRP_P)
        pa0 = tuple(np.array(pa) + 7.0 * (np.array(pa) - np.array(pb)) / np.linalg.norm(np.array(pa) - np.array(pb))); self.fa = 0.5 * (np.array([*pa[:2], HOF]) + np.array([*pb[:2], HOF]))
        self.wA = pfad([pa0, pb]); self.wB = pfad([pb, loc(4, 6), loc(GRP_T[0], 4.2), gt]); self.wD = pfad([gt, loc(-1.5, 4.4), loc(-5.0, 4.6), gp])
        self.frau = T.P(121.0, -7.0); self.vat = T.P(76.6, -0.6)
        self.wF = pfad([gp, loc(-6.3, 9), T.P(181, -60), T.P(179.5, -8), T.P(176, 0), T.P(150, 0), T.P(126, -2), self.frau, T.P(119.5, -7.0)])
        self.wG = pfad([T.P(119.5, -7.0), T.P(100, -1.2), T.P(86, -1.2), self.vat, T.P(76.0, -0.6)], rund=False); self.wI = self.wG[::-1].copy()
        self.wJ = pfad([T.P(119.5, -7.0), T.P(123, -3), T.P(133, 0), T.P(150, 0)])
        self.m_vg = [R.mesh(familie(k / 8.0, rest=False)) for k in range(8)]; self.m_rg = [R.mesh(familie(k / 8.0, vater=False)) for k in range(8)]
        self.m_vt = [R.mesh(familie(k / 8.0, rest=False, traegt=True)) for k in range(8)]; self.m_vts = R.mesh(familie(None, rest=False, traegt=True))
        self.m_lammg = [R.mesh(KG.schaf(walk=k / 8.0, lamm=True)) for k in range(8)]
        self.m_vs = R.mesh(familie(None, rest=False)); self.m_rs = R.mesh(familie(None, vater=False)); g = Geo(); lamm(g, 0, 0, 0); self.m_lamm = R.mesh(g)
        # Menge fuer die Lupen (und das Hauptbild): nahe Kloetze werden zu Figuren, Weg und Stand bleiben frei
        c = loc(-1.5, 1.2); cm = loc(4.5, 7.5); frei = tuple((*loc(x, y)[:2], r_) for x, y, r_ in ((0, 0.2, 3.1), (-6.5, 0.5, 3.7), (GRP_P[0], GRP_P[1] + 0.3, 2.0), (6.4, 0.2, 2.8), (-3, 4.5, 1.8))) + tuple((float(q[0]), float(q[1]), 1.9) for q in np.concatenate([self.wA[::8], self.wB[::8], self.wD[::8]]))
        self.mengeA = self.mengeS = Wt.menge_um(cm, r_nah=19.0, r_frei=0.0, blick=T.P(XV, 0), n_max=190, frei=frei)
        # 5. Runde: die Szene BEGINNT nah bei der Familie (Wunsch des Nutzers) – dort von Anfang an Figuren statt Kloetze, der Weg bleibt frei
        tt = np.linspace(326.3, 349.5, 233); vv = 0.657 + (1.0 - 0.657) * (1 - np.array([ease(ramp(x, 330.8, 333.8)) for x in tt])); ss = np.concatenate([[0], np.cumsum(0.5 * (vv[1:] + vv[:-1]) * np.diff(tt))]); self._uA = (tt, ss / ss[-1])
        self.az_n = (math.degrees(math.atan2(-(self.wA[12] - self.wA[0])[0], -(self.wA[12] - self.wA[0])[1])) - 47.0) % 360   # Nahkamera: schraeg von vorn auf der Sonnenseite (Morgensonne aus Osten: die Gesichter haben Seitenlicht)
        typen = self.typen = leute_typen(); rn = np.random.default_rng(55)
        gm = self.familie_ort(328.0)["g"]; RN = 40.0; self.mengeN = Wt.menge_um((float(gm[0]), float(gm[1])), r_nah=RN, r_frei=0.0, n_max=0, rand=0)             # nur zum Wegnehmen der Kloetze: die Nahen baut die Szene selbst (gemischt)
        v = np.asarray(Wt.S.volk)[:, :2]; dd = np.hypot(v[:, 0] - gm[0], v[:, 1] - gm[1]); ok = dd <= RN
        ax = self.wA[-1][:2] - self.wA[0][:2]; La = float(np.linalg.norm(ax)); ax = ax / La; nx = np.array([-ax[1], ax[0]]); self.gasse = (self.wA[0][:2].copy(), ax, nx, La)
        rel = v - self.wA[0][:2]; sa = rel @ ax; sn = rel @ nx; ok &= ~((np.abs(sn) < 3.3) & (sa > -14) & (sa < La + 5))                                  # die Gasse der Gehenden
        for ta_ in (326.3, 328.0, 329.6):                                                                               # zwischen Kamera und Familie steht niemand
            c_ = self.kamera(ta_); q_ = self.familie_ort(ta_)["g"][:2]; e_ = np.asarray(c_.eye)[:2]
            for u in np.linspace(0.0, 1.25, 8): ok &= np.hypot(v[:, 0] - (q_[0] + (e_[0] - q_[0]) * u), v[:, 1] - (q_[1] + (e_[1] - q_[1]) * u)) > 1.6 + 0.8 * u
        fig = ok & (rn.random(len(v)) < np.clip((RN - dd) / 16.0, 0, 1)); kl = ok & ~fig                                 # Rand weich: von 24 bis 40 m immer weniger Figuren, dazwischen Kloetze (kein Kreis)
        self.m_nah = [R.mesh(g_) for g_ in leute_netz(v[fig], HOF, T.P(XV, 0), rn, typen, tiere=0.035, teile=4)]; g = Geo(); stadt.figuren(g, v[kl, 0], v[kl, 1], np.full(int(kl.sum()), HOF), rn); self.m_nah_kl = R.mesh(g)
        # Mitgehende und Entgegenkommende in der Gasse (echte Schritte): (Art, Versatz laengs zur Familie bzw. Start, quer, Richtung)
        gt_ = [lambda ph: KG.gewandfigur(1.70, ERD[4], bart=BAERTE[2], kopf=(0.80, 0.74, 0.62), ueberwurf=ERD[8], walk=ph), lambda ph: KG.pilger_figur(2, 1.66, walk=ph, frau=True),
               lambda ph: KG.gewandfigur(1.66, ERD[5], bart=BAERTE[3], kopfart="tuch", kopf=(0.90, 0.88, 0.82), walk=ph), lambda ph: KG.gewandfigur(1.72, ERD[1], bart=BAERTE[4], walk=ph)]
        self.geh_n = [[R.mesh(f(k / 8.0)) for k in range(8)] for f in gt_]; self.m_schafg = [R.mesh(KG.schaf(walk=k / 8.0)) for k in range(8)]
        self.mitgeher = ((0, 5.2, 1.15, 1), (1, 6.0, 0.25, 1), (2, 10.5, -1.0, 1), (3, -4.6, -1.2, 1), (1, -8.0, 0.8, 1), (3, 15.0, 2.5, -1), (2, 24.0, -2.5, -1), (0, 33.0, 2.4, -1), (1, 34.2, 2.6, -1))
        # 5. Runde: Kaeufer zwischen Tischen, Kaefigen und Pferchen (dieselben Orte wie in k03/k06: K3.marktvolk). Nah am Stand Figuren, sonst Kloetze.
        self.m_mk_fern = self.m_mk_klotz = self.m_mk_fig = None
        if K3 is not None and hasattr(K3, "marktvolk"):
            xy, _art = K3.marktvolk(); dd = np.hypot(xy[:, 0] - st[0], xy[:, 1] - st[1]); nah_ = dd < 26.0; rr_ = np.random.default_rng(32)
            def kl(m):
                g = Geo(); stadt.figuren(g, xy[m, 0], xy[m, 1], np.full(int(m.sum()), HOF), rr_); return R.mesh(g)
            self.m_mk_fern = kl(~nah_); self.m_mk_klotz = kl(nah_) if nah_.any() else None
            g = leute_netz(xy[nah_], HOF, self.a_sued, rr_, typen)
            self.m_mk_fig = R.mesh(g) if nah_.any() else None
        self.mk3 = K3.Marktvolk(Wt) if (K3 is not None and hasattr(K3, "Marktvolk")) else None                  # dieselben Kloetze wie k03/k06 (ab 430 s, damit das Ende bildgleich zu k06 ist)
        self._mf = 1.0
        # Markt im Modell: Rahmen zum Aufleuchten (Wechslertische, Pferche, Taubenkaefige) + unser Stand
        def rahmen(x0, y0, x1, y1, z=HOF + 3.0, F=Rs): return R.lines(np.array([[*F.P(x, y), z] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))]))
        loR = Rahmen(st[:2], Rs.a)
        self.h_wechsel = [rahmen(32, 38.2, Ls - 32, 46.8), rahmen(-1.9, -1.7, 1.9, 1.3, HOF + 2.75, loR)]
        self.h_lamm = [rahmen(x0 - 0.8, 52.2, x0 + 9.8, 60.8, HOF + 1.4) for x0 in np.arange(52, Ls - 60, 31.0)] + [rahmen(PEN[0] - 0.5, PEN[1] - 0.5, PEN[2] + 0.5, PEN[3] + 0.5, HOF + 1.3, loR)]
        self.h_taube = [rahmen(x0 - 0.9, 48.8, x0 + 3.9, 51.9, HOF + 1.6) for x0 in np.arange(40, Ls - 50, 31.0)] + [rahmen(DOVE[0] - 1.4, DOVE[1] - 0.8, DOVE[0] + 2.5, DOVE[1] + 0.9, HOF + 2.3, loR)]
        # die Ringe: aeusserer Hof, Schranke (Soreg), Frauenhof, Priesterhof mit Altar
        ring = lambda x0, y0, x1, y1, z: np.array([[*T.P(x, y), z] for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0))])
        B = 30 * ELLE + 1.2; aus = []
        for a_, b_ in [(SW, SO), (SO, NO), (NO, NW), (NW, SW)]:
            Rk, L = kante(a_, b_); off = 39.5 if a_ == SW else B; aus.append([*Rk.P(off if a_ != SW else B, off), HOF + 0.6]); aus.append([*Rk.P(L - B, off), HOF + 0.6])
        aus.append(aus[0]); self.l_hof = R.lines(np.array(aus))
        self.l_soreg = R.lines(ring(-36, -55, 172, 55, HOF + 1.3)); self.l_frau = R.lines(ring(XN + 1.8, -Y0 - 1.8, XE + 1.8, Y0 + 1.8, ZF + 15.6))
        self.l_prie = R.lines(ring(-16.8 - 1.8, -Y0 - 1.8, XN - 1.8, Y0 + 1.8, ZA + 15.6))
        hw = 16 * ELLE + 0.6; ax = XN - 38 * ELLE; self.l_altar = R.lines(ring(ax - hw, -hw, ax + hw, hw, ZA + 1.0)); self.ax = ax
        self.l_heil = R.lines(ring(XN - 176 * ELLE - 0.8, -50 * ELLE - 0.8, XV + 0.8, 50 * ELLE + 0.8, ZH + 100 * ELLE + 1.9)); self.p_isr = P3(T.P(XN - 2.5, 9.0), ZA + 12)
        self.p_soreg = P3(T.P(172, -30), HOF + 1.2); self.p_frau = P3(T.P(117, 0), ZF + 2); self.p_alt = (*Wt.altar[:2], ZA + 6)
        self.p_hof = P3(T.P(150, -95), HOF + 1); self.p_markt = loc(9, 15, 1.0); self.p_front = P3(T.P(XV, 0), ZH + 30 * ELLE)
        # Schranke: Pfeiler mit Warntafeln (Josephus: "in gleichen Abstaenden"); die Tafel fuer die Lupe steht bei y = -6
        g = Geo(); ST = (0.80, 0.76, 0.66); self.ty = -6.0
        for yy in (-46, -26, -6, 14, 34):
            T.kiste(g, 171.45, yy - 0.62, HOF, 172.18, yy + 0.62, HOF + 1.50, ST); T.kiste(g, 171.38, yy - 0.70, HOF + 1.50, 172.25, yy + 0.70, HOF + 1.62, tuple(c * 0.95 for c in ST))
            T.kiste(g, 172.18, yy - 0.43, HOF + 0.80, 172.23, yy + 0.43, HOF + 1.37, (0.80, 0.765, 0.675))
        for (lx, ly, an, i) in ((173.25, -7.3, 2.75, 2), (173.45, -4.8, 3.55, 3), (174.6, -8.3, 2.9, 1)): innen.put(g, KG.pilger_figur(i, 1.70, frau=(i == 1)), *T.P(lx, ly), HOF + 0.02, TA + an)   # drei lesen die Tafel
        q = T.P(175.0, self.ty); self.mengeI = Wt.menge_um((float(q[0]), float(q[1]), HOF), r_nah=13.0, r_frei=0.0, blick=T.P(172.2, self.ty), n_max=40, frei=((float(q[0]), float(q[1]), 4.2), (*map(float, T.P(178.5, self.ty)), 3.0)))
        self.m_schranke = R.mesh(g); self.p_tafel = P3(T.P(172.23, self.ty), HOF + 1.085); self.tafel_im = tafelbild(); self.tafel_dunkel = self.tafel_im.point(lambda v: int(v * 0.86))
        self.tafel_ecken = [P3(T.P(172.235, self.ty + sy * 0.43), HOF + 1.085 + sz * 0.285) for sy, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]      # von Osten gesehen: links = Sueden
        # Leute im Frauenhof (im Modell leer), Priester am Altar
        g = Geo(); r = np.random.default_rng(12); F = [KG.pilger_figur(i, 1.60 + 0.03 * i, frau=(i % 2 == 0), kind=(i == 5)) for i in range(6)]; n = 0
        while n < 110:
            x, y = r.uniform(86, 149), r.uniform(-33, 33)
            if abs(y) < 4.2 or (abs(y) > 13 and (x < 106 or x > 129.5)) or math.hypot(x - (XN + 3.2), y) < 15 or (110 < x < 139 and -11.5 < y < 4.2): continue
            innen.put(g, F[n % 6], *T.P(x, y), ZF + 0.02, TA + math.pi + r.normal(0, 0.5)); n += 1
        self.m_frauenhof = R.mesh(g)
        g = Geo(); self.pr1 = T.P(73.4, -0.6)
        innen.put(g, priester(), *self.pr1, ZA + 0.02, TA); innen.put(g, priester((0.55, 0.53, 0.50)), *T.P(72.3, -3.4), ZA + 0.02, TA + 0.3); innen.put(g, priester(), *T.P(72.6, 2.0), ZA + 0.02, TA - 0.25)
        for (x, y, an) in ((ax + 6.5, 16.6, 1.6), (ax - 1.0, 16.6, 1.5), (ax + 2.5, -27.0, 1.2), (ax - 12.5, 3.0, 0.0)): innen.put(g, priester(), *T.P(x, y), ZA + 0.02, TA + an)
        # 6. Runde (Mischna Pesachim 5,6): die Priester stehen in einer Reihe und reichen die Schalen weiter; der letzte, dem Altar am naechsten, giesst
        # das Blut an den Sockel (nicht ins Feuer). Der vorderste (pr2) und sein Nachbar werden je Bild gebaut (giessen()); der dritte steht mit voller Schale.
        self.pr2 = T.P(ax + 9.25, 5.2); self.pr3 = T.P(ax + 9.25, 6.45); pb_ = priester(reach=((0.36, 0.13, 1.06), (0.36, -0.13, 1.06)), nod=0.2); ell(pb_, (0.36, 0.0, 1.08), (0.13, 0.13, 0.055), GOLDT)
        ell(pb_, (0.36, 0.0, 1.118), (0.105, 0.105, 0.012), BLUT); innen.put(g, pb_, *T.P(ax + 9.25, 7.7), ZA + 0.02, TA + math.pi)
        gs_ = Geo(); ell(gs_, (0, 0, 0), (0.13, 0.13, 0.055), GOLDT); self.m_schale = R.mesh(gs_); gs_ = Geo(); ell(gs_, (0, 0, 0.038), (0.105, 0.105, 0.012), BLUT); self.m_blutsp = R.mesh(gs_)
        gs_ = Geo(); gs_.box((-0.5, -0.5, 0.0), (0.5, 0.5, 1.0), BLUT); self.m_strahl = R.mesh(gs_); gs_ = Geo(); ell(gs_, (0, 0, 0), (1.0, 1.0, 0.02), tuple(c * 0.8 for c in BLUT)); self.m_fleck = R.mesh(gs_); self._gz = (None, [])    # Priester mit der Schale am Altar
        self.m_priester = R.mesh(g); self.altar_bau()
        # Heiligtum: dunkles Inneres vor dem Vorhang, zwei goldene Tuerfluegel, Kaiphas davor
        zt_ = zT(XV + 1.2, 0)                                                                                         # die Stufe unter der Tuer (die Fluegel reichen bis auf sie hinab)
        g = Geo(); T.kiste(g, XV + 1.01, -5 * ELLE, zt_, XV + 1.09, 5 * ELLE, ZH + 20 * ELLE, (0.035, 0.028, 0.022)); self.m_innen = R.mesh(g)
        g = Geo(); wl = 5 * ELLE; hl = 20 * ELLE + (ZH - zt_); innen.rbox(g, (0, -0.06, 0), (wl - 0.02, 0.06, hl), GOLDT, 0.02)
        for k in range(4): innen.rbox(g, (0.22, -0.085, 0.35 + k * hl / 4), (wl - 0.24, 0.085, (k + 1) * hl / 4 - 0.25), tuple(c * 0.86 for c in GOLDT), 0.03)
        self.m_tuer = R.mesh(g); self.hs = P3(T.P(XV + 1.17, -wl), zt_); self.hn = P3(T.P(XV + 1.17, wl), zt_)
        def kai_schale(ph):                                                                                             # 6. Runde (3. Mose 16,14-15): er traegt die Schale mit dem Blut des Opfers hinein
            f_ = KG.kaiphas_figur(walk=ph, haltend=True); h_ = np.asarray(f_.halt, float); ell(f_, (h_[0], h_[1], h_[2] + 0.02), (0.13, 0.13, 0.055), GOLDT); ell(f_, (h_[0], h_[1], h_[2] + 0.058), (0.105, 0.105, 0.012), BLUT); return f_
        self.geh_k = KG.Geher(Wt, kai_schale); self.wK = np.array([[*T.P(x, 0), zT(x, 0) + 0.02] for x in np.arange(XV + 4.9, XV + 0.75, -0.1)])
        self.p_kai = P3(T.P(XV + 4.9, 0), zT(XV + 4.9, 0))
        # Stroeme: von den Toren zum Altarhof und zurueck
        self.strom = KG.Punkte(Wt, 900)
        self.wege = [KG.weg([P3(Eo.P(xo, 19.5), HOF), P3(T.P(178, 6), HOF), P3(T.P(165, 2), HOF + 2.9), P3(T.P(152, 2), ZF), P3(T.P(98, 2), ZF), P3(T.P(80, 2), ZA)], 2.0),
                     KG.weg([P3(Rs.P(100, 42), HOF), P3(Rs.P(110, 90), HOF), P3(T.P(178, -62), HOF), P3(T.P(178, -3), HOF), P3(T.P(165, -3), HOF + 2.9), P3(T.P(152, -3), ZF), P3(T.P(98, -3), ZF), P3(T.P(80, -3), ZA)], 2.0),
                     KG.weg([P3(T.P(-80, 130), HOF), P3(T.P(100, 110), HOF), P3(T.P(178, 62), HOF), P3(T.P(178, 5), HOF), P3(T.P(165, 4), HOF + 2.9), P3(T.P(152, 4), ZF), P3(T.P(98, 4), ZF), P3(T.P(80, 4), ZA)], 2.0)]
        self.s_ph = np.random.default_rng(8).random(900)
        self.schnitt_im = None

    # ---------------------------------------------------------------------------------------------------
    def altar_bau(self):
        """Der Brandopferaltar aus der Naehe (Lupe UND Hauptbild): vier Hoerner, Holzstoss, Priester oben am Feuer, einer geht mit Holz die
        Rampe hinauf, einer wartet an ihrem Fuss. Feuer und Rauch: feuer(). Masse nach Mischna Middot 3 (wie im Modell)."""
        R = self.R; T = self.T; ax = self.ax; E = ELLE; g = Geo(); ST = (0.86, 0.84, 0.78)
        for sx in (-1, 1):
            for sy in (-1, 1):                                                                                           # Hoerner: nach oben verjuengte Eckaufsaetze
                x, y = T.P(ax + sx * 14 * E, sy * 14 * E); xo, yo = T.P(ax + sx * (14 * E + 0.16), sy * (14 * E + 0.16))
                innen.limb(g, (x, y, ZA + 5.25), (xo, yo, ZA + 6.05), 0.40, 0.21, ST, 10); innen.limb(g, (xo, yo, ZA + 6.05), (xo, yo, ZA + 6.45), 0.21, 0.07, ST, 10)
        r = np.random.default_rng(31)
        for i in range(16):                                                                                              # Scheite auf dem Holzstoss
            a = r.uniform(0, math.pi); cx, cy = r.uniform(-2.3, 2.3), r.uniform(-2.3, 2.3); L = r.uniform(1.0, 1.7); p0 = T.P(ax + cx - math.cos(a) * L, cy - math.sin(a) * L); p1 = T.P(ax + cx + math.cos(a) * L, cy + math.sin(a) * L)
            innen.limb(g, (*p0, ZA + 5.26 + 0.05 * (i % 3)), (*p1, ZA + 5.30 + 0.05 * (i % 3)), 0.11, 0.10, (0.30, 0.20, 0.12) if i % 2 else (0.20, 0.14, 0.10), 6)
        innen.put(g, priester(arms=((0.9, 0.5), (0.3, 0.2)), nod=0.2), *T.P(ax + 5.4, -3.6), ZA + 4.77, TA + math.pi - 0.5)                      # oben am Feuer
        innen.put(g, priester((0.55, 0.53, 0.50)), *T.P(ax - 5.6, 4.6), ZA + 4.77, TA - 0.6)
        innen.put(g, priester((0.55, 0.53, 0.50)), *T.P(ax + 11.5, -12.0), ZA + 0.02, TA + 2.6)                                                 # an der Suedostecke
        self.m_altar_nah = R.mesh(g)
        def holztraeger(ph):
            f = priester(walk=ph, haltend=True); h = np.asarray(f.halt, float)
            for k, dz in enumerate((0.0, 0.085, 0.0)): innen.limb(f, (h[0] + 0.02 + 0.07 * (k == 1), h[1] - 0.42, h[2] + dz), (h[0] + 0.02 + 0.07 * (k == 1), h[1] + 0.42, h[2] + dz + 0.01), 0.048, 0.044, (0.36, 0.25, 0.15), 6)
            return f
        self.geh_p = KG.Geher(self.W, holztraeger, n=8)
        fl = Geo(); fl.revolve([(0.0, 0.0), (0.42, 0.10), (0.50, 0.30), (0.36, 0.58), (0.16, 0.84), (0.0, 1.0)], 10, (1.0, 0.50, 0.10)); self.m_fl1 = R.mesh(fl)
        fl = Geo(); fl.revolve([(0.0, 0.0), (0.30, 0.10), (0.34, 0.30), (0.22, 0.58), (0.09, 0.84), (0.0, 1.0)], 10, (1.0, 0.86, 0.42)); self.m_fl2 = R.mesh(fl)
        self.m_puff = R.mesh(Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.57), 0.0, 12, 8)); self.fl_r = np.random.default_rng(9).random((9, 4))

    def giessen(self, ta):
        """Zwei Priester am Fuss des Altars (Ostseite), jedes Bild neu gebaut – gleitende Bewegung: der hintere reicht die volle Schale nach links
        weiter (400,9-401,6), der vordere nimmt sie, beugt sich vor und giesst sie an den Sockel (402,3-403,2: 'pour it out at the altar'),
        richtet sich wieder auf. Kurzer dunkler Guss, kein Spritzen; am Sockel bleibt ein kleiner dunkler Fleck."""
        R = self.R
        if self._gz[0] != ta:
            for m in self._gz[1]:
                vbo = R._vbo.pop(id(m[0]), None); m[0].release()
                if vbo is not None: vbo.release()
            def sp(K, t_): ts = t_ + np.array([-0.12, -0.06, 0.0, 0.06, 0.12]); V = np.array([k[1] for k in K], float); return np.array([np.interp(ts, [k[0] for k in K], V[:, j]).mean() for j in range(V.shape[1])])
            #        Schalenmitte x, y, z | Neigung des Koerpers | Nicken | Kopfdrehung | Kippen der Schale | Haende an der Schale (0..1)
            HB = (0.36, 0.0, 1.08, 0.0, 0.20, 0.0, 0.0, 1.0); GB = (0.22, 0.625, 1.10, 0.0, 0.10, 0.55, 0.0, 1.0); RB = (0.10, 0.0, 0.78, 0.0, 0.05, 0.0, 0.0, 0.0)
            B = sp([(390.0, HB), (400.9, HB), (401.55, GB), (401.75, GB), (402.5, RB), (460.0, RB)], ta)
            RC = (0.10, 0.0, 0.78, 0.0, 0.05, 0.0, 0.0, 0.0); NC = (0.22, -0.625, 1.10, 0.0, 0.10, -0.55, 0.0, 1.0); HC = (0.36, 0.0, 1.08, 0.0, 0.20, 0.0, 0.0, 1.0)
            PC = (0.62, 0.0, 0.74, 0.42, 0.42, 0.0, 1.25, 1.0); P0 = (0.56, 0.0, 0.84, 0.30, 0.35, 0.0, 0.0, 1.0)
            C = sp([(390.0, RC), (400.9, RC), (401.55, NC), (401.75, NC), (402.3, HC), (402.5, P0), (402.8, PC), (403.2, PC), (403.55, P0), (404.1, HC), (460.0, HC)], ta)
            def fig(h):
                w = h[7]; hl = np.array([0.09, 0.24, 0.76]) * (1 - w) + np.array([h[0], h[1] + 0.13, h[2] - 0.02]) * w; hr = np.array([0.09, -0.24, 0.76]) * (1 - w) + np.array([h[0], h[1] - 0.13, h[2] - 0.02]) * w
                return priester(reach=(tuple(hl), tuple(hr)), lean=float(h[3]), nod=float(h[4]), turn=float(h[5]))
            mB = R.mesh(fig(B)); mC = R.mesh(fig(C)); MB = innen.place(*self.pr3, ZA + 0.02, TA + math.pi); MC = innen.place(*self.pr2, ZA + 0.02, TA + math.pi)
            h, M = (B, MB) if ta < 401.65 else (C, MC); Ms = M @ innen.tr(h[0], h[1], h[2]) @ innen.ry(float(h[6]))                    # die Schale: erst in den Haenden des hinteren, dann des vorderen
            self._gz = (ta, [mB, mC], MB, MC, Ms, C)
        _, (mB, mC), MB, MC, Ms, C = self._gz
        R.draw(mB, M=MB); R.draw(mC, M=MC); R.draw(self.m_schale, M=Ms)
        voll = 1.0 - ramp(ta, 402.7, 403.1)
        if voll > 0.02: R.draw(self.m_blutsp, M=Ms @ innen.sc(voll ** 0.5, voll ** 0.5, 1.0))
        lip = (Ms @ np.array([0.125, 0.0, 0.0, 1.0]))[:3]; a = ramp(ta, 402.62, 402.78); b = ramp(ta, 403.02, 403.2); zb = ZA + 0.03                          # Guss: faellt von der Lippe der Schale, reisst oben ab
        if a > 0 and b < 1: z1 = lip[2] - (lip[2] - zb) * b; z0 = lip[2] - (lip[2] - zb) * a; R.draw(self.m_strahl, M=innen.tr(lip[0], lip[1], z0) @ innen.sc(0.017, 0.017, max(z1 - z0, 1e-3)))
        f = ease(ramp(ta, 402.75, 403.4))
        if f > 0: lp = (innen.place(*self.pr2, ZA + 0.02, TA + math.pi) @ np.array([0.80, 0.0, 0.0, 1.0]))[:3]; R.draw(self.m_fleck, M=innen.tr(lp[0], lp[1], ZA + 0.025) @ innen.sc(0.26 * f, 0.20 * f, 1.0))

    def rampe(self, ta):
        """Der Priester mit dem Holz auf der Rampe (Sueden -> Altarhoehe): Ort, Winkel, Strecke, steht."""
        y0, y1 = -23.0, -9.2; u = ramp(ta, 398.6, 408.6); y = y0 + (y1 - y0) * u; z = ZA + 4.75 * float(np.clip((-14 * ELLE - 16.8 - y) / -16.8, 0, 1))
        return (*self.T.P(self.ax - 1.2, y), z + 0.02), TA + math.pi / 2, (y - y0) * 1.04, not (0 < u < 1)

    def feuer(self, ta, rauch=False):
        """Flammen auf dem Altar (flackern), in der Lupe dazu Rauchballen."""
        R = self.R; T = self.T
        for i, (a, b, c, e) in enumerate(self.fl_r):
            x, y = T.P(self.ax + (a - 0.5) * 3.4, (b - 0.5) * 3.4); w = 0.5 + 0.5 * math.sin(ta * (5.0 + 4.0 * c) + 6.28 * e); w2 = 0.5 + 0.5 * math.sin(ta * (8.0 + 3.0 * a) + 6.28 * b)
            h = 1.3 + 1.5 * c + 0.7 * w; rr = 0.75 + 0.5 * e + 0.12 * w2
            R.draw(self.m_fl1, M=innen.tr(x, y, ZA + 5.45) @ innen.sc(rr, rr, h), emis=3.2); R.draw(self.m_fl2, M=innen.tr(x, y, ZA + 5.5) @ innen.sc(rr * 0.9, rr * 0.9, h * 0.72), emis=4.0)
        if rauch:
            for i in range(14):
                u = ((ta * 0.16 + i / 14.0) % 1.0); x, y = T.P(self.ax + 0.9 * math.sin(i * 2.4) + 1.5 * u * math.sin(i * 1.7 + ta * 0.3), 0.9 * math.cos(i * 1.3) + 1.2 * u); rr = 1.0 + 3.4 * u
                R.draw(self.m_puff, M=innen.tr(x, y, ZA + 7.6 + 17.0 * u) @ innen.sc(rr, rr, rr * 0.8), alpha=0.30 * (1 - u) * min(1.0, u * 8))

    def kai(self, ta):
        """EINE Bahn fuer Kaiphas im Modell und die Marke im Grundriss: (Strecke im Modell in m, Ort im Grundriss in Ellen ab der Front,
        Oeffnung der Tuer 0..1). Er erreicht die Tuer (Modell: 3,75 m; Grundriss: Elle 11) im selben Augenblick (444,9)."""
        u = ramp(ta, 441.9, 444.9); f = u * u * (2 - u); v = ramp(ta, 444.9, 448.2); a = 0.42; g = a * v + (3 - 2 * a) * v * v + (a - 2) * v ** 3
        return 3.75 * f, -8.0 + 19.0 * f + 50.0 * g, ease(ramp(ta, 441.0, 442.6))

    def u_A(self, ta):
        """Anteil des ersten Wegs: im Nahbild am Anfang zuegiger Schritt (1,0 m/s), danach ruhiger (damit die Zeiten am Stand bleiben)."""
        return float(np.interp(ta, self._uA[0], self._uA[1]))

    def familie_ort(self, ta):
        """-> dict: g (Ort der Gruppe), ang, s (Strecke fuer die Schrittphase), geht; Vater getrennt: v, vang, vs, vgeht; lamm (Ort, Winkel) oder None."""
        def auf(Wp, u):
            L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Wp[:, :2], axis=0), axis=1))]); s = float(np.clip(u, 0, 1)) * L[-1]; q, an = KG.auf_weg(Wp, s)
            i = int(np.clip(np.searchsorted(L, s, "right") - 1, 0, len(Wp) - 2)); q = np.array([q[0], q[1], max(Wp[i][2], Wp[i + 1][2]) if 0 < u < 1 else q[2]]); return q, an, s
        d = dict(v=None, lamm=None, geht=False, vgeht=False, vs=0.0)
        if ta < 349.5: d["g"], d["ang"], d["s"] = auf(self.wA, self.u_A(ta)); d["geht"] = True
        elif ta < 357.3: d["g"], d["ang"], d["s"] = auf(self.wB, ease(ramp(ta, 349.5, 357.3))); d["geht"] = ta < 357.0
        elif ta < 364.6: d["g"], d["ang"], d["s"] = np.array(self.wB[-1]), self.a_sued, 0.0
        elif ta < 366.8:
            d["g"], d["ang"], d["s"] = auf(self.wD, ease(ramp(ta, 364.6, 366.8))); d["geht"] = True
            if ta > 366.5: d["ang"] = self.a_sued
        elif ta < 372.0: d["g"], d["ang"], d["s"] = np.array(self.wD[-1]), self.a_sued, 0.0
        elif ta < 389.4: d["g"], d["ang"], d["s"] = auf(self.wF, ease(ramp(ta, 372.0, 389.4))); d["geht"] = ta < 389.2
        elif ta < 409.4:
            a1 = KG.auf_weg(self.wJ, 0.4)[1]; dr = (a1 - (TA + math.pi) + math.pi) % (2 * math.pi) - math.pi                 # vor dem Aufbruch dreht sich die Gruppe weich in die neue Richtung
            d["g"], d["ang"], d["s"] = np.array(self.wF[-1]), TA + math.pi + dr * ease(ramp(ta, 408.5, 409.4)), 0.0
            if ta < 396.4: d["v"], d["vang"], d["vs"] = auf(self.wG, ease(ramp(ta, 389.6, 396.4))); d["vgeht"] = 389.7 < ta < 396.2
            elif ta < 403.6: d["v"], d["vang"] = np.array(self.wG[-1]), TA + math.pi * (1 + ease(ramp(ta, 402.8, 403.6)))         # er dreht sich um, bevor er zurueckgeht
            else: d["v"], d["vang"], d["vs"] = auf(self.wI, ease(ramp(ta, 403.6, 409.2))); d["vgeht"] = ta < 409.0
        else: d["g"], d["ang"], d["s"] = auf(self.wJ, ramp(ta, 409.4, 420.4)); d["geht"] = True
        vp, va = (d["v"], d["vang"]) if d["v"] is not None else (d["g"], d["ang"])                                         # das Lamm: vom Pferch bis zum Priester neben dem Vater
        if 368.6 <= ta < 399.6:
            c, s_ = math.cos(va), math.sin(va); lp = np.array([vp[0] + c * 1.25 - s_ * 0.55, vp[1] + s_ * 1.25 + c * 0.55, vp[2]]); la = va
            if ta < 369.4: u = ease(ramp(ta, 368.6, 369.4)); q = np.array(self.loc(-6.3, 2.6)); lp = q + (lp - q) * u
            if ta > 397.4: u = ease(ramp(ta, 397.4, 398.8)); q = np.array([self.pr1[0] + 0.2, self.pr1[1] - 0.9, ZA]); lp = lp + (q - lp) * u
            d["lamm"] = (lp, la, 1 - ramp(ta, 399.2, 399.6))
        return d

    def vater_ort(self, d):
        vp, va = (d["v"], d["vang"]) if d["v"] is not None else (d["g"], d["ang"]); c, s_ = math.cos(va), math.sin(va)
        return np.array([vp[0] + c * FAM[0][0] - s_ * FAM[0][1], vp[1] + s_ * FAM[0][0] + c * FAM[0][1], vp[2]])

    def kamera(self, ta):
        T = self.T; st = self.stand; al = self.W.altar; fa = self.fa
        hx, hy = T.P(XV + 3.0, 7.0)
        if ta >= 450.4: return KG.fahrt([(450.4, (96, -62, 40, 330, 271, 43, 36)), (454.1, (70, -80, 40, 430, 268, 40, 36))], ta)          # unter dem Schnittbild hinaus in den Suedhof (Anschluss k06)
        az0 = self.az_n; K_ = [(x, (*self.familie_ort(x)["g"][:2], HOF + 1.05, 6.4 + 0.5 * (x - 326.3), az0 - 1.0 * (x - 326.3), 7.0 + 0.8 * (x - 326.3), 34)) for x in (326.3, 327.3, 328.3, 329.3)]   # 5. Runde: nah bei der Familie beginnen (Kamera geht mit), dann ruhig hinaus in die alte Totale
        return KG.fahrt(K_ + [(333.6, (fa[0], fa[1], HOF + 2, 135, 300, 36, 34)), (349.5, (fa[0] - 3, fa[1] - 3, HOF + 2, 112, 306, 34, 34)),   # Anschluss an die alte Bahn ohne Sprung
                         (357.0, (st[0] - 3, st[1] + 4, HOF + 3, 140, 174, 30, 34)), (364.0, (st[0] - 5, st[1] + 4, HOF + 3, 122, 178, 29, 34)), (369.0, (st[0] - 4, st[1] + 6, HOF + 3, 126, 182, 30, 34)),
                         (376.4, (*T.P(98, -6), HOF + 6, 420, 283, 52, 34)), (391.0, (*T.P(96, 0), HOF + 6, 370, 279, 49, 34)), (398.0, (al[0], al[1], ZA + 4, 190, 284, 36, 34)),
                         (408.0, (al[0], al[1], ZA + 6, 172, 290, 34, 34)), (414.0, (*T.P(110, 0), HOF + 6, 330, 282, 46, 34)), (420.0, (*T.P(110, 4), HOF + 6, 350, 276, 42, 34)),
                         (427.0, (hx, hy, ZH + 4, 72, 264, 34, 34)), (438.5, (hx, hy - 1.5, ZH + 1.2, 25, 264, 30, 38)), (450.4, (hx, hy - 1.5, ZH + 1.2, 22.5, 265, 30, 38))], ta)

    # ---------------------------------------------------------------------------------------------------
    def karte(self, o, ta):
        """'walked for days' (332,6): der Pilgerweg aus Galilaea durchs Jordantal ueber Jericho hinauf nach Jerusalem."""
        ka = pulse(ta, 332.3, 338.5, 0.5, 0.6)
        if ka <= 0: return 0.0
        im, px = self.W.karte.bild(35.22, 32.30, 2.75 - 0.10 * ramp(ta, 332.3, 338.5)); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        R_ = KG.glatt([(35.515, 32.895), (35.492, 32.85), (35.492, 32.795), (35.515, 32.745), (35.535, 32.70), (35.528, 32.62), (35.53, 32.50), (35.525, 32.40), (35.535, 32.22), (35.515, 32.08), (35.49, 31.95), (35.455, 31.865), (35.36, 31.82), (35.23, 31.78)], 2)   # Seeumriss der Karte: 35,52–35,64 / 32,72–32,90
        P = [px(*q) for q in R_]; an = ease(ramp(ta, 332.8, 335.2)); KG.strich(o, P, an, AMBER, 3.6, ka)
        J = P[-1]; N = P[0]; o.dot(J, 8, AMBER, ka); o.text((J[0] - 20, J[1] - 12), "JERUSALEM", "Inter-Bold.otf", 28, AMBER, ka, "r", 2.5)
        o.dot(N, 6, TEXT, ka); o.text((N[0] - 70, N[1] - 6), "GALILEE", "Inter-Bold.otf", 34, TEXT, ka, "r", 8.0)
        s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(np.array(P), axis=0), axis=1))])
        for k in range(1, 5):                                                                                       # vier Naechte unterwegs (ungefaehr)
            u = k / 5.0; a = ka * ramp(an, u, u + 0.04); q = (float(np.interp(u * s_[-1], s_, [p_[0] for p_ in P])), float(np.interp(u * s_[-1], s_, [p_[1] for p_ in P])))
            o.dot(q, 5, (10, 15, 25), a, outline=AMBER); o.text((q[0] + 16, q[1] - 10), "night %d" % k, "Inter-Medium.otf", 18, TEXT, a, "l", 0.5)
        q = px(35.455, 31.865); a = ka * ramp(an, 0.78, 0.84); o.dot(q, 4, TEXT, a); o.text((q[0] + 20, q[1] + 16), "JERICHO", "Inter-Medium.otf", 19, TEXT, a, "l", 1.5)
        q = px(35.525, 32.40); o.text((q[0] - 22, q[1]), "JORDAN VALLEY", "Inter-Medium.otf", 18, TEXT_DIM, ka * ramp(an, 0.3, 0.4), "r", 3.0)
        a = ka * ramp(ta, 334.4, 335.0); o.plate((96, 800, 620, 916), 0.92 * a); o.text((118, 814), "4–5 DAYS ON FOOT", "Inter-Bold.otf", 40, AMBER, a, "l", 2.0, shadow=False)
        o.text((118, 872), "route and time approximate", "Inter-Medium.otf", 19, TEXT, a, "l", 0.5, shadow=False)
        q = px(34.45, 32.35); o.text(q, "MEDITERRANEAN", "Inter-Medium.otf", 18, (110, 140, 185), ka, "m", 5.0); q = px(35.64, 32.81); o.text((q[0] + 14, q[1] - 10), "SEA OF GALILEE", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        q = px(35.50, 31.50); o.text((q[0] + 26, q[1]), "DEAD SEA", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        o.text((96, 1000), "TODAY'S COASTLINES", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)
        return ka

    def warntext(self, o, ta):
        """Uebersetzung neben der Lupe (die Tafel selbst zeigt die Lupe)."""
        a = pulse(ta, 380.4, 388.4, 0.5, 0.5)
        if a <= 0: return
        x0, y0, w = 1210, 752, 600; o.plate((x0, y0, x0 + w, y0 + 170), 0.94 * a)
        o.text((x0 + 20, y0 + 14), "THE WARNING INSCRIPTION  ·  Greek, in translation", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 1.0, shadow=False)
        for i, (s_, c) in enumerate((("No foreigner may enter within the barrier", TEXT), ("around the sanctuary. Whoever is caught", TEXT), ("will have himself to blame for his death.", AMBER))):
            o.text((x0 + 20, y0 + 46 + i * 34), s_, "Inter-Bold.otf", 25, c if (i < 2 or ta >= 383.2) else TEXT, a, "l", 0.3, shadow=False)
        b = a * ramp(ta, 386.0, 386.5); o.plate((x0, y0 + 180, x0 + w, y0 + 226), 0.94 * b); o.text((x0 + 20, y0 + 190), "FOUND IN JERUSALEM, 1871  ·  today in Istanbul", "Inter-Bold.otf", 21, AMBER, b, "l", 1.0, shadow=False)

    def grundriss(self, o, ta):
        """Das Heiligtum im Grundriss auf DECKEND schwarzem Grund: Vorhalle – Heiliges – Allerheiligstes. Masse nach Mischna Middot 4."""
        a = pulse(ta, 422.6, 449.3, 0.7, 0.6)
        if a <= 0: return
        x0, y0, w, h = 960, 500, 900, 500; lay = o._layer(); ImageDraw.Draw(lay).rectangle([x0 * QS, y0 * QS, (x0 + w) * QS, (y0 + h) * QS], fill=(0, 0, 0, int(255 * a)), outline=(70, 84, 110, int(255 * a)), width=int(2 * QS)); o.im.alpha_composite(lay); o.used = True
        o.text((x0 + 24, y0 + 16), "THE SANCTUARY  ·  floor plan", "Inter-Bold.otf", 22, TEXT, a, "l", 1.5, shadow=False)
        k = 8.0; cy = y0 + 262; xe = x0 + w - 200                                                                 # Eingang rechts (Osten)
        X = lambda e: xe - e * k; lay = o._layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
        def rect(e0, e1, hw, fill, outline=(150, 165, 195), wd=2): d.rectangle([X(e1) * QS, (cy - hw * k) * QS, X(e0) * QS, (cy + hw * k) * QS], fill=(*fill, A), outline=(*outline, A), width=int(wd * QS))
        rect(0, 11, 14, (40, 48, 66)); rect(11, 51, 10, (58, 52, 40)); hell = ramp(ta, 423.8, 424.6); rect(51, 71, 10, (10, 10, 14), outline=tuple(int(150 + (v - 150) * hell) for v in (255, 184, 70)), wd=2 + int(2 * hell))
        d.rectangle([X(0.4) * QS, (cy - 5 * k) * QS, X(-0.4) * QS, (cy + 5 * k) * QS], fill=(0, 0, 0, A))                                              # offener Eingang der Vorhalle
        sK_, eK, op = self.kai(ta); d.rectangle([X(11.4) * QS, (cy - 5 * k) * QS, X(10.6) * QS, (cy + 5 * k) * QS], fill=(0, 0, 0, A))          # Tuer zum Heiligen: zwei Fluegel
        for sg in (-1, 1):
            hx_, hy_ = X(11.0), cy + sg * 5 * k; an = math.radians(90 * (1 - op) + 8); ex, ey = hx_ + math.sin(math.radians(82 * op)) * 5 * k, hy_ - sg * math.cos(math.radians(82 * op)) * 5 * k
            d.line([hx_ * QS, hy_ * QS, ex * QS, ey * QS], fill=(212, 160, 60, A), width=int(4 * QS))
        for yy in np.linspace(-9.5, 9.5, 12): d.line([X(51) * QS, (cy + yy * k) * QS, X(51) * QS, (cy + (yy + 0.9) * k) * QS], fill=(150, 70, 170, A), width=int(4 * QS))     # Vorhang
        o.im.alpha_composite(lay); o.used = True
        o.text((X(5.5), cy + 14 * k + 10), "PORCH", "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 1.0, shadow=False)
        o.text((X(31), cy - 10 * k - 30), "HOLY PLACE", "Inter-Bold.otf", 22, TEXT, a, "m", 1.5, shadow=False); o.text((X(31), cy + 10 * k + 10), "lampstand · table · incense altar", "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 0.5, shadow=False)
        o.text((X(51), cy + 10 * k + 40), "VEIL", "Inter-Medium.otf", 18, (190, 120, 210), a, "m", 1.0, shadow=False)
        b = a * ramp(ta, 424.0, 424.6); o.text((X(61), cy - 10 * k - 78), "HOLY OF HOLIES", "Inter-Bold.otf", 30, AMBER, b, "m", 1.5, shadow=False)
        o.text((X(71), cy + 10 * k + 70), "20 × 20 cubits  ·  about 10 m each way", "Inter-Medium.otf", 18, AMBER, b, "l", 0.5, shadow=False)
        o.text((X(61), cy + 30), "EMPTY", "Inter-Bold.otf", 22, TEXT_DIM, a * ramp(ta, 426.6, 427.1), "m", 3.0, shadow=False)
        o.text((xe + 26, cy - 118), "EAST", "Inter-Medium.otf", 16, TEXT_DIM, a, "l", 1.0, shadow=False); o.text((xe + 26, cy - 94), "court of", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 0.5, shadow=False); o.text((xe + 26, cy - 72), "the priests", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 0.5, shadow=False)
        # "the high priest" 438,9 · "Caiaphas goes in alone" 441,9: die Marke geht – wie die Figur im Modell – durch die Tuer bis hinter den Vorhang
        c = a * ramp(ta, 438.9, 439.4); u = ramp(ta, 441.9, 442.2); kx = X(eK); o.dot((kx, cy), 9, AMBER, c)
        if u < 0.05: o.text((kx, cy + 18), "CAIAPHAS", "Inter-Bold.otf", 17, AMBER, c, "m", 1.0, shadow=False)
        o.text((x0 + 24, y0 + h - 34), "Dimensions: Mishnah Middot 4  ·  1 cubit ≈ 0.52 m", "Inter-Medium.otf", 16, TEXT_DIM, a * 0.9, "l", 0.5, shadow=False)

    def schnitt_grund(self):
        """Schnittbild (schematisch): links der volle Hof, rechts das Heiligtum im Schnitt – Vorhalle, Heiliges, Vorhang, Allerheiligstes."""
        if self.schnitt_im is not None: return self.schnitt_im
        W_, H_ = int(1920 * QS), int(1080 * QS); im = Image.new("RGBA", (W_, H_), (0, 0, 0, 255)); d = ImageDraw.Draw(im); q = lambda *v: [x * QS for x in v]
        yb = 840; yf = yb - 54; st = (70, 66, 57); r = np.random.default_rng(4)
        d.polygon(q(0, yb, 1010, yb, 1010, yb - 18, 1040, yb - 18, 1040, yb - 36, 1070, yb - 36, 1070, yf, 1920, yf, 1920, 930, 0, 930), fill=st)                 # Boden mit Stufen
        d.rectangle(q(1070, 400, 1880, yf), fill=(52, 47, 38)); d.rectangle(q(1062, 384, 1888, 404), fill=(168, 126, 48))                                         # Mauerwerk, goldener Kranz
        d.rectangle(q(1094, 470, 1220, yf), fill=(28, 30, 40)); d.rectangle(q(1070, 560, 1096, yf), fill=(0, 0, 0))                                               # Vorhalle, offener Eingang
        d.rectangle(q(1244, 520, 1596, yf), fill=(40, 34, 23)); d.rectangle(q(1220, 620, 1246, yf), fill=(40, 34, 23))                                            # das Heilige, Tuer
        for i in range(7): d.ellipse(q(1362 + i * 14, 676, 1369 + i * 14, 686), fill=(255, 205, 120))                                                           # Leuchter
        d.line(q(1407, 688, 1407, yf), fill=(170, 128, 54), width=int(3 * QS)); d.line(q(1362, 690, 1453, 690), fill=(170, 128, 54), width=int(3 * QS))
        d.rectangle(q(1622, 520, 1856, yf), fill=(3, 3, 5))                                                                                                   # Allerheiligstes
        for yy in range(524, yf - 4, 24): d.line(q(1609, yy, 1609, yy + 16), fill=(160, 76, 180), width=int(8 * QS))                                            # Vorhang
        gl = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); dg = ImageDraw.Draw(gl)
        for k in range(24): rr = 104 - k * 4.2; dg.ellipse(q(1739 - rr, 650 - rr * 1.2, 1739 + rr, 650 + rr * 1.2), fill=(255, 228, 176, 4 + k))
        from PIL import ImageFilter; im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(10 * QS))); d = ImageDraw.Draw(im)
        pal = [(190, 165, 125), (150, 120, 90), (210, 200, 175), (115, 115, 138), (165, 100, 75), (130, 140, 110)]
        for row in range(8):                                                                                                                                   # das Volk: Reihen von Gestalten, hinten kleiner und dunkler
            f = row / 7.0; hh = 62 + 62 * f; y_ = yb - 150 + 150 * f + (0 if row < 7 else 4); n = int(46 - 20 * f)
            for i in range(n):
                x_ = 30 + (i + r.uniform(0.15, 0.85)) * (950 / n); c = pal[int(r.integers(0, 6))]; c = tuple(int(v * (0.30 + 0.70 * f)) for v in c); hx = hh * r.uniform(0.86, 1.04)
                d.rounded_rectangle(q(x_ - hx * 0.17, y_ - hx * 0.78, x_ + hx * 0.17, y_), radius=hx * 0.12 * QS, fill=c); d.ellipse(q(x_ - hx * 0.115, y_ - hx, x_ + hx * 0.115, y_ - hx * 0.76), fill=tuple(int(v * 0.78) for v in c))
        d.rectangle(q(0, yb, 1010, 930), fill=st)
        self.schnitt_im = im; return im

    def zwischen(self, o, ta):
        """'he stands between this people (450,3) and their God (452,0)': Schnittbild – das Volk · Kaiphas allein vor dem Vorhang · der leere, dunkle Raum."""
        a = pulse(ta, 448.6, 453.75, 0.8, 0.75)
        if a <= 0: return
        im = self.schnitt_grund().copy(); im.putalpha(int(255 * a)); o.im.alpha_composite(im); o.used = True
        yb = 840 - 54; kx = 1560; c = a * ramp(ta, 449.2, 449.8); lay = o._layer(); d = ImageDraw.Draw(lay); A = int(255 * c); pu = 0.5 + 0.5 * math.sin((ta - 449.2) * 3.0)
        d.rounded_rectangle([(kx - 13) * QS, (yb - 66) * QS, (kx + 13) * QS, yb * QS], radius=8 * QS, fill=(244, 242, 230, A)); d.ellipse([(kx - 10) * QS, (yb - 87) * QS, (kx + 10) * QS, (yb - 66) * QS], fill=(214, 180, 150, A))
        d.rectangle([(kx - 13) * QS, (yb - 44) * QS, (kx + 13) * QS, (yb - 37) * QS], fill=(110, 60, 130, A)); d.ellipse([(kx - 11) * QS, (yb - 93) * QS, (kx + 11) * QS, (yb - 78) * QS], fill=(250, 248, 240, A))
        rr = 62 + 4 * pu; d.ellipse([(kx - rr) * QS, (yb - 44 - rr) * QS, (kx + rr) * QS, (yb - 44 + rr) * QS], outline=(255, 184, 70, A), width=int(3 * QS)); o.im.alpha_composite(lay)
        o.text((kx, 440), "CAIAPHAS", "Inter-Bold.otf", 28, AMBER, c, "m", 2.0, shadow=False); o.line([(kx, 478), (kx, yb - 44 - 70)], AMBER, 2.0, c * 0.8)
        b = a * ramp(ta, 450.2, 450.8); KG.strich(o, [(kx - 70, yb - 44), (1000, yb - 44)], ease(ramp(ta, 450.2, 451.2)), AMBER, 2.6, b, luecke=6)
        o.text((505, 470), "THIS PEOPLE", "Inter-Bold.otf", 60, TEXT, b, "m", 7.0, shadow=False); 
        e = a * ramp(ta, 451.8, 452.3); KG.strich(o, [(kx + 70, yb - 44), (1690, yb - 44)], ease(ramp(ta, 451.8, 452.5)), AMBER, 2.6, e, luecke=6)
        o.text((1640, 250), "THEIR GOD", "Inter-Bold.otf", 56, AMBER, e, "m", 6.0, shadow=False); o.text((1640, 326), "the Holy of Holies", "Inter-Medium.otf", 23, TEXT_DIM, e, "m", 1.0, shadow=False)
        o.text((96, 1000), "SCHEMATIC SECTION  ·  not to scale", "Inter-Medium.otf", 16, TEXT_DIM, a * 0.9, "l", 1.5, shadow=False)

    # ---------------------------------------------------------------------------------------------------
    def frame(self, t):
        R = self.R; Wt = self.W; T = self.T; ta = A0 + t; cam = self.kamera(ta); d = self.familie_ort(ta); pv = self.vater_ort(d)
        ph = lambda s: int((s / 1.4) % 1.0 * 8) % 8
        Mg = innen.place(d["g"][0], d["g"][1], d["g"][2] + 0.03, d["ang"]); fam_a = 1 - ramp(ta, 419.6, 420.4)
        sK, _eK, tuer = self.kai(ta); tuer *= math.radians(84); kq, _ = KG.auf_weg(self.wK, sK); aKf = 1 - ramp(sK, 3.3, 3.74)        # dieselbe Bahn wie die Marke im Grundriss
        hat = ta >= 403.6; Vg = self.m_vt if hat else self.m_vg; Vs = self.m_vts if hat else self.m_vs                   # ab dem Rueckweg traegt der Vater das Fleisch
        rp, ra, rs, rsteht = self.rampe(ta)
        k_ang = TA + math.pi * ease(ramp(ta, 440.4, 441.6))                                                           # er schaut erst zum Volk, dreht sich dann zur Tuer
        def eigenes(hell, f=1.0, rauch=False):
            hell(f)
            if ta >= 430.0:                                                                                           # Markt nicht im Bild (Kamera am Heiligtum): Wechsel auf die Kloetze von k03/k06
                if self.mk3 is not None: R.draw(self.mk3.m)
            elif self.m_mk_fern is not None:                                                                            # Marktvolk: fern Kloetze, am Stand Figuren (weich wie die Menge)
                R.draw(self.m_mk_fern); mf = self._mf
                if self.m_mk_klotz is not None and mf < 0.995: R.draw(self.m_mk_klotz, M=None if mf <= 0.005 else Wt._zs(1 - mf))
                if self.m_mk_fig is not None and mf > 0.005: R.draw(self.m_mk_fig, M=None if mf >= 0.995 else Wt._zs(mf))
            if ta < 335.3:                                                                                            # Nahbild am Anfang: gemischte Leute, Mitgehende, Entgegenkommende
                R.draw(self.m_nah_kl); hell(f); [R.draw(m_) for m_ in self.m_nah]; o_, ax, nx, La = self.gasse; sf = self.u_A(ta) * La; wa = math.atan2(ax[1], ax[0])
                for k_, (art_, ds, qu, ri) in enumerate(self.mitgeher):
                    sl = sf + ds if ri > 0 else ds - 0.95 * (ta - 326.3); q_ = o_ + ax * sl + nx * qu
                    R.draw(self.geh_n[art_][int(((sl + 0.37 * k_) / 1.4) % 1.0 * 8) % 8], M=innen.place(q_[0], q_[1], HOF + 0.03, wa if ri > 0 else wa + math.pi))
                    if k_ == 2: q_ = q_ + ax * 0.9 - nx * 0.75; R.draw(self.m_schafg[int((sl / 0.9) % 1.0 * 8) % 8], M=innen.place(q_[0], q_[1], HOF + 0.03, wa))   # einer fuehrt ein Schaf mit
            if ta >= 451.5: hell(1.0); return                                                                         # unter dem deckenden Schnittbild: alles Eigene weg – das Ende ist bildgleich zum Anfang von k06
            R.draw(self.m_stand, M=self.Mst); R.draw(self.m_schranke); R.draw(self.m_frauenhof); R.draw(self.m_priester); R.draw(self.m_altar_nah); self.giessen(ta)
            self.geh_p.draw(rp[0], rp[1], rp[2], ra, rs, stehend=rsteht); self.feuer(ta, rauch); hell(f)
            if fam_a > 0:
                if d["v"] is None: R.draw(Vg[ph(d["s"])] if d["geht"] else Vs, M=Mg, alpha=fam_a)
                else: R.draw(Vg[ph(d["vs"])] if d["vgeht"] else Vs, M=innen.place(d["v"][0], d["v"][1], d["v"][2] + 0.03, d["vang"]))
                R.draw(self.m_rg[ph(d["s"])] if d["geht"] else self.m_rs, M=Mg, alpha=fam_a)
            if d["lamm"] is not None:
                lp, la, a_ = d["lamm"]; lg = d["vgeht"] if d["v"] is not None else d["geht"]; ls = d["vs"] if d["v"] is not None else d["s"]
                R.draw(self.m_lammg[int((ls / 0.55) % 1.0 * 8) % 8] if lg else self.m_lamm, M=innen.place(lp[0], lp[1], lp[2] + 0.03, la), alpha=a_)
            if ta >= 413.0:
                R.draw(self.m_innen)
                R.draw(self.m_tuer, M=innen.place(*self.hs, TA + math.pi / 2 - tuer)); R.draw(self.m_tuer, M=innen.place(*self.hn, TA - math.pi / 2 + tuer))
                if aKf > 0: hell(max(f, 1.7)); self.geh_k.draw(kq[0], kq[1], kq[2], k_ang, sK, stehend=not (0.02 < sK < 3.74), alpha=aKf)
            hell(1.0)
        mg = self.mengeN if ta < 335.3 else (self.mengeA if ta < 374.6 else None); ma = 1 - ramp(ta, 372.4, 374.4); kai = ta < 413.0 or ta >= 451.5     # Menge: Kloetze <-> Figuren nur weich (menge_a)
        # Lupen (alle im vollen Hof bzw. am Ort im Modell)
        ka = pulse(ta, 332.3, 338.5, 0.5, 0.6)
        aF = pulse(ta, 338.0, 349.2, 0.5, 0.5) * (1 - ka); aW = pulse(ta, 358.2, 364.5, 0.4, 0.3); aL = pulse(ta, 365.3, 369.25, 0.3, 0.25); aT = pulse(ta, 369.3, 372.0, 0.3, 0.4)
        aI = pulse(ta, 379.6, 388.4, 0.5, 0.4); aFr = pulse(ta, 388.7, 392.3, 0.35, 0.35); aP = pulse(ta, 396.5, 399.6, 0.35, 0.35); aB = pulse(ta, 400.0, 407.6, 0.4, 0.4); aH = pulse(ta, 408.2, 413.3, 0.4, 0.4)
        aK = pulse(ta, 439.2, 446.4, 0.5, 0.6)
        self._mf = 1.0; L = None; art = None; ank = None; hof = lambda f: (lambda hell: eigenes(hell, f))
        az_w = 270 - math.degrees(TA)                                                                                 # Blick entlang der Tempelachse nach Westen
        if aF > 0 and ka < 1:
            art = "F"; ank = (pv[0], pv[1], pv[2] + 1.0); L = Wt.lupenbild(KG.lupencam((d["g"][0], d["g"][1], HOF), 286 - 14 * ramp(ta, 328.4, 349.2), 9.0, 11.5, 0.95, 26), t, extra=hof(1.5), menge=self.mengeA)
        elif aW > 0: art = "W"; ank = self.loc(0, 0, 1.2); L = Wt.lupenbild(KG.lupencam(self.loc(0, 0.3), self.az_s + 58 + 8 * ramp(ta, 358.2, 364.5), 11.0, 8.6, 0.95, 26), t, extra=hof(1.5), menge=self.mengeS)
        elif aL > 0: art = "L"; ank = self.loc(-6.5, 0.4, 1.0); L = Wt.lupenbild(KG.lupencam(self.loc(-6.4, 1.2), self.az_s + 50 - 6 * ramp(ta, 365.3, 369.25), 14.0, 11.5, 0.7, 26), t, extra=hof(1.5), menge=self.mengeS)
        elif aT > 0: art = "T"; ank = (*self.p_taube[:2], HOF + 1.4); L = Wt.lupenbild(KG.lupencam(self.p_taube, self.az_s - 52 + 6 * ramp(ta, 369.3, 372.0), 9.0, 6.6, 1.05, 26), t, extra=hof(1.5), menge=self.mengeS)
        elif aI > 0:
            art = "I"; ank = self.p_tafel; lc = KG.lupencam((self.p_tafel[0], self.p_tafel[1], HOF), az_w, 2.0, 4.3 - 0.9 * ramp(ta, 379.6, 388.4), 1.12, 30); L = Wt.lupenbild(lc, t, extra=hof(2.6), vk=2.2, menge=self.mengeI)
            E = [lc.px(q) for q in self.tafel_ecken]; f = L.size[0] / 1080.0
            if all(e is not None for e in E): L = L.convert("RGBA"); L.alpha_composite(perspektive(self.tafel_dunkel, [((e[0] - 420) * f, e[1] * f) for e in E], L.size)); L = L.convert("RGB")
        elif aFr > 0: art = "Fr"; ank = (d["g"][0], d["g"][1], ZF + 1.0); L = Wt.lupenbild(KG.lupencam((d["g"][0], d["g"][1], ZF), az_w + 16, 8.0, 12.0, 1.0, 26), t, extra=hof(2.4))
        elif aP > 0: art = "P"; ank = (pv[0], pv[1], ZA + 1.0); L = Wt.lupenbild(KG.lupencam((*T.P(74.9, -0.5), ZA), az_w - 30 + 5 * ramp(ta, 396.5, 399.6), 9.0, 4.2, 1.1, 52), t, extra=hof(1.5))
        elif aB > 0: art = "B"; ank = (*Wt.altar[:2], ZA + 5.0); gl = ease(ramp(ta, 400.7, 402.0)); mix_ = lambda u_, v_: u_ + (v_ - u_) * gl; L = Wt.lupenbild(KG.lupencam((*T.P(mix_(self.ax + 0.5, self.ax + 8.9), mix_(-6.5, 5.55)), ZA), az_w + 54 + 5 * ramp(ta, 400.0, 407.6) + 16 * gl, mix_(13.0, 15.0), math.exp(mix_(math.log(27.5), math.log(6.2))), mix_(3.6, 0.95), mix_(46, 36)), t, extra=(lambda hell: eigenes(hell, 1.25, True))); L = ImageEnhance.Brightness(L).enhance(1.75)                                   # der Altarhof liegt morgens im Schatten der Ostmauer: die Lupe aufhellen
        elif aH > 0: art = "H"; ank = (pv[0], pv[1], ZF + 1.0); L = Wt.lupenbild(KG.lupencam((d["g"][0], d["g"][1], ZF), az_w + 22, 9.0, 9.5, 1.0, 28), t, extra=hof(1.7))
        elif aK > 0: art = "K"; ank = (kq[0], kq[1], kq[2] + 1.0); L = Wt.lupenbild(KG.lupencam((*T.P(XV + 4.2 - 0.62 * sK, 0), ZH - 2.4), az_w + 50 + 8 * ramp(ta, 439.2, 446.4), 7.0, 6.6, 2.2, 46), t, extra=hof(1.5), kaiphas=False)

        nh = 1 - ease(ramp(ta, 329.4, 331.9))                                                                     # Nahbild gegen die Morgensonne: Menschen aufhellen (Licht vom hellen Pflaster)
        hell = Wt.bild(cam, t, menge=mg, menge_a=(1.0 if ta < 335.3 else ma), kaiphas=kai, vk=1.0 + NHV * nh); self._mf = ma; eigenes(hell, 1.0 + NHF * nh)
        # die Ringe
        def Lr(ln, t0, t1, w=3.0):                                                                                    # dunkle Unterlage, damit der Ring auch auf sonnigem Marmor steht
            a = pulse(ta, t0, t1, 0.5, 0.8); to = ease(ramp(ta, t0, t0 + 0.9))
            R.line(ln, (0.10, 0.06, 0.02), w + 3.5, 0.55 * a, emis=1.0, to=to, depth="vorn", vor=0.03); R.line(ln, BERN, w, a, emis=2.6, to=to, depth="vorn", vor=0.03)
        # "built like rings (375,6), one inside the other": erst ALLE Ringe zugleich, dann nur der aeussere Hof; danach je Wort der genannte Bereich
        for k, (ln, w) in enumerate(((self.l_soreg, 3.6), (self.l_frau, 3.6), (self.l_prie, 3.6), (self.l_heil, 3.6))): Lr(ln, 374.7 + 0.15 * (k + 1), 377.1, w)
        Lr(self.l_hof, 374.7, 378.5, 3.4); Lr(self.l_soreg, 378.3, 388.8, 3.6); Lr(self.l_frau, 388.9, 392.0, 3.6); Lr(self.l_prie, 391.5, 394.4, 3.4); Lr(self.l_altar, 393.8, 408.0, 3.2); Lr(self.l_heil, 420.4, 426.5, 2.8)
        # der Markt leuchtet auf: "you buy it here" 355,4 (Tiere) · Wechsler 358,2 · Lamm 364,7 · Tauben 369,3
        def auf(Ls_, a, w=3.0):
            if a > 0:
                for ln in Ls_: R.line(ln, BERN, w, a, emis=2.6, depth="vorn", vor=0.03)
        fl = lambda t0, t1: pulse(ta, t0, t1, 0.35, 0.5) * (0.75 + 0.25 * math.sin((ta - t0) * 5.0))
        auf(self.h_lamm, fl(355.2, 357.6) + fl(364.7, 369.2)); auf(self.h_taube, fl(355.2, 357.6) + fl(369.3, 372.0)); auf(self.h_wechsel, fl(358.0, 364.5))
        # "tens of thousands of families are doing the same thing this week" 416,0
        a = pulse(ta, 415.6, 421.5, 0.8, 1.0)
        if a > 0:
            P = []
            for k, (Wp, u) in enumerate(self.wege):
                ph_ = self.s_ph[k::3]; s = ((ph_ + (ta - 410.0) * 0.045) % 1.0); s = np.where(s < 0.5, s * 2, 2 - s * 2) * u[-1]                   # hin und zurueck
                q = np.stack([np.interp(s, u, Wp[:, j]) for j in range(3)], 1); q[:, :2] += np.random.default_rng(k).normal(0, 1.4, (len(q), 2)); q[:, 2] += 2.0; P.append(q)
            self.strom.draw(np.concatenate(P), 1.15 * a, BERN, emis=0.3 * a)
        Wt.schluss(cam, t)

        o = Overlay(cam)
        # dezenter Ring statt Punktmarke: wo die Familie (bzw. der Vater) gerade ist – nur wenn keine Lupe ohnehin dorthin zeigt
        a = ramp(ta, 331.4, 332.4) * fam_a * (1 - ka)
        if a > 0 and art not in ("F", "Fr", "P", "H"):
            for q3 in ([pv] if d["v"] is None else [pv, d["g"]]):
                q = cam.px((q3[0], q3[1], q3[2] + 1.0))
                if q is not None: lay = o._layer(); dd = ImageDraw.Draw(lay); dd.ellipse([(q[0] - 15) * QS, (q[1] - 15) * QS, (q[0] + 15) * QS, (q[1] + 15) * QS], outline=(255, 184, 70, int(215 * a)), width=int(2.4 * QS)); o.im.alpha_composite(lay); o.used = True
        self.karte(o, ta)
        KG.schild(o, (pv[0], pv[1], pv[2] + 1.9), "A PILGRIM FAMILY", pulse(ta, 328.7, 331.9, 0.4, 0.4), dx=150, dy=-150, size=30, fill=AMBER)       # Nahbild am Anfang (5. Runde)
        if L is not None:
            px = lambda p3: cam.px(p3)
            if art == "F": KG.lupe(o, L, (1500, 520), 200, px(ank), aF, AMBER, "A PILGRIM FAMILY", None, seite="u")
            elif art == "W": KG.lupe(o, L, (1500, 500), 200, px(ank), aW, AMBER, "MONEY CHANGERS", "only Tyrian silver counts in the temple" if ta >= 361.2 else None, seite="u")
            elif art == "L": KG.lupe(o, L, (1500, 500), 200, px(ank), aL, AMBER, "A LAMB", None, seite="u")
            elif art == "T": KG.lupe(o, L, (1500, 500), 200, px(ank), aT, AMBER, "TWO DOVES", "the offering of the poor", seite="u")
            elif art == "I": KG.lupe(o, L, (1510, 450), 215, px(ank), aI, AMBER, None, None)
            elif art == "Fr": KG.lupe(o, L, (1500, 500), 190, px(ank), aFr, AMBER, "COURT OF THE WOMEN", None, seite="u")
            elif art == "P": KG.lupe(o, L, (1500, 500), 190, px(ank), aP, AMBER, "THE PRIESTS", None, seite="u")
            elif art == "B": KG.lupe(o, L, (1470, 470), 240, px(ank), aB, AMBER, "THE GREAT ALTAR", "Mishnah Pesachim 5:6" if ta >= 402.0 else None, seite="u")
            elif art == "H": KG.lupe(o, L, (1500, 480), 200, px(ank), aH, AMBER, "THE MEAT", None, seite="u")
            elif art == "K": KG.lupe(o, L, (1560, 250), 185, px(ank), aK, AMBER, "CAIAPHAS", None, seite="l")
        KG.tafel(o, "THANKS  ·  FORGIVENESS", None, pulse(ta, 345.6, 349.6, 0.4, 0.4))
        KG.tafel(o, "≈ 100 KM ON FOOT", None, pulse(ta, 350.2, 354.8, 0.4, 0.4))
        KG.schild(o, self.p_markt, "COURT OF THE GENTILES", pulse(ta, 355.6, 358.6, 0.4, 0.4), dx=150, dy=150, size=30, fill=AMBER)
        KG.schild(o, self.p_hof, "OPEN TO EVERYONE", pulse(ta, 376.6, 378.5, 0.4, 0.4), dx=110, dy=120, size=26, fill=AMBER)
        KG.schild(o, self.p_soreg, "THE BARRIER", pulse(ta, 378.5, 388.6, 0.4, 0.5), dx=-250, dy=190, size=28, fill=AMBER, sub="Jews only beyond this line")
        self.warntext(o, ta)
        KG.schild(o, self.p_isr, "COURT OF ISRAEL", pulse(ta, 392.4, 394.3, 0.35, 0.4), dx=-260, dy=150, size=26, fill=AMBER, sub="men only")
        KG.schild(o, self.p_alt, "THE ALTAR", pulse(ta, 394.2, 407.6, 0.4, 0.6), dx=-130, dy=-150, size=32, fill=AMBER, sub="priests only" if ta >= 396.7 else None)
        KG.tafel(o, "PASSOVER NIGHT", "the lamb is eaten at home", pulse(ta, 409.6, 415.8, 0.4, 0.4))
        KG.schild(o, self.p_front, "THE SANCTUARY", pulse(ta, 420.6, 426.5, 0.5, 0.5), dx=-150, dy=-120, size=32, fill=AMBER)
        self.grundriss(o, ta)
        a = pulse(ta, 434.6, 448.4, 0.4, 0.5); KG.tafel(o, "ONE DAY A YEAR", "the Day of Atonement (Yom Kippur)" if ta >= 436.4 else None, a)
        self.zwischen(o, ta)
        ua = ramp(ta, 420.2, 421.0) * (1 - pulse(ta, 448.6, 453.75, 0.8, 0.75)); KG.uhr(o, 1, ua * (1 - aK), marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)                                         # keine Kapitelblende: Anfang schliesst an k04 an, Ende an k06

if __name__ == "__main__": run(Szene())
