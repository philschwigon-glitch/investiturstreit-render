# Weihnachtsfrieden 1914 · Testminute

## Produktion
Im Projektordner ausführen. Linux mit EGL, Mesa, Python 3, moderngl, Pillow, numpy, scipy, opencv-python und FFmpeg mit libx264. Die Schriften Inter und Playfair Display Bold liegen in dieser Umgebung unter /usr/share/fonts/truetype/artifacts. Bei anderen Installationen die Pfade in welt.py und markt.py anpassen. Die Nachbarordner kaiphas-neu/code und sarajevo-1914/data müssen vorhanden sein. Die Skripte belegen feste Zwischendateien in /tmp, daher pro Maschine nur einen Durchlauf gleichzeitig starten.

```sh
export SCALE=1
python brief.py
python atlas.py
python feld.py
python markt.py
python schnitt.py /pfad/zur/originalspur.mp3 /tmp/film.mp4
```

Für ein Einzelbild etwa `python markt.py 44.5` ausführen. Das Vorschaubild liegt dann in /tmp/v44.5.jpg. Die Originalaufnahme bleibt außerhalb des öffentlichen Repositorys.

## Bildkritik

- **Brief** · Der Einstieg folgt der Feder. Die Schrift ist eine grafische Andeutung, kein Faksimile. Für eine längere Nahaufnahme wären echte lesbare Zeilen sinnvoll.
- **Postweg** · Die Karte vermittelt die Entfernung. Der Bogen zeigt allein die Beziehung der beiden Orte.
- **Absender** · Die Rückkehr an denselben Tisch macht den Absender erkennbar. Die gesichtslose Holzfigur trägt die Szene über Haltung und Licht. Die Kopfbewegung bleibt zurückhaltend.
- **Front** · Der Rückzug der Kamera verbindet den einzelnen Mann mit der gesamten Stellung. In der Höhe geht die Individualität der Soldaten verloren. Für den späteren Friedensmorgen wieder auf Augenhöhe gehen.
- **Schwandorf** · Die durchgehende Fahrt verbindet Stadt, Menschen und Aushang. Die hinteren Gruppen stehen recht gleichförmig. Für die Langfassung einzelne verzögerte Reaktionen und Passanten ergänzen. Zeitung und Plakat sind gestaltete Requisiten.
- **Sarajevo** · Die Karte baut die Parteien nacheinander auf. Der Schnitt nach 60 Sekunden liegt innerhalb der Bündnisfolge. Für die Fortsetzung die Kamerafahrt ohne erneute Einleitung weiterführen.
