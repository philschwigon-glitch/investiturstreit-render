# Entscheidungen und Annahmen (selbst getroffen, zum Prüfen)

Stufen: **belegt** (Quelle nennt es), **erschlossen** (aus Quellen/Befund abgeleitet), **angenommen** (frei gesetzt).

## Figuren (`code/gestalt.py`)
- Barfuß auf dem Tempelberg – belegt (Mischna Berakhot 9,5). Gilt für alle im Hof, auch Kaiphas und Priester.
- Soldaten auf den Dächern tragen Sandalen/Stiefel nicht erkennbar; sie sind barbeinig modelliert – angenommen.
- Männer: Tunika wadenlang, Mantel als Wurf oder Umhang; Frauen und Priester knöchellang, Frauen mit Schleier/Kopftuch –
  erschlossen (Funde Masada/Judäische Wüste, allgemeine Tracht), im Einzelnen angenommen.
- Streifen (clavi) an der Tunika nur an nahen Figuren – erschlossen (Textilfunde).
- Fransen (Zizit) nur angedeutet, nur an nahen Figuren – Vorgabe des Nutzers.
- Kopfbedeckung der Männer gemischt (bloßes Haar, Tuch) – angenommen; eine allgemeine Pflicht ist für die Zeit nicht belegt.
- Keine Gesichter – Stilvorgabe; zugleich Regel „kein gezeichnetes Gesicht von Kaiphas“.
- Kaiphas: weißes Leinen, Umhang, gewickelter Kopfbund, indigoblaue Schärpe – Leinen erschlossen (Priestertracht außerhalb des
  Opferdienstes), Schärpe und Form des Kopfbunds **angenommen**. Standort am Westrand des Hofs **angenommen**.
- Farbpalette der Menge: Naturtöne mit einzelnen kräftigen Mänteln (Krapprot, Indigo, Safrangelb, Grün) – erschlossen/angenommen.

## Kammer in der Antonia (`code/kammer.py`)
- Gewänder in der Antonia, in einem steinernen Raum, unter dem Siegel der Priester und Schatzmeister; der Burghauptmann zündet
  täglich die Lampe an; Herausgabe sieben Tage vor dem Fest, Rückgabe am Tag danach – belegt (Josephus, Ant. 18,90–95; 15,403–409).
- Größe des Raums (7 × 5 m), Quadermauerwerk, Balkendecke, Tür nach Osten, Sonne durch die Tür, Steinbank, Truhe, Lampenständer –
  **angenommen**.
- Ornat hängt auf einem Holzständer (statt gefaltet in einer Truhe) – **angenommen**, damit man die Teile erkennt.
- Teile des Ornats (blaues Obergewand mit Schellen und Granatäpfeln, Efod, Brustschild mit zwölf Steinen, Kopfbund mit Goldplatte) –
  belegt (Ex 28; Josephus, Ant. 3,159–178); Farben der Steine und Streifenfolge des Efod angenommen.
- Wer hinausgeht (ein Priester, ein Schatzmeister) und dass ein Offizier im Gang wartet – erschlossen aus Ant. 18,93; die Szene
  zeigt die Regel, nicht einen Vorgang an diesem Montag (da waren die Gewänder schon herausgegeben).
- Im Bild steht dazu klein: „Room, stand and furnishings assumed · vestments after Exodus 28 and Josephus“.

## Hof
- Wehrgang (0,75 m) hinter der Brüstung der Hallendächer, auf dem die Posten stehen – **angenommen**, damit sie über die Brüstung
  sehen; Posten auf den Hallendächern an Festen sind belegt (Josephus, Bell. 2,224; Ant. 20,106).
- Menge in Gruppen, Gasse für Gehende vor der Westhalle – angenommen.
- Sonnenstand: tiefe Morgensonne im Osten, 15° – angenommen (Tageszeit „Montagmorgen“ aus dem Sprechertext).

## Rückmeldung 7 (Fassung 4)
- Vorlauf 9 s statt 6 s; Videozeit = Tonzeit + 9,0. Kaiphas am Südrand Ost vor der Königlichen Halle (Standort angenommen).
- Gelände von Hand nach Grabungswerten, Orientierung an Ritmeyer. Keine Kennzeichnung je Element, höchstens einmal „Rekonstruktion“.
- Kammer der Gewänder: verdeckter Schnitt durch eine dunkle Maueröffnung.
- Menge (code/menge.py): Rundwege je Hof (Süd- und Nordhof), weil der innere Bezirk im Modell bis an die Osthalle reicht und ein
  Rundgang um ihn nicht frei ist. Wer der Kamera begegnen würde, wird beim Aufbau auf seiner Spur versetzt – nichts weicht im Bild aus.
- Tiefe: feste Nah-/Ferngrenze je Fahrt (Cam.tiefe) statt umgekehrter Fließkomma-Tiefe (die Grafikbibliothek bietet keine 32-Bit-Fließkomma-Tiefe).

## Tempel nach den geprüften Quellen (9.12.2026, Rückmeldungen 12 und 13)

- **Lage des Bezirks**: 63 Ellen (33 m) nach Westen gerückt – Ostrand 116 Ellen nach der Recherche des Nutzers (zuerst 40 Ellen nach Ritmeyers Planbild). Grund: im Osten blieb zu
  wenig Raum (Middot 2,1: Osten zweitgrößter Abstand). Die Menge kann jetzt um den ganzen Bezirk gehen (Middot 2,2).
- **Kammerring** im Norden und Süden (24 Ellen tief) mit Torhäusern nach Bell. 5,201–203; Form der Bauten nach Ritmeyers Modell.
- **Haus**: Oberkante 100 Ellen über dem Priesterhof einschließlich Fundament (Middot 4,6); Kammerzone bis 60 Ellen, schmalerer Oberbau
  (Bell. 5,220–221). Breite des Oberbaus 32 Ellen = Schiff und zwei Mauern (ANNAHME).
- **Gold** ist im Renderer ein Metall (Glanzlicht der Sonne, Spiegelung des Himmels); jede Goldplatte ist um wenige Grad anders geneigt.
  Alles andere im Bild rechnet wie zuvor – der Look der Testfahrt bleibt (A/B am Testfahrt-Blick geprüft).
- **Schranke** steht dicht vor den Stufen (Chel 10 Ellen; Recherche des Nutzers).
- **Königliche Halle**: Flachdach (Ant. 15,412; Peleg-Barkat 2018) – das Ziegeldach nach dem Referenzbild ist wieder entfernt.
- **Mauerwerk**: jeder Quader mit glattem Randschlag und erhabenem Spiegel als Form (9 cm Rand, 5 cm Vorsprung), Lagen wechseln leicht im Ton.
- **Stände**: siehe `faktencheck.md`, Abschnitt E.

