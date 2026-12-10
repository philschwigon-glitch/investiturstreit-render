# Kaiphas – Übergabe (Stand 9.12.2026)

Zuerst lesen: diese Datei, dann `CLAUDE.md` (Regeln), `quellen/rueckmeldung-1.md` bis `-3.md` (wörtliche Rückmeldungen),
`quellen/konzept-genauigkeit.md`, `quellen/szenenplan.md`, `quellen/faktencheck.md`.
Repo `philschwigon-glitch/investiturstreit-render`, Branch `claude/kaiphas-video`, Ordner `sarajevo-test/claude/kaiphas`.
Nach jedem Schritt committen und pushen, KEIN Pull Request.

## 0. Anspruch (Rückmeldung 4, gilt für jede Entscheidung)
Philipp will **ein echtes Meisterwerk von Animationsvideo, das die Zuschauer richtig packt, nicht nur eine bessere Version von
Ballonflucht**. Jede Entscheidung daran messen: Kamera, Licht, Bewegung, Timing auf die Sprache, Details, die man beim zweiten
Hinsehen entdeckt. Genauigkeit vor Effekt bleibt die Regel.
Look (entschieden): stilisierter Animationsfilm – schlanke, elegante, gesichtslose Figuren, große ruhige Stofffalten, warmes
Gegenlicht, Dunst, malerischer Himmel. Das Zielbild wird nicht eingebaut. Auf dem Tempelberg barfuß, Fransen nur angedeutet.

**Leitplanke zum Look (Rückmeldung 5):** Das Referenzbild ist nur Richtung für Licht, Farben und Material, NICHT für den
Detailgrad. Das Video muss zum Kanal passen, also zum Stil von Ballonflucht und Sarajevo: stilisierte, vereinfachte 3D-Kartenwelt,
klare Formen, lesbar aus der Distanz.
- Gesichter stark vereinfacht: höchstens angedeutete Augen/Nase oder gar keine Züge; keine realistischen Haut- oder Faltendetails.
- Hintergrund und Gelände ruhig und stilisiert, keine fotorealistischen Texturen, kein Detail-Overload; wenige saubere Formen mit gutem Licht.
- Qualität über Licht, Schatten, Farbe, Kamera, Bewegung und Timing – nicht über mehr Detail oder Realismus.
- Im Zweifel näher am Ballonflucht-Stil bleiben als am Referenzbild.

**Gewichtung (Rückmeldung 8):** Das Jerusalem-Modell ist das Herzstück – die Stadt kommt im ganzen Skript wieder, hier lohnt echter
Aufwand: Stadtplan, Mauern, Tore, Tempelberg, Antonia, Oberstadt mit Palastvillen, Unterstadt, Straßen, Treppen, Teich, nach bestem
Forschungsstand. Detail heißt Geometrie, Grundriss, Proportionen, Architektur, Belebung; gerendert wird im Kanalstil. Nicht gewollt:
viel Arbeit in Einmal-Effekte, die nur kurz zu sehen sind. Plan: `quellen/plan-jerusalem.md` (wartet auf Gegenprüfung).

**Look-Referenz (Rückmeldung 10):** Licht, Farbstimmung, Morgenschatten, Figurenlook und Bodenkontakt der Testfahrt sind der Maßstab
und werden nicht mehr verändert. Referenzbilder: `quellen/referenz/` (Bild 30 und 290 beider Fassungen), Videos `ausgabe/testfahrt-fassung1.mp4`
und `ausgabe/testfahrt.mp4`, Szene `code/t_fahrt.py` (Werte: `hof2.TAG`, `belichtung=0.55`, `fogZ=-30`, `fog=0.0011`,
`R.end(bloom=0.22, thr=1.5, vig=0.30)`, Sonne 15° im Osten). Vor jeder Änderung, die den Look berühren könnte (Renderer, Shader,
Licht, Nebel, Farben, Figuren, Boden), A/B am selben Bild gegen die Testfahrt: `python3 code/t_fahrt.py still OUT 1.0` und `… 9.67`.
Entschieden (Rückmeldung 11): Maßstab ist **Fassung 2** (`ausgabe/testfahrt.mp4`) – Menge, Platz, Wetter, Farben.

