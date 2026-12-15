"""Leben im Lechfeld-Modell: Kleinigkeiten, die von selbst geschehen (nicht vom Sprecher verlangt), passend zu Ort und Zeit (Oktober 1914).
PLAUSIBEL/ANGENOMMEN, soweit nicht anders vermerkt: Wanderschaeferei auf der Lechfeldheide, Herbstpfluegen und Vieh auf den Fluren westlich der Bahn,
Fuhrwerke auf der Chaussee, Zugverkehr am Bahnhof Lager Lechfeld, berittene Offiziere bei den Kolonnen, Dohlen am Wasserturm, Gaense und Kinder im Dorf
Graben, Doppeldecker ueber der Heide (Flugbetrieb im Lechfeld seit 1912 belegt; Flugzeugmuster angenommen). statisch() stellt feste Dinge ins Weltnetz,
Leben.zeichne() bewegt alles Uebrige nach der Szenenzeit t (Sekunden)."""
import math, numpy as np
import drei, innen as I, front, heimat
from drei import Geo

HOLZ = (0.33, 0.24, 0.15)

def _rumpf(g, prof, c, breit=1.0, n=12):
    """Drehkoerper laengs x (prof = [(Radius, x), ...]), in y auf breit gestaucht."""
    b = Geo(); b.revolve([(r_, x_) for (r_, x_) in prof], n, c); I.add(g, b, I.sc(1, breit, 1) @ I.ry(math.pi / 2)); return g
def _bein(g, o, lang, c, huf, ph=None, vorn=True, d=0.062, amp=1.0):
    """Bein mit Gelenk: o = Ansatz, ph = Gangphase (None = steht). Schwung nach vorn/hinten, Knie beugt im Schwung."""
    a = 0.0 if ph is None else 0.42 * amp * math.sin(ph); k = 0.0 if ph is None else max(0.0, math.cos(ph)) * 0.75 * amp; l1, l2 = lang * 0.52, lang * 0.48
    kn = (o[0] + l1 * math.sin(a), o[1], o[2] - l1 * math.cos(a)); b = a - k * (1 if vorn else -1) * 0.9
    fu = (kn[0] + l2 * math.sin(b), kn[1], max(0.03, kn[2] - l2 * math.cos(b))); I.limb(g, o, kn, d * 1.25, d * 0.80, c, 6); I.limb(g, kn, fu, d * 0.78, d * 0.62, c * 0.92, 6)
    I.limb(g, (fu[0], fu[1], fu[2] + 0.05), (fu[0] + 0.02, fu[1], fu[2] - 0.03), d * 0.80, d * 0.95, huf, 6)
def _l(a, b, k): return tuple(np.asarray(a, float) * (1 - k) + np.asarray(b, float) * k)
def pferd(col=(0.30, 0.20, 0.13), kopf_unten=False, gang=None, geschirr=False, amp=1.0):
    """Pferd, Blick +x, Hufe auf z = 0, Widerrist 1,55 m. gang = Phase des Schritts (Bogenmass) oder None; geschirr = Kummet und Straenge."""
    g = Geo(); c = np.asarray(col, float); dk = c * 0.42; z0 = 1.12
    b = Geo(); _rumpf(b, [(0.0, -0.88), (0.24, -0.85), (0.36, -0.62), (0.37, -0.30), (0.34, 0.05), (0.365, 0.40), (0.33, 0.66), (0.19, 0.82), (0.0, 0.84)], c, 0.80, 12); I.add(g, b, I.tr(0, 0, z0))
    wi = (0.52, 0, z0 + 0.25); ku_ = float(kopf_unten); hp = _l((1.00, 0, 1.88), (1.10, 0, 0.60), ku_); I.limb(g, wi, hp, 0.25, 0.135, c, 8)                                   # Hals
    mu = (hp[0] + 0.40 - 0.10 * ku_, 0, hp[2] - 0.34 + 0.04 * ku_); I.limb(g, (hp[0] - 0.06, 0, hp[2] + 0.02), mu, 0.135, 0.075, c * 0.97, 8); g.sphere(mu, 0.078, c * 0.72, 0.0, 6, 4)  # Kopf, Maul
    for sd in (-1, 1): I.limb(g, (hp[0] - 0.02, sd * 0.07, hp[2] + 0.08), (hp[0] - 0.06, sd * 0.09, hp[2] + 0.24), 0.035, 0.012, c * 0.8, 4); g.sphere(mix3(hp, mu, 0.32, sd * 0.105, 0.03), 0.022, (0.05, 0.04, 0.04), 0.0, 5, 3)
    dn = np.array((hp[0] - wi[0], hp[2] - wi[2])); dn /= np.linalg.norm(dn); no = (-dn[1], dn[0])                                                             # Maehne: Kamm laengs des Halses
    for k in range(12): q = k / 11.0; p = (wi[0] + (hp[0] - wi[0]) * q + no[0] * (0.20 - 0.09 * q), 0, wi[2] + (hp[2] - wi[2]) * q + no[1] * (0.20 - 0.09 * q)); g.sphere(p, 0.062, dk, 0.0, 5, 3)
    g.box((hp[0] - 0.02, -0.03, hp[2] + 0.02), (hp[0] + 0.14, 0.03, hp[2] + 0.12), dk)                                                                          # Schopf
    sw = 0.0 if gang is None else 0.12 * math.sin(gang * 2); I.limb(g, (-0.80, 0, z0 + 0.20), (-0.98, sw, z0 - 0.02), 0.05, 0.06, dk, 5); I.limb(g, (-0.98, sw, z0 - 0.02), (-1.02, sw * 1.6, 0.42), 0.07, 0.025, dk, 5)   # Schweif
    for (lx, vorn, ph0) in ((0.56, True, 0.0), (-0.62, False, math.pi / 2)):
        for sd in (-1, 1): _bein(g, (lx, sd * 0.15, z0 - 0.12), z0 - 0.12, c * 0.86, (0.10, 0.09, 0.08), None if gang is None else gang + ph0 + (0 if sd < 0 else math.pi), vorn, 0.082, amp)
    if geschirr:
        ku = Geo(); ku.revolve([(0.30, -0.06), (0.37, 0.0), (0.30, 0.06)], 12, (0.13, 0.10, 0.08)); I.add(g, ku, I.tr(0.50, 0, z0 + 0.10) @ I.ry(math.pi / 2 - 0.35) @ I.sc(1.15, 0.82, 1))
        for sd in (-1, 1): I.limb(g, (0.42, sd * 0.27, z0), (-1.6, sd * 0.33, z0 - 0.22), 0.014, 0.014, (0.14, 0.11, 0.08), 4); g.box((-0.20, sd * 0.25 - 0.01, z0 - 0.02), (-0.14, sd * 0.25 + 0.01, z0 + 0.31), (0.16, 0.12, 0.09))
        g.box((-0.20, -0.25, z0 + 0.29), (-0.14, 0.25, z0 + 0.31), (0.16, 0.12, 0.09))
    return g
def mix3(a, b, k, y, dz): return (a[0] + (b[0] - a[0]) * k, y, a[2] + (b[2] - a[2]) * k + dz)

def reiter(mann):
    """Nur Sattel und Reiter; das Pferd kommt als Gangphase dazu (Leben.m_ross)."""
    g = Geo(); g.box((-0.32, -0.29, 1.44), (0.28, 0.29, 1.52), (0.20, 0.14, 0.09)); g.box((-0.36, -0.31, 1.30), (0.32, 0.31, 1.45), (0.36, 0.38, 0.33)); I.put(g, mann, -0.05, 0.0, 1.40); return g

def schaf(grast=False, dunkel=False, gang=None, amp=1.0):
    """Schaf (Landschaf, hornlos): wolliger Rumpf aus mehreren Ballen, dunkles Gesicht und Beine, Haengeohren."""
    g = Geo(); w = np.array((0.40, 0.36, 0.30)) if dunkel else np.array((0.80, 0.77, 0.68)); du = np.array((0.20, 0.17, 0.15)); b = Geo(); b.sphere((0, 0, 0), 0.29, w, 0.0, 9, 6); I.add(g, b, I.tr(0, 0, 0.56) @ I.sc(1.5, 0.95, 0.92))
    for (x_, y_, z_, r_) in ((-0.30, 0, 0.62, 0.21), (0.28, 0, 0.64, 0.20), (0.0, 0.10, 0.70, 0.20), (0.0, -0.10, 0.70, 0.20), (-0.15, 0, 0.74, 0.17), (0.40, 0, 0.58, 0.14)): g.sphere((x_, y_, z_), r_, w * (0.96 + 0.06 * ((x_ * 7) % 1)), 0.0, 7, 5)
    hp = _l((0.55, 0, 0.74), (0.56, 0, 0.26), float(grast)); I.limb(g, (0.40, 0, 0.62), hp, 0.11, 0.085, w * 0.9, 6); mu = (hp[0] + 0.15, 0, hp[2] - 0.08); I.limb(g, hp, mu, 0.085, 0.05, du, 6)
    for sd in (-1, 1): I.limb(g, (hp[0] - 0.02, sd * 0.07, hp[2] + 0.04), (hp[0] - 0.05, sd * 0.16, hp[2] - 0.02), 0.03, 0.02, du, 4)
    for (lx, vorn, ph0) in ((0.24, True, 0.0), (-0.26, False, math.pi / 2)):
        for sd in (-1, 1): _bein(g, (lx, sd * 0.12, 0.40), 0.40, du, du * 0.7, None if gang is None else gang + ph0 + (0 if sd < 0 else math.pi), vorn, 0.03, amp)
    I.limb(g, (-0.42, 0, 0.62), (-0.50, 0, 0.44), 0.04, 0.025, w * 0.9, 4); return g