## Ein System je Bauteil (Rückmeldung 16)
Innerer Bezirk und Haus nach Middot (zwölf Stufen zum Chel, Öffnung der Vorhalle 40 × 20, Tor 20 × 10, Zellen bis 51 Ellen, Schranke
0,875 m mit dreizehn Durchlässen); Josephus für Gold, Vorhang, Spieße, Torhäuser, Nikanortor und die Außenbauten. Königliche Halle:
Flachdach, Höhe nach Josephus (über 50 Fuß, Mittelschiff doppelt). Mauerwerk: Spiegel 1,5 cm, Lagen 1 m, Rücksprung 4 cm.
Begründungen: `faktencheck.md`, Abschnitt H.

## Rueckmeldung 17 (Regieentscheidungen und Umsetzung)

- Heiligtum, Aufgang, Schranke durchgehend nach Middot; Josephus nur fuer die Oberflaeche (Gold, Spiesse, Weinstock, Vorhang, Torhaeuser, Nikanortor).
- Koenigliche Halle: Flachdach bleibt; Hoehe und Saeulen nach Josephus / Ritmeyer 1989. Alternative (Peleg-Barkat) steht in faktencheck.md, Abschnitt H; nicht selbst gelesen.
- Quader: Bosse 5 cm als lesbare Form (ANNAHME, belegt sind 1 bis 1,5 cm), Ruecksprung 4 cm je Lage.
- Ostmauer niedriger mit Schuschan-Tor, Weststrasse rund 8,5 m mit 21 Laeden 3 x 3 m: kommt mit dem Gelaende-Baustein.
- Umgesetzt: a) Staende am Nordrand des Mittelschiffs (Wechseltische mit Muenzstapeln und Waage, Kaefigstapel), Pferche am Suedrand, ein Tisch nah vor der Kamera. Aufstellung ANNAHME.
  b) Obergaden der Halle als Wand mit rechteckigen Fenstern zwischen Pilastern (Fenstermass ANNAHME), keine obere Saeulenordnung mehr.
  d) Quaderhaut mit Lagen von zwei Ellen an Kammerring, Mauern, Torhaeusern und Haus (Fugenbild ANNAHME), Brustwehr auf Ring und Torhaeusern, Laibungen der Tore dunkel.
     Goldspiesse stehen nur auf dem Haus: die Quellen nennen sie nur dort (Bell. 5,224; Middot 4,6).
  c) Menge: Gruppenflecken mit freiem Pflaster, Trauben an den 13 Durchlaessen der Schranke und den Hulda-Ausgaengen, Gehende in Zuegen mit Luecken. Zahl unveraendert 26 000.

### Gelaende-Baustein (Rueckmeldung 17 e und Regieentscheidung 3)

- Hoehen: unveraendert aus den echten Hoehendaten, Kidronsohle rund 60 m unter dem Hof. Neu ist nur die Lesbarkeit: gruener Talgrund, Haine bis in den Talgrund, Totale tief aus dem Tal.
- Stadt: Haeuser unregelmaessig gestreut, Grundmass 6 bis 20 m, sieben Formen in vier Drehungen, gewundene Gassen; Oberstadt mit grossen Hofhaeusern. Einzelne Haeuser bleiben ANNAHME.
  Ein Vorzeichenfehler in der Freihalteregel der Weststrasse hatte bisher alle Haeuser noerdlich der Suedwestecke geloescht; behoben.
- Vorplatz der Hulda-Treppen: Terrasse von 30 m Tiefe auf Quader-Stuetzmauer statt der 70 m tiefen Platte; zwei niedrige Bauten (Tauchbaeder) als ANNAHME.
- Ostmauer niedriger (Middot 2,4): Krone 10,9 m statt 15,6 m, Osthalle 16 statt 25 Ellen. Das Mass nennt keine Quelle: ANNAHME.
- Schuschan-Tor (Middot 1,3) in der Achse des Heiligtums; Torbau, Absatz und Treppe aussen sind ANNAHME.
- Weststrasse: 8,5 m breit mit Bordstein, 21 Ladenzellen von 3 x 3 m an der Mauer.
- Offen: Abgleich des Stadtgrundrisses und der Talprofile mit der Karte von 1865 im Einzelnen; Terrassen und Fels am Osthang; SW-Eckturm, Barclay-Tor, obere Strasse (faktencheck F).

## Rueckmeldungen 18 bis 20 (Umsetzung)

- Menge: 13 000 statt 26 000 (Vorgabe: etwa halbieren). Stehende in 64 Gruppenflecken, Trauben an den 13 Durchlaessen und den Hulda-Ausgaengen, Gedraenge in der Koeniglichen Halle; Gehende in Zuegen.
- Quaderhaut des Bezirks: warmer heller Kalkstein, glatte Quader von zwei Ellen Hoehe und 2 bis 5 m Laenge, Fuge 2 cm als Schattenlinie (Fugenbild ANNAHME). Fensteroeffnungen an Kammerring, Torhaeusern und Haus entfernt: kein Quellengrund.
- Halle: in jedem Joch Wechseltisch und Kaefigstapel am Nordrand, Pferch an Pferch am Suedrand, Kaeufer als feste Figuren an den Staenden (Aufstellung ANNAHME). Der Gang in der Blickachse der Kamera bleibt frei.
- Robinsonbogen: Pfeiler 5 m stark, Bogen 1,6 m, Treppe mit Bruestungen nach Sueden (Einzelformen ANNAHME, Skizze 03_Rundgang/04).
- Weststrasse: Haeuserzeile auf der Talseite direkt an der Strasse (Ritmeyer; Gestalt ANNAHME), Kaeufer und Passanten als feste Figuren.
- Antonia: Tiefe 62 m (groessere Lesart), Tuerme ueberragen den Bau (Bezugspunkt der 50 und 70 Ellen bei Josephus offen, ANNAHME).
- Totale: vom Hang des Oelbergs, 13 m ueber dem Boden; Dunst fuer weite Einstellungen auf 0,00028 gesenkt. Sonne und Farben sind die der Testfahrt (hof2.TAG).
- Offen: Abgleich mit der Karte von 1865 im Einzelnen, Fels und Terrassen am Osthang, Laufweg und PS1 bis PS4 nach `regie-0000-0127.md` (c00_hof.py ist noch Fassung 3, laeuft aber mit dem neuen Modell).

