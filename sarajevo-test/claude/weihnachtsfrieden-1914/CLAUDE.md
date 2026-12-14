# Weihnachtsfrieden 1914 – Arbeitsstand

Viertes Video des Kanals, im Stil von `../kaiphas-neu` (Arbeitsweise: `../handbuch/HANDBUCH.md`). Aufnahme: `audio/Weihnachtsfrieden_1914_komplett.mp3`
(33:07 min, englisch). Branch `claude/sarajevo-1914-video-nxtfnk`, kein Pull Request. Plan für den ganzen Film: `quellen/drehbuch.md`.

## Stand 12.12.: Plan und erste Minute (IN ARBEIT, nur an Standbildern geprüft, Ton nie gehört)
- `code/prep.py holen|bauen ROH` -> `data/gelaende-front.npz` (Messines, ±9 km, 20 m), `data/gelaende-schwandorf.npz` (±4 km, 10 m), `data/europa-1914.json` (Grenzen 1914).
- `code/front.py`: Hauptmodell Front (Gelände, rote deutsche Linie, britische Linie gestrichelt, Ruinen, Wald) + aufgeschnittener Unterstand (`Front.bild`, `schreiber`, `soldat`).
- `code/ort.py`: Schwandorf 1914 (echtes Gelände, Stadtplan SCHEMATISCH), Markt, Anschlag, Bürger, Wenzel mit Zeitung.
- `code/gemein.py`: Baukasten aus Kaiphas (schild, tafel, lupe, fahrt …) + `Karte1914` (Europa mit Grenzen von 1914).
- `code/w01_brief.py`: Szene 0–76,2 s. Zeiten aus dem Ton gemessen (`quellen/wortzeiten-0-100s.json`, pocketsphinx; die Skriptzeiten passen hier auf ±0,3 s).
- Farben: Rot = Front/Feindbild/Befehl, Bernstein = Brief/Wenzel/Hervorhebung, Feldgrau = Deutsche, Khaki = Briten.
- Rendern: `werkzeug/vast-miete.sh ANGEBOT URL(vast-lauf.sh am festen Commit) '{"SZENEN":"w01_brief:76.2","TEILE":"8","ZIEL":"vast-weihnacht","CRF":"19"}' LABEL 30 600`.
- Offen: Skript als `quellen/transkript.srt` ablegen; Wortzeiten für den Rest messen; Unterstand ohne schlafenden Kameraden; Soldatenmütze grob;
  Schwandorf nach echtem Stadtplan (Kartendaten waren nicht abrufbar); Annahmen siehe `quellen/annahmen-modell.md`.

## Stand 12.12. (dritte Fassung der ersten Minute, nach Rückmeldung: Flimmern 0–15 s, Graben bei Tag, Markt)
- **Flimmern, Ursachen und Regeln:** (1) Wird ein Netz je Bild neu gebaut (`Front.schreiber`), müssen `R._vbo` UND `R._svao` des alten Netzes entfernt werden –
  sonst nimmt die Schattenkarte bei gleicher Objektnummer ein totes Netz (einzelne dunkle, gestreifte Bilder; tritt nur manchmal auf). (2) Die Hand folgt
  `Front.hand_weg` (geglätteter Weg), nicht jedem Buchstabenzacken. (3) Kerze nur langsam und schwach flackern lassen. (4) Kamerawechsel nur unter der voll
  deckenden Karte (hier 16,0 s). (5) Dünner Draht blendet mit der Entfernung aus; Schwenk < ~16°/s.
- **Prüfung nach jedem Rendern:** Bild-zu-Bild-Messung und Ausreißersuche (ein Bild weicht von beiden Nachbarn ab) über die fertigen Stücke – Standbilder allein
  zeigen solche Fehler nicht.
- `code/graben.py` = Stellung bei Tag (26.12.), eigener Nahbereich; `Graben.licht/schatten/bild`, `wenzl`, `p_deutsch`, `p_brit`. `ort.py`: Markisen, Läden, Turmuhr.
- Vast: jeder Lauf braucht einen NEUEN `ZIEL`-Branch (zuletzt `vast-weihnacht-5`); Maschinenliste über `/api/v1/instances/`.