def kuh(grast=False, gang=None, amp=1.0, joch=False, farbe=(0.50, 0.43, 0.35)):
    """Allgaeuer Braunvieh: graubraun, helles Maul, kurze Hoerner, Euter, Schwanzquaste."""
    g = Geo(); c = np.array(farbe, float); z0 = 1.02; b = Geo(); _rumpf(b, [(0.0, -0.95), (0.26, -0.92), (0.36, -0.6), (0.38, -0.1), (0.35, 0.4), (0.30, 0.72), (0.0, 0.86)], c, 0.82, 12); I.add(g, b, I.tr(0, 0, z0))
    hp = _l((1.10, 0, z0 + 0.30), (1.12, 0, 0.42), float(grast)); I.limb(g, (0.66, 0, z0 + 0.12), hp, 0.22, 0.16, c * 0.96, 7); mu = (hp[0] + 0.34, 0, hp[2] - 0.16); I.limb(g, hp, mu, 0.155, 0.10, c * 0.92, 7); g.sphere(mu, 0.10, (0.78, 0.72, 0.64), 0.0, 6, 4)
    for sd in (-1, 1): I.limb(g, (hp[0], sd * 0.11, hp[2] + 0.10), (hp[0] + 0.08, sd * 0.24, hp[2] + 0.24), 0.028, 0.010, (0.85, 0.82, 0.72), 4); I.limb(g, (hp[0] - 0.04, sd * 0.13, hp[2] + 0.04), (hp[0] - 0.08, sd * 0.28, hp[2] + 0.02), 0.04, 0.03, c * 0.8, 4)
    g.sphere((-0.45, 0, z0 - 0.38), 0.15, (0.80, 0.66, 0.60), 0.0, 6, 4); I.limb(g, (-0.92, 0, z0 + 0.25), (-1.02, 0, 0.42), 0.03, 0.02, c * 0.8, 4); g.sphere((-1.02, 0, 0.36), 0.06, c * 0.4, 0.0, 5, 3)
    for (lx, vorn, ph0) in ((0.58, True, 0.0), (-0.70, False, math.pi / 2)):
        for sd in (-1, 1): _bein(g, (lx, sd * 0.19, z0 - 0.18), z0 - 0.18, c * 0.82, (0.14, 0.12, 0.10), None if gang is None else gang + ph0 + (0 if sd < 0 else math.pi), vorn, 0.07, amp)
    if joch:                                                                                                                             # Zugkuh: Stirnjoch hinter den Hoernern, Straenge nach hinten
        I.limb(g, (hp[0] - 0.02, -0.2, hp[2] + 0.13), (hp[0] - 0.02, 0.2, hp[2] + 0.13), 0.045, 0.045, (0.30, 0.21, 0.12), 6)
        for sd in (-1, 1): I.limb(g, (hp[0] - 0.02, sd * 0.2, hp[2] + 0.10), (-1.5, sd * 0.36, z0 - 0.25), 0.014, 0.014, (0.16, 0.12, 0.09), 4)
    return g
def hund(gang=None, amp=1.0):
    """Altdeutscher Huetehund: schwarz, schlank, Haengeohren, Rute."""
    g = Geo(); c = np.array((0.13, 0.11, 0.10)); z0 = 0.44; b = Geo(); _rumpf(b, [(0.0, -0.36), (0.10, -0.34), (0.125, -0.1), (0.14, 0.18), (0.11, 0.34), (0.0, 0.38)], c, 0.85, 8); I.add(g, b, I.tr(0, 0, z0))
    hp = (0.42, 0, z0 + 0.20); I.limb(g, (0.28, 0, z0 + 0.04), hp, 0.10, 0.08, c, 6); mu = (hp[0] + 0.17, 0, hp[2] - 0.05); I.limb(g, hp, mu, 0.08, 0.04, c * 1.2, 6)
    for sd in (-1, 1): I.limb(g, (hp[0] - 0.02, sd * 0.06, hp[2] + 0.05), (hp[0] - 0.04, sd * 0.10, hp[2] - 0.04), 0.03, 0.02, c * 0.8, 4)
    sw = 0.0 if gang is None else 0.10 * math.sin(gang * 2); I.limb(g, (-0.34, 0, z0 + 0.04), (-0.58, sw, z0 + 0.16), 0.035, 0.02, c, 4)
    for (lx, vorn, ph0) in ((0.24, True, 0.0), (-0.26, False, math.pi / 2)):
        for sd in (-1, 1): _bein(g, (lx, sd * 0.075, z0 - 0.05), z0 - 0.05, c * 1.1, c * 0.7, None if gang is None else gang + ph0 + (0 if sd < 0 else math.pi), vorn, 0.028, amp)
    return g
def huhn(pickt=0.0, gang=None, farbe=(0.62, 0.36, 0.18)):
    g = Geo(); c = np.array(farbe, float); b = Geo(); b.sphere((0, 0, 0), 0.11, c, 0.0, 7, 5); I.add(g, b, I.tr(0, 0, 0.24) @ I.ry(-0.25) @ I.sc(1.45, 1.0, 1.0)); kp = _l((0.14, 0, 0.42), (0.22, 0, 0.10), pickt)
    I.limb(g, (0.09, 0, 0.28), kp, 0.06, 0.045, c, 5); g.sphere(kp, 0.05, c * 1.05, 0.0, 6, 4); I.limb(g, (kp[0] + 0.03, 0, kp[2] - 0.01), (kp[0] + 0.085, 0, kp[2] - 0.03), 0.018, 0.004, (0.85, 0.62, 0.20), 4); g.sphere((kp[0], 0, kp[2] + 0.05), 0.022, (0.75, 0.14, 0.12), 0.0, 4, 3)
    I.limb(g, (-0.14, 0, 0.28), (-0.24, 0, 0.42), 0.07, 0.03, c * 0.75, 5); a = 0.0 if gang is None else 0.5 * math.sin(gang)
    for sd in (-1, 1): I.limb(g, (0.0, sd * 0.04, 0.17), (0.09 * a * sd, sd * 0.04, 0.02), 0.014, 0.012, (0.80, 0.60, 0.22), 4)
    return g

def gans():
    g = Geo(); b = Geo(); b.sphere((0, 0, 0), 0.16, (0.94, 0.94, 0.92), 0.0, 6, 4); I.add(g, b, I.tr(0, 0, 0.27) @ I.sc(1.5, 1, 1)); I.limb(g, (0.18, 0, 0.32), (0.26, 0, 0.60), 0.04, 0.03, (0.94, 0.94, 0.92), 4)
    g.sphere((0.28, 0, 0.62), 0.045, (0.94, 0.94, 0.92), 0.0, 5, 3); g.box((0.31, -0.015, 0.60), (0.39, 0.015, 0.63), (0.90, 0.55, 0.15)); return g

def vogel(ang, auf):
    """Kraehe/Dohle im Flug, Flugrichtung ang; auf = Fluegel oben."""
    g = Geo(); c = (0.07, 0.07, 0.08); g.box((-0.22, -0.05, -0.04), (0.20, 0.05, 0.05), c); dz = 0.16 if auf else -0.10
    g.tris([[(0.10, 0.04, 0.0), (-0.12, 0.04, 0.0), (-0.04, 0.52, dz)], [(-0.12, -0.04, 0.0), (0.10, -0.04, 0.0), (-0.04, -0.52, dz)], [(-0.12, 0.04, 0.0), (0.10, 0.04, 0.0), (-0.04, 0.52, dz)], [(0.10, -0.04, 0.0), (-0.12, -0.04, 0.0), (-0.04, -0.52, dz)]], c)
    return heimat.gedreht(g, ang)

LOK_M = I.tr(4.6, 0, 0.15) @ I.rz(math.pi)                                     # bahn.lok (Spitze x = 0, faehrt nach -x) -> Mass dieser Lok (faehrt nach +x, Schiene z = 0,30)
def lok(raeder=True):
    """Kleine bayerische Schlepptenderlok (Sinnbild), Fahrtrichtung +x, Schienen auf z = 0.3."""
    import drei as _d
    if _d.LOOK:
        import bahn; g = Geo(); I.add(g, bahn.lok(raeder), LOK_M); return g
    g = Geo(); gr = (0.10, 0.20, 0.15); sw = (0.08, 0.08, 0.09); I.limb(g, (-1.5, 0, 2.3), (4.2, 0, 2.3), 1.05, 1.05, gr, 14); g.box((-4.0, -1.4, 1.1), (-1.5, 1.4, 3.9), gr); g.box((-4.1, -1.5, 3.9), (-1.4, 1.5, 4.05), sw)
    g.box((-4.0, -1.3, 0.9), (4.6, 1.3, 1.3), sw); I.limb(g, (3.3, 0, 3.2), (3.3, 0, 4.5), 0.28, 0.36, sw, 8); I.limb(g, (1.2, 0, 3.2), (1.2, 0, 3.8), 0.4, 0.3, front.MESSING, 8)
    for wx in (-3.0, -0.6, 1.2, 3.0):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 1.0), (wx, sy + 0.08, 1.0), 0.75 if abs(wx) < 2 else 0.5, 0.75 if abs(wx) < 2 else 0.5, (0.40, 0.10, 0.08), 12)
    g.box((-10.0, -1.35, 1.0), (-4.6, 1.35, 3.1), gr); g.box((-9.7, -1.1, 3.1), (-5.0, 1.1, 3.4), (0.05, 0.05, 0.05))                                              # Tender mit Kohle
    for wx in (-9.0, -7.3, -5.6):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 0.85), (wx, sy + 0.08, 0.85), 0.5, 0.5, (0.40, 0.10, 0.08), 10)
    return g

