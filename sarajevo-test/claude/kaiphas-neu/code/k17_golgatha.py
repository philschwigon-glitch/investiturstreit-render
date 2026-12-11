"""k17 – Golgatha (21:15,6–22:25,2). Drehbuch Nr. 43–45: neun Uhr, sie nageln ihn ans Kreuz; die Tafel in drei Sprachen, zwei andere, Spott der
Vorbeigehenden, die Frauen aus Galilaea sehen von fern zu (Maria aus Magdala; Karte), Mittag: Finsternis, drei Uhr: der Ruf, der Tod.
5. RUNDE (Wunsch des Nutzers): die Kreuzigung wird GEZEIGT, stilisiert und zurueckhaltend – ein Soldat nagelt (Lupe, mittlere Distanz), das Kreuz
wird aufgerichtet, eine ruhige Lupe auf die drei. Striemen nur als dunkelrote Streifen, kein Blut, keine Nahaufnahme von Wunden.
DIE AUFSTELLUNG (aufstellung(ta, hell, …)) ist EINE Funktion der Tonzeit und wird von k16 (Schluss), k17 und k18 gleich aufgerufen: Kreuze,
Soldaten, Zuschauer, Vorbeigehende stehen deshalb an den Szenengrenzen am selben Ort. k19 sollte dieselbe Funktion nehmen (die alten Felder
m_pf, m_kr, sold, fr, mutter, g_s0 … gibt es weiter, sie zeigen den Stand am Schluss).
QUELLEN / ANNAHMEN:
 - Ort = stadt.GOLGATHA (Felssporn im alten Steinbruch vor der Zweiten Mauer, Lage nach der Grabeskirche). Die Szene setzt an die Suedflanke
   des Sporns eine Felsbank und grob gehauene Stufen (Steinbruch), damit Menschen hinaufkommen und oben Platz ist – frei angenommen, gehoert
   eigentlich nach stadt.golgatha().
 - Wer dabei war: ein Centurio fuehrt das Kommando (Mk 15,39.44 f.); je Verurteiltem vier Soldaten (Joh 19,23: "vier Teile, jedem Soldaten
   einen" – ein Quaternio, vgl. Apg 12,4) -> zwoelf Soldaten und der Centurio; ANNAHME, dass auch die beiden anderen je vier Bewacher hatten.
   Zwei andere werden mit ihm hinausgefuehrt und gekreuzigt (Lk 23,32 f.; Mk 15,27: "lestai"). Eine grosse Menge folgt, darunter klagende
   Frauen (Lk 23,27); das Volk steht und sieht zu (Lk 23,35); Vorbeigehende spotten (Mk 15,29–31); die Frauen aus Galilaea von fern (Mk 15,40);
   beim Kreuz seine Mutter, deren Schwester, Maria des Klopas, Maria aus Magdala und der Juenger (nur Joh 19,25 f.).
 - Ablauf des Kreuzigens: ANNAHME. Die Pfaehle liegen bereit, der getragene Querbalken wird am Boden aufgesetzt, er wird liegend angenagelt
   (Naegel: Joh 20,25; Fund von Giv'at ha-Mivtar), dann wird das Kreuz aufgerichtet. Ebenso gut moeglich: stehender Pfahl, der Balken wird
   hinaufgezogen. Kreuzform (T mit Kopfstueck fuer die Tafel), Lendentuch (roemisch wohl nackt; hier aus Zurueckhaltung), Dornenkranz am Kreuz
   (Mk 15,17 nennt ihn bei der Verspottung, danach nicht mehr): Annahmen. Die Soldaten losen um die Kleider (Mk 15,24; Joh 19,23 f.) und
   halten Wache (Mt 27,36).
 - Die Aufschrift: Wortlaut nach Mk 15,26, drei Sprachen nach Joh 19,20; die Zeilen sind REKONSTRUKTION (Tafel sagt es). Die hebraeische Zeile
   braucht DejaVu Sans; fehlt sie, steht dort nur die Sprachangabe.
 - Stunden nach Markus (15,25.33.34): dritte, sechste, neunte Stunde = etwa 9, 12, 15 Uhr; der Sonnenlauf im Bild ist gerafft.
 - "Finsternis ueber dem Land": nur als Bericht der Evangelien (Licht geht weich zurueck). Wie die Leute reagieren (stehen bleiben, aufblicken,
   zusammenruecken, zur Stadt eilen) ist frei gestaltet; Lk 23,48 (die Menge kehrt um und schlaegt sich an die Brust) steht dahinter.
 - Standort der Frauen "von fern": rund 110 m nordwestlich, frei; Zahl (fuenf) frei. Simon von Kyrene bleibt als Zuschauer: frei.
python3 code/k17_golgatha.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
import k_gemein as KG, innen
from PIL import Image, ImageDraw, ImageFont

A0, A1 = 1275.6, 1345.2     # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "Nine o'clock" 1275,9 … "Then he dies" 1343,2–1344,6
GX, GY = stadt.GOLGATHA
FELS_A = 0.35               # Drehung des Felssporns (wie stadt.golgatha)
ROT_K = (0.78, 0.17, 0.13)
HOLZ = (0.33, 0.23, 0.14)
# (Zeit, Azimut, Hoehe) der Sonne: 9 Uhr – Mittag – 15 Uhr (gerafft)
SONNE = [(1275.6, 112.0, 38.0), (1327.0, 172.0, 60.0), (1328.6, 180.0, 61.0), (1331.4, 186.0, 61.0), (1334.2, 243.0, 41.0), (1345.2, 246.0, 39.0)]
HEBR = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
KX = (-2.15, 0.0, 2.15)     # die drei Kreuze nebeneinander auf der Kuppe (x' = Laengsachse des Sporns), Blick nach +y' (Nordnordwest: Garten, Grab)
T_LIEGT = (1263.4, 1273.6, 1264.6)                                   # ab wann der Verurteilte auf dem liegenden Kreuz liegt (die beiden anderen im Zeitraffer von k16)
T_HOCH = ((1264.2, 1266.2), (1279.5, 1282.3), (1265.6, 1267.6))      # Aufrichten (Kippen um den Fuss des Pfahls)
T_NAGEL = 1273.9            # ab hier wird genagelt (bis T_HOCH[1][0])
T_DUNKEL = 1330.4           # "darkness falls over the land" (Wort 1329,5–1330,8): ab hier reagieren die Leute
T_HELL = 1362.0             # k18: die Finsternis weicht
ST_Y0, ST_T, ST_H = -4.6, 0.6, 0.4                                   # Stufen an der Suedflanke: Beginn (y'), Auftritt, Steigung


def K_16_17(G): return (GX, GY, float(G.h(GX, GY)) + 3.0, 72.0, 322.0, 30.0, 36.0)      # Schlusskamera von k16: von Suedosten auf Stufen und Felsbank
def K_17_18(G): return (GX + 40.0, GY, float(G.h(GX, GY)) + 8.0, 190.0, 96.0, 12.0, 36.0)       # Schluss: von Westen ueber Golgatha und die Stadt zum Tempel


def haengender(i):
    """Der Verurteilte i (1 = Jesus) in Kreuzhaltung, Blick nach +x, Fuesse auf z = 0: Lendentuch; bei Jesus angedeutete Striemen und Dornenkranz."""
    haut = ((0.72, 0.55, 0.43), None, (0.66, 0.49, 0.37))[i]; haar = ((0.14, 0.11, 0.09), (0.19, 0.13, 0.09), (0.30, 0.22, 0.15))[i]
    return KG.geisselfigur(h=(1.70, 1.74, 1.72)[i], striemen=0.8 if i == 1 else 0.0, kranz=i == 1, skin=haut, haar=haar, bart=haar, nod=(0.22, 0.34, 0.18)[i], turn=(-0.35, 0.22, 0.4)[i],
                           reach=((-0.10, 0.80, 1.50), (-0.10, -0.80, 1.50)), tuch=((0.70, 0.66, 0.58), (0.86, 0.82, 0.74), (0.62, 0.56, 0.48))[i])

def _kreuz(i):
    """(Pfahl, Querbalken + Gestalt [+ Tafel]) im Rahmen des einen Kreuzes: Fuss im Ursprung, Blick nach +y'."""
    gp = Geo(); gb = Geo(); mitte = i == 1; ho = 3.0 if mitte else 2.5
    gp.box((-0.085, -0.085, -0.3), (0.085, 0.085, ho), HOLZ); gb.box((-0.95, 0.06, 1.94), (0.95, 0.20, 2.08), tuple(c * 0.92 for c in HOLZ))
    if mitte: gb.box((-0.27, 0.085, 2.60), (0.27, 0.115, 2.84), (0.80, 0.74, 0.60))                                  # die Tafel ueber dem Kopf (hell, ohne Schrift)
    gb.box((-0.11, 0.085, 0.40), (0.11, 0.30, 0.50), HOLZ)                                                           # Fussstuetze
    innen.put(gb, haengender(i), 0.0, 0.30, 0.50, math.pi / 2); return gp, gb

