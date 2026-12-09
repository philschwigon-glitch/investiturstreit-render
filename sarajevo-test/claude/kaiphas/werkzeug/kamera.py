"""Kamerapruefung ohne Rendern (Rueckmeldung 33, Regieplan 4, Q4 und Q5). Aufruf aus dem Projektordner: python3 werkzeug/kamera.py [VIDEO]
1. Wandabstand: kleinster Abstand des Kamera-Auges zu jeder Flaeche der Szene (alle Netze samt Exemplaren, ohne Menschen), je Bild.
   Grenze MIND (Vorgabe 1,5 m). Ausgabe: jede Strecke darunter mit Zeit, kleinstem Abstand und Ort.
2. Ruck: Beschleunigung (m/s2) und Ruck (m/s3) der Bahn je Bild, dazu Tempospruenge von Bild zu Bild; Grenzen ACC (12 m/s2), RUCK (60 m/s3).
   Schnitte, Kammer, Karte und die Mitte der Ueberblendungen zaehlen nicht.
   Dazu (REGIE-0000-0127): Tempo hoechstens 25 m/s unter 30 m Hoehe und 45 m/s darueber; Drehrate des Blicks hoechstens 15 Grad/s
   (aus der Blickrichtung je Bild). Ueberblendungen sind ganz ausgenommen (dort mischen zwei Einstellungen), ebenso Schnitte, Kammer, Karte.
   WAND=0 laesst die (langsame) Abstandspruefung aus.
3. Naehte: mit VIDEO die Bildzahl gegen DUR x 30 und doppelte Bilder (Nachbarbilder gleich) an den Stuecknaehten (TEILE, Vorgabe 24).
Ende mit BESTANDEN oder NICHT BESTANDEN (Rueckgabewert 1)."""
import sys, os, subprocess; sys.path.insert(0, 'code'); video = sys.argv[1] if len(sys.argv) > 1 else None; sys.argv = ['x']
import numpy as np, math, drei
from scipy.spatial import cKDTree
MIND, ACC, RUCK = float(os.environ.get("MIND", 1.5)), float(os.environ.get("ACC", 12)), float(os.environ.get("RUCK", 60)); netze = []; alt = drei.Renderer.mesh
def mesh(self, geo, instances=None, platz=None):
    d = geo.data() if isinstance(geo, drei.Geo) else np.asarray(geo, np.float32); P = np.asarray(d, np.float32).reshape(-1, 10)[:, :3].reshape(-1, 3, 3)
    if len(P) and not platz:
        if instances is None: netze.append(P)
        elif len(instances):
            g = P.reshape(-1, 3); gr = g.max(0) - g.min(0)
            if not (gr[2] < 2.4 and max(gr[0], gr[1]) < 1.6):                      # Menschen und Kleinteile sind keine Waende
                I = self._inst8(instances)
                for x, y, z_, s, *_r in I[:, :8].tolist():
                    w = _r[3]; c, s_ = math.cos(w), math.sin(w); Q = P.copy(); Q[..., 0] = c * P[..., 0] - s_ * P[..., 1]; Q[..., 1] = s_ * P[..., 0] + c * P[..., 1]; netze.append(Q * s + np.array([x, y, z_], np.float32))
    return alt(self, geo, instances, platz)
