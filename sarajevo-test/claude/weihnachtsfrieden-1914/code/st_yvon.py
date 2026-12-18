"""st_yvon · Runde 12: gemeinsame Buehne fuer m_heiligabend (ab ~846 s) und n_begegnung – damit die lange Einstellung ohne Schnitt ueber die
Szenengrenze 941,2 s laufen kann, muessen beide Szenen DASSELBE zeichnen (Licht, Reif, Gefallene, alter Graben, Kleinkram, Moeckel und Huss).

Inhalt
  ENV_M / ENV_N / env(R, k)     Licht der sternklaren Frostnacht (m-Werte -> n-Werte stetig ueberblenden)
  tot(art) / Tote(R)            die englischen Gefallenen vom 19. 12. – SCHLAFF, verdreht, leicht verschneit (Nutzer, Runde 12, A5: „liegen wie zielend“)
  TOTE                          ihre Lage vor Zehmischs Draht (fuer m und n gleich)
  alter_graben(W)               der im Schlamm versunkene alte Graben hinter der Linie (m und n gleich, gleiche Zufallsfolge)
  details(W)                    Kleinkram der Weihnachtsnacht in beiden Graeben (Unterstandseingaenge mit Decke und Lichtschein, Feldpostpakete,
                                Kochgeschirr, Kerzenstumpen, ein Koksofen/Feuerkorb bei den Briten, Ofenrohr) -> (Geo, Glutpunkte)
  uhr(o, a, t)                  kleines Zeitraffer-Zeichen oben in der Mitte (Uhr mit schnell laufendem Zeiger) – jeder Zeitraffer im Film traegt es
  geisterspur                   Zeitraffer-Nachzieher (blasse Kopien vorher)

ANNAHMEN (historisch korrekt geht vor Bildwunsch)
  * Haltung der Gefallenen, Lage, Zahl (18) frei; fuenf Tage nach dem Angriff vom 19. 12. bei leichtem Schnee am 23. 12.: duenne Schneedecke auf Ruecken und
    Beinen. Muetzen und Gewehre liegen neben ihnen. Kein Blut, keine Wunden (Vorgabe: Gewalt zurueckhaltend).
  * Unterstandseingaenge mit Zeltbahn/Decke, Pakete aus der Heimat auf dem Auftritt, Kerzenstumpen: allgemein fuer Weihnachten 1914 belegt
    (Feldpost-Liebesgaben, Kerzen und Baeumchen), Lage und Zahl hier frei. Feuerkorb (brazier) bei den Briten: im Winter 1914/15 ueblich, hier angenommen.
"""
import math
import numpy as np
from PIL import ImageDraw
import drei, front, innen as I
from drei import Geo, ramp, ease

KH = np.array(front.KHAKI); HAUT = np.array(I.SKIN); SCHNEE = (0.86, 0.88, 0.93)
ENV_M = dict(sunCol=(0.70, 0.74, 0.84), skyCol=(0.36, 0.40, 0.51), gndCol=(0.21, 0.23, 0.29))
ENV_N = dict(sunCol=(0.66, 0.74, 0.98), skyCol=(0.36, 0.43, 0.64), gndCol=(0.20, 0.24, 0.34))
FEST = dict(stars=1.0, zenith=(0.020, 0.036, 0.090), fogCol=(0.10, 0.135, 0.23), sunDir=(-0.50, -0.42, 0.76))

def env(R, k=1.0):
    """Klare Frostnacht. k = 0: Werte von m_heiligabend.licht(klar=True), k = 1: Werte von n_begegnung (dazwischen stetig). Vorher W.licht(0.72) aufrufen."""
    E = R.env; E.update(FEST)
    for key in ENV_M: E[key] = tuple(a + (b - a) * k for a, b in zip(ENV_M[key], ENV_N[key]))

