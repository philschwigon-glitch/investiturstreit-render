# Kaiphas – Arbeitsstand

Drittes Erklärvideo des Kanals, Baukasten aus `../ballonflucht-1979/code` übernommen. Aufnahme: `audio/Kaiphas_komplett.mp3`
(29:38 min, englisch). Branch `claude/kaiphas-video`, kein Pull Request.

## Regeln (vom Nutzer, gelten immer)
- Anspruch: ein Meisterwerk, das die Zuschauer packt – jede Entscheidung (Kamera, Licht, Bewegung, Timing, Details) daran messen.
- Look: stilisierter Animationsfilm, gesichtslose schlanke Figuren, große ruhige Falten, warmes Gegenlicht, Dunst, gemalter Himmel.
- Leitplanke: Referenzbild nur für Licht, Farbe, Material – nicht für Detailgrad. Stil des Kanals (Ballonflucht, Sarajevo) halten:
  vereinfachte 3D-Kartenwelt, klare Formen, lesbar aus der Distanz; keine detaillierten Gesichter, keine fotorealistischen Texturen.
  Qualität über Licht, Schatten, Farbe, Kamera, Bewegung, Timing. Im Zweifel näher an Ballonflucht.
- Größere Renders laufen über Vast (Ablauf in `UEBERGABE.md` Abschnitt 5); Maschine danach sofort zerstören.
- Auf dem Tempelberg sind alle barfuß (Mischna Berakhot 9,5). Fransen nur angedeutet.
- Kaiphas trägt weißes Leinen; der Ornat erscheint nur als Gewand (Kammer in der Antonia), nie an ihm.
- Regie für 0:00–1:27: `quellen/regie-0000-0127.md` (Plansequenzen statt Schnitte; Prüfliste vor jedem Render).
- Nie eine Figur skalieren oder ausblenden, um der Kamera Platz zu machen; alle Füße auf der gemeinsamen Bodenfunktion.
- Jedes Bild ist reine Funktion der Zeit (kein Zustand zwischen Bildern). In jeder Menge gehen 30–40 %, der Rest bewegt sich sichtbar.
- Ergebnis selbst in Bewegung und gegen den Ton prüfen, nicht nur an Kontrollblättern.
- Genauigkeit vor Effekt. Im Bild KEINE Kennzeichnung je Element; höchstens einmal dezent zu Beginn „Rekonstruktion“ (Rückmeldung 7).
- Kein stummer Vorlauf (Rückmeldung 28): Der Ton beginnt bei 0:00, das Bild folgt dem Ton, Länge 1:27 wie die Aufnahme (Videozeit =
  Tonzeit). Die Fahrt Südtor, Stufenstraße, Steigflug über das Tal bleibt, liegt aber unter den ersten Sätzen; „edge“ bei 15,42 s,
  „court“ bei 17,74 s. Zeitangaben in Rückmeldungen bis 27 meinen die alte Zählung (+14 s). Kein Wischen.
- Kein Flimmern (Rückmeldung 28): Nahgrenze der Kamera je Bild aus dem Tiefenbild (`nahgrenze`), Flimmerprüfung mit
  `werkzeug/flimmer.py` über die GANZE Version vor jeder Abgabe.
- Kamera wie eine Drohne mit Gimbal (Rückmeldung 31): Blick dreht nie schneller als 15 Grad/s, läuft weich ein und aus, kein Richtungswechsel
  unter 2 s; `fahrt.Gimbal` erzwingt das je Einstellung, Kehrtwenden werden als Rückwärtsflug gelöst. Vor jeder Abgabe Drehrate messen.
- Feine Reihen (Stufen, Säulen, Fugen) flimmern in der Ferne (Rückmeldung 31): Stufen einfarbig und mit Marke `STUFE` (Shader glättet sie
  fern zu einer Fläche), Bewegungsunschärfe überall, wo das Bild sich schnell verschiebt (`teilbilder`). Ziel unter 3 % je Zeitfenster.
- Flugtempo (Rückmeldung 32): höchstens 25 m/s unter 30 m Höhe, höchstens 45 m/s im hohen Überflug, mindestens 1,5 s weich ein und aus;
  weniger Weg je Satz statt schnellerem Flug, sonst weiche Überblendung (`Szene._zuege`) oder höherer Bogen. Bodenbewegung im Bild unter
  etwa 30 Bildpunkten je Bild bei 720p; vor jeder Abgabe `werkzeug/dreh.py` (Tempo, Drehrate, Bildpunkte je Bild).