**Tempel (Baustein 4) ist vorgezogen** (Rückmeldung 11): `code/tempel2.py` (`tempelhaus`), Quellen und Abweichungen in
`quellen/tempel-quellen.md`, Kontrollbilder `python3 code/t_tempel.py still OUT k`, Standbilder `ausgabe/tempel-*.jpg`. Erst nach Freigabe der
Standbilder in Szenen verwenden.

## 1. Stand (9.12.2026)
**Stand Rückmeldung 34 (9.12.2026, spät):** Einstieg neu (Bild 1 mit Südmauer, Hulda-Toren, ganzer Halle; Aufblende 75→100 % in 0,6 s),
Kameraprüfung bestanden. Licht: Sonnen-Azimut je Einstellung (`SONNE_AZ` in `c00_hof.py`), A/B in `ausgabe/eichung-34/`. Probe-Suite am Endstand 8b53fae
bestanden (sieben Stellen, CRF 4, gegen 64er-Referenz: höchstens 1,34 % je Kachel, `ausgabe/eichung-33/werte.txt`). Vollrender auf Vast
(11 Maschinen, 28 min, alle zerstört), Prüfversion `ausgabe/pruefversion-0000-0127.mp4` (1080p), Kontaktbogen `ausgabe/kontaktbogen-r34.jpg`,
`kamera.py` am Video bestanden (`ausgabe/eichung-34/kamera-vollrender-8b53fae.txt`). OFFEN (Regie): Totale mit Azimut 225 statt 250,
Bild 1 matt; die Prüfversion ist noch nicht in Bewegung gegen den Ton abgenommen.
Einzelheiten: `quellen/entscheidungen.md`, Abschnitt Rückmeldung 34.


**Rückmeldung 33 (Regieplan; Philipp: kein Blender-Umstieg, Zwischenweg): in Arbeit, Stand 34d56dc.**
- Maß: `werkzeug/flimmer_ref.py KANDIDAT REFERENZ PRAEFIX` – Kandidat (16 Abtastungen) gegen Referenz mit `JIT=64`, beide `CRF=4`, Stücke von
  2 s (`TEILE=44`, Stück k = 2k s). Beispiel: `CRF=4 TEILE=44 python3 werkzeug/vast-verteilt.py HEAD kaiphas-x16 "26"` und dasselbe mit
  `JIT=64 GESAMT_S=3600 … kaiphas-x64 "26"`. Den Verteiler immer aus dem Repo starten; Ergebnis-Branch prüfen, BEVOR eine Maschine von Hand
  zerstört wird. Nach einem Neustart der Arbeitsumgebung laufen Maschinen ohne Verteiler weiter – Instanzliste prüfen.
- Abtastung: regelmäßiges 4×4-Gitter (`JIT=16`). Probe-Suite bestanden: 4, 20, 30, 52, 64, 66, 80 s mit 0,03–1,50 %
  (bei 20 und 52 s lagen die Kacheln auf Schildern; Einblendungen hängen seit 4e14d38 an der unversetzten Kamera). Werte: `ausgabe/eichung-33/werte.txt`.
- Bahn: `Fahrt` = zweifach stetiger Spline, freie Enden an Blenden/Wechseln, kein Schub außen; `werkzeug/kamera.py` besteht
  (Wandabstand 1,84 m, 11,8 m/s², Ruck 31 m/s³, 29,7 m/s, 14,3 °/s). `WAND=0` überspringt den langsamen Abstandsteil.
- Gestaltung: Q2 75 % gehen (Wege D–I), Q3 Aufblende 1,6 s und langsamerer Steigflug. OFFEN (Regie): Stadttor im Einstieg, Licht der
  Totale 64–69 s (Sonne im Rücken), Q2 wörtlich „alle“. Voller Prüfrender 13426ae liegt vor: `ausgabe/pruefversion-0000-0127.mp4` (1080p, 2628 Bilder, `kamera.py` mit Video bestanden),
  gerendert mit `TEILE=44 GESAMT_S=2700 python3 werkzeug/vast-verteilt.py HEAD kaiphas-voll33 "0 1 2 3" … "40 41 42 43"` (11 Maschinen, 8–21 min).

