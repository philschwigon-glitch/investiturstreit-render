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
| `ausgabe/` | Cold Open (Video, Standbilder, Bericht), Kapitel 1 bis 6 in `ausgabe/kapitel/`, Code in `ausgabe/code/`, Abgleich mit 1914 in `ausgabe/abgleich-1914/` |
| `data/gebaeude-1912.txt` | Ergebnis der Gebäudeprüfung gegen Walnys Plan von 1912; „unbebaut“ wird nicht gezeichnet |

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
- Die Werte stehen in `ausgabe/code/sarajevo.py` (`MEN`, `CAR_HALT`, `PRINCIP_SHOT`) und in `code/render_real.py` (`men`). Die Fassung mit den früheren Schätzwerten liegt als Video in `ausgabe/abgleich-1914/`.
- An der Ecke gilt für die Nahaufnahme: Wagen beim Halt x 2388, y 483,5 (Plan Nr. 8); Princip in der Richtung laut Plan (Nr. 7), aber im Abstand laut Skript (rund 1,5 m zwischen den Rändern der Punkte). Das weicht rund 1 m vom Planwert ab; der Plan löst das nicht genauer auf.
- Die Karte des National WWI Museum ist nur schematisch und weicht ab (Nr. 1 und 2 auf der Flussseite, Grabež an der Kaiserbrücke). Sie gilt nicht.
- Die Männer standen auf rund 490 m (Nr. 1 bis 6), die ersten vier auf nur rund 45 m.

## Offene Punkte

- **Abgleich mit 1914:** Teilweise erledigt. Im Streifen von rund 150 m beidseits der Uferstraße wurden die 817 heutigen Gebäude gegen „Walnys Plan von Sarajevo“ (Neuauflage 1912, 1:10 000, Wikimedia Commons, gemeinfrei) geprüft: 482 bebaut, 180 unklar, 155 unbebaut (diese werden weggelassen). Der Scan hat nur rund 2 m je Pixel; er trägt Blöcke, keine einzelnen Häuser, und seither verschwundene Gebäude fehlen weiter. Für mehr braucht es das Original in voller Auflösung (Commons, 12 234 px) oder den Stadtplan 1913 aus dem GeoPortOst; beide ließen sich von hier nicht laden (Abrufgrenze, Bot-Schutz). Weiter draußen bleibt die heutige Bebauung als Hintergrund.
- **Standorte:** Erledigt, siehe oben. Offen bleibt nur eine zweite Quelle für Mehmedbašić und Grabež (Gordon Martel).
- **Vier ungeprüfte Aussagen im Skript:** mehr als 16 Millionen Tote; Sophies Rang am Wiener Hof; Tankosić als Waffenlieferant; frühere Krisen ohne großen Krieg.
- **Stimme:** Noch nicht aufgenommen. Die Animation wird auf die fertige Aufnahme geschnitten, nicht umgekehrt. Zuerst nur den Cold Open einsprechen (etwa 45 Sekunden) und Tempo, Ton und Akzent prüfen.
- **Musik, Geräusche, Thumbnail:** offen.

## Stand der Animation (5. Dezember 2026)

Jede Szene ist eine Datei in `ausgabe/code/` auf dem gemeinsamen Baustein `sarajevo.py`. Aufruf im Projektordner: `python3 ausgabe/code/s03_six_chances.py times|sheet|stills|check|video`.

| Szene | Datei | Video | Länge (Platzhalter-Tempo) |
| --- | --- | --- | --- |
| Cold Open | `s00_cold_open.py` | `ausgabe/cold-open.mp4` | 56,0 s, auf die Aufnahme F5 geschnitten (Fassung 4: `s00_cold_open_fassung4.py`) |
| 1 The Programme | `s01_programme.py` | `ausgabe/kapitel/k1-the-programme.mp4` | 69,2 s, auf die Aufnahme F5 geschnitten (Fassung 4: `s01_programme_fassung4.py`) |
| 2 Six Men | `s02_six_men.py` | `ausgabe/kapitel/k2-six-men.mp4` | 59,8 s, F5, nur Männer 1 bis 5: die Aufnahme endet bei 185 s (Fassung 4 vollständig: `s02_six_men_fassung4.py`) |
| 3 Six Chances | `s03_six_chances.py` | `ausgabe/kapitel/k3-six-chances.mp4` | 67,2 s |
| 4 The Safe Route | `s04_safe_route.py` | `ausgabe/kapitel/k4-the-safe-route.mp4` | 93,4 s |
| 5 Five Feet | `s05_five_feet.py` | `ausgabe/kapitel/k5-five-feet.mp4` | 114,6 s, F5 |
| 6 The Wrong Turn? | `s06_wrong_turn.py` | `ausgabe/kapitel/k6-the-wrong-turn.mp4` | 79,8 s, F5 |
| 7 Thirty-Seven Days | `s07_thirty_seven_days.py` | `ausgabe/kapitel/k7-thirty-seven-days.mp4` | 130,5 s, F5, mit Ausblick |

