# Weihnachtsfrieden 1914 · Testminute

## Produktion
Im Projektordner ausführen. Linux mit EGL, Mesa, Python 3, moderngl, Pillow, numpy, scipy, opencv-python und FFmpeg mit libx264. Die Schreibschrift ist Z003-MediumItalic aus urw-base35. Die Schriften Inter und Playfair Display Bold liegen in dieser Umgebung unter /usr/share/fonts/truetype/artifacts. Bei anderen Installationen die Pfade in welt.py und markt.py anpassen. Die Nachbarordner kaiphas-neu/code und sarajevo-1914/data müssen vorhanden sein. Die Skripte belegen feste Zwischendateien in /tmp, daher pro Maschine nur einen Durchlauf gleichzeitig starten.

```sh
export SCALE=1
python brief.py
python atlas.py
python feld.py
python naab.py
python markt.py
python schnitt.py /pfad/zur/originalspur.mp3 /tmp/film.mp4
```

Für ein Einzelbild etwa `python markt.py 44.5` ausführen. Das Vorschaubild liegt dann in /tmp/v44.5.jpg. Die Originalaufnahme bleibt außerhalb des öffentlichen Repositorys.

## Bildkritik zur ersten Version (vor der Überarbeitung)

- **Brief** · Der Einstieg folgt der Feder. Die Schrift ist eine grafische Andeutung, kein Faksimile. Für eine längere Nahaufnahme wären echte lesbare Zeilen sinnvoll.
- **Postweg** · Die Karte vermittelt die Entfernung. Der Bogen zeigt allein die Beziehung der beiden Orte.
- **Absender** · Die Rückkehr an denselben Tisch macht den Absender erkennbar. Die gesichtslose Holzfigur trägt die Szene über Haltung und Licht. Die Kopfbewegung bleibt zurückhaltend.
- **Front** · Der Rückzug der Kamera verbindet den einzelnen Mann mit der gesamten Stellung. In der Höhe geht die Individualität der Soldaten verloren. Für den späteren Friedensmorgen wieder auf Augenhöhe gehen.
- **Schwandorf** · Die durchgehende Fahrt verbindet Stadt, Menschen und Aushang. Die hinteren Gruppen stehen recht gleichförmig. Für die Langfassung einzelne verzögerte Reaktionen und Passanten ergänzen. Zeitung und Plakat sind gestaltete Requisiten.
- **Sarajevo** · Die Karte baut die Parteien nacheinander auf. Der Schnitt nach 60 Sekunden liegt innerhalb der Bündnisfolge. Für die Fortsetzung die Kamerafahrt ohne erneute Einleitung weiterführen.

## Fassung 2

Die Aufnahme bleibt bei 60 Sekunden. Gegenüber dem 76,2 Sekunden langen Vergleichsfilm sind vor allem die Orientierung aus großer Höhe und die lesbare Perspektive am Tisch übernommen. Die Umsetzung nutzt die eigenen Szenen sowie das vorhandene Höhenraster in ../weihnachtsfrieden-1914/data/gelaende-schwandorf.npz (Terrarium-Höhendaten, heutiger Zustand). Die Ansicht zwischen 35,6 und 41,0 Sekunden zeigt bewusst ein Modell. Die Luftaufnahme und der höher detaillierte Platz sind getrennte Modelle mit einem Schnitt auf derselben Achse.

- **Brief** · Der Einstieg folgt der Schrift aus Sicht des Schreibers und fährt zur Vorderseite. Die Worte ab „Es klingt kaum glaubhaft“ orientieren sich an der [Briefabschrift](https://www.pfarrei-geltendorf.de/bilder/x2000/x2325_2011/Filmabend_2_12_2011/Briefe_Tagebuch_deutsch_v1.pdf). Die Anrede, Schriftform, Raum und Lichtquelle sind inszeniert.
- **Karten** · Grenzen aus demselben 1914-Datensatz wie in Fassung 1, ohne heutige bosnische Grenze. Punkt-in-Polygon-Stichproben für Messines, Schwandorf, Straßburg, Metz, Königsberg, Warschau, Sarajevo, Wien und Belgrad. Die rote Linie bezeichnet den Westfrontverlauf im Dezember in stark vereinfachter Form. Bogen und Verbindungslinien stehen für Entfernung bzw. politische Beziehungen.
- **Schneefeld** · Augenhöhe, dann Überblick. Gelände, Wetter, Grabenabstände und Licht sind szenisch gestaltet. Im Schlussbild dieses Abschnitts zählt die räumliche Trennung. Die genaue Position Wenzls ist unbekannt.
- **Schwandorf** · [Amtlicher Bezugspunkt](https://neumarkt.bayernlab.bayern.de/produkte/weitere/standorte/grp_schwandorf.html) bei 49.33032061 N, 12.10773378 E. [Ensemble E-3-76-161-1](https://geodaten.bayern.de/denkmal_static_data/externe_denkmalliste/pdf/denkmalliste_merge_376161.pdf) beschreibt den nach Nordosten verengten Platz mit dem Turm von St. Jakob. Weitere Positionshilfen sind [St. Jakob](https://de.wikivoyage.org/wiki/Schwandorf), [Blasturm](https://mapcarta.com/W257352071) und [Bahnhof](https://de.wikipedia.org/wiki/Bahnhof_Schwandorf). Verlauf der Flussarme aus dem Talboden abgeleitet. Gebäude, Bewuchs, Gleise, Gassen und Brücken sind angenähert. Der historische Kataster fehlt. Für eine dokumentarisch parzellengenaue Endfassung braucht es einen georeferenzierten Stadtplan aus der Zeit.
- **Bildruhe** · Mipmaps für Brief, Gelände und beide Drucksachen, zurückgenommene Materialfrequenzen, gedämpftes Lampenlicht, geglättete Flächen auf den Karten und lokale Filterung vor der Kodierung. Feine Konturen auf Dächern und Druckzeilen können bei schnellen Kamerabewegungen noch unruhig wirken.
- **Belichtung** · Im Schnitt simuliert belichtung.py die Bewegung während eines Teils der Bilddauer. Im Anflug dient eine mittlere Dachhöhe als Referenzebene. Beim Schwenk zum Zeitungsartikel ist es die Ebene der Aushänge. Dadurch bleiben Ortsmarken und Schlagzeilen im Stillstand scharf. An den Rändern können Objekte auf anderen Tiefen leicht weicher erscheinen. Nur für diese Kamerafahrten ausgelegt.