# ------------------------------------------------------------------------------------------------ die Gefallenen
def _koerper(g, P, col, hose, schnee):
    """P: Gelenkpunkte eines Liegenden (Blick des Kopfes egal). Rund modelliert wie die uebrigen Figuren, Kugelhaende, ohne Gesicht."""
    leder = (0.26, 0.18, 0.11); wickel = tuple(np.asarray(hose) * 0.82)
    s = Geo(); s.sphere((0, 0, 0), 1.0, col, 0.0, 12, 8); I.add(g, s, I.tr(*P["brust"]) @ I.rz(P.get("dreh", 0.0)) @ I.rx(P.get("roll", 0.0)) @ I.sc(0.27, 0.19, 0.125))
    s = Geo(); s.sphere((0, 0, 0), 1.0, hose, 0.0, 10, 6); I.add(g, s, I.tr(*P["huefte"]) @ I.rz(P.get("dreh", 0.0)) @ I.sc(0.17, 0.165, 0.11))
    I.limb(g, P["brust"], P["huefte"], 0.15, 0.15, col, 10)
    I.limb(g, P["hals"], P["kopf"], 0.05, 0.05, HAUT, 6); g.sphere(P["kopf"], 0.102, HAUT, 0.0, 10, 7)
    h = Geo(); h.sphere((0, 0, 0), 1.0, (0.20, 0.15, 0.10), 0.0, 9, 6); I.add(g, h, I.tr(*np.add(P["kopf"], P.get("haar", (0.0, 0.0, 0.03)))) @ I.sc(0.098, 0.098, 0.075))   # Haar (dunkel), oben am Hinterkopf
    I.limb(g, P["brust"], P["hals"], 0.07, 0.055, col, 8)
    for sd in ("r", "l"):
        sh, el, ha = P["sch_" + sd], P["ell_" + sd], P["hand_" + sd]; I.limb(g, sh, el, 0.055, 0.048, col, 8); I.limb(g, el, ha, 0.048, 0.042, col, 8); g.sphere(ha, 0.045, HAUT, 0.0, 7, 5)
        hu, kn, fu = P["hue_" + sd], P["knie_" + sd], P["fuss_" + sd]; I.limb(g, hu, kn, 0.085, 0.072, hose, 8); I.limb(g, kn, fu, 0.070, 0.060, wickel, 8)
        e = np.subtract(fu, kn); e = e / max(1e-6, np.linalg.norm(e)); q = np.add(fu, e * 0.05); I.limb(g, fu, (q[0] + P.get("zeh", 0.0) * 0.0, q[1], q[2] + 0.07), 0.058, 0.05, leder, 6)
    for (p, sx, sy) in schnee:                                                                         # Schnee: flache Kappen, die oben aus dem Stoff ragen (durchdringen statt aufliegen – kein Flimmern)
        s = Geo(); s.sphere((0, 0, 0), 1.0, SCHNEE, 0.0, 10, 6); I.add(g, s, I.tr(*p) @ I.sc(sx, sy, 0.045))

