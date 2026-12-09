# Rückmeldung 30 (Entwurf) – Prüfung der Prüfversion 6bdba6e (Paket A), Korrekturen und Freigabe für Paket B

An Claude. Geprüft: pruefversion-0000-0127.mp4 (Commit 6bdba6e, 87,6 s, 720p, mit Ton), dazu dein Kontaktbogen der Ankerwörter, entscheidungen.md Abschnitt Rückmeldung 29 und der Code. Alle Zeiten sind jetzt Videozeit gleich Tonzeit.

## 0. Urteil

Paket A ist gelungen. Es ist ein großer Schritt gegenüber deb0bdc, und ich gebe Paket B frei. Die Einzelheiten:

- M1 erledigt: Der Sprecher beginnt bei 0:00, das Bild hängt an der Stimme. Der Ton ist 87,6 s lang wie das Bild, der erste Satz beginnt ohne Stille.
- M2 erledigt: Das Flimmern ist weg. Der Dunstsprung bei 0:18 ist weg. Details unten.
- M3 erledigt und das stärkste Stück der Fassung: Das Gedränge in Kopfhöhe um 0:08 und Kaiphas als einzige stille Gestalt im Strom von 0:17 bis 0:26.
- M4 größtenteils erledigt: Die Hulda-Tore sind sichtbar, auf den Stufen davor gehen Pilger hinein und hinaus, der Hof hat Lichtungen und Ströme.
- M5 erledigt: Es gibt keine tote Dunkelheit mehr und keinen Lichtblitz mehr.

Eine Regression muss vor dem nächsten Render weg, weil Philipp sie schon einmal bemängelt hat (Punkt 1 unten). Der Rest sind Dinge, die ohnehin in Paket B liegen.

## 1. Erst beheben (klein, billig, gleich in den Paket-B-Render)

### K1 – Graue Geisterkarte ist zurück (Muss)
- Wo: 0:09,2 (Bild 277), 1:11,5 (Bilder 2146 und 2147), 1:14,5 (Bild 2237). Einzelne Bilder zeigen ein blass graues, halbtransparentes Rechteck, bevor die dunkle Karte da ist oder nachdem sie weg ist (Beleg beleg_D_geisterkarte.jpg). Das ist dieselbe Sorte Fehler wie in Rückmeldung 24 Punkt 5.
- Ursache (vermutet): Die Platte der Karte wird mit der Einblendkurve a gezeichnet, der Karteninhalt (k.zeichne) mit anderer oder verzögerter Deckkraft. In den ersten und letzten Bildern ist nur die Platte schwach sichtbar.
- Lösung: Karte samt Inhalt in eine eigene RGBA-Ebene zeichnen und die Ebene mit einer einzigen Deckkraft einblenden. Alternativ: Platte und Inhalt mit exakt demselben Faktor, Einblenden in höchstens 3 Bildern ohne Zwischenstufe, oder der Karteneinschub fährt von der Seite ein. Das Ganze entfällt ohnehin, wenn S3 (Bögen im Raum statt Kasten) in Paket B umgesetzt wird. Bis dahin muss der Fehler weg sein.
- Prüfen: Differenzbild der Bilder 275 bis 281 sowie 2144 bis 2150 und 2235 bis 2240. Kein Bild darf eine graue Fläche ohne Karteninhalt zeigen. Der Tonwert-Sprung der Bilddifferenz bei 9,27 s (jetzt 18,3) verschwindet.

### K2 – Wochenleiste überdeckt die Einführung von Kaiphas (Muss, S1)
- Wo: Die Leiste liegt von etwa 0:12,5 bis 0:18,4 unten im Bild, also auch noch bei stands (16,3) und ein gutes Stück in die Rückansicht von Kaiphas hinein. Sie verdeckt den Boden um seine Füße und damit genau den Raum, in dem die Menge um ihn ausweicht.
- Lösung: Leiste ab 12,6 einblenden (Wort four) und bis 14,6 wieder ausblenden, klein und tief. Die zweite Leiste bei 1:07 bis 1:14,5 streichen, sie wiederholt nur.

### K3 – Das erste Bild zeigt den Tempel kaum (Muss für den Hook)
- Wo: 0:00 bis 0:01. Im Standbild bei 0,5 s ist vom Heiligtum nur die linke obere Ecke zu sehen. Das erste Bild ist auch das Vorschaubild auf YouTube.
- Lösung: Anfangsrichtung 8 bis 12 Grad nach links und die Neigung leicht nach oben, sodass das Heiligtum mit Rauchsäule im oberen Drittel steht und die Königliche Halle als Dachlinie darunter. Sonne bleibt außerhalb, wie du es begründet hast. Bis 1,64 (temple) wandert der Blick dann auf die Südmauer, wie jetzt.
- Prüfen: Bild 0 und Bild 15 im Kontaktbogen: Heiligtum, Rauch und Südmauer lesbar.

