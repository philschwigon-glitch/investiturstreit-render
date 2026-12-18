"""a_brief – Der Brief (0:00–1:16,2). Zeiten = Sekunden der Aufnahme (aus dem Ton gemessen: quellen/wortzeiten-0-100s.json).
Einstellungen (Runde 3: Kamerawege wie in Video 11, aber frueher weit hinein und laenger auf den Haltepunkten; kein Schnitt ausser dem Zeitsprung Nacht -> Tag bei 24,5 s):
  0–9,3    Unterstand, 28.12.1914 nachts: schreibende Hand („Liebe Eltern!“), Rueckfahrt zur Halbnahen durch die Schnittflaeche
  9,3–15,7 Kartenflug HINAUS (Unterstand -> Stellung -> Frontabschnitt -> Europakarte); die rote Linie im Gelaende und die rote Linie der Karte
           liegen deckungsgleich (Kartenlinie im Modellbereich = front._D), die Karte blendet darueber ein; am Horizont fernes Flackern der Front (front.py)
  14,8–17,2 Karte: Weg des Briefs nach Schwandorf, ≈ 700 km
  17,2–23,1 Kartenflug HINEIN zurueck zum Schreiber (Josef Wenzl, Namenstafel), langsame Zufahrt bis 24,6
  24,5–33  26.12. bei Tag: Posten an der Brustwehr, Kraehen an den verschneiten Gefallenen im Niemandsland (graben.py), EIN Bogen hinauf, bis beide Linien
           zu sehen sind; Karte, Datum laeuft zurueck zum 1. August
  35,9–45,2 Kartenflug HINEIN nach Schwandorf: bei 39 s schon ~1,3 km ueber der Stadt, 39,5–41 Ortsnamen, 41–44,8 langsam ueber den Markt hinab
            bis vor den Mobilmachungs-Anschlag
  45,2–47,5 Anschlag MOBILIZATION steht lesbar im Bild (Kamera rueckt nur noch sehr langsam nach)
  47,5–52,0 Kamera steigt, loest sich vom Anschlag, ueber Josef Wenzls Schulter hinein in die kleine Europakarte der Zeitung
  51,5–76,2 die Zeitungskarte wird deckungsgleich zur Buendniskarte; 53,1–56,7 bei Sarajevo zwei Bildmedaillons (Gavrilo Princip, Franz Ferdinand); „THE ENEMY“.
BILDQUELLEN Medaillons: bilder/medaillon-princip.png und bilder/medaillon-franz-ferdinand.png sind Ausschnitte der Portraets des Sarajevo-Films
(../sarajevo-1914/bilder/portraet-5-princip.png, portraet-franz-ferdinand.png; Herkunft dort in quellen/QUELLEN.md: Princip nachgezeichnet nach dem Haftfoto
auf Wikimedia Commons, Franz Ferdinand ein erzeugtes Bild – also KEIN zeitgenoessisches Foto; Lizenzpruefung der Vorlagen dort noch offen).
ANNAHMEN: Wenzl am 1.8.1914 auf dem Schwandorfer Markt mit Zeitung (nicht belegt; Sinnbild fuer „he can read in the paper“); „Schwandorfer Tagblatt“ als Titel
(ein Blatt dieses Namens ist fuer 1914 nicht geprueft); Anschlagtext sinngemaess; Bahnlinien/Fluesse der Umgebungskarte von Hand eingetragen (Lage auf ~2 km);
Verlauf der Westfront grob; Unterstand/Graben siehe front.py, graben.py.
RUNDE 7e (alles hinter drei.LOOK): Umgebungsschatten nach Kameraabstand (kein dunkler Hof um die Hand), Nachtlicht aussen etwas heller, Orte im Kartenflug
(Ypern, Lille, Bruessel, Calais, Gent, Arras – Lage auf ~1 km; Ypern westlich, Lille oestlich der Front = Stand Ende 1914), Marktlicht und Laub gedaempft.
ANNAHME Licht Markt: Sonnenstand (24 Grad hoch, Suedwest) ist ein Bildentscheid aus Runde 3 und passt nicht genau zur Uhrzeit des Anschlags (Mobilmachung ab ca. 17 Uhr bekannt).
Runde 9 (Nutzer-Rueckmeldung, nur neuer Look): Schneefahrt 24,5–34 s langsamer und flacher (Karte blendet erst 33,3–34,0 s ein); Unterstand und Markt wieder heller; Schattierung (AO) in Nahaufnahmen weicher,
weil ihr Rauschen auf dem glatten Kopf flimmerte; Pflaster am Anschlagbrett blendet aus der Hoehe aus. ANNAHME Schneefeld (graben.py): Ackerfurchen, zugefrorener Graben mit Schilf und Kopfweiden sind sinnbildlich
fuer flandrisches Ackerland, kein belegter Ort.
Nacht 28.12. ohne Schnee: Tauwetter/Regen nach dem Frost der Weihnachtstage (so in britischen und deutschen Berichten; Schneelage am 26.12. duenn).
RUNDE 12 (Rueckmeldung quellen/runde12-rueckmeldung.md, Teil 1):
  15,7–24,4 KEIN Hineinflug mehr zum Schreiber: die Karte bleibt bis „two days earlier“ (Blende 24,2–24,8 in den 26.12.). Auf der Karte: Schwandorf bei „Schwandorf“ (14,3),
            rechts die Eltern als Lupe (16,4; Beispielbild im Stil eines Atelierfotos, sepia, Koepfe ohne Gesicht), die gelbe Linie erst bei „seven hundred kilometers“
            (17,2–18,5), Wenzl als Punkt an der Front mit Lupe (er schreibt, 19,5) und Steckbrief (21,5; Alter ab „eighteen“ 22,95).
  32,9–42,8 EIN Zeitstrahl oben mittig: grosses Datum 28 DECEMBER 1914 laeuft 34,0–40,2 zurueck bis 1 AUGUST 1914 („August first“ 40,19); kein gelber Strich mehr.
            Der Kartenflug nach Schwandorf beginnt schon bei 33,6 (vorher 35,9) und ist dadurch langsamer; die runde Oeffnung zeigt frueher Gelaende (2,2 km statt 0,9 km).
  74,7–76,2 „the enemy“ als Zeitungsausschnitt ueber der Buendniskarte (zeitung.py), die Karte bleibt.
RUNDE 15 (Nutzer): Zoom in die Karte nach Schwandorf 2 s schneller (Stadtbild wie bisher bei 39,0 jetzt bei 37,0), danach 37,6–42,3 wie bisher 39,6–44,3 (nur 2 s frueher),
  die Fahrt zwischen den Leuten auf den Anschlag zu dauert 42,3–46,7 statt 44,3–46,7; ab 46,7 alles unveraendert (Umrechnung zeit_alt()).
  ANNAHMEN Runde 12: Die Namen der Eltern sind in den Quellen des Projekts und in einer Websuche nicht zu finden -> „HIS PARENTS“ ohne Namen; ihr Bild ist ein
  Beispielbild (Kleidung um 1914, Atelieraufnahme), kein Portraet. Steckbrief nur mit Belegtem: Alter 18 (Sprecher), aus Schwandorf (Brief an die Eltern dort),
  Gefreiter (Sprecher 9:07 „Lance Corporal“; Quellenzitat „Gefreiter Josef Wenzl“), 2. Kompanie, 16. Bayer. Reserve-Infanterie-Regiment (Sprecher 1:50, 2:00).
RUNDE 16 (Leiter-Durchsicht: Anfang zu dunkel): nur Licht und Datumstafel, Kamerawege und Zeiten unveraendert. Im Hauptbild 0–13,4 s ist die Nacht nach Kameraabstand heller
  (Umgebungslicht 1,22 -> bis ~2,4 zwischen ~3 m und ~40 m, Himmel/Dunst mit; ab ~700 m – vor dem Einblenden der Karte 13,5 s – wieder genau wie bisher; die Lupe 19,5–24,4 s unveraendert).
  ANNAHME: Am 28.12.1914 stand ein zunehmender Mond (Alter ~11 Tage, nachgerechnet aus dem mittleren synodischen Monat) – hinter der angenommenen Bewoelkung
  (Tauwetter/Regen, s. o.) ein diffus aufgehellter Nachthimmel; die Helligkeit ist ein Bildentscheid (Lesbarkeit), kein Beleg fuer klare Sicht.
  Datumstafel (tafel_anfang): groesser (40/24 px), zweite Zeile „AT THE FRONT · BELGIUM“ waechst ab „written“ (10,8 s) weich aus der Tafel statt eines Sprungs bei 11,2 s; steht bis 13,4 s."""
