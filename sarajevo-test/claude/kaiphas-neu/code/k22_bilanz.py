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
mit (Jerusalem, Judaea, Samarien, Mittelmeer) – Weltkarte heute, Zaehler 2,3 Mrd. – das Grab (Abendlicht) – Ueberblendung auf K_22_23.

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
- K_22_23 ist wie vorgegeben uebernommen (Azimut 82 = Blick nach OSTEN: die Kamera steht westlich der Stadt, die Abendsonne im Ruecken).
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
K_22_23 = (0.0, 0.0, 40.0, 1300.0, 82.0, 26.0, 36.0)       # Schluss: k23 beginnt genau hier, Sonne (255, 22)
SONNE_A, SONNE_E = (150.0, 50.0), (255.0, 22.0)
BLAU_T = KG.BLAU_T; GRUEN = (120, 210, 150); PLATTE = (10, 15, 25)
T_ROM = (1657.3, 1669.5)       # Karte Jerusalem–Rom: "according to early tradition" 1657,6 … "made up himself" –1669,6
T_APG = (1678.9, 1696.2)       # Karte Apg 1,8: "you will receive power" 1679,6 … "whole Roman Empire" –1695,8
T_WELT = (1696.2, 1705.0)      # Weltkarte: "now put it next to today's map" 1696,1 … "to the ends of the earth" –1704,6
T_BLENDE = (1710.4, 1711.4)    # Ueberblendung Grab -> Schlusstotale (zwischen zwei Saetzen)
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

