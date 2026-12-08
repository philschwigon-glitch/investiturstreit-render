# Rückmeldung 6 (Philipp, 9.12.2026, zum Prüfvideo Fassung 3, wörtlich wie in der Regieanweisung überliefert)

"Direkt bei Monday Morning, also die Perspektive ganz am Anfang, ist super, aber ich find die Umgebung und der Tempel und
die Stadt ... ich faend's irgendwie passender, wenn man so durchs Stadttor durchgeht und dann mit so 'ner Drohne hin zu dem
Tempel fliegt, und da wirklich alles richtig schoen nachgebaut, das wuerde den Einstieg grandioser machen. Und dann der
Court ist so packed, also ich glaube, du siehst selber, dass da noch vieles nicht passt und je nachdem, wie die Kamera
durchfliegt, verschwinden Figuren im Boden, manche kommen aus dem Boden raus. Bei Pilgrims all over the country, warum muss
man da 'nen neuen Ausschnitt zeigen, warum kann man da nicht mit der Kamera rumschwenken in der Szenerie? Dann blinken die
alle ganz wild. Dann bei Sekunde 25 laufen zwei Menschen, aber die anderen laufen nicht. Dann bei Minute 1:13, also ich
finde diese Szenerie, die muss noch viel besser ausgearbeitet werden. Also wie du siehst, gefaellt's mir noch ueberhaupt
gar nicht, da muessen wir irgendwie anders ran. ... viel besser in die Recherche gehen, viel besser hinterfragen, viel
besser in die Details gehen, viel besser mitdenken, was das ganze Skript angeht."

## Begleitnachricht zur Regieanweisung (wörtlich)
„Hier die Regieanweisung fuer die naechste Version 0:00-1:27, basierend auf Philipps Feedback zum Pruefvideo 1
(REGIE-0000-0127.md, angehaengt). Bitte als quellen/regie-0000-0127.md ins Repo legen und in UEBERGABE.md verlinken.
Kernpunkte:
* Neuer Einstieg: Pilgerfamilie durchs Suedtor, Siloah-Teich, Drohnenflug ueber die Stufenstrasse, an der Westmauer und dem
  Robinson-Bogen entlang, auf court ueber das Dach der Koeniglichen Halle in den vollen Hof. 6 s Vorlauf ohne Sprecher vor
  Monday morning sind freigegeben.
* 4 lange Kamerafahrten statt 19 Einstellungen, bei pilgrims keine neue Einstellung, sondern in der Szene schwenken.
* Figuren im Boden: den Shader-Trick mit dem Schrumpfen nahe der Kamera entfernen, alle Figuren auf gemeinsamer Bodenhoehe,
  Gasse fuer die Kamera.
* Flackern: feste Detailstufe pro Fahrt, stabile Schattenkarten, feste Nahgrenze, doppelte Aufloesung und verkleinern.
* 30-40 Prozent der Menge gehen auf festen Wegen, der Rest bewegt sich sichtbar.
* Szene um 1:13: Variante A (Freiheit unter Speeren) bauen.
* Das Stadtmodell als ein wiederverwendbares Jerusalem fuer das ganze Skript anlegen (Abschnitt Gesamtbild).
* Vor jedem Render die Pruefliste laufen lassen, Renders ueber Vast, Instanz danach zerstoeren.
* Bitte das Ergebnis selbst in Bewegung und gegen den Ton pruefen, nicht nur an Kontrollblaettern.
Wenn du etwas in der Anweisung fuer falsch oder nicht umsetzbar haeltst, sag es bitte, bevor du baust.“

## Daraus folgt
- Maßgeblich für Fassung 4 ist `quellen/regie-0000-0127.md` (Punkte P1–P6, Einstellungsplan, Technik T1–T6, Prüfliste).
- Entschieden: 6 s Vorlauf ohne Sprecher; Szene um 1:13 als Variante A; c00 endet bei 87,6 s.
- Neue Regeln (in `CLAUDE.md`): nie eine Figur skalieren oder verstecken, um Sicht freizumachen; jedes Bild reine Funktion von t;
  Plansequenzen statt Schnitte; Ergebnis in Bewegung und gegen den Ton prüfen; Prüfliste vor jedem Render.
