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

## 8. Stand bei Übergabe (14.12., früher Morgen)
**Runde 3 = 0–10:07 mit neuer Sprecherdatei, alle neun Szenen neu gebaut und in 4K gerendert.** Alles nur an Standbildern und Messwerten geprüft.
Fassung für den Nutzer: `ausgabe/muster/weihnachtsfrieden_0-10min07_runde3_720p_mit_ton.mp4` (falls die Datei fehlt: aus den Branches unten neu zusammensetzen, siehe Abschnitt 3).

| Szene | Zeit | 4K-Stücke auf Branch | Messung (mittl./max. Bildänderung) | Bekannte Schwächen |
|---|---|---|---|---|
| `a_brief` | 0–76,2 | `vast-weihnacht-50` (8 Teile; `-45` hat ein defektes Stück 4) | siehe unten | Bild Attentäter/Opfer bei „Five weeks ago in Sarajevo“ (Wunsch des Nutzers) nicht geprüft; Vögel picken – nicht geprüft |
| `c_aufbruch` | 76,2–152,0 | `vast-weihnacht-51` | siehe unten | **Schwenk Wenzl→König 144–149 s über der Grenze** (Sekundenmittel bis 13, lokal gemessen); Wenzls Gesicht bei 141 s unter dem Mützenschirm (Kamera tiefer legen); König nur ~0,3 s in Ruhe nah; bei 150,5 s liegen Gleis/Zugsymbol schon über dem noch sichtbaren Hof |
| `e_lechfeld` | 152,0–203,2 | `vast-weihnacht-47` | 1,66 / 11,1 | Gerücht-Zeichnung schlicht; schwarze Augen der Zuhörer und Fahnenträger-Hände nicht gezielt geprüft |
| `f_fahrt` | 203,2–305,8 | `vast-weihnacht-44` | 2,16 / 20,0 bei 221,6 (gewollt schnelle Fahrt Wagen→Wagen, ~0,3 s) | Lille-Bauten vereinfacht/teils angenommen; Flackern sehr dezent; Schreiber im Abteil (offene Entscheidung, Abschnitt 7) |
| `g_befehl` | 305,8–346,4 | `vast-weihnacht-46` | 1,34 / 7,9 | Flackern 306–307 s als flache helle Ellipsen; Vorleser im Schulterblick klein; Zeitung verdeckt Laternenträger |
| `h_lage` (neu, ersetzt `w05_ypern`) | 346,4–372,4 | `vast-weihnacht-46` | 0,39 / 1,4 | Karte flächig, Ortsnamen klein; „TO THE SEA“ überlappt „DUNKIRK“ bei 364 s |
| `i_gheluvelt` | 372,4–468,2 | `vast-weihnacht-46` | 1,59 / 10,4 | komplett neu auf Augenhöhe; Übergabe zu `j_rache` über Abblende (nicht bildgleich) |
| `j_rache` | 468,2–519,0 | `vast-weihnacht-44` | 1,54 / 7,7 | Bäume im Dorf sommergrün; Zahlen 3 000/725/1 400 und Todestag Oberst List gegen Quellen prüfen |
| `k_linie` | 519,0–607,8 | `vast-weihnacht-44` | siehe unten | Nacht recht hell-blau; schwebender Eimer bei ~582 s; Wenzl-Haar im Profil grob |

Ergänzende Messwerte und der Zustand der Musterdatei: siehe „Nachtrag“ am Ende.

**Was vom Feedback des Nutzers (Runde 3) noch NICHT sicher erfüllt ist** – beim nächsten Durchgang gezielt prüfen:
Anfang exakt wie Fassung 11 bis Sekunde 14; pickende Vögel mit Anlass; Stadtfahrt 44–46 s „genüsslich“, länger auf MOBILIZATION; Sarajevo-Bild bei 56 s;
Gewehr zuckt (2:48); Stockgesten des Lehrers am Schild „Der Feind“; sechs Fahnenträger halten den Mast (3:02); gleichmäßiges Einsteigen (3:28);
Kartenwechsel der Zugfahrt ohne tiefes Zoomen; Wenzl in allen Szenen gleich (jeder Helfer hat ihn selbst nachgebaut: 1,64–1,69 m, Strähne, keine Wangen – nebeneinander vergleichen!).

**Nächste Schritte für den neuen Chat**
1. Dem Nutzer die Runde-3-Fassung zeigen (falls noch nicht geschehen) und sein Feedback abwarten.
2. Schwenk Wenzl→König lösen (Vorschläge des Helfers: früher beginnen, König halbnah aus Wenzls Schulterhöhe statt Nahaufnahme).
3. Geräusch-/Atmo-Hörseite anbieten (größter Hebel für die Atmosphäre).
4. Danach Minute 10–33 in derselben Machart; nächste Szene beginnt bei 607,8 („in the trench there's one rule“) und muss aus Schwarz aufblenden.

**Technisches zum Weiterarbeiten**
- ZIEL-Branches verbraucht bis `vast-weihnacht-51`; nächster: `-52`.
- Vast-Stolpersteine dieser Nacht: (1) ein Teilstück wurde defekt hochgeladen („moov atom not found“) – nach dem Holen JEDES Stück mit `ffprobe` zählen (Bilder = Dauer × 30);
  (2) `karten.gleis` zeichnete im tiefen Kartenzoom hunderttausende Schwellen (330 s je Bild) – behoben, aber: **vor jedem Serverlauf die Zeit je Bild über die ganze Szene stichprobenartig messen, besonders in Kartenblenden**;
  (3) nach „ENDE“ startet der Container das Skript neu und meldet „FEHLER Klon“ – harmlos; (4) eine Maschine in Belgien erreichte GitHub nicht.
- Die Helfer-Kontexte, Bildbögen und Sicherungen lagen nur im Arbeitsordner des alten Chats und sind weg. Alles Wesentliche steht in den Dateiköpfen der Szenen und hier.
- Eigene Vast-Maschinen des alten Chats sind gelöscht (Liste geprüft); `alarich-a1` ist fremd.

## Nachtrag (Endstand der Nacht 14.12.)
- Musterdatei liegt vor und ist dem Nutzer geschickt: `ausgabe/muster/weihnachtsfrieden_0-10min07_runde3_720p_mit_ton.mp4` (607,8 s, 720p, Ton = neue Sprecherdatei v2, 96 MB).
- Messwerte der fehlenden Zeilen: `a_brief` 3,04 / 25,8 bei 24,63 s (Abblende wie bisher) · `k_linie` 1,51 / 10,8 bei 572,6 s · `c_aufbruch` 3,43 / 17,5 bei 104,57 s (Zeitstrahl auf dunklem Grund, kein Fehler).
- **`c_aufbruch`, Schwenk Wenzl→König am fertigen Video gemessen: Sekundenmittel 143 s: 10,6 · 144 s: 15,5 · 145 s: 12,7 · 146 s: 11,3 · 147 s: 11,0 · 148 s: 12,6 – deutlich über der Grenze 9.** Das ist die erste Baustelle der nächsten Runde.
- Nahtstellen (Bilddifferenz über die Szenengrenze): alle ≤ 2,7, außer **468,2 s (i_gheluvelt → j_rache): 20,9** – `i` endet im dunklen Kartenton, `j` beginnt in Schwarz; als kurzer Helligkeitssprung sichtbar. Beheben: `i` ganz nach Schwarz abblenden oder `j` aus demselben Ton aufblenden.
- Keine Ausreißer (Einzelbild weicht von beiden Nachbarn ab) in allen neun Szenen.
- Weitere Vast-Lehre: Der c_aufbruch-Lauf hing zuerst über eine Stunde an EINEM Teilstück (Ursache `karten.gleis`, behoben). Regel: Bleibt ein Teilstück stehen, während die anderen fertig sind, sofort lokal die Zeit je Bild in diesem Abschnitt messen.
- ZIEL-Branches verbraucht bis `vast-weihnacht-51`; alle Maschinen des alten Chats gelöscht.

## Runde 4 (14.12. abends, neuer Chat) – zwei Fehler aus Video 13 behoben, NOCH NICHT gerendert
- **Stand:** Code geändert und lokal gemessen (Standbilder + Bild-für-Bild-Messung), aber kein Vast-Lauf: das Vast-Guthaben war leer (Kontostand −0,16 $),
  und die Sprecherdatei v2 lag im neuen Chat noch nicht vor. Sobald beides da ist: `c_aufbruch` und `j_rache` auf `vast-weihnacht-52` rendern, Stücke zählen,
  am Video mit `tempo.py` nachmessen, neu zusammensetzen (übrige Szenen aus den Branches in Abschnitt 8).
- **a) Wenzl → König (`c_aufbruch`, 141,8–150,0):** statt des Schwenks dicht an den Reihen EINE Kranfahrt: hoch über den Hof (Meer der Mützen), hinüber, hinunter zum König
  (halbnah von vorn, 6,5 m, kein Fahnenmast davor; er steht ab ~148,9 ruhig im Bild). Karte erst ab 150,3 (vorher 149,6). Lokal gemessen: Sekundenmittel höchstens 6,5
  (vorher lokal 13,1 = am Video 15,5). Übergabe 152,0 zu `e_lechfeld` weiter bildgleich (0,16).
