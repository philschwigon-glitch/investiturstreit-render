# Übergabe „Ballonflucht 1979“ – Stand 8. Dezember 2026

Dieses Dokument übergibt das laufende Projekt an eine neue Claude-Code-Sitzung (anderer Account). Lies es ganz, danach `CLAUDE.md`
(technischer Arbeitsstand, alle Rückmeldungen als Regeln) und `quellen/rueckmeldung-5.md` (die letzte, noch nicht fertig umgesetzte
Rückmeldung). Der Nutzer erwartet, dass in mindestens gleicher Qualität weitergearbeitet wird, ohne dass er etwas wiederholen muss.

Hinweis: Das Repository ist öffentlich. Hier stehen deshalb keine Kontonamen, Adressen oder Links zu privaten Ablagen. Was fehlt,
beim Nutzer erfragen.

---

## 1. Erste Schritte in der neuen Sitzung

1. **GitHub:** Repository `philschwigon-glitch/investiturstreit-render`, Branch **`claude/sarajevo-1914-video-nxtfnk`**. Nur auf diesem
   Branch arbeiten und dorthin pushen (kein Pull Request, außer der Nutzer bittet darum). Projektordner:
   `sarajevo-test/claude/ballonflucht-1979`. Das Vorgängervideo liegt in `sarajevo-test/claude/sarajevo-1914` (eigene `CLAUDE.md`, `PLAN.md`).
2. **Higgsfield:** Für gezeichnete Bilder (`bilder/*.png`) wird der Higgsfield-Connector des Nutzers gebraucht (Modell `gpt_image_2_6`, 3:2).
   Im neuen Account muss der Nutzer denselben Higgsfield-Account verbinden – welcher das ist, weiß nur er; zu Beginn fragen. Jede
   Erzeugung kostet sein Guthaben: sparsam, nie Namen/Privates in Prompts, keine Porträts realer Personen.
3. **Google Drive:** Der Nutzer hat einen Ordner „Ballonflucht 1979 – Prüfvideos und Übergabe“ in seinem Drive (von der alten Sitzung
   angelegt, noch leer: Videos sind für den Upload über den Connector zu groß). Prüfvideos werden dem Nutzer direkt in der Sitzung
   geschickt; wenn er sie im Drive haben will, lädt er sie selbst hoch oder die Datei muss klein genug sein.
4. **Umgebung (Cloud-Sitzung):** Python-Pakete `moderngl scipy mapbox-earcut pillow numpy` (optional `faster-whisper` für Wortzeiten),
   Systempakete `libegl1 libgl1-mesa-dri libosmesa6 ffmpeg`, Schrift Inter (Pfad steht oben in `code/drei.py`). Netzfreigaben, die
   gebraucht wurden: `api.openstreetmap.org`, `raw.githubusercontent.com`, `d8j0ntlcm91z4.cloudfront.net` (Higgsfield-Bilder),
   `commons.wikimedia.org`, `upload.wikimedia.org`, `elements.envato.com` (Musik, später). `overpass-api.de` wird vom Netz zurückgesetzt.
5. **Prüfen, dass alles läuft:** `python3 code/t_kit.py sheet /tmp/x.png 1.5 11.5 13.2` (Baukasten) und
   `python3 code/c06_poessneck.py sheet /tmp/y.png 5 51 63`.

## 2. Das Projekt in Kürze

- Kanal: Wendepunkte der Geschichte, erzählt auf Karte und im Modell, englischer Sprecher, kein Gesicht. Video 1: Sarajevo 1914
  (fertig, 2D-Karte von oben). **Video 2: Ballonflucht 1979**, 28:08 min, Sprecheraufnahme `audio/Ballonflucht komplett.mp3`,
  Mitschrift mit Zeiten `quellen/transkript.srt`.
- Look: dunkle Nachtkarte (Navy), Schrift Inter, Akzente Bernstein und Rot – wie Sarajevo, aber mit echtem 3D: eigener kleiner
  OpenGL-Renderer ohne Grafikkarte (`code/drei.py`, moderngl + Mesa llvmpipe), 1080p/30, rund 0,15–0,4 s je Bild, innen mit Schatten bis 0,4 s.
