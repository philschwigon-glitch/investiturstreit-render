"""k19 – Freitag, 15 Uhr bis zur Nacht vor dem Sonntag: die Grablegung (23:21,7–24:24,75). Sechs Stunden hat es gedauert; drei bleiben bis
Sonnenuntergang, danach darf niemand mehr begraben werden. Joseph von Arimathaea, selbst Mitglied des Hohen Rats, geht zurueck zum Palast und
bittet Pilatus um den Leichnam (Mk 15,42-45: Pilatus laesst den Hauptmann bestaetigen, dass er tot ist). Wenige Schritte vom Kreuz, im Garten am
Rand des Steinbruchs, ein neues Felsengrab (Joh 19,41). Sie legen ihn hinein, der Stein rollt vor den Eingang; zwei der Frauen sehen, wo (Mk 15,47).
Sechs Uhr, Sonnenuntergang – der Sabbat, die Stadt steht still. Kaiphas hat es geschafft: kein Aufstand, keine Legionen (Joh 11,50).
ANFANG: exakt K_18_19 = (GOLGATHA, Gelaende + 3; 150 m, az 200, el 32, fov 36), Nachmittag, Sonne tief im Westen (sonne(A0)), keine Blende.
ENDE:   exakt K_19_20 = (Grab = GOLGATHA + (-40, +16), Gelaende + 2; 70 m, az 250, el 24, fov 36), Nacht kurz vor der Daemmerung (Sonne (100, -9) wie k20, Mond tief im Westen),
        der Stein steht vor dem Eingang, keine Blende. Das Grab (dunkle Oeffnung, Rollstein) baut class Grab – k20 kann sie von hier nehmen.
WUERDE: die Abnahme wird nicht gezeigt (die Kamera ist waehrenddessen am Palast); der Leichnam ist eine in Leinen gehuellte Gestalt auf einer
        Bahre; die Kreuze stehen nur klein im Bild.
ANNAHMEN:
  - Golgatha/Grab an der Stelle der Grabeskirche (Modell stadt.golgatha); Praetorium = Palast des Herodes; Weg dorthin durch das Gennath-Tor.
    Die "350 m" nennt der Sprecher; der gezeichnete Weg im Modell ist laenger (Linie: "route assumed").
  - Kreuze, Soldaten, Centurio, Frauen, Vorbeigehende: Orte aus k17/k18 importiert (Anschluss); seit der 5. Runde in Hauptbild UND Lupe als
    Figuren (keine Kloetze, W.bild(wege=False)); sie gehen ab, waehrend die Kamera woanders ist (1440 / 1449,6). Joseph tritt aus der Gruppe am
    Strassenrand. Zahl und Stand der Helfer (Markus nennt nur Joseph; Joh 19,39 dazu Nikodemus).
  - Das Grab: Eingang 1,1 x 1,6 m (im Stadtmodell 1,25 m hoch; hier ein eigenes Portal davor), Rollstein 1,6 m. Die Felsstufe neben dem Eingang ist seit der 5. Runde weg (das Stadtmodell
    hat die gehauene Front, keine liegende Scheibe mehr). Bahre und zwei Traeger frei gestaltet; alle kommen auf dem Trampelpfad vom Fels
    (stadt.gol_plan) und bleiben zwischen Felswand und Sitzmauer.
  - Die zwei Frauen sitzen auf der niedrigen Gartenmauer des Stadtmodells (x' = 4,3; Hoehe 0,47) gegenueber dem Eingang (Mt 27,61).
  - 5. Runde: 15 statt 20 Schluesselbilder; Lupe "THE STONE" und vier Tafeln gestrichen; die Lupenkamera bei Joseph dreht nicht mehr.
  - Saal des Pilatus und Zimmer des Kaiphas (aus k07) frei eingerichtet; Kaiphas am Sabbatabend zu Hause: angenommen.
  - Der Sabbat laeuft als EIN ruhiger Tageslauf im Zeitraffer (Nacht – Tag – Nacht) ueber der stillen Stadt.
python3 code/k19_grab.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Overlay, Geo, run, ramp, pulse, ease, AMBER, RED, TEXT, TEXT_DIM
import stadt
import innen
import k_gemein as KG
import k15_urteil as K15            # pilatus(), soldat()
import k07_abend as K7              # _raum(): Zimmer des Kaiphas
import k17_golgatha as K17          # die ganze Aufstellung auf Golgatha (Kreuze, Soldaten, Frauen, Vorbeigehende) wie k17/k18
import k18_vorhang as K18           # SONNE (3 PM), _centurio()
import k20_sonntag as K20           # Anschluss am Ende: sonne(A0), rollstein(); Lage des Steins wie K20.Szene.stein_ort()

A0, A1 = K18.A1, K20.A0     # 1401,7 – 1464,75     # TONSPUR (quellen/wortzeiten-900-1777s.json): "It took six hours" 1401,9 – "…stayed shut this year too"; = Ende k18 / Anfang k20
BERN = (1.0, 0.72, 0.27); HELL = (1.0, 0.88, 0.62); FELS = np.array([0.72, 0.67, 0.57]); LEINEN = (0.93, 0.91, 0.84)
GX, GY = stadt.GOLGATHA; TX, TY = GX - 40.0, GY + 16.0; FA, TW = 0.35, 0.30          # Fels und Grab wie stadt.golgatha()
NACHT_HELL = 2.1                                                                      # die Sabbatnacht im Bild aufgehellt; am Schluss wieder 1.0 (wie k20)
SONNE_A, SONNE_E = K18.SONNE, K20.START_SONNE                                         # Ende = Anfang k20: Vordaemmerung, Umgebung x START_HELL x START_TON
T_DAEMM = 1460.4                                                                      # ab hier geht die Sabbatnacht stetig in die Vordaemmerung von k20 ueber

# Freitag: (Zeit, az, el) von 3 PM bis nach dem Untergang (1447,0); dann der Sabbat als Tagesbruchteil u (KG.sonnenstand); am Schluss weich auf SONNE_E
S_KEYS = [(A0, *SONNE_A), (1431.0, 254.0, 27.0), (1440.0, 261.0, 15.5), (1443.5, 264.5, 9.5), (1445.5, 267.0, 4.6), (1447.0, 269.0, 0.6), (1448.6, 273.0, -4.0), (1450.6, 279.4, -9.4)]
U_KEYS = [(1450.6, 0.776), (1452.6, 0.90), (1455.4, 1.25), (1459.4, 1.75), (1461.2, 1.86)]
def sonne(ta):
    """Sonnenstand (az, el). Anfang = k18.SONNE (246, 39) = 3 PM; Untergang im Westen bei 1447,0; Sabbat = ein Tageslauf; Ende = K20.START_SONNE (100, -3):
    Vordaemmerung, das Licht kommt flach von Osten."""
    def roh(x):
        if x <= 1450.6: return np.array([np.interp(x, [k[0] for k in S_KEYS], [k[i] for k in S_KEYS]) for i in (1, 2)])
        if x <= 1461.2: return np.array(KG.sonnenstand(float(np.interp(x, [k[0] for k in U_KEYS], [k[1] for k in U_KEYS]))))
        a = np.array(KG.sonnenstand(1.86)); u = ease(ramp(x, 1461.2, A1)); return a + (np.array([SONNE_E[0] + 720.0, SONNE_E[1]]) - a) * u
    b = 0.5 * float(np.clip(min(ta - A0, A1 - ta) / 0.5, 0, 1)); v = np.mean([roh(x) for x in np.linspace(ta - b, ta + b, 7)], axis=0)
    return float(v[0]), float(v[1])

T_MUT, T_GEHT, T_PAL, T_FREI, T_ZUR = 1414.6, 1419.5, 1423.0, 1429.2, 1430.4
T_ZUG = 1431.2                 # der Zug zum Grab ist unterwegs
T_E = 1439.7                   # die Bahre ist im Eingang ("cut into the rock")
T_AUS = 1440.8                 # die Traeger kommen wieder heraus
T_ROLL0, T_ROLL1 = 1441.3, 1443.1
T_SITZ = 1440.6                # die Frauen setzen sich
T_SONNE = 1447.0


class Grab:
    """Das Felsengrab am Rand des Steinbruchs fuer die Nahsicht (k19): dunkle Oeffnung vor der des Stadtmodells und der Rollstein als eigenes Netz. Oertliche Koordinaten: x' aus der Felswand heraus (Wand bei x' = 0),
    y' entlang der Wand, Eingang bei y' = 0.  g = Grab(R, G); R.draw(g.m_bau); R.draw(g.m_stein, M=g.M(g.Y_ZU))   (Y_AUF = offen)."""
    Y_AUF, Y_ZU, RS, XS = -1.85, 0.0, 0.80, 0.40                                         # wie k20.stein_ort() / k20.rollstein()
    def __init__(self, R, G):
        self.T = T = stadt.Rahmen((TX, TY), TW); self.zg = zg = float(G.h(TX, TY)); g = Geo()
        K = lambda x0, y0, z0, x1, y1, z1, col: T.kiste(g, x0, y0, zg + z0, x1, y1, zg + z1, col)
        K(0.0, -0.55, 0.0, 0.215, 0.55, 1.42, (0.045, 0.04, 0.04))                                        # die Oeffnung (dunkel, etwas hoeher als im Stadtmodell)
        self.m_bau = R.mesh(g)
        self.m_stein = R.mesh(K20.rollstein(self.RS, 0.30))                                               # derselbe Stein wie k20 (steht auf z = 0)
    def P(self, x, y): return tuple(float(v) for v in self.T.P(x, y))
    def M(self, y):
        wx, wy = self.T.P(self.XS, y); return innen.place(wx, wy, self.zg, TW) @ innen.tr(0, 0, self.RS) @ innen.rx(-(y - self.Y_AUF) / self.RS) @ innen.tr(0, 0, -self.RS)
    def lokal(self, x, y):
        dx, dy = x - TX, y - TY; c, s = math.cos(TW), math.sin(TW); return dx * c + dy * s, -dx * s + dy * c


def joseph(walk=None, **kw):
    """Joseph von Arimathaea: wohlhabend, Ratsherr – helles Gewand mit Purpursaum, dunkler Mantel ueber der Schulter, grauer Bart, dunkle Kappe."""
    return KG.gewandfigur(1.76, (0.88, 0.84, 0.74), kopf=(0.30, 0.24, 0.36), bart=(0.60, 0.58, 0.55), guertel=(0.40, 0.26, 0.46), ueberwurf=(0.36, 0.27, 0.22),
                          saum=(0.40, 0.26, 0.46), sandalen=(0.30, 0.2, 0.13), walk=walk, **kw)

def mann(i, walk=None, **kw):
    return KG.pilger_figur(i, walk=walk, sandalen=(0.30, 0.2, 0.13), **kw)

def bahre():
    """Bahre mit dem in Leinen gehuellten Leichnam (Kopf vorn, +x). Holme bei y = +-0.29, z = 0.80."""
    g = Geo(); holz = (0.40, 0.30, 0.20)
    innen.rbox(g, (-0.95, -0.31, 0.775), (0.95, 0.31, 0.815), holz, 0.012)
    for sg in (-1, 1): innen.limb(g, (-1.32, sg * 0.29, 0.80), (1.32, sg * 0.29, 0.80), 0.024, 0.024, tuple(c * 0.85 for c in holz), 8)
    innen.capsule(g, (-0.78, 0, 0.935), (-0.05, 0, 0.955), 0.125, 0.165, LEINEN, 16); innen.capsule(g, (-0.05, 0, 0.955), (0.42, 0, 0.975), 0.165, 0.185, LEINEN, 16)
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, LEINEN, 0.0, 16, 10), innen.tr(0.70, 0, 0.965) @ innen.sc(0.135, 0.125, 0.125))
    innen.add(g, Geo().sphere((0, 0, 0), 1.0, LEINEN, 0.0, 12, 8), innen.tr(-0.86, 0, 0.985) @ innen.sc(0.07, 0.11, 0.10))
    for x in (-0.45, 0.10, 0.52): innen.limb(g, (x, -0.19, 0.955 + 0.02 * (x > 0)), (x, 0.19, 0.955 + 0.02 * (x > 0)), 0.172 if x > -0.2 else 0.150, 0.172 if x > -0.2 else 0.150, (0.86, 0.83, 0.75), 14)   # Binden
    return g

class Szene:
    name = "k19"; DUR = A1 - A0; out = "k19_grab.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.G = G = Wt.G; self.gr = gr = Grab(R, G); self.zg = zg = gr.zg
        self.zf = zf = float(G.h(GX, GY)); self.zr = max(761.0 - stadt.Z0, zf + 4.8); self.RF = stadt.Rahmen((GX, GY), FA)
        self.K_18_19 = (GX, GY, zf + 3.0, 150.0, 200.0, 32.0, 36.0); self.K_19_20 = (TX, TY, zg + 2.0, 70.0, 250.0, 24.0, 36.0)    # = K20.Szene.K_19_20 (dort erst in der Instanz; gleiche Formel)
        self.zp = float(G.zplatz); self.PT = (stadt.PALAST[2] + 5.0, stadt.PALAST_TERRASSE[1])
        self.h = lambda x, y: float(G.h(x, y))
        Pm = stadt.band_mitte(stadt.WEGE[4])
        self.zs = lambda x, y: float(np.ravel(stadt.weg_z(G, np.array([float(x)]), np.array([float(y)])))[0]) if float(stadt.dist_linie(np.array([x]), np.array([y]), Pm)[0]) < 2.6 else float(G.h(x, y))   # auf der Strasse: Oberkante des Wegbands
        orig = KG.Welt; KG.Welt = lambda: Wt                                                      # k17 auf DERSELBEN Welt (wie k18): Aufstellung auf Golgatha
        try: self.k17 = K17.Szene(); self.k20 = K20.Szene()                                       # k20: die drei Frauen am Schluss (Geher, Weg, Marken)
        finally: KG.Welt = orig
        self._wege(); self._figuren(); self._kulisse(); self._saal(); self._zimmer(); self._kamera()
        self.p_m = KG.Punkte(Wt, 4)

    # -------------------------------------------------------------------------------------------- Boden, Wege
    def bz(self, x, y):
        """Bodenhoehe: am Grab die Hoehe des Eingangs (dort ist der Bruch eben), sonst das Gelaende."""
        lx, ly = self.gr.lokal(x, y); z = self.h(x, y)
        if -1.0 < lx < 8.0 and abs(ly) < 14.0: w = float(np.clip((6.0 - lx) / 3.0, 0, 1)) * float(np.clip((12.0 - abs(ly)) / 3.0, 0, 1)); z = z + (self.zg + 0.03 - z) * w
        return z

    def _wege(self):
        P = self.gr.P; W_ = lambda L, n=2: KG.weg(KG.glatt(np.array(L, float), n), 0.2)[0]
        k = self.k17; zm = k.sp_ziel[:, :2].mean(0); d = np.array([math.cos(k.sp_blick), math.sin(k.sp_blick)]); nr = np.array([-d[1], d[0]])   # Joseph steht bei den sieben am Strassenrand (k17)
        self.J0 = tuple(zm + d * 3.4 + nr * 0.6); self.J1 = tuple(zm + d * 1.2 - nr * 4.6)
        route = [self.J1, tuple(zm - d * 1.5 - nr * 9.0), (-490, 12), (-470, -60), (-440, -146), (-436, -168), (-452, -196), (-500, -246), (-548, -292), (-566, -309), (-600, -309)]
        self.route = KG.weg(KG.glatt(np.array(route, float), 2), 1.0)[0]; self.L_route = float(np.sum(np.linalg.norm(np.diff(self.route, axis=0), axis=1)))
        self.l_route = self.R.lines(np.array([(p[0], p[1], self.h(p[0], p[1]) + 1.6) for p in self.route]))
        # 5. Runde: alle kommen auf dem Trampelpfad vom Fels (stadt.gol_plan) und bleiben im Streifen zwischen Felswand (x' = 0) und Sitzmauer (x' = 4,3)
        VOR = [P(28.0, -22.0), P(19.5, -16.5), P(6.0, -15.0), P(3.3, -12.5)]
        self.w_bahre = W_(VOR + [P(2.6, -6.0), P(2.25, -3.2), P(1.7, -0.5), P(0.9, 0.0), P(-2.6, 0.0)])
        lx = np.array([self.gr.lokal(p[0], p[1])[0] for p in self.w_bahre]); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.w_bahre, axis=0), axis=1))])
        self.s_tuer = float(s[int(np.argmax(lx < 0.30))]); self.L_bahre = float(s[-1])
        self.w_jos = W_(VOR + [P(2.6, -6.0), P(2.3, -2.4), P(2.0, 1.0), P(1.9, 2.9)]); self.L_jos = float(np.sum(np.linalg.norm(np.diff(self.w_jos, axis=0), axis=1)))
        self.w_aus = [W_([P(0.3, 0.0), P(1.2, 0.3), P(2.2, 1.6), P(2.7, 3.6)]), W_([P(0.3, 0.0), P(1.1, 0.5), P(1.5, 2.0), P(1.5, 3.9)])]
        self.w_helf = [W_(VOR + [P(2.3, -8.0), P(1.9, -5.6), P(0.40, -3.15)]), W_(VOR + [P(2.9, -8.0), P(2.3, -6.0), P(0.96, -3.25)])]
        self.w_frau = W_(VOR + [P(3.4, -6.0), P(3.5, 0.0), P(3.55, 2.4), P(3.6, 3.7)]); self.L_frau = float(np.sum(np.linalg.norm(np.diff(self.w_frau, axis=0), axis=1)))
        self.sitz = [P(4.02, 3.6), P(4.02, 2.45)]                                                     # auf der niedrigen Gartenmauer (stadt.GARTEN_L: x' = 4,3, Hoehe 0,47), Blick zum Grab
        self.l_nah = self.R.lines(np.array(KG.bogen((*self.RF.P(-3.5, 0.5), self.zf + 1.0), (*P(1.5, -0.8), self.zg + 1.0), 3.0, 40)))

    def zug(self, ta):
        """Bogenlaenge der Bahre auf w_bahre."""
        return float(np.clip(self.s_tuer - 1.35 * (T_E - ta), 0.0, self.s_tuer + 2.1))

    def jos(self, ta):
        """Joseph: (x, y, z, ang, strecke, steht, sichtbar, marke) – marke = Punkt fuer die Wegmarke oder None."""
        J0, J1 = np.array(self.J0), np.array(self.J1); wr = math.atan2(GY - J0[1], GX - J0[0]); z = self.zs
        if ta < T_MUT: return J0[0], J0[1], z(*J0), wr, 0.0, True, True, None
        if ta < T_GEHT:
            u = ramp(ta, T_MUT, T_MUT + 2.0); q = J0 + (J1 - J0) * u; w = math.atan2(J1[1] - J0[1], J1[0] - J0[0]); w0 = wr + ((w - wr + math.pi) % (2 * math.pi) - math.pi) * ramp(ta, T_MUT - 0.2, T_MUT + 0.5)
            return q[0], q[1], z(*q), w0, 2.7 * u, u >= 1.0 or u <= 0.0, True, None
        if ta < T_PAL:
            d = ta - T_GEHT; u = d / (T_PAL - T_GEHT); s = 1.6 * d + (self.L_route - 1.6 * (T_PAL - T_GEHT)) * u ** 2.6; q, w = KG.auf_weg(self.route, s)
            return q[0], q[1], z(*q), w, s, False, s < 60.0, (q[0], q[1], z(*q))
        if ta < T_ZUR: q = self.route[-1]; return q[0], q[1], z(*q), 0.0, 0.0, True, False, (q[0], q[1], z(*q))
        if ta < T_ZUR + 1.3:
            u = ramp(ta, T_ZUR, T_ZUR + 1.3); q, w = KG.auf_weg(self.route, self.L_route * (1 - u)); return q[0], q[1], z(*q), w, 0.0, True, False, (q[0], q[1], z(*q))
        s = float(np.clip(self.zug(ta) + 2.7, 0.0, self.L_jos)); q, w = KG.auf_weg(self.w_jos, s); steht = s >= self.L_jos - 1e-3
        if steht: w = math.atan2(self.gr.P(0.3, 0.0)[1] - q[1], self.gr.P(0.3, 0.0)[0] - q[0])
        return q[0], q[1], self.bz(*q), w, s, steht, True, None

    # -------------------------------------------------------------------------------------------- Figuren
    def _figuren(self):
        Wt = self.W; R = self.R; M = R.mesh
        G_ = lambda fn, steh=None, n=8: KG.Geher(Wt, fn, n=n, schritt=1.4, steh=steh)
        self.g_jos = G_(joseph, joseph(None, arms=((0.05, 0.3), (0.05, 0.3))), 10)
        self.g_trag = G_(lambda ph: mann(1, ph, reach=((0.08, 0.29, 0.81), (0.08, -0.29, 0.81))))
        self.g_mann = [G_(lambda ph, i=i: mann(i, ph), mann(i, None, arms=((0.05, 0.3), (0.05, 0.3)), nod=0.12)) for i in (1, 3)]
        self.g_schieb = G_(lambda ph: mann(4, ph, reach=((0.44, 0.17, 1.06), (0.44, -0.17, 1.20)), lean=0.22), mann(4, None, arms=((0.05, 0.3), (0.05, 0.3))))
        self.g_frau = G_(lambda ph: KG.pilger_figur(1, walk=ph, frau=True), KG.pilger_figur(1, frau=True))
        self.m_sitz = [M(KG.pilger_figur(1, frau=True, sitz=0.47, nod=0.05)), M(KG.pilger_figur(4, frau=True, sitz=0.47, nod=0.10, lean=0.16))]
        self.m_bahre = M(bahre())
        self.m_jos_bitte = M(joseph(None, reach=((0.36, 0.20, 1.02), (0.36, -0.20, 1.02)), nod=0.12)); self.m_jos_dank = M(joseph(None, arms=((0.25, 0.9), (0.25, 0.9)), nod=0.38, lean=0.16))
        self.m_pil = [M(K15.pilatus(None)), M(K15.pilatus(None, turn=0.85, reach=((0.30, 0.36, 1.16), None))), M(K15.pilatus(None, reach=(None, (0.46, -0.10, 1.34)), nod=0.06))]
        def hauptmann(**kw):
            g = K15.soldat(None, waffen=False, **kw); hd = np.asarray(g.head); hr = g.hr                   # Helmbusch quer (Centurio)
            for a in np.linspace(-1.0, 1.0, 9): innen.limb(g, (hd[0] - hr * 0.08, hd[1] + a * hr * 0.95, hd[2] + hr * 1.15), (hd[0] - hr * 0.08, hd[1] + a * hr * 1.25, hd[2] + hr * (1.75 - 0.45 * a * a)), 0.03, 0.012, (0.74, 0.14, 0.10), 6)
            return g
        self.m_cent = [M(hauptmann(reach=((0.10, 0.28, 0.95), (0.10, -0.28, 0.95)))), M(hauptmann(reach=((0.10, 0.28, 0.95), (0.20, 0.02, 1.36))))]
        self.m_kai = M(KG.kaiphas_figur(nod=0.02, arms=((0.45, 1.25), (0.45, 1.25))))

    def _kulisse(self):
        """Golgatha wie k17.aufstellung (5. Runde: echte Figuren, Kreuze blicken nach +y' = Nordnordwest). k18 zeigt bis zur Landkarte
        k17.aufstellung und danach DIESES Bild – also dieselben Leute am selben Ort. Dazu: leere Kreuze (Balken, Tafel, Fussstuetze wie
        K17._kreuz, ohne Gestalt) und die Abgaenge – jeder, der hier stand, geht sichtbar zur Strasse und auf ihr zum Tor (Lk 23,48)."""
        R = self.R; k = self.k17; self.m_leer = []
        for i in range(3):
            g = Geo(); g.box((-0.95, 0.06, 1.94), (0.95, 0.20, 2.08), tuple(c * 0.92 for c in K17.HOLZ)); g.box((-0.11, 0.085, 0.40), (0.11, 0.30, 0.50), K17.HOLZ)
            if i == 1: g.box((-0.27, 0.085, 2.60), (0.27, 0.115, 2.84), (0.80, 0.74, 0.60))                # die Tafel: Vorderseite (+y'), wie K17._kreuz
            self.m_leer.append(R.mesh(g))
        self.m_cent18 = R.mesh(K18._centurio(-0.50))                                                       # Centurio wie am Schluss von k18 (Ort: k17.sold[1], noerdlich vor den Kreuzen)
        Lp = float(k.su[-1]); su = np.linspace(0.0, Lp, 400); rd = np.stack([np.interp(su, k.su, k.sp[:, 0]), np.interp(su, k.su, k.sp[:, 1])], 1)
        def abgang(x, y, w, t0, steh, geher, nord=False):
            i = int(np.argmin(np.hypot(rd[:, 0] - x, rd[:, 1] - y))); j = int(np.clip(i + (4 if nord else -4), 1, len(rd) - 2))       # schraeg auf die Strasse, dann auf ihr weiter
            P = np.vstack([[(x, y)], rd[j:] if nord else rd[j::-1]]); P = np.vstack([P[:1], KG.glatt(P[:6], 2)[1:], P[6:]]) if len(P) > 7 else P
            return dict(p=(x, y), w=w, t0=t0, steh=steh, g=geher, P=P, L=float(np.sum(np.linalg.norm(np.diff(P, axis=0), axis=1))))
        self.ab = []
        for j, (x, y, z, w, typ, art, mitte) in enumerate(k.zu):                                           # Zuschauer (zusammengerueckt wie seit der Finsternis), zuletzt seine Mutter mit den beiden
            trio = j >= k.n_zu - 3
            if not trio: x = x + (mitte[0] - x) * 0.4; y = y + (mitte[1] - y) * 0.4
            self.ab.append(abgang(x, y, w, (1409.0 + 0.5 * (j - k.n_zu + 3)) if trio else 1403.4 + 0.55 * j, k.netz(typ, art), k.geher[typ]))
        for kk, (x, y, z, w, geht, st) in enumerate(k.spoetter(A0)):                                       # die sieben am Strassenrand
            self.ab.append(abgang(x, y, w, 1402.6 + 0.7 * kk, k.m_sp[kk], k.geher[k.sp_typ[kk]], nord=kk % 2 == 1))
        sx, sy, sz, sw = k.simon_ort; self.ab.append(abgang(sx, sy, sw, 1406.0, k.m_simon, k.g_simon))
        self._lanze()

    # -------------------------------------------------------------------------------------------- 7. Runde: der Lanzenstich (Joh 19,33-34)
    def _lanze(self):
        """Einer der Wachsoldaten (k17 Nr. 7, stand auf der Felsbank hinter den Kreuzen) senkt die Lanze, geht zwischen den Kreuzen hindurch
        nach vorn und stoesst sie kurz in die Seite des Mittleren – NACH dem Tod (Joh 19,33-34: 'als sie sahen, dass er schon gestorben war').
        Tonzeit: 'It took six hours. That's fast. Even Pilate is surprised.' (1401,9-1406,5; Mk 15,44: Pilatus laesst den Tod bestaetigen).
        ANNAHMEN: welcher Soldat, von welcher Seite (hier die linke Koerperseite; Johannes nennt keine), Weg und Haltung. Zurueckhaltend:
        kurze Beruehrung, kein Blut, die Lupe schaut von HINTEN auf die Kreuze. Lanze = eigenes Netz (stufenlos gefuehrt), die Figur in 25 Stufen."""
        R = self.R; k = self.k17; LAENGE = 2.82; self.lz_T = (1398.8, 1399.9, 1405.0, 1405.5, 1405.62, 1405.84, 1406.3, 1406.9, 1408.0)
        g = Geo(); innen.limb(g, (0, 0, 0), (0, 0, 2.30), 0.034, 0.034, (0.34, 0.26, 0.18), 8); innen.limb(g, (0, 0, 2.30), (0, 0, LAENGE), 0.07, 0.004, (0.86, 0.86, 0.88), 8); self.m_lanze = R.mesh(g)
        tip = np.array([-0.19, 0.36]); f = np.array([0.8, -0.6]); li = np.array([-f[1], f[0]])               # Ziel (Rahmen des Sporns), Blickrichtung des Soldaten, seine Linke
        Ht = np.array([0.40, -0.27, 1.18]); sh = 1.80; zt_l = 1.68 + (k.zt - k.zb)                            # Faust beim Stoss, Griff 1,80 m ueber dem Lanzenschuh, Hoehe der Spitze ueber seinen Fuessen
        sn = (zt_l - Ht[2]) / (LAENGE - sh); cs = math.sqrt(1.0 - sn * sn); self.lz_d = d1 = np.array([cs, 0.0, sn]); vor = Ht[0] + (LAENGE - sh) * cs
        W2 = tip - vor * f - Ht[1] * li; self.lz_w1 = math.atan2(f[1], f[0]) + K17.FELS_A
        W0 = np.array(k.s_end[7], float); P = KG.glatt(np.array([W0, (-1.12, -1.6), (-1.14, 0.75), W2]), 3); self.lz_P = np.array([k.T.P(*q) for q in P]); self.lz_Pl = P
        self.lz_L = float(np.sum(np.linalg.norm(np.diff(self.lz_P, axis=0), axis=1))); self.lz_w0 = K17.FELS_A - math.pi / 2
        H0 = np.array([0.24, -0.27, 1.12]); Hr = Ht - np.array([0.38, 0.0, 0.0]); self.lz_H = (H0, Hr, Ht); self.lz_sh = sh
        sch = (0.17, 0.30, 1.06); fig = lambda H, walk=None: KG.soldat_figur(walk=walk, fern=True, speer=False, reach=(sch, (float(H[0]) - 0.045, float(H[1]), float(H[2]))))
        self.lz_N = 12; self.m_lz = [R.mesh(fig(self._lz_pose(p)[0])) for p in np.linspace(0.0, 2.0, 2 * self.lz_N + 1)]
        self.g_lz = KG.Geher(self.W, lambda ph: fig(Hr, ph), n=16, steh=fig(Hr))
        mid = (tip + W2) / 2; self.lz_ziel = (*k.T.P(*mid), k.zb); self.lz_az = 90.0 - math.degrees(math.atan2(8.33, 3.46) + K17.FELS_A)

    def _lz_pose(self, p):
        """p: 0 = Lanze senkrecht (Wache) … 1 = gesenkt, bereit … 2 = gestossen. -> (Faust, Richtung, Griffhoehe am Schaft) in Figurkoordinaten."""
        H0, Hr, Ht = self.lz_H; d1 = self.lz_d
        if p <= 1.0:
            u = p * p * (3.0 - 2.0 * p); a = (math.pi / 2) + (math.atan2(d1[2], d1[0]) - math.pi / 2) * u; d = np.array([math.cos(a), 0.0, math.sin(a)]); sh = 1.12 + (self.lz_sh - 1.12) * u
            H = H0 + (Hr - H0) * u; H[2] = max(H[2], sh * d[2] + 0.02); return H, d, sh
        return Hr + (Ht - Hr) * (p - 1.0), d1, self.lz_sh

    def lanzer(self, ta):
        """(x, y, z, Richtung, Figurnetz, Lanzenmatrix im Figurrahmen) zur Tonzeit ta."""
        k = self.k17; t0, t1, t2, t3, t4, t5, t6, t7, t8 = self.lz_T; sm = lambda u: u * u * (3.0 - 2.0 * u)
        T = t2 - t1; b = 0.5; v = self.lz_L / (T - b); x_ = float(np.clip(ta - t1, 0.0, T))                    # Trapez: 0,5 s anlaufen, 0,5 s auslaufen
        s = v * (x_ * x_ / (2 * b) if x_ < b else (x_ - b / 2) if x_ < T - b else (T - b) - (T - x_) ** 2 / (2 * b))
        p = sm(ramp(ta, t0, t1)) + sm(ramp(ta, t4, t5)) - sm(ramp(ta, t6, t7)) - sm(ramp(ta, t7, t8))
        q, w = KG.auf_weg(self.lz_P, s); dw = lambda a, b_: (b_ - a + math.pi) % (2 * math.pi) - math.pi
        if s <= 0.0: w = self.lz_w0
        elif s < self.lz_L - 1e-6:
            Lp = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(self.lz_P, axis=0), axis=1))]); wa = [KG.auf_weg(self.lz_P, float(np.clip(s + e, 0, self.lz_L - 1e-3)))[1] for e in (-0.25, 0.0, 0.25)]
            w = wa[1] + (dw(wa[1], wa[0]) + dw(wa[1], wa[2])) / 3.0; w = self.lz_w0 + dw(self.lz_w0, w) * sm(min(1.0, s / 0.9))
        wend = KG.auf_weg(self.lz_P, self.lz_L - 1e-3)[1]
        if s >= self.lz_L - 1e-6: w = wend + dw(wend, self.lz_w1) * sm(ramp(ta, t2 - 0.15, t3))
        ql = self.lz_Pl[0] + (self.lz_Pl[-1] - self.lz_Pl[0]) * 0.0; z = k.zb
        geht = 0.0 < s < self.lz_L - 1e-6
        m = self.g_lz.m[int((s / self.g_lz.schritt) % 1.0 * self.g_lz.n) % self.g_lz.n] if geht else self.m_lz[int(round(float(np.clip(p, 0.0, 2.0)) * self.lz_N))]
        H, d, sh = self._lz_pose(float(np.clip(p, 0.0, 2.0))); B = H - sh * d; M = np.eye(4); M[:3, 0] = (d[2], 0.0, -d[0]); M[:3, 2] = d; M[:3, 3] = B
        return float(q[0]), float(q[1]), z, w, m, M

    def golgatha(self, ta, hell, f=1.0, lupe=False):
        """Golgatha zur Tonzeit ta. Bis A0 genau k17.aufstellung (Stand 15 Uhr). Danach gehen die Zuschauer, die sieben und Simon nacheinander
        sichtbar fort (1402,6–1412: zur Strasse, dann zum Tor). Waehrend die Kamera am Palast ist (ab 1429,8): die Gestalten sind abgenommen, die
        Soldaten abgezogen, zwei der Frauen 'von fern' gehen mit zum Grab; die drei anderen bleiben, bis die Kamera am Grab ist (1440)."""
        R = self.R; k = self.k17; P = innen.place; ab = ta >= T_FREI + 0.6
        hell(min(f, 1.0)); R.draw(k.m_fels); hell(f * 0.95)
        for i in range(3): M = k.kreuz_M(i, ta); R.draw(k.m_p[i], M=M); R.draw(self.m_leer[i] if ab else k.m_b[i], M=M)
        hell(f)
        if not ab:
            R.draw(k.m_kleid, M=P(*k.T.P(0.0, -3.55), k.zb, 0.4))
            for kk in range(13):
                if kk == 7:                                                                                # 7. Runde: er fuehrt die Lanze (Joh 19,34)
                    x, y, z, w, m, ML = self.lanzer(ta); MF = P(x, y, z, w); R.draw(m, M=MF); R.draw(self.m_lanze, M=MF @ ML); continue
                x, y, z, w, m = k.soldat(kk, ta); R.draw(self.m_cent18 if kk == 1 else k.m_wache_nah if (lupe and m is k.m_wache) else m, M=P(x, y, z, w))
        for a in self.ab:
            s = 1.25 * (ta - a["t0"])
            if s <= 0.0: R.draw(a["steh"], M=P(a["p"][0], a["p"][1], self.zs(*a["p"]), a["w"])); continue
            if s >= a["L"] - 0.5: continue                                                                 # am Tor (weit weg) angekommen
            q, w = KG.auf_weg(a["P"], s); gs = float(np.clip(min(s / 0.4, (a["L"] - 0.5 - s) / 3.0), 0.0, 1.0)); g = a["g"]
            w = a["w"] + ((w - a["w"] + math.pi) % (2 * math.pi) - math.pi) * min(1.0, s / 1.2)             # dreht sich im Losgehen
            R.draw(g.m[int((s / g.schritt) % 1.0 * g.n) % g.n], M=P(q[0], q[1], self.zs(q[0], q[1]), w, 0.4 + 0.6 * gs if s > 1.0 else 1.0))
        if ta < 1440.0:
            for j in range(2 if ab else 0, 5): R.draw(k.m_fr[j], M=P(k.fr[j][0], k.fr[j][1], k.fr[j][2], k.fr_blick + (0.0, 0.12, -0.15, 0.05, 0.3)[j]))
        if ta < 1449.6: k.strasse(ta, 1.0, 0.0)                                                            # Gruppen auf der Strasse (bis zum Sabbat)
        hell(1.0)
        if ta < 1440.0:
            Q = k.fr[2 if ab else 0:].copy(); Q[:, 2] += 2.3; k.p_bl.draw(Q, 0.34 * (1.0 + 0.15 * np.sin(ta * 2.0 + np.arange(len(Q)))), KG.BLAU, emis=0.9)
            mu = self.ab[k.n_zu - 3]
            if ta < mu["t0"]: k.p_bl.draw(np.array([[k.mutter[0], k.mutter[1], k.mutter[2] + 2.3]]), 0.34, KG.BLAU, emis=0.9)

    def _saal(self):
        """Saal im Palast (nur in der Lupe; ANNAHME): Marmorboden, helle Waende, zwei Saeulen, Fenster nach Norden, Tisch mit Rollen."""
        w, d, h = 9.0, 6.4, 4.0
        g = innen.raum(w, d, h, wand=(0.88, 0.84, 0.76), boden=(0.80, 0.77, 0.72), offen=("s",), tuer=("e", 3.3, 1.5, 2.5, 1.35), fenster=[("n", 2.4, 1.1, 1.3, 3.0), ("n", 6.6, 1.1, 1.3, 3.0)],
                       nischen=[("w", 2.2, 0.6, 1.2, 1.9), ("w", 4.3, 0.6, 1.2, 1.9)], decke="balken")
        for x in (1.3, 7.7): innen.put(g, innen.saeule(h - 0.25, 0.22, (0.90, 0.88, 0.84)), x, 5.3, 0.0)
        innen.put(g, innen.rug(4.6, 2.4, (0.50, 0.14, 0.16)), 4.3, 3.1, 0.004)
        innen.put(g, innen.table(1.5, 0.8, 0.76, (0.34, 0.24, 0.16)), 1.9, 4.6, 0.0)
        for i, c in enumerate(((0.84, 0.78, 0.62), (0.76, 0.70, 0.54))): innen.limb(g, (1.5 + 0.4 * i, 4.45, 0.80), (1.8 + 0.4 * i, 4.6, 0.80), 0.035, 0.035, c, 10)
        innen.put(g, innen.krug(0.30, (0.62, 0.46, 0.22)), 2.45, 4.75, 0.76)
        for i, q in enumerate(g.nischen): innen.put(g, innen.krug(0.34) if i == 0 else innen.schale(0.17, "trauben"), q[0], q[1], q[2])
        st = innen.lampenstaender(1.45); innen.put(g, st, 8.2, 5.6, 0.0)
        self.m_saal = self.R.mesh(g); self.saal_cam = (4.4, 3.2, 1.35)

    def _zimmer(self):
        gr, self.flammen = K7._raum(); self.m_zimmer = self.R.mesh(gr)

    # -------------------------------------------------------------------------------------------- Kamera
    def _kamera(self):
        zf, zg = self.zf, self.zg; P = self.gr.P; J = self.J1; zJ = self.h(*J); mx, my = (GX + TX) / 2, (GY + TY) / 2
        # 5. Runde: wenige, lange Einstellungen – (1) Fels, langsam naeher · (2) Joseph am Strassenrand · (3) Weg zum Palast · (4) Palast, steht ·
        # (5) Garten und Grab, EINE Annaeherung, dann steht die Kamera bis zum Stein · (6) Sonnenuntergang · (7) Sabbat ueber der Stadt · (8) zurueck zum Grab
        tg = (*P(1.5, -0.6), zg + 1.1); pal = (-625, -320, self.zp + 6)
        self.keys = [(A0, self.K_18_19), (1411.5, (GX + 6, GY - 4, zf + 2.6, 128, 208, 30, 36)),
                     (1415.6, (J[0] - 2, J[1], zJ + 1.3, 66, 226, 23, 36)), (1419.6, (J[0] - 1, J[1] - 1, zJ + 1.3, 64, 224, 23, 36)),
                     (1422.6, (-505, -125, 45, 560, 196, 52, 36)), (1426.0, (*pal, 185, 251, 39, 36)), (1430.2, (*pal, 178, 253, 38, 36)),
                     (1433.4, (mx + 2, my, zg + 3, 112, 260, 33, 36)), (1437.6, (*tg, 21.0, 253, 15, 36)), (1444.8, (*P(2.0, 0.4), zg + 1.1, 20.0, 257, 14, 36)),
                     (1447.4, (*P(0.0, 0.0), zg + 5, 66, 277, 4.8, 36)),
                     (1450.8, (-300, -200, 40, 1500, 263, 20, 36)), (1458.4, (-300, -200, 40, 1560, 256, 21, 36)),
                     (1462.6, (TX, TY, zg + 2, 240, 250.4, 24, 36)), (A1, self.K_19_20)]

    def kamera(self, ta): return KG.fahrt(self.keys, ta)

    # -------------------------------------------------------------------------------------------- Zeichnen
    def tagfaktor(self):
        return 1.0 + (self.nh - 1.0) * float(self.R.himmel.get("nacht", 0.0))

    def welt(self, cam, ta, t, lupe=False, **kw):
        leer = ramp(ta, 1438.0, 1448.5) * (1.0 - 0.25 * ramp(ta, 1461.0, A1)); orig = KG.licht_misch; garten = ramp(ta, 1430.0, 1434.0) * (1.0 - ramp(ta, 1447.6, 1450.6))    # Garten im Gegenlicht: Himmelslicht angehoben
        self.nh = nh = NACHT_HELL + (1.0 - NACHT_HELL) * ramp(ta, T_DAEMM - 0.6, 1461.8); ue = self.ue(ta); R_ = self.R; beg = R_.begin
        def lm(R, nacht, sonne=None):
            orig(R, nacht, sonne) if sonne is not None else orig(R, nacht); f = 1.0 + (nh - 1.0) * float(R.himmel["nacht"])
            for k in ("sunCol", "skyCol", "gndCol"): R.env[k] = tuple(v * f * (1.0 + (0.25 if k == "sunCol" else 1.5 * w_) * garten) for v, w_ in zip(R.env[k], (1.16, 1.0, 0.80)))   # warm (Abendhimmel)
        def begin(*a_, **k_):                                                                              # Vordaemmerung wie K20.Szene.aussen (dieselbe Stelle, dieselben Konstanten)
            for key in ("sunCol", "skyCol", "gndCol"): R_.env[key] = tuple(v * (1.0 + (K20.START_HELL * c - 1.0) * ue) for v, c in zip(R_.env[key], K20.START_TON))
            return beg(*a_, **k_)
        KG.licht_misch = lm
        if ue > 0: R_.begin = begin
        try:
            hell = self.W.bild(cam, t, sonne=sonne(ta), volk=True, leer=leer, wege=False,                                              # 5. Runde: keine Klotz-Pilger auf den Wegen (die Kamera ist nah; Vorbeigehende als Figuren in golgatha())
                               sold=0.0 if lupe else 0.55 * pulse(ta, 1453.3, 1457.2, 0.5, 0.9), **kw)
        finally:
            KG.licht_misch = orig
            if ue > 0: del R_.begin
        return hell

    def ue(self, ta): return ease(ramp(ta, T_DAEMM, A1 - 0.25))

    def frauen20(self, ta, hell, cam):
        """Die drei Frauen von k20 (Mk 16,1) kommen in der Vordaemmerung durch den Garten und sind am Schluss genau dort, wo k20 beginnt
        (K20.Szene.frauen(A0)); blaue Lichter wie in K20.Szene.zeichne_grab. Sie kommen ins Modell, waehrend die Kamera noch weit ueber der Stadt ist."""
        k = self.k20; R = self.R
        if ta < 1455.5: return
        marken = []
        for i in range(3):
            lag = (0.0, 2.3, 3.4)[i]; seit = (0.0, 0.7, -0.7)[i]; s = k.LF - 21.0 - lag - 1.1 * (A1 - ta) * (0.35 + 0.65 * ramp(A1 - ta, 0.0, 2.5))
            q, _ = KG.auf_weg(k.wegF, s); a, _ = KG.auf_weg(k.wegF, s - 0.6); b, _ = KG.auf_weg(k.wegF, s + 0.6); w = math.atan2(b[1] - a[1], b[0] - a[0])
            x = q[0] - seit * math.sin(w); y = q[1] + seit * math.cos(w); z = self.h(x, y); hell((1.5, 1.35, 1.45)[i]); k.gF[i].draw(x, y, z, w, s); marken.append((x, y, z + 2.15))
        if cam is not None:
            d = float(np.linalg.norm(cam.eye - np.array(marken[0]))); gr = float(np.clip(d / 110.0, 0.10, 1.0))
            R.ctx.depth_func = "1"; k.p_b.draw(marken, gr, KG.BLAU, emis=0.7, alpha=0.4); R.ctx.depth_func = "<"; k.p_b.draw(marken, gr, KG.BLAU, emis=1.1, alpha=1.0)
        hell(1.0)

    def akteure(self, ta):
        """Alle Bewegten dieses Bildes: Liste (art, netz/geher, x, y, z, ang, strecke, steht)."""
        A = []; gr = self.gr; bz = self.bz
        if ta >= 1450.2: return A                                                                           # nach Sonnenuntergang sind alle gegangen (die Kamera ist dann weit ueber der Stadt)
        x, y, z, w, s, steht, sicht, marke = self.jos(ta)
        if sicht: A.append(("g", self.g_jos, x, y, z, w, s, steht))
        if ta >= T_ZUG - 3.0:
            sb = self.zug(ta)
            if ta < T_AUS - 0.3:
                for ds, g in ((1.15, self.g_trag), (-1.15, self.g_trag)):
                    q, a = KG.auf_weg(self.w_bahre, sb + ds)
                    if gr.lokal(*q)[0] > 0.34 and sb + ds > 0.05: A.append(("g", g, q[0], q[1], bz(*q), a, sb + ds, False))
                q, a = KG.auf_weg(self.w_bahre, sb)
                if gr.lokal(*q)[0] > 1.25 and sb > 0.05: A.append(("m", self.m_bahre, q[0], q[1], bz(*q), a, 0.0, True))
                elif gr.lokal(*q)[0] > 0.34: A.append(("m", self.m_bahre, q[0], q[1], bz(*q), a, 0.0, True))
            else:                                                                                           # die Traeger kommen heraus und treten beiseite
                for k, Wg in enumerate(self.w_aus):
                    L = float(np.sum(np.linalg.norm(np.diff(Wg, axis=0), axis=1))); s2 = float(np.clip(1.5 * (ta - T_AUS - 0.42 * k), 0.0, L))
                    if s2 <= 0.0: continue
                    q, a = KG.auf_weg(Wg, s2); st = s2 >= L - 1e-3
                    if st: a = math.atan2(gr.P(0.3, 0.0)[1] - q[1], gr.P(0.3, 0.0)[0] - q[0])
                    A.append(("g", self.g_mann[k], q[0], q[1], bz(*q), a, s2, st))
            for k, Wg in enumerate(self.w_helf):                                                            # zwei Helfer: hinter dem Stein, dann schieben sie
                L = float(np.sum(np.linalg.norm(np.diff(Wg, axis=0), axis=1))); s2 = float(np.clip(L - 1.35 * (T_E + 0.6 + 0.5 * k - ta), 0.0, L)); dy = (gr.Y_ZU - gr.Y_AUF) * ramp(ta, T_ROLL0, T_ROLL1)
                if s2 < L - 1e-3: q, a = KG.auf_weg(Wg, s2); A.append(("g", self.g_schieb if False else self.g_mann[1 - k], q[0], q[1], bz(*q), a, s2, False)) if s2 > 0.05 else None
                else:
                    q = gr.P(0.40 + 0.56 * k, -3.15 - 0.10 * k + dy); a = TW + math.pi / 2 + 0.16 * k; drueckt = ta > T_ROLL0 - 0.7
                    if drueckt: A.append(("g", self.g_schieb, q[0], q[1], bz(*q), a, dy + 0.35 * k, False))
                    else: A.append(("g", self.g_mann[1 - k], q[0], q[1], bz(*q), a, 0.0, True))
            for k in range(2):                                                                              # die zwei Frauen folgen und setzen sich
                if ta >= T_SITZ + 0.3 * k: q = self.sitz[k]; A.append(("m", self.m_sitz[k], q[0], q[1], bz(*q), TW + math.pi, 0.0, True)); continue
                s2 = float(np.clip(self.L_frau - 1.4 * k - 1.3 * (T_SITZ - ta), 0.0, self.L_frau - 1.4 * k)); q, a = KG.auf_weg(self.w_frau, s2)
                if s2 > 0.05: A.append(("g", self.g_frau, q[0], q[1], bz(*q), a, s2 + 0.5 * k, False))
        return A

    def figuren(self, ta, hell, heller=1.0, cam=None):
        R = self.R; P = innen.place; f = self.tagfaktor(); A = self.akteure(ta); tagl = 1.0 - float(R.himmel.get("nacht", 0.0))
        nah = cam is None or float(np.linalg.norm(cam.eye - np.array([TX, TY, self.zg]))) < 420.0
        if nah:
            R.draw(self.gr.m_bau)
            fl = [(a[2], a[3], a[4], 0.40) for a in A if a[0] == "g" or a[1] is not self.m_bahre]
            if tagl > 0.05 and fl: innen.schatten(R, cam, fl, 0.42 * tagl)
        self.golgatha(ta, hell, 1.0, lupe=cam is None)
        e_ = self.ue(ta); hell((heller / max(1.0, f * 0.75)) * (1.0 - e_) + e_)
        if nah:
            for (art, m, x, y, z, a, s, steht) in A:
                if art == "g": m.draw(x, y, z, a, s, stehend=steht)
                else: R.draw(m, M=P(x, y, z, a))
            self.frauen20(ta, hell, cam); hell((heller / max(1.0, f * 0.75)) * (1.0 - e_) + e_)
            yS = self.gr.Y_AUF + (self.gr.Y_ZU - self.gr.Y_AUF) * ramp(ta, T_ROLL0, T_ROLL1); R.draw(self.gr.m_stein, M=self.gr.M(yS))
        hell(1.0)

    def bild_haupt(self, cam, ta, t):
        R = self.R; hell = self.welt(cam, ta, t); self.figuren(ta, hell, 1.0 + 0.08 * ramp(ta, A0 + 1.0, A0 + 4.0) + 0.35 * ramp(ta, 1430.0, 1434.0) * (1.0 - ramp(ta, 1447.6, 1450.6)), cam)
        ar = pulse(ta, T_GEHT + 0.2, T_ZUR + 1.6, 0.4, 0.6)
        if ar > 0: R.line(self.l_route, BERN, 3.2, 0.9 * ar, emis=1.3, to=max(0.02, ramp(ta, T_GEHT + 0.2, T_PAL)), dash=0.0, depth="vorn", vor=0.02)
        an = pulse(ta, 1432.8, 1438.6, 0.5, 0.6)
        if an > 0: R.line(self.l_nah, HELL, 2.6, 0.85 * an, emis=1.2, to=max(0.02, ramp(ta, 1432.8, 1434.6)), dash=0.0, depth="vorn", vor=0.02)
        mk = self.jos(ta)[7]
        if mk is not None:
            d = float(np.linalg.norm(cam.eye - np.array(mk))); gr = float(np.clip(d / 150.0, 0.4, 4.0)) * float(np.clip((d - 50.0) / 40.0, 0, 1))
            if gr > 0.01:
                q = (mk[0], mk[1], mk[2] + 3.0); R.ctx.depth_func = "1"; self.p_m.draw([q], 0.9 * gr, HELL, emis=0.8, alpha=0.5); R.ctx.depth_func = "<"; self.p_m.draw([q], 0.9 * gr, HELL, emis=1.1)
        u = ramp(ta, A0 + 0.5, A0 + 3.5); self.W.schluss(cam, t, 0.42 - 0.10 * ramp(ta, A0, 1447.0))                                   # Anfang wie k18, Ende wie k20
        return R.end(None, bloom=0.5, thr=1.0 - 0.05 * u, vig=0.35 + 0.01 * u)

    def lupe_welt(self, lc, ta, t):
        def extra(hell): self.figuren(ta, hell, 1.2 + 0.35 * ramp(ta, 1430.0, 1434.0), None)
        return self.welt_lupe(lc, ta, t, extra)

    def welt_lupe(self, lc, ta, t, extra):
        hell = self.welt(lc, ta, t, lupe=True); extra(hell)
        a = self.R.end(None, bloom=0.3, thr=1.0, vig=0.0); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def lupe_joseph(self, ta, t):
        x, y, z, w, s, steht, sicht, _ = self.jos(ta); lc = KG.lupencam((x, y, z), 104.0, 8.0, 7.0, 1.12, 30)             # 5. Runde: Lupenkamera dreht nicht mehr (die Strasse 'wanderte' durchs Bild)
        return self.lupe_welt(lc, ta, t)

    def lupe_lanze(self, ta, t):
        lc = KG.lupencam(self.lz_ziel, self.lz_az + 3.0 * ramp(ta, 1402.2, 1408.6), 9.0, 9.4, 1.30, 30)           # von HINTEN (Sueden) auf die Kreuze: man sieht Pfahl und Balken, den Soldaten von vorn
        return self.lupe_welt(lc, ta, t)

    def lupe_grab(self, ta, t):
        q = self.gr.P(1.0, -0.9); lc = KG.lupencam((q[0], q[1], self.zg), 236.0 + 8.0 * ramp(ta, 1438.4, 1443.0), 9.0, 10.5, 0.95, 30)
        return self.lupe_welt(lc, ta, t)

    def _innenbild(self, lc, netze, lights, env, schatten_von):
        R = self.R; e0, l0 = dict(R.env), list(R.lights); R.lights = lights; R.shadow(R.lights[0][0], schatten_von, soft=0.06); R.env = env
        R.begin(lc, fog=0.0, innen=True)
        for m in netze: R.draw(m[0], M=m[1]) if isinstance(m[1], np.ndarray) else R.draw(m)
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.env, R.lights = e0, l0; R.shadow(None); h, w = a.shape[:2]; x0 = (w - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())

    def saalbild(self, ta):
        """Lupe: Joseph vor Pilatus (eigenes Innenbild, Tageslicht durch die Fenster)."""
        P = innen.place; N = [self.m_saal]
        ip = 1 if 1425.7 <= ta < 1428.6 else 2 if 1428.9 <= ta < 1430.3 else 0; N.append((self.m_pil[ip], P(3.1, 3.3, 0.0, 0.05)))
        N.append((self.m_cent[1 if 1426.9 <= ta < 1428.7 else 0], P(3.9, 4.75, 0.0, -1.9)))
        s = float(np.clip(1.45 * (ta - 1422.3), 0.0, 3.2)); xj = 8.6 - s
        if s < 3.2 - 1e-3: g = self.g_jos; N.append((g.m[int((s / g.schritt) % 1.0 * g.n) % g.n], P(xj, 3.3, 0.0, math.pi)))
        else: N.append((self.m_jos_dank if ta >= 1429.5 else self.m_jos_bitte, P(xj, 3.3, 0.0, math.pi)))
        lc = drei.Cam(self.saal_cam, 9.4, 356.0 + 7.0 * ramp(ta, 1423.0, 1430.6), 5.0, 30.0)
        env = dict(sunDir=(-0.25, 0.75, 0.6), sunCol=(0.40, 0.36, 0.30), skyCol=(0.34, 0.34, 0.37), gndCol=(0.22, 0.20, 0.17), stars=0.0, fogCol=(0.70, 0.74, 0.80), zenith=(0.52, 0.64, 0.84))
        lights = [innen.oellicht((4.5, 5.2, 3.0), 0.0, 0.62, 13.0, farbe=(1.0, 0.93, 0.80), nr=0), innen.oellicht((7.4, 2.6, 2.6), 0.0, 0.28, 9.0, farbe=(1.0, 0.90, 0.74), nr=1)]
        return self._innenbild(lc, N, lights, env, N)

    def zimmerbild(self, ta):
        """Lupe: Kaiphas am Sabbatabend zu Hause (Zimmer aus k07, Lampenlicht)."""
        P = innen.place; N = [self.m_zimmer, (self.m_kai, P(3.5, 2.3, 0.0, -math.pi / 2 + 0.35))]; F = self.flammen
        lc = drei.Cam((3.3, 2.5, 1.33), 6.7, 2.0 + 5.0 * ramp(ta, 1450.6, 1458.0), 4.0, 30.0)
        env = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.07, 0.09, 0.15), skyCol=(0.10, 0.10, 0.14), gndCol=(0.045, 0.04, 0.05), stars=1.0, fogCol=(0.020, 0.028, 0.055), zenith=(0.010, 0.016, 0.04))
        lights = [innen.oellicht(F[2], ta, 0.95, 8.0, nr=0), innen.oellicht(F[1], ta, 0.85, 8.0, nr=1), innen.oellicht(F[0], ta, 0.55, 5.0, nr=2), innen.oellicht(F[min(4, len(F) - 1)], ta, 0.45, 5.0, nr=3)]
        return self._innenbild(lc, N, lights, env, N)

    def frame(self, t):
        ta = A0 + t; cam = self.kamera(ta)
        aJ = pulse(ta, 1413.9, 1419.5, 0.6, 0.6); aP = pulse(ta, 1423.0, 1430.7, 0.6, 0.6); aG = 0.0;                                            # 5. Runde: Lupe 'THE STONE' entfaellt (zeigte dasselbe wie das Hauptbild)
        aK = pulse(ta, 1450.9, 1457.6, 0.7, 0.7)
        LJ = self.lupe_joseph(ta, t) if aJ > 0 else None; LP = self.saalbild(ta) if aP > 0 else None; LG = self.lupe_grab(ta, t) if aG > 0 else None; LK = self.zimmerbild(ta) if aK > 0 else None
        aS = pulse(ta, 1402.2, 1408.6, 0.5, 0.5); LS = self.lupe_lanze(ta, t) if aS > 0 else None
        arr = self.bild_haupt(cam, ta, t); o = Overlay(cam); self.schrift(o, cam, ta, (LJ, aJ), (LP, aP), (LG, aG), (LK, aK))
        if LS is not None: KG.lupe(o, LS, (1470, 500), 245, cam.px((self.lz_ziel[0], self.lz_ziel[1], self.lz_ziel[2] + 1.3)), 1.0, RED, "THE SPEAR", "John 19:33–34  ·  he is already dead", seite="u", ein=aS)
        tag = 5 if ta < 1447.6 else 6 if ta < 1460.2 else 7
        zus = "3 PM" if ta < 1421.0 else "4 PM" if ta < 1434.0 else "5 PM" if ta < 1445.3 else "6 PM  ·  SUNSET" if ta < 1449.6 else "SABBATH" if ta < 1460.2 else "BEFORE DAWN"
        KG.uhr(o, tag, 1.0, zusatz=zus)
        im = Image.fromarray(arr).convert("RGBA")
        if o.used: im.alpha_composite(o.im)
        return np.asarray(im.convert("RGB"))                                       # KEINE Blende: k18 endet auf K_18_19, k20 beginnt auf K_19_20

    # -------------------------------------------------------------------------------------------- Schrift
    def stunden(self, o, ta):
        """9 Uhr bis 18 Uhr: sechs Stunden am Kreuz, drei bleiben bis Sonnenuntergang."""
        al = pulse(ta, 1401.9, 1413.0, 0.5, 0.6)
        if al <= 0: return
        x0, x1, y = 120, 760, 930; o.plate((70, 842, 810, 990), 0.88 * al); X = lambda h: x0 + (x1 - x0) * (h - 9) / 9.0
        o.line([(x0, y), (x1, y)], TEXT_DIM, 1.5, 0.6 * al)
        for h in range(9, 19): o.line([(X(h), y - (7 if h % 3 == 0 else 4)), (X(h), y + (7 if h % 3 == 0 else 4))], TEXT_DIM, 1.5, 0.7 * al)
        for h, s in ((9, "9 A.M."), (12, "NOON"), (15, "3 P.M."), (18, "6 P.M.")): o.text((X(h), y + 16), s, "Inter-Medium.otf", 17, TEXT_DIM, al, "m", 1.0, shadow=False)
        u = ramp(ta, 1401.9, 1403.6); o.line([(X(9), y), (X(9 + 6 * u), y)], RED, 5.0, al)
        o.text(((X(9) + X(15)) / 2, y - 62), "6 HOURS", "Inter-Bold.otf", 30, RED, al * ramp(ta, 1402.2, 1403.0), "m", 1.5, shadow=False)
        o.text(((X(9) + X(15)) / 2, y - 28), "ON THE CROSS", "Inter-Medium.otf", 16, TEXT_DIM, al * ramp(ta, 1402.2, 1403.0), "m", 1.5, shadow=False)
        v = ramp(ta, 1407.5, 1409.0)
        if v > 0:
            o.line([(X(15), y), (X(15 + 3 * v), y)], AMBER, 5.0, al)
            o.text(((X(15) + X(18)) / 2, y - 62), "3 HOURS", "Inter-Bold.otf", 30, AMBER, al * ramp(ta, 1407.6, 1408.3), "m", 1.5, shadow=False)
            o.text(((X(15) + X(18)) / 2, y - 28), "UNTIL SUNSET", "Inter-Medium.otf", 16, TEXT_DIM, al * ramp(ta, 1408.3, 1409.0), "m", 1.5, shadow=False)
        o.dot((X(18), y), 7, AMBER, al * ramp(ta, 1408.6, 1409.2))

    def schrift(self, o, cam, ta, J, Pl, Gb, Kp):
        S = KG.schild; gr = self.gr; zg = self.zg; P = gr.P
        self.stunden(o, ta); KG.quelle(o, "MARK 15:25, 33–34, 42–44", pulse(ta, 1402.5, 1413.0, 0.5, 0.4))
        x, y, z, w, s, steht, sicht, mk = self.jos(ta)
        if J[0] is not None: KG.lupe(o, J[0], (1470, 500), 245, cam.px((x, y, z + 1.3)), 1.0, AMBER, "JOSEPH OF ARIMATHEA", "Mark 15:43", seite="u", ein=J[1])
        KG.tafel(o, "≈ 350 M", "route assumed", pulse(ta, 1420.2, 1423.4, 0.4, 0.5), breite=520)
        S(o, (-436, -160, self.h(-436, -160) + 12), "GENNATH GATE", pulse(ta, 1420.8, 1423.6, 0.4, 0.5), dx=120, dy=-70, size=24, dot=False)
        if Pl[0] is not None:
            KG.lupe(o, Pl[0], (540, 440), 240, cam.px((self.PT[0], self.PT[1], self.zp + 6.0)), 1.0, RED, "BEFORE PILATE", "Mark 15:43–45", seite="u", ein=Pl[1])
        pm = KG.bogen((*self.RF.P(-3.5, 0.5), self.zf + 1.0), (*P(1.5, -0.8), zg + 1.0), 3.0, 3)[1]
        S(o, pm, "≈ 45 M", pulse(ta, 1433.4, 1437.2, 0.4, 0.5), dx=-40, dy=-110, size=28, fill=AMBER, sub="from the rock of the crosses", dot=False)
        S(o, (*P(14.0, 6.0), self.h(*P(14.0, 6.0)) + 0.6), "THE GARDEN", pulse(ta, 1434.3, 1436.9, 0.4, 0.4), dx=150, dy=-150, size=26, sub="John 19:41", dot=False)
        S(o, (*P(0.2, 0.0), zg + 1.9), "A NEW TOMB", pulse(ta, 1437.2, 1439.6, 0.4, 0.4), dx=-230, dy=-120, size=28, fill=AMBER)
        q = self.sitz[0]; S(o, ((q[0] + self.sitz[1][0]) / 2, (q[1] + self.sitz[1][1]) / 2, zg + 1.35), "TWO OF THE WOMEN", pulse(ta, 1443.0, 1445.4, 0.35, 0.4), dx=-300, dy=-250, size=26, fill=KG.BLAU_T,
                            sub="Mary Magdalene and Mary the mother of Joses  ·  Mark 15:47", dot=False)
        # Kaiphas: Bilanz
        kh = stadt.KAIPHAS_SAAL; pk = (kh[0], kh[1], kh[2] + 8.0)
        if Kp[0] is not None: KG.lupe(o, Kp[0], (460, 470), 225, cam.px(pk), 1.0, AMBER, "CAIAPHAS", "site assumed", seite="u", ein=Kp[1])
        for i, (t0, s_) in enumerate(((1452.5, "NO REVOLT"), (1453.6, "NO LEGIONS"))):
            al = pulse(ta, t0, 1457.4, 0.3, 0.5)
            if al > 0:
                xq, yq = 1180, 380 + 84 * i; o.plate((xq, yq, xq + 420, yq + 66), 0.9 * al); o.text((xq + 70, yq + 15), s_, "Inter-Bold.otf", 32, TEXT, al, "l", 1.5, shadow=False)
                o.line([(xq + 24, yq + 34), (xq + 36, yq + 46), (xq + 54, yq + 20)], AMBER, 4.0, al)
        aq = pulse(ta, 1457.8, 1461.8, 0.35, 0.6)
        if aq > 0:
            xq, yq, w_, h_ = 96, 800, 900, 92; o.plate((xq, yq, xq + w_, yq + h_), 0.9 * aq)
            o.text((xq + 28, yq + 16), "“ONE MAN … AND NOT THE WHOLE NATION”", "Inter-Bold.otf", 34, TEXT, aq, "l", 1.5, shadow=False); o.text((xq + 30, yq + 62), "JOHN 11:50", "Inter-Medium.otf", 16, TEXT_DIM, aq, "l", 2.0, shadow=False)
        KG.tafel(o, "PASSOVER, AROUND AD 30", None, pulse(ta, 1462.1, 1464.45, 0.4, 0.5), breite=520)
        KG.quelle(o, "MARK 15:42–47  ·  JOHN 19:38–42", pulse(ta, 1431.5, 1445.0, 0.5, 0.4))


if __name__ == "__main__": run(Szene())