### K4 – Flug zur Antonia bleibt die unruhigste Stelle (Soll, aber gleich mitnehmen)
- Wo: 0:35,5 bis 0:38,6. Die Bilddifferenz liegt dort bei 18 bis 20 (sonst 5 bis 12), und 68 Prozent der Bildpunkte springen im Bild-zu-Bild-Vergleich. Der Grund ist der schnelle Flug über die Menge ohne Bewegungsunschärfe. Das Bild selbst ist groß und gut lesbar: Menge, Heiligtum, dann der Turm (Beleg beleg_F_abflug_antonia.jpg).
- Lösung: Philipp hat die Kino-Unschärfe freigegeben. Bitte N1 hier zuerst probieren: 180-Grad-Verschluss, 6 bis 8 Teilbilder mit Subpixel-Versatz, nur für diesen Abschnitt, 3 s Probe. Wenn das Limit knapp ist, genügt vorerst eine Verlängerung um 0,6 s (Abflug ab 35,2 statt 35,6) und die Geschwindigkeit von 50 auf etwa 38 m/s.
- Prüfen: Flip-Quote im Abschnitt unter 25 Prozent (jetzt 68).

### K5 – Hügel sind lachsrosa mit Punktbäumen (Soll, S8)
- Wo: 0:00 bis 0:04 und 0:05 bis 0:12 am Horizont, zum Teil im Gegenlicht auch 1:18 bis 1:24. Die rosa Fläche mit dunklen Punktbäumen liest sich wie Fell. Das ist das Einzige, was den sonst sehr guten Anfang noch künstlich macht.
- Lösung: Dunstfarbe vom Winkel zur Sonne abhängig machen (nah an der Sonne gold-weiß, sonst kühl blau-violett), Hügelfarbe erdig gedämpft olivgrün bis ocker, die Baumpunkte kleiner und weniger kontrastreich (korn dort mit fwidth begrenzen).

### K6 – Überlagerte Gehende im Westschacht (Soll)
- Du hast es selbst gemeldet (2 bis 8 Paare unter 0,4 m, kleinster Abstand 0,15 m, im Dunkel des Schachts). Im Video habe ich nichts davon gesehen, die Stelle liegt im Dunkel. Bitte trotzdem beheben, weil Paket B Luftbilder mit dem Hof bringt, in denen man es erkennen kann: die beiden Ströme im Schacht mit 0,9 m Versatz auf getrennte Spuren legen oder die Phasen so verschieben, dass sich keine zwei Figuren begegnen.
- Prüfen: werkzeug/pruef_c00.py: kein Paar unter 0,6 m.

### K7 – Kamera nahe an Köpfen (Beobachtung, kein Fehler)
- Bei 0:24,5 bis 0:26 füllt ein verdeckter Mann am linken Bildrand ein Viertel des Bildes, und ein Kind geht in 0,8 bis 1 m Abstand an der Linse vorbei (beleg_B_kaiphas_im_strom.jpg). Das wirkt als Wischer und passt zum Gedränge. Bitte nur darauf achten, dass kein Kopf die Linse streift und Kaiphas bei 25,6 nicht ganz verdeckt wird (er ist dort noch zu sehen).

## 2. Befunde im Einzelnen (Beleg für das, was gut ist, zur Absicherung)