import math, datetime
from scipy.interpolate import PchipInterpolator
import numpy as np
from PIL import Image
import drei, gemein as KG, front, graben, schwandorf as SW, stadtleben as SL, zeitung as ZT
from drei import Cam, Overlay, ramp, pulse, ease, AMBER, TEXT

ROT, GRAU, HELL = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224)
import os as _os
RUNDE12 = _os.environ.get("A_BRIEF_R11") is None                                            # Runde 12 (Karte bleibt 15,7–24,4, Zeitstrahl, frueherer Flug); A_BRIEF_R11=1 = Fassung Runde 11
FLUG0 = 33.6 if RUNDE12 else 35.9                                                           # Beginn des Kartenflugs nach Schwandorf (= Wechsel der Welt unter der voll deckenden Karte)
# Runde 15 (Nutzer): der Zoom in die Karte nach Schwandorf (bisher 33,6–39,6, jetzt 33,6–37,6) ist 2 s schneller fertig (der Stand von bisher 39,0 s ist jetzt bei 37,0 s), die gewonnenen 2 s bekommt die Fahrt zwischen den Leuten auf den Anschlag zu
# (vorher 44,3–46,7, jetzt 42,3–46,7). Zeitumrechnung Filmzeit -> Zeit des bisherigen Kamerawegs: Tempofaktor weich 1 -> 1,63 -> 1 (33,6–37,6) und 1 -> 0,44 -> 1 (42,3–46,68);
# ab 46,68 s und vor 33,6 s unveraendert (Sprecher, Tafeln und Zeitstrahl behalten ihre Zeiten). Reine Funktion der Zeit (feste Tabelle).
def _platte(t, a, b, r):
    return (0.5 - 0.5 * np.cos(np.pi * np.clip((t - a) / r, 0, 1))) * (0.5 - 0.5 * np.cos(np.pi * np.clip((b - t) / r, 0, 1)))
_ZT = np.linspace(33.6, 46.68, 13081); _ZR = 1.0 + (2.0 / (37.6 - 33.6 - 0.8)) * _platte(_ZT, 33.6, 37.6, 0.8) - (2.0 / (46.68 - 42.3 - 0.8)) * _platte(_ZT, 42.3, 46.68, 0.8)
_ZU = 33.6 + np.concatenate(([0.0], np.cumsum(0.5 * (_ZR[1:] + _ZR[:-1]) * np.diff(_ZT)))); _ZU = 33.6 + (_ZU - 33.6) * (46.68 - 33.6) / (_ZU[-1] - 33.6)
def zeit_alt(t):
    """Filmzeit -> Zeitpunkt des bisherigen Kamerawegs (Runde 15); ausserhalb 33,6–46,68 identisch."""
    return t if t <= 33.6 or t >= 46.68 else float(np.interp(t, _ZT, _ZU))
K = KG.Karte1914
FRONT_LL = (front.LON0 + front.UNTERSTAND[0] / front.MX, front.LAT0 + front.UNTERSTAND[1] / front.MY); SCHW = (12.109, 49.327)
# Westfront Ende 1914, grob (Kueste – Ypern – Arras – Noyon – Reims – Verdun – Vogesen – Schweizer Grenze); Naeherung, siehe annahmen-modell.md
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
STAEDTE = [(13.40, 52.52), (11.58, 48.14), (9.99, 53.55), (6.96, 50.94), (8.68, 50.11), (13.74, 51.05), (12.37, 51.34), (9.18, 48.78), (11.08, 49.45), (9.73, 52.37), (8.80, 53.08), (20.51, 54.71), (17.03, 51.11), (14.55, 53.43),
           (18.65, 54.35), (7.75, 48.58), (6.18, 49.12), (10.13, 54.32), (11.63, 52.13), (7.47, 51.51), (6.78, 51.23), (8.40, 49.01), (9.93, 49.79), (12.10, 49.02), (10.90, 48.37), (16.93, 52.41), (11.03, 50.98), (8.24, 50.08), (7.01, 51.46),
           (10.52, 52.27), (13.06, 52.40), (12.13, 54.09), (9.48, 51.31), (7.63, 51.96), (8.53, 52.03), (12.92, 50.83), (19.02, 50.26), (18.00, 53.12), (21.0, 53.78), (7.60, 50.36), (6.08, 50.78), (10.0, 48.40), (8.47, 49.49), (12.109, 49.327)]

def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]
    return (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b
def pfeil(o, P, anteil, col, breite=4.0, alpha=1.0, luecke=0.0):
    if anteil <= 0.02 or alpha <= 0.004: return
    P = np.asarray(P, float); e = KG.strich(o, P, anteil, col, breite, alpha, luecke); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); u = s[-1] * min(1.0, anteil)
    q = np.array((np.interp(max(0.0, u - 8.0), s, P[:, 0]), np.interp(max(0.0, u - 8.0), s, P[:, 1]))); d = np.array(e) - q; d /= max(1e-6, np.linalg.norm(d)); n = np.array((-d[1], d[0])); L = 5.0 * breite
    sp = np.array(e) + d * L * 0.55; a, b = np.array(e) - d * L * 0.45 + n * L * 0.5, np.array(e) - d * L * 0.45 - n * L * 0.5
    lay = o._layer(); from PIL import ImageDraw; ImageDraw.Draw(lay).polygon([tuple(v * drei.QS) for v in (sp, a, b)], fill=(*col, int(255 * alpha))); o.im.alpha_composite(lay); o.used = True
def name(o, xy, s, col=HELL, alpha=1.0, size=22):
    o.text(xy, s, "Inter-Bold.otf", size, col, alpha, "m", 2.5)

# Umgebung von Schwandorf auf der Karte beim Hineinflug (damit die Phase zwischen Europakarte und Stadt nicht einfarbig ist): Fluesse, Bahnlinien (Stand 1914), Orte
U_FLUSS = [[(12.16, 49.68), (12.19, 49.56), (12.18, 49.45), (12.15, 49.39), (12.143, 49.354), (12.118, 49.340), (12.100, 49.332), (12.075, 49.330), (12.052, 49.325), (12.04, 49.29), (12.04, 49.21), (11.96, 49.16), (11.98, 49.08), (12.02, 49.02)],          # Naab
           [(12.84, 49.20), (12.66, 49.22), (12.52, 49.19), (12.40, 49.23), (12.27, 49.20), (12.13, 49.12), (12.10, 49.03)],                                                         # Regen
           [(11.80, 49.60), (11.86, 49.44), (11.90, 49.35), (11.92, 49.27), (11.96, 49.16)]]                                                                                         # Vils
U_BAHN = [[(12.10, 49.02), (12.12, 49.12), (12.07, 49.20), (12.105, 49.318), (12.14, 49.39), (12.18, 49.45), (12.17, 49.56), (12.16, 49.68)],                                        # Regensburg – Schwandorf – Weiden
          [(12.105, 49.318), (11.98, 49.38), (11.86, 49.44), (11.74, 49.50), (11.43, 49.51), (11.08, 49.45)],                                                                         # Schwandorf – Amberg – Nuernberg
          [(12.105, 49.318), (12.30, 49.27), (12.52, 49.19), (12.66, 49.22), (12.84, 49.31), (13.38, 49.75)]]                                                                         # Schwandorf – Cham – Furth – Pilsen
U_ORT = [(12.10, 49.02, "REGENSBURG", 1), (11.86, 49.44, "AMBERG", 1), (11.08, 49.45, "NUREMBERG", 1), (12.16, 49.68, "WEIDEN", 1), (12.66, 49.22, "CHAM", 1), (12.18, 49.45, "NABBURG", 0), (12.04, 49.21, "BURGLENGENFELD", 0),
         (11.58, 48.14, "MUNICH", 1), (13.38, 49.75, "PILSEN", 1), (11.58, 49.95, "BAYREUTH", 1), (12.57, 48.88, "STRAUBING", 0), (11.43, 48.76, "INGOLSTADT", 0)]

