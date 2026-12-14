# Kaiphas (neu) – Arbeitsstand

Drittes Video des Kanals. Eigener, neuer Ansatz auf dem Baukasten von `../ballonflucht-1979` (Best Practice). Aufnahme:
`audio/Kaiphas_komplett.mp3` (29:36 min, englisch), Mitschrift mit Zeiten `quellen/transkript.srt`.
Branch `claude/sarajevo-1914-video-nxtfnk`, kein Pull Request. Vom parallelen Versuch (`claude/kaiphas-video`) wird NICHTS uebernommen
(Auftrag des Nutzers, 9.12.) – ausser dem, was der Nutzer selbst bereitgestellt hat: Ton, `quellen/referenz-philipp/` (KI-Skizzen: nur
Anlage und Stimmung, keine Masse), `quellen/faktencheck-tempel-recherche.md` (Baumasse, Kurzfassung in Abschnitt 10),
`quellen/extern/` (Ordnance Survey 1865, Ritmeyer BAR 1989), `quellen/philipp-tempelberg-referenz.png`.

## Vorgehen (mit dem Nutzer vereinbart, 9.12.)
1. Drehbuch fuer den ganzen Film (`quellen/drehbuch.md`) – Freigabe abwarten, bevor Szenen gebaut werden.
2. Drei bis vier Standbilder fuer den Look von Jerusalem – Freigabe.
3. Musterminute (0:00–1:27) fertig bauen – Freigabe. Erst dann der Rest, am Stueck.
4. Ton/Musik von Anfang an im Drehbuch mitdenken; 4K am Schluss.

## Regeln (aus Ballonflucht, gelten vom ersten Bild an)
- Ein Hauptmodell (Jerusalem um 30), Kamera auf Karten- bis Dachhoehe; keine Fahrten durch Menschenmengen, kein neuer Renderer, kein KI-Video.
- Nahe Menschenmomente als gezeichnete Bilder im Kanalstil (Higgsfield, erst nach Freigabe), Gesichter nur angedeutet, klein und am Ort.
- Text im Bild nur zum Benennen (Jahr, Ort, Zahl, Bauteil, Quelle); nie den Sprecher nacherzaehlen. Jede Einblendung aufs Wort.
- Kein Flimmern (keine deckungsgleichen Flaechen, duenne Linien in der Ferne ausblenden), ruhige Kamera (Schwenk < 15 Grad/s, keine Risszooms).
- Nichts schwebt, nichts durchdringt etwas. Nur EINE Farbe je Bedeutung: Rot = Rom, Bernstein = Hervorhebung, Blau = Juenger.
- Genauigkeit vor Effekt; Angenommenes in `quellen/` festhalten. Kein Sprechertext wird gekuerzt, nichts neu eingesprochen.
- Zurueckhaltung bei Gewalt (Geisselung, Kreuzigung, Opfer): aus Abstand und ueber Gegenstaende.
- Einfach und kurz erklaeren; ehrlich sagen, was nur an Standbildern geprueft ist. Nichts Privates ins Repository.

## Stand 9.12. (spaet): Stadtmodell und Look-Bilder
- `code/prep.py ROHORDNER` -> `data/gelaende.npz` (Hoehen, 10 m, +-3,2 km; Meter um den Felsendom, x Ost, y Nord). `code/stadt.py` = das EINE
  Modell (z = Hoehe ueber Meer - 700): Gelaende, Tempelberg nach den Baumassen, Antonia, Palast, Mauern, Haeuser, Baeume, Wege, Menge (statisch),
  Soldaten (rot) auf den Hallendaechern, Nachtlichter, Fackelzug. Gemessenes/Angenommenes: `quellen/annahmen-modell.md`.