POSEN = [
    # 0 auf dem Bauch, Kopf zur Seite, ein Arm unter dem Leib, einer weit hinausgeworfen, ein Bein abgewinkelt
    dict(brust=(0.02, 0.0, 0.13), huefte=(-0.30, 0.02, 0.11), hals=(0.27, 0.03, 0.12), kopf=(0.40, 0.08, 0.10), roll=0.25, dreh=0.05,
         sch_r=(0.18, -0.18, 0.14), ell_r=(0.30, -0.46, 0.06), hand_r=(0.58, -0.60, 0.05), sch_l=(0.18, 0.18, 0.16), ell_l=(0.02, 0.30, 0.07), hand_l=(-0.18, 0.26, 0.06),
         hue_r=(-0.38, -0.09, 0.10), knie_r=(-0.80, -0.15, 0.08), fuss_r=(-1.20, -0.18, 0.07), hue_l=(-0.38, 0.10, 0.10), knie_l=(-0.62, 0.44, 0.09), fuss_l=(-1.02, 0.54, 0.08),
         muetze=(0.74, 0.32, 0.04, 0.6), gewehr=((-0.30, -0.72, 0.03), (0.86, -0.92, 0.03))),
    # 1 auf dem Ruecken, verdreht: Beine uebereinander, Arme ausgebreitet, Kopf nach hinten
    dict(brust=(0.0, 0.0, 0.12), huefte=(-0.30, -0.02, 0.11), hals=(0.27, -0.02, 0.11), kopf=(0.40, -0.05, 0.09), roll=-0.15, dreh=-0.08, haar=(0.03, 0.0, -0.035),
         sch_r=(0.18, -0.19, 0.13), ell_r=(0.30, -0.50, 0.06), hand_r=(0.20, -0.80, 0.05), sch_l=(0.18, 0.19, 0.13), ell_l=(0.06, 0.44, 0.06), hand_l=(-0.12, 0.60, 0.05),
         hue_r=(-0.38, -0.10, 0.10), knie_r=(-0.78, -0.02, 0.09), fuss_r=(-1.16, 0.12, 0.08), hue_l=(-0.38, 0.08, 0.10), knie_l=(-0.76, 0.04, 0.20), fuss_l=(-1.13, -0.12, 0.09),
         muetze=(0.62, -0.42, 0.04, 2.2), gewehr=((0.70, 0.55, 0.03), (-0.45, 0.95, 0.03))),
    # 2 auf der Seite, zusammengesunken, Knie angezogen
    dict(brust=(0.0, 0.0, 0.17), huefte=(-0.26, 0.06, 0.15), hals=(0.25, 0.0, 0.16), kopf=(0.37, 0.04, 0.11), roll=1.15, dreh=0.25,
         sch_r=(0.14, -0.04, 0.08), ell_r=(0.34, 0.10, 0.05), hand_r=(0.46, 0.26, 0.05), sch_l=(0.14, 0.03, 0.29), ell_l=(0.05, 0.28, 0.20), hand_l=(-0.12, 0.38, 0.08),
         hue_r=(-0.32, 0.02, 0.09), knie_r=(-0.40, 0.42, 0.09), fuss_r=(-0.82, 0.40, 0.07), hue_l=(-0.32, 0.08, 0.26), knie_l=(-0.36, 0.48, 0.25), fuss_l=(-0.80, 0.50, 0.17),
         muetze=(0.70, -0.25, 0.04, 1.2), gewehr=((-0.55, -0.48, 0.03), (0.60, -0.62, 0.03))),
    # 3 auf dem Bauch, gestreckt, Arme am Leib, Kopf seitlich, ein Knie hochgezogen
    dict(brust=(0.0, 0.0, 0.13), huefte=(-0.30, 0.0, 0.11), hals=(0.27, 0.0, 0.12), kopf=(0.40, -0.04, 0.10), roll=-0.2, dreh=-0.04,
         sch_r=(0.18, -0.18, 0.14), ell_r=(-0.04, -0.27, 0.07), hand_r=(-0.28, -0.24, 0.06), sch_l=(0.18, 0.18, 0.14), ell_l=(0.36, 0.38, 0.06), hand_l=(0.28, 0.62, 0.05),
         hue_r=(-0.38, -0.09, 0.10), knie_r=(-0.52, -0.46, 0.09), fuss_r=(-0.94, -0.52, 0.09), hue_l=(-0.38, 0.09, 0.10), knie_l=(-0.80, 0.16, 0.08), fuss_l=(-1.20, 0.20, 0.07),
         muetze=(0.30, 0.55, 0.04, 0.3), gewehr=((0.50, -0.62, 0.03), (1.40, 0.10, 0.03))),
]
def tot(art=0, col=KH, schnee=1.0, deutsch=False):
    """Ein Gefallener, schlaff und verdreht (nicht in Schuetzenhaltung). col = Rockfarbe; schnee = Staerke der Schneekappen (0 = frisch gefallen)."""
    P = POSEN[art % len(POSEN)]; g = Geo(); col = np.asarray(col, float); hose = col * 0.88; S = []
    if schnee > 0:
        k = schnee; br = np.asarray(P["brust"]); hu = np.asarray(P["huefte"])
        S = [((br[0], br[1], br[2] + 0.105), 0.20 * k, 0.12 * k), ((hu[0], hu[1], hu[2] + 0.085), 0.13 * k, 0.11 * k)]
        for sd in ("r", "l"): kn = np.asarray(P["knie_" + sd]); fu = np.asarray(P["fuss_" + sd]); m_ = (kn + fu) / 2; S.append(((m_[0], m_[1], m_[2] + 0.055), 0.16 * k, 0.07 * k))
        S.append(((br[0] + 0.02, br[1] + 0.27, 0.0), 0.34 * k, 0.11 * k))                                   # angewehter Schnee am Koerper
    _koerper(g, P, tuple(col), tuple(hose), S)
    mx, my, mz, mw = P["muetze"]                                                                       # Muetze liegt daneben
    if deutsch: g.revolve([(0.115, 0.0), (0.118, 0.07), (0.0005, 0.075)], 12, (0.36, 0.38, 0.33), 0.0, center=(mx, my, mz - 0.035), cap=True)
    else:
        m = Geo(); m.revolve([(0.11, 0.0), (0.112, 0.05), (0.14, 0.065), (0.0005, 0.075)], 12, tuple(KH * 0.92), 0.0, cap=True); I.add(g, m, I.tr(mx, my, mz - 0.035) @ I.ry(0.35) @ I.rz(mw))
    a, b = (np.asarray(p, float) for p in P["gewehr"]); e = (b - a) / np.linalg.norm(b - a)                 # Gewehr liegt neben ihm, nicht in den Haenden
    I.limb(g, a, a + e * 0.32, 0.030, 0.022, (0.28, 0.18, 0.10), 6); I.limb(g, a + e * 0.30, b - e * 0.12, 0.020, 0.017, (0.28, 0.18, 0.10), 6); I.limb(g, b - e * 0.14, b, 0.010, 0.009, (0.10, 0.10, 0.11), 5)
    if schnee > 0: s = Geo(); s.sphere((0, 0, 0), 1.0, SCHNEE, 0.0, 8, 5); I.add(g, s, I.tr(*((a + b) / 2 + (0, 0, 0.02))) @ I.rz(math.atan2(e[1], e[0])) @ I.sc(0.30, 0.05, 0.03))
    return g