- **Sprachaufnahme:** `audio/Sarajevo 1914 Fassung 4 komplett.mp3` (14:15 min), Zeitstempel je Satz in `audio/zeiten-fassung4-automatisch.txt` (automatisch erkannt mit faster-whisper `small.en`; Namen dort falsch geschrieben, Zeiten brauchbar). Cold Open, Kapitel 1 und 2 sind darauf geschnitten: je Szene `AUDIO0`, `LENGTH` und `VOICE` (Zeiten der Gesamtaufnahme). Zusammengefügt mit Ton: `ausgabe/vertont/` (die große Datei ohne Neukodierung ist über 100 MB und nicht im Repository, nur die Vorschau). Der gesprochene Text ist Fassung 4 und weicht von `SKRIPT.md` (Fassung 2) ab; die Untertitel folgen der Aufnahme. Kapitel 3 bis 6 stehen noch auf Fassung 2.
- **Neue Aufnahme F5 (erste 3 Minuten):** `audio/Sarajevo F5 Zwischenstand 3min.mp3` (185 s), Zeiten in `audio/zeiten-f5-automatisch.txt` und `audio/woerter-f5.json`. Darauf geschnitten sind Cold Open, Kapitel 1 und der Anfang von Kapitel 2 bis Princip (mit Ton: `ausgabe/vertont/f5-erste-drei-minuten.mp4`). In Kapitel 1 zwei Regionalansichten (Wien–Sarajevo; Österreich-Ungarn mit Bosnien, dessen Umriss die heutige Grenze ist), die Kolonne steht wie am Ende des Cold Open vor dem ersten Mann. Der F5-Text kündigt die Route samt Abbiegen an der Brücke schon in Kapitel 1 an; sie wird ohne Namen gezeichnet und verblasst wieder. Neu: Zoom hinaus auf Europa und zurück (`GEO`, Küsten aus `data/europa-kueste.txt`, keine Grenzen), harter Schnitt in die Menge, Messlinie „LESS THAN 500 M“, Postkarte von 1914 als Bildkarte neben der Karte (siehe `quellen/QUELLEN.md`). Bei „four empires“ zweiter Zoom auf Europa: die vier Reiche in den Grenzen von 1914 (`data/grenzen-1914.txt`, Baustein `REGIONS`/`regions`/`borders`), bei „sixteen million“ steigen Totenzahlen je Land als Spannen (Quelle und Lizenzvorbehalt in `quellen/QUELLEN.md`).
- **Rückmeldung zu den ersten drei Minuten (eingebaut):** Pause nach „past all six of them“ in der Tonspur um 0,55 s gekürzt (`audio/Sarajevo F5 Zwischenstand 3min (Pause gekuerzt).mp3`, 184,48 s, Wortzeiten `audio/woerter-f5-gekuerzt.json`; die Szenen nutzen `shifted(…, 0.55, 36.6)`; Cold Open jetzt 55,45 s, Kapitel 1 ab 55,45 s, Kapitel 2 ab 124,65 s). Kleine 3D-Bildkarten aus den Kartendaten (`ausgabe/code/modell.py`, `inset`): Flug an den sechs Männern entlang beim Zählen, „IN THE CROWD“, Fluss und Stadt, Rathaus mit kreisender Kamera, Polizisten, je Mann in Kapitel 2. Angenommen und nicht aus Quellen: Haushöhen (11 m, Rathaus 19 m), Figuren und Kleidung, Standort der Polizisten am Bordstein. Brücken queren jetzt den Fluss (`bridge_span`), die Ćumurija-Brücke pulsiert und ist beschriftet. Statt harter Schnitte in Kapitel 2 weiche Kamerafahrten. Untertitel liegen auf einer eigenen Ebene (sauberes Ein- und Ausblenden).
- **Zweite Rückmeldung (eingebaut):** `modell.py` neu: Flussbett mit Ufermauer (Blick durch die Öffnung auf Straßenhöhe, kein Flackern mehr), sauberer Beschnitt an der Nahebene, Gehsteige, Fenster, Rathaus mit Streifen, Bogenfenstern, Zinnen und Kuppel, mehr Zuschauer, Häuser vor der Kamera werden weggelassen, einfacher offener Wagen mit Insassen (`car`), Bildfach unten rechts in der Tafel (`portrait=`), `man_xy`. Angenommen: Mauerhöhe 3,8 m, Gehsteig bis 9,8 m von der Straßenmitte, Fenster, Kuppelmaße, Wagenform, Sitzordnung. Cold Open: bei „And over here“ 3D-Tafel des Wagens (steht, fährt los), Postkarte klein darin. Kapitel 1: Wagen-Tafel links mit der Zeichnung des Paars, Bosnien erst rot („occupied since 1878“), bei „not even six years ago“ Pfeile und Farbwechsel („annexed 1908“; bewusst keine marschierenden Soldaten, weil die Truppen seit 1878 im Land standen), Armee als Blöcke im Südwesten mit „outside the city“ und „NO SOLDIERS HERE“ an der Straße (Lage des Zeichens frei, „manoeuvres ended the day before“ noch in den Faktencheck). Kapitel 2: jeder Mann mittig in der Lupe, Flussseite von Norden gesehen, Porträt unten rechts, bei Nr. 5 erst Brücke und Fluss, dann zu ihm, ab „sign up as a volunteer“ sein Gesicht groß.
- **Dritte Rückmeldung (eingebaut):** Figuren stehen vor den Fassaden (`free`, `man_at`), je Kamerafahrt ein fester Satz weggelassener Häuser (`cut=sweep(…)`, nichts verschwindet mehr beim Zoomen), nahe Figuren blenden weich aus statt zu blinken, Wagen in fester Zeichenreihenfolge. Zähl-Lupe im Cold Open springt von Mann zu Mann und hält; „IN THE CROWD“ und Rathaus-Tafel bleiben bis zum Schnitt. Armee: Zoom ins Umland, roter Kreis mit Punkten bei Tarčin (`TARCIN`, Lage ungefähr, „about 25 km“, Manöver 26.–27. Juni: alles noch in den Faktencheck), danach zurück zur Straße („not one soldier“). Hof: Tafel „A COURT PROCESSION“, Sophie rückt von seiner Seite ans Ende der Reihe („She walks last“; vereinfachte Darstellung ihres Rangs, Faktencheck offen). Kapitel 2: alle Lupen vom Fluss aus gesehen.
- **Vierte Rückmeldung (eingebaut, Kapitel 1):** Zeitleiste „1878 occupied · 1908 annexed · 1914 today“ mit Klammer „not even 6 years“ (`timeline`) statt zweier Tafeln; Tafel „28 JUNE · VIDOVDAN“ (Jahrestag der Schlacht auf dem Amselfeld 1389); Hof als zwei Stühle (`seats`, `court`): Sophies Platz neben ihm wird durchgestrichen, sie rückt an den Rand („Born a countess, not a royal“ → „Not allowed to sit at his side“), unter der Wagen-Tafel dieselben Stühle beide besetzt (`today`). Die Prozession entfällt. Russland 1914 geprüft: eine Fläche, keine Überlagerung. Die komplette Aufnahme Fassung 5 liegt auf dem Rechner des Nutzers (`Desktop\AUDIOS\Sarajevo_1914\Fassung5`) und fehlt hier noch.
- **Komplette Aufnahme F5 (6. Dezember 2026):** `audio/Sarajevo F5 komplett.mp3` (11:53 min; am Ende ein Ausblick auf das Titanic-Video), Wortzeiten `audio/woerter-f5-komplett.json`, Sätze `audio/zeiten-f5-komplett-automatisch.txt` (faster-whisper `small.en`, Ton über ffmpeg dekodiert). Für den Schnitt gilt die Fassung mit der um 0,55 s gekürzten Pause: `audio/Sarajevo F5 komplett (Pause gekuerzt).mp3` mit `audio/woerter-f5-komplett-gekuerzt.json`; Szenen nutzen `shifted(…, 0.55, 36.6)`. Neu darauf geschnitten: `s02b_six_men_2.py` (184,45 s, 29,3 s: Nr. 6, Belgrad und die Schwarze Hand als Regionalansicht, Zyankali, „six tries“), `s03_six_chances.py` (213,75 s, 90,8 s: Kolonne, Wagen-Lupe mit Potiorek und Lojka, Abstand zu Nr. 1, Polizist, Bombe mit Zünder-Zähler, Sprung in den Fluss, Vollgas zum Rathaus), `s04_safe_route.py` (304,55 s, 83,1 s: Rathaus, Zitat, geplante und neue Route, Princip wechselt an die Ecke). Mit Ton: `ausgabe/vertont/f5-minute-3-bis-6.mp4` und alles bis 6:28 in `ausgabe/vertont/f5-anfang-bis-kapitel-4.mp4`. `modell.py` kann jetzt graue Männer, Männer an anderem Ort, einzelne Wagenpositionen und leuchtende Punkte (`sparks`: Bombe, Explosion, Aufspritzen). Angenommen und in den Faktencheck: Zünder „about 12 seconds“ (im Bild erzählerisch gedehnt und so beschriftet), Polizist neben Nr. 1 (Lage frei), Flugbahn der Bombe, Zitat im Rathaus („roughly, as reported“), Name „Schiller's delicatessen“ (Lageplan), Uhr „BEFORE 10:30“/„ABOUT 10:45“, Grabež ohne Porträt. Kapitel 5 und 6 stehen noch auf Fassung 2 (ab 387,65 s der gekürzten Aufnahme).
- **Rest der Aufnahme F5 (6. Dezember 2026, zweiter Teil):** Eigene Kritik an 3:05–6:28 eingebaut: Rathaus als schematische Innenansicht (`inside` in `s04`: Bürgermeister, Rede bricht ab, Zitat, Sophie; Lage der Figuren angenommen), „Meanwhile, the six" nah an den vier Männern (Festnahme mit zwei Polizisten, die anderen treiben ab; Bewegung frei gezeichnet), Blick von der Straße in `s02b` (`inset` mit Azimut −90), geplante Route kräftiger (`PLAN`). Neu auf die Aufnahme geschnitten: `s05_five_feet.py` (387,65 s, 114,6 s), `s06_wrong_turn.py` (502,25 s, 79,8 s), `s07_thirty_seven_days.py` (582,05 s, 130,5 s, bis zum Ende samt Ausblick „North Atlantic, 1912"). `modell.py`: frei gesetzte Wagen (`cars=[(ux, uy, Richtung, Erzherzog?)]`). Kapitel 7: Europa in den Grenzen von 1914, zwei Lager, Tageszähler bis „37 DAYS", Theresienstadt, Gegenfrage, Schluss an der Ecke („THE RIGHT TURN"). Angenommen oder aus dem Gedächtnis, in den Faktencheck: 30. Juli (russische Mobilmachung), 1. und 3. August (deutsche Kriegserklärungen), 4. August (Belgien, Großbritannien); Krisen 1905, 1908, 1911, 1912–13; Theresienstadt (Lage 14,15° O, 50,51° N); Graf Harrach als Zeuge der letzten Worte; „Wrong way!" und das Zitat im Rathaus sinngemäß; Sitzordnung im Wagen vereinfacht; Abfahrt über die Lateinerbrücke zum Konak (nur Pfeil, kein Ort eingezeichnet); „45 minutes ago"; Uhr „BEFORE 11:00"/„BY 11:30". Alles mit Ton: `ausgabe/vertont/f5-komplett.mp4`.
- **Eigener Verbesserungsdurchgang (6. Dezember 2026, dritter Teil):** Ziel Zuschauerbindung und bessere Modell-Lupen. Messverfahren: Anteil geänderter Pixel je halbe Sekunde, „still“ = unter 1 % über mindestens 5 s; vorher 146 s von 712 s, danach 82 s (zwölf Stellen von 5 bis 9,5 s, die längsten bei 1:46, 6:59, 10:05, 11:12 und 11:42). `modell.py`: Sockel und Gesims an den Häusern, Dunst am Horizont, Randabdunklung, Lupen gleiten herein; `card()` ebenso. Neue Lupen: Quai von der Straße (Kapitel 4, „WIDE AND FAST“), Wagen fährt an der Ecke vorbei (Kapitel 4), Abbiegen und kreisende Ecke (Kapitel 5), Ecke und „EVERY CAR HAS TO SLOW DOWN HERE“ (Kapitel 6). Kapitel 7: Tageszähler mit Balken, 48-Stunden-Zähler, Krisen 1908 und 1912–13 auf der Karte, Tafel „VIENNA · FOR WAR / AGAINST“ (vereinfacht, keine Zählung echter Personen), Straßenlaternen als Schlusseffekt. Schriften in Kapitel 5 bis 7 größer, Route in Kapitel 1 kräftiger. Alle neun Szenen neu gerendert. Offen: die zwölf restlichen ruhigen Stellen, Geräusche und Musik.
- **Endfassung der Aufnahme: F5c (6. Dezember 2026, vierter Teil).** `audio/Sarajevo F5c komplett.mp3` (13:51 min, Skript an sieben Stellen geändert), Wortzeiten `audio/woerter-f5c.json`, Sätze `audio/zeiten-f5c-automatisch.txt`. Keine Pause mehr gekürzt: die Szenen nutzen `VOICE = [...]` ohne `shifted`. Aufteilung (Sekunden): s00 0–55,4 · s01 55,4–180,3 · s02 180,3–239,8 · s02b 239,8–289,1 · s03 289,1–383,7 · s04 383,7–467,2 · s05 467,2–581,3 · s06 581,3–659,8 · s07 659,8–831,3. Fertig mit Ton: `ausgabe/vertont/f5c-komplett.mp4` (mit Geräuschen) und `…-ohne-geraeusche.mp4`. Rückmeldung des Nutzers dazu, eingebaut: (1) **Untertitel im Bild sind aus** (`SUBTITLES = False` im Baustein; der Text liegt als `ausgabe/vertont/f5c-komplett.srt` bei). (2) **Geräuschspur** `ausgabe/code/sfx.py`: rein synthetisch, je Bildereignis (alle `T_…` der Szenen) ein sehr leiser Ton, Bombe/Schüsse/Sprung gedämpft; rund 30 dB unter der Stimme gemischt; niemand hat sie angehört. Der Nutzer hat Envato Elements und kann echte Aufnahmen liefern. (3) Kapitel 2: Nr. 1–3 mit Klammer „THREE · WITHIN 30 M“, Nr. 4 bis zu seinem Satz grau (der Lageplan bleibt: Nr. 4 steht tatsächlich am nächsten an der Brücke). (4) Porträts und Paar neu in anderer Pose, Rathaus als Bilderbuch aus fünf KI-Bildern (`inside` in `s04`, siehe `quellen/QUELLEN.md`). (5) Bomben-Lupe: Umstehende fallen, der Wagen dahinter wird beschädigt (`blast`, `wreck` in `modell.py`); Nr. 3 springt sichtbar in den Fluss. (6) Zuschauer stehen nicht mehr in Straßenmündungen (`MOUTHS` im Baustein); Princip wartet an der Westecke der Franz-Joseph-Straße (`PRINCIP_CORNER = (2378, 9)`; welche Ecke Schillers Laden hatte, klärt der Lageplan nicht). (7) Kapitel 6: bei „The new one would have saved him“ wird die neue Route hell nachgezogen. (8) Kapitel 1 neu: Sophie-Absatz, drei beschriftete Länder (`three`), Kapitel 2b: Linie nach Belgrad („REMEMBER THIS LINE“), Kapitel 7 erste Hälfte neu (Waffenlinie, Männer in Wien, Ermittler, Forderungen und Serbiens Antwort, Bündniskette Land für Land; `voices`). **Angenommen, nicht belegt:** welche drei der sechs die Waffen in Belgrad bekamen (gezeigt Nr. 3, 5, 6); der Ermittler als Punkt Wien→Sarajevo; die sechs roten Punkte „Vienna · for war“ (im Bild als vereinfacht bezeichnet); Punkte für Serben in Bosnien („illustration, not a count“); Gestürzte, verletzte Punkte und Wagenschaden bei der Bombe; alle neuen Skriptaussagen in Kapitel 1, 2 und 7 sind ungeprüft (Faktencheck).
- **Zweite Rückmeldung zu F5c (eingebaut):** Routenlinien liegen auf der Fahrbahn (neue Route −1,2 m, angekündigte +2,6 m von der Mittellinie; die Fahrbahn reicht etwa von −4 bis +5 m), neue Route grün (`NEWR` in `s04`–`s06`), angekündigte blau gestrichelt. Strichlinien hängen an der Karte und laufen in Fahrtrichtung (`Frame.line`, kein Wandern beim Zoomen). Sitzplan „Who knew“: Fahrer und Offizier vorn, Gouverneur, Erzherzog, Sophie hinten. Neue Bilder (siehe `quellen/QUELLEN.md`): Wagen mit vier Personen, Szene nach den Schüssen (Kapitel 5), Porträt Franz Ferdinand (Kapitel 7), Zeichnung statt Postkarte im Cold Open. Porträt-Zoom in Bruchteilen von Pixeln (kein Ruckeln). Schluss: die gestrichelte Linie wird ganz zur festen Linie mit Pfeil. Geräusche: die synthetischen Töne an jeder Tafel kamen schlecht an („schrecklich“); gut ankam das leise Rauschen beim Linienziehen. Jetzt: Tafeln still, echte Whooshes bei Kamerafahrten, Pops bei Punkten, echter Pistolenschuss, Explosion, Wasser (`sfx.py`, Varianten A/B/C); Vorbild laut Nutzer: Zack D Films, Simplicissimus, aber dezenter. Der Nutzer wählt anhand von Hörproben.
- **Dritte Rückmeldung zu F5c und Tonauswahl (eingebaut):** Armee-Szene (`s01`): Lager als Soldatenfiguren und Zelte im roten Kreis, schematische Hügel (Sinnbild, keine vermessenen Gipfel, keine Zählung), Entfernung „ABOUT 25 KM“ auf der Linie; Ursache der leeren Szene war ein veralteter Satzindex. Brücke (`s02`): Nr. 4 erscheint erst, wenn er genannt wird, dazu Maßlinie „about 40 m to the first bridge“; die Punkte bleiben auf den Plätzen des Plans von 1914. Lupe `s04`: der Wagen fährt mit der Front nach Westen und läuft mit dem Kreis auf der Karte mit. Geräusche nach Wahl des Nutzers aus `ausgabe/vertont/geraeusch-auswahl.html`: Kamera 1C (einmal, mindestens 4 s Abstand), Punkt 2C (5 dB leiser), Linie 3C, Wagen 4A, Akzent 5B, Bombe 6A, Wasser 7A, Schuss 8A, Tafel 9B; Zuordnung und Pegel in `ausgabe/code/sfx.py`, Tafelzeiten in `ausgabe/code/tafeln.tsv` (aus `CARDLOG=datei python3 … check`). Vor jeder neu ausgelieferten Fassung die Aufnahmen über Higgsfield neu laden (Lizenzregel).
- **Zweite Tonrunde (eingebaut):** Die Linie am Anfang zieht sich in 1,25 s von links ins Bild (`line_in` in `s00`, Maske in `sarajevo.py`). Einzelstellen in `sfx.py`: Schimmer 10F „Riser, Soft, Chimes, Airy“ zur Linie, 11A „Whoosh, Deep, Crisp, Cinematic“ bei Zoom hinaus/hinein (0:03/0:05), 12B „Pulse Signal, Suspense“ nur bei den sechs Punkten im Cold Open, 13A Bleistiftlinie bei der Messlinie (0:25), 14A „Whoosh, Airy, Tonal, Bass“ bei „Look at the map“ (1:56; die Tafel dort bleibt still).
- **Fremdes Feedback, vom Nutzer freigegebene Auswahl (eingebaut):** Schüsse −5 dB Spitze mit Rückwürfen und Nachhall, Bombe −6 dB mit tiefem Grollen (beides in `sfx.py` errechnet, kein Glas: keine Quelle), nach den Schüssen 4 s kein weiteres Geräusch; `s02`: Zeilen unter den Namen 32 px weiß; `s00`: Opferzeile „estimates … range from 15 to 22 million“ (gesprochen „some sixteen million“ bleibt); `s01`: langsame Kamerafahrt auf den Wagen, größere Tafelschrift, durchgestrichene Krone als Sinnbild zu „never be empress“; `s05`: Fenster „NO. 5 · ON THE CORNER“ während der Rückfahrt. Zurückgestellt: Musik, stilisierte Porträts, neue Sprachaufnahme für das Zitat. Der Film hat keine Musik; die Musik-Angaben des Feedbacks trafen nicht zu.
- **Töne vereinheitlicht (eingebaut):** Linie am Anfang mit 10G „Electric, Neon, Light“ (1,5 s) und in 0,7 s gezogen. Gleiches klingt gleich: `kamera.tsv` (jede Kamerabewegung, aus `camera(t)` errechnet) und `linien.tsv` (jede gezogene Linie, per `LINELOG=datei … check` erfasst) ergänzen in `sfx.py` Whoosh 1C und Stift 3C überall, wo bisher nichts lag; Mindestabstand zwischen zwei Whooshes 3 s, nach den Schüssen bleibt es 4 s still. Nach Bildänderungen `tafeln.tsv`, `kamera.tsv`, `linien.tsv` neu erzeugen. Musik: Vorschläge aus Envato Elements (Connector, nur Suche und Links, kein Anhören oder Laden von hier) – Auswahl des Nutzers steht aus; `elements.envato.com` selbst ist per Cloudflare gegen Abruf geschützt (nicht umgehen).
- **Higgsfield:** Der Nutzer hat ein Konto (Credits reichlich, ein Bild 0,75). Zehn Stilproben in `ausgabe/konzepte/stile/`; der Nutzer bevorzugt Nr. 10 (Blaupause/Kreide). Verwendet werden nur die Porträts und das Paar in `bilder/` (seit F5c neu in anderer Pose, keine Nachzeichnung mehr, siehe `quellen/QUELLEN.md`); die räumlichen Einblendungen bleiben das Modell aus den Kartendaten. Fotos lädt Higgsfield selbst über `media_import_url` mit direkter `upload.wikimedia.org`-Adresse (von hier aus drosselt Wikimedia). Bild-Host `d8j0ntlcm91z4.cloudfront.net` ist freigegeben.
- **Zwischenbilder, Konzepte:** `ausgabe/konzepte/` (Fotokarte, Foto im Vollbild, Schnitt in die Menge, schräge 3D-Ansicht aus `ausgabe/code/konzept_schraeg.py`; dort sind die Haushöhen angenommen, nicht aus den Daten). Entscheidung des Nutzers steht aus.
- **Überarbeitung für mehr Zuschauerbindung (Cold Open, Kapitel 1 und 2):** jeder Satz hat ein Bildereignis. Neu im Baustein: harte Kameraschnitte (zwei Schlüsselbilder zur selben Zeit), Nahaufnahme je Attentäter, Wagen als längliche Form mit Fahrtrichtung, Untertitel wortweise hervorgehoben (`audio/woerter-fassung4.json`), Zähler mit sechs Punkten oben links (`counter`). Im Cold Open hält die Kolonne kurz vor dem ersten Mann, und bei „four empires“ erscheinen und erlöschen vier Namen. Kapitel 1: Tafeln „1908“ und „28 JUNE“, einzelne Polizisten (Lage frei gewählt, nur Andeutung) und ein Spalier aus leeren Ringen bei „No soldiers line the route“. Kapitel 2: Princips Tafel wechselt mit jedem Satz. Die vier Reichsnamen stehen nicht im Skript (allgemein bekannt: Österreich-Ungarn, Deutschland, Russland, Osmanisches Reich). Kapitel 3 bis 6 haben diese Überarbeitung noch nicht (außer den Wagen in Kapitel 3 und 4 über `motorcade`: dort noch Punkte); sie folgt mit dem Schnitt auf die Aufnahme. Die erste vertonte Fassung liegt zum Vergleich in `ausgabe/vertont/` („erste-fassung“).
- Untertitel der Kapitel 3 bis 6 sind Platzhalter (156 Wörter je Minute). Für die Sprachaufnahme in jeder Szene `CAPTION_TIMES = [(Start, Ende), …]` eintragen; alle Bildereignisse hängen an diesen Zeiten (Abschnitt „Zeitplan“ jeder Datei).
- Jede Szene besteht die automatische Prüfung (`check`: Texte im Bild, überdecken weder Punkte noch einander). In Echtzeit angesehen wurde noch keine.
- Nicht aus den Quellen, sondern Darstellung: die Zuschauerpunkte am Straßenrand; drei Wagen auf der Rückfahrt (die drei, die in Kapitel 3 am Rathaus ankommen); die Abfahrt des Wagens über die Lateinerbrücke zum Konak (allgemein bekannt, aber weder im Skript noch im Lageplan; in den Faktencheck aufnehmen); die Uhr mit Vorsatz („AFTER 10:00“, „ABOUT 10:20“, „ABOUT 10:45“, „BEFORE 11:00“, „BY 11:30“), weil die Quellen keine Minuten hergeben; der Name „Schiller's Delicatessen“ (aus dem Lageplan).
- Widerspruch in den Vorgaben: Oben steht, die Namen der Attentäter stünden nur im Bild. `SKRIPT.md` nennt Princip und Grabež aber im Sprechertext. Die Untertitel folgen dem Skript wörtlich.

