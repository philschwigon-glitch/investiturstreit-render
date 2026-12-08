# Baukasten k2 – Karte, Fahrten, Zeitstrahl (Stand 8.12.2026)

Dateien: `code/umland.py` (umgebaut), `code/zeit.py` (neu), `code/t_karte.py` (Pruefszene), `code/prep_korridor.py` +
`data/wald-korridor.json` (Wald Poessneck–Startplatz aus OSM heute). Pruefen: `python3 code/t_karte.py sheet OUT t1 t2`
(0–3 Fernkarte, 3–6 Mittelkarte, 6–10 Nahkarte, 10–16 Fahrt Uebersicht, 16–22 Nahfahrt, 22–26 / 26–30 Zeitstrahl;
Umgebungsvariablen `VOR`, `DIST`, `EL` fuer die Nahfahrt).

## 1. Geaenderte Vorgaben in `umland.py`

`Umland(R, w, terrain=True, hole=None, hole_mid=…, detail=True)` – Signatur kompatibel. `detail=False` spart Doerfer, Wald,
Baeume, Felder (reine Fernkarten, schnellerer Start; sonst rund 5 s mehr).

`draw(cam, a=1.0, ta=0.0, tint=0.13, roads=1.0, lights=0.0, border=1.0, outline=1.0, orte=1.0, natur=1.0)`
- `lights`: Vorgabe **0 = keine Staedtelichter** (Regel C). `lights=1.0` = je Stadt EIN ruhiger kleiner Punkt, kein Haufen.
- `border`: immer genau **eine** rote Linie (`self.grenze`): OSM-genau, wo vorhanden, Natural Earth nur ausserhalb, buendig
  angesetzt; kein Ueberblenden zweier Linien (Regel J). Wer selbst zeichnet: `R.line(U.grenze, RED, 3.2, a, 2.2, depth=False)`.
  `U.border` (nur genau) und `U.inner` (nur grob) gibt es weiter – nie beide zusammen zeichnen.
- `orte`: Doerfer als Hausgruppen (bis ~10 km) bzw. kleine graue Flecken (mittlere Entfernung). `natur`: Wald, Baeume,
  Felder, Pfosten, Masten im Korridor Poessneck–Startplatz (alles blendet mit der Entfernung weich aus).
- `cam` braucht nur `.dist` (`f_gemein.fern()` geht weiter).

`labels(o, cam, a=1.0, only=None, skip=(), size=22, big=(), nah=False, zs=1.0)`
- Ohne `only`/`nah` nur noch Berlin, Leipzig, Dresden plus die in `big=` genannten (Bernstein).
- Nahkarte mit Nachbarorten: `U.labels(o, cam, nah=True, big=("Pößneck",))` oder `only=("Naila", "Hof")`.
- `zs=` = Ueberhoehung des Reliefs der Szene.

Strassen: sechs Klassen mit echten Breiten (Autobahn 11 m, Bundesstrasse 7,5, Landstrasse 6,5, Kreisstrasse 5,5, Nebenstrasse 4,5,
Weg 3 m). Nah liegen sie als Baender mit dunklem Bankett auf dem Gelaende, unter ~500 m Kameraabstand mit gestrichelter
Mittellinie und Randlinien; fern deckende Linien, deren Mindestbreite erst mit der Entfernung uebernimmt. Schmale Klassen
blenden aus. `U.strassen(cam, a)` zeichnet nur die Strassen (wenn die Szene danach eigene Haeuser zeichnet: `draw(…, roads=0)`).

`U.hz(x, y)` = Hoehe der GEZEICHNETEN Gelaendeflaeche. Fuer alles nehmen, was aufliegen soll (Auto, Figuren, Haeuser);
`w.height` weicht auf dem groben Netz um mehrere Meter ab.

Weiter vorhanden: `border`, `inner`, `border_pts`, `outline`, `c`, `towns`, `lp`, `route`, `along`, `length`, `place`.
Neu: `grenze`, `grenze_pts`, `lp1` (ein Punkt je Stadt), `doerfer` [(name, x, y, haeuser)], `forest(x, y)`.

Kennzeichnung im Bild: `o.note("roads, villages, forest: today's map (© OpenStreetMap contributors) · houses and trees schematic")`.
Schematisch (nicht aus Daten): Dorfhaeuser, Baumreihen, Felder, Leitpfosten, Zaeune, Masten. Aus OSM (heute): Strassen,
Ortspunkte, Waldflaechen.

