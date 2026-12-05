# Sarajevo 1914 – Übergabe für die Animationsproduktion

Dieses Verzeichnis enthält alles, was bis zum 5. Dezember 2026 in einem Claude-Chat erarbeitet wurde.
Ziel ist ein englischsprachiges YouTube-Video von 11 bis 12 Minuten, erzählt komplett auf einer Karte von oben.

## Kanal und Video

- **Kanalkonzept:** Wendepunkte der Geschichte auf der Karte. Kleiner Schauplatz, wenige Stunden, oft entscheidet ein Zufall. Kein Gesicht, Ziel ist AdSense-Monetarisierung.
- **Video 1:** Attentat von Sarajevo, 28. Juni 1914. Video 2 wird die Titanic (Skript existiert in einem zweiten Claude-Dokument).
- **Arbeitstitel:** „Six Assassins, One Street: Sarajevo 1914, Minute by Minute“. „Wrong turn“ steht bewusst nicht in Titel und Thumbnail.
- **Erzählregel:** Nichts vorwegnehmen. Der Ausgang und die Abzweigung werden nicht angekündigt; jede Wendung kommt in dem Moment, in dem sie passiert. Die These („es war keine falsche Abzweigung, sondern die angekündigte Route“) kommt erst nach den Schüssen in Kapitel 6.

## Dateien

| Pfad | Inhalt |
| --- | --- |
| `AUFGABE.md` | Die Testaufgabe für den Vergleich mehrerer KI-Assistenten |
| `SKRIPT.md` | Sprechertext (englisch) mit deutschen Regiehinweisen, Fassung 2 |
| `data/sarajevo-osm.txt` | Echte Kartendaten der Innenstadt, kompaktes Textformat (siehe unten) |
| `code/render_real.py` | Standbild im gewählten Look auf den echten Daten |
| `code/render.py` | Stummer 60-Sekunden-Entwurf des Cold Open auf einer erfundenen Karte (nur als Vorlage für Timing, Kamera, Untertitel) |
| `code/styles.py` | Vier Look-Alternativen als Standbilder, erfundene Stadt |
| `referenz/` | Der bestätigte Look als Bilder und der stumme Entwurf als Video |
| `PLAN.md` | Ziel, Gesamtplan und vereinbarte Lösungen; gilt zusammen mit dieser Datei |
| `quellen/` | Historische Pläne (gemeinfrei) und `QUELLEN.md` |
| `ausgabe/` | Cold Open (Video, Standbilder, Bericht, Code), Abgleich mit 1914 in `ausgabe/abgleich-1914/` |

Faktencheck und Quellen stehen im Claude-Dokument „Sarajevo 1914, Mapped – Skript Video 1“.

## Bestätigter Look („A2“)

Dunkle Nachtstadt, nur die Uferstraße leuchtet. Referenz: `referenz/Look A2 - echte Karte nah.jpg`.

- Hintergrund `#0A0F19`, Gebäude `#1E283A` mit Umriss `#34425A`, Innenhöfe `#0D131F`
- Fluss `#142C46` mit Rand `#28486A`, Brücken `#4E5A6E`, Grünflächen `#0E1C20`
- Uferstraße warm leuchtend `#FFDEA8`, schmaler Kern plus weicher Schein
- Attentäter: nummerierte Punkte in `#FFB846` mit dunklem Rand `#0E121C`
- Wagenkolonne: sechs kleine Punkte `#ECF0F8`, der Wagen des Erzherzogs größer mit Ring (dritter Wagen)
- Schrift: Inter (Bold für Beschriftungen, Medium für Untertitel, Inter Display Bold für die Uhr)
- Uhr oben rechts, darunter „SARAJEVO · 28 JUNE 1914“
- Keine Straßenlaternen. Sie sind als Effekt für den Schluss reserviert.
- Namen der Attentäter stehen nur im Bild; der Sprecher sagt „the carpenter“, „the schoolboy“, „the typesetter“.

## Kartendaten

Quelle: OpenStreetMap, API 0.6, abgerufen am 5. Dezember 2026. Lizenz ODbL.
In die Videobeschreibung gehört „Map data © OpenStreetMap contributors“.

Format von `data/sarajevo-osm.txt`: eine Zeile pro Objekt, `art;zusatz;koordinaten`.

- `art`: `b` Gebäude, `bi` Innenhof (innerer Ring), `h` Straße, `w` Wasserlauf, `W` Wasserfläche, `t` Tram, `B` Brückenfläche, `g` Grünfläche
- `zusatz`: bei Straßen `typ|B|Name` (das `B` nur bei Brücken), bei Gebäuden die Religion, wenn es ein Gotteshaus ist
- `koordinaten`: Ganzzahlen, abwechselnd x und y, als Differenz zum vorherigen Punkt. Einheit 1e-5 Grad, Ursprung bei Länge 18.4050 und Breite 43.8530. Eine x-Einheit ist rund 0,80 m, eine y-Einheit rund 1,11 m.

Wichtige Orte in diesen Einheiten:

