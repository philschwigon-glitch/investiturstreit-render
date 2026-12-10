"""k05 – Eine Pilgerfamilie, das Opfer, das Heiligtum (5:26,3–7:34,1). Drehbuch Nr. 14–16: eine Familie in der Menge (Lupen im vollen Hof),
Karte mit dem Pilgerweg, Wechsler, Laemmerpferch, Tauben, der Tempel als Ringe (Schranke mit Warntafel aus Stein, Frauenhof, Altar),
das Allerheiligste (Grundriss auf Schwarz; Kaiphas geht im Modell durch die Tuer), Schnittbild "zwischen dem Volk und seinem Gott".
3. Runde (quellen/rueckmeldung-3.md): kein Schnitt am Anfang/Ende, keine gelbe Punktmarke, nichts steht in Tischen oder Stufen.
Zeiten aus der TONSPUR (quellen/wortzeiten-84-640s.json). Wochenuhr: in der Opfer-Szene aus (Entscheidung des Nutzers), ab 7:00 wieder an.
python3 code/k05_opfer.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Cam, Overlay, Geo, run, ramp, pulse, campath, ease, AMBER, RED, TEXT, TEXT_DIM, QS
import stadt, innen
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante
import k_gemein as KG

A0, A1 = 326.3, 454.1
BERN = (1.0, 0.72, 0.27)
ZF = HOF + 3.0; ZA = ZF + 3.75; ZH = ZA + 3.15; XN, XE = 81.4, 152.3; Y0 = 135 * ELLE / 2; XV = XN - 76 * ELLE

def ell(g, p, r, col):
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, 14, 8), innen.tr(*p) @ innen.sc(*r))

def lamm(g, x, y, ang=0.0):
    s = Geo(); w = (0.93, 0.91, 0.85); d = (0.30, 0.26, 0.22)
    ell(s, (0, 0, 0.44), (0.34, 0.17, 0.19), w); ell(s, (0.36, 0, 0.60), (0.13, 0.10, 0.11), w); ell(s, (0.46, 0, 0.57), (0.07, 0.06, 0.06), d)
    for sy in (-1, 1): ell(s, (0.33, sy * 0.10, 0.66), (0.03, 0.06, 0.03), d)
    for px, py in ((0.22, 0.09), (0.22, -0.09), (-0.22, 0.09), (-0.22, -0.09)): innen.limb(s, (px, py, 0.0), (px, py, 0.34), 0.028, 0.036, d, 8)
    innen.put(g, s, x, y, 0.0, ang)


HOLZ = (0.42, 0.29, 0.18); GOLDT = (0.83, 0.62, 0.22)
_T = Rahmen((0, 0), TA)
def TI(x, y):
    """Welt -> Tempelkoordinaten."""
    return x * _T.c + y * _T.s, -x * _T.s + y * _T.c

def zT(x, y):
    """Bodenhoehe im inneren Bezirk (Tempelkoordinaten) – Stufen als Stufen, damit niemand durch eine Stufe geht."""
    if x <= XV + 5.6 and abs(y) < 20 and x > XV - 1: return ZA + 0.79 * sum(x < XV + 5.6 - 1.4 * i for i in range(4))        # Stufen des Heiligtums
    if x <= XN + 3.2 and abs(y) <= Y0: return ZA                                                                           # Priesterhof / Hof Israels
    if x <= XE + 5.5 and abs(y) <= Y0:                                                                                     # Frauenhof, Halbkreisstufen vor dem Nikanortor
        r = math.hypot(x - (XN + 3.2), y); return ZF + 0.75 * sum(r < 13.0 - 1.5 * i for i in range(5))
    z = HOF
    for i in range(4):
        d = 1.6 * (3 - i)
        if -27 - d <= x <= 163 + d and abs(y) <= 46 + d: z = HOF + 0.75 * (i + 1)                                            # Chel
    return z

def pfad(pts, schritt=0.2):
    """Weltpunkte (x, y) -> dichter Weg (n, 3) mit der Bodenhoehe aus zT."""
    P, u = KG.weg([(float(q[0]), float(q[1])) for q in pts], schritt)
    return np.array([[x, y, zT(*TI(x, y))] for x, y in P])

def waage(g, x, y, z):
    m = (0.62, 0.50, 0.26); innen.limb(g, (x, y, z), (x, y, z + 0.42), 0.012, 0.012, m, 6); innen.limb(g, (x - 0.20, y, z + 0.40), (x + 0.20, y, z + 0.40), 0.009, 0.009, m, 6)
    for sx in (-1, 1):
        innen.limb(g, (x + sx * 0.20, y, z + 0.40), (x + sx * 0.20, y, z + 0.17), 0.004, 0.004, m, 4); ell(g, (x + sx * 0.20, y, z + 0.16), (0.075, 0.075, 0.012), m)
    ell(g, (x, y, z + 0.005), (0.07, 0.07, 0.012), m)

def taube(g, x, y, z, an):
    s = Geo(); w = (0.94, 0.94, 0.92); ell(s, (0, 0, 0.09), (0.11, 0.06, 0.07), w); ell(s, (0.10, 0, 0.17), (0.045, 0.04, 0.045), w); ell(s, (0.15, 0, 0.165), (0.02, 0.012, 0.012), (0.75, 0.55, 0.35))
    ell(s, (-0.12, 0, 0.08), (0.07, 0.04, 0.02), (0.80, 0.80, 0.80)); innen.put(g, s, x, y, z, an)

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

FAM = ((0.45, 0.50), (0.25, -0.50), (-0.55, 0.05), (-0.30, -1.10))           # Vater, Mutter, zwei Kinder (lokal, +x = Gehrichtung)
def familie(walk=None, vater=True, rest=True):
    g = Geo(); ph = (lambda k: None if walk is None else (walk + 0.23 * k) % 1.0)
    if vater: innen.put(g, KG.pilger_figur(0, 1.74, walk=ph(0)), *FAM[0])
    if rest:
        innen.put(g, KG.pilger_figur(4, 1.68, walk=ph(1), frau=True), *FAM[1])
        innen.put(g, KG.pilger_figur(2, 1.28, walk=ph(2), kind=True), *FAM[2]); innen.put(g, KG.pilger_figur(5, 1.05, walk=ph(3), kind=True), *FAM[3])
    return g

def priester(bart=(0.30, 0.26, 0.22), **kw):
    """Diensttuender Priester: weisses Leinen, weisser Kopfbund, bunte Schaerpe (2. Mose 28,40; Farben der Schaerpe nach Josephus, Ant. 3.154)."""
    return KG.gewandfigur(1.72, (0.95, 0.94, 0.89), kopf=(0.97, 0.96, 0.93), bart=bart, guertel=(0.36, 0.28, 0.60), **kw)

GRIECH = ["ΜΗΘΕΝΑ ΑΛΛΟΓΕΝΗ ΕΙΣΠΟ", "ΡΕΥΕΣΘΑΙ ΕΝΤΟΣ ΤΟΥ ΠΕ", "ΡΙ ΤΟ ΙΕΡΟΝ ΤΡΥΦΑΚΤΟΥ ΚΑΙ", "ΠΕΡΙΒΟΛΟΥ ΟΣ Δ ΑΝ ΛΗ", "ΦΘΗ ΕΑΥΤΩΙ ΑΙΤΙΟΣ ΕΣ", "ΤΑΙ ΔΙΑ ΤΟ ΕΞΑΚΟΛΟΥ", "ΘΕΙΝ ΘΑΝΑΤΟΝ"]
def tafelbild():
    """Die Warninschrift (Fund 1871, Istanbul): Kalksteinplatte ~86 x 57 cm, sieben Zeilen griechische Grossbuchstaben, rot ausgelegt."""
    w, h = 1290, 855; r = np.random.default_rng(3); a = np.clip(np.array([205, 196, 172])[None, None] + r.normal(0, 5, (h, w, 1)) + r.normal(0, 2.5, (h, w, 3)), 0, 255).astype(np.uint8)
    im = Image.fromarray(a, "RGB"); d = ImageDraw.Draw(im); from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(os.path.dirname(drei.__file__), "..", "fonts", "Inter-Bold.otf"), 82) if False else drei.font("Inter-Bold.otf", 80 / QS)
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
        pa, pb = loc(27, 24), loc(17, 15); gt = loc(*GRP_T); gp = loc(*GRP_P)
        self.wA = pfad([pa, pb]); self.wB = pfad([pb, loc(4, 6), loc(GRP_T[0], 4.2), gt]); self.wD = pfad([gt, loc(-1.5, 4.4), loc(-5.0, 4.6), gp])
        self.frau = T.P(121.0, -7.0); self.vat = T.P(77.6, -4.0)
        self.wF = pfad([gp, loc(-6.3, 9), T.P(181, -60), T.P(179.5, -8), T.P(176, 0), T.P(150, 0), T.P(126, -2), self.frau, T.P(119.5, -7.0)])
        self.wG = pfad([T.P(119.5, -7.0), T.P(100, -1.2), T.P(86, -1.2), self.vat, T.P(77.0, -4.0)]); self.wI = self.wG[::-1].copy()
        self.wJ = pfad([T.P(119.5, -7.0), T.P(123, -3), T.P(133, 0), T.P(150, 0)])
        self.m_vg = [R.mesh(familie(k / 8.0, rest=False)) for k in range(8)]; self.m_rg = [R.mesh(familie(k / 8.0, vater=False)) for k in range(8)]
        self.m_vs = R.mesh(familie(None, rest=False)); self.m_rs = R.mesh(familie(None, vater=False)); g = Geo(); lamm(g, 0, 0, 0); self.m_lamm = R.mesh(g)
        # Menge fuer die Lupen (und das Hauptbild): nahe Kloetze werden zu Figuren, Weg und Stand bleiben frei
        mA = 0.5 * (self.wA[0] + self.wA[-1]); frei = tuple((float(q[0]), float(q[1]), 1.9) for q in self.wA[::8])
        self.mengeA = Wt.menge_um((float(mA[0]), float(mA[1]), HOF), r_nah=17.0, r_frei=0.0, blick=T.P(XV, 0), n_max=70, frei=frei)
        c = loc(-1.5, 1.2); frei = ((c[0], c[1], 9.6),) + tuple((float(q[0]), float(q[1]), 1.9) for q in self.wB[::8])
        self.mengeS = Wt.menge_um(c, r_nah=17.0, r_frei=0.0, blick=c, n_max=70, frei=frei)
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
        self.l_soreg = R.lines(ring(-36, -55, 172, 55, HOF + 1.3)); self.l_frau = R.lines(ring(XN + 1.8, -Y0 - 1.8, XE + 1.8, Y0 + 1.8, ZF + 14.9))
        self.l_prie = R.lines(ring(-16.8 - 1.8, -Y0 - 1.8, XN - 1.8, Y0 + 1.8, ZA + 14.9))
        hw = 16 * ELLE + 0.6; ax = XN - 38 * ELLE; self.l_altar = R.lines(ring(ax - hw, -hw, ax + hw, hw, ZA + 1.0)); self.ax = ax
        self.p_soreg = P3(T.P(172, -30), HOF + 1.2); self.p_frau = P3(T.P(117, 0), ZF + 2); self.p_alt = (*Wt.altar[:2], ZA + 6)
        self.p_hof = P3(T.P(150, -95), HOF + 1); self.p_markt = P3(Rs.P(222, 100), HOF + 1); self.p_front = P3(T.P(XV, 0), ZH + 30 * ELLE)
        # Schranke: Pfeiler mit Warntafeln (Josephus: "in gleichen Abstaenden"); die Tafel fuer die Lupe steht bei y = -6
        g = Geo(); ST = (0.80, 0.76, 0.66); self.ty = -6.0
        for yy in (-46, -26, -6, 14, 34):
            T.kiste(g, 171.45, yy - 0.62, HOF, 172.18, yy + 0.62, HOF + 1.50, ST); T.kiste(g, 171.38, yy - 0.70, HOF + 1.50, 172.25, yy + 0.70, HOF + 1.62, tuple(c * 0.95 for c in ST))
            T.kiste(g, 172.18, yy - 0.43, HOF + 0.80, 172.23, yy + 0.43, HOF + 1.37, (0.80, 0.765, 0.675))
        for (lx, ly, an, i) in ((174.4, -7.9, 2.6, 2), (174.9, -4.2, 3.6, 3), (175.6, -8.6, 2.9, 1)): innen.put(g, KG.pilger_figur(i, 1.70, frau=(i == 1)), *T.P(lx, ly), HOF + 0.02, TA + an)   # drei lesen die Tafel
        self.m_schranke = R.mesh(g); self.p_tafel = P3(T.P(172.23, self.ty), HOF + 1.085); self.tafel_im = tafelbild()
        self.tafel_ecken = [P3(T.P(172.235, self.ty + sy * 0.43), HOF + 1.085 + sz * 0.285) for sy, sz in ((-1, 1), (1, 1), (1, -1), (-1, -1))]      # von Osten gesehen: links = Sueden
        # Leute im Frauenhof (im Modell leer), Priester am Altar
        g = Geo(); r = np.random.default_rng(12); F = [KG.pilger_figur(i, 1.60 + 0.03 * i, frau=(i % 2 == 0), kind=(i == 5)) for i in range(6)]; n = 0
        while n < 46:
            x, y = r.uniform(86, 149), r.uniform(-33, 33)
            if abs(y) < 4.2 or (abs(y) > 13 and (x < 106 or x > 129.5)) or math.hypot(x - (XN + 3.2), y) < 15 or math.hypot(x - 121, y + 7) < 2.6: continue
            innen.put(g, F[n % 6], *T.P(x, y), ZF + 0.02, TA + math.pi + r.normal(0, 0.5)); n += 1
        self.m_frauenhof = R.mesh(g)
        g = Geo(); self.pr1 = T.P(75.4, -4.0)
        innen.put(g, priester(), *self.pr1, ZA + 0.02, TA); innen.put(g, priester((0.55, 0.53, 0.50)), *T.P(74.6, -6.2), ZA + 0.02, TA + 0.3); innen.put(g, priester(), *T.P(74.9, -1.6), ZA + 0.02, TA - 0.25)
        for (x, y, an) in ((ax + 6.5, 16.6, 1.6), (ax - 1.0, 16.6, 1.5), (ax + 2.5, -27.0, 1.2), (ax - 12.5, 3.0, 0.0), (ax + 10.2, -9.5, 3.3)): innen.put(g, priester(), *T.P(x, y), ZA + 0.02, TA + an)
        self.pr2 = T.P(ax + 9.7, 5.2); pb_ = priester(arms=((1.05, 0.9), (1.05, 0.9)), nod=0.25); ell(pb_, (0.36, 0.0, 1.08), (0.13, 0.13, 0.055), GOLDT); innen.put(g, pb_, *self.pr2, ZA + 0.02, TA + math.pi)    # Priester mit der Schale am Altar
        self.m_priester = R.mesh(g)
        # Heiligtum: dunkles Inneres vor dem Vorhang, zwei goldene Tuerfluegel, Kaiphas davor
        g = Geo(); T.kiste(g, XV + 0.955, -5 * ELLE, ZH, XV + 1.09, 5 * ELLE, ZH + 20 * ELLE, (0.035, 0.028, 0.022)); T.kiste(g, XV + 1.09, -0.5, ZH + 1.1, XV + 1.10, 0.5, ZH + 1.9, (1.0, 0.72, 0.38), 0.9); self.m_innen = R.mesh(g)
        g = Geo(); wl = 5 * ELLE; hl = 20 * ELLE; innen.rbox(g, (0, -0.06, 0), (wl - 0.02, 0.06, hl), GOLDT, 0.02)
        for k in range(4): innen.rbox(g, (0.22, -0.085, 0.35 + k * hl / 4), (wl - 0.24, 0.085, (k + 1) * hl / 4 - 0.25), tuple(c * 0.86 for c in GOLDT), 0.03)
        self.m_tuer = R.mesh(g); self.hs = P3(T.P(XV + 1.17, -wl), ZH); self.hn = P3(T.P(XV + 1.17, wl), ZH)
        self.geh_k = KG.Geher(Wt, lambda ph: KG.kaiphas_figur(walk=ph)); self.wK = np.array([[*T.P(x, 0), zT(x, 0) + 0.02] for x in np.arange(XV + 4.9, XV + 0.75, -0.1)])
        self.p_kai = P3(T.P(XV + 4.9, 0), zT(XV + 4.9, 0))
        # Stroeme: von den Toren zum Altarhof und zurueck
        self.strom = KG.Punkte(Wt, 900)
        self.wege = [KG.weg([P3(Eo.P(xo, 19.5), HOF), P3(T.P(178, 6), HOF), P3(T.P(165, 2), HOF + 2.9), P3(T.P(152, 2), ZF), P3(T.P(98, 2), ZF), P3(T.P(80, 2), ZA)], 2.0),
                     KG.weg([P3(Rs.P(100, 42), HOF), P3(Rs.P(110, 90), HOF), P3(T.P(178, -62), HOF), P3(T.P(178, -3), HOF), P3(T.P(165, -3), HOF + 2.9), P3(T.P(152, -3), ZF), P3(T.P(98, -3), ZF), P3(T.P(80, -3), ZA)], 2.0),
                     KG.weg([P3(T.P(-80, 130), HOF), P3(T.P(100, 110), HOF), P3(T.P(178, 62), HOF), P3(T.P(178, 5), HOF), P3(T.P(165, 4), HOF + 2.9), P3(T.P(152, 4), ZF), P3(T.P(98, 4), ZF), P3(T.P(80, 4), ZA)], 2.0)]
        self.s_ph = np.random.default_rng(8).random(900)
        self.schnitt_im = None

    # ---------------------------------------------------------------------------------------------------
    def familie_ort(self, ta):
        """-> dict: g (Ort der Gruppe), ang, s (Strecke fuer die Schrittphase), geht; Vater getrennt: v, vang, vs, vgeht; lamm (Ort, Winkel) oder None."""
        def auf(Wp, u):
            L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Wp[:, :2], axis=0), axis=1))]); s = float(np.clip(u, 0, 1)) * L[-1]; q, an = KG.auf_weg(Wp, s)
            i = int(np.clip(np.searchsorted(L, s, "right") - 1, 0, len(Wp) - 2)); q = np.array([q[0], q[1], max(Wp[i][2], Wp[i + 1][2]) if 0 < u < 1 else q[2]]); return q, an, s
        d = dict(v=None, lamm=None, geht=False, vgeht=False, vs=0.0)
        if ta < 349.5: d["g"], d["ang"], d["s"] = auf(self.wA, (ta - 326.3) / (349.5 - 326.3)); d["geht"] = True
        elif ta < 357.3: d["g"], d["ang"], d["s"] = auf(self.wB, ease(ramp(ta, 349.5, 357.3))); d["geht"] = ta < 357.0
        elif ta < 364.6: d["g"], d["ang"], d["s"] = np.array(self.wB[-1]), self.a_sued, 0.0
        elif ta < 366.8:
            d["g"], d["ang"], d["s"] = auf(self.wD, ease(ramp(ta, 364.6, 366.8))); d["geht"] = True
            if ta > 366.5: d["ang"] = self.a_sued
        elif ta < 372.0: d["g"], d["ang"], d["s"] = np.array(self.wD[-1]), self.a_sued, 0.0
        elif ta < 389.4: d["g"], d["ang"], d["s"] = auf(self.wF, ease(ramp(ta, 372.0, 389.4))); d["geht"] = ta < 389.2
        elif ta < 409.4:
            d["g"], d["ang"], d["s"] = np.array(self.wF[-1]), TA + math.pi, 0.0
            if ta < 396.4: d["v"], d["vang"], d["vs"] = auf(self.wG, ease(ramp(ta, 389.6, 396.4))); d["vgeht"] = 389.7 < ta < 396.2
            elif ta < 403.6: d["v"], d["vang"] = np.array(self.wG[-1]), TA + math.pi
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
        T = self.T; st = self.stand; al = self.W.altar; fa = 0.5 * (self.wA[0] + self.wA[-1])
        hx, hy = T.P(XV + 1.0, 15.0)
        if ta >= 450.4: return KG.fahrt([(450.4, (96, -62, 40, 330, 271, 43, 36)), (454.1, (70, -80, 40, 430, 268, 40, 36))], ta)          # unter dem Schnittbild hinaus in den Suedhof (Anschluss k06)
        return KG.fahrt([(326.3, (165, -20, HOF, 270, 273, 52, 36)), (332.4, (fa[0], fa[1], HOF + 2, 135, 300, 36, 34)), (349.5, (fa[0] - 3, fa[1] - 3, HOF + 2, 112, 306, 34, 34)),   # Anschluss k04; hinunter zur Familie
                         (357.0, (st[0] - 3, st[1] + 4, HOF + 3, 140, 174, 30, 34)), (364.0, (st[0] - 5, st[1] + 4, HOF + 3, 122, 178, 29, 34)), (371.5, (st[0] - 4, st[1] + 6, HOF + 3, 126, 182, 30, 34)),
                         (378.5, (*T.P(110, -8), HOF + 6, 400, 283, 50, 34)), (391.0, (*T.P(96, 0), HOF + 6, 370, 279, 49, 34)), (398.0, (al[0], al[1], ZA + 4, 190, 284, 36, 34)),
                         (408.0, (al[0], al[1], ZA + 6, 172, 290, 34, 34)), (414.0, (*T.P(110, 0), HOF + 6, 330, 282, 46, 34)), (420.0, (*T.P(110, 4), HOF + 6, 350, 276, 42, 34)),
                         (427.0, (hx, hy, ZH + 9, 150, 265, 23, 32)), (438.5, (hx, hy, ZH + 7, 112, 263, 22, 30)), (450.4, (hx, hy, ZH + 7, 100, 262, 22, 30))], ta)

    # ---------------------------------------------------------------------------------------------------
    def karte(self, o, ta):
        ka = pulse(ta, 349.6, 354.9, 0.6, 0.6)
        if ka <= 0: return
        im, px = self.W.karte.bild(35.05, 32.22, 3.9 - 0.15 * ramp(ta, 349.6, 354.9)); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        J = px(35.23, 31.78); N = px(35.30, 32.70); KG.strich(o, [N, J], ease(ramp(ta, 350.3, 351.5)), AMBER, 3.2, ka, luecke=7)
        o.dot(J, 7, AMBER, ka); o.text((J[0] + 18, J[1] - 8), "JERUSALEM", "Inter-Bold.otf", 28, AMBER, ka, "l", 2.5)
        o.dot(N, 5, TEXT, ka); o.text((N[0] + 150, N[1] - 60), "GALILEE", "Inter-Bold.otf", 34, TEXT, ka, "m", 8.0)
        a = ka * ramp(ta, 351.2, 351.6); m = ((N[0] + J[0]) / 2, (N[1] + J[1]) / 2); o.text((m[0] - 30, m[1] - 22), "≈ 100 KM", "Inter-Bold.otf", 40, AMBER, a, "r", 2.0)
        o.text((m[0] - 30, m[1] + 30), "four to five days on foot", "Inter-Medium.otf", 21, TEXT, a, "r", 0.8)
        q = px(34.2, 32.35); o.text(q, "MEDITERRANEAN", "Inter-Medium.otf", 18, (110, 140, 185), ka, "m", 5.0); q = px(35.58, 32.80); o.text((q[0] + 14, q[1] - 10), "SEA OF GALILEE", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        q = px(35.50, 31.45); o.text((q[0] + 22, q[1]), "DEAD SEA", "Inter-Medium.otf", 16, (110, 140, 185), ka, "l", 1.5)
        o.text((96, 1000), "TODAY'S COASTLINES", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9, "l", 1.5)

    def warntafel(self, o, ta):
        a = pulse(ta, 378.6, 388.6, 0.5, 0.5)
        if a <= 0: return
        x0, y0, w, h = 1170, 250, 640, 330; lay = o._layer(); d = ImageDraw.Draw(lay)
        d.rounded_rectangle([(x0 - 8) * QS, (y0 - 2) * QS, (x0 + w + 8) * QS, (y0 + h + 14) * QS], 10 * QS, fill=(2, 4, 9, int(120 * a)))
        d.rounded_rectangle([x0 * QS, y0 * QS, (x0 + w) * QS, (y0 + h) * QS], 5 * QS, fill=(203, 192, 168, int(250 * a)), outline=(120, 108, 88, int(255 * a)), width=3 * QS)
        o.im.alpha_composite(lay); o.used = True; ink = (84, 40, 30)
        Z = ["NO FOREIGNER MAY ENTER", "WITHIN THE BARRIER", "AROUND THE SANCTUARY.", "WHOEVER IS CAUGHT", "WILL HAVE HIMSELF TO BLAME", "FOR HIS DEATH."]
        for i, s in enumerate(Z):
            rot = ta >= 381.2 and i >= 3                                                                           # "… will pay with his life"
            o.text((x0 + w / 2, y0 + 30 + i * 46), s, "Inter-Bold.otf", 31, (150, 30, 22) if rot else ink, a * ramp(ta, 378.8 + 0.12 * i, 379.2 + 0.12 * i), "m", 3.0, shadow=False)
        o.plate((x0, y0 + h + 12, x0 + w, y0 + h + 50), 0.9 * a); o.text((x0 + 18, y0 + h + 21), "WARNING INSCRIPTION OF THE TEMPLE  ·  Greek, here in translation", "Inter-Medium.otf", 17, TEXT, a, "l", 1.0, shadow=False)
        b = a * ramp(ta, 386.0, 386.5); o.plate((x0, y0 + h + 58, x0 + w, y0 + h + 108), 0.9 * b); o.text((x0 + 18, y0 + h + 70), "FOUND IN JERUSALEM, 1871  ·  today in Istanbul", "Inter-Bold.otf", 21, AMBER, b, "l", 1.0, shadow=False)

    def grundriss(self, o, ta):
        """Das Heiligtum im Grundriss (das Modell hat kein Inneres): Vorhalle – Heiliges – Allerheiligstes. Masse nach Mischna Middot 4."""
        a = pulse(ta, 422.6, 454.1, 0.7, 0.01)
        if a <= 0: return
        x0, y0, w, h = 960, 500, 900, 500; o.plate((x0, y0, x0 + w, y0 + h), 0.92 * a)
        o.text((x0 + 24, y0 + 16), "THE SANCTUARY  ·  floor plan", "Inter-Bold.otf", 22, TEXT, a, "l", 1.5, shadow=False)
        k = 8.0; cy = y0 + 262; xe = x0 + w - 200                                                                 # 1 Elle = 5,6 Bildpunkte; Eingang rechts (Osten)
        X = lambda e: xe - e * k; lay = o._layer(); d = ImageDraw.Draw(lay); A = int(255 * a)
        def rect(e0, e1, hw, fill, outline=(150, 165, 195), wd=2): d.rectangle([X(e1) * QS, (cy - hw * k) * QS, X(e0) * QS, (cy + hw * k) * QS], fill=(*fill, A), outline=(*outline, A), width=wd * QS)
        rect(0, 11, 14, (40, 48, 66)); rect(11, 51, 10, (58, 52, 40)); hell = ramp(ta, 423.8, 424.6); rect(51, 71, 10, (6, 8, 13), outline=tuple(int(150 + (v - 150) * hell) for v in (255, 184, 70)), wd=2 + int(2 * hell))
        d.rectangle([X(11.4) * QS, (cy - 5 * k) * QS, X(10.6) * QS, (cy + 5 * k) * QS], fill=(9, 14, 25, A)); d.rectangle([X(0.4) * QS, (cy - 5 * k) * QS, X(-0.4) * QS, (cy + 5 * k) * QS], fill=(9, 14, 25, A))   # Eingaenge
        for yy in np.linspace(-9.5, 9.5, 12)[::1]: d.line([X(51) * QS, (cy + yy * k) * QS, X(51) * QS, (cy + (yy + 0.9) * k) * QS], fill=(150, 70, 170, A), width=4 * QS)     # Vorhang
        o.im.alpha_composite(lay); o.used = True
        o.text((X(5.5), cy + 14 * k + 10), "PORCH", "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 1.0, shadow=False)
        o.text((X(31), cy - 12), "HOLY PLACE", "Inter-Bold.otf", 24, TEXT, a, "m", 1.5, shadow=False); o.text((X(31), cy + 10 * k + 10), "lampstand · table · incense altar", "Inter-Medium.otf", 18, TEXT_DIM, a, "m", 0.5, shadow=False)
        o.text((X(51), cy - 10 * k - 30), "VEIL", "Inter-Medium.otf", 18, (190, 120, 210), a, "m", 1.0, shadow=False)
        b = a * ramp(ta, 424.0, 424.6); o.text((X(61), cy - 10 * k - 78), "HOLY OF HOLIES", "Inter-Bold.otf", 30, AMBER, b, "m", 1.5, shadow=False)
        o.text((X(71), cy + 10 * k + 40), "20 × 20 cubits  ·  about 10 m each way", "Inter-Medium.otf", 18, AMBER, b, "l", 0.5, shadow=False)
        o.text((X(61), cy - 10), "EMPTY", "Inter-Bold.otf", 22, TEXT_DIM, a * ramp(ta, 426.6, 427.1), "m", 3.0, shadow=False)
        o.text((xe + 26, cy - 44), "EAST", "Inter-Medium.otf", 16, TEXT_DIM, a, "l", 1.0, shadow=False); o.text((xe + 26, cy - 20), "court of", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 0.5, shadow=False); o.text((xe + 26, cy + 2), "the priests", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 0.5, shadow=False)
        # "the high priest" 438,9 · "Caiaphas goes in alone" 441,9 · "he stands between this people and their God" 450,7
        c = a * ramp(ta, 438.9, 439.4); u = ease(ramp(ta, 441.9, 445.6)); kx = X(-7 + 66 * u); o.dot((kx, cy), 9, AMBER, c); self.kdot = (kx, cy)
        if u < 0.05: o.text((kx, cy + 16), "CAIAPHAS", "Inter-Bold.otf", 17, AMBER, c, "m", 1.0, shadow=False)
        e = a * ramp(ta, 450.7, 451.3)
        if e > 0:
            KG.strich(o, [(xe + 20, cy), (X(-7 + 66) + 12, cy)], ease(ramp(ta, 450.7, 451.9)), AMBER, 2.4, e, luecke=5)
            o.text((xe + 26, cy + 44), "THE PEOPLE", "Inter-Bold.otf", 18, TEXT, e, "l", 1.0, shadow=False)
        o.text((x0 + 24, y0 + h - 34), "Dimensions: Mishnah Middot 4  ·  1 cubit ≈ 0.52 m", "Inter-Medium.otf", 16, TEXT_DIM, a * 0.9, "l", 0.5, shadow=False)

    # ---------------------------------------------------------------------------------------------------
    def frame(self, t):
        R = self.R; Wt = self.W; ta = A0 + t; cam = self.kamera(ta)
        pv, ang, pr, geht = self.familie_ort(ta); am_stand = 350.6 <= ta < 372.0
        Mf = innen.place(pv[0], pv[1], pv[2] + 0.03, ang); Mr = innen.place(pr[0], pr[1], pr[2] + 0.03, ang if not am_stand else self.Rs.a - 2.2)
        def figuren(hell, f=1.0):
            hell(f); R.draw(self.m_stand, M=self.Mst)
            if am_stand: R.draw(self.m_vater, M=innen.place(pv[0] - 0.45, pv[1] - 0.2, HOF + 0.03, ang)); R.draw(self.m_rest, M=Mr)
            elif ta < 350.6 or ta >= 412.0 or ta < 391.5: R.draw(self.m_gang[int(ta * 1.7 * 8) % 8] if geht else self.m_gang[0], M=Mf)
            hell(1.0)
        # Lupen: Familie (328,6–348,6) · Wechsler (359,5–364,6) · Lamm (367,1–369,2) · Tauben (369,3–371,9) · Kaiphas (439,2–449,5)
        aF = pulse(ta, 333.0, 348.9, 0.5, 0.6); aW = pulse(ta, 359.5, 366.9, 0.4, 0.3); aL = pulse(ta, 367.0, 369.25, 0.3, 0.25); aT = pulse(ta, 369.3, 371.9, 0.3, 0.4); aK = pulse(ta, 439.2, 449.6, 0.5, 0.6)
        L = None; ex = lambda hell: figuren(hell, 2.0 if ta < 350 else 1.5)
        if aF > 0: L = Wt.lupenbild(KG.lupencam(pv, 90 - math.degrees(ang) + 180 + 30 - 12 * ramp(ta, 333.0, 348.9), 9.0, 11.0, 0.92, 24), t, extra=ex, volk=False)
        elif aW > 0: L = Wt.lupenbild(KG.lupencam(self.p_tisch, self.az_s - 24 + 6 * ramp(ta, 359.5, 366.9), 13.0, 8.2, 0.95, 24), t, extra=ex, volk=False)
        elif aL > 0: L = Wt.lupenbild(KG.lupencam(self.p_lamm, self.az_s + 10, 13.0, 6.4, 0.60, 24), t, extra=ex, volk=False)
        elif aT > 0: L = Wt.lupenbild(KG.lupencam(self.p_taube, self.az_s - 12, 10.0, 4.6, 0.95, 24), t, extra=ex, volk=False)
        elif aK > 0: L = Wt.lupenbild(KG.lupencam(Wt.kp, 250 + 8 * ramp(ta, 439.2, 449.6), 5.0, 6.6, 1.02), t, kaiphas=2.3)

        hell = Wt.bild(cam, t); figuren(hell)
        # Marken der Familie
        a = ramp(ta, 327.2, 328.0) * (1 - ramp(ta, 419.2, 420.0))
        if a > 0:
            gr = 2.2 + 1.2 * ramp(ta, 374.0, 378.0); dz = 2.6
            if am_stand or ta < 350.6 or ta >= 412.0 or ta < 391.5: P = [(pv[0], pv[1], pv[2] + dz)]
            else: P = [(pv[0], pv[1], pv[2] + dz), (pr[0] + 2.5, pr[1] + 2.5, pr[2] + dz)]
            self.pk.draw(np.array(P), gr * a, BERN, emis=0.45)
        # die Ringe
        Lr = lambda ln, t0, t1, w=3.0: R.line(ln, BERN, w, pulse(ta, t0, t1, 0.5, 0.8), emis=2.3, to=ease(ramp(ta, t0, t0 + 1.2)), depth="vorn", vor=0.03)
        Lr(self.l_hof, 374.5, 381.0); Lr(self.l_soreg, 378.3, 388.8, 3.6); Lr(self.l_frau, 388.9, 396.0); Lr(self.l_prie, 392.2, 399.0, 2.4); Lr(self.l_altar, 393.8, 408.0, 3.2)
        a = pulse(ta, 381.2, 388.6, 0.4, 0.6); R.line(self.l_soreg, (1.0, 0.33, 0.27), 4.2, a * 0.0, emis=2.4, depth="vorn", vor=0.03)
        # "tens of thousands of families are doing the same thing this week" 416,0
        a = pulse(ta, 415.6, 421.5, 0.8, 1.0)
        if a > 0:
            P = []
            for k, (Wp, u) in enumerate(self.wege):
                ph = self.s_ph[k::3]; s = ((ph + (ta - 410.0) * 0.045) % 1.0); s = np.where(s < 0.5, s * 2, 2 - s * 2) * u[-1]                     # hin und zurueck
                q = np.stack([np.interp(s, u, Wp[:, j]) for j in range(3)], 1); q[:, :2] += np.random.default_rng(k).normal(0, 1.4, (len(q), 2)); q[:, 2] += 2.0; P.append(q)
            self.strom.draw(np.concatenate(P), 1.15 * a, BERN, emis=0.3 * a)
        Wt.schluss(cam, t)

        o = Overlay(cam)
        if L is not None:
            pk3 = (pv[0], pv[1], pv[2] + 3.6)
            if aF > 0: KG.lupe(o, L, (1500, 600), 190, o.cam.px(pk3), aF, AMBER, "A PILGRIM FAMILY", "days on the road to offer a sacrifice", seite="u")
            elif aW > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(0, 0, 2.0)), aW, AMBER, "MONEY CHANGERS", None, seite="u")
            elif aL > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(-3.6, 1.6, 1.5)), aL, AMBER, "A LAMB", "the Passover sacrifice", seite="u")
            elif aT > 0: KG.lupe(o, L, (1500, 520), 190, o.cam.px(self.loc(-6.6, 1.2, 1.6)), aT, AMBER, "TWO DOVES", "the offering of the poor", seite="u")
        g0 = self.g0; KG.schild(o, (g0[0] + 17, g0[1] + 2, HOF + 14), "EAST GATE", pulse(ta, 328.3, 333.4, 0.4, 0.5), dx=-110, dy=-90, size=26)
        KG.tafel(o, "THANKS  ·  FORGIVENESS", "the two great reasons for a sacrifice", pulse(ta, 345.6, 349.6, 0.4, 0.4))
        self.karte(o, ta)
        KG.schild(o, self.p_markt, "COURT OF THE GENTILES", pulse(ta, 355.6, 359.0, 0.4, 0.4), dx=130, dy=-150, size=30, fill=AMBER, sub="open to everyone" if ta >= 357.2 else None)
        KG.tafel(o, "TYRIAN SILVER", "the coin the temple accepts  ·  everything else is changed here", pulse(ta, 361.4, 366.9, 0.4, 0.4))
        KG.schild(o, self.p_hof, "COURT OF THE GENTILES", pulse(ta, 374.6, 378.3, 0.4, 0.4), dx=110, dy=120, size=26, fill=AMBER, sub="open to everyone")
        KG.schild(o, self.p_soreg, "THE BARRIER", pulse(ta, 378.5, 388.6, 0.4, 0.5), dx=90, dy=150, size=28, fill=AMBER, sub="Jews only beyond this line")
        self.warntafel(o, ta)
        KG.schild(o, self.p_frau, "COURT OF THE WOMEN", pulse(ta, 389.2, 396.6, 0.4, 0.5), dx=120, dy=170, size=28, fill=AMBER)
        KG.schild(o, self.p_alt, "THE ALTAR", pulse(ta, 394.2, 407.6, 0.4, 0.6), dx=-130, dy=-150, size=32, fill=AMBER, sub="priests only" if ta >= 396.7 else None)
        KG.tafel(o, "PASSOVER NIGHT", "the lamb is eaten at home, in memory of the exodus from Egypt", pulse(ta, 409.6, 415.8, 0.4, 0.4))
        KG.schild(o, self.p_front, "THE SANCTUARY", pulse(ta, 420.6, 426.5, 0.5, 0.5), dx=-150, dy=-120, size=32, fill=AMBER)
        self.kdot = None; self.grundriss(o, ta)
        if L is not None and aK > 0: KG.lupe(o, L, (1640, 330), 150, self.kdot, aK, AMBER, "CAIAPHAS", None, seite="l")
        a = pulse(ta, 434.6, 449.5, 0.4, 0.5); KG.tafel(o, "ONE DAY A YEAR", "the Day of Atonement (Yom Kippur)" if ta >= 436.4 else None, a)
        ua = ramp(ta, 420.2, 421.0); KG.uhr(o, 1, ua, marke=(5, "PASSOVER", 1.0))
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 326.3, 326.7) * (1 - ramp(ta, 453.7, 454.1)))

if __name__ == "__main__": run(Szene())