# ---------------------------------------------------------------------------------------------------- Weltkarte
class Weltkarte:
    """Weltkarte im Stil der Landkarte (dunkel, helle Kueste), abstandstreue Zylinderkarte. punkte(): blaue Punktefelder, SCHEMATISCH gewichtet."""
    LON0, LAT0, BREITE = 12.0, 14.0, 356.0
    def __init__(self):
        d = json.load(open(os.path.join(drei.ROOT, "data", "karte-welt.json"))); land = [np.array(r, float) for r in d["land"]]
        W, H, QS = drei.W, drei.H, drei.QS; self.k = k = W * QS / self.BREITE
        def P(A): return np.stack([(((A[:, 0] - self.LON0 + 180.0) % 360.0) - 180.0) * k + W * QS / 2, (self.LAT0 - A[:, 1]) * k + H * QS / 2], 1)
        im = Image.new("RGB", (W * QS, H * QS), (9, 14, 25)); dr = ImageDraw.Draw(im); kueste = (104, 122, 152)
        ms = 4; mk = Image.new("L", (360 * ms, 180 * ms), 0); dm = ImageDraw.Draw(mk)
        for A in land:
            if A[:, 1].max() < -60: continue                                                     # ohne Antarktis
            rel = np.degrees(np.unwrap(np.radians(A[:, 0] - self.LON0))); rel -= 360.0 * round(float(rel.mean()) / 360.0)      # Ringe ueber den Kartenrand: beidseitig zeichnen
            for ver in (-360.0, 0.0, 360.0):
                Q = np.stack([(rel + ver) * k + W * QS / 2, (self.LAT0 - A[:, 1]) * k + H * QS / 2], 1)
                if Q[:, 0].max() < 0 or Q[:, 0].min() > W * QS: continue
                dr.polygon([tuple(q) for q in Q], fill=(34, 42, 58)); dr.line([tuple(q) for q in Q] + [tuple(Q[0])], fill=kueste, width=max(1, int(1.2 * QS)))
            if A[:, 0].max() - A[:, 0].min() < 300: dm.polygon([((a + 180) * ms, (90 - b) * ms) for a, b in A], fill=255)
        self.im = im; M = np.asarray(mk) > 0
        # Gewichte je Weltregion (grob, schematisch): Kasten (lon0, lon1, lat0, lat1, Gewicht)
        K = [(-128, -62, 24, 54, 1.0), (-118, -34, -42, 24, 1.5), (-10, 40, 36, 66, 1.5), (40, 140, 50, 66, 0.30), (-17, 48, -35, 9, 1.5), (30, 48, 3, 16, 1.0), (117, 127, 5, 19, 2.2),
             (112, 154, -40, -11, 0.30), (166, 179, -47, -34, 0.5), (125, 130, 34, 39, 1.2), (95, 141, -10, 5, 0.30), (68, 90, 8, 22, 0.14), (100, 122, 22, 40, 0.10), (24, 37, 22, 32, 0.12), (140, 151, -10, -2, 1.2)]
        lon = (np.arange(360 * ms) + 0.5) / ms - 180; lat = 90 - (np.arange(180 * ms) + 0.5) / ms; LO, LA = np.meshgrid(lon, lat); G = np.full(M.shape, 0.02)
        for (a0, a1, b0, b1, g_) in K: G = np.where((LO >= a0) & (LO <= a1) & (LA >= b0) & (LA <= b1), np.maximum(G, g_), G)
        G = G * M * np.cos(np.radians(LA)); G[LA < -56] = 0; p = (G / G.sum()).ravel(); r = np.random.default_rng(22); n = 1700
        idx = r.choice(p.size, n, replace=False, p=p); lo = LO.ravel()[idx] + r.uniform(-0.12, 0.12, n); la = LA.ravel()[idx] + r.uniform(-0.12, 0.12, n)
        dl = np.radians(lo - J[0]); a_, b_ = np.radians(la), math.radians(J[1])
        dist = np.degrees(np.arccos(np.clip(np.sin(a_) * math.sin(b_) + np.cos(a_) * math.cos(b_) * np.cos(dl), -1, 1)))                 # Grossbogen ab Jerusalem (Grad)
        self.dist = dist + r.uniform(0, 14, n); o = np.argsort(self.dist); self.dist = self.dist[o]; self.xy = np.array([self.px(a, b) for a, b in zip(lo[o], la[o])]); self.gr = r.uniform(0.8, 1.25, n)
    def px(self, lon, lat):
        W, H, QS = drei.W, drei.H, drei.QS; return (((((lon - self.LON0 + 180.0) % 360.0) - 180.0) * self.k + W * QS / 2) / QS, ((self.LAT0 - lat) * self.k + H * QS / 2) / QS)
    def bild(self, reich):
        """Karte mit allen Punkten, die naeher als `reich` Grad an Jerusalem liegen (frisch entzuendete heller)."""
        QS = drei.QS; im = self.im.copy()
        if reich > 0:
            d = ImageDraw.Draw(im, "RGBA"); n = int(np.searchsorted(self.dist, reich))
            for (x, y), di, g in zip(self.xy[:n], self.dist[:n], self.gr[:n]):
                neu = float(np.clip(1.0 - (reich - di) / 22.0, 0, 1)); rr = (2.3 + 2.2 * neu) * g * QS; cx, cy = x * QS, y * QS
                d.ellipse((cx - rr * 2.2, cy - rr * 2.2, cx + rr * 2.2, cy + rr * 2.2), fill=(70, 130, 255, 26)); d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=(int(120 + 110 * neu), int(180 + 60 * neu), 255, 235))
        return im

def _haken(o, x, y, col, a, s=1.0):
    o.line([(x, y + 1 * s), (x + 7 * s, y + 9 * s), (x + 21 * s, y - 9 * s)], col, 3.6 * s, a)

