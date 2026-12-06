# Quellen für den Abgleich mit 1914

Abgerufen am 5. Dezember 2026 von Wikimedia Commons. Alle drei Dateien sind dort als gemeinfrei ausgewiesen.

| Datei | Herkunft | Wofür brauchbar |
| --- | --- | --- |
| `Lageplan 1914 amtlich (Bogicevic 1954).jpg` | Commons „1914 Sarajevo assassination map.jpg“ (hier 3840 px, Original 4999 px). „Službeno rekonstruisana situacija prilikom prvog i drugog atentata 28 VI 1914“, Drž. arhiv NR BiH, Sarajevo, IV-15-2; Scan aus V. Bogićević, Sarajevski atentat, 1954. | Maßstäblicher Plan der Uferstraße zwischen Ćumurija- und Lateinerbrücke mit eingezeichneten Standorten, Maßen (Fahrbahn 11,25 m, Mast 33,50 m vor der Brücke), Blockkanten und dem Geschäft Schiller. |
| `Baedeker Sarajevo 1905 (1280px).jpg` | Commons „Sarajevo 1905.jpg“ (Original nur 1170 px), aus Baedeker, Austria-Hungary, 1905, Maßstab 1:23 500. | Nur für Blöcke, Brücken und Straßennamen. Für eine Prüfung einzelner Gebäude zu grob. |
| `Walnys Plan von Sarajevo 1912 (3840px).jpg` | Commons, „Walnys Plan von Sarajevo“, Neuauflage 1912, Maßstab 1:10 000 (hier 3840 px, Original 12 234 px). | Bebaute Flächen (rot) im Jahr 1912, rund 2 m je Pixel. Grundlage für `data/gebaeude-1912.txt` (Verfahren: `ausgabe/code/abgleich_walny.py`, eingepasst über vier Brücken, Restfehler 0,5 bis 2,8 m). Trägt Blöcke, keine einzelnen Häuser. |

Nur angesehen, nicht gespeichert (urheberrechtlich geschützt): Karte des National WWI Museum auf theworldwar.org, Seite „June 28, 1914“.

## Was der amtliche Plan zu den Standorten sagt

- Eingezeichnet: Čabrinović (am Mast, Flussseite), Čubrilović, Popović, Ilić, Princip beim Bombenwurf und beim Schuss, der Wagen beim Halt.
- Nur als Anmerkung: Mehmedbašić „links von der Kanzlei des Anwalts Dimović bei der Österreichisch-ungarischen Bank“, Grabež „zwischen Rathaus und Kaiserbrücke“.
- Umgerechnete Werte: `ausgabe/abgleich-1914/standorte-laut-plan.txt`, Verfahren: `ausgabe/code/abgleich_1914.py`.

## Bild und Küstenlinien (Cold Open, Aufnahme F5)

- `Postkarte Appel-Quai 28-06-1914 (Commons).jpg`: Wikimedia Commons, „Franz Ferdinand & Sophie in Sarajevo Streets.jpg“, Postkarte von 1914, Fotograf unbekannt, gemeinfrei. Die Karte trägt den Aufdruck „Letzte Aufnahme des Thronfolgerpaares einige Sekunden vor dem Attentate. 28./VI. 1914.“; sie zeigt also die Rückfahrt, nicht 10:00 Uhr. Im Video steht sie nur als Ortsbild („APPEL QUAY · 28 JUNE 1914“), der Aufdruck ist abgeschnitten, damit nichts vorweggenommen wird. Auflösung nur 997×652 px.
- `data/europa-kueste.txt`: Küstenlinien aus GSHHG (Wessel & Smith, LGPL), über das Python-Paket basemap ausgelesen. Im Bild steht „Coastlines: GSHHG“; gehört auch in die Videobeschreibung. Grenzen von 1914 sind nicht enthalten: Städte und „AUSTRIA-HUNGARY“ sind nur als Schrift gesetzt.

## Grenzen von 1914 und Totenzahlen (Cold Open, zweite Europa-Ansicht)

