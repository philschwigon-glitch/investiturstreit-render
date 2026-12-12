# Weihnachtsfrieden 1914 – Plan für den ganzen Film

Stand 12.12.2026. Tonspur `Weihnachtsfrieden_1914_komplett.mp3` (rund 33:07 min, englisch). **Die Zeiten unten stammen aus dem Skript des
Nutzers (Untertitelzeiten) und sind noch nicht aus dem Ton gemessen** – die Tonspur liegt der Sitzung noch nicht vor.
Stil und Arbeitsweise: `../handbuch/HANDBUCH.md`. Vorlage: `../kaiphas-neu`.

## 1. Worum es geht (in einem Satz)

Ein 18-Jähriger aus Schwandorf lernt fünf Monate lang, wer „der Feind“ ist – und gibt ihm am 26. Dezember 1914 die Hand, ohne dass der
Hass schon weg wäre. Der Film endet mit der Frage, ob man mit dem ersten Schritt warten muss, bis sich innen etwas geändert hat.

## 2. Die roten Fäden (müssen vom ersten Bild an angelegt sein)

| Faden | Wo er auftaucht | Wie er gezeigt wird |
|---|---|---|
| **Der Brief** (Rahmen) | 0:00, 21:17–23:37, 26:44–26:52, 28:52–29:16, 33:03 | Bernstein. Briefbogen im Unterstand, Kerzenlicht. Der Weg des Briefs = Linie Front → Schwandorf (700 km). Schlussbild = Anfangsbild. |
| **„Der Feind“ – wie nah er kommt** | Wort in der Zeitung 1:14 · Gesicht im Nachbarzug 4:05 · Befehl 5:18 · Grund für die Toten 8:02 · Stimme im Dunkeln 10:28 · Hand 22:24 | Rot. Sechs Stationen, immer dieselbe kleine Tafel-Reihe; bei 10:35 und 22:35 läuft sie als Kette durch. |
| **Die Entfernung** | 700 km (0:17) → Nachbargleis (4:14) → Grasstreifen < 100 m (10:00) → eine Hand (22:42) | Immer als maßstäblicher Vergleich mit Zahl; bei 22:35 alle vier nacheinander. |
| **Tage bis Heiligabend** | 145 (1:42) · 64 (3:30) · 30 (8:34) · dann Daten einzeln | Feste Anzeige oben rechts (wie die Wochenuhr im Kaiphas-Film): Zeitstrahl 1. Aug – 24. Dez mit Marke. |
| **Die eine Regel** („Kopf über den Rand = tot“) | 10:06, 15:45, 17:39, 18:25, 21:50 | Grabenquerschnitt mit roter Kante. An Weihnachten stehen Kerzen genau auf dieser Kante. |
| **Der Mann aus der 1. Kompanie** | 3:43, 11:21, 23:39 | Bis 24:08 ohne Namen und ohne erkennbares Gesicht (Rückenfigur, Meldegänger). Erst bei „his name is“ die Tafel. **Nichts vorwegnehmen.** |
| **Wer befiehlt / wer handelt** | Kronprinz 5:14, Smith-Dorrien 11:58, OHL 26:53 gegen Zehmisch 14:29, die Zwei im Draht 15:40, der Mann mit den Zigarren 20:17 | Oben: Karte von oben, kühl. Unten: nah, warm. |

Farben (eine je Bedeutung): **Rot** = Front, Feindbild, Befehl zum Hass · **Bernstein** = Brief, Wenzel, Kerzen, das Menschliche ·
**Feldgrau** = deutsche Soldaten · **Khaki** = britische Soldaten. Der Mann aus der 1. Kompanie bekommt keine eigene Farbe.

## 3. Was wir bauen müssen (früher oder später)

**Karten**
- Europa mit den Grenzen von 1914 (`data/europa-1914.json`): Bündnisse, Weg des Regiments, Front von den Alpen bis zur Nordsee.
- Reiseweg: Schwandorf – München – Lechfeld – Rhein (Niederwalddenkmal) – Aachen – Löwen – Lille – Geluveld – Messines.

**Das Hauptmodell: der Frontabschnitt Messines – St. Yvon – Ploegsteert** (`data/gelaende-front.npz`, echtes Gelände)
- Höhenrücken mit dem Dorf Messines (Ruinen, Kloster), Hang nach Westen, deutsche und britische Stellung, Drahtverhau, Niemandsland,
  Gehöfte, Douve-Bach, St. Yvon, Ploegsteert-Wald. Zustände: Regen/Schlamm (Dezember), Frost und klarer Himmel (25.12.), Nacht.
- Nahbereiche: Unterstand (Brief), vorderster Graben mit Wasser, Brustwehr, Hecke (Bairnsfather), Niemandsland-Mitte, Kloster mit Christbaum,
  Bauernhaus des Regimentsstabs.
- Grabenquerschnitt als Erklärbild (wie der Grenzquerschnitt im Ballonflucht-Film).