| Ort | x | y |
| --- | --- | --- |
| Ćumurija-Brücke | 2175 | 396 |
| Lateinerbrücke | 2400 | 448 |
| Kaiserbrücke (Careva ćuprija) | 2559 | 511 |
| Rathaus (Vijećnica), ungefähr | 2838 | 612 |

Der Appel-Quai von 1914 heißt in den Daten „Obala Kulina bana“. Die Franz-Joseph-Straße heißt heute „Zelenih beretki“ (aus dem Gedächtnis, bitte in den Daten prüfen).

## Standorte der Attentäter

Entschieden am 5. Dezember 2026: Es gelten die Werte aus dem amtlichen Lageplan von 1914
(„Službeno rekonstruisana situacija prilikom prvog i drugog atentata 28 VI 1914“, Drž. arhiv NR BiH, Sarajevo, IV-15-2; Scan aus V. Bogićević, Sarajevski atentat, 1954; Wikimedia Commons, gemeinfrei; Kopie in `quellen/`).
Der Plan ist maßstäblich und wurde über Ćumurija-Brücke, Hadži-Ristić-Straße und Lateinerbrücke auf die Daten eingepasst (Restfehler 1 bis 2 m, Verfahren in `ausgabe/code/abgleich_1914.py`).

| Nr. | Mann | x | Seite | Grundlage |
| --- | --- | --- | --- | --- |
| 1 | Mehmedbašić | 2088 | Nord | nur Anmerkung im Plan: „links von der Kanzlei Dimović bei der Österreichisch-ungarischen Bank“, etwa ±15 m |
| 2 | Čubrilović | 2105 | Nord | im Plan eingezeichnet (Nr. 3 der Legende) |
| 3 | Čabrinović | 2123 | Fluss | im Plan eingezeichnet: am Mast, 33,50 m vor der Ćumurija-Brücke (hier fällt die Bombe) |
| 4 | Popović | 2145 | Nord | im Plan eingezeichnet: Ecke Ćumurija-Straße |
| 5 | Princip | 2374 | Fluss | im Plan eingezeichnet: kurz vor der Lateinerbrücke; nach der Bombe wechselt er zur Ecke Franz-Joseph-Straße (x 2384, Nordseite) |
| 6 | Grabež | 2700 | Nord | nur Anmerkung im Plan: „zwischen Rathaus und Kaiserbrücke“; gezeichnet in der Mitte, ±70 m, Straßenseite unbekannt |

- y ergibt sich aus der Mittellinie der Uferstraße; der seitliche Versatz (+8 / −7 Einheiten) ist Zeichenkonvention, keine Messung.
- Der Plan zeigt außerdem Ilić (x 2149, Nordseite, neben Popović), den Einschlag der Bombe (x 2116) und den Wagen beim Halt (x 2388). Ilić gehört nicht zu den sechs im Skript.
- Die Werte stehen in `ausgabe/code/cold_open.py` (`MEN`) und in `code/render_real.py` (`men`). Die früheren Schätzwerte bleiben als `MEN_ALT` zum Vergleich.
- Die Karte des National WWI Museum ist nur schematisch und weicht ab (Nr. 1 und 2 auf der Flussseite, Grabež an der Kaiserbrücke). Sie gilt nicht.
- Die Männer standen auf rund 490 m (Nr. 1 bis 6), die ersten vier auf nur rund 45 m.

## Offene Punkte

- **Abgleich mit 1914:** Die Daten zeigen das heutige Sarajevo. Im Streifen von rund 150 m beidseits der Uferstraße jedes Gebäude gegen einen historischen Plan prüfen (gemeinfrei: Baedeker-Karte „Sarajevo 1905“ auf Wikimedia Commons; genauer: Stadtplan 1913/14 im GeoPortOst Regensburg). Weiter draußen bleibt die heutige Bebauung als Hintergrund.
- **Standorte:** Erledigt, siehe oben. Offen bleibt nur eine zweite Quelle für Mehmedbašić und Grabež (Gordon Martel).
- **Vier ungeprüfte Aussagen im Skript:** mehr als 16 Millionen Tote; Sophies Rang am Wiener Hof; Tankosić als Waffenlieferant; frühere Krisen ohne großen Krieg.
- **Stimme:** Noch nicht aufgenommen. Die Animation wird auf die fertige Aufnahme geschnitten, nicht umgekehrt. Zuerst nur den Cold Open einsprechen (etwa 45 Sekunden) und Tempo, Ton und Akzent prüfen.
- **Musik, Geräusche, Thumbnail:** offen.

## Arbeitsweise

- Vor jedem vollen Rendern Standbilder an den vollsten Momenten erzeugen und ansehen.
- Eine Datei pro Szene, 1920×1080, 30 Bilder pro Sekunde, gleiche Encoder-Einstellungen; am Ende ohne Neukodierung zusammenfügen.
- `python3 code/render_real.py data/sarajevo-osm.txt bild.jpg` erzeugt das Referenzbild (benötigt Pillow, numpy und die Schrift Inter; der Schriftpfad steht oben in der Datei).
- `code/render.py` und `code/styles.py` zeichnen eine erfundene Stadt. Sie dienen nur als Vorlage für Zeitplan, Kamerafahrt und Untertitel.
