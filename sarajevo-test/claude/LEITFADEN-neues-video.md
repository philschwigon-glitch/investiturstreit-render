# Leitfaden für ein neues Video dieses Kanals

Für eine neue Claude-Code-Sitzung, die ein weiteres Erklärvideo im Stil von `sarajevo-1914` und `ballonflucht-1979` baut.
Zusammengefasst aus sechs Rückmelderunden zur Ballonflucht (Stand 8.12.2026). Zuerst diesen Leitfaden lesen, dann
`ballonflucht-1979/CLAUDE.md` (Technik und Merker im Detail) und `ballonflucht-1979/quellen/rueckmeldung-*.md` (Wortlaut des Nutzers).

## 1. Was der Nutzer will (in dieser Reihenfolge)

1. **Genauigkeit vor Effekt.** Nichts behaupten, was nicht belegt ist. Angenommenes steht klein im Bild (`o.note(...)`:
   „generic models“, „position assumed“, „today's map“). Abweichungen zwischen Sprechertext und Karte offen benennen und dem
   Nutzer zur Entscheidung vorlegen, nicht stillschweigend zurechtbiegen.
2. **Zeigen statt schreiben.** Text nur, wenn er etwas BENENNT, das man sonst nicht wüsste: Jahr/Datum, Ort, Zahl, Bauteilname,
   kurze Sachaussage über das Gezeigte. Nie Text, der den Sprechersatz nacherzählt. Aufzählungen werden Bilder im Takt.
3. **Aufs Wort.** Jede Einblendung sitzt auf dem Wort des Sprechers. Wortzeiten zuerst mit faster-whisper holen und als Kommentar
   in die Szene schreiben; Stille-Erkennung allein ist zu ungenau.
4. **Menschen zeigen.** Eingefrorene bzw. leicht bewegte Nahszenen (Wohnzimmer, Werkstatt, Auto, Lichtung) statt Symbolbühnen.
   Immer alle Beteiligten im Bild. Körperlogik: nichts durchdringt etwas, Menschen gehen (Schrittlänge passt zum Weg), Füße stehen
   auf dem Boden, Reifen auf der Straße, alles hat einen Bodenschatten.
5. **Die Welt ist ein Ganzes.** Keine Karteninsel im Leeren, kein Wald als Viereck, Linien (Grenzen, Zäune) enden nie im Bild.
   Fernkarten ohne Städtelichter; nur EINE leuchtende rote Linie für das Hauptmotiv, alles andere gestrichelt/anders getönt.
6. **Spannung inszenieren** (Schatten, Flucht, Blicke) als Szene oder Bild, nicht als Textzeile. Stille gezielt einsetzen.
7. **Saubere Übergänge.** Kein Aufploppen, kein Schwarz zwischen Szenen; Kamera fährt weiter, Match-Cut oder Überblendung aus dem
   letzten Bild der Vorszene. Lange Flüge in mehrere Einstellungen gliedern.
8. **Kein Flimmern.** Keine deckungsgleichen Flächen, dünne Linien in der Ferne ausblenden, Muster periodisch kacheln.
9. Hervorheben durch Aufleuchten am Modell statt Text mit Strich. Wiederkehrender Zeitstrahl in einheitlicher Lage (`zeit.py`).

Arbeitsweise mit dem Nutzer: Deutsch, direkt und ungeschönt; kurze Zwischenstände; selbstständig durcharbeiten, nicht auf
Rückmeldung warten. Zu jeder Lieferung eine ehrliche Liste: geändert / angenommen / Schwächen / nur an Standbildern geprüft
(Video ist in der Sitzung nicht in Echtzeit sichtbar, Ton nicht hörbar – das immer dazusagen).

## 2. Feste Grenzen

- Das Repository ist öffentlich: keine privaten Angaben, keine Schlüssel, keine Modellkennung in Commits außer dem Anhang.
- Nur auf dem vom Nutzer genannten Branch arbeiten, nach jedem Schritt committen und pushen, kein Pull Request ohne Auftrag.
- Neue gezeichnete Bilder (Higgsfield) kosten Credits: nur nach Freigabe. Keine Porträts realer, vor allem lebender Personen;
  Figuren ohne Porträtähnlichkeit. Keine Anachronismen in Bildern.
- Musik und Geräusche: erst Auswahl vorlegen, der Nutzer entscheidet. Envato-Konnektor kann nur suchen; Lizenz und Download macht
  der Nutzer. Ton kommt ganz am Schluss.
- Sprechertext wird nicht gekürzt und nicht neu eingesprochen, außer der Nutzer sagt es ausdrücklich.
- Lizenzen der Kartendaten prüfen (historical-basemaps ist GPL-3.0; OSM und Natural Earth nennen).

## 3. Technik, die sich bewährt hat

- Renderer `ballonflucht-1979/code/drei.py`: moderngl ohne Fenster (EGL), Tiefenpuffer, MSAA, Bloom, Pillow-Schriftebene, die an
  3D-Punkten hängt. Lokal Software-Renderer (rund 0,4 s je 1080p-Bild), auf gemieteter NVIDIA-Karte nativ viel schneller.
  NVIDIA nie mit Mesa-Vorgaben starten (Absturz).
- Eine Datei je Szene (`cXX_name.py`) mit `A0, A1` = Sekunden der Aufnahme; Aufruf `still OUT t | sheet OUT t1 t2 … | video`.
  Zeiten im Code immer als Aufnahmezeit `ta` denken. Stumme Bildpausen zentral in `schnitt.py` (`PAUSEN`), Szenen rechnen mit
  `SN.dauer` / `SN.zeit`; `werkzeug/schnittfassung.py` baut daraus das Prüfvideo mit Ton.
- Baukasten wiederverwenden statt neu schreiben: `welt.py` (Gelände aus Höhendaten, OSM), `umland.py` (weites Gelände, Straßennetz,
  `Fahrt` mit Auto auf der Straße), `innen.py` (Zimmer, Möbel, Figuren mit Haltung, Auto, Bodenschatten), `orte.py` (Kulissen),
  `modelle.py`, `zeit.py` (Zeitstrahl). Gemeinsames Verhalten (Auto, Schatten, Licht) gehört in den Baukasten, nicht in Szenen.
- Datenquellen: Höhen von AWS/Mapzen Terrain Tiles, OSM über `api.openstreetmap.org` (overpass wird zurückgesetzt), Natural Earth.
  Neutraler User-Agent, nichts Privates an externe Dienste.
- Bilder: `Overlay.picture(name, t, t0, t1, …)`, einheitlicher Stil (helle Kreide-/Stichzeichnung auf dunklem Marineblau, eine
  Akzentfarbe Bernstein), klein und am Ort, nie zu lange.

## 4. Ablauf, der Zeit spart

1. Aufnahme transkribieren (Wortzeiten), Szenen schneiden, je Szene Stichpunkte: was wird GEZEIGT, auf welches Wort.
2. Fakten und Zahlen gegen Quellen prüfen, Quellen in `quellen/` ablegen, Unstimmigkeiten sofort melden.
3. Zuerst den entscheidenden Anfang (erste 60–90 s) bis zur Abnahme bauen, dann den Stil auf den Rest übertragen.
4. Je Szene Bildbögen (`sheet`) rendern und selbst kritisch ansehen, bevor irgendetwas geliefert wird.
5. Parallel arbeiten: je Szenengruppe ein Helfer mit eigenem Auftrag (Regeln aus Abschnitt 1, Punkteliste, „nur deine Dateien
   anfassen, gemeinsame Module nicht“). Achtung: alle Helfer teilen sich Arbeitsspeicher und Kerne; große ffmpeg-Graphen stückeln.
6. Prüfvideos in 720p mit Ton, ohne Zeitanzeige; in zwei Teilen, wenn das Video lang ist.
7. Rückmeldungen wörtlich in `quellen/rueckmeldung-N.md` ablegen, Regeln daraus in `CLAUDE.md` nachtragen. Was der Nutzer lobt,
   ausdrücklich als „bleibt so“ festhalten.
8. 4K erst ganz am Ende (`SCALE=2`), Ton danach.

## 5. Rendern auf Vast.ai (ohne Fernzugang)

- Die Sitzung braucht eine eigene Cloud-Umgebung, die `console.vast.ai` erlaubt, und den Vast-API-Schlüssel als Network secret
  (trägt der Nutzer ein). SSH oder Tunnel zur Mietmaschine sind nicht zulässig und wurden abgelehnt – nicht umgehen.
- Ablauf: Maschine per API mieten (Image `ubuntu:24.04`, `runtype: args`), Startauftrag ist ein einzeiliger Abruf eines Skripts
  aus einem festen Commit (`werkzeug/vast-lauf.sh`), Protokoll über `request_logs` lesen, am Ende die Instanz beenden.
- Rückweg: Die Maschine pusht fertige Dateien per Deploy-Key auf einen Ergebnis-Branch. Der private Schlüsselkern liegt nur als
  Vast-Kontovariable (`RENDER_DEPLOY_SEED`, höchstens 256 Zeichen), die Maschine baut daraus die Schlüsseldatei
  (`werkzeug/vast-schluessel.py`). Der Deploy-Key gilt je Repository: für ein neues Repository einen neuen eintragen lassen.
- Fallen: Startskripte als echte Dateien im Repo (mit `bash -n` prüfen), nie als Heredoc im Auftrag; Protokollzeilen werden auf
  500 Zeichen gekürzt; GitHub nimmt keine Dateien über 100 MB; fremde Instanzen im Konto des Nutzers nie anfassen.
- Budget des Nutzers: rund 10 € Guthaben. Maschinen mit vielen Kernen wählen – die Python-Seite bremst, nicht die Grafikkarte.

## 6. Fehler, die wir schon gemacht haben

- Text, der nur den Sprecher wiederholt; Listen als Text statt als Bilder.
- Schwebende Autos, gleitende Figuren, Fußspuren neben den Füßen, Figur durch den Zaun: Körperlogik vor der Lieferung prüfen.
- Karteninseln, Zäune mit sichtbarem Ende, Wald als Rechteck.
- Mehrere rote Linien, sodass die Grenze nicht mehr das Hauptmotiv ist.
- Zu lange Einstellungen auf einem Motiv (30 s Flug über Plattenbauten, 40 s Schreibtisch): gliedern und gegenschneiden.
- Helle Textzeilen über hellen Flächen; Schrift, durch die Lichtkegel schneiden – dunkle Platte darunter.
- Zahlen aus dem Gedächtnis: immer gegen eine Quelle prüfen und im Bild die Quelle nennen.
- Polling ohne Ende bei einem klaren Fehler: Ursache benennen, anhalten, neu ansetzen.

## 7. Aus der letzten Rückmeldung (Runde 6, „finales Feedback“) – von Anfang an mitdenken

Wortlaut: `ballonflucht-1979/quellen/rueckmeldung-6.md`. Der Nutzer ordnet nach Priorität: 1 Schnitt/Rhythmus, 2 Ton, 3 Fakten,
danach 4–6 Politur (Körperlogik, Licht/Look, Grafik).

- **Rhythmus:** Keine Einstellung länger als etwa 8–10 s auf demselben Motiv; lange Passagen (Behörde, Stadtflug) mit den
  Hauptfiguren gegenschneiden. Der Höhepunkt bekommt Zeit: mehrere Einstellungen, danach 1–2 s Stille. Nach emotionalen Sätzen
  (Ankunft, Opferzahlen) eine kurze Bildpause ohne Sprecher. Am Ende 15–20 s ruhiges Schlussbild mit Platz für Endkarten.
- **Bogen schließen:** Schlussbild greift das Intro auf. Das Hauptmotiv ist ab dem ersten Bild zu sehen.
- **Laufende Anzeigen**, wo sie Spannung tragen (Flugzeit-Uhr, Höhe), gerafft und als gerafft gekennzeichnet.
- **Vergleiche zeigen:** Größen und Strecken als maßstäbliche Gegenstände nebeneinander (Tennisplätze, Gebäude, Erde/Mond),
  aufs Wort eingeblendet. Passt der Sprechertext nicht zur Karte, nicht den Maßstab verbiegen – dem Nutzer Varianten vorlegen.
- **Uhrzeiten und Zahlen** nur zeigen, wenn Sprecher oder Quelle sie tragen; sonst „≈“ und „times approximate“.
- **Körperlogik (wurde am häufigsten bemängelt):** Reifen auf der Straße, Bodenschatten unter allem, leichtes Federn; Schritte
  passend zum Weg, Fußspuren am Aufsetzpunkt; Hände greifen, was sie halten; nichts geht durch Zäune, Bäume oder Möbel.
- **Mikrobewegungen:** Figuren in Standszenen atmen, nicken, drehen den Kopf (kleine Ausschläge, eigene Phase je Figur);
  Körpersprache trägt die Stimmung (eng stehen, zusammensinken, aufhorchen).
- **Licht und Look:** warmes Licht von Lampe/Ofen/Brenner auf Gesichtern und Schultern, kühles Licht für Behörde und Zelle;
  Lichtkegel weich auslaufend statt harter Dreiecke; nichts ins Weiße überstrahlen. Leere Böden mit Gras, Steinen, Laub füllen.
- **Grafik:** gezeichnete Bilder und Papier (Zeitschrift) liegen IN der Szene und bekommen deren Licht, kein weißes Rechteck.
  Text immer auf dunkler Platte, wenn dahinter Helles liegt. Zeitstrahl überall in gleicher Lage und Größe, ohne „NOW“.
- **Was der Nutzer ausdrücklich gelobt hat** (als Maßstab): Querschnitt der Grenzanlage, Stoffprobe über Kerzen, Gefängnis mit
  Lichterband, Stromleitung mit Höhenangabe, Stille vor dem Brenner, Ballon hoch über der glühenden Grenze, Zeitstrahl, Panzer mit Datum.
