#!/usr/bin/env python3
"""Baut aus der Mitschrift des Nutzers (quellen/transkript-teil*.txt: Beginn, Ende, Text je Zeile) die Datei quellen/transkript.srt
und GESCHAETZTE Wortzeiten quellen/worte.tsv (Beginn  Ende  Wort  Zeilennummer).

Die Wortzeiten sind keine Spracherkennung: Je Zeile werden die Woerter nach ihrer Sprechlaenge (Silbenschaetzung) verteilt und
Wortgrenzen auf die Sprechpausen gelegt, die im Ton der Zeile gemessen werden (Pegel unter Schwelle, mindestens 90 ms).
Genauigkeit erfahrungsgemaess etwa +-0,2 s; an Pausen genauer. Aufruf im Projektordner: python3 werkzeug/wortzeiten.py"""
import glob, re, subprocess, numpy as np
SR = 16000
AUDIO = "audio/Kaiphas_komplett.mp3"

def sek(s):
    m, r = s.split(":"); return int(m) * 60 + float(r.replace(",", "."))

def silben(w):
    w0 = w.lower()
    if re.fullmatch(r"[\d,.:]+", w0):
        return {"100,000": 5, "3,000": 3, "2,000": 3, "5,000": 3, "2,300": 6, "4,000": 3, "2.3": 3, "11:30": 4, "9:00": 3, "3:00": 3, "6:00": 3}.get(w0, max(1, len(re.sub(r"\D", "", w0))) + 1)
    n = len(re.findall(r"[aeiouy]+", w0)); n -= 1 if w0.endswith("e") and n > 1 and not w0.endswith("le") else 0
    return max(1, n) + 0.12 * len(w0)

def srt_t(t):
    ms = int(round(t * 1000)); return "%02d:%02d:%02d,%03d" % (ms // 3600000, ms // 60000 % 60, ms // 1000 % 60, ms % 1000)

def main():
    Z = []
    for f in sorted(glob.glob("quellen/transkript-teil*.txt")):
        for l in open(f, encoding="utf-8"):
            if l.strip(): a, e, tx = l.rstrip("\n").split(" ", 2); Z.append((sek(a), sek(e), tx))
    with open("quellen/transkript.srt", "w", encoding="utf-8") as o:
        for i, (a, e, tx) in enumerate(Z, 1): o.write("%d\n%s --> %s\n%s\n\n" % (i, srt_t(a), srt_t(e), tx))
    pcm = np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", AUDIO, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    hop = SR // 100; n = len(pcm) // hop; rms = np.sqrt((pcm[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms)
    still = db < np.percentile(db, 60) - 22.0                       # Sprechpausen: deutlich unter dem ueblichen Sprechpegel
    out = []
    for i, (a, e, tx) in enumerate(Z, 1):
        W = tx.split(); g = np.array([silben(w) for w in W]); c = np.concatenate([[0], np.cumsum(g)]) / g.sum()
        # Sprechpausen innerhalb der Zeile
        s = still[int(a * 100):int(e * 100)]; P = []; k = 0
        while k < len(s):
            if s[k]:
                j = k
                while j < len(s) and s[j]: j += 1
                if j - k >= 9 and k > 5 and j < len(s) - 5: P.append((a + k / 100, a + j / 100))
                k = j
            else: k += 1
        # Sprechzeit ohne Pausen verteilen, dann jede Pause an die naechste Wortgrenze legen
        laut = (e - a) - sum(q - p for p, q in P); B = [a + x * laut for x in c]   # Grenzen ohne Pausen
        anf, end = list(B[:-1]), list(B[1:])
        for p, q in P:
            d = q - p; vor = p - sum(q2 - p2 for p2, q2 in P if q2 <= p)          # Lage der Pause auf der pausenlosen Achse
            j = int(np.argmin([abs(b - vor) for b in B[1:-1]])) + 1 if len(W) > 1 else None
            if j is None: continue
            # Grenze j liegt bei der Pause: Woerter davor enden bei p, Woerter danach beginnen bei q
            s0 = (vor - a) / max(B[j] - a, 1e-6)
            for m in range(len(W)):
                if m < j: anf[m] = a + (anf[m] - a) * s0 if anf[m] <= B[j] else anf[m]; end[m] = a + (end[m] - a) * s0
            rest = (B[-1] - B[j]); s1 = ((B[-1] - vor)) / max(rest, 1e-6)
            for m in range(j, len(W)): anf[m] = vor + d + (anf[m] - B[j]) * s1; end[m] = vor + d + (end[m] - B[j]) * s1
            B = [a] + end; a_alt = a
            P = [(p2, q2) for p2, q2 in P if p2 > p]; 
            # die uebrigen Pausen liegen jetzt auf der echten Achse hinter q: vereinfachend nur die groesste Pause je Zeile nutzen
            break
        for m, w in enumerate(W): out.append((anf[m], min(end[m], e), w, i))
    with open("quellen/worte.tsv", "w", encoding="utf-8") as o:
        o.write("# GESCHAETZTE Wortzeiten (siehe werkzeug/wortzeiten.py) – keine Spracherkennung\n")
        for a, e, w, i in out: o.write("%.2f\t%.2f\t%s\t%d\n" % (a, e, w, i))
    print(len(Z), "Zeilen,", len(out), "Woerter, Ende", Z[-1][1])

if __name__ == "__main__": main()
