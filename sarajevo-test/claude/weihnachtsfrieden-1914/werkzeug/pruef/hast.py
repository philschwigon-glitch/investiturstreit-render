"""Kamera-Hast lokal messen: rendert MODUL von a bis b (Filmzeit) mit 30 B/s, 160x90 grau, Sekundenmittel und Spitze. Optional VAR=datei.py (wird vor Szene() ausgefuehrt, bekommt das Modul als m)."""
import sys, os, importlib, time, numpy as np
sys.path.insert(0, ".")
from PIL import Image
m = importlib.import_module(sys.argv[1]); a, b = float(sys.argv[2]), float(sys.argv[3])
if os.environ.get("VAR"): exec(open(os.environ["VAR"]).read(), {"m": m, "np": np})
Z = m.Szene(); F = []; t0 = time.time(); n = int(round((b - a) * 30)) + 1
for i in range(n):
    F.append(np.asarray(Image.fromarray(Z.frame(a + i / 30 - Z.A0)).convert("L").resize((160, 90), Image.BILINEAR), float))
d = np.abs(np.diff(np.array(F), axis=0)).mean((1, 2))
print("%.2f s je Bild" % ((time.time() - t0) / n))
for s in range(0, len(d), 30): print("%.1f: Mittel %.1f Spitze %.1f" % (a + s / 30, d[s:s + 30].mean(), d[s:s + 30].max()))
if os.environ.get("OUT"): np.save(os.environ["OUT"], d)
