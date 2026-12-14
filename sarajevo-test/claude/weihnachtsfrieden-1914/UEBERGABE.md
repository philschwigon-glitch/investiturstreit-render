# Übergabe „Weihnachtsfrieden 1914“ (Stand 14.12.) – für den nächsten Chat

Dieses Dokument reicht, um das Video ohne den bisherigen Chat weiterzuführen. Einzelheiten zu jeder Runde stehen in `CLAUDE.md` (gleicher Ordner),
die Lehren aus dem Kaiphas-Video in `../kaiphas-neu/CLAUDE.md`. Abschnitt 8 („Stand bei Übergabe“) wird als Letztes aktualisiert – dort zuerst lesen.

## 1. Auftrag und Rahmen
- Animiertes Geschichtsvideo (englischer Sprecher), ca. 33 min Sprecherdatei; fertig gebaut werden derzeit die **ersten 10 Minuten** (0–607,8 s).
  Danach folgt der Rest des Films in derselben Machart.
- Repository `philschwigon-glitch/investiturstreit-render` (öffentlich!), Branch `claude/sarajevo-1914-video-nxtfnk`. **Nur dort arbeiten, kein Pull Request.**
  Ein Stop-Hook verlangt, offene Änderungen zu committen und zu pushen; Zwischenstände als „in Arbeit/ungeprüft“ kennzeichnen.
- Ordner: `sarajevo-test/claude/weihnachtsfrieden-1914/` (`code/`, `quellen/`, `audio/`, `werkzeug/`, `ausgabe/muster/`).
- **Sprecher:** aktuell gilt die neue Datei „…komplett_v2…“ (1988,6 s). Sie liegt NICHT im Repository (nur im Arbeitsordner des alten Chats) –
  der Nutzer muss sie im neuen Chat noch einmal anhängen. Im Repository liegt die ältere `audio/Weihnachtsfrieden_1914_komplett_lille.mp3` (1987,0 s):
  bis 165 s gleich, 165–212 s neu eingesprochen (ein Satz zu den Stricken ergänzt), danach alles +1,58 s. Gerechnet wird mit **+1,6 s**.
  Vergleich zweier Sprecherdateien: `werkzeug/pruef/vgl.py ALT NEU` (Hüllkurven-Versatz) und `ffmpeg -af silencedetect=noise=-32dB:d=0.22`.
- Regeln des Nutzers, die immer gelten:
  - Kein Sprechertext wird gekürzt, nichts neu eingesprochen. Historisch korrekt geht vor Bildwunsch („ganz, ganz wichtig“); Annahmen in den Dateikopf / `quellen/annahmen-modell.md`.
  - Gewalt stilisiert und zurückhaltend, kein Blut.
  - Nichts Privates ins Repository, an externe Dienste oder in Commits. Hochgeladene Dateien des Nutzers nicht ins Repository.
  - Videos **nur auf Vast rendern**, lokal nur Standbilder, Bildfolgen, Zusammensetzen. Eigene Maschinen nach dem Lauf löschen und die Liste prüfen;
    **fremde Maschinen nie anfassen** (in der Liste steht dauerhaft eine fremde: `alarich-a1`).
  - Geheimnisse nie ausgeben; der Vast-Schlüssel wird vom Proxy eingesetzt („Bearer dummy“); Deploy-Schlüssel über die Kontovariable `RENDER_DEPLOY_SEED`. Kein SSH zu Vast.
  - Ton/Musik: nur als Hörseite zur Auswahl anbieten, erst nach seiner Wahl einbauen; Envato nur Suche und Links; erzeugte/lizenzierte Musik nicht ins Repository.
  - Ehrlich sagen, was nur an Standbildern/Messwerten geprüft ist (bisher wurde NIE ein Video in Bewegung gesehen und der Ton nie gehört).
  - Fertig Gerendertes sofort schicken (mit benannten Restfehlern), kurze Zwischenstände, einfache Sprache, klare Empfehlungen.

## 2. Was der Nutzer will (aus allen Rückmeldungen verdichtet)
1. **Kamera:** bewegt und filmisch, aber nie hastig – ihm wurde bei Fassung 11 „maximal schlecht“. Die ganz ruhige Fassung 12 (stehend + viele Überblendungen)
   war ihm an vielen Stellen wieder zu wenig. Gesucht ist die Mitte: die Fahrten von Fassung 11, **genüsslich langsam**. Zeit gewinnt man, indem Anflüge
   FRÜHER weit fortgeschritten sind und Wege zwischen zwei Haltepunkten zügig, die Haltepunkte selbst lang sind. So wenig Schnitte wie möglich;
   wo er einen Schwenk verlangt, keine Blende.