# Lage vor Zehmischs Draht (Abstand vor der Linie gx(764), y relativ zu 764, Drehung, Pose) – Runde 12: 18 statt 9, alle liegend
TOTE = ((21.0, -7.5, 0.3, 0), (23.5, -2.0, 2.9, 1), (20.0, 2.5, 3.5, 2), (26.0, 5.5, 0.9, 3), (22.5, 10.5, 2.4, 0), (28.0, -11.0, 3.3, 2), (31.0, 1.0, 0.2, 1), (24.0, 15.0, 3.0, 3),
        (33.0, -5.0, 2.0, 0), (35.5, 5.8, 1.2, 2), (29.5, 13.0, 4.4, 1), (38.0, -1.5, 5.1, 3), (19.5, -14.0, 0.8, 1), (34.0, -12.5, 2.6, 0), (41.0, 4.5, 0.4, 2), (27.0, 20.5, 1.9, 0),
        (43.5, -8.0, 3.8, 3), (25.5, -19.0, 5.6, 2))
class Tote:
    def __init__(self, R, W, yz=764.0):
        self.R, self.W = R, W; self.m = [R.mesh(tot(a)) for a in range(len(POSEN))]; gz = float(W.gx(yz)); self.lage = [(gz - d, yz + y, w, a) for (d, y, w, a) in TOTE]
    def zeichne(self, alle=True):
        R, W = self.R, self.W
        for (x, y, w, a) in (self.lage if alle else self.lage[:9]): R.draw(self.m[a], I.place(x, y, float(W.H(x, y)) + 0.005, w))
    def ort(self, i): x, y, w, a = self.lage[i]; return (x, y, float(self.W.H(x, y)))

# ------------------------------------------------------------------------------------------------ der alte, versunkene Graben (m und n gleich)
def alter_graben(W):
    g = Geo(); r = np.random.default_rng(24); H = lambda x, y: float(W.H(x, y)); ys = np.arange(735.0, 795.01, 1.5)
    for a, b in zip(ys[:-1], ys[1:]):
        q = []
        for (yy, dx) in ((a, 8.7), (a, 10.3), (b, 10.3), (b, 8.7)): x = float(W.gx(yy)) + dx + 0.25 * math.sin(yy * 0.9); q.append((x, yy, H(x, yy) + 0.07))
        g.quads([q], (0.17, 0.16, 0.15))
    for i in range(420):
        yy = r.uniform(735, 795); sd = r.choice((-1, 1)); x = float(W.gx(yy)) + 9.5 + sd * r.uniform(0.7, 1.35); s = Geo(); s.sphere((0, 0, 0), 1.0, np.array((0.30, 0.24, 0.16)) * r.uniform(0.7, 1.05), 0.0, 6, 4)
        I.add(g, s, I.tr(x, yy, H(x, yy) + 0.05) @ I.sc(r.uniform(0.18, 0.42), r.uniform(0.2, 0.5), r.uniform(0.08, 0.2)))
    for i in range(14):
        yy = 737.0 + 4.1 * i + r.uniform(-1, 1); x = float(W.gx(yy)) + 9.5 + r.uniform(-0.5, 0.5); z = H(x, yy); w = r.uniform(0, 3.14); e = np.array((math.cos(w), math.sin(w), 0.0)) * r.uniform(0.6, 1.1)
        I.limb(g, (x - e[0], yy - e[1], z + 0.06), (x + e[0], yy + e[1], z + r.uniform(0.15, 0.6)), 0.06, 0.06, (0.33, 0.26, 0.17), 5)
    return g

