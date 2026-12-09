# Plan Stadtmodell Jerusalem um 30 n. Chr. (`code/jerusalem.py`) – zur Gegenprüfung

Detailstufen: **A** = hält einer Kamera in Kopfhöhe stand (begehbar, Menschen auf Wegen) · **B** = hält dem Flug in 60–100 m stand
(Grundriss, Dächer, Höfe, Türme stimmen) · **C** = Silhouette aus der Ferne. Aufwand in Arbeitsgängen (ein Gang = ein Baustein gebaut,
gegen Quellen geprüft, Kontrollbilder, committet); Schätzung, eher zu knapp als zu großzügig.

| Nr | Baustein | Stufe | Grundlage | Kommt vor in | Aufwand |
|----|----------|-------|-----------|--------------|---------|
| 1 | Gelände: heutiges Höhenraster (8 m, liegt in `data/`) + antike Korrektur von Hand: Tyropöon-Tal und Kidron-Sohle tiefer, Bethesda-Senke, Steinbruch im Nordwesten; `boden_z` für alles | A im Stadtgebiet, C außen | Grabungsprofile, Ritmeyer, Bahat-Atlas | alle Szenen | 1 |
| 2 | Straßen, Treppen, Wegenetz: Stufenstraße Siloah–Tempel, Straße an der Westmauer, Treppe am Robinson-Bogen, Südtreppe, Gassen der Oberstadt; zugleich das Netz, auf dem Menschen gehen | A (belegte Züge), B (Rest, angenommen) | Reich/Shukron, Szanton u. a., Avigad | c00, c04, c08, c10, c11, c13 | 1,5 |
| 3 | Mauern und Tore: Erste Mauer mit Türmen, Zweite Mauer (Verlauf angenommen), Südtor bei Siloah, Essener Tor, Gennath-Tor, Osttor | A an den Toren, B sonst | Josephus Bell. 5,142–155, Grabungen Zitadelle/Zionsberg | c00, c08, c10, c11, c13 | 1 |
| 4 | Tempelberg: vorhanden; nachbessern statt neu – innerer Bezirk sitzt im Modell zu weit östlich (Durchgang vor der Osthalle fehlt), Brücke/Wilson-Bogen, Tore der Westmauer, Hulda-Tore, Ladenzeile an der Westmauer; **Tempelhaus neu: weißer Stein, Gold an der Fassade** (jetzt grauer Block, Rückmeldung 9), Vorhalle, Stufen, Altar, Tore des inneren Bezirks | A | Mischna Middot, Josephus, Ritmeyer | c00–c02, c04, c05, c13–c16 | 2 |
| 5 | Antonia: vorhanden; Größe und Türme prüfen, Kammer der Gewänder sitzt schon | B, innen A (Kammer) | Josephus Bell. 5,238–246 (Größe umstritten) | c00, c01, c05 | 0,5 |
| 6 | Oberstadt: Herodespalast mit drei Türmen und Innenhof, Palastvillen als Hofhäuser mit Mosaikhöfen und Tauchbädern, Haus des Hohenpriesters (Ort angenommen), Obergemach (Ort angenommen) | B, A für Palasttor, Hof des Hohenpriesters | Avigad (Herodianisches Viertel), Josephus Bell. 5,156–183 | c06, c07, c09, c10, c11 | 2 |
| 7 | Unterstadt/Davidsstadt: dichte Flachdachhäuser an den belegten Straßen, Siloah-Teich mit Stufen, Läden an der Stufenstraße | A entlang Stufenstraße und Teich, B sonst | Reich/Shukron 2004 ff. | c00, c04 | 1,5 |
| 8 | Norden und Westen vor der Mauer: Steinbruch mit Golgota und Gartengrab (Ort nach Grabeskirche), Bethesda-Teiche, Vorstadt | B, A am Steinbruch | Grabungen Grabeskirche, Gibson/Taylor | c11–c14 | 1 |
| 9 | Kidrontal und Ölberg: Hang, Ölbaumhain, Gräber, Weg vom Osttor | B, A im Hain | Gelände, Grabmäler im Kidron | c08, c16 | 1 |
| 10 | Belebung: Menge auf dem Wegenetz (System der Testfahrt), Hauptfamilie, Stände, Tiere, Pilgerzelte um die Stadt | A | – | alle Stadtszenen | 1 |
| 11 | Lichtsätze: Morgen, Mittag, Abend, Nacht (Fackeln, Fenster) aus Sonnenstand per Formel | – | – | c00, c06–c09, c12, c13 | 0,5 |

Summe: rund 13 Arbeitsgänge. Reihenfolge: 1, 2, 3 (Süden), 7, 4 – das braucht PS1 –, danach 6, 8, 9, 5 jeweils vor der Szene, die sie
zuerst braucht; 10 und 11 laufen mit. Alles in einem Modul, jede Szene lädt dieselbe Stadt.

Was offen bleibt und nicht zu klären ist (bleibt Annahme, steht in `entscheidungen.md`): Verlauf der Zweiten Mauer, Größe der Antonia,
Ort von Hohepriesterhaus und Obergemach, Aussehen der einzelnen Wohnhäuser (nur Bauart und Dichte sind belegt), Lage von Theater und
Hippodrom (werden nicht gebaut). Kein Aufwand in Einmal-Effekte: kein Untertauchen im Teich, kein Fensterdurchflug.
