# Baukasten k1 – Hinweise fuer die Szenen (innen.py, orte.py, Innenlicht in drei.py)

Stand 8.12.2026. Die bisherige Schnittstelle ist unveraendert; alles hier ist ZUSAETZLICH und optional. Pruefszene: `code/t_kit.py`
(`python3 code/t_kit.py sheet OUT.png 1.5 11.5 4 6.7 8.2 9.3 13.7`).

## 1. Innenlicht mit Schatten (nur Nahszenen im Zimmer)
Ohne den Schalter rendert alles wie bisher (Aussenszenen bleiben unveraendert). Je Bild VOR `R.begin`:

```python
orte.licht(R, s.an, [s.room, *s.fig.values()])   # setzt R.lights (Deckenlampe, Stehlampe, zwei warme Aufhellungen) + Schattenkarte
R.begin(cam, fog=0.0, innen=True)                # innen=0..1 blendet zwischen altem und neuem Licht (fuer Uebergaenge)
R.draw(s.room); ...
```

- In die Liste gehoeren ALLE Netze, die Schatten werfen sollen (Zimmer, Figuren, Requisiten), auch als `(netz, M)` mit Matrix.
  Exemplar-Netze (`R.mesh(g, instances)`) werfen keinen Schatten.
- `orte.licht(R, an, netze, kraft=1.0, schatten=True, weich=0.05)`: `kraft` = Helligkeit, `weich` = Unschaerfe des Schattens.
- Eigene Lichter: `R.lights = [(ort, reichweite, farbe), ...]` (hoechstens 4; das ERSTE wirft den Schatten), dann
  `R.shadow(ort, [netze], dir=(0, 0, -1), fov=150, soft=0.05)`. Ausserhalb des Kegels (fov um dir) gibt es keinen Schatten.
  Aus: `R.shadow(None)`. Wechselt eine Szene zwischen innen und aussen, aussen einfach `R.begin(cam)` ohne `innen=`.
- Kosten: bildfuellende Innenansicht etwa doppelte Renderzeit (0,15 -> 0,3 s), Totale weniger. Aussen: keine.
- Neue Anker in `orte.wohnzimmer()`: `stehlampe`, `teppich`, `fenster`, `bild`. `wohnzimmer(gedeck=True)` legt Teller, Flasche,
  Buch, Bausteine dazu. Fenster jetzt bei x = 3,9, Tuer bei y = 3,75 (Anker `tuer`).

## 2. Figuren: `I.figur(...)` / `I.cast(name, ...)`
- **Greifen statt Winkel raten – `arms=` durch `reach=` ersetzen**, wo Haende etwas beruehren oder NICHT durchdringen sollen
  (Tisch, Naehmaschine, Zeitung, Stoff, Modell): `reach=(links, rechts)`, je Hand ein Zielpunkt in Figurkoordinaten oder `None`
  (dann gilt fuer diesen Arm weiter `arms=`). Weltpunkt umrechnen mit `I.lokal(p, x, y, z, ang)` – dieselben Werte wie in `put`:

  ```python
  x, y, a = an2["stuhl"]; mx, my, mz = an2["maschine"]
  f = I.cast("guenter", sit=True, lean=0.22, nod=0.35,
             reach=(I.lokal((mx - 0.30, my - 0.20, 0.83), x, y, 0, a), I.lokal((mx + 0.28, my - 0.22, 0.83), x, y, 0, a)))
  I.put(g, f, x, y, 0, a)
  ```
  Hand = Kugel mit 5 cm Radius: Ziel 4–5 cm UEBER die Flaeche legen (Tischplatte 0,76 -> z = 0,81). Zu weite Ziele werden
  herangezogen. Haende im Schoss: `reach=((0.24, 0.11, sitzhoehe + 0.20), (0.24, -0.11, sitzhoehe + 0.20))`.
- **Zuruecklehnen:** `lean=-0.10 … -0.20` (negativ = nach hinten). Beobachten statt Arme auf dem Tisch:
  `orte.familie_am_tisch(an, wer, haende="schoss")`; `haende="tisch"` = beide Haende auf der Platte; Vorgabe: eine oben, eine im Schoss.
- **Gehen statt gleiten:** `I.gang(name, weg, tempo="walk")` – `weg` = zurueckgelegte Meter (daraus die Phase, Fuesse rutschen nicht).
  Tempi: `"walk"` (1,4 m/s), `"schleichen"` (0,6–0,8 m/s, geduckt), `"jog"` (3 m/s), `"fast"` (6 m/s). Fuer laengere Wege vorab:

  ```python
  s.zy, gs = I.gangphasen("peter", 12, "schleichen"); s.gm = [R.mesh(g) for g in gs]        # einmal in __init__
  weg = v * (t - t0); R.draw(s.gm[int(weg / s.zy * 12) % 12], I.place(x0 + weg * math.cos(w), y0 + weg * math.sin(w), z, w))
  ```
  Die Figur schaut/geht nach +x; `w` = Gehrichtung = `atan2(dy, dx)`. Eigene Figur: `I.gang(None, weg, h=1.78, coat=...)`.
  Direkt: `I.figur(..., walk=phase)` (phase in Umlaeufen, 1.0 = zwei Schritte). `step=` (eingefrorener Schritt) gibt es weiter.