## Stand 12.12. (vierte Fassung: 0–3:01, nach Rückmeldung zu Kamera/Sonne bei 24 s, Stadt bei 44 s, deutschem Brieftext)
- `front.py`: Brief mit lesbarem deutschem Text (`BRIEF`, Pixel-Laufstrecken in Schreibfolge, `count`), Anfangskamera aus Schreibersicht.
- `graben.py`: tiefe Sonne mit weichem Hof (viele dünne Schalen, Abstand 0,8·far), Kamera `k_e` = ein ruhiger Bogen 252°→190°.
- `ort.py`: übrige Stadt an Gassen (`gasse()`), Häuser mit Seitenfenstern und Kaminen.
- `code/heimat.py` (Bahnhof, Schulhof München, Lechfeld) + `code/w02_aufbruch.py` (76,2–181,6 s; `ta = t + A0`). Menschenmengen als Exemplar-Netze
  (`R.instances`, Farbe je Mann = Hervorhebung), Marsch = 32 vorgebaute Schrittphasen. Schrift auf Flächen: `heimat.schrift` (Richtung u so wählen, dass u×v zum Betrachter zeigt).
- Vast: `SZENEN":"w01_brief:76.2 w02_aufbruch:105.4"`, zuletzt `ZIEL` = `vast-weihnacht-7`. Skript liegt als `quellen/transkript.srt`.
- Offen: Wortzeiten ab 76 s aus dem Ton messen; Brief-Wortlaut am Original prüfen; Übergang w01→w02 (Pfeile der Bündniskarte enden hart).

## Stand 12.12. (fünfte Fassung: Atmosphäre/Bewegung in w02)
- `heimat.py`: `boden()` mit ortsfestem Rauschen, `wolken()` (Kuppel, mit der Kamera geführt, `lit=0`, ohne Tiefe), `kamm()` (Horizont-Kulisse, `lit=0` = ohne Nebel),
  Winkende und Fahnen als vorgebaute Phasen (Bildnummer = Phase), Laternen als `R.lights` beim Nachtmarsch. Gegenlicht vermeiden (Königsszene von der Seite).
- Tafeln ausgedünnt (nur benennen); Zeiten nach `quellen/wortzeiten-70-185s.json`. Übergang w01→w02: Pfeile blenden bis 76,0 s aus. `ZIEL` zuletzt `vast-weihnacht-10`. Vast: Karte mit 24 GB nehmen (auf 8 GB lief w02 mit 8 Teilen ins Zeitlimit); haengt der Lauf vor „Push Start ok“, erreicht die Maschine GitHub nicht -> loeschen, andere nehmen.

## Stand 12.12. (sechste Fassung: Rückmeldung zu 0–3:01 eingebaut, Minuten 3–10 neu)
- Gesichter: `front.augen(g, wenzl, art)` (Brauen, Nase, Mund, Spielarten); Wenzl überall strohblond mit roten Wangen (`soldat(wenzl=True)`, `WENZL_HAAR`).
- Keine dunklen Scheiben mehr unter Figuren; Exemplar-Mengen werfen Schatten über `heimat.schattenkoerper` (unsichtbares statisches Netz für `R.sonne`).
- Karten: `gemein.weg` (Weglinie mit Schein und Kopf), `gemein.ankunft` (Ringe am Ziel), `gemein.auf_weg` (stetiger Punkt), `gemein.zoom` (Kartenauftrag um einen Ort
  vergrößern = „hinein in den Ort“ / „heraus aus dem Ort“). Regel: Jeder Ortswechsel Wenzls läuft Karte -> Weg -> Zoom in den Ort.
- w01: Zoom aus dem Unterstand auf die Karte (12,5–14,1 s), Zoom nach Schwandorf (36,3–37,9 s), Zeitung mit kleiner Europakarte (`ort.zbild`), Kamera fährt hinein -> Bündniskarte.
- w02: König Ludwig III. nah (Vollbart, Brille, kahl), Kompanie-Tafel nur 12 Kästchen, Pickelhaube als Schemen, Lechfeld bei Tag = EINE Fahrt (`k_l`) an Zelten und Übungsgruppen vorbei.
- Szenen 3–10 min: `w03_fahrt` (181,6; 122,6 s; `reise.py`), `w04_befehl` (304,2; 40,6), `w05_ypern` (344,8; 26,0), `w07_rache` (466,6; 50,8) – alle drei mit `platz.py`,
  `w06_gheluvelt` (370,8; 95,8; `gefecht.py`), `w08_linie` (517,4; 88,6; `stellung.py`). Wortzeiten: `quellen/wortzeiten-178-614s.json`. Erste Fassung, gröber als w01/w02.