# ------------------------------------------------------------------------------------------------ Kleinkram der Weihnachtsnacht
def details(W, ya=735.0, yb=815.0):
    """Feste Kleinigkeiten in beiden Graeben (y ya..yb). -> (Geo, Glut) ; Glut = [(x, y, z, Farbe, Staerke)] fuer weiche Lichthoefe (keine Punktlichter)."""
    g = Geo(); r = np.random.default_rng(1224); glut = []; H = lambda x, y: float(W.H(x, y)); TF = 1.2
    for y in np.arange(ya + 3.0, yb, 9.5):                                                            # deutsche Seite
        y = float(y + r.uniform(-1.5, 1.5)); x = float(W.gx(y)); zf = H(x, y) + 0.04 - TF
        k = int(r.integers(0, 4))
        if k == 0:                                                                                     # Unterstandseingang in der Rueckwand: Rahmen, Zeltbahn als Vorhang, Lichtspalt
            xr = x + 0.47; I.limb(g, (xr, y - 0.42, zf), (xr, y - 0.42, zf + 1.30), 0.05, 0.05, (0.30, 0.22, 0.14), 5); I.limb(g, (xr, y + 0.42, zf), (xr, y + 0.42, zf + 1.30), 0.05, 0.05, (0.30, 0.22, 0.14), 5)
            g.box((xr - 0.06, y - 0.52, zf + 1.28), (xr + 0.06, y + 0.52, zf + 1.40), (0.30, 0.22, 0.14)); g.box((xr - 0.035, y - 0.38, zf + 0.06), (xr - 0.005, y + 0.38, zf + 1.27), (0.30, 0.29, 0.24))
            g.box((xr - 0.03, y + 0.05, zf + 0.06), (xr - 0.02, y + 0.09, zf + 1.20), (1.0, 0.72, 0.36), 2.2); glut.append((xr - 0.12, y + 0.07, zf + 0.70, (1.0, 0.70, 0.36), 0.16))
        elif k == 1:                                                                                   # Feldpostpakete auf dem Auftritt, Schnur, ein offener mit Papier
            for j in range(int(r.integers(2, 4))):
                w, d, h = r.uniform(0.22, 0.34), r.uniform(0.16, 0.24), r.uniform(0.10, 0.18); xx = x - 0.74 + r.uniform(-0.08, 0.08); yy = y + 0.3 * j; z0 = zf + 0.5 + 0.005
                I.rbox(g, (xx - d / 2, yy - w / 2, z0), (xx + d / 2, yy + w / 2, z0 + h), tuple(np.array((0.62, 0.50, 0.33)) * r.uniform(0.8, 1.1)), 0.012); g.box((xx - d / 2 - 0.004, yy - 0.012, z0), (xx + d / 2 + 0.004, yy + 0.012, z0 + h + 0.004), (0.82, 0.78, 0.64))
        elif k == 2:                                                                                   # Kochgeschirr und Kerzenstumpen auf dem Auftritt
            xx = x - 0.74; g.revolve([(0.0005, 0.0), (0.08, 0.0), (0.085, 0.13), (0.0005, 0.13)], 10, (0.30, 0.31, 0.30), 0.0, center=(xx, y, zf + 0.505), cap=True)
            I.limb(g, (xx, y + 0.25, zf + 0.505), (xx, y + 0.25, zf + 0.58), 0.022, 0.022, (0.90, 0.86, 0.74), 6); g.sphere((xx, y + 0.25, zf + 0.60), 0.018, (1.0, 0.78, 0.36), 3.0, 6, 4); glut.append((xx, y + 0.25, zf + 0.61, (1.0, 0.74, 0.36), 0.10))
        else:                                                                                          # Gewehre an der Brustwehr, Spaten
            for j in range(2): I.limb(g, (x - 0.55, y + 0.25 * j, zf + 0.50), (x - 0.95, y + 0.25 * j + 0.05, zf + 1.75), 0.02, 0.016, (0.28, 0.18, 0.10), 5)
            I.limb(g, (x + 0.40, y - 0.4, zf + 0.02), (x + 0.30, y - 0.5, zf + 0.95), 0.018, 0.016, (0.42, 0.31, 0.18), 5)
    for y in np.arange(ya + 6.0, yb, 13.0):                                                           # britische Seite: Feuerkoerbe (Koks), Kochgeschirr, Kisten
        y = float(y + r.uniform(-2.0, 2.0)); x = float(W.bx(y)); zf = H(x, y) + 0.04 - TF; xx = x + 0.25
        if int(y) % 2 == 0:
            g.revolve([(0.0005, 0.25), (0.17, 0.25), (0.20, 0.60), (0.0005, 0.60)], 10, (0.12, 0.11, 0.11), 0.0, center=(xx, y, zf), cap=True)
            for j in range(3): a = 2.1 * j; I.limb(g, (xx + 0.15 * math.cos(a), y + 0.15 * math.sin(a), zf + 0.27), (xx + 0.24 * math.cos(a), y + 0.24 * math.sin(a), zf), 0.02, 0.02, (0.12, 0.11, 0.11), 4)
            g.sphere((xx, y, zf + 0.60), 0.14, (1.0, 0.42, 0.14), 2.6, 8, 4); glut.append((xx, y, zf + 0.72, (1.0, 0.50, 0.20), 0.22))
        else: I.rbox(g, (x + 0.05, y - 0.25, zf), (x + 0.45, y + 0.25, zf + 0.32), (0.42, 0.32, 0.20), 0.02)
    return g, glut
def glut_zeichnen(R, glut, cam, t, k=1.0, weit=60.0):
    e = np.asarray(cam.eye)
    for j, (x, y, z, col, a) in enumerate(glut):
        d = math.dist((x, y, z), e)
        if d < weit: R.schein((x, y, z), 0.25 + 0.006 * d, col, a * k * (1.0 + 0.06 * math.sin(1.7 * t + j)))

