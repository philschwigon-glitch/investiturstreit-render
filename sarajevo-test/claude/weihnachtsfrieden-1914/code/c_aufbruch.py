"""Block C+D · Aufbruch (1:16,2–2:32,0). Runde 3: bis zum Bahnsteig die RUHIGE Fassung (Kamera steht oder gleitet sehr langsam), in Muenchen die Kamerafuehrung der
frueheren bewegten Fassung (Video 7) – aber genuesslich langsam: Anfahrten frueh und stetig, lange ruhige Halte, keine Durchfluege.
Einstellungen (Filmzeit):
  76,2–84,5   Buendniskarte (Uebernahme bildgleich aus a_brief) -> stufenloser Zoom auf Deutschland/England, Strecke Schwandorf–Dover
  84,5–90,9   Kartenflug HINEIN nach Schwandorf: gerade Zufahrt in fester Schraegsicht (Norden oben, 40 Grad) bis zur Halbtotale des unteren Markts (280 m), dann Stand
  91,0–91,6   weiche Ueberblendung (1 von 2) -> 91,6–94,9 Meldetisch halbnah von der Seite, Kamera steht (kriecht 10,5 -> 9,8 m): Wenzl unterschreibt (91,8–93,8)
  94,9–95,5   weiche Ueberblendung (2 von 2) -> Bahnsteig-Halbtotale, Stand bis 96,2; 96,2–101,6 EINE gerade Zufahrt auf die Kreideschrift; Stand bis zum Zeitstrahl
  102,6–106,2 Zeitstrahl 145 Tage (deckt 103,5–105,4 voll; darunter wechselt der Schauplatz auf die freie Strecke – einziger verdeckter Wechsel)
  105,4–108,4 DER ZUG IN DER LANDSCHAFT (statt des Dorfs von oben): Sommerfelder, Rauchfahne, Kamera schraeg von vorn, zieht langsam mit; die Bayernkarte legt sich
              107,6–108,4 als Ganzes darueber und zoomt 108,3–109,9 von Schwandorf auf Bayern hinaus
  107,6–112,8 Karte: das ZUGSYMBOL (beim Erscheinen schon unterwegs) faehrt die Bahnstrecke Schwandorf–Regensburg–Landshut–Muenchen sichtbar ab (Schild WENZL am Zug); Regiment, 12 Kompanien bis 120,6
  120,6–123,9 Kartenzoom auf Muenchen; die Karte gibt 122,9–123,9 den Hof als Ganzes frei: Blick von Sueden, hoch hinter dem Podest, frontal auf das Regiment, die Schule dahinter
  123,9–140,8 EIN stetiger Abstieg ueber die Bloecke (300 -> 3,2 m; Hervorhebungen), der Blick dreht dabei sacht von der Frontale ins Dreiviertelprofil; nah vor Wenzl
  140,8–141,8 Halt auf Wenzl (juengster Mann)
  141,8–150,0 RUNDE 4, OHNE Schnitt: EINE Kranfahrt statt des Schwenks dicht an den Reihen (der war am Video gemessen bis 15,5 bei Grenze 9): die Kamera hebt sich von Wenzl
              (keine Helme: die Pickelhaube vergeht ueber ihm) ueber den Hof – das Meer der Muetzen –, gleitet hinueber und senkt sich vor Koenig Ludwig III. auf dem Podest;
              er steht ab ~148,9 halbnah von vorn im Bild (6,5 m) und bleibt bis zur Karte. Zeitverlauf ueber WARP auf gleichmaessige Bildaenderung gelegt
              (lokal gemessen hoechstens 6,5 im Sekundenmittel; lokal misst ~0,85 des Werts am fertigen Video).
  150,3–152,0 die Bayernkarte legt sich darueber (150,3–151,0) und zoomt aus; ab 150,6 faehrt das Zugsymbol Richtung Lechfeld
              (karten.zug_muenchen_lechfeld, gemeinsam mit e_lechfeld). Uebergabe bei 152,0 bildgleich mit dem ersten Bild von e_lechfeld.
Stimmung: Wenzls stolzes, offenes Gesicht und sein Blick zum Koenig (die Kamera folgt ihm), warme Augustsonne ueber Feldern und Bahnsteig, Rauchfahne, wehende Fahnen,
winkende Tuecher in eigenem Takt. Namensschilder zeigen mit dem Punkt auf Wenzls Oberkoerper.
Anschluss: a_brief (bis 76,2) davor, e_lechfeld (ab 152,0) danach. ta = t + A0.
ANNAHMEN (zusaetzlich zu abschied.py und muenchen.py): Ort und Form der Meldung, Abschied am Bahnhof Schwandorf mit Kapelle/Kreidespruch, Tageszeiten,
Wenzls Platz in der Kompanie (linker Fluegel, erstes Glied), sein Bahnweg ueber Regensburg–Landshut (damalige Hauptstrecke), die Landschaft an der Strecke (Sinnbild),
Tempo des Zugs, Gesten des Koenigs (dass er das Regiment am 8. Oktober verabschiedete, ist belegt). Die Entfernung Schwandorf–Dover ist Luftlinie."""
import math, datetime
import numpy as np
from PIL import Image
from scipy.interpolate import PchipInterpolator, CubicHermiteSpline
import drei, gemein as KG, karten, innen as I, schwandorf as SW, stadtleben as SL, abschied as AB, muenchen as MU
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT
import os as _os
ZT = None if _os.environ.get("A_BRIEF_R11") else __import__("zeitung")                    # Runde 12: „the enemy“ als Zeitungsausschnitt (wie das Ende von a_brief)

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
ZW = (107.6, 0.035, 0.025, 112.8)                                 # Runde 15: Zug auf der Bayernkarte ist beim Erscheinen (107,6) schon unterwegs (kurz hinter Schwandorf, rollt sichtbar), Ankunft 112,8
def zug_weg(t):
    """Anteil der Strecke Schwandorf -> Muenchen auf der Bayernkarte: ab 107,6 s (Karte legt sich ueber den fahrenden Zug) mit Lage 0,035 und Tempo 0,025/s (auf der nahen Karte ~50 Bildpunkte/s; beim Hinauszoomen bleibt er im Bild),
    stetig (kubisch) bis zur Ankunft 112,8 s mit Tempo 0; davor (unsichtbar) linear zurueck."""
    t0, u0, v0, t1 = ZW
    if t <= t0: return max(0.0, u0 + v0 * (t - t0))
    if t >= t1: return 1.0
    D = t1 - t0; s = (t - t0) / D
    return (2 * s ** 3 - 3 * s ** 2 + 1) * u0 + (s ** 3 - 2 * s ** 2 + s) * D * v0 + (-2 * s ** 3 + 3 * s ** 2) * 1.0