- Vast zuletzt: `vast-weihnacht-11` (w01, w02), `-12` (w03, w04, w05, w08), `-13` (w06), `-15` (w07). Ein schneller Schwenk löst in der Ausreißersuche Serien aus (e ≈ c) – das ist kein Flimmern.
- Offen: Grabenabstand w08 (90 m) gegen graben.py (140–190 m); Anschluss w05→w07 (Front westlich/östlich von Gheluvelt); Lupe „Klassenzimmer als Quartier“ in w02 fehlt noch.

## Siebte Fassung (0–10:06) – Stand

- Datei: `ausgabe/muster/w01_w08_v7_720p_mit_ton.mp4`; Ton immer `audio/Weihnachtsfrieden_1914_komplett_lille.mp3` (Bruchstück vor „Lille“ bei 290,12–290,32 s stummgeschaltet, nur gemessen).
- Gesichter: Mengen bekommen zwei Augenpunkte (`augen(..., nah=False)`); ausgearbeitete Gesichter nur für Einzelfiguren (`nah=True`: König, Offizier in Lille, Wenzl am Fenster).
- w02: Meldestelle statt winkender Menge (86–95 s), Wenzl als Punkt auf der Karte, Lechfeld in drei ruhigen Einstellungen mit weichen Überblendungen (`BLENDEN`), Schützen schießen am Schießstand.
- w03: Rhein neu (Morgenlicht, Dunst, langsame Mitfahrt), Gefangenenwagen geschlossen mit Posten, Züge im Schritttempo, Schläfer in Lille mit anliegenden Armen. Annahmen: Wagenart/Luken/Posten, Burg/Ort/Schleppzug als Sinnbilder, Wenzls Schlaflage.
- Kamera-Regel: Azimut wird numerisch interpoliert – kurze Wege mit negativen Winkeln angeben, sonst Reißschwenk.
- Vast-Branches: `vast-weihnacht-16` (alle außer w03), `vast-weihnacht-17` (w03). Nächster: `-18`.
- Geprüft: Dauern, Ausreißermessung (nur gewollte Übergänge), Standbilder. Nicht in Bewegung gesehen, Ton nicht gehört.

## Neue Machart ab 13.12.: Vogelperspektive + Lupen (Plan `quellen/plan-vogelperspektive.md`, vom Nutzer freigegeben)
- Wunsch des Nutzers: Hauptbild von oben wie beim Tempel, Nahes in Lupen (eine große für den Hauptmoment, dazu kleine ergänzende); ausgiebige Quellenrecherche, echte Orte, echte Ausrüstung. Erst Look-Bilder -> Freigabe -> Bewegungstest 10 s auf Vast -> Block E (152,0–201,6 s) -> Freigabe -> Rest.
- `code/lechfeld.py` = Hauptmodell 1 nach Quellen (`quellen/recherche-lechfeld-lage.md`, `data/lechfeld-osm.json`, `quellen/recherche-regiment-okt1914.md`). Modell im LAGERRASTER: Ursprung Wasserturm, y längs der Bahn (18,8° östlich von Nord), `lager(x, y)` rechnet Geodaten um; Alpen bei Azimut 161°.
  Orte: `BAHN, CHAUS, STR, MSTR, BF, WIESE, EX, ALTAR, UNT, AUSG, FEUER`; Nahgruppen für Lupen: `W.wenzl, W.franz_p, W.hof_p, W.kueche_p, W.pfarrer, W.strick`. Figuren: `landser()` (echte Ausrüstung), `franzose()`, `pfarrer_ev()`, Mengen `mann()`.
  `W.bild(cam, t, messe=…, dritte=…, nacht=…)`; `W.schatten(messe, center, radius)` je Einstellung neu setzen (Schatten nur im Radius). Altar/Viereck nur bei `messe=True`.