## Arbeitsweise

- Vor jedem vollen Rendern Standbilder an den vollsten Momenten erzeugen und ansehen.
- Eine Datei pro Szene, 1920×1080, 30 Bilder pro Sekunde, gleiche Encoder-Einstellungen; am Ende ohne Neukodierung zusammenfügen.
- `python3 code/render_real.py data/sarajevo-osm.txt bild.jpg` erzeugt das Referenzbild (benötigt Pillow, numpy und die Schrift Inter; der Schriftpfad steht oben in der Datei).
- `code/render.py` und `code/styles.py` zeichnen eine erfundene Stadt. Sie dienen nur als Vorlage für Zeitplan, Kamerafahrt und Untertitel.

## Musikproben (Stand 6.12.2026 abends)
- Nutzer hat neun Envato-Stücke als Zips in Google Drive gelegt (Ordner-ID `1DKZgJCBjKlbbY_GprlJZ6rcoEuwqj7Zk`); Download per
  `curl -L 'https://drive.usercontent.google.com/download?id=<ID>&export=download&confirm=t'` (Hosts in der Umgebung erlaubt).
  Der Drive-Connector selbst taugt nur zum Auflisten (liefert Inhalte als Base64 in den Kontext). Musik liegt nicht im Repo.
- Hörproben nur Ton mit `ausgabe/code/musikprobe.py` (Musik -33 LUFS, Stimme -14,3 LUFS; Abschnitt 3+4 mit -31), als Seite
  mit eigenen mp3-Dateien: https://claude.ai/artifact/EPCDAfuMYYotFnREnNRUcf
