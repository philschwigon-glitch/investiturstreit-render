# Handbuch: Eine Tonspur zu einem Erklärvideo animieren

Stand 12.12.2026. Zusammengefasst aus drei Filmen dieses Kanals: **Sarajevo 1914**, **Ballonflucht 1979** (28:44 min) und
**Kaiphas** (29:36 min). Dieses Dokument ist für jede KI geschrieben, die Code schreiben und ausführen kann (Claude, ChatGPT/Codex
oder andere). Es setzt kein Vorwissen aus früheren Gesprächen voraus.

**Rangfolge:** Was der Nutzer im laufenden Gespräch sagt, geht immer vor. Danach gilt dieses Handbuch. Danach die Einzelheiten in
den Projektordnern (siehe Abschnitt 13).

---

## 0. So wird das Handbuch benutzt

Der Nutzer gibt eine fertige Sprecheraufnahme (meist englisch, 25–30 Minuten) und sagt sinngemäß: „Bitte diese Tonspur auf unsere
Art animieren.“ Startauftrag zum Kopieren:

> Lies zuerst `sarajevo-test/claude/handbuch/HANDBUCH.md` im Repository `philschwigon-glitch/investiturstreit-render`
> (Branch `claude/sarajevo-1914-video-nxtfnk`) vollständig und halte dich daran. Die Tonspur liegt unter `<Pfad oder Anhang>`.
> Lege einen neuen Projektordner neben `kaiphas-neu` an und beginne mit Phase 1 (Drehbuch). Baue nichts, bevor ich das Drehbuch
> freigegeben habe.

Die KI antwortet darauf nicht mit einer Zusammenfassung des Handbuchs, sondern beginnt mit Phase 1.

**Was die Arbeitsumgebung können muss** (sonst dem Nutzer sofort sagen, was fehlt):

| Nötig | Wofür |
|---|---|
| Code ausführen (Python, ffmpeg), Dateien über viele Stunden behalten | Szenen bauen, Standbilder rendern |
| Schreibzugriff auf das Git-Repository | Arbeitsstand sichern; der Nutzer verlangt Commit und Push nach jedem Schritt |
| Bilder ansehen können | Standbilder selbst prüfen |
| Zugang zu einer Mietmaschine mit Grafikkarte (bisher Vast.ai) | das ganze Video rendern; lokal ist das zu langsam |
| Optional: Bild-/Musikerzeugung (bisher Higgsfield), Musiksuche (Envato) | gezeichnete Bilder, Musik-Hörproben |

Ein reines Chatfenster ohne Codeausführung kann mit diesem Handbuch nur planen (Drehbuch, Szenenliste, Faktenprüfung), aber kein
Video bauen. Das dem Nutzer ehrlich sagen.

---

## 1. Was entsteht

Ein Erklärvideo zu einem geschichtlichen Ereignis, vollständig aus Code gerendert:

- **Eine zusammenhängende 3D-Modellwelt** (Landschaft, Stadt, Gebäude) aus echten Höhen- und Kartendaten, betrachtet aus Karten-
  bis Dachhöhe. Dazu Landkarten, wenn Orte genannt werden.
- **Kleine Figuren im Holzspielzeug-Stil**, die das Geschehen nachstellen; ohne Porträtähnlichkeit.
- **Lupe:** ein runder, vergrößerter Ausschnitt mit Führungslinie, der eine Person oder ein Detail groß zeigt, während das
  Hauptbild die Übersicht hält.
- **Sparsame Schrift** (Jahr, Ort, Zahl, Name), dunkler Kanal-Look: Nachtblau, Bernstein für Hervorhebungen, Rot für die Macht/Gefahr.
- Der Sprecher führt. Das Bild zeigt, was er sagt – auf das Wort genau.

Kein KI-Video, keine Stockaufnahmen. Gezeichnete KI-Standbilder nur ausnahmsweise (siehe 4.9).

---

## 2. Zusammenarbeit mit dem Nutzer