class Szene:
    name = "k22"; DUR = A1 - A0; out = "k22_bilanz.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; G = Wt.S.G; self.G = G
        gx, gy = stadt.GOLGATHA; gz = float(G.h(gx, gy)); self.gol = (gx, gy, max(761.0 - stadt.Z0, gz + 4.8) + 1.0)
        tx, ty = gx - 40.0, gy + 16.0; self.grab = (tx, ty, float(G.h(tx, ty)))
        kh = stadt.KAIPHAS_HOF; self.kh = (kh[0], kh[1], kh[2]); ks = stadt.KAIPHAS_SAAL; self.ks = (ks[0], ks[1], ks[2])
        pt = stadt.PALAST_TERRASSE; self.pal = (pt[0], pt[1], pt[2] if len(pt) > 2 else float(G.h(pt[0], pt[1])))
        def kreis(p, r, hoch=1.2):
            a = np.linspace(0, 2 * math.pi, 73)[:-1]; x = p[0] + r * np.cos(a); y = p[1] + r * np.sin(a); z = np.maximum(G.h(x, y), p[2]) + hoch
            return R.lines(np.stack([x, y, z], 1), closed=True)
        self.l_k = kreis((self.kh[0], self.kh[1], self.kh[2] + 9.0), 34.0); self.l_p = kreis((self.pal[0] - 30, self.pal[1], self.pal[2] + 12.0), 60.0)
        self.l_g = kreis((gx, gy, self.gol[2]), 20.0); self.l_t = kreis((tx, ty, self.grab[2] + 4.5), 13.0); self.l_t2 = kreis((tx, ty, self.grab[2] + 4.5), 19.0)
        g, t = self.grab, None
        self.keys1 = [(1625.2, (-300.0, -60.0, 50.0, 2100.0, 274.0, 56.0, 36.0)), (1628.0, (-430.0, -60.0, 60.0, 1200.0, 274.0, 42.0, 36.0)), (1631.6, (-470.0, -50.0, 60.0, 1150.0, 271.0, 43.0, 36.0)),
                      (1636.2, (g[0] + 70.0, g[1] - 25.0, g[2] + 2.0, 330.0, 289.0, 32.0, 36.0)), (1641.4, (g[0] + 40.0, g[1] - 12.0, g[2] + 2.0, 235.0, 292.0, 30.0, 36.0)),
                      (1646.2, (self.kh[0] + 20.0, self.kh[1] + 40.0, self.kh[2], 440.0, 297.0, 40.0, 36.0)), (1657.8, (self.kh[0] + 5.0, self.kh[1] + 30.0, self.kh[2], 350.0, 302.0, 42.0, 36.0))]
        self.keys2 = [(1669.4, (g[0] + 40.0, g[1] - 12.0, g[2] + 2.0, 235.0, 292.0, 30.0, 36.0)), (1674.6, (g[0] + 60.0, g[1] - 16.0, g[2] + 2.0, 300.0, 291.0, 33.0, 36.0)),
                      (1679.8, (-250.0, -60.0, 40.0, 2300.0, 290.0, 54.0, 36.0))]
        self.keys3 = [(1704.9, (g[0] + 10.0, g[1] - 6.0, g[2] + 2.0, 250.0, 74.0, 29.0, 36.0)), (1711.5, (g[0] + 16.0, g[1] - 6.0, g[2] + 2.0, 300.0, 77.0, 28.0, 36.0))]
        self.keys4 = [(1710.3, (-30.0, 4.0, 40.0, 1130.0, 80.6, 23.6, 36.0)), (1715.5, K_22_23), (1716.6, K_22_23)]
        # Kulissen der beiden Rueckblick-Lupen
        self.m_hof = R.mesh(_hof()); self.NP = 8; self.m_ph = [R.mesh(_petrus_hof(i, self.NP)) for i in range(self.NP)]
        gs, self.sfl = _saal(); self.m_saal = R.mesh(gs); self.m_ps = [R.mesh(_petrus_saal(i, self.NP)) for i in range(self.NP)]
        gf = Geo(); gf.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.20), 7.0, 10, 8); self.m_fl = R.mesh(gf); rr = np.random.default_rng(5)
        self.fl_o = [(rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 6.28), rr.uniform(0.8, 1.2)) for _ in range(7)]
        self.karte = Wt.karte; self._kb = {}; self._k21 = types.SimpleNamespace(karte=Wt.karte, _karten={}, medaillon=lambda: None); self.welt = Weltkarte(); self._wb = (None, None)

    # ------------------------------------------------------------------------------------------------ Kamera, Licht
    def kamera(self, ta):
        if ta < 1663.0: return KG.fahrt(self.keys1, ta)
        if ta < 1690.0: return KG.fahrt(self.keys2, ta)
        return KG.fahrt(self.keys3, ta)

    def sonne(self, ta): return SONNE_A if ta < 1690.0 else SONNE_E

    # ------------------------------------------------------------------------------------------------ die beiden Lupen
    def lupe_hof(self, ta):
        R = self.R; env, li = dict(R.env), list(R.lights); fx, fy = HF
        ap = math.atan2(HM[1] - HP[1], HM[0] - HP[0]); m = self.m_ph[int((ta * 0.9) % 1.0 * self.NP) % self.NP]
        lc = drei.Cam((5.25, 4.0, 1.12), 8.6 - 0.5 * ramp(ta, 1646.0, 1657.5), 327.0 + 3.0 * ramp(ta, 1646.0, 1657.5), 13.0, 30.0)
        R.lights = [innen.oellicht((fx, fy, 0.75), ta, 1.0, 11.0, (1.0, 0.56, 0.24), nr=5)]; R.shadow(None)
        R.env = dict(sunDir=(0.55, -0.45, 0.60), sunCol=(0.20, 0.24, 0.36), skyCol=(0.13, 0.16, 0.25), gndCol=(0.06, 0.06, 0.08), stars=1.0, fogCol=(0.03, 0.04, 0.08), zenith=(0.02, 0.03, 0.07))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_hof); R.draw(m, M=innen.place(HP[0], HP[1], 0.0, ap))
        for (ox, oy, ph, s) in self.fl_o:
            h = 0.5 + 0.5 * math.sin(ta * 7.0 * s + ph); R.draw(self.m_fl, M=innen.place(fx + ox, fy + oy, 0.40 + 0.16 * h) @ innen.sc(0.09 * s, 0.09 * s, 0.16 + 0.12 * h))
        a = R.end(None, bloom=0.6, thr=0.95, vig=0.0); R.env, R.lights = env, li; h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def lupe_saal(self, ta):
        R = self.R; env, li = dict(R.env), list(R.lights); f1, f2 = self.sfl
        m = self.m_ps[int((ta * 0.75) % 1.0 * self.NP) % self.NP]; M = innen.place(SP[0], SP[1], 0.0, math.atan2(SK[1] - SP[1], SK[0] - SP[0]))
        lc = drei.Cam((6.7, 4.1, 1.30), 10.2 - 0.5 * ramp(ta, 1652.0, 1657.5), 318.0 + 3.0 * ramp(ta, 1652.0, 1657.5), 12.0, 30.0)
        R.lights = [innen.oellicht(f1, ta, 0.9, 8.0, nr=0), innen.oellicht(f2, ta, 0.7, 8.0, nr=1)]; R.shadow(R.lights[0][0], [self.m_saal, (m, M)], soft=0.07)
        R.env = dict(sunDir=(0.30, -0.75, 0.60), sunCol=(0.62, 0.58, 0.52), skyCol=(0.36, 0.36, 0.38), gndCol=(0.16, 0.14, 0.12), stars=0.0, fogCol=(0.62, 0.70, 0.82), zenith=(0.36, 0.52, 0.80))
        R.begin(lc, fog=0.0, innen=True); R.draw(self.m_saal); R.draw(m, M=M)
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.env, R.lights = env, li; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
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

    def karte_rom(self, o, ta, ka):
        """Fruehe Ueberlieferung: Petrus stirbt in Rom. Blau = die Juenger."""
        px = self._karte(o, 23.6, 36.9, 35.0 - 1.0 * ramp(ta, *T_ROM), ka)
        q = px(*J); o.dot(q, 6, BLAU_T, ka); o.text((q[0] + 16, q[1] - 30), "JERUSALEM", "Inter-Bold.otf", 26, TEXT, ka, "l", 2.5)
        P = KG.glatt([px(*p) for p in [J, (33.5, 32.4), (24.5, 34.3), (16.5, 36.6), (15.2, 38.6), ROM]])
        KG.strich(o, P, ease(ramp(ta, 1658.0, 1660.4)), BLAU_T, 3.4, ka, luecke=7)
        r_ = px(*ROM); a = ka * ramp(ta, 1660.2, 1660.7); o.dot(r_, 8, BLAU_T, a); o.text((r_[0] + 20, r_[1] - 26), "ROME", "Inter-Bold.otf", 40, TEXT, a, "l", 5.0)
        o.text((r_[0] + 22, r_[1] + 24), "PETER  ·  executed, by early tradition", "Inter-Medium.otf", 20, BLAU_T, a, "l", 0.8)
        o.text((r_[0] + 22, r_[1] + 52), "1 Clement 5 (c. AD 96)  ·  under Nero, c. AD 64–67", "Inter-Medium.otf", 17, TEXT_DIM, a, "l", 0.8)
        o.text((96, 1040), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.9, "l", 1.5)
        # "People die for what they believe to be true – hardly anyone for what he knows he made up"
        a1 = ka * ramp(ta, 1662.7, 1663.2); a2 = ka * ramp(ta, 1666.0, 1666.5); x0, y0 = 96, 800
        if a1 > 0:
            o.plate((x0, y0, x0 + 800, y0 + 196), 0.9 * a1)
            o.text((x0 + 34, y0 + 26), "DYING FOR SOMETHING …", "Inter-Bold.otf", 17, TEXT_DIM, a1, "l", 2.5, shadow=False)
            o.text((x0 + 34, y0 + 64), "BELIEVED TO BE TRUE", "Inter-Bold.otf", 28, TEXT, a1, "l", 1.5, shadow=False); o.text((x0 + 766, y0 + 70), "many do", "Inter-Medium.otf", 22, TEXT_DIM, a1 * ramp(ta, 1664.0, 1664.4), "r", 0.8, shadow=False)
            o.line([(x0 + 34, y0 + 116), (x0 + 766, y0 + 116)], (52, 66, 90), 1.5, a1)
            o.text((x0 + 34, y0 + 134), "KNOWN TO BE MADE UP", "Inter-Bold.otf", 28, AMBER, a2, "l", 1.5, shadow=False); o.text((x0 + 766, y0 + 140), "hardly anyone", "Inter-Medium.otf", 22, AMBER, a2 * ramp(ta, 1667.0, 1667.4), "r", 0.8, shadow=False)

    def _zitat(self, o, ta, a):
        if a <= 0: return
        bx0, by0, bx1, by1 = 420, 786, 1500, 1040; o.plate((bx0, by0, bx1, by1), min(1.0, 1.05 * a)); QS = drei.QS; f1 = drei.font("Inter-Bold.otf", 30); x = bx0 + 34; y = by0 + 28
        for (tz, s) in ZITAT:
            wd = f1.getlength(s) / QS
            if x + wd > bx1 - 30: x = bx0 + 34; y += 44
            aw = ramp(ta, tz, tz + 0.3); o.text((x, y), s, "Inter-Bold.otf", 30, BLAU_T if ta < tz + 1.2 else TEXT, a * (0.13 + 0.87 * aw), "l", 0.0, shadow=False); x += wd + 11
        o.text((bx0 + 34, by1 - 36), "ACTS 1:8  ·  HIS LAST WORDS TO THESE MEN, AS THE BIBLE HANDS THEM DOWN", "Inter-Bold.otf", 16, TEXT_DIM, a, "l", 2.0, shadow=False)

    def karte_apg(self, o, ta, ka):
        """Der Satz waechst auf der Karte mit: Jerusalem – Judaea – Samarien – (Zoom) das Mittelmeer mit den Orten der ersten Gemeinden."""
        u = ease(ramp(ta, 1688.4, 1691.6)); br = math.exp(math.log(5.4) + (math.log(58.0) - math.log(5.4)) * u) * (1.0 + 0.03 * ramp(ta, 1691.6, T_APG[1]))
        lon = J[0] + (22.6 - J[0]) * u ** 1.5; lat = 31.55 + (36.2 - 31.55) * u ** 1.5; px = self._karte(o, lon, lat, br, ka); k = 1.0 - ramp(u, 0.25, 0.7)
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
            KG.tafel(o, "A FEW THOUSAND", "believers in the whole Roman Empire  ·  estimate", am * (1 - ramp(ta, T_APG[1] - 0.5, T_APG[1])), farbe=BLAU_T)
            o.text((1824, 1040), "PLACES NAMED IN ACTS AND THE LETTERS  ·  SCHEMATIC  ·  TODAY'S COASTLINES", "Inter-Medium.otf", 15, TEXT_DIM, am * ka * 0.9, "r", 1.2)
        self._zitat(o, ta, ka * ramp(ta, 1679.3, 1679.8) * (1 - ramp(ta, 1690.2, 1690.9)))

    def karte_welt(self, o, ta, ka):
        """Die Karte von heute: Jerusalem, Judaea – und dann die blauen Felder bis an die Enden der Erde. Zaehler 2,3 Mrd."""
        Wk = self.welt; u = ease(ramp(ta, 1700.5, 1703.6)); reich = round(182.0 * u, 1)
        if self._wb[0] != reich: self._wb = (reich, Wk.bild(reich))
        im = self._wb[1].convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        q = Wk.px(*J); aj = ka * ramp(ta, 1698.2, 1698.6); o.dot(q, 13, BLAU_T, aj * 0.25); o.dot(q, 5, TEXT, aj)
        o.text((q[0] + 16, q[1] - 34), "JERUSALEM", "Inter-Bold.otf", 22, TEXT, aj, "l", 2.0)
        a1 = ka * ramp(ta, 1699.3, 1699.7); o.text((q[0] + 16, q[1] - 6), "JUDEA", "Inter-Bold.otf", 18, BLAU_T, a1, "l", 3.0)
        aw = ka * pulse(ta, 1703.3, 1704.9, 0.3, 0.7); r = 30 + 1500 * ease(ramp(ta, 1703.3, 1704.9)); n = 96
        if aw > 0: o.line([(q[0] + r * math.cos(2 * math.pi * i / n), q[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n + 1)], BLAU_T, 3.0, aw * 0.8)
        o.text((96, 930), "TODAY", "Inter-Bold.otf", 44, TEXT, ka * ramp(ta, 1697.0, 1697.5), "l", 8.0)
        az = ka * ramp(ta, 1700.9, 1701.3)
        if az > 0:
            v = 2.3e9 * ease(ramp(ta, 1700.9, 1702.7)); s = "≈ 2.3 BILLION" if v >= 2.295e9 else ("%.1f BILLION" % (v / 1e9) if v >= 1e9 else "%d MILLION" % (int(v / 1e7) * 10))
            o.plate((640, 866, 1280, 1016), 0.88 * az); o.text((960, 884), s, "Inter-Bold.otf", 62, BLAU_T, az, "m", 2.0, shadow=False)
            o.text((960, 970), "Christians today  ·  estimate: Pew Research Center", "Inter-Medium.otf", 20, TEXT, az, "m", 0.8, shadow=False)
        o.text((1824, 1040), "DOT FIELDS SCHEMATIC, NOT A STATISTIC  ·  TODAY'S COASTLINES", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.9, "r", 1.2)

    # ------------------------------------------------------------------------------------------------ Bilanz-Tafel
    def bilanz(self, o, ta):
        a = pulse(ta, 1626.0, 1641.5, 0.5, 0.5)
        if a <= 0: return
        Z = [(1627.0, "THE HIGH PRIEST", "Caiaphas  ·  Josephus, Ant. 18.35, 18.95", AMBER, "DOCUMENTED"),
             (1628.6, "THE GOVERNOR", "Pontius Pilate  ·  Tacitus  ·  Josephus  ·  Caesarea inscription", RED, "DOCUMENTED"),
             (1629.9, "THE CROSS", "Tacitus, Ann. 15.44  ·  Josephus, Ant. 18.63–64  ·  gospels", BLAU_T, "DOCUMENTED"),
             (1634.4, "THE TOMB", "what happened in it  ·  reported by the gospels only", TEXT, "OPEN")]
        x0, y0, x1 = 1216, 150, 1852; n = sum(1 for z in Z if ta >= z[0] - 0.05); h5 = ramp(ta, 1636.5, 1637.0)
        hh = 64 + 92 * sum(ease(ramp(ta, z[0] - 0.05, z[0] + 0.3)) for z in Z) + 52 * ease(h5)
        o.plate((x0, y0, x1, y0 + hh + 14), 0.88 * a); o.text((x0 + 30, y0 + 22), "THAT NIGHT  ·  WHAT THE SOURCES CONFIRM", "Inter-Bold.otf", 17, TEXT_DIM, a, "l", 2.5, shadow=False)
        y = y0 + 66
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
    def stadtbild(self, ta, t, cam, mit_karten=True):
        R = self.R; Wt = self.W
        kr = ramp(ta, T_ROM[0], T_ROM[0] + 0.7) * (1 - ramp(ta, T_ROM[1], T_ROM[1] + 0.8)); kp = ramp(ta, T_APG[0], T_APG[0] + 0.8) * (1 - ramp(ta, T_APG[1], T_APG[1] + 1.1))
        kw = ramp(ta, T_WELT[0], T_WELT[0] + 1.1) * (1 - ramp(ta, T_WELT[1], T_WELT[1] + 0.8))
        km = 1 - ramp(ta, 1625.5, 1626.7)
        if not mit_karten: kr = kp = kw = km = 0.0
        voll = max(kr, kp, kw, km) >= 0.999 or (T_APG[1] <= ta <= T_WELT[0] + 1.1)                       # zwischen den beiden Karten ist die Welt nie zu sehen
        aL1 = ramp(ta, 1646.3, 1647.2) * (1 - ramp(ta, 1656.7, 1657.4)); aL2 = ramp(ta, 1652.2, 1653.1) * (1 - ramp(ta, 1656.7, 1657.4)); L1 = L2 = None
        if aL1 > 0 and not voll: L1 = self.lupe_hof(ta)
        if aL2 > 0 and not voll: L2 = self.lupe_saal(ta)
        if not voll:
            hell = Wt.bild(cam, t, sonne=self.sonne(ta), himmel_=True); hell(1.0)
            def kreis(ln, col, a, w=3.0):
                if a > 0.004: R.line(ln, col, w, a, emis=2.2, depth="vorn", vor=0.01)
            ab = pulse(ta, 1626.0, 1641.5, 0.5, 0.5)
            kreis(self.l_k, AMBER, max(ab * ramp(ta, 1627.0, 1627.4), pulse(ta, 1645.2, 1657.4, 0.5, 0.5)))
            kreis(self.l_p, RED, ab * ramp(ta, 1628.6, 1629.0)); kreis(self.l_g, BLAU_T, max(ab * ramp(ta, 1629.9, 1630.3), 0.6 * pulse(ta, 1669.6, 1678.6, 0.4, 0.5)))
            at = max(pulse(ta, 1632.2, 1643.0, 0.5, 0.6), pulse(ta, 1669.6, 1679.2, 0.3, 0.6), pulse(ta, 1704.9, 1711.6, 0.2, 0.4)); p = 0.5 + 0.5 * math.sin((ta - 1632.0) * 2.4)
            kreis(self.l_t, TEXT, at * (0.75 + 0.25 * p), 3.6); kreis(self.l_t2, TEXT, at * 0.45 * (1 - p), 2.2)
            Wt.schluss(cam, t, 0.42)
        else: R.begin(cam, fog=0.00016)
        o = Overlay(cam); ab = pulse(ta, 1626.0, 1641.5, 0.5, 0.5); nah = ramp(ta, 1631.0, 1631.7)
        if not voll:
            KG.tafel(o, "DOCUMENTED", "by Roman and Jewish sources outside the Bible", pulse(ta, 1626.2, 1631.6, 0.4, 0.4), farbe=GRUEN)
            KG.schild(o, (self.kh[0], self.kh[1], self.kh[2] + 12), "CAIAPHAS", ab * ramp(ta, 1627.0, 1627.4) * (1 - nah), dx=70, dy=70, size=26, fill=AMBER, sub="house of the high priest  ·  site assumed")
            KG.schild(o, (self.pal[0] - 30, self.pal[1], self.pal[2] + 14), "PILATE", ab * ramp(ta, 1628.6, 1629.0) * (1 - nah), dx=80, dy=60, size=26, fill=RED, sub="the governor's residence")
            KG.schild(o, self.gol, "THE CROSS", ab * ramp(ta, 1629.9, 1630.3), dx=20, dy=110, size=26, fill=BLAU_T, sub="Golgotha  ·  outside the wall")
            gt = (self.grab[0], self.grab[1], self.grab[2] + 5.0)
            KG.schild(o, gt, "THE TOMB", pulse(ta, 1634.4, 1641.6, 0.4, 0.4), dx=90, dy=-80, size=30, fill=TEXT, sub="the one open point")
            self.bilanz(o, ta)
            # Petrus: zwei Rueckblicke
            KG.tafel(o, "PETER", "the same man, before and after", pulse(ta, 1645.0, 1657.2, 0.4, 0.4), farbe=BLAU_T)
            if L1 is not None:
                KG.lupe(o, L1, (500, 430), 262, cam.px((self.kh[0], self.kh[1], self.kh[2] + 2))[:2], 1.0, BLAU_T, "BEFORE THAT SUNDAY", "Thursday night  ·  the courtyard", seite="u", ein=aL1)
                o.plate((300, 832, 700, 908), 0.85 * aL1 * ramp(ta, 1648.6, 1649.0)); o.text((500, 846), "“I DO NOT KNOW THIS MAN.”", "Inter-Bold.otf", 22, TEXT, aL1 * ramp(ta, 1648.6, 1649.0), "m", 1.5, shadow=False); o.text((500, 878), "Mark 14:71", "Inter-Medium.otf", 16, TEXT_DIM, aL1 * ramp(ta, 1648.6, 1649.0), "m", 1.0, shadow=False)
            if L2 is not None:
                KG.lupe(o, L2, (1420, 430), 262, cam.px((self.ks[0], self.ks[1], self.ks[2] + 2))[:2], 1.0, BLAU_T, "AFTER IT", "weeks later  ·  before the high priest", seite="u", ein=aL2)
                o.plate((1210, 832, 1630, 908), 0.85 * aL2 * ramp(ta, 1655.5, 1655.9)); o.text((1420, 846), "“WE CANNOT STOP SPEAKING.”", "Inter-Bold.otf", 22, TEXT, aL2 * ramp(ta, 1655.5, 1655.9), "m", 1.5, shadow=False); o.text((1420, 878), "Acts 4:20", "Inter-Medium.otf", 16, TEXT_DIM, aL2 * ramp(ta, 1655.5, 1655.9), "m", 1.0, shadow=False)
            # die Erklaerung der Bibel – als Glaubensaussage gekennzeichnet
            ae = pulse(ta, 1671.0, 1678.6, 0.4, 0.5)
            KG.tafel(o, "THE BIBLE'S OWN EXPLANATION", "“he was raised … he appeared to Cephas”  ·  1 Corinthians 15:4–5  ·  Luke 24:34", ae, farbe=BLAU_T)
            KG.schild(o, gt, "THE TOMB", pulse(ta, 1670.4, 1677.6, 0.4, 0.5), dx=90, dy=-80, size=28, fill=TEXT, sub="belief  ·  not a finding")
            KG.schild(o, gt, "THE TOMB", pulse(ta, 1705.5, 1710.3, 0.4, 0.4), dx=90, dy=-80, size=28, fill=TEXT, sub="still open  ·  no proof either way")
        if km > 0: self.karte_anfang(o, ta, km)
        if kr > 0: self.karte_rom(o, ta, kr)
        if kp > 0 and kw < 0.999: self.karte_apg(o, ta, kp if not voll or kw <= 0 else 1.0)
        if kw > 0: self.karte_welt(o, ta, kw)
        return o

    def frame(self, t):
        R = self.R; ta = A0 + t; b = ease(ramp(ta, *T_BLENDE)); A = None                              # keine Auf-/Abblende: k21 endet auf K_21_22, k23 beginnt auf K_22_23
        if b < 1.0:
            o = self.stadtbild(ta, t, self.kamera(ta)); A = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)
            if b <= 0: return A
            A = A.copy()
        cam = KG.fahrt(self.keys4, ta); hell = self.W.bild(cam, t, sonne=SONNE_E, himmel_=True); self.W.schluss(cam, t, 0.42)
        B = R.end(None, bloom=0.5, thr=1.0, vig=0.35)
        if A is None: return B
        return (A.astype(np.float32) * (1 - b) + B.astype(np.float32) * b + 0.5).astype(np.uint8)

if __name__ == "__main__": run(Szene())