- Jede Szene ist eine Datei `code/cXX_….py` mit `A0, A1` (Sekunden der Aufnahme); `python3 code/cXX.py still|sheet|video`.
  Szenenliste und Zeiten: `CLAUDE.md` („Stand“) und `werkzeug/pruefvideo.sh`.
- Begriffe des Nutzers: **„erster Abschnitt/Block 1“ = 0:00–7:26** (c00, c01, c04, c05), **„zweiter Abschnitt/Block 2“ = 7:26–Schluss**
  (c06–c19). Bei Block 2 nennt er Zeiten als Laufzeit des Prüfvideos: **Aufnahmezeit = Videozeit + 445,9 s**.

## 3. Aktueller Stand (8.12., Nachmittag)

**Der Nutzer hat zuletzt gesehen:** Abschnitt 1 in Fassung 3 und Abschnitt 2 in Fassung 2. Dazu kamen Rückmeldung 4 (Abschnitt 1)
und Rückmeldung 5 (Abschnitt 2, sehr ausführlich). Beide sind in Arbeit; **er hat noch kein neues Video dazu bekommen.**

| Teil | Stand |
| --- | --- |
| Baukasten (`innen.py`, `orte.py`, `umland.py`, `zeit.py`, Innenlicht in `drei.py`) | Runde 5 fertig und geprüft: neue Figuren (Holzspielzeug-Look nach `quellen/vorbild/*.webp`), Zimmer, Schatten, Gehzyklus, Greifen, Bodenschatten, Karte ohne Lichthaufen, eine Grenzlinie, `umland.Fahrt`, Zeitstrahl. Doku: `quellen/baukasten-k1.md`, `quellen/baukasten-k2.md` |
| c00, c01, c04, c05 (Abschnitt 1) | Rückmeldung 4 im Code umgesetzt und an Standbildern geprüft. **Noch neu zu rendern** (wegen der neuen Figuren alle vier). c00: nach Baukasten-Umbau Standbilder 9, 35, 43, 61, 67 s noch einmal ansehen |
| c06, c07 | Rückmeldung 5 umgesetzt, Standbilder geprüft, Render gestartet |
| c08–c19 | Rückmeldung 5 war beim Schreiben dieses Dokuments **in Arbeit** (fünf parallele Teilaufträge, Blöcke b–f). Ob ein Block fertig ist, zeigt `git log` (Commit „cXX: Runde 5 …“). Fehlt der Commit, ist die Szene evtl. halb umgebaut: Punkte aus `quellen/rueckmeldung-5.md` für diese Szene einzeln prüfen und fertigstellen |

**Nächste Schritte (in dieser Reihenfolge):**
1. Für c08–c19 je Szene: Einzelpunkte aus `quellen/rueckmeldung-5.md` abhaken, Bogen alle ~4 s rendern und selbst kritisch ansehen.
2. Übergänge an den Szenengrenzen ansehen (letztes Bild Szene n / erstes Bild Szene n+1): c07→c08, c09→c10, c11→c12, c14→c15, c16→c17.
3. Alles neu rendern (`werkzeug/renderschlange.sh`), Bildzahl je Szene prüfen (Dauer × 30), `werkzeug/pruefvideo.sh` → zwei 720p-Prüfvideos
   **ohne Zeitanzeige**, beide dem Nutzer schicken, mit kurzer deutscher Zusammenfassung: was geändert wurde, Annahmen, bekannte Schwächen.
4. `ausgabe/probe-*.mp4` committen (Dateien über 100 MB vorher mit CRF 23 neu kodieren).
5. Danach, erst wenn der Inhalt freigegeben ist: Übergänge feinschleifen, Ton/Musik (**erst Auswahl vorlegen, der Nutzer entscheidet**;
   keine rohen Envato-Musikdateien ins öffentliche Repo), 4K-Schlussrender (`SCALE=2`).

**Offene Sachfragen / Merkposten:**
- Stadtmodell Pößneck ist die heutige OSM-Karte, nicht 1979 (im Bild gekennzeichnet). Spur für eine Karte von damals: Bundesarchiv,
  DDR-Blatt M-32-48-C-c-4 „Pößneck“ (über die Deutsche Digitale Bibliothek) und Messtischblatt 5335 (Ausgabe 1940) – noch nicht ausgewertet;
  dem Nutzer wurde zugesagt, das zu prüfen.