- Anti-Aliasing (Rückmeldung 32): Subpixel-Jitter (`JIT`, 4 Abtastungen je Bild, gleiche Zeit); Säulen und Pflaster tragen wie die Stufen eine
  Marke und werden ab wenigen Bildpunkten vereinfacht schattiert. Ziel unter 3 % je Fenster (`werkzeug/fenster.py`).
- Vast (Rückmeldung 32): Klon-Limit 8 min, Fertig-Limit 18 min, Ersatz nur nach 3 min stillem Protokoll; Startzeit nennen.
- Regieplan (Rückmeldung 33): keine Vollrender, bis die Probe-Suite besteht. Reihenfolge: Messen – globale Vorfilterung – Probe-Suite auf
  Vast (2-s-Stücke, `TEILE=44`) – Kameraprüfung – erst dann Gestaltung. Jede fertige Probe sofort pushen. Prüfversionen in 1080p.
- Flimmermaß (Rückmeldung 33): gültig ist nur `werkzeug/flimmer_ref.py` – Kandidat gegen eine Referenz mit mindestens 64 Abtastungen je
  Bild, ohne Bewegungsausgleich, je Kachel 64×64 in 1080p; bestanden erst, wenn jede Kachel unter 3 % liegt. Probestücke dafür fast
  verlustfrei (`CRF=4`), sonst misst man die Kompression. `flimmer_kachel.py` und `fenster.py` sind an Philipps Fundstellen blind.
- Abtastung (Rückmeldung 33): regelmäßiges Unterpixel-Gitter (`JIT=16`, 4×4 je Renderpunkt), nie zufallsartige Versätze. Keine Einzelflicken
  je Bauteil; reicht die globale Regel nicht, melden (Entscheidung über Blender), nicht eigenmächtig umbauen.
- Kamera (Rückmeldung 33): mindestens 1,5 m Abstand zu jeder Fläche; jede Fahrt ist EIN zweifach stetiger Spline (`fahrt.Fahrt`), nie
  Spitze für Spitze glätten; Fahrten an Blenden und Ortswechseln laufen schon bzw. weiter (`frei=`), außen kein Schub. Vor jedem Commit an
  der Bahn `python3 werkzeug/kamera.py [VIDEO]`: Wandabstand, Beschleunigung ≤ 12 m/s², Ruck ≤ 60 m/s³, Tempo 25/45 m/s, Drehrate 15 °/s, Nähte.
- Auf dem Hof laufen alle (Rückmeldung 33, Q2); Ausnahme nur Händler und Opfernde mit sichtbarer Leerlaufbewegung. Einstieg 0–4 s lesbar
  (Stadttor erkennbar, Belichtung weich über mindestens 1,5 s). Das ersetzt „30–40 % gehen“ für den Hof.
- Einstieg (Rückmeldung 34, ersetzt Q3): kein Torgang, M1 bleibt. Bild 1 zeigt Südmauer mit Hulda-Toren, Südtreppe und die ganze Königliche
  Halle als Bauwerk; Aufblende nur von 75 auf 100 % in 0,6 s. Q2 ist mit 75 % Gehenden abgenommen.
- Licht (Rückmeldung 34): Das warme Gegenlicht der Testfahrt Fassung 2 ist der Maßstab. Frei ist NUR der Sonnen-Azimut, je durchgehender
  Einstellung (`SONNE_AZ` in `c00_hof.py`), in einer Fahrt höchstens 1 °/s Drift; Höhe, Farbe, Stärke, Dunst, Grading bleiben. Menge im
  Gegenlicht, Totale 64–69 s mindestens Dreiviertel-Gegenlicht von links mit langen Schatten. A/B gegen Testfahrt 2 committen.
- Die Flimmermessung (sieben Stellen, CRF 4, 64er-Referenz) gilt nur am Endstand (Bahn, Menge, Licht), danach erst der Vollrender.
- Geschichte vor perfekter Kamera (Rückmeldung 35, Projektleitung): einfacher Weg oder harter Schnitt statt aufwendiger Fahrt; keine
  Einzelmessungen je Stelle mehr, nur EINE Schlussmessung vor dem Vollrender. Ziel: zügig eine runde, gut erzählte Version.