- `data/grenzen-1914.txt`: aus `world_1914.geojson` (Stufe „standard“) des GitHub-Projekts Chamchoon/historical-world-geojson, dort als CC BY 4.0 ausgewiesen und laut Projekt aus CShapes 2.0 (Schvitz u. a. 2022) und Natural Earth abgeleitet. Achtung: CShapes selbst steht unter CC BY-NC-SA (nicht kommerziell); vor der Monetarisierung klären oder Grenzen aus anderer Quelle nehmen. Stichprobe an 34 Orten (Triest, Kars, Edirne, Kischinau, Metz, Kattowitz, Kronstadt …) stimmt mit dem Stand Juni 1914 überein. Verworfen wegen Fehlern: aourednik/historical-basemaps `world_1914` (Triest in Italien, Kars osmanisch, Bessarabien rumänisch) und blackmad `europe-1914`.
- Totenzahlen: Wikipedia (en), „World War I casualties“, Tabelle nach den Grenzen von 1914, Spalte „Total deaths“ (Soldaten und Zivilisten, ohne Grippe-Pandemie), abgerufen am 5. Dezember 2026: Russland 2,84–3,39 Mio.; Osmanisches Reich 2,83–3,27 (einschließlich Völkermord an den Armeniern); Deutschland 2,20–2,80; Österreich-Ungarn 1,79–2,08; Frankreich 1,70–1,74; Italien 1,05–1,30; Vereinigtes Königreich 0,87–1,01; Serbien 0,75–1,25; Rumänien 0,58–0,67; alle Länder 15–22 Mio. Im Bild auf eine Nachkommastelle gerundet. Wikipedia ist keine Primärquelle, und die Gesamtzahl trägt dort selbst den Vermerk „failed verification“: in den Faktencheck aufnehmen. Der Sprecher sagt „some sixteen million“; das liegt in der Spanne.

- Umriss „BOSNIA“ in `data/grenzen-1914.txt`: heutige Staatsgrenze von Bosnien-Herzegowina (`world_2026` derselben Quelle), als Näherung für das Gebiet von 1878 bis 1918; im Bildmaßstab nicht zu unterscheiden, aber nicht aus einer Quelle von 1914.

## Noch offen

- Stadtplan 1913 im GeoPortOst (BV042770243) für die Prüfung einzelner Gebäude: Die Seite verlangt einen Bot-Schutz-Nachweis (Anubis); das wurde bewusst nicht umgangen. Bitte von Hand herunterladen und in `quellen/` legen.
- Walnys Plan in voller Auflösung (12 234 px): Commons liefert das Original hier nicht aus (Abrufgrenze). Ebenfalls von Hand herunterladen.
- Gordon Martel (OUPblog) als zweite Beschreibung der Standorte.

## Porträts und das Paar im Wagen (Zeichnungen nach Fotografien)

**Stand 6. Dezember 2026 (Fassung F5c):** Alle sechs Bilder wurden neu erzeugt (Higgsfield, GPT Image 2.6), diesmal bewusst **nicht als Nachzeichnung**: andere Kopfhaltung (Dreiviertelansicht), anderer Bildausschnitt, das Paar in einem Wagen von schräg vorn. Die unten genannten Fotografien dienten nur als Anhalt für die Ähnlichkeit. Im Video steht dazu „AI illustration · not a photograph“. Neu sind außerdem fünf Bilderbuch-Bilder zur Szene im Rathaus (`rathaus-1.png` bis `rathaus-5.png`): frei erfundene KI-Illustrationen der Szene, wie das Skript sie beschreibt, ohne Bildvorlage; Aussehen des Saals, des Bürgermeisters und der Kleidung sind nicht belegt. Rechtlich nicht geprüft; bei YouTube die Angabe zu künstlich erzeugtem Inhalt setzen.

