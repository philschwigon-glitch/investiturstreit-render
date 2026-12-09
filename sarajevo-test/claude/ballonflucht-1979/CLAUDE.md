# Ballonflucht 1979 – Arbeitsstand

Zweites Video des Kanals, gleicher Look wie `../sarajevo-1914` (dunkle Nachtkarte, Inter, Bernstein/Rot), aber mit echtem 3D.
Aufnahme: `audio/Ballonflucht komplett.mp3` (28:08 min). Regeln wie bei Sarajevo: Genauigkeit vor Effekt, nichts vorwegnehmen,
Angenommenes im Bild kennzeichnen, Quellen in `quellen/`.

## Technik
- `code/drei.py`: OpenGL ohne Grafikkarte (moderngl + Mesa llvmpipe; `pip install moderngl scipy mapbox-earcut`,
  `apt-get install libegl1 libgl1-mesa-dri libosmesa6`). Tiefenpuffer, 4x MSAA, Leuchten (Bloom), Pillow-Schriftebene, die an
  3D-Punkten haengt (`Overlay.tag`). `SCALE=2` = 4K. Rund 0,4 s je Bild in 1080p. Ein Prozess (GL vertraegt kein fork).
- `code/welt.py`: Gelaende aus Hoehendaten (AWS/Mapzen Terrain Tiles), Wald/Strassen/Haeuser aus OSM (heute), Grenze
  Thueringen/Bayern aus OSM, Ost/West aus heutigen Bundeslaendern (Natural Earth), Rest Europas aus historical-basemaps 1960.
  Projektion: mittabstandstreu um den Startplatz (Meter). `code/prep.py ROHORDNER` baut `data/` aus den Rohdaten.
- `code/modelle.py`: Ballon (25 m, Flickenbahnen), Plattform 1,4 m, acht Figuren, Vergleichshaus.
- Szenen: `python3 code/cXX.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]`; Ausgabe nach `ausgabe/` oder `OUTDIR`.
- Netz: `overpass-api.de` wird zurueckgesetzt, `api.openstreetmap.org` (API 0.6, Kacheln 0,02 x 0,03 Grad) geht.

## Stand (7.12.2026, abends)
Szenen (Zeiten = Sekunden der Aufnahme; jede Datei rendert ihren Abschnitt, Ton wird mit `ffmpeg -ss A0 -t DUR` unterlegt):
- `c00_cold_open.py` 0–68,2: Fassung 2 (`ausgabe/probe-cold-open.mp4`), Rueckmeldung des Nutzers eingebaut.
- `c01_teilung.py` 68,2–276,4: Karte als Platten (vier Zonen, Berlin-Sektoren, zwei Staaten), Lichtpunkte fuer Abwanderung
  (bis 1952 ueber die Grenze, danach ueber West-Berlin und die drei Luftkorridore), Saeulen je Jahr, 1953 (Staedte, Panzer),
  Mauer um West-Berlin (Ring 160 km, 44 km zu Ost-Berlin – passt zu 155/43 km), innerdeutsche Grenze als wachsende Wand.
- `c04_grenze.py` 276,4–347: Grenze im Querschnitt; `draw3d(t, cam)` ist von anderen Szenen aus nutzbar (c07).
- `c05_alltag.py` 346,6–445,9: Fassung 2 – ganze Modellstadt bei Nacht (Altstadt, Neubauviertel mit schaltbaren Fenstern,
  Fabrik, Kindergarten, Stasi-Dienststelle, Gefaengnis, Grenze am Horizont; Sinnbild, im Bild so gekennzeichnet),
  rote Fenster = Zutraeger (Anteil nur Sinnbild), 200.000 als 2000 Lichter, Zeitachse 1961–1979–1989, Kinder vor dem Zaun.
- `c06_poessneck.py` 445,9–529,6: Zoom nach Poessneck (OSM heute), Grenze 32,4 km Luftlinie suedlich („about 35 km“),
  danach Buehne mit den acht Figuren (Namen nur der im Text genannten Personen).
- `c07_hoch.py` 529,6–590,8: Grenzmodell aus c04, Einzelner am Signalzaun, „UP“, Hubschrauber-Skizze, Zeitschrift (Ballonfest).
- `c08_rechnung.py` 590,8–640,4: Ballon als Plan (Modell auf 20 m verkleinert), drei Tennisplaetze, Poessneck→Gera
  (40 km Luftlinie, Text „50 km“ = Strasse), Stoffbahn 850 m.