- **b) 468,2 (`i_gheluvelt` → `j_rache`):** `j_rache` blendet jetzt aus dem letzten Bild von `i_gheluvelt` auf (`data/i_gheluvelt_ende.png`) statt aus Schwarz. Naht 0,6 (vorher 20,9).
  Wird das Ende von `i_gheluvelt` geändert, die Datei neu erzeugen.
- **Lehren:** (1) Ein Schwenk oder eine Fahrt DICHT an Figurenreihen ist nicht unter die Grenze zu bringen, egal wie man die Zeit verteilt – jede Variante kostete in Summe
  60–90 (Bildänderung × Sekunden) für ~8 s. In der Höhe (15 m) kostet derselbe Ortswechsel die Hälfte. Also: Ortswechsel innerhalb einer Szene über die Höhe führen.
  (2) Werkzeug `werkzeug/pruef/hast.py MODUL a b`: rendert lokal Bild für Bild (ca. 1 s je Bild) und gibt Sekundenmittel/Spitze aus – vor dem Serverlauf benutzen.
  Lokal misst etwa 0,85 des Werts von `tempo.py` am fertigen Video; lokal also höchstens ~7 anpeilen. (3) Gleichmäßiges Tempo: Kosten je Wegmarke messen und die
  Zeit so verteilen, dass die Bildänderung konstant bleibt (`WARP_T/WARP_U` in `c_aufbruch.py`). Nur mit echten Bildschritten messen – große Schritte messen zu wenig.
- Bekannte Kleinigkeit: bei ~145,6 s ragt unten kurz ein berittener Offizier ins Bild (die Kamera zieht über ihn hinweg).

### Runde 4 gerendert (14.12., 14:50)
- `c_aufbruch` und `j_rache` in 4K auf **`vast-weihnacht-52`** (je 8 Teile, Bildzahlen geprüft; Lauf 17 min, Maschine gelöscht). Nächster ZIEL-Branch: `-53`.
- Fassung für den Nutzer (Video 14): `ausgabe/muster/weihnachtsfrieden_0-10min07_runde4_720p_mit_ton.mp4` (18 234 Bilder, 607,8 s, Ton = Sprecherdatei v2).
- Am Video gemessen: Kranfahrt 141–149 s Sekundenmittel höchstens 7,2, Einzelbild höchstens 7,9 (vorher 15,5). Naht 468,2: 0,8 (vorher 20,9). Alle anderen Nähte 0,0.
- **Weitere Sekunden über der Grenze 9 (unverändert aus Runde 3, noch NICHT behoben, dem Nutzer gemeldet):** `a_brief` 39–44 s (10,0–12,1) und 47–50 s (11,9–13,0);
  `c_aufbruch` 88 s (9,2); `e_lechfeld` 171 s (9,7); `f_fahrt` 221 s (10,5) und 227 s (10,1); `i_gheluvelt` 412 s (9,1) und 422 s (9,5).
- Die Sprecherdatei v2 liegt nur im Arbeitsordner des Chats (nicht im Repository); ihr Ton ist mit dem in Video 13/14 identisch.

## Runde 5 begonnen (14.12., 16:10): Bewegungstest

- Rückmeldung zu Video 14: `quellen/rueckmeldung-video14.md` (5/10; Logikfehler, Gehbewegung, Details, Ort auf der Karte, mehr Wenzl-Sicht; Übergang bei Sekunde 50 NICHT umbauen).
- `code/innen.py`: neuer Gang („Gang 2“, Schalter `I.GANG2`, alt mit Umgebungsvariable `GANG_ALT=1`): Fuß rollt ab, Becken dreht, Schultern gegenläufig, Arme schwingen mit Beuge.
  Gilt für ALLE Szenen mit `figur(walk=…)` – die Szenen sind damit noch NICHT neu gerendert.
- `figur(halt=(links, rechts))`: Griffpunkt im Rumpf. `lechfeld.landser("schulter")`: Gewehr liegt auf der linken Schulter, linke Hand am Kolben.
- `code/x_gangtest.py`: 12-s-Test (0–6 s alt neben neu, Wenzl, Zivilist; 6–12 s Marsch mit Gewehr). Gerendert auf `vast-weihnacht-53` (4 Stücke, 360 Bilder),
  1080p in `ausgabe/muster/bewegungstest_gang_alt-neu_1080p.mp4`. Nur an Standbildern geprüft. Nächster freier Zielbranch: `vast-weihnacht-54`.
- Offen: Freigabe des Gangs durch den Nutzer; dann Musterminute 2:04–3:25, Lageplan-Einblendung, Fehlerliste (Baumstamm/Markise, Gewehre aus dem Nichts 2:50, Marsch 6:31).

## Runde 5: echte Bewegungsaufnahmen (14.12., 18:00)

- Rückmeldung zum ersten Bewegungstest (gerechneter „Gang 2“): „passt mir überhaupt gar nicht“ – der Nutzer will echte menschliche Bewegungsmuster aus einer Bibliothek.
- Umgesetzt: CMU-Motion-Capture-Datenbank (frei auch für kommerzielle Nutzung; `quellen/mocap-quelle.md`). `werkzeug/mocap_prep.py` -> `data/mocap.npz`;
  `code/mocap.py` (`pose`, `weg`, `dauer`); `innen.figur(pose=…)`; `walk=` nimmt für `tempo` walk/jog/fast von selbst die Aufnahme (`I.MOCAP`, aus mit `MOCAP_AUS=1`);
  `I.zyklus()` liefert dann die natürliche Schrittlänge der Aufnahme (gehen 1,49 m, joggen 2,27 m, rennen 2,61 m bei 1,75 m). Szenen mit fest eingetragener Zykluslänge
  (z. B. `d/1.44`) müssen bei der Überarbeitung auf `I.zyklus()` umgestellt werden. Fuß am Boden gemessen: wandert beim Gehen < 1,5 cm.
- Rohdateien liegen nur im Arbeitsordner (Abbild `raw.githubusercontent.com/una-dinosauria/cmu-mocap/master/data/NNN/NN_MM.bvh`, Verzeichnis `cmu-mocap-index-text.txt`).
- Zweiter Test: `vast-weihnacht-54` (6 Stücke, 540 Bilder) -> `ausgabe/muster/bewegungstest2_echte_bewegung_1080p.mp4`. Nächster Zielbranch `-55`.
- Offen: Urteil des Nutzers; Aufnahme „marsch“ (20_06, 0,95 m/s) noch ungenutzt; Tragen/Hinken/Stolpern/Kriechen bei Bedarf nachladen; Tiere haben keine Aufnahmen.

## Runde 5: Muster 1:16–3:23 (14.12., 18:10)