- Look-Bilder: `python3 code/t_look_lechfeld.py AUSGABEORDNER [namen]` (aus `code/` starten) -> `ausgabe/look/lechfeld2_*.jpg`.
- Quellenbefunde, die das Bild bestimmen: Quartier in Graben; Franzosen-Gefangenenlager im Barackenfeld; „6.30–5 Uhr im Regen“ = Anmarsch aus München (10.–12.10.); evangelischer Divisionspfarrer Daumiller; Stricke nur für EINE Kompanie belegt; Schießen kaum belegt.
- Offen: Ausrüstungsbericht (`quellen/recherche-ausruestung-1914.md`, Helfer lief noch) einarbeiten; Massivbau-Viertel und Heide wirken leer; Mengenfiguren ohne Gesicht in Lupen; Schießbahn-Lupe fehlt.
- **Rückmeldung 13.12. (spät):** Dem Nutzer fehlt die „Liebe zum Detail“: Kleinigkeiten, die von selbst geschehen (Tiere, kleine Ereignisse wie in einem Aufbauspiel), historisch passend; KEINE harten Farbkanten (hellgrüne Wiese neben anderer Farbe). Er lässt Zeit, will es aber „bombastisch stark“.
  Umgesetzt: `lechfeld.grund()` = EIN Boden mit weichen Übergängen und Trampelpfaden (`PFADE`); `code/leben.py` (`statisch()` feste Kleinigkeiten, `Leben.zeichne()` bewegt: Schafherde/Schäfer/Hund, Vogelschwärme, Fuhrwerke, Reiter, Feldküche, einfahrender Zug, Pfluggespann, Kühe, Gänse, Kinder in Graben, Doppeldecker, Kaminrauch). Bilder `ausgabe/look/lechfeld3_*.jpg`.
  Offen (eigene Kritik): Gebäude noch Schachteln (Graben, Baracken), Mengen gleichförmig, Licht/Stimmung je Szene, Lupen zeigen Posen statt Momente, Alpenkulisse, leerer Vordergrund in der Totale, Tiere/Pferde grob.
- **13.12. Nacht:** `code/bauten.py` (Einfirsthof mit Stadel/Läden/Vorgarten/Miste, Baracke mit Fenstern/Türen/Kaminen, Zierrat Massivbauten; `W.kamine`, `W.kamin_b` für Rauch).
  `code/momente.py` = Lupen als kleine HANDLUNGEN, je Bild neu gebaut (`Momente.ausgabe/quartier/schaefer(u)`, Abläufe 9–11 s, in `W.bild` nur nahe der Kamera): Feldwebel reicht das Gewehr, Wenzl wiegt und hebt es; Bäuerin reicht die Schüssel, einer zieht die Mütze; Schäfer pfeift und weist. Alle drei sind angenommene Alltagsszenen an belegten Orten.
  Prüfbildfolge: `python3 code/t_momente.py AUSGABE.jpg`. Bilder `ausgabe/look/lechfeld4_*`, `lechfeld5_*`. Danach erledigt: Tiere neu (`leben.pferd/kuh/schaf` mit `gang=`, Gespanne als 12 Gangphasen `Leben.paar()`), baumfreie Zonen `lechfeld.FREI` (Nutzer: Pferde standen in Bäumen), `W.licht(nacht, stimmung="tag|regen|abend")`, Nachtfenster `m_glut` aus `bauten.GLUT`, Bewegungstest `code/x_lechfeld_test.py` (12 s) auf `vast-weihnacht-18` -> `ausgabe/muster/lechfeld_bewegungstest_720p.mp4` (Ausreißermessung ohne Befund; nicht in Bewegung gesehen). Nächster ZIEL-Branch: `-19`. Ausrüstungsbericht `quellen/recherche-ausruestung-1914.md` ist ein Zwischenstand; erst Stiefelfarbe übernommen.
- **Rückmeldung 14.12. zum ersten Bewegungstest:** Gut: Häuser, Kaminrauch, grasende Schafe, Richtung in Graben. Schlecht: Wiesen in Graben (flach, harte Flächen), Vorhöfe flimmern, Kolonne marschiert NEBEN der Straße, Gewehrausgabe gefiel insgesamt nicht (Bäume entfernt, Wagen, starre Reihen, Lupenbewegung), Heide könnte detaillierter sein.
  Umgesetzt: `flurfarbe()/flurnetz()` (Flur als stetige Funktion: Gewanne, Raine, Ackerbeete; um Graben `DORF` fein gerastert mit Hofraum/Obstwiese), Kleinteiliges (Mistbreiten, Hecken, Obstbäume, Feldkreuz); Dorfstraße gerade auf x = −1981 (dort läuft die Kolonne); Beeterde 12 cm über Boden und breite Zaunlatten (Flimmern = zu dicht übereinander liegende Flächen bzw. zu feine Latten – REGEL: Bodenflächen nie näher als 3 cm übereinander, nichts Feineres als ~10 cm in Mengen);
  Quartier-Gruppe an der Haustür eines Hofs mit Tür zur Sonne (`W.hof_p`, `W.hof_wk`; Lupen-Azimut `150 − Grad(hof_wk)`); Gewehrausgabe neu (Wagen mit Speichenrädern am Straßenrand `rad()/wagen()`, Bäume „jung“ mit Krone, Tische auf Böcken, offene Kisten, Schreiber, 26 lockere Gruppen, kurze Schlangen), `Momente.ausgabe` 12 s (nimmt vom Tisch, reicht, wiegt, bei Fuß; Feldwebel mit Bauch und Schnauzbart); `buschel()` (Grasbüschel; Heide: Wacholder, Heidekraut, Kiesel, Maulwurfshügel). Zweiter Test: `vast-weihnacht-19` -> `ausgabe/muster/lechfeld_bewegungstest2_720p.mp4` (Ausreißermessung ohne Befund, nicht in Bewegung gesehen). Nächster ZIEL-Branch: `-20`.