- `c09_erster.py` 640,4–756,8: Naehen, erster Versuch, Stoff zu durchlaessig, Taft aus Leipzig.
- `c10_zweiter.py` 756,8–862,2: zweiter Ballon, Streit, Wetzels steigen aus, Gasflasche auf dem Kopf, Ballon fuer vier.
- `c11_juli.py` 862,2–923,3: Flug am 4. Juli, Wolke, Landung „180 m short“.
- `c12_drinnen.py` 923,3–993,0: Familie im Grenzmodell (c04), Rueckweg.
- `c13_fund.py` 993,0–1064,6: Heimweg, Ballonfund, Stasi-Kreise, Peter geht zu Guenter.
- `c14_spuren.py` 1064,6–1150,8: drei Spuren (Leipzig, Tabletten, Zeitungsseite), laufen auf Poessneck zu.
- `c15_dritter.py` 1150,8–1260,6: dritter Ballon, 1.250 m², Einkaeufe (Punkte sinnbildlich), Wind, 15. September.
- `c16_start.py` 1260,6–1338,5: Fahrt, Start, viertes Seil, Brandloch (Welt aus c00).
- `c17_flug.py` 1338,5–1437,5: Flug, Scheinwerfer, Gas aus, Absturz bei `welt.ZIEL`.
- `c18_seite.py` 1437,5–1569,0: welche Seite?, Felder, Typenschild, Polizeiwagen (allgemeines Modell), Karte 18 km / 28 min.
- `c19_folgen.py` 1569,0–1687,7: Verhaftungen, neue Regeln, Zutraeger, Tote (Lichtpunkte), Haeftlinge, 1989, Schlusswort.
Damit ist die ganze Aufnahme abgedeckt. Offen: Rueckmeldungen einarbeiten, Uebergaenge, Ton, 4K.
Abweichungen Text/Karte: Leipzig „160 km“ (Luftlinie rund 90/117), Gera „50 km“ (40), Flugstrecke Luftlinie 17,8 km („18 km“).

Daten/Quellen neu: `data/zonen.json` (Zonen aus Natural-Earth-Laendern; Baden-Wuerttemberg von Hand geteilt, „approximate“),
`data/berlin.json` (Sektoren aus LOR-Ortsteilen, Geoportal Berlin / tsb-opendata), `data/osm-poessneck.json`,
`quellen/transkript.srt` (Mitschrift mit Zeiten). Jahreszahlen der Zuzuege (Notaufnahmeverfahren) in `c01` aus dem
Gedaechtnis; die im Text genannten Werte (129.000, fast 200.000, 331.000, 2,7 Mio.) stimmen damit ueberein, die uebrigen
Saeulen sind noch gegen eine Quelle zu pruefen (Heidemeyer 1994 / Bundesministerium fuer gesamtdeutsche Fragen).

Rueckmeldung 1 des Nutzers (0:00–7:25, eingebaut in c00, c01, c04, c05; auf den Rest noch zu uebertragen):
- Statt Textlisten ab und zu gezeichnete Bilder einblenden: `Overlay.picture(name, t, t0, t1, where, width, y, caption)` laedt
  `bilder/<name>.png` (Higgsfield `gpt_image_2_6`, 3:2; Stil: „Fine white chalk and engraving-style line illustration with dense
  cross-hatching on a very dark navy blue background, monochrome pale blue-white lines, one single accent colour amber-orange,
  no text, no lettering, no frame“; Karikaturen mit „Editorial cartoon with slightly exaggerated proportions“). Im Bild steht
  immer „AI illustration · not a photograph“. Keine Portraets lebender Personen, keine Anachronismen (Fernsehturm 1953!).
- Genau im Takt des Sprechers einblenden (Zonen einzeln), Gebiete am Boden aufleuchten lassen, Menschen als Figuren (nicht als
  Geldpunkte), Saeulen mit Abstand, kein stoerender Text oben links, wenn eine Szene es zeigen kann.
- Wald nie als Quadrat/Ausschnitt: `co.ground(d)` in c00 blendet den Wald mit der Entfernung aus; Grenzstreifen in c04 laeuft
  durchs ganze Bild. Noch neu zu rendern: c16–c19 (nutzen `co.ground`).
- `data/ostgebiete.json`: Gebiete oestlich von Oder und Neisse (historical-basemaps 1920, Sued-Ostpreussen von Hand, ungefaehr).