- Keine leeren Einstellungen (Rückmeldung 35): kahle Mauer, leerer Raum nur mit Handlung (Diener mit Lampe, Rauch, Licht durch die Tür),
  sonst kürzen. Figuren nah nie frontal und starr: Halbtotale, Silhouette im Gegenlicht, Variation in Haltung und Tempo. Kaiphas ist als
  Person im Bild, wo der Sprecher ihn nennt. Hof im Gegenlicht bleibt wie 8b53fae; Totale warm wie Testfahrt 2 (Himmel, goldener Dunst).
- Niemand geht im Gleichschritt (Rückmeldung 31): eigene Schrittlänge und schwankendes Tempo je Mensch, Gewicht aufs Standbein.
- Kaiphas steht am Südrand im Osten vor der Königlichen Halle. Gelände von Hand nach Grabungswerten (Orientierung: Ritmeyer). Kammer: verdeckter Schnitt durch dunkle Maueröffnung.
- Das Jerusalem-Modell ist das Herzstück: dort echter Aufwand (Grundriss, Proportionen, Architektur, Belebung, bester Forschungsstand);
  kein unverhältnismäßiger Aufwand für Einmal-Effekte (Rückmeldung 8). Plan: `quellen/plan-jerusalem.md`.
- Menge organisch, nie als Teppich: Familien zu 3–6, einander zugewandte Gruppen, freie Gassen an den Wegen, dichter zu Toren und
  Heiligtum, Schattensucher an den Hallen, einzelne Sitzende; Blickrichtungen gemischt (Rückmeldung 9). Boden: große Platten, Staub, kein Weiß.
- Look der Testfahrt (Licht, Farbstimmung, Morgenschatten, Figurenlook, Bodenkontakt) ist der Maßstab und wird nicht mehr verändert.
  Vor jeder Änderung, die ihn berühren könnte: A/B am selben Bild gegen `quellen/referenz/` (Rückmeldung 10).
- Zeigen statt schreiben: Schrift nur für Jahr, Ort, Zahl, Bauteil. Nie den Sprecher nacherzählen.
- Jede Einblendung aufs Wort. Sprechertext wird nicht gekürzt.
- Menschen zeigen, mit glaubwürdiger Körperlogik: nichts schwebt, nichts geht durch etwas hindurch, Menschen gehen.
- Gezeichnete Bilder (Higgsfield) nur nach Freigabe. Keine Porträts realer Personen.
- Musik und Geräusche erst ganz am Schluss, als Auswahl. 4K erst am Schluss.
- Nichts Privates, keine Schlüssel ins Repository. Fremde Vast-Instanzen nicht anfassen.
- Rückmeldungen wörtlich nach `quellen/rueckmeldung-N.md`, daraus folgende Regeln hier eintragen.

## Technik und Stand
Stehen in `UEBERGABE.md` (Abschnitte 1, 2, 5, 7, 8) – dort nachlesen, diese Datei hält nur die Regeln.
Kurz: Szenen `python3 code/cXX.py still OUT t | sheet OUT t1 … | video [t0 t1]`, Prüfvideo
`python3 werkzeug/schnittfassung.py RENDERORDNER ausgabe --hoehe 720`. Farben: Rom = Rot, Hervorhebung = Bernstein, Jünger später = blaue Lichter.
Annahmen in `quellen/entscheidungen.md`, Rückmeldungen in `quellen/rueckmeldung-N.md` (zuletzt 35).

## Quellen: Gewichtung (Rückmeldungen 14, 15)
- Maße und Lage: Josephus, Middot, Ritmeyer (Plan; BAR 15:6, 1989). Befunde in `quellen/faktencheck.md` D–F.
- Gelände, Täler, Stadtgrundriss: Ordnance Survey of Jerusalem 1865 (Wilson) – beim Gelände-Baustein verwenden.
- `quellen/referenz-philipp/` (15 Skizzen, Liste dort): nur Anlage, Stimmung, Licht, Requisiten. Keine Maße, kein Look.
- Israel-Museum-Modell: nur Stimmung und Dichte. SketchUp-Modell: höchstens Blickvergleich, keine Geometrie.
- Recherche des Nutzers: `quellen/faktencheck-tempel-recherche.md`; `quellen/extern/` (Ordnance Survey 1865, BAR-Volltext). Ein System je Bauteil:
  innerer Bezirk und Haus nach Middot, Josephus nur wo Middot schweigt oder das Bild es braucht (`faktencheck.md` H).