- `code/drei.py` neu: `Renderer.sonne(netze, center, radius)` = gerichteter Sonnen-/Mondschatten fuer Aussenszenen (nur statische Netze).
- `code/t_look.py still OUT n` (LICHT=morgen|nacht, TEXT=0/1): Look-Einstellungen; Ergebnis in `ausgabe/look/`. Wochenuhr `Look.uhr` ist ein Entwurf.
- Offen: Freigabe Drehbuch + Look durch den Nutzer; Stadttore, Rauch am Altar, Steinbruch bei Golgatha, Lampen kaum sichtbar, Tal zu flach;
  `schnitt.py` enthaelt noch Ballonflucht-Pausen; Wortzeiten selbst erzeugen. Alles nur an Standbildern geprueft.

## Stand 10.12.: Echtheit (Auftrag des Nutzers: "so echt wie nur moeglich", viele Details)
- Drei Rechercheberichte in `quellen/recherche-*.md`; Uebersicht belegt/angenommen in `quellen/annahmen-modell.md` (aktuell halten!).
- Eingebaut: Taeler vertieft (`TAELER`, `MULDEN` in stadt.py), Mauern/Tore/Teiche neu (`MAUER*`, `TORE`, `TEICHE`), Graeber im Kidron,
  Pilgerzelte, Gaerten im Norden, Golgatha mit Steinbruch/Garten/Grab, Markt im Tempel, Schlachtplatz, Becken, Rauch, Vorhang, Antonia/Palast
  nach Josephus. Der Look (Tag hell/warm, Nacht dunkel) ist vom Nutzer freigegeben.
- Entschieden (Nutzer, 10.12.): Koenigshalle ganze Suedseite; Nikanor-Tor oben an den 15 Stufen; Wochenzaehlung offen lassen
  (Laemmer-Szene ohne Wochentag in der Uhr, beim Abendmahl kein Lamm auf dem Tisch).
- Gethsemane (`gethsemane()`): ummauerter Olivenhain, Oelpresse vor Felsgrotte, Ritualbad; Weg fuehrt aussen herum zum Westeingang, Fackelzug
  endet dort. Aussentreppe am Osttor, gestufter Steinbruch, Kohlenfeuer in den Hoefen. Look-Bilder 1–9 in `ausgabe/look/`.
- Weitere Schauplaetze (Obergemach, Hof des Kaiphas, Praetorium, Weg nach Golgatha) bekommen ihren Detail-Durchgang, wenn ihre Szene dran ist.
- Offen: Drehbuch-Freigabe; Grotte wirkt noch wie ein Kasten; Steinbruch noch wenig lesbar; Lampen nachts klein;
  Warrens Felslinien-Karte (Commons, URL im Gelaendebericht) koennte die Punktschaetzungen ersetzen. Alles nur an Standbildern geprueft.

## Stand 10.12. (spaet): Drehbuch freigegeben, Musterminute
- Der Nutzer hat das Drehbuch freigegeben („Kannst loslegen“). Naechster Halt: Freigabe der Musterminute, dann der Rest am Stueck.
- `code/k01_montag.py` = Szene 0:00–1:27,4 (Drehbuch Nr. 1–5). `code/k_gemein.py`: `licht`, `uhr` (Woche, Klammer, Marke), `weg`, `bogen`.
  Szenen heissen `kNN_name.py`, Zeiten = Sekunden der Aufnahme, Ton wird mit `ffmpeg -ss A0 -t DUR` unterlegt.
- stadt.py: Soldaten als eigenes Netz (`m_sold`, `sold`, `sold_n` Eckpunkte je Soldat -> der Reihe nach aufleuchten mit `count`),
  `S.volk` = Orte der Menge (13 000). Rauch blendet aus, wenn die Kamera nah ueber dem Altar steht (sonst riesige Schleier im Bild).