Rueckmeldung 2 des Nutzers (8.12., gilt fuer ALLES, vor allem 7:26 bis Schluss – Massstab ist das Sarajevo-Video):
1. Die Grenze endet nie: in der Laenge immer bis zum Horizont. Das Modell aus `c04` wird dafuer aneinandergereiht
   (`R.tiles`, setzt `draw3d` selbst und loescht es am Ende wieder). Nie eine Einstellung, in der ein Zaun „aufhoert“.
2. Die Karte ist ein Ganzes: nie nur Poessneck als Insel/Viereck im Leeren. `umland.Umland(R, w)` liefert weites Gelaende ohne
   Wald (`ground()`), Nachbarstaedte als Lichter, Strassen, durchgehende Grenze, Umriss und Toenung Ost/West (`draw(cam, ta=…)`)
   und Namen (`labels(o, cam, big=("Pößneck",))`). Bei Gera/Leipzig so weit aufziehen, dass man die Grenze und Deutschland sieht.
   OSM-Haeuser/Wald von Poessneck nur in der Nahsicht und weich ausgeblendet (kein Viereck).
3. Die Menschen zeigen: statt Symbolbuehne oder leerem Schauplatz eingefrorene Nahszenen wie bei Sarajevo – Wohnzimmer, Esstisch,
   Dachkammer mit Naehmaschine, Auto, Lichtung. Baukasten `innen.py` (Zimmer, Moebel, `figur()`/`cast()` mit Haltung: sitzen, knien,
   Arme, Kopf), gemeinsame Kulissen in `orte.py` (`wohnzimmer()`, `dachkammer()`, `familie_am_tisch()`, `gespann()`, Hauspunkte
   `HAUS_S`, `HAUS_W` – willkuerlich gewaehlt, im Bild kennzeichnen). Vorstellen der Personen in der Alltagsszene (aufleuchten lassen).
4. Wege werden gefahren: `Umland.route(a, b)` (Strassennetz OSM heute) + `umland.along(L, s)` + `umland.place(...)`; Auto mit
   Scheinwerfern (`innen.beams()`), Kamera faehrt mit. Dazu ab und zu ein gezeichnetes Bild (angespannte Gesichter im Wagen).
5. Spannung inszenieren (Schatten im Steinbruch, Flucht, Verbrennen im Ofen, misstrauische Blicke beim Einkaufen) – als Nahszene
   und/oder Bild, nicht als Textzeile. Der Zuschauer soll mit der Familie mitfiebern.
6. Qualitaet: kein Flimmern (keine deckungsgleichen Flaechen, duenne Linien in der Ferne ausblenden), mehr Detail an Ballon,
   Steinbruch, Lichtung, Naehszene. Text oben links sparsam; nie ueber hellen Flaechen.
7. Stadtmodell Poessneck = OSM heute (nicht 1979): im Bild als „street layout: today's map“ kennzeichnen, bis eine Karte von damals
   eingearbeitet ist. Figuren und Bilder ohne Portraetaehnlichkeit (reale, teils lebende Personen).
Einzelpunkte: 7:26 „two families live in this town“ -> in die Stadt zoomen, zwei Haeuser beleuchten, in eines hinein: alle sitzen
zusammen (Essen/Wohnzimmer), dort vorstellen. 9:28 Schwester legt die Zeitschrift hin, alle starren nachdenklich darauf, daneben
laufen die Ballonbilder. „technical books“: Buecher/Rechnen im Wohnzimmer, von dort in die Rechnung (9:53) hinein. 10:15 Einkauf:
Nahaufnahme, beobachtet werden. 10:32 Gera: mehr Staedte, Grenze, Karte; „back in Poessneck“: Auto faehrt zurueck. 10:43 Naehen: zu Hause,
detailreich, DDR-Stil. 10:58 Poessneck von oben mit Umland. 11:13 Fahrt zur Lichtung, Familien sichtbar, Ballon auspacken. 11:20
Steinbruch schoener. 11:24 Schatten: Spannung. „race off“: Flucht zeigen. „burns what's left“: Peter zu Hause am Ofen. „start over“:
Menschen beim Testen. 12:23 Leipzig: Grenze Deutschlands und mehr Staedte. „sailing club“: Einkauf als Bild. 12:32 detaillierter, zu Hause,
er ist zu sehen. 13:02 Flimmern beseitigen. Jede Fahrt Poessneck -> Lichtung: Strassen sichtbar, Auto faehrt, Bild der Insassen.

