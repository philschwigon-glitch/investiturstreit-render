# Testaufgabe: Cold Open animieren

Diese Aufgabe geht wortgleich an mehrere KI-Assistenten. Verglichen wird, wer sie am besten umsetzt.
Lies zuerst `CLAUDE.md` (Projektbeschreibung, Look, Datenformat, Standorte) und `SKRIPT.md`.

## Was zu bauen ist

Der Cold Open des Videos als fertige Animation: der Abschnitt „Cold Open“ aus `SKRIPT.md`, etwa 45 bis 50 Sekunden.

- **Format:** MP4 (H.264), 1920×1080, 30 Bilder pro Sekunde, ohne Ton.
- **Karte:** die echten Daten aus `data/sarajevo-osm.txt`, im Look „A2“ aus `CLAUDE.md`. Referenzbild: `referenz/Look A2 - echte Karte nah.jpg`.
- **Ablauf:** wie in den Regiehinweisen des Cold Open. Die Uferstraße leuchtet auf, die sechs Punkte erscheinen nacheinander, die Wagenkolonne fährt von Westen ins Bild.
- **Standorte:** die sechs Männer und die Kolonne nach `CLAUDE.md`.
- **Sprechertext:** als Untertitel eingeblendet, weil es noch keine Sprachaufnahme gibt. Tempo etwa 150 Wörter pro Minute, mit kurzen Pausen zwischen den Absätzen.
- **Kamera:** langsame, ruhige Bewegung. Am Satz „You can only see it from above“ fährt sie nach oben hinaus.
- **Feste Elemente:** Uhr „10:00“ oben rechts mit „SARAJEVO · 28 JUNE 1914“, unten klein „Map data © OpenStreetMap contributors“.

## Regeln

- **Nichts vorwegnehmen.** Kein Abbiegepfeil, keine hervorgehobene Straßenecke, keine Beschriftung der Lateinerbrücke.
- **Keine erfundenen Daten.** Straßen, Fluss, Brücken und Gebäude kommen aus der Datei. `code/render.py` und `code/styles.py` zeichnen eine erfundene Stadt und dienen nur als Vorlage für Zeitplan und Untertitel.
- **Technik frei wählbar.** Der vorhandene Python-Code darf weiterverwendet oder ersetzt werden.
- **Vor dem vollen Rendern** Standbilder an den vollsten Momenten erzeugen und prüfen.
- **Fehlt etwas** (Schrift Inter, ffmpeg, eine Bibliothek), dann installieren oder die nächstbeste Lösung nehmen und im Bericht nennen.

## Abgabe

Alles in den Ordner `ausgabe/`:

1. `cold-open.mp4`
2. Drei Standbilder als PNG: nach dem Aufleuchten der Straße, mit allen sechs Punkten und der Kolonne, und die Totale am Ende.
3. `BERICHT.md` mit höchstens 15 Zeilen: gewählte Technik, Abweichungen von der Vorgabe, bekannte Schwächen, Renderzeit.
4. Der vollständige Quellcode, mit dem sich das Video erneut erzeugen lässt.

## Woran das Ergebnis gemessen wird

- Erkennt man sofort eine Stadt von oben, und liegt der Blick auf der Straße und den Punkten?
- Stimmen Karte und Standorte mit den Daten überein?
- Ist die Bewegung ruhig und sauber, ohne Ruckeln, Flimmern oder abgeschnittene Texte?
- Passen die Untertitel zeitlich zum Bild?
- Hält sich das Ergebnis an die Regel, nichts vorwegzunehmen?