- Nutzer zum zweiten Bewegungstest: „damit sieht es viel besser aus“ -> Auftrag: 60–120 s im neuen Stil. Gerendert: `c_aufbruch` + `e_lechfeld` auf `vast-weihnacht-55`
  (je 8 Stücke, 2274 + 1536 Bilder, keine Ausreißer). Datei: `ausgabe/muster/weihnachtsfrieden_1min16-3min23_runde5_1080p_mit_ton.mp4` (127,0 s, Sprecher v2 ab 76,2 s).
  Nächster Zielbranch `-56`. Die übrigen Szenen sind NICHT neu gerendert (alte Gangart, alter Baumbestand in `a_brief`).
- Neu: `lechfeld.mann()` geht mit der Aufnahme (auch `fein=True` = runder, `nimmt=0..1` = Gewehr vom Tisch nehmen und schultern; stehend mit Gewehr = „Gewehr über“);
  `leben.am_tisch()` (Vorderster der Schlange tritt an den Tisch, nimmt, schultert, geht ab); `schwandorf.wandfern()` (Bäume nachträglich ausgesiebt, Zufallsfolge unverändert),
  Linde und Laterne am Markt versetzt/entfernt; `lageplan.py` (`drauf(im, ort, a, t, ecke, unter)`), eingehängt in `c_aufbruch.frame` und `e_lechfeld.frame`;
  `W.kol_gewehr` (Anmarsch ohne Gewehr).
- Gemessen (tempo): über 9 nur 87–88 s (9,1/9,0) und 171 s (9,8) – wie bisher.
- Bekannte Mängel: Lageplan überdeckt 163–165 s die Beschriftung der 40-km-Karte (im Lechfeld dort nach links oben legen oder ausblenden); bei ~168 s läuft eine
  Mengenfigur nah vor Wenzl durchs Bild; Gesichter/Hände unverändert; Kolonne = eine Aufnahme im Gleichschritt.

## Runde 5b (14.12.): Muster 1:16–3:23 nach Rückmeldung „mach das“ + Flimmern bei Sekunde 51
- Datei `ausgabe/muster/weihnachtsfrieden_1min16-3min23_runde5b_1080p_mit_ton.mp4` (127,0 s, 3 810 Bilder). c_aufbruch aus `vast-weihnacht-58`, e_lechfeld aus `-57`. Nächster ZIEL-Branch: `-59`.
- Neu: Hände mit Fingern (`innen._hand`, `HAND`), Blick über Wenzls Schulter an der Gewehrausgabe (`e_lechfeld.POV`), Stehende wiegen sich nach CMU 77_02 (`leben.wiegt`),
  Mengenfiguren nicht direkt vor einer Kamera auf Augenhöhe, Lageplan-Schrift, Messwerkzeug `werkzeug/pruef/flimmer.py`.
- Flimmern Schulhof: Hauptursache waren die 3 000 winzigen Figuren (feines Muster) -> aus der Ferne ruhige Fläche je Block (`muenchen.m_teppich`); dazu Zaun-Ausblendung und feste Schattenkarte.
  Maß bei Clip-Sekunde 51: 3,19 -> 2,25. Rest: Fensterkanten, die mit der Kamera wandern. LEHRE: erst Flimmerkarte ansehen, dann beheben.
- `vast-lauf.sh` prüft jetzt jedes Stück mit ffprobe und rendert kaputte einzeln neu (Lauf `-56` lieferte 3 Stücke ohne Dateikopf; Maschinen mit ≥ 96 GB RAM nehmen).
- Offen: Gesichter, Schlangenfiguren noch einfacher Typ, zweite Wenzl-Einstellung (Stricke), Prüfung auf Durchdringung/leere Hände, Kolonne im Gleichschritt, übrige Szenen neu rendern.

## Runde 6 – drei Minuten in der stärksten Fassung (1:16–4:18)

Ausschnitt: Filmzeit 76,2–258,8 s (c_aufbruch ganz, e_lechfeld ganz, f_fahrt 0–55,6 s). Lauf: `vast-weihnacht-61`.

Neu gegenüber Runde 5b:
- Licht: Schattierung in Ecken und unter Figuren (`AO_FS` in `drei.py`, Schalter `AO=0`).
- Figuren: Körperform mit Schultern/Taille (`KOERPER2`), Hände mit Fingern (`HAND`), Augen/Lider/Lippe (`GESICHT2`), Wartende wiegen leicht (Aufnahme `stehen`).
- München: Podest ohne Stufe (flimmerte), ruhige Decke über fernen Blöcken (`m_teppich`), Hof mit Kies, Spuren, Turngerät, Brunnen, Bänken (`m_hof`, ANGENOMMEN).
- Einblendung „CAPS INSTEAD OF HELMETS“ als Bild (`helmbild.py`).
- Ortskarte in der Ecke in allen Szenen ab c_aufbruch, eine Zeile, ohne Namen (`lageplan.py`).
- Blick über Wenzls Schulter bei der Gewehrausgabe (e_lechfeld, 167,7 s).
- Aachen: Flur, Hecken, Feldweg (`reise.py`, ANGENOMMEN).
- Lautsprecher für den König: bewusst keiner, 1914 gab es keine Beschallungsanlagen.
- `vast-lauf.sh` prüft jedes Teilstück und rendert kaputte neu. Maschinen mit mindestens 96 GB Arbeitsspeicher nehmen.
- Prüfwerkzeuge: `werkzeug/pruef/flimmer.py`, `werkzeug/pruef/flaechen.py`.

Offen: Szenen vor 1:16 und nach 4:18 sind nur automatisch angepasst, nicht auf die Kritik zu Video 14 überarbeitet (Schüsse, Stürze, Tiere, Landschaft). Hast leicht über der Grenze bei 87–88 s und 171 s. Kolonnen laufen im Gleichschritt.

## Runde 7 (15.12.): Köpfe ohne Gesicht, neuer Look – NUR an Standbildern, nichts gerendert
- **Vorgabe des Nutzers:** Köpfe ohne Gesicht (Variante B, wie beim Jesus-Video). NICHT rendern, bis die drei Minuten 1:16–4:18 an Standbildern „bestmöglich“ sind und er die Bilder freigibt.
- `code/kopf.py`: Kopfmodul (geformter Kopf, Haar, Ohren, Mütze). Standard = ohne Gesicht (`OHNE`); `GESICHT_MIT=1` zeigt die verworfene Fassung mit Gesicht. `front.augen` und `front.wenzl_zuege` zeichnen dann nichts mehr (auch keine Augenpunkte bei fernen Figuren). Wenzl erkennt man am blonden Haar.
- `code/natur.py` (neu): `baum`, `pappel`, `busch`, `hecke`, `ballen` – weiche Kronen mit Farbverlauf. Angeschlossen in `schwandorf.laubbaum`, `reise.baum/pappel`, `lechfeld.baum` (laub/klein/jung), `umland.land` (Hecken), `bauten.obstbaum`, `abschied` (Pappeln). Die alten Zufallszahlen werden weiter verbraucht, damit alle Orte gleich bleiben.
- `code/drei.py`, Schalter `LOOK` (`LOOK_ALT=1` = wie vorher): Bodenkorn nur auf großen Netzen (> 60 m, `R._korn`), Bewuchs kräftiger gefleckt, Himmelslicht am Rand, Sonne/Hof und weiche Wolken im Himmel (`env["wolken"]`, `env["wgrau"]`, sonst automatisch nach Sonnenstärke), Dunst leuchtet zur Sonne, milde Farbstimmung (`R.grade`), `R.dampf()` = Rauchballen mit weichem Rand. `heimat.wolken`/`reise.wolken` liefern nur noch einen unsichtbaren Platzhalter.
- `heimat.bau`: Fassaden mit spiegelndem Glas, Fensterkreuz (14 cm), Fensterbank, Sockel, Gesimsen. `abschied`: Bahnsteig aus Platten, Bänke, Laternen, Gepäck. `reise`: Schleppzug auf dem Rhein weiter draußen (`SCHLEPP_Y`).
- AO blendet mit der Entfernung aus (schwarzer Kasten beim Schwandorf-Zoom behoben); `c_aufbruch`: Kamera steigt von Wenzl nur noch auf, weiche Blende zum König; Ortskarte nur ~7 s am Anfang eines Orts.
- **Beim nächsten Render prüfen:** Flimmern der Fensterkreuze aus der Ferne, Hast an der neuen Königs-Einstellung (148 s) und am Rhein (221/227/243 s), Bodenkorn bei Fahrt. Nächster ZIEL-Branch: `vast-weihnacht-62`.
- **Offen:** Rhein/Abteil/Feldgottesdienst kaum verändert; stehende Figuren steif, Kolonne im Gleichschritt; Zivilisten haben noch den alten runden Kopf; Szenen vor 1:16 und nach 4:18 nur automatisch mitgezogen.