Rueckmeldung 3 des Nutzers (8.12., erster Abschnitt 0:00–7:26 = „die entscheidendsten Minuten“, eingebaut in c00, c01, c04, c05):
- Jede Einblendung aufs Wort (Wortzeiten per faster-whisper als Kommentar ueber `T` in c00); Bilder klein und am Ort, nie zu lange.
- c01: kein Jahreszaehler oben rechts; Abwanderung nach 1952 = von Rot in die blaue Insel West-Berlin (vergroessert, gekennzeichnet),
  von dort Flugboegen nach Hamburg/Hannover/Frankfurt. Schluss: Sturz auf die Grenze -> c04 beginnt als Hineinzoomen.
- c04: Grenze/Wald in jeder Einstellung bis in den Dunst (nahe + vereinfachte ferne Kacheln, Muster in y periodisch); Posten legt an,
  Schuss, Mann faellt vom Zaun (kein Blut); Schaeferhund mit Trab/Laufleine; ein Mann geht den Weg durch die Anlage ab.
- Begriffe des Nutzers: „erster Abschnitt“ = 0:00–7:26, „zweiter Abschnitt“ = 7:26–Schluss.
Stand zweiter Abschnitt: c06–c19 nach Rueckmeldung 2 neu geschrieben (Nahszenen, Umland, Fahrten). Hilfsmodule `a_heim.py` (c06/c07),
`d_gemein.py` (c12–c14), `f_gemein.py` (c17–c19); c09 importiert aus c08, c11 aus c10. Bilder je Block `bilder/a-…` bis `f-…`.
Bekannte Schwaechen: c10 dunkle Einstellung ~13:52, c09 Steinbruch-Huelle grob, c16 Brandloch grob, c17 Absturz schlicht.

Rueckmeldung 4 des Nutzers (8.12., erster Abschnitt; die TEXTREGEL gilt fuers GANZE Video, selbst mitdenken):
- Text oben links nur, wenn er etwas BENENNT, das man sonst nicht wuesste: Jahreszahl/Datum (1945, 1949, 1953, 17 JUNE 1953), Ort
  (BERLIN, MOSCOW, WEST BERLIN), Zahl (2.7 MILLION LEFT BETWEEN 1949 AND 1961, ROUGHLY 1 IN 6), kurze Sachaussage ueber das Gezeigte
  (ONE PARTY DECIDES EVERYTHING; FACTORIES, FARMS, SHOPS), Bauteilnamen. Dezent einblenden.
- KEIN Text, der nur den Sprechersatz nacherzaehlt oder kommentiert: „Germany started it…“, „deep inside the Soviet zone“, „on everything
  else they want the opposite“, „the West wants a Germany like their own countries“, „piece by piece…“, „where the big decisions are
  made“, „four years of argument“, „then they give up“, „two German states“, „the result is settled before they do“, „people have had
  enough…“, „the answer: Soviet tanks / the uprising is crushed“, „but it comes at a price“, „8 people / 2 fathers…“, „home-made / in
  secret…“. Solche Inhalte werden GEZEIGT (Bild, Aufleuchten, Szene) – Aufzaehlungen als Bilder nacheinander im Takt.
- „AI illustration · not a photograph“ entfaellt ueberall (Vorgabe in `Overlay.picture` jetzt `credit=None`). „(shown enlarged)“ weg.
- Fernkarten Rot/Blau (0:43–0:50, 1:07): keine Staedtelichter, nur GERMANY und Berlin. Nahkarten duerfen Orte zeigen (Lobenstein).
- Keine Zeitanzeige mehr im Pruefvideo. Uebergang 1:08 -> 1:09 weich (kein Aufploppen).
- 3:51: keine Flugzeuge/Boegen; Menschen gehen von Rot in die blaue Insel West-Berlin.
- 4:43: der Mann steht von Anfang an schon weit im Sperrgebiet (Striche hinter sich), kein Vorschiessen bei 4:48; Gang natuerlicher.
- Gelobt: Schussszene 5:33, Zeitstrahl 7:05, Panzer mit Datum.

Rueckmeldung 5 des Nutzers (8.12., zweiter Abschnitt, Regeln gelten ueberall): vollstaendig in `quellen/rueckmeldung-5.md`
(Regeln A–K + Einzelpunkte mit Zeiten; Videozeit des Pruefvideos + 445,9 s = Aufnahmezeit). Kurz: Textregel, kein Flimmern, keine
Staedtelichter, Figuren hochwertiger (Vorbilder `quellen/vorbild/*.webp`), Koerperlogik (nichts durchdringt etwas, Menschen gehen),
Fahrten professioneller, immer alle Beteiligten zeigen, saubere Uebergaenge, wiederkehrender Zeitstrahl (`code/zeit.py`), nur EINE
rote Grenzlinie, eigene Selbstkritik je Szene.