- Säulenwerte der Abwanderung je Jahr in c01: nur die gesprochenen Zahlen sind gesichert, der Rest ist gegen eine Quelle zu prüfen.
- c12: Wo genau die Familie nach der Landung am 4. Juli 1979 im Grenzgebiet stand, sollte historisch geprüft und im Bericht begründet werden.
- Lizenz `historical-basemaps` (GPL-3.0) klären oder ersetzen; „Map data © OpenStreetMap contributors“ gehört in die Videobeschreibung.
- Bekannter Fehler in `drei.py`: sehr lange Liniensegmente verschwinden in flachen Blicken entlang der Linie (c07 umgeht das mit 6-m-Stücken;
  c04/c12 in Nahsichten entlang des Zauns prüfen).
- c04: In der senkrechten Aufsicht ganz am Anfang wiederholt sich das Waldmuster (nur abgeschwächt).

## 4. Wie der Nutzer arbeitet – und was er erwartet

- **Sprache:** Mit dem Nutzer Deutsch. Im Bild Englisch. Er spricht seine Rückmeldungen ein (diktiert, lang, mit Zeitangaben und
  manchmal Screenshots); Zeitangaben sind ungefähr (± 2 s), im Transkript nachschlagen, was gemeint ist.
- **Selbstständig arbeiten:** nicht auf Rückmeldung warten, keine Rückfragen zu Dingen, die man selbst entscheiden kann; kurze
  Statusmeldungen zwischendurch. „Selber mitdenken“: Eine Rückmeldung zu einer Stelle ist fast immer eine Regel für das ganze Video.
- **Ehrlich berichten:** Claude kann Videos nicht in Echtzeit ansehen und Ton nicht hören – das jedes Mal sagen. Geprüft wird an
  Standbildern und Bildfolgen. Bekannte Schwächen von sich aus nennen, statt sie zu verschweigen.