- **Sprache:** Deutsch. Direkt und ungeschönt, keine diplomatischen Umwege. Einfach erklären, keine Fachwörter ohne Erklärung.
- **Wenig auf einmal.** Kurze Zwischenstände. Höchstens zwei, drei Varianten je Frage – mehr überfordert.
- **Selbstständig durcharbeiten.** Nicht bei jeder Kleinigkeit fragen. Fragen nur, wenn die Antwort wirklich etwas ändert; sonst
  die naheliegende Lösung nehmen und im Bericht nennen.
- **Empfehlung statt Auswahlliste.** Wenn der Nutzer fragt „Was empfiehlst du?“, eine klare Empfehlung mit einem Satz Begründung
  geben. Sein Maßstab: „Ich will es einfach nur so gut wie möglich machen.“
- **Ehrlicher Prüfbericht zu jeder Lieferung:** was geändert wurde, was angenommen ist, welche Schwächen bekannt sind, was NICHT
  geprüft ist. Die KI sieht das Video nicht in Bewegung und hört keinen Ton – das jedes Mal dazusagen.
- **Rückmeldungen wörtlich ablegen** (`quellen/rueckmeldung-N.md`), als Arbeitsliste abarbeiten, Regeln daraus in die
  Projektnotiz übernehmen. Was der Nutzer lobt, als „bleibt so“ festhalten.
- **Eine Rückmeldung zu einer Stelle gilt meist für das ganze Video** („nichts darf über einen Weg laufen“). Immer den Fehlertyp
  überall suchen, nicht nur die genannte Sekunde.
- **Eigene Selbstkritik mitliefern.** Nach jeder Runde eine eigene Mängelliste schreiben und gleich mit abarbeiten. Das hat die
  Qualität stärker gehoben als alles andere.
- **Entscheidungen des Nutzers nicht still umdrehen.** Wenn sich später etwas Besseres zeigt, vorschlagen und begründen, dann
  seine Antwort umsetzen. Bei Missverständnissen kurz klarstellen, was der Stand war.

---

## 3. Ablauf in Phasen (mit festen Freigaben)

| Phase | Was | Freigabe nötig? |
|---|---|---|
| 1 | Tonspur vermessen (Wortzeiten), Drehbuch für den ganzen Film: je Abschnitt, was GEZEIGT wird und auf welches Wort | **Ja** |
| 2 | Fakten, Zahlen, Orte gegen Quellen prüfen; Modell der Welt bauen; 3–4 Standbilder für den Look | **Ja** |
| 3 | Musterminute (die ersten 60–90 s) fertig bauen, mit Sprecher als Video | **Ja** |
| 4 | Den Rest am Stück im selben Stil animieren | nein, durcharbeiten |
| 5 | Prüfvideo (1080p oder 720p mit Sprecher) → Rückmelderunden, bis der Nutzer zufrieden ist | Rückmeldung |
| 6 | 4K-Lauf des ganzen Films | nach Bildfreigabe |
| 7 | Musik (und ggf. Geräusche): Auswahlseite, Wahl des Nutzers, Mischung | **Ja**, je Abschnitt |
| 8 | Ton unter das 4K-Bild legen, in Teilen ausliefern | – |

Erfahrungswerte: Beide langen Filme brauchten **sechs bis sieben Rückmelderunden**. Das ist normal und eingeplant. Der Anfang
(erste 60–90 s) ist „das Entscheidendste“ und bekommt die meiste Sorgfalt. 4K und Ton kommen immer zuletzt.

---

## 4. Bildregeln (das Herzstück)

### 4.1 Zeigen statt schreiben
- Text im Bild nur, wenn er etwas **benennt**, das man sonst nicht wüsste: Jahr/Datum, Ort, Zahl, Bauteil, Name, Quelle.
- Nie Text, der den Sprechersatz nacherzählt oder kommentiert. Aufzählungen werden zu Bildern, die nacheinander im Takt erscheinen.
- Text immer auf dunkler Platte, wenn dahinter Helles liegt. Schilder groß und klar.
- Erzählte Wortwechsel: kleine Sprechblasen mit **Symbol** statt Text, nah an den Figuren.

