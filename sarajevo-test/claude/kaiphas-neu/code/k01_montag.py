"""k01 – Montagmorgen im Tempel (0:00–1:25,3). Runde 5: Aegypten-Linien ab Kairo, Text ausgeduennt, Schluss hebt den Blick nach Osten
in den Morgenhimmel (K_01_02, Uebergabe an die Zeitreise von k02). Drehbuch Nr. 1–5: Totale, Kaiphas, Soldaten auf den Daechern, das Gewand in der Antonia,
dreimal Rom, Passah (Karte Aegypten), 100 000 unter den Soldaten.
python3 code/k01_montag.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Renderer, Cam, Overlay, Geo, run, ramp, pulse, campath, ease, ROOT, AMBER, RED, TEXT, TEXT_DIM, QS, W, H
import stadt
from stadt import HOF, ELLE, TA, NW, NO, SW, SO, Rahmen, kante, kisten, oktaeder
import k_gemein as KG

A0, A1 = 0.0, 85.3          # Zeiten aus der TONSPUR gemessen (Wortzeiten); das Transkript laeuft ab 0:36 rund 2 s nach
# Schluss (Runde 5): Die Kamera steht ab 74,5 s westlich ueber dem Hof und blickt nach Osten; ab 81,6 s hebt sie den Blick ueber Tempel und
# Oelberg in den Morgenhimmel. Letztes Bild = K_01_02 (Schluesselbild wie bei Cam: Ziel, Abstand, az, el, fov), Morgenlicht der Vorgabe
# (KG.licht "morgen", Sonne az 84 / 25 Grad hoch), Sonnenscheibe an (himmel_=True), dk = vk = 1, Soldaten nicht mehr rot, kein Schild.
# k02 beginnt genau so: W.bild(drei.Cam(K_01_02[:3], *K_01_02[3:]), t, himmel_=True) mit der Szenenzeit von k01 (85,3) fuer Menge und Rauch.
AUGE_01_02 = (-330.0, -40.0, 170.0)
K_01_02 = KG.blick(AUGE_01_02, 86.0, -8.0, 300.0, 36.0)       # (nur noch Bezugswert; die Kamera kommt aus cam_01_02)
SONNE_01_02 = (84.0, 25.0)
# Runde 6 (Nachbesserung): der Schwenk in den Himmel laeuft als EINE Kurve ueber die Szenengrenze (83,9 -> SW1, k02 zeichnet ihn zu Ende);
# Kamera und Licht kommen fuer beide Szenen aus diesen zwei Funktionen. Spitze ca. 14 Grad/s.
SW0, SW1, LI1 = 83.9, 87.0, 86.0
ZIEL_02 = (40.0, -18.0, 44.0, 436.0, 308.4, 36.2, 36.0)     # Vogelperspektive von Suedosten in k02 (dort erstes Schluesselbild der Fahrt)
DR1 = 93.6                                                  # Ende der Drehung (in k02)
EL_OBEN = -8.0                                              # so weit hebt sich der Blick (Horizont bleibt im unteren Bildteil, der Hof ist nicht im Bild)
def _trapez(u, k):
    u = min(1.0, max(0.0, u)); return (u * u / (2 * k) if u < k else (k / 2 + (u - k)) if u < 1 - k else (1 - k) - (1 - u) ** 2 / (2 * k)) / (1 - k)
def cam_01_02(ta, ziel=None):
    """Schlusskamera von k01 (ab 74 s) und – Runde 7 – die Drehung AN EINEM STUECK bis DR1 in k02 (kein Schnitt, keine Ueberblendung):
    ab SW0 hebt sich der Blick (bis EL_OBEN) und dreht zugleich von Osten ueber Norden nach Nordwesten; das Auge umrundet den Tempel von
    Westen ueber Sueden nach Suedosten. Ab SW1 senkt sich der Blick in den Hof; bei DR1 steht die Kamera genau auf `ziel` (k02 uebergibt seine
    mitlaufende Fahrt; Vorgabe ZIEL_02 – bis 90,7 s dasselbe)."""
    e0 = np.array((-345.0, -52.0, 160.0)); w = ramp(ta, 74.0, SW1); ey = e0 + (np.array(AUGE_01_02) - e0) * w
    u = min(1.0, max(0.0, (ta - SW0) / (SW1 - SW0))); k = 0.25; v = (u * u / (2 * k) if u < k else (k / 2 + (u - k)) if u < 1 - k else (1 - k) - (1 - u) ** 2 / (2 * k)) / (1 - k)
    az = 84.0 + 2.0 * w; el = 20.0 - 1.0 * ramp(ta, 74.0, SW0) + (EL_OBEN - 19.0) * v
    if ta <= SW0: kb = KG.blick(ey, az, el, 300.0, 36.0); return drei.Cam(kb[:3], *kb[3:])
    z = ziel if ziel is not None else drei.Cam(ZIEL_02[:3], *ZIEL_02[3:])
    va = _trapez((ta - SW0) / (DR1 - SW0), 0.10); ve = _trapez((ta - SW1) / (DR1 - 0.1 - SW1), 0.25)
    C = np.array((0.0, -40.0)); pb = ey[:2] - C; pz = z.eye[:2] - C; wb = math.atan2(pb[0], pb[1]); wz = math.atan2(pz[0], pz[1])
    while wz > wb: wz -= 2 * math.pi
    wi = wb + (wz - wb) * va; r = np.hypot(*pb) + (np.hypot(*pz) - np.hypot(*pb)) * va
    au = (C[0] + r * math.sin(wi), C[1] + r * math.cos(wi), ey[2] + (z.eye[2] - ey[2]) * va)
    kb = KG.blick(au, az + (z.az - 360.0 - az) * va, el + (z.el - el) * ve, math.exp(math.log(300.0) + (math.log(z.dist) - math.log(300.0)) * va), 36.0)
    return drei.Cam(kb[:3], *kb[3:])
def licht_01_02(ta):
    """(dk, vk, sold) am Schluss von k01 und in den ersten 0,7 s von k02: Welt dunkel, Volk dunkel, Soldaten rot – und weich zurueck ins Morgenlicht (83,95 -> LI1)."""
    aus = ramp(ta, 83.95, LI1); return 1.0 - 0.72 * ramp(ta, 74.3, 75.6) * (1 - aus), 1.0 - 0.78 * ramp(ta, 79.7, 80.7) * (1 - aus), ramp(ta, 79.9, 80.9) * (1 - aus)
KAIPHAS_AB = 39.6
LUPE3 = (float(os.environ.get("L3X", 560)), float(os.environ.get("L3Y", 600)), float(os.environ.get("L3R", 215)))     # Lupe in die Antonia: Mitte, Radius
ROT = (1.0, 0.33, 0.27); BERN = (1.0, 0.72, 0.27)

class Gewandkammer:
    """8. Runde, Lupe 0:44–0:49 ("they're locked away in the Roman fortress"): Blick IN die Antonia – eine steinerne Kammer, in der der Ornat des
    Hohepriesters verwahrt wird. Josephus, Ant. 18,90–95 (vgl. 15,403–408; 20,6–14): Das Gewand lag in der Burg in einer steinernen Kammer unter dem
    SIEGEL der Priester und der Schatzmeister; der Befehlshaber der Besatzung zuendete dort taeglich die Lampe an. Sieben Tage vor einem Fest wurde
    es den Priestern uebergeben, nach dem Fest zurueckgebracht.
    Im Bild: Wandkammer hinter einem Gitter aus Holzstaeben mit Querriegel und Siegel, davor ein Soldat der Besatzung, eine brennende Lampe.
    ANNAHMEN (quellen/annahmen-modell.md, 8. Runde): Form und Lage der Kammer, Gitter statt geschlossener Tuer (damit man das Gewand sieht), Gestell,
    Aussehen des Siegels, der Posten IM Raum. Der Ornat nach Ex 28 / Josephus, Ant. 3,159–178: blaues Obergewand mit goldenen Gloeckchen und
    Granataepfeln am Saum, Ephod, Brustschild mit zwoelf Steinen, Kopfbund mit goldenem Stirnblatt – vereinfacht (Holzspielzeug-Stil).
    Eigenes Modell hoch ueber der Stadt (wie k03.Zuhause): g = Gewandkammer(W); im = g.bild(ta)  – VOR W.bild aufrufen."""
    O = (0.0, 0.0, 3000.0); RW, RD, RH = 4.6, 3.4, 3.0; NX, NB, NH, NT = 2.55, 1.50, 2.30, 0.85      # Kammer: Mitte, Breite, Hoehe, Tiefe hinter der Mauer
    def __init__(self, W):
        import innen as I
        self.W = W; R = self.R = W.R; RW, RD, RH = self.RW, self.RD, self.RH; NX, NB, NH, NT = self.NX, self.NB, self.NH, self.NT; st = (0.56, 0.53, 0.48)
        g = I.raum(RW, RD, RH, wand=st, boden=(0.44, 0.41, 0.37), offen=("s", "e"), tuer=("n", NX, NB, NH), blatt=False, nischen=[("n", 4.05, 0.42, 1.30, 1.72)], decke="balken", platte=0.7)
        y0 = RD + 0.38; dk = tuple(c * 0.62 for c in st)                                                                  # die Wandkammer hinter der Oeffnung: Rueckwand, Seiten, Decke, Boden
        I._kasten(g, (NX - NB / 2 - 0.30, y0 + NT, -0.02), (NX + NB / 2 + 0.30, y0 + NT + 0.30, NH + 0.45), dk)
        for sg in (-1, 1): I._kasten(g, (NX + sg * (NB / 2 + 0.01), y0 + 0.002, -0.02), (NX + sg * (NB / 2 + 0.30), y0 + NT, NH + 0.45), dk)
        I._kasten(g, (NX - NB / 2 - 0.30, y0 + 0.002, NH + 0.19), (NX + NB / 2 + 0.30, y0 + NT, NH + 0.45), dk); I._kasten(g, (NX - NB / 2, y0 + 0.002, -0.02), (NX + NB / 2, y0 + NT, 0.012), tuple(c * 0.8 for c in st))
        I.put(g, self.ornat(), NX, y0 + 0.40, 0.012)
        nl = I.oellampe(); n0 = g.nischen[0]; I.put(g, nl, n0[0], n0[1], n0[2], -math.pi / 2); self.l_n = (n0[0], n0[1] - 0.08, n0[2] + 0.06)                # die Lampe, die taeglich angezuendet wird (Josephus)
        ls = I.lampenstaender(1.30); I.put(g, ls, 4.0, 1.55); self.l_s = (4.0 + ls.flamme[0], 1.55, ls.flamme[2])
        I.put(g, I.crate(1.0, 0.5, 0.46, (0.36, 0.26, 0.16)), 0.50, 1.6, 0, math.pi / 2)                                                                      # Truhe an der Westwand (frei)
        self.m_raum = R.mesh(g)
        gg = Geo(); H_ = (0.40, 0.29, 0.18); yg = RD - 0.035                                                                                                  # Gitter in der Oeffnung: Staebe, Rahmen, Querriegel, Siegel
        for x in np.linspace(NX - NB / 2 + 0.07, NX + NB / 2 - 0.07, 9): I.rbox(gg, (x - 0.019, yg - 0.019, 0.03), (x + 0.019, yg + 0.019, NH - 0.02), tuple(c * (0.92 + 0.14 * ((int(x * 97) % 3) / 2)) for c in H_), 0.006)
        for z in (0.16, NH - 0.16): I.rbox(gg, (NX - NB / 2 + 0.01, yg - 0.032, z - 0.05), (NX + NB / 2 - 0.01, yg + 0.032, z + 0.05), tuple(c * 0.8 for c in H_), 0.008)
        I.rbox(gg, (NX - NB / 2 - 0.16, yg - 0.075, 1.12), (NX + NB / 2 + 0.16, yg - 0.030, 1.24), (0.30, 0.21, 0.13), 0.010)                                  # Querriegel vor dem Gitter
        for sg in (-1, 1): I.rbox(gg, (NX + sg * (NB / 2 + 0.10) - 0.05, yg - 0.11, 1.08), (NX + sg * (NB / 2 + 0.10) + 0.05, yg + 0.02, 1.28), (0.24, 0.22, 0.21), 0.008)     # eiserne Krampen in der Mauer
        I.limb(gg, (NX - 0.10, yg - 0.085, 1.24), (NX - 0.02, yg - 0.085, 1.02), 0.008, 0.008, (0.74, 0.66, 0.48), 6); I.limb(gg, (NX + 0.10, yg - 0.085, 1.24), (NX + 0.02, yg - 0.085, 1.02), 0.008, 0.008, (0.74, 0.66, 0.48), 6)   # Siegelschnur
        I.add(gg, Geo().sphere((0, 0, 0), 1.0, (0.80, 0.66, 0.46), 0.15, 14, 8), I.tr(NX, yg - 0.095, 0.99) @ I.sc(0.062, 0.020, 0.062))                       # Siegel (Tonklumpen; es ist das Siegel der Priester, nicht Roms – daher nicht rot)
        self.m_gitter = R.mesh(gg)
        self.m_sold = [R.mesh(KG.soldat_figur(turn=tn, nod=0.03)) for tn in np.linspace(-0.45, 0.45, 13)]; self.sp = (1.25, 2.72, -math.pi / 2 + 0.22)        # der Posten: steht neben der Kammer, der Kopf wandert langsam

    @staticmethod
    def ornat():
        """Der Ornat auf einem Holzgestell (Vorderseite nach -y)."""
        import innen as I
        g = Geo(); holz = (0.42, 0.31, 0.20); lein = (0.93, 0.91, 0.84); blau = (0.20, 0.24, 0.56); gold = (0.92, 0.72, 0.26); fl = I.sc(1.0, 0.56, 1.0)
        I.limb(g, (0, 0, 0.0), (0, 0, 1.70), 0.030, 0.026, holz, 8); I.rbox(g, (-0.34, -0.04, 0.0), (0.34, 0.04, 0.06), holz, 0.01); I.rbox(g, (-0.04, -0.30, 0.0), (0.04, 0.30, 0.055), holz, 0.01)
        I.limb(g, (-0.27, 0, 1.50), (0.27, 0, 1.50), 0.028, 0.028, holz, 8)                                                                                    # Querholz (Schultern)
        I.add(g, Geo().revolve([(0.335, 0.16), (0.30, 0.60), (0.26, 1.20), (0.25, 1.46), (0.10, 1.535)], 28, lein), fl)                                         # Leibrock aus Leinen (schaut unten und an den Aermeln hervor)
        for sg in (-1, 1): I.limb(g, (sg * 0.20, 0, 1.49), (sg * 0.50, 0.0, 1.02), 0.085, 0.070, lein, 12)
        I.add(g, Geo().revolve([(0.36, 0.40), (0.325, 0.80), (0.285, 1.22), (0.27, 1.47), (0.11, 1.545)], 28, blau), fl)                                        # Obergewand, ganz in Blau (Ex 28,31)
        for k in range(18):                                                                                                                                     # Saum: goldene Gloeckchen und Granataepfel im Wechsel (Ex 28,33-34)
            a = 2 * math.pi * k / 18; x, y = 0.365 * math.cos(a), 0.365 * 0.56 * math.sin(a)
            if k % 2 == 0: g.sphere((x, y, 0.375), 0.024, gold, 0.5, 8, 6)
            else: g.sphere((x, y, 0.372), 0.027, ((0.46, 0.16, 0.42), (0.66, 0.14, 0.14), (0.22, 0.26, 0.58))[(k // 2) % 3], 0.0, 8, 6)
        yv = -0.172                                                                                                                                             # Ephod: Schurz vorn (Gold mit blauen, purpurnen, karmesinroten Streifen), Schulterstuecke, Guertel
        I.rbox(g, (-0.20, yv - 0.022, 0.78), (0.20, yv, 1.40), (0.80, 0.63, 0.26), 0.010)
        for i, z in enumerate(np.arange(0.83, 1.00, 0.045)): I.rbox(g, (-0.195, yv - 0.027, z), (0.195, yv - 0.018, z + 0.022), ((0.22, 0.26, 0.58), (0.46, 0.16, 0.42), (0.66, 0.14, 0.14), (0.22, 0.26, 0.58))[i % 4], 0.004)
        for sg in (-1, 1): I.limb(g, (sg * 0.15, yv - 0.012, 1.38), (sg * 0.17, 0.0, 1.555), 0.045, 0.045, (0.80, 0.63, 0.26), 8); g.sphere((sg * 0.17, -0.02, 1.575), 0.034, (0.16, 0.14, 0.13), 0.0, 10, 6)   # Schulterstuecke mit den Onyxsteinen
        I.rbox(g, (-0.25, yv - 0.034, 1.00), (0.25, yv - 0.012, 1.06), (0.46, 0.16, 0.42), 0.008)
        I.rbox(g, (-0.115, yv - 0.046, 1.10), (0.115, yv - 0.024, 1.33), gold, 0.008)                                                                           # Brustschild mit zwoelf Steinen (Ex 28,15-21): vier Reihen zu drei
        ST = [(0.72, 0.12, 0.10), (0.86, 0.70, 0.16), (0.14, 0.52, 0.30), (0.10, 0.44, 0.46), (0.16, 0.22, 0.62), (0.90, 0.90, 0.92), (0.80, 0.42, 0.12), (0.50, 0.50, 0.56), (0.48, 0.20, 0.56), (0.36, 0.62, 0.52), (0.12, 0.12, 0.14), (0.30, 0.50, 0.26)]
        for k, c in enumerate(ST): I.add(g, Geo().sphere((0, 0, 0), 1.0, c, 0.35, 8, 6), I.tr(-0.068 + 0.068 * (k % 3), yv - 0.050, 1.300 - 0.058 * (k // 3)) @ I.sc(0.022, 0.012, 0.019))
        I.add(g, Geo().sphere((0, 0, 0), 1.0, lein, 0.0, 16, 10), I.tr(0, 0, 1.80) @ I.sc(0.155, 0.150, 0.125)); I.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c * 0.93 for c in lein), 0.0, 16, 8), I.tr(0, 0, 1.73) @ I.sc(0.165, 0.160, 0.060))   # Kopfbund
        I.rbox(g, (-0.075, -0.170, 1.770), (0.075, -0.150, 1.815), gold, 0.006); I.rbox(g, (-0.150, -0.156, 1.786), (0.150, -0.146, 1.800), (0.22, 0.26, 0.58), 0.003)                                              # goldenes Stirnblatt an blauer Schnur (Ex 28,36-37)
        return g

    def bild(self, ta, u=0.0):
        """Quadratisches Lupenbild; u = 0..1: die Kamera rueckt in der Zeit der Lupe ein wenig naeher (kein Stillstand, kein Schwenk)."""
        import innen as I
        R = self.R; O = self.O; env, li = dict(R.env), list(R.lights); hm = dict(R.himmel) if hasattr(R, "himmel") else None; wo = lambda p: (O[0] + p[0], O[1] + p[1], O[2] + p[2])
        R.env = dict(sunDir=(0.30, -0.70, 0.65), sunCol=(0.42, 0.40, 0.40), skyCol=(0.23, 0.23, 0.25), gndCol=(0.10, 0.095, 0.09), fogCol=(0.020, 0.024, 0.036), zenith=(0.020, 0.024, 0.036), stars=0.0)
        cam = drei.Cam((O[0] + 2.45, O[1] + 2.75, O[2] + 1.22), 7.6 - 0.7 * u, 344.0 + 3.0 * u, 11.0, 30.0)
        k = int(round((0.5 + 0.5 * math.sin(0.55 * ta + 0.8)) * 12)); ms = self.m_sold[k]; Ms = I.place(O[0] + self.sp[0], O[1] + self.sp[1], O[2], self.sp[2])
        R.lights = [I.oellicht(wo(self.l_s), ta, 0.95, 7.5), I.oellicht(wo(self.l_n), ta, 0.40, 3.2, nr=1)]
        R.shadow(R.lights[0][0], [(self.m_raum, I.tr(*O)), (ms, Ms)], soft=0.06); R.begin(cam, fog=0.0, innen=True)
        R.draw(self.m_raum, M=I.tr(*O)); R.draw(self.m_gitter, M=I.tr(*O)); R.draw(ms, M=Ms)
        a = R.end(None, bloom=0.35, thr=1.0, vig=0.0); R.shadow(None); R.env, R.lights = env, li
        if hm is not None: R.himmel = hm
        h, w_ = a.shape[:2]; x0 = (w_ - h) // 2
        return Image.fromarray(a[:, x0:x0 + h].copy())


class Szene:
    name = "k01"; DUR = A1 - A0; out = "k01_montag.mp4"

    def __init__(self):
        self.W = Wt = KG.Welt(); self.R = R = Wt.R; self.S = S = Wt.S; G = S.G; T = Wt.T; self.kp = kp = Wt.kp
        self.m_kp, self.l_kp, self.m_li = Wt.m_kp, Wt.l_kp, Wt.m_li
        g = Geo(); sd = S.sold                                                                       # rote Marken ueber den Soldaten (der Reihe nach)
        for i in range(len(sd)): kisten(g, sd[i:i + 1, 0], sd[i:i + 1, 1], 0.55, 0.55, 0.0, sd[i:i + 1, 2] + 2.3, sd[i:i + 1, 2] + 3.4, (1.0, 0.25, 0.2), 7.0)
        self.m_rm = R.mesh(g); self.rm_n = len(g.data()) // len(sd)
        # Antonia: Umriss (rot) – Dachkante und Fuss
        N, Ln = kante(NW, NO); FE = HOF + 10.0; HA = FE + 40 * ELLE; self.N = N; self.HA = HA
        ek = [(-6, 0.5), (114, 0.5), (114, 45), (-6, 45)]
        self.l_ant = R.lines([np.array([[*N.P(x, y), z] for x, y in ek + ek[:1]]) for z in (HA + 0.4, HOF + 0.5)] + [np.array([[*N.P(x, y), HOF + 0.5], [*N.P(x, y), HA + 0.4]]) for x, y in ek])
        self.ant = (*N.P(54, 22), HA + 6)
        # sein Weg zur Festung: Terrasse -> um den inneren Bezirk -> Hof -> Treppe an der Nordhalle
        wp = [kp, (*T.P(168, -24), HOF + 0.5), (*T.P(170, 62), HOF + 0.5), (*T.P(60, 66), HOF + 0.5), (*N.P(70, -40), HOF + 0.5), (*N.P(30, -18), HOF + 0.5), (*N.P(30, -3), HOF + 8), (*N.P(30, 6), FE + 0.6)]
        self.wegp, _ = KG.weg(wp, 2.0); self.l_weg = R.lines(self.wegp)
        # roter Ring: Dachkanten der Hallen
        B = 30 * ELLE; HS = 25 * ELLE; rg = []
        for a_, b_ in [(NO, NW), (NW, SW), (SO, NO)]:
            Rk, L = kante(a_, b_); rg.append(np.array([[*Rk.P(x, B + 0.5), HOF + HS + 2.6] for x in (B, L - B)]))
        Rs, Ls = kante(SW, SO); rg.append(np.array([[*Rs.P(x, 38.7), HOF + 15.9] for x in (17, Ls - 17)]))
        self.l_ring = R.lines(rg)
        # dreimal Rom: Boegen Palast -> Kaiphas, Antonia -> Kaiphas; Muenzen auf der Strasse nach Westen
        pal_ = (-676.0, -300.0, float(G.h(-676, -300)) + 30); self.pal = pal_
        self.l_amt = R.lines(KG.bogen(pal_, (kp[0], kp[1], kp[2] + 3), 150)); self.l_kleid = R.lines(KG.bogen(self.ant, (kp[0], kp[1], kp[2] + 3), 90))
        P, u = KG.weg([(-610, -230), (-742, -215)] + list(stadt.WEGE_LANG[2][1:]), 4.0); self.steuer = (P, u); nm = 150      # bis zum Rand des Gelaendes (nichts endet in der Wiese)
        g = Geo(); kisten(g, 0.0, 0.0, 0.5, 0.5, 0.0, 0.0, 1.0, (1.0, 0.72, 0.27), 1.6); self.m_mz = R.mesh(g, instances=np.zeros((nm, 7), np.float32)); self.nm = nm
        self.karte = Wt.karte
        d_ = S.sold[:, :2] - np.array(kp[:2]); w_ = np.degrees(np.arctan2(d_[:, 0], d_[:, 1])); k_ = int(np.argmin(np.abs(w_ - 58) + np.hypot(d_[:, 0], d_[:, 1]) * 0.05))
        self.sold_k = k_; self.sold_lab = (float(S.sold[k_, 0]), float(S.sold[k_, 1]), float(S.sold[k_, 2]) + 2.0)       # ein Soldat im Nordosten: dort haengt das Schild im Blick des Kaiphas
        self.altar = Wt.altar; self.m_pk = Wt.m_pk
        self.gedraenge_bau()
        self.kammer = Gewandkammer(Wt)                                                                # 8. Runde: Lupe in die Antonia (das verwahrte Gewand)
        # vor Kaiphas (Osthof unter der Terrasse): beim Blick aus seinen Augen Figuren statt Kloetze, weich ueber die Entfernung der Kamera
        self.mq = (*T.P(186, -44), HOF); self.m_vorn = Wt.menge_um(self.mq, r_nah=34.0, r_frei=0.0, blick=(*T.P(120, 0), HOF), n_max=130)   # dieselbe Menge auch in der Kaiphas-Lupe (ein Netz)

    def gedraenge_bau(self):
        """Lupe 0:03 ("so packed you can barely get through"): ein Stueck des Suedhofs mit dicht stehenden Pilgern (die Kloetze dieser Stelle
        als Figuren, dazu weitere – Annahme: die Kloetze stehen fuer mehr Menschen, als einzeln gezeigt sind) und Gassen, durch die sich
        einzelne langsam schieben."""
        import innen
        Wt = self.W; R = self.R; S = self.S; Rs_, Ls_ = kante(SW, SO); p = Rs_.P(Ls_ / 2 - 30, 112.0); p = np.array([float(p[0]), float(p[1])]); self.gd = (p[0], p[1], HOF)
        tz = np.array(Wt.T.P(40, 0), float); self.gd_az = math.degrees(math.atan2(tz[0] - p[0], tz[1] - p[1])) + 14.0                    # Blick zum Tempelhaus, leicht daneben
        a = math.radians(self.gd_az); vor = np.array([math.sin(a), math.cos(a)]); quer = np.array([vor[1], -vor[0]]); DK = 11.0; ka = p - vor * DK; cf = p + vor * 8.0; RN = 22.0
        self.gd_dk = DK; self.m_gd = Wt.menge_um((cf[0], cf[1]), r_nah=RN, r_frei=0.0, n_max=0)                                           # ferne Kloetze; die nahen ersetzen wir selbst
        # Gassen (quer zum Blick, leicht gewunden): hier schieben sich die Geher durch
        xs = np.linspace(-16, 16, 65); self.gassen = []
        for d0, amp, ph in ((-1.6, 0.55, 0.3), (1.9, 0.7, 1.9), (6.0, 0.8, 4.0)):
            self.gassen.append(np.array([p + quer * x + vor * (d0 + amp * math.sin(x * 0.42 + ph)) for x in xs]))
        GA = np.concatenate(self.gassen)
        def keil(q, t0, t1, rand=1.6):                                                                                                  # im Blickkeil der Lupe, Tiefe t0..t1 m vor der Kamera
            d = (q - ka) @ vor; l = np.abs((q - ka) @ quer); return (d > t0) & (d < t1) & (l < 0.40 * d + rand)
        v = S.volk[:, :2]; dd = np.hypot(v[:, 0] - cf[0], v[:, 1] - cf[1]); V0 = v[dd <= RN]; T1 = 16.5
        r = np.random.default_rng(31); nah_ = keil(V0, 2.5, T1) & np.array([np.hypot(GA[:, 0] - q[0], GA[:, 1] - q[1]).min() > 0.5 for q in V0])
        pts0 = V0[nah_]; fernp = [q for q in V0[~keil(V0, 0.0, T1)]]
        A = np.zeros((190, 2)); k = min(len(pts0), 190); A[:k] = pts0[:k]; versuche = 0
        while k < len(A) and versuche < 40000:                                                                                         # auffuellen: dicht, aber keiner im andern (0,5 m) und keiner in der Gasse
            versuche += 1; d = r.uniform(2.5, T1); q = ka + vor * d + quer * r.uniform(-1, 1) * (0.40 * d + 1.6)
            if k and np.hypot(A[:k, 0] - q[0], A[:k, 1] - q[1]).min() < 0.50: continue
            if np.hypot(GA[:, 0] - q[0], GA[:, 1] - q[1]).min() < 0.50: continue
            A[k] = q; k += 1
        pts = A[:k]
        for _ in range(2600):                                                                                                          # dahinter: dichte Kloetze bis zu den fernen Kloetzen des Hofs
            d = r.uniform(T1, 60.0); q = ka + vor * d + quer * r.uniform(-1, 1) * (0.42 * d + 3.0)
            if np.hypot(q[0] - cf[0], q[1] - cf[1]) <= RN: fernp.append(q)
        fernp = np.array(fernp); gk = Geo(); stadt.figuren(gk, fernp[:, 0], fernp[:, 1], np.full(len(fernp), HOF), np.random.default_rng(8)); self.m_gdk = R.mesh(gk)
        F = [KG.pilger_figur(i, h=1.58 + 0.035 * i, frau=(i % 3 == 1), kind=(i == 5)) for i in range(6)] + [KG.pilger_figur(i + 1, h=1.70, frau=(i == 1), nod=0.15) for i in range(2)]
        FD = [f.data() for f in F]; del F; wt = math.atan2(vor[1], vor[0]); kk = r.integers(0, len(FD), len(pts))                 # sparsam: ein Feld, direkt gefuellt
        D = np.empty((sum(len(FD[k]) for k in kk), 10), np.float32); i0 = 0
        for q, k in zip(pts, kk):
            w = wt + r.normal(0, 1.3) if r.random() < 0.6 else r.uniform(0, 6.283); c_, s_ = math.cos(w), math.sin(w); A_ = np.array([[c_, -s_, 0], [s_, c_, 0], [0, 0, 1]], np.float32)
            d = FD[k]; n = len(d); D[i0:i0 + n, :3] = d[:, :3] @ A_.T + np.array([q[0], q[1], HOF], np.float32); D[i0:i0 + n, 3:6] = d[:, 3:6] @ A_.T; D[i0:i0 + n, 6:] = d[:, 6:]; i0 += n
        self.m_gdf = R.mesh(D); self.gd_n = len(pts); del D, FD
        self.geher = [KG.Geher(Wt, (lambda ph, i=i: KG.pilger_figur((2, 4, 0, 3)[i], h=(1.72, 1.60, 1.66, 1.74)[i], frau=(i == 1), walk=ph)), n=10, schritt=1.1) for i in range(4)]
        self.gl = []                                                                                                                   # (Gasse, Start m, Richtung, Geher, Phase)
        for gi in range(len(self.gassen)):
            for j in range(5): self.gl.append((gi, 9.0 + j * (3.4 + 0.7 * ((gi + j) % 3)) + 1.1 * gi, 1 if gi % 2 == 0 else -1, (gi + j) % 4, 1.7 * j + 0.9 * gi))

    def gedraenge_lupe(self, t, ein):
        import innen
        R = self.R; Wt = self.W; p = self.gd
        lc = KG.lupencam(p, self.gd_az - 3.0 * ein + 0.25 * t, 19.0, self.gd_dk, 1.2, 26.0)
        def extra(hell):
            hell(1.0); R.draw(self.m_gdk); hell(1.45); R.draw(self.m_gdf)
            for (gi, s0, ri, k, ph) in self.gl:
                P = self.gassen[gi]; L = 32.0
                s = s0 + 0.42 * t + 0.30 * math.sin(0.9 * t + ph)                                                                    # langsam, stockend: schieben sich durch
                s = s % L; s = s if ri > 0 else L - s; q, w = KG.auf_weg(P, s); w = w if ri > 0 else w + math.pi
                self.geher[k].draw(q[0], q[1], HOF, w, strecke=s0 + 0.42 * t + 0.30 * math.sin(0.9 * t + ph))
            hell(1.0)
        return Wt.lupenbild(lc, t, extra=extra, menge=self.m_gd, kaiphas=False)

    # ---------------------------------------------------------------------------------------------------
    def landkarte(self, o, ta):
        """Drei kurze Blicke auf die Landkarte: Pilgerwege (0:06), Rom (0:56), Aegypten (1:11). Gibt die Deckkraft zurueck."""
        J = (35.23, 31.78)
        k1 = pulse(ta, 6.2, 14.9, 0.6, 0.7); k2 = pulse(ta, 53.3, 57.2, 0.6, 0.5); k3 = pulse(ta, 69.2, 74.5, 0.6, 0.6); ka = max(k1, k2, k3)
        if ka <= 0: return 0.0
        def auf(im):
            im = im.convert("RGBA"); im.putalpha(int(255 * ka)); o.im.alpha_composite(im); o.used = True
        def ort(px, lo, la, name, a, col=TEXT, size=24, dx=14, dy=-30, anchor="l", r=5):
            q = px(lo, la); o.dot(q, r, col, a); o.text((q[0] + dx, q[1] + dy), name, "Inter-Bold.otf", size, col, a, anchor, 2.5)
        def mischen(A, B, u): return [a + (b - a) * u for a, b in zip(A, B)]
        if k1 > 0:                                                                 # Stueck fuer Stueck: das Land – Aegypten – Syrien – Rom
            V = (34.6, 31.9, 5.2); VA = (32.7, 30.3, 11.5); VB = (33.6, 33.0, 15.5); VC = (24.6, 36.3, 35.0)
            v = mischen(V, VA, ease(ramp(ta, 8.5, 9.2))); v = mischen(v, VB, ease(ramp(ta, 9.85, 10.45))); v = mischen(v, VC, ease(ramp(ta, 10.85, 11.6)))
            im, px = self.karte.bild(v[0], v[1], v[2]); auf(im)
            for i, (lo, la) in enumerate(((35.57, 32.88), (35.30, 32.70), (34.76, 32.05), (35.45, 31.86), (35.10, 31.53), (34.90, 32.50), (35.9, 32.3), (34.47, 31.5))):     # aus dem ganzen Land
                KG.strich(o, [px(lo, la), px(*J)], ramp(ta, 6.8 + 0.1 * i, 7.9 + 0.1 * i), AMBER, 2.4, k1 * 0.9)
                o.dot(px(lo, la), 3.4, AMBER, k1 * ramp(ta, 6.8 + 0.1 * i, 7.1 + 0.1 * i))
            for nm, L, t0, lab, off in (("EGYPT", [(31.25, 30.05), (32.3, 30.75), (34.2, 31.15), J], 9.1, (29.6, 28.9), (0, 0)),          # ab Kairo (Memphis/Heliopolis), Kuestenstrasse
                                        ("SYRIA", [(36.16, 36.2), (36.5, 34.6), (36.0, 33.0), J], 10.25, (37.6, 35.0), (0, 0)),
                                        ("ROME", [(12.5, 41.9), (15.2, 38.6), (16.5, 36.6), (24.5, 34.3), (33.5, 32.4), J], 11.2, (12.5, 41.9), (16, -40))):
                P = KG.glatt([px(*q) for q in L]); KG.strich(o, P, ease(ramp(ta, t0, t0 + 0.9)), AMBER, 3.0, k1, luecke=7)
                q = px(*lab); a = k1 * ramp(ta, t0 - 0.05, t0 + 0.3)
                if nm == "ROME": o.dot(q, 5.5, AMBER, a)
                if nm == "EGYPT": o.dot(tuple(P[0]), 5.0, AMBER, a)
                o.text((q[0] + off[0], q[1] + off[1]), nm, "Inter-Bold.otf", 30, TEXT, a, "l" if nm == "ROME" else "m", 6.0)
            ort(px, *J, "JERUSALEM", k1, AMBER, 26, r=6)
            o.text((96, 1000), "TODAY'S COASTLINES  ·  ROUTES SCHEMATIC", "Inter-Medium.otf", 16, TEXT_DIM, k1 * 0.9, "l", 1.5)
        elif k2 > 0:                                                               # "... belongs to Rome": die Linie ist unten, wenn er "Rome" sagt (56,0)
            im, px = self.karte.bild(24.4, 36.6, 35.0 - 1.0 * ramp(ta, 53.3, 57.2)); auf(im)
            P = KG.glatt([px(*q) for q in [(12.5, 41.9), (15.2, 38.6), (16.5, 36.6), (24.5, 34.3), (33.5, 32.4), J]])
            a = k2 * ramp(ta, 53.7, 54.1); q = px(*J); o.dot(q, 7, TEXT, a); o.text((q[0] - 18, q[1] + 16), "JUDAEA", "Inter-Bold.otf", 34, TEXT, a, "r", 4.0)
            KG.strich(o, P, ease(ramp(ta, 54.4, 55.9)), RED, 4.0, k2)
            gr = 40 + 8 * pulse(ta, 55.9, 56.9, 0.15, 0.5); ort(px, 12.5, 41.9, "ROME", k2 * ramp(ta, 54.2, 54.5), RED, gr, dx=18, dy=-54, r=8)
            a = k2 * ramp(ta, 55.9, 56.2); o.dot(q, 7, RED, a); o.text((q[0] - 18, q[1] + 60), "ROMAN PROVINCE SINCE AD 6", "Inter-Bold.otf", 20, RED, a, "r", 2.0)
            o.text((96, 1000), "TODAY'S COASTLINES", "Inter-Medium.otf", 16, TEXT_DIM, k2 * 0.9, "l", 1.5)
        else:                                                                      # "... freed the Jews from slavery in Egypt" (Egypt 73,5)
            im, px = self.karte.bild(33.0, 30.75, 12.8 - 0.6 * ramp(ta, 69.2, 74.5)); auf(im)                 # Runde 6: weiter heraus und nach Norden – Kairo und Jerusalem frei, nichts unter der Wochenuhr
            q = px(30.2, 28.9); o.text(q, "EGYPT", "Inter-Bold.otf", 46, TEXT, k3 * ramp(ta, 69.8, 70.3), "m", 10.0)
            P = KG.glatt([px(*q) for q in [(31.25, 30.05), (32.6, 29.95), (34.3, 30.1), (35.3, 30.9), J]])                     # ab Kairo (Runde 5)
            KG.strich(o, P, ease(ramp(ta, 71.3, 73.4)), AMBER, 3.5, k3, luecke=8); o.dot(tuple(P[0]), 6, AMBER, k3 * ramp(ta, 70.6, 71.0))
            ort(px, *J, "JERUSALEM", k3 * ramp(ta, 73.2, 73.6), AMBER, 28, r=7)
        return ka

    def kamera(self, ta):
        kp = self.kp; kz = (kp[0], kp[1], kp[2] + 2); au = (kp[0], kp[1], kp[2] + 1.72); K0 = (-40, -60, 40, 1250, 316, 12, 32)
        if ta < 10.0: return campath([(0.0, K0), (14.0, (-20, -50, 42, 700, 312, 16, 33))], ta)           # Einstieg; ab 6,2 liegt die Landkarte darueber
        if ta < 36.4:                                                                                      # EINE Fahrt: Einstiegsbild – schnell nach vorn – im Bogen um ihn – in seine Augen – Blick ueber die Daecher – hinauf
            return KG.fahrt([(10.0, K0), (14.7, K0), (18.2, (*kz, 330, 292, 31, 34)), (21.2, (*kz, 170, 215, 33, 36)), (24.2, (*kz, 80, 128, 42, 36)),
                             (25.8, KG.blick((au[0], au[1], au[2] + 12), 112, 14, fov=38)), (27.1, KG.blick(au, 104, -19, fov=40)),
                             (29.6, KG.blick(au, 82, -21, fov=40)), (32.2, KG.blick(au, 58, -19, fov=40)), (34.8, KG.blick(au, 44, -15, fov=39)), (36.4, KG.blick(au, 38, -10, fov=38)), (38.0, KG.blick(au, 36, -8, fov=38))], ta)
        if ta < 45.0:                                                                                      # aus seinen Augen hinauf in die Uebersicht (gerade Bahn nach Suedosten, ueber die Osthalle)
            E1 = drei.Cam((38, 112, 48), 560, -46, 36, 36); u = ease(ramp(ta, 36.4, 45.0)); u = u * u * (3 - 2 * u) if False else u
            ey = np.array(au) + (E1.eye - np.array(au)) * (u ** 1.6); az = 38 + (-46 - 38) * ease(ramp(ta, 37.6, 42.6)); el = -10 + (36 + 10) * ease(ramp(ta, 36.6, 44.0))
            d = 20 + 540 * u ** 1.6; return drei.Cam(KG.blick(ey, az, el, d)[:3], d, az, el, 38 - 2 * u)
        if ta < 55.3: return campath([(45.0, (38, 112, 48, 560, -46, 36, 36)), (55.3, (38, 118, 48, 590, -43, 37, 36))], ta)
        if ta < 71.8: return campath([(55.3, (-250, -150, 40, 1750, 346, 40, 34)), (64.0, (-235, -140, 40, 1650, 349, 40, 34)), (71.8, (-150, -95, 40, 1250, 351, 37, 34))], ta)
        # Schluss (Runde 5): von Westen ueber den vollen Hof nach Osten; Runde 6: bis 83,9 bleibt der Blick auf den Soldaten ("right above their heads"), dann hebt er sich ruhig in den Morgenhimmel – der Schwenk endet erst in k02 (cam_01_02)
        return cam_01_02(ta)

    def frame(self, t):
        R = self.R; S = self.S; Wt = self.W; ta = A0 + t; kp = self.kp; P = R.prog
        cam = self.kamera(ta)
        # Schluss: erst alles dunkler ausser den Menschen (100 000), dann alles dunkel ausser den Soldaten
        dk, vk, hs = licht_01_02(ta); aus = ramp(ta, 84.5, 85.25)                                        # Licht laeuft in k02 weiter zurueck ins Morgenlicht; Glut und Ring (nur k01) sind vor der Grenze aus
        hell = max(pulse(ta, 31.4, 35.6, 0.4, 0.8), hs)                                                  # Soldaten: immer da, rot wenn von ihnen die Rede ist
        # Lupen (wie im Sarajevo-Film): Kaiphas, als er vorgestellt wird; ein Soldat, als von den Bewaffneten die Rede ist
        aL1 = pulse(ta, 19.4, 24.9, 0.7, 0.7); aL2 = pulse(ta, 31.7, 36.3, 0.7, 0.6); L1 = L2 = L0 = None
        aL0 = pulse(ta, 3.3, 6.7, 0.7, 0.5)                                                              # "the court is so packed you can barely get through" 3,6-6,2
        if aL0 > 0: L0 = self.gedraenge_lupe(t, aL0)
        aL3 = pulse(ta, 43.75, 49.25, 0.7, 0.55); L3 = None                                             # 8. Runde: "they're locked away in the Roman fortress" 43,7 … bis er es holt (49,1)
        if aL3 > 0: L3 = self.kammer.bild(ta, ramp(ta, 43.75, 49.25))
        if aL1 > 0: L1 = Wt.kaiphas_lupe(t, seite=150 - 14 * ramp(ta, 19.0, 24.9), menge=self.m_vorn)
        if aL2 > 0:
            sd = S.sold[self.sold_k]; d_ = sd[:2] - np.array(kp[:2]) * 0.25; az_ = math.degrees(math.atan2(d_[0], d_[1]))
            L2 = Wt.lupenbild(KG.lupencam(sd, az_ + 24 - 6 * ramp(ta, 31.9, 36.3), -4.0, 6.4, 1.15), t, sold=0.25, nah=Wt.soldaten_nah(self.sold_k), ohne_klotz=True)
        na = KG.nah_anteil(cam, self.mq, 75.0, 170.0) if 20.0 < ta < 42.0 else 0.0
        if 25.6 < ta < 42.0: na = max(na, 1.0 - ramp(ta, 39.9, 42.0))      # Runde 5: beim Aufsteigen bleiben die Figuren Figuren (bei 37-38 s wuchs links ein Klotz ins Bild); Wechsel erst aus > 150 m                       # aus seinen Augen: die Menge vor ihm als Figuren (weich ueber die Entfernung)
        hg = Wt.hofgang
        if na > 0:                                                                                       # Hofgaenger (Kloetze), die den Rand der Figuren-Zone kreuzen, sprangen ins Bild (37-38 s links):
            mz = self.m_vorn[2]                                                                          # am Rand ueber 4 m weich schrumpfen lassen
            def hofgang_weich(t_):
                H_ = hg(t_); d_ = np.hypot(H_[:, 0] - mz[0], H_[:, 1] - mz[1]); H_[:, 3] *= np.clip((d_ - (mz[2] + 2.0)) / 4.0, 0.0, 1.0) * na + (1 - na); return H_
            Wt.hofgang = hofgang_weich
        try:
            hell_ = Wt.bild(cam, t, dk=dk, vk=vk, sold=hell, menge=self.m_vorn if na > 0 else None, menge_a=na, kaiphas=not (25.6 < ta < KAIPHAS_AB),
                            himmel_=True if ta >= 71.8 else None)      # Kaiphas: beim Blick aus seinen Augen und beim Aufsteigen nicht zeichnen (tauchte bei 36,6 links auf)
        finally:
            if "hofgang" in Wt.__dict__: del Wt.hofgang
        if hell * (1 - aus) > 0 and ta > 60: hell_(max(dk, hell)); R.draw(self.m_rm, emis=hell * (1 - aus), alpha=min(1.0, hell * (1 - aus)))
        hell_(dk)
        a = pulse(ta, 16.4, 25.2, 0.8, 0.8); R.line(self.l_kp, BERN, 2.6, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 46.5, 53.6, 0.8, 0.6), pulse(ta, 57.0, 64.5, 0.6, 0.8)) * 0.9; R.line(self.l_kp, BERN, 3.0, a, emis=2.2, depth="vorn", vor=0.02)
        a = max(pulse(ta, 43.7, 53.6, 0.8, 0.6), pulse(ta, 61.0, 64.5, 0.5, 0.8)); R.line(self.l_ant, ROT, 2.6, a, emis=2.4, depth="vorn", vor=0.01)
        # Das Gewand (Bernstein-Marke) liegt in der Festung; "he has to go and collect them" 49,1-50,6: es wandert zu ihm und bleibt;
        # "he hands them back" 52,0-52,9: es wandert zurueck in die Festung und ist wieder unter Verschluss (Umriss blitzt rot).
        a = pulse(ta, 43.9, 53.6, 0.5, 0.5); self.gw = None
        if a > 0:
            u = 1.0 - ease(ramp(ta, 49.2, 50.6)) + ease(ramp(ta, 52.0, 52.9)); R.line(self.l_weg, BERN, 2.2, a * 0.6, emis=1.6, depth="vorn", vor=0.01)
            q = self.wegp[int(round(u * (len(self.wegp) - 1)))]; self.gw = (q[0], q[1], q[2] + 3.0); Wt.marke((q[0], q[1], q[2] + 0.5), 6.0, (1.0, 0.72, 0.27), emis=a)
        a = pulse(ta, 52.8, 53.6, 0.15, 0.5); R.line(self.l_ant, ROT, 5.0, a, emis=3.0, depth="vorn", vor=0.01)
        a = ramp(ta, 80.0, 81.2) * (1 - aus); R.line(self.l_ring, ROT, 3.0, a * 0.9, emis=2.4, depth="vorn", vor=0.01)
        # dreimal Rom: "Rome takes the taxes" 57,2 · "Rome decides who gets to be high priest" 58,7 · "and Rome decides when he's allowed to get dressed" 61,1
        a = pulse(ta, 57.2, 64.6, 0.3, 0.8)
        if a > 0:
            Pm, u = self.steuer; s_ = (np.arange(self.nm) * (u[-1] / self.nm) + 22.0 * (ta - 57.2)) % u[-1]; x = np.interp(s_, u, Pm[:, 0]); y = np.interp(s_, u, Pm[:, 1])
            sc = 5.0 * a * np.clip(s_ / 40, 0, 1) * np.clip((u[-1] - s_) / 200, 0, 1) * (s_ < 60 + 420 * (ta - 57.2))
            R.draw(R.instances(self.m_mz, np.concatenate([np.stack([x, y, S.G.h(x, y) + 4, sc], 1), np.ones((self.nm, 3))], 1)))
        R.line(self.l_amt, ROT, 3.0, pulse(ta, 58.7, 64.6, 0.3, 0.8), emis=2.4, to=ramp(ta, 58.7, 59.8), depth="vorn", vor=0.01)
        R.line(self.l_kleid, ROT, 3.0, pulse(ta, 61.1, 64.6, 0.3, 0.8), emis=2.4, to=ramp(ta, 61.3, 62.4), depth="vorn", vor=0.01)
        a = ramp(ta, 74.5, 76.0) * (1 - ramp(ta, 79.7, 80.5))
        if a > 0: hell_(1.0); R.draw(self.m_li, emis=a)
        hell_(dk); Wt.schluss(cam, t)

        o = Overlay(cam); G = S.G; hz = lambda p, dz=0: (p[0], p[1], float(G.h(p[0], p[1])) + dz)
        o.text((96, 930), "JERUSALEM", "Inter-Bold.otf", 44, TEXT, pulse(ta, 0.9, 6.2, 0.6, 0.5), "l", 6.0)
        o.text((98, 986), "MONDAY MORNING  ·  PASSOVER WEEK, AROUND AD 30", "Inter-Medium.otf", 20, TEXT, pulse(ta, 1.3, 6.2, 0.6, 0.5), "l", 2.0)
        o.tag((15, 0, 100), "THE TEMPLE", pulse(ta, 1.8, 6.2, 0.5, 0.5), dx=-90, dy=-110, size=26)
        kk = (kp[0], kp[1], kp[2] + 2.0)
        if L0 is not None: KG.lupe(o, L0, (470, 560), 205, o.cam.px((self.gd[0], self.gd[1], HOF + 1.0)), 1.0, AMBER, "THE OUTER COURT", None, seite="u", ein=aL0)
        if L1 is not None:                                                                                 # die Lupe steht NEBEN ihm (folgt dem Anker), nie auf ihm
            q = o.cam.px(kk); mx = float(np.clip(q[0] + 430, 300, 1640)); my = float(np.clip(q[1] + 40, 300, 700))
            KG.lupe(o, L1, (mx, my), 185, q, 1.0, AMBER, "CAIAPHAS", "high priest" if ta >= 20.9 else None, seite="u", ein=aL1)
        if L2 is not None: KG.lupe(o, L2, (420, 690), 185, o.cam.px(self.sold_lab), 1.0, RED, "ROMAN SOLDIERS", None, seite="u", ein=aL2)
        if L3 is not None:                                                                                 # Lupe in die Festung: Anker = die Bernstein-Marke des Gewands in der Antonia
            q = o.cam.px(self.gw if self.gw is not None else self.ant); KG.lupe(o, L3, LUPE3[:2], LUPE3[2], None if q is None else q[:2], 1.0, AMBER, "THE VESTMENTS", "in Roman custody", seite="u", unterfarbe=RED, ein=aL3)
        a = pulse(ta, 39.6, 43.6, 0.4, 0.5); o.plate((70, 940, 700, 1024), 0.85 * a); o.text((96, 960), "THE HIGH PRIEST'S VESTMENTS", "Inter-Bold.otf", 30, AMBER, a, "l", 1.5, shadow=False)
        KG.schild(o, self.ant, "ANTONIA FORTRESS", pulse(ta, 44.5, 53.6, 0.4, 0.5), dx=-110, dy=-70, size=30, fill=RED, sub="Roman garrison")
        KG.schild(o, kk, "CAIAPHAS", pulse(ta, 46.8, 53.6, 0.4, 0.5), dx=120, dy=-50, size=24, fill=AMBER, dot=False)
        if self.gw is not None:                                                                            # (8. Runde: solange die Lupe offen ist, traegt sie die Tafel)
            KG.schild(o, self.gw, "THE VESTMENTS", pulse(ta, 49.0, 53.6, 0.4, 0.5), dx=120, dy=(-60 if ta < 49.9 or ta > 52.4 else 90), size=24, fill=AMBER,
                      sub="under ROMAN LOCK" if (ta < 49.2 or ta >= 52.9) else None, subfill=RED, dot=False)
        a = pulse(ta, 47.3, 53.6, 0.4, 0.5); o.plate((70, 940, 760, 1024), 0.85 * a); o.text((96, 958), "7 DAYS BEFORE EACH FESTIVAL", "Inter-Bold.otf", 32, AMBER, a, "l", 1.5, shadow=False)
        Pm, u = self.steuer; q = Pm[np.searchsorted(u, 330)]
        KG.schild(o, hz(q, 6), "TAXES", pulse(ta, 57.6, 64.6, 0.25, 0.8), dx=-70, dy=-90, size=30, sub="go to ROME", subfill=RED)
        KG.schild(o, self.pal, "THE OFFICE", pulse(ta, 59.3, 64.6, 0.25, 0.8), dx=70, dy=130, size=30, sub="named by the ROMAN GOVERNOR", subfill=RED)
        KG.schild(o, self.ant, "THE VESTMENTS", pulse(ta, 62.0, 64.6, 0.25, 0.8), dx=90, dy=-90, size=30, sub="under ROMAN LOCK", subfill=RED)
        KG.schild(o, kk, "CAIAPHAS", pulse(ta, 57.4, 64.6, 0.4, 0.8), dx=110, dy=60, size=24, fill=AMBER, dot=False)
        a = ramp(ta, 74.6, 75.1) * (1 - ramp(ta, 82.6, 83.2)); o.plate((70, 892, 640, 1024), 0.85 * a); o.text((96, 908), "≈ 100,000", "Inter-Bold.otf", 60, AMBER, a, "l", 3.0, shadow=False); o.text((98, 986), "PILGRIMS IN THE CITY FOR THE FESTIVAL", "Inter-Medium.otf", 20, TEXT, a, "l", 2.0, shadow=False)
        KG.schild(o, (-120, 60, HOF + 16), "ROMAN SOLDIERS", ramp(ta, 80.2, 80.8) * (1 - ramp(ta, 84.0, 84.5)), dx=150, dy=-120, size=30, fill=RED)
        self.landkarte(o, ta)
        # Uhr: "in four days" 12,4 · "it's Passover" 13,5 – kurz rot, damit der Blick nach oben geht; noch einmal bei "celebrate Passover" 68,1
        ua = ramp(ta, 12.1, 12.6); rot = max(pulse(ta, 12.4, 16.0, 0.3, 1.2), pulse(ta, 67.9, 69.6, 0.3, 0.8))
        KG.uhr(o, 1, ua, marke=(5, "PASSOVER", ramp(ta, 13.5, 13.9)), spanne=(1, 5, "4 DAYS", pulse(ta, 12.4, 19.0, 0.3, 1.0), ramp(ta, 12.4, 13.3)), rot=rot)
        return R.end(o.im if o.used else None, bloom=0.5, thr=1.0, vig=0.35, fade=ramp(ta, 0.0, 0.9))

if __name__ == "__main__": run(Szene())