def waggon(art):
    g = Geo()
    if art == "p": g.box((-5.2, -1.4, 1.0), (5.2, 1.4, 3.6), (0.14, 0.28, 0.18)); g.box((-5.3, -1.5, 3.6), (5.3, 1.5, 3.85), (0.60, 0.60, 0.58)); [g.box((-4.6 + k * 1.15, s_ * 1.41, 2.2), (-3.9 + k * 1.15, s_ * 1.45, 3.1), (0.75, 0.80, 0.85)) for k in range(9) for s_ in (-1, 1)]
    else: g.box((-4.3, -1.35, 1.0), (4.3, 1.35, 3.5), (0.42, 0.24, 0.18)); g.box((-4.4, -1.45, 3.5), (4.4, 1.45, 3.75), (0.25, 0.25, 0.27)); [g.box((-1.1, s_ * 1.36, 1.1), (1.1, s_ * 1.40, 3.2), (0.33, 0.19, 0.14)) for s_ in (-1, 1)]
    for wx in (-3.0, 3.0):
        for sy in (-0.95, 0.9): I.limb(g, (wx, sy, 0.75), (wx, sy + 0.08, 0.75), 0.45, 0.45, (0.15, 0.15, 0.16), 10)
    return g

def doppeldecker():
    """Doppeldecker von 1914 (Sinnbild, Rumpf mit Zugpropeller), Flugrichtung +x. Leinen hell, Eisernes Kreuz auf dem Oberfluegel."""
    g = Geo(); le = (0.84, 0.80, 0.66); ho = (0.50, 0.36, 0.20)
    for z in (0.0, 1.7): g.box((-0.2, -6.0, z), (1.5, 6.0, z + 0.10), le)
    for y in (-4.6, -2.3, 2.3, 4.6):
        for x in (0.0, 1.3): I.limb(g, (x, y, 0.1), (x, y, 1.7), 0.04, 0.04, ho, 4)
    I.limb(g, (2.3, 0, 0.6), (-4.6, 0, 0.75), 0.42, 0.14, le, 8); g.box((-5.3, -1.8, 0.74), (-4.2, 1.8, 0.80), le); g.box((-5.3, -0.03, 0.78), (-4.5, 0.03, 1.75), le); g.sphere((0.3, 0, 1.1), 0.2, (0.3, 0.22, 0.15), 0.0, 6, 4)
    for s_ in (-0.8, 0.8): I.limb(g, (0.8, s_, 0.0), (1.0, s_, -1.1), 0.04, 0.04, ho, 4); I.limb(g, (1.0, s_ - 0.06, -1.1), (1.0, s_ + 0.06, -1.1), 0.36, 0.36, (0.12, 0.12, 0.13), 10)
    for y in (-4.4, 4.4): g.box((0.25, y - 0.75, 1.805), (1.05, y + 0.75, 1.815), (0.06, 0.06, 0.07)); g.box((0.35, y - 0.20, 1.816), (0.95, y + 0.20, 1.826), (0.06, 0.06, 0.07))   # Balkenkreuz als Rechteck mit hellem Rand ersetzt: schlichtes Kreuz
    return g

