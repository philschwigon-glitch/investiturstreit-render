# Rückmeldung 32 – Regie zu Rückmeldung 31: Flugtempo, Anti-Aliasing, Vast-Start

Wörtlich, wie sie am 9.12.2026 ankam (während der Prüfrender des Stands 41e3209 lief):

> Regie zu Rueckmeldung 31, Entscheidung zur offenen Regiefrage Flugtempo: JA, langsamer. Philipp wird beim Zuschauen fast schlecht, und
> 90 bis 110 m/s beim Aufstieg sowie 40 m/s im Sturzflug sind auch die Hauptursache fuer das Springen von Saeulen, Stufen und Figuren.
> Vorgaben: hoechstens 25 m/s in Bodennaehe (unter 30 m Hoehe), hoechstens 45 m/s im hohen Ueberflug, Beschleunigung weich (mindestens
> 1,5 s Ein- und Auslauf), weniger Weg je Satz statt schnellerem Flug; wo der Weg zum Ton nicht passt, lieber einen weichen
> Ueberblendschnitt oder einen hoeheren, ruhigeren Bogen. Bitte dreh.py um die Fluggeschwindigkeit in Bildpunkten pro Bild erweitern und
> als Ziel nehmen: Bodenbewegung im Bild unter etwa 30 Bildpunkte pro Bild bei 720p. Zum Flimmern: Bewegungsunschaerfe allein loest keine
> Unterabtastung. Zusaetzlich bitte echtes Anti-Aliasing per Subpixel-Jitter (mehrere Abtastungen pro Bild mit versetztem Pixelraster,
> gleiche Zeit), und Saeulenreihen sowie Pflaster wie die Stufen ab wenigen Bildpunkten Groesse vereinfacht schattieren. Den laufenden
> Render 41e3209 nicht abbrechen, falls er gleich fertig ist; dann bitte zuerst messen mit fenster.py an 0-2, 4-6, 47-49, 54-56, 65-67
> und die Werte nennen. Danach Tempo-Aenderung und Jitter einbauen, kurzer Probe-Render der drei schlimmsten Fenster auf Vast, Werte
> nennen, dann voller Pruefrender. Ziel unter 3 Prozent je Fenster. Vast-Maschinen danach zerstoeren.
> Nachtrag Vast-Tempo: Das Zeitlimit von 4,5 min ist kuerzer als der Klon beim Maschinenstart (bisher 276 bis 354 s), deshalb wurden
> zehn gesunde Maschinen ersetzt. Bitte den Start beschleunigen statt das Limit so knapp zu setzen: Klon mit git clone --depth 1
> --filter=blob:none --no-checkout plus sparse-checkout nur auf sarajevo-test/claude/kaiphas, oder den Stand als tar.gz von
> codeload.github.com fuer den Commit holen. Ziel unter 60 s bis zum ersten Bild. Bis das gemessen ist, Klon-Limit 8 min, Fertig-Limit
> 18 min, und eine Maschine nur ersetzen, wenn ihr Protokoll seit 3 min still ist. Bitte die gemessene Startzeit nennen.