drei.Renderer.mesh = mesh
import c00_hof as C
z = C.Szene.nur_kamera(); z._zuege(); netze.append(np.asarray(C.torhaus(float(C.stadt2.strasse_ort(np.array(1.0))[2])).data(), np.float32).reshape(-1, 10)[:, :3].reshape(-1, 3, 3))
ts = np.arange(0, z.DUR, 1 / 30); schnitt = list(C.WECHSEL) + [0.5 * (a[1] + b[0]) for a, b in zip(z._zg, z._zg[1:]) if b[0] < a[1]]
ok = np.array([not (z.in_kammer(t) or z.karte(t)) for t in ts]); CS = [z.cam(t) for t in ts]; E = np.array([c.eye for c in CS], float); T = np.concatenate(netze).astype(np.float64)
blenden = [(b[0], a[1]) for a, b in zip(z._zg, z._zg[1:]) if b[0] < a[1]]
# --- 1 Wandabstand
tree = cKDTree(E[ok]); ce = T.mean(1); r = np.linalg.norm(T - ce[:, None], axis=2).max(1); dn, _ = tree.query(ce); T = T[dn < r + 4.0]
def abstand(p, T):
    a, b, c = T[:, 0], T[:, 1], T[:, 2]; ab, ac, ap = b - a, c - a, p - a; d1 = (ab * ap).sum(1); d2 = (ac * ap).sum(1); bp = p - b; d3 = (ab * bp).sum(1); d4 = (ac * bp).sum(1); cp = p - c; d5 = (ab * cp).sum(1); d6 = (ac * cp).sum(1)
    vc = d1 * d4 - d3 * d2; vb = d5 * d2 - d1 * d6; va = d3 * d6 - d5 * d4; den = np.where(np.abs(va + vb + vc) < 1e-30, 1.0, va + vb + vc); v = vb / den; w = vc / den; q = a + ab * v[:, None] + ac * w[:, None]
    def setze(m, pt): q[m] = pt[m]
    with np.errstate(divide='ignore', invalid='ignore'):
        setze((va <= 0) & (d4 - d3 >= 0) & (d5 - d6 >= 0), b + (c - b) * np.nan_to_num((d4 - d3) / ((d4 - d3) + (d5 - d6)))[:, None])
        setze((vb <= 0) & (d2 >= 0) & (d6 <= 0), a + ac * np.nan_to_num(d2 / (d2 - d6))[:, None]); setze((vc <= 0) & (d1 >= 0) & (d3 <= 0), a + ab * np.nan_to_num(d1 / (d1 - d3))[:, None])
    setze((d6 >= 0) & (d5 <= d6), c); setze((d3 >= 0) & (d4 <= d3), b); setze((d1 <= 0) & (d2 <= 0), a)
    d = np.linalg.norm(q - p, axis=1); k = int(d.argmin()); return float(d[k]), q[k]
ct = cKDTree(T.mean(1)); rt = np.linalg.norm(T - T.mean(1)[:, None], axis=2).max(1); rmax = float(rt.max()); A = np.full(len(ts), 99.0); Q = np.zeros((len(ts), 3))
for i, t in enumerate(ts):
    if not ok[i] or os.environ.get("WAND", "1") == "0": continue
    idx = ct.query_ball_point(E[i], 4.0 + rmax); idx = [j for j in idx if np.linalg.norm(T[j].mean(0) - E[i]) < 4.0 + rt[j]]
    if idx: A[i], Q[i] = abstand(E[i], T[idx])
print(f"1 Wandabstand: {len(T)} Dreiecke nahe der Bahn, kleinster Abstand {A.min():.2f} m bei {ts[A.argmin()]:.2f} s"); f1 = 0; i = 0
while i < len(ts):
    if A[i] < MIND:
        j = i
        while j + 1 < len(ts) and A[j + 1] < MIND: j += 1
        k = i + int(A[i:j + 1].argmin()); print(f"  unter {MIND:g} m: {ts[i]:.2f}-{ts[j]:.2f} s, kleinster {A[k]:.2f} m bei {ts[k]:.2f} s, Auge {np.round(E[k], 1).tolist()}, Flaeche {np.round(Q[k], 1).tolist()}"); f1 += 1; i = j
    i += 1
