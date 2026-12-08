# Rueckmeldung 5 des Nutzers (8.12.) – zweiter Abschnitt (7:26–Schluss), gilt sinngemaess fuers ganze Video

Zeiten des Nutzers = Laufzeit des Pruefvideos. **Aufnahmezeit ta = Videozeit + 445,9 s.** In Klammern jeweils ta.
Szenen (Videozeit): c06 0:00–1:24 · c07 1:24–2:25 · c08 2:25–3:14 · c09 3:14–5:11 · c10 5:11–6:56 · c11 6:56–7:57 ·
c12 7:57–9:07 · c13 9:07–10:19 · c14 10:19–11:45 · c15 11:45–13:35 · c16 13:35–14:53 · c17 14:53–16:32 · c18 16:32–18:43 · c19 18:43–20:42.
Die Zuordnung zu Szenen ist von mir geschaetzt – wenn ein Punkt an der Szenengrenze liegt, im Transkript (`quellen/transkript.srt`) nachsehen.

## Allgemeine Regeln (ueberall)
A. **Textregel** (siehe CLAUDE.md „Rueckmeldung 4“): Text nur, wenn er etwas benennt (Jahr/Datum, Ort, Zahl, Bauteil, kurze Sachaussage).
   Nichts, was den Sprecher nacherzaehlt. Keine Bildunterschriften, die das Bild nur wiederholen. Im Zweifel raus und ZEIGEN.
B. **Kein Flimmern.** Sofa, Sessel, Stuehle, Haus (gelb), Boden, Figuren, Baeume flimmern an vielen Stellen (deckungsgleiche/zu nahe
   Flaechen, duenne Geometrie in Bewegung). Jede Einstellung mit Kamerabewegung an 3 eng benachbarten Bildern (Abstand 1/30 s) pruefen.
C. **Staedtelichter weg.** Die gelben Lichthaufen der Staedte stoeren. Fernkarten: nur Rot/Blau, Grenze, wenige Namen (die, um die es geht,
   plus hoechstens Berlin/Leipzig/Dresden zur Orientierung). `umland.py` wird dafuer umgestellt (Lichter standardmaessig aus).
D. **Figuren hochwertiger** (Vorbild: `quellen/vorbild/65.webp`, `66.webp`, `67.webp` – Holzspielzeug-Figuren, glatte runde Koepfe ohne
   Gesicht mit Haarkappe, Strickpullover, warmes Lampenlicht, weiche Schatten, Tapete, Dielen). `innen.py` wird dafuer ueberarbeitet
   (Schnittstelle bleibt). Gilt auch fuer Abschnitt 1.
E. **Logik/Koerper:** keine Haende/Arme durch Tischbeine, Modelle, Stoff, Zeitung, Naehmaschine; keine Menschen in der Ballonhuelle; Autos
   fahren AUF der Strasse in Fahrtrichtung; niemand verschwindet ploetzlich; Menschen GEHEN (Gehzyklus), statt zu gleiten.
F. **Fahrten professioneller:** Das Auto ist beim Einstieg in die Einstellung schon ein Stueck gefahren (gefahrene Linie sichtbar), faehrt
   in glaubwuerdigem Tempo, Umgebung detaillierter (Doerfer, Baeume, Felder), Kamera ruhig mitfahrend.
G. **Alle sind dabei:** Auf der Lichtung/im Steinbruch/bei Flucht stehen immer BEIDE Familien (bzw. die, die laut Text dabei sind) – nicht
   nur zwei Maenner.
H. **Uebergaenge** zwischen Einstellungen sauber (Ueberblendung/Kamerafahrt statt Aufploppen).
I. **Zeitstrahl** (wie in c05, gelobt) als wiederkehrendes Element unten: „wo sind wir zeitlich?“ – gemeinsames Modul `code/zeit.py`.
J. **Nur eine rote Grenzlinie.** Stellenweise sind zwei rote Linien zu sehen (genaue OSM-Linie + grobe Natural-Earth-Linie) – der Nutzer
   versteht das nicht. Immer nur EINE Linie zeichnen.
K. Keine „AI illustration“-Zeile, keine Zeitanzeige. Eigenkritik: jede Szene selbst kritisch durchsehen und Gefundenes mit beheben.