T_EIN = 84.5                                                   # Beginn des Kartenflugs nach Schwandorf
def _d0(breite_grad, lat): return KG.dist_m(breite_grad * 111320.0 * math.cos(math.radians(lat)), FOV)
def bahn(T, D, ruhe=(False, True)):
    """Kameraabstand ueber der Zeit: ln(Abstand) monoton durch die Stuetzstellen (PCHIP), an den mit ruhe markierten Enden mit Geschwindigkeit 0 (weicher An-/Auslauf)."""
    y = np.log(np.asarray(D, float)); d = PchipInterpolator(T, y).derivative()(T)
    if ruhe[0]: d[0] = 0.0
    if ruhe[1]: d[-1] = 0.0
    return CubicHermiteSpline(T, y, d)
def ab(P, t): return math.exp(float(P(float(np.clip(t, P.x[0], P.x[-1])))))
def lage_D(fl, D):
    """Lage s im Kartenflug (0 = Karte, 1 = unten) zu einem Kameraabstand."""
    s = (math.log(fl.b0) - math.log(KG.breite_m(D, FOV))) / (math.log(fl.b0) - math.log(fl.b1)); return 1.0 if s > 0.99995 else 0.0 if s < 1e-9 else float(s)
def stand(fl, s):
    """Kartenflug-Stand; in der Ruhelage (s = 0) EXAKT die ruhende Karte (sonst weicht die Kartenbreite um 1e-15 ab und einzelne Linienpixel rasten anders ein)."""
    st = fl.stand(s); return (st[0], (fl.kll[0], fl.kll[1], fl.kb), st[2]) if s <= 0.0 else st
