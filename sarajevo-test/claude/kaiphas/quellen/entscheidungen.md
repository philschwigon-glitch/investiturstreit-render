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
