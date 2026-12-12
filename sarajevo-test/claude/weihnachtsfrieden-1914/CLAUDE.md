# Weihnachtsfrieden 1914 – Arbeitsstand

Viertes Video des Kanals, im Stil von `../kaiphas-neu` (Arbeitsweise: `../handbuch/HANDBUCH.md`). Aufnahme: `audio/Weihnachtsfrieden_1914_komplett.mp3`
(33:07 min, englisch). Branch `claude/sarajevo-1914-video-nxtfnk`, kein Pull Request. Plan für den ganzen Film: `quellen/drehbuch.md`.

## Stand 12.12.: Plan und erste Minute (IN ARBEIT, nur an Standbildern geprüft, Ton nie gehört)
- `code/prep.py holen|bauen ROH` -> `data/gelaende-front.npz` (Messines, ±9 km, 20 m), `data/gelaende-schwandorf.npz` (±4 km, 10 m), `data/europa-1914.json` (Grenzen 1914).
- `code/front.py`: Hauptmodell Front (Gelände, rote deutsche Linie, britische Linie gestrichelt, Ruinen, Wald) + aufgeschnittener Unterstand (`Front.bild`, `schreiber`, `soldat`).
- `code/ort.py`: Schwandorf 1914 (echtes Gelände, Stadtplan SCHEMATISCH), Markt, Anschlag, Bürger, Wenzel mit Zeitung.
- `code/gemein.py`: Baukasten aus Kaiphas (schild, tafel, lupe, fahrt …) + `Karte1914` (Europa mit Grenzen von 1914).
- `code/w01_brief.py`: Szene 0–76,2 s. Zeiten aus dem Ton gemessen (`quellen/wortzeiten-0-100s.json`, pocketsphinx; die Skriptzeiten passen hier auf ±0,3 s).
- Farben: Rot = Front/Feindbild/Befehl, Bernstein = Brief/Wenzel/Hervorhebung, Feldgrau = Deutsche, Khaki = Briten.
- Rendern: `werkzeug/vast-miete.sh ANGEBOT URL(vast-lauf.sh am festen Commit) '{"SZENEN":"w01_brief:76.2","TEILE":"8","ZIEL":"vast-weihnacht","CRF":"19"}' LABEL 30 600`.
- Offen: Skript als `quellen/transkript.srt` ablegen; Wortzeiten für den Rest messen; Unterstand ohne schlafenden Kameraden; Soldatenmütze grob;
  Schwandorf nach echtem Stadtplan (Kartendaten waren nicht abrufbar); Annahmen siehe `quellen/annahmen-modell.md`.
