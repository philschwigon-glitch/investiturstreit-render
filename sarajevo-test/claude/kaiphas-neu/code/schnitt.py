"""Schnittplan (Rueckmeldung 6): Pausen, in denen der Sprecher schweigt und das Bild weiterlaeuft, und Streichungen.
Alle Zeiten sind Sekunden der Aufnahme (ta). Die Szenen bleiben auf der Zeitachse der Aufnahme; eine Pause haelt ta an.

PAUSEN   (ta, dauer, name): bei ta wird die Aufnahme fuer `dauer` Sekunden angehalten (Stille bzw. spaeter Musik/Geraeusch).
STREICH  (ta0, ta1): dieser Teil der Aufnahme entfaellt im Schnitt (Bild und Ton); die Szenen rendern ihn weiter mit,
         der Zusammenbau (werkzeug/schnittfassung.py) laesst ihn weg.

In einer Szene:
    import schnitt as SN
    DUR = SN.dauer(A0, A1)                    # statt A1 - A0
    ta, ps, pn = SN.zeit(A0, t)               # statt ta = A0 + t;  ps = Sekunden seit Beginn der laufenden Pause (sonst 0.0),
                                              # pn = Name der laufenden Pause (sonst None)
    SN.pause("absturz")                       # -> (ta, dauer) einer Pause, zum Rechnen
Waehrend einer Pause bleibt ta stehen; alles, was sich bewegen soll, haengt dann an ps."""

PAUSEN = [
    # (ta, dauer, name)  – von den Szenen einzutragen; ta muss in genau einer Szene liegen (A0 <= ta < A1)
    (445.5, 1.6, "abheben"),     # c05: Schluss von Part 1 – die Kamera hebt steil ab, die Grenze wird zur gluehenden Linie (nach "and their children too")
    (1430.1, 9.0, "sturz"),      # c17: der Sturz wird ausgespielt (Stille 1429,58-1430,53 vor "after 28 minutes they crash")
    (1433.9, 1.6, "stille"),     # c17: Stille nach dem Aufprall (nach "into the trees", vor der Stromleitung)
    (1550.0, 4.5, "ankunft"),    # c18: nach "of course, where else?" – die beiden Maenner sinken auf die Knie und umarmen sich
    (1636.85, 1.6, "opfer"),     # c19: Stille nach der Karte mit den Toten (nach "the oldest is 81")
    (1687.6, 18.0, "abspann"),   # c19: Abspann fuer die Endkarten (der Sprecher endet bei 1687,39)
]
# STUMM (ta0, ta1): dieser Teil des Sprechertons wird stumm (25-ms-Blenden), Bild und Zeit bleiben. Fuer Sprecher-Schnittfehler.
STUMM = [
    (293.40, 294.38),   # Rueckmeldung 6 Punkt 14: abgeschnittenes erstes "Then" (80 ms bei 293,9) vor "then a strip" – nach Pegelverlauf bestimmt, nicht gehoert
    (1582.05, 1582.30),  # Rueckmeldung 7 Block 2 (19:11): abgeschnittenes erstes "then" (44 ms bei 1582,121-1582,165, Spitze -11 dBFS, davor Raumstille
                        # ab 1581,54, danach digitale Null bis 1582,66 = Beginn von "then the state changes its rules") – nach Pegelverlauf, nicht gehoert
]
# Rueckmeldung 7, Block 5 – alle nach Pegelverlauf bestimmt, nicht gehoert. Gleiches Muster wie oben: kurzer Laut nach Raumstille, direkt vor digitaler Null.
STUMM += [
    (752.42, 752.54),    # 5:06: Knacken (20 ms bei 752,48, -23 dBFS) zwischen "cloth for sails" und "they pay" – stumm statt Pause kuerzen (Bild bleibt im Takt)
    (1056.70, 1056.88),  # 10:10: abgebrochenes "f" (1056,76-1056,82, -33 dBFS) nach "anymore", vor "for both families" (1057,28)
    (445.44, 445.58),    # gleiche Suche ueber die ganze Spur: leiser Rest (30 ms, -39 dBFS) am Ende von Abschnitt 1
    (1429.98, 1430.08),  # leiser Rest (20 ms, -45 dBFS) vor der Sturz-Pause
]
STREICH = [
    # (ta0, ta1) – erst nach Freigabe der Streichliste durch den Nutzer eintragen
]


def _in(A0, A1):
    return sorted(p for p in PAUSEN if A0 <= p[0] < A1)


def dauer(A0, A1):
    return (A1 - A0) + sum(p[1] for p in _in(A0, A1))


def zeit(A0, t, A1=1e9):
    """Szenenzeit t (ab A0, Pausen eingerechnet) -> (ta, ps, pn)."""
    ta = A0
    for pt, pd, pn in _in(A0, A1):
        if t <= pt - ta: break
        t -= pt - ta; ta = pt
        if t < pd: return ta, t, pn
        t -= pd
    return ta + t, 0.0, None


def pause(name):
    for pt, pd, pn in PAUSEN:
        if pn == name: return pt, pd
    raise KeyError(name)


def szenenzeit(A0, ta):
    """Aufnahmezeit ta -> Szenenzeit (Beginn der Stelle; Pausen davor eingerechnet). Fuer `still`/`sheet`."""
    return (ta - A0) + sum(p[1] for p in PAUSEN if A0 <= p[0] < ta)
