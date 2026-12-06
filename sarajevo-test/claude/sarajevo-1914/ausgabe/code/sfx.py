"""Leise Geraeuschspur ("ASMR-artig") zu den Bildereignissen, rein synthetisch (numpy), ohne fremde Aufnahmen.

Die Zeiten kommen aus den T_-Angaben der Szenen: jedes Bildereignis bekommt ein sehr leises Geraeusch.
Aufruf:  python3 ausgabe/code/sfx.py AUSGABE.wav [A|B|C] [liste]
"""
import importlib, os, re, sys, wave
import numpy as np

SR = 44100
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SND = os.path.join(ROOT, "audio", "geraeusche")       # Aufnahmen aus der Epidemic-Sound-Bibliothek (ueber Higgsfield), siehe quellen/QUELLEN.md
SCENES = [("s00_cold_open", "ColdOpen"), ("s01_programme", "Programme"), ("s02_six_men", "SixMen"), ("s02b_six_men_2", "SixMen2"),
          ("s03_six_chances", "SixChances"), ("s04_safe_route", "SafeRoute"), ("s05_five_feet", "FiveFeet"), ("s06_wrong_turn", "WrongTurn"),
          ("s07_thirty_seven_days", "ThirtySevenDays")]
# Welches Bildereignis welches Geraeusch bekommt. Alles, was hier nicht steht (vor allem Texttafeln), bleibt still.
KIND = [(r"^EXP$", "bomb"), (r"^SHOT$", "shots"), (r"^JUMP$", "splash"),
        (r"^(MAN|4|5|6|ONE|TWO|FIVE|SIX|THREE|PAIR|MEN|STEP)$", "dot"),                       # Punkte und Figuren erscheinen
        (r"^(OUT|IN|EU|W_OUT|W_IN|W_BACK|PULL|FLY|NEAR|WIDE|ZOOM|CITY|BACK|NEXT|BIG|FACE|PHOTO|VIENNA|PRISON|37|TITLE)$", "move"),   # Kamera, Schnitt, grosses Bild
        (r"^(GO|GHOST|LEAVE|THROW|TURN|ARRIVE|SCATTER|RUN)$", "pass"),                         # etwas faehrt oder fliegt vorbei
        (r"^(TL|ANNEX|LINE|FLOW|ROUTE|MEASURE|GUN|ULT|REPLY|INV|RU|DE_RU|DE_FR|BE|WAR|NEW|OLD|CROSS|DRAW|TWO_LINES|DASH|REM)$", "draw"),   # Linie, Pfeil
        (r"^(HIT|ROAD|FAIL|NOTENOUGH|NOMATTER|X|FRZ|CROWD|ARREST|DEAD)$", "thud")]
VARIANT = {"A": {"dot": ("pop_bubbly", 0.5), "move": ("whoosh_soft_short", 0.30), "pass": ("whoosh_airy", 0.30), "shot": ("shot_a", 0.42)},
           "B": {"dot": ("pop_glass", 0.4), "move": ("whoosh_light", 1.0), "pass": ("whoosh_light", 1.0), "shot": ("shot_b", 1.0)},
           "C": {"dot": ("pop_select", 0.5), "move": ("whoosh_light", 0.7), "pass": ("whoosh_light", 0.7), "shot": ("shot_b", 0.6)}}
FIXED = {"bomb": ("bomb", 1.6), "splash": ("splash", 0.55)}
rng = np.random.default_rng(1914)
_cache = {}


def clip(name):
    """Eine Aufnahme als Mono-Signal (ffmpeg dekodiert)."""
    if name not in _cache:
        import subprocess
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SND, name + ".mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
        n = min(len(x), int(0.05 * SR))
        x[-n:] *= np.linspace(1, 0, n)
        _cache[name] = x
    return _cache[name]


def lowpass(x, k):
    c = np.cumsum(x)
    return (c[k:] - c[:-k]) / k


def sound(kind, var="A"):
    if kind == "draw":                      # Linie oder Pfeil wird gezogen: leises Rauschen, das ansteigt und ausklingt (kam gut an)
        n = int(0.75 * SR)
        x = lowpass(rng.standard_normal(n + 24), 12)[:n] - lowpass(rng.standard_normal(n + 400), 200)[:n] * 0.3
        t = np.arange(n) / n
        return 0.060 * x * np.sin(np.pi * t) ** 2
    if kind == "thud":                      # dumpfer, sehr leiser Schlag
        return 0.055 * clip("boom_deep")[:int(1.2 * SR)] * np.exp(-np.arange(int(1.2 * SR))[:len(clip("boom_deep"))][:int(1.2 * SR)] / (0.35 * SR))
    name, gain = FIXED[kind] if kind in FIXED else VARIANT[var][kind]
    return gain * clip(name)


def events():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    out = []
    for mod, cls in SCENES:
        sc = getattr(importlib.import_module(mod), cls)()
        ev = []
        for name, v in vars(sc).items():
            if not name.startswith("T_"):
                continue
            kind = next((k for pat, k in KIND if re.search(pat, name[2:])), None)
            if kind is None:
                continue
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
            if kind in ("dot", "thud", "draw", "move", "pass") and t - last < (0.45 if kind == "dot" else 1.7 if kind == "move" else 1.1):
                continue
            last = t
            out.append((sc.AUDIO0 + t, kind, mod.split("_")[0] + " " + name))
    return out


def track(var="A", total=831.3):
    ev = events()
    buf = np.zeros(int((total + 4) * SR))
    for t, kind, name in ev:
        s = sound(kind, var)
        i = int(t * SR) - (int(0.12 * SR) if kind in ("move", "pass") else 0)       # Whoosh beginnt kurz vor dem Bildereignis
        i = max(0, i)
        buf[i:i + len(s)] += s[:len(buf) - i]
    return np.clip(buf, -0.9, 0.9), ev


def main():
    var = sys.argv[2] if len(sys.argv) > 2 else "A"
    buf, ev = track(var)
    if len(sys.argv) > 3:
        for t, kind, name in ev:
            print("%7.2f  %-6s %s" % (t, kind, name))
    pcm = (buf * 32767).astype("<i2")
    with wave.open(sys.argv[1], "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    kinds = {}
    for _, k, _ in ev:
        kinds[k] = kinds.get(k, 0) + 1
    print(len(ev), "Geraeusche:", kinds)


if __name__ == "__main__":
    main()
