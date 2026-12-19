# -*- coding: utf-8 -*-
"""p_weihnachtstag – 25. Dezember 1914, Niemandsland bei St. Yvon (Filmzeit 1101,5–1196,7 s, Dauer 95,2 s).

RUNDE 16 (Uebergang n->p, Punkt 7): Das Anfangsbild holt n jetzt bei 1143,46 (n ist um 38 s laenger, Runde 16b: E4 +4; Code-A0 hier unveraendert, Filmzeit +34 s).
 Die Nacht von n geht bei 1100,6–1101,5 (alte n-Zeit) in hellen, kuehlen Dunst ueber (n_begegnung.dunst), p beginnt im selben Dunst
 (dunst_k: 0,74 bei 1101,5–1102,35, klart bis 1103,6 auf) – so liest sich der Wechsel Nacht -> Frostmorgen als EIN Ort, der durch Dunst hindurch hell wird,
 statt zwei Orte uebereinander. Keine Kamerabewegung kommt hinzu. ANNAHME: Morgendunst ueber dem Niemandsland ist ein Bildmittel, kein Quellenbefund.

RUNDE 17 (Rueckmeldung 12, Film ~1144 = Code ~1102): Karte oben rechts ist jetzt eine eigene Sektorkarte (p_karte): Linien bei St. Yvon, Ring „WE ARE HERE“,
 Wenzls Stellung (R.I.R. 16 vor Messines) als Punkt, Abstand „≈ 3 KM“ (wie im Sprechertext von q: „less than 3 km north“).
 ANNAHME: Linienverlauf Dez. 1914 schematisch (deutsche Linie durchgehend rot, britische rot gestrichelt), Positionen gerundet; keine Massstabstreue im Detail.

ZEITLEISTE (Sprecher v2, an pausen.json gemessen; v2 = srt + 1,28 s in diesem Abschnitt)
 1101,85 "in the morning – the sky is cloudless and the ground is frozen white"   -> E0 weiter Frostmorgen, tiefe Sonne, leeres Feld
 1106,5  "first heads appear above the edge on both sides"                        -> E1 deutsche Brustwehr, Koepfe tauchen auf; Lupe: britische Linie
 1109,9  "then they climb out"                                                    -> E1 sie steigen heraus und gehen los
 1111,7  "the first thing they do is fetch the dead from December 19th"           -> E2 Traegerpaare mit zugedeckten Toten
 1115,7  "men from Somerset and Hampshire and Saxons too"                         -> E2 Schilder an den Traegern
 1119,6  "that day both sides bury their fallen in the same field"                -> E3 Graeberreihen, Schanzende beider Seiten
 1123,9  "Henry Williamson stands at a fresh German grave"                        -> E4 Williamson am Grab
 1127,6  "on the wooden cross it says: for fatherland and freedom" (bis 1131,1)   -> E4 Lupe auf die Kreuzinschrift
 1131,9  "many years later he tells how he said to a German ... god was on their side" (bis 1139,6) -> Sprechblase Brite (Kreuz + Schirmmuetze)
 1140,3  "the German answered that god was on the German side"                    -> Sprechblase Deutscher (Kreuz + Feldmuetze)
 1143,8  "... comrade, let's not quarrel on Christmas Day" (bis 1149,1)           -> Sprechblase Deutscher (Tannenbaum), Hand ausgestreckt
 1150,3  "Bairnsfather is right in the middle of it, in a sheepskin coat ..."     -> E5 Bairnsfather und der Leutnant
 1156,15 "with a pair of wire cutters he snips two buttons ..." (bis 1162,85)     -> E5 Lupe: Zange, Knoepfe, Tausch
 1163,6  "two months ago in the fog at Gheluvelt a cap was enough ..." (bis 1168,5) -> E6 Einsatzbild Gheluvelt (graue Muetze im Nebel)
 1169,2  "now they're giving each other pieces of their uniforms as presents"     -> E6 zwei tauschen die Muetzen
 1173,2  "a German fetches a camera and they line up together"                    -> E7 Stativkamera, gemischte Reihe
 1176,7  "one of Bairnsfather's gunners used to be a barber ... kneels patiently" -> E8 Haarschnitt
 1183,6  "and in Zehmisch's diary for this day it says"                           -> E9 Tafel Zehmisch
 1187,1  "a couple of Englishmen brought a football out of their trench and soon a lively game was underway" -> E9 zwei Briten bringen den Ball, einige kicken
 1193,2  "how wonderful and how strange, he writes" (bis ~1196,4)                 -> E9 Kamera steigt, weites Feld; Abblende
 (Der naechste Satz "less than 3 km north, in front of Messines ..." beginnt nach der Pause 1196,4–1197,0 und gehoert zu q_messines.)

ANNAHMEN (historisch belegt ist nur, was der Sprecher sagt)
 - Gelaende: das Wintergraben-Modell (graben.py, Abschnitt vor Messines) steht fuer St. Yvon, ~3 km suedlich; Linienabstand im Modell 190 m
   (bei St. Yvon stellenweise deutlich weniger). Wenzl und seine Posten (m_leute) werden NICHT gezeichnet – er ist nicht hier.
 - Vormittagssonne im Suedsuedosten (Azimut 163 Grad, 9 Grad hoch), wolkenlos (Sprecher: "cloudless", "frozen white").
 - Ort, Anordnung und Zahl aller Gruppen, Graeber und Kreuze; die Toten zugedeckt auf Tragen (kein Blut, nichts zu sehen).
 - Kleidung vereinfacht: keine Maentel; Sachsen mit Feldmuetze, Briten mit Schirmmuetze; Bairnsfather mit hellem Fellmantel und Wollmuetze.
 - Williamsons Gespraech ist eine spaete Erinnerung (Tafel "TOLD MANY YEARS LATER"); die Blasen zeigen nur Zeichen, keinen Wortlaut.
   Kreuzinschrift nach seinem Bericht: "Für Vaterland und Freiheit".
 - Der deutsche Offizier (Leutnant) mit Schirm an der Muetze; Aussehen der Zange, der Kamera (Kasten auf Stativ) angenommen.
 - "Pieces of their uniforms": gezeigt als Muetzentausch zweier Maenner (Tausch von Kopfbedeckungen ist fuer den Tag allgemein belegt, dieses Paar ist angenommen).
 - Fussball: belegt ist nur, was Zehmisch/der Sprecher sagt – zwei Briten bringen einen Ball, einige Maenner kicken. Runde 12 (Wunsch des Nutzers): einfache Paesse
   zwischen Briten und Deutschen, ein Tor (ohne Tafel, kein Ergebnis), ein Brite umarmt den deutschen Torschuetzen – alles ANGENOMMEN, sinnbildlich fuer das gemeinsame Spiel.
   Ort und Groesse des Platzes angenommen (jetzt 20 m suedoestlich der alten Stelle, frei von Hecke und Wassergraben).
   Platzmarkierung (Runde 10, Wunsch des Nutzers: "Fussballfeld in den Schnee gezeichnet"): fuer 1914 NICHT belegt – belegt sind nur improvisierte Tore
   (Muetzen, Helme). Runde 14: deshalb keine Farblinien mehr, sondern nur weiche, unregelmaessige festgetretene Spuren in leicht grauerem Schnee (ANNAHME).
 - Bairnsfathers Fellmantel: Farbe (cremig-grau, unregelmaessig) angenommen; Friseurtuch Leinen, Kiste aus Brettern – Aussehen angenommen.
 - Einsatzbild Gheluvelt: gezeichnete Erinnerung (graue runde Muetze im Nebel), keine neue Aussage.

RUNDE 15 (Rueckmeldung Teil 3, 5:23–5:50)
 - Anfang = dieselbe Perspektive wie das Ende von n_begegnung (Blick laengs des Niemandslands nach Norden, Auge in der Mitte zwischen den Linien), nur am
   Morgen. Die Welt ist eine andere (graben.py statt messines.py, Linien 180 statt 92 m auseinander): Augpunkt-Hoehe, Versatz und Abstand sind mit dem
   Verhaeltnis gestreckt, damit Linien, Fluchtpunkt und Horizont im Bild an derselben Stelle liegen (siehe kam/_start_keys).
 - Kamera 1103–1116,8: eigene monotone Fahrt mit festen Zielhoehen (kein Zittern, kein Ueberschwingen), Auge nie im Drahtguertel.
 - Herausklettern: kein Sprung mehr in die Luft beim Uebergang Klettern -> Gehen (_ueber); Briten steigen weich von der Deckung herab.
 - Flimmern der Figuren: alle bewegten Figuren werden im eigenen Raum gezeichnet, ohne Bodenkorn (akt_lokal).
"""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import drei, front, graben, innen as I, messines as MS, heimat, gemein as KG, blase, lageplan, klettern as KL
from drei import Geo, Overlay, ramp, ease
_ADD = I.add                                                        # das echte innen.add (akt_lokal biegt I.add waehrend akt() um)

A0, DUR = 1101.5, 95.2
KH = np.array(front.KHAKI); FG = np.array(front.FELDGRAU)
SONNE = (0.2888, -0.9445, 0.1564)                                   # Richtung zur Sonne: Azimut 163 Grad, 9 Grad hoch (Vormittag; genau laengs der Ackerfurchen von graben.py – quer dazu zeichnete sie helle und dunkle Streifen)
CU, CV = -58.0, -46.0                                               # Mitte des Geschehens im Niemandsland (Grabenkoordinaten u, v). Runde 12: 34 m naeher an der deutschen Linie (vorher -92), damit eine durchgehende Fahrt vom Herausklettern zu den Graebern kurz bleibt
OLD_CU = -92.0
KHK = (0.43, 0.39, 0.28)                                            # Khaki, etwas entsaettigt: in der warmen Morgensonne wurde das Modell-Khaki gelb
ERDE = (0.30, 0.25, 0.20); HOLZ = (0.50, 0.38, 0.24); DECKE = (0.47, 0.45, 0.42)
BX, BY = 10.0, 6.0                                                  # Bairnsfather (Runde 12: alle Gruppen liegen in der Reihenfolge der Erzaehlung nah beieinander – die Kamera geht von einer zur naechsten)
TX, TY = 7.0, -3.5                                                  # Muetzentausch
FX, FY = -7.5, -3.0                                                 # der Haarschnitt
FG_ORT = (-1.0, -11.0)                                              # das Gruppenfoto
OFF = (20.5, -20.25)                                                # Runde 12: der Bolzplatz liegt 20 m weiter suedoestlich (vorher lag er auf Hecke und zugefrorenem Graben von graben.py); alle Fussball-Orte unten sind in den alten Koordinaten angegeben und werden um OFF verschoben
PLATZ = (-33.5 + OFF[0], -17.5 + OFF[0], -10.0 + OFF[1], 2.5 + OFF[1])  # Bolzplatz (u0, u1, v0, v1)
T_VOLK = 1107.4                                                     # vorher (Anfangstotale wie bisher) ist das Feld leer; die Menge steht erst da, wenn die Kamera auf die Brustwehr schaut
ZIELE_K = [(33.0, -9.5), (32.2, -8.6), (31.0, -3.0), (30.2, -2.0), (31.5, 3.5), (30.6, 4.6), (29.8, 8.2)]     # wo die sieben Herausgekletterten stehen bleiben
TRAGEN = [([(2.0, 3.0), (-3.0, 6.2), (-8.0, 8.4), (-11.5, 9.6)], True, 1111.0), ([(-13.0, 2.0), (-13.8, 7.0), (-14.2, 12.4)], False, 1110.8)]   # (Weg, deutsch, Start)
GEHER = [((30.0, -8.0), (14.0, -14.0), True, 1111.5), ((32.0, 6.0), (18.0, 12.0), True, 1111.0), ((-44.0, -2.0), (-30.0, 8.0), False, 1110.5), ((-46.0, 6.0), (-28.0, 14.0), False, 1111.8), ((28.0, 16.0), (16.0, 22.0), True, 1112.0)]
EXTRA_ORTE = [(-15.5, 7.5, "feuer"), (12.5, 15.0, "kisten"), (1.0, 4.0, "helm"), (0.0, 24.0, "lied")]
SPUR_A = 0.85                                                       # Deckkraft je Band der festgetretenen Platzspuren (drei Baender: Rand 0,30, Mitte ~0,66)
UEB = 0.32                                                          # halbe Dauer der weichen Ueberblendung zwischen zwei Einstellungen

def sm(a, b, x):
    x = min(1.0, max(0.0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
def auf(t, a, b, d=0.4): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))

# Runde 17 (Rueckmeldung 12, Film 6:07: "Karte oben rechts unklar – ist das Wenzls Stelle oder eine andere?"): eigene kleine Abschnittskarte statt der
# Flandern-Nahkarte (dort lagen Messines und St. Yvon nur ~20 Bildpunkte auseinander, und der pulsierende Bernsteinpunkt las sich als Wenzl).
# Jetzt ein Ausschnitt von ~6 x 4 km: Wenzl (Bernstein, mit Namen) vor Messines, der Schauplatz St. Yvon als weisser Ring "WE ARE HERE", dazwischen eine
# Mass-Klammer "≈ 3 KM" (Sprecher in q: "less than 3 km north, in front of Messines"). ANNAHME: Linienverlauf schematisch nach dem Frontverlauf Dez. 1914
# (deutsche Linie westlich von Messines bis St. Yvon, britische 100–200 m westlich davon, beide ROT – britisch gestrichelt); Wenzls Punkt = deutsche Linie vor Messines; der Ring "WE ARE HERE" liegt im Niemandsland vor St. Yvon (Schauplatz der Szene).
_PK = {}
PK_L0, PK_L1, PK_B0, PK_B1 = 2.850, 2.935, 50.7335, 50.7700
PK_DT = [(2.874, 50.7720), (2.876, 50.770), (2.880, 50.765), (2.884, 50.759), (2.891, 50.752), (2.899, 50.746), (2.905, 50.741), (2.910, 50.7365), (2.912, 50.7320)]
PK_WENZL = (2.880, 50.765); PK_YVON = (2.9008, 50.7436); PK_MESS = (2.8955, 50.7660)
def _pk_xy(lo, la, k): return ((lo - PK_L0) / (PK_L1 - PK_L0) * lageplan.BW * k, (PK_B1 - la) / (PK_B1 - PK_B0) * lageplan.BH * k)
def _pk_grund(k):
    if k not in _PK:
        import lagekarte
        q = 2; kq = k * q; w, h = int(lageplan.BW * kq), int(lageplan.BH * kq); g = Image.new("RGBA", (w, h), (66, 72, 66, 240)); dr = ImageDraw.Draw(g); P = lambda L: [_pk_xy(lo, la, kq) for lo, la in L]
        dr.line(P([(2.850, 50.7705), (2.8955, 50.7665), (2.935, 50.7700)]), fill=(84, 92, 82, 255), width=int(22 * kq), joint="curve")            # Hoehenruecken von Messines
        dr.line(P([(2.850, 50.758), (2.8955, 50.7660), (2.935, 50.7739)]), fill=(118, 120, 110, 255), width=max(1, int(1.2 * kq)))                # Strasse Wulverghem – Messines
        dr.line(P([(2.8955, 50.7660), (2.902, 50.752), (2.9045, 50.7436), (2.912, 50.7330)]), fill=(118, 120, 110, 255), width=max(1, int(1.2 * kq)))   # Strasse Messines – St. Yvon
        BR = [(lo - 0.0022, la - 0.0006) for lo, la in PK_DT]
        dr.line(P(PK_DT), fill=(226, 74, 60, 70), width=int(6 * kq), joint="curve"); dr.line(P(PK_DT), fill=(226, 74, 60, 255), width=max(2, int(2.6 * kq)), joint="curve")
        lagekarte._gestr(dr, P(BR), (226, 74, 60, 255), max(2, int(2.6 * kq)), 7.0 * kq, 5.0 * kq)
        x, y = _pk_xy(*PK_MESS, kq)
        for j in range(11): a_ = j * 2.4; rr = (0.010 + 0.008 * (j % 3)) * w; dr.rectangle((x + rr * math.cos(a_) - 3 * kq, y + rr * math.sin(a_) * 0.6 - 2.5 * kq, x + rr * math.cos(a_) + 3 * kq, y + rr * math.sin(a_) * 0.6 + 2.5 * kq), fill=(150, 140, 126, 255))
        f = drei.font("Inter-Bold.otf", 10.5 * kq / drei.QS); f9 = drei.font("Inter-Bold.otf", 9 * kq / drei.QS)
        dr.text((x + 0.045 * w, y + 0.01 * h), "MESSINES", font=f, fill=(222, 222, 212, 235), anchor="lm")
        x, y = _pk_xy(2.853, 50.7525, kq); dr.text((x, y), "BRITISH", font=f9, fill=(236, 110, 96, 230), anchor="lm"); dr.text((x, y + 12 * kq), "LINE", font=f9, fill=(236, 110, 96, 230), anchor="lm")
        x, y = _pk_xy(2.915, 50.7575, kq); dr.text((x, y), "GERMAN", font=f9, fill=(236, 110, 96, 230), anchor="lm"); dr.text((x, y + 12 * kq), "LINE", font=f9, fill=(236, 110, 96, 230), anchor="lm")
        x, y = w - 16 * kq, 16 * kq; dr.polygon([(x, y - 9 * kq), (x - 5 * kq, y + 4 * kq), (x + 5 * kq, y + 4 * kq)], fill=(214, 214, 204, 220)); dr.text((x, y + 13 * kq), "N", font=f9, fill=(214, 214, 204, 220), anchor="mm")
        _PK[k] = g.resize((int(lageplan.BW * k), int(lageplan.BH * k)), Image.LANCZOS)
    return _PK[k]
