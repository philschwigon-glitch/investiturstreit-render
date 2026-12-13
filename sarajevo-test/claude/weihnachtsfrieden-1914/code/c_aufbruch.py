"""Block C+D · Aufbruch (1:16,2–2:32,0). Wenige Schnitte: jeder Ortswechsel ist ein Kartenflug, innerhalb eines Orts faehrt EINE Kamera von der
Vogelperspektive bis in echte Naheinstellungen und wieder hinaus. Einstellungen (Filmzeit):
  76,2–85,2   Buendniskarte (Uebernahme bildgleich aus a_brief) -> stufenloser Zoom auf Deutschland/England, Strecke Schwandorf–Dover
  84,5–90,6   Kartenflug HINEIN nach Schwandorf: schnell durch die Kartenhoehen, dann gleichmaessig (ln Abstand ~0,95/s) hinab auf den unteren Markt
  90,6–93,9   Abstieg laeuft am Meldetisch aus: seitlich hinter dem Schreiber, unter dem Spruchband hindurch ueber seine Schulter – Wenzl unterschreibt (91,8–93,8)
  93,9–101,4  EIN hoher Bogen: zurueck nach oben ueber den Markt (bis ~200 m ueber Grund), hinuebergleiten, erst am Ende hinab auf den Bahnsteig zwischen die Winkenden
  101,4–102,9 Zufahrt auf die Kreideschrift am Wagen
  102,6–106,2 Zeitstrahl 145 Tage (deckt voll; darunter wechselt die Kamera in die Hoehe ueber dem Bahnhof – einziger verdeckter Kamerawechsel)
  104,8–109,8 Kartenflug HINAUS auf die Bayernkarte; 109,8–120,6 Karte: Weg nach Muenchen, Regiment, 12 Kompanien
  120,6–125,4 Kartenflug HINEIN nach Muenchen auf den Schulhof (ab 121,5 gleichmaessig, ln Abstand ~0,57/s); 125,4–137 hinab ueber die Bloecke (Hervorhebungen) bis vor das erste Glied
  137–145,5   Fahrt am ersten Glied entlang zu Wenzl (links aussen), Naheinstellung, Muetze; 144,9–148,4 zurueckweichen und hinueber zum Koenig auf dem Podest
  148,0–152,0 Kartenflug HINAUS, 4 s (bis 149,6 nur ein langsames Zurueckweichen vom Koenig); Uebergabe bei 152,0 = karten.bayern(K, o, 1.0, route=0, lech=0) (ruhende Bayernkarte mit MUNICH), bildgleich mit e_lechfeld.
Anschluss: a_brief (bis 76,2) davor, e_lechfeld (ab 152,0) danach. ta = t + A0.
ANNAHMEN (zusaetzlich zu abschied.py und muenchen.py): Ort und Form der Meldung, Abschied am Bahnhof Schwandorf mit Kapelle/Kreidespruch, Tageszeiten,
Wenzls Platz in der Kompanie (linker Fluegel, erstes Glied). Die Entfernung Schwandorf–Dover ist Luftlinie."""
import math, datetime
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator, CubicHermiteSpline
import drei, gemein as KG, karten, innen as I, schwandorf as SW, stadtleben as SL, abschied as AB, muenchen as MU
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224)
K = KG.Karte1914
SCHW = (12.109, 49.327); MUC = karten.MUENCHEN; DOVER = (1.31, 51.13); FOV = 30.0
EU0 = (11.5, 50.2, 54.0); EU1 = (6.0, 50.6, 19.0)

