"""m_heiligabend · Filmzeit 777,2–941,2 s (164,0 s) · 23. Dezember in Messines, Heiligabend bei St. Yvon: Zehmisch, sein Befehl, der Pfiff, die Entscheidung.

RUNDE 12 (Rueckmeldung Teil 3, 0:00–3:04): ab 846,3 s KEIN Schnitt mehr. 846,3–858,5 `s_lang1`: eine Fahrt von den Toten zurueck ueber den Graben,
ZEITRAFFER 850–855,6 (Uhr-Zeichen; vier Schanzer und zwei Eimertraeger schaffen sichtbar Schlamm hinaus, der Gabentisch erscheint), hinab ins Schnittbild
(die Schnitt-Nahebene schaltet nur, wenn sich dadurch nur ein Streifen am unteren Bildrand aendert: n_begegnung.schnitt_cam). 858,5–877 `s_bucht` wie bisher.
877,0–941,2 `s_lang`: EINE Fahrt (n_begegnung.lang_keys, laeuft in n_begegnung weiter): Schnittbild -> hinauf ueber beide Graeben -> die Toten und der
Kalender -> zurueck in die Bucht (Befehl/Tagebuch, Moeckel steigt auf den Auftritt, pfeift und ruft hinueber, Entscheidung) -> hinaus, Moeckel und Huss
ueber die Brustwehr. Der britische Graben (frueher Gegenschnitte) antwortet in einer LUPE oben links. Licht/Reif/Schatten/Gefallene/Kleinkram und die
Bewegungen von Moeckel und Huss teilt m mit n (st_yvon.py, n_begegnung.Buehne/Leute), damit die Grenze 941,2 nicht sichtbar ist.
Karten: 781–787 Frontabschnitt mit dem Weg aus der Linie den Laufgraben hinauf nach Messines; 797,4–800 derselbe Abschnitt, Punkt im Dorf.
Annahmen Runde 12: Pfiff und Ruf jetzt aus Zehmischs Bucht (vorher Nachbarbucht 752; der Ort ist nicht belegt); Moeckel pfeift UND ruft (Quelle nennt ihn
als Rufer); Schanzer/Eimertraeger im Zeitraffer (Graben „in zwei Tagen gegraben“, Zahl der Maenner frei); die Gefallenen schlaff und verschneit
(st_yvon.tot); 777–780 seit Runde 15 die Gefallenen aus l_stimmen (tote.tot, L_ANGRIFF).

RUNDE 15 (Rueckmeldung Teil 3, Runde 14):
  * 777,2–780,1 (0:00): m beginnt im SCHLUSSBILD von l_stimmen (dessen Kamera, Licht, Dunst, Regen, Besatzung im Anschlag) mit DENSELBEN Gefallenen
    (tote.tot, Ort/Winkel aus l_stimmen.angriff, einmal ausgelesen -> L_ANGRIFF) und schwenkt ruhig ~30 Grad nach links aufs Feld (vorher: anderes
    Bild, andere, steifere Figuren an anderen Orten).
  * 1:02 Zehmisch im Laengsschnitt: der dunkle, schmierige Hof an der Grabenwand um die Figuren war die Umgebungsverdeckung (Radius 0,9 m) – in der
    Bucht jetzt wie ab 846,8 (Radius 0,3, Staerke 0,7).
  * 846,3–857,3 NEU (Nutzer 1:14–1:21 „lauter Fehler, komplett neu“; sein Vorschlag): die Toten von Norden den Streifen entlang -> ruhig hinauf zum
    Suedhimmel -> ZEITRAFFER 851,4–856,2: zwei Tage, die Sonne geht zweimal im Suedosten auf und im Suedwesten unter (Stand fuer 50,75 Grad Nord,
    23. 12.: hoechstens 16 Grad), Wolken ziehen, Uhr-Zeichen, Tafel „A NEW TRENCH“ -> Blende ins Schnittbild der Bucht. ANNAHMEN: die zwei Tage
    teils bewoelkt (Quelle: am 23. leichter Schnee, am 24. Frost/klar) – die Sonne scheint stilisiert zwischen den Wolken; die Graeber sind im
    Himmelsbild nicht zu sehen (die Tafel nennt den neuen Graben). Vorher: Fahrt ueber die Graeben mit Schanzern (Ueberschneidungen, Schnittflaechen im Bild).
  * 913,6–917,6 (2:18): Moeckel steigt herab / Huss rueckt auf – kurze Schritte jetzt als natuerlicher Gang anteilig mit dem Stand gemischt, jeder
    Fuss auf seinem Boden (Auftritt oder Sohle); vorher gestauchter Gang mit tiefen Knien, kreuzenden Beinen und Schweben ueber der Stufe.

RUNDE 16 (Gesamtdurchsicht Runde 15, Video 15:12 = Film 912):
  * Lampenschatten statt AO-Hof (s_lang 879,5–939,5, Funktion lampenschatten): seit Runde 15 fehlten mit dem AO-Hof alle Schatten an der Wand,
    die Figuren wirkten aufgeklebt. Jetzt wirft die Laterne (Licht 0, ihr wahrer Ort) weiche Schatten der Figuren und des Gabentischs auf Wand,
    Auftritt und Sohle (drei: Renderer.shadow + neue Schalter sh_aus/sh_amb, ohne Innenlicht; auf Boden/Wand nimmt der Schatten auch 45 % des
    Himmelslichts = Verdeckung nahe der Figur). AO bleibt wie in Runde 15 (Radius 0,3) – keine Wandschmierer. Ein-/Ausblenden, waehrend die Kamera
    oben ist bzw. bevor sie der Kletterei folgt; n_begegnung bleibt ohne Lampenschatten (an 941,2 springt nichts). ANNAHME: eine Laterne an der
    Brustwehr ist die einzige schattenwerfende Lichtquelle (Tischkerzen ohne Schatten).
  * Moeckel 913,6–917,6 (moe_weg): statt vier Trippelschritten ueber 4 s dreht er sich auf dem Auftritt mit zwei kleinen Tritten um (913,6–914,5),
    geht in zwei echten Schritten hinab zu seinem Platz (914,5–916,1, Doppelschritt 0,92 m) und steht dann; die Arme pendeln (schritt_arme).

RUNDE 17 (Rueckmeldung Runde 16, Teil 3):
  * 0:06 (Film ~783, Marsch nach Messines): Flimmern der kahlen Baeume (Zweige 5–10 cm, ab ~70 m kleiner als ein Bildpunkt) und der verkohlten
    Sparren der Ruinen. Jetzt: Baeume weiter als 70 m vom (festen) Kamerastandort der Einstellung als Fernbaum (kraeftiger Stamm, vier dicke Aeste,
    weiche durchscheinende Krone = die Masse der Zweige im Dunst; baum_lod, nur in m), dazu dichterer Schneedunst (fog 0,0026 statt ~0,0011).
    messines.py unveraendert. Flimmerkarte 783: > 12 Graustufen 2,24 % -> 1,45 % (Rest: Schneeflocken, Figurenkanten).
  * 1:08–1:09 (Film ~846): KEINE Ueberblendung mehr zwischen zwei Orten. Aus dem Schnittbild faehrt die Kamera (ab 846,4) ueber die Brustwehr
    hinaus zur Mitte, ueber die Toten (849,6), hebt den Blick gleichmaessig zum Himmel im Westsuedwesten (850,2–854,2; Zeitraffer 851,4–856,2:
    die Sonne geht zweimal im SUEDWESTEN unter; der Aufgang im Suedosten liegt jetzt hinter der Kamera, nur das Licht zeigt ihn – vorher Blick
    nach Sueden mit beiden), und 1:18 (Film ~855–856) faehrt sie ohne Blende hinab ueber den Graben zu Zehmisch ins Schnittbild (854,8–859,8,
    L1_ENDE). Bei 846,3 bleibt eine Ueberblendung zwischen zwei Bildquellen mit GLEICHER, stehender Kamera (s_bucht -> lang_welt), bei 859,8
    ebenso (Zeitraffer-Licht -> Nacht, 0,5 s). Drehrate analytisch <= 6,5 Grad/s (Spitze 856,4), sonst 4–5.

ZEITLEISTE (Sprecherdatei v2, Satzanfaenge an pausen.json gemessen; srt + 1,6 s). Alle Zeiten = Filmsekunden.
  777,2–780,1  „they're dead, stay where they fell“ (Rest des Vorsatzes, faellt in diese Szene): Anschluss an l_stimmen – dessen Schlusskamera, Licht und Regen
               (19.12., Feld vor dem deutschen Draht, y = 772), die Gefallenen liegen still; weiche Blende 779,65–780,55
  780,1–787,1  „the day before Christmas Eve · in light snow Wenzl's regiment is relieved · and climbs back up to Messines“: Abloesung steigt im Schnee zum Dorf, Wenzl in der Reihe
  787,1–800,2  „in the ruins of the old monastery · a Christmas tree · parcels and beer from Munich · Silent Night · we'll leave him up there · in three days …“:
               Klosterhof mit Lichterbaum, Pakete, Bierfaesser, Maenner im Halbkreis, Noten; Fahrt zu Wenzl; Rueckzug nach oben
  800,2–810,4  „Christmas Eve, half past six · British headquarters sends one more warning · the Germans might attack over Christmas“: Karte St-Omer -> Front, Meldung
  810,4–816,5  „at St. Yvon, where the attack came five days ago · held by Saxons“: nahe Karte Messines -> St. Yvon (Weg 2,5 km), Angriff 19.12., Sachsen
  816,5–819,4  „their company is led by the man we'll stay with now“: aus der Karte in die sternklare Frostnacht, beide Linien im Profil, Fahrt zur deutschen Seite
  819,4–846,3  „Kurt Zehmisch · 24 · a lieutenant · teacher of English and French · … · he keeps a diary · little notebooks · hour by hour“: Laengsschnitt durch seine Bucht
  846,3–851,0  „the English dead from the 19th are still lying in front of his wire“: Kran ueber Brustwehr und Draht
  851,0–856,6  „his old trench has sunk into the mud … digging a new one“: von oben – alter Graben voll Schlamm, neuer Graben, Schanzende
  856,6–879,3  „they move in · a table of gifts · nuts, apples, gingerbread, stollen · Zehmisch says a few words · gives an order · writes it down“ + der Befehl im Wortlaut
  879,3–881,2  „nobody asked him“: kurze Uebersicht Niemandsland im Mondlicht (beide Graeben benannt)
  881,2–883,9  „not a single carol has been sung yet“: nah am deutschen Auftritt, Posten lauschen, Blase Note durchgestrichen
  883,9–886,6  „nobody on the other side knows“: Gegenschuss britischer Graben, drei Briten an der Brustwehr, grosses Fragezeichen
  886,6–892,8  „five days after an attack … every reason for revenge“: Kran ueber den Gefallenen, Kalender 19.–24.12.
  892,8–898,3  „in writing as an order · he orders the opposite“: Laengsschnitt, Zehmisch schreibt; Tafeln ARMY ORDER „TAKE REVENGE“ / HIS DIARY „NOT A SHOT“
  898,3–902,5  „one of his men whistles across on two fingers“: nah, der Pfeifer am Auftritt, Schallboegen
  902,5–905,4  „somebody whistles back“: Gegenschuss britischer Graben, Schallboegen khaki
  905,4–913,2  „Moeckel, lived in England · he and Zehmisch call across in English“: nah, Moeckel und Zehmisch am Auftritt, Rufe, Atemhauch
  913,2–914,6  „and they get an answer“: Gegenschuss, britischer Ruf
  914,6–941,2  „Moeckel and Huss want to go out · he can say no · if he lets them go … · if he holds them back … · they go“ (940,3): Laengsschnitt, zwei Wege als Tafeln;
               940,3 steigen die beiden auf den Auftritt; 0,4 s Abblende (Uebergabe an n_begegnung: sie kriechen durch den eigenen Draht)

ANNAHMEN (historisch korrekt geht vor Bildwunsch):
  * Der Graben bei St. Yvon ist ein Abschnitt des Messines-Modells (y = 764, weit von Wenzls Bucht): gleiche Bauart, kein eigenes Gelaende von St. Yvon.
  * 24.12.: klare Frostnacht mit Sternen (belegt: am 24. setzte starker Frost ein); 23.12.: leichter Schnee (Sprechertext / Wenzl).
  * Der alte, versunkene Graben liegt im Bild 9 m HINTER dem neuen (Lage nicht belegt). Gabentisch: Brett auf Kisten auf dem Auftritt (Form nicht belegt).
  * Zehmisch: Leutnant, Saechs. Inf.-Regt. 134 (belegt); Aussehen frei, ohne Gesicht wie alle. Fernglas vor der Brust als Kennzeichen.
  * Wortlaut der britischen Warnung nach Brown/Seaton („It is thought possible that the enemy may be contemplating an attack during Xmas or New Year.
    Special vigilance will be maintained …“) – bitte gegenpruefen. St-Omer als Sitz des GHQ (belegt).
  * Der Befehl steht als Zitat in den Worten des Sprechers (englisch); die Worte blenden gleichmaessig ueber 871,6–878,8 ein (keine Wortzeiten fuer diesen Abschnitt).
  * Keine Kerzen/Baeumchen auf der Brustwehr bis 914 s: der Sprecher sagt, es sei noch kein Lied gesungen; wann bei St. Yvon Lichter aufgestellt wurden, ist hier nicht belegt.
  * „ARMY ORDER · TAKE REVENGE“ greift die Tafel aus g_befehl auf. Moeckel/Huss: nur die Namen sind belegt, Aussehen frei.
"""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, innen as I, messines as MS, blase, k_linie as KL, n_begegnung as NB, st_yvon as SY, mocap
from drei import Cam, Overlay, Geo, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
K = KG.Karte1914; ll = KL.ll; auf = KL.auf; sm = KL.sm; schild = KL.schild
YZ = 764.0                                                   # Zehmischs Bucht (nicht versetzte Bucht des Modells, 761,8–766,2)
NFG = dict(coat=(0.355, 0.383, 0.322), legs=(0.305, 0.33, 0.277))           # Feldgrau fuer die Nacht leicht ins Gruene ausgeglichen (unter kuehlem Mondlicht liest es sonst blau)
YB = 752.0                                                   # Nachbarbucht: hier stehen der Pfeifer, Moeckel und Zehmisch am Auftritt
V = 0.95                                                     # Schritt der Abloesung (m/s)
SCHNITT = ((780.1, 0.45), (787.1, 0.5), (800.2, 0.5), (819.4, 0.5), (846.3, 0.5))                                 # Runde 12: ab 846,3 keine Schnitte mehr (s_rest: s_lang1 -> s_bucht -> s_lang -> n_begegnung)
PAPIER = (236, 228, 202); TINTE = (30, 27, 26)
BEFEHL = (("Today,", "on", "Christmas", "Eve"), ("and", "over", "the", "holidays,"), ("not", "a", "shot", "will", "be", "fired"), ("from", "our", "side"), ("if", "it", "can", "be", "avoided."))

def kleiner_schritt(u, zyk, steh, s):
    """mocap-Gang fuer kurze Schritte: statt die Fussorte zu stauchen (tiefe Knie, kreuzende Beine) den natuerlichen Gang anteilig mit dem Stand mischen."""
    nat = mocap.weg("gehen", s); w = 1.0 - min(1.0, zyk / nat); P = mocap.pose("gehen", u, s, weg=nat if zyk < nat else zyk)
    return NB.pmisch(P, NB._stand(s), 1.0 - (1.0 - w) * (1.0 - steh))
def schritt_arme(u, zyk, steh, s, arm=0.8):
    """Runde 16 (Moeckel „geht steif“): Beine wie kleiner_schritt, die Arme pendeln aber fast wie beim natuerlichen Gang (Anteil arm), nicht
    mit dem Stand heruntergemischt; nur das weiche Anfahren/Anhalten (steh) nimmt das Pendeln zurueck."""
    P = dict(kleiner_schritt(u, zyk, steh, s)); nat = mocap.weg("gehen", s); A = NB.pmisch(mocap.pose("gehen", u, s, weg=nat), NB._stand(s), 1.0 - arm * (1.0 - steh))
    P["ob"], P["un"] = A["ob"], A["un"]; return P
def figp_boden(u, zyk, steh, off=(0.0, 0.0), arme=False, **kw):
    """kleiner_schritt mit Fuss-Hoehen je Fuss (off = Bodenhoehe unter dem Fuss ueber der Figurhoehe, z. B. Auftritt 0,5 m). arme: Arme pendeln (schritt_arme)."""
    s = kw.get("h", 1.75) / 1.75; P = schritt_arme(u, zyk, steh, s) if arme else kleiner_schritt(u, zyk, steh, s); P = dict(P); P["fuss"] = [np.asarray(f, float) + (0.0, 0.0, o_) for f, o_ in zip(P["fuss"], off)]
    return NB.fig(pose=P, **kw)
