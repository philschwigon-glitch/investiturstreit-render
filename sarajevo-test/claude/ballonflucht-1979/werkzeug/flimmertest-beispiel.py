"""Flimmerpruefung: python3 flim.py modul Klasse OUT t1 t2 ... – je Zeit 3 Bilder (1/30 s), zweite Zeitdifferenz."""
import sys, os, importlib
sys.path.insert(0, "/home/user/investiturstreit-render/sarajevo-test/claude/ballonflucht-1979/code")
import numpy as np
from PIL import Image
m = importlib.import_module(sys.argv[1]); s = getattr(m, sys.argv[2])(); out = sys.argv[3]
rows = []
for t in [float(x) for x in sys.argv[4:]]:
    DT = float(os.environ.get('DT', 1 / 30.0)); fr = [s.frame(t + k * DT).astype(np.int16) for k in range(3)]
    d2 = np.abs(fr[0] - 2 * fr[1] + fr[2]).max(2); d1 = np.abs(fr[1] - fr[0]).max(2)
    print("t=%.2f  1.Diff %.2f  2.Diff %.2f  Anteil 2.Diff>50: %.5f" % (t, d1.mean(), d2.mean(), (d2 > 50).mean()), flush=True); d2 = d2 if 'D1' not in os.environ else d1
    a = Image.fromarray(fr[1].astype(np.uint8)).resize((960, 540)); b = Image.fromarray(np.clip(d2 * 3, 0, 255).astype(np.uint8)).resize((960, 540), Image.BOX).convert("RGB")
    row = Image.new("RGB", (1920, 540)); row.paste(a, (0, 0)); row.paste(b, (960, 0)); rows.append(row)
sh = Image.new("RGB", (1920, 540 * len(rows)))
for i, r in enumerate(rows): sh.paste(r, (0, 540 * i))
sh.save(out)
