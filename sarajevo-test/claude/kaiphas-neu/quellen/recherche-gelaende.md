# Recherche Gelaende Jerusalem um 30 n. Chr. – Fels- und Bodenhoehen gegen heutige Oberflaeche

Stand 9.12.2026. Zweck: das heutige Hoehenmodell (data/gelaende.npz) auf die Gestalt des 1. Jahrhunderts zurueckformen.

## 0. Lesehilfe und Grenzen dieser Recherche

Koordinaten: Meter um den Felsendom (31.7780 N, 35.2354 E), x Ost, y Nord, gerechnet wie in code/prep.py
(MX = 111320·cos 31,778°, MY = 110900). Lagegenauigkeit der Punkte meist ±20–30 m (aus Wikipedia-Koordinaten oder
aus Mauerlaengen geschaetzt); die im Projekt aus der Ordnance Survey gemessenen Ecken gehen vor.

Fuss -> Meter: 1 ft = 0,3048 m. Hoehen ueber Mittelmeer (PEF/Ordnance-Survey-Nivellement 1864/65).

Sicherheit je Zahl:
- [G] gemessen (Schacht, Grabung, Nivellement)
- [S] Schaetzung eines Forschers oder von mir aus zwei gemessenen Zahlen abgeleitet (dann steht "abgeleitet" dabei)
- [U] Ueberlieferung / antiker Text

Zugang zur Quelle:
- (d) Seite direkt gelesen (ging nur bei en.wikipedia.org, commons.wikimedia.org, gutenberg.org)
- (a) nur als Auszug der Websuche gesehen – Wortlaut und Zahl vor Verwendung im Film am Original pruefen

