# Auftrag: Szenen des Videos „Ballonflucht 1979“ nach Rueckmeldung 2 neu aufbauen

Arbeitsordner: /home/user/investiturstreit-render/sarajevo-test/claude/ballonflucht-1979
Lies ZUERST vollstaendig: `CLAUDE.md` (dort v. a. „Rueckmeldung 1“, „Rueckmeldung 2“, „Einzelpunkte“, „Merker“),
dann `code/innen.py`, `code/orte.py`, `code/umland.py`, `code/t_kit.py` (Beispiel fuer den Baukasten), `code/c05_alltag.py`
(Vorbild fuer eine fertige, vom Nutzer gewuenschte Machart: ganze Kulisse, Bilder statt Textlisten), die Kopfzeilen von
`code/drei.py` (Renderer, Cam, campath, Overlay inkl. `picture`, `tag`, `text`, `note`) und deine Szenendateien.
Der gesprochene Text mit Zeiten steht in `quellen/transkript.srt` – jede Einblendung muss im Takt des Sprechers kommen.

## Worum es geht
Der Nutzer fand den Teil ab 7:26 zu duenn: zu viel Text und Symbolik, zu wenig Menschen, Kulisse, Karte und Spannung.
Massstab ist sein Sarajevo-Video: eingefrorene 3D-Nahszenen, in die die Kamera hineinfaehrt, dazu ab und zu ein gezeichnetes
Bild. Schreibe deine Szenen so um, dass der Zuschauer die Familien SIEHT und mitfiebert. Behalte, was gut ist (Zeiten A0/A1,
Fakten, Kennzeichnung von Annahmen), ersetze, was nur Text/Symbol/leere Buehne ist. Halte dich an die 7 Regeln aus „Rueckmeldung 2“.

## Feste Vorgaben
- Sprache im Bild: Englisch, GROSSBUCHSTABEN-Kopfzeilen sparsam, nie ueber hellen Flaechen. Kommentare im Code: Deutsch (ohne Umlaute).
- Genauigkeit vor Effekt: nichts erfinden, was als Tatsache erscheint. Kulissen/Innenraeume/Haeuser sind Sinnbilder ->
  mit `o.note("…")` kennzeichnen (z. B. „Interior and figures are generic models – not the real rooms or people“,
  „houses chosen at random – not the real addresses“, „roads: today's map“).
- Figuren: allgemeine Modelle (`innen.cast("peter"|"doris"|"guenter"|"petra"|"frank"|"andreas"|"sohn"|"baby", …)`), keine Portraets.
- Szenen-Konvention unveraendert: Datei `code/cXX_….py` mit `A0, A1`, Klasse mit `name, out, DUR`, `cam(ta)`, `frame(t)`,
  `if __name__ == "__main__": run(…)`. A0/A1/out NICHT aendern. Harte Schnitte ueber zwei campath-Schluessel zur selben Zeit.
- Gemeinsame Dateien NICHT aendern: `drei.py, welt.py, modelle.py, innen.py, orte.py, umland.py, prep.py, c00_cold_open.py,
  c04_grenze.py`. Fehlt dir ein Requisit, baue es in deiner Szenendatei (mit `innen.add/put/limb`, `Geo`). Importiere nichts aus
  Szenen, die gerade andere umbauen (c06–c19); erlaubt sind `c00_cold_open` (Welt am Startplatz, `ground(d)`) und `c04_grenze`
  (Grenzmodell, `draw3d`) – so wie deine Dateien sie heute schon nutzen. Wenn deine Datei bisher eine andere Szene importiert
  (z. B. `from c06_poessneck import Poessneck`), loese das auf (Welt/Umland direkt anlegen).
- Karte: immer `Umland` (Gelaende, Staedte, Strassen, Grenze, Namen). Fahrten ueber `Umland.route` mit sichtbarem Auto
  (`orte.gespann()`, `innen.beams()`), Kamera faehrt mit; in der Ferne als heller Punkt mit Lichtkegel auf der Strasse.
- Zuhause: `orte.wohnzimmer()` (erste Familie), `orte.dachkammer()` (Naehen), Haus von aussen `innen.house()` an `orte.HAUS_S` /
  `orte.HAUS_W`. Alle Szenen sollen dasselbe Zuhause zeigen.
- Licht innen: `R.lights = [(an["lampe"], 9.0, orte.WARM)]`, `R.begin(cam, fog=0.0)`, dunkler Himmel; Hervorheben durch `glow=` am Netz.
- Gezeichnete Bilder (`o.picture`): hoechstens 4 neue je Auftrag, nur wo sie Gefuehl/Spannung tragen (angespannte Gesichter im
  Auto, misstrauische Verkaeuferin, Schatten am Waldrand …). Erzeugen ueber die Higgsfield-Werkzeuge (per ToolSearch laden:
  `select:mcp__Higgsfield__generate_image_batch,mcp__Higgsfield__jobs_wait`), Modell `gpt_image_2_6`, `aspect_ratio "3:2"`,
  Stilvorgabe woertlich aus CLAUDE.md (Rueckmeldung 1). Keine Namen, keine echten Personen, keine Schrift im Bild, DDR 1978/79
  (keine modernen Dinge). Das kostet Guthaben des Nutzers: nicht mehr als 4, keine Wiederholungen ohne Not. Herunterladen mit
  `curl -sL -A "HistoricalMapResearch/1.0 curl" -o bilder/<name>.png <url>`; Bild ansehen (Read) und auf Anachronismen pruefen.
  Dateinamen mit deinem Kuerzel beginnen (siehe unten). Keine persoenlichen Angaben des Nutzers an externe Dienste.
- Pruefen: `python3 code/cXX.py sheet /tmp/claude-0/s/175142447283/scratchpad/bf/st/<kuerzel>-N.png t1 t2 …` (t = Sekunden ab
  Szenenbeginn, hoechstens ~10 Bilder je Aufruf; der Rechner hat nur 4 Kerne und andere arbeiten parallel – sparsam, nie `video`).
  Sieh dir die Boegen mit Read an und bessere nach, bis jede Einstellung lesbar, gut ausgeleuchtet und ohne Ueberlappung ist.
  Achte auf: Text ueber hellen Flaechen, Figuren verdeckt, Kamera in Waenden, leere dunkle Bilder, Flimmern (deckungsgleiche Flaechen).
- Nicht committen, nicht pushen, kein Video rendern – das macht der Auftraggeber. Keine Rueckfragen; entscheide selbst.

## Bericht am Ende (kurz)
Je Szene: was jetzt zu sehen ist (Stichpunkte mit Zeiten), neue Bilder (Dateinamen), Annahmen/Kennzeichnungen, offene Maengel,
und ob `python3 code/cXX.py sheet …` zuletzt fehlerfrei lief.
