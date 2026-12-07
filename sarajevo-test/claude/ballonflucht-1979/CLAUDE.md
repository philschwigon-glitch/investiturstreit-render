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
- `c05_alltag.py` 346,6–445,9: Wohnsiedlung bei Nacht (Sinnbild), Fenster = Menschen, rote Fenster = Zutraeger (Anteil nur
  Sinnbild), Zeitachse 1961–1979–1989, Kinder hinter dem Zaun.
- `c06_poessneck.py` 445,9–529,6: Zoom nach Poessneck (OSM heute), Grenze 32,4 km Luftlinie suedlich („about 35 km“),
  danach Buehne mit den acht Figuren (Namen nur der im Text genannten Personen).
- `c07_hoch.py` 529,6–590,8: Grenzmodell aus c04, Einzelner am Signalzaun, „UP“, Hubschrauber-Skizze, Zeitschrift (Ballonfest).
- `c08_rechnung.py` 590,8–640,4: Ballon als Plan (Modell auf 20 m verkleinert), drei Tennisplaetze, Poessneck→Gera
  (40 km Luftlinie, Text „50 km“ = Strasse), Stoffbahn 850 m.
- Naechster Abschnitt ab 640,6: Naehen, erster Versuch im Wald (30 km suedlich), Steinbruch, Stoff zu durchlaessig,
  Neuanfang mit Taft aus Leipzig (160 km), Scheck mit Namen.

Daten/Quellen neu: `data/zonen.json` (Zonen aus Natural-Earth-Laendern; Baden-Wuerttemberg von Hand geteilt, „approximate“),
`data/berlin.json` (Sektoren aus LOR-Ortsteilen, Geoportal Berlin / tsb-opendata), `data/osm-poessneck.json`,
`quellen/transkript.srt` (Mitschrift mit Zeiten). Jahreszahlen der Zuzuege (Notaufnahmeverfahren) in `c01` aus dem
Gedaechtnis; die im Text genannten Werte (129.000, fast 200.000, 331.000, 2,7 Mio.) stimmen damit ueberein, die uebrigen
Saeulen sind noch gegen eine Quelle zu pruefen (Heidemeyer 1994 / Bundesministerium fuer gesamtdeutsche Fragen).

Merker:
- `mo.person(g, x, y, …)` schaut in Richtung (x, y) vom Ursprung; fuer freie Aufstellung `person(sub, 0.001, 0, …)` (Blick +x)
  und danach `mo._put(g, sub, x, y, 0, winkel)`.
- Linien haben keine Modellmatrix (Hoehe einrechnen). `Renderer.instances(mesh, inst)` setzt Exemplare je Bild neu
  (Lichtpunkte, Fenster). `draw(..., count=n)` zeichnet nur die ersten n Ecken (wachsende Waende, `welt.ribbon`).
- Ein Renderprozess nutzt die 4 Kerne fast aus; mehrere zugleich bremsen sich. 1080p: 0,15–0,4 s je Bild.
- Wunsch des Nutzers: Hervorheben durch Aufleuchten am Modell statt Text mit Strich; Striche nur bei Einzelteilen.
  Mehr Kamerafahrten/Umkreisungen und Modelle als bei Sarajevo. Nicht auf Rueckmeldung warten, weiterarbeiten.
- Offen: Amt Neuhaus, Lizenz historical-basemaps (GPL-3.0) klaeren oder ersetzen, 180-Meter-Zeile („by the family's
  account“), keine KI-Portraets lebender Personen, Musik/Geraeusche (erst Auswahl vorlegen), 4K-Schlussrender.