- `code/prep_karte.py` -> `data/karte-levante.json` (Natural Earth, zugeschnitten; keine heutigen Stauseen). Bilder in `bilder/`.
- Kamera nicht naeher als ~60 m an Figuren (sonst sieht man die Kloetze); nicht in/unter Hallendaecher geraten (Standbild pruefen).
- Rendern auf Vast: `werkzeug/vast-miete.sh ANGEBOT URL(vast-lauf.sh am festen Commit) '{"SZENEN":"k01_montag:85.3","TEILE":"8","ZIEL":"vast-kaiphas","CRF":"19"}' LABEL 30 600`.
  `vast-lauf.sh` rendert jede Szene in TEILE Stuecken zugleich und schiebt JEDES STUECK EINZELN (`<szene>.NN.mp4`) auf den Branch ZIEL;
  hier mit `ffmpeg -f concat -c copy` zusammensetzen, Ton mit `-ss A0 -t DUR` darunter. Lehre vom 10.12.: Rendern dauerte nur ~2 min, aber
  das Hochladen EINER grossen Datei (178 MB) blieb zweimal stumm haengen (GitHub nimmt nichts > 100 MB) – sah aus wie ein Haenger beim Rendern.
  Fortschritt steht alle 20 s im Protokoll (`werkzeug/vast-protokoll.sh ID`). Maschine nach dem Lauf loeschen. Eine Maschine, die nach
  ~6 min noch kein „apt rc“ zeigt, loeschen und eine andere mieten. Angebote: POST /api/v0/bundles/ (Filter ohne "q"-Huelle).
- Musterminute: `ausgabe/muster/k01_montag_mit_ton.mp4` (1080p, mit Sprecher) – wartet auf Freigabe des Nutzers. Nur am Kontaktbogen geprueft.

## Stand 10.12. (Nacht): Musterminute überarbeitet (nach Rückmeldung des Nutzers)
- Wünsche des Nutzers (gelten für den ganzen Film): **keine harten Schnitte bei Annäherungen** – die Kamera fährt hin; Soldaten immer sichtbar, beim Wort rot; Rauch steigt; viele Pilger auch außerhalb des Hofs; **Landkarte kurz zeigen, wo Orte genannt werden** („unsere Stärke“); Schilder groß und klar, Römisches kräftig rot; nichts „schwebt“ (Uhr-Tafel wächst mit); keine leeren, unlogischen Flächen (Südseite!).
- Umgesetzt in `k01_montag.py`: eine Fahrt 0–24,5 s zu Kaiphas (Landkarte liegt 6,3–14,3 s darüber), Kartenwechsel als weiche Überblendung (Kameraschnitte nur unter der Karte), `KG.Karte`, `KG.schild`, `KG.strich`, animierter Rauch (`Szene.rauch`), Bilder `kaiphas`, `soldaten`, `gewand`.
- `stadt.py`: `ophel()` (Platz, Freitreppe, Bäder), `OPHEL`, Osttreppe an der Mauer entlang, Menge 19 000.
- Offen: Mauern ohne Quader/Gesimse (aus der Nähe kahl), Soldaten ohne Schild/Speer, keine Bewegung im Hof, Ton-Auswahlseite.

## Stand 10.12. (2. Überarbeitung der Musterminute)
- **WICHTIG: Die Zeiten in `quellen/transkript.srt` stimmen nicht mit der Tonspur überein** (ab 0:36 rund 2 s zu spät). Wortzeiten immer aus dem Ton messen:
  `pip install pocketsphinx`, freie Erkennung auf 16-kHz-Mono (siehe `quellen/wortzeiten-0-100s.json`: Wort, Beginn, Ende; Wörter teils falsch erkannt, Zeiten brauchbar ±0,1 s).
  huggingface ist in dieser Umgebung gesperrt (kein Whisper). Szene k01 endet bei 85,3 s („Caiaphas knows …“ beginnt 85,38).
- Wünsche des Nutzers (2. Runde): Landkarte **stufenweise** herauszoomen (Land – Ägypten – Syrien – Rom); Uhr kurz **rot**, wenn sie wichtig ist; nach der Karte zurück ins
  Einstiegsbild, dann schneller Flug im Bogen zu Kaiphas und **Blick aus seinen Augen** hinauf zu den Soldaten; **KI-Illustrationen gefallen ihm hier nicht** (höchstens klein,
  oben links, wenig Text) – lieber im Modell zeigen; Linien müssen **angekommen sein, wenn das Wort fällt**; Schluss: erst alles dunkel außer den Menschen, dann alles dunkel außer den Soldaten.