2. **Ortswechsel:** über die Karte, aber seit Runde 3 OHNE tiefes Hinein-/Herauszoomen: Karte leicht anzoomen (Ortsname, Strecke, **fahrendes Zugsymbol**),
   dann Szene weich einblenden; zurück genauso. Züge/Bewegungen auf der Karte immer zeigen, nicht nur Striche.
3. **Wenzl ist die Hauptfigur**: sofort erkennbar und sympathisch, in jeder Szene gleich (keine rosa Wangen, feineres Gesicht, blond, etwas kleiner/schmaler,
   Namensschild zeigt auf den Oberkörper). Der Zuschauer soll sich fühlen, als ziehe er selbst als Wenzl in den Krieg.
4. **Bedeutung zeigen, nicht nur das Gesagte bebildern**; Daten/Zahlen des Sprechers auch im Bild; im Hintergrund geschieht immer etwas; Liebe zum Detail.
5. **Atmosphäre** (vom Nutzer ausdrücklich verlangt, eigene Vorschläge erwünscht): Wenzls Augenhöhe/Blick, reagierende Gesichter, Farbverlauf über den Film
   (August warm → Oktober grau-grün → Belgien/Lille kalt, fast farblos), kleine Lebenszeichen (Atem, Glut, Regen, Dampf), fernes Geschützfeuer nur als weiches
   Flackern – „riesige orangene Blöcke“ waren ein Fehler. Unheimliche Stellen müssen „sitzen“.
6. **Logikfehler stören ihn sofort:** Löcher in Mützen, Haare durch Hüte, Arme durch Scheiben, schwebende Fahnen, Reiter ohne Beine, zuckende Gegenstände,
   Stift neben dem Heft, Sprecher schaut in die Kamera statt zu den Zuhörern. Vor jedem Render gezielt danach suchen.
7. Halbfertiges hilft ihm nicht, aber Fertiges will er sofort sehen. Für gezieltes Feedback: alle Fassungen nummeriert nebeneinander schicken (hat gut funktioniert).

Einzelrückmeldung der letzten Runde (welche Stelle aus welcher Fassung): `quellen/runde3-vorgaben.md` und Abschnitt 8.

## 3. Technik
- **Renderer** `code/drei.py` (moderngl, 4× MSAA; `SCALE=2` = 3840×2160). Jede Szene: `class Szene` mit `name`, `A0`, `DUR`, `frame(t)`;
  Aufruf `python3 code/<szene>.py video a b`. Stilmittel: `gemein.Kartenflug`, `karten.py` (gemeinsame Kartenstände, `zug_muenchen_lechfeld`, `zugsymbol`, `gleis`).
- **Szenenfolge (neue Zeiten):** `a_brief` 0 (76,2) · `c_aufbruch` 76,2 (75,8) · `e_lechfeld` 152,0 (51,2) · `f_fahrt` 203,2 (102,6) · `g_befehl` 305,8 (40,6) ·
  `w05_ypern` 346,4 (26,0) · `i_gheluvelt` 372,4 (95,8) · `j_rache` 468,2 (50,8) · `k_linie` 519,0 (88,8) → Ende 607,8.
  Module je Szene und ihre Abhängigkeiten: `CLAUDE.md`. Alte `w0*.py` = frühe Fassungen (Fassung 7), nur noch als Vorlage für Kameraführungen.
- **Prüfwerkzeuge** in `werkzeug/pruef/` (enthalten feste Pfade des alten Arbeitsordners – beim ersten Gebrauch anpassen):
  `szene_still.py MODUL ORDNER t1 t2 …` (Standbilder, aus `code/` starten) · `bogen.py` (Kontaktbogen) · `mess.py VIDEO START PRÄFIX [schritt]` (Ausreißer, Sprünge, dunkle Bilder, Bögen) ·
  `tempo.py VIDEO START` (Bildänderung je Sekunde) · `hol4k.sh BRANCH ORDNER SZENE START TEILE` (4K-Stücke holen, auf 1080p rechnen, messen).
- **Maß für Kamera-Hast:** mittlere Bilddifferenz aufeinanderfolgender Bilder bei 160×90 grau, 30 fps. Erfahrungswerte: stehend < 1, ruhige Fahrt 3–7,
  **Grenze Sekundenmittel 9, Einzelbild 12**; ab ~15 wirkt es als Reißschwenk (so war Fassung 11 an den kritisierten Stellen).
