# Rückmeldung 29 (Entwurf) – Tiefenprüfung der Prüfversion deb0bdc, Plan Richtung Meisterwerk

An Claude. Grundlage: Prüfvideo deb0bdc (101,6 s, 720p, mit Ton), Code auf claude/kaiphas-video (c00_hof.py, drei.py, tempel2.py, berg.py, menge.py, hof2.py), Regie quellen/regie-0000-0127.md, Rückmeldungen 24–27, entscheidungen.md, Wortzeiten quellen/worte.tsv.

Zeitangaben: **V** = Zeit im jetzigen Prüfvideo deb0bdc (mit 14 s Vorlauf). **T** = Tonzeit = künftige Videozeit, weil der Sprecher ab jetzt bei 0:00 beginnt (T = V − 14).

Geprüft habe ich mit Kontaktbögen (alle 2 s), dichten Ausschnitten (2–30 Bilder/s) an jeder Fahrt, Blende und Mengen-Einstellung, einer Bild-zu-Bild-Differenzanalyse (Sprünge, Pops), einer Flimmeranalyse (Pixel, die gegenüber beiden Nachbarbildern hin- und herspringen) und einer Tonmessung (EBU R128, Pausen). Die Belege liegen bei mir. Die Zahlen stehen unten bei den einzelnen Punkten.

---

## 0. Gesamturteil in fünf Sätzen

1. Technisch ist die Fassung weit gekommen. Morgenlicht, lange Schatten im Hof, die Goldfront aus Südost (V 1:18–1:22), die Dachfahrt an den Posten entlang und das lesbare Gehen sind auf gutem Niveau.
2. Erzählerisch ist sie noch kein Meisterwerk. Das Bild illustriert den Text an mehreren Stellen nicht, an manchen widerspricht es ihm sogar. Der Sprecher sagt, der Hof sei so voll, dass man kaum durchkommt, und wir sehen ihn aus 45 m Höhe. Bei *a man who isn't celebrating* steht Kaiphas allein auf einem fast leeren Pflaster. Das stärkste Schlussbild der Regie, die Schatten der Speere über der singenden Menge, fehlt ganz.
3. Das Flimmern, das Philipp sieht, ist echt und messbar. Es entsteht durch Z-Fighting und Fugen unter Pixelgröße an der Quaderhaut des Heiligtums und an der Südmauer, dazu kommt ein harter Dunstsprung bei V 0:18,07. Die Ursachen stehen im Code und sind mit wenig Aufwand zu beheben.
4. Historisch fehlt Wichtiges. Die Südtreppe endet an einer glatten Mauer, es gibt keine Hulda-Tore. Die Posten stehen barfuß und tragen einen Helm, der wie ein Bauhelm aussieht. Der Hinweis ROMAN AUXILIARIES fehlt.
5. Der größte Hebel liegt nicht in mehr Detail. Er liegt darin, jede Zeile des Sprechers mit genau einem klaren Bildschlag zu verbinden. Das heißt: dichtes Gedränge in Kopfhöhe bei *packed*, Kaiphas als einzige stille Gestalt mitten im Strom, Licht als Erzähler (Schatten der Speere, Lichtstrahl bei *freedom*). Dazu kommen ein Einstieg ohne Stille und ruhige, motivierte Übergänge.

---

## 1. Arbeitspakete (Reihenfolge wegen deines Wochenlimits, Reset Fr 11.12., 0:00)

- **Paket A – sofort, ein Render (größte Wirkung, überwiegend kleine Codeänderungen):** M1 Einstieg ohne Vorlauf, M2 Flimmern, M3 Gedränge und Kaiphas im Strom, M4 Hulda-Tore und Wege durch die Tore, M5 tote Dunkelheit und Reißschwenk. Danach eine 720p-Prüfversion auf Vast rendern, die Instanz zerstören und kurz berichten.
- **Paket B – Erzählschläge und Licht:** M6 Dreierschlag und Kartenübergang, M7 Speerschatten und der Lichtstrahl bei *freedom*, M8 Schlussbild, S1 Ordnung der Einblendungen, S2 Singen, S3 Ägypten-Bogen statt Kasten, S4 fehlende Zeilen.
- **Paket C – Feinschliff für die Endfassung:** S5 Posten, S6 Tiere, S7 Stadt und Bauten, S8 Dunstfarbe und Grading, N1 Bewegungsunschärfe und Supersampling, N2 Ton, N3 Nahaufnahmen.

Wenn das Limit knapp wird, ist Paket A allein schon ein großer Sprung. Bitte nichts aus B oder C vorziehen, bevor A gerendert ist.

---

## 2. MUSS für ein Meisterwerk

### M1 – Sprecher ab 0:00, neuer Einstieg ohne 14 s Stille (Paket A)
- **Stand:** V 0:00–0:14 läuft ohne Ton (Torgang, Stufenstraße, Höhenflug). Der Sprecher setzt erst bei V 14,05 ein (silencedetect). Für einen Zuschauer auf YouTube sind 14 s ohne Stimme und ohne Musik ein Grund zum Wegklicken. Die ersten 5 s entscheiden über die Haltequote.
- **Ziel:** In Bild 1 sind wir schon in Bewegung, in der Luft und im Morgenlicht. Bei *temple* (T 1,64) füllen Südmauer und Königliche Halle das Bild, bei *court* (T 3,74) kommt die Dachkante. Das passt zur Regie, Variante kurz, nur ohne Torgang.
- **Umsetzung:**
  - VOR = 0.0, A0 = 0.0. In pruefversion.sh adelay entfernen und die Länge auf 87,6 s setzen.
  - PS1 beginnt bei T 0 mit Tempo, nicht aus dem Stand: zum Beispiel bei (−185, −420, 55), Blick auf (−110, −246, 6), etwa 40 m/s.
  - Die bestehenden Stützpunkte ab T 1,3 bleiben, aber der Sturz kommt früher (siehe M3), damit wir bei *barely* (T 5,32) in Kopfhöhe sind.
  - Bild 1 ist ein Gegenlichtbild: Die Sonne steht rechts neben dem Heiligtum, Rauchsäule und Dachkanten leuchten, die Königliche Halle wirft ihren langen Schatten nach Westen.
  - Abblende aus Schwarz höchstens 0,4 s (jetzt fade = ramp(t, 0, 1,2)).
