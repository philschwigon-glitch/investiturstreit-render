"""Leise Geraeuschspur ("ASMR-artig") zu den Bildereignissen, rein synthetisch (numpy), ohne fremde Aufnahmen.

Die Zeiten kommen aus den T_-Angaben der Szenen: jedes Bildereignis bekommt ein sehr leises Geraeusch.
Aufruf:  python3 ausgabe/code/sfx.py AUSGABE.wav [liste]
"""
import importlib, os, re, sys, wave
import numpy as np

SR = 44100
SCENES = [("s00_cold_open", "ColdOpen"), ("s01_programme", "Programme"), ("s02_six_men", "SixMen"), ("s02b_six_men_2", "SixMen2"),
          ("s03_six_chances", "SixChances"), ("s04_safe_route", "SafeRoute"), ("s05_five_feet", "FiveFeet"), ("s06_wrong_turn", "WrongTurn"),
          ("s07_thirty_seven_days", "ThirtySevenDays")]
# Art des Geraeuschs nach dem Namen des Ereignisses
KIND = [(r"EXP$", "boom"), (r"SHOT", "shots"), (r"JUMP", "splash"), (r"THROW|GHOST|GO$|LEAVE|TURN", "whoosh"),
        (r"TL$|LINE|FLOW|ULT|REPLY|GUN|ROUTE|ARROW|INV$|CROSS|RU$|DE_RU|DE_FR|BE$|WAR$|RUN|MEASURE|ANNEX", "draw"),
        (r"HIT|ROAD|FAIL|NOTENOUGH|NOMATTER|CROWD|FRZ", "tock")]
rng = np.random.default_rng(1914)


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1.0, t / attack) * np.exp(-t / decay)


def lowpass(x, k):
    c = np.cumsum(x)
    return (c[k:] - c[:-k]) / k


def sound(kind):
    if kind == "pop":                       # Tafel erscheint: weicher, kurzer Ton
        n = int(0.16 * SR); t = np.arange(n) / SR
        f = 470 - 110 * t / t[-1]
        return 0.050 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.004, 0.045)
    if kind == "tock":                      # dumpfes Klopfen
        n = int(0.22 * SR); t = np.arange(n) / SR
        return 0.075 * np.sin(2 * np.pi * 150 * t) * env(n, 0.003, 0.05)
    if kind == "draw":                      # Linie oder Pfeil wird gezogen: leises Rauschen, das ansteigt und ausklingt
        n = int(0.75 * SR)
        x = lowpass(rng.standard_normal(n + 24), 12)[:n] - lowpass(rng.standard_normal(n + 400), 200)[:n] * 0.3
        t = np.arange(n) / n
        return 0.060 * x * np.sin(np.pi * t) ** 2
    if kind == "whoosh":
        n = int(0.9 * SR)
        x = lowpass(rng.standard_normal(n + 60), 40)[:n]
        t = np.arange(n) / n
        return 0.16 * x * np.sin(np.pi * t ** 0.7) ** 3
    if kind == "boom":                      # Bombe: tief und weich, kein Knall
        n = int(1.6 * SR); t = np.arange(n) / SR
        f = 70 - 28 * np.minimum(1, t / 0.5)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.006, 0.38)
        return 0.17 * x + 0.3 * lowpass(rng.standard_normal(n + 120), 80)[:n] * env(n, 0.004, 0.25)
    if kind == "shot":                      # Schuss: gedaempfter kurzer Schlag
        n = int(0.5 * SR); t = np.arange(n) / SR
        x = np.sin(2 * np.pi * 95 * t) * env(n, 0.002, 0.09)
        return 0.14 * x + 0.22 * lowpass(rng.standard_normal(n + 30), 20)[:n] * env(n, 0.001, 0.035)
    if kind == "splash":
        n = int(0.9 * SR)
        x = rng.standard_normal(n + 8)
        x = (x[8:] - lowpass(x, 8)[:n]) * 0.5 + lowpass(rng.standard_normal(n + 30), 24)[:n]
        return 0.075 * x * env(n, 0.03, 0.22)
    raise KeyError(kind)


def events():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    out = []
    for mod, cls in SCENES:
        sc = getattr(importlib.import_module(mod), cls)()
        ev = []
        for name, v in vars(sc).items():
            if not name.startswith("T_"):
                continue
            kind = next((k for pat, k in KIND if re.search(pat, name[2:])), "pop")
            vals = v if isinstance(v, (list, tuple)) else [v]
            vals = [x for x in vals if isinstance(x, (int, float))]
            if kind == "shots":
                ev += [(x, "shot", name) for x in vals]
            elif isinstance(v, list):
                ev += [(x, kind, name) for x in vals]
            elif vals:
                ev.append((vals[0], kind, name))
        ev = sorted(e for e in ev if 0.3 <= e[0] < sc.DUR - 0.3)
        last = -9
        for t, kind, name in ev:            # nichts haeufen: leise Tafeltoene brauchen Abstand
            if kind in ("pop", "tock", "draw") and t - last < 0.7:
                continue
            last = t
            out.append((sc.AUDIO0 + t, kind, mod.split("_")[0] + " " + name))
    return out


def main():
    ev = events()
    total = 831.3
    buf = np.zeros(int((total + 3) * SR))
    for t, kind, name in ev:
        s = sound(kind)
        i = int(t * SR)
        buf[i:i + len(s)] += s[:len(buf) - i]
        if len(sys.argv) > 2:
            print("%7.2f  %-6s %s" % (t, kind, name))
    buf = np.clip(buf, -0.9, 0.9)
    pcm = (buf * 32767).astype("<i2")
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    kinds = {}
    for _, k, _ in ev:
        kinds[k] = kinds.get(k, 0) + 1
    print(len(ev), "Geraeusche:", kinds)


if __name__ == "__main__":
    main()
