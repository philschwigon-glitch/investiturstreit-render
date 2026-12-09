"""Flimmerpruefung ueber ein ganzes Video (Rueckmeldung 28).
Mass "Blinken": Anteil der Bildpunkte, deren Helligkeit von Bild zu Bild um mehr als SCHWELLE springt und im naechsten Bild wieder
zurueckspringt (f0 -> f1 -> f2 mit |f1-f0| > S, |f2-f1| > S, entgegengesetzt, |f2-f0| < S/2). Eine ruhige Kamerabewegung verschiebt Kanten
und erzeugt das kaum; Tiefenflimmern, Moire und Stroboskop an feinen Mustern erzeugen es flaechig.
Aufruf: python3 werkzeug/flimmer.py VIDEO [SCHWELLE=24] [BILD.jpg]  -> je Sekunde der Anteil in Promille, am Ende die schlimmsten Sekunden;
mit BILD.jpg zusaetzlich eine Karte, wo es in der schlimmsten Sekunde blinkt."""
import sys, subprocess, numpy as np
v = sys.argv[1]; S = float(sys.argv[2]) if len(sys.argv) > 2 else 24.0; w, h = 960, 540
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", v, "-vf", f"scale={w}:{h}:flags=area", "-f", "rawvideo", "-pix_fmt", "gray", "-"], stdout=subprocess.PIPE)
buf = []; out = []; karten = {}
while True:
    b = p.stdout.read(w * h)
    if len(b) < w * h: break
    buf.append(np.frombuffer(b, np.uint8).astype(np.float32).reshape(h, w)); buf = buf[-3:]
    if len(buf) == 3:
        a, c = buf[1] - buf[0], buf[2] - buf[1]; m = (np.abs(a) > S) & (np.abs(c) > S) & (a * c < 0) & (np.abs(buf[2] - buf[0]) < S / 2)
        out.append(m.mean() * 1000); k = (len(out) - 1) // 30; karten[k] = karten.get(k, 0) + m
o = np.array(out); sek = [o[k:k + 30].mean() for k in range(0, len(o), 30)]
print("Bilder", len(o) + 2, " Schwelle", S)
for k in range(0, len(sek), 10): print("%3d s: " % k + " ".join("%5.2f" % x for x in sek[k:k + 10]))
rang = np.argsort(sek)[::-1][:6]
print("Mittel %.2f Promille, Median %.2f, schlimmste Sekunden: " % (o.mean(), np.median(sek)) + ", ".join("%d s (%.2f)" % (k, sek[k]) for k in rang))
if len(sys.argv) > 3:
    from PIL import Image
    Image.fromarray(np.clip(karten[int(rang[0])] / 30.0 * 255 * 6, 0, 255).astype(np.uint8)).save(sys.argv[3], quality=90)