**Weitere Schauplätze (je einmal)**
- Schwandorf im Sommer 1914 (Markt, Kirche, Naab). München: Schulhof als Kaserne, Güterbahnhof. Lechfeld im Regen.
- Zugfahrt: Waggons von innen und außen, Rhein mit Denkmal, Gegenzug mit Gefangenen, zerstörte Brücken, Löwen bei Nacht, Börsenhof Lille.
- Geluveld am 29.10.: Nebel, Hügel, Mulde, Windmühle, Tabakfeld; eigene Truppen von hinten.

**Figuren** (Holzspielzeug-Stil, ohne Porträtähnlichkeit)
- Deutsche: Feldgrau; **das Regiment trägt Wachstuchmützen mit grauem Überzug statt Helm** (wichtig für Geluveld 7:26) – andere Deutsche Pickelhaube.
- Briten: Khaki, Schirmmütze; Bairnsfather mit Schaffell und Wollmütze. Offiziere, Feldgeistlicher, König, Zivilisten 1914.
- Gegenstände: Brief, Kerzen, Christbäumchen, Zigarrenkiste, Mundharmonika, Fußball, Kamera, Knöpfe, Seile/Schlingen, Feldpostkarte.

## 4. Szenenplan

| Nr. | Zeit (Skript) | Inhalt | Was man sieht |
|---|---|---|---|
| w01 | 0:00–1:17 | Der Brief; zurück nach Schwandorf; Mobilmachung; Bündnisse; „the enemy“ | siehe Abschnitt 5 |
| w02 | 1:17–1:46 | Nie einen Engländer gesehen; Freiwillige; „home by Christmas“; 145 Tage | Karte: nächster Engländer hunderte km weg; Abschied am Bahnhof; Zeitstrahl erscheint |
| w03 | 1:46–3:21 | München, Regiment, Schulen, Mützen, König, Lechfeld, Stricke | Schulhof; 3000 als Feld von Figuren mit Anteilen (Bauern, Handwerker, ungedient); Mütze in der Lupe; Marsch im Regen; Feldgottesdienst; Schlinge |
| w04 | 3:21–4:02 | Abfahrt, Rhein, Denkmal, der Mann aus der 1. Kompanie | Zug auf der Karte und im Modell; Rhein im Morgenlicht; eine Rückenfigur am Fenster |
| w05 | 4:02–5:04 | Aachen, Gefangenenzug, Belgien, Löwen, Lille | zwei Züge nebeneinander (Lupe: Gesichter); dunkler Zug; ausgebrannte Stadt; Hof der Börse |
| w06 | 5:04–5:44 | Befehl des Kronprinzen | Nachtappell auf dem Platz; Befehl als Papier; „Ring“ um Deutschland auf der Karte; Feind-Kette: Befehl |
| w07 | 5:44–8:02 | Lage; Ypern; Geluveld; Beschuss durch die eigenen; Verluste | Karte Front Alpen–Nordsee; Flug nach Geluveld; Nebel; Mützen gegen Pickelhauben; 3000 → 725 als Figurenfeld |
| w08 | 8:02–8:37 | Rache hin und her | zwei Linien, Lichter erlöschen abwechselnd; Feind-Kette: Grund für die Toten; 30 Tage |
| w09 | 8:37–10:45 | Gräben, Messines, Ablösung, Querschnitt, < 100 m, die Regel, Stimmen | Hauptmodell; sein Weg hinunter; Querschnitt; Entfernungs-Kette; Feind-Kette komplett bis „Stimme“ |
| w10 | 10:45–11:21 | Henry Williamson | Schwenk über den Streifen; Lupe; Graben mit Wasser |
| w11 | 11:21–11:50 | Der Meldegänger | Bauernhaus hinter dem Dorf; Rückenfigur; Eisernes Kreuz als Gegenstand |
| w12 | 11:50–12:58 | Smith-Dorrien; Papst; Angriff 19.12. | Karte von oben; Befehlspapier; Rom; St. Yvon, Tote vor dem Draht (zurückhaltend) |
| w13 | 12:58–13:20 | 23.12., Kloster, Christbaum | Aufstieg im Schnee; Ruine mit Baum und Kerzen |
| w14 | 13:20–15:39 | Heiligabend St. Yvon, Zehmisch, Befehl, Pfiff, Entscheidung | neuer Graben, Gabentisch, Tagebuch; zwei Wege als Bild (gehen/halten) |
| w15 | 15:39–16:15 | Zwei stehen auf; vier treffen sich | Niemandsland bei Nacht, vier Figuren, Applaus aus beiden Gräben |
| w16 | 16:15–17:34 | Bairnsfather; Hecke; Sergeant | Gegenseite; Hecke; Zigarren gegen Tabak |
| w17 | 17:34–18:20 | Kerzen auf der Brustwehr; Lieder | die rote Kante bekommt Lichter; Noten/Lied als Wellen hin und her |
| w18 | 18:20–19:58 | 25.12. St. Yvon: Tote bergen, Grab, Knöpfe, Foto, Friseur, Fußball | Frostmorgen; Feld mit Gräbern; Lupen auf die Einzelszenen |
| w19 | 19:58–20:54 | Messines am 25.: Ruf, der Eine mit den Zigarren | Briten schießen, Bayern nicht; ein Mann geht aufrecht |
| w20 | 20:54–23:38 | 26.12.: Wenzel geht hinunter; Morgen; Winken; Baum; Hand; Briefzitate | sein Weg; Brustwehr; Baum mit Glocken; Hand; alle Ketten laufen durch |
| w21 | 23:38–24:20 | Der Meldegänger heißt … | Bauernhaus; Tafel mit Namen erst aufs Wort; zwei Wege desselben Regiments |
| w22 | 24:20–26:13 | 100 000; wie wieder anfangen; Miles; Fahnen-Zeremonie; St. Yvon | Frontkarte mit Lichtern; zwei Offiziere grüßen; Schüsse in die Luft |
| w23 | 26:13–27:35 | Messines länger; Stäbe; Befehle; Miles fällt; 1915 | Regen; Papiere von oben; Brief wird geschrieben (Rückkehr zu Bild 1) |
| w24 | 27:35–29:16 | Was aus ihnen wurde | je Person ein Bild; der Brief reist die Strecke zurück nach Schwandorf |
| w25 | 29:16–30:32 | Was auffällt: die genauen Augenblicke | vier Momente noch einmal, knapp |
| w26 | 30:32–33:07 | Kain und Abel; Jesus; Paulus; Schluss | ruhige Bilder; Tür; zuletzt der Pfiff, die Zwei, der Eine – und der Brief |