Rueckmeldung 6 des Nutzers (8.12., „finales Feedback“, 42 Punkte, Wortlaut + Befunde in `quellen/rueckmeldung-6.md`): Veredeln, nicht neu bauen.
- Entscheidungen: kein Sprechertext wird gekuerzt, nichts neu eingesprochen; Ton/Musik ganz am Schluss (Envato-Konnektor: nur Suche,
  Lizenz/Download macht der Nutzer; Higgsfield/Epidemic-Geraeusche duerfen genutzt werden; Auswahl vorlegen).
- `code/schnitt.py`: PAUSEN (ta, Dauer, Name) = stumme Bildpausen im Sprecherton; Szenen rechnen mit `SN.dauer(A0, A1)` / `SN.zeit(A0, t)`.
  Eingetragen: abheben 445,5 (1,6 s), sturz 1430,1 (9 s), stille 1433,9 (1,6 s), ankunft 1550,0 (4,5 s), opfer 1636,85 (1,6 s), abspann 1687,6 (18 s).
  Zusammenbau mit Ton: `werkzeug/schnittfassung.py RENDERORDNER ZIELORDNER [--hoehe 720]` (setzt die Pausen als Stille in den Ton).
- Eingebaut (alles nur an Standbildern geprueft): c00 Ballon ab Bild 1, Schilder an der Plattform; c01 Lichtboegen, Rueckschnitt zum Ballon;
  c04 Gangtafel (Schritte passend zum Weg, Fussspuren am Aufsetzpunkt), Klettern am letzten Zaun ohne Durchdringung; c05 sieben
  Einstellungen statt langem Flug, Abheben zur Grenze; c06 Start ueber Deutschland, Erde/Mond-Vergleich; c07 Heft auf dem Tisch;
  c08 Tennisplaetze; c09 Leipzig-Vergleich (vier verkuerzte Stuecke, „not to map scale“ – Entscheidung des Nutzers offen);
  c11/c12 Boeden, Huelle bleibt liegen; c14 Stasi-Teil im Wechsel mit Guenter/Karte/Peter, Suchring gestrichelt rosa (nur die Grenze
  ist rot und leuchtet); c16 Zeitstrahl der Nacht (≈ 0:00 / ≈ 1:00 / ≈ 2:00); c17 Sturz in drei Einstellungen, Flugzeit-Uhr;
  c18 Feldervergleich, Umarmung; c19 Opferlichter im Takt, Abspann 18 s. Mikrobewegungen: Klasse `Leben` in c06 (von c07/c08/c10 genutzt).
- Autos (Punkt 20): `umland.Fahrt.draw` setzt den Wagen auf das Strassenband (`um.hz + 0,97`), Bodenschatten (`innen.schatten`), Federn;
  `innen.beams()` = neun ineinanderliegende Keile (weich). Moped c16 und Polizeiwagen c18 ebenso.
- c17→c18 und c18→c19 blenden aus dem letzten Bild der Vorszene ueber (rendert beim Start ein Standbild der Vorszene per Unterprozess).
- Offen: Uebergang c05→c06 (Sprung von 2,5 km auf Deutschland), Stichflamme c10 ueberstrahlt, hellblauer Splitter an der
  bayerisch-tschechischen Grenze (erstes Bild c06), Klettern an den mittleren Zaeunen c04, Politur Prioritaet 5/6, Ton, 4K.

Rueckmeldung 7 des Nutzers (8.12., blockweise, Wortlaut in `quellen/rueckmeldung-7.md`; weitere Bloecke stehen aus):
- Block 1: c01 wieder weisse Sinnbild-Flieger auf den Boegen ab West-Berlin (`plane()`); c05 Fassung 3 = sechs ruhige Einstellungen mit fuenf
  Schnitten (`CUT` in `keys()`; Nachtrag des Nutzers: ein Schnitt ist in Ordnung, nur nicht viele, nichts Hastiges, niemandem soll schlecht werden)
  (`keys()`, Pruefmodus `python3 code/c05_alltag.py pfad`), Alltagsdetails nach `quellen/alltag-ddr-1979.md` (Werktor, Bus, Kiosk, KONSUM,
  Kohlehaufen, Telefonzelle …), Boden als gemalte Schicht ohne Tiefenpruefung (Flimmern kam von deckungsgleichen Boden-/Feldflaechen).
  c06 beginnt als Aufstieg ueber der Grenze (Anschluss an das Abheben in c05). Alles nur an Standbildern geprueft, noch nicht neu gerendert.
