# Recherche Stadt Jerusalem um 30 n. Chr. – Mauern, Tore, Bauten, Golgatha, Haeuser, Karten

Stand 10.12.2026. Zweck: Lage und Groesse der Stadtteile fuer das Modell (code/stadt.py), Zustand VOR der Dritten Mauer
(Agrippa I., 41–44). Ergaenzt recherche-gelaende.md (Hoehen) und recherche-tempel-passah.md (Tempel, Pessach, Kaiphas);
was dort steht, wird hier nur kurz wiederholt.

## 0. Lesehilfe und Grenzen

Koordinaten: Meter um den Felsendom (31.7780 N, 35.2354 E), x Ost, y Nord; umgerechnet mit 94 630 m je Grad Laenge und
110 900 m je Grad Breite (wie code/prep.py). Die aus der Ordnance Survey 1865 gemessenen Anker des Projekts gehen vor.

Sicherheit je Angabe:
- [G] ergraben / am Bau gemessen
- [J] antiker Text (Josephus, Mischna, Evangelien) – Lage meist nur relativ
- [R] Rekonstruktion der Forschung (Linie oder Lage erschlossen, nicht gefunden)
- [T] Ueberlieferung (Pilger, Kirchen)
- [?] unbekannt / nicht gefunden

Zugang zur Quelle:
- (d) in dieser Sitzung direkt gelesen (Josephus bei gutenberg.org und perseus.tufts.edu, en.wikipedia.org, ritmeyer.com,
  commons.wikimedia.org)
- (a) nur als Auszug der Websuche gesehen – vor Verwendung im Film am Original pruefen
- (e) aus der Fachliteratur erinnert (Avigad, Geva, Bahat, Broshi, Netzer, Gibson/Taylor), in dieser Sitzung NICHT
  nachgelesen – als Hinweis behandeln, nicht als Beleg

Herkunft der Positionen:
- "WP" = Koordinate des Wikipedia-Artikels (oft auf Bogensekunden gerundet, ±15–30 m)
- "Karte" = aus der CC0-Karte "Jerusalem in the First Century CE" (Commons, Nutzer Mariamnei, Abschnitt 6) herausgerechnet:
  SVG-Pfade gelesen und mit 9 Passpunkten (4 Tempelberg-Ecken, Zitadelle, Tuermeteich, Sultansteich, Bethesda, Struthion)
  affin eingepasst. Restfehler im Stadtkern 3–28 m, ausserhalb der Mauern 50–190 m (dort ist die Karte nur schematisch –
  nicht verwenden). Die Karte nennt keine eigene Quelle; ihre Mauerlinien entsprechen dem ueblichen Bild (Avi-Yonah/Bahat/
  NEAEHL). Also: [R], ±30 m.
- "abgeleitet" = von mir aus zwei belegten Angaben gerechnet (z. B. Abstand entlang einer Mauer)

Netzsperre: Erreichbar waren nur en.wikipedia.org, commons/upload.wikimedia.org, gutenberg.org, perseus.tufts.edu,
ritmeyer.com. NICHT erreichbar: bibleplaces.com, biblewalks.com, biblicalarchaeology.org (BAR), antiquities.org.il,
hadashot-esi.org.il, cambridge.org (Taylor, NTS 1998), archive.org (Gibson/Taylor 1994), academia.edu, jstor.org,
imj.org.il (Israel-Museum-Modell), approachingjerusalem.substack.com (Aufsatz zum Gennath-Tor), de.wikipedia.org,
OpenStreetMap. Bahats Atlas, Avigads "Discovering Jerusalem" und Gevas Grabungsbaende sind nicht frei im Netz; ihre
Angaben stehen hier nur als (a) oder (e). Mit Freigabe dieser Hosts liessen sich vor allem Gennath-Tor, Essenertor,
Steinbruchflaeche und Palastmasse haerten.

Elle: im Projekt 0,525 m. Josephus rechnet vermutlich mit einer kuerzeren Elle (~0,44–0,46 m); seine Hoehen sind zudem
oft uebertrieben. Meterwerte unten = Ellen x 0,525, in Klammern x 0,45.

## 1. Mauern um 30 n. Chr.

### 1.1 Was Josephus sagt (Bell. 5.136–159, Whiston 5.4.1–3) [J] (d)

- Stadt auf zwei Huegeln, getrennt durch das Tal der Kaesemacher (Tyropoeon), das bis Siloah reicht. Westhuegel =
  Oberstadt ("Oberer Markt"), hoeher und gerader; Osthuegel "Akra" = Unterstadt, sichelfoermig. Dritter Huegel = Tempel,
  vierter = Bezetha. Aussen tiefe Taeler; wo Taeler sind, nur EINE Mauer.
- Erste (alte) Mauer, Nordseite: vom Turm Hippikus zum Xystus, dann an das Rathaus (Bule) anschliessend, Ende an der
  Westhalle des Tempels.
- Erste Mauer, andere Richtung: vom Hippikus nach Westen/Sueden durch "Bethso" zum Essenertor, dann Suedseite, Biegung
  oberhalb der Siloah-Quelle, dort wieder Biegung nach Osten zum "Teich Salomos", weiter bis "Ophlas", Anschluss an die
  Osthalle des Tempels.
- Zweite Mauer: beginnt am Tor Gennath, das zur Ersten Mauer gehoert; umschliesst nur das noerdliche Viertel; endet an der
  Antonia. Mehr sagt Josephus nicht.
- Dritte Mauer (Agrippa, nach 41): fuer 30 n. Chr. NICHT bauen. Vorher lag der Norden "ganz nackt" (unbefestigt).
- Masse nennt Josephus nur fuer die Dritte Mauer: 10 Ellen dick, 20 Ellen hoch, dazu Brustwehr 2 und Zinnen 3 Ellen =
  25 Ellen (13,1 m; 11,3 m). Tuerme 20 Ellen breit und 20 Ellen ueber die Mauer hinaus hoch, quadratisch, massiv; darueber
  Raeume, Obergemaecher, Zisternen; breite Treppen. Turmabstand an der Dritten Mauer 200 Ellen (105 m; 90 m).
- Turmzahl: Dritte Mauer 90, mittlere (Zweite) Mauer 14, alte (Erste) Mauer 60. Achtung: Whistons Uebersetzung druckt
  "forty" fuer die Zweite Mauer; der griechische Text hat 14 (tessaras kai deka, Bell. 5.158, bei Perseus geprueft).
- Umfang der ganzen Stadt (mit Dritter Mauer) 33 Stadien (~6,1 km).
- Die alte Mauer mit den drei Herodestuermen stand auf einem Felsabsatz, "30 Ellen hoch" (Bell. 5.173).
- Bell. 5.260: Am Grabmal des Hohenpriesters Johannes war die erste Befestigung niedriger und die zweite schloss nicht an
  ("the second was not joined to it") – dort griff Titus an.
- Bell. 5.331: An der Zweiten Mauer lagen Wollhaendler, Schmiede und der Kleidermarkt; "enge Gassen fuehrten schraeg zur
  Mauer".

Abgeleitet (von mir): Meine Linie der Ersten Mauer ohne Tempelberg ist ~2,9 km lang; bei 60 Tuermen also ~48 m Abstand.
Zweite Mauer: lange Variante ~1,1 km (14 Tuerme = ~78 m Abstand), kurze Variante ~0,7 km (~50 m Abstand). Die kleine
Turmzahl spricht eher fuer eine kurze Zweite Mauer.

### 1.2 Erste Mauer – was gefunden ist