- Zur Wahl: 1A Intimate Documentary Piano, 1B Dark Documentary Underscore, 1C Suspenses Sci-Fi Documentary; 2A Tension
  Investigation, 2B Suspense Pulse Ambient; 3 Countdown Suspense Pulse (Versatz 30,5 s, Höhepunkt auf dem ersten Schuss
  536,67 s, harter Schnitt); 4 Slow Sad Ominous Cinematic Piano ab 542 s; 5A Epic Strings Trailer (ab 675,5 s), 5B Dramatic Tension.
- Erst nach der Entscheidung des Nutzers in den Film mischen.

## Musik eingebaut (6.12.2026)
- Wahl des Nutzers: 1C, 2B, 3+4, 5B; alles leiser, Abschnitt 5 früher. Fassung `ausgabe/vertont/f5c-komplett-musik.mp4`
  (Bild aus `f5c-komplett.mp4` kopiert, Ton neu). Befehl:
  `python3 ausgabe/code/musikprobe.py $S/sfx_neu.wav $S/ton_musik.wav 0 831.3 scifi.mp3:0.5:291:0:-37:2:4 pulse.mp3:288:469.5:0:-37:3:4
  countdown.wav:467.2:536.67:30.5:-35:3:0 slowsad.mp3:542:656:0:-35:2.5:6 dramatic.mp3:652:831.3:5:-37:3:5`, dann
  `ffmpeg -i f5c-komplett.mp4 -i ton_musik.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k`.