## Rückmeldung 21 und Fassung 4 der Eröffnung (c00_hof)
- Menge: Gehende in Trupps mit Seitenversatz bis ±1,8 m je Trupp (lockere Ströme statt Ketten), Truppabstand mindestens 1,6 m; die
  beiden Rundgänge um den Bezirk ohne Versatz. Stehende halten entsprechend mehr Abstand zu den Wegen.
- Halle: Käfigstapel und Schafpferch in der Blickachse; Totale vom Ölberg aus 34 m über dem Hang.
- Kamerareise PS1 als ein Zug: Südtor (Torhaus, Lage und Gestalt **angenommen**) → Stufenstraße im Tal (8 m breit nach der Grabung,
  Verlauf im Einzelnen **angenommen**, in Absätzen von 5 m) → über die Königliche Halle auf „court“ → Hof → Kaiphas → Posten der Osthalle.
  Flug im Tal rund 75 m/s (Regie wollte 25–35; folgt aus 9 s Vorlauf und 680 m Strecke).
- Kaiphas steht bei (86, −194): Südrand im Osten, 17 m vor der Königlichen Halle, Blick nach Nordnordosten; er schaut zur Osthalle hinauf.
- PS4 als ein Zug vom Turm der Antonia in den Südhof und auf das Dach der Osthalle; Schlussbild über die Schulter eines Postens auf Kaiphas.
- Noch nicht nach Regie: Hauptfamilie am Tor, Menschen auf der Stufenstraße und an Siloah, Bögen im Raum (stattdessen Karteneinschub),
  durchgehender Flug in PS2/PS3 (dort weiter Schnitte), Lämmer an Stricken, singende Gruppen, Schattenwurf der Speere als eigenes Motiv.
- Rückmeldung 22: a) Pferch mit Schafen steht direkt vor der Halle in den Einstellungen um Kaiphas. b) PS4 beginnt mit der Totale von
  Südosten über dem Kidrontal (Ostmauer, Goldfront in der Sonne) und fliegt über die Osthalle in den Südhof; die Antonia-Turmansicht entfällt.

## Rückmeldung 23
- Einstieg: Die Reise beginnt auf der Stufenstraße rund 270 m vor der Südmauer (nicht mehr am Südtor bei Siloah); Talflug 25–38 m/s mit
  weichem Anfahren. Das Südtor selbst ist damit nicht im Bild (Torhaus bleibt im Modell). Die Straße hat echte Stufen (≤ 20 cm).
- Menschen auf der Stufenstraße: 330, gut die Hälfte steigt hinauf, der Rest steht in Gruppen am Rand (Zahl und Aufstellung **angenommen**).
- PS2/PS3: vom Dach hinab zu Kaiphas in einem Zug mit PS1; Burg → Übersicht → Karte als ein Zug. Fünf Ortswechsel (Kammer hin und zurück,
  Kaiphas, Kammer, Totale) sind unvermeidbar: dort schiebt die Kamera nach vorn ins Dunkel und kommt in gleicher Richtung aus dem Dunkel.
- Posten: Kaiphas blickt zum Posten nördlich von ihm; die Dachfahrt läuft nach Süden und endet über der Schulter des Postens bei ihm.

## Rückmeldung 24
- Schnitte: PS1 läuft jetzt bis an den Turm der Antonia (39,5 s); in der Kammer ein Zug vom Gewand zur Tür; Burg → Übersicht → Karte ein Zug
  bis 61,1 s (die Ernennung des Hohenpriesters steht auf der Karte statt im Nahbild); PS4 ein Zug. Vier Ortswechsel bleiben (in die Kammer,
  aus ihr heraus, Karte → Kammer, Kammer → Totale): Schub nach vorn ins Dunkel, aus dem Dunkel weiter – kein harter Schnitt.
- Menge: 11 000 statt 13 000; im Südhof zwei statt drei Rundwege, fünf Spuren, Seitenversatz je Trupp – breite lockere Ströme;
  Gruppenflecken schärfer (freie Flächen dazwischen). Gehzyklus: Wippen verdoppelt, leichtes Pendeln des Rumpfs.
- Einstieg: bleibt auf der Stufenstraße 270 m vor der Südmauer. Vom Südtor bei Siloah sind es 680 m; mit 25–35 m/s bräuchte das rund
  24 s Vorlauf statt 9 s. Beides zugleich geht nicht – Entscheidung offen.
- Licht (nur in dieser Szene): Sonne wärmer (R ×1,10, B ×0,86), Himmelslicht ×0,86; eigene scharfe Schattenkarte auch in den Totalen;
  im Gegenlicht wird bis 28 % abgeblendet. Gold der Front heller (GOLD_M).
- Karten erscheinen in 0,12–0,14 s (vorher langsame Blende, die wie ein grauer Kasten wirkte).

## Rückmeldung 25 (Einstieg entschieden)
- Start am Südtor bei Siloah, Vorlauf 14 s (Videozeit = Tonzeit + 14,0; „court“ bei 17,74 s). Rund 4 s bodennah durch das Tor (4–9 m/s),
  dann Aufstieg auf rund 100 m über dem Tal (dort 55–60 m/s), zur Südmauer hin sinken und auf unter 40 m/s abbremsen.
- Die Stufenstraße läuft durch das Tor; Pilger auf der ganzen Straße (620, gut die Hälfte geht), im Tor rücken sie zur Mitte zusammen.

## Rückmeldung 26 (9.12.2026) – Umsetzung
- Gehen: Fußhub, Wippen, Seitpendeln und Armschwung im Figuren-Shader rund verdoppelt, dazu drehen die Schultern gegen die Beine. Gehtempo
  0,95–1,22 m/s (vorher 0,62–0,98), dadurch längere Schritte. Die Posten auf dem Dach STEHEN (verlagern nur das Gewicht) – sie gehen nicht.
- Menge: Die Gehenden liefen auf sieben schmalen Ringen, von oben waren das Ketten und konzentrische Reihen. Jetzt fünf BREITE Ströme
  (je Hof ein äußerer, 12–13 m breit, und ein innerer gegenläufiger; ein schmaler Rundgang um den inneren Bezirk). Im Strom Gruppen von 1–6
  nebeneinander (ab 4 in zwei Reihen), fleckig verteilt, Ränder dünn. Alle in einem Strom gehen gleich schnell, Gruppen bleiben beisammen.
  Kameragasse: ganze Gruppen werden beim Aufbau versetzt. Stehende etwas gleichmäßiger gestreut (Grunddichte 0,03 statt 0,003).
  ANNAHME bleibt: Rundgang rechts herum nach Middot 2,2; die breiten Ströme sind eine Vereinfachung, keine Quelle.