## Einzelpunkte
- 0:00 (c06): Anfangskarte ohne Staedtelichter, nur Blau/Rot.
- 0:18 (c06, ta 464): Strassen vor Ort wenn moeglich genauer/detaillierter (kein Muss).
- 0:27 (c06, ta 473) „as far out of reach as the moon“: kleine Grafik mit der Entfernung zum Mond (Grenze ~35 km vs. Mond 384.400 km) – ZEIGEN.
- 0:28 „two families live in this town“: Hinzoomen wie jetzt (gut). 0:30: Haus flimmert beim Hinzoomen. Uebergang Haus -> Szene im Haus sauberer.
- 1:06 (c06, ta 512): Es sieht aus, als hielten die Maenner Haendchen – sie sollen wild gestikulieren.
- 1:20 (c06, ta 526): gelbes Haus flimmert in der Kamerabewegung. 1:24: orangener Sessel flimmert, Sofa rechts vom Kind auch.
- c07: „A BALLOON FESTIVAL IN AMERICA“ unter dem Bild weg (sieht man). 2:27 (c08-Anfang): Sofa und Sessel flimmern.
- 2:57–3:00 (c08, ta 623–626, Fahrt Gera): Auto soll schon weiter sein (gefahrene Linie sichtbar), nicht so schnell; professioneller. Die
  Staedteuebersicht mit Gera ist gut (aber Regel C).
- 3:19 (c09, ta 645) Naehen: gut; Figur veredeln. 3:28 (ta 654) „by the end of April the thing is finished“: Zeitstrahl unten:
  Mauerbau 1961 -> Idee zur Flucht (Datum laut Text/Quelle) -> dieser April.
- 3:34 (c09) Fahrt: professioneller. 3:48, 3:52 (ta 674–678): die ganze Familie/beide Familien stehen dabei, nicht nur zwei Maenner.
- 4:03 (ta 689) „race off“: alle Familienmitglieder sichtbar auf der Flucht.
- 4:13 (ta 699): Text „From now on they can't be sure nobody saw them“ weg.
- 4:21 (ta 707) und 4:34 (ta 720): Haende/Arme gehen durch die Fuesse des Modells auf dem Tisch (gruenes Hemd linker Arm, blaues Hemd rechter
  Arm, Frau auch). Arme muessen nicht auf dem Tisch liegen – zurueckgelehnt sitzen und beobachten.
- 4:46 (ta 732) „they settle for taffeta“: Personen ausblenden, die 3 Stoff-Optionen gross mit Bezeichnung; die gewaehlte leuchtet auf.
- 4:56 (ta 742) Karte Leipzig: keine Lichter, wenige Namen (Berlin, Leipzig, evtl. Dresden).
- 5:06 -> 5:07 (ta 752–753): Uebergang professioneller.
- 5:12 (c10, ta 758) Naehszene gut, aber: Arm geht durch den Stoff, linker Arm steckt in der Maschine. 5:18 (ta 764): „ONE WEEK“ ergibt
  keinen Sinn (Darstellungsfehler) – pruefen/entfernen. 5:16: Szene grundsaetzlich gut, weiter optimieren.
- 5:20 (ta 766) Fahrt hinaus: nicht schlecht; Umgebung detaillierter/hochwertiger. 5:26/5:27 (ta 772): alle Personen stehen dabei.
- 5:38 -> 5:40 (ta 784–786): Uebergang unsauber. „keep trying for months“: Zeitraffer einbauen.
- 5:46 (ta 792) Fahrt: nicht optimal. ~5:50 „every one of these trips, someone could stop them“: Bild cooler – z. B. sie werden aus dem
  Nachbarfenster beobachtet, wie sie den Ballon wieder einpacken (neues Bild noetig -> im Bericht Prompt vorschlagen ODER im Modell zeigen).
- 5:53/5:54 (ta 799): viel Flimmern im Zimmer. 6:07 (ta 813): alles flimmert. 6:10 (ta 816): Idee gut, Ausfuehrung besser.
  6:23 (ta 829): Stuehle, Sessel, Sofa flimmern.