**Rückmeldung 32 (Flugtempo, Anti-Aliasing, Vast-Start): im Code, Commit 76c3eed.** Flüge höchstens 25 m/s in Bodennähe und 45 m/s hoch,
drei weiche Überblendungen (36,1 / 47,3 / 69,2 s; `Szene._zuege`, `drei.bild` mischt beide Einstellungen), Tauchstelle 90 m näher an
Kaiphas, Ankunft von Südwesten. Subpixel-Jitter (`JIT=4`), Marken für Pflaster und Säulen. `werkzeug/dreh.py` misst Tempo, Drehrate und
Bodenbewegung in Bildpunkten je Bild. Vast: schlankes Startskript (Pakete und Klon 23–45 s statt 276–354 s), Verteiler mit 8/18 min und
Ersatz nach 3 min Stille; `SKRIPT=<Commit>` rendert einen alten Stand mit dem neuen Startskript. Voller Prüfrender:
`TEILE=24 python3 werkzeug/vast-verteilt.py 76c3eed vast-ergebnis-kaiphas-s "0 12" … "11 23"`. Umsetzung und Messwerte in
`quellen/entscheidungen.md` (Abschnitt Rückmeldung 32).
Prüfversion: `ausgabe/pruefversion-0000-0127.mp4` (Stand 76c3eed), dazu `ausgabe/kontaktbogen-anker-r32.jpg` und
`ausgabe/streifen-blenden-r32.jpg`. Offen: Flimmermaß bei 6–16 s und 78–82 s noch über 3 % (Menge unter bewegter Kamera).

**Rückmeldung 31 (P1–P6): im Code, Commit b07992c.** P4 Kamera (`fahrt.Gimbal`, höchstens 15 Grad/s; Dachfahrt, Kammer, Schluss neu),
P1–P3 Flimmern (Stufen einfarbig + Marke `STUFE`, Bewegungsunschärfe überall über `teilbilder`), P5 Laufstil (Welle im Strom, eigene
Schrittlänge), P6 Einflug in die Antonia (Turmfenster, innen durch die Tür, Landung). Umsetzung, Messwerte und Offenes in
`quellen/entscheidungen.md` (Abschnitt Rückmeldung 31). Voller Prüfrender: `werkzeug/vast-verteilt.py b07992c vast-ergebnis-kaiphas-p`
mit `TEILE=24`, zwölf Gruppen zu zwei Stücken, Ergebnis-Branches `vast-ergebnis-kaiphas-p-1 … -p-12`; zusammensetzen mit
`werkzeug/vast-holen-viele.sh c00_hof ORDNER BRANCHES…`, dann `werkzeug/pruefversion.sh ORDNER`. Der Verteiler zerstört seine Maschinen
selbst; danach trotzdem die Liste über `/api/v1/instances/` prüfen. Messwerkzeuge: `werkzeug/flimmer.py` (ganze Datei),
`werkzeug/fenster.py VIDEO ORDNER 0-2 47-49 …` (Flimmermaß je Zeitfenster), `werkzeug/dreh.py` (Drehrate der Kamera aus dem Code).
Der Paket-B-Render des Stands 3f89d1b ist durch diesen Stand überholt (zehn von zwölf Stücken lagen vor).

**Rückmeldung 30, Paket B: im Code, Commit 3f89d1b; voller 720p-Render verteilt auf vier Vast-Maschinen (Verträge 64929974, 64929976,
64929981, 64929983; je drei Stücke über `NUR`, Ergebnis-Branches `vast-ergebnis-kaiphas-1…4`, zusammensetzen mit
`werkzeug/vast-holen-viele.sh c00_hof ORDNER vast-ergebnis-kaiphas-1 … -4`; danach alle vier zerstören).** Umsetzung, Offenes und Abweichungen in `quellen/entscheidungen.md` (Abschnitt
Rückmeldung 30). Offen: K5/S8 Hügelfarbe (Paket C, Look-A/B), K6 nur 0,37 m statt 0,6 m,
Gruppe am Landepunkt der Bögen blickt nicht auf. Danach Paket C (S5–S8, N1 überall, N2, N3) nach Freigabe.