## Rückmeldung 13.12. zum zweiten Bewegungstest (umgesetzt, dritter Test = `vast-weihnacht-20`)
- **Wer sich bewegt, bewegt die Beine** (Mensch wie Tier), nichts gleitet. Dafür `leben.Herde`: Tiere stehen an festen Flecken, heben den Kopf, drehen mit Trippelschritten, gehen mit Schrittfolge passend zur Wegstrecke, grasen weiter. Reine Funktion der Zeit. Genutzt für Schafe, Kühe (Weide und Graben), Pferde, Hühner. Hund (`hund()`), Kuhgespann (`Leben.kuhgespann`) und Bauer laufen mit Gangphasen. Der Schäfer steht fest (`schaefer_ort` springt nur alle 120 s).
- **Gesichter:** die mit Kugelwangen/Kugelnase (`front.augen(nah=True)`) im Lechfeld NICHT mehr verwenden. Neu `lechfeld.gesicht(g, art, bart)`: kleine Augen, Brauen, Nasenkeil, Mund, Ohren. Bei je Bild neu gebauten Figuren `art` IMMER fest angeben – der Zähler ließ das Gesicht sonst von Bild zu Bild wechseln (das war das Flimmern der Bäuerin).
- **Übergaben:** Gegenstände werden aus den TATSÄCHLICHEN Händen berechnet (`fig.hands`), nie frei bewegt; Figuren so nah stellen, dass die Arme reichen (Reichweite ~0,56 m, mit `lean` ~0,65 m). `momente.ausgabe/quartier(u, pruef=[])` liefert die Abstände Hand–Griff (zuletzt ≤ 2–3 cm). Fenster einer Szene nie über den Umlauf (12 s / 10 s) legen.
- **Mengenfigur** `lechfeld.mann()` rund modelliert (keine Blöcke). **Grasbüschel** (spitze Dreiecke) sind aus (`buschel(gras=False)`); Nahbereiche bekommen `feinboden()` (0,5-m-Raster, läuft am Rand weich in den groben Boden aus; kahle Stellen, Laub).
- Lupen von der Sonnenseite und in Seitenansicht stellen (Quartier: `165 − Grad(hof_wk)`, Ausgabe: Azimut 340).
- Prüfbilder: `t_gang.py` (Figuren, Herde), `t_momente.py OUT AZ HZ` (Bildfolge der Handlungen).
- Rückmeldung zum dritten Test: gefällt („gut, noch nicht sehr gut“). Fehler: Gewehr ging bei der Übergabe durch den Tisch (Kolben bis 16 cm unter der Platte). Behoben (flachere Haltung). **Regel:** bei jeder Handlung an Möbeln die Durchdringung MESSEN (Netzpunkte des Gegenstands gegen Tischplatte/Boden über den ganzen Ablauf), nicht nur die Hände.

