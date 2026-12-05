# Bericht: Cold Open

- **Technik:** Python (Pillow, numpy) + ffmpeg/libx264 (CRF 16). Die Karte wird einmal groß gerastert (8688×4229 px) und je Bild mit Lanczos subpixelgenau auf den Kameraausschnitt gerechnet; Punkte werden 4-fach überabgetastet gezeichnet. Quelle: `code/cold_open.py`.
- **Erneut erzeugen** (im Ordner `sarajevo-1914`): `python3 ausgabe/code/cold_open.py video data/sarajevo-osm.txt ausgabe/cold-open.mp4`; Standbilder mit `stills … ausgabe name=sekunde`.
- **Ergebnis:** 1920×1080, 30 B/s, H.264, ohne Tonspur, 51,7 s (1551 Bilder), 30 MB.
- **Daten:** ausschließlich `data/sarajevo-osm.txt`. Uferstraße = alle Wege „Obala Kulina bana“ (x 811 bis 2880). Standorte und Wagenabstand aus `render_real.py` (`men`), Farben nach Look A2.
- **Abweichung Länge/Tempo:** 51,7 s statt 45–50 s. Der Text hat 124 Wörter; bei exakt 150 W/min plus Pausen wären es rund 54 s. Gewählt: 156 W/min, 0,4 s Pause zwischen Absätzen.
- **Abweichung Anfang:** Das Bild blendet aus Schwarz auf die dunkle Stadt, die Straße leuchtet dann von West nach Ost auf (0,9–4,6 s). Das Skript will die Linie schon im ersten Bild, die Aufgabe ein Aufleuchten; ich bin der Aufgabe gefolgt.
- **Zusätze, nicht verlangt:** kurzes Pulsieren der sechs Punkte bei „Not for the six men“ und des Wagens bei „Not for the man in the car“ (aus dem Entwurf `render.py` übernommen). Gotteshäuser etwas heller wie im Referenzbild.
- **Weggelassen:** Beschriftungen „APPEL QUAY“/„Miljacka“ (kommen laut Entwurf erst in Kapitel 1), Titelkarte, Tramgleise. Kein Pfeil, keine Ecke, keine Brücke hervorgehoben oder beschriftet.
- **Schwäche Totale:** Punkte 1–3 liegen rund 20 m auseinander und überlappen in der Totale; die Ziffern sind dort nur noch etwa 8 px groß.
- **Schwäche Karte:** heutige Bebauung, nicht gegen 1914 abgeglichen; Standorte ungeprüft (±20 m). Die Leuchtlinie endet im Westen dort, wo der Straßenname in OSM endet.
- **Schwäche Kolonne:** fährt entlang einer x-interpolierten Mittellinie (kleine Knicke an Stützpunkten), rollt nach der Einfahrt nur im Schritttempo weiter und erreicht Punkt 1 nicht.
- **Nicht geprüft:** Das Video wurde nur an Einzelbildern kontrolliert, nicht in Echtzeit auf einem Bildschirm abgespielt.
- **Renderzeit:** 84 s gesamt auf 4 Kernen (Karte 4 s, 1551 Bilder parallel), Standbild rund 1 s.