# ------------------------------------------------------------------------------------------------ Zeitraffer
def uhr(o, a, t, x=960.0, y=74.0, r=30.0, text="TIME-LAPSE"):
    """Zeitraffer-Zeichen: kleines Zifferblatt, der grosse Zeiger laeuft schnell um (eine Runde je 1,2 s), darunter ein kleines Wort."""
    if a <= 0.004: return
    o.dot((x, y), r + 6, (10, 15, 25), 0.70 * a); o.dot((x, y), r, (226, 220, 200), 0.92 * a)
    for i in range(12): w = i * math.pi / 6; o.line([(x + 0.78 * r * math.sin(w), y - 0.78 * r * math.cos(w)), (x + 0.92 * r * math.sin(w), y - 0.92 * r * math.cos(w))], (40, 40, 44), 2.0, a)
    w = 2 * math.pi * t / 1.2; o.line([(x, y), (x + 0.80 * r * math.sin(w), y - 0.80 * r * math.cos(w))], (30, 30, 34), 3.0, a); w2 = 2 * math.pi * t / 14.4; o.line([(x, y), (x + 0.52 * r * math.sin(w2), y - 0.52 * r * math.cos(w2))], (30, 30, 34), 4.0, a)
    o.dot((x, y), 3.5, (196, 62, 52), a)
    if text: o.text((x, y + r + 12), text, "Inter-Bold.otf", 15, (226, 220, 200), a, "m", 1.6)

# ------------------------------------------------------------------------------------------------ Figuren je Bild (gemeinsam fuer m und n)
class NahMixin:
    """Braucht self.R, self.W, self._nah (dict), self.m_atem (R.dampf). Gleiche Haltung wie im Bild davor -> Netz wird nicht neu gebaut."""
    def Hf(self, x, y): return float(self.W.H(x, y))
    def nah(self, key, bau, x, y, ang, z=None, alpha=1.0, M=None, **kw):
        k2 = repr(sorted(kw.items(), key=lambda e: e[0])); alt = self._nah.get(key)
        if alt is not None and alt[0] == k2: g = alt[1]; m = self.W.tmp[key]
        else: g = bau(**kw); m = self.W._mesh(key, g, False); self._nah[key] = (k2, g)
        z = self.Hf(x, y) if z is None else z; M = I.place(x, y, z, ang) if M is None else M
        if alpha > 0.01: self.R.draw(m, M, alpha=min(1.0, alpha))
        return g, M
    def hand(self, g, M, k=1): return (M @ np.append(np.asarray(g.hands[k], float), 1.0))[:3]
    def kopf(self, g, M, dz=0.16): p = (M @ g.Hd @ np.array((0, 0, 0, 1.0)))[:3]; return (p[0], p[1], p[2] + dz)
    def atem(self, p, ang, t, k=0.0, a=1.0):
        u = (t * 0.36 + k) % 1.0
        if u < 0.55: self.R.draw(self.m_atem, I.place(p[0] + (0.16 + 0.34 * u) * math.cos(ang), p[1] + (0.16 + 0.34 * u) * math.sin(ang), p[2] - 0.20 + 0.10 * u, 0.0, 0.05 + 0.15 * u), alpha=0.22 * a * (1 - u / 0.55) * min(1.0, u / 0.08), depth_write=False)