def p_karte(im, a, t, unter="25 DEC 1914"):
    """Abschnittskarte oben rechts: wo wir sind (St. Yvon, weisser Ring) und wo Wenzl ist (Messines, Bernstein), Abstand ≈ 3 km."""
    if a <= 0.004: return im
    H, W = im.shape[:2]; k = W / 1920.0; g = _pk_grund(k).copy(); dr = ImageDraw.Draw(g); A = (232, 176, 72, 255); WS = (240, 240, 232, 255)
    f2 = drei.font("Inter-Bold.otf", 13 * k / drei.QS); f9 = drei.font("Inter-Bold.otf", 10.5 * k / drei.QS)
    xw, yw = _pk_xy(*PK_WENZL, k); xy, yy = _pk_xy(*PK_YVON, k)
    dx, dy = xy - xw, yy - yw; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L; o = -26 * k                                              # Mass-Klammer neben der Verbindung (zur Ostseite)
    a0, a1 = (xw + nx * o, yw + ny * o), (xy + nx * o, yy + ny * o)
    dr.line([a0, a1], fill=(222, 222, 212, 210), width=max(1, int(1.3 * k)))
    for (px, py) in (a0, a1): dr.line([(px - nx * 5 * k, py - ny * 5 * k), (px + nx * 5 * k, py + ny * 5 * k)], fill=(222, 222, 212, 210), width=max(1, int(1.3 * k)))
    mx, my = (a0[0] + a1[0]) / 2 + nx * o * 0.9, (a0[1] + a1[1]) / 2 + ny * o * 0.9
    dr.text((mx, my), "≈ 3 KM", font=f9, fill=(236, 236, 226, 240), anchor="mm")
    r = (5.0 + 1.0 * math.sin(t * 2.4)) * k                                                                                                    # Wenzl: Bernsteinpunkt mit Namen (wie in allen Karten)
    dr.ellipse((xw - r * 1.9, yw - r * 1.9, xw + r * 1.9, yw + r * 1.9), outline=(232, 176, 72, 150), width=max(1, int(1.4 * k))); dr.ellipse((xw - r, yw - r, xw + r, yw + r), fill=A, outline=(20, 22, 26, 255))
    dr.text((xw - 22 * k, yw - 2 * k), "WENZL", font=f2, fill=A, anchor="rm"); dr.text((xw - 22 * k, yw + 12 * k), "R.I.R. 16", font=f9, fill=(232, 176, 72, 220), anchor="rm")
    rr = 7.5 * k                                                                                                                               # Schauplatz: weisser Ring (nicht Wenzl)
    dr.ellipse((xy - rr, yy - rr, xy + rr, yy + rr), outline=WS, width=max(2, int(2.6 * k))); dr.ellipse((xy - 2.2 * k, yy - 2.2 * k, xy + 2.2 * k, yy + 2.2 * k), fill=WS)
    dr.text((xy + 14 * k, yy - 3 * k), "WE ARE HERE", font=f2, fill=WS, anchor="lm"); dr.text((xy + 14 * k, yy + 11 * k), "ST. YVON", font=f9, fill=(220, 220, 212, 230), anchor="lm")
    dr.rectangle((0, g.size[1] - 34 * k, g.size[0], g.size[1]), fill=(20, 22, 26, 240)); nm = "ST. YVON"; dr.text((12 * k, g.size[1] - 17 * k), nm, font=f2, fill=WS, anchor="lm")
    x2 = 12 * k + dr.textlength(nm + "   ", font=f2); dr.text((x2, g.size[1] - 17 * k), "·   " + unter + "   ·   WENZL ≈ 3 KM NORTH", font=f2, fill=(210, 210, 200, 255), anchor="lm")
    dr.rectangle((0, 0, g.size[0] - 1, g.size[1] - 1), outline=(150, 152, 140, 255), width=max(1, int(1.2 * k)))
    if a < 1.0: g.putalpha(g.getchannel("A").point(lambda v: int(v * a)))
    m = int(36 * k); x0 = W - g.size[0] - m; y0 = m
    b = Image.fromarray(im).convert("RGBA"); b.alpha_composite(g, (x0, y0)); return np.asarray(b.convert("RGB"))

def bahn(t, K):
    """Weg einer Hand: K = [(Zeit, Punkt, Stuetzpunkt zum naechsten oder None), ...]; zwischen zwei Punkten weich (smoothstep), mit Stuetzpunkt als Bezierbogen."""
    if t <= K[0][0]: return np.asarray(K[0][1], float)
    for (t0, a, c), (t1, b, _) in zip(K[:-1], K[1:]):
        if t <= t1:
            u = sm(t0, t1, t); a, b = np.asarray(a, float), np.asarray(b, float)
            if c is None: return a + (b - a) * u
            c = np.asarray(c, float); return (1 - u) ** 2 * a + 2 * u * (1 - u) * c + u * u * b
    return np.asarray(K[-1][1], float)

def faltentuch(col=(0.80, 0.78, 0.72)):
    """Runde 14 (Pruefer: Friseurtuch als glatte weisse Glocke, Plastiklook): Umhang als Glocke mit weichen Laengsfalten, die nach unten tiefer werden,
    leicht welligem Saum und Farbverlauf (Leinen, nach unten und in den Faltentaelern etwas dunkler). Gleiche Grundform wie vorher (Profil unten)."""
    pr = np.array([(0.0, 0.0), (0.16, -0.01), (0.27, -0.10), (0.31, -0.24), (0.30, -0.27)]); L = np.concatenate([[0.0], np.cumsum(np.hypot(*np.diff(pr, axis=0).T))])
    S = np.linspace(0.0, L[-1], 12); R0 = np.interp(S, L, pr[:, 0]); Z0 = np.interp(S, L, pr[:, 1]); h = S / L[-1]; th = np.linspace(0.0, 2 * math.pi, 49)
    fa = 0.6 * np.sin(9 * th + 1.3) + 0.4 * np.sin(5 * th + 0.4); amp = 0.085 * np.array([sm(0.15, 1.0, x) for x in h])
    R = R0[:, None] * (1 + amp[:, None] * (fa[None, :] + 1.0) / 2); Z = Z0[:, None] - 0.018 * h[:, None] ** 2 * np.sin(7 * th + 2.0)[None, :]   # Falten nur nach aussen: nirgends enger als vorher
    P = np.stack([R * np.cos(th)[None, :], R * np.sin(th)[None, :], Z], -1)
    dT = np.roll(P, -1, 1) - np.roll(P, 1, 1); dT[:, 0] = dT[:, -1] = P[:, 1] - P[:, -2]; dH = np.gradient(P, axis=0); N = np.cross(dT, dH)
    rad = np.stack([P[..., 0], P[..., 1], np.full(R.shape, 0.05)], -1)
    if float(np.sum(N * rad)) < 0: N = -N
    N /= np.maximum(np.linalg.norm(N, axis=-1, keepdims=True), 1e-9)
    ton = (1.0 - 0.09 * h[:, None] - 0.07 * amp[:, None] / 0.085 * (1 - fa[None, :]) / 2)[..., None] * np.array(col)[None, None, :]
    T, NN, C = [], [], []
    for i in range(len(S) - 1):
        for j in range(len(th) - 1):
            for ix in (((i, j), (i + 1, j), (i + 1, j + 1)), ((i, j), (i + 1, j + 1), (i, j + 1))):
                T.append([P[a] for a in ix]); NN.append([N[a] for a in ix]); C.append([ton[a] for a in ix])
    T = np.array(T); NN = np.array(NN); fn = np.cross(T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]); fl = np.sum(fn * NN.mean(1), -1) < 0; T[fl] = T[fl][:, ::-1]; NN[fl] = NN[fl][:, ::-1]; C = np.array(C); C[fl] = C[fl][:, ::-1]
    g = Geo(); g.tris(T, C, 0.0, NN); return g
def kiste(g, x, y, z, hx, hy, h):
    """Runde 14 (Pruefer: einfarbig oranger Wuerfel): Holzkiste aus Brettern in gedecktem Braun, je Brett ein eigener Ton, 1,5 cm Fugen, durch die der
    3 cm zurueckliegende dunkle Kern zu sehen ist (nie zwei Flaechen naeher als 3 cm). Holzton mit r/g < 1,26 – sonst zeichnet QUAL Ziegelfugen darauf."""
    r = np.random.default_rng(int(abs(x * 7.3 + y * 3.1) * 10) % 9973); fu = 0.015; n = 3
    g.box((x - hx + 0.03, y - hy + 0.03, z), (x + hx - 0.03, y + hy - 0.03, z + h - 0.03), (0.17, 0.13, 0.09))
    for k in range(n):
        z0 = z + k * (h - 0.03) / n; z1 = z + (k + 1) * (h - 0.03) / n - fu; c = r.uniform(0.88, 1.06); col = (0.34 * c, 0.29 * c, 0.22 * c * r.uniform(0.95, 1.05))
        g.box((x - hx, y - hy, z0), (x + hx, y + hy, z1), col)
    for k in range(n):                                                                         # Deckel: drei Bretter quer
        x0 = x - hx + k * 2 * hx / n + (fu / 2 if k else 0.0); x1 = x - hx + (k + 1) * 2 * hx / n - (fu / 2 if k < n - 1 else 0.0); c = r.uniform(0.92, 1.08)
        g.box((x0, y - hy, z + h - 0.03), (x1, y + hy, z + h), (0.36 * c, 0.31 * c, 0.24 * c))

# ------------------------------------------------------------------------------------------------------------------ Figuren
def kappe(f, deutsch, schirm=None, hoch=1.06):
    """Muetze im Kopfsystem (wie front.soldat): deutsch = runde Feldmuetze mit rotem Vorstoss, sonst khaki Schirmmuetze. -> Geo (noch nicht aufgesetzt)."""
    hr = f.hr; s = f.s; m = Geo(); col = tuple(FG) if deutsch else KHK; gr = (0.43, 0.45, 0.42) if deutsch else tuple(c * 0.92 for c in KHK); h = hoch
    m.revolve([(hr * 1.0, hr * 0.40), (hr * 1.01, hr * 0.78 * h)], 20, gr); m.revolve([(hr * 1.01, hr * 0.78 * h), (hr * 1.07, hr * 1.00 * h), (hr * 1.05, hr * 1.09 * h), (hr * 0.5, hr * 1.15 * h), (1e-4, hr * 1.16 * h)], 20, col)
    if deutsch: m.revolve([(hr * 1.065, hr * 0.985 * h), (hr * 1.085, hr * 1.005 * h), (hr * 1.06, hr * 1.025 * h)], 20, front.PASPEL)
    if schirm is None: schirm = not deutsch
    if schirm: m.box((hr * 0.8, -hr * 0.7, hr * 0.36), (hr * 1.55, hr * 0.7, hr * 0.44), (0.10, 0.09, 0.08) if deutsch else (0.20, 0.17, 0.12))
    return m
def brit(muetze=True, **kw):
    kw.setdefault("h", 1.74); kw.setdefault("coat", KHK); kw.setdefault("legs", tuple(c * 0.86 for c in KHK)); f = front.soldat(deutsch=False, muetze=False, nah=False, **kw)
    if muetze: I.add(f, kappe(f, False), f.Hd)
    return f
def deut(art=3, muetze=True, **kw):
    f = MS.landser(None, rucksack=False, art=art, nah=False, muetze=False, **kw)
    if muetze: I.add(f, kappe(f, True), f.Hd)
    return f
def leutnant(**kw):
    f = MS.landser(None, rucksack=False, art=6, nah=False, muetze=False, h=1.78, **kw); I.add(f, kappe(f, True, schirm=True, hoch=1.14), f.Hd); return f
_rf = np.random.default_rng(55); FELL = [(c * r_, c * 0.93, c * 0.80 * b_) for c, r_, b_ in zip(_rf.uniform(0.46, 0.66, 80), _rf.uniform(0.97, 1.03, 80), _rf.uniform(0.94, 1.08, 80))]   # Runde 14: Fell cremig-grau, unregelmaessig (vorher fast weiss, 0,70–0,86)
def bairnsfather(**kw):
    """Fellmantel (hell, zottig) und Wollmuetze, wie der Sprecher ihn beschreibt."""
    f = front.soldat(deutsch=False, muetze=False, nah=False, h=1.76, coat=(0.60, 0.56, 0.46), legs=tuple(c * 0.86 for c in KHK), **kw); hr = f.hr; s = f.s; m = Geo(); wolle = (0.40, 0.35, 0.24)
    m.revolve([(hr * 1.07, hr * 0.30), (hr * 1.09, hr * 0.52), (hr * 1.03, hr * 0.56), (hr * 1.02, hr * 0.80), (hr * 0.86, hr * 1.08), (hr * 0.5, hr * 1.24), (1e-4, hr * 1.29)], 18, wolle); m.sphere((0, 0, hr * 1.30), hr * 0.20, tuple(c * 1.1 for c in wolle), 0.0, 8, 6); I.add(f, m, f.Hd)
    z = Geo(); r = np.random.default_rng(5)
    for k in range(80):
        a = r.uniform(0, 2 * math.pi); h = r.uniform(0.04, 0.55); rr = float(np.interp(h, [0.04, 0.28, 0.44, 0.55], [0.200, 0.205, 0.225, 0.200])) * s; c = r.uniform(0.70, 0.86)
        z.sphere((0.80 * rr * math.cos(a), 0.94 * rr * math.sin(a), h * s), r.uniform(0.045, 0.055) * s, FELL[k % len(FELL)], 0.0, 7, 5)
    I.add(f, z, f.T); return f
def graeber(u, deutsch, art=3):
    """Schanzender mit dem Spaten (Umlauf u = 0..1), nach messines.graeber – fuer beide Seiten."""
    c = math.cos(2 * math.pi * u); s_ = math.sin(2 * math.pi * u); st = 0.5 - 0.5 * c
    hr = (0.26 + 0.06 * st, -0.12, 0.98 - 0.26 * st + 0.10 * max(0.0, s_)); hl = (0.50 + 0.10 * st, 0.06, 0.66 - 0.34 * st); kw = dict(lean=0.26 + 0.30 * st, nod=0.25, step=0.5, reach=(hl, hr))
    f = deut(art, **kw) if deutsch else brit(**kw); MS.spaten(f, f.hands[1], f.hands[0], 0.95, 0.24, 0.17); return f
def trage(ph, deutsch):
    """Zwei Traeger hintereinander (Blick +x), zwischen ihnen die Trage mit einem zugedeckten Toten. Holme aus den tatsaechlichen Haenden."""
    g = Geo(); H = []
    for k, x in enumerate((1.12, -1.12)):
        kw = dict(walk=ph + 0.5 * k, tempo="schleichen", reach=((0.02, 0.27, 0.80), (0.02, -0.27, 0.80)), nod=0.12, h=1.75 - 0.03 * k)
        f = deut(4 + 3 * k, **kw) if deutsch else brit(**kw); H.append([np.asarray(h, float) + (x, 0, 0) for h in f.hands]); I.put(g, f, x, 0.0, 0.0, 0.0)
    for j in (0, 1):
        a, b = H[0][j], H[1][j]; e = (a - b) / np.linalg.norm(a - b); I.limb(g, b - e * 0.10, a + e * 0.10, 0.022, 0.022, HOLZ, 6)
    a = 0.5 * (H[0][0] + H[0][1]); b = 0.5 * (H[1][0] + H[1][1]); m = 0.5 * (a + b); L = 0.5 * float(np.linalg.norm(a - b)) - 0.16
    g.box((m[0] - L, -0.25, m[2] - 0.02), (m[0] + L, 0.25, m[2] + 0.015), (0.52, 0.47, 0.36)); d = Geo(); d.sphere((0, 0, 0), 1.0, DECKE, 0.0, 14, 8); I.add(g, d, I.tr(m[0], 0, m[2] + 0.13) @ I.sc(L * 0.92, 0.25, 0.17)); return g
def kreuz(g, x, y, z, h=0.85, b=0.52, tafel=False):
    """Holzkreuz, Vorderseite nach Sueden; Balken 9 cm (nichts Duenneres – flimmert sonst)."""
    g.box((x - 0.045, y - 0.03, z - 0.25), (x + 0.045, y + 0.03, z + h), HOLZ); g.box((x - b / 2, y - 0.032, z + h * 0.66), (x + b / 2, y + 0.032, z + h * 0.66 + 0.09), HOLZ)
    if tafel: g.box((x - 0.33, y - 0.045, z + h * 0.66 - 0.085), (x + 0.33, y - 0.03, z + h * 0.66 + 0.175), (0.62, 0.50, 0.34))