- **Vast-Ablauf:** Angebote `POST https://console.vast.ai/api/v0/bundles/` (Filter: 1 GPU ≥ 20 GB, ≥ 32 Kerne, `inet_up` ≥ 800, verifiziert, nicht Kalifornien/China – dort gab es Upload-Ausfälle).
  Miete: `bash werkzeug/vast-miete.sh ANGEBOT https://raw.githubusercontent.com/<repo>/<COMMIT>/sarajevo-test/claude/weihnachtsfrieden-1914/werkzeug/vast-lauf.sh '{"SZENEN":"name:dauer","TEILE":"8","ZIEL":"vast-weihnacht-N","CRF":"20","FRIST":"7200","SCALE":"2"}' LABEL 30 600`
  (erst committen und pushen – der Server klont den Branch). Protokoll: `bash werkzeug/vast-protokoll.sh ID n` (nach „Push“, „FERTIG“, „ALLES“, **„FEHLER Push“** suchen).
  Warten nur mit Hintergrund-Schleife (und diese beenden, sobald die Maschine gelöscht ist!). Löschen: `curl -X DELETE -H "Authorization: Bearer dummy" https://console.vast.ai/api/v0/instances/ID/`,
  Liste `GET /api/v1/instances/`. **ZIEL-Branches verbraucht bis `vast-weihnacht-43`; nächster: `-44`.** Eine Szene in 4K dauert 6–30 min.
- **Zusammensetzen:** Stücke je Szene mit `hol4k.sh` holen (rechnet 4K → 1080p; das mindert Flimmern), dann
  `ffmpeg -f concat -i liste.txt -i SPRECHER.mp3 -map 0:v -map 1:a -t <ende> -vf scale=1280:720:flags=lanczos -c:v libx264 -crf 23 -pix_fmt yuv420p -c:a aac -b:a 128k …`
  → Muster nach `ausgabe/muster/`, committen, dem Nutzer schicken. Nahtstellen danach messen (Differenz ≈ 0).
- **Arbeiten mit Helfern:** je Szene ein Unteragent mit eigenem Ordner; lokale Bilder nur hintereinander über eine Sperrdatei (`flock`), sonst stürzt der Container ab (15 GB RAM);
  Helfer machen kein git und keinen Videorender; ihre Berichte sind Rohmaterial – Bildbögen selbst ansehen. Gemeinsame Vorgaben in EINE Datei schreiben (Muster: `quellen/runde3-vorgaben.md`).
- **Platte:** Geholte Vast-Branches bleiben als Pakete in `.git` liegen (schnell > 10 GB). Abhilfe: Pakete ohne erreichbare Objekte löschen (mit `git show-index`/`git rev-list --objects --all` prüfen).

## 4. Lehren aus dem Weihnachtsfrieden-Video
1. **Hast misst man, man schätzt sie nicht.** Standbilder zeigen keine Übelkeit. Immer `tempo.py` am gerenderten Video; Grenzwerte siehe oben.
2. **Nie zwei Bewegungsarten gleichzeitig** (Zoom + Schwenk + Kippen) – eine Bewegung, lang ausrollend. Kartenflüge: Norden oben, ln(Abstand) monoton (PCHIP), `drei.ramp` ist schon weich.
3. **Flimmern** kam fast immer von deckungsgleichen Flächen (Wagenboden in der Wandebene, Schotter in der Dammkrone), selten von dünnen Linien.
   Abhilfe: Flächen trennen, nichts schmaler als ~1,5 Bildpunkte, ferne Schienen durch ein Band ersetzen, in 4K rendern und herunterrechnen. Prüfung: 12 Folgebilder, vergrößerter Ausschnitt.
4. **Renderzeit-Fallen:** `gemein.strich(..., luecke=…)` legt je Strich eine bildgroße Ebene an – im tiefen Kartenzoom zehntausende je Bild (20–50 s je Bild).
   Nur zeichnen, was im Bild liegt. Vor jedem Serverlauf Zeit je Bild an 5–10 Stellen messen (< 1,5 s lokal); ein Teilstück, das auf dem Server „steht“, sofort untersuchen statt warten.
5. **Übergaben** zwischen Szenen bildgleich bauen (gemeinsamer Kartenstand/Kamerawert) und nach jeder Änderung an einem Nachbarn neu vergleichen.
6. **Licht nie hart umschalten** (Leuchtkugel, Feuer): Richtung/Schattenkarte mit einblenden; mit `mess.py` nach Sprüngen suchen. Der Renderer nutzt nur 4 Lichter.
7. **Figuren:** ein Gangmodell (`leben._trap`), kleine Tritte beim Drehen, niemand gleitet oder „sitzt in der Luft“; Hände halten, was sie halten sollen; Köpfe/Arme nicht durch Wände/Scheiben;
   Mützen ohne Loch (`volk.landser`/`volk.unter_muetze`). Es gibt mehrere Figurensysteme (Graben, `volk`, `lechfeld.mann`, Abteil/Transport) – Korrekturen in ALLEN nachziehen.