def _l_angriff():
    """Die 46 Briten des Angriffs vom 19. 12. aus l_stimmen (xe, y, te, v, dy, reicht) – einmal aus l_stimmen.Szene().angriff ausgelesen (Runde 15),
    damit die Gefallenen am Anfang von m genau dort liegen, wo sie in l gefallen sind (l_stimmen.py wird nicht geaendert; aendert sich dort die
    Zufallsfolge, bitte neu auslesen)."""
    return L_ANGRIFF
L_ANGRIFF = [(-802.4782, 784.2641, 775.2000, 3.5111, -0.0341, True), (-802.2359, 762.2401, 775.4200, 3.7792, -0.0546, True), (-802.9462, 777.7354, 775.6400, 3.3921, -0.0969, True),
             (-802.4871, 780.7000, 775.8600, 3.0930, 0.0014, True), (-802.7280, 785.8773, 776.0800, 3.4518, -0.1548, True), (-825.0163, 757.5126, 773.2056, 3.5729, -0.0042, False),
             (-818.0013, 765.7310, 774.4320, 3.1941, -0.1370, False), (-814.2309, 786.3990, 773.4090, 3.5119, 0.0291, False), (-817.3901, 779.6881, 773.3875, 3.6876, 0.1375, False),
             (-814.8230, 768.2795, 773.7744, 3.6059, 0.0770, False), (-807.2325, 757.8519, 773.4655, 3.0073, 0.1834, False), (-819.8363, 766.4522, 774.9484, 3.7415, -0.1792, False),
             (-817.7999, 758.1333, 774.4038, 3.3653, 0.0022, False), (-829.5924, 768.0364, 774.3306, 3.0671, -0.1357, False), (-817.1760, 784.8705, 775.8062, 3.2556, -0.0207, False),
             (-815.2914, 765.0494, 774.6423, 3.1055, -0.2028, False), (-814.2378, 788.6030, 773.2403, 3.3736, -0.2482, False), (-811.1793, 774.4409, 773.9419, 3.6101, 0.0170, False),
             (-809.7596, 772.0310, 773.3817, 3.4016, 0.0022, False), (-814.4971, 772.9788, 776.0679, 3.2921, 0.0213, False), (-831.9923, 762.6337, 775.0484, 3.5597, -0.2042, False),
             (-818.9448, 779.9215, 774.1864, 3.1013, 0.0217, False), (-827.7681, 775.2692, 773.3940, 3.4466, -0.1361, False), (-808.3596, 763.3056, 776.3091, 3.0201, -0.0568, False),
             (-816.6369, 759.9217, 773.7431, 3.7818, -0.0480, False), (-818.0451, 781.5931, 774.4196, 3.3306, -0.0377, False), (-816.1766, 770.6083, 774.0253, 3.2579, -0.2314, False),
             (-824.2167, 769.6526, 775.5311, 3.6256, 0.1538, False), (-812.3012, 771.2377, 774.0211, 3.1148, -0.1180, False), (-825.5346, 787.8827, 773.4837, 3.1415, -0.1300, False),
             (-823.1146, 760.0990, 775.4839, 3.7683, -0.0827, False), (-807.2348, 769.4111, 774.9258, 3.6300, 0.0393, False), (-813.2669, 758.0779, 773.3313, 3.1018, 0.1782, False),
             (-805.0079, 776.1087, 775.8801, 3.5336, -0.1811, False), (-820.9320, 784.3482, 773.0375, 3.4183, 0.0540, False), (-830.4039, 760.1707, 775.0014, 3.4694, 0.1450, False),
             (-815.7548, 782.0927, 776.2961, 3.5228, -0.2112, False), (-827.0758, 760.7374, 773.8390, 3.3902, 0.0741, False), (-821.8951, 764.5031, 774.1542, 3.4597, -0.2353, False),
             (-809.3728, 767.4162, 774.6757, 3.1895, -0.0568, False), (-827.6451, 779.6352, 775.1380, 3.4156, -0.1881, False), (-831.8300, 771.9170, 773.5656, 3.3460, 0.2491, False),
             (-816.7925, 766.9434, 774.1314, 3.2949, 0.1288, False), (-825.1304, 767.9081, 776.0427, 3.4718, -0.0770, False), (-817.3128, 776.5725, 773.5342, 3.1042, -0.0679, False),
             (-809.3438, 760.8050, 774.6957, 3.1694, -0.0511, False)]
L1_ENDE = 859.8                                              # Runde 17: Ende der Fahrt s_lang1 im Schnittbild (danach s_bucht, gleiche Kamera)
ZR_H = (20.0, 66.0)                                          # Zeitraffer: Ortszeit 20 Uhr des ersten Abends bis 18 Uhr des dritten Tages (zwei Tage dazwischen)
def sonne(h, lat=50.75, dek=-23.4):
    """Sonnenstand zur Ortszeit h (Stunden, wahre Ortszeit) -> (Hoehe in Grad, Richtungsvektor x Ost, y Nord, z oben)."""
    H = math.radians((h % 24.0 - 12.0) * 15.0); f, d = math.radians(lat), math.radians(dek)
    sa = math.sin(f) * math.sin(d) + math.cos(f) * math.cos(d) * math.cos(H); alt = math.asin(sa)
    az = math.atan2(math.sin(H), math.cos(H) * math.sin(f) - math.tan(d) * math.cos(f)) + math.pi            # von Norden ueber Osten
    return math.degrees(alt), np.array((math.sin(az) * math.cos(alt), math.cos(az) * math.cos(alt), math.sin(alt)))
def zr_tabelle(rd=1.0, rn=4.5):
    """Bildzeit-Anteil -> Ortszeit: nachts laeuft die Uhr 4,5-mal schneller als am Tag (der Tag nimmt so gut zwei Drittel des Zeitraffers ein)."""
    Hh = np.linspace(ZR_H[0], ZR_H[1], 2400); r = np.array([rd + (rn - rd) * (1.0 - sm(sonne(h)[0], -12.0, -1.0)) for h in Hh])
    S = np.concatenate([[0.0], np.cumsum(0.5 * (1 / r[1:] + 1 / r[:-1]) * np.diff(Hh))]); return S / S[-1], Hh

def _note(d, P, linie, s):
    r = 0.30 * s
    for (x, y) in ((-0.55, 0.55), (0.45, 0.35)): q = P(x, y); d.ellipse((q[0] - r, q[1] - r * 0.8, q[0] + r, q[1] + r * 0.8), fill=blase.TINTE)
    linie([(-0.27, 0.55), (-0.27, -0.75), (0.73, -0.95), (0.73, 0.35)])
def _note_aus(d, P, linie, s): _note(d, P, linie, s); linie([(-0.95, 0.95), (0.95, -0.95)], (196, 62, 52), max(3, int(s * 0.24)))
blase.EXTRA["m_note"] = _note; blase.EXTRA["m_note_aus"] = _note_aus

def kahl_baum(): return MS.kahl(np.random.default_rng(5), 1.0)                # dasselbe Baumnetz wie messines.m_baum (Saat 5)
def tanne(h, kerzen=10, seed=0):
    """Christbaum = st_yvon.christbaum (Runde 14: gestufte, gezackte Zweigebenen, Kerzen bei 0,8 rr). Rueckgabe (Geo, Kerzenorte)."""
    return SY.christbaum(h, kerzen, seed)

def fass(l=0.9, r=0.33):
    g = Geo(); holz = (0.40, 0.28, 0.16); g.revolve([(r * 0.82, 0), (r, l * 0.3), (r, l * 0.7), (r * 0.82, l)], 12, holz, 0.0, cap=True)
    for z in (0.12, 0.42, 0.58, 0.88): g.revolve([(r * 1.0 + 0.012, l * z - 0.025), (r * 1.0 + 0.012, l * z + 0.025)], 12, (0.16, 0.16, 0.17))
    return g