def _zeichen_gott(deutsch):
    def fn(d, P, linie, s):
        linie([(-0.52, -0.82), (-0.52, 0.42)]); linie([(-0.88, -0.40), (-0.16, -0.40)])                                          # Kreuz
        if deutsch:                                                                                                               # runde Feldmuetze mit rotem Band
            d.rounded_rectangle([*P(0.08, -0.34), *P(0.96, 0.10)], radius=int(0.12 * s), fill=(104, 112, 104)); d.rectangle([*P(0.11, 0.10), *P(0.93, 0.34)], fill=blase.ROT)
        else:                                                                                                                     # Schirmmuetze
            d.rounded_rectangle([*P(0.04, -0.36), *P(0.84, 0.08)], radius=int(0.14 * s), fill=(150, 128, 78)); d.rectangle([*P(0.10, 0.08), *P(0.78, 0.28)], fill=(120, 102, 62)); d.polygon([P(0.50, 0.28), P(1.02, 0.36), P(1.0, 0.50), P(0.50, 0.42)], fill=(60, 50, 38))
    return fn
def _zeichen_tanne(d, P, linie, s):
    for a, b, w in ((-0.82, -0.30, 0.34), (-0.50, 0.10, 0.50), (-0.14, 0.52, 0.66)): d.polygon([P(0.0, a), P(w, b), P(-w, b)], fill=blase.GRUEN)
    d.rectangle([*P(-0.09, 0.52), *P(0.09, 0.80)], fill=(110, 80, 50)); x, y = P(0.0, -0.84); r = 0.10 * s; d.ellipse([x - r, y - r, x + r, y + r], fill=blase.BERN)
blase.EXTRA["p_gott_brit"] = _zeichen_gott(False); blase.EXTRA["p_gott_dt"] = _zeichen_gott(True); blase.EXTRA["p_tanne"] = _zeichen_tanne

def gheluvelt_bild(n=560):
    """Einsatzbild 'Gheluvelt im Nebel' (gezeichnet): Kopf und Schultern mit runder grauer Muetze, im Dunst verschwimmend."""
    im = Image.new("RGB", (n, n), (150, 154, 158)); d = ImageDraw.Draw(im)
    for k in range(9): y = int(n * (0.30 + 0.085 * k)); d.rectangle([0, y, n, n], fill=(150 - 5 * k, 154 - 5 * k, 156 - 5 * k))
    for x, s_ in ((0.16, 0.50), (0.84, 0.44), (0.66, 0.36)):                                                                      # kahle Staemme im Nebel
        d.rectangle([int(n * (x - 0.016 * s_ * 2)), int(n * 0.05), int(n * (x + 0.016 * s_ * 2)), n], fill=(128, 132, 135))
    c = (88, 94, 92); cx = 0.47 * n
    d.ellipse([cx - 0.34 * n, 0.70 * n, cx + 0.34 * n, 1.30 * n], fill=c); d.ellipse([cx - 0.125 * n, 0.41 * n, cx + 0.125 * n, 0.72 * n], fill=(120, 112, 104))
    d.rounded_rectangle([cx - 0.142 * n, 0.33 * n, cx + 0.142 * n, 0.475 * n], radius=int(0.035 * n), fill=(100, 106, 102)); d.rectangle([cx - 0.136 * n, 0.435 * n, cx + 0.136 * n, 0.475 * n], fill=(120, 60, 52))
    im = im.filter(ImageFilter.GaussianBlur(n * 0.012)); v = Image.new("RGB", (n, n), (176, 180, 184)); return Image.blend(im, v, 0.30)

# ------------------------------------------------------------------------------------------------------------------ Runde 12: Zusatzfiguren
def note(o, xy, a, s=1.0, col=(240, 226, 190)):
    """Note als Bildzeichen (wie r_hand.note)."""
    if a <= 0.01: return
    x, y = xy; o.dot((x, y), 6.5 * s, col, a); o.line([(x + 5.5 * s, y), (x + 5.5 * s, y - 26 * s)], col, 2.6 * s, a); o.line([(x + 5.5 * s, y - 26 * s), (x + 15 * s, y - 18 * s)], col, 2.6 * s, a)

def trage2(ph, deutsch, steh=0.0, senk=0.0, los=0.0):
    """Wie trage(), aber mit Ankunft: steh = 0..1 (aus dem Gehen zum Stehen, Eckpunkte ueberblendet), senk = 0..1 (die Trage wird auf den Boden gestellt),
    los = 0..1 (die Traeger lassen los und richten sich auf; die Trage bleibt liegen). Blick +x, Ursprung Mitte zwischen den Traegern."""
    g = Geo(); H = []; hz = 0.80 - 0.56 * ease(senk); le = 0.50 * ease(senk) * (1 - ease(los))
    for k, x in enumerate((1.12, -1.12)):
        sd = 1 if k == 0 else -1
        rh = ((0.02, 0.27, hz), (0.02, -0.27, hz)) if los < 0.02 else tuple((0.02 + 0.06 * ease(los), y, hz + (0.55 - hz) * ease(los)) for y in (0.27, -0.27))
        kw = dict(tempo="schleichen", reach=rh, nod=0.12 + 0.25 * ease(senk) * (1 - ease(los)), lean=le, h=1.75 - 0.03 * k)
        fa = (deut(4 + 3 * k, walk=ph + 0.5 * k, **kw) if deutsch else brit(walk=ph + 0.5 * k, **kw)) if steh < 0.999 else None
        fb = (deut(4 + 3 * k, **kw) if deutsch else brit(**kw)) if steh > 0.001 else None
        if fa is not None and fb is not None: d = KL.blend(fa, fb, ease(steh)); f = fb
        else: f = fa if fa is not None else fb; d = f
        hh = [np.asarray(h, float) for h in f.hands]
        if los > 0.02: hh = [np.array((0.02, 0.27, hz)), np.array((0.02, -0.27, hz))]
        H.append([h + (x, 0, 0) for h in hh]); I.add(g, d, I.tr(x, 0.0, 0.0))
    for j in (0, 1):
        a, b = H[0][j], H[1][j]; e = (a - b) / np.linalg.norm(a - b); I.limb(g, b - e * 0.10, a + e * 0.10, 0.022, 0.022, HOLZ, 6)
    a = 0.5 * (H[0][0] + H[0][1]); b = 0.5 * (H[1][0] + H[1][1]); m = 0.5 * (a + b); L = 0.5 * float(np.linalg.norm(a - b)) - 0.16
    g.box((m[0] - L, -0.25, m[2] - 0.02), (m[0] + L, 0.25, m[2] + 0.015), (0.52, 0.47, 0.36)); d = Geo(); d.sphere((0, 0, 0), 1.0, DECKE, 0.0, 14, 8); I.add(g, d, I.tr(m[0], 0, m[2] + 0.13) @ I.sc(L * 0.92, 0.25, 0.17)); return g

def _ueber(fa, Ma, fb, Mb, w):
    """Runde 15 (Nutzer 5:35: beim Herausklettern flogen sie viel zu hoch): Figur fa (aufgestellt mit Ma) weich in fb (aufgestellt mit Mb) ueberblenden – fa wird
    vorher in den Raum von Mb umgerechnet. Vorher wurde die Kletterhaltung (Fuesse 1,15 m voraus und H ueber dem Auftritt) unverschoben an den Gehort
    (schon oben auf der Deckung) gesetzt: die Figur sprang 1,3 m in die Luft und sank erst im Gehen herab."""
    a = (fa.data() if isinstance(fa, Geo) else np.asarray(fa)).copy(); b = fb.data() if isinstance(fb, Geo) else np.asarray(fb)
    T = np.linalg.inv(Mb) @ Ma; A = T[:3, :3]; a[:, :3] = a[:, :3] @ A.T + T[:3, 3]; a[:, 3:6] = a[:, 3:6] @ A.T
    if a.shape != b.shape: return b if w > 0.5 else a
    return a * (1 - w) + b * w

def kletterer(deutsch, art, c, H, **kw):
    """Figur beim Herausklettern (klettern.pose), Blick +x."""
    P, le, re = KL.pose(c, H, 1.0); kw.setdefault("nod", KL.kopfnicken(c))
    return deut(art, pose=P, lean=le, reach=re, **kw) if deutsch else brit(pose=P, lean=le, reach=re, **kw)

def ding(art):
    """Kleine Tauschgegenstaende (Runde 12, Nutzer: mehr historische Details): Zigarettenschachtel, Rumflasche, Plumpudding in der Dose, Pickelhaube, Tabaksbeutel."""
    g = Geo()
    if art == 0: g.box((-0.05, -0.035, -0.02), (0.05, 0.035, 0.03), (0.86, 0.76, 0.46))
    elif art == 1: I.limb(g, (0, 0, -0.06), (0, 0, 0.12), 0.035, 0.035, (0.16, 0.22, 0.12), 8); I.limb(g, (0, 0, 0.12), (0, 0, 0.19), 0.014, 0.012, (0.16, 0.22, 0.12), 6)
    elif art == 2: g.revolve([(0.0, -0.03), (0.075, -0.03), (0.075, 0.04), (0.0, 0.045)], 12, (0.60, 0.58, 0.55)); g.sphere((0, 0, 0.05), 0.06, (0.30, 0.17, 0.10), 0.0, 10, 6)
    elif art == 3:
        h = Geo(); h.sphere((0, 0, 0), 1.0, (0.40, 0.42, 0.34), 0.0, 12, 8); I.add(g, h, I.sc(0.11, 0.10, 0.09)); I.limb(g, (0, 0, 0.08), (0, 0, 0.16), 0.016, 0.006, (0.40, 0.42, 0.34), 6)
    else: g.sphere((0, 0, 0), 0.05, (0.50, 0.36, 0.20), 0.0, 8, 6)
    return g

def kohlebecken(g, x, y, z):
    """Durchloechertes Blech-Kohlebecken auf drei Beinen (wie in den Graeben 1914 benutzt) – die Glut wird je Bild darueber gezeichnet."""
    for a in (0.0, 2.1, 4.2): I.limb(g, (x + 0.16 * math.cos(a), y + 0.16 * math.sin(a), z), (x + 0.20 * math.cos(a), y + 0.20 * math.sin(a), z + 0.42), 0.022, 0.02, (0.18, 0.17, 0.16), 6)
    b = Geo(); b.revolve([(0.17, 0.0), (0.21, 0.30), (0.20, 0.32), (0.0, 0.32)], 14, (0.22, 0.20, 0.19)); I.add(g, b, I.tr(x, y, z + 0.40))
    b = Geo(); b.revolve([(0.0, 0.0), (0.19, 0.0), (0.19, 0.04), (0.0, 0.06)], 14, (0.30, 0.13, 0.07)); I.add(g, b, I.tr(x, y, z + 0.70))