- Die Envato-Musikdateien liegen NICHT im Repo (Repo ist öffentlich, Weitergabe der Rohdateien nicht erlaubt); bei Bedarf neu aus Drive laden.
- 14 Epidemic-Töne für diese Fassung neu heruntergeladen.
- Musik am 6.12. nochmals 3 dB leiser: jetzt -40 LUFS (Abschnitte 1, 2, 5) und -38 (3, 4).
- Einsatz Abschnitt 5 auf Wunsch zurück wie in der Probe: slowsad 542–659,8 (aus 4 s), dramatic ab 659,8 ohne Versatz, dazu weitere 3 dB leiser (-43 LUFS).
- Fehler behoben: Ton 10G (shimmer bei 0,12 s) wurde vom Filter `0.3 <= t` in `sfx.py` verworfen und fehlte in allen Fassungen
  bis dahin. Jetzt in `f5c-komplett-musik.mp4` enthalten (Töne dafür erneut heruntergeladen). `f5c-komplett.mp4` (ohne Musik)
  hat ihn weiterhin NICHT. Lehre: nach jedem Einbau das Ereignis in der Liste (`sfx.py OUT.wav liste`) und im Pegel prüfen.

## Schluss gekürzt und 4K (7.12.2026)
- **Ausblick entfällt:** Der Film endet nach „The one nobody cancelled." (818,76 s). `s07`: `LENGTH = 163.50`, `FADE_OUT = 1.6`
  (Abblende), `T_NEXT = 1e9`; Stimme mit `STIMME_ENDE=819.4` in `musikprobe.py` ausgeblendet, Musik klingt bis 823,3 s aus.
  Film jetzt 823,3 s (24 699 Bilder). Untertitel ohne Ausblick: `ausgabe/vertont/sarajevo-1914-final.srt`.
