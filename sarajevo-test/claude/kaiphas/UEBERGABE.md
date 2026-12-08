# Kaiphas – Übergabe (Stand 8.12.2026)

Zuerst lesen: diese Datei, dann `CLAUDE.md` (Regeln), `quellen/rueckmeldung-1.md` bis `-3.md` (wörtliche Rückmeldungen),
`quellen/konzept-genauigkeit.md`, `quellen/szenenplan.md`, `quellen/faktencheck.md`.
Repo `philschwigon-glitch/investiturstreit-render`, Branch `claude/kaiphas-video`, Ordner `sarajevo-test/claude/kaiphas`.
Nach jedem Schritt committen und pushen, KEIN Pull Request.

## 1. Stand
- Erstes Prüfvideo (Fassung 1, alte Kulisse) liegt in `ausgabe/kaiphas-abschnitt1.mp4`. Rückmeldung 1: „schöne Basis“, aber
  historisch viel genauer, Tempel/Stadt/Figuren deutlich besser, „Meisterwerk“, die 1:27 maximal aufwerten.
- Neue Kulisse steht und ist gepusht: echtes Gelände (`data/hoehen-jerusalem.npz`, heutiger Boden!), Plattform nach
  OSM-Umriss, Tempelberg `tempel2.py`, Stadt `stadt2.py`, Sonnenschatten, Figuren `antike.py`, Gesamtkulisse `hof2.Hof2`.
- `code/c00_hof.py` = Fassung 2 auf der neuen Kulisse, 14 Einstellungen, auf Standbildern geprüft, **aber auf die ALTE
  Tonspur getaktet** (0–87,3 s). Es wurde davon KEIN Video fertig gerendert (zwei Läufe abgebrochen, weil erst die
  Wortzeiten, dann die Tonspur wechselten). `code/alt_c00_hof_fassung1.py` = alte Fassung, nur zum Nachschlagen.
- Neue Tonspur v2 liegt als `audio/Kaiphas_komplett.mp3` (29:36,1), Wortzeiten v2 als `quellen/worte.tsv`
  (Spracherkennung, wortgenau). Abschnitt 0:00–1:04 neu gesprochen; ab 1:04 alles 2,13 s früher als bisher; 0:00–0:36
  kein fester Versatz. **Alle Zeiten in `szenenplan.md`, `faktencheck.md`, `werkzeug/schnittfassung.py` (TEIL: hof 0–87,3)
  und im Kopf von c00 gehören noch zur alten Tonspur.**
- Letzter Commit vor dieser Datei: `b882cba` (c00 Fassung 2, Rückmeldung 2).

## 2. Sofort zu tun in c00 (Rückmeldung 3)
1. Szene endet neu bei **85,2 s** (nächster Satz „Caiaphas knows“ 85,42). `A1`, `TEIL` in `schnittfassung.py` anpassen.
2. Einblendungen und Schnitte auf v2 legen. Wortanfänge v2: court 3,74 | packed 4,62 | pilgrims 6,80 | Egypt 9,48 |
   Syria 10,42 | Rome 11,44 | four 12,64 | Passover 13,78 | edge 15,42 | Caiaphas 19,72 | high priest 21,24 |
   looking up 26,94/27,38 | roofs 28,56 | all around 29,98 | soldiers 31,88 | armed 33,32 | Romans 34,54 | you can tell 36,04 |
   robes 38,62 | sacred vestments 39,74/40,14 | aren't kept 41,44 | locked 43,96 | Roman fortress 44,78/45,18 | seven 47,44 |
   festival 48,68 | collect 50,02 | after 51,14 | hands back 52,22/52,64 | belongs 55,56 | Rome 56,22 | takes 57,48 |
   taxes 57,86 | Rome decides 58,78 | high priest 60,12 | Rome decides 61,34 | dressed 63,16 | city 64,80 | Passover 68,28 |
   festival 69,82 | freed 71,76 | slavery 72,88 | Egypt 73,70 | 100,000 74,92 | singing 77,98 | freedom 78,82 |
   soldiers 80,36 | above 83,68 | heads 84,20.
3. Einstellung 5 (bisher 36,55–42,67: Kaiphas nah, Ornat erscheint durchscheinend neben ihm) **ersetzen**: Der Satz heißt
   jetzt „just from his robes“. Keine Kleidung an Kaiphas zeigen, sondern die **Übergabe der Gewänder in der Burg
   Antonia** (Kammer/Truhe im Turm, römischer Offizier, Priester, Siegel prüfen – Josephus Ant. 18,90–95; Ant. 15,403 f.).
   Dafür fehlt noch ein Innenraum (neu bauen, z. B. mit `innen.py`; Einrichtung = Annahme, klein kennzeichnen). `A.hoherpriester()`
   liefert den Ornat mit benannten Teilen (`.teile`) – als Gewand auf Ständer/in der Truhe nutzbar, nicht am Mann.
   Kaiphas bleibt überall in weißem Leinen (`A.kaiphas`).
4. Achtung Datum: An diesem Montag (4 Tage vor dem Fest) waren die Gewänder nach der 7-Tage-Regel schon herausgegeben;
   die Leiste in Einstellung 7 zeigt das („THIS MONDAY“). Die Übergabe also als Vorgang/Regel zeigen, nicht als „jetzt“.