- Richtwerte c05-Fahrt (Pruefmodus): nahe am Boden hoechstens ~15 m/s, in der Hoehe ~45 m/s, Schwenk unter ~16 Grad/s. Die Altstadtfahrt entfiel.
- `schnitt.STUMM` = Stellen, an denen der Sprecherton stumm geschaltet wird (Versprecher 293,40–294,38).

- Block 2 (zweiter Abschnitt, gilt als Fehlertyp fuers GANZE Video; eingebaut 8.12., nur an Standbildern geprueft):
  * Baeume verschwinden nie: `R.hide` NICHT mehr verwenden. Stattdessen feste Sichtschneisen beim Bau: `welt.sichtachsen()` +
    `welt.freihalten()`, `Umland.lichten()`, `umland.Fahrt.sichtfrei()`, `co.lichten()` (c00-Welt), `f_gemein.SCHNEISEN`.
  * Sprechblasen mit Symbol statt Text bei erzaehlten Wortwechseln: `blase.zeichne()` / `blase.wechsel()` (zelt, haken, frage, ruf,
    telefon, ballon, nein, auge, segel). Genutzt in c07, c08, c09, c10, c13, c15, c18.
  * Zeitstrahl `zeit.py`: jede Marke hat eine Zeile, WAS war (1961 THE WALL IS BUILT, 1989 THE WALL OPENS); `Z.geschichte()` mit drei
    Ausschnitten (Jahrzehnte, Monate 1978–79, Sommer 1979); Unbelegtes als gestrichelte Klammer mit „≈“. Nur zeigen, wo er etwas erklaert.
  * Plattform: `modelle.gruppe()` = EINE Aufstellung fuer alle Szenen, alle innerhalb der Leine (`modelle.rails()` aussen um die Pfosten);
    c00 `crew()`, `f_gemein.gruppe_plattform()`, `c16.crew8()` nutzen sie. c08 (Plan) nutzt noch `mo.people()`.
  * Sitzen: `innen.figur()` setzt Kinder AUF die Sitzflaeche (`beine=`, `pole=`); Haende an die Tischkante, nicht durchs Tischtuch.
  * Gesten: fast still (ein Nicken, Unterarme leicht heben); `Leben`-Ausschlaege halbiert. Kameras: keine Risszooms, Schwenk < ~15 Grad/s.
  * c12: Waldband im Schutzstreifen, Versteck hinter Hecke (Streife geht davor vorbei); c13: Fussweg querfeldein (5,5 + 14 km, Wagen
    am Wegende – passt nicht zum Startplatz aus c11, Entscheidung des Nutzers offen), Morgenkarte statt Tischszene; c17: Sturz-Pause als
    eine Einstellung; c19: Wege zu den Westgrenzen von CSSR/Ungarn/Bulgarien (nicht im Projekt belegt), juengstes/aeltestes Opfer als Figuren.
  * Pausenende-Falle: bei tc = P + D liefert `SN.zeit` keine Pause mehr, ta steht noch auf P – Zustaende in Pausen aus tc ableiten.
  * `schnitt.STUMM`: zweiter Eintrag 1582,05–1582,30 (doppeltes „then“, nur gemessen; Luecke 1,12 s).

Rendern auf Vast (ohne Fernzugang): `werkzeug/vast-lauf.sh` als Startauftrag einer Mietmaschine (ubuntu:24.04, NVIDIA nativ, keine
Mesa-Vorgaben), Umgebung SZENEN/PAR/ZIEL; jede fertige Szene wird per Deploy-Key auf den Branch `vast-ergebnis` gepusht. Der Schluessel
entsteht auf der Maschine aus der Vast-Kontovariable `RENDER_DEPLOY_SEED` (`werkzeug/vast-schluessel.py`); nie Schluesselmaterial ins
Repo/Log. Schreibtest: `werkzeug/vast-schreibtest.sh` (Branch `vast-schreibtest`). Dateien > 100 MB nimmt GitHub nicht an (4K: stueckeln).