- **4K nativ:** `SCALE=2` lädt die Zwischenschicht `ausgabe/code/gross.py` (Pillow-Hüllen, alle Maße ×2); die Szenen rechnen
  weiter in 1920×1080. Weitere Schalter: `CRF`, `PRESET`, `OUTDIR` (relativ zum Projektordner), `WORKERS`.
  Aufruf: `SCALE=2 CRF=15 PRESET=medium WORKERS=4 OUTDIR=… python3 ausgabe/code/sXX.py video`.
  Geprüft an 108 Bildpaaren gegen 1080p. Tempo rund 2,5 Bilder/s mit 4 Prozessen.
  **Speicher:** `s07` braucht 7,4 GB je Karte und bricht mit 4 und mit 2 Prozessen ab (16 GB) auch mit `WORKERS=1` (Spitze um Bild 2950) → `WORKERS=0` rendert im selben Prozess (nur eine Kartenkopie); `FIRST=n` beginnt bei Bild n (an einem Schlüsselbild der abgebrochenen Datei ansetzen, Teile ohne Neukodierung verketten).
  Nach jedem Rendern die Bildzahl mit ffprobe prüfen (ein Abbruch liefert trotzdem eine abspielbare, zu kurze Datei).
- **Zwei Fassungen** in `ausgabe/4k/` (nicht im Repo, je rund 0,9 GB): `sarajevo-1914-4k.mp4` (Musik −40/−40/−38/−38/−43 LUFS)
  und `sarajevo-1914-4k-musik-leiser.mp4` (jeder Abschnitt 5 dB leiser). Gleiches Bild, nur der Ton unterscheidet sich.