class Szene:
    name = "a_brief"; A0 = 0.0; DUR = 76.2; out = "a_brief.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.S = S = SW.Schwandorf(R); self.L = L = SL.Stadtleben(S); self.G = G = graben.Graben(R, F); self.K = K(); self._k = {}; self._sonne = None; W = F.W
        bl = F.blatt_o; L.wagen_phase = 97.0                                                # das Fuhrwerk zieht waehrend des Anflugs rechts am Hauptanschlag vorbei
        # 0–9,3: Grossaufnahme der schreibenden Hand, Rueckfahrt bis zur Halbnahen von vorn (durch die Schnittflaeche); von dort der Kartenflug hinaus und spaeter wieder herein
        self.u_f = (W(1.9, 1.02, -1.0), 2.7, -45.0, 7.0, 38.0)
        self.k_a = [(0.0, (bl[0] + 0.05, bl[1] - 0.02, bl[2], 0.50, 90.0, 72.0, 38.0)), (2.8, (bl[0] + 0.04, bl[1] - 0.03, bl[2], 0.56, 84.0, 66.0, 38.0)), (5.3, (*W(1.98, 1.03, -1.10), 0.95, 42.0, 36.0, 38.0)),
                    (7.6, (*W(1.80, 1.04, -0.90), 1.75, -12.0, 13.0, 38.0)), (9.3, (*self.u_f[0], *self.u_f[1:]))]
        self.fl_f = KG.Kartenflug(FRONT_LL, (F.x0, F.y0, F.z0), (7.6, 50.25), 13.5, self.u_f, b_karte=(9000.0, 2600.0), b_kipp=(20000.0, 4.0))
        l0 = math.log(KG.dist_m(self.fl_f.b0, 38.0)); l1 = math.log(self.u_f[1]); self._lf0 = l0
        TA = [(9.3, l1), (9.9, 1.10), (10.5, 1.5), (11.1, 2.2), (11.7, 3.1), (12.3, 4.2), (12.9, 5.4), (13.4, 6.6), (13.9, 8.0), (14.3, 9.5), (14.7, 11.2), (15.1, 12.7), (15.4, l0 - 0.24), (15.7, l0)]
        TE = [(17.2, l0), (17.5, l0 - 0.19), (17.9, 12.6), (18.3, 11.2), (18.7, 9.6), (19.2, 8.0), (19.8, 6.5), (20.4, 5.1), (21.0, 3.8), (21.6, 2.6), (22.1, 1.7), (22.6, 1.15), (23.1, l1)]
        self._lf_aus = PchipInterpolator([a for a, b in TA], [b for a, b in TA]); self._lf_ein = PchipInterpolator([a for a, b in TE], [b for a, b in TE])
        self.front_ll = [(2.75, 51.14), (2.93, 50.90), (2.93, 50.86)] + [(front.LON0 + x / front.MX, front.LAT0 + y / front.MY) for x, y in F.dl] + WESTFRONT[5:]; self.front_n = (3, 3 + len(F.dl))
        self.front_w = [(float(x), float(y), float(F.h(x, y)) + 1.2) for x, y in F.dl]
        # 24,5–33: der 26. Dezember bei Tag – nah vor Wenzl und den Posten an der Brustwehr (von vorn, schraeg), dann zurueck und hoch, bis beide Linien zu sehen sind
        # (Blick ueber die Schulter nach Westen in die tiefe Sonne; dann EIN ruhiger Bogen: die Kamera kreist nach links und steigt, bis beide Linien zu sehen sind)
        g = G.wenzl; da = (math.sin(math.radians(252.0)), math.cos(math.radians(252.0)))
        self.k_e = [(24.4, (g[0] + da[0] * 5.0, g[1] + da[1] * 5.0, g[2] - 0.05, 7.3, 252.0, 3.0, 38.0)), (27.4, (g[0] + da[0] * 6.0, g[1] + da[1] * 6.0 - 1.0, g[2] - 0.4, 15.0, 241.0, 11.0, 38.0)),
                    (29.2, (F.x0 - 14.0, F.y0 - 6.0, F.z0, 70.0, 228.0, 26.0, 38.0)), (31.0, (F.x0 - 62.0, F.y0 - 5.0, F.z0, 190.0, 210.0, 42.0, 38.0)), (33.3, (F.x0 - G.ab / 2, F.y0, F.z0, 330.0, 190.0, 54.0, 38.0))]
        if drei.LOOK:                                                                              # Runde 9 (Nutzer: Fahrt zu schnell nach oben): laengerer, flacherer Aufstieg bis 34,2 s, Endhoehe 140 m statt 330 m; die Karte kommt 0,8 s spaeter
            self.k_e = [self.k_e[0], (27.6, (g[0] + da[0] * 6.0, g[1] + da[1] * 6.0 - 1.0, g[2] - 0.4, 13.0, 242.0, 10.0, 38.0)), (30.0, (F.x0 - 9.0, F.y0 - 5.0, F.z0, 30.0, 231.0, 18.0, 38.0)),
                        (32.2, (F.x0 - 30.0, F.y0 - 5.0, F.z0, 70.0, 216.0, 29.0, 38.0)), (34.2, (F.x0 - G.ab * 0.42, F.y0 - 2.0, F.z0, 140.0, 201.0, 41.0, 38.0))]
        self.brit = G.p_brit; self.deut = G.p_deutsch
        # 35,9–48,4: EINE Bewegung aus der Karte hinab ueber die Stadt, weiter auf den Markt und zwischen die Leute vor dem Hauptanschlag (Blick den Platz hinauf zur Kirche);
        # der Verlauf des Abstands ist eine monotone Kurve (kein Halt ueber der Stadt), danach Fahrt zu Wenzl und in die Zeitungskarte
        AZ = math.degrees(math.atan2(-L.t_f[0], -L.t_f[1])); self.u_o = (L.plakat, 4.0, AZ, 2.0, 36.0)
        self.fl_o = KG.Kartenflug(SCHW, (SW.KERN[0], SW.KERN[1], 365.0), (7.6, 50.25), 13.5, self.u_o, b_karte=(45000.0, 9000.0), b_kipp=(5200.0, 13.8)); self.KF = {K.D: (GRAU, 0.55), K.B: (HELL, 0.25)}
        d0 = KG.dist_m(self.fl_o.b0, 36.0); l0_ = math.log(d0)
        if RUNDE12:                                                                         # Runde 12: Flug beginnt bei 33,6 (mit dem Zeitstrahl), langsamer durch die Kartenhoehen, ab 40 s ruhiger ueber der Stadt
            TD = [(FLUG0, l0_), (FLUG0 + 0.35, l0_ - 0.06), (FLUG0 + 0.8, l0_ - 0.32), (34.9, 12.95), (35.5, 12.05), (36.1, 11.1), (36.7, 10.15), (37.3, 9.25), (37.9, 8.45), (38.5, 7.75), (39.1, 7.12), (39.8, 6.50),
                  (40.6, 5.86), (41.4, 5.22), (42.2, 4.52), (42.95, 3.80), (43.6, 3.15), (44.15, 2.66), (44.5, 2.42), (44.8, 2.30), (45.3, math.log(7.2)), (45.75, math.log(6.0)), (46.68, math.log(4.85))]
        else:
            TD = [(35.9, l0_), (36.2, l0_ - 0.07), (36.55, l0_ - 0.45), (36.85, 12.4), (37.3, 11.0), (37.75, 9.6), (38.2, 8.2), (38.6, 7.2), (39.2, 6.5), (40.0, 5.8), (41.0, 4.98), (42.0, 4.16),
                  (43.0, 3.36), (43.8, 2.78), (44.4, 2.45), (44.8, 2.30), (45.3, math.log(7.2)), (45.75, math.log(6.0)), (46.68, math.log(4.85))]   # bei 38,6 s schon 1,3 km ueber der Stadt; ab 40 s langsam hinab
        self._ld = PchipInterpolator([a for a, b in TD], [b for a, b in TD]); self._ld0 = math.log(d0)
        zb = L.zbild; el = math.degrees(math.asin(float(zb[1][2]))); waz = L.wenzl_az; ld = lambda q: float(self._ld(q))
        # Fahrt vom Anschlag zu Wenzl und in die Zeitung: loest sich ab 44,8 aus dem Anflug; 45,75–46,7 fast stehend vor dem Anschlag (6 m -> 4,85 m), Ziel wandert vom Anschlag (0) zum Zeitungsbild (1); Spalten: t, Zielanteil, ln Abstand, Azimut, Hoehenwinkel, Bildwinkel
        ZL = math.log(zb[2] / 2 / math.tan(math.radians(19.0)))
        KZ = [(44.4, 0.0, ld(44.4), AZ, 2.0, 36.0), (44.6, 0.0, ld(44.6), AZ, 2.0, 36.0), (44.8, 0.0, ld(44.8), AZ, 2.0, 36.0), (45.3, 0.03, math.log(7.2), AZ - 0.3, 6.5, 36.0), (45.75, 0.075, math.log(6.0), AZ - 0.9, 10.5, 36.1), (46.68, 0.16, math.log(4.85), AZ - 2.2, 16.0, 36.2), (47.54, 0.45, math.log(2.95), AZ - 7.0, 29.0, 36.6), (48.40, 0.72, math.log(1.85), waz + 14.6, 42.0, 37.0),
              (49.26, 0.90, math.log(1.17), waz + 9.6, 55.5, 37.4), (50.0, 0.975, math.log(0.78), waz + 5.1, 69.5, 37.8), (50.74, 1.0, math.log(0.50), waz + 1.6, 82.0, 38.0), (51.23, 1.0, math.log(0.378), waz + 0.4, 78.5, 38.0),
              (51.6, 1.0, ZL + 0.068, waz, el, 38.0), (51.85, 1.0, ZL + 0.012, waz, el, 38.0), (52.0, 1.0, ZL, waz, el, 38.0), (52.3, 1.0, ZL, waz, el, 38.0)]      # Blickrichtung steht ab 51,6; der Abstand laeuft unter der Ueberblendung aus
        self._kz = PchipInterpolator([k[0] for k in KZ], [k[1:] for k in KZ]); self._zp = (np.array(L.plakat, float), np.array(zb[0], float))

    def s_o(self, t):
        """Lage im Kartenflug nach Schwandorf (0 = Karte, 1 = vor dem Anschlag)."""
        if RUNDE12: t = zeit_alt(t)                                                         # Runde 15: schnellerer Zoom, laengere Fahrt auf den Anschlag
        if t <= FLUG0: return 0.0
        t = min(t, 46.68)
        return float(np.clip((self._ld0 - float(self._ld(t))) / (self._ld0 - math.log(4.0)), 0.0, 1.0))
    def k_zeitung(self, t):
        """Kamera 46,4–52,0: vom Anschlag ueber Wenzls Schulter in das Zeitungsbild (eine stetige Kurve, schliesst mit Ort und Tempo an den Anflug an)."""
        w, l, az, el, fov = (float(v) for v in self._kz(min(zeit_alt(t) if RUNDE12 else t, 52.3))); a, b = self._zp; return Cam(a + (b - a) * w, math.exp(l), az, el, fov)
    def s_f(self, t):
        """Lage im Kartenflug an der Front: 1 = im Unterstand, 0 = Europakarte (hinaus 9,3–15,7; herein 17,2–23,1). Monotone Kurve des Abstands: nahe am Boden langsam, waehrend des Kippens massvoll."""
        if t <= 9.3 or t >= 23.1 and not RUNDE12: return 1.0
        if 15.7 <= t <= 17.2 or RUNDE12 and t >= 15.7: return 0.0
        return float(np.clip((self._lf0 - float((self._lf_aus if t < 16.5 else self._lf_ein)(t))) / (self._lf0 - math.log(self.u_f[1])), 0.0, 1.0))
    def umgebung(self, o, px, a, bm):
        """Fluesse, Bahnlinien und Orte um Schwandorf auf der Karte (nur waehrend des Hineinflugs, Kartenbreite 25–600 km)."""
        a = a * ramp(-math.log(bm), -math.log(600000.0), -math.log(260000.0))
        if a <= 0.004: return
        k = float(np.clip(1920.0 / bm * 2600.0, 1.0, 9.0))                                    # Strichbreite waechst mit dem Massstab (ein Fluss wird breiter, je naeher man kommt)
        for P in U_FLUSS: KG.strich(o, KG.glatt([px(*q) for q in P], 2), 1.0, (96, 132, 170), 1.2 + 0.9 * k, a * 0.85)
        for P in U_BAHN: Q = [px(*q) for q in P]; KG.strich(o, Q, 1.0, (34, 32, 34), 1.0 + 0.45 * k, a * 0.9); KG.strich(o, Q, 1.0, (222, 214, 196), 0.5 + 0.22 * k, a * 0.9, luecke=5.0 + 1.6 * k)
        gross = ramp(-math.log(bm), -math.log(420000.0), -math.log(200000.0)); klein = ramp(-math.log(bm), -math.log(160000.0), -math.log(90000.0))
        for (lo, la, s, g) in U_ORT:
            b = a * (gross if g else klein); p = px(lo, la)
            if b > 0.004 and -80 < p[0] < 2000 and -40 < p[1] < 1120: o.dot(p, 4.5 + 0.5 * k, (232, 226, 212), b, outline=(30, 30, 34)); o.text((p[0] + 12 + k, p[1] - 12), s, "Inter-Bold.otf", 19, (226, 222, 212), b, "l", 2.0)
    # ------------------------------------------------------------------------------------------------ Karten (einmal gezeichnet, dann nur geblendet)
    def karte(self, key):
        if key not in self._k:
            D, A, RU, Fr, GB, S, B = K.D, K.A, K.RU, K.F, K.GB, K.S, K.B; fl = ("Rhein", "Rhine", "Donau", "Danube")
            if key in ("k1a", "k1b"): r = self.K.bild(7.6, 50.25, 13.5, {D: (GRAU, 0.55), B: (HELL, 0.25)}, bayern=1.0 if key == "k1b" else 0.0, fluesse=fl)
            elif key == "k3": r = self.K.bild(11.6, 51.2, 24.0, {D: (GRAU, 0.85)}, fluesse=fl)
            else:
                n = int(key[1:]); f = {}
                if n >= 1: f[A] = (GRAU, 0.6); f[S] = (HELL, 0.8)
                if n >= 2: f[RU] = (HELL, 0.7)
                if n >= 3: f[D] = (GRAU, 0.95)
                if n >= 4: f[Fr] = (HELL, 0.7)
                if n >= 5: f[B] = (HELL, 0.8)
                if n >= 6: f[GB] = (HELL, 0.7)
                if n >= 7: f.update({k: (ROT, 0.95) for k in (RU, Fr, GB, S, B)})
                r = self.K.bild(11.5, 50.2, 54.0, f)
            self._k[key] = r
        return self._k[key]
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    def medaillon(self, k):
        if not hasattr(self, "_med"): import os; d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bilder"); self._med = [Image.open(os.path.join(d, n)).convert("RGB") for n in ("medaillon-princip.png", "medaillon-franz-ferdinand.png")]
        return self._med[k]
    # ------------------------------------------------------------------------------------------------ Runde 12: Unterstand, Lupen, Steckbrief, Zeitstrahl
    def unterstand(self, cam, t, haupt=False):
        """Der Unterstand bei Nacht (Wenzl schreibt) mit Kamera cam – Hauptbild 0–15,7 s (haupt=True) und Lupenbild auf der Karte (haupt=False, unveraendert)."""
        F, R = self.F, self.R
        p = 0.125 + 0.019 * min(t, 9.0) + 0.006 * max(t - 9.0, 0.0)                                                            # bei 0 s steht „Liebe Eltern! Es klingt kaum g…“
        lin = float(np.clip((math.log(cam.dist) - math.log(14.0)) / (math.log(90.0) - math.log(14.0)), 0, 1)); lin = lin * lin * (3 - 2 * lin)
        ld = math.log(cam.dist)
        if haupt and drei.LOOK:                                                                    # Runde 16: Filmanfang heller (bewoelkte Mondnacht, siehe Kopf); nur nach Kameraabstand, ab ~700 m (13,4 s, vor der Karte) wieder wie bisher
            ex = (0.25 * ramp(ld, math.log(1.6), math.log(3.5)) + 1.0 * ramp(ld, math.log(3.0), math.log(12.0))) * (1.0 - ramp(ld, math.log(40.0), math.log(700.0)))
            F.nachtlicht(1.22 + ex); k_ = 1.0 + 0.9 * ex                                           # bedeckter Himmel und Dunst etwas heller (Mondlicht hinter Wolken)
            e_ = R.env; e_["zenith"] = tuple(c * k_ for c in e_["zenith"]); e_["fogCol"] = tuple(c * k_ for c in e_["fogCol"])
        else: F.nachtlicht((1.22 if drei.LOOK else 1.0) + (0.50 * ramp(ld, math.log(4.0), math.log(30.0)) * (1.0 - ramp(ld, math.log(110.0), math.log(260.0))) if drei.LOOK else 0.0))
        F.bild(cam, t, innen=1.0, linie=lin, schrift=p, fig=F.schreiber(0.40, p), breit=max(0.3, cam.dist * 0.0024), kerze=float(np.clip(0.42 + 0.2 * cam.dist, 0.5, 1.0)))
    def tafel_anfang(self, o, a, u):
        """Runde 16: Datumstafel des Filmanfangs groesser (wie KG.tafel, Titel 40 statt 32 px, Zeile 2 24 statt 21 px) und ohne Sprung: die zweite Zeile
        („written at the front in Belgium“, 10,8 s) waechst weich aus der Tafel (u = 0..1), statt die Tafel bei 11,2 s hart hoeher zu machen; bis 13,4 s (statt 12,6) stehen."""
        QS = drei.QS; g1, g2, t1, t2 = 40, 24, "28 DECEMBER 1914", "AT THE FRONT · BELGIUM"
        f1, f2 = drei.font("Inter-Bold.otf", g1), drei.font("Inter-Medium.otf", g2)
        w1 = (sum(f1.getlength(c) for c in t1) + 1.5 * QS * (len(t1) - 1)) / QS; w2 = (sum(f2.getlength(c) for c in t2) + 0.8 * QS * (len(t2) - 1)) / QS
        w = max(w1, w2) + 60; h = g1 * 1.5 + 8 + 16 + (46 - 8) * u; y1 = 1024; y0 = y1 - h
        o.plate((70, y0, 70 + w, y1), 0.88 * a); o.text((98, y0 + 15), t1, "Inter-Bold.otf", g1, drei.AMBER, a, "l", 1.5, shadow=False)
        if u > 0.004: o.text((100, y0 + 24 + g1 * 1.25), t2, "Inter-Medium.otf", g2, drei.TEXT, a * u, "l", 0.8, shadow=False)
    def _ao(self, cam):
        R = self.R
        if drei.LOOK: nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_
        if drei.LOOK: R.ao_rad = float(0.9 - (0.9 - np.clip(0.22 * cam.dist, 0.05, 0.9)) * (1.0 - ramp(cam.dist, 1.1, 1.9)))
    def lupe_wenzl(self, t):
        """Lupenbild auf der Karte (19,5–24,4): Wenzl schreibt im Unterstand (dieselbe Welt wie 0–15 s), Kamera rueckt kaum merklich naeher."""
        u = ramp(t, 19.0, 24.6); cam = Cam(self.u_f[0], 2.35 - 0.25 * u, -50.0 + 3.0 * u, 9.0, 38.0)
        self.unterstand(cam, t); self._ao(cam); a = self.R.end(None, bloom=0.7, thr=0.85, vig=0.0, fade=1.0); h, w = a.shape[:2]
        return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
    def eltern(self):
        """Beispielbild der Eltern (einmal gerendert): Atelieraufnahme um 1914, Ehepaar stehend vor gemaltem Hintergrund, Saeule mit Topfpflanze; sepia.
        ANNAHME: Kleidung/Haltung typisch fuer eine Kleinstadt-Atelieraufnahme; die Eltern sind nicht abgebildet und ihre Namen nicht bekannt."""
        if getattr(self, "_eltern", None) is not None: return self._eltern
        import innen as I
        from drei import Geo
        R = self.R; Z = 3000.0; X0, Y0 = self.F.x0, self.F.y0; g = Geo()
        g.box((-1.6, -2.6, -0.05), (1.4, 2.6, 0.0), (0.34, 0.26, 0.20))                                                      # Dielen
        for k in range(14): g.box((-1.6, -2.6 + 0.37 * k, 0.0), (1.4, -2.6 + 0.37 * k + 0.05, 0.04), (0.28, 0.21, 0.16))
        g.box((-1.70, -2.6, 0.0), (-1.62, 2.6, 3.4), (0.62, 0.60, 0.55))                                                      # gemalter Hintergrund (Leinwand)
        for k in range(5): g.box((-1.62, -2.0 + 0.9 * k, 0.9 + 0.3 * (k % 2)), (-1.60, -1.4 + 0.9 * k, 2.6 - 0.2 * (k % 3)), (0.56, 0.55, 0.50))   # Wolkenflecken des Hintergrunds
        g.box((-1.6, -2.6, 0.0), (-1.4, 2.6, 0.12), (0.30, 0.24, 0.18))                                                       # Fussleiste
        I.limb(g, (-0.55, 0.95, 0.0), (-0.55, 0.95, 1.02), 0.13, 0.11, (0.72, 0.70, 0.64), 12)                                  # Saeule (Atelierrequisit)
        g.box((-0.74, 0.76, 1.02), (-0.36, 1.14, 1.08), (0.70, 0.68, 0.62)); I.limb(g, (-0.55, 0.95, 1.08), (-0.55, 0.95, 1.26), 0.10, 0.13, (0.52, 0.32, 0.22), 10)
        for k in range(7): a_ = k * 0.9; g.sphere((-0.55 + 0.16 * math.cos(a_), 0.95 + 0.16 * math.sin(a_), 1.36 + 0.06 * (k % 3)), 0.13, (0.30, 0.36, 0.22), 0.0, 8, 6)
        g.box((-1.0, -1.25, 0.0), (-0.55, -0.80, 0.46), (0.36, 0.24, 0.16)); g.box((-1.0, -1.25, 0.46), (-0.96, -0.80, 1.0), (0.36, 0.24, 0.16))   # Stuhl
        v = SL.nah("herr3", art=5, h=1.72, bart="schnauz", hutart="", coat=(0.18, 0.17, 0.18), legs=(0.15, 0.15, 0.16), hair=(0.30, 0.26, 0.22))
        m = SL.nah("frau", art=2, h=1.60, coat=(0.24, 0.21, 0.22), legs=(0.20, 0.18, 0.18))
        I.put(g, v, -0.15, -0.33, 0.0, math.radians(-8.0)); I.put(g, m, -0.02, 0.30, 0.0, math.radians(8.0))
        me = R.mesh(g)
        env, lights = R.env, R.lights
        R.env = dict(sunDir=(0.55, -0.45, 0.70), sunCol=(1.05, 0.98, 0.88), skyCol=(0.55, 0.55, 0.56), gndCol=(0.30, 0.27, 0.24), fogCol=(0.5, 0.5, 0.5), zenith=(0.6, 0.6, 0.6), stars=0.0)
        R.lights = [((X0 + 1.6, Y0 - 1.8, Z + 2.6), 6.0, (1.0, 0.92, 0.80))]; R.shadow(None)
        cam = Cam((X0 - 0.1, Y0 + 0.02, Z + 0.98), 3.35, -90.0, 3.0, 30.0); R.begin(cam, fog=0.0); R.draw(me, I.tr(X0, Y0, Z))
        R.ao_weich = 2; R.ao_k = 0.6; R.ao_rad = 0.6; a = R.end(None, bloom=0.15, thr=1.0, vig=0.0, fade=1.0); R.env, R.lights = env, lights
        h, w = a.shape[:2]; q = np.asarray(a[:, (w - h) // 2:(w - h) // 2 + h], np.float32) / 255.0
        L = q @ np.array((0.30, 0.55, 0.15), np.float32); L = np.clip((L - 0.05) / 0.80, 0, 1) ** 0.9                         # sepia wie ein Abzug um 1914
        yy, xx = np.mgrid[0:h, 0:h]; v_ = np.hypot(xx / h - 0.5, yy / h - 0.5); L = L * (1.0 - 0.55 * np.clip((v_ - 0.28) / 0.25, 0, 1))
        sep = np.stack([0.20 + 0.78 * L, 0.15 + 0.66 * L, 0.10 + 0.50 * L], -1)
        self._eltern = Image.fromarray((np.clip(sep, 0, 1) * 255).astype(np.uint8)); return self._eltern
    def steckbrief(self, o, x, y, a, alter):
        """Steckbrief neben Wenzls Lupe – nur Belegtes (siehe Dateikopf)."""
        if a <= 0.004: return
        Z = [("AGE 18", alter), ("FROM SCHWANDORF, BAVARIA", 1.0), ("LANCE CORPORAL (GEFREITER)", 1.0), ("2ND COMPANY", 1.0), ("16TH BAVARIAN RESERVE INFANTRY REGIMENT", 1.0)]
        o.plate((x, y, x + 560, y + 58 + 33 * len(Z) + 12), a * 0.92, border=(150, 118, 60)); o.text((x + 22, y + 14), "JOSEF WENZL", "Inter-Bold.otf", 32, AMBER, a, "l", 1.5, shadow=False)
        for k, (s_, b) in enumerate(Z): o.text((x + 24, y + 66 + 33 * k), s_, "Inter-Medium.otf", 21, TEXT, a * b, "l", 0.8, shadow=False)
    def zeitstrahl(self, o, u, a):
        """EIN Zeitstrahl oben mittig (Runde 12): grosses Datum, darunter die Strecke 1.8.–28.12.1914; die Marke laeuft vom 28.12. zurueck (u = 0..1)."""
        if a <= 0.004: return
        d = datetime.date(1914, 12, 28) - datetime.timedelta(days=int(round(149 * u))); s_ = f"{d.day} {d.strftime('%B').upper()} 1914"; ziel = u >= 0.999
        x0, x1, yb = 640.0, 1280.0, 172.0; X = lambda dd: x0 + (dd - datetime.date(1914, 8, 1)).days / 149.0 * (x1 - x0); xm = X(d)
        o.plate((600, 44, 1320, 222), a * 0.9); o.text((960, 62), s_, "Inter-Bold.otf", 52, AMBER if ziel else TEXT, a, "m", 2.5, shadow=False)
        o.line([(x0, yb), (x1, yb)], (120, 132, 150), 3.0, a); o.line([(xm, yb), (x1, yb)], AMBER, 4.0, a)
        for mo, nm in ((8, "AUG"), (9, "SEP"), (10, "OCT"), (11, "NOV"), (12, "DEC")):
            xx = X(datetime.date(1914, mo, 1)); o.line([(xx, yb - 7), (xx, yb + 7)], (150, 160, 176), 2.0, a); o.text((xx + 4, yb + 12), nm, "Inter-Medium.otf", 16, (170, 178, 192), a, "l", 1.0, shadow=False)
        o.line([(x1, yb - 9), (x1, yb + 9)], AMBER, 3.0, a); o.dot((xm, yb), 9, AMBER, a, outline=(255, 255, 255))
    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R, F, G = self.R, self.F, self.G; an_front = t < FLUG0; tag = 24.5 <= t < FLUG0; flf = None; lup = None
        if an_front:
            if tag:
                G.licht()
                if self._sonne != "g": G.schatten(); self._sonne = "g"
                cam = KG.fahrt(self.k_e, t); G.bild(cam, t - 24.4)
            else:
                if self._sonne: R.sonne(()); self._sonne = None
                if t < 9.3: cam = KG.fahrt(self.k_a, t)
                else:
                    flf = self.fl_f.stand(self.s_f(t)); cam = flf[0]; u = 0.0 if RUNDE12 else ease(ramp(t, 22.7, 24.6))       # nach der Landung ruhig naeher an Wenzl heran
                    if u > 0: cam = Cam(cam.target, cam.dist * (1.0 - 0.20 * u), cam.az - 6.0 * u, cam.el + 1.0 * u, 38.0)
                if RUNDE12 and t >= 15.7:                                                     # die Karte deckt voll: darunter nichts zeichnen, nur das Lupenbild (Wenzl schreibt)
                    if t >= 16.0: self.eltern()                                               # einmal gerendert (eigener begin/end – daher VOR dem Hauptbild)
                    if t >= 19.2: lup = self.lupe_wenzl(t)
                    R.shadow(None); R.begin(cam, fog=0.0)
                else: self.unterstand(cam, t, haupt=True)
        else:
            S, Lb = self.S, self.L; S.licht(24.0, 225.0)
            if drei.LOOK:                                                                        # Runde 7e: die Abend-Aufhellung faerbte Daecher und Baeume grell (wie am Bahnhof in Runde 7d) – Himmels- und Bodenlicht zuruecknehmen
                e_ = R.env; ks = 0.93; kg = 0.90;   # Runde 9: wieder heller (Nutzer: zu dunkel/hart), das Laub bleibt ueber baum_tint gedaempft
                e_["skyCol"] = tuple(c * ks for c in e_["skyCol"]); e_["gndCol"] = tuple(c * k for c, k in zip(e_["gndCol"], (kg, kg * 1.04, kg * 1.10)))
            S.baum_tint = (0.20, 0.27, 0.10, 0.42) if drei.LOOK else None
            tw = t - 30.0; zu = t - 31.0; pl = Lb.plakat
            cam = self.fl_o.stand(self.s_o(t))[0] if (zeit_alt(t) if RUNDE12 else t) < 44.8 else self.k_zeitung(t)
            if t < 52.3:
                rad = float(np.clip(cam.dist * 3.0, 40.0, 520.0)); w = (520.0 - rad) / 480.0; li = Lb.bewegte(tw, zu); Lb.akteure(tw)
                Lb.schatten(li, (SW.KERN[0] + (pl[0] - SW.KERN[0]) * w, SW.KERN[1] + (pl[1] - SW.KERN[1]) * w, 365.0), rad); self._sonne = "o"; S.bild(cam, tw); Lb.bild(tw, zu, cam=cam, liste=li)
            else: S.bild(cam, tw)                                                                # die Buendniskarte deckt voll
        if drei.LOOK: nah_ = 1.0 - ramp(cam.dist, 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_          # Runde 9: Nahaufnahmen (Wenzl am Tisch, im Graben, Zeitung): Umgebungsschatten glatter und schwaecher – die Sprenkel auf Gesicht und Haar flackerten
        if drei.LOOK: R.ao_rad = float(0.9 - (0.9 - np.clip(0.22 * cam.dist, 0.05, 0.9)) * (1.0 - ramp(cam.dist, 1.1, 1.9)))      # Runde 9: kleiner Radius NUR in der Grossaufnahme der Hand (< ~1,5 m); bei Wenzl am Tisch machte er das Gesicht fleckig und liess es flackern                         # Runde 7e: Umgebungsschatten passend zur Naehe (Grossaufnahme der Hand: kein dunkler Hof mehr)
        o = Overlay(cam); px = None

        # ---- 0–12 Unterstand
        a = pulse(t, 7.9, 13.4, 0.4, 0.4)
        if a > 0: self.tafel_anfang(o, a, ramp(t, 10.8, 11.3))
        # ---- 9,8–22,4 Kartenflug hinaus, der Brief geht nach Schwandorf, Kartenflug herein
        ka = flf[2] if flf else 0.0
        if ka > 0:
            ruht = self.s_f(t) <= 0.0; b = ramp(t, 16.1, 16.7); fl_ = ("Rhein", "Rhine", "Donau", "Danube")
            if ruht: im, px = self.karte("k1a"); im = im if b <= 0 else Image.blend(im, self.karte("k1b")[0], b)
            else: im, px = self.K.bild(*flf[1], self.KF, bayern=b, fluesse=fl_)
            KG.karte_legen(o, im, ka); bm = flf[1][2] * 111320.0 * self.fl_f.c
            # rote Linie: im Modellbereich dieselben Punkte wie die leuchtende Linie im Gelaende (deckungsgleich, nichts doppelt); weiter draussen der grobe Verlauf der Westfront
            Q = [px(*q) for q in self.front_ll]; wn = 1.0 - ramp(bm, 6000.0, 14000.0)
            if wn > 0:
                for i, pw in zip(range(*self.front_n), self.front_w): c_ = cam.px(pw); Q[i] = (Q[i][0] + (c_[0] - Q[i][0]) * wn, Q[i][1] + (c_[1] - Q[i][1]) * wn)
            if drei.LOOK and not ruht:                                                          # Runde 7e: der Kartenflug ist in der Mitte nicht mehr leer – Orte zur Orientierung (Lage auf ~1 km)
                ao = ka * ramp(-math.log(bm), -math.log(700000.0), -math.log(380000.0)) * (1.0 - ramp(-math.log(bm), -math.log(26000.0), -math.log(12000.0)))
                if ao > 0.004:
                    for (lo, la, s_) in ((2.885, 50.851, "YPRES"), (3.063, 50.637, "LILLE"), (4.352, 50.847, "BRUSSELS"), (1.858, 50.951, "CALAIS"), (3.725, 51.054, "GHENT"), (2.777, 50.287, "ARRAS")):
                        p = px(lo, la)
                        if -80 < p[0] < 2000 and -40 < p[1] < 1120: o.dot(p, 4.5, (232, 226, 212), ao * 0.9, outline=(30, 30, 34)); o.text((p[0] + 12, p[1] - 12), s_, "Inter-Bold.otf", 19, (226, 222, 212), ao * 0.9, "l", 2.0)
            KG.strich(o, Q, 1.0, ROT, 3.5, ka); fp, sp = px(*FRONT_LL), px(*SCHW); B = bez(fp, sp, -0.06); weit = ka * ramp(bm, 60000.0, 250000.0)
            o.dot(fp, 7, ROT, weit, outline=(255, 255, 255)); o.text((fp[0] - 16, fp[1] - 46), "THE FRONT", "Inter-Bold.otf", 24, ROT, weit * ramp(t, 14.4, 14.8), "r", 2.5)
            if t > 14.0 and RUNDE12:                                                       # Runde 12: Schwandorf bei „Schwandorf“, Eltern (16,4), gelbe Linie bei „seven hundred kilometers“, Wenzl mit Steckbrief
                a = weit * ramp(t, 14.3, 14.7); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.plate((sp[0] + 14, sp[1] - 52, sp[0] + 236, sp[1] - 8), a * 0.9); o.text((sp[0] + 28, sp[1] - 44), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, a, "l", 2.5, shadow=False)
                bp = px(11.6, 48.55); name(o, (bp[0], bp[1]), "BAVARIA", AMBER, weit * ramp(t, 16.25, 16.6), 24)
                e = weit * ramp(t, 16.3, 17.1)
                if e > 0.004 and getattr(self, "_eltern", None) is not None: KG.lupe(o, self._eltern, (1702.0, 318.0), 136.0, anker=sp, col=AMBER, titel="HIS PARENTS", unter="SCHWANDORF · EXAMPLE IMAGE", seite="l", ein=e)
                KG.weg(o, B, ease(ramp(t, 17.2, 18.5)), AMBER, weit); KG.ankunft(o, sp, t, 18.45, AMBER, weit)
                a = weit * ramp(t, 17.9, 18.25); m = B[20]; o.plate((m[0] - 100, m[1] - 74, m[0] + 100, m[1] - 22), a); o.text((m[0], m[1] - 64), "≈ 700 KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
                a = weit * ramp(t, 19.3, 19.7)
                if a > 0.004: o.dot(fp, 15, AMBER, a * 0.30); o.dot(fp, 7, AMBER, a, outline=(255, 255, 255))
                e = weit * ramp(t, 19.5, 20.3)
                if e > 0.004 and lup is not None:
                    KG.lupe(o, lup, (300.0, 770.0), 140.0, anker=fp, col=AMBER, ein=e)
                    a = e * (1.0 - ramp(t, 21.3, 21.8)); o.plate((220, 928, 380, 970), a * 0.9); o.text((300, 936), "THEIR SON", "Inter-Bold.otf", 22, AMBER, a, "m", 1.5, shadow=False)
                self.steckbrief(o, 470.0, 662.0, weit * ramp(t, 21.4, 21.9), ramp(t, 22.9, 23.3))
            elif t > 14.0:
                KG.weg(o, B, ease(ramp(t, 14.8, 16.1)), AMBER, weit); KG.ankunft(o, sp, t, 16.0, AMBER, weit)
                a = weit * ramp(t, 15.9, 16.2); o.dot(sp, 7, AMBER, a, outline=(255, 255, 255)); o.plate((sp[0] + 14, sp[1] - 52, sp[0] + 236, sp[1] - 8), a * 0.9); o.text((sp[0] + 28, sp[1] - 44), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, a, "l", 2.5, shadow=False)
                bp = px(11.6, 48.55); name(o, (bp[0], bp[1]), "BAVARIA", AMBER, weit * ramp(t, 16.25, 16.6), 24)
                a = weit * ramp(t, 16.8, 17.1); m = B[20]; o.plate((m[0] - 100, m[1] - 74, m[0] + 100, m[1] - 22), a); o.text((m[0], m[1] - 64), "≈ 700 KM", "Inter-Bold.otf", 30, AMBER, a, "m", 2.0, shadow=False)
        # ---- 21–24,4 Josef Wenzel
        a = 0.0 if RUNDE12 else pulse(t, 21.6, 24.4, 0.35, 0.4)
        if a > 0: KG.tafel(o, "JOSEF WENZL", "18 YEARS OLD" if t >= 22.95 else None, a)
        # ---- 24,5–31 zwei Tage vorher: Blick ueber die Brustwehr
        a = pulse(t, 24.7, 31.0, 0.4, 0.5)
        if a > 0: KG.tafel(o, "26 DECEMBER 1914", "TWO DAYS EARLIER", a)
        if tag:
            a = pulse(t, 25.5, 28.6, 0.35, 0.4); KG.schild(o, (G.wenzl[0], G.wenzl[1], G.wenzl[2] - 0.38), "WENZL", a, -90, -80, 26, AMBER)   # der Punkt sitzt auf dem Oberkoerper
            a = pulse(t, *((30.4, 33.5) if drei.LOOK else (28.7, 32.2)), 0.4, 0.4); KG.schild(o, self.deut, "GERMAN LINE", a, 80, 60, 30, GRAU); KG.schild(o, self.brit, "BRITISH LINE", a * ramp(t, *((31.6, 32.0) if drei.LOOK else (30.3, 30.7))), -250, -60, 30, KG.KHAKI_T)
        # ---- 32,5–40 zurueck: das Datum laeuft zum 1. August, der Weg des Briefs fuehrt nach Hause; die Karte oeffnet sich ueber Schwandorf
        if RUNDE12 and 32.4 < t < 42.0:                                                        # Runde 12: Karte ab 32,9, Flug ab 33,6, EIN Zeitstrahl, kein gelber Strich
            fl = self.fl_o.stand(self.s_o(t)); bm = fl[1][2] * 111320.0 * self.fl_o.c; ka = ramp(t, 32.9, 33.6) * ease(ramp(bm, 900.0, 1700.0))
            if ka > 0:
                im, px = self.karte("k1a") if t <= FLUG0 else self.K.bild(*fl[1], self.KF, bayern=ramp(t, FLUG0 + 0.3, FLUG0 + 1.4) * (1.0 - 0.45 * ramp(-math.log(bm), -math.log(500000.0), -math.log(150000.0))), fluesse=("Rhein", "Rhine", "Donau", "Danube"))
                q_ = px(*SCHW); KG.karte_legen(o, im, ka, (q_[0], q_[1], 2200.0 / bm * 1920.0, fl[2])); kb = ka * fl[2]
                if t > FLUG0: self.umgebung(o, px, kb, bm)
                KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, kb * (1 - ramp(t, 33.8, 35.0))); sp = px(*SCHW)
                KG.ankunft(o, sp, t, 33.9, AMBER, kb); o.dot(sp, 6, AMBER, kb); o.text((sp[0] + 16, sp[1] - 40), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, kb, "l", 2.5)
        if RUNDE12 and 32.8 < t < 42.9: self.zeitstrahl(o, ramp(t, 34.0, 40.2), ramp(t, 32.9, 33.6) * (1.0 - ramp(t, 42.2, 42.8)))
        if not RUNDE12 and 32.4 < t < 41.0:
            fl = self.fl_o.stand(self.s_o(t)); bm = fl[1][2] * 111320.0 * self.fl_o.c; ka = ramp(t, *((33.3, 34.0) if drei.LOOK else (32.5, 33.2))) * ease(ramp(bm, 900.0, 1700.0))
            if ka > 0:
                im, px = self.karte("k1a") if t <= 35.9 else self.K.bild(*fl[1], self.KF, bayern=ramp(t, 36.2, 37.2) * (1.0 - 0.45 * ramp(-math.log(bm), -math.log(500000.0), -math.log(150000.0))), fluesse=("Rhein", "Rhine", "Donau", "Danube"))
                q_ = px(*SCHW); KG.karte_legen(o, im, ka, (q_[0], q_[1], 900.0 / bm * 1920.0, fl[2])); kb = ka * fl[2]
                if t > 35.9: self.umgebung(o, px, kb, bm)
                KG.strich(o, [px(*q) for q in WESTFRONT], 1.0, ROT, 3.5, kb * (1 - ramp(t, 34.1 if drei.LOOK else 33.6, 35.4))); fp, sp = px(*FRONT_LL), px(*SCHW); B = bez(fp, sp, -0.06)
                u = ease(ramp(t, 34.0 if drei.LOOK else 33.6, 36.0)); KG.strich(o, B, 1.0, AMBER, 3.0, kb * 0.45); q = KG.auf_weg(B, u); o.dot(q, 16, AMBER, kb * 0.28 * (1 - ramp(t, 35.9, 36.2))); o.dot(q, 8, AMBER, kb, outline=(255, 255, 255))
                KG.ankunft(o, sp, t, 35.9, AMBER, kb); o.dot(sp, 6, AMBER, kb); o.text((sp[0] + 16, sp[1] - 40), "SCHWANDORF", "Inter-Bold.otf", 26, AMBER, kb, "l", 2.5)
                d = datetime.date(1914, 12, 28) - datetime.timedelta(days=int(round(149 * u))); s = f"{d.day} {d.strftime('%B').upper()} 1914"
                kd = ramp(t, *((33.3, 34.0) if drei.LOOK else (32.5, 33.2))) * (1 - ramp(t, 37.0, 37.6)); o.plate((760, 70, 1160, 142), kd); o.text((960, 86), s, "Inter-Bold.otf", 34, AMBER if u >= 1 else TEXT, kd, "m", 2.0, shadow=False)
        # ---- 39,6–51,6 Schwandorf, 1. August 1914: Stadt, Markt, Anschlag, Wenzl mit der Zeitung
        if not an_front:
            a = pulse(t, 38.5, 43.0, 0.4, 0.4)
            if a > 0: KG.tafel(o, "SCHWANDORF", "SATURDAY, 1 AUGUST 1914", a)
            tk = zeit_alt(t) if RUNDE12 else t; a = ramp(tk, 39.1, 39.5) * (1 - ramp(tk, 40.3, 40.7))          # Ortsnamen haengen am Kamerabild (Runde 15: mit dem Zoom frueher)
            if a > 0: S = self.S; KG.schild(o, S.p3(*SW.BLASTURM, 26.0), "BLASTURM", a * 0.9, 60, -50, 22, TEXT); KG.schild(o, S.turmuhr, "ST. JAKOB", a * 0.9, 70, -60, 22, TEXT); KG.schild(o, S.p3(-330.0, 480.0, 1.0), "NAAB", a * 0.9, -60, 50, 22, TEXT)
            a = pulse(t, 44.6, 47.5, 0.35, 0.4)
            if a > 0: KG.tafel(o, "MOBILIZATION", "GERMAN EMPIRE · 1 AUGUST 1914", a, farbe=ROT)
            a = pulse(t, 48.6, 51.4, 0.3, 0.3)
            if a > 0: KG.tafel(o, "JOSEF WENZL", "SUMMER 1914", a)
        # ---- 52,4–76,6 wie es dazu kam
        ka = ramp(t, 51.5, 52.1)
        if ka > 0:
            T = [56.7, 58.6, 60.25, 61.95, 65.3, 67.85, 71.2]; n = sum(1 for x in T if t >= x); im, px = self.karte(f"s{n}")
            if n > 0:
                b = ramp(t, T[n - 1], T[n - 1] + (2.6 if n == 7 else 0.5))
                if b < 1: im = Image.blend(self.karte(f"s{n - 1}")[0], im, b)
            self.lege(o, im, ka)
            sj = px(18.41, 43.86); a = ka * ramp(t, 52.2, 52.6); o.dot(sj, 5 + 16 * (1 - ramp(t, 52.2, 53.2)), AMBER, a * 0.4); o.dot(sj, 6, AMBER, a, outline=(255, 255, 255))
            a2 = a * (1 - ramp(t, 68.5, 69.3)); o.plate((sj[0] - 246, sj[1] + 10, sj[0] - 18, sj[1] + 88), a2); o.text((sj[0] - 230, sj[1] + 18), "SARAJEVO", "Inter-Bold.otf", 28, AMBER, a2, "l", 2.0, shadow=False); o.text((sj[0] - 230, sj[1] + 56), "28 JUNE 1914", "Inter-Medium.otf", 21, TEXT, a2, "l", 1.0, shadow=False)
            # der Attentaeter und der Thronfolger als Bildmedaillons am Ort (53,2 „a nineteen-year-old“ / 54,6 „the heir to the Austrian throne“), weg, bevor die Laender aufleuchten
            for k, (dx, t0, ti, un) in enumerate(((-250.0, 53.1, "GAVRILO PRINCIP", "ASSASSIN · 19 YEARS OLD"), (250.0, 54.6, "FRANZ FERDINAND", "HEIR TO THE AUSTRIAN THRONE"))):
                e = ramp(t, t0, t0 + 0.6) * (1 - ramp(t, 56.2, 56.7))
                if e > 0: KG.lupe(o, self.medaillon(k), (sj[0] + dx, sj[1] - 250.0), 118.0, anker=(sj[0], sj[1]), col=AMBER if k == 0 else HELL, titel=ti, unter=un, seite="u", ein=e * ka)
            rot = ramp(t, 71.2, 73.8); mix = lambda c: tuple(int(x + (y - x) * rot) for x, y in zip(c, ROT))
            for (lo, la, s, t0, col, gr) in ((17.5, 47.3, "AUSTRIA-HUNGARY", 56.7, GRAU, 22), (20.9, 43.9, "SERBIA", 57.7, mix(HELL), 18), (30.0, 53.0, "RUSSIA", 58.6, mix(HELL), 28), (10.3, 51.4, "GERMANY", 60.25, GRAU, 26), (2.4, 46.9, "FRANCE", 61.95, mix(HELL), 26),
                                         (3.0, 51.85, "BELGIUM", 65.4, mix(HELL), 18), (-1.6, 52.9, "BRITAIN", 67.85, mix(HELL), 24)):
                p = px(lo, la); name(o, p, s, col, ka * ramp(t, t0, t0 + 0.4), gr)
            pf = lambda A, B_, h, t0, col, d=0.9, lu=0.0: pfeil(o, bez(px(*A), px(*B_), h), ease(ramp(t, t0, t0 + d)), col, 4.0, ka * (1 - 0.55 * ramp(t, 69.0, 70.0)) * (1 - ramp(t, 75.2, 76.0)), lu)
            pf((16.9, 47.6), (20.3, 44.9), 0.10, 57.2, GRAU)                              # Oesterreich geht gegen Serbien vor
            pf((27.5, 50.6), (21.6, 45.0), -0.12, 59.0, mix(HELL), lu=7.0)                # Russland stellt sich hinter Serbien
            pf((12.6, 51.6), (15.6, 48.6), 0.10, 60.8, GRAU, lu=7.0)                      # Deutschland hinter Oesterreich
            pf((3.2, 47.6), (24.5, 53.6), -0.28, 62.5, mix(HELL), 1.0, lu=7.0)            # Frankreich hinter Russland
            pf((7.4, 50.95), (2.9, 49.95), 0.10, 63.7, GRAU, 1.7)                           # deutsche Truppen durch das neutrale Belgien
            pf((-0.6, 51.9), (2.6, 51.1), -0.15, 67.9, mix(HELL))                         # Grossbritannien
            a = ka * pulse(t, 66.8, 70.5, 0.35, 0.5); p = px(-1.6, 52.9); o.text((p[0], p[1] + 34), "4 AUGUST", "Inter-Medium.otf", 21, TEXT, a, "m", 1.5)
            a = ka * ramp(t, 74.7, 75.0)
            if a > 0 and RUNDE12: ZT.legen(o, ka * ramp(t, 74.7, 75.15), ramp(t, 74.7, 75.5))           # Runde 12: Zeitungsausschnitt „Der Feind“ (die Karte bleibt)
            elif a > 0: o.plate((690, 930, 1230, 1022), a, border=ROT); o.text((960, 950), "THE ENEMY", "Inter-Bold.otf", 46, ROT, a, "m", 6.0, shadow=False)
        nacht = an_front and not tag
        return R.end(o.im if o.used else None, bloom=0.8 if nacht else 0.45, thr=0.8 if nacht else 1.0, vig=0.5 if nacht else 0.35, fade=ramp(t, 0.0, 1.0) * (1.0 - pulse(t, 24.2, 24.8, 0.3, 0.3)))

if __name__ == "__main__":
    drei.run(Szene())
