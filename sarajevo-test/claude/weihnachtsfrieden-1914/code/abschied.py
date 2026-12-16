"""Freiwilligenmeldung und Abschied am Bahnhof – beides im Schwandorf-Modell (schwandorf.py). Gebaut fuer EINE Kamerafahrt: aus der Vogelperspektive
hinunter an den Meldetisch (Naheinstellung ueber die Schulter des Schreibers), wieder hinauf, ueber die Daecher zum Bahnhof und hinunter auf den Bahnsteig.
BELEGT: Wenzl war 18 (Wehrpflicht ab 20) – also sehr wahrscheinlich Freiwilliger; „Weihnachten wieder zu Hause“ als Spruch jenes Sommers; Kreidesprueche,
Blumen und Gruen an den Wagen, winkende Angehoerige und Musik an den Bahnhoefen im August 1914 (allgemein ueberliefert); Bahnhof und Gleise (Lage).
ANGENOMMEN: WO und WIE er sich meldete (hier: Tisch mitten auf dem unteren Markt, Schreiber und Unteroffizier, Spruchband, Fahnen), die Schlange, die
Zuschauer, der Abschied am Bahnhof Schwandorf, das Land hinter den Gleisen (Schuppen, Felder, Weiler, Hoehenzug als Sinnbild), Wagenbauart (bayerischer Abteilwagen 3. Klasse, vereinfacht), Kapelle, Wortlaut der Kreide.
Regeln: Wer sich bewegt, bewegt die Beine (Schrittweite haengt am Weg); Gegenstaende haengen an den tatsaechlichen Haenden; Figuren im Nahbereich sind
ausgearbeitet (volk.zivil / lechfeld.landser) und je Person durch ihre Nummer bestimmt; alles ist eine reine Funktion der Zeit."""
import drei as _drei, bahn as _bahn
import math
import numpy as np
import drei
from drei import Geo
import innen as I
import lechfeld as LF, leben as LB, ort, heimat, schwandorf as SW, stadtleben as SL, volk as V

def sm(a, b, x): x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
GLEIS = ((-368.7, -62.6), (-328.2, -94.5))                                  # Gleis 1 am Empfangsgebaeude (aus den Kartendaten)
GRUEN = (0.15, 0.29, 0.19); KREIDE = (0.95, 0.95, 0.92)
TUER = [-4.16 + 2.08 * k for k in range(5)]                                  # Abteiltueren (Wagenkoordinaten)
FENSTER = sorted([x + d for x in TUER for d in (-0.66, 0.0, 0.66)])
FE = 0.026                                                                   # Fensterebene liegt 2,6 cm vor der Wagenwand (y = 1,4); FW = halbe Fensterbreite
def FW(i): return 0.21 if i % 3 == 1 else 0.24

def abteilwagen(schrift=None, offen=(), art=0):
    """Bayerischer Abteilwagen 3. Klasse (vereinfacht), Fahrtrichtung +x, Schienenoberkante z = 0.30, Bahnsteigseite = +y. schrift = Kreidespruch unter den
    Fenstern der Bahnsteigseite; offen = Nummern der Fenster (FENSTER) auf der Bahnsteigseite, die heruntergelassen sind (dunkle Oeffnung)."""
    g = Geo(); sw = (0.10, 0.10, 0.11); g.box((-5.2, -1.4, 1.0), (5.2, 1.4, 3.45), GRUEN); g.box((-5.25, -1.25, 0.82), (5.25, 1.25, 1.0), sw)
    d = Geo(); I.limb(d, (-5.32, 0, 0), (5.32, 0, 0), 1.52, 1.52, (0.60, 0.60, 0.58), 18); I.add(g, d, I.tr(0, 0, 3.42) @ I.sc(1, 1, 0.24))                 # gewoelbtes Dach
    for x in TUER: I.limb(g, (x, 0, 3.74), (x, 0, 3.92), 0.10, 0.13, (0.42, 0.42, 0.42), 8)                                             # Luefter
    for sd in (1, -1):
        y = sd * 1.4; n = sd
        g.box((-5.0, min(y, y + sd * 0.34), 0.90), (5.0, max(y, y + sd * 0.34), 0.97), (0.22, 0.17, 0.12))                               # Trittbrett
        g.box((-5.21, min(y, y + sd * 0.025), 2.02), (5.21, max(y, y + sd * 0.025), 2.12), tuple(c * 0.72 for c in GRUEN))               # Zierleiste
        for k, x in enumerate(TUER):
            g.box((x - 0.33, min(y, y + sd * 0.02), 1.06), (x + 0.33, max(y, y + sd * 0.02), 3.30), tuple(c * 1.13 for c in GRUEN)); g.sphere((x + 0.25, y + sd * 0.05, 1.95), 0.035, (0.80, 0.66, 0.28), 0.2, 6, 4)
            heimat.schrift(g, "III", 0.13, (x, y + sd * 0.024, 1.16), (-sd, 0, 0), (0, 0, 1), (0.90, 0.84, 0.56), 0.1, font="LiberationSerif-Bold.ttf")
        for i, x in enumerate(FENSTER):
            w = 0.21 if abs(min(abs(x - t) for t in TUER)) < 0.01 else 0.24; auf = sd > 0 and i in offen; e = sd * FE                   # Fensterebene VOR dem Tuerblatt (0,02) – sonst verschwand das Tuerfenster im Blatt
            Q = [(x - w, y + e, 2.25), (x + w, y + e, 2.25), (x + w, y + e, 3.05), (x - w, y + e, 3.05)]; g.quads([Q if sd < 0 else Q[::-1]], (0.035, 0.04, 0.04) if auf else (0.56, 0.66, 0.72))   # offen = dunkle Oeffnung OHNE Glas (Scheibe ganz versenkt)
            for (x0, x1, z0, z1) in ((x - w - 0.05, x + w + 0.05, 2.19, 2.25), (x - w - 0.05, x + w + 0.05, 3.05, 3.11), (x - w - 0.05, x - w, 2.25, 3.05), (x + w, x + w + 0.05, 2.25, 3.05)): g.box((x0, min(y, y + sd * 0.03), z0), (x1, max(y, y + sd * 0.03), z1), (0.40, 0.28, 0.16))
    rr = Geo()
    for x in (-3.0, 3.0):
        for sy in (-0.76, 0.76): LF.rad(rr, x, sy, 0.50, (0.16, 0.16, 0.17))
        I.limb(rr, (x, -0.8, 0.5), (x, 0.8, 0.5), 0.06, 0.06, sw, 6)
    I.add(g, rr, I.tr(0, 0, 0.30))
    for sx in (-1, 1):
        for sy in (-0.87, 0.87): I.limb(g, (sx * 5.2, sy, 1.05), (sx * 5.52, sy, 1.05), 0.06, 0.06, sw, 6); I.limb(g, (sx * 5.52, sy, 1.05), (sx * 5.56, sy, 1.05), 0.19, 0.19, sw, 10)
        g.box((min(sx * 5.2, sx * 5.6), -0.05, 0.98), (max(sx * 5.2, sx * 5.6), 0.05, 1.10), sw)
    r = np.random.default_rng(40 + art)                                                                                                  # Gruen und Blumen: Girlande ueber den Fenstern, Birkenzweige an zwei Tueren
    for a in range(len(TUER) - 1):
        for j in range(9):
            u = (j + 0.5) / 9; x = TUER[a] + (TUER[a + 1] - TUER[a]) * u; z = 3.30 - 0.16 * math.sin(math.pi * u); s = Geo(); s.sphere((0, 0, 0), 1.0, np.array((0.20, 0.42, 0.16)) * r.uniform(0.8, 1.2), 0.0, 6, 4); I.add(g, s, I.tr(x, 1.45, z) @ I.sc(0.15, 0.07, 0.09))
            if j % 3 == 1: g.sphere((x, 1.50, z - 0.02), 0.06, ((0.90, 0.30, 0.30), (0.96, 0.90, 0.55), (0.95, 0.95, 0.97))[int(r.integers(3))], 0.0, 6, 4)
    for x in (TUER[0] - 0.40, TUER[4] + 0.40):
        for j in range(7): s = Geo(); s.sphere((0, 0, 0), 1.0, np.array((0.30, 0.50, 0.20)) * r.uniform(0.8, 1.15), 0.0, 6, 4); I.add(g, s, I.tr(x + r.uniform(-0.10, 0.10), 1.47, 2.35 + 0.16 * j) @ I.sc(0.14, 0.08, 0.13))
    if schrift: heimat.schrift(g, schrift, 0.33, (0.0, 1.428, 1.46), (-1.0, 0.0, 0.0), (0.0, 0.0, 1.0), KREIDE, 0.25, font="LiberationSerif-Italic.ttf")
    return g

FY, FZ, FL = 1.22, 1.40, 0.78                                                     # Fensterleute: Standort hinter der Wand (y), Hoehe der Sohlen, Vorbeuge
def fensterfigur(i, art, was, phase):
    """EIN Soldat im heruntergelassenen Fenster i (Wagenkoordinaten). Koerperlogik: Er kniet auf der Bank und lehnt sich so weit hinaus, dass der Rumpf die
    Fensterebene INNERHALB der Oeffnung kreuzt (zwischen Bruestung 2,25 und Sturz 3,05, schmaler als die Oeffnung) und Schultern, Kopf und beide Arme ganz
    draussen sind – kein Koerperteil geht durch Wand oder Nachbarscheibe. Haende: auf der Bruestung ("schau"), eine winkt ("wink"), eine reicht hinunter."""
    x = FENSTER[i]; w = math.sin(2 * math.pi * (phase + V._v(art, 1))); br = lambda sd: (1.50 - FY, sd * 0.15, 2.30 - FZ)              # Hand auf der Bruestung (aussen)
    kw = dict(lean=FL + 0.03 * w, turn=0.4 * (V._v(art, 2) - 0.5), nod=-0.60, pole=((0.6, 1.0, 0.2), (0.6, -1.0, 0.2)))
    if was == "wink" and drei.LOOK:                                              # Runde 9 (Rueckmeldung „Winken besser“): nicht der ganze Arm pumpt auf und ab – der Oberarm bleibt oben, Unterarm und Hand schwingen seitlich (laengs des Zugs), je Mann 2 oder 3 Schwuenge je Schleife, eigene Weite
        n_ = 1 + int(V._v(art, 6) * 2) % 2; a_ = 2 * math.pi * (n_ * phase + V._v(art, 1)); s_ = math.sin(a_ + 0.30 * math.sin(a_)); wt = 0.15 + 0.08 * V._v(art, 7)
        kw["reach"] = (br(1), (0.72, -0.30 + wt * s_, 1.63 + 0.06 * V._v(art, 8) + 0.045 * math.cos(2 * a_))); kw["turn"] = kw["turn"] - 0.06 * s_; kw["lean"] = FL + 0.02 * math.sin(2 * math.pi * phase + art)
    elif was == "wink": kw["reach"] = (br(1), None); kw["arms"] = ((0, 0), (2.55 + 0.22 * w, 0.35 - 0.25 * w)); kw["spread"] = 0.10
    elif was == "schau": kw["reach"] = (br(1), br(-1))
    else: kw["reach"] = (br(1), tuple(I.lokal(was[1], x, FY, FZ, math.pi / 2))); kw["lean"] = FL + 0.10; kw["nod"] = 0.10
    f = V.landser(None, rucksack=False, nah=True, art=art, bart="schnauz" if V._v(art, 3) < 0.3 else None, h=1.66 + 0.06 * V._v(art, 4), **kw)
    if was == "wink" and V._v(art, 5) < 0.5: V.tuch(f, 1)
    g = Geo(); I.put(g, f, x, FY, FZ, math.pi / 2); return g
def fensterleute(wer, phase):
    """Soldaten, die sich aus den OFFENEN Fenstern lehnen (Wagenkoordinaten): wer = [(Fensternummer, art, Geste)], Geste "wink" | "schau" | ("reich", Zielpunkt)."""
    g = Geo()
    for (i, art, was) in wer: I.add(g, fensterfigur(i, art, was, phase), np.eye(4))
    return g