- Umgesetzt: `KG.fahrt` (Fahrt ohne Halt an Schlüsselbildern), `KG.blick` (Schlüsselbild aus Augpunkt), `Szene.kamera`, Abdunklung über `R.env` + `R.prog[...]` je Zeichenschritt,
  Quader-/Plattenfugen im Shader (`R.stein`, nur `m_bau`), Soldaten mit Schild und Lanze direkt an der Dachkante (Brüstung 0,35 m), Osttreppe mit Wange und unterem Absatz, Weg schließt an.
- Geminis Hinweise geprüft: Antonia hat bereits vier Türme (SO 70 Ellen), Soreg, Altar mit Rampe, keine dritte Mauer – schon im Modell.

## Stand 10.12. (3. Runde): Lupe und die ersten 10 Minuten
- Auftrag des Nutzers: **Lupenansicht wie im Sarajevo-Film** (runder vergrößerter Ausschnitt mit Führungslinie), z. B. auf Kaiphas, wenn er vorgestellt wird; dazu die Gewand-Logik
  (43–53 s) richtigstellen; danach die ersten 10 Minuten im selben Stil durchanimieren.
- `k_gemein.py`: `Welt` (Renderer, Stadt, Kaiphas-Figur, Pilger auf Wegen, **bewegte Menge im Hof** `hofgang`, Rauch, Lichter; `bild()`, `schluss()`, `lupenbild()`),
  `lupe()`, `lupencam()`, Figuren für die Lupe (`gewandfigur`, `kaiphas_figur`, `soldat_figur`, `jesus_figur`, `pilger_figur` – Holzspielzeug-Stil aus `innen.py`),
  `tafel`, `quelle`, `blende`, `Punkte` (viele Marken/Klotzfiguren), `licht_misch` (Abend), Farben `BLAU`/`BLAU_T` (Jesus und die Jünger).
- Lupenbild wird VOR dem Hauptbild gerendert (gleiche Puffer). Schöne Soldaten nur in der Lupe (`Welt.soldaten_nah`), sonst Klötze (290 Figuren à 32 000 Ecken wären zu viel).
- k01: Gewand = Bernstein-Marke; liegt in der Festung, wandert bei „collect“ zu Kaiphas, bei „hands them back“ zurück, Umriss der Antonia blitzt rot. Das KI-Bild des Gewands ist raus.
- Szenen bis Minute 10 (Zeiten aus dem Ton, `quellen/wortzeiten-84-640s.json`): k02_damals 85,3–164,5 · k03_einsatz –249,2 · k04_galilaea –326,3 · k05_opfer –454,1 ·
  k06_tische –531,6 · k07_abend –590,5 („Wednesday“ beginnt 590,7). Übergänge: k01→k02 nahtlos, k03→k04 unter der Landkarte, sonst kurze Kapitelblende (0,4 s).

## Stand 10.12. (3. Runde, 0:00–15:14 gerendert)
- Szenen `k01`–`k11` (0–914,2 s), Grenzen: 85,3 · 164,5 · 249,2 · 326,3 · 454,1 · 531,6 · 590,5 · 668,0 · 723,4 · 835,8 · 914,2. Wortzeiten: `quellen/wortzeiten-*.json`. Rückmeldung: `quellen/rueckmeldung-3.md`.
- Grundlage `k_gemein.py`: Kaiphas an der Treppenecke (`W.kp`, `W.kp_az`, `W.kp_kopf`, `W.kaiphas_lupe`), `W.jp`, `W.menge_um` (Lupe im vollen Hof), `Geher`, `auf_weg`, `soldat_figur` (Speer in der Hand). `SCALE` muss ganzzahlig sein.
- Bekannte Mängel in der Grundlage: `gewandfigur(sitz=…)` zeichnet Gürtel/Überwurf auf Stehhöhe (Szenen übergeben `guertel=None`); `zorn` färbt auch Hände/Füße; `Welt.bild` hat keinen Schalter für die Klotz-Pilger auf den Wegen (k02/k04 ersetzen `walker` lokal); `stadt.py`: Schranke und Tore ohne Öffnung, Haus des Kaiphas ohne Tor, keine echten Gassen.
- Vast: drei bis vier Maschinen parallel (je Szene ca. 3–5 min); Maschinen ohne Ausgabe nach 5 min löschen und neu mieten; Push-Aussetzer (Port 22) holt der nächste Push nach.