## Block E, erste Fassung (13.12.): `code/e_lechfeld.py` (152,0–201,6 s), Machart Vogelperspektive + Lupen
- Sechs Einstellungen, weich überblendet (`SCHNITT`): Anflug/Marsch im Regen -> Nacht · Gewehrausgabe · Unterricht · Feldgottesdienst · Stricke · gezeichnetes Gerücht (Strichzeichnung über abgedunkelter Welt, weil für das Lechfeld nicht belegt). Rotes Feindbild-Zeichen oben links (`feind()`, Stufen 2/3/4).
- Menschen an der Ausgabe gehen: Schlangen rücken im 7-s-Takt auf (`Leben.schl`), Schlenderer über `Herde` mit `LF.mann`.
- Vast: `vast-weihnacht-21` (6 Teile, 404 s). Datei `ausgabe/muster/blockE_v1_720p_mit_ton.mp4` (nur Sprecher, keine Geräusche/Musik). Ausreißermessung ohne Befund; nicht in Bewegung gesehen, Ton nicht gehört. Nächster ZIEL-Branch: `-22`.
- Eigene Kritik: Unterricht und Stricke kahl (viel leerer Boden), gezeichnete Passage schlicht (Strichfiguren), Totale im Regen blass, Boden an der Ausgabe noch fleckig; Räder/eigene Schatten noch offen.

## Erste fünf Minuten in der neuen Machart (13.12., Auftrag des Nutzers nach Block E v1)
- **Rückmeldung zu Block E v1:** halbfertige Zwischenstände helfen ihm nicht („was soll ich damit anfangen“). Konkret: Gehen bei 166–168 s stimmte nicht (Drehen ohne Beine, dann Riesenschritt), bei 173 s „saßen sie in der Luft“; GUT fand er, dass im Hintergrund etwas geschieht; zu „40 km“ wollte er eine Strecke auf der Karte mit Herauszoomen. Vereinbart: erst die ersten 5 Minuten (0–304,2 s) fertig bauen, dann EINE Fassung schicken – nichts mehr, was ich selbst für unfertig halte.
- Umgesetzt in Block E: `leben._trap` (gleichmäßiger Gang), 16 Gangphasen, kleine Tritte beim Drehen; Unterricht: Kompanie steht im Halbrund; Nachtkarte mit 40-km-Runde (Strecke NICHT belegt, „shown for scale“).
- **Szenen 0–304,2 s:** `a_brief` (0–76,2) · `c_aufbruch` (76,2–152,0) · `e_lechfeld` (152,0–201,6) · `f_fahrt` (201,6–304,2; erbt Karten/Zeitstrahl/Noten/Blätter von `w03_fahrt`). `w01/w02/w03` bleiben als alte Fassung liegen; `w04_befehl` schließt bei 304,2 an.
- **Neue Modelle:** `schwandorf.py` (Stadt aus OSM-Grundrissen `data/schwandorf-osm.json`, Auswahl „1914“ ANGENOMMEN) + `stadtleben.py` (Markt: Anschläge, Zulauf, Spaziergänger, Fuhrwerk, Kinder, Hund) · `abschied.py` (Meldestelle am unteren Markt mit aufrückender Schlange und Unterschrift-Handlung `am_tisch(u)`, Bahnhof am echten Gleis mit Zug, Menge, Kreideschrift) · `muenchen.py` (Schulhaus im Blockrand-Viertel, Tram, Passanten `auf_weg`, Träger, Tauben, 3 000 Mann als Exemplare, um Wenzl 26 ausgearbeitete Männer, `koenig()`) · `verladen.py` (Nachtverladung am Bahnhof LAGER-LECHFELD im Lechfeld-Modell an den abgestellten Güterwagen y 452–539; Handlung `moment(u)`: Mädchen reicht Wenzl einen Apfel) · `umland.py` (`land()` Bauernland/Dörfer/Ruinen für Aachen, Belgien, Löwen; `stadt()` Altstadt um die Börse von Lille).
- Muster für Lupen in einer Szene: erst Lupenbild rendern (`R.end(None, …)` -> quadratisch zuschneiden), dann Hauptbild, dann `KG.lupe(o, bild, (1500, 350), 225–240, anker=cam.px(Ort), titel, unter, seite="l", ein=…)`. Je Bild neu gebaute Netze über `_mesh` freigeben (R.mesh liefert ein Tupel: `alt[0]`).
- Kartendaten: Overpass bricht über den Proxy ab; `https://api.openstreetmap.org/api/0.6/map.json?bbox=…` geht (kleine Ausschnitte).
- Prüfbilder einer Szene: Skript wie `szene_still.py` (Szene importieren, `Z.frame(ta - Z.A0)`).
- Offen / eigene Kritik: Block A (0–36,6) ist noch die alte Fassung (Brief nah, Graben bei Tag); Mengenfiguren werfen keinen eigenen Schatten; Rhein/Aachen-Landschaft einfacher als Lechfeld; Abteil-Lupe dunkel; Fahrt-Stationen nutzen die alten Sets aus `reise.py` mit neuer Umgebung.