- Kamera am Dach: bleibt hofseitig mindestens 3,3 m von jedem Posten, quert die Reihe mitten zwischen zwei Posten und endet 2,9 m hinter
  dem Posten (vorher 1,9 m, beim Abflug 1,2 m). Der Posten steht jetzt LINKS im Schlussbild und kreuzt die Bildmitte nie.
- Aufstiege (0:43, 1:33): je EIN Zug mit kubischer Wegkurve (`_zug` in c00_hof.py), Tempo steigt und fällt ohne Sprung (Spitze 13 bzw. 20 m/s).
- Schafe und Rinder: standen schon fest; sie verlagern jetzt leicht das Gewicht. Ein Gleiten habe ich im Code nicht gefunden (vermutlich
  Eindruck durch die Kamerabewegung) – in der neuen Fassung prüfen.

## Rückmeldung 27 (9.12.2026) – Umsetzung
- Luftbild: Stehende folgen jetzt einem großräumigen Lichtungsmuster (rund 42 % der Hoffläche ohne Grundstreuung); dicht nur an den Tunnelausgängen,
  an den Treppenschächten, an den Durchlässen der Schranke, vor der Ostfront des Heiligtums und in der Königlichen Halle. Gemessen: 52 % der
  offenen 5-m-Felder sind leer. Gehende in Zügen mit leeren Strecken dazwischen; jede Gruppe schräg und versetzt (keine parallelen Querreihen).
- Ströme durch Mauern: Im Lageplan lief kein Strom durch eine Mauer, Halle oder Säule (geprüft gegen hof_frei, in_halle, saeulen). Der schmale
  Rundgang dicht um den inneren Bezirk las sich von oben aber so und ist gestrichen. Es bleiben je Hof zwei Ströme auf freiem Pflaster.
  NICHT umgesetzt: Wege, die durch Tore hinein- und hinausführen (Figuren müssten erscheinen und verschwinden) – eigener Schritt.
- Stufenstraße: jede Figur steht auf der höchsten Trittfläche unter ihren Füßen (Schrittweite vor und zurück), über 24 cm weich angehoben.
  Folge: der hintere Fuß kann kurz bis 20 cm über der unteren Stufe stehen.
- Kamera: Hochblick 0:41–0:43 als eine weiche Bewegung (Blick und Bildwinkel gemeinsam); auf der Dachfahrt dreht der Blick als EINE stetige
  Drehung (`schwenk` in c00_hof.py). Größte Schwenkgeschwindigkeit 60 statt 137 Grad/s (PS1) und 42 statt 83 Grad/s (PS4).
- Schafe: Die Tiere standen fest. Die Kamera flog bei 0:29–0:31 in 3 m Höhe mitten über den östlichen Pferch – daher der Eindruck des Gleitens.
  Der Pferch liegt jetzt rund 5 m neben dem Kameraweg (östlich des Treppenschachts); die Gewichtsverlagerung der Tiere ist wieder entfernt.

## Rückmeldung 28 (9.12.2026) – Umsetzung Punkte 1 und 2
- Ton ab 0:00: kein Vorlauf mehr, Videozeit = Tonzeit, Länge 87,6 s. Die Fahrt Südtor, Stufenstraße, Steigflug liegt unter den ersten
  Sätzen: Tor und Straße 0–2,6 s, Steigflug bis 7,6 s, über dem Tal bis 11,8 s (Dachkante der Königlichen Halle), im Hof ab 13,1 s,
  „edge“ 15,42 s wie bisher. Preis der Straffung: über dem Tal 90–97 m/s statt der in Rückmeldung 25 genannten 50–60 m/s.
  Bekannte Schwäche: „the court is so packed“ (3,6–6,2 s) fällt auf die volle Stufenstraße und den Steigflug; der Hof ist erst ab
  rund 9,5 s zu sehen. „Reconstruction“ steht 0,8–5,2 s.
- Flimmern am Tempel: In Einzelbildern (7,9–8,3 s) wechselte die Tempelwand von Bild zu Bild zwischen heller Quaderfläche und dunklem
  Fugengrund, mit den Dreiecksmustern von Tiefenflimmern. Ursache: Die Kamera rechnete mit fester Nahgrenze 0,3 m; der Tiefenpuffer löst
  damit in 600 m Entfernung nur etwa 7 cm auf, die Quaderhaut liegt aber 1,2 cm vor dem Fugengrund. Abhilfe: Jedes Bild wird einmal
  gerechnet, der kleinste Abstand im Tiefenbild gelesen und das Bild mit Nahgrenze = 40 % davon (höchstens 20 m) neu gerechnet. Im
  Flug sind das 5–20 m, die Auflösung in 600 m liegt dann bei 1–4 mm. Die Geometrie bleibt unverändert, der Look ebenso.
- Rest (Stroboskop an Fenstern, Bäumen, Figuren bei schneller Fahrt): Bewegungsunschärfe, 1–6 Teilbilder je Bild über die halbe
  Bilddauer, Zahl aus der Bildgeschwindigkeit der Kamera. Stehende Kamera = ein Teilbild, also unverändert scharf.
- Prüfung: `werkzeug/flimmer.py` zählt Bildpunkte, die von Bild zu Bild um mehr als 24 Stufen springen und wieder zurück. Alte Fassung:
  Mittel 10,99 Promille. Wert der neuen Fassung steht in `UEBERGABE.md` Abschnitt 1.

## Rückmeldung 29 (9.12.2026) – Reihenfolge und Abweichungen
- Reihenfolge: Paket A (M1–M5, schließt Rückmeldung 28 ein), dann B, dann N1, dann der Rest von C.
- N1 Bewegungsunschärfe: von Philipp freigegeben (Nachtrag zu Rückmeldung 29): dezente Kino-Unschärfe, 180-Grad-Verschluss mit
  Subpixel-Versatz, für die Endfassung. Das hebt die Vorgabe „keine Bewegungsunschärfe“ aus Rückmeldung 25 auf. Umsetzung erst nach
  Paket A und B. Die Teilbild-Mittelung ist in `drei.bild` schon vorhanden, aber abgeschaltet (Schalter `MB=1`), noch ohne Subpixel-Versatz.
- M1 gegen Rückmeldung 28: Rückmeldung 28 wollte Südtor und Stufenstraße im Einstieg behalten, Rückmeldung 29 beginnt in der Luft.
  Es gilt die jüngere Rückmeldung 29; Torgang, Siloah und Stufenstraße bleiben im Modell und im Code (`_bau_fahrten`, `Strassenvolk`).
