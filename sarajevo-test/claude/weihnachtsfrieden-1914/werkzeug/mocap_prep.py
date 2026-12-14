"""Echte Bewegungsaufnahmen (CMU Graphics Lab Motion Capture Database, BVH-Fassung von B. Hahne) fuer unsere Figuren aufbereiten.

Quelle: mocap.cs.cmu.edu – "This data is free for use in research and commercial projects" (READMEFIRST.txt der BVH-Fassung).
Aufruf:  python3 werkzeug/mocap_prep.py ROHORDNER   ->  data/mocap.npz
Je Aufnahme wird gespeichert (Figurachsen: x vorn, y links, z oben; Laengen in Beinlaengen-Einheit: Oberschenkel + Unterschenkel = 1):
  Zyklus (art "z"): ein Doppelschritt, auf N Phasen abgetastet, Anfang und Ende geschlossen, Vorwaertsweg herausgerechnet (steht in "weg").
  Ablauf (art "a"): die ganze Aufnahme mit 30 Bildern je Sekunde, Weg bleibt drin.
ANNAHMEN: Rumpf starr (Brustdrehung der Aufnahme), Becken nur fuer die Lage der Hueftgelenke; Finger und Zehengelenke entfallen.
"""
import sys, os, math, numpy as np
from scipy.spatial.transform import Rotation as Rot, Slerp

GEL = ["Hips", "LeftUpLeg", "LeftLeg", "LeftFoot", "LeftToeBase", "RightUpLeg", "RightLeg", "RightFoot", "RightToeBase", "Spine1", "Head",
       "LeftArm", "LeftForeArm", "LeftHand", "RightArm", "RightForeArm", "RightHand"]
C = np.array([[0, 0, 1.0], [1.0, 0, 0], [0, 1.0, 0]])                       # BVH (x links, y oben, z vorn) -> Figur (x vorn, y links, z oben)

def lies(pfad):
    z = open(pfad).read().split("\n"); namen = []; eltern = []; off = []; kan = []; stapel = []; i = 0; ende = False
    while not z[i].startswith("MOTION"):
        w = z[i].split(); i += 1
        if not w: continue
        if w[0] in ("ROOT", "JOINT"): namen.append(w[1]); eltern.append(stapel[-1] if stapel else -1); kan.append([]); off.append(None); neu = len(namen) - 1; ende = False
        elif w[0] == "End": ende = True; neu = None
        elif w[0] == "{": stapel.append(neu if neu is not None else stapel[-1]) if not ende else stapel.append(stapel[-1])
        elif w[0] == "}": stapel.pop(); ende = False
        elif w[0] == "OFFSET" and not ende: off[stapel[-1]] = np.array(w[1:4], float)
        elif w[0] == "CHANNELS" and not ende: kan[stapel[-1]] = w[2:]
    n = int(z[i + 1].split()[1]); dt = float(z[i + 2].split()[2]); D = np.array([l.split() for l in z[i + 3:i + 3 + n] if l.strip()], float)
    return namen, eltern, off, kan, D, dt

def welt(pfad):
    """Weltlage (n, G, 3) und Weltdrehung (n, G, 3, 3) der Gelenke GEL in Figurachsen, dazu Bildzeit und Ruhe-Versatz Knoechel->Zehe."""
    namen, eltern, off, kan, D, dt = lies(pfad); n = len(D); P = [None] * len(namen); R = [None] * len(namen); c = 0
    for j in range(len(namen)):
        pos = np.tile(off[j], (n, 1)); r = Rot.identity(n)
        ach = ""; win = []
        for k in kan[j]:
            if k.endswith("position"): pos = pos.copy() if j else np.zeros((n, 3)); pos[:, "XYZ".index(k[0])] = D[:, c] + (0 if j == 0 else off[j]["XYZ".index(k[0])])
            else: ach += k[0]; win.append(D[:, c])
            c += 1
        if ach: r = Rot.from_euler(ach.upper(), np.stack(win, 1), degrees=True)       # Grossbuchstaben = mitdrehende Achsen in der Reihenfolge der Kanaele
        if eltern[j] < 0: P[j] = pos; R[j] = r
        else: P[j] = P[eltern[j]] + R[eltern[j]].apply(pos); R[j] = R[eltern[j]] * r
    ix = [namen.index(g) for g in GEL]; Pw = np.stack([P[i] for i in ix], 1) @ C.T; Rw = np.stack([C @ R[i].as_matrix() @ C.T for i in ix], 1)
    zeh = C @ off[namen.index("LeftToeBase")]
    return Pw, Rw, dt, zeh

def drehz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def fass(P, R, zeh):
    """Aus Weltlagen die gespeicherten Groessen machen. Wurzel = Mitte der Hueftgelenke."""
    g = {n: i for i, n in enumerate(GEL)}; bein = np.linalg.norm(P[:, g["LeftLeg"]] - P[:, g["LeftUpLeg"]], axis=1).mean() + np.linalg.norm(P[:, g["LeftFoot"]] - P[:, g["LeftLeg"]], axis=1).mean()
    wur = (P[:, g["LeftUpLeg"]] + P[:, g["RightUpLeg"]]) / 2
    d = dict(wur=wur / bein, becken=R[:, g["Hips"]], brust=R[:, g["Spine1"]], kopf=R[:, g["Head"]])
    for s_, k in (("L", "Left"), ("R", "Right")):
        d["knie" + s_] = P[:, g[k + "Leg"]] / bein; d["fuss" + s_] = P[:, g[k + "Foot"]] / bein; d["zeh" + s_] = P[:, g[k + "ToeBase"]] / bein
        d["ob" + s_] = P[:, g[k + "ForeArm"]] - P[:, g[k + "Arm"]]; d["un" + s_] = P[:, g[k + "Hand"]] - P[:, g[k + "ForeArm"]]
    return d, bein, math.atan2(-zeh[2], math.hypot(zeh[0], zeh[1]))