class Szene(NB.Leute):
    name = "m_heiligabend"; A0 = 777.2; DUR = 164.0; out = "m_heiligabend.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.W = W = MS.Messines(R); self.K = K(); self._k = {}; r = np.random.default_rng(24)
        gz = self.gz = float(W.gx(YZ)); bz = self.bz = float(W.bx(YZ)); zz = self.zz = float(W.H(gz, YZ)); zf = self.zf = zz + 0.04 - MS.TIEF_F; mi = self.mi = (gz + bz) / 2; B = MS.blick
        self.gb = float(W.gx(YB)); self.zb = float(W.H(self.gb, YB)); self.zfb = self.zb + 0.04 - MS.TIEF_F
        self.frost = (W.m_fern, W.m_mitte, W.m_feld, W.m_gd, W.m_gb, W.m_komm, W.m_str, W.m_keller, W.m_dorf, W.m_sack)
        # ---- Kamerawege
        YI = 772.0; gi = float(W.gx(YI)); zi = self.zi = float(W.H(gi - 20.0, YI)); self.gi = gi                        # Anschluss an l_stimmen: dessen Schlusskamera (k_feld bei 777,2), Licht und Dunst; die Fahrt laeuft ruhig weiter
        kl_ = [(772.5, (gi - 13.0, YI + 2.0, zi + 0.4, 26.0, -44.0, 12.0, 50.0)), (777.4, (gi - 13.5, YI + 2.5, zi + 0.4, 24.0, -40.0, 11.0, 50.0))]     # Schlusskamera von l_stimmen.s_angriff (nur gelesen)
        self.k1 = [(777.2, tuple(float(v) for v in (*MS.fahrt(kl_, 777.2).target, MS.fahrt(kl_, 777.2).dist, MS.fahrt(kl_, 777.2).az, MS.fahrt(kl_, 777.2).el, MS.fahrt(kl_, 777.2).fov))),
                   (780.6, (gi - 23.0, YI + 1.5, zi + 0.6, 21.0, -70.0, 10.0, 44.0))]                                   # Runde 15: ruhiger Schwenk nach links auf das Feld der Toten
        r1 = np.random.default_rng(19); self.tote1 = [(gi - (19.6 + r1.uniform(0.0, 1.2) if i < 5 else r1.uniform(22.5, 50.0)), YI + r1.uniform(-15.0, 17.0), r1.uniform(-0.25, 0.25), i < 5) for i in range(46)]
        self.regen = np.stack([r.uniform(-200, 2100, 260), r.uniform(0, 1300, 260), r.uniform(0.6, 1.0, 260)], 1)
        wa = W.w_auf; self.wnr = 80
        def pk(t, hoch, dist, daz, el, fov=40.0): x, y, z, w = W.auf_weg(wa, V * (t - 783.0) + 620.0); return (x, y, z + hoch, dist, 90.0 - math.degrees(w) + daz, el, fov)
        self.k2 = [(779.5, pk(779.5, 1.5, 10.0, 0.0, 9.0)), (783.5, pk(783.5, 1.6, 12.0, 3.0, 11.0)), (788.0, pk(788.0, 1.8, 16.0, 5.0, 13.0))]
        self.marsch_eye = tuple(MS.fahrt(self.k2, 783.5).eye[:2])                                  # Runde 17: Standort fuer die Fernbaum-Teilung im Marsch
        kx, ky = MS.MX + 50.0, MS.MY + 98.0; ca, sa = math.cos(0.12), math.sin(0.12); hof = self.hof = lambda x, y: (kx + x * ca - y * sa, ky + x * sa + y * ca)
        bx_, by_ = hof(0.0, 20.0); bzq = float(W.H(bx_, by_)); self.baum = (bx_, by_, bzq)
        wx, wy = bx_ + 3.3 * math.cos(math.radians(118)), by_ + 3.3 * math.sin(math.radians(118)); self.wenzl = (wx, wy, float(W.H(wx, wy)))
        self.k3 = [(786.0, (bx_, by_, bzq + 2.0, 25.0, 183.0, 13.0, 36.0)), (793.2, (bx_, by_, bzq + 1.9, 16.5, 187.0, 11.0, 36.0)), (796.6, (wx + 0.4, wy - 0.8, self.wenzl[2] + 1.45, 6.6, 196.0, 8.0, 34.0)), (797.6, (wx + 0.4, wy - 0.8, self.wenzl[2] + 1.45, 6.5, 196.5, 8.0, 34.0)),
                   (801.0, (bx_, by_, bzq + 2.2, 30.0, 188.0, 21.0, 36.0))]
        self.k4 = [(815.5, (mi, YZ + 20.0, zz, 185.0, 0.0, 23.0, 36.0)), (820.2, (gz - 16.0, YZ + 14.0, zz + 1.0, 96.0, 0.0, 11.0, 36.0))]
        self.k8 = [(878.5, (mi, YZ + 34.0, zz + 2.0, 172.0, 0.0, 10.0, 36.0)), (915.5, (mi, YZ + 30.0, zz + 2.0, 154.0, 0.0, 9.5, 36.0))]
        self.k5 = [(845.5, B((gz - 3.0, YZ, zz + 4.0), 271.0, 12.0, 10.0, 40.0)), (851.8, B((gz - 9.0, YZ, zz + 4.5), 270.0, 13.0, 14.0, 40.0))]
        self.k5b = [(885.8, B((gz - 8.5, YZ + 2.0, zz + 4.4), 269.0, 13.0, 14.0, 40.0)), (893.6, B((gz - 5.5, YZ + 2.0, zz + 4.2), 270.0, 12.5, 14.0, 40.0))]
        self.k6 = [(850.2, (gz + 5.4, 758.6, zz, 17.0, 270.0, 38.0, 36.0)), (857.3, (gz + 4.6, 758.6, zz, 14.5, 270.0, 40.0, 36.0))]
        # ---- Gefallene vor dem Draht (khaki), der alte Graben, Schnittflaeche der Bucht
        self.tote = [(gz - d, YZ + y, a) for (d, y, a) in ((21.0, -7.5, 0.3), (23.5, -2.0, 2.9), (20.0, 2.5, 3.5), (26.0, 5.5, 0.9), (22.5, 10.5, 2.4), (28.0, -11.0, 3.3), (31.0, 1.0, 0.2), (24.0, 15.0, 3.0), (33.0, -5.0, 2.0))]
        g = Geo(); schl = (0.17, 0.16, 0.15)
        ys = np.arange(735.0, 795.01, 1.5)
        for a, b in zip(ys[:-1], ys[1:]):
            q = []
            for (yy, dx) in ((a, 8.7), (a, 10.3), (b, 10.3), (b, 8.7)): x = float(W.gx(yy)) + dx + 0.25 * math.sin(yy * 0.9); q.append((x, yy, float(W.H(x, yy)) + 0.07))
            g.quads([q], schl)
        for i in range(420):
            yy = r.uniform(735, 795); sd = r.choice((-1, 1)); x = float(W.gx(yy)) + 9.5 + sd * r.uniform(0.7, 1.35); s = Geo(); s.sphere((0, 0, 0), 1.0, np.array((0.30, 0.24, 0.16)) * r.uniform(0.7, 1.05), 0.0, 6, 4)
            I.add(g, s, I.tr(x, yy, float(W.H(x, yy)) + 0.05) @ I.sc(r.uniform(0.18, 0.42), r.uniform(0.2, 0.5), r.uniform(0.08, 0.2)))
        for i in range(14):
            yy = 737.0 + 4.1 * i + r.uniform(-1, 1); x = float(W.gx(yy)) + 9.5 + r.uniform(-0.5, 0.5); z = float(W.H(x, yy)); w = r.uniform(0, 3.14); e = np.array((math.cos(w), math.sin(w), 0.0)) * r.uniform(0.6, 1.1)
            I.limb(g, (x - e[0], yy - e[1], z + 0.06), (x + e[0], yy + e[1], z + r.uniform(0.15, 0.6)), 0.06, 0.06, (0.33, 0.26, 0.17), 5)
        self.m_alt = R.mesh(g)
        g = Geo(); xc = self.xc = float(W.gx(766.2)) + 0.49; self.xf = xc - 0.42; ys = np.arange(YZ - 28.0, YZ + 28.01, 0.2); P = MS.PROF_F; top = []
        for yy in ys: d = xc - float(W.gx(yy)); top.append(float(W.H(xc, yy)) + 0.04 + float(np.interp(d, P[:, 0], P[:, 1])) - float(np.interp(d, P[:, 0], P[:, 2])))
        for i in range(len(ys) - 1):
            a, b = ys[i], ys[i + 1]; za, zb_ = top[i], top[i + 1]; q = [(xc, a, zf - 6.0), (xc, b, zf - 6.0), (xc, b, zb_ - 0.22), (xc, a, za - 0.22)]; g.quads([q, q[::-1]], (0.25, 0.19, 0.12)); q = [(xc, a, za - 0.22), (xc, b, zb_ - 0.22), (xc, b, zb_), (xc, a, za)]; g.quads([q, q[::-1]], (0.36, 0.28, 0.17))
        self.m_schnitt = R.mesh(g)
        # ---- Gabentisch auf dem Auftritt
        g = Geo(); xt = float(W.gx(764.45)) - 0.74; zt = zf + 0.50; ya, yb = 763.75, 765.15; holz = (0.42, 0.31, 0.19)
        for yy in (ya + 0.15, yb - 0.45): I.rbox(g, (xt - 0.19, yy, zt), (xt + 0.19, yy + 0.30, zt + 0.30), (0.34, 0.25, 0.15), 0.01)
        g.box((xt - 0.23, ya, zt + 0.30), (xt + 0.23, yb, zt + 0.335), holz); SY.decke(g, xt, ya, yb, zt + 0.335); zo = zt + 0.35
        def schale(yy, col, n, rk, seed):
            rr = np.random.default_rng(seed); g.revolve([(0.05, zo), (0.115, zo + 0.012), (0.125, zo + 0.05)], 10, (0.50, 0.36, 0.24), 0.0, center=(xt + 0.02, yy, 0), cap=True)
            for i in range(n): a = 6.28 * i / n; q = 0.062 * (i % 2 + 0.6); g.sphere((xt + 0.02 + q * math.cos(a), yy + q * math.sin(a), zo + 0.055 + 0.03 * (i % 3 == 0)), rk, tuple(np.array(col) * rr.uniform(0.85, 1.1)), 0.0, 7, 5)
        schale(ya + 0.22, (0.45, 0.30, 0.16), 9, 0.034, 1); schale(ya + 0.52, (0.70, 0.13, 0.10), 6, 0.046, 2)                # Nuesse, Aepfel
        for i in range(4): I.rbox(g, (xt - 0.10 + 0.012 * i, ya + 0.72 + 0.012 * i, zo + 0.022 * i), (xt + 0.09 + 0.012 * i, ya + 0.86 + 0.012 * i, zo + 0.022 * i + 0.02), (0.44, 0.26, 0.12), 0.006)   # Lebkuchen
        s = Geo(); s.sphere((0, 0, 0), 1.0, (0.90, 0.87, 0.78), 0.0, 10, 6); I.add(g, s, I.tr(xt, ya + 1.07, zo + 0.05) @ I.sc(0.085, 0.14, 0.055))                                                 # Stollen (gezuckert)
        tb, self.tk = tanne(0.42, 6, 3); I.add(g, tb, I.tr(xt - 0.04, yb - 0.16, zo)); self.tk = [(xt - 0.04 + p[0], yb - 0.16 + p[1], zo + p[2] + 0.03) for p in self.tk]; self.m_tisch = R.mesh(g)
        self.p_tisch = [(xt, ya + 0.22, zo + 0.08), (xt, ya + 0.52, zo + 0.09), (xt, ya + 0.80, zo + 0.08), (xt, ya + 1.07, zo + 0.10)]; self.licht_t = (xt + 0.25, yb - 0.3, zo + 0.35)
        # ---- Klosterhof: Baum, Pakete, Faesser, Maenner
        g = Geo(); tb, tk = tanne(3.4, 18, 5); I.add(g, tb, I.tr(bx_, by_, bzq)); self.bk = [(bx_ + p[0], by_ + p[1], bzq + p[2] + 0.22) for p in tk]
        px_, py_ = hof(-5.2, 18.6); pz = float(W.H(px_, py_)); self.p_paket = (px_, py_, pz + 1.15); g.box((px_ - 1.1, py_ - 0.4, pz + 0.72), (px_ + 1.1, py_ + 0.4, pz + 0.78), (0.42, 0.31, 0.19))
        for sx in (-0.95, 0.95):
            for sy in (-0.3, 0.3): I.limb(g, (px_ + sx, py_ + sy, pz - 0.2), (px_ + sx, py_ + sy, pz + 0.72), 0.04, 0.04, (0.36, 0.27, 0.16), 5)
        for i in range(11):
            w, d, h = r.uniform(0.22, 0.42), r.uniform(0.18, 0.3), r.uniform(0.12, 0.24); x = px_ + r.uniform(-0.85, 0.85); y = py_ + r.uniform(-0.2, 0.2); z = pz + 0.78 + (0.2 if i > 7 else 0.0)
            I.rbox(g, (x - w / 2, y - d / 2, z), (x + w / 2, y + d / 2, z + h), tuple(np.array((0.62, 0.50, 0.33)) * r.uniform(0.8, 1.1)), 0.012); g.box((x - 0.012, y - d / 2 - 0.004, z), (x + 0.012, y + d / 2 + 0.004, z + h + 0.004), (0.80, 0.76, 0.62))
        fx, fy = hof(5.6, 18.0); fzq = float(W.H(fx, fy)); self.p_fass = (fx, fy, fzq + 1.2)
        for (dx, dy, lg) in ((0.0, 0.0, False), (0.85, 0.15, False), (0.4, 0.05, True)):
            f_ = fass(); I.add(g, f_, I.tr(fx + dx, fy + dy, fzq + (0.86 if lg else -0.02)) @ (I.sc(0.8, 0.8, 0.8) if lg else np.eye(4)))
        kl = Geo(); dk = (0.05, 0.05, 0.06); zg = np.array((0.58, 0.36, 0.29))
        for x in np.arange(-13.5, 13.6, 4.5):
            for z in (1.3, 5.0): kl.box((x - 0.75, 6.97, z), (x + 0.75, 7.07, z + 2.3), dk); kl.box((x - 0.95, 7.0, z - 0.18), (x + 0.95, 7.16, z - 0.04), (0.74, 0.72, 0.68))
        for sx in (-1, 1):
            for y in np.arange(11.5, 31.0, 4.5):
                for z in (1.3, 4.6): kl.box((sx * 18.07, y - 0.7, z), (sx * 17.93, y + 0.7, z + 2.0), dk)
        for i in range(46):
            u = r.uniform(-17, 17); sp = Geo(); sp.sphere((0, 0, 0), 1.0, zg * r.uniform(0.5, 0.8), 0.0, 6, 4); w3 = i % 3
            I.add(kl, sp, I.tr(u if w3 == 0 else (-17.2 if w3 == 1 else 17.2) + r.uniform(-0.6, 0.6), (7.8 + r.uniform(0, 1.2)) if w3 == 0 else r.uniform(8, 33), 0.1) @ I.sc(r.uniform(0.5, 1.5), r.uniform(0.5, 1.3), r.uniform(0.25, 0.7)))
        for (x, y, w3, l) in ((-9.0, 7.6, 0.5, 5.5), (11.0, 7.5, -0.4, 6.5), (-17.3, 22.0, 1.4, 5.0), (3.0, 7.4, 0.2, 4.5)): I.limb(kl, (x, y, 0.1), (x + l * 0.5 * math.cos(w3), y + 0.4, l * 0.8), 0.13, 0.11, (0.10, 0.09, 0.09), 5)
        I.add(g, kl, I.tr(kx, ky, float(W.H(kx, ky))) @ I.rz(0.12))
        self.m_hof = R.mesh(g); self.saenger_bau(r)
        # ---- Maenner in der Bucht (stehende Bilder; Zehmisch, Moeckel, Huss je Bild neu)
        g = MS.landser(None, rucksack=False, nah=True, **NFG, sit=True, seat=0.50, nod=0.1, arms=((0.5, 1.2), (0.5, 1.2))); self.m_sitz = R.mesh(g); self.M_sitz = I.place(float(W.gx(762.15)) - 0.66, 762.15, zf, 0.25)
        g = MS.landser(None, rucksack=False, nah=True, reach=((0.20, 0.06, 1.58), (0.20, -0.02, 1.58)), nod=-0.05, **NFG); self.m_posten = R.mesh(g)                                                       # Posten am Auftritt, sieht hinueber
        g = MS.landser(None, rucksack=False, nah=True, reach=((0.15, 0.035, 1.555), (0.15, -0.035, 1.555)), nod=-0.08, **NFG); self.m_pfiff = R.mesh(g)                                                    # zwei Finger im Mund / Haende am Mund
        self.schnee = np.stack([r.uniform(-60, 1980, 300), r.uniform(0, 1200, 300), r.uniform(0.45, 1.0, 300), r.uniform(0, 6.28, 300)], 1)
        L = [ll(p) for p in W.fern_d]; self.linie = [(2.80, 51.06)] + KL.BOGEN + [p for p in L if 50.70 < p[1] < 50.826] + [(2.895, 50.70), (2.875, 50.64), (2.82, 50.56), (2.80, 50.47)]
        n = sum(len(w) for z in BEFEHL for w in z); c = 0; self.zitat = []
        for z in BEFEHL:
            Z = []
            for w in z: Z.append((w, 871.7 + 6.6 * c / n)); c += len(w)
            self.zitat.append(Z)
        # ---- Runde 12: gemeinsame Buehne mit n_begegnung (846,3–941,2 ohne Schnitt, die Fahrt laeuft in n weiter)
        self.NB = NB.Buehne(R, W); self._nah = {}; self.m_atem = R.dampf(0.80); self.leute_bau(); self.bucht_bau(); self.KEYS = NB.lang_keys(W); sm_ = KL.sm
        Bz = lambda dx, dy, dz, az, el, d, fov: B((gz + dx, YZ + dy, zz + dz), az, el, d, fov)                       # Runde 15: Zeitraffer am Himmel (Nutzer 1:14–1:21 „lauter Fehler, komplett neu“)
        # Runde 17 (Nutzer T3 1:08 und 1:18: „kein Schnitt – die Kamera soll in die Mitte fahren“ / „die Kamera faehrt zu ihm“): EINE Fahrt ohne Blende.
        # Aus dem Schnittbild (bucht_kam) hinauf ueber die Brustwehr hinaus zur Mitte, ueber die Toten (Blick nach Westsuedwest), ruhig hinauf zum Himmel
        # im Westsuedwesten (Zeitraffer: die Sonne geht zweimal im Suedwesten unter; der Aufgang im Suedosten liegt hinter der Kamera – nur das Licht
        # zeigt ihn), dann zurueck hinab ueber den Graben zu Zehmisch ins Schnittbild. Drehung hoechstens ~6 Grad/s (gemessen, siehe Dateikopf).
        self.k_l1 = [(845.6, self.bucht_kam(845.6)), (846.4, self.bucht_kam(846.4)),
                     (849.6, Bz(-7.5, 3.0, 5.0, 262.0, 13.0, 17.0, 40.0)), (850.2, Bz(-7.7, 3.0, 5.0, 261.2, 12.2, 17.5, 41.0)),   # die Toten vor dem Draht
                     (852.2, Bz(-8.1, 2.85, 5.1, 256.5, 5.0, 21.0, 48.0)), (854.2, Bz(-8.4, 2.75, 5.2, 252.4, -1.8, 25.0, 54.0)),    # gleichmaessig hinauf zum Himmel
                     (854.8, Bz(-8.45, 2.7, 5.2, 252.0, -2.1, 25.0, 54.0)),                                                          # Zeitraffer
                     (857.4, Bz(1.5, 0.6, 3.2, 263.0, 4.0, 12.0, 36.0)), (L1_ENDE, self.bucht_kam(L1_ENDE))]                        # hinab zu Zehmisch
        self.zr_tab = zr_tabelle(); self.l_angriff = _l_angriff()

    # ------------------------------------------------------------------------------------------------ Helfer
    def saenger_bau(self, r):
        """Runde 14: die Maenner im Klosterhof als eigene Figuren (vorher starr ins Netz m_hof gebacken). Aussehen und Aufstellung wie bisher (gleiche Zufallsfolge,
        gleiche Gesichter: art wie vom Zaehler vergeben). Je Mann NL vorgebaute Nick-Phasen (Kopf senkt sich auf die Eins des 3/4-Takts), Kruegtraeger zusaetzlich
        NH Hebe-Phasen (Krug zum Anstossen auf Gesichtshoehe). Das Wiegen (seitlich, um die Fuesse) kommt aus der Lage, kostet keine Phasen."""
        import lechfeld as LF
        R, W = self.R, self.W; bx_, by_, _ = self.baum; wx, wy, wz = self.wenzl; self.saenger = []; k = 0; NL, NH = 10, 9; rk = np.random.default_rng(1224)
        HEBEN = {3: (789.0, 795.6), 6: (791.8,), 9: (793.6, 798.9), 12: (787.6, 796.9)}                                      # wann welcher Kruegtraeger anstoesst (frei)
        for wdeg in list(range(160, 391, 19)) + [62]:
            a = math.radians(wdeg); rr = 3.3 + 0.9 * ((k % 3) == 1) + 0.25 * r.uniform(-1, 1); x, y = bx_ + rr * math.cos(a), by_ + rr * math.sin(a); k += 1
            krug = not (k % 3); art = LF._art[0] + 1; n0 = 0.04 * (k % 3); hh = 1.70 + 0.03 * (k % 4)
            def fig(nod, u, erst=False):
                arme = ((0.55 + 0.62 * u, 1.5 - 0.15 * u), (0.1, 0.2)) if krug else ((0.0, 0.0), (0.0, 0.0))
                f_ = MS.landser(None, rucksack=False, nah=True, art=None if erst else art, nod=nod, h=hh, arms=arme)
                if krug: b_ = Geo(); b_.revolve([(0.035, -0.05), (0.04, 0.06)], 8, (0.72, 0.70, 0.64), 0.0, cap=True); I.add(f_, b_, I.tr(*f_.hands[0]))       # Krug in der Hand
                return R.mesh(f_)
            nick = [fig(n0 + 0.075 * j / (NL - 1), 0.0, j == 0) for j in range(NL)]
            heb = [fig(n0 - 0.03 * j / (NH - 1), j / (NH - 1)) for j in range(1, NH)] if krug else []
            self.saenger.append(dict(M=I.place(x, y, float(W.H(x, y)), a + math.pi), nick=nick, heb=heb, hz=HEBEN.get(k, ()), ph=rk.uniform(0.0, 0.35), sw=rk.uniform(0.0, 1.0), am=rk.uniform(0.75, 1.2)))
        nick = [R.mesh(MS.wenzl_fig(None, rucksack=False, nod=0.06 * j / (NL - 1))) for j in range(NL)]
        self.saenger.append(dict(M=I.place(wx, wy, wz, math.radians(118) + math.pi), nick=nick, heb=[], hz=(), ph=rk.uniform(0.0, 0.35), sw=rk.uniform(0.0, 1.0), am=0.7))
    def saenger_zeichnen(self, t):
        """Zeichnet die Saenger zur Zeit t (reine Funktion der Zeit): Takt 2,6 s (3/4, langsam), Nicken auf der Eins, Wiegen ueber zwei Takte (±1,2°), Phasen versetzt."""
        TB = 2.6
        for s in self.saenger:
            u = 0.0
            for h0 in s["hz"]: u = max(u, ease(ramp(t, h0, h0 + 0.8)) * (1.0 - ease(ramp(t, h0 + 1.9, h0 + 2.7))))
            j = int(round(u * len(s["heb"])))
            if j >= 1: m = s["heb"][j - 1]                                                                                      # Krug heben (Kopf ruhig)
            elif u > 0.0: m = s["nick"][0]
            else:
                q = (t / TB + s["ph"]) % 1.0; nk = math.exp(-((q - 0.12) / 0.16) ** 2) + math.exp(-((q - 1.12) / 0.16) ** 2)     # Kopf senkt sich kurz nach der Eins, hebt sich ueber den Takt
                m = s["nick"][int(round(min(1.0, nk) * (len(s["nick"]) - 1)))]
            sw = 0.021 * s["am"] * math.sin(2 * math.pi * (t / (2 * TB) + s["sw"]))
            self.R.draw(m, s["M"] @ I.rx(sw))
    def karte(self, key):
        if key not in self._k: self._k[key] = self.K.bild(2.62, 50.76, 1.05, {K.B: (HELL, 0.10), K.F: (HELL, 0.10)}) if key == "weit" else self.K.bild(2.905, 50.752, 0.105, {K.B: (HELL, 0.10), K.F: (HELL, 0.10)})
        return self._k[key]
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    def flocken(self, o, t, a):
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.schnee; y = (P[:, 1] + t * 95.0 * P[:, 2]) % 1200.0 - 60.0; x = P[:, 0] + 22.0 * np.sin(t * 0.6 + P[:, 3]) + (y - 500.0) * 0.05
        for xx, yy, k in zip(x, y, P[:, 2]): rr = (1.2 + 2.3 * k) * QS; d.ellipse((xx * QS - rr, yy * QS - rr, xx * QS + rr, yy * QS + rr), fill=(232, 236, 244, int(150 * a * k)))
        o.im.alpha_composite(lay); o.used = True
    def ende(self, o, nacht=0.0): return self.R.end(o.im if o.used else None, bloom=0.42 + 0.25 * nacht, thr=1.0 - 0.15 * nacht, vig=0.32 + 0.12 * nacht, fade=1.0)
    def licht(self, nacht, klar=False):
        W, R = self.W, self.R; W.licht(nacht)
        if klar:                                                                                 # sternklare Frostnacht: Mond staerker, Himmel tiefblau, lesbar
            E = R.env; E["stars"] = 1.0; E["zenith"] = (0.020, 0.036, 0.090); E["sunCol"] = (0.70, 0.74, 0.84); E["skyCol"] = (0.36, 0.40, 0.51); E["gndCol"] = (0.21, 0.23, 0.29); E["fogCol"] = (0.10, 0.135, 0.23); E["sunDir"] = (-0.50, -0.42, 0.76)
    def baum_lod(self, eye, nah=70.0):
        """Runde 17 (Nutzer T3 0:06, Film ~783: graue Tuerme im Dunst, davor flimmernde duenne Zweige): die kahlen Baeume (messines.kahl, Zweige 5–10 cm)
        sind ab ~70 m feiner als ein Bildpunkt und springen beim Fahren hell-dunkel. Fuer EINE Einstellung (fester Kamerastandort eye -> keine Umschaltpopper)
        werden die Baeume geteilt: naeher als `nah` wie bisher (m_baum mit eigenen Exemplaren), weiter weg ein Fernbaum: kraeftiger Stamm, vier dicke
        Hauptaeste und eine durchscheinende, weiche Krone (die Masse feiner Zweige, wie man sie im Winterdunst sieht). messines.py bleibt unberuehrt."""
        R, W = self.R, self.W; key = (round(float(eye[0]), 0), round(float(eye[1]), 0), nah)
        if getattr(self, "_blod", (None,))[0] == key: return self._blod[1]
        if not hasattr(self, "_binst"): vao, n = W.m_baum; ib = R._ib[id(vao)][0]; self._binst = np.frombuffer(ib.read(), np.float32).reshape(-1, 7)[:n].copy()
        if not hasattr(self, "_bfern"):
            c = np.array((0.17, 0.14, 0.11)); g = Geo(); I.limb(g, (0, 0, -0.4), (0, 0, 4.4), 0.34, 0.24, c, 6)
            for k in range(4):
                a = k * 1.57 + 0.4; e = np.array((math.cos(a) * 0.7, math.sin(a) * 0.7, 0.72)); I.limb(g, (0, 0, 3.6), np.array((0, 0, 3.6)) + e * 2.6, 0.2, 0.14, c, 5)
            kr = Geo()
            for (dx, dy, dz, rx, rz) in ((0.0, 0.0, 5.7, 2.7, 2.2), (0.8, -0.5, 5.0, 1.9, 1.6), (-0.7, 0.6, 6.3, 1.8, 1.5)):
                s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.29, 0.26, 0.23), 0.0, 10, 7); I.add(kr, s_, I.tr(dx, dy, dz) @ I.sc(rx, rx, rz))
            self._bfern = (g, kr)
        P = self._binst; d = np.hypot(P[:, 0] - float(eye[0]), P[:, 1] - float(eye[1])); N, F_ = P[d < nah], P[d >= nah]
        ms = ([R.mesh(kahl_baum(), instances=N)] if len(N) else []) + ([R.mesh(self._bfern[0], instances=F_), R.mesh(self._bfern[1], instances=F_)] if len(F_) else [])
        if len(F_): R._weich.add(id(ms[-1][0]))                                                 # Krone laeuft zum Rand weich aus (wie Rauchballen, keine Kugelkante)
        self._blod = (key, ms); return ms
    def welt(self, cam, t, nacht, reif=0.0, klar=False, lod=None, **kw):
        """W.welt mit Reif/Schnee (heller, kuehler Hauch auf Boden und Graeben) und – in der klaren Nacht – ohne Wolkendecke. Nur hier umgelenkt, messines.py bleibt unberuehrt.
        lod = Kamerastandort (x, y) einer Einstellung: ferne Baeume als Fernbaum (baum_lod, Runde 17 gegen Zweigflimmern)."""
        R, W = self.R, self.W; alt = R.draw; F = self.frost
        def zeichne(m, M=None, **k):
            if klar and (m is W.m_decke or m is W.m_kul): return
            if lod is not None and m is W.m_baum:
                ms = self.baum_lod(lod)
                if len(ms) in (1, 3): alt(ms[0], M, **k)
                if len(ms) >= 2: alt(ms[-2], M, **k); alt(ms[-1], M, alpha=0.55, depth_write=False, **k)
                return
            if reif > 0 and any(m is f for f in F) and "tint" not in k: k["tint"] = (0.80, 0.85, 0.95, reif)
            return alt(m, M, **k)
        R.draw = zeichne
        try: W.welt(cam, t, nacht, **kw)
        finally: del R.draw
    def schein(self, p, k=1.0, gr=0.16):
        """Kerzenschein. Runde 14: statt acht gestufter Kugeln (6×4 Segmente, sichtbare polygonale Ringe) zwei weiche Huellen (drei.Renderer.schein: glatte Kugel,
        zum Rand durchsichtig). Mitte auf der Sichtlinie zur Kamera vorgezogen (gleiche Bildlage), damit der Schein nicht an den Zweigen abgeschnitten wird."""
        R = self.R; p = np.asarray(p, float); e = np.asarray(R.cam.eye, float) - p; d = float(np.linalg.norm(e)); rad = gr * 5.0
        q = p + e / max(d, 1e-6) * min(rad * 0.8, 0.5 * d)
        R.schein(q, rad, (1.0, 0.74, 0.40), 0.20 * k); R.schein(q, rad * 0.45, (1.0, 0.80, 0.50), 0.16 * k)
    def gefallene(self):
        self.NB.T.zeichne(); return                                                                              # Runde 12: schlaffe, verschneite Gefallene (st_yvon) statt der „Zielenden“
        R, W = self.R, self.W
        for i, (x, y, a) in enumerate(self.tote):
            z = float(W.H(x, y))
            if i % 3: R.draw(W.m_blieg, I.place(x, y, z + 0.02, a))
            else: R.draw(W.m_bsteh, I.place(x, y, z + 0.16, a) @ I.ry(math.pi / 2))
    def zehm_fig(self, art="steh", u=0.0, turn=0.0, w=1.0):
        """Runde 15 (Pruefer: 925,0/932,5 „Handkugel steckt im Baeumchen“): in der langen Einstellung 923–936,4 (u = Filmzeit) richtet Zehmisch die Kerzen am
        Baeumchen auf dem Gabentisch. Die Redegeste aus n_begegnung lag 0,6 m VOR dem Baum und deckte ihn im Bild – die Hand geht jetzt seitlich bis an die
        Zweigspitzen (Ziel im Koerperraum; gemessen: Hand/Aermel bleiben 922–938 s >= 3 cm vor den Zweigspitzen). Sonst wie NB.Leute.zehm_fig."""
        if art != "rede" or not (900.0 < u < 941.2): return NB.Leute.zehm_fig(self, art, u, turn, w)
        ziel = (0.235, -0.615 + 0.006 * math.sin(u * 1.7), 1.0 + 0.010 * math.sin(u * 2.6))                                 # an den Spitzen der untersten Zweiglage, kleine Bewegung (Kerze geraderuecken)
        kw = dict(h=1.76, nod=round(0.05 + 0.10 * w, 3), turn=turn, reach=(None, NB.lerp3(NB.hang(-1), ziel, w)))
        f = MS.landser(None, rucksack=False, nah=True, art=5, **SY.NFG, **kw)
        for sd in (1, -1): I.limb(f, (0.135, sd * 0.034, 1.26), (0.135, sd * 0.034, 1.345), 0.027, 0.022, (0.10, 0.10, 0.11), 7)
        I.limb(f, (0.10, 0.10, 1.46), (0.135, 0.04, 1.34), 0.008, 0.008, (0.25, 0.17, 0.10), 4); I.limb(f, (0.10, -0.10, 1.46), (0.135, -0.04, 1.34), 0.008, 0.008, (0.25, 0.17, 0.10), 4)
        return f
    def sachse(self, k, t, alpha=1.0):
        """Runde 15 (Nutzer 2:18–2:19, Film 915–916: „Beinbewegung der zwei in der Mitte ganz komisch“): Moeckel steigt 913,6–917,6 vom Auftritt herab
        und geht zum Leutnant, Huss ruekt 915,4–917,4 auf. Vorher: mocap-Gang mit stark verkuerzter Schrittlaenge (0,3 m) bei unveraenderter Hueft-
        hoehe – Knie tief gebeugt, Beine kreuzten sich; Moeckel schwebte beim Herabsteigen (Figur linear abgesenkt, Fuesse in der Luft).
        Jetzt: kleiner Schritt = natuerlicher Gang anteilig mit dem Stand gemischt (Knie und Fusshub kleiner wie bei echten kurzen Schritten);
        jeder Fuss steht auf seinem Boden (Auftritt oder Grabensohle, nach seinem Ort); der Leib sinkt mit dem vorderen Fuss ueber die Kante."""
        if not ((k == 0 and 913.6 <= t < 917.6) or (k == 1 and 915.4 <= t < 917.4)): return NB.Leute.sachse(self, k, t, alpha)
        art, h, dy, dt, yF, y0, y1, d0, d1 = NB.SX[k]; W = self.W; zf = self.zfZ; xf = self.xfZ; kw = dict(kopf="muetze", art=art, h=h, rucksack=False)
        A = (xf + d0, y0); B = (xf + d1, y1)
        if k == 0: x, y, ang, gk = self.moe_weg(t)
        else: x, y, _, ang, gk = self.gehweg((A, B), t, 915.4, 917.4, 1.35, 1.35, 2, zf)
        gr = self._fussboden(k, t, x, y, ang, gk, h); zb = min(gr)
        if k == 0:                                                                                                  # der Leib sinkt gleichmaessig (~0,6 s), waehrend der vordere Fuss hinabreicht
            ta, tb = self._abstieg()
            zb = zf + 0.5 * (1.0 - sm(t, ta - 0.10, tb + 0.20))
        off = tuple(round(g_ - zb, 3) for g_ in gr)
        g, M = self.nah("s%d" % k, figp_boden, x, y, ang, z=zb, alpha=alpha, u=gk["u"], zyk=gk["zyk"], steh=gk["steh"], off=off, arme=(k == 0), **kw)
        p = self.kopf(g, M); self.atem(p, ang, t, 0.4 * k, alpha); return p
    def moe_weg(self, t):
        """Runde 16 (Nutzer: Moeckel geht steif): 913,6–917,6 neu eingeteilt. Vorher vier Trippelschritte (Doppelschritt 0,46 m, zu 70 % Stand)
        ueber die ganzen 4 s, Arme fast still. Jetzt: 913,6–914,5 dreht er sich auf dem Auftritt mit zwei kleinen Tritten zur Grabensohle um,
        914,5–916,1 zwei echte Schritte (Doppelschritt 0,92 m) hinab und zum Platz neben Huss, Arme pendeln; 916,1–917,6 steht er (wie danach).
        -> (x, y, Winkel, Gang-kw)"""
        W = self.W; B = (self.xfZ + NB.SX[0][8], NB.SX[0][6])                                                   # Platz neben Huss (wie NB.Leute.sachse)
        S = (float(W.gx(763.28)) - NB.XF_, 763.28); C = (float(W.gx(763.55)) - 0.30, 763.55); a_d = 0.72
        if t < 914.5:                                                                                              # Umdrehen mit zwei kleinen Tritten an Ort und Stelle
            v = ramp(t, 913.6, 914.5); ang = math.pi + (a_d - math.pi) * ease(v)
            return S[0], S[1], ang, dict(u=round(NB.U0 + 1.0 * v, 3), zyk=0.30, steh=round(max(1 - sm(t, 913.6, 913.85), sm(t, 914.25, 914.5)), 3))
        x, y, _, ang, gk = self.gehweg((S, C, B), min(t, 916.1), 914.5, 916.1, a_d, 1.35, 2, 0.0, None, (0.0, 1.0), 0.35, 0.55); return x, y, ang, gk
    def _fussboden(self, k, t, x, y, ang, gk, h):
        """Bodenhoehe unter beiden Fuessen (Auftritt, MS.PROF_F: Kante bei -0,485 m von der Grabenlinie, oder Sohle)."""
        W = self.W; zf = self.zfZ; P = kleiner_schritt(gk["u"], gk["zyk"], gk["steh"], h / 1.75); ca, sa = math.cos(ang), math.sin(ang); gr = []
        for f in P["fuss"]:
            xw, yw = x + ca * f[0] - sa * f[1], y + sa * f[0] + ca * f[1]; dd = xw - float(W.gx(yw)); gr.append(zf + 0.5 * (1.0 - sm(dd, -0.60, -0.37)))
        return gr
    def _abstieg(self):
        """Moeckel 913,6–917,6: wann der erste Fuss die Kante verlaesst und wann beide unten sind (einmal abgetastet)."""
        if hasattr(self, "_abst"): return self._abst
        h = NB.SX[0][1]; zf = self.zfZ; ta = tb = None
        for t in np.arange(913.6, 917.6, 0.01):
            x, y, ang, gk = self.moe_weg(t); gr = self._fussboden(0, t, x, y, ang, gk, h)
            if ta is None and min(gr) < zf + 0.49: ta = float(t)
            if tb is None and max(gr) < zf + 0.01: tb = float(t)
        self._abst = (ta or 914.4, tb or 915.2); return self._abst
    def zehm(self, art="steh", u=0.0, turn=0.0):
        """Leutnant Zehmisch (ohne Gesicht): Feldrock ohne Gepaeck, Fernglas vor der Brust. art: steh | schreib | rede."""
        kw = dict(h=1.76, nod=0.05, turn=turn)
        if art == "schreib": kw.update(reach=((0.30, 0.07, 1.20), (0.31 + 0.012 * math.sin(u * 9.0), -0.02 + 0.03 * math.sin(u * 2.3), 1.235)), nod=0.38)
        elif art == "rede": kw.update(reach=(None, (0.34, -0.20, 1.28 + 0.05 * math.sin(u * 2.6))), nod=0.0)
        f = MS.landser(None, rucksack=False, nah=True, art=5, **NFG, **kw)
        for sd in (1, -1): I.limb(f, (0.135, sd * 0.034, 1.26), (0.135, sd * 0.034, 1.345), 0.027, 0.022, (0.10, 0.10, 0.11), 7)
        I.limb(f, (0.10, 0.10, 1.46), (0.135, 0.04, 1.34), 0.008, 0.008, (0.25, 0.17, 0.10), 4); I.limb(f, (0.10, -0.10, 1.46), (0.135, -0.04, 1.34), 0.008, 0.008, (0.25, 0.17, 0.10), 4)
        if art == "schreib": h = np.asarray(f.hands[0]); f.box((h[0] - 0.06, h[1] - 0.075, h[2] + 0.02), (h[0] + 0.07, h[1] + 0.02, h[2] + 0.035), (0.88, 0.85, 0.74)); self.heft = h
        return f
    def lbild(self): return KL.quad(self.R.end(None, bloom=0.5, thr=0.9, vig=0.0, fade=1.0))
    def zeile(self, o, xy, s, a, col=TEXT, size=24, anchor="l", fnt="Inter-Bold.otf"): o.text(xy, s, fnt, size, col, a, anchor, 1.2, shadow=False)
    def pfeil(self, o, p, q, col, a, w=3.0):
        if a <= 0.004: return
        p, q = np.array(p, float), np.array(q, float); e = (q - p) / max(1e-6, np.linalg.norm(q - p)); n = np.array((-e[1], e[0])); o.line([tuple(p), tuple(q - e * 8)], col, w, a); o.line([tuple(q - e * 16 + n * 8), tuple(q), tuple(q - e * 16 - n * 8)], col, w, a)

    # ------------------------------------------------------------------------------------------------ 1 · die Gefallenen vor dem Draht (Daemmerung)
    def s_draht(self, t):
        """Runde 15 (Nutzer Teil 3, 0:00: „die Toten liegen am Ende von Teil 2 realistischer – einheitlich; Kamera vom Schlussbild ruhig herueberschwenken“):
        m beginnt im Schlussbild von l_stimmen (dessen Kamera k_l bei 777,2, Licht, Dunst, Besatzung auf dem Auftritt, die Gefallenen genau dort und so,
        wie l sie fallen liess: tote.tot, Ort/Winkel aus L_ANGRIFF) und schwenkt ruhig (ca. 30 Grad in 3,4 s, weich an- und auslaufend) nach links
        auf das Feld mit den Toten; Blende in den Marsch wie bisher bei 780,1."""
        R, W = self.R, self.W; cam = MS.fahrt(self.k1, t); gi, YI = self.gi, 772.0
        W.licht(0.12); W.schatten((gi - 20.0, YI, self.zi), 150.0); W.welt(cam, t, 0.12, fog=0.010); self.l_fahnen(t)
        TN, m_vert = self.l_netze(); R.draw(m_vert)
        for i, (xe, y, te, v, dy, reicht) in enumerate(self.l_angriff): R.draw(TN[(i * 7 + 3) % 4], I.place(xe, y, float(W.H(xe, y)) + 0.02, 0.25 * dy))
        o = Overlay(cam); lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.regen; yy = (P[:, 1] + t * 1900.0 * P[:, 2]) % 1300.0 - 110.0; xx = P[:, 0] + (yy - 500.0) * 0.16
        ra = float(np.clip(1.25 - cam.dist / 500.0, 0.25, 1.0)) * 0.75 * 0.5                                    # Regenstaerke wie l_stimmen.regen_a (dort * 0,5)
        for x, y, k in zip(xx, yy, P[:, 2]): L = 70.0 * k; d.line([(x * QS, y * QS), ((x + L * 0.16) * QS, (y + L) * QS)], fill=(205, 212, 224, int(52 * ra * k)), width=max(1, int(1.6 * QS * k)))
        o.im.alpha_composite(lay); o.used = True
        KG.tafel(o, "ST. YVON", "19 DECEMBER 1914", 1 - ramp(t, 779.2, 779.8))
        return self.ende(o, 0.1)
    def l_netze(self):
        """Die Gefallenen (tote.tot, khaki, wie l_stimmen._angriff_netze) und die deutsche Besatzung im Anschlag (gheluvelt.kerl „ziel“, gleiche Orte wie in l)."""
        if hasattr(self, "_l_n"): return self._l_n
        import tote, gheluvelt as GH; R, W = self.R, self.W
        TN = [R.mesh(tote.tot(v, "brit", MS.KH, seed=v + 11)) for v in range(tote.VAR)]; g = Geo()
        for k, dy in enumerate(np.arange(-19.0, 22.0, 2.6)):
            y = 772.0 + dy + 0.4 * math.sin(k * 2.3); x = float(W.gx(y)) - 0.62; z = float(W.H(x + 0.62, y)) + 0.04 - MS.STUFE
            I.put(g, GH.kerl("ziel", 0.0, "muetze"), x, y, z, math.pi + 0.12 * math.sin(k * 1.9), 1.0)
        self._l_n = (TN, R.mesh(g)); return self._l_n
    def l_fahnen(self, t):
        """Rauchfahnen aus den Ofenrohren wie l_stimmen.fahnen(dorf=False)."""
        R, W = self.R, self.W
        for i, p in enumerate(W.rohre + W.rohre_h):
            gr = 1.0 if i < len(W.rohre) else 1.8; ph = i * 0.137
            for j in range(14):
                u = (t * 0.11 + j / 14.0 + ph) % 1.0; R.draw(W.m_rauch, I.place(p[0] + 2.2 * u * u * gr, p[1] + 0.9 * u * u * gr + 0.12 * math.sin(j + 5 * u), p[2] + 3.2 * u * gr, 0.0, (0.07 + 0.30 * u) * gr), alpha=0.16 * (1 - u) * min(1.0, u / 0.06), depth_write=False)

    # ------------------------------------------------------------------------------------------------ 2 · 23. Dezember: im Schnee hinauf nach Messines
    def s_marsch(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k2, t); tk = t - 783.0 + (620.0 - self.wnr * 1.7) / V; self.licht(0.12); tg = cam.target; W.schatten((tg[0], tg[1], tg[2]), 260.0)
        self.welt(cam, t, 0.12, reif=0.30, lod=self.marsch_eye, fog=0.0026); W.rauch(t, 0.0); W.voegel(t, cam, 0.0)          # Runde 17: dichterer Schneedunst (vorher ~0,0011) – die kahlen Sparren der Ruinen und die fernen Kronen flimmern nicht mehr
        wo = W.kolonne(W.w_auf, tk, cam, 420.0, v=V, wenzl=self.wnr, fein=(tg[0], tg[1], 16.0), atem=tk, seite=KL.SEITE)
        o = Overlay(cam); self.flocken(o, t, 0.9); KG.tafel(o, "23 DECEMBER 1914", "RELIEVED · BACK UP TO MESSINES", auf(t, 780.6, 786.6))
        if wo is not None: KG.schild(o, (wo[0], wo[1], wo[2] + 1.2), "WENZL", auf(t, 781.8, 786.4), 150, -70, 26, AMBER)
        schild(o, cam, W.kirche, "MESSINES", auf(t, 784.4, 786.9), -120, -70, 26, TEXT)
        return self.ende(o, 0.1)

    # ------------------------------------------------------------------------------------------------ 3 · Klosterhof: Christbaum, Pakete, Bier, „Stille Nacht“
    def s_kloster(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k3, t); n = 0.62; b = self.baum; fl = 1.0 + 0.08 * math.sin(t * 7.0) + 0.05 * math.sin(t * 11.3)
        self.licht(n); R.lights = [((b[0], b[1], b[2] + 1.9), 17.0, (1.0 * fl, 0.64 * fl, 0.30 * fl)), ((b[0], b[1] + 2.5, b[2] + 0.8), 9.0, (0.55 * fl, 0.34 * fl, 0.16 * fl))]
        W.schatten((b[0], b[1], b[2]), 150.0); self.welt(cam, t, n, reif=0.26); W.rauch(t, n); R.draw(self.m_hof); self.saenger_zeichnen(t)
        for i, p in enumerate(self.bk): self.schein(p, 0.8 + 0.2 * math.sin(t * 6.0 + i), 0.045)
        for i in range(8): a = math.radians(160 + 29 * i); u = (t * 0.4 + 0.31 * i) % 1.0; R.draw(W.m_rauch, I.place(b[0] + 3.0 * math.cos(a), b[1] + 3.0 * math.sin(a), b[2] + 1.6 + 0.15 * u, 0.0, 0.05 + 0.13 * u), alpha=0.28 * (1 - u), depth_write=False)
        o = Overlay(cam); self.flocken(o, t, 0.75); KG.tafel(o, "MESSINES", "THE RUINED MONASTERY · 23 DECEMBER 1914", auf(t, 787.4, 790.4))
        schild(o, cam, self.p_paket, "PARCELS FROM HOME", auf(t, 790.7, 794.6), -150, -110, 24, TEXT); schild(o, cam, self.p_fass, "BEER FROM MUNICH", auf(t, 791.5, 794.6), 150, -120, 24, TEXT)
        a = auf(t, 793.0, 796.0, 0.4)
        if a > 0:
            for i in range(5):
                u = ((t - 793.0) * 0.30 + 0.21 * i) % 1.0; q = cam.px((b[0] + 2.6 * math.cos(2.0 + 1.3 * i), b[1] + 2.6 * math.sin(2.0 + 1.3 * i), b[2] + 2.0 + 2.2 * u))
                if q is not None: x, y = q[0] + 10 * math.sin(6 * u + i), q[1]; k = a * math.sin(math.pi * u) ** 0.7; o.dot((x, y), 7, AMBER, k); o.line([(x + 6, y), (x + 6, y - 26), (x + 16, y - 20)], AMBER, 3.0, k)
            KG.tafel(o, "“STILLE NACHT”", "SILENT NIGHT", a)
        KG.schild(o, (self.wenzl[0], self.wenzl[1], self.wenzl[2] + 1.25), "WENZL", auf(t, 795.3, 799.4), 170, -90, 26, AMBER, sub="STAYS UP IN MESSINES")
        KG.tafel(o, "3 DAYS OF REST", "THEN BACK DOWN INTO THE TRENCH", auf(t, 797.1, 800.6))
        return self.ende(o, n)

    # ------------------------------------------------------------------------------------------------ 4 · Karten (Warnung des GHQ; St. Yvon) und das Niemandsland im Profil
    def karten(self, o, t, ka):
        k2 = sm(t, 810.2, 811.0); im, px = self.karte("weit")
        if k2 < 1:
            self.lege(o, im, ka * (1 - k2)); a = ka * (1 - k2); Lp = KG.glatt([px(*p) for p in self.linie], 2); KG.strich(o, Lp, 1.0, ROT, 4.0, a * 0.9)
            for (lo, la, s, col, size) in ((2.885, 50.851, "YPRES", HELL, 22), (3.06, 50.632, "LILLE", HELL, 22), (2.44, 50.99, "FRANCE", HELL, 26), (3.02, 50.93, "BELGIUM", HELL, 22), (2.54, 50.725, "HAZEBROUCK", HELL, 17), (2.735, 50.74, "BAILLEUL", HELL, 17), (2.86, 50.69, "ARMENTIÈRES", HELL, 17)): KL.name(o, px(lo, la), s, col, a * 0.8, size)
            q = px(3.04, 50.745); o.text((q[0] + 16, q[1]), "GERMAN LINES", "Inter-Medium.otf", 19, GRAU, a * 0.9, "l", 1.5); q = px(2.60, 50.80); o.text((q[0], q[1] + 56), "BRITISH SECTOR", "Inter-Medium.otf", 19, KHAKI, a * 0.9, "m", 1.5)
            g = px(2.26, 50.75); ag = a * ramp(t, 801.0, 801.5); o.dot(g, 8, KHAKI, ag, outline=(255, 255, 255)); o.text((g[0], g[1] - 58), "ST-OMER", "Inter-Bold.otf", 24, KHAKI, ag, "m", 2.0); o.text((g[0], g[1] - 30), "BRITISH HEADQUARTERS", "Inter-Medium.otf", 17, HELL, ag, "m", 1.2)
            for i, (lo, la) in enumerate(((2.90, 50.86), (2.875, 50.76), (2.855, 50.66))):
                P = KL.bez(g, px(lo - 0.035, la), 0.10 * (1 - i), 40); u = sm(t, 803.8 + 0.25 * i, 806.4 + 0.25 * i); KG.weg(o, P, u, KHAKI, a, 3.5)
                if u >= 1: KG.ankunft(o, P[-1], t, 806.4 + 0.25 * i, KHAKI, a, 30.0)
            KG.tafel(o, "24 DECEMBER 1914", "6:30 PM · A WARNING TO THE WHOLE FRONT", a * auf(t, 800.9, 810.2))
            am = a * ramp(t, 807.2, 807.7); x0, y0 = 1010, 640; o.plate((x0, y0, x0 + 800, y0 + 250), 0.94 * am, fill=PAPIER, border=(150, 140, 110))
            self.zeile(o, (x0 + 34, y0 + 26), "BRITISH GHQ · 24 DEC 1914", am, (120, 100, 70), 18, fnt="Inter-Medium.otf")
            for i, s in enumerate(("“… THE ENEMY MAY BE CONTEMPLATING", "AN ATTACK DURING XMAS OR NEW YEAR.", "SPECIAL VIGILANCE WILL BE MAINTAINED …”")): self.zeile(o, (x0 + 34, y0 + 70 + 52 * i), s, am * ramp(t, 807.4 + 0.75 * i, 807.8 + 0.75 * i), TINTE, 30)
        if k2 > 0:
            im, px = self.karte("nah"); a = ka * k2; self.lege(o, im, a); Lp = KG.glatt([px(*p) for p in self.linie], 2); KG.strich(o, Lp, 1.0, ROT, 5.0, a * 0.9)
            m = px(2.898, 50.7655); y = px(2.9045, 50.7436); o.dot(m, 7, GRAU, a, outline=(255, 255, 255)); o.text((m[0] + 24, m[1] - 30), "MESSINES", "Inter-Bold.otf", 26, HELL, a, "l", 2.0); o.text((m[0] + 24, m[1] + 2), "WENZL · IN RESERVE", "Inter-Medium.otf", 18, AMBER, a, "l", 1.2)
            q = px(2.888, 50.737); KL.name(o, q, "PLOEGSTEERT WOOD", HELL, a * 0.6, 18)
            P = KL.bez(m, y, -0.10, 40); u = sm(t, 810.9, 812.6); KG.weg(o, P, u, AMBER, a, 4.0); ay = a * ramp(t, 812.2, 812.7); o.dot(y, 8 + 16 * (1 - ramp(t, 812.2, 813.2)), AMBER, ay * 0.35); o.dot(y, 8, AMBER, ay, outline=(255, 255, 255))
            o.text((y[0] + 26, y[1] - 34), "ST. YVON", "Inter-Bold.otf", 34, AMBER, ay, "l", 2.0); o.text((y[0] + 28, y[1] + 8), "2.5 KM SOUTH OF MESSINES", "Inter-Medium.otf", 18, HELL, ay, "l", 1.2)
            ab = a * auf(t, 811.3, 816.6, 0.4); self.pfeil(o, (y[0] - 330, y[1] + 30), (y[0] - 40, y[1] + 6), KHAKI, ab, 5.0); o.plate((y[0] - 640, y[1] - 6, y[0] - 345, y[1] + 68), 0.9 * ab, border=KHAKI)
            o.text((y[0] - 492, y[1] + 2), "19 DECEMBER", "Inter-Bold.otf", 26, KHAKI, ab, "m", 1.5, shadow=False); o.text((y[0] - 492, y[1] + 36), "BRITISH ATTACK", "Inter-Medium.otf", 18, HELL, ab, "m", 1.2, shadow=False)
            asx = a * ramp(t, 813.9, 814.4); o.plate((y[0] + 26, y[1] + 70, y[0] + 470, y[1] + 152), 0.9 * asx, border=GRAU)
            o.text((y[0] + 46, y[1] + 80), "HELD BY SAXONS", "Inter-Bold.otf", 26, GRAU, asx, "l", 1.5, shadow=False); o.text((y[0] + 46, y[1] + 116), "INFANTRY REGIMENT 134", "Inter-Medium.otf", 18, HELL, asx, "l", 1.2, shadow=False)
    def _m(self, name, geo, M): return self.W._mesh("mh_" + name, geo, M)
    def s_feld(self, t):
        R, W = self.R, self.W; n = 0.72; ka = 1.0 if t < 816.0 else (1 - sm(t, 816.0, 817.2)) if t < 820 else 0.0; gz, bz, zz = self.gz, self.bz, self.zz
        cam = MS.fahrt(self.k4 if t < 850 else self.k8, t); self.licht(n, True)
        if ka >= 0.999:
            R.begin(cam, fog=0.001); o = Overlay(cam); self.karten(o, t, 1.0); return self.ende(o, 0.0)
        fl = 1.0 + 0.1 * math.sin(t * 6.3); R.lights = [((gz - 0.4, YZ, self.zf + 1.5), 9.0, (0.9 * fl, 0.58 * fl, 0.26 * fl))] if t > 850 else []
        W.schatten((self.mi, YZ + 10.0, zz), 150.0); self.welt(cam, t, n, reif=0.36, klar=True, wasser=0.0); self.gefallene(); R.draw(self.m_alt)
        if t > 850: self.schein((gz - 0.4, YZ, self.zf + 1.9), 0.9, 0.22)
        o = Overlay(cam); pg = (gz - 1.5, YZ + 6.0, zz + 0.9); pb = (bz + 1.5, YZ + 6.0, zz + 0.9); pG = (self.gb - 1.3, YB, self.zb + 1.0); pB = (float(W.bx(YB)) + 1.3, YB, float(W.H(W.bx(YB), YB)) + 1.0)
        if t < 850:
            a = auf(t, 817.0, 820.0, 0.4) * (1 - ka); schild(o, cam, pg, "GERMAN TRENCH · SAXONS", a, 120, -150, 26, GRAU); schild(o, cam, pb, "BRITISH TRENCH", a, -120, -150, 26, KHAKI)
            KG.tafel(o, "ST. YVON", "CHRISTMAS EVE 1914 · HARD FROST, A CLEAR NIGHT", a); self.karten(o, t, ka); return self.ende(o, n)
        a = auf(t, 879.5, 881.8, 0.3); schild(o, cam, pg, "GERMAN TRENCH", a, 120, -190, 26, GRAU, dot=False); schild(o, cam, pb, "BRITISH TRENCH", a, -120, -190, 26, KHAKI, dot=False)
        schild(o, cam, (self.mi, YZ + 6.0, zz + 0.3), "NO MAN'S LAND", a, 0, 120, 24, HELL, dot=False)
        return self.ende(o, n)

    # ------------------------------------------------------------------------------------------------ 4b · nah am deutschen Auftritt / Gegenschuss britischer Graben
    def wellen(self, o, q, col, a, t, t0, sg=-1.0):
        """Schall als drei auslaufende Bogenstuecke vom Mund weg (sg = Richtung im Bild)."""
        if a <= 0.004 or q is None: return
        for i in range(3):
            u = ((t - t0) * 0.9 + i / 3.0) % 1.0; rr = 40 + 150 * u; P = [(q[0] + sg * rr * math.cos(w), q[1] - 20 - rr * math.sin(w)) for w in np.linspace(-0.5, 0.5, 12)]; o.line(P, col, 5.0, a * (1 - u) ** 0.8)
    def s_dnah(self, t):
        R, W = self.R, self.W; n = 0.72; x = self.gb - 0.74; z = self.zfb + 0.50; pfiff = 897.5 < t < 903.5; moe = t > 903.5
        t0, t1 = (880.6, 884.5) if t < 890 else ((897.7, 903.0) if pfiff else (904.8, 913.7)); u = sm(t, t0, t1)
        cam = Cam((x - 0.1, YB + (0.05 if pfiff else 0.35), z + 1.42), (3.2 - 0.25 * u) if pfiff else (4.0 - 0.35 * u), 338.0 + 2.0 * u, 13.0, 30.0); fl = 1.0 + 0.08 * math.sin(t * 6.3)
        self.licht(n, True); R.lights = [((self.gb + 0.3, YB + 2.2, self.zfb + 1.9), 5.0, (0.55 * fl, 0.36 * fl, 0.17 * fl)), ((x - 1.2, YB - 1.0, z + 2.6), 6.0, (0.24, 0.28, 0.38))]
        W.schatten((self.gb, YB, self.zb), 60.0); self.welt(cam, t, n, reif=0.30, klar=True, wasser=0.0); kopf = (x - 0.12, YB, z + 1.56)
        if moe:
            R.draw(self.m_pfiff, I.place(x, YB, z, math.pi)); self._m("zl", self.zehm("rede", t, turn=0.3), I.place(x, YB + 0.95, z, math.pi))
            if t > 910.4:
                for i in range(2): v = ((t - 910.4) * 0.55 + 0.5 * i) % 1.0; R.draw(W.m_rauch, I.place(x - 0.35 - 0.35 * v, YB + 0.9 * i, z + 1.6 + 0.1 * v, 0.0, 0.05 + 0.12 * v), alpha=0.3 * (1 - v), depth_write=False)
        elif pfiff: R.draw(self.m_pfiff, I.place(x, YB, z, math.pi)); R.draw(self.m_posten, I.place(float(W.gx(YB + 1.1)) - 0.74, YB + 1.1, z, math.pi))
        else:
            for dy in (-0.15, 0.85, 1.9): R.draw(self.m_posten, I.place(float(W.gx(YB + dy)) - 0.74, YB + dy, z, math.pi))
        o = Overlay(cam); q = cam.px(kopf); q = None if q is None else (q[0], q[1])
        if t < 890:
            blase.zeichne(o, cam, (x - 0.1, YB + 0.85, z + 1.95), "m_note_aus", auf(t, 881.3, 884.3, 0.3), "r", 2.0); KG.tafel(o, "THE GERMAN TRENCH", "QUIET · NO SINGING YET", auf(t, 881.4, 884.2, 0.3))
        elif pfiff:
            self.wellen(o, q, AMBER, auf(t, 899.4, 902.6, 0.3), t, 899.4); schild(o, cam, kopf, "A WHISTLE", auf(t, 898.8, 902.6, 0.3), 190, -150, 28, AMBER, sub="ON TWO FINGERS")
        else:
            schild(o, cam, kopf, "MÖCKEL", auf(t, 905.9, 910.3, 0.3), 170, -170, 28, AMBER, sub="LIVED IN ENGLAND FOR YEARS"); schild(o, cam, (x - 0.1, YB + 0.95, z + 1.6), "ZEHMISCH", auf(t, 910.3, 913.4, 0.3), 230, -40, 24, AMBER)
            blase.zeichne(o, cam, (x - 0.1, YB + 0.45, z + 2.0), "ruf", auf(t, 910.5, 913.4, 0.3), "r", 2.0); self.wellen(o, q, AMBER, auf(t, 910.6, 913.4, 0.3), t, 910.6); KG.tafel(o, "CALLING ACROSS", "IN ENGLISH", auf(t, 910.6, 913.4, 0.3))
        return self.ende(o, n)
    def brit(self, art=0, u=0.0):
        """Britischer Infanterist nah, gleiche Machart wie die deutschen Nahfiguren (front.soldat, rund modelliert, ohne Gesicht, Kugelhaende): khaki, weiche Schirmmuetze.
        art 0 = lauscht, 1 = Haende am Mund, 2 = stuetzt sich auf die Brustwehr."""
        import gheluvelt as GH, lechfeld as LF
        kw = dict(h=1.74, nod=0.02, turn=0.35 * math.sin(0.7 * u) if art == 0 else 0.0, shoes=(0.20, 0.14, 0.09))
        if art == 1: kw.update(reach=((0.15, 0.035, 1.555), (0.15, -0.035, 1.555)), nod=-0.08)
        elif art == 2: kw.update(reach=((0.34, 0.16, 1.36), (0.34, -0.16, 1.36)), lean=0.12)
        if I.KOPF2: kw["kopf_art"] = 11 + art
        g = front.soldat(deutsch=False, muetze=False, nah=None, **kw); LF.gesicht(g, 11 + art, haar=(0.22, 0.17, 0.10)); GH.kopfzeug(g, g.Hd, "brit", r=g.hr * 1.02); return g
    def s_bnah(self, t):
        R, W = self.R, self.W; n = 0.72; y0 = 757.0; xb = float(W.bx(y0)); zf = float(W.H(xb, y0)) + 0.04 - MS.TIEF_F; z = zf + 0.5; x = xb + 0.74; pf = 901.5 < t < 906.5; ruf = t > 912.0
        t0, t1 = (883.4, 887.1) if t < 890 else ((902.0, 905.8) if pf else (912.8, 915.1)); u = sm(t, t0, t1); cam = Cam((x - 0.1, y0 + 0.3, z + 1.42), 4.0 - 0.3 * u, 62.0 - 2.0 * u, 12.0, 30.0)
        self.licht(n, True); R.lights = [((x - 1.6, y0 - 1.2, z + 2.6), 7.0, (0.34, 0.40, 0.56))] + [((self.gz - 0.4, YZ, self.zf + 1.5), 9.0, (0.9, 0.58, 0.26))]
        W.schatten((xb, y0, zf + 1.2), 60.0); self.welt(cam, t, n, reif=0.30, klar=True, wasser=0.0); self.schein((self.gz - 0.4, YZ, self.zf + 2.0), 1.0, 0.30)
        for i, (dy, art) in enumerate(((-0.75, 2), (0.15, 1 if (pf or ruf) else 0), (1.15, 0))): yy = y0 + dy; self._m("b%d" % i, self.brit(art, t + 2.0 * i), I.place(float(W.bx(yy)) + 0.74, yy, z, 0.0))
        o = Overlay(cam); kopf = (x + 0.12, y0 + 0.15, z + 1.56); q = cam.px(kopf); q = None if q is None else (q[0], q[1])
        if t < 890:
            blase.zeichne(o, cam, (x, y0 + 0.65, z + 1.95), "frage", auf(t, 884.1, 886.9, 0.3), "l", 2.2); KG.tafel(o, "THE BRITISH TRENCH", "NOBODY HERE KNOWS", auf(t, 884.2, 886.8, 0.3), farbe=KHAKI)
        elif pf: self.wellen(o, q, KHAKI, auf(t, 902.8, 905.5, 0.3), t, 902.8, 1.0); KG.tafel(o, "A WHISTLE BACK", "FROM THE BRITISH TRENCH", auf(t, 902.8, 905.5, 0.3), farbe=KHAKI)
        else: blase.zeichne(o, cam, (x, y0 + 0.15, z + 2.0), "ruf", auf(t, 913.4, 914.9, 0.25), "l", 2.0); self.wellen(o, q, KHAKI, auf(t, 913.4, 914.9, 0.25), t, 913.4, 1.0)
        return self.ende(o, n)

    # ------------------------------------------------------------------------------------------------ 5 · Laengsschnitt durch Zehmischs Bucht
    def bucht_kam(self, t):
        """Kamera des Schnittbilds der Bucht (s_bucht) als Schluessel (x, y, z, Abstand, Azimut, Hoehenwinkel, Bildwinkel) – Runde 17 auch Ziel/Start der Fahrten in s_lang1."""
        tisch = t > 850; ent = t > 900
        yc = YZ + (0.25 - 0.25 * sm(t, 824.0, 842.0) if not tisch else ((0.35 - 0.25 * sm(t, 857.0, 868.0) if t < 885 else 0.55 + 0.2 * sm(t, 892.0, 899.0)) if not ent else -0.15)); dist = (8.3 - 0.5 * sm(t, 819.0, 846.0)) if not tisch else (((8.4 - 0.7 * sm(t, 856.0, 866.0)) if t < 885 else 6.6 - 0.3 * sm(t, 892.0, 899.0)) if not ent else 8.3 - 0.4 * sm(t, 914.0, 938.0))
        return (self.gz, yc, self.zf + 1.25, dist, 270.0, 8.0, 26.0)
    def s_bucht(self, t):
        R, W = self.R, self.W; n = 0.72; gz, zf = self.gz, self.zf; tisch = t > 850; ent = t > 900
        k_ = self.bucht_kam(t); dist = k_[3]; el = k_[5]; cam = KL.schnittcam(k_[:3], dist, 270.0, el, 26.0, dist * math.cos(math.radians(el)) - (self.xc - gz), oben=-0.6); fl = 1.0 + 0.09 * math.sin(t * 6.3) + 0.05 * math.sin(t * 10.1)
        lat = (float(W.gx(763.3)) - 0.43, 763.3, zf + 1.62); lb = None; schr = (836.6 < t < 846.8) or (867.4 < t < 879.8) or (890.0 < t < 899.5); u_s = sm(t, 836.6, 837.5) if t < 850 else (sm(t, 867.4, 868.3) if t < 885 else 1.0)
        def bild(c, lupe=False):
            if t >= 846.3: self.lang_welt(c, t, schnitt=True); return
            self.licht(n, True); R.lights = [((lat[0] + 0.3, lat[1], lat[2] - 0.1), 6.5, (1.0 * fl, 0.66 * fl, 0.30 * fl))] + ([(self.licht_t, 5.5, (0.95 * fl, 0.62 * fl, 0.28 * fl))] if tisch else [])
            if not lupe: W.schatten((gz, YZ, self.zz), 60.0)
            R.ao_rad, R.ao_k = 0.30, 0.70                                                                             # Runde 15 (Nutzer 1:02 „Schatten auf der Wand sehr komisch“): kein russiger Umgebungsverdeckungs-Hof um die Figuren an der Grabenwand (wie ab 846,8 in NB.zeichne)
            self.welt(c, t, n, reif=0.26, klar=True, wasser=0.0); R.draw(self.m_schnitt); R.draw(W.m_laterne, I.place(lat[0], lat[1], lat[2], 0.0, 1.0), emis=1.4)
            if tisch:
                R.draw(self.m_tisch); R.draw(self.m_sitz, self.M_sitz)
                for i, p in enumerate(self.tk): self.schein(p, 0.7 + 0.2 * math.sin(t * 7.0 + i), 0.03)
            else: R.draw(self.m_posten, I.place(float(W.gx(762.6)) - 0.74, 762.6, zf + 0.5, math.pi))
            # Zehmisch
            if not tisch: zp = (self.xf, 764.35, -0.75)
            elif not ent: zp = (self.xf, 765.72, -1.25)
            else: zp = (self.xf, 765.25, -1.40)
            art = "schreib" if (schr and u_s > 0.5) else ("rede" if 865.3 < t < 867.3 else "steh"); self._m("z", self.zehm(art, t, turn=0.25 if art == "steh" else 0.0), I.place(zp[0], zp[1], zf, zp[2])); self.zp = zp
            # Moeckel und Huss
            if tisch:
                v = sm(t, 914.8, 917.6) if ent else 0.0; g = sm(t, 939.7, 941.0) if ent else 0.0
                for i, (y0, y1, d0, d1, art_) in enumerate(((763.10, 763.95, -0.10, -0.04, 2), (762.55, 763.30, 0.0, 0.0, 4))):
                    gi = ease(ramp(g, 0.0 + 0.25 * i, 0.75 + 0.25 * i)); y = y0 + (y1 - y0) * v + (763.35 - 0.62 * i - (y0 + (y1 - y0) * v)) * gi; x = self.xf + d0 + (d1 - d0) * v + (float(W.gx(y)) - 0.74 - self.xf - (d0 + (d1 - d0) * v)) * gi; z = zf + 0.5 * ease(ramp(gi, 0.2, 0.8))
                    w = 1.35 + (math.pi - 1.35) * gi; st = 0.5 * math.sin(math.pi * min(1.0, v * 1.0)) * (v < 1) + 0.6 * math.sin(math.pi * gi)
                    kw = dict(reach=(None, (0.36, -0.12, 1.30 + 0.04 * math.sin(t * 2.2)))) if (i == 0 and 917.4 < t < 921.5) else {}
                    f = MS.landser(None, rucksack=False, nah=True, art=art_, step=st, h=1.73 + 0.04 * i, **NFG, **kw); self._m("m%d" % i, f, I.place(x, y, z, w))
                    if i == 0: self.p_moe = (x, y, z + 1.3)
        if schr and u_s > 0 and t < 850:
            zp = (self.xf, 764.35, -0.75); c2 = Cam((zp[0] + 0.24, zp[1] - 0.12, zf + 1.24), 1.5, 232.0, 38.0, 30.0); bild(c2, True); lb = self.lbild()
        bild(cam)
        o = Overlay(cam); self.bucht_ov(o, cam, t, lb); return self.ende(o, n)
    def bucht_ov(self, o, cam, t, lb=None):
        R, W = self.R, self.W; n = 0.72; gz, zf = self.gz, self.zf; tisch = t > 850; ent = t > 900; zp = self.zp; kopf = (zp[0], zp[1], zf + 1.30)
        if not tisch:
            schild(o, cam, kopf, "LIEUTENANT KURT ZEHMISCH", auf(t, 819.7, 846.0), -150, -330, 30, AMBER, sub="24 · SAXON INFANTRY REGIMENT 134")
            # 824,1–836,3 Lehramt: Englisch und Franzoesisch – die Laender, auf die er schiessen laesst
            a = auf(t, 824.0, 836.5, 0.4)
            if a > 0:
                x0, y0 = 1300, 110; o.plate((x0 - 40, y0 - 40, x0 + 500, y0 + 520), 0.86 * a); self.zeile(o, (x0, y0 - 18), "BEFORE THE WAR · STUDENT TEACHER", a, HELL, 18, fnt="Inter-Medium.otf")
                for i, (s, col, land) in enumerate((("ENGLISH", (38, 58, 110), "BRITAIN"), ("FRENCH", (120, 40, 44), "FRANCE"))):
                    k = a * ramp(t, 825.6 + 1.0 * i, 826.0 + 1.0 * i); x = x0 + 240 * i; o.plate((x, y0 + 30, x + 200, y0 + 250), k, fill=col, border=(200, 190, 160)); o.line([(x + 22, y0 + 34), (x + 22, y0 + 246)], (200, 190, 160), 3.0, k * 0.7)
                    o.text((x + 111, y0 + 110), s, "Inter-Bold.otf", 26, (236, 228, 202), k, "m", 1.5, shadow=False); o.line([(x + 60, y0 + 152), (x + 162, y0 + 152)], (200, 190, 160), 2.0, k * 0.7)
                    k2 = a * ramp(t, 831.2 + 0.9 * i, 831.6 + 0.9 * i); self.pfeil(o, (x + 100, y0 + 262), (x + 100, y0 + 330), HELL, k2); f_ = ramp(t, 834.0, 834.6); cl = tuple(int(HELL[j] + (ROT[j] - HELL[j]) * f_) for j in range(3))
                    o.plate((x, y0 + 340, x + 200, y0 + 400), k2, border=cl); o.text((x + 100, y0 + 352), land, "Inter-Bold.otf", 24, cl, k2, "m", 1.5, shadow=False)
                k3 = a * ramp(t, 834.0, 834.6); o.text((x0 + 220, y0 + 430), "NOW: THE ENEMY", "Inter-Bold.otf", 28, ROT, k3, "m", 2.0, shadow=False)
            # 836,9–842,0 Tagebuch, Hefte nach Hause; 842,6–845,9 Stunde fuer Stunde
            e = KL.le(t, 836.9, 846.0)
            if lb is not None: KG.lupe(o, lb, (1500, 300), 200, anker=cam.px(kopf), titel="HIS DIARY", unter="ALMOST EVERY DAY", seite="u", ein=e)
            a = auf(t, 838.7, 842.4, 0.4)
            if a > 0:
                x0, y0 = 1210, 660; o.plate((x0, y0, x0 + 600, y0 + 150), 0.86 * a)
                for i in range(4):
                    u = ((t - 838.7) * 0.35 + i / 4.0) % 1.0; x = x0 + 40 + 330 * u; k = a * math.sin(math.pi * u) ** 0.5; o.plate((x, y0 + 30, x + 44, y0 + 90), k, fill=(226, 220, 198), border=(120, 110, 95), radius=3)
                x = x0 + 450; o.plate((x, y0 + 26, x + 110, y0 + 94), a, fill=PAPIER, border=(120, 110, 95), radius=3); o.line([(x + 2, y0 + 28), (x + 55, y0 + 64), (x + 108, y0 + 28)], (120, 110, 95), 2.5, a)
                self.zeile(o, (x0 + 40, y0 + 108), "LITTLE NOTEBOOKS · MAILED HOME", a, HELL, 19, fnt="Inter-Medium.otf")
            a = auf(t, 842.6, 846.2, 0.4)
            if a > 0:
                x0, x1, y0 = 1180, 1800, 730; o.plate((x0 - 40, y0 - 70, x1 + 40, y0 + 70), 0.86 * a); o.line([(x0, y0), (x1, y0)], HELL, 3.0, a); u = sm(t, 842.8, 845.8)
                for i, s in enumerate(("6 PM", "7", "8", "9", "10", "11", "12")):
                    x = x0 + (x1 - x0) * i / 6.0; k = ramp(u, i / 6.0 - 0.02, i / 6.0 + 0.04); o.line([(x, y0 - 10), (x, y0 + 10)], HELL, 3.0, a); o.text((x, y0 + 22), s, "Inter-Medium.otf", 18, AMBER if k > 0.5 else HELL, a, "m", 1.0, shadow=False)
                o.line([(x0, y0), (x0 + (x1 - x0) * u, y0)], AMBER, 5.0, a); o.dot((x0 + (x1 - x0) * u, y0), 9, AMBER, a); self.zeile(o, (x0, y0 - 56), "24 DECEMBER · HOUR BY HOUR", a, HELL, 19, fnt="Inter-Medium.otf")
        elif not ent:
            KG.tafel(o, "CHRISTMAS EVE", "THE NEW TRENCH · A TABLE OF GIFTS", auf(t, 857.2, 861.2))
            for i, (s, t0) in enumerate((("NUTS", 861.5), ("APPLES", 862.2), ("GINGERBREAD", 862.9), ("STOLLEN", 863.9))): schild(o, cam, self.p_tisch[i], s, auf(t, t0, 865.3, 0.25), (-150, -60, 40, 130)[i], (-150, -230, -230, -150)[i], 24, TEXT)
            blase.zeichne(o, cam, (zp[0], zp[1], zf + 1.80), "ruf", auf(t, 865.5, 867.2, 0.25), "r", 1.1)
            schild(o, cam, kopf, "LT. ZEHMISCH", auf(t, 865.4, 871.2, 0.3), -170, -300, 24, AMBER, sub="WRITES THE ORDER DOWN HIMSELF" if t > 867.5 else None)
            a1 = auf(t, 893.0, 898.2, 0.4); a2 = auf(t, 895.9, 898.2, 0.3)
            if a1 > 0:
                d = 0.4 * ramp(t, 895.9, 896.5); x0, y0 = 130, 40; o.plate((x0, y0, x0 + 520, y0 + 300), 0.95 * a1 * (1 - d), fill=PAPIER, border=(150, 140, 110))
                self.zeile(o, (x0 + 260, y0 + 34), "ARMY ORDER", a1 * (1 - d), (120, 100, 70), 22, "m", "Inter-Medium.otf"); o.line([(x0 + 60, y0 + 76), (x0 + 460, y0 + 76)], (150, 140, 110), 2.0, a1 * (1 - d))
                self.zeile(o, (x0 + 260, y0 + 120), "TAKE", a1 * (1 - d), TINTE, 60, "m"); self.zeile(o, (x0 + 260, y0 + 196), "REVENGE", a1 * (1 - d), TINTE, 60, "m")
                x1 = 700; o.plate((x1, y0, x1 + 520, y0 + 300), 0.95 * a2, fill=(226, 220, 198), border=AMBER); o.line([(x1 + 260, y0 + 12), (x1 + 260, y0 + 288)], (170, 160, 130), 2.0, a2)
                self.zeile(o, (x1 + 130, y0 + 34), "HIS DIARY", a2, (120, 100, 70), 20, "m", "Inter-Medium.otf"); self.zeile(o, (x1 + 390, y0 + 110), "NOT", a2, TINTE, 54, "m"); self.zeile(o, (x1 + 390, y0 + 176), "A SHOT", a2, TINTE, 54, "m")
                for i in range(6): o.line([(x1 + 40, y0 + 90 + 30 * i), (x1 + 220, y0 + 90 + 30 * i)], (120, 110, 95), 2.0, a2 * 0.7)
            a = auf(t, 871.3, 879.4, 0.4)
            if a > 0:
                o.plate((250, 690, 1670, 1030), 0.88 * a, border=AMBER); KG_ = __import__("g_befehl"); KG_.zitat(o, t, [self.zitat[0] + self.zitat[1], self.zitat[2] + self.zitat[3], self.zitat[4]], 960, 842, 50, TEXT, a)
                o.text((960, 978), "LT. KURT ZEHMISCH · DIARY · 24 DECEMBER 1914", "Inter-Medium.otf", 18, AMBER, a * ramp(t, 872.0, 872.6), "m", 1.5, shadow=False)
        else:
            schild(o, cam, (self.p_moe[0], self.p_moe[1], self.p_moe[2]), "MÖCKEL AND HUSS", auf(t, 915.0, 919.0, 0.3), -120, -330, 26, TEXT)
            schild(o, cam, kopf, "ZEHMISCH", auf(t, 919.3, 923.0, 0.3), 110, -330, 26, AMBER, sub="THE OFFICER ON THIS SPOT")
            blase.zeichne(o, cam, (zp[0], zp[1], zf + 1.82), "nein", auf(t, 921.6, 923.0, 0.25), "l", 1.1)
            # 923,2–939,8 die zwei Wege
            for (x0, t0, t1, kopf_, col, Z) in ((90, 923.1, 939.9, "IF HE LETS THEM GO", ROT, (("ONE SHOT FROM OVER THERE", 924.6), ("TWO MEN DEAD · ON CHRISTMAS EVE", 926.7), ("AGAINST EVERY REGULATION", 929.6))),
                                                (1170, 932.0, 939.9, "IF HE HOLDS THEM BACK", HELL, (("THE WIRE", 935.4), ("THE DEAD IN FRONT OF IT", 936.2), ("TOMORROW THE SHOOTING STARTS AGAIN", 937.6)))):
                a = auf(t, t0, t1, 0.4)
                if a <= 0: continue
                o.plate((x0, 50, x0 + 660, 310), 0.88 * a, border=col); o.text((x0 + 30, 70), kopf_, "Inter-Bold.otf", 30, col, a, "l", 1.5, shadow=False); o.line([(x0 + 30, 122), (x0 + 630, 122)], col, 2.0, a * 0.6)
                for i, (s, tz) in enumerate(Z): k = a * ramp(t, tz, tz + 0.4); o.dot((x0 + 42, 162 + 48 * i), 6, col, k); o.text((x0 + 66, 146 + 48 * i), s, "Inter-Medium.otf", 23, TEXT, k, "l", 1.0, shadow=False)

    # ------------------------------------------------------------------------------------------------ 6 · die Toten vor seinem Draht; alter und neuer Graben
    def s_tote(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k5 if t < 870 else self.k5b, t); n = 0.72; self.licht(n, True); W.schatten((self.gz - 20.0, YZ, self.zz), 110.0); self.welt(cam, t, n, reif=0.26, klar=True, wasser=0.0); self.gefallene()
        o = Overlay(cam); x, y, _ = self.tote[1]; schild(o, cam, (x, y, float(W.H(x, y)) + 0.3), "THE ENGLISH DEAD", auf(t, 846.7, 850.8, 0.3) + auf(t, 887.0, 892.4, 0.3), 150, -150, 28, KHAKI, sub="SINCE 19 DECEMBER")
        schild(o, cam, (self.gz - 15.5, YZ + 4.0, self.zz + 1.0), "HIS WIRE", auf(t, 848.2, 850.8, 0.3), -150, -90, 24, TEXT)
        a = auf(t, 886.8, 892.6, 0.4)
        if a > 0:
            x0, y0, bw = 420, 150, 180; o.plate((x0 - 30, y0 - 64, x0 + 6 * bw + 30, y0 + 150), 0.86 * a)
            self.zeile(o, (x0, y0 - 46), "DECEMBER 1914", a, HELL, 18, fnt="Inter-Medium.otf")
            for i in range(6):
                k = ramp(t, 887.1 + 0.55 * i, 887.4 + 0.55 * i); col = ROT if i == 0 else (AMBER if i == 5 else HELL); o.plate((x0 + i * bw + 8, y0, x0 + (i + 1) * bw - 8, y0 + 120), a * (0.35 + 0.6 * k), fill=(22, 28, 42), border=col if k > 0 else (52, 66, 90))
                o.text((x0 + (i + 0.5) * bw, y0 + 16), str(19 + i), "Inter-Bold.otf", 44, col, a * (0.3 + 0.7 * k), "m", 1.0, shadow=False)
                if i in (0, 5): o.text((x0 + (i + 0.5) * bw, y0 + 80), ("ATTACK", "TONIGHT")[i == 5], "Inter-Medium.otf", 18, col, a * k, "m", 1.2, shadow=False)
        return self.ende(o, n)
    def s_oben(self, t):
        R, W = self.R, self.W; cam = MS.fahrt(self.k6, t); n = 0.70; self.licht(n, True); W.schatten((self.gz, 760.0, self.zz), 90.0)
        lp = (self.gz + 3.5, 762.0, self.zz + 1.3); R.lights = [(lp, 11.0, (0.9, 0.58, 0.26))]
        self.welt(cam, t, n, reif=0.26, klar=True, wasser=0.0); R.draw(self.m_alt); R.draw(W.m_laterne, I.place(lp[0], lp[1], lp[2] - 0.25, 0.0, 1.0), emis=1.4)
        for i, (y, ph) in enumerate(((756.4, 0.0), (758.0, 0.37), (759.5, 0.71))):
            x = float(W.gx(y)); z = float(W.H(x, y)) + 0.04 - MS.TIEF_F; u = (t * 0.33 + ph) % 1.0; self._m("g%d" % i, MS.graeber(u, art=3 + i), I.place(x + 0.15, y, z, math.pi))
            if 0.55 < u < 0.95: v = (u - 0.55) / 0.4; R.draw(W.m_klumpen, I.place(x - 0.6 - 1.1 * v, y + 0.1, z + 1.5 + 1.6 * v * (1 - v) + 0.4 * v, 0.0, 1.0))
        o = Overlay(cam); y = 761.0; x = float(W.gx(y)) + 9.5; schild(o, cam, (x, y, float(W.H(x, y)) + 0.2), "THE OLD TRENCH", auf(t, 851.2, 856.4, 0.3), 150, -90, 26, HELL, sub="SUNK INTO THE MUD")
        y = 758.0; x = float(W.gx(y)); schild(o, cam, (x, y, float(W.H(x, y)) + 0.6), "THE NEW TRENCH", auf(t, 853.4, 856.4, 0.3), -150, -150, 26, AMBER, sub="DUG IN TWO DAYS")
        return self.ende(o, n)

    # ------------------------------------------------------------------------------------------------ Runde 12 · EINE Einstellung von 846,3 bis in n_begegnung
    def lang_welt(self, c, t, schnitt=False, zr=None):
        """Welt ab 846,3 s, gleich wie n_begegnung (st_yvon/Buehne): Licht stetig von m- zu n-Werten (880–935), Reif 0,26 -> 0,36, EIN Schattenausschnitt,
        Zehmischs Bucht (Tisch erscheint im Zeitraffer), Moeckel/Huss (NB.Leute.sachse), Nachbarbucht YM, die zwei Englaender. -> Zehmisch (x, y, Winkel)"""
        R, W = self.R, self.W; n = 0.72; kenv = sm(t, 880.0, 935.0); reif = 0.26 + 0.10 * kenv; tk = sm(t, 851.0, 853.5)
        L = NB.bucht_lichter(W, t); L[1] = (L[1][0], L[1][1], tuple(v * tk for v in L[1][2]))
        if t > 937.0: L.append(NB.folgelicht(self.KEYS, t, sm(t, 937.0, 940.0)))
        W.licht(n); SY.env(R, kenv); R.lights = L[:4]; tag = 0.0
        if zr is not None: tag = self.zr_env(zr)
        self._tag = tag
        if tag <= 0.0: self.NB.schatten(0)
        else: R.sonne([]); W._schatten = None                                                                        # Zeitraffer bei Tag: ohne Schattenkarte (Mondschatten wird danach neu gerechnet)
        n = n * (1.0 - tag); self.welt(c, t, n, reif=reif, klar=True, wasser=0.0); self.NB.zeichne(t, c, 0, reif=reif)
        if schnitt: R.draw(self.m_schnitt)
        self._i_bucht = len(R._rec) if R._rec is not None else None; zp = self.bucht_zeichnen(t); al = sm(t, 851.0, 853.0)
        if al < 0.999: R.draw(self.m_posten, I.place(float(W.gx(762.6)) - 0.74, 762.6, self.zf + 0.5, math.pi), alpha=1 - al)
        km = self.sachse(0, t, al); self.sachse(1, t, al); self.k_moe = km
        if km is not None: self.p_moe = (km[0], km[1], km[2] - 0.45)
        self.gruppe_dt(t, zehm=False); [self.englaender(k, t) for k in (0, 1)]; self._i_bucht_e = len(R._rec) if R._rec is not None else None
        if 848.0 < t < 857.0: self.schanzer(t)
        self.NB.schein(c, t); self.bucht_schein(t); self.zp = zp; return zp
    def schanzer(self, t):
        """Zeitraffer 850–855,6: der neue Graben wird gegraben – vier Schanzer werfen Erde hinaus, zwei tragen Schlamm in Eimern ueber die Rueckwand."""
        R, W = self.R, self.W; tl = NB.trap(t, 850.0, 855.6, 7.0, 0.8); al = sm(t, 848.6, 849.6) * (1 - sm(t, 855.4, 856.6))
        for i, (y, ph) in enumerate(((754.8, 0.55), (756.4, 0.0), (758.0, 0.37), (759.5, 0.71))):
            x = float(W.gx(y)); z = float(W.H(x, y)) + 0.04 - MS.TIEF_F; u = (t * 0.33 + tl + ph) % 1.0; self.nah("g%d" % i, MS.graeber, x + 0.15, y, math.pi, z=z, alpha=al, u=round(u, 2), art=3 + i)
            if 0.55 < u < 0.95: v = (u - 0.55) / 0.4; R.draw(W.m_klumpen, I.place(x - 0.6 - 1.1 * v, y + 0.1, z + 1.5 + 1.6 * v * (1 - v) + 0.4 * v, 0.0, 1.0), alpha=al)
        for i, (y, ph) in enumerate(((753.4, 0.1), (757.2, 0.6))):
            x = float(W.gx(y)) + 0.05; z = float(W.H(x, y)) + 0.04 - MS.TIEF_F; u = (t * 0.25 + 0.8 * tl + ph) % 1.0; self.nah("e%d_m" % i, lambda u, art: MS.eimerfigur(u, art)[0], x, y, 0.0, z=z, alpha=al, u=round(u, 2), art=6 + i)
            if 0.50 < u < 0.86: v = (u - 0.50) / 0.36; R.draw(W.m_klumpen, I.place(x + 0.6 + 1.0 * v, y, z + 1.7 + 0.5 * v - 1.6 * v * v, 0.0, 0.8), alpha=al)
    def bnah_lupe(self, t):
        """Gegenschuss britischer Graben (y 757) als Lupe (frueher eigene Einstellung s_bnah): Frage, Pfiff zurueck, Antwort."""
        R, W = self.R, self.W; n = 0.72; y0 = 757.0; xb = float(W.bx(y0)); zf = float(W.H(xb, y0)) + 0.04 - MS.TIEF_F; z = zf + 0.5; x = xb + 0.74; pf = 901.5 < t < 906.5; ruf = t > 912.0
        t0, t1 = (883.4, 887.1) if t < 890 else ((902.0, 905.8) if pf else (912.8, 915.1)); u = sm(t, t0, t1); cam = Cam((x - 0.1, y0 + 0.3, z + 1.42), 4.0 - 0.3 * u, 62.0 - 2.0 * u, 12.0, 30.0); kenv = sm(t, 880.0, 935.0)
        W.licht(n); SY.env(R, kenv); R.lights = [((x - 1.6, y0 - 1.2, z + 2.6), 7.0, (0.34, 0.40, 0.56))]; self.NB.schatten(0)
        self.welt(cam, t, n, reif=0.26 + 0.10 * kenv, klar=True, wasser=0.0); self.NB.zeichne(t, cam, 0, reif=0.26 + 0.10 * kenv)
        for i, (dy, art) in enumerate(((-0.75, 2), (0.15, 1 if (pf or ruf) else 0), (1.15, 0))): yy = y0 + dy; self._m("b%d" % i, self.brit(art, t + 2.0 * i), I.place(float(W.bx(yy)) + 0.74, yy, z, 0.0))
        self.NB.schein(cam, t); o = Overlay(cam); kopf = (x + 0.12, y0 + 0.15, z + 1.56); q = cam.px(kopf); q = None if q is None else (q[0], q[1])
        if t < 890: blase.zeichne(o, cam, (x, y0 + 0.65, z + 1.95), "frage", auf(t, 884.1, 886.9, 0.3), "l", 2.2)
        elif pf: self.wellen(o, q, KHAKI, auf(t, 902.8, 905.5, 0.3), t, 902.8, 1.0)
        else: blase.zeichne(o, cam, (x, y0 + 0.15, z + 2.0), "ruf", auf(t, 913.4, 914.9, 0.25), "l", 2.0); self.wellen(o, q, KHAKI, auf(t, 913.4, 914.9, 0.25), t, 913.4, 1.0)
        return KL.quad(R.end(o.im if o.used else None, bloom=0.5, thr=0.9, vig=0.0, fade=1.0))
    def zr_env(self, h):
        """Licht zur Ortszeit h (Stunden ab Mitternacht des ersten Tages) im Zeitraffer: Sonne nach Stand (Breite 50,75 Grad, 23. 12.: Aufgang ~SO,
        Untergang ~SW, mittags 16 Grad hoch), Tag/Daemmerung/Nacht stetig aus den Nachtwerten (SY.env) gemischt; Wolken ziehen schnell. -> Taganteil 0..1"""
        E = self.R.env; alt, sv = sonne(h); w = sm(alt, -10.0, 6.0); tief = 1.0 - sm(alt, 2.0, 14.0); dm = math.exp(-(alt / 5.0) ** 2)
        mix = lambda a, b, k: tuple(float(x + (y - x) * k) for x, y in zip(a, b))
        sc = mix((0.98, 0.90, 0.78), (1.00, 0.62, 0.38), tief)
        TAG = dict(sunCol=sc, skyCol=(0.56, 0.62, 0.74), gndCol=(0.30, 0.30, 0.31), fogCol=mix((0.66, 0.70, 0.76), (0.86, 0.62, 0.46), 0.7 * dm), zenith=(0.30, 0.44, 0.66))
        for k_, v in TAG.items(): E[k_] = mix(E[k_], v, w)
        E["fogCol"] = mix(E["fogCol"], (0.46, 0.30, 0.30), 0.35 * dm * (1 - w))                                     # Daemmerungsrot am Horizont
        mo = np.asarray(SY.FEST["sunDir"], float); mo /= np.linalg.norm(mo); a = sm(alt, -7.0, 0.0); d = mo * (1 - a) + sv * a; E["sunDir"] = tuple(d / np.linalg.norm(d))
        E["stars"] = 1.0 - sm(alt, -12.0, -4.0); E["glut"] = sm(alt, -1.5, 0.8) * 0.85
        tau = (h - ZR_H[0]) / (ZR_H[1] - ZR_H[0]); E["wolken"] = 0.48 * w; E["wgrau"] = 0.25 + 0.30 * (h > 24.0 + 17.0); E["wind"] = (2.6 * tau, 0.9 * tau)
        return float(a * w) if alt > -7.0 else 0.0
    def zr_stunde(self, t):
        """Filmzeit -> Ortszeit im Zeitraffer 851,4–856,2 (weich an- und auslaufend; tags langsamer als nachts)."""
        u = NB.trap(t, 851.4, 856.2, 1.0, 0.6); S, Hh = self.zr_tab; return float(np.interp(u, S, Hh))
    def s_lang1(self, t):
        """846,3–859,8 (Runde 17): aus dem Schnittbild hinaus ueber die Toten vor dem Draht -> ruhig hinauf zum Himmel im Westsuedwesten -> ZEITRAFFER
        851,4–856,2: zwei Tage, die Sonne geht zweimal im Suedwesten unter (Uhr-Zeichen), Wolken ziehen -> ohne Blende hinab ins Schnittbild der Bucht."""
        R, W = self.R, self.W; h = self.zr_stunde(t); k_ = self.bucht_kam(t)
        cam = Cam(k_[:3], k_[3], k_[4], k_[5], k_[6]) if t >= L1_ENDE else MS.fahrt(self.k_l1, t)
        cam, an = NB.schnitt_cam(cam, self.xc, W)                                                                     # Runde 17: Schnittbild am Anfang/Ende der Fahrt (Nahebene in der Schnittflaeche)
        self.lang_welt(cam, t, schnitt=an, zr=h); o = Overlay(cam); x, y, z = self.NB.T.ort(1); tag = self._tag
        schild(o, cam, (x, y, z + 0.3), "THE ENGLISH DEAD", auf(t, 846.7, 850.6, 0.3), 190, -130, 28, KHAKI, sub="SINCE 19 DECEMBER")
        schild(o, cam, (self.gz - 15.5, YZ + 4.0, self.zz + 1.0), "HIS WIRE", auf(t, 848.2, 850.6, 0.3), 110, -50, 24, TEXT)
        SY.uhr(o, auf(t, 851.2, 856.4, 0.3), 1.2 * h); KG.tafel(o, "A NEW TRENCH", "THE OLD ONE HAS SUNK INTO THE MUD · DUG IN TWO DAYS", auf(t, 851.3, 856.3, 0.4))
        if t > 856.4: self.bucht_ov(o, cam, t, None)                                                                  # Runde 17: Tafel/Schilder der Bucht schon waehrend der Fahrt hinab
        return self.ende(o, 0.72 * (1.0 - tag))
    def s_lang(self, t):
        """877,0–941,2 EINE Fahrt (Liste NB.lang_keys, laeuft in n_begegnung weiter): Schnittbild -> beide Graeben -> die Toten, Kalender -> zurueck in die Bucht
        (Befehl/Tagebuch, Pfiff, Ruf, Entscheidung) -> mit Moeckel und Huss ueber die Brustwehr. Der britische Graben antwortet in einer Lupe oben links."""
        R, W = self.R, self.W; cam = MS.fahrt(self.KEYS, t); an = False; gz, zz = self.gz, self.zz
        cam, an = NB.schnitt_cam(cam, self.xc, W)
        lb = None; e = 0.0; tl = None
        for (a, b, ti, un) in ((883.9, 887.0, "THE BRITISH TRENCH", "NOBODY HERE KNOWS"), (902.4, 905.7, "A WHISTLE BACK", "FROM THE BRITISH TRENCH"), (913.0, 915.1, "AN ANSWER", "FROM THE BRITISH TRENCH")):
            if a < t < b: e = auf(t, a, b, 0.35); lb = self.bnah_lupe(t); tl = (ti, un)
        self.lang_welt(cam, t, schnitt=an); self.lampenschatten(t); o = Overlay(cam)
        a = auf(t, 879.6, 883.2, 0.4)
        if a > 0:
            pg = (gz - 1.5, YZ + 6.0, zz + 0.9); pb = (self.bz + 1.5, YZ + 6.0, zz + 0.9)
            schild(o, cam, pg, "GERMAN TRENCH", a, 120, -190, 26, GRAU, dot=False); schild(o, cam, pb, "BRITISH TRENCH", a, -120, -190, 26, KHAKI, dot=False); schild(o, cam, (self.mi, YZ + 6.0, zz + 0.3), "NO MAN'S LAND", a, 0, 120, 24, HELL, dot=False)
        blase.zeichne(o, cam, (gz - 0.4, YZ + 0.5, zz + 1.0), "m_note_aus", auf(t, 881.3, 884.3, 0.3), "r", 1.6); KG.tafel(o, "THE GERMAN TRENCH", "QUIET · NO SINGING YET", auf(t, 881.4, 884.2, 0.3))
        x, y, z = self.NB.T.ort(1); schild(o, cam, (x, y, z + 0.3), "THE ENGLISH DEAD", auf(t, 887.0, 892.4, 0.3), 150, -150, 28, KHAKI, sub="SINCE 19 DECEMBER")
        a = auf(t, 886.8, 892.6, 0.4)
        if a > 0:
            x0, y0, bw = 420, 150, 180; o.plate((x0 - 30, y0 - 64, x0 + 6 * bw + 30, y0 + 150), 0.86 * a); self.zeile(o, (x0, y0 - 46), "DECEMBER 1914", a, HELL, 18, fnt="Inter-Medium.otf")
            for i in range(6):
                k = ramp(t, 887.1 + 0.55 * i, 887.4 + 0.55 * i); col = ROT if i == 0 else (AMBER if i == 5 else HELL); o.plate((x0 + i * bw + 8, y0, x0 + (i + 1) * bw - 8, y0 + 120), a * (0.35 + 0.6 * k), fill=(22, 28, 42), border=col if k > 0 else (52, 66, 90))
                o.text((x0 + (i + 0.5) * bw, y0 + 16), str(19 + i), "Inter-Bold.otf", 44, col, a * (0.3 + 0.7 * k), "m", 1.0, shadow=False)
                if i in (0, 5): o.text((x0 + (i + 0.5) * bw, y0 + 80), ("ATTACK", "TONIGHT")[i == 5], "Inter-Medium.otf", 18, col, a * k, "m", 1.2, shadow=False)
        km = self.k_moe; q = cam.px(km) if km is not None else None; q = None if q is None else (q[0], q[1])
        self.wellen(o, q, AMBER, auf(t, 899.4, 902.6, 0.3), t, 899.4); schild(o, cam, km, "A WHISTLE", auf(t, 898.8, 902.6, 0.3), 300, -40, 28, AMBER, sub="ON TWO FINGERS")
        schild(o, cam, km, "MÖCKEL", auf(t, 905.9, 910.3, 0.3), 300, -40, 28, AMBER, sub="LIVED IN ENGLAND FOR YEARS"); zp = self.zp; schild(o, cam, (zp[0], zp[1], self.zf + 1.6), "ZEHMISCH", auf(t, 910.3, 913.4, 0.3), 230, -40, 24, AMBER)
        blase.zeichne(o, cam, (km[0] + 0.1, km[1], km[2] + 0.4), "ruf", auf(t, 910.5, 913.4, 0.3), "r", 1.6); self.wellen(o, q, AMBER, auf(t, 910.6, 913.4, 0.3), t, 910.6); KG.tafel(o, "CALLING ACROSS", "IN ENGLISH", auf(t, 910.6, 913.4, 0.3))
        if lb is not None:
            y0 = 757.0; xb = float(W.bx(y0)); KG.lupe(o, lb, ((300, 330) if t < 890 else (990, 300)), 205, anker=cam.px((xb + 0.8, y0, float(W.H(xb, y0)) + 0.6)), titel=tl[0], unter=tl[1], seite="u", ein=e)   # ueber dem Tisch: Moeckel links, Zehmisch rechts bleiben frei
        self.bucht_ov(o, cam, t, None)
        try: return self.ende(o, 0.72)
        finally: R.sh_aus = R.sh_amb = 0.0; R.shadow(None)
    def lampenschatten(self, t):
        """Runde 16 (Nutzer 15:12: an der Wand fehlen die Schatten der Figuren, sie wirken aufgeklebt – seit Runde 15 der russige AO-Hof weg ist):
        die Laterne (Licht 0) wirft weiche Schatten der Figuren und des Gabentischs auf Wand, Auftritt und Sohle (drei.Renderer.shadow + sh_aus,
        Innenlicht bleibt aus, Mondlicht/Reif unveraendert). Schattenwerfer = alles, was in dieser Einstellung nach der Welt in der Bucht gezeichnet
        wird (Figuren im eigenen Raum, Tisch), ohne die Laterne selbst. Ein- und ausgeblendet, waehrend die Kamera weit oben ist (879,5–884) bzw.
        bevor sie der Kletterei folgt (935,5–939,5) – n_begegnung hat keine Lampenschatten, an der Grenze 941,2 springt so nichts."""
        R, W = self.R, self.W; k = sm(t, 879.5, 884.0) * (1.0 - sm(t, 935.5, 939.5)); i0, i1 = getattr(self, "_i_bucht", None), getattr(self, "_i_bucht_e", None)
        if k <= 0.0 or R._rec is None or i0 is None or i1 is None: R.sh_aus = R.sh_amb = 0.0; R.shadow(None); return
        lp = np.asarray(NB.bucht_lichter(W, t)[0][0], float); wf = []
        for op in R._rec[i0:i1]:
            if op[0] != "d": continue
            _, mesh, M, kw, st = op
            if mesh[1] != 0 or mesh[0] is W.m_laterne[0] or kw["alpha"] < 0.999 or kw["emis"] > 1.05 or kw["lit"] < 0.5 or not kw["depth_write"] or kw["depth_only"] or kw["count"] is not None: continue
            if M is not None and float(np.linalg.norm(np.asarray(M, float)[:3, 3] - lp)) > 6.0: continue
            wf.append((mesh, np.eye(4) if M is None else np.asarray(M, float)))
        d = np.array((-0.25, -0.35, -1.0)); R.shadow(tuple(lp), wf, dir=tuple(d / np.linalg.norm(d)), fov=170.0, soft=0.07, far=12.0, size=2048); R.sh_aus = 1.0 * k; R.sh_amb = 0.45 * k
    def s_rest(self, t):
        if t < L1_ENDE: return self.s_lang1(t)
        if t < L1_ENDE + 0.5:                                                                                         # Runde 17: keine Blende zwischen zwei Orten mehr – nur der Wechsel der Bildquelle bei GLEICHER Kamera (Zeitraffer-Licht -> Nacht)
            w = ease((t - L1_ENDE) / 0.5); A = self.s_lang1(t).astype(np.float32); Bb = self.s_bucht(t).astype(np.float32); return (A * (1 - w) + Bb * w + 0.5).astype(np.uint8)
        if t < 877.0: return self.s_bucht(t)
        return self.s_lang(t)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        import lageplan; im = self._frame(t); ta = t + self.A0
        a = auf(ta, 781.0, 787.0, 0.7)                                                                    # Runde 12 (Nutzer 0:07): der Weg von der Front zurueck ins Dorf, im Frontabschnitt
        if a > 0.004: im = lageplan.abschnitt(im, a, ta, "dorf", weg=list(reversed(lageplan.A_LAUF)) + [lageplan.A_DORF], u=ramp(ta, 781.6, 785.8), name="BACK TO MESSINES", unter="23 DEC 1914 · OUT OF THE LINE")
        a = auf(ta, 797.4, 800.0, 0.5)                                                                    # 0:21: herangezoomt – das Dorf hinter der Linie
        if a > 0.004: im = lageplan.abschnitt(im, a, ta, "dorf", name="MESSINES", unter="23 DEC 1914 · RESERVE IN THE VILLAGE")
        return im
    def _frame(self, t):
        self.R.ao_rad, self.R.ao_k = 0.9, 1.0                                                                       # Vorgabe je Bild (s_bucht/NB.zeichne setzen eigene Werte)
        t = t + self.A0; S = (self.s_draht, self.s_marsch, self.s_kloster, self.s_feld, self.s_bucht, self.s_rest); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if abs(t - m) < d:
                w = ease((t - (m - d)) / (2 * d)); A = S[k](t).astype(np.float32); B = S[k + 1](t).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[sum(1 for (m, _) in SCHNITT if t >= m)](t)
        f = ramp(t, self.A0 + 0.02, self.A0 + 0.42)                                                       # Runde 12: keine Abblende am Ende – die Fahrt laeuft in n_begegnung weiter
        if f < 0.999: a = (a.astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
