"""k16 – Freitag, kurz vor neun: der Weg hinaus (20:22,6–21:15,6). "In paintings it's a long road up a mountain. On the map it's 350 metres."
Vom Platz vor dem Palast nach Norden, ein paar Gassen bis zum naechsten Tor der Stadtmauer (Gennath-Tor). Er soll den Querbalken selbst tragen;
nach der Geisselung kann er nicht. Am Tor greifen die Soldaten einen Mann, der vom Feld hereinkommt: Simon, ein Pilger aus Kyrene in
Nordafrika (Mk 15,21). Gleich vor dem Tor liegt Golgatha: kein Berg, ein alter Steinbruch direkt an der Strasse – mit Absicht: Rom kreuzigt, wo
alle vorbeimuessen (Ps.-Quintilian, Decl. 274). Unter der heutigen Kirche fanden Archaeologen genau das: Steinbruch, Felsgraeber, Spuren eines Gartens.
ANFANG: exakt K_15_16 = (Mitte PALAST_PLATZ, Platzhoehe + 10; 420 m, az 200, el 42, fov 36), Sonne (108, 36) wie k15-Ende; der Zug (Gefangener,
        vier Soldaten) auf der Terrasse noerdlich des Richterstuhls, Stand und Tempo wie in k15 (s = 1,95 m/s seit 1215,6). Keine Blende.
ENDE:   exakt K17.K_16_17 = (GOLGATHA, G.h + 3; 120 m, az 215, el 30, fov 36), Sonne (112, 38), keine Blende. Alles, was k17 im ersten Bild
        zeigt, kommt aus k17 selbst (self.k17: die drei Pfosten auf dem Felssporn, sechs Soldaten, Vorbeigehende, die Frauen von fern); die
        vier Soldaten des Zugs enden auf vier der sechs Plaetze von k17, der Gefangene und Simon stehen am Fuss des Felsens (von der
        Schlusskamera aus hinter dem Sporn).
ANNAHMEN (im Bild als "assumed"/"schematic" gekennzeichnet, wo es darauf ankommt):
  - Der Weg ist nicht ueberliefert. Im Modell: Nordtreppe der Terrasse – am Palast entlang nach Norden – die Ost-West-Strasse – ein kleiner
    Platz vor dem Tor (die Szene raeumt dafuer Haeuser beiseite, wie k13 seine Gasse) – Gennath-Tor – Strasse nach Norden. Laenge im Modell
    siehe Protokoll (print); der Sprecher nennt 350 m: so weit ist es in der Luftlinie vom Platz bis zum Felsen (im Bild als Messlinie).
  - Gennath-Tor (Josephus, Bell. 5.146) als "naechstes Tor": Lage im Modell angenommen. Die Zweite Mauer setzt im Stadtmodell mitten in der
    Durchfahrt an (das Tor waere nach Norden zu); die Szene laesst sie an der Ostflanke des Torbaus beginnen (nur in dieser Szene; siehe _umbau).
  - Querbalken (patibulum) statt des ganzen Kreuzes: bei roemischen Kreuzigungen ueblich (Plautus; Seneca), fuer diesen Fall nicht gesagt.
    Die aufrechten Pfosten stehen schon an der Hinrichtungsstaette (auf dem Felssporn, Geometrie aus k17) – angenommen.
  - Simon traegt den Balken HINTER ihm (Lk 23,26). Wie er aussah, was er trug, wo genau die Soldaten ihn griffen ("am Tor" sagt der Sprecher,
    die Evangelien nur: als sie hinausgingen): frei gestaltet. Zahl der Soldaten (vier, Joh 19,23) und der Zuschauer: angenommen.
  - Umriss der heutigen Grabeskirche: schematisch (Rotunde ueber dem Grab, Langbau ueber dem Felsen), nicht massstaeblich vermessen.
python3 code/k16_weg.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
from stadt import Rahmen
import innen
import k_gemein as KG
import k15_urteil as K15                     # dieselben Figuren wie am Ende von k15 (Soldat, Gefangener, Pilatus)
import k17_golgatha as K17                   # Schlussbild = Anfang von k17: Pfosten, Soldaten, Vorbeigehende von dort

A0, A1 = 1222.6, 1275.6      # TONSPUR (quellen/wortzeiten-900-1777s.json): "In paintings …" 1223,0 – "… the traces of a garden." 1275,3 ("Nine o'clock" 1275,9 = k17)
BERN = (1.0, 0.72, 0.27); ROT = K15.ROT; HOLZ = (0.33, 0.23, 0.14)
_PM = ((stadt.PALAST_PLATZ[0] + stadt.PALAST_PLATZ[2]) / 2, (stadt.PALAST_PLATZ[1] + stadt.PALAST_PLATZ[3]) / 2)
GOL = stadt.GOLGATHA
T15 = 1215.6                 # k15: "through the same gate" – seitdem geht der Zug mit 1,95 m/s
T_RAFF0, T_RAFF1 = 1225.2, 1233.2        # Zeitraffer 1: Platz – Gassen – vor das Tor (nur Marken)
T_HALT = 1239.6                          # "after the flogging he can't"
T_KNIE = 1240.3
T_GRIFF = 1243.2                         # "grab a man"
T_HEBT = 1247.0                          # "force him to carry it"
T_AUF = 1247.7
T_LOS = 1249.6
T_RAFF2, T_RAFF3 = 1254.4, 1267.6        # Zeitraffer 2: durch das Tor – die Strasse – zum Steinbruch
T_AN = 1272.2
def sonne(ta): return float(np.interp(ta, [A0, A1], [108.0, 112.0])), float(np.interp(ta, [A0, A1], [36.0, 38.0]))


def glatt_s(keys, ta, b=0.4):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def _cum(P): P = np.asarray(P, float); return np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1))])

def band_mitte(L):
    """Mittellinie eines Wegbands, genau wie stadt.band sie rundet."""
    L = np.asarray(L, float); seg = np.linalg.norm(np.diff(L, axis=0), axis=1); s = np.concatenate([[0], np.cumsum(seg)])
    u = np.linspace(0, s[-1], max(2, int(s[-1] / 5.0)) + 1); P = np.stack([np.interp(u, s, L[:, 0]), np.interp(u, s, L[:, 1])], 1)
    for _ in range(3): P[1:-1] = (P[:-2] + P[1:-1] * 2 + P[2:]) / 4
    return P

def band_z(G, P, breite, hub, netz=False):
    """Hoehe der Bandmitte (wie stadt.band die Raender setzt)."""
    H = (lambda x_, y_: np.maximum(G.h(x_, y_), stadt.netz_h(G, x_, y_))) if netz else G.h
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    A = P + nrm * breite / 2; B = P - nrm * breite / 2; hp = H(P[:, 0], P[:, 1])
    return (np.maximum(H(A[:, 0], A[:, 1]), hp) + np.maximum(H(B[:, 0], B[:, 1]), hp)) / 2 + hub

def quer_max(G, P, hw, n=5):
    d = np.gradient(P, axis=0); d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9); nrm = np.stack([-d[:, 1], d[:, 0]], 1)
    return np.max(np.stack([G.h(P[:, 0] + nrm[:, 0] * q, P[:, 1] + nrm[:, 1] * q) for q in np.linspace(-hw, hw, n)], 0), 0)

def pflaster(g, P, Z, hw, col):
    """Gepflasterter Streifen aus kurzen Platten quer zum Weg (jede Platte eben; Sockel 9 m tief)."""
    P = np.asarray(P, float); m = (P[:-1] + P[1:]) / 2; d = P[1:] - P[:-1]; ln = np.linalg.norm(d, axis=1); z = (Z[:-1] + Z[1:]) / 2
    stadt.kisten(g, m[:, 0], m[:, 1], ln / 2 + 0.04, hw, np.arctan2(d[:, 1], d[:, 0]), z - 9.0, z, col)


# ------------------------------------------------------------------------------------------------ Figuren
def jesus_balken(walk=None):
    """Der Verurteilte traegt den Querbalken (patibulum) quer ueber beiden Schultern, die Arme darueber gehakt; gebeugt."""
    j = KG.jesus_figur(walk=walk, reach=((-0.02, 0.60, 1.43), (-0.02, -0.60, 1.43)), lean=0.24, nod=0.22, tempo="schleichen" if walk is not None else "walk")
    a, b = np.asarray(j.hands[0], float), np.asarray(j.hands[1], float); m = (a + b) / 2; d = (a - b) / max(float(np.linalg.norm(a - b)), 1e-6)
    off = np.array([-0.075, 0.0, 0.035]); innen.limb(j, m + off - d * 0.93, m + off + d * 0.93, 0.085, 0.085, HOLZ, 4); return j

def simon(walk=None, balken=False, **kw):
    """Simon von Kyrene (frei gestaltet): ockerfarbenes Gewand, Kopftuch, Arbeitsguertel. balken: der Balken auf der rechten Schulter."""
    a = dict(kopf=(0.86, 0.80, 0.66), kopfart="tuch", bart=(0.16, 0.12, 0.10), guertel=(0.36, 0.26, 0.16), sandalen=(0.30, 0.2, 0.13), saum=(0.50, 0.36, 0.16)); a.update(kw)
    if balken: a["reach"] = ((0.30, -0.10, 1.50), (0.34, -0.22, 1.47)); a.setdefault("lean", 0.10)
    g = KG.gewandfigur(1.76, (0.74, 0.58, 0.30), walk=walk, skin=(0.62, 0.45, 0.33), **a)
    if balken: innen.limb(g, (-0.78, -0.215, 1.49), (1.02, -0.215, 1.60), 0.085, 0.085, HOLZ, 4)
    return g

ZUSCHAUER = [lambda: KG.pilger_figur(0), lambda: KG.pilger_figur(1, turn=0.3), lambda: KG.pilger_figur(2, frau=True), lambda: KG.pilger_figur(3, arms=((0.1, 0.2), (1.2, 1.9))),
             lambda: KG.pilger_figur(4, frau=True, nod=0.15), lambda: KG.pilger_figur(5, turn=-0.3), lambda: KG.pilger_figur(1, kind=True)]


class Szene:
    name = "k16"; DUR = A1 - A0; out = "k16_weg.mp4"

    def __init__(self):
        zurueck = self._umbau()
        try: self.W = Wt = KG.Welt()
        finally: zurueck()
        self.R = R = Wt.R; self.G = G = Wt.G
        self.zp = float(G.zplatz); self.zt = self.zp + 3.2; self.x1 = stadt.PALAST[2]; self.yT = stadt.PALAST_TERRASSE[1]
        welt_ = KG.Welt; KG.Welt = lambda: Wt                                        # k17 auf DERSELBEN Welt aufbauen (kein zweites Stadtmodell)
        try: self.k17 = K17.Szene()
        finally: KG.Welt = welt_
        self._route(); self._figuren(); self._kulisse(); self._kamera()
        self.p_b = KG.Punkte(Wt, 2); self.p_m = KG.Punkte(Wt, 8); self.p_v = KG.Punkte(Wt, 400, figur=True); self.p_k = KG.Punkte(Wt, 8, figur=True); self.p_s2 = KG.Punkte(Wt, 2, figur=True)
        self._karte = None

    # -------------------------------------------------------------------------------------------- Stadtmodell: zwei Gassen frei, Zweite Mauer an die Torflanke
    def _linien(self):
        """Die Stuecke des Wegs, fuer die Haeuser weichen muessen: Streifen am Palast (schmal) und der Platz vor dem Tor (breit)."""
        x1 = stadt.PALAST[2]; d_ = stadt.PALAST_PLATZ[3]; Pow = band_mitte(stadt.OST_WEST); k = int(np.where(Pow[:, 0] < -447.0)[0][-1])
        Rt = Rahmen(stadt.GENNATH, math.radians(5.0)); gs = Rt.P(0.0, -6.5)
        La = np.array([(x1 + 4.0, d_ + 0.02), (x1 + 4.0, -240.0), (x1 + 5.5, -226.0), (-601.5, -217.6), tuple(Pow[1])])
        Lc = np.array([tuple(Pow[k]), (-441.5, -189.5), (-437.6, -179.0), tuple(gs)])
        return La, Lc, Pow, k, Rt

    def _umbau(self):
        """Haengt sich fuer den Aufbau der Stadt in stadt.hausblock/hausdetails/haeuser (wie k13: Haeuser im Weg werden deckungsgleich auf ihr
        Nachbarhaus gesetzt, die Zufallsfolge bleibt) und in stadt.mauer (die Zweite Mauer beginnt an der Ostflanke des Gennath-Torbaus statt
        mitten in der Durchfahrt). Gibt eine Funktion zurueck, die alles wieder zuruecksetzt."""
        hb, hd, hs, mau = stadt.hausblock, stadt.hausdetails, stadt.haeuser, stadt.mauer; La, Lc, _, _, Rt = self._linien(); merk = {}
        def tausch(x, y, hx, hy, *rest):
            A = [np.array(a_, float) for a_ in (x, y, hx, hy) + rest]
            if "i" not in merk:
                gr = np.maximum(A[2], A[3]); weg = (stadt.dist_linie(A[0], A[1], La) <= gr + 2.9) | (stadt.dist_linie(A[0], A[1], Lc) <= gr + 7.6); i = np.where(weg)[0]; k = np.where(~weg)[0]
                merk["i"] = i; merk["j"] = np.array([k[int(np.argmin(np.hypot(A[0][k] - A[0][q], A[1][k] - A[1][q])))] for q in i], int); print("k16: %d Haeuser versetzt" % len(i), flush=True)
            for a_ in A:
                if len(merk["i"]): a_[merk["i"]] = a_[merk["j"]]
            return A
        def hausblock(g, G, x, y, hx, hy, dreh, h, ton, r, **kw):
            if kw.get("tuer") != 1.0: return hb(g, G, x, y, hx, hy, dreh, h, ton, r, **kw)
            x, y, hx, hy, dreh, h, ton = tausch(x, y, hx, hy, dreh, h, ton); return hb(g, G, x, y, hx, hy, dreh, h, ton, r, **kw)
        def hausdetails(g, G, x, y, hx, hy, dreh, h, zf, ton, ober, r):
            x, y, hx, hy, dreh, h, ton, ob = tausch(x, y, hx, hy, dreh, h, ton, ober); return hd(g, G, x, y, hx, hy, dreh, h, zf, ton, ob > 0.5, r)
        def haeuser(g, G):
            hs(g, G)
            if len(merk.get("i", ())):
                for k_ in ("x", "y", "z", "dreh"): stadt.HAUS[k_] = np.array(stadt.HAUS[k_]); stadt.HAUS[k_][merk["i"]] = stadt.HAUS[k_][merk["j"]]
        def mauer(g, G, L, *a, **kw):
            if L is stadt.MAUER2: L = [tuple(Rt.P(7.0, 3.5)), (-442.2, -60.0)] + list(L[1:])
            return mau(g, G, L, *a, **kw)
        stadt.hausblock, stadt.hausdetails, stadt.haeuser, stadt.mauer = hausblock, hausdetails, haeuser, mauer
        def zurueck(): stadt.hausblock, stadt.hausdetails, stadt.haeuser, stadt.mauer = hb, hd, hs, mau
        return zurueck

    # -------------------------------------------------------------------------------------------- Boden auf Terrasse und Platz (wie k15)
    def boden15(self, x, y):
        x1 = self.x1; yT = self.yT; zp, zt = self.zp, self.zt
        if x < x1 - 0.3: return zt + 0.04
        if x <= x1 + 9.0 and abs(y - yT) <= 13.0: return zt + 0.04
        if x <= x1 + 4.5:
            for sg in (-1, 1):
                d = sg * (y - yT) - 13.0
                if 0.0 < d <= 5.6: return zt - 0.4 * (int(d / 0.8) + 1)
        return zp + 0.03

    # -------------------------------------------------------------------------------------------- der Weg (ANNAHME) mit Hoehen
    def _route(self):
        G = self.G; R = self.R; x1 = self.x1; yT = self.yT; zp = self.zp; La, Lc, Pow, k, Rt = self._linien(); g = Geo(); PF = stadt.PFLASTER * 0.95
        W_ = lambda L, n=2, d=0.25: KG.weg(KG.glatt(np.array(L, float), n), d)[0]
        # 1 Terrasse – Nordtreppe – Platz (die ersten sechs Punkte wie k15: derselbe Ort bei A0)
        P1 = W_([(x1 - 1.5, yT), (x1 + 1.2, yT), (x1 + 4.3, yT + 1.6), (x1 + 4.3, yT + 9.6), (x1 + 2.2, yT + 13.0), (x1 + 1.4, yT + 19.0), tuple(La[0])])
        Z1 = np.array([self.boden15(x, y) for x, y in P1])
        # 2 gepflasterter Streifen am Palast entlang hinab zur Ost-West-Strasse
        zow = band_z(G, Pow, 5.0, 0.22)
        P2 = W_(La, 2, 0.5); u = _cum(P2); Z2 = np.maximum(zp - 0.02 + (zow[1] - 0.03 - zp + 0.02) * u / u[-1], quer_max(G, P2, 2.6) + 0.12); Z2[-6:] = np.minimum(Z2[-6:], zow[1] - 0.03)
        pflaster(g, P2, Z2, 2.6, PF)
        # 3 die Ost-West-Strasse (Band des Stadtmodells)
        P3 = Pow[1:k + 1]; Z3 = zow[1:k + 1]
        # 4 der Platz vor dem Tor
        za, zm, zb = [float(G.h(*Rt.P(0, v))) for v in (-6.5, 0.0, 6.5)]; n = max(3, int(round(abs(za - zb) / 0.2))); hub = max(0.15, zm + 0.15 - (za + zb) / 2)
        ztor = max(za, zb) + hub; dz = abs(za - zb) / n; self.tor = (Rt, n, ztor, dz, za > zb)
        P4 = W_(Lc, 2, 0.5); u = _cum(P4); Z4 = np.maximum(zow[k] - 0.04 + (ztor - zow[k] + 0.04) * u / u[-1], quer_max(G, P4, 7.0) + 0.12); e = np.clip((u - (u[-1] - 4.0)) / 4.0, 0, 1); Z4 = Z4 * (1 - e) + ztor * e
        hw = np.interp(u, [0, 6, u[-1] - 3.0, u[-1]], [3.0, 7.0, 7.0, 5.0]); pflaster(g, P4, Z4, ((hw[:-1] + hw[1:]) / 2), PF); self.platz = (P4, Z4, hw)
        # 5 durch das Tor: Stufen (wie stadt.tore sie baut)
        v = np.arange(-6.5, 6.5001, 0.25); P5 = np.stack(Rt.P(np.zeros_like(v), v), 1)
        i5 = np.clip(np.floor((v + 6.5) / (13.0 / n)), 0, n - 1); i5 = i5 if za > zb else (n - 1 - i5); Z5 = ztor - dz * (i5 + 1)
        # 6 Stufen und Rampe vom Tor zur Strasse, 7 die Strasse nach Norden (Band des Stadtmodells), 8 Abzweig zum Felsen
        Pr = band_mitte(stadt.WEGE[4]); zr = band_z(G, Pr, 5.0, 0.35, True)
        P6 = KG.weg(np.array([tuple(P5[-1]), tuple(Pr[0]), tuple(Pr[1])]), 0.5)[0]; u = _cum(P6); Z6 = np.maximum(Z5[-1] - 0.02 + (zr[1] - 0.03 - Z5[-1] + 0.02) * u / u[-1], quer_max(G, P6, 2.3) + 0.12)
        Z6[-4:] = np.minimum(Z6[-4:], zr[1] - 0.03); pflaster(g, P6, Z6, 2.3, PF)
        Rg = self.Rg = Rahmen(GOL, 0.35); m = int(np.argmin(np.abs(Pr[:, 1] - (GOL[1] - 34.0)))); self.m_ab = m
        P7 = Pr[1:m + 1]; Z7 = zr[1:m + 1]
        # 8 von der Strasse ueber den Steinbruchboden an die Suedseite des Felssporns (kein gebauter Weg: k17 zeigt dort keinen)
        P8 = KG.weg(KG.glatt(np.array([tuple(Pr[m]), tuple(Pr[m] + (Pr[m] - Pr[m - 1]) * 0.8), tuple(Rg.P(14.0, -10.5)), tuple(Rg.P(4.0, -10.0)), tuple(Rg.P(-6.0, -9.2)), tuple(Rg.P(-8.6, -6.0)), tuple(Rg.P(-5.2, -3.9))]), 2), 0.5)[0]
        u = _cum(P8); Z8 = G.h(P8[:, 0], P8[:, 1]) + 0.03; e = np.clip(u / 6.0, 0, 1); Z8 = zr[m] * (1 - e) + np.maximum(Z8, stadt.netz_h(G, P8[:, 0], P8[:, 1]) * (1 - e)) * e
        self.m_weg = R.mesh(g)
        teile = [(P1, Z1), (P2, Z2), (P3, Z3), (P4, Z4), (P5, Z5), (P6, Z6), (P7, Z7), (P8, Z8)]; Pa = []; Za = []; grenzen = []
        for (P, Z) in teile:
            if Pa and np.hypot(*(np.asarray(P[0]) - Pa[-1])) < 1e-6: P, Z = P[1:], Z[1:]
            Pa += [tuple(p) for p in P]; Za += list(Z); grenzen.append(len(Pa))
        Pa = np.array(Pa); Za = np.array(Za); S = _cum(Pa); self.rP, self.rZ, self.rS = Pa, Za, S; self.L = float(S[-1])
        self.s_platz = float(S[grenzen[0] - 1]); self.s_tor = float(S[grenzen[3] - 1]); self.s_tor1 = float(S[grenzen[4] - 1]); self.s_ab = float(S[grenzen[6] - 1])
        self.l_weg = R.lines(np.column_stack([Pa, Za + 1.2])[::2])
        luft = float(np.hypot(_PM[0] - GOL[0], _PM[1] - GOL[1]))
        print("k16 Weg im Modell: Terrassentor – Tor %.0f m, Tor – Pfaehle %.0f m, zusammen %.0f m; ab Platzrand %.0f m; Luftlinie Platzmitte – Fels %.0f m (Sprecher: 350 m)"
              % (self.s_tor, self.L - self.s_tor, self.L, self.L - self.s_platz, luft), flush=True)
        print("k16 Tor: Stufen %d x %.2f m, oben %.2f; Strasse am Tor %.2f, am Abzweig %.2f, Ende %.2f" % (n, dz, ztor, zr[0], zr[m], Z8[-1]), flush=True)

    def auf(self, s, lat=0.0):
        """Ort auf dem Weg bei Bogenlaenge s, lat m nach links versetzt: (x, y, z, Richtung)."""
        s = float(np.clip(s, 0.0, self.L)); S = self.rS; i = int(np.clip(np.searchsorted(S, s, "right") - 1, 0, len(S) - 2)); u = (s - S[i]) / max(S[i + 1] - S[i], 1e-9)
        q = self.rP[i] + (self.rP[i + 1] - self.rP[i]) * u; z = self.rZ[i] + (self.rZ[i + 1] - self.rZ[i]) * u
        j0 = int(np.clip(np.searchsorted(S, s - 0.8, "right") - 1, 0, len(S) - 2)); j1 = int(np.clip(np.searchsorted(S, s + 0.8, "right"), 1, len(S) - 1))
        d = self.rP[j1] - self.rP[j0]; w = math.atan2(d[1], d[0])
        return float(q[0] - math.sin(w) * lat), float(q[1] + math.cos(w) * lat), float(z), w

    # -------------------------------------------------------------------------------------------- wer geht wo
    def _figuren(self):
        Wt = self.W; R = self.R; M = R.mesh
        G_ = lambda fn, steh=None, n=8: KG.Geher(Wt, fn, n=n, schritt=1.4, steh=steh)
        self.g_j0 = G_(lambda ph: K15.jesus(ph), K15.jesus(None), 12)                              # gebunden, wie am Ende von k15
        self.g_jb = G_(jesus_balken, jesus_balken(None)); self.g_j = G_(lambda ph: KG.jesus_figur(walk=ph, nod=0.16, lean=0.06), KG.jesus_figur(nod=0.18, lean=0.05))
        self.m_j_knie = M(KG.jesus_figur(kniend="einbein", nod=0.34, lean=0.22, arms=((0.25, 0.5), (0.25, 0.5))))
        self.g_rom = G_(K15.soldat, K15.soldat(None), 12)
        ohne = lambda ph: K15.soldat(ph, reach=((0.10, 0.28, 0.95), (0.10, -0.28, 0.95)) if ph is None else None, waffen=False)
        self.g_rom0 = G_(lambda ph: K15.soldat(ph, reach=((0.05, 0.30, 0.92), (0.05, -0.30, 0.92)), waffen=False), K15.soldat(None, reach=((0.10, 0.28, 0.95), (0.10, -0.28, 0.95)), waffen=False))
        self.m_s_greif = M(K15.soldat(None, reach=((0.12, 0.28, 0.98), (0.56, -0.12, 1.28)), waffen=False)); self.m_s_zeigt = M(K15.soldat(None, reach=((0.12, 0.28, 0.98), (0.58, -0.20, 1.02)), waffen=False))
        self.g_si = G_(simon, simon(None, arms=((0.05, 0.3), (0.05, 0.3)))); self.g_sib = G_(lambda ph: simon(ph, balken=True), simon(None, balken=True))
        self.m_si_wehrt = M(simon(None, arms=((0.7, 1.5), (0.7, 1.5)), lean=-0.06)); self.m_si_bueck = M(simon(None, reach=((0.50, 0.14, 0.42), (0.50, -0.14, 0.42)), lean=0.75, nod=0.2))
        b = Geo(); innen.limb(b, (-0.93, 0, 0.09), (0.93, 0, 0.09), 0.085, 0.085, HOLZ, 4); self.m_balken = M(b)
        self.m_pil = M(K15.pilatus(None, sitz=0.54, arms=((0.55, 0.9), (0.55, 0.9)), lean=0.02))
        # Zeitplan des Gefangenen (Bogenlaenge ab Terrassentor)
        st = self.s_tor; self.s_h = sh = st - 10.0; s0 = 1.95 * (A0 - T15)
        self.jkeys = [(T15, 0.0), (A0, s0), (T_RAFF0, s0 + 1.95 * (T_RAFF0 - A0)), (T_RAFF1, sh - 7.0), (T_HALT, sh), (T_LOS, sh), (T_RAFF2, sh + 5.6), (T_RAFF3, self.L - 6.0), (T_AN, self.L), (A1 + 30, self.L)]
        # Simon (u = Bogenlaenge relativ zum Tor-Sueden, lat: + = links/westlich): kommt durch das Tor herein, wird gegriffen, geht zum Balken
        self.sikeys = [(1234.2, 7.5, -1.25), (T_GRIFF - 0.2, -5.4, -1.35), (T_GRIFF + 0.9, -5.6, -1.35), (1245.9, -11.3, -1.45), (1246.3, -11.55, -0.78), (T_LOS + 0.6, -11.55, -0.78)]
        # der vordere Soldat (ohne Schild und Lanze): steht vorn – tritt Simon in den Weg – fuehrt ihn zum Balken – wieder nach vorn
        self.s0keys = [(1241.9, -7.2, 0.0), (T_GRIFF - 0.3, -6.3, -0.62), (T_GRIFF + 0.9, -6.3, -0.62), (1245.9, -11.9, -2.35), (1247.4, -11.9, -2.35), (T_LOS, -7.2, 0.0)]
        # Zuschauer am Rand des Platzes vor dem Tor
        r = np.random.default_rng(16); P4, Z4, hw = self.platz; u4 = _cum(P4); self.zus = []; self.m_zus = [M(f()) for f in ZUSCHAUER]
        for i in range(22):
            uu = r.uniform(7.0, u4[-1] - 4.5); sg = 1 if i % 2 else -1; k = int(np.searchsorted(u4, uu)); lat = sg * (float(hw[k]) - r.uniform(0.6, 2.1))
            x, y, z, w = self.auf(self.s_tor - (u4[-1] - uu), lat); self.zus.append((x, y, z, w - sg * math.pi / 2 + r.uniform(-0.35, 0.35), int(r.integers(0, len(ZUSCHAUER)))))
        # die Leute auf dem Platz vor dem Palast: dieselben wie am Ende von k15 (gleiche Zufallsfolge), sie gehen in den ersten Sekunden auseinander
        self._volk15()

    def _volk15(self):
        x1 = self.x1; yT = self.yT; x0, y0, _, y1 = stadt.PALAST; yk = y1 - 50.0; yn0, yn1 = yk - 87.0, yk - 5.0
        hof = (x0 + 27.0, yn0 + 15.0, x1 - 27.0, yn1 - 15.0); C = ((hof[0] + hof[2]) / 2, (hof[1] + hof[3]) / 2 - 13.5); r = np.random.default_rng(15); hx0, hy0, hx1, hy1 = hof
        for (n, rad) in ((13, 5.4), (17, 7.3), (12, 9.1)):                                     # nur um die Zufallsfolge von k15 nachzugehen
            for k in range(n):
                th = 2 * math.pi * (k + 0.5 * (rad > 6)) / n + r.uniform(-0.05, 0.05); d = (th + math.pi) % (2 * math.pi) - math.pi
                if abs(d) < math.radians(62 if rad < 8 else 40): continue
                p = np.array([C[0] + rad * math.cos(th), C[1] + rad * math.sin(th)]); p[1] = min(p[1], hy0 + 22.2)
                aus = r.uniform(7.0, 15.0); q = p + aus * np.array([math.cos(th), math.sin(th)])
                if q[1] > hy0 + 21.3: q = np.array([C[0] + (rad + aus) * 1.7 * math.cos(th), hy0 + 21.3 - r.uniform(0, 2.5)])
                r.uniform(0, 0.9); r.uniform(0, 1.4)
        xk = x1 + 13.0 + 3.6
        for i in range(11): r.uniform(-0.5, 0.5)
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; P = []
        while len(P) < 330:
            p = np.array([r.uniform(xk + 10.5, c_ - 1.5), r.uniform(b_ + 3, d_ - 3)]); p[0] = xk + 10.5 + (p[0] - xk - 10.5) ** 1.35 / (c_ - 1.5 - xk - 10.5) ** 0.35
            if all(np.hypot(*(p - q)) > 0.75 for q in P[-60:]): P.append(p)
        self.volk = np.array([(p[0], p[1], self.zp + 0.03) for p in P]); pal = np.array([(0.76, 0.66, 0.50), (0.60, 0.48, 0.36), (0.84, 0.80, 0.70), (0.46, 0.46, 0.55), (0.66, 0.40, 0.30), (0.52, 0.56, 0.44)])
        self.volk_c = pal[r.integers(0, 6, len(P))] * r.uniform(0.85, 1.1, (len(P), 1)); self.volk_g = r.uniform(1.0, 1.16, len(P)); self.volk_t = np.random.default_rng(161).uniform(0.4, 5.2, len(P))
        self.l_lin = self.R.lines(np.array(KG.weg(np.array([(x1 + 0.6, yT - 20.6, self.zp + 0.09), (x1 + 13.0, yT - 20.6, self.zp + 0.09), (x1 + 13.0, yT + 20.6, self.zp + 0.09), (x1 + 0.6, yT + 20.6, self.zp + 0.09)]), 0.5)[0]))

    def raffer(self, ta): return (T_RAFF0 < ta < T_RAFF1) or (T_RAFF2 < ta < T_RAFF3)
    def sj(self, ta): return glatt_s(self.jkeys, ta, 0.4)

    def _key(self, keys, ta):
        """(u, lat, Richtung der Bewegung oder None, Strecke)."""
        f = lambda t_: (glatt_s([(k[0], k[1]) for k in keys], t_, 0.25), glatt_s([(k[0], k[2]) for k in keys], t_, 0.25))
        u, lat = f(ta); a = np.array(self.auf(self.s_tor + f(ta - 0.12)[0], f(ta - 0.12)[1])[:2]); b = np.array(self.auf(self.s_tor + f(ta + 0.12)[0], f(ta + 0.12)[1])[:2]); v = float(np.linalg.norm(b - a)) / 0.24
        T = np.array([k[0] for k in keys]); Lk = np.concatenate([[0], np.cumsum([math.hypot(k1[1] - k0[1], k1[2] - k0[2]) for k0, k1 in zip(keys, keys[1:])])])
        return u, lat, (math.atan2(b[1] - a[1], b[0] - a[0]) if v > 0.2 else None), float(np.interp(ta, T, Lk))

    def leute(self, ta):
        """Alle Bewegten dieses Bildes: Liste (name, zeichner, x, y, z, ang, strecke, steht, farbe). zeichner = KG.Geher oder Netz."""
        s = self.sj(ta); st = self.s_tor; out = []; nah = ease(ramp(ta, T_RAFF1 - 0.6, T_RAFF1 + 0.4)) * (1.0 - ease(ramp(ta, T_LOS + 0.4, T_LOS + 2.4)))
        hinter = ease(ramp(ta, T_LOS, T_LOS + 2.4)); steht = (T_HALT + 0.4 < ta < T_LOS - 0.1) or ta > T_AN + 0.3; v = (self.sj(ta + 0.1) - self.sj(ta - 0.1)) / 0.2
        x, y, z, w = self.auf(s)
        if ta < T_RAFF0 + 0.2: g = self.g_j0
        elif ta < T_KNIE: g = self.g_jb
        elif ta < T_AUF: g = self.m_j_knie
        else: g = self.g_j
        out.append(("jesus", g, x, y, z, w, s, steht or v < 0.12, (0.86, 0.88, 0.98)))
        # der vordere Soldat
        if 1241.9 <= ta < T_LOS:
            u, lat, wk, sk = self._key(self.s0keys, ta); x0, y0, z0, w0 = self.auf(st + u, lat)
            if T_GRIFF - 0.25 <= ta < T_GRIFF + 0.85: g0 = self.m_s_greif; wk = w0 - math.radians(62)
            elif 1245.9 <= ta < 1247.35: g0 = self.m_s_zeigt; wk = w0 + math.radians(148)
            else: g0 = self.g_rom0
            out.append(("rom0", g0, x0, y0, z0, w0 if wk is None else wk, s + sk, wk is None, ROT))
        else:
            x0, y0, z0, w0 = self.auf(s + 2.8); x0, y0, z0 = self.ziel(ta, 4, (x0, y0, z0)); out.append(("rom0", self.g_rom0 if ta > T_RAFF0 + 0.2 else self.g_rom, x0, y0, z0, w0, s, steht or v < 0.12, ROT))
        for k, (ds, la) in enumerate(((1.4, 0.0), (-1.4 - 0.3 * nah - 1.9 * hinter, 1.05 * nah), (-2.8 - 0.4 * nah - 1.9 * hinter, 1.05 * nah))):
            xx, yy, zz, ww = self.auf(s + ds, la); xx, yy, zz = self.ziel(ta, k, (xx, yy, zz)); out.append(("rom%d" % (k + 1), self.g_rom, xx, yy, zz, ww, s + ds, steht or v < 0.12, ROT))
        # Simon
        if 1234.2 <= ta < T_LOS + 0.5:
            u, lat, wk, sk = self._key(self.sikeys, ta); xs, ys, zs, ws = self.auf(st + u, lat); ws = ws + math.pi if wk is None else wk
            if T_GRIFF - 0.1 <= ta < T_GRIFF + 0.9: gs = self.m_si_wehrt; ws = self.auf(st + u, lat)[3] + math.pi - 0.2
            elif 1246.25 <= ta < T_HEBT: gs = self.m_si_bueck; ws = self.auf(st + u, lat)[3]
            elif ta >= T_HEBT: gs = self.g_sib; ws = self.auf(st + u, lat)[3]; wk = None
            else: gs = self.g_si
            out.append(("simon", gs, xs, ys, zs, ws, sk, wk is None, (0.80, 0.62, 0.30)))
        elif ta >= T_LOS + 0.5:
            la = -0.78 * (1.0 - ease(ramp(ta, T_LOS + 0.5, T_LOS + 2.6))); ds = 1.55 - 0.85 * ease(ramp(ta, T_AN - 1.5, T_AN + 0.5)); xs, ys, zs, ws = self.auf(s - ds, la); ab = ta > T_AN + 0.6
            out.append(("simon", self.g_si if ab else self.g_sib, xs, ys, zs, ws, s - ds, v < 0.12 or s - 1.55 < self.s_h - 1.54, (0.80, 0.62, 0.30)))
        return out

    def ziel(self, ta, k, p):
        """Am Ende treten die vier Soldaten des Zugs auf Plaetze, an denen k17 sie zeigt (k17.sold[k])."""
        e = ease(ramp(ta, T_AN - 3.2, T_AN + 1.2))
        if e <= 0: return p
        q = self.k17.sold[k]; return tuple(float(a_ + (b_ - a_) * e) for a_, b_ in zip(p, q))

    def balken(self, ta):
        """Der Balken, solange ihn niemand traegt: Matrix oder None. Er gleitet von der Schulter und liegt rechts neben dem Knienden."""
        if T_KNIE <= ta < T_HEBT:
            x, y, z, w = self.auf(self.s_h, -0.78); e = ease(ramp(ta, T_KNIE, T_KNIE + 0.45)); return innen.place(x, y, z + 0.02 + 0.55 * (1 - e), w) @ innen.ry(-0.5 * (1 - e))
        if ta > T_AN + 0.6:
            x, y, z, w = self.auf(self.L - 1.2, -1.5); return innen.place(x, y, z + 0.02, w + 1.2)
        return None

    # -------------------------------------------------------------------------------------------- was am Weg steht
    def _kulisse(self):
        R = self.R; G = self.G; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo(); sol = K15.soldat(None)
        for (x, y, a) in ((x1 + 0.9, yT - 3.3, 0.0), (x1 + 0.9, yT + 3.3, 0.0), (x1 + 8.0, yT - 11.6, 0.0), (x1 + 8.0, yT + 11.6, 0.0)): innen.put(g, sol, x, y, zt, a)        # wie k13/k15
        for (x, y, a) in ((x1 + 6.2, yT + 13.0 + 6.6, 0.15), (x1 + 3.4, yT + 13.0 + 6.9, -0.1)): innen.put(g, sol, x, y, zp, a)
        bx, by = x1 + 6.3, yT + 5.6; self.bema = (bx, by); innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        # zwei Torwachen am Gennath-Tor (innen); die Pfosten auf dem Felssporn zeichnet k17 (self.k17.m_pf)
        Rt = self.tor[0]
        for sg in (-1, 1): px_, py_ = Rt.P(sg * 3.6, -7.4); innen.put(g, sol, px_, py_, self.tor[2], math.radians(5 - 90) + sg * 0.25)
        self.m_kul = R.mesh(g)
        # Linien: Messlinie Platz – Fels (Luftlinie), Umriss der heutigen Kirche (schematisch)
        zl = self.zp + 34.0; a = np.array([_PM[0], _PM[1], zl]); b = np.array([GOL[0], GOL[1], zl]); self.l_mess = R.lines(KG.weg(np.array([a, b]), 2.0)[0])
        self.l_lot = [R.lines(np.array([(_PM[0], _PM[1], self.zp + 0.5), a])), R.lines(np.array([(GOL[0], GOL[1], float(G.h(*GOL)) + 5.0), b]))]; self.mess = (a, b)
        H = lambda P: np.column_stack([P, np.maximum(G.h(P[:, 0], P[:, 1]), stadt.netz_h(G, P[:, 0], P[:, 1])) + 1.4])
        self.grab = (GOL[0] - 40.0, GOL[1] + 16.0); t = np.linspace(0, 2 * math.pi, 73); ro = np.stack([self.grab[0] - 3.5 + 17.0 * np.cos(t), self.grab[1] + 17.0 * np.sin(t)], 1)
        Rk = Rahmen((self.grab[0] - 3.5, self.grab[1]), -0.31); q = [Rk.P(15.5, -17.0), Rk.P(74.0, -17.0), Rk.P(74.0, 17.0), Rk.P(15.5, 17.0)]
        re = KG.weg(np.array([tuple(p) for p in q] + [tuple(q[0])]), 2.0)[0]; self.l_kirche = [R.lines(H(ro)), R.lines(H(re))]; self.kirche_m = Rk.P(44.0, 0.0)
        self.beete = (GOL[0] - 24.0, GOL[1] + 6.0)

    # -------------------------------------------------------------------------------------------- Kamera: EINE Fahrt
    def _kamera(self):
        zp = self.zp; G = self.G; st = self.s_tor; U = lambda u, dz=1.3: (lambda q: (q[0], q[1], q[2] + dz))(self.auf(st + u))
        self.K_15_16 = (_PM[0], _PM[1], zp + 10.0, 420.0, 200.0, 42.0, 36.0)
        zg = float(G.h(*GOL)); self.K_16_17 = k = K17.K_16_17(G); gx, gy = stadt.GENNATH; zt_ = self.tor[2]
        self.keys = [(A0, (*self.K_15_16[:4], 560.0, *self.K_15_16[5:])), (1226.8, (-520, -135, 66, 700, 622, 62, 36)), (1229.6, (-512, -140, 66, 640, 636, 60, 36)), (1232.4, (-470, -185, 68, 300, 682, 44, 36)),
                     (1235.4, (*U(-11.0), 44, 730, 29, 36)), (1240.6, (*U(-9.6), 31, 740, 26, 36)), (1247.0, (*U(-9.0), 33, 746, 27, 36)), (1250.8, (*U(-6.0), 42, 738, 31, 36)),
                     (1253.8, (gx - 6, gy + 14, zt_ + 4, 170, 712, 30, 36)), (1257.4, (-486, -40, 60, 300, 690, 33, 36)), (1261.6, (GOL[0] + 30, GOL[1] - 24, zg + 2, 200, 655, 31, 36)),
                     (1267.0, (GOL[0] - 14, GOL[1] + 8, zg + 3, 190, 610, 40, 36)), (A1, (k[0], k[1], k[2], k[3], k[4] + 360.0, k[5], k[6]))]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Bilder
    def figuren(self, ta, hell, heller=1.0, cam=None, lupe=False):
        R = self.R; hell(heller); P = innen.place; L = self.leute(ta); jx = L[0]
        d = 0.0 if cam is None else float(np.linalg.norm(cam.eye - np.array(jx[2:5]))); klotz = (not lupe) and ta > T_RAFF0 and (self.raffer(ta) or d > 150.0 or ta >= T_RAFF3)
        if klotz:
            self.p_k.draw([(q[2], q[3], q[4]) for q in L], 1.12, np.array([K17.ROT_K if q[0].startswith("rom") else q[8] for q in L]), emis=1.0)
        else:
            for (name, g, x, y, z, w, st, steht, col) in L:
                if isinstance(g, KG.Geher): g.draw(x, y, z, w, st, stehend=steht)
                else: R.draw(g, M=P(x, y, z, w))
            Mb = self.balken(ta)
            if Mb is not None: R.draw(self.m_balken, M=Mb)
        if cam is None or float(np.hypot(cam.eye[0] - stadt.GENNATH[0], cam.eye[1] - stadt.GENNATH[1])) < 420:
            for (x, y, z, w, i) in self.zus: R.draw(self.m_zus[i], M=P(x, y, z, w))
        if ta < 1232.0:
            bx, by = self.bema; R.draw(self.m_pil, M=P(bx - 0.05, by, self.zt + 0.04 + 0.26, 0.0))
        R.draw(self.m_kul); hell(1.0); R.draw(self.m_weg)
        k = self.k17; hell(0.92); R.draw(k.m_pf, M=k.M_kr); hell(1.0)                                   # ab hier wie k17.frame bei 1275,6
        if not lupe:
            w = float(ease(ramp(ta, 1251.5, 1256.5))); t17 = ta - K17.A0
            if w > 0:
                s_ = (k.g_s0 + k.g_v * t17) % k.su[-1]; x = np.interp(s_, k.su, k.sp[:, 0]); y = np.interp(s_, k.su, k.sp[:, 1])
                i = np.clip(np.searchsorted(k.su, s_), 1, len(k.su) - 1); dx = k.sp[i, 0] - k.sp[i - 1, 0]; dy = k.sp[i, 1] - k.sp[i - 1, 1]; dn = np.hypot(dx, dy)
                x = x - dy / dn * k.g_lat; y = y + dx / dn * k.g_lat; gr = 1.1 * np.clip(s_ / 8.0, 0, 1) * np.clip((k.su[-1] - s_) / 8.0, 0, 1)
                k.p_g.draw(np.stack([x, y, stadt.weg_h(self.G, x, y)], 1), gr * w, k.g_c); k.p_g.draw(k.spoetter(ta), 1.1 * w, k.sp_c); k.p_f.draw(k.fr, 1.08 * w, k.fr_c)
            self.p_s2.draw(k.sold[[3, 5]], 1.12, K17.ROT_K, emis=1.0)

    def welt(self, cam, ta, t, **kw):
        return self.W.bild(cam, ta - K17.A0, sonne=sonne(ta), volk=False, kaiphas=False, wege=float(ease(ramp(ta, 1251.5, 1256.5))) or False, himmel_=True, **kw)

    def bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.1, cam)
        g = np.clip(1.0 - (ta - A0 - self.volk_t[:140]) / 1.6, 0, 1)                                             # der Platz leert sich (weich)
        if g.max() > 0: self.p_v.draw(self.volk[:140], self.volk_g[:140] * g, self.volk_c[:140], emis=1.0)
        al = 0.5 * (1.0 - ramp(ta, A0 + 0.3, A0 + 2.3))
        if al > 0: R.line(self.l_lin, BERN, 3.0, al, emis=1.3, dash=0.0, depth="vorn", vor=0.02)
        L = self.leute(ta); x, y, z = L[0][2:5]; s = self.sj(ta)
        # der Weg (Annahme) – waechst mit dem Zug; die Messlinie "350 m" (Luftlinie)
        wa = 0.55 * pulse(ta, 1228.6, 1236.0, 0.8, 1.6) + 0.5 * pulse(ta, 1252.6, 1269.0, 0.8, 2.0)
        if wa > 0: R.line(self.l_weg, BERN, 2.2, wa, emis=1.2, to=float(np.clip((s + 3.0) / self.L, 0, 1)), dash=0.0, depth="vorn", vor=0.02)
        ma = pulse(ta, 1226.0, 1230.4, 0.5, 0.8)
        if ma > 0:
            R.line(self.l_mess, (1.0, 1.0, 1.0), 2.6, 0.9 * ma, emis=1.3, to=ease(ramp(ta, 1226.1, 1227.9)), dash=0.0, depth="vorn", vor=0.02)
            R.line(self.l_lot[0], (1.0, 1.0, 1.0), 1.6, 0.6 * ma, emis=1.1, dash=0.0, depth="vorn", vor=0.02); R.line(self.l_lot[1], (1.0, 1.0, 1.0), 1.6, 0.6 * ma * ramp(ta, 1227.7, 1228.1), emis=1.1, dash=0.0, depth="vorn", vor=0.02)
        ka = pulse(ta, 1266.0, A1 - 0.02, 1.0, 0.4)
        if ka > 0:
            for l_ in self.l_kirche: R.line(l_, BERN, 2.4, 0.75 * ka, emis=1.3, to=ease(ramp(ta, 1266.0, 1268.2)), dash=0.0, depth="vorn", vor=0.02)
        # Marken aus der Ferne: Blau im Ring der roten (Groesse wie in k15)
        d = float(np.linalg.norm(cam.eye - np.array([x, y, z]))); gr = float(np.clip(d / 150.0, 0.5, 4.0)) * float(np.clip((d - 55.0) / 45.0, 0, 1)) * (1.0 - ramp(ta, T_AN + 0.4, T_AN + 2.2))
        if gr > 0.01:
            q = (x, y, z + 2.5); rm = ramp(ta, A0 + 0.4, A0 + 1.6) * float(np.clip((d - 90.0) / 60.0, 0, 1))
            Pm = [(p[2], p[3], p[4] + 1.9) for p in L[1:5]] if rm > 0 else []
            R.ctx.depth_func = "1"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=0.8, alpha=0.5)
            if Pm: self.p_m.draw(Pm, 0.36 * gr * rm, (0.85, 0.16, 0.10), emis=0.5, alpha=0.35)
            R.ctx.depth_func = "<"; self.p_b.draw([q], 0.9 * gr, KG.BLAU, emis=1.1)
            if Pm: self.p_m.draw(Pm, 0.36 * gr * rm, (0.85, 0.16, 0.10), emis=0.8)
        e = ramp(ta, 1255.0, 1270.0); self.W.schluss(cam, t + K15.A1 - K15.A0, 0.25 + 0.17 * e)                                  # Nachbearbeitung gleitet auf die Werte von k17
        return R.end(None, bloom=0.6 - 0.1 * e, thr=0.95 + 0.05 * e, vig=0.38 - 0.03 * e)

    def lupe_ziel(self, ta):
        st = self.s_tor; a = np.array(self.auf(self.s_h)[:3]); b = np.array(self.auf(st - 7.3, -0.9)[:3]); c = np.array(self.auf(st - 10.9, -0.6)[:3])
        u1 = ease(ramp(ta, 1241.4, 1243.0)); u2 = ease(ramp(ta, 1244.2, 1246.2)); p = a + (b - a) * u1; return p + (c - p) * u2

    def lupenbild(self, ta, t):
        p = self.lupe_ziel(ta); az = 232.0 + 10.0 * ramp(ta, 1236.0, 1249.0); dist = 6.4 + 0.9 * ease(ramp(ta, 1241.4, 1243.0)) - 0.5 * ease(ramp(ta, 1244.2, 1246.2))
        lc = KG.lupencam((p[0], p[1], p[2]), az, 7.0, dist, 1.0, 30)
        def extra(hell): self.figuren(ta, hell, 1.25, None, True)
        return self.W.lupenbild(lc, t, extra=extra, sonne=sonne(ta), volk=False, kaiphas=False, wege=False, himmel_=True)

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta); a1 = pulse(ta, 1235.9, 1249.4, 0.7, 0.7); L1 = self.lupenbild(ta, t) if a1 > 0 else None
        arr = self.bild_haupt(cam, ta, t); o = Overlay(cam); self.schrift(o, cam, ta, L1, a1)
        self.k17.stunden(o, K17.A0, ramp(ta, A1 - 1.2, A1 - 0.3)); KG.uhr(o, 5, 1.0, zusatz="SHORTLY BEFORE 9 A.M." if ta < A1 - 0.6 else "9 AM")
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k15 endet auf K_15_16, k17 beginnt auf K_16_17

    # -------------------------------------------------------------------------------------------- Schrift
    def karte(self, o, a):
        """Kleine Karte unten links: Kyrene (heute Libyen) – Jerusalem."""
        if a <= 0.004: return
        QS = drei.QS; bw, bh = 640, 330; X0, Y0 = 70, 640; lon0, lat0, br = 28.6, 32.6, 22.5 * drei.W / bw
        if self._karte is None:
            im, px = self.W.karte.bild(lon0, lat0, br); cx, cy = drei.W // 2, drei.H // 2
            self._karte = (im.crop(((cx - bw // 2) * QS, (cy - bh // 2) * QS, (cx + bw // 2) * QS, (cy + bh // 2) * QS)).convert("RGBA"), px)
        im, px0 = self._karte; px = lambda lo, la: (px0(lo, la)[0] - (drei.W // 2 - bw // 2) + X0, px0(lo, la)[1] - (drei.H // 2 - bh // 2) + Y0)
        o.plate((X0 - 6, Y0 - 6, X0 + bw + 6, Y0 + bh + 6), 0.95 * a); k = im.copy(); k.putalpha(int(255 * a)); o.im.alpha_composite(k, (X0 * QS, Y0 * QS)); o.used = True
        ta = self._ta; C = px(21.86, 32.82); J = px(35.23, 31.78)
        P = KG.glatt([C, px(25.5, 33.6), px(30.5, 32.9), px(33.6, 32.2), J]); KG.strich(o, P, ease(ramp(ta, 1249.9, 1251.2)), AMBER, 2.6, a, luecke=6)
        o.dot(C, 6, AMBER, a * ramp(ta, 1249.6, 1250.0)); o.text((C[0] + 2, C[1] - 44), "CYRENE", "Inter-Bold.otf", 26, AMBER, a * ramp(ta, 1249.6, 1250.0), "m", 3.0)
        o.text((X0 + 190, Y0 + 222), "NORTH AFRICA", "Inter-Bold.otf", 22, TEXT, a * ramp(ta, 1250.6, 1251.0), "m", 5.0)
        o.text((X0 + 190, Y0 + 252), "today: Libya", "Inter-Medium.otf", 17, TEXT_DIM, a * ramp(ta, 1250.6, 1251.0), "m", 1.0)
        o.dot(J, 5, TEXT, a); o.text((J[0] - 12, J[1] + 12), "JERUSALEM", "Inter-Bold.otf", 18, TEXT, a, "r", 2.0)
        o.text((X0 + 14, Y0 + 10), "TODAY'S COASTLINES  ·  ROUTE SCHEMATIC", "Inter-Medium.otf", 13, TEXT_DIM, a * 0.9, "l", 1.2)

    def schrift(self, o, cam, ta, L1, a1):
        G = self.G; S = KG.schild; zp = self.zp; self._ta = ta; gx, gy = stadt.GENNATH; zg = float(G.h(*GOL)); L = self.leute(ta); j = L[0]
        # die Messlinie
        a = pulse(ta, 1226.3, 1230.4, 0.4, 0.6); m = (self.mess[0] + self.mess[1]) / 2
        S(o, tuple(m), "350 M", a * ramp(ta, 1227.0, 1227.5), dx=0, dy=-74, size=40, fill=TEXT, sub="palace square to Golgotha  ·  straight line", dot=False)
        S(o, (_PM[0], _PM[1], zp + 3), "THE SQUARE", pulse(ta, 1229.5, 1232.2, 0.3, 0.5), dx=-90, dy=-120, size=26, fill=AMBER, sub="in front of the palace")
        S(o, (gx, gy, self.tor[2] + 6.0), "THE NEAREST GATE", pulse(ta, 1232.9, 1236.6, 0.4, 0.5), dx=-300, dy=-70, size=28, fill=AMBER, sub="Gennath Gate  ·  location and route assumed")
        # am Tor
        if L1 is not None:
            p = self.lupe_ziel(ta); tit, unt = ("THE CROSSBEAM", "he is to carry it himself") if ta < 1241.6 else ("A MAN FROM THE FIELDS", "Mark 15:21") if ta < 1246.0 else ("FORCED TO CARRY IT", "behind him  ·  Luke 23:26")
            KG.lupe(o, L1, (1470, 420), 235, cam.px((p[0], p[1], p[2] + 1.3)), 1.0, KG.BLAU_T if ta < 1241.6 else AMBER, tit, unt, seite="u", ein=a1)
        KG.tafel(o, "THE CROSSBEAM", "patibulum  ·  the upright post waits at the site", pulse(ta, 1236.2, 1241.2, 0.4, 0.5), breite=640)
        si = [q for q in L if q[0] == "simon"]
        if si: q = si[0]; S(o, (q[2], q[3], q[4] + 1.95), "SIMON OF CYRENE", pulse(ta, 1247.9, 1252.6, 0.3, 0.6), dx=-190, dy=-130, size=28, fill=AMBER, sub="a pilgrim  ·  Mark 15:21", dot=False)
        self.karte(o, pulse(ta, 1249.3, 1252.9, 0.4, 0.5))
        # vor dem Tor
        pg = (GOL[0], GOL[1], zg + 5.2)
        S(o, pg, "GOLGOTHA", pulse(ta, 1253.2, 1259.2, 0.4, 0.5), dx=190, dy=110, size=32, fill=RED, sub="“place of the skull”  ·  outside the wall")
        S(o, (GOL[0] - 34, GOL[1] - 38, float(G.h(GOL[0] - 34, GOL[1] - 38)) + 2), "AN OLD QUARRY", pulse(ta, 1256.3, 1259.4, 0.3, 0.5), dx=-170, dy=110, size=27, fill=AMBER, sub="not a mountain")
        pr = self.rP[int(np.searchsorted(self.rS, self.s_ab - 30.0))]; S(o, (pr[0], pr[1], float(G.h(pr[0], pr[1])) + 1.5), "THE ROAD", pulse(ta, 1257.5, 1260.4, 0.3, 0.5), dx=150, dy=90, size=26, sub="north from the gate")
        KG.tafel(o, "WHERE EVERYONE HAS TO WALK PAST", "Rome crucifies beside the busiest roads  ·  Ps.-Quintilian, Declamations 274", pulse(ta, 1260.2, 1265.6, 0.4, 0.5), farbe=RED, breite=880)
        S(o, (GOL[0], GOL[1], self.k17.zt + 3.1), "THE UPRIGHT POSTS", pulse(ta, 1261.6, 1265.4, 0.3, 0.5), dx=140, dy=-120, size=26, fill=RED, sub="kept standing  ·  position assumed")
        # was unter der Kirche gefunden wurde
        km = self.kirche_m; S(o, (km[0], km[1], float(G.h(*km)) + 1.5), "CHURCH OF THE HOLY SEPULCHRE", pulse(ta, 1266.3, 1270.6, 0.4, 0.5), dx=40, dy=-190, size=27, fill=AMBER, sub="stands here today  ·  outline schematic", dot=False)
        qb = (GOL[0] + 4, GOL[1] - 34, float(G.h(GOL[0] + 4, GOL[1] - 34)) + 1.5)
        S(o, qb, "QUARRY", pulse(ta, 1270.8, A1 - 0.02, 0.3, 0.3), dx=-240, dy=150, size=27, fill=TEXT)
        S(o, (self.grab[0], self.grab[1], float(G.h(*self.grab)) + 3.0), "ROCK-CUT TOMBS", pulse(ta, 1272.0, A1 - 0.02, 0.3, 0.3), dx=-180, dy=-110, size=27, fill=TEXT)
        S(o, (self.beete[0], self.beete[1], float(G.h(*self.beete)) + 1.2), "TRACES OF A GARDEN", pulse(ta, 1273.7, A1 - 0.02, 0.3, 0.3), dx=90, dy=150, size=27, fill=TEXT, sub="John 19:41")
        KG.quelle(o, "MARK 15:20–22  ·  LUKE 23:26", pulse(ta, 1236.2, 1252.6, 0.5, 0.4)); KG.quelle(o, "EXCAVATIONS UNDER THE CHURCH OF THE HOLY SEPULCHRE (CORBO; BROSHI; GIBSON & TAYLOR)", pulse(ta, 1267.5, A1 - 0.02, 0.5, 0.3))


if __name__ == "__main__": run(Szene())
