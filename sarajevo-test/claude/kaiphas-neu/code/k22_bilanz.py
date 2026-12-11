"""k22 – Die Bilanz: was belegt ist, was offen bleibt, Petrus, Apg 1,8 (27:03,6–28:36,5). Drehbuch Nr. 55–57.
Text: "A great deal about that night is documented. The high priest existed. So did the governor. So did the cross. One point on this map
stays open: what happened in that tomb. It can't be proven. To this day it can't be disproven either. But there is one thing you can't argue
away, and that's Peter. Before that Sunday he's a man who swears to a servant girl that he doesn't know Jesus. After it he's a man who stands
in front of the high priest and refuses to be silent. And according to early tradition he is executed in Rome for that name. People die for
all sorts of things they believe to be true. But hardly anyone dies for something he knows he made up himself. The Bible explains that change
itself: it says Jesus rose from the dead and appeared to Peter. And it hands down his last words to these men: 'You will receive power when
the Holy Spirit comes upon you, and you will be my witnesses in Jerusalem, in all Judea and Samaria, and to the ends of the earth.' That
sentence was written down when there were only a few thousand of them in the whole Roman Empire. Now put it next to today's map: Jerusalem.
Judea. And then 2.3 billion people, to the ends of the earth. That doesn't prove what happened in that tomb. But it's a reason to sit up and
take notice. And maybe a reason to open the book for yourself one day and read what it actually says."

Ablauf: Stadt (K_21_22) – Fahrt ueber die Oberstadt: drei Marken an den ECHTEN Orten der frueheren Szenen (Haus des Kaiphas, Palast, Golgatha),
rechts die Bilanz-Tafel (belegt / berichtet / offen) – das Grab mit offenem Ring – Haus des Kaiphas: zwei Rueckblick-Lupen (Hof bei Nacht /
vor dem Rat) – Karte Jerusalem–Rom – zurueck zum Grab (die Erklaerung der Bibel, als Glaubensaussage gekennzeichnet) – Karte: Apg 1,8 waechst
mit (Jerusalem, Judaea, Samarien, Mittelmeer mit den ersten Gemeinden) – 1696,0–1703,2 dieselbe Karte faehrt STETIG zurueck auf die ganze Erde,
Zaehler 2,3 Mrd., die Punkte breiten sich aus – das Grab bleibt offen (Marke auf der Weltkarte) – 1707,2 Zoom auf EINEN Punkt, 1709,3–1711,2
Ueberblendung in einen Garten von heute: jemand liest in der Bibel. k23 beginnt in diesem Garten (Garten.cam laeuft ueber die Grenze 1716,5).
RUECKMELDUNG 5: Kopfzeile der Bilanz-Tafel und die Tafeln DOCUMENTED/PETER entfernt; Lupen nur BEFORE/AFTER + Zitat mit Stelle; Lupe in Rom
(Kreuz kopfunter, siehe _rom); zwei kurze Saetze nacheinander statt einer Doppeltafel; Weltkarte statt Europa-Ausschnitt; Leser im Garten.

BELEGE UND ANNAHMEN:
- Kaiphas: Josephus, Ant. 18,35 (eingesetzt) und 18,95 (abgesetzt). Pilatus: Tacitus, Josephus, Philo; Inschrift aus Caesarea (gefunden 1961).
  Kreuzigung unter Pilatus: Tacitus, Ann. 15,44; Josephus, Ant. 18,63–64 (Kern gilt als echt, spaeter christlich ueberarbeitet).
- Das Grab: nur die Evangelien berichten; im Bild als OFFEN gefuehrt (weder beweisbar noch widerlegbar – so der Sprecher).
- Petrus' Tod in Rom: fruehe Ueberlieferung (1. Clemensbrief 5, um 96; spaeter Tertullian u. a.), Zeit unter Nero (um 64–67) ist Ueberlieferung.
- "Er erschien dem Kephas": 1 Kor 15,5 (Brief um 55), Lk 24,34 – als Aussage der Bibel gekennzeichnet (BELIEF), nicht als Beleg.
- "A few thousand": Schaetzung (z. B. R. Stark: einige Tausend um das Jahr 100); die Orte auf der Mittelmeerkarte sind die in der
  Apostelgeschichte und den Briefen genannten, schematisch. 2,3 Mrd. heute: Schaetzung des Pew Research Center.
- Weltkarte: Punktefelder nur SCHEMATISCH (grobe Gewichtung nach Weltregionen), keine Statistik je Land. Kuesten von heute.
- Die beiden Rueckblick-Lupen sind eigene kleine Kulissen (Hof mit Kohlenbecken wie in k11/k12, Saal wie in k20; Figurenfarben von dort);
  Lage des Hauses des Hohepriesters angenommen (stadt.KAIPHAS_*); dass das zweite Verhoer im selben Haus stattfand, ist angenommen.
- Anfang: k21 endet auf der Landkarte mit dem 200-km-Kreis; k22 zeichnet genau dieses Bild (K21.Szene.land bei 1623,7), blendet die
  Beschriftung aus, zoomt in der Karte auf Jerusalem und blendet 1625,5–1626,7 in die Fahrt ueber die Oberstadt.
- Petrus kopfunter gekreuzigt: spaetere Ueberlieferung (Petrusakten 37–38; Origenes bei Eusebius, Hist. eccl. 3,1) – im Bild als EARLY TRADITION
  gekennzeichnet; Ort (Zirkus des Nero am Vatikan) und Kulisse angenommen, siehe _rom().
- Der Punkt, auf den die Weltkarte zoomt (bei 9 Grad Ost, 49 Grad Nord), und der Garten sind frei gewaehlt – kein bestimmter Ort.
- Die Kueste der Weltkarte (data/karte-welt.json) ist grob; sie wird gerundet und nur bis rund 100 Grad Bildbreite herangezoomt.
python3 code/k22_bilanz.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import json, math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM, Geo
import stadt
import k_gemein as KG, innen
import types, k21_rom as K21                                  # nur die Zeichenfunktion der Landkarte (kein zweites Weltmodell)
from PIL import Image, ImageDraw

A0, A1 = 1623.7, 1716.5      # k21 endet bei 1623,7 auf der Landkarte. TONSPUR: "(200 kilometers) across" 1622,9 | "a great deal" 1624,2 … "(what it actually) says" 1715,8 | "because suppose" 1717,0
K_21_22 = (35.45, 32.45, 5.6)                              # Anschluss an k21: KEINE 3D-Kamera, sondern dessen Landkarte mit dem 200-km-Kreis (K21.Szene.land bei 1623,7)
SONNE_A = (150.0, 50.0)                                    # Schluss: KEINE Stadtkamera mehr – k22 endet im Garten von heute (Garten.cam), k23 beginnt dort
BLAU_T = KG.BLAU_T; GRUEN = (120, 210, 150); PLATTE = (10, 15, 25)
T_ROM = (1657.3, 1669.5)       # Karte Jerusalem–Rom: "according to early tradition" 1657,6 … "made up himself" –1669,6
T_APG = 1684.6                 # ab hier Karten bis zum Garten ("in Jerusalem" 1685,4 … "whole Roman Empire" –1695,1); davor 1679,6–1685 die SZENE auf dem Oelberg (Apg 1,4–12)
T_BERG = (1672.9, 1679.7)      # Flug vom Grab rueckwaerts ueber den Tempel auf den Oelberg; "you will receive power" 1679,6
OELBERG = (790.0, 150.0)       # Standort der Szene (ANNAHME): freie Stelle am oberen Westhang nahe der Kuppe, abseits des Wegs, zwischen einzelnen Oelbaeumen. Die genaue Stelle ist nicht ueberliefert: Apg 1,12 "vom Berg, der Oelberg heisst, einen Sabbatweg von Jerusalem"; Lk 24,50 "bis in die Naehe von Bethanien"; Ueberlieferung: Kuppe des Oelbergs
T_ZOOM = (1696.0, 1703.2)      # "now put it next to today's map" 1696,1: stetig vom Mittelmeer auf die ganze Welt … "to the ends of the earth" 1703,4
T_LESER = (1707.2, 1711.2)     # die Karte zoomt auf EINEN Punkt ("a reason to sit up and take notice" 1708,3)
T_BLENDE = (1709.3, 1711.2)    # Ueberblendung Karte -> Garten von heute ("your reason to open a book" 1711,3)
T_HIN = (1659.3, 1662.5)       # Lupe in Rom: "he ends up dying in Rome" 1659,5–1661,6
ZITAT = [(1679.6, "“YOU WILL RECEIVE POWER"), (1680.7, "WHEN THE HOLY SPIRIT"), (1682.2, "COMES UPON YOU,"), (1683.4, "AND YOU WILL BE MY WITNESSES"), (1685.4, "IN JERUSALEM,"),
         (1686.4, "IN ALL JUDEA AND SAMARIA,"), (1688.6, "AND TO THE ENDS OF THE EARTH.”")]
J = (35.23, 31.78); ROM = (12.5, 41.9)
ORTE = [J, (34.89, 32.50), (35.19, 32.28), (34.75, 32.05), (36.30, 33.51), (36.16, 36.20), (34.90, 36.92), (33.90, 35.18), (32.41, 34.76), (32.49, 37.87), (32.40, 37.58), (31.19, 38.30),
        (29.26, 37.79), (27.34, 37.94), (26.17, 39.75), (24.29, 41.01), (22.95, 40.63), (22.20, 40.52), (23.73, 37.98), (22.88, 37.91), (24.80, 35.20), (14.40, 35.90), (14.12, 40.82), ROM]

def petrus(**kw):                                                                 # wie in k12/k20: blaugraues Gewand, blauer Mantel
    return KG.gewandfigur(1.72, (0.44, 0.50, 0.62), bart=(0.24, 0.19, 0.15), mantel=(0.28, 0.36, 0.56), sandalen=(0.30, 0.2, 0.13), **kw)
def johannes(**kw): return KG.gewandfigur(1.70, (0.52, 0.58, 0.68), bart=(0.20, 0.15, 0.11), ueberwurf=(0.30, 0.40, 0.60), sandalen=(0.30, 0.2, 0.13), **kw)
def wache(**kw): return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), **kw)
def ratsherr(i, **kw):
    c = ((0.90, 0.88, 0.82), (0.80, 0.74, 0.62), (0.70, 0.66, 0.72))[i % 3]
    return KG.gewandfigur(1.70, c, kopf=((0.94, 0.92, 0.86), (0.70, 0.62, 0.50), (0.88, 0.86, 0.90))[i % 3], kopfart=("turban", "bund", "tuch")[i % 3], bart=((0.55, 0.53, 0.50), (0.30, 0.25, 0.20), (0.72, 0.70, 0.68))[i % 3],
                          ueberwurf=((0.50, 0.30, 0.22), None, (0.36, 0.30, 0.50))[i % 3], sandalen=(0.30, 0.2, 0.13), **kw)

# ---------------------------------------------------------------------------------------------------- Kulisse 1: der Hof bei Nacht
HF = (6.4, 5.2)                                                                   # Kohlenbecken
HP = (4.25, 3.55); HM = (5.85, 3.25)                                              # Petrus, die Magd

def _hof():
    """Hof des Hohepriesters (frei, wie k11/k12): Pflaster, zwei Mauern, Galerie auf Saeulen, Kohlenbecken, Leute am Feuer, die Magd zeigt."""
    g = innen.raum(13.0, 10.0, 4.8, offen=("s", "e"), tuer=("w", 6.2, 1.7, 2.5, 1.0), decke=None, wand=(0.62, 0.59, 0.54))
    for x in (1.6, 4.4, 7.2, 10.0, 12.6): innen.put(g, innen.saeule(3.0, 0.21), x, 8.3, 0.0)
    innen.rbox(g, (0.0, 8.0, 3.02), (13.0, 9.98, 3.22), (0.50, 0.40, 0.30), 0.02)                 # Boden der Galerie
    for x in np.arange(0.4, 13.0, 0.9): innen.rbox(g, (x - 0.05, 8.02, 3.22), (x + 0.05, 8.10, 4.05), (0.36, 0.27, 0.18), 0.01)
    innen.rbox(g, (0.0, 8.0, 4.05), (13.0, 8.12, 4.15), (0.36, 0.27, 0.18), 0.01)
    fx, fy = HF; F = 0.0
    g.revolve([(0.62, F), (0.70, F + 0.10), (0.66, F + 0.34), (0.52, F + 0.36), (0.50, F + 0.22)], 14, (0.30, 0.27, 0.24), center=(fx, fy, 0), smooth=False)
    g.revolve([(0.50, F + 0.24), (0.30, F + 0.31), (0.02, F + 0.33)], 12, (0.95, 0.36, 0.10), 5.0, center=(fx, fy, 0), smooth=False)
    rr = np.random.default_rng(4)
    for i in range(14): a = rr.uniform(0, 6.28); r_ = rr.uniform(0.05, 0.42); g.sphere((fx + r_ * math.cos(a), fy + r_ * math.sin(a), F + 0.33), rr.uniform(0.05, 0.09), (0.10, 0.08, 0.07) if i % 3 else (1.0, 0.55, 0.15), 0.0 if i % 3 else 7.0, 6, 4)
    hand = ((0.34, 0.10, 1.02), (0.34, -0.10, 1.02))
    for k, (rad, grad, art) in enumerate(((1.6, 15, "k"), (1.65, 62, "w"), (1.6, 108, "k"), (1.7, 152, "k"), (1.75, 330, "w"), (2.9, 85, "k"))):
        a = math.radians(grad); x, y = fx + rad * math.cos(a), fy + rad * math.sin(a); ang = math.atan2(fy - y, fx - x)
        if art == "w":
            f = wache(reach=((0.32, 0.10, 1.0), (0.26, -0.26, 1.15)), turn=0.5 if grad > 180 else -0.3); innen.limb(f, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8)
        else: f = KG.pilger_figur(k, 1.66 + 0.03 * k, reach=hand if rad < 2 else None, nod=0.04, turn=(0.7 if grad > 100 else -0.2))
        innen.put(g, f, x, y, 0.0, ang)
    am = math.atan2(HP[1] - HM[1], HP[0] - HM[0])
    innen.put(g, KG.pilger_figur(1, 1.62, frau=True, reach=(None, (0.60, -0.08, 1.30)), nod=-0.03), HM[0], HM[1], 0.0, am)      # die Magd zeigt auf ihn
    return g

def _petrus_hof(i, n):
    """Petrus wehrt ab: Handflaechen nach vorn, der Kopf geht hin und her (n Phasen)."""
    w = 2 * math.pi * i / n; return petrus(reach=((0.40, 0.22 + 0.03 * math.sin(w), 1.22), (0.40, -0.22 - 0.03 * math.sin(w), 1.22)), turn=0.42 * math.sin(w), nod=0.06)

# ---------------------------------------------------------------------------------------------------- Kulisse 2: vor dem Rat
SP = (5.3, 3.5); SK = (8.5, 3.9)                                                  # Petrus, Kaiphas

def _saal():
    """Saal (frei, wie k20): Kaiphas auf dem Stuhl, Ratsherren auf der Bank, Johannes, zwei Wachen. -> (Geo, Flammenorte)"""
    g = innen.raum(11.0, 8.0, 4.4, offen=("s", "e"), fenster=[("n", 2.6, 0.8, 2.0, 3.2), ("n", 8.4, 0.8, 2.0, 3.2)], nischen=[("w", 2.4, 0.6, 1.2, 1.8), ("w", 5.6, 0.6, 1.2, 1.8), ("e", 6.3, 0.6, 1.2, 1.8)],
                   decke="balken", wand=(0.78, 0.67, 0.52))
    innen.put(g, innen.rug(5.2, 3.0, (0.48, 0.20, 0.16)), 5.4, 3.8, 0.004)
    innen.rbox(g, (7.5, 2.6, 0.0), (9.8, 5.2, 0.18), (0.56, 0.50, 0.42), 0.02)                    # Podest
    innen.put(g, innen.chair(seat=0.46), SK[0] + 0.08, SK[1], 0.18, math.pi)
    innen.put(g, KG.kaiphas_figur(sitz=0.46, guertel=(0.42, 0.22, 0.50), turn=0.25, nod=0.05, reach=((0.36, 0.20, 0.78), (0.42, -0.24, 0.98))), SK[0], SK[1], 0.18, math.pi)
    innen.rbox(g, (1.6, 6.85, 0.0), (8.0, 7.35, 0.44), (0.42, 0.30, 0.20), 0.02); innen.rbox(g, (1.6, 6.85, 0.44), (8.0, 7.35, 0.50), (0.36, 0.30, 0.50), 0.02)     # Bank mit Polster
    for i, x in enumerate((2.2, 3.3, 4.4, 5.5, 6.6, 7.6)):
        innen.put(g, ratsherr(i, sitz=0.50, turn=(-0.5 if x < 4.4 else 0.25 if x < 6 else 0.6), nod=0.04), x, 7.0, 0.0, -math.pi / 2)
    innen.put(g, johannes(nod=0.03), 4.5, 2.4, 0.0, 0.25)
    for (x, y, a) in ((1.5, 2.3, 0.3), (2.0, 5.6, -0.2)):
        f = wache(reach=(None, (0.26, -0.26, 1.15))); innen.limb(f, (0.26, -0.26, 0.0), (0.26, -0.26, 1.95), 0.022, 0.022, (0.36, 0.27, 0.18), 8); innen.put(g, f, x, y, 0.0, a)
    fl = []
    for (x, y) in ((10.2, 6.9), (0.9, 7.0)):
        st = innen.lampenstaender(1.45); innen.put(g, st, x, y, 0.0); fl.append(tuple((innen.place(x, y, 0.0) @ np.array([*st.flamme, 1.0]))[:3]))
    for q in g.nischen[:2]: innen.put(g, innen.krug(0.30), q[0], q[1], q[2])
    return g, fl

def _petrus_saal(i, n):
    """Petrus spricht: die rechte Hand hebt und senkt sich (n Phasen)."""
    w = 2 * math.pi * i / n; return petrus(reach=((0.20, 0.24, 0.98), (0.40 + 0.05 * math.cos(w), -0.20, 1.28 + 0.07 * math.sin(w))), nod=-0.03)

# ---------------------------------------------------------------------------------------------------- Lupen-Kulisse 1 als Klasse (auch k23)
class Hof:
    """Der Hof bei Nacht mit Petrus am Kohlenfeuer (Lupenbild). k22 (BEFORE) und k23 (DENIED) zeigen dieselbe Kulisse."""
    NP = 8
    def __init__(self, R):
        self.R = R; self.m_hof = R.mesh(_hof()); self.m_ph = [R.mesh(_petrus_hof(i, self.NP)) for i in range(self.NP)]
        gf = Geo(); gf.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 7.0, 10, 8); self.m_fl = R.mesh(gf); rr = np.random.default_rng(5)
        self.fl_o = [(rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 6.28), rr.uniform(0.8, 1.2)) for _ in range(7)]
    def bild(self, ta, u):
        """u = 0..1: die Kamera rueckt in dieser Zeit ein wenig naeher."""
        R = self.R; env, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None; fx, fy = HF
        ap = math.atan2(HM[1] - HP[1], HM[0] - HP[0]); m = self.m_ph[int((ta * 0.9) % 1.0 * self.NP) % self.NP]
        lc = drei.Cam((5.25, 4.0, 1.12), 8.6 - 0.5 * u, 327.0 + 3.0 * u, 13.0, 30.0)
        R.lights = [innen.oellicht((fx, fy, 0.75), ta, 1.0, 11.0, (1.0, 0.56, 0.24), nr=5)]; R.shadow(None)
        R.env = dict(sunDir=(0.55, -0.45, 0.60), sunCol=(0.20, 0.24, 0.36), skyCol=(0.13, 0.16, 0.25), gndCol=(0.06, 0.06, 0.08), stars=1.0, fogCol=(0.03, 0.04, 0.08), zenith=(0.02, 0.03, 0.07))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_hof); R.draw(m, M=innen.place(HP[0], HP[1], 0.0, ap))
        for (ox, oy, ph, s) in self.fl_o:
            h = 0.5 + 0.5 * math.sin(ta * 7.0 * s + ph); R.draw(self.m_fl, M=innen.place(fx + ox, fy + oy, 0.40 + 0.16 * h) @ innen.sc(0.09 * s, 0.09 * s, 0.16 + 0.12 * h))
        a = R.end(None, bloom=0.6, thr=0.95, vig=0.0); R.env, R.lights = env, li
        if hm is not None: R.himmel = hm
        h, w = a.shape[:2]; x0 = (w - h) // 2; return Image.fromarray(a[:, x0:x0 + h].copy())

def _aussen(R, lc, netze, son, lichtfarbe, env, fog=0.0006, bloom=0.3):
    """Kleine Aussenkulisse rendern: die Sonne als fernes Punktlicht mit Schatten (wie das Ufer in k23). netze = [Netz | (Netz, M)]. -> Bildfeld"""
    env0, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None
    R.lights = [(son, 500.0, lichtfarbe)]; R.shadow(son, netze, dir=tuple(-c for c in son), fov=42.0, soft=0.03, far=140.0); R.env = env
    R.begin(lc, fog=fog, innen=True)
    for n in netze:
        if isinstance(n[1], np.ndarray): R.draw(n[0], M=n[1])
        else: R.draw(n)
    a = R.end(None, bloom=bloom, thr=1.0, vig=0.0); R.env, R.lights = env0, li; R.shadow(None)
    if hm is not None: R.himmel = hm
    return a

# ---------------------------------------------------------------------------------------------------- Kulisse 3: Rom, die Hinrichtung
def _rom():
    """Rom unter Nero, stilisiert und aus mittlerer Distanz: ein Kreuz KOPFUNTER auf dem Sand der Rennbahn, dahinter die Mittelmauer (spina) mit
    dem Obelisken, Sitzstufen, der Huegel. QUELLENLAGE: Tod des Petrus in Rom = frueh bezeugt (1 Clem 5, um 96; Joh 21,18-19 deutet einen Tod
    'mit ausgestreckten Haenden' an). KOPFUNTER = spaetere Ueberlieferung (Petrusakten 37-38, Ende 2. Jh.; Origenes bei Eusebius, Hist. eccl.
    3,1). ORT = Annahme nach der Ueberlieferung: Zirkus des Nero am Vatikan (Tacitus, Ann. 15,44: Hinrichtungen in Neros Gaerten und Zirkus;
    Gaius um 200 bei Eusebius 2,25: Grabmal 'am Vatikan'); der Obelisk stand dort auf der spina (Plinius, Nat. hist. 36,74). Form des Kreuzes,
    Stricke statt Naegel, Wachen und Kulisse frei. Keine Wunden, kein Blut."""
    g = Geo(); r = np.random.default_rng(7); sand = (0.66, 0.58, 0.44); stein = (0.82, 0.78, 0.70)
    g.quads([[(-300, -400, 0), (300, -400, 0), (300, 400, 0), (-300, 400, 0)]], sand)
    g.box((11.0, -150.0, 0.0), (15.0, 150.0, 1.5), stein); g.box((10.8, -150.0, 1.5), (15.2, 150.0, 1.72), tuple(c * 0.92 for c in stein))            # spina
    g.revolve([(2.3, 1.72), (2.3, 4.6), (1.42, 4.6), (0.98, 28.2), (0.0, 29.9)], 4, (0.72, 0.52, 0.44), center=(13.0, 110.0, 0), smooth=False)         # Obelisk (roter Granit)
    for y in (-34.0, -24.0, 22.0, 52.0, 84.0, 132.0): innen.put(g, innen.saeule(4.2, 0.36), 13.0, y, 1.72)
    for k in range(3): g.revolve([(1.0, 1.72), (0.75, 4.6), (0.0, 6.4)], 12, (0.86, 0.74, 0.48), center=(12.0 + 1.0 * k, 146.0 + 2.3 * (k % 2), 0), smooth=False)   # Wendemarken
    for i in range(6): g.box((46.0 + 2.2 * i, -260.0, 0.0), (48.2 + 2.2 * i, 260.0, 1.4 + 0.8 * i), tuple(c * (0.90 - 0.012 * i) for c in stein))    # Sitzstufen gegenueber
    g.box((59.2, -260.0, 0.0), (60.4, 260.0, 7.4), tuple(c * 0.74 for c in stein))
    for (x, y, rx_, ry_, rz_, c) in ((230, 40, 150, 330, 24, (0.46, 0.50, 0.33)), (260, -260, 140, 240, 33, (0.42, 0.47, 0.32))):                     # der Huegel dahinter
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, c, 0.0, 24, 12), innen.tr(x, y, 0.0) @ innen.sc(rx_, ry_, rz_))
    for i in range(16):                                                                                                                           # Schirmpinien am Hang
        x = r.uniform(120, 190); y = r.uniform(-260, 260); z = 9.0 + 0.12 * (x - 120) + r.uniform(-2, 2); h = r.uniform(11, 16)
        innen.limb(g, (x, y, z - 4), (x, y, z + h), 0.7, 0.45, (0.36, 0.26, 0.20), 6); innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.20, 0.33, 0.20), 0.0, 10, 6), innen.tr(x, y, z + h) @ innen.sc(7.5, 7.5, 2.6))
    holz = (0.30, 0.21, 0.14)
    k_ = Geo(); k_.box((0.0, -0.10, 0.0), (0.20, 0.10, 3.15), holz); k_.box((-0.09, -1.05, 1.02), (0.0, 1.05, 1.22), tuple(c * 1.1 for c in holz))                 # Pfahl, Querbalken unten
    for k in range(3): innen.add(k_, Geo().sphere((0, 0, 0), 1.0, tuple(c * 0.95 for c in sand), 0.0, 8, 5), innen.tr(0.1 + 0.3 * math.cos(2.1 * k), 0.3 * math.sin(2.1 * k), 0.0) @ innen.sc(0.34, 0.30, 0.16))
    f = KG.geisselfigur(reach=((0.03, 0.74, 1.40), (0.03, -0.74, 1.40)), bart=(0.62, 0.60, 0.57), haar=(0.60, 0.58, 0.55))                           # alter Mann, Arme zur Seite
    innen.add(k_, f, innen.tr(-0.20, 0.0, 2.52) @ innen.rz(math.pi) @ innen.rx(math.pi))                                                             # kopfunter, Gesicht zur Kamera, Ruecken am Pfahl
    for z in (2.38, 2.30): innen.add(k_, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.54, 0.40), 0.0, 10, 6), innen.tr(-0.07, 0.0, z) @ innen.sc(0.20, 0.16, 0.035))   # Strick um die Knoechel
    innen.add(g, k_, innen.rz(math.radians(76.0)))                                                                                                  # das Kreuz steht der Kamera zugewandt
    for (x, y, a) in ((-1.9, 3.3, -1.1), (4.6, -2.6, 2.6), (3.6, 4.4, -2.3)): innen.put(g, KG.soldat_figur(), x, y, 0.0, a)
    return g

# ---------------------------------------------------------------------------------------------------- Kulisse 4: ein Garten, heute
class Garten:
    """HEUTE, irgendwo: ein Garten am spaeten Nachmittag, eine Bank unter einem Baum, jemand liest in einer aufgeschlagenen Bibel (KG.lesende_figur,
    heutige schlichte Kleidung). Frei gestaltet – kein bestimmter Ort, keine bestimmte Person. k22 endet hier, k23 beginnt hier (dieselbe
    Kamerafahrt cam(ta) ueber die Szenengrenze 1716,5 hinweg; Licht und Aufstellung fest)."""
    NICK = (0.47, 0.40, 0.32, 0.24, 0.16, 0.10, 0.06)
    KEYS = [(1709.0, (0.2, 0.2, 1.3, 34.0, 291.0, 27.0, 30.0)), (1713.0, (0.1, 0.1, 1.1, 17.5, 296.0, 16.0, 30.0)), (1716.5, (0.05, 0.0, 1.02, 11.8, 300.0, 10.5, 30.0)),
            (1720.5, (0.05, 0.0, 1.02, 8.9, 303.5, 8.0, 30.0)), (1725.5, (0.05, 0.0, 1.04, 7.4, 306.0, 7.0, 30.0))]
    def __init__(self, R):
        self.R = R; g = Geo(); r = np.random.default_rng(12); gras = np.array([0.36, 0.52, 0.26])
        g.quads([[(-400, -400, 0), (400, -400, 0), (400, 400, 0), (-400, 400, 0)]], tuple(gras))
        holz = (0.52, 0.38, 0.26); dk = (0.20, 0.21, 0.23)
        for k in range(4): innen.rbox(g, (-0.30 + 0.135 * k, -0.95, 0.415), (-0.185 + 0.135 * k, 0.95, 0.455), holz, 0.008)                      # Bank: Sitzlatten
        for k in range(3): innen.rbox(g, (-0.395 - 0.03 * k, -0.95, 0.56 + 0.15 * k), (-0.36 - 0.03 * k, 0.95, 0.68 + 0.15 * k), holz, 0.008)    # Lehne
        for y in (-0.82, 0.82):
            innen.rbox(g, (-0.30, y - 0.03, 0.0), (-0.24, y + 0.03, 0.42), dk, 0.006); innen.rbox(g, (0.16, y - 0.03, 0.0), (0.22, y + 0.03, 0.42), dk, 0.006)
            innen.limb(g, (-0.34, y, 0.40), (-0.47, y, 1.0), 0.028, 0.028, dk, 8); innen.rbox(g, (-0.32, y - 0.035, 0.60), (0.20, y + 0.035, 0.64), holz, 0.008)
        tx, ty = -1.9, 1.5; rinde = (0.34, 0.26, 0.20)                                                    # der Baum: Stamm, drei Aeste, Krone aus Ballen
        g.revolve([(0.46, -0.1), (0.34, 0.5), (0.29, 2.0), (0.26, 3.1)], 12, rinde, center=(tx, ty, 0), smooth=True)
        for (dx, dy) in ((1.5, -0.8), (-1.3, 1.0), (0.2, 1.6)): innen.limb(g, (tx, ty, 2.9), (tx + dx, ty + dy, 4.3), 0.20, 0.11, rinde, 8)
        for i in range(15):
            a = r.uniform(0, 6.28); d = r.uniform(0.0, 2.5); z = r.uniform(4.2, 5.9) - 0.22 * d; c = np.array([0.25, 0.44, 0.21]) * r.uniform(0.85, 1.2)
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c), 0.0, 12, 8), innen.tr(tx + 0.4 + d * math.cos(a), ty - 0.3 + d * math.sin(a), z) @ innen.sc(r.uniform(1.5, 2.1), r.uniform(1.5, 2.1), r.uniform(1.0, 1.4)))
        hecke = np.array([0.17, 0.32, 0.17])
        for i, y in enumerate(np.arange(-30.0, 30.0, 2.0)): innen.rbox(g, (-10.2 - 0.12 * (i % 2), y, -0.1), (-8.9, y + 2.02, 1.75 + 0.07 * ((i * 7) % 3)), tuple(hecke * (0.92 + 0.05 * ((i * 5) % 4))), 0.25)
        for i, x in enumerate(np.arange(-10.0, 24.0, 2.0)): innen.rbox(g, (x, 12.0, -0.1), (x + 2.02, 13.2 + 0.1 * (i % 2), 1.7 + 0.07 * ((i * 3) % 3)), tuple(hecke * (0.90 + 0.05 * ((i * 3) % 4))), 0.25)
        for i in range(26):                                                                               # Beet vor der Hecke: Stauden und Blueten
            y = r.uniform(-12, 11); x = -8.4 + r.uniform(0, 0.9); s_ = r.uniform(0.28, 0.5)
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.22, 0.40, 0.20), 0.0, 8, 5), innen.tr(x, y, s_ * 0.6) @ innen.sc(s_, s_, s_ * 0.8))
            for k in range(3): innen.add(g, Geo().sphere((0, 0, 0), 1.0, ((0.92, 0.86, 0.50), (0.90, 0.90, 0.92), (0.80, 0.48, 0.62))[(i + k) % 3], 0.0, 6, 4), innen.tr(x + 0.2 + r.uniform(-0.1, 0.2), y + r.uniform(-0.3, 0.3), s_ * 1.25 + r.uniform(-0.1, 0.1)) @ innen.sc(0.07, 0.07, 0.06))
        g.box((-24.0, -9.0, 0.0), (-15.0, 3.0, 5.6), (0.90, 0.88, 0.83))                                  # das Haus hinter der Hecke
        g.tris([[(-14.6, -9.4, 5.6), (-14.6, 3.4, 5.6), (-14.6, -3.0, 8.6)]], (0.86, 0.84, 0.80)); g.quads([[(-14.5, -9.6, 5.5), (-24.5, -9.6, 5.5), (-24.5, -3.0, 8.75), (-14.5, -3.0, 8.75)], [(-24.5, 3.6, 5.5), (-14.5, 3.6, 5.5), (-14.5, -3.0, 8.75), (-24.5, -3.0, 8.75)]], (0.46, 0.30, 0.25))
        for y in (-6.8, -1.6): g.box((-15.0, y, 2.9), (-14.94, y + 1.5, 4.5), (0.20, 0.26, 0.34)); g.box((-15.0, y - 0.08, 2.82), (-14.97, y + 1.58, 4.58), (0.97, 0.96, 0.93))
        for (x, y, h) in ((-19.0, 16.0, 9.0), (-30.0, 9.0, 11.0), (-13.0, -22.0, 8.0), (8.0, 21.0, 9.5), (-28.0, -18.0, 12.0)):               # Baeume der Nachbarn
            innen.limb(g, (x, y, 0), (x, y, h * 0.55), 0.4, 0.28, rinde, 8); innen.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(np.array([0.22, 0.38, 0.20]) * r.uniform(0.9, 1.15)), 0.0, 12, 8), innen.tr(x, y, h * 0.72) @ innen.sc(h * 0.36, h * 0.36, h * 0.34))
        for (x, y) in ((1.3, -0.4), (2.4, -0.9), (3.5, -1.1), (4.7, -1.6)): innen.rbox(g, (x - 0.38, y - 0.30, 0.0), (x + 0.38, y + 0.30, 0.035), (0.66, 0.64, 0.60), 0.02)   # Trittplatten zur Bank
        self.m = R.mesh(g); self.m_leser = [R.mesh(KG.lesende_figur(modern=True, sitz=0.455, nod=n, coat=(0.30, 0.40, 0.56), legs=(0.26, 0.29, 0.36), hair=(0.26, 0.19, 0.13))) for n in self.NICK]
        self.env = dict(sunDir=(0.70, -0.56, 0.44), sunCol=(0.26, 0.22, 0.17), skyCol=(0.50, 0.56, 0.68), gndCol=(0.24, 0.30, 0.18), stars=0.0, fogCol=(0.86, 0.84, 0.80), zenith=(0.34, 0.52, 0.82))
    def cam(self, ta): return KG.fahrt(self.KEYS, ta)
    def bild(self, ta):
        """Vollbild. Der Leser hebt 1721,4-1722,8 langsam den Kopf ("what would that mean for you") – in k22 noch gesenkt."""
        k = int(np.clip((ta - 1721.4) / 1.4 * (len(self.NICK) - 1) + 0.5, 0, len(self.NICK) - 1))
        return _aussen(self.R, self.cam(ta), [self.m, self.m_leser[k]], (63.0, -50.0, 38.0), (1.22, 0.98, 0.72), self.env, fog=0.0012, bloom=0.4)

# ---------------------------------------------------------------------------------------------------- Weltkarte
BR_M, BR_W = 48.5 * 1.03, 372.0                                    # Bildbreite in Laengengraden: Mittelmeer (Ende der Apg-Karte) / ganze Erde
class Weltkarte:
    """Weltkarte im Stil der Landkarte (dunkel, helle Kueste), ZOOMBAR: dieselbe Abbildung wie KG.Karte.bild, aber mit festem Breitenfaktor
    C = cos 36,2 Grad (Mitte der Mittelmeerkarte) – am Anfang deckt sie sich mit der Mittelmeerkarte, am Ende ist die ganze Erde im Bild
    (alle Kontinente; ohne Antarktis). Kuesten von heute (Natural Earth). Punkte: SCHEMATISCH nach Weltregionen gewichtet, keine Statistik."""
    LON0 = 12.0; C = math.cos(math.radians(36.2))
    def __init__(self):
        d = json.load(open(os.path.join(drei.ROOT, "data", "karte-welt.json"))); land = [np.array(r, float) for r in d["land"]]; self.ringe = []
        ms = 4; mk = Image.new("L", (360 * ms, 180 * ms), 0); dm = ImageDraw.Draw(mk)
        for A in land:
            if A[:, 1].max() < -60: continue                                                     # ohne Antarktis
            rel = np.degrees(np.unwrap(np.radians(A[:, 0] - self.LON0))); rel -= 360.0 * round(float(rel.mean()) / 360.0); Q = np.stack([rel + self.LON0, A[:, 1]], 1)
            if len(Q) > 24: Q = np.asarray(KG.glatt(np.concatenate([Q, Q[:2]]), 2), float)            # die Kuestenlinie der Daten ist gestuft (Raster) – Ecken abrunden
            self.ringe.append((Q[:, 0].copy(), Q[:, 1].copy()))
            if A[:, 0].max() - A[:, 0].min() < 300: dm.polygon([((a + 180) * ms, (90 - b) * ms) for a, b in A], fill=255)
        M = np.asarray(mk) > 0
        # Gewichte je Weltregion (grob, schematisch): Kasten (lon0, lon1, lat0, lat1, Gewicht)
        K = [(-128, -62, 24, 54, 1.0), (-118, -34, -42, 24, 1.5), (-10, 40, 36, 66, 1.5), (40, 140, 50, 66, 0.30), (-17, 48, -35, 9, 1.5), (30, 48, 3, 16, 1.0), (117, 127, 5, 19, 2.2),
             (112, 154, -40, -11, 0.30), (166, 179, -47, -34, 0.5), (125, 130, 34, 39, 1.2), (95, 141, -10, 5, 0.30), (68, 90, 8, 22, 0.14), (100, 122, 22, 40, 0.10), (24, 37, 22, 32, 0.12), (140, 151, -10, -2, 1.2)]
        lon = (np.arange(360 * ms) + 0.5) / ms - 180; lat = 90 - (np.arange(180 * ms) + 0.5) / ms; LO, LA = np.meshgrid(lon, lat); G = np.full(M.shape, 0.02)
        for (a0, a1, b0, b1, g_) in K: G = np.where((LO >= a0) & (LO <= a1) & (LA >= b0) & (LA <= b1), np.maximum(G, g_), G)
        G = G * M * np.cos(np.radians(LA)); G[LA < -56] = 0; p = (G / G.sum()).ravel(); r = np.random.default_rng(22); n = 1700
        idx = r.choice(p.size, n, replace=False, p=p); lo = LO.ravel()[idx] + r.uniform(-0.12, 0.12, n); la = LA.ravel()[idx] + r.uniform(-0.12, 0.12, n)
        dl = np.radians(lo - J[0]); a_, b_ = np.radians(la), math.radians(J[1])
        dist = np.degrees(np.arccos(np.clip(np.sin(a_) * math.sin(b_) + np.cos(a_) * math.cos(b_) * np.cos(dl), -1, 1)))                 # Grossbogen ab Jerusalem (Grad)
        dist = dist + r.uniform(0, 14, n); o = np.argsort(dist); self.dist = dist[o]; self.lo = lo[o]; self.la = la[o]; self.gr = r.uniform(0.8, 1.25, n); self._c = (None, None)
    def px(self, lon, lat, lon0, lat0, breite):
        k = drei.W / (breite * self.C); return (((np.asarray(lon, float) - lon0 + 180.0) % 360.0) - 180.0) * self.C * k + drei.W / 2, (lat0 - np.asarray(lat, float)) * k + drei.H / 2
    def bild(self, lon0, lat0, breite):
        """Ausschnitt: Mitte (lon0, lat0), Bildbreite in Laengengraden (am Breitenkreis 36,2). -> (Bild RGB in Overlay-Aufloesung, px(lon, lat))"""
        W, H, QS = drei.W, drei.H, drei.QS; key = (round(lon0, 4), round(lat0, 4), round(breite, 4))
        if self._c[0] != key:
            k = W * QS / (breite * self.C); im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im); Ps = []
            for lo, la in self.ringe:
                y = (lat0 - la) * k + H * QS / 2
                if y.max() < 0 or y.min() > H * QS: continue
                for ver in (-360.0, 0.0, 360.0):
                    x = (lo + ver - lon0) * self.C * k + W * QS / 2
                    if x.max() >= 0 and x.min() <= W * QS: Ps.append(list(zip(x.tolist(), y.tolist())))
            for Q in Ps: dr.polygon(Q, fill=(34, 42, 58))
            for Q in Ps: dr.line(Q + [Q[0]], fill=(104, 122, 152), width=max(1, int(round(1.5 * QS))))
            self._c = (key, im)
        return self._c[1], (lambda lon, lat: self.px(lon, lat, lon0, lat0, breite))

def trap(u, a=0.2):
    """0..1 mit sanftem Anlauf und Auslauf, dazwischen gleichmaessig."""
    u = float(np.clip(u, 0, 1)); v = 1.0 / (1.0 - a)
    if u < a: return 0.5 * v * u * u / a
    if u > 1 - a: return 1.0 - 0.5 * v * (1 - u) ** 2 / a
    return 0.5 * v * a + v * (u - a)

def _haken(o, x, y, col, a, s=1.0):
    o.line([(x, y + 1 * s), (x + 7 * s, y + 9 * s), (x + 21 * s, y - 9 * s)], col, 3.6 * s, a)

class Szene:
    name = "k22"; DUR = A1 - A0; out = "k22_bilanz.mp4"

    def __init__(self):
        # Lichtung fuer die Oelberg-Szene (nur in dieser Szene; aus der Ferne nicht zu sehen): am Standort und in der Blickachse zum Tempel stehen keine Baeume,
        # ringsum bleiben einzelne Oelbaeume; die Feldmauern des Umlands fallen im Umkreis von 45 m weg (sie liefen sonst quer hinter den Koepfen durchs Bild)
        kis, kug, ter = stadt.kisten, stadt.kugeln, stadt.terrassen; P_ = np.array(OELBERG, float); weit = [False]
        def strecke(q, A, B):
            d = B - A; u = np.clip((q - A) @ d / (d @ d), 0, 1); return np.hypot(*(q - A - u[:, None] * d).T)
        def frei(cx, cy):
            q = np.stack([np.asarray(cx, float), np.asarray(cy, float)], 1)
            m = (strecke(q, P_ + (-8.0, 0.0), P_ + (17.0, 1.0)) > 8.5) & (strecke(q, P_ + (-48.0, -9.0), P_ + (-8.0, 0.0)) > 6.5)
            return m & (np.hypot(*(q - P_).T) > 45.0) if weit[0] else m
        def filt(fn):
            def neu(g_, cx, cy, *a_, **k_):
                if np.ndim(cx) == 0: return fn(g_, cx, cy, *a_, **k_) if frei([cx], [cy])[0] else None
                m = frei(cx, cy); f = lambda v: (np.asarray(v)[m] if np.ndim(v) >= 1 and len(v) == len(m) else v)
                return fn(g_, f(cx), f(cy), *[f(v) for v in a_], **k_)
            return neu
        def ter2(*a_, **k_):
            weit[0] = True
            try: return ter(*a_, **k_)
            finally: weit[0] = False
        stadt.kisten, stadt.kugeln, stadt.terrassen = filt(kis), filt(kug), ter2
        try: self.W = Wt = KG.Welt()
        finally: stadt.kisten, stadt.kugeln, stadt.terrassen = kis, kug, ter
        self.R = R = Wt.R; G = Wt.S.G; self.G = G
        gx, gy = stadt.GOLGATHA; gz = float(G.h(gx, gy)); self.gol = (gx, gy, max(761.0 - stadt.Z0, gz + 4.8) + 1.0)
        tx, ty = gx - 40.0, gy + 16.0; self.grab = (tx, ty, float(G.h(tx, ty)))
        kh = stadt.KAIPHAS_HOF; self.kh = (kh[0], kh[1], kh[2]); ks = stadt.KAIPHAS_SAAL; self.ks = (ks[0], ks[1], ks[2])
        pt = stadt.PALAST_TERRASSE; self.pal = (pt[0], pt[1], pt[2] if len(pt) > 2 else float(G.h(pt[0], pt[1])))
        def kreis(p, r, hoch=1.2):
            a = np.linspace(0, 2 * math.pi, 73)[:-1]; x = p[0] + r * np.cos(a); y = p[1] + r * np.sin(a); z = np.maximum(G.h(x, y), p[2]) + hoch
            return R.lines(np.stack([x, y, z], 1), closed=True)
        self.l_k = kreis((self.kh[0], self.kh[1], self.kh[2] + 9.0), 34.0); self.l_p = kreis((self.pal[0] - 30, self.pal[1], self.pal[2] + 12.0), 60.0)
        self.l_g = kreis((gx, gy, self.gol[2]), 20.0); self.l_t = kreis((tx, ty, self.grab[2] + 4.5), 13.0); self.l_t2 = kreis((tx, ty, self.grab[2] + 4.5), 19.0)
        g = self.grab
        self.keys1 = [(1625.2, (-300.0, -60.0, 50.0, 2100.0, 274.0, 56.0, 36.0)), (1628.0, (-430.0, -60.0, 60.0, 1200.0, 274.0, 42.0, 36.0)), (1631.6, (-470.0, -50.0, 60.0, 1150.0, 271.0, 43.0, 36.0)),
                      (1636.2, (g[0] + 70.0, g[1] - 25.0, g[2] + 2.0, 330.0, 289.0, 32.0, 36.0)), (1641.4, (g[0] + 40.0, g[1] - 12.0, g[2] + 2.0, 235.0, 292.0, 30.0, 36.0)),
                      (1646.2, (self.kh[0] + 20.0, self.kh[1] + 40.0, self.kh[2], 440.0, 297.0, 40.0, 36.0)), (1657.8, (self.kh[0] + 5.0, self.kh[1] + 30.0, self.kh[2], 350.0, 302.0, 42.0, 36.0))]
        self.keys2 = [(1669.4, (g[0] + 40.0, g[1] - 12.0, g[2] + 2.0, 235.0, 292.0, 30.0, 36.0)), (T_BERG[0], (g[0] + 58.0, g[1] - 15.5, g[2] + 2.0, 295.0, 291.0, 33.0, 36.0))]
        # Apg 1,8 als Szene (Rueckmeldung 6): der Auferstandene und die Elf auf dem Oelberg, Blick ueber das Kidrontal auf Tempel und Stadt
        ox, oy = OELBERG; hz = lambda x, y: float(max(np.asarray(stadt.weg_h(G, np.array([x]), np.array([y])), float)[0], G.h(x, y))); oz = hz(ox, oy); self.berg = (ox, oy, oz); self.k_berg = (ox + 0.9, oy + 1.9, oz + 0.7, 11.63, 266.0, 19.0, 40.0)   # Kamera 5,3 m ueber seinen Fuessen, 12 m entfernt: Blick leicht von oben ueber die Schultern der Elf
        lo, hi = np.array((0.26, -0.26, 0.96)), np.array((0.47, -0.30, 1.38))
        self.m_jb = [R.mesh(KG.jesus_figur(nod=0.03, reach=((0.30, 0.30, 1.04), tuple(lo + (hi - lo) * u)))) for u in np.linspace(0, 1, 40)]   # die Rechte hebt sich beim ersten Wort
        r_ = np.random.default_rng(8); self.elf = []; kl = ((0.50, 0.55, 0.66), (0.42, 0.48, 0.60), (0.56, 0.58, 0.64), (0.46, 0.52, 0.62), (0.60, 0.62, 0.68)); mt = ((0.28, 0.36, 0.56), (0.30, 0.40, 0.60), None, (0.24, 0.32, 0.50), None)
        g_ = Geo(); g_.sphere((0, 0, 0), 1.0, (0.0, 0.0, 0.0), 0.0, 20, 6); self.m_fleck = R.mesh(g_); self.flecke = [innen.place(ox, oy, oz + 0.09, math.radians(120.0)) @ innen.tr(0.55, 0, 0) @ innen.sc(0.85, 0.34, 0.015)]
        # lockerer Kreis um ihn, zur Kamera hin offen (Winkel: 0 = zur Kamera/Osten): die Naeheren im Halbprofil, die hinter ihm von vorn; er spricht zu denen rechts vorn
        self.jw = math.radians(70.0)   # Rueckmeldung 7: er steht der Gruppe ZUGEWANDT (Halbkreis vor ihm), nicht im Kreis mit Blick in die Luecke
        for i, (w, rr) in enumerate(((2, 3.4), (58, 3.1), (30, 3.3), (44, 4.5), (16, 4.5), (72, 4.4), (86, 3.2), (100, 4.5), (114, 3.3), (82, 3.1), (140, 3.5))):
            w = math.radians(w + r_.uniform(-2, 2)); rr += r_.uniform(-0.12, 0.12); x, y = ox + rr * math.cos(w), oy + rr * math.sin(w); self.flecke.append(innen.place(x, y, hz(x, y) + 0.09, math.radians(120.0)) @ innen.tr(0.55, 0, 0) @ innen.sc(0.85, 0.34, 0.015))
            f = petrus(nod=-0.04) if i == 1 else johannes(nod=-0.04) if i == 9 else KG.gewandfigur(1.62 + 0.14 * r_.random(), kl[i % 5], bart=tuple(c * (0.7 + 0.6 * r_.random()) for c in (0.24, 0.19, 0.15)), mantel=mt[i % 5], sandalen=(0.30, 0.2, 0.13), nod=-0.05 + 0.04 * r_.random(), turn=r_.uniform(-0.15, 0.15))
            self.elf.append((R.mesh(f), innen.place(x, y, hz(x, y), w + math.pi + r_.uniform(-0.12, 0.12))))
        # Kulissen: die beiden Rueckblick-Lupen, Rom, der Garten
        self.hof = Hof(R); self.NP = Hof.NP
        gs, self.sfl = _saal(); self.m_saal = R.mesh(gs); self.m_ps = [R.mesh(_petrus_saal(i, self.NP)) for i in range(self.NP)]
        self.m_rom = R.mesh(_rom()); self.garten = Garten(R)
        self.karte = Wt.karte; self._kb = {}; self._k21 = types.SimpleNamespace(karte=Wt.karte, _karten={}, medaillon=lambda: None); self.welt = Wk = Weltkarte()
        self.leser = (float(Wk.lo[int(np.argmin((Wk.lo - 9.0) ** 2 + (Wk.la - 49.0) ** 2))]), float(Wk.la[int(np.argmin((Wk.lo - 9.0) ** 2 + (Wk.la - 49.0) ** 2))]))   # EIN Punkt der Karte (beliebig gewaehlt)

    # ------------------------------------------------------------------------------------------------ Kamera, Licht
    def kamera(self, ta):
        if ta < 1663.0: return KG.fahrt(self.keys1, ta)
        if ta <= T_BERG[0]: return KG.fahrt(self.keys2, ta)
        # EIN Flug rueckwaerts (Blick bleibt nach Westen): vom Grab ueber Stadt und Tempel auf den Oelberg; dort steht die Kamera fast still (ganz langsam naeher)
        a = np.array(self.keys2[-1][1], float); b = np.array(self.k_berg, float); u = ramp(ta, *T_BERG); u = u * u * u * (u * (6 * u - 15) + 10)
        v = a + (b - a) * u; v[:3] = a[:3] + (b[:3] - a[:3]) * (1 - (1 - u) ** 3)                          # der Zielpunkt ist frueh am Ort, der Abstand schrumpft danach: die Kamera naehert sich stetig von Osten (fliegt nicht ueber die Gruppe hinweg)
        v[3] = math.exp(math.log(a[3]) + (math.log(b[3]) - math.log(a[3])) * u + 1.5 * (4 * u * (1 - u)) ** 2) * (1.0 - 0.04 * ramp(ta, T_BERG[1], 1687.0) ** 2)
        v[2] += 30.0 * (4 * u * (1 - u)) ** 2; return drei.Cam(v[:3], v[3], v[4], v[5], v[6])

    # ------------------------------------------------------------------------------------------------ die Lupen
    def lupe_saal(self, ta):
        R = self.R; env, li = dict(R.env), list(R.lights); f1, f2 = self.sfl
        m = self.m_ps[int((ta * 0.75) % 1.0 * self.NP) % self.NP]; M = innen.place(SP[0], SP[1], 0.0, math.atan2(SK[1] - SP[1], SK[0] - SP[0]))
        lc = drei.Cam((6.7, 4.1, 1.30), 10.2 - 0.5 * ramp(ta, 1652.0, 1657.5), 318.0 + 3.0 * ramp(ta, 1652.0, 1657.5), 12.0, 30.0)
        R.lights = [innen.oellicht(f1, ta, 0.9, 8.0, nr=0), innen.oellicht(f2, ta, 0.7, 8.0, nr=1)]; R.shadow(R.lights[0][0], [self.m_saal, (m, M)], soft=0.07)
        R.env = dict(sunDir=(0.30, -0.75, 0.60), sunCol=(0.62, 0.58, 0.52), skyCol=(0.36, 0.36, 0.38), gndCol=(0.16, 0.14, 0.12), stars=0.0, fogCol=(0.62, 0.70, 0.82), zenith=(0.36, 0.52, 0.80))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_saal); R.draw(m, M=M)
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.env, R.lights = env, li; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def lupe_rom(self, ta):
        u = ramp(ta, *T_HIN); lc = drei.Cam((1.2, 1.6, 4.0), 20.5 - 1.5 * u, 13.0 + 2.0 * u, -6.0, 34.0)      # mittlere Distanz, Blick schraeg die spina entlang: der Obelisk steht ganz im Bild
        env = dict(sunDir=(-0.50, -0.62, 0.60), sunCol=(0.28, 0.24, 0.20), skyCol=(0.52, 0.56, 0.66), gndCol=(0.34, 0.30, 0.24), stars=0.0, fogCol=(0.90, 0.84, 0.76), zenith=(0.40, 0.56, 0.82))
        a = _aussen(self.R, lc, [self.m_rom], (-52.0, -64.0, 50.0), (1.0, 0.86, 0.68), env, fog=0.0011); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    # ------------------------------------------------------------------------------------------------ Karten
    def _karte(self, o, lon, lat, br, ka):
        key = (round(lon, 3), round(lat, 3), round(br, 3))
        if key not in self._kb: self._kb = {key: self.karte.bild(lon, lat, br)}
        im, px = self._kb[key]; im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True; return px

    def karte_anfang(self, o, ta, ka):
        """Anschluss an k21: dessen Schlussbild (Landkarte mit Kreis), die Beschriftung geht, die Karte zoomt auf Jerusalem, dann Ueberblendung."""
        f = ramp(ta, 1624.2, 1624.9); u = ease(ramp(ta, 1624.5, 1626.3))
        if f <= 0: K21.Szene.land(self._k21, o, K21.A1, ka); return
        br = math.exp(math.log(K_21_22[2]) + (math.log(1.1) - math.log(K_21_22[2])) * u); lon = K_21_22[0] + (J[0] - K_21_22[0]) * u ** 0.7; lat = K_21_22[1] + (J[1] - K_21_22[1]) * u ** 0.7
        px = self._karte(o, lon, lat, br, ka); q = px(*J); o.dot(q, 5.5, BLAU_T, ka); o.text((q[0] + 16, q[1] + 6), "JERUSALEM", "Inter-Bold.otf", 26, TEXT, ka, "l", 3.0)
        if f < 1: K21.Szene.land(self._k21, o, K21.A1, ka * (1 - f))

    def karte_rom(self, o, ta, ka, L):
        """Fruehe Ueberlieferung: Petrus stirbt in Rom (Lupe: Kreuz kopfunter). Danach zwei kurze Saetze NACHEINANDER. Blau = die Juenger."""
        px = self._karte(o, 23.6, 36.9, 35.0 - 1.0 * ramp(ta, *T_ROM), ka)
        q = px(*J); o.dot(q, 6, BLAU_T, ka); o.text((q[0] + 16, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, TEXT, ka, "l", 2.5)
        P = KG.glatt([px(*p) for p in [J, (33.5, 32.4), (24.5, 34.3), (16.5, 36.6), (15.2, 38.6), ROM]])
        KG.strich(o, P, ease(ramp(ta, 1657.9, 1659.5)), BLAU_T, 3.4, ka, luecke=7)
        r_ = px(*ROM); a = ka * ramp(ta, 1659.3, 1659.8); o.dot(r_, 8, BLAU_T, a); o.text((r_[0] + 20, r_[1] - 26), "ROME", "Inter-Bold.otf", 40, TEXT, a, "l", 5.0)
        if L is not None:
            KG.lupe(o, L, (1190, 400), 250, r_, 1.0, BLAU_T, "CRUCIFIED HEAD DOWN  ·  EARLY TRADITION", "1 Clement 5 (death in Rome)  ·  Acts of Peter 37  ·  Origen in Eusebius, Hist. eccl. 3.1", seite="u",
                    ein=ka * ramp(ta, T_HIN[0], T_HIN[0] + 0.9) * (1 - ramp(ta, T_HIN[1] - 0.6, T_HIN[1])))
        # "People die for all sorts of things they believe to be true" 1662,6 | "but hardly anyone dies for something he knows he made up himself" 1666,0
        for (s_, col, a_) in (("MANY DIE FOR WHAT THEY BELIEVE TO BE TRUE", TEXT, pulse(ta, 1662.7, 1665.8, 0.4, 0.35)), ("HARDLY ANYONE DIES FOR WHAT HE MADE UP HIMSELF", AMBER, pulse(ta, 1666.0, 1669.5, 0.4, 0.5))):
            a_ *= ka
            if a_ > 0:
                w = drei.font("Inter-Bold.otf", 42).getlength(s_) / drei.QS + 1.5 * (len(s_) - 1) + 90
                o.plate((960 - w / 2, 944, 960 + w / 2, 1036), 0.9 * a_); o.text((960, 964), s_, "Inter-Bold.otf", 42, col, a_, "m", 1.5, shadow=False)

    def _zitat(self, o, ta, a):
        if a <= 0: return
        bx0, by0, bx1, by1 = 250, 846, 1670, 1040; o.plate((bx0, by0, bx1, by1), min(1.0, 1.05 * a)); QS = drei.QS; f1 = drei.font("Inter-Bold.otf", 30); x = bx0 + 34; y = by0 + 28
        for (tz, s) in ZITAT:
            wd = f1.getlength(s) / QS
            if x + wd > bx1 - 30: x = bx0 + 34; y += 44
            aw = ramp(ta, tz, tz + 0.3); o.text((x, y), s, "Inter-Bold.otf", 30, BLAU_T if ta < tz + 1.2 else TEXT, a * (0.13 + 0.87 * aw), "l", 0.0, shadow=False); x += wd + 11
        o.text((bx0 + 34, by1 - 36), "ACTS 1:8", "Inter-Bold.otf", 16, TEXT_DIM, a, "l", 2.0, shadow=False)

    def karte_apg(self, o, ta, ka):
        """Der Satz waechst auf der Karte mit: Jerusalem – Judaea – Samarien – (Zoom) das Mittelmeer mit den Orten der ersten Gemeinden."""
        u = ease(ramp(ta, 1688.4, 1691.6)); br = math.exp(math.log(5.4) + (math.log(48.5) - math.log(5.4)) * u) * (1.0 + 0.03 * ramp(ta, 1691.6, T_ZOOM[0]))
        lon = J[0] + (21.3 - J[0]) * u ** 1.5; lat = 31.55 + (36.2 - 31.55) * u ** 1.5; px = self._karte(o, lon, lat, br, ka); k = 1.0 - ramp(u, 0.25, 0.7)
        q = px(*J); grad = abs(px(J[0], J[1] + 1.0)[1] - q[1])                                        # Bildpunkte je Breitengrad
        def ring(lo, la, km, col, a, w=2.6):
            if a <= 0.004: return
            c = px(lo, la); r = km / 111.0 * grad; n = 72; o.line([(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)], col, w, a)
        aj = ka * ramp(ta, 1685.3, 1685.7); o.dot(q, 7, BLAU_T, aj); o.text((q[0] + 18, q[1] - 34), "JERUSALEM", "Inter-Bold.otf", 30, TEXT, aj * (0.35 + 0.65 * k), "l", 2.5)
        ring(J[0], J[1], 6.0 + 10.0 * ease(ramp(ta, 1685.3, 1686.3)), BLAU_T, aj * k)
        a1 = ka * ramp(ta, 1686.5, 1686.9) * k; ring(35.02, 31.52, 46.0, BLAU_T, a1); c = px(35.02, 31.52); o.text((c[0] - 30, c[1] + 70), "JUDEA", "Inter-Bold.otf", 30, BLAU_T, a1, "m", 6.0)
        a2 = ka * ramp(ta, 1687.5, 1687.9) * k; ring(35.22, 32.28, 34.0, BLAU_T, a2); c = px(35.22, 32.28); o.text((c[0] + 96, c[1] - 78), "SAMARIA", "Inter-Bold.otf", 30, BLAU_T, a2, "l", 6.0)
        aw = ka * pulse(ta, 1688.6, 1691.4, 0.3, 0.8); ring(J[0], J[1], 90.0 + 3600.0 * ease(ramp(ta, 1688.6, 1691.4)) ** 1.6, BLAU_T, aw * 0.9, 3.2)   # "to the ends of the earth"
        # die Orte der ersten Gemeinden (Apostelgeschichte, Briefe)
        D = np.array([math.hypot((a - J[0]) * 0.85, b - J[1]) for a, b in ORTE]); reich = 30.0 * ease(ramp(ta, 1690.4, 1693.6))
        for (a, b), d in zip(ORTE[1:], D[1:]):
            an = ka * (1 - k) * ramp(reich, d, d + 1.2)
            if an > 0: c = px(a, b); o.dot(c, 14, BLAU_T, an * 0.22); o.dot(c, 6.5, BLAU_T, an)
        am = ka * ramp(ta, 1691.2, 1691.8)
        if am > 0:
            r_ = px(*ROM); o.text((r_[0] - 16, r_[1] - 34), "ROME", "Inter-Bold.otf", 24, TEXT, am, "r", 3.0)
            c = px(19.0, 34.6); o.text((c[0], c[1]), "R O M A N   E M P I R E", "Inter-Bold.otf", 30, TEXT_DIM, ka * ramp(ta, 1693.3, 1693.8), "m", 5.0)
            KG.tafel(o, "A FEW THOUSAND", "estimate  ·  places named in Acts and the letters", am, farbe=BLAU_T)
        self._zitat(o, ta, ka * ramp(ta, 1679.3, 1679.8) * (1 - ramp(ta, 1690.2, 1690.9)))

    def welt_ansicht(self, ta):
        """(lon, lat, Breite) der Weltkarte: STETIG vom Mittelmeer auf die ganze Erde (T_ZOOM), spaeter auf den EINEN Punkt (T_LESER)."""
        u = trap((ta - T_ZOOM[0]) / (T_ZOOM[1] - T_ZOOM[0])); w = ease(ramp(u, 0.15, 1.0))
        br = math.exp(math.log(BR_M) + (math.log(BR_W) - math.log(BR_M)) * u); lon = 21.3 + (12.0 - 21.3) * w; lat = 36.2 + (12.0 - 36.2) * w
        v = ease(ramp(ta, *T_LESER))
        if v > 0:
            b2 = math.exp(math.log(BR_W) + (math.log(100.0) - math.log(BR_W)) * v); q = (BR_W - b2) / (BR_W - 100.0); lon += (self.leser[0] - lon) * q; lat += (self.leser[1] - lat) * q; br = b2
        return lon, lat, br, u

    def karte_welt(self, o, ta, ka):
        """"Now put it next to today's map": dieselbe Karte faehrt stetig zurueck, bis die ganze Erde im Bild ist; ab "2.3 billion" breiten sich
        die blauen Punkte von Jerusalem bis an die Enden der Erde aus. Dann: das Grab bleibt offen – und die Karte zoomt auf EINEN Punkt."""
        Wk = self.welt; QS = drei.QS; lon, lat, br, u = self.welt_ansicht(ta); im, px = Wk.bild(lon, lat, br)
        im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        fa = 1.0 - ramp(ta, T_ZOOM[0], T_ZOOM[0] + 0.9)
        if fa > 0: self._karte(o, lon, lat, br * Wk.C / math.cos(math.radians(lat)), ka * fa)             # die feinere Mittelmeerkarte blendet aus (gleiche Abbildung)
        lay = o._layer(); d = ImageDraw.Draw(lay); gz = 1.0 - 0.55 * u
        for (a, b) in ORTE[1:]:
            x, y = px(a, b); x *= QS; y *= QS; r2 = 14 * gz * QS; r1 = 6.5 * gz * QS
            d.ellipse((x - r2, y - r2, x + r2, y + r2), fill=(*BLAU_T, int(56 * ka))); d.ellipse((x - r1, y - r1, x + r1, y + r1), fill=(*BLAU_T, int(255 * ka)))
        reich = 205.0 * ease(ramp(ta, 1700.4, 1704.4)); n = int(np.searchsorted(Wk.dist, reich))
        if n > 0:
            X, Y = px(Wk.lo[:n], Wk.la[:n]); zl = 1.0 + 1.3 * ease(ramp(ta, *T_LESER))
            for x, y, di, g in zip(X * QS, Y * QS, Wk.dist[:n], Wk.gr[:n]):
                if not (-20 < x < drei.W * QS + 20 and -20 < y < drei.H * QS + 20): continue
                neu = float(np.clip(1.0 - (reich - di) / 26.0, 0, 1)); rr = (2.4 + 2.2 * neu) * g * QS * zl
                d.ellipse((x - rr * 2.2, y - rr * 2.2, x + rr * 2.2, y + rr * 2.2), fill=(70, 130, 255, int(30 * ka))); d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=(int(120 + 110 * neu), int(180 + 60 * neu), 255, int(235 * ka)))
        o.im.alpha_composite(lay)
        q = px(*J); aj = ka * ramp(ta, 1698.2, 1698.6) * (1 - ramp(ta, 1700.6, 1701.2)); ag = ka * pulse(ta, 1705.3, 1707.3, 0.4, 0.5)
        o.dot(q, 13, BLAU_T, max(aj, ag) * 0.25); o.dot(q, 5, TEXT, max(ka * ramp(ta, 1698.2, 1698.6) * (1 - ramp(ta, 1707.3, 1708.0)), 0))
        o.text((q[0] + 18, q[1] - 40), "JERUSALEM", "Inter-Bold.otf", 26, TEXT, aj, "l", 2.0); o.text((q[0] + 18, q[1] - 6), "JUDEA", "Inter-Bold.otf", 22, BLAU_T, aj * ramp(ta, 1699.3, 1699.7), "l", 3.0)
        if ag > 0:                                                                                          # "that doesn't prove what happened in that tomb" 1705,3
            p = 0.5 + 0.5 * math.sin((ta - 1705.3) * 2.4); n_ = 48; rr = 17 + 5 * p
            o.line([(q[0] + rr * math.cos(2 * math.pi * i / n_), q[1] + rr * math.sin(2 * math.pi * i / n_)) for i in range(n_ + 1)], TEXT, 3.0, ag)
            o.plate((q[0] + 34, q[1] - 30, q[0] + 356, q[1] + 30), 0.9 * ag); o.text((q[0] + 52, q[1] - 17), "THE TOMB  ·  STILL OPEN", "Inter-Bold.otf", 24, TEXT, ag, "l", 1.5, shadow=False)
        # (kein Kreis am Zielpunkt des Zooms – Rueckmeldung 6: einfach hineinzoomen und in den Garten ueberblenden)
        KG.tafel(o, "TODAY", None, ka * pulse(ta, 1696.5, 1700.6, 0.4, 0.3), farbe=TEXT)
        az = ka * ramp(ta, 1700.9, 1701.3) * (1 - ramp(ta, 1706.8, 1707.4))
        if az > 0:
            w = 2.3e9 * ease(ramp(ta, 1700.9, 1702.7)); s = "≈ 2.3 BILLION" if w >= 2.295e9 else ("%.1f BILLION" % (w / 1e9) if w >= 1e9 else "%d MILLION" % (int(w / 1e7) * 10))
            KG.tafel(o, s, "Christians today  ·  estimate: Pew Research Center", az, farbe=BLAU_T, breite=600, gross=52)
        o.text((1824, 1040), "DOTS SCHEMATIC, NOT A STATISTIC  ·  TODAY'S COASTLINES", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.9 * (1 - ramp(ta, 1706.8, 1707.4)), "r", 1.2)

    # ------------------------------------------------------------------------------------------------ Bilanz-Tafel
    def bilanz(self, o, ta):
        a = pulse(ta, 1626.0, 1641.5, 0.5, 0.5)
        if a <= 0: return
        Z = [(1627.0, "THE HIGH PRIEST", "Caiaphas  ·  Josephus, Ant. 18.35, 18.95", AMBER, "DOCUMENTED"),
             (1628.6, "THE GOVERNOR", "Pontius Pilate  ·  Tacitus  ·  Josephus  ·  Caesarea inscription", RED, "DOCUMENTED"),
             (1629.9, "THE CROSS", "Tacitus, Ann. 15.44  ·  Josephus, Ant. 18.63–64  ·  gospels", BLAU_T, "DOCUMENTED"),
             (1634.4, "THE TOMB", "what happened in it  ·  reported by the gospels only", TEXT, "OPEN")]
        x0, y0, x1 = 1216, 150, 1852; h5 = ramp(ta, 1636.5, 1637.0)
        hh = 22 + 92 * sum(ease(ramp(ta, z[0] - 0.05, z[0] + 0.3)) for z in Z) + 52 * ease(h5)
        if hh < 40: return
        o.plate((x0, y0, x1, y0 + hh + 14), 0.88 * a); y = y0 + 26                                        # (Kopfzeile entfaellt – Rueckmeldung 5)
        for (tz, titel, unter, col, status) in Z:
            az = a * ramp(ta, tz, tz + 0.3)
            if az <= 0: break
            if status == "OPEN": o.dot((x0 + 42, y + 18), 11, PLATTE, az, outline=TEXT)
            else: _haken(o, x0 + 31, y + 18, GRUEN, az)
            o.text((x0 + 72, y), titel, "Inter-Bold.otf", 27, col, az, "l", 1.5, shadow=False); o.text((x1 - 28, y + 6), status, "Inter-Bold.otf", 15, GRUEN if status != "OPEN" else TEXT, az, "r", 2.5, shadow=False)
            o.text((x0 + 72, y + 42), unter, "Inter-Medium.otf", 18, TEXT_DIM, az, "l", 0.4, shadow=False); y += 92
        a5 = a * h5
        if a5 > 0:
            o.text((x0 + 72, y - 6), "CANNOT BE PROVEN", "Inter-Bold.otf", 19, TEXT, a5, "l", 2.0, shadow=False)
            o.text((x0 + 322, y - 6), "·  CANNOT BE DISPROVEN", "Inter-Bold.otf", 19, TEXT, a * ramp(ta, 1639.7, 1640.1), "l", 2.0, shadow=False)

    # ------------------------------------------------------------------------------------------------ Stadtbild
    def stadtbild(self, ta, t, cam):
        R = self.R; Wt = self.W
        kr = ramp(ta, T_ROM[0], T_ROM[0] + 0.7) * (1 - ramp(ta, T_ROM[1], T_ROM[1] + 0.8)); kp = ramp(ta, T_APG, T_APG + 0.8); km = 1 - ramp(ta, 1625.5, 1626.7)
        voll = max(kr, kp, km) >= 0.999
        aL1 = ramp(ta, 1646.3, 1647.2) * (1 - ramp(ta, 1656.7, 1657.4)); aL2 = ramp(ta, 1652.2, 1653.1) * (1 - ramp(ta, 1656.7, 1657.4)); L1 = L2 = L3 = None
        if aL1 > 0 and not voll: L1 = self.hof.bild(ta, ramp(ta, 1646.0, 1657.5))
        if aL2 > 0 and not voll: L2 = self.lupe_saal(ta)
        if kr > 0 and T_HIN[0] <= ta <= T_HIN[1]: L3 = self.lupe_rom(ta)
        if not voll:
            hell = Wt.bild(cam, t, sonne=SONNE_A, himmel_=True, wege=1.0 - ramp(ta, T_BERG[0] + 0.3, T_BERG[0] + 2.0)); hell(1.0)   # auf dem Oelberg keine Klotz-Pilger auf dem Weg
            def kreis(ln, col, a, w=3.0):
                if a > 0.004: R.line(ln, col, w, a, emis=2.2, depth="vorn", vor=0.01)
            ab = pulse(ta, 1626.0, 1641.5, 0.5, 0.5)
            kreis(self.l_k, AMBER, max(ab * ramp(ta, 1627.0, 1627.4), pulse(ta, 1645.2, 1657.4, 0.5, 0.5)))
            kreis(self.l_p, RED, ab * ramp(ta, 1628.6, 1629.0)); kreis(self.l_g, BLAU_T, max(ab * ramp(ta, 1629.9, 1630.3), 0.6 * pulse(ta, 1669.6, 1675.2, 0.4, 0.5)))
            at = max(pulse(ta, 1632.2, 1643.0, 0.5, 0.6), pulse(ta, 1669.6, 1675.4, 0.3, 0.6)); p = 0.5 + 0.5 * math.sin((ta - 1632.0) * 2.4)
            kreis(self.l_t, TEXT, at * (0.75 + 0.25 * p), 3.6); kreis(self.l_t2, TEXT, at * 0.45 * (1 - p), 2.2)
            if T_BERG[0] + 1.5 < ta:                                                                       # die Zwoelf auf dem Oelberg (echte Figuren)
                hell(1.0); k = int(round(39 * ease(ramp(ta, 1679.2, 1680.6))))
                for M_ in self.flecke: R.draw(self.m_fleck, M=M_, alpha=0.34, lit=0.0, depth_write=False)                 # einfache Bodenschatten (Sonne aus Suedsuedost)
                R.draw(self.m_jb[k], M=innen.place(*self.berg, self.jw))
                for (m_, M_) in self.elf: R.draw(m_, M=M_)
            Wt.schluss(cam, t, 0.42)
        else: R.begin(cam, fog=0.00016)
        o = Overlay(cam); ab = pulse(ta, 1626.0, 1641.5, 0.5, 0.5); nah = ramp(ta, 1631.0, 1631.7)
        if not voll:
            KG.schild(o, (self.kh[0], self.kh[1], self.kh[2] + 12), "CAIAPHAS", ab * ramp(ta, 1627.0, 1627.4) * (1 - nah), dx=70, dy=70, size=26, fill=AMBER, sub="site assumed")
            KG.schild(o, (self.pal[0] - 30, self.pal[1], self.pal[2] + 14), "PILATE", ab * ramp(ta, 1628.6, 1629.0) * (1 - nah), dx=80, dy=60, size=26, fill=RED)
            KG.schild(o, self.gol, "THE CROSS", ab * ramp(ta, 1629.9, 1630.3), dx=20, dy=110, size=26, fill=BLAU_T)
            gt = (self.grab[0], self.grab[1], self.grab[2] + 5.0)
            KG.schild(o, gt, "THE TOMB", pulse(ta, 1634.4, 1641.6, 0.4, 0.4), dx=90, dy=-80, size=30, fill=TEXT)
            self.bilanz(o, ta)
            # Petrus: zwei Rueckblicke – nur BEFORE / AFTER und je das Zitat mit Stelle (Rueckmeldung 5)
            for (L, aL, mx, anker, titel, zitat, stelle, tz) in ((L1, aL1, 500, self.kh, "BEFORE", "“I DO NOT KNOW THIS MAN.”", "Mark 14:71", 1648.6), (L2, aL2, 1420, self.ks, "AFTER", "“WE CANNOT STOP SPEAKING.”", "Acts 4:20", 1655.3)):
                if L is None: continue
                KG.lupe(o, L, (mx, 420), 262, cam.px((anker[0], anker[1], anker[2] + 2))[:2], 1.0, BLAU_T, titel, None, seite="u", ein=aL); az = aL * ramp(ta, tz, tz + 0.4)
                o.plate((mx - 240, 770, mx + 240, 862), 0.88 * az); o.text((mx, 784), zitat, "Inter-Bold.otf", 27, TEXT, az, "m", 1.5, shadow=False); o.text((mx, 826), stelle, "Inter-Medium.otf", 20, TEXT_DIM, az, "m", 1.0, shadow=False)
            # die Erklaerung der Bibel – als Glaubensaussage gekennzeichnet
            KG.tafel(o, "THE BIBLE'S OWN EXPLANATION", "1 Corinthians 15:4–5  ·  Luke 24:34", pulse(ta, 1671.0, 1677.2, 0.4, 0.5), farbe=BLAU_T)
            ao = pulse(ta, 1677.9, T_APG + 0.2, 0.5, 0.5)                                                  # Ortsangabe oben links (unten steht das Zitat)
            if ao > 0.004: o.plate((70, 64, 510, 162), 0.85 * ao); o.text((96, 78), "MOUNT OF OLIVES", "Inter-Bold.otf", 32, BLAU_T, ao, "l", 1.5, shadow=False); o.text((98, 124), "Acts 1:4–12  ·  exact spot not recorded", "Inter-Medium.otf", 21, TEXT, ao, "l", 0.8, shadow=False)
            self._zitat(o, ta, ramp(ta, 1679.3, 1679.8) * (1 - kp))
            KG.schild(o, gt, "THE TOMB", pulse(ta, 1670.4, 1674.9, 0.4, 0.5), dx=90, dy=-80, size=28, fill=TEXT, sub="belief  ·  not a finding")
        if km > 0: self.karte_anfang(o, ta, km)
        if kr > 0: self.karte_rom(o, ta, kr, L3)
        if kp > 0: (self.karte_apg if ta < T_ZOOM[0] else self.karte_welt)(o, ta, kp)
        return o

    def frame(self, t):
        R = self.R; ta = A0 + t; b = ease(ramp(ta, *T_BLENDE)); A = None       # keine Auf-/Abblende: k21 endet auf K_21_22; k23 beginnt im Garten (Garten.cam)
        if b < 1.0:
            o = self.stadtbild(ta, t, self.kamera(ta)); A = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)
            if b <= 0: return A
        B = self.garten.bild(ta)
        if A is None: return B
        return (A.astype(np.float32) * (1 - b) + B.astype(np.float32) * b + 0.5).astype(np.uint8)

if __name__ == "__main__": run(Szene())