- **Aussehen:** `style="kurz" | "scheitel" | "topf" | "lang" | "bob" | "dutt" | "zopf" | "flaum"`, `skin=`, `shoes=`, `collar=False`,
  `legs_fwd=0.30` (kuerzere Oberschenkel beim Sitzen, z. B. Baby auf dem Sofa). Koepfe haben kein Gesicht und keine Nase mehr;
  Blickrichtung zeigt der Pony. Rueckgaben wie bisher: `.hands` (links, rechts), `.head` (Kopfmitte).

## 3. Fahrzeuge: FRONT = +x
`I.car`, `I.trailer`, `I.motorbike`, `orte.gespann`: Front/Fahrtrichtung = +x, Fahrerseite +y, Raeder auf z = 0, Ursprung = Wagenmitte.
Scheinwerfer bei x = +2,06 (dort setzt `I.beams()` an), rote Ruecklichter bei x = −2,06, Haenger haengt bei −x.
Auf der Strasse: `M = I.place(x, y, z, atan2(dy, dx))` aus der Fahrtrichtung der Route – NIE ein fester Winkel neben einer Bewegung.
Mit `people > 0` sind Seiten- und Frontscheibe offen (Insassen sichtbar, hoechstens 4); `people=0` = dunkles Glas rundum.
`I.house(detail=False)` fuer Fernsichten (ohne Sprossen, Seitenfenster, Sockel – die wuerden dort nur flimmern).

## 4. Bodenschatten aussen (Lichtung, Wiese, Strasse)
Weiche dunkle Flecken ohne Schattenkarte – nach dem Boden, vor Figuren/Autos, zwischen `R.begin` und `R.end`:

```python
R.begin(cam); R.draw(s.boden)
I.schatten(R, cam, [(x, y, z, 0.38) for x, y, z in s.leute_orte]          # Figur: Radius etwa 0.38 (Kinder kleiner)
                 + [(cx - 2.0 * math.cos(wa), cy - 2.0 * math.sin(wa), cz, 4.6, 1.15, wa)], 0.55)   # Gespann als Ellipse
R.draw(s.figuren); R.draw(s.auto, I.place(cx, cy, cz, wa))
```
Fleck = `(x, y, z, radius)` oder `(x, y, z, rx, ry, winkel)`; z = Bodenhoehe am Ort (bei Hoehenmassstab die sichtbare Hoehe).
`staerke` 0..0,95 (Mitte), `hub=0.04` m ueber dem Boden (an Haengen groesser waehlen). Auto allein: `(cx, cy, cz, 2.4, 1.1, wa)`.
Gezeichnet wird alpha-geblendet ohne Tiefenschreiben – kein Flimmern, auch wenn sich Flecken ueberlappen.

## 5. Bauregel gegen Flimmern (gilt auch fuer eigene Requisiten in den Szenen)
1. Nie zwei sichtbare Flaechen in derselben Ebene: Teile durchdringen sich um >= 1 cm oder stossen stumpf aneinander.
2. Aufgelegtes (Papier, Zeitschrift, Bildflaechen, Schilder) mindestens 4 mm, besser 1 cm ueber der Unterlage; keine 1–2-mm-Schichten.
3. Keine duennen dunklen Fugen/Striche (< 2 cm) in hellen Flaechen; Muster lieber als Tonwerte in EINER Flaeche.
4. Nichts Leuchtendes hinter feinem Gitter (Sprossen vor hellem Fenster) in der Ferne – `detail=False` oder ausblenden.
5. Hilfen: `I.rbox(g, c0, c1, col, r)` (Quader mit weicher Fase), `I.capsule(g, p0, p1, r0, r1, col)`, `I.gitter(g, P, col)` (glattes
   Netz aus Punktraster), `I.limb` (jetzt beidseitig geschlossen).
6. Pruefen: 3 Bilder im Abstand 1/30 s; grobe Vorpruefung einzelner Modelle mit
   `python3 <scratch>/k1/flim.py code OUT.png` (zweite Zeitdifferenz; `ST=0.06` = Subpixel-Schritte, zeigt echte Flaechenkaempfe).

## 6. Sonst neu
`I.bild(w, h)`, `I.pflanze(h)`, `I.bausteine()`, `I.zyklus(name, tempo)` (Meter je Gehzyklus), `I.BUCH` (gedeckte Farbpalette),
`I.GAITS` (Gangarten). Der Boden von `I.room` liegt jetzt auf z = 0 (vorher 1,2 cm hoeher); Teppich 1,2 cm hoch.
c04 verlaesst sich darauf, dass die ersten 8 Teilnetze von `figur()` die Beine sind – das bleibt so.