# Gemessen (Bildaenderung je Bild, 160x90 grau) kostet eine reine Zufahrt ueber der Stadt je 1/s ln-Geschwindigkeit: ~7 bei 3000 m, ~11 bei 1200 m, ~16 bei 500 m, ~13 bei 200 m Abstand;
# ueber der reinen Karte fast nichts. Daraus die Geschwindigkeiten: schnell nur, solange die Karte deckt; ueber Daechern hoechstens ~0,5–0,65/s; nahe an Figuren ~0,3–0,5/s.
D_EU, D_BS, D_BM = _d0(EU1[2], SCHW[1]), _d0(karten.BAYERN[2], SCHW[1]), _d0(karten.BAYERN[2], MUC[1])
D_MARKT, D_HOCH, D_HOF, D_TOT = 280.0, 1300.0, 170.0, 46.0; T_MAUS = 150.3     # Abstaende, an denen Kartenflug und Bodenkamera ineinander uebergehen
L_EIN = bahn([T_EIN, T_EIN + 0.35, 85.7, 86.5, 87.2, 88.15, 89.5, 90.9], [D_EU, D_EU * math.exp(-0.45), 4000.0, 1900.0, 1200.0, 760.0, 400.0, D_MARKT])
L_TISCH = bahn([91.0, 95.5], [10.5, 9.8], (True, True))
L_BAHN = bahn([94.9, 96.2, 101.6], [34.0, 34.0, 9.6], (True, True))
L_MUC = bahn([120.6, 121.3, 122.9, 123.9], [D_BM, D_BM * math.exp(-0.4), 560.0, 360.0])        # nur der KARTENZOOM nach Muenchen (gedachter Abstand): die Karte gibt 122,9–123,9 das Bild als Ganzes frei
L_MAUS = bahn([T_MAUS, 150.65, 151.0, 151.7, 152.0], [D_TOT, 54.0, 80.0, D_BM * 0.97, D_BM], (True, True))   # Kartenzoom hinaus: die Karte legt sich 150,3–151,0 ueber das Bild (Runde 4: spaeter, der Koenig bleibt laenger zu sehen)
ROUTE_SM = (SCHW, (12.10, 49.012), (12.136, 48.547), (11.745, 48.395), MUC)                        # Bahnweg Schwandorf – Regensburg – Landshut – Freising – Muenchen (Hauptstrecke 1914; dass Wenzl so fuhr: ANGENOMMEN)
K_STR0 = 1.3                                                    # Kartenbreite (Grad), mit der die Karte ueber dem fahrenden Zug erscheint
def weg_glatt(P, n=3):
    """Streckenzug mit abgerundeten Ecken (Chaikin), Enden bleiben."""
    P = np.asarray(P, float)
    for _ in range(n): Q = [P[0]]; [Q.extend((0.75 * a + 0.25 * b, 0.25 * a + 0.75 * b)) for a, b in zip(P[:-1], P[1:])]; Q.append(P[-1]); P = np.array(Q)
    return P
# Muenchen, Kamerafuehrung nach VIDEO 7 (Runde 3): von Sueden, hinter dem Podest, hoch ueber dem Hof frontal auf das Regiment (die Schule dahinter), dann stetig hinab ueber
# die Bloecke bis nah vor Wenzl – aber langsam (Abstandsverlauf der ruhigen Fassung); danach OHNE Schnitt der Schwenk hinueber zum Koenig, zuletzt steigt die Kamera auf.
# Stuetzstellen: (Zeit, Blickziel x, y, z, Abstand, Azimut, Neigung); dazwischen monoton (PCHIP), gleiche Nachbarn = Stand.
def _mkeys(W, Kg, C):
    Z = lambda f: tuple(np.asarray(W) + (np.asarray(Kg) - np.asarray(W)) * f)                   # Blickziel auf dem Weg von Wenzl zum Koenig
    return [(123.0, *C, 300.0, 9.0, 54.0), (124.2, *C, 296.0, 9.0, 54.0), (126.6, *C, 205.0, 6.0, 43.0), (129.0, *C, 150.0, 2.0, 37.0), (131.0, C[0] + 0.8, C[1] - 4.0, 0.3, 112.0, -2.0, 33.0),
            (133.0, C[0] + 2.2, C[1] - 9.0, 0.8, 78.0, -7.0, 29.0), (136.6, W[0] - 0.3, W[1] + 1.0, 1.35, 27.0, -20.0, 18.0), (138.3, *W, 10.5, -28.0, 10.0), (139.6, *W, 4.7, -34.0, 7.0), (140.8, *W, 3.2, -38.0, 6.0),
            *_rueck(W, Kg)]
T_R0, T_R1 = 141.8, 150.0                                      # Rueckfahrt Wenzl -> Koenig (Wegmarken; Filmzeit ueber WARP)
def _rueck(W, Kg):
    """Runde 4, Wenzl -> Koenig (der Schwenk dicht an den Reihen war gemessen bis 15,5 bei Grenze 9): jetzt EINE Kranfahrt – die Kamera hebt sich von Wenzl ueber den Hof
    (bis ~15 m hoch, die Reihen werden klein: das Meer der Muetzen), gleitet hinueber und senkt sich vor dem Koenig, den sie halbnah von vorn zeigt (6,5 m; von Nordosten, Azimut -108:
    so steht kein Fahnenmast davor). Die Zeiten hier sind nur WEGMARKEN, den Zeitverlauf macht WARP."""
    # Runde 6 (Rueckmeldung "ruckelig"): die Fahrt wischte 7 s lang mit Bildaenderung 8–9,6 an den Reihen vorbei. Jetzt hebt sich die Kamera nur noch von Wenzl
    # in die Hoehe und steht dort fast still (das Meer der Muetzen); zum Koenig geht es mit einer weichen Ueberblendung (BLENDEN, 148,2–148,8), Kamera dort: _koenig().
    Z = lambda f: tuple(np.asarray(W) + (np.asarray(Kg) - np.asarray(W)) * f)
    return [(141.8, *W, 3.13, -42.0, 5.87), (143.4, *Z(0.05), 8.0, -46.0, 14.0), (145.6, *Z(0.18), 21.0, -54.0, 25.0), (147.4, *Z(0.26), 28.0, -59.0, 29.0), (149.0, *Z(0.29), 30.0, -61.0, 30.0), (152.1, *Z(0.30), 30.5, -61.5, 30.0)]