**Rückmeldung 29, Paket A (M1–M5): im Code, Commit 41edb7e; 720p-Prüfversion läuft/lief auf Vast (Vertrag 64920121, Label
kaiphas-r29a – nach dem Holen zerstören, Liste über `/api/v1/instances/` prüfen).** Umsetzung und Abweichungen in
`quellen/entscheidungen.md` (Abschnitt Rückmeldung 29). Lokal nur an Kontrollblättern geprüft; Flimmermaß nach R29 (Heiligtum < 3 %,
Südmauer < 10 %) und Bewegung erst an der Vast-Datei messbar. Danach: Meldung mit Commit, Messwerten, Kontaktbogen der Ankerwörter;
Paket B (M6–M8, S1–S4) erst nach Freigabe, dann N1 (Subpixel-Versatz fehlt noch, Schalter `MB=1`), dann C.
Mengenprüfung der echten Szene: `python3 werkzeug/pruef_c00.py` (dauert rund 4 min).
- **Laufende Arbeit: Rückmeldung 28** (wörtlich `quellen/rueckmeldung-28.md`, Umsetzung `quellen/entscheidungen.md`).
  - Punkt 1 (Ton ab 0:00) umgesetzt: `VOR = 0` in `code/c00_hof.py`, Videozeit = Tonzeit, Länge 87,6 s. Einstieg 0–15,4 s neu
    (Tor 0–2,6 s, Steigflug, Tal, Dachkante 11,8 s, „edge“ 15,42 s). `werkzeug/pruefversion.sh` ohne Tonverzögerung.
  - Punkt 2 (Flimmern) umgesetzt: Ursache war Tiefenflimmern (Nahgrenze 0,3 m, Quaderhaut 1,2 cm vor dem Fugengrund). Jetzt
    `Szene.nahgrenze` + `drei.bild` (Bild einmal messen, dann mit hinausgeschobener Nahgrenze rechnen), dazu Bewegungsunschärfe
    (`Szene.teilbilder`, 1–6 Teilbilder, Verschluss 180 Grad). Schalter: `NAH=0`, `MB=0`. Prüfung: `python3 werkzeug/flimmer.py VIDEO`.
    Vergleichswert alte Fassung deb0bdc: Mittel 10,99 Promille, schlimmste Sekunde 33,6.
  - **BLOCKIERT (9.12.2026): Vast-Guthaben aufgebraucht** (Miete abgelehnt: insufficient_credit). Der volle Render des Stands
    7b8ae6c steht aus. Nach dem Aufladen: Angebot suchen (RTX 4090, >= 120 GB RAM; 62792283 gibt es nicht mehr), mieten mit den
    Parametern unten und `"PAR":"8"`, Lauf dauert geschätzt 30–40 min (6–7 Rechnungen je Bild statt einer), dann holen,
    `werkzeug/pruefversion.sh`, `werkzeug/flimmer.py` über die ganze Datei, Instanz zerstören. Keine eigene Instanz läuft.
    Lokal belegt (Einzelbilder 7,9–8,1 s): Tempelwand ohne Dreiecksmuster. Im Lauf und gegen den Ton ist die Fassung NICHT geprüft.
  - Punkt 3 (Laufwege durch die Tore, Gedränge an Toren und Ständen) ist OFFEN, kommt nach der Prüfversion zu 1 und 2.
  - Vast-Parameter für die neue Länge: `"DAUER":"87.6","TEILE":"12","PROBE":"1.5 8 13 51.8"`, sonst wie Abschnitt 5.
- **c00 dritte Fassung** (`code/c00_hof.py`): 0–85,2 s, auf Tonspur v2 getaktet, neuer Look, 19 Einstellungen. Prüfvideo
  `ausgabe/kaiphas-abschnitt1.mp4` (720p mit Ton, auf Vast gerendert). Wartet auf Rückmeldung.