Erste Fassung (ersetzt): Die Bilder in `bilder/` wurden am 5. Dezember 2026 bei Higgsfield (Modell GPT Image 2.6) aus gemeinfreien Fotografien von Wikimedia Commons nachgezeichnet (Kreidestrich auf Dunkelblau, Kleidung der Attentäter in Bernstein). Sie sind Zeichnungen einer KI nach dem Foto, keine Originale; im Video steht „drawn after a photograph“. Bei der Veröffentlichung auf YouTube die Angabe zu verändertem oder künstlich erzeugtem Inhalt prüfen.

| Datei | Vorlage auf Commons |
| --- | --- |
| `portraet-1-mehmedbasic.png` | `Muhamed Mehmedbašić, 1917.png` (Foto von 1917, drei Jahre nach dem Attentat, in Uniform) |
| `portraet-2-cubrilovic.png` | `Vaso Čubrilović.jpg` (Aufnahmedatum nicht geprüft) |
| `portraet-3-cabrinovic.png` | `Nedeljko Cabrinovic.jpg` (Aufnahmedatum nicht geprüft) |
| `portraet-4-popovic.png` | `Cvjetko Popović.jpg` (Aufnahmedatum nicht geprüft) |
| `portraet-5-princip.png` | `Gavrilo Princip, cell, headshot, bw (cropped).jpg` (in der Zelle, laut Wikipedia 4. Juli 1914) |
| `paar-im-wagen.png` | `Ferdinand d\`Este s manželkou a doprovodem v den atentátu v Sarajevu, 28. 6. 1914.jpg` |

Offen: Lizenzangabe und Aufnahmedatum jeder Vorlage auf der Commons-Seite nachsehen (von hier wegen der Abrufgrenze nicht möglich) und in die Videobeschreibung aufnehmen.

## Nachtrag 6. Dezember 2026 (zweite Rückmeldung zu F5c)

- Weitere KI-Bilder (Higgsfield, GPT Image 2.6; das Foto des Paares diente nur als Anhalt für Ähnlichkeit und Kleidung): `bilder/paar-im-wagen.png` (neu: vier Personen, Fahrer und Offizier vorn), `bilder/im-wagen-nach-den-schuessen.png` (erfundene Szene nach den Schüssen, ohne Blut; Haltung der Personen nicht belegt), `bilder/portraet-franz-ferdinand.png`, `bilder/wagen-am-kai.png` (ersetzt im Cold Open die Postkarte von 1914; die Postkarte liegt weiter in `quellen/`, wird aber nicht mehr gezeigt).
- Geräusche in `audio/geraeusche/`: Aufnahmen aus der Epidemic-Sound-Bibliothek, über das Higgsfield-Konto des Nutzers geladen, vom Nutzer aus je drei Vorschlägen gewählt: „Whoosh, Airy, Clean, Crisp“, „Pops, Wobble, Bloop“, „Crayon, Draw Straight Line“, „Vintage Car, Drive Past“, „Deep Rumble, Muffled, Short“, „Bomb, Small, Detonation 03“, „Person Dive In Water 02“, „Pistol, Gunshot, Exterior 03“, „Paper, Envelope, Slide“; zweite Runde: „Magic, Spell, Riser, Soft, Chimes, Airy“, „Whoosh, Deep, Crisp, Cinematic 01“, „Boom, Hit, Impact, Pulse Signal, Suspense“, „Pencil, Draw Line On Paper 01“, „Whoosh, Airy, Tonal, Bass“.

## Musik (Envato Elements, vom Nutzer lizenziert und heruntergeladen)
- 0:00–4:51 Suspenses Sci-Fi Documentary
- 4:48–7:49 Suspense Pulse Ambient – ReformeSound, https://elements.envato.com/suspense-pulse-ambient-5WJY34M
- 7:47–8:57 Countdown Suspense Pulse – Gorlindar, https://elements.envato.com/countdown-suspense-pulse-BNXMBMP
- 9:02–11:00 Slow Sad Ominous Cinematic Piano – FlossieWood, https://elements.envato.com/slow-sad-ominous-cinematic-piano-KDG5P9H
- 11:00–13:51 Dramatic Tension – StudioKolomna, https://elements.envato.com/dramatic-tension-UQB2N8G
