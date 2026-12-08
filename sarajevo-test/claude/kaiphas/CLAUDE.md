# Kaiphas – Arbeitsstand

Drittes Erklärvideo des Kanals, Baukasten aus `../ballonflucht-1979/code` übernommen. Aufnahme: `audio/Kaiphas_komplett.mp3`
(29:38 min, englisch). Branch `claude/kaiphas-video`, kein Pull Request.

## Regeln (vom Nutzer, gelten immer)
- Genauigkeit vor Effekt. Angenommenes klein im Bild kennzeichnen.
- Zeigen statt schreiben: Schrift nur für Jahr, Ort, Zahl, Bauteil. Nie den Sprecher nacherzählen.
- Jede Einblendung aufs Wort. Sprechertext wird nicht gekürzt.
- Menschen zeigen, mit glaubwürdiger Körperlogik: nichts schwebt, nichts geht durch etwas hindurch, Menschen gehen.
- Gezeichnete Bilder (Higgsfield) nur nach Freigabe. Keine Porträts realer Personen.
- Musik und Geräusche erst ganz am Schluss, als Auswahl. 4K erst am Schluss.
- Nichts Privates, keine Schlüssel ins Repository. Fremde Vast-Instanzen nicht anfassen.
- Rückmeldungen wörtlich nach `quellen/rueckmeldung-N.md`, daraus folgende Regeln hier eintragen.

## Technik
- Einrichten: `werkzeug/einrichten.sh`. Szenen: `python3 code/cXX.py still OUT t | sheet OUT t1 t2 … | video [t0 t1]`
  (Ausgabe nach `ausgabe/` oder `OUTDIR`). Rund 1 s je Bild in 1080p (llvmpipe); mehrere Prozesse über Zeitabschnitte parallel.
- `code/antike.py`: Figuren (Pilger, Hoherpriester mit benannten Teilen, Soldat, Mengen-Körper).
- `code/tempel.py`: Tempelberg (Plattform 300 × 480 m, Hallen, Königliche Halle, Heiligtum, Antonia, Stadt, Mauern).
  Gelände und Stadt sind SKIZZE (keine Höhendaten/OSM in dieser Umgebung erreichbar) – im Bild so gekennzeichnet.
- `code/hof.py`: gemeinsame Kulisse `Hof` (Menge ≈ 24.000 Instanzen, Posten auf den Dächern, Kaiphas, Läufer), Morgenlicht `TAG`.
- `code/karte.py` (Mittelmeer-Einschub, Natural Earth), `code/woche.py` (Wochenstrahl MON–SUN).
- Wortzeiten: `quellen/worte.tsv` ist GESCHÄTZT (aus der Mitschrift des Nutzers, Silbengewichtung, etwa ±0,2 s) – kein
  Whisper-Lauf möglich gewesen. Einsätze im Prüfvideo gegen den Ton prüfen lassen.
- Prüfvideo: Szene stumm rendern, dann `python3 werkzeug/schnittfassung.py RENDERORDNER ausgabe --hoehe 720`
  (Szenentabelle `TEIL` und Pausen `code/schnitt.py`).
- Farben: Rom = Rot, Hervorhebung = Bernstein, Jünger später = blaue Lichter.

## Stand
- Faktencheck `quellen/faktencheck.md` (Abschnitt A = Abweichungen, die der Nutzer entscheiden muss), Szenenplan
  `quellen/szenenplan.md`.
- `c00_hof.py` 0–87,3 s gebaut, erstes Prüfvideo `ausgabe/kaiphas-abschnitt1.mp4`. Wartet auf Rückmeldung; danach c01 ff.