def richt(P, R, a, b):
    """Um die Hochachse drehen, sodass der Weg von Bild a nach b nach +x zeigt; Ursprung = Wurzel am Boden bei a."""
    w = (P[:, 1] + P[:, 5]) / 2; v = w[b] - w[a]; M = drehz(-math.atan2(v[1], v[0])); o = np.array([w[a][0], w[a][1], 0.0])
    return (P - o) @ M.T, M @ R

def zyklus(pfad, N=48, welcher=None, name=""):
    P, R, dt, zeh = welt(pfad); n = len(P); P, R = richt(P, R, 0, n - 1); w = (P[:, 1] + P[:, 5]) / 2; k = max(3, int(0.05 / dt)); roll = 0
    for fuss in (3, 7):                                                                 # Aufsetzen = Fuss am weitesten vor der Huefte; erst links, sonst rechts (dann um einen halben Zyklus verschieben)
        gl = np.convolve(P[:, fuss, 0] - w[:, 0], np.ones(k) / k, "same"); mx = [i for i in range(k, n - k) if gl[i] >= gl[i - k:i + k + 1].max() - 1e-12 and gl[i] > np.percentile(gl, 70)]
        mx = [m for i, m in enumerate(mx) if i == 0 or m - mx[i - 1] > 0.2 / dt]
        if len(mx) >= 2: roll = 0 if fuss == 3 else N // 2; break
    if len(mx) < 2: raise SystemExit(f"{pfad}: kein ganzer Doppelschritt gefunden ({mx})")
    i = (len(mx) - 2) // 2 if welcher is None else welcher; a, b = mx[i], mx[i + 1]; P, R = richt(P, R, a, b); d, bein, zr = fass(P, R, zeh)
    t = np.linspace(a, b, N + 1); u = np.linspace(0, 1, N + 1); weg = float(d["wur"][b][0] - d["wur"][a][0]); aus = {}
    for key, v in d.items():
        if v.ndim == 2:
            q = np.stack([np.interp(t, np.arange(n), v[:, c_]) for c_ in range(3)], 1)
            if key == "wur" or key[:4] in ("knie", "fuss") or key[:3] == "zeh": q[:, 0] -= weg * u                      # auf der Stelle
            q -= np.outer(u, q[-1] - q[0]); aus[key] = q[:-1]
        else:
            r = Slerp(np.arange(n), Rot.from_matrix(v))(t); dq = (r[-1].inv() * r[0]).as_rotvec(); aus[key] = np.stack([(r[i_] * Rot.from_rotvec(dq * u[i_])).as_matrix() for i_ in range(N)])
    amin = min(aus["fussL"][:, 2].min(), aus["fussR"][:, 2].min())
    if roll: aus = {k_: np.roll(v_, roll, 0) for k_, v_ in aus.items()}
    print(f"{name:10s} Zyklus Bilder {a}-{b}  Dauer {(b - a) * dt:.2f} s  Weg {weg:.2f} Beinlaengen (= {weg * 0.84:.2f} m bei 1,75 m)  Tempo {weg * 0.84 / ((b - a) * dt):.2f} m/s")
    return dict(aus, weg=weg, dauer=(b - a) * dt, amin=amin, zr=zr, art="z")

def ablauf(pfad, a=0, b=None, name=""):
    P, R, dt, zeh = welt(pfad); b = len(P) - 1 if b is None else b; P, R = richt(P[a:b + 1], R[a:b + 1], 0, min(b - a, int(1.0 / dt))); d, bein, zr = fass(P, R, zeh); n = len(P)
    t = np.arange(0, n - 1, (1 / 30.0) / dt); aus = {}
    for key, v in d.items():
        aus[key] = np.stack([np.interp(t, np.arange(n), v[:, c_]) for c_ in range(3)], 1) if v.ndim == 2 else Slerp(np.arange(n), Rot.from_matrix(v))(t).as_matrix()
    amin = float(np.percentile(np.minimum(aus["fussL"][:, 2], aus["fussR"][:, 2])[:30], 20))
    print(f"{name:10s} Ablauf {len(t)} Bilder = {len(t) / 30:.1f} s")
    return dict(aus, dauer=len(t) / 30.0, amin=amin, zr=zr, art="a")

ZYKLEN = dict(gehen="07_02", gehen2="08_01", gehen3="35_01", langsam="07_04", zuegig="07_12", joggen="16_35", rennen="09_01", marsch="20_06")
ABLAEUFE = dict(sturz=("90_16", 0, None), stehen=("77_02", 0, None))                # stehen: 7,8 s ruhiges Stehen; fuer Dauerlauf vor und zurueck abspielen (mocap.steh)

if __name__ == "__main__":
    roh = sys.argv[1]; out = {}
    for nm, f in ZYKLEN.items():
        for k, v in zyklus(os.path.join(roh, f + ".bvh"), name=nm).items(): out[nm + "." + k] = v
    for nm, (f, a, b) in ABLAEUFE.items():
        for k, v in ablauf(os.path.join(roh, f + ".bvh"), a, b, name=nm).items(): out[nm + "." + k] = v
    ziel = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "mocap.npz"); np.savez_compressed(ziel, **{k: (np.asarray(v, np.float32) if not isinstance(v, str) else v) for k, v in out.items()})
    print("geschrieben", ziel, os.path.getsize(ziel) // 1024, "kB")
