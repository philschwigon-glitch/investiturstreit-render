"""Weihnachtsfrieden 1914 – Abschnitt „Stimmen“ (Filmzeit 607,8–777,2 s; t in frame() ist szenenlokal, ta = t + A0 = Filmzeit = Sekunde der
Sprecherdatei v2).  python3 l_stimmen.py [--still t] [--range a b]

GEMESSENE ZEITLEISTE (Satzanfaenge aus pausen.json; v2 = Untertitelzeit + 1,65 s) und was das Bild dazu zeigt:
 A 607,8–615,9  „there's one rule … down here: lift your head above the edge in daylight (612,5) and you're dead (614,75)“
                Schnittbild Wenzls Bucht (wie in k_linie): rote Kante in Hoehe der Brustwehr; ein Kamerad hebt eine Muetze am Stock ueber die
                Kante – bei „dead“ fliegt sie weg (kein Mensch wird getroffen).
   616,2–626,4  „over there snipers are waiting … over here too (619,6) · twice a day the artillery fires, around lunchtime and at dinner“
                Blick von oben die Linien entlang nach Norden: zwei rote Visierlinien (erst von drueben, dann von hueben); Einschlaege hinter
                beiden Linien, zwei Uhren (Mittag, Abend); es daemmert.
 B 626,4–634,5  „and still: they're so close that they can hear each other (627,25): voices (630,1), spades (631,1), in the evening singing (632,4)“
                Abend ueber dem Niemandsland: Schallboegen und Blasen (Ruf, Spaten, Note) von beiden Seiten.
 C 634,5–647,0  „the enemy was a word in the newspaper (634,55) · a face on a train (637,35) · an order (640,25) · the reason for the dead (641,76) ·
                now he's a voice in the dark (644,5)“ – die Feind-Kette als Reihe von fuenf Zeichen ueber dem dunklen Niemandsland.
 D 647,0–651,7  „Wenzl isn't allowed to see him (647,3). for that he'd have to lift his head (649,5)“ – Schnittbild bei Nacht: Wenzl unter der
                roten Kante, die Stimme kommt ueber die Brustwehr; sein Blick endet an der Kante.
 E 651,7–657,5  „over there it's the same mud (651,9) · a little way south, by a wood the British call Plug Street (655,0)“ – der englische Graben
                von oben; Karte Messines–Ploegsteert, Weg nach Sueden, Wald, „PLUG STREET“, London Rifle Brigade (658,7).
   657,5–682,9  „one of its riflemen is Henry Williamson (660,5) · he's 19 … an office clerk (663,4) · in mid December he writes to his mother
                (667,5) · two days and nights in almost a meter of mud and water and slept standing up (669,75) · standing for 50 hours in
                the little river back home (676,8)“ – Schnittbild englischer Graben am Waldrand, Wasser bis zur Huefte; Zeitraffer Tag/Nacht
                (2 Tage, 2 Naechte); Lupe: der Buerogehilfe steht im Bach daheim.
 F 682,9–694,7  „one man in the regiment is having a different December (682,9) · the man from the 1st company … (686,3) · dispatch runner with the
                regimental staff since November (690,9)“ – ein Mann von HINTEN (kein Name, kein Gesicht) geht auf einen Hof zu.
   694,7–704,4  „the staff sits in a farmhouse a few hundred meters outside the village (694,85) · he carries orders forward and reports back
                (699,05) · but he isn't standing in water (702,05)“ – von oben: Hof, Dorf, sein Weg zum Graben; Lupe: Wenzl im Wasser.
   704,4–712,0  „on December 2nd he's awarded the Iron Cross (704,55) · he writes to Munich … happiest day of his life (707,8)“ – vor der Hoftuer
                (Ruecken zur Kamera); Eisernes Kreuz II. Klasse als Zeichen; Karte: Brief nach Muenchen.
 G 712,0–744,0  „further back still there are men who see this war from above (712,2) · worried about exactly this closeness (716,4) · Horace
                Smith-Dorrien (720,4) · … live and let live (725,35–733,4) · you don't shoot at breakfast time (733,6) · at night you call
                something across (735,5) · so he bans … (738,25)“ – kuehle Karte von oben: Bailleul, II. Korps; Befehlsblatt 5. 12. 1914; zwei
                Lupen (Fruehstueck, Nacht); rotes Verbot.
   744,0–754,5  „you can see his point (744,2) · Germany has invaded Belgium and is occupying the north of France (746,1) · if the soldiers stop
                fighting now it keeps what it's taken (750,57)“ – Karte: besetztes Gebiet, Front.
   754,5–760,4  „a soldier who has talked to the enemy doesn't much like shooting at him anymore“ – Nacht: Blasen hin und her, die Visierlinie
                verlischt.
 H 760,4–766,9  „two days later the Pope asks the governments for a ceasefire at Christmas (760,4) · it doesn't happen (765,4)“ – Europakarte, Rom.
 I 766,9–777,2  „on December 19th the British attack (767,0) · less than 3 kilometers south of Messines (769,9) · at a hamlet called St. Yvon
                (772,45) · they get as far as the German wire (774,8–777,1)“ – Karte; dann das Feld: sie laufen, fallen, wenige erreichen den Draht.
Uebergaben: Anfang = Aufblende aus Schwarz (0,6 s; k_linie endet mit Abblende). Ende = das Bild steht ab 776,6 still, Abblende 776,75–777,15.
ACHTUNG: „the dead stay where they fell“ wird in v2 erst 777,5–779,7 gesprochen, also NACH dem Ende dieses Abschnitts (in m_heiligabend).

BELEGT: Henry Williamson, London Rifle Brigade (1/5th London), Ploegsteert Wood („Plugstreet“), 19 Jahre, vorher Angestellter (Sun Fire Office);
Brief an die Mutter Mitte Dezember (zwei Tage und Naechte, Wasser, im Stehen geschlafen, der Fluss daheim – nach dem Sprechertext). Der Mann aus
der 1. Kompanie: seit 9. 11. 1914 Meldegaenger beim Regimentsstab R.I.R. 16, Eisernes Kreuz II. Klasse 2. 12. 1914, Brief nach Muenchen. Smith-Dorrien,
II. Korps: Weisung vom 5. 12. 1914 („live and let live“), Verbot freundschaftlichen Verkehrs und inoffizieller Waffenruhen. Papst Benedikt XV.:
Aufruf 7. 12. 1914. 19. 12. 1914: Angriff der 11. Brigade am Wald von Ploegsteert / St. Yvon; die Toten blieben zwischen den Linien.
ANNAHMEN: Die Muetze am Stock ist ein Sinnbild fuer die Regel (verbreiteter Grabentrick, fuer Wenzls Abschnitt nicht belegt). Uhren: 12 und 6 Uhr
stehen fuer „lunchtime“ und „dinner“; Einschlaege hinter BEIDEN Linien. Schallboegen, Blasen und die Zeichen der Feind-Kette sind Sinnbilder.
Williamsons Graben und das Angriffsfeld vom 19. 12. sind Abschnitte des Messines-Modells (gleiche Bauart), der Wald dahinter ist gesetzt; die
Wassertiefe folgt dem Brief. Der Bach daheim ist ein Gedankenbild (Ort nicht benannt). Der Stabshof steht im Modell 500 m suedoestlich des
Dorfkerns (Lage nach dem Sprecher „a few hundred meters outside the village“; Bauart und Umgebung angenommen); der Weg des Meldegaengers ist der
Abloesungsweg des Modells. Die Verleihung vor der Tuer ist ein Sinnbild (Ort und Ablauf nicht belegt). Karten: Linien des Modells; II. Korps in
Bailleul; besetztes Gebiet grob; Hauptstaedte als Ziele des Aufrufs vereinfacht. Zahl und Wege der Angreifer am 19. 12. sind stilisiert (kein Blut).
RUNDE 9b (Nacharbeit): Karten Messines–Ploegsteert und Bailleul mit Gelaende (`grund`): Relief aus dem Gelaendemodell (geglaettet, 4-fach
ueberhoeht, ausserhalb ±9 km ausgeblendet) – BELEGT als Hoehenform; Feldflur als Parzellen ~170 x 300 m mit Rainen – ANNAHME, sinnbildlich;
Doerfer als Haeuser entlang zweier Strassen – Lage belegt, Bauform ANGENOMMEN; Lys-Verlauf angenaehert; Gehoelze (u. a. um Wijtschate, Hill 63)
nur der Lage nach angenaehert; Landstrassen vereinfacht. Stabshof: zweites Fuhrwerk, Pfuetzen, Holzstapel, Strohhaufen, Mann auf der Bank,
Pferdehalter, ein zweiter Melder verlaesst den Hof – alles ANGENOMMENER Alltag. Nachtposten (`_posten`): Posten auf dem Auftritt, Sitzende
dazwischen (Abstaende angenommen). Gedankenbild Bach: Dezember, bedeckt, kahle Baeume, Regen. Baeume am Wald und am Hof: `dichtbaum`.
RUNDE 9e: Rauch aus Ofenrohren, Kaminen, Hof und Kochstellen nur noch als duenne Fahne (wie n_begegnung); Granatrauch bleibt.
RUNDE 9d: rote Kante in der Kopf-Aufnahme nur kurz/dezent ueber der Brustwehr; Nachtlicht 626–647 anteilig neutraler (Uebergang zur Kopf-Aufnahme).
RUNDE 9c: Karten-Feldflur nur noch als weiche Flecken ohne Raine (vorher Schachbrett), Schummerung gauss-geglaettet; Pfuetzen kleiner, Schlammwasser
mit Himmelsspiegel; 1-m-Marke an der Wasserkante; Nachtlicht in der Kopf-Nahaufnahme (647–651,7 s) neutraler, damit Feldgrau nicht blau wirkt.
RUNDE 12: kleine Karten 609–615 Sektor, 681–694 Lagekarte (Williamson, Wenzl, Regimentsstab, Weg des Melders; unten rechts). 682–685,4 Flug statt Schnitt von
Williamson zum Melder. 687–691 Tagebuch-Skizze (Zug am Rhein; KEIN erfundener Wortlaut, Zeilen unleserlich). 710–714 Kartenflug Muenchen -> Messines -> Bailleul.
726–733 Lupe: Smith-Dorrien schreibt (Raum/Moebel ANNAHME). 773–777 Angriff neu: deutsche Besatzung im Anschlag ueber der Brustwehr (ANNAHME Dichte), Briten fallen
nach tote.fall, wenige bis an den Draht; Muendungsfeuer und Erdspritzer stilisiert, kein Blut.
RUNDE 15 (Rueckmeldung Teil 2, Punkte 6–8): 681,5–684,1 Ortswechsel ueber die Karte (Williamson -> Regimentsstab als Weg, k_wechsel), echte Sicht erst ab
683,3 hinter dem Melder, ruhige Fahrt bis 687,6 (FLUG_B). 687,4–690,8 Lupe „HIS DIARY“: die Zugszene (Abteil, Schreiber wie f_fahrt) statt der Skizze;
Landschaft am Fenster sinnbildlich (ANNAHME wie abteil.py). 710,9–714,0 EIN Kartenflug Muenchen -> Flandern (flugkarte) statt Zoom-hinein/Zoom-heraus.
RUNDE 16 (Leiter, Video 10:37: „THE ENEMY“ war fast leer): 634,5–637,35 „a word in the newspaper“ als grosser Zeitungsausschnitt „Der Feind.“ in der Mitte
(DERSELBE Ausschnitt wie 1:15 aus zeitung.py – Blattname, Datum, Schlagzeile dort als ANNAHME vermerkt, kein Originalzitat, Fliesstext unleserlich); ein roter
Stiftkringel um die Schlagzeile (Sinnbild: das eine Wort); 636,0–637,35 schrumpft er in den ersten Ring der Kette und bleibt dort statt der Bueste. Rest der Kette,
Kamera, Licht und Anschluesse unveraendert.
RUNDE 17 (Rueckmeldung Teil 2, Punkte 5–7): (5) 681,5–684,1 Ortswechsel jetzt geografisch richtig: Williamson auf der Karte bei Plug Street/St. Yvon (wie
655–660), der Weg fuehrt nach NORDEN zum Regimentsstab; die kleine Lagekarte erscheint erst nach dem Wechsel und ohne Williamson-Punkt (k_wechsel, frame).
(6) Smith-Dorrien-Tafel dreizeilig, Breite aus der gemessenen Schrift; die Schreibstube (726–733) ist eine Lupe mit gelbem Strich auf Bailleul.
BELEGT/ANNAHME: Hauptquartier II. Korps in Bailleul ab 19. 11. 1914 (The Long, Long Trail, „The British II Corps in France and Flanders“); das Gebaeude ist
nicht bestimmt, der Strich zeigt auf den Ort. (7) 733–744: Lupen „BREAKFAST“ / „AT NIGHT“ kleiner (Radius 255 -> 200) und nacheinander an derselben Stelle
(Fruehstueck 733,4–735,8, Nacht ab 735,5) – neben dem Befehlsblatt steht immer nur eine Lupe; das rote Verbot (738,3) trifft die Nacht-Lupe und die Zeilen."""
import math, tote
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, front, innen as I, messines as MS, blase, lechfeld as LF, natur, volk as VK
from drei import Cam, Overlay, Geo, ramp, ease, AMBER, TEXT

ROT, GRAU, HELL, KHAKI = KG.ROT_T, KG.FELDGRAU_T, (206, 212, 224), KG.KHAKI_T
DIM = (150, 158, 172); ROT3 = (1.0, 0.16, 0.12); TINTE = (40, 44, 56); PAPIER = (228, 222, 205)
K = KG.Karte1914
MESS = (2.897, 50.765); BAILLEUL = (2.735, 50.739); YVON = (2.9045, 50.7436); MUENCHEN = (11.575, 48.137); ROM = (12.48, 41.90)
ll = lambda p: (front.LON0 + p[0] / front.MX, front.LAT0 + p[1] / front.MY)
WESTFRONT = [(2.75, 51.14), (2.93, 50.90), (3.00, 50.84), (2.90, 50.76), (2.89, 50.69), (2.80, 50.53), (2.87, 50.29), (2.68, 50.00), (2.80, 49.70), (3.00, 49.56), (3.33, 49.40), (4.05, 49.32), (4.95, 49.22), (5.42, 49.27), (5.62, 49.05),
             (5.55, 48.89), (6.05, 48.90), (6.60, 48.62), (7.05, 48.25), (7.12, 47.90), (7.18, 47.60), (7.10, 47.45)]
BESETZT_F = WESTFRONT[4:17] + [(5.90, 49.20), (5.82, 49.52), (5.47, 49.50), (4.85, 49.80), (4.88, 50.15), (4.15, 49.98), (4.22, 50.27), (3.65, 50.33), (3.28, 50.52), (3.15, 50.78), (2.92, 50.72)]   # Nordfrankreich hinter der Front (grob)
T_SCHUSS = 614.78                                                                                                   # „and you're dead“
# Mitte und halbe Dauer der weichen Ueberblendungen; halbe Dauer 0 = Wechsel unter einer deckenden Karte
FLUG_A, FLUG_B = 683.3, 687.6                                                                                    # Runde 15: echte Sicht ab 683,3 am Hof, ruhige Fahrt hinter den Melder bis 687,6
KW_EIN, KW_AUS = (681.5, 682.1), (683.3, 684.1)                                                                   # Runde 15: Ortswechsel Williamson -> Stab ueber die Karte (ein-/ausblenden)
KZ_A, KZ_B = 636.0, 637.35                                                                                       # Runde 16: der grosse Zeitungsausschnitt schrumpft in den ersten Ring der Feind-Kette
KF_A, KF_B = 710.9, 714.0                                                                                        # Runde 15: EIN durchgehender Kartenflug Muenchen -> Flandern (vorher zwei Karten, Zoom kehrte um)
SCHNITT = ((615.95, 0.45), (626.4, 0.5), (647.05, 0.45), (651.75, 0.4), (657.5, 0.0), (682.3, 0.0) if drei.LOOK else (682.9, 0.5), (694.75, 0.45), (704.45, 0.4), (708.6, 0.0), (754.0, 0.0), (761.0, 0.0))
EIN = ((621.9, 92.0, 30.0, 1.2), (622.5, 150.0, -22.0, 1.0), (623.3, -70.0, 44.0, 1.1), (623.9, 118.0, 62.0, 1.3), (624.8, -112.0, 8.0, 1.0), (625.3, 80.0, 86.0, 1.1), (625.8, -84.0, 70.0, 1.2), (626.3, 140.0, 18.0, 1.0))   # Zeit, x ab Grabenmitte, y ab YW, Groesse
HAUPT = (("BERLIN", 13.40, 52.52), ("VIENNA", 16.37, 48.21), ("PARIS", 2.35, 48.86), ("LONDON", -0.12, 51.51))

def quad(a):
    h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def sm(t, a, b): return ease(ramp(t, a, b))
def flagge(o, x, y, art, a, w=54.0):
    """Kleines Flaggen-Zeichen im Bild (nur Zuordnung, kein Gegenstand der Welt): art "gb" = Union Flag, "de" = Reichsflagge schwarz-weiss-rot."""
    if a <= 0.004: return
    h = w * 0.5; x0, y0, x1, y1 = x, y, x + w, y + h
    if art == "de":
        for k, c in enumerate(((20, 20, 22), (236, 236, 230), (200, 30, 36))): o.plate((x0, y0 + k * h / 3, x1, y0 + (k + 1) * h / 3), a, fill=c, border=c, radius=0)
    else:
        o.plate((x0, y0, x1, y1), a, fill=(10, 36, 110), border=(10, 36, 110), radius=0)
        for (p0, p1) in (((x0, y0), (x1, y1)), ((x0, y1), (x1, y0))): o.line([p0, p1], (240, 240, 240), h * 0.22, a); o.line([p0, p1], (200, 20, 40), h * 0.08, a)
        o.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], (240, 240, 240), h / 3, a); o.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], (240, 240, 240), h / 3, a)
        o.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], (200, 20, 40), h / 5, a); o.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], (200, 20, 40), h / 5, a)
    o.line([(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], (30, 30, 34), 1.5, a)
def schnittcam(target, dist, az, el, fov, h, oben=1.8):
    """Lupenkamera fuer ein Schnittbild: die Nahebene liegt in der Schnittflaeche (h = waagrechter Abstand Auge–Schnitt), alles davor faellt weg."""
    e = math.radians(el); c = Cam(target, dist, az, el, fov); c.near = max(0.3, h * math.cos(e) + (dist * math.sin(e) - oben) * math.sin(e) - 0.03); c.P = drei.perspective(fov, drei.W / drei.H, c.near, c.far); c.VP = c.P @ c.V; return c
def schild(o, cam, p, s_, a, dx, dy, size, col, **kw):
    """KG.schild, aber nie angeschnitten: naehern sich Tafel oder Ankerpunkt dem Bildrand, blendet sie stetig aus."""
    if a <= 0.004: return
    q = cam.px(p)
    if q is None: return
    w = 0.66 * size * len(s_) + 40; x0 = q[0] + dx - (w if dx < 0 else 0); a = a * ramp(min(x0, q[0]), 15.0, 110.0) * (1 - ramp(max(x0 + w, q[0]), 1810.0, 1905.0))
    KG.schild(o, p, s_, a, dx, dy, size, col, **kw)
def px2(cam, p):
    q = cam.px(p); return None if q is None else (float(q[0]), float(q[1]))
def bez(a, b, hoch=0.0, n=40):
    a, b = np.asarray(a, float)[:2], np.asarray(b, float)[:2]; m = (a + b) / 2 + np.array((-(b - a)[1], (b - a)[0])) * hoch; u = np.linspace(0, 1, n)[:, None]; return [tuple(p) for p in (1 - u) ** 2 * a + 2 * u * (1 - u) * m + u ** 2 * b]
def kreis(c, r, n=40, a0=0.0, a1=2 * math.pi): return [(c[0] + r * math.cos(a0 + (a1 - a0) * k / n), c[1] + r * math.sin(a0 + (a1 - a0) * k / n)) for k in range(n + 1)]
def flaeche(o, P, col, a):
    if a <= 0.004: return
    lay = o._layer(); QS = drei.QS; ImageDraw.Draw(lay).polygon([(x * QS, y * QS) for x, y in P], fill=(*col, int(255 * min(1.0, a)))); o.im.alpha_composite(lay); o.used = True
def gestrichelt(o, a, b, col, breite, alpha, n=9):
    a, b = np.asarray(a, float), np.asarray(b, float)
    for k in range(n): o.line([tuple(a + (b - a) * (k / n)), tuple(a + (b - a) * ((k + 0.55) / n))], col, breite, alpha)

# ---- eigene Blasen-Zeichen (nur in diesem Abschnitt angemeldet; blase.py bleibt unveraendert)
def _spaten(d, P, linie, s): linie([(-0.75, -0.85), (0.15, 0.10)], blase.TINTE); d.polygon([P(0.02, 0.22), P(0.30, -0.06), P(0.78, 0.40), P(0.62, 0.86), P(0.18, 0.72)], fill=blase.BERN)
def _note(d, P, linie, s):
    for (x, y) in ((-0.55, 0.62), (0.45, 0.42)): q = P(x, y); r = 0.27 * s; d.ellipse((q[0] - r, q[1] - r * 0.8, q[0] + r, q[1] + r * 0.8), fill=blase.BERN)
    linie([(-0.30, 0.60), (-0.30, -0.72), (0.70, -0.92), (0.70, 0.40)], blase.TINTE)
def _brief(d, P, linie, s): d.polygon([P(-1.0, -0.62), P(1.0, -0.62), P(1.0, 0.62), P(-1.0, 0.62)], fill=(250, 246, 236)); linie([(-1.0, -0.62), (1.0, -0.62), (1.0, 0.62), (-1.0, 0.62), (-1.0, -0.62)]); linie([(-1.0, -0.62), (0, 0.12), (1.0, -0.62)], blase.BERN)
def _schlaf(d, P, linie, s):
    for (x, y, g) in ((-0.55, 0.30, 0.42), (0.20, -0.30, 0.56)): linie([(x - g, y - g), (x + g, y - g), (x - g, y + g), (x + g, y + g)], blase.TINTE if g < 0.5 else blase.BERN)
def _buch(d, P, linie, s):
    d.polygon([P(-0.95, -0.55), P(0, -0.40), P(0, 0.75), P(-0.95, 0.60)], fill=(250, 246, 236)); d.polygon([P(0.95, -0.55), P(0, -0.40), P(0, 0.75), P(0.95, 0.60)], fill=(250, 246, 236))
    linie([(-0.95, -0.55), (0, -0.40), (0.95, -0.55), (0.95, 0.60), (0, 0.75), (-0.95, 0.60), (-0.95, -0.55)]); linie([(0, -0.40), (0, 0.75)])
    for y in (-0.18, 0.08, 0.34): linie([(-0.72, y - 0.04), (-0.22, y + 0.04)], blase.BERN); linie([(0.22, y + 0.04), (0.72, y - 0.04)], blase.BERN)
blase.EXTRA.update(spaten=_spaten, note=_note, brief=_brief, schlaf=_schlaf, buch=_buch)

# ---- Gelaende unter den Tiefzoom-Karten (Runde 9b): Relief aus dem Gelaendemodell, Feldflur, Doerfer, Gehoelze, Lys, Strassen
DOERFER = (((2.8980, 50.7655), 330.0), ((2.8815, 50.7855), 280.0), ((2.9045, 50.7436), 90.0), ((2.8800, 50.7270), 230.0), ((2.9530, 50.7520), 360.0), ((2.8252, 50.7453), 260.0),
           ((2.9185, 50.7275), 80.0), ((2.8530, 50.7580), 160.0), ((2.8220, 50.7700), 260.0), ((2.7720, 50.7820), 220.0), ((2.8830, 50.6870), 900.0), ((3.0080, 50.7670), 600.0), ((2.7350, 50.7390), 700.0))
LYS = ((2.835, 50.676), (2.870, 50.684), (2.905, 50.694), (2.928, 50.716), (2.940, 50.735), (2.952, 50.747), (2.975, 50.758), (3.005, 50.765), (3.040, 50.771))
GEHOELZ = (((2.8900, 50.7870), 420.0, 260.0), ((2.8760, 50.7905), 260.0, 200.0), ((2.8660, 50.7365), 380.0, 240.0), ((2.8580, 50.7790), 220.0, 160.0), ((2.9200, 50.7800), 240.0, 170.0),
           ((2.8420, 50.7600), 200.0, 140.0), ((2.9350, 50.7300), 260.0, 180.0), ((2.8150, 50.7550), 300.0, 200.0), ((2.9680, 50.7800), 220.0, 160.0))
STRASSEN = (((2.8980, 50.7655), (2.9200, 50.7600), (2.9530, 50.7520)), ((2.8980, 50.7655), (2.8530, 50.7580), (2.8252, 50.7453), (2.7350, 50.7390)), ((2.8800, 50.7270), (2.9185, 50.7275), (2.9530, 50.7520)),
            ((2.8800, 50.7270), (2.8830, 50.6870)), ((2.8252, 50.7453), (2.8800, 50.7270)), ((2.8220, 50.7700), (2.8530, 50.7580)), ((2.8220, 50.7700), (2.7720, 50.7820)), ((2.9530, 50.7520), (3.0080, 50.7670)))
def dichtbaum(r, gr=1.0):
    """Kahler Winterbaum mit dichter Krone (Runde 9b; messines.kahl hat nur 7 Aeste von der Spitze – von fern wie ein Windrad): Stamm, 14 Aeste
    ueber die obere Haelfte verteilt, je 3 Zweige, Umriss eines Laubbaums ohne Laub. Nichts duenner als 3 cm."""
    g = Geo(); c = np.array((0.17, 0.14, 0.11)); hh = r.uniform(3.6, 4.8) * gr; top = (r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2), hh); I.limb(g, (0, 0, -0.4), top, 0.24 * gr, 0.10 * gr, c, 6)
    for k in range(14):
        f = r.uniform(0.38, 1.0); z0 = hh * f; a = k * 2.399 + r.uniform(-0.3, 0.3); L = (1.4 + 2.2 * (1.0 - abs(f - 0.7))) * gr * r.uniform(0.85, 1.15); ste = 0.55 + 0.45 * f
        e = np.array((math.cos(a) * (1 - ste * 0.55), math.sin(a) * (1 - ste * 0.55), ste)); e /= np.linalg.norm(e); p0 = np.array((top[0] * f, top[1] * f, z0)); p1 = p0 + e * L; I.limb(g, tuple(p0), tuple(p1), 0.085 * gr, 0.04 * gr, c, 5)
        for j in range(3): a2 = a + r.uniform(-1.0, 1.0); q0 = p0 + e * L * r.uniform(0.45, 0.95); I.limb(g, tuple(q0), tuple(q0 + np.array((math.cos(a2) * 0.55, math.sin(a2) * 0.55, 0.85)) * L * r.uniform(0.35, 0.6)), 0.04 * gr, 0.03 * gr, c * 1.15, 4)
    return g
