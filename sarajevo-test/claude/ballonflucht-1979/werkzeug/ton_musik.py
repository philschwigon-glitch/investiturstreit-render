#!/usr/bin/env python3
"""Legt die Musik (Auswahl des Nutzers, ausgabe/vertont/ton-wahl.md) unter Sprecher und Geraeusche.

Aufruf (im Projektordner):  python3 werkzeug/ton_musik.py MUSIKORDNER ZIELORDNER [M5-Wahl: D|E|F] [LUFS]
  MUSIKORDNER  M1.wav M2.wav M3.wav M4.wav M5D.wav M5E.wav M5F.wav M6.wav M7.wav M8.wav (lizenzierte Stuecke, NICHT im Repo)
  ZIELORDNER   enthaelt schnitt-abschnittN.wav (Sprecher, von schnittfassung.py) und zusatz-abschnittN.wav (Geraeusche, von ton_mischung.py)
Ergebnis im ZIELORDNER:  musik-abschnittN.wav (nur Musik, Stereo)  und  ton-abschnittN.wav (alles zusammen, Stereo).

Zeiten = Sekunden der Aufnahme (ta); (ta, p) = p Sekunden nach Beginn der Bildpause bei ta. Pegel wie beim Sarajevo-Video:
jedes Stueck auf -40 LUFS (Sprecher liegt bei -14,2). Zu kurze Stuecke laufen mit 4 s Ueberblendung von vorn weiter.
Nichts davon ist abgehoert (der Bearbeiter kann keinen Ton hoeren) – Einsaetze nach Bildinhalt und Vereinbarung:
Musik schweigt um den Schuss (5:32), bricht am Sturz ab, schweigt bis nach dem Aufprall, hebt sich in der Ankunfts-Pause,
schweigt in der Stille nach "the oldest is 81" und klingt im Abspann mit dem Stueckende aus."""
import os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import schnitt as SN

SR = 48000
X = 4.0                                   # Ueberblendung zwischen zwei Stuecken
GRENZE = 445.9                            # ta, an dem Abschnitt 2 beginnt
ENDE = (1687.6, 18.0)


def G(ta, p=0.0):
    """ta (+ Sekunden in der Pause) -> Sekunde im ganzen Film."""
    return ta + sum(d for P, d, _ in SN.PAUSEN if P < ta) + p


def lade(pfad):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", pfad, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()
    laut = np.flatnonzero(np.abs(x).max(axis=1) > 10 ** (-50 / 20))
    return x[laut[0]:laut[-1] + 1]


