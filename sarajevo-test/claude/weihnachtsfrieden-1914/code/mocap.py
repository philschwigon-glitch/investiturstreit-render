"""Echte Bewegungsaufnahmen auf unsere Figur legen (Daten: data/mocap.npz aus werkzeug/mocap_prep.py; Quelle CMU Graphics Lab Motion Capture
Database, frei fuer Forschung und kommerzielle Nutzung). pose(name, u, s) liefert fuer innen.figur(pose=...) alles in Figurkoordinaten:
Wurzel, Hueftgelenke, Knoechelziele, Kniepol, Fussneigung, Rumpfmatrix, Armrichtungen, Kopfdrehung.
Zyklen (gehen, langsam, zuegig, joggen, rennen, marsch): u = Phase 0..1 (ein Doppelschritt), auf der Stelle; Weg je Zyklus = weg(name, s).
Ablaeufe (sturz): u = Sekunden seit Beginn; die Figur bewegt sich in ihrem eigenen Ursprung fort.
ANNAHMEN: Rumpf starr (folgt der Brust der Aufnahme), Schrittlaenge wird auf den verlangten Weg gestreckt (wenige Prozent), keine Finger."""
import os, math, numpy as np
import drei

_D = None; BEIN = 0.84
def _dat():
    global _D
    if _D is None:
        z = np.load(os.path.join(drei.ROOT, "data", "mocap.npz")); _D = {}
        for k in z.files: n, f = k.split(".", 1); _D.setdefault(n, {})[f] = z[k] if z[k].ndim else z[k].item()
    return _D

def namen(): return sorted(_dat())
def dauer(name): return float(_dat()[name]["dauer"])
def weg(name, s=1.0): return float(_dat()[name]["weg"]) * BEIN * s

def _m(v, u, n, zyk):
    """Wert zwischen den Stuetzstellen (linear; Drehmatrizen danach wieder rechtwinklig machen)."""
    x = u * n; i = int(math.floor(x)); f = x - i
    if zyk: a, b = v[i % n], v[(i + 1) % n]
    else: i = min(max(i, 0), n - 1); a, b = v[i], v[min(i + 1, n - 1)]
    q = a * (1 - f) + b * f
    if q.ndim == 2: U, _, Vt = np.linalg.svd(q); q = U @ Vt
    return q.astype(float)

def pose(name, u, s=1.0, weg=None):
    d = _dat()[name]; zyk = d["art"] == "z"; n = len(d["wur"]); u = (u % 1.0) if zyk else u * 30.0 / n; k = BEIN * s; g = lambda key: _m(d[key], u, n, zyk)
    fx = 1.0 if weg is None or not zyk else weg / (float(d["weg"]) * k); am = float(d["amin"]); boden = lambda p: np.array([p[0] * k, p[1] * k, 0.07 * s + (p[2] - am) * k])
    w_m = g("wur"); w = boden(w_m); Rb = g("becken"); Rt = g("brust"); P = dict(wur=w, huefte=[], fuss=[], pol=[], pitch=[], ob=[], un=[])
    for sd, key in ((1, "L"), (-1, "R")):
        hp = w + Rb @ np.array([0.0, sd * 0.10 * s, 0.0]); fu_m = g("fuss" + key); fu = boden(fu_m); fu[0] = w[0] + (fu_m[0] - w_m[0]) * k * fx; kn = boden(g("knie" + key)); ze = g("zeh" + key) - fu_m
        P["huefte"].append(hp); P["fuss"].append(fu); P["pol"].append(kn - (hp + fu) / 2 + np.array([0.02, 0, 0])); P["pitch"].append(math.atan2(-ze[2], math.hypot(ze[0], ze[1])) - float(d["zr"]))
        for a_ in ("ob", "un"): v = g(a_ + key); P[a_].append(v / max(np.linalg.norm(v), 1e-9))
    T = np.eye(4); T[:3, :3] = Rt; T[:3, 3] = w; P["T"] = T; K = np.eye(4); K[:3, :3] = Rt.T @ g("kopf"); P["kopf"] = K
    return P
