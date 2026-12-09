# Rückmeldung 31 – Philipp zur Prüfversion 6bdba6e (Paket A), P1 bis P6

Wörtlich, wie sie am 9.12.2026 ankam (während der verteilte Paket-B-Render lief):

> Neue Rueckmeldung von Philipp zu pv 6bdba6e (Paket A), bitte ohne den laufenden Vast-Lauf zu stoeren direkt im Code an Paket B
> weiterarbeiten, Commit pro Punkt:
> P1 Flimmern Treppe vor dem Tempel ganz am Anfang (Monday Morning).
> P2 Bei 48 s flimmern die Treppenstufen links vom Tempel und rechts der Innenhof.
> P3 Bei ca. 55 s und 66 s flimmert wieder der Innenhof und links vom Tempel. Vermutung: gleiche Ursache wie beim Tempel vorher
> (Fugen/Kanten koplanar oder zu nah, plus Unterabtastung feiner Treppenkanten). Bitte Treppen und Hofpflaster als Textur statt Geometrie
> oder mit Mipmap/LOD und Supersampling, und mit flimmer.py diese drei Zeitfenster messen, Ziel unter 3 Prozent.
> P4 Kamera zu schnell und zu unruhig, Philipp wird beim Zuschauen fast schlecht, auch beim Drehen. Bitte maximale Winkelgeschwindigkeit
> begrenzen (Richtwert 15 Grad pro Sekunde fuer Schwenks, weich ein- und auslaufen, keine Richtungswechsel unter 2 s), Bewegungen eher
> wie Drohne mit Gimbal. Gilt fuer das ganze Stueck inkl. Schluss, die Kameraführung ist besser aber noch nicht professionell.
> P5 Laufstil der Menschen noch nicht ueberzeugend: mehr Gewichtsverlagerung, natuerlichere Schrittlaenge und Tempo-Variation, keine
> synchronen Schritte.
> P6 Statt zur Antonia nur hinzufahren: Drohnenflug durch eine Tuer oder mindestens durch ein Fenster hinein und innen landen.
> Bitte zu P1 bis P6 kurz den Plan nennen, P1 bis P4 haben Vorrang. Den Pruefrender danach wie geplant auf Vast, Maschinen danach
> zerstoeren.

Umsetzung und Messwerte: `entscheidungen.md`, Abschnitt „Rückmeldung 31“.