- Look-Vergleich alt/neu an gleicher Kamera: `ausgabe/look-ab-kaiphas.jpg`, `ausgabe/look-ab-menge.jpg`.
- Neu: `code/gestalt.py` (Figuren), `code/kammer.py` (Kammer der Gewänder in der Antonia), Renderer `drei.py` stark erweitert.
- Annahmen gesammelt in `quellen/entscheidungen.md`. Rückmeldung 4 wörtlich in `quellen/rueckmeldung-4.md`.
- Zeiten in `szenenplan.md` und `faktencheck.md` gehören noch zur alten Tonspur (ab 1:04 jeweils −2,13 s).
- **Tempel nach geprüften Quellen** (Rückmeldungen 12, 13): Josephus und Middot im Wortlaut gelesen (`faktencheck.md` D), Haus mit
  Kammerzone und Oberbau, Gold als Metall (`drei.py`: Emission < 0 = Metall), Torhäuser 30 × 15 Ellen, Kammerring, Bezirk 63 Ellen nach
  Westen, Königliche Halle mit Flachdach und Kassettendecke, Quader mit Randschlag (`berg.quadermauer`), Stände als Bausteine (`code/markt.py`,
  `faktencheck.md` E). Kontrollbilder: `python3 code/t_tempel.py still OUT k` (k = 0…12), Standbilder in `ausgabe/`.

## 2. Einstellungen in c00
**Maßgeblich für die nächste Fassung (4): [`quellen/regie-0000-0127.md`](quellen/regie-0000-0127.md)** – Regieanweisung mit
Einstellungsplan (vier Plansequenzen, 6 s Vorlauf, Ende 87,6 s), Technik-Pflichten T1–T6, Gesamtbild fürs ganze Skript und Prüfliste.
Sie ersetzt die Liste unten; Rückmeldung dazu wörtlich in `quellen/rueckmeldung-6.md`. Die Liste unten beschreibt Fassung 3 (Stand `defa4ec`):
1a 0–3,5 Berg von Südwesten · 1b –6,6 in der Menge, Blick zum Heiligtum · 2 –15,1 Südtreppe, Herkunftskarte, Wochenleiste ·
3 –26,7 Kaiphas von hinten im Gegenlicht · 4a –29,9 über seine Schulter, Zoom auf die Dachkante der Königlichen Halle ·
4b –33,2 Totale mit roter Dachlinie · 4c –36,0 auf dem Dach · 5a –38,5 Kaiphas in weißem Leinen · 5b –41,4 Ornat in der Kammer,
Teile benannt · 5c –44,65 Priester und Schatzmeister gehen, Tür fällt zu · 5d –47,2 Antonia von außen · 6 –53,55 Leiste
„7 Tage vorher / Fest / Tag danach“ mit Weg · 7 –58,7 Karte Rom · 8 –61,1 Kaiphas, „appointed by Rome's governor“ ·
9 –63,95 verschlossene Kammer · 10 –74,7 Stadt, Wochenleiste, Ägypten · 11 –80,0 Menge im Gegenlicht, „≈ 100,000“ ·
12a –82,9 in der Menge · 12b –85,2 vom Dach über die Schulter eines Postens.
Kaiphas trägt überall weißes Leinen; der Ornat erscheint nur als Gewand in der Kammer (Regel, nicht „jetzt“).

## 3. Regeln (gelten immer)
- Genauigkeit vor Effekt. Angenommenes klein im Bild kennzeichnen. Drei Stufen: belegt / erschlossen / angenommen.
- Zeigen statt schreiben: Schrift nur Jahr, Ort, Zahl, Bauteil. Nie den Sprecher nacherzählen. Jede Einblendung aufs Wort.
- Sprechertext wird nicht gekürzt. Menschen mit glaubwürdiger Körperlogik (nichts schwebt, nichts geht durch etwas, Menschen gehen).
- Higgsfield-Bilder: gewünscht „überall wo sinnvoll“, aber **jedes Bild einzeln zur Freigabe vorlegen**. Keine Porträts /
  Gesichter realer Personen (kein gezeichnetes Gesicht von Kaiphas).
- Musik und Geräusche ganz am Schluss als Auswahl. 4K ganz am Schluss.
- Nichts Privates, keine Schlüssel, keine Modellkennungen ins Repo (außer Commit-Trailer). Schlüssel nie in Chat/Logs.
- Vast: fremde Instanz nicht anfassen, kein SSH/Tunnel. Eigene Maschine mieten ist freigegeben („das passt“), danach löschen.
- Direkt und ehrlich berichten: was nur an Standbildern geprüft ist, wo Schwächen sind. Kurze Zwischenmeldungen.
- Rückmeldungen wörtlich nach `quellen/rueckmeldung-N.md`, daraus folgende Regeln in `CLAUDE.md`.