## 2. `umland.Fahrt` (Regel F)

```python
# __init__ der Szene (U = Umland(R, w, …)):
self.fahrt = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_DRIVE, t1=C_SITE, vor=0.25)          # Karte, Zeitraffer
self.nah   = umland.Fahrt(U, orte.HAUS_S, orte.START, t0=C_NAH, t1=C_NAH + 6, vor=0.55, kmh=70) # Nahsicht, echtes Tempo
# je Bild:
cam = self.fahrt.cam_fern(ta)                      # Uebersicht: ganze Strecke, wandert leicht mit (rand=1.2 fuer mehr Rand)
cam = self.nah.cam(ta, dist=70, el=18, seite=30)   # ruhig mitfahrend, schraeg von hinten (seite=180: von vorn)
R.hide = 12.0; R.lights = [self.nah.licht(ta)]     # Baeume in der Sichtlinie weg, Scheinwerferschein auf Strasse/Baeumen
R.begin(cam); U.ground(); U.draw(cam, ta=ta); self.nah.draw(cam, ta, a=einblenden); R.hide = 0.0
p, ang = self.fahrt.pos(ta)                        # Punkt auf dem Gelaende + Fahrtrichtung (fuer eigene Zutaten)
```
- `vor` = Anteil der Strecke, der bei `t0` schon gefahren ist (gefahrene Linie sichtbar); `bis` = Anteil am Ende (1 = Ankunft,
  bremst weich); `kmh` statt `bis` = echtes Tempo fuer Nahsichten. `fahrt.kmh` nennt das Tempo im Bild.
- Weitere Parameter: `mesh=R.mesh(orte.gespann(haenger=False))`, `haenger=`, `people=`, `L=` (eigene Route). Rueckfahrt: a/b tauschen.
- `draw(cam, ta, a=1.0, spur=1.0, fern=None, rest=1.0, gross=1.0)`: gefahrene Strecke ruhig hell, Rest gedimmt (in der Nahsicht
  unter ~500 m blendet die Spur aus). Bis ~5 km Kameraabstand Automodell mit Scheinwerferkegeln, darueber Punkt mit kurzem
  Lichtkegel, der dem Strassenverlauf folgt. `fern=True/False` erzwingt die Darstellung.
- Der Wagen faehrt massstaeblich (Kameraabstand < ~200 m) auf der RECHTEN Fahrspur, Ausrichtung = Fahrtrichtung.
- Poessneck -> Startplatz ueber die Strasse: 39,7 km (Luftlinie 24 km; Weg ueber die Saale bei Ziegenrueck, heutiges Netz –
  der wirklich gefahrene Weg ist nicht belegt, im Bild so kennzeichnen).
- Gute Stellen fuer Nahsichten auf dieser Strecke (`vor`): offenes Land 0.45 und 0.215 · Doerfer Moxa 0.195, Liebschuetz 0.465,
  Drognitz 0.628, Lothra 0.690, Thimmendorf 0.792 · Wald 0.27–0.30, 0.39–0.41, 0.48–0.59, 0.73–0.75.

## 3. `zeit.py` – Standard-Zeitstrahl (Regel I)

