# Auftrag Runde 5: Szenen des Videos „Ballonflucht 1979“ nach Rueckmeldung 5 ueberarbeiten

Arbeitsordner: /home/user/investiturstreit-render/sarajevo-test/claude/ballonflucht-1979
Lies ZUERST vollstaendig:
1. `CLAUDE.md` (v. a. Rueckmeldung 2, 4, 5 und „Merker“),
2. `quellen/rueckmeldung-5.md` – die Rueckmeldung des Nutzers: Regeln A–K gelten fuer JEDE Einstellung; dazu die Einzelpunkte
   deiner Szenen (Videozeit + 445,9 s = Aufnahmezeit ta; Zuordnung im Zweifel ueber `quellen/transkript.srt` pruefen),
3. `quellen/baukasten-k1.md` (neue Figuren, Innenlicht mit Schatten, `reach=`, `gang()`, Bodenschatten, Bauregel gegen Flimmern),
4. `quellen/baukasten-k2.md` (Karte ohne Lichter, `labels`, eine Grenzlinie, `umland.Fahrt`, `zeit.zeitstrahl`, belegte Daten),
5. die Vorbilder `quellen/vorbild/65.webp`, `66.webp`, `67.webp` (mit Read ansehen): so warm, ruhig und hochwertig sollen Innenszenen wirken,
6. deine Szenendateien und deren Hilfsmodul.

## Was zu tun ist
Die Szenen bleiben in ihrer Anlage (der Nutzer fand vieles gut), werden aber gruendlich veredelt:
- Alle Einzelpunkte deiner Szenen aus `rueckmeldung-5.md` umsetzen. Jeden Punkt im Bericht einzeln abhaken (erledigt / wie / offen).
- Regeln A–K auf jede Einstellung anwenden, auch wo der Nutzer nichts gesagt hat („selber mitdenken“):
  A Text: alles Nacherzaehlende raus, Bildunterschriften raus; nur Benennungen (Datum, Ort, Zahl, Bauteil) klein und dezent.
  B Flimmern: jede bewegte Einstellung an 3 Nachbarbildern (1/30 s) pruefen; eigene Requisiten nach der Bauregel bauen
    (nie deckungsgleiche Flaechen, nichts mit 1–3 mm Abstand auflegen, duenne Teile in der Ferne ausblenden).
  C Karten: `U.draw(..., lights=0)` (Vorgabe), `U.labels` sparsam; eigene Lichthaufen (z. B. `f_gemein.Lichter`) entfernen.
  D/E Figuren: Innenlicht einschalten (`orte.licht(R, an, [netze]); R.begin(cam, fog=0.0, innen=True)`), Haende mit `reach=` sauber
    platzieren, nichts durchdringt Tisch/Modell/Stoff/Zeitung/Maschine/Ballonhuelle; Menschen gehen mit `I.gang()`/`gangphasen`.
  F Fahrten: auf `umland.Fahrt` umstellen (Wagen ist schon unterwegs, gefahrene Linie sichtbar, ruhige Kamera, Wagen in
    Fahrtrichtung auf der Strasse). Eigene alte Fahr-Zeichnungen und doppelt gezeichnete Strassen entfernen.
  G Alle Beteiligten zeigen (beide Familien, soweit der Text es nicht anders sagt – im Transkript nachlesen, wer dabei ist).
  H Uebergaenge: zwischen Einstellungen ueberblenden/durchfahren statt aufploppen; auch Szenenanfang/-ende ruhig (kein Schwarzbild
    mitten im Fluss, ausser wo es erzaehlerisch gewollt ist).
  I Zeitstrahl `zeit.zeitstrahl` an den genannten Stellen (nur belegte Daten aus `baukasten-k2.md`).
  J Nur eine rote Grenzlinie. K keine „AI illustration“-Zeile.
- Eigenkritik: Geh am Ende deine Szenen mit einem Bogen alle ~4 s komplett durch und frage bei jedem Bild: Versteht ein Zuschauer
  sofort, wohin er schauen soll? Ist es hell genug? Leuchtet nur das Wichtige? Steht irgendwo Text, der nichts benennt? Ragt etwas
  durch etwas? Was du findest, behebst du.

## Feste Vorgaben
- A0/A1/out, Klassen- und Dateinamen NICHT aendern. Szenen-Konvention bleibt (`cam(ta)`, `frame(t)`, `run(...)`).
- Gemeinsame Dateien NICHT aendern: `drei.py, welt.py, modelle.py, innen.py, orte.py, umland.py, zeit.py, c00_cold_open.py,
  c04_grenze.py` und Dateien anderer Bloecke. Dein eigenes Hilfsmodul darfst du aendern. Fehlt etwas im Baukasten: in deiner Datei
  bauen und im Bericht nennen.
- Sprache im Bild Englisch; Code-Kommentare Deutsch ohne Umlaute. Annahmen klein mit `o.note(...)` kennzeichnen
  (generic models, houses chosen at random, roads: today's map …). Genauigkeit vor Effekt: nichts erfinden, was als Tatsache erscheint.
- Keine Portraetaehnlichkeit; keine echten Namen auf Schecks/Schildern lesbar (nur andeuten).
- Bilder (`o.picture`): der Nutzer will an mehreren Stellen KEINE Illustration mehr, sondern die Szene im Modell. Neue Bilder nur,
  wenn ein Einzelpunkt es verlangt, hoechstens 2 je Auftrag (Higgsfield per ToolSearch `select:mcp__Higgsfield__generate_image_batch,
  mcp__Higgsfield__jobs_wait`, Modell `gpt_image_2_6`, 3:2, Stilvorgabe woertlich aus CLAUDE.md Rueckmeldung 1, keine Schrift, keine
  echten Personen, DDR 1978/79; kostet Guthaben des Nutzers; Download `curl -sL -A "HistoricalMapResearch/1.0 curl" -o bilder/<kuerzel>-<name>.png <url>`;
  nichts Persoenliches an externe Dienste). Nicht mehr benoetigte `o.picture`-Aufrufe entfernen (Dateien liegen lassen).
- Pruefen: `python3 code/cXX.py sheet /tmp/claude-0/s/175142447283/scratchpad/bf/st/<kuerzel>5-N.png t1 t2 …` (t = Sekunden ab
  Szenenbeginn, hoechstens ~10 Bilder je Aufruf). Der Rechner hat 4 Kerne, sechs Agenten arbeiten parallel: sparsam rendern, nie
  `video`, keine Schleifen ueber hunderte Bilder. Boegen mit Read ansehen und nachbessern.
- Nicht committen, nicht pushen. Keine Rueckfragen – entscheide selbst.

## Bericht am Ende (knapp, als Handback)
Je Szene: Einzelpunkte abgehakt (mit Zeit), was sonst geaendert wurde, entfernte/gebliebene Texte, neue Bilder, Annahmen,
offene Maengel, ob `sheet` zuletzt fehlerfrei lief, Pfade der letzten Boegen.