## Stand 10.12. (4. Runde: alle 23 Szenen, 0:00–29:36)
- Rückmeldung des Nutzers: `quellen/rueckmeldung-4.md`. Alle Szenen k01–k11 überarbeitet, k12–k23 neu (bis zum Ende der Tonspur, 1776,1 s).
- Szenengrenzen (s): k01 0 · k02 85,3 · k03 164,5 · k04 249,2 · k05 326,3 · k06 454,1 · k07 531,6 · k08 590,5 · k09 668,0 · k10 723,4 · k11 835,8 · k12 914,2 ·
  k13 971,0 · k14 1048,4 · k15 1158,0 · k16 1222,6 · k17 1275,6 · k18 1345,2 · k19 1401,7 · k20 1464,75 · k21 1554,4 · k22 1623,7 · k23 1716,5 · Ende 1776,3.
- Übergänge ohne Blende: jede Szene endet auf der Anfangskamera der nächsten (Konstanten `K_nn_mm` in den Dateien, Licht und Aufstellung gleich).
  Abhängigkeiten: k04 nutzt k03, k08 nutzt k07, k12 importiert k11, k13 baut auf k12, k14 importiert k15, k16 baut k17 auf, k18 importiert k17,
  k19 importiert k07/k15/k17/k18/k20, k22 zeichnet das Schlussbild von k21 (Landkarte), k23 rechnet mit der Szenenzeit von k22 weiter (`T_K22`).
  Wer eine Szene am Anfang/Ende ändert, muss die Nachbarn mit Standbild-Vergleich prüfen.
- Figuren (`code/k_gemein.py`): Augen, Bart bis zum Hals, dickere Eselbeine. Golgatha im Stadtmodell als gebrochener Fels. In der Nähe (< ~120 m) echte
  Figuren statt Klötze; Lupe zeigt dieselben Figuren am selben Ort wie das Hauptbild.
- Kreuzigung/Geißelung nur aus der Distanz, ohne blutige Details. Annahmen der Szenen: `quellen/annahmen-modell.md` (Abschnitt 4. Runde).
- Speicher: 2–3 GB je Szenenprozess; lokal höchstens 3–4 Prüfläufe zugleich. Videos nur auf Vast (`werkzeug/vast-miete.sh`, `vast-lauf.sh`).
- Bekannte Schwächen: Posenwechsel teils stufig (k10, k12, k15); einige schnelle Fahrten (k03-Start, k11-Ausfahrt, k14-/k15-Schluss, k21-Brand);
  k13 und k16 versetzen Häuser/Mauer nur lokal (gehört nach `stadt.py`); Wochenuhr springt k09→k10. Alles nur an Standbildern geprüft, Ton nie gehört.

## Stand 11.12. (5. Runde: alle 23 Szenen überarbeitet)

Arbeitsliste: `quellen/rueckmeldung-5.md`. Alles nur an Standbildern und Bild-zu-Bild-Messungen geprüft.

