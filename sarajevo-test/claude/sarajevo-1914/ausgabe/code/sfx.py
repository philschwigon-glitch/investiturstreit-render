"""Leise Geraeuschspur zu den Bildereignissen, nach der Auswahl aus der Hoerprobe (ausgabe/vertont/geraeusch-auswahl.html).

Die Zeiten kommen aus den T_-Angaben der Szenen; die Texttafeln aus tafeln.tsv (Szene, Sekunde: wann eine Tafel erscheint).
Aufruf:  python3 ausgabe/code/sfx.py AUSGABE.wav [liste]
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
        (r"^(OUT|IN|EU|W_OUT|W_IN|W_BACK|PULL|FLY|NEAR|WIDE|ZOOM|CITY|BACK|NEXT|BIG|FACE|PHOTO|VIENNA|PRISON|37|TITLE|THROW)$", "move"),   # Kamera, Schnitt, Wurf
        (r"^(GO|GHOST|LEAVE|TURN|ARRIVE)$", "pass"),                                           # der Wagen faehrt
        (r"^(TL|ANNEX|LINE|FLOW|ROUTE|MEASURE|GUN|ULT|REPLY|INV|RU|DE_RU|DE_FR|BE|WAR|NEW|OLD|CROSS|DRAW|TWO_LINES|DASH|REM)$", "draw"),   # Linie, Pfeil
        (r"^(HIT|ROAD|FAIL|NOTENOUGH|NOMATTER|X|FRZ|CROWD|ARREST|DEAD)$", "thud")]
# Gewaehlte Aufnahmen (Epidemic Sound ueber Higgsfield): Datei, Spitzenpegel in dB wie in der Hoerprobe, laengste Dauer in s.
# "dot" 5 dB leiser als in der Hoerprobe (Wunsch).
PICK = {"move": ("whoosh_crisp", -19, 1.6), "dot": ("pop_bloop", -26, 1.0), "draw": ("crayon", -23, 1.2), "pass": ("vintage_car", -19, 3.5),
        "thud": ("boom_muffled", -18, 2.0), "bomb": ("bomb", -6, 4.5), "splash": ("splash", -15, 3.0), "shot": ("shot_a", -5, 1.8),
        "card": ("paper_slide", -24, 1.0),
        # zweite Runde, nur fuer einzelne Stellen: Linie am Anfang, Zoom bei 0:03/0:05, die sechs Punkte, Messlinie, Zoom auf die Karte bei 1:56
        "shimmer": ("shimmer", -22, 1.5), "move2": ("whoosh_cinematic", -19, 2.2), "dot2": ("pulse_dark", -21, 1.3),
        "draw2": ("pencil_line", -22, 3.0), "zoomout": ("whoosh_tonal", -19, 4.0)}
GAP = {"move": 3.0, "dot": 0.45, "dot2": 0.45, "draw": 1.1, "pass": 4.0, "thud": 1.1, "card": 2.0}      # Mindestabstand zum vorigen gleichen Geraeusch
_cache = {}


def room(x, echoes, tail, wet):
    """Fruehe Rueckwuerfe [(Sekunden, Staerke)] und ein Nachhall aus abklingendem Rauschen (gefaltet)."""
    n = len(x) + int((tail + 0.4) * SR)
    y = np.zeros(n); y[:len(x)] = x
    for dt, g in echoes:
        i = int(dt * SR); y[i:i + len(x)] += g * x
    t = np.arange(int(tail * SR)) / SR
    ir = np.random.default_rng(28).standard_normal(len(t)) * np.exp(-t / (tail / 5.0))
    k = 6
    c = np.cumsum(np.concatenate([np.zeros(k), ir]))
    ir = (c[k:] - c[:-k]) / k               # etwas dumpfer
    m = 1 << int(np.ceil(np.log2(n + len(ir))))
    rev = np.fft.irfft(np.fft.rfft(y, m) * np.fft.rfft(ir, m), m)[:n]
    return y + wet * rev / (np.abs(rev).max() or 1.0)


def sound(kind):
    """Eine Aufnahme als Mono-Signal: Stille am Anfang weg, gekuerzt, auf den Spitzenpegel gebracht (wie in der Hoerprobe)."""
    if kind not in _cache:
        import subprocess
        name, db, maxlen = PICK[kind]
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SND, name + ".mp3"), "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                             capture_output=True, check=True).stdout
        x = np.frombuffer(raw, dtype="<i2").astype(np.float64) / 32768.0
        nz = np.nonzero(np.abs(x) > 0.02 * np.abs(x).max())[0]
        x = x[max(0, nz[0] - 200):].copy()
        if len(x) > maxlen * SR:
            x = x[:int(maxlen * SR)]
            n = int(0.5 * SR)
            x[-n:] *= np.linspace(1, 0, n)
        x = x / np.abs(x).max()
        if kind == "shot":                  # Raumklang: Rueckwurf von den Hauswaenden einer Strasse, dann Nachhall
            x = room(x, [(0.055, 0.42), (0.105, 0.30), (0.19, 0.20), (0.33, 0.12)], 1.5, 0.30)
        if kind == "bomb":                  # tiefes Grollen darunter, etwas Nachhall
            r = np.random.default_rng(1914).standard_normal(int(4.0 * SR))
            for k in (40, 90, 200):         # mehrfach geglaettet: nur die Tiefen bleiben
                c = np.cumsum(np.concatenate([np.zeros(k), r]))
                r = (c[k:] - c[:-k]) / k
            tt = np.arange(len(r)) / SR
            r = r / np.abs(r).max() * np.minimum(1.0, tt / 0.04) * np.exp(-tt / 1.1)
            x = room(x, [(0.08, 0.3), (0.17, 0.2)], 1.8, 0.25)
            n = max(len(x), len(r))
            y = np.zeros(n); y[:len(x)] += x; y[:len(r)] += 0.8 * r
            x = y
        _cache[kind] = x / np.abs(x).max() * 10 ** (db / 20)
    return _cache[kind]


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
        ev += [(x, "card", "Tafel") for x in CARDS.get(mod, [])]
        # Gleiches klingt gleich: jede Kamerabewegung (kamera.tsv) und jede gezogene Linie (linien.tsv), die noch keinen Ton hat
        for x in CAMS.get(mod, []):
            if not any(abs(x - e[0]) < 1.5 and e[1] in ("move", "pass") for e in ev):
                ev.append((x, "move", "Kamera"))
        for x in LINES.get(mod, []):
            if not any(abs(x - e[0]) < 1.3 and e[1] in ("draw", "pass") for e in ev):
                ev.append((x, "draw", "Linie"))
        if mod == "s00_cold_open":          # Anfang nach der zweiten Auswahl
            ev = [e for e in ev if not (e[1] == "move" and e[0] < 7.0) and not (e[1] == "draw" and e[0] < 2.0)]
            ev = [(t, {"dot": "dot2", "draw": "draw2"}.get(k, k), n) for t, k, n in ev]
            ev += [(0.12, "shimmer", "Linie"), (sc.T_OUT, "move2", "T_OUT"), (sc.T_IN, "move2", "T_IN")]
        if mod == "s01_programme":          # "Look at the map": Zoom hinaus auf die drei Laender
            ev = [e for e in ev if not (e[1] in ("card", "move") and abs(e[0] - sc.T_BOSNIA[0]) < 1.6)]
            ev.append((sc.T_BOSNIA[0], "zoomout", "T_BOSNIA"))
        ev = sorted(e for e in ev if (0.3 <= e[0] or e[1] == "shimmer") and e[0] < sc.DUR - 0.3)
        shots = [e[0] for e in ev if e[1] == "shot"]
        if shots:                           # nach den Schuessen 4 s nichts ausser dem Nachhall
            ev = [e for e in ev if e[1] == "shot" or not (shots[0] - 1.0 < e[0] < shots[-1] + 4.0)]
        last = {}
        for t, kind, name in ev:            # nichts haeufen: jedes Geraeusch braucht Abstand zu seinesgleichen
            if t - last.get(kind, -99) < GAP.get(kind, 0):
                continue
            if kind == "card" and any(abs(t - t2) < 0.6 for t2, k2, _ in ev if k2 != "card"):
                continue                    # eine Tafel, die zusammen mit einem anderen Ereignis kommt, bleibt still
            last[kind] = t
            out.append((sc.AUDIO0 + t, kind, mod.split("_")[0] + " " + name))
    return out


def cards(name="tafeln.tsv"):
    out = {}
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), name)
    if os.path.exists(p):
        for line in open(p):
            mod, t = line.split("\t")
            out.setdefault(mod, []).append(float(t))
    return out


CARDS, CAMS, LINES = cards(), cards("kamera.tsv"), cards("linien.tsv")


def track(total=831.3):
    ev = events()
    buf = np.zeros(int((total + 6) * SR))
    for t, kind, name in ev:
        s = sound(kind)
        i = max(0, int(t * SR) - (int(0.12 * SR) if kind in ("move", "move2", "zoomout") else 0))       # Whoosh beginnt kurz vor dem Bildereignis
        buf[i:i + len(s)] += s[:len(buf) - i]
    return np.clip(buf, -0.9, 0.9), ev


def main():
    buf, ev = track()
    if len(sys.argv) > 2:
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
