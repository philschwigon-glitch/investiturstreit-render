# Rückmeldung 33 (Philipp, 9.12.2026 16:20) zu den Proben 0–7 s (41e3209/7bd3980), 48–55 s, 62–69 s

Wörtlich: "Bild 1 bis 3 zeigt immer noch Bereiche, die flimmern, und Bild 4, da ist es so, dass manche Leute laufen und manche stehen. Also entweder müssen alle laufen oder alle stehen, aber so eine Mischung ist komisch."

## Q1 Flimmern an feinen Gebäudedetails (Belege 1–3)
- Betroffen: Fensterreihen der Hallen/Antonia-Fassade, Treppen mit Geländern an Außengebäuden, Quaderfugen in Mittelentfernung.
- Unsere Messung mittelt über das ganze Bild und übersieht das. Neu: fenster.py zusätzlich je Bildkachel (z. B. 8x6 Kacheln) auswerten und die schlimmste Kachel melden, in 1080p. Ziel: schlimmste Kachel unter 3 %.
- Maßnahmen: Fensterlaibungen, Geländerstäbe, Fugen ab wenigen Bildpunkten wie die Stufen vereinfacht schattieren (Marke wie STUFE) bzw. per LOD durch eine ruhige Textur/Fläche ersetzen; Jitter-Abtastungen für diese Bereiche ggf. auf 8 erhöhen; keine Kanten mit einem Abstand nahe Pixelgröße.
## Q2 Menge: Mischung aus Laufenden und Stehenden wirkt komisch (Beleg 4)
- Regie-Entscheidung: auf dem Hof laufen alle (Montagmorgen, Strom zum Tempel). Keine eingefrorenen Stehenden mehr.
- Ausnahme nur, wo es eindeutig lesbar ist und die Figur sichtbar etwas tut (Händler am Stand, Opfernde mit Tier), dann mit Leerlaufbewegung (Gewicht verlagern, Kopf drehen, Gestik), nie starr.
- Tempo weiter variiert wie in P5, aber niemand mit Tempo null im Strom.

Bitte Commit pro Punkt, Probe der betroffenen Stellen (0–7 s und die Fassadenstellen aus Beleg 1–3) auf Vast, sofort pushen, Werte je Kachel nennen. Vast-Maschinen danach zerstören.

## Nachtrag Philipp 16:21 zur neuen Probe 0–7 s (7bd3980)
Wörtlich: "Der Anfang ist verwirrend, dass es erst dunkel ist, dann hell und dann zoomt das ganz schnell raus. Ich weiß nicht, was damit gemeint ist. Screenshot 1, 2 und 3 Bereich flimmert. Ganz am Ende gibt es auch wieder manche Menschen, die laufen, und manche, die stehen."

### Q3 Einstieg 0–4 s lesbar machen
- Das Tor muss als Stadttor erkennbar sein (Torbogen, Mauer, Licht dahinter im ersten Bild), nicht nur Dunkelheit.
- Übergang dunkel zu hell weich (Belichtung über mindestens 1,5 s nachführen, wie ein Auge), kein Sprung.
- Das Herausziehen/Steigen deutlich langsamer und mit weichem Ein- und Auslauf; lieber weniger Weg bis zur Dachkante und dafür ruhiger, notfalls eine weiche Überblendung.
- Der Zuschauer soll in den ersten 3 s verstehen: Wir kommen durchs Tor in die Stadt und steigen zum Tempel auf.

### Q1 ergänzt (Belege 5–7)
- 5: Dachkante/Attika der Hallen mit Hofmenge dahinter, 6: Säulenreihe der Halle schräg von oben, 7: Zinnen/Brüstung. Alles feine, sich wiederholende Kanten. Gleiche Maßnahmen wie Q1, Säulenreihen ab wenigen Bildpunkten Abstand vereinfacht schattieren, Zinnen und Attika ebenso.

### Q2 ergänzt
- Auch am Ende der Probe (ca. 5–7 s) Mischung Laufen/Stehen. Regel gilt für das ganze Stück.

## Nachtrag Philipp 16:21 (2) zur neuen Probe 0–7 s (7bd3980)
Wörtlich: "Bei diesem Video flimmern die Fenster. Im Screenshot siehst du, dass die Kamera durch die Wand durchgeht, das ist unsauber. Und es ruckelt, wenn es runterfährt, das ist nicht ganz sauber gemacht."

### Q4 Kamera fliegt durch eine Wand (Beleg 8, ca. 2 s)
- Fehler, nicht Stil: Die Kamera schneidet bei ca. 2 s durch eine Mauer-/Torkante (rechte Bildhälfte füllt sich mit Wand).
- Flugbahn so führen, dass die Nahgrenze nie in Geometrie liegt: Mindestabstand 1,5 m zu allen Flächen.
- Neues Prüfwerkzeug: für jedes Bild Abstand Kamera zu nächster Geometrie (Strahltest in Blickrichtung und seitlich) protokollieren, Fehler wenn unter 1,5 m. Für das ganze Stück laufen lassen und Ergebnis nennen.
### Q5 Ruckeln beim Herabfahren
- Beim Abstieg (ca. 3–6 s) ruckelt die Bewegung. Prüfen: Knicke in der Bahn (Geschwindigkeits- oder Beschleunigungssprünge an Spline-Knoten), doppelte oder fehlende Bilder an Stückgrenzen (Stück 00/01 bei 3,67 s!), Gimbal-Glättung gegen Bahn.
- Bahn mit stetiger Beschleunigung (C2-Spline oder Minimum-Jerk), Geschwindigkeits- und Beschleunigungskurve plotten und nennen. Stücknaht 3,67 s mit Bildvergleich prüfen.
### Q1 ergänzt
- Fenster der Gebäude flimmern auch in dieser neuen Probe.

## Nachtrag Philipp 16:22 zur Probe 48–55 s (7bd3980)
Wörtlich: "Hier flimmert der linke Teil des Tempels, und der ganze innere Bereich des Tempels flimmert auch, auf der linken Seite vom Tempel flimmert was und der Innenhof vom Tempel flimmert."
### Q6 Tempel links und Innenhof 48–55 s
- Unsere Gesamtmessung zeigte hier unter 0,1 Prozent, Philipp sieht deutliches Flimmern. Die Messung ist für dieses Problem unbrauchbar. Messung je Kachel (Q1) ist Pflicht, mit Kacheln auf Tempel links (Vorhöfe, Stufen, Mauerkronen) und Innenhof (Pflaster, Menge, Stufen um den inneren Bezirk).
- Ursachen vermutlich wie Q1: feine Wiederholkanten (Stufenkanten, Brüstungen, Pflasterfugen, kleine Figuren) bei Draufsicht. Gleiche Maßnahmen.
- Zusätzlich: Vor der nächsten Probe selbst einen Kachel-Heatmap-Clip (Flimmer je Bildpunkt über Zeit, eingefärbt) dieser Stelle erzeugen und mitpushen, damit wir sehen, wo es ist.