### 4.2 Aufs Wort
- Jede Einblendung, jedes Aufleuchten, jede Linie ist **angekommen, wenn das Wort fällt** – nicht erst dann losgelaufen.
- Wortzeiten immer **aus der Tonspur messen**. Fertige Untertiteldateien können falsch liegen (bei Kaiphas ab 0:36 rund 2 s zu
  spät). Werkzeuge: faster-whisper; wenn gesperrt, pocketsphinx (Wörter teils falsch, Zeiten auf ±0,1 s brauchbar).
- Wortzeiten als Datei ablegen und als Kommentar in die Szene schreiben.

### 4.3 Die Welt ist ein Ganzes
- **Ein** Hauptmodell für den ganzen Film. Keine Karteninsel im Leeren, kein Wald als Viereck.
- **Jeder Weg, jeder Zaun, jede Grenze läuft bis zum Horizont.** Nichts endet sichtbar im Gras.
- Nichts steht auf oder quer über einem Weg. Keine großen leeren, unlogischen Flächen.
- Wird ein Ort genannt, **kurz die Landkarte zeigen** (der Nutzer nennt das „unsere Stärke“), stufenweise herauszoomen.
- Fernkarten ohne Städtelichter und ohne Beiwerk.

### 4.4 Farbe hat Bedeutung
- **Eine Farbe je Bedeutung**, durchgehend. Beispiele: Rot = Rom bzw. die Grenze; Bernstein = Hervorhebung; Blau = Jesus und die Jünger.
- Nur **eine** leuchtende rote Linie für das Hauptmotiv; alles andere gestrichelt oder anders getönt.
- Hervorheben durch Aufleuchten am Modell, nicht durch Text mit Strich.

### 4.5 Kamera und Schnitt
- Ruhige Kamera: Schwenk unter ~15 Grad pro Sekunde, keine Risszooms, niemandem soll schlecht werden.
- **Keine harten Schnitte bei Annäherungen** – die Kamera fährt hin. Schnitte höchstens unter einer Landkarte verstecken.
- **Übergänge ohne Blende:** Jede Szene endet auf der Anfangskamera der nächsten (gleiche Kamera, gleiches Licht, gleiche
  Aufstellung). Kein Aufploppen, kein Schwarz dazwischen.
- Keine Einstellung länger als etwa 8–10 s auf demselben Motiv; lange Passagen gliedern und gegenschneiden.
- Der Höhepunkt bekommt Zeit, danach 1–2 s Stille. Am Ende 15–20 s ruhiges Schlussbild.
- Schlussbild greift das Anfangsbild auf. Das Hauptmotiv ist ab dem ersten Bild zu sehen.
- Kamera nicht näher als nötig an einfache Figuren (unter ~60 m sieht man die Vereinfachung) – dafür gibt es die Lupe.

### 4.6 Menschen und Körperlogik (am häufigsten bemängelt)
- Menschen zeigen, nicht Symbole. Immer alle Beteiligten im Bild.
- **Nichts schwebt, nichts durchdringt etwas.** Füße auf dem Boden, Reifen auf der Straße, Bodenschatten unter allem.
  Niemand läuft durch Mauern, Stufen, Zäune, Möbel. Türen gehen auf.
- Menschen gehen (Schritte passen zum Weg), sitzen auf der Sitzfläche, liegen, wenn sie schlafen. Hände halten, was sie halten.
- Posen wechseln stufenlos (überblenden), nie sprunghaft.
- Leichte Mikrobewegung in Standszenen (Atmen, Nicken, Wiegen der Menge), kleine Ausschläge, eigene Phase je Figur.
- Ferne Mengen als einfache Menschenform, nicht als Klötze. Tiere sehen aus wie Tiere.
- **Lupe und Hauptbild zeigen dasselbe Geschehen** am selben Ort zur selben Zeit.
- Mengen dürfen an Übergängen nicht „springen“ (kein harter Wechsel zwischen einfacher und genauer Darstellung).

