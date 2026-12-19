"""q_messines · Filmzeit 1196,7–1345,4 s (148,7 s) · Vor Messines am 25. und 26. Dezember 1914.

Welt: front.Front + graben.Graben (die Stellung vor Messines bei Frost, Kanon aus dem Auftakt 24–33 s); eigenes Licht je Einstellung.
Ortsangaben unten in Grabenkoordinaten: u = Meter nach Osten, v = Meter nach Norden um (F.x0, F.y0); deutscher Graben uc(v), britischer ub(v).

GEMESSENE ZEITLEISTE (Sprecher v2; Satzanfaenge aus den Pausen, srt weicht um +1,5 … +1,7 s ab)
 1197,04 Less than 3 km north, in front of Messines        1200,31 the sister regiment is holding Wenzl's trench
 1203,77 On Christmas Eve one of them called across …      1207,41 “you no shoot, we no shoot”
 1209,93 Even so, on Christmas morning the British keep firing well into the afternoon   1215,56 The Bavarians don't fire back
 1218,63 Around 2:00 near a farm below the village         1221,81 a single German climbs out of the trench
 1224,92 he walks upright toward the British line with a box of cigars in his hands
 1229,94 We don't know his name   1231,55 we only know about him from a British general's report   1234,76 and what it says is this:   1236,92 he was not fired on
 1239,31 Soon after, 200 British soldiers and even more Germans are standing between the lines   1245,63 and they agree to bring in the dead
 1248,06 the general adds one more sentence at the bottom of his report   1251,80 he has ordered hostilities to proceed as usual
 1255,48 All this time Wenzl is up in the village          1258,82 and tonight he has to go back to the front
 1262,07 At three in the morning on December 26th it's time for the relief   1266,54 the regiment goes down in the dark, as always, heads down
 1272,31 Wenzl hears what's supposed to have happened here 1276,26 in his letter there's half a sentence about it   1279,23 a few hours earlier he'd still have called it madness
 1283,27 his company commanders see it the same way        1285,91 they try to stop it from going any further here
 1289,11 Then it gets light   1290,71 and from here on these are his own words   1293,96 Day had hardly begun to break when the English appeared and waved to us
 1298,96 So there he stands.  1300,78 Behind him officers who forbid it   1303,60 behind this regiment lies Gheluvelt   1306,25 and everyone who's been missing since
 1308,94 in his head the one rule everybody here knows     1313,18 and a little further down the line that morning shots really are fired   1317,61 when Germans come out of their trench unarmed
 1320,73 Across the way men are waving   1323,61 and our men waved back, he writes   1326,28 little by little they came right out of the trenches
 1329,42 our men lit a Christmas tree they'd brought along, set it up on the parapet and rang bells   1334,91 the officers can't stop it
 1336,81 about half of his platoon, Wenzl reckons, ends up out there   1340,56 an Englishman plays a German's mouth organ   1343,27 others try on German helmets   (Ende 1345,4)

EINSTELLUNGEN (Runde 12, Nutzer: in Teil 3 bis ~9:12 KEINE Schnitte – nur Fahrt, Zoom, Zeitraffer, Lupen; Ortswechsel per Flug oder kurzer Karte)
 Jede Einstellung ist eine eigene Welt mit eigener Kamera (s_*/k_*); an den Uebergaengen (UEBER) fliegt EINE gemischte Kamera (cmix: log. Abstand,
 Ziel nach Abstandsfortschritt, kuerzester Azimut) von der Schlusskamera der einen zur Anfangskamera der naechsten; beide Welten werden mit derselben
 Kamera gerendert und nur im engen Fenster ueberblendet (Zeitraffer/Lichtwechsel), so dass das Bild nie springt.
 0 1196,7  p-Welt (Fussballplatz) -> Kamera steigt (Abschluss von p_weihnachtstag) -> Gelaendemodell, Vogelflug St. Yvon -> Messines (Weg, Beschriftung)
 1 1198,9  Modell -> hinunter zum Rufer (Heiligabend, Daemmerung; Blase: durchgestrichenes Gewehr)
 2 1203,9  Zeitraffer in den Weihnachtsmorgen: Muendungsrauch drueben, die Bayern schiessen nicht
 3 1209,8  Fahrt zum Gehoeft, 14 Uhr; Abschnittskarte oben rechts (Weg)
 4 1218,3  der Mann mit der Zigarrenkiste: stellt die Kiste auf die Brustwehr, steigt heraus (klettern.py), nimmt sie, geht; Lupe Kiste; Lupe „THE
           BRITISH LINE / WATCHING HIM“: einer legt an, ein zweiter legt ihm die Hand aufs Gewehr, es sinkt; er bleibt stehen, die Menge wird eingeblendet
           (zwei Renderungen gemischt, Schatten inklusive), die Kamera steigt langsam
 5 1255,1  Flug hinauf ins Dorf (Nahkarte messines)        6 1262,0  Nacht, 3 Uhr: Abloesung im Laufgraben (Abschnittskarte)
 7 1276,1  EINE Kamera fuer Brustwehr / Hellwerden / ueber die Schulter / Offiziere / Karte Gheluvelt / „further down the line“: ein Kamerad
           erzaehlt (Lupe mit dem Geruecht, rot, Karte mit rotem Punkt suedlich), von 9:05 an klar wieder bei Wenzl
 8 1320,4  Winken, nach und nach heraus (klettern.py), Christbaum wird aus dem Graben gehoben und aufgestellt, Glocke, Offizier laesst die Hand sinken
 9 1336,9  Flug ins Niemandsland (Welt von r_hand) -> endet exakt auf r_hand.k1[0]
 UEBERGABE an r_hand (geprueft am Standbild 1345,4 gegen r_hand 1345,45): Wenzl auf r_hand.U0/V0 = (-78, 6), Blick nach Westen (Winkel pi), mit Muetze,
   ohne Gewehr/Gepaeck; Schlusskamera = r_hand.k1[0] (Ziel Wenzl + (-0,9; +1,6; +1,0), Abstand 10,5, Azimut 340 = -20, Hoehe 8 Grad, fov 34); Sonne = r_hand.MORGEN.
   Welt, Menge, Licht und Nachbearbeitung sind dieselben (r_hand.feld / r_hand.ende): 1345,4 und 1345,45 sind praktisch gleich, harter Schnitt moeglich.

ANNAHMEN (historisch korrekt geht vor Bildwunsch; was nicht belegt ist, steht hier)
 · Das Schwesterregiment (R.I.R. 17, 12. bayer. Res.-Inf.-Brigade) wird im Bild nicht mit Nummer genannt – nur „sister regiment“ wie im Text.
 · Wo genau der Rufer stand, wo das Gehoeft lag und wo der Mann mit den Zigarren herausstieg, ist nicht ueberliefert: Gehoeft = die Ruine im
   Niemandsland des Grabenmodells (graben.hof), Ausstieg in der Bucht suedoestlich davon. Der Mann ist ein namenloser Landser ohne Gewehr.
 · Berichtsblatt: die beiden Zeilen sind die Worte des Sprechers (kein woertliches Zitat aus dem Bericht), deshalb ohne Anfuehrungszeichen.
 · Zahl der Figuren zwischen den Linien: 200 Khaki, 240 Feldgrau. „Bring in the dead“: zwei Tragen mit zugedeckter Last, keine Toten am Boden.
 · Lichtzeiten: Heiligabend Daemmerung, 25.12. vormittags Sonne im Suedosten, 14 Uhr Sonne im Suedwesten (wie graben.licht), 26.12. 3 Uhr sternklare
   Frostnacht (bewusst hell gehalten, damit man etwas sieht), Morgen des 26.12. Sonne knapp ueber dem Horizont im Suedosten.
 · Abloesung: durch einen Laufgraben (Runde 10). Gebaut als Brustwehr-Laufgraben (zwei Erdwaelle, 1,3 m), weil das Grundwasser in Flandern
   tiefe Graeben nicht zuliess; Verlauf und Form im Einzelnen angenommen. Wer Wenzl davon erzaehlt, ist nicht ueberliefert:
   zwei Maenner des abgeloesten Regiments am Weg.
 · Kompaniefuehrer: Offizier mit Schirmmuetze (befehl.offizier), unbenannt. Die „eine Regel“ nach dem Sprechertext bei 10:07 (Kopf bei Tag nicht ueber den Rand).
 · Schuesse „weiter unten“: nur Rauch und Schneespritzer, die Maenner gehen zurueck; ob jemand getroffen wurde, sagt der Text nicht.
 · Christbaum: kleine Fichte mit Kerzen; Glocke: eine Handglocke. Mundharmonika und Helme nach dem Text. Das R.I.R. 16 trug Muetzen – die Helme
   (Pickelhaube mit Ueberzug) gehoeren Maennern anderer Truppenteile; im Bild traegt sie nur, wer sie aufprobiert.
 · Wenzl steht am Ende im Niemandsland bei den Gruppen (sein Brief: die Haelfte seines Zuges war draussen; r_hand beginnt mit dem Englaender, der auf ihn zugeht).
 · Runde 12: Lupe „THE BRITISH LINE / WATCHING HIM“ – dass ein Brite anlegte und ein anderer ihn zurueckhielt, ist NICHT belegt (der Bericht sagt nur:
   er wurde nicht beschossen); es ist eine Bildannahme auf Wunsch des Nutzers, ohne Namen und ohne Schuss.
 · Runde 12: Die Kiste wird erst auf die Brustwehr gestellt, dann steigt er heraus (Ablauf angenommen). Der Christbaum wird von einem Helfer aus dem
   Graben gehoben (angenommen; der Brief sagt nur: angezuendet, auf die Brustwehr gestellt, Glocken).
 · Runde 12: „Further down the line“: dass Wenzl davon durch einen Kameraden hoerte, ist eine Annahme (Bildmittel Geruecht, wie vom Nutzer
   vorgeschlagen); Ort der Schuesse auf der Abschnittskarte nur als „weiter suedlich“ angedeutet (genauer Ort nicht belegt).
 · Karte Gheluvelt: nur Lage (nordoestlich von Messines, an der Strasse nach Ypern) – keine Entfernungszahl.
 · Runde 15 (Nutzer 7:56): Zusatzzeile „LAST LINE · HIS ORDER“ unter dem Berichtsblatt entfernt (unverstaendlich, halb verdeckt).
 · Runde 15 (Nutzer 8:47): Karte Gheluvelt neu in q_karte.py (lagekarte-Machart, Front Dez. 1914 grob, Weg als Sinnbild; Annahmen dort).
 · Runde 14: Laufgraben (1261–1276) innen mit Flechtwerk-Verkleidung zwischen Pfaehlen. ANNAHME: Faschinen/Hurden, Bretter und Sandsaecke als
   Verkleidung der Brustwehren sind fuer Flandern im Dezember 1914 vielfach belegt; die Bauart dieses Laufgrabens (Flechtwerk, Pfahl alle 1,2 m) ist angenommen.
 · Runde 14: Christbaum als kleine Fichte mit gestuften, unregelmaessigen Astlagen und Wachskerzen (r_hand.fichte); Baumart, Groesse, Zahl der Kerzen angenommen.
 · Runde 17 (Nutzer 9:41): „Further down the line“ steht jetzt in einer echten Sprechblase (blase.bildblase: eckig gerundet, Schwanz zum Mund des
   Kameraden – Kopf ohne Gesicht, Spitze an Kopfmitte 0,35 r tiefer, zur Blickrichtung) statt in einer runden Lupe; Titel rechts daneben, nicht ueber der Karte.
 · Runde 17 (Nutzer 9:35): Lupe „ACROSS THE WAY“ (1320,8–1323,6) links bei (400, 330) statt rechts unter der Abschnittskarte; Fuehrungslinie zum Ort wie bisher.
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, graben, innen as I, messines as MS, volk as VK, lechfeld as LF, blase, mocap
from drei import Cam, Overlay, Geo, ramp, ease, pulse, AMBER, TEXT

GRAU, KHAKI, ROT = KG.FELDGRAU_T, KG.KHAKI_T, KG.ROT_T
NP = 16
SCHRITT = mocap.weg("gehen", 1.0)                                          # Weg je Gangzyklus (m) – daraus die Gangphase, damit kein Fuss rutscht
GRENZEN = (1203.4, 1209.6, 1218.3, 1238.8, 1255.0, 1261.7, 1275.9, 1288.7, 1298.6, 1312.6, 1320.4, 1329.1, 1336.6)
BB_MITTE, BB_GROESSE = (540.0, 232.0), (560.0, 400.0)                       # Runde 17: Sprechblase des Kameraden (1313–1320) ueber seinem Kopf
HALB = 0.45                                                                # halbe Dauer der weichen Ueberblendungen


def _hash01(x): return float((math.sin(x * 127.1 + 3.7) * 43758.5453) % 1.0)
def gasse(v, d, d0=4.0, d1=11.5):
    """Runde 10: wer zwischen die Linien geht, nimmt die naechste Gasse im Draht (graben.GASSEN; Draht 13–19 m vor dem Graben). -> (v, dv/dd)"""
    vg = min(graben.GASSEN, key=lambda c: abs(c - v)); q = min(1.0, max(0.0, (d - d0) / (d1 - d0))); w = q * q * (3 - 2 * q); dw = 6 * q * (1 - q) / (d1 - d0) if 0 < q < 1 else 0.0
    return v + (vg - v) * w, (vg - v) * dw
def _dir(az, el):
    a, e = math.radians(az), math.radians(el); return (math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))

def _licht(sun, sunCol, sky, gnd, fog, zen, stars=0.0, scheibe=0.0, wolke=(1.0, 0.90, 0.80, 0.6), wa=0.55):
    return dict(sunDir=sun, sunCol=sunCol, skyCol=sky, gndCol=gnd, fogCol=fog, zenith=zen, stars=stars, scheibe=scheibe, wolke=wolke, wa=wa)

MORGEN_S = (0.635, -0.757, 0.156)                                          # wie r_hand.MORGEN (Azimut 140 Grad, 9 Grad hoch) – gleiche Sonne an der Uebergabe
TAG = _licht(graben.SONNE, (1.45, 1.05, 0.70), (0.50, 0.57, 0.74), (0.42, 0.42, 0.47), (0.93, 0.85, 0.79), (0.44, 0.56, 0.78), scheibe=1.0)
VORMITTAG = _licht(_dir(150.0, 10.0), (1.30, 1.10, 0.86), (0.52, 0.58, 0.72), (0.40, 0.41, 0.46), (0.86, 0.86, 0.88), (0.46, 0.58, 0.80), scheibe=1.0, wolke=(0.95, 0.95, 0.98, 0.5))
MORGEN = _licht(MORGEN_S, (1.42, 1.10, 0.80), (0.50, 0.58, 0.76), (0.42, 0.42, 0.47), (0.91, 0.87, 0.85), (0.42, 0.56, 0.80), scheibe=1.0)       # Werte wie r_hand.feldlicht
DAEMMER = _licht(MORGEN_S, (0.40, 0.38, 0.42), (0.50, 0.54, 0.64), (0.40, 0.42, 0.47), (0.50, 0.53, 0.66), (0.20, 0.27, 0.46), wolke=(0.62, 0.62, 0.80, 0.7), wa=0.45)
ABEND = _licht(graben.SONNE, (0.50, 0.40, 0.40), (0.50, 0.54, 0.72), (0.38, 0.39, 0.48), (0.56, 0.50, 0.60), (0.20, 0.26, 0.46), wolke=(0.80, 0.62, 0.66, 0.7), wa=0.5)
NACHT = _licht((-0.50, -0.42, 0.76), (0.70, 0.74, 0.84), (0.36, 0.40, 0.51), (0.21, 0.23, 0.29), (0.10, 0.135, 0.23), (0.020, 0.036, 0.090), stars=1.0, wolke=(0.30, 0.36, 0.55, 0.8), wa=0.25)   # = m_heiligabend (abgenommener Nachtton)
MODELL = _licht((0.30, -0.86, 0.42), (1.05, 0.98, 0.88), (0.52, 0.58, 0.70), (0.30, 0.31, 0.34), (0.80, 0.83, 0.88), (0.50, 0.62, 0.80))

def _mix(A, B, u):
    if u <= 0: return A
    if u >= 1: return B
    L = {}
    for k in A:
        a, b = A[k], B[k]; L[k] = a + (b - a) * u if isinstance(a, (int, float)) else tuple(x + (y - x) * u for x, y in zip(a, b))
    return L


# ----------------------------------------------------------------------------------------------- Bildzeichen fuer die Sprechblasen
def _s_keinschuss(d, P, linie, s):
    linie([(-0.95, 0.42), (0.20, -0.05)], blase.TINTE, max(3, int(s * 0.22))); linie([(0.20, -0.05), (0.98, -0.36)], blase.TINTE, max(2, int(s * 0.11)))
    linie([(-0.62, -0.72), (0.62, 0.72)], (196, 58, 46), max(3, int(s * 0.17))); linie([(0.62, -0.72), (-0.62, 0.72)], (196, 58, 46), max(3, int(s * 0.17)))
def _maennchen(d, P, linie, x, col):
    a, b = P(x - 0.24, -0.92), P(x + 0.24, -0.44); d.ellipse((a[0], a[1], b[0], b[1]), fill=col); linie([(x, -0.36), (x, 0.36)], col); linie([(x, 0.36), (x - 0.22, 0.92)], col); linie([(x, 0.36), (x + 0.22, 0.92)], col)
def _s_zwei(d, P, linie, s):
    _maennchen(d, P, linie, -0.55, (92, 100, 90)); _maennchen(d, P, linie, 0.55, (150, 124, 70)); linie([(-0.55, -0.12), (0.0, 0.10), (0.55, -0.12)], blase.TINTE)
def _s_note(d, P, linie, s):
    for x in (-0.45, 0.45):
        a, b = P(x - 0.30, 0.36), P(x + 0.16, 0.76); d.ellipse((a[0], a[1], b[0], b[1]), fill=blase.TINTE); linie([(x + 0.12, 0.56), (x + 0.12, -0.70)], blase.TINTE)
    linie([(-0.33, -0.70), (0.57, -0.70)], blase.TINTE, max(3, int(s * 0.26)))
def _s_glocke(d, P, linie, s):
    d.polygon([P(-0.80, 0.50), P(-0.50, 0.20), P(-0.42, -0.45), P(0.0, -0.80), P(0.42, -0.45), P(0.50, 0.20), P(0.80, 0.50)], fill=blase.BERN)
    a, b = P(-0.16, 0.50), P(0.16, 0.86); d.ellipse((a[0], a[1], b[0], b[1]), fill=blase.TINTE)
blase.EXTRA.update(keinschuss=_s_keinschuss, zwei=_s_zwei, note=_s_note, glocke=_s_glocke)


class Szene:
    name = "q_messines"; A0 = 1196.7; DUR = 148.7; out = "q_messines.mp4"

    def __init__(self):
        self.R = R = drei.Renderer(); self.F = F = front.Front(R); F.neu = True; self.G = G = graben.Graben(R, F, furchen=False); self._g = {}; self._skey = None; self._sdir = None
        self.x0, self.y0, self.ab = G.x0, G.y0, G.ab; r = np.random.default_rng(1914); self._ao0 = {k: getattr(R, k) for k in ('ao_rad', 'ao_weich', 'ao_k') if hasattr(R, k)}
        self.kv = np.array([k[1] - G.y0 for k in G.koepfe])
        self.vW = float(G.wenzl[1] - G.y0); self.uW = float(G.wenzl[0] - G.x0); self.zW = float(G.z(self.uW, self.vW))
        # ---- Rufer (B) und der Mann mit den Zigarren (D): freie Plaetze auf dem Auftritt
        self.vR = self.frei(-20.0, -15.0); self.vZ = self.frei(46.9, 50.1); self.vB = self.frei(13.0, 18.0)
        # ---- Menge zwischen den Linien (E): ein Netz, wirft Schatten
        self._menge(r); self._baum(); self._kleinzeug(); self.RH = None
        # ---- Wege
        uu = np.concatenate([np.linspace(120.0, float(G.uc(-11.0)) + 4.6, 240)]); vv = -11.0 - 22.0 * ((uu - uu[-1]) / (120.0 - uu[-1])) ** 1.5
        self.kol = self._bahn(uu, vv); self.m_lauf = R.mesh(self._laufgraben(self.kol))
        dl = np.array(sorted([p for p in F.dl if front.ST_YVON[1] - 200 < p[1] < front.UNTERSTAND[1] + 60], key=lambda p: p[1]), float)
        self.weg_n = [(front.ST_YVON[0], front.ST_YVON[1])] + [tuple(p) for p in dl if p[1] > front.ST_YVON[1] + 150] + [(G.x0, G.y0)]

    # ------------------------------------------------------------------------------------------- Orte
    def P(self, u, v, dz=0.0): return (self.x0 + u, self.y0 + v, self.G.z(u, v) + dz)
    def uc(self, v): return float(self.G.uc(v))
    def ub(self, v): return float(self.G.ub(v))
    def frei(self, v0, v1):
        c = np.arange(v0, v1, 0.25); d = [np.min(np.abs(self.kv - v)) for v in c]; return float(c[int(np.argmax(d))])
    def frei2(self, v0, v1, rg=0.35):
        """Runde 14 (Pruefer 1276–1320: zwei Maenner links neben Wenzl steckten ineinander, ein Gewehr lief durch einen Nacken): Platz auf dem Auftritt
        mit >= 0,6 m bis zur Rumpfmitte jedes festen Postens (graben._leute) und >= 0,35 m bis zu jedem Gewehr, das dort auf der Brustwehr liegt
        (bei jedem dritten Posten, 0,62 m noerdlich von ihm). Bewertet wird das Kleinere der beiden Verhaeltnisse. Fuer den Kameraden rg = 1,5: das Gewehr
        liegt quer ueber der Brustwehr und ist aus der Kamera 1302–1320 lang zu sehen; so bleibt er sichtbar frei davon (v = vW - 2,4 = 1,85).
        Rest: dasselbe Gewehr (graben._leute, v + 0,62) endet im Bild hinter dem Hals SEINES Postens (v = 2,75) – raeumlich 0,6 m daneben, nur
        Ueberdeckung; aendern liesse es sich nur in graben.py (z. B. v + 0,85 oder Kolben 0,2 m weiter zur Brustwehr)."""
        gw = np.array([v + 0.62 for n, v in enumerate(self.kv) if n % 3 == 1]); c = np.arange(v0, v1 + 1e-6, 0.05)
        sc = [min(np.min(np.abs(self.kv - v)) / 0.6, (np.min(np.abs(gw - v)) if len(gw) else 9.0) / rg) for v in c]; return float(c[int(np.argmax(sc))])
    def _laufgraben(self, B):
        """Runde 10 (Nutzer 8:10: nach vorn ging es durch Laufgraeben, nicht ueber das freie Feld): Laufgraben als Brustwehr-Graben – zwei Erdwaelle von
        1,3 m beiderseits des Weges (im nassen Flandern wurde nach oben gebaut statt tief gegraben), Kronen mit Schnee.
        Runde 14 (Pruefer 1261–1276: grosse flache Vierecke mit Facettenstreifen, glatte braune Innenwand, offener blaeulicher Keil am Wallende):
        feineres Raster (0,5 m), weich gerundetes Profil mit Normalen je Eckpunkt (keine Facetten), Hoehe nur langsam wechselnd; jedes Wallende laeuft
        ueber 1,8 m flach in den Boden aus (geschlossen, auch an der Ausweiche); Innenseite mit Flechtwerk-Verkleidung (Faschinen/Hurden zwischen
        Pfaehlen, Pfahl alle 1,2 m, 4 cm vor der Wand). ANNAHME: Verkleidung der Brustwehr mit Flechtwerk und Pfaehlen ist fuer die Stellungen im
        Winter 1914/15 vielfach belegt (Hurden, Faschinen, auch Sandsaecke); Art und Masse hier angenommen."""
        S, U, V, Z = B; g = Geo(); r = np.random.default_rng(26); st = 0.5; ss = np.arange(0.0, S[-1] - 3.0, st); n = len(ss); send = ss[-1]
        rn = np.convolve(r.standard_normal(n + 12), np.ones(13) / 13.0, "valid")[:n]; H = 1.0 + 0.05 * np.sin(ss * 0.31) + 0.12 * rn
        VK_ = [(0.70, -0.15), (0.712, 0.02), (0.724, 0.19), (0.736, 0.35), (0.748, 0.52), (0.760, 0.68), (0.772, 0.85), (0.784, 1.01), (0.796, 1.18)]     # Verkleidung (8 Lagen)
        SN_ = [(0.796, 1.18), (0.84, 1.29), (0.96, 1.36), (1.18, 1.385), (1.42, 1.33), (1.68, 1.10), (1.92, 0.72), (2.12, 0.30), (2.32, -0.15)]           # Schnee: Krone, Aussenboeschung
        smooth = lambda x: x * x * (3 - 2 * x)
        def wand(sd, s0, s1):
            idx = np.where((ss >= s0) & (ss <= s1))[0]
            if len(idx) < 3: return
            tp = np.array([smooth(min(1.0, max(0.0, (ss[i] - s0) / 1.8))) * smooth(min(1.0, max(0.0, (s1 - ss[i]) / 1.8))) for i in idx])   # Wallende laeuft in den Boden aus
            def gitter(prof):
                P = np.zeros((len(idx), len(prof), 3))
                for a_, i in enumerate(idx):
                    u, v, z, w = self.auf(B, ss[i]); nx, ny = -math.sin(w) * sd, math.cos(w) * sd
                    for j, (d, hh) in enumerate(prof):
                        uu_, vv_ = u + nx * d, v + ny * d; P[a_, j] = (self.x0 + uu_, self.y0 + vv_, float(self.G.z(uu_, vv_)) + hh * H[i] * tp[a_])
                return P
            def normalen(P, auf_):
                du = np.gradient(P, axis=0); dv = np.gradient(P, axis=1); N = np.cross(du, dv); N /= np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-9)
                if (N[..., 2].mean() < 0) == auf_: N = -N
                return N
            def tris(P, N, C):                                                                    # C: Farbe je Zelle (k-1, m-1, 3)
                T, NN, CC = [], [], []
                for a_ in range(P.shape[0] - 1):
                    for j in range(P.shape[1] - 1):
                        q = [(a_, j), (a_ + 1, j), (a_ + 1, j + 1), (a_, j + 1)]
                        if sd < 0: q = q[::-1]
                        for t3 in ((q[0], q[1], q[2]), (q[0], q[2], q[3])): T.append([P[x] for x in t3]); NN.append([N[x] for x in t3]); CC.append([C[a_, j]] * 3)
                from r_hand import tris_n; tris_n(g, T, CC, NN)
            Ps = gitter(SN_); Ns = normalen(Ps, True); Cs = np.zeros((Ps.shape[0] - 1, Ps.shape[1] - 1, 3))
            for j in range(Cs.shape[1]): Cs[:, j] = graben.SCHNEE * (0.95 + 0.02 * math.sin(j * 1.7))
            tris(Ps, Ns, Cs)
            Pv = gitter(VK_); Nv = normalen(Pv, True); Cv = np.zeros((Pv.shape[0] - 1, Pv.shape[1] - 1, 3)); holz = np.array(graben.HOLZ)
            for a_ in range(Cv.shape[0]):
                fa = 0.92 + 0.16 * _hash01(ss[idx[a_]] // 1.2 + 7 * sd)                                     # je Hurde (1,2 m) ein anderer Ton
                for j in range(Cv.shape[1]): Cv[a_, j] = holz * fa * (0.78 if j % 2 else 1.08) * (0.62 if j == 0 else 1.0)     # Flechtlagen hell/dunkel, unten Erde
            tris(Pv, Nv, Cv)
            for a_, i in enumerate(idx):                                                          # Pfaehle 4 cm vor der Verkleidung
                if (ss[i] % 1.2) >= st or tp[a_] < 0.7: continue
                u, v, z, w = self.auf(B, ss[i]); nx, ny = -math.sin(w) * sd, math.cos(w) * sd; d = 0.64
                p0 = (self.x0 + u + nx * d, self.y0 + v + ny * d, float(self.G.z(u + nx * d, v + ny * d)) - 0.10); I.limb(g, p0, (p0[0] + nx * 0.07, p0[1] + ny * 0.07, p0[2] + 0.10 + 1.24 * H[i] * tp[a_]), 0.045, 0.04, tuple(holz * 0.85), 6)
        wand(1, 0.0, send); wand(-1, 0.0, S[-1] - 31.6); wand(-1, S[-1] - 26.4, send)                 # Ausweiche: hier stehen die zwei vom abgeloesten Regiment
        return g
    def _bahn(self, uu, vv):
        s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(uu), np.diff(vv)))]); zz = np.array([self.G.z(float(u), float(v)) for u, v in zip(uu, vv)]); return (s, uu, vv, zz)
    def auf(self, B, s):
        S, U, V, Z = B; s = float(np.clip(s, 0.0, S[-1])); u, v, z = np.interp(s, S, U), np.interp(s, S, V), np.interp(s, S, Z); u2, v2 = np.interp(min(s + 0.6, S[-1]), S, U), np.interp(min(s + 0.6, S[-1]), S, V); u1, v1 = np.interp(max(s - 0.6, 0), S, U), np.interp(max(s - 0.6, 0), S, V)
        return float(u), float(v), float(z), math.atan2(v2 - v1, u2 - u1)
    def ohne_trichter(self, u, v, k=1.5): return all((u - a) ** 2 + (v - c) ** 2 > (k * w) ** 2 for a, c, w in self.G.krater)

    # ------------------------------------------------------------------------------------------- Figuren (bei Bedarf gebaut, dann behalten)
    def fig(self, key, fn):
        if key not in self._g: self._g[key] = self.R.mesh(fn())
        return self._g[key]
    def deutscher(self, art=0, ph=None, **kw):
        kw.setdefault("h", 1.70 + 0.03 * (art % 4)); return VK.landser(None, rucksack=kw.pop("rucksack", False), nah=True, art=40 + art, bart="schnauz" if art % 3 == 1 else None, walk=ph, **kw)
    def brite(self, art=0, ph=None, **kw):
        kw.setdefault("h", 1.71 + 0.03 * (art % 3)); return front.soldat(deutsch=False, nah=True, walk=ph, **kw)
    def g_d(self, art, ph, tempo="walk"): k = int(ph * NP) % NP; return self.fig(("d", art, k, tempo), lambda: self.deutscher(art, k / NP, tempo=tempo))
    def g_b(self, art, ph): k = int(ph * NP) % NP; return self.fig(("b", art, k), lambda: self.brite(art, k / NP))
    def g_steh(self, deutsch, art): return self.fig(("s", deutsch, art), lambda: self.deutscher(art, turn=0.2 * math.sin(art * 2.1)) if deutsch else self.brite(art, turn=0.2 * math.sin(art * 1.7)))
    def g_wink(self, deutsch, art, t):
        k = int((t * 1.25 + art * 0.37) * 8) % 8; w = math.sin(2 * math.pi * k / 8)
        return self.fig(("w", deutsch, art, k), lambda: (self.deutscher if deutsch else self.brite)(art, reach=(None, (0.12, -0.30 - 0.20 * w, 1.98 + 0.03 * math.cos(4 * math.pi * k / 8))), turn=0.1 * w))
    def g_wenzl(self, ph=None, **kw):
        if ph is None: return self.fig(("wz", tuple(sorted(kw.items()))), lambda: MS.wenzl_fig(None, rucksack=kw.pop("rucksack", False), **kw))
        k = int(ph * NP) % NP; return self.fig(("wzg", k, tuple(sorted(kw.items()))), lambda: MS.wenzl_fig(None, walk=k / NP, **kw))
    def g_offizier(self, ph=None, hand=0.0):
        import befehl as BF
        if ph is not None: k = int(ph * NP) % NP; return self.fig(("of", k), lambda: BF.offizier(walk=k / NP))
        k = int(round(hand * 8)); u = k / 8.0
        return self.fig(("ofh", k), lambda: BF.offizier(reach=(None, (0.42 * u + 0.05, -0.24, 0.95 + 0.62 * u)) if k else None, turn=0.0))

    def _rufer(self):
        f = self.deutscher(5); zc = float(f.Hd[2, 3]); return self.deutscher(5, reach=((0.13, 0.10, zc - 0.05), (0.13, -0.10, zc - 0.05)), lean=-0.04)
    def _zigarren(self, ph):
        g = self.deutscher(7, ph, reach=((0.30, 0.11, 1.07), (0.30, -0.11, 1.07)), h=1.76); b = Geo(); b.box((0.20, -0.125, 1.035), (0.40, 0.125, 1.115), (0.44, 0.27, 0.13)); b.box((0.215, -0.11, 1.115), (0.385, 0.11, 1.121), (0.74, 0.62, 0.40)); I.add(g, b); return g
    def _harmonika(self):
        f = self.brite(1); zc = float(f.Hd[2, 3]); g = self.brite(1, reach=((0.135, 0.055, zc - 0.07), (0.135, -0.055, zc - 0.07)), nod=0.06); b = Geo(); b.box((0.125, -0.07, zc - 0.085), (0.155, 0.07, zc - 0.055), (0.74, 0.74, 0.76)); I.add(g, b); return g
    def _helm(self):
        h = Geo(); h.sphere((0, 0, 0), 1.0, (0.40, 0.42, 0.34), 0.0, 14, 8); g = Geo(); I.add(g, h, I.sc(0.112, 0.104, 0.098)); I.limb(g, (0, 0, 0.085), (0, 0, 0.165), 0.016, 0.006, (0.40, 0.42, 0.34), 6)
        g.box((0.07, -0.07, -0.035), (0.155, 0.07, -0.022), (0.36, 0.38, 0.31)); g.box((-0.14, -0.06, -0.045), (-0.07, 0.06, -0.032), (0.36, 0.38, 0.31)); return g
    def _brite_helm(self, art, **kw):
        g = self.brite(art, muetze=False, **kw); zc = float(g.Hd[2, 3]); hr = float(g.hr); I.add(g, self._helm(), I.tr(0.0, 0.0, zc + hr * 0.52)); return g

    # ------------------------------------------------------------------------------------------- gebackene Gruppen
    def _menge(self, r):
        """E: rund 200 Briten und 240 Deutsche in lockeren Gruppen zwischen den Linien (Mengenfiguren, ein Netz)."""
        g = Geo(); ab = self.ab; FG = np.array((0.34, 0.37, 0.33)); self.menge_d = []; self.menge_b = []
        typ_d = [LF.mann(None, col=FG * f_, gewehr=False, gepaeck=False, hut=(0.38, 0.40, 0.37)) for f_ in (0.92, 1.0, 1.08)]
        typ_b = [MS.brite(None, gewehr=False, gepaeck=False) for _ in range(2)]
        nd = nb = 0; ver = 0
        while (nd < 240 or nb < 200) and ver < 4000:
            ver += 1; cu = r.uniform(-ab * 0.70, -ab * 0.30); cv = r.uniform(-78.0, 82.0); n = int(r.integers(3, 9)); rad = 0.9 + 0.22 * n
            if abs(cv - 62.0) < 14 and abs(cu + ab * 0.52) < 16: continue                      # nicht in der Ruine
            pb = float(np.clip(0.5 - (cu + ab * 0.5) / (ab * 0.5), 0.15, 0.85))               # westlich mehr Khaki, oestlich mehr Feldgrau
            for k in range(n):
                w = 2 * math.pi * (k + r.uniform(-0.3, 0.3)) / n; u = cu + rad * math.cos(w) * r.uniform(0.8, 1.15); v = cv + rad * math.sin(w) * r.uniform(0.8, 1.15)
                if not self.ohne_trichter(u, v, 1.2): continue
                b_ = (r.random() < pb and nb < 200) or nd >= 240
                if b_ and nb >= 200: continue
                I.add(g, typ_b[k % 2] if b_ else typ_d[int(r.integers(3))], I.place(self.x0 + u, self.y0 + v, self.G.z(u, v), w + math.pi + r.uniform(-0.4, 0.4), r.uniform(0.96, 1.04)))
                if b_: nb += 1; self.menge_b.append((u, v))
                else: nd += 1; self.menge_d.append((u, v))
        self.m_menge = self.R.mesh(g)
        # Tragen: zwei Mann, zugedeckte Last
        import gheluvelt as GH
        def trage(ph):
            t = GH.trage(ph, last=False); d = Geo(); d.sphere((0, 0, 0), 1.0, (0.50, 0.47, 0.40), 0.0, 14, 8); I.add(t, d, I.tr(0.0, 0.0, 0.80) @ I.sc(0.88, 0.25, 0.13)); return t
        self.m_trage = [self.R.mesh(trage(k / NP)) for k in range(NP)]

    def rwelt(self):
        """Einstellung O spielt in DERSELBEN Welt wie r_hand (Ruine, Boden mit Trittspuren, Christbaum-Kreis, Paare, Wenzl und der herankommende Englaender):
        r_hand.Szene wird mit diesem Renderer und diesem Frontmodell aufgebaut (r_hand.py bleibt unveraendert; Aenderungen dort ziehen hier automatisch mit).
        Dazu kommen nur die eigenen zwei Gruppen (Mundharmonika, Pickelhauben) seitlich der Kamerafahrt – im Schlussbild 1345,4 sind sie aus dem Bild."""
        if getattr(self, "RH", None) is not None: return self.RH
        import r_hand
        alt_r, alt_f = drei.Renderer, front.Front; drei.Renderer = lambda *a, **k: self.R; front.Front = lambda *a, **k: self.F
        try: RH = r_hand.Szene()
        finally: drei.Renderer, front.Front = alt_r, alt_f
        self.RH = RH; PW = RH.PW; f = np.array((math.sin(math.radians(340.0)), math.cos(math.radians(340.0)))); rgt = np.array((f[1], -f[0]))
        Ce = PW[:2] + (-0.9, 1.6) - f * 10.5 * math.cos(math.radians(8.0)); self.f_end, self.Ce = f, Ce                         # Ort der Schlusskamera (Grundriss)
        G = RH.G; xy = lambda q: (float(q[0]), float(q[1]), float(G.z(q[0] - self.F.x0, q[1] - self.F.y0)))
        g = Geo(); setz = lambda fg, q, ang: I.add(g, fg, I.place(*xy(q), ang))
        H = Ce + 3.4 * rgt + 1.8 * f; self.pH = xy(H); w0 = math.atan2(-f[1], -f[0])                                               # Mundharmonika: rechts der Fahrt
        setz(self._harmonika(), H, w0 + 0.9); setz(self.deutscher(2, arms=((0.1, 0.25), (0.1, 0.2))), H + 1.1 * rgt + 0.6 * f, w0 + 2.9); setz(self.deutscher(4, turn=0.3), H + 0.2 * rgt + 1.3 * f, w0 - 1.6); setz(self.brite(2, turn=-0.4), H + 1.3 * rgt - 0.7 * f, w0 + 3.9)
        Pq = Ce - 3.3 * rgt + 3.2 * f; self.pP = xy(Pq)                                                                              # Pickelhauben: links der Fahrt
        setz(self._brite_helm(0, reach=(None, (0.10, -0.16, 1.62))), Pq, w0 - 0.6); setz(self._brite_helm(2, turn=0.35), Pq - 1.0 * rgt + 0.8 * f, w0 - 1.2)
        setz(VK.landser(None, rucksack=False, nah=True, art=46, muetze=False, h=1.75, arms=((0.2, 0.5), (0.1, 0.2))), Pq + 0.3 * rgt + 1.4 * f, w0 + 2.4); setz(VK.landser(None, rucksack=False, nah=True, art=47, muetze=False, h=1.71, turn=-0.3), Pq - 1.4 * rgt - 0.5 * f, w0 + 0.9)
        self.m_treff = self.R.mesh(g); return RH

    def _baum(self):
        """N: kleine Fichte mit Kerzen auf der Brustwehr."""
        v = self.vB; u = self.uc(v) - 2.3; z = self.G.z(u, v); g = Geo(); self.kerzen = []; gr = (0.13, 0.27, 0.16)
        g.box((-0.16, -0.16, 0.0), (0.16, 0.16, 0.06), (0.33, 0.28, 0.20))                                      # Stamm: in fichte()
        # Runde 14 (Pruefer 1329–1334: glatte Kegel, Kerzen als grosse Kugeln): gestufte, unregelmaessige Zweiglagen (r_hand.fichte), kleine Kerzen
        from r_hand import fichte
        for p in fichte(g, (0.0, 0.0, 0.06), 1.42, 0.47, np.random.default_rng(1326), lagen=4, z0=0.20, gruen=np.array(gr) * 0.92, kerzen=(4, 4, 3, 0)):
            self.kerzen.append((self.x0 + u + p[0], self.y0 + v + p[1], z + p[2]))
        self.pB = (u, v, z); b = Geo(); I.add(b, g, I.place(self.x0 + u, self.y0 + v, z, 0.0)); self.m_baum = self.R.mesh(b)
        f = Geo(); f.sphere((0, 0, 0), 1.0, (1.0, 0.80, 0.42), 1.0, 8, 6); self.m_flamme = self.R.mesh(f)
        self.vGl = v + 1.5; self.vOf = v - 2.6

    def _kleinzeug(self):
        q = Geo(); q.sphere((0, 0, 0), 1.0, (0.96, 0.96, 0.98), 0.0, 10, 6); self.m_rauch = self.R.mesh(q)

    def _glocke(self, k):
        w = math.sin(2 * math.pi * k / 8); f = self.deutscher(9); zc = float(f.Hd[2, 3]); hx, hy, hz = 0.30, -0.24 - 0.10 * w, zc + 0.16 + 0.03 * abs(w)
        g = self.deutscher(9, reach=(None, (hx, hy, hz)), turn=-0.15); b = Geo(); b.revolve([(0.0, 0.0), (0.035, -0.01), (0.05, -0.08), (0.075, -0.14), (0.0, -0.14)], 10, (0.78, 0.62, 0.26)); I.add(g, b, I.tr(hx, hy, hz - 0.02) @ I.rx(0.5 * w)); return g

    # ------------------------------------------------------------------------------------------- Welt zeichnen
    def schatten(self, stat, dyn):
        R, G = self.R, self.G; key = tuple(id(m[0]) for m in stat); sd = tuple(round(float(x), 5) for x in R.env["sunDir"])
        if dyn or key != self._skey or sd != self._sdir:
            R.sonne([G.m_band, G.m_feld, G.m_ausbau, G.m_leute, G.m_feld2] + list(stat), center=(G.x0 - G.ab / 2, G.y0, self.F.z0), radius=300.0, soft=0.5); self._skey = None if dyn else key; self._sdir = sd
        if dyn:
            fb = R._sunfbo[1]; fb.use(); sp = R.sprog
            for m, M in dyn:
                k = id(m[0])
                if k not in R._vbo: continue
                if k not in R._svao: R._svao[k] = R.ctx.vertex_array(sp, [(R._vbo[k], "3f 28x", "p")])
                sp["M"].write(np.asarray(M, float).T.astype("f4").tobytes()); R._svao[k].render()
            sp["M"].write(np.eye(4).T.astype("f4").tobytes())

    def welt(self, cam, L, tl, dyn=(), stat=(), leben=True, fog=1.0):
        R, G = self.R, self.G; R.env = {k: L[k] for k in ("sunDir", "sunCol", "skyCol", "gndCol", "fogCol", "zenith", "stars")}; R.lights = []
        self.schatten(stat, dyn); R.shadow(None); R.begin(cam, fog=fog * 0.9 / max(cam.dist * 9.0, 260.0))
        e = np.array(cam.eye, float); D = 0.8 * cam.far
        if L["scheibe"] > 0.01:
            p = e + np.array(L["sunDir"]) * D; s = L["scheibe"]
            for rad, al, em in [(900.0 * 0.945 ** k, 0.012 + 0.0012 * k, 1.0 + 0.02 * k) for k in range(44)] + [(70.0, 1.0, 3.4)]:
                R.draw(G.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad * D / 6000.0), alpha=al * s, emis=em, lit=0.0, depth_write=False)
        R.draw(G.m_wolken, I.place(e[0], e[1], e[2] - 0.02 * cam.far, 0.0, 0.55 * cam.far), alpha=L["wa"], lit=0.0, tint=L["wolke"], depth_write=False)
        R.draw(G.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum); R.draw(G.m_feld); R.draw(G.m_band); R.draw(G.m_ausbau); R.draw(G.m_leute); R.draw(G.m_feld2)
        for m in stat: R.draw(m)
        for m, M in dyn: R.draw(m, M)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
        if a > 0.01: R.line(G.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
        if leben: G.leben(cam, tl)

    def modell(self, cam, L, fog=None):
        """Gelaendemodell der Front (front.tagbild) fuer die Bilder von weit oben; ohne Sonnenschattenkarte."""
        R = self.R; R.env = {k: L[k] for k in ("sunDir", "sunCol", "skyCol", "gndCol", "fogCol", "zenith", "stars")}; R.lights = []; R.sonne(()); self._skey = None; self._sdir = None; F = self.F
        R.shadow(None); R.begin(cam, fog=fog); reif = (0.86, 0.89, 0.95, 0.74)                                  # wie front.tagbild, aber mit Schneedecke (Frost seit dem 24.)
        R.draw(F.m_gel, tint=reif); R.draw(F.m_ort); R.draw(F.m_baum); R.draw(F.m_flick_zu, tint=reif); R.draw(F.m_kasten, tint=reif); R.draw(F.m_tag, tint=(0.86, 0.88, 0.92, 0.25)); R.draw(F.m_weiden)
        R.line(F.l_str, (0.50, 0.50, 0.54), 7.0, 0.5, meters=True, depth="vorn", vor=0.3)

    def rauch(self, p, u, gross=1.0, a=0.5):
        """Rauch-/Schneewoelkchen: u = 0..1 Lebenslauf."""
        if 0.0 < u < 1.0: self.R.draw(self.m_rauch, I.place(p[0] + 0.5 * u * gross, p[1], p[2] + 0.5 * u * gross, 0.0, gross * (0.18 + 0.75 * u)), alpha=a * min(1.0, u * 8) * (1 - u) ** 1.4, lit=0.3, emis=0.6, depth_write=False)

    def ende(self, o, bloom=0.42, vig=0.32, thr=1.0): return self.R.end(o.im if o is not None and o.used else None, bloom=bloom, thr=thr, vig=vig, fade=1.0)
    def lupenbild(self, lc, L, tl, dyn=(), stat=()):
        self.welt(lc, L, tl, dyn, stat); li = Image.fromarray(self.R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0)); w, h = li.size; return li.crop(((w - h) // 2, 0, (w + h) // 2, h))

    def geher(self, dyn, deutsch, art, u, v, ang, weg, tempo="walk"):
        ph = weg / SCHRITT; m = self.g_d(art, ph, tempo) if deutsch else self.g_b(art, ph); dyn.append((m, I.place(*self.P(u, v), ang)))

    def blatt(self, o, a, x, y, kopf, zeilen, b=560):
        """Berichtsblatt: helles Papier, Kopfzeile, Zeilen [(Text, Farbe, Deckkraft)]."""
        if a <= 0.004: return
        h = 96 + 58 * len(zeilen); o.plate((x + 5, y + 6, x + b + 5, y + h + 6), a * 0.35, fill=(0, 0, 0), border=(0, 0, 0), radius=4); o.plate((x, y, x + b, y + h), a * 0.96, fill=(226, 218, 198), border=(150, 138, 112), radius=4)
        o.text((x + 30, y + 20), kopf, size=20, fill=(96, 84, 66), alpha=a, spacing=2.0, shadow=False); o.line([(x + 30, y + 58), (x + b - 30, y + 58)], (150, 138, 112), 1.5, a)
        for k, (s, col, al) in enumerate(zeilen):
            if al > 0.004: o.text((x + 30, y + 80 + 58 * k), s, size=27, fill=col, alpha=a * al, shadow=False)

    # ------------------------------------------------------------------------------------------- Runde 12: Kameras und Uebergaenge ohne Schnitt
    # Jede Einstellung hat eine eigene Kamera k_*(t) und zeichnet mit einer uebergebenen Kamera (s_*(t, cam)). An den Grenzen laufen beide Kameras
    # ineinander (Ziel, log. Abstand, Winkel), beide Welten werden mit DERSELBEN Kamera gezeichnet und kurz ueberblendet: das liest sich als Fahrt
    # bzw. Zeitraffer, nicht als Schnitt (Nutzer: bis 9:12 kein Schnitt, nur Schwenk, Zoom, Zeitraffer).
    def _tmp(self, name, geo):
        """Je Bild neu gebautes Netz; das alte Netz samt VBO/Schatten-VAO freigeben (CLAUDE.md, Flimmern Regel 1)."""
        R = self.R; alt = self._tm.pop(name, None) if hasattr(self, "_tm") else None
        if not hasattr(self, "_tm"): self._tm = {}
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = self._tm[name] = R.mesh(geo); return m
    def pw(self):
        """Die Welt von p_weihnachtstag (St. Yvon), mit diesem Renderer/Frontmodell/Graben gebaut – q faengt in ihr an und fliegt aus ihr hinauf."""
        if getattr(self, "PW_", None) is None:
            import p_weihnachtstag as PWM
            self.PW_ = PWM.Szene(R=self.R, F=self.F, G=self.G); sy = front.ST_YVON
            self.off_p = np.array((sy[0] - (self.x0 + PWM.CU), sy[1] - (self.y0 + PWM.CV), float(self.F.h(*sy)) - float(self.G.z(PWM.CU, PWM.CV))))   # St.-Yvon-Welt -> Modellort St. Yvon
        return self.PW_
    @staticmethod
    def cmix(A, B, w):
        """Zwei Kameras mischen: Abstand logarithmisch; das Ziel folgt dem Abstand (beim Hineinzoomen ist es frueh am neuen Ziel), Azimut auf kurzem Weg."""
        lA, lB = math.log(A.dist), math.log(B.dist); d = math.exp(lA + (lB - lA) * w)
        wt = (d - A.dist) / (B.dist - A.dist) if abs(B.dist - A.dist) > 0.05 * max(A.dist, B.dist) else w
        wt = min(1.0, max(0.0, wt)); da = ((B.az - A.az + 180.0) % 360.0) - 180.0
        return Cam(A.target + (B.target - A.target) * wt, d, A.az + da * w, A.el + (B.el - A.el) * w, A.fov + (B.fov - A.fov) * w)
    @staticmethod
    def schieb(c, d): return c if d is None else Cam(np.asarray(c.target, float) + d, c.dist, c.az, c.el, c.fov)
    def _post(self, im, o):
        """Overlay auf ein fertiges Bild legen."""
        if o is None or not o.used: return im
        from PIL import Image as _I
        b = _I.fromarray(im).convert("RGBA"); ov = o.im if o.im.size == b.size else o.im.resize(b.size, _I.LANCZOS); b.alpha_composite(ov); return np.asarray(b.convert("RGB"))

    # ------------------------------------------------------------------------------------------- 0 · Anfang in der Welt von St. Yvon (Fortsetzung von p)
    def k_pwelt(self, t): return self.pw().kam(t)
    def s_pwelt(self, t, cam=None):
        P = self.pw(); cam = cam or self.k_pwelt(t); im = P.bild(t, cam); self._skey = None; self._sdir = None; return im

    # ------------------------------------------------------------------------------------------- A · Modell: von St. Yvon nach Norden
    def k_modell(self, t):
        F = self.F; sy, un = front.ST_YVON, (self.x0, self.y0); hz = float(F.h(*sy)); mi = ((sy[0] + un[0]) / 2, (sy[1] + un[1]) / 2); v = self.vR; u = self.uc(v) - 0.56
        return KG.fahrt([(1198.6, (sy[0] - 0.5, sy[1] - 23.6, hz + 1.0, 300.0, -31.0, 50.0, 34.0)), (1199.8, (sy[0] - 0.5, sy[1] - 23.6, hz + 1.0, 430.0, -30.0, 52.0, 34.0)),
                         (1201.0, (mi[0], mi[1] - 260.0, F.z0, 3700.0, -24.0, 58.0, 36.0)), (1202.3, (un[0] + 220.0, un[1] - 640.0, F.z0, 2500.0, -62.0, 54.0, 36.0)),
                         (1203.8, (self.x0 + u - 2.0, self.y0 + v + 0.9, F.z0 + 1.0, 110.0, -100.0, 30.0, 36.0))], t)
    def s_modell(self, t, cam=None):
        F = self.F; sy, un = front.ST_YVON, (self.x0, self.y0); cam = cam or self.k_modell(t)
        self.modell(cam, MODELL); o = Overlay(cam)
        px = lambda p: (lambda q: None if q is None else (q[0], q[1]))(cam.px(p)); Q = [px((x, y, float(F.h(x, y)) + 3.0)) for x, y in self.weg_n]
        dl = [px((float(x), float(y), float(F.h(x, y)) + 3.0)) for x, y in F.dl]; dl = [q for q in dl if q is not None]
        if len(dl) > 2: KG.strich(o, KG.glatt(dl, 2), 1.0, ROT, 3.0, 0.8 * ramp(cam.dist, 250.0, 700.0))
        if all(q is not None for q in Q): KG.weg(o, KG.glatt(Q, 2), ease(ramp(t, 1199.4, 1201.5)), AMBER, 1.0); KG.ankunft(o, Q[-1], t, 1201.5, AMBER, 1.0)
        KG.schild(o, (sy[0], sy[1], float(F.h(*sy)) + 5), "ST. YVON", ramp(t, 1198.9, 1199.4) * (1 - ramp(t, 1202.6, 1203.0)), 80, 40, 28, TEXT); KG.schild(o, (front.MESSINES[0], front.MESSINES[1], float(F.h(*front.MESSINES)) + 10), "MESSINES", ramp(t, 1199.8, 1200.3) * (1 - ramp(t, 1202.6, 1203.0)), 70, -50, 28, TEXT)
        KG.schild(o, (un[0], un[1], F.z0 + 3), "WENZL'S TRENCH", ramp(t, 1200.4, 1200.9) * (1 - ramp(t, 1203.0, 1203.4)), -330, -40, 28, AMBER, sub="HELD BY THE SISTER REGIMENT")
        KG.tafel(o, "25 DECEMBER 1914", "LESS THAN 3 KM NORTH OF ST. YVON", ramp(t, 1198.9, 1199.4) * (1 - ramp(t, 1202.9, 1203.3)))
        return self.R.end(o.im if o.used else None, bloom=0.42, thr=1.0, vig=0.25, fade=1.0)

    # ------------------------------------------------------------------------------------------- B · Heiligabend: der Rufer
    def k_rufer(self, t):
        v = self.vR; u = self.uc(v) - 0.56; z = self.G.z(u, v)
        return KG.fahrt([(1202.8, (self.x0 + u - 2.2, self.y0 + v + 0.9, z + 1.75, 6.6, 250.0, 12.0, 36.0)), (1210.2, (self.x0 + u - 2.4, self.y0 + v + 0.7, z + 1.75, 5.8, 256.0, 11.0, 36.0))], t)
    def s_rufer(self, t, cam=None):
        v = self.vR; u = self.uc(v) - 0.56; z = self.G.z(u, v); m = self.fig("rufer", self._rufer); M = I.place(self.x0 + u, self.y0 + v, z, math.pi)
        cam = cam or self.k_rufer(t)
        self.welt(cam, ABEND, t - 1180.0, dyn=[(m, M)]); o = Overlay(cam); kopf = (self.x0 + u - 0.1, self.y0 + v, z + 1.86)
        for k in range(3):                                                                    # Atem des Rufers
            q = ((t - 1203.9) / 1.1 - k * 0.33) % 1.0
            if 1203.9 < t < 1209.3: self.R.draw(self.G.m_hauch, I.place(kopf[0] - 0.25 - 0.6 * q, kopf[1], kopf[2] - 0.22 + 0.12 * q, 0.0, 0.05 + 0.14 * q), alpha=0.30 * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
        blase.zeichne(o, cam, kopf, "ruf", pulse(t, 1203.9, 1207.3, 0.25, 0.3), "l", 1.0); blase.zeichne(o, cam, kopf, "keinschuss", pulse(t, 1207.4, 1209.5, 0.25, 0.3), "l", 1.15)
        KG.tafel(o, "CHRISTMAS EVE", "“YOU NO SHOOT, WE NO SHOOT”" if t >= 1207.4 else "24 DECEMBER 1914", ramp(t, 1203.7, 1204.2) * (1 - ramp(t, 1209.5, 1209.9)))
        KG.schild(o, self.G.p_brit, "BRITISH LINE", pulse(t, 1204.6, 1207.2, 0.4, 0.4), -200, -70, 26, KHAKI)
        return self.ende(o, bloom=0.5, vig=0.38)

    # ------------------------------------------------------------------------------------------- C · Weihnachtsmorgen: die Briten schiessen
    SCHUSS = ((1210.4, -34.0), (1211.3, 22.0), (1212.1, -8.0), (1212.9, 48.0), (1213.6, -52.0), (1214.3, 8.0), (1215.2, -22.0), (1216.4, 36.0), (1217.3, -40.0), (1218.0, 14.0))
    def k_feuer(self, t):
        ab = self.ab; return KG.fahrt([(1209.0, (self.x0 - ab * 0.5, self.y0 + 6.0, self.F.z0, 150.0, 284.0, 21.0, 38.0)), (1219.0, (self.x0 - ab * 0.5, self.y0 + 14.0, self.F.z0, 138.0, 290.0, 19.0, 38.0))], t)   # Runde 12: von Osten ueber die eigene Linie (vorher Azimut 340: der Uebergang vom Rufer waere ein Reissschwenk)
    def s_feuer(self, t, cam=None):
        cam = cam or self.k_feuer(t)
        self.welt(cam, VORMITTAG, t - 1170.0)
        for t0, v in self.SCHUSS:
            ub = self.ub(v); uc = self.uc(v); p = self.P(ub + 1.6, v, 0.8); u = (t - t0) / 3.2; self.rauch(p, u, 4.5, 0.7)
            if 0.0 <= t - t0 < 0.09: self.R.schein((p[0] + 0.5, p[1], p[2]), 2.2, (1.0, 0.85, 0.55), 0.8)
            self.rauch(self.P(uc - 2.4, v + 3.0, 0.2), (t - t0 - 0.2) / 1.6, 2.6, 0.7)                   # Einschlag im Aufwurf: Schnee stiebt
        o = Overlay(cam); KG.tafel(o, "CHRISTMAS MORNING", "25 DECEMBER 1914", ramp(t, 1210.0, 1210.5) * (1 - ramp(t, 1218.0, 1218.4)))
        KG.schild(o, self.G.p_brit, "BRITISH LINE", pulse(t, 1210.6, 1218.6, 0.4, 0.4), 90, -70, 28, KHAKI, sub="FIRING INTO THE AFTERNOON")
        KG.schild(o, self.G.p_deutsch, "THE BAVARIANS", pulse(t, 1215.5, 1218.6, 0.4, 0.4), 90, 70, 28, GRAU, sub="NO SHOT IN RETURN")
        return self.ende(o)

    # ------------------------------------------------------------------------------------------- D/E · der Eine mit den Zigarren, dann die Menge (EINE Einstellung)
    V_Z = 1.12; T_HEB = (1220.9, 1221.8); T_KL = (1222.0, 1224.1); T_AUF = (1224.15, 1224.95); T_STOP = 1237.6
    def zig(self, t):
        """Der Mann mit den Zigarren (Runde 12, Nutzer 7:25: Herausklettern besser): stellt die Kiste auf die Deckung (1220,9–1221,8), klettert (klettern.pose, 1222,0–1224,1),
        hebt die Kiste oben auf (1224,15–1224,95), geht aufrecht nach Westen, bleibt 1237,6 stehen. -> dict(u, v, z, d, art, c, H, ...)"""
        v = self.vZ; u0 = self.uc(v) - 0.56; z0 = self.G.z(u0, v)
        H = getattr(self, "_HZ", None)
        if H is None: import klettern as KL_; H = self._HZ = KL_.krone(self.G, u0, v)
        if t < self.T_KL[0]: return dict(art="steh", u=u0, v=v, z=z0, d=0.0, H=H, heb=ease(ramp(t, *self.T_HEB)))
        if t < self.T_KL[1]: return dict(art="klettern", u=u0, v=v, z=z0, d=0.0, H=H, c=(t - self.T_KL[0]) / (self.T_KL[1] - self.T_KL[0]))
        if t < self.T_AUF[1]: return dict(art="auf", u=u0 - 1.15, v=v, z=z0 + H, d=0.0, H=H, b=(t - self.T_AUF[0]) / (self.T_AUF[1] - self.T_AUF[0]))
        tw = t - self.T_AUF[1]; T = self.T_STOP - self.T_AUF[1]; L = self.V_Z * (T - 0.8)                  # Weg mit weichem Anlauf (0,8 s) und weichem Halt (1,2 s)
        def s_(x):
            if x < 0.8: return self.V_Z * x * x / 1.6
            if x < T - 1.2: return self.V_Z * (x - 0.4)
            y = min(x, T) - (T - 1.2); return self.V_Z * (T - 1.6) + self.V_Z * (y - y * y / 2.4)
        d = s_(tw); u = u0 - 1.15 - d; zg = self.G.z(u, v); z = zg + max(0.0, z0 + H - zg) * (1.0 - ease(min(1.0, d / 1.3)))
        return dict(art="geht" if tw < T else "steht", u=u, v=v, z=z, d=d, H=H)
    def _kiste(self):
        b = Geo(); b.box((-0.10, -0.125, 0.0), (0.10, 0.125, 0.08), (0.44, 0.27, 0.13)); b.box((-0.085, -0.11, 0.08), (0.085, 0.11, 0.086), (0.74, 0.62, 0.40)); return b
    def zig_geo(self, t, Z):
        """Figur (und Kiste) des Mannes zur Zeit t als Geo im Weltsystem."""
        import klettern as KL_
        g = Geo(); x, y = self.x0 + Z["u"], self.y0 + Z["v"]; H = Z["H"]; KX = (1.0, -0.48)                           # Kiste auf der Deckungskrone: 1,32 m voraus, 0,48 m rechts
        kiste_auf = lambda: I.add(g, self._kiste(), I.place(x, y, Z["z"], math.pi) @ I.tr(KX[0], KX[1], H + 0.02))
        if Z["art"] == "steh":
            e = Z["heb"]; hp = np.array((0.30, 0.0, 1.07)) * (1 - e) + np.array((0.98, KX[1], H + 0.12)) * e; ri = 0.11 * (1 - e) + 0.08 * e
            f = self.deutscher(7, reach=((hp[0], hp[1] + ri, hp[2]), (hp[0], hp[1] - ri, hp[2])), lean=0.22 * e, nod=0.10 + 0.15 * e, h=1.76)
            if e < 0.999: I.add(f, self._kiste(), I.tr(hp[0] + 0.0, hp[1], hp[2] - 0.035) if e < 0.02 else I.tr(*(np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)) / 2 + (0.0, 0.0, -0.035)))
            I.put(g, f, x, y, Z["z"], math.pi)
            if e >= 0.999: kiste_auf()
        elif Z["art"] == "klettern":
            P, le, re = KL_.pose(Z["c"], H, 1.0); f = self.deutscher(7, pose=P, lean=le, reach=re, nod=KL_.kopfnicken(Z["c"]), h=1.76); I.put(g, f, x, y, Z["z"], math.pi); kiste_auf()
        elif Z["art"] == "auf":                                                                                      # oben: buecken, Kiste greifen, aufrichten
            b = Z["b"]; bu = math.sin(math.pi * min(1.0, b)); kx, ky = KX[0] - 1.15, KX[1]; hz = 0.12 + 0.95 * (1 - bu)
            hx = (kx + 0.12) * bu + 0.30 * (1 - bu); hy = ky * bu
            f = self.deutscher(7, reach=((hx, hy + 0.11, hz), (hx, hy - 0.11, hz)), lean=0.62 * bu, nod=0.25 * bu, h=1.76)
            if b < 0.5: I.add(g, self._kiste(), I.place(x, y, Z["z"], math.pi) @ I.tr(kx, ky, 0.02))
            else: I.add(f, self._kiste(), I.tr(*(np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)) / 2 + (0.0, 0.0, -0.035)))
            I.put(g, f, x, y, Z["z"], math.pi)
        else:
            ph = Z["d"] / SCHRITT if Z["art"] == "geht" else None; k = None if ph is None else int(ph * NP) % NP
            m = self.fig(("zig", k), lambda: self._zigarren(None if k is None else k / NP)); return None, m, I.place(x, y, Z["z"], math.pi)
        return g, None, None
    def briten_lupe(self, t):
        """Lupe 1231–1238 (Nutzer 7:34–7:41): drueben beobachten ihn Briten; einer legt an, ein anderer legt die Hand auf dessen Gewehr und drueckt es hinunter.
        ANNAHME (Wunsch des Nutzers, nicht belegt – belegt ist nur: er wurde nicht beschossen)."""
        v = self.vZ; u0 = self.ub(v) + 0.5; g = Geo(); out = {}
        an = ease(ramp(t, 1232.0, 1233.0)); hd = ease(ramp(t, 1234.5, 1235.3)); lo = ease(ramp(t, 1235.4, 1236.5))
        a1 = an * (1 - lo)
        r1 = tuple(np.array(p0) * (1 - a1) + np.array(p1) * a1 for p0, p1 in (((0.38, 0.10, 1.02), (0.52, -0.02, 1.37)), ((0.16, -0.14, 0.98), (0.24, -0.16, 1.36))))
        z1 = float(self.G.z(u0, v - 0.5)) + 0.80; x1, y1 = self.x0 + u0, self.y0 + v - 0.5
        f1 = self.brite(5, reach=r1, lean=0.16 * a1, nod=-0.04 * a1 + 0.12 * (1 - a1)); hl, hr = np.asarray(f1.hands[0], float), np.asarray(f1.hands[1], float); e = (hl - hr) / np.linalg.norm(hl - hr)
        I.limb(f1, tuple(hr - e * 0.28), tuple(hl + e * 0.52), 0.024, 0.014, (0.28, 0.18, 0.10), 6); griff = hl + e * 0.30
        I.put(g, f1, x1, y1, z1, 0.0); gw = np.array((x1 + griff[0], y1 + griff[1], z1 + griff[2]))
        x2, y2 = self.x0 + u0 - 0.15, self.y0 + v + 0.45; z2 = float(self.G.z(u0 - 0.15, v + 0.45)) + 0.80; a2 = -0.55
        rr = None
        if hd > 0.0: q = np.array(I.lokal(gw + (0.0, 0.0, 0.035), x2, y2, z2, a2)); rr = tuple(np.array((0.30, -0.12, 1.15)) * (1 - hd) + q * hd)
        f2 = self.brite(2, reach=(None, rr) if rr is not None else None, turn=0.25 * an, nod=0.08); I.put(g, f2, x2, y2, z2, a2)
        f3 = self.fig("blupe3", lambda: self.brite(1, nod=0.02, turn=-0.15)); M3 = I.place(self.x0 + u0 + 0.05, self.y0 + v - 1.7, float(self.G.z(u0 + 0.05, v - 1.7)) + 0.80, 0.25)
        return g, (f3, M3), (x1, y1, z1)
    def k_zig(self, t):
        v = self.vZ; z = self.G.z(self.uc(v) - 0.56, v); ab = self.ab; zm = self.zig(1231.0); zs = self.zig(1238.5)
        return KG.fahrt([(1217.6, (self.x0 - 26.0, self.y0 + v + 6.0, self.F.z0 + 1.0, 78.0, 296.0, 15.0, 38.0)), (1221.6, (self.x0 + self.uc(v) - 3.5, self.y0 + v + 1.5, z + 1.0, 26.0, 304.0, 11.0, 37.0)),
                         (1225.6, (self.x0 + self.uc(v) - 6.0, self.y0 + v + 0.8, z + 1.0, 16.5, 316.0, 8.0, 36.0)),
                         (1231.0, (self.x0 + zm["u"] - 1.0, self.y0 + v + 1.0, zm["z"] + 1.0, 16.8, 321.0, 8.0, 36.0)), (1237.4, (self.x0 + zs["u"] - 1.5, self.y0 + v + 1.2, zs["z"] + 1.0, 17.0, 326.0, 8.5, 36.0)),   # Runde 12: Ziel folgt ihm, er bleibt im Bild
                         (1239.6, (self.x0 + zs["u"] - 4.0, self.y0 + v + 0.6, zs["z"] + 1.0, 22.0, 329.0, 11.0, 36.0)),          # er steht, die Menschen werden eingeblendet, die Kamera hebt sich langsam
                         (1244.0, (self.x0 - ab * 0.40, self.y0 + v * 0.55, self.F.z0, 62.0, 340.0, 17.0, 37.0)), (1249.0, (self.x0 - ab * 0.5, self.y0 + 8.0, self.F.z0, 124.0, 352.0, 22.0, 38.0)),
                         (1256.0, (self.x0 - ab * 0.5, self.y0 + 12.0, self.F.z0, 118.0, 355.0, 21.0, 38.0))], t)
    def s_zigmenge(self, t, cam=None):
        cam = cam or self.k_zig(t); R = self.R; ab = self.ab; Z = self.zig(t); dyn = []; stat = []
        gz, m, M = self.zig_geo(t, Z)
        if gz is not None: dyn.append((self._tmp("zig", gz), np.eye(4)))
        else: dyn.append((m, M))
        x, y, z = self.x0 + Z["u"], self.y0 + Z["v"], Z["z"]
        if 1229.0 < t < 1239.0:                                                                    # die Briten der Lupe (auch im grossen Bild an ihrem Platz)
            gb, (m3, M3), pb1 = self.briten_lupe(t); dyn.append((self._tmp("blupe", gb), np.eye(4))); dyn.append((m3, M3))
        for k, (v0, u0) in enumerate(((-18.0, -ab * 0.62), (30.0, -ab * 0.58))):                 # Tragen: langsam zur deutschen Linie (ab der Menge)
            w = 0.85 * (t - 1240.0 + 6.0 * k); u = u0 + w; dyn.append((self.m_trage[int(w / SCHRITT * NP) % NP], I.place(*self.P(u, v0 + 0.02 * w), 0.02)))
        am = ease(ramp(t, 1237.7, 1239.6))                                                          # Nutzer 7:40: er bleibt stehen, die Menschen werden eingeblendet
        lup = None; e_l = ease(ramp(t, 1225.7, 1226.5)) * (1 - ease(ramp(t, 1229.0, 1229.7)))
        if e_l > 0.004: lup = ("A BOX OF CIGARS", None, self.lupenbild(KG.lupencam((x, y, z), 62.0, 9.0, 3.3, 1.22, 24.0), TAG, t - 1190.0, dyn), (x - 0.3, y, z + 1.08), e_l, AMBER)
        e_b = ease(ramp(t, 1231.2, 1232.0)) * (1 - ease(ramp(t, 1237.0, 1237.7)))
        if e_b > 0.004: lup = ("THE BRITISH LINE", "WATCHING HIM", self.lupenbild(Cam((pb1[0] + 0.25, pb1[1] + 0.2, pb1[2] + 1.35), 3.7, 335.0, 12.0, 32.0), TAG, t - 1190.0, dyn), (pb1[0], pb1[1], pb1[2] + 1.6), e_b, KHAKI)
        def welt_(mit):
            self.welt(cam, TAG, t - 1190.0, dyn=dyn, stat=[self.m_menge] if mit else [])
            for k in range(2):                                                                      # Atem des Mannes
                q = ((t - 1218.0) / 3.4 - k * 0.5) % 1.0
                if q < 0.5 and Z["art"] in ("geht", "steht"): q2 = q / 0.5; R.draw(self.G.m_hauch, I.place(x - 0.22 - 0.3 * q2, y, z + 1.60 + 0.1 * q2, 0.0, 0.04 + 0.10 * q2), alpha=0.24 * min(1.0, q2 * 5) * (1 - q2) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
            return R.end(None, bloom=0.42, thr=1.0, vig=0.32, fade=1.0)
        if am < 0.002: im = welt_(False)
        elif am > 0.998: im = welt_(True)
        else: A = welt_(False).astype(np.float32); B = welt_(True).astype(np.float32); im = (A * (1 - am) + B * am + 0.5).astype(np.uint8)   # Einblenden samt Schatten (Bilder mischen statt Schatten umschalten)
        o = Overlay(cam); hof = self.G.hof
        KG.tafel(o, "25 DECEMBER 1914", "AROUND 2 PM", ramp(t, 1218.6, 1219.1) * (1 - ramp(t, 1231.0, 1231.5)))
        KG.schild(o, (hof[0], hof[1], hof[2] - 1.0), "THE FARM", pulse(t, 1219.4, 1222.6, 0.4, 0.4), -60, -90, 26, TEXT)
        KG.schild(o, (x, y, z + 1.25), "NAME UNKNOWN", pulse(t, 1229.9, 1234.6, 0.4, 0.4), 110, -120, 26, AMBER)
        if lup is not None:
            an = cam.px(lup[3])
            if an is not None: KG.lupe(o, lup[2], (430.0, 380.0), 190.0, anker=(an[0], an[1]), col=lup[5], titel=lup[0], unter=lup[1], seite="u", ein=lup[4])
        a = ramp(t, 1231.5, 1232.1) * (1 - ramp(t, 1239.0, 1239.6)); self.blatt(o, a, 1250, 250, "REPORT OF A BRITISH GENERAL", [("He was not fired on.", (40, 34, 28), ramp(t, 1236.9, 1237.3))])
        dim = ramp(t, 1247.9, 1248.6)
        KG.tafel(o, "25 DECEMBER 1914", "BETWEEN THE LINES", ramp(t, 1239.6, 1240.1) * (1 - dim))
        pb = max(self.menge_b, key=lambda q: -abs(q[1] + 30) - abs(q[0] + ab * 0.62)); pd = max(self.menge_d, key=lambda q: -abs(q[1] - 30) - abs(q[0] + ab * 0.38))
        KG.schild(o, self.P(pb[0], pb[1], 1.9), "200 BRITISH", pulse(t, 1240.2, 1247.6, 0.4, 0.4), -220, 90, 28, KHAKI); KG.schild(o, self.P(pd[0], pd[1], 1.9), "EVEN MORE GERMANS", pulse(t, 1242.4, 1247.6, 0.4, 0.4), 120, -90, 28, GRAU)
        tp = self.P(-ab * 0.62 + 0.85 * (t - 1240.0), -18.0 + 0.02 * 0.85 * (t - 1240.0)); KG.schild(o, (tp[0], tp[1], tp[2] + 1.0), "BRINGING IN THE DEAD", pulse(t, 1245.7, 1247.8, 0.35, 0.4), 60, 110, 24, TEXT)
        if dim > 0: o.plate((-4, -4, 1924, 1084), 0.34 * dim * (1 - ramp(t, 1254.5, 1255.1)), fill=(8, 10, 16), border=(8, 10, 16), radius=0)
        a = dim * (1 - ramp(t, 1254.4, 1254.9)); self.blatt(o, a, 660, 380, "REPORT OF A BRITISH GENERAL", [("He was not fired on.", (40, 34, 28), 0.55), ("Hostilities to proceed as usual.", (168, 40, 30), ramp(t, 1251.8, 1252.3))], b=600)
        return self._post(im, o)

    # ------------------------------------------------------------------------------------------- F · Modell: Wenzl oben im Dorf
    def k_dorf(self, t):
        F = self.F; ms = front.MESSINES; un = (self.x0, self.y0); mi = ((ms[0] + un[0]) / 2, (ms[1] + un[1]) / 2)
        return KG.fahrt([(1254.3, (mi[0] - 180, mi[1] - 120, F.z0 + 10, 1750.0, -6.0, 38.0, 36.0)), (1259.4, (mi[0] - 230, mi[1] - 60, F.z0 + 10, 1620.0, -16.0, 36.0, 36.0)), (1263.0, (un[0] + 60, un[1] - 30, F.z0, 700.0, -34.0, 34.0, 36.0))], t)   # Runde 12: Blick nach Norden (vorher Osten) – kurze Wege zur Menge und zur Abloesung
    def s_dorf(self, t, cam=None):
        F = self.F; ms = front.MESSINES; un = (self.x0, self.y0); cam = cam or self.k_dorf(t)
        # Runde 16 (Leiter, Video 21:02: fast weisse Schneekarte, verstreute Punkte, man versteht nicht, was man sieht): Abend kommt frueher (weniger
        # Blendung, mehr Kontrast), die Front als graue deutsche / ROTE gestrichelte britische Linie (Regel des Nutzers: britische Linie rot), das Dorf als
        # Gruppe (Bernstein-Ring), Schild MESSINES links vom Dorf (rechts lief es aus dem Bild), kurze Legende. Kamera unveraendert.
        self.modell(cam, _mix(MODELL, ABEND, 0.5 * ramp(t, 1254.6, 1257.2) + 0.4 * ramp(t, 1257.2, 1261.5)))
        R = self.R; la = ramp(t, 1255.2, 1256.2) * (1 - ramp(t, 1260.9, 1261.7)); br = max(2.5, 0.0046 * cam.dist)
        if la > 0:                                                                                     # Breite ~9 px bei jedem Abstand (fov 36)
            R.line(F.l_deutsch, (0.34, 0.36, 0.42), br, 0.9 * la, emis=0.6, meters=True, depth="vorn", vor=0.3)
            R.line(F.l_brit, (1.0, 0.30, 0.24), br * 0.85, 0.95 * la, emis=1.7, meters=True, depth="vorn", vor=0.3, dash=3.5 * br)
        o = Overlay(cam)
        ra = ramp(t, 1255.4, 1256.2) * (1 - ramp(t, 1261.0, 1261.5))
        if ra > 0:
            RG = [cam.px((ms[0] + 430.0 * math.cos(w_), ms[1] + 380.0 * math.sin(w_), float(F.h(ms[0] + 430.0 * math.cos(w_), ms[1] + 380.0 * math.sin(w_))) + 3.0)) for w_ in np.linspace(0, 2 * math.pi, 73)]
            if all(q is not None for q in RG): KG.strich(o, [(q[0], q[1]) for q in RG], 1.0, AMBER, 2.5, 0.7 * ra)
        le = ramp(t, 1255.6, 1256.3) * (1 - ramp(t, 1261.2, 1261.7))
        if le > 0:
            o.plate((60, 60, 430, 196), 0.82 * le)
            for k, (s_, col, dash) in enumerate((("GERMAN LINE", (150, 150, 160), False), ("BRITISH LINE", ROT, True), ("VILLAGE OF MESSINES", AMBER, False))):
                y_ = 92 + 38 * k
                if k == 2: o.line([(112 + 26 * math.cos(w_), y_ + 9 * math.sin(w_)) for w_ in np.linspace(0, 2 * math.pi, 33)], col, 2.5, le)
                elif dash: [o.line([(84 + 14 * j, y_), (93 + 14 * j, y_)], col, 4.0, le) for j in range(4)]
                else: o.line([(84, y_), (140, y_)], col, 5.0, le)
                o.text((158, y_ - 12), s_, "Inter-Bold.otf", 20, TEXT, le, "l", 1.2, shadow=False)
        W = [(ms[0] + (un[0] - ms[0]) * k + 40 * math.sin(k * math.pi) * math.sin(k * 7.0), ms[1] + (un[1] - ms[1]) * k + 60 * math.sin(k * math.pi)) for k in np.linspace(0, 1, 16)]
        Q = [(lambda q: None if q is None else (q[0], q[1]))(cam.px((x, y, float(F.h(x, y)) + 3.0))) for x, y in W]
        if all(q is not None for q in Q): KG.weg(o, KG.glatt(Q, 2), ease(ramp(t, 1258.8, 1260.8)), AMBER, 1.0)
        qm = cam.px((ms[0], ms[1], float(F.h(*ms)) + 12)); rand = 1.0 if qm is None else 1.0 - ramp(qm[0], 1660.0, 1840.0)     # Runde 16: Schild nie halb aus dem Bild
        KG.schild(o, (ms[0], ms[1], float(F.h(*ms)) + 12), "MESSINES", ramp(t, 1255.3, 1255.9) * (1 - ramp(t, 1261.0, 1261.5)) * rand, -60, -90, 30, TEXT, sub="WENZL · UP IN THE VILLAGE", subfill=AMBER)
        KG.schild(o, (un[0], un[1], F.z0 + 3), "THE FRONT LINE", ramp(t, 1258.8, 1259.4) * (1 - ramp(t, 1261.4, 1261.8)), -90, 110, 28, GRAU)
        KG.tafel(o, "25 DECEMBER 1914", "EVENING", ramp(t, 1255.3, 1255.8) * (1 - ramp(t, 1261.6, 1262.0)))
        return self.ende(o, vig=0.3)

    # ------------------------------------------------------------------------------------------- G · Nacht: die Abloesung
    def _kolonne(self, t):
        B = self.kol; n = 12; s_w = B[0][-1] - 30.0 + 0.95 * (t - 1273.6); dyn = []; pw = None
        for k in range(n):
            s = s_w + (3 - k) * 1.95 + 0.12 * math.sin(k * 5.3)
            if s < 0 or s > B[0][-1]: continue
            u, v, z, w = self.auf(B, s); ph = s / SCHRITT + 0.37 * k
            if k == 3: m = self.g_wenzl(ph, rucksack=True, nod=0.22, lean=0.08); pw = (self.x0 + u, self.y0 + v, z)
            else: kk = int(ph * NP) % NP; a_ = k % 3; m = self.fig(("nd", a_, kk), lambda: self.deutscher(20 + a_, kk / NP, rucksack=True, nod=0.26, lean=0.10))
            dyn.append((m, I.place(self.x0 + u, self.y0 + v, z, w)))
        if pw is None: u, v, z, w = self.auf(B, min(max(s_w, 0.0), B[0][-1])); pw = (self.x0 + u, self.y0 + v, z)
        return dyn, pw
    def k_nacht(self, t):
        _, pw = self._kolonne(min(t, 1276.6))
        return KG.fahrt([(1261.0, (pw[0] - 5.0, pw[1] + 1.2, pw[2] + 1.0, 17.0, 296.0, 12.0, 36.0)), (1268.0, (pw[0] - 4.5, pw[1] + 1.2, pw[2] + 1.0, 14.5, 304.0, 11.0, 36.0)), (1276.6, (pw[0] - 3.0, pw[1] + 1.2, pw[2] + 1.1, 11.5, 326.0, 11.0, 36.0))], t)
    def s_nacht(self, t, cam=None):
        dyn, pw = self._kolonne(t)
        ps = self.auf(self.kol, self.kol[0][-1] - 29.0); A = (ps[0] + 0.3, ps[1] + 1.9); Bq = (ps[0] - 1.0, ps[1] + 2.3)              # zwei vom abgeloesten Regiment stehen am Weg
        dyn.append((self.fig("ab1", lambda: self.deutscher(31, rucksack=True, reach=(None, (0.36, -0.20, 1.18)), turn=-0.2)), I.place(*self.P(*A), -1.75))); dyn.append((self.fig("ab2", lambda: self.deutscher(33, rucksack=True, turn=0.3)), I.place(*self.P(*Bq), -1.2)))
        cam = cam or self.k_nacht(t)
        self.welt(cam, NACHT, t - 1200.0, dyn=dyn, stat=(self.m_lauf,), leben=False); o = Overlay(cam)
        for k, (m, M) in enumerate(dyn[:6]):
            q = ((t + k * 0.7) / 2.9) % 1.0
            if q < 0.5: q2 = q / 0.5; c, s_ = M[0, 0], M[1, 0]; self.R.draw(self.G.m_hauch, I.place(M[0, 3] + 0.25 * c + 0.2 * c * q2, M[1, 3] + 0.25 * s_ + 0.2 * s_ * q2, M[2, 3] + 1.52 + 0.1 * q2, 0.0, 0.04 + 0.10 * q2), alpha=0.20 * min(1.0, q2 * 5) * (1 - q2) ** 1.3, lit=0.0, emis=0.7, depth_write=False)
        KG.tafel(o, "26 DECEMBER 1914", "3 AM · THE RELIEF", ramp(t, 1262.1, 1262.6) * (1 - ramp(t, 1275.6, 1276.0)))
        KG.schild(o, (pw[0], pw[1], pw[2] + 1.2), "WENZL", pulse(t, 1266.6, 1271.4, 0.4, 0.4), 110, -130, 26, AMBER)
        pa = self.P(*A, 1.86); blase.zeichne(o, cam, pa, "zwei", pulse(t, 1272.4, 1275.6, 0.25, 0.3), "r", 1.1); blase.zeichne(o, cam, (pw[0], pw[1], pw[2] + 1.80), "frage", pulse(t, 1273.6, 1275.6, 0.25, 0.3), "l", 0.9)
        return self.ende(o, bloom=0.55, vig=0.40, thr=0.9)

    # ------------------------------------------------------------------------------------------- H–L · Wenzl an der Brustwehr, vor Tag bis zum Morgen (EINE Einstellung, Runde 12)
    def offiziere(self, t, dyn):
        """Kompaniefuehrer kommt 1283–1286 IM Graben (Sohle, Rueckwandseite) von Sueden, bleibt hinter Wenzl stehen, hebt die Hand; ab 1297,5 ein zweiter."""
        vz = self.vW + 2.6; v = vz - 1.0 * max(0.0, 1286.3 - t); u = self.uc(v) + 0.38; uz = self.uc(vz) + 0.38; self.pO = self.P(uz, vz)
        if t < 1286.3: dyn.append((self.g_offizier((v + 60.0) / SCHRITT), I.place(*self.P(u, v), math.pi / 2)))
        else: dyn.append((self.g_offizier(None, ease(ramp(t, 1286.4, 1287.3)) * (1 - 0.5 * ease(ramp(t, 1297.0, 1298.4))) ), I.place(*self.P(uz, vz), math.pi + 0.25 * ease(ramp(t, 1286.3, 1287.0)) - 0.25)))
        self.pO2 = self.P(self.uc(self.vW - 2.4) + 0.38, self.vW - 2.4)
        if t > 1297.5: dyn.append((self.g_offizier(None, 0.0), I.place(*self.pO2, math.pi + 0.3)))
    def licht_morgen(self, t): return _mix(_mix(NACHT, DAEMMER, ease(ramp(t, 1286.0, 1294.0))), MORGEN, ease(ramp(t, 1293.0, 1318.0)) * 0.85 + 0.15 * ramp(t, 1318.0, 1322.0))   # Runde 12 (Nutzer 8:34: Wolken zu ploetzlich): Daemmerung ueber 8 statt 5 s
    def kamerad(self, t, dyn):
        """Runde 12 (Nutzer 8:54–9:05): ein Kamerad neben Wenzl erzaehlt, was weiter unten an der Linie geschehen sein soll – die Szene erscheint in seiner Sprechblase."""
        v = getattr(self, "_vK", None)
        if v is None: v = self._vK = self.frei2(self.vW - 2.4, self.vW - 0.75, rg=1.5)
        u = self.uc(v) - 0.56; dr = ease(ramp(t, 1311.6, 1312.6)); g = 0.5 + 0.5 * math.sin(t * 2.3); k = int(round(g * 6))
        sp = 1.0 if 1312.8 < t < 1320.0 else 0.0
        key = ("kam", int(round(dr * 6)), k if sp else -1); KH = self.__dict__.setdefault("_kh", {})
        def bau():
            f = self.deutscher(12, reach=(None, (0.30 + 0.06 * k / 6, -0.22, 1.18 + 0.10 * k / 6)) if sp else None, turn=0.5 * dr, nod=0.05); KH[key] = (np.asarray(f.Hd, float), float(f.hr)); return f
        m = self.fig(key, bau); Mk = I.place(*self.P(u, v), math.pi + 0.7 * dr)
        dyn.append((m, Mk)); self.pK = self.P(u, v, 1.95)
        if key in KH:                                                                     # Runde 17: Mund des Kameraden (Kopf ohne Gesicht: Kopfmitte, 0,35 r tiefer, zur Blickrichtung hin) – Spitze der Sprechblase
            Hd, hr = KH[key]; self.pMund = tuple((np.asarray(Mk, float) @ Hd @ np.array((0.80 * hr, 0.0, -0.35 * hr, 1.0)))[:3])
        else: self.pMund = self.P(u, v, 1.55)
    def k_morgen(self, t):
        gx, gy, gz = self.G.wenzl; z0 = self.zW + 0.95
        return KG.fahrt([(1275.0, (gx + 1.0, gy + 0.2, gz - 0.6, 11.0, -24.0, 18.0, 34.0)), (1282.5, (gx + 1.0, gy + 0.5, gz - 0.5, 9.8, -42.0, 17.0, 34.0)),
                         (1288.6, (gx - 3.5, gy + 0.0, z0 + 0.7, 12.5, -76.0, 11.0, 34.0)), (1293.4, (gx - 9.0, gy - 0.2, z0 + 0.9, 18.5, -91.0, 7.5, 34.0)), (1297.6, (gx - 10.5, gy - 0.2, z0 + 0.8, 19.5, -90.0, 7.0, 34.0)),
                         (1302.6, (gx + 0.8, gy + 0.1, gz - 0.5, 10.5, -52.0, 15.0, 34.0)), (1311.0, (gx + 0.9, gy - 0.3, gz - 0.5, 9.2, -42.0, 14.0, 34.0)), (1320.4, (gx + 0.6, gy - 0.6, gz - 0.4, 8.4, -36.0, 13.0, 34.0))], t)
    def s_morgen(self, t, cam=None):
        gx, gy, gz = self.G.wenzl; dyn = []; self.offiziere(t, dyn); self.heraus(t, dyn); self.kamerad(t, dyn); L = self.licht_morgen(t); cam = cam or self.k_morgen(t)
        lup = None; e_l = ease(ramp(t, 1294.9, 1295.7)) * (1 - ease(ramp(t, 1297.9, 1298.5)))
        if e_l > 0.004 and len(self.pE) > 3: q = self.pE[2]; lup = ("e", self.lupenbild(KG.lupencam((q[0], q[1] + 1.2, q[2]), 268.0, 6.0, 9.5, 1.2, 24.0), L, t - 1250.0, dyn))
        e_g = ease(ramp(t, 1312.9, 1313.8)) * (1 - ease(ramp(t, 1319.6, 1320.3)))
        if e_g > 0.004: lup = ("g", self.schuesse_bild(t))
        self.welt(cam, L, t - 1250.0, dyn=dyn); o = Overlay(cam)
        a = pulse(t, 1276.3, 1282.6, 0.4, 0.4)
        if a > 0.004:                                                                          # Briefblatt: Zeilen als Schriftzuege, ein halber Satz hervorgehoben
            x, y = 1240, 300; o.plate((x + 5, y + 6, x + 485, y + 266), a * 0.35, fill=(0, 0, 0), border=(0, 0, 0), radius=4); o.plate((x, y, x + 480, y + 260), a * 0.95, fill=(226, 218, 198), border=(150, 138, 112), radius=4)
            o.text((x + 28, y + 18), "WENZL'S LETTER · 28 DECEMBER", size=18, fill=(96, 84, 66), alpha=a, spacing=2.0, shadow=False)
            for k in range(5):
                yy = y + 74 + 36 * k; n = 26 if k < 4 else 15; pts = [(x + 30 + 16 * j, yy + 5 * math.sin(j * 1.9 + k * 2.3) * (0.4 + 0.6 * abs(math.sin(j * 0.7 + k)))) for j in range(n)]
                if k == 2: h = ramp(t, 1277.2, 1278.4); o.line(pts[:14], (86, 78, 66), 2.2, a * 0.8); o.line(pts[13:], (86, 78, 66), 2.2, a * 0.8 * (1 - h)); o.line(pts[13:], (190, 112, 20), 3.6, a * h)
                else: o.line(pts, (86, 78, 66), 2.2, a * 0.8)
            o.text((x + 28, y + 226), "HALF A SENTENCE", size=17, fill=(190, 112, 20), alpha=a * ramp(t, 1277.2, 1278.4), spacing=2.0, shadow=False)
        KG.schild(o, (gx, gy, gz - 0.38), "WENZL", pulse(t, 1276.2, 1279.0, 0.4, 0.4), -150, -90, 26, AMBER)
        po = self.pO; KG.schild(o, (po[0], po[1], po[2] + 1.3), "COMPANY COMMANDER", pulse(t, 1283.6, 1286.2, 0.4, 0.3), -330, -60, 24, GRAU)
        blase.zeichne(o, cam, (po[0], po[1], po[2] + 1.97), "nein", pulse(t, 1286.6, 1288.9, 0.25, 0.3), "l", 1.1)
        KG.tafel(o, "26 DECEMBER 1914", "BEFORE DAWN", ramp(t, 1276.0, 1276.5) * (1 - ramp(t, 1290.2, 1290.6)))
        KG.tafel(o, "JOSEF WENZL", "HIS OWN WORDS", pulse(t, 1290.7, 1298.4, 0.5, 0.4), farbe=AMBER)
        if lup is not None and lup[0] == "e":
            an = cam.px((self.pE[2][0], self.pE[2][1] + 1.2, self.pE[2][2] + 1.2))
            if an is not None: KG.lupe(o, lup[1], (480.0, 330.0), 180.0, anker=(an[0], an[1]), col=KHAKI, titel="THE ENGLISH", unter="WAVING", seite="u", ein=e_l)
        for p, s in ((self.pO, "l"), (self.pO2, "r")): blase.zeichne(o, cam, (p[0], p[1], p[2] + 1.97), "nein", pulse(t, 1300.8, 1303.3, 0.25, 0.3), s, 1.0)
        KG.schild(o, (self.pO[0], self.pO[1], self.pO[2] + 1.3), "OFFICERS", pulse(t, 1300.8, 1303.3, 0.3, 0.3), 120, -150, 24, GRAU)
        if 1303.3 <= t < 1308.6: KG.tafel(o, "GHELUVELT", "OCTOBER 1914 · THE MISSING", pulse(t, 1303.6, 1308.4, 0.35, 0.35), farbe=ROT)
        elif 1308.6 <= t < 1312.8: KG.tafel(o, "THE ONE RULE", "NEVER LIFT YOUR HEAD IN DAYLIGHT", pulse(t, 1308.9, 1312.5, 0.35, 0.35))
        if lup is not None and lup[0] == "g":                                                  # Runde 17 (Nutzer 9:41: „sieht aus wie eine Lupe“): echte Sprechblase, Schwanz zum Mund des Kameraden
            mu = cam.px(self.pMund)
            blase.bildblase(o, lup[1], BB_MITTE, BB_GROESSE, mund=(mu[0], mu[1]) if mu is not None else None, ein=e_g, col=ROT, titel="FURTHER DOWN THE LINE", unter="SHOTS AS UNARMED MEN CLIMB OUT\nWHAT THE MEN SAY", seite="r", ausschnitt=(0.5, 0.42))
        KG.tafel(o, "26 DECEMBER 1914", "WHAT HAPPENED FURTHER DOWN", pulse(t, 1313.2, 1320.2, 0.4, 0.4))
        return self.ende(o, bloom=0.5, vig=0.36, thr=0.92 + 0.08 * ramp(t, 1288.0, 1298.0))

    # ------------------------------------------------------------------------------------------- L · weiter unten: Schuesse (nur noch in der Sprechblase des Kameraden)
    def k_schuesse(self, t):
        vs = -128.0; ucs = self.uc(vs)
        return KG.fahrt([(1312.0, (self.x0 + ucs - 22.0, self.y0 + vs - 1.0, self.F.z0, 62.0, 284.0, 16.0, 34.0)), (1321.0, (self.x0 + ucs - 24.0, self.y0 + vs - 1.0, self.F.z0, 58.0, 280.0, 15.0, 34.0))], t)   # Runde 12: von hinter dem deutschen Graben nach Westen – die Maenner vorn, drueben der Rauch
    def schuesse_bild(self, t):
        """Lupenbild 'weiter unten an der Linie': Unbewaffnete steigen heraus, drueben Muendungsrauch, Schnee spritzt, sie laufen zurueck (niemand faellt)."""
        vs = -128.0; dyn = []; L = self.licht_morgen(t); lc = self.k_schuesse(t)
        for k in range(4):
            v = vs - 9.0 + 5.2 * k; u0 = self.uc(v) - 3.0; t1 = 1316.4 + 0.25 * k; hin = min(t, t1) - (1313.6 + 0.4 * k); d = max(0.0, 1.2 * hin); zur = max(0.0, t - t1 - 0.5); d2 = max(0.0, d - 2.2 * zur)
            if t < 1313.6 + 0.4 * k: continue
            if t < t1 + 0.5: self.geher(dyn, True, 3 + k, u0 - d, v, math.pi, d)
            elif d2 > 0.0: self.geher(dyn, True, 3 + k, u0 - d2, v, 0.0, 2.2 * zur, "jog")
        self.welt(lc, L, t - 1250.0, dyn=dyn)
        for k, (t0, dv) in enumerate(((1316.0, -4.0), (1316.5, 6.0), (1317.0, -11.0), (1317.7, 2.0), (1318.6, -7.0))):
            v = vs + dv; p = self.P(self.ub(v) + 1.6, v, 0.55); self.rauch(p, (t - t0) / 2.4, 2.6, 0.55)
            if 0.0 <= t - t0 < 0.09: self.R.schein((p[0] + 0.5, p[1], p[2]), 2.2, (1.0, 0.85, 0.55), 0.8)
            self.rauch(self.P(self.uc(v) - 9.0 - 2.0 * k, v + 1.5, 0.15), (t - t0 - 0.15) / 1.1, 1.3, 0.6)
        li = Image.fromarray(self.R.end(None, bloom=0.3, thr=1.0, vig=0.0, fade=1.0)); w, h = li.size; return li.crop(((w - h) // 2, 0, (w + h) // 2, h))

    # ------------------------------------------------------------------------------------------- M/N · Winken, sie steigen heraus, der Christbaum (EINE Einstellung)
    def heraus(self, t, dyn, t0=1326.3):
        """Beide Seiten winken zuerst aus dem Graben, ab t0 steigen nach und nach Maenner heraus und gehen in die Mitte.
        Runde 12: Briten erscheinen ab 1294 (Wenzl: 'erschienen schon die Englaender und winkten'); Deutsche erst ab 1320,8 ueber der Deckung;
        Herausklettern mit klettern.pose (Nutzer 9:14: besser) – je Bild ein gemeinsames Netz."""
        import klettern as KL_
        KL = 1.9; self._vfrei = getattr(self, "_vfrei", {}); self._HK = getattr(self, "_HK", {}); gk = Geo(); n_k = 0; self.pE = []
        for k, v in enumerate((-13.0, -7.5, 1.8, 7.2, 10.0, 21.0, 25.5, 36.0, -18.0, 30.0, -4.0)):
            if abs(v - self.vB) < 3.5 or abs(v - self.vW) < 3.0: continue                       # nicht am Christbaum und nicht neben Wenzl (dort stehen der Kamerad und die Offiziere)
            tg = t0 + 0.9 * k + 1.5; vi = self._vfrei.setdefault(k, self.frei2(v - 1.2, v + 1.2)); ui = self.uc(vi) - 0.56; zi = self.G.z(ui, vi)   # im Graben neben den festen Posten
            H = self._HK.get(("d", k))
            if H is None: H = self._HK[("d", k)] = KL_.krone(self.G, ui, vi)
            hoch = ease(ramp(t, 1320.8 + 0.25 * k, 1322.0 + 0.25 * k)); dz = -0.40 * (1 - hoch)          # bei Tag (die eine Regel) unten im Graben, erst zum Winken auf dem Auftritt
            if t < tg: dyn.append((self.g_wink(True, k, t) if t > 1322.6 + 0.3 * k else self.g_steh(True, k), I.place(self.x0 + ui, self.y0 + vi, zi + dz, math.pi + 0.1 * math.sin(k))))
            elif t < tg + KL:
                c = (t - tg) / KL; P, le, re = KL_.pose(c, H, 1.0); dyn.append((self._tmp("kl_d%d" % k, self.deutscher(k % 3, pose=P, lean=le, reach=re, nod=KL_.kopfnicken(c))), I.place(self.x0 + ui, self.y0 + vi, zi, math.pi)))   # Runde 14: im eigenen Raum (Stoffmuster wandert sonst)
            else:
                d = 1.15 * max(0.0, t - tg - KL); lim = self.ab * 0.5 - 12 - 2.0 * (k % 4); dd = min(d, lim); vr = gasse(v, dd)[0]; vv = vi + (vr - vi) * ease(min(1.0, dd / 3.0)); uu = ui - 1.15 - dd
                zg = self.G.z(uu, vv); zz = zg + max(0.0, zi + H - zg) * (1.0 - ease(min(1.0, dd / 1.3)))
                if d < lim: ph = d / SCHRITT; m = self.g_d(k % 3, ph); dyn.append((m, I.place(self.x0 + uu, self.y0 + vv, zz, math.atan2(gasse(v, dd)[1] + (vr - vi) / 3.0 * (dd < 3.0), -1.0))))
                else: dyn.append((self.g_steh(True, k), I.place(self.x0 + uu, self.y0 + vv, zz, math.pi)))
        for k, v in enumerate((-9.0, -5.5, 1.0, 4.0, 9.5, 14.0, 21.0, -17.0)):
            u0 = self.ub(v) + 0.5; tg = t0 + 0.4 + 0.8 * k; d = 1.15 * max(0.0, t - tg - KL); lim = self.ab * 0.5 - 14 - 2.0 * (k % 3); zi = self.G.z(u0, v) + 0.80   # auf dem Auftritt im britischen Graben
            H = self._HK.get(("b", k))
            if H is None: H = self._HK[("b", k)] = KL_.krone(self.G, u0, v, 1.0) + self.G.z(u0, v) - zi
            ea = ease(ramp(t, 1294.0 + 0.35 * k, 1295.6 + 0.35 * k))                                # 'erschienen schon die Englaender': sie richten sich im Graben auf
            if ea <= 0.0: continue
            if t < tg:
                z = zi - 0.9 * (1 - ea); self.pE.append((self.x0 + u0, self.y0 + v, z))
                dyn.append((self.g_wink(False, k % 3, t) if ea > 0.95 and k % 4 != 3 else self.g_steh(False, k % 3), I.place(self.x0 + u0, self.y0 + v, z, 0.15 * math.sin(k * 3.0))))
            elif t < tg + KL:
                c = (t - tg) / KL; P, le, re = KL_.pose(c, H, 1.0); dyn.append((self._tmp("kl_b%d" % k, self.brite(k % 3, pose=P, lean=le, reach=re, nod=KL_.kopfnicken(c))), I.place(self.x0 + u0, self.y0 + v, zi, 0.0)))
            else:
                dd = min(d, lim); vr = gasse(v, dd)[0]; uu = u0 + 1.15 + dd; zg = self.G.z(uu, vr); zz = zg + max(0.0, zi + H - zg) * (1.0 - ease(min(1.0, dd / 1.3)))
                if d < lim: self.geher_z(dyn, False, k % 2, uu, vr, math.atan2(gasse(v, dd)[1], 1.0), d, zz)
                else: dyn.append((self.g_steh(False, k % 3), I.place(self.x0 + uu, self.y0 + vr, zz, 0.0)))
        if n_k: dyn.append((self._tmp("heraus", gk), np.eye(4)))
    def geher_z(self, dyn, deutsch, art, u, v, ang, weg, z):
        ph = weg / SCHRITT; m = self.g_d(art, ph) if deutsch else self.g_b(art, ph); dyn.append((m, I.place(self.x0 + u, self.y0 + v, z, ang)))
    T_BAUM = (1328.3, 1329.7)
    def baum_dyn(self, t, dyn):
        """Christbaum wird aus dem Graben auf die Brustwehr gehoben (ein Mann reicht ihn hinauf), Glocke, Offizier mit erhobener Hand."""
        u, v, z = self.pB; e = ease(ramp(t, *self.T_BAUM)); dxu, dzz = 1.9 * (1 - e), -1.25 * (1 - e)
        dyn.append((self.m_baum, I.tr(dxu, 0.0, dzz)))
        us = self.uc(v - 0.7) - 0.56; zs = self.G.z(us, v - 0.7); fuss = (self.x0 + u + dxu, self.y0 + v, z + dzz + 0.20)            # der Heber steht auf dem Auftritt, die Haende am Stamm
        hd = ramp(t, self.T_BAUM[0] - 0.6, self.T_BAUM[0]) * (1 - ramp(t, self.T_BAUM[1] + 0.2, self.T_BAUM[1] + 0.9))
        if hd > 0.01:
            q = np.array(I.lokal(fuss, self.x0 + us, self.y0 + v - 0.7, zs, math.pi + 0.5)); r0 = np.array((0.30, 0.0, 1.0)); qq = r0 + (q - r0) * hd
            f = self.deutscher(8, reach=(tuple(qq + (0, 0.08, 0)), tuple(qq + (0, -0.08, 0))), lean=0.15 * hd, nod=-0.1 * hd); g = Geo(); I.put(g, f, self.x0 + us, self.y0 + v - 0.7, zs, math.pi + 0.5); dyn.append((self._tmp("heber", g), np.eye(4)))
        else: dyn.append((self.fig("heber0", lambda: self.deutscher(8, turn=0.3)), I.place(self.x0 + us, self.y0 + v - 0.7, zs, math.pi + 0.5)))
        kl = 1 if t > 1331.8 else 0
        # Runde 15 (Nutzer 9:07–9:12: „da steigen schon zwei raus – zu frueh“): Glockenmann und Offizier stehen bis 1327 IM Graben (Auftritt), klettern
        # 1327,2–1329,4 heraus (klettern.pose wie die anderen) und gehen die paar Schritte an ihren bisherigen Platz vor der Brustwehr; ab ~1329,2 stehen sie oben.
        gl_steh = lambda ta_: self.fig(("gl", int(t * 2.2 * 8) % 8 if kl else 0), lambda: self._glocke(int(t * 2.2 * 8) % 8 if kl else 0))
        self.raus("gl", t, self.T_RAUS[1], self.vGl, 2.5, math.pi + 0.9, gl_steh, lambda **kw: self.deutscher(9, **kw), lambda ph: self.g_d(9, ph), lambda: self.fig("gl_innen", lambda: self.deutscher(9, turn=0.2)), dyn)
        pof = self.P(self.uc(self.vOf) - 2.9, self.vOf); self.pof = pof
        self.raus("of", t, self.T_RAUS[0], self.vOf, 2.9, math.pi / 2 + 0.5, lambda ta_: self.g_offizier(None, ease(ramp(t, ta_ + 0.4, ta_ + 1.2)) * (1.0 - ease(ramp(t, 1334.9, 1336.2)))),
                  lambda **kw: __import__("befehl").offizier(**kw), lambda ph: self.g_offizier(ph), lambda: self.g_offizier(None, 0.0), dyn)
        return e
    T_RAUS = (1327.2, 1327.5)                                                                                          # Kletterbeginn Offizier, Glockenmann (Runde 15)
    def raus(self, key, t, tc, v, du, ang, f_oben, f_kl, f_geh, f_innen, dyn):
        """Ein Mann steht im Graben (Auftritt neben v, frei von den festen Posten), klettert ab tc heraus (1,9 s), geht dann zum Platz (uc(v) - du, v) und dreht
        sich in 0,6 s auf den Winkel ang; dort f_oben(Ankunftszeit) wie bisher. Gehgeschwindigkeit 1,2 m/s, Gangphase aus der Wegstrecke (kein Rutschen)."""
        import klettern as KL_
        KL = 1.9; self._vfrei = getattr(self, "_vfrei", {}); self._HK = getattr(self, "_HK", {})
        vi = self._vfrei.setdefault(("raus", key), self.frei2(v - 0.9, v + 0.9)); ui = self.uc(vi) - 0.56; zi = self.G.z(ui, vi)
        H = self._HK.get(("raus", key))
        if H is None: H = self._HK[("raus", key)] = KL_.krone(self.G, ui, vi)
        if t < tc: dyn.append((f_innen(), I.place(self.x0 + ui, self.y0 + vi, zi, math.pi))); return
        if t < tc + KL:
            c = (t - tc) / KL; P, le, re = KL_.pose(c, H, 1.0); dyn.append((self._tmp("raus_" + key, f_kl(pose=P, lean=le, reach=re, nod=KL_.kopfnicken(c))), I.place(self.x0 + ui, self.y0 + vi, zi, math.pi))); return
        ua, ue = ui - 1.15, self.uc(v) - du; L = math.hypot(ua - ue, vi - v); VG = 1.2; d = min(L, VG * (t - tc - KL)); f = d / max(L, 1e-6); uu = ua + (ue - ua) * f; vv = vi + (v - vi) * f
        zg = self.G.z(uu, vv); zz = zg + max(0.0, zi + H - zg) * (1.0 - ease(min(1.0, d / max(0.3, min(1.3, L)))))
        if d < L: dyn.append((f_geh(d / SCHRITT), I.place(self.x0 + uu, self.y0 + vv, zz, math.atan2(v - vi, ue - ua) if L > 1e-3 else math.pi))); return
        a0 = math.atan2(v - vi, ue - ua); tk = tc + KL + L / VG; w = ease(ramp(t, tk, tk + 0.6)); da = (ang - a0 + math.pi) % (2 * math.pi) - math.pi
        dyn.append((f_oben(tk), I.place(self.x0 + ue, self.y0 + v, zg, a0 + da * w)))
    def k_heraus(self, t):
        u, v, z = self.pB
        return KG.fahrt([(1320.4, (self.x0 - 34.0, self.y0 + 7.0, self.F.z0, 58.0, 276.0, 10.5, 38.0)), (1325.8, (self.x0 - 40.0, self.y0 + 9.0, self.F.z0, 60.0, 271.0, 10.0, 38.0)),
                         (1330.4, (self.x0 + u - 0.4, self.y0 + v - 0.2, z + 0.95, 9.4, 249.0, 7.0, 34.0)), (1335.6, (self.x0 + u - 0.8, self.y0 + v - 0.4, z + 1.0, 8.4, 282.0, 8.0, 34.0))], t)
    def s_heraus(self, t, cam=None):
        dyn = []; self.offiziere(t, dyn); self.heraus(t, dyn); e = self.baum_dyn(t, dyn); L = self.licht_morgen(t); R = self.R; cam = cam or self.k_heraus(t)
        lup = None; e_l = ease(ramp(t, 1320.8, 1321.6)) * (1 - ease(ramp(t, 1323.0, 1323.6))); pl = self.P(self.ub(1.0) + 2.5, 2.4)
        if e_l > 0.004: lup = self.lupenbild(KG.lupencam(pl, 268.0, 6.0, 9.5, 1.2, 24.0), L, t - 1250.0, dyn)
        self.welt(cam, L, t - 1250.0, dyn=dyn)
        if e > 0.999:
            for k, p in enumerate(self.kerzen):
                an = ease(ramp(t, 1330.0 + 0.16 * k, 1330.4 + 0.16 * k))
                if an > 0: f = 1.0 + 0.06 * math.sin(t * 2.6 + k * 2.4); R.draw(self.m_flamme, I.place(p[0], p[1], p[2] + 0.018, 0.0, 1.0) @ I.sc(0.011, 0.011, 0.024 * f), emis=1.0, lit=0.0, alpha=an); R.draw(self.m_flamme, I.place(p[0], p[1], p[2] + 0.02, 0.0, 1.0) @ I.sc(0.034, 0.034, 0.044), emis=1.0, lit=0.0, alpha=0.09 * an * f, depth_write=False)
        o = Overlay(cam)
        if lup is not None:
            an = cam.px((pl[0], pl[1], pl[2] + 1.2))
            if an is not None: KG.lupe(o, lup, (400.0, 330.0), 170.0, anker=(an[0], an[1]), col=KHAKI, titel="ACROSS THE WAY", seite="u", ein=e_l)   # Runde 17 (Nutzer 9:35): links wie bei 9:10 – vorher (1440, 300) unter der Abschnittskarte oben rechts
        KG.tafel(o, "26 DECEMBER 1914", "MORNING", ramp(t, 1320.9, 1321.4) * (1 - ramp(t, 1336.0, 1336.6)))
        KG.schild(o, self.P(self.uc(7.2) - 3.1, 7.2, 1.9), "“OUR MEN WAVED BACK”", pulse(t, 1323.7, 1326.1, 0.3, 0.4), -160, -150, 24, AMBER)
        u, v, z = self.pB; pg = self.P(self.uc(self.vGl) - 2.5, self.vGl, 1.9); pof = self.pof
        blase.zeichne(o, cam, pg, "glocke", pulse(t, 1332.4, 1334.6, 0.25, 0.3), "r", 1.0); blase.zeichne(o, cam, (pof[0], pof[1], pof[2] + 1.97), "nein", pulse(t, 1330.2, 1335.2, 0.3, 0.5), "l", 1.0)
        KG.schild(o, (self.x0 + u, self.y0 + v, z + 1.5), "CHRISTMAS TREE", pulse(t, 1330.0, 1332.2, 0.3, 0.4), 120, -110, 26, AMBER, sub="ON THE PARAPET")
        return self.ende(o, bloom=0.42 + 0.18 * ramp(t, 1328.0, 1330.0))

    # ------------------------------------------------------------------------------------------- O · im Niemandsland
    def k_mitte(self, t):
        RH = self.rwelt(); PW = RH.PW; f = self.f_end
        E = (PW[0] - 0.9, PW[1] + 1.6, PW[2] + 1.0, 10.5, 340.0, 8.0, 34.0)                                          # = r_hand.k1[0]
        zur = lambda s_, dz, d, el, fov, az=340.0: (E[0] - f[0] * s_, E[1] - f[1] * s_, E[2] + dz, d, az, el, fov)                   # die Fahrt laeuft auf der Sichtlinie der Schlusskamera nach vorn
        return KG.fahrt([(1335.8, zur(3.5, 1.2, 22.0, 32.0, 36.0, 306.0)), (1340.8, zur(2.8, 0.4, 15.0, 24.0, 35.0, 332.0)), (1343.6, zur(2.2, 0.1, 11.2, 13.0, 34.0, 339.0)), (1345.4, E), (1347.0, E)], t)   # Runde 12: Azimut 318 -> 340 (Anschluss an den Christbaum ohne Reissschwenk)
    def s_mitte(self, t, cam=None):
        RH = self.rwelt(); R = self.R; PW = RH.PW; cam = cam or self.k_mitte(t)
        RH.ao(cam); RH.feld(cam, t); self._skey = None; self._sdir = None                                                      # r_hand setzt eigene Sonnenschatten
        R.draw(self.m_treff)
        for k, p in enumerate((self.pH, self.pP)):                                                                       # Atem der beiden Gruppen
            q = ((t + k * 0.9) / 3.3) % 1.0
            if q < 0.5: q2 = q / 0.5; R.draw(RH.m_hauch, I.place(p[0], p[1], p[2] + 1.55 + 0.12 * q2, 0.0, 0.04 + 0.10 * q2), alpha=0.22 * min(1.0, q2 * 5) * (1 - q2) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
        o = Overlay(cam)
        KG.tafel(o, "NO MAN'S LAND", "ABOUT HALF OF WENZL'S PLATOON", pulse(t, 1336.9, 1344.9, 0.5, 0.5))
        blase.zeichne(o, cam, (self.pH[0], self.pH[1], self.pH[2] + 1.9), "note", pulse(t, 1340.6, 1343.1, 0.25, 0.3), "l", 1.0)
        KG.schild(o, (self.pP[0], self.pP[1], self.pP[2] + 1.95), "GERMAN HELMETS", pulse(t, 1343.3, 1345.0, 0.3, 0.3), -170, -120, 24, GRAU)
        KG.schild(o, (PW[0], PW[1], PW[2] + 1.2), "WENZL", pulse(t, 1343.9, 1346.0, 0.4, 0.3), 120, -150, 26, AMBER)          # wie r_hand.s_feld
        im = RH.ende(o); self._ao_zurueck(); return im
    def _ao_zurueck(self):
        for k in ("ao_rad", "ao_weich", "ao_k"):
            if k in self._ao0: setattr(self.R, k, self._ao0[k])
            elif hasattr(self.R, k): delattr(self.R, k)

    # ------------------------------------------------------------------------------------------- Karte Gheluvelt (Runde 12, Nutzer 8:50: herangezoomt, Zusammenhaenge erklaeren)
    def karte_gheluvelt(self, im, a, t):
        """Kleine Karte oben rechts, eng um Messines und Gheluvelt: wo Wenzl jetzt steht (Bernstein) und wo das Regiment im Oktober kaempfte (rot), dazwischen der Weg
        des Regiments, dazu Ypern und die Frontlinie als Bezug. Grund = lageplan._ngrund (nur gelesen), vergroessert."""
        if a <= 0.004: return im
        import lageplan as LP
        H, W = im.shape[:2]; k = W / 1920.0; Z = 2.6; g0 = LP._ngrund(k * Z); pm = np.array(LP._nxy(*LP.N_ORTE["messines"][1], k * Z)); pg = np.array(LP._nxy(*LP.N_ORTE["gheluvelt"][1], k * Z))
        c = (pm + pg) / 2; bw, bh = 380 * k, 300 * k; box = (int(c[0] - bw / 2), int(c[1] - bh / 2), int(c[0] + bw / 2), int(c[1] + bh / 2)); g = g0.crop(box).convert("RGBA"); dr = ImageDraw.Draw(g)
        off = np.array(box[:2], float); m_, h_ = pm - off, pg - off; A = (232, 176, 72, 255); RT = (226, 74, 60, 255)
        n = 16
        for j in range(0, n, 2): a0, a1 = j / n, (j + 1) / n; dr.line([tuple(h_ + (m_ - h_) * a0), tuple(h_ + (m_ - h_) * a1)], fill=(232, 176, 72, 170), width=max(1, int(2.2 * k)))
        r = (6.0 + 1.2 * math.sin(t * 2.4)) * k; dr.ellipse((m_[0] - r * 1.9, m_[1] - r * 1.9, m_[0] + r * 1.9, m_[1] + r * 1.9), outline=(232, 176, 72, 150), width=max(1, int(1.4 * k))); dr.ellipse((m_[0] - r, m_[1] - r, m_[0] + r, m_[1] + r), fill=A, outline=(20, 22, 26, 255))
        r2 = 7.0 * k; dr.ellipse((h_[0] - r2, h_[1] - r2, h_[0] + r2, h_[1] + r2), outline=RT, width=max(2, int(2.6 * k)))
        f = drei.font("Inter-Bold.otf", 12 * k / drei.QS); f2 = drei.font("Inter-Medium.otf", 10.5 * k / drei.QS)
        dr.text((m_[0] + 14 * k, m_[1] + 2 * k), "WENZL · NOW", font=f, fill=A, anchor="lm"); dr.text((h_[0] + 14 * k, h_[1] - 2 * k), "OCTOBER 1914", font=f, fill=RT, anchor="lm")
        mid = (h_ + m_) / 2; dr.text((mid[0] - 12 * k, mid[1]), "THE REGIMENT", font=f2, fill=(222, 222, 212, 230), anchor="rm")
        dr.rectangle((0, g.size[1] - 34 * k, g.size[0], g.size[1]), fill=(20, 22, 26, 240)); f3 = drei.font("Inter-Bold.otf", 13 * k / drei.QS)
        dr.text((12 * k, g.size[1] - 17 * k), "GHELUVELT", font=f3, fill=RT, anchor="lm"); dr.text((12 * k + dr.textlength("GHELUVELT   ", font=f3), g.size[1] - 17 * k), "·   NORTH-EAST OF MESSINES, ON THE ROAD TO YPRES", font=f3, fill=(210, 210, 200, 255), anchor="lm")
        dr.rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
        if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
        mg = int(36 * k); b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (W - g.size[0] - mg, mg)); return np.asarray(b.convert("RGB"))

    # ------------------------------------------------------------------------------------------- Ablauf
    # Einstellungen, Kameras, Weltversatz (nur die St.-Yvon-Welt liegt im Modell anderswo) und Uebergaenge (Index, Fahrt von–bis, Ueberblendung von–bis)
    START = (1196.7, 1198.9, 1203.9, 1209.8, 1218.3, 1255.1, 1262.0, 1276.1, 1320.4, 1336.9)
    UEBER = ((0, 1197.9, 1199.8, 1198.6, 1199.3), (1, 1202.2, 1205.0, 1203.5, 1204.3), (2, 1208.4, 1211.4, 1209.3, 1210.3), (3, 1216.8, 1219.6, 1217.8, 1218.8),
             (4, 1253.4, 1257.0, 1254.6, 1255.6), (5, 1259.8, 1263.6, 1261.6, 1262.4), (6, 1274.4, 1277.6, 1274.8, 1277.0), (7, 1319.6, 1323.4, 1320.0, 1320.8), (8, 1334.8, 1339.6, 1335.8, 1336.8))
    def _szenen(self):
        return ((self.s_pwelt, self.k_pwelt), (self.s_modell, self.k_modell), (self.s_rufer, self.k_rufer), (self.s_feuer, self.k_feuer), (self.s_zigmenge, self.k_zig), (self.s_dorf, self.k_dorf),
                (self.s_nacht, self.k_nacht), (self.s_morgen, self.k_morgen), (self.s_heraus, self.k_heraus), (self.s_mitte, self.k_mitte))
    def versatz(self, k):
        if k == 0: self.pw(); return self.off_p
        return None
    def flug8(self, ta, S, a, b):
        """Runde 12 (Leiter: Flug 1336,5–1338 fiel fast in einen Trichter, dann leeres Bild): eigener Flug statt cmix. Der Blick von A (hinter dem
        Baum auf der Brustwehr) zeigt schon nach Westen, wo der Christbaum-Kreis im Niemandsland liegt (r_hand.PT, ~80 m). Darum wandert zuerst nur der
        Zielpunkt vom Baum zu den Menschen bei PT (Baum vorn, Menschen hinten im Bild), das Auge fliegt auf gerader Linie zu B und steigt dabei in
        einem Bogen (bis ~14 m ueber Grund); zuletzt gleitet der Zielpunkt in den von k_mitte. Keine Hermite-Ueberschwinger, kein Blick auf leeren Schnee."""
        A = S[8][1](a); B = S[9][1](b); PT = np.asarray(self.rwelt().PT, float) + (0.0, 0.0, 1.0)
        sw = lambda r: 0.5 - 0.5 * math.cos(math.pi * r)                                                                # sanfter als ease: Spitzentempo nur 1,57 x Mittel
        u = sw(ramp(ta, a, b)); u1 = sw(ramp(ta, a, a + 2.8)); u2 = sw(ramp(ta, a + 2.4, b))
        tg = np.asarray(A.target, float) * (1 - u1) + PT * u1; tg = tg * (1 - u2) + np.asarray(B.target, float) * u2
        e = np.asarray(A.eye, float) * (1 - u) + np.asarray(B.eye, float) * u + (0.0, 0.0, 11.0 * math.sin(math.pi * u))
        d = tg - e; L = float(np.linalg.norm(d)); d /= L
        return Cam(tg, L, math.degrees(math.atan2(d[0], d[1])) % 360.0, math.degrees(math.asin(-d[2])), A.fov * (1 - u) + B.fov * u)
    HUB = {}                                                                                                            # Uebergang -> (Grad Hoehe, Anteil Abstand) in der Mitte
    BLENDE = {6}                    # Leiter (Vast-Render, Hast bis 18,9): Nacht -> vor der Daemmerung kein Flug ueber leeren Schnee, sondern weiche Blende (2,2 s); jede Welt mit ihrer eigenen ruhigen Kamera
    def kamera(self, ta):
        """Die Kamera im gemeinsamen System (Modell/Graben) zur Zeit ta – fuer Pruefungen."""
        S = self._szenen()
        for k, a, b, f0, f1 in self.UEBER:
            if a <= ta < b:
                if k == 8: return self.flug8(ta, S, a, b)
                if k in self.BLENDE: return S[k + (1 if ta >= 0.5 * (f0 + f1) else 0)][1](ta)
                c = self.cmix(self.schieb(S[k][1](ta), self.versatz(k)), self.schieb(S[k + 1][1](ta), self.versatz(k + 1)), ease(ramp(ta, a, b)))
                hb = self.HUB.get(k)                                                                                    # Runde 12: ueber Hindernisse (Kopfweiden am zugefrorenen Graben) hinweg
                if hb: s_ = math.sin(math.pi * ease(ramp(ta, a, b))); c = Cam(c.target, c.dist * (1.0 + hb[1] * s_), c.az, c.el + hb[0] * s_, c.fov)
                return c
        i = max(0, sum(1 for m in self.START if ta >= m) - 1); return self.schieb(S[i][1](ta), self.versatz(i))
    def frame(self, t):
        import lageplan; ta = t + self.A0; im = self._frame(ta)
        a = pulse(ta, 1255.6, 1261.3, 0.4, 0.4)
        if a > 0: im = lageplan.nah(im, "messines", a, ta, "ro", unter="25 DECEMBER 1914")
        a = pulse(ta, 1303.6, 1308.4, 0.4, 0.4)
        if a > 0: import q_karte; im = q_karte.gheluvelt(im, a, ta)                                                     # Runde 15: neue Karte (q_karte.py) statt karte_gheluvelt
        b = pulse(ta, 1213.2, 1225.0, 0.5, 0.5)                                                                        # Runde 10: von wo nach wo – der Mann mit den Zigarren, die Abloesung durch den Laufgraben, das Winken
        if b > 0: im = lageplan.abschnitt(im, b, ta, "graben_br", weg=["graben_dt", "graben_br"], u=ramp(ta, 1214.0, 1224.0), unter="25 DECEMBER 1914")
        b = pulse(ta, 1261.4, 1273.0, 0.5, 0.5)
        if b > 0: im = lageplan.abschnitt(im, b, ta, "graben_dt2", weg=["dorf"] + lageplan.A_LAUF[1:], u=ramp(ta, 1262.0, 1271.0), unter="26 DEC · 3 A.M.")
        b = pulse(ta, 1313.4, 1320.0, 0.5, 0.5)                                                                        # Runde 12: wo 'weiter unten' liegt (die Szene selbst steht in der Sprechblase); Karte: Osten oben, Sueden rechts
        if b > 0: im = lageplan.abschnitt(im, b, ta, (0.92, 0.45), weg=["graben_dt2", (0.92, 0.45)], u=ramp(ta, 1313.6, 1316.0), unter="26 DEC · FURTHER DOWN THE LINE", farbe=(226, 74, 60))
        b = pulse(ta, 1321.4, 1333.0, 0.5, 0.5)
        if b > 0: im = lageplan.abschnitt(im, b, ta, "graben_dt2", unter="26 DECEMBER 1914")
        return im
    def _frame(self, ta):
        S = self._szenen()
        for k, a, b, f0, f1 in self.UEBER:
            if a <= ta < b:
                c = self.kamera(ta); wf = ease(ramp(ta, f0, f1)); A = B = None; bl = k in self.BLENDE
                if wf < 0.999: A = S[k][0](ta) if bl else S[k][0](ta, self.schieb(c, None if self.versatz(k) is None else -self.versatz(k)))
                if wf > 0.001: B = S[k + 1][0](ta) if bl else S[k + 1][0](ta, self.schieb(c, None if self.versatz(k + 1) is None else -self.versatz(k + 1)))
                if A is None: return B
                if B is None: return A
                return (A.astype(np.float32) * (1 - wf) + B.astype(np.float32) * wf + 0.5).astype(np.uint8)
        i = max(0, sum(1 for m in self.START if ta >= m) - 1); return S[i][0](ta)


if __name__ == "__main__":
    drei.run(Szene())
