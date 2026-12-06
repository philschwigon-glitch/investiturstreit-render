"""Hoerproben nur Ton: Stimme + Geraeusche + Musik fuer einen Filmausschnitt.
Aufruf: python3 ausgabe/code/musikprobe.py SFX.wav OUT.mp3 START ENDE  SPUR [SPUR ...]
SPUR = datei:filmstart:filmende:versatz:lufs:ein:aus  (Zeiten in Filmsekunden, versatz = Stelle im Stueck,
ein/aus = Blenden in s; aus=0 heisst harter Schnitt). Zu kurze Stuecke laufen mit 4 s Ueberblendung weiter."""
import os, subprocess, sys
import numpy as np
SR = 44100
VOICE = "audio/Sarajevo F5c komplett.mp3"

def load(path, a=None, b=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(a), "-t", str(b - a)] if a is not None else []) + \
          ["-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()

def lufs(path):
    out = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float([l for l in out.splitlines() if l.strip().startswith("I:")][-1].split()[1])

def bed(path, offset, n, level):
    x = load(path) * 10 ** ((level - lufs(path)) / 20)
    env = np.abs(x).max(axis=1)
    live = np.nonzero(env > 10 ** (-50 / 20))[0]
    x = x[live[0]:live[-1] + 1]
    X = int(4 * SR)
    out = np.zeros((n + len(x), 2), dtype=np.float32)
    seg, pos = x[int(offset * SR):], 0
    while pos < n:
        s = seg.copy()
        if pos:
            s[:X] *= np.linspace(0, 1, X)[:, None]
        s[-X:] *= np.linspace(1, 0, X)[:, None] if pos + len(s) < n + X else 1
        out[pos:pos + len(s)] += s[:len(out) - pos]
        pos += len(s) - X
        seg = x
    return out[:n]

def mix(sfx, a, b, tracks):
    n = int((b - a) * SR)
    y = np.zeros((n, 2), dtype=np.float32)
    voice = load(VOICE, a, b)
    if os.environ.get("STIMME_ENDE"):                    # Stimme endet hier (0,4 s Ausblende), z. B. vor dem Ausblick
        e = int((float(os.environ["STIMME_ENDE"]) - a) * SR)
        k = int(0.4 * SR)
        voice[e - k:e] *= np.linspace(1, 0, k)[:, None]
        voice[e:] = 0
    for src in (voice, load(sfx, a, b)):
        y[:min(n, len(src))] += src[:n]
    for path, t0, t1, off, level, fin, fout in tracks:
        i0, i1 = int((t0 - a) * SR), int((t1 - a) * SR)
        m = bed(path, off, i1 - i0, level)
        if fin:
            k = int(fin * SR); m[:k] *= np.linspace(0, 1, k)[:, None]
        if fout:
            k = int(fout * SR); m[-k:] *= np.linspace(1, 0, k)[:, None]
        else:
            k = int(0.02 * SR); m[-k:] *= np.linspace(1, 0, k)[:, None]
        y[i0:i1] += m
    return np.clip(y, -1, 1)

if __name__ == "__main__":
    sfx, out, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
    tr = []
    for s in sys.argv[5:]:
        p = s.rsplit(":", 6)
        tr.append((p[0],) + tuple(float(v) for v in p[1:]))
    y = mix(sfx, a, b, tr)
    codec = ["-c:a", "pcm_s16le"] if out.endswith(".wav") else ["-c:a", "libmp3lame", "-b:a", "112k"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"] + codec + [out],
                   input=y.tobytes(), check=True)