- **Zuschauerpunkte am Fluss:** standen im Wasser. Jetzt nur noch, wo zwischen Fahrbahn und Flussrand mindestens 3,2 m bleiben,
  als eine Reihe am Ufer (`World.river_gap`). Nur in den 4K-Fassungen und im neu gerenderten Kapitel 7 (1080p) enthalten.
- Vast.ai wurde nicht benutzt (kein Zugang von hier, reine CPU-Arbeit); gerendert wurde in dieser Sitzung.

## Überarbeitung nach Rückmeldung vom 12.12.2026
- Rückmeldung im Wortlaut: `quellen/rueckmeldung-2026-12-12.md`. Der Nutzer bevorzugt die Fassung mit leiserer Musik
  (−45/−45/−43/−43/−48 LUFS).
- **Textregel (gilt für alle künftigen Szenen):** Der Zuschauer soll schauen, nicht lesen. Im Bild bleiben nur: Uhr/Datum
  oben rechts, Namen von Personen, Orten und Ländern, Zahlen, der Zünder-Zähler, gezielte Kurzlabels. Nichts, was der
  Sprecher ohnehin sagt; keine Hinweise wie „Model · … assumed“ oder „AI illustration“ (stehen in
  `quellen/videobeschreibung-hinweise.md` für die YouTube-Beschreibung); Lupen ohne Titel.
- Technik: `nix()` in `sarajevo.py` als Platzhalter für gestrichene Tafeln; Kartennachweise nur 4,5 s beim ersten
  Erscheinen (`CREDIT_SECONDS`), OSM-Nachweis nur im Cold Open (`CREDIT_OSM`); `inset()` zeichnet keine Notiz mehr,
  leerer Titel = keine Fußzeile.
- Bildfehler behoben: Köpfe im Wagen flackerten beim Kreisen (feste Zeichenreihenfolge in `car`), Zuschauer sprangen
  voreinander (Mindestabstand 0,55 m), getroffener Wagen hüpft und dreht sich bei der Explosion (`wreck`), Kolonne rollt
  am Rathaus aus und bleibt stehen (kein Rücksprung zwischen `s03` und `s04`), `s05` beginnt mit der Schlussansicht von
  `s04` und zoomt hinaus, die „5“ steht in `s06` exakt wie am Ende von `s05`, stärkere Schlussfahrt in `s07`.