Netzsperre: archive.org, biblicalstudies.org.uk (PEF Quarterly), digi.ub.uni-heidelberg.de, templemount.org, ccel.org,
en.wikisource.org, de.wikipedia.org, fada.birzeit.edu waren nicht erreichbar. Deshalb fehlen die Originaltabellen von Warren
(Survey of Western Palestine: Jerusalem 1884; Recovery of Jerusalem 1871) und Wilson (PEFQS 1880, "The Masonry of the Haram
Wall"). Dort stehen die Felshoehen jedes Schachts; mit Freigabe dieser Hosts liesse sich Abschnitt 1 deutlich verdichten.
Die Kartenbilder in Abschnitt 4 konnte ich nicht ansehen (nur Titel/Metadaten gelesen).

Wichtigste direkt gelesene Quelle fuer Felshoehen: C. R. Conder, The City of Jerusalem (London 1909), Project Gutenberg
Nr. 70537, https://www.gutenberg.org/files/70537/70537-h/70537-h.htm – Conder war PEF-Offizier und fasst Warrens und
Wilsons Messungen zusammen. Die Zahlen daraus wurden mir von einem Hilfsmodell aus dem Text gezogen (kurze Zitate), nicht
von mir Zeile fuer Zeile gelesen.

## 1. Fels- und antike Bodenhoehen gegen heute

### 1.1 Tempelberg: Hoehen und Stuetzmauern

| Was | Zahl | Sicherheit / Quelle |
|---|---|---|
| Fels es-Sakhra (Spitze) | 2 440 ft = 743,7 m | [G] Wilson/Warren; (a) bible.ca, lifeintheholyland.com; Warren-Atlas 1884 nach academia.edu/37652052 |
| Allgemeine Hoehe des Haram = herodianischer Hof | 2 419–2 420 ft = 737,3–737,6 m | [G] Wilson 1881 (a); Ritmeyer BAR 1989 (im Projekt: quellen/extern/ritmeyer-bar-1989.md, Z. 76: "2,420 feet ... same as the Herodian court level") (d) |
| Priesterhof (Conders Rekonstruktion) | 2 432 ft = 741,3 m, 8 ft unter Sakhra-Spitze | [S] Conder 1909 (d) |
| Fels im Nordteil des Haram, Einzelwerte Zisternen | 2 427, 2 425, 2 417, 2 408 ft (739,7 / 739,1 / 736,7 / 734,0 m) | [G] Wilson/Warren-Notizen (a) bible.ca |
| Fels westlich der Sakhra | faellt "fast 200 ft" (61 m) von der Sakhra bis ins Tal an der Westmauer | [S] Conder (d); steht in Spannung zu den ~29–35 m aus 1.3 – nicht verwenden |
| Umfang | S 280–281 m (922 ft), W 488 m (1 601 ft), O 470 m (Conder 1 530 ft), N 315 m (Conder 1 042 ft) | [G] Wikipedia Temple Mount / Southern Wall (d); Conder (d) |

Stuetzmauern ueber dem antiken Grund:

| Ecke / Stelle | Befund | Sicherheit / Quelle |
|---|---|---|
| SO-Ecke | Warrens Schacht: Mauer steht auf Fels, ~80 ft (24,4 m) unter der Oberflaeche von 1868 (Angaben schwanken 77–90 ft; 24,5 m). Gesamthoehe Mauer ueber Fels ~160 ft (48,8 m), davon im 19. Jh. nur die Haelfte sichtbar. | [G] Warren; (a) Barton, Archaeology and the Bible (Gutenberg 43070); penn.museum/sites/expedition/a-milestone-in-palestinian-archaeology; globalsecurity.org (Baedeker-Wortlaut); academia.edu/40145648 |
| SO-Ecke, Fels absolut | ~694 m (abgeleitet: Mauerkrone ~743 m minus 48,8 m). Warrens Zahl selbst nicht gefunden. | [S] abgeleitet |
| SO-Ecke bis Strasse | Oberkante Ecke ~45–50 m ueber der Strasse am Fuss | [S] L. Ritmeyer, ritmeyer.com/2010/12/07/the-pinnacle-of-the-temple (a) |
| SO-Ecke, Josephus | 300 bzw. 400 Ellen bis in die Talsohle – stark ueberhoeht | [U] Bell. 5.188; Ant. 20.221; Ant. 15.412 "Schwindel" (Stellen nach Standardzaehlung, nicht online gegengeprueft) |
| SW-Ecke | Herodianische Quader bis auf den Fels: ~21 Lagen = ~21 m unter dem Boden von 1968 | [G] B. Mazar, nach penn.museum/sites/expedition/recent-excavations-in-jerusalem (a) |
| SW-Ecke / Robinsonbogen | Fels 2,5 m unter der herodianischen Strasse direkt an der Mauer; Fundamente bis 6 m unter Strassenniveau am Tyropoeon-Hang | [G] IAA, Hadashot Arkheologiyot 127 (2015), hadashot.iaa.org.il/Report_Detail_Eng.aspx?id=15729 (a) |
| Robinsonbogen | 12 m noerdlich der SW-Ecke; Spannweite 15 m, Breite 15,2 m; ~17 m ueber der Tyropoeon-Strasse (andere Angaben 17,5–21,25 m); Pfeiler 13 m westlich der Mauer. Muenzen des Valerius Gratus (17/18 n. Chr.) unter der Strasse: Bogen und Mauerabschnitt erst danach fertig. | [G] Wikipedia Robinson's Arch (Mazar 2002, Ben-Dov 1982, Stern 1993, IAA) (d) |
| SW-Ecke, Turm | ~50 ft (15 m) ueber dem Tempelhof | [S] Ritmeyer BAR 1989 (d, Projektdatei) |
| SW- und SO-Ecke | Quader ueber 80 t noch in mindestens 100 ft (30 m) Hoehe ueber den Fundamenten | [G] Ritmeyer, biblicalarchaeology.org (a) |
| Westmauer, Klageplatz | Gesamthoehe ab Fundament 32 m, sichtbar 19 m; 45 Lagen, davon 17 unter dem Platz | [G] Wikipedia Western Wall (d) |
| Westmauer, Klageplatz | 19 herodianische Lagen unter dem Platz; Fels 68 ft (20,7 m) unter dem Platz | [G] Ritmeyer BAR 1989 (d, Projektdatei Z. 31) – widerspricht den 13 m, die aus Wikipedia folgen; Ritmeyer ist die bessere Quelle |
| Westmauer, Klageplatz (Stand 1909) | Mauer geht "fast 40 ft" (12 m) hinab bis Herodes' Pflaster; das liegt 20 ft (6,1 m) ueber dem Fels | [G] Conder 1909 Kap. I (d) |
| NO-Ecke | Tiefster Schacht nahe der NO-Ecke traf den Fels erst in 125 ft (38 m) Tiefe; Quaderlagen unter Boden mind. 23 m nach Norden durchlaufend | [G] Wilson 1880 nach academia.edu/40145648 (a); Conder 1909: "125 feet" (d) |
| Mauern allgemein | Fundamente auf Fels in 50–125 ft (15–38 m) Tiefe unter heutiger Oberflaeche | [G] Warren, mehrere Zusammenfassungen (a) |

Nicht gefunden: Warrens Felshoehen in Fuss fuer die vier Ecken und entlang der Ostmauer (Goldenes Tor). In PEF-Auszuegen
tauchen "2 336 ft" (Fels unter einer "massive wall") und "2 356 ft" (Fels faellt zur SO-Ecke) auf, ohne dass der Ort im
Auszug eindeutig war – nicht verwenden.

### 1.2 Kidrontal

| Stelle | Befund | Sicherheit / Quelle |
|---|---|---|
| Gegenueber der SO-Ecke | Antikes Bachbett ~38 ft (11,6 m) tiefer als das Bett des 19. Jh. und ~10 Yards (9 m) weiter westlich; andere Fassung: ~40 ft tiefer und ~70 ft (21 m) naeher an der Mauer. Osthang des Tempelbergs tief verschuettet, frueher viel steiler. | [G] Warren; (a) Baedeker-Text auf twainsgeography.com/chapter/valley-kidron; zweite Fassung christiananswers.net/dictionary/kidron.html |
| Kidron allgemein | Felsbett "now filled in to a depth of 30 feet" (9 m) | [G/S] Conder 1909 Kap. II (d) |
| Kidron bei der Davidsstadt | Bett heute mit ~15 m Schutt und Schwemmgut gefuellt | [S] Israel. Aussenministerium / Jewish Virtual Library, "Jerusalem: Water Systems of Biblical Times" (a) |
| Osthang Davidsstadt | 8–10 m lockerer Schutt auf dem Hang bis zur SO-Ecke des Tempelbergs; Areal J: 8 m Schutt auf Fels | [G] NEAEHL "Jerusalem" (a); Reich/Shukron, Excavations in the City of David 1995–2010, Areal J (a) |
| Laengsprofil (heutige Talsohle) | Knick nach Sueden bei 715 m; Muendung Bethzeita-Tal 686 m; Muendung Tyropoeon 617 m; Muendung Hinnom 606 m | [G] Encyclopaedia Judaica "Kidron", jewishvirtuallibrary.org/jsource/judaica/ejud_0002_0012_0_11111.html (a). Aeltere Angabe: Vereinigung Kidron/Hinnom 2 065 ft = 629 m (Schaff-Herzog, a) – Widerspruch, vermutlich anderer Messpunkt |
| Gihon-Quelle | Austritt 2 087 ft = 636,1 m; Wikipedia 636 m. Quelle heute ~10 m unter der Oberflaeche (a, biblewalks.com) | [G] Conder 1909 Anm. 86 (d); Wikipedia Gihon Spring (d) |
| Kidron bei Gihon, antike Sohle | ~636–640 m (abgeleitet: Quelle trat im Talgrund aus; Projekt-DEM zeigt dort 654 m Talweg, 660 m am Quellort) | [S] abgeleitet |
| Siloah | Teichboden 2 080–2 081 ft = 634,0–634,3 m (Teich am Tunnelausgang, 60 × 60 ft, 30 ft tief); Kanal noerdlich des alten Teichs ~2 120 ft = 646 m; Gefaelle des Tunnels nur 30 cm auf 533 m | [G] Conder (d); Wikipedia Siloam tunnel (d) |
| Unterer Siloah-Teich (Zweiter Tempel) | ~625 m; Breite 69 m; alte Pflaster an den Siloah-Stufen 40 ft (12 m) unter der Erde | [S] Wikipedia Pool of Siloam (Itzhaki 1980) (d); Conder (d) |
| Bir Eyub (En-Rogel) | Brunnen 125 ft (38 m) tief, alter Schacht ab Felshoehle in 113 ft; Kanal 90 ft unter der Felsoberflaeche | [G] Conder Kap. II (d) |

### 1.3 Tyropoeon (Stadttal, el-Wad)

| Stelle | Befund | Sicherheit / Quelle |
|---|---|---|
| Allgemein | ~500 ft (150 m) breit; im Norden ~150 ft (46 m) unter dem Plateau des Westhuegels | [S] Conder Kap. II (d) |
| Allgemein | Innere Taeler stellenweise ueber 100 ft (30 m) hoch verfuellt | [S] Encyclopaedia Britannica 1911 "Jerusalem" (a) |
| Allgemein | Taeler innerhalb der Mauern 40–50 ft (12–15 m) verfuellt; Nordast des Tals 40–80 ft (12–24 m) | [S] Conder Kap. I–II (d) |
| Hasmonaeer | fuellten das Tal zwischen Akra und Tempelhuegel teilweise auf | [U] Josephus, Bell. 5.139 (a, lexundria.com/j_bj/5.136-5.183/wst) |
| Wilsonbogen | Scheitel 22,17 m (72 ft 9 in) ueber dem Fels; Spannweite 13 m; herodianische Strasse ~6,1 m ueber dem Fels; Schacht: 14 Lagen = 16 m | [G] Wilson PEQ 1880; Bahat 1995; beides nach Wikipedia Wilson's Arch (d) |
| Wilsonbogen | Fahrbahn der Bruecke 95 ft (29 m) ueber der Talsohle, 75 ft (22,9 m) ueber dem herodianischen Pflaster | [G/S] Conder (d) |
| Wilsonbogen, absolut | Fels ~708–710 m, herodianisches Pflaster ~714–716 m (abgeleitet: Bruecke auf Hofhoehe 737,6 m minus 29 m bzw. 22,9 m). Heute ~731 m. | [S] abgeleitet |
| Wilsonbogen, Datierung | erster Bogen 20 v.–20 n. Chr., Verbreiterung 30–60 n. Chr. | [G] Regev u. a., PLoS ONE 2020, doi 10.1371/journal.pone.0233307 (nach Wikipedia, d) |
| Dammweg noerdlich des Klageplatzes | 90 ft (27 m) ueber dem Fels; Strasse zu Herodes' Zeit ~70 ft tiefer als 1909, aber schon 20 ft ueber dem Fels | [G/S] Conder Kap. I (d) |
| Klageplatz | Fels ~710 m (abgeleitet: Platz ~730,6–731 m minus 20,7 m nach Ritmeyer); herodianisches Pflaster ~716 m (Fels + 6,1 m) | [S] abgeleitet |
| Westseite des Klageplatzes (Hang des Westhuegels) | Felsklippe: 740 m oben (SW der Grabung) bis 722 m in den Steinbruechen (NO). Roemischer Ost-Cardo (2. Jh., nicht um 30) 726,1–726,6 m, ~4,5 m unter dem Platz; Platz im 20. Jh. 730,35–730,50 m | [G] Weksler-Bdolah u. a., Hadashot Arkheologiyot 121 (2009), hadashot.iaa.org.il/report_detail_eng.aspx?id=1219&mag_id=115 (a) |
| Westmauertunnel | herodianischer Bau, Raum 22: Mauerabschnitt bei ~723 m | [G] Hadashot 134 (2022), id=26195 (a) |
| Robinsonbogen | Strasse ~719–721 m (abgeleitet: Hofhoehe minus 17–18 m); Fels dort 2,5 m tiefer, Fundamente bis 6 m | [S] abgeleitet; Absolutwert nirgends gefunden |
| Ha-Gai-Strasse (el-Wad) noerdlich | antikes Pflaster ~4 m unter dem heutigen | [G] Auszug (a), Quelle unklar |
| Davidsstadt-Westhang | 56 ft (17 m) Ablagerung im Tyropoeon | [G] Crowfoot/Fitzgerald 1927, zitiert bei Kenyon, nach cojs.org (E. Mazar, BAR 23:1) (a) |
| Ophel / Graben | Fels 695 m, weiter oestlich 692 m | [G] Tel Aviv 50 (2023), "An Early Iron Age Moat ...", tandfonline.com/doi/full/10.1080/03344355.2023.2246811 (a) |
| Graben zwischen Ophel und Davidsstadt (Givati) | mind. 70 m lang, 30 m breit, 9 m tief (eisenzeitlich) | [G] ebd., nach Wikipedia City of David (d). Ob er um 30 noch offen war, habe ich nicht geklaert – nach meiner Erinnerung in hellenistischer Zeit verfuellt (ungeprueft) |
| Stufenstrasse Siloah–Tempelberg | ~600 m lang, 8 m breit, Abwasserkanal darunter; frueheste Bauzeit 30er Jahre (juengste Muenze unter dem Pflaster 30/31 n. Chr.) – um 30 also im Bau oder noch nicht vorhanden | [G] Szanton/Uziel, Hadashot 2016; Tel Aviv 46 (2019); nach Wikipedia Stepped street (d) |
| Siloah–Tempelberg | 115 m Hoehenunterschied auf ~634 m Strecke | [S] Itzhaki 1980 nach Wikipedia (d) |

### 1.4 Hinnomtal (Wadi er-Rababi)

| Befund | Sicherheit / Quelle |
|---|---|
| Sinkt "some 400 feet" (120 m) unter das Plateau des Westhuegels (2 500 ft) – also bis ~2 100 ft = 640 m am unteren Ende | [S] Conder Kap. II (d) |
| Gefaelle 550 ft (168 m) auf ~2,5 Meilen; in der unteren Haelfte 15–50 ft (4,6–15 m) Schutt | [S] Catholic Encyclopedia 1913, "Jerusalem (Before A.D. 71)", newadvent.org/cathen/08344a.htm (a) |
| Muendung in den Kidron 606 m (EJ, a) | [G] |
| Felsskarpen am SW-Huegel (Bliss/Dickie 1894–97): Skarpe 15 ft; anderswo hoechstens 4 ft | [G] PEFQS 1894 (a) – Ort im Auszug nicht eindeutig |
| Akeldama: Graeber im steilen Hang am Zusammenfluss Hinnom/Kidron | Wikipedia Akeldama (d) |

Nicht gefunden: gemessene Felstiefen unter der Talsohle (Sultansteich, Jaffator-Seite). Fuer das Hinnomtal gibt es nur
die pauschalen 5–15 m.

### 1.5 Quertal (Transversal Valley, Jaffator – Tyropoeon)

| Stelle | Befund | Sicherheit / Quelle |
|---|---|---|
| Sattel am Jaffator | Fels 766,2 m | [G] Grabung innerhalb des Jaffators, academia.edu/128359548 (a) |
| Christ Church | Fels in 10 m Tiefe im Vorhof ("766,50 masl" – im Auszug unklar, ob Oberflaeche oder Fels) | [G] academia.edu/42262455 (a) |
| Davidstrasse | 40–90 ft (12–27 m) Schutt verdecken den alten Nordhang des Westhuegels | [S] Conder Kap. II (d) |
| Ecke Christenstrasse/Davidstrasse, Johanneskapelle | Kapellenboden 25 ft unter der Strasse und noch 10 ft ueber dem Fels -> Fels ~35 ft (10,7 m) unter der Strasse | [G] Conder Kap. I (d) |
| Muristan NO | Fels 60 ft (18 m) tiefer als der Kalvarienfels | [G] Conder (d) |
| Muristan SO, Talsohle | Fels mehr als 70 ft (21 m) tiefer als Kalvaria | [G] Conder (d) |
| "Hasmonaeertal" (Seitenast) | 40 ft (12 m) tief; Fels heute 40 ft unter der Strasse | [S] Conder (d) |
| Mauer suedlich der Grabeskirche | Fuss 18 ft unter heutiger Oberflaeche, Fels dort wohl weitere 20–30 ft tiefer | [G/S] Conder Anm. 404 (d) |

### 1.6 Bezetha-/St.-Anna-Tal (Beth Zeta), NO-Ecke

| Befund | Sicherheit / Quelle |
|---|---|
| Tal laeuft von NW an Bethesda vorbei unter die NO-Ecke des Tempelbergs in den Kidron; Muendung 686 m | [G] EJ (a) |
| Schacht nahe NO-Ecke: Fels in 125 ft (38 m) | [G] Wilson 1880 / Conder (a, d) |
| Bethesda, suedliches Becken: groesste Tiefe 13 m; Damm im Tal (8. Jh. v. Chr.?), zweites Becken um 200 v. Chr. | [G] Wikipedia Pool of Bethesda (d) |
| Birket Israel (im Talbett an der Nordmauer): 109,7 × 38,4 m, bis 26 m tief; Datierung strittig (herodianisch / Hadrian / umayyadisch). Warren: bei Josephus nicht erwaehnt, vorher wohl "eine Art Graben" | [G] Wikipedia Birket Israel (d) |
| Nahe der Ostmauer liegt das Tal 160 ft (49 m) tiefer als die Sakhra | [S] BAS Library, "Locating the Original Temple Mount" (a) |
| Hammam esh-Shefa: Kanal 60 ft unter der Erde, 20 ft unter einem Pflaster aelter als 70 n. Chr.; Schacht 86 ft | [G] Conder (d) |

### 1.7 Antonia: Felssockel, Skarpe, Graben

| Befund | Sicherheit / Quelle |
|---|---|
| Felsskarpe an der Suedseite ~93 m lang, bis 12 m hoch | [G] Netzer 2007 S. 135, nach Wikipedia Antonia Fortress (d) |
| Westliche Skarpe 32 ft (9,75 m); noerdliche Skarpe 8,84 m ueber der Tempelbergflaeche | [G] ritmeyer.com/2015/01/21/... (a) |
| Felsblock 140 ft N–S × 352 ft O–W (43 × 107 m), bis 30 ft ueber Conders Priesterhof -> ~2 462 ft = 750 m | [G/S] Conder (d) |
| Fels unter der Antonia 747,3 m | [S] templemount.org/table7.html (a) |
| Graben noerdlich: 165 ft (50 m) breit, 60 ft (18 m) tief, senkrechte Felswaende | [G/S] Conder (d) |
| Derselbe Graben: 165 ft breit, 26–33 ft (8–10 m) tief; Felsmasse ~100 ft dick | [G] Wilson, Picturesque Palestine (1881), nach lifeintheholyland.com/antonia_fortress (a). Tiefe also strittig: 8–10 m oder 18 m |
| Graben "teils absichtlich gegraben", trennt Bezetha von der Antonia | [U] Josephus, Bell. 5.149 (a, Wikipedia Bezetha d) |
| Fels "50 Ellen hoch", ringsum steil | [U] Josephus, Bell. 5.238 (Wikipedia Antonia, d) – ueberhoeht |
| Struthion-Teich am Fuss der Skarpe: 52 × 14 m, 4,5–6 m tief, um 30 offen (Gewoelbe erst hadrianisch) | [G] Wightman 1991 nach Wikipedia Struthion Pool (d) |
| Rekonstruktionen: Netzer 86 × 86 m; Murphy-O'Connor 112 × 40 m; Ritmeyer-Plateau ~120 × 45 m | [S] Wikipedia (d); (a) |

### 1.8 Gipfelhoehen

| Ort | Zahl | Sicherheit / Quelle |
|---|---|---|
| Tempelberg, Sakhra | 743,7 m; Hof 737,6 m | [G] s. o. |
| Westhuegel (Oberstadt), Plateau | 2 500 ft = 762 m, ~100 acres (40 ha); Zionsberg 765 m | [G/S] Conder (d); Wikipedia Mount Zion (d, unbelegt) |
| Westhuegel, Sattel am Jaffator | Fels 766,2 m | [G] (a) |
| NW-Ecke der Altstadt | 2 581 ft = 786,7 m (hoechster Punkt) | [G] ISBE "Jerusalem" (a) |
| Tempelruecken gegen Westhuegel | West Hill 110 ft (33,5 m) ueber der Sakhra (G. A. Smith 1907, a, OCR unsicher) bzw. Tempelruecken 60 ft tiefer als Zion (Conder, d) | [S] – Widerspruch; Conders 60 ft passen zu 762 gegen 744 m |
| Golgatha-Kuppe | 2 497 ft = 761,1 m (Conder, d); 2 518 ft = 767,5 m (Catholic Encyclopedia, a) | [G] – zwei Werte, 6 m Unterschied |
| Davidsstadt-Ruecken | faellt nach Sueden bis ~200 ft (61 m) unter die Oberstadt (-> ~700 m); Fels am Ophel 692–695 m | [S] Conder (d); [G] Tel Aviv 2023 (a) |
| Skopus | 826 m (Wikipedia, d); 820 m (Britannica, a); 2 705 ft = 824,5 m (Cath. Enc., a) | [G], Messpunkt je Quelle verschieden |
| Oelberg, mittlere Kuppe (Augusta Victoria) | 806 m (Britannica, a) | [G] |
| Oelberg, at-Tur | 818 m (Wikipedia, d); 808 m (Britannica, a); 2 665 ft = 812,3 m (Cath. Enc., a); 816 m (a) | [G], 808–818 m |
| Berg des Aergernisses (Batn el-Hawa) | 747 m (Wikipedia, d); 743 m (a); 2 410 ft = 734,6 m (Cath. Enc., a) | [G], 735–747 m |
| Berg des Boesen Rates (suedlich Hinnom) | 2 549 ft = 777 m | [G] Cath. Enc. (a) |

Der Oelberg ist von heutiger Bebauung, nicht von Verfuellung betroffen: das heutige Modell ist dort brauchbar.

## 2. Gestalt der Huegel um 30

Westhuegel (Oberstadt, "Zion"): breites, fast ebenes Plateau um 760–766 m, hoeher als der Tempelberg (Josephus: "viel
hoeher und in der Laenge gerader", Bell. 5.137). Im Westen und Sueden vom Hinnomtal begrenzt (bis ~120 m tiefer), im Osten
steile Felsklippe zum Tyropoeon (740 -> 722 m auf kurzer Strecke am Klageplatz), im Norden das Quertal. Der Nordhang liegt
heute unter 12–27 m Schutt (Davidstrasse) – im Modell muss dort eine Senke vom Jaffator nach Osten hinunter zum Tyropoeon
laufen (Fels am Jaffator 766 m, im Muristan um 740 m, am Wilsonbogen ~709 m).

Davidsstadt: schmaler Sporn suedlich des Tempelbergs, ~50 Dunam (5 ha) (Wikipedia, d), nach Sueden abfallend von ~700 m
auf ~640 m am Siloah. Osthang zum Kidron steil und heute 8–10 m ueberschuettet; Westhang zum Tyropoeon 17 m ueberschuettet.
Der Sporn war also deutlich schaerfer als heute, das Kidrontal bei Gihon ~15 m tiefer.

Ophel: Sattel/Anstieg zwischen Davidsstadt und Suedmauer des Tempelbergs; Fels 692–695 m; Josephus' "Ophlas" lag am Sattel
an der SO-Ecke des Tempelbergs (Wikipedia Ophel, d).

Tempelberg: Ruecken, der von der Antonia (Fels ~747–750 m) ueber die Sakhra (743,7 m) nach Sueden faellt; herodianische
Plattform auf 737,6 m. Aussen: SO-Ecke ~44–49 m ueber Fels, Westmauer am Klageplatz ~27 m ueber Fels (Hof 737,6 gegen
Fels ~710), NO-Ecke im Bethzeita-Tal (Fels 38 m unter heutiger Oberflaeche).

Bezetha: Huegel noerdlich des Tempels, durch den Antonia-Graben (50 m breit, 8–18 m tief) vom Tempelruecken getrennt; um
30 ausserhalb der Mauer (Dritte Mauer erst unter Agrippa I., 41–44 n. Chr.), Gaerten und lockere Bebauung. Steinbrueche am
Nordrand: "Zedekia-Hoehle" (~200 m lang, bis 100 m breit, ~9 m unter der Strasse; von Herodes genutzt) (Wikipedia, d).
Gegenueber die abgearbeitete Felswand der Jeremia-Grotte.

Golgatha und Steinbruch: Der Bereich der Grabeskirche war ein Kalksteinbruch (Meleke), Hauptnutzung 9.–8. Jh. v. Chr.
(Broshi/Barkay) bis 1. Jh. v. Chr.; danach laut Corbo mit rotbrauner Erde und Steinsplitt bedeckt und als Garten genutzt
(Broshi/Barkay bestreiten die Erdschicht) (BAS Library, "Does the Holy Sepulchre Church Mark the Burial of Jesus?", a;
Gibson/Taylor 1994 nach biblearchaeology.org, a). Zahlen:
- Golgatha-Fels: ~7 m lang, 3 m breit, 4,8 m hoch (Hesemann 1999 nach Wikipedia Calvary, d); 4,5–5 m ueber dem Kirchenboden
  (a); Conder: Klippe 15 ft (4,6 m) ueber dem Boden der konstantinischen Basilika (d). [G]
- Gelaende um 30 etwa 1,2–1,5 m tiefer als spaeter; viel Fels wurde fuer Konstantins Kirche weggebrochen (Wikipedia, d). [S]
- Steinbruchtiefe: ueber 40 ft (12 m) oestlich der Helena-Kapelle (a); bis 14 m unter dem heutigen Kirchenboden (a);
  stellenweise ~6 m; in der Rotunde wenige cm bis ueber 2 m (Grabung 2022 ff., lpj.org, a). [G]
- Helena-Zisterne oestlich von Golgatha 66 ft (20 m) tief (Conder, d). [G]
- Sechs Graeber des 1. Jh. auf dem Kirchengelaende -> lag ausserhalb der Stadt (Bahat 2007 nach Wikipedia, d). [G]
- Ausdehnung des Steinbruchs: Spuren auch unter der Erloeserkirche (Lux) und im Muristan (1973–78); eine Flaechenangabe
  (oft genannt ~200 × 150 m) habe ich NICHT belegt gefunden.
Fuer das Modell: Golgatha als stehengebliebener Felsstumpf (Kuppe ~761 m nach Conder) am Ostrand einer unregelmaessigen,
5–12 m tiefen, teils mit Erde gefuellten Steinbruchmulde, die nach Sueden/Suedosten ins Quertal abfaellt (Fels im
Muristan 18–21 m unter der Kuppe).

Oelberg: Ruecken oestlich des Kidron mit drei Kuppen von Nord nach Sued – Skopus (820–826 m), mittlere Kuppe/at-Tur
(806–818 m), Berg des Aergernisses (735–747 m); 60–80 m hoeher als der Tempelberg. Kalk und weiche Kreide, wenig
verfuellt. Skopus: 66 und 70 n. Chr. Legionslager (Josephus, Bell. 2.528; 5.67) – um 30 unbebaut.

## 3. Bewuchs und Nutzung um 30

Gaerten und Baeume noerdlich/nordwestlich der Stadt: Titus liess 70 n. Chr. "alle Hecken und Mauern, welche die Bewohner
um ihre Gaerten und Baumpflanzungen gezogen hatten", niederreissen, die Fruchtbaeume zwischen Lager und Mauer faellen,
Senken auffuellen und Felsvorspruenge abtragen – vom Skopus bis zu den Grabmaelern des Herodes am Schlangenteich
(Josephus, Bell. 5.106–108 = 5.3.2; Gutenberg 2850, d). Vorher behinderten Graeben und schraeg laufende Gartenmauern die
Reiterei (Bell. 5.57, a). Fuer die Belagerungsdaemme wurde der Wald im Umkreis von 90 Stadien gefaellt (Bell. 6.5–8, a).
Also: um 30 dichter Guertel aus ummauerten Gaerten, Obst- und Olivenbaeumen im Norden und Nordwesten. [U, zeitnah]

Gennath-Tor ("Gartentor"): Ausgangspunkt der Zweiten Mauer an der Ersten Mauer (Bell. 5.146); Gaerten auf dem Huegel Gareb
(Golgatha-Seite) ausserhalb der Mauern noch 70 n. Chr., von Quellen/Zisternen bewaessert (Catholic Encyclopedia, a).
Joh 19,41: Garten mit Grab beim Kreuzigungsort. [U]

Oelberg: Name von den Olivenhainen an seinen Haengen (Wikipedia, d); Gethsemane = "Oelpresse" am Westfuss jenseits der
Kidron-Bruecke; Bethphage ("Haus der unreifen Feigen") und Bethanien am Osthang. [U]

Koenigsgarten: am Zusammenfluss von Kidron und Tyropoeon beim unteren Siloah-Teich (heute al-Bustan); ganzjaehrig Wasser
aus Gihon/Siloah, Obstgarten (Neh 3,15; Warren/Conder 1884 S. 294; Dalman 1930; nach Wikipedia King's Garden, d). Genaue
Ausdehnung unbekannt. [U/S]

Umland: im Umkreis von ~10 km 29 laendliche Siedlungen in hasmonaeischer Zeit; 44 % mit Ritualbaedern neben Wein- und
Oelpressen, 27 % mit Taubenhaeusern (Wikipedia Jerusalem during the Second Temple period, d). Terrassenbau an den Haengen
ist fuer Judaea allgemein belegt; eine Quelle mit Zahlen fuer die Stadthaenge um 30 habe ich nicht gefunden.

Graeberguertel (Abstand zur Stadt mind. 50 Ellen, m. Bava Batra 2,9): hunderte Felsgraeber im Norden (Sanhedria),
Osten (Kidronhang, Oelberg), Sueden (Hinnom, Akeldama, Ketef Hinnom), wenige im Westen (Wikipedia, d).
- Grab der Bene Hezir: 2. Jh. v. Chr. – stand um 30 sicher (Barag, IEJ 53, 2003; Wikipedia, d). In eine ~15 m hohe
  Felswand geschnitten, Boden ~6 m ueber dem Wandfuss.
- "Zacharias"-Monolith: 1. Jh. n. Chr. nach Hachlili 2005; andere halten es fuer etwa gleich alt wie Bene Hezir – um 30
  wahrscheinlich, nicht sicher.
- "Absalom"-Grab: 1. Jh. n. Chr. (Kloner/Zissu 2003; Hachlili 2005), ~20 m hoch – um 30 moeglich, nicht sicher. Wer
  vorsichtig sein will, zeigt nur Bene Hezir eindeutig und die beiden anderen unauffaellig.
- Silwan-Nekropole (9.–7. Jh. v. Chr.): Felsgraeber im Osthang gegenueber der Davidsstadt – vorhanden.
- Akeldama: Graeber der spaeten Zweiten-Tempel-Zeit am Suedhang des Hinnom nahe der Kidron-Muendung – vorhanden.
- Koenigsgraeber (Helena von Adiabene): erst um 50 n. Chr. – um 30 NICHT vorhanden.
- Grabmaeler des Herodes (Familiengrab westlich der Stadt beim Schlangenteich) und Jason-Grab – vorhanden.

Steinbrueche: Zedekia-Hoehle (Nordrand), Steinbrueche am Osthang des Westhuegels (Klageplatz, 722–740 m), alter Steinbruch
bei Golgatha (um 30 aufgelassen, Garten/Graeber).

Um 30 NICHT vorhanden oder fraglich: Dritte Mauer (41–44 n. Chr.); gepflasterte Stufenstrasse im Tyropoeon (fruehestens
30/31); Birket Israel (strittig); Ecce-Homo-Bogen und Gewoelbe ueber dem Struthion (hadrianisch); roemischer Ost-Cardo;
Goldenes Tor in heutiger Form; gepflasterte Roemerstrassen ins Land (erst nach 70).

Wege (allgemeiner Forschungsstand, keine Einzelmessung gefunden): nach Jericho ueber den Oelberg-Sattel und
Bethphage/Bethanien; nach Bethlehem/Hebron vom Westtor (beim Hippikus) suedwaerts ueber die Wasserscheide westlich des
Hinnom; nach Joppe/Emmaus vom Westtor nach Nordwesten; nach Samaria/Damaskus vom Nordtor auf der Wasserscheide. Die
Strasse Sichem–Jerusalem war schon in der Zweiten-Tempel-Zeit Hauptachse ('Atiqot, "Roads to the Holy City", IAA, a).
Um 30 unbefestigte Wege, stellenweise in den Fels gehauene Stufen.

Lager der Pessach-Pilger: Die meisten Pilger wohnten in Zelten rings um die Stadt und in den Doerfern der Umgebung
(J. Jeremias, Jerusalem zur Zeit Jesu; nach seetheholyland.net und cbcg.org, a); der Festbezirk schloss Bethphage ein.
Josephus nennt fuer Pessach 4 v. Chr. Zeltlager der Pilger "in der Ebene" vor der Stadt (Ant. 17.217 / Bell. 2.12 –
Stellen aus dem Gedaechtnis, nicht online gegengeprueft). Orte im Einzelnen (oberes Kidrontal, Oelberghang) sind
Folgerung, nicht Befund. [S/U]

## 4. Frei zugaengliche Karten mit Fels- oder Gelaendelinien (zum Georeferenzieren)

Alle auf Wikimedia Commons, gemeinfrei. Inhalt nur nach Titel/Metadaten – nicht angesehen.

1. Warren, "Rock contours of Jerusalem", PEF, um 1870, 1:2 500, 14358 × 11959 px (BnF). Die Felslinienkarte der ganzen Stadt.
   https://commons.wikimedia.org/wiki/File:Rock_contours_of_Jerusalem_-_by_Lieut._Col._C._Warren,_R.E._;_Palestine_Exploration_Fund_-_btv1b101042148.jpg
   Datei: https://upload.wikimedia.org/wikipedia/commons/4/4f/Rock_contours_of_Jerusalem_-_by_Lieut._Col._C._Warren%2C_R.E._%3B_Palestine_Exploration_Fund_-_btv1b101042148.jpg
2. Warren, "Rock contours of the noble sanctuary", PEF, um 1870, 1:1 000, 14988 × 11986 px. Felslinien des Tempelbergs und seiner Raender.
   https://commons.wikimedia.org/wiki/File:Rock_contours_of_the_noble_sanctuary_-_by_Lieut._Col._C._Warren,_R.E._;_Palestine_Exploration_Fund_-_btv1b101042165.jpg
   Datei: https://upload.wikimedia.org/wikipedia/commons/f/fd/Rock_contours_of_the_noble_sanctuary_-_by_Lieut._Col._C._Warren%2C_R.E._%3B_Palestine_Exploration_Fund_-_btv1b101042165.jpg
3. Schick/Zimmermann, "Terrainkarte von Jerusalem und Umgebung vor der Besiedelung" (1876), 11764 × 15347 px. Rekonstruiertes Urgelaende.
   Datei: https://upload.wikimedia.org/wikipedia/commons/a/a5/Carl_Zimmermann%2C_Terrainkarte_von_Jerusalem_und_Umgebung_vor_der_Besiedelung_%28FL51415413_2761974%29.jpg
4. Zimmermann, "Terrainkarte des heutigen Jerusalem und Umgebung" nach Wilson 1864–65 (1876), 2200 × 2791 px. Gegenstueck zu Nr. 3.
   Datei: https://upload.wikimedia.org/wikipedia/commons/1/17/Carl_Zimmermann%2C_Terrainkarte_des_heutigen_Jerusalem_und_Umgebung_%28FL6878720_2368222%29.jpg
5. Conder, "Rock site of Jerusalem" (1873), 2090 × 2988 px. Felsgrund mit Skarpen und antiken Resten.
   Datei: https://upload.wikimedia.org/wikipedia/commons/8/82/Claude_Reignier_Conder%2C_Rock_site_of_Jerusalem_%28FL6878580_2368014%29.jpg
6. Kuemmel, "Karte der Materialien zur Topographie des Alten Jerusalem" (Deutscher Palaestina-Verein 1904, Original 1:2 500), 2964 × 4237 px – fuer die Felszahlen zu klein aufgeloest; bessere Scans bei Yale (LUNA).
   Datei: https://upload.wikimedia.org/wikipedia/commons/4/47/Karte_der_Meterialien_zur_Topographie_des_Alten_Jerusalem_-_Gezeichnet_von_Oberlehrer_August_Kuemmel%2C_Barmen%2C_und_herausgegeben_von_Deutsche_Verein_zur_Erforschung_Palaestinas.jpg
7. Schick/Benzinger, "Naehere Umgebung von Jerusalem" 1894–95 (1:10 000), 10421 × 14555 px. Umland mit Hoehenlinien, Wegen, Graebern, vor der modernen Bebauung.
   Datei: https://upload.wikimedia.org/wikipedia/commons/8/8d/Conrad_Schick%2C_N%C3%A4here_Umgebung_von_Jerusalem_%28FL25567814_2367923%29.jpg
8. Wilson, Ordnance Survey 1864–65, 1:2 500, 9224 × 14202 px (BnF) – zweiter Scan der im Projekt schon vorhandenen Karte; Oberflaeche 1865 mit Hoehenpunkten in Fuss.
   Datei: https://upload.wikimedia.org/wikipedia/commons/e/ea/Ordnance_Survey_of_Jerusalem_-_by_Captain_Charles_W._Wilson_R.E._under_the_direction_of_Colonel_Sir_Henry_James%2C_R.E.F._R.S._etc.%2C_Director_of_the_Ordnance_Survey%2C_1864-65_-_btv1b53233115r.jpg
9. Wilson, Ordnance Survey 1865, zwei weitere Blaetter (14571 × 10210 und 14636 × 10210 px), vermutlich Umgebungskarte 1:10 000 – Inhalt pruefen.
   https://upload.wikimedia.org/wikipedia/commons/7/78/Charles_William_Wilson._Ordnance_Survey_of_Jerusalem._1865.jpg
   https://upload.wikimedia.org/wikipedia/commons/f/fd/Charles_William_Wilson._Ordnance_Survey_of_Jerusalem._1865._II.jpg
10. Vincent, "Jerusalem. Croquis topographique" (1912), 1764 × 2173 px.
    https://upload.wikimedia.org/wikipedia/commons/2/27/J%C3%A9rusalem_.jpg_Croquis_topographique_-_Dress%C3%A9_par_le_P._H._Vincent._Grav%C3%A9_et_imprim%C3%A9_par_Erhard_Fres.jpg
11. Guthe 1883, "Jerusalem nach Wilson mit Ergaenzungen von Schick, Zimmermann, Guthe", 1525 × 2300 px.
    https://upload.wikimedia.org/wikipedia/commons/7/7c/Jerusalem-_Nach_W.Wilson%27s_1864-65_und_Erg%C3%A4nzungen_von_C.Schick%2C_C.Zimmermann_und_H.Guthe.jpg
12. Nicole 1886, "Plan topographique de Jerusalem et de ses environs", 2100 × 2738 px.
    https://upload.wikimedia.org/wikipedia/commons/4/47/Plan_topographique_de_Jerusalem_et_de_ses_environs_-_dresse_en_1886_par_l%27abbe_H._Nicole._Grave_et_imprime_par_Erhard_Fres_Paris.jpg
13. PEF, "Jerusalem" (9978 × 7093 px), Inhalt unbekannt – pruefen.
    https://upload.wikimedia.org/wikipedia/commons/b/b9/Palestine_Exploration_Fund%2C_Jerusalem_%28FL169298856_3486750%29.jpg
14. Tafeln aus Warren/Conder 1884 (Flickr-Scans, 12 Dateien, ~2–3000 px), Suche auf Commons: "survey of Western Palestine-Jerusalem (1884)".
    Beispiel: https://upload.wikimedia.org/wikipedia/commons/d/db/The_survey_of_Western_Palestine-Jerusalem_%281884%29_%2814591905908%29.jpg
15. Survey of Palestine 1925–1945 (1:10 000, 1:5 000, 1:2 500) – moderne Hoehenlinien vor der dichten Bebauung:
    https://commons.wikimedia.org/wiki/Category:Survey_of_Palestine_maps_of_Jerusalem
Sammelkategorien: https://commons.wikimedia.org/wiki/Category:1870s_maps_of_Jerusalem ,
https://commons.wikimedia.org/wiki/Category:Ordnance_Survey_of_Jerusalem

Empfehlung: Nr. 1 und 2 georeferenzieren (Passpunkte: vier Ecken des Haram, Zitadelle, Damaskustor, Grabeskirche) und die
Felslinien (10-ft-Abstand) als neue Hoehen im Stadtgebiet uebernehmen; Nr. 3 fuer die Haenge ausserhalb.

## 5. Was am heutigen Modell zu aendern ist (Kurzfassung)

1. Kidron: Talsohle entlang der Ostmauer um ~10–12 m senken und 10–20 m nach Westen ruecken; bei Gihon um ~15 m
   (auf ~636–640 m); Osthang von Tempelberg und Davidsstadt um 8–10 m abtragen und steiler machen.
2. Tyropoeon: als durchgehende Rinne wiederherstellen – Fels ~709 m am Wilsonbogen, Strasse ~715 m; Klageplatz Fels
   ~710 m (heute ~731 m); am Robinsonbogen Strasse ~720 m; weiter nach Sueden bis ~625–634 m am Siloah. Heutige
   Oberflaeche liegt 12–22 m zu hoch.
3. Quertal: Senke vom Jaffator (Fels 766 m) nach Osten, Davidstrasse 12–27 m, Muristan ~18–21 m unter Golgatha-Kuppe.
4. Bethzeita-Tal: von Bethesda unter die NO-Ecke, dort bis 38 m unter heutiger Oberflaeche; Muendung in den Kidron 686 m.
5. Antonia: Felssockel ~747–750 m mit 9–12 m hoher Skarpe nach Sueden; Graben nach Norden 50 m breit, 8–18 m tief.
6. Hinnom: untere Haelfte 5–15 m tiefer; keine Einzelpunkte.
7. Golgatha: Felsstumpf (~761 m) am Rand einer 5–12 m tiefen Steinbruchmulde mit Gartenerde; Gelaende 1,2–1,5 m tiefer.
8. Oelberg, Skopus, Westhuegel-Plateau: heutige Hoehen behalten (nur Bebauung glaetten).

## 6. Nicht gefunden (ehrlich)

- Warrens Felshoehen in Fuss an den vier Ecken des Haram, am Goldenen Tor, unter dem Robinsonbogen (Originaltabellen gesperrt).
- Absolute Hoehe (m ue. M.) der herodianischen Strasse am Robinsonbogen und am Wilsonbogen (nur abgeleitet).
- Gemessene Felstiefen im Hinnomtal und im Kidron zwischen SO-Ecke und Gihon.
- Flaeche und Rand des Golgatha-Steinbruchs; Felshoehe des Steinbruchbodens in m ue. M.
- Belegte Lagerplaetze der Pilger; belegter Verlauf der Wege um 30; Terrassen an den Stadthaengen.
- Bahat (Illustrated Atlas), Kenyon (Digging Up Jerusalem), Geva, Reich/Shukron: nur ueber Zweitstellen, keine Seiten gelesen.

## 7. Tabelle der verorteten Hoehen

x, y in Metern um den Felsendom (x Ost, y Nord), ±20–30 m. "Heutige Hoehe": Literaturwert, sonst Wert aus
data/gelaende.npz (mit "DEM" markiert; geglaettet, enthaelt Gebaeude). "abg." = von mir abgeleitet, nicht gemessen.

| Punkt | x | y | heutige Hoehe | Hoehe um 30 | Quelle |
|---|---|---|---|---|---|
| Fels es-Sakhra | 0 | 0 | 743,7 | 743,7 (Fels) | Wilson/Warren [G] |
| Tempelhof (Plattform) | 0 | -100 | 737,6 | 737,6 | Wilson; Ritmeyer 1989 [G] |
| Antonia, Felssockel | -100 | +262 | 751 DEM | 747–750 (Fels) | templemount.org T. VII; Conder [S] |
| Antonia-Graben (Mitte) | -100 | +310 | ~752 DEM | Sohle 8–18 m unter Felssockel, 50 m breit | Wilson 1881; Conder [G/S] |
| Struthion-Teich | -167 | +255 | 758 DEM | Becken 4,5–6 m tief am Skarpenfuss | Wightman 1991 [G] |
| SO-Ecke Tempelberg, Mauerfuss | +170 | -250 | ~718 (19. Jh., abg.); 709 DEM | Fels ~694 (abg.) | Warren: 80 ft Schacht, 160 ft Mauer [G], Absolutwert abg. |
| Kidron gegenueber SO-Ecke | +280 | -250 | 677 DEM (bei x=+300) | ~665–666 (abg.), 9–21 m weiter westlich | Warren: 38 ft tiefer [G] |
| Kidron gegenueber Goldenem Tor | +300 | 0 | 687 DEM | ~676–678 (abg., -9 bis -11 m) | Conder 30 ft; Warren [S] |
| NO-Ecke Tempelberg | +205 | +235 | 725 DEM | Fels ~687 (abg., -38 m) | Wilson 1880 / Conder: 125 ft [G], Absolutwert abg. |
| Muendung Bethzeita-Tal in den Kidron | +300 | +100 | 686 | <=686; antik tiefer, Betrag unbekannt | EJ [G] |
| Bethesda, Suedbecken | +41 | +376 | 742 DEM | Beckensohle bis 13 m tiefer | Wikipedia (Gibson) [G] |
| Wilsonbogen, Talsohle | -115 | -135 | ~731 | Fels ~709; Strasse ~715 (abg.) | Wilson 1880; Bahat; Conder [G], Absolutwert abg. |
| Klageplatz an der Mauer | -120 | -185 | 730,6–731 | Fels ~710; Pflaster ~716 (abg.) | Ritmeyer 1989: 68 ft; Hadashot 121 [G], abg. |
| Klageplatz Westrand, Felsklippe | -200 | -190 | ~731 | Fels 740 (SW) bis 722 (NO) | Hadashot 121 (2009) [G] |
| Robinsonbogen, Strasse | -112 | -238 | ~720 (freigelegt); 730 DEM | Strasse ~719–721 (abg.); Fels 2,5–6 m tiefer | Wikipedia (Mazar); Hadashot 127 [G], abg. |
| SW-Ecke Tempelberg | -110 | -250 | 729 DEM | Fels ~21 m unter Boden 1968 (~707–708, abg.) | B. Mazar nach Penn Museum [G], abg. |
| Ophel, Fels | +67 | -425 | 695 DEM | 692–695 | Tel Aviv 50 (2023) [G] |
| Davidsstadt-Ruecken (Mitte) | +15 | -487 | 698 DEM | ~700 (Fels nahe Oberflaeche) | Conder [S] |
| Tyropoeon westlich der Davidsstadt | -80 | -500 | ~700 DEM | ~17 m tiefer (abg. ~683) | Crowfoot 1927 [G], abg. |
| Gihon-Quelle | +94 | -548 | 660 DEM (Hang) | 636,1 (Quellaustritt) | Conder: 2 087 ft [G] |
| Kidron bei Gihon | +150 | -548 | 654 DEM | ~636–640 (abg.) | MFA: 15 m Schutt [S] |
| Siloah, Teich am Tunnelausgang | -38 | -825 | 642 DEM | Boden 634,0–634,3 | Conder [G] |
| Unterer Siloah-Teich / Koenigsgarten | 0 | -880 | ~640 DEM | ~625 | Itzhaki 1980 nach Wikipedia [S] |
| Muendung Tyropoeon in den Kidron | +50 | -950 | 617 | <=617 | EJ [G] |
| Muendung Hinnom in den Kidron | +50 | -1250 | 606 | <=606 (Hinnom unten 5–15 m tiefer) | EJ; Cath. Enc. [G/S] |
| Bir Eyub (Lage ungefaehr) | +30 | -1300 | 621 DEM | Brunnen 38 m tief | Conder [G] |
| Akeldama | -238 | -1064 | 659 DEM | Felsgraeber im Hang, wie heute | Wikipedia [G] |
| Jaffator, Sattel | -738 | -166 | 775 DEM | Fels 766,2 | academia.edu/128359548 [G] |
| Davidstrasse (Mitte) | -500 | -150 | ~765 DEM | 12–27 m tiefer | Conder [S] |
| Muristan SO, Sohle Quertal | -470 | -100 | 762 DEM | <=740 (Fels; >21 m unter Golgatha-Kuppe) | Conder [G] |
| Golgatha (Felskuppe) | -538 | +37 | 761,1 (Conder) / 767,5 (Cath. Enc.); 772 DEM | 761 (Kuppe), Umland 5–12 m tiefer (Steinbruch) | Conder; Hesemann [G] |
| Hiskia-Teich (Amygdalon) | -595 | -91 | 768 DEM | Becken 73 × 43 m, Fels als Boden | Wikipedia [G] |
| Westhuegel, Plateau (Zion) | -643 | -702 | 762–765; 777 DEM | 762–765 | Conder; Wikipedia [G/S] |
| NW-Ecke der Altstadt | -937 | +189 | 786,7 | ~787 | ISBE [G] |
| Sultansteich / Hinnom West (ungefaehr) | -842 | -499 | 742 DEM | bis 5–15 m tiefer (nur pauschal) | Cath. Enc. [S] |
| Grab der Bene Hezir | +353 | -172 | – | Boden 6 m ueber Fuss der 15-m-Wand | Barag 2003 [G] |
| "Absalom" | +337 | -116 | 691 DEM | Monument ~20 m hoch (um 30 unsicher) | Kloner/Zissu [G] |
| Oelberg, at-Tur | +803 | +37 | 808–818 | wie heute | Britannica; Wikipedia [G] |
| Skopus | +830 | +1608 | 820–826 | wie heute | Britannica; Wikipedia [G] |
| Berg des Aergernisses (ungefaehr) | +420 | -780 | 735–747 | wie heute | Cath. Enc.; Wikipedia [G] |