- **Was bleibt:** Torgang, Siloah und Stufenstraße nicht löschen. Sie werden später gebraucht (Fackelzug 14:05, Unterstadt).
- **Mitnehmen:** o.note(Reconstruction) liegt jetzt bei T −5,5 bis −0,5 und würde mit dem Vorlauf verschwinden. Bitte nach T 0,3–4,0 legen.
- **Prüfen:** Der Ton beginnt bei 0,12 s (silencedetect darf am Anfang keine Stille über 0,2 s finden). Die Bilder 0, 1,64, 2,26 und 3,74 kommen auf den Kontaktbogen und sitzen auf den Ankerwörtern, Toleranz ±0,15 s.

### M2 – Flimmern an Tempel und Mauern, Dunstsprung (Paket A)
**Messung:**
- Im JERUSALEM-Bild (V 0:15,0–0:16,5) springen auf dem Heiligtum 24 % der Pixel in mehr als einem Viertel der Bilder hin und her.
- Auf der Südmauer sind es 66 %, an den Ölbäumen am Hang 23 %.
- Zum Vergleich: die glatte Säulenhalle daneben 1 %, der Himmel 0 %, das stehende Kaiphas-Bild 0 %.
- In der Nahansicht der Einzelbilder wandern die dunklen Fugen von Bild zu Bild.
- Dieselbe Stelle war in a3e41fb und 72f4869 genauso betroffen, das Problem ist also nicht neu.

**Ursachen im Code:**
1. **Z-Fighting:**
   - tempel2._quader legt den dunklen Fugengrund 2 cm vor die Wand (vor = 0,02) und die Quader 1,2 cm davor (vor + 0,012).
   - PS1 läuft mit near = 0,25 und far = 9000 (Fahrt-Standard). Bei 24-Bit-Tiefe beträgt die Auflösung in 300 m Entfernung etwa z²/(near·2^24), also ungefähr 2,1 cm.
   - Fugengrund und Quader liegen damit unter der Tiefenauflösung, und der Fugengrund sticht bildweise durch. Genau das zeigen die Einzelbilder.
2. **Fugen unter Pixelgröße:**
   - 2-cm-Fugen sind in 300 m Entfernung weniger als ein Zehntel Pixel breit. 4x MSAA trifft sie zufällig, daraus entsteht Moiré.
   - An der Südmauer (berg.quadermauer) kommt dazu, dass jeder Quader seinen eigenen Ton hat (streu 0,05, ±3 % je Lage). Aus der Ferne wirkt das wie ein Ziegelmuster mit hohem Kontrast, das bei jeder Bewegung schwimmt.
3. **Dunstsprung bei V 0:18,03 → 0:18,07:**
   - In frame() schaltet tal = e[1] <= −262 hart um, und zwar sowohl den Nebel (0,00028 ↔ etwa 0,00085, also ungefähr das Dreifache) als auch den Schattenkartenzweig.
   - Gemessen: Die Farbe des Ölbergs springt in einem einzigen Bild von RGB (134, 123, 113) auf (170, 147, 139), mitten im Wort *packed*.
   - Dieselbe Art Schalter steckt in nah = e[2] < 60 (Schattenkarte) und in sv = ... if e[1] < −200 (die Pilger auf der Stufenstraße und ihre Schatten verschwinden schlagartig).
4. **Oberflächenrauschen:** korn nutzt vnoise(vp·9,0), also eine Periode von rund 11 cm. In der Ferne liegt das weit unter Pixelgröße und funkelt.
5. **Ölbäume und Menge in der Totalen:** Objekte von 2–3 px aliasen bei jeder Fahrt (Luftbilder V 1:00–1:08 und 1:18–1:22).

**Lösung (in dieser Reihenfolge, die ersten drei sind billig):**
- a) **Nahebene an die Höhe koppeln:** near = clamp(0,03 × Höhe über Grund, 0,25, 6,0), als stetige Funktion von t, damit Teile und Vast-Stücke deterministisch bleiben. Damit wird die Tiefe in der Luft 6- bis 20-mal genauer. Optional Reversed-Z mit 32F-Tiefe, falls llvmpipe ARB_clip_control anbietet.
- b) **Quaderhaut ohne Abstandsschichten:**
  - Den Fugengrund nicht hinter die Quader legen. Stattdessen die Quader auf die Wandfläche selbst setzen, mit dem Fugenton nur in den Lücken, oder Fugen und Randschlag im Fragment-Shader aus Weltkoordinaten rechnen und mit fwidth weich auf den Mittelton ausblenden, sobald eine Fuge schmaler als etwa 1 px wird.
  - Aus der Ferne trägt der Tempel durch Licht und Form, nicht durch Fugen. Das ist genau Philipps Regel.
- c) **Dunst und Schatten stetig blenden:**
  - Statt tal ein Gewicht w = smoothstep(−300, −230, e[1]) verwenden und den Nebel mit mix(..., w) überblenden.
  - Bei Wechseln der Schattenkarte über etwa 0,5 s beide Karten mischen oder den Radius stetig führen.
  - sv nicht abschalten, sondern weiter zeichnen, solange es im Bild oder als Schatten wirken kann.
- d) **Südmauer beruhigen:**
  - streu 0,05 auf 0,015–0,02, Wechselton je Lage auf ±1 %.
  - Horizontale Lagenfugen betonen, Stoßfugen mit der Entfernung ausblenden.
  - Herodianische Quader sind lang (oft 3–5 m, einzelne über 10 m) mit flachem Randschlag. Aus 300 m Entfernung liest man feine waagrechte Linien, kein Ziegelmuster.
- e) **korn begrenzen:** g = mix(g, 0.5, smoothstep(0.3, 1.0, length(fwidth(vp)) * 9.0)), entsprechend auch für die Oktave 1,7.
- f) **Erst für die Endfassung (Paket C):** Supersampling oder Akkumulation (siehe N1). Das beruhigt Menge und Bäume in den Totalen endgültig.