def statisch(g, W, r):
    """Feste Kleinigkeiten ins Weltnetz stellen (vor R.mesh). Setzt Orte fuer kleine Lupen an W."""
    import lechfeld as LF
    B = heimat.boden
    LF.buschel(g, 640.0, -30.0, 1120.0, 330.0, 60000, r, heide=True)                                                       # Heide um die Schafherde: Bueschel, Wacholder, Heidekraut, Kiesel
    # Pferdetraenke am Wasserwerk
    g.box((-12.0, -24.6, 0.0), (-4.0, -23.6, 0.62), HOLZ); g.box((-11.8, -24.4, 0.5), (-4.2, -23.8, 0.60), (0.36, 0.44, 0.50)); I.limb(g, (-3.4, -24.1, 0.0), (-3.4, -24.1, 1.5), 0.07, 0.06, (0.2, 0.2, 0.22), 6)
    for k in range(5): I.put(g, pferd(((0.30, 0.20, 0.13), (0.20, 0.15, 0.11), (0.44, 0.32, 0.20), (0.55, 0.52, 0.48), (0.28, 0.19, 0.12))[k], kopf_unten=(k % 3 != 2)), -11.0 + k * 1.6, -26.3, 0.0, math.pi / 2)
    for k in (0, 1): I.put(g, LF.landser(None, rucksack=False, nah=False, arms=((0.6, 0.6), (0.2, 0.3))), -12.6 + k * 9.6, -26.6, 0.0, math.pi / 2 - 0.5 + k)
    W.traenke_p = (-8.0, -25.6, 0.0)
    # Rast am Rand des Exerzierplatzes: Gewehrpyramiden, Sitzende, einer raucht
    rx0, ry0 = LF.EX[0] + 96.0, LF.EX[3] - 13.0
    for k in range(10):
        px, py = rx0 + k * 4.2, ry0
        for a in range(3): an = a * 2.094 + 0.4; I.limb(g, (px + 0.42 * math.cos(an), py + 0.42 * math.sin(an), 0.1), (px - 0.03 * math.cos(an), py - 0.03 * math.sin(an), 1.25), 0.022, 0.012, (0.30, 0.19, 0.11), 5)
        for j in range(4): I.put(g, LF.mann(sitz=True), px - 1.2 + j * 0.8 + r.uniform(-0.1, 0.1), py - 2.2 - (j % 2) * 0.9, 0.0, math.pi / 2 + r.uniform(-0.6, 0.6))
    W.rast_p = (rx0 + 16.8, ry0 - 2.4, 0.0)
    # Waescheleinen im Gefangenenlager (zwischen den Baracken nahe der Nahgruppe)
    fy = W.franz_p[1]
    for k in range(5):
        x0 = LF.MSTR + 26.0 + k * 13.0; y0 = fy + (0.8 if k % 2 else -1.0)
        for xx in (x0, x0 + 9.0): I.limb(g, (xx, y0, 0), (xx, y0, 2.0), 0.05, 0.05, HOLZ, 4)
        g.box((x0, y0 - 0.01, 1.9), (x0 + 9.0, y0 + 0.01, 1.92), (0.75, 0.72, 0.62))
        for j in range(int(r.integers(3, 7))): u = x0 + 0.5 + j * 1.3; g.box((u, y0 - 0.015, 1.15 + r.uniform(0, 0.25)), (u + r.uniform(0.6, 1.0), y0 + 0.015, 1.9), ((0.92, 0.92, 0.88), (0.80, 0.82, 0.86), (0.62, 0.17, 0.14), (0.20, 0.24, 0.40))[int(r.integers(4))])
    # Nachzuegler am Heideweg: einer sitzt und hat den Stiefel aus, der Kamerad wartet (belegt ist nur: die Maersche waren die anstrengendsten Tage)
    nx, ny = 640.0, LF.MARSCH_Y - 6.4; W.fuss_p = (nx, ny, 0.0)
    I.put(g, LF.landser(None, rucksack=True, sit=True, seat=0.22, legs_fwd=0.36, lean=0.35, nod=0.4, arms=((1.0, 0.6), (1.0, 0.6))), nx, ny, 0.0, math.pi / 2 + 0.3); g.box((nx + 0.5, ny + 0.5, 0.0), (nx + 0.62, ny + 0.78, 0.34), (0.10, 0.08, 0.07))
    I.put(g, LF.landser("fuss", turn=-0.6), nx - 1.2, ny + 0.6, 0.0, 0.2); g.box((nx - 0.5, ny - 0.9, 0.0), (nx + 0.3, ny - 0.5, 0.25), (0.47, 0.46, 0.36))
    # Graben: Dorfbrunnen, Misthaufen, Gartenzaeune, Holzstapel
    bx, by = -1967.0, 640.0; g.revolve([(1.5, 0.0), (1.5, 0.7), (1.3, 0.7), (1.3, 0.55)], 12, (0.62, 0.60, 0.56), center=(bx, by, 0)); g.revolve([(1.3, 0.5), (0.0, 0.5)], 12, (0.36, 0.44, 0.50), center=(bx, by, 0)); I.limb(g, (bx, by, 0), (bx, by, 2.2), 0.12, 0.10, HOLZ, 6); I.limb(g, (bx, by, 1.8), (bx + 0.9, by, 1.5), 0.04, 0.04, (0.2, 0.2, 0.22), 4)
    W.brunnen = (bx, by, 0.0)
    for i, h in enumerate(W.hoefe):
        dx, dy = h[2] - h[0], h[3] - h[1]; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L; vx, vy = -uy, ux
        if i % 3 == 0: m = Geo(); m.sphere((0, 0, 0), 1.0, (0.30, 0.23, 0.13), 0.0, 7, 4); I.add(g, m, I.tr(h[2] + ux * 15 + vx * 7, h[3] + uy * 15 + vy * 7, 0.0) @ I.sc(2.6, 2.0, 0.8))
        if i % 4 == 1:
            import bauten; bauten.holzstoss(g, h[2] - vx * 8 - 1.6, h[3] - vy * 8 - 0.3, h[2] - vx * 8 + 1.6, h[3] - vy * 8 + 0.3, 1.3)
        for sd in (-1, 1):                                                                                                    # Lattenzaun vor dem Haus
            for k in range(7): px, py = h[0] + ux * 0.6 + vx * sd * (2.0 + k * 1.3), h[1] + uy * 0.6 + vy * sd * (2.0 + k * 1.3); g.box((px - 0.05, py - 0.05, 0.0), (px + 0.05, py + 0.05, 1.0), (0.42, 0.34, 0.24))
    # Flur: frisch gepfluegter Streifen, Viehweide mit Zaun, Schaeferkarren und Pferch auf der Heide
    W.acker = (-560.0, -262.0, -300.0, -214.0); B(g, W.acker[0], W.acker[1], W.acker[2], -236.0, (0.24, 0.18, 0.13), 3.0, 0.045, r, 0.10)
    W.weide = (-470.0, -150.0, -330.0, -40.0); B(g, *W.weide, (0.345, 0.365, 0.215), 6.0, 0.045, r, 0.07, col2=(0.40, 0.38, 0.23))
    for (u0, v0, u1, v1) in ((W.weide[0], W.weide[1], W.weide[2], W.weide[1]), (W.weide[2], W.weide[1], W.weide[2], W.weide[3]), (W.weide[2], W.weide[3], W.weide[0], W.weide[3]), (W.weide[0], W.weide[3], W.weide[0], W.weide[1])):
        n_ = int(math.hypot(u1 - u0, v1 - v0) / 3.5)
        for i in range(n_): px, py = u0 + (u1 - u0) * i / n_, v0 + (v1 - v0) * i / n_; g.box((px - 0.06, py - 0.06, 0.0), (px + 0.06, py + 0.06, 1.2), (0.40, 0.32, 0.22))
        g.box((min(u0, u1) - 0.04, min(v0, v1) - 0.04, 0.85), (max(u0, u1) + 0.04, max(v0, v1) + 0.04, 0.95), (0.40, 0.32, 0.22))
    W.pferch = (930.0, 330.0)
    for k in range(28): a0 = k * 2 * math.pi / 28; px, py = W.pferch[0] + 11 * math.cos(a0), W.pferch[1] + 11 * math.sin(a0); g.box((px - 0.05, py - 0.05, 0.0), (px + 0.05, py + 0.05, 1.0), (0.45, 0.36, 0.24)); g.box((px - 1.2 * abs(math.sin(a0)) - 0.03, py - 1.2 * abs(math.cos(a0)) - 0.03, 0.55), (px + 1.2 * abs(math.sin(a0)) + 0.03, py + 1.2 * abs(math.cos(a0)) + 0.03, 0.65), (0.45, 0.36, 0.24))
    g.box((W.pferch[0] + 14, W.pferch[1] - 1.0, 0.5), (W.pferch[0] + 17, W.pferch[1] + 1.0, 2.0), (0.36, 0.40, 0.30)); g.quads([[(W.pferch[0] + 13.8, W.pferch[1] - 1.2, 2.0), (W.pferch[0] + 17.2, W.pferch[1] - 1.2, 2.0), (W.pferch[0] + 17.2, W.pferch[1], 2.6), (W.pferch[0] + 13.8, W.pferch[1], 2.6)], [(W.pferch[0] + 17.2, W.pferch[1] + 1.2, 2.0), (W.pferch[0] + 13.8, W.pferch[1] + 1.2, 2.0), (W.pferch[0] + 13.8, W.pferch[1], 2.6), (W.pferch[0] + 17.2, W.pferch[1], 2.6)]], (0.25, 0.25, 0.27))
    for sx in (14.6, 16.4):
        for sy in (-1.1, 1.05): I.limb(g, (W.pferch[0] + sx, W.pferch[1] + sy, 0.5), (W.pferch[0] + sx, W.pferch[1] + sy + 0.06, 0.5), 0.5, 0.5, (0.2, 0.15, 0.1), 10)
    # Bahnhof: Kisten, Strohballen, Gepaeckkarren am Gueterschuppen
    bhx, bhy = W.bahnhof[0], 650.0
    for k in range(14): g.box((bhx - 4 + (k % 5) * 1.7, bhy + (k // 5) * 1.5, 0.0), (bhx - 2.6 + (k % 5) * 1.7, bhy + 1.2 + (k // 5) * 1.5, 0.9 + 0.5 * (k % 2)), np.array((0.62, 0.52, 0.28)) * r.uniform(0.85, 1.1) if k % 3 else np.array((0.48, 0.38, 0.22)))

def _h(a, b, c=0.0):
    x = math.sin(a * 127.1 + b * 311.7 + c * 74.7) * 43758.5453; return x - math.floor(x)
def _sm(x): x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)
def _trap(u, T, r=0.45):
    """Weganteil 0..1 nach der Zeit u von T: kurz anlaufen (r s), gleichmaessig gehen, kurz auslaufen – der Gang haengt am Weg, also kein Zeitlupen-Schritt."""
    r = min(r, T / 3.0); u = min(T, max(0.0, u)); v = 1.0 / (T - r)
    if u < r: return 0.5 * v * u * u / r
    if u > T - r: return 1.0 - 0.5 * v * (T - u) ** 2 / r
    return v * (u - 0.5 * r)
class Herde:
    """Weidende Tiere, die sich glaubhaft bewegen (Regel: wer sich bewegt, bewegt die Beine): Jedes Tier steht und frisst an einem festen
    Fleck, hebt nach einer Weile den Kopf, dreht sich mit Trippelschritten in die neue Richtung, geht ein paar Schritte (Schrittfolge
    haengt an der Wegstrecke – kein Gleiten) und senkt den Kopf wieder. Alles ist eine reine Funktion der Zeit (teilbar auf Vast).
    bau(v, kopf, gang, amp) liefert das Modell (Blick +x); ort(i, t) den Ankerpunkt des Tiers i (darf langsam wandern)."""
    NK = 9; NP = 8
    def __init__(self, R, bau, n, r, farben=1, tempo=0.55, schritt=0.55, T=(12.0, 24.0), streu=2.6, gr=(0.88, 1.08), kopf_geh=0.25, schau=0.3, meide=None, phasen=8, mensch=False):
        self.R = R; self.n = n; self.NP = phasen; self.mensch = mensch; self.tempo = tempo; self.schritt = schritt; self.streu = streu; self.kg = int(round(kopf_geh * (self.NK - 1))); self.schau = schau; self.meide = None if meide is None or not len(meide) else np.asarray(meide, float)
        self.steh = [[R.mesh(bau(v, kopf=k / (self.NK - 1), gang=None, amp=1.0)) for k in range(self.NK)] for v in range(farben)]
        self.geh = [[R.mesh(bau(v, kopf=kopf_geh, gang=2 * math.pi * p / self.NP, amp=1.0)) for p in range(self.NP)] for v in range(farben)]
        self.an = [[R.mesh(bau(v, kopf=kopf_geh, gang=0.0, amp=a)) for a in (0.35, 0.7)] for v in range(farben)]
        self.tri = [[R.mesh(bau(v, kopf=kopf_geh, gang=2 * math.pi * p / 8, amp=0.3)) for p in range(8)] for v in range(farben)] if mensch else None
        self.T = r.uniform(T[0], T[1], n); self.ph = r.uniform(0, 30, n); self.v = r.integers(0, farben, n); self.gr = r.uniform(gr[0], gr[1], n); self.sd = r.uniform(1, 900, n)
    def _fleck(self, i, k, ort):
        o = ort(i, k * self.T[i] - self.ph[i])
        for j in range(4):                                                       # Flecken an Staemmen/Hindernissen (meide) werden verworfen
            a = 6.283 * _h(self.sd[i], k, 1.0 + 7 * j); d = self.streu * math.sqrt(_h(self.sd[i], k, 2.0 + 7 * j)); p = (o[0] + d * math.cos(a), o[1] + d * math.sin(a))
            if self.meide is None or float(np.min(np.hypot(self.meide[:, 0] - p[0], self.meide[:, 1] - p[1]))) > 1.6: break
        return p
    def stand(self, i, t, ort):
        """-> (x, y, Winkel, Netz) des Tiers i zur Zeit t."""
        T = self.T[i]; k = math.floor((t + self.ph[i]) / T); u = t + self.ph[i] - k * T; v = self.v[i]; C, A, B = self._fleck(i, k - 2, ort), self._fleck(i, k - 1, ort), self._fleck(i, k, ort)
        w0 = math.atan2(A[1] - C[1], A[0] - C[0]); w1 = math.atan2(B[1] - A[1], B[0] - A[0]); dw = (w1 - w0 + math.pi) % (2 * math.pi) - math.pi; d = math.hypot(B[0] - A[0], B[1] - A[1])
        t1 = 0.8; tt = 0.0 if abs(dw) < 0.12 else 0.5 + abs(dw) / 1.5; tw = max(1.2, min(d / self.tempo, T - t1 - tt - 3.0)); K = self.NK - 1
        if u < t1: return (A[0], A[1], w0, self.steh[v][int(round(K + (self.kg - K) * _sm(u / t1)))])
        u -= t1
        def lauf(p, N):                                                          # p = 0..1 Fortschritt, N = ganze Schrittfolgen: An- und Auslauf mit kleinem Ausschlag, dazwischen die Gangphasen
            q = N * p
            if q < 0.06 or q > N - 0.06: return self.an[v][0]
            if q < 0.12 or q > N - 0.12: return self.an[v][1]
            return self.geh[v][int(q * self.NP) % self.NP]
        if u < tt:
            p = _sm(u / tt)
            if self.mensch: q = max(1, int(round(abs(dw) / 0.8))) * _trap(u, tt, 0.2); return (A[0], A[1], w0 + dw * p, self.tri[v][int(q * 8) % 8] if 0.03 < q else self.steh[v][K])
            return (A[0], A[1], w0 + dw * p, lauf(p, max(1, int(round(abs(dw) / 0.9)))))
        u -= tt
        if u < tw: p = _trap(u, tw); return (A[0] + (B[0] - A[0]) * p, A[1] + (B[1] - A[1]) * p, w1, lauf(p, max(1, int(round(d / self.schritt)))))
        u -= tw; kopf = _sm(u / 0.9); rest = T - t1 - tt - tw
        if _h(self.sd[i], k, 3.0) < self.schau and rest > 6.0: kopf *= 1 - _sm((u - 2.5) / 0.7) * (1 - _sm((u - 5.0) / 0.7))                  # hebt zwischendurch den Kopf und sichert
        kopf *= 1 - 0.11 * (0.5 + 0.5 * math.sin(u * 2.3 + self.sd[i]))                                                              # rupft
        return (B[0], B[1], w1, self.steh[v][int(round(self.kg + (K - self.kg) * kopf))] if kopf < 1e9 else None)
    def zeichne(self, t, ort, z=0.0, nah=None):
        R = self.R
        for i in range(self.n):
            if nah is not None:
                o = ort(i, t)
                if (o[0] - nah[0]) ** 2 + (o[1] - nah[1]) ** 2 > nah[2] ** 2: continue
            x, y, w, m = self.stand(i, t, ort); g = self.gr[i]; R.draw(m, I.place(x, y, z(x, y) if callable(z) else z, w) @ I.sc(g, g, g))

class Leben:
    def __init__(self, W):
        import lechfeld as LF
        self.W = W; R = self.R = W.R; r = self.r = np.random.default_rng(1914); self.LF = LF; Z = lambda n: np.zeros((n, 7), np.float32)
        # Schafherde, Schaefer, Hund
        self.nS = 150; self.h_schafe = Herde(R, lambda v, kopf, gang, amp: schaf(kopf, v == 1, gang, amp), self.nS, r, farben=2)
        self.sO = np.stack([r.normal(0, 26, self.nS), r.normal(0, 15, self.nS)], 1); self.h_schafe.v = (r.random(self.nS) < 0.14).astype(int)
        self.m_schaefer = R.mesh(self._schaefer())
        self.m_hund = R.mesh(hund()); self.m_hundg = [R.mesh(hund(gang=2 * math.pi * k / 8)) for k in range(8)]
        ts = np.arange(0.0, 900.0, 0.05); wa = 2.4 + 0.9 * np.sin(ts * 0.21); self.hweg = (ts, np.concatenate([[0.0], np.cumsum(np.hypot(np.diff(44 * np.cos(wa)), np.diff(26 * np.sin(wa))))]))   # Laufstrecke des Hundes (fuer die Schrittfolge)
        # Voegel: 8 Richtungen x 2 Fluegelstellungen
        self.vog = [[R.mesh(vogel(k * math.pi / 4, a), instances=Z(120)) for a in (True, False)] for k in range(8)]
        self.schwaerme = [(0.0, 0.0, 44.0, 16.0, 26, 0.42), (-430.0, -240.0, 14.0, 34.0, 30, 0.30), (120.0, -700.0, 30.0, 60.0, 22, 0.22), (-1980.0, 640.0, 26.0, 40.0, 18, 0.28), (700.0, -300.0, 40.0, 90.0, 14, 0.16)]   # x, y, Hoehe, Radius, Zahl, Winkelgeschw.
        self.vP = [(r.uniform(0, 6.3, n), r.uniform(0.5, 1.3, n), r.uniform(-6, 6, n), r.uniform(0, 6.3, n), r.uniform(0.8, 1.2, n)) for (_, _, _, _, n, _) in self.schwaerme]
        # Fuhrwerke, Reiter, Zug, Pfluggespann, Vieh, Gaense, Flugzeug
        rr = np.random.default_rng(7); self.m_wagen = []; self.NG = 12; self.m_paar = []; self.m_ross = []                      # Gangphasen: Zweigespann im Geschirr, Reitpferd
        for k in range(self.NG):
            ph = 2 * math.pi * k / self.NG; pg = Geo()
            for sy_, cc, d in ((-0.45, (0.36, 0.26, 0.17), 0.0), (0.45, (0.22, 0.16, 0.12), 1.1)): I.put(pg, pferd(cc, geschirr=True, gang=ph + d), 0.0, sy_, 0.03 * abs(math.sin(ph + d)))
            self.m_paar.append(R.mesh(pg)); self.m_ross.append(R.mesh(pferd((0.24, 0.17, 0.12), gang=ph)))
        for last in ("kisten", "plane", "plane", "heu"):
            g = Geo(); LF.wagen(g, 0.0, 0.0, 0.0, rr, "plane" if last == "heu" else last, pferde=0)
            if last == "heu": h = Geo(); h.sphere((0, 0, 0), 1.0, (0.66, 0.56, 0.28), 0.0, 8, 5); I.add(g, h, I.tr(-0.2, 0, 1.9) @ I.sc(2.1, 1.05, 0.95))
            I.put(g, LF.mann(sitz=True, col=(0.30, 0.27, 0.24) if last == "heu" else LF.FG, hut=(0.25, 0.22, 0.2) if last == "heu" else None), 1.2, 0.0, 1.45 if last == "kisten" else 1.9); self.m_wagen.append(R.mesh(g))
        self.m_reiter = R.mesh(reiter(LF.mann(sitz=True, gepaeck=False, gewehr=False)))
        fkg = Geo(); fkg.box((-1.2, -0.7, 0.7), (1.0, 0.7, 1.6), (0.30, 0.32, 0.30)); I.limb(fkg, (-0.6, 0, 1.6), (-0.6, 0, 3.0), 0.13, 0.11, (0.16, 0.16, 0.17), 8)
        for sy_ in (-0.9, 0.84): I.limb(fkg, (0.0, sy_, 0.6), (0.0, sy_ + 0.06, 0.6), 0.6, 0.6, (0.2, 0.15, 0.1), 12)
        I.limb(fkg, (1.0, 0, 0.9), (2.4, 0, 1.0), 0.04, 0.04, HOLZ, 4); self.m_fkueche = R.mesh(fkg)
        zg = Geo(); I.add(zg, lok(), I.tr(0, 0, 0.3)); x = -15.6
        for art in ("p", "p", "g", "g", "g", "g", "g", "g"): I.add(zg, waggon(art), I.tr(x, 0, 0.3)); x -= (11.2 if art == "p" else 9.4)
        self.m_zug = R.mesh(heimat.gedreht(zg, -math.pi / 2))                                                                   # faehrt nach Sueden (-y) ein
        pf = Geo()
        I.limb(pf, (0.9, 0, 0.9), (-0.9, 0, 0.35), 0.035, 0.035, HOLZ, 4); pf.box((-1.3, -0.08, 0.0), (-0.7, 0.08, 0.42), (0.25, 0.25, 0.27)); I.limb(pf, (-1.0, 0, 0.4), (-1.9, 0, 1.0), 0.03, 0.03, HOLZ, 4)
        I.put(pf, LF.mann(0.2, col=(0.34, 0.30, 0.26), hut=(0.22, 0.2, 0.18), gepaeck=False, gewehr=False), -2.2, 0.0, 0.0); self.m_pflug = R.mesh(pf)
        self.nK = 16; we = W.weide; self.kO = np.stack([r.uniform(we[0] + 8, we[2] - 8, self.nK), r.uniform(we[1] + 8, we[3] - 8, self.nK)], 1)
        KF = ((0.44, 0.36, 0.27), (0.38, 0.31, 0.24), (0.50, 0.41, 0.30)); self.bau_kuh = lambda v, kopf, gang, amp: kuh(kopf, gang, amp, farbe=KF[v]); self.h_kuehe = Herde(R, self.bau_kuh, self.nK, r, farben=3, tempo=0.6, schritt=0.95, T=(16.0, 34.0), streu=4.0, gr=(0.94, 1.06), kopf_geh=0.3, schau=0.2)
        # Graben: Kuehe und Pferde auf den Obstwiesen hinter den Hoefen, Huehner in den Hofraeumen, ein Kuhgespann auf der Querstrasse (alles ANGENOMMEN, ortsueblich)
        Hm = np.array([(h[2], h[3]) for h in W.hoefe]); A = []; Ah = []; obst = np.array(getattr(W, "obst", [(0.0, 0.0)]))
        for j, h in enumerate(W.hoefe):
            nx, ny = h[2] - h[0], h[3] - h[1]; l_ = math.hypot(nx, ny); nx, ny = nx / l_, ny / l_
            for q in range(3):
                p = (h[4] - nx * 3.5 + r.uniform(-4, 4), h[5] - ny * 3.5 + r.uniform(-4, 4))
                if math.hypot(p[0] - W.hof_p[0], p[1] - W.hof_p[1]) > 4.5: Ah.append(p)
            p = (h[2] + nx * r.uniform(24, 34) - ny * r.uniform(-8, 8), h[3] + ny * r.uniform(24, 34) + nx * r.uniform(-8, 8)); D = np.hypot(Hm[:, 0] - p[0], Hm[:, 1] - p[1])
            if D.min() > 21.0 and abs(p[0] + 1981) > 14 and (j % 2 == 0):
                for q in range(int(r.integers(2, 5))): A.append((p[0] + r.uniform(-7, 7), p[1] + r.uniform(-7, 7)))
        self.gK = np.array(A); self.h_gkuehe = Herde(R, self.bau_kuh, len(A), r, farben=3, tempo=0.6, schritt=0.95, T=(16.0, 34.0), streu=3.5, gr=(0.94, 1.06), kopf_geh=0.3, schau=0.2, meide=obst)
        self.gH = np.array(Ah); HF = ((0.62, 0.36, 0.18), (0.86, 0.84, 0.78), (0.30, 0.24, 0.20)); self.h_huhn = Herde(R, lambda v, kopf, gang, amp: huhn(kopf, gang, HF[v]), len(Ah), r, farben=3, tempo=0.45, schritt=0.16, T=(3.0, 8.0), streu=1.6, gr=(0.72, 0.86), kopf_geh=0.0, schau=0.5)
        PF = ((0.30, 0.20, 0.13), (0.44, 0.32, 0.20)); wp = min(W.hoefe, key=lambda h: abs(h[2] + 1900) + abs(h[3] - 700)); self.gP = np.array([(wp[2] + 30 + 6 * q, wp[3] + 26 + 3 * q) for q in range(3)])
        self.h_gpferde = Herde(R, lambda v, kopf, gang, amp: pferd(PF[v], kopf, gang, amp=amp), 3, r, farben=2, tempo=0.8, schritt=1.2, T=(18.0, 36.0), streu=5.0, gr=(0.95, 1.03), kopf_geh=0.25, schau=0.3, meide=obst)
        import bauten; self.m_kgesp = []; self.m_bauer = [R.mesh(LF.mann(None if k == 0 else k / 8.0, col=(0.36, 0.30, 0.24), hut=(0.22, 0.20, 0.18), gepaeck=False, gewehr=False, hose=(0.26, 0.24, 0.22))) for k in range(8)]
        for k in range(9):
            ph = 2 * math.pi * k / 8; pg = Geo()
            for sy_, d, fb in ((-0.55, 0.0, KF[0]), (0.55, 1.3, KF[2])): I.put(pg, kuh(0.25, None if k == 8 else ph + d, joch=True, farbe=fb), 0.0, sy_, 0.0)
            I.limb(pg, (1.05, -0.75, 1.42), (1.05, 0.75, 1.42), 0.05, 0.05, HOLZ, 6); I.limb(pg, (1.0, 0, 1.38), (-2.2, 0, 0.85), 0.04, 0.04, HOLZ, 5); self.m_kgesp.append(R.mesh(pg))
        lw = Geo(); bauten.leiterwagen(lw, 0.0, 0.0, 0.0); mi = Geo(); mi.sphere((0, 0, 0), 1.0, (0.30, 0.24, 0.16), 0.0, 9, 6); I.add(lw, mi, I.tr(0, 0, 1.25) @ I.sc(1.7, 0.72, 0.55)); self.m_lwagen = R.mesh(lw)
        # Menschen an der Gewehrausgabe: die Schlangen ruecken mit Schritten auf, wer sein Gewehr hat, geht ab; Einzelne schlendern zwischen den Gruppen
        mk = dict(gepaeck=False, gewehr=False, augen=True, fein=True); self.m_ms = R.mesh(LF.mann(None, **mk)); self.m_mg = [R.mesh(LF.mann(k / 16.0, **mk)) for k in range(16)]; self.m_mgg = [R.mesh(LF.mann(k / 16.0, gepaeck=False, gewehr=True, augen=True, fein=True)) for k in range(16)]
        self.m_mgs = R.mesh(LF.mann(None, gepaeck=False, gewehr=True, augen=True, fein=True)); self.m_nimmt = [R.mesh(LF.mann(None, gepaeck=False, gewehr=False, augen=True, fein=True, nimmt=k / 15.0)) for k in range(16)]
        gt = Geo(); I.limb(gt, (0.50, -0.62, 0.87), (0.50, 0.62, 0.87), 0.026, 0.012, (0.26, 0.17, 0.10), 5); self.m_tischgew = R.mesh(gt)
        gx, gy = LF.AUSG; self.schl = []
        for k in range(3):
            y0 = gy - 13.0 + k * 13.0; sd = 1 if k != 0 else -1
            self.schl.append([(gx + 30.0, y0 + sd * 8.0), (gx + 22.0, y0 + sd * 7.0), (gx + 14.0, y0 + sd * 5.0), (gx + 10.2, y0 + sd * 2.6)] + [(gx + 9.75 + a * 1.05, y0) for a in range(7)] + [(gx + 9.75 + 6 * 1.05 + 4.5, y0 + 0.4), (gx + 9.75 + 6 * 1.05 + 9.0, y0 - 0.6)])
        fig = np.array(W.aus_fig); self.wa = np.array([(gx + r.uniform(19, 50), gy + r.uniform(-25, 25)) for _ in range(14)])
        self.h_leute = Herde(R, lambda v, kopf, gang, amp: LF.mann(None if gang is None else gang / (2 * math.pi), gepaeck=False, gewehr=(v == 1), amp=amp, augen=True), 14, r, phasen=16, mensch=True, farben=2, tempo=1.15, schritt=1.5, T=(9.0, 20.0), streu=7.0, gr=(0.95, 1.05), kopf_geh=0.0, schau=0.0, meide=fig)
        self.h_leute.NK = 1
        self.nG = 11; self.gaense = [R.mesh(heimat.gedreht(gans(), a), instances=Z(self.nG)) for a in (0.0, math.pi / 2, math.pi, -math.pi / 2)]
        self.m_flug = R.mesh(doppeldecker()); pr = Geo(); pr.revolve([(0.0, 0.0), (1.2, 0.0)], 14, (0.5, 0.45, 0.35)); self.m_prop = R.mesh(pr)
        self.kinder = R.mesh(heimat.gedreht(LF.mann(0.15, col=(0.42, 0.33, 0.26), muetze=False, gepaeck=False, gewehr=False, haar=(0.55, 0.42, 0.22)), math.pi / 2), instances=Z(12)), R.mesh(heimat.gedreht(LF.mann(0.65, col=(0.42, 0.33, 0.26), muetze=False, gepaeck=False, gewehr=False, haar=(0.55, 0.42, 0.22)), math.pi / 2), instances=Z(12))
        self.kam = [(p[0] + q[0], p[1] + q[1], q[2]) for p, q in zip([b for b in W.baracken for _ in (0,)], W.kamin_b)][::3] + list(W.kamine)

    def _schaefer(self):
        LF = self.LF; g = LF.mann(None, col=(0.22, 0.24, 0.30), hut=(0.16, 0.14, 0.13), gepaeck=False, gewehr=False); g.box((-0.26, -0.26, 1.66), (0.30, 0.26, 1.685), (0.16, 0.14, 0.13)); I.limb(g, (0.32, -0.3, 0.0), (0.26, -0.28, 2.0), 0.02, 0.02, HOLZ, 4)
        g.box((-0.16, -0.22, 0.55), (0.14, 0.22, 0.9), (0.20, 0.22, 0.28)); return g

    def schaefer_ort(self, t, nacht=0.0):
        hx, hy = self.herde(math.floor(t / 120.0) * 120.0 + 60.0); return (hx - 34.0, hy - 12.0, 0.3)                      # steht fest (wer nicht geht, rutscht nicht); alle 2 min ein neuer Standort (nur ueber einen Schnitt)
    def paar(self, x, y, an, vor, weg):
        """Zweigespann vor einem Fahrzeug bei (x, y), Richtung an, vor = Abstand nach vorn, weg = zurueckgelegte Strecke (bestimmt die Gangphase)."""
        self.R.draw(self.m_paar[int(weg / 1.7 * self.NG) % self.NG], I.place(x + math.cos(an) * vor, y + math.sin(an) * vor, 0.0, an))
    def herde(self, t): return (880.0 + 0.10 * t + 14 * math.sin(t * 0.021), 150.0 - 0.05 * t + 9 * math.sin(t * 0.017 + 1.0))
    def zug(self, t):
        """Kopf des Zuges (y): faehrt von Norden ein und haelt am Bahnsteig (ab t = 75 s steht er)."""
        u = min(1.0, max(0.0, t / 75.0)); return 560.0 + 520.0 * (1 - u) ** 2
    def flieger(self, t):
        a = 0.6 + 0.045 * t; return (900.0 + 560.0 * math.cos(a), -350.0 + 560.0 * math.sin(a), 150.0 + 8 * math.sin(t * 0.3), a + math.pi / 2)

    def zeichne(self, cam, t, nacht=0.0, kol=()):
        R, W, LF = self.R, self.W, self.LF; I_ = R.instances
        def ex(m, P, gr=None, tint=None, z=None):
            n = len(P)
            if n: R.draw(I_(m, np.concatenate([P[:, :2], (np.zeros((n, 1)) if z is None else np.asarray(z).reshape(n, 1)), (np.ones((n, 1)) if gr is None else np.asarray(gr).reshape(n, 1)), np.ones((n, 3)) if tint is None else tint], 1)))
        tag = nacht < 0.5
        # Schafe: die Herde zieht langsam, Einzelne wandern ein wenig; nachts im Pferch
        hx, hy = self.herde(t) if tag else W.pferch; ko = 1.0 if tag else 0.28
        if (cam.eye[0] - hx) ** 2 + (cam.eye[1] - hy) ** 2 < 900.0 ** 2:
            self.h_schafe.zeichne(t, (lambda i, tt: (self.herde(tt)[0] + self.sO[i, 0], self.herde(tt)[1] + self.sO[i, 1])) if tag else (lambda i, tt: (hx + self.sO[i, 0] * ko, hy + self.sO[i, 1] * ko)))
        wa = 2.4 + 0.9 * math.sin(t * 0.21); dx, dy = hx + 44 * math.cos(wa) * ko, hy + 26 * math.sin(wa) * ko; vw = 0.9 * 0.21 * math.cos(t * 0.21); weg = float(np.interp(t % 900.0, *self.hweg)) * ko
        c_ = math.cos(t * 0.21); wh = math.atan2(26 * math.cos(wa), -44 * math.sin(wa)) + math.pi * (1 - _sm((c_ + 0.25) / 0.5))                       # am Umkehrpunkt dreht der Hund mit Trippelschritten
        self.R.draw(self.m_hundg[int((weg / 0.9 if abs(c_) > 0.25 else t * 2.0) * 8) % 8], I.place(dx, dy, 0.0, wh))
        # Voegel
        if tag:
            je = {}
            for (cx, cy, h, rad, n, om), (ph, rf, dz, fl, sp) in zip(self.schwaerme, self.vP):
                if cy == -240.0: cx = self.pflug(t)[0] - 6.0                                                                    # Kraehen folgen dem Pflug
                a = ph + om * sp * t; x = cx + rad * rf * np.cos(a); y = cy + rad * rf * 0.8 * np.sin(a) + 3 * np.sin(a * 2.3); z = h + dz + 1.5 * np.sin(t * 0.7 + fl); ri = (np.round((a + math.pi / 2 + 0.2 * np.sin(a * 2.3)) / (math.pi / 4)).astype(int)) % 8; au = np.sin(t * 9.0 + fl) > 0
                for k in range(8):
                    for b_, sel in ((0, au & (ri == k)), (1, ~au & (ri == k))):
                        if sel.any(): je.setdefault((k, b_), []).append(np.stack([x[sel], y[sel], z[sel]], 1))
            for (k, b_), L in je.items(): Q = np.concatenate(L); ex(self.vog[k][b_], Q, z=Q[:, 2])
        # Fuhrwerke auf der Chaussee und dem Heideweg (Schritttempo), Reiter und Feldkueche bei den Kolonnen
        if tag:
            for i, (off, ri, mi) in enumerate(((0.0, 1, 0), (900.0, 1, 3), (2100.0, 1, 1), (400.0, -1, 2), (1700.0, -1, 3), (2600.0, -1, 0))):
                y = -1700.0 + ((off + 1.5 * t * ri) % 4200.0); R.draw(self.m_wagen[mi], I.place(LF.CHAUS + 1.9 * ri, y, 0.0, ri * math.pi / 2)); self.paar(LF.CHAUS + 1.9 * ri, y, ri * math.pi / 2, 3.25, 1.5 * t + off)
            R.draw(self.m_wagen[1], I.place(LF.STR, -700.0 + 1.4 * t, 0.0, math.pi / 2)); self.paar(LF.STR, -700.0 + 1.4 * t, math.pi / 2, 3.25, 1.4 * t)
        for nm, x, y in kol:
            c, s = {"o": (1, 0), "w": (-1, 0), "s": (0, -1), "n": (0, 1)}[nm]; an = math.atan2(s, c)
            if abs(x - LF.STR) < 1 or abs(x - LF.MSTR) < 1: continue
            R.draw(self.m_reiter, I.place(x + c * 5.0, y + s * 5.0, 0.03 * abs(math.sin(t * 5.4)), an)); R.draw(self.m_ross[int(1.45 * t / 1.7 * self.NG) % self.NG], I.place(x + c * 5.0, y + s * 5.0, 0.0, an))
            if nm == "o" and x > 800: R.draw(self.m_fkueche, I.place(x - c * 88.0, y - s * 88.0, 0.0, an)); self.paar(x - c * 88.0, y - s * 88.0, an, 3.2, 1.45 * t)
        # Zug faehrt ein; Dampf
        zy = self.zug(t); R.draw(self.m_zug, I.place(LF.BAHN + 4.5, zy, 0.0))
        v = abs(self.zug(t + 0.5) - zy) * 2
        for j in range(10):
            u = ((t * (0.5 + 0.05 * v) + j / 10.0) % 1.0); R.draw(W.m_rauch, I.place(LF.BAHN + 4.5 - 3.0 * u * u, zy - 3.3 + u * (4.0 + 2.2 * v), 4.9 + 7.0 * u, 0.0, 0.6 + 3.0 * u), alpha=(0.5 if v > 0.5 else 0.28) * (1 - u) * (1 - 0.7 * nacht), depth_write=False)
        # Pfluggespann, Kuehe, Gaense
        if tag:
            px, py, ri = self.pflug(t); R.draw(self.m_pflug, I.place(px, py, 0.0, 0.0 if ri > 0 else math.pi)); self.paar(px, py, 0.0 if ri > 0 else math.pi, 2.4, 0.9 * t)
            if (cam.eye[0] - self.kO[0, 0]) ** 2 + (cam.eye[1] - self.kO[0, 1]) ** 2 < 900.0 ** 2: self.h_kuehe.zeichne(t, lambda i, tt: self.kO[i])
            bx, by, _ = W.brunnen; u = (t * 0.035) % 1.0; cx, cy = bx + 16.0 * math.cos(u * 6.283), by - 9.0 + 7.0 * math.sin(u * 6.283); wi = u * 6.283 + math.pi / 2; k = int(round(wi / (math.pi / 2))) % 4
            Pg = np.array([(bx + 16.0 * math.cos(u * 6.283 - 0.055 * j) + 0.25 * math.sin(j * 2.1), by - 9.0 + 7.0 * math.sin(u * 6.283 - 0.055 * j) + 0.25 * math.cos(j * 1.7)) for j in range(self.nG)]); ex(self.gaense[k], Pg, z=0.02 * np.abs(np.sin(t * 7 + np.arange(self.nG))))
        if tag and (cam.eye[0] + 1985) ** 2 + (cam.eye[1] - 620) ** 2 < 1400.0 ** 2:
            nh = (cam.target[0], cam.target[1], 330.0); self.h_gkuehe.zeichne(t, lambda i, tt: self.gK[i], nah=nh); self.h_gpferde.zeichne(t, lambda i, tt: self.gP[i], nah=nh); self.h_huhn.zeichne(t, lambda i, tt: self.gH[i], nah=(nh[0], nh[1], 150.0))
            x, y, an, weg, steht = self.kuhgespann(t); R.draw(self.m_lwagen, I.place(x, y, 0.0, an)); R.draw(self.m_kgesp[8 if steht else int(weg / 0.95 * 8) % 8], I.place(x + math.cos(an) * 4.3, y + math.sin(an) * 4.3, 0.0, an))
            R.draw(self.m_bauer[0 if steht else int(weg / 1.5 * 8) % 8], I.place(x + math.cos(an) * 5.0 + math.sin(an) * 1.5, y + math.sin(an) * 5.0 - math.cos(an) * 1.5, 0.0, an))
        gx, gy = LF.AUSG
        if tag and (cam.eye[0] - gx) ** 2 + (cam.eye[1] - gy) ** 2 < 500.0 ** 2:
            self.h_leute.zeichne(t, lambda i, tt: self.wa[i]); TZ = 7.0
            def wiegt(pid):                                                                                              # Stehende wiegen sich wie in einer echten Aufnahme (CMU 77_02: Gewicht verlagern), jeder versetzt; vor und zurueck gespielt = ohne Sprung
                import mocap; D = mocap.dauer("stehen") - 0.1; D -= 0.6; u = (t * 0.8 + 31.0 * _h(pid, 7.0)) % (2 * D); u = 0.3 + (u if u < D else 2 * D - u); w = sum(mocap.pose("stehen", u + q)["wur"] for q in (-0.2, -0.1, 0.0, 0.1, 0.2)) / 5.0   # geglaettet (Messrauschen ~4 mm je Bild), erstes Bild der Aufnahme ausgelassen
                return I.ry((w[0] - 0.088) / 0.9 * 0.6) @ I.rx(-(w[1] - 0.002) / 0.9 * 0.6)
            nahe = lambda x, y: cam.eye[2] < 3.0 and (x - cam.eye[0]) ** 2 + (y - cam.eye[1]) ** 2 < 2.2 ** 2          # Kamera auf Augenhoehe: Mengenfiguren direkt vor der Linse weglassen (grobe Koerper fuellten das Bild)
            for k, Pf in enumerate(self.schl):
                tk = t + 2.3 * k + 100.0; c = math.floor(tk / TZ); p = tk / TZ - c
                for a in range(1, len(Pf)):                                                                               # wer auf Platz a steht, geht in diesem Takt auf Platz a-1 (Pf[0] = Abgang)
                    A, B = Pf[a], Pf[a - 1]; weit = a < 4 or a > 10; e = p if weit else _trap(p * TZ, 1.3, 0.3); d = math.hypot(B[0] - A[0], B[1] - A[1]); an = math.atan2(B[1] - A[1], B[0] - A[0]); N = max(1, int(round(d / 1.5)))
                    for b in (-1, 1):
                        pid = c + a + 1000 * b + 77 * k; jx, jy = 0.3 * (_h(pid, 1.0) - 0.5), 0.24 * (_h(pid, 2.0) - 0.5) + b * 0.42
                        if a == 4:                                                                                         # der Vorderste tritt an den Tisch, nimmt ein Gewehr, schultert es und geht ab (frueher erschien das Gewehr aus dem Nichts)
                            x_, y_, w_, art, q_ = self.am_tisch(Pf, p * TZ, b, jx, jy); g_ = 0.95 + 0.1 * _h(pid, 3.0)
                            m = self.m_mg[int(q_ * 16) % 16] if art == "hin" else self.m_nimmt[min(15, int(q_ * 16))] if art == "nimmt" else self.m_mgg[int(q_ * 16) % 16] if art == "ab" else self.m_mgs
                            if not nahe(x_, y_): R.draw(m, I.place(x_, y_, 0.0, w_) @ (wiegt(pid) if m is self.m_mgs else np.eye(4)) @ I.sc(g_, g_, g_))
                            if art == "hin": R.draw(self.m_tischgew, I.place(Pf[4][0] - 1.5, Pf[4][1] + b * 0.75, 0.0, math.pi) @ I.sc(g_, g_, g_))
                            continue
                        geht = 0.0 < e < 1.0; q = N * e + (_h(pid, 5.0) if weit else 0.0); m = (self.m_mgg if a < 4 else self.m_mg)[int(q * 16) % 16] if geht and (weit or 0.04 < q < N - 0.04) else (self.m_mgg[0] if a < 4 else self.m_ms)
                        if a < 4 and not geht: m = self.m_mgg[0]
                        g_ = 0.95 + 0.1 * _h(pid, 3.0); x_, y_ = A[0] + (B[0] - A[0]) * e + jx, A[1] + (B[1] - A[1]) * e + jy
                        if not nahe(x_, y_): R.draw(m, I.place(x_, y_, 0.0, an if (geht or weit) else math.pi) @ (wiegt(pid) if m is self.m_ms or m is self.m_mgg[0] else np.eye(4)) @ I.sc(g_, g_, g_))
        # Kinder laufen in Graben neben der Kolonne her
        for nm, x, y in kol:
            if x < -1900 and tag:
                Pc = np.array([(x - 4.2 - (j % 2) * 0.9 + 0.3 * math.sin(t * 2 + j), y - 2.0 - j * 3.1 + 0.6 * math.sin(t * 1.3 + j * 2.0)) for j in range(7)]); k = int(t * 3.4) % 2; ex(self.kinder[k], Pc[::2], gr=np.full(4, 0.66)); ex(self.kinder[1 - k], Pc[1::2], gr=np.full(3, 0.72))
                R.draw(self.m_hundg[int(1.45 * t / 0.9 * 8) % 8], I.place(x - 6.0, y + 3.0, 0.0, math.pi / 2))
        # Doppeldecker ueber der Heide
        if tag:
            fx, fy, fz, fa = self.flieger(t); M = I.tr(fx, fy, fz) @ I.rz(fa) @ I.rx(-0.22); R.draw(self.m_flug, M); R.draw(self.m_prop, M @ I.tr(2.35, 0, 0.6) @ I.ry(math.pi / 2), alpha=0.35, depth_write=False)
        # Rauch aus den Barackenkaminen (jede dritte Baracke ist geheizt)
        e = cam.eye
        for i, p in enumerate(self.kam):
            if (p[0] - e[0]) ** 2 + (p[1] - e[1]) ** 2 > 420.0 ** 2: continue
            for j in range(9):
                u = ((t * 0.10 + j / 9.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(W.m_rauch, I.place(p[0] - 10.0 * u * u + w_ * u, p[1] + 5.0 * u * u, p[2] + 0.2 + 5.0 * u, 0.0, 0.22 + 1.5 * u), alpha=0.13 * min(1.0, u * 8) * (1 - u) ** 1.5 * (1 - 0.6 * nacht), lit=0.35, depth_write=False)

    def am_tisch(self, Pf, tau, b, jx, jy):
        """Der Vorderste einer Schlange im 7-s-Takt: (x, y, Winkel, Art, Phase). 0–1,5 s tritt er an den Tisch, 1,5–4,0 s nimmt und schultert er das Gewehr, danach geht er zum Abgang Pf[3]."""
        A = (Pf[4][0] + jx, Pf[4][1] + jy); Tb = (Pf[4][0] - 1.5, Pf[4][1] + b * 0.75); Z = (Pf[3][0] + jx, Pf[3][1] + jy)
        if tau < 1.5: e = _trap(tau, 1.5, 0.3); d = math.hypot(Tb[0] - A[0], Tb[1] - A[1]); return A[0] + (Tb[0] - A[0]) * e, A[1] + (Tb[1] - A[1]) * e, (lambda w0: w0 + ((math.pi - w0 + math.pi) % (2 * math.pi) - math.pi) * _sm((e - 0.7) / 0.3))(math.atan2(Tb[1] - A[1], Tb[0] - A[0])), "hin", d * e / 1.5
        if tau < 4.0: return Tb[0], Tb[1], math.pi, "nimmt", (tau - 1.5) / 2.5 * 0.999
        e = _trap(tau - 4.0, 2.6, 0.3); d = math.hypot(Z[0] - Tb[0], Z[1] - Tb[1]); w = math.atan2(Z[1] - Tb[1], Z[0] - Tb[0]); dw = (w - math.pi + math.pi) % (2 * math.pi) - math.pi
        return Tb[0] + (Z[0] - Tb[0]) * e, Tb[1] + (Z[1] - Tb[1]) * e, math.pi + dw * _sm(e / 0.25), ("ab" if 0.0 < e < 1.0 else "steht"), d * e / 1.5
    def menschen(self, t):
        """Orte (x, y) aller bewegten Leute an der Gewehrausgabe (Schlangen, Schlenderer) zur Zeit t – fuer einen Schattenkoerper je Bild (heimat.schattenkoerper), dieselbe Rechnung wie in zeichne()."""
        P = [self.h_leute.stand(i, t, lambda i_, tt: self.wa[i_])[:2] for i in range(self.h_leute.n)]; TZ = 7.0
        for k, Pf in enumerate(self.schl):
            tk = t + 2.3 * k + 100.0; c = math.floor(tk / TZ); p = tk / TZ - c
            for a in range(1, len(Pf)):
                A, B = Pf[a], Pf[a - 1]; weit = a < 4 or a > 10; e = p if weit else _trap(p * TZ, 1.3, 0.3)
                for b in (-1, 1):
                    pid = c + a + 1000 * b + 77 * k
                    if a == 4: P.append(self.am_tisch(Pf, p * TZ, b, 0.3 * (_h(pid, 1.0) - 0.5), 0.24 * (_h(pid, 2.0) - 0.5) + b * 0.42)[:2]); continue
                    P.append((A[0] + (B[0] - A[0]) * e + 0.3 * (_h(pid, 1.0) - 0.5), A[1] + (B[1] - A[1]) * e + 0.24 * (_h(pid, 2.0) - 0.5) + b * 0.42))
        return P
    def kuhgespann(self, t):
        """Kuhgespann mit Mistfuhre auf der Querstrasse von Osten zur Kreuzung (0,8 m/s); haelt vor der Kreuzung. -> (x, y, Winkel, Wegstrecke, steht)"""
        d = min(288.0, (0.8 * t + 150.0) % 420.0); x = -1670.0 - d; y = 612.0 + (x + 1640.0) / -340.0 * 15.0; return (x, y, math.atan2(15.0, -340.0), d, d >= 288.0)
    def pflug(self, t):
        a = self.W.acker; L = a[2] - a[0] - 24.0; d = (60.0 + 0.9 * t) % (2 * L); ri = 1 if d < L else -1; x = a[0] + 12.0 + (d if d < L else 2 * L - d); return (x, -235.0 + 0.0, ri)