- Ton: `tafeln.tsv` neu erzeugt (gestrichene Tafeln haben keinen Ton mehr), `kamera.tsv` um die neue Fahrt in `s05` ergänzt.
- Nicht umgesetzt (Entscheidung des Nutzers offen): echte Fotos statt KI-Bilder, stärkere Schuss-/Explosionseffekte,
  Bass-Akzente und Musikschnitt am Ende, Zoom-Übergänge zur Europakarte, Radumdrehung und Gehbewegung der Figuren.

## Zweite Runde am 12.12.2026 (nach der 1080p-Prüffassung)
- **4:58:** Zuschauer standen in Baulücken tiefer als die Nachbarfassaden und wirkten wie „im Haus“. `modell.py`: Baulinie je
  Straßenabschnitt (`_line`), niemand steht tiefer als die nächste Fassade im Umkreis von rund 14 m.
- **Nr. 5 in Kapitel 5:** wartet in der Menge an der Ecke (`HIDE`, derselbe Platz wie am Ende von Kapitel 4; `PRINCIP_CORNER`
  jetzt x 2376,5), geht erst bei „Now zoom in“ zum Wagen (`T_WALK`), tritt bei „steps up“ einen halben Meter vor und hebt zu
  den Schüssen den Arm (`aim`, sechstes Feld im `men`-Eintrag von `modell.py`). Der Weg ist Darstellung auf Wunsch des
  Nutzers, keine Quelle; der Lageplan zeigt nur den Standort beim Schuss.
- **10:58:** `s06` blendet am Schluss neue Route, vordere Wagen und Linienbeschriftungen aus; `s07` zeichnet Nr. 5 und den
  Wagen in den ersten 30 s genau wie am Ende von `s06` (`P_END`).
- Der Nutzer wollte danach direkt die 4K-Fassung, ohne weitere 1080p-Prüfung.
- **Rendern künftig über Vast.ai** (Wunsch des Nutzers, 12.12.2026): Ablauf in `../LEITFADEN-neues-video.md` Abschnitt 5 und 8,
  Skripte in `../ballonflucht-1979/werkzeug/vast-*.sh` (für Sarajevo anpassen: CPU-Renderer, `SCALE=2`, `s07` mit `WORKERS=0`).
  Braucht eine Umgebung, die `console.vast.ai` freigibt, und den Vast-Schlüssel als Network secret. Am 12.12. wurde 4K noch
  einmal hier gerendert: Der Container wird neu gestartet, sobald kein überwachter Auftrag mehr läuft (Rendern nur als
  Hintergrundauftrag der Sitzung starten, nicht mit `setsid`), und zwei 4K-Szenen gleichzeitig sprengen den Speicher.
- **Fertig am 12.12.2026:** `ausgabe/4k/sarajevo-1914-4k-v2.mp4` (3840×2160, 24 699 Bilder, 823,3 s, Musik leiser; nicht im Repo,
  0,95 GB), dem Nutzer in drei Stücken geliefert (Upload-Grenze 400 MiB je Datei). 1080p-Prüffassung davor ohne die zweite Runde.

## Dritte Runde am 13.12.2026 und Rendern über Vast.ai
- Rückmeldung: Musik überall 2 dB leiser (jetzt −47/−47/−45/−45/−50 LUFS, Geräusche unverändert); 3:28 Zuschauer zu dicht
  an Nr. 3 (`mpos` in `modell.py`: niemand näher als 0,95 m an einem nummerierten Mann); 4:58 Zuschauer vor statt hinter dem
  Haus (`behind` in `render`: Figuren hinter einem Gebäude werden von dessen Wand verdeckt); 8:57 Schütze hatte drei Arme
  (der zielende Arm ersetzt jetzt den hängenden, `noarm` in `figure`). Sitzplan 8:19 bleibt: hinten drei (Erzherzog, Sophie,
  Potiorek auf dem Klappsitz). Offen als Angebot: Potiorek als fünfte Figur im 3D-Wagen.
- **Gerendert nur über Vast.ai** (Vorgabe des Nutzers): `werkzeug/vast-lauf.sh` (CPU, Szenen in Stücken über `FIRST`/`LAST`,
  jedes Stück wird einzeln auf einen Ergebnis-Zweig geschoben), `vast-miete.sh`, `vast-protokoll.sh`, `vast-schluessel.py`.
  Lauf A: 30 Prozesse, Stücke zu 450 Bildern, acht Szenen in 2139 s. **`s07` scheitert dort am Speicher** (rc 137; rund
  7,4 GB je Prozess und die Instanz hat weniger RAM als der Host meldet) → eigener Lauf B nur für `s07` auf einer Maschine
  mit 258 GB, 20 Prozesse, Stücke zu 250 Bildern, 1119 s. Kosten zusammen rund 0,35 $. Künftig gleich so aufteilen.
- Zusammenfügen: Stücke in Namensreihenfolge (`LC_ALL=C sort`) mit `ffmpeg -f concat -c copy`, Ton dazu. Ergebnis
  `ausgabe/4k/sarajevo-1914-4k-v3.mp4` (24 699 Bilder, 3840×2160, 823,3 s, 0,97 GB, nicht im Repo), in drei Stücken geliefert.
  Ergebnis-Zweige `vast-ergebnis-sarajevo` und `vast-ergebnis-sarajevo-k7` können gelöscht werden, wenn der Nutzer zustimmt.
