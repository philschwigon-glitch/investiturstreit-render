"""Schnittplan: Pausen, in denen der Sprecher schweigt und das Bild weiterlaeuft, und Streichungen.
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
    # Vorschlaege stehen in quellen/szenenplan.md; eingetragen wird erst nach Freigabe.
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