def _koenig(Kg):
    return [(148.0, *Kg, 7.3, -108.0, 5.0), (150.0, *Kg, 6.6, -108.0, 5.0), (151.2, Kg[0], Kg[1], Kg[2] + 0.15, 6.6, -108.0, 6.5), (152.1, Kg[0], Kg[1], Kg[2] + 0.2, 6.65, -108.0, 7.0)]
# Zeitverlauf der Rueckfahrt: die Stuetzstellen sind der WEG (ihre Zeiten nur Wegmarken); WARP bildet die Filmzeit so auf die Wegmarken ab, dass die gemessene Bildaenderung
# ueber die ganze Fahrt etwa gleich bleibt (Kosten je Wegmarke gemessen, Grenze Sekundenmittel 9 am fertigen Video). Ausserhalb gilt Filmzeit = Wegmarke.
WARP_T = (141.80, 142.00, 142.20, 142.40, 142.60, 142.80, 143.00, 143.20, 143.40, 143.60, 143.80, 144.00, 144.20, 144.40, 144.60, 144.80, 145.00, 145.20, 145.40, 145.60, 145.80, 146.00, 146.20, 146.40, 146.60, 146.80, 147.00, 147.20, 147.40, 147.60, 147.80, 148.00, 148.20, 148.40, 148.60, 148.80, 149.00, 149.20, 149.40, 149.60, 149.80, 150.00)
WARP_U = (141.800, 141.913, 142.012, 142.116, 142.222, 142.321, 142.414, 142.503, 142.592, 142.683, 142.778, 142.877, 142.984, 143.103, 143.237, 143.396, 143.590, 143.805, 144.066, 144.400, 144.767, 145.111, 145.444, 145.780, 146.113, 146.442, 146.801, 147.265, 147.726, 148.056, 148.301, 148.518, 148.701, 148.858, 149.002, 149.137, 149.267, 149.404, 149.587, 149.793, 149.965, 150.000)
WARP = None if True else (lambda t, P=PchipInterpolator(WARP_T, WARP_U): float(P(t)) if WARP_T[0] < t < WARP_T[-1] else t)
def flugcam(fl, st, u_, kb):
    """Kamera im Kartenflug HINEIN bei fester Schraegsicht: Abstand und Winkel wie der Kartenflug, das Blickziel aber ist der Weltpunkt unter der KARTENMITTE (so liegt die
    Welt im Kartenloch dort, wo die Karte den Ort zeigt) und gleitet erst zwischen den Kartenbreiten kb auf das eigentliche Ziel – unsichtbar klein gegen die Bildbreite."""
    lon0, lat0, bg = st[1]; b = bg * 111320.0 * fl.c; ost = (lon0 - fl.ll[0]) * 111320.0 * fl.c; nrd = (lat0 - fl.ll[1]) * 111320.0; a = math.radians(fl.nord)
    oben = fl.o + np.array((ost * math.cos(a) + nrd * math.sin(a), -ost * math.sin(a) + nrd * math.cos(a), 0.0)); k = glatt(float(np.clip((math.log(kb[0]) - math.log(b)) / (math.log(kb[0]) - math.log(kb[1])), 0.0, 1.0)))
    return Cam(tuple(oben + (np.asarray(u_[0], float) - oben) * k), st[0].dist, st[0].az, st[0].el, FOV)
AZ_STR, EL_STR = -24.0, 4.0                                    # freie Strecke: von der Sonnenseite schraeg von vorn auf den Zug
BLENDEN = ((91.0, 91.6, "markt", "tisch"), (94.9, 95.5, "tisch", "bahn"), (148.2, 148.8, "hoch", "koenig"))     # die zwei weichen Ueberblendungen (je 0,6 s) zwischen ruhigen Einstellungen desselben Orts
AZ_T, EL_T = 60.0, 15.0                                         # Meldetisch: von der Seite, Wenzl und Schreiber im Profil
EL_S = 40.0                                                    # Schwandorf von oben: Norden oben
AZ_M, EL_M = -78.0, 17.0                                       # Muenchen: Blick nach Westen (Norden ~oben, MU.NORD = -90), Wenzl im Dreiviertelprofil, der Koenig links dahinter