5. Rendern, `python3 werkzeug/schnittfassung.py RENDERORDNER ausgabe --hoehe 720`, committen, pushen, senden, auf
   Rückmeldung warten.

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
- `code/drei.py`: Renderer (moderngl, EGL/llvmpipe). `Cam`, `Geo`, `R.mesh(geo, instanzen[x,y,z,s,r,g,b])`, `R.begin/draw/line/lines/end`,
  `Overlay` (text, plate, line, dot, note), `R.sonne(meshes, mitte, radius, size, soft)` = Schattenkarte (sunTex, Einheit 6, PCF),
  `R.hide` (blendet Instanzen vor der Kamera aus), `R.env`. Aufruf: `python3 code/cXX.py still OUT t | sheet OUT t1 … | video [t0 t1]`,
  `OUTDIR` = Zielordner. Endshader derzeit ohne Gamma/Tonwertkurve (`pow(c, 1.0/1.0)`).
- `code/innen.py`: `figur`, `put/place/rz/ry`, `gangphasen(key, n=16, tempo)` (Gehphasen – in Hof2 für Läufer genutzt, Menge steht).
- `code/lage.py` (Rahmen: Meter, y entlang Westmauer, z=0 = 738 m; Ecken SW/SO/NO/NW), `berg.py` (Gelände, Umfassung, Quader),
  `tempel2.py` (Elle 0,525; Hallen, Königliche Halle, innerer Bezirk, Schranke, Südtreppe, Robinson-Bogen, Antonia [Größe angenommen]),
  `stadt2.py`, `antike.py` (pilger, priester, kaiphas, hoherpriester, soldat = Hilfstruppen, masse), `hof2.py` (`Hof2`, `cam_von`,
  `KAIPHAS`, `TAG`, `NOTE`), `karte.py`, `woche.py`.
- Tempo hier im Container: rund 1,5 s je Bild einzeln, 4 Prozesse parallel ≈ 3 s je Bild je Prozess (87 s ≈ 35 min).
  Container pausiert, wenn die Sitzung ruht → aktiv warten. `sleep`-Ketten sind gesperrt → until-Schleifen.
- Vast: `werkzeug/vast-miete.sh`, `werkzeug/vast-lauf.sh` (noch unangepasste Kopie aus `../ballonflucht-1979`, dort auch
  `werkzeug/vast-schluessel.py`). API über Proxy mit hinterlegtem Secret (kein eigener Authorization-Header); `/api/v1/instances/`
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
4. Look: ACES + sRGB als A/B am selben Standbild, Höhennebel mit Sonnendunst statt cremiger Flecken, Lichtstrahlen aus sunTex,
   SSAO – **offen** (als Nächstes nach c00-Umtaktung sinnvoll, weil es jedes Bild hebt).
5. Menge lebendig: 16 Phasengruppen, Gewichtsverlagerung im Vertex-Shader, Kopfdrehen, Blick zu Altar/Treppe, Silhouetten
   (Frau mit Kopftuch, Kind, Mann im Mantel, Priester), kleine Gruppen – **offen** (Silhouetten Frau/Mantel/Kind gibt es schon in `antike.py`).
Rückmeldung 3: Roben-Satz neu, Übergabe in der Antonia statt Kleidung an Kaiphas – **offen, siehe Abschnitt 2**. Tonspur/Wortzeiten v2 – **übernommen**.
Verworfen: bisher nichts. Der durchscheinende Ornat neben Kaiphas (mein „Weg A“) ist durch Rückmeldung 3 **überholt**.

## 7. Bekannte Schwächen (ehrlich)
- Gelände modern und nur ~30 m aufgelöst; innerer Bezirk noch blockhaft (keine Säulengänge im Frauenhof, Kammern, Ornament);
  Fassadenpilaster sind Deutung; Antonia-Größe angenommen.
- Figuren stilisiert, gesichtslos; Mantel wirkt noch aufgesetzt; Menge steht starr; Pilger auf der Südtreppe stehen als Block.
- Posten auf dem Dach: im Rotglühen wirken die Schilde rot und rund – prüfen (sollen lederbraun, oval sein).
- Quellenstellen der Recherche sind überwiegend noch nicht am Wortlaut geprüft (geprüft: Gewänder, `quellen/wortlaut-gewaender.md`).
  `quellen/entscheidungen.md` ist noch nicht geschrieben. `CLAUDE.md` beschreibt bei „Technik/Stand“ noch Fassung 1.
- Offene Entscheidungen für den Nutzer in `faktencheck.md` Abschnitt A (16 Abweichungen, z. B. Tiberius/Capri 2.300 km).

## 8. Nächste Schritte
1. c00 auf v2 umtakten, Roben-Einstellung als Übergabe in der Antonia bauen, 720p-Prüfvideo, senden, warten.
2. Look-A/B (ACES, Dunst, SSAO) an einem Standbild zeigen und entscheiden lassen.
3. Menge beleben; fehlende Bauten (Pilgerstraße, Wilson-Bogen, Tore, Läden); antikes Talprofil.
4. `vast-lauf.sh` anpassen, billiger Schreibtest, eigene Maschine mieten, danach löschen.
5. Liste der Higgsfield-Bilder vorschlagen (jedes einzeln freigeben lassen). `CLAUDE.md`, `szenenplan.md`, `entscheidungen.md` nachziehen.
6. Dann c01–c16 (Zeiten v2), zwei Prüfvideos, Ton-Auswahl, 4K.
