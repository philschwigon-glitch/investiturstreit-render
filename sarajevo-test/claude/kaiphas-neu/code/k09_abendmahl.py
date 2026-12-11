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
Haltung (Nachbesserung): Becken und Beine liegen auf der Matratze (Knie leicht gebeugt), der Rumpf ist seitlich aufgerichtet, der linke Unterarm
liegt flach auf einem Rollkissen, der Kopf ist am Hals aufrecht (lagerfigur biegt die stehende Gewandfigur). Aufrichten = Seitsitz (frei).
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
MAT, TH = 0.28, 0.40        # Hoehe der Polster (Matratzen auf niedrigem Gestell), der Tische (rund 12 cm hoeher)
RT, RT1 = 40.0, 5.0         # Rumpf der Gelagerten: Grad aus der Senkrechten zur linken Seite geneigt (Schulter rund 40 cm ueber dem Polster) / aufgerichtet
KOPF = 14.0                 # der Kopf bleibt am Hals aufgerichtet: nur so viele Grad zur Seite geneigt
HUEFT, KNIE = 0.42, 0.85    # Beine liegen auf der linken Seite: Oberschenkel leicht nach vorn, Knie gebeugt (Bogenmass)
TISCH = math.radians(50)    # der Tisch liegt so weit links der Brustrichtung: der Koerper liegt schraeg, Kopf am Tisch, Fuesse nach hinten aussen
RT6, KIS = 29.0, 0.12        # Runde 6: Rumpfneigung der Gelagerten im Obergemach, Zusatzhoehe des Armpolsters (Anteil der Koerpergroesse)
TW0 = 0.22; TW1 = {0: 0.62, 1: 0.50, 12: 0.22}   # Drehung des Rumpfs in der Taille zum Tisch hin (gelagert / aufgerichtet)
BLAUE = [(0.40, 0.54, 0.80), (0.30, 0.44, 0.74), (0.54, 0.66, 0.88), (0.26, 0.38, 0.66), (0.46, 0.58, 0.80), (0.36, 0.52, 0.80)]

def _hand(d, P, linie, s):                                                                   # Schwurhand (erhobene Hand)
    d.rounded_rectangle((*P(-0.42, -0.10), *P(0.42, 0.78)), radius=int(0.2 * s), fill=blase.BERN)
    for x in (-0.33, -0.11, 0.11, 0.33): d.rounded_rectangle((*P(x - 0.09, -0.95 + 0.12 * abs(x) * 3), *P(x + 0.09, 0.0)), radius=int(0.09 * s), fill=blase.BERN)
    d.rounded_rectangle((*P(-0.80, 0.05), *P(-0.36, 0.30)), radius=int(0.1 * s), fill=blase.BERN)
blase.EXTRA["schwur"] = _hand

def _sm(z, a, b): t = np.clip((z - a) / (b - a), 0.0, 1.0); return t * t * (3 - 2 * t)

def _dreh(P, N, ax, ang, piv):
    """Punkte P (und Normalen N) je Eckpunkt um den Winkel ang (Feld) um die Achse ax durch piv drehen – wie innen.rx/ry/rz."""
    i, j = {"x": (1, 2), "y": (2, 0), "z": (0, 1)}[ax]; c, s = np.cos(ang), np.sin(ang)
    for A, o in ((P, piv), (N, (0.0, 0.0, 0.0))):
        a = A[:, i] - o[i]; b = A[:, j] - o[j]; A[:, i] = c * a - s * b + o[i]; A[:, j] = s * a + c * b + o[j]

