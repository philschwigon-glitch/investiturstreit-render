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

## Stand
- `c00_cold_open.py` (0:00–1:08): Fassung 2, `ausgabe/probe-cold-open.mp4`. Rueckmeldung des Nutzers eingebaut: Figuren feiner,
  Gruppen leuchten auf statt Strich-Texten (`glow=` in `Renderer.draw`), Stoffgruppen leuchten an der Huelle, Grenzpunkt folgt der
  Ueberhoehung (`self.zs`), Weg „Germany to Germany“ (gestrichelt, gerade nach Sueden, kein Landeort) vor dem Herauszoomen.
  Linien haben keine Modellmatrix: Hoehe des Startplatzes in die Punkte einrechnen (Waescheleine und Seile fehlten in Fassung 1).
- `c04_grenze.py` (4:36–5:47, Grenze im Querschnitt): Rohfassung an den Nutzer geschickt (`ausgabe/probe-grenze.mp4`),
  Rueckmeldung steht aus; Schwaechen: Elemente klein, Schlussbild schwach, Posten schauen weg.
- Wunsch des Nutzers allgemein: Hervorheben durch Aufleuchten am Modell ist „hochwertiger“ als Text mit Strich; Striche nur bei
  Einzelteilen (Stahlplatte, Waescheleine). Mehr Kamerafahrten/Umkreisungen und Modelle als bei Sarajevo.
- Geprueft: Startplatz liegt in einer Lichtung, Grenze 8,9 km suedlich, Landeplatz 17,8 km entfernt (passt zu „10 km“ und „18 km“).
- Offen: West-Berlin als eigene Flaeche (jetzt ganz Berlin grau), Amt Neuhaus, Wald ausserhalb des Startgebiets,
  Lizenz historical-basemaps (GPL-3.0) klaeren oder ersetzen, 180-Meter-Zeile („by the family's account“), keine KI-Portraets
  lebender Personen.