## 5. Szene w01 im Einzelnen (0:00–1:16,6)

| Zeit | Sprecher | Bild |
|---|---|---|
| 0:00–0:07 | „… sounds hard to believe … that's how a letter begins“ | Unterstand bei Kerzenlicht, aufgeschnitten: ein junger Soldat schreibt. Langsame Fahrt auf das Blatt; Schriftzeilen wachsen (unleserlich – der deutsche Wortlaut liegt uns nicht vor). |
| 0:07–0:11 | „dated December 28th, 1914“ | Tafel: 28 DECEMBER 1914 |
| 0:11–0:13 | „at the front in Belgium“ | Die Kamera steigt aus dem Unterstand über den Graben: die Stellung als glühende rote Linie bis zum Horizont. |
| 0:13–0:19 | „… Schwandorf … Bavaria … almost 700 kilometers“ | Landkarte 1914: Bernsteinlinie von der Front nach Schwandorf, kommt aufs Wort an; BAVARIA leuchtet; ≈ 700 KM. |
| 0:19–0:24 | „their son, Josef Wenzel, 18“ | zurück im Unterstand, nah: Schild JOSEF WENZEL · 18 |
| 0:24–0:31 | „two days earlier he saw something …“ | er hebt den Kopf; Blick über die Brustwehr in die Nacht – nichts wird verraten. Tafel 26 DECEMBER. |
| 0:31–0:38 | „… what he'd been taught … his hometown“ | Aufstieg, Karte: die Briefstrecke rückwärts; das Datum läuft zurück (28. Dez → 1. Aug). |
| 0:38–0:43 | „Saturday evening in summer, August 1st, 1914“ | Schwandorf im warmen Abendlicht. Tafel SCHWANDORF · 1 AUGUST 1914. |
| 0:43–0:49 | „notices … all over the country. Mobilization“ | Am Markt wird ein Anschlag angebracht, Leute sammeln sich; Karte: Lichter im ganzen Reich. Auf „Mobilization“: der Anschlag. |
| 0:50–0:57 | „… in the paper. Five weeks ago in Sarajevo …“ | Karte: Sarajevo, 28 JUNE 1914. |
| 0:57–1:09 | Bündnisse, Belgien, Britannien | Karte 1914: Land für Land leuchtet aufs Wort; Pfeil durch Belgien; 4 AUGUST. |
| 1:10–1:17 | „… a single word: the enemy“ | Die Länder der anderen Seite werden rot; das Wort steht darüber. Feind-Kette, Station 1. |

## 6. Annahmen und offene Prüfpunkte

- Wortlaut und Ort des Schreibens (Unterstand? Quartier im Dorf?) sind uns nicht belegt – Unterstand ist eine Annahme.
- Frontverlauf vor Messines im Dezember 1914: nach allgemeiner Kenntnis rund 1 km westlich des Dorfs, östlich von St. Yvon; noch gegen eine
  Stellungskarte zu prüfen.
- Schwandorf: Gelände echt, **Stadtgrundriss schematisch** (die Kartendaten von OpenStreetMap sind in dieser Umgebung gesperrt).
- Bayern auf der Karte: heutiger Umriss (ohne Pfalz, mit Coburg) – als Näherung für das Königreich 1914.
- Europagrenzen 1914: historical-basemaps (GPL-3.0) – Lizenzfrage wie im Ballonflucht-Projekt offen.
- Alle Zahlen und Zitate des Skripts (349 Tote, 725 von 3000, Wortlaut der Befehle, Daten) sind vor dem Bau der jeweiligen Szene gegen
  Quellen zu prüfen (Weber, „Hitlers erster Krieg“; Jürgs; Brown/Seaton; Zehmisch-Tagebuch; Bairnsfather, „Bullets & Billets“).