def lufs(pfad):
    out = subprocess.run(["ffmpeg", "-nostdin", "-nostats", "-i", pfad, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([z for z in out.splitlines() if z.strip().startswith("I:")][-1].split()[1])


def bett(x, versatz, n, schleife=True):
    """n Abtastwerte aus x ab `versatz` Sekunden; laeuft bei Bedarf mit X s Ueberblendung von vorn weiter."""
    k = int(X * SR); out = np.zeros((n + len(x) + k, 2), np.float32); seg = x[int(versatz * SR):]; pos = 0
    while pos < n:
        s = seg.copy()
        if pos: s[:k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None]
        if schleife and pos + len(s) < n + k: s[-k:] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
        out[pos:pos + len(s)] += s
        if not schleife: break
        pos += len(s) - k; seg = x
    return out[:n]


def plan(L, m5):
    """Liste (Stueck, g0, g1, Versatz, Ein, Aus, Schleife, Huelle[(g, dB)])."""
    h = X / 2; P = []
    def st(k, g0, g1, vers=0.0, ein=X, aus=X, schleife=True, huelle=()): P.append((k, g0, g1, vers, ein, aus, schleife, list(huelle)))
    st("M1", 0.0, G(68.2) + h, ein=1.5)
    st("M2", G(68.2) - h, G(276.4) + h)
    st("M3", G(276.4) - h, G(445.9) + h, huelle=[(G(328.5), 0), (G(330.5), -70), (G(336.5), -70), (G(340.5), 0)])      # Schuss bei 332,5
    st("M4", G(445.9) - h, G(862.2) + h)
    st("M5" + m5, G(862.2) - h, G(1260.6) + h)
    # M6: das Stueck wird so gelegt, dass sein Schluss (ohne die letzten 3 s Ausklang) auf den Beginn des Sturzes faellt
    e6 = G(1430.1); n6 = L["M6"] - 3.0; a6 = max(G(1260.6) - h, e6 - n6)
    st("M6", a6, e6, vers=max(0.0, n6 - (e6 - a6)), aus=0.4, schleife=False)
    P[-2] = P[-2][:2] + (a6 + X,) + P[-2][3:]                                                                         # M5 endet mit dem Einsatz von M6
    # M8 endet 2 s vor Filmende mit seinem eigenen Schluss; in der Stille nach "the oldest is 81" haelt es an
    ende = G(*ENDE); b0 = G(1636.85, 1.6); nb = ende - 2.0 - b0; na = max(20.0, L["M8"] - nb); a0 = G(1636.85) - na
    st("M7", G(1445.0), a0 + X, huelle=[(G(1445.0), -8), (G(1550.0), -8), (G(1550.0, 4.5), 0)])                       # bis zur Ankunft fast nichts
    st("M8", a0, G(1636.85), aus=2.0, schleife=False)
    st("M8", b0, ende, vers=na, ein=1.5, aus=0.05, schleife=False)
    return P


def schreibe(pfad, y):
    with wave.open(pfad, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())


def mono(pfad, n):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", pfad, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32)[:n]; return np.pad(x, (0, n - len(x)))


def main():
    mo, ziel = sys.argv[1], sys.argv[2]; m5 = sys.argv[3] if len(sys.argv) > 3 else "D"; pegel = float(sys.argv[4]) if len(sys.argv) > 4 else -40.0
    namen = ["M1", "M2", "M3", "M4", "M5" + m5, "M6", "M7", "M8"]; X_ = {}; L = {}
    for k in namen:
        pf = os.path.join(mo, k + ".wav"); X_[k] = lade(pf) * 10 ** ((pegel - lufs(pf)) / 20); L[k] = len(X_[k]) / SR
    gesamt = G(*ENDE); y = np.zeros((int(gesamt * SR) + SR, 2), np.float32)
    for k, g0, g1, vers, ein, aus, schleife, huelle in plan(L, m5):
        i0 = int(g0 * SR); n = int((g1 - g0) * SR); m = bett(X_[k], vers, n, schleife)
        a = int(ein * SR); b = int(aus * SR)
        m[:a] *= np.linspace(0, 1, a, dtype=np.float32)[:, None]; m[-b:] *= np.linspace(1, 0, b, dtype=np.float32)[:, None]
        if huelle:
            t = g0 + np.arange(n) / SR; m *= (10 ** (np.interp(t, [p[0] for p in huelle], [p[1] for p in huelle]) / 20)).astype(np.float32)[:, None]
        y[i0:i0 + n] += m[:len(y) - i0]
        print(f"{k:4s} Film {g0:7.1f}–{g1:7.1f} s  (Stueck {L[k]:.0f} s ab {vers:.1f} s{', laeuft von vorn weiter' if schleife and L[k] - vers < g1 - g0 else ''})")
    g = int(G(GRENZE) * SR)
    for nr, teil in ((1, y[:g]), (2, y[g:int(gesamt * SR)])):
        schreibe(os.path.join(ziel, f"musik-abschnitt{nr}.wav"), teil)
        n = len(teil); s = mono(os.path.join(ziel, f"schnitt-abschnitt{nr}.wav"), n) + mono(os.path.join(ziel, f"zusatz-abschnitt{nr}.wav"), n)
        z = teil + s[:, None]; schreibe(os.path.join(ziel, f"ton-abschnitt{nr}.wav"), z)
        print(f"ton-abschnitt{nr}.wav: {n / SR:.1f} s, Spitze {20 * np.log10(float(np.abs(z).max())):.1f} dB, Musik allein Spitze {20 * np.log10(float(np.abs(teil).max())):.1f} dB")


if __name__ == "__main__":
    main()