## Runde 7b/7c (15.12.): alle Kategorien für 1:16–4:18 – weiter NUR Standbilder, nichts gerendert
- **Auftrag des Nutzers:** alle Kategorien (Oberflächen, Rauch/Feuer, Fahrzeuge, Gebäude, Figuren-Bewegung, Mengen, Tiere, Landschaft, Kamera/Bildaufbau, Karten, Regie, Bildruhe, Farbe, Licht, Schatten …) auf ein starkes Niveau bringen, ERST DANN rendern.
- `drei.py`: Putz/Ziegelreihen/Gewebe im Shader (7b); Fensterglas spiegelt Himmel (`Geo.quads`, erkennt dunkle senkrechte Flächen); Bodenkorn im flachen Blick schwächer (sah nach Wischer aus);
  **Wasser** (`R.draw(mesh, wasser=t)`: Wellen, Himmelsspiegelung, Sonnenglanz – die Eckenfarbe trägt die Uferspiegelung); `R.schein(p, r, col, a)` = Lichthof um Lampen (nach den festen Dingen zeichnen).
- `bahn.py` (neu): EINE Lok für alle Orte (`bahn.lok`), Speichenräder/Kuppel-/Treibstangen drehen mit dem Weg (`bahn.Fahrwerk(R).zeichne(M0, weg)`), `wagen_zier` (Puffer, Achslager, Federn, Lüfter, Griffe, Schrägstreben).
  Angeschlossen: `reise._lok/_wagen/_gwagen/_gwagen_zu`, `transport.Transport` (Weg = −x der Lokspitze), `leben.lok` (`LOK_M`), `abschied` (Bahnhof, Strecke). Vorbild der Lok ist ANGENOMMEN (siehe Dateikopf).
- `reise.haus`: Fenster mit Gewände/Bank/Läden, Tür, Sockel, Kamin, Giebelfenster; Rhein: Wasser als eigenes Netz (`m_wasser`), Kirche mit Fenstern/Uhr/Kreuz, knollige Kronen (`_kugel`), feinere Dunstlagen. Lechfeld-Orte nutzen `reise.haus`.
- `verladen.py`: Laterne mit Glas und Dach (`_laterne`), Lichthöfe. `umland.Rheinleben`: mehr Winkende am Leinpfad, Gänse. `muenchen._platte`: ferne Mengen als Kopfreihen. `lechfeld.kolonnen`: drei Schrittgruppen.
- **Beim nächsten Render zusätzlich prüfen:** Wasserglanz (Flimmern?), Speichenräder in der Ferne, Fenstergewände/Läden aus der Ferne, Renderzeit je Bild (Fahrwerk wird je Bild neu gebaut).

### Runde 7d (15.12.): Kategorien-Durchgang 76,2–258,8 s, weiter nur an Standbildern
- **Rhein-Ankunft:** Landepose des Kartenflugs neu (`f_fahrt.py`, Schlüssel `rued` 217,6/219,2): Denkmal, Ort, Zug und Fluss in EINEM Bild, solange der Sprecher das Denkmal nennt (Film 217,2–220,5 s); Schild entsprechend früher.
- **Bahnhof Schwandorf:** `schwandorf.baeume_ohne()` räumt Stadtbäume aus der Bahnsteigzone; winkende Arme rund; Pflaster/Wiesen ruhiger. `schwandorf.licht()`: die warme Abend-Aufhellung gilt nur noch bei tiefer Sonne (bei 48° färbte sie Wiesen gelbgrün, Pflaster weiß).
- **Freie Strecke (104,5–108,4):** eigenes Licht `abschied.strecke_licht()` (Septembermittag, Schatten der festen Dinge), schmale Gewanne mit Reihen, Getreidehocken, Vieh im Vordergrund, Heckenstreifen dort geräumt (`umland.land(verbot=…)`), Rauchfahne aus 120 unregelmäßigen Ballen.
- **Lechfeld Tag:** Sonne höher (lange Baumschatten lasen sich als Schlieren).
- **Aachen:** Flur 28° gegen die Bahn gedreht und an der Bahn fein gerastert (1,25 m, 4 cm über dem groben Boden), Ackerreihen, Körnung; Hecken aus `natur.busch`. Güterwagen aus Brettern (`reise._bretter`). Kaminrauch am Rhein (`reise.kaminrauch`).
- **Karte:** Flüsse bekommen im tiefen Zoom Breite und runde Bögen (gedeckelt, weil die Flussdaten grob sind). Overpass bricht über den Proxy weiterhin ab.
- **Lehre:** Grelle Farben kamen fast nie aus der Grundfarbe, sondern aus dem Licht (Aufhellfaktoren für eine andere Tageszeit). Erst das Licht prüfen, dann Farben ändern.
- Prüfwerkzeug Bewegung: Bildpaar im Abstand 0,5 s + Differenzbild (zeigt, was stillsteht) – liegt nur im Arbeitsordner (`beweg.py`).
- Nicht gerendert, nichts in Bewegung gesehen, kein Ton gehört. Nächster ZIEL-Branch weiter `vast-weihnacht-62`.

### Runde 7 gerendert (15.12.): 1:16–4:18 im neuen Look
- Läufe: `vast-weihnacht-62` (alle 24 Stücke, 2294 s, Stand `5801f29`) und `vast-weihnacht-63` (nur korrigierte Stücke: c 1 · e 2,3 · f 3,5,6; Stand `f8593a1`). Nächster ZIEL-Branch: `-64`.
- `vast-lauf.sh`: SZENEN-Eintrag `Name:Dauer:Stücke` (z. B. `e_lechfeld:51.2:2,3`) rendert nur diese Stücke neu. Zusammensetzen aus zwei Branches: Skript `misch.sh` (nur im Arbeitsordner).
- Bilder gezählt (2274 + 1536 + 1668), Ausreißer: keine. Hast nach Korrektur: e_lechfeld ohne Befund; noch knapp über 9: 88,2 s 9,7 · 142,2 s 9,9 (dort läuft auch die Helm-Tafel ein) · 228,2 s 9,6 · 243,2 s 10,0; Einzelbildspitze 16,7 bei 218,6 s (Kartenblende in die Rhein-Welt, 5 Bilder).
- Lehre: Die Hast bei 170–171 s war kein Schwenk – die Kamera fuhr rückwärts durch eine marschierende Gruppe. Abhilfe: erst über die Köpfe steigen (`e_lechfeld.pose`). Lokale Hast-Messung kostet im neuen Look ~9 s je Bild; kurze Spannen messen oder gleich auf Vast.
- Datei mit Sprecher liegt nur im Arbeitsordner (`ausgabe/muster/…runde7…mit_ton.mp4`, von Git ausgenommen).

## Runde 7e – Kleinigkeiten nach der Abnahme der drei Minuten (noch nicht gerendert)
- Fenster München (Film 149,4 s): Fensterschichten in `bauten.fenster` weiter auseinander (kein Flimmern in der Ferne). Zwei Nachbarbilder verglichen: nur Figuren bewegen sich.
- Film 172,3–175,8 s: Tafel „Der Feind“ leuchtet auf (Ringwellen), dazu Lupe auf Lehrer mit Zeigestock (`e_lechfeld.bild`).
- Film 180,5–183,4 s: Sprechblase am Pfarrer, Bildzeichen Kreuz + Schwert (kein erfundener Wortlaut).
- Regimentskapelle hält Instrumente (vorher leere erhobene Hände).
- Wenzl in `e_nah.wenzl_kopf` ohne Augen (Regel „ohne Gesicht“).