Baukasten (neu): `umland.py`, `innen.py`, `orte.py`; Daten `data/strassen-umland.json` (OSM-Korridore Poessneck–Startplatz,
Poessneck–Gera), `data/strassen-fern.json` (Natural Earth). `code/t_kit.py` = Pruefszene fuer den Baukasten.

Merker:
- `mo.person(g, x, y, …)` schaut in Richtung (x, y) vom Ursprung; fuer freie Aufstellung `person(sub, 0.001, 0, …)` (Blick +x)
  und danach `mo._put(g, sub, x, y, 0, winkel)`.
- Linien haben keine Modellmatrix (Hoehe einrechnen). `Renderer.instances(mesh, inst)` setzt Exemplare je Bild neu
  (Lichtpunkte, Fenster). `draw(..., count=n)` zeichnet nur die ersten n Ecken (wachsende Waende, `welt.ribbon`).
- `R.hide` (Schnitt um die Sichtlinie) blendet auch instanzierte Netze aus: fuer Markierungen `R.hide = 0` setzen.
  `R.instances` fasst hoechstens so viele Exemplare, wie das Netz beim Anlegen bekam. Linien mit Modellmatrix:
  `R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes())`, danach mit `cam.VP` zuruecksetzen.
- Ein Renderprozess nutzt die 4 Kerne fast aus; mehrere zugleich bremsen sich. 1080p: 0,15–0,4 s je Bild.
- Wunsch des Nutzers: Hervorheben durch Aufleuchten am Modell statt Text mit Strich; Striche nur bei Einzelteilen.
  Mehr Kamerafahrten/Umkreisungen und Modelle als bei Sarajevo. Nicht auf Rueckmeldung warten, weiterarbeiten.
- Offen: Amt Neuhaus, Lizenz historical-basemaps (GPL-3.0) klaeren oder ersetzen, 180-Meter-Zeile („by the family's
  account“), keine KI-Portraets lebender Personen, Musik/Geraeusche (erst Auswahl vorlegen), 4K-Schlussrender.

Block 3 (Abschnitt 1, 3:58): kein Rueckschnitt zum Ballon mehr bei "a state that people are running away from has two options" (`RUECK = []` in c01).
Die Karte bleibt stehen und zeigt die zwei Wege selbst: Weg 1 (241,8-245,0) das Land wird hell, der Strom nach West-Berlin versiegt; Weg 2 (245,2-247,5) eine rote Linie laeuft um das ganze Land.
Merker: Rueckschnitte zum Ballon nur, wo der Satz vom Ballon oder von der Flucht der Familien handelt.

Block 4: (a) Blinken duenner leuchtender Linien (Grenze bei 7:16) lag am Renderer, nicht an der Szene: Linienkante jetzt als gerade Rampe
(`LFS`), Hellpass des Leuchtens mit vier Abgriffen und Nachbar-Schwelle (`BRIGHT_FS`). Gilt fuer alle Szenen -> alle neu rendern.
Langsames Pulsieren der Grenze nur noch +-7-8 %. Merker: keine Helligkeit an Pixellage haengen; bei Verdacht Bild fuer Bild messen.
(b) 4:14-4:24: zwei Bilder `bilder/stacheldraht.png`, `bilder/mauerbau.png` (`STUFEN` in c01) – erst nach Freigabe erzeugen; fehlen sie, laeuft die Szene ohne.

Block 5 (Abschnitt 2, eingebaut 9.12.): Hinweiszeilen unten links ueberall aus (`HINWEISE = False` in drei.py; Wortlaut in
quellen/hinweise-videobeschreibung.md fuer die Videobeschreibung). Linien: Kante pixelgenau (`vpx`/`vhw` in LVS/LFS). Sprecherton: vier
weitere STUMM-Stellen (752,48 Knacken; 1056,76 abgebrochenes "f"; 445,5; 1430,0). Zeitstrahl: neue einheitliche Tafel `Z.faden` in zeit.py
(hoechstens vier Stationen unter der Linie, gefuellte Strecke, eine Zahl, Namen DECISION -> BALLOON 1 -> 2 -> 3; die Angaben zum Zeitstrahl
weiter oben in dieser Datei sind damit ueberholt; c05 unveraendert; in c17 entfaellt die Tafel). c09: `Strassenfahrt` (Wagen auf der Linie
des Strassenbands, Raeder auf dem Hang, Haenger eigenes Netz), fester Anker fuer "BORDER", Huelle rutscht deckend vom Haenger. c12: Wald neu
(`_wald()`, Schneise kahl, feste Sichtachsen `frei()`). c15: Gang aus dem Laden neu (`_abgang`, echte Tuer); Stoffkaeufe: Quellen sagen
"all over the country", Karte unveraendert (quellen/ORTE.md). c18: nur EINE Grenzlinie auf der Karte bei "which side of a line";
Aufstieg aus der Strassenszene in die Karte ohne Schnitt (`steig()`, Klasse `Ort`). Ton-/Musikauswahl: werkzeug/ton_auswahl.py ->
ausgabe/vertont/ton-auswahl.html + ton-plan.md, je Stelle DREI Optionen; Hoerproben fehlen noch (Abruf von pdn.epidemicsound.com wurde im
Auto-Modus abgelehnt – nicht umgehen, Nutzer entscheidet); Musik-Hoerproben erst, wenn der Nutzer die Envato-Stuecke in Drive legt (wie bei Sarajevo).

