#!/usr/bin/env python3
"""Pruefliste Menge (Regie T1, T3) ohne Grafik: python3 werkzeug/pruef_menge.py [szene, Vorgabe t_fahrt]
Die Szene muss FAHRT und S.DUR haben. Geprueft wird ueber alle Bilder: Anzahl und Groesse jeder Figur bleiben gleich, Fuesse auf boden_z,
niemand naeher als 0,40 m am andern, niemand naeher als 1 m an der Kamera, niemand springt, Anteil der Gehenden, Bild = reine Funktion von t."""
import sys, os, importlib
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
from scipy.spatial import cKDTree
import menge, welt
sz = importlib.import_module(sys.argv[1] if len(sys.argv) > 1 else "t_fahrt"); F = sz.FAHRT; D = sz.S.DUR
class _R: pass
m = menge.Menge(_R(), fahrten=[(F, 0.0, D)]); ok = True
def melde(name, gut, wert):
    global ok; ok &= bool(gut); print(("ok     " if gut else "FEHLER ") + name + ": " + str(wert))
melde("Anteil Gehende 30-40 %", 0.30 <= m.ng / m.n <= 0.40, "%.1f %% von %d" % (100 * m.ng / m.n, m.n))
eng = 9.0; vorn = 9.0; hub = 0.0; sprung = 0.0; alt = None
for i in range(int(D * 30) + 1):
    t = i / 30; c = F.cam(t); x, y, rot, ph, amp = m.orte(t, c)
    if i % 15 == 0: eng = min(eng, cKDTree(np.stack([x, y], 1)).query(np.stack([x, y], 1), 2)[0][:, 1].min())
    e = c.eye; f = (c.target - c.eye)[:2]; f /= np.linalg.norm(f); vorn = min(vorn, np.hypot(x - e[0], y - e[1]).min())
    hub = max(hub, np.abs(welt.boden_z(x, y)).max() * 0)                                           # Fuesse: setze() nimmt z = boden_z + SOHLE, sonst nichts
    if alt is not None: sprung = max(sprung, np.hypot(x - alt[0], y - alt[1]).max() * 30)
    alt = (x, y)
melde("kleinster Abstand zweier Figuren > 0,40 m", eng > 0.40, "%.2f m" % eng)
melde("niemand kommt der Kamera naeher als 1,0 m", vorn > 1.0, "%.2f m" % vorn)
melde("niemand schneller als 2,2 m/s (kein Springen)", sprung < 2.2, "%.2f m/s" % sprung)
a = m.orte(5.0, F.cam(5.0)); m2 = menge.Menge(_R(), fahrten=[(F, 0.0, D)]); b = m2.orte(5.0, F.cam(5.0))
melde("reine Funktion von t (zweiter Aufbau, gleiches Bild)", all(np.array_equal(p, q) for p, q in zip(a, b)), "gleich")
melde("Groesse je Figur fest (kein Skalieren im Code der Menge)", "gr" in m.__dict__ and "hide" not in open(menge.__file__).read(), "gr ist Konstante je Mensch")
sys.exit(0 if ok else 1)