## Runde 8 – übrige sieben Minuten auf den Stand der drei Minuten (alles hinter `drei.LOOK`)
- a_brief: Kerze/Wintersonne warm (Farbkurve begrenzt), Umgebungsschatten an der Hand, Kopftuch über dem Haar, Markt ruhiger, Ortsnamen im Kartenflug.
- f_fahrt 258,8–305,8: Nachtland entsättigt (`umland.land`, nacht), Kanal/Strasse dunkel, Löwen: Russfahnen, Glut orange statt rosa.
- g_befehl: Börse/Belfried gegliedert, Lichthöfe, Fensterkreuze, weicher Rauch. h_lage: Schummerung, Wälder, Schild versetzt.
- i_gheluvelt: Feuer-/Laternenlicht gedämpft, Grasbüschel. j_rache: Feinboden, Schatten. k_linie: Bretterwand im Graben (Annahme), Wasser lehmtrüb.
- Wenzl ohne Gesicht auch in gheluvelt/messines/volk.
- Renderzeit lokal 4K: 1,0–3,8 s/Bild. Lauf 64 (alle neun Szenen, 0–607,8 s) gestartet auf Commit 70b8d4d.
- Offen: Kamerahast der sieben Minuten erst am Render messen; Schwächen laut Helferberichten (Unterstand klotzig, Grasbüschel flach, Bildaufbau 581 s).

## Runde 8 gerendert (1080p, SCALE=1; nur a_brief noch aus dem 4K-Lauf 64)
- Lauf 65 (Tesla V100, Virginia): Grafikkarte fiel nach 546 s aus, c_aufbruch-Stuecke 1,2,3,7 abgeschnitten -> Lauf 67 nachgerendert. Lauf 66 (RTX PRO 4000, Italien): e–k sauber, 3113 s.
- Regel des Nutzers: Probe- und Korrekturlaeufe in 1080p, 4K erst ganz am Ende. Hakt eine Maschine, sofort andere mieten.
- Bildzahlen: 2286+2274+1536+3078+1218+780+2874+1524+2664 = 18234 (stimmt). Keine Ausreisser.
- Kamerahast ueber 9: 39–50 s (Sturzflug in die Zeitung, 10–16,5; bewusst nicht geaendert), 88,2 (9,6), 142,2 (10,0), 218,2 (9,4), 228,2 (9,5), 243,2 (9,8), 286,2 (9,8), 411–412 (9,8), 421,4 (10,4), 549 (9,6).
- Naechster freier ZIEL-Zweig: vast-weihnacht-68.

## ÜBERGABE Runde 9 (Stand 16.12., mitten in der Arbeit) – HIER WEITERMACHEN
**Auftrag des Nutzers (bindend):** Rückmeldung zur 10-Minuten-Fassung beheben, dann „im gleichen Zug, bevor du wieder renderst“ die Minuten bis 25 animieren (gleiche Qualität wie die ersten zehn), selbst prüfen, die ersten 25 Minuten rendern und zur Prüfung schicken. Durchgehend arbeiten, kurze deutsche Zwischenstände, nichts ungefragt stoppen.

**Rückmeldung des Nutzers (Videozeit) und Stand:**
- Hände überall wie früher (Kugel): ERLEDIGT (`innen.HAND` aus; `HAND_AN=1` = Fingerhände).
- 0:08/0:24 Kopfflackern (Ursache: AO-Rauschen im Nahbild, jetzt `ao_weich`/`ao_k`), Anfang heller, Schneefahrt 26–33 s langsam + Naturdetails, Marktpflaster blendet weich aus, Zeitung geglättet: ERLEDIGT, am Standbild geprüft (k1/). Kopf-AO-Rauschen kann auch in anderen Nahaufnahmen flackern → dort denselben Schalter setzen.
- 1:38 Winken, 2:47 Horizont, 2:49 Schreiber, Lupe „Der Feind“ nach links, 3:02 Sprechblase (nur ein Kreuz + Ausrufezeichen), 3:30 Gang beim Einsteigen, 4:33 Zug fährt auf der Karte, 4:49 Klappe am Güterwagen, Ruß Löwen: ERLEDIGT, am Standbild geprüft (k2/).
- 5:34 Fenster (Lille), 6:31 Marsch + weicher Rucksack (`lechfeld.ausruestung` – wirkt auch in e_lechfeld: Vergleichsbild prüfen!), nahe Karte `lageplan.nah(im, ort, a, t, "ro", unter=…)` in i_gheluvelt, mehr Fallende, Rückblende Mützen 447–453,6 s, Sanitäter-Gang: ERLEDIGT, am Standbild geprüft (k3/). Es gibt nur EINE nahe Karte (lageplan.nah).
- 7:57 Flecken/Boden am Appellplatz, 8:50 nahe Karte, 9:16 Kolonnen getrennt, 9:38–9:42 Schnittbild: ERLEDIGT (k4/). Nahe Karte dort = `lageplan.nah(im, ort, a, t, ecke, unter)`; der g/h/i-Helfer baut evtl. eine zweite Fassung → zusammenführen, EINE Karte im ganzen Film.

**Neue Abschnitte (je ein Helfer, alle LAUFEN; Auftragstext im Arbeitsordner `neu_auftrag.txt`):**
`l_stimmen` 607,8–777,2 · `m_heiligabend` 777,2–941,2 · `n_begegnung` 941,2–1101,5 · `p_weihnachtstag` 1101,5–1196,7 · `q_messines` 1196,7–1345,4 · `r_hand` 1345,4–1502,2 (Grenzen liegen in Sprechpausen der Sprecherdatei v2; srt weicht bis ±1 s ab; Pausenliste im Arbeitsordner `pausen.json`, sonst neu: `ffmpeg -af silencedetect=noise=-32dB:d=0.35`).

**NEU vom Nutzer (16.12.): NICHT rendern (kein Vast), bis er es ausdrücklich sagt. Stattdessen die 25 Minuten an Standbildern und Bildfolgen weiter durchoptimieren, in allen 25 Kategorien. Punkte 3–5 unten gelten erst nach seiner Freigabe.**

**Nach den Helfern zu tun:**
1. Jeden Bericht lesen, Ergebnis an Standbildern UND Bildfolgen prüfen (Flimmern = zwei Nachbarbilder in voller Auflösung), Übergänge zwischen den neuen Abschnitten ansehen (Anschluss q→r: Niemandsland vor Messines 26.12., Wenzl im Bild).
2. Abgenommene Stellen dürfen sich nicht ungewollt geändert haben (Vergleichsbilder c 141, e 180/190, f 221/254).
3. Rechenzeit je Bild stichprobenartig, Speicher: `c_aufbruch` braucht jetzt ~8 GB je Stück → Maschine mit ≥ 96 GB RAM oder TEILE kleiner.
4. Rendern 0–1502,2 s auf Vast: **SCALE=1 (direkt 1080p) – Entscheidung des Nutzers 16.12.: Rückmelderunden in 1080p, 4K erst ganz am Schluss.** (Alte Notiz, überholt: SCALE=2 – der 1080p-Direktlauf (Runde 8) flimmerte stärker, weil das Verkleinern fehlt; Zeit war gleich. …) Nächster ZIEL-Zweig `vast-weihnacht-68`. Hakt eine Maschine: sofort andere mieten. `vast-lauf.sh` erkennt abgeschnittene Stücke jetzt selbst.
5. Stücke zählen (Dauer × 30), Flimmern/Hast messen (`werkzeug/pruef/hol4k.sh`), zusammensetzen mit Sprecher v2, mit ehrlicher Mängelliste schicken. Eigene Maschinen löschen, Liste prüfen (fremd: `alarich-a1`, nie anfassen).

### Runde 9b – Durchsicht der neuen Abschnitte (Stand der Standbilder, nichts gerendert)