Block 6 (Abschnitt 2, 9.12., Wortlaut in quellen/rueckmeldung-7.md): c12 bekommt Scheinbaeume – durchsichtige, blaeuliche Baeume ueberall dort,
wo der Wald nur fuer die Sicht ausgespart ist (`geist`, `GEIST_A/C/G`; erst Tiefe mit `draw(depth_only=True)`, dann Farbe: nur EINE Schicht je
Bildpunkt). Die Sperranlagen selbst (letzter Zaun bis Kolonnenweg) bleiben kahl – sie waren es wirklich. Schnitt bei C_MINE entfaellt (eine
Kamerafahrt, die sich senkt); Rain/Hecke bleibt bis Szenenende stehen (sprang 0,5 s nach dem Schnitt weg = "Wiese springt" bei 9:00).
Offen: 7:38 Ballon flimmert (c11, ta 903,9) – beim 4K-Lauf pruefen. Plan des Nutzers: kein weiterer Zwischenrender, nach Freigabe von
Abschnitt 1 und der Vorab-Stelle 8:00–8:40 direkt 4K; Ton kommt danach unter die 4K-Fassung.

Block 7 (9.12.): rote Grenzlinie nie mehr mit `depth=False` in 3D-Szenen – sie lag sonst VOR Turm, Masten, Baeumen. Stattdessen
`R.line(..., depth="vorn"[, vor=0.5])`: Tiefenpruefung mit Vorhalt (Standard 1,2 % der Entfernung fuer Nahszenen; `vor=0.5` fuer Landschaften,
damit ferne Hoehenzuege die Linie nicht zerstueckeln). Umgestellt: c00, c05, c11, c16, c17, c18, c19, umland, f_gemein. Reine Kartenaufsichten (c01) unveraendert.

4K-Lauf (9.12., nach Freigabe von Abschnitt 1 und der Vorab-Stelle c12): Vast-Instanz 64955071 (Label ballonflucht-4k, SCALE=2, PAR 7,
ZIEL `vast-ergebnis-4k`, Stand 6c5b2d9). `vast-lauf.sh` stueckelt Dateien > 95 MB verlustfrei in `<name>.teilNN.mp4` – lokal mit
`ffmpeg -f concat -c copy` wieder zusammensetzen, dann `schnittfassung.py`. Nach dem Lauf Instanz loeschen. c11: Huelle blendet einschichtig
aus (Flimmern 7:38 war doppelte Transparenz, kein Aufloesungsproblem). c12: Rodung mit Stuempfen/Aufwuchs, junge Baeume vor dem letzten Zaun
(Annahme; Auftrag des Nutzers: "so nah an das, wie du es am ehesten vermutest"). Ton kommt danach unter die 4K-Fassung.

Ton fertig (9.12.): Geraeusche `werkzeug/ton_mischung.py`, Musik `werkzeug/ton_musik.py MUSIKORDNER ZIEL D` (Auswahl in ausgabe/vertont/ton-wahl.md,
M5 = D Clocks; Musik -40 LUFS, Stuecke liegen nicht im Repo). Fertige Fassung = 4K-Bild der beiden Abschnitte per `-c copy` aneinandergehaengt + `ton-abschnitt1/2.wav`
(Abschnitt 1 auf die Bildlaenge 447,4 s gekuerzt, sonst liegt der Ton von Abschnitt 2 um 0,1 s zu spaet). Pegel und Einsaetze nicht abgehoert.

Ton-Uebergabe (9.12., abends): der Nutzer gibt Musik/Ton an einen anderen Bearbeiter ab – Stand, offene Punkte und Bausteine in `quellen/uebergabe-ton.md`.