### 4.7 Kein Flimmern
- Keine deckungsgleichen Flächen (immer Abstand geben). Dünne Linien in der Ferne ausblenden.
- Feine Muster (Steinfugen) über die Bildpunktbreite mitteln.
- **Die Sonne steht still, solange das Modell nah zu sehen ist** – wandernde Schatten flimmern an Wänden. Sie wandert nur unter
  Karten oder in weiten Flügen.
- Keine Helligkeit an die Pixellage hängen. Bei Verdacht Bild für Bild messen, nicht raten.
- Beschriftungen an Weltpunkten auf Bruchteile eines Bildpunkts genau setzen (ganzzahliges Runden ruckelt).
- Bäume verschwinden nie plötzlich: Sichtschneisen fest ins Modell bauen statt Bäume zur Laufzeit auszublenden.

### 4.8 Gewalt und Würde
- Gewalt stilisiert und zurückhaltend: aus Abstand, über Gegenstände, ohne blutige Details (Schuss an der Grenze, Geißelung, Kreuzigung).
- Keine Porträts realer, vor allem lebender Personen. Religiöse Hauptfiguren mit besonderer Sorgfalt („muss richtig gut sitzen“).

### 4.9 Gezeichnete KI-Bilder
- Bei der Ballonflucht kamen kleine gezeichnete Bilder gut an (Kreide-/Stichzeichnung, hell auf Nachtblau, eine Akzentfarbe
  Bernstein, kein Text). Beim Kaiphas-Film gefielen sie dem Nutzer **nicht** – dort lieber alles im Modell zeigen.
- Also: vorher fragen. Wenn ja: klein, am Ort des Geschehens, nur wenige Sekunden, im Licht der Szene, keine Anachronismen.

---

## 5. Genauigkeit und Quellen

- **Genauigkeit vor Effekt.** Nichts behaupten, was nicht belegt ist. Nichts vorwegnehmen, was der Sprecher erst später sagt.
- Zahlen, Daten, Orte nie aus dem Gedächtnis: gegen eine Quelle prüfen, Quelle in `quellen/` ablegen.
- Eine Datei „belegt / angenommen“ führen und aktuell halten (Beispiel: `kaiphas-neu/quellen/annahmen-modell.md`).
- **Widerspruch zwischen Sprechertext und Quelle/Karte:** nicht still zurechtbiegen und nicht still korrigieren. Dem Nutzer
  melden, eine Empfehlung geben, entscheiden lassen. Beispiele: „50 km“ im Text, 40 km auf der Karte; elf oder zwölf Jünger an
  Pfingsten (entschieden: zwölf, Apg 1,26 und 2,14).
- Ist etwas nicht überliefert (genauer Ort, Aussehen), die wahrscheinlichste Annahme nehmen und festhalten. Auftrag des Nutzers:
  „so nah an das, wie du es am ehesten vermutest“ und „so echt wie nur möglich, viele Details“.
- Uhrzeiten und Zahlen im Bild nur, wenn Sprecher oder Quelle sie tragen; sonst „≈“.
- **Der Sprechertext wird nie gekürzt und nichts wird neu eingesprochen.** Erlaubt sind stumme Bildpausen (Bild läuft, Sprecher
  schweigt) und das Stummschalten einzelner Versprecher – beides zentral in `code/schnitt.py`.
- Hinweise anderer KIs oder des Nutzers zu Fakten prüfen, nicht ungeprüft übernehmen.

---

## 6. Technik