Alle sechs neuen Module liegen vor (l_stimmen, m_heiligabend, n_begegnung, p_weihnachtstag, q_messines, r_hand). Geprüft nur auf Standbildern (Arbeitsordner `wf/<modul>/`), nichts in Bewegung gesehen. Befunde und an die Helfer gegebene Nacharbeit:

- **Schnee-Streifen (p, q, r, auch a_brief 26–33 s):** Die Ackerfurchen aus `graben.py` zeichneten bei tiefer Sonne harte blaue Bänder wie Fahrbahnen. Zentral abgeflacht (Rippenhöhe 7,5 → 3,4 cm, Schattenfarbe heller). Nach jedem weiteren Eingriff p 1108/1142, q 1241, a_brief 30 ansehen.
- **n_begegnung:** Anschlussfehler – grüne Wiese und kräftig blaue deutsche Uniformen, während m (davor, gleiche Nacht) und p (danach) gefrorenen weißen Boden und Feldgrau zeigen. Helfer gleicht an m_heiligabend an. Vor dem Rendern Schnitt 941.2 und 1101.5 nebeneinander prüfen.
- **m_heiligabend:** 866–905 s stand fast 40 s dieselbe dunkle Übersicht; Helfer baut nahe Einstellungen ein (Singen, britischer Graben, Pfiff, Möckel und Huss). Übersicht heller.
- **q_messines:** Nacht 1264–1285 kahl (keine Umgebung), Brustwehr 1305–1310 ohne Grabentiefe, Wenzl bei 1345 ohne Mütze – Nacharbeit läuft.
- **r_hand:** gut; Ruine aus rosa Würfeln lesbarer machen, Wenzl von hinten (Haar nur unter der Mütze), Abgleich mit q am Schnitt 1345.4.
- **p_weihnachtstag:** gut; Friseur-Bild 1171 (Kasten verdeckt Vordergrund), Fußball zu klein.
- **l_stimmen:** brauchbar; offene Schwächen siehe Bericht im Dateikopf (leere Tiefzoom-Karten, kahler Stabshof, kleine Lupen, unvermessene Strecken 634–651 und 704–773).

**Stand danach (zentral, in `graben.py`/`lageplan.py`):**
- Ruine: `graben.ruine()` (Ziegelmauer mit Fensterlöchern, Giebel, Dachsparren, Schutt, Schnee) ersetzt die rosa Würfel-Höfe in ALLEN Szenen mit `graben.Graben`. Die alten Würfel werden noch in eine Wegwerf-Geo gebaut, damit die Zufallsfolge gleich bleibt.
- Furchen abschaltbar: `graben.Graben(R, F, furchen=False)` in p, q (r hat eigenes Feld ohne Furchen). a_brief behält flache Furchen (geprüft, weich).
- Pappelreihe: Besenkrone mit 24 Ästen (liest sich als Baum).
- EINE Nahkarte für den ganzen Film: `lageplan.nah(im, ort, a, t, ecke, unter)`, Orte lille, gheluvelt, messines, dazu Nebenorte st_yvon, ploegsteert (Linie nur entlang Wenzls Weg, Nebenort als pulsierender Punkt). n_begegnung benutzt sie, eigene Karte gelöscht.
- **Freigegeben:** m_heiligabend (Nachtfarben = Referenz `wf/mh_d3.jpg`), n_begegnung (Kerzen und Bäumchen auf der Brustwehr ab ~1056 s, nach Quellen erst nach der Begegnung Möckel/Huss), p_weihnachtstag (nach Ruine/Furchen-Fix 1142/1188 geprüft).

Regel für alle neuen Module: Deutsche feldgrau, Briten khaki, Köpfe ohne Gesicht, Kugelhände, Wenzl überall gleich (Mütze, blondes Haar darunter), Boden ab Heiligabend überall gefroren/weiß.

## Runde 9 gerendert (16.12., 1080p, SCALE=1) – Fassung 0–25:02 an den Nutzer
- Datei: `ausgabe/muster/weihnachtsfrieden_0-25min02_runde9_1080p_mit_ton.mp4` (45 066 Bilder = soll, 1502,2 s, Ton = Sprecher v2, 747 MB; nicht im Repository).
- Herkunft der Stücke: a, c (ohne 1,2,4), e, l aus `vast-weihnacht-68`; c 1,2 aus `-70`, c 4 aus `-76`; f, g, h aus `-72`; i (ohne 6,7), j, k aus `-73`; i 6 aus `-74`, i 7 aus `-75`; m, n, q, r aus `-69`; p aus `-71`.
- Pannen: (1) apt scheiterte auf 3 Maschinen (security-Spiegel 404 für python3.12-dev) → `vast-lauf.sh` installiert ohne Empfehlungen, mit `-f install` und 4 Versuchen. (2) Maschine 68 (RTX 4090, Spanien) lieferte lila/schwarze Leerbilder und Bildmüll in c-Stücken 1, 2, 4 → neu gerendert; Prüfwerkzeug `wf/leer.py` (sucht flache lila Bilder) über alle Szenen: sauber. (3) p_weihnachtstag hatte keine `__main__`-Zeile. (4) gheluvelt.py: `m_sani_k` stand im Kommentar. (5) Neu gerenderte Stücke werden jetzt an der Bildzahl geprüft (262-Byte-Datei galt als ok).
- Messung: keine Flimmer-Ausreißer. Kamerahast über 9 nur an den bekannten Stellen (39–50 s Sturzflug; 88, 142, 218, 228, 243, 286, 411–412, 421, 549 s; alle ≤ 10,4).
- Maschinen gelöscht, Liste geprüft (nur alarich-a1 und eine fremde 66246990, beide nicht angefasst).

## Runde 10 (16.12.) – Rückmeldung zur 25-Minuten-Fassung eingebaut (Liste: `quellen/runde10-rueckmeldung.md`)
- **Schatten:** `drei.py` baut je Bild eine feine Nahkarte (4096², Radius ~0,8·Kameraabstand) aus den aufgezeichneten Zeichenbefehlen (`begin` zeichnet auf, `end` spielt ab);
  beide Karten rasten auf ganze Texel ein (`_einrasten`) – gegen streifige/kriechende Schatten bewegter Menschen. Abschalten: `NAH=0`.
  Regel: zwischen `begin` und `end` kein `R.sonne` aufrufen (Schattenkarte vorher setzen).
- **Orientierung:** `lageplan.abschnitt()` = kleine Frontkarte (deutsche/britische Linie, Niemandsland, Laufgraben, Punkt mit Weg). Eingesetzt in k_linie (560–569, 581–590),
  l_stimmen (641–651), n_begegnung (952–962, 1000–1030, `dorf=None`, „NEAR ST. YVON“), q_messines (1213–1225, 1261–1273, 1321–1333).
- **Draht:** Gassen im Drahtverhau (`messines.LUECKEN`, `graben.GASSEN`); in q_messines gehen alle durch die nächste Gasse (`gasse()`).
- **Historisch:** Ablösung 26.12. durch einen Brustwehr-Laufgraben (`q_messines._laufgraben`); Offizier kommt im Graben, nicht über den Schnee; beim Winken erst aus dem Graben, dann Heraussteigen.
- **Figuren:** Händedruck n_begegnung/p_weihnachtstag (Abstand, Hände in der Mitte), Bairnsfather Hände in den Taschen, Angriff 19.12. vorgebeugt + Treffer-Ruck, Flaggen-Zeichen im Bild (nur Overlay).
- **p_weihnachtstag:** Bolzplatz im Schnee (`_platz`, Linien, Mützen-Tore), jubelnde Zuschauer.
- Kleinkram: Teppich in München schwach (0,4; ganz aus flimmerte die Menge stärker), Ohren statt Gesicht in Mengen, Kopf-unten-Pferde aus, Ausgabe-Tische hinten ruhig, Gesten in g_befehl seltener, Kerzen ruhiger und größer, ein Pferd im Stabshof weniger.
- Ton: `v2_lille.mp3` (L-Bruchstück 291,69–291,90 stumm), liegt NICHT im Repository.

