"""Modelle: Ballon (Flickenhuelle), Plattform mit Gasflaschen und Brenner, Figuren, Vergleichshaus.
Masse aus der Aufnahme: Huelle 25 m hoch, 4000 m3. Plattform 1,4 x 1,4 m und Durchmesser 20 m: aus der Literatur,
noch im Faktencheck. Farben, Figuren, Kleidung, Aufteilung der Bahnen: angenommen."""
import math
import numpy as np
from drei import Geo

ENV_H, ENV_R, MOUTH_R, MOUTH_Z = 25.0, 10.0, 1.6, 3.4      # Huellenhoehe, groesster Radius, Oeffnung, Hoehe der Oeffnung ueber Grund
PLATE = 1.4

PALETTE = np.array([[0.74, 0.20, 0.17], [0.86, 0.60, 0.16], [0.16, 0.36, 0.62], [0.82, 0.80, 0.72], [0.20, 0.50, 0.36],
                    [0.55, 0.23, 0.42], [0.88, 0.42, 0.22], [0.30, 0.58, 0.68], [0.60, 0.52, 0.36], [0.90, 0.78, 0.30],
                    [0.42, 0.20, 0.16], [0.70, 0.72, 0.78]])

def profile(n=34, fill=1.0):
    """Umriss der Huelle: Kugelkappe oben, tangentialer Kegel zur Oeffnung. (radius, z) von unten nach oben."""
    zc = MOUTH_Z + ENV_H - ENV_R                          # Kugelmitte
    d = zc - MOUTH_Z
    # Tangentenpunkt des Kegels von der Oeffnung an die Kugel
    best = None
    for a in np.linspace(0.05, math.pi / 2, 400):         # Winkel unter dem Aequator
        px, pz = ENV_R * math.cos(a), zc - ENV_R * math.sin(a)
        tx, tz = math.sin(a), math.cos(a)                # Tangente (nach unten innen): (-tx, -tz)
        k = (pz - MOUTH_Z) / tz; rx = px - tx * k
        if best is None or abs(rx - MOUTH_R) < best[0]: best = (abs(rx - MOUTH_R), a)
    a0 = best[1]; pts = []
    for u in np.linspace(0, 1, n // 3, endpoint=False):
        px, pz = ENV_R * math.cos(a0), zc - ENV_R * math.sin(a0)
        pts.append((MOUTH_R + (px - MOUTH_R) * u, MOUTH_Z + (pz - MOUTH_Z) * u))
    for a in np.linspace(-a0, math.pi / 2, n - n // 3):
        pts.append((max(0.02, ENV_R * math.cos(a)), zc + ENV_R * math.sin(a)))
    return np.array(pts)

def envelope(seed=7, gores=44):
    """Huelle aus senkrechten Bahnen; je Bahn wechselt die Farbe in Abschnitten (Flickwerk). Jeder Abschnitt gehoert
    zu einer von drei Stoffgruppen (0 Schirmstoff, 1 Zeltstoff, 2 Bettlaken; Zuordnung angenommen).
    Gibt drei Netze (je Gruppe) und die Farben zurueck."""
    prof = profile(); rings = len(prof) - 1
    rng = np.random.default_rng(seed)
    col = np.zeros((rings, gores, 3), np.float32); grp = np.zeros((rings, gores), int)
    for g in range(gores):
        r = 0
        while r < rings:
            ln = int(rng.integers(5, rings)) if rng.uniform() < 0.7 else int(rng.integers(2, 6))
            k = int(rng.integers(len(PALETTE)))
            col[r:r + ln, g] = PALETTE[k] * rng.uniform(0.85, 1.08); grp[r:r + ln, g] = (0, 1, 0, 2, 1, 0, 1, 0, 1, 2, 1, 2)[k]; r += ln
    col *= (0.93 + 0.07 * (np.arange(gores) % 2))[None, :, None]
    emi = np.repeat((np.clip(1.25 - (prof[:-1, 1] - MOUTH_Z) / ENV_H, 0.25, 1.0))[:, None], gores, 1)
    full = Geo().revolve(prof, gores, col, emi); d = full.data()
    n = rings * gores; quad_grp = grp.reshape(-1)                      # Dreiecke: erst n, dann nochmal n (je Viereck zwei)
    tri_grp = np.concatenate([quad_grp, quad_grp]); out = []
    for k in range(3):
        out.append(d[np.repeat(tri_grp == k, 3)])
    return out, col

def panel_centers(prof=None, gores=44):
    prof = profile() if prof is None else prof
    a = (np.arange(gores) + 0.5) / gores * 2 * math.pi
    r = (prof[:-1, 0] + prof[1:, 0]) / 2; z = (prof[:-1, 1] + prof[1:, 1]) / 2
    return np.stack([r[:, None] * np.cos(a)[None], r[:, None] * np.sin(a)[None], np.repeat(z[:, None], gores, 1)], -1)

def platform():
    """Stahlplatte, vier Eckpfosten, Gasflaschen in der Mitte, Brennerrohr. Die Waescheleine kommt als Linie."""
    g = Geo(); h = PLATE / 2; steel = (0.42, 0.45, 0.50)
    g.box((-h, -h, 0.10), (h, h, 0.16), steel)
    for sx in (-1, 1):
        for sy in (-1, 1):
            g.box((sx * h - 0.03, sy * h - 0.03, 0.16), (sx * h + 0.03, sy * h + 0.03, 1.12), (0.34, 0.36, 0.40))
            g.box((sx * h - 0.05, sy * h - 0.05, 0.0), (sx * h + 0.05, sy * h + 0.05, 0.10), (0.25, 0.26, 0.30))
    for bx, by in ((-0.17, -0.17), (0.17, -0.17), (-0.17, 0.17), (0.17, 0.17)):
        g.revolve([(0.14, 0.16), (0.15, 0.24), (0.15, 0.95), (0.11, 1.08), (0.05, 1.12), (0.05, 1.20)], 10, (0.62, 0.30, 0.22), center=(bx, by, 0), cap=True)
    g.revolve([(0.11, 1.20), (0.11, 2.05), (0.15, 2.15), (0.15, 2.30)], 10, (0.26, 0.27, 0.30), center=(0, 0, 0))
    return g

def rails():
    """Waescheleine als Gelaender: zwei Umlaeufe AUSSEN um die vier Eckpfosten (3 cm vor der Pfostenmitte), zwischen den Pfosten
    haengt sie 1,5 cm durch. Alle Menschen stehen innerhalb (siehe gruppe()). Hoehen angenommen."""
    h = PLATE / 2 + 0.03; out = []; C = [(-h, -h), (h, -h), (h, h), (-h, h), (-h, -h)]
    for z in (0.62, 1.08):
        P = []
        for (x0, y0), (x1, y1) in zip(C[:-1], C[1:]):
            for u in np.linspace(0, 1, 9)[:-1]: P.append((x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, z - 0.015 * math.sin(math.pi * u)))
        P.append(P[0]); out.append(np.array(P, np.float32))
    return out

def ropes():
    """Vier Seile von den Eckpfosten zum Rand der Oeffnung."""
    h = PLATE / 2; out = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            a = math.atan2(sy, sx)
            out.append(np.array([[sx * h, sy * h, 1.12], [MOUTH_R * math.cos(a), MOUTH_R * math.sin(a), MOUTH_Z]], np.float32))
    return out

# Acht Menschen (einfache Figuren fuer Plan und Fernsicht): (x, y, Groesse, Jacke, Hose, Haar, Rock?). Stellung, Kleidung angenommen.
# Alle stehen INNERHALB der Leine (Plattenrand 0,70 m): Erwachsene in den Ecken, Kinder an den Seitenmitten bei den Gasflaschen.
PEOPLE = [
    (-0.43, -0.43, 1.80, (0.22, 0.29, 0.42), (0.14, 0.15, 0.20), (0.16, 0.13, 0.11), 0),   # Vater
    (0.43, 0.43, 1.76, (0.36, 0.29, 0.22), (0.16, 0.15, 0.15), (0.12, 0.10, 0.09), 0),     # Vater
    (-0.43, 0.43, 1.66, (0.50, 0.24, 0.26), (0.20, 0.17, 0.20), (0.34, 0.22, 0.12), 1),    # Mutter (traegt das Kleinkind)
    (0.43, -0.43, 1.64, (0.26, 0.40, 0.38), (0.18, 0.18, 0.22), (0.20, 0.14, 0.10), 1),    # Mutter
    (0.02, -0.50, 1.70, (0.30, 0.36, 0.24), (0.15, 0.16, 0.20), (0.18, 0.14, 0.10), 0),    # 15 Jahre
    (-0.50, 0.02, 1.46, (0.62, 0.46, 0.20), (0.16, 0.18, 0.24), (0.22, 0.16, 0.10), 0),    # 11 Jahre
    (0.50, 0.03, 1.10, (0.30, 0.44, 0.64), (0.18, 0.18, 0.22), (0.34, 0.25, 0.14), 0),     # 5 Jahre
    (-0.30, 0.30, 0.86, (0.74, 0.34, 0.30), (0.20, 0.20, 0.26), (0.44, 0.32, 0.18), 0),    # 2 Jahre, auf dem Arm
]
SKIN = (0.82, 0.64, 0.52)

def _put(g, sub, x, y, z, ang, sx=1.0):
    """Teilnetz drehen (um z), in x stauchen (flacher Koerper) und versetzen."""
    d = sub.data(); c, s_ = math.cos(ang), math.sin(ang)
    P = d[:, :3].copy(); N = d[:, 3:6].copy()
    P[:, 0] *= sx; N[:, 0] /= sx
    Rm = np.array([[c, -s_, 0], [s_, c, 0], [0, 0, 1]], np.float32)
    P = P @ Rm.T + np.array([x, y, z], np.float32); N = N @ Rm.T
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
    g.p.append(P); g.n.append(N); g.c.append(d[:, 6:9]); g.e.append(d[:, 9])

def person(g, x, y, h, coat, legs, hair, skirt=0, z=0.16, carried=False):
    s = h / 1.75; ang = math.atan2(y, x) + math.pi / 2          # schaut nach aussen
    b = Geo(); S1, S2 = 18, 14; dark = tuple(c * 0.72 for c in coat)
    if carried:
        b.revolve([(0.09 * s, 0.52 * s), (0.15 * s, 0.70 * s), (0.175 * s, 1.00 * s), (0.17 * s, 1.26 * s), (0.12 * s, 1.42 * s), (0.06 * s, 1.49 * s)], S1, coat)
        for side in (-1, 1): b.revolve([(0.05 * s, 0.86 * s), (0.06 * s, 1.34 * s), (0.035 * s, 1.42 * s)], 8, dark, center=(0.05 * s, side * 0.20 * s, 0))
    else:
        for side in (-1, 1):                                     # Beine, Schuhe
            b.revolve([(0.072 * s, 0.05 * s), (0.070 * s, 0.30 * s), (0.082 * s, 0.50 * s), (0.098 * s, 0.88 * s)], 10, legs, center=(0, side * 0.105 * s, 0))
            sh = Geo().revolve([(0.0, 0.0), (0.085 * s, 0.0), (0.09 * s, 0.035 * s), (0.07 * s, 0.075 * s), (0.0, 0.085 * s)], 10, (0.09, 0.08, 0.08))
            d = sh.data(); d[:, 0] *= 1.6; d[:, 0] += 0.04 * s; d[:, 1] += side * 0.105 * s
            b.p.append(d[:, :3]); b.n.append(d[:, 3:6]); b.c.append(d[:, 6:9]); b.e.append(d[:, 9])
        if skirt: b.revolve([(0.25 * s, 0.46 * s), (0.235 * s, 0.60 * s), (0.20 * s, 0.94 * s)], S1, dark)
        # Rumpf mit Schultern, Kragen
        b.revolve([(0.19 * s, 0.80 * s), (0.185 * s, 0.98 * s), (0.20 * s, 1.16 * s), (0.225 * s, 1.34 * s), (0.215 * s, 1.41 * s), (0.15 * s, 1.465 * s), (0.075 * s, 1.50 * s)], S1, coat)
        b.revolve([(0.085 * s, 1.47 * s), (0.092 * s, 1.515 * s), (0.07 * s, 1.535 * s)], 12, dark)
        for side in (-1, 1):                                     # Arme, Haende
            b.revolve([(0.042 * s, 0.84 * s), (0.050 * s, 0.94 * s), (0.058 * s, 1.20 * s), (0.068 * s, 1.37 * s), (0.045 * s, 1.44 * s)], 10, dark, center=(0, side * 0.265 * s, 0))
            b.sphere((0, side * 0.265 * s, 0.80 * s), 0.047 * s, SKIN, seg=8, rings=6)
    # Hals, Kopf (leicht eifoermig), Haar als deutlich groessere Kappe (kein Flimmern durch gleiche Tiefe)
    b.revolve([(0.052 * s, 1.47 * s), (0.050 * s, 1.58 * s)], 10, tuple(c * 0.92 for c in SKIN))
    hr = 0.108 * s + 0.014; hz = 1.665 * s
    th = np.linspace(-math.pi / 2, math.pi / 2, 13)
    b.revolve([(max(1e-4, hr * math.cos(a) * (0.94 + 0.06 * math.sin(a))), hr * 1.12 * math.sin(a)) for a in th], S2 + 4, SKIN, center=(0, 0, hz))
    hk = hr + 0.022
    th = np.linspace(0.02 if not skirt else -0.55, math.pi / 2, 9)
    cap = Geo().revolve([(max(1e-4, hk * math.cos(a)), hk * 1.12 * math.sin(a)) for a in th], S2 + 4, hair)
    d = cap.data(); d[:, 0] -= 0.030 * s; d[:, 2] += hz + 0.012
    if skirt:                                                   # langes Haar: vorn offen lassen
        keep = ~((d[:, 0] > 0.035 * s) & (d[:, 2] < hz + 0.05)); tri = keep.reshape(-1, 3).all(1); d = d[np.repeat(tri, 3)]
    b.p.append(d[:, :3]); b.n.append(d[:, 3:6]); b.c.append(d[:, 6:9]); b.e.append(d[:, 9])
    _put(g, b, x, y, z, ang - math.pi / 2, 0.66)

def people(idx=None):
    g = Geo()
    for i, p in enumerate(PEOPLE):
        if idx is not None and i not in idx: continue
        if i == 7: person(g, *p[:6], 0, z=0.16 + 0.62, carried=True)
        else: person(g, *p)
    return g

def head(i):
    x, y, h = PEOPLE[i][:3]
    return (x, y, 0.16 + h * 1.665 / 1.75 + 0.20 + (0.62 if i == 7 else 0))

ECKEN = ((-1, -1), (1, 1), (-1, 1), (1, -1))                 # Reihenfolge der Eckseile in seilpunkt(): Peter, Guenter, Doris, Petra

def seilpunkt(k, h):
    """Punkt auf dem Eckseil k (siehe ECKEN) in der Hoehe h ueber Grund (Plattformkoordinaten)."""
    u = (h - 1.12) / (MOUTH_Z - 1.12); sx, sy = ECKEN[k]; an = math.atan2(sy, sx); p = PLATE / 2
    return (sx * p + (MOUTH_R * math.cos(an) - sx * p) * u, sy * p + (MOUTH_R * math.sin(an) - sy * p) * u, h)

def gruppe(duck=0.0, w=0.0, ph=0.0, halt=1.0, blick=0.0, frank="mitte", hoch=0.0, info=None):
    """Die acht auf der Plattform (1,4 m x 1,4 m) – EINE Aufstellung fuer alle Szenen (Rueckmeldung 7, Block 2: alle stehen INNERHALB
    der Waescheleine; nur Haende/Arme greifen ueber die Leine an die Eckseile). Erwachsene in den vier Ecken (Koerpermitte 0,64 m von
    der Mitte auf der Diagonale), die Kinder an den Seitenmitten bei den Gasflaschen:
      Peter (-,-) zur Mitte gewandt, eine Hand am Brennerventil (halt=1) bzw. um Andreas (halt=0), die andere auf Andreas' Schulter;
      Doris (-,+) zur Mitte, die Haende auf den Schultern ihrer Soehne Frank (0,+) und Andreas (-,0);
      Guenter (+,+) nach aussen, eine Hand am Eckseil, die andere auf dem Kopf des Fuenfjaehrigen, der sich an ihn drueckt;
      Petra (+,-) zur Mitte, das Juengste auf dem Arm.
    duck 0..1 (bis 1.4): sie ziehen die Koepfe ein und ruecken zusammen (Sturz); blick 0..1: Guenter beugt sich vor und sieht hinab;
    w, ph: kleine Bewegungen (Staerke, Phase) – Koepfe und Ruempfe, nie im Gleichtakt. frank="seil" (c16): Frank kniet an der Ecke
    des haltenden Seils (+,-), Petra steht dafuer an der Seitenmitte (0,-). hoch 0..1: Peter greift hoch zum Brenner (Streichholz).
    info (dict, optional) bekommt "peter_hand" = Ort seiner rechten Hand in Plattformkoordinaten.
    Rueckgabe: {Name: Geo} in Plattformkoordinaten (Boden der Platte z = 0,16). Haltung und Platz angenommen (allgemeine Figuren)."""
    import innen as I
    z = 0.16; q = math.pi / 4; c = 0.455; out = {}; dk = min(max(duck, 0.0), 1.0); e = max(duck - 1.0, 0.0)
    s = lambda k, a=1.0: w * a * math.sin(ph * (1.0 + 0.13 * k) + 1.7 * k)
    L = lambda P, x, y, a: I.lokal((P[0], P[1], P[2]), x, y, z, a)                    # Plattformpunkt -> Figurkoordinaten
    mixp = lambda A, B, u: tuple(a_ * (1 - u) + b_ * u for a_, b_ in zip(A, B))
    def setz(key, f, x, y, a, dz=0.0):
        g = Geo(); I.put(g, f, x, y, z + dz, a); out[key] = g
        if key == "peter" and info is not None: info["peter_hand"] = tuple((I.place(x, y, z + dz, a) @ np.append(f.hands[1], 1.0))[:3])
    # Kinder zuerst (ihre Schultern sind die Ziele der Elternhaende)
    xa, ya = -0.55, 0.0; setz("andreas", I.cast("andreas", arms=((0.45, 2.0), (0.55, 1.9)), lean=0.06 + 0.10 * dk + 0.04 * s(18), nod=0.25 + 0.35 * dk + 0.08 * s(19), turn=-0.35 * dk + 0.2 * s(20)), xa, ya, 0.0)
    xs_, ys_ = 0.52, 0.05                                                              # der Fuenfjaehrige: dicht beim Vater, eine Hand an dessen Hosenbein, den Kopf zu ihm gedreht
    setz("sohn", I.cast("sohn", arms=((0.12, 0.35), (0.3, 0.4)), reach=(None, L((0.50, 0.30, 0.95), xs_, ys_, q * 4)), lean=0.06 + 0.08 * dk, nod=0.25 + 0.25 * dk + 0.06 * s(21), turn=-0.7 + 0.15 * s(22)), xs_, ys_, q * 4)
    if frank == "seil":
        xf, yf = 0.41, -0.45; af = math.atan2(-0.70 - yf, 0.70 - xf)
        setz("frank", I.cast("frank", kneel=True, lean=0.22, nod=0.3, reach=(L((0.68, -0.60, 0.96), xf, yf, af), L((0.60, -0.68, 1.08), xf, yf, af))), xf, yf, af)
    else:
        xf, yf = 0.0, 0.50; setz("frank", I.cast("frank", arms=((0.8, 1.7), (0.8, 1.7)), lean=0.04 + 0.10 * dk + 0.04 * s(15), nod=0.15 + 0.40 * dk + 0.10 * s(16), turn=0.45 * dk + 0.25 * s(17)), xf, yf, -q * 2)
    # Peter: Hand am Brennerventil, die andere auf Andreas' Schulter
    x, y, a = -c, -c, q; ventil = mixp((-0.125, -0.125, 1.72), (-0.17, -0.17, 2.10), hoch); um_a = (-0.36, 0.02, 1.30)
    setz("peter", I.cast("peter", reach=(L((-0.55, -0.15, 1.33), x, y, a), L(mixp(um_a, ventil, halt), x, y, a)), lean=0.05 + 0.16 * dk + 0.10 * e + 0.03 * s(1),
                         nod=mix_(0.30, -0.45 - 0.15 * hoch, halt) + 0.25 * dk * (1 - halt) + 0.08 * s(2), turn=mix_(0.55, 0.0, halt) + 0.15 * s(3)), x, y, a)
    # Doris: zwischen ihren Soehnen, die Haende auf deren Schultern; im Sturz zieht sie beide an sich
    x, y, a = -c, c, -q
    lh = (-0.17, 0.52, 1.50) if frank != "seil" else (-0.30, 0.73, 1.13)             # Franks Schulter – oder (c16) die Leine
    setz("doris", I.cast("doris", reach=(L(mixp(lh, (-0.05, 0.42, 1.46), dk if frank != "seil" else 0.0), x, y, a), L(mixp((-0.52, 0.17, 1.31), (-0.42, 0.06, 1.27), dk), x, y, a)),
                         lean=0.06 + 0.14 * dk + 0.08 * e + 0.03 * s(8), nod=0.20 + 0.30 * dk + 0.08 * s(9), turn=-0.30 + 0.25 * s(10)), x, y, a)
    # Guenter: nach aussen, eine Hand am Eckseil, die andere auf dem Kopf des Kleinen; blick: er beugt sich vor und sieht hinab
    x, y, a = c, c, q; hs = seilpunkt(1, 1.62 - 0.12 * dk)
    setz("guenter", I.cast("guenter", reach=(L(hs, x, y, a), L((0.52, 0.07, 1.31), x, y, a)), lean=0.03 + 0.08 * dk + 0.20 * blick + 0.03 * s(5),
                           nod=0.05 + 0.20 * dk + 0.50 * blick + 0.08 * s(6), turn=-0.45 * (1 - blick) * (1 - 0.6 * dk) + 0.2 * s(7)), x, y, a)
    # Petra mit dem Juengsten auf dem Arm (es sitzt ihr zugewandt, die Arme um ihren Hals)
    x, y, a = (c, -c, 3 * q) if frank != "seil" else (0.0, -0.50, 2 * q); fx = 0.27
    setz("petra", I.cast("petra", reach=((0.37, 0.10, 1.17), (0.33, -0.09, 1.03)), lean=0.05 + 0.10 * dk + 0.05 * e + 0.02 * s(11), nod=0.30 + 0.25 * dk + 0.06 * s(12), turn=0.15 * s(13)), x, y, a)
    setz("baby", I.cast("baby", sit=True, seat=0.0, legs_fwd=0.22, lean=0.12 + 0.10 * dk, nod=0.15 + 0.2 * dk + 0.05 * s(14), reach=((0.22, 0.10, 0.48), (0.22, -0.08, 0.48))),
         x + fx * math.cos(a), y + fx * math.sin(a), a + math.pi, dz=0.99)
    return out

def mix_(a, b, u):
    return a + (b - a) * u

def flame(h=2.6):
    g = Geo()
    g.revolve([(0.10, 0.0), (0.30, 0.35 * h), (0.18, 0.75 * h), (0.0, h)], 10, (1.0, 0.55, 0.16), 1.0, center=(0, 0, 2.30), smooth=False)
    g.revolve([(0.06, 0.0), (0.16, 0.3 * h), (0.0, 0.7 * h)], 8, (1.0, 0.90, 0.60), 2.0, center=(0, 0, 2.32), smooth=False)
    return g

def building(floors=8, fh=3.125, w=14.0, d=10.0):
    """Vergleichshaus als Drahtmodell: Linienzuege (Kanten, Geschossdecken) und eine blasse Huellflaeche."""
    L = []; H = floors * fh
    for k in range(floors + 1):
        z = k * fh; L.append(np.array([[0, 0, z], [w, 0, z], [w, d, z], [0, d, z], [0, 0, z]], np.float32))
    for x, y in ((0, 0), (w, 0), (w, d), (0, d)):
        L.append(np.array([[x, y, 0], [x, y, H]], np.float32))
    wins = []
    for k in range(floors):
        for i in range(5):
            x = 1.4 + i * 2.55; z = k * fh + 1.0
            wins.append(np.array([[x, 0, z], [x + 1.2, 0, z], [x + 1.2, 0, z + 1.4], [x, 0, z + 1.4], [x, 0, z]], np.float32))
    g = Geo().box((0, 0, 0), (w, d, H), (0.45, 0.62, 0.95))
    return L, wins, g, H