```python
import zeit as Z
Z.zeitstrahl(o, ta, t0, t1, marken, jetzt=None, von=None, bis=None, balken=None, y=930, x0=330, x1=1590, texte=(), a=1.0)
# wie c05:
Z.zeitstrahl(o, ta, 421.9, 438.4, [(1961, "1961", 429.8, TEXT), (1989, "1989", 424.2, TEXT_DIM)],
             jetzt=(1979, "1979 · NOW"), von=1961, bis=1989, balken=(1961, 1979, 429.9, 432.0, "18 YEARS"))
# Monate (c09, ta 654):
Z.zeitstrahl(o, ta, 651.0, 658.0, [Z.M("idee", 651.4), Z.M("ballon1", 652.6, AMBER)],
             von=Z.dez(1978, 1), bis=Z.dez(1979, 10, 1), jetzt=Z.D["ballon1"])
# wandernde Jetzt-Marke:
jetzt=(Z.D["ballon1"], Z.D["flucht"], ta_a, ta_b, "NOW")
```
- `marken=[(jahr_dezimal, "LABEL", einblendzeit, farbe)]` – jede erscheint einzeln zu ihrer Zeit; das Ganze blendet 0,6 s ein/aus.
- `jetzt`: Wert | `(wert, "LABEL")` | wandernd `(a, b, ta_a, ta_b, "LABEL")` (Bernstein).
- `balken`: `(a, b)` | `(a, b, ta_a, ta_b)` | `(…, "TEXT")` – roter Balken, waechst.
- `texte=[(jahr, "TEXT", einblendzeit, farbe)]` – kleine Zeile ueber der Linie.
- Skala automatisch: ueber 4 Jahre Spanne in Jahren, darunter in Monaten (Jahreszahl am Januar und am linken Rand).
- Enge Beschriftungen weichen in bis zu drei Zeilen aus. Bei drei Zeilen reicht die Platte bis 1064 px: dann `y=900` und `o.note` weglassen.
- Helfer: `Z.dez(1979, 9, 16)`, `Z.D[key]` (Dezimaljahr), `Z.M(key, einblendzeit, farbe=None, text=None)` (fertige Marke).

## 4. Belegte Daten (Transkriptzeit in Sekunden = Aufnahmezeit ta, `quellen/transkript.srt`)

| Schluessel | Datum | Beleg |
|---|---|---|
| `mauer` | 13 Aug 1961 | 244,7–249,5 „on the night of August the 13th 1961“ |
| `jetzt79` | 1979 („stood for 18 years“) | 425,5–429,8 |
| `idee` | 7 Maerz 1978, Entschluss | 508,2–511,7 |
| `ballon1` | Ende April 1978, erste Huelle fertig | 651,2–654,5; Jahr nicht gesprochen (folgt aus der Reihenfolge); als 30.4. gesetzt |
| `juni79` | Juni 1979, Peter macht allein weiter | 834,6; Tag unbelegt (Monatsmitte gesetzt) |
| `flug2` | 4 Juli 1979, 1:30 Uhr | 862,5 / 870,2 |
| `fund` | 20 Juli 1979, Jaeger findet die Huelle | 1021,8 |
| `juli_e` | Ende Juli 1979, zweite Familie wieder dabei | 1064,7; Tag unbelegt (31.7. gesetzt) |
| `zeitung` | Mitte August 1979 | 1119,2; Tag unbelegt (15.8. gesetzt) |
| `gewitter` | 15 Sept 1979; 22 Uhr letzter Stich; Abfahrt um Mitternacht | 1236,1 / 1251,0 / 1261,1 |
| `flucht` | 16 Sept 1979 | „16“ wird NICHT gesprochen: abgeleitet aus Abfahrt um Mitternacht nach dem 15.; 28 Minuten Flug 1430,4 |
| `mauerfall` | 9 Nov 1989 | 1660,6 |
| `einheit` | 1990 (nur das Jahr) | 1663,4–1666,5 |

Unbelegt – nicht als Marke setzen: Stoffkauf in Gera, erster Startversuch, Taftkauf in Leipzig, Fertigstellung und Versuche des
zweiten Ballons („one week“ 763,4; „for months“ 785,2), Ausstieg der zweiten Familie, Baubeginn des dritten Ballons,
Urteile („two and a half years“ 1577,1 – ohne Datum).

## 5. Was bestehende Szenen beachten muessen
- Nachbarorte fehlen jetzt ohne `nah=True`/`only=` (c06, c10, c11, c13, c14, c17, c18, c19; c00 Zeile 223 bei 60,45–64,8 s).
- Wo `lights=…` uebergeben wird, stehen kleine Einzelpunkte (c18 t=38: ueber ganz Deutschland – besser `lights=0`).
- `f_gemein.Lichter` (c17/c18) zeichnet weiter eigene Lichthaufen aus `um.lp` – widerspricht Regel C, dort aendern.
- Eigene Fahrtzeichnungen (Bernstein-Spur, `wagen()`) durch `Fahrt` ersetzen; eigene Poessneck-Strassen (c06, c08, d_gemein)
  liegen sonst ueber denen aus `umland`.
- Strassen nur in den Korridoren Poessneck–Startplatz und Poessneck–Gera (+ Natural-Earth-Fernstrassen); Wald/Felder nur im
  Korridor Poessneck–Startplatz.