- M2 a, Nahgrenze: nicht aus der Höhe über Grund (die Kamera fliegt 3 m an Posten und Dachkanten vorbei, obwohl sie 12 m über dem Hof
  ist), sondern aus dem gemessenen Tiefenbild jedes Bildes (40 % des kleinsten Abstands, höchstens 20 m). Kostet eine zweite Rechnung je
  Bild, schneidet aber nie etwas ab und ist ebenfalls reine Funktion von t.

- M1 Umsetzung: Bild 1 in der Luft südwestlich, 36 m hoch, Blick auf die Südmauer mit Vorplatz, Stufen und Hulda-Toren, darüber die
  Königliche Halle. Bis 3,7 s über die Dachkante, bei „packed“ (4,62 s) Sturz auf 15 m, bei „barely“ (5,32 s) in 2,8 m Höhe im Gedränge,
  dann in Kopfhöhe (2,45 m) durch die Menge. Abweichung: Die Sonne steht um diese Stunde im Osten; beim Anflug aus Südwest steht sie
  rechts außerhalb des Bildes, Gegenlicht gibt es erst im Hof. Der Sturz 38 m → 2,8 m in 1,6 s ist steil; flacher ginge nur, wenn
  „packed“ schon in der Luft fiele.
- M3 Umsetzung: Kaiphas steht im Strom (Weg A läuft auf 16 m gerade an ihm vorbei, jeder Gehende weicht seitlich mit fester Seite aus,
  kein Seitenwechsel, kleinster Abstand 2,05 m). Kamera 17,6–26,7 s in 2,0–2,3 m Höhe, 5–6 m von ihm, Bogen 60°; vor 27 s bleibt der
  Blick unter der Dachkante (kein Posten). Die Wochenleiste liegt bei 13–18 s noch über dem Bild (S1, Paket B).
- M4 Umsetzung: Die Tore lagen im Modell hinter der geböschten Mauerhaut; jetzt Lücken in der Quadermauer, Laibung, Sturz, dunkler Gang.
  Ströme als offene Wege zwischen Schächten und Hallen (A–C Südhof, N1–N3 Nordhof), Pilger auf Vorplatz und Stufen (`Torwege`).
  ERSCHLOSSEN: Beide Tore werden in beide Richtungen benutzt (Middot 2,2: hinein rechts, hinaus links; welche Tür dabei welche war,
  sagt die Quelle nicht; Rückmeldung 29 verlangt selbst Ströme hinein am Doppeltor).
- M5 Umsetzung: Blende in die Kammer 0,25 s, heraus 0,7 s; Tür öffnet 43,4–43,96 s; Abflug zur Antonia mit gedrehtem Blick statt
  Zwischenzielen (höchstens 26°/s, 50 m/s); Schatten als eine stetige nahe Karte (kein Umschalten, das war der Lichtblitz).
- Prüfung der Menge an der echten Szene: `werkzeug/pruef_c00.py` (das alte `pruef_menge.py` prüft nur die Testfahrt). Ergebnis: keine
  sichtbaren Sprünge, in Kopfhöhe niemand näher als 0,8 m an der Kamera. Offen: Im Westschacht (x −70, y −185…−201) überlagern sich
  einzelne Gehende zweier Ströme (2–8 Paare unter 0,4 m, kleinster Abstand 0,15 m), im Dunkel des Schachts.

## Rückmeldung 30 (9.12.2026) – Paket B, Umsetzung und Abweichungen
- K1/S3: Der Einschubkasten mit der Mittelmeerkarte ist an beiden Stellen gestrichen (damit auch die graue Geisterkarte). Stattdessen
  Bernstein-Bögen im Himmel aus der Himmelsrichtung des Landes (Ägypten Südwest, Syrien Nord, Rom Westnordwest), sie landen auf dem Wort
  im Hof (9,48 / 10,42 / 11,44), dazu je ein Ortsname. Bei „Egypt“ (73,7) glüht derselbe Bogen noch einmal auf. Nicht umgesetzt: dass die
  Gruppe am Landepunkt aufblickt oder zeigt.
- K2: Wochenleiste 12,5–14,6 s, kleiner und tiefer; die zweite Leiste entfällt.
- K3: Bild 1 blickt weiter nach links und höher: Heiligtum mit Rauch im oberen Drittel, Königliche Halle und Südmauer darunter.
- K4/N1: Bewegungsunschärfe vorerst nur im Flug zur Antonia (34,4–39,85 s): 8 Teilbilder über die halbe Bilddauer (180 Grad), je Teilbild
  ein Subpixel-Versatz (Halton). Schalter `MB=0` schaltet ab. Für die Endfassung auf alle schnellen Fahrten ausdehnen.
- K5 (Hügelfarbe, Dunst nach Sonnenwinkel): NICHT umgesetzt. Das ändert den Look (Regel: nur mit A/B gegen `quellen/referenz/`), gehört
  zu S8 und kommt mit Paket C.
- K6: Die Spuren der drei Ströme im Westschacht liegen jetzt 0,5–0,7 m auseinander. `pruef_c00.py`: keine sichtbaren Sprünge, kleinster
  Abstand 0,37 m (vorher 0,15 m). Das Ziel 0,6 m ist nicht erreicht; dafür müsste der Schacht breiter oder ein Strom schmaler werden.
- M6: Steigflug senkrecht über die Stadt (Norden oben), ab 54,75 s Überblendung in eine bildfüllende Karte, die von Judäa auf das
  Mittelmeer aufzieht. „belongs“ (55,56): Provinz rot, IUDAEA · ROMAN PROVINCE SINCE AD 6. Schlag 1 „taxes“ (57,86): ein Denar (Scheibe ohne
  Bild) fällt in 0,4 s auf Judäa, Münzen ziehen auf dem Bogen nach Rom. Schlag 2 „high priest“ (60,12): Karte zieht auf Judäa zu, roter Bogen
  Caesarea → Jerusalem, VALERIUS GRATUS · AD 18. Schlag 3 „dressed“ (63,16): harter Schnitt in die Kammer bei 61,1 s (dunkel, Türspalt), auf
  der Silbe entzündet sich die Lampe. ERSCHLOSSEN: Umriss der Provinz (grob: Judäa, Samaria, Idumäa; Küste von Dor bis vor Gaza, im
  Osten Jordan und Totes Meer). Kein echtes Morphen des Geländes in die Karte, sondern eine Überblendung im Steigflug. Die Hand des
  Burghauptmanns an der Lampe ist nicht zu sehen, nur das Aufflammen.
