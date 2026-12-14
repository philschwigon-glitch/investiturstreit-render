"""k13 – Freitag frueh: vom Haus des Hohepriesters zum Praetorium (16:11,0–17:28,4). Die Nacht ist fuer Kaiphas noch nicht gewonnen: nur der
Praefekt darf hinrichten (Joh 18,31; Josephus, Bell. 2.117). Die Anklage, die Rom versteht: "Messias" = Koenig = Aufruehrer. Sechs Uhr, die Sonne
geht ueber dem Oelberg auf; der Zug fuehrt den Gefangenen durch die Oberstadt nach Norden zum Palast des Herodes am Westrand der Stadt (nicht zur
Antonia, wo der Kreuzweg heute beginnt). Am Tor bleiben die Priester draussen (Joh 18,28: Reinheit vor dem Fest), nur der Gefangene wird
hineingefuehrt, Pilatus kommt heraus (Joh 18,29) und geht zwischen beiden hin und her.
ANFANG: exakt das Schlussbild von k12 (K_12_13 = (-420, -480, 70, 900, 250, 40, 36), dessen eigene Zeichenfolge und Nacht, Uhr "COCKCROW",
        blaue Marke am Tor des Kaiphas); die Marke verlischt 971,1–973,3, ab 971,0 blendet das Bild weich (bis 975,0) ins Morgengrauen, das von da an stetig heller wird.
        Die Szene baut dafuer auf k12_petrus.Szene (und damit k11) auf. Einzige Abweichung vom Bild von k12: die freigeraeumte Gasse (7 Haeuser).
ENDE:   K_13_14 (siehe _kamera; Blick von Ost-Suedost auf Terrasse und Platz, frueher Morgen): Pilatus oben an der Bruestung, die Priester unten
        auf dem Platz, der Gefangene IM Palast (blaue Marke hinter dem Tor) – so sagt es der Text ("inside the palace: the accused").
ANNAHMEN (im Bild als "assumed" gekennzeichnet, wo es darauf ankommt):
  - Weg des Zugs nicht ueberliefert. Im Modell stehen die Haeuser der Oberstadt Wand an Wand; die Szene raeumt eine Gasse vom Vorplatz des
    Kaiphas zur Strasse an der Palastmauer frei (7 Haeuser, siehe _freiraeumen) – keine Figur geht durch ein Haus. Der Sprecher nennt 500 m,
    im Modell sind es rund 340 m (Lage des Hauses angenommen); im Bild steht die Zahl des Sprechers mit "route assumed".
  - Lage des Hauses des Kaiphas (stadt.KAIPHAS) und Form von Platz, Terrasse, Treppen, Tor des Palasts (stadt.palast) angenommen;
    Praetorium = Palast des Herodes ist die heute ueberwiegende Ansicht (Fundamente: Zitadelle/Kishle/Armenischer Garten), nicht gesichert.
  - Zahl und Tracht der Priester und Wachen, der Richterstuhl (bema, Joh 19,13) auf der Terrasse, die Uebergabe an roemische Soldaten am Fuss
    der Treppe: frei gestaltet. Dass Pilatus mehrmals hinein- und herausgeht, steht in Joh 18,29.33.38; 19,4.9.13.
python3 code/k13_pilatus_weg.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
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
import k12_petrus as K12
import k11_verhoer as K11
from k15_urteil import torfluegel       # 7. Runde: das Tor hat Fluegel (dieselben wie k14/k15)

A0, A1 = 971.0, 1048.4       # Zeiten aus der TONSPUR (quellen/wortzeiten-900-1777s.json): "the last blue dot …" 971,1 – "… between the two." 1048,0
BERN = (1.0, 0.72, 0.27); GRUEN = (70, 190, 120)
SONNE_AZ = 97.0
NACHT_K12 = K12.NACHT_ENDE   # Nachtanteil, mit dem k12 endet
def nacht_a(ta): return 0.30 * (1.0 - ease(ramp(ta, 993.0, 1003.0)))     # Rest der Mondnacht (blaues Licht), der im Morgengrauen vergeht
NACHT_A1 = float(os.environ.get("K13_NA", "0.30")); UB0, UB1 = 989.0, 996.0; FUELL = float(os.environ.get("K13_FUELL", "6"))
FT = [989.0, 993.0, 995.0, 996.5, 1000.0, 1002.0, 1004.0, 1010.0, 1020.0, 1034.0, 1048.4]; FV = [float(x) for x in os.environ.get("K13_FV", "8.2 8.2 8.5 7.6 3.8 3.05 2.95 2.95 1.0 1.0 1.0").split()]; GT = [971.0, 975.0, 977.0, 979.0, 984.0, 989.0, 996.0]; GV = [float(x) for x in os.environ.get("K13_GV", "1.25 1.22 1.2 1.21 1.26 1.22 1.2").split()]
def hell_a(ta): return float(np.interp(ta, GT, GV))      # Rezeptur A: Aufhellung des Mondlichts (gemessen: sonst sinkt die mittlere Bildhelligkeit unter die des k12-Schlussbilds)
def fuell(ta): return float(np.interp(ta, FT, FV))         # vor Sonnenaufgang: mehr Himmelslicht (die Schatten der tiefen Sonne sind lang – sonst wuerde es nach der Mondnacht dunkler)
def sonne_el(ta): return float(np.interp(ta, [971.0, 990.0, 995.5, 1000.0, 1004.0, 1012.0, 1020.0, 1048.4], [-2.9, -2.6, -2.3, 1.2, 4.0, 8.5, 15.0, 15.0]))   # 7. Runde: ab 1020 (Kamera am Palast) steht die Sonne still – die Schattenkarte springt sonst alle 0,56 s um 0,1 Grad (Schattenkanten an Treppe und Saeulen zucken)
T_LOS = 999.2                # "they lead him out of the high priest's house"
T_FUSS, T_TOR = 1026.0, 1040.0       # der Gefangene am Fuss der Treppe / im Tor
# 8. Runde (Rueckmeldung 17:16): Er ging im Gang zwischen Mauer und Saeulen (x1 + 1,55) – und damit mitten DURCH den offenen Suedfluegel des Tors
# (das Blatt steht offen von x1 + 0,17 bis x1 + 2,31 quer im Gang, seine Spitze reicht bis an die Saeule bei yT - 2). Jetzt fuehrt der Weg von der
# Treppe schraeg hinaus auf die offene Terrasse (x1 + 4,7, vor der Saeulenreihe), an ihr entlang und zwischen den beiden mittleren Saeulen gerade
# durch die offene Mitte des Tors. Er kommt 2,8 s spaeter im Tor an (1040,0), damit er HINTER Pilatus kreuzt, der auf derselben Mittellinie herauskommt.
PX_KEYS = [(1030.0, -613.4), (1033.6, -613.4), (1038.4, -604.35), (1042.4, -604.35), (1045.0, -609.4), (1045.3, -609.4), (1048.0, -604.35), (1060.0, -604.35)]   # Pilatus: x auf der Terrasse


def glatt_s(keys, ta, b=0.7):
    T = [k[0] for k in keys]; V = [k[1] for k in keys]; return float(np.mean(np.interp(np.linspace(ta - b, ta + b, 9), T, V)))

def _laenge(P): P = np.asarray(P, float); return float(np.sum(np.linalg.norm(np.diff(P[:, :2], axis=0), axis=1)))


def soldat(walk=None):
    """Wie KG.soldat_figur (rote Tunika, Kettenhemd, Helm, Schild, Lanze), aber auch im Gehen (walk = Phase 0..1)."""
    rot = (0.72, 0.12, 0.09); sx, sy = 0.24, -0.27
    g = innen.figur(h=1.74, coat=rot, legs=(0.62, 0.47, 0.36), collar=False, hair=(0.2, 0.16, 0.12), style="kurz", shoes=(0.36, 0.25, 0.17), walk=walk,
                    reach=((0.17, 0.30, 1.06), (sx - 0.045, sy, 1.12)))
    rk = Geo(); rk.revolve([(0.20, 1.02), (0.235, 0.70), (0.25, 0.56), (0.22, 0.54)], 18, tuple(c * 0.85 for c in rot)); innen.add(g, rk, innen.sc(0.74, 1, 1))
    pz = Geo(); pz.revolve([(0.215, 1.00), (0.232, 1.10), (0.238, 1.38), (0.20, 1.47)], 18, (0.50, 0.50, 0.53)); innen.add(g, pz, innen.sc(0.70, 1.02, 1))
    hd = np.asarray(g.head); hr = g.hr
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.60, 0.56), 0.0, 18, 10), innen.tr(hd[0] - hr * 0.08, hd[1], hd[2] + hr * 0.40) @ innen.sc(hr * 1.10, hr * 1.08, hr * 0.95))
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.58, 0.16, 0.10), 0.0, 24, 12), innen.tr(0.275, 0.30, 1.00) @ innen.sc(0.05, 0.34, 0.58))
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.70, 0.62, 0.36), 0.0, 10, 6), innen.tr(0.33, 0.30, 1.00) @ innen.sc(0.05, 0.08, 0.08))
    innen.limb(g, (sx, sy, 0.0), (sx, sy, 2.30), 0.017, 0.017, (0.34, 0.26, 0.18), 8); innen.limb(g, (sx, sy, 2.30), (sx, sy, 2.62), 0.035, 0.004, (0.78, 0.78, 0.80), 8)
    return g

def pilatus(walk=None, **kw):
    """Pilatus (Ritterstand) wie in k02: weisse Tunika mit zwei schmalen Purpurstreifen (angustus clavus), roter Mantel ueber der linken Schulter;
    bartlos, kurzes Haar."""
    weiss = (0.94, 0.93, 0.88); purpur = (0.45, 0.10, 0.38); mantel = (0.56, 0.13, 0.10); orig = innen.figur
    def fig(**k2):
        g = orig(**k2); s_ = k2.get("h", 1.75) / 1.75
        for k in (-1, 1):
            P = [(g.T @ np.array([x_ * s_, k * y_ * s_, z_ * s_, 1.0]))[:3] for (x_, y_, z_) in ((0.118, 0.060, 0.55), (0.142, 0.068, 0.40), (0.148, 0.074, 0.22), (0.150, 0.078, 0.10))]
            for a_, b_ in zip(P, P[1:]): innen.limb(g, a_, b_, 0.014, 0.014, purpur, 6)
        return g
    innen.figur = fig
    try:
        if walk is None: kw.setdefault("arms", ((0.05, 0.3), (0.05, 0.3)))
        f = KG.gewandfigur(1.76, weiss, bart=None, haar=(0.26, 0.21, 0.16), saum=purpur, ueberwurf=mantel, walk=walk, sandalen=(0.34, 0.22, 0.14), **kw)
    finally: innen.figur = orig
    return f

def gefangener(walk=None):
    """Jesus, die Haende vorn gebunden (wie in k11)."""
    j = KG.jesus_figur(walk=walk, reach=((0.235, 0.050, 0.90), (0.235, -0.050, 0.90)), nod=0.08); seil = (0.72, 0.60, 0.38)
    for dx in (-0.028, 0.0, 0.028): innen.limb(j, (0.232 + dx, -0.10, 0.905), (0.232 + dx, 0.10, 0.905), 0.046, 0.046, seil, 12)
    innen.limb(j, (0.25, 0.0, 0.95), (0.25, 0.0, 0.855), 0.022, 0.022, seil, 8); return j

def wache(walk=None, **kw):
    return KG.gewandfigur(1.78, (0.36, 0.34, 0.40), kopf=(0.30, 0.28, 0.32), bart=(0.2, 0.16, 0.12), guertel=(0.22, 0.18, 0.16), walk=walk, sandalen=(0.30, 0.2, 0.13), **kw)

PRIESTER = [dict(kleid=(0.90, 0.88, 0.80), kopf=(0.93, 0.91, 0.85), kopfart="turban", bart=(0.62, 0.60, 0.58), ueberwurf=(0.30, 0.34, 0.48)),
            dict(kleid=(0.82, 0.78, 0.66), kopf=(0.40, 0.30, 0.42), bart=(0.24, 0.20, 0.16), ueberwurf=(0.56, 0.30, 0.24)),
            dict(kleid=(0.93, 0.92, 0.86), kopf=(0.86, 0.84, 0.78), kopfart="tuch", bart=(0.72, 0.70, 0.66), mantel=(0.36, 0.30, 0.22))]
def priester(i, walk=None, **kw):
    a = dict(PRIESTER[i]); kl = a.pop("kleid"); a.update(kw); return KG.gewandfigur(1.68 + 0.03 * i, kl, walk=walk, sandalen=(0.30, 0.2, 0.13), **a)


class Szene:
    name = "k13"; DUR = A1 - A0; out = "k13_pilatus_weg.mp4"; _rez = "B"

    def __init__(self):
        zurueck = self._freiraeumen()
        try: self.K12 = K12.Szene()                                                 # dieselbe Welt wie k11/k12 (Haus des Kaiphas, Hof, Lampen): der Anfang ist das Schlussbild von k12
        finally: zurueck()
        self.K = self.K12.K; self.W = Wt = self.K12.W
        self.R = R = Wt.R; self.S = Wt.S; self.G = G = Wt.G
        self.Rk = Rahmen(stadt.KAIPHAS, stadt.KAIPHAS_DREH); self.zk = float(G.h(*stadt.KAIPHAS)) + 0.3
        self.zp = zp = float(G.zplatz); self.zt = zp + 3.2; self.x1 = stadt.PALAST[2]; self.yT = stadt.PALAST_TERRASSE[1]
        self._route(); self._ensemble(); self._kulisse(); self._kamera()
        self.p_m = KG.Punkte(Wt, 24); self.p_b = KG.Punkte(Wt, 2)

    # -------------------------------------------------------------------------------------------- Boden
    def boden(self, x, y):
        """Hoehe, auf der eine Figur steht: Gelaende, Platz, Treppe (Suedseite), Terrasse."""
        a_, b_, c_, d_ = stadt.PALAST_PLATZ; x1 = self.x1; yT = self.yT; zp, zt = self.zp, self.zt
        if x < x1 - 0.3: return zt + 0.04
        if x <= x1 + 9.0 and abs(y - yT) <= 13.0: return zt + 0.04
        if x <= x1 + 4.5:
            for sg in (-1, 1):
                d = sg * (y - yT) - 13.0
                if 0.0 < d <= 5.6: return zt - 0.4 * (int(d / 0.8) + 1)
        if a_ - 2 <= x <= c_ and b_ <= y <= d_: return zp + 0.03
        z = float(self.G.h(x, y)) + 0.24
        dd = max(x - c_, b_ - y, y - d_)
        if dd < 3.0 and x > a_ - 2: return zp + 0.03 + (z - zp - 0.03) * (dd / 3.0)
        kx, ky = (x - stadt.KAIPHAS[0]) * self.Rk.c + (y - stadt.KAIPHAS[1]) * self.Rk.s, -(x - stadt.KAIPHAS[0]) * self.Rk.s + (y - stadt.KAIPHAS[1]) * self.Rk.c
        if kx < 29.0 and abs(ky) < 20: return self.zk
        if kx < 33.8 and abs(ky) < 20: return max(z, self.zk - (kx - 29.0) / 4.8 * 1.6)
        return z

    # -------------------------------------------------------------------------------------------- der Weg (ANNAHME): eine Gasse zur Strasse an der Palastmauer
    def gasse(self):
        """Linienzug der Gasse vom Vorplatz am Tor des Kaiphas nach Nordwesten zur Strasse entlang der Palastmauer und auf ihr nach Norden bis vor den
        Platz. Im Stadtmodell stehen die Haeuser der Oberstadt hier Wand an Wand: die Szene raeumt die Gasse frei (siehe _freiraeumen)."""
        Rk = Rahmen(stadt.KAIPHAS, stadt.KAIPHAS_DREH); x1 = stadt.PALAST[2]; b_ = stadt.PALAST_PLATZ[1]; xs = x1 + 8.2
        return np.array([tuple(Rk.P(31.0, 0.0)), tuple(Rk.P(34.0, 14.0)), (-556.0, -588.0), (-580.0, -570.0), (xs + 3.0, -553.0), (xs, -535.0), (xs, -440.0), (xs + 2.0, b_ - 22.0), (x1 + 14.0, b_ - 4.0)])

    def _freiraeumen(self):
        """Haengt sich in stadt.hausblock/hausdetails: Haeuser, die in der Gasse stuenden (Regel wie bei stadt.GASSEN: Abstand <= groesste halbe
        Seite + 2,7 m), werden deckungsgleich auf ihr naechstes Nachbarhaus gesetzt (gleiche Masse und Farbe – nichts flimmert, die Zufallsfolge
        des Modells bleibt unveraendert). Gibt eine Funktion zurueck, die alles wieder zuruecksetzt."""
        hb, hd, hs = stadt.hausblock, stadt.hausdetails, stadt.haeuser; L = self.gasse(); merk = {}
        def tausch(x, y, hx, hy, *rest):
            A = [np.array(a_, float) for a_ in (x, y, hx, hy) + rest]
            if "i" not in merk:
                weg = stadt.dist_linie(A[0], A[1], L) <= np.maximum(A[2], A[3]) + 2.7; i = np.where(weg)[0]; k = np.where(~weg)[0]
                merk["i"] = i; merk["j"] = np.array([k[int(np.argmin(np.hypot(A[0][k] - A[0][q], A[1][k] - A[1][q])))] for q in i], int); print("k13 Gasse: %d Haeuser versetzt" % len(i), flush=True)
            for a_ in A:
                if len(merk["i"]): a_[merk["i"]] = a_[merk["j"]]
            return A
        def hausblock(g, G, x, y, hx, hy, dreh, h, ton, r, **kw):
            if kw.get("tuer") != 1.0: return hb(g, G, x, y, hx, hy, dreh, h, ton, r, **kw)                 # der Leerlauf fuer die Zufallsfolge bleibt
            x, y, hx, hy, dreh, h, ton = tausch(x, y, hx, hy, dreh, h, ton); return hb(g, G, x, y, hx, hy, dreh, h, ton, r, **kw)
        def hausdetails(g, G, x, y, hx, hy, dreh, h, zf, ton, ober, r):
            x, y, hx, hy, dreh, h, ton, ob = tausch(x, y, hx, hy, dreh, h, ton, ober); return hd(g, G, x, y, hx, hy, dreh, h, zf, ton, ob > 0.5, r)
        def haeuser(g, G):
            hs(g, G); self._ghaus = g
            if len(merk.get("i", ())):
                for k_ in ("x", "y", "z", "dreh"): stadt.HAUS[k_] = np.array(stadt.HAUS[k_]); stadt.HAUS[k_][merk["i"]] = stadt.HAUS[k_][merk["j"]]          # auch die Lampen an den Tueren
        stadt.hausblock, stadt.hausdetails, stadt.haeuser = hausblock, hausdetails, haeuser
        def zurueck(): stadt.hausblock, stadt.hausdetails, stadt.haeuser = hb, hd, hs
        return zurueck

    def _route(self):
        G = self.G; Rk = self.Rk; a_, b_, c_, d_ = stadt.PALAST_PLATZ; L = self.gasse()
        g = Geo(); stadt.band(g, G, L, 4.6, (0.72, 0.67, 0.56), 0.2); self.m_gasse = self.R.mesh(g)
        hof = [tuple(Rk.P(9.0, 0.0)), tuple(Rk.P(16.0, 0.0)), tuple(stadt.KAIPHAS_TOR[:2]), tuple(Rk.P(27.5, 0.0))]
        self.pE = (self.x1 + 15.0, b_ + 3.0); self.pB = (self.x1 + 16.0, b_ + 9.0)             # Eintritt auf den Platz (von Sueden); hier trennen sich die Wege
        Ls, _ = KG.weg(L, 5.0)
        for _ in range(3): Ls[1:-1] = (Ls[:-2] + 2 * Ls[1:-1] + Ls[2:]) / 4.0                 # wie stadt.band rundet
        R_ = np.concatenate([np.array(hof), Ls, np.array([self.pE, self.pB])]); self.route, _ = KG.weg(R_, 1.0); self.LB = _laenge(self.route)
        self.L_tor = _laenge(np.array(hof[:3])); print("k13 Weg: Tor des Kaiphas bis Treppenfuss rund %.0f m (Sprecher: 500 m)" % (self.LB - self.L_tor + 16.0), flush=True)
        z3 = np.array([self.boden(x, y) for x, y in self.route]); self.route3 = np.concatenate([self.route, z3[:, None]], 1); self.l_weg = self.R.lines(self.route3 + np.array([0, 0, 1.2]))
        # Probe: liegt auf dem Weg noch etwas vom Haeusernetz (Daecher, Mauerkronen)? Nur Meldung.
        D = self._ghaus.data(); T = D[:, :3].reshape(-1, 3, 3).astype(float); N = D[::3, 3:6]; c = T.mean(1); k = (N[:, 2] > 0.5) & (c[:, 0] > -700) & (c[:, 0] < -440) & (c[:, 1] > -670) & (c[:, 1] < -250)
        c = c[k]; c = c[c[:, 2] > G.h(c[:, 0], c[:, 1]) + 1.2]; P = self.route[int(self.L_tor) + 6:]
        dmin = np.array([np.hypot(c[:, 0] - q[0], c[:, 1] - q[1]).min() for q in P[::2]]); eng = P[::2][dmin < 1.2]
        print("k13 Weg: kleinster Abstand zu einem Dach/einer Mauer %.1f m; Stellen unter 1,2 m: %d %s" % (dmin.min(), len(eng), np.round(eng[:6], 0).tolist()), flush=True)

    # -------------------------------------------------------------------------------------------- wer geht wohin
    def _ensemble(self):
        Wt = self.W; R = self.R; x1 = self.x1; yT = self.yT
        self.XL = x1 + 13.0                                                         # die Linie, die die Priester nicht ueberschreiten (vor Terrasse und Treppen)
        yS = yT - 13.0 - 5.6                                                        # Fuss der Suedtreppe
        self.yL0, self.yL1 = yS - 2.0, yT + 13.0 + 5.6 + 2.0
        xw = x1 + 1.55                                                              # Gang auf der Terrasse zwischen Mauer und Saeulen
        tail = [(x1 + 12.0, yS - 3.6), (x1 + 7.5, yS - 3.7), (x1 + 2.3, yS - 3.4), (x1 + 2.0, yS), (x1 + 2.0, yT - 13.0), (x1 + 4.7, yT - 11.3), (x1 + 4.7, yT - 1.5), (x1 + 3.3, yT), (x1 + 0.4, yT), (x1 - 2.6, yT)]   # 8. Runde: vor der Saeulenreihe, durch die Tormitte (nicht durch den Fluegel)
        tail = np.concatenate([KG.glatt(np.array([self.pB] + tail[:3]), 2), np.array(tail[3:5]), KG.glatt(np.array(tail[4:]), 2)[1:]])
        self.jp = np.concatenate([self.route[:-1], KG.weg(tail, 0.5)[0]]); jl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.jp, axis=0), axis=1))])
        def s_bei(p): k = np.where(jl > self.LB - 1)[0]; return float(jl[k[int(np.argmin(np.hypot(self.jp[k, 0] - p[0], self.jp[k, 1] - p[1])))]])
        self.sF = s_bei((x1 + 2.0, yS)); self.sO = s_bei((x1 + 2.0, yT - 13.0)); self.sG = s_bei((x1 + 0.2, yT)); self.sEnd = float(jl[-1]); self.sLin = self.sF - 3.3
        # Geher
        G_ = lambda fn, steh=None: KG.Geher(Wt, fn, n=12, schritt=1.4, steh=steh)
        self.g_jesus = G_(gefangener, gefangener(None)); self.g_wache = G_(wache, wache(None, arms=((0.05, 0.3), (0.05, 0.3))))
        self.g_kai = G_(lambda ph: KG.kaiphas_figur(nod=0.0, walk=ph), KG.kaiphas_figur(nod=-0.10)); self.g_rom = G_(soldat, soldat(None)); self.g_pil = G_(pilatus, pilatus(None))
        self.g_pr = [G_(lambda ph, i=i: priester(i, ph), priester(i, None, arms=((0.05, 0.3), (0.05, 0.3)), nod=-0.04 * i)) for i in range(3)]
        self.m_pil_zeig = R.mesh(pilatus(None, arms=((0.05, 0.3), (0.95, 0.35)), nod=0.10))
        # die Priester: Platz in der Gruppe vor der Linie (Blick zur Terrasse), Abstand hinter der Spitze, Art
        r = np.random.default_rng(13); xk = self.XL + 3.6; self.kspot = (xk, yT - 0.5)
        spots = [(xk, yT - 0.5, 5.0, "k"), (xk + 1.5, yT + 2.3, 6.2, 0), (xk + 1.3, yT - 3.2, 6.6, 1), (xk + 3.4, yT + 0.6, 8.0, 2), (xk + 3.1, yT + 4.6, 9.0, 1), (xk + 3.3, yT - 5.4, 9.4, 0),
                 (xk + 5.4, yT - 2.2, 10.8, 2), (xk + 5.6, yT + 2.8, 11.6, 0), (xk + 7.4, yT - 5.0, 13.4, 1), (xk + 8.0, yT + 5.6, 15.0, "w"), (xk + 8.4, yT - 8.6, 15.4, "w")]
        self.priester = []
        for (x, y, off, art) in spots:
            P = np.concatenate([self.route, KG.weg(np.array([self.pB, (x, y)]), 0.5)[0][1:]]); g = self.g_kai if art == "k" else self.g_wache if art == "w" else self.g_pr[art]
            self.priester.append((g, P, _laenge(P), off - 5.0, r.uniform(-0.55, 0.55), art))
        LK = self.priester[0][2]; JO = 12.5                                         # die Priester gehen voran, der Gefangene JO m hinter der Spitze
        self.skeys = [(T_LOS - 30.0, 0.0), (T_LOS, 0.0), (1016.0, LK - 13.9), (1022.3, LK), (1040.0, LK + 39.0), (1070.0, LK + 39.0)]
        self.jkeys = [(T_LOS - 30.0, -JO), (T_LOS, -JO), (1016.0, LK - 13.9 - JO), (1022.3, LK - JO), (T_FUSS, self.sF), (T_FUSS + 1.2, self.sF), (T_TOR, self.sG), (T_TOR + 1.4, self.sEnd), (1070.0, self.sEnd)]
        print("k13: LB %.1f LK %.1f sF %.1f sG %.1f; Gefangener bei 1022,3: %.1f m vor dem Treppenfuss" % (self.LB, LK, self.sF, self.sG, self.sF - (LK - JO)), flush=True)

    def s_von(self, ta): return glatt_s(self.skeys, ta, 0.5)
    def sj_von(self, ta): return max(0.0, glatt_s(self.jkeys, ta, 0.4))

    def _auf(self, P, s, lat=0.0, lat_aus=None):
        q, w = KG.auf_weg(P, s)
        if lat_aus is not None: lat = lat * (1.0 - ramp(s, lat_aus - 6.0, lat_aus))
        x, y = q[0] - math.sin(w) * lat, q[1] + math.cos(w) * lat; return x, y, self.boden(x, y), w

    def leute(self, ta):
        """Alle Bewegten dieses Bildes: Liste (name, Geher, x, y, z, ang, strecke, steht, farbe_marke)."""
        sp = self.s_von(ta); s = self.sj_von(ta); out = []; dunkel = (0.50, 0.46, 0.56)
        if ta < T_TOR + 1.2:                                                         # der Gefangene (bis er im Tor verschwindet)
            x, y, z, w = self._auf(self.jp, s); out.append(("jesus", self.g_jesus, x, y, z, w, s, s <= 0.01, KG.BLAU))
        for k, sg in enumerate((1.0, -1.0)):                                         # zwei Tempelwachen neben ihm; sie bleiben vor der Linie
            sw = min(s + 0.2, self.sLin - 1.6 * k); x, y, z, w = self._auf(self.jp, sw, 0.8 * sg, None if s < self.sLin - 8 else None)
            out.append((f"wache{k}", self.g_wache, x, y, z, w, sw, s + 0.2 >= self.sLin - 1.6 * k or s <= 0.01, dunkel))
        for k in range(2):                                                           # zwei Soldaten uebernehmen ihn am Fuss der Treppe: einer vor, einer hinter ihm
            if ta >= T_TOR + 1.6 + 0.6 * k: continue
            if k == 0: sr = max(self.sF + 0.9, s + 1.25); lat = -1.25 * (1.0 - ramp(sr, self.sF + 0.9, self.sF + 2.6))
            else: sr = max(self.sF - 0.5, s - 1.25); lat = 1.35 * (1.0 - ramp(sr, self.sF - 0.5, self.sF + 1.2))
            steht = (sr <= self.sF + 0.9 + 1e-3) if k == 0 else (sr <= self.sF - 0.5 + 1e-3); x, y, z, w = self._auf(self.jp, min(sr, self.sEnd), lat)
            if steht: w = w + math.pi * (1.0 - ramp(s, self.sF - 9.0, self.sF - 2.0)) * (1 if k == 0 else -1)      # sie schauen ihm entgegen
            out.append((f"rom{k}", self.g_rom, x, y, z, w, sr, steht, (0.85, 0.16, 0.10)))
        for i, (g, P, L, off, lat, art) in enumerate(self.priester):
            si = float(np.clip(sp - off, 0.0, L)); x, y, z, w = self._auf(P, si, lat, L); steht = si >= L - 0.02 or si <= 0.01
            if si > L - 2.5: w = w + ((math.pi - w + math.pi) % (2 * math.pi) - math.pi) * ease(ramp(si, L - 2.5, L - 0.05))          # am Ende: Blick zur Terrasse (Westen)
            out.append((f"pr{i}", g, x, y, z, w, si, steht, dunkel if art != "k" else (0.95, 0.90, 0.78)))
        return out

    def pil(self, ta):
        """Pilatus: (x, y, z, ang, strecke, steht, sichtbar, zeigt)."""
        x = glatt_s(PX_KEYS, ta, 0.30); v = glatt_s(PX_KEYS, ta + 0.1, 0.30) - glatt_s(PX_KEYS, ta - 0.1, 0.30)
        wd = ease(ramp(ta, 1042.0, 1042.7)) * (1.0 - ease(ramp(ta, 1044.9, 1045.6))); st = float(np.sum(np.abs(np.diff([glatt_s(PX_KEYS, t_, 0.30) for t_ in np.arange(1030.0, ta + 0.05, 0.1)])))) if ta > 1030.2 else 0.0
        return x, self.yT, self.zt + 0.04, math.pi * wd, st, abs(v) < 0.02, x > self.x1 - 1.2, 1039.2 < ta < 1042.0

    def tor_auf(self, ta):
        """Das Tor zur Terrasse, 0 zu .. 1 offen (7. Runde): zu, bis Pilatus herauskommt (Ebene des Tors rund 1034,3); die Fluegel schwingen 1032,0–1033,5 auf und
        bleiben offen – der Gefangene wird 1040,0 (8. Runde) durch die offene Mitte hineingefuehrt; k14 beginnt mit offenem Tor und schliesst es 1050,4–1052,4."""
        return ramp(ta, 1032.0, 1033.5)
    def tor_zeichnen(self, u):
        """wie k15.Szene.tor_zeichnen: zwei Fluegel vor der dunklen Torflaeche des Modells, sie schwingen nach aussen bis 86 Grad."""
        x = self.x1 + 0.17; z = self.zt + 0.06; a = math.pi / 2 * (1.0 - 0.955 * ease(float(np.clip(u, 0, 1))))
        self.R.draw(self.m_tor, M=innen.place(x, self.yT - 2.16, z, a)); self.R.draw(self.m_tor, M=innen.place(x, self.yT + 2.16, z, -a))

    # -------------------------------------------------------------------------------------------- was am Palast steht
    def _kulisse(self):
        R = self.R; x1 = self.x1; yT = self.yT; zt = self.zt + 0.04; zp = self.zp + 0.03; g = Geo()
        for (x, y, a) in ((x1 + 0.9, yT - 3.3, 0.0), (x1 + 0.9, yT + 3.3, 0.0), (x1 + 8.0, yT - 11.6, 0.0), (x1 + 8.0, yT + 11.6, 0.0)): innen.put(g, soldat(None), x, y, zt, a)           # Wachen am Tor und an den Ecken der Terrasse
        for (x, y, a) in ((x1 + 6.2, yT + 13.0 + 6.6, 0.15), (x1 + 3.4, yT + 13.0 + 6.9, -0.1)): innen.put(g, soldat(None), x, y, zp, a)                                           # an der Nordtreppe
        # Richterstuhl (bema; ANNAHME): flaches Podest mit Klappstuhl (sella curulis) auf der Terrasse, noerdlich der Mitte
        bx, by = x1 + 6.3, yT + 5.6; innen.rbox(g, (bx - 1.3, by - 1.3, zt), (bx + 1.3, by + 1.3, zt + 0.26), (0.80, 0.77, 0.70), 0.02); br = (0.62, 0.46, 0.22)
        for sg in (-1, 1):
            innen.limb(g, (bx - 0.26, by + sg * 0.27, zt + 0.26), (bx + 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8); innen.limb(g, (bx + 0.26, by + sg * 0.27, zt + 0.26), (bx - 0.26, by + sg * 0.27, zt + 0.74), 0.028, 0.028, br, 8)
        innen.rbox(g, (bx - 0.28, by - 0.30, zt + 0.72), (bx + 0.28, by + 0.30, zt + 0.80), (0.50, 0.12, 0.34), 0.02)
        self.m_kul = R.mesh(g); self.bema = (bx, by, zt + 1.4)
        self.m_tor = R.mesh(torfluegel(2.14, 4.62))
        P = [(x1 + 0.6, self.yL0, zp + 0.06), (self.XL, self.yL0, zp + 0.06), (self.XL, self.yL1, zp + 0.06), (x1 + 0.6, self.yL1, zp + 0.06)]
        self.l_lin = R.lines(np.array(KG.weg(np.array(P), 0.5)[0]))
        self.l_hin = R.lines(np.array([(x1 + 0.3, yT, zt + 0.07), (x1 + 8.2, yT, zt + 0.07)]))
        self.tor = (x1 - 0.1, yT, zt + 1.3)

    # -------------------------------------------------------------------------------------------- Kamera: EINE Fahrt, einmal um die Oberstadt
    def _kamera(self):
        zp = self.zp; H = stadt.PALAST_HOF; x1 = self.x1; yT = self.yT
        self.K_12_13 = (-420.0, -480.0, 70.0, 900.0, 250.0, 40.0, 36.0)
        self.K_13_14 = (H[0] - 6.0, H[1], zp + 2.6, 52.0, 291.0, 24.0, 36.0)
        k = self.K_13_14
        self.keys = [(A0, (-420, -480, 70, 900, 610, 40, 36)), (976.5, (-480, -470, 70, 820, 588, 38, 36)), (981.8, (-610, -420, 75, 640, 562, 34, 36)), (988.0, (-610, -440, 75, 660, 524, 27, 36)),
                     (994.0, (-590, -460, 80, 700, 482, 17, 36)), (998.6, (-570, -480, 84, 700, 458, 12.5, 36)), (1002.6, (-575, -520, 74, 600, 440, 30, 36)), (1007.0, (-590, -450, 72, 700, 420, 38, 36)),
                     (1011.2, (-440, -140, 62, 1040, 398, 45, 36)), (1013.6, (-450, -150, 62, 1030, 392, 45, 36)), (1016.6, (-610, -340, 72, 520, 362, 40, 36)),   # Runde 6: ruhiger (kein Hinein-und-wieder-Hinaus)
                     (1019.6, (-600, yT - 10, zp + 10, 250, 336, 35, 36)), (1022.2, (-596, yT - 3, zp + 2, 120, 316, 29, 36)), (1025.0, (x1 + 14, yT - 6, zp + 1.6, 62, 300, 23, 36)),
                     (1027.4, (x1 + 12, yT - 9, zp + 1.6, 42, 296, 21, 36)), (1031.8, (x1 + 7, yT - 13, zp + 2.6, 36, 300, 22, 36)),
                     (1036.2, (x1 + 7, yT - 2, zp + 3.6, 31, 297, 20, 36)), (1040.2, (x1 + 11, yT - 1, zp + 2.6, 40, 293, 22, 36)), (1044.4, (x1 + 8, yT, zp + 3.2, 37, 295, 22, 36)), (A1, k)]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    def frist(self, o, ta):
        """Runde 6: die Frist aus k09 (Do 18 Uhr -> Fr 18 Uhr) kurz wieder zeigen, bei "six in the morning": die Haelfte ist um, 12 Stunden bleiben."""
        a = pulse(ta, 997.2, 1000.7, 0.4, 0.4)
        if a <= 0: return
        A, T, D = drei.AMBER, drei.TEXT, drei.TEXT_DIM; x0, x1, y = 560, 1360, 950; o.plate((x0 - 60, y - 62, x1 + 60, y + 62), 0.86 * a)
        rest = 12 * 3600 - max(0.0, ta - 997.1); hh = int(rest // 3600); mm = int(rest % 3600 // 60); ss = int(rest % 60)
        o.text((960, y - 52), f"{hh:02d}:{mm:02d}:{ss:02d}", "Inter-Bold.otf", 40, A, a, "m", 3.0, shadow=False)
        xn = x0 + (x1 - x0) * (1 - rest / 86400.0); u = ease(ramp(ta, 997.2, 998.4))
        o.line([(x0, y + 8), (x1, y + 8)], D, 3.0, 0.6 * a); o.line([(x0, y + 8), (x0 + (xn - x0) * u, y + 8)], A, 5.0, a)
        for i in range(25): xx = x0 + (x1 - x0) * i / 24; o.line([(xx, y + 2), (xx, y + (16 if i % 6 == 0 else 12))], D, 1.5, 0.7 * a)
        o.dot((x0 + (xn - x0) * u, y + 8), 7, A, a)
        o.text((x0, y + 26), "THU 6 PM", "Inter-Bold.otf", 18, D, a, "m", 1.5, shadow=False)
        o.text((xn, y + 26), "FRI 6 AM", "Inter-Bold.otf", 18, A, a * ramp(u, 0.8, 1.0), "m", 1.5, shadow=False)
        o.text((x1, y + 26), "FRI 6 PM  ·  SABBATH BEGINS", "Inter-Bold.otf", 18, T, a, "m", 1.5, shadow=False); o.dot((x1, y + 8), 7, T, a)

    # -------------------------------------------------------------------------------------------- Bilder
    def figuren(self, ta, hell, heller=1.0, cam=None):
        R = self.R; hell(heller)
        for (name, g, x, y, z, w, st, steht, col) in self.leute(ta):
            if cam is not None and float(np.hypot(cam.eye[0] - x, cam.eye[1] - y)) > 520: continue
            g.draw(x, y, z, w, st, stehend=steht)
        x, y, z, w, st, steht, da, zeigt = self.pil(ta)
        if da:
            if zeigt: R.draw(self.m_pil_zeig, M=innen.place(x, y, z, w))
            else: self.g_pil.draw(x, y, z, w, st, stehend=steht)
        R.draw(self.m_kul); self.tor_zeichnen(self.tor_auf(ta)); hell(1.0); R.draw(self.m_gasse)
        K = self.K; R.draw(K.m_haus); R.draw(K.m_deckel)                             # das Haus des Kaiphas (k11 zeichnet es selbst, im Modell ist es dort ausgespart)
        if cam is not None and float(np.linalg.norm(cam.eye - np.array(K.feuer))) < 420: K.hof_zeichnen(ta, hell)

    def mit_fuell(self, ta, fn):
        """Ruft fn() auf; solange setzt KG.licht_misch das Himmels- und Bodenlicht um fuell(ta) herauf (Morgengrauen)."""
        f = fuell(ta); orig = KG.licht_misch
        if f <= 1.001: return fn()
        def lm(R, nacht, sonne=None):
            orig(R, nacht, sonne)
            for k_ in ("skyCol", "gndCol"): R.env[k_] = tuple(v * f for v in R.env[k_])
        KG.licht_misch = lm
        try: return fn()
        finally: KG.licht_misch = orig

    def welt(self, cam, ta, t, **kw):
        if self._rez == "A":                                                         # Morgengrauen: die Mondnacht von k12 wird stetig heller (gleiche Rezeptur, sinkender Nachtanteil)
            K = self.K; Wt = self.W; n = NACHT_K12 + (NACHT_A1 - NACHT_K12) * ramp(ta, 971.0, 996.0); d0 = Wt._sch["dir"]; d1 = np.array(K.mdir, float)
            if float(d0 @ d1) / (np.linalg.norm(d0) * np.linalg.norm(d1)) < 0.99966: K.mondlicht(K11.HELL * hell_a(ta), n); Wt.schatten(False)      # Schattenkarte des Mondes (nach einem Bild der Rezeptur B)
            return K.mit_mond(K11.HELL * hell_a(ta), lambda: Wt.bild(cam, t, nacht=n, volk=False, kaiphas=False, wege=False, himmel_=True, **kw))
        S = self.W.S; sd = S.__dict__.pop("draw", None)                              # B: die Stadt wie am Tag (k11 daempft die Bauten fuer die Nacht)
        try: return self.mit_fuell(ta, lambda: self.W.bild(cam, t, sonne=(SONNE_AZ, sonne_el(ta)), nacht=nacht_a(ta), volk=False, kaiphas=False, wege=False, himmel_=True, **kw))
        finally:
            if sd is not None: S.draw = sd

    def bild_haupt(self, cam, ta, t, rez="B"):
        self._rez = rez
        try: return self._bild_haupt(cam, ta, t)
        finally: self._rez = "B"

    def _bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.12, cam)
        s = self.s_von(ta); L = self.leute(ta); J = L[0] if L and L[0][0] == "jesus" else None
        # der Weg und die Marken (aus der Ferne): blaue Marke im Ring der dunklen
        wa = 0.40 * pulse(ta, T_LOS - 0.4, 1019.0, 0.8, 2.0)
        if wa > 0: R.line(self.l_weg, BERN, 2.0, wa, emis=1.2, to=float(np.clip(s / self.LB, 0, 1)), dash=0.0, depth="vorn", vor=0.02)
        ref = np.array(J[2:5]) if J else np.array(self.tor); d = float(np.linalg.norm(cam.eye - ref)); fern = float(np.clip((d - 70.0) / 90.0, 0, 1)); gr = float(np.clip(d / 190.0, 0.55, 7.5)) * fern
        am = ramp(ta, T_LOS - 1.0, T_LOS + 0.3)
        if gr > 0.01 and am > 0:
            P = [(x, y, z + 1.9) for (n_, g, x, y, z, w, st, steht, col) in L if n_ != "jesus" and not n_.startswith("rom")]; C = [col for (n_, g, x, y, z, w, st, steht, col) in L if n_ != "jesus" and not n_.startswith("rom")]
            R.ctx.depth_func = "1"; self.p_m.draw(P, 0.34 * gr * am, np.array(C), emis=0.4, alpha=0.30)
            if J: self.p_b.draw([(J[2], J[3], J[4] + 2.4)], 1.0 * gr * am, KG.BLAU, emis=0.8, alpha=0.5)
            R.ctx.depth_func = "<"; self.p_m.draw(P, 0.34 * gr * am, np.array(C), emis=0.55)
            if J: self.p_b.draw([(J[2], J[3], J[4] + 2.4)], 1.0 * gr * am, KG.BLAU, emis=1.1)
        al = pulse(ta, 1021.8, A1 + 5, 0.8, 0.5)                                                                   # die Linie vor Terrasse und Treppen
        if al > 0: R.line(self.l_lin, BERN, 3.0, 0.85 * al, emis=1.3, to=ease(ramp(ta, 1021.8, 1023.4)), dash=0.0, depth="vorn", vor=0.02)
        ah = pulse(ta, 1044.6, A1 + 5, 0.5, 0.5)
        if ah > 0: R.line(self.l_hin, BERN, 2.5, 0.7 * ah, emis=1.2, dash=0.0, depth="vorn", vor=0.02)
        ai = ramp(ta, T_TOR + 0.6, T_TOR + 1.8)                                                                    # der Gefangene ist drinnen: blaue Marke hinter dem Tor
        if ai > 0:
            q = (self.x1 - 5.0, self.yT, self.zt + 1.6); R.ctx.depth_func = "1"; self.p_b.draw([q], 0.5 * ai, KG.BLAU, emis=0.55, alpha=0.6); R.ctx.depth_func = "<"
        self.W.schluss(cam, t, 0.25)
        return R.end(None, bloom=0.6, thr=0.95, vig=0.38)

    def bild_k12(self, cam, ta, f):
        """Das Schlussbild von k12 (dessen eigene Zeichenfolge, Zeit laeuft weiter); die blaue Marke am Tor mit Staerke f (1 = wie k12, 0 = erloschen)."""
        pb = self.K12.p_b; orig = pb.draw
        def draw(P, groesse, farbe, emis=1.0, alpha=1.0):
            if f > 0.004: orig(P, groesse * (0.45 + 0.55 * f), farbe, emis=emis * f, alpha=alpha * f)
        pb.draw = draw
        try: return self.K12.bild_haupt(cam, ta, ta - K12.A0)
        finally: del pb.draw

    def lupe_priester(self, ta, t):
        p = (self.kspot[0] + 1.2, self.kspot[1], self.zp); lc = KG.lupencam(p, 143.0 - 8.0 * ramp(ta, 1023.4, 1030.4), 5.0, 7.4, 1.3, 30)
        def extra(hell): self.figuren(ta, hell, 1.7); self.R.line(self.l_lin, BERN, 3.0, 0.85, emis=1.3, dash=0.0)
        return self.W.lupenbild(lc, t, extra=extra, sonne=(SONNE_AZ, sonne_el(ta)), nacht=nacht_a(ta), volk=False, kaiphas=False, wege=False, himmel_=True)

    def lupe_pilatus(self, ta, t):
        x, y, z, w, st, steht, da, zeigt = self.pil(ta); p = (self.x1 + 7.2, y, z); lc = KG.lupencam(p, 286.0 + 8.0 * ramp(ta, 1037.0, 1042.3), 5.0, 6.6, 1.25, 28)
        def extra(hell): self.figuren(ta, hell, 1.25)
        return self.W.lupenbild(lc, t, extra=extra, sonne=(SONNE_AZ, sonne_el(ta)), nacht=nacht_a(ta), volk=False, kaiphas=False, wege=False, himmel_=True)

    def frame(self, t):
        R = self.R; ta = A0 + t; cam = self.kamera(ta); t = ta - K12.A0             # die Zeit der Welt (Rauch, Flackern) laeuft aus k12 weiter
        a1 = pulse(ta, 1023.6, 1030.2, 0.6, 0.6); a2 = pulse(ta, 1037.3, 1042.3, 0.6, 0.6); L1 = L2 = None
        if a1 > 0: L1 = self.lupe_priester(ta, t)
        if a2 > 0: L2 = self.lupe_pilatus(ta, t)
        u = ease(ramp(ta, 971.0, 975.0))                                            # waehrend die Marke verlischt, beginnt schon die Daemmerung (weiche Ueberblendung; k12s Nachtbild wuerde mit der abrueckenden Kamera sonst dunkler)
        arr = None; ub = ease(ramp(ta, UB0, UB1))                                   # Rezeptur A (helle Daemmerung) -> B (Sonnenstand, Sonnenaufgang)
        if u > 0:
            if ub < 1: arr = self.bild_haupt(cam, ta, t, "A").astype(np.float32)
            if ub > 0: b_ = self.bild_haupt(cam, ta, t, "B").astype(np.float32); arr = b_ if arr is None else arr * (1 - ub) + b_ * ub
        if u < 1:
            a12 = self.bild_k12(cam, ta, 1.0 - ease(ramp(ta, 971.1, 973.3))).astype(np.float32); arr = a12 if arr is None else a12 * (1 - u) + arr * u
        arr = np.clip(arr, 0, 255).astype(np.uint8)
        o = Overlay(cam); self.schrift(o, cam, ta, L1, a1, L2, a2)
        KG.uhr(o, 5, 1.0, zusatz="COCKCROW" if ta < 975.0 else ("DAWN" if ta < 997.1 else "6 A.M."))
        self.frist(o, ta)
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k12 endet auf K_12_13, k14 beginnt auf K_13_14

    # -------------------------------------------------------------------------------------------- Schrift
    def schrift(self, o, cam, ta, L1, a1, L2, a2):
        G = self.G; x1 = self.x1; yT = self.yT; zp = self.zp; zt = self.zt; K = stadt.KAIPHAS
        pq = self.K12.petrus_ort(ta, 2.5)
        KG.schild(o, pq, "THE LAST OF THE ELEVEN", pulse(ta, 971.15, 973.6, 0.3, 0.6), dx=110, dy=-90, size=26, fill=KG.BLAU_T, dot=False)
        KG.schild(o, (K[0], K[1], self.zk + 12), "HOUSE OF THE HIGH PRIEST", pulse(ta, 974.0, 977.6, 0.4, 0.5) + pulse(ta, T_LOS - 0.2, 1001.5, 0.4, 0.4), dx=-120, dy=-130, size=28, fill=AMBER, sub="location assumed" if ta < 990.0 else None)
        pm = ((stadt.PALAST[0] + x1) / 2, (stadt.PALAST[1] + stadt.PALAST[3]) / 2, zp + 26)
        KG.schild(o, pm, "PONTIUS PILATE", pulse(ta, 980.4, 986.6, 0.4, 0.5), dx=-60, dy=-150, size=30, fill=RED, sub="Roman prefect")
        KG.tafel(o, "DEATH SENTENCE: ONLY THE PREFECT", "John 18:31  ·  Josephus, Jewish War 2.117", pulse(ta, 977.4, 986.4, 0.4, 0.5))
        # die Anklage, die Rom versteht
        ap = pulse(ta, 982.4, 996.8, 0.5, 0.6)
        if ap > 0:
            x0, y0, w, h = 70, 640, 760, 250; o.plate((x0, y0, x0 + w, y0 + h), 0.88 * ap)
            o.text((x0 + 28, y0 + 20), "THE CHARGE", "Inter-Medium.otf", 20, TEXT_DIM, ap, "l", 2.0, shadow=False); o.text((x0 + 430, y0 + 20), "FOR ROME", "Inter-Medium.otf", 20, TEXT_DIM, ap, "l", 2.0, shadow=False)
            o.line([(x0 + 24, y0 + 56), (x0 + w - 24, y0 + 56)], TEXT_DIM, 1.5, 0.6 * ap)
            b1 = ap * ramp(ta, 983.0, 983.6); b2 = ap * ramp(ta, 984.4, 985.0); dim = 1.0 - 0.45 * ramp(ta, 987.0, 988.0)
            o.text((x0 + 28, y0 + 78), "BLASPHEMY", "Inter-Bold.otf", 32, TEXT, b1 * dim, "l", 1.5, shadow=False); o.text((x0 + 430, y0 + 78), "NO CASE", "Inter-Bold.otf", 32, TEXT_DIM, b2 * dim, "l", 1.5, shadow=False)
            c1 = ap * ramp(ta, 987.2, 987.8); c2 = ap * ramp(ta, 988.2, 988.8); c3 = ap * ramp(ta, 993.4, 994.0)
            o.text((x0 + 28, y0 + 158), "MESSIAH", "Inter-Bold.otf", 32, AMBER, c1, "l", 1.5, shadow=False); o.text((x0 + 222, y0 + 158), "=  KING", "Inter-Bold.otf", 32, AMBER, c2, "l", 1.5, shadow=False)
            o.text((x0 + 430, y0 + 158), "REBELLION", "Inter-Bold.otf", 32, RED, c3, "l", 1.5, shadow=False)
            h_ = ap * ramp(ta, 995.5, 996.0)
            if h_ > 0: o.line([(x0 + 672, y0 + 176), (x0 + 686, y0 + 192), (x0 + 714, y0 + 158)], RED, 5.0, h_)
        # der Weg
        a = pulse(ta, 1001.2, 1009.2, 0.5, 0.6)
        if a > 0: KG.tafel(o, "ABOUT 500 M", "route assumed", a, breite=560)
        KG.schild(o, (-470, -500, 78), "UPPER CITY", pulse(ta, 1001.9, 1005.4, 0.35, 0.5), dx=-220, dy=110, size=26)
        KG.schild(o, pm, "HEROD'S PALACE", pulse(ta, 1005.8, 1009.4, 0.4, 0.4), dx=-40, dy=-150, size=28, fill=RED, sub="the prefect's residence in Jerusalem")
        an = stadt.kante(stadt.NW, stadt.NO)[0].P(54.0, 22.0)
        KG.schild(o, (an[0], an[1], stadt.HOF + 34), "WAY OF THE CROSS TODAY", pulse(ta, 1010.2, 1014.0, 0.4, 0.5), dx=-300, dy=70, size=26, fill=TEXT_DIM, sub="starts here  ·  later tradition")
        KG.schild(o, pm, "THE PRAETORIUM", pulse(ta, 1010.4, 1014.0, 0.4, 0.4), dx=-60, dy=-130, size=28, fill=AMBER, sub="most likely here")
        KG.schild(o, pm, "FOUNDATIONS EXCAVATED", pulse(ta, 1014.4, 1019.0, 0.4, 0.5), dx=-80, dy=-150, size=28, fill=AMBER, sub="Citadel  ·  Kishle  ·  Armenian Garden")
        # am Tor
        KG.schild(o, (self.XL, self.yL0 + 4.0, zp + 0.1), "WOULD NOT ENTER", pulse(ta, 1024.4, 1030.6, 0.4, 0.5), dx=40, dy=140, size=28, fill=AMBER, sub="ritual purity before the festival")
        if L1 is not None: KG.lupe(o, L1, (1490, 415), 215, cam.px((self.kspot[0], self.kspot[1], zp + 1.6)), 1.0, AMBER, None, None, seite="u", ein=a1)
        Lt = self.leute(ta)
        if Lt and Lt[0][0] == "jesus":
            j = Lt[0]; KG.schild(o, (j[2], j[3], j[4] + 1.95), "THE PRISONER", pulse(ta, 1030.8, 1034.6, 0.3, 0.4), dx=-150, dy=-100, size=26, fill=KG.BLAU_T, dot=False)
        if L2 is not None:
            px = self.pil(ta); KG.lupe(o, L2, (400, 400), 225, cam.px((px[0], px[1], px[2] + 1.6)) if px[6] else cam.px(self.tor), 1.0, RED, "PONTIUS PILATE", None, seite="u", ein=a2)
        KG.schild(o, (self.kspot[0] + 3.0, self.kspot[1], zp + 2.0), "OUTSIDE: THE ACCUSERS", pulse(ta, 1038.9, A1 + 5, 0.4, 0.5) * (1.0 - 0.0), dx=120, dy=130, size=28, fill=AMBER, dot=False)
        KG.schild(o, (x1 - 0.2, yT, zt + 3.6), "INSIDE: THE ACCUSED", pulse(ta, 1042.2, A1 + 5, 0.4, 0.5), dx=-170, dy=-150, size=28, fill=KG.BLAU_T, dot=False)
        KG.quelle(o, "JOHN 18:28–29", pulse(ta, 1022.4, A1 + 5, 0.5, 0.3))


if __name__ == "__main__": run(Szene())