8. **Vollständigkeit vor Geschwindigkeit, aber Fertiges sofort schicken.** Ein vergessener Hintergrundbefehl oder eine falsche „es läuft nichts mehr“-Aussage kostet Vertrauen: vor solchen Sätzen nachsehen.
9. **Vast:** Ausfälle beim Hochladen kommen vor – Laufskript wiederholt den Push dreimal; trotzdem Protokoll prüfen. Zwei Maschinen parallel sind billiger als Warten.
10. **Kartenbilder im tiefen Zoom sind leer** – nicht lange dort stehen; lieber früh überblenden.
11. **Ton fehlt völlig** (keine Geräusche, keine Musik) – größter offener Hebel für die Atmosphäre; dem Nutzer als Hörseite anbieten, nichts ungefragt einmischen.

## 5. Lehren aus dem Kaiphas-Video („Jesus-Video“, `../kaiphas-neu`)
- Vorgehen, das sich bewährt hat: Drehbuch freigeben lassen → Look-Standbilder → Musterminute → erst dann der Rest am Stück; Musik/Geräusche und 4K ganz am Schluss.
- EIN Hauptmodell, klug wiederverwendet; Lupen (`blase.py`/`innen.py`) für Innenräume und Nahes am selben Ort; Text im Bild nur zum Benennen, jede Einblendung aufs Wort.
- Übergänge ohne Blende: jede Szene endet auf der Anfangskamera der nächsten (gemeinsame Konstanten); Abhängigkeiten zwischen Szenen aufschreiben.
- Flimmern an Wänden kam von der wandernden Sonne (Schattenkarte springt): **Sonne steht still, solange das Modell nah zu sehen ist.** Steinfugen über die Bildpunktbreite mitteln.
- Stufenlose Posen (`pose_misch`, `PosenFolge`, `netz_misch`) statt harter Posenwechsel; Mengen wiegen sich; ferne Mengen als Menschenform statt Klötze; nichts steht auf Wegen.
- Speicher je Szenenprozess messen (bis 6 GB); 4K-Stücke unter 100 MB je Datei halten (mehr Teile oder höherer CRF).
- Musikmischung als Plan + Skript (`plan.json`, `mischen.py`, EBU-R128-Einpegelung je Abschnitt) – so lässt sich jede Lautstärke später in Minuten ändern. Der Nutzer hört Lautstärken sehr genau (±2 dB).
- Der Nutzer ändert auch am fertigen Film noch Sprechertext (neue MP3): immer zuerst alt/neu vergleichen, nur die betroffenen Szenen neu bauen, unveränderte 4K-Stücke wiederverwenden.
- Offen im Kaiphas-Video (vom Nutzer am 14.12. beauftragt, siehe Abschnitt 8): Lupe „heilige Gewänder in der Antonia“ bei 0:45, ruckartigeres Tischumwerfen um Minute 8,
  Tür-Durchdringung bei 17:16, neuer Petrus-Schluss zur neuen Sprecherdatei (30:12 statt 29:36), Fassung OHNE Hintergrundmusik in 4K.

## 6. Fassungen, die der Nutzer kennt (alle in `ausgabe/muster/`)
1–3 `w01_brief*` (0–1:16) · 4–5 `w01_w02_v4/v5` (0–3:02) · 6–7 `w01_w08_v6/v7` (0–10:06; **Fassung 7: beste Kameraführung in München 2:04–2:26**) · 8 `blockE_v1` ·
9 `…0-10min_schleife3` · 10 `…0-2min32_vorab` · 11 `…0-5min04_neu` (bewegte Kamera, zu hastig, aber viele Fahrten „besser“) · 12 `…0-5min04_ruhige_kamera` (ruhig, viele Blenden; Meldetisch/Bahnsteig 1:32–1:36 und Lechfeld „richtig stark“).
Code von Fassung 11: Commit `42c1df2`; von Fassung 12: Commit `0e113df`.

## 7. Offene Entscheidungen beim Nutzer
- Schreiber im Abteil („a man from the 1st company“): Drehbuch verlangt bis 24:08 kein erkennbares Gesicht; nach seiner Rückmeldung sieht er jetzt dem Hitler von 1914 ähnlich (Scheitel, Schnurrbart), bleibt unbenannt. Er hat nicht entschieden.
- Geräusche/Atmo/Musik: noch keine Hörseite angeboten.
- Wie viele Überblendungen er in der Zugfahrt akzeptiert, zeigt erst die nächste Fassung.

## 8. Stand bei Übergabe
(wird als Letztes ausgefüllt)
