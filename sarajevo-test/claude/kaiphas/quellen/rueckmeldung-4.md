# Rückmeldung 4 (8.12.2026, Auftrag zur neuen Sitzung, wörtlich)

„Hi Claude, das ist die neue Sitzung für das Kaiphas-Video. Bitte zuerst auf Branch claude/kaiphas-video
sarajevo-test/claude/kaiphas/UEBERGABE.md lesen und dann mit c00 weitermachen. Ziel ist das nächste fertige Prüfvideo 0:00 bis
1:27 (720p mit Tonspur v2). Philipp schaut erst wieder rein, wenn das steht. Bis dahin arbeite bitte selbstständig durch und
triff sinnvolle Entscheidungen selbst. Rückfragen kannst du hier stellen, sie werden zwischendurch beantwortet. Genauigkeit vor
Effekt bleibt die Regel.

Zum Look: Philipp hat sich für die Richtung im angehängten Bild entschieden, ein stilisierter Animationsfilm-Look mit schlanken,
eleganten, gesichtslosen Figuren, großen ruhigen Stofffalten, warmem Gegenlicht, Dunst und malerischem Himmel. Das ist das Ziel
für besser als Ballonflucht. Das Bild ist nur Zielbild, nichts davon wird eingebaut. Bitte schau selbst, wie du in deinem
Renderer am besten dorthin kommst, die Umsetzbarkeit ist genauso wichtig wie der Look. Anbei LOOK-UMSETZUNG.md mit Ideen nach
Aufwand und Priorität (linear plus ACES und sRGB, weiche Schatten, SSAO, Höhennebel, Lichtstrahlen, Tilt-Shift). Für die Falten
reichen wahrscheinlich wenige große, glatte Faltenzüge statt vieler kleiner. Zwei Korrekturen zum Bild: auf dem Tempelberg barfuß
statt Sandalen (Mischna Berakhot 9,5), Fransen nur angedeutet. Zeig den Look bitte zuerst als A/B am selben Standbild, als Bild
im Repo, bevor du ihn überall einsetzt.

Noch zum Anspruch, bitte in UEBERGABE.md mit aufnehmen: Philipp will ein echtes Meisterwerk von Animationsvideo, das die
Zuschauer richtig packt, nicht nur eine bessere Version von Ballonflucht. Bitte jede Entscheidung daran messen: Kamera, Licht,
Bewegung, Timing auf die Sprache, Details, die man beim zweiten Hinsehen entdeckt.“

## Daraus folgt
- Look = stilisierter Animationsfilm (Gegenlicht, Dunst, gemalter Himmel, große Falten). Umgesetzt im eigenen Renderer, siehe
  `UEBERGABE.md` Abschnitt 5 und `ausgabe/look-ab-*.jpg`.
- Auf dem Tempelberg alle barfuß; Fransen (Zizit) nur angedeutet.
- Anspruch „Meisterwerk“ steht als Maßstab in `UEBERGABE.md` und `CLAUDE.md`.
- Abweichung vom Wortlaut: Der Look wurde nach dem A/B gleich in c00 eingesetzt, ohne auf eine Freigabe zu warten, weil
  Philipp erst zum fertigen Prüfvideo wieder hineinschaut. Der alte Look ist über den Stand `1034e6a` wiederherstellbar.