def lagerfigur(fn, h, hoch=0.0, turn=0.0, nod=0.0, arm_r=None, reach=None, rk=1.0, vor=0.0, tw=TW0, greif=False, rt0=RT, knie=KNIE, hueft=HUEFT, kis=0.0):
    """Zu Tisch gelagerte Figur (eigene Pose; k_gemein und innen bleiben unveraendert). Die STEHENDE Gewandfigur wird Eckpunkt fuer Eckpunkt
    gebogen: Beine und Becken liegen auf der LINKEN Seite auf dem Polster (Knie leicht gebeugt), der Rumpf ist in der Taille zur Seite
    aufgerichtet (RT Grad aus der Senkrechten) und stuetzt sich auf den linken Unterarm, der flach auf dem Kissen liegt (Oberarm senkrecht
    unter der Schulter); der Kopf ist am Hals wieder aufgerichtet (nur KOPF Grad geneigt) und dreht mit turn/nod wie sonst.
    Lagerkoordinaten der Rueckgabe: +x = Brust, +y = Kopfende, -y = Fuesse, z = 0 Liegeflaeche; das Becken liegt bei x = y = 0.
    hoch 0..1 = richtet den Rumpf auf (Seitsitz: die Beine bleiben liegen). reach = (links, rechts) Handziele in Lagerkoordinaten (rk = Gewicht),
    arm_r = (Schulter, Ellbogen) fuer den rechten Arm, greif = die Rechte greift zum Tisch. Rueckgabe wie gewandfigur, dazu .ell (linker Ellbogen)."""
    s = h / 1.75; hip = 0.88 * s; hp = 0.20 * s; zn = hip + 0.615 * s; rt = math.radians(rt0 + (RT1 - rt0) * hoch); kt = math.radians(KOPF) * (1 - hoch); ez = np.array([0, 0, 1.0])
    Mt = innen.tr(0, 0, hp) @ innen.rx(-rt) @ innen.rz(tw) @ innen.ry(vor) @ innen.tr(0, 0, -hip); Mi = np.linalg.inv(Mt)
    Mh = Mt @ innen.tr(0, 0, zn) @ innen.rx(rt - kt) @ innen.tr(0, 0, -zn)
    fig = lambda q: (Mi @ np.append(np.asarray(q, float), 1.0))[:3]; welt = lambda q: (Mt @ np.append(np.asarray(q, float), 1.0))[:3]
    SL = np.array([0, 0.245 * s, hip + 0.50 * s]); Sw = welt(SL); l1 = 0.30 * s; L2 = 0.30 * s
    c = min(1.0, max(-0.2, (Sw[2] - (0.125 + kis) * s) / l1)); elw = Sw + l1 * (-c * ez + math.sqrt(1 - c * c) * np.array([0, 1.0, 0]))        # Ellbogen: senkrecht unter der Schulter, auf dem Kissen
    f = np.array([math.cos(-0.30), math.sin(-0.30), 0.0]); b = min(1.0, max(0.0, (elw[2] - (0.085 + kis) * s) / L2)); hw = elw + L2 * (-b * ez + math.sqrt(1 - b * b) * f)   # Unterarm flach vor der Brust (nicht auf den Tisch)
    kopf = (Mh @ np.array([0, 0, hip + 0.79 * s, 1.0]))[:3]; rw = welt((0.19 * s, -0.04 * s, hip + 0.22 * s)); pr = (-0.2, -1.0, -0.3)                 # die Rechte ruht vor dem Leib
    if greif: rw = np.array([kopf[0] + 0.20 * math.cos(TISCH) + 0.10, kopf[1] + 0.20 * math.sin(TISCH) - 0.12, (TH - MAT) + 0.07]); pr = (0.2, -1.0, -0.6)
    if reach is not None:
        if reach[0] is not None: hw = hw + (np.asarray(reach[0], float) - hw) * rk; elw = elw + (welt(SL + np.array([0.05, 0.10, -0.29]) * s) - elw) * rk
        if reach[1] is not None: rw = rw + (np.asarray(reach[1], float) - rw) * rk; pr = (-0.35, -0.75, -1.0)
    kw = dict(turn=turn, nod=nod, reach=(tuple(fig(hw)), None if (arm_r is not None and (reach is None or reach[1] is None)) else tuple(fig(rw))), pole=(tuple(fig(elw) - SL), pr), arms=((0, 0), arm_r if arm_r is not None else (0.2, 0.4)))
    g = fn(**kw); d = g.data().copy(); P = d[:, :3].astype(np.float64); N = d[:, 3:6].astype(np.float64); z0 = P[:, 2].copy()
    ax, ay = np.abs(P[:, 0]) / s, np.abs(P[:, 1]) / s; bein = (ax <= 0.092) & (ay <= 0.192); fuss = (z0 < 0.14 * s) & (P[:, 0] / s > -0.11) & (P[:, 0] / s < 0.176) & (ay <= 0.185)
    rock = (z0 < 0.50 * s) & ~bein & ~fuss; P[rock, 2] = 0.19 * s + np.maximum(z0[rock] - 0.045 * s, 0.0) * (0.31 / 0.455); z0 = P[:, 2].copy()   # der Rock ist hochgerutscht: Knoechel und Fuesse sichtbar
    eng = 1 - _sm(z0, 0.30 * s, 0.80 * s); P[:, 1] *= 1 - 0.32 * eng; P[:, 0] *= 1 - 0.18 * eng                # die Beine liegen aufeinander, der Rock faellt schmal
    _dreh(P, N, "y", knie * (1 - _sm(z0, 0.38 * s, 0.54 * s)), (0, 0, 0.46 * s))                          # Knie: Unterschenkel nach hinten
    _dreh(P, N, "y", -hueft * (1 - _sm(z0, 0.72 * s, 0.94 * s)), (0, 0, hip))                             # Huefte: Oberschenkel nach vorn
    _dreh(P, N, "x", (rt - kt) * _sm(z0, zn - 0.035 * s, zn + 0.035 * s), (0, 0, zn))                     # Hals: Kopf wieder aufrichten
    wt = _sm(z0, hip - 0.08 * s, hip + 0.18 * s)                                                          # Taille: Beine liegen (90 Grad), Rumpf aufgerichtet
    _dreh(P, N, "y", vor * wt, (0, 0, hip)); _dreh(P, N, "z", tw * wt, (0, 0, 0)); _dreh(P, N, "x", -(math.pi / 2 + (rt - math.pi / 2) * wt), (0, 0, hip))
    P[:, 2] += hp - hip; P[:, 2] = np.maximum(P[:, 2], 0.004)                                             # der Stoff liegt flach auf dem Polster auf
    d[:, :3] = P; d[:, 3:6] = N / np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9); q = innen.add(Geo(), d)
    q.head = (Mh @ np.append(np.asarray(g.head, float), 1.0))[:3]; q.hands = [welt(g.hands[0]), welt(g.hands[1])]; q.ell = elw; q.hr = getattr(g, "hr", 0.12); q.s = s
    return q