- **Renderer (`drei.py`):** Sonnen-Schattenkarte wird neu gerechnet, sobald die Sonnenrichtung > 0,1° abweicht (vorher sprangen Schatten alle ~10 s); PCF 16 Proben.
- **Stadt (`stadt.py`):** Golgatha neu (Feldgarten, Trockenmauer, Ölbäume, Felsblöcke, Trampelpfade, Grab in Felsbank), Nordfläche bebaut, deckungsgleiche Flächen getrennt; `weg_z`, `gol_plan`, `gol_lokal`, `gol_frei`.
- **Figuren (`k_gemein.py`):** `soldat_figur`, `geisselfigur`, `kniende_figur`, `lesende_figur`, `tuer`/`tuer_M`, `bartfarbe`, `Welt.menge_um(rand=)`.
- **Abhängigkeiten zwischen Szenen (neu):** k02 importiert `K_01_02`/`SONNE_01_02` aus k01 und `lagerfigur` aus k09; k04–k06 nutzen `Marktvolk` aus k03; k07 zeichnet bis 592,0 mit Kamera/Uhr von k08; k08 kennt `K9_CAM`, `K9_SONNE`; k16 lädt k15 (`K15.jesus(flecken=True, kranz=True)`); k17 stellt `aufstellung`, `soldat`, `kreuz_M`, `strasse`, `m_fels` für k18/k19; k18 lädt k19 (Schlussbild); k21 nutzt k04 (Einzug, See-Umriss `SEE`) und k15 (Pilatus-Rückblende); k22 beginnt auf der k21-Schlusskarte; k23 importiert `k22_bilanz` (Garten, Grenze 1716,5 liegt mitten in der Gartenfahrt).
- **Bekannte Schwächen:** Posenwechsel in Stufen (Setzen, Knien, Kopfheben); k13 Fahrt 1012–1014 s und k18 Fahrt 1345–1354 s schnell; k16-Anfang Kamera noch in Bewegung; k21 Zoom in den Einzug sehr schnell; k23 Fackelkette etwa vierfach gerafft, Jesus dort am Haineingang (45 m von der k10-Stelle); k10 baut den Hain selbst (weicht leicht vom Stadtmodell in k09/k11 ab); Golgatha-Boden nah grob gefleckt; ferne Mengen bleiben Klötze.
- **Speicher:** k05, k20, k21 brauchen viel RAM (≥ 6 GB je Prozess); auf Vast Maschinen mit ≥ 48 GB wählen.

## Stand 11.12. (6. Runde: Rückmeldung des Nutzers + neun eigene Punkte)

Arbeitsliste: `quellen/rueckmeldung-6.md`. Alles nur an Standbildern und Bild-zu-Bild-Messungen geprüft.

- **Basis:** `stadt.menschen()`/`mensch_form()` – ferne Mengen als Menschenform (60 Dreiecke) statt Klötze; `stadt.felsen()`; Golgatha-Boden an Eckpunkten gefärbt; Pflasterfelder ohne Ritzen.
  `k_gemein`: `Welt.bild(ruhe=1.0)` (Menge wiegt sich; `ruhe=0` stellt ab), `ruhe_M`, `pose_misch`, `PosenFolge`, `netz_misch` (stufenlose Posen).
- **Flimmern an Wänden (k14/k15):** Ursache war die wandernde Sonne (Schattenkarte springt in 0,1°-Schritten). Regel: Sonne steht still, solange das Modell nah zu sehen ist; sie wandert nur unter Karten oder in weiten Flügen. k10 mittelt 724–742,4 s drei Teilbilder je Bild (Bewegungsunschärfe).
- **Neue Abhängigkeiten:** k02 braucht k01 zwingend (`cam_01_02`, `licht_01_02`; der Schwenk 83,9–87,0 s läuft über die Grenze – Bildschritt dort ~17 % ist normal). k16 liest `OHNE_GEWAND` aus k15 (Schalter/Umgebungsvariable: nackter Oberkörper statt eingerissenem Gewand).
- **Szenen:** k06 Tempelreinigung mit naher Hauptkamera (29 Figuren je Bild neu gebaut, keine Lupe); k21 Revolte 66 und Legionen 70 im Modell; k22 Ölberg-Szene (Apg 1,8) vor der Weltkarte; Fristzähler in k06, k13, k15/k16.
- **Speicher:** k05 ~6 GB, k06 ~5,5 GB, k10 mehr als bisher; Menge 3,5 Mio. Eckpunkte.
- **Bekannte Schwächen:** Legionen in k21 als schematische rote Bänder und sehr schnell; Blutflecken am Gewand wie aufgesetzte Scheiben; Rocksaum bei Fersensitz; Schattenkanten an Säulen grob gestuft; Exemplar-Figuren blicken alle gleich; k17-Arbeiter wechseln hart zwischen Stehen und Knien.

