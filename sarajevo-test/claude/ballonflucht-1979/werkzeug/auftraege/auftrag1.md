# Zusatz fuer den ERSTEN ABSCHNITT (0:00–7:26) – gilt zusaetzlich zu auftrag.md

Lies zuerst /tmp/claude-0/s/175142447283/scratchpad/bf/ag/auftrag.md (Regeln, Baukasten, Bilder, Pruefen, Bericht) und `CLAUDE.md`.
Abweichungen fuer diesen Auftrag:
- Der Nutzer findet den ersten Abschnitt in der jetzigen Fassung schon „stark“. Also NICHT neu schreiben, sondern gezielt
  verbessern: seine Einzelpunkte unten exakt umsetzen und das im zweiten Abschnitt Gelernte uebertragen (Menschen und Kulissen
  statt Text, Karte als Ganzes mit Staedten/Strassen/Grenze, Grenze ohne Ende, Einblendungen genau im Takt, Spannung, Detail).
  Die ersten 7 Minuten entscheiden, ob der Zuschauer bleibt: hoechste Qualitaet, jede Einstellung pruefen.
- Takt: pruefe JEDE Einblendung/jedes Aufleuchten gegen `quellen/transkript.srt`; nichts darf frueher kommen als das Wort
  (hoechstens 0,2 s vorher). Bilder verschwinden, sobald der Sprecher weiter ist.
- Du darfst deine Szenendatei(en) aendern, auch wenn sie in auftrag.md als „gemeinsam“ stehen (c00, c04) – ABER andere Szenen
  importieren sie: `c00_cold_open` (Klasse, Attribute der Welt, `ground(d, a)`) und `c04_grenze` (`Grenze`, `draw3d(t, cam, path,
  hide)`, `T`, Konstanten wie `X_LAST`, `YW`). Diese Schnittstellen muessen unveraendert weiter funktionieren und gleich aussehen.
  Uebrige gemeinsame Dateien (drei, welt, modelle, innen, orte, umland, prep) nicht aendern.
- Sehr gute bestehende Bilder in `bilder/` weiterverwenden; hoechstens 3 neue Bilder.
- Ein Render des zweiten Abschnitts laeuft parallel (aus einer Kopie) – der Rechner ist langsam; sparsam pruefen, kein `video`.