- M7: „freedom“ (78,82): Belichtung +12 % in 0,5 s und stärkeres Streulicht. Ein eigener Lichtstrahl durch den Altarrauch ist das nicht
  (die Kamera blickt dort nach Osten, der Altar liegt im Rücken). Speerschatten (Nachtrag, nach der Vorgabe „Schatten ins bestehende Bild legen“): Die Posten der Osthalle haben
  nur für den Schattenwurf verlängerte Speere (5 m statt rund 2,2 m, im Bild selbst nicht gezeichnet); 79,4–84,8 s sind die Schattenkanten
  hart (Weichheit auf ein Viertel). Die Kamera bleibt, wo sie war, ist bei 80 s nur 2 m höher und um 12 Grad nach unten geneigt: oben die
  Dachreihe, darunter Schattenkante, Posten und Speerlinien über der Menge (79–81 s). STILISIERUNG, kein Befund: Echte Speere würfen aus
  46 m Entfernung keinen scharfen Schatten.
- M8: Schlussbild mit Bildwinkel 23 Grad, um Kaiphas 4,2 m frei von Stehenden, er leuchtet stärker; auf „end“ Sättigung −60 % und
  Blaustich. Abweichung: Kein Sonnenfleck, weil Kaiphas um diese Stunde im Schatten der Osthalle steht (Schattenkante 36 m vor der Halle).
- S1: CAIAPHAS-Schild 3,9 s; Kammer nur noch zwei Schilder in Größe 30; INSIDE THE ANTONIA FORTRESS Größe 34; 100,000 als Zahl im Raum
  (Größe 96, ohne Kasten). S2: Stehende wiegen je Gruppe im Takt (0,5 Hz), ab „singing“ stärker; keine gehobenen Hände. S4: ROMAN
  AUXILIARIES · Josephus, War 2.224 bei 33,3–35,1 s.

## Rückmeldung 31 (P1–P6) – Umsetzung

**P4 Kamera.** Messung der alten Fahrt: 37 % der Bilder drehten schneller als 15 Grad/s, Spitzen 41–64 Grad/s (Hochblick 26–28 s, Kehrtwende
aufs Dach 31–34 s, Schluss 76–84 s), in der Kammer rund 80 Grad in 1,3 s. Neu:
- `fahrt.Gimbal`: je durchgehender Einstellung wird die Blickrichtung so nachgeführt, dass sie der geplanten am nächsten bleibt, aber nie
  schneller als 15 Grad/s dreht (kleinste Quadrate unter Schranke, danach 0,5 s geglättet). Der Weg des Auges bleibt. Abschaltbar mit `GIMBAL=0`.
- Wo die alte Regie mehr Drehung verlangte, als die Schranke hergibt, ist die Einstellung neu gebaut (Regieentscheidung, weicht von R27/R29 ab):
  - 29–35 s: keine Kehrtwende aufs Dach mehr. Der Blick hebt sich zum Posten, die Kamera steigt und gleitet hofseitig an der Postenreihe
    entlang nach Norden; daraus geht der Abflug zur Antonia hervor. Das Bild „über die Schulter des Postens auf Kaiphas“ entfällt hier und
    bleibt dem Schluss vorbehalten.
  - Kammer 39,9–44,3 s: ein Standort in der Ecke, Gewand und Tür im selben Bild, 33 Grad Schwenk statt 80.
  - Schluss 77,6–87,6 s: statt 320 Grad Schwenk fliegt die Kamera rückwärts nach Osten aufs Dach; der Blick bleibt über dem Hof (lange
    Schatten der Menge) und dreht 70 Grad, bis der Posten im Vordergrund steht und Kaiphas unter ihm.
- Ergebnis der Messung: 0 % der Bilder über 15 Grad/s (Schnitte ausgenommen), größte Abweichung des Blicks vom geplanten Motiv 15 Grad.
  Richtungswechsel der Seitendrehung unter 2 s: noch bei 4,2 s (1,97 s) und zweimal bei 16–17,5 s, jeweils mit unter 3 Grad/s.
- OFFEN: Das Flugtempo selbst (40 m/s am Anfang, Sturzflug 4–5 s, 90–110 m/s beim Aufstieg 46–49 s) ist unverändert; es wird durch die
  Bewegungsunschärfe ruhiger, aber nicht langsamer. Langsamer geht nur mit weniger Weg je Satz – das ist eine Regiefrage.

**P1–P3 Flimmern.** Befund an der Prüfversion: Es sind keine Tiefenfehler mehr, sondern Streifenmuster nahe der Pixelgröße, die bei
schneller Kamera von Bild zu Bild springen: (a) die Stufen waren abwechselnd hell und dunkel eingefärbt (Hulda-Treppe, zwölf Stufen um den
inneren Bezirk, Stufen vor dem Haus), (b) Säulenreihen der Hallen, (c) Figuren und Pflaster unter 90–100 m/s Flug. Der Render lief schon
mit vierfacher Überabtastung (SCALE=2); mehr Abtastung löst das nicht. Neu:
- Stufen einfarbig (Mittel der beiden Töne) und mit der Marke `STUFE` im Leuchtkanal: der Shader beleuchtet Tritt und Setzstufe wie EINE
  Fläche, sobald eine Stufe nur noch wenige Bildpunkte misst (weicher Übergang, nah bleibt jede Stufe lesbar). Berührt nur die Stufen.
- Bewegungsunschärfe für das ganze Stück. Erster Versuch (1–6 Teilbilder je Bild, Render b07992c) ist verworfen: gemessen 4,5 % bei
  47,7–49 s und 5,2 % bei 4–6 s, also nicht besser als Paket A (3,8 / 4,4 %) – wenige Teilbilder im Abstand von 4 Bildpunkten ergeben
  Mehrfachbilder, an denen Säulenreihen und kleine Figuren weiter springen. Jetzt rechnet der Renderer die Unschärfe je Bildpunkt entlang
  der Kamerabewegung (`drei.MB_FS`: Weltpunkt aus der Tiefe, Kamera am Anfang und am Ende der Belichtung, bis 64 Abtastungen auf der
  Strecke; Belichtung 0,65 der Bilddauer). Schilder bleiben scharf. Bewegung der Figuren selbst wird nicht verwischt.
- Messwerte des Stands 41e3209 (pixelgenaue Unschärfe, altes Tempo): 0–2 s 0,23 %, 4–6 s 4,61 %, 47,7–49 s 3,83 %, 54–55 s 9,03 % –
  die Unschärfe allein löst es nicht (so auch Rückmeldung 32). Weiter im Abschnitt Rückmeldung 32.

