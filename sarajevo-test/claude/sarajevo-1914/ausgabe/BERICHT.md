# Bericht: Cold Open

- **Technik:** Python (Pillow, numpy) + ffmpeg/libx264 (CRF 16). Die Karte wird einmal groß gerastert (8688×4229 px) und je Bild mit Lanczos subpixelgenau auf den Kameraausschnitt gerechnet; Punkte 4-fach überabgetastet. Quelle: `code/cold_open.py`.
- **Erneut erzeugen** (im Ordner `sarajevo-1914`): `python3 ausgabe/code/cold_open.py video data/sarajevo-osm.txt ausgabe/cold-open.mp4`; davor `check …` (Prüfung) und `stills … ausgabe name=sekunde`.
- **Ergebnis:** 1920×1080, 30 B/s, H.264, ohne Tonspur, 51,7 s (1551 Bilder), 29 MB.
- **Daten:** ausschließlich `data/sarajevo-osm.txt`. Uferstraße = alle Wege „Obala Kulina bana“ (x 811 bis 2880). Standorte aus `render_real.py` (`men`), Farben nach Look A2, Erzherzog im dritten Wagen.
- **Abweichung Länge/Tempo:** 51,7 s statt 45–50 s. 124 Wörter ergäben bei exakt 150 W/min plus Pausen rund 54 s; gewählt 156 W/min, 0,4 s Pause zwischen Absätzen. Platzhalter bis zur Sprachaufnahme.
- **Abweichung Anfang:** Aufblende auf die dunkle Stadt, dann leuchtet die Straße von West nach Ost auf (0,9–4,6 s), wie in der Aufgabe; das Skript will die Linie schon im ersten Bild.
- **Zusätze, nicht verlangt:** kurzes Pulsieren der sechs Punkte bei „Not for the six men“ und des Wagens bei „Not for the man in the car“; Gotteshäuser etwas heller wie im Referenzbild.
- **Weggelassen:** Beschriftungen „APPEL QUAY“/„Miljacka“, Titelkarte, Tramgleise. Kein Pfeil, keine Ecke, keine Brücke hervorgehoben oder beschriftet; Punkt 5 sieht aus wie die anderen.
- **Geändert nach PLAN.md (C, D, G):** nahe Einstellung jetzt 960→880 m Bildbreite statt 790→695 m; Mittellinie als Mitte aller Fahrspuren, Kolonne fährt nach Bogenlänge in Metern; automatische Prüfung (`check`: Texte im Bild, überdecken weder Punkte noch Uhr noch einander; 517 Bilder, 0 Verstöße); alle Zeitpunkte im Abschnitt „Zeitplan“, `CAPTION_TIMES` für die Aufnahme. E und H waren schon erfüllt.
- **Befund zu C:** In dieser Datei ist die Uferstraße einspurig; das Zwei-Spuren-Problem tritt hier nicht auf, der Code fängt es trotzdem ab.
- **Schwäche Totale:** Punkte 1–3 liegen rund 20 m auseinander und überlappen dort; die Ziffern werden ausgeblendet. Die Totale ist nur wegen der Vorgabe „fährt nach oben hinaus“ drin (PLAN.md G).
- **Schwäche Karte:** heutige Bebauung, nicht gegen 1914 abgeglichen; Standorte ungeprüft (±20 m). Die Leuchtlinie endet im Westen dort, wo der Straßenname in OSM endet.
- **Nicht geprüft:** Das Video wurde nur an Einzelbildern kontrolliert, nicht in Echtzeit abgespielt. Die automatische Prüfung erfasst Texte und Punkte, nicht den Schein der Straße.
- **Renderzeit:** 94 s gesamt auf 4 Kernen (Karte 4 s, 1551 Bilder parallel), Prüfung rund 35 s, Standbild rund 1 s.