**Prüfen:**
- Eine 3-s-Probe des JERUSALEM-Bilds rendern.
- Für jedes Pixel zählen, wie oft es heller oder dunkler als beide Nachbarbilder ist (mehr als 6 Stufen).
- Ziel: auf dem Heiligtum unter 3 % der Pixel mit mehr als 25 % Wechseln (jetzt 24 %), auf der Südmauer unter 10 % (jetzt 66 %).
- Dazu sechs aufeinanderfolgende Bilder als Ausschnitt nebeneinanderlegen und ansehen. Die mittlere Farbe des Ölbergs darf zwischen zwei Bildern um höchstens 3 Stufen springen.

### M3 – Gedränge erzählen: packed in Kopfhöhe, Kaiphas als einzige stille Gestalt im Strom (Paket A)
**Stand:**
- Bei *the court is so packed you can barely get through* (T 3,6–6,2 = V 17,6–20,2) ist die Kamera 45 → 34 m hoch. Der Hof wirkt von oben wie lockerer Sand (Beleg 1, oben rechts). In Kopfhöhe sind wir erst bei T 8,2.
- Bei *at the edge of that court stands a man who isn't celebrating* (V 0:29–0:32) ist Kaiphas eine winzige weiße Figur in einer leeren Fläche.
- Von V 0:32 bis 0:41 steht er 8 s fast unbewegt im Bild (Differenz zum Vorbild etwa 1,6, also nahezu Standbild). Um ihn herum ist auf 30 m niemand, und hinter ihm liegt helle Säulenhalle: Weiß auf Weiß.
- Bei *he isn't looking at the pilgrims* (V 0:38,6) sind keine Pilger im Bild.
- Philipps eigene Referenz, Testfahrt 2 (dicht, Kopfhöhe, Gegenlicht), kommt in der Fassung nur noch einmal kurz vor (V 1:27).

**Warum es schadet:** Das ist der Kern der Szene. Der Kontrast Menge feiert, einer nicht, ist die Einführung der Hauptfigur. Ohne Menge um ihn gibt es keinen Kontrast, und das Bild widerspricht dem Text.

**Lösung:**
- **Sturz früher:**
  - Dachkante bei *court* (T 3,74).
  - Bei *packed* (T 4,62) im Bogen hinab, bei *barely* (T 5,32) in 2,4–2,8 m Höhe mitten in einer dichten Traube.
  - Die Dichte dort liegt bei 1,5–2,5 Personen pro m², das ist der Look von Testfahrt 2.
  - Die Kameragasse darf nicht als Gasse lesbar sein: Menschen streifen das Bild in 0,7–1,5 m Abstand, und Vordergrundfiguren wischen durch.
- **Kaiphas versetzen oder die Menge zu ihm bringen:**
  - Die Regie wollte ihn im Schatten einer Halle, weißes Leinen gegen dunklen Hallengrund, mit sonnigem Hof davor.
  - Ein breiter Strom (8–12 m, 0,8–1,5 Personen pro m²) läuft in 3–10 m Abstand zwischen Kamera und ihm vorbei und auch hinter ihm. Er läuft von den Hulda-Ausgängen zur Schranke (siehe M4), alle Köpfe zum Heiligtum gedreht.
  - Um ihn herum bleibt ein Freiraum von 1,5 m: Man macht dem Hohepriester Platz. Das erzählt zusätzlich seinen Rang.
  - Er ist die einzige Figur ohne Bewegung, nur das Gewand bewegt sich leicht.
- **Kamera:**
  - Statt 8 s stehen ein langsamer Bogen um ihn von etwa 50° (Regie 1.6), von hinten auf Dreiviertel-Rückansicht, nie frontal.
  - Die Menge wischt immer wieder durch den Vordergrund.
  - Die Posten bis *roofs* (T 28,56) aus dem Bild halten (Bildausschnitt unterhalb der Dachkante). Jetzt sind sie schon ab V 0:32 sichtbar, und die Enthüllung bei *looking up* verpufft.
- **Licht auf Kaiphas:** Er steht im Hallenschatten mit warmem Randlicht von der Sonne (glut_kaiphas genügt als Akzent). Der Hintergrund ist der sonnige, belebte Hof, also hell und bewegt gegen ruhig und dunkel.

**Prüfen:**
- Kontaktbogen bei T 4,62 / 5,32 / 6,2: Kopfhöhe, mindestens 25 Figuren größer als 40 px im Bild.
- Bei T 16,3 / 19,7 / 24,1 / 25,6: Kaiphas größer als 120 px hoch, mindestens 15 gehende Figuren zwischen ihm und der Kamera oder hinter ihm, und kein Posten im Bild vor T 27.

### M4 – Hulda-Tore und Wege, die durch Tore führen (Paket A)
**Stand:**
- Die breite Südtreppe (V 0:12–0:16) führt mit Menschen darauf an eine glatte Südmauer (Beleg 3). Doppeltor und Dreifachtor fehlen.
- Im Hof laufen alle Gehenden auf geschlossenen Rechteckringen (menge.WEGE). Niemand kommt an oder geht hinein. Das war in Rückmeldung 27 ausdrücklich offen gelassen.

**Warum es schadet:** Die Hulda-Tore sind der Haupteingang des Volkes (Mischna Middot 1,3) und belegt. Ohne Tore wirkt der Tempelberg wie ein Modell ohne Funktion. Kreisende Ringe lesen sich von oben als Muster, nicht als Leben.

**Lösung:**
- **Bauten:**
  - Doppeltor (West, zwei Öffnungen) und Dreifachtor (Ost, drei Öffnungen von je etwa 4 m) oben an der Treppe, mit dunklen Tunneln.
  - Im Hof die Ausgänge der ansteigenden Tunnel als Treppenschächte nördlich der Königlichen Halle (die Schächte gibt es im Modell schon).
- **Wege als Ströme von A nach B, nicht als Ringe:**
  - Tunnelausgang → Schranke/Soreg-Durchlässe → Tore des inneren Bezirks.
  - Robinson-Treppe → Königliche Halle → Hof.
  - Antonia-Treppe (nur Posten).
  - Halle mit Wechseltischen → Hof.