def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def name(o, xy, s, col=HELL, alpha=1.0, size=22):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def glatt(u): return u * u * (3.0 - 2.0 * u)
# Lage in den vier Kartenfluegen (0 = Karte, 1 = unten) ueber der Zeit: schnell durch die Kartenhoehen, LANGSAM durch das Kippfenster (dort dreht die Kamera)
T_EIN = 84.5                                                   # Beginn des Kartenflugs nach Schwandorf
def _d0(breite_grad, lat): return KG.dist_m(breite_grad * 111320.0 * math.cos(math.radians(lat)), FOV)
# Kameraabstand (ln) ueber der Zeit fuer die Fluege HINEIN: schnell durch die Kartenhoehen (dort aendert sich das Bild kaum), dann gleichmaessig ~1,05/s (Schwandorf) bzw. ~0,65/s (Muenchen)
# bis zum Abstand der Bodenkamera; die Lage s des Kartenflugs wird daraus je Bild berechnet (kamera()).
LD_S = PchipInterpolator([T_EIN, T_EIN + 0.35, 85.5, 86.4, 88.5, 90.6], [math.log(_d0(EU1[2], SCHW[1])), math.log(_d0(EU1[2], SCHW[1])) - 0.45, math.log(30000.0), math.log(3000.0), math.log(405.0), math.log(55.0)])
LD_M = PchipInterpolator([120.6, 120.9, 121.5, 125.4], [math.log(_d0(karten.BAYERN[2], MUC[1])), math.log(_d0(karten.BAYERN[2], MUC[1])) - 0.4, math.log(1600.0), math.log(175.0)])
def lage_d(LD, fl, t):
    if t >= LD.x[-1]: return 1.0
    if t <= LD.x[0]: return 0.0
    return float(np.clip((math.log(fl.b0) - math.log(KG.breite_m(math.exp(float(LD(t))), FOV))) / (math.log(fl.b0) - math.log(fl.b1)), 0.0, 1.0))
S_AUS_S = PchipInterpolator([104.8, 105.4, 108.2, 109.4, 109.8], [1.0, 0.958, 0.30, 0.02, 0.0])
_x, _y = [148.0, 149.5, 150.1, 151.5, 152.0], [1.0, 0.985, 0.83, 0.18, 0.0]; _d = PchipInterpolator(_x, _y).derivative()(_x); _d[-1] = 0.0; S_AUS_M = CubicHermiteSpline(_x, _y, _d)   # endet mit Geschwindigkeit 0: die Karte RUHT bei 152,0
def lage(P, t): return float(np.clip(P(float(np.clip(t, P.x[0], P.x[-1]))), 0.0, 1.0))
def auge(ziel, dist, az, el, fov=FOV):
    a, e = math.radians(az), math.radians(el); return (ziel[0] - math.sin(a) * math.cos(e) * dist, ziel[1] - math.cos(a) * math.cos(e) * dist, ziel[2] + math.sin(e) * dist, dist, az, el, fov)
def aus_auge(c):
    """KG.fahrt ueber Augpunkt-Schluesselbilder liefert eine Cam, deren „Ziel“ das Auge ist -> richtige Kamera."""
    a, e = math.radians(c.az), math.radians(c.el); p = c.target; return Cam((p[0] + math.sin(a) * math.cos(e) * c.dist, p[1] + math.cos(a) * math.cos(e) * c.dist, p[2] - math.sin(e) * c.dist), c.dist, c.az, c.el, c.fov)
def un(c): return (tuple(c.target), c.dist, c.az, c.el, c.fov)

