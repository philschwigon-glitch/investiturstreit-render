#!/usr/bin/env python3
"""Baut aus gerenderten Szenen (stumm, mit eingerechneten Pausen) die Schnittfassung: Bild und Sprecherton nach code/schnitt.py
(PAUSEN = Stille im Ton, STREICH = Bild und Ton entfallen; an jeder Tonnaht 25 ms Blende).

Aufruf (im Projektordner):  python3 werkzeug/schnittfassung.py RENDERORDNER ZIELORDNER [--hoehe 720] [--crf 17] [--teile 1,2] [--einzeln]
  RENDERORDNER  enthaelt probe-<name>.mp4 aus  OUTDIR=RENDERORDNER python3 code/cXX.py video
  ZIELORDNER    bekommt ballonflucht-abschnitt1.mp4 / -abschnitt2.mp4 (ohne Zeitanzeige) und schnitt-abschnittN.wav
  --einzeln     schreibt zusaetzlich jede Szene vertont und ungekuerzt nach ausgabe/probe-<name>.mp4 (1080p, Bild kopiert)
Eine weitere Tonspur (Musik/Geraeusche) kann spaeter als  ZIELORDNER/zusatz-abschnittN.wav  danebenliegen; sie wird dazugemischt."""
import os, subprocess, sys, wave
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import schnitt as SN

SR = 48000
AUFNAHME = "audio/Ballonflucht komplett.mp3"
TEIL = {1: [("cold-open", 0.0, 68.2), ("teilung", 68.2, 276.4), ("grenze", 276.4, 346.6), ("alltag", 346.6, 445.9)],
        2: [("poessneck", 445.9, 529.6), ("hoch", 529.6, 590.8), ("rechnung", 590.8, 640.4), ("erster", 640.4, 756.8), ("zweiter", 756.8, 862.2),
            ("juli", 862.2, 923.3), ("drinnen", 923.3, 993.0), ("fund", 993.0, 1064.6), ("spuren", 1064.6, 1150.8), ("dritter", 1150.8, 1260.6),
            ("start", 1260.6, 1338.5), ("flug", 1338.5, 1437.5), ("seite", 1437.5, 1569.0), ("folgen", 1569.0, 1687.7)]}


def sprecher():
    p = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", AUFNAHME, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
    vo = np.frombuffer(p.stdout, np.float32).copy(); n = int(0.025 * SR)
    for a, b in getattr(SN, "STUMM", []):                                     # Schnittfehler stumm schalten, weich ein- und ausgeblendet
        i, j = int(a * SR), int(b * SR); r = np.linspace(1, 0, n, dtype=np.float32); vo[i:i + n] *= r; vo[i + n:j - n] = 0; vo[j - n:j] *= r[::-1]
    return vo


def szenenton(vo, A0, A1):
    """Ton einer Szene auf ihrer Szenenzeit (Pausen als Stille)."""
    teile, ta = [], A0
    for pt, pd, _ in sorted(p for p in SN.PAUSEN if A0 <= p[0] < A1):
        teile += [vo[int(ta * SR):int(pt * SR)], np.zeros(int(pd * SR), np.float32)]; ta = pt
    teile.append(vo[int(ta * SR):int(A1 * SR)])
    return np.concatenate(teile)


def behalten(A0, A1):
    """Szenenzeit-Abschnitte, die bleiben (Streichungen herausgenommen)."""
    D = SN.dauer(A0, A1); weg = sorted((SN.szenenzeit(A0, max(a, A0)), SN.szenenzeit(A0, min(b, A1))) for a, b in SN.STREICH if a < A1 and b > A0)
    out, s = [], 0.0
    for a, b in weg:
        if a > s: out.append((s, a))
        s = max(s, b)
    if s < D: out.append((s, D))
    return out


def blenden(x, n=int(0.025 * SR)):
    if len(x) > 2 * n: x = x.copy(); r = np.linspace(0, 1, n, dtype=np.float32); x[:n] *= r; x[-n:] *= r[::-1]
    return x


def bilder(f):
    return int(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip() or 0)


def main():
    a = sys.argv[1:]; V, Z = a[0], a[1]; hoehe = int(a[a.index("--hoehe") + 1]) if "--hoehe" in a else 720
    teile = [int(x) for x in a[a.index("--teile") + 1].split(",")] if "--teile" in a else [1, 2]
    os.makedirs(Z, exist_ok=True); vo = sprecher(); ok = True
    for nr in teile:
        stuecke, ton, i = [], [], 0; crf = a[a.index("--crf") + 1] if "--crf" in a else ("24" if hoehe <= 720 else "20")
        for name, A0, A1 in TEIL[nr]:
            f = f"{V}/probe-{name}.mp4"; D = SN.dauer(A0, A1); ist, soll = bilder(f), round(D * 30)
            print(f"{name}: {ist} Bilder (Soll mindestens {soll})" + ("" if ist >= soll else "   <-- ZU KURZ")); ok &= ist >= soll
            st = szenenton(vo, A0, A1)
            if "--einzeln" in a:
                w = f"{Z}/_{name}.wav"; schreibe(w, st)
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", f, "-i", w, "-map", "0:v", "-map", "1:a", "-t", f"{D:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"ausgabe/probe-{name}.mp4"], check=True); os.remove(w)
            for s0, s1 in behalten(A0, A1):
                # jedes Stueck einzeln kodieren (bildgenau, wenig Speicher), danach ohne Neukodierung aneinanderhaengen
                n0, n1 = round(s0 * 30), round(s1 * 30); st_ = f"{Z}/_stueck{nr}-{i:03d}.mp4"; i += 1
                subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", f, "-vf", f"trim=start_frame={n0}:end_frame={n1},setpts=PTS-STARTPTS,scale=-2:{hoehe}", "-an", "-c:v", "libx264", "-crf", crf, "-preset", "fast", "-pix_fmt", "yuv420p", "-threads", "3", st_], check=True)
                stuecke.append(st_); x = st[int(n0 / 30 * SR):int(n1 / 30 * SR)]
                ton.append(blenden(x) if (s0 > 0 or s1 < D) else x)
        t = np.concatenate(ton); zus = f"{Z}/zusatz-abschnitt{nr}.wav"; w = f"{Z}/schnitt-abschnitt{nr}.wav"; schreibe(w, t)
        liste = f"{Z}/_liste{nr}.txt"; open(liste, "w").write("".join(f"file '{os.path.abspath(x)}'\n" for x in stuecke))
        cmd = ["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste, "-i", w]
        if os.path.exists(zus): cmd += ["-i", zus, "-filter_complex", "[1:a][2:a]amix=inputs=2:normalize=0[a]", "-map", "0:v", "-map", "[a]"]
        else: cmd += ["-map", "0:v", "-map", "1:a"]
        ziel = f"{Z}/ballonflucht-abschnitt{nr}.mp4"
        subprocess.run(cmd + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", ziel], check=True)
        for x in stuecke + [liste]: os.remove(x)
        print(f"{ziel}: {bilder(ziel)} Bilder, Ton {len(t) / SR:.2f} s")
    sys.exit(0 if ok else 1)


def schreibe(pfad, x):
    with wave.open(pfad, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


if __name__ == "__main__":
    main()
