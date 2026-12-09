#!/usr/bin/env python3
"""Flimmern gegen eine Referenz (Rueckmeldung 33, Regie zu 2ea9f16): dieselben Bilder einmal normal und einmal mit 16-facher Abtastung
gerechnet. Die Referenz ist die flimmerfreie Wahrheit; d = Normal - Referenz ist der Abtastfehler. Flimmern ist, wo dieser Fehler von Bild zu
Bild springt: f = |d(t) - (d(t-1) + d(t+1)) / 2|, OHNE Bewegungsausgleich. Kachelwert = Anteil der Pixel-Bilder mit f > SCHWELLE in Prozent.
Aufruf: python3 werkzeug/flimmer_ref.py NORMAL.mp4 REFERENZ.mp4 PRAEFIX [START_NORMAL_S [DAUER_S]]   (Referenz beginnt bei 0)
Umgebung: KACHEL (64), SCHWELLE (Graustufen, 6), GRENZE (3 %)."""
import sys, os, subprocess, numpy as np, cv2
K = int(os.environ.get("KACHEL", 64)); S_ = float(os.environ.get("SCHWELLE", 6)); G = float(os.environ.get("GRENZE", 3))
def lies(p, t0=0.0, d=None):
    c = ["ffmpeg", "-loglevel", "error", "-ss", str(t0), "-i", p] + (["-t", str(d)] if d else []) + ["-vf", "scale=1920:1080", "-f", "rawvideo", "-pix_fmt", "gray", "-"]
    b = subprocess.run(c, capture_output=True).stdout; return np.frombuffer(b, np.uint8).reshape(-1, 1080, 1920).astype(np.float32)
n_, r_, pre = sys.argv[1:4]; t0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0; R = lies(r_, 0.0, float(sys.argv[5]) if len(sys.argv) > 5 else None)
NN = lies(n_, max(0.0, t0 - 0.1), len(R) / 30.0 + 0.4)       # Bildgenau ausrichten: der Versatz mit dem kleinsten Abstand (Suchen im Video trifft nicht immer dasselbe Bild)
ab = [float(np.abs(NN[o:o + 12, ::4, ::4] - R[:12, ::4, ::4]).mean()) for o in range(0, len(NN) - len(R) + 1)]; o = int(np.argmin(ab)); N = NN[o:o + len(R)]; print(f"Ausrichtung: Versatz {o} Bilder (Abstand {ab[o]:.2f}, Nachbarn {[round(x, 1) for x in ab[max(0, o - 1):o + 2]]})")
d = N - R; f = np.abs(d[1:-1] - 0.5 * (d[:-2] + d[2:])); ny, nx = 1080 // K, 1920 // K
kach = (f > S_)[:, :ny * K, :nx * K].reshape(len(f), ny, K, nx, K).mean((0, 2, 4)) * 100; betrag = np.abs(d)[:, :ny * K, :nx * K].reshape(len(d), ny, K, nx, K).mean((0, 2, 4))
j, i = np.unravel_index(kach.argmax(), kach.shape)
print(f"{os.path.basename(n_)} ab {t0:.2f} s, {len(d)} Bilder | schlimmste Kachel {kach.max():.2f} % bei x {i * K}, y {j * K} | Kacheln ueber {G:g} %: {(kach > G).sum()} von {kach.size} | "
      f"Mittel {kach.mean():.3f} % | mittlerer Fehlbetrag {betrag.mean():.2f}, groesste Kachel {betrag.max():.2f} | {'BESTANDEN' if kach.max() <= G else 'NICHT BESTANDEN'}")
m = len(N) // 2; bild = cv2.cvtColor(N[m].astype(np.uint8), cv2.COLOR_GRAY2BGR); karte = cv2.resize(np.clip(kach / (3 * G), 0, 1).astype(np.float32), (nx * K, ny * K), interpolation=cv2.INTER_NEAREST)
kb = np.zeros_like(bild); kb[:ny * K, :nx * K, 2] = karte * 255; kb[:ny * K, :nx * K, 0] = karte * 200
for a in range(ny):
    for b in range(nx):
        if kach[a, b] > G: cv2.rectangle(bild, (b * K, a * K), (b * K + K, a * K + K), (200, 60, 255), 2)
cv2.imwrite(pre + ".jpg", cv2.resize(np.concatenate([bild, kb], 1), (1920, 540)), [cv2.IMWRITE_JPEG_QUALITY, 88])