**P5 Laufstil.** Bisher gingen alle auf einem Weg gleich schnell mit fast gleicher Schrittfolge. Neu: Schrittlänge je Mensch ±13 %; das Tempo
schwankt als zwei langsame Wellen, die den Strom entlanglaufen (Stockungen und Lücken, rund ±0,15–0,25 m/s; geschlossene Formel, reine
Funktion der Zeit, Gangphase folgt dem Weg); stärkeres Wippen, Becken geht aufs Standbein, Schultern neigen sich dagegen.
Eine erste Fassung mit frei schwankendem Tempo je Mensch ist verworfen: die Mengenprüfung zeigte Gehende, die durcheinander hindurchliefen
(Abstand 1 cm). Die Wellenfassung verschiebt Nachbarn gemeinsam und erhält die Reihenfolge.

**P6 Antonia-Einflug.** Die Kamera fliegt aus der Fahrt an der Postenreihe (ab 33,0 s) nach Norden bis vor ein Fenster im Südostturm
(neu gebaut; Lage und Größe ANNAHME), das dunkle Fenster füllt das Bild; innen setzt sich derselbe Flug fort: durch den Gang am
Burghauptmann vorbei, durch die Tür, Landung vor dem Gewand. Kein Schwenk. Bei „locked“ fällt hinter der Kamera die Tür zu, der Sonnenstrahl
auf dem Gewandsaum erlischt (Sonnenrichtung im Raum dafür gedreht, frei gewählt). Priester und Schatzmeister, die bisher hinausgingen,
entfallen in dieser Einstellung (sie stünden im Flugweg). Flugtempo außen im Mittel rund 62 m/s – schnell, aber geradeaus und mit
Bewegungsunschärfe; langsamer ginge nur mit früherem Abflug.

## Rückmeldung 32 (Flugtempo, Anti-Aliasing, Vast-Start) – Umsetzung

**Flugtempo.** Grenzen: 25 m/s unter 30 m Höhe, 45 m/s darüber, Bodenbewegung im Bild um 30 Bildpunkte je Bild (720p). Umbau der Bahn:
- Anfang: Einflug und Tauchstelle liegen 90 m weiter östlich (`DX`), der Weg von der Menge zu Kaiphas schrumpft von 168 m auf rund 85 m.
  Über die Königliche Halle mit 19–24 m/s, Kopfhöhe erst bei 7,8 s (bisher 5,3 s) und dort unter 5 m/s. Die drei Bögen der Herkunft landen
  dafür weiter östlich (Lage im Hof ist frei gewählt).
- Ankunft bei Kaiphas von Südwesten statt von Westen: der Blick dreht danach nur noch in eine Richtung weiter (der Gegenschwenk bei 18 s
  entfällt), der Bogen um ihn ist kürzer (215° → 257° statt 172° → 257°).
- Antonia: kein 450-m-Flug mehr. Die Fahrt an der Postenreihe läuft mit 11–19 m/s weiter, weiche Überblendung (35,6–36,6 s) in den Anflug
  auf das Fenster (150 m → 26 m davor, 27 → 17 m/s in gut 40 m Höhe).
- Burg → Übersicht: rückwärts mit unter 25 m/s aus der Burg, weiche Überblendung (46,8–47,8 s) in die hohe Schrägsicht, die mit 14–24 m/s
  weiterzieht; die Karte blendet sich darüber ein (kein senkrechter Steigflug mehr, Norden ist dabei nicht mehr oben).
- Schluss: Totale von Südosten mit 37–40 m/s in 100 m Höhe, weiche Überblendung (68,6–69,8 s) in den Sinkflug über dem Südosthof
  (unter 14 m/s); Rückwärtsflug aufs Dach unverändert, nur 14 m kürzer.
- Technik: `Szene._zuege` (Einstellungen mit Anfang/Ende; Überlappung = Überblendung), `drei.bild` rechnet in der Überblendung beide Bilder
  und mischt. Der Schub an den Ortswechseln ist auf 9 m begrenzt.
- Gemessen (`werkzeug/dreh.py`): 0,1 % der Bilder über 25 m/s in Bodennähe (25,8 m/s in 38 m Höhe), 0 % über 45 m/s, Drehrate höchstens
  14,3 Grad/s, Bodenbewegung über 30 Bildpunkte in 5,6 % der Bilder, Maximum 35 (bei 14–17 s und 79–80 s; vorher 32,7 %, Maximum 77).

**Anti-Aliasing.** Vier Abtastungen je Bild mit versetztem Pixelraster (Halton, ±0,375 Bildpunkte, gleiche Zeit) zusätzlich zu MSAA 4× und
doppelter Auflösung. Pflaster: Ton und Färbung jeder Platte stehen als Marke im Leuchtkanal; ab etwa drei Bildpunkten je Platte blendet der
Shader auf den Mittelton (der großflächige Staub bleibt). Säulen: unter etwa fünf Bildpunkten Breite ein Ton je Säule statt Licht- und
Schattenseite. A/B am selben Bild gegen den Stand davor: nah unverändert.

**Vast-Start.** Die 276–354 s lagen nicht am Klon, sondern an der Paketinstallation (python3-pip zog den ganzen Compiler nach, dazu Mesa/LLVM
und ffmpeg mit rund 200 Paketen). Neu: keine empfohlenen Pakete, kein Mesa, ffmpeg als fertiges Programm über pip, Klon nur des einen Commits
und nur des Projektordners, kein zweites `apt-get update`. Gemessen: Pakete und Klon 23–45 s, erstes Bild 65 s nach Skriptstart (davon rund
30 s Aufbau der Szene); einzelne Hosts bleiben langsam (einmal 353 s). Verteiler: Klon-Limit 8 min, Fertig-Limit 18 min, Ersatz nur nach
3 min stillem Protokoll (das Skript meldet sich alle 30 s).

**Messwerte (Prüfrender 76c3eed, `werkzeug/fenster.py`, Anteil der Bildpunkte, die in über 10 % der Bilder blinken; davor Stand 41e3209).**
0–2 s: 0,58 % (0,23) · 2–4 s: 2,18 % · 4–6 s: 0,73 % (4,61) · 47–49 s: 0,00 % (3,83) · 49–51 s: 0,01 % · 54–56 s: 0,01 % (54–55 s: 9,03) ·
65–67 s: 0,45 % (1,19 / 1,05) · 67–69 s: 0,45 %. Die fünf genannten Fenster liegen unter 3 %.
OFFEN: Außerhalb dieser Fenster liegen 6–16 s (3,5–7,7 %, Spitze 12–14 s) und 78–82 s (5,0 / 7,0 %) über 3 %. Die Karten zeigen dort kein
Bauteil, sondern die Menge: kleine, kontrastreiche Figuren, die bei 20–35 Bildpunkten Bodenbewegung je Bild durch die Bildpunkte ziehen
(dazu die ferne Säulenreihe am Horizont). Nächster Schritt wäre: diese beiden Flüge noch langsamer oder höher, oder Figuren in der Ferne
vereinfacht (ein Ton je Figur).