## Runde 10 gerendert (16.12., 1080p, SCALE=1, Commit 180af93)
- Datei: `ausgabe/muster/weihnachtsfrieden_0-25min02_runde10_1080p_mit_ton.mp4` (45 066 Bilder = soll, 1502,2 s, 712 MB; nicht im Repository).
- Herkunft: a, c, e aus `vast-weihnacht-77`; f, g, h `-78`; i, j, k `-79`; m, n `-80`; q, r `-81`; p `-82`; l `-83`. `-84` angefangen und gelöscht (leer). Nächster freier ZIEL: `-85`.
- Pannen: zwei Maschinen verloren kurz die Verbindung zu GitHub (Push-Wiederholung hat gereicht); e_lechfeld auf dem A40 sehr langsam (~1400 s für 51 s Film, ein Teil > 7 s/Bild).
- Prüfung: alle Stückzahlen stimmen, `leer.py` sauber, keine Ausreißer; große Sprünge nur an Szenenanfängen (Blenden) und 24,6 s / 38,8–39,1 s (bekannter Flug).
  Flimmern p (1125/1134 s) und r (1350/1377/1389 s) ruhig (≤ 1,5); München 127 s noch 3,3 gegen 2,6 in Runde 7 (Menge).
- Maschinen gelöscht, Liste geprüft (nur alarich-a1 und 66246990, nicht angefasst).
- Verschickt in drei Teilen (Blockgrenzen 6:12 und 12:57, Bild kopiert), weil das Senden höchstens 400 MB annimmt.