# ------------------------------------------------------------------------------------------------------------------ Szene
class Szene:
    name = "p_weihnachtstag"; A0 = A0; DUR = DUR; out = "p_weihnachtstag.mp4"
    EINBLENDEN = False                                                  # Runde 12: False = kein Schwarz; das letzte n-Bild (Zeitraffer in die Daemmerung) wird 1101,5–1103,0 in den Morgen uebergeblendet

    def __init__(self, R=None, F=None, G=None):
        self.R = R = R or drei.Renderer(); self.F = F = F or front.Front(R); F.neu = True; self.G = G = G or graben.Graben(R, F, furchen=False); self.tmp = {}; self.x0, self.y0 = G.x0, G.y0
        self.m_hauch = R.dampf(0.97); self.gh = gheluvelt_bild(); self._zc = {}; self.fc = {}
        self._graeber(); self._foto(); self._keys(); self._volk(); self._extra(); self._rauchorte = [(float(G.uc(v)) + 2.5, v) for v in (-96.0, -22.0, 34.0)]
        g = Geo(); g.sphere((0, 0, 0), 1.0, (1.0, 0.62, 0.26), 1.0, 10, 8); self.m_glut = R.mesh(g)

    # ---- Ort
    def z(self, u, v):
        k = (round(u, 2), round(v, 2)); h = self._zc.get(k)
        if h is None: h = self._zc[k] = float(self.G.z(u, v))
        return h
    def W(self, du, dv, dz=0.0):
        """Weltpunkt aus Versatz zur Mitte des Geschehens."""
        u, v = CU + du, CV + dv; return (self.x0 + u, self.y0 + v, self.z(u, v) + dz)
    def put(self, g, f, du, dv, ang=0.0, dz=0.0):
        p = self.W(du, dv, dz); I.put(g, f, p[0], p[1], p[2], ang)
    def frei(self, du, dv, rand=1.5):
        return all(math.hypot(CU + du - u, CV + dv - v) > w + rand for u, v, w in self.G.krater)
    def fig(self, key, fn):
        """Figuren, die (in dieser Haltung) gleich bleiben, nur einmal bauen."""
        if key not in self.fc: self.fc[key] = fn()
        return self.fc[key]

    # ---- feste Dinge
    def _graeber(self):
        """Zwei Reihen frischer Graeber (Erde auf dem Reif), Kreuze am Nordende; das letzte Grab der vorderen Reihe ist das deutsche Grab, an dem Williamson steht."""
        g = Geo(); r = np.random.default_rng(3); self.grab = []
        for q in range(2):
            for i in range(6):
                du, dv = -8.6 + 2.6 * i, 12.0 + 3.6 * q; offen = q == 1 and i < 2; z = self.z(CU + du, CV + dv); x, y = self.x0 + CU + du, self.y0 + CV + dv; self.grab.append((du, dv, offen))
                if offen:                                                                      # hier wird noch gegraben: dunkle Grube (flach aufgelegt) und Aushub daneben
                    m = Geo(); m.sphere((0, 0, 0), 1.0, (0.17, 0.14, 0.11), 0.0, 14, 6); I.add(g, m, I.tr(x, y, z - 0.02) @ I.sc(0.46, 0.98, 0.07)); m = Geo(); m.sphere((0, 0, 0), 1.0, ERDE, 0.0, 12, 6); I.add(g, m, I.tr(x - 0.95, y, z - 0.05) @ I.sc(0.42, 0.85, 0.30)); continue
                m = Geo(); c = r.uniform(0.92, 1.08); m.sphere((0, 0, 0), 1.0, tuple(k * c for k in ERDE), 0.0, 14, 7); I.add(g, m, I.tr(x, y, z - 0.06) @ I.sc(0.48, 1.0, 0.34)); kreuz(g, x, y + 1.08, z, tafel=(q == 0 and i == 5), h=0.95 if (q == 0 and i == 5) else 0.82)
                if q == 0 and i in (1, 3): m = Geo(); m.revolve([(0.11, 0.0), (0.11, 0.07), (0.0, 0.08)], 12, (0.36, 0.38, 0.33) if i == 1 else (0.44, 0.38, 0.24)); I.add(g, m, I.tr(x, y + 0.55, z + 0.24))   # eine Muetze auf dem Grabhuegel (Annahme)
        for du, dv, a in ((-11.6, 13.2, 1.45), (-11.9, 16.4, 1.62)):                           # zwei abgestellte Tragen: Tote, die noch auf ihr Grab warten (zugedeckt)
            p = self.W(du, dv); t = Geo(); t.box((-0.95, -0.25, 0.10), (0.95, 0.25, 0.135), (0.52, 0.47, 0.36)); d = Geo(); d.sphere((0, 0, 0), 1.0, DECKE, 0.0, 14, 8); I.add(t, d, I.tr(0, 0, 0.26) @ I.sc(0.88, 0.25, 0.17))
            for sy in (-0.27, 0.27): I.limb(t, (-1.2, sy, 0.10), (1.2, sy, 0.10), 0.022, 0.022, HOLZ, 6)
            I.put(g, t, p[0], p[1], p[2], a)
        for k in range(5):                                                                     # Spaten und eine Spitzhacke im Aushub
            p = self.W(-10.2 + 0.4 * k, 18.6 + 0.2 * (k % 2), 0.0); I.limb(g, (p[0], p[1], p[2] - 0.1), (p[0] + 0.12, p[1] + 0.05, p[2] + 0.80), 0.019, 0.017, (0.42, 0.31, 0.18), 6)
        self.m_grab = self.R.mesh(g)
        du, dv, _ = self.grab[5]; self.wgrab = (du, dv); p = self.W(du, dv + 1.08); h = 0.95; s = Geo()                # Inschrift (nur im Lupenbild gezeichnet – zu fein fuer die Ferne)
        for k, zeile in enumerate(("Für Vaterland", "und Freiheit")):
            heimat.schrift(s, zeile, 0.062, (p[0], p[1] - 0.047, p[2] + h * 0.66 + 0.055 - 0.105 * k), (1, 0, 0), (0, 0, 1), (0.10, 0.08, 0.06))
        self.m_schrift = self.R.mesh(s); self.kreuzpunkt = (p[0], p[1] - 0.05, p[2] + h * 0.66 + 0.045)

    def _volk(self):
        """Stehende Gruppen im Niemandsland (fest): je ein Brite und ein Deutscher, Haendedruck, Geben und Nehmen (mit Tauschgegenstand), Zuhoeren.
        Runde 12: niemand steht auf den Sichtlinien der Kamera (Punkte entlang Auge–Ziel jedes Schluesselbilds gesperrt)."""
        g = Geo(); r = np.random.default_rng(11); orte = []; self.volk = []
        sperr = [(4.4, 11.0, 6.0), (-2.0, 14.0, 12.5), (BX, BY, 4.5), (TX, TY, 4.0), (FX, FY, 4.5), (-26.0 + OFF[0], -4.0 + OFF[1], 11.0), (-12.0, 14.5, 3.0), (self.fg[0], self.fg[1], 5.0), (self.fp[0], self.fp[1], 3.0)]
        sperr += [(a, b, 3.5) for a, b, _ in EXTRA_ORTE]
        sperr += [(a + 0.29 * d, b - 0.96 * d, 3.0) for a, b in ((4.4, 10.5), (BX, BY), (TX, TY), (FX, FY), (self.fg[0], self.fg[1])) for d in (4.5, 9.0, 13.5)]   # niemand, dessen langer Schatten auf die Hauptfiguren faellt
        for (t, k) in self.KEYS:
            if t < 1108.0: continue
            e = np.array(k[:2]); a, el = math.radians(k[4]), math.radians(k[5]); d = k[3] * math.cos(el); eye = e - np.array((math.sin(a), math.cos(a))) * d
            for q in np.linspace(0.0, 1.0, max(2, int(d / 1.2))): p = eye + (e - eye) * q; sperr.append((p[0], p[1], 2.2))
        n = 0
        while len(orte) < 17 and n < 6000:
            n += 1; du, dv = r.uniform(-44, 20), r.uniform(-30, 30)
            if not self.frei(du, dv, 2.0) or any(math.hypot(du - a, dv - b) < c for a, b, c in sperr) or any(math.hypot(du - a, dv - b) < 4.2 for a, b in orte): continue
            orte.append((du, dv)); a = r.uniform(0, 2 * math.pi); d = r.uniform(0.80, 0.98); art = r.integers(0, 4); e = np.array((math.cos(a), math.sin(a)))
            for k in (0, 1):
                kw = dict(nod=r.uniform(0.0, 0.12), turn=r.uniform(-0.2, 0.2), lean=r.uniform(0.0, 0.06))
                if art == 0: kw["reach"] = (None, (d / 2, 0.0, 1.02))                                                      # Haendedruck
                elif art == 1: kw["reach"] = ((None, (0.42, -0.10, 1.14)) if k == 0 else ((0.36, 0.10, 1.10), None))        # einer gibt, einer nimmt
                elif art == 2 and k == 0: kw["reach"] = (None, (0.14, -0.10, 1.50))                                        # Zigarette am Mund
                deutsch = (k == 0) == (len(orte) % 2 == 0); f = deut(int(r.integers(1, 9)), h=r.uniform(1.68, 1.80), **kw) if deutsch else brit(h=r.uniform(1.68, 1.80), **kw)
                if art == 1 and k == 0: hd = np.asarray(f.hands[1], float); I.add(f, ding(len(orte) % 5), I.tr(*(hd + (0.03, 0.0, 0.03))))
                if art == 2 and k == 0: hd = np.asarray(f.hands[1], float); I.limb(f, hd + (0.02, 0, 0.0), hd + (0.09, 0.0, 0.01), 0.007, 0.007, (0.92, 0.90, 0.86), 5)
                q = np.array((du, dv)) + e * (d / 2) * (-1 if k == 0 else 1); self.put(g, f, q[0], q[1], a + (0 if k == 0 else math.pi)); self.volk.append((q[0], q[1], a + (0 if k == 0 else math.pi)))
            if r.random() < 0.45:                                                                                         # ein Dritter hoert zu
                b = a + math.pi / 2; q = np.array((du, dv)) + 0.95 * np.array((math.cos(b), math.sin(b))); deutsch = bool(r.integers(0, 2)); kw = dict(nod=0.05, turn=r.uniform(-0.3, 0.3))
                self.put(g, deut(int(r.integers(1, 9)), **kw) if deutsch else brit(**kw), q[0], q[1], b + math.pi)
        self.m_volk = self.R.mesh(g); self.R._korn.discard(id(self.m_volk[0]))                       # Runde 15: Figurennetze ohne Bodenkorn (Ziegelbaender auf Muetzen)

    def _extra(self):
        """Runde 12 (Nutzer: viel mehr historische Details vom Weihnachtstag 1914): Kohlebecken mit Maennern, die sich die Haende waermen; eine Runde auf Kisten mit
        Rumflasche und Plumpudding; einer zeigt ein Foto von zu Hause; ein Brite mit einer eingetauschten Pickelhaube auf dem Kopf; Feldflasche wird geteilt.
        ANNAHME: Orte, Zahl und Zusammensetzung dieser Gruppen (der Tausch von Zigaretten, Knoepfen, Muetzen und Helmen, Rum und Plumpudding ist fuer den Tag vielfach belegt)."""
        g = Geo(); EO = {n: (a, b) for a, b, n in EXTRA_ORTE}
        # Kohlebecken
        a, b = EO["feuer"]; p = self.W(a, b); kohlebecken(g, p[0], p[1], p[2]); self.glut = (p[0], p[1], p[2] + 0.74)
        for k, (w, deutsch) in enumerate(((0.3, True), (1.9, False), (3.4, True), (4.6, False))):
            q = (a + 0.78 * math.cos(w), b + 0.78 * math.sin(w)); kw = dict(reach=((0.40, 0.12, 0.95), (0.40, -0.12, 0.95)), lean=0.12, nod=0.2, h=1.70 + 0.03 * k)
            self.put(g, deut(2 + k, **kw) if deutsch else brit(**kw), q[0], q[1], w + math.pi)
        # Runde auf Kisten: Rum und Plumpudding
        a, b = EO["kisten"]
        for k, (dx, dy) in enumerate(((-0.7, 0.0), (0.7, 0.0), (0.0, 0.75))): p = self.W(a + dx, b + dy); g.box((p[0] - 0.25, p[1] - 0.18, p[2]), (p[0] + 0.25, p[1] + 0.18, p[2] + 0.40), (0.46, 0.36, 0.24) if k != 2 else (0.40, 0.32, 0.22))
        p = self.W(a, b + 0.75); I.add(g, ding(2), I.tr(p[0] - 0.08, p[1], p[2] + 0.43)); I.add(g, ding(1), I.tr(p[0] + 0.12, p[1], p[2] + 0.46))
        for k, (dx, dy, w, deutsch, sit) in enumerate(((-0.7, 0.0, 0.0, True, True), (0.7, 0.0, math.pi, False, True), (-0.3, -0.9, math.pi / 2, False, False), (0.5, -0.95, math.pi / 2, True, False))):
            if sit: kw = dict(sit=True, seat=0.42, lean=0.10, nod=0.15, reach=((0.36, 0.10, 0.70), None) if deutsch else (None, (0.34, -0.08, 0.95)))
            else: kw = dict(nod=0.1, reach=((0.28, 0.12, 1.05), None) if k == 2 else None)
            f = deut(5 + k, **kw) if deutsch else brit(**kw)
            if k == 1: hd = np.asarray(f.hands[1], float); I.add(f, ding(1), I.tr(*(hd + (0.0, 0.0, 0.05))))                     # der Brite hebt die Rumflasche
            if k == 2: hd = np.asarray(f.hands[0], float); f.box(tuple(hd + (-0.01, -0.05, 0.02)), tuple(hd + (0.01, 0.05, 0.10)), (0.85, 0.80, 0.70))     # haelt ein Foto
            self.put(g, f, a + dx, b + dy, w)
        # ein Brite mit eingetauschter Pickelhaube, ein Deutscher mit britischer Schirmmuetze, dazwischen einer, der lacht (Kopf zurueck)
        a, b = EO["helm"]
        f = brit(muetze=False, arms=((0.2, 0.4), (0.15, 0.3))); hl = Geo(); I.add(hl, ding(3), I.tr(0, 0, f.hr * 0.62)); I.add(f, hl, f.Hd); self.put(g, f, a, b, 0.4)
        f = deut(6, muetze=False, nod=-0.15); I.add(f, kappe(f, False), f.Hd); self.put(g, f, a + 0.9, b + 0.3, 0.4 + math.pi)
        f = brit(nod=-0.30, arms=((0.1, 1.2), (0.1, 1.2))); self.put(g, f, a + 0.4, b + 1.0, -1.4)
        # vier, die ein Lied singen (Koepfe gehoben) – Noten erscheinen im Bild darueber
        a, b = EO["lied"]; self.saenger = []
        for k in range(4):
            w = 2 * math.pi * k / 4 + 0.3; q = (a + 0.7 * math.cos(w), b + 0.7 * math.sin(w)); deutsch = k % 2 == 0
            self.put(g, deut(3 + k, nod=-0.18, arms=((0.08, 0.3), (0.08, 0.3))) if deutsch else brit(nod=-0.18, arms=((0.08, 0.3), (0.08, 0.3))), q[0], q[1], w + math.pi); self.saenger.append(self.W(q[0], q[1], 1.85))
        self.m_extra = self.R.mesh(g); self.R._korn.discard(id(self.m_extra[0]))

    def _foto(self):
        """Gruppe vor der Kamera: hinten vier stehend, vorn vier kniend, Briten und Deutsche gemischt; zwei Plaetze bleiben fuer die, die noch dazutreten."""
        g = Geo(); self.fg = FG_ORT; self.fd = np.array((0.769, -0.639)); self.fe = np.array((0.639, 0.769)); ang = math.atan2(self.fd[1], self.fd[0]); self.fang = ang
        for i in range(6):
            if i in (0, 5): continue
            q = np.array(self.fg) + self.fe * (i - 2.5) * 0.66; f = deut(1 + i, h=1.72 + 0.02 * (i % 3)) if i % 2 else brit(h=1.72 + 0.02 * (i % 3)); self.put(g, f, q[0], q[1], ang)
        for i in range(4):
            q = np.array(self.fg) + self.fe * (i - 1.5) * 0.72 + self.fd * 0.85; kw = dict(kneel=True, lean=0.10, reach=((0.30, 0.12, 0.62), (0.30, -0.12, 0.62)))
            self.put(g, brit(**kw) if i % 2 else deut(5 + i, **kw), q[0], q[1], ang)
        self.fp = np.array(self.fg) + self.fd * 6.0; k = Geo(); k.box((-0.16, -0.13, 1.18), (0.16, 0.13, 1.42), (0.20, 0.14, 0.09)); k.box((0.16, -0.085, 1.22), (0.27, 0.085, 1.38), (0.09, 0.08, 0.08)); k.sphere((0.28, 0, 1.30), 0.045, (0.55, 0.60, 0.68), 0.2, 10, 6)
        for a in (0.0, 2.1, 4.2): I.limb(k, (0.0, 0.0, 1.18), (0.50 * math.cos(a), 0.50 * math.sin(a), 0.0), 0.026, 0.024, HOLZ, 6)
        q = self.fp - self.fd * 0.0; self.put(g, k, q[0], q[1], ang + math.pi)
        self.m_foto = self.R.mesh(g); self.R._korn.discard(id(self.m_foto[0])); gp, gs = self._platz(); self.m_platz = self.R.mesh(gp); self.m_spur = self.R.mesh(gs)

    def _platz(self):
        """Runde 10 (Nutzer 6:59: ein echtes Fussballfeld in den Schnee gezeichnet): Seitenlinien, Mittellinie und Mittelkreis, Tore aus je zwei Muetzen.
        Runde 14 (Pruefer: harte blauviolette Baender wirkten wie Farbe auf einer Eisbahn): die Linien sind jetzt weiche, unregelmaessige, festgetretene Spuren
        in nur leicht grauerem Schnee – drei halbdurchsichtige Baender uebereinander (Mitte dichter, Rand weich), Verlauf und Breite schwanken, kleine Luecken;
        5 cm ueber dem Boden, ohne Tiefenschreiben gezeichnet (siehe welt). ANGENOMMEN: Form und Groesse (16 x 12 m) und dass das Feld ueberhaupt markiert war –
        belegt sind fuer den Weihnachtsfussball 1914 nur improvisierte Tore (Muetzen, Helme). -> (Geo Tore, Geo Spuren)"""
        g = Geo(); sp = Geo(); C = (0.52, 0.53, 0.58); u0, u1, v0, v1 = PLATZ; um = (u0 + u1) / 2; vm = (v0 + v1) / 2; r = np.random.default_rng(14)
        def spur(P, b=0.40):
            P = np.array(P, float); L = np.hypot(*np.diff(P, axis=0).T); cum = np.concatenate([[0.0], np.cumsum(L)]); n = max(3, int(cum[-1] / 0.35) + 1); S = np.linspace(0.0, cum[-1], n)
            X = np.interp(S, cum, P[:, 0]); Y = np.interp(S, cum, P[:, 1]); dx, dy = np.gradient(X), np.gradient(Y); nl = np.hypot(dx, dy); nx, ny = -dy / nl, dx / nl
            ph = r.uniform(0.0, 6.3, 4); quer = 0.05 * np.sin(S * 0.9 + ph[0]) + 0.025 * np.sin(S * 2.3 + ph[1]); X = X + nx * quer; Y = Y + ny * quer
            w = b * (0.85 + 0.22 * np.sin(S * 1.3 + ph[2]) + 0.10 * np.sin(S * 3.7 + ph[3]) + r.uniform(-0.06, 0.06, n)); luecke = r.random(n) < 0.025
            for f in (1.0, 0.62, 0.30):
                Q = [[self.W(X[i] - nx[i] * w[i] * f / 2, Y[i] - ny[i] * w[i] * f / 2, 0.05), self.W(X[i + 1] - nx[i + 1] * w[i + 1] * f / 2, Y[i + 1] - ny[i + 1] * w[i + 1] * f / 2, 0.05),
                      self.W(X[i + 1] + nx[i + 1] * w[i + 1] * f / 2, Y[i + 1] + ny[i + 1] * w[i + 1] * f / 2, 0.05), self.W(X[i] + nx[i] * w[i] * f / 2, Y[i] + ny[i] * w[i] * f / 2, 0.05)] for i in range(n - 1) if not luecke[i]]
                if Q: sp.quads(np.array(Q, np.float32), C)
        spur([(u0, v0), (u1, v0), (u1, v1), (u0, v1), (u0, v0)]); spur([(um, v0), (um, v1)])
        spur([(um + 1.8 * math.cos(a), vm + 1.8 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 25)])
        for uu in (u0, u1):                                                                     # Tore: je zwei Muetzen im Schnee
            for dv in (-1.6, 1.6):
                p = self.W(uu, vm + dv, 0.0); m = Geo(); m.revolve([(0.11, 0.0), (0.11, 0.07), (0.0, 0.08)], 12, (0.36, 0.38, 0.33) if uu < um else (0.44, 0.38, 0.24)); I.add(g, m, I.tr(*p))
        return g, sp

    def _mesh(self, name, geo):
        R = self.R; alt = self.tmp.pop(name, None)
        if alt is not None:
            sv = R._svao.pop(id(alt[0]), None)
            if sv is not None: sv.release()
            vbo = R._vbo.pop(id(alt[0]), None); alt[0].release()
            if vbo is not None: vbo.release()
        m = self.tmp[name] = R.mesh(geo); return m

    # ---- Kamera: EINE durchgehende Fahrt (Runde 12, Nutzer: keine Schnitte – nur ruhige Schwenks, Zooms)
    def _alt0(self, ta):
        """Die bisherige Anfangskamera (unveraendert, damit das erste Bild bleibt): Ziel in Versatz zur neuen Mitte umgerechnet."""
        u = (ta - (1101.5 - 0.32)) / ((1106.3 + 0.32) - (1101.5 - 0.32)); u = min(1.0, max(0.0, u)); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5
        A, B = (22.0, 0.0, 1.0, 80.0, 141.0, 6.0, 40.0), (24.0, 0.0, 1.0, 75.0, 138.5, 5.6, 40.0); p = [x + (y - x) * u for x, y in zip(A, B)]; p[0] += OLD_CU - CU; return tuple(p)
    def _keys(self):
        b, f = (BX + 0.4, BY), FX - 0.25; tx, ty = TX + 0.5, TY + 0.2; fg = self.fg
        self.KEYS = [(1101.5, self._alt0(1101.5)), (1102.6, self._alt0(1102.6)), (1105.0, (18.0, -2.0, 1.0, 36.0, 98.0, 17.0, 36.0)),          # ueber Hecke und Weiden hinweg (nicht hindurch) zur Brustwehr
            (1107.8, (50.0, -0.5, 0.9, 15.5, 52.0, 6.0, 34.0)), (1110.6, (49.4, -0.5, 0.9, 14.2, 47.0, 7.0, 34.0)),            # die Brustwehr: Koepfe, Herausklettern
            (1113.4, (38.0, 0.5, 1.0, 19.0, 20.0, 11.0, 34.0)), (1116.8, (-4.0, 5.0, 1.0, 24.0, -12.0, 12.0, 34.0)),          # mit den Gehenden nach Westen, die Traeger
            (1120.0, (0.5, 10.5, 0.9, 18.5, -18.0, 11.0, 32.0)), (1122.8, (2.8, 11.0, 1.0, 13.0, -20.0, 8.0, 30.0)),          # die Graeber
            (1125.6, (4.75, 11.4, 1.10, 9.8, -20.0, 5.6, 27.0)), (1148.4, (4.75, 11.4, 1.12, 8.4, -15.0, 5.2, 27.0)),        # Williamson
            (1151.0, (7.4, 8.8, 1.1, 11.0, -4.0, 7.0, 29.0)), (1153.8, (b[0], b[1], 1.10, 8.8, 6.0, 6.0, 30.0)), (1162.6, (b[0], b[1], 1.14, 7.6, 11.0, 5.6, 30.0)),   # Bairnsfather
            (1165.6, (10.5, 1.0, 1.05, 11.0, -6.0, 9.0, 30.0)), (1168.6, (tx, ty, 1.05, 10.2, -22.0, 8.0, 30.0)), (1172.2, (tx, ty, 1.08, 9.6, -25.0, 8.0, 30.0)),   # Muetzentausch
            (1174.6, (fg[0] + 1.0, fg[1] + 0.2, 1.0, 14.0, -36.0, 8.6, 30.0)), (1176.2, (fg[0] + 0.4, fg[1] + 0.6, 1.0, 13.6, -40.0, 8.4, 30.0)),                 # Foto
            (1177.8, (-4.0, -7.5, 1.0, 17.0, -20.0, 27.0, 30.0)),                     # Leiter (Vast-Render): nicht durch die Fotogruppe, ueber die Koepfe (Auge ~7 m) zum Friseur
            (1179.5, (f, FY - 0.15, 1.0, 7.6, -4.0, 6.5, 30.0)), (1182.6, (f, FY - 0.15, 1.02, 6.9, 2.0, 6.0, 30.0)),                                          # Friseur
            (1185.3, (-5.0, -22.0, 0.5, 26.0, -10.0, 34.0, 34.0)), (1187.0, (-5.0, -24.0, 0.9, 15.5, -20.0, 11.0, 34.0)), (1188.6, (-5.0, -24.0, 0.9, 14.5, -22.0, 9.0, 34.0)),   # ueber das Feld hinauf (nicht durch die Gruppen), dann hinab zum Spiel                                         # Fussball (von Suedsuedost, die Sonne im Ruecken; Graben und Hecke dahinter)
            (1191.2, (-3.5, -23.6, 0.9, 13.8, -20.0, 9.5, 34.0)), (1193.6, (-0.4, -23.7, 0.9, 12.6, -18.0, 10.0, 34.0)),
            (1195.0, (-0.2, -23.8, 0.95, 15.5, -19.0, 14.0, 34.0)), (1196.7, (-0.5, -23.6, 1.0, 42.0, -24.0, 30.0, 34.0)),
            (1197.9, (-0.5, -23.6, 1.0, 95.0, -28.0, 40.0, 34.0)), (1199.8, (-0.5, -23.6, 1.0, 430.0, -30.0, 52.0, 34.0))]   # die letzten zwei nur fuer q_messines (fliegt aus dieser Welt weiter hinauf)
    # Runde 15 (Nutzer 5:23/5:25: am Anfang EXAKT die Perspektive vom Ende von n_begegnung, nur am Morgen; 5:30–5:32: Kamera ruckelt wild).
    # n endet mit MS.blick(Auge (Mitte - 1,2 m, YS - 55, Boden + 12,6 m), Azimut 1,0, Hoehenwinkel 5,5, Abstand 60, Bildwinkel 40) zwischen zwei Linien im
    # Abstand 92 m (messines XG - XB). Hier liegen die Linien ~180 m auseinander: Augpunkt-Hoehe, seitlicher Versatz und Abstand werden mit dem
    # Verhaeltnis der Drahtgassen gestreckt – dann liegen beide Drahtguertel, Fluchtpunkt und Horizont an derselben Stelle im Bild.
    # Bis 1103,0 (Ende der Ueberblendung aus n) steht die Kamera fast still, dann EINE ruhige, monotone Fahrt (PCHIP, kein Ueberschwingen) hoch ueber
    # dem Draht zur deutschen Brustwehr; der Augpunkt bleibt dort zwischen Draht und Graben (vorher flog er 2,5 m hoch durch den Drahtguertel –
    # die nahen Pfaehle rasten durchs Bild, und die alte Hermite-Fahrt schwang an 1107,8 ueber). Ab 1113,4 weich in die bisherige Fahrt.
    N_AUGE = (-1.2, 12.6); N_BLICK = (1.0, 5.5, 60.0, 40.0)
    def _richt(self, az, el):
        a, e = math.radians(az), math.radians(el); return np.array((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), -math.sin(e)))
    def _start_keys(self):
        """-> [(t, (Auge u, Auge v, Auge z, Abstand, Azimut, Hoehenwinkel, Bildwinkel))] im Grabenraster (u, v absolut). Interpoliert wird der AUGPUNKT (dann
        laesst sich seine Bahn ueber Draht und Graben genau fuehren), Blickrichtung und Abstand daneben."""
        G = self.G; az, el, d, fov = self.N_BLICK; ve = CV - 75.0
        # Massstab aus dem Vergleich der Bilder (n bei 1101,46 gegen p bei 1101,5): sichtbar sind die Drahtguertel, nicht die Graeben. In n trifft der linke Draht den
        # Bildrand bei 15 Grad unter dem Horizont, d. h. er liegt ~30 m seitlich vom Auge; hier liegt der Draht ~16 m vor jedem Graben -> Massstab = halbe Drahtgasse / 30 m (~2,4).
        s = (0.5 * (float(G.uc(ve + 100.0)) - float(G.ub(ve + 100.0))) - 16.0) / 30.0; vm = ve + 55.0 * s; self.n_skala = s
        mid = 0.5 * (float(G.uc(vm)) + float(G.ub(vm))); zg = self.z(mid, vm)
        e0 = (mid + self.N_AUGE[0] * s, ve, zg + self.N_AUGE[1] * s); e1 = (e0[0] + 0.5, e0[1] + 2.0, e0[2] - 0.4)
        def blick(eye, tgt, fov_):
            dx, dy, dz = tgt[0] - eye[0], tgt[1] - eye[1], tgt[2] - eye[2]; h = math.hypot(dx, dy)
            return (*eye, math.sqrt(h * h + dz * dz), math.degrees(math.atan2(dx, dy)), math.degrees(math.atan2(-dz, h)), fov_)
        def aus(k):                                                                                                 # Schluessel (du, dv, dz, Abstand, az, el, fov) wie in KEYS -> Augpunktform
            t = np.array((CU + k[0], CV + k[1], self._zboden(k[0], k[1]) + k[2])); e = t - self._richt(k[4], k[5]) * k[3]; return (*e, *k[3:])
        e2 = (-50.0, CV - 50.0, self.z(-50.0, CV - 50.0) + 13.0); z2 = self.z(CU + 49.0, CV + 15.0)
        return [(1101.5, (*e0, d * s, az, el, fov)), (1102.8, (*e1, d * s, az + 0.6, el + 0.3, fov)),
                (1105.8, blick(e2, (CU + 49.0, CV + 15.0, z2 + 1.0), 36.0)),
                (1108.8, aus((50.0, -0.5, 0.9, 16.0, 35.0, 9.0, 34.0))), (1110.9, aus((49.4, -0.5, 0.9, 13.8, 31.0, 9.5, 34.0))),
                (self.KEYS[5][0], aus(self.KEYS[5][1])), (self.KEYS[6][0], aus(self.KEYS[6][1]))]                       # 1113,4 und 1116,8 wie bisher
    def _kam_kg(self, ta):
        k = KG.fahrt(self.KEYS, ta); du, dv = float(k.target[0]), float(k.target[1])
        # Runde 14: Zielhoehe aus dem GEGLAETTETEN Boden (Mittel ueber 4 m) – der Punktboden springt an Graben/Brustwehr und liess die Kamera bei 1108–1110 s zittern
        zs = [self.G.z(CU + du + a, CV + dv + b) * w for a, b, w in self._zk()]; t = (self.x0 + CU + du, self.y0 + CV + dv, float(sum(zs)) + float(k.target[2]))
        return drei.Cam(t, k.dist, k.az, k.el, k.fov)
    def _zboden(self, du, dv):
        return float(sum(self.G.z(CU + du + a, CV + dv + b) * w for a, b, w in self._zk()))
    def kam(self, ta):
        """Runde 15: bis 1116,8 eine eigene Fahrt mit ABSOLUTER Zielhoehe (je Schluesselbild einmal aus dem geglaetteten Boden). Gemessen an Runde 14: auch der
        geglaettete Boden zitterte noch – der Kern (9 x 9 Punkte im 1-m-Raster) tastet den 1,6 m breiten Graben zu grob ab, die Zielhoehe sprang beim Gleiten
        um Zentimeter (Beschleunigung bis 125 m/s^2 bei 1107,9 s, Augpunkt 1,9 m ueber dem Boden mitten im Draht)."""
        if ta >= 1116.8: return self._kam_kg(ta)
        if not hasattr(self, "KEYS0"): self.KEYS0 = self._start_keys()
        c = MS.fahrt(self.KEYS0, ta); E = np.asarray(c.target, float) + self._richt(c.az, c.el) * c.dist; T = (self.x0 + E[0], self.y0 + E[1], E[2]); v = [*T, math.log(c.dist), c.az, c.el, c.fov]
        if ta > 1113.4:
            c2 = self._kam_kg(ta); w = sm(1113.4, 1116.8, ta)
            v = [a + (b - a) * w for a, b in zip(v, (*c2.target, math.log(c2.dist), c2.az, c2.el, c2.fov))]
        return drei.Cam(v[:3], math.exp(v[3]), v[4], v[5], v[6])
    def _zk(self):
        if not hasattr(self, "_zkern"):
            pts = [(a, b, math.exp(-(a * a + b * b) / (2 * 1.6 ** 2))) for a in np.linspace(-4.0, 4.0, 9) for b in np.linspace(-4.0, 4.0, 9)]
            sw = sum(p[2] for p in pts); self._zkern = [(a, b, w / sw) for a, b, w in pts]
        return self._zkern

    # ---- alle Figuren zur Zeit ta -> (Geo, Merkpunkte)
    def akt(self, ta, lupe_brit=False):
        g = Geo(); P = {}; G = self.G; self._top = g
        # 1 · Koepfe ueber der Brustwehr, Herausklettern, dann gehen sie nach Westen und bleiben in Gruppen stehen
        for i, dv in enumerate((-8.2, -5.6, -3.1, -0.4, 2.3, 4.9, 7.6)):
            v = CV + dv; u0 = float(G.uc(v)) - 0.54; t1 = 1106.6 + 0.33 * ((i * 3) % 7); t2 = 1109.7 + 0.30 * ((i * 5) % 7); zs = self.z(u0, v); a = sm(t1, t1 + 1.1, ta); c = (ta - t2) / 1.9
            H = self._zc.get(("H", i))
            if H is None: H = self._zc[("H", i)] = KL.krone(G, u0, v)
            if c <= 0: f = self.fig(("k0", i, round(a, 2)), lambda: deut(1 + i, lean=0.10 * (1 - a), nod=0.25 * (1 - a), turn=0.25 * math.sin(i * 1.7))); I.put(g, f, self.x0 + u0, self.y0 + v, zs - 0.82 * (1 - a), math.pi); continue
            if c < 1.0: I.put(g, kletterer(True, 1 + i, c, H), self.x0 + u0, self.y0 + v, zs, math.pi); continue
            ziel = np.array(ZIELE_K[i]) + (CU, CV); st = np.array((u0 - 1.15, v)); L = float(np.linalg.norm(ziel - st)); x_ = ta - t2 - 1.9; w = 0.95 * (x_ * x_ / 1.0 if x_ < 0.5 else x_ - 0.25)
            w = min(L, max(0.0, w)); e = (ziel - st) / L; q = st + e * w; z = float(G.z(q[0], q[1])) if w > 1.2 else zs + H + (float(G.z(q[0], q[1])) - zs - H) * sm(0.0, 1.2, w)
            fs = self.fig(("ks", i), lambda: deut(1 + i, turn=0.3 * math.sin(i * 2.3), nod=0.05))
            if w >= L: d = fs
            else:
                d = deut(1 + i, walk=round(w / 1.45, 3), tempo="schleichen")
                if w < 0.35: d = _ueber(self.fig(("kl1", i), lambda: kletterer(True, 1 + i, 1.0, H)), I.place(self.x0 + u0, self.y0 + v, zs, math.pi), d, I.place(self.x0 + q[0], self.y0 + q[1], z, math.atan2(e[1], e[0])), sm(0.0, 0.35, w))
                elif w > L - 0.5: d = KL.blend(d, fs, sm(L - 0.5, L, w))
            I.add(g, d, I.place(self.x0 + q[0], self.y0 + q[1], z, math.atan2(e[1], e[0])))
        if lupe_brit or ta < 1114.0:                                                           # britische Linie (Lupe): heraus nach Osten
            for i, dv in enumerate((-4.6, -1.9, 0.9, 3.4)):
                v = CV + 6.0 + dv; ub = float(G.ub(v)); u0 = ub + 0.5; zs = self.z(u0, v) + 0.80; t1 = 1107.0 + 0.4 * ((i * 3) % 4); t2 = 1110.0 + 0.30 * i; a = sm(t1, t1 + 1.1, ta); c = (ta - t2) / 1.9
                H = self._zc.get(("HB", i))
                if H is None: H = self._zc[("HB", i)] = KL.krone(G, ub + 0.5, v, 1.0) + G.z(ub + 0.5, v) - zs
                if c <= 0: I.put(g, brit(lean=0.10 * (1 - a), nod=0.2 * (1 - a)), self.x0 + u0, self.y0 + v, zs - 0.95 * (1 - a), 0.0)
                elif c < 1.0: I.put(g, kletterer(False, 0, c, H), self.x0 + u0, self.y0 + v, zs, 0.0)
                else:                                                                          # Runde 15: weich vom Deckungsrand auf den Boden (vorher Sprung bei 1 m) und aus der Kletterhaltung heraus
                    w = 0.9 * (ta - t2 - 1.9); zw = zs + H + (float(G.z(u0 + 1.15 + w, v)) - zs - H) * sm(0.0, 1.2, w); d = brit(walk=w / 1.45, tempo="schleichen"); Mw = I.place(self.x0 + u0 + 1.15 + w, self.y0 + v, zw, 0.0)
                    if w < 0.35: d = _ueber(self.fig(("kl1b", i), lambda: kletterer(False, 0, 1.0, H)), I.place(self.x0 + u0, self.y0 + v, zs, 0.0), d, Mw, sm(0.0, 0.35, w))
                    I.add(g, d, Mw)
        if ta < T_VOLK: return g, P
        # 2 · Traeger mit den Toten: kommen von beiden Linien, stellen die Trage an den offenen Graebern ab, bleiben mit gesenktem Kopf
        for j, (PFAD, deutsch, t0) in enumerate(TRAGEN):
            S = self._zc.get(("tp", j))
            if S is None: A_ = np.array(PFAD, float); S = self._zc[("tp", j)] = (A_, np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(A_, axis=0), axis=1))]))
            A_, Ls = S; v_ = 0.80; tt = ta - t0; Lg = Ls[-1]; T_an = Lg / v_ + 0.6
            s = v_ * tt - (v_ / 1.2) * max(0.0, tt - (Lg / v_ - 0.6)) ** 2 / 2 if tt < T_an else Lg - v_ * 0.3 + v_ / 1.2 * 0.0
            s = min(Lg, max(0.0, s)); q = np.array((np.interp(s, Ls, A_[:, 0]), np.interp(s, Ls, A_[:, 1]))); s2 = min(Lg, s + 0.5); s1 = max(0.0, s - 0.5); e = np.array((np.interp(s2, Ls, A_[:, 0]), np.interp(s2, Ls, A_[:, 1]))) - np.array((np.interp(s1, Ls, A_[:, 0]), np.interp(s1, Ls, A_[:, 1])))
            st = sm(t0 + Lg / v_ - 0.2, t0 + Lg / v_ + 0.6, ta); sk = sm(t0 + Lg / v_ + 0.8, t0 + Lg / v_ + 2.6, ta); lo = sm(t0 + Lg / v_ + 2.8, t0 + Lg / v_ + 4.0, ta)
            key = None if st < 1.0 else ("tr", j, round(sk, 2), round(lo, 2))
            tg = self.fig(key, lambda: trage2(0.0, deutsch, 1.0, sk, lo)) if key else trage2(s / 1.30 + 0.3 * j, deutsch, st, sk, lo)
            self.put(g, tg, q[0], q[1], math.atan2(e[1], e[0])); vt = q + e / max(1e-6, float(np.linalg.norm(e))) * 1.12; P["trage%d" % j] = self.W(vt[0], vt[1], 1.86)   # Runde 14: Schildanker auf dem Kopf des vorderen Traegers (vorher 2 m ueber der Trage – wanderte auf leeren Schnee)
        # Gehende ins Feld (Deutsche aus dem Osten, Briten aus dem Westen), bleiben bei den Gruppen stehen
        for j, (a, b, deutsch, t0) in enumerate(GEHER):
            a, b = np.array(a, float), np.array(b, float); L = float(np.linalg.norm(b - a)); e = (b - a) / L; w = min(L, max(0.0, 1.05 * (ta - t0))); q = a + e * w
            if w < L: f = (deut(2 + j, walk=w / 1.5 + 0.21 * j, tempo="walk") if deutsch else brit(walk=w / 1.5 + 0.21 * j, tempo="walk"))
            else: f = self.fig(("gs", j), lambda: deut(2 + j, turn=0.2) if deutsch else brit(turn=-0.2))
            self.put(g, f, q[0], q[1], math.atan2(e[1], e[0]))
        # 3 · zwei schanzen an den offenen Graebern, Seite an Seite; die Trauernden; der Feldgeistliche liest (Annahme)
        for j, (du, dv, _) in enumerate(self.grab[6:8]): self.put(g, graeber(((ta + 0.9 * j) / 2.6) % 1.0, j == 0, 7), du + 0.0, dv - 1.45, math.pi / 2)
        for k, (du, dv, ang, deutsch) in enumerate(((-6.0, 10.0, 1.5, True), (-3.4, 10.2, 1.62, False), (2.0, 10.1, 1.5, True), (-0.8, 9.9, 1.55, False))):
            self.put(g, self.fig(("trauer", k), lambda: self._trauernd(k, deutsch)), du, dv, ang)
        self.put(g, self.fig("pfarrer", self._pfarrer), -2.4, 18.8, -math.pi / 2); P["pfarrer"] = self.W(-2.4, 18.8, 1.9)
        # 4 · Williamson und ein Deutscher am Grab
        du, dv = self.wgrab; d1 = sm(1131.4, 1133.2, ta); red_w = sm(1133.3, 1134.0, ta) * (1 - sm(1139.2, 1139.9, ta)); red_d = sm(1140.2, 1140.8, ta) * (1 - sm(1148.8, 1149.4, ta)); hand = sm(1146.3, 1147.3, ta) * (1 - sm(1150.2, 1151.4, ta))
        pw0, pd0 = np.array((du - 0.35, dv - 1.75)), np.array((du + 1.05, dv - 1.55)); e = (pd0 - pw0) / np.linalg.norm(pd0 - pw0); a0 = math.atan2(e[1], e[0]); st = sm(1145.4, 1146.6, ta)
        pw = pw0 + e * 0.32 * self._schritt(st, False); pd = pd0 - e * 0.30 * self._schritt(st, True); sep = float(np.linalg.norm(pd - pw)); vf = sep / 2 - 0.02
        aw = (math.pi / 2 - 1.15 * d1) * (1 - st) + a0 * st; ad = (math.pi / 2 + 1.35 * d1) * (1 - st) + (a0 + math.pi) * st; sch = 0.03 * math.sin(ta * 9.0) * sm(1147.2, 1147.6, ta) * (1 - sm(1149.0, 1149.6, ta))
        rw = (None, (0.34 + 0.05 * red_w * math.sin(ta * 2.6), -0.14, 1.12)) if hand < 0.02 else (None, (0.34 + (vf - 0.34) * hand, -0.14 + 0.13 * hand, 1.12 - 0.12 * hand + sch))
        f = self._kleinschritt(st, lambda **kx: brit(nod=0.38 * (1 - d1) + 0.03 * red_w * math.sin(ta * 2.1), lean=0.05, turn=-0.25 * d1 * (1 - st), reach=((0.18, 0.05, 0.92), (0.18, -0.05, 0.92)) if red_w < 0.02 and hand < 0.02 and ta < 1149.0 else rw, h=1.76, **kx))
        self.put(g, f, pw[0], pw[1], aw); P["wil"] = self.W(pw[0], pw[1], 1.92)
        rd = (None, (0.30 + 0.05 * red_d * math.sin(ta * 2.4) + (vf - 0.30) * hand, -0.12 + 0.11 * hand, 1.10 - 0.10 * hand + sch)) if red_d > 0.02 or hand > 0.02 else None
        f = self._kleinschritt(st, lambda **kx: deut(2, nod=0.30 * (1 - d1) + 0.03 * red_d * math.sin(ta * 2.3), turn=0.2 * d1 * (1 - st), reach=rd, h=1.73, **kx))
        self.put(g, f, pd[0], pd[1], ad); P["dt"] = self.W(pd[0], pd[1], 1.89)
        # 5 · Bairnsfather und der Leutnant
        g1 = sm(1156.2, 1157.2, ta) * (1 - sm(1159.9, 1160.5, ta)); sn = max(math.exp(-((ta - 1158.0) / 0.16) ** 2), math.exp(-((ta - 1159.5) / 0.16) ** 2)); g2 = sm(1160.3, 1161.3, ta) * (1 - sm(1164.5, 1165.5, ta)); ab1 = ta > 1158.0; ab2 = ta > 1159.5
        red = 0.05 * math.sin(ta * 1.9) * (1 - g1) * sm(1150.0, 1151.0, ta)
        hr = (0.22 + 0.36 * g1, -0.16 + 0.12 * g1 + red, 0.95 + (0.30 if not ab1 else 0.16) * g1); hl = (0.20 + 0.24 * g2, 0.14, 0.98 + 0.10 * g2)
        f = bairnsfather(reach=(hl, hr), nod=0.10 + 0.12 * g1, lean=0.04 + 0.05 * g1); h = np.asarray(f.hands[1], float); auf_ = 0.045 * (1 - sn)                           # Drahtschere in der Rechten: zwei Schenkel, zwei kurze Backen
        if ta > 1155.4:
            for sg in (1, -1): I.limb(f, h + (-0.10, 0, sg * 0.035), h + (0.06, 0, sg * 0.01), 0.012, 0.012, (0.45, 0.10, 0.08), 5); I.limb(f, h + (0.06, 0, sg * 0.01), h + (0.14, 0, sg * auf_), 0.013, 0.008, (0.30, 0.31, 0.33), 5)
        if g2 > 0.02:
            hl_ = np.asarray(f.hands[0], float)
            for sy in (-0.022, 0.022): f.sphere(tuple(hl_ + (0.02, sy, 0.045)), 0.016, (0.80, 0.62, 0.22), 0.25, 8, 6)
        self.put(g, f, BX, BY, 0.0); P["bf"] = self.W(BX, BY, 1.98)
        f = leutnant(reach=((0.20 + 0.24 * g2, 0.14 - 0.28 * g2, 1.02), None) if g2 > 0.02 else None, nod=0.22 * g1 + 0.1 * g2)
        for z_, on in ((1.31, ab1), (1.17, ab2)):                                              # die abgeschnittenen Knoepfe fehlen: dunkle Stellen am Rock (Faden)
            if on: f.sphere((0.158, 0.0, z_), 0.017, (0.16, 0.17, 0.16), 0.0, 8, 6)
        self.put(g, f, BX + 0.80, BY, math.pi); P["lt"] = self.W(BX + 0.80, BY, 1.98)
        # 6 · zwei tauschen die Muetzen
        self.muetzentausch(g, ta, P)
        # 7 · der Fotograf; zwei treten noch in die Reihe
        f = self.fig("fotograf", lambda: deut(8, lean=0.22, nod=0.2, reach=((0.36, 0.12, 1.26), (0.36, -0.12, 1.26)))); q = self.fp + self.fd * 0.52; self.put(g, f, q[0], q[1], self.fang + math.pi)
        for j, i in enumerate((0, 5)):
            ziel = np.array(self.fg) + self.fe * (i - 2.5) * 0.66; von = ziel + self.fe * (4.2 if i else -4.2) + self.fd * 1.6; u = sm(1172.6 + 0.5 * j, 1175.4 + 0.5 * j, ta); q = von + (ziel - von) * u; e = ziel - von
            steht = u > 0.985 or u < 0.001; ang = math.atan2(e[1], e[0]) * (1 - sm(0.9, 1.0, u)) + self.fang * sm(0.9, 1.0, u)
            f = self.fig(("fz", j, u > 0.5), lambda: brit() if j else deut(4)) if steht else (brit(walk=float(np.linalg.norm(e)) * u / 1.45, tempo="schleichen") if j else deut(4, walk=float(np.linalg.norm(e)) * u / 1.45, tempo="schleichen"))
            self.put(g, f, q[0], q[1], ang if not (u < 0.001) else math.atan2(e[1], e[0]))
        # 8 · der Kanonier, frueher Friseur: der Kunde kniet mit einem Tuch um die Schultern, die Schere klappert um den Kopf, Haare fallen; zwei warten und schauen zu
        self.friseur(g, ta, P)
        # 9 · Fussball
        self.fussball(g, ta, P)
        return g, P

    # Runde 14 (Pruefer: Riesenschritt-Grätsche fuer 30 cm, dann schnappten die Beine zusammen): EIN kleiner Schritt aus dem Stand in den Stand –
    # Gangaufnahme vom Durchschwung zum naechsten Durchschwung (Phase 0,33 -> 0,83), mit dem Stand auf halbe Schrittweite ueberblendet, an den Enden ganz Stand;
    # der Koerper rueckt so vor, dass der tragende Fuss am Boden stehen bleibt (aus den Fusspunkten berechnet, auf die Strecke normiert).
    KS_W = 0.5
    def _ks_env(self, u): return self.KS_W * sm(0.0, 0.15, u) * (1 - sm(0.85, 1.0, u))
    def _kleinschritt(self, u, mk):
        if u <= 0.0 or u >= 1.0: return mk()
        return KL.blend(mk(), mk(walk=0.33 + 0.5 * u), self._ks_env(u))
    def _schritt(self, u, deutsch):
        """Vorruecken 0..1 des Koerpers ueber den kleinen Schritt (u = 0..1)."""
        T = self._zc.get(("schritt", deutsch))
        if T is None:
            mk = (lambda **k: deut(2, h=1.73, **k)) if deutsch else (lambda **k: brit(h=1.76, **k))
            U = np.linspace(0.0, 1.0, 61); FS = np.array(mk().feet, float); X = [0.0]; Fv = None
            for uu in U:
                w = self._ks_env(uu); F = (1 - w) * FS + w * np.array(mk(walk=0.33 + 0.5 * uu).feet, float)
                if Fv is not None: k = int(np.argmin(F[:, 2] + Fv[:, 2])); X.append(X[-1] - (F[k, 0] - Fv[k, 0]))
                Fv = F
            X = np.maximum.accumulate(np.array(X)); T = self._zc[("schritt", deutsch)] = (U, X / X[-1])
        return float(np.interp(u, T[0], T[1]))

    def muetzentausch(self, g, ta, P):
        """Runde 14 (Pruefer: Pose sprang in einem Bild, Muetzen steckten ineinander): jeder nimmt mit der Rechten die eigene Muetze ab und haelt sie dem
        anderen hin; der fasst sie mit der Linken am Rand. Erst wenn beide Haende an derselben Muetze sind, wechselt sie den Besitzer; dann setzt jeder die
        fremde auf und dreht sie dabei um (Schirm nach vorn). Die zwei Muetzen bleiben 40 cm auseinander; alle Handwege weich (Bezier, smoothstep)."""
        t = ta - 1169.3; D = 0.95; lach = 0.08 * math.sin(ta * 1.3) * sm(3.4, 4.4, t); akt = sm(-0.05, 0.30, t) * (1 - sm(3.05, 3.40, t))
        mk = lambda j, **kw: deut(3, muetze=False, nod=0.08 - lach, h=1.74, **kw) if j == 1 else brit(muetze=False, nod=0.08 - lach, h=1.74, **kw)
        r0 = self.fig(("mt_ruhe", 0), lambda: mk(0)) if lach == 0.0 else mk(0); hr = r0.hr; Hc = np.asarray(r0.Hd[:3, 3], float)
        Rl, Rr = (np.asarray(h, float) for h in r0.hands); c_, zc = 0.20, 1.05; af, ah, b = 1.05 * hr, 1.25 * hr, 0.55 * hr
        off = lambda phi, r: np.array((r * math.cos(phi), r * math.sin(phi), -b))                      # Muetzenmitte minus Hand
        sg, sr = sm(0.70, 1.35, t), sm(1.85, 2.45, t); oG = off(math.pi / 2 * (1 - sg), ah + (af - ah) * sg); oR = off(-math.pi / 2 * sr, af + (ah - af) * sr)
        gR = Hc + (0.0, -ah, b); gL = Hc + (0.0, ah, b); eR = np.array((D / 2 - af, -c_, zc + b)); eL = np.array((D / 2 - af, c_, zc + b))
        KR = [(0.0, Rr, (0.26, -0.34, 1.30)), (0.55, gR, None), (0.70, gR, (0.30, -0.30, 1.45)), (1.35, eR, None), (1.85, eR, (0.26, -0.30, 0.95)), (2.45, Rr, None)]
        KLi = [(0.95, Rl, (0.22, 0.30, 0.98)), (1.55, eL, None), (1.85, eL, (0.36, 0.34, 1.62)), (2.45, gL, None), (2.65, gL, (0.22, 0.34, 1.35)), (3.15, Rl, None)]
        hl, hr_ = bahn(t, KLi), bahn(t, KR); M = []; Hd = []; HN = []
        for j in (0, 1):
            Mj = I.place(*self.W(TX - D / 2 + D * j, TY), math.pi if j else 0.0); M.append(Mj)
            if akt < 0.001: f = mk(j); d = f; HN.append((Rl, Rr))
            else:
                f = mk(j, reach=(tuple(hl), tuple(hr_))); HN.append(tuple(np.asarray(h, float) for h in f.hands))
                d = f if akt > 0.999 else KL.blend(self.fig(("mt_ruhe", j), lambda: mk(j)) if lach == 0.0 else mk(j), f, akt)
            I.add(g, d, Mj); Hd.append(np.asarray(f.Hd, float))
        for k in (0, 1):                                                                              # Muetze k gehoert zuerst Figur k, dann Figur 1-k
            o_ = 1 - k; kap = self.fig(("mt_kappe", k), lambda: kappe(r0, k == 1))
            kopf_k = M[k] @ Hd[k]; kopf_o = M[o_] @ Hd[o_]
            hand_k = M[k] @ I.tr(*(HN[k][1] + oG)); hand_o = M[o_] @ I.tr(*(HN[o_][0] + oR)) @ I.rz(math.pi * (1 - sm(1.95, 2.40, t)))
            if t < 1.55: W_ = kopf_k + (hand_k - kopf_k) * sm(0.55, 0.70, t)
            elif t < 1.85: W_ = hand_k + (hand_o - hand_k) * sm(1.60, 1.80, t)
            else: W_ = hand_o + (kopf_o - hand_o) * sm(2.45, 2.65, t)
            I.add(g, kap, W_)
        P["tausch"] = self.W(TX, TY, 1.95)

    def _trauernd(self, k, deutsch):
        kw = dict(nod=0.45, lean=0.06, reach=((0.16, 0.05, 0.92), (0.16, -0.05, 0.92)))
        if deutsch: return deut(5 + k, **kw)
        f = brit(muetze=(k != 3), **kw)
        if k == 3: hd = np.asarray(f.hands[0], float); m = Geo(); m.revolve([(0.10, 0.0), (0.10, 0.06), (0.0, 0.07)], 12, KHK); I.add(f, m, I.tr(*(hd + (0.06, 0.0, -0.04))) @ I.ry(1.4))   # die Muetze in der Hand
        return f
    def _pfarrer(self):
        """Feldgeistlicher (dunkler Rock) liest aus einem kleinen Buch – ANNAHME: gemeinsame Beerdigung mit Gebet ist fuer den 25.12. vielfach belegt, Person und Ort nicht."""
        f = brit(coat=(0.18, 0.17, 0.16), legs=(0.16, 0.15, 0.14), nod=0.40, reach=((0.32, 0.09, 1.12), (0.32, -0.09, 1.12)))
        c = 0.5 * (np.asarray(f.hands[0], float) + np.asarray(f.hands[1], float)); bk = Geo(); bk.box((-0.06, -0.09, 0.0), (0.06, 0.09, 0.03), (0.12, 0.10, 0.09)); I.add(f, bk, I.tr(*(c + (0.02, 0, 0.02))) @ I.ry(-0.5))
        f.box((0.17, -0.03, 1.36), (0.19, 0.03, 1.40), (0.92, 0.92, 0.90)); return f                              # weisser Kragen

    def friseur(self, g, ta, P):
        """Runde 12 (Nutzer: Frisier-Szene besser, mehr Details): Kunde kniet auf einem Sandsack, weisses Tuch um die Schultern, Muetze liegt daneben; der Friseur
        geht mit Kamm und Schere um den Kopf (der Kopf neigt sich mit), Haarbueschel fallen aufs Tuch; Wasserschuessel und Rasiermesser auf einer Kiste; zwei warten.
        ANNAHME: alle Einzelheiten ausser 'kniet geduldig' und 'frueher Friseur'."""
        ak = -2.2; e = np.array((math.cos(ak), math.sin(ak))); n_ = np.array((-e[1], e[0])); kp = self.W(FX, FY)
        z_ = 1.30 * ta; ny = 0.12 * math.sin(z_ * 0.5); nd = 0.22 + 0.10 * math.sin(z_ * 0.31)
        f = deut(5, muetze=False, kneel=True, nod=round(nd, 3), turn=round(-0.6 * ny, 3), lean=0.04, reach=((0.26, 0.11, 0.56), (0.26, -0.11, 0.56)))
        tuch = self.fig("tuch", faltentuch); I.add(f, tuch, f.T @ I.tr(0, 0, 0.60 * f.s) @ I.sc(0.80, 1.0, 1.0))
        self.put(g, f, FX, FY, ak)
        g.box((kp[0] - 0.30, kp[1] - 0.20, kp[2] - 0.02), (kp[0] + 0.30, kp[1] + 0.20, kp[2] + 0.10), (0.50, 0.45, 0.36))
        m = Geo(); m.revolve([(0.11, 0.0), (0.11, 0.07), (0.0, 0.08)], 12, (0.36, 0.38, 0.33)); I.add(g, m, I.tr(*self.W(FX + 0.75 * n_[0], FY + 0.75 * n_[1], 0.0)))          # seine Muetze im Schnee
        ki = np.array((FX, FY)) + n_ * -0.95 + e * 0.2; pk = self.W(ki[0], ki[1]); kiste(g, pk[0], pk[1], pk[2], 0.24, 0.18, 0.42)
        s = Geo(); s.revolve([(0.0, 0.0), (0.12, 0.0), (0.14, 0.07), (0.0, 0.06)], 14, (0.66, 0.68, 0.70)); I.add(g, s, I.tr(pk[0] + 0.06, pk[1], pk[2] + 0.42)); g.box((pk[0] - 0.18, pk[1] - 0.02, pk[2] + 0.42), (pk[0] - 0.05, pk[1] + 0.02, pk[2] + 0.44), (0.80, 0.80, 0.82))
        # der Friseur geht in kleinen Schritten um den Kopf: von hinten-links nach hinten-rechts und zurueck (Umlauf 9 s)
        w = 0.5 - 0.5 * math.cos(2 * math.pi * ((ta - 1150.0) / 9.0)); wa = -2.2 + math.pi + (-0.75 + 1.5 * w); r_ = 0.56; pos = np.array((FX, FY)) + r_ * np.array((math.cos(wa), math.sin(wa))); blick = wa + math.pi
        sch = 0.5 + 0.5 * math.sin(ta * 2 * math.pi * 2.2); kh = np.asarray(f.Hd[:3, 3], float); kopf_w = (kp[0] + kh[0] * math.cos(ak) - kh[1] * math.sin(ak), kp[1] + kh[0] * math.sin(ak) + kh[1] * math.cos(ak), kp[2] + kh[2])
        lk = I.lokal(kopf_w, self.W(*pos)[0], self.W(*pos)[1], self.W(*pos)[2], blick)
        b = brit(nod=0.42, lean=0.12, reach=((lk[0] - 0.06, lk[1] + 0.12, lk[2] + 0.04), (lk[0] - 0.04, lk[1] - 0.06, lk[2] + 0.10 + 0.02 * math.sin(ta * 1.3))), walk=round(w * 0.6, 3) if abs(math.sin(2 * math.pi * ((ta - 1150.0) / 9.0))) > 0.15 else None, tempo="schleichen")
        h = np.asarray(b.hands[1], float); hl = np.asarray(b.hands[0], float)
        for sg in (1, -1): I.limb(b, h, h + (0.13, sg * 0.022 * sch, 0.01), 0.008, 0.005, (0.72, 0.74, 0.78), 5)
        b.box(tuple(hl + (-0.01, -0.012, -0.05)), tuple(hl + (0.10, 0.012, 0.0)), (0.16, 0.12, 0.08))                         # Kamm in der Linken
        self.put(g, b, pos[0], pos[1], blick); P["friseur"] = self.W(pos[0], pos[1], 1.95)
        for k in range(5):                                                                                                     # fallende Haarbueschel
            q = ((ta * 0.7 + k * 0.23) % 1.0); x = kopf_w[0] + 0.10 * math.sin(k * 2.1); y = kopf_w[1] + 0.10 * math.cos(k * 1.7)
            g.sphere((x, y, kopf_w[2] - 0.05 - 0.40 * q), 0.018, (0.24, 0.19, 0.13), 0.0, 6, 4)
        for k, (dx, dy, deutsch) in enumerate(((1.6, -0.6, True), (1.8, 0.5, True))):                                          # zwei warten, schauen zu
            q = np.array((FX, FY)) - e * dx + n_ * dy; f = self.fig(("warten", k), lambda: deut(6 + k, nod=0.12, arms=((0.18, 0.9), (0.18, 0.9)) if k == 0 else ((0.05, 0.2), (0.25, 1.6)), turn=0.2)); self.put(g, f, q[0], q[1], ak)

    # Ball und Spieler (Runde 12, Nutzer 6:55: einfache Paesse, ein Englaender passt zu einem Deutschen, Tor, ein Englaender umarmt einen Deutschen)
    # (Zeit, Ort, Wer stoesst) – j: 0 Brite (bringt den Ball), 1 Brite, 2 Deutscher, 3 Deutscher (schiesst), 4 Brite im Tor
    KICK = [(1189.9, (-28.6, -3.6), None), (1190.4, (-28.6, -3.6), 0), (1191.4, (-25.2, -1.3), 2), (1192.3, (-22.6, -5.5), 1), (1193.15, (-20.4, -2.8), 3), (1193.75, (-16.4, -3.4), None), (1194.4, (-15.5, -3.3), None)]
    def ball(self, ta):
        K = [(t, p) for t, p, _ in self.KICK]
        b_, h_ = self._ball(ta); return b_ + np.array(OFF), h_
    def _ball(self, ta):
        K = [(t, p) for t, p, _ in self.KICK]
        if ta <= K[0][0]: return np.array(K[0][1]), 0.0
        for (t0, a), (t1, b) in zip(K[:-1], K[1:]):
            if ta <= t1:
                u = (ta - t0) / (t1 - t0); w = 1 - (1 - u) ** 1.6; d = math.hypot(b[0] - a[0], b[1] - a[1]); return np.array(a) + (np.array(b) - np.array(a)) * w, (0.06 * d * 4 * u * (1 - u) if d > 1.0 else 0.0)
        return np.array(K[-1][1]), 0.0
    HEIM = [(-30.5, -2.0), (-24.0, -6.5), (-25.8, 0.6), (-21.6, -1.0), (-17.9, -4.4)]
    def _spur(self, j):
        heim = self.HEIM[j]; S = []
        if j == 0: S += [(1183.3, (-38.4, -3.0)), (1189.6, (-29.2, -3.6)), (1190.3, (-29.1, -3.6)), (1191.6, (-28.0, -2.6))]
        elif j == 1: S += [(1183.3, (-38.0, -4.3)), (1189.6, (-28.9, -5.0)), (1190.6, (-24.6, -6.2)), (1192.18, (-22.95, -5.55)), (1192.6, (-22.4, -5.2)), (1193.9, (-20.95, -3.22)), (1194.4, (-20.61, -3.056)), (1196.0, (-20.61, -3.056)), (1199.0, (-20.61, -3.056))]   # Runde 14: bis auf 0,46 m an den Torschuetzen heran (vorher 0,9 m)
        elif j == 2: S += [(1183.3, heim), (1190.3, heim), (1191.28, (-25.55, -1.3)), (1192.2, (-25.0, -1.6))]
        elif j == 3: S += [(1183.3, heim), (1191.5, heim), (1193.0, (-20.75, -2.8)), (1193.6, (-20.2, -2.85)), (1199.0, (-20.2, -2.85))]
        else: S += [(1183.3, heim), (1193.2, heim), (1193.55, (-17.7, -3.9)), (1194.5, (-17.6, -3.9))]
        if j in (0, 2): S += [(1199.0, S[-1][1])]
        if j == 4: S += [(1199.0, S[-1][1])]
        return S
    def spieler(self, j, ta):
        c = self._zc.get(("sp", j))
        if c is None:
            S = self._spur(j); T = np.arange(1183.0, 1199.5, 0.05); X = np.interp(T, [s[0] for s in S], [s[1][0] for s in S]); Y = np.interp(T, [s[0] for s in S], [s[1][1] for s in S]); kern = np.hanning(9); kern /= kern.sum()
            X = np.convolve(np.pad(X, 4, mode="edge"), kern, "valid") + OFF[0]; Y = np.convolve(np.pad(Y, 4, mode="edge"), kern, "valid") + OFF[1]; L = np.concatenate([[0], np.cumsum(np.hypot(np.diff(X), np.diff(Y)))]); c = self._zc[("sp", j)] = (T, X, Y, L)
        T, X, Y, L = c; q = np.array((np.interp(ta, T, X), np.interp(ta, T, Y))); w = float(np.interp(ta, T, L)); v = np.array((np.interp(ta + 0.25, T, X), np.interp(ta + 0.25, T, Y))) - np.array((np.interp(ta - 0.25, T, X), np.interp(ta - 0.25, T, Y)))
        if np.linalg.norm(v) > 0.22: ziel = q + v
        else: B, _ = self.ball(ta); ziel = B if np.linalg.norm(B - q) > 0.3 else q + (1.0, 0.0)
        return q, w, ziel, float(np.linalg.norm(v)) / 0.5
    def fussball(self, g, ta, P):
        B, bz = self.ball(ta); D_ = (False, False, True, True, False)
        hug = sm(1193.9, 1194.4, ta)
        for j, deutsch in enumerate(D_):
            q, weg, ziel, v_ = self.spieler(j, ta); e = ziel - q; ang = math.atan2(e[1], e[0]) if np.linalg.norm(e) > 0.05 else 0.0
            if j in (1, 3) and hug > 0:                                                         # die Umarmung: der Brite (1) und der Torschuetze (3) drehen sich zueinander
                o = self.spieler(3 if j == 1 else 1, ta)[0]; ang = math.atan2(o[1] - q[1], o[0] - q[0])
            kw = dict(walk=round(weg / (2.2 if v_ > 1.8 else 1.45), 3), tempo="jog" if v_ > 1.8 else "walk") if v_ > 0.25 else dict(turn=0.0)
            if j == 0 and ta < 1189.9: kw["reach"] = (None, (0.16, -0.30, 1.08))                                                  # der Ball unterm Arm
            f = deut(2 + j, **kw) if deutsch else brit(**kw); d_ = f
            for tk, _, wer in self.KICK:                                                        # der Stoss: das Bein schwingt durch, die Arme weiten sich
                if wer != j: continue
                kk = sm(tk - 0.35, tk - 0.12, ta) * (1 - sm(tk + 0.22, tk + 0.50, ta)); stp = -0.85 + 1.9 * sm(tk - 0.14, tk + 0.10, ta)
                if j == 3: kk = sm(tk - 0.50, tk - 0.26, ta) * (1 - sm(tk + 0.26, tk + 0.56, ta)); stp = -1.05 * sm(tk - 0.50, tk - 0.22, ta) + 2.15 * sm(tk - 0.12, tk + 0.12, ta)   # Runde 14: der Torschuss holt deutlich aus (Bein ~0,2 s ganz hinten), Fusskontakt beim Abflug des Balls
                if kk > 0.004:
                    kw2 = dict(step=round(stp, 3), lean=round(-0.10 * sm(tk - 0.1, tk + 0.1, ta) + (0.08 * sm(tk - 0.45, tk - 0.25, ta) * (1 - sm(tk - 0.1, tk + 0.1, ta)) if j == 3 else 0.0), 3), arms=((0.35, 0.3), (0.45, 0.3)))
                    d_ = KL.blend(f, deut(2 + j, **kw2) if deutsch else brit(**kw2), kk)
            if j == 4 and 1193.1 < ta < 1195.0:                                                 # der Torwart streckt sich zu spaet
                le = sm(1193.3, 1193.6, ta) * (1 - sm(1194.2, 1194.8, ta)); d_ = f = brit(lean=round(0.35 * le, 3), reach=((0.25, 0.40 + 0.3 * le, 0.9 + 0.3 * le), (0.25, -0.20, 0.9)))
            if j in (1, 3) and hug > 0:                                                         # sie fallen sich in die Arme, wiegen sich
                # Runde 14 (Pruefer: standen 0,5 m auseinander, Haende vor der eigenen Brust): Abstand 0,46 m; linker Arm ueber die rechte Schulter des anderen,
                # rechter Arm unter dessen linkem Arm hindurch auf den Ruecken (beim anderen spiegelbildlich, die Arme kreuzen sich nicht); Brust an Brust ~10 cm Luft
                sw = 0.02 * math.sin(ta * 3.0) * hug; kw3 = dict(lean=0.06, nod=0.05, turn=0.35, reach=((0.50, 0.19, 1.55 + sw), (0.55, -0.27, 1.12 - sw)))
                fh = deut(2 + j, **kw3) if deutsch else brit(**kw3); d_ = KL.blend(f, fh, hug) if hug < 0.999 else fh
            M = I.place(*self.W(q[0], q[1]), ang); I.add(g, d_, M)
            if j == 0 and ta < 1189.9: hd = np.asarray(f.hands[1], float); c_ = (M @ np.append(hd + (0.0, 0.03, 0.06), 1.0))[:3]; g.sphere(tuple(c_), 0.11, (0.42, 0.26, 0.14), 0.0, 14, 9)
        if ta >= 1189.9: p = self.W(B[0], B[1], 0.11 + bz); g.sphere(p, 0.11, (0.42, 0.26, 0.14), 0.0, 14, 9)
        jub = sm(1193.75, 1194.3, ta)
        for j, (su, sv, deutsch) in enumerate(((-31.0, -11.4, True), (-29.6, -11.7, False), (-26.8, -11.3, True), (-23.9, -11.6, False), (-21.6, -11.3, True), (-19.4, -11.5, False), (-35.6, -1.2, True), (-35.3, -6.0, False), (-35.9, -3.5, False), (-15.6, -7.6, True))):   # Zuschauer am Rand: beim Tor Arme hoch, Muetzen geschwenkt
            jb = (0.35 + 0.65 * max(0.0, math.sin(ta * 4.2 + j * 1.9))) * jub + 0.25 * max(0.0, math.sin(ta * 1.1 + j * 1.9)) ** 4 * sm(1190.4, 1191.4, ta) * (1 - jub)
            jb = round(jb * 20) / 20; a_ = round(1.25 * jb, 2); b_ = round(0.2 + 2.1 * jb, 2); kw = dict(arms=((a_, b_), (round(a_ * (0.6 if j % 3 else 1.0), 2), b_)), turn=round(0.15 * math.sin(round(ta * 2) / 2 * 0.5 + j), 2))
            f = self.fig(("zu", j, a_, b_, kw["turn"]), lambda: deut(10 + j, **kw) if deutsch else brit(**kw))
            self.put(g, f, su + OFF[0], sv + OFF[1], math.pi / 2 if sv < -10.0 else (0.0 if su < -33.0 else -math.pi / 2))
        P["ball"] = self.W(-26.0 + OFF[0], -4.0 + OFF[1], 2.0); P["tor"] = self.W(-17.5 + OFF[0], -3.7 + OFF[1], 1.0)

    # ---- Runde 15 (Nutzer: Figuren flimmern, Muetze/Schultern): alle Figuren steckten in EINEM je Bild neu gebauten Weltnetz. Das war groesser als 60 m und
    # bekam deshalb das ortsfeste Bodenkorn (Ziegelbaender auf Muetzen und Schultern, Putzflecken auf Ruecken) – und das feine Gewebemuster lag in
    # Weltkoordinaten, also glitt es ueber jede bewegte Figur. Jetzt: jede Figur wird mit ihrer eigenen Matrix gezeichnet (Muster haftet an der Figur);
    # nur fuer die Schattenkarte wird alles wie bisher zu einem Netz zusammengebacken.
    def akt_lokal(self, ta, lupe_brit=False):
        rec = []; I.add = lambda g, sub, M=None: (rec.append((sub, M)) or g) if (g is getattr(self, "_top", None) and M is not None) else _ADD(g, sub, M)
        try: g, P = self.akt(ta, lupe_brit)
        finally: I.add = _ADD; self._top = None
        return g, P, rec
    def _figmeshes(self, fig, slot):
        R = self.R; fest = getattr(self, "_fmf", None)
        if fest is None: fest = self._fmf = {}
        alt = getattr(self, "_fmt", {}).pop(slot, [])
        for m in alt: self._frei(m)
        neu = []; out = []; bleib = {id(v) for v in self.fc.values()}
        for sub, M in fig:
            k = id(sub)
            if k in bleib:
                e = fest.get(k)
                if e is None or e[0] is not sub: e = fest[k] = (sub, R.mesh(sub)); R._korn.discard(id(e[1][0]))
                m = e[1]
            else: m = R.mesh(sub); R._korn.discard(id(m[0])); neu.append(m)
            out.append((m, M))
        if not hasattr(self, "_fmt"): self._fmt = {}
        self._fmt[slot] = neu; return out
    def _frei(self, m):
        R = self.R; sv = R._svao.pop(id(m[0]), None)
        if sv is not None: sv.release()
        vbo = R._vbo.pop(id(m[0]), None); R._korn.discard(id(m[0])); m[0].release()
        if vbo is not None: vbo.release()

    # ---- ein Durchgang: Welt zeichnen -> Bild (ohne Schrift)
    def licht(self):
        self.R.env = dict(sunDir=SONNE, sunCol=(1.50, 1.14, 0.82), skyCol=(0.54, 0.64, 0.86), gndCol=(0.47, 0.48, 0.53), fogCol=(0.88, 0.89, 0.93), zenith=(0.26, 0.46, 0.86), stars=0.0, wolken=0.0); self.R.lights = []
    def welt(self, ta, cam, schrift=False, lupe_brit=False, slot="a"):
        R = self.R; G = self.G; self.licht(); g, P, fig = self.akt_lokal(ta, lupe_brit); fest = [G.m_band, G.m_feld, G.m_ausbau, G.m_feld2] + ([self.m_grab, self.m_volk, self.m_extra, self.m_foto, self.m_platz] if ta >= T_VOLK else [])
        dyn = self._mesh("akt" + slot, g) if len(g.p) else None; R._korn.discard(id(dyn[0])) if dyn is not None else None
        sg = Geo(); sg.p, sg.n, sg.c, sg.e = list(g.p), list(g.n), list(g.c), list(g.e)
        for sub, M in fig: _ADD(sg, sub, M)
        sch = self._mesh("schatten" + slot, sg) if len(sg.p) else None; fm = self._figmeshes(fig, slot)
        rad = float(np.clip(2.6 * cam.dist, 22.0, 300.0)); R.sonne(fest + ([sch] if sch is not None else []), center=cam.target, radius=rad, soft=0.5 if rad > 100 else 0.16 + 0.34 * ramp(rad, 30.0, 100.0))
        R.shadow(None); R.begin(cam, fog=0.9 / max(cam.dist * 9.0, 300.0)); e = np.array(cam.eye, float); D = 0.8 * cam.far; p = e + np.array(SONNE) * D
        for rad_, al, em in [(900.0 * 0.945 ** q, 0.011 + 0.0011 * q, 1.0 + 0.02 * q) for q in range(44)] + [(70.0, 1.0, 3.4)]:
            R.draw(G.m_sonne, I.place(p[0], p[1], p[2], 0.0, rad_ * D / 6000.0), alpha=al, emis=em, lit=0.0, depth_write=False)
        R.draw(G.m_um); R.draw(self.F.m_ort, tint=(0.80, 0.84, 0.90, 0.35)); R.draw(self.F.m_baum)
        for m in fest: R.draw(m)
        if dyn is not None: R.draw(dyn)
        for m, M in fm: R.draw(m, M)                                                              # Runde 15: jede bewegte Figur im EIGENEN Raum (Gewebemuster wandert mit)
        if ta >= T_VOLK: R.draw(self.m_spur, alpha=SPUR_A, depth_write=False)                     # Runde 14: festgetretene Spuren des Bolzplatzes, halbdurchsichtig (Rand weich)
        if schrift: R.draw(self.m_schrift)
        a = 0.75 * (1.0 - float(np.clip((cam.dist - 45.0) / 90.0, 0.0, 1.0)))
        if a > 0.01: R.line(G.l_draht, (0.24, 0.23, 0.25), 0.03, a, emis=1.0, meters=True, depth=True)
        for i, (u, v) in enumerate(self._rauchorte):                                           # duenner Rauch aus drei Unterstaenden hinter der deutschen Linie, steigt fast senkrecht (windstill, Frost)
            z0 = float(G.z(u, v)) if ("r", i) not in self._zc else self._zc[("r", i)]; self._zc[("r", i)] = z0
            for j in range(9):
                q = (ta * 0.055 + j / 9.0 + 0.37 * i) % 1.0; R.draw(self.m_hauch, I.place(self.x0 + u + 1.6 * q * q + 0.25 * math.sin(ta * 0.3 + j * 2.1) * q, self.y0 + v + 0.5 * q, z0 + 0.4 + 11.0 * q, 0.0, 0.30 + 1.5 * q), alpha=0.20 * min(1.0, q * 7) * (1 - q) ** 1.2, lit=0.0, emis=0.82, depth_write=False)
        gx, gy, gz = self.glut if ta >= T_VOLK else (0.0, 0.0, -999.0); fl = 1.0 + 0.10 * math.sin(ta * 2.3) + 0.05 * math.sin(ta * 5.1)                  # Glut im Kohlebecken, Rauchfaden
        R.draw(self.m_glut, I.place(gx, gy, gz, 0.0, 1.0) @ I.sc(0.17, 0.17, 0.05), emis=1.4 * fl, lit=0.0); R.draw(self.m_glut, I.place(gx, gy, gz + 0.06, 0.0, 0.30), emis=1.0, lit=0.0, alpha=0.10 * fl, depth_write=False)
        for j in range(7):
            q = (ta * 0.12 + j / 7.0) % 1.0; R.draw(self.m_hauch, I.place(gx + 0.6 * q * q, gy + 0.2 * q, gz + 0.1 + 3.2 * q, 0.0, 0.08 + 0.45 * q), alpha=0.16 * min(1.0, q * 6) * (1 - q), lit=0.0, emis=0.7, depth_write=False)
        if cam.dist < 25.0:                                                                    # Atem in der Kaelte bei den Sprechenden
            for i, key in enumerate(("wil", "dt", "bf", "lt", "tausch", "friseur", "pfarrer")):
                if key not in P: continue
                x, y, z = P[key]; q = (ta * 0.33 + 0.41 * i) % 1.0
                if q < 0.6: q /= 0.6; R.draw(self.m_hauch, I.place(x + 0.05 * math.sin(i * 2.0), y - 0.12 - 0.16 * q, z - 0.30 + 0.10 * q, 0.0, 0.04 + 0.11 * q), alpha=0.16 * min(1.0, q * 5) * (1 - q) ** 1.3, lit=0.0, emis=0.9, depth_write=False)
        return P
    def bild(self, ta, cam):
        """Nur die Welt (ohne Schrift, ohne Blende) – fuer q_messines, das aus diesem Bild weiter hinauf fliegt."""
        self.welt(ta, cam, slot="q"); return self.R.end(None, bloom=0.42, thr=1.0, vig=0.30, fade=1.0)
    def lupenbild(self, ta, cam, schrift=False, lupe_brit=False):
        self.welt(ta, cam, schrift, lupe_brit, slot="l"); li = Image.fromarray(self.R.end(None, bloom=0.30, thr=1.0, vig=0.0, fade=1.0)); w, h = li.size; return li.crop(((w - h) // 2, 0, (w + h) // 2, h))

    # ---- Bild
    def frame(self, t):
        ta = t + A0; lup = None
        if 1106.9 < ta < 1111.45:
            v = CV + 6.0; ub = float(self.G.ub(v)); p = (self.x0 + ub + 1.6, self.y0 + v, self.z(ub + 2.6, v) + 1.25); lup = (self.lupenbild(ta, drei.Cam(p, 8.5, 258.0, 5.0, 28.0), lupe_brit=True), None, "THE BRITISH LINE", "190 M ACROSS THE FIELD", auf(ta, 1107.0, 1111.4, 0.5), drei.TEXT, (1665, 330), 172)
        if 1127.2 < ta < 1131.7:
            lup = (self.lupenbild(ta, drei.Cam(self.kreuzpunkt, 2.3, -6.0, 3.0, 24.0), True), self.kreuzpunkt, "“FÜR VATERLAND UND FREIHEIT”", "FOR FATHERLAND AND FREEDOM", auf(ta, 1127.3, 1131.6, 0.5), drei.AMBER, (1540, 330), 215)
        if 1156.2 < ta < 1163.05:
            kp = self.W(BX + 0.80 * 0.55, BY, 1.20); zu = sm(1159.9, 1160.6, ta)
            lc = drei.Cam((kp[0], kp[1], kp[2] - 0.10 * zu), 2.7, 8.0, 4.0, 24.0); lup = (self.lupenbild(ta, lc), kp, "WIRE CUTTERS" if ta < 1160.2 else "TWO BUTTONS EACH", "TWO BUTTONS OFF THE LIEUTENANT'S COAT" if ta < 1160.2 else "A SWAP", auf(ta, 1156.3, 1163.0, 0.5), drei.AMBER, (1540, 330), 215)
        cam = self.kam(ta); P = self.welt(ta, cam); im = self.R.end(None, bloom=0.42, thr=1.0, vig=0.30, fade=1.0)
        o = Overlay(cam); self.schrift(o, ta, cam, P, lup)
        a = auf(ta, 1163.7, 1168.7, 0.5); KG.lupe(o, self.gh, (1560, 320), 190, col=drei.RED, titel="GHELUVELT · LATE OCTOBER", unter="A GREY CAP IN THE FOG", seite="l", ein=a) if a > 0.004 else None
        im = p_karte(im, auf(ta, 1102.0, 1106.7, 0.5), ta)                                                  # Runde 17: Abschnittskarte – wir in St. Yvon, Wenzl vor Messines, ≈ 3 km (statt lageplan.nah)      # die gemeinsame Nahkarte oben rechts, solange die Totale steht (danach braucht die Lupe den Platz)
        if o.used:
            b = Image.fromarray(im).convert("RGBA"); ov = o.im if o.im.size == b.size else o.im.resize(b.size, Image.LANCZOS); b.alpha_composite(ov); im = np.asarray(b.convert("RGB"))
        f = ramp(ta, A0 + 0.05, A0 + 0.75) if self.EINBLENDEN else 1.0                       # Runde 12: keine Abblende am Ende mehr – q_messines fliegt aus diesem Bild weiter hinauf
        if f < 0.999: im = (im.astype(np.float32) * f + 0.5).astype(np.uint8)
        w = ease(ramp(ta, self.N_UEBER[0], self.N_UEBER[1]))                                        # Runde 12 (Abstimmung mit m/n): n_begegnung endet mit dem Zeitraffer in die Daemmerung;
        if not self.EINBLENDEN and w < 0.999:                                                     # hier wird sein letztes Bild weich in den Morgen uebergeblendet (statt Aufblende aus Schwarz)
            nb = self.n_bild()
            if nb is not None and nb.shape == im.shape: im = (nb.astype(np.float32) * (1 - w) + im.astype(np.float32) * w + 0.5).astype(np.uint8)
        k = self.dunst_k(ta)                                                                                       # Runde 16: Ueberblendung unter hellem Morgendunst – nie zwei Orte zugleich
        if k > 0.002:
            from n_begegnung import dunst; im = dunst(im, k)
        return im
    def dunst_k(self, ta):
        """Runde 16 (Nutzer: beim Uebergang n -> p sah man kurz zwei Orte uebereinander): n endet im Dunst (0,5); hier dichter (bis 0,74 um 1102,25), waehrend
        n in p uebergeblendet wird, dann klart es bis 1103,6 auf. Am ersten Bild 0 (das n-Bild bringt seinen Dunst schon mit) -> kein Sprung."""
        return 0.74 * ease(ramp(ta, 1101.5, 1102.2)) * (1.0 - ease(ramp(ta, 1102.35, 1103.6)))
    N_UEBER = (1101.5, 1103.0)
    def n_bild(self):
        """Letztes Bild von n_begegnung (Filmzeit 1143,46 = r16-Zeit von n nach den Einschueben 4 s + 38 s), einmal ueber fremd.py geholt und gemerkt; danach n wieder freigeben und den eigenen GL-Kontext aktuell machen."""
        if getattr(self, "_nb", None) is None:
            import fremd; Fr = fremd.Fremd(max_n=1)
            try: self._nb = Fr.bild("n_begegnung", 1143.46).copy()                                            # Runde 16: n ist 34 s laenger (Ton auseinandergezogen), A0 941,2, DUR 198,3
            finally: Fr.frei("n_begegnung"); self.R.ctx.__enter__()
        return self._nb

    def schrift(self, o, ta, cam, P, lup):
        if lup is not None and lup[4] > 0.004:
            an = cam.px(lup[1]) if lup[1] is not None else None; kw = dict(anker=(an[0], an[1])) if an is not None else {}
            KG.lupe(o, lup[0], lup[6], lup[7], titel=lup[2], unter=lup[3], seite="l", ein=lup[4], col=lup[5], **kw)
        # Runde 12 (Nutzer 5:29): das Datum gross und mittig, wie der grosse Zeitstempel sonst
        a = auf(ta, 1105.7, 1111.0, 0.6)
        if a > 0.004:
            o.plate((960 - 400, 62, 960 + 400, 222), 0.80 * a); o.text((960, 76), "25 DECEMBER 1914", "Inter-Bold.otf", 66, drei.AMBER, a, "m", 3.0, shadow=False)
            o.text((960, 166), "CHRISTMAS MORNING", "Inter-Medium.otf", 30, drei.TEXT, a, "m", 6.0, shadow=False)
        KG.tafel(o, "ST. YVON", "NO MAN'S LAND · 3 KM SOUTH OF MESSINES", auf(ta, 1102.4, 1111.0, 0.5))
        KG.tafel(o, "THE DEAD OF 19 DECEMBER", "LYING BETWEEN THE LINES SINCE THE ATTACK", auf(ta, 1112.3, 1123.2, 0.5))
        if "trage1" in P:
            KG.schild(o, P["trage1"], "SOMERSET LIGHT INFANTRY", auf(ta, 1115.8, 1119.3, 0.4), dx=-250, dy=-90, size=26, sub="HAMPSHIRE REGIMENT"); KG.schild(o, P["trage0"], "SAXONS", auf(ta, 1117.3, 1119.3, 0.4), dx=60, dy=-80, size=26)
        if "pfarrer" in P: KG.schild(o, P["pfarrer"], "A CHAPLAIN READS", auf(ta, 1120.2, 1123.3, 0.4), dx=60, dy=-80, size=24, sub="ONE SERVICE FOR BOTH SIDES")
        if "wil" in P:
            KG.schild(o, P["wil"], "HENRY WILLIAMSON", auf(ta, 1124.1, 1131.2, 0.4), dx=-330, dy=-70, size=28, sub="LONDON RIFLE BRIGADE · AGE 19")
            blase.zeichne(o, cam, P["wil"], "p_gott_brit", auf(ta, 1134.2, 1139.8, 0.4), seite="l", gross=1.5); blase.zeichne(o, cam, P["dt"], "p_gott_dt", auf(ta, 1140.5, 1143.5, 0.4), seite="r", gross=1.5)
            blase.zeichne(o, cam, P["dt"], "p_tanne", auf(ta, 1145.0, 1149.2, 0.4), seite="r", gross=1.5)
        KG.tafel(o, "TOLD MANY YEARS LATER", "HENRY WILLIAMSON'S RECOLLECTION", auf(ta, 1132.1, 1149.3, 0.5))
        if "bf" in P: KG.schild(o, P["bf"], "BRUCE BAIRNSFATHER", auf(ta, 1150.8, 1155.9, 0.4), dx=-360, dy=-60, size=28, sub="ROYAL WARWICKSHIRE REGIMENT")
        if "tausch" in P: KG.schild(o, P["tausch"], "CAPS SWAPPED", auf(ta, 1170.2, 1172.8, 0.4), dx=-230, dy=-70, size=26)
        if "friseur" in P: KG.schild(o, P["friseur"], "MACHINE-GUNNER", auf(ta, 1177.0, 1183.0, 0.4), dx=-320, dy=-50, size=26, sub="A BARBER BEFORE THE WAR")
        KG.tafel(o, "KURT ZEHMISCH · DIARY", "134TH SAXON INFANTRY · 25 DECEMBER 1914", auf(ta, 1183.9, 1195.6, 0.5))
        b = auf(ta, 1152.0, 1161.0, 0.6) * (1.0 - float(np.clip((cam.dist - 14.0) / 10.0, 0.0, 1.0)))   # das Lied im Hintergrund: Noten ueber den Saengern
        if b > 0.01 and hasattr(self, "saenger"):
            for i, p in enumerate(self.saenger):
                u = ((ta * 0.42 + 0.37 * i) % 1.0); q = cam.px((p[0], p[1], p[2] + 0.30 + 0.5 * u))
                if q is not None and 0 < q[0] < 1920 and 0 < q[1] < 1080: note(o, (q[0] + 10 * math.sin(4.0 * u + i), q[1]), 0.8 * b * min(1.0, u * 5) * (1 - u) ** 1.2, 0.6)


if __name__ == "__main__":
    drei.run(Szene())