## Erste zehn Minuten in der neuen Machart (13.12. nachts, drei eigene Kritik-Schleifen im Auftrag des Nutzers)
- Folge 0–606,2 s: `a_brief` (0; 76,2) · `c_aufbruch` (76,2; 75,8) · `e_lechfeld` (152,0; 49,6) · `f_fahrt` (201,6; 102,6) · `g_befehl` (304,2; 40,6) · `w05_ypern` (344,8; 26,0; alte Kartenszene, passt) · `i_gheluvelt` (370,8; 95,8) · `j_rache` (466,6; 50,8) · `k_linie` (517,4; 88,8). Die alten `w04`, `w06`–`w08` sind ersetzt.
- Neue Module: `abteil.py` (helles aufgeschnittenes Abteil für Lupen; eigenes env/lights, mit `zurueck()` wiederherstellen), `befehl.py`/`g_befehl.py`, `gheluvelt.py`/`i_gheluvelt.py`, `rache.py`/`j_rache.py`, `messines.py`/`k_linie.py`. Annahmen stehen jeweils im Dateikopf.
- Schleife 1 (0–5 min): Abteil-Lupe unlesbar → `abteil.py`; Gefangene nicht sichtbar → Kamera an die Luke; Verladung zu dunkel; alte Puppe im Unterstand → `landser`; Marktbank-Lupe von hinten/dunkel → gedreht, aufgehellt. Minute 5–10 (alte Machart) unbrauchbar → Neubau.
- Schleife 2: j_rache farbiger/lesbarer; Nebelbilder in i_gheluvelt (beige Fläche mit Pünktchen) und k_linie (heile Häuser, Leuchtkugel wie Mond, dunkle Lupe) bemängelt → Runde 3.
- Schleife 3: Liegende im Nebel als Figuren lesbar, Messines zerschossen, Leuchtkugel mit Rauchspur; **Lichtsprung bei 561,2 s** behoben (Sonnenrichtung/Schattenkarte werden jetzt mit der Kugel eingeblendet statt umgeschaltet).
- Lehre: Wo Licht „an“ geht (Leuchtkugel, Feuer), nie Richtung/Schattenkarte hart umschalten – alles über denselben Verlauf blenden und mit `mess.py` nach Sprüngen suchen.
- Speicher: Container hat 15 GB; mehrere parallele lokale Render haben ihn einmal neu starten lassen → jeden lokalen Render mit `flock <scratch>/render.lock` hintereinander.
- Vast-Zielbranches verbraucht bis `vast-weihnacht-30`.
- Bekannte Schwächen: Block A 0–37 s noch alte nahe Kamera; Gerücht-Zeichnung in e_lechfeld schlicht; Nebelabschnitt Geluveld (396–408 s) recht einfarbig; j_rache Trichter flach, Briten klein; Mengenfiguren ohne eigenen Schatten; keine Geräusche/Musik. Alles nur an Standbildern/Messwerten geprüft.

## Überarbeitung 0–5:04 nach Rückmeldung zur 10-Minuten-Fassung (13.12.): Mischung Vogelperspektive + echte Nahaufnahmen, kaum Schnitte
Rückmeldung des Nutzers (sinngemäß): Zooms nicht flüssig genug (0:12, 0:36), Nahaufnahmen der frühen Fassungen fehlen (Zeitung!), so wenig Schnitte
wie möglich (Schwenk statt Schnitt, z. B. Schlange→Bahnhof), bei Ortswechseln hinaus auf die Karte und wieder hinein, Karte→Zug „genüsslich“ als
Stilmittel, ein einheitlicher Zug, Stricke eindeutig zeigen (Schlinge, eine je drei Mann, eine Kompanie), Lille: Arme am Boden. Bündniskarte bleibt.
- **Machart jetzt:** je Ort EINE durchgehende Kamera, die aus der Vogelperspektive in echte Nahaufnahmen derselben Welt fliegt und wieder hinauf;
  Lupen nur noch für Nebensachen. Ortswechsel nur über die Karte mit `gemein.Kartenflug` (Karte und Welt deckungsgleich, runde Öffnung um den Ort,
  `karte_legen`). Gemeinsamer Kartenstand der Übergabe 152,0 s in `code/karten.py` (`bayern`). Im Lechfeld-Raster gilt `nord = -18.8`.