- 7:23 (c11, ta 889): KEINE Illustration, kein Text – die Szene im MODELL zeigen (lenkt sonst von der spannenden Szene ab).
- 7:43 (c11, ta 909) „Peter creeps off to find out“: er soll GEHEN/schleichen, nicht starr gleiten. 7:51/7:52 (ta 917): keine Illustration.
- 7:58 (c12, ta 924): historisch pruefen, WO im Grenzstreifen sie sind (jetzt bei den Wachtuermen) – muss zur Ueberlieferung passen
  (Nutzer glaubt, es stimmt; pruefen und im Bericht begruenden).
- 9:19 (c13, ta 1005): Auto faehrt in der Wiese statt auf der Strasse; bis 9:22 Heimfahrt schlecht – NEU und viel besser.
- 9:27–9:43 (ta 1013–1029): Boden flimmert durchgehend. Text „The investigators trace it on the map“ weg.
- 10:41 (c14, ta 1087): Staedtelichter stoeren. „the one where two men paid by cheque“: RUECKBLENDE zeigen, wie einer mit seinem Namen
  bezahlt (Scheck mit Namen – ohne echten Namen lesbar zu machen: nur andeuten).
- 11:11 -> 11:13 (ta 1117–1119): Uebergang professioneller. 11:23 (ta 1129): Texte unten in der Mitte raus.
- 11:28 (ta 1134): er haelt die Zeitung falsch, Haende gehen durch die Zeitung.
- 11:48 (c15, ta 1154): Flimmern im Wohnzimmer. 12:12 (ta 1178): Bild gut, aber zu lange gezeigt; Text unter dem Bild raus.
- „a little here, a little there“ (c15): nicht dauernd das Auto – zeigen, WO sie einkaufen: verschiedene Laeden leuchten auf der Karte
  nacheinander auf. KEINE Linien nach Westdeutschland (dorthin kommen sie nicht).
- 12:16–12:22 (ta 1182–1188): Konzept komplett neu – viel zu viel los, der Zuschauer versteht nichts. Einfach und klar.
- 12:38 (ta 1204): Zeitstrahl einblenden. 12:53 (ta 1219): Text oben links raus.
- 13:04 (ta 1230): gut, aber Sofa/Sessel flimmern; Text unten „a weather report …“ raus. Autofahrt auf der Karte wieder besser.
- 13:46 (c16, ta 1272) Ankunft Lichtung: Auto faehrt schraeg und doch gerade (Fahrtrichtung = Ausrichtung!); der auf dem Motorradsitz
  verschwindet ploetzlich.
- „the burner roars“ (c16): Menschen stecken in der Ballonhuelle – beheben. 14:00–14:15 (ta 1286–1301): der ganze Text raus.
- ~15:00 (c17): zwei rote Linien verwirren (Regel J).
- 16:37 (c18, ta 1443) bis mindestens 17:02: alle Figuren flimmern durchgehend, Baeume auch.
- 16:51 (ta 1457) „soldiers along the border“: viele kleine Punkte/Figuren = suchende Soldaten zu Fuss auf der Karte, nicht nur Scheinwerfer.
- 17:09 (ta 1475): Karte ohne Lichter; Text oben links raus. 17:58 (ta 1524): Szene super, nichts aendern.
- 18:36 (ta 1562): zu viel leuchtet gleichzeitig – das Wichtigste staerker, das Unwichtige schwaecher.
- 18:14–18:42 (ta 1540–1568): alle flimmern. 18:41: alle liegen sich in den Armen – emotionaler, im Modell.
- 19:12 (c19, ta 1598): Stasi-Ermittler im Naehzimmer zeigen, wie er den Raum inspiziert.
- „watch both families in the West“ (c19): NICHT wieder das alte Haus – sie leben jetzt in einem anderen Haus im Westen.
- 19:27 (ta 1613): alle flimmern; mehr in den Armen liegen.
- 19:41 (ta 1627) „or died at the borders of other eastern countries“: Lichter an der falschen Stelle (an der Grenze zum Blauen) – sie
  gehoeren an Grenzen im Osten/Sueden (Richtung Polen/CSSR, Ungarn, Bulgarien …). Uebrige Lichter passen. 19:46: passt.
- 20:17–20:19 (ta 1663–1665): Standard-Zeitstrahl einblenden.