- **Richtung:** nach Middot 2,2 (rechts hinein, links hinaus). Üblich gedeutet als Eingang durch das Dreifachtor im Osten und Ausgang durch das Doppeltor im Westen. Bitte im Faktencheck festhalten und als erschlossen kennzeichnen.
- **Erscheinen und Verschwinden ohne Trick:**
  - Jede Figur hat s(t) = (s0 + v·t) mod L, mit unsichtbaren Abschnitten an beiden Enden: im dunklen Tunnel, im Tor des inneren Bezirks, im Schatten der Halle.
  - Das bleibt eine reine Funktion von t, es gibt keine Skalierung und kein Ausblenden im Bild.
  - Die Treppenschächte verdecken das Auftauchen ganz natürlich, weil die Leute die Stufen heraufkommen.
- **Dichte als Feld statt Sinus-Lichtungsmuster:**
  - Summe aus Gauß-Flecken an den Quellen und Zielen (Tunnelausgänge, Soreg-Durchlässe, Wechseltische und Taubenstände in der Königlichen Halle, Ostfront des Heiligtums), dazu Bänder entlang der Ströme.
  - Dazwischen 0,05–0,15 Personen pro m² in Gruppen, und mindestens 35 % freies Pflaster als zusammenhängende Flächen, nicht als Streifen.
  - Das _lichtung-Sinusmuster liest sich von oben als Welle, bitte ersetzen.

**Prüfen:**
- Luftbilder bei T 47–53 und T 66–70: Man erkennt Quellen, Ströme und Ziele.
- Kein Strom läuft durch eine Mauer.
- Am Tunnelausgang ist im 6-Bilder-pro-Sekunde-Ausschnitt kein Aufploppen zu sehen.
- An der Südtreppe sind die Tore lesbar, und Menschen verschwinden darin.

### M5 – Tote Dunkelheit, Lichtblitz und Reißschwenk (Paket A)
**Stand:**
- V 0:57,2–0:59,0 (T 43,2–45,0, *locked away in the Roman fortress*): Die Kammer wird nach dem Türschließen dunkel und steht fast still (Differenz 0,4–0,8), danach kommt die Schwarzblende. Fast 2 s ohne Bildinhalt.
- V 1:18,0 → 1:18,4: Aus Schwarz auf volle Helligkeit (mittlerer Tonwert 1 → 162) in 0,3 s, das wirkt wie ein Blitz.
- Alle vier Wechsel sind symmetrisch 0,45 s hinein und 0,45 s hinaus und wirken wie Blinzeln.
- V 0:50,0–0:53,4 (T 36–39,4): Der Flug vom Posten über das Heiligtum zur Antonia ist die schnellste Bewegung des ganzen Films (mittlere Bilddifferenz 19, sonst 5–10). Bei 30 Bildern/s ohne Bewegungsunschärfe ruckelt das.

**Lösung:**
- Die Tür fällt bei *locked* (T 43,96) mit dem Siegel ins Schloss, dann sofort weiter. Entweder rückwärts durch die Fensteröffnung hinaus zur Burg auf *fortress* (T 45,18), wie es die Regie unter 2.3 vorsieht, oder eine Blende über eine dunkle Kante (Türblatt, Mauerkante), die höchstens 0,25 s ganz schwarz ist.
- Blenden asymmetrisch: hinein 0,25 s, heraus 0,6–0,8 s, und beim Heraus die Belichtung 0,3 s länger ansteigen lassen. Wo möglich motiviert: durch eine Säule, eine Türkante oder ein Fenster.
- Den Reißschwenk entschärfen:
  - 1 s mehr Zeit nehmen. Der Satz *you can tell how things stand in this city* trägt das.
  - Den Weg höher über den Nordhof legen statt knapp am Heiligtum vorbei.
  - Größte Winkelgeschwindigkeit unter 30°/s (Regie 10).

**Prüfen:** Keine Folge von mehr als 0,3 s mit mittlerem Tonwert unter 10. Keine Bilddifferenz über 15 außerhalb geplanter Wechsel. Der Anstieg aus Schwarz dauert mindestens 0,5 s bis 90 % Helligkeit.

### M6 – Dreierschlag und Kanal-Signatur Modell → Karte (Paket B)
**Stand:**
- *that's how completely this country belongs to Rome* bis *Rome decides who gets to be high priest* (T 53,7–61,0 = V 1:07,7–1:15,0): Über dem Luftbild steht 6 s lang ein fester dunkler Kasten mit der Mittelmeerkarte (Beleg in dense_66_rom).
- Bei *taxes* läuft nur ein einzelner gelber Punkt auf dem Bogen, bei 720p kaum sichtbar.
- Bei *high priest* erscheint eine Zeile in 16–20 px.
- Bei *when he's allowed to get dressed* (T 61,1–63,6) folgt nach einer Schwarzblende die Kammer als stehendes Bild. Auf *dressed* (T 63,16) passiert nichts.
- Die Regie versprach hier die Kanal-Signatur: Steigflug, bis das Modell in die stilisierte Karte übergeht wie in Ballonflucht, dazu drei klare Schläge.

**Warum es schadet:** Der Dreierschlag *Rome takes / Rome decides / Rome decides* ist rhetorisch der stärkste Moment der ersten Minute. Das Bild muss im selben Takt schlagen.

**Lösung:**
- **Ein Steigflug ab T 53,7:**
  - Gelände, Stadt und Tempelberg gehen in die Kartenebene über: Farben flachen ab, Höhen sinken auf null, Küstenlinie und Provinzgrenze wachsen heraus.
  - Kein Kasten. Die Karte füllt das Bild.
  - Auf *belongs* (T 55,56) leuchtet IUDAEA rot: ROMAN PROVINCE SINCE AD 6.
- **Schlag 1, *taxes* (T 57,86):** Ein stilisierter Denar (ohne Porträtdetails) fällt auf Judäa, Münzen ziehen in deutlicher Größe auf dem Bogen nach Rom. Einsatz auf der Silbe, Bewegung 0,4 s.
- **Schlag 2, *high priest* (T 60,12):** Ein roter Bogen von Caesarea (Statthaltersitz) nach Jerusalem, VALERIUS GRATUS · AD 18 in lesbarer Größe (mindestens 30 px bei 1080).
- **Schlag 3, *dressed* (T 63,16):**
  - Rhythmus-Schnitt in die Kammer: die versiegelte Tür oder die Hand des Burghauptmanns, die die Lampe anzündet. Das ist belegt, der Kommandant zündete dort täglich die Lampe an (Josephus, Ant. 18,90–95; siehe entscheidungen.md).
  - Der Schnitt sitzt genau auf *dressed*, es gibt kein Blinzeln davor.
