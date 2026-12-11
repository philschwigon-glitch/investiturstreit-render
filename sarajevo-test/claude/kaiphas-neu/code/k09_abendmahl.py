"""k09 – Donnerstagabend: die Frist und das Mahl (11:08,0–12:03,4). Der Donnerstag vergeht, 18 Uhr: die Sonne geht sichtbar unter, 24 Stunden bis zum
Sabbat (kein Gericht, keine Hinrichtung, kein Begraebnis). Obergemach: Brot und Becher, "einer von euch", Petrus schwoert, einer geht. "Und es war Nacht."
Liegeordnung (5. Runde, nach Rueckmeldung "so lagen die auf keinen Fall da"): Festmahl nach hellenistisch-roemischer Sitte GELAGERT – Mk 14,18
(anakeimenon), Joh 13,23–25 (der Juenger "an der Brust Jesu"), Mischna Pesachim 10,1 (auch der Aermste isst am Pessach gelagert). Triklinium: Polster
in U-Form um niedrige Tische, das U nach Sueden offen. Jeder liegt SCHRAEG auf der LINKEN Seite, auf den linken Ellbogen (Kissen) gestuetzt, Kopf am
Tischrand (nicht ueber dem Tisch), Beine nach hinten aussen, rechte Hand frei; die Brust zeigt zum rechten Nachbarn ("an der Brust" = der Nachbar davor).
ANNAHMEN: Verteilung 4 – 5 – 4; Jesus als Gastgeber an zweiter Stelle der linken (westlichen) Liege, vor ihm (suedlich) der Juenger aus Joh 13,23,
hinter ihm (noerdlich) der, der geht (Joh 13,26: er reicht ihm den Bissen – also in Reichweite); Petrus am Westende der Stirnseite (Joh 13,24: er winkt
hinueber). Ort des Hauses nicht ueberliefert (gezeigt: stadt.COENACULUM, Ueberlieferung); Raum und Einrichtung frei; ungesaeuertes Flachbrot, Becher,
Schalen, Bitterkraeuter; kein Lamm auf dem Tisch (Wochenzaehlung offen). Jesus richtet sich zum Brotbrechen auf (frei). Die Tuer des Raums liegt hier
in der Westwand (am Modell: Nordseite mit Aussentreppe).
python3 code/k09_abendmahl.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen
import blase
import k_gemein as KG

A0, A1 = 668.0, 723.4       # Zeiten aus der TONSPUR (quellen/wortzeiten-588-918s.json)
T_IN, T_OUT = 692.0, 719.6  # Vollbild Innenraum (Ueberblendung je 0,8 s um diese Zeiten)
BERN = (1.0, 0.72, 0.27)
RW, RD, RH = 13.4, 11.8, 3.3  # "ein grosses Obergemach" (Mk 14,15) – die Kamera steht IM Raum (kein Puppenhaus)
TX, TY = 6.6, 7.6           # Mitte des Tisch-U
MAT, TH = 0.22, 0.36        # Hoehe der Polster, der Tische
VOR = 0.82                  # Rumpf der Gelagerten: aus der Senkrechten nach vorn (zum Tisch) geneigt – rund 35 Grad ueber der Liege, auf den Ellbogen gestuetzt
ROLL = 44.0                 # auf die linke Seite gedreht (Grad)
PHI = math.radians(30)      # Koerperachse schraeg zum Tisch: Kopf am Tisch, Fuesse nach hinten und zur Brustseite
B_LIEG = ((-0.40, -0.015), (-0.80, -0.030), math.pi); SEAT_LIEG = 0.02     # Beine nach hinten ausgestreckt (m bei 1,75; Sitzhoehe ueber der Liege)
B_ZIEL = {0: (((0.40, -0.19), (0.02, -0.19), math.pi), 0.16), 1: (((0.12, -0.40), (-0.30, -0.43), math.pi), 0.41), 12: (((0.12, -0.40), (-0.30, -0.43), math.pi), 0.41)}   # Fersensitz / kniend
BLAUE = [(0.40, 0.54, 0.80), (0.30, 0.44, 0.74), (0.54, 0.66, 0.88), (0.26, 0.38, 0.66), (0.46, 0.58, 0.80), (0.36, 0.52, 0.80)]

def _hand(d, P, linie, s):                                                                   # Schwurhand (erhobene Hand)
    d.rounded_rectangle((*P(-0.42, -0.10), *P(0.42, 0.78)), radius=int(0.2 * s), fill=blase.BERN)
    for x in (-0.33, -0.11, 0.11, 0.33): d.rounded_rectangle((*P(x - 0.09, -0.95 + 0.12 * abs(x) * 3), *P(x + 0.09, 0.0)), radius=int(0.09 * s), fill=blase.BERN)
    d.rounded_rectangle((*P(-0.80, 0.05), *P(-0.36, 0.30)), radius=int(0.1 * s), fill=blase.BERN)
blase.EXTRA["schwur"] = _hand

def lagerfigur(fn, h, roll, vor, nod, turn, arm_r=None, reach_r=None, beine=B_LIEG, seat=SEAT_LIEG, stuetz=1.0, **kw):
    """Zu Tisch gelagerte Figur (eigene Pose, k_gemein bleibt unveraendert): liegt auf der LINKEN Seite (roll Grad), Rumpf um vor aus der Senkrechten nach
    VORN geneigt (Kopf und Blick nach +x = zum Tisch), Beine nach -x ausgestreckt, linker Unterarm liegt vorn auf (Ellbogen stuetzt). Technik: die
    Pose "gelagert" von KG.gewandfigur (Rock, Drehung auf die Seite, Auflage z = 0) wird benutzt, Beine/Rumpfneigung/Kopf werden fuer diesen einen
    Aufruf an innen.figur ersetzt. Huefte bei x = y = 0."""
    s = h / 1.75; rho = math.radians(roll); hip = seat * s + 0.09 * s; ab = np.array([0.0, math.sin(rho), -math.cos(rho)]); e2 = np.array([0.0, math.cos(rho), math.sin(rho)])
    S = (innen.tr(0, 0, hip) @ innen.ry(vor) @ np.array([0, 0.245 * s, 0.50 * s, 1.0]))[:3]; l1 = 0.30 * s
    D = float(-ab @ S) - (float(-ab @ np.array([0, 0.20 * s, hip])) - 0.09 * s) - 0.062 * s; D = min(max(D, 0.05 * s), l1 * 0.98)
    v = np.array([0.80, 0, 0]) + 0.60 * e2; v /= np.linalg.norm(v); el = S + ab * D + v * math.sqrt(max(l1 * l1 - D * D, 0.0)); w = np.array([0.93, 0, 0]) - 0.37 * e2; ha = el + w / np.linalg.norm(w) * 0.30 * s
    orig = innen.figur
    def f(**k): k["beine"] = beine; k["seat"] = seat * s; k["lean"] = vor; k["nod"] = nod; return orig(**k)
    innen.figur = f
    try:
        if stuetz > 0.5: return fn(gelagert=roll, turn=turn, reach=(tuple(ha), reach_r), pole=(tuple(ab), None), arms=((0, 0), arm_r if arm_r is not None else (0.10, 0.95)), **kw)
        return fn(gelagert=roll, turn=turn, arms=((0.25, 0.8), arm_r if arm_r is not None else (0.30, 0.75)), reach=(None, reach_r) if reach_r is not None else None, **kw)
    finally: innen.figur = orig

def _wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
def _r(v, n=2): return None if v is None else round(float(v), n)

class Szene:
    name = "k09"; DUR = A1 - A0; out = "k09_abendmahl.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G
        cx, cy = stadt.COENACULUM; zc = float(G.h(cx, cy)); self.haus = (cx, cy, zc + 9.0); self.hz = zc; ZO = zc + 4.55
        # --- Haus im Modell: erleuchtete Fenster des Obergeschosses, Licht in der Tuer zur Aussentreppe, Weg des Einen ---
        g = Geo(); Rh = stadt.Rahmen(stadt.COENACULUM, -0.1); lit = (1.0, 0.72, 0.36)
        for x in (-5.0, -1.7, 1.7, 5.0):
            Rh.kiste(g, x - 0.55, -6.12, zc + 5.6, x + 0.55, -5.9, zc + 7.3, lit, 3.2); Rh.kiste(g, x - 0.55, 5.9, zc + 5.6, x + 0.55, 6.12, zc + 7.3, lit, 3.2)
        for y in (-3.0, 0.0, 3.0):
            Rh.kiste(g, 7.9, y - 0.55, zc + 5.6, 8.12, y + 0.55, zc + 7.3, lit, 3.2); Rh.kiste(g, -8.12, y - 0.55, zc + 5.6, -7.9, y + 0.55, zc + 7.3, lit, 3.2)
        self.m_fen = R.mesh(g)
        g = Geo(); Rh.kiste(g, -7.3, 6.0, ZO, -6.1, 6.30, ZO + 2.1, lit, 3.2); self.m_atuer = R.mesh(g)
        self.atuer = np.array([*Rh.P(-6.7, 6.4), ZO + 1.0]); self.p_bl = KG.Punkte(Wt, 2)
        L = [(*Rh.P(-6.7, 6.35), ZO + 1.0), (*Rh.P(-6.7, 6.7), ZO + 1.0), (*Rh.P(-5.0, 6.7), ZO + 1.0), (*Rh.P(6.2, 6.7), ZO - 3.0), (*Rh.P(8.5, 6.9), ZO - 3.0)]
        for (dx, dy) in ((11, 14), (14, 30), (12, 52), (18, 80)): q = Rh.P(dx, dy); L.append((*q, float(G.h(*q)) + 1.6))
        self.jw, self.jw_u = KG.weg(L, 0.5); self.l_jw = R.lines(self.jw)
        # --- Obergemach (eigene Kulisse im Ursprung; die Kamera bleibt darin) ---
        r = np.random.default_rng(9); ton = (0.62, 0.40, 0.26)
        g = innen.raum(RW, RD, RH, offen=(), tuer=("w", TY - 2.4, 1.0, 2.1), blatt=False, decke="holz",
                       fenster=[("n", 2.4, 0.7, 1.55, 2.35), ("n", RW - 2.4, 0.7, 1.55, 2.35)],
                       nischen=[("n", TX - 1.7, 0.6, 1.25, 1.85), ("n", TX + 1.7, 0.6, 1.25, 1.85), ("w", TY + 0.6, 0.6, 1.25, 1.85), ("w", TY + 2.6, 0.6, 1.25, 1.85), ("e", TY + 0.3, 0.6, 1.25, 1.85)])
        self.tuer = g.tuer; Lm = []
        if self.tuer is None or abs(self.tuer[0]) > 1.0: raise SystemExit("Tuer nicht in der Westwand: %r" % (self.tuer,))
        for k, q in enumerate(g.nischen):
            if k in (0, 1, 2, 4): l = innen.oellampe(); innen.put(g, l, q[0], q[1], q[2], 0.0); Lm.append((q[0] + l.flamme[0], q[1], q[2] + l.flamme[2]))
            else: innen.put(g, innen.krug(0.34), q[0], q[1], q[2], 0.6)
        innen.put(g, innen.rug(8.6, 7.4, (0.44, 0.20, 0.16)), TX, TY - 0.4, 0.0)
        pol = (0.50, 0.24, 0.18); pol2 = (0.44, 0.26, 0.30)                                   # Polster im U (offen nach Sueden)
        innen.rbox(g, (TX - 3.55, TY + 0.98, 0.0), (TX + 3.55, TY + 2.55, MAT), pol, 0.06)
        innen.rbox(g, (TX - 3.55, TY - 3.75, 0.0), (TX - 1.98, TY + 0.94, MAT), pol2, 0.06); innen.rbox(g, (TX + 1.98, TY - 3.0, 0.0), (TX + 3.55, TY + 0.94, MAT), pol2, 0.06)
        tuch = (0.80, 0.76, 0.66); self.zt = zt = TH + 0.008                                  # drei niedrige Tische im U
        innen.put(g, innen.table(4.4, 0.70, TH, innen.WOOD, cloth=tuch), TX, TY + 0.55, 0.0)
        innen.put(g, innen.table(0.70, 2.70, TH, innen.WOOD, cloth=tuch), TX - 1.55, TY - 1.25, 0.0); innen.put(g, innen.table(0.70, 2.70, TH, innen.WOOD, cloth=tuch), TX + 1.55, TY - 1.25, 0.0)
        def auf_tisch(sub, x, y, ang=0.0, s=1.0): innen.put(g, sub, TX + x, TY + y, zt, ang, s)
        for k, (x, y, was) in enumerate(((-1.50, -1.45, "oliven"), (-1.5, -2.25, "feigen"), (1.55, -0.5, "trauben"), (1.5, -2.1, "brot"), (-0.9, 0.55, "brot"), (0.9, 0.6, "feigen"), (0.0, 0.5, "oliven"), (1.9, 0.55, "trauben"), (-1.9, 0.5, "brot"))):
            auf_tisch(innen.schale(0.15, was, seed=k), x, y, 0.7 * k)
        for (x, y) in ((-1.30, -1.05), (-1.75, -1.9), (-1.4, -2.5), (1.4, -1.0), (1.72, -1.6), (1.38, -2.4), (-1.3, 0.7), (-0.5, 0.72), (0.45, 0.4), (1.35, 0.74), (-1.72, 0.1), (1.74, 0.05)): auf_tisch(innen.becher(col=ton), x, y)
        auf_tisch(innen.krug(0.30), -1.6, 0.55, 0.5); auf_tisch(innen.krug(0.30), 1.5, 0.2, 2.2); auf_tisch(innen.krug(0.26), -1.45, -2.0, 1.2)
        for (x, y) in ((-1.40, -0.02), (0.5, 0.62), (1.6, -1.3)): l = innen.oellampe(); auf_tisch(l, x, y, 0.5)
        st = innen.lampenstaender(1.25); st0 = innen.lampenstaender(0.72); self.lampen = []                                     # Lampenstaender: im U, in den Ecken
        for k, (x, y) in enumerate(((TX + 0.1, TY - 0.5), (TX - 3.9, TY + 2.9), (TX + 3.9, TY + 2.9))): q = st if k else st0; innen.put(g, q, x, y, 0.0, 0.0); self.lampen.append((x + q.flamme[0], y, q.flamme[2]))
        self.lampen.append((TX + 4.4, TY - 4.6, 2.2)); self.nischenlicht = Lm
        for (x, y, hh, a_) in ((0.7, RD - 0.7, 0.85, 0.0), (1.35, RD - 0.6, 0.70, 0.8), (RW - 0.8, RD - 0.7, 0.85, 0.5), (RW - 0.7, RD - 1.5, 0.62, 1.4), (0.6, 1.2, 0.8, 0.2)): innen.put(g, innen.krug(hh), x, y, 0.0, a_)   # Vorratskruege
        bk = Geo(); bk.revolve([(0.001, 0.02), (0.16, 0.02), (0.30, 0.16), (0.27, 0.16), (0.15, 0.05), (0.001, 0.05)], 20, (0.56, 0.42, 0.22)); innen.put(g, bk, TX + 0.9, TY - 4.3, 0.0)   # Waschbecken, Krug, Tuch
        innen.put(g, innen.krug(0.42), TX + 1.35, TY - 4.15, 0.0, 2.4); innen.rbox(g, (TX + 0.45, TY - 4.75, 0.0), (TX + 0.80, TY - 4.25, 0.035), (0.86, 0.84, 0.78), 0.012)
        self.m_raum = R.mesh(g); self.m_tuer = R.mesh(innen.tuer_antik(0.95, 2.05))
        def laib(gq, r_=0.10, halb=0): gg = Geo().sphere((0, 0, 0), 1.0, (0.80, 0.63, 0.38), 0.0, 16, 8); innen.add(gq, gg, innen.tr(0, 0, 0.03) @ innen.sc(r_, r_ * (0.55 if halb else 1.0), 0.034))
        g = Geo(); laib(g, 0.17, halb=1); self.m_halb = R.mesh(g)
        g = Geo(); innen.put(g, innen.becher(col=(0.74, 0.54, 0.24)), 0, 0, 0, 0.0, 1.9); self.m_kelch = R.mesh(g)
        # --- Plaetze: Kopfpunkt am Tisch + Richtung zum Tisch. 0 = Jesus, 1 = Petrus, 12 = der, der geht ---
        # Kopfpunkt = am Polsterrand (nie ueber der Tischplatte). Westliege von Nord nach Sued: 12 (geht spaeter), 0 Jesus, 2 (Joh 13,23), 3.
        K = {12: ((-2.14, 0.05), 0.0), 0: ((-2.14, -0.75), 0.0), 2: ((-2.14, -1.55), 0.0), 3: ((-2.14, -2.35), 0.0)}
        for k, x in zip((1, 4, 5, 6, 7), (-1.7, -0.85, 0.0, 0.85, 1.7)): K[k] = ((x, 1.14), -math.pi / 2)
        for k, y in zip((8, 9, 10, 11), (0.05, -0.75, -1.55, -2.35)): K[k] = ((2.14, y), math.pi)
        self.kleid = [None] + [BLAUE[(i * 5 + 2) % 6] for i in range(12)]
        self.kopf = [None] + [((0.84, 0.82, 0.78) if i % 3 == 0 else None) for i in range(12)]; self.bart = [None] + [((0.24, 0.19, 0.15), (0.34, 0.30, 0.27), (0.16, 0.12, 0.10))[i % 3] for i in range(12)]
        self.hoehe = [1.70] + [1.64 + 0.02 * ((i * 7) % 6) for i in range(12)]
        self.pl = []; self.ctr = []; self.kissen = []
        for i in range(13):                                                                  # Huefte so legen, dass der Kopf am Polsterrand liegt
            (hx, hy), ca = K[i]; ha = ca + PHI; g0 = self.gewand_lieg(i, ROLL, VOR, -0.92, 0.0); c_, s_ = math.cos(ha), math.sin(ha); kx, ky = g0.head[0], g0.head[1]
            px, py = TX + hx - (c_ * kx - s_ * ky), TY + hy - (s_ * kx + c_ * ky); self.pl.append((px, py, ha)); self.ctr.append(ca)
            e = g0.hands[0]; self.kissen.append((px + c_ * (e[0] - 0.20) - s_ * (e[1] + 0.03), py + s_ * (e[0] - 0.20) + c_ * (e[1] + 0.03), ha))
        g = Geo()
        for k, (x, y, w_) in enumerate(self.kissen):                                         # Kissen unter dem linken Ellbogen
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, ((0.74, 0.60, 0.34), (0.62, 0.36, 0.26), (0.70, 0.66, 0.54))[k % 3], 0.0, 16, 8), innen.place(x, y, MAT + 0.045, w_) @ innen.sc(0.25, 0.19, 0.062))
        self.m_kissen = R.mesh(g)
        self.ph = r.uniform(0, 6.283, 13); self.dyn = {}; self.kopfp = [np.array([p[0], p[1], 1.0]) for p in self.pl]
        J = self.pl[0]; jy = TY + K[0][0][1]; self.j_auf = (TX - 2.48, jy, 0.0)               # Jesus aufgerichtet: kniet auf den Fersen, Blick zum Tisch (Osten)
        self.brot0 = np.array([TX - 1.72, jy, zt]); self.kelch0 = np.array([TX - 1.62, jy + 0.38, zt])
        p1 = self.pl[1]; self.p_auf = (TX - 1.7, TY + 1.55, math.atan2(J[1] - (TY + 1.55), J[0] - (TX - 1.7)))                  # Petrus kniet aufrecht, zu Jesus gewandt
        p12 = self.pl[12]; self.g_auf = (p12[0] - 0.15, p12[1], math.pi * 0.85)                                                # der Eine steht auf (auf dem Polster)
        ty = TY - 2.4; self.gw = np.array([(self.g_auf[0], self.g_auf[1]), (TX - 3.95, p12[1] + 0.15), (TX - 4.45, p12[1] - 0.5), (TX - 4.45, ty + 0.9), (1.3, ty + 0.05), (0.25, ty), (-0.9, ty)])
        self.gw_L = float(np.sum(np.linalg.norm(np.diff(self.gw, axis=0), axis=1)))
        self.geher = KG.Geher(Wt, lambda ph: self.gewand(12, walk=ph), n=12)
        hx, hy = 1.55, 0.55; self.kelchweg = np.array([(TX - 1.62, self.kelch0[1]), (TX - hx, TY + hy), (TX + hx, TY + hy), (TX + hx, TY - 2.3)])

    # ---------- Figuren ----------
    def gewand(self, i, **kw):
        if i == 0: return KG.jesus_figur(**kw)
        return KG.gewandfigur(self.hoehe[i], self.kleid[i], kopf=self.kopf[i], bart=self.bart[i], guertel=tuple(c * 0.6 for c in self.kleid[i]), sandalen=(0.42, 0.30, 0.20), **kw)

    def gewand_lieg(self, i, roll, vor, nod, turn, **kw):
        fn = KG.jesus_figur if i == 0 else (lambda **k: self.gewand(i, **k))
        return lagerfigur(fn, self.hoehe[i] if i else 1.74, roll, vor, nod, turn, **kw)

    def ort(self, i, auf):
        """Ort (x, y, z, Winkel) der Figur i; auf 0..1 = vom Lagern zum Aufrichten."""
        p = self.pl[i]
        if auf <= 0: return (p[0], p[1], MAT, p[2])
        q = (self.j_auf, self.p_auf, self.g_auf)[(0, 1, 12).index(i)]; u = ease(min(1.0, auf / 0.7)); return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, MAT, p[2] + _wrap(q[2] - p[2]) * u)

    def zu(self, i, ziel, auf=0.0, grenze=0.95):
        """Kopfdrehung der Figur i zum Punkt ziel. Gelagert zeigt die Brust nach vorn-rechts: der Kopf blickt ohne Drehung etwa 17 Grad rechts der Koerperachse."""
        x, y, _, w = self.ort(i, auf); basis = w - 0.30 * (1.0 - min(1.0, auf / 0.6)); grenze = grenze * (0.58 + 0.42 * min(1.0, auf / 0.6)); return float(np.clip(_wrap(math.atan2(ziel[1] - y, ziel[0] - x) - basis), -grenze, grenze))

    def auf(self, i, ta):
        if i == 0: return ease(ramp(ta, 693.5, 694.6))
        if i == 1: return ease(ramp(ta, 708.1, 709.1)) * (1 - ease(ramp(ta, 714.9, 715.9)))
        if i == 12: return ramp(ta, 716.3, 717.2)
        return 0.0

    def pose(self, i, ta):
        """Haltung der Figur i zur Zeit ta (dict) oder None (sie ist als Geher unterwegs)."""
        ph = self.ph[i]; J = self.j_auf; P1 = self.pl[1]; au = self.auf(i, ta); mitte = (TX, TY - 0.6)
        turn = self.zu(i, mitte, au) * 0.55 + 0.10 * math.sin(ta * 0.5 + ph); nod = 0.03 * math.sin(ta * 0.37 + ph * 2); arm = None; reach = None; lean = 0.0
        if i == 0:
            b = ramp(ta, 694.9, 695.5); c = ramp(ta, 695.5, 695.9); f = ramp(ta, 697.0, 697.6); x, y, z, w = self.ort(0, au)
            if au >= 0.999:
                HL, HR = self.brothaende(ta); k = b * (1 - f); fx, fy = math.cos(w), math.sin(w)
                rL = np.array([x + 0.34 * fx - 0.17 * fy, y + 0.34 * fy + 0.17 * fx, MAT + 0.36]); rR = np.array([x + 0.34 * fx + 0.17 * fy, y + 0.34 * fy - 0.17 * fx, MAT + 0.36])
                HL = rL + (HL - rL) * k; HR = rR + (HR - rR) * k
                g_ = pulse(ta, 698.0, 701.4, 0.4, 0.5)                                                                         # "this is my body … my blood": beide Haende offen erhoben
                if g_ > 0: HL = HL + (np.array([x + 0.50 * fx - 0.36 * fy, y + 0.50 * fy + 0.36 * fx, MAT + 0.60]) - HL) * g_; HR = HR + (np.array([x + 0.50 * fx + 0.36 * fy, y + 0.50 * fy - 0.36 * fx, MAT + 0.60]) - HR) * g_ * ramp(ta, 699.8, 700.3)
                reach = (innen.lokal(HL, x, y, z, w), innen.lokal(HR, x, y, z, w)); lean = 0.06 + 0.14 * b * (1 - c * 0.6) * (1 - f); nod = 0.10 * b * (1 - f) + 0.02
                s_ = pulse(ta, 702.6, 715.0, 0.5, 1.0); nod = nod + 0.12 * s_; turn = 0.5 * math.sin((ta - 702.8) * 0.9) * pulse(ta, 702.8, 705.4, 0.4, 0.5)
                q = pulse(ta, 709.0, 713.8, 0.5, 0.5); turn = turn * (1 - q) + self.zu(0, P1, 1.0) * q                              # er sieht Petrus an
            else: turn = turn * (1 - au)
        else:
            a = ease(ramp(ta, 695.0 + 0.1 * (i % 4), 695.7 + 0.1 * (i % 4))) * (1 - ease(ramp(ta, 701.6, 702.6)))               # Brot/Becher: alle schauen zu ihm
            turn = turn * (1 - a) + self.zu(i, J, au) * a
            v = ease(ramp(ta, 704.4 + 0.07 * ((i * 5) % 7), 704.9 + 0.07 * ((i * 5) % 7)))                                       # "betray": Koepfe fahren herum
            w = ease(ramp(ta, 706.0 + 0.12 * ((i * 3) % 5), 706.8 + 0.12 * ((i * 3) % 5))) * (1 - ramp(ta, 707.9, 708.4))        # Stille: man sieht einander an
            nb = self.pl[{1: 4, 4: 1, 5: 6, 6: 5, 7: 8, 8: 7, 9: 10, 10: 9, 11: 10, 2: 3, 3: 2, 12: 2}[i]]
            if v > 0: turn = turn * (1 - v) + (self.zu(i, J, au) * (1 - w) + self.zu(i, nb, au) * w) * v; nod = nod * (1 - v) - 0.10 * v * (1 - w)
            if i != 1:
                q = ease(ramp(ta, 708.3 + 0.05 * i, 708.9 + 0.05 * i)) * (1 - ease(ramp(ta, 713.6, 714.2)))                      # Petrus spricht: alle sehen zu ihm
                if q > 0: turn = turn * (1 - q) + self.zu(i, P1, au) * q
                h_ = pulse(ta, 713.8 + 0.11 * ((i * 4) % 9), 715.7 + 0.04 * i, 0.35, 0.4)                                        # "all the others swear the same"
                if h_ > 0.01 and i != 12: arm = (0.30 + 2.1 * h_, 0.55 - 0.25 * h_); turn = turn * (1 - h_) + self.zu(i, J, au) * h_
                if i != 12:
                    z_ = ease(ramp(ta, 716.4 + 0.05 * i, 717.0 + 0.05 * i))                                                      # einer steht auf: Blicke folgen ihm
                    if z_ > 0: gp, _ = self.gehort(ta); turn = turn * (1 - z_) + self.zu(i, gp, au) * z_
            if i == 1 and au > 0:
                k = ease(ramp(ta, 711.2, 711.9)) * (1 - ease(ramp(ta, 713.4, 714.0)))
                if au >= 0.6: u = (au - 0.6) / 0.4; arm = ((0.9 * u + 1.7 * k, 1.3 * u - 1.0 * k)); turn = self.zu(1, J, au) * 0.3; nod = 0.03
            if i == 12:
                if ta >= 717.2: return None
                nod = nod + 0.20 * ramp(ta, 714.2, 715.6); turn = turn * (1 - ramp(ta, 714.2, 715.2))
        return dict(auf=_r(au, 3), turn=_r(turn), nod=_r(nod), arm=None if arm is None else (_r(arm[0]), _r(arm[1])), lean=_r(lean),
                    reach=None if reach is None else tuple(tuple(_r(c_, 3) for c_ in h_) for h_ in reach))

    def bau(self, i, po):
        """Geo der Figur i fuer die Haltung po: gelagert – richtet sich auf (Rumpf hoch) – Endhaltung (0 kniet auf den Fersen, 1 kniet aufrecht, 12 steht auf)."""
        au = po["auf"]; kw = dict(turn=po["turn"], nod=po["nod"])
        if au < 0.6:
            v = ease(au / 0.6); bz, sz = B_ZIEL.get(i, (B_LIEG, SEAT_LIEG)); mix = lambda a, b: a + (b - a) * v
            beine = (tuple(mix(a, b) for a, b in zip(B_LIEG[0], bz[0])), tuple(mix(a, b) for a, b in zip(B_LIEG[1], bz[1])), math.pi)
            arm = po["arm"]
            if arm is None and i in (4, 6): arm = (2.15, 0.25)                         # einige haben die Rechte am Tisch
            return self.gewand_lieg(i, mix(ROLL, 3.0), mix(VOR, 0.10), po["nod"] - 0.92 * (1 - v), po["turn"], arm_r=arm, beine=beine, seat=mix(SEAT_LIEG, sz), stuetz=1.0 if v < 0.45 else 0.0)
        else:
            u = (au - 0.6) / 0.4
            if i == 0:
                kw.update(kniend="fersen", lean=po["lean"])
                if po["reach"] is not None: kw["reach"] = po["reach"]
            elif i == 1:
                kw.update(kniend=True, lean=0.05)
                if po["arm"] is not None: kw["arms"] = ((0.3, 0.9), po["arm"])
            else:
                if u < 0.45: kw.update(kniend="einbein", lean=0.25)
                else: kw.update(lean=0.30 * (1 - (u - 0.45) / 0.55))
        return self.gewand(i, **kw)

    def netz(self, i, po):
        key = tuple(sorted(po.items(), key=lambda kv: kv[0])); alt = self.dyn.get(i)
        if alt is not None and alt[0] == key: return alt[1]
        if alt is not None:                                                                  # altes Netz freigeben (sonst waechst der Speicher mit jedem Bild)
            vao = alt[1][0]; vb = self.R._vbo.pop(id(vao), None); self.R._svao.pop(id(vao), None); vao.release()
            if vb is not None: vb.release()
        g = self.bau(i, po); m = self.R.mesh(g); x, y, z, w = self.ort(i, po["auf"]); self.kopfp[i] = (innen.place(x, y, z, w) @ np.append(np.asarray(g.head, float), 1.0))[:3]
        self.dyn[i] = (key, m); return m

    def brothaende(self, ta):
        """Weltorte der beiden Haende Jesu beim Brotbrechen (er blickt nach Osten: links = +y) – das Brot haengt daran."""
        c = ease(ramp(ta, 695.5, 695.9)); d = ease(ramp(ta, 695.9, 696.3)); e = ease(ramp(ta, 696.3, 696.9))
        m = self.brot0 + np.array([-0.06, 0, 0.05]) + np.array([-0.10, 0.0, 0.34]) * c; s = 0.06 + 0.12 * d + 0.30 * e; z = -0.22 * e
        return m + np.array([0.12 * e, s, z]), m + np.array([0.12 * e, -s, z])

    def gehort(self, ta):
        """Ort (x, y) und Richtung des Einen, der geht; Strecke in m."""
        s = self.gw_L * ramp(ta, 717.2, 719.9) if ta > 717.2 else 0.0; q, w = KG.auf_weg(self.gw, s); self._gs = s; return q, w

    # ---------- Innenbild ----------
    def cam_innen(self, ta):
        jx, jy = self.j_auf[0], self.j_auf[1]; px, py = self.p_auf[0], self.p_auf[1]
        # erst ruhig schraeg von oben ueber das offene (suedliche) Ende des U: die Liegeordnung; dann nah zu Brot und Becher
        return KG.fahrt([(691.0, (TX, TY - 0.3, 0.35, 6.3, -14, 24, 50)), (693.7, (TX - 0.1, TY - 0.3, 0.35, 6.1, -10, 23, 50)), (696.6, (jx + 0.6, jy, 0.72, 3.6, -50, 15, 34)), (697.5, (jx + 0.6, jy, 0.74, 3.5, -48, 15, 34)),
                         (701.6, (jx + 0.9, jy + 0.5, 0.75, 5.2, -52, 14, 34)), (704.8, (TX - 0.3, TY - 0.6, 0.75, 8.0, -40, 14, 36)), (707.9, (TX - 0.2, TY - 0.5, 0.75, 7.6, -36, 14, 36)),
                         (709.6, (px + 0.7, py - 1.0, 0.85, 5.6, -10, 13, 34)), (713.4, (px + 0.6, py - 1.0, 0.85, 5.2, -6, 13, 34)),
                         (716.4, (TX - 2.6, TY - 1.9, 0.9, 7.0, -50, 14, 36)), (720.2, (TX - 3.2, TY - 2.2, 0.95, 6.4, -58, 13, 36))], ta)

    def innenbild(self, ta, cam, overlay=True):
        R = self.R; still = 1.0 - 0.22 * pulse(ta, 705.2, 708.0, 0.6, 0.5); M = []
        for i in range(13):
            po = self.pose(i, ta)
            if po is None: continue
            m = self.netz(i, po); M.append((i, m, innen.place(*self.ort(i, po["auf"]))))
        gp, gw = self.gehort(ta)
        if ta >= 717.2:
            s = self._gs; fertig = s >= self.gw_L - 0.01; gm = self.geher.ms if fertig else self.geher.m[int((s / 1.4) % 1.0 * 12) % 12]; gz = MAT * (1 - ramp(s, 0.9, 1.5))
            if not fertig: M.append((12, gm, innen.place(gp[0], gp[1], gz, gw))); self.kopfp[12] = np.array([gp[0], gp[1], gz + 1.55])
        L0 = self.lampen
        R.lights = [innen.oellicht(L0[0], ta, 1.15 * still, 9.5, nr=0), innen.oellicht(L0[1], ta, 0.75, 8.5, nr=1), innen.oellicht(L0[2], ta, 0.75, 8.5, nr=2), (L0[3], 13.0, (0.30, 0.25, 0.20))]
        R.shadow(R.lights[0][0], [self.m_raum, self.m_kissen] + [(m, Mx) for _, m, Mx in M], soft=0.06)
        R.env = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.06, 0.07, 0.11), skyCol=(0.10, 0.095, 0.11), gndCol=(0.05, 0.042, 0.04), stars=1.0, fogCol=(0.020, 0.028, 0.055), zenith=(0.010, 0.016, 0.04))
        R.hide = 0.0; R.begin(cam, fog=0.0, innen=True); R.draw(self.m_raum); R.draw(self.m_kissen)
        tu = self.tuer; R.draw(self.m_tuer, M=innen.place(tu[0], tu[1], 0.02, tu[2] + 1.45 * ease(ramp(ta, 718.5, 719.3)) * (1 - 0.0)))
        for i, m, Mx in M:
            gl = (0, 0, 0)
            if i == 0: gl = tuple(c * 0.05 for c in KG.BLAU)
            if i == 1: gl = tuple(c * 0.10 * pulse(ta, 708.6, 713.6, 0.4, 0.5) for c in BERN)
            if i == 12: gl = tuple(c * 0.16 * pulse(ta, 716.2, 720.2, 0.3, 0.3) for c in KG.BLAU)
            R.draw(m, M=Mx, glow=gl)
        # Brot: liegt – wird gehoben – gebrochen – nach beiden Seiten gelegt; Becher: geht am U entlang von Hand zu Hand
        hb = math.pi / 2
        if ta < 694.9: R.draw(self.m_halb, M=innen.place(*(self.brot0 + (0, 0.09, 0)), hb + math.pi)); R.draw(self.m_halb, M=innen.place(*(self.brot0 - (0, 0.09, 0)), hb))
        else:
            HL, HR = self.brothaende(ta); f = ease(ramp(ta, 696.9, 697.5))
            for H_, sx in ((HL, 1), (HR, -1)):
                z0 = self.brot0 + (0.0, sx * 0.42, 0.0); b = ramp(ta, 694.9, 695.5); q = (self.brot0 + (0, sx * 0.09, 0)) * (1 - b) + (H_ - (0, 0, 0.045)) * b; q = q * (1 - f) + z0 * f
                R.draw(self.m_halb, M=innen.place(*q, hb + (math.pi if sx > 0 else 0.0) + sx * 0.35 * ramp(ta, 695.9, 696.3) * (1 - f)), glow=tuple(c * 0.22 * pulse(ta, 695.0, 698.0, 0.3, 0.6) for c in BERN))
        kq = self.kelch_ort(ease(ramp(ta, 696.4, 702.4))); R.draw(self.m_kelch, M=innen.place(*kq), glow=tuple(c * 0.25 * pulse(ta, 696.3, 702.8, 0.3, 0.6) for c in BERN))
        o = Overlay(cam)
        if overlay:
            K = self.kopfp
            KG.tafel(o, "THE UPPER ROOM", "reclining at table  ·  seating reconstructed", pulse(ta, 692.4, 697.4, 0.4, 0.5))
            KG.schild(o, K[0] + (0, 0, 0.16), "JESUS", pulse(ta, 692.5, 695.0, 0.3, 0.4), dx=-90, dy=-90, size=26, fill=KG.BLAU_T, dot=False)
            KG.schild(o, K[6] + (0, 0, 0.16), "THE TWELVE", pulse(ta, 693.6, 696.0, 0.3, 0.4), dx=30, dy=-110, size=26, fill=KG.BLAU_T, dot=False)
            a1 = pulse(ta, 698.1, 701.6, 0.3, 0.5); a2 = ramp(ta, 699.8, 700.2) * a1                                           # die Worte ueber Brot und Becher – woertlich, mit Quelle
            if a1 > 0:
                o.plate((70, 912, 640, 1024), 0.85 * a1); o.text((96, 926), "“THIS IS MY BODY”", "Inter-Bold.otf", 30, AMBER, a1, "l", 1.5, shadow=False)
                o.text((96, 972), "“THIS IS MY BLOOD”", "Inter-Bold.otf", 30, AMBER, a2, "l", 1.5, shadow=False); KG.quelle(o, "MARK 14:22–24", a1)
            a3 = pulse(ta, 703.0, 707.9, 0.3, 0.5)
            if a3 > 0: KG.tafel(o, "“ONE OF YOU WILL BETRAY ME”", None, a3, gross=30); KG.quelle(o, "MARK 14:18", a3)
            for i, tz in ((6, 705.3), (3, 705.7), (10, 706.0), (8, 706.3), (2, 706.6), (5, 706.9)):
                blase.zeichne(o, cam, K[i] + (0, 0, 0.14), "frage", pulse(ta, tz, 708.0, 0.2, 0.35), "l" if i % 2 else "r", 0.55, form="gedanke")
            KG.schild(o, K[1] + (0, 0, 0.18), "PETER", pulse(ta, 708.7, 711.2, 0.3, 0.4), dx=70, dy=-80, size=26, fill=KG.BLAU_T, dot=False)
            blase.zeichne(o, cam, K[1] + (0, 0, 0.16), "schwur", pulse(ta, 711.3, 713.6, 0.2, 0.4), "r", 0.7)
            for i, tz in ((4, 714.0), (7, 714.3), (9, 714.5), (5, 714.7), (2, 714.9)):
                blase.zeichne(o, cam, K[i] + (0, 0, 0.14), "schwur", pulse(ta, tz, 715.8, 0.18, 0.3), "l" if i % 2 else "r", 0.5)
            a4 = pulse(ta, 716.2, 719.4, 0.3, 0.4)
            if a4 > 0: KG.tafel(o, "ONE OF THE TWELVE LEAVES", None, a4, farbe=KG.BLAU_T, gross=30); KG.quelle(o, "JOHN 13:30", a4)
            self.uhr(o, ta)
        return o

    def kelch_ort(self, u):
        """Der Becher wandert von Jesus aus am U entlang (Westtisch – Nordtisch – Osttisch), von Platz zu Platz gehoben."""
        if u <= 0: return self.kelch0
        P = self.kelchweg; L = float(np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1))); q, _ = KG.auf_weg(P, u * L); hub = 0.16 * math.sin(u * math.pi * 11) ** 2 * (1 if u < 1 else 0)
        return np.array([q[0], q[1], self.zt + hub])

    # ---------- Stadtbild ----------
    def sonne(self, ta):
        """Sonnenstand (az, el): der Donnerstag vergeht (668–671: von der Morgensonne im Osten ueber Sueden nach Westen), 671–675 sinkt die Scheibe
        unter den Westhorizont (hinter den Bergen ab etwa 673); danach Daemmerung und Nacht (Vollmond im Osten gegenueber)."""
        if ta < 670.6: p = ease(ramp(ta, 668.0, 670.6)); return 84.0 + 174.0 * p, 25.0 * (1 - p) + 14.0 * p + 30.0 * math.sin(math.pi * p)
        if ta < 673.0: q = ramp(ta, 670.6, 673.0); return 258.0 + 12.0 * q, 14.0 - 15.2 * q                      # -1,2 Grad: halb hinter den Bergen
        return 270.0 + 18.0 * ramp(ta, 673.0, 700.0), -1.2 - 1.4 * ramp(ta, 673.0, 674.0) - 0.9 * ease(ramp(ta, 675.0, 683.0)) - 2.1 * ease(ramp(ta, 683.0, 690.0)) - 0.3 * ease(ramp(ta, 700.0, 720.0))

    def cam_stadt(self, ta):
        h = self.haus; zo = self.hz + 6.4
        if ta < 700: return KG.fahrt([(668.0, (-150, -230, 30, 1500, 294, 19, 36)), (671.2, (-180, -250, 80, 1470, 286, 7.5, 36)), (677.0, (-200, -280, 80, 1400, 284, 8, 36)), (683.5, (-250, -360, 50, 1250, 286, 13, 36)),
                                      (687.4, (-380, -520, 40, 820, 292, 19, 36)), (690.2, (h[0], h[1], zo, 230, 310, 20, 35)), (692.6, (h[0], h[1], zo, 30, 326, 14, 36))], ta)
        a = self.atuer
        return KG.fahrt([(719.0, (a[0] + 4, a[1] - 2, a[2] - 1, 52, 146, 36, 36)), (721.3, (a[0] + 8, a[1] + 2, a[2] - 2, 66, 134, 28, 36)), (723.4, (h[0] + 80, h[1] + 25, self.hz + 30, 360, 107, 4.5, 36))], ta)

    def stadtbild(self, ta, t, cam):
        R = self.R; Wt = self.W; R.lights = []; R.shadow(None)
        sonne = self.sonne(ta); leer = ease(ramp(ta, 672.6, 681.5))                        # der Hof leert sich ueber 9 s ("everything stops" 679,5)
        auf_ = 1.0 + 0.9 * pulse(ta, 672.0, 689.0, 1.5, 5.0) + 1.3 * ramp(ta, 719.0, 721.0); alt = KG.licht_misch   # Daemmerung und Mondnacht lesbar halten (Grundlage wird sonst zu dunkel)
        def heller(R_, nacht_, sonne_=None):
            alt(R_, nacht_) if sonne_ is None else alt(R_, nacht_, sonne_)
            for k_ in ("skyCol", "gndCol", "sunCol"): R_.env[k_] = tuple(c * (auf_ if k_ != "sunCol" else 1.0 + 0.5 * (auf_ - 1.0)) for c in R_.env[k_])
        KG.licht_misch = heller
        try: hell = Wt.bild(cam, t, vk=1.0 - 0.6 * leer, volk=leer < 0.999, kaiphas=False, leer=leer, wege=1.0 - ramp(ta, 673.0, 680.0), sonne=sonne)
        finally: KG.licht_misch = alt
        nacht = R.himmel["nacht"]; hell(1.0); R.draw(self.m_fen, emis=ramp(ta, 675.5, 680.0) * (0.75 + 0.25 * nacht))
        if ta > 700:                                                                          # die Tuer zur Aussentreppe geht auf, einer tritt heraus und geht die Stufen hinab in die Gassen
            R.draw(self.m_atuer, emis=pulse(ta, 719.3, 721.6, 0.3, 0.8))
            u = ease(ramp(ta, 719.9, 723.3)); s = u * self.jw_u[-1]; gz = max(0.8, cam.dist / 90.0); q = np.array([np.interp(s, self.jw_u, self.jw[:, k]) for k in range(3)])
            self.p_bl.draw(q[None], np.array([1.5 * gz]), KG.BLAU, emis=0.6)
            R.line(self.l_jw, KG.BLAU, 2.4, 0.8, emis=1.8, to=u, frm=max(0.0, u - 0.4), depth="vorn", vor=0.02)
        Wt.schluss(cam, t, 0.42 * (1 - 0.6 * nacht))
        o = Overlay(cam)
        KG.tafel(o, "THURSDAY  ·  6 PM", "sunset  ·  a new day begins", pulse(ta, 668.6, 673.4, 0.3, 0.5))
        self.frist(o, ta)
        KG.schild(o, self.haus, "AN UPSTAIRS ROOM", pulse(ta, 689.6, 692.0, 0.4, 0.3), dx=90, dy=-90, size=26, fill=KG.BLAU_T, sub="traditional site", dot=False)
        if ta > 700:
            KG.schild(o, self.haus, "THE ELEVEN STAY", pulse(ta, 720.0, 722.0, 0.4, 0.4), dx=-170, dy=-120, size=26, fill=KG.BLAU_T, dot=False)
            a = ramp(ta, 722.0, 722.5)
            if a > 0:
                o.plate((560, 836, 1360, 990), 0.86 * a); o.text((960, 862), "“AND IT WAS NIGHT.”", "Inter-Bold.otf", 50, TEXT, a, "m", 3.0, shadow=False)
                o.text((960, 940), "JOHN 13:30", "Inter-Medium.otf", 22, AMBER, a, "m", 3.0, shadow=False)
        self.uhr(o, ta)
        return o

    def uhr(self, o, ta):
        sp = ramp(ta, 673.7, 674.2); ant = ease(ramp(ta, 673.7, 675.2)); rot = max(pulse(ta, 673.7, 676.6, 0.3, 0.8), pulse(ta, 684.4, 688.6, 0.3, 0.8) * (0.75 + 0.25 * math.sin((ta - 684.4) * 5.0)))
        KG.uhr(o, 4, 1.0, zusatz="6 PM" if ta < 673.7 else None, marke=(5, "SABBATH · SUNSET", ramp(ta, 675.8, 676.4)), spanne=(4, 5, "24 H", sp, ant), rot=rot)

    def frist(self, o, ta):
        """Die Frist: Leiste Do 18 Uhr → Fr 18 Uhr mit laufender Uhr; darueber drei durchgestrichene Zeichen (Gericht, Hinrichtung, Begraebnis)."""
        a = pulse(ta, 673.7, 689.0, 0.5, 0.6)
        if a <= 0: return
        x0, x1, y = 560, 1360, 950; o.plate((x0 - 60, y - 150 * ramp(ta, 680.6, 681.1) - 62, x1 + 60, y + 62), 0.86 * a)
        rest = 24 * 3600 - max(0.0, ta - 673.7); hh = int(rest // 3600); mm = int(rest % 3600 // 60); ss = int(rest % 60); gr = pulse(ta, 684.4, 688.8, 0.3, 0.6)
        col = KG._mix(AMBER, RED, gr)
        o.text((960, y - 52), f"{hh:02d}:{mm:02d}:{ss:02d}", "Inter-Bold.otf", 40 + 8 * gr, col, a, "m", 3.0, shadow=False)
        o.line([(x0, y + 8), (x1, y + 8)], TEXT_DIM, 3.0, 0.6 * a); u = ease(ramp(ta, 673.7, 675.4)); o.line([(x0, y + 8), (x0 + (x1 - x0) * u, y + 8)], col, 5.0, a)
        for i in range(25): xx = x0 + (x1 - x0) * i / 24; o.line([(xx, y + 2), (xx, y + (16 if i % 6 == 0 else 12))], TEXT_DIM, 1.5, 0.7 * a)
        o.dot((x0 + (x1 - x0) * (1 - rest / 86400.0) + 0, y + 8), 7, AMBER, a)
        o.text((x0, y + 26), "THU 6 PM", "Inter-Bold.otf", 18, AMBER, a, "m", 1.5, shadow=False)
        a2 = ramp(ta, 675.8, 676.4) * a; o.text((x1, y + 26), "FRI 6 PM  ·  SABBATH BEGINS", "Inter-Bold.otf", 18, TEXT, a2, "m", 1.5, shadow=False); o.dot((x1, y + 8), 7, TEXT, a2)
        # drei Zeichen: Waage (Gericht), Kreuz (Hinrichtung), Felsengrab mit Rollstein (Begraebnis) – je rot durchgestrichen
        for k, (tz, name) in enumerate(((681.1, "NO COURT"), (682.0, "NO EXECUTION"), (683.1, "NO BURIAL"))):
            b = ramp(ta, tz, tz + 0.3) * a
            if b <= 0: continue
            cx = 700 + 260 * k; cy = y - 150; w = 2.6; c = TEXT
            if k == 0:
                o.line([(cx, cy - 34), (cx, cy + 30)], c, w, b); o.line([(cx - 18, cy + 30), (cx + 18, cy + 30)], c, w, b); o.line([(cx - 36, cy - 26), (cx + 36, cy - 26)], c, w, b)
                for sx in (-1, 1): o.line([(cx + sx * 36, cy - 26), (cx + sx * 50, cy + 4), (cx + sx * 22, cy + 4), (cx + sx * 36, cy - 26)], c, 2.0, b); o.line([(cx + sx * 52, cy + 5), (cx + sx * 36, cy + 14), (cx + sx * 20, cy + 5)], c, w, b)
            elif k == 1:
                o.line([(cx, cy - 36), (cx, cy + 32)], c, 4.0, b); o.line([(cx - 22, cy - 16), (cx + 22, cy - 16)], c, 4.0, b); o.line([(cx - 26, cy + 32), (cx + 26, cy + 32)], c, w, b)
            else:
                P = [(cx - 40 + 80 * i / 16, cy + 30 - 58 * math.sin(math.pi * i / 16) ** 0.7) for i in range(17)]; o.line([(cx - 48, cy + 30)] + P + [(cx + 48, cy + 30)], c, w, b)
                o.line([(cx - 14, cy + 30), (cx - 14, cy), (cx + 6, cy), (cx + 6, cy + 30)], c, 2.0, b)
                C = [(cx + 20 + 17 * math.cos(6.283 * i / 20), cy + 13 + 17 * math.sin(6.283 * i / 20)) for i in range(21)]; o.line(C, c, w, b)
            s = ramp(ta, tz + 0.15, tz + 0.4) * a; o.line([(cx - 46, cy + 40), (cx - 46 + 92 * s, cy + 40 - 80 * s)], RED, 5.0, s)
            o.text((cx, cy + 50), name, "Inter-Bold.otf", 19, RED, b, "m", 1.5, shadow=False)

    # ---------- Bild ----------
    def frame(self, t):
        R = self.R; ta = A0 + t                                                                # keine Auf-/Abblende: Anfang und Ende schliessen an die Nachbarszenen an
        k_in = ramp(ta, T_IN - 0.4, T_IN + 0.4); k_out = ramp(ta, T_OUT - 0.4, T_OUT + 0.4); inn = k_in * (1 - k_out)
        A = B = None
        if inn < 1.0:
            cam = self.cam_stadt(ta); o = self.stadtbild(ta, t, cam); A = R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35)
            if inn <= 0: return A
            A = A.copy()
        cam = self.cam_innen(ta); o = self.innenbild(ta, cam); B = R.end(o.im if o.used else None, bloom=0.6, thr=0.9, vig=0.45)
        if A is None: return B
        return (A.astype(np.float32) * (1 - inn) + B.astype(np.float32) * inn + 0.5).astype(np.uint8)

if __name__ == "__main__": run(Szene())