- **Module neu/umgebaut:** `a_brief` (+ `stadtleben` neu, Wege an Hinderniskapseln, `pruefe()`), `c_aufbruch` (+ `abschied`, `muenchen`, `volk` neu),
  `e_lechfeld` (+ `e_nah` neu), `f_fahrt` (+ `transport` neu = EIN Zug für alle Orte; `verladen`, `reise`, `abteil`, `umland`).
- **Lehren:** (1) `drei.ramp` ist schon weich, nicht doppelt glätten. (2) Kartenflüge über einen vorgegebenen Verlauf von ln(Abstand) führen
  (monoton, PCHIP), schnell durch die leeren Kartenhöhen, langsam über dem Detail; Kippen schon vor dem Flug beginnen. (3) Hast am fertigen Video
  messen: mittlere Bilddifferenz je Bild bei 160×90 grau (`wf/tempo.py`), ruhige Fahrt 3–7, über ~15 wirkt als Reißschwenk. (4) Fahrten nahe an
  Hindernissen als Augpunkt-Schlüsselbilder; in ein gehaltenes Blatt nur senkrecht von oben. (5) Der Renderer nutzt nur 4 Lichter.
  (6) Ein Vast-Server kann mitten im Lauf die Verbindung zu GitHub verlieren (`FEHLER Push`): Protokoll danach durchsuchen, Maschine löschen, neu rendern.
- ZIEL-Branches verbraucht bis `vast-weihnacht-34`.
- Offene Schwächen: Abblende 24,5 s und Kartenblende 33–36 s in `a_brief` sind keine Flüge; Dachflug Markt→Bahnhof (94–101 s) bleibt zügig;
  Gedankenbild des Gerüchts schwebt ab 195,5 s ohne Zuhörer; Karte im tiefen Zoom leer.

## Fassung 12 (ruhige Kamera, 0–5:04) und Runde 3 (0–10:07, neue Sprecherdatei) – 14.12.
- **Zuerst `UEBERGABE.md` lesen** (Wünsche des Nutzers, Lehren, Ablauf, Stand bei Übergabe). Vorgaben der Runde 3: `quellen/runde3-vorgaben.md`.
- Fassung 12 = `ausgabe/muster/…0-5min04_ruhige_kamera…` (Commit `0e113df`): stehende Einstellungen und Blenden. Rückmeldung: zu statisch; gewünscht ist die Kamera von Fassung 11, aber langsam.
- Neue Sprecherdatei (v2, +1,6 s ab Lechfeld; NICHT im Repository). Folge: `a_brief` 0 · `c_aufbruch` 76,2 · `e_lechfeld` 152,0 (51,2) · `f_fahrt` 203,2 · `g_befehl` 305,8 · `h_lage` 346,4 (ersetzt `w05_ypern`) · `i_gheluvelt` 372,4 · `j_rache` 468,2 · `k_linie` 519,0 · Ende 607,8.
  `k_linie` rechnet intern mit alten Stichzeiten (`DT = 1.6`). `i_gheluvelt` holt sein erstes Bild aus `h_lage.Szene.schlusskarte()`.
- Neue Module Runde 3: `ankunft.py` (Lille), `i_nah.py`, `h_lage.py`; `messines.py`/`rache.py`/`gheluvelt.py` stark umgebaut (alte `w0*`-Szenen laufen damit evtl. nicht mehr).
- Lehren: `gemein.strich(luecke=…)` im tiefen Kartenzoom = Renderzeit-Falle (`f_fahrt.Szene.gestrichelt` zeichnet nur im Bild); `.git` wächst durch geholte Vast-Branches (unerreichbare Pakete löschen);
  Warteschleifen auf Vast-Maschinen beenden, sobald die Maschine gelöscht ist; Prüfwerkzeuge in `werkzeug/pruef/`.
- ZIEL-Branches: `-44` (f_fahrt, j_rache, k_linie), `-45` (a_brief); weitere siehe `UEBERGABE.md` Abschnitt 8.

## Runde 4 (14.12., neuer Chat)
- Stand, Lehren und offene Schritte: `UEBERGABE.md`, Abschnitt „Runde 4“. Geändert: `c_aufbruch.py` (Kranfahrt Wenzl → König, `_rueck`, `WARP`), `j_rache.py` (Aufblende aus
  dem Schlussbild von `i_gheluvelt`), neu `werkzeug/pruef/hast.py`. Noch nicht auf Vast gerendert (Guthaben leer). Nächster ZIEL-Branch weiter `vast-weihnacht-52`.