# --- 2 Ruck
g = ok.copy()
for sn in schnitt: g &= ~((ts > sn - 0.11) & (ts < sn + 0.11))
for b0, b1 in blenden: g &= ~((ts > b0 - 0.05) & (ts < b1 + 0.05))
g &= np.concatenate([[True], ok[:-1]]) & np.concatenate([ok[1:], [True]])
V = np.diff(E, axis=0) * 30; v = np.linalg.norm(V, axis=1); a = np.linalg.norm(np.diff(V, axis=0), axis=1) * 30; jk = np.linalg.norm(np.diff(V, n=2, axis=0), axis=1) * 900
ga = g[:-2] & g[1:-1] & g[2:]; gj = g[:-3] & g[1:-2] & g[2:-1] & g[3:]; a = np.where(ga, a, 0); jk = np.where(gj, jk, 0)
print(f"2 Ruck: groesste Beschleunigung {a.max():.1f} m/s2 bei {ts[a.argmax()]:.2f} s, groesster Ruck {jk.max():.0f} m/s3 bei {ts[jk.argmax()]:.2f} s"); f2 = 0
for nm, x, gz in (("Beschleunigung", a, ACC), ("Ruck", jk, RUCK)):
    i = 0
    while i < len(x):
        if x[i] > gz:
            j = i
            while j + 1 < len(x) and (x[j + 1:j + 8] > gz).any(): j += 1
            print(f"  {nm} ueber {gz:g}: {ts[i]:.2f}-{ts[j]:.2f} s, groesster Wert {x[i:j + 1].max():.0f}"); f2 += 1; i = j
        i += 1
D = np.array([np.asarray(c.target, float) - np.asarray(c.eye, float) for c in CS]); D /= np.linalg.norm(D, axis=1)[:, None]
gv = g[:-1] & g[1:]; vv = np.where(gv, v, 0); wr = np.where(gv, np.degrees(np.arccos(np.clip((D[1:] * D[:-1]).sum(1), -1, 1))) * 30, 0)
hoehe = np.array([E[i, 2] - max(0.0, float(C.B.hoehe(np.array([E[i, 0]]), np.array([E[i, 1]]))[0])) if abs(E[i, 0]) > 165 or abs(E[i, 1]) > 255 else E[i, 2] for i in range(len(ts) - 1)])
zuviel = vv > np.where(hoehe < 30.0, 25.0, 45.0) + 0.05
print(f"  Tempo: groesstes {vv.max():.1f} m/s bei {ts[vv.argmax()]:.2f} s; ueber der Grenze (25 unter 30 m Hoehe, sonst 45): {int(zuviel.sum())} Bilder" + (f", z. B. {ts[zuviel.argmax()]:.2f} s mit {vv[zuviel.argmax()]:.1f} m/s in {hoehe[zuviel.argmax()]:.0f} m" if zuviel.any() else ""))
print(f"  Drehrate: groesste {wr.max():.1f} Grad/s bei {ts[wr.argmax()]:.2f} s; ueber 15 Grad/s: {int((wr > 15.05).sum())} Bilder"); f2 += int(zuviel.any()) + int((wr > 15.05).any())
# --- 3 Naehte
f3 = 0
if video:
    b = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", video, "-vf", "scale=160:90", "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True).stdout; F = np.frombuffer(b, np.uint8).reshape(-1, 90, 160).astype(np.float32)
    soll = int(round(z.DUR * 30)); dd = np.abs(np.diff(F, axis=0)).mean((1, 2)); N = int(os.environ.get("TEILE", 24)); s = math.ceil(soll / N); naht = [k * s for k in range(1, N) if k * s < len(F)]
    dop = [i for i in range(len(dd)) if dd[i] < 0.02 and g[min(i, len(g) - 1)] and v[min(i, len(v) - 1)] > 0.5]
    print(f"3 Naehte: {len(F)} Bilder, Soll {soll}; doppelte Bilder bei Kamerabewegung: {len(dop)} {[round(i / 30, 2) for i in dop[:12]]}")
    for n_ in naht:
        if not g[max(0, n_ - 4):n_ + 4].all(): continue                 # stehende Karte, Kammer, Dunkel am Ortswechsel: dort sagt der Bildabstand nichts
        m = np.median(dd[max(0, n_ - 6):n_ + 5])
        if dd[n_ - 1] < 0.3 * m or dd[n_ - 1] > 3.0 * m: print(f"  Naht {n_ / 30:.2f} s: Bildabstand {dd[n_ - 1]:.2f} gegen {m:.2f} ringsum"); f3 += 1
    f3 += (len(F) != soll) + len(dop)
gut = not (f1 or f2 or f3); print("BESTANDEN" if gut else f"NICHT BESTANDEN (Wandabstand {f1}, Ruck {f2}, Naehte {f3})"); sys.exit(0 if gut else 1)