_DEM = {}
def _dem():
    """Gelaendemodell Messines (data/gelaende-front.npz): Hoehe und Schummerung (Licht aus Nordwest, 8-fach ueberhoeht – Flandern ist flach) einmal je Lauf."""
    if not _DEM:
        import os; d = np.load(os.path.join(drei.ROOT, "data", "gelaende-front.npz")); Z = d["z"].astype(np.float32); st = float(d["d"])
        for _ in range(3):                                                                                           # glaetten (Kastenfilter ~140 m): die 20-m-Daten sind verrauscht, die Karte zeigt nur die grossen Formen
            for ax in (0, 1): c = np.cumsum(np.pad(Z, [(4, 3) if a == ax else (0, 0) for a in (0, 1)], mode="edge"), axis=ax, dtype=np.float64); Z = ((np.take(c, range(7, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 7), axis=ax)) / 7.0).astype(np.float32)
        gy, gx = np.gradient(Z * 4.0, st)
        n = np.stack([-gx, -gy, np.ones_like(Z)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.array((-0.57, 0.57, 0.59)); L /= np.linalg.norm(L); sh = n @ L - L[2]
        _DEM.update(Z=Z, sh=sh.astype(np.float32), r=float(d["r"]), d=st, z0=float(np.percentile(Z, 5)), z1=float(np.percentile(Z, 99)))
    return _DEM
def _rasch(x, y, zelle, seed):
    gx, gy = x / zelle, y / zelle; ix, iy = np.floor(gx), np.floor(gy); fx, fy = gx - ix, gy - iy; fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    hs = lambda i, j: (np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453) % 1.0
    return (hs(ix, iy) * (1 - fx) + hs(ix + 1, iy) * fx) * (1 - fy) + (hs(ix, iy + 1) * (1 - fx) + hs(ix + 1, iy + 1) * fx) * fy
def _gauss(A, sig):
    """weiches Glaetten (Gauss, getrennt in x und y) fuer die Kartenebenen – keine Block- oder Stufenkanten."""
    k = np.exp(-0.5 * (np.arange(-int(3 * sig), int(3 * sig) + 1) / sig) ** 2); k /= k.sum(); h = len(k) // 2
    B = np.pad(A, ((h, h), (0, 0)), mode="edge"); A = sum(k[i] * B[i:i + A.shape[0]] for i in range(len(k)))
    B = np.pad(A, ((0, 0), (h, h)), mode="edge"); return sum(k[i] * B[:, i:i + A.shape[1]] for i in range(len(k)))
def grund(o, px, a, haeuser=True):
    """Gelaende unter eine Karte legen (px = Kartenfunktion lon, lat -> Bildpunkt): weiche Schummerung, Hoehe leicht warm, Feldflur als Flecken,
    Gehoelze, Doerfer (Haeuser bzw. Flecken), Lys, Landstrassen. Ausserhalb des Gelaendemodells (±9 km um Messines) blendet das Relief weich aus."""
    if a <= 0.004: return
    D = _dem(); p0 = np.array(px(2.90, 50.75), float); sx = (px(2.91, 50.75)[0] - p0[0]) / 0.01; sy = (px(2.90, 50.76)[1] - p0[1]) / 0.01
    nx, ny = 960, 540; X, Y = np.meshgrid((np.arange(nx) + 0.5) * 1920.0 / nx, (np.arange(ny) + 0.5) * 1080.0 / ny); lon = 2.90 + (X - p0[0]) / sx; lat = 50.75 + (Y - p0[1]) / sy
    mx, my = (lon - front.LON0) * front.MX, (lat - front.LAT0) * front.MY; r, st = D["r"], D["d"]; n = D["Z"].shape[0] - 1
    u = np.clip((mx + r) / st, 0, n - 1e-3); v = np.clip((my + r) / st, 0, n - 1e-3); i, j = u.astype(int), v.astype(int); fu, fv = u - i, v - j
    bil = lambda A: A[j, i] * (1 - fu) * (1 - fv) + A[j, i + 1] * fu * (1 - fv) + A[j + 1, i] * (1 - fu) * fv + A[j + 1, i + 1] * fu * fv
    sh = bil(D["sh"]); zn = np.clip((bil(D["Z"]) - D["z0"]) / (D["z1"] - D["z0"]), 0, 1); rand = np.clip((r - 600.0 - np.hypot(mx, my)) / 3200.0, 0, 1); rand = rand * rand * (3 - 2 * rand)   # kreisfoermig weich ausblenden
    gu, gv = np.floor(mx / 2300.0 + 0.3 * np.sin(my / 1700.0)), np.floor(my / 2300.0 + 0.3 * np.sin(mx / 1900.0)); wk = 0.55 * ((np.sin(gu * 12.9 + gv * 78.2) * 43758.5453) % 1.0 - 0.5)   # Feldflur: Parzellen ~170 x 300 m,
    cw, sw = np.cos(wk), np.sin(wk); pu, pv = (mx * cw + my * sw) / 170.0 + 0.08 * np.sin(my / 410.0), (-mx * sw + my * cw) / 300.0 + 0.10 * np.sin(mx / 530.0)
    iu, iv = np.floor(pu), np.floor(pv + 0.5 * (np.floor(pu) % 2)); fl = (np.sin(iu * 91.7 + iv * 47.3) * 43758.5453) % 1.0                  # Ausrichtung wechselt grossraeumig (Annahme, sinnbildlich)
    rnd = np.minimum(np.minimum(pu - iu, 1 - (pu - iu)) * 170.0, np.minimum((pv + 0.5 * (iu % 2)) % 1.0, 1 - (pv + 0.5 * (iu % 2)) % 1.0) * 300.0); hecke = np.clip(1.0 - rnd / 14.0, 0, 1)
    kmpx = abs(sx) * 1000.0 / front.MX; pw = float(np.clip((0.17 * kmpx - 8.0) / 14.0, 0.0, 1.0)); fl = 0.5 + (fl - 0.5) * pw; hecke = hecke * pw   # zu kleine Parzellen (grosser Ausschnitt) blenden aus – sonst Flimmern
    fl = _gauss(np.floor(fl * 5.0) / 5.0, 3.0); hecke = hecke * 0.0; sh = _gauss(sh, 2.5); zn = _gauss(zn, 2.5)   # Runde 9c: Felder nur als weiche Flecken (keine Blockkanten/Schachbrett), Schummerung geglaettet
    sh = sh * rand; zn = zn * rand; hell = np.clip(sh, 0, None); dunkel = np.clip(-sh, 0, None); parz = 0.5 + (fl - 0.5) * 0.6                    # Parzellen: wenige Helligkeitsstufen
    A = np.zeros((ny, nx, 4), np.float32); A[..., :3] = np.array((128.0, 136.0, 118.0)) * (0.86 + 0.28 * parz[..., None]); A[..., 3] = 0.08 + 0.05 * parz + 0.16 * zn   # Feldflur (ueberall), Hoehe leicht heller
    A[..., :3] *= (1 - 0.45 * hecke)[..., None]; A[..., 3] += 0.10 * hecke                                                          # Hecken/Raine an den Parzellengrenzen
    w_ = np.clip(hell * 2.4, 0, 0.55)[..., None]; A[..., :3] = A[..., :3] * (1 - w_) + np.array((214.0, 220.0, 232.0)) * w_; A[..., 3] += np.clip(hell * 0.9, 0, 0.30)
    A[..., :3] *= (1 - np.clip(dunkel * 1.8, 0, 0.6))[..., None]; A[..., 3] += np.clip(dunkel * 0.8, 0, 0.30); A[..., 3] = np.clip(A[..., 3], 0, 0.55) * a; im = Image.fromarray(np.dstack([A[..., :3], A[..., 3:] * 255.0]).clip(0, 255).astype(np.uint8), "RGBA").resize(o.im.size, Image.BICUBIC); o.im.alpha_composite(im); o.used = True
    kmpx = abs(sx) * 1000.0 / front.MX                                                                            # Bildpunkte je km
    for (c, rx, ry) in GEHOELZ:                                                                                     # Gehoelze (Lage angenaehert)
        P = [px(c[0] + rx * (1 + 0.18 * math.sin(3 * w + c[0] * 40)) * math.cos(w) / front.MX, c[1] + ry * (1 + 0.15 * math.cos(2 * w + c[1] * 50)) * math.sin(w) / front.MY) for w in np.linspace(0, 2 * math.pi, 25)]
        flaeche(o, P, (52, 84, 58), 0.42 * a); o.line(P, (78, 112, 82), 1.5, 0.45 * a)
    for L in STRASSEN: o.line(KG.glatt([px(*p) for p in L], 2), (112, 118, 130), max(1.5, min(3.0, kmpx * 0.012)), 0.55 * a)
    Pl = KG.glatt([px(*p) for p in LYS], 2); o.line(Pl, (62, 92, 132), max(2.5, min(6.0, kmpx * 0.03)), 0.85 * a); q = px(2.938, 50.728); o.text((q[0] + 14, q[1]), "LYS", "Inter-Medium.otf", 14, (110, 140, 180), 0.85 * a, "l", 2.0)
    rr = np.random.default_rng(31)
    for (c, rad) in DOERFER:
        q = px(*c)
        if not (-60 < q[0] < 1980 and -60 < q[1] < 1140): continue
        rp = rad / 1000.0 * kmpx
        if not haeuser or rp < 14: o.dot(q, max(2.5, rp * 0.42), (138, 118, 104), 0.45 * a); continue
        for k in range(int(14 + rad / 8)):                                                                       # Haeuser entlang zweier Strassen durch den Ort (Annahme, Bauweise des Ortes)
            w = rr.uniform(0, 2 * math.pi) if rr.random() < 0.3 else rr.choice((0.4, 0.4 + math.pi, 1.95, 1.95 + math.pi)); d = rad * math.sqrt(rr.uniform(0.02, 1.0)); s_ = max(1.8, 16.0 / 1000.0 * kmpx)
            hx, hy = q[0] + math.cos(w) * d / 1000.0 * kmpx + rr.uniform(-1, 1) * s_, q[1] - math.sin(w) * d / 1000.0 * kmpx + rr.uniform(-1, 1) * s_
            flaeche(o, [(hx - s_, hy - s_ * 0.7), (hx + s_, hy - s_ * 0.7), (hx + s_, hy + s_ * 0.7), (hx - s_, hy + s_ * 0.7)], (150, 120, 104), 0.62 * a)

class Szene:
    name = "l_stimmen"; A0 = 607.8; DUR = 169.4; out = "l_stimmen.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); _beg = R.begin
        def _begin(cam, *a, **k):                                                                                    # Runde 9b: wie a_brief – in Nahaufnahmen (Kopf im Bild) Umgebungsschatten glatter/schwaecher, sonst Kopfflackern
            if drei.LOOK: nah_ = 1.0 - ramp(float(getattr(cam, "dist", 50.0)), 6.0, 14.0); R.ao_weich = 2 if nah_ > 0.0 else 0; R.ao_k = 1.0 - 0.45 * nah_
            return _beg(cam, *a, **k)
        R.begin = _begin; self.W = W = MS.Messines(R); self.K = K(); self._k = {}; r = np.random.default_rng(12); self._yc = None; self._ycb = None
        YW = MS.YW; gx = self.gx = float(W.gx(YW)); bx = self.bx = float(W.bx(YW)); mi = self.mi = (gx + bx) / 2; zb = self.zb = float(W.H(gx, YW)); self.zc = float(W.H(gx - 1.8, YW)) + 0.78
        self.regen = np.stack([r.uniform(-200, 2100, 520), r.uniform(0, 1300, 520), r.uniform(0.6, 1.0, 520)], 1)
        # ---- A: rote Kante, Muetze am Stock, Visierlinien
        yc = YW + 1.7; self.l_kante = R.lines([np.array(((gx - 9.0, yc - 0.08, self.zc), (gx + 5.5, yc - 0.08, self.zc)))]); self.l_kante2 = R.lines([np.array(((gx - 0.55, yc - 0.08, self.zc), (gx - 0.05, yc - 0.08, self.zc)))]); k_ = Geo(); k_.revolve([(0.098, 0.0), (0.104, 0.05), (0.118, 0.10), (0.05, 0.115), (1e-4, 0.117)], 14, MS.FG); k_.revolve([(0.106, 0.012), (0.112, 0.03), (0.106, 0.048)], 14, front.PASPEL); self.m_kappe = R.mesh(k_)
        self.kam_y = YW - 2.2; kx = float(W.gx(self.kam_y)); self.kam = (kx - 0.05, self.kam_y, float(W.H(kx, self.kam_y)) + 0.04 - MS.TIEF_F); self.kappe0 = np.array((self.kam[0] - 0.42, self.kam[1] - 0.01, self.kam[2] + 2.50))
        self.l_schuss = R.lines([np.array(((bx + 1.3, self.kam_y + 5.0, zb + 0.85), tuple(self.kappe0 + (0, 0, 0.05))))])
        sp = lambda fx, y, d: (float(fx(YW + y)) + d, YW + y, float(W.H(float(fx(YW + y)), YW + y)) + 0.82); _alt = lambda fx, y, d: (float(fx(YW + y)) + d, YW + y, float(W.H(float(fx(YW + y)), YW + y)) + 0.82); self.sA = (sp(W.bx, 16.0, 1.25), sp(W.gx, 10.0, -1.25)); self.sB = (sp(W.gx, 30.0, -1.25), sp(W.bx, 36.0, 1.25)); self.l_sA = R.lines([np.array(self.sA)]); self.l_sB = R.lines([np.array(self.sB)])
        qp = lambda fx, y, d: (float(fx(YW + y)) + d, YW + y, float(W.H(float(fx(YW + y)), YW + y)) + 0.95); self.k_hoch = [(615.0, (mi, YW + 12.0, zb + 0.5, 100.0, 2.0, 29.0, 36.0)), (621.0, (mi, YW + 15.0, zb + 0.5, 112.0, 0.0, 31.0, 36.0)), (627.2, (mi, YW + 22.0, zb + 0.5, 150.0, -2.0, 34.0, 36.0))]
        self.k_nacht = [(625.6, (mi, YW + 62.0, zb + 0.6, 56.0, 0.0, 17.0, 36.0)), (634.5, (mi, YW + 64.0, zb + 0.6, 50.0, 2.0, 15.0, 36.0)), (647.6, (mi, YW + 66.0, zb + 0.6, 47.0, 3.5, 14.5, 36.0))]
        self.k_reden = [(753.5, (mi, YW + 64.0, zb + 0.6, 52.0, 2.0, 16.0, 36.0)), (761.5, (mi, YW + 66.0, zb + 0.6, 47.0, 4.0, 15.0, 36.0))]
        self.q_b = (qp(W.bx, 150.0, 0.2), qp(W.bx, 196.0, 0.2)); self.q_d = (qp(W.gx, 136.0, -0.2), qp(W.gx, 180.0, -0.2)); self.sC = (sp(W.bx, 128.0, 1.25), sp(W.gx, 120.0, -1.25)); self.l_sC = R.lines([np.array(self.sC)])
        # ---- E: Williamsons Bucht im englischen Graben (Luecke in der Besatzung), Wasser bis zur Huefte, der Wald dahinter
        by = sorted(y for (_, y, sg) in W.besatz if sg > 0); self.YS = YS = next(y0 for y0 in np.arange(1150.0, 1330.0, 0.5) if min(abs(y0 - y) for y in by) > 3.2 and min(abs(y0 - 1.7 - y) for y in by) > 1.2)
        xs = self.xs = float(W.bx(YS)); self.zs = float(W.H(xs, YS)); zf = self.zfs = self.zs + 0.04 - MS.TIEF_F; self.wt = 0.93; g = Geo(); ys = np.arange(YS - 14.0, YS + 2.2, 0.6); xb = W.bx(ys); zw = zf + self.wt
        g.quads([[(xb[i] - 0.56, ys[i], zw), (xb[i] + 1.02, ys[i], zw), (xb[i + 1] + 1.02, ys[i + 1], zw), (xb[i + 1] - 0.56, ys[i + 1], zw)] for i in range(len(ys) - 1)], (0.33, 0.34, 0.31)); self.m_tief = R.mesh(g); g = Geo()
        for k, dy in enumerate((-2.4, -5.2, -8.3, -11.6)): xx = float(W.bx(YS + dy)); I.put(g, MS.brite(None), xx + 0.14, YS + dy, float(W.H(xx, YS + dy)) + 0.04 - MS.TIEF_F, 0.3 * (k - 1), 0.97 + 0.03 * k)
        self.m_nachbarn = R.mesh(g); P = []
        while len(P) < 150:
            x, y = xs - r.uniform(9.0, 150.0), YS + r.uniform(-130.0, 30.0)
            if x < xs - 9.0 - 0.10 * abs(y - YS): P.append((x, y, float(W.H(x, y)), r.uniform(1.25, 1.9), 1, 1, 1))
        self.m_forst = [R.mesh(dichtbaum(np.random.default_rng(40 + v), 1.0), instances=np.array(P[v::3], np.float32)) for v in range(3)]
        self.k_brit = [(651.0, (bx - 0.2, YW - 3.0, zb - 0.3, 17.0, 270.0, 27.0, 36.0)), (658.0, (bx - 0.2, YW - 2.0, zb - 0.3, 13.5, 268.0, 25.0, 36.0))]
        self._bach(r); self._posten(r)
        # ---- F: der Hof des Regimentsstabs, der Meldegaenger (nur von hinten)
        self._hof(r)
        # ---- I: Angriff am 19. Dezember (Abschnitt des Modells bei y = 772)
        self.YI = YI = 772.0; gi = self.gi = float(W.gx(YI)); bi = float(W.bx(YI)); self.zi = float(W.H(gi - 20.0, YI)); self.m_blauf = [R.mesh(MS.brite(k / 16, amp=1.5)) for k in range(16)]; A = []
        for i in range(46):
            y = YI + r.uniform(-15.0, 17.0); reicht = i < 5; xe = gi - (19.6 + r.uniform(0.0, 1.2) if reicht else r.uniform(22.5, 50.0)); te = (775.2 + 0.22 * i if reicht else 773.2 + 3.3 * r.random() ** 0.8 - 0.012 * (gi - 20 - xe)); A.append((xe, y, te, r.uniform(3.0, 3.8), r.uniform(-0.25, 0.25), reicht))
        self.angriff = A; self.k_feld = [(772.5, (gi - 29.0, YI + 1.0, self.zi + 1.0, 19.0, 268.0, 8.0, 40.0)), (777.4, (gi - 28.5, YI + 1.0, self.zi + 1.0, 17.5, 267.0, 8.0, 40.0))]
        fd = [ll(p) for p in W.fern_d]; fb = [ll(p) for p in W.fern_b]; self.linie_d = [p for p in fd if 50.66 < p[1] < 50.85]; self.linie_b = [p for p in fb if 50.66 < p[1] < 50.85]
        sued = [p for p in W.fern_b if -1700.0 < p[1] < 1004.0]; sued = sorted(sued, key=lambda p: -p[1]); self.weg_s = [ll(p) for p in sued]; self.lrb = self.weg_s[-1]
        wx, wy = front.PLOEGSTEERT_WALD; self.wald = [ll((wx + 1150.0 * math.cos(a) * (1 + 0.08 * math.sin(3 * a)), wy + 700.0 * math.sin(a) * (1 + 0.10 * math.cos(2 * a + 1)))) for a in np.linspace(0, 2 * math.pi, 49)]

    # ------------------------------------------------------------------------------------------------ Bauten dieses Abschnitts
    def _bach(self, r):
        """Gedankenbild „the little river back home“: ein kleiner Bach zwischen Wiesenufern, Steg, Baeume, hinten Vorstadthaeuser; ein junger Mann im Anzug steht darin."""
        R = self.R; g = Geo(); gras = np.array((0.33, 0.32, 0.24)); n = 24; ys = np.linspace(-34, 34, n + 1); mx = lambda y: 0.9 * math.sin(y * 0.16)
        for i in range(n):
            y0, y1 = ys[i], ys[i + 1]
            for sd in (-1, 1):
                A = [(mx(y0) + sd * 1.5, y0, -0.55), (mx(y1) + sd * 1.5, y1, -0.55), (mx(y1) + sd * 3.4, y1, 0.0), (mx(y0) + sd * 3.4, y0, 0.0)]; B = [(mx(y0) + sd * 3.4, y0, 0.0), (mx(y1) + sd * 3.4, y1, 0.0), (mx(y1) + sd * 46.0, y1, 0.5), (mx(y0) + sd * 46.0, y0, 0.5)]
                g.quads([A if sd > 0 else A[::-1], B if sd > 0 else B[::-1]], tuple(gras * (0.9 + 0.2 * r.random())))
            g.quads([[(mx(y0) - 1.5, y0, -0.56), (mx(y0) + 1.5, y0, -0.56), (mx(y1) + 1.5, y1, -0.56), (mx(y1) - 1.5, y1, -0.56)]], (0.30, 0.28, 0.20))
        for k in range(26): x = r.uniform(4.0, 30.0) * r.choice([-1, 1]); y = r.uniform(-25, 30); natur.busch(r, r.uniform(0.5, 1.1), farben=((0.27, 0.22, 0.16), (0.31, 0.25, 0.17), (0.24, 0.21, 0.17)), g=g, x=x, y=y, z=0.05)   # Winter: braunes Gestruepp
        for (x, y, h_) in ((-7.0, 9.0, 6.0), (6.5, 15.0, 7.5), (-10.0, 24.0, 8.0), (11.0, -3.0, 6.5), (-5.5, -8.0, 5.0)): I.add(g, dichtbaum(r, h_ / 4.6), I.tr(x, y, 0.1))   # Winter: kahle Baeume
        st = (0.46, 0.36, 0.24); g.box((-4.2, 11.4, 0.05), (4.2, 12.6, 0.22), st)                                    # Steg mit Gelaender
        for sy in (11.4, 12.6):
            for x in (-4.0, -1.4, 1.4, 4.0): g.box((x - 0.05, sy - 0.05, 0.2), (x + 0.05, sy + 0.05, 1.15), st)
            g.box((-4.1, sy - 0.04, 1.05), (4.1, sy + 0.04, 1.15), st)
        for k in range(5):                                                                                            # Reihenhaeuser der Vorstadt (Backstein, Schiefer)
            x0 = -20.0 + 8.2 * k; zg = 0.6; g.box((x0, 40.0, zg), (x0 + 8.0, 48.0, zg + 6.2), (0.55, 0.36, 0.28)); g.quads([[(x0 - 0.2, 39.7, zg + 6.2), (x0 + 8.2, 39.7, zg + 6.2), (x0 + 8.2, 44.0, zg + 9.2), (x0 - 0.2, 44.0, zg + 9.2)], [(x0 + 8.2, 48.3, zg + 6.2), (x0 - 0.2, 48.3, zg + 6.2), (x0 - 0.2, 44.0, zg + 9.2), (x0 + 8.2, 44.0, zg + 9.2)]], (0.27, 0.29, 0.33))
            g.box((x0 + 1.0, 43.6, zg + 8.4), (x0 + 1.9, 44.4, zg + 10.4), (0.45, 0.30, 0.24))
            for (fx, fz) in ((1.4, 1.2), (5.0, 1.2), (1.4, 4.0), (5.0, 4.0)): g.box((x0 + fx, 39.94, zg + fz), (x0 + fx + 1.5, 40.0, zg + fz + 1.6), (0.82, 0.84, 0.80))
        self.m_bach = R.mesh(g); w = Geo(); w.quads([[(mx(ys[i]) - 1.62, ys[i], -0.12), (mx(ys[i]) + 1.62, ys[i], -0.12), (mx(ys[i + 1]) + 1.62, ys[i + 1], -0.12), (mx(ys[i + 1]) - 1.62, ys[i + 1], -0.12)] for i in range(n)], (0.36, 0.40, 0.42)); self.m_bachw = R.mesh(w)
        f = VK.zivil(3, typ="herr", h=1.75, coat=(0.16, 0.17, 0.21), legs=(0.19, 0.19, 0.22), nod=0.22, lean=0.03); self.m_gehilfe = R.mesh(f); rg = Geo(); a = np.linspace(0, 2 * math.pi, 25)
        rg.quads([[(0.92 * math.cos(a[i]), 0.92 * math.sin(a[i]), 0), (math.cos(a[i]), math.sin(a[i]), 0), (math.cos(a[i + 1]), math.sin(a[i + 1]), 0), (0.92 * math.cos(a[i + 1]), 0.92 * math.sin(a[i + 1]), 0)] for i in range(24)], (0.62, 0.72, 0.74)); self.m_ring = R.mesh(rg)

    def _posten(self, r):
        """Nachtbesatzung (Runde 9b; das Messines-Modell zeigt nachts keine Besatzung): Posten stehen auf dem Auftritt, Kopf ueber der Brustwehr, dazwischen
        Sitzende mit eingezogenem Kopf; Briten ebenso. Wenzls Bucht und der Unterstand bleiben frei (dort spielen eigene Figuren). Belegt: nachts wurde
        die Brustwehr besetzt, bei Tag nur Beobachter; Abstaende angenommen."""
        W = self.W; g = Geo()
        for (fx, sg, bau) in ((W.gx, -1.0, LF.mann), (W.bx, 1.0, MS.brite)):
            y = MS.Y0 + 8.0; k = 0
            while y < MS.Y1 - 8.0:
                y += r.uniform(3.5, 7.0); k += 1
                if MS.DACH[0] - 2 < y < MS.DACH[1] + 2 or (sg < 0 and abs(y - MS.YW) < 7.0): continue
                x0 = float(fx(y)); z = float(W.H(x0, y)) + 0.04
                if k % 3 == 0: I.put(g, bau(None), x0 + sg * 0.62, y, z - MS.STUFE, (math.pi if sg < 0 else 0.0) + r.uniform(-0.35, 0.35), r.uniform(0.95, 1.02))   # Posten auf dem Auftritt
                else: I.put(g, bau(sitz=True, gewehr=False), x0 + sg * 0.74, y, z - MS.STUFE, r.choice([1, -1]) * math.pi / 2 + r.uniform(-0.3, 0.3))
        self.m_posten = self.R.mesh(g)
    def _hof(self, r):
        W, R = self.W, self.R; fx, fy = self.hof = (640.0, 760.0); zh = self.zh = float(W.H(fx, fy)); g = Geo(); ziegel = (0.56, 0.34, 0.27); dach = (0.43, 0.24, 0.18)
        def setz(teil, dx, dy, ang): x, y = fx + dx, fy + dy; I.add(g, teil, I.place(x, y, float(W.H(x, y)) - 0.15, ang))
        setz(MS.haus(r, 8.6, 19.0, 4.4, ziegel, dach, licht=True), 0.0, 0.0, 0.0); setz(MS.haus(r, 7.4, 15.0, 3.8, (0.60, 0.40, 0.30), (0.27, 0.24, 0.22)), -17.0, 16.0, math.pi / 2); setz(MS.ruine(r, 7.0, 11.0, 3.6, (0.62, 0.42, 0.32)), -19.0, -15.0, 0.0)
        for k in range(9): a = 0.7 * k; x, y = fx + 23.0 * math.cos(a) + r.uniform(-3, 3) + 10.0 * (k == 7), fy + 25.0 * math.sin(a) + r.uniform(-3, 3) + 6.0 * (k == 7); I.add(g, MS.kahl(r, 1.2, stumpf=True) if k % 4 == 3 else dichtbaum(r, r.uniform(1.0, 1.4)), I.place(x, y, float(W.H(x, y)), 0.0)) if abs(x - fx + 9) > 7 or abs(y - fy) > 12 else None
        # Pruefrunde (691 s: zersplitterter Stumpf stand genau hinter dem Pferdekopf -> „Horn“): Stumpf k = 7 um (10, 6) m versetzt, steht jetzt hinter dem Haus (Zufallsfolge unveraendert)
        tx, ty = fx - 4.3 - 0.9, fy - 2.0; self.tuer = (fx - 4.3, fy - 2.0, zh); g.box((fx - 4.42, fy - 2.6, zh - 0.1), (fx - 4.28, fy - 1.4, zh + 2.05), (0.24, 0.17, 0.11)); g.box((fx - 5.6, fy - 3.0, zh - 0.12), (fx - 4.3, fy - 1.0, zh + 0.06), (0.47, 0.44, 0.40))
        for k, (dx, dy, a) in enumerate(((-7.2, 3.4, -0.6), (-8.0, 4.6, -2.2), (-6.4, 5.0, 2.6))): x, y = fx + dx, fy + dy; I.add(g, LF.mann(None, gepaeck=False, gewehr=False), I.place(x, y, float(W.H(x, y)), a))
        import leben as LB
        for k, (dx, dy, a) in enumerate(((-10.5, -8.5, 0.3),)): x, y = fx + dx, fy + dy; I.add(g, LB.pferd(((0.30, 0.20, 0.13), (0.20, 0.15, 0.11))[k], kopf_unten=k == 1), I.place(x, y, float(W.H(x, y)), a))
        g.box((fx - 9.0, fy - 10.4, zh - 0.2), (fx - 8.86, fy - 6.0, zh + 1.05), MS.HOLZ); g.box((fx - 14.0, fy - 10.4, zh + 0.95), (fx - 8.9, fy - 10.26, zh + 1.07), MS.HOLZ)
        for xx in (-14.0, -11.5): g.box((fx + xx - 0.07, fy - 10.4, zh - 0.2), (fx + xx + 0.07, fy - 10.26, zh + 1.07), MS.HOLZ)
        wg = Geo(); LF.wagen(wg, 0, 0, 0, r, last="kisten", pferde=0); x, y = fx - 12.0, fy + 9.0; I.add(g, wg, I.place(x, y, float(W.H(x, y)) + 0.05, 0.4))
        # Runde 9b – Leben im Hof (Annahmen, Alltag eines Stabsquartiers): zweites Fuhrwerk mit Gespann, Pfuetzen, Holzstapel, Strohhaufen, Mann auf der Bank, Pferdehalter
        wg = Geo(); LF.wagen(wg, 0, 0, 0, r, last="kisten", pferde=2); x, y = fx - 27.0, fy - 3.0; I.add(g, wg, I.place(x, y, float(W.H(x, y)) + 0.05, 0.25))
        for (dx, dy, ra, rb) in ((-8.2, -0.6, 0.9, 0.55), (-13.5, 2.4, 1.2, 0.7), (-6.6, 7.2, 0.6, 0.4), (-15.5, -3.5, 1.0, 0.6), (-21.0, 6.5, 1.5, 0.8), (-10.0, 12.5, 0.7, 0.5)):   # Runde 9c: kleiner, flach, Schlammwasser mit hellem Himmelsspiegel
            cx, cy = fx + dx, fy + dy; a_ = np.linspace(0, 2 * math.pi, 15)
            for (f_, dz, col) in ((0.6, 0.03, (0.30, 0.26, 0.20)), (0.40, 0.035, (0.40, 0.40, 0.38))):
                zz = float(W.H(cx, cy)) + dz; ox = 0.12 * ra * (f_ < 0.5); g.tris([[(cx + ox, cy, zz), (cx + ox + f_ * ra * math.cos(a_[j]) * (1 + 0.15 * math.sin(3 * a_[j] + dx)), cy + f_ * rb * math.sin(a_[j]) * (1 + 0.15 * math.sin(3 * a_[j] + dx)), zz), (cx + ox + f_ * ra * math.cos(a_[j + 1]) * (1 + 0.15 * math.sin(3 * a_[j + 1] + dx)), cy + f_ * rb * math.sin(a_[j + 1]) * (1 + 0.15 * math.sin(3 * a_[j + 1] + dx)), zz)] for j in range(14)], col)
        for k in range(5):                                                                                           # Holzstapel an der Hauswand
            for j in range(3 - (k > 2)): g.box((fx - 5.05, fy + 5.0 + 0.62 * j, zh - 0.1 + 0.26 * k), (fx - 4.45, fy + 5.58 + 0.62 * j, zh + 0.14 + 0.26 * k), tuple(np.array((0.40, 0.29, 0.18)) * r.uniform(0.85, 1.1)))
        g.box((fx - 5.15, fy + 4.9, zh + 1.2), (fx - 4.35, fy + 6.9, zh + 1.28), (0.20, 0.17, 0.14))
        s_ = Geo(); s_.sphere((0, 0, 0), 1.0, (0.50, 0.42, 0.24), 0.0, 10, 6); x, y = fx - 21.5, fy + 11.5; I.add(g, s_, I.tr(x, y, float(W.H(x, y)) - 0.3) @ I.sc(2.4, 1.8, 1.4))
        g.box((fx - 6.3, fy + 2.6, zh - 0.1), (fx - 5.9, fy + 4.6, zh + 0.45), (0.33, 0.24, 0.15)); x, y = fx - 6.1, fy + 3.6; I.add(g, LF.mann(None, sitz=True, gepaeck=False, gewehr=False), I.place(x, y, zh + 0.0, math.pi / 2))
        x, y = fx - 11.6, fy - 7.0; I.add(g, LF.mann(None, gepaeck=False, gewehr=False), I.place(x, y, float(W.H(x, y)), 2.2))
        self.m_hof = R.mesh(g); self.kamin_h = (fx, fy + 3.0, zh + 4.4 + 4.6)
        # Weg des Meldegaengers zur Tuer (von Westen, aus Richtung Dorf)
        P = np.array([(fx - 46.0, fy + 13.0), (fx - 26.0, fy + 5.0), (fx - 12.0, fy - 1.0), (fx - 6.2, fy - 2.0)]); Q, S = MS._dichtweg(KG.glatt([tuple(p) for p in P], 2), 0.4); Q = np.asarray(Q); self.pfad = (Q, S, W.H(Q[:, 0], Q[:, 1]) + 0.03)
        Qa, Sa = MS._dichtweg(np.array([(fx - 150.0, fy + 52.0), (fx - 46.0, fy + 13.0)]), 1.0); Qw = np.concatenate([Qa[:-1], Q[::2]]); wg2 = Geo(); nq = len(Qw); T_ = np.gradient(Qw, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); br = 0.95 + 0.25 * np.sin(np.arange(nq) * 0.7); Lq = Qw + N_ * br[:, None]; Rq = Qw - N_ * br[:, None]; zL = W.H(Lq[:, 0], Lq[:, 1]) + 0.06; zR = W.H(Rq[:, 0], Rq[:, 1]) + 0.06
        wg2.quads([[(Rq[i, 0], Rq[i, 1], zR[i]), (Rq[i + 1, 0], Rq[i + 1, 1], zR[i + 1]), (Lq[i + 1, 0], Lq[i + 1, 1], zL[i + 1]), (Lq[i, 0], Lq[i, 1], zL[i])] for i in range(nq - 1)], tuple(MS.LEHM * 0.72))
        for k in range(7): i = int(r.integers(5, nq - 8)); c = Qw[i] + N_[i] * r.uniform(-0.5, 0.5); a_ = np.linspace(0, 2 * math.pi, 11); rr = r.uniform(0.35, 0.7); zz = float(W.H(c[0], c[1])) + 0.10; wg2.tris([[(c[0], c[1], zz), (c[0] + rr * 1.5 * math.cos(a_[j]), c[1] + rr * math.sin(a_[j]), zz), (c[0] + rr * 1.5 * math.cos(a_[j + 1]), c[1] + rr * math.sin(a_[j + 1]), zz)] for j in range(10)], MS.WASSER)
        self.m_pfad = R.mesh(wg2); self.NM = 32; self.m_melder = [R.mesh(self.melder(walk=k / 32)) for k in range(32)]; self.m_melder0 = R.mesh(self.melder()); self.m_offz = R.mesh(MS.landser(None, rucksack=False, nah=True, art=3, h=1.78, reach=((0.44, 0.10, 1.26), (0.10, -0.24, 0.86)), lean=0.04))
        Wg = W.w_ab; L = np.concatenate([np.array([(fx - 6.0, fy - 2.0), (fx - 60.0, fy + 20.0), (MS.MX + 120.0, MS.MY - 60.0)]), Wg[0][::8]]); Q2, S2 = MS._dichtweg(L, 6.0); self.route = (Q2, S2); self.l_route = R.lines([np.c_[Q2, W.H(Q2[:, 0], Q2[:, 1]) + 3.0]])
    def melder(self, **kw):
        """Der Mann aus der 1. Kompanie als Meldegaenger: Landser ohne Rucksack, Gewehr umgehaengt, Meldetasche am Koppel. Bleibt ohne Namen; nur von hinten im Bild."""
        f = MS.landser("schulter", rucksack=False, nah=True, art=5, h=1.73, **kw); t = Geo(); t.box((-0.07, 0.19, 0.93), (0.07, 0.25, 1.10), (0.30, 0.20, 0.12)); I.add(f, t, I.tr(0, 0, 0)); return f

    # ------------------------------------------------------------------------------------------------ Helfer
    def karte(self, key):
        if key not in self._k:
            B = self.K.bild; f = {K.B: (HELL, 0.10), K.F: (HELL, 0.10)}
            self._k[key] = {"pl": lambda: B(2.905, 50.749, 0.135, f), "ba": lambda: B(2.815, 50.758, 0.46, f), "mu": lambda: B(7.25, 49.55, 11.6, {K.D: (GRAU, 0.75)}, fluesse=("Rhein", "Rhine")),
                            "be0": lambda: B(4.3, 50.0, 7.0, {K.D: (GRAU, 0.75)}), "be1": lambda: B(4.3, 50.0, 7.0, {K.D: (GRAU, 0.75), K.B: (ROT, 0.34)}), "eu": lambda: B(9.0, 47.3, 36.0, {K.D: (GRAU, 0.55), K.A: (GRAU, 0.35)})}[key]()
        return self._k[key]
    def lege(self, o, im, a):
        if a <= 0.004: return
        im = im.convert("RGBA"); im.putalpha(int(round(255 * min(1.0, a)))); o.im.alpha_composite(im); o.used = True
    def kzoom(self, key, z, mitte):
        """Kartenbild key, um den Kartenpunkt mitte (lon, lat) z-fach vergroessert (mitte wandert dabei zur Bildmitte) -> (Bild, px)."""
        im, px0 = self.karte(key)
        if z <= 1.0005: return im, px0
        mp0 = np.array(px0(*mitte)); QS = drei.QS; c = mp0 + (np.array((960.0, 540.0)) - mp0) / z; w, h = 1920 * QS / z, 1080 * QS / z
        im = im.resize(im.size, Image.BILINEAR, box=(c[0] * QS - w / 2, c[1] * QS - h / 2, c[0] * QS + w / 2, c[1] * QS + h / 2)); return im, (lambda lo, la: tuple((np.array(px0(lo, la)) - c) * z + (960.0, 540.0)))
    def kzoom2(self, key, z, mitte, ziel):
        """Runde 12: wie kzoom, aber der Kartenpunkt mitte steht danach an der Bildstelle ziel (Kartenflug: zoomen und verschieben in einem)."""
        im, px0 = self.karte(key); mp0 = np.array(px0(*mitte)); C = np.array((960.0, 540.0)); c = mp0 - (np.array(ziel, float) - C) / z; QS = drei.QS; w, h = 1920 * QS / z, 1080 * QS / z
        im = im.transform(im.size, Image.AFFINE, (1.0 / z, 0.0, c[0] * QS - w / 2, 0.0, 1.0 / z, c[1] * QS - h / 2), Image.BILINEAR, fillcolor=im.getpixel((2, 2))); return im, (lambda lo, la: tuple((np.array(px0(lo, la)) - c) * z + C))   # affin: Rand ausserhalb der Karte in Kartenfarbe
    def flugkarte(self, key, ta):
        """Runde 15 (Nutzer 5:39 -> 5:41 „nicht aus einem Guss“; vorher zoomte die Muenchen-Karte 6-fach hinein und die Flandernkarte gleichzeitig 2,2-fach HERAUS,
        die Massstaebe passten beim Ueberblenden um den Faktor ~8 nicht): EIN Kartenflug KF_A..KF_B, Breite logarithmisch 11,6° -> 0,46°, Messines gleitet von
        seiner Stelle in der Muenchen-Karte an seine Stelle in der Flandernkarte. Beide Kartenstile werden je Bild fuer DENSELBEN Ausschnitt neu gezeichnet
        (K.bild ~0,1 s) – die Ueberblendung der Stile (s_general, km) wechselt nur Farben, nie den Massstab."""
        if not drei.LOOK: return self.karte(key)
        if ta <= KF_A or ta >= KF_B: return self.karte("mu" if ta <= KF_A else "ba") if key == ("mu" if ta <= KF_A else "ba") else self._flugbild(key, 0.0 if ta <= KF_A else 1.0)
        return self._flugbild(key, sm(ta, KF_A, KF_B))
    def _flugbild(self, key, s):
        mm, mb = np.array(self.karte("mu")[1](*MESS)), np.array(self.karte("ba")[1](*MESS)); w = math.exp(math.log(11.6) + (math.log(0.46) - math.log(11.6)) * s); p = mm + (mb - mm) * s
        lon0 = MESS[0] - (p[0] - 960.0) * w / 1920.0; c = math.cos(math.radians(MESS[1])); lat0 = MESS[1] + (p[1] - 540.0) * w * c / 1920.0; c = math.cos(math.radians(lat0)); lat0 = MESS[1] + (p[1] - 540.0) * w * c / 1920.0; lon0, lat0 = float(lon0), float(lat0)   # Python-Zahlen: mit numpy-Skalaren rechnet K.bild die Schummerung falsch (Rauschen)
        if key == "mu": return self.K.bild(lon0, lat0, w, {K.D: (GRAU, 0.75)}, fluesse=("Rhein", "Rhine"))
        return self.K.bild(lon0, lat0, w, {K.B: (HELL, 0.10), K.F: (HELL, 0.10)})
    def regnen(self, o, t, a):
        if a <= 0.004: return
        lay = o._layer(); d = ImageDraw.Draw(lay); QS = drei.QS; P = self.regen
        y = (P[:, 1] + t * 1900.0 * P[:, 2]) % 1300.0 - 110.0; x = P[:, 0] + (y - 500.0) * 0.16
        for xx, yy, k in zip(x, y, P[:, 2]): L = 70.0 * k; d.line([(xx * QS, yy * QS), ((xx + L * 0.16) * QS, (yy + L) * QS)], fill=(205, 212, 224, int(70 * a * k)), width=max(1, int(1.6 * QS * k)))
        o.im.alpha_composite(lay); o.used = True
    def regen_a(self, cam, nacht=0.0): return float(np.clip(1.25 - cam.dist / 500.0, 0.25, 1.0)) * (1 - 0.45 * nacht) * 0.75
    def ende(self, o, nacht=0.0): return self.R.end(o.im if o.used else None, bloom=0.42 + 0.25 * nacht, thr=1.0 - 0.15 * nacht, vig=0.32 + 0.12 * nacht, fade=1.0)
    def lbild(self, t=None):
        im = quad(self.R.end(None, bloom=0.4, thr=1.0, vig=0.0, fade=1.0))
        if t is not None:
            d = ImageDraw.Draw(im, "RGBA"); n = im.size[0]; P = self.regen[:70]; y = (P[:, 1] / 1300.0 + t * 1.5 * P[:, 2]) % 1.2 - 0.1; x = (P[:, 0] + 200.0) / 2300.0 + (y - 0.5) * 0.14
            for xx, yy, k in zip(x, y, P[:, 2]): d.line([(xx * n, yy * n), ((xx + 0.012 * k) * n, (yy + 0.085 * k) * n)], fill=(215, 222, 232, int(95 * k)), width=max(1, int(n * 0.0035)))
        return im
    def fahne(self, p, t, gr=1.0, ph=0.0):
        """Runde 9e: duenne Rauchfahne wie n_begegnung (viele kleine, schwache Ballen, langsam) statt der grossen Kugeln, die am Himmel wie Blasen standen."""
        R, W = self.R, self.W
        for j in range(14):
            u = (t * 0.11 + j / 14.0 + ph) % 1.0; R.draw(W.m_rauch, I.place(p[0] + 2.2 * u * u * gr, p[1] + 0.9 * u * u * gr + 0.12 * math.sin(j + 5 * u), p[2] + 3.2 * u * gr, 0.0, (0.07 + 0.30 * u) * gr), alpha=0.16 * (1 - u) * min(1.0, u / 0.06), depth_write=False)
    def fahnen(self, t, dorf=True):
        W = self.W
        for i, p in enumerate(W.rohre + W.rohre_h + (W.kamine[::3] if dorf else [])): self.fahne(p, t, 1.0 if i < len(W.rohre) else 1.8, i * 0.137)
    def leben(self, cam, t, nacht=0.0, eimer=True, dorf=True):
        W = self.W; W.stellung(t, cam, nacht, eimer=eimer); self.fahnen(t, dorf); W.voegel(t, cam, nacht); W.fuhrwerk(t)
        if nacht >= 0.5: self.R.draw(self.m_posten)                                                          # das Modell zeigt seine Besatzung nur bei nacht < 0,5
    def leer(self):
        """Nur-Karten-Bild: nichts aus der Welt wird gezeichnet (die Karte deckt)."""
        self.W.licht(0.0); cam = Cam((0.0, 1000.0, 60.0), 100.0, 0.0, 30.0, 36.0); self.R.begin(cam); return Overlay(cam)
    def schall(self, o, cam, p, richt, ta, a, col=AMBER, n=3, weit=46.0):
        """Schallboegen am Boden: von p aus in Richtung richt (+1 = nach Osten, −1 = nach Westen) auslaufend."""
        if a <= 0.004: return
        for k in range(n):
            ph = (ta * 0.42 + k / n) % 1.0; rr = 5.0 + weit * ph; P = []
            for w in np.linspace(-0.85, 0.85, 15):
                q = px2(cam, (p[0] + richt * rr * math.cos(w), p[1] + rr * math.sin(w), p[2] - 0.4))
                if q is not None: P.append(q)
            if len(P) > 3: o.line(P, col, 3.0 - 1.2 * ph, a * 0.75 * (1 - ph) ** 1.3 * min(1.0, ph * 6))
    def bueste(self, o, c, r, col, a, fuell=0.55, breite=3.0):
        """Gesichtslose Bueste im Ring (wie das Feindbild-Zeichen der frueheren Abschnitte)."""
        if a <= 0.004: return
        s = r / 46.0; cx, cy = c; o.dot(c, r + 8, (10, 15, 25), 0.72 * a); o.line(kreis(c, r, 56), col, breite, a); o.dot((cx, cy - 12 * s), 12.5 * s, col, a * fuell)
        B = [(cx - 25 * s, cy + 27 * s), (cx - 21 * s, cy + 9 * s), (cx - 9 * s, cy + 3 * s), (cx + 9 * s, cy + 3 * s), (cx + 21 * s, cy + 9 * s), (cx + 25 * s, cy + 27 * s)]; flaeche(o, B, col, a * fuell)
    def uhr(self, o, c, r, stunde, a, hell):
        if a <= 0.004: return
        col = tuple(int(DIM[i] + (TEXT[i] - DIM[i]) * hell) for i in range(3)); o.dot(c, r, (10, 15, 25), 0.85 * a); o.line(kreis(c, r, 48), col, 3.0, a)
        for k in range(12): w = k * math.pi / 6; o.line([(c[0] + (r - 7) * math.sin(w), c[1] - (r - 7) * math.cos(w)), (c[0] + (r - 2) * math.sin(w), c[1] - (r - 2) * math.cos(w))], col, 2.0, a * 0.8)
        w = stunde * math.pi / 6; o.line([c, (c[0] + r * 0.50 * math.sin(w), c[1] - r * 0.50 * math.cos(w))], col, 4.5, a); o.line([c, (c[0], c[1] - r * 0.78)], col, 3.0, a); o.dot(c, 4, col, a)

    # ------------------------------------------------------------------------------------------------ A · die eine Regel
    def kamerad(self, ta):
        """Der Nebenmann hebt eine Muetze am Stock ueber die Kante; bei T_SCHUSS fliegt sie weg, er zieht den Stock ein."""
        W, R = self.W, self.R; u = sm(ta, 611.2, 613.3) * (1 - sm(ta, T_SCHUSS + 0.15, T_SCHUSS + 0.8)); top = 1.50 + 1.0 * u; x, y, z = self.kam
        f = MS.landser(None, rucksack=False, nah=True, art=7, h=1.74, lean=0.03 + 0.03 * u, nod=-0.16 * u, reach=((0.34, 0.10, 0.98 + 0.44 * u), (0.36, -0.08, 0.76 + 0.44 * u)))
        I.limb(f, (0.35, 0.01, 0.60 + 0.44 * u), (0.42, 0.01, top), 0.017, 0.014, MS.HOLZ, 5); M = I.place(x, y, z, math.pi); W._mesh("kam", f, M)
        if ta < T_SCHUSS: R.draw(self.m_kappe, M @ I.tr(0.42, 0.01, top - 0.03)); return
        dt = ta - T_SCHUSS; p = self.kappe0 + np.array((3.4 * dt, 0.5 * dt, 2.0 * dt - 4.9 * dt * dt)); zmin = float(W.H(p[0], p[1])) + 0.05
        if p[2] < zmin: tl = (2.0 + math.sqrt(4.0 + 19.6 * (self.kappe0[2] - zmin))) / 9.8; p = self.kappe0 + np.array((3.4 * tl, 0.5 * tl, 0.0)); p[2] = float(W.H(p[0], p[1])) + 0.05; dt = tl
        R.draw(self.m_kappe, I.tr(*p) @ I.ry(7.0 * dt) @ I.rz(3.0 * dt))
        dt = ta - T_SCHUSS
        if dt < 0.12: R.line(self.l_schuss, (1.0, 0.92, 0.75), 2.0, 0.6 * (1 - dt / 0.12), emis=2.0, depth=False)
        # Pruefrunde (Treffer war ein grosser weisser Leuchtball): ein Hauch Staub/Stofffasern am Einschuss und drei kleine Stofffetzen, die wegfliegen und fallen
        if dt < 0.7:
            for j in range(6):
                a_ = 1.1 * j + 0.4; d_ = np.array((0.75 + 0.25 * math.cos(a_), 0.45 * math.sin(a_), 0.35 + 0.30 * math.cos(2.3 * a_))); q = self.kappe0 + d_ * 0.85 * math.sqrt(dt) + (0.0, 0.0, -0.15 * dt * dt)
                R.draw(W.m_rauch, I.place(*q, 0.0, 0.03 + 0.17 * dt), alpha=0.20 * (1 - dt / 0.7) ** 2.0, depth_write=False, tint=(0.46, 0.44, 0.40, 0.85))
        if dt < 1.4:
            if not hasattr(self, "m_fetzen"): fz_ = Geo(); fz_.box((-0.018, -0.012, -0.003), (0.018, 0.012, 0.003), tuple(np.array(MS.FG) * 0.9)); self.m_fetzen = R.mesh(fz_)
            for j in range(3):
                v = np.array((2.0 + 0.6 * j, 0.5 - 0.5 * j, 1.4 + 0.4 * j)); q = self.kappe0 + v * dt + (0.0, 0.0, -2.0 * dt * dt); zq = float(W.H(q[0], q[1])) + 0.02
                if q[2] > zq: R.draw(self.m_fetzen, I.tr(*q) @ I.rx(9.0 * dt + j) @ I.ry(7.0 * dt + 2 * j))
    def s_regel(self, ta):
        R, W = self.R, self.W; gx, zb = self.gx, self.zb; zf = zb + 0.04 - MS.TIEF_F; A_ = 1.7; yc = MS.YW + A_; el = 8.0; d = 7.6 - 0.5 * sm(ta, 607.8, 616.4)
        cam = schnittcam((gx - 0.75, MS.YW, zf + 1.42), d, 180.0, el, 24.0, d * math.cos(math.radians(el)) - A_)
        W.licht(0.0); W.schatten((gx, MS.YW + 10.0, zb), 80.0)
        if self._yc != yc: W.schnitt(yc, "sA"); self._yc = yc
        W.welt(cam, ta, 0.0); self.leben(cam, ta, 0.0); R.draw(W.tmp["sA"], I.tr(0, 0, 0)); W.wenzl_wasser(ta - 564.0); W.ratte(ta, MS.YW - 5.0, 7.0, 6.0); self.kamerad(ta)
        ka = ramp(ta, 608.3, 609.4) * (0.75 + 0.25 * math.sin(2.2 * ta)) + 0.5 * math.exp(-max(0.0, ta - T_SCHUSS) * 2.5) * (ta >= T_SCHUSS)
        R.line(self.l_kante, ROT3, 10.0, 0.20 * ka, emis=1.4, depth=False); R.line(self.l_kante, ROT3, 3.6, 0.9 * min(1.0, ka), emis=1.6, depth=False)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam)); wk = W.wenzl_kopf
        KG.tafel(o, "ONE RULE", "BY DAYLIGHT · HEAD BELOW THE EDGE", auf(ta, 608.2, 615.6), farbe=ROT)
        schild(o, cam, (gx - 2.9, yc - 0.08, self.zc), "THE EDGE", auf(ta, 609.4, 615.5), 40, 70, 26, ROT, dot=False)
        KG.schild(o, (wk[0], wk[1], wk[2] - 0.5), "WENZL", auf(ta, 608.4, 611.4), 190, 40, 26, AMBER)
        return self.ende(o)

    def einschlaege(self, ta):
        R, W = self.R, self.W
        for (t0, dx, dy, gr) in EIN:
            u = ta - t0
            if u < 0 or u > 5.0: continue
            x, y = self.mi + (58.0 + 0.22 * abs(dx)) * (1 if dx > 0 else -1), MS.YW + dy + 30.0; gr = gr * 1.6; z = float(W.H(x, y))
            if u < 0.2: R.draw(W.m_blitz, I.place(x, y, z + 1.0, 0.0, 0.9 * gr), alpha=0.6 * (1 - u / 0.2), lit=0.0, tint=(1.0, 0.7, 0.4, 0.6), depth_write=False)
            for j in range(9):
                a = j * 2.4; st = 1 - math.exp(-1.6 * u); rr = (0.4 + 0.28 * j) * gr; R.draw(W.m_rauch, I.place(x + rr * math.cos(a) + 0.9 * u, y + rr * math.sin(a), z + (0.6 + 1.25 * j) * gr * st, 0.0, (0.9 + 0.22 * j) * gr * (0.45 + 0.55 * min(1.0, 2 * u) + 0.12 * u)),
                                                                                   alpha=0.6 * max(0.0, 1 - u / 5.0) ** 1.3 * min(1.0, u * 8), tint=(0.21, 0.18, 0.15, 0.8), depth_write=False)
    def s_hoch(self, ta):
        R, W = self.R, self.W; cam = MS.fahrt(self.k_hoch, ta); nacht = 0.45 * sm(ta, 623.6, 626.9); W.licht(nacht); W.schatten((self.mi, MS.YW + 20.0, self.zb), 170.0); W.welt(cam, ta, nacht); self.leben(cam, ta, nacht); self.einschlaege(ta)
        a1 = auf(ta, 616.5, 621.6, 0.5); a2 = auf(ta, 619.6, 621.6, 0.5)
        for (ln, a_, t0) in ((self.l_sA, a1, 616.5), (self.l_sB, a2, 619.6)):
            if a_ > 0: to = sm(ta, t0, t0 + 0.7); R.line(ln, ROT3, 8.0, 0.2 * a_, emis=1.4, to=to, depth=False); R.line(ln, ROT3, 2.8, 0.95 * a_, emis=1.6, to=to, depth=False)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam, nacht))
        schild(o, cam, self.sA[0], "SNIPER", a1, 130, -80, 24, KHAKI); schild(o, cam, self.sB[0], "SNIPER", a2, -130, -80, 24, GRAU)
        KG.tafel(o, "SNIPERS", "ON BOTH SIDES · BY DAYLIGHT", auf(ta, 616.6, 621.2))
        a = auf(ta, 621.6, 626.8, 0.5)
        if a > 0:
            o.plate((70, 70, 420, 250), 0.85 * a); self.uhr(o, (160, 142), 46, 12.0, a, ramp(ta, 622.9, 623.3)); self.uhr(o, (330, 142), 46, 6.0, a, ramp(ta, 624.5, 624.9))
            o.text((160, 204), "MIDDAY", "Inter-Bold.otf", 17, TEXT, a * (0.5 + 0.5 * ramp(ta, 622.9, 623.3)), "m", 2.0, shadow=False); o.text((330, 204), "EVENING", "Inter-Bold.otf", 17, TEXT, a * (0.5 + 0.5 * ramp(ta, 624.5, 624.9)), "m", 2.0, shadow=False)
        KG.tafel(o, "ARTILLERY", "TWICE A DAY", a)
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ B/C · in Hoerweite; die Feind-Kette
    def kette(self, o, ta):
        v = sm(ta, 634.0, 634.9) * (1 - sm(ta, 646.4, 647.1))
        if v <= 0.004: return
        o.plate((-10, -10, 1930, 1090), 0.60 * v, fill=(6, 9, 16), border=(6, 9, 16), radius=0); T = (634.55, 637.35, 640.25, 641.76, 644.5); y = 480.0; r = 98.0; DX = 356.0
        o.text((960, 216), "THE ENEMY", "Inter-Bold.otf", 40, ROT, v, "m", 6.0)
        N = (("A WORD", "IN THE NEWSPAPER"), ("A FACE", "ON THE NEXT TRACK"), ("AN ORDER", None), ("THE REASON", "FOR THE DEAD"), ("A VOICE", "IN THE DARK"))
        for k in range(5):
            a = v * (ramp(ta, KZ_B - 0.45, KZ_B + 0.1) if k == 0 else ramp(ta, T[k], T[k] + 0.45)); x = 960.0 + (k - 2) * DX
            if a <= 0.004: continue
            jetzt = 1.0 if k == 4 or ta < T[k + 1] else 1.0 - 0.5 * ramp(ta, T[k + 1], T[k + 1] + 0.5); p = 1.0 + 0.10 * max(0.0, 1 - (ta - T[k]) / 0.6)
            if k > 0: xa = x - DX + r + 14; KG.strich(o, [(xa, y), (x - r - 14, y)], 1.0, ROT if k < 4 else DIM, 2.5, a * 0.7)
            if k == 0: p = 1.0; self.bueste(o, (x, y), r, ROT, a * jetzt, 0.0, 2.5); self.zeitung_klein(o, (x, y), v * jetzt * (ta >= KZ_B)); o.text((x, y + r + 40), N[0][0], "Inter-Bold.otf", 30, ROT, a * (0.55 + 0.45 * jetzt), "m", 2.5); o.text((x, y + r + 82), N[0][1], "Inter-Medium.otf", 20, HELL, a * (0.5 + 0.4 * jetzt), "m", 1.5); continue   # Runde 16: im ersten Ring der Ausschnitt statt Bueste
            if k < 4: self.bueste(o, (x, y), r * p, ROT, a * jetzt, 0.35 + 0.12 * k, 2.5 + 1.2 * k)
            else:
                self.bueste(o, (x, y), r * p, DIM, a, 0.10, 2.5)
                for j in range(3): ph = (ta * 0.5 + j / 3.0) % 1.0; o.line(kreis((x + 30, y - 12), 26 + 54 * ph, 14, -0.7, 0.7), AMBER, 4.0 - 1.5 * ph, a * (1 - ph) ** 1.2 * min(1.0, ph * 5))
            bx_, by_ = x + r * 0.74, y + r * 0.74; col = TEXT
            if k < 4: o.dot((bx_, by_), 31, (10, 15, 25), a * jetzt); o.line(kreis((bx_, by_), 31, 30), ROT, 2.0, a * jetzt)
            aj = a * jetzt
            if k == 0:                                                                                               # Zeitung: Blatt mit Kopfzeile und Spalten
                o.line([(bx_ - 15, by_ - 17), (bx_ + 15, by_ - 17), (bx_ + 15, by_ + 17), (bx_ - 15, by_ + 17), (bx_ - 15, by_ - 17)], col, 2.2, aj); o.line([(bx_ - 10, by_ - 10), (bx_ + 10, by_ - 10)], col, 3.5, aj)
                for yy in (-2, 4, 10): o.line([(bx_ - 10, by_ + yy), (bx_ - 2, by_ + yy)], col, 1.6, aj * 0.8); o.line([(bx_ + 2, by_ + yy), (bx_ + 10, by_ + yy)], col, 1.6, aj * 0.8)
            elif k == 1:                                                                                             # Abteilfenster
                o.line([(bx_ - 17, by_ - 13), (bx_ + 17, by_ - 13), (bx_ + 17, by_ + 13), (bx_ - 17, by_ + 13), (bx_ - 17, by_ - 13)], col, 2.2, aj); o.line([(bx_, by_ - 13), (bx_, by_ + 13)], col, 1.8, aj); o.line([(bx_ - 21, by_ + 19), (bx_ + 21, by_ + 19)], col, 2.2, aj * 0.8)
            elif k == 2:                                                                                             # Befehl: Blatt mit Siegelpunkt
                o.line([(bx_ - 13, by_ - 17), (bx_ + 13, by_ - 17), (bx_ + 13, by_ + 17), (bx_ - 13, by_ + 17), (bx_ - 13, by_ - 17)], col, 2.2, aj)
                for yy in (-9, -3, 3): o.line([(bx_ - 8, by_ + yy), (bx_ + 8, by_ + yy)], col, 1.6, aj * 0.8)
                o.dot((bx_ + 5, by_ + 10), 4.5, ROT, aj)
            elif k == 3: o.line([(bx_, by_ - 17), (bx_, by_ + 17)], col, 3.2, aj); o.line([(bx_ - 11, by_ - 6), (bx_ + 11, by_ - 6)], col, 3.2, aj); o.line([(bx_ - 16, by_ + 18), (bx_ + 16, by_ + 18)], col, 2.2, aj * 0.8)   # Grabkreuz
            o.text((x, y + r + 40), N[k][0], "Inter-Bold.otf", 30, (ROT if k < 4 else AMBER), a * (0.55 + 0.45 * jetzt), "m", 2.5)
            if N[k][1]: o.text((x, y + r + 82), N[k][1], "Inter-Medium.otf", 20, HELL, a * (0.5 + 0.4 * jetzt), "m", 1.5)
        if ta < KZ_B: self.zeitung_gross(o, ta, v, y, DX)                                                          # Runde 16: „a word in the newspaper“ gross, schrumpft in den ersten Ring (Uebergabe bei KZ_B bildgleich)
    def _zbild(self, sk):
        """Zeitungsausschnitt „Der Feind.“ (zeitung.py, derselbe wie 1:15) auf Massstab sk, je Massstab zwischengespeichert (auf 1/100 gerundet)."""
        import zeitung as ZT
        im, pad = ZT.blatt(); sk = round(sk, 2); c = self.__dict__.setdefault("_zb_cache", {})
        if sk not in c:
            if len(c) > 40: c.clear()
            c[sk] = im if sk == 1.0 else im.resize((max(2, int(im.size[0] * sk + 0.5)), max(2, int(im.size[1] * sk + 0.5))), Image.LANCZOS)
        return c[sk], im.size[0] / drei.QS, im.size[1] / drei.QS
    def _kringel(self, o, c, sk, a, u):
        """roter Stiftkringel um die Schlagzeile (Mitte c, Massstab sk), u = gezeichneter Anteil 0..1 – etwas mehr als ein Umlauf, leicht schief."""
        if a <= 0.004 or u <= 0.004: return
        n = 60; P = []
        for k in range(int(n * u) + 1):
            w = -2.6 + 2 * math.pi * 1.12 * k / n; rr = 1.0 + 0.035 * math.sin(3 * w + 0.7) + 0.03 * k / n
            P.append((c[0] + (162.0 * math.cos(w) - 4.0 * math.sin(w)) * rr * sk, c[1] + (31.0 * math.sin(w) - 4.5 * math.cos(w)) * rr * sk))
        if len(P) > 1: o.line(P, (196, 40, 34), max(1.2, 5.0 * sk), a)
    def zeitung_gross(self, o, ta, v, y, DX):
        """Runde 16 (Leiter, Video 10:37: „THE ENEMY“ war eine fast leere dunkle Flaeche): 634,55–KZ_A liegt der Ausschnitt „Der Feind.“ gross in
        der Mitte, ein roter Kringel um die Schlagzeile (das eine Wort); KZ_A–KZ_B schrumpft er in den ersten Ring der Kette (Endmassstab S1 = der von
        zeitung_klein; ab KZ_B zeichnet zeitung_klein ihn bildgleich weiter)."""
        S0, S1 = 1.28, 0.255; x1 = 960.0 - 2 * DX; e = sm(ta, KZ_A, KZ_B); sk = S0 + (S1 - S0) * e
        a = v * ramp(ta, 634.45, 635.0)
        if a > 0.004:
            im, w, h = self._zbild(sk); cx = 960.0 + (x1 - 960.0) * e; cy = (y + 22.0) + (y - (y + 22.0)) * e - 14.0 * (1 - ramp(ta, 634.45, 635.1)) * (1 - e)   # gleitet sacht von unten herein
            blase.einsetzen(o, im, cx - w * sk / 2, cy - h * sk / 2, a)
            self._kringel(o, (cx + (304.0 - w / 2) * sk, cy + (120.0 - h / 2) * sk), sk, a, ramp(ta, 635.0, 635.7))
            al = a * (1 - ramp(ta, KZ_A - 0.1, KZ_A + 0.3)); o.text((960, y + 22.0 + h * S0 / 2 + 16), "A WORD", "Inter-Bold.otf", 30, ROT, al, "m", 2.5); o.text((960, y + 22.0 + h * S0 / 2 + 58), "IN THE NEWSPAPER", "Inter-Medium.otf", 20, HELL, al * 0.9, "m", 1.5)
    def zeitung_klein(self, o, c, a, sk=0.255):
        """der geschrumpfte Ausschnitt im ersten Ring (mit Kringel) – bleibt, wenn die Kette weiterlaeuft, wie die anderen Zeichen gedimmt."""
        if a <= 0.004: return
        im, w, h = self._zbild(sk); blase.einsetzen(o, im, c[0] - w * sk / 2, c[1] - h * sk / 2, a); self._kringel(o, (c[0] + (304.0 - w / 2) * sk, c[1] + (120.0 - h / 2) * sk), sk, a, 1.0)
    def s_nacht(self, ta):
        R, W = self.R, self.W; cam = MS.fahrt(self.k_nacht, ta); nacht = 0.45 + 0.37 * sm(ta, 626.0, 631.5); W.licht(nacht); self.nacht_neutral(0.35 + 0.45 * sm(ta, 640.0, 646.8)); W.schatten((self.mi, MS.YW + 20.0, self.zb), 170.0); W.welt(cam, ta, nacht); self.leben(cam, ta, nacht)
        if ta < 628.0: self.einschlaege(ta)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam, nacht)); e = 1 - sm(ta, 634.0, 634.8) * 0.0
        F = ((630.1, self.q_b[0], 1, "ruf", "r"), (631.1, self.q_d[0], -1, "spaten", "l"), (632.4, self.q_b[1], 1, "note", "r"), (633.0, self.q_d[1], -1, "note", "l"))
        for (t0, p, ri, sym, seite) in F:
            a = ramp(ta, t0, t0 + 0.4) * (1 - sm(ta, 646.6, 647.3)); self.schall(o, cam, p, ri, ta, a * (1 - 0.6 * sm(ta, 634.0, 634.8)), AMBER if sym != "spaten" else HELL); blase.zeichne(o, cam, (p[0], p[1], p[2] + 0.9), sym, a * (1 - sm(ta, 634.0, 634.8)), seite, 1.2)
        am = auf(ta, 627.3, 630.2, 0.5); KG.schild(o, (self.mi, MS.YW + 125.0, self.zb + 2.0), "WITHIN EARSHOT", am, 0, -150, 30, AMBER, dot=False)
        KG.tafel(o, "VOICES · SPADES · SINGING", "ACROSS LESS THAN 100 M", auf(ta, 630.2, 634.2)); self.kette(o, ta)
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ D · Wenzl darf ihn nicht sehen
    def nacht_neutral(self, k):
        """Runde 9d: blaues Nachtlicht anteilig k zum Ton der Kopf-Aufnahme (Feldgrau grau-gruenlich wie m_heiligabend) – kein Farbsprung am Schnitt 647."""
        E = self.R.env; Z = dict(sunCol=(0.66, 0.69, 0.72), skyCol=(0.52, 0.54, 0.55), gndCol=(0.32, 0.33, 0.32), fogCol=(0.12, 0.14, 0.17))
        for key, z in Z.items(): E[key] = tuple(c + (zz - c) * k for c, zz in zip(E[key], z))
    def s_kopf(self, ta):
        R, W = self.R, self.W; gx, zb = self.gx, self.zb; zf = zb + 0.04 - MS.TIEF_F; A_ = 1.7; yc = MS.YW + A_; el = 7.0; d = 6.3 - 0.4 * sm(ta, 646.6, 652.2); nacht = 0.80
        cam = schnittcam((gx - 1.05, MS.YW, zf + 1.62), d, 180.0, el, 24.0, d * math.cos(math.radians(el)) - A_)
        W.licht(nacht); W.schatten((gx, MS.YW + 10.0, zb), 80.0); E = R.env                    # Runde 9c: Nachtlicht in der Nahaufnahme neutraler – Feldgrau soll grau-gruenlich bleiben, nicht blau/mint
        E["sunCol"] = (0.66, 0.69, 0.72); E["skyCol"] = (0.52, 0.54, 0.55); E["gndCol"] = (0.32, 0.33, 0.32); E["fogCol"] = (0.12, 0.14, 0.17)   # Ton wie m_heiligabend (abgenommenes Feldgrau bei Nacht), etwas dunkler wegen Regen
        if self._yc != yc: W.schnitt(yc, "sA"); self._yc = yc
        W.welt(cam, ta, nacht); self.leben(cam, ta, nacht); R.draw(W.tmp["sA"], I.tr(0, 0, 0)); W.wenzl_wasser(4.9 + 0.25 * math.sin(0.8 * ta)); W.ratte(ta, MS.YW - 5.0, 7.0, 6.0)
        ka = 0.8 + 0.2 * math.sin(2.2 * ta) + 0.5 * auf(ta, 649.5, 651.5, 0.5); R.line(self.l_kante2, ROT3, 6.0, 0.10 * ka, emis=1.2, depth=False); R.line(self.l_kante2, ROT3, 2.4, 0.55 * min(1.0, ka), emis=1.3, depth=False)   # Runde 9d: nur kurz ueber Wenzls Brustwehr, dezent (die Kante aus A als Erinnerung)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam, nacht)); wk = W.wenzl_kopf; pv = (gx - 2.9, MS.YW - 2.0, self.zc + 0.45)
        self.schall(o, cam, (gx - 8.5, MS.YW - 2.0, self.zc + 1.0), 1, ta, 0.9, AMBER, 3, 5.5); blase.zeichne(o, cam, pv, "ruf", ramp(ta, 646.8, 647.4), "r", 1.2)
        a = auf(ta, 649.3, 651.9, 0.4); q0 = px2(cam, (wk[0] - 0.12, wk[1], wk[2] - 0.08)); q1 = px2(cam, (gx - 1.25, MS.YW, self.zc))
        if a > 0 and q0 and q1:
            u = sm(ta, 649.5, 650.4); q = (q0[0] + (q1[0] - q0[0]) * u, q0[1] + (q1[1] - q0[1]) * u); gestrichelt(o, q0, q, AMBER, 3.0, a, 7); k = a * ramp(ta, 650.3, 650.6)
            o.line([(q1[0] - 13, q1[1] - 13), (q1[0] + 13, q1[1] + 13)], ROT, 4.5, k); o.line([(q1[0] - 13, q1[1] + 13), (q1[0] + 13, q1[1] - 13)], ROT, 4.5, k)
        KG.schild(o, (wk[0] + 0.25, wk[1], wk[2] - 0.55), "WENZL", auf(ta, 647.2, 651.6), 170, 60, 26, AMBER); KG.tafel(o, "HEARD · NEVER SEEN", None, auf(ta, 647.4, 651.5))
        return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ E · drueben derselbe Schlamm; Henry Williamson
    def k_plug(self, o, ta, a, angriff=False):
        """Karte Messines – Ploegsteert: (E) der Weg nach Sueden zum Wald, London Rifle Brigade; (I) der Angriff vom 19. Dezember bei St. Yvon."""
        if a <= 0.004: return
        z = 1.0 if angriff else math.exp(math.log(1.45) * sm(ta, 658.6, 660.6)); im, px = self.kzoom("pl", z, (self.lrb[0] - 0.004, self.lrb[1])); self.lege(o, im, a); grund(o, px, a)
        flaeche(o, [px(*p) for p in self.wald], (46, 78, 52), 0.55 * a); o.line([px(*p) for p in self.wald], (88, 128, 92), 2.0, a * 0.8)
        KG.strich(o, KG.glatt([px(*p) for p in self.linie_b], 2), 1.0, KHAKI, 3.0, a * 0.9); KG.strich(o, KG.glatt([px(*p) for p in self.linie_d], 2), 1.0, ROT, 4.0, a)
        for (lo, la, s_) in ((2.882, 50.786, "WYTSCHAETE"), (2.953, 50.745, "WARNETON"), (2.880, 50.727, "PLOEGSTEERT"), (2.853, 50.758, "WULVERGHEM"), (2.9185, 50.7275, "LE GHEER")): q = px(lo, la); o.dot(q, 4, DIM, a * 0.8); o.text((q[0] + 10, q[1] - 9), s_, "Inter-Medium.otf", 15, DIM, a * 0.8, "l", 1.5)
        q = px(2.862, 50.768); o.text(q, "BRITISH SIDE", "Inter-Bold.otf", 30, KHAKI, a, "m", 2.5); q = px(2.945, 50.762); o.text(q, "GERMAN SIDE", "Inter-Bold.otf", 30, (236, 110, 96), a, "m", 2.5)   # Runde 10 (Nutzer 655: klarer, wer wo): groessere Seitennamen in den Linienfarben
        KG.strich(o, KG.glatt([px(*p) for p in ((2.800, 50.748), (2.84, 50.752), (2.87, 50.7545), (2.90, 50.7525), (2.93, 50.748), (2.953, 50.744), (2.99, 50.742))], 2), 1.0, (62, 92, 132), 3.0, a * 0.8); q = px(2.842, 50.7545); o.text((q[0], q[1] - 20), "DOUVE", "Inter-Medium.otf", 13, (96, 128, 170), a * 0.9, "l", 1.5)
        if not angriff: q = px(*YVON); o.dot(q, 4, DIM, a * 0.8); o.text((q[0] + 10, q[1] - 9), "ST. YVON", "Inter-Medium.otf", 15, DIM, a * 0.8, "l", 1.5)
        mp = px(*MESS); o.dot(mp, 7, AMBER, a, outline=(255, 255, 255)); o.text((mp[0] + 16, mp[1] - 30), "MESSINES", "Inter-Bold.otf", 24, AMBER, a, "l", 2.5)
        x0, y0 = 96.0, 900.0 if not angriff else 150.0; L = (px(2.90, 50.75)[0] - px(2.90 - 1.0 / 70.43, 50.75)[0]); o.line([(x0, y0), (x0 + L, y0)], HELL, 2.5, a * 0.9); o.line([(x0, y0 - 7), (x0, y0 + 7)], HELL, 2.5, a * 0.9); o.line([(x0 + L, y0 - 7), (x0 + L, y0 + 7)], HELL, 2.5, a * 0.9); o.text((x0 + L / 2, y0 - 30), "1 KM", "Inter-Medium.otf", 16, HELL, a * 0.9, "m", 1.5)
        wq = px(*ll(front.PLOEGSTEERT_WALD))
        if not angriff:
            o.text((mp[0] + 18, mp[1] + 2), "WENZL'S TRENCH", "Inter-Medium.otf", 15, AMBER, a * 0.9, "l", 1.5)
            P = KG.glatt([px(*p) for p in self.weg_s], 2); KG.weg(o, [(x - 16, y) for x, y in P], sm(ta, 655.0, 657.8), HELL, a, 3.5); t1 = a * ramp(ta, 655.9, 656.4); o.text((wq[0], wq[1] - 18), "PLOEGSTEERT WOOD", "Inter-Bold.otf", 22, (150, 196, 150), t1, "m", 2.5)
            t2 = a * ramp(ta, 657.0, 657.4); o.text((wq[0], wq[1] + 12), "“PLUG STREET”", "Inter-Bold.otf", 30, KHAKI, t2, "m", 2.5)
            t3 = a * ramp(ta, 658.7, 659.1); e = px(*self.lrb); e = (e[0] - 16, e[1]); o.dot(e, 8 + 16 * (1 - ramp(ta, 658.7, 659.8)), KHAKI, t3 * 0.3); o.dot(e, 8, KHAKI, t3, outline=(255, 255, 255))
            o.plate((e[0] + 22, e[1] - 34, e[0] + 372, e[1] + 34), t3, border=KHAKI); o.text((e[0] + 38, e[1] - 24), "LONDON RIFLE BRIGADE", "Inter-Bold.otf", 24, KHAKI, t3, "l", 1.5, shadow=False); o.text((e[0] + 39, e[1] + 6), "1/5TH BATTALION, LONDON REGIMENT", "Inter-Medium.otf", 14, HELL, t3, "l", 1.0, shadow=False)
            KG.tafel(o, "A LITTLE WAY SOUTH", "THE BRITISH LINE · DECEMBER 1914", a * auf(ta, 655.2, 660.2))
        else:
            o.text((wq[0], wq[1] - 6), "PLOEGSTEERT WOOD", "Inter-Bold.otf", 20, (150, 196, 150), a, "m", 2.5); yv = px(*YVON); e = px(*self.lrb)
            for k, (dy, dx) in enumerate(((-0.0045, 0.0), (0.0, 0.0), (0.0045, 0.0))):                                # drei Pfeile vom Waldrand gegen die deutsche Linie
                p0 = px(YVON[0] - 0.0085, YVON[1] - 0.0035 + dy); p1 = px(YVON[0] + 0.0040, YVON[1] - 0.0035 + dy * 0.8); u = sm(ta, 767.3 + 0.25 * k, 769.2 + 0.25 * k); p = (p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u)
                if u > 0.02: o.line([p0, p], KHAKI, 6.0, a); flaeche(o, [(p[0] + 16, p[1]), (p[0] - 4, p[1] - 11), (p[0] - 4, p[1] + 11)], KHAKI, a)
            t1 = a * ramp(ta, 769.9, 770.3); xm = mp[0] - 70; o.line([(xm, mp[1]), (xm, yv[1])], HELL, 2.0, t1 * 0.9)
            for yy in (mp[1], yv[1]): o.line([(xm - 9, yy), (xm + 9, yy)], HELL, 2.0, t1 * 0.9)
            ym = (mp[1] + yv[1]) / 2; o.plate((xm - 150, ym - 28, xm - 16, ym + 28), t1); o.text((xm - 83, ym - 17), "< 3 KM", "Inter-Bold.otf", 30, TEXT, t1, "m", 2.0, shadow=False)
            t2 = a * ramp(ta, 772.4, 772.8); o.dot(yv, 8 + 16 * (1 - ramp(ta, 772.4, 773.4)), KHAKI, t2 * 0.3); o.dot(yv, 7, TEXT, a, outline=(255, 255, 255)); o.plate((yv[0] + 30, yv[1] - 62, yv[0] + 222, yv[1] - 6), t2); o.text((yv[0] + 46, yv[1] - 52), "ST. YVON", "Inter-Bold.otf", 30, TEXT, t2, "l", 2.5, shadow=False)
            KG.tafel(o, "19 DECEMBER 1914", "BRITISH ATTACK · PLOEGSTEERT WOOD", a * auf(ta, 767.1, 773.3), farbe=KHAKI)
    def s_brit(self, ta):
        R, W = self.R, self.W; ka = ramp(ta, 654.2, 655.5)
        if ka > 0.999: o = self.leer(); self.k_plug(o, ta, ka); return self.ende(o)
        yb = MS.YW - 3.0; xb = float(W.bx(yb)); zf = float(W.H(xb, yb)) + 0.04 - MS.TIEF_F; A_ = 1.7; yc = yb + A_; el = 8.0; d = 7.6 - 0.4 * sm(ta, 651.3, 655.4)
        cam = schnittcam((xb + 0.45, yb, zf + 1.30), d, 180.0, el, 24.0, d * math.cos(math.radians(el)) - A_); W.licht(0.0); W.schatten((xb, yb - 10.0, self.zb), 90.0)
        if "sC" not in W.tmp: self.schnitt_b(yc, "sC", MS.WT)
        W.welt(cam, ta, 0.0); self.leben(cam, ta, 0.0); R.draw(W.tmp["sC"], I.tr(0, 0, 0)); o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam) * (1 - ka))
        schild(o, cam, (xb + 0.12, yb, zf + 1.2), "THE BRITISH TRENCH", auf(ta, 652.1, 654.6), 170, -190, 26, KHAKI); KG.tafel(o, "THE SAME MUD", None, auf(ta, 652.0, 654.7))
        self.k_plug(o, ta, ka); return self.ende(o)
    def schnitt_b(self, yc, name="sB", wt=None):
        """Schnittflaeche quer durch den ENGLISCHEN Graben bei y = yc (gespiegeltes Profil), mit dem tiefen Wasser dieses Abschnitts."""
        W = self.W; g = Geo(); x0 = float(W.bx(yc)); P = MS.PROF_F; d = np.concatenate([[-14.0], P[:, 0], [14.0]]); hu = np.concatenate([[0.0], P[:, 1], [0.0]]); cu = np.concatenate([[0.0], P[:, 2], [0.0]]); X = x0 - d; Z = W.H(X, yc) + 0.04 + hu - cu; zu = float(W.H(x0, yc)) - 4.0
        for i in range(len(d) - 1):
            q = [(X[i], yc, zu), (X[i + 1], yc, zu), (X[i + 1], yc, Z[i + 1] - 0.22), (X[i], yc, Z[i] - 0.22)]; g.quads([q, q[::-1]], (0.25, 0.19, 0.12)); q = [(X[i], yc, Z[i] - 0.22), (X[i + 1], yc, Z[i + 1] - 0.22), (X[i + 1], yc, Z[i + 1]), (X[i], yc, Z[i])]; g.quads([q, q[::-1]], (0.36, 0.28, 0.17))
        wt = self.wt if wt is None else wt; zf = float(W.H(x0, yc)) + 0.04 - MS.TIEF_F; q = [(x0 - 0.5, yc - 0.02, zf), (x0 + 0.47, yc - 0.02, zf), (x0 + 0.47, yc - 0.02, zf + wt), (x0 - 0.5, yc - 0.02, zf + wt)]; g.quads([q, q[::-1]], (0.40, 0.45, 0.46))
        if wt > 0.55: q = [(x0 + 0.47, yc - 0.02, zf + 0.5), (x0 + 0.99, yc - 0.02, zf + 0.5), (x0 + 0.99, yc - 0.02, zf + wt), (x0 + 0.47, yc - 0.02, zf + wt)]; g.quads([q, q[::-1]], (0.40, 0.45, 0.46))
        W._mesh(name, g, False)
    def williamson(self, ta, nick):
        """Rifleman Henry Williamson: steht bis zur Huefte im Wasser, Gewehr quer vor der Brust ueber dem Wasser; verlagert das Gewicht, nickt im Stehen ein."""
        W = self.W; u = ta * 0.9; f = front.soldat(deutsch=False, nah=True, h=1.76, hair=(0.30, 0.22, 0.14), lean=0.05 + 0.10 * nick + 0.012 * math.sin(u), nod=0.05 + 0.42 * nick, step=0.10 * math.sin(u * 0.7), reach=((0.25, 0.16, 1.30 - 0.05 * nick), (0.27, -0.12, 1.14 - 0.05 * nick)))
        hl, hr = np.asarray(f.hands[0], float), np.asarray(f.hands[1], float); e = (hl - hr) / np.linalg.norm(hl - hr); I.limb(f, hr - e * 0.42, hl + e * 0.50, 0.024, 0.014, (0.30, 0.19, 0.11), 6)
        g = Geo(); g.box((-0.19, -0.17, 1.02), (-0.33, 0.17, 1.40), tuple(np.array(front.KHAKI) * 0.82)); I.add(f, g, I.tr(0, 0, 0)); M = I.place(self.xs + 0.10, self.YS, self.zfs, 0.0); W._mesh("will", f, M); self.will_kopf = (self.xs + 0.10, self.YS, self.zfs + 1.72); R = self.R
        for j in range(2): ph = (ta / 3.5 + j * 0.5) % 1.0; R.draw(self.m_ring, I.place(self.xs + 0.10, self.YS, self.zfs + self.wt + 0.03, 0.0, 0.25 + 0.30 * ph) @ I.sc(1.0, 1.0, 1.0), alpha=0.5 * (1 - ph))
    def bachbild(self, ta):
        """Lupenbild: der Bach daheim (eigenes kleines Bild, mildes Licht)."""
        R = self.R; R.env = dict(sunDir=(-0.45, -0.50, 0.74), sunCol=(0.42, 0.42, 0.42), skyCol=(0.60, 0.62, 0.66), gndCol=(0.30, 0.30, 0.28), fogCol=(0.66, 0.68, 0.70), zenith=(0.52, 0.55, 0.60), stars=0.0); R.lights = []   # Dezember, bedeckt
        R.sonne([self.m_bach, self.m_gehilfe], center=(0.0, 4.0, 0.0), radius=40.0, soft=3.0, staerke=0.30); self.W._schatten = None
        cam = KG.lupencam((0.3, 0.0, -0.1), 14.0, 9.0, 9.6 - 0.5 * sm(ta, 676.6, 683.0), 0.95, 30.0); R.begin(cam, fog=0.004); R.draw(self.m_bach); R.draw(self.m_bachw); R.draw(self.m_gehilfe, I.place(0.3, 0.0, -0.56, -1.2))
        for j in range(3): ph = (ta / 3.2 + j / 3.0) % 1.0; R.draw(self.m_ring, I.place(0.3, 0.0, -0.09, 0.0, 0.30 + 0.9 * ph), alpha=0.55 * (1 - ph))
        return self.lbild(ta)
    def s_will(self, ta):
        R, W = self.R, self.W; ka = 1 - ramp(ta, 660.2, 660.95); kw = sm(ta, *KW_EIN) if drei.LOOK else 0.0
        if ka > 0.999: o = self.leer(); self.k_plug(o, ta, 1.0); return self.ende(o)
        if kw > 0.999: o = self.leer(); self.k_wechsel(o, ta, 1.0); return self.ende(o)
        YS, xs, zf = self.YS, self.xs, self.zfs; A_ = 1.7; yc = YS + A_; el = 8.0; d = 7.3 - 0.6 * sm(ta, 660.0, 676.0); lb = None; le_ = sm(ta, 676.5, 677.5) * (1 - sm(ta, 682.2, 682.9))
        nacht = 0.80 * (0.5 - 0.5 * math.cos(2 * math.pi * (ta - 669.75) / 3.33)) if 669.75 < ta < 676.41 else 0.0; nick = sm(ta, 674.6, 675.6) * (1 - sm(ta, 676.6, 677.4))
        if le_ > 0: lb = self.bachbild(ta)
        tief = 0.55 * sm(ta, 669.4, 671.6) * (1 - sm(ta, 676.8, 679.0))                                                 # Runde 9b: waehrend „fast 1 m“ blickt die Kamera langsam tiefer, damit die Grabensohle im Bild ist
        cam = schnittcam((xs + 0.45, YS, zf + 0.98 - tief), d, 180.0, el, 24.0, d * math.cos(math.radians(el)) - A_)
        W.licht(nacht); W.schatten((xs, YS - 10.0, self.zs), 90.0)
        if self._ycb != yc: self.schnitt_b(yc); self._ycb = yc
        W.welt(cam, ta, nacht); self.fahnen(ta); W.voegel(ta, cam, nacht)
        for m in self.m_forst: R.draw(m)
        R.draw(W.tmp["sB"], I.tr(0, 0, 0)); R.draw(self.m_tief); R.draw(self.m_nachbarn); self.williamson(ta, nick)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam, nacht)); wk = self.will_kopf
        KG.schild(o, (wk[0] - 0.05, wk[1], wk[2] - 0.45), "RIFLEMAN HENRY WILLIAMSON", auf(ta, 661.0, 667.2), 150, -150, 27, KHAKI, sub="LONDON RIFLE BRIGADE · 19 YEARS OLD")
        kp = (wk[0], wk[1], wk[2] + 0.12); blase.zeichne(o, cam, kp, "buch", auf(ta, 663.5, 667.2, 0.4), "l", 1.25, "gedanke"); blase.zeichne(o, cam, kp, "brief", auf(ta, 667.6, 669.7, 0.4), "l", 1.25, "gedanke"); blase.zeichne(o, cam, kp, "schlaf", auf(ta, 674.9, 676.9, 0.4), "l", 1.15, "gedanke")
        KG.tafel(o, "OFFICE CLERK", "LONDON · BEFORE THE WAR", auf(ta, 663.5, 667.2)); KG.tafel(o, "LETTER TO HIS MOTHER", "MID-DECEMBER 1914", auf(ta, 667.6, 682.4))
        am = auf(ta, 671.6, 676.6, 0.4); xw = float(self.W.bx(yc)) - 0.44; pa = px2(cam, (xw, yc - 0.05, zf)); pb = px2(cam, (xw, yc - 0.05, zf + self.wt))   # Runde 9c: an der Wasserkante des Schnitts (x0 = bx(yc), nicht bx(YS))
        if am > 0 and pa and pb:
            o.line([pa, pb], AMBER, 3.0, am)
            for q in (pa, pb): o.line([(q[0] - 10, q[1]), (q[0] + 10, q[1])], AMBER, 3.0, am)
            ym = min((pa[1] + pb[1]) / 2, 1000.0); xl = pa[0] + 22 if pa[0] < 1600 else pa[0] - 250                    # Schild immer im Bild (Runde 9b)
            o.plate((xl, ym - 36, xl + 228, ym + 36), am); o.text((xl + 114, ym - 27), "ALMOST 1 M", "Inter-Bold.otf", 30, AMBER, am, "m", 1.5, shadow=False); o.text((xl + 114, ym + 9), "MUD AND WATER", "Inter-Medium.otf", 15, HELL, am, "m", 1.5, shadow=False)
        az = auf(ta, 669.6, 676.7, 0.4)
        if az > 0:                                                                                                   # zwei Tage, zwei Naechte: vier Felder fuellen sich im Zeitraffer
            x0, y0 = 70.0, 70.0; o.plate((x0, y0, x0 + 588, y0 + 150), 0.85 * az); ph = (ta - 669.75) / 3.33 * 2.0
            for k, s_ in enumerate(("DAY", "NIGHT", "DAY", "NIGHT")):
                v = float(np.clip(ph - k + 0.5, 0.0, 1.0)); xx = x0 + 24 + 138 * k; col = AMBER if k % 2 == 0 else (120, 150, 220); o.plate((xx, y0 + 22, xx + 124, y0 + 78), az * (0.25 + 0.75 * v), fill=tuple(int(c * (0.25 + 0.55 * v)) for c in col), border=col); o.text((xx + 62, y0 + 36), s_, "Inter-Bold.otf", 22, TEXT, az * (0.4 + 0.6 * v), "m", 1.5, shadow=False)
            o.text((x0 + 24, y0 + 100), "2 DAYS · 2 NIGHTS · STANDING", "Inter-Medium.otf", 22, HELL, az, "l", 1.5, shadow=False)
        if lb is not None: KG.lupe(o, lb, (1500, 400), 255, anker=px2(cam, kp), titel="50 HOURS", unter="THE LITTLE RIVER BACK HOME", seite="u", ein=le_)
        self.k_plug(o, ta, ka); self.k_wechsel(o, ta, kw); return self.ende(o, nacht)

    # ------------------------------------------------------------------------------------------------ F · der Meldegaenger
    def hofbild(self, cam, ta, nacht=0.0, fog=None):
        R, W = self.R, self.W; W.licht(nacht); W.schatten((self.hof[0] - 10.0, self.hof[1], self.zh), 110.0 if cam.dist < 200 else 420.0); R.sonne([W.m_dorf, W.m_klein, W.m_mitte, self.m_hof], center=(self.hof[0] - 12.0, self.hof[1] + 2.0, self.zh), radius=70.0 if cam.dist < 200 else 600.0, soft=2.5, staerke=0.42); W._schatten = None
        W.welt(cam, ta, nacht, fog=fog); self.leben(cam, ta, nacht); R.draw(self.m_hof); R.draw(self.m_pfad); p = self.kamin_h
        self.fahne(p, ta, 1.8)
        if nacht < 0.3: R.draw(W.m_laterne, I.place(self.tuer[0] - 0.02, self.tuer[1] + 0.9, self.zh + 2.1, 0.0, 0.9), emis=0.6, lit=0.0)
        if 695.0 < ta < 704.0:                                                                                       # ein zweiter Melder verlaesst den Hof (Meldungen zurueck) – nur in der Luftaufnahme, die Nahaufnahme gehoert dem Mann aus der 1. Kompanie
            s = float(self.pfad[1][-1]) - 1.2 - 1.32 * (ta - 695.0)
            if s > 0.5:
                x, y, z, w = self.auf_pfad(s); x, y = x - 1.0 * math.sin(w), y + 1.0 * math.cos(w); R.draw(self.m_melder[int(-s / 1.42 * self.NM) % self.NM], I.place(x, y, z, w + math.pi))
    def auf_pfad(self, s):
        Q, S, Z = self.pfad; s = float(np.clip(s, 0.0, S[-1] - 0.05)); x = float(np.interp(s, S, Q[:, 0])); y = float(np.interp(s, S, Q[:, 1])); x2 = float(np.interp(s + 0.6, S, Q[:, 0])); y2 = float(np.interp(s + 0.6, S, Q[:, 1])); return x, y, float(np.interp(s, S, Z)), math.atan2(y2 - y, x2 - x)
    def zugbild(self, ta):
        """Runde 15 (Nutzer 5:18: oben rechts statt der Skizze „die Zugszene von damals“): Lupenbild – der Mann aus der 1. Kompanie schreibt im Abteil
        3. Klasse in sein Notizbuch, wie in f_fahrt (229–233 s): dieselbe Einrichtung (abteil.innen_geo), dieselben Mitreisenden (leute_geo) und derselbe
        Schreiber (abteil.schreiber); draussen zieht die Landschaft vorbei. Eigene kleine Welt im Ursprung (wie bachbild), eigenes Licht (Oktobermorgen).
        ANNAHME wie in abteil.py (Bauart, Sitzordnung); kein Gesicht, kein lesbarer Wortlaut."""
        import abteil as AB
        R, W = self.R, self.W
        if not hasattr(self, "m_abteil"): self.m_abteil = R.mesh(AB.innen_geo(True)); self._ab_land = self._abteil_land()
        t_ = 220.0 + (ta - 687.4)                                                                                    # Schreibzeit wie in f_fahrt (Zeile je 3,3 s), ohne das Aufsehen 229–231
        R.env = dict(sunDir=(-0.25, 0.75, 0.6), sunCol=(1.10, 0.96, 0.80), skyCol=(0.62, 0.62, 0.66), gndCol=(0.36, 0.30, 0.24), fogCol=(0.86, 0.82, 0.74), zenith=(0.78, 0.80, 0.84), stars=0.0)
        R.lights = [((0.0, 1.0, 1.6), 3.2, (1.0, 0.88, 0.66))]
        W._mesh("ab_schr", AB.schreiber(t_), False); W._mesh("ab_leute", AB.leute_geo(t_), False); ms, ml = W.tmp["ab_schr"], W.tmp["ab_leute"]; Ms = I.place(-0.86, -0.30, 0.0, 0.0)
        R.sonne([self.m_abteil], center=(0.0, 0.0, 1.0), radius=4.0, soft=2.0, staerke=0.30); W._schatten = None
        cam = Cam((-0.62, -0.28, 0.90), 3.0, 340.0, 12.0, 30.0); R.begin(cam, fog=0.0)
        m_land, m_himmel = self._ab_land; x = -((t_ * 3.5) % 60.0); R.draw(m_himmel, I.tr(0, 0, 0), lit=0.0, tint=(0.80, 0.84, 0.90, 1.0)); R.draw(m_land, I.tr(x, 0, 0), lit=0.0); R.draw(m_land, I.tr(x + 60.0, 0, 0), lit=0.0)
        R.draw(self.m_abteil); R.draw(ml); R.draw(ms, Ms)
        return self.lbild()
    def _abteil_land(self):
        """Landschaft vor dem Abteilfenster (wie abteil.Abteil: Haeuser, Baeume, Hang; wiederholt sich alle 60 m) und heller Himmel."""
        k = Geo(); r = np.random.default_rng(5); k.box((-40, 9.0, -6.0), (100, 9.2, 1.2), (0.46, 0.56, 0.62)); k.box((-40, 8.0, -6.0), (100, 8.1, 0.9), (0.46, 0.50, 0.30))
        for i in range(34):
            x = -38 + 4.0 * i + r.uniform(-1, 1); h = r.uniform(0.9, 1.6); c = ((0.80, 0.74, 0.62), (0.74, 0.66, 0.54), (0.84, 0.80, 0.70))[i % 3]
            if i % 4 == 3: I.limb(k, (x, 6.5, 0.4), (x, 6.5, 1.3), 0.05, 0.04, (0.25, 0.18, 0.12), 5); k.sphere((x, 6.5, 1.75), 0.5, (0.36, 0.44, 0.20), 0.0, 8, 6)
            else: k.box((x - 0.5, 6.3, 0.3), (x + 0.5, 7.0, 0.3 + h), c); k.box((x - 0.56, 6.25, 0.3 + h), (x + 0.56, 7.05, 0.42 + h), (0.52, 0.24, 0.18))
        h = Geo(); h.box((-60, 30, -8), (120, 30.2, 12), (1, 1, 1)); return self.R.mesh(k), self.R.mesh(h)
    def tagebuch(self, o, ta, a):
        """Runde 12 (Nutzer 5:17: kurzer Tagebucheintrag oben rechts, Zug): aufgeschlagenes Tagebuch des Mannes aus der 1. Kompanie – unleserliche Zeilen (KEIN erfundener
        Wortlaut), daneben eine kleine Bleistiftskizze: der Zug am Rhein. Der Inhalt („die Brust zu eng am Rhein“) steht nur im Sprechertext."""
        if a <= 0.004: return
        x0, y0, w, h = 1350.0 + 30 * (1 - a), 60.0, 500.0, 300.0; flaeche(o, [(x0 + 7, y0 + 9), (x0 + w + 7, y0 + 9), (x0 + w + 7, y0 + h + 9), (x0 + 7, y0 + h + 9)], (4, 6, 12), 0.45 * a)
        flaeche(o, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], PAPIER, a); o.line([(x0 + w / 2, y0 + 6), (x0 + w / 2, y0 + h - 6)], (170, 160, 140), 2.0, a)
        rr = np.random.default_rng(17); bl = (70, 76, 92)
        for k in range(8):                                                                                           # linke Seite: Zeilen (nicht lesbar)
            yy = y0 + 40 + 30 * k; xe = x0 + w / 2 - 24 - rr.uniform(0, 70 if k % 3 == 2 else 20); P = [(xx, yy + 2.0 * math.sin(xx * 0.35 + k)) for xx in np.linspace(x0 + 22, xe, 26)]; o.line(P, bl, 2.2, a * 0.75)
        cx, cy = x0 + w * 0.75, y0 + 150.0                                                                            # rechte Seite: Skizze Rhein mit Zug
        o.line([(cx - 105 + 14 * j, cy + 52 + 5 * math.sin(j * 1.3)) for j in range(16)], (90, 110, 150), 2.4, a * 0.9); o.line([(cx - 105 + 14 * j, cy + 68 + 4 * math.sin(j * 1.1 + 1)) for j in range(16)], (90, 110, 150), 2.0, a * 0.7)
        o.line([(cx - 110, cy + 30), (cx + 110, cy + 30)], bl, 2.0, a * 0.9)
        for j in range(4):
            xx = cx - 100 + 52 * j; o.line([(xx, cy + 26), (xx, cy - 4), (xx + 46, cy - 4), (xx + 46, cy + 26), (xx, cy + 26)], bl, 2.2, a * 0.9); o.dot((xx + 10, cy + 30), 4, bl, a * 0.9); o.dot((xx + 36, cy + 30), 4, bl, a * 0.9)
        o.line([(cx - 100, cy - 4), (cx - 100, cy - 18), (cx - 88, cy - 18), (cx - 88, cy - 4)], bl, 2.2, a * 0.9)
        for j in range(3): o.dot((cx - 92 + 9 * j, cy - 28 - 11 * j), 4 + 2 * j, (120, 120, 126), a * 0.45)
        o.line([(cx - 40, cy - 70), (cx - 22, cy - 92), (cx - 6, cy - 80), (cx + 10, cy - 104), (cx + 30, cy - 76), (cx + 60, cy - 66)], bl, 1.8, a * 0.6)   # Burg/Hang als Strich
        o.text((x0 + w / 2, y0 + h + 22), "HIS DIARY · ON THE RHINE, OCTOBER 1914", "Inter-Bold.otf", 18, TEXT, a, "m", 1.5)
    def k_wechsel(self, o, ta, a):
        """Runde 15 (Nutzer 5:07–5:11: „auf der Karte zeigen, von wo nach wo wir uns bewegen“, vorher schneller Flug ueber das Feld): Karte Messines,
        Williamsons Graben -> Regimentsstab als Weg; die Karte zoomt zuegig auf den Hof, dann setzt die echte Sicht dort ein (s_melder ab KW_AUS).
        Runde 17 (Nutzer T2 5:08: „wir waren bei 4:44 in St. Yvon, jetzt geht es zurueck in den NORDEN zu Wenzl – der Weg muss von St. Yvon nach oben zum
        Regimental Staff fuehren“): Williamson steht hier jetzt dort, wo ihn die Plug-Street-Karte (k_plug, 655–660) gezeigt hat – London Rifle Brigade am
        Waldrand bei St. Yvon (self.lrb, etwa 2,5 km suedlich) –, nicht mehr am Modellgraben gegenueber Wenzl (der Schnittbild-Graben von s_will ist nur ein
        Abschnitt des Modells, ANNAHME wie im Kopf). Die Karte zeigt zuerst beide Orte (Sued unten, Nord oben), der Weg laeuft nach NORDEN zum Stab, dann
        zoomt die Karte auf den Hof."""
        if a <= 0.004: return
        wl, hf, wz = self.lrb, ll(self.hof), ll((self.gx, MS.YW)); m0 = ((wl[0] + hf[0]) / 2 - 0.004, (wl[1] + hf[1]) / 2 + 0.001)
        b0 = max(0.045, 1.5 * abs(hf[1] - wl[1]) / 0.356, 2.4 * abs(hf[0] - wl[0])); b1 = 0.030; u = sm(ta, 682.7, 684.1); b = math.exp(math.log(b0) + (math.log(b1) - math.log(b0)) * u)
        lon0, lat0 = m0[0] + (hf[0] - m0[0]) * u, m0[1] + (hf[1] - m0[1]) * u
        im, px = self.K.bild(float(lon0), float(lat0), float(b), {K.B: (HELL, 0.10), K.F: (HELL, 0.10)}); self.lege(o, im, a); grund(o, px, a, haeuser=False)
        flaeche(o, [px(*p) for p in self.wald], (46, 78, 52), 0.45 * a); o.text(px(*ll(front.PLOEGSTEERT_WALD)), "PLOEGSTEERT WOOD", "Inter-Medium.otf", 16, (150, 196, 150), a * 0.9, "m", 2.0)
        KG.strich(o, KG.glatt([px(*p) for p in self.linie_d], 2), 1.0, (150, 150, 160), 3.0, a * 0.8); KG.strich(o, KG.glatt([px(*p) for p in self.linie_b], 2), 1.0, ROT, 4.0, a)  # Runde 15: britische Linie rot wie in allen Karten
        mp = px(*MESS); o.dot(mp, 5, DIM, a * 0.9); o.text((mp[0] + 12, mp[1] - 26), "MESSINES", "Inter-Bold.otf", 20, DIM, a * 0.9, "l", 2.5)
        yv = px(*YVON); o.dot(yv, 4, DIM, a * 0.8); o.text((yv[0] + 10, yv[1] - 9), "ST. YVON", "Inter-Medium.otf", 15, DIM, a * 0.8, "l", 1.5)
        q = px(*wl); q = (q[0] - 16, q[1]); o.dot(q, 8, KHAKI, a, outline=(255, 255, 255)); o.text((q[0] - 16, q[1] - 34), "WILLIAMSON", "Inter-Bold.otf", 22, KHAKI, a, "r", 2.0); o.text((q[0] - 16, q[1] + 8), "PLUG STREET", "Inter-Medium.otf", 15, HELL, a * 0.9, "r", 1.5)
        z = px(*wz); o.dot(z, 6, AMBER, a * 0.9, outline=(255, 255, 255)); o.text((z[0] + 14, z[1] + 10), "WENZL'S TRENCH", "Inter-Medium.otf", 16, AMBER, a * 0.9, "l", 1.5)
        h = px(*hf); P = bez(q, h, 0.12); w = sm(ta, 681.9, 683.3); KG.weg(o, P, w, AMBER, a, 4.0)                    # nach Norden, leicht nach Osten ausholend (hinter der deutschen Linie entlang ist nur Sinnbild: es ist der Ortswechsel der Erzaehlung)
        nx, ny = 300.0, 905.0; o.line([(nx, ny), (nx, ny - 52)], HELL, 2.0, a * 0.85); flaeche(o, [(nx, ny - 62), (nx - 8, ny - 46), (nx + 8, ny - 46)], HELL, a * 0.85); o.text((nx + 14, ny - 40), "N", "Inter-Bold.otf", 16, HELL, a * 0.85, "l", 1.5)   # Nordpfeil am Massstab
        th = a * ramp(ta, 682.8, 683.2); o.dot(h, 8 + 16 * (1 - ramp(ta, 683.0, 684.0)), AMBER, th * 0.3); o.dot(h, 8, AMBER, th, outline=(255, 255, 255)); o.text((h[0] + 18, h[1] - 12), "REGIMENTAL STAFF", "Inter-Bold.otf", 24, TEXT, th, "l", 2.0)
        x0, y0 = 96.0, 900.0; L = px(2.90 + 0.5 / 70.43, 50.75)[0] - px(2.90, 50.75)[0]; o.line([(x0, y0), (x0 + L, y0)], HELL, 2.5, a * 0.9); o.line([(x0, y0 - 7), (x0, y0 + 7)], HELL, 2.5, a * 0.9); o.line([(x0 + L, y0 - 7), (x0 + L, y0 + 7)], HELL, 2.5, a * 0.9); o.text((x0 + L / 2, y0 - 30), "500 M", "Inter-Medium.otf", 16, HELL, a * 0.9, "m", 1.5)
    def s_melder_cam(self, ta):
        L = float(self.pfad[1][-1]); s = L - 1.2 - 1.32 * (695.6 - ta); x, y, z, w = self.auf_pfad(s); x1, y1, z1, w1 = self.auf_pfad(s + 1.5); azc = 90.0 - math.degrees(self.auf_pfad(s - 1.0)[3]) * 0.5 - math.degrees(w1) * 0.5
        return Cam((x + 0.9 * math.cos(w), y + 0.9 * math.sin(w), z + 1.45), 6.4 - 0.6 * sm(ta, 683.0, 694.0), azc + 9.0, 7.0, 40.0)
    def s_melder(self, ta):
        R, W = self.R, self.W; ez = auf(ta, 687.4, 690.8, 0.45) if drei.LOOK else 0.0; lz = self.zugbild(ta) if ez > 0.004 else None   # Runde 15: Lupe Zug (vor dem Hofbild rendern: eigenes Licht)
        L = float(self.pfad[1][-1]); v = 1.32; s = L - 1.2 - v * (695.6 - ta); x, y, z, w = self.auf_pfad(s); az = 90.0 - math.degrees(w)
        x1, y1, z1, w1 = self.auf_pfad(s + 1.5); azc = 90.0 - math.degrees(self.auf_pfad(s - 1.0)[3]) * 0.5 - math.degrees(w1) * 0.5
        cam = Cam((x + 0.9 * math.cos(w), y + 0.9 * math.sin(w), z + 1.45), 6.4 - 0.6 * sm(ta, 683.0, 694.0), azc + 9.0, 7.0, 40.0)
        if drei.LOOK and ta < KW_AUS[0]: o = self.leer(); self.k_wechsel(o, ta, 1.0); return self.ende(o)   # Runde 15: bis hier nur die Karte (Ortswechsel)
        if drei.LOOK and ta < FLUG_B:                                                                                   # Runde 15 (Nutzer 5:11: „ab da deutlich langsamer“): die echte Sicht setzt hinter dem Melder ein (16 m, 20°)
            u = sm(ta, FLUG_A, FLUG_B); a1 = cam.az                                                                     # und senkt sich in EINER weichen Bewegung hinter den Melder (Ziel folgt ihm; Abstand log.)
            cam = Cam(cam.target, math.exp(math.log(16.0) + (math.log(cam.dist) - math.log(16.0)) * u), a1, 20.0 + (cam.el - 20.0) * u, 40.0)
        self.hofbild(cam, ta)
        R.draw(self.m_melder[int(s / 1.42 * self.NM) % self.NM], I.place(x, y, z, w))
        for j in range(2): u = (ta * 0.45 + j * 0.5) % 1.0; R.draw(W.m_rauch, I.place(x + (0.28 + 0.3 * u) * math.cos(w), y + (0.28 + 0.3 * u) * math.sin(w), z + 1.58 + 0.12 * u, 0.0, 0.05 + 0.13 * u), alpha=0.28 * (1 - u) * (u < 0.6), depth_write=False)
        o = Overlay(cam); self.k_wechsel(o, ta, 1.0 - sm(ta, *KW_AUS) if drei.LOOK and ta < KW_AUS[1] else 0.0); self.regnen(o, ta, 0.35 * self.regen_a(cam))
        KG.schild(o, (x, y, z + 1.15), "THE MAN FROM THE 1ST COMPANY", auf(ta, 686.4, 690.6), 170, -150, 26, TEXT); KG.tafel(o, "A DIFFERENT DECEMBER", None, auf(ta, 683.4, 686.2)); KG.tafel(o, "DISPATCH RUNNER", "REGIMENTAL STAFF · SINCE NOVEMBER 1914", auf(ta, 690.9, 694.4)); self.tagebuch(o, ta, auf(ta, 687.4, 690.8, 0.4) if not drei.LOOK else 0.0)
        if lz is not None: KG.lupe(o, lz, (1640.0, 250.0), 190, anker=px2(cam, (x, y, z + 1.78)), titel="HIS DIARY", unter="ON THE RHINE, OCTOBER 1914", seite="l", ein=ez)
        return self.ende(o)
    def s_hof(self, ta):
        R, W = self.R, self.W; fx, fy = self.hof; zh = self.zh
        keys = [(694.0, (fx - 190.0, fy + 110.0, zh, 620.0, 290.0, 33.0, 36.0)), (697.6, (fx - 215.0, fy + 118.0, zh, 690.0, 288.5, 35.0, 36.0)), (703.2, (-190.0, 930.0, zh - 20.0, 1650.0, 279.0, 44.0, 36.0)), (705.2, (-205.0, 934.0, zh - 20.0, 1680.0, 278.6, 44.4, 36.0))]
        cam = MS.fahrt(keys, ta); lb = None; le_ = sm(ta, 701.9, 702.8) * (1 - sm(ta, 704.0, 704.7))
        if le_ > 0:
            gx, zb = self.gx, self.zb; zf = zb + 0.04 - MS.TIEF_F; yc = MS.YW + 1.7; c2 = schnittcam((gx - 0.3, MS.YW, zf + 1.0), 6.4, 180.0, 9.0, 24.0, 6.4 * math.cos(math.radians(9.0)) - 1.7); W.licht(0.0); W.schatten((gx, MS.YW + 10.0, zb), 80.0)
            if self._yc != yc: W.schnitt(yc, "sA"); self._yc = yc
            W.welt(c2, ta, 0.0); self.leben(c2, ta, 0.0); R.draw(W.tmp["sA"], I.tr(0, 0, 0)); W.wenzl_wasser(ta - 564.0); lb = self.lbild(ta)
        self.hofbild(cam, ta); Q, S = self.route; hin = sm(ta, 699.1, 700.6); rueck = sm(ta, 700.8, 702.2); al = auf(ta, 698.9, 704.6, 0.5); to = max(hin, 0.001)
        R.line(self.l_route, (1.0, 1.0, 1.0), 7.0, 0.18 * al, emis=1.2, to=to, depth=False); R.line(self.l_route, (0.92, 0.94, 1.0), 2.8, 0.85 * al, emis=1.5, to=to, depth=False)
        if al > 0: u = hin - rueck; s = u * S[-1]; x = float(np.interp(s, S, Q[:, 0])); y = float(np.interp(s, S, Q[:, 1])); R.draw(W.m_punkt, I.place(x, y, float(W.H(x, y)) + 3.0, 0.0, cam.dist * 0.0085), alpha=al, lit=0.0, depth_write=False)
        o = Overlay(cam); self.regnen(o, ta, 0.4 * self.regen_a(cam)); t2 = ramp(ta, 699.0, 699.5)
        schild(o, cam, (fx, fy, zh + 9.0), "REGIMENTAL STAFF", auf(ta, 695.0, 704.3), -150, -110, 28, TEXT, sub="A FARMHOUSE · DRY, UNDER A ROOF" if ta > 702.0 else "A FARMHOUSE")
        schild(o, cam, (MS.MX, MS.MY, float(W.H(MS.MX, MS.MY)) + 12.0), "MESSINES", auf(ta, 695.6, 704.3), 110, -120, 28, HELL)
        pa, pb = px2(cam, (fx - 20.0, fy + 6.0, zh + 1.0)), px2(cam, (MS.MX + 130.0, MS.MY - 60.0, zh + 1.0)); am = auf(ta, 696.3, 699.0, 0.4)
        if am > 0 and pa and pb: gestrichelt(o, pa, pb, AMBER, 3.0, am, 11); m = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2); o.plate((m[0] + 14, m[1] - 20, m[0] + 276, m[1] + 22), am); o.text((m[0] + 145, m[1] - 12), "A FEW HUNDRED M", "Inter-Bold.otf", 22, AMBER, am, "m", 1.5, shadow=False)
        schild(o, cam, (self.gx, MS.YW, self.zb + 4.0), "FRONT TRENCH", auf(ta, 700.2, 704.3), 110, -70, 26, ROT)
        KG.tafel(o, "ORDERS FORWARD · REPORTS BACK", None, auf(ta, 699.1, 702.0))
        if lb is not None: KG.lupe(o, lb, (400, 560), 200, anker=px2(cam, (self.gx, MS.YW, self.zb)), titel="WENZL", unter="KNEE-DEEP IN WATER", seite="u", ein=le_)
        return self.ende(o)
    def ek(self, o, c, r, a):
        """Eisernes Kreuz II. Klasse als Zeichen: schwarzes Tatzenkreuz mit silbernem Rand am schwarz-weissen Band."""
        if a <= 0.004: return
        cx, cy = c; o.dot(c, r, (10, 15, 25), 0.9 * a); o.line(kreis(c, r, 64), AMBER, 4.0, a); s = r * 0.40; y0 = cy + r * 0.16
        for (x0, x1, col) in ((-0.34, -0.20, (24, 24, 28)), (-0.20, -0.07, (226, 226, 222)), (-0.07, 0.07, (24, 24, 28)), (0.07, 0.20, (226, 226, 222)), (0.20, 0.34, (24, 24, 28))): flaeche(o, [(cx + x0 * r, cy - r * 0.86), (cx + x1 * r, cy - r * 0.86), (cx + x1 * r, y0 - s * 0.8), (cx + x0 * r, y0 - s * 0.8)], col, a)
        def arm(w):
            P = []; c_, s_ = math.cos(w), math.sin(w)
            for (u, v) in ((0.10, -0.12), (1.0, -0.62), (1.0, 0.62), (0.10, 0.12)): P.append((cx + (u * c_ - v * s_) * s, y0 + (u * s_ + v * c_) * s))
            return P
        for k in range(4): flaeche(o, arm(k * math.pi / 2), (200, 204, 210), a)
        for k in range(4):
            P = []; w = k * math.pi / 2; c_, s_ = math.cos(w), math.sin(w)
            for (u, v) in ((0.0, -0.05), (0.92, -0.52), (0.92, 0.52), (0.0, 0.05)): P.append((cx + (u * c_ - v * s_) * s, y0 + (u * s_ + v * c_) * s))
            flaeche(o, P, (22, 22, 26), a)
    def k_brief(self, o, ta, a):
        """Karte: der Brief geht von Messines nach Muenchen."""
        if a <= 0.004: return
        im, px = self.flugkarte("mu", ta); self.lege(o, im, a); o.text(px(9.6, 50.9), "GERMANY", "Inter-Bold.otf", 28, GRAU, a, "m", 2.5); o.text(px(4.3, 48.4), "FRANCE", "Inter-Bold.otf", 28, HELL, a * 0.8, "m", 2.5); o.text(px(4.75, 50.62), "BELGIUM", "Inter-Bold.otf", 19, HELL, a * 0.8, "m", 2.5)
        KG.strich(o, KG.glatt([px(*p) for p in WESTFRONT if p[1] > 47.6], 2), 1.0, ROT, 3.5, a * 0.9); m, q = px(*MESS), px(*MUENCHEN); P = bez(m, q, -0.12)
        u = sm(ta, 708.3, 710.9); KG.weg(o, P, u, AMBER, a, 4.0); o.dot(m, 7, AMBER, a, outline=(255, 255, 255)); o.text((m[0] + 14, m[1] - 34), "MESSINES", "Inter-Bold.otf", 24, AMBER, a, "l", 2.5)
        o.dot(q, 7, TEXT, a, outline=(255, 255, 255)); o.text((q[0] + 16, q[1] - 12), "MUNICH", "Inter-Bold.otf", 28, TEXT, a, "l", 2.5); KG.ankunft(o, q, ta, 710.9, AMBER, a)
        KG.tafel(o, "“THE HAPPIEST DAY OF MY LIFE”", "HIS LETTER TO MUNICH · DECEMBER 1914", a * auf(ta, 708.2, 711.7))
    def s_kreuz(self, ta):
        R, W = self.R, self.W; ka = ramp(ta, 707.6, 708.3)
        if ka > 0.999: o = self.leer(); self.k_brief(o, ta, 1.0); return self.ende(o)
        tx, ty, tz = self.tuer; x, y, z, w = self.auf_pfad(1e9); w = math.atan2(ty - y, tx - 0.9 - x) if False else 0.0; mx_, my_ = tx - 2.3, ty
        cam = Cam((tx - 1.7, ty + 0.1, tz + 1.25), 6.2 - 0.4 * sm(ta, 704.0, 708.5), 62.0, 8.0, 36.0); self.hofbild(cam, ta)
        # Pruefrunde (beide Figuren standen starr, keine Uebergabe): je Bild gebaut – der Offizier hebt die rechte Hand mit dem Kreuz an die linke Brust des Melders (Hand aus den
        # tatsaechlichen Haenden, Kugel 6,5 cm vor der Brust: keine Durchdringung), heftet es an (kleine Bewegung), zieht die Hand zurueck und nickt; der Melder schaut hinab und nickt.
        # Beide atmen leicht. Melder 0,75 m vor dem Offizier (vorher 1,15 m – der Arm reichte nicht). ANNAHME Ablauf (wie im Dateikopf: Sinnbild).
        # Zweite Pruefrunde: beide standen hintereinander in Blickrichtung (der Melder verdeckte die Uebergabe) -> quer zur Kamera (Azimut 62°) gestellt, Abstand 0,75 m,
        # Melder links (Blick zum Offizier), seine linke Brust und der rechte Arm des Offiziers zeigen zur Kamera. Beide auf dem Hofboden (nicht auf der Stufe).
        pq = np.array((-math.cos(math.radians(62.0)), math.sin(math.radians(62.0)))); m_ = np.array((tx - 1.70, ty + 0.05)); mxy = m_ - 0.375 * pq; oxy = m_ + 0.375 * pq
        wm = math.atan2(pq[1], pq[0]); wo = wm + math.pi; mx_, my_ = float(mxy[0]), float(mxy[1]); ox, oy = float(oxy[0]), float(oxy[1])
        mz = float(W.H(mx_, my_)) + 0.03; oz = float(W.H(ox, oy)) + 0.03; Mm = I.place(mx_, my_, mz, wm); fw = np.array((pq[0], pq[1], 0.0)); bump = lambda a_, b_: math.sin(math.pi * min(1.0, max(0.0, (ta - a_) / (b_ - a_)))) ** 2
        g1 = sm(ta, 704.9, 705.7); g2 = sm(ta, 706.3, 706.9); hin = g1 * (1 - g2); hf = sm(ta, 705.75, 706.05); at = 0.012 * math.sin(2 * math.pi * ta / 3.7); at2 = 0.010 * math.sin(2 * math.pi * ta / 4.1 + 1.3)
        Cw = (Mm @ np.array((0.168, 0.08, 1.30, 1.0)))[:3]; co_, so_ = math.cos(wo), math.sin(wo); lok = lambda q: np.array((co_ * (q[0] - ox) + so_ * (q[1] - oy), -so_ * (q[0] - ox) + co_ * (q[1] - oy), q[2] - oz))
        wa = sm(ta, 705.75, 705.85) * (1 - sm(ta, 706.05, 706.2)); pin = lok(Cw + 0.068 * fw) + (0.0, 0.007 * math.sin(ta * 13.0) * wa, 0.006 * math.sin(ta * 10.0) * wa); ruh = np.array((0.10, -0.24, 0.86))
        hr = ruh + (pin - ruh) * hin + np.array((0.10, 0.0, 0.0)) * math.sin(math.pi * hin) * (1 - g2)
        f = MS.landser(None, rucksack=False, nah=True, art=3, h=1.78, reach=((0.08, 0.24, 0.86), tuple(hr)), lean=0.04 + 0.13 * hin + at, nod=0.06 + 0.16 * hin + 0.16 * bump(706.8, 707.5)); Mo = I.place(ox, oy, oz, wo); W._mesh("kr_offz", f, Mo)
        kreuz_h = (Mo @ np.append(hr, 1.0))[:3] - 0.068 * fw
        kp = kreuz_h * (1 - hf) + Cw * hf if hf < 1.0 else Cw
        W._mesh("kr_melder", self.melder(nod=0.05 + 0.14 * hin + 0.18 * bump(706.95, 707.55), lean=0.01 + at2), Mm)
        if True:
            if not hasattr(self, "m_ek3"):
                k_ = Geo(); sil, schw = (0.70, 0.71, 0.72), (0.05, 0.05, 0.06)
                for (a_, b_) in (((-0.003, -0.023, -0.007), (0.003, 0.023, 0.007)), ((-0.003, -0.007, -0.023), (0.003, 0.007, 0.023))): k_.box(a_, b_, sil)
                for (a_, b_) in (((0.003, -0.018, -0.005), (0.007, 0.018, 0.005)), ((0.003, -0.005, -0.018), (0.007, 0.005, 0.018))): k_.box(a_, b_, schw)
                for j, col in enumerate((schw, (0.85, 0.85, 0.84), schw)): k_.box((-0.002, -0.006 + 0.004 * j, 0.023), (0.002, -0.002 + 0.004 * j, 0.052), col)   # Band schwarz-weiss-schwarz
                self.m_ek3 = R.mesh(k_)
            R.draw(self.m_ek3, I.tr(*kp) @ I.rz(wm))
        o = Overlay(cam); self.regnen(o, ta, 0.3 * self.regen_a(cam)); e = sm(ta, 704.7, 705.6) * (1 - ka); c = (1480.0, 400.0); an = px2(cam, tuple(kp))
        if e > 0.004 and an: o.line([an, (c[0] - 190 * e, c[1] + 40)], AMBER, 2.0, e * 0.9); o.dot(an, 6, AMBER, e)
        self.ek(o, c, 60 + 130 * e, min(1.0, e * 1.5)); o.text((c[0], c[1] + 214), "IRON CROSS · 2ND CLASS", "Inter-Bold.otf", 26, AMBER, e, "m", 2.0); o.text((c[0], c[1] + 252), "2 DECEMBER 1914", "Inter-Medium.otf", 20, TEXT, e, "m", 2.0)
        self.k_brief(o, ta, ka); return self.ende(o)

    # ------------------------------------------------------------------------------------------------ G · Smith-Dorrien; H · der Papst
    def k_bailleul(self, o, ta, a):
        if a <= 0.004: return
        im, px = self.flugkarte("ba", ta); self.lege(o, im, a); grund(o, px, a, haeuser=False); KG.strich(o, KG.glatt([px(*p) for p in self.linie_b], 2), 1.0, KHAKI, 2.5, a * 0.8); KG.strich(o, KG.glatt([px(*p) for p in self.linie_d], 2), 1.0, ROT, 4.0, a)
        for (lo, la, s_) in ((2.882, 50.786, "WYTSCHAETE"), (2.953, 50.745, "WARNETON"), (2.880, 50.727, "PLOEGSTEERT"), (2.822, 50.770, "KEMMEL"), (2.883, 50.687, "ARMENTIÈRES"), (3.008, 50.763, "COMINES"), (2.772, 50.782, "LOCRE"), (2.826, 50.745, "NEUVE ÉGLISE")):
            q = px(lo, la); o.dot(q, 4, DIM, a * 0.8); o.text((q[0] + 10, q[1] - 9), s_, "Inter-Medium.otf", 15, DIM, a * 0.8, "l", 1.5)
        o.text(px(2.80, 50.815), "BRITISH", "Inter-Bold.otf", 24, KHAKI, a * 0.9, "m", 2.5); o.text(px(3.0, 50.72), "GERMAN", "Inter-Bold.otf", 24, GRAU, a * 0.9, "m", 2.5); o.text(px(2.99, 50.825), "FRONT LINE", "Inter-Bold.otf", 18, ROT, a * 0.9, "m", 2.5)
        o.text(px(2.70, 50.80), "BELGIUM", "Inter-Medium.otf", 17, DIM, a * 0.6, "m", 4.0); o.text(px(2.70, 50.70), "FRANCE", "Inter-Medium.otf", 17, DIM, a * 0.6, "m", 4.0)
        mp = px(*MESS); bp = px(*BAILLEUL); o.dot(mp, 7, AMBER, a, outline=(255, 255, 255)); o.text((mp[0] + 16, mp[1] - 30), "MESSINES", "Inter-Bold.otf", 24, AMBER, a, "l", 2.5)
        t1 = a * ramp(ta, 712.6, 713.1) * (1 - 0.9 * sm(ta, 733.0, 733.8)); o.dot(bp, 9 + 18 * (1 - ramp(ta, 712.6, 713.8)), KHAKI, t1 * 0.3); o.dot(bp, 8, KHAKI, t1, outline=(255, 255, 255)); o.text((bp[0], bp[1] + 16), "BAILLEUL", "Inter-Bold.otf", 26, TEXT, t1, "m", 2.5)
        o.text((bp[0], bp[1] + 50), "HEADQUARTERS · BRITISH II CORPS", "Inter-Medium.otf", 16, KHAKI, t1, "m", 1.5)
        t2 = a * ramp(ta, 713.6, 714.1) * (1 - ramp(ta, 725.0, 725.6)); fp = px(2.889, BAILLEUL[1] + 0.012); P = [(bp[0] + 20, bp[1] - 8), (fp[0] - 12, fp[1])]; gestrichelt(o, P[0], P[1], HELL, 2.5, t2, 13); m = ((P[0][0] + P[1][0]) / 2, (P[0][1] + P[1][1]) / 2 - 44); o.plate((m[0] - 70, m[1] - 22, m[0] + 70, m[1] + 22), t2); o.text((m[0], m[1] - 14), "11 KM", "Inter-Bold.otf", 26, TEXT, t2, "m", 1.5, shadow=False)
        t3 = a * auf(ta, 716.4, 725.4, 0.4); q = (mp[0] - 62, mp[1] + 6); o.line(kreis(q, 26 + 4 * math.sin(3 * ta), 40), AMBER, 3.0, t3); o.line([(q[0] + 20, q[1] + 18), (q[0] + 70, q[1] + 78)], AMBER, 2.0, t3); o.plate((q[0] + 60, q[1] + 78, q[0] + 290, q[1] + 150), t3, border=AMBER); o.text((q[0] + 175, q[1] + 88), "< 100 M", "Inter-Bold.otf", 36, AMBER, t3, "m", 2.0, shadow=False); o.text((q[0] + 175, q[1] + 128), "TRENCH TO TRENCH", "Inter-Medium.otf", 14, HELL, t3, "m", 1.5, shadow=False)
        t4 = a * auf(ta, 720.4, 733.5, 0.4); x0, y0 = bp[0] - 190, bp[1] - 190
        if t4 > 0:                                                                                                   # Runde 17 (Nutzer 5:53: Text lief aus der Box): drei Zeilen, Breite aus der gemessenen Schrift
            Z = (("GENERAL SIR", "Inter-Medium.otf", 17, HELL, 1.5, -48), ("HORACE SMITH-DORRIEN", "Inter-Bold.otf", 26, TEXT, 1.0, -24), ("COMMANDER · BRITISH II CORPS", "Inter-Medium.otf", 17, KHAKI, 1.5, 18))
            bw = max((sum(drei.font(f_, g_).getlength(c) for c in s_) + sp * drei.QS * (len(s_) - 1)) / drei.QS for (s_, f_, g_, _, sp, _) in Z)
            o.plate((x0 - 110, y0 - 66, x0 + 16 + bw + 34, y0 + 66), t4, border=KHAKI); self.bueste(o, (x0 - 48, y0), 44, KHAKI, t4, 0.6, 3.0); o.line([(x0 - 72, y0 - 26), (x0 - 24, y0 - 26)], KHAKI, 6.0, t4)
            for (s_, f_, g_, c_, sp, dy) in Z: o.text((x0 + 16, y0 + dy), s_, f_, g_, c_, t4, "l", sp, shadow=False)
        return bp
    def stube(self, ta):
        """Runde 12 (Nutzer 5:56: „eine Szene, in der er schreibt“): Lupenbild – der General am Schreibtisch im Hauptquartier, Lampe, Karte an der Wand; er schreibt
        (Feder in der rechten Hand, die Hand gleitet ueber das Blatt). ANNAHME: Raum, Moebel, Lampe sind Sinnbild; belegt ist nur das Schreiben vom 5.12.1914 (II. Korps, Bailleul).
        Kopf ohne Gesicht, Schnurrbart nur als Andeutung ueber volk/kopf (wie alle Einzelfiguren)."""
        import gheluvelt as GH; R, W = self.R, self.W; O = (4000.0, 4000.0, 0.0)
        if not hasattr(self, "_stube"):
            g = Geo(); I.add(g, I.room(4.0, 3.4, 2.7, wall=(0.58, 0.54, 0.46), floor=(0.34, 0.24, 0.16), open_=("s", "e"), pattern=None, window=("n", 2.9, 1.0)), I.tr(0, 0, 0))
            I.add(g, I.table(1.3, 0.75, 0.76, (0.30, 0.20, 0.12)), I.tr(1.6, 2.2, 0)); I.add(g, I.chair(seat=0.47), I.tr(1.6, 2.95, 0) @ I.rz(-math.pi / 2))
            for (x, y, w_, d_) in ((1.62, 2.40, 0.30, 0.22), (1.25, 2.15, 0.26, 0.36)): g.box((x - w_ / 2, y - d_ / 2, 0.762), (x + w_ / 2, y + d_ / 2, 0.768), (0.90, 0.88, 0.80))     # Blaetter
            g.box((0.9, 3.36, 1.10), (2.3, 3.39, 2.0), (0.74, 0.72, 0.62)); I.limb(g, (1.1, 3.35, 1.4), (2.1, 3.35, 1.7), 0.012, 0.012, (0.70, 0.20, 0.16), 4); I.limb(g, (1.0, 3.35, 1.25), (2.2, 3.35, 1.85), 0.008, 0.008, (0.55, 0.50, 0.36), 4)   # Lagekarte an der Wand
            I.limb(g, (1.05, 1.95, 0.765), (1.05, 1.95, 1.05), 0.012, 0.012, (0.42, 0.34, 0.16), 6); g.revolve([(0.0, 1.08), (0.12, 1.02), (0.10, 1.10), (0.0, 1.13)], 12, (0.22, 0.40, 0.28), 0.0, center=(1.05, 1.95, 0.0))   # Lampe (gruener Schirm); Pruefrunde: an die linke Tischecke – vorher verdeckte der Schirm die schreibende Hand
            self._stube = (R.mesh(g), [], ); sp = Geo(); sp.sphere((1.05, 1.95, 1.04), 0.05, (1.0, 0.85, 0.55), 6.0, 8, 6); self._stube_l = R.mesh(sp)
        m, fig = self._stube; M0 = I.tr(*O); cam = Cam((O[0] + 1.6, O[1] + 2.45, 1.0), 2.9, 318.0 + 6.0 * sm(ta, 726.0, 731.0), 14.0, 40.0)
        W.licht(0.85); R.lights = [((O[0] + 1.05, O[1] + 1.95, 1.0), 4.5, (1.15, 0.92, 0.62)), ((O[0] + 2.9, O[1] + 3.2, 2.0), 6.0, (0.30, 0.34, 0.45))]; W._schatten = None
        R.begin(cam); R.draw(m, M0); R.draw(self._stube_l, M0, lit=0.0)
        # Pruefrunde (Hand stand neben dem Papier, 6 Bilder im 3-Hz-Takt): je Bild gebaut – die Federspitze liegt auf dem Blatt (Figurkoordinaten: Blatt x 0,41–0,63, y -0,13..0,17,
        # Oberseite z 0,768) und schreibt Zeile um Zeile nach rechts (kleine Buchstabenschleifen), am Zeilenende kurz abheben und zurueck; die Linke haelt das Blatt; leichtes Nicken.
        ph = (ta - 726.0) / 1.65; n = int(math.floor(ph)) % 6; u = ph - math.floor(ph); xl = lambda k: 0.585 - 0.024 * k
        if u < 0.85: w = u / 0.85; tip = np.array((xl(n) + 0.004 * math.sin(2 * math.pi * 9.0 * w), 0.10 - 0.18 * w + 0.004 * math.cos(2 * math.pi * 9.0 * w), 0.772 + 0.003 * max(0.0, math.sin(2 * math.pi * 4.5 * w))))
        else: v = ease((u - 0.85) / 0.15); tip = np.array((xl(n) + (xl((n + 1) % 6) - xl(n)) * v, -0.08 + 0.18 * v, 0.772 + 0.025 * math.sin(math.pi * v)))
        f = GH.nah("brit", 61, bart="schnauz", rucksack=False, sit=True, seat=0.47, lean=0.32 + 0.01 * math.sin(2 * math.pi * ta / 3.9), nod=0.42 + 0.05 * math.sin(2 * math.pi * ta / 2.6) + 0.04 * (u > 0.85) * math.sin(math.pi * (u - 0.85) / 0.15), h=1.78,
                   reach=((0.47, 0.17, 0.822), tuple(tip + (-0.03, 0.02, 0.058))))
        I.limb(f, tuple(tip), tuple(tip + (-0.06, 0.05, 0.13)), 0.004, 0.007, (0.10, 0.10, 0.12), 5); W._mesh("sd_fig", f, M0 @ I.tr(1.6, 2.92, 0.0) @ I.rz(-math.pi / 2)); return self.lbild()
    def blatt(self, o, ta, a):
        """Befehlsblatt (Zeichnung, keine erfundenen Zeilen): Kopf, Datum, graue Zeilen, hervorgehoben das belegte Wort."""
        if a <= 0.004: return
        x0, y0, w, h = 1190.0 + 40 * (1 - a), 170.0, 560.0, 640.0; flaeche(o, [(x0 + 8, y0 + 10), (x0 + w + 8, y0 + 10), (x0 + w + 8, y0 + h + 10), (x0 + 8, y0 + h + 10)], (4, 6, 12), 0.5 * a); flaeche(o, [(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], PAPIER, a)
        o.text((x0 + 40, y0 + 34), "II CORPS", "Inter-Bold.otf", 26, TINTE, a, "l", 3.0, shadow=False); o.text((x0 + w - 40, y0 + 40), "5 DECEMBER 1914", "Inter-Medium.otf", 19, TINTE, a, "r", 1.5, shadow=False); o.line([(x0 + 40, y0 + 86), (x0 + w - 40, y0 + 86)], TINTE, 2.0, a * 0.8)
        rr = np.random.default_rng(5); hv = sm(ta, 730.0, 730.8)
        for k in range(13):
            yy = y0 + 122 + 38 * k
            if k in (5, 6): continue
            o.line([(x0 + 40, yy), (x0 + w - 40 - (rr.uniform(0, 180) if k in (3, 9, 12) else rr.uniform(0, 30)), yy)], (150, 146, 136), 7.0, a * 0.75)
        yy = y0 + 122 + 38 * 5 - 12; flaeche(o, [(x0 + 30, yy - 8), (x0 + w - 30, yy - 8), (x0 + w - 30, yy + 62), (x0 + 30, yy + 62)], AMBER, a * 0.30 * hv); o.text((x0 + w / 2, yy + 4), "“LIVE AND LET LIVE”", "Inter-Bold.otf", 34, TINTE, a * (0.35 + 0.65 * hv), "m", 1.5, shadow=False)
        v = sm(ta, 738.3, 739.0)                                                                                      # das Verbot: zwei rot unterstrichene Zeilen
        for k in (9, 10): yy = y0 + 122 + 38 * k; o.line([(x0 + 40, yy + 9), (x0 + 40 + (w - 110) * v, yy + 9)], ROT, 3.5, a * v)
    def lupenwelt(self, ta, nacht):
        """Lupenbild aus dem Niemandsland (Blick die Linien entlang)."""
        R, W = self.R, self.W; cam = Cam((self.mi + 10.0, MS.YW + 20.0, self.zb + 1.0), 46.0, 270.0, 10.0, 30.0); W.licht(nacht); W.schatten((self.mi, MS.YW + 20.0, self.zb), 170.0); W.welt(cam, ta, nacht); self.leben(cam, ta, nacht)
        if nacht < 0.3:                                                                                             # Fruehstueck: Rauch von den Kochstellen beider Graeben
            for i, (x, y) in enumerate(((self.gx + 0.6, MS.YW + 14.0), (self.gx + 0.6, MS.YW + 27.0), (self.bx - 0.6, MS.YW + 8.0), (self.bx - 0.6, MS.YW + 20.0), (self.bx - 0.6, MS.YW + 33.0))):
                self.fahne((x, y, self.zb + 0.2), ta, 2.0, i * 0.21)
        return self.lbild(ta)
    def k_besetzt(self, o, ta, a):
        if a <= 0.004: return
        im, px = self.karte("be0"); self.lege(o, im, a); u = sm(ta, 746.1, 748.6); fest = sm(ta, 750.5, 751.6)
        if u > 0: self.lege(o, self.karte("be1")[0], a * u); flaeche(o, [px(*p) for p in BESETZT_F], (118, 42, 44), a * (0.55 + 0.08 * fest) * sm(ta, 747.9, 749.8))
        KG.strich(o, KG.glatt([px(*p) for p in WESTFRONT if p[1] > 48.5], 2), 1.0, ROT, 4.5 + 3.0 * fest, a)
        o.text(px(7.3, 50.75), "GERMANY", "Inter-Bold.otf", 30, GRAU, a, "m", 2.5); o.text(px(3.3, 49.05), "FRANCE", "Inter-Bold.otf", 30, HELL, a * 0.85, "m", 2.5); o.text(px(4.75, 50.72), "BELGIUM", "Inter-Bold.otf", 26, TEXT, a * (0.6 + 0.4 * u), "m", 2.5)
        o.text(px(1.9, 51.05), "NORTH SEA", "Inter-Medium.otf", 18, DIM, a * 0.8, "m", 2.0); q = px(2.35, 48.86); o.dot(q, 6, TEXT, a, outline=(255, 255, 255)); o.text((q[0] + 14, q[1] - 26), "PARIS", "Inter-Bold.otf", 24, TEXT, a, "l", 2.5)
        q = px(4.35, 50.85); o.dot(q, 5, TEXT, a * u); o.text((q[0] + 12, q[1] - 22), "BRUSSELS", "Inter-Medium.otf", 17, TEXT, a * u, "l", 1.5); q = px(3.06, 50.63); o.dot(q, 5, TEXT, a * sm(ta, 748.2, 749.0)); o.text((q[0] + 12, q[1] + 4), "LILLE", "Inter-Medium.otf", 17, TEXT, a * sm(ta, 748.2, 749.0), "l", 1.5)
        q = px(*MESS); o.dot(q, 6, AMBER, a, outline=(255, 255, 255)); t1 = a * sm(ta, 748.4, 749.2); q = px(3.9, 49.72); o.text(q, "OCCUPIED", "Inter-Bold.otf", 24, ROT, t1, "m", 4.0)
        q = px(2.15, 50.05); o.text(q, "THE FRONT", "Inter-Bold.otf", 22, ROT, a * fest, "r", 3.0); o.text((q[0], q[1] + 32), "DECEMBER 1914", "Inter-Medium.otf", 16, HELL, a * fest, "r", 2.0)
    def s_general(self, ta):
        R, W = self.R, self.W; lb1 = lb2 = None; e1 = sm(ta, 733.4, 734.3) * (1 - sm(ta, 735.25, 735.8)); e2 = sm(ta, 735.5, 736.2); kb = ramp(ta, 743.8, 744.6); raus = 1 - kb
        if e1 > 0 and kb < 1: lb1 = self.lupenwelt(ta, 0.0)
        if e2 > 0 and kb < 1: lb2 = self.lupenwelt(ta, 0.82)
        es = auf(ta, 726.0, 733.2, 0.6) if drei.LOOK else 0.0; ls_ = self.stube(ta) if es > 0.004 else None                # Runde 12: der General schreibt
        o = self.leer(); km = sm(ta, 711.95, 712.95) if drei.LOOK else ramp(ta, 711.6, 712.4)
        if km < 1: self.k_brief(o, ta, 1.0)
        if kb < 1:
            bp = self.k_bailleul(o, ta, km); d = sm(ta, 725.2, 726.2) * raus; o.plate((-10, -10, 1930, 1090), 0.45 * d * km, fill=(6, 9, 16), border=(6, 9, 16), radius=0); self.blatt(o, ta, d)
            # Runde 17 (Nutzer 5:56): die Schreibstube ist eine LUPE auf sein Hauptquartier – der gelbe Strich endet am Punkt Bailleul (II. Korps; Long Long Trail: II Corps
            # HQ Bailleul ab 19.11.1914; das Haus selbst ist nicht bestimmt, der Strich zeigt auf den Ort, nicht auf ein Gebaeude).
            if ls_ is not None: KG.lupe(o, ls_, (290.0, 745.0), 195, anker=bp, titel="SMITH-DORRIEN WRITES", unter="HEADQUARTERS · BAILLEUL · 5 DECEMBER 1914", seite="u", ein=es)
            v = sm(ta, 738.3, 739.0)
            # Runde 17 (Gemini/Nutzer 6:00: zwei grosse Verbotsschilder + Blatt zugleich zu dominant; Vorbild das ruhige Vier-Stufen-Overlay bei 4:20): die Lupen kleiner
            # (255 -> 200) und NACHEINANDER an derselben Stelle – Fruehstueck 733,4–735,9, dann die Nacht; neben dem Blatt steht immer nur EINE Lupe.
            for (lb, e, c, tt, un, sym) in ((lb1, e1, (560.0, 450.0), "BREAKFAST", "NO SHOOTING", None), (lb2, e2, (560.0, 450.0), "AT NIGHT", "CALLS ACROSS", "ruf")):
                if lb is None or e <= 0.004: continue
                RL = 200.0; KG.lupe(o, lb, c, RL, titel=tt, unter=un, seite="u", ein=e * raus)
                if sym: blase.zeichne_px(o, (c[0] - 55, c[1] + 8), sym, e * raus, "l", 1.1); blase.zeichne_px(o, (c[0] + 60, c[1] - 36), sym, e * raus * ramp(ta, 736.9, 737.3), "r", 1.1)
                if v > 0: o.line(kreis(c, RL, 90), ROT, 10.0, v * raus); w = math.pi * 0.25; o.line([(c[0] - RL * math.cos(w), c[1] - RL * math.sin(w)), (c[0] - RL * math.cos(w) + 2 * RL * math.cos(w) * v, c[1] - RL * math.sin(w) + 2 * RL * math.sin(w) * v)], ROT, 10.0, v * raus)
            KG.tafel(o, "FORBIDDEN", "FRIENDLY CONTACT · UNOFFICIAL TRUCES", auf(ta, 738.4, 743.9), farbe=ROT); KG.tafel(o, "SEEN FROM ABOVE", "DECEMBER 1914", auf(ta, 712.6, 716.2) * km)
        self.k_besetzt(o, ta, kb); return self.ende(o)
    def s_reden(self, ta):
        R, W = self.R, self.W; ka = 1 - ramp(ta, 754.4, 755.2); kp = ramp(ta, 760.2, 760.9)
        if ka > 0.999: o = self.leer(); self.k_besetzt(o, ta, 1.0); return self.ende(o)
        if kp > 0.999: o = self.leer(); self.k_papst(o, ta, 1.0); return self.ende(o)
        cam = MS.fahrt(self.k_reden, ta); nacht = 0.80; W.licht(nacht); W.schatten((self.mi, MS.YW + 20.0, self.zb), 170.0); W.welt(cam, ta, nacht); self.leben(cam, ta, nacht)
        al = 1 - sm(ta, 756.0, 758.6)
        R.line(self.l_sC, ROT3, 8.0, 0.2 * al, emis=1.4, depth=False); R.line(self.l_sC, ROT3, 2.8, 0.9 * al, emis=1.6, depth=False)
        o = Overlay(cam); self.regnen(o, ta, self.regen_a(cam, nacht)); pb, pd = self.q_b[0], self.q_d[0]; F = []
        for k in range(4): t0 = 755.0 + 1.25 * k; p = pb if k % 2 == 0 else pd; F.append((t0, t0 + 1.9, (p[0], p[1], p[2] + 0.9), "ruf", "r" if k % 2 == 0 else "l"))
        blase.wechsel(o, cam, ta, F, gross=1.2)
        for k in range(4): a = auf(ta, 755.0 + 1.25 * k, 756.9 + 1.25 * k, 0.4); self.schall(o, cam, pb if k % 2 == 0 else pd, 1 if k % 2 == 0 else -1, ta, a)
        KG.tafel(o, "HARDER TO SHOOT", "AT A MAN YOU HAVE TALKED TO", auf(ta, 755.2, 760.0))
        self.k_besetzt(o, ta, ka); self.k_papst(o, ta, kp); return self.ende(o, nacht)
    def k_papst(self, o, ta, a):
        if a <= 0.004: return
        im, px = self.karte("eu"); self.lege(o, im, a); rp = px(*ROM); nein = sm(ta, 765.3, 766.1); u = sm(ta, 761.6, 763.9); col = tuple(int(AMBER[i] + (DIM[i] - AMBER[i]) * nein) for i in range(3))
        KG.strich(o, KG.glatt([px(*p) for p in WESTFRONT], 2), 1.0, ROT, 3.0, a * 0.9)
        for (nm, lo, la) in HAUPT:
            q = px(lo, la); P = bez(rp, q, 0.10 if lo < ROM[0] else -0.10); KG.weg(o, P, u, col, a * (1 - 0.55 * nein), 3.5); o.dot(q, 6, TEXT, a, outline=(255, 255, 255)); o.text((q[0] + 14, q[1] - 28), nm, "Inter-Bold.otf", 22, TEXT, a, "l", 2.5)
            if nein > 0: k = a * nein; o.line([(q[0] - 11, q[1] - 11), (q[0] + 11, q[1] + 11)], ROT, 4.0, k); o.line([(q[0] - 11, q[1] + 11), (q[0] + 11, q[1] - 11)], ROT, 4.0, k)
        o.dot(rp, 10 + 20 * (1 - ramp(ta, 760.6, 761.8)), AMBER, a * 0.3); o.dot(rp, 9, AMBER, a, outline=(255, 255, 255)); o.plate((rp[0] + 26, rp[1] - 78, rp[0] + 356, rp[1] - 6), a, border=AMBER); o.text((rp[0] + 42, rp[1] - 68), "POPE BENEDICT XV", "Inter-Bold.otf", 28, AMBER, a, "l", 1.5, shadow=False); o.text((rp[0] + 43, rp[1] - 32), "ROME · 7 DECEMBER 1914", "Inter-Medium.otf", 17, TEXT, a, "l", 1.5, shadow=False)
        KG.tafel(o, "A TRUCE FOR CHRISTMAS?", "APPEAL TO THE GOVERNMENTS AT WAR", a * auf(ta, 760.8, 765.3)); KG.tafel(o, "NO TRUCE", "THE GOVERNMENTS DO NOT AGREE", a * auf(ta, 765.4, 767.2), farbe=ROT)

    # ------------------------------------------------------------------------------------------------ I · 19. Dezember
    def _angriff_netze(self):
        """Runde 12: Netze fuer den Angriff (einmal gebaut): Sturz/Gefallene in Khaki (tote.py), die deutsche Besatzung im Anschlag ueber der Brustwehr."""
        if hasattr(self, "_an_n"): return self._an_n
        import tote, gheluvelt as GH; R, W = self.R, self.W; KHc = MS.KH
        fall = [[R.mesh(tote.fall(j / (tote.NF - 1.0), v, "brit", KHc)) for j in range(tote.NF)] for v in range(tote.VAR)]; tot = [R.mesh(tote.tot(v, "brit", KHc, seed=v + 11)) for v in range(tote.VAR)]
        g = Geo(); self.verteidiger = []                                                                               # ANNAHME: Besatzung dicht auf dem Auftritt, Kopf und Schultern ueber der Brustwehr
        for k, dy in enumerate(np.arange(-19.0, 22.0, 2.6)):
            y = self.YI + dy + 0.4 * math.sin(k * 2.3); x = float(W.gx(y)) - 0.62; z = float(W.H(x + 0.62, y)) + 0.04 - MS.STUFE
            I.put(g, GH.kerl("ziel", 0.0, "muetze"), x, y, z, math.pi + 0.12 * math.sin(k * 1.9), 1.0); self.verteidiger.append((x, y, z))
        self._an_n = (fall, tot, R.mesh(g)); return self._an_n
    def s_angriff(self, ta):
        # Runde 12 (Nutzer 6:40–6:43: „richtige stilisierte Kampfszene mit Briten UND Deutschen; mit dem Sprecher abgleichen“): Kamera seitlich ueber der deutschen
        # Linie nach NNW – rechts die Brustwehr mit der feuernden Besatzung (Muendungsfeuer), von links laufen die Briten an, werden getroffen (tote.fall:
        # Ruck, Knie knicken, sacken zusammen; schlaff liegen), nur wenige kommen „bis an den deutschen Draht“ (774,8 s) und fallen dort. Kein Blut.
        R, W = self.R, self.W; kk = ramp(ta, 766.6, 767.3); ka = 1 - ramp(ta, 773.2, 774.0)
        if ka > 0.999: o = self.leer(); (self.k_papst(o, ta, 1.0) if kk < 1 else None); self.k_plug(o, ta, kk, True); return self.ende(o)
        FN, TN, m_vert = self._angriff_netze(); gi, YI = self.gi, self.YI
        cam = MS.fahrt([(772.5, (gi - 13.0, YI + 2.0, self.zi + 0.4, 26.0, -44.0, 12.0, 50.0)), (777.4, (gi - 13.5, YI + 2.5, self.zi + 0.4, 24.0, -40.0, 11.0, 50.0))], ta)   # hinter der deutschen Besatzung, Blick nach NW ueber sie hinweg
        W.licht(0.12); W.schatten((gi - 20.0, YI, self.zi), 150.0); W.welt(cam, ta, 0.12, fog=0.010); self.fahnen(ta, dorf=False); NP = 16; R.draw(m_vert)
        staub = []
        for i, (xe, y, te, v, dy, reicht) in enumerate(self.angriff):
            x = xe - v * max(0.0, te - ta); yy = y + dy * (x - xe) * 0.15; z = float(W.H(x, yy)); var = (i * 7 + 3) % 4; an = 0.25 * dy
            if ta < te: R.draw(self.m_blauf[int((x + 400.0) / 2.3 * NP + i * 5) % NP], I.place(x, yy, z, an) @ I.ry(0.24))
            else:
                j = int((ta - te) / 1.1 * (tote.NF - 1)); R.draw(FN[var][j] if j < tote.NF - 1 else TN[var], I.place(x, yy, z + 0.02, an))
            for k_ in range(2):                                                                                       # Einschlaege: kleine Erdspritzer neben den Laufenden (stilisiert)
                tk = te - 0.9 + 0.45 * k_ + 0.3 * math.sin(i * 1.3)
                if 0.0 < ta - tk < 0.35 and ta < te + 0.1: staub.append(((x + 1.2 * math.sin(i + k_), yy + 1.5 * math.cos(i * 2.1 + k_), z + 0.15), (ta - tk) / 0.35))
        o = Overlay(cam); self.regnen(o, ta, 0.5 * self.regen_a(cam))
        for k, (x, y, z) in enumerate(self.verteidiger):                                                             # Muendungsfeuer der Besatzung, je Mann eigener Takt (stilisiert)
            if not 773.0 < ta < 778.0: break
            ph = ((ta + 0.37 * k * k) / (1.1 + 0.13 * (k % 4))) % 1.0
            if ph < 0.06:
                q = cam.px((x - 1.25, y + 0.15, z + 1.42))
                if q is not None: f = 1 - ph / 0.06; o.dot(q, 4.0 + 6.0 * f, (255, 226, 150), 0.95 * f); o.dot(q, 13.0 * f, (255, 200, 120), 0.25 * f)
        for (p, u) in staub:
            q = cam.px(p)
            if q is not None: o.dot((q[0], q[1] - 10 * u), 3 + 9 * u, (120, 104, 80), 0.6 * (1 - u))
        schild(o, cam, (gi - 15.5, YI + 8.0, self.zi + 1.15), "THE GERMAN WIRE", auf(ta, 774.9, 777.3), -150, -110, 26, TEXT)
        vz = self.verteidiger[3]; schild(o, cam, (vz[0], vz[1], vz[2] + 1.9), "GERMAN TRENCH", auf(ta, 773.6, 776.6), 160, -90, 24, (236, 110, 96))
        a_ = auf(ta, 774.0, 777.6)
        if a_ > 0.004:                                                                                                # Zuordnung (Nutzer 6:43): kleine Legende mit Flaggen-Zeichen
            o.plate((36, 36, 432, 150), a_ * 0.9); flagge(o, 54, 52, "gb", a_, 48); o.text((118, 64), "BRITISH · ATTACKING", "Inter-Bold.otf", 20, KHAKI, a_, "l", 1.5, shadow=False)
            flagge(o, 54, 104, "de", a_, 48); o.text((118, 116), "GERMAN · DEFENDING", "Inter-Bold.otf", 20, (236, 110, 96), a_, "l", 1.5, shadow=False)
        KG.tafel(o, "ST. YVON", "19 DECEMBER 1914", auf(ta, 774.0, 777.6)); self.k_plug(o, ta, ka, True); return self.ende(o, 0.1)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        import lageplan; ta = t + self.A0; im = self._frame(ta)
        if not drei.LOOK: a = auf(ta, 608.8, 615.3, 0.8) + auf(ta, 684.0, 694.2, 0.8); im = lageplan.nah(im, "messines", a, ta, "ro", unter="DECEMBER 1914")
        else:                                                                                                          # Runde 12 (Nutzer: kleine Karte enger, wer wo ist, von wo nach wo)
            a = auf(ta, 608.8, 615.3, 0.8)
            if a > 0.004: im = lageplan.abschnitt(im, a, ta, "graben_dt2", unter="WENZL'S TRENCH · DECEMBER 1914")
            a = auf(ta, 680.6, 694.2, 0.8) * (1 - sm(ta, *KW_EIN) * (1 - sm(ta, *KW_AUS))) * sm(ta, KW_EIN[0] - 0.01, KW_EIN[0])   # Runde 15: waehrend der grossen Karte (Ortswechsel) ausgeblendet
            # Runde 17: erst NACH dem Ortswechsel (vorher stand hier noch ueber Williamsons Bild ein Williamson-Punkt gegenueber Wenzl – geografisch falsch, er ist bei
            # Plug Street/St. Yvon); die Karte zeigt nur noch den Norden: Messines, Stab, Wenzls Graben, den Weg des Melders.
            if a > 0.004:
                import lagekarte as LK; hf = ll(self.hof); wz = ll((self.gx, MS.YW)); plan = LK.Plan(((wz[0] + hf[0]) / 2 + 0.002, (wz[1] + hf[1]) / 2 + 0.001), 4.2)
                E = [("linie", self.linie_d, (226, 64, 52), 2.4, "GERMAN", (6, -10)), ("linie", self.linie_b, (196, 176, 128), 1.6, "BRITISH", (6, 12)), ("ort", MESS, "MESSINES", True, "o"),
                     ("punkt", wz, AMBER, "WENZL", "r"), ("ort", hf, "REGIMENTAL STAFF", False, "r"),
                     ] + ([("weg", [hf, wz], ramp(ta, 686.0, 693.5))] if ta > 685.6 else [])                            # der Melder: zwischen Stab und vorderem Graben
                im = LK.drauf(im, a, ta, plan, E, "ru", "MESSINES", "DECEMBER 1914")   # unten rechts: oben rechts steht das Tagebuch
        b = auf(ta, 640.6, 651.4, 0.8)                                                                                 # Runde 10: wo die Stimmen sind – Wenzls Graben, gegenueber der britische
        return lageplan.abschnitt(im, b, ta, "graben_dt2", unter="DECEMBER 1914") if b > 0.004 else im
    def _frame(self, ta):
        S = (self.s_regel, self.s_hoch, self.s_nacht, self.s_kopf, self.s_brit, self.s_will, self.s_melder, self.s_hof, self.s_kreuz, self.s_general, self.s_reden, self.s_angriff); a = None
        for k, (m, d) in enumerate(SCHNITT):
            if d > 0 and abs(ta - m) < d: w = ease((ta - (m - d)) / (2 * d)); A = S[k](ta).astype(np.float32); B = S[k + 1](ta).astype(np.float32); a = (A * (1 - w) + B * w + 0.5).astype(np.uint8); break
        if a is None: a = S[sum(1 for (m, _) in SCHNITT if ta >= m)](ta)
        f = ramp(ta, self.A0 + 0.02, self.A0 + 0.6) * (1 - ramp(ta, self.A0 + self.DUR - 0.45, self.A0 + self.DUR - 0.05))
        if f < 0.999: a = (a.astype(np.float32) * f + 0.5).astype(np.uint8)
        return a

if __name__ == "__main__":
    drei.run(Szene())