## 4. Arbeitsablauf
Abschnitt bauen → Kontrollbilder (`sheet`) kritisch prüfen → 720p-Prüfvideo mit Ton → senden mit ehrlichem Bericht →
Rückmeldung wörtlich sichern → erst dann weiter. Geplant: zwei Prüfvideos fürs Ganze, dann Ton-Auswahl, dann 4K.

## 5. Technik
- `code/drei.py`: Renderer (moderngl, EGL/llvmpipe). Farben der Netze sRGB, im Shader linearisiert; Licht linear; am Ende ACES +
  sRGB (`R.look['belichtung']`, Hof: 0,55). Zwei Sonnen-Schattenkarten (`R.sonne(..., stufe=0` fern / `1` nah, `soft` in Metern),
  16-fach gedrehtes PCF; SSAO halbe Auflösung; Höhennebel (`fog` in `R.begin`, `look['fogH']`, `look['fogZ']`); gemeinsame
  Himmels-/Dunstfunktion `ATMO` (Horizont `env['fogCol']`, `zenith`, `hazeCol`, `hazeAmt`, Wolken `wolken`); Lichtstrahlen aus der
  Schattenkarte (`look['vol']`, Farbe `env['volCol']`); Stoff-Randlicht `stoff`; Filmkorn. `R.time` vor jedem Bild setzen
  (Wiegen der Menge im Vertex-Shader, `draw(..., sway=)`). Instanzen haben 8 Werte (x, y, z, Maß, r, g, b, Drehung).
  Gute Endwerte außen: `R.end(bloom=0.22, thr=1.5, vig=0.30)`. Achtung: Nebel färbt zur Sonne hin rötlich – innen `fog=0`.
- `code/gestalt.py`: Figuren als Drehkörper mit wenigen großen Falten, drei Feinheiten (`fein` 0/1/2), `pilger`, `priester`,
  `kaiphas`, `soldat`, `menge_netz`; Gehphasen über `walk=k/12`. `antike.py` ist damit abgelöst (nur noch `alt_*` nutzt es).
- `code/hof2.py`: `Hof2` – vor jedem Bild `h.setze_blick(b); h.vorbereiten(cam, t)`, dann `R.begin`, `h.draw`. Menge in Gruppen,
  je Bild nach Entfernung auf drei Feinheiten verteilt; Läufer in der Gasse x ≈ −130…−125; Posten auf Wehrgang.
- `code/kammer.py`: `Kammer(R).draw(cam, t, auf, raus)` … `R.end` … `fertig()` (stellt Hof-Licht wieder her).
- **Ab jetzt laufen alle größeren Renders über Vast** (Vorgabe Philipp, 9.12.2026). Hier im Container nur Standbilder und
  Kontrollblätter (2–10 s je Bild; c00 hätte hier rund 100 Minuten gebraucht, auf Vast 130 Sekunden für rund 0,03 $).
  Ablauf, ohne Fernzugang:
  1. Stand committen und pushen (die Maschine klont den Branch; `STAND` = Commit).
  0. Instanzliste NUR über `/api/v1/instances/` prüfen – `/api/v0/instances/` ist abgeschaltet und liefert eine leere Liste (so blieb am
     9.12.2026 eine eigene Maschine unbemerkt stehen). Zerstören weiter mit `DELETE /api/v0/instances/ID/`. Angebote verschwinden: neu suchen.
  2. Angebot suchen (`/api/v0/bundles/`, eine NVIDIA-Karte, ≥ 16 Kerne, ≥ 30 GB RAM; bewährt: RTX 5080, 20 Kerne, 0,25 $/h).
  3. `bash werkzeug/vast-miete.sh ANGEBOT https://raw.githubusercontent.com/philschwigon-glitch/investiturstreit-render/COMMIT/sarajevo-test/claude/kaiphas/werkzeug/vast-lauf.sh '{"SZENE":"c00_hof","DAUER":"85.2","TEILE":"12","PAR":"10","PROBE":"23 40.5","STAND":"COMMIT"}' LABEL 24 1200`
  4. `bash werkzeug/vast-protokoll.sh VERTRAG 30` bis „ALLES“/„ENDE“ (zuerst kommt eine Probe aus Standbildern; Shaderfehler stehen dann im Protokoll).
  5. **Sofort zerstören**: `curl -X DELETE -H "Authorization: Bearer dummy" https://console.vast.ai/api/v0/instances/VERTRAG/`, danach
     `/api/v0/instances/` lesen und prüfen, dass die Liste leer ist.
  6. `bash werkzeug/vast-holen.sh c00_hof RENDERORDNER` (holt die Stücke vom Branch `vast-ergebnis-kaiphas`, hängt sie zusammen),
     dann `python3 werkzeug/schnittfassung.py RENDERORDNER ausgabe --hoehe 720`.
  Die Maschine pusht mit einem Deploy-Schlüssel, der dort aus der Vast-Kontovariable `RENDER_DEPLOY_SEED` entsteht
  (`werkzeug/vast-schluessel.py`); nie Schlüsselmaterial ins Repo oder Protokoll. Der Ergebnis-Branch wird bei jedem Lauf überschrieben.
  Getestet am 9.12.2026 auf zwei Karten (RTX 5080 voller Lauf; RTX 4080 Kurzlauf 8 s in 8 Stücken, alle Pushes ok, Zusammenhängen ok).
  Einrichten der Maschine (apt, pip, Klon) dauert 2–4 Minuten, das Rendern selbst rund 1,5 s je Videosekunde.
  Ein Prozess braucht rund 3 GB RAM – `PAR` danach wählen. Stücke über 95 MB werden auf der Maschine nachkodiert (4K: mehr `TEILE`).