## Runde 11 (17.12.) – der Rest 25:02–33:10 (Plan `quellen/plan-schluss.md`, Satzzeiten `quellen/wortzeiten-1500-1989s.txt`)
- Neue Szenen: `s_ruhe` 1502,2/72,2 (+ `ruhe_welt.py`) · `t_befehle` 1574,4/81,8 · `u_schicksale` 1656,2/102,0 (+ `u_welt.py`) · `v_augenblicke` 1758,2/75,1 ·
  `w_kain` 1833,3/95,5 (+ `w_welt.py`) · `x_schluss` 1928,8/61,2. Film endet 1990,0 (Sprache endet 1988,21 mit „it sounds hard to believe – but it's the plain truth“, nicht im Skript).
- `fremd.py`: Bilder frueherer Szenen in einer neuen Szene. REGEL: vor jedem fremden Bild `z.R.ctx.__enter__()`, danach den eigenen Kontext wieder aktivieren –
  sonst zeichnet die jeweils andere Szene schwarz bzw. falsch (Fehler in v_augenblicke, zwei Nachrender noetig).
- Gerendert: s,t `vast-weihnacht-85`; u,w `-86`; v `-90` (87, 89 fehlerhaft); x `-88`. Naechster freier ZIEL: `-91`.
- Datei: `ausgabe/muster/weihnachtsfrieden_runde11_teil4_25min02-33min10_1080p_mit_ton.mp4` (14 634 Bilder, 487,8 s; nicht im Repository).
- Pruefung: Bildzahlen, `leer.py` sauber, Spruenge nur an gewollten Blenden. Nicht in Bewegung gesehen, Ton nicht gehoert.
- Offen (eigene Kritik): s/t viele Kartenbilder mit Papieren, Welt weitgehend leer; Frelinghien im Graben-Modell (Lys und Brauerei fehlen); Haende-Bild in w_kain dunkel;
  Schneefeld x_schluss blass; Schwandorf im Januar 1915 nicht von nah (Stadtmodell ist Sommer).

## Runde 12/13 (17.12.) – Rückmeldung Teil 1–3 (`quellen/runde12-rueckmeldung.md`) und Teil 4 + neuer Schluss (`quellen/runde13-rueckmeldung-teil4.md`)
- **Global:** `kopf.UNTER_HAAR` (Haut unter der Haarkappe tiefer -> Haarflimmern weg); AO fest (`AO_ROT 0`, Bias 0,25, 20 Proben); Decal-Texturen
  (`Geo.decal`, `drei.druckbild` -> Texturarray Einheit 8; `ort.DRUCK_TEXTUR`, Zeitung/Anschlag/Karte als Bild); Ruinenmauern ohne Überlappung;
  `graben.hecke()`/`kopfweide()` (ein Körper je Hecke, Schneeband) gegen Kuppenflimmern; Stiefel dicker als Bein; Schulterklappen-Schichten ≥ 3 mm.
- **Neue Module:** `zeitung.py`, `strecke.py` (Landschaft der Zugfahrt), `tote.py` (schlaffe Tote, Sturz), `lagekarte.py` (gezoomte Kleinkarten),
  `st_yvon.py` (m/n), `klettern.py`, `rueck.py` (Schluss), `data/rueck_stricke.jpg` (neu erzeugen, wenn e_lechfeld sich ändert).
- **Sprecher v3** (vom Nutzer, NICHT im Repository): bis 1758,9 wie v2, neuer Schluss (Text `quellen/schluss-v3.txt`, Satzzeiten `quellen/wortzeiten-v3-schluss.txt`).
  Arbeitsdatei `wf/audio/v3_r13.mp3` = v3 + Stummschaltungen (290,12–290,32 Lille; 1149,740–1149,805 „B…“) + **2,0 s Stille eingefügt bei 1553,85** (Verbeugung).
  Deshalb: `s_ruhe` DUR 74,2 (Zeitabbildung `LUFT_T0/LUFT`), alle späteren Szenen behalten A0; beim Zusammensetzen einfach aneinanderhängen.
- **Szenen ab 1758,2 neu:** `v_augenblicke` 1758,2/79,5 · `w_kain` 1837,7/77,1 · `x_schluss` 1914,8/72,2 -> Bildende 1987,0 (+2 s = 1989,0 Film; Ton 1987,40).
- n endet mit Zeitraffer in die Dämmerung, p übernimmt das letzte n-Bild (`p_weihnachtstag.n_bild`, baut n einmal je Vast-Teil -> Speicher).
- Nächster freier ZIEL-Branch: `vast-weihnacht-91`.
- **Gerendert (17./18.12., 1080p):** a,c,e `vast-weihnacht-91`; f,g,h `-92`; i,j,k `-93`; l `-94`; m `-95`; n `-96`; p `-97`; q `-98`; r `-99`; s,t `-100`; v,w,x `-101`; u `-102`; `-103` angefangen, ungenutzt gelöscht. Nächster freier ZIEL: `-104`.
  Alle Bildzahlen = soll, keine Ausreißer. Ganzer Film 59 670 Bilder = 1989,0 s (Skript `wf/ganz13.sh`, Teile an 372,4 / 777,2 / 1502,2). Nicht im Repository (lokal in `.git/info/exclude`).
  Bekannte Kamerasprünge am Video: p 1177,2–1177,6 (Kamera durch die Fotogruppe, bis 20,5) und q 1275,5–1276,4 (bis 18,9) -> werden repariert und nachgerendert.
  Grenzwertig: a 24,6 (Abblende/Sonne), a 40–50 (~12,5), l 682–686 (≤15), m 879 (~13,7), q 1203,9 (14,9), r 1424,6 (12,8).
- Nachrender `vast-weihnacht-104`: p Stücke 5–7, q Stück 4 (Kamera p 1177 über die Fotogruppe, q 1275 Blende). Teil 3 neu zusammengesetzt und verschickt. Nächster freier ZIEL: `-105`.
  Verbleibend grenzwertig: p 1108–1109,5 (≤16, tiefe Fahrt über den Schnee), q 1203,9 (14,9), q 1321 (14,1).

## Runde 14 (18.12.) – Nacht: Bewegungen und Texturen, zwei Prüfschleifen, ganzer Film 1080p in höchster Qualität
- **Neue Renderschalter (`drei.py`):** `SSAA=2` (Glättung, intern doppelte Größe), `QUAL=1` (Shader: Relief/Bump, Klassen Schnee/Ziegel/Laub/Stoff, Glanz,
  Umgebungslicht, Luftperspektive; `QUAL=2` = Klassenansicht zur Fehlersuche), `TSUB=auto` (Bewegungsunschärfe nur bei Bewegung; Gewicht aus den zwei
  vorigen Bildern, `run()` rendert dafür vor jedem Stück zwei Bilder vor -> keine Nähte), `DOF=0` (Tiefenunschärfe AUS: Höfe und weiches Bild).
  Vast-Aufruf: `"SCALE":"1","SSAA":"2","QUAL":"1","DOF":"0","TSUB":"auto","FRIST":"14400"`. Laufzeit: 1 Szene ≈ 15–35 min auf einer 3090/4090/A40.
- **Shader:** Pflaster, wenn `R.stein < 0` (nur Boden, `N.z>0.5`, `vp.z<0.25`; Lille). Nahschatten-Akne behoben (größerer Normalenversatz bei flachem Licht,
  Nahkarte bei N·L < 0,3 ausgeblendet; vorher Streifen auf Mänteln, r 1350).
- **Prüfschleifen:** 5 Prüfer über das R13-Video (~70 Befunde) -> 7 Reparatur-Helfer -> zweite Prüfung vorher/nachher (keine Rückschritte) -> 3 Helfer für den Rest.
  Wichtigste Reparaturen: `tote._mix` (Kopf blieb beim Sturz am Boden, Hals wurde 1,4 m lang – alle Stürze), Schanzer kniet auf (k 525,5), Klettern der
  Engländer (n 955), Sergeant ohne Transparenz (n 1024), `gheluvelt.glanz()` (runder weicher Schein statt Ringen/Rechteck), Spielfeldlinien (p, `SPUR_A 0,85`),
  **Kamera p 1108–1110 zitterte** (Zielhöhe aus Punktboden am Graben) -> `Szene.kam` nimmt den geglätteten Boden (Gauß 1,6 m). REGEL: Kameraziel nie direkt
  auf `G.z` an Gräben/Brustwehren setzen.
- Gerendert: ZIEL `-117`…`-130` (`-128` Schlüsselfehler, gelöscht; `-130` = p nach Kamerareparatur, `-131` = e Stück 3 als Reserve). Nächster freier ZIEL: **`-132`**. Ganzer Film: `wf/ganz14.sh`, 59 670 Bilder.
- Bekannte Restschwächen: q 1201–1204 schneller Sturzflug aus der Karte (gewollt, aber zügig); Mütze landet 0,5 m neben dem Gefallenen; Laternenschein kleiner;
  Gewehr auf der Brustwehr überdeckt einen Hals (q 1302–1320); Hände beim Klettern teils in Sandsäcken; Atemwolken in g_befehl schwach.

## Runde 15 (18.12.) – Rückmeldung zu Teil 1–4 (runde14) eingebaut, ganzer Film neu in 1080p
- Rückmeldungen: `quellen/runde14-rueckmeldung-teil3.md`, `-teil4.md` (Teil 1/2 im Chat; alle Punkte umgesetzt, siehe Commits dieser Runde).
- **Ton `v3_r15`** (nicht im Repository): v3_r14 + 4,0 s Stille bei Film 955,30 (Spannungspause in n: Engländer zielt, Hand aufs Gewehr, klettert heraus).
  `n_begegnung` DUR 164,3, interne Zeit über `alt()` (Warp 951–960). Spätere Szenen behalten ihre A0 im Code; die Montage hängt nur aneinander (Film +4 s).
  `p_weihnachtstag.n_bild` holt n bei 1105,46. Ganzer Film 1991,3 s, Soll 59 790 Bilder (`wf/ganz15.sh`, Teile 0/372,4/777,2/1506,2/1993,0).
- **Flimmern, neue Ursachen:** (1) Netze je Bild in Weltkoordinaten lassen das Stoffmuster `q_cl` schwimmen -> Figur im eigenen Raum bauen, mit Matrix setzen.
  (2) Haarfarbe (0,25/0,20) lag genau auf der Shader-Schwelle „Leder“ (r ≥ 1,25 g) -> `innen.figur` rückt solche Farben ab. (3) Grobe Schulterkugeln
  (`SCHULTER_SEG = (28, 20)`). (4) Gleich liegende Flächen (Tür 20–24 cm vor die Wand, Schutt aus den Ruinenwänden).
- Britische Mütze: `rache._unter_brit` drückt Haar/Schädel unter den Deckel (dunkle Scheibe weg).
- Vast: ZIEL `-132`…`-154` (141 l und 143 n verworfen wegen Mütze; neu 153 n, 154 l). Nächster freier ZIEL: **`-155`**. Wache/Holen: `wf/wache15.sh`.

## Runde 16 (18.12.) – Gesamtdurchsicht + Höhepunkt nach Hörproben 1–2, erstmals Geräusche und Musik
- **Ton `v3_r16`** (nicht im Repository, 2029,345 s = v3_r15 + 38,0 s): sechs Stille-Einschübe in n (Film r15 945,05 +6 · 947,14 +3 · 955,33 +5 ·
  963,68 +14 · 969,74 +4 · 979,96 +6). `n_begegnung` DUR **202,3**; spätere Szenen behalten A0 im Code, im Film gilt **Film = Code + 42** (nach n).
  `p_weihnachtstag.n_bild` holt n bei 1143,46; `w_kain` „two men in the wire“ holt n bei 955,5.
- Geändert: a (Ausstieg heller, Datumstafel), i (Kompaniekarte, Höfe brennen, Tiefe), l (Zeitungsausschnitt „Der Feind.“), m (Laternenschatten, Möckels Gang),
  q (Abendlicht, britische Linie ROT), u (Wenzl-Übergang), w (Kette), n (echtes Kriechen, Spannungspause mit Lupen + gelben Linien, langer Gang,
  Händedruck, Applaus-Lupen, Bairnsfather neue Weste/Über-Schulter), p (Dunst-Übergang aus n).
- `drei.py`: Uniformen `shAus`/`shAmb` (Schattenkarte Licht 0 auch draußen, Standard aus).
- **Geräusche/Musik** (nur Kratzer-Ordner, NIE ins Repository – Lizenz): Epidemic-Sound-Klänge über Higgsfield (`download_sound_effect`, je Video neu laden),
  Musik B (ElevenLabs) nur im Höhepunkt, vom Sprecher geduckt. Bett: `wf/bett16.py` + Cue-Liste, Mischung `wf/audio/mix_r16.flac`, Montage `wf/ganz16.sh`
  (Soll 60 930 Bilder, Teile 0/372,4/777,2/1544,2/2031,0).
- Vast: ZIEL bis `-165` (164 n, 165 p). Nächster freier ZIEL: **`-166`**. Wache: `wf/wache16.sh`. ACHTUNG: Löschen kann still scheitern -> danach Liste
  über `/api/v1/instances/` prüfen (v0-Liste ist abgeschaltet, v0-DELETE geht noch).

## Runde 17 (19.12.)
- Rueckmeldung zu Runde 16 (`quellen/runde16-rueckmeldung.md`) und neues Finale (`quellen/runde16-finale.md`) eingebaut, Commit `5c21bfe`.
- Gerendert auf Vast, ZIEL bis `vast-weihnacht-214` verbraucht (naechster: `-215`). Teile: `ausgabe/muster/weihnachtsfrieden_runde17_teil{1..4}_1080p.mp4` (nicht im Repository).
- Ton: neue Geraeusche (Rede, Gesang, Artillerie, Flugzeug, Gewehre, Stille Nacht, Pfiffe, Applaus, Schuesse, Menge, Schritte im Schnee); Liste `cues17.txt` im Arbeitsordner, Geraeusche je Fassung neu laden.
- Lehren: Vast-Angebote nach Preis sortieren (GPU-Namen haben Leerzeichen!); Guthaben vor dem Mieten pruefen; Marker `.ok_*` aus fehlgeschlagenen Laeufen loeschen; kurze Szenen gemeinsam auf einer Maschine.
- Offen: Zeitraffer-Helligkeitsspruenge bei Film 852-856 (wie Runde 16); Sprenkeln auf fernen Hinterkopf-Gesichtern r_hand Code 1351 (vermutlich float32, Gruppen lokal backen); Lille-Pflaster in der Ferne fast glatt.