# ------------------------------------------------------------------------------------------------ Zehmischs Bucht (m und n gleich: Anschluss bei 941,2)
NFG = dict(coat=(0.355, 0.383, 0.322), legs=(0.305, 0.33, 0.277))                                      # Feldgrau der Nahfiguren in m_heiligabend
def christbaum(h, kerzen=10, seed=0):
    """Christbaum (auch m_heiligabend.tanne). Runde 14: statt vier glatter, einfarbiger Kegel gestufte Zweigebenen (6 bei grossen, 4 bei kleinen Baeumen)
    mit unregelmaessig gezacktem Rand (7–15 Zweigspitzen je Ebene, Abstand >= ~10 cm, Spitzen leicht haengend), Farbe je Zweig verschieden, innen dunkler,
    aussen heller; Unterseite dunkel. Kerzen auf dem Zweig bei 0,8 des Spitzenradius (vorher 0,93 = schwebend am Rand), Flammen runder (10×7).
    -> (Geo, Kerzenorte); Kerzenort = Fuss der Kerze + 0,02 h (Flamme bei z + 0,055 h, wie bisher)."""
    g = Geo(); r = np.random.default_rng(seed); I.limb(g, (0, 0, 0), (0, 0, h * 0.25), h * 0.03, h * 0.025, (0.26, 0.18, 0.11), 6); L = []
    nt = 6 if h > 1.0 else 4; gruen = np.array((0.085, 0.195, 0.115)); wk = np.array([1.0 - 0.74 * i / (nt - 1.0) for i in range(nt)]); kz = np.floor(kerzen * wk / wk.sum()).astype(int); kz[np.argsort(-(kerzen * wk / wk.sum() - kz))[:kerzen - kz.sum()]] += 1   # Kerzen nach Ebenengroesse verteilt
    P = lambda rad, w, z: np.array((rad * math.cos(w), rad * math.sin(w), z)); top = h
    for i in range(nt):
        s = i / (nt - 1.0); z0 = h * (0.15 + 0.64 * s); th = h * (0.30 - 0.07 * s); rr = h * 0.31 * (1.0 - 0.74 * s); z1 = z0 + th; top = z1
        nz = int(round(6.0 + 9.0 * rr / (0.31 * h))) if h > 1.0 else int(round(5.0 + 4.0 * rr / (0.31 * h)))
        W = np.sort(r.uniform(0, 6.283) + 6.283 * (np.arange(nz) + r.uniform(-0.22, 0.22, nz)) / nz)
        rt = rr * r.uniform(0.88, 1.10, nz); dr = h * r.uniform(0.012, 0.035, nz)                                     # Spitzenradius, Haengen der Spitze
        ap = np.array((r.uniform(-0.01, 0.01) * h, r.uniform(-0.01, 0.01) * h, z1)); mz = np.array((0.0, 0.0, z0 + th * 0.12))
        cz = [gruen * r.uniform(0.74, 1.24) * np.array((r.uniform(0.88, 1.14), 1.0, r.uniform(0.86, 1.12))) for _ in range(nz)]
        T, C, U = [], [], []
        for k in range(nz):
            k2 = (k + 1) % nz; w, wn = W[k], W[k2] + (6.283 if k2 == 0 else 0.0)
            tip = P(rt[k], w, z0 - dr[k]); tipn = P(rt[k2], wn, z0 - dr[k2]); tal = P(0.62 * min(rt[k], rt[k2]), 0.5 * (w + wn), z0 + th * 0.10)   # Einschnitt zwischen zwei Zweigen
            mid = P(0.50 * rt[k], w, z0 + th * 0.47); midn = P(0.50 * rt[k2], wn, z0 + th * 0.47)                        # Grat des Zweigs
            ci, c0, c1 = cz[k] * 0.82, cz[k], cz[k2]
            for tri, col in (((tip, tal, mid), (c0 * 1.22, ci, c0)), ((tal, tipn, midn), (ci, c1 * 1.22, c1)), ((mid, tal, midn), (c0, ci, c1)), ((mid, midn, ap), (c0 * 0.95, c1 * 0.95, c0 * 0.85))):
                T.append(tri); C.append(col); U.append(False)
            for tri in ((tip, mz, tal), (tal, mz, tipn)): T.append(tri); C.append((c0 * 0.45,) * 3); U.append(True)          # Unterseite dunkel (von unten nicht hohl)
        T = np.array(T, float); C = np.array(C, float); U = np.array(U)
        nf = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); nf /= np.maximum(np.linalg.norm(nf, axis=1, keepdims=True), 1e-9)
        ce = T.mean(1)[:, :2]; ce /= np.maximum(np.linalg.norm(ce, axis=1, keepdims=True), 1e-9); kon = np.concatenate([ce * 0.80, np.full((len(T), 1), 0.60)], 1)
        nf *= np.where((nf * kon).sum(1) < 0, -1.0, 1.0)[:, None]; nn = 0.55 * nf + 0.45 * kon; nn[U] = (0.0, 0.0, -1.0); nn /= np.linalg.norm(nn, axis=1, keepdims=True)
        g.tris(T, C, 0.0, np.repeat(nn[:, None], 3, 1))
        if kz[i]:                                                                                                       # Kerzen dieser Ebene auf Zweigspitzen, Fuss auf dem Grat bei 0,8 rt
            for k in np.sort(r.choice(nz, size=min(nz, kz[i]), replace=False)):
                rk = 0.80 * rt[k]; zt = z0 - dr[k]; zk = zt + (z0 + th * 0.47 - zt) * 0.4; L.append((rk * math.cos(W[k]), rk * math.sin(W[k]), zk + h * 0.02))
    for p in L: I.limb(g, (p[0], p[1], p[2] - h * 0.02), (p[0], p[1], p[2] + h * 0.035), h * 0.0105, h * 0.0105, (0.92, 0.90, 0.82), 7); g.sphere((p[0], p[1], p[2] + h * 0.055), max(0.022, h * 0.017), (1.0, 0.78, 0.36), 3.2, 10, 7)
    g.sphere((0, 0, top + h * 0.004), h * 0.014, (1.0, 0.82, 0.40), 2.2, 10, 7); return g, L