class Abschied:
    TZ = 6.0; NQ = 16; MW = 2; NPH = 8
    def __init__(self, S, L):
        self.S = S; self.L = L; R = self.R = S.R; r = np.random.default_rng(44); g = Geo(); self.tmp = {}; self.cache = {}; self.dyn = []
        P = np.asarray(SW.MARKT, float); e = (P[1] - P[0]) / np.hypot(*(P[1] - P[0])); self.ax = math.atan2(e[1], e[0]); h_ = lambda x, y: float(S.h(x, y)); sk = []
        # ================================================================ Meldestelle mitten auf dem unteren Markt
        # lokal: +x = quer zum Markt nach Westnordwest (dort steht, wer unterschreibt, und sieht nach Ostsuedost in die Vormittagssonne), +y = marktabwaerts.
        tx, ty, tz = S.markt(0.24, 2.5); self.tisch = (tx, ty, tz); a = self.at = self.ax + math.pi / 2; M = self.MT = I.tr(tx, ty, tz) @ I.rz(a)
        W = self.W = lambda p: (M @ np.array((p[0], p[1], p[2] if len(p) > 2 else 0.0, 1.0)))[:3]; D = lambda p: M[:3, :3] @ np.asarray(p, float)
        def boden(p): q = W(p); return (float(q[0]), float(q[1]), h_(q[0], q[1]))
        t = Geo(); br = (0.46, 0.34, 0.20); I.rbox(t, (-0.42, -0.9, 0.74), (0.42, 0.9, 0.79), br, 0.012)
        for sx in (-0.36, 0.36):
            for sy in (-0.82, 0.82): t.box((sx - 0.03, sy - 0.03, 0.0), (sx + 0.03, sy + 0.03, 0.74), (0.36, 0.26, 0.16))
        t.box((-0.20, 0.42, 0.79), (0.12, 0.80, 0.85), (0.86, 0.84, 0.76)); t.box((-0.18, 0.44, 0.85), (0.10, 0.78, 0.88), (0.80, 0.78, 0.70))                    # Aktenstapel
        t.revolve([(0.0, 0.79), (0.045, 0.79), (0.045, 0.85), (0.02, 0.86), (0.0, 0.86)], 10, (0.10, 0.10, 0.14), 0.0, (-0.24, -0.52, 0.0))                       # Tintenfass
        I.limb(t, (-0.20, -0.72, 0.79), (-0.20, -0.72, 0.87), 0.035, 0.02, (0.30, 0.20, 0.12), 8); t.box((-0.33, -0.80, 0.79), (-0.07, -0.60, 0.80), (0.20, 0.22, 0.40))   # Stempel auf dem Stempelkissen
        st = Geo(); st.box((-0.22, -0.22, 0.42), (0.22, 0.22, 0.46), br); st.box((-0.22, -0.22, 0.46), (-0.18, 0.22, 0.95), br)
        for sx in (-0.19, 0.19):
            for sy in (-0.19, 0.19): st.box((sx - 0.02, sy - 0.02, 0.0), (sx + 0.02, sy + 0.02, 0.42), (0.36, 0.26, 0.16))
        I.add(t, st, I.tr(-0.74, 0.0, 0.0))
        for sy in (-2.6, 2.6): I.limb(t, (-2.3, sy, 0.0), (-2.3, sy, 6.3), 0.07, 0.045, (0.86, 0.86, 0.84), 8); t.sphere((-2.3, sy, 6.36), 0.09, (0.80, 0.66, 0.28), 0.2, 8, 6)
        t.box((-2.33, -2.6, 2.62), (-2.27, 2.6, 3.34), (0.92, 0.90, 0.82)); I.add(g, t, M)
        im = ort.blatt(1700, 230, [("Meldestelle für Freiwillige", 0.058, True, 0.0)], rahmen=False)
        ort.druck(g, im, W((-2.262, -2.6, 3.33)), D((0, 5.2, 0)), D((0, 0, -0.70)), D((1, 0, 0)), papier=(0.92, 0.90, 0.82), emi=0.0); ort.druck(g, im, W((-2.338, 2.6, 3.33)), D((0, -5.2, 0)), D((0, 0, -0.70)), D((-1, 0, 0)), papier=(0.92, 0.90, 0.82), emi=0.0)
        self.fahnen_m = [(tuple(W((-2.3, -2.6, 6.2))), 0), (tuple(W((-2.3, 2.6, 6.2))), 1)]
        I.add(g, V.landser(None, rucksack=False, nah=True, art=7, bart="schnauz", turn=-0.35, arms=((-0.25, 0.5), (-0.25, 0.5)), h=1.80), M @ I.tr(0.15, 2.7, 0.0) @ I.rz(-math.pi / 2)); sk.append(W((0.15, 2.7)))   # Unteroffizier, Haende auf dem Ruecken
        # ---- Wege: Schlange (NQ Plaetze), Zulauf, Abgang, Sammelreihe
        q_ = [(1.85 + 1.0 * i, 0.0) for i in range(4)] + [(5.70, -0.62), (6.05, -1.55)] + [(6.05 + 0.14 * math.sin(i * 1.7), -1.55 - 1.0 * (i - 5)) for i in range(6, self.NQ)]
        self.platz = [boden(p) for p in q_]; self.steh = boden((0.80, 0.0)); self.zul = (q_[-1], (0.0, -1.0))                                                # letzter Platz, Richtung des Zulaufs (marktaufwaerts)
        self.ab_weg = [(0.80, 0.0), (1.05, 1.55), (-1.9, 4.5)]; self.reihe = [(-2.6 - 0.95 * (j % 8), 7.0 + 1.3 * (j // 8)) for j in range(16)]
        for j in range(10): p = self.reihe[j]; f = V.zivil(400 + j, ("arbeiter", "bauer", "herr")[j % 3]); (V.koffer(f, j % 2, j % 4 < 2) if j % 3 else None); b = boden(p); I.put(g, f, b[0], b[1], b[2], a - math.pi / 2 + r.uniform(-0.12, 0.12)); sk.append(b)
        b = boden((-6.0, 4.9)); I.put(g, V.landser(None, rucksack=False, nah=True, art=9, bart="schnauz", arms=((0.1, 0.2), (1.2, 0.5)), h=1.76), b[0], b[1], b[2], a + math.pi / 2); sk.append(b)
        for j, (px, py) in enumerate(((-3.0, 8.3), (-4.4, 8.4), (-6.3, 8.3), (-1.6, 6.3))): b = boden((px, py)); I.put(g, V.koffer(Geo_h(b), 0, j % 2 == 0), 0, 0, 0)                                  # Koffer und Buendel am Boden
        # ---- Zuschauer: nahe am Tisch ausgearbeitet, weiter weg Mengenfiguren
        self.fest_m = [W((0, 0)), W((-2.3, -2.6)), W((-2.3, 2.6))] + [W(p) for p in q_] + [W(p) for p in self.reihe] + [W((-6.0, 4.9)), W((-1.9, 4.5)), W((0.15, 2.7)), W((1.0, 1.6)), W((-4.5, 0.0)), W((-3.0, -1.5)), W((-3.0, 1.5))]
        nahe = [((3.0, 2.9), "frau", 0.2), ((3.5, 3.3), "maedel", 0.4), ((4.6, 2.6), "alter", -0.2), ((2.2, 3.9), "baeuerin", 0.3), ((5.6, 3.6), "bub", 0.0), ((3.2, -2.6), "herr", 0.0), ((4.3, -3.2), "frau", -0.3), ((2.0, -3.4), "alter", 0.2),
                ((7.6, 1.6), "frau", 0.1), ((8.3, 0.9), "bub", 0.0), ((8.0, -0.4), "baeuerin", -0.2), ((0.3, 3.6), "herr", 0.3), ((-0.6, -3.3), "bub", 0.0), ((0.4, -3.9), "frau", 0.0), ((9.4, 2.4), "alter", 0.0), ((6.9, 3.3), "frau", 0.0)]
        for j, (p, typ, dr) in enumerate(nahe):
            b = boden(p); w = math.atan2(ty - b[1], tx - b[0]) + dr; kw = dict(arms=((0.9, 1.5), (0.9, 1.5))) if j % 5 == 0 else dict(turn=dr)
            I.put(g, V.zivil(300 + j, typ, **kw), b[0], b[1], b[2], w); sk.append(b); self.fest_m.append(np.array(b))
        gs = Geo(); n = 0
        while n < 46:
            rr = r.uniform(7.0, 19.0); an = r.uniform(0, 6.283); p = (rr * math.cos(an) * 0.8 - 1.0, rr * math.sin(an)); b = boden(p)
            if float(S.ras(S.r_markt, b[0], b[1])) < 0.9 or min(math.hypot(b[0] - q[0], b[1] - q[1]) for q in self.fest_m) < 1.3 or (p[0] > 4.0 and p[1] < 0 and abs(p[0] - 6.0) < 2.0) or (p[1] < -12 and abs(p[0] - 6.0) < 3.0): continue
            v = int(r.choice([0, 1, 2, 2, 3, 3, 4])); I.put(gs, SL.buerger(v), b[0], b[1], b[2], math.atan2(ty - b[1], tx - b[0]) + r.uniform(-0.4, 0.4), 0.70 if v == 4 else r.uniform(0.94, 1.05)); sk.append(b); self.fest_m.append(np.array(b)); n += 1
        I.add(g, gs); sk += self.platz + [self.steh]
        self.fest_m = np.array([q[:2] for q in self.fest_m]); self.melde_ort = (tx, ty, tz)
        self.m_fl = [[R.mesh(V.fahne(fa, k / 24.0, 2.2, 0.42)) for k in range(24)] for fa in (V.BAYERN, V.REICH)]
        # ---- Stadtleben um die Meldestelle herum (Bausteine aus stadtleben, aber so gelegt, dass niemand durch Tisch, Schlange oder Kamera laeuft)
        fm = self.fest_m; self.anker = []
        for (ax_, ay_) in L.anker:
            d = float(np.min(np.hypot(fm[:, 0] - ax_, fm[:, 1] - ay_)))
            if d < 9.0: v_ = np.array((ax_ - tx, ay_ - ty)); v_ = v_ / max(1e-3, np.hypot(*v_)); ax_, ay_ = ax_ + v_[0] * (10.0 - d) * 2.2, ay_ + v_[1] * (10.0 - d) * 2.2
            self.anker.append((ax_, ay_) if float(np.min(np.hypot(fm[:, 0] - ax_, fm[:, 1] - ay_))) > 8.5 else None)
        self.zu = [z for z in L.zu if float(np.min(np.hypot(fm[:, 0] - z[0], fm[:, 1] - z[1]))) > 2.2 and not self._imweg(z[0], z[1])]; sk += [(z[0], z[1], h_(z[0], z[1])) for z in self.zu]
        # ================================================================ Bahnhof: Bahnsteig, Zug, Abschied
        g0, g1 = np.asarray(GLEIS[0]), np.asarray(GLEIS[1]); ge = (g1 - g0) / np.hypot(*(g1 - g0)); gn = np.array((-ge[1], ge[0])); self.ge = ge; self.gn = gn; self.gw = math.atan2(ge[1], ge[0]); mid = (g0 + g1) / 2
        self.bz = h_(mid[0], mid[1]); bz = self.bz
        def Q(u, v, z=0.0): p = mid + ge * u + gn * v; return (float(p[0]), float(p[1]), bz + z)
        if drei.LOOK and hasattr(S, 'baeume_ohne'): S.baeume_ohne(lambda x, y: -80.0 < (np.array((x, y)) - mid) @ ge < 80.0 and 1.0 < (np.array((x, y)) - mid) @ gn < 42.0)   # Runde 7c: kein Baum zwischen Kamera und Menge am Bahnsteig (verdeckte bei 96–99 s das Bild)
        if drei.LOOK:                                                                                                                       # Runde 7: Bahnsteig aus Steinplatten (jede Platte leicht anders getoent, keine duennen Fugenlinien) und Bahnsteigmoebel hinten an der Kante
            rp = np.random.default_rng(31); PL = 1.45
            for iu in range(int(140 / PL) + 1):
                for iv in range(9):
                    u0 = -70 + iu * PL; v0 = 2.4 + iv * 1.4; v1 = min(v0 + 1.4, 15.0); ton = np.array((0.63, 0.61, 0.57) if v0 < 11.2 else (0.66, 0.63, 0.57)) * rp.uniform(0.955, 1.03) * (1.0, 1.0, rp.uniform(0.98, 1.02))
                    g.quads([[Q(u0, v0, 0.35), Q(min(u0 + PL, 70), v0, 0.35), Q(min(u0 + PL, 70), v1, 0.35), Q(u0, v1, 0.35)]], tuple(ton))
            g.quads([[Q(-70, 2.0, 0.35), Q(70, 2.0, 0.35), Q(70, 2.4, 0.35), Q(-70, 2.4, 0.35)]], (0.62, 0.60, 0.56)); hz = (0.40, 0.27, 0.16); ei = (0.13, 0.14, 0.15)
            def kiste(u, v, lu, lv, z0, z1, col): pa, pb = np.array(Q(u - lu / 2, v - lv / 2, z0)), np.array(Q(u + lu / 2, v + lv / 2, z1)); m_ = Geo(); m_.box((-lu / 2, -lv / 2, 0.0), (lu / 2, lv / 2, z1 - z0), col); I.put(g, m_, *Q(u, v, z0), self.gw if hasattr(self, "gw") else math.atan2(ge[1], ge[0]))
            for u in (-46.0, -22.0, 18.0, 44.0):                                                                                             # Baenke mit Lehne
                kiste(u, 14.2, 2.0, 0.42, 0.35 + 0.42, 0.35 + 0.48, hz); kiste(u, 14.42, 2.0, 0.07, 0.35 + 0.48, 0.35 + 0.95, hz)
                for du in (-0.85, 0.85): kiste(u + du, 14.2, 0.09, 0.42, 0.35, 0.35 + 0.42, ei)
            for u in (-58.0, -34.0, -8.0, 30.0, 56.0):                                                                                       # Gaslaternen
                x_, y_, z_ = Q(u, 13.2, 0.35); I.limb(g, (x_, y_, z_), (x_, y_, z_ + 3.6), 0.07, 0.045, ei, 8); g.box((x_ - 0.17, y_ - 0.17, z_ + 3.6), (x_ + 0.17, y_ + 0.17, z_ + 4.05), (0.93, 0.90, 0.74), 0.25); g.box((x_ - 0.22, y_ - 0.22, z_ + 4.05), (x_ + 0.22, y_ + 0.22, z_ + 4.13), ei)
            for (u, v) in ((-30.0, 13.6), (8.0, 13.9), (36.0, 13.5)):                                                                          # Gepaeck: Koffer, Kisten, Milchkannen
                kiste(u, v, 0.80, 0.50, 0.35, 0.80, (0.46, 0.30, 0.18)); kiste(u + 0.15, v, 0.55, 0.40, 0.80, 1.08, (0.30, 0.22, 0.16)); kiste(u + 1.0, v + 0.1, 0.60, 0.45, 0.35, 0.72, (0.55, 0.44, 0.28))
                for k in range(3): x_, y_, z_ = Q(u - 0.9 - 0.42 * k, v + 0.1 * (k % 2), 0.35); g.revolve([(0.15, 0.0), (0.16, 0.42), (0.09, 0.54), (0.10, 0.62)], 10, (0.62, 0.64, 0.66), center=(x_, y_, z_), cap=True)
        else:
            g.quads([[Q(-70, 2.0, 0.35), Q(70, 2.0, 0.35), Q(70, 11.5, 0.35), Q(-70, 11.5, 0.35)]], (0.62, 0.60, 0.56)); g.quads([[Q(-70, 11.5, 0.35), Q(70, 11.5, 0.35), Q(70, 15.0, 0.35), Q(-70, 15.0, 0.35)]], (0.65, 0.62, 0.56))
        g.quads([[Q(-70, 2.0, 0.0), Q(70, 2.0, 0.0), Q(70, 2.0, 0.35), Q(-70, 2.0, 0.35)]], (0.50, 0.48, 0.45))              # Bahnsteig mit Kante
        g.quads([[Q(-70, 2.0, 0.352), Q(70, 2.0, 0.352), Q(70, 2.4, 0.352), Q(-70, 2.4, 0.352)]], (0.74, 0.72, 0.66))                                              # heller Kantenstein
        zq = lambda u: h_(*(mid + ge * u)) - bz; self.zq = zq
        def band(v0, v1, dz, col, u0=-160, u1=160, st=8.0):                                                                                    # Streifen laengs des Gleises, folgt dem Gelaende
            for u in np.arange(u0, u1, st): g.quads([[Q(u, v0, zq(u) + dz), Q(u + st, v0, zq(u + st) + dz), Q(u + st, v1, zq(u + st) + dz), Q(u, v1, zq(u) + dz)]], col)
        band(-13.0, 2.0, 0.04, (0.50, 0.47, 0.42)); band(11.5, 22.0, 0.05, (0.66, 0.62, 0.54), -72, 72)                                              # Schotterbett, Vorplatz zum Empfangsgebaeude
        for v0 in (0.0, -4.6, -9.2):
            for sv in (-0.72, 0.72): band(v0 + sv - 0.05, v0 + sv + 0.05, 0.20, (0.40, 0.38, 0.38))                                                # Schienen
            for u in np.arange(-158, 158, 1.3): g.quads([[Q(u, v0 - 1.25, zq(u) + 0.10), Q(u + 0.26, v0 - 1.25, zq(u) + 0.10), Q(u + 0.26, v0 + 1.25, zq(u) + 0.10), Q(u, v0 + 1.25, zq(u) + 0.10)]], (0.28, 0.20, 0.14))
        wg_ = LB.waggon("g")
        for (u, v0) in ((-58, -9.2), (-49, -9.2), (-40, -9.2), (72, -9.2)): x, y, z = Q(u, v0, zq(u) - 0.10); I.put(g, wg_, x, y, z, self.gw)   # abgestellte Gueterwagen
        x, y, z = Q(-66, -2.3, zq(-66)); I.limb(g, (x, y, z), (x, y, z + 6.5), 0.09, 0.07, (0.85, 0.85, 0.82), 6); g.box((x - 0.1, y - 0.1, z + 5.6), (x + 0.1, y + 1.5, z + 5.9), (0.80, 0.12, 0.10))                 # Fluegelsignal
        for u in (-48, -16, 7, 48): I.limb(g, Q(u, 11.0, 0.35), Q(u, 11.0, 3.6), 0.06, 0.05, (0.16, 0.20, 0.18), 6); g.box(tuple(np.array(Q(u, 11.0, 3.6)) - 0.16), tuple(np.array(Q(u, 11.0, 3.6)) + (0.16, 0.16, 0.30)), (0.95, 0.90, 0.70))
        MB = self.MB = I.tr(*Q(0, 0, 0)) @ I.rz(self.gw); WB = lambda p: (MB @ np.array((p[0], p[1], p[2], 1.0)))[:3]; DB = lambda p: MB[:3, :3] @ np.asarray(p, float)                    # Bahnhofskoordinaten (u, v, z ueber Schiene)
        sb = Geo()                                                                                                                         # Stationsschild, Baenke, Gepaeckkarren, Fahnenmasten
        for uu in (-1.9, 1.9): I.limb(sb, (uu, 10.6, 0.35), (uu, 10.6, 3.1), 0.06, 0.05, (0.20, 0.22, 0.20), 6)
        sb.box((-2.1, 10.56, 2.35), (2.1, 10.64, 3.05), (0.93, 0.92, 0.86)); I.add(g, sb, MB @ I.tr(-12.0, 0, 0))
        im = ort.blatt(1200, 200, [("Schwandorf", 0.105, True, 0.0)], rahmen=True); o_ = WB((-12.0 + 2.05, 10.55, 3.02)); ort.druck(g, im, o_, DB((-4.1, 0, 0)), DB((0, 0, -0.64)), DB((0, -1, 0)), papier=(0.93, 0.92, 0.86), emi=0.0)
        for uu in (-30.0, 34.0): bk = Geo(); bk.box((-0.9, -0.22, 0.40), (0.9, 0.22, 0.46), (0.40, 0.30, 0.18)); bk.box((-0.9, 0.20, 0.46), (0.9, 0.26, 0.92), (0.40, 0.30, 0.18)); bk.box((-0.82, -0.2, 0.0), (-0.74, 0.24, 0.40), (0.16, 0.16, 0.17)); bk.box((0.74, -0.2, 0.0), (0.82, 0.24, 0.40), (0.16, 0.16, 0.17)); I.add(g, bk, MB @ I.tr(uu, 10.9, 0.35))
        ka = Geo(); ka.box((-0.9, -0.45, 0.42), (0.9, 0.45, 0.50), (0.42, 0.32, 0.20)); ka.box((-0.5, -0.3, 0.50), (0.3, 0.3, 0.95), (0.50, 0.38, 0.24)); ka.box((0.32, -0.25, 0.50), (0.8, 0.2, 0.78), (0.36, 0.26, 0.18)); ka.sphere((-0.1, 0.0, 1.10), 0.2, (0.60, 0.56, 0.46), 0.0, 8, 6)
        for sy in (-0.5, 0.5): LF.rad(ka, 0.0, sy, 0.38)
        I.limb(ka, (-0.9, 0, 0.46), (-1.7, 0, 0.9), 0.025, 0.025, (0.3, 0.22, 0.14), 5); I.add(g, ka, MB @ I.tr(38.0, 8.6, 0.35) @ I.rz(0.3))
        self.fahnen_b = []
        for j, uu in enumerate((-5.0, 5.0, 28.0)): I.limb(g, Q(uu, 11.2, 0.35), Q(uu, 11.2, 7.6), 0.07, 0.045, (0.86, 0.86, 0.84), 8); self.fahnen_b.append((Q(uu, 11.2, 7.5), j % 2))
        self.Q = Q
        # ---- der Zug: Lok und neun Abteilwagen; zwei Wagen tragen Kreidesprueche; an den offenen Fenstern Soldaten
        self.m_lok = R.mesh(LB.lok(not _drei.LOOK)); self.fw = _bahn.Fahrwerk(R) if _drei.LOOK else None; self.NW = 9; self.UK = 30.0 - 11.2                                                                    # UK = Mitte des Wagens mit dem Spruch, vor dem die Kamera landet
        off_n = [(1, 4, 7, 10, 13), (0, 2, 4, 7, 9, 11, 14), (1, 3, 6, 10, 12)]; self.wag = []; self.m_wag = {}
        for k in range(self.NW):
            key = ("Weihnachten sind wir zu Haus!" if k == 1 else "Weihnachten wieder daheim!" if k == 4 else None, k % 3 if k != 1 else 1)
            if key not in self.m_wag: self.m_wag[key] = R.mesh(abteilwagen(key[0], off_n[key[1]], k))
            self.wag.append((key, off_n[key[1]]))
        self.reich_p = WB((self.UK + FENSTER[4] + 0.10, 1.78, 2.22))                                                                         # hier treffen sich die Haende (Maedchen reicht Blumen hinauf)
        gesten = lambda k, of: [(i, 60 + 7 * k + j, ("reich", (FENSTER[4] + 0.10, 1.78, 2.12)) if (k == 1 and i == 4) else ("wink" if (j + k) % 3 else "schau")) for j, i in enumerate(of)]
        self.NFL = 20 if drei.LOOK else self.NPH                                                                                               # Runde 9: 20 Phasen (Schleife 1,33 s), gleichmaessig 15 Haltungen/s (jede genau 2 Bilder; 40 und mehr Phasen sprengten den Speicher) abgespielt (vorher 8 Phasen = sichtbares Ruckeln)
        self.m_fl_nah = {k: [R.mesh(fensterleute(gesten(k, self.wag[k][1]), p / self.NFL)) for p in range(self.NFL)] for k in (0, 1, 2)}
        kp = Geo(); kp.sphere((0, 0, 0), 0.11, LF.HAUT, 0.0, 6, 4); I.limb(kp, (0, 0, 0.04), (0, 0, 0.13), 0.118, 0.126, (0.50, 0.50, 0.45), 7); I.limb(kp, (0.0, -0.30, -0.36), (0.0, -0.02, -0.10), 0.16, 0.12, LF.FG, 7); I.limb(kp, (0, 0.14, -0.14), (0.0, 0.42, 0.10), 0.05, 0.045, LF.FG, 5); kp.sphere((0.0, 0.46, 0.13), 0.045, LF.HAUT, 0.0, 5, 3); self.m_kopf = R.mesh(kp)
        zs = Geo()
        for k in range(self.NW): zs.box((self.UK + 11.2 - 11.2 * k - 5.15, -1.35, 0.9), (self.UK + 11.2 - 11.2 * k + 5.15, 1.35, 3.7), (0, 0, 0))
        zs.box((36.0, -1.3, 0.9), (50.5, 1.3, 3.9), (0, 0, 0)); zw = Geo(); I.add(zw, zs, MB @ I.tr(0, 0, -0.10)); self.m_zug_sch = R.mesh(zw)
        # ---- Menschen auf dem Bahnsteig: vorn am Wagen mit dem Spruch ausgearbeitete Gruppen (winken in NPH Phasen), sonst Mengenfiguren; Kapelle; Kinder
        UK = self.UK; self.nah_b = []; fb = []                                                                                              # (u, v, Blickwinkel lokal, Bauvorschrift)
        def nb(u, v, typ, art, geste, dreh=0.0): self.nah_b.append((UK + u, v, -math.pi / 2 + dreh, typ, art, geste)); fb.append((UK + u, v))
        nb(-2.9, 3.0, "frau", 201, "tuch"); nb(-3.8, 3.7, "alter", 202, "hut"); nb(-2.3, 4.2, "baeuerin", 203, "weint", 0.2); nb(-4.9, 3.1, "bub", 204, "kappe"); nb(-1.75, 2.75, "maedel", 205, "blumen", 0.25)
        nb(2.2, 3.1, "frau", 206, "tuch", -0.2); nb(3.1, 3.9, "herr", 207, "hut", -0.15); nb(2.6, 5.0, "baeuerin", 208, "steht", -0.2); nb(4.2, 3.0, "maedel", 209, "wink"); nb(4.9, 4.1, "frau", 210, "tuch", -0.3); nb(1.9, 4.3, "bub", 211, "wink", -0.1)
        nb(FENSTER[4] + 0.10, 2.42, "frau", 212, "reicht", 0.0); nb(-4.4, 4.9, "frau", 213, "wink", 0.25); nb(-6.0, 3.8, "herr", 214, "hut", 0.3); nb(6.2, 3.3, "arbeiter", 215, "wink", -0.35); nb(-3.2, 5.6, "alter", 216, "steht", 0.2); nb(3.9, 5.6, "frau", 217, "weint", -0.2)
        nb(-7.2, 3.0, "frau", 218, "tuch", 0.3); nb(7.4, 4.3, "baeuerin", 219, "tuch", -0.3); nb(-5.6, 5.4, "maedel", 220, "wink", 0.3); nb(5.6, 5.5, "bub", 221, "kappe", -0.3)
        self.NB = 20 if drei.LOOK else 24                                                                                                                        # Phasen der Nahfiguren: unter LOOK Schleife von 1,33 s mit 15 Haltungen/s, je Figur 1 oder 2 Schwuenge darin (80/72 Phasen brauchten 10 GB Speicher)
        self.m_nah_b = [[R.mesh(self._winker(typ, art, geste, p / self.NB, WB((u, v, 0.35)), w)) for p in range(self.NB)] for (u, v, w, typ, art, geste) in self.nah_b]
        sk += [WB((u, v, 0.35)) for (u, v, *_) in self.nah_b]
        kap = [("taktstock", -1.6, 7.6, math.pi), ("trompete", -3.2, 6.9, 0.0), ("trompete", -3.2, 8.3, 0.0), ("klarinette", -4.2, 7.6, 0.0), ("tuba", -5.2, 6.8, 0.0), ("trommel", -5.2, 8.4, 0.0), ("trompete", -4.2, 9.0, 0.0), ("klarinette", -4.2, 6.2, 0.0)]
        self.m_kap = []
        for p in range(self.NPH):
            kg = Geo()
            for j, (was, du, v, w) in enumerate(kap): I.add(kg, V.musikant(500 + j, was, p / self.NPH + 0.13 * j), MB @ I.tr(du + UK + 12.0, v, 0.35) @ I.rz(w))
            self.m_kap.append(R.mesh(kg))
        fb += [(du + UK + 12.0, v) for (_, du, v, _) in kap]; sk += [WB((du + UK + 12.0, v, 0.35)) for (_, du, v, _) in kap]
        def winker(v, k):
            """Mengenfigur, die winkt (Runde 3: natuerlicher): der haengende rechte Arm der Grundfigur wird ENTFERNT, der winkende setzt an der Schulter an –
            Oberarm schraeg hoch, der Unterarm pendelt ueber dem Ellbogen; Frauen mit Tuch, das der Hand nachweht. k = Phase von NWK."""
            f0 = SL.buerger(v); dd = f0.data().reshape(-1, 3, 10); P = dd[:, :, :3].astype(float); sh = np.array((0.0, -0.225, 1.42)); el0 = np.array((0.0, -0.24, 1.12)); ha0 = np.array((0.067, -0.235, 0.858))
            def nah_(a_, b_, r_): d_ = b_ - a_; u_ = np.clip(((P - a_) @ d_) / (d_ @ d_), 0, 1); return np.linalg.norm(P - (a_ + u_[..., None] * d_), axis=-1) < r_
            weg = (nah_(sh, el0, 0.066) | nah_(el0, ha0, 0.060)).all(1); f = Geo(); I.add(f, dd[~weg].reshape(-1, 10))
            ph = 2 * math.pi * k / self.NWK; c_ = (0.86, 0.84, 0.78) if v == 2 else (0.30, 0.26, 0.26) if v == 3 else (0.20, 0.20, 0.23) if v == 0 else (0.62, 0.60, 0.52) if v == 4 else (0.74, 0.70, 0.60)
            n1 = np.array((0.30, -0.50 - 0.07 * math.sin(ph), 0.80 + 0.10 * (v % 2))); el = sh + 0.30 * n1 / np.linalg.norm(n1); th = 0.10 + (0.50 + 0.08 * (v % 3)) * math.sin(ph + (0.30 * math.sin(ph) if drei.LOOK else 0.0)); n2 = np.array((0.22, math.sin(th), math.cos(th))); ha = el + 0.27 * n2 / np.linalg.norm(n2)
            I.limb(f, tuple(sh), tuple(el), 0.054, 0.047, c_, 9); I.limb(f, tuple(el), tuple(ha), 0.047, 0.040, c_, 9); f.sphere(tuple(el), 0.047, c_, 0.0, 8, 5); f.sphere(tuple(ha), 0.046, LF.HAUT, 0.0, 9, 6)
            if v in (2, 3):                                                                                                              # Taschentuch: weht der Hand nach
                d_ = -0.12 * math.cos(ph); t0 = ha + (0.0, 0.0, 0.03); Q_ = [tuple(t0 + (0.0, -0.05, 0.0)), tuple(t0 + (0.0, 0.05, 0.0)), tuple(t0 + (0.02, 0.06 + d_, 0.15)), tuple(t0 + (-0.02, -0.06 + d_, 0.13))]; f.quads([Q_, Q_[::-1]], (0.95, 0.95, 0.93))
            return f
        self.NWK = 30 if drei.LOOK else 10                                                                                              # Runde 9: 30 statt 10 Phasen (kein Stufenruckeln)
        self.m_wink = [[R.mesh(winker(v, k)) for k in range(self.NWK)] for v in (0, 1, 2, 3, 4)]; self.menge = []; fb = np.array(fb)
        for i in range(900):
            u = float(np.clip(r.normal(8, 30), -66, 66)); v = 2.9 + 7.8 * r.random() ** 1.25; p = mid + ge * u + gn * v
            if float(np.min(np.hypot(fb[:, 0] - u, fb[:, 1] - v))) < (1.5 if abs(u - UK) > 8.5 else 2.2) or (abs(u - UK) < 1.6 and v > 5.0) or (abs(u - UK) < 8.0 and v < 6.2): continue        # Gasse fuer die Kamera, Platz fuer die Nahgruppen
            if any(math.hypot(m_[8] - u, m_[9] - v) < 0.62 for m_ in self.menge): continue
            if len(self.menge) >= 470: break
            vv = int(r.choice([0, 1, 2, 2, 2, 3, 3, 4])); self.menge.append((float(p[0]), float(p[1]), vv, r.uniform(0, 6.283), r.uniform(2.2, 3.4), 0.68 if vv == 4 else r.uniform(0.92, 1.06), r.random() < 0.7, r.uniform(-0.25, 0.25), u, v))
        sk += [(m_[0], m_[1], bz + 0.35) for m_ in self.menge]
        self._hinterland(g, Q, h_); kg = Geo(); bo_ = Q(0.0, 0.0); wl = lambda az, a_, b_, c_: 0.5 + 0.28 * math.sin(math.radians(az) * a_ + c_) + 0.22 * math.sin(math.radians(az) * b_ + 2.0 * c_)
        heimat.kamm(kg, bo_, 2700.0, -212.0, -72.0, lambda az: bz + 30.0 + 75.0 * wl(az, 9.0, 23.0, 1.3), (0.60, 0.67, 0.70), 120, bz - 40.0, (0.54, 0.62, 0.66))           # ferne Hoehen im Dunst (Sinnbild)
        heimat.kamm(kg, bo_, 1700.0, -212.0, -72.0, lambda az: bz + 8.0 + 34.0 * wl(az, 14.0, 37.0, 0.4), (0.50, 0.58, 0.52), 160, bz - 40.0, (0.40, 0.50, 0.44))            # naeherer Waldsaum
        self.m_kamm = R.mesh(kg)
        self.m_fest = R.mesh(g); self.m_sk = R.mesh(heimat.schattenkoerper(sk)); self.m_dampf = R.dampf(0.94); self.bahnhof_ort = Q(0.0, 5.0, 0.35); self.spruch = Q(UK, 1.43, 1.56)
        self.m_bub = [R.mesh(SL.buerger(4, 2 * math.pi * k / 8)) for k in range(8)]

    def _hinterland(self, g, Q, h_):
        """Tiefe HINTER dem Zug (v < -12; ANGENOMMEN, Sinnbild fuer das Land um Schwandorf im Erntemonat August): Ladestrasse mit Gueterschuppen, Signal,
        Telegrafenmasten, Feldweg mit Obstbaeumen, Feldstreifen (Stoppel mit Garbenhocken, Ruebe, Klee, Brache), Hecken, Pappelreihe, Weiler, Waeldchen."""
        r = np.random.default_rng(1914); bz = self.bz; gw = self.gw
        def B(u, v, dz=0.0): x, y, _ = Q(u, v); return (x, y, h_(x, y) + dz)
        def flaeche(u0, u1, v0, v1, dz, col, st=10.0):
            nu = max(1, int(math.ceil((u1 - u0) / st))); nv = max(1, int(math.ceil((v1 - v0) / st))); U = np.linspace(u0, u1, nu + 1); V_ = np.linspace(v0, v1, nv + 1)
            g.quads([[B(U[i], V_[j], dz), B(U[i + 1], V_[j], dz), B(U[i + 1], V_[j + 1], dz), B(U[i], V_[j + 1], dz)] for i in range(nu) for j in range(nv)], col)
        # ---- Bahn: Ladestrasse, Gueterschuppen mit Rampe, Waerterhaus, Signal, Telegrafenmasten
        flaeche(-30.0, 90.0, -23.0, -12.6, 0.06, (0.60, 0.56, 0.48), 8.0)
        sch = Geo(); sch.box((-12.0, -3.6, 0.0), (12.0, 3.6, 1.1), (0.52, 0.50, 0.47)); sch.box((-11.0, -3.0, 1.1), (11.0, 3.0, 4.6), (0.46, 0.33, 0.21))
        for x0 in (-7.5, 0.0, 7.5):
            for sy in (-3.03, 3.03): sch.box((x0 - 1.3, min(sy, sy * 0.99), 1.1), (x0 + 1.3, max(sy, sy * 0.99), 3.6), (0.30, 0.22, 0.15))
        sch.quads([[(-12.6, -4.6, 4.3), (12.6, -4.6, 4.3), (12.6, 0.0, 6.1), (-12.6, 0.0, 6.1)], [(12.6, 4.6, 4.3), (-12.6, 4.6, 4.3), (-12.6, 0.0, 6.1), (12.6, 0.0, 6.1)]], (0.45, 0.30, 0.25))
        sch.tris(np.array([[(-11.0, -3.0, 4.6), (-11.0, 3.0, 4.6), (-11.0, 0.0, 5.85)], [(11.0, 3.0, 4.6), (11.0, -3.0, 4.6), (11.0, 0.0, 5.85)]]), (0.46, 0.33, 0.21))
        for kx in (-9.0, -6.5, 5.0): sch.box((kx - 0.5, 3.75, 1.1), (kx + 0.5, 4.45, 1.8), (0.55, 0.42, 0.26))                                   # Kisten auf der Rampe
        x, y, z = B(40.0, -17.4); I.put(g, sch, x, y, z - 0.05, gw)
        def haus(l, b, h, wand, dach, first=1.9):
            k = Geo(); k.box((-l / 2, -b / 2, 0.0), (l / 2, b / 2, h), wand); o = 0.35
            k.quads([[(-l / 2 - o, -b / 2 - o, h - 0.15), (l / 2 + o, -b / 2 - o, h - 0.15), (l / 2 + o, 0.0, h + first), (-l / 2 - o, 0.0, h + first)], [(l / 2 + o, b / 2 + o, h - 0.15), (-l / 2 - o, b / 2 + o, h - 0.15), (-l / 2 - o, 0.0, h + first), (l / 2 + o, 0.0, h + first)]], dach)
            k.tris(np.array([[(-l / 2, -b / 2, h), (-l / 2, b / 2, h), (-l / 2, 0.0, h + first * 0.93)], [(l / 2, b / 2, h), (l / 2, -b / 2, h), (l / 2, 0.0, h + first * 0.93)]]), wand)
            for xx in np.arange(-l / 2 + 1.4, l / 2 - 1.0, 2.4):
                for sy in (-1, 1): k.box((xx - 0.4, sy * b / 2 - 0.03, h * 0.42), (xx + 0.4, sy * b / 2 + 0.03, h * 0.42 + 1.1), (0.20, 0.22, 0.26))
            k.box((l * 0.22 - 0.3, -0.3, h + first * 0.5), (l * 0.22 + 0.3, 0.3, h + first + 0.7), (0.55, 0.36, 0.30)); return k
        x, y, z = B(4.0, -18.5); I.put(g, haus(6.5, 5.0, 3.0, (0.86, 0.80, 0.66), (0.58, 0.28, 0.21), 1.6), x, y, z - 0.05, gw)                   # Waerterhaus
        x, y, z = Q(34.0, -2.3, self.zq(34.0)); I.limb(g, (x, y, z), (x, y, z + 6.5), 0.09, 0.07, (0.85, 0.85, 0.82), 6); g.sphere((x, y, z + 6.6), 0.12, (0.80, 0.12, 0.10), 0.0, 6, 4)
        d_ = np.array((self.ge[0], self.ge[1], 0.0)); a0 = np.array((x, y, z + 5.9)); a1 = a0 + d_ * 1.5 + np.array((0, 0, 0.75)); I.limb(g, tuple(a0), tuple(a1), 0.11, 0.11, (0.82, 0.14, 0.11), 4)   # Fluegel auf „Fahrt frei“
        for u in np.arange(-170.0, 215.0, 42.0):
            x, y, z = B(u + 9.0, -12.2); I.limb(g, (x, y, z), (x, y, z + 7.4), 0.11, 0.08, (0.30, 0.23, 0.17), 6)
            for hz in (6.3, 6.9):
                p0 = np.array((x, y, z + hz)) - np.array((self.gn[0], self.gn[1], 0.0)) * 0.75; p1 = np.array((x, y, z + hz)) + np.array((self.gn[0], self.gn[1], 0.0)) * 0.75; I.limb(g, tuple(p0), tuple(p1), 0.05, 0.05, (0.26, 0.20, 0.15), 4)
                for q_ in (p0, p1): g.sphere((q_[0], q_[1], q_[2] + 0.10), 0.07, (0.92, 0.93, 0.90), 0.0, 5, 3)
        # ---- Feldweg, Felder in Streifen (Gewanne), Raine dazwischen
        flaeche(-300.0, 380.0, -28.5, -25.5, 0.10, (0.70, 0.64, 0.52), 10.0)
        FARB = [((0.76, 0.66, 0.36), "stoppel"), ((0.80, 0.69, 0.33), "korn"), ((0.36, 0.45, 0.22), "wiese"), ((0.29, 0.43, 0.21), "ruebe"), ((0.47, 0.37, 0.27), "brache"), ((0.40, 0.47, 0.25), "klee"), ((0.72, 0.63, 0.38), "stoppel")]
        grenzen = [-31.0, -92.0, -165.0, -250.0, -350.0, -470.0]; hocken = Geo(); I.limb(hocken, (0, 0, 0), (0, 0, 1.25), 0.50, 0.10, (0.80, 0.68, 0.36), 6); nh = 0
        for j in range(len(grenzen) - 1):
            v1, v0 = grenzen[j] - 1.5, grenzen[j + 1] + 1.5; u = -300.0 - 30.0 * j
            while u < 380.0 + 40.0 * j:
                br_ = float(r.uniform(26.0, 64.0)) * (1.0 + 0.25 * j); col, art = FARB[int(r.integers(len(FARB)))]; col = np.array(col) * float(r.uniform(0.92, 1.06)); col = (col * 0.62 + np.array((0.40, 0.40, 0.23)) * 0.38) if drei.LOOK else col   # Runde 7d: Gewanne naeher an den Grundton – aus der Hoehe standen sie als hartes Schachbrett im weichen Land
                flaeche(u, u + br_ - 2.5, v0, v1, 0.20, tuple(col), 12.0)
                if art in ("ruebe", "brache", "korn"):                                                                                                 # Reihen quer zum Gleis
                    for uu in np.arange(u + 2.0, u + br_ - 4.0, 4.5): flaeche(uu, uu + 1.7, v0 + 1.0, v1 - 1.0, 0.29, tuple(col * (0.80 if art != "korn" else 0.90)), 12.0)
                if art == "stoppel" and j < 3:                                                                                                         # Garbenhocken in Reihen (Erntezeit)
                    for uu in np.arange(u + 5.0, u + br_ - 6.0, 8.0):
                        for vv in np.arange(v0 + 5.0, v1 - 4.0, 9.0):
                            if nh < 420: x, y, z = B(uu + float(r.uniform(-0.8, 0.8)), vv + float(r.uniform(-0.8, 0.8)), 0.2); I.put(g, hocken, x, y, z, 0.0, float(r.uniform(0.9, 1.15))); nh += 1
                u += br_
        # ---- Baeume: Obstbaeume am Feldweg, Hecken an den Gewanngrenzen, Pappelreihe, Waeldchen; Weiler
        arten = [SW.laubbaum(r, gr_) for gr_ in (0.8, 1.0, 1.25)] + [SW.laubbaum(r, 1.0, obst=True)]
        pap = Geo(); I.limb(pap, (0, 0, 0), (0, 0, 5.0), 0.22, 0.14, (0.27, 0.20, 0.14), 6)
        if drei.LOOK: import natur; pap = natur.pappel(np.random.default_rng(77), 17.5, (0.20, 0.34, 0.15), 1)
        for k in range(0 if drei.LOOK else 6): b_ = Geo(); b_.sphere((0, 0, 0), 1.0, np.array((0.20, 0.34, 0.15)) * (0.85 + 0.06 * k), 0.0, 8, 6); I.add(pap, b_, I.tr(0, 0, 4.0 + 2.3 * k) @ I.sc(1.5 - 0.16 * k, 1.5 - 0.16 * k, 2.1))
        def setz(m, u, v, s=1.0): x, y, z = B(u, v); I.put(g, m, x, y, z - 0.1, float(r.uniform(0, 6.28)), s * float(r.uniform(0.88, 1.12)))
        for u in np.arange(-290.0, 370.0, 15.0):
            if not 22.0 < u < 60.0: setz(arten[3], u + float(r.uniform(-2, 2)), -30.6, 1.15)
        for u in np.arange(-260.0, 340.0, 7.0):
            if r.random() < 0.7: setz(arten[int(r.integers(2))], u, -92.0 + float(r.uniform(-1.5, 1.5)), 0.55)                                     # Hecke
        for u in np.arange(70.0, 330.0, 11.0): setz(pap, u, -166.0 + float(r.uniform(-1, 1)))
        for u in np.arange(-330.0, -120.0, 11.0): setz(pap, u, -251.0 + float(r.uniform(-1, 1)))
        for i in range(70): setz(arten[int(r.integers(3))], float(r.uniform(-230.0, -110.0)), float(r.uniform(-160.0, -100.0)), 1.5)                  # Waeldchen links
        for i in range(60): setz(arten[int(r.integers(3))], float(r.uniform(190.0, 330.0)), float(r.uniform(-330.0, -260.0)), 1.6)
        for (u, v, l, w_) in ((-30.0, -128.0, 16.0, 0.2), (-8.0, -140.0, 12.0, 1.7), (-44.0, -150.0, 18.0, 0.1), (-20.0, -160.0, 10.0, 1.5), (12.0, -124.0, 13.0, 0.3), (110.0, -215.0, 17.0, 0.5), (132.0, -226.0, 12.0, 2.0), (95.0, -232.0, 14.0, 0.4)):
            x, y, z = B(u, v); I.put(g, haus(l, 8.0, 4.4, (0.90, 0.86, 0.74), (0.60, 0.29, 0.21), 3.0), x, y, z - 0.1, gw + w_)
            for k in range(3): setz(arten[int(r.integers(4))], u + float(r.uniform(-14, 14)), v + float(r.uniform(-12, 12)))

    # ---------------------------------------------------------------- Hilfen
    def _imweg(self, x, y):
        """Liegt der Punkt im Zulauf der Freiwilligen (Streifen marktaufwaerts hinter der Schlange) oder im Abgang?"""
        p = np.linalg.inv(self.MT) @ np.array((x, y, self.tisch[2], 1.0)); return (abs(p[0] - 6.0) < 2.2 and p[1] < 1.0) or (abs(p[0]) < 4.5 and abs(p[1]) < 4.5)
    def _frei(self, m):
        R = self.R; sv = R._svao.pop(id(m[0]), None)
        if sv is not None: sv.release()
        vbo = R._vbo.pop(id(m[0]), None); m[0].release()
        if vbo is not None: vbo.release()
    def _welt(self, name, geo, M):
        """Je Bild neu gebaute Figur: in Weltkoordinaten backen (damit sie auch in die Schattenkarte kann), altes Netz freigeben."""
        alt = self.tmp.get(name)
        if alt is not None: self._frei(alt)
        w = Geo(); I.add(w, geo, M); m = self.R.mesh(w); self.tmp[name] = m; self.dyn.append(m); return m
    def _aufraeumen(self, n0, praefix):
        k = n0
        while (praefix + str(k)) in self.tmp: self._frei(self.tmp.pop(praefix + str(k))); k += 1
    def _fest(self, key, bau):
        if key not in self.cache: self.cache[key] = self.R.mesh(bau())
        return self.cache[key]
    def _winker(self, typ, art, geste, ph, ort_, w):
        """Ausgearbeitete Figur auf dem Bahnsteig in einer Phase ihrer Geste, in Weltkoordinaten."""
        n_ = (1 if drei.LOOK else 2) + int(V._v(art, 2) * 2) % 2; a_ = 2 * math.pi * (n_ * ph + V._v(art, 1)); s = math.sin(a_); c = math.cos(a_); kw = {}       # eigener Takt: 2 oder 3 Schwuenge je Schleife, eigene Phase
        kind = typ in ("bub", "maedel"); h = (1.18 + 0.16 * V._v(art, 5) if typ == "maedel" else 1.16 + 0.20 * V._v(art, 5) if kind else 1.56 + 0.10 * V._v(art, 5) if typ in ("frau", "baeuerin") else 1.64 + 0.17 * V._v(art, 5)); S_ = h / 1.75
        # Winken AUS DER SCHULTER (Runde 3): die Hand schwingt in einem flachen Bogen seitlich ueber dem Kopf hin und her, der Ellbogen gibt nach (Zwei-Gelenk-Arm);
        # Weite und Hoehe je Figur verschieden; der Kopf geht leicht mit, die Linke haengt oder liegt am Rock.
        wt = 0.19 + 0.09 * V._v(art, 3); hz = 1.74 + 0.10 * V._v(art, 4)
        if drei.LOOK:                                                               # Runde 9: Schwung mit Nachgeben an den Umkehrpunkten, die Weite atmet ueber die Schleife (mal gross, mal klein), Hand kippt aus dem Handgelenk nach
            s = math.sin(a_ + 0.32 * math.sin(a_)); wt = wt * (0.80 + 0.22 * math.cos(2 * math.pi * (ph + V._v(art, 6)))); hz = hz + 0.03 * math.sin(2 * math.pi * (ph + V._v(art, 7)))
        hand = (S_ * 0.22, S_ * (-0.36 + wt * s), S_ * (hz + 0.05 * math.cos(2 * a_)))
        if geste in ("tuch", "wink", "kappe", "hut"): kw = dict(h=h, reach=(None, hand), arms=((0.12, 0.25), (0.0, 0.0)), turn=-0.05 + 0.05 * s, nod=-0.10, lean=-0.02, kopf="" if geste in ("kappe", "hut") else None)
        elif geste == "weint": kw = dict(reach=(None, (0.17, -0.06, 1.40 + 0.01 * s)), pole=(None, (0.3, -0.6, -1.0)), nod=0.32)
        elif geste == "blumen": kw = dict(h=h, reach=(None, (S_ * 0.26, S_ * (-0.26 + 0.07 * s), S_ * (1.66 + 0.05 * c))), nod=-0.12)
        elif geste == "reicht": q = I.lokal(self.reich_p, ort_[0], ort_[1], ort_[2], self.gw + w); kw = dict(reach=(None, tuple(q)), nod=-0.35, lean=0.06)
        f = V.zivil(art, typ, **kw)
        if geste == "tuch": V.tuch(f, 1, True, -0.09 * c)
        elif geste == "weint": V.tuch(f, 1, False)
        elif geste in ("blumen", "reicht"): V.strauss(f, 1, art)
        elif geste in ("kappe", "hut"):
            h = Geo(); h.hr = f.hr; hd = np.asarray(f.hands[1], float); h.Hd = I.tr(hd[0], hd[1], hd[2] + 0.02) @ I.ry(-1.2) @ I.tr(0, 0, -f.hr * 0.6); V.kopfputz(h, "kappe" if geste == "kappe" else "hut"); I.add(f, h)
        g = Geo(); I.add(g, f, I.place(ort_[0], ort_[1], ort_[2], self.gw + w)); return g

    def schatten(self, nah=None):
        """Sonnenschatten: nah = None -> ganze Stadt zwischen Markt und Bahnhof (statisch); nah = (Mitte, Radius, mit_zug) -> feine Karte um den Nahbereich
        samt der je Bild gebauten Figuren (self.dyn; vorher melde_vor/bahnhof_vor aufrufen)."""
        S = self.S; R = self.R
        if nah is None: R.sonne([S.m_stadt, S.m_fein, self.L.m_klein, self.m_fest, self.m_sk, self.m_zug_sch], center=(-215.0, 150.0, 362.0), radius=450.0, soft=0.45)
        elif nah == "ohne": R.sonne([S.m_stadt, S.m_fein, self.L.m_klein, self.m_fest, self.m_sk], center=(-215.0, 150.0, 362.0), radius=450.0, soft=0.45)
        else: R.sonne([S.m_stadt, S.m_fein, self.L.m_klein, self.m_fest, self.m_sk] + ([self.m_zug_sch] if nah[2] else []) + self.dyn, center=nah[0], radius=nah[1], soft=nah[3] if len(nah) > 3 else 0.30)

    # ---------------------------------------------------------------- Meldestelle
    def person(self, m, **kw):
        """Der Freiwillige Nummer m (m = Takt, in dem er unterschreibt). MW ist Wenzl."""
        if m == self.MW: f = V.zivil(2, wenzl=True, **kw); return V.muetze_in_hand(f, 0) if kw.get("reach") is None or kw["reach"][0] is None else f
        art = 700 + 13 * m; typ = ("arbeiter", "bauer", "herr", "bauer", "arbeiter")[m % 5]; f = V.zivil(art, typ, h=1.66 + 0.15 * V._v(art, 5), **kw)
        if V._v(art, 20) < 0.45 and not kw.get("lean"): V.koffer(f, 0, V._v(art, 21) < 0.5)
        return f
    def am_tisch(self, u, m):
        """Die Handlung am Tisch (Umlauf TZ = 6 s): der Mann steht vor dem Tisch (ab 1,2), beugt sich vor und unterschreibt (1,4–4,0), richtet sich auf (bis 4,8), geht ab 5,0.
        Der Schreiber schiebt das Blatt hin, sieht zu, nickt. Rueckgabe in Tischkoordinaten: (Mann, Schreiber, Blatt, Pruefwerte)."""
        vor = sm(1.2, 1.9, u) * (1 - sm(3.9, 4.7, u)); schr = sm(1.9, 2.2, u) * (1 - sm(3.6, 3.9, u)); lauf = 0.07 * (u - 2.9) * schr; wig = 0.012 * math.sin(u * 15.0) * schr
        ziel = (0.50 + wig, -0.06 + lauf, 0.877 + 0.004 * math.sin(u * 15.0) * schr)                                                    # rechte Hand ueber dem Blatt (seine Koordinaten: er blickt zum Schreiber)
        f = self.person(m, lean=0.36 * vor, nod=0.34 * vor, reach=(None, ziel) if vor > 0.05 else None); stift = None
        if vor > 0.3: hr = np.asarray(f.hands[1], float); stift = hr + (0.035, 0.015, -0.058); I.limb(f, tuple(hr + (-0.03, -0.02, 0.07)), tuple(stift), 0.006, 0.011, (0.10, 0.10, 0.12), 5)
        nick = 0.25 * vor + 0.14 * sm(4.0, 4.4, u) * (1 - sm(4.6, 5.0, u)); schieb = 0.07 * sm(0.5, 1.2, u) * (1 - sm(4.6, 5.2, u))
        s = V.landser(None, rucksack=False, nah=True, art=5, sit=True, seat=0.46, legs_fwd=0.36, nod=nick, turn=0.0, reach=((0.36, 0.20, 0.845), (0.30 + schieb, -0.10, 0.845)), lean=0.10)
        b = Geo(); b.box((-0.11, -0.15, 0.792), (0.11, 0.15, 0.798), (0.95, 0.94, 0.88))
        for k in range(5): b.box((-0.08, -0.11 + 0.045 * k, 0.798), (0.06, -0.095 + 0.045 * k, 0.7995), (0.25, 0.25, 0.30))                           # Zeilen des Formulars
        return f, s, b, stift
    def gang_kurz(self, m, p, **kw):
        """Aufruecken um einen Platz: anderthalb kleine Schrittfolgen; Schrittweite waechst und schwindet, der Weg folgt der Schrittweite (kein Gleiten). p = 0..1 der Zeit -> (Figur, Weganteil)."""
        N = 1.5; ph = N * p; env = lambda x: min(1.0, x / 0.3, (N - x) / 0.3); e = max(0.10, env(ph)); weg = lambda x: (x * x / 0.6 if x < 0.3 else 0.15 + (x - 0.3) if x < N - 0.3 else N - 0.3 - (N - x) ** 2 / 0.6) / (N - 0.3)
        return self.person(m, walk=ph, tempo=(0.40 * e, 0.62, 0.07 * e, 0.03 * e, 0.25, 0.35, 0.03), **kw), weg(ph)
    def melde_vor(self, t, nah=True):
        """Baut die bewegten Figuren der Meldestelle fuer die Zeit t (Liste self.zeichnen); danach schatten(), dann melde_bild()."""
        S = self.S; TZ = self.TZ; n = math.floor(t / TZ); u = t - n * TZ; self.dyn = []; Z = self.zeichnen = []; M = self.MT; h_ = lambda x, y: float(S.h(x, y)); k = 0
        f, s, b, stift = self.am_tisch(u, n); self.stift = None if stift is None else (I.rz(math.pi) @ np.append(stift, 1.0))[:3] + (0.80, 0, 0)
        Z.append(self._welt("schreiber", s, M @ I.tr(-0.74, 0.0, 0.0))); Z.append(self._welt("blatt", b, M @ I.tr(0.20, 0.0, 0.0)))
        if 1.2 <= u < 5.0: Z.append(self._welt("amtisch", f, M @ I.tr(0.80, 0.0, 0.0) @ I.rz(math.pi)))
        def geht(name, m, x, y, w, weg, **kw):                                                                                           # fortlaufend Gehender: Phase aus dem Weg
            hh = 1.71 if m == self.MW else 1.66 + 0.15 * V._v(700 + 13 * m, 5); Z.append(self._welt(name, self.person(m, walk=weg / I.zyklus(h=hh), **kw), I.place(x, y, h_(x, y), w)))
        def steht(m, p, w): Z.append((self._fest(("steht", m), lambda: self.person(m)), I.place(p[0], p[1], p[2], w) @ (I.rx(0.020 * math.sin(0.9 * t + 1.7 * m)) @ I.ry(0.015 * math.sin(0.63 * t + m)) if drei.LOOK else np.eye(4))))   # Runde 7d: Wartende verlagern leicht das Gewicht (Drehpunkt an den Fuessen, Kopf wandert ~3 cm)
        # zum Tisch (0–1,2 s) und Schlange: wer im Takt n auf Platz i steht, kam von Platz i+1 (Welle von vorn nach hinten)
        P = [self.steh] + self.platz
        for i in range(self.NQ + 1):
            m = n + i; A = P[i + 1] if i < self.NQ else None; B = P[i]; t0 = 0.0 if i == 0 else 0.45 + 0.24 * i; T = 1.2 if i == 0 else 1.4; nxt = P[i - 1] if i > 0 else self.tisch; wb = math.atan2(nxt[1] - B[1], nxt[0] - B[0])
            if i == 0 and u >= 1.2: continue                                                                                             # der steht jetzt am Tisch (am_tisch)
            if i == self.NQ: continue
            if u <= t0: steht(m, A, math.atan2(B[1] - A[1], B[0] - A[0]) if i < self.NQ - 0 else wb)
            elif u >= t0 + T: steht(m, B, wb)
            else:
                f_, e = self.gang_kurz(m, (u - t0) / T); wa = math.atan2(B[1] - A[1], B[0] - A[0]); x, y = A[0] + (B[0] - A[0]) * e, A[1] + (B[1] - A[1]) * e
                Z.append(self._welt("g%d" % k, f_, I.place(x, y, h_(x, y), wa + ((wb - wa + math.pi) % (2 * math.pi) - math.pi) * sm(0.6, 1.0, e)))); k += 1
        # Zulauf: wer in spaeteren Takten dran ist, kommt den Markt herunter (1,2 m/s) und erreicht den letzten Platz, wenn die Welle dort ankommt
        (lx, ly), (dx, dy) = self.zul; tl = 0.45 + 0.24 * (self.NQ - 1) + 1.4
        for j in range(9):
            m = n + self.NQ + j; an = (m - self.NQ) * TZ + tl - TZ; d = 1.2 * (an - t)                                                  # Ankunft auf dem letzten Platz
            if d <= 0: continue
            q = self.W((lx + dx * d + 0.5 * math.sin(d * 0.21 + m), ly + dy * d)); w0 = self.at + math.atan2(dy, dx) + math.pi; geht("z%d" % j, m, q[0], q[1], w0 + 0.1 * math.cos(d * 0.21 + m), 200.0 - d)
        # Abgang: vom Tisch um die Ecke zur Sammelreihe (1,15 m/s), dort bleibt er stehen
        for j in range(0, 3):
            m = n - j; ta = t - (m * TZ + 5.0)
            if ta < 0 or m < 0: continue
            W_ = [np.array(p) for p in self.ab_weg] + [np.array(self.reihe[10 + m % 6])]; L_ = [float(np.hypot(*(W_[i + 1] - W_[i]))) for i in range(len(W_) - 1)]; d = 1.15 * ta; ges = sum(L_)
            if d >= ges: q = self.W(W_[-1]); steht(m, (q[0], q[1], h_(q[0], q[1])), self.at - math.pi / 2); continue
            i = 0; dd = d
            while dd > L_[i]: dd -= L_[i]; i += 1
            e = dd / L_[i]; p = W_[i] + (W_[i + 1] - W_[i]) * e; ri = math.atan2(*(W_[i + 1] - W_[i])[::-1]); r0 = math.atan2(*(W_[i] - W_[i - 1])[::-1]) if i > 0 else math.pi; r1 = math.atan2(*(W_[i + 2] - W_[i + 1])[::-1]) if i + 2 < len(W_) else -math.pi / 2
            dw = lambda a_, b_: (b_ - a_ + math.pi) % (2 * math.pi) - math.pi; ri = ri + dw(ri, r0) * 0.5 * (1 - sm(0.0, 0.8, dd)) + dw(ri, r1) * 0.5 * sm(L_[i] - 0.8, L_[i], dd)
            q = self.W(p); geht("a%d" % j, m, q[0], q[1], self.at + ri, d)
        for m in range(max(0, n - 12), n - 2):                                                                                            # wer schon laenger fertig ist, steht in der Reihe
            if m >= 0: q = self.W(self.reihe[10 + m % 6]); steht(m, (q[0], q[1], h_(q[0], q[1])), self.at - math.pi / 2)
        self._aufraeumen(k, "g")
    def melde_bild(self, t):
        R = self.R
        for z in self.zeichnen: R.draw(z) if not isinstance(z, tuple) or len(z) != 2 or not isinstance(z[1], np.ndarray) else R.draw(z[0], z[1])
        k = int(round(t * 30))
        for (p, j) in self.fahnen_m: R.draw(self.m_fl[j][(k // 2 + 9 * j) % 24], I.place(p[0], p[1], p[2], 2.4 + 0.25 * math.sin(t * 0.4 + j)))

    def leben(self, t, bahnhof=True):
        """Was in der Stadt von selbst geschieht (Bausteine aus stadtleben, Orte an die Meldestelle angepasst): Zuschauer, Spaziergaenger, Huehner, Kinder
        und Hund am Brunnen, Fuhrwerk (schon oben am Markt), Kaminrauch; am Bahnhof die Fahnen."""
        L, S, R = self.L, self.S, self.R; R.draw(L.m_klein); R.draw(self.m_fest); R.draw(self.m_kamm, lit=0.0)
        for (ox, oy, tx, ty, td, v, w0, w1, tempo, gr) in self.zu: R.draw(L.m_st[v], I.place(ox, oy, float(S.h(ox, oy)), w0) @ I.sc(gr, gr, gr))
        hl = L.h_leute
        for i in range(hl.n):
            if self.anker[i] is None: continue
            x, y, w, m = hl.stand(i, t, lambda i_, tt: self.anker[i_]); g_ = hl.gr[i]; R.draw(m, I.place(x, y, float(S.h(x, y)), w) @ I.sc(g_, g_, g_))
        L.h_huhn.zeichne(t, lambda i, tt: L.hof[i % len(L.hof)], z=lambda x, y: float(S.h(x, y)))
        fx, fy, fz = L.brunnen
        for j in range(3): rr = 6.5 + 0.7 * j; a = -(2.6 * t / rr) - j * 0.55; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); R.draw(L.m_kind[int(2.6 * t / 1.25 * 8 + j * 3) % 8], I.place(x, y, float(S.h(x, y)), a - math.pi / 2) @ I.sc(0.64, 0.64, 0.64))
        rr = 7.0; a = -(2.6 * t / rr) - 2.2; x, y = fx + rr * math.cos(a), fy + rr * math.sin(a); R.draw(L.m_hund[int(2.6 * t / 0.9 * 8) % 8], I.place(x, y, float(S.h(x, y)), a - math.pi / 2))
        x, y, z, an, weg = L.fuhrwerk(t + 86.0); R.draw(L.m_wagen, I.place(x, y, z, an)); R.draw(L.m_paar[int(weg / 1.7 * 12) % 12], I.place(x + math.cos(an) * 4.3, y + math.sin(an) * 4.3, z, an))
        for i, p in enumerate(L.rauch):
            for j in range(6): u = ((t * 0.10 + j / 6.0 + i * 0.37) % 1.0); w_ = 0.5 * math.sin(t * 0.7 + j * 2.1 + i); R.draw(L.m_rauch, I.place(p[0] - 6.0 * u * u + w_ * u, p[1] + 7.0 * u * u, p[2] + 0.2 + 6.0 * u, 0.0, 0.3 + 1.8 * u), alpha=0.16 * min(1.0, u * 8) * (1 - u) ** 1.5, lit=0.35, depth_write=False)
        k = int(round(t * 30))
        for (p, j) in self.fahnen_b: R.draw(self.m_fl[j][(k // 2 + 7 * j + 3) % 24], I.place(p[0], p[1], p[2], 2.4 + 0.25 * math.sin(t * 0.4 + j)) @ I.sc(1.25, 1.25, 1.25))

    # ---------------------------------------------------------------- Bahnhof
    def zug_weg(self, ab): return 0.0 if ab <= 0 else 0.5 * 0.42 * min(ab, 14.0) ** 2 + max(0.0, ab - 14.0) * 0.42 * 14.0                        # faehrt langsam an (0,42 m/s²), nach 14 s gleichmaessig
    def bahnhof_bild(self, t, ab=0.0, nah=True):
        """ab = Sekunden seit der Abfahrt (<= 0: der Zug steht). nah: ausgearbeitete Fensterleute an den drei Wagen beim Spruch."""
        R = self.R; w = self.zug_weg(ab); gw = self.gw; Q = self.Q; ph = int(t * 1.35 * self.NPH) % self.NPH; UK = self.UK
        x, y, z = Q(46.0 + w, 0.0, self.zq(46.0 + w) - 0.10); R.draw(self.m_lok, I.place(x, y, z, gw)); (self.fw.zeichne(I.place(x, y, z, gw) @ LB.LOK_M, w) if self.fw is not None else None)
        for k in range(self.NW):
            uu = UK + 11.2 - 11.2 * k + w; dz = self.zq(uu) - 0.10; x, y, z = Q(uu, 0.0, dz); Mw = I.place(x, y, z, gw); R.draw(self.m_wag[self.wag[k][0]], Mw)
            if k in self.m_fl_nah: R.draw(self.m_fl_nah[k][((int(round(t * 30.0)) // 2 + 7 * k) % self.NFL) if self.NFL != self.NPH else (ph + 3 * k) % self.NPH], Mw)
            else:
                for j, i in enumerate(self.wag[k][1]): p_ = t * 2.6 + k * 1.3 + j * 2.1; x2, y2, z2 = Q(uu + FENSTER[i], 1.60, 2.86 + dz); R.draw(self.m_kopf, I.place(x2, y2, z2, gw) @ I.rx(0.12 * math.sin(p_)))   # Kopf und Schultern DRAUSSEN, der Rumpf kreuzt die Fensterebene in der Oeffnung
        for j in range(8): u = ((t * 0.30 + j / 8.0) % 1.0); st = min(1.0, max(ab, 0.0) / 8.0); x, y, z = Q(49.3 + w - (2.0 + 7.0 * st) * u * 4.0, 0.0, self.zq(46.0 + w) + 4.4 + 9.0 * u); R.draw(self.m_dampf, I.place(x, y, z, 0.0, 0.8 + (3.4 + 1.5 * st) * u), alpha=0.46 * (1 - u), lit=0.6, depth_write=False)
        zx, zy, _ = Q(46.0 + w - 30.0, 0.0, 0.0); w0 = self.gw - math.pi / 2; dreh = min(1.0, max(ab, 0.0) / 6.0)
        for (x, y, v, ph_, f, gr, winkt, dw, u, vv) in self.menge:                              # die Menge schaut dem Zug nach und winkt
            k = int(((t * f * 0.36 + ph_ / 6.2832) % 1.0) * self.NWK) % self.NWK if winkt else 0;           # jede Figur in ihrem eigenen Takt (0,8–1,25 s je Schwung)
            wi = w0 + ((math.atan2(zy - y, zx - x) - w0 + math.pi) % (2 * math.pi) - math.pi) * dreh * 0.8
            R.draw(self.m_wink[v][k] if winkt and v < 5 else self.L.m_st[v], I.place(x, y, self.bz + 0.35, wi + dw) @ I.sc(gr, gr, gr))
        for i, ms in enumerate(self.m_nah_b): R.draw(ms[(int(round(t * 30.0)) // 2 if self.NB != 24 else int(round(t * 10.0))) % self.NB])
        R.draw(self.m_kap[int(t * 2.0 * self.NPH) % self.NPH])
        for j in range(2):                                                                      # zwei Buben laufen am Bahnsteigrand hinter der Menge entlang
            s = (t * 2.4 + 31.0 * j) % 96.0 - 48.0; x, y, z = Q(s, 10.2 + 0.25 * math.sin(s * 0.3 + j), 0.35); R.draw(self.m_bub[int(abs(t * 2.4) / 1.25 * 8 + 3 * j) % 8], I.place(x, y, z, gw) @ I.sc(0.66, 0.66, 0.66))

    # ---------------------------------------------------------------- freie Strecke: der Zug ist schon ein Stueck aus der Stadt (Runde 3, statt des Dorfs von oben)
    ZUG_V = 11.0                                                                                # m/s auf freier Strecke (40 km/h, ANGENOMMEN)
    def zug_x(self, t): return self.ZUG_V * (t - 107.0)                                         # Lok-Ursprung auf der Strecke (x nach vorn); bei 107,0 s im Ursprung des Schauplatzes
    def _strecke(self):
        """Eigener kleiner Schauplatz um den Ursprung (wird nie zusammen mit der Stadt gezeichnet): gerade Strecke auf der x-Achse durch Sommerfelder – Gewanne aus schmalen
        Streifen (reifes Korn, Stoppeln, Klee, Kartoffeln, Wiese), Telegrafenstangen, Hoefe, Doerfer mit Kirche, Hecken und Vieh (umland.land), ferne Hoehen. SINNBILD der
        Landschaft suedlich von Schwandorf (kein Kartenabbild)."""
        import reise as RS, umland as UM
        R = self.R; r = np.random.default_rng(1914); g = Geo(); FARB = [(0.76, 0.63, 0.30), (0.70, 0.60, 0.34), (0.66, 0.57, 0.36), (0.36, 0.45, 0.21), (0.31, 0.43, 0.20), (0.27, 0.37, 0.18), (0.50, 0.42, 0.28), (0.40, 0.47, 0.24), (0.78, 0.67, 0.34)]
        if drei.LOOK: FARB = [(0.62, 0.52, 0.27), (0.56, 0.49, 0.29), (0.52, 0.46, 0.30), (0.31, 0.34, 0.20), (0.28, 0.32, 0.19), (0.26, 0.29, 0.18), (0.40, 0.33, 0.23), (0.34, 0.35, 0.21), (0.64, 0.55, 0.29)]   # gedeckter: im Mittagslicht wurden die alten Toene grell
        g.quads([[(-5000, -5000, -0.6), (5000, -5000, -0.6), (5000, 5000, -0.6), (-5000, 5000, -0.6)]], (0.44, 0.50, 0.26))
        for (ya, yb) in ((5.0, 150.0), (150.0, 330.0), (330.0, 560.0), (560.0, 900.0), (900.0, 1500.0), (-140.0, -5.0), (-300.0, -140.0), (-520.0, -300.0), (-900.0, -520.0)):
            x = -1500.0
            while x < 1500.0:
                W = float(r.uniform(130, 280)); n = int(r.integers(7, 15)) if drei.LOOK else int(r.integers(3, 8)); laengs = r.random() < 0.45; K = np.sort(np.concatenate([[0.0, 1.0], r.uniform(0.08, 0.92, n - 1)])); k0 = int(r.integers(len(FARB)))
                for i in range(n):
                    c = np.array(FARB[(k0 + i * (2 + i % 3)) % len(FARB)]) * r.uniform(0.92, 1.06)
                    if laengs: q = [(x, ya + (yb - ya) * K[i], 0.0), (x + W, ya + (yb - ya) * K[i], 0.0), (x + W, ya + (yb - ya) * K[i + 1], 0.0), (x, ya + (yb - ya) * K[i + 1], 0.0)]
                    else: q = [(x + W * K[i], ya, 0.0), (x + W * K[i + 1], ya, 0.0), (x + W * K[i + 1], yb, 0.0), (x + W * K[i], yb, 0.0)]
                    g.quads([q], tuple(c))
                    if drei.LOOK and -150.0 < ya < 150.0:                                                # Runde 7d: Nahfelder mit Struktur – Saat-/Stoppelreihen als breite Baender, auf Stoppeln Getreidehocken in Reihen (Ernte 1914)
                        ki = (k0 + i * (2 + i % 3)) % len(FARB); xa, xb = q[0][0], q[1][0]; y0_, y1_ = q[0][1], q[2][1]; gelb = ki in (0, 1, 2, 8)
                        if (xb - xa) > (y1_ - y0_):
                            for yy in np.arange(y0_ + 1.5, y1_ - 2.5, 4.4): g.quads([[(xa + 0.6, yy, 0.045), (xb - 0.6, yy, 0.045), (xb - 0.6, yy + 1.8, 0.045), (xa + 0.6, yy + 1.8, 0.045)]], tuple(c * (0.95 if gelb else 0.93)))
                        else:
                            for xx in np.arange(xa + 1.5, xb - 2.5, 4.4): g.quads([[(xx, y0_ + 0.6, 0.045), (xx + 1.8, y0_ + 0.6, 0.045), (xx + 1.8, y1_ - 0.6, 0.045), (xx, y1_ - 0.6, 0.045)]], tuple(c * (0.95 if gelb else 0.93)))
                        if ki in (0, 8) and abs(0.5 * (y0_ + y1_)) > 14.0:
                            for xx in np.arange(xa + 4.0, xb - 3.0, 7.5):
                                for yy in np.arange(max(y0_ + 4.0, -146.0) if y0_ < 0 else y0_ + 4.0, y1_ - 3.0, 6.0):
                                    if abs(yy) < 12.0: continue
                                    px_, py_ = xx + float(r.uniform(-1.2, 1.2)), yy + float(r.uniform(-1.0, 1.0)); hc = np.array((0.74, 0.60, 0.30)) * float(r.uniform(0.88, 1.06))
                                    I.limb(g, (px_, py_, 0.0), (px_, py_, 1.15), 0.50, 0.14, tuple(hc), 7); g.sphere((px_, py_, 1.17), 0.20, tuple(hc * 0.86), 0.0, 6, 4)
                x += W
        RS.boden(g, -1500, -5.0, 1500, 5.0, RS.SCHOTTER, 3.0, 0.02, 0.06); RS.gleis(g, -1500, 1500, 0.0, 0.0, 0.0, bett=False)
        for xs in np.arange(-1480, 1500, 55.0): I.limb(g, (xs, 7.0, 0.0), (xs, 7.0, 7.5), 0.12, 0.08, (0.30, 0.22, 0.14), 6); g.box((xs - 0.8, 6.95, 6.8), (xs + 0.8, 7.05, 6.92), (0.30, 0.22, 0.14))
        for i in range(420): x, y = r.uniform(-1400, 1400), float(r.choice([r.uniform(-40, -9), r.uniform(9, 40)])); g.sphere((x, y, 0.05), r.uniform(0.3, 0.8), np.array((0.36, 0.42, 0.18)) * r.uniform(0.7, 1.15), 0.0, 6, 4)   # Kraut am Bahndamm
        if drei.LOOK:                                                                           # Runde 7d: Vieh auf den Nahfeldern suedlich der Bahn (der Heckenstreifen dort ist frei geraeumt)
            r2 = np.random.default_rng(77)
            for xk in np.arange(-1400.0, 1400.0, 46.0):
                cx_, cy_ = xk + float(r2.uniform(-12, 12)), float(r2.uniform(-78.0, -42.0)); fk = ((0.50, 0.43, 0.35), (0.62, 0.50, 0.34), (0.36, 0.26, 0.19), (0.78, 0.74, 0.66))
                for j in range(int(r2.integers(2, 6))): I.put(g, LB.kuh(grast=r2.random() < 0.75, farbe=fk[int(r2.integers(4))]), cx_ + float(r2.uniform(-8, 8)), cy_ + float(r2.uniform(-7, 7)), 0.0, float(r2.uniform(0, 6.28)))
        self.m_str = [R.mesh(g)] + list(UM.land(R, 1914, -1300.0, 1300.0, frei=34.0, verbot=(-135.0, -34.0) if drei.LOOK else None)[:2])
        wl = lambda az, a_, b_, c_: 0.5 + 0.28 * math.sin(math.radians(az) * a_ + c_) + 0.22 * math.sin(math.radians(az) * b_ + 2.0 * c_); k = Geo()
        heimat.kamm(k, (0, 0), 3300.0, 0, 360, lambda az: 40.0 + 110.0 * wl(az, 9.0, 23.0, 1.3), (0.60, 0.67, 0.70), 240, -40.0, (0.54, 0.62, 0.66))
        heimat.kamm(k, (0, 0), 2300.0, 0, 360, lambda az: 14.0 + 48.0 * wl(az, 14.0, 37.0, 0.4), (0.46, 0.55, 0.46), 300, -40.0, (0.36, 0.47, 0.38)); self.m_str_k = R.mesh(k); self.m_str_w = R.mesh(RS.wolken(14, 40))
    def strecke_licht(self):
        """Runde 7d: eigener Septembermittag fuer die freie Strecke (vorher lief hier das aufgehellte Abendlicht der Stadt mit – Wiesen wurden grell gelbgruen):
        Sonne 44 Grad hoch aus Suedost, blauer Zenit, heller Dunst am Horizont; die festen Dinge (Hoefe, Hecken, Pappeln, Schober, Vieh) werfen Schatten."""
        import gemein; R = self.R; gemein.licht(R, sonne=(118.0, 44.0)); e = R.env
        e["sunCol"] = (1.02, 0.95, 0.82); e["skyCol"] = (0.44, 0.50, 0.60); e["gndCol"] = (0.27, 0.26, 0.22); e["fogCol"] = (0.80, 0.84, 0.88); e["zenith"] = (0.30, 0.47, 0.76); R.lights = []
        if not hasattr(self, "m_str"): self._strecke()
        sa = getattr(R, "_sunarg", None)
        if R._sun is None or sa is None or not sa[0] or sa[0][0] is not self.m_str[0]: R.sonne([self.m_str[0]], center=(0.0, 0.0, 0.0), radius=420.0, soft=0.5)
    def strecke_bild(self, cam, t):
        """Der Zug auf freier Strecke (faehrt nach +x): Lok mit langer Rauchfahne, die in der Luft stehen bleibt und verweht; Koepfe an den Fenstern."""
        R = self.R
        if not hasattr(self, "m_str"): self._strecke()
        R.shadow(None); R.begin(cam, fog=0.00022); e = cam.eye; R.draw(self.m_str_w, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=0.75, lit=0.0, depth_write=False); R.draw(self.m_str_k, lit=0.0)
        for m in self.m_str: R.draw(m)
        xf = self.zug_x(t); R.draw(self.m_lok, I.place(xf, 0.0, -0.10, 0.0)); (self.fw.zeichne(I.place(xf, 0.0, -0.10, 0.0) @ LB.LOK_M, xf) if self.fw is not None else None)
        for k in range(self.NW):
            xw = xf - 16.0 - 11.2 * k; R.draw(self.m_wag[self.wag[k][0]], I.place(xw, 0.0, -0.10, 0.0))
            for j, i in enumerate(self.wag[k][1]): p_ = t * 2.6 + k * 1.3 + j * 2.1; R.draw(self.m_kopf, I.place(xw + FENSTER[i], 1.60, 2.76, 0.0) @ I.rx(0.12 * math.sin(p_)))
        N = 120 if drei.LOOK else 44; T = 9.0; ad = 0.40 if drei.LOOK else 0.72                                        # Runde 7d: mehr, zartere Ballen – die Fahne liest sich als Rauch, nicht als Perlenkette
        for j in range(N):                                                                      # Rauchfahne: jeder Ballen bleibt, wo er ausgestossen wurde, steigt, waechst, verweht (reine Funktion der Zeit)
            u = (t / T + j / N) % 1.0; al = u * T; x0 = self.zug_x(t - al) + 3.3; w_ = math.sin(j * 2.4 + 0.6 * al); h1 = (math.sin(j * 12.9898) * 43758.5453) % 1.0; h2 = (math.sin(j * 78.233) * 12345.678) % 1.0
            if drei.LOOK: R.draw(self.m_dampf, I.place(x0 - 1.2 * al + 2.5 * (h2 - 0.5) * u, 0.9 * al + 0.5 * w_ * u + 3.0 * (h1 - 0.5) * u, 4.8 + (9.0 + 5.0 * h1) * u ** 0.6 + 0.5 * w_, 0.0, (1.2 + 5.5 * u ** 0.8) * (0.7 + 0.6 * h2)), alpha=0.50 * min(1.0, u * 12.0) * (1 - u) ** 1.7, lit=0.75, depth_write=False); continue
            R.draw(self.m_dampf, I.place(x0 - 1.2 * al, 0.9 * al + 0.5 * w_ * u, 4.8 + 12.0 * u ** 0.6 + 0.5 * w_, 0.0, 1.3 + 6.5 * u ** 0.8), alpha=ad * min(1.0, u * 12.0) * (1 - u) ** 1.1, lit=0.75, depth_write=False)

def Geo_h(b):
    """Hilfsobjekt fuer volk.koffer: „Hand“ 0,45 m ueber dem Bodenpunkt b (Koffer steht am Boden)."""
    g = Geo(); g.hands = [np.array((b[0], b[1], b[2] + 0.42)), np.array((b[0], b[1], b[2] + 0.42))]; return g