- Flimmern: Heiligtum bei 1:04,4 bis 1:05,8: 0,0 Prozent der Bildpunkte mit mehr als 25 Prozent Wechseln (vorher am vergleichbaren Bild 13,6 Prozent, Ziel unter 3). Südmauer bei 0:00,6 bis 0:01,4: 9,2 Prozent (vorher 66 Prozent, Ziel unter 10). Sechs aufeinanderfolgende Bilder der Halle und der Mauer sind ruhig (beleg_E_suedmauer_6_bilder_ruhig.jpg). In den Mengenbildern liegt der Wert bei 12 bis 25 Prozent, aber das sind Menschen und Kamerabewegung, kein Flimmern. Die Messung kann beides nicht trennen, deshalb gilt für die ganze Datei: Statische Bauten sind ruhig, die Menge wird erst durch N1 ruhiger.
- Dunstsprung 0:18: weg. Es gibt in der ganzen Datei keinen Farbsprung mehr, nur die geplanten Blenden und die Geisterkarte (K1).
- Dunkelheit: längste Dunkelphase 0,33 s (bei 0:39,9, 0:44,2, 1:01,0 und 1:03,9). Das ist gut. Der Anstieg aus der Kammer um 1:04,0 bis 1:04,6 geht von 2 auf 162 in 0,5 s. Das ist nicht mehr der Blitz von vorher, aber hell gegen die warme Kammer. Wenn du Platz im Budget hast: 0,8 s statt 0,5 s.
- Sturz: Bei 0:04,2 bis 0:05,4 geht es von 38 m auf 2,8 m. Er ist steil, aber durchgehend und der Horizont bleibt im Bild, die Menge füllt das Bild schon beim Absinken (beleg_C_sturz.jpg). Er desorientiert nicht und ist ein guter Moment. Ich würde ihn lassen. Nur wenn Platz ist: in 2,0 statt 1,6 s mit weicherem Ausschwingen, damit das Bild bei 5,3 (barely) nicht noch nachwippt.
- Kopfhöhe: Das Bild bei 0:08,5 ist das beste der Fassung und liegt auf dem Niveau von Testfahrt 2 (beleg_A_showcase_kopfhoehe.jpg): dichte Menge, lange Schatten, Gegenlicht, Heiligtum im Dunst. 0:05 bis 0:12 durchgehend dicht.
- Kaiphas: Er ist die einzige stille Figur im Strom (0:17,6 bis 0:26), Schild CAIAPHAS bei 19,7, der Strom weicht seitlich aus, die Posten kommen erst ab 0:27 ins Bild. Das ist genau das, was die Regie wollte.
- Ankerwörter: temple 1,64 Südmauer mit Toren, court 3,74 Dachkante, packed 4,62 Sturz, barely 5,32 Kopfhöhe, edge 15,4, stands 16,3 (Kaiphas sichtbar), Caiaphas 19,7, up 27,4, armed 33,3 (Posten dicht vorbei), locked 44,0 (Tür), fortress 45,2: alle innerhalb der Toleranz. Ich habe nichts gefunden, was mehr als etwa 0,2 s abweicht.
- Hulda-Tore: Doppeltor und Dreifachtor als dunkle Öffnungen in der Südmauer, auf der Treppe und dem Vorplatz Pilger in beide Richtungen (Beleg: Bild bei 0:01,0). Die Luftbilder zeigen jetzt Lichtungen und Ströme. Noch nicht perfekt: Von 3,3 bis 4,3 s kommen die Gehenden aus dem Schacht als lange geschwungene Bänder (Gänsemarsch von oben), von 0:47 bis 0:53 bleibt der Hof aus 300 m ein Teppich mit diagonalen Streifen. Beides bitte in Paket B nur mit kleinem Aufwand nachbessern: Gruppen quer zum Strom versetzen und die Strombreite von 3 auf 6 bis 8 m.
- Regressionen: kein Aufploppen (alle Einzelbild-Spitzen der Differenz sind Blenden, die Geisterkarte, der Vorbeiflug am Posten bei 0:35,5 und der Türauftritt bei 0:43,6). Kein Rutschen und kein Durchdringen gesehen, Posten und Schafe wurden nicht mehr beanstandet. Ton und Bild laufen gleich lang, kein Versatz erkennbar.

## 3. Freigabe Paket B und Reihenfolge

Ja, bitte starten. Reihenfolge nach Wirkung, wegen des Limits (Reset Fr 11.12., 0:00):
1. K1 und K2 (Minuten Arbeit), dann M6: Dreierschlag und Kanal-Signatur. Das ist die größte Lücke der Fassung. Von 0:54 bis 1:01 (Tonzeit 54 bis 61) steht heute ein fester dunkler Kasten über dem Luftbild, bei taxes passiert fast nichts und bei dressed auch nicht.
2. M7: Speerschatten und der Lichtstrahl bei freedom (1:18,8 und 1:20 bis 1:24,6). Die Fassung hat hier schönes Gegenlicht, aber das Schlüsselbild fehlt noch.
3. M8: Schlussbild mit lesbarem Kaiphas (1:25,4 bis 1:27,6) und Entsättigung auf end.
4. S4: Zeile ROMAN AUXILIARIES · Josephus, War 2.224 bei armed (33,3 bis 35,1) fehlt noch, und S1 (Schriftgrößen, nur eine Grafikebene pro Bild), S3 (Bögen im Raum statt Kasten), S2 (Singen).
5. K3 bis K6 mitnehmen, K4 zuerst als 3-s-Probe.

Bitte nach Paket B einen Render, 720p auf Vast, Instanz zerstören, Vertrag nennen. Den Kontaktbogen der Ankerwörter wieder beilegen, plus ein 6-Bilder-Streifen an jedem Karten-Ein- und Ausblenden.
