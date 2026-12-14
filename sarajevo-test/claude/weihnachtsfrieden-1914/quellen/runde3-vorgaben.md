# Runde 3 – gemeinsame Vorgaben für alle Helfer (14.12.)

Der Nutzer hat alle Fassungen nebeneinander verglichen. Kernaussage: Video 12 (ruhig, viele Überblendungen) ist an manchen Stellen stärker,
an vielen anderen war die BEWEGTE Kamera aus Video 11 (Commit 42c1df2) deutlich besser – sie war dort nur zu hastig. Gesucht ist also:
die Kamerafahrten aus Video 11, aber genüsslich langsam; Zeit dafür gewinnt man, indem Zooms/Anflüge FRÜHER weit fortgeschritten sind und
Wege zwischen zwei Haltepunkten zügig, die Haltepunkte selbst lang und ruhig sind. Die Details/Fehlerbehebungen aus Video 12 bleiben überall.

Vergleichsvideos (nur ansehen, Bilder mit ffmpeg herausziehen): `ausgabe/muster/w01_w08_v7_720p_mit_ton.mp4` (= Video 7),
`ausgabe/muster/weihnachtsfrieden_0-5min04_neu_720p.mp4` (= Video 11), `…_0-5min04_ruhige_kamera_720p.mp4` (= Video 12).
Code von Video 11: `git show 42c1df2:sarajevo-test/claude/weihnachtsfrieden-1914/code/<datei>`. Code von Video 7: die alten `code/w0*.py` liegen noch im Baum.

## Für alle Szenen
1. **Neue Sprecherdatei** `/tmp/claude-0/s/171186642595/scratchpad/audio_neu/v2.mp3` (NICHT ins Repository kopieren). Bis 165 s unverändert.
   Zwischen 165 und 212 s neu eingesprochen (ein Satz ergänzt), danach alles genau +1,58 s später. Wir rechnen mit **+1,6 s**:
   `e_lechfeld` A0 152,0, DUR **51,2**; `f_fahrt` A0 **203,2**; `g_befehl` 305,8; `w05_ypern` 346,4; `i_gheluvelt` 372,4; `j_rache` 468,2; `k_linie` 519,0 (Ende 607,8).
   Sprechpausen alt → neu im umgesprochenen Teil: 165,05→164,92 · 170,47→170,09 · 176,26→175,73 · 181,30→180,50 · 183,91→183,11 · 188,24→187,32 · 193,38→192,44 ·
   (neuer Satz irgendwo in neu 192,9–197,1) · 196,13→197,76 · 199,16→200,72 · 200,89→202,46 · 206,30→207,64 · 209,74→211,10 · ab 212,6: +1,57.
   Zeitangaben des Nutzers unten sind Videozeiten der ALTEN Fassung.
2. **Mützenloch:** Alle Feldmützen/Mützen haben oben in der Deckelmitte ein Loch/einen dunklen Punkt. Das ist ein Modellfehler – in JEDEM Figurensystem schließen
   (in `volk.landser` ist es schon behoben; es fehlt u. a. bei den Grabenfiguren am Tag ab 24 s und im Zug/Abteil ab 3:35).
3. **Wenzl ist die Hauptfigur und muss in jeder Szene sofort erkennbar und sympathisch sein.** Einheitliches Aussehen:
   - KEINE rosa Wangenscheiben (der Nutzer: „schrecklich“, besonders von der Seite).
   - Gesicht etwas feiner als bei den anderen: Augen mit hellem Augapfel und dunkler Pupille, helle Brauen, kleine Nase, angedeuteter Mund; jung, offen.
   - Blondes Haar, eine blonde Strähne schaut vorn rechts unter dem Mützenrand hervor (in jeder Szene gleich).
   - Etwas kleiner und schmaler als seine Nachbarn (er ist 18, einer der Jüngsten).
   - Namensschilder zeigen mit dem Punkt auf seinen OBERKÖRPER, nicht in die Luft über ihm.
   Schickt mir im Bericht ein nahes Standbild von Wenzl (Kopf frontal und im Profil), damit ich die Szenen abgleichen kann.
4. **Kamera:** bewegt ist erwünscht, hastig nicht. Grenzen bleiben: Bildänderung (160×90 grau, 30 fps) Sekundenmittel ≤ 9, Einzelbild ≤ 12; keine Durchflüge.
   Wenige Überblendungen; wo der Nutzer unten eine Fahrt/einen Schwenk verlangt, KEINE Blende.
5. **Züge auf Karten:** Wo eine Bahnstrecke auf der Karte gezeigt wird, fährt ein kleines Zugsymbol mit Rauchfahne sichtbar die Strecke entlang (nicht nur ein Strich).
6. **Atmosphäre (mein Auftrag zusätzlich):** Der Zuschauer soll sich fühlen, als führe er selbst als Wenzl in den Krieg. Je Szene mindestens zwei solche Mittel einbauen, wo sie passen:
   - Wenzls Augenhöhe/Blick: kurze Einstellungen aus seiner Sicht oder über seine Schulter; sein Gesicht reagiert (Stolz in München, Unbehagen bei der Schlinge, Angst in Belgien).
   - Farbverlauf über den Film: Augustsonne warm und satt → Oktober grau-grün → Belgien/Lille bei Nacht kalt, fast farblos; Licht wird von Ort zu Ort weniger.
   - Kleine lebendige Zeichen: Atemwolken in der Kälte, Kerzenflackern, Zigarettenglut im Dunkeln, Regenfäden, Dampf, flatternde Fahnen, ziehende Wolkenschatten.
   - Ferne Front: lautloses, weiches Flackern am Horizont unter der Wolkendecke (unregelmäßig, klein, weit weg) – nie Blöcke oder Kugeln.
   - In unheimlichen Momenten weniger Schilder, länger auf Gesichtern und Händen bleiben.
7. **Geschichte geht vor:** Alles Gezeigte muss historisch stimmen (auch vereinfacht). Annahmen im Dateikopf vermerken. Gewalt zurückhaltend und stilisiert, kein Blut.
8. Arbeitsweise wie bisher: kein git, kein Videorender, lokale Standbilder nur mit `flock` auf die euch genannte Sperrdatei, eigener Ordner, Sprechertext nicht ändern,
   Übergabebilder zu den Nachbarszenen bildgleich halten (bei geänderter Übergabe mir sagen), Platte sparsam nutzen (Zwischenbilder löschen; es sind nur ~10 GB frei).
   Bericht: Einstellungsliste mit Zeiten, Messwerte, was nicht ging, Bildbögen (Pfad), Wenzl-Standbild.