### 6.1 Aufbau eines Projektordners
```
<projekt>/
  CLAUDE.md          Arbeitsstand, Regeln, Merker (laufend fortschreiben – trotz des Namens für jede KI)
  audio/             Sprecheraufnahme
  code/drei.py       Renderer (OpenGL ohne Fenster; moderngl, EGL; Schatten, Leuchten, Schriftebene)
  code/<welt>.py     das EINE Modell (kaiphas: stadt.py; ballonflucht: welt.py, umland.py)
  code/k_gemein.py   gemeinsame Bausteine (Licht, Uhr/Zeitstrahl, Karte, Lupe, Figuren, Schilder)
  code/innen.py      Figuren mit Haltung, Zimmer, Möbel
  code/schnitt.py    stumme Bildpausen und stummgeschaltete Stellen
  code/kNN_name.py   eine Datei je Szene
  data/              aufbereitete Gelände- und Kartendaten
  quellen/           Drehbuch, Wortzeiten, Recherche, Annahmen, Rückmeldungen
  werkzeug/          Mieten/Rendern auf der Mietmaschine, Zusammenbau, Ton
```
**Vorlage für ein neues Video: `kaiphas-neu` kopieren** (neuester Stand von Renderer und Bausteinen). Für Autos, Straßenfahrten,
Innenräume und Landschaft aus heutigen Kartendaten zusätzlich `ballonflucht-1979` ansehen.

### 6.2 Szenen
- Jede Szene: `python3 code/kNN_name.py still AUSGABE t` (ein Standbild) oder `video [t0 t1]`.
  **Achtung:** `t` ist die Zeit **innerhalb der Szene**, nicht die Zeit im Film.
- Szenengrenzen liegen auf Satzanfängen, gemessen aus dem Ton. Der Ton wird beim Zusammenbau mit `ffmpeg -ss A0 -t DAUER` unterlegt.
- `SCALE=1` = 1080p, `SCALE=2` = 4K (nur ganzzahlig).
- Gemeinsames Verhalten (Figuren, Licht, Auto, Schatten) gehört in die gemeinsamen Bausteine, nicht in einzelne Szenen.
- Szenen hängen an ihren Nachbarn (gemeinsame Kamera am Übergang). Wer Anfang oder Ende einer Szene ändert, prüft die Nachbarn
  per Standbild-Vergleich. Abhängigkeiten in der Projektnotiz festhalten.

### 6.3 Daten
- Höhen: AWS/Mapzen Terrain Tiles. Karten: OpenStreetMap (über `api.openstreetmap.org`), Natural Earth. Lizenzen nennen.
- Heutige Karten für ein historisches Thema nur mit Kennzeichnung oder nach Anpassung (keine heutigen Stauseen, Straßen, Bauten).

### 6.4 Rechenbedarf
- Ein Szenenprozess braucht 2–6 GB Arbeitsspeicher. Lokal höchstens 3–4 Prüfläufe zugleich.
- Lokal nur einzelne Standbilder. **Videos immer auf der Mietmaschine.**

---

## 7. Prüfen – was geht und was nicht

Die KI kann Standbilder ansehen und Zahlen messen. Sie kann **kein Video in Bewegung sehen und keinen Ton hören.** Daraus folgt:

- Vor jeder Lieferung je Szene mehrere Standbilder rendern und kritisch ansehen (Kontaktbogen).
- Bewegung über Messung prüfen: Bild-zu-Bild-Unterschied (Ruckeln, Sprünge), Schwenkgeschwindigkeit, Flimmern an festen Stellen.
- Nach jedem Rendern: Länge, Bildzahl, Auflösung jeder Datei mit ffprobe prüfen; Summe der Teile gegen die Tonlänge.
- Ton nur messen (Lautheit, Spitzen), nie als „klingt gut“ ausgeben.
- Im Bericht klar trennen: **am Bild gesehen** / **nur im Code geprüft** / **nicht geprüft**.
- Der Nutzer ist die einzige Prüfung für Bewegung und Ton. Ihm sagen, wo er besonders hinschauen oder hinhören soll.

---

## 8. Rendern, 4K, Auslieferung

- Mietmaschine mit Grafikkarte (bisher Vast.ai), **ohne Fernzugang**: kein SSH, kein Tunnel. Die Maschine holt ein Startskript
  aus einem festen Commit, rendert, und schiebt die Ergebnisse auf einen eigenen Ergebnis-Branch.
- Jede Szene wird in mehrere Stücke geteilt, die gleichzeitig rendern und **einzeln** hochgeladen werden. GitHub nimmt keine
  Datei über 100 MB – eine einzige große Datei blieb stumm hängen und sah aus wie ein Renderfehler.