## Rückmeldung 33 – Regieplan Schritte 1, 2, 4 (9.12.2026)
- Maß: gültig ist `werkzeug/flimmer_ref.py` (Kandidat minus Referenz mit 64 Abtastungen, ohne Bewegungsausgleich). `flimmer_kachel.py`
  (Bewegungsausgleich, Kantentoleranz) war an 48–50 s und 65–68 s blind und zählt nicht. Probestücke müssen fast verlustfrei sein (CRF 4):
  mit CRF 15 maß dasselbe Stück 5,5 % statt 0,08 % (80–82 s) – das war Kompressionsrauschen.
- Abtastung: 16 Abtastungen je Bild auf regelmäßigem 4×4-Unterpixel-Gitter (`JIT=16`), Lanczos-Verkleinerung. Zufallsartige Versätze
  (Halton/Glockenkurve) verworfen. Fast verlustfrei gemessen: 66–68 s 1,44 %, 80–82 s 0,08 % (Grenze 3 %); übrige Stellen noch offen.
- Kamera: `werkzeug/kamera.py` – Wandabstand mindestens 1,85 m (bestanden), 46 Ruck-Stellen offen, keine doppelten Bilder.
- Alle Werte und Karten: `ausgabe/eichung-33/`.
- Bahn (Regie zu f586968): `Fahrt` ist jetzt ein kubischer Spline durch alle Stützpunkte (zweifach stetig) statt Catmull-Rom je Abschnitt –
  die Ruckspitzen alle 1,2–1,5 s lagen an den Stützpunkten. Die großen Werte bei 39, 44 und 64 s lagen NICHT an den Überblendungen, sondern am
  „Schub“ der Ortswechsel (bis 9 m, 37 m/s, bei 44,3 s gegen die Flugrichtung): außen entfernt, die Fahrten beginnen/enden dort in Bewegung.
  Kurve an der Dachkante 81–82 s geweitet. Ergebnis `kamera.py`: Wandabstand 1,84 m, Beschleunigung höchstens 11,8 m/s², Ruck 31 m/s³,
  Tempo höchstens 29,7 m/s (über 30 m Höhe), Drehrate 14,3 °/s – bestanden (`ausgabe/eichung-33/kamera-neu.txt`).
- Q2 „alle laufen“: sechs weitere Gehströme von Halle zu Halle (Wege D–I in `menge.WEGE`), Anteil 0,9 → 8.240 von 11.000 gehen (75 %, vorher
  31 %). Mehr trägt das Wegenetz ohne Gedränge nicht; der Rest sind Trauben an Ständen, Lehrkreise, Opfernde – alle mit Leerlaufbewegung.
  ANNAHME: Das erfüllt Q2 („Ausnahme nur Händler und Opfernde“) noch nicht wörtlich; Probe abwarten.
- Q3 Einstieg: Aufblende über 1,6 s (beginnt bei 38 % Helligkeit statt Schwarz, weich), Steigflug zur Dachkante 40 % kürzer (um 12 statt
  20 m/s). HINWEIS: Seit Rückmeldung 29 (M1) beginnt das Bild im Flug von Südwesten, ein Stadttor ist in 0–4 s nicht im Bild; „Tor erkennbar“
  aus Q3 ist damit nicht umgesetzt – Entscheidung der Regie, ob die Torfahrt zurückkommt.
- Licht Totale 64–69 s: A/B `ausgabe/eichung-33/licht-ab-totale-gegen-testfahrt2.jpg`. Die Kamera blickt von Südosten, die Sonne steht im
  Rücken – deshalb flach. Look-Werte bleiben gesperrt (Rückmeldung 10); warmes Gegenlicht ginge nur über eine andere Blickrichtung. Offen.

## Rückmeldung 34 (9.12.2026): Einstieg und Licht
- Einstieg: Bahnanfang bei (−100, −357, 72) mit Blick auf (−15, −235, 8), Bildwinkel 58° (zieht bis 4,5 s auf 48° zu). Bild 1 zeigt Südmauer,
  beide Hulda-Tore, Südtreppe, die Königliche Halle als Bauwerk und dahinter den Tempel. Aufblende 75 → 100 % in 0,6 s. Damit die Strecke
  unter den Grenzen bleibt, liegen die Stützpunkte „court“ bis „pilgrims“ 0,15–0,76 s später (4,5 / 5,65 / 6,95 / 7,95 s).
  `kamera.py`: Wandabstand 1,84 m, 11,8 m/s², Ruck 31 m/s³, Tempo höchstens 31,7 m/s (über 30 m Höhe), 14,3 °/s – bestanden
  (`ausgabe/eichung-33/kamera-einstieg.txt`).
- Licht: `SONNE_AZ` in `c00_hof.py`, Azimut je Einstellung aus `_zuege` (Grad von Nord über Ost; Testfahrt 85), je Einstellung fest, also
  keine Drift: Hof 0–36,6 s 55; Aufstieg zur Antonia 35,6–39,9 s 15; Antonia und Luftbild 44,3–61,1 s 225; Totale 63,95–69,8 s 225; Hof ab
  68,6 s 250. Höhe (15°), Farbe, Stärke, Dunst, Grading unverändert (`hof2.TAG` nicht angefasst). Die Belichtungsrücknahme im Gegenlicht
  rechnet mit der gedrehten Sonne.
- ANNAHME Totale: Echtes Dreiviertel-Gegenlicht (Azimut 250) legt alle Fassaden zur Kamera in den Schatten, das Bild wird grau. Gewählt ist
  225: Sonne von links (72° neben der Blickachse), lange Schatten von Halle und Tempel quer über den Hof, Fassaden hell. Das ist eher
  Seitenlicht als Dreiviertel-Gegenlicht – Entscheidung der Regie am A/B `ausgabe/eichung-34/licht-ab-gegen-testfahrt2.jpg` (alle drei
  Stellungen 85 / 225 / 250 nebeneinander). Umstellen: eine Zahl in `SONNE_AZ`.
- HINWEIS: Die Sonne steht damit in der zweiten Hälfte im Südwesten statt im Osten (astronomisch falsch für den Morgen); die Schatten
  wechseln zwischen 37 s und 44 s die Richtung (durch die Kammer getrennt). Bild 1 selbst bleibt matt: Die Südmauer liegt bei jeder
  Morgensonne im Schatten.
- `t_fahrt.py still` läuft mit dem heutigen `drei.py` nicht mehr (alte `frame`-Signatur); A-Seite des A/B sind die Referenzbilder.