def _wrap(a): return (a + math.pi) % (2 * math.pi) - math.pi
def _r(v, n=2): return None if v is None else round(float(v), n)

class Szene:
    name = "k09"; DUR = A1 - A0; out = "k09_abendmahl.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; self._vl = None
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
        # Polster im U (offen nach Sueden): niedriges Holzgestell, darauf helle Matratzen mit Streifen – klar abgesetzt vom roten Teppich
        hell = (0.78, 0.70, 0.52); strf = (0.52, 0.30, 0.22); holz = tuple(c * 0.75 for c in innen.WOOD)
        def liege(x0, y0, x1, y1, laengs):
            innen.rbox(g, (x0 + 0.04, y0 + 0.04, 0.0), (x1 - 0.04, y1 - 0.04, 0.11), holz, 0.01); a = x0 if laengs == "x" else y0; e = x1 if laengs == "x" else y1; k = 0
            while a < e - 1e-6:
                w_ = min(0.11 if k % 2 else 0.62, e - a); col = strf if k % 2 else hell
                if laengs == "x": innen.rbox(g, (a, y0, 0.11), (a + w_, y1, MAT), col, 0.035)
                else: innen.rbox(g, (x0, a, 0.11), (x1, a + w_, MAT), col, 0.035)
                a += w_; k += 1
        liege(TX - 3.55, TY + 0.98, TX + 3.55, TY + 2.55, "x"); liege(TX - 3.55, TY - 3.75, TX - 1.98, TY + 0.98, "y"); liege(TX + 1.98, TY - 3.0, TX + 3.55, TY + 0.98, "y")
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
        K = {12: ((-2.06, 0.20), 0.0), 0: ((-2.06, -0.72), 0.0), 2: ((-2.06, -1.64), 0.0), 3: ((-2.06, -2.56), 0.0)}   # Runde 6: rund 0,92 m je Platz (vorher 0,80)
        for k, x in zip((1, 4, 5, 6, 7), (-1.9, -0.95, 0.0, 0.95, 1.9)): K[k] = ((x, 1.06), -math.pi / 2)
        for k, y in zip((8, 9, 10, 11), (0.20, -0.72, -1.64, -2.56)): K[k] = ((2.06, y), math.pi)
        self.kleid = [None] + [BLAUE[(i * 5 + 2) % 6] for i in range(12)]
        self.kopf = [None] + [((0.84, 0.82, 0.78) if i % 3 == 0 else None) for i in range(12)]; self.bart = [None] + [((0.24, 0.19, 0.15), (0.34, 0.30, 0.27), (0.16, 0.12, 0.10))[i % 3] for i in range(12)]
        self.hoehe = [1.70] + [1.64 + 0.02 * ((i * 7) % 6) for i in range(12)]
        self.pl = []; self.ctr = []; self.kissen = []
        for i in range(13):                                                                  # Becken so legen, dass der Kopf am Polsterrand liegt; Brustrichtung = Tischrichtung - TISCH
            (hx, hy), ca = K[i]; ha = ca - TISCH; g0 = self.gewand_lieg(i, 0.0, 0.6, 0.0); c_, s_ = math.cos(ha), math.sin(ha); kx, ky = g0.head[0], g0.head[1]
            px, py = TX + hx - (c_ * kx - s_ * ky), TY + hy - (s_ * kx + c_ * ky); self.pl.append((px, py, ha)); self.ctr.append(ca)
            e = (np.asarray(g0.ell) + np.asarray(g0.hands[0])) / 2; self.kissen.append((px + c_ * e[0] - s_ * e[1], py + s_ * e[0] + c_ * e[1], ha - 0.30))
        g = Geo()
        for k, (x, y, w_) in enumerate(self.kissen):                                         # dickes Rollkissen unter dem linken Unterarm
            innen.add(g, Geo().sphere((0, 0, 0), 1.0, ((0.86, 0.80, 0.62), (0.70, 0.42, 0.30), (0.80, 0.74, 0.60))[k % 3], 0.0, 18, 10), innen.place(x, y, MAT + 0.012, w_) @ innen.sc(0.27, 0.17, 0.068 + KIS * 0.80))
        self.m_kissen = R.mesh(g)
        self.ph = r.uniform(0, 6.283, 13); self.dyn = {}; self.kopfp = [np.array([p[0], p[1], 1.0]) for p in self.pl]
        J = self.pl[0]; jy = J[1] + 0.05; self.j_auf = (J[0], J[1], J[2] + 0.30)               # Jesus richtet sich auf (Seitsitz), Brust zum Tisch (Osten)
        self.brot0 = np.array([J[0] + 0.62, jy, zt]); self.kelch0 = np.array([J[0] + 0.72, jy + 0.40, zt])
        p1 = self.pl[1]; self.p_auf = (p1[0], p1[1], p1[2] + 0.25)                                                             # Petrus richtet sich auf, zu Jesus gewandt
        p12 = self.pl[12]; self.g_auf = (p12[0] - 0.15, p12[1], math.pi * 0.85)                                                # der Eine steht auf (auf dem Polster)
        ty = TY - 2.4; self.gw = np.array([(self.g_auf[0], self.g_auf[1]), (TX - 3.95, p12[1] + 0.15), (TX - 4.45, p12[1] - 0.5), (TX - 4.45, ty + 0.9), (1.3, ty + 0.05), (0.25, ty), (-0.9, ty)])
        self.gw_L = float(np.sum(np.linalg.norm(np.diff(self.gw, axis=0), axis=1)))
        self.geher = KG.Geher(Wt, lambda ph: self.gewand(12, walk=ph), n=12)
        hx, hy = 1.55, 0.55; self.kelchweg = np.array([(self.kelch0[0], self.kelch0[1]), (TX - hx, TY + hy), (TX + hx, TY + hy), (TX + hx, TY - 2.3)])

    # ---------- Figuren ----------
    def gewand(self, i, **kw):
        if i == 0: return KG.jesus_figur(**kw)
        return KG.gewandfigur(self.hoehe[i], self.kleid[i], kopf=self.kopf[i], bart=self.bart[i], guertel=tuple(c * 0.6 for c in self.kleid[i]), sandalen=(0.42, 0.30, 0.20), **kw)

    def gewand_lieg(self, i, hoch=0.0, turn=0.0, nod=0.0, **kw):
        fn = KG.jesus_figur if i == 0 else (lambda **k: self.gewand(i, **k))
        # Runde 6: entspannter gelagert – Rumpf hoeher aufgestuetzt (dickes Polster unter dem Unterarm), Knie und Hueften staerker und je Person verschieden gebeugt
        return lagerfigur(fn, self.hoehe[i] if i else 1.74, hoch, turn, nod, rt0=RT6 + 3.0 * (((i * 5) % 3) - 1), knie=1.00 + 0.10 * ((i * 3) % 4), hueft=0.55 + 0.10 * ((i * 5) % 3), kis=KIS, **kw)

    def tw(self, i, auf=0.0):
        return TW0 + (TW1.get(i, TW0) - TW0) * min(1.0, auf / (0.6 if i == 12 else 1.0))

    def ort(self, i, auf):
        """Ort (x, y, z, Winkel) der Figur i; auf 0..1 = vom Lagern zum Aufrichten."""
        p = self.pl[i]
        if auf <= 0: return (p[0], p[1], MAT, p[2])
        q = (self.j_auf, self.p_auf, self.g_auf)[(0, 1, 12).index(i)]; u = ease(min(1.0, auf / 0.7)) if i != 12 else ease(max(0.0, (auf - 0.6) / 0.4)); return (p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, MAT, p[2] + _wrap(q[2] - p[2]) * u)

    def zu(self, i, ziel, auf=0.0, grenze=1.05):
        """Kopfdrehung der Figur i zum Punkt ziel (bezogen auf die Brustrichtung samt Drehung in der Taille)."""
        x, y, _, w = self.ort(i, auf); basis = w + self.tw(i, auf); return float(np.clip(_wrap(math.atan2(ziel[1] - y, ziel[0] - x) - basis), -grenze, grenze))

    def auf(self, i, ta):
        if i == 0: return ease(ramp(ta, 693.5, 694.6))
        if i == 1: return ease(ramp(ta, 708.1, 709.1)) * (1 - ease(ramp(ta, 714.9, 715.9)))
        if i == 12: return ramp(ta, 715.9, 717.2)
        return 0.0

    def pose(self, i, ta):
        """Haltung der Figur i zur Zeit ta (dict) oder None (sie ist als Geher unterwegs)."""
        ph = self.ph[i]; J = self.j_auf; P1 = self.pl[1]; au = self.auf(i, ta); mitte = (TX, TY - 0.6)
        NB = {1: 4, 4: 1, 5: 6, 6: 5, 7: 8, 8: 7, 9: 10, 10: 9, 11: 10, 2: 3, 3: 2, 12: 2}
        turn = self.zu(i, mitte, au) * 0.85 + 0.08 * math.sin(ta * 0.5 + ph)
        if i in NB and i != 12: gs = 0.5 + 0.5 * math.sin(ta * 0.21 + (i // 2) * 1.7); gs = gs * gs * (3 - 2 * gs); turn = turn * (1 - 0.75 * gs) + self.zu(i, self.pl[NB[i]], au) * 0.75 * gs   # Tischgespraech: Nachbarn wenden sich einander zu
        nod = 0.04 + 0.03 * math.sin(ta * 0.37 + ph * 2); arm = None; reach = None; lean = 0.0; rk = 1.0
        if i == 0:
            b = ramp(ta, 694.9, 695.5); c = ramp(ta, 695.5, 695.9); f = ramp(ta, 697.0, 697.6); x, y, z, w = self.ort(0, au)
            if au >= 0.5:
                rk = ease((au - 0.5) / 0.5); t0 = turn * (1 - au); HL, HR = self.brothaende(ta); k = b * (1 - f); fx, fy = math.cos(w + self.tw(0, au)), math.sin(w + self.tw(0, au))
                rL = np.array([x + 0.34 * fx - 0.17 * fy, y + 0.34 * fy + 0.17 * fx, MAT + 0.36]); rR = np.array([x + 0.34 * fx + 0.17 * fy, y + 0.34 * fy - 0.17 * fx, MAT + 0.36])
                HL = rL + (HL - rL) * k; HR = rR + (HR - rR) * k
                g_ = pulse(ta, 698.0, 701.4, 0.4, 0.5)                                                                         # "this is my body … my blood": beide Haende offen erhoben
                if g_ > 0: HL = HL + (np.array([x + 0.50 * fx - 0.36 * fy, y + 0.50 * fy + 0.36 * fx, MAT + 0.60]) - HL) * g_; HR = HR + (np.array([x + 0.50 * fx + 0.36 * fy, y + 0.50 * fy - 0.36 * fx, MAT + 0.60]) - HR) * g_ * ramp(ta, 699.8, 700.3)
                reach = (innen.lokal(HL, x, y, z, w), innen.lokal(HR, x, y, z, w)); lean = 0.06 + 0.14 * b * (1 - c * 0.6) * (1 - f); nod = 0.10 * b * (1 - f) + 0.02
                s_ = pulse(ta, 702.6, 715.0, 0.5, 1.0); nod = nod + 0.12 * s_; turn = 0.5 * math.sin((ta - 702.8) * 0.9) * pulse(ta, 702.8, 705.4, 0.4, 0.5)
                q = pulse(ta, 709.0, 713.8, 0.5, 0.5); turn = turn * (1 - q) + self.zu(0, P1, 1.0) * q; turn = turn * rk + t0 * (1 - rk)   # er sieht Petrus an
            else: turn = turn * (1 - au)
        else:
            a = ease(ramp(ta, 695.0 + 0.1 * (i % 4), 695.7 + 0.1 * (i % 4))) * (1 - ease(ramp(ta, 701.6, 702.6)))               # Brot/Becher: alle schauen zu ihm
            turn = turn * (1 - a) + self.zu(i, J, au) * a
            v = ease(ramp(ta, 704.4 + 0.07 * ((i * 5) % 7), 704.9 + 0.07 * ((i * 5) % 7)))                                       # "betray": Koepfe fahren herum
            w = ease(ramp(ta, 706.0 + 0.12 * ((i * 3) % 5), 706.8 + 0.12 * ((i * 3) % 5))) * (1 - ramp(ta, 707.9, 708.4))        # Stille: man sieht einander an
            nb = self.pl[NB[i]]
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
        return dict(auf=_r(au, 3), turn=_r(turn), nod=_r(nod), arm=None if arm is None else (_r(arm[0]), _r(arm[1])), lean=_r(lean), rk=_r(rk),
                    reach=None if reach is None else tuple(tuple(_r(c_, 3) for c_ in h_) for h_ in reach))

    def bau(self, i, po):
        """Geo der Figur i fuer die Haltung po: gelagert – richtet sich auf (Seitsitz: Beine bleiben liegen, Rumpf aufrecht, zum Tisch gedreht); 12 steht danach auf."""
        au = po["auf"]; kw = dict(turn=po["turn"], nod=po["nod"])
        if i == 12 and au >= 0.6:                                                             # der Eine: aus dem Seitsitz auf ein Knie, dann steht er
            u = (au - 0.6) / 0.4
            # Runde 6: stufenlos – der Seitsitz geht Eckpunkt fuer Eckpunkt in den Stand ueber (vorher zwei Stufen: ein Knie, dann Stand)
            A = self.gewand_lieg(i, 1.0, po["turn"], po["nod"], arm_r=po["arm"], reach=po["reach"], rk=po["rk"], vor=po["lean"], tw=self.tw(i, au))
            B = self.gewand(i, reach=((0.10, 0.24, 0.76), (0.10, -0.24, 0.76)), lean=0.22 * math.sin(math.pi * u), **kw); dA = np.asarray(A.data(), np.float64); dB = np.asarray(B.data(), np.float64)
            if dA.shape == dB.shape:
                v = ease(u); d = dA * (1 - v) + dB * v; d[:, 3:6] /= np.maximum(np.linalg.norm(d[:, 3:6], axis=1, keepdims=True), 1e-9); q = innen.add(Geo(), d.astype(dA.dtype if dA.dtype != np.float64 else np.float32))
                q.head = np.asarray(A.head, float) * (1 - v) + np.asarray(B.head, float) * v; return q
            if u < 0.45: kw.update(kniend="einbein", lean=0.25)
            else: kw.update(lean=0.30 * (1 - (u - 0.45) / 0.55))
            return self.gewand(i, **kw)
        hoch = ease(min(1.0, au / 0.6)) if i == 12 else au
        return self.gewand_lieg(i, hoch, po["turn"], po["nod"], arm_r=po["arm"], reach=po["reach"], rk=po["rk"], vor=po["lean"], tw=self.tw(i, au), greif=(i in (4, 9) and po["arm"] is None and au <= 0))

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

    def _volk_leer(self, lz, em):
        """Ersetzt Welt._volk_leer (6. Runde): die Menge duennt wie dort in 24 Gruppen aus, aber JEDER schrumpft um seine eigene Standhoehe.
        Vorher schrumpften alle um das Hofniveau – wer tiefer stand (Platz und Treppe suedlich/westlich des Tempelbergs), rutschte dabei nicht
        weg, sondern blieb bis zuletzt stehen und verschwand dann auf einen Schlag."""
        Wt = self.W; R = self.R; vd = Wt._volkdaten()
        if not vd: R.draw(Wt.S.m_volk, M=Wt._zs(1 - lz), emis=em); return
        if self._vl is None:
            D, P = vd; P = P.copy(); K = 24; n = len(Wt.S.volk); m_ = len(stadt.OPH[0]) if stadt.OPH else 0
            if m_ and len(D) >= 54 * (n + m_):                                               # die Pilger auf Platz und Treppe (stadt.ophel) stehen gleich dahinter, gleich aufgebaut
                q = np.repeat(np.arange(m_), 5) + n; o = 54 * n; P[o:o + 30 * m_] = np.repeat(np.concatenate([q, q]), 3); P[o + 30 * m_:o + 54 * m_] = np.repeat(np.tile(np.arange(m_) + n, 8), 3)
                mx = np.zeros(m_); np.add.at(mx, P[o:o + 54 * m_] - n, D[o:o + 54 * m_, 0]); mx /= 54.0
                if np.abs(mx - np.asarray(stadt.OPH[0])).max() > 0.6: P[o:o + 54 * m_] = -1; m_ = 0   # Aufbau passt nicht: wie bisher stehen lassen
            else: m_ = 0
            N = n + m_; gr = np.random.default_rng(23).integers(0, K, N); zb = np.full(N, 1e9); ok = P >= 0
            np.minimum.at(zb, P[ok], D[ok, 2]); zq = np.round(zb / 0.05) * 0.05; zq[np.abs(zb - Wt.HOF) < 0.3] = Wt.HOF
            self._vl = []; G_ = np.where(ok, gr[np.maximum(P, 0)], -1); Z_ = np.where(ok, zq[np.maximum(P, 0)], 0.0)
            for k in range(K):
                for z in np.unique(Z_[G_ == k]): self._vl.append((k, float(z), R.mesh(D[(G_ == k) & (Z_ == z)])))
            self._vl_rest = R.mesh(D[~ok]) if (~ok).any() else None
        for k, z, m in self._vl:
            # im Hof wie bisher; draussen (z != Hof) gehen sie etwas frueher und ueber dieselbe Zeit verteilt
            a0 = k / 24 * 0.84; f = 1.0 - ease(ramp(lz, a0, a0 + 0.16))
            if f <= 0.012: continue
            if f > 0.999: R.draw(m, emis=em); continue
            M = np.eye(4); M[2, 2] = f; M[2, 3] = z * (1 - f); R.draw(m, M=M, emis=em)
        if self._vl_rest is not None: R.draw(self._vl_rest, emis=em)

    def stadtbild(self, ta, t, cam):
        self.W._volk_leer = self._volk_leer
        R = self.R; Wt = self.W; R.lights = []; R.shadow(None)
        sonne = self.sonne(ta); leer = ease(ramp(ta, 672.6, 681.5))                        # der Hof leert sich ueber 9 s ("everything stops" 679,5)
        auf_ = 1.0 + 0.9 * pulse(ta, 672.0, 689.0, 1.5, 5.0) + 1.3 * ramp(ta, 719.0, 721.0); alt = KG.licht_misch   # Daemmerung und Mondnacht lesbar halten (Grundlage wird sonst zu dunkel)
        def heller(R_, nacht_, sonne_=None):
            alt(R_, nacht_) if sonne_ is None else alt(R_, nacht_, sonne_)
            for k_ in ("skyCol", "gndCol", "sunCol"): R_.env[k_] = tuple(c * (auf_ if k_ != "sunCol" else 1.0 + 0.5 * (auf_ - 1.0)) for c in R_.env[k_])
        KG.licht_misch = heller
        try: hell = Wt.bild(cam, t, vk=1.0 - 0.6 * leer, volk=True, kaiphas=False, leer=leer, wege=1.0 - ramp(ta, 673.0, 680.0), sonne=sonne)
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