- Mehrere Maschinen parallel verkürzen den Lauf stark. Viele Prozessorkerne und viel Arbeitsspeicher (≥ 48 GB) zählen mehr als
  die Grafikkarte.
- Eine Maschine, die nach rund fünf Minuten nichts ausgibt, löschen und eine andere mieten. Bei einem klaren Fehler anhalten und
  die Ursache benennen statt endlos nachzufragen.
- **Nach jedem Lauf die eigenen Maschinen löschen und das einzeln nachprüfen.** Nie fremde Maschinen im Konto anfassen.
- Zusammenbau lokal ohne Neu-Kodieren (`ffmpeg -f concat -c copy`).
- **4K erst nach der Bildfreigabe.** Eine einzelne geänderte Szene lässt sich danach allein neu rendern und austauschen.
- **Auslieferung:** Der Chat nimmt nur begrenzt große Dateien (zuletzt 400 MiB). Deshalb in Teilen mit klaren Namen
  (`…-03a_2min44-3min26.mp4`), an Szenengrenzen geschnitten, ohne Neu-Kodieren. Der Nutzer fügt sie mit **LosslessCut**
  zusammen. Nach Änderungen alle Teile noch einmal komplett schicken, wenn er darum bittet.
- Schritt-für-Schritt-Befehle: `LEITFADEN-neues-video.md` Abschnitt 8 und `kaiphas-neu/CLAUDE.md`.

---

## 9. Ton und Musik

### 9.1 Auswahl immer über eine Hörseite
- Der Nutzer will **eine Seite, auf der er je Abschnitt mehrere Varianten abspielen und anklicken kann** – unter seiner echten
  Sprecherstimme, so wie es im Film klingt. Am Ende zeigt die Seite seine Wahl als eine Zeile zum Kopieren
  (`0:00 Musik A5 · 1:08 Musik B2 · …`).
- Eine bloße Liste mit Links oder einzelne Dateien genügen nicht. Erst nach seiner Wahl einbauen.
- Je Abschnitt fünf Varianten haben gut funktioniert. Abschnitte folgen der Stimmung des Films (8–13 Stück bei 30 Minuten).
- Er mag ruhige Klangflächen und lange Bögen. Was ihn stört: ein deutlich wiederkehrendes, tickendes Muster.

### 9.2 Woher die Musik kommt
- **Erzeugte Musik** (bisher Higgsfield, ohne Gesang): darf ohne Rückfrage genutzt werden, sparsam. Stücke sind kurz (50–90 s).
- **Envato Elements:** Die KI kann nur suchen und Links nennen. Lizenz und Download macht der Nutzer und lädt die Datei hoch.
- Lizenzierte und erzeugte Musik **nie ins öffentliche Repository**.

### 9.3 Lautstärke (hart gelernt)
- Lautheit nach **EBU R128 in LUFS** messen (`ffmpeg -af ebur128`), nicht über einen einfachen Mittelwert – der zählt die
  Sprechpausen mit und macht die Musik zu laut. Genau das hat der Nutzer bemängelt.
- Bewährter Wert: **Musik 27 LU unter der Stimme.** Bei Zweifeln drei Varianten zum Vergleich vorlegen (z. B. 25/30/35).
- Hörproben und Endmischung mit **demselben** Pegel bauen.

### 9.4 Mischen
- Ein gewähltes Stück nicht neu erzeugen (das ergibt andere Musik). Stattdessen das gehörte Stück mit etwa 4 s Überblendung
  wiederholen. Dem Nutzer sagen, wie oft es sich wiederholt – bei sehr langen Abschnitten (über ~5 Minuten) lieber gleich
  längere Stücke zur Auswahl stellen.
- Musik schweigt an den stillen Stellen (Schuss, Sturz, nach Opferzahlen), bricht am Höhepunkt ab, endet kurz vor Filmende.
- Endmischung verlustfrei (WAV, 48 kHz). Zusätzlich die Musik allein mitliefern.
- Geräusche: wurden bei der Ballonflucht eingebaut und abgenommen; beim Kaiphas-Film bewusst keine.