- `code/innen.py`: `figur`, `put/place/rz/ry`, `gangphasen(key, n=16, tempo)` (Gehphasen – in Hof2 für Läufer genutzt, Menge steht).
- `code/lage.py` (Rahmen: Meter, y entlang Westmauer, z=0 = 738 m; Ecken SW/SO/NO/NW), `berg.py` (Gelände, Umfassung, Quader),
  `tempel2.py` (Elle 0,525; Hallen, Königliche Halle, innerer Bezirk, Schranke, Südtreppe, Robinson-Bogen, Antonia [Größe angenommen]),
  `stadt2.py`, `antike.py` (pilger, priester, kaiphas, hoherpriester, soldat = Hilfstruppen, masse), `hof2.py` (`Hof2`, `cam_von`,
  `KAIPHAS`, `TAG`, `NOTE`), `karte.py`, `woche.py`.
- Tempo hier im Container: rund 1,5 s je Bild einzeln, 4 Prozesse parallel ≈ 3 s je Bild je Prozess (87 s ≈ 35 min).
  Container pausiert, wenn die Sitzung ruht → aktiv warten. `sleep`-Ketten sind gesperrt → until-Schleifen.
- Vast-API über Proxy mit hinterlegtem Secret (kein eigener Authorization-Header); `/api/v1/instances/`
  lesen, Kontoantwort nie ausgeben. Guthaben zuletzt rund 6 $.
- Commit: `git -c user.name="Claude" -c user.email="noreply@anthropic.com" commit`, Push `git -c push.negotiate=true push -q origin claude/kaiphas-video`.
- Szenenplan c00–c16 in `quellen/szenenplan.md` (Zeiten alte Tonspur: ab 1:04 jeweils −2,13 s; c00 endet neu 85,2 s).

## 6. Ideen des Nutzers – Status
Rückmeldung 2:
1. Wortzeiten aus Spracherkennung – **übernommen** (jetzt v2). „traitors/traders“ bei 8:13 (v2: rund 8:11): aus dem
   Zusammenhang „traders“, nicht abgehört; im Faktencheck vermerkt.
2. Antikes Gelände (Tyropoeon tiefer, Vergleich Wilson Ordnance Survey 1864/65) – **offen**. Bisher nur grobe Talvertiefung in
   `berg.tal_antik` (Annahme).
3. Pilgerstraße vom Siloah-Teich (ca. 600 m, 8 m breit, Läden, Stufen kurz/lang; „dated by coins, debated“), Wilson-Bogen als
   Brücke (13 m Spannweite, 15 m breit, Scheitel 735 m), Barclay-Tor (4 m über der Straße), Warren-Tor, Ladenstraße Westmauer,
   Mikwen, Osttor, Baustelle Südwest – **offen**. Altarrauch – **vorhanden**.