def centurio(nod=-0.3, walk=None):
    """Centurio: rote Tunika, Kettenhemd, Helm mit QUEREM Busch (Rangzeichen), roter Mantel ueber der linken Schulter, Rebstock (vitis) in der
    Rechten. Kein Schild, keine Lanze. nod < 0 = er blickt hinauf."""
    rot = (0.72, 0.12, 0.09)
    g = innen.figur(h=1.78, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), nod=nod, walk=walk, tempo=KG.GANG,
                    reach=(None, None) if walk is not None else ((0.10, 0.26, 1.02), (0.20, -0.27, 1.00)))
    T = g.T @ innen.tr(0, 0, -0.90)
    rk = Geo(); rk.revolve([(0.20, 1.04), (0.235, 0.72), (0.25, 0.58), (0.22, 0.56)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, T @ innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.02), (0.232, 1.12), (0.238, 1.40), (0.20, 1.50)], 18, (0.56, 0.56, 0.58)); innen.add(g, pz, T @ innen.sc(0.70, 1.02, 1))
    Hd, hr = g.Hd, g.hr; E = lambda col: Geo().sphere((0, 0, 0), 1.0, col, 0.0, 18, 10)
    innen.add(g, E((0.66, 0.62, 0.50)), Hd @ innen.tr(-hr * 0.08, 0, hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))                     # Helm
    innen.add(g, E((0.78, 0.13, 0.09)), Hd @ innen.tr(-hr * 0.08, 0, hr * 1.28) @ innen.sc(hr * 0.16, hr * 1.30, hr * 0.52))                     # Busch quer
    mt = Geo(); mt.revolve(innen._chaikin([(0.10, 1.50), (0.26, 1.44), (0.275, 1.10), (0.27, 0.62), (0.25, 0.56)], 2), 20, (0.60, 0.10, 0.08)); innen.add(g, mt, T @ innen.tr(-0.05, 0.04, 0) @ innen.sc(0.62, 0.98, 1))   # Mantel im Ruecken
    if walk is None: innen.limb(g, (0.20, -0.27, 0.62), (0.26, -0.27, 1.34), 0.014, 0.017, (0.36, 0.26, 0.16), 8)                                # Rebstock (vitis)
    return g

def simon(walk=None, balken=False, **kw):
    """Simon von Kyrene (frei gestaltet): ockerfarbenes Gewand, Kopftuch, Arbeitsguertel. balken: der Balken auf der rechten Schulter."""
    a = dict(kopf=(0.86, 0.80, 0.66), kopfart="tuch", bart=(0.16, 0.12, 0.10), guertel=(0.36, 0.26, 0.16), sandalen=(0.30, 0.2, 0.13), saum=(0.50, 0.36, 0.16)); a.update(kw)
    if balken: a["reach"] = ((0.30, -0.10, 1.50), (0.34, -0.22, 1.47)); a.setdefault("lean", 0.10)
    g = KG.gewandfigur(1.76, (0.74, 0.58, 0.30), walk=walk, skin=(0.62, 0.45, 0.33), **a)
    if balken: innen.limb(g, (-0.78, -0.215, 1.49), (1.02, -0.215, 1.60), 0.085, 0.085, HOLZ, 4)
    return g

def _arbeiter(art, k=0):
    """Soldat ohne Schild und Lanze bei der Arbeit: 'hammer' (kniet, Hammer in der Rechten, k = 0 Schlag / 1 halb / 2 ausgeholt), 'halt' (kniet,
    drueckt mit beiden Haenden nieder), 'hoch' (steht, stemmt mit beiden Armen), 'los' (kniet, wirft das Los), 'steh'."""
    S = lambda **kw: KG.soldat_figur(speer=False, schild=False, **kw)
    if art == "hammer":
        hz = float(np.interp(k, [0, 1, 2], [0.50, 0.78, 1.08])); g = S(kneel=True, lean=0.30 - 0.06 * k, nod=0.35, reach=((0.52, 0.10, 0.40), (0.42 - 0.10 * k, -0.20, hz)))
        h = np.asarray(g.hands[1], float); a = 0.55 * k; d = np.array([math.cos(a), 0.0, -math.sin(a)]); u = np.array([math.sin(a), 0.0, math.cos(a)])
        innen.limb(g, tuple(h - u * 0.05), tuple(h + u * 0.24), 0.016, 0.016, (0.40, 0.29, 0.18), 8); p = h + u * 0.24; innen.limb(g, tuple(p - d * 0.07), tuple(p + d * 0.07), 0.034, 0.034, (0.30, 0.30, 0.33), 8); return g
    if art == "halt": return S(kneel=True, lean=0.42, nod=0.35, reach=((0.50, 0.14, 0.42), (0.50, -0.14, 0.42)))
    if art == "hoch": return S(lean=0.16, nod=-0.25, reach=((0.46, 0.22, 1.62), (0.46, -0.22, 1.62)))
    if art == "los": return S(kneel=True, lean=0.22, nod=0.30, reach=((0.50 if k else 0.30, 0.16, 0.50), (0.30 if k else 0.52, -0.16, 0.34 if k else 0.50)))
    return S(reach=((0.10, 0.27, 0.96), (0.10, -0.27, 0.96)))

GEHER = [lambda ph, i=i, h=h: KG.pilger_figur(i, h=h, walk=ph) for i, h in enumerate((1.70, 1.66, 1.74, 1.68, 1.72, 1.64))] + \
        [lambda ph, i=i: KG.pilger_figur(i, h=1.66, frau=True, walk=ph) for i in (2, 4, 0, 5)] + [lambda ph: KG.pilger_figur(1, kind=True, walk=ph)]
_ARME = ((0.08, 0.15), (0.08, 0.15))                                 # haengende Arme (Vorgabe von innen.figur)
_POSEN = dict(ruhe=dict(nod=0.0), auf=dict(nod=-0.42), schirm=dict(nod=-0.34, arms=((0.1, 0.2), (1.75, 2.25))), zeigt=dict(nod=-0.12, arms=((0.05, 0.1), (1.25, 0.25))),
              haende=dict(nod=0.12, arms=((0.75, 1.9), (0.75, 1.9))), klage=dict(nod=0.28, arms=((1.9, 2.5), (0.3, 0.6))))
def _pose_mix(a, b, u):
    """Zwischenhaltung zweier Posen (nod, turn, arms) – 6. Runde: Haltungswechsel stufenlos statt als Sprung."""
    A, B = a.get("arms", _ARME), b.get("arms", _ARME); k = dict(a); k.update(nod=a.get("nod", 0.0) + (b.get("nod", 0.0) - a.get("nod", 0.0)) * u, turn=a.get("turn", 0.0) + (b.get("turn", 0.0) - a.get("turn", 0.0)) * u)
    k["arms"] = tuple((x[0] + (y[0] - x[0]) * u, x[1] + (y[1] - x[1]) * u) for x, y in zip(A, B)); return k
def _steher(i, art, art2=None, u=0.0):
    """Stehende Figur des Typs i (wie GEHER): 'ruhe', 'auf' (blickt zum Himmel), 'schirm' (Hand ueber den Augen), 'zeigt', 'haende' (vor der Brust), 'klage' (Hand am Kopf).
    art2, u: Zwischenhaltung auf dem Weg von art nach art2 (u 0..1)."""
    kw = dict(_POSEN[art]) if (art2 is None or u <= 0) else _pose_mix(_POSEN[art], _POSEN[art2], u)
    if i < 6: return KG.pilger_figur(i, h=(1.70, 1.66, 1.74, 1.68, 1.72, 1.64)[i], **kw)
    if i < 10: return KG.pilger_figur((2, 4, 0, 5)[i - 6], h=1.66, frau=True, **kw)
    return KG.pilger_figur(1, kind=True, **kw)