- Alle drei Schläge im gleichen Layout und gleichen Takt, damit das Auge den Rhythmus erkennt.

**Prüfen:** Drei Ereignisse innerhalb von ±0,1 s auf den Silben 57,86 / 60,12 / 63,16. Auf dem 720p-Kontaktbogen ist jedes Element größer als 30 px.

### M7 – Licht erzählt: Speerschatten und Lichtstrahl bei freedom (Paket B)
**Stand:**
- *singing about freedom* (T 77,98–79,2 = V 1:32): Die Sonne steht im Bild, der Himmel ist rosa, aber auf *freedom* geschieht kein Lichtereignis.
- *with the soldiers ... standing right above their heads* (T 80–84,6 = V 1:34–1:38,6): Die Kamera steigt an der Halle hoch. Die von der Regie (4.5) geplanten langen Schatten der Posten und ihrer Speere über der Menge sind nicht zu sehen.

**Warum es schadet:** Das ist das Bild, das die Szene zusammenfasst: Freiheit singen unter den Speeren. Es kostet kein Detail, nur Licht.

**Lösung:**
- **Speerschatten:**
  - Die Sonne steht auf 12–15°, ein Teil der Posten steht auf der Osthalle. Die Kamera blickt nach Westen über die Menge.
  - Die Schatten der Posten und Speere reichen etwa 14 m über den Schattenrand des Hallendachs hinaus in den sonnigen Hof und liegen auf den singenden Menschen.
  - Der Schattenpass muss die Bewegung der Posten mitnehmen (SHI_VS kennt sway nicht, siehe Regie Abschnitt 1). Ein Posten dreht sich langsam, sein Speerschatten wandert über die Köpfe.
- **freedom (T 78,82):** Ein sichtbarer Lichtstrahl (Volumen) bricht durch die Altarrauchsäule über die Menge. Die Rauchsäule ist auf der Sonnenseite warm und auf der Schattenseite kühl beleuchtet. Jetzt ist sie eine dünne graue Linie.
- **Kran:** Bei *soldiers* (T 80,36) ein kurzer roter Schimmer an der Dachreihe, dann senkrecht an einer Säule hinauf. Bei *above their heads* (T 83,68) kommt die Dachkante hinter einem Posten, als Silhouette gegen die Sonne.

**Prüfen:** Bei T 81–83 sind auf dem Kontaktbogen mindestens drei Speerschatten auf Figuren zu erkennen. Bei T 78,8 liegt ein heller Strahl im Bild, und die mittlere Helligkeit steigt in 0,5 s um 8–15 %, ohne zu überstrahlen.

### M8 – Schlussbild: Kaiphas muss lesbar sein (Paket B)
**Stand:** *Caiaphas knows how that can end* (T 85,4–87,2 = V 1:39–1:41) zeigt einen Blick über die Schulter des Postens nach unten. Kaiphas ist darin ein weißer Fleck von etwa 15 px (Beleg 5). Der Posten im Vordergrund ist barfuß, und sein Helm wirkt wie ein gelber Bauhelm. Die Entsättigung auf *end* ist nur ein Abdunkeln um 50 % in 0,7 s.

**Lösung:**
- Längere Brennweite (fov 20–24°) oder ein langsamer Schub, sodass Kaiphas mindestens 60–80 px hoch ist.
- Er steht als Einziger in einem Sonnenfleck auf freiem Pflaster und hebt den Kopf. Die Blicklinie Posten → Kaiphas → Posten ist die Verbindung.
- Auf *end* (T 86,94) kippt das Grading in 1 s kühl und entsättigt (Sättigung −60 %, leichter Blaustich) als Brücke in die Rückblende 4 v. Chr.

**Prüfen:** Kaiphas ist auf dem 720p-Bild sofort zu finden, ohne zu suchen. Ein Test mit einer zweiten Person ist ideal.

---

## 3. SOLLTE

### S1 – Ordnung der Einblendungen und Lesbarkeit (Paket B)
- **Zu viele Kästen:** Wochenleiste zweimal (V 0:26–0:32 und 1:21–1:28), Ägypten-Kasten zweimal (V 0:23–0:26 und 1:25–1:28), Rom-Kasten, 100,000-Kasten, Gewänder-Leiste. Pro Bild höchstens eine Grafikebene.
- Die erste Wochenleiste läuft bis T 18,4 und überdeckt damit die Einführung von Kaiphas (T 15,1–18,3). Sie soll bei T 14,6 weg sein.
- Die zweite Wochenleiste (T 66,9–74,5) wiederholt nur, bitte streichen.
- **Größen bei 1080 als Untergrenze:**
  - Hauptbeschriftung mindestens 40 px.
  - Nebenzeilen mindestens 28–30 px.
  - Quellenzeile darf 20 px bleiben.
  - Die Schilder in der Kammer (22 px, bei 720p etwa 15 px) und INSIDE THE ANTONIA FORTRESS (24 px) sind auf einem Handy nicht lesbar. In der Kammer gleichzeitig höchstens zwei Schilder.
- **100,000:** wie in der Regie 4.4 als Zahl im Raum über der Menge statt als Kasten oben links.
- **CAIAPHAS-Schild:** 3,5–4 s reichen (jetzt 6,8 s).

### S2 – Singen sichtbar machen (Paket B)
- **Stand:** Bei *festival that remembers ...* und *singing about freedom* (V 1:23–1:33) gehen die Menschen, aber niemand singt.
- **Lösung:**
  - Gruppen wiegen synchron im gleichen Takt, etwa 0,5 Hz, in Phase je Gruppe.
  - Köpfe leicht gehoben, einzelne Hände offen nach oben.
  - Bei *singing* (T 77,98) wird das Wiegen stärker.
  - Alles im Vertex-Shader, ohne Gesichter.
- Der Hallel (Ps 113–118) wurde beim Schlachten der Pesachlämmer gesungen (Mischna Pesachim 5,7). Am Montag ist das Singen der Pilger erzählerisch gemeint, also bitte nicht als Gottesdienst inszenieren.

