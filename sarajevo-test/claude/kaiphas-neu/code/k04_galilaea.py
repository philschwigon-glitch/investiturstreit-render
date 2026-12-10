"""k04 – Die Hoffnung hat einen Namen (4:09,2–5:26,3). Drehbuch Nr. 11–13: Landkarte Galilaea (100 km, Nazareth, von Dorf zu Dorf, 5 000),
der Weg nach Sueden (Jericho 25 km, Bethanien 3 km), gestern der Einzug vom Oelberg, heute morgen kommt er wieder durchs Osttor.
Zeiten aus der Tonspur (quellen/wortzeiten-84-640s.json).
python3 code/k04_galilaea.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import ImageDraw, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import HOF, SO, NO, kante
import innen
import k_gemein as KG

A0, A1 = 249.2, 326.3
BERN = (1.0, 0.72, 0.27); ROT = (1.0, 0.33, 0.27); BT = KG.BLAU_T
J = (35.23, 31.78); NAZ = (35.30, 32.70); JER = (35.46, 31.86); BET = (35.26, 31.77)
# der blaue Punkt in Galilaea: (Zeit, Laenge, Breite) – Reihenfolge der Orte ist frei gewaehlt ("von Dorf zu Dorf"), keine Reiseroute
REISE = [(254.9, *NAZ), (255.9, *NAZ), (257.0, 35.35, 32.63), (257.5, 35.35, 32.63), (258.7, 35.34, 32.75), (259.3, 35.34, 32.75), (260.8, 35.515, 32.825), (261.4, 35.515, 32.825),
         (262.8, 35.575, 32.88), (264.0, 35.575, 32.88), (265.2, 35.63, 32.91), (266.4, 35.63, 32.91), (267.4, 35.60, 32.895), (268.2, 35.60, 32.895), (270.0, 35.71, 32.90), (281.0, 35.71, 32.90)]
DOERFER = [("NAIN", 35.35, 32.63, "r"), ("CANA", 35.34, 32.75, "r"), ("MAGDALA", 35.515, 32.825, "l"), ("CAPERNAUM", 35.575, 32.88, "l"), ("BETHSAIDA", 35.63, 32.91, "r")]
SUED = [(35.71, 32.90), (35.66, 32.78), (35.585, 32.70), (35.57, 32.45), (35.56, 32.15), (35.53, 31.95), JER]        # durchs Jordantal (schematisch)
SCHLUSS = (120.0, -90.0, HOF, 285.0, 276.0, 55.0, 36.0)      # letzte Kamera (326,3 s): von oben auf den Suedhof – k05 schliesst ohne Schnitt an
V0 = (35.25, 32.25, 4.4); V1 = (35.47, 32.80, 1.25); V2 = (35.35, 32.20, 3.0); V3 = (35.36, 31.83, 0.70)

# Solange stadt.py das Dorf Bethanien und Baeume oestlich des Oelbergs nicht selbst baut, stellt die Szene beides hin (sonst hier auf False).
EIGENES_DORF = not any(hasattr(stadt, n) for n in ("bethanien", "doerfer", "dorf"))
OFFS = [(2.0, 0.75), (2.2, -0.7), (3.3, 0.1), (3.7, 1.2), (3.9, -1.1), (5.0, 0.5), (5.3, -0.6), (6.3, 1.0), (6.6, -0.2), (7.6, 0.6), (7.9, -0.9), (9.0, 0.0)]   # zwoelf dahinter (m zurueck, m seitlich)
VORN = [(-2.4, 0.9), (-2.9, -0.8), (-4.2, 0.2)]                                                # "die vorangingen" (Mk 11,9)

def esel_reiter(ph):
    """Esel im Schritt (ph = Phase 0..1, None = steht) mit Reiter im Quersitz (kein Sattel, Maentel als Decke, Mk 11,7). Blick +x, Hufe auf z = 0."""
    g = Geo(); c = (0.52, 0.48, 0.44); d = (0.34, 0.31, 0.28); hell = (0.80, 0.77, 0.72)
    innen.capsule(g, (-0.42, 0, 0.80), (0.34, 0, 0.83), 0.215, 0.20, c)
    innen.limb(g, (0.34, 0, 0.88), (0.62, 0, 1.15), 0.13, 0.085, c); innen.capsule(g, (0.60, 0, 1.17), (0.88, 0, 1.03), 0.092, 0.062, c); innen.capsule(g, (0.84, 0, 1.045), (0.90, 0, 1.015), 0.060, 0.052, hell)
    for sy in (1, -1): innen.limb(g, (0.60, 0.06 * sy, 1.22), (0.55, 0.11 * sy, 1.44), 0.036, 0.012, d)
    innen.limb(g, (-0.62, 0, 0.88), (-0.70, 0, 0.46), 0.028, 0.014, d)
    for (x, y, off) in [(0.27, 0.11, 0.0), (0.27, -0.11, 0.5), (-0.38, 0.11, 0.55), (-0.38, -0.11, 0.05)]:
        w = 0.0 if ph is None else 2 * math.pi * (ph + off); a = 0.0 if ph is None else 0.30 * math.sin(w); lift = 0.0 if ph is None else 0.06 * max(0.0, math.cos(w))
        fu = (x + 0.66 * math.sin(a), y, 0.035 + lift); kn = (x + 0.36 * math.sin(a) + 0.03 * (1 if x < 0 else -1) * (1 + 3 * lift / 0.06), y, 0.40 + lift * 0.6)
        innen.limb(g, (x, y, 0.74), kn, 0.065, 0.042, c); innen.limb(g, kn, fu, 0.042, 0.032, c); innen.limb(g, (fu[0], fu[1], fu[2] + 0.02), (fu[0], fu[1], fu[2] - 0.035), 0.036, 0.040, d)
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.56, 0.30, 0.22), 0.0, 16, 8), innen.tr(-0.06, 0, 0.93) @ innen.sc(0.34, 0.235, 0.115))       # Mantel als Decke
    innen.add(g, KG.jesus_figur(sitz=0.46, turn=-1.05), innen.place(-0.06, -0.10, 0.56, math.pi / 2))                 # Hocker-Sitz, um 0,56 m gehoben: die Fuesse haengen frei
    return g

def zweigtraeger(i):
    """Pilger am Wegrand mit erhobenem Zweig (Mk 11,8; Joh 12,13 nennt Palmzweige)."""
    c = [(0.76, 0.66, 0.50), (0.84, 0.80, 0.70), (0.60, 0.48, 0.36), (0.52, 0.56, 0.44)][i % 4]
    g = KG.gewandfigur(1.62 + 0.03 * i, c, kopf=(0.86, 0.82, 0.74) if i % 2 else None, bart=(0.22, 0.17, 0.13) if i != 1 else None, arms=((2.55, 0.25), (0.10, 0.30)))
    h = np.asarray(g.hands[0], float); t = h + np.array([0.10, 0.02, 0.62]); innen.limb(g, tuple(h - np.array([0.01, 0, 0.08])), tuple(t), 0.012, 0.006, (0.36, 0.30, 0.18), 6)
    for k, (dx, dy) in enumerate([(0.0, 0.0), (0.05, 0.10), (0.03, -0.10)]):
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.30, 0.46, 0.22), 0.0, 8, 5), innen.tr(t[0] + dx, t[1] + dy, t[2] - 0.10 * k) @ innen.sc(0.07, 0.13 if k else 0.09, 0.26))
    return g

def stube():
    """Zimmer im Haus des Hohepriesters (frei gestaltet): Kaiphas sitzt, ein Bote berichtet, ein Schreiber steht dabei. Zimmer (0,0)–(5,4.4), nach Sueden offen."""
    g = innen.room(w=5.0, d=4.4, h=3.6, wall=(0.82, 0.76, 0.64), floor=(0.60, 0.52, 0.42), open_=("s",), pattern=None)
    innen.put(g, innen.rug(2.8, 1.9, (0.50, 0.22, 0.16)), 2.5, 2.2, 0.0, 0.0)
    g.box((3.35, 1.95, 0.0), (3.95, 2.65, 0.46), (0.36, 0.25, 0.16)); g.box((3.88, 1.95, 0.46), (3.98, 2.65, 1.05), (0.36, 0.25, 0.16))                 # Lehnstuhl
    innen.put(g, KG.kaiphas_figur(nod=0.0, sitz=0.48, arms=((0.55, 0.9), (0.55, 0.9))), 3.62, 2.3, 0.0, math.pi)
    bote = KG.gewandfigur(1.70, (0.66, 0.52, 0.38), kopf=(0.80, 0.74, 0.62), bart=(0.22, 0.17, 0.13), mantel=(0.48, 0.38, 0.28), reach=(None, (0.42, -0.12, 1.12)), lean=0.10, nod=0.08)
    h = np.asarray(bote.hands[1], float); innen.limb(bote, tuple(h + np.array([0.0, -0.11, 0.02])), tuple(h + np.array([0.0, 0.11, 0.02])), 0.022, 0.022, (0.90, 0.86, 0.74), 10)   # Schriftrolle
    innen.put(g, bote, 1.95, 2.25, 0.0, 0.0)
    innen.put(g, KG.gewandfigur(1.68, (0.90, 0.88, 0.80), kopf=(0.93, 0.91, 0.85), bart=(0.30, 0.26, 0.22), guertel=(0.30, 0.34, 0.50), arms=((0.3, 1.2), (0.3, 1.2))), 4.25, 3.35, 0.0, math.pi * 1.12)
    innen.put(g, innen.table(1.1, 0.6, 0.72, (0.36, 0.25, 0.16)), 1.2, 3.75, 0.0, 0.0)
    for x in (0.95, 1.2, 1.45): innen.limb(g, (x, 3.6, 0.72), (x, 3.9, 0.72 + 0.03), 0.03, 0.03, (0.88, 0.84, 0.72), 8)                                    # Schriftrollen
    innen.limb(g, (4.55, 0.9, 0.0), (4.55, 0.9, 1.15), 0.035, 0.02, (0.55, 0.42, 0.20), 8); g.sphere((4.55, 0.9, 1.22), 0.07, (1.0, 0.75, 0.40), 2.5, 10, 6)   # Leuchter
    return g

def _mix(A, B, u): return tuple(a + (b - a) * u for a, b in zip(A[:2], B[:2])) + (math.exp(math.log(A[2]) + (math.log(B[2]) - math.log(A[2])) * u),)

class Szene:
    name = "k04"; DUR = A1 - A0; out = "k04_galilaea.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = Wt.S; G = Wt.G
        # Weg der Gruppe: Bethanien – Oelberg – Kidron – Treppe am Osttor – Tor – Hof
        L = np.array(stadt.WEGE[0][::-1], float); L = L[1:]; L = np.concatenate([[[2300.0, -767.0]], L]); P, u = KG.weg(L, 4.0); z = G.h(P[:, 0], P[:, 1]) + 0.6
        Eo, Lo = kante(SO, NO); xo = Lo * 0.47; ZT = HOF - 9.5; self.Eo = Eo; self.xo = xo
        tor = [(*Eo.P(xo - 36, -2.6), ZT - 14.5), (*Eo.P(xo - 7, -2.6), ZT + 0.3), (*Eo.P(xo, -2.6), ZT + 0.3), (*Eo.P(xo, 1.5), ZT + 0.3), (*Eo.P(xo, 17), HOF + 0.3), (*Eo.P(xo - 5, 24), HOF + 0.3), (*Eo.P(xo - 16, 29), HOF + 0.3), (*Eo.P(xo - 60, 36), HOF + 0.3), (*Eo.P(xo - 120, 62), HOF + 0.3)]   # im Hof nach Sueden, Richtung Koenigshalle (zwischen Osthalle und Terrasse sind nur ~35 m)
        Q = np.concatenate([np.stack([P[:, 0], P[:, 1], z], 1), KG.weg(tor, 1.0)[0]]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q[:, :2], axis=0), axis=1))])
        # Oberflaeche des Wegbandes aus stadt.band (5 m breit, 0,35 m ueber dem Gelaende) – damit Esel und Maentel AUF dem Weg stehen
        Lb = np.asarray(stadt.WEGE[0], float); sb = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Lb, axis=0), axis=1))]); ub = np.linspace(0, sb[-1], max(2, int(sb[-1] / 5.0)) + 1)
        Pb = np.stack([np.interp(ub, sb, Lb[:, 0]), np.interp(ub, sb, Lb[:, 1])], 1)
        for _ in range(3): Pb[1:-1] = (Pb[:-2] + Pb[1:-1] * 2 + Pb[2:]) / 4
        db = np.gradient(Pb, axis=0); db /= np.maximum(np.linalg.norm(db, axis=1, keepdims=True), 1e-9); nb = np.stack([-db[:, 1], db[:, 0]], 1); Ab = Pb + nb * 2.5; Bb = Pb - nb * 2.5; hc = G.h(Pb[:, 0], Pb[:, 1])
        self.band = (Pb, nb, np.maximum(G.h(Ab[:, 0], Ab[:, 1]), hc) + 0.35, np.maximum(G.h(Bb[:, 0], Bb[:, 1]), hc) + 0.35)
        self.Q, self.s = Q, s; self.n_str = len(P); hp = Eo.P(xo, 17); self.s_hof = float(s[len(P) + int(np.argmin(np.hypot(Q[len(P):, 0] - hp[0], Q[len(P):, 1] - hp[1])))])
        self.s_kamm = float(s[np.argmin(np.hypot(Q[:, 0] - 1000, Q[:, 1] + 40))]); self.s_fuss = float(s[len(P) - 1]); self.s_tor = float(s[len(P) + 60]); self.s_ende = float(s[-1])
        self.l_str = R.lines(Q[:len(P)] + np.array([0, 0, 1.0])); self.bet = tuple(Q[0]); self.tor3 = (*Eo.P(xo, 0), HOF + 4)
        self.l_3km = R.lines(KG.bogen((Q[0][0], Q[0][1], Q[0][2] + 10), (60.0, 0.0, HOF + 70), 260, 80))
        # Bethanien: ein kleines Dorf am Weg (Lage und Groesse angenommen) und Oelbaeume/Feldbaeume oestlich des Oelbergs – nur solange das Stadtmodell dort leer ist
        rb = np.random.default_rng(12); g = Geo()
        if EIGENES_DORF:
            n = 46; x = Q[0][0] + rb.normal(0, 55, n) + 30; y = Q[0][1] + rb.normal(0, 45, n) - 50; k = np.hypot(x - Q[0][0], y - Q[0][1]) > 14; x, y = x[k], y[k]; n = len(x)
            hz = G.h(x, y); stadt.kisten(g, x, y, rb.uniform(3.5, 6, n), rb.uniform(3, 5, n), rb.uniform(0, 3.1, n), hz - 2, hz + rb.uniform(3, 5.5, n), (np.array([0.80, 0.74, 0.62])[None] * rb.uniform(0.85, 1.08, n)[:, None]).astype(np.float32))
            n = 5200; x = rb.uniform(1700, 4300, n); y = rb.uniform(-2600, 1300, n); f = np.sin(x * 0.009) * np.sin(y * 0.011 + 0.4) + rb.normal(0, 0.5, n)
            k = (f > -0.1) & (stadt.dist_linie(x, y, np.array(stadt.WEGE[0])) > 14) & (np.hypot(x - Q[0][0] - 30, y - Q[0][1] + 50) > 120); x, y = x[k], y[k]; n = len(x); hz = G.h(x, y); r_ = rb.uniform(2.2, 4.0, n)
            col = np.array([0.33, 0.40, 0.27])[None] * (0.8 + 0.4 * rb.random(n))[:, None]; stadt.kugeln(g, x, y, hz + r_ * 0.9, r_ * 1.1, r_ * 0.75, col.astype(np.float32)); stadt.kisten(g, x, y, 0.28, 0.28, 0.0, hz - 1, hz + r_ * 0.5, (0.22, 0.17, 0.12))
        self.m_bet = R.mesh(g) if EIGENES_DORF else None; self.grab = (Q[0][0] + 95, Q[0][1] - 20, float(G.h(Q[0][0] + 95, Q[0][1] - 20)) + 2)
        self.pk = KG.Punkte(Wt, 16); self.menge = KG.Punkte(Wt, 900); r = np.random.default_rng(5)
        k = np.sort(r.integers(int(np.searchsorted(s, self.s_kamm)) + 20, len(P) - 4, 900)); d = Q[np.minimum(k + 1, len(Q) - 1), :2] - Q[k, :2]; d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
        lat = r.uniform(5, 16, 900) * r.choice([-1, 1], 900); x = Q[k, 0] - d[:, 1] * lat; y = Q[k, 1] + d[:, 0] * lat
        self.mg = np.stack([x, y, G.h(x, y) + 1.2], 1); self.mg_s = s[k]
        # Lupen: gehende Figuren (Schrittphasen), Esel mit Reiter, Wegrand am Oelberg, Stube des Kaiphas
        self.g_esel = KG.Geher(Wt, esel_reiter, n=12, schritt=1.1); self.g_jesus = KG.Geher(Wt, lambda ph: KG.jesus_figur(walk=ph), n=12)
        self.g_j = [KG.Geher(Wt, (lambda ph, i=i: KG.pilger_figur(i, 1.64 + 0.03 * i, walk=ph)), n=10) for i in range(4)]
        self.s_A = float(s[np.argmin(np.hypot(Q[:len(P), 0] - 655, Q[:len(P), 1] - 135))]); sA = self.s_A; rr = np.random.default_rng(21)
        F = [KG.pilger_figur(i, 1.60 + 0.03 * i, frau=(i % 3 == 1), kind=(i == 5)) for i in range(6)] + [zweigtraeger(i) for i in range(4)]; g = Geo(); gm = Geo()
        for j in range(96):                                                                          # die Menge am Wegrand (steht, schaut zum Weg)
            sj = sA + rr.uniform(-26, 40); q = self.ort(sj); w = self.ort(sj + 1) - self.ort(sj - 1); a = math.atan2(w[1], w[0]); se = 1 if j % 2 else -1; lat = se * rr.uniform(3.1, 8.0)
            x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat; innen.put(g, F[int(rr.integers(0, 10))], x, y, float(G.h(x, y)), a - se * math.pi / 2 + rr.normal(0.35, 0.3))
        self.m_rand = R.mesh(g)
        tuch = [(0.62, 0.30, 0.22), (0.76, 0.66, 0.50), (0.46, 0.46, 0.55), (0.84, 0.80, 0.70), (0.52, 0.56, 0.44), (0.60, 0.48, 0.36)]
        for j in range(60):                                                                          # Maentel und Zweige auf dem Weg (Mk 11,8)
            sj = sA + rr.uniform(-6, 40); q = self.ort(sj); w = self.ort(sj + 1) - self.ort(sj - 1); a = math.atan2(w[1], w[0]); lat = rr.uniform(-1.8, 1.8); x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat; z = self.zweg(x, y)
            if j % 5 < 2: stadt.kisten(gm, x, y, rr.uniform(0.55, 0.8), rr.uniform(0.35, 0.5), a + rr.normal(0, 0.5), z - 0.2, z + 0.05, tuch[j % 6])
            else:
                b_ = a + rr.normal(0, 0.9); stadt.kisten(gm, x, y, 0.55, 0.018, b_, z, z + 0.07, (0.36, 0.30, 0.18))
                for k in (-0.35, -0.1, 0.15, 0.4): stadt.kisten(gm, x + math.cos(b_) * k, y + math.sin(b_) * k, 0.16, 0.05, b_ + (0.7 if k * 10 % 2 else -0.7), z + 0.02, z + 0.085, (0.30, 0.46, 0.22))
        self.m_tuch = R.mesh(gm); self.m_stube = R.mesh(stube()); self.stube_o = (3000.0, 3000.0, 900.0)
        self.p_B = self.ort(self.s_hof + 15.0); fr = tuple((float(q[0]), float(q[1]), 2.2) for q in (self.ort(self.s_hof + d_) for d_ in np.arange(2.0, 30.0, 2.5)))
        self.mg_B = Wt.menge_um((float(self.p_B[0]), float(self.p_B[1])), r_nah=17.0, r_frei=2.2, n_max=70, frei=fr)
        # Staub-Schwarm auf der Karte: Versatz (Grad) und Verzug je Punkt
        self.sw = r.normal(0, 1.0, (900, 2)); self.sw_lag = r.uniform(0.05, 1.3, 900); self.sw_r = r.uniform(0.3, 1.0, 900) ** 0.6

    # ---------------------------------------------------------------------------------------------------
    def ort(self, s):
        Q, S_ = self.Q, self.s; return np.array([np.interp(s, S_, Q[:, k]) for k in range(3)])

    def gruppe_s(self, ta):
        """Bogenlaenge der Spitze: gestern Bethanien -> Kamm (297,9) -> Fuss der Treppe (313,0); heute morgen Treppe -> Tor -> Hof."""
        if ta < 316.5:
            return float(np.interp(ta, [295.0, 295.6, 297.9, 305.6, 313.0], [0.0, 0.0, self.s_kamm, self.s_kamm + 0.42 * (self.s_fuss - self.s_kamm), self.s_fuss]))
        return float(np.interp(ta, [318.3, 320.3, 321.7, 326.3, 330.0], [self.s_fuss - 30, self.s_tor - 8, self.s_hof + 12, self.s_hof + 18, self.s_hof + 22.8]))   # im Hof Schritttempo (1,3 m/s)

    def lupenbild(self, cam, t, p, gain=1.0, **kw):
        """Wie Welt.lupenbild, aber ohne die Klotz-Pilger auf den Wegen im Umkreis von p (sie staenden riesig im Vordergrund); gain hellt das Bild auf."""
        Wt = self.W; orig = Wt.walker
        def ohne(t_): A = orig(t_); return A[np.hypot(A[:, 0] - p[0], A[:, 1] - p[1]) > 90.0]
        Wt.walker = ohne
        try: im = Wt.lupenbild(cam, t, **kw)
        finally: Wt.walker = orig
        return ImageEnhance.Brightness(im).enhance(gain) if gain != 1.0 else im

    def zweg(self, x, y):
        """Hoehe, auf der man bei (x, y) steht: auf dem Wegband dessen Oberflaeche, sonst das Gelaende."""
        Pb, nb, za, zb = self.band; i = int(np.argmin(np.hypot(Pb[:, 0] - x, Pb[:, 1] - y))); j = min(max(i + (1 if i == 0 or (i < len(Pb) - 1 and np.hypot(*(Pb[i + 1] - (x, y))) < np.hypot(*(Pb[i - 1] - (x, y)))) else -1), 0), len(Pb) - 1)
        if j == i: return float(self.W.G.h(x, y))
        d = Pb[j] - Pb[i]; L = float(np.hypot(*d)); u = float(np.clip(np.dot(np.array([x, y]) - Pb[i], d) / L ** 2, 0, 1)); c = Pb[i] + d * u; n = nb[i] + (nb[j] - nb[i]) * u; v = float(np.dot(np.array([x, y]) - c, n))
        if abs(v) > 2.5: return float(self.W.G.h(x, y))
        a = za[i] + (za[j] - za[i]) * u; b = zb[i] + (zb[j] - zb[i]) * u; return float(b + (a - b) * (v + 2.5) / 5.0)

    def zug(self, s0, zf, reiter, hell_):
        """Der Zug in der Lupe: jede Figur einzeln auf dem Weg (Hoehe zf(x, y)), Schrittphase aus dem Weg. reiter: Jesus auf dem Esel, sonst zu Fuss."""
        def st(s, lat):
            q = self.ort(s); w = self.ort(s + 0.6) - self.ort(s - 0.6); a = math.atan2(w[1], w[0]); x = q[0] - math.sin(a) * lat; y = q[1] + math.cos(a) * lat; return x, y, zf(x, y), a
        hell_(2.5); x, y, z, a = st(s0, 0.0); (self.g_esel if reiter else self.g_jesus).draw(x, y, z, a, s0)
        for i, (off, lat) in enumerate(OFFS + (VORN if reiter else [])):
            x, y, z, a = st(s0 - off, lat); self.g_j[i % 4].draw(x, y, z, a, s0 - off + 0.37 * i)
        hell_(1.0)

    def reise(self, ta):
        T = [k[0] for k in REISE]; i = int(np.clip(np.searchsorted(T, ta, "right") - 1, 0, len(T) - 2)); u = ease(ramp(ta, T[i], T[i + 1]))
        return (REISE[i][1] + (REISE[i + 1][1] - REISE[i][1]) * u, REISE[i][2] + (REISE[i + 1][2] - REISE[i][2]) * u)

    def landkarte(self, o, ta):
        ka = 1.0 - ramp(ta, 286.5, 287.6)
        if ka <= 0: return 0.0
        v = _mix(V0, V1, ease(ramp(ta, 255.3, 257.0))); v = _mix(v, V2, ease(ramp(ta, 278.1, 280.3))); v = _mix(v, V3, ease(ramp(ta, 283.0, 285.4)))
        im, px = self.W.karte.bild(*v); im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        nah = ramp(ta, 255.6, 257.0) * (1 - ramp(ta, 278.1, 279.4)); weit = 1 - nah; sued = ramp(ta, 283.4, 285.2); QS = drei.QS
        def name(lo, la, s, a, col=TEXT, size=22, seite="r", r=4.5, dy=-12, dx=12, sp=2.0):
            q = px(lo, la); o.dot(q, r, col, a * ka); o.text((q[0] + (dx if seite == "r" else -dx), q[1] + dy), s, "Inter-Bold.otf", size, col, a * ka, "l" if seite == "r" else "r", sp)
        # Namen der Landschaft
        q = px(35.38, 33.03); o.text(q, "GALILEE", "Inter-Bold.otf", 40, TEXT, ka * ramp(ta, 249.9, 250.5) * weit * (1 - ramp(ta, 281.5, 283.0)), "m", 10.0)
        q = px(35.07, 32.98); o.text(q, "GALILEE", "Inter-Bold.otf", 34, TEXT_DIM, ka * nah * 0.9, "m", 12.0)
        q = px(35.59, 32.80); o.text(q, "SEA OF", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0); o.text((q[0], q[1] + 20), "GALILEE", "Inter-Medium.otf", 15, (120, 150, 195), ka * nah, "m", 2.0)
        q = px(35.60, 32.30); o.text(q, "JORDAN", "Inter-Medium.otf", 16, (120, 150, 195), ka * ramp(ta, 279.6, 280.4) * (1 - sued), "l", 2.0)
        q = px(35.42, 31.50); o.text(q, "DEAD SEA", "Inter-Medium.otf", 15, (120, 150, 195), ka * weit * (1 - nah) * (1 - sued) * (1 - ramp(ta, 254.5, 255.5) * (1 - ramp(ta, 279.6, 280.4))), "r", 2.0)
        q = px(35.0, 31.62); o.text(q, "JUDAEA", "Inter-Bold.otf", 30, TEXT_DIM, ka * ramp(ta, 279.6, 280.4) * (1 - sued) * 0.9, "m", 10.0)
        # 100 km: Jerusalem – Nazareth (Luftlinie ~ 103 km)
        a = pulse(ta, 251.3, 256.0, 0.2, 0.8)
        if a > 0:
            A_, B_ = px(*J), px(*NAZ); KG.strich(o, [A_, B_], ease(ramp(ta, 251.4, 252.8)), AMBER, 3.0, a * ka, luecke=7)
            m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a2 = a * ka * ramp(ta, 252.3, 252.8); o.plate((m[0] + 22, m[1] - 26, m[0] + 196, m[1] + 26), 0.9 * a2); o.text((m[0] + 38, m[1] - 17), "≈ 100 KM", "Inter-Bold.otf", 28, AMBER, a2, "l", 1.5, shadow=False)
        name(*J, "JERUSALEM", (1 - nah), AMBER, 26, r=6, seite="l" if sued > 0.5 else "r", dy=-30, dx=14, sp=2.5)   # wie das letzte Bild von k03
        name(*NAZ, "NAZARETH", ramp(ta, 254.8, 255.2) * (1 - ramp(ta, 281.5, 283.0)), TEXT, 24 + 4 * nah, seite="l", r=5.5)
        for i, (s, lo, la, se) in enumerate(DOERFER): name(lo, la, s, nah * ramp(ta, 256.4 + 0.15 * i, 257.0 + 0.15 * i) * 0.85, TEXT_DIM, 17, seite=se, r=3.2, dy=-10)
        # Schwarm: erst Dutzende, dann Tausende
        b = np.array(px(*self.reise(ta))); ab = ramp(ta, 254.9, 255.3) * (1 - ramp(ta, 279.0, 280.4))
        n = int(np.interp(ta, [260.8, 261.6, 263.6, 265.6, 270.5], [0, 14, 60, 420, 900])); aS = ka * (1 - ramp(ta, 278.3, 279.8))
        if n > 0 and aS > 0:
            rad = np.interp(ta, [260.8, 263.6, 265.6, 270.5], [10, 16, 34, 58]); lay = o._layer(); d = ImageDraw.Draw(lay); c = (*AMBER, int(215 * aS))
            for i in range(n):
                q = px(*self.reise(ta - self.sw_lag[i])); x = (q[0] + self.sw[i, 0] * rad * self.sw_r[i] * 0.55) * QS; y = (q[1] + self.sw[i, 1] * rad * self.sw_r[i] * 0.55) * QS; rr = 1.9 * QS
                d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=c)
            o.im.alpha_composite(lay)
        # der Weg nach Sueden: Jordantal – Jericho (282,4) – Bethanien (286,4)
        a = ka * ramp(ta, 280.6, 281.0)
        if a > 0:
            Pp = KG.glatt([px(*q) for q in SUED]); e = KG.strich(o, Pp, ease(ramp(ta, 281.0, 282.4)), BT, 4.0, a)
            P2 = KG.glatt([px(*q) for q in [JER, (35.40, 31.83), (35.32, 31.79), BET]]); e2 = KG.strich(o, P2, ease(ramp(ta, 285.6, 286.4)), BT, 4.0, a)
            b = np.array(e2 or e or b); ab = max(ab, a)
            name(*JER, "JERICHO", ramp(ta, 282.3, 282.6), TEXT, 26, r=5.5)
            a2 = a * pulse(ta, 283.3, 286.6, 0.2, 0.3)
            if a2 > 0:
                A_, B_ = px(*JER), px(*J); KG.strich(o, [A_, B_], ease(ramp(ta, 283.4, 284.3)), AMBER, 3.0, a2, luecke=7); m = ((A_[0] + B_[0]) / 2, (A_[1] + B_[1]) / 2); a3 = a2 * ramp(ta, 283.9, 284.3)
                o.plate((m[0] - 80, m[1] - 70, m[0] + 80, m[1] - 22), 0.9 * a3); o.text((m[0], m[1] - 62), "≈ 25 KM", "Inter-Bold.otf", 26, AMBER, a3, "m", 1.5, shadow=False)
            name(*BET, "BETHANY", ramp(ta, 285.7, 286.0), TEXT, 24, r=5.0, dy=10)
        if ab > 0:
            o.dot(tuple(b), 13 + 3 * math.sin(ta * 5), BT, ab * ka * 0.25); o.dot(tuple(b), 8.0, BT, ab * ka, outline=(240, 246, 255))
            a = ka * pulse(ta, 258.5, 267.6, 0.3, 0.5)
            if a > 0:
                o.line([(b[0] - 8, b[1] - 10), (b[0] - 60, b[1] - 64)], BT, 2.0, a * 0.9); w = 318
                o.plate((b[0] - 60 - w, b[1] - 90, b[0] - 60, b[1] - 38), 0.9 * a); o.text((b[0] - 60 - w + 18, b[1] - 81), "JESUS OF NAZARETH", "Inter-Bold.otf", 26, BT, a, "l", 1.5, shadow=False)
            a = ka * pulse(ta, 276.6, 279.0, 0.3, 0.5)                                               # "... wanted to make him king"
            if a > 0: o.plate((b[0] - 62, b[1] - 128, b[0] + 62, b[1] - 80), 0.9 * a); o.text((b[0], b[1] - 119), "KING?", "Inter-Bold.otf", 26, AMBER, a, "m", 3.0, shadow=False)
        a = ka * pulse(ta, 270.2, 278.2, 0.3, 0.5); KG.tafel(o, "5,000", "followed him out into the wilderness", a, gross=56)
        KG.quelle(o, "AS TOLD IN THE GOSPELS  ·  MARK 6  ·  JOHN 6" if ta < 276.4 else "JOHN 6:15", a)
        o.text((1824, 1036), "TODAY'S COASTLINES  ·  ROUTES SCHEMATIC", "Inter-Medium.otf", 16, TEXT_DIM, ka * 0.9 * ramp(ta, 249.5, 250.2), "r", 1.5)
        return ka

    def kamera(self, ta):
        b = self.bet; kp = self.W.kp
        return KG.fahrt([(249.2, (1180, -385, 0, 4000, 286, 60, 38)), (286.5, (1180, -385, 0, 4000, 286, 60, 38)), (290.8, (1800, -560, 0, 1700, 288, 40, 37)), (295.0, (2050, -660, -20, 1150, 290, 31, 36)),
                         (298.2, (1050, -80, 60, 1200, 284, 25, 34)), (302.5, (700, 80, 50, 900, 278, 23, 35)), (307.0, (470, 150, 30, 640, 274, 22, 36)), (312.6, (270, 40, 22, 430, 271, 23, 36)),
                         (316.5, (235, 0, 30, 400, 270, 27, 36)), (320.2, (190, -8, HOF, 340, 271, 36, 36)), (323.0, (170, -30, HOF, 300, 273, 46, 36)), (326.3, SCHLUSS), (328.0, (SCHLUSS[0] - 6, SCHLUSS[1] - 6, HOF, SCHLUSS[3] - 8, 277, 56.5, 36))], ta)

    def frame(self, t):
        Wt = self.W; R = self.R; ta = A0 + t; cam = self.kamera(ta); Eo, xo = self.Eo, self.xo
        sg = self.gruppe_s(ta); gp = self.ort(sg); v = self.ort(sg + 2.0) - self.ort(sg - 2.0); ang = math.atan2(v[1], v[0])
        G = Wt.G; L1 = L2 = L3 = None
        aK = pulse(ta, 250.2, 258.2, 0.4, 0.4)                                                       # Kaiphas zu Hause: die ersten Berichte
        if aK > 0:
            X, Y, Z = self.stube_o; M = innen.place(X, Y, Z, 0.0)
            def ex(hell_): hell_(1.9); R.draw(self.m_stube, M=M); hell_(1.0)
            L3 = Wt.lupenbild(KG.lupencam((X + 2.75, Y + 2.3, Z), 4.0 - 8.0 * ramp(ta, 250.2, 258.2), 9.0, 6.6, 1.05, fov=30), t, extra=ex, volk=False, kaiphas=False)
        aE = pulse(ta, 299.0, 314.5, 0.4, 0.4)                                                       # Einzug: Esel, Juenger, Maentel und Zweige
        if aE > 0:
            sE = self.s_A - 9.0 + 1.25 * (ta - 299.0); q = self.ort(sE); w = self.ort(sE + 1) - self.ort(sE - 1); aw = math.atan2(w[1], w[0]); aR = ramp(ta, 305.4, 306.6)
            def ex(hell_):
                if aR > 0: hell_(2.2); R.draw(self.m_rand, alpha=aR); R.draw(self.m_tuch, count=None, alpha=ramp(ta, 306.8, 308.6)); hell_(1.0)
                self.zug(sE, self.zweg, True, hell_)
            L2 = self.lupenbild(KG.lupencam((q[0] - math.cos(aw) * 1.5, q[1] - math.sin(aw) * 1.5, self.zweg(q[0], q[1])), 90 - math.degrees(aw) + 180 - 36 + 16 * ramp(ta, 299.0, 314.5), 3.0, 10.0, 1.1, fov=30), t, q, gain=1.55, extra=ex)
        aL = pulse(ta, 321.9, 326.1, 0.4, 0.3)
        if aL > 0:
            def ex(hell_): self.zug(sg, lambda x, y: HOF + 0.03, False, hell_)
            L1 = self.lupenbild(KG.lupencam((gp[0] - math.cos(ang) * 2.0, gp[1] - math.sin(ang) * 2.0, HOF), 90 - math.degrees(ang) + 180 - 30 + 10 * ramp(ta, 321.9, 326.1), 8.0, 11.5, 1.0, fov=28), t, gp, gain=1.5, extra=ex, menge=self.mg_B)
        sold = max(pulse(ta, 312.3, 316.6, 0.5, 1.2), 0.0)
        hell = Wt.bild(cam, t, sold=sold)
        if self.m_bet is not None: R.draw(self.m_bet)
        a = pulse(ta, 292.6, 296.0, 0.3, 0.8)
        if a > 0: Wt.marke(self.grab, 9.0, BERN, emis=a)
        # 3 km: Bethanien – Tempel
        a = pulse(ta, 287.5, 294.6, 0.3, 0.8); R.line(self.l_3km, BERN, 2.2, a, emis=2.0, dash=45.0, to=ease(ramp(ta, 287.7, 288.9)), depth="vorn", vor=0.3)
        a = pulse(ta, 295.0, 314.6, 0.6, 1.0); R.line(self.l_str, KG.BLAU, 2.4, a * 0.55, emis=1.8, depth="vorn", vor=0.05, to=float(np.clip(sg / self.s_fuss, 0, 1)))
        d = float(np.linalg.norm(cam.eye - gp))
        # die Menge saeumt den Weg (305,6–312), Lichter gehen auf, wenn die Spitze naht
        aM = pulse(ta, 305.0, 314.8, 0.3, 1.2)
        if aM > 0:
            k = self.mg_s < sg + 110 + 300 * ramp(ta, 305.6, 308.0); gr = np.clip((sg + 110 + 300 * ramp(ta, 305.6, 308.0) - self.mg_s) / 60, 0, 1) * d * 0.0042
            self.menge.draw(self.mg[k], gr[k] * 0.8, BERN, emis=0.5 * aM)
        # Jesus (gross, blau) und zwoelf dahinter
        aG = max(pulse(ta, 294.8, 314.6, 0.4, 1.2), ramp(ta, 318.3, 318.9))
        if aG > 0:
            ab = max(1.6, d * 0.011); P = [gp + np.array([0, 0, 0.4])]; G = [max(2.2, d * 0.0105)]
            for i in range(12):
                q = self.ort(max(0.0, sg - ab * (1.4 + 0.75 * i))); w = self.ort(max(0.0, sg - ab * (1.4 + 0.75 * i)) + 1.0) - q; n = np.array([-w[1], w[0]]) / max(1e-6, math.hypot(w[0], w[1]))
                P.append(q + np.array([*(n * ab * 0.42 * (1 if i % 2 else -1)), 0.3])); G.append(max(1.2, d * 0.0058))
            self.pk.draw(np.array(P), np.array(G) * aG, KG.BLAU, emis=0.3)
        a = pulse(ta, 320.0, 326.3, 0.5, 0.1); R.line(Wt.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        Wt.schluss(cam, t)

        o = Overlay(cam); kp = Wt.kp
        b3 = (self.bet[0], self.bet[1], self.bet[2] + 12)
        KG.schild(o, b3, "BETHANY", pulse(ta, 287.2, 298.0, 0.4, 0.6), dx=-90, dy=-110, size=30, sub="≈ 3 KM from the temple" if ta >= 288.6 else None)
        KG.schild(o, (60.0, 0.0, HOF + 70), "THE TEMPLE", pulse(ta, 287.6, 296.0, 0.4, 0.6), dx=-80, dy=-90, size=24, fill=AMBER)
        KG.schild(o, (1000.0, -40.0, 92.0), "MOUNT OF OLIVES", pulse(ta, 296.6, 304.5, 0.4, 0.6), dx=-100, dy=100, size=26)
        KG.schild(o, self.grab, "THE TOMB", pulse(ta, 292.8, 296.0, 0.3, 0.6), dx=110, dy=-60, size=24, fill=AMBER)
        KG.quelle(o, "JOHN 11", pulse(ta, 290.6, 295.0, 0.3, 0.4))
        if aG > 0 and ta < 315:
            KG.schild(o, tuple(gp + np.array([0, 0, 2 + d * 0.012])), "JESUS", pulse(ta, 297.9, 312.0, 0.4, 0.6), dx=90, dy=-80, size=28, fill=BT, sub="on a donkey" if ta >= 299.2 else None, dot=False)
        KG.quelle(o, "ZECHARIAH 9:9", pulse(ta, 302.2, 307.2, 0.3, 0.5))
        KG.quelle(o, "MARK 11  ·  JOHN 12", pulse(ta, 307.6, 314.6, 0.3, 0.5))
        KG.schild(o, self.tor3, "EAST GATE", pulse(ta, 318.5, 322.0, 0.4, 0.5), dx=-60, dy=-120, size=24, sub="gate not recorded – shown: east gate")
        KG.schild(o, (kp[0], kp[1], kp[2] + 2), "CAIAPHAS", pulse(ta, 320.0, 326.3, 0.4, 0.2), dx=-110, dy=110, size=26, fill=AMBER, dot=False)
        if L1 is not None: KG.lupe(o, L1, (1330, 740), 215, o.cam.px(tuple(gp + np.array([0, 0, 2.0]))), aL, BT, "JESUS OF NAZARETH", "with twelve followers from Galilee", seite="u")
        if L2 is not None: KG.lupe(o, L2, (1560, 700), 250, o.cam.px(tuple(gp + np.array([0, 0, 2.0]))), aE, BT, "THE ENTRY", "cloaks and branches on the road  ·  Mark 11" if ta >= 306.8 else "from Bethany over the Mount of Olives", seite="u")
        self.landkarte(o, ta)
        if L3 is not None: KG.lupe(o, L3, (300, 760), 205, None, aK, AMBER, "CAIAPHAS", "the first reports reach his house", seite="u")
        gestern = 295.0 <= ta < 317.4
        KG.uhr(o, 0 if gestern else 1, ramp(ta, 250.3, 251.0), marke=(5, "PASSOVER", 1.0))   # k03 endet ohne Uhr
        if gestern: o.text((KG.UX0 - 14, KG.UY + 46), "YESTERDAY", "Inter-Bold.otf", 16, AMBER, ramp(ta, 295.0, 295.4), "l", 1.5, shadow=False)
        elif ta >= 317.4: o.text((KG.UX0 + KG.UDX, KG.UY + 46), "THIS MORNING", "Inter-Bold.otf", 16, AMBER, ramp(ta, 317.4, 317.8), "m", 1.5, shadow=False)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=1.0)

if __name__ == "__main__": run(Szene())