ARTEN = ("ruhe", "auf", "schirm", "zeigt", "haende", "klage")


class Szene:
    name = "k17"; DUR = A1 - A0; out = "k17_golgatha.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; self.G = G = S.G
        zf = float(G.h(GX, GY)); self.zt = zt = max(761.0 - stadt.Z0, zf + 4.8); self.zf = zf                     # Kuppe des Sporns (wie stadt.golgatha)
        self.T = T = stadt.Rahmen((GX, GY), FELS_A); self.M_kr = innen.place(GX, GY, zt, FELS_A); self.zb = zt - 0.02
        self._fels(); self._kreuze(); self._soldaten(); self._zuschauer(); self._strasse()
        self.kopf = (GX, GY, zt + 3.6)                                                                             # stilles blaues Licht ueber dem mittleren Kreuz
        self.p_bl = KG.Punkte(Wt, 12); self.tit = self._titulus(); self._karte = None

    # -------------------------------------------------------------------------------------------- Felsbank und Stufen (Annahme)
    def _fels(self):
        G = self.G; T = self.T; zt = self.zt; g = Geo(); fels = np.array([0.72, 0.67, 0.57]); r = np.random.default_rng(171)
        n = 1
        while n < 30 and zt - ST_H * n > float(G.h(*T.P(0.0, ST_Y0 - ST_T * (n - 0.5)))) + 0.12: n += 1
        self.st_n = n; self.st_fuss = ST_Y0 - ST_T * n
        self.fels_k = K_ = []                                                                                        # dieselben Kisten im Rahmen der Kreuze: k19 zeichnet m_pf und bekommt so Bank und Stufen mit
        def kiste(x0, y0, z0, x1, y1, z1, c): T.kiste(g, x0, y0, z0, x1, y1, z1, c); K_.append(((x0, y0, z0 - zt), (x1, y1, z1 - zt), tuple(float(v) for v in c)))
        kiste(-3.5, ST_Y0, self.zf - 3, 3.5, -1.5, self.zb, fels * 1.01)                                         # Felsbank vor der Kuppe (Suedseite)
        for k in range(1, n + 1):
            b = 1.7 + 0.25 * math.sin(k * 1.7); dx = 0.2 * math.sin(k * 2.3); kiste(-b + dx, ST_Y0 - ST_T * k - 0.02 * (k % 3), self.zf - 3, b + dx, ST_Y0 - ST_T * (k - 1), self.zb - ST_H * k, fels * float(r.uniform(0.93, 1.03)))
        self.m_fels = self.R.mesh(g)

    def stufe_z(self, yl):
        """Hoehe auf Felsbank und Stufen bei y' (fuer |x'| < 1,5)."""
        if yl >= ST_Y0: return self.zb
        return self.zb - ST_H * min(self.st_n, int(math.floor((ST_Y0 - yl) / ST_T)) + 1)

    def boden(self, xl, yl):
        """Standhoehe im Rahmen des Sporns: Felsbank/Stufen oder das Gelaende."""
        if abs(xl) <= 3.5 and -1.5 >= yl >= ST_Y0: return self.zb
        if abs(xl) <= 2.6 and abs(yl) <= 1.5: return self.zt
        if abs(xl) <= 1.6 and ST_Y0 > yl >= self.st_fuss: return self.stufe_z(yl)
        return float(self.G.h(*self.T.P(xl, yl)))

    # -------------------------------------------------------------------------------------------- die drei Kreuze
    def _kreuze(self):
        R = self.R; self.m_p = []; self.m_b = []; ga = Geo(); gb_ = Geo()
        for i in range(3):
            gp, gb = _kreuz(i); self.m_p.append(R.mesh(gp)); self.m_b.append(R.mesh(gb)); innen.add(ga, gp, innen.tr(KX[i], 0, 0)); innen.add(gb_, gb, innen.tr(KX[i], 0, 0))
        for q0, q1, c in self.fels_k: ga.box(q0, q1, c)
        self.m_pf = R.mesh(ga); self.m_kr = R.mesh(gb_)                                                              # alle drei stehend (Stand am Schluss; fuer k19)
        k = Geo(); k.sphere((0, 0, 0.07), 1.0, (0.46, 0.41, 0.34), 0.0, 12, 6); g2 = Geo(); innen.add(g2, k, innen.sc(0.30, 0.22, 0.08)); self.m_kleid = R.mesh(g2)

    def kreuz_M(self, i, ta):
        a = (math.pi / 2) * (1.0 - ease(ramp(ta, *T_HOCH[i]))); return self.M_kr @ innen.tr(KX[i], 0.0, 0.09 * math.sin(a)) @ innen.rx(a)

    # -------------------------------------------------------------------------------------------- zwoelf Soldaten und der Centurio
    def _soldaten(self):
        R = self.R; T = self.T
        E = {0: (-8.5, -13.0), 2: (8.5, -12.5), 3: (-15.0, -6.0), 8: (15.0, -5.0), 9: (16.5, 6.0), 10: (-16.5, 7.0), 11: (9.5, 10.6), 12: (-9.5, 12.2), 1: (-1.5, 11.6),
             4: (1.15, -3.3), 5: (-1.2, -3.4), 6: (0.0, -4.15), 7: (-2.95, -3.9)}
        self.s_end = np.array([E[k] for k in range(13)]); P = []
        for k in range(13):
            xl, yl = self.s_end[k]; P.append((*T.P(xl, yl), self.boden(xl, yl)))
        self.sold = np.array(P, float)                                                                               # Stand am Schluss (Nr. 1 = Centurio)
        self.s_arb = {4: ((1.55, -2.0), math.pi), 5: ((-1.55, -2.0), 0.0), 6: ((-0.8, -0.95), 0.0)}                    # beim Nageln (Ort, Blick im Rahmen)
        self.s_hub = {4: (1.0, -1.25), 5: (-1.0, -1.25), 6: (-0.8, -0.95)}                                           # beim Aufrichten
        M = R.mesh; self.m_wache = M(KG.soldat_figur(fern=True)); self.m_steh = M(_arbeiter("steh")); self.m_hammer = [M(_arbeiter("hammer", k)) for k in np.linspace(0, 2, 17)]      # 6. Runde: 17 statt 3 Stufen
        self.m_halt = M(_arbeiter("halt")); self.m_hoch = M(_arbeiter("hoch")); self.m_los = [M(_arbeiter("los", k)) for k in range(2)]; self.m_cent = M(centurio(-0.34)); self.m_wache_nah = M(KG.soldat_figur())
        self.p_s = KG.Punkte(self.W, 13, figur=True)

    def soldat(self, k, ta):
        """(x, y, z, Richtung, Netz) des Soldaten k zur Tonzeit ta."""
        T = self.T; xl, yl = self.s_end[k]; aus = math.atan2(yl, xl) + FELS_A; zu = aus + math.pi
        if k == 1: return (*self.sold[1], zu, self.m_cent)
        if k == 7: return (*self.sold[7], FELS_A - math.pi / 2, self.m_wache)
        if k not in self.s_arb: return (*self.sold[k], aus if k in (0, 2, 3, 8) else zu if k in (11, 12) else aus, self.m_wache)
        (ax, ay), aw = self.s_arb[k]; hx, hy = self.s_hub[k]; t0, t1 = T_HOCH[1]
        if ta < T_NAGEL: return (*T.P(ax, ay), self.zb, aw + FELS_A, self.m_steh)
        if ta < t0 - 0.1:
            if k == 4: u = ((ta - T_NAGEL) / 0.9) % 1.0; m = self.m_hammer[int(round(8 * float(np.interp(u, [0.0, 0.42, 0.58, 0.68, 0.78, 1.0], [1.0, 2.0, 2.0, 0.0, 0.0, 1.0]))))]
            else: m = self.m_halt
            return (*T.P(ax, ay), self.zb, aw + FELS_A, m)
        if ta < t1 + 0.5:
            e = ease(ramp(ta, t0 - 0.1, t0 + 0.5)); return (*T.P(ax + (hx - ax) * e, ay + (hy - ay) * e), self.zb, math.pi / 2 + FELS_A, self.m_hoch if ta > t0 + 0.3 else self.m_steh)
        e = ease(ramp(ta, t1 + 0.5, t1 + 3.2)); x = hx + (xl - hx) * e; y = hy + (yl - hy) * e; w = math.atan2(-3.55 - y, 0.0 - x) + FELS_A      # zum Kleiderhaufen
        return (*T.P(x, y), self.zb, w, self.m_steh if e < 1 else self.m_los[int(ta / 1.7 + k) % 2 if k == 4 else 0])

    # -------------------------------------------------------------------------------------------- Zuschauer, Spoetter, die Frauen, Simon
    def _zuschauer(self):
        R = self.R; T = self.T; G = self.G; r = np.random.default_rng(1723); self.m_art = {}
        def netz(i, art):
            if (i, art) not in self.m_art: self.m_art[(i, art)] = R.mesh(_steher(i, art))
            return self.m_art[(i, art)]
        NW = 10                                                                                                      # Zwischenstufen eines Haltungswechsels (0,8 s = 24 Bilder)
        def netz2(i, art, art2, u):
            k = int(round(float(np.clip(u, 0, 1)) * NW))
            if k <= 0 or art == art2: return netz(i, art)
            if k >= NW: return netz(i, art2)
            if (i, art, art2, k) not in self.m_art: self.m_art[(i, art, art2, k)] = R.mesh(_steher(i, art, art2, k / NW))
            return self.m_art[(i, art, art2, k)]
        self.netz2 = netz2; self.NW = NW
        self.netz = netz; self.zu = []                                                                               # Zuschauer: (x, y, z, Blick, Typ, Art, Gruppe-Mitte)
        for (cx, cy, n) in ((13.0, 22.0, 4), (23.0, 13.0, 4), (-13.5, -19.0, 3), (28.0, 27.0, 3)):
            for j in range(n):
                a = 2 * math.pi * j / n + r.uniform(-0.3, 0.3); xl = cx + 1.0 * math.cos(a) * r.uniform(0.7, 1.2); yl = cy + 0.8 * math.sin(a) * r.uniform(0.7, 1.2); x, y = T.P(xl, yl)
                self.zu.append([x, y, float(G.h(x, y)), math.atan2(GY - y, GX - x) + r.uniform(-0.2, 0.2), int(r.integers(0, 10)), ("ruhe", "ruhe", "haende", "klage", "zeigt")[int(r.integers(0, 5))], T.P(cx, cy)])
        mx, my = T.P(3.8, 14.6); self.mutter = (mx, my, float(G.h(mx, my)))                                         # Joh 19,25 f.: seine Mutter, eine der Frauen, der Juenger
        for (dx, dy, typ, art) in ((0.0, 0.0, 9, "haende"), (-0.85, 0.35, 7, "klage"), (0.8, 0.5, 2, "ruhe")):
            x, y = T.P(3.8 + dx, 14.6 + dy); self.zu.append([x, y, float(G.h(x, y)), math.atan2(GY - y, GX - x), typ, art, (mx, my)])
        self.n_zu = len(self.zu); sx, sy = T.P(-7.0, -16.5); self.simon_ort = (sx, sy, float(G.h(sx, sy)), math.atan2(GY - sy, GX - sx)); self.m_simon = R.mesh(simon(None, arms=((0.05, 0.3), (0.05, 0.3)), nod=-0.1))
        self.g_simon = KG.Geher(self.W, simon, n=8, steh=simon(None, arms=((0.05, 0.3), (0.05, 0.3))))
        # die Frauen "von fern": rund 110 m nordwestlich; in der Lupe von vorn
        self.fr0 = f0 = np.array([GX - 66.0, GY + 86.0]); df = np.array([GX - f0[0], GY - f0[1]]); df /= np.linalg.norm(df); nf = np.array([-df[1], df[0]]); self.fr_blick = math.atan2(df[1], df[0])
        self.fr = np.array([(*(f0 + df * a + nf * b), 0.0) for a, b in ((1.1, 0.0), (0.2, 0.95), (0.1, -1.0), (-0.8, 0.2), (-0.6, 1.9))]); self.fr[:, 2] = G.h(self.fr[:, 0], self.fr[:, 1])
        self.fr_c = np.array([(0.70, 0.42, 0.34), (0.62, 0.56, 0.50), (0.50, 0.50, 0.60), (0.74, 0.66, 0.52), (0.56, 0.46, 0.40)])
        self.m_fr = [R.mesh(KG.gewandfigur(1.60, (0.70, 0.42, 0.34), kopf=(0.84, 0.70, 0.58), kopfart="tuch", bart=None, mantel=(0.56, 0.32, 0.27), arms=((0.75, 1.9), (0.75, 1.9)), nod=-0.08)),   # Maria aus Magdala: Haende vor der Brust
                     R.mesh(KG.pilger_figur(2, h=1.66, frau=True, turn=-0.2, nod=0.05)), R.mesh(KG.pilger_figur(3, h=1.68, frau=True, turn=0.25, nod=0.25, arms=((0.6, 2.2), (0.1, 0.1)))),
                     R.mesh(KG.pilger_figur(0, h=1.70, frau=True, nod=0.10)), R.mesh(KG.pilger_figur(5, h=1.64, frau=True, turn=-0.45, nod=0.15))]
        self.p_f = KG.Punkte(self.W, 8, figur=True); self.fr_m = (f0[0], f0[1], float(G.h(*f0)))

    # -------------------------------------------------------------------------------------------- die Strasse: kleine Gruppen, die sieben, die stehen bleiben
    def _strasse(self):
        Wt = self.W; R = self.R; G = self.G
        P = np.vstack([np.array([stadt.GENNATH], float), stadt.band_mitte(stadt.WEGE[4])[1:]]); u = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); self.sp = P; self.su = u; Lp = float(u[-1])
        self.geher = [KG.Geher(Wt, f, n=8) for f in GEHER]; r = np.random.default_rng(1717); self.gr = []; ng = 30
        self.tt = tt = np.arange(1236.0, 1470.0, 0.1)
        for g in range(ng):
            s0 = Lp * (g + r.uniform(0.15, 0.85)) / ng; nord = r.random() < 0.55; v = r.uniform(1.0, 1.3) * (1 if nord else -1); n = int(r.choice([1, 2, 2, 2, 3, 3, 4, 5])); lat0 = r.uniform(-0.9, 0.9); mit = []
            for j in range(n):
                typ = int(r.integers(0, 10)) if j else int(r.integers(0, 9)); typ = 10 if (j >= 2 and r.random() < 0.25) else typ
                mit.append((-0.95 * (j // 2) + r.uniform(-0.2, 0.2), float(np.clip(lat0 + (0.42 if j % 2 else -0.42) * (n > 1) + r.uniform(-0.12, 0.12), -1.9, 1.9)), typ, ("auf", "schirm", "auf")[int(r.integers(0, 3))]))
            typ = "abc"[int(r.choice([0, 0, 1, 1, 1, 2]))]; tr_ = T_DUNKEL + r.uniform(0.3, 2.2); tw = T_HELL + r.uniform(2.0, 9.0)
            f = 1.0 - np.clip((tt - tr_) / 0.6, 0, 1) + np.clip((tt - tw) / 1.5, 0, 1); vel = v * f
            if typ == "b": vel = np.where((tt > tr_ + 1.6) & (tt < tw + 1.5), -2.2 * np.clip((tt - tr_ - 1.6) / 0.6, 0, 1), vel)                      # zur Stadt (dem Tor zu), eilig
            s = s0 + np.concatenate([[0], np.cumsum(vel[:-1] * 0.1)]); s -= np.interp(A0, tt, s) - s0                                                # s0 gilt bei A0
            ri = np.sign(vel); last = np.sign(v)
            for q in range(len(ri)):
                if ri[q] == 0: ri[q] = last
                else: last = ri[q]
            self.gr.append(dict(s=s, ri=ri, vel=vel, mit=mit, typ=typ, tr=tr_, tw=tw))
        self.m_auf = {}
        # legacy (k19 bis zur Umstellung auf aufstellung()): Klotz-Vorbeigehende wie in Runde 4
        n = 54; self.g_s0 = r.uniform(0, u[-1], n); self.g_v = r.uniform(0.9, 1.4, n) * np.where(r.random(n) < 0.6, 1, -1); self.g_lat = r.normal(0, 1.3, n)
        pal = np.array([[0.90, 0.86, 0.76], [0.76, 0.66, 0.50], [0.60, 0.48, 0.36], [0.84, 0.80, 0.70], [0.46, 0.46, 0.55], [0.66, 0.40, 0.30]]); self.g_c = pal[r.integers(0, 6, n)]; self.p_g = KG.Punkte(Wt, n + 40, figur=True)
        # die stehen bleiben und spotten (Mk 15,29): Gruppe am Strassenrand nordoestlich des Felsens – Ort fuer Hauptbild UND Lupe
        s0 = float(np.interp(GY + 20.0, P[:, 1], u)); self.sp_s0 = s0; q0 = self.weg_xy(s0); d = np.array([GX - q0[0], GY - q0[1]]); d /= np.linalg.norm(d); nrm = np.array([-d[1], d[0]])
        self.sp_ziel = []; self.sp_blick = math.atan2(d[1], d[0]); self.sp_d = d
        for k, (a, b) in enumerate(((4.6, 0.0), (4.2, 1.25), (4.9, -1.2), (3.6, 2.5), (3.9, -2.5), (3.0, 0.7), (2.9, -1.0))):
            x, y = q0 + d * a + nrm * b; self.sp_ziel.append((x, y, float(G.h(x, y))))
        self.sp_ziel = np.array(self.sp_ziel); self.sp_c = pal[[1, 3, 5, 0, 2, 4, 1]]; self.sp_m = (*(q0 + d * 4.0), float(G.h(*(q0 + d * 4.0)))); self.sp_typ = (1, 3, 5, 0, 2, 4, 6)
        self.sp_pose = [dict(arms=((0.05, 0.1), (1.25, 0.25)), turn=0.0, nod=-0.12), dict(turn=-0.25, nod=-0.10), dict(arms=((0.9, 1.5), (0.1, 0.1)), nod=-0.15), dict(turn=0.35, nod=-0.05),   # zeigt · steht · ruft · steht
                        dict(arms=((0.2, 0.3), (1.0, 1.9)), turn=-0.1, nod=-0.2), dict(turn=0.5), dict(turn=-0.5, nod=0.05)]                                                             # Faust · steht · Frau
        self._sp_cache = {}; self.m_sp = [self.sp_netz(k, 0.0) for k in range(7)]

    def sp_netz(self, k, u):
        """Spoetter k: u = 0 seine Spotthaltung, u = 1 blickt zum Himmel auf / Hand ueber den Augen (Finsternis); dazwischen stufenlos."""
        q = int(round(float(np.clip(u, 0, 1)) * self.NW))
        if (k, q) not in self._sp_cache:
            kw = _pose_mix(self.sp_pose[k], _POSEN[("auf", "schirm")[k % 2]], q / self.NW) if q else self.sp_pose[k]
            self._sp_cache[(k, q)] = self.R.mesh(KG.pilger_figur(2, h=1.66, frau=True, **kw) if k == 6 else KG.pilger_figur((1, 3, 5, 0, 2, 4)[k], h=(1.66, 1.68, 1.64, 1.70, 1.74, 1.72)[k], **kw))
        return self._sp_cache[(k, q)]

    def wz(self, x, y): return float(np.atleast_1d(stadt.weg_z(self.G, np.atleast_1d(float(x)), np.atleast_1d(float(y))))[0])

    def weg_xy(self, s):
        return np.array([np.interp(s, self.su, self.sp[:, 0]), np.interp(s, self.su, self.sp[:, 1])])

    def spoetter(self, ta):
        """Die sieben: (x, y, z, Richtung, geht?, Strecke). Sie kommen auf der Strasse (von Sueden und von Norden), treten 1294–1296,4 an den Rand und
        bleiben; bei der Finsternis weichen sie zur Strasse zurueck."""
        out = []; G = self.G
        for k in range(7):
            an = 1295.2 + 0.18 * k; z = self.sp_ziel[k]; ri = 1 if k % 2 == 0 else -1; s_an = self.sp_s0 - ri * (1.5 + 0.5 * k); lat = (0.9 if k % 2 == 0 else -0.9)
            if ta < an - 3.0:                                                                                        # auf der Strasse
                s = s_an - ri * 1.25 * (an - 3.0 - ta); q = self.weg_xy(s); q2 = self.weg_xy(s + ri); w = math.atan2(q2[1] - q[1], q2[0] - q[0]); x, y = q[0] - math.sin(w) * lat * ri, q[1] + math.cos(w) * lat * ri
                out.append((x, y, self.wz(x, y), w, True, s)); continue
            q = self.weg_xy(s_an); q2 = self.weg_xy(s_an + ri); w0 = math.atan2(q2[1] - q[1], q2[0] - q[0]); p0 = np.array([q[0] - math.sin(w0) * lat * ri, q[1] + math.cos(w0) * lat * ri])
            e = ramp(ta, an - 3.0, an); p = p0 + (z[:2] - p0) * e; rueck = ease(ramp(ta, T_DUNKEL + 0.8 + 0.25 * k, T_DUNKEL + 3.4 + 0.25 * k)); p = p - self.sp_d * 2.2 * rueck
            w = math.atan2(z[1] - p0[1], z[0] - p0[0]) if e < 1 else self.sp_blick + 0.12 * math.sin(k * 2.1)
            zz = float(G.h(p[0], p[1])) * e + self.wz(p[0], p[1]) * (1 - e); out.append((p[0], p[1], zz, w, e < 1, 3.0 * 1.25 * e + k))
        return out

    # -------------------------------------------------------------------------------------------- ALLES auf Golgatha zur Tonzeit ta
    def aufstellung(self, ta, hell, dk=1.0, lupe=False, glow=(0.0, 0.0, 0.0), soldaten=True, zuschauer=True, leute=1.0, cent=None, kreuze=True, fern=True, welt=None):
        """Zeichnet Felsbank, Kreuze, Soldaten, Zuschauer, Spoetter, die Frauen und die Gruppen auf der Strasse fuer die Tonzeit ta (eine Funktion der
        Zeit: in k16, k17, k18 dieselbe). hell = Rueckgabe von Welt.bild(); dk = Helligkeit der Figuren. soldaten/zuschauer=False: k16 zeichnet den
        Zug selbst, bis er angekommen ist. leute = Groesse der Leute auf der Strasse (0..1). cent = anderes Netz fuer den Centurio (k18)."""
        R = self.R; G = self.G; P = innen.place; dunkel = ease(ramp(ta, T_DUNKEL, T_DUNKEL + 3.0)) * (1.0 - ease(ramp(ta, T_HELL, T_HELL + 12.0)))
        hell(min(dk, 1.0) if welt is None else welt); R.draw(self.m_fels); hell(dk * 0.95)
        if kreuze:
            for i in range(3):
                M = self.kreuz_M(i, ta); R.draw(self.m_p[i], M=M, glow=glow)
                if ta >= T_LIEGT[i]: R.draw(self.m_b[i], M=M, glow=glow)
        hell(dk)
        if ta >= T_LIEGT[1]: R.draw(self.m_kleid, M=P(*self.T.P(0.0, -3.55), self.zb, 0.4))
        if soldaten:
            for k in range(13):
                x, y, z, w, m = self.soldat(k, ta)
                if m is self.m_wache and dunkel > 0: w += 0.60 * dunkel * math.sin(0.85 * (ta - T_DUNKEL) + 1.9 * k)                 # 6. Runde: die Wachen sehen sich um
                R.draw(cent if (k == 1 and cent is not None) else self.m_wache_nah if (lupe and m is self.m_wache) else m, M=P(x, y, z, w))
        if zuschauer:
            for j, (x, y, z, w, typ, art, mitte) in enumerate(self.zu):
                e = ease(ramp(ta, T_DUNKEL + 0.6 + 0.13 * j, T_DUNKEL + 2.6 + 0.13 * j)) if j < self.n_zu - 3 else 0.0
                if e > 0: x = x + (mitte[0] - x) * 0.4 * e; y = y + (mitte[1] - y) * 0.4 * e                         # sie ruecken zusammen
                ep = ease(ramp(ta, T_DUNKEL + 0.4 + 0.17 * j, T_DUNKEL + 1.2 + 0.17 * j)) * (1.0 - ease(ramp(ta, T_HELL + 5.0 + 0.15 * j, T_HELL + 6.0 + 0.15 * j))) if j < self.n_zu - 3 else 0.0
                R.draw(self.netz2(typ, art, ("auf", "schirm")[j % 2], ep), M=P(x, y, z, w))                                 # 6. Runde: einer nach dem andern, stufenlos
            if ta >= 1273.2: self.simon(ta)
        for k, (x, y, z, w, geht, st) in enumerate(self.spoetter(ta)):
            if geht: self.geher[self.sp_typ[k]].draw(x, y, z, w, st)
            else: R.draw(self.sp_netz(k, ease(ramp(ta, T_DUNKEL + 0.3 + 0.2 * k, T_DUNKEL + 1.1 + 0.2 * k)) * (1.0 - ease(ramp(ta, T_HELL + 5.0 + 0.2 * k, T_HELL + 6.0 + 0.2 * k)))), M=P(x, y, z, w))
        for k in range(5): R.draw(self.m_fr[k], M=P(self.fr[k][0], self.fr[k][1], self.fr[k][2], self.fr_blick + (0.0, 0.12, -0.15, 0.05, 0.3)[k]))
        if leute > 0.01 and fern: self.strasse(ta, leute, dunkel)
        hell(dk)

    def simon(self, ta):
        """Simon von Kyrene: legt den Balken ab (k16), steigt die Stufen hinab und bleibt als Zuschauer suedwestlich am Fuss des Felsens."""
        T = self.T; K = [(1273.2, (-1.1, -3.2)), (1274.2, (-0.9, ST_Y0)), (1279.6, (-0.6, self.st_fuss - 0.6)), (1284.6, (-7.0, -16.5))]; tk = [k[0] for k in K]
        if ta >= tk[-1]: R = self.R; R.draw(self.m_simon, M=innen.place(*self.simon_ort)); return
        f = lambda t_: (float(np.interp(t_, tk, [k[1][0] for k in K])), float(np.interp(t_, tk, [k[1][1] for k in K])))
        xl, yl = f(ta); a = f(ta - 0.1); b = f(ta + 0.1); x, y = T.P(xl, yl); wa = T.P(*a); wb = T.P(*b); st = float(np.interp(ta, tk, [0.0, 1.4, 9.4, 17.5]))
        self.g_simon.draw(x, y, self.boden(xl, yl), math.atan2(wb[1] - wa[1], wb[0] - wa[0]), st)

    def strasse(self, ta, gross=1.0, dunkel=0.0):
        """Die Gruppen auf der Strasse (echte Figuren). Bei der Finsternis: a bleibt stehen und blickt auf, b eilt zur Stadt, c rueckt zusammen."""
        R = self.R; G = self.G; Lp = float(self.su[-1]); tq = float(np.clip(ta, self.tt[0], self.tt[-1])); iq = int(np.clip((tq - self.tt[0]) / 0.1, 0, len(self.tt) - 1))
        for g in self.gr:
            s = float(np.interp(tq, self.tt, g["s"])); ri = float(g["ri"][iq]); steht = abs(float(g["vel"][iq])) < 0.08; eng = 1.0 - 0.45 * ease(ramp(ta, g["tr"], g["tr"] + 2.0)) * (1.0 - ramp(ta, g["tw"], g["tw"] + 2.0)) * (g["typ"] != "b")
            for (da, lat, typ, art) in g["mit"]:
                sm = (s + ri * da * eng) % Lp; gs = gross * float(np.clip(min(sm - 1.0, Lp - sm) / 3.0, 0, 1))
                if gs <= 0.02: continue
                q = self.weg_xy(sm); q2 = self.weg_xy(min(sm + 1.0, Lp)); q1 = self.weg_xy(max(sm - 1.0, 0.0)); w = math.atan2(q2[1] - q1[1], q2[0] - q1[0]); x = q[0] - math.sin(w) * lat * eng; y = q[1] + math.cos(w) * lat * eng
                z = self.wz(x, y); wr = w if ri > 0 else w + math.pi
                if steht and T_DUNKEL < ta < g["tw"] + 2.0:
                    eu = ease(ramp(ta, g["tr"] + 0.6, g["tr"] + 1.5)) * (1.0 - ease(ramp(ta, g["tw"] + 1.0, g["tw"] + 2.0)))               # 6. Runde: stufenlos aufblicken
                    R.draw(self.netz2(typ, "ruhe", art, eu), M=innen.place(x, y, z, wr + 0.5 * eu * math.sin(typ * 1.9 + da * 3.0), gs))
                else: gh = self.geher[typ]; R.draw(gh.ms if steht else gh.m[int(((s + da * 1.3 + typ * 0.37) / gh.schritt) % 1.0 * gh.n) % gh.n], M=innen.place(x, y, z, wr, gs))

    def _titulus(self):
        """Die Tafel in drei Sprachen als Bild (Holztafel, eingeritzte Schrift). Rekonstruktion."""
        QS = drei.QS; w, h = 820 * QS, 330 * QS; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, w - 1, h - 1), 10 * QS, fill=(214, 198, 160, 255), outline=(120, 96, 62, 255), width=3 * QS)
        r = np.random.default_rng(5)
        for _ in range(26): y = int(r.uniform(8, 322) * QS); d.line([(10 * QS, y), (w - 10 * QS, y + int(r.normal(0, 3) * QS))], fill=(196, 178, 138, 255), width=QS)
        tinte = (58, 34, 26, 255); klein = (112, 88, 60, 255)
        try: fh = ImageFont.truetype(HEBR, 54 * QS); heb = "מלך היהודים"[::-1]                                       # von rechts nach links: Zeichenfolge gedreht setzen
        except Exception: fh = None
        fl = drei.font("Inter-Bold.otf", 50); fg = drei.font("Inter-Bold.otf", 44); fk = drei.font("Inter-Medium.otf", 17)
        for i, (lab, txt, f) in enumerate((("HEBREW / ARAMAIC", heb if fh else None, fh), ("LATIN", "REX IVDAEORVM", fl), ("GREEK", "Ο ΒΑΣΙΛΕΥΣ ΤΩΝ ΙΟΥΔΑΙΩΝ", fg))):
            y = (34 + 98 * i) * QS; d.text((30 * QS, y - 12 * QS), lab, font=fk, fill=klein)
            if txt: tw = d.textlength(txt, font=f); d.text(((w - tw) / 2, y + 10 * QS), txt, font=f, fill=tinte)
        return im


    def kamera(self, ta):
        G = self.G; z = self.zf; FIN = self.T.P(9.0, 12.5)
        return KG.fahrt([(1275.6, K_16_17(G)), (1279.4, (GX, GY, z + 4, 64, 317, 28, 36)), (1283.4, (GX, GY, z + 5, 62, 288, 25, 36)), (1288.4, (GX, GY + 2, z + 5, 60, 226, 21, 36)),
                         (1294.6, (GX + 10, GY + 10, z + 4, 84, 208, 23, 36)), (1297.8, (GX + 22, GY + 16, z + 3, 92, 214, 25, 36)), (1301.8, (GX + 22, GY + 16, z + 3, 95, 216, 25, 36)),
                         (1307.4, (GX - 18, GY + 24, z + 2, 150, 152, 25, 36)), (1313.0, (GX - 22, GY + 28, z + 2, 158, 141, 26, 36)), (1323.4, (GX - 16, GY + 20, z + 2, 140, 136, 26, 36)),
                         (1327.2, (GX + 2, GY + 12, z + 2.5, 84, 142, 17, 36)), (1329.8, (*FIN, z + 2.4, 45, 158, 10.0, 36)), (1333.8, (*FIN, z + 2.4, 42, 164, 9.5, 36)),      # 6. Runde: Finsternis aus der Naehe, flach – Leute vorn, Kreuze vor dem Himmel
                         (1338.4, (GX, GY, z + 3, 100, 116, 17, 36)), (1345.2, K_17_18(G))], ta)

    def sonne(self, ta):
        T_ = [k[0] for k in SONNE]; return float(np.interp(ta, T_, [k[1] for k in SONNE])), float(np.interp(ta, T_, [k[2] for k in SONNE]))

    def marken(self, ta, hell, cam, dk, dunkel, ak=1.0):
        """Die stillen blauen Lichter: ueber den Frauen (ab 1305,6), ueber seiner Mutter (ab 1323,6), ueber dem mittleren Kreuz (verlischt 1343,9–1345)."""
        af = ramp(ta, 1305.6, 1306.6); am = ramp(ta, 1323.6, 1324.6); hell(1.0)
        if af > 0: Q = self.fr.copy(); Q[:, 2] += 2.3; self.p_bl.draw(Q, 0.34 * af * (1.0 + 0.15 * np.sin(ta * 2.0 + np.arange(5))), KG.BLAU, emis=0.9 * (1 - 0.3 * dunkel))
        if am > 0: self.p_bl.draw(np.array([[self.mutter[0], self.mutter[1], self.mutter[2] + 2.3]]), 0.34 * am, KG.BLAU, emis=0.9 * (1 - 0.3 * dunkel))
        lb = ak * ramp(ta, T_HOCH[1][1], T_HOCH[1][1] + 1.5) * (1.0 - ease(ramp(ta, 1343.9, 1345.0)))
        if lb > 0:
            d = float(np.linalg.norm(np.asarray(cam.eye) - np.array(self.kopf))); self.p_bl.draw(np.array([self.kopf]), 0.55 * lb * max(1.0, d / 130.0) ** 0.9, KG.BLAU, emis=0.55 + 0.35 * dunkel)
        hell(dk)

    def frame(self, t):
        R = self.R; Wt = self.W; G = self.G; ta = A0 + t; cam = self.kamera(ta); son = self.sonne(ta)
        dunkel = ease(ramp(ta, 1329.9, 1333.4)); dk = 1.0 - 0.60 * dunkel                                           # Mittag: "darkness falls over the land" – duesteres Grau, kein Schwarz
        # ---- Lupen: das Annageln 1276,0–1279,7 · die drei 1288,1–1294,7 · die Spoetter 1295,6–1301,7 · die Frauen 1306,6–1323,3
        aL0 = pulse(ta, 1276.0, 1279.8, 0.5, 0.5); aL3 = pulse(ta, 1288.1, 1294.7, 0.6, 0.5); aL1 = pulse(ta, 1295.6, 1301.7, 0.7, 0.6); aL2 = pulse(ta, 1306.6, 1323.3, 0.8, 0.7); L = None
        ex = lambda hell: self.aufstellung(ta, hell, 1.5, lupe=True, fern=False)
        if aL0 > 0:
            p = (*self.T.P(0.2, -1.9), self.zb); L = Wt.lupenbild(KG.lupencam(p, 38.0 + 8.0 * ramp(ta, 1276.0, 1279.8), 22.0, 8.6, 0.45, 30.0), t, extra=ex, sonne=son, wege=False, kaiphas=False)
        elif aL3 > 0:
            L = Wt.lupenbild(KG.lupencam((GX, GY, self.zt), 186.0 - 10.0 * ramp(ta, 1288.1, 1294.7), 3.0, 10.6, 1.62, 30.0), t, extra=ex, sonne=son, wege=False, kaiphas=False)
        elif aL1 > 0:
            az = 90.0 - math.degrees(self.sp_blick) + 90.0                                                           # von der Seite: man sieht, wohin sie zeigen
            L = Wt.lupenbild(KG.lupencam(self.sp_m, az + 4.0 - 8.0 * ramp(ta, 1295.6, 1301.7), 7.0, 10.5, 1.15, 28.0), t, extra=ex, sonne=son, wege=False, kaiphas=False)
        elif aL2 > 0:
            az = 90.0 - math.degrees(self.fr_blick) + 180.0; nah = ease(ramp(ta, 1311.3, 1313.0))                     # 1311,5 "first among them": naeher an Maria aus Magdala
            p = self.fr_m if nah <= 0 else tuple(np.array(self.fr_m) + (np.array(self.fr[0]) - np.array(self.fr_m)) * 0.8 * nah)
            L = Wt.lupenbild(KG.lupencam(p, az - 16.0 + 8.0 * ramp(ta, 1306.6, 1323.3), 6.0, 8.6 - 3.0 * nah, 1.15 + 0.2 * nah, 26.0), t, extra=ex, sonne=son, wege=False, kaiphas=False)
        # ---- Hauptbild
        orig = KG.licht_misch
        def misch(R_, nacht_, sonne=None):                                                                           # Finsternis: kuehles, duesteres Blaugrau (nur Farbe; die Staerke macht dk)
            orig(R_, nacht_, sonne)
            if dunkel > 0:
                e = dict(R_.env); d_ = dunkel
                e["sunCol"] = tuple(c * f for c, f in zip(e["sunCol"], (1 - 0.42 * d_, 1 - 0.30 * d_, 1 - 0.10 * d_))); e["skyCol"] = tuple(c * f for c, f in zip(e["skyCol"], (1 - 0.10 * d_, 1.0, 1 + 0.22 * d_)))
                e["fogCol"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["fogCol"], (0.36, 0.40, 0.50))); e["zenith"] = tuple(c + (g_ - c) * 0.85 * d_ for c, g_ in zip(e["zenith"], (0.16, 0.20, 0.30))); R_.env = e
        KG.licht_misch = misch
        try: hell = Wt.bild(cam, t, dk=dk, vk=dk, sonne=son, himmel_=True, kaiphas=False, wege=False, fog=0.00016 + 0.00010 * dunkel)
        finally: KG.licht_misch = orig
        dcam = float(np.linalg.norm(np.asarray(cam.eye) - np.array(self.kopf))); kon = dunkel * (0.5 + 0.5 * ramp(dcam, 150.0, 450.0))   # im Dunkeln und aus der Ferne: fahle Kontur, damit die Kreuze lesbar bleiben
        self.aufstellung(ta, hell, dk, glow=(0.62 * kon, 0.68 * kon, 0.84 * kon)); self.marken(ta, hell, cam, dk, dunkel)
        Wt.schluss(cam, ta - 1158.0, 0.42 * dk)                                                   # 7. Runde: Rauch-Zeit wie k16 (zaehlt ab k15-Anfang) – die Ballen springen an den Grenzen nicht mehr

        o = Overlay(cam); zt = self.zt
        ka = pulse(ta, 1313.3, 1316.9, 0.45, 0.45)
        if L is not None and aL0 > 0: KG.lupe(o, L, (1490, 470), 270, cam.px((*self.T.P(0.0, -2.0), self.zb + 0.4)), col=RED, titel="NINE O'CLOCK", unter="Mark 15:24–25", seite="u", ein=aL0)
        # ---- die Tafel in drei Sprachen 1280,3–1287,7 (Bild)
        at = pulse(ta, 1280.3, 1287.7, 0.5, 0.5)
        if at > 0:
            import blase
            x0, y0 = 1010.0, 440.0 - 10.0 * ease(ramp(ta, 1280.3, 1281.2)); blase.einsetzen(o, self.tit, x0, y0, at)
            a2 = at * ramp(ta, 1285.6, 1286.0); o.plate((x0, y0 + 342, x0 + 820, y0 + 412), 0.88 * a2); o.text((x0 + 410, y0 + 356), "“THE KING OF THE JEWS”", "Inter-Bold.otf", 34, TEXT, a2, "m", 1.5, shadow=False)
            KG.quelle(o, "MARK 15:26  ·  JOHN 19:20  ·  LETTERING RECONSTRUCTED", at)
            q = cam.px((GX, GY, zt + 2.75)) if ta > T_HOCH[1][1] else None
            if q is not None: aq = at * ramp(ta, T_HOCH[1][1], T_HOCH[1][1] + 0.5); o.line([(q[0], q[1]), (x0, y0 + 165)], AMBER, 1.6, 0.7 * aq); o.dot((q[0], q[1]), 4.5, AMBER, aq)
        # ---- die drei 1288,1–1294,7: "two others" · "the word people used back then for rebels"
        if L is not None and aL3 > 0:
            KG.lupe(o, L, (1490, 475), 275, cam.px((GX, GY, zt + 2.0)), col=TEXT, titel="LĒSTAI" if ta >= 1291.0 else "TWO OTHERS", unter="“bandits”  ·  rebels  ·  Mark 15:27" if ta >= 1291.0 else None, seite="u", ein=aL3)
        # ---- die Vorbeigehenden 1295,6–1301,7
        if L is not None and aL1 > 0:
            KG.lupe(o, L, (1480, 600), 250, cam.px(self.sp_m[:2] + (self.sp_m[2] + 1.2,)), col=TEXT, titel="PASSERS-BY", seite="l", ein=aL1)
        a = pulse(ta, 1298.4, 1301.7, 0.3, 0.5); KG.tafel(o, "“HE SAVED OTHERS –", "HE CANNOT SAVE HIMSELF.”", a, farbe=TEXT, unterfarbe=TEXT, gross=30); KG.quelle(o, "MARK 15:29–31", a)
        # ---- "Of the men from the olive grove almost none are here" 1302,0–1305,5: elf leere Ringe
        a = pulse(ta, 1302.0, 1305.5, 0.3, 0.4)
        if a > 0:
            o.plate((70, 938, 560, 1024), 0.85 * a); o.text((96, 950), "THE ELEVEN", "Inter-Bold.otf", 26, KG.BLAU_T, a, "l", 1.5, shadow=False)
            for k in range(11): o.dot((104 + k * 40, 1000), 9.0, (10, 15, 25), a * ramp(ta, 1302.1 + 0.05 * k, 1302.4 + 0.05 * k), outline=KG.BLAU_T)
        # ---- die Frauen aus Galilaea 1305,7 · Maria aus Magdala 1311,5 · Karte 1313,3–1316,9
        fp = (self.fr_m[0], self.fr_m[1], self.fr_m[2] + 2.6)
        if L is not None and aL2 > 0 and ka < 0.999:
            mag = ta >= 1311.5
            KG.lupe(o, L, (1470, 600), 260, cam.px(fp), alpha=1.0 - ka, col=KG.BLAU_T, titel="MARY OF MAGDALA" if mag else "THE WOMEN FROM GALILEE", unter=None if mag else "a long way off  ·  Mark 15:40", seite="l", ein=aL2)
        KG.quelle(o, "LUKE 8:2–3", pulse(ta, 1319.0, 1323.3, 0.35, 0.4))
        if ka > 0: self.karte(ta, o, ka)
        # ---- seine Mutter beim Kreuz (nur Johannes) 1324,4–1327,4
        KG.schild(o, (self.mutter[0], self.mutter[1], self.mutter[2] + 2.3), "HIS MOTHER", pulse(ta, 1324.4, 1327.4, 0.35, 0.4), dx=-150, dy=110, size=28, fill=KG.BLAU_T, sub="John 19:25")
        # ---- Mittag: Finsternis
        KG.quelle(o, "MARK 15:33", pulse(ta, 1329.6, 1333.6, 0.5, 0.5))
        # ---- der Ruf 1334,2–1342,4: aramaeisch (Umschrift nach Mk 15,34), dann die Uebersetzung aufs Wort
        a = pulse(ta, 1336.5, 1342.9, 0.5, 0.6)
        if a > 0:
            o.text((960, 800), "“Eloi, Eloi, lema sabachthani?”", "Inter-Medium.otf", 34, KG.BLAU_T, a, "m", 0.5)
            a2 = a * ramp(ta, 1338.1, 1338.6); a3 = a * ramp(ta, 1340.3, 1340.8)
            o.text((960, 852), "My God, my God,", "Inter-Bold.otf", 36, TEXT, a2, "r", 0.5); o.text((972, 852), "why have you forsaken me?", "Inter-Bold.otf", 36, TEXT, a3, "l", 0.5)
            o.text((960, 902), "ARAMAIC  ·  MARK 15:34", "Inter-Medium.otf", 15, TEXT_DIM, a * 0.9, "m", 1.5)
        # ---- die Stunden: 9 Uhr (dritte) – Mittag (sechste) – 15 Uhr (neunte); nach Markus
        self.stunden(o, ta, 1.0 - ka)
        KG.uhr(o, 5, 1.0, zusatz="9 AM" if ta < 1327.6 else "NOON" if ta < 1332.7 else "3 PM")
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35 + 0.15 * dunkel)                         # keine Blenden: k16 endet hier, k18 beginnt mit der Schlusstotale

    def karte(self, ta, o, ka):
        if self._karte is None: self._karte = self.W.karte.bild(35.33, 32.32, 3.6)
        im, px = self._karte; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        m = px(35.516, 32.825); j = px(35.235, 31.778); a = ka
        o.text(px(35.60, 32.80)[0] + 0 * 1, "", size=1, alpha=0) if False else None
        o.dot(j, 7, AMBER, a); o.text((j[0] + 18, j[1] - 14), "JERUSALEM", "Inter-Bold.otf", 26, AMBER, a, "l", 1.5)
        o.text((px(35.68, 32.74)[0], px(35.68, 32.74)[1] - 10), "SEA OF GALILEE", "Inter-Medium.otf", 20, TEXT_DIM, a, "l", 1.5)
        am = a * ramp(ta, 1313.7, 1314.2); o.dot(m, 9, KG.BLAU_T, am); o.dot(m, 17, KG.BLAU_T, 0.0 if am <= 0 else 0.001, outline=KG.BLAU_T) if False else None
        o.text((m[0] - 20, m[1] - 20), "MAGDALA", "Inter-Bold.otf", 34, KG.BLAU_T, am, "r", 1.5); o.text((m[0] - 20, m[1] + 22), "fishing town on the lake", "Inter-Medium.otf", 20, TEXT, am * ramp(ta, 1314.9, 1315.3), "r", 0.8)
        L = np.array([px(*q) for q in ((35.516, 32.825), (35.49, 32.775), (35.50, 32.70), (35.545, 32.62), (35.565, 32.50), (35.56, 32.20), (35.53, 31.95), (35.46, 31.86), (35.235, 31.778))])
        KG.strich(o, KG.glatt(L, 3), ease(ramp(ta, 1314.4, 1316.2)), KG.BLAU_T, 3.0, a * 0.9, luecke=7.0)
        o.text((96, 1040), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 15, TEXT_DIM, a * 0.8, "l", 1.5)

    def stunden(self, o, ta, alpha):
        """Leiste rechts unten: THIRD HOUR 9 AM – SIXTH HOUR NOON – NINTH HOUR 3 PM, Marke wandert."""
        if alpha <= 0.004: return
        x0, x1, y = 1392, 1790, 968; o.plate((x0 - 62, y - 44, x1 + 62, y + 56), 0.85 * alpha); o.line([(x0, y), (x1, y)], TEXT_DIM, 1.4, 0.7 * alpha)
        u = float(np.interp(ta, [A0, 1327.2, 1327.9, 1332.5, 1333.2, A1], [0.0, 0.42, 0.5, 0.5, 1.0, 1.0])); akt = 0 if ta < 1327.6 else 1 if ta < 1332.7 else 2
        for k, (lab, sub) in enumerate((("9 AM", "THIRD HOUR"), ("NOON", "SIXTH HOUR"), ("3 PM", "NINTH HOUR"))):
            x = x0 + (x1 - x0) * k / 2.0; on = k == akt; o.line([(x, y - 7), (x, y + 7)], AMBER if on else TEXT_DIM, 2.0, alpha)
            o.text((x, y - 38), lab, "Inter-Bold.otf", 21, AMBER if on else TEXT_DIM, alpha, "m", 1.2, shadow=False); o.text((x, y + 18), sub, "Inter-Medium.otf", 13, TEXT if on else TEXT_DIM, alpha * (1.0 if on else 0.8), "m", 1.2, shadow=False)
        o.dot((x0 + (x1 - x0) * u, y), 6.5, AMBER, alpha)


if __name__ == "__main__": run(Szene())