### S3 – Ägypten-Rückbezug als Bogen im Raum, nicht als Kasten (Paket B)
- Die Regie 4.3 sieht vor, dass bei *Egypt* (T 73,70) der Bernstein-Bogen aus T 9,48 kurz am südwestlichen Horizont aufglüht, statt einen Karteneinschub zu zeigen.
- Für T 9,2–12,5 gilt dasselbe: Bögen im Himmel, die bei Gruppen im Hof landen. Die landende Gruppe hebt den Kopf oder zeigt.
- Wenn der Kasten aus Zeitgründen bleibt, dann groß, mittig und im Ballonflucht-Kartenstil (Land hell, Meer dunkel). Jetzt ist das Land fast schwarz und das Meer heller, das wirkt wie ein Negativ.

### S4 – Fehlende Zeilen und Kennzeichnung (Paket B)
- ROMAN AUXILIARIES · Josephus, War 2.224 bei *armed Romans* (T 33,3–35,1) fehlt. Regie 1.7 und Faktencheck Punkt 7 verlangen sie.
- Reconstruction an den Anfang verlegen (siehe M1).
- street: c. AD 31 by coins – dating debated entfällt mit der Stufenstraße im Einstieg. Wenn die Straße später kommt, dort setzen.

### S5 – Posten (Paket C, Nahwirkung groß)
- Stand: Barfuß auf dem Dach, mit gesättigt gelbem Helm, der sich als Haar oder Bauhelm liest (V 0:48 und 1:38–1:41).
- Hilfstruppen in römischem Dienst trugen caligae, Helm mit Wangenklappen und Nackenschutz (Eisen oder Bronze, matt), Kettenhemd, ovalen Schild und Speer.
- Die Barfußregel gilt für die Pilger im Hof (Berakhot 9,5), nicht für Soldaten.
- Lösung: dunkle, einfache Stiefelform, Helmsilhouette mit Wangenklappen in mattem Grau-Bronze, Schild oval statt rund. Alles stark vereinfacht, ohne Gesicht.

### S6 – Tiere (Paket C)
- Schafe im Pferch (V 0:27–0:30) sind statisch und wirken durch die Parallaxe in Bodennähe gleitend.
- Lösung: kleine Leerlaufbewegung je Tier (Kopf senken und heben, Ohr, Schwanz), die Füße bleiben fest. Wenn Tiere gehen, dann nur mit Vierbein-Gang auf einem Weg, sonst stehen lassen.
- Familien, die ein Lamm an der Leine führen oder auf den Schultern tragen, bei *Passover* (T 13,78 und 68,28).
- Kalender: Montag vier Tage vor dem Fest ist nach johanneischer Zählung der 10. Nisan, der Tag, an dem das Lamm ausgewählt wird (Ex 12,3). Bitte gegen den offenen Faktencheck-Punkt Lamm am Montag prüfen, bevor es so erzählt wird.

### S7 – Stadt und Bauten (Paket C)
- **Unterstadt:**
  - Häuser stehen locker mit grünem Rasen dazwischen (V 0:04–0:14, 1:00–1:08). Die antike Stadt war dicht, mit gemeinsamen Mauern, schmalen Gassen und Boden aus Stein und gestampfter Erde.
  - Grüne Hänge außerhalb dürfen im Frühjahr (Nisan) grün sein, aber gedämpft olivgrün.
- **Flachdächer:**
  - Historisch richtig für Wohnhäuser (Dtn 22,8; Mk 2,4; Befunde im jüdischen Viertel). Philipps Ziegeldach-Skizzen nur als Stimmung nehmen. Ziegel gab es höchstens an einzelnen Großbauten.
  - Billiger Gewinn: niedrige Brüstungen auf den Dächern (Dtn 22,8 schreibt sie vor), einzelne Dachaufgänge, Tücher und Krüge auf den Dächern. Wenig Polygone, viel Glaubwürdigkeit.
- **Heiligtum:** Goldene Spitzen auf dem Dach (Bell. 5,224) als Glanzlichter. Das ist ein Gewinn über Licht, nicht über Detail.
- **Königliche Halle:** Bitte die Basilika-Form prüfen: Mittelschiff höher als die Seitenschiffe, mit Obergaden (Ant. 15,411–416). Aus V 0:12 und 1:19 liest sie sich als ein gleich hoher Block.
- **Antonia** (V 0:52, 1:00–1:08):
  - Josephus nennt vier Türme, den Südostturm mit 70 Ellen, die anderen mit 50 (Bell. 5,242). Im Modell wirken sie gleich hoch.
  - Treppen hinab zu den Hallen, auf denen Soldaten kommen (Bell. 5,243).
  - Nördlich liegt kein Wald mit Wiese, sondern Vorstadt und Becken (Bezetha, Struthion), weich im Dunst, weil die Lage unsicher ist.
- **Vor der Südmauer:** gepflasterter Platz mit Tauchbädern statt Rasen (Regie 5.1).

### S8 – Dunstfarbe und Grading (Paket C)
- Der rosa-violette Himmel ist Teil der Referenz Testfahrt 2 und bleibt.
- Aber die Hügel färben sich lachsrosa (V 0:18–0:27, 1:31–1:34), und das wirkt künstlich. Lösung: die Dunstfarbe vom Winkel zur Sonne abhängig machen, nahe der Sonne warm gold-weiß, abseits kühl blau-violett. Die Hügel bleiben erdig.
- Torgang und Kaiphas-Bild sind flach ausgeleuchtet. Wo es geht, Licht und Schatten trennen: Hallenschatten, Sonnenflecken, Randlicht.
- Die Totalen von oben (V 1:00–1:08) haben wenig Tiefe. Bitte 15–25 % Luftperspektive in der Ferne und eine dunklere Vignette am Bildrand oben.

---

## 4. SCHÖN (Endfassung)