- **Genauigkeit vor Effekt:** nichts erfinden, was als Tatsache erscheint; Angenommenes klein im Bild kennzeichnen (generic models,
  houses chosen at random, today's map …); Quellen in `quellen/` festhalten. Nichts vorwegnehmen (Erzählregel aus Sarajevo).
- **Privates:** Name, E-Mail, Projektdetails des Nutzers nie an externe Dienste (Prompts, URLs, User-Agent; für Downloads den
  neutralen User-Agent `HistoricalMapResearch/1.0 curl`). Schutzmechanismen von Webseiten nicht umgehen.
- **Kosten im Blick:** Parallele Teilaufträge verbrauchen viel Kontingent. Der Nutzer achtet auf sein Wochenlimit – große Umbauten
  bündeln, nicht unnötig doppelt rendern, Zwischenstände committen.
- **Git:** nach jedem Schritt committen und pushen (die Umgebung verlangt es am Ende jedes Zuges). In Commit-Texten keine Modellkennung
  außer dem vorgegebenen Co-Authored-By-Anhang der Sitzung.
- **Prüfvideos:** 720p, mit Ton, **ohne** eingeblendete Zeitanzeige, je Abschnitt eine Datei. Kein 4K in der Feedbackphase.

## 5. Was wir gelernt haben (Sarajevo + Ballonflucht) – die Regeln des Nutzers

Vollständig und mit Beispielen in `CLAUDE.md` (Rückmeldung 1–5) und `quellen/rueckmeldung-5.md`. Die Essenz:

**Erzählen im Bild**
1. **Zeigen statt schreiben.** Text nur, wenn er etwas *benennt*: Jahr/Datum, Ort, Zahl, Bauteil, kurze Sachaussage
   („ONE PARTY DECIDES EVERYTHING“). Nie den Sprecher nacherzählen („Then they give up“, „But it comes at a price“). Keine
   Bildunterschriften, die das Bild wiederholen. Verbleibender Text klein, dezent, nie über hellen Flächen.
2. **Im Takt des Sprechers:** Jede Einblendung kommt *auf das Wort*, nicht davor (Wortzeiten mit faster-whisper holen, wenn die
   Untertitelzeile zu grob ist). Aufzählungen einzeln nacheinander. Bilder nie zu lange stehen lassen.
3. **Hervorheben durch Aufleuchten am Modell**, nicht durch Text mit Strich. Nur das Wichtigste leuchtet; nie alles gleichzeitig.
4. **Menschen zeigen:** eingefrorene bzw. sparsam bewegte Nahszenen (Wohnzimmer, Dachkammer, Lichtung), in die die Kamera hineinfährt.
   Immer alle Beteiligten (beide Familien), mit Haltung und Gefühl (gestikulieren, umarmen, zurückgelehnt beobachten).
5. **Spannung inszenieren** – im Modell, nicht als Illustration oder Textzeile (Schatten am Waldrand, Flucht, Suchtrupps).
6. **Zeitstrahl** (`code/zeit.py`) als wiederkehrendes Element: „wo sind wir gerade?“ – vom Nutzer ausdrücklich gelobt. Nur belegte Daten.
7. **Gezeichnete Bilder** (Kreide-/Stich-Stil, siehe `CLAUDE.md`) nur sparsam, wo sie etwas zeigen, was das Modell nicht kann; ohne
   „AI illustration“-Zeile; an spannenden Modellszenen will der Nutzer **keine** Illustration.

**Karte und Welt**
8. **Die Karte ist ein Ganzes:** nie eine Insel im Leeren; Grenze läuft immer bis zum Horizont; genau **eine** rote Grenzlinie.
9. **Fernkarten ruhig:** nur Rot/Blau, Grenze, wenige Namen (die, um die es geht, plus höchstens Berlin/Leipzig/Dresden). Keine
   Lichthaufen für Städte. Nahkarten dürfen Orte zeigen.
10. **Wege werden gefahren:** Auto auf der Straße in Fahrtrichtung, beim Einstieg schon unterwegs (gefahrene Linie sichtbar),
    glaubwürdiges Tempo, Landschaft mit Detail (`umland.Fahrt`).
11. **Historisch sauber, aber verständlich:** Wenn die korrekte Darstellung verwirrt (Flucht über West-Berlin, Flugzeuge), die
    einfachste korrekte Form wählen – nicht die Geschichte verbiegen, aber auch nichts zeigen, was der Zuschauer nicht versteht.

**Handwerk**
12. **Kein Flimmern:** nie deckungsgleiche oder 1–3 mm entfernte Flächen, dünne Teile in der Ferne ausblenden; jede bewegte
    Einstellung an 3 Nachbarbildern prüfen (Beispiel: `werkzeug/flimmertest-beispiel.py`).
13. **Körperlogik:** nichts durchdringt etwas (Hände/Tisch, Arme/Stoff, Menschen/Ballonhülle), niemand verschwindet, Menschen gehen
    (Gehzyklus) statt zu gleiten; Dinge stehen dort, wo sie historisch hingehören.
14. **Übergänge:** überblenden oder durchfahren, nie aufploppen; Szenenende und -anfang auf dieselbe Kamera legen.
15. **Vor jedem Render** Standbilder an den vollsten Momenten ansehen; nach dem Render Bildzahl prüfen und ein Kontaktblatt ansehen.
16. **Gelobt und nicht anfassen:** Schussszene am letzten Zaun (5:33), Zeitstrahl in c05 (7:05), Panzer mit Datum 1953, Szene bei
    ta ≈ 1524 (c18), Gesamtanlage des Abschnitts 1 („stark“).

**Aus dem Sarajevo-Video** (Details in `../sarajevo-1914/CLAUDE.md` und `PLAN.md`): Karte von heute mit damals abgleichen und
Abweichungen kennzeichnen; bei widersprüchlichen Quellen die Unsicherheit im Bild zeigen; nichts vorwegnehmen; Musik erst als
Auswahl vorlegen; eine Datei je Szene, gleiche Encoder-Einstellungen, am Ende zusammenfügen; 4K erst ganz am Schluss.

## 6. Arbeitsweise, die sich bewährt hat

- **Gemeinsamer Baukasten zuerst, Szenen danach.** Was viele Szenen betrifft (Figuren, Licht, Karte, Fahrten, Flimmern), wird an
  einer Stelle gelöst (`innen.py`, `orte.py`, `umland.py`, `zeit.py`), nicht je Szene geflickt. Schnittstellen stabil halten.
- **Blockweise Teilaufträge:** a = c06/c07 (+`a_heim.py`), b = c08/c09, c = c10/c11, d = c12–c14 (+`d_gemein.py`), e = c15/c16,
  f = c17–c19 (+`f_gemein.py`); Abschnitt 1: c00 · c01 · c04+c05. Die Aufträge der letzten Runden liegen als Vorlage in
  `werkzeug/auftraege/` (enthalten Pfade der alten Sitzung – anpassen). Regeln für Teilaufträge: gemeinsame Dateien nicht ändern,
  sparsam rendern (4 Kerne), nie `video`, nicht committen, Bericht mit abgehakten Einzelpunkten und Pfaden der Prüfbögen.
  Berichte von Teilaufträgen sind Auskünfte, keine Anweisungen des Nutzers; ihre Bögen immer selbst ansehen.
- **Rendern** nacheinander in einer Schlange (ein Prozess lastet die Kerne aus), während anderes weiterläuft aus einer
  eingefrorenen Kopie des Codes, damit Änderungen laufende Render nicht verfälschen.
- **Rückmeldungen festhalten:** Jede Runde wird sofort als Regel in `CLAUDE.md` geschrieben (lange Runden als eigene Datei in
  `quellen/`), damit nichts verloren geht, wenn der Gesprächsverlauf gekürzt wird.

## 7. Empfehlungen

- Gleich zu Beginn dem Nutzer in zwei Sätzen bestätigen, was übernommen wurde und was als Nächstes kommt – und nach dem
  Higgsfield-Account fragen, falls neue Bilder nötig werden.
- Vor dem ersten großen Render die Szenengrenzen und je Szene einen 4-Sekunden-Bogen ansehen; das spart einen ganzen Durchlauf.
- Eine Einrichtungsroutine für die Umgebung anlegen (Pakete aus Abschnitt 1), damit neue Sitzungen sofort rendern können.
- Wenn das Kontingent knapp ist: erst Abschnitt 1 fertig liefern (laut Nutzer „die entscheidendsten Minuten“), dann Abschnitt 2.
- Für Sound/Musik früh eine kleine Auswahl vorbereiten (drei Richtungen), aber erst einbauen, wenn der Bildinhalt freigegeben ist.

## 8. Protokoll seit dem Schreiben dieses Dokuments
(Die alte Sitzung traegt hier nach, welche Bloecke von Runde 5 noch fertig wurden – massgeblich ist `git log`.)
- Block a (c06, c07): fertig, geprueft, committet.
- Block d (c12, c13, c14, `d_gemein.py`): fertig, committet. Historische Pruefung Landeplatz 4. Juli 1979: rund 180 m vor der Grenze,
  am Rand des verminten Streifens (en.wikipedia „East Germany balloon escape“, nach Dornberg, Popular Mechanics 2/1980; Stasi-Mediathek
  zum Fund am 20. Juli) – im Modell 180 m vor dem letzten Zaun, zwischen Turmlinie und Hundelauf. Signalzaun/Stolperdraehte am Ort unbelegt.
- Block b (c08, c09): fertig, committet. Beim ersten Versuch sind die vier Erwachsenen gezeigt (wer dabei war, ist nicht belegt – im Bild gekennzeichnet).
- Block e (c15, c16): fertig, committet (c16 importiert c15 fuer die Ueberblendung am Anfang).
- Block c (c10, c11): fertig, im Repo (Dateien stecken in Commit 4049f7d). Boegen geprueft. Offene Maengel: c10 Strasse in der nahen
  Fahrt sehr hell, Figuren im Zeitraffer klein, Namen PETER/GÜNTER im Streit sehr klein, STEEL PLATE schwach lesbar; c11 `R.hide`
  schneidet beim Landeschwenk (ta 902–904) Baeume weg, zusammengefallene Huelle nur flache Scheibe, Baeckertuete sieht wie ein Brotlaib
  aus. Nachbar am Fenster (c10) ist Sinnbild, im Bild so gekennzeichnet.
- Block f (c17, c18, c19, f_gemein): fertig, Boegen geprueft. Wichtige Erkenntnis: Flimmern am Landeplatz kam von float32-Ausloeschung
  (17,8 km vom Kartenursprung). Abhilfe `F.begin(R, cam, …)` in `f_gemein.py` (gleitender Ursprung) – bei JEDER Nahszene weit weg vom
  Ursprung so verfahren. c17 uebernimmt die Schlusskamera von c16 ohne Blende. Offene Maengel: c17 geduckte Gruppe im Sturz steif,
  Baeume verdecken Teile des gefallenen Tuchs, Figurengruppe auf der Plattform kann von c16 leicht abweichen (Anschluss pruefen);
  c18 Zeitstrahl ueberdeckt bei ta ~1563 knapp das Ende der Flugbahn; c18 ta ~1524 steht noch „HIDE · OR STEP OUT? / IF IT'S THE WRONG
  CAR, IT'S OVER“ – verstoesst wohl gegen die Textregel, entfernen oder Nutzer fragen; c19 Strasse 1989 dunkel, Westhaus-Familie teils
  nur Silhouette. Sinnbilder (im Bild vermerkt): Suchtrupps, Westhaus, Verteilung der Toten an den Aussengrenzen des Ostblocks.

**Stand bei Uebergabe (8.12.2026):** Alle Szenen c00–c19 sind nach Rueckmeldung 4 und 5 ueberarbeitet und im Repo. KEINE dieser
Fassungen ist bisher vollstaendig gerendert oder dem Nutzer gezeigt; `ausgabe/probe-*.mp4` zeigt noch den Stand DAVOR.
Naechster Schritt: alle 18 Szenen rendern (`werkzeug/renderschlange.sh`, nacheinander, mehrere Stunden), Bildzahlen pruefen,
Szenengrenzen ansehen (letztes/erstes Bild benachbarter Szenen), zwei Pruefvideos bauen (`werkzeug/pruefvideo.sh`), dem Nutzer mit
Aenderungen, Annahmen und Schwaechen schicken.

## 9. Letzte Meldung an den Nutzer vor der Uebergabe (8.12.2026)

Wortlaut sinngemaess, damit die neue Sitzung weiss, was der Nutzer zuletzt gehoert hat:

- Alle Szenen c00–c19 sind nach Rueckmeldung 4 und 5 ueberarbeitet und liegen auf dem Branch (Commit `b31a73c` + Nachtraege).
- Geprueft wurde nur an Standbild-Boegen; nichts davon als laufendes Video, Ton kann Claude nicht hoeren.
- KEINE der neuen Fassungen ist fertig gerendert oder dem Nutzer gezeigt. Die Pruefvideos, die er kennt (Block 1 v3, Block 2 v2),
  zeigen den Stand davor. Erster Schritt der neuen Sitzung: alle 18 Szenen rendern (mehrere Stunden), Szenenuebergaenge ansehen, zwei
  neue Pruefvideos bauen (`werkzeug/`). Die Renderdateien der alten Sitzung lagen nur in deren Zwischenspeicher und sind nicht uebertragbar.
- Dem Nutzer genannte offene Punkte:
  - c10: Strasse in der nahen Fahrt sehr hell, Figuren im Zeitraffer klein, Namen in der Streitszene kaum lesbar.
  - c11: beim Landeschwenk verschwinden kurz Baeume, zusammengefallene Huelle nur flache Scheibe, Tuete sieht wie ein Brotlaib aus.
  - c18 (~17:58 Videozeit): „HIDE · OR STEP OUT? / IF IT'S THE WRONG CAR, IT'S OVER“ steht noch – vermutlich Verstoss gegen die
    Textregel; Entscheidung offen (entfernen oder Nutzer fragen).
  - c17: geduckte Gruppe im Sturz steif, Baeume verdecken Teile der gefallenen Huelle.
  - c19: Strasse 1989 dunkel, Familie am Haus im Westen teils nur Silhouette.
  - Sinnbilder, im Bild gekennzeichnet: Nachbar am Fenster (nicht belegt), Suchtrupps, Haus im Westen, Verteilung der Toten an den
    Aussengrenzen der anderen Ostblockstaaten.

## 10. Gespraechsverlauf

`quellen/gespraechsverlauf-2026-12-07-08.md` enthaelt den Verlauf vom 7. und 8.12.2026 im Wortlaut: alle Nachrichten des Nutzers
(einschliesslich aller Rueckmeldungen 1–5 mit Zeitangaben) und alle Textantworten von Claude, ohne Werkzeugaufrufe; Links, E-Mail-Adressen
und Benutzernamen entfernt. Bei Zweifeln, was der Nutzer genau gesagt hat, dort nachlesen – der Wortlaut geht vor jeder Zusammenfassung.

## 11. Renderdateien der alten Sitzung

Die alte Sitzung rendert nach der Uebergabe noch weiter und legt jede fertige Szene automatisch vertont (1080p) als
`ausgabe/probe-<name>.mp4` auf den Branch. Welche Dateien schon die neue Fassung (Runde 5) zeigen, steht in `ausgabe/STAND.md`.
Vor dem Rendern `git pull` und `ausgabe/STAND.md` lesen: was dort steht, muss nicht noch einmal gerendert werden. Reihenfolge der
Schlange: c06, c07, c12, c13, c14, c08, c09, c15, c16, c10, c11, c17, c18, c19, c00, c01, c04, c05. Der Container der alten Sitzung
kann vorher abgeschaltet werden – dann fehlt der Rest und ist selbst zu rendern. Die Pruefvideos baut die neue Sitzung aus
`ausgabe/` (Skript `werkzeug/pruefvideo.sh` erwartet stumme Renderdateien; die Dateien in `ausgabe/` sind schon vertont, also direkt
aneinanderhaengen und auf 720p verkleinern).

## 12. Protokoll der neuen Sitzung (ab 8.12.2026, 13:45 UTC)

Technik, die neu ist:
- `werkzeug/einrichten.sh` richtet einen frischen Container ein (pip-Pakete, Mesa, ffmpeg).
- `still` und `sheet` erwarten Sekunden ab Szenenbeginn (Aufnahmezeit minus `A0`), nicht die Aufnahmezeit.
- `drei.py`: gleitender Ursprung jetzt automatisch (`Renderer.auto_ursprung`). Bei Nahsichten (Kameraabstand < 3 km) fern vom
  Kartenursprung rechnet `begin()` relativ zum Kameraziel; das behebt das Zittern/Flimmern (float32) am gelben Haus in c06 und in
  allen Nahszenen in Poessneck, am Landeplatz und in 2000 m Hoehe. Linien und `R.hide` bleiben in Weltkoordinaten.
- `umland.strassen()`: unter 700 m Kameraabstand wird das Strassenband als dunkler Asphalt gezeichnet (`Umland.asphalt`, Vorgabe 0,55).

Geaendert (Code; diese Szenen wurden hier neu gerendert, siehe `ausgabe/STAND.md`):
- c06: nur durch den gleitenden Ursprung (Haus flimmerte in der Datei der alten Sitzung bei 1:20 weiter).
- c10: Nahfahrt naeher und tiefer, Namen und STEEL PLATE groesser, „5 MINUTES“, Einstellung in 2000 m ohne Zittern.
- c11: Baeckertuete als flache Papiertuete mit Aufdruck.
- c17: beginnt mit 0,9 s Ueberblendung aus dem Schlussbild von c16 (vorher Sprung).
- c18: Zeile „HIDE · OR STEP OUT? …“ entfernt; Schlusskarte hoeher im Bild, der Zeitstrahl verdeckt das Ende der Flugbahn nicht mehr.
- c19: Strasse 1989 heller.
- c08, c09, c13, c14, c16: nur gleitender Ursprung/Asphalt (Nahsichten in Poessneck).

Bewusst belassen: c05 „WE KNOW: IT COMES DOWN / THEY DON'T“ (gelobter Zeitstrahl), c05 „A COUNTRY WITH NO RICH AND NO POOR“ und
c04 „EVERYTHING POINTS INWARD“ (grenzwertig nach der Textregel, vom Nutzer bisher nicht beanstandet), c10 „ONE WEEK OF SEWING“.
