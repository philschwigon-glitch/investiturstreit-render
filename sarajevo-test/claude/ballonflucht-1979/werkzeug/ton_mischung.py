#!/usr/bin/env python3
"""Baut die Geraeuschspur nach der Auswahl des Nutzers (ausgabe/vertont/ton-wahl.md) als  ZIEL/zusatz-abschnitt1.wav / -abschnitt2.wav.
werkzeug/schnittfassung.py mischt eine solche Datei im Zielordner von selbst unter den Sprecher.

Aufruf (im Projektordner):  python3 werkzeug/ton_mischung.py ROHORDNER ZIELORDNER [MUSIKORDNER]
  ROHORDNER   enthaelt die Aufnahmen <Nr><Option>.mp3 (z. B. 6B.mp3), wie sie ton_auswahl.py fuer die Hoerproben benutzt hat
  MUSIKORDNER (spaeter) enthaelt M1.wav … M8.wav – noch nicht eingebaut

Zeiten = Sekunden der Aufnahme (ta). Ein Ereignis in einer Bildpause bekommt `in_pause` Sekunden ab Pausenbeginn.
Pegel = Spitze in dBFS. Einzelgeraeusche liegen bei rund -16 dB (so klangen die Hoerproben "im Film"), Dauertoene deutlich darunter.
Alle Laengen und Pegel sind ein erster Wurf nach Bildinhalt – nichts davon ist abgehoert (der Bearbeiter kann keinen Ton hoeren)."""
import os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import schnitt as SN
from schnittfassung import TEIL, SR

# (Aufnahme, ta_anfang, ta_ende oder None = ganze Aufnahme, Spitze dB, Einblenden s, Ausblenden s, Ausschnitt, in_pause, laenge_fest)
#   Ausschnitt: "anfang" (ab erstem Ton), "laut" (Fenster um die lauteste Stelle – Vorbeifahrten), "ende" (die letzten Sekunden – Aufbau bis zum Schluss)
E = []
def ev(k, t0, t1=None, db=-16.0, ein=0.02, aus=0.3, wie="anfang", in_pause=0.0, fest=None):
    E.append((k, t0, t1, db, ein, aus, wie, in_pause, fest))

for t in (38.3, 60.45, 276.4, 445.9, 626.4, 736.2, 1297.8, 1550.45): ev("1B", t, db=-21)                       # Kamerafahrt / Kartenwechsel
for t in (52.5, 213.2, 526.2, 553.2, 818.1, 918.6, 1146.3, 1526.4): ev("4C", t, db=-17, aus=1.0)              # dumpfer Akzent
# Nachtwald: sehr leise unter allen Waldszenen, weg, sobald der Brenner laeuft
for a, b in ((0.0, 29.0), (50.0, 56.2), (663.3, 669.5), (765.6, 777.6), (901.4, 993.0), (1271.0, 1283.5), (1437.5, 1569.0)): ev("5B", a, b, db=-31, ein=1.5, aus=1.5)
ev("5B", 1687.6, None, db=-30, ein=2.0, aus=3.0, fest=18.0)                                                   # Abspann: nur Wald
# Brenner: schwach (erster, zweiter Ballon) leiser; ab der umgedrehten Flasche kraeftig
ev("6B", 55.75, 68.2, db=-18, aus=1.2); ev("6B", 669.0, 684.0, db=-25, aus=2.0); ev("6B", 777.1, 790.0, db=-25, aus=2.0)
ev("6B", 873.2, 889.9, db=-20, aus=2.5); ev("6B", 1283.0, 1300.0, db=-18, aus=2.5); ev("6B", 1334.8, 1352.0, db=-18, aus=3.0)
for t in (853.4, 1334.8, 1408.0): ev("7B", t, db=-15, aus=0.8)                                                # Stichflamme / Stoss
for t in (666.9, 768.4, 1253.8, 1281.0, 1285.0): ev("8B", t, db=-23, aus=0.5)                                 # Stoff
ev("9B", 641.9, 657.5, db=-25, ein=0.3, aus=1.5)                                                              # Naehmaschine mit Pedal
for a, b in ((760.4, 765.4), (1071.0, 1077.0), (1196.8, 1204.5), (1248.7, 1254.0)): ev("10A", a, b, db=-25, ein=0.2, aus=0.8)
for a, b in ((623.6, 629.5), (658.7, 663.2), (686.8, 692.5), (864.8, 870.5), (1004.0, 1011.0), (1261.1, 1270.0)): ev("11A", a, b, db=-23, ein=0.8, aus=1.5, wie="laut")
for a, b in ((545.0, 548.0), (907.0, 913.0), (960.6, 971.5), (1447.7, 1453.5), (1565.4, 1568.8)): ev("12A", a, b, db=-25, ein=0.2, aus=0.6)
ev("13C", 445.5, None, db=-25, ein=0.5, aus=0.8, fest=2.0)                                                    # Bildpause "abheben" (Ende von Abschnitt 1)
ev("13C", 875.9, 899.6, db=-27, ein=2.0, aus=1.5); ev("13C", 1338.6, 1413.1, db=-27, ein=2.5, aus=2.0)         # Wind in der Hoehe
for a, b in ((711.3, 719.0), (821.5, 828.5), (1136.4, 1144.5)): ev("14C", a, b, db=-22, ein=0.5, aus=1.5)     # Ofen
ev("15B", 210.5, 214.5, db=-21, ein=0.6, aus=1.5, wie="laut")                                                 # Panzer, dumpf und entfernt
for t in (302.2, 548.1): ev("16B", t, t + 2.2, db=-25, ein=0.05, aus=0.8)                                     # Alarm, entfernt
ev("17C", 332.5, db=-12, aus=1.5)                                                                             # Schuss
for t in (690.4, 1400.7): ev("18B", t, db=-16)                                                                # Stoff reisst
for a, b in ((1028.0, 1032.0), (1068.1, 1073.0), (1101.0, 1107.0), (1119.1, 1123.0)): ev("19C", a, b, db=-25, aus=0.5)   # Stempel im Dienstzimmer
ev("20C", 1274.6, 1281.0, db=-23, ein=0.8, aus=1.5)                                                           # Lauschen: Herzschlag, sparsam
ev("21C", 1324.7, db=-17)                                                                                     # das Seil reisst
for t in (1320.4, 1322.6): ev("22B", t, db=-17, aus=0.6)                                                      # Auflodern
for t in (935.0, 1375.1, 1376.4, 1377.6, 1456.5): ev("23A", t, db=-19, aus=0.8)                               # Scheinwerfer
for t in (1405.6, 1407.2): ev("24A", t, db=-20)                                                               # Streichholz
ev("25B", 1413.1, 1432.6, db=-17, ein=2.0, aus=0.12, wie="ende")                                              # Sturz: Wind baut sich auf, bricht am Aufprall ab
ev("26B", 1432.6, db=-13, aus=0.8); ev("26B", 899.6, db=-17, aus=0.8)                                         # Aufprall in den Baeumen
ev("27A", 1434.5, 1452.0, db=-29, ein=2.5, aus=3.0)                                                           # Stromleitung
ev("28C", 1517.7, 1541.0, db=-22, ein=3.0, aus=1.5, wie="ende")                                               # Wagen kommt naeher und haelt
ev("29C", 1550.0, None, db=-23, ein=0.8, aus=3.0, fest=8.0)                                                   # Ankunft: warmer tiefer Ton
ev("30C", 1636.85, None, db=-21, aus=2.5, fest=5.5)                                                           # ein Glockenschlag in der Stille