FEST_SCHATTEN = True      # Schattenkarte in Muenchen steht fest (wanderte sie mit der Kamera, flimmerten alle Schattenkanten – Rueckmeldung zum Muster Runde 5)
class Szene:
    name = "c_aufbruch"; A0 = 76.2; DUR = 75.8; out = "c_aufbruch.mp4"
    T_W = 89.9                                                  # Wenzl tritt 91,1 an den Tisch, unterschreibt 91,8–93,8, geht 94,9
    T_AB = 102.0                                                # der Zug faehrt an
    def __init__(self):
        self.R = R = drei.Renderer(); self.M = M = MU.Muenchen(R); self.K = K(); self._k = {}
        self.S = S = SW.Schwandorf(R); self.L = L = SL.Stadtleben(S); self.A = A = AB.Abschied(S, L); tx, ty, tz = A.tisch; W = lambda p: tuple(A.W(p)); UK = A.UK; sp = A.spruch
        self.u_markt = ((tx, ty, tz + 1.0), D_MARKT, 0.0, EL_S, FOV)                                   # Ende des Kartenflugs: Halbtotale unterer Markt
        self.z_tisch = tuple(W((0.05, 0.0, 0.95)))                                                    # Blickziel am Meldetisch
        self.z_bahn = tuple(A.Q(UK, 1.43, 1.85)); self.az_bahn = math.degrees(math.atan2(-A.gn[0], -A.gn[1])) - 24.0; self.el_bahn = 12.0   # Kreideschrift; Achse 24 Grad schraeg (am Bahnsteigbaum vorbei)
        w = M.wenzl; self.z_wenzl = (w[0], w[1], 1.47); self.u_hof = (self.z_wenzl, D_HOF, AZ_M, EL_M, FOV); self.u_tot = (self.z_wenzl, D_TOT, AZ_M, EL_M, FOV)
        kg = M.koenig; self.z_koenig = (kg[0], kg[1], kg[2] + 1.50); ky = _mkeys(self.z_wenzl, self.z_koenig, (8.0, -14.0, 0.0)); T_ = [k[0] for k in ky]; V_ = np.array([(k[1], k[2], k[3], math.log(k[4]), k[5], k[6]) for k in ky])
        self.mk = PchipInterpolator(T_, V_, axis=0); ky = _koenig(self.z_koenig); self.mk2 = PchipInterpolator([k[0] for k in ky], np.array([(k[1], k[2], k[3], math.log(k[4]), k[5], k[6]) for k in ky]), axis=0)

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
    def kamera(self, t, wahl=None):
        """-> (Ort "s" | "m", Cam, Kartenflug-Stand oder None, Kartenflug). wahl = Einstellung erzwingen (fuer die Ueberblendungen): "markt" | "tisch" | "bahn"."""
        if t < 115.0:
            wahl = wahl or ("markt" if t < 91.3 else "tisch" if t < 95.2 else "bahn" if t < 104.5 else "strecke")
            if wahl == "tisch": return "s", Cam(self.z_tisch, ab(L_TISCH, t), AZ_T, EL_T, FOV), None, None
            if wahl == "bahn": return "s", Cam(self.z_bahn, ab(L_BAHN, t), self.az_bahn, self.el_bahn, FOV), None, None
            if wahl == "strecke":                                                                    # der Zug auf freier Strecke; die Bayernkarte legt sich darueber (107,6–108,4) und zoomt hinaus (108,3–109,9)
                cam = Cam((0.55 * self.A.zug_x(t) - 34.0, 0.0, 3.0), 118.0 - 5.0 * (t - 105.0), AZ_STR, EL_STR, FOV); u = glatt(ramp(t, 108.3, 109.9)); B_ = karten.BAYERN
                kst = (B_[0], B_[1], B_[2]) if u >= 1.0 else (SCHW[0] + (B_[0] - SCHW[0]) * u, SCHW[1] + (B_[1] - SCHW[1]) * u, math.exp(math.log(K_STR0) + (math.log(B_[2]) - math.log(K_STR0)) * u))
                return "s", cam, (cam, kst, glatt(ramp(t, 107.6, 108.4))), None
            u_ = self.u_markt; fl = KG.Kartenflug(SCHW, (SW.KERN[0], SW.KERN[1], 365.0), EU1[:2], EU1[2], u_, b_karte=(45000.0, 9000.0), b_kipp=(400000.0, 50000.0)); s = lage_D(fl, ab(L_EIN, t))
            st = stand(fl, s); return "s", (Cam(*u_) if s >= 1.0 else flugcam(fl, st, u_, (46000.0, 5000.0))), (None if s >= 1.0 else st), fl
        # Muenchen: das Stadtmodell ist eine kleine Insel – die Karte deckt deshalb, bis die Kamera nah genug ist, und gibt die Totale dann als Ganzes frei (hinein 560->360 m, hinaus 46->80 m gedachter Abstand)
        v = self.mk2(float(np.clip(t, 148.0, 152.0))) if (wahl == "koenig" or (wahl is None and t >= 148.5)) else self.mk(float(np.clip(t if WARP is None else WARP(t), 123.0, 152.0))); cam = Cam((float(v[0]), float(v[1]), float(v[2])), math.exp(float(v[3])), float(v[4]), float(v[5]), FOV)
        if t < 124.0:
            D = ab(L_MUC, t); fl = KG.Kartenflug(MUC, (0.0, 0.0, 0.0), karten.BAYERN[:2], karten.BAYERN[2], self.u_hof, nord=MU.NORD, b_karte=(KG.breite_m(560.0, FOV), KG.breite_m(360.0, FOV)), b_kipp=(KG.breite_m(3000.0, FOV), KG.breite_m(600.0, FOV)))
            if D <= 360.0: return "m", cam, None, fl
        elif t > T_MAUS:
            D = ab(L_MAUS, t); fl = KG.Kartenflug(MUC, (0.0, 0.0, 0.0), karten.BAYERN[:2], karten.BAYERN[2], self.u_tot, nord=MU.NORD, b_karte=(KG.breite_m(80.0, FOV), KG.breite_m(D_TOT, FOV)), b_kipp=(KG.breite_m(3000.0, FOV), KG.breite_m(90.0, FOV)))
            if D <= D_TOT: return "m", cam, None, fl
        else: return "m", cam, None, None
        st = stand(fl, lage_D(fl, D)); return "m", cam, (cam, st[1], st[2]), fl

    def schatten_s(self, cam, t):
        """Schattenkarte folgt der Kamera stufenlos: nah am Tisch / am Bahnsteig fein (Radius 60 m), in der Hoehe die ganze Stadt."""
        A = self.A; e = np.asarray(cam.eye); fern = np.array((-215.0, 150.0, 362.0)); c1 = np.array(A.tisch); c2 = np.array(A.Q(A.UK, 4.0, 0.0)); d1 = float(np.linalg.norm(e - c1)); d2 = float(np.linalg.norm(e - c2))
        c, d = (c1, d1) if d1 < d2 else (c2, d2); r = float(np.clip(60.0 + 1.5 * max(0.0, d - 25.0), 60.0, 450.0)); r = min((60.0, 110.0, 200.0, 450.0), key=lambda q: abs(math.log(q / r))) if FEST_SCHATTEN else r; w = (r - 60.0) / 390.0   # in Stufen statt stufenlos: die Karte steht zwischen den Stufen still (kein Flimmern der Schattenkanten); w = w * w * (3 - 2 * w)
        A.schatten((tuple(c + (fern - c) * w), r, t < self.T_AB + 0.6, 0.30 + 0.15 * w))
    def schatten_m(self, cam):
        e = np.asarray(cam.eye); c = np.array((6.0, -43.0, 0.0)); d = float(np.linalg.norm(e - c)); r = float(np.clip(70.0 + 1.5 * max(0.0, d - 30.0), 70.0, 260.0)); r = 260.0 if FEST_SCHATTEN else r; w = (r - 70.0) / 190.0; self.M.schatten(tuple(c + (np.array((0.0, -5.0, 0.0)) - c) * w), r)

    def pruef(self):
        """Messung statt Augenschein: Federspitze gegen das Blatt (Oberkante 0,7995 m) ueber die ganze Unterschrift; Hand des Maedchens gegen die Hand im Fenster."""
        A = self.A; z = [A.am_tisch(u, A.MW)[3] for u in np.arange(1.2, 5.0, 0.05)]; z = [float(p[2]) for p in z if p is not None]; print("Federspitze ueber Tisch: min %.3f max %.3f (Blatt 0.7995)" % (min(z), max(z)))
    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        import lageplan; ta = t + self.A0; im = self._frame(ta)                                                              # Lageplan in der Ecke, solange keine Karte das Bild fuellt
        a1 = ramp(ta, 90.6, 91.4) * (1 - ramp(ta, 96.5, 97.3)); a2 = ramp(ta, 123.6, 124.6) * (1 - ramp(ta, 130.2, 131.0))   # Runde 6: nur zu Beginn eines Orts (Rueckmeldung: nicht durchgehend)
        if a1 > 0: w = ramp(ta, 94.9, 95.5); im = lageplan.drauf(im, "schwandorf", a1 * (1 - w), ta, "lo", unter="AUGUST 1914"); return lageplan.drauf(im, "schwandorf", a1 * w, ta, "ro", unter="AUGUST 1914")   # am Meldetisch links oben (rechts haengt das Schild)
        import helmbild; im = helmbild.drauf(im, ramp(ta, 141.3, 141.9) * (1 - ramp(ta, 146.6, 147.3)))                    # Bildtafel "Muetzen statt Helme" (Rueckmeldung), steht waehrend der Fahrt zum Koenig
        return lageplan.drauf(im, "muenchen", a2, ta, unter="8 OCTOBER 1914")
    def _frame(self, t):
        for (a, b, k0, k1) in BLENDEN:                                                  # weiche Ueberblendung zweier ruhiger Einstellungen (reine Funktion der Zeit)
            if a < t < b: u = glatt((t - a) / (b - a)); f0 = np.array(self._bild(t, k0), np.float32); f1 = np.asarray(self._bild(t, k1), np.float32); return np.clip(f0 + (f1 - f0) * u + 0.5, 0, 255).astype(np.uint8)
        return self._bild(t)
    def _bild(self, t, wahl=None):
        R, M = self.R, self.M; S, L, A = self.S, self.L, self.A; wo, cam, st, fl = self.kamera(t, wahl); bloom, vig = 0.45, 0.35
        bm = None if st is None else st[1][2] * 111320.0 * (fl.c if fl is not None else math.cos(math.radians(SCHW[1])))
        zeit_deckt = 103.55 < t < 105.35
        if wo == "s":
            if t >= 104.5:                                                                # freie Strecke (unter dem Zeitstrahl eingenommen): Mittagssonne von vorn rechts auf Lok und Wagen
                if not zeit_deckt and st[2] < 0.996: (A.strecke_licht() if drei.LOOK else S.licht(44.0, 118.0)); A.strecke_bild(cam, t)
                else: R.begin(cam, fog=0.0)
            elif T_EIN < t and not zeit_deckt and (bm is None or bm < 46000.0):
                S.licht(48.0, 150.0); tw = t - self.T_W + 2 * A.TZ; A.melde_vor(tw); self.schatten_s(cam, t); S.bild(cam, t); A.leben(t); A.melde_bild(tw); A.bahnhof_bild(t, t - self.T_AB)
            else: R.begin(cam, fog=0.0)
        else:
            welt = (bm is None or bm < 8200.0) and t > 120.6 and not (st is not None and st[2] >= 0.996)
            if welt:
                M.licht(); self.schatten_m(cam); gr, sta, hell = None, 0.0, None
                for (a, b, m, hl) in ((129.1, 131.1, M.los < 1 / 3, 0), (131.2, 132.8, (M.los > 0.36) & (M.los < 0.62), 1), (132.9, 136.7, M.los2 < 0.7, "ung")):
                    s_ = auf(t, a, b, 0.3)
                    if s_ > 0: gr, sta, hell = m, s_, hl
                M.bild(cam, t, gr, sta, farbe=(1.5, 1.65, 2.0) if hell == 1 else (1.9, 1.35, 0.45), hell=hell)
                pa = auf(t, 141.5, 143.4, 0.4)                                             # die Pickelhaube, die sie NICHT bekamen: erscheint ueber Wenzls Kopf und vergeht
                if pa > 0: w_ = M.wenzl; R.draw(M.m_pickel, I.place(w_[0], w_[1], 1.625 + 0.22 * ease(ramp(t, 142.5, 143.4)), -math.pi / 2), alpha=0.6 * pa, emis=0.25, depth_write=False)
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
                if ZT is not None: ZT.legen(o, a0, 1.0)                                         # Runde 12: Zeitungsausschnitt „Der Feind“ aus a_brief, bildgleich uebernommen
                else: o.plate((690, 930, 1230, 1022), a0, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a0, "m", 6.0, shadow=False)
            a = ka * ramp(t, 78.4, 79.0); sp = px(*SCHW); dp = px(*DOVER); aw = a * (1 - ramp(t, T_EIN, T_EIN + 1.0)); name(o, px(-1.3, 52.7), "ENGLAND", ROT, aw, 30); name(o, px(10.4, 51.4), "GERMANY", GRAU, aw, 26)
            o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] + 10), "WENZL · SCHWANDORF", "Inter-Bold.otf", 24, AMBER, a, "l", 2.0)
            if t < 86.3:
                B = bez(sp, dp, 0.05); KG.weg(o, B, ease(ramp(t, 80.3, 81.9)), AMBER, aw); KG.ankunft(o, dp, t, 81.8, ROT, aw); a = aw * ramp(t, 81.7, 82.1); m = B[20]
                o.plate((m[0] - 105, m[1] - 80, m[0] + 105, m[1] - 26), a); o.text((m[0], m[1] - 70), f"≈ {int(round(KG.km(SCHW, DOVER) / 10.0)) * 10} KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
                a = aw * ramp(t, 83.6, 84.0); q = px(-1.3, 52.7); o.plate((q[0] - 150, q[1] + 44, q[0] + 150, q[1] + 104), a, border=ROT); o.text((q[0], q[1] + 56), "THE ENEMY", "Inter-Bold.otf", 30, ROT, a, "m", 4.0, shadow=False)
        # ---- 87–102,6 Meldestelle und Bahnhof: nur benennen
        if 86.5 < t < 103.2:
            KG.tafel(o, "DRAFT AGE: 20", "GERMAN ARMY, 1914", auf(t, 87.0, 90.9))
            tx, ty, tz = A.tisch; KG.schild(o, (tx, ty, tz + 3.4), "VOLUNTEERS REPORT HERE", auf(t, 88.9, 91.1) * 0.9, -150, -70, 24, TEXT)
            pw = tuple(A.W((0.8, 0.0, 1.22))); qw = cam.px(pw)                              # der Punkt sitzt auf Wenzls OBERKOERPER (Runde 3), die Tafel steht darueber frei
            KG.schild(o, pw, "JOSEF WENZL · 18", auf(t, 91.9, 94.3), 210, -170 if qw is None else max(-170.0, 80.0 - qw[1]), 28, AMBER, sub="MOST LIKELY A VOLUNTEER")
            KG.tafel(o, "AUGUST 1914", "SCHWANDORF STATION", auf(t, 96.6, 100.1))
            KG.tafel(o, "“HOME BY CHRISTMAS”", "CHALKED ON THE CARRIAGES THAT SUMMER", auf(t, 100.4, 102.7))
        # ---- 102,6–106,2 Zeitstrahl: 145 Tage bis Heiligabend (deckt 103,5–105,4 voll: darunter wechselt die Kamera in die Hoehe)
        za = ramp(t, 102.6, 103.4) * (1 - ramp(t, 105.4, 106.2))                                 # 0,8 s ein und aus: die grosse dunkle Flaeche soll nicht aufblitzen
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
            ka = 1.0; loch = lambda px: (*px(*(SCHW if wo == "s" else MUC))[:2], 1e7, st[2])       # die Karte legt sich als Ganzes ueber das Bild / gibt es als Ganzes frei
            if ka > 0.004:
                im, px = karten.bayern_bild(self.K, *st[1]); KG.karte_legen(o, im, ka, loch(px)); kb = ka * st[2]; sp, mp = px(*SCHW), px(*MUC); fern = kb if wo == "s" else kb * ramp(bm, 60000.0, 150000.0)
                mu = kb * (ramp(t, 108.9, 109.4) if t < 130 else 1.0); o.dot(mp, 7, AMBER, mu, outline=(255, 255, 255)); o.text((mp[0] + 16, mp[1] - 40), "MUNICH", "Inter-Bold.otf", 26, AMBER, mu, "l", 2.5)
                if t < 130:
                    a = fern * (1 - ramp(t, 120.4, 121.2)); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.text((sp[0] + 16, sp[1] - 14), "SCHWANDORF", "Inter-Bold.otf", 24, AMBER, a, "l", 2.0)
                    Bm = weg_glatt([px(*q_)[:2] for q_ in ROUTE_SM]); um = zug_weg(t); karten.gleis(o, Bm, a); KG.ankunft(o, mp, t, 113.1, AMBER, a)      # Bahnstrecke; das Zugsymbol faehrt sie sichtbar ab
                    q = KG.auf_weg(Bm, um); q0 = KG.auf_weg(Bm, max(0.0, um - 0.02)); q1 = KG.auf_weg(Bm, min(1.0, um + 0.02)); aq = a * (1 - ramp(t, 113.5, 114.1))
                    karten.zugsymbol(o, q, (q1[0] - q0[0], q1[1] - q0[1]), t, aq, 1.35, faehrt=min(1.0, 8.0 * (1.0 - um)))
                    o.plate((q[0] - 160, q[1] - 22, q[0] - 54, q[1] + 22), aq * 0.92); o.text((q[0] - 148, q[1] - 13), "WENZL", "Inter-Bold.otf", 24, AMBER, aq, "l", 2.5, shadow=False)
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
                if t > 140: karten.zug_muenchen_lechfeld(o, t, px, kb)                                 # Gleis und Zugsymbol nach Lechfeld (gemeinsam mit e_lechfeld, Abfahrt 150,6)
        # ---- 124–150,6 Schulhof und Koenig: nur benennen
        if 124.0 < t < 151.0:
            for (a0_, a1_, ti, unt) in ((124.6, 128.9, "3,000 MEN", "HOUSED IN SCHOOLS"), (129.1, 131.1, "1 IN 3", "FROM A FARM"), (131.2, 132.8, "CRAFTSMEN", None), (132.9, 136.8, "7 IN 10", "NO MILITARY TRAINING"), (137.3, 139.0, "MOST ARE AROUND 25", None),
                                    (148.0, 151.0, "8 OCTOBER 1914", "THE KING SEES THEM OFF")):
                KG.tafel(o, ti, unt, auf(t, a0_, a1_, 0.3))
            KG.schild(o, (0.0, 56.0, 26.0), "A SCHOOL AS BARRACKS", auf(t, 125.6, 128.9) * 0.9, -330, -40, 24, TEXT)
            w_ = M.wenzl; KG.schild(o, (w_[0], w_[1], 1.20), "JOSEF WENZL · 18", auf(t, 139.3, 141.3), -330, 60, 28, AMBER, sub="ONE OF THE YOUNGEST")       # Punkt auf dem Oberkoerper
            k_ = M.koenig; KG.schild(o, (k_[0], k_[1], k_[2] + 1.78), "LUDWIG III", auf(t, 148.9, 151.0), 150, -110, 28, AMBER, sub="KING OF BAVARIA")
        ue = ramp(t, 150.3, 151.8); return R.end(o.im if o.used else None, bloom=bloom - 0.05 * ue, thr=1.0, vig=vig - 0.05 * ue, fade=1.0)      # e_lechfeld uebernimmt mit bloom 0,4 / vig 0,3

if __name__ == "__main__":
    drei.run(Szene())
