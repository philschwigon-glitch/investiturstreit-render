# Weihnachtsfrieden 1914 · Arbeitsfassung 00:00 bis 17:00

Deutscher Projektstand für die englische Sprecherfassung. 30 Bilder/s, 1280 × 720, 30 600 Bilder. Der Film endet, als der Sergeant an der Hecke losgeht. Sein Rückweg gehört in den nächsten Teil. Die Sprecheraufnahme wird einmal am Schluss eingemischt. Keine Musik, Geräusche, künstliche Stimme oder Bildgenerierung.

## Regie und Kritik

| Zeit | Handlung und Bildgedanke | Grenze der Darstellung |
|---|---|---|
| 00:00–01:10 | Hand, Brief, Weg, Blick über das Feld, Ortsmodell, Zeitung und Bündnisse. Überarbeitete Kopfform und Schulterstücke am Tisch. | Die erste Minute nutzt die geprüften Kulissen der zweiten Fassung. Der folgende Film hat ein vereinfachtes Lichtmodell. |
| 01:10–03:21 | Ein Wort auf der Zeitung, junge Männer beim Einrücken, Schule, Lechfeld, Fenster belgischer Häuser. | Die Aufstellung ist eine Auswahl. Die Stimmung der Masse wirkt stellenweise noch synchron. |
| 03:21–05:04 | Rhein und Zug, erste Gesichter im Nachbarzug, Löwen und Lille. | Die Fahrstrecke ist schematisch. Der Bau am Rhein ist eine stilisierte Silhouette. Auch die Wagen und der Hof sind modellhaft. |
| 05:04–08:34 | Verlesung, Gheluvelt, graue Mützen, Verlust und der leere Platz am Zugfenster. | Gewalt indirekt und ohne drastische Details. Kreuze sind ein Erinnerungsbild. Die Zahl der Modelle ist keine Zählung. |
| 08:34–11:21 | Vom einzelnen Loch zur Stellung, Wasser, Stimmen über das Feld, Rückblenden und dieselbe Perspektive auf die britische Seite. | Zeit und Raum sind gerafft. Die Linienlänge im Modell ist für die Kamerafahrten verkürzt. |
| 11:21–13:29 | Perspektivwechsel zu Hof, Stab und Papieren. Messines, Weihnachtsbaum, Warnung. | Die Schriften sind szenische Requisiten. Der Bote wird vor der späteren Auflösung nicht benannt. |
| 13:29–15:39 | Tagebuch, Gabentisch und Entscheidungsraum in St. Yvon. | Der hervorgehobene Tagebuchtext folgt der unten genannten deutschsprachigen Wiedergabe. Typografie, Anordnung und andere Druckzeilen sind keine Reproduktion historischer Dokumente. |
| 15:39–17:00 | Zwei Männer stehen auf. Zwei andere kommen dazu. Händedruck, Austausch, Gegenseite, Zeichnung und Hecke. | Die Gelenke der Begegnung sind einzeln berechnet. Übergang aus dem Liegen und Gegenstandswechsel bleiben sichtbar vereinfacht. |

## Grundlagen

Quellen und geodätische Grenzen für den Einstieg stehen in PRUEFUNG.md. Die weiteren Karten verwenden dieselben Staatsflächen von 1914. Die Reliefansichten südlich von Messines nutzen das heutige Höhenraster in ../weihnachtsfrieden-1914/data/gelaende-front.npz. Die Westfront, Straßen, Bewegungen und Stellungen sind Annäherungen. Maßangaben im Film beziehen sich auf den Sprechertext. Städte außerhalb Schwandorfs sind szenische Ausschnitte. Ortsformen, Fenster, Häuser, Blickachsen und Aufstellungen sind nicht parzellengenau rekonstruiert.

Für die Begegnung und den Befehl siehe [Arbeitshilfe Weihnachten 1914 mit Wiedergabe des Tagebuchs](https://www.materialserver.filmwerk.de/arbeitshilfen/Weinachten_1914_AH.pdf#page=7). Die eigene Sprecheraufnahme und das mitgelieferte Skript sind die Erzählgrundlage. Namen der Personen und Orte richten sich nach dem Projekttext, nicht nach der orthografisch fehlerhaften automatischen Erkennung. Die automatisch erfassten Wortzeiten in zeiten17.txt dienen nur der Synchronisation. Keine unabhängige Vollprüfung sämtlicher historischer Aussagen.

## Wiederherstellen

Umgebung wie PRUEFUNG.md, zusätzlich PocketSphinx für die optionale Messung und scipy.signal zur Tonprüfung. Die beiden Höhenraster können aus dem aktuellen Repository gelesen werden. Die Ausgabe bleibt lokal. FILMDIR muss einen freien Ordner bezeichnen. Die Zwischenstücke werden nur nach vollständigem Rendern an die Zielstelle verschoben. REDO=1 erzwingt eine Neuberechnung. Die Ausführung erfolgt in getrennten Python-Prozessen, damit angepasste Shader sich nicht gegenseitig beeinflussen.

```sh
export FILMDIR=/workspace/film
export OPENBLAS_NUM_THREADS=1
python messen.py original.mp3 > zeiten17.txt
python anfang.py Weihnachtsfrieden-V2.mp4
python reise.py
python heer.py
python bahn.py
python flandern.py
python stellung.py
python erinnerung.py
python begegnung.py
python endfassung.py original.mp3 Weihnachtsfrieden-17min.mp4
python pruefen.py Weihnachtsfrieden-17min.mp4 original.mp3
```

Der vorangehende Film Weihnachtsfrieden-V2.mp4 lässt sich aus dem Stand 7c79ef1 im gleichen Verzeichnis erzeugen. Das Skript erinnerung.py verwendet für Rückblenden bereits fertige Sequenzen. Für eine Prüfung von Hand etwa python begegnung.py 963 965.5 aufrufen. Ein einzelnes Zwischenstück lässt sich etwa mit REDO=1 python bahn.py render 229 242 neu erstellen. Die Grenzwerte wählen die Startsekunden der Abschnitte aus. Nach Änderungen an wiederverwendeten Einstellungen auch die betroffenen Rückblenden neu prüfen.