### N1 – Bewegungsunschärfe und Supersampling
- Ohne Bewegungsunschärfe ruckeln schnelle Fahrten (V 0:50–0:53, 0:59–1:02).
- Vorschlag: je Bild 4–8 Teilbilder über einen 180°-Verschluss (1/60 s) akkumulieren, jedes mit einem Subpixel-Versatz. Das ergibt Bewegungsunschärfe und echtes Antialiasing zugleich und bleibt eine reine Funktion von t. Die Kosten steigen um den Faktor 4–8.
- Alternative nur gegen Flimmern: SCALE = 2 rendern und mit Lanczos auf 1080 verkleinern.
- Hinweis: Rückmeldung 25 sagte keine Bewegungsunschärfe. Gemeint war damals Unschärfe als Wisch, um Tempo zu verstecken. Ein dezenter 180°-Verschluss ist Kinostandard. Das entscheide ich mit Philipp, bitte erst nach Paket A und B.
- Filmkorn (kornS 0,022, jedes Bild neu) für Prüfversionen auf 0,012 senken. Das spart Bitrate, und Flimmermessungen bleiben aussagekräftig.

### N2 – Ton (nach CLAUDE.md erst am Schluss, hier nur der Plan)
- **Messung:**
  - Nur Sprecher, mono, 44,1 kHz.
  - Integriert −14,3 LUFS, Spitze −1,1 dBFS, LRA 3,5 LU. Für YouTube in Ordnung.
  - Zwischen den Sätzen fällt der Pegel auf digitale Stille (unter −45 dB, zum Beispiel V 0:28,4, 0:41,6, 0:47,7, 0:49,1, 1:06,9, 1:38,7). Es gibt weder Musik noch Geräusche.
- **Später:**
  - Raumton unter allem: Murmeln der Menge, Wind auf dem Dach, Schritte auf Stein.
  - In der Kammer Hall, ein dumpfer Türschlag mit Siegel auf *locked*, ein leises Rauschen in jeder Dunkelblende.
  - Beim Steigflug über dem Hof Priestertrompeten (belegt: Mischna Sukka 5,5, Tamid 7,3).
  - Ein tiefer Ton unter den Posten.
  - Stereo.
- Die Schnittpunkte von M5 und M6 jetzt schon so setzen, dass ein Ton darauf passt.

### N3 – Nahaufnahmen für Higgsfield (später, nur Vorschlag der Stellen)
1. T 26,7–27,4 *looking up*: Kaiphas' Hinterkopf mit Kopfbund hebt sich, Schulter und Schärpe, kein Gesicht.
2. T 33,3 *armed*: Stiefel des Postens auf dem Dachstein, der Speerschaft setzt auf.
3. T 40,9: Saum des Obergewands mit Schellen und Granatäpfeln.
4. T 43,96 *locked*: Siegel wird auf die Tür gedrückt.
5. T 57,86 *taxes*: Ein Denar fällt auf einen Wechseltisch. Das bereitet die Tempelreinigung vor.
6. T 63,16 *dressed*: Hand des Burghauptmanns zündet die Lampe vor dem Ornat an.
7. T 68,3 *Passover*: Vater mit Lamm auf den Schultern im Gedränge.
8. T 78,8 *freedom*: Hände im Gegenlicht nach oben, Rauch und Lichtstrahl.
9. T 83,7 *above their heads*: Helmsilhouette und Speerspitze gegen die Sonne, der Schatten fällt nach unten.

---

## 5. Neue Einstellungsfolge 0:00–1:27,6 (Zeit = Tonzeit = Videozeit)