4. Look: ACES + sRGB, Höhennebel mit Sonnendunst, Lichtstrahlen, SSAO, weiche Schatten – **umgesetzt** (A/B in `ausgabe/`). Tilt-Shift/Schärfentiefe
   ist eingebaut (`look['dof']`), aber nicht benutzt.
5. Menge lebendig: 16 Phasengruppen, Gewichtsverlagerung im Vertex-Shader, Kopfdrehen, Blick zu Altar/Treppe, Silhouetten
   (Frau mit Kopftuch, Kind, Mann im Mantel, Priester), kleine Gruppen – **teils umgesetzt**: Gruppen, sieben Silhouetten, Wiegen und Kopfdrehen im
   Shader, Läufer und Treppenpilger gehen. Offen: die Masse geht nicht, niemand blickt gezielt zu Altar/Treppe.
Rückmeldung 3: Roben-Satz neu, Übergabe in der Antonia statt Kleidung an Kaiphas – **umgesetzt** (Kammer, Einstellungen 5b/5c/9). Tonspur/Wortzeiten v2 – **übernommen**.
Verworfen: bisher nichts. Der durchscheinende Ornat neben Kaiphas (mein „Weg A“) ist durch Rückmeldung 3 **überholt**.

## 7. Bekannte Schwächen (ehrlich)
- Stadt im Bild noch dünn: Häuser nur innerhalb der Ersten und Zweiten Mauer, Norden und Kidronhang leer; der Vorplatz vor der
  Südmauer ist eine kahle Fläche. Die Totale reicht deshalb nicht an das Referenzbild heran – das löst erst das Stadtmodell.
- Entscheidungen nach Rückmeldung 16 in `faktencheck.md` H; offen bleibt die Höhe der Königlichen Halle, falls Peleg-Barkats Bauteile sicher sind. Stände in der Halle stehen fest (Umwerfen, Treiben, laufende Händler fehlen).
- Weststraße: Läden an der Mauer nördlich des Robinson-Bogens; obere Straße, Barclay-Tor, Menschen auf der Straße fehlen. Offene
  Abweichungen zu Ritmeyer 1989 in `faktencheck.md` F (Eckturm Südwest, Treppe an der Ostmauer, Säulenhöhe, Absätze der Südtreppe).
- Gelände modern und nur ~30 m aufgelöst; innerer Bezirk noch blockhaft; Fassadenpilaster sind Deutung; Antonia-Größe angenommen.
- Dunst zur Sonne hin wirkt in Gegenlicht-Totalen noch rosa statt golden; Totalen (Anfang, Stadt) sind flau.
- Die Masse der Menge steht (wiegt nur); Pilger auf der Südtreppe sind aus der Ferne Punkte.
- Kaiphas-Nahaufnahmen (5a, 8) sind frontal beleuchtet, Weiß vor hellem Stein – wenig Kontrast.
- Kammer: Ornat-Ständer schlicht, Schulterstücke des Efod grob; die Tür schließt, ohne dass eine Hand sie sichtbar führt.
- Posten sind von unten klein; im Rotglühen wirken die Schilde rot.
- Quellenstellen überwiegend noch nicht am Wortlaut geprüft (geprüft: Gewänder, `quellen/wortlaut-gewaender.md`).
- Offene Entscheidungen für den Nutzer in `faktencheck.md` Abschnitt A.

## 8. Nächste Schritte
1. Fassung 4 nach `quellen/regie-0000-0127.md`, Reihenfolge dort in Abschnitt 11: erst Technik (Bodenkontakt, Flimmern, Bewegung) an
   einer 10-s-Testfahrt im Hof beweisen, dann Weltmodul `jerusalem.py`, dann PS1–PS4, Prüfliste, Vast, Prüfvideo mit Ton.
2. Dunstfarbe im Gegenlicht, Kontrast der Nahaufnahmen, gehende Menge; fehlende Bauten (Pilgerstraße, Wilson-Bogen, Tore, Läden).
3. Renders ab jetzt über Vast (Abschnitt 5).
4. Liste der Higgsfield-Bilder vorschlagen (jedes einzeln freigeben lassen). `szenenplan.md` auf v2-Zeiten ziehen.
5. Dann c01–c16, zwei Prüfvideos, Ton-Auswahl, 4K.