| Abschnitt | Befund | Sicherheit | Quelle |
|---|---|---|---|
| NW-Ecke / Zitadelle | Hasmonaeische Mauer mit zwei Tuermen ("Suedturm", "Mittelturm") im Zitadellenhof, von Herodes verstaerkt; dazu der massive herodianische Turmstumpf ("Davidsturm") | [G] | Ritmeyer-Blog 3.1.2011 (d); Wikipedia Tower of David (d) |
| Nordlinie im Juedischen Viertel | Avigad 1969–82: Stuecke der hasmonaeischen Mauer, angebaut an eisenzeitliche Befestigung ("Israelitischer Turm", Mauern 4 m dick, bis 7 m hoch erhalten, Fels 13–14 m unter heutigem Pflaster) | [G] | Wikipedia Israelite Tower (d) |
| Westseite | Mauer unter der heutigen tuerkischen Westmauer (Zitadelle bis SW-Ecke der Altstadt), zugleich Westgrenze des Herodespalasts; Grabungen Kenyon/Tushingham (Armenischer Garten), Bahat/Broshi, Broshi/Gibson | [G] | Suchauszug Electrum 26 (2019) "Herod's Western Palace" (a); (e) |
| SW-Ecke, Zionsberg | Bliss/Dickie 1894–97: Mauer, Turm, Trockengraben, Tor (= Essenertor) im protestantischen Friedhof; Pixner/Chen/Margalit 1977–88 und DEI (Vieweger) 2015–20 neu ergraben | [G] | BAR 23:3 "Jerusalem's Essene Gateway"; DAI/DEI-Bericht; Hadashot 133 (2021) (alle a) |
| Suedseite ueber dem Hinnom | Bliss/Dickie haben die Mauer am Suedhang bis Siloah verfolgt; Zelinger hat Stuecke am Hang wiedergefunden | [G] (Verlauf zwischen den Stuecken [R]) | DEI "The End of a Dream" (a) |
| Suedspitze / Siloah | Stau- und Stadtmauer am Talausgang, Tor daneben (Bliss/Dickie) | [G] | Ritmeyer-Blog 23.2.2007 und 15.1.2024 (d) |
| Ostseite ueber dem Kidron | Hasmonaeische Mauer auf der Hangkante der Davidsstadt (nicht am Hangfuss), dann Ophel-Mauer zur SO-Ecke des Tempelbergs | [G]/[R] | (e) Kenyon, Shiloh; Karte |
| Dicke / Hoehe | Hasmonaeische Mauer etwa 4–5 m dick; Hoehe nicht erhalten. Fuers Modell: 4,5 m dick, 10–12 m hoch mit Zinnen (Annahme in Anlehnung an Josephus' Werte fuer die Dritte Mauer) | [G] Dicke (e); Hoehe [?] | (e) Avigad, Geva |

Linie fuers Modell (Eckpunkte, x/y in m, ±30 m, [R]; "Karte" + Anker des Projekts):

- Nord: Hippikus (-700,-195) → (-600,-175) → Gennath-Tor (-405,-165) → Israelitischer Turm (-330,-165) → (-295,-178) →
  Bruecke am Wilsonbogen (-95,-75). Die Linie folgt dem Suedrand des Quertals, 30–60 m suedlich der David-/Kettenstrasse.
- West: (-700,-195) → (-740,-240) → (-740,-560) → (-745,-735) → (-765,-770) → (-720,-795) → Essenertor (-665,-865).
- Sued: (-665,-865) → (-625,-910) → (-520,-900) → (-430,-915) → (-265,-955) → (-90,-980) → (-35,-1005) → Tor bei Siloah
  (-15,-965).
- Ost: (25,-885) → (35,-700) → (40,-550) → (55,-480) → (95,-390) → (175,-295) → SO-Ecke Tempelberg (223,-185).
  Die Gihon-Quelle (94,-548) liegt ~50 m AUSSERHALB und unterhalb der Mauer.
- Die Ostmauer des Tempelbergs ist zugleich Stadtmauer. Nordseite des Tempelbergs und Antonia bilden um 30 die Nordgrenze
  im Osten; Bethesda liegt draussen.

### 1.3 Zweite Mauer – Varianten

Gesichert ist nur: Anfang am Gennath-Tor (Erste Mauer, Nordlinie), Ende an der Antonia, 14 Tuerme (Josephus). Von der
Mauer selbst ist kein sicher datiertes Stueck gefunden; die israelische Antikenbehoerde nennt den Verlauf "nur vermutet"
(antiquities.org.il, a).

| Variante | Verlauf | Vertreter | Stand |
|---|---|---|---|
| A "mit Knick ab Zitadelle" | Beginn nahe dem Jaffator/Zitadelle, nach Norden, dann nach Osten suedlich an Golgatha vorbei, dann wieder nach Norden zum Damaskustor | aeltere Plaene (Vincent, Schick, Merrill); noch in einer Karte von Bahats Atlas | Ueberholt: Die Mauer beim Jaffator ist byzantinisch (Suchauszug, a); Ritmeyer nennt den "Knick" falsch (Blog 30.7.2010, d) |
| B "lang, bis zum Damaskustor" | Gennath-Tor im Juedischen Viertel → gerade nach Norden (etwa Linie Suq / Khan-ez-Zeit-Gasse) bis in die Gegend des Damaskustors → Bogen nach Suedosten zur Antonia | Avi-Yonah (Holyland-Modell), Ritmeyer/NEAEHL 1993, die CC0-Karte | Am weitesten verbreitet in Karten und Modellen. Schwaeche: Unter dem Damaskustor ist nichts Vorroemisches belegt – das Tor ist hadrianisch (2. Jh.) (Wikipedia Damascus Gate, d) |
| C "kurz" | Gennath-Tor → 250–400 m nach Norden → nach Osten zur Antonia (etwa noerdlich der Via Dolorosa) | Kenyon und andere "Minimalisten" (e) | Passt zu nur 14 Tuermen; ebenfalls ohne Mauerfund |

Gemeinsamer Kern, den praktisch alle heutigen Archaeologen teilen: Die Mauer lief OESTLICH der Grabeskirche; Golgatha lag
draussen. Belege: Steinbruch und Gartenerde unter der Grabeskirche, unter der Erloeserkirche und im Muristan (Grabungen
Kenyon, Lux/Vriezen, Corbo, Broshi); die "Mauer" unter der Erloeserkirche ist nur 1,5 m dick und spaet, keine Stadtmauer
(BAR, a); juedische Schiebegraeber (Kokhim) in der Grabeskirche (in der Stadt wurde nicht bestattet).

Gennath-Tor ("Gartentor"), Fund Avigad: Im Norden des Juedischen Viertels, im Zug des Cardo (Grabungsflaeche X-2), fand
Avigad in der Nordlinie der Ersten Mauer eine Oeffnung zwischen zwei Mauerstuecken, ohne erhaltene Torarchitektur; er
deutete sie als Tor und setzte sie mit Gennath gleich. Die meisten folgen dem; sicher ist es nicht (Suchauszug Substack
"In Search of Josephus' Gennath Gate", a; Lexham Bible Dictionary, a; Wikipedia Israelite Tower, d). Ritmeyer: "etwa 400 m
oestlich des Jaffators", "auf halbem Weg zwischen Jaffator und Tempelberg" (Blog 30.7.2010, d). Im Pflaster des Juedischen
Viertels sind Mauer, Turm und Tor mit dunklen Steinen nachgezeichnet (a).
Position: (-405,-165) ±40 m (abgeleitet aus Ritmeyers Angabe, Lage des Cardo und Karte: Karte gibt (-412,-181)).

Linie fuers Modell, Variante B (aus der Karte, ±30 m, [R]):
(-436,-154) → (-450,150) → (-469,431) → (-367,501) → (-293,500) → Antonia-Nordostturm (-61,276).
Diese Linie laeuft bei y = 58 etwa 95 m oestlich von Golgatha (-545,58).

Variante C hat keine veroeffentlichte Punktfolge, die ich lesen konnte. Wer sie bauen will: gleiche Weststrecke bis etwa
y = 150…250, dann nach Osten zur Antonia-Nordwestecke (-165,255). Das waere eine Annahme, kein Beleg.

Empfehlung: Variante B bauen (deckt sich mit der bisherigen Annahme im Modell und mit Ritmeyer), im Film aber nie als
gesichert zeigen. Dicke/Hoehe wie Erste Mauer annehmen; Josephus nennt die Stelle am Johannes-Grabmal "niedriger".

## 2. Tore um 30 n. Chr.

Vorweg: Die Namen Fischtor, Taltor, Misttor, Quelltor, Schaftor stammen aus Nehemia (5. Jh. v. Chr.). Fuer das
1. Jahrhundert sind als Stadttore namentlich nur Gennath und das Essenertor belegt (Josephus), dazu "das Tor, durch das
Wasser zum Hippikus gefuehrt wurde", ein "verborgenes Tor" am Hippikus und "obere Tore" der Zweiten Mauer; Joh 5,2 nennt
"das Schaf(tor)" bei Bethesda.

| Tor | x | y | Befund | Sicherheit | Quelle |
|---|---|---|---|---|---|
| Gennath (Gartentor) | -405 | -165 | siehe 1.3; schlichte Maueroeffnung | [G] Oeffnung, Gleichsetzung [R] | Avigad (a); Ritmeyer (d) |
| Essenertor | -665 | -865 | SW-Ecke Zionsberg, protestantischer Friedhof. Drei Schwellen uebereinander; unterste (herodianisch) 2,66 m breit = 9 roemische Fuss; daneben Turm und Graben; oberste Schwelle byzantinisch. Pixners "Essenerviertel" dahinter wird heute meist abgelehnt | [G]; Name [J] | ZDPV 1989 und BAR 23:3 (a); Position aus Karte (-665,-855) und Lage des Friedhofs, ±25 m |
| Tor beim Hippikus (Jaffa-Seite) | -720 | -180 | Bell. 5.284 "verborgenes Tor" am Hippikus; Bell. 5.304 "Tor, durch das Wasser zum Hippikus gefuehrt wurde" (Einlass des oberen Aquaedukts). Kein Torbau gefunden | [J]; Lage [R] ±40 m | Josephus (d) |
| Tor an der Suedspitze (bei Siloah) | -15 | -965 | Tor in der Stau-/Stadtmauer am Talausgang, von Bliss/Dickie gefunden; die Stufenstrasse gabelt sich oberhalb des Teichs, ein Ast fuehrt zum Tor | [G] (e/d) | Bliss/Dickie nach Ritmeyer-Blog 23.2.2007 (d); Karte |
| "Misttor/Taltor/Quelltor" | – | – | Fuer 30 n. Chr. nicht eigens belegt; am ehesten = Essenertor (Sued-West) und Tor bei Siloah (Sued-Ost) | [?] | – |
| Tore zum Kidron (Ostseite Unterstadt) | – | – | nicht gefunden. Ein Abgang zur Gihon-Quelle ist anzunehmen, aber unbelegt | [?] | – |
| Tor der Zweiten Mauer nach Norden | -464 | 403 | Bei Variante B an der Stelle des Damaskustors. Dort ist aber nur das hadrianische Tor belegt. "Obere Tore" bei Josephus (Bell. 5.336) ohne Ort | [R], schwach | Wikipedia Damascus Gate (d) |
| Schaftor (Joh 5,2) | ~60 | ~310 | noerdlich des Tempels bei Bethesda; kein Fund. Lage nur ungefaehr (zwischen Tempel-Nordmauer und Teichen) | [J]; Lage [?] | siehe recherche-tempel-passah.md 2.4 |
| Tadi-Tor (Tempel Nord) | – | – | Mid 1:3: Nordtor des Tempelbergs, "diente zu nichts". Im herodianischen Nordteil nicht gefunden | [J]; Lage [?] | Mischna |
| Goldenes Tor / Schuschan-Tor | 146 | 99 | heutiger Bau byzantinisch/fruehislamisch (24 x 17 m); darunter aelterer Bogen; Ritmeyer haelt zwei monolithische Torpfosten innen fuer vorherodianisch. Schuschan-Tor (Mid 1:3) vermutlich hier | [G] Unterbau; Gleichsetzung [R] | Wikipedia Golden Gate, Gates of the Temple Mount (d) |
| Hulda-Tore: Doppeltor | ~33 | ~-219 | Suedmauer, ~100 m oestlich der SW-Ecke | [G]; Position abgeleitet (e) | faktencheck-tempel-recherche.md |
| Hulda-Tore: Dreifachtor | ~137 | ~-200 | Suedmauer, ~205 m oestlich der SW-Ecke | [G]; Position abgeleitet (e) | ebenda |
| Robinsonbogen | -69 | -217 | Ansatz 12 m noerdlich der SW-Ecke, 15,2 m breit, Spannweite 15 m, 17 m ueber der Strasse; Treppe ueber 7 weitere Boegen, >35 m lang, nach Sueden ins Tal | [G] | Wikipedia Robinson's Arch (d) |
| Barclay-Tor | -81 | -153 | ~82–100 m noerdlich der SW-Ecke; Schwelle ~4 m ueber der Strasse, Treppe von der Strasse | [G]; Position abgeleitet | Ritmeyer BAR 1989 (quellen/extern); Wikipedia (d) |
| Wilsonbogen (Bruecke zur Oberstadt) | -95 | -75 | Spannweite 13 m; erste Bruecke fertig zwischen 20 v. und 20 n. Chr. (C14), Verbreiterung auf doppelte Breite erst 30–60 n. Chr. Trug Strasse und das letzte Stueck des unteren Aquaedukts | [G]; Position abgeleitet ±20 m (Warrentor minus 46 m) – am OS-1865-Plan am Bab es-Silsile nachmessen | Wikipedia Wilson's Arch (d) |
| Warrentor | -105 | -30 | ~46 m noerdlich des Wilsonbogens | [G]; Position WP ±20 m | Wikipedia Warren's Gate (d) |

Wie sah ein Stadttor aus? Aus dem Jerusalem vor 70 ist kein Schmucktor einer Stadtmauer erhalten. Was es gibt:
- Essenertor: EIN Durchgang, 2,66 m breit, Steinschwelle mit Anschlag und Angelloechern, Pflaster aus Platten, daneben ein
  vorspringender Rechteckturm. [G] (a)
- Gennath: schlichte Oeffnung in der Mauer, keine Torarchitektur erhalten. [G] (a)
- Tempelbergtore (anderer Massstab): Doppeltor mit zwei Durchgaengen, monolithischer Sturz und Entlastungsbogen; Barclay-Tor
  mit einem Durchgang und riesigem Sturz. [G]
- Das dreibogige Damaskustor ist hadrianisch – NICHT als Vorbild fuer 30 n. Chr. nehmen.
Fuers Modell: schlichter Durchgang 2,7–4 m breit, 4–5 m hoch, gerader Sturz oder Rundbogen, ein bis zwei Rechtecktuerme
(~10 m breit) daneben, Quader mit Randschlag. Das ist eine Annahme aus den zwei Befunden.

## 3. Bauten

### 3.1 Herodespalast und die drei Tuerme

Josephus (Bell. 5.161–183) [J] (d; Zahlen am griechischen Text bei Perseus geprueft):

| Turm | Grundriss | Aufbau | Gesamthoehe |
|---|---|---|---|
| Hippikus | 25 x 25 Ellen (13,1 m; 11,3 m), massiv 30 Ellen hoch | Zisterne 20 Ellen, zweistoeckiges Haus 25 Ellen, Brustwehr 2, Zinnen 3 | 80 Ellen (42 m; 36 m) |
| Phasael | 40 x 40 Ellen (21 m; 18 m), massiv 40 Ellen hoch | Umgang (Stoa) 10 Ellen mit Brustwehr, darueber zweiter Turm mit Praechtraeumen und Bad; "wie der Pharos von Alexandria" | ~90 Ellen (47 m; 40,5 m) |
| Mariamne | 20 x 20 Ellen (10,5 m; 9 m), massiv 20 Ellen hoch | reichster Aufbau | 55 Ellen (28,9 m; 24,8 m) – Whiston druckt 50, der griechische Text hat 55 |

- Bloecke laut Josephus 20 x 10 x 5 Ellen aus weissem Stein, Fugen kaum sichtbar (uebertrieben, aber: grosse Quader mit
  Randschlag, hell).
- Erhalten: der massive Turmstumpf in der Zitadelle ("Davidsturm", Nordostturm), herodianische Quader. Wikipedia nennt
  die Mehrheit: Phasael; Hillel Geva (Ausgraeber der Zitadelle) und Ritmeyer: Hippikus (d). Die zwei anderen Tuerme sind
  nicht gefunden; ihre Reihenfolge und genaue Lage sind [?]. Josephus: alle drei an der Nordseite der alten Mauer, der
  Palast schliesst innen (suedlich) an.
- Palast (Bell. 5.176–182): rundum 30 Ellen (15,8 m) hoch ummauert, Tuerme in gleichen Abstaenden; zwei Hauptbauten mit
  Speisesaelen fuer je 100 Gaeste; viele Saeulenhallen, alle Hoefe gruen; Haine, lange Wege, tiefe Kanaele, Teiche mit
  Bronzefiguren als Wasserspeier, Taubentuerme. 66 n. Chr. von den Aufstaendischen verbrannt.
- Grabungen: Vom Oberbau fast nichts erhalten; gefunden ist das Podium – ein Raster aus Stuetzmauern mit Erdfuellung, 4–5 m
  ueber dem alten Boden –, Putzreste mit Malerei (Amiran/Eitan), ein Abwasserkanal nach Westen ins Hinnomtal, im Kishle
  hasmonaeische Mauern und herodianische Unterbauten. [G] Wikipedia Herod's Palace, Kishle (d).
- Ausdehnung: von der Zitadelle/Kishle im Norden bis zur heutigen tuerkischen Suedmauer westlich des Zionstors, entlang der
  westlichen Stadtmauer (heute armenisches Viertel). Zahlen widersprechen sich: ~305 x 55 m (Wikipedia: 1000 x 180 ft, d);
  ~330 x 130 m (Bahat/Broshi, Netzer – e); "fast das ganze armenische Viertel, ~500 x 150 m" (hebraeischer Pressebericht,
  a). Karte: x -729…-606, y -178…-565.
- Fuers Modell: Podium x -740…-610, y -215…-560 (ca. 130 x 345 m), Mitte (-675,-390); zwei Wohnfluegel im Norden und Sueden,
  Garten dazwischen. [R]
- Hier (nicht in der Antonia) sitzt nach heutiger Mehrheit das Praetorium des Pilatus. [R] Wikipedia (d).
- Kasernen/Lager "Camp" noerdlich davor und Hof: nicht gefunden.

### 3.2 Hasmonaeerpalast, Xystus, Rathaus, Archiv

| Bau | Was man weiss | Lage fuers Modell | Sicherheit |
|---|---|---|---|
| Hasmonaeerpalast | Josephus: am Ostrand der Oberstadt, ueber dem Xystus, mit Blick in den Tempel (Ant. 20.189–190; Bell. 2.344); um 30 Stadtquartier des Herodes Antipas (Lk 23,7 – Verhoer vor Herodes, Deutung). Nicht gefunden | ~(-250,-180) ±60 | [J]; Lage [R] |
| Xystus | offener Platz/Saeulenhof (Gymnasium) im Tal unterhalb des Hasmonaeerpalasts, durch die Bruecke mit dem Tempel verbunden. Nicht gefunden | ~(-170,-110) ±50 | [J]; Lage [R] |
| Rathaus (Bule) | zwischen Xystus und Tempel-Westhalle, an der Ersten Mauer (Bell. 5.144). Vorschlag (Bahat): die herodianische Halle neben dem Wilsonbogen ("Freimaurerhalle") – nicht gesichert | ~(-115,-85) ±30 | [J]; Gleichsetzung [R] (e) |
| Archiv | 66 n. Chr. zusammen mit dem Haus des Hohenpriesters Ananias und den Palaesten von Agrippa und Berenike angezuendet (Bell. 2.426–427); 70 n. Chr. genannt mit Akra, Rathaus und Ophel (Bell. 6.354) – also am Uebergang Oberstadt/Tal nahe dem Rathaus | nicht gefunden | [J]; Lage [?] |
| Palast der Helena von Adiabene | "mitten in der Akra" (Unterstadt). Kandidat: Grossbau im Givati-Parkplatz. Bau erst um 40–50 n. Chr. – fuer 30 weglassen | (-66,-388) | [G] Bau, Gleichsetzung [R] |
| Oberer Markt | Josephus nennt die ganze Oberstadt so; ein Marktplatz ist nicht gefunden | – | [J]; [?] |

### 3.3 Haus des Hohenpriesters (Hannas / Kaiphas)

Josephus: Das Haus des Hohenpriesters Ananias (66 n. Chr.) stand in der Oberstadt (Bell. 2.426). Ein Haus des Kaiphas ist
nicht gefunden. Kandidaten:

| Ort | x | y | Dafuer | Dagegen | Art |
|---|---|---|---|---|---|
| Armenisches Kloster St. Erloeser ("Haus des Kaiphas"), vor dem Zionstor | ~-570 | ~-620 | Kuppe der Oberstadt; Grabung Broshi 1971–72: reiche Haeuser des 1. Jh. mit Wandmalerei. Murphy-O'Connor: "viel wahrscheinlicher auf der Hoehe" | Zuweisung an Kaiphas ist spaete Tradition; laut Pixner erst Kreuzfahrerzeit | [T] + [G] reiches Viertel (a) |
| St. Peter in Gallicantu, Osthang des Zionsbergs | ~-320 | ~-720 | Pilger von Bordeaux 333: Haus des Kaiphas am Weg von Siloah auf den Zion; Kirche 457; Felskeller, Stufenweg daneben. Pixner dafuer | tiefe Hanglage ausserhalb des vornehmsten Viertels; Keller koennen alles Moegliche sein | [T] (d/a) |
| "Palatial Mansion" im Herodianischen Viertel | -309 | -312 | groesstes bekanntes Wohnhaus (600 m2), Blick auf den Tempel, viele Ritualbaeder = Priesterhaus. Avigad: vielleicht Hohepriesterpalast; Ritmeyer: Haus des Hannas (Joh 18,13) | reine Vermutung, keine Inschrift; nie als Fachaufsatz begruendet (a) | [R] Ritmeyer-Blog 28.8.2012, 13.7.2022 (d) |

Stand: keine Einigkeit, kein Beleg. Die Mehrheit der Archaeologen sucht das Haus in der Oberstadt auf dem Westhuegel
(Zionsberg-Kuppe oder Herodianisches Viertel); Gallicantu gilt eher als Pilgertradition. Das Modell kann beim Zionsberg
bleiben (Annahme), sollte den Bau aber wie die ergrabenen Priesterhaeuser gestalten (Hof, zwei Geschosse, Flachdach).
Mehr dazu: recherche-tempel-passah.md, Abschnitt 5.

Obergemach (Coenaculum) (-596,-710): Der heutige Saal ist gotisch (Kreuzfahrer-/Franziskanerzeit); die Tradition des
Ortes reicht ins 4. Jh. (Pilger von Bordeaux, Epiphanius); Pixner hielt den Unterbau fuer eine judenchristliche Synagoge,
was bestritten ist. [T] Wikipedia Cenacle (d). Ein Haus des 1. Jh. ist dort nicht nachgewiesen.

### 3.4 Theater und Hippodrom

- Josephus, Ant. 15.268: Herodes baute "ein Theater in Jerusalem" und "ein sehr grosses Amphitheater in der Ebene" (d).
  Bell. 2.44 / Ant. 17.255: ein Hippodrom, Lage "suedlich" des Tempels (d).
- Gefunden ist NICHTS davon. "Das Theater, das Herodes baute, ist noch nicht gefunden" (Segal, Theatres in Ancient
  Palestine, a). Vorschlaege: Schick 1886 Abu Tor (suedlich des Hinnom); Patrich (IEJ 2002): ein Holzbau, daher keine
  Reste (a). Die Plaetze im Holyland-Modell (Theater in der Oberstadt, Hippodrom im Sueden) sind freie Setzung.
- Fuers Modell: weglassen oder hoechstens ein unauffaelliger Holzbau; nichts davon im Film benennen. [J]/[?]

### 3.5 Antonia

- Josephus (Bell. 5.238–246) [J] (d): an der Ecke von West- und Nordhalle des Tempels; auf einem 50 Ellen hohen Fels, rundum
  steil, Fels mit glatten Platten verkleidet; davor 3 Ellen hohe Mauer; Baukoerper 40 Ellen hoch; innen wie ein Palast
  (Hoefe, Baeder, Truppenplaetze); vier Ecktuerme: drei zu 50 Ellen (26 m; 22,5 m), der suedoestliche 70 Ellen (36,8 m;
  31,5 m), mit Blick ueber den ganzen Tempel; Abgaenge zu beiden Hallen. Besatzung: eine Kohorte (griech. tagma; Whistons
  "legion" ist falsch).
- Befund [G]: Felsplateau der Umariyya-Schule, ~120 m (O–W) x 45 m (N–S) (Ritmeyer-Blog 5.2.2018, d). Suedliche Felswand
  ~93 m lang, bis 12 m hoch (Netzer 2007 nach Wikipedia, d); westliche Felswand 9,75 m hoch; in der Suedwand Balkenloecher
  der Tempel-Nordhalle und Reste der Verkleidung (Ritmeyer-Blog 21.1.2015, d). Vom Bau selbst ist nichts erhalten (Titus
  liess ihn schleifen, Bell. 6.93, 6.149). Josephus' "50 Ellen Fels" ist uebertrieben.
- Rekonstruktionen [R]: Netzer ~86 x 86 m?/Ecktuerme 19 x 19 m, 23 m hoch, SO-Turm 22 x 22 m, 28 m hoch (so Wikipedia, d –
  die 86 m passen nicht zum 45 m tiefen Fels, Zahl pruefen); Murphy-O'Connor/Benoit: 112 x 40 m Aussenmass, kleine
  Besatzung. Ritmeyer: Offiziere oben auf dem Fels, Mannschaftslager noerdlich davon bis zu einer Felswand ~60 m weiter
  noerdlich, Struthion-Teich mit geschuetzt.
- Der "Lithostrotos" unter dem Zionsschwestern-Kloster ist hadrianisch (Benoit), nicht das Pflaster des Pilatus.
- Fuers Modell: Rechteck x -155…-35, y 245…290 auf dem Felssockel (Oberkante Fels ~10–12 m ueber dem Tempelhof), Bau
  ~21 m hoch, drei Tuerme ~26 m, SO-Turm ~37 m. Mitte (-95,268).

### 3.6 Teiche und Wasser

| Objekt | x | y | Groesse | Um 30 vorhanden? | Sicherheit | Quelle |
|---|---|---|---|---|---|---|
| Bethesda, Nordbecken | ~40 | ~400 | 53 x 40 m (andere: 40 x 50 m) | ja (Staumauer evtl. 8. Jh. v. Chr.) | [G] | Suchauszuege (a); Wikipedia (d) |
| Bethesda, Suedbecken | ~45 | ~350 | 47 x 52 m, ~13 m tief; Damm dazwischen ~6 m breit. "Fuenf Hallen" (Joh 5,2) = vier Seiten + Damm; Saeulen sind NICHT gefunden. Gibson: Suedbecken als grosses Ritualbad mit Stufen. Lag um 30 ausserhalb der Mauern. Kleine Heilbaeder oestlich davon | ja (um 200 v. Chr.) | [G] Becken; Hallen [J] | ebenda; WP-Koordinate (41,376) |
| Teich Israel (Birket Israil) | ~100 | ~292 | 109,7 x 38,4 m, sehr tief; direkt vor der Nordmauer des Tempelbergs | UNSICHER: herodianisch (aeltere Sicht, Ritmeyer, Karte) oder erst spaetroemisch/omaijadisch (Gibson) | [G] Becken; Datierung offen | Wikipedia Birket Israel (d) |
| Struthion-Teich | ~-180 | ~275 | 52 x 14 m, NW–SO, 4,5–6 m tief, offen (Gewoelbe erst hadrianisch), Stufen an beiden Laengsseiten; im Graben nordwestlich der Antonia | ja (herodianisch, evtl. hasmonaeisch) | [G] | Wikipedia Struthion Pool (d); WP-Koordinate (-167,255) |
| Hiskia-Teich = Amygdalon / "Tuermeteich" | -595 | -91 | 73 x 43 m | ja (Josephus Bell. 5.468 fuer 70; gilt als herodianisch oder aelter); liegt ~150 m suedlich von Golgatha, AUSSERHALB der Zweiten Mauer | [G]; Datierung [R] | Wikipedia Hezekiah's Pool (d) |
| Mamilla-Teich | -1405 | -25 | 89 x 59 m, 5,8 m tief | unsicher: herodianisch (aeltere Sicht) oder byzantinisch (neuere) | [G]; Datierung offen | Wikipedia Mamilla Pool (d) |
| "Schlangenteich" | ? | ? | Josephus Bell. 5.108: bei den "Denkmaelern des Herodes". Gleichsetzung offen: Mamilla oder Sultansteich | [J] | Lage [?] | Josephus (d) |
| Sultansteich (Hinnomtal) | -850 | -684 | heutiges Becken ~67 x 170 m ist mittelalterlich/osmanisch. Um 30 stand hier eine Bruecke/ein Damm, ueber den der untere Aquaedukt das Tal querte | Becken nein, Bruecke ja | [G]/[R] | Wikipedia Sultan's Pool (d) |
| Gihon-Quelle | 94 | -548 | Quelle im Kidronhang, ausserhalb der Mauer; Wasser durch den Hiskia-Tunnel (533 m) nach Siloah | ja | [G] | Wikipedia (d) |
| Siloah, Becken am Tunnelausgang | -38 | -832 | Bliss/Dickie 1896: fast quadratisches Becken mit Saeulenumgang und Doppeleingang; daneben Treppe mit 34 Stufen, 6,7–8,2 m breit. Ritmeyer und Szanton (2024) halten DIESES fuer den Siloah-Teich des Johannes-Evangeliums | ja | [G]; Deutung offen | Ritmeyer-Blog 23.2.2007, 15.1.2024 (d) |
| Siloah, grosses Stufenbecken (Fund 2004, Birket el-Hamra) | ~-10 | ~-890 | Reich/Shukron 2004: Stufenseite 69 m (225 ft) lang; 3 x 5 Stufen mit Absaetzen; leicht trapezfoermig; Putzphase mit Muenzen Alexander Jannaeus (103–76 v. Chr.), spaeter Steinstufen; ~625 m ue. M., tiefster Punkt der Stadt; ~64 m vom Becken am Tunnelausgang. Grabung 2023/24 der ganzen Flaeche: Stufen nur an der Ostseite, im Westen KEINE – also eher Speicherbecken mit einer Stufenfront als allseitig gestuftes Bad | ja | [G]; Position abgeleitet ±25 m (Karte (-16,-901), ~60 x 50 m) | Wikipedia Pool of Siloam (d); Ritmeyer 15.1.2024 (d) |
| "Teich Salomos" (Bell. 5.145) | ~70 | ~-840 | von Josephus an der Ostbiegung der Mauer genannt; Gleichsetzung offen (Szanton: = grosses Stufenbecken) | [J] | Lage [?] | – |

Aquaedukte:
- Unterer Aquaedukt: von den Salomonischen Teichen bei Bethlehem, ~21 km, Gefaelle ~1 m je km (765 → ~738 m), gilt als
  hasmonaeisch; also um 30 in Betrieb. [G] Hadashot 126 (2014) (a). In der Stadt: Querung des Hinnomtals beim Sultansteich,
  dann am West- und Suedhang des Zionsbergs entlang, an der Ostkante des Westhuegels (Ostrand des heutigen Juedischen
  Viertels) nach Norden und ueber die Bruecke am Wilsonbogen in den Tempelberg (Wikipedia Wilson's Arch, Sultan's Pool, d).
  Punktfolge aus der Karte (schematisch, ±40 m): (-860,-650) → (-760,-830) → (-640,-940) → (-420,-870) → (-360,-820) →
  (-330,-550) → (-235,-460) → (-165,-310) → (-155,-150) → (-95,-75). Offener oder plattengedeckter Kanal am Hang, kein
  Bogenaquaedukt.
- Oberer Aquaedukt (zum Hippikus/Palast, vom Mamilla-Teich her): Josephus nennt nur "das Tor, durch das Wasser zum
  Hippikus gefuehrt wurde". Der gefundene Hochkanal ist Werk der Zehnten Legion (nach 70); ein herodianischer Vorgaenger
  wird vermutet (Ritmeyer-Blog 30.7.2010, d). [R]
- Pilatus baute einen Aquaedukt aus Tempelgeld (Bell. 2.175) – welcher, ist offen.
- Abwasser: grosser Kanal unter der Talstrasse im Tyropoeon, ueberwiegend hasmonaeisch (Wikipedia Jerusalem Water Channel, d).

### 3.7 Strassen

- Stufenstrasse Siloah–Tempelberg: ~600 m lang, 7,5–8 m breit, grosse Platten, Rhythmus zwei Stufen – langer Absatz – zwei
  Stufen; Abwasserkanal darunter; an der SW-Ecke unter dem Robinsonbogen hindurch und an der Westmauer entlang weiter nach
  Norden. WICHTIG: juengste Muenze unter dem Pflaster 30/31 n. Chr. – die Strasse ist fruehestens in den 30er Jahren
  gepflastert (Szanton/Uziel). Im Jahr 30 war sie im Bau oder ein aelterer, schlichterer Talweg. [G] Wikipedia Stepped
  street (d). Oberhalb des Siloah-Teichs Gabelung: ein Ast zum Tor, einer ueber die Treppe zum Becken; oestlich des Beckens
  eine parallele Nebenstrasse (Ritmeyer-Blog 23.2.2007, 11.9.2009, d).
  Linie fuers Modell (abgeleitet, ±30 m): (-45,-870) → (-70,-800) → (-95,-650) → (-100,-500) → (-100,-360) → (-75,-240)
  → Fuss der Westmauer nach Norden bis (-150,230) und weiter talauf Richtung Damaskustor.
- Strasse an der Westmauer: 8,5–10 m breit, Bordsteine, Laeden zu beiden Seiten (siehe faktencheck-tempel-recherche.md).
- Oberstadt: gepflasterte Gassen zwischen den Haeusern; an der Nordseite der "Palatial Mansion" eine "schmale Strasse"
  (Ritmeyer, d). Breite nicht gelesen; fuers Modell 2–3 m Gassen, 4–5 m Hauptwege (Annahme).
- Josephus: "enge Gassen, schraeg zur Mauer" im Viertel der Zweiten Mauer (Bell. 5.331); "Gassen" der Unterstadt
  (Bell. 6.354).
- Ein Strassenraster wie im spaeteren Aelia (Cardo) gab es um 30 NICHT; Cardo und Damaskustor-Platz sind 2. Jh. und spaeter.

### 3.8 Wohnviertel

- Herodianisches Viertel (Oberstadt, Ostkante, gegenueber dem Tempel; (-309,-312)): Avigad 1969–83, ~2 600 m2 freigelegt,
  mehrere Stadthaeuser der Priesteraristokratie. "Palatial Mansion": 600 m2, um einen gepflasterten Hof (~8 x 8 m), am Hang
  auf zwei Ebenen mit je zwei Geschossen, Empfangssaal mit weissem Stuck in Quaderimitation (darunter aeltere Fresken),
  Mosaikboeden ohne Figuren, Bad, mehrere Ritualbaeder (4 nach Wikipedia, 8 nach Ritmeyer), gewoelbte Vorratsraeume. 70
  n. Chr. mitten im Umbau zerstoert. [G] Wikipedia Herodian Quarter (d); Ritmeyer-Blog 13.7.2022 (d).
- Verbranntes Haus (Haus Kathros; ~(-230,-265), Tiferet-Israel-Strasse, e): nur das Untergeschoss erhalten, ~55 m2:
  kleiner gepflasterter Hof, vier Raeume, Kueche, Ritualbad; Oefen = Werkstatt (Raeucherwerk?); Holzbalkendecke im Brand
  eingestuerzt; Gewicht mit "Bar Kathros" (Priesterfamilie). [G] Wikipedia Burnt House (d).
- Zionsberg: weitere reiche Haeuser des 1. Jh. mit Malerei (Broshi; Grabung Gibson/Tabor "Priesterviertel", a).
- Unterstadt (Davidsstadt-Ruecken und Tyropoeon): dichter, einfacher; Josephus nennt aber auch dort Palaeste (Adiabene).
  Die Vorstellung "oben reich, unten arm" ist grob richtig, aber nicht scharf belegt. [R]
- Viertel innerhalb der Zweiten Mauer: Handwerk und Maerkte (Wolle, Schmiede, Kleider; Bell. 5.331). [J]

### 3.9 Graeber und Denkmaeler vor der Stadt

| Objekt | x | y | Groesse / Aussehen | Um 30? | Sicherheit | Quelle |
|---|---|---|---|---|---|---|
| Grabmal des Hohenpriesters Johannes (Hyrkan I., gest. 104 v. Chr.) | ~-560 | ~-60 | Denkmal nahe dem Amygdalon-Teich ("30 Ellen" davon der Belagerungsdamm, Bell. 5.468), vor der Ersten Mauer, westlich der Zweiten. Aussehen unbekannt | ja | [J]; Lage [R] ±80 m | Josephus (d) |
| "Grab der Herodes-Familie" (beim King-David-Hotel) | -1074 | -443 | Kreuzfoermige Anlage mit 5 Kammern aus feinen Quadern, Rollstein, 1. Jh. v. Chr.; Name ist Konvention. Josephus' "Denkmaeler des Herodes" lagen am Schlangenteich (Bell. 5.108); zweiter Kandidat: Rundbau in Opus reticulatum noerdlich des Damaskustors | ja | [G]; Zuweisung [R] | Wikipedia Herod's family tomb (d) |
| Grab der Benei Hezir (Kidron) | 353 | -172 | in ~15 m hohe Felswand gehauen, Fassade 6 m ueber dem Fuss, zwei dorische Saeulen je 3 m; 2. Jh. v. Chr. | ja | [G] | Wikipedia (d) |
| "Zacharias-Grab" (Kidron) | 352 | -196 | freigehauener Felswuerfel mit Pyramidendach, ~12 m hoch (e); wohl Nefesch der Benei Hezir | ja | [G] | Wikipedia Kidron Valley (d) |
| "Absalom-Grab" (Kidron) | 337 | -115 | ~20 m hoch, Felswuerfel mit ionischen Halbsaeulen und Kegeldach; Datierung "1. Jh. n. Chr." – um 30 moeglich, nicht sicher | wahrscheinlich | [G]; Datierung [R] | Wikipedia Tomb of Absalom (d) |
| Akeldama-Graeber / "Grab des Hannas" | -238 | -1063 | reich verzierte Felsgraeber am Suedhang des Hinnom nahe der Muendung ins Kidron; Ritmeyer (BAR 20:6, 1994) haelt das "Dreitor-Grab" fuer das Denkmal des Hannas (Bell. 5.506). Hannas lebte 30 noch – ein Familiengrab kann bestanden haben, sein Denkmal eher nicht | teilweise | [G] Graeber; Zuweisung [R] | BAR-Auszug (a); Ritmeyer-Blog (d) |
| Koenigsgraeber (Helena von Adiabene) | -588 | 1166 | erst um 50 n. Chr. | NEIN | [G] | Wikipedia (d) |
| Jason-Grab | -2107 | -540 | hasmonaeisch, Pyramidendach; weit westlich | ja | [G] | Wikipedia (d) |
| Graeber allgemein | – | – | Ring von Felsgraebern rund um die Stadt, besonders im oberen Kidron (Norden), am Oelberg, im Hinnom; Eingaenge klein, oft mit Vorhof | ja | [G] | Wikipedia Kidron Valley (d) |

## 4. Golgatha und das Grab

Hoehen und Steinbruchtiefe stehen ausfuehrlich in recherche-gelaende.md (Zeilen 169–217). Hier nur Lage und Gestalt.

| Punkt | Befund | Sicherheit | Quelle |
|---|---|---|---|
| Steinbruch | Das ganze Gelaende der Grabeskirche, der Erloeserkirche und des Muristan war ein Meleke-Steinbruch der Eisenzeit (Gibson/Taylor 1994: 10.–8. Jh. v. Chr.; andere: 8.–7. Jh.), unregelmaessig, mit Stufen, Waenden und Hoehlen | [G] | Wikipedia CHS, Calvary (d); Taylor NTS 1998 (a) |
| Ausdehnung | "etwa 200 x 150 m" – nur in einem Forenbeitrag gesehen, ohne Beleg (a, schwach). Sicher ist: Steinbruchspuren von der Helena-/Vartan-Kapelle bis unter die Erloeserkirche (~120 m N–S) und in den Muristan. Flaechenangabe aus Gibson/Taylor: nicht gefunden | [?] | – |
| Tiefe | oestlich der Helena-Kapelle ueber 12 m; in der Rotunde nur wenige cm bis 2 m; Pressemeldung zur Grabung Stasolla: Hohlraeume ~6 m | [G] | Suchauszuege (a) |
| Aufgabe | laut Corbo bis ins 1. Jh. v. Chr. genutzt, dann verfuellt und mit rotbrauner Erde bedeckt → Garten/Obstgarten; dazu Graeber in den Waenden | [G] | Suchauszug (a) |
| Grabung 2022–25 (Stasolla, Sapienza Rom) | unter dem Kirchenboden Steinbruchsohle, darueber Anbauschicht; Pollen/Samen von Oelbaum und Weinrebe; niedrige Trockenmauern als Beetgrenzen (Presse); "so muss es im 1. Jh. ausgesehen haben" | [G], bisher nur Vorberichte | Suchauszuege (a) |
| Golgatha-Fels | stehengelassener Felssporn im Steinbruch (schlechter, rissiger Stein). Sichtbarer Rest ~7 x 3 m, 4,8 m hoch; Kuppe ~5 m ueber dem Kirchenboden, ~11–13 m ueber der Steinbruchsohle im Osten. Taylor: fuer drei Kreuze zu klein – "Golgotha" hiess das ganze Gelaende, die Kreuzigung lag eher etwas suedlich, naeher an der Strasse | [G] Fels; Deutung [R] | Wikipedia Calvary (d); Taylor (a) |
| Grab Jesu (Aedicula) | Felsgrab; bei der Restaurierung 2016/17 die urspruenglichen Kalkfelswaende bestaetigt. Lage: ~40–45 m westnordwestlich des Felsens (Catholic Encyclopedia: Golgatha 140 ft = 43 m suedoestlich des Grabes und 4 m hoeher). Versatz fuers Modell: dx ~ -38, dy ~ +17 | [G]/[T] | Wikipedia CHS (d); CE (a) |
| Kokhim-Grab ("Grab des Josef von Arimathaea") | am Westrand der Rotunde, ~15–20 m westlich der Aedicula (e): Kammer mit urspruenglich 6 Schiebegraebern, 1. Jh. – Beleg, dass hier bestattet wurde, also ausserhalb der Stadt | [G] | Wikipedia CHS (d) |
| Abstand zur Zweiten Mauer | ~95 m (Variante B, abgeleitet); die Mauer selbst ist nicht gefunden | [R] | Karte |
| Abstand zum Gennath-Tor | ~260 m Luftlinie nach SSO (abgeleitet aus (-545,58) und (-405,-165)) | [R] | – |
| Abstand zur Ersten Mauer (Nordlinie) | ~230 m; zum Herodespalast (Praetorium) ~300–350 m | abgeleitet | – |
| Strasse | Joh 19,20: "nahe bei der Stadt", viele lasen die Tafel → an einem Weg. Ein ergrabenes Strassenstueck gibt es nicht. Naheliegend: Weg vom Gennath-Tor nach Nordwesten durch die Gaerten, vorbei am Tuermeteich und am Johannes-Grabmal | [J]; Weg [?] | – |

Bild fuers Modell: verlassene, unregelmaessige Steinbruchmulde westlich der Zweiten Mauer, teils mit Erde gefuellt und
bepflanzt (Oelbaeume, Reben, kleine Beete mit Trockenmauern), in den Felswaenden Grabeingaenge; am Ostrand ein ~5 m (zur
Mulde hin bis ~12 m) hoher heller Felsstumpf; ~40 m westlich davon das Grab in einer Felswand. Suedlich der Tuermeteich.

Gartengrab (nur als Tradition): ~(-510,655), ~600 m noerdlich der Grabeskirche vor dem Damaskustor. 1867 entdeckt, seit
Conder/Gordon (1883) als Golgatha/Grab gedeutet ("Schaedelhuegel"). Barkay: Grab der Eisenzeit (8.–7. Jh. v. Chr.), keine
Merkmale des 1. Jh. Kein Fachvertreter haelt es heute fuer das Grab Jesu. [T] Wikipedia Garden Tomb (d).

## 5. Haeuser und Aussehen

| Thema | Befund | Sicherheit | Quelle |
|---|---|---|---|
| Hausgroessen | reich: 200–600 m2 (Palatial Mansion 600 m2; Pressebericht: einzelne bis 800 m2); einfach: Verbranntes Haus ~55 m2 Grundflaeche je Geschoss. Fuer die Masse der Haeuser gibt es kaum Befunde | [G] fuer die Oberstadt, sonst [?] | Wikipedia (d); JNS/Israel Hayom (a) |
| Geschosse | 2 (am Hang mit Untergeschoss 3 Ebenen); Josephus und Evangelien kennen Obergemaecher | [G]/[J] | Ritmeyer (d) |
| Grundform | Raeume um einen kleinen gepflasterten Innenhof; Zisterne und Ritualbad im Fels; Fenster klein, nach innen | [G] | Wikipedia (d) |
| Daecher | FLACH: Holzbalken, darauf Aeste/Rohr und gestampfter Lehm-Kalk-Estrich; begehbar, mit Bruestung (Dtn 22,8; Mk 2,4; Apg 10,9). Im Verbrannten Haus lagen die verkohlten Deckenbalken | [G]/[J] | Wikipedia Burnt House (d) |
| Rote Ziegeldaecher | Deine Annahme stimmt: Fuer Wohnhaeuser vor 70 sind in Jerusalem KEINE Dachziegel belegt. Einzige fruehe Ziegel: 16 Bruchstuecke des 2. Jh. v. Chr. vom Givati-Parkplatz (seleukidischer Bau, evtl. Akra) – ausdruecklich als Ausnahme und Bruch mit der Ortssitte beschrieben. Ziegel in Menge kommen erst mit der Zehnten Legion nach 70 (gestempelte Ziegel). Die roten Daecher des Holyland-Modells (Entwurf 1962–66) sind ueberholt (e). Also: keine roten Daecher; hoechstens Tempelhallen/Palast mit Holzdach – auch dort kein Ziegelbeleg | [G] (Negativbefund) | Vukosavovic u. a., JHP 6 (2022); Haaretz 6.12.2023; IAA-Bericht Legionsziegel (alle a) |
| Stein | Meleke: frisch gebrochen reinweiss, weich; haertet an der Luft und wird hellgolden bis gelblich, auch rosa bis gebrochen weiss. Mizzi hilu (duennbankig, hell), Mizzi ahmar (roetlich) und Mizzi yahudi (grau, hart) fuer Pflaster und Schwellen. Um 30 war viel Herodianisches erst 20–50 Jahre alt: hell, cremeweiss bis honigfarben, nicht grau | [G] | Wikipedia Meleke, Jerusalem stone (d) |
| Putz | innen Kalkputz, Stuck in Quaderimitation (weiss), Fresken (rot, gelb, schwarz, gruen) in reichen Haeusern; aussen wohl Bruchstein/Quader, teils geweisst (nicht belegt) | [G] innen; aussen [?] | Ritmeyer (d) |
| Strassen | siehe 3.7 | | |
| Dichte | Oberstadt dicht bebaut, Haus an Haus, mit Gassen; Unterstadt noch dichter. Flaeche innerhalb Erster + Zweiter Mauer (ohne Tempelberg): groessenordnungsmaessig 90 ha (Broshi: Stadt zur Zeit Herodes' ~90 ha, vor 66 mit Neustadt ~180 ha – e) | [R] | (e) |
| Einwohner, Alltag | Schaetzungen streuen stark: Geva (2014, "minimalistisch") ~20 000; Jeremias 25 000–30 000 (e); Broshi ~40 000 (Herodes) bis 80 000 (vor 70); Levine 60 000–70 000; Wilkinson ~75 000. Fuer 30 n. Chr.: 20 000–50 000 | [R] | Suchauszuege (a) |
| Einwohner an Pessach | Josephus: 255 600 Laemmer → 2,7 Mio. Menschen (Bell. 6.422–427) – nicht glaubhaft. Forschung: von ~125 000 Pilgern (Jeremias, e) bis 300 000–500 000 (Sanders, e). Ehrlich sagbar: ein Mehrfaches der Einwohnerzahl, Zeltlager rings um die Stadt (Bezetha, Oelberg) | [J]/[R] | recherche-tempel-passah.md 3.1 |
| Bezetha / "Neustadt" um 30 | Josephus: vor Agrippa "ganz nackt" (unbefestigt); entstanden, weil die Stadt "nach und nach ueber die alten Grenzen kroch"; Holzmarkt dort (Bell. 2.530). Noch im Jahr 70 war die Neustadt beim Johannes-Grabmal "nicht stark bewohnt" (Bell. 5.260); vor der Dritten Mauer lagen Gaerten mit Hecken und Graeben (Bell. 5.57). Archaeologie: nur "duerftige Baureste" im Nordosten; Beginn als Pilgerlager auf dem Bezetha-Huegel (Geva/Bahat nach GIS-Studie zur Dritten Mauer, a). Dazu Steinbrueche (Zedekia-Hoehle, ~2 ha, Eingang 150 m oestlich des Damaskustors) | [J]/[G] | Josephus (d); Suchauszug (a); Wikipedia (d) |
| → fuers Modell | noerdlich von Tempel und Antonia nur lockere Vorstadt: einzelne Hoefe und Werkstaetten an den Wegen nach Norden und um Bethesda, Viehmarkt, Holzmarkt, Gaerten, Olivenhaine, Steinbrueche, Graeber; an Pessach Zelte. Keine geschlossene Stadt | Annahme | – |
| Bethanien | Lazarus-Grab ~(1960,-700) (e; WP-Koordinate des heutigen Ortes: (2749,-887)); Suedosthang des Oelbergs; Joh 11,18: 15 Stadien (~2,8 km) von Jerusalem | [T]/[J] | Wikipedia Bethany (d) |
| Bethphage | (1457,-89) Franziskanerkirche; Osthang des Oelbergs, zwischen Gipfel und Bethanien. Lage des antiken Dorfs nicht ergraben | [T] | Wikipedia Bethphage (d) |

## 6. Freie Karten und Bilder

| Datei | Lizenz | URL | Bemerkung |
|---|---|---|---|
| Jerusalem in the First Century CE.svg (Mariamnei) | CC0 | https://upload.wikimedia.org/wikipedia/commons/1/15/Jerusalem_in_the_First_Century_CE.svg (Seite: https://commons.wikimedia.org/wiki/File:Jerusalem_in_the_First_Century_CE.svg) | geladen und ausgewertet (254 kB, Vektor, mit Massstab 0–400 m). Drei Mauern, Tore, Teiche, Aquaedukte, Stufenstrasse. Massstab im Stadtkern brauchbar (±30 m), ausserhalb schematisch. Beste freie Vorlage |
| Jerusalem at Jesus time EL.png (Pvasiliadis) | CC BY-SA 3.0 | https://upload.wikimedia.org/wikipedia/commons/5/55/Jerusalem_at_Jesus_time_EL.png | griechisch beschriftet; nicht angesehen (Server-Drosselung) |
| 1865 Ordnance Survey of Jerusalem | gemeinfrei | liegt schon in quellen/extern | Grundlage fuer alle Lagen |
| George F. Cram, Ancient Jerusalem New Testament period | gemeinfrei | https://commons.wikimedia.org/wiki/File:George_F._Cram,_Ancient_Jerusalem_New_Testament_period_(FL45582201_3918152).jpg | 19. Jh., Forschungsstand veraltet (Zweite Mauer, Akra); nicht angesehen |
| Putzger – Jerusalem.jpg | gemeinfrei | https://commons.wikimedia.org/wiki/File:Putzger_-_Jerusalem.jpg | alter Schulatlas, veraltet; nicht angesehen |
| Model of Jerusalem in the Late Second Temple Period (5540487348).jpg (Dan Lundberg) | CC BY-SA 2.0 | https://commons.wikimedia.org/wiki/File:Model_of_Jerusalem_in_the_Late_Second_Temple_Period_(5540487348).jpg | Foto des Holyland-Modells (1:50, Avi-Yonah 1962–66, zeigt Zustand 66 n. Chr. MIT Dritter Mauer; Ziegeldaecher, Theater, Hippodrom sind dort Setzung); nicht angesehen |
| Jerus-n4i.jpg (Juan R. Cuadra) | gemeinfrei | https://commons.wikimedia.org/wiki/File:Jerus-n4i.jpg | Holyland-Modell, Tempel; nicht angesehen |

Nicht frei, aber massgeblich (nur zum Nachschlagen): Bahat, Illustrated Atlas of Jerusalem (Karte "Second Temple
Period"); Geva in NEAEHL 2 (1993) S. 718 (Karte mit Zweiter Mauer ab Gennath); Ritmeyer, Jerusalem in the Year 30 A.D.
(Carta); Avigad, Discovering Jerusalem (1983).

## 7. Offene Punkte

- Gennath-Tor: Avigads eigene Lageangabe (Flaeche X-2, Plan) nicht gelesen; Position ±40 m.
- Zweite Mauer: kein Fund; Variante B ist Konvention, nicht Beleg.
- Wilsonbogen/Warrentor: Position nur abgeleitet; am OS-1865-Plan nachmessen.
- Steinbruch Golgatha: Flaeche und Rand nicht belegt gefunden (Gibson/Taylor 1994, S. 51–63 waere die Stelle).
- Herodespalast: Breite 55 oder 130 m – Quellen widersprechen sich; Netzer, Architecture of Herod (2006) pruefen.
- Teich Israel und Mamilla-Teich: Datierung offen; im Film nicht benennen.
- Stufenstrasse: im Jahr 30 noch nicht fertig gepflastert.
- Antonia: Wikipedia-Zahl "86 x 86 m" (Netzer) passt nicht zum Fels (120 x 45 m); pruefen.
- Hauszahlen, Gassenbreiten, Einwohner: nur Groessenordnungen.

## 8. Tabelle fuers Modell

x, y in m um den Felsendom (x Ost, y Nord). Groesse in m. Genauigkeit, wenn nichts dabeisteht: ±30 m.

| Objekt | x | y | Groesse | Sicherheit | Quelle |
|---|---|---|---|---|---|
| Hippikus / Turmstumpf Zitadelle | -700 | -195 | Stumpf ~21 x 17 (e); Josephus 13 x 13, 42 hoch | [G] Stumpf; Name strittig | Josephus; Geva; Anker Projekt |
| Phasael | ~-670 | ~-190 | 21 x 21, 47 hoch (Josephus) | [J]; Lage [?] | Josephus |
| Mariamne | ~-640 | ~-185 | 10,5 x 10,5, 29 hoch (Josephus) | [J]; Lage [?] | Josephus |
| Herodespalast (Podium) | -675 | -390 | ~130 x 345 (x -740…-610, y -215…-560); Mauer 15,8 hoch | [G] Podium; Umriss [R] | Wikipedia; Bahat/Broshi (e); Karte |
| Erste Mauer Nord | -700,-195 → -600,-175 → -405,-165 → -330,-165 → -295,-178 → -95,-75 | | 4–5 dick, 10–12 hoch (Annahme) | [G] Stuecke, Linie [R] | Avigad; Karte |
| Erste Mauer West | -700,-195 → -740,-240 → -740,-560 → -745,-735 → -765,-770 → -720,-795 → -665,-865 | | wie oben | [G]/[R] | Broshi, Bliss/Dickie; Karte |
| Erste Mauer Sued | -665,-865 → -625,-910 → -520,-900 → -430,-915 → -265,-955 → -90,-980 → -35,-1005 → -15,-965 | | wie oben | [G]/[R] | Bliss/Dickie; Karte |
| Erste Mauer Ost | 25,-885 → 35,-700 → 40,-550 → 55,-480 → 95,-390 → 175,-295 → 223,-185 | | wie oben | [R] | Karte; (e) |
| Zweite Mauer (Variante B) | -436,-154 → -450,150 → -469,431 → -367,501 → -293,500 → -61,276 | | 14 Tuerme | [R], kein Fund | Josephus; Karte; Ritmeyer |
| Gennath-Tor | -405 | -165 | einfache Oeffnung; ±40 | [G]/[R] | Avigad (a); Ritmeyer (d) |
| Essenertor | -665 | -865 | Durchgang 2,66 breit, Turm daneben; ±25 | [G] | Bliss/Dickie, Pixner (a) |
| Tor am Hippikus | -720 | -180 | ? ; ±40 | [J] | Bell. 5.284, 5.304 |
| Tor bei Siloah | -15 | -965 | ? | [G] (e) | Bliss/Dickie; Karte |
| Nordtor Zweite Mauer (= Damaskustor-Stelle) | -464 | 403 | ? | [R], schwach | Karte; WP |
| Schaftor | ~60 | ~310 | ? ; ±60 | [J]; Lage [?] | Joh 5,2 |
| Goldenes Tor / Schuschan | 146 | 99 | heutiger Bau 24 x 17 | [G]/[R] | WP |
| Doppeltor (Hulda) | 33 | -219 | 2 Durchgaenge | [G]; abgeleitet | faktencheck |
| Dreifachtor (Hulda) | 137 | -200 | | [G]; abgeleitet | faktencheck |
| Robinsonbogen | -69 | -217 | 15,2 breit, 15 Spannweite | [G] | Wikipedia |
| Barclay-Tor | -81 | -153 | | [G]; abgeleitet | Wikipedia; Ritmeyer |
| Wilsonbogen / Bruecke | -95 | -75 | 13 Spannweite; Bruecke nach W bis ~(-180,-95); ±20 | [G]; abgeleitet | Wikipedia |
| Warrentor | -105 | -30 | ±20 | [G] | WP |
| Antonia | -95 | 268 | Fels 120 x 45; Bau ~21 hoch, Tuerme 26, SO-Turm 37 | [G] Fels; Bau [J]/[R] | Josephus; Ritmeyer |
| Struthion-Teich | -180 | 275 | 52 x 14, NW–SO | [G] | Wikipedia |
| Bethesda Nordbecken | 40 | 400 | 53 x 40 | [G] | (a) |
| Bethesda Suedbecken | 45 | 350 | 47 x 52, 13 tief | [G] | (a); Wikipedia |
| Teich Israel | 100 | 292 | 110 x 38 | [G]; um 30 unsicher | Wikipedia |
| Hiskia-/Tuermeteich (Amygdalon) | -595 | -91 | 73 x 43 | [G] | Wikipedia |
| Mamilla-Teich | -1405 | -25 | 89 x 59 | [G]; um 30 unsicher | Wikipedia |
| Sultansteich (um 30: Bruecke des Aquaedukts) | -850 | -684 | Tal ~70 breit | [G]/[R] | Wikipedia |
| Gihon-Quelle | 94 | -548 | – | [G] | WP |
| Siloah, Becken am Tunnelausgang | -38 | -832 | ~20 x 20 mit Umgang (e) | [G] | Anker Projekt; Bliss/Dickie |
| Siloah, grosses Stufenbecken | -10 | -890 | ~60 x 50, Stufenfront 69 lang (Ostseite); ±25 | [G] | Reich/Shukron; Karte |
| Stufenstrasse | -45,-870 → -70,-800 → -95,-650 → -100,-500 → -100,-360 → -75,-240 | | 7,5–8 breit, ~600 lang; um 30 im Bau | [G]; Linie abgeleitet | Wikipedia; Karte |
| Unterer Aquaedukt | -860,-650 → -760,-830 → -640,-940 → -420,-870 → -360,-820 → -330,-550 → -235,-460 → -165,-310 → -155,-150 → -95,-75 | | Kanal; ±40 | [G] Stuecke; Linie [R] | Karte |
| Hasmonaeerpalast | -250 | -180 | ? ; ±60 | [J]; Lage [R] | Josephus |
| Xystus | -170 | -110 | ? ; ±50 | [J]; Lage [R] | Josephus |
| Rathaus (Bule) | -115 | -85 | ? | [J]; Lage [R] | Josephus; Bahat (e) |
| Herodianisches Viertel / Palatial Mansion | -309 | -312 | Haus 600 m2; Viertel 2 600 m2 ergraben | [G] | Wikipedia; Ritmeyer |
| Verbranntes Haus | -230 | -265 | ~55 m2 | [G]; Lage (e) | Wikipedia |
| Haus des Kaiphas, Kandidat armenisch | -570 | -620 | ? | [T] | (a) |
| Haus des Kaiphas, Kandidat Gallicantu | -320 | -720 | ? | [T] | Wikipedia; (e) |
| Coenaculum | -596 | -710 | heutiger Saal mittelalterlich | [T] | Anker Projekt |
| Golgatha-Fels | -545 | 58 | Rest 7 x 3, 4,8 hoch; ~12 ueber Steinbruchsohle | [G]/[T] | Anker Projekt; Wikipedia |
| Grab Jesu (Aedicula) | ~-583 | ~75 | Felsgrab; 43 m WNW vom Fels | [G]/[T]; abgeleitet | CE (a) |
| Kokhim-Grab | ~-600 | ~78 | Kammer mit 6 Schiebegraebern | [G]; Lage (e) | Wikipedia |
| Steinbruch Golgatha | ~-545 | ~0 | mind. ~120 N–S; "200 x 150" unbelegt | [G]; Rand [?] | siehe 4 |
| Grabmal Johannes Hyrkan | -560 | -60 | ? ; ±80 | [J] | Bell. 5.259, 5.468 |
| Grab der Herodes-Familie | -1074 | -443 | 5 Kammern, Rollstein | [G]; Name [R] | WP |
| Absalom-Grab | 337 | -115 | ~20 hoch | [G] | WP |
| Grab der Benei Hezir | 353 | -172 | Felswand 15 hoch | [G] | WP |
| Zacharias-Grab | 352 | -196 | ~12 hoch (e) | [G] | WP |
| Akeldama / "Grab des Hannas" | -238 | -1063 | Felsgraeber | [G]; Name [R] | WP; Ritmeyer |
| Gethsemane | 407 | 144 | – | [T] | Anker Projekt |
| Gartengrab | -510 | 655 | – | [T], eisenzeitlich | Wikipedia; Lage (e) |
| Zedekia-Hoehle (Steinbruch), Eingang | ~-315 | ~420 | ~2 ha unter Tage | [G] | Wikipedia (150 m oestl. Damaskustor) |
| Bethphage | 1457 | -89 | Dorf | [T] | WP |
| Bethanien (Lazarus-Grab) | ~1960 | ~-700 | Dorf | [T]; Lage (e) | Joh 11,18 |
| Theater, Hippodrom | – | – | – | [J]; Lage [?] | Ant. 15.268; Bell. 2.44 |
| Koenigsgraeber, Dritte Mauer, Adiabene-Palast, Cardo, Damaskustor-Bau | – | – | – | um 30 NICHT vorhanden | – |