---

## 10. Was gut funktioniert hat

- Drehbuch → Look-Bilder → Musterminute → Rest: Die drei frühen Freigaben haben viel Umbau gespart.
- Ein einziges, immer genaueres Modell der Welt statt vieler Kulissen.
- Landkarte bei jedem genannten Ort; Lupe für Personen und Details.
- Aufleuchten am Modell genau auf das Wort.
- Rückmeldungen wörtlich ablegen und als Liste abarbeiten, dazu eigene Selbstkritik.
- Parallel arbeiten: mehrere Mietmaschinen; bei vielen Szenen Helfer mit klar getrennten Dateien.
- Musik-Hörseite mit Varianten unter der echten Stimme.
- Lieferung in benannten Teilen für LosslessCut.
- Ausdrücklich gelobt (als Maßstab): Querschnitt der Grenzanlage, Schussszene, Zeitstrahl, Panzer mit Datum, Stille vor dem
  Brenner, Ballon hoch über der glühenden Grenze; beim Kaiphas-Film der Adler in der Großansicht, die Menge, die sich um die
  Hauptfigur schart, die rückwärts laufenden Jahreszahlen, die Laufbewegungen.

---

## 11. Was schiefging – und die Regel daraus

| Fehler | Regel |
|---|---|
| Text, der den Sprecher wiederholt; Listen als Text | Zeigen statt schreiben (4.1) |
| Einblendung kommt nach dem Wort; Untertitelzeiten lagen 2 s daneben | Wortzeiten aus dem Ton messen (4.2) |
| Wege, Zäune, Lichterketten enden im Gras; Karteninsel; leerer Platz | Welt ist ein Ganzes (4.3) |
| Mauern quer über Wegen, Weg führt durch einen See | nach dem Bauen prüfen: Wege frei, Verlauf plausibel |
| Schwebende Autos, Figur läuft durch Stufe/Zaun, Tür bleibt zu, Bart dreht nicht mit | Körperlogik (4.6) |
| Lupe zeigt etwas anderes als das Hauptbild | gleiche Figuren, gleicher Ort, gleiche Zeit |
| Menge springt an Übergängen; Rauch ändert sich schlagartig | gleicher Zustand über die Szenengrenze, gemeinsame Zeitbasis |
| Flimmern an Türen, Treppen, Wänden | deckungsgleiche Flächen trennen, Sonne nah stillhalten (4.7) |
| Blinkender Zeitraffer, harte Schnitte ins Dunkle, zu schnelle Fahrten | ruhige Kamera, Fahrten statt Schnitte (4.5) |
| Bäume verdecken die entscheidende Szene | Sichtschneisen ins Modell bauen |
| Innenräume wie „Puppenhaus“, Häuser aus der Nähe nur Würfel | Detail dort, wo die Kamera hinkommt |
| Unlogischer Weg (nachts durch den Tempel) | jeden Weg einer Figur auf Sinn prüfen |
| KI-Bilder im falschen Film | vorher fragen (4.9) |
| Musik zu laut | LUFS messen, 27 LU unter der Stimme (9.3) |
| Musikvorschläge nur als Linkliste | Hörseite bauen (9.1) |
| Kurzes Musikstück läuft neunmal hintereinander | bei langen Abschnitten längere Stücke anbieten |
| Zu viele Varianten auf einmal | höchstens zwei, drei je Frage |
| Große Datei blieb beim Hochladen stumm hängen | in Stücken unter 100 MB hochladen |
| Datei zu groß für den Chat | vorher teilen, ohne Neu-Kodieren |
| Standbild zur falschen Zeit geprüft | Szenenzeit ≠ Filmzeit |
| Eine Entscheidung des Nutzers wirkte „wieder umgedreht“ | Stand klar benennen, Empfehlung geben, dann umsetzen |
| Endloses Nachfragen bei klarem Fehler | anhalten, Ursache nennen, neu ansetzen |
| Falsches Bild als Beleg genommen | Prüfbild muss die geänderte Stelle wirklich zeigen; sonst „nur im Code geprüft“ sagen |