def lade(pfad):
    p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", pfad, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    return np.frombuffer(p.stdout, np.float32).copy()


def ort(ta, in_pause=0.0):
    """ta -> (Abschnitt, Sekunde im Abschnitt)."""
    for nr, sz in TEIL.items():
        s = 0.0
        for name, A0, A1 in sz:
            if A0 <= ta < A1 or (ta >= A1 and nr == max(TEIL) and (name, A0, A1) == sz[-1]): return nr, s + SN.szenenzeit(A0, min(ta, A1 - 1e-3)) + in_pause
            s += SN.dauer(A0, A1)
    raise ValueError(ta)


def main():
    roh, ziel = sys.argv[1], sys.argv[2]; os.makedirs(ziel, exist_ok=True); cache = {}
    spur = {nr: np.zeros(int((sum(SN.dauer(a, b) for _, a, b in sz) + 1.0) * SR), np.float32) for nr, sz in TEIL.items()}
    for k, t0, t1, db, ein, aus, wie, in_pause, fest in E:
        if k not in cache: cache[k] = lade(os.path.join(roh, k + ".mp3"))
        x = cache[k]; nr, p0 = ort(t0, in_pause)
        if t1 is not None: nr1, p1 = ort(t1); n = int((p1 - p0) * SR) if nr1 == nr else len(spur[nr]) - int(p0 * SR)
        elif fest is not None: n = int(fest * SR)
        else: n = len(x)
        if wie == "anfang":
            laut = np.flatnonzero(np.abs(x) > 10 ** (-45 / 20)); i = int(laut[0]) if len(laut) else 0
        elif wie == "ende": i = max(0, len(x) - n)
        else:                                                                   # "laut": Fenster um die lauteste Sekunde
            b = SR // 2; c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64) ** 2])); m = int(np.argmax(c[b:] - c[:-b])) + b // 2; i = int(np.clip(m - n * 0.55, 0, max(0, len(x) - n)))
        y = x[i:i + n].copy()
        while len(y) < n and len(x) > SR:                                       # Dauerton laenger als die Aufnahme: weich aneinandersetzen
            u = SR; z = x[:n - len(y) + u].copy(); r = np.linspace(0, 1, u, dtype=np.float32); y[-u:] = y[-u:] * (1 - r) + z[:u] * r; y = np.concatenate([y, z[u:]])
        if not len(y): continue
        y *= 10 ** (db / 20) / max(1e-6, float(np.abs(y).max()))
        a = min(int(ein * SR), len(y) // 2); b = min(int(aus * SR), len(y) // 2)
        if a: y[:a] *= np.linspace(0, 1, a, dtype=np.float32)
        if b: y[-b:] *= np.linspace(1, 0, b, dtype=np.float32)
        j = int(p0 * SR); y = y[:max(0, len(spur[nr]) - j)]; spur[nr][j:j + len(y)] += y
    for nr, t in spur.items():
        pfad = os.path.join(ziel, f"zusatz-abschnitt{nr}.wav")
        with wave.open(pfad, "wb") as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(t, -1, 1) * 32767).astype(np.int16).tobytes())
        print(f"{pfad}: {len(t) / SR:.1f} s, Spitze {20 * np.log10(max(1e-6, float(np.abs(t).max()))):.1f} dB, {len(E)} Ereignisse gesamt")


if __name__ == "__main__":
    main()