## Stand 11.12. (7. Runde, danach 4K)

Arbeitsliste: `quellen/rueckmeldung-7.md`. Nur an Standbildern und Messungen geprüft.

- **stadt.py:** `wegnetz()`, `weg_frei()`, `haus_im_weg()` – nichts steht auf oder dicht an Wegen (Feldmauern 45 m Abstand, nach dem Würfeln gefiltert); Talstraße endet am Antonia-Teich; Torbau am Prätorium (`palast`).
- **drei.py:** Steinfugen werden über die Bildpunktbreite gemittelt (kein Flimmern an Wänden). Regel bleibt: Sonne steht still, sobald das Modell nah ist (jetzt auch k13 ab 1020 s).
- **k01/k02:** eine Drehung 83,9–93,6 s (`cam_01_02` in k01, Spitze 19,6°/s) statt Überblendung; k01-Ende dreht schon mit.
- **k19:** Lanzenstich mit Lupe 1402,2–1408,6 s. **k17/k18:** Rauch mit gemeinsamer Zeitbasis (ab 1158,0 s) und gleicher Helligkeit.
- **k20:** am Coenaculum (Ostersonntag) elf; an Pfingsten ZWÖLF Apostel (Apg 1,26; 2,14 – Entscheidung des Nutzers nach Empfehlung, 4K-Stücke auf `vast-kaiphas-4ke`). **k21:** alle Kolonnen ziehen ein, Rot blendet 1588,2–1589,0 s aus. **k22:** Halbkreis vor ihm am Ölberg. **k23:** `JW` 8 m vor dem Haineingang.
- **4K:** `SCALE=2` (3840×2160) an k06 und k22 getestet, ~6 GB je Prozess; Stücke werden größer (GitHub-Grenze 100 MB je Datei beachten: mehr TEILE oder höherer CRF).

## Stand 14.12. (8. Runde: vier Stellen, neuer Schluss)

Nur an Standbildern und Messungen geprüft, kein Video gerendert.

- **Neue Tonspur** (1811,8 s statt 1776,1 s; bis 1730,5 s gleich, ab „And then the man in the olive grove“ alles um 35,69 s später). Zuordnung Sätze/Zeiten: `quellen/wortzeiten-schluss-neu.md`.
- **k23:** `A0 = 1716.5`, `A1 = 1812.0` (DUR 95,5). Ablauf: Garten – Stadt am Abend mit Hof-Lupe – Landkarte – **Ufer als Vollbild** (`ufer()`, 1745,9–1772,6: Jesus sitzt, Petrus kommt, drei Fragen, Hand auf der Schulter, die sechs anderen treten hinzu) – **Garten von heute mit offenem Tor** (`heute()`, bis 1785,0) – Ölgarten wie bisher mit alter Zeit (`stadtbild(ta - DT, False)`, `DT = 35.69`). Szenengrenzen davor unverändert.
- **k01:** Lupe 43,75–49,25 s ins Innere der Antonia (`Gewandkammer`, Josephus Ant. 18,90–95). **k06:** Tische kippen mit Ausholen, Stoß, Rückprall (`kipp`, `rutsch`). **k13:** Gefangener geht vor den Säulen und durch die Tormitte (`T_TOR = 1040.0`).
- Annahmen: `quellen/annahmen-modell.md` (8. Runde).