class Szene:
    name = "c_aufbruch"; A0 = 76.2; DUR = 75.8; out = "c_aufbruch.mp4"
    T_W = 89.9                                                  # Wenzl tritt 91,1 an den Tisch, unterschreibt 91,8–93,8, geht 94,9
    T_AB = 102.0                                                # der Zug faehrt an
    def __init__(self):
        self.R = R = drei.Renderer(); self.M = M = MU.Muenchen(R); self.K = K(); self._k = {}
        self.S = S = SW.Schwandorf(R); self.L = L = SL.Stadtleben(S); self.A = A = AB.Abschied(S, L); tx, ty, tz = A.tisch; W = lambda p: tuple(A.W(p)); UK = A.UK; sp = A.spruch
        nah = W((0.3, 0.0, 1.05)); mz = float(S.h(-215.0, 140.0))
        # ---- Schwandorf: EINE Fahrt. Anflug -> Tisch nah -> auf -> ueber die Daecher -> Bahnsteig -> Kreideschrift. Azimut dreht nie schneller als ~16 Grad/s.
        # Schluesselbilder als AUGPUNKT (x, y, z, Abstand zum Blickziel, Azimut, Hoehenwinkel, Bildwinkel): der Weg des Auges ist so unmittelbar festgelegt (Baum, Spruchband, Daecher)
        self.k_s = [(88.9, auge((tx, ty, tz), 160.0, -22.0, 56.0)), (90.6, auge((tx, ty, tz), 55.0, -36.0, 51.0)), (91.3, auge((tx, ty, tz + 0.6), 22.0, -45.0, 42.0)), (92.0, auge(nah, 9.0, -54.0, 19.0)), (92.6, auge(nah, 5.0, -61.0, 11.5)),
                    (93.3, (*W((-2.0, 0.15, 2.35)), 2.8, -66.0, 30.0, FOV))]
        # Markt -> Bahnhof in EINEM hohen Bogen statt des tiefen Dachflugs: die Kamera weicht vom Tisch zurueck nach oben (Abstand waechst gleichmaessig in ln), haelt ~150 m ueber Grund,
        # (Abstand bis 320 m, ~200 m ueber Grund), waehrend ihr Blickziel vom Tisch zum Bahnhof gleitet (Geschwindigkeit des Ziels ~ Abstand), dreht stetig ~12 Grad/s und sinkt erst am Ende zum Bahnsteig.
        TA, TE = 93.9, 100.0; e0 = np.array(W((-1.9, 0.15, 3.0))); d0 = (math.sin(math.radians(-68.0)) * math.cos(math.radians(39.0)), math.cos(math.radians(-68.0)) * math.cos(math.radians(39.0)), -math.sin(math.radians(39.0)))
        z0 = e0 + np.array(d0) * 3.2; ea = np.array(A.Q(UK - 12.0, 45.0, 20.0)); da = (math.sin(math.radians(-136.0)) * math.cos(math.radians(21.0)), math.cos(math.radians(-136.0)) * math.cos(math.radians(21.0)), -math.sin(math.radians(21.0))); z1 = ea + np.array(da) * 40.0
        LD = PchipInterpolator([TA, 96.6, 98.2, TE], [math.log(3.2), math.log(320.0), math.log(320.0), math.log(40.0)]); AZ = PchipInterpolator([TA, TA + 0.3, TE - 0.3, TE], [-68.0, -69.5, -134.5, -136.0]); EL = PchipInterpolator([TA, 95.1, 96.6, 98.2, TE], [39.0, 56.0, 42.0, 36.0, 21.0])
        tt = np.linspace(TA, TE, 400); F = np.cumsum(np.exp(LD(tt))); F = (F - F[0]) / (F[-1] - F[0])
        for tb in np.linspace(TA, TE, 21):
            f = float(np.interp(tb, tt, F)); f = f * f * (3 - 2 * f) * 0.5 + f * 0.5; z = z0 + (z1 - z0) * f; z[2] = (z0[2] + (z1[2] - z0[2]) * f) if (f < 0.02 or f > 0.98) else float(S.h(z[0], z[1])) + 1.0 + (z0[2] - float(S.h(z0[0], z0[1])) - 1.0) * (1 - f)
            self.k_s.append((float(tb), auge(tuple(z), float(np.exp(LD(tb))), float(AZ(tb)), float(EL(tb)))))
        self.k_s += [(100.75, (*A.Q(UK - 6.0, 21.0, 7.5), 20.0, -143.5, 13.0, FOV)),          # links am Baum und am Empfangsgebaeude vorbei
                     (101.4, (*A.Q(UK, 10.6, 2.75), 9.2, -142.0, 6.5, FOV)), (102.9, (*A.Q(UK, 7.6, 1.90), 6.2, -142.0, -1.0, FOV))]
        bo = A.bahnhof_ort; self.k_s2 = [(104.0, (bo[0], bo[1] + 20.0, bo[2], 250.0, -16.0, 50.0, FOV)), (110.5, (bo[0], bo[1] + 60.0, bo[2], 300.0, -8.0, 56.0, FOV))]
        # ---- Muenchen: EINE Fahrt von der Hoehe bis vor Wenzl und hinueber zum Koenig (geografisch Norden = Weltazimut MU.NORD)
        w = M.wenzl; kg = M.koenig
        self.k_h = [(123.4, (0.0, -6.0, 0.0, 300.0, -84.0, 40.0, FOV)), (125.4, (0.0, -8.0, 0.0, 175.0, -82.0, 35.0, FOV)), (129.0, (0.0, -20.0, 0.0, 92.0, -77.0, 26.0, FOV)), (133.0, (2.0, -28.0, 0.0, 60.0, -72.0, 20.0, FOV)), (136.4, (3.0, -36.0, 1.0, 24.0, -64.0, 11.0, FOV)),
                    (138.2, (7.0, -38.0, 1.45, 7.0, -57.0, 5.0, FOV)), (139.8, (w[0], w[1], 1.50, 3.3, -60.0, 4.0, FOV)), (141.6, (w[0], w[1], 1.52, 3.0, -64.0, 4.0, FOV)), (143.7, (w[0], w[1], 1.60, 1.75, -71.0, 7.0, FOV)),
                    # Wenzl -> Koenig: erst zurueckweichen (Glied und Podest in einem Bild), dann ruhig hinueber – das Auge bleibt ~6 m von den Figuren
                    (144.9, (w[0], w[1], 1.61, 1.60, -76.0, 8.0, FOV)), (146.3, (w[0] + 0.30 * (kg[0] - w[0]), w[1] + 0.30 * (kg[1] - w[1]), 1.70, 5.5, -86.0, 9.0, FOV)),
                    (147.5, (w[0] + 0.78 * (kg[0] - w[0]), w[1] + 0.78 * (kg[1] - w[1]), kg[2] + 1.40, 6.5, -102.0, 6.0, FOV)), (148.4, (kg[0], kg[1], kg[2] + 1.47, 3.5, -112.0, 3.0, FOV)),
                    # ab 148,0 weicht die Kamera rueckwaerts steigend vom Koenig zurueck und kippt dabei schon gleichmaessig; der Kartenflug (S_AUS_M) uebernimmt daraus -> Kipprate hoechstens ~43 Grad/s statt 80
                    (149.6, (kg[0], kg[1], kg[2] + 1.35, 6.5, -110.0, 36.0, FOV)), (150.8, (kg[0], kg[1], kg[2] + 1.2, math.sqrt(6.5 * 30.0), -103.0, 36.0 + 53.0 * 0.56, FOV)), (152.0, (kg[0], kg[1], kg[2] + 1.0, 30.0, -96.0, 89.0, FOV))]

    # ------------------------------------------------------------------------------------------------ Karten
    def europa(self, u):
        """Buendniskarte (u = 0, bildgleich mit dem Ende von a_brief) -> Ausschnitt Deutschland/England (u = 1): stufenlos gezoomt, die uebrigen Laender treten zurueck."""
        key = ("eu", round(u, 4))
        if key not in self._k:
            if len(self._k) > 6: self._k.pop(next(k for k in self._k if k[0] == "eu" and k[1] not in (0.0, 1.0)), None)
            D, A_, RU, Fr, GB, S_, B = K.D, K.A, K.RU, K.F, K.GB, K.S, K.B; f = {A_: (GRAU, 0.6 - 0.35 * u), D: (GRAU, 0.95 - 0.10 * u), GB: (ROT, 0.95)}; f.update({k: (ROT, 0.95 - 0.62 * u) for k in (RU, Fr, S_, B)})
            br = math.exp(math.log(EU0[2]) + (math.log(EU1[2]) - math.log(EU0[2])) * u); self._k[key] = self.K.bild(EU0[0] + (EU1[0] - EU0[0]) * u, EU0[1] + (EU1[1] - EU0[1]) * u, br, f)
        return self._k[key]
    def europa_flug(self, st):
        D, A_, RU, Fr, GB, S_, B = K.D, K.A, K.RU, K.F, K.GB, K.S, K.B; f = {A_: (GRAU, 0.25), D: (GRAU, 0.85), GB: (ROT, 0.95)}; f.update({k: (ROT, 0.33) for k in (RU, Fr, S_, B)}); return self.K.bild(st[0], st[1], st[2], f)

    # ------------------------------------------------------------------------------------------------ Kamera
    def kamera(self, t):
        """-> (Ort "s" | "m", Cam, Kartenflug-Stand oder None, Kartenflug)"""
        if t < 115.0:
            u_ = aus_auge(KG.fahrt(self.k_s, t)) if t < 104.5 else KG.fahrt(self.k_s2, t)
            if t < 96.0: fl = KG.Kartenflug(SCHW, (SW.KERN[0], SW.KERN[1], 365.0), EU1[:2], EU1[2], un(u_), b_karte=(45000.0, 9000.0), b_kipp=(30000.0, 400.0)); s = lage_d(LD_S, fl, t)
            else: fl = KG.Kartenflug(SCHW, (SW.KERN[0], SW.KERN[1], 365.0), karten.BAYERN[:2], karten.BAYERN[2], un(u_), b_karte=(45000.0, 9000.0), b_kipp=(30000.0, 330.0)); s = lage(S_AUS_S, t)
            st = fl.stand(s); return "s", (u_ if s >= 1.0 else st[0]), (None if s >= 1.0 else st), fl
        u_ = KG.fahrt(self.k_h, t)
        if t < 140.0: fl = KG.Kartenflug(MUC, (0.0, 0.0, 0.0), karten.BAYERN[:2], karten.BAYERN[2], un(u_), nord=MU.NORD, b_karte=(8000.0, 1700.0), b_kipp=(9000.0, 320.0)); s = lage_d(LD_M, fl, t)
        else: fl = KG.Kartenflug(MUC, (0.0, 0.0, 0.0), karten.BAYERN[:2], karten.BAYERN[2], un(u_), nord=MU.NORD, b_karte=(8000.0, 1700.0), b_kipp=(150000.0, 10.0)); s = lage(S_AUS_M, t)
        st = fl.stand(s); return "m", (u_ if s >= 1.0 else st[0]), (None if s >= 1.0 else st), fl

    def schatten_s(self, cam, t):
        """Schattenkarte folgt der Kamera stufenlos: nah am Tisch / am Bahnsteig fein (Radius 60 m), in der Hoehe die ganze Stadt."""
        A = self.A; e = np.asarray(cam.eye); fern = np.array((-215.0, 150.0, 362.0)); c1 = np.array(A.tisch); c2 = np.array(A.Q(A.UK, 4.0, 0.0)); d1 = float(np.linalg.norm(e - c1)); d2 = float(np.linalg.norm(e - c2))
        c, d = (c1, d1) if d1 < d2 else (c2, d2); r = float(np.clip(60.0 + 1.5 * max(0.0, d - 25.0), 60.0, 450.0)); w = (r - 60.0) / 390.0; w = w * w * (3 - 2 * w)
        A.schatten((tuple(c + (fern - c) * w), r, t < self.T_AB + 0.6, 0.30 + 0.15 * w))
    def schatten_m(self, cam):
        e = np.asarray(cam.eye); c = np.array((6.0, -43.0, 0.0)); d = float(np.linalg.norm(e - c)); r = float(np.clip(70.0 + 1.5 * max(0.0, d - 30.0), 70.0, 260.0)); w = (r - 70.0) / 190.0; self.M.schatten(tuple(c + (np.array((0.0, -5.0, 0.0)) - c) * w), r)

    def pruef(self):
        """Messung statt Augenschein: Federspitze gegen das Blatt (Oberkante 0,7995 m) ueber die ganze Unterschrift; Hand des Maedchens gegen die Hand im Fenster."""
        A = self.A; z = [A.am_tisch(u, A.MW)[3] for u in np.arange(1.2, 5.0, 0.05)]; z = [float(p[2]) for p in z if p is not None]; print("Federspitze ueber Tisch: min %.3f max %.3f (Blatt 0.7995)" % (min(z), max(z)))
    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t): return self._frame(t + self.A0)
    def _frame(self, t):
        R, M = self.R, self.M; S, L, A = self.S, self.L, self.A; wo, cam, st, fl = self.kamera(t); bloom, vig = 0.45, 0.35
        bm = None if st is None else st[1][2] * 111320.0 * fl.c
        zeit_deckt = 103.55 < t < 105.35
        if wo == "s":
            welt = T_EIN < t < 109.9 and not zeit_deckt and (bm is None or bm < 46000.0)
            if welt:
                S.licht(48.0, 150.0); tw = t - self.T_W + 2 * A.TZ; A.melde_vor(tw); self.schatten_s(cam, t); S.bild(cam, t); A.leben(t); A.melde_bild(tw); A.bahnhof_bild(t, t - self.T_AB)
            else: R.begin(cam, fog=0.0)
        else:
            welt = (bm is None or bm < 8200.0) and t > 120.6
            if welt:
                M.licht(); self.schatten_m(cam); gr, sta, hell = None, 0.0, None
                for (a, b, m, hl) in ((129.1, 131.1, M.los < 1 / 3, 0), (131.2, 132.8, (M.los > 0.36) & (M.los < 0.62), 1), (132.9, 136.7, M.los2 < 0.7, "ung")):
                    s_ = auf(t, a, b, 0.3)
                    if s_ > 0: gr, sta, hell = m, s_, hl
                M.bild(cam, t, gr, sta, farbe=(1.5, 1.65, 2.0) if hell == 1 else (1.9, 1.35, 0.45), hell=hell)
                pa = auf(t, 141.5, 143.4, 0.4)                                             # die Pickelhaube, die sie NICHT bekamen: erscheint ueber Wenzls Kopf und vergeht
                if pa > 0: w_ = M.wenzl; R.draw(M.m_pickel, I.place(w_[0], w_[1], 1.665 + 0.22 * ease(ramp(t, 142.5, 143.4)), -math.pi / 2), alpha=0.6 * pa, emis=0.25, depth_write=False)
            else: R.begin(cam, fog=0.0)
        o = Overlay(cam)
        # ---- 76,2–90 Europakarte: der naechste Englaender; Kartenflug nach Schwandorf
        if t < 91.0 and st is not None:
            if t < T_EIN:
                u = ease(ramp(t, 76.5, 79.6)); im, px = self.europa(u); KG.karte_legen(o, im, 1.0); ka = 1.0
            else:
                im, px = self.europa_flug(st[1]); ka = ease(ramp(bm, 2000.0, 3800.0)); q_ = px(*SCHW); KG.karte_legen(o, im, ka, (q_[0], q_[1], 2000.0 / bm * 1920.0, st[2])); ka *= st[2]
            a0 = 1 - ramp(t, 76.5, 77.3)
            if a0 > 0:
                for (lo, la, s, col, gr) in ((17.5, 47.3, "AUSTRIA-HUNGARY", GRAU, 22), (20.9, 43.9, "SERBIA", ROT, 18), (30.0, 53.0, "RUSSIA", ROT, 28), (10.3, 51.4, "GERMANY", GRAU, 26), (2.4, 46.9, "FRANCE", ROT, 26), (3.0, 51.85, "BELGIUM", ROT, 18), (-1.6, 52.9, "BRITAIN", ROT, 24)):
                    name(o, px(lo, la), s, col, a0, gr)
                o.plate((690, 930, 1230, 1022), a0, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a0, "m", 6.0, shadow=False)
            a = ka * ramp(t, 78.4, 79.0); sp = px(*SCHW); dp = px(*DOVER); aw = a * (1 - ramp(t, T_EIN, T_EIN + 1.0)); name(o, px(-1.3, 52.7), "ENGLAND", ROT, aw, 30); name(o, px(10.4, 51.4), "GERMANY", GRAU, aw, 26)
            o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] + 10), "WENZL · SCHWANDORF", "Inter-Bold.otf", 24, AMBER, a, "l", 2.0)
            if t < 86.3:
                B = bez(sp, dp, 0.05); KG.weg(o, B, ease(ramp(t, 80.3, 81.9)), AMBER, aw); KG.ankunft(o, dp, t, 81.8, ROT, aw); a = aw * ramp(t, 81.7, 82.1); m = B[20]
                o.plate((m[0] - 105, m[1] - 80, m[0] + 105, m[1] - 26), a); o.text((m[0], m[1] - 70), f"≈ {int(round(KG.km(SCHW, DOVER) / 10.0)) * 10} KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
                a = aw * ramp(t, 83.6, 84.0); q = px(-1.3, 52.7); o.plate((q[0] - 150, q[1] + 44, q[0] + 150, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 56), "THE ENEMY", "Inter-Bold.otf", 30, ROT, a, "m", 4.0, shadow=False)
        # ---- 87–102,6 Meldestelle und Bahnhof: nur benennen
        if 86.5 < t < 103.2:
            KG.tafel(o, "DRAFT AGE: 20", "GERMAN ARMY, 1914", auf(t, 87.0, 90.9))
            tx, ty, tz = A.tisch; KG.schild(o, (tx, ty, tz + 3.4), "VOLUNTEERS REPORT HERE", auf(t, 88.9, 91.3) * 0.9, -150, -70, 24, TEXT)
            pw = tuple(A.W((0.8, 0.0, 1.86))); qw = cam.px(pw)                              # Tafel bleibt im Bild, auch wenn die Kamera ueber den Tisch steigt
            KG.schild(o, pw, "JOSEF WENZL · 18", auf(t, 91.9, 94.3), 210, -40 if qw is None else max(-40.0, 80.0 - qw[1]), 28, AMBER, sub="MOST LIKELY A VOLUNTEER")
            KG.tafel(o, "AUGUST 1914", "SCHWANDORF STATION", auf(t, 96.6, 100.1))
            KG.tafel(o, "“HOME BY CHRISTMAS”", "CHALKED ON THE CARRIAGES THAT SUMMER", auf(t, 100.4, 102.7))
        # ---- 102,6–106,2 Zeitstrahl: 145 Tage bis Heiligabend (deckt 103,5–105,4 voll: darunter wechselt die Kamera in die Hoehe)
        za = auf(t, 102.6, 106.2, 0.4)
        if za > 0:
            dk = 0.86 + 0.14 * ramp(t, 103.1, 103.5) * (1 - ramp(t, 105.4, 105.8)); o.plate((-10, -10, 1930, 1090), dk * za, border=(10, 15, 25), radius=0); x0, x1, y = 330.0, 1590.0, 600.0; u = ease(ramp(t, 103.0, 105.4)); tage = int(round(145 * u)); d0 = datetime.date(1914, 8, 1)
            o.line([(x0, y), (x1, y)], (70, 84, 110), 6.0, za); o.line([(x0, y), (x0 + (x1 - x0) * u, y)], AMBER, 6.0, za)
            for (mo, nm) in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
                xx = x0 + (x1 - x0) * (datetime.date(1914, mo, 1) - d0).days / 145.0; o.line([(xx, y - 14), (xx, y + 14)], HELL, 2.0, za); o.text((xx + 8, y + 26), nm, "Inter-Medium.otf", 22, HELL, za, "l", 2.0)
            o.dot((x0, y), 9, AMBER, za, outline=(255, 255, 255)); o.text((x0, y - 70), "1 AUGUST", "Inter-Bold.otf", 26, AMBER, za, "m", 2.0)
            o.dot((x1, y), 9, AMBER if u >= 1 else HELL, za, outline=(255, 255, 255)); o.text((x1, y - 70), "24 DECEMBER", "Inter-Bold.otf", 26, AMBER if u >= 1 else HELL, za, "m", 2.0); o.text((x1, y - 104), "CHRISTMAS EVE", "Inter-Medium.otf", 20, HELL, za, "m", 2.0)
            o.text((960, 330), f"{tage}", "Inter-Bold.otf", 150, AMBER, za, "m", 2.0); o.text((960, 500), "DAYS", "Inter-Bold.otf", 36, TEXT, za, "m", 8.0)
        # ---- 104,8–126,4 Bayernkarte: hinaus aus Schwandorf, Weg nach Muenchen, Regiment, 2. Kompanie, hinein nach Muenchen; 149,3–152 hinaus zur Uebergabe
        if st is not None and t > 96.0:
            if wo == "s": ka = ease(ramp(bm, 2000.0, 3800.0)); loch = lambda px: (*px(*SCHW)[:2], 2000.0 / bm * 1920.0, st[2])
            else: ka = ease(ramp(bm, 620.0, 1000.0)); loch = lambda px: (*px(*MUC)[:2], 300.0 / bm * 1920.0, st[2])
            if ka > 0.004:
                im, px = karten.bayern_bild(self.K, *st[1]); KG.karte_legen(o, im, ka, loch(px)); kb = ka * st[2]; sp, mp = px(*SCHW), px(*MUC); fern = kb * ramp(bm, 60000.0, 150000.0)
                mu = kb * (ramp(t, 108.9, 109.4) if t < 130 else 1.0); o.dot(mp, 7, AMBER, mu, outline=(255, 255, 255)); o.text((mp[0] + 16, mp[1] - 40), "MUNICH", "Inter-Bold.otf", 26, AMBER, mu, "l", 2.5)
                if t < 130:
                    a = fern * (1 - ramp(t, 120.4, 121.2)); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] - 14), "SCHWANDORF", "Inter-Bold.otf", 24, AMBER, a, "l", 2.0)
                    Bm = bez(sp, mp, 0.08); um = ease(ramp(t, 110.0, 113.2)); KG.weg(o, Bm, um, AMBER, a, kopf=False); KG.ankunft(o, mp, t, 113.1, AMBER, a); q = KG.auf_weg(Bm, um); aq = a * ramp(t, 109.8, 110.2)
                    o.dot(q, 15, AMBER, aq * 0.28); o.dot(q, 8, AMBER, aq, outline=(255, 255, 255)); o.plate((q[0] - 128, q[1] - 22, q[0] - 22, q[1] + 22), aq * 0.92); o.text((q[0] - 116, q[1] - 13), "WENZL", "Inter-Bold.otf", 24, AMBER, aq, "l", 2.5, shadow=False)
                    a = auf(t, 108.6, 113.4, 0.4); o.plate((740, 60, 1180, 126), a); o.text((960, 76), "SEPTEMBER 1914", "Inter-Bold.otf", 30, TEXT, a, "m", 3.0, shadow=False)
                    KG.tafel(o, "16TH BAVARIAN RESERVE INFANTRY REGIMENT", None, auf(t, 110.0, 113.4))
                    a = auf(t, 113.5, 121.4, 0.5)                                              # Gliederung: 12 Kompanien – eine davon ist seine. Sonst nichts.
                    if a > 0:
                        bx, by = 150.0, 330.0; z2 = ramp(t, 119.5, 120.0); o.plate((bx - 40, by - 80, bx + 560, by + 330), 0.9 * a); o.text((bx + 260, by - 54), "12 COMPANIES", "Inter-Bold.otf", 30, TEXT, a, "m", 4.0, shadow=False)
                        for n_ in range(1, 13):
                            x_, y_ = bx + ((n_ - 1) % 4) * 135, by + 10 + ((n_ - 1) // 4) * 80; w2 = (n_ == 2) * z2; d_ = 1.0 - 0.55 * z2 * (n_ != 2)
                            o.plate((x_, y_, x_ + 115, y_ + 62), a * d_, fill=tuple(int(c0 + (c1 - c0) * w2 * 0.6) for c0, c1 in zip((22, 30, 44), AMBER)), border=tuple(int(c0 + (c1 - c0) * w2) for c0, c1 in zip((70, 84, 110), AMBER)))
                            o.text((x_ + 57, y_ + 13), f"{n_}", "Inter-Bold.otf", 30, tuple(int(c0 + (c1 - c0) * w2) for c0, c1 in zip(HELL, (255, 255, 255))), a * d_, "m", 0.0, shadow=False)
                        o.text((bx + 260, by + 268), "WENZL · 2ND COMPANY", "Inter-Bold.otf", 28, AMBER, a * z2, "m", 3.0, shadow=False)
        # ---- 124–150,6 Schulhof und Koenig: nur benennen
        if 124.0 < t < 151.0:
            for (a0_, a1_, ti, unt) in ((124.6, 128.9, "3,000 MEN", "HOUSED IN SCHOOLS"), (129.1, 131.1, "1 IN 3", "FROM A FARM"), (131.2, 132.8, "CRAFTSMEN", None), (132.9, 136.8, "7 IN 10", "NO MILITARY TRAINING"), (137.3, 139.0, "MOST ARE AROUND 25", None),
                                    (141.5, 143.2, "NO HELMETS LEFT", None), (143.4, 147.3, "OILCLOTH CAP", "WITH A GRAY COVER"), (147.9, 150.3, "8 OCTOBER 1914", "THE KING SEES THEM OFF")):
                KG.tafel(o, ti, unt, auf(t, a0_, a1_, 0.3))
            KG.schild(o, (0.0, 56.0, 26.0), "A SCHOOL AS BARRACKS", auf(t, 125.6, 128.9) * 0.9, -90, -70, 24, TEXT)
            w_ = M.wenzl; KG.schild(o, (w_[0], w_[1], 1.80), "JOSEF WENZL · 18", auf(t, 139.3, 141.3), -300, -150, 28, AMBER, sub="ONE OF THE YOUNGEST")
            k_ = M.koenig; KG.schild(o, (k_[0], k_[1], k_[2] + 1.78), "LUDWIG III", auf(t, 148.2, 149.7), 150, -110, 28, AMBER, sub="KING OF BAVARIA")
        ue = ramp(t, 149.6, 151.6); return R.end(o.im if o.used else None, bloom=bloom - 0.05 * ue, thr=1.0, vig=vig - 0.05 * ue, fade=1.0)      # e_lechfeld uebernimmt mit bloom 0,4 / vig 0,3

if __name__ == "__main__":
    drei.run(Szene())