def decke(g, xt, ya, yb, z):
    """Tischdecke (Runde 14): leicht warmes Weissleinen ~0,58 statt 0,86; bei 0,62 lief die Mitte im Laternenlicht noch voll aus (strahlte im Laternenlicht rein weiss), 4 cm ueber die Brettkanten, an den Laengsseiten
    ein 7 cm hoher Behang mit weichen Falten (Wellen 18 cm, Abstand zur Brettkante >= 2,5 cm)."""
    lein = np.array((0.585, 0.565, 0.52)); g.box((xt - 0.27, ya + 0.05, z), (xt + 0.27, yb - 0.05, z + 0.015), tuple(lein))
    ys = np.linspace(ya + 0.05, yb - 0.05, 49)
    for sd in (-1, 1):
        Q, Cq = [], []
        for y0, y1 in zip(ys[:-1], ys[1:]):
            f = lambda y: 0.27 + 0.005 * math.sin((y - ya) * 2 * math.pi / 0.18); u = lambda y: 0.072 + 0.010 * math.sin((y - ya) * 2 * math.pi / 0.18 + 1.1)
            Q.append([(xt + sd * 0.27, y0, z + 0.015), (xt + sd * 0.27, y1, z + 0.015), (xt + sd * f(y1), y1, z - u(y1)), (xt + sd * f(y0), y0, z - u(y0))])
            Cq.append(lein * (0.88 + 0.07 * math.sin((0.5 * (y0 + y1) - ya) * 2 * math.pi / 0.18)))
        g.quads(Q, np.array(Cq))
def gabentisch(R, W, YZ=764.0):
    """Gabentisch auf dem Auftritt der Bucht (Nuesse, Aepfel, Lebkuchen, Stollen, Baeumchen) und der Sitzende – aus m_heiligabend hierher verlegt (Runde 12).
    -> dict(m_tisch, tk, p_tisch, licht_t, m_sitz, M_sitz)"""
    import messines as MS
    gz = float(W.gx(YZ)); zf = float(W.H(gz, YZ)) + 0.04 - MS.TIEF_F; d = {}
    g = Geo(); xt = float(W.gx(764.45)) - 0.74; zt = zf + 0.50; ya, yb = 763.75, 765.15; holz = (0.42, 0.31, 0.19)
    for yy in (ya + 0.15, yb - 0.45): I.rbox(g, (xt - 0.19, yy, zt), (xt + 0.19, yy + 0.30, zt + 0.30), (0.34, 0.25, 0.15), 0.01)
    g.box((xt - 0.23, ya, zt + 0.30), (xt + 0.23, yb, zt + 0.335), holz); decke(g, xt, ya, yb, zt + 0.335); zo = zt + 0.35
    def schale(yy, col, n, rk, seed):
        rr = np.random.default_rng(seed); g.revolve([(0.05, zo), (0.115, zo + 0.012), (0.125, zo + 0.05)], 10, (0.50, 0.36, 0.24), 0.0, center=(xt + 0.02, yy, 0), cap=True)
        for i in range(n): a = 6.28 * i / n; q = 0.062 * (i % 2 + 0.6); g.sphere((xt + 0.02 + q * math.cos(a), yy + q * math.sin(a), zo + 0.055 + 0.03 * (i % 3 == 0)), rk, tuple(np.array(col) * rr.uniform(0.85, 1.1)), 0.0, 7, 5)
    schale(ya + 0.22, (0.45, 0.30, 0.16), 9, 0.034, 1); schale(ya + 0.52, (0.70, 0.13, 0.10), 6, 0.046, 2)
    for i in range(4): I.rbox(g, (xt - 0.10 + 0.012 * i, ya + 0.72 + 0.012 * i, zo + 0.022 * i), (xt + 0.09 + 0.012 * i, ya + 0.86 + 0.012 * i, zo + 0.022 * i + 0.02), (0.44, 0.26, 0.12), 0.006)
    s = Geo(); s.sphere((0, 0, 0), 1.0, (0.90, 0.87, 0.78), 0.0, 10, 6); I.add(g, s, I.tr(xt, ya + 1.07, zo + 0.05) @ I.sc(0.085, 0.14, 0.055))
    tb, tk = christbaum(0.42, 6, 3); I.add(g, tb, I.tr(xt - 0.04, yb - 0.16, zo)); d["tk"] = [(xt - 0.04 + p[0], yb - 0.16 + p[1], zo + p[2] + 0.03) for p in tk]; d["m_tisch"] = R.mesh(g)
    d["p_tisch"] = [(xt, ya + 0.22, zo + 0.08), (xt, ya + 0.52, zo + 0.09), (xt, ya + 0.80, zo + 0.08), (xt, ya + 1.07, zo + 0.10)]; d["licht_t"] = (xt + 0.25, yb - 0.3, zo + 0.35)
    g = MS.landser(None, rucksack=False, nah=True, **NFG, sit=True, seat=0.50, nod=0.1, arms=((0.5, 1.2), (0.5, 1.2))); d["m_sitz"] = R.mesh(g); d["M_sitz"] = I.place(float(W.gx(762.15)) - 0.66, 762.15, zf, 0.25)
    return d