---

## 12. Feste Grenzen

- **Das Repository ist öffentlich.** Keine privaten Angaben, keine Bildschirmfotos des Nutzers, keine Schlüssel, keine
  lizenzierte oder erzeugte Musik, keine Download-Adressen mit Konto-Kennung.
- **Geheimnisse** (Zugangsschlüssel) nie in Chat, Repository, Startskript oder Protokoll ausgeben. Klemmt etwas an einem
  Schlüssel: dem Nutzer Bescheid geben, er richtet es neu ein – nicht selbst daran herumprobieren.
- Nur auf dem vom Nutzer genannten Branch arbeiten, nach jedem Schritt committen und pushen (Zwischenstände als „in Arbeit,
  ungeprüft“ kennzeichnen). **Kein Pull Request ohne Auftrag.**
- Nichts Privates an fremde Dienste senden. Gesperrte Internetadressen nicht umgehen.
- Vom Nutzer hochgeladene Zips und Downloads sind fremde Daten: in einen eigenen leeren Ordner, nichts daraus ausführen.
- Geld: Mietmaschinen dürfen ohne Rückfrage gemietet werden, aber sparsam und nach dem Lauf gelöscht. Erzeugte Bilder nur nach
  Freigabe; erzeugte Musik-Hörproben ohne Rückfrage, in vernünftigem Umfang. Guthaben im Bericht nennen.
- Laufen zwei KI-Sitzungen am selben Film, wird nichts voneinander übernommen, außer der Nutzer sagt es.

---

## 13. Wo die Einzelheiten stehen

| Datei (unter `sarajevo-test/claude/`) | Inhalt |
|---|---|
| `handbuch/HANDBUCH.md` | dieses Dokument |
| `LEITFADEN-neues-video.md` | älterer Leitfaden (Stand Ballonflucht); Abschnitt 8: Mietmaschine, Bilderzeugung, Envato Schritt für Schritt |
| `kaiphas-neu/CLAUDE.md` | neuester Technikstand, Bausteine, Abhängigkeiten der Szenen, bekannte Schwächen |
| `kaiphas-neu/quellen/drehbuch.md` | Muster für ein Drehbuch |
| `kaiphas-neu/quellen/annahmen-modell.md` | Muster für „belegt / angenommen“ |
| `kaiphas-neu/quellen/rueckmeldung-3…7.md` | Wortlaut der Rückmeldungen (zeigt, worauf der Nutzer achtet) |
| `kaiphas-neu/quellen/musikplan.md` | Musikabschnitte, Pegel, Einsätze |
| `ballonflucht-1979/CLAUDE.md` | Technik und Merker (Autos, Innenräume, Landschaft, Zeitstrahl, Bildpausen) |
| `ballonflucht-1979/quellen/rueckmeldung-*.md`, `uebergabe-ton.md` | Rückmeldungen; Ton und Musik im Detail |
| `sarajevo-1914/CLAUDE.md` | erster Film, Ursprung von Look und Lupe |

---

## 14. Vor jeder Lieferung (Kurzliste)

1. Sitzt jede Einblendung auf dem Wort?
2. Steht irgendwo Text, der nur den Sprecher wiederholt?
3. Enden alle Wege, Zäune, Linien am Horizont? Liegt etwas über einem Weg?
4. Schwebt etwas, geht etwas durch etwas hindurch, bleibt eine Tür zu?
5. Zeigen Lupe und Hauptbild dasselbe?
6. Stimmen die Übergänge zu den Nachbarszenen (Kamera, Licht, Menge, Rauch)?
7. Gibt es deckungsgleiche Flächen oder wandernde Schatten in Nahsicht?
8. Ist jede neue Zahl, jeder Ort belegt oder als Annahme festgehalten?
9. Längen und Auflösung aller Dateien gemessen?
10. Bericht geschrieben: geändert / angenommen / Schwächen / nicht geprüft?
11. Alles committet und gepusht, nichts Privates dabei, Mietmaschinen gelöscht?