| Zeit | Sprecher (Anker) | Bild und Kamera | Schlag / Änderung gegenüber deb0bdc |
|---|---|---|---|
| 0,0–1,6 | Monday morning in the temple (temple 1,64) | Flug in 50–55 m Höhe aus Südwest auf den Tempelberg, etwa 40 m/s, Gegenlicht, Rauch leuchtet. Abblende aus Schwarz höchstens 0,4 s. Reconstruction klein. | Neu: kein Vorlauf. Bild 1 ist schon ein Schaubild. |
| 1,6–3,6 | in Jerusalem (2,26) | Südmauer und Königliche Halle füllen das Bild. Hulda-Tore mit Strömen hinein, Robinson-Treppe belebt. JERUSALEM ab 0,4, THE TEMPLE · AROUND AD 30 ab 1,2. | Neu: Tore (M4). Kein Flimmern (M2). |
| 3,6–6,6 | the court is so packed (court 3,74, packed 4,62, barely 5,32) | Bei court über die Dachkante, der volle Hof öffnet sich. Bei packed Sturz im Bogen, bei barely Kopfhöhe 2,5 m in dichter Traube. | Neu: Sturz 3 s früher. Kein Dunstsprung. |
| 6,8–8,7 | pilgrims from all over the country | Gleitflug in Kopfhöhe, Familien, Trachten, Menschen kommen aus dem Treppenschacht herauf. | Leben statt Kreisringen (M4). |
| 9,2–12,4 | from Egypt, Syria, Rome (9,48 / 10,42 / 11,44) | Langsam auf 8 m steigen, nach Nordwesten drehen. Bernstein-Bögen im Himmel landen bei drei Gruppen, die aufblicken. | Bögen im Raum statt Kasten (S3). |
| 12,4–14,3 | in four days it's Passover (four 12,64, Passover 13,78) | Wochenleiste unten. Vorne zieht eine Familie mit Lamm durchs Bild. Leiste bis 14,6 wieder weg. | Leiste kürzer (S1), Lamm (S6). |
| 15,1–18,3 | at the edge of that court stands a man who isn't celebrating (edge 15,42, stands 16,30) | Sinken zum Hallenrand. Kaiphas im Hallenschatten von hinten, weißes Leinen gegen Dunkel, ein Strom zieht vor und hinter ihm vorbei. Kamera bremst bis fast zum Stillstand. | Kern-Fix M3. |
| 18,9–24,1 | his name is Caiaphas ... high priest (19,72 / 21,24) | Langsamer Bogen von etwa 50° auf Dreiviertel-Rückansicht, Pilger wischen durch den Vordergrund. Schild CAIAPHAS auf 19,72, HIGH PRIEST · AD 18–36/37 auf 21,24, 4 s. | Bewegung statt 8 s Standbild. |
| 24,6–26,2 | and he isn't looking at the pilgrims (25,64) | Alle Köpfe der Menge zum Heiligtum gedreht, er als Einziger anders. Schub an seiner Schulter vorbei. | Pilger sichtbar. |
| 26,7–29,9 | he's looking up at the roofs (up 27,38, roofs 28,56) | Über seine Schulter nach oben, Schärfe auf die Dachkante. Die Posten erscheinen erst jetzt, als Silhouetten gegen den hellen Himmel. | Enthüllung, vorher keine Posten im Bild. |
| 30,0–35,1 | all around the court ... soldiers ... armed Romans (29,98 / 31,88 / 33,32 / 34,54) | Kran auf Dachhöhe, Fahrt hinter der Postenreihe. Bei soldiers leuchtet die Reihe rot, bei armed enger Vorbeiflug, bei Romans Blick hinab in die Menge. ROMAN AUXILIARIES · War 2.224. | Zeile neu (S4), Posten mit Stiefeln und Helm (S5). |
| 36,0–39,5 | you can tell how things stand in this city just from his robes (city 37,64, robes 38,62) | Kaiphas unten finden, dann ruhig hoch über den Nordhof zur Antonia (eine Sekunde mehr). Der Südostturm am höchsten. | Reißschwenk entschärft (M5). |
| 39,5–43,4 | the sacred vestments ... aren't kept in the temple all year round (40,14 / 42,16) | Kammer, langsame Fahrt am Ornat, höchstens zwei Schilder, größer. | Lesbarkeit (S1). |
| 43,8–47,4 | they're locked away in the Roman fortress on the corner of the court (locked 43,96, fortress 45,18, corner 45,86) | Tür fällt mit Siegel ins Schloss, sofort rückwärts durch die Fensteröffnung hinaus, die Antonia an der Ecke des Hofs. | Keine 2 s Dunkel (M5). |
| 47,4–53,7 | seven days before each festival ... hands them back (47,44 / 50,02 / 52,64) | Hohe Schrägsicht, langsamer Orbit. Bernsteinweg Turm → Heiligtum und zurück. Leiste schmaler und tiefer, damit der Hof frei bleibt. Menge mit Quellen, Strömen und Zielen sichtbar. | Menge als Dichtefeld (M4). |
| 53,7–57,2 | that's how completely this country belongs to Rome (belongs 55,56) | Steigflug, das Modell geht in die Karte über. IUDAEA leuchtet rot. | Kanal-Signatur statt Kasten (M6). |
| 57,2–58,7 | Rome takes the taxes (taxes 57,86) | Denar fällt, Münzen ziehen nach Rom. | Schlag 1. |
| 58,8–61,0 | Rome decides who gets to be high priest (60,12) | Roter Bogen Caesarea → Jerusalem, VALERIUS GRATUS · AD 18. | Schlag 2. |
| 61,1–64,0 | and Rome decides when he's allowed to get dressed (dressed 63,16) | Harter Rhythmus-Schnitt in die Kammer: Siegel oder Lampe wird entzündet, auf der Silbe. | Schlag 3, kein Blinzeln. |
| 64,2–66,9 | and in this city of all places (city 64,80) | Aus der Kammer ins Licht: Schrägsicht von Südost, Goldfront in der Morgensonne (das jetzige Bild V 1:18–1:22 ist sehr gut). Belichtung steigt über 0,7 s. | Kein Blitz (M5). |
| 67,1–69,6 | they're about to celebrate Passover (Passover 68,28) | Gleitflug über die Osthalle hinab, Familien mit Lämmern zu den Ständen. | Zweite Wochenleiste gestrichen. |
| 69,6–74,9 | the festival that remembers how God freed the Jews from slavery in Egypt (freed 71,76, Egypt 73,70) | Kopfhöhe zwischen wiegenden Gruppen, Blick zur Sonne. Bei Egypt glüht der Bernstein-Bogen am Horizont auf. | Singen (S2), Bogen statt Kasten (S3). |
| 74,9–79,2 | 100,000 people ... singing about freedom (74,92 / 77,98 / 78,82) | Steigen auf 6–8 m, die Masse wird sichtbar, die Zahl steht im Raum. Bei freedom bricht ein Lichtstrahl durch den Altarrauch. | Licht-Schlag (M7). |
| 80,0–84,6 | with the soldiers ... standing right above their heads (soldiers 80,36, above 83,68) | Speerschatten liegen über der singenden Menge. Kran senkrecht an einer Säule hinauf, an der Dachkante Silhouette eines Postens gegen die Sonne. | Schlüsselbild neu (M7). |
| 85,4–87,6 | Caiaphas knows how that can end (Caiaphas 85,42, end 86,94) | Über die Schulter des Postens hinab, längere Brennweite. Kaiphas allein im Sonnenfleck, er blickt herauf. Auf end kühl und entsättigt. | Lesbar (M8), Brücke zu c01. |

---

## 6. Prüfliste vor dem nächsten Render (kurz)
1. Ton beginnt bei 0,12 s, keine Stille am Anfang. Länge 87,6 s.
2. Flimmerprobe JERUSALEM-Bild: Heiligtum unter 3 %, Südmauer unter 10 %. Dunst und Schatten ohne Sprung (Farbe des Ölbergs von Bild zu Bild höchstens 3 Stufen).
3. Kontaktbogen auf allen Ankerwörtern aus Abschnitt 5, ±0,15 s.
4. T 5,32: Kopfhöhe im Gedränge. T 16,3–25,6: Kaiphas größer als 120 px, mindestens 15 Gehende in seiner Nähe, kein Posten vor T 27.
5. Südtreppe mit Toren. Kein Strom durch Mauern. Kein Aufploppen an Tunneln und Toren (6-Bilder-pro-Sekunde-Ausschnitt).
6. Keine Schwarzphase über 0,3 s. Kein Anstieg aus Schwarz unter 0,5 s. Keine Bilddifferenz über 15 außerhalb der Wechsel.
7. Render auf Vast, Instanz danach zerstören, Vertragsnummer und Zerstörung bestätigen. Pushen unter dem gleichen Dateinamen. Im Bericht ehrlich sagen, was nur an Standbildern geprüft ist.

Bitte nach Paket A kurz melden, mit Commit, den Messwerten aus Punkt 2 und dem Kontaktbogen der Ankerwörter. Paket B und C folgen nach meiner Freigabe.
