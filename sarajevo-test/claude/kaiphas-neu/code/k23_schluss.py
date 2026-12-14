"""k23 – Schluss (28:36,5–30:12,0). NEUE SPRECHERFASSUNG (8. Runde): die Tonspur ist 1811,8 s lang (vorher 1776,1); bis ~1730,5 gleich,
der Petrus-Absatz ist neu und laenger (1736,2–1784,1 statt 1736,4–1748,4), der Schluss im Oelgarten liegt DT = 35,69 s spaeter.

ABLAUF: Anfang im GARTEN VON HEUTE (K22.Garten, wie das Ende von k22) – 1723,3–1725,0 Ueberblendung auf Jerusalem im Abendlicht – EINE ruhige
Fahrt zur Oberstadt, es wird Nacht (unveraendert bis 1736).
  1736,2 "Think of Peter, at the fire in the courtyard. Three times, he said: I don't know him." – Lupe links: dasselbe Feuer im Hof wie in k12/k22
         (K22.Hof), Tafel DENIED 3x.
  1742,7 "John tells of a second fire, later, by the lake." – Landkarte Jerusalem -> See, Lupe rechts: das Kohlenfeuer am Ufer.
  1746,0 Ueberblendung in dieses Bild (dieselbe Kamera, jetzt Vollbild): Joh 21,9–17. Jesus SITZT am Feuer (Fisch und Brot), Petrus kommt den
         Strand entlang und bleibt mit gesenktem Kopf vor ihm stehen. 1752,6 die Frage (Blase mit Herz), dreimal; 1756 "once for every time Peter
         denied him": ueber Petrus drei Kreuze; 1760,3 aus jedem wird ein Haken ("each time, Peter says yes"), er hebt den Kopf. 1762 Jesus steht
         auf, geht um das Feuer zu ihm, legt ihm die Hand auf die Schulter ("He's forgiven"); 1765,9 "leader of all his followers": Jesus weist
         auf die sechs anderen (Joh 21,2: sieben Juenger am See), sie stehen auf und stellen sich im Halbkreis um Petrus – "Feed my sheep".
  1771,5 Ueberblendung zurueck in den GARTEN VON HEUTE ("the offer these texts make to you, too"): die Kamera geht hinter den Leser; die Tritt-
         platten fuehren zu einem OFFENEN Gartentor ("the way back is open"), der Leser hebt den Kopf.
  1783,7 Ueberblendung in den Oelgarten bei Nacht – ab hier der bisherige Schluss, unveraendert, nur um DT spaeter (intern mit der alten Zeit
         tz = ta - DT gerechnet): Fackelkette, Lupe aus seiner Sicht, der Weg nach Osten als Linie, Rueckzug zur Totale, einzige Abblende.
Gezeigt wird nur, was der Sprecher sagt; die Aussagen des Schlusses sind Glaubensaussagen des Textes und werden nicht als Befund beschriftet.

QUELLEN: Mk 14,54.66–72 (Feuer im Hof, drei Leugnungen); Joh 21,2.9.15–17 (sieben Juenger, Kohlenfeuer mit Fisch und Brot, drei Mal "Liebst du
mich?", "Weide meine Schafe"); Joh 18,1–4 (Garten jenseits des Kidron; Laternen, Fackeln); Mk 14,42.
ANNAHMEN / frei gestaltet: Garten, Gartentor und Leser von heute; Ufer, Boot, Sitzstein, Aufstellung und Wege der Figuren am See – Ort am See nicht
ueberliefert (Marke am Nordwestufer); dass Jesus sitzt, sagt der Sprecher (Joh 21,9 nennt nur das Feuer); die Hand auf der Schulter und der
Halbkreis sind Bild fuer "forgiven" und "leader" (Joh 21,15–17 nennt nur die Worte); Lage des Hauses des Hohepriesters = Annahme (im Hauptbild
nur der Feuerschein, die Menschen zeigt die Lupe); Fackelzug durch das Stadttor im Suedosten (wie k10, Annahme), Zahl und Aussehen der Traeger
frei; ZEITGERAFFT: die Kette legt im Bild rund 6 m/s zurueck; der Weg nach Osten ist die Strasse ueber den Oelberg Richtung Jericho
(stadt.WEGE_LANG[0]); Mondstand schematisch; wo genau er im Hain stand, ist nicht ueberliefert.
python3 code/k23_schluss.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo

def _trapez(u, k=0.2):
    """0..1 mit weichem Anfahren und Abbremsen (Anteil k), dazwischen gleichmaessig."""
    u = min(1.0, max(0.0, u)); return (u * u / (2 * k) if u < k else (k / 2 + (u - k)) if u < 1 - k else (1 - k) - (1 - u) ** 2 / (2 * k)) / (1 - k)
def _wmix(a, b, w): return a + ((b - a + math.pi) % (2 * math.pi) - math.pi) * w
def _mix(A, B, u): return (A.astype(np.float32) * (1 - u) + B.astype(np.float32) * u + 0.5).astype(np.uint8)
import stadt
import k_gemein as KG, innen, blase
import k22_bilanz as K22                                     # der Garten (Anschluss) und der Hof bei Nacht (dieselbe Kulisse wie die BEFORE-Lupe)
from PIL import Image

A0, A1 = 1716.5, 1812.0     # Zeiten aus der NEUEN TONSPUR (8. Runde; Sprechpausen gemessen, siehe quellen/wortzeiten-schluss-neu.md); sie endet 1811,8
DT = 35.69                  # um so viel liegt der Schluss ("And then the man in the olive grove …") spaeter als in der alten Tonspur (alt 1749,10 -> neu 1784,79)
T_UFER = (1745.9, 1747.0)   # Ueberblendung Landkarte/Lupen -> das Ufer als Vollbild ("Jesus is sitting there" 1746,3)
T_HEUTE = (1771.5, 1772.6)  # Ueberblendung Ufer -> Garten von heute ("That's the offer these texts make to you, too" 1772,3)
T_HAIN = (1783.7, 1785.0)   # Ueberblendung Garten -> Oelgarten bei Nacht ("And then the man in the olive grove" 1784,8)
T_FRAGE = (1752.6, 1754.35, 1755.0)    # "Do you love me?" 1752,6 · "Three times." 1754,3
T_NEIN = (1756.2, 1756.95, 1757.7)     # "Once for every time Peter denied him." 1756,0–1758,3
T_JA = (1760.35, 1760.75, 1761.15)     # "And each time, Peter says yes." 1759,1–1761,4
SJ = (-1.20, 0.15); SP = (1.25, 0.15); J1 = (0.72, -0.42)       # Ufer (lokal, Feuer im Ursprung): Jesu Sitzstein · Petrus vor ihm · wo Jesus zuletzt neben ihm steht
SITZ = 0.36
T_K22 = 92.8                                                 # Dauer von k22 (Welt.bild rechnet mit Szenenzeit; Rauch laeuft weiter)
T_STADT = (1723.3, 1725.0)                                   # Ueberblendung Garten -> Jerusalem ("then death wouldn't be the end" 1723,5)
SONNE0 = (252.0, 9.0)
NMAX = 0.60                                                  # Nacht wie k07: 0,6 zwischen Tag und Vollmond, kuehl getoent – das Modell bleibt lesbar
T_KARTE = (1742.6, 1748.7)                                   # Landkarte unter den beiden Lupen ("John tells of a second fire, later, by the lake" 1742,7–1745,7)
T_AB = 1773.7                                                # Abblende 1773,7–1776,2 (alte Zeit tz; neu 1809,4–1811,8)
JW = (369.7, 137.4)                                          # der Eine im Hain: IM EINGANG des Hains (Joh 18,4: er geht ihnen entgegen) – 45 m westlich der Stelle aus k10; von dort ist der Blick ins Tal frei
WARM = (1.0, 0.62, 0.25)
PF = lambda **kw: KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)   # Petrus wie k12

def _traeger(ph):
    """Fackeltraeger (eine Gestalt fuer alle, frei): dunkles Gewand, die Rechte haelt die Fackel hoch."""
    g = KG.gewandfigur(1.74, (0.34, 0.32, 0.36), kopf=(0.28, 0.26, 0.30), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=ph, reach=(None, (0.30, -0.26, 1.42)))
    innen.limb(g, (0.30, -0.26, 1.30), (0.33, -0.26, 2.02), 0.022, 0.03, (0.30, 0.22, 0.15), 8); return g

def _herz(d, P, linie, s):
    """Blasen-Symbol "Liebst du mich?": Herz (Bernstein – Rot bleibt Rom vorbehalten) mit kleinem Fragezeichen."""
    import blase
    c = blase.BERN; r = 0.36 * s
    for sx in (-1, 1): x, y = P(-0.22 + sx * 0.33, -0.25); d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    d.polygon([P(-0.86, -0.08), P(0.42, -0.08), P(-0.22, 0.78)], fill=c)
    w = max(2, int(s * 0.15)); x0, y0 = P(0.80, -0.46); rr = 0.25 * s; d.arc((x0 - rr, y0 - rr, x0 + rr, y0 + rr), 180, 90, fill=blase.TINTE, width=w)
    linie([(0.80, -0.20), (0.80, 0.08)], w=w); x1, y1 = P(0.80, 0.44); q = w * 0.62; d.ellipse((x1 - q, y1 - q, x1 + q, y1 + q), fill=blase.TINTE)

def _schaf(d, P, linie, s):
    """Blasen-Symbol "Weide meine Schafe": ein Schaf (helle Wolle, dunkler Kopf, vier Beine)."""
    import blase
    w = max(2, int(s * 0.13))
    for x in (-0.50, -0.22, 0.20, 0.46): linie([(x, 0.25), (x, 0.82)], w=w)
    for (x, y, r) in ((-0.48, -0.10, 0.36), (-0.12, -0.26, 0.40), (0.26, -0.20, 0.38), (0.44, 0.06, 0.34), (-0.14, 0.12, 0.40), (-0.56, 0.14, 0.30)):
        cx, cy = P(x, y); d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=(250, 248, 242), outline=blase.TINTE, width=max(1, w // 2))
    for (x, y, r) in ((-0.14, -0.04, 0.42), (0.22, -0.04, 0.38), (-0.44, 0.02, 0.32)): cx, cy = P(x, y); d.ellipse((cx - r * s, cy - r * s, cx + r * s, cy + r * s), fill=(250, 248, 242))
    cx, cy = P(0.86, -0.30); d.ellipse((cx - 0.26 * s, cy - 0.21 * s, cx + 0.26 * s, cy + 0.21 * s), fill=blase.TINTE)

def _ufer(andere=True, brot=((-0.62, -0.50), (-0.44, -0.62), (-0.70, -0.70)), stein=None):
    """Kulisse: Ufer am See im Morgenlicht (lokal: x nach Osten, y nach Norden = aufs Wasser), Feuer im Ursprung. andere=False: ohne die drei
    Knienden bei den Netzen (8. Runde: die Szene stellt die sechs anderen selbst, sie bewegen sich); brot = Orte der Brote; stein = (x, y, hoehe)
    eines flachen Sitzsteins. Gibt das Geo zurueck."""
    g = Geo(); r = np.random.default_rng(5); sand = np.array([0.74, 0.66, 0.52])
    g.quads([[(-80, -60, 0), (80, -60, 0), (80, 7.0, 0), (-80, 7.0, 0)]], tuple(sand))
    for i in range(9):                                                                                   # Uferstreifen: nasser Sand, dann Wasser in Stufen dunkler
        y0 = 7.0 + i * 0.5; c = sand * (0.86 - 0.03 * i) if i < 2 else np.array([0.36, 0.52, 0.60]) * (1.0 - 0.035 * (i - 2))
        g.quads([[(-80, y0, 0.004 * i), (80, y0, 0.004 * i), (80, y0 + 0.5, 0.004 * i), (-80, y0 + 0.5, 0.004 * i)]], tuple(c))
    g.quads([[(-900, 11.5, 0.03), (900, 11.5, 0.03), (900, 1500, 0.03), (-900, 1500, 0.03)]], (0.30, 0.44, 0.54))
    for x0, w, h, c in ((-900, 700, 55, 0.62), (-300, 800, 85, 0.58), (380, 620, 60, 0.64)):             # Hoehen am anderen Ufer (Dunst)
        g.tris([[(x0, 1500, 0), (x0 + w, 1500, 0), (x0 + w * 0.45, 1500, h)]], (0.50 * c, 0.56 * c, 0.72 * c))
    for i in range(46):                                                                                  # Kiesel am Wasser
        x, y = r.uniform(-9, 9), r.uniform(5.2, 7.4); s = r.uniform(0.05, 0.13); c = r.uniform(0.42, 0.62)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (c, c * 0.96, c * 0.9), 0.0, 8, 5), innen.tr(x, y, s * 0.25) @ innen.sc(s * 1.3, s, s * 0.6))
    for i in range(11):                                                                                  # Feuerstelle: Steinkreis, Glut, zwei Fische, daneben Brot
        a = i * 6.283 / 11; c = 0.40 + 0.1 * r.random(); innen.add(g, Geo().sphere((0, 0, 0), 1.0, (c, c * 0.95, c * 0.9), 0.0, 8, 6), innen.tr(0.42 * math.cos(a), 0.42 * math.sin(a), 0.06) @ innen.sc(0.10, 0.09, 0.075))
    for i in range(16):
        a, d = r.uniform(0, 6.283), r.uniform(0, 0.28); gl = r.uniform(1.2, 3.2); innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.9, 0.30, 0.10), gl, 6, 4), innen.tr(d * math.cos(a), d * math.sin(a), 0.05) @ innen.sc(0.07, 0.06, 0.045))
    for dy in (-0.09, 0.10): innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.56, 0.58, 0.60), 0.0, 10, 6), innen.tr(0.02, dy, 0.115) @ innen.sc(0.17, 0.048, 0.022))
    for i, (x, y) in enumerate(brot): innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.80, 0.64, 0.40), 0.0, 12, 6), innen.tr(x, y, 0.035) @ innen.sc(0.12, 0.12, 0.035))
    B = innen.place(6.6, 6.9, 0.0, 0.55); holz = (0.40, 0.29, 0.19)                                      # Boot, halb auf den Strand gezogen
    for k in range(-6, 7):
        u = k / 6.0; w = 0.95 * (1 - u * u) ** 0.6 + 0.05; innen.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * (0.9 + 0.1 * (k % 2)) for c in holz), 0.0, 10, 6), B @ innen.tr(u * 3.3, 0, 0.38) @ innen.sc(0.36, w, 0.42))
    q = lambda x, y, z: tuple((B @ np.array([x, y, z, 1.0]))[:3])
    innen.limb(g, q(0.3, 0, 0.5), q(0.3, 0, 3.6), 0.055, 0.04, holz, 8); innen.limb(g, q(-1.9, 0.12, 0.86), q(2.3, 0.12, 0.92), 0.06, 0.06, (0.70, 0.66, 0.56), 8)   # Rah mit eingerolltem Segel liegt gestrichen im Boot (stand quer am Mast = wirkte wie ein Kreuz)
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.58, 0.48), 0.0, 10, 6), innen.tr(3.4, 5.3, 0.12) @ innen.sc(0.7, 0.5, 0.16))   # Netz auf dem Sand
    if stein is not None:
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.50, 0.47, 0.43), 0.0, 14, 8), innen.tr(stein[0], stein[1], stein[2] * 0.5) @ innen.sc(0.36, 0.33, stein[2] * 0.5))
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.44, 0.42, 0.39), 0.0, 10, 6), innen.tr(stein[0] - 0.30, stein[1] + 0.22, 0.07) @ innen.sc(0.20, 0.16, 0.10))
    for i, (x, y, w_) in enumerate(((3.6, 3.4, 2.5), (4.5, 2.6, 2.75), (2.9, 4.4, 2.3)) if andere else ()):   # drei der anderen, am Boden bei den Netzen (blau getoent)
        f = KG.gewandfigur(1.68, ((0.50, 0.55, 0.66), (0.42, 0.48, 0.60), (0.56, 0.58, 0.64))[i], bart=(0.22, 0.17, 0.13), kniend="fersen"); innen.put(g, f, x, y, 0.0, w_)
    return g

def andere_plaetze():
    """Die sechs anderen am Ufer: (Sitzplaetze bei den Netzen, Plaetze im Halbkreis hinter Petrus und Jesus) – einander so zugeordnet, dass sich
    die Wege nicht kreuzen und unterwegs niemand einem anderen zu nahe kommt (Zuordnung ZUORD)."""
    sitz = [(4.6, 2.9), (3.7, 3.6), (2.7, 4.1), (5.2, 4.3), (4.3, 4.6), (1.9, 4.6)]; M = (0.95, -0.15)
    ziel = [(M[0] + 2.6 * math.cos(math.radians(a)), M[1] + 2.6 * math.sin(math.radians(a))) for a in (25, 45, 65, 85, 105, 125)]
    return sitz, [ziel[i] for i in ZUORD]
ZUORD = (0, 1, 2, 3, 4, 5)   # welcher Platz im Halbkreis zu welchem Sitzplatz gehoert (durchprobiert: groesster Mindestabstand unterwegs)

class Szene:
    name = "k23"; DUR = A1 - A0; out = "k23_schluss.mp4"

    def __init__(self):
        # Rueckmeldung 6: zwei Feldterrassen-Mauern des Umlands liefen 43 m und 110 m vor dem Hain QUER ueber den Weg (in der Lupe aus seiner Sicht) – nur in dieser Szene weglassen
        kis = stadt.kisten; ter = stadt.terrassen
        def kis2(g_, cx, cy, hx, hy, ang, z0, z1, col, *a_, **k_):
            cx = np.asarray(cx, float); cy_ = np.asarray(cy, float); m = np.ones(len(cx), bool)
            for (wx, wy, wr) in ((331.0, 125.0, 34.0), (270.0, 30.0, 16.0), (270.0, 55.0, 16.0), (270.0, 80.0, 16.0), (275.0, 102.0, 16.0), (281.0, 120.0, 14.0)): m &= np.hypot(cx - wx, cy_ - wy) > wr
            f = lambda v: (np.asarray(v)[m] if np.ndim(v) >= 1 and len(v) == len(cx) else v)
            return kis(g_, cx[m], f(cy), f(hx), f(hy), f(ang), f(z0), f(z1), f(col), *a_, **k_)
        def ter2(*a_, **k_):
            stadt.kisten = kis2
            try: return ter(*a_, **k_)
            finally: stadt.kisten = kis
        stadt.terrassen = ter2
        try: self.W = Wt = KG.Welt()
        finally: stadt.terrassen = ter
        self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        kh = stadt.KAIPHAS; self.kh = (kh[0], kh[1], float(G.h(*kh)) + 0.3)
        r = np.random.default_rng(3); self.p_mk = KG.Punkte(Wt, 40)
        # Fackelzug: stadt.WEG_GETHSEMANE ab dem Stadttor (wie k10)
        Lw = np.array(stadt.WEG_GETHSEMANE[1:] + [JW], float); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lw, axis=0), axis=1))]); uf = np.arange(0.0, u[-1], 3.0)
        xf = np.interp(uf, u, Lw[:, 0]); yf = np.interp(uf, u, Lw[:, 1]); zb = np.maximum(np.asarray(stadt.weg_h(G, xf, yf), float), G.h(xf, yf)); self.fw = (uf, xf, yf, zb + 2.4, zb)
        self.l_fw = R.lines(np.stack([xf, yf, zb + 2.4], 1)); self.ftj = r.normal(0, 0.7, 40)
        self.jb = float(G.h(*JW)); self.jw = (JW[0], JW[1], self.jb + 2.2)
        # der offene Weg nach Osten: vom Hain auf die Strasse ueber den Oelberg (WEGE_LANG[0]) und weiter bis zum Rand des Gelaendes
        P0 = np.array(stadt.WEGE_LANG[0], float); P0 = P0[P0[:, 0] > 560.0]; Lo = np.concatenate([[JW, (470.0, 150.0)], P0]); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lo, axis=0), axis=1))])
        uo = np.arange(0.0, u[-1], 12.0); xo = np.interp(uo, u, Lo[:, 0]); yo = np.interp(uo, u, Lo[:, 1]); zo = np.maximum(np.asarray(stadt.weg_h(G, xo, yo), float), G.h(xo, yo)) + 3.0
        self.ost = np.stack([xo, yo, zo], 1); self.l_ost = R.lines(self.ost); i = int(np.searchsorted(uo, 330.0)); self.wueste = tuple(self.ost[min(i, len(uo) - 1)])
        self.zt = float(G.h(300, -80)) + 20.0
        # Kulissen: Garten (Anschluss an k22), Hof bei Nacht, Ufer
        self.garten = K22.Garten(R); self.hof = K22.Hof(R)
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 6.0, 10, 8); self.m_flamme = R.mesh(g)
        self.fl_o = [(r.uniform(-0.16, 0.16), r.uniform(-0.16, 0.16), r.uniform(0, 6.28), r.uniform(0.7, 1.1)) for _ in range(6)]
        self._ufer_bau(); self._heute_bau(); self._tmp = []; self._U = None
        self.m_jhain = R.mesh(KG.jesus_figur()); self.traeger = KG.Geher(Wt, _traeger, n=10)                         # im Hain: er steht; die Fackeltraeger gehen
        self.karte = Wt.karte; self._kb = None; self._lh = 1.0

    # ---------------------------------------------------------------------------------------------------
    def sonne(self, ta):
        return float(np.interp(ta, [T_STADT[0], 1740.5], [SONNE0[0], 244.0])), float(np.interp(ta, [T_STADT[0], 1731.0, 1736.3, 1740.5], [SONNE0[1], 3.5, 0.0, -3.5]))

    def kamera(self, ta, teil_a=True):
        if teil_a:                                                                               # EINE ruhige Fahrt: Totale im Abendlicht -> ueber dem Haus des Hohepriesters
            kh = self.kh
            return KG.fahrt([(1722.0, (-440.0, -330.0, 60.0, 1080.0, 61.0, 33.0, 36.0)), (1729.5, (-500.0, -470.0, 62.0, 720.0, 63.0, 33.5, 36.0)),
                             (1737.0, (kh[0], kh[1], kh[2] + 1.0, 300.0, 66.0, 35.0, 36.0)), (1747.2, (kh[0], kh[1], kh[2] + 1.0, 258.0, 68.9, 35.0, 36.0))], ta)   # 8. Runde: schwebt weiter, bis das Ufer uebernimmt
        zt = self.zt                                                                                   # Oelgarten bei Nacht, dann langsam zurueck: ganz Jerusalem
        return KG.fahrt([(1744.0, (300, -80, zt, 640, 14, 37, 38)), (1756.0, (302, -76, zt, 615, 15, 36, 38)), (1764.4, (304, -72, zt, 590, 16, 35, 38)),
                         (1770.4, (130, -100, 40, 1250, 24, 25, 37)), (1776.3, (0, -100, 40, 2000, 32, 18, 36))], ta)

    # ------------------------------------------------------------------------------------------------ 8. Runde: das Ufer (Joh 21)
    def _ufer_bau(self):
        Wt = self.W; R = self.R; blase.EXTRA.setdefault("herz", _herz); blase.EXTRA.setdefault("schaf", _schaf)
        self.m_ufer = R.mesh(_ufer(andere=False, brot=((-0.60, 0.62), (-0.42, 0.78), (-0.72, 0.84)), stein=(SJ[0], SJ[1], SITZ)))
        self.g_petrus = KG.Geher(Wt, lambda ph: PF(walk=ph, nod=0.16), n=12); self.g_jgeh = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph), n=12)
        self.g_jgeh_kopf = np.asarray(KG.jesus_figur().head, float); self.g_petrus_kopf = np.asarray(PF(nod=0.16).head, float)
        self.jh0 = np.array(KG.jesus_figur().hands, float); self.jdx = float(KG.pose_misch("steh", dict(pose="sitz", sitz=SITZ), 0.0, figur=KG.jesus_figur).dx)
        self.wp = KG.glatt(np.array([(7.0, 1.15), (4.4, 0.55), (2.4, 0.20), SP]), 2); self.lp = float(np.linalg.norm(np.diff(self.wp, axis=0), axis=1).sum())      # Petrus kommt den Strand entlang
        self.pj0 = (SJ[0] + self.jdx, SJ[1]); self.wj = KG.glatt(np.array([self.pj0, (-0.38, -1.22), (0.48, -1.08), J1]), 2); self.lj = float(np.linalg.norm(np.diff(self.wj, axis=0), axis=1).sum())
        self.aj1 = math.atan2(SP[1] - J1[1], SP[0] - J1[0]); self.apj = math.atan2(J1[1] - SP[1], J1[0] - SP[0]) % (2 * math.pi)                                  # Jesus sieht Petrus an / Petrus ihn
        # die sechs anderen (Joh 21,2: sieben Juenger): sitzen bei den Netzen, stehen auf, kommen in einem Halbkreis hinter die beiden
        cols = [(0.50, 0.55, 0.66), (0.42, 0.48, 0.60), (0.56, 0.58, 0.64)]; kw = lambda c: dict(bart=(0.22, 0.17, 0.13), sandalen=(0.30, 0.2, 0.13))
        self.pf_a = [KG.PosenFolge(Wt, "steh", "fersen", n=20, fest=None, figur=KG.gewandfigur, h=1.68, kleid=c, **kw(c)) for c in cols]
        self.g_a = [KG.Geher(Wt, (lambda ph, c=c: KG.gewandfigur(1.68, c, walk=ph, **kw(c))), n=12, steh=self.pf_a[i].figur(0.0)) for i, c in enumerate(cols)]
        self.a_sitz, self.a_ziel = andere_plaetze()

    def andere(self, ta):
        """Die sechs anderen: Liste (art, u_pose | None, x, y, winkel, strecke, steht). u_pose: 1 = sitzt auf den Fersen … 0 = steht."""
        out = []
        for k, (p, q) in enumerate(zip(self.a_sitz, self.a_ziel)):
            p = np.array(p); q = np.array(q); L = float(np.linalg.norm(q - p)); w0 = math.atan2(-p[1], -0.2 - p[0]); wg = math.atan2(q[1] - p[1], q[0] - p[0]); w1 = math.atan2(-0.15 - q[1], 0.95 - q[0])
            t0 = 1764.6 + 0.12 * k; tw = 1766.0 + 0.14 * k; u = 1.0 - ramp(ta, t0, t0 + 1.25); d = L / 1.25 + 0.5; f = _trapez((ta - tw) / d, 0.22)
            if u > 0.0: out.append((k % 3, u, p[0], p[1], w0, 0.0, True)); continue
            if f <= 0.0: out.append((k % 3, 0.0, p[0], p[1], _wmix(w0, wg, ramp(ta, t0 + 1.25, tw)), 0.0, True)); continue      # steht, wendet sich zum Gehen
            xy = p + (q - p) * f; steht = f >= 1.0; out.append((k % 3, None, xy[0], xy[1], _wmix(wg, w1, ramp(ta, tw + d - 0.5, tw + d + 0.4)), L * f, steht))
        return out

    def ufercam(self, ta):
        return KG.fahrt([(1744.0, (0.30, 0.55, 1.02, 9.4, 12.0, 6.5, 27.0)), (1752.0, (0.15, 0.45, 1.02, 7.9, 8.0, 6.2, 27.0)), (1763.5, (0.25, 0.40, 1.02, 7.7, 6.0, 6.2, 27.0)),
                         (1769.6, (0.95, 0.75, 1.02, 10.6, 3.0, 7.2, 27.0)), (1773.0, (1.00, 0.80, 1.02, 11.0, 2.4, 7.4, 27.0))], ta)

    def _neu(self, geo):
        m = self.R.mesh(geo); self._tmp.append(m); return m
    def _frei(self):
        R = self.R
        for m in self._tmp:                                                                            # Netze des vorigen Bilds freigeben (wie k06.darsteller)
            vbo = R._vbo.pop(id(m[0]), None); sv = R._svao.pop(id(m[0]), None); m[0].release()
            if vbo is not None: vbo.release()
            if sv is not None: sv.release()
        self._tmp = []

    def jesus_ufer(self, ta):
        """Jesus am Feuer: (Netz, M, Kopfpunkt). Sitzt (Blick zum Feuer, dann hinauf zu Petrus; bei jeder Frage hebt sich die offene Rechte) – steht auf
        1761,7–1762,9 – geht um das Feuer zu Petrus (bis 1765,0) – Hand auf dessen Schulter, die Linke weist auf die anderen."""
        I = innen
        if ta < 1762.7:
            g_ = max(pulse(ta, tq - 0.25, tq + 0.85, 0.25, 0.5) for tq in T_FRAGE); u = 1.0 - ramp(ta, 1761.5, 1762.7); auf = ramp(ta, 1749.7, 1750.8)
            sitz = dict(pose="sitz", sitz=SITZ, arms=((-0.05, 1.25), (-0.05 + 0.70 * g_, 1.25 - 0.45 * g_)), nod=0.14 - 0.34 * auf - 0.03 * g_, lean=0.10 + 0.07 * g_)
            g = KG.pose_misch("steh", sitz, u, figur=KG.jesus_figur); M = I.place(SJ[0], SJ[1], 0.0, 0.0)
        elif ta < 1765.3:
            sj = self.lj * _trapez((ta - 1762.65) / 2.65, 0.22); q, w = KG.auf_weg(self.wj, sj); w = _wmix(0.0, w, ramp(sj, 0.0, 0.55)); w = _wmix(w, self.aj1, ramp(sj, self.lj - 0.5, self.lj))
            k = int((sj / 1.4) % 1.0 * 12) % 12; M = I.place(q[0], q[1], 0.0, w); m = self.g_jgeh.m[k]; hd = self.g_jgeh_kopf
            return m, M, tuple((M @ np.array([hd[0], hd[1], hd[2] + 0.17, 1.0]))[:3])
        else:
            sx, sy = SP[0] + 0.20 * math.sin(self.apj), SP[1] - 0.20 * math.cos(self.apj)             # Petrus' rechte Schulter (er steht Jesus zugewandt) …
            sx2, sy2 = SP[0] - 0.20 * math.sin(self.apj), SP[1] + 0.20 * math.cos(self.apj)
            if math.hypot(sx2 - J1[0], sy2 - J1[1]) < math.hypot(sx - J1[0], sy - J1[1]): sx, sy = sx2, sy2   # … die naehere von beiden
            c_, s_ = math.cos(self.aj1), math.sin(self.aj1); dx, dy = sx - J1[0], sy - J1[1]; ziel_r = np.array([dx * c_ + dy * s_ - 0.03, -dx * s_ + dy * c_, 1.47])
            hr = ramp(ta, 1765.4, 1766.1) * (1.0 - ramp(ta, 1767.0, 1767.9)); hl = ramp(ta, 1766.0, 1766.9) * (1.0 - ramp(ta, 1769.5, 1770.5))
            L = self.jh0[0] + (np.array([0.44, 0.44, 1.16]) - self.jh0[0]) * hl; Rr = self.jh0[1] + (ziel_r - self.jh0[1]) * hr
            g = KG.jesus_figur(reach=(tuple(L), tuple(Rr)), nod=-0.02, turn=0.42 * ramp(ta, 1766.3, 1767.2) * (1.0 - ramp(ta, 1769.5, 1770.5))); M = I.place(J1[0], J1[1], 0.0, self.aj1)
        hd = np.asarray(g.head, float); return self._neu(g), M, tuple((M @ np.array([hd[0], hd[1], hd[2] + 0.17, 1.0]))[:3])

    def petrus_ufer(self, ta):
        """Petrus: kommt den Strand entlang (bis 1749,4), bleibt mit gesenktem Kopf vor Jesus stehen; hebt den Kopf bei seinen drei Ja; wendet sich
        Jesus zu, als der neben ihn tritt, dann den anderen. -> (Netz, M, Kopfpunkt)"""
        I = innen; T0, T1 = 1744.2, 1749.4
        if ta < T1:
            s_ = self.lp * _trapez((ta - T0) / (T1 - T0), 0.16); q, w = KG.auf_weg(self.wp, s_); w = _wmix(w, math.pi, ramp(s_, self.lp - 0.6, self.lp)); M = I.place(q[0], q[1], 0.0, w)
            hd = self.g_petrus_kopf; return self.g_petrus.m[int((s_ / 1.4) % 1.0 * 12) % 12], M, tuple((M @ np.array([hd[0], hd[1], hd[2] + 0.17, 1.0]))[:3])
        nod = 0.16 + 0.26 * ramp(ta, T1, T1 + 0.9) - 0.40 * ramp(ta, 1759.3, 1761.3)
        ang = math.pi + (self.apj - math.pi) * ramp(ta, 1764.5, 1765.6) + (math.radians(118.0) - self.apj) * ramp(ta, 1767.4, 1769.2)
        turn = -0.30 * ramp(ta, 1768.2, 1769.4) * (1.0 - ramp(ta, 1770.4, 1771.4))                       # sein Blick geht einmal ueber die Reihe
        g = PF(nod=nod, turn=turn); M = I.place(SP[0], SP[1], 0.0, ang); hd = np.asarray(g.head, float)
        return self._neu(g), M, tuple((M @ np.array([hd[0], hd[1], hd[2] + 0.17, 1.0]))[:3])

    def ufer(self, ta, voll=False):
        """Das zweite Feuer am See (eigene Kulisse; Morgensonne tief aus Osten als Punktlicht mit Schatten). -> Bildfeld (ganzes Bild). voll: mit
        Beschriftung und Randabdunklung (Vollbild); sonst roh – die Lupe nimmt das mittlere Quadrat."""
        R = self.R; I = innen; env, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None; lc = self.ufercam(ta)
        mj, Mj, kj = self.jesus_ufer(ta); mp, Mp, kp = self.petrus_ufer(ta); fig = [(mj, Mj), (mp, Mp)]
        for (art, u, x, y, w, st, steht) in self.andere(ta):
            M = I.place(x, y, 0.0, w)
            if u is not None: fig.append((self.pf_a[art].netz(u), M))
            else: fig.append((self.g_a[art].ms if steht else self.g_a[art].m[int((st / 1.4) % 1.0 * 12) % 12], M))
        son = (38.0, -22.0, 11.0); R.lights = [(son, 400.0, (1.15, 0.82, 0.55)), I.oellicht((0, 0, 0.35), ta, 0.55, 3.2, nr=0)]
        R.shadow(son, [self.m_ufer] + fig, dir=(-38.0, 22.0, -10.0), fov=50.0, soft=0.03, far=90.0)
        R.env = dict(sunDir=(0.86, -0.42, 0.28), sunCol=(0.30, 0.24, 0.18), skyCol=(0.50, 0.54, 0.66), gndCol=(0.30, 0.26, 0.22), stars=0.0, fogCol=(0.93, 0.76, 0.62), zenith=(0.42, 0.56, 0.78))
        R.begin(lc, fog=0.0004, innen=True); R.draw(self.m_ufer)
        for m, M in fig: R.draw(m, M=M)
        for (dx, dy, ph, gr) in self.fl_o:
            h = gr * (0.11 + 0.045 * math.sin(ta * 8.3 + ph) + 0.025 * math.sin(ta * 15.1 + 2 * ph)); R.draw(self.m_flamme, M=I.tr(dx, dy, 0.10 + h) @ I.sc(0.045 * gr, 0.045 * gr, h))
        o = None
        if voll:
            o = Overlay(lc); BL = KG.BLAU_T; qj = lc.px(kj); qp = lc.px(kp)
            KG.tafel(o, "THE SEA OF GALILEE", "John 21  ·  a charcoal fire, fish and bread", pulse(ta, 1747.1, 1751.8, 0.5, 0.5), farbe=BL)
            KG.schild(o, kj, "JESUS", pulse(ta, 1747.2, 1750.2, 0.4, 0.4), dx=-100, dy=-110, size=24, fill=BL, dot=False)
            KG.schild(o, kp, "PETER", pulse(ta, 1749.6, 1752.2, 0.4, 0.4), dx=100, dy=-90, size=24, fill=BL, dot=False)
            weg = 1.0 - ramp(ta, 1763.3, 1763.95)                                                    # "He's forgiven" 1763,6: die Zaehlung ist vom Tisch
            if qj is not None:
                for k, tq in enumerate(T_FRAGE): blase.zeichne_px(o, (qj[0] - 60 * k, qj[1] - 12 - 52 * k), "herz", ramp(ta, tq - 0.05, tq + 0.22) * weg, "l", 0.9)
                blase.zeichne_px(o, (qj[0], qj[1] - 12), "schaf", pulse(ta, 1766.3, 1770.8, 0.3, 0.5), "l", 1.0)
            if qp is not None:
                for k in range(3):
                    p_ = (qp[0] + 60 * k, qp[1] - 12 - 52 * k); ja = ramp(ta, T_JA[k] - 0.05, T_JA[k] + 0.25)
                    blase.zeichne_px(o, p_, "nein", ramp(ta, T_NEIN[k] - 0.05, T_NEIN[k] + 0.22) * (1.0 - ja), "r", 0.9); blase.zeichne_px(o, p_, "haken", ja * weg, "r", 0.9)
            KG.tafel(o, "“DO YOU LOVE ME?”  3×", "John 21:15–17", pulse(ta, 1754.3, 1763.9, 0.4, 0.5), farbe=BL)
            KG.tafel(o, "“FEED MY SHEEP”", "John 21:15–17", pulse(ta, 1766.3, 1771.4, 0.4, 0.4), farbe=BL)
        a = R.end(o.im if (o is not None and o.used) else None, bloom=0.35, thr=1.0, vig=0.30 * ramp(ta, *T_UFER)); R.env, R.lights = env, li; R.shadow(None)
        if hm is not None: R.himmel = hm
        return a

    # ------------------------------------------------------------------------------------------------ 8. Runde: zurueck im Garten von heute
    def _heute_bau(self):
        """Was der Garten (K22.Garten, unveraendert) fuer diese Einstellung zusaetzlich bekommt: weitere Trittplatten nach Osten, eine Hecke mit OFFENEM
        Gartentor, dahinter ein heller Weg. Liegt ausserhalb dessen, was die fruehere Garten-Einstellung (k22-Ende/k23-Anfang, Blick nach Westen) zeigt."""
        I = innen; R = self.R; g = Geo(); hecke = np.array([0.17, 0.32, 0.17]); holz = (0.52, 0.38, 0.26); XT, YT = 13.0, -1.8
        P = [(5.9, -1.85), (7.1, -2.0), (8.3, -2.0), (9.5, -1.9), (10.7, -1.82), (11.9, -1.8), (13.05, -1.8)]
        for (x, y) in P: I.rbox(g, (x - 0.38, y - 0.30, 0.0), (x + 0.38, y + 0.30, 0.035), (0.66, 0.64, 0.60), 0.02)
        for i, y in enumerate(list(np.arange(-16.6, -2.7, 2.0)) + [-1.0, 1.0, 3.0, 5.0, 7.0, 9.0, 11.0]):
            I.rbox(g, (XT - 0.45 - 0.1 * (i % 2), y, -0.1), (XT + 0.75, y + (2.02 if y < 10.5 else 1.4), 1.72 + 0.07 * ((i * 5) % 3)), tuple(hecke * (0.90 + 0.05 * ((i * 3) % 4))), 0.25)
        for y in (YT - 0.87, YT + 0.87): I.rbox(g, (XT - 0.08, y - 0.07, 0.0), (XT + 0.08, y + 0.07, 1.55), tuple(c * 0.8 for c in holz), 0.012)                    # Torpfosten
        tor = Geo()                                                                                                                                          # Lattentor (1,6 m), Angel am Suedpfosten – steht weit offen, nach aussen
        for k in range(8): I.rbox(tor, (0.06 + k * 0.205, -0.018, 0.14), (0.06 + k * 0.205 + 0.10, 0.018, 1.22 + 0.06 * math.sin(math.pi * k / 7)), holz, 0.008)
        for z in (0.34, 1.02): I.rbox(tor, (0.02, 0.018, z - 0.045), (1.62, 0.050, z + 0.045), tuple(c * 0.85 for c in holz), 0.008)
        I.put(g, tor, XT + 0.10, YT - 0.80, 0.0, math.radians(-14.0))
        g.quads([[(XT + 0.5, YT - 0.62, 0.05), (48.0, YT - 0.62, 0.05), (48.0, YT + 0.62, 0.05), (XT + 0.5, YT + 0.62, 0.05)]], (0.76, 0.72, 0.63))            # der Weg hinter dem Tor
        self.m_tor = R.mesh(g)
        L = np.array([(0.62, -0.10), (1.3, -0.4), (2.4, -0.9), (3.5, -1.1), (4.7, -1.6)] + P + [(18.0, -1.8), (30.0, -1.8), (46.0, -1.8)]); L = KG.weg(KG.glatt(L, 2), 0.25)[0]
        self.l_heute = R.lines(np.stack([L[:, 0], L[:, 1], np.full(len(L), 0.09)], 1))

    def heute(self, ta):
        """Der Garten von heute, jetzt von HINTER dem Leser: die Trittplatten fuehren zu einem offenen Tor ("the way back is open" 1776,8). Er hebt den
        Kopf 1774,3–1776,3 ("to you, too"). Frei gestaltet wie der Garten selbst. -> Bildfeld"""
        R = self.R; G = self.garten; env0, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None
        cam = KG.fahrt([(1771.5, (0.3, -0.1, 1.05, 8.2, 36.0, 9.0, 30.0)), (1776.8, (1.7, -0.6, 1.0, 8.8, 76.0, 11.0, 30.0)), (1785.2, (2.6, -0.8, 1.0, 9.0, 84.0, 12.0, 30.0))], ta)
        ml = self._neu(KG.lesende_figur(modern=True, sitz=0.455, nod=0.47 - 0.43 * ramp(ta, 1774.3, 1776.3), coat=(0.30, 0.40, 0.56), legs=(0.26, 0.29, 0.36), hair=(0.26, 0.19, 0.13)))
        son = (63.0, -50.0, 38.0); netze = [G.m, ml, self.m_tor]
        R.lights = [(son, 500.0, (1.22, 0.98, 0.72))]; R.shadow(son, netze, dir=tuple(-c for c in son), fov=42.0, soft=0.03, far=140.0); R.env = G.env
        R.begin(cam, fog=0.0012, innen=True)
        for n in netze: R.draw(n)
        aw = ramp(ta, 1776.7, 1777.1)
        if aw > 0: R.line(self.l_heute, (0.80, 0.86, 1.0), 3.0, 0.85 * aw, emis=1.6, to=0.02 + 0.98 * ramp(ta, 1776.7, 1779.3), dash=0.42, depth="vorn", vor=0.02)   # der Weg – dieselbe Linie wie gleich der Weg nach Osten im Oelgarten
        a = R.end(None, bloom=0.4, thr=1.0, vig=0.0); R.env, R.lights = env0, li; R.shadow(None)
        if hm is not None: R.himmel = hm
        return a

    def fackeln(self, ta):
        """Die Fackelkette: (n, 6) = x, y, Boden, Richtung, Bogenlaenge, Flackern. STETIG: rund 6 m/s (zeitgerafft), Kopf 1744 bei 70 % des Wegs."""
        uf, xf, yf, zf, zb = self.fw; kopf = uf[-1] * (0.70 + 0.20 * (ta - 1744.0) / 22.0); Q = []
        for i in range(40):
            s = kopf - 6.0 * (i // 2) + self.ftj[i]
            if s < 2.0 or s > uf[-1] - 7.0: continue
            x = np.interp(s, uf, xf); y = np.interp(s, uf, yf); j = int(np.clip(np.searchsorted(uf, s), 1, len(uf) - 1)); dx, dy = xf[j] - xf[j - 1], yf[j] - yf[j - 1]; dn = max(math.hypot(dx, dy), 1e-9)
            lat = 0.8 if i % 2 else -0.8; fl = 1.0 + 0.16 * math.sin(ta * 8.0 + i * 1.9) + 0.08 * math.sin(ta * 17.0 + i)
            Q.append((x - dy / dn * lat, y + dx / dn * lat, float(np.interp(s, uf, zb)), math.atan2(dy, dx), s, fl * min(1.0, s / 14.0)))
        return np.array(Q), min(kopf, uf[-1] - 7.0)

    def sichtbild(self, ta, t, Q, kopf, kw):
        """Lupe AUS SEINER SICHT: ueber seine Schulter aus dem Hain auf die naeher kommende Fackelkette (dieselben Orte wie im Hauptbild)."""
        R = self.R; w_ = math.radians(233.0); d = np.array([math.sin(w_), math.cos(w_)]); q = np.array([-d[1], d[0]])   # Blick fest nach Westsuedwest: der Weg im Kidrontal, dahinter die Ostmauer des Tempels
        auge = np.array([JW[0] - 5.5 * d[0] + 1.1 * q[0], JW[1] - 5.5 * d[1] + 1.1 * q[1], self.jb + 2.5]); ziel = np.array([JW[0] + 30.0 * d[0] + 1.5 * q[0], JW[1] + 30.0 * d[1] + 1.5 * q[1], self.jb + 1.3])
        v = ziel - auge; lc = drei.Cam(tuple(ziel), float(np.linalg.norm(v)), math.degrees(math.atan2(v[0], v[1])), math.degrees(math.atan2(-v[2], math.hypot(v[0], v[1]))), 35.0)
        def extra(hell):
            hell(1.5); R.draw(self.m_jhain, M=innen.place(JW[0], JW[1], self.jb, math.atan2(d[1], d[0])))
            hell(2.6)
            for (x, y, z, ang, s, fl) in Q: self.traeger.draw(x, y, z, ang, strecke=s)
            hell(1.0)
            if len(Q):
                c, s_ = np.cos(Q[:, 3]), np.sin(Q[:, 3]); P = np.stack([Q[:, 0] + 0.33 * c + 0.26 * s_, Q[:, 1] + 0.33 * s_ - 0.26 * c, Q[:, 2] + 2.06], 1); self.p_mk.draw(P, 0.85 * Q[:, 5], WARM, emis=2.8)
        self._lh = 1.9                                                                                # die Lupe ist heller als das Hauptbild (Mondlicht)
        try: return self.W.lupenbild(lc, t + T_K22, extra=extra, **kw)
        finally: self._lh = 1.0

    def frame(self, t):
        ta = A0 + t; self._frei(); b = ramp(ta, *T_STADT)
        if b <= 0: return self.garten.bild(ta)                                                         # Anfang: der Garten von heute (wie das Ende von k22)
        if ta < T_UFER[1]:                                                                              # Jerusalem am Abend, Feuer im Hof, Landkarte – dann blendet das Ufer auf
            A = self.garten.bild(ta) if b < 1 else None; B = self.stadtbild(ta, True)
            if A is not None: return _mix(A, B, b)
            return _mix(B, self._U, ramp(ta, *T_UFER)) if ta > T_UFER[0] else B
        if ta < T_HEUTE[1]:                                                                             # das zweite Feuer am See (Vollbild)
            U = self.ufer(ta, True); return _mix(U, self.heute(ta), ramp(ta, *T_HEUTE)) if ta > T_HEUTE[0] else U
        if ta < T_HAIN[1]:                                                                              # der Garten von heute: der offene Weg
            Hh = self.heute(ta); return _mix(Hh, self.stadtbild(ta - DT, False), ramp(ta, *T_HAIN)) if ta > T_HAIN[0] else Hh
        return self.stadtbild(ta - DT, False)                                                           # der Oelgarten: der bisherige Schluss, um DT spaeter

    def stadtbild(self, ta, teil_a):
        """Das Stadtmodell. teil_a=True: Abend/Nacht ueber der Oberstadt bis zur Landkarte (ta = Zeit der Tonspur). teil_a=False: der Oelgarten bis zur
        Abblende – ta ist hier die ALTE Zeit (neue Zeit - DT, ab 1748), alle Zeiten darin sind die der frueheren Fassung."""
        R = self.R; S = self.S; Wt = self.W; t = ta - A0
        cam = self.kamera(ta, teil_a); kh = self.kh
        ka = ramp(ta, T_KARTE[0], T_KARTE[0] + 0.8) if teil_a else 0.0; LH = LU = LS = None
        aH = ramp(ta, 1736.4, 1737.4) if teil_a else 0.0; aU = ramp(ta, 1744.7, 1745.6) if teil_a else 0.0     # "Think of Peter" 1736,2 · "by the lake" 1745,0
        aS = ramp(ta, 1756.6, 1757.6) * (1 - ramp(ta, 1765.2, 1766.2))
        if aH > 0: LH = self.hof.bild(ta, ramp(ta, 1736.4, 1747.0))
        if aU > 0:                                                                                      # die Lupe zeigt dasselbe Bild, das gleich das ganze Bild fuellt
            self._U = U = self.ufer(ta, ta >= T_UFER[0]); h_, w_ = U.shape[:2]; x0 = (w_ - h_) // 2; LU = Image.fromarray(U[:, x0:x0 + h_].copy())
        son = self.sonne(ta)
        wn = ease(ramp(ta, 1728.0, 1741.5)); ws = ease(ramp(ta, 1733.0, 1740.3)); um = ta >= 1738.6; orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):
            orig(R_, 0.0, sonne); a_ = dict(R_.env); hm = dict(R_.himmel)
            if wn > 0:
                orig(R_, NMAX); b_ = dict(R_.env)
                b_["sunCol"] = tuple(c * f for c, f in zip(b_["sunCol"], (0.74, 0.86, 1.10))); b_["skyCol"] = tuple(c * f for c, f in zip(b_["skyCol"], (0.80, 0.92, 1.15)))
                b_["fogCol"] = (0.070, 0.090, 0.150); b_["zenith"] = (0.014, 0.022, 0.055)
                R_.env = {k_: (tuple(x_ + (y_ - x_) * (ws if k_ in ("fogCol", "zenith") else wn) for x_, y_ in zip(a_[k_], b_[k_])) if isinstance(a_[k_], tuple) else a_[k_]) for k_ in a_}
                R_.env["sunCol"] = tuple(c * 0.66 * ease(ramp(ta, 1738.6, 1743.5)) for c in b_["sunCol"]) if um else tuple(c * (1 - ease(ramp(ta, 1728.0, 1738.6))) for c in a_["sunCol"])
                bo = 1.0 + 0.5 * pulse(ta, 1734.0, 1742.5, 4.0, 2.5) + 0.7 * ease(ramp(ta, 1764.4, 1771.0))      # beim Wechsel Sonne -> Mond traegt das Himmelslicht; die Schlusstotale ist heller
                R_.env["skyCol"] = tuple(c * bo for c in R_.env["skyCol"]); R_.env["gndCol"] = tuple(c * bo for c in R_.env["gndCol"])
                if um: R_.env["sunCol"] = tuple(c * (1.0 + 0.7 * ease(ramp(ta, 1764.4, 1771.0))) for c in R_.env["sunCol"])
                R_.env["sunDir"] = b_["sunDir"] if um else a_["sunDir"]; R_.env["stars"] = max(a_["stars"], ws)
                hm["nacht"] = max(hm["nacht"], 0.85 * ws); R_.himmel = hm
                if self._lh != 1.0:
                    for k_ in ("sunCol", "skyCol", "gndCol"): R_.env[k_] = tuple(c * self._lh for c in R_.env[k_])
        kw = dict(leer=1.0, volk=False, wege=0.0, kaiphas=False, sonne=son, himmel_=True, fog=0.00016 - 0.00008 * ramp(ta, 1728.0, 1740.0))   # Abend: Hof und Wege sind leer
        Q = None
        if not teil_a: Q, kopf = self.fackeln(ta)
        KG.licht_misch = misch
        try:
            if aS > 0: LS = self.sichtbild(ta, t, Q, kopf, kw)
            hell = Wt.bild(cam, t + T_K22, **kw)
        finally: KG.licht_misch = orig
        nacht = R.himmel["nacht"]; eye = np.asarray(cam.eye, float)
        if nacht > 0.05: R.ctx.depth_func = "<="; hell(1.0); R.draw(S.m_licht, emis=1.5 * nacht); R.ctx.depth_func = "<"
        hell(1.0)
        # "Think of Peter at the fire in the courtyard" 1736,4: im Hauptbild nur der Feuerschein im Hof – die Menschen zeigt die Lupe
        af = ramp(ta, 1734.0, 1736.4) * (1 - ramp(ta, 1743.0, 1744.0))
        if af > 0 and teil_a:
            d = float(np.linalg.norm(eye - np.array(kh))); gr = float(np.clip(d / 150.0, 1.0, 5.0))
            Wt.marke((kh[0], kh[1], kh[2] + 0.5 * gr), (0.9 + 0.12 * math.sin(ta * 9.0) + 0.06 * math.sin(ta * 21.0)) * gr * af, WARM, emis=1.7)
        # der Oelgarten: die Fackeln kommen stetig naeher, der Eine bleibt; der Weg nach Osten ist offen
        if not teil_a:
            uf = self.fw[0]; dq = np.linalg.norm(np.stack([Q[:, 0], Q[:, 1], Q[:, 2] + 2.4], 1) - eye[None], axis=1); weit = ease(ramp(ta, 1764.4, 1772.0)); gr = np.clip(dq / 190.0, 0.5, 30.0) * (1.0 + 1.3 * weit)
            R.line(self.l_fw, WARM, 2.2, 0.30, emis=1.2, to=min(1.0, kopf / uf[-1]), depth="vorn", vor=0.02)
            self.p_mk.draw(np.stack([Q[:, 0], Q[:, 1], Q[:, 2] + 2.4], 1), gr * Q[:, 5] * 0.9, WARM, emis=1.5)
            dj = float(np.linalg.norm(eye - np.array(self.jw))); gj = float(np.clip(dj / 150.0, 0.5, 40.0)) * (1.0 + 0.9 * weit); bl = 1.0 + 0.10 * math.sin(ta * 2.1) + 0.5 * pulse(ta, 1763.0, 1766.5, 0.5, 1.5)
            Wt.marke(self.jw, gj * bl, KG.BLAU, emis=1.25)
            ao = pulse(ta, 1752.6, 1766.5, 0.3, 1.2)
            if ao > 0: R.line(self.l_ost, (0.80, 0.86, 1.0), 3.0, 0.85 * ao, emis=1.6, to=ease(ramp(ta, 1752.6, 1755.0)), dash=26.0, depth="vorn", vor=0.02)
        Wt.schluss(cam, t + T_K22, 0.42 * (1 - 0.7 * nacht) * (1 - ramp(ta, 1734.5, 1737.5)))

        o = Overlay(cam); BL = KG.BLAU_T
        if ka > 0:                                                                                      # Landkarte: Jerusalem und der See – zwei Feuer
            if self._kb is None: self._kb = self.karte.bild(35.62, 32.30, 2.75)
            im, px = self._kb; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
            J = px(35.23, 31.78); Sx = px(35.545, 32.868)
            o.dot(J, 6.5 + 1.2 * math.sin(ta * 3.0 + 1.0), (255, 168, 70), ka); o.text((J[0] + 18, J[1] - 12), "JERUSALEM", "Inter-Bold.otf", 22, TEXT, ka, "l", 2.5)
            c = px(35.59, 32.80); o.text((c[0] + 46, c[1] + 4), "SEA OF GALILEE", "Inter-Medium.otf", 19, TEXT_DIM, ka * ramp(ta, 1745.0, 1745.5), "l", 2.5)
            KG.strich(o, [J, px(35.45, 32.1), px(35.56, 32.55), Sx], ease(ramp(ta, 1743.3, 1745.0)), BL, 2.6, ka * 0.9, luecke=7)
            o.dot(Sx, 6.5 + 1.2 * math.sin(ta * 3.0), (255, 168, 70), ka * ramp(ta, 1744.9, 1745.4))
        if LH is not None:                                                                              # links: das Feuer im Hof
            an = cam.px((kh[0], kh[1], kh[2] + 1.0)); an = (960.0, 540.0) if an is None else an[:2]
            if ka > 0: J = px(35.23, 31.78); an = (an[0] + (J[0] - an[0]) * ka, an[1] + (J[1] - an[1]) * ka)
            KG.lupe(o, LH, (470, 440), 250, an, col=BL, ein=aH)
            self.schrift(o, 470, "DENIED  3×", "Mark 14:66–72", TEXT, aH * ramp(ta, 1739.3, 1739.8))                             # "Three times, he said" 1739,3
        if LU is not None:                                                                              # rechts: das zweite Feuer am See – gleiche Bildsprache
            KG.lupe(o, LU, (1450, 440), 250, Sx, col=BL, ein=aU)
        if not teil_a:
            KG.schild(o, (self.jw[0], self.jw[1], self.jw[2] + 10), "THE OLIVE GROVE", pulse(ta, 1749.6, 1753.2, 0.5, 0.5), dx=-150, dy=-130, size=28, fill=BL, dot=False)
            KG.schild(o, self.wueste, "THE DESERT", pulse(ta, 1753.4, 1758.6, 0.4, 0.7), dx=-70, dy=100, size=28, sub="the road east")
            if LS is not None:
                an = cam.px(self.jw); KG.lupe(o, LS, (1480, 360), 300, None if an is None else an[:2], col=BL, ein=aS)
            KG.quelle(o, "JOHN 18:1–4  ·  MARK 14:42", pulse(ta, 1757.0, 1766.0, 0.5, 0.6))
        fade = 1.0 - ease(ramp(ta, T_AB, 1776.15))
        B = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=fade)                    # am Ende die einzige Abblende des Videos
        return B

    def schrift(self, o, mx, titel, stelle, col, a, nur_platte=False):  # nur_platte: unbenutzt
        """Tafel unter einer Lupe: eine grosse Zeile, darunter klein die Stelle. -> (x links, x rechts) des Textes"""
        w = drei.font("Inter-Bold.otf", 34).getlength(titel) / drei.QS + 1.5 * (len(titel) - 1); x0, x1 = mx - w / 2, mx + w / 2
        if a > 0:
            o.plate((x0 - 30, 716, x1 + 30, 822), 0.88 * a); o.text((mx, 784), stelle, "Inter-Medium.otf", 20, TEXT_DIM, a, "m", 1.0, shadow=False)
            if not nur_platte: o.text((x0, 734), titel, "Inter-Bold.otf", 34, col, a, "l", 1.5, shadow=False)
        return x0, x1

if __name__ == "__main__": run(Szene())
