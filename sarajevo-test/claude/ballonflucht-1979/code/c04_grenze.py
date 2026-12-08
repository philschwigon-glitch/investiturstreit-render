"""Die Grenze im Querschnitt (4:36-5:47 der Aufnahme) – Probe. Schematisches Modell, nicht massstaeblich:
die Reihenfolge folgt dem Sprechertext; Aufbau und Abstaende wechselten je Abschnitt und Jahr.
x: Abstand von der Grenzlinie (0), Osten = +x. Blick meist von Sueden (Kamera bei -y)."""
import math, sys, os
import numpy as np
import moderngl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen

A0 = 276.4                      # Beginn in der Aufnahme
X_ZONE0, X_ZONE1 = 560.0, 330.0 # Sperrgebiet (steht fuer 5 km)
X_SIG = 300.0                   # Signalzaun
X_TOWER, X_DOG, X_SAND = 262.0, 225.0, 180.0
X_MINE0, X_MINE1 = 131.0, 108.0   # Minenfeld: 23 m breit, drei Reihen, zwischen zwei Zaeunen
X_LAST = 60.0                   # letzter Zaun mit Selbstschussanlagen
YW = 900.0                      # halbe Laenge des gezeigten Grenzabschnitts (laeuft durch das ganze Bild)
KY = math.pi / YW               # Grundfrequenz in y: alles, was sich wiederholt, ist in y periodisch (keine Kachelnaht)
GX, GY = X_LAST + 16.0, -8.0    # Posten, der anlegt
RX, RY = X_LAST + 0.42, 2.0     # der Mann am letzten Zaun
T_RUN, T_ARR, T_SHOT = 328.9, 330.2, 332.5      # er laeuft los / erreicht den Zaun / Schuss ("allowed to shoot")
D_ARR = 0.55                                    # so weit vor dem Zaun endet der Lauf; die letzten Dezimeter tritt er heran und greift in den Draht
T_VIS, X_VIS = 328.7, RX + 11.0                 # ab hier ist sein Lauf im Bild: Sprint mit glaubwuerdigem Tempo (davor, ausserhalb des Bilds, weitergesetzt)
TREE = (0.085, 0.17, 0.145)

def patches(x, y):
    """Muster aus Feldern und Waldstuecken im Sperrgebiet (in y periodisch)."""
    return (np.sin(x / 90.0 + 1.3) * np.cos(y * 4 * KY) + 0.5 * np.sin(x / 40.0 + y * 7 * KY)
            + 0.55 * np.sin(x / 233.0 + 0.7) * np.cos(y * KY + 1.0) + 0.35 * np.sin(x / 317.0 - y * 2 * KY + 2.0) + 0.3 * np.cos(x / 151.0 + y * 3 * KY))

XW, XE = -3300.0, 3900.0         # bis hierher stehen in der Weitsicht einfache Baeume, dahinter nur noch die bucklige Flaeche

def skirt(parts, painted=True):
    """Fernes Land beiderseits des Modells (x ausserhalb des Baumbereichs): Wald als bucklige dunkle Flaeche, Felder flach.
    Damit laufen Wald und Land in der Aufsicht und zum Horizont weiter; in y periodisch wie alles andere."""
    g = Geo(); rng = np.random.default_rng(8)
    for x0, x1, st in parts:
        xs = np.arange(x0, x1 + 0.1, st); ys = np.linspace(-YW, YW, 61); X, Y = np.meshgrid(xs, ys)
        F = np.ones_like(X) if x0 < 0 else np.clip((patches(X, Y) - 0.15) * 5.0 + 0.5, 0, 1)
        if not painted: F = F * 0
        h = rng.normal(0, 1, X.shape); h[-1] = h[0]; c = rng.normal(0, 1, X.shape); c[-1] = c[0]
        Z = F * (10.0 + 2.5 * h) - 0.7 * (1 - F)
        C = F[..., None] * np.array(TREE) * 0.62 * (1 + 0.35 * c[..., None]) + (1 - F[..., None]) * np.array((0.27, 0.36, 0.31)) * (1 + 0.05 * c[..., None])
        P = np.stack([X, Y, Z], -1); N = np.zeros_like(P); N[..., 2] = 1.0
        q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
        T_ = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
        g.tris(T_(q(P)), T_(q(C.astype(np.float32))), 0.0, T_(q(N)))
    return g

def ground():
    g = Geo(); rng = np.random.default_rng(5)
    xs = np.arange(-900, 1300.1, 6.0); ys = np.arange(-YW, YW + 0.1, 6.0)
    X, Y = np.meshgrid(xs, ys)
    from scipy.ndimage import gaussian_filter
    Z = gaussian_filter(rng.normal(0, 1, X.shape), 6, mode=("wrap", "nearest")) * 5.0 * 0.15; Z[-1] = Z[0]      # in y periodisch: der Abschnitt wird aneinandergereiht (Grenze ohne Ende)
    C = np.zeros(X.shape + (3,), np.float32); C[:] = (0.27, 0.36, 0.31)
    nz = gaussian_filter(rng.normal(0, 1, X.shape), 1.0, mode=("wrap", "nearest")); nz[-1] = nz[0]
    C *= (1 + 0.12 * nz[..., None])
    def band(x0, x1, col, k=1.0):
        m = (X <= max(x0, x1)) & (X >= min(x0, x1)) & (np.abs(Y) < YW + 20)
        C[m] = C[m] * (1 - k) + np.array(col) * k
    band(X_SIG, X_LAST, (0.30, 0.39, 0.32), 0.55)                         # gerodeter Streifen
    band(X_SAND + 3, X_SAND - 3, (0.56, 0.53, 0.42))                     # geharkter Sand
    band(X_SAND + 16, X_SAND + 10, (0.34, 0.34, 0.36))                   # Fahrweg (Betonplatten)
    band(X_MINE0, X_MINE1, (0.25, 0.24, 0.22), 0.6)                      # Minenstreifen
    band(X_LAST - 4, 0, (0.17, 0.24, 0.21), 0.5)
    P = np.stack([X, Y, Z], -1)
    gy, gx = np.gradient(Z, 6.0); N = np.stack([-gx, -gy, np.ones_like(Z)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True)
    q = lambda A: np.stack([A[:-1, :-1], A[:-1, 1:], A[1:, 1:], A[1:, :-1]], 2).reshape(-1, 4, A.shape[-1])
    T = lambda A: np.concatenate([A[:, [0, 1, 2]], A[:, [0, 2, 3]]], 0)
    g.tris(T(q(P)), T(q(C)), 0.0, T(q(N)))
    return g, (xs, ys, Z)

def fence(x, h, y0=-YW, y1=YW, step=3.0, post=(0.50, 0.52, 0.55)):
    """Zaun entlang y: Pfosten als Netz, Draehte/Gitter als Linien."""
    g = Geo(); lines = []
    for y in np.arange(y0, y1 + 0.1, step):
        g.box((x - 0.07, y - 0.07, 0), (x + 0.07, y + 0.07, h), post)
    for z in np.linspace(0.25, h - 0.05, 9):
        lines.append(np.array([[x, y0, z], [x, y1, z]], np.float32))
    return g, lines

def tower(g, x, y, h=10.0):
    c = (0.56, 0.57, 0.58)
    g.box((x - 1.0, y - 1.0, 0), (x + 1.0, y + 1.0, h), c)
    g.box((x - 2.1, y - 2.1, h), (x + 2.1, y + 2.1, h + 0.25), (0.40, 0.41, 0.43))
    g.box((x - 1.9, y - 1.9, h + 0.25), (x + 1.9, y + 1.9, h + 1.15), c)
    g.box((x - 1.9, y - 1.9, h + 1.15), (x + 1.9, y + 1.9, h + 2.2), (0.10, 0.14, 0.20))      # Fensterband
    g.box((x - 2.2, y - 2.2, h + 2.2), (x + 2.2, y + 2.2, h + 2.5), (0.40, 0.41, 0.43))
    g.box((x - 0.25, y - 0.25, h + 2.5), (x + 0.25, y + 0.25, h + 3.0), (0.30, 0.30, 0.32))   # Scheinwerfer

def dog_geo(ph=0.0):
    """Schaeferhund im Trab (Blick +x, Pfoten auf z=0), ph = Laufphase. Rundes Modell aus Kegelstuempfen und Kugeln."""
    g = Geo(); tan = (0.74, 0.53, 0.29); dk = (0.13, 0.11, 0.10); lt = (0.84, 0.68, 0.44)
    L = innen.limb; bob = 0.018 * math.sin(2 * ph); B = np.array([0, 0, bob])
    def ball(c, r, col, seg=12): innen.add(g, Geo().sphere((0, 0, 0), 1.0, col, 0.0, seg, 8), innen.tr(*(np.array(c) + B)) @ innen.sc(*r))
    ball((0.17, 0, 0.60), (0.25, 0.150, 0.185), tan); ball((-0.24, 0, 0.565), (0.25, 0.135, 0.165), tan)                  # Brust, Kruppe
    L(g, np.array([-0.30, 0, 0.555]) + B, np.array([0.22, 0, 0.585]) + B, 0.150, 0.165, lt, 12)                         # Bauch
    ball((-0.06, 0, 0.665), (0.40, 0.142, 0.105), dk)                                                                  # Sattel
    L(g, np.array([0.30, 0, 0.66]) + B, np.array([0.50, 0, 0.885]) + B, 0.125, 0.085, tan, 10)                          # Hals
    hd = np.array([0.555, 0, 0.935 + 0.012 * math.sin(2 * ph + 1.0)]) + B
    ball(hd - B, (0.115, 0.092, 0.098), tan); L(g, hd + (0.05, 0, -0.02), hd + (0.275, 0, -0.065), 0.058, 0.036, dk, 8)    # Kopf, Fang
    ball(hd - B + (0.285, 0, -0.062), (0.030, 0.030, 0.028), (0.03, 0.03, 0.03), 8)                                    # Nase
    L(g, hd + (0.07, 0, -0.075), hd + (0.235, 0, -0.115), 0.036, 0.022, dk, 6)                                          # Unterkiefer (hechelt)
    L(g, hd + (0.12, 0, -0.095), hd + (0.215, 0.012, -0.135), 0.020, 0.012, (0.80, 0.36, 0.34), 6)                      # Zunge
    for sy in (-1, 1):
        L(g, hd + (-0.035, sy * 0.058, 0.060), hd + (-0.050, sy * 0.078, 0.215), 0.042, 0.006, dk, 6)                   # Stehohren
        ball(hd - B + (0.075, sy * 0.062, 0.030), (0.013, 0.010, 0.013), (0.02, 0.02, 0.02), 6)
    L(g, np.array([0.335, 0, 0.74]) + B, np.array([0.39, 0, 0.80]) + B, 0.112, 0.100, (0.34, 0.20, 0.12), 10)           # Halsband
    w = 0.10 * math.sin(2 * ph); t0 = np.array([-0.46, 0, 0.60]) + B                                                    # Rute (buschig, schwingt)
    t1 = t0 + (-0.17, w * 0.5, -0.13); t2 = t1 + (-0.15, w, -0.10); t3 = t2 + (-0.10, w * 0.6, 0.02)
    L(g, t0, t1, 0.050, 0.058, tan, 8); L(g, t1, t2, 0.058, 0.050, dk, 8); L(g, t2, t3, 0.050, 0.012, dk, 8)
    for lx, ly, off, front in ((0.25, -0.085, 0.0, 1), (0.25, 0.085, math.pi, 1), (-0.33, -0.085, math.pi, 0), (-0.33, 0.085, 0.0, 0)):   # Trab: diagonale Paare
        a = 0.52 * math.sin(ph + off); lift = max(0.0, math.cos(ph + off))                # Schwung, angehobene Pfote in der Vorfuehrphase
        hip = np.array([lx, ly, 0.50 if front else 0.52]) + B; up = 0.25 if front else 0.24; lo = 0.50 - up + 0.02
        if front: knee = hip + (math.sin(a) * up, 0, -math.cos(a) * up); b_ = a - 0.9 * lift
        else: knee = hip + (math.sin(a + 0.35) * up, 0, -math.cos(a + 0.35) * up); b_ = a - 0.45 - 0.7 * lift
        paw = knee + (math.sin(b_) * lo, 0, -math.cos(b_) * lo); paw[2] = max(paw[2], 0.035)
        L(g, hip, knee, 0.062 if front else 0.075, 0.040, tan, 8); L(g, knee, paw, 0.038, 0.028, lt, 8)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, lt, 0.0, 8, 6), innen.tr(paw[0] + 0.02, paw[1], paw[2]) @ innen.sc(0.055, 0.036, 0.034))
    return g

def gait_fig(ph, L, duty, lift, lean, amp, elbow, off=0.04, h=1.74, **col):
    """Gehende/laufende Figur (Blick +x) in der Phase ph (2 pi = zwei Schritte der Laenge L). Die Fuesse werden gefuehrt:
    im Stand (Anteil duty) liegt der Fuss fest am Boden und wandert unter dem Koerper nach hinten, im Schwung hebt er ab und
    kommt nach vorn; Knie und Huefte folgen daraus (zwei Glieder). Arme gegenlaeufig, Koerper hebt und senkt sich."""
    s = h / 1.75; l1 = l2 = 0.42 * s; sweep = duty * 2 * L; half = sweep / 2
    def foot(u):
        if u < duty: return half + off - sweep * u / duty, 0.0
        v = (u - duty) / (1 - duty); return -half + off + sweep * ease(v), lift * math.sin(math.pi * v) * (1.25 - 0.5 * v)
    us = [(ph / (2 * math.pi)) % 1.0, (ph / (2 * math.pi) + 0.5) % 1.0]; F = [foot(u) for u in us]
    hz = 0.895 * s + (0.022 + 0.05 * (duty < 0.5)) * s * math.cos(2 * (ph - math.pi * duty)) - 0.012 * s * (duty < 0.5)
    fig = innen.figur(h=h, lean=lean, arms=tuple((-amp * (F[k][0] - off) / half + 0.08, elbow) for k in (0, 1)), **col)
    g = Geo(); g.p, g.n, g.c, g.e = [a.copy() for a in fig.p[8:]], fig.n[8:], fig.c[8:], fig.e[8:]             # ohne die starren Beine
    for a in g.p: a[:, 2] += hz - 0.88 * s
    lc = col.get("legs", (0.2, 0.2, 0.24))
    for k, side in enumerate((1, -1)):
        hy = side * 0.105 * s; hip = np.array([0.0, hy, hz]); an = np.array([F[k][0], hy, F[k][1] + 0.07 * s]); v = an - hip; d = float(np.linalg.norm(v))
        if d > (l1 + l2) * 0.998: v *= (l1 + l2) * 0.998 / d; an = hip + v; d = (l1 + l2) * 0.998
        e = v / d; knee = hip + v / 2 + np.array([-e[2], 0.0, e[0]]) * math.sqrt(max(l1 * l1 - d * d / 4, 0.0))
        innen.limb(g, hip, knee, 0.098 * s, 0.078 * s, lc); innen.limb(g, knee, an, 0.078 * s, 0.062 * s, lc); g.sphere(tuple(knee), 0.078 * s, lc, 0.0, 8, 6)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.09, 0.08, 0.08), 0.0, 8, 6), innen.tr(an[0] + 0.05 * s, hy, an[2] - 0.02 * s) @ innen.sc(0.14 * s, 0.065 * s, 0.055 * s))
    return g

GAITS = (("walk", 0.72, 0.60, 0.10, 0.05, 0.45, 0.30), ("jog", 1.15, 0.38, 0.30, 0.15, 0.80, 1.30, -0.05), ("fast", 1.90, 0.24, 0.46, 0.26, 1.00, 1.50, -0.14))   # Name, Schritt, Standanteil, Hub, Neigung, Armschwung, Ellbogen

WIRES_LAST = np.linspace(0.25, 3.2 - 0.05, 9)      # Drahthoehen am letzten Zaun (wie fence(X_LAST, 3.2))
# Klettern am letzten Zaun: (linker Fuss, rechter Fuss, linke Hand, rechte Hand) = Nummer des Drahts, -1 = Boden. Je Schritt bewegt sich ein Glied.
CLIMB = ((-1, -1, 3, 4), (0, -1, 3, 4), (0, 1, 3, 4), (0, 1, 5, 4), (2, 1, 5, 4), (2, 1, 5, 6), (2, 3, 5, 6), (2, 3, 7, 6))

def climb_fig(key, u, xf, **col):
    """Mann klettert am Zaun (Blick +x, Zaunebene bei x = xf, Hoehen absolut): Haende greifen die Draehte, Schuhspitzen stehen auf
    den Draehten, Knie weichen seitlich aus – der Koerper bleibt ganz vor dem Zaun. key = Stufe in CLIMB, u = 0..1 Weg zur naechsten."""
    h = col.get("h", 1.75); s = h / 1.75; a, b = CLIMB[key], CLIMB[min(key + 1, len(CLIMB) - 1)]; e = ease(u); back = 0.10 * math.sin(math.pi * u)
    def foot(i): return np.array([0.0, 0.07 * s]) if i < 0 else np.array([xf - 0.20 * s, WIRES_LAST[i] + 0.075 * s])
    def hand(i): return np.array([xf - 0.035, WIRES_LAST[i]])
    P = []
    for j in range(4):
        f = foot if j < 2 else hand; p0, p1 = f(a[j]), f(b[j]); q = p0 + (p1 - p0) * e
        if a[j] != b[j]: q[0] -= back; q[1] += 0.05 * math.sin(math.pi * u) * (j < 2)
        P.append(q)
    hz = max(min(P[0][1], P[1][1]) + 0.79 * s, max(P[0][1], P[1][1]) + 0.42 * s); dz = hz - 0.88 * s
    fig = innen.figur(lean=0.10, nod=-0.28, reach=tuple((P[2 + k][0], sd * 0.21 * s, P[2 + k][1] - dz) for k, sd in ((0, 1), (1, -1))), **col)
    g = Geo(); g.p, g.n, g.c, g.e = [x.copy() for x in fig.p[8:]], fig.n[8:], fig.c[8:], fig.e[8:]             # ohne die starren Beine
    for x in g.p: x[:, 2] += dz
    lc = col.get("legs", (0.2, 0.2, 0.24))
    for k, sd in enumerate((1, -1)):
        hy = sd * 0.105 * s; hip = np.array([0.0, hy, hz]); an = np.array([P[k][0], sd * 0.15 * s if P[k][0] > 0.05 else hy, P[k][1]])
        knee, an = innen._ik(hip, an, 0.42 * s, 0.42 * s, (-0.10, sd * 1.0, 0.30))
        innen.limb(g, hip, knee, 0.098 * s, 0.078 * s, lc); innen.limb(g, knee, an, 0.078 * s, 0.062 * s, lc); g.sphere(tuple(knee), 0.078 * s, lc, 0.0, 8, 6)
        innen.add(g, Geo().sphere((0, 0, 0), 1.0, (0.09, 0.08, 0.08), 0.0, 8, 6), innen.tr(an[0] + 0.05 * s, an[1], an[2] - 0.02 * s) @ innen.sc(0.14 * s, 0.065 * s, 0.055 * s))
    return g

def guard_fig(u=None, turn=0.0):
    """Grenzposten (allgemeine Figur, Blick +x). u = None: steht, Gewehr umgehaengt. u = 0..1: Gewehr vor dem Koerper -> im Anschlag.
    Gibt (Netz, Muendung, Schussrichtung) in Figurkoordinaten zurueck."""
    coat, legs = (0.33, 0.37, 0.30), (0.30, 0.34, 0.28); metal = (0.16, 0.16, 0.18); wood = (0.36, 0.22, 0.12)
    if u is None: kw = dict(arms=((0.06, 0.12), (0.10, 0.9)), turn=turn)
    else:
        m = lambda a, b: a + (b - a) * u
        kw = dict(arms=((m(0.95, 1.75), m(1.05, 0.05)), (m(0.35, -0.30), m(1.50, 2.60))), spread=m(-0.30, -0.62), turn=m(0.0, 0.16) + turn, lean=m(0.0, 0.10), nod=m(0.0, 0.10), step=m(0.0, 0.45))
    g = innen.figur(h=1.78, coat=coat, legs=legs, hair=(0.25, 0.22, 0.18), **kw); hands, head = g.hands, g.head
    hx = innen.tr(*head) @ innen.rz(kw.get("turn", 0.0))
    innen.add(g, Geo().revolve([(0.0, 0.085), (0.128, 0.085), (0.150, 0.150), (0.0, 0.165)], 12, (0.30, 0.34, 0.27)), hx)      # Schirmmuetze
    innen.add(g, Geo().box((0.06, -0.09, 0.082), (0.19, 0.09, 0.097), (0.07, 0.07, 0.07)), hx)
    g.box((-0.125, -0.20, 0.985), (0.125, 0.20, 1.035), (0.12, 0.10, 0.08))                                                 # Koppel
    if u is None:                                                                                                         # Gewehr auf dem Ruecken
        innen.limb(g, (-0.17, -0.14, 0.82), (-0.15, 0.10, 1.74), 0.016, 0.014, metal, 6); innen.limb(g, (-0.17, -0.14, 0.82), (-0.165, -0.07, 1.10), 0.034, 0.024, wood, 6)
        return g, None, None
    L_, R_ = np.array(hands[0]), np.array(hands[1]); R_ = R_ + (0, 0, (L_[2] - R_[2]) * 0.8 * u); d = L_ - R_; d /= np.linalg.norm(d)      # im Anschlag liegt die Waffe waagrecht, die Hand am Griff darunter
    butt = R_ - d * 0.32; muz = L_ + d * 0.46
    innen.limb(g, butt, R_ + d * 0.10, 0.040, 0.026, wood, 8); innen.limb(g, R_ + d * 0.05, L_ + d * 0.12, 0.026, 0.022, wood, 8); innen.limb(g, R_, muz, 0.013, 0.011, metal, 6)
    innen.limb(g, R_ + d * 0.14 + (0, 0, -0.02), R_ + d * 0.22 + (0, 0, -0.26), 0.022, 0.020, metal, 6)                      # Magazin
    return g, muz, d

def house(g, x, y, w, d, h, col):
    g.box((x - w / 2, y - d / 2, 0), (x + w / 2, y + d / 2, h), col)
    r = h + w * 0.32
    P = np.array([[x - w / 2, y - d / 2, h], [x + w / 2, y - d / 2, h], [x + w / 2, y + d / 2, h], [x - w / 2, y + d / 2, h], [x, y - d / 2, r], [x, y + d / 2, r]])
    g.quads([P[[0, 4, 5, 3]], P[[1, 2, 5, 4]]], (0.30, 0.17, 0.15)); g.tris([P[[0, 1, 4]], P[[2, 3, 5]]], col)

class Grenze:
    name, out, DUR = "c04-grenze", "probe-grenze.mp4", 70.6

    # Zeiten der Aufnahme (quellen/transkript.srt); nichts leuchtet vor dem Wort auf
    T = dict(tip=276.4, east=279.8, zone=284.0, pass_=287.8, stranger=290.7, strip=294.4, fence=297.7, touch=301.1, alarm=302.3,
             towers=305.5, dogs=306.9, sand=310.0, mines=314.0, million=317.0, cones=321.2, fire=324.8, guards=329.0, shoot=330.8,
             shot=T_SHOT, faces=333.5, which=335.7, notout=337.8, every=340.5, inward=342.9)

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(11)
        g, (xs, ys, Z) = ground(); self.ground = R.mesh(g); inner = ((XW, -690.0, 30.0), (1140.0, XE, 30.0))
        self.skirt_out = R.mesh(skirt(((-9000.0, XW, 30.0), (XE, 10000.0, 30.0)))); self.skirt_in = R.mesh(skirt(inner)); self.skirt_flat = R.mesh(skirt(inner, False))
        self.gz = lambda x, y: 0.0
        # Wald an den Raendern
        tg = Geo(); col = TREE
        tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
        tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
        tl = Geo(); tl.revolve([(0.23, 0.16), (0.0, 1.0)], 4, tuple(c * 1.04 for c in col), smooth=False)      # ferne Kacheln: einfacher Kegel
        inst = []; south = []
        from scipy.ndimage import map_coordinates
        for _ in range(70000):
            x, y = rng.uniform(-700, 1150), rng.uniform(-YW, YW)
            if -34 < x < X_ZONE1 + 15: continue                               # der Streifen ist gerodet, auf ganzer Laenge
            nz_ = float(patches(x, y))
            if x > X_ZONE1 and nz_ < 0.15: continue                           # Sperrgebiet: Felder und Waldstuecke
            if ((x - 445) / 150.0) ** 2 + (y / 125.0) ** 2 < 1.0 + 0.25 * nz_: continue   # Dorf
            south.append(y < -110)
            z = map_coordinates(Z, [[(y - ys[0]) / 6.0], [(x - xs[0]) / 6.0]], order=1)[0]
            inst.append([x, y, z, rng.uniform(11, 19), *(rng.uniform(0.75, 1.25) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        inst = np.array(inst, np.float32); south = np.array(south, bool)
        xi = np.concatenate([rng.uniform(XW, -700, 105000), rng.uniform(1150, XE, 112000)]); yi = rng.uniform(-YW, YW, len(xi)); keep = (xi < 0) | (patches(xi, yi) >= 0.15)
        xi, yi = xi[keep], yi[keep]; n_ = len(xi)
        self.trees_x = R.mesh(tl, np.stack([xi, yi, np.zeros(n_), rng.uniform(11, 19, n_), rng.uniform(0.7, 1.2, n_), rng.uniform(0.75, 1.25, n_), rng.uniform(0.7, 1.3, n_)], 1))
        self.trees = R.mesh(tg, inst[~south]); self.trees_s = R.mesh(tg, inst[south])       # Suedseite nur in der Aufsicht (sonst vor der Kamera)
        self.trees_lo = R.mesh(tl, inst)
        # Dorf im Sperrgebiet, Schlagbaum
        g = Geo()
        for i in range(16):
            x, y = rng.uniform(X_ZONE1 + 45, X_ZONE0 - 40), rng.uniform(-80, 80)
            house(g, x, y, rng.uniform(8, 11), rng.uniform(9, 14), rng.uniform(5, 7), tuple(rng.uniform(0.9, 1.1) * np.array((0.40, 0.38, 0.36))))
        g.box((X_ZONE0 - 1, -14, 0), (X_ZONE0 - 0.6, -13.6, 1.3), (0.7, 0.7, 0.7)); g.box((X_ZONE0 - 1, 0, 0), (X_ZONE0 - 0.6, 0.4, 1.3), (0.7, 0.7, 0.7))
        g.box((X_ZONE0 - 0.95, -14, 1.05), (X_ZONE0 - 0.65, 0.4, 1.25), (0.85, 0.25, 0.20))
        g.box((X_ZONE0 - 3.0, 3.0, 0), (X_ZONE0 - 2.8, 3.2, 2.6), (0.6, 0.6, 0.6)); g.box((X_ZONE0 - 3.05, 2.1, 1.7), (X_ZONE0 - 2.75, 4.1, 2.6), (0.92, 0.90, 0.80))
        self.village = R.mesh(g)
        self.road = R.lines([np.array([[700, -7, 0.3], [X_ZONE1 + 30, -7, 0.3]], np.float32)])
        # Zaeune
        g1, l1 = fence(X_SIG, 2.0); g2, l2 = fence(X_LAST, 3.2); g3, l3 = fence(X_MINE0 + 3, 2.2, step=4.0); g4, l4 = fence(X_MINE1 - 3, 2.2, step=4.0)
        gg = Geo(); gg.p, gg.n, gg.c, gg.e = g3.p + g4.p, g3.n + g4.n, g3.c + g4.c, g3.e + g4.e
        self.p_sig, self.p_last, self.p_mid = R.mesh(g1), R.mesh(g2), R.mesh(gg)
        self.f_sig, self.f_last, self.f_mid = R.lines(l1), R.lines(l2), R.lines(l3 + l4)
        self.alarm_wire = R.lines([np.array([[X_SIG - 0.12, -YW, z], [X_SIG - 0.12, YW, z]], np.float32) for z in (0.25, 1.0, 1.95)])
        # Tuerme, Hunde an der Laufanlage: 100 m Drahtseil, 5 m Leine (Berliner Zeitung; Hoehe des Seils angenommen)
        g = Geo(); self.tower_y = [-100.0, 10.0, 120.0, -380.0, 400.0, -660.0, 680.0]
        for y in self.tower_y: tower(g, X_TOWER, y, 9.0)
        self.towers = R.mesh(g); g = Geo()
        self.dog_y = [-75.0, 55.0, -335.0, 315.0, -595.0, 575.0]; self.ND = 12; self.ZC = 1.25
        self.dog_m = [R.mesh(dog_geo(ph)) for ph in np.linspace(0, 2 * math.pi, self.ND, endpoint=False)]
        self.leash = R.lines([np.array([[u, 0, -0.16 * 4 * u * (1 - u)] for u in np.linspace(0, 1, 9)], np.float32)])     # Einheitsstrecke mit Durchhang
        ring = Geo(); ring.revolve([(0.045, -0.012), (0.060, 0.0), (0.045, 0.012)], 8, (0.75, 0.75, 0.78), 0.3, smooth=False); self.ring = R.mesh(ring)
        for y in self.dog_y:
            for yy in (y - 50, y + 50): g.box((X_DOG - 0.07, yy - 0.07, 0), (X_DOG + 0.07, yy + 0.07, self.ZC + 0.10), (0.5, 0.5, 0.5))
            g.box((X_DOG + 3.0, y - 12.7, 0), (X_DOG + 4.2, y - 11.3, 0.9), (0.36, 0.30, 0.24))        # Huette
            g.quads([[(X_DOG + 2.9, y - 12.8, 0.9), (X_DOG + 4.3, y - 12.8, 0.9), (X_DOG + 4.3, y - 12.0, 1.25), (X_DOG + 2.9, y - 12.0, 1.25)],
                     [(X_DOG + 2.9, y - 12.0, 1.25), (X_DOG + 4.3, y - 12.0, 1.25), (X_DOG + 4.3, y - 11.2, 0.9), (X_DOG + 2.9, y - 11.2, 0.9)]], (0.20, 0.17, 0.15))
            g.box((X_DOG + 2.98, y - 12.25, 0.05), (X_DOG + 3.0, y - 11.75, 0.62), (0.05, 0.04, 0.04))
        self.dogs = R.mesh(g)
        self.dog_lines = R.lines([np.array([[X_DOG, y - 50, self.ZC], [X_DOG, y + 50, self.ZC]], np.float32) for y in self.dog_y])
        # Fussspuren im Sand, Flaechen zum Aufleuchten (Sperrgebiet, Streifen)
        # (die Spuren selbst entstehen in gangtafel(): genau dort, wo ein Fuss aufsetzt)
        q = lambda x0, x1: Geo().quads([[(x0, -YW, 0.6), (x1, -YW, 0.6), (x1, YW, 0.6), (x0, YW, 0.6)]], (1, 1, 1))
        self.q_zone, self.q_strip = R.mesh(q(X_ZONE1, X_ZONE0)), R.mesh(q(0.0, X_SIG))
        # gedachter Weg von Ost nach West: endet am letzten Zaun; ein Mann (allgemeine Figur) geht ihn
        from scipy.interpolate import PchipInterpolator
        ys_ = lambda x: -30.0 + 6 * np.sin(x / 40.0)
        kx = [RX - 2.0, RX, 80.0, 100.0, 120.0, 180.0, 225.0, 262.0, 300.0, 340.0, 344.0, 348.0]; ky = [RY, RY, RY - 1.5, 0.0, -6.0, -12.0, -13.0, -16.0, -22.0, ys_(340.0), ys_(344.0), ys_(348.0)]
        pc = PchipInterpolator(kx, ky); self.py = lambda x: float(pc(x)) if x < 344.0 else float(ys_(x))
        px = np.concatenate([np.arange(X_ZONE0 + 30, RX + 0.3, -2.0), [RX + 0.3]]); P = np.array([[x, self.py(x), 0.5] for x in px], np.float32)
        self.path = R.lines([P]); cs = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))])
        self.pfrac = lambda x: float(np.interp(-x, -px, cs / cs[-1]))
        # Stationen des Mannes: (Zeit, x)
        T_ = self.T
        # er ist schon weit im Sperrgebiet; Tempo glaubwuerdig (Laufschritt 3,2 m/s, nach dem Alarm 6 m/s). Wo die Kamera
        # woanders ist (Hunde, Schwenk zum Minenfeld), wird er weitergesetzt – nicht massstaeblich, aber nie im Bild gleitend.
        self.man_k = np.array([(T_["east"], 366.0), (T_["fence"], X_SIG + 8.7), (T_["touch"] - 0.5, X_SIG + 0.85), (T_["alarm"], X_SIG + 0.85), (T_["alarm"] + 1.4, X_SIG - 0.9),
                               (307.2, X_SIG - 21.9), (307.2001, X_SAND + 17.0), (T_["sand"] + 0.9, X_SAND + 3.6), (T_["sand"] + 3.0, X_SAND - 3.4), (314.6, X_SAND - 8.7), (314.6001, X_MINE0 + 6.0),
                               (315.2, X_MINE0 + 4.0), (316.5, X_MINE0 + 2.0), (324.0, X_MINE1), (324.2, X_MINE1 - 2.0), (325.5, X_MINE1 - 4.0),
                               (T_RUN - 2.3, 100.0), (T_VIS, X_VIS), (T_ARR - 0.40, RX + 2.75), (T_ARR, RX + D_ARR)], float)
        RC = dict(h=1.74, coat=(0.30, 0.32, 0.42), legs=(0.25, 0.25, 0.28), hair=(0.20, 0.16, 0.12)); F = lambda **kw: R.mesh(innen.figur(**RC, **kw))
        self.NG = 24; self.gait = {n: (L_, [R.mesh(gait_fig(2 * math.pi * i / self.NG, L_, *a_, **RC)) for i in range(self.NG)]) for n, L_, *a_ in GAITS}
        self.NCL = 5; self.climb_last = [R.mesh(climb_fig(i // self.NCL, (i % self.NCL) / self.NCL, RX - X_LAST, **RC)) for i in range((len(CLIMB) - 1) * self.NCL + 1)]
        self.climb_m = [F(step=s, lean=0.05, arms=a) for s, a in ((0.9, ((2.95, 0.10), (2.30, 0.60))), (-0.9, ((2.30, 0.60), (2.95, 0.10))))]
        self.touch_m = F(arms=((1.35, 0.15), (0.10, 0.2)), lean=0.06, nod=0.15); self.kneel_m = F(kneel=True, lean=0.25, arms=((0.5, 0.6), (0.3, 0.9)))
        self.fall_m = F(step=0.7, arms=((2.5, 0.5), (1.9, 0.9)), spread=0.9, nod=-0.35); self.lie_m = F(step=0.3, arms=((0.6, 0.5), (0.25, 0.3)), spread=0.75, turn=0.5)
        # Posten: stehen (Blick nach Osten, ins eigene Land); einer legt an
        psi = math.atan2(RY - GY, RX - GX); self.aim_m = []
        for u in np.linspace(0, 1, 6):
            g, muz, dv = guard_fig(float(u)); self.aim_m.append(R.mesh(g))
        self.g_ang = psi - math.atan2(dv[1], dv[0]); self.GM = innen.place(GX, GY, 0.0, self.g_ang)
        self.muzzle = (self.GM @ np.append(muz, 1.0))[:3]; hit = np.array([RX + 0.1, RY, 1.25 + 1.18]); e = hit - self.muzzle; self.shot_len = float(np.linalg.norm(e)); e /= self.shot_len
        self.shot_line = R.lines([np.stack([self.muzzle, hit]).astype(np.float32)])
        fl = [np.stack([self.muzzle, self.muzzle + e * 0.5])]
        for a_, b_ in ((0.55, 0.0), (-0.55, 0.0), (0.0, 0.55), (0.0, -0.55)):
            v = e + a_ * np.array([-e[1], e[0], 0.0]) + b_ * np.array([0, 0, 1.0]); fl.append(np.stack([self.muzzle, self.muzzle + v / np.linalg.norm(v) * 0.24]))
        self.flash_lines = R.lines([f.astype(np.float32) for f in fl])
        G2 = (X_LAST + 17.4, -9.6)
        self.guard0 = R.mesh(innen.put(Geo(), guard_fig(None)[0], GX, GY, 0.0, 0.0)); self.guards = R.mesh(innen.put(Geo(), guard_fig(None, turn=-0.3)[0], G2[0], G2[1], 0.0, 0.25))
        self.guard_w = R.mesh(innen.put(Geo(), guard_fig(None, turn=0.25)[0], G2[0], G2[1], 0.0, math.atan2(RY - G2[1], RX - G2[0]) - 0.25))      # der zweite sieht hin
        self.rake = R.lines([np.array([[X_SAND + dx, -YW, 0.12], [X_SAND + dx, YW, 0.12]], np.float32) for dx in np.arange(-3, 3.1, 0.75)])
        # Minen
        g = Geo(); self.mines = []
        for x in (X_MINE1 + 4.5, (X_MINE0 + X_MINE1) / 2, X_MINE0 - 4.5):      # drei Reihen
          for y in np.arange(-YW + 3, YW - 2, 4.5):
            x_, y = x + rng.uniform(-0.5, 0.5), y + rng.uniform(-0.8, 0.8); x0 = x; x = x_
            self.mines.append((x, y))
            g.revolve([(0.0, 0.0), (0.40, 0.0), (0.40, 0.12), (0.0, 0.18)], 8, (0.9, 0.22, 0.16), 1.0, center=(x, y, 0.05), smooth=False); x = x0
        self.mine_mesh = R.mesh(g)
        # Selbstschussanlagen am letzten Zaun (Trichter) und ihre Draehte
        g = Geo(); wires = []; shots = []
        for y in np.arange(-YW + 5, YW, 10.0):
            for z in (0.5, 1.6, 2.7):
                b = Geo(); b.revolve([(0.05, 0.0), (0.16, 0.36)], 8, (0.75, 0.75, 0.72), 0.3, smooth=False)
                d = b.data(); P = d[:, :3].copy(); P = P[:, [0, 2, 1]]; P[:, 1] *= 1.0                # Achse nach +y legen
                N = d[:, 3:6][:, [0, 2, 1]]
                g.p.append(P + np.array([X_LAST + 0.22, y, z], np.float32)); g.n.append(N); g.c.append(d[:, 6:9]); g.e.append(d[:, 9])
                wires.append(np.array([[X_LAST + 0.22, y + 0.36, z + 0.1], [X_LAST + 0.22, y + 10.0, z + 0.1]], np.float32))
                shots.append(np.array([[X_LAST + 0.22, y + 0.36, z], [X_LAST + 0.5, y + 11.0, z + 0.25]], np.float32))
                shots.append(np.array([[X_LAST + 0.22, y + 0.36, z], [X_LAST + 0.2, y + 11.0, z - 0.2]], np.float32))
        self.cones, self.cone_wires, self.shots = R.mesh(g), R.lines(wires), R.lines(shots)
        # Grenzlinie und Grenzpfaehle
        self.border = R.lines([np.array([[0, -YW, 0.6], [0, YW, 0.6]], np.float32)])
        g = Geo()
        for y in np.arange(-YW, YW - 1, 150.0):
            for k in range(6):
                c = ((0.1, 0.1, 0.1), (0.75, 0.15, 0.12), (0.85, 0.70, 0.15))[k % 3]
                g.box((3.0 - 0.09, y - 0.09, k * 0.3), (3.0 + 0.09, y + 0.09, k * 0.3 + 0.3), c)
        self.markers = R.mesh(g)
        # Pfeile "nach innen": erst die Zaeune, dann die Minen, dann der Rest (im Takt: "every fence, every mine points inward")
        self.arrows = []
        for x, k in ((X_SIG, 0), (X_LAST, 0), ((X_MINE0 + X_MINE1) / 2 + 6, 1), (X_TOWER, 2), (X_DOG, 2), (X_SAND, 2)):
            self.arrows.append((k, R.lines([np.array([[x + 2, 0, 16], [x + 26, 0, 16]], np.float32), np.array([[x + 19, 0, 19.5], [x + 26, 0, 16], [x + 19, 0, 12.5]], np.float32)])))
        self.beam = None
        self.gangtafel()

    def mscale(self, t, pos, cam):
        """In der Weitsicht wird der Mann vergroessert gezeigt (sonst waere er ein Punkt)."""
        if t >= T_RUN - 2.3: return 1.0
        return min(2.4, max(1.0, float(np.linalg.norm(np.asarray(pos, float) - cam.eye)) / 45.0))

    def gangtafel(self):
        """Gang des Mannes vorab: die Schrittphase wird aus dem zurueckgelegten Weg aufsummiert, geteilt durch die GEZEIGTE
        Schrittlaenge (Gangart x Vergroesserung) – so bleibt der Standfuss am Boden stehen, auch wenn die Figur vergroessert ist.
        Die Gangart richtet sich nach der gezeigten Geschwindigkeit. Jeder Aufsetzpunkt im Sand wird zur Fussspur."""
        dt = 1 / 120.0; ts = np.arange(self.T["east"], T_ARR + dt, dt); xs = np.interp(ts, *self.man_k.T)
        ph = np.zeros(len(ts)); gi = np.zeros(len(ts), int); p = 0.0; gk = 0; prints = []; g = Geo()
        for i in range(1, len(ts)):
            dx = abs(xs[i] - xs[i - 1]); x = float(xs[i])
            if 1e-9 < dx < 0.5:                                              # (groessere Spruenge = weitergesetzt, waehrend die Kamera woanders ist)
                y = self.py(x); k = self.mscale(ts[i], (x, y, 0.9), self.cam(ts[i])); v = dx / dt / k
                gk = 0 if v < 2.3 else 1 if v < 4.6 else 2; _, L_, duty, _, _, _, _, *o_ = GAITS[gk]; off = o_[0] if o_ else 0.04
                pn = p + dx / (2 * L_ * k)
                for ft, sh, sd in ((0, 0.0, 1), (1, 0.5, -1)):
                    if math.floor(pn + sh) > math.floor(p + sh):             # dieser Fuss setzt jetzt auf
                        ang = math.atan2(self.py(x - 1.0) - y, -1.0); f = np.array([math.cos(ang), math.sin(ang)]); l = np.array([-f[1], f[0]])
                        q = np.array([x, y]) + f * (duty * L_ + off + 0.05) * k + l * sd * 0.105 * k
                        if abs(q[0] - X_SAND) <= 2.9:
                            prints.append(ts[i]); innen.put(g, Geo().box((-0.15 * k, -0.055 * k, 0.115), (0.15 * k, 0.055 * k, 0.135), (0.18, 0.15, 0.10)), q[0], q[1], 0.0, ang)
                p = pn
            ph[i] = p; gi[i] = gk
        self.g_t, self.g_ph, self.g_gi, self.step_t = ts, ph, gi, np.array(prints); self.n_steps = len(prints)
        self.steps = self.R.mesh(g) if prints else None

    # --------------------------------------------------------------------------------------------- Bewegtes
    def dog(self, k, t):
        """Hund k an seiner Laufanlage: Ort, Blickwinkel, Laufphase, Ring am Seil."""
        ph = t * 0.55 + k * 1.7; y0 = self.dog_y[k]
        x, y = X_DOG + 2.0 * math.cos(ph), y0 + 11.0 * math.sin(ph); ang = math.atan2(11.0 * math.cos(ph), -2.0 * math.sin(ph))
        n = math.floor((ph + math.pi / 2) / math.pi); s = 11.0 * (2 * n + (-1) ** n * math.sin(ph))          # gelaufene Strecke
        return x, y, ang, int(s / 1.5 * self.ND) % self.ND, (X_DOG, y0 + 10.4 * math.sin(ph - 0.10), self.ZC)

    def man(self, t):
        """Der Mann auf dem Weg: (Netz, Matrix, x) oder None. Geht, fasst an den Draht, steigt ueber Zaeune, kauert, rennt, klettert, faellt."""
        T = self.T
        if t < T["east"] or t > A0 + self.DUR + 0.5: return None
        place, tr, rz, ry = innen.place, innen.tr, innen.rz, innen.ry
        if t >= T_SHOT:                                                       # getroffen: kippt nach hinten vom Zaun, bleibt liegen
            v = (t - T_SHOT) / 0.9
            if v >= 1.0: return self.lie_m, tr(RX + 1.25, RY, 0.17) @ rz(math.pi + 0.25) @ ry(-math.pi / 2), RX
            th = (math.pi / 2) * ease(min(1.0, v * 1.2)); z = self.ZCL * (1 - min(1.0, v / 0.75) ** 2)
            return self.fall_m, tr(RX + 0.15 + 1.1 * min(1.0, v * 1.1), RY, z + 0.17 * math.sin(th)) @ rz(math.pi + 0.25 * v) @ ry(-th), RX
        if t >= T_ARR:                                                        # klettert, Griff um Griff
            k = (t - T_ARR) / (T_SHOT - T_ARR) * (len(CLIMB) - 1)           # Haende an den Draehten, Fuesse auf den Draehten, Koerper vor dem Zaun
            return self.climb_last[min(len(self.climb_last) - 1, int(k * self.NCL))], place(RX + D_ARR * (1 - ease(min(1.0, (t - T_ARR) / 0.22))), RY, 0.0, math.pi), RX
        x = float(np.interp(t, self.man_k[:, 0], self.man_k[:, 1])); x1 = float(np.interp(t + 0.05, self.man_k[:, 0], self.man_k[:, 1]))
        y = self.py(x); ang = math.atan2(self.py(x - 1.0) - y, -1.0)
        z = sum(h * math.exp(-((x - xf) / 0.45) ** 2) for xf, h in ((X_SIG, 2.05), (X_MINE0 + 3, 2.25), (X_MINE1 - 3, 2.25)))
        if z > 0.2: m = self.climb_m[int(t * 5) % 2]
        elif abs(x1 - x) < 1e-4: m = self.touch_m if x > 200 else self.kneel_m
        else:                                                                 # Phase aus der Gangtafel: Fuesse rutschen nicht
            i = min(len(self.g_t) - 1, max(0, int(round((t - self.g_t[0]) * 120.0))))
            m = self.gait[GAITS[self.g_gi[i]][0]][1][int(round(self.g_ph[i] * self.NG)) % self.NG]
        return m, place(x, y, z, ang), x

    ZCL = 1.25                                                                 # so hoch kommt er am letzten Zaun

    def cam(self, t):
        T = self.T; a = A0
        if t < a + 3.0:                                                        # von hoch oben (wie die Karte davor) hinunter auf den Streifen, dann kippen
            u = (t - a) / 3.0; dd = math.exp(mix(math.log(3600.0), math.log(520.0), ease(min(1.0, u * 1.25))))
            return Cam((mix(280.0, 290.0, ease(u)), 0, 2 * ease(u)), dd, 0, mix(89.4, 22.0, ramp(u, 0.30, 1.0)), 38.0)
        m = (X_MINE0 + X_MINE1) / 2; u = np.array([RX - GX, RY - GY]); u /= np.linalg.norm(u); az_u = math.degrees(math.atan2(u[0], u[1]))
        r_ = np.array([u[1], -u[0]]); a_ = math.radians(26.5); dv = u * math.cos(a_) - r_ * math.sin(a_)       # seitlich hinter dem Posten: Gewehr im Profil, der Mann am Zaun in der Tiefe
        tg0 = np.array([GX, GY]) + 3.6 * r_ - 3.6 * u + 12.0 * dv; tg1 = tg0 + 0.9 * dv
        K = [(a + 3.0, (290, 0, 2, 520, 0, 22)),
             (283.6, (432, -14, 3, 175, 30, 15)), (293.8, (374, -12, 3, 165, 8, 14)),
             (297.2, (X_SIG - 60, 0, 3, 330, -10, 17)), (300.6, (X_SIG + 3, -19, 1.5, 30, -50, 8)), (302.6, (X_SIG + 2, -18, 1.6, 34, -52, 9)),
             (304.8, (X_TOWER, 4, 6, 64, -50, 9)), (306.5, (X_TOWER, 8, 7, 56, -40, 8)), (307.7, (X_DOG - 1.2, -75, 0.7, 8.6, 62, 8)), (310.0, (X_DOG - 1.2, -75, 0.7, 7.6, 70, 7)),
             (311.4, (X_SAND - 2, -11, 0.5, 15, 28, 24)), (313.6, (X_SAND - 3, -11, 0.5, 13, 16, 22)), (315.6, (m, -34, 0, 70, 30, 26)),
             (320.8, (m - 10, -16, 0, 78, 44, 22)), (324.4, (X_LAST + 2, -20, 1.8, 26, -62, 7)),
             (328.4, (X_LAST + 3, -14, 1.8, 24, -82, 8)), (329.5, (RX + 5.5, RY - 0.6, 1.6, 12.5, -68, 5)), (330.4, (RX + 1.6, RY - 0.2, 1.7, 9.5, -64, 5)), (330.8, (RX + 1.5, RY - 0.1, 1.9, 9.2, -63, 5)),
             (330.8, (*tg0, 1.62, 12.0, az_u - 26.5, 0.6)), (333.6, (*tg1, 1.62, 12.0, az_u - 26.5, 0.6)),      # harter Schnitt: ueber die Schulter des Postens
             (337.6, (250, 20, 4, 470, 0, 19)), (A0 + 70.6, (225, 20, 4, 430, 0, 23))]
        c = campath(K, t); w = pulse(t, 306.8, 310.8, 0.9, 0.6)
        if w <= 0: return c
        x, y, *_ = self.dog(0, t)
        return Cam(c.target + np.array([0, w * (y - self.dog_y[0]), 0.0]), c.dist, c.az, c.el, c.fov)     # folgt dem Hund

    def frame(self, tt):
        t = tt + A0; cam = self.cam(t); self.draw3d(t, cam)
        return self.schrift(tt, t, cam)

    def flash(self, t):
        return pulse(t, T_SHOT, T_SHOT + 0.10, 0.02, 0.3)

    def draw3d(self, t, cam, path=True, hide=0.0):
        """Zeichnet das Modell zum Zeitpunkt t der Aufnahme (auch von anderen Szenen aus nutzbar; t > 348 = Ruhezustand).
        Der Abschnitt (2 x YW lang) wird in y aneinandergereiht: nah mit allem, fern vereinfacht, bis der Dunst alles schluckt."""
        R, T = self.R, self.T; d = cam.dist
        top = 1.0 - ramp(t, A0 + 1.3, A0 + 2.7)
        alarm = pulse(t, T["alarm"], T["towers"] + 0.3, 0.15, 0.6) * (0.55 + 0.45 * math.sin(t * 16))
        boom = pulse(t, T["fire"] + 1.6, T["fire"] + 2.6, 0.06, 0.8); fl = self.flash(t)
        mn = self.man(t); chase = pulse(t, T_RUN - 1.0, A0 + self.DUR, 0.8, 0.5)
        R.env.update(stars=1.0, sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), sunDir=(0.35, -0.55, 0.75))
        R.lights = [((X_TOWER, self.tower_y[1], 13.0), 60.0, (1.6 * alarm, 0.25 * alarm, 0.2 * alarm)),
                    ((X_ZONE0 - 40, -20, 8), 70.0, (0.55, 0.42, 0.26)),
                    ((X_LAST + 1, -20, 1.6), 30.0, (2.6 * boom, 1.6 * boom, 0.8 * boom)) if boom > 0 or chase <= 0 else ((RX + 2.5, RY - 1.0, 3.2), 13.0, tuple(c * chase for c in (0.62, 0.66, 0.80))),
                    ((GX - 1.0, GY + 0.6, 2.2), 14.0, tuple(c + 16.0 * fl for c in (0.5, 0.42, 0.3)))]
        R.hide = hide
        fogD = 0.9 / max(d * 10, 1400.0)
        R.begin(cam, fog=fogD, sky=1.0)
        # Kacheln: nn volle je Seite, dann vereinfachte, so weit man sehen kann (Dunst, Sichtweite, Blick nach unten)
        nn = 1 if d < 50 else 2 if d < 300 else 3
        ymax = min(4.2 / fogD, cam.far); dep = cam.el - cam.fov * 0.58
        if dep > 2.0: ymax = min(ymax, abs(cam.target[1]) + d + cam.eye[2] / math.tan(math.radians(dep)) * 1.5)
        nf = int(min(14, max(nn, math.ceil(ymax / (2 * YW) - 0.5))))
        tm = lambda k: np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * YW], [0, 0, 1, 0], [0, 0, 0, 1.0]])
        near = [tm(s * k) for k in range(1, nn + 1) for s in (-1, 1)]; far = [tm(s * k) for k in range(nn + 1, nf + 1) for s in (-1, 1)]; every = near + far
        def tiles_only(mesh, **kw):                                           # nur die Wiederholungen, nicht der mittlere Abschnitt
            R.tiles = []
            for Tm in every: R.draw(mesh, Tm, **kw)
            R.tiles = every
        AM = (1.0, 0.62, 0.18); T2 = T["every"]
        G = lambda a, b, k=0.5, fin=0.0: tuple(c * k * max(pulse(t, a, b, 0.3, 0.8), pulse(t, T2 + fin, T2 + fin + 2.2, 0.3, 1.2)) for c in AM)
        wide = d >= 300.0                                                     # Weitsicht: auch seitlich einzelne Baeume statt der Flaeche
        R.tiles = every; R.draw(self.ground); R.draw(self.skirt_out)
        if wide:
            R.tiles = near; R.draw(self.skirt_flat); R.draw(self.trees_x); R.tiles = []
            for Tm in far: R.draw(self.skirt_in, Tm)
        else: R.draw(self.skirt_in)
        R.tiles = near; R.draw(self.trees)
        R.tiles = []
        if top > 0.02: R.draw(self.trees_s, alpha=min(1.0, top * 1.6))
        for Tm in near: R.draw(self.trees_s, Tm)
        for Tm in far: R.draw(self.trees_lo, Tm)
        R.tiles = every
        R.draw(self.village, glow=tuple(max(a_, b_) for a_, b_ in zip(G(T["zone"], T["zone"] + 2.5, 0.22, 99), G(T["stranger"], T["stranger"] + 2.6, 0.30, 99)))); R.draw(self.markers)
        R.draw(self.p_sig, glow=G(T["fence"], T["touch"], 0.6, 0.0)); R.draw(self.p_mid, glow=G(T["mines"], T["mines"] + 2, 0.4, 1.2)); R.draw(self.p_last, glow=G(T["cones"], T["cones"] + 2.5, 0.6, 0.0))
        R.draw(self.towers, glow=G(T["towers"], T["dogs"] + 0.3, 0.45, 2.0)); R.draw(self.dogs, glow=G(T["dogs"] + 0.2, T["sand"], 0.5, 2.0))
        # Posten: stehen; einer legt an, schiesst (nur im mittleren Abschnitt, nur waehrend der Szene)
        act = T_RUN + 0.3 <= t < T["faces"] + 3.6; gl = G(T["shoot"], T["faces"], 0.22, 99)
        if act:
            tiles_only(self.guard0); tiles_only(self.guards); R.tiles = []
            ua = ramp(t, T["shoot"] + 0.15, T["shoot"] + 0.95) * (1 - ramp(t, T["faces"] + 1.6, T["faces"] + 2.6))
            kick = innen.tr(*(-0.07 * pulse(t, T_SHOT, T_SHOT + 0.16, 0.03, 0.12) * np.array([math.cos(self.g_ang + 0.4), math.sin(self.g_ang + 0.4), 0.0])))
            R.draw(self.aim_m[int(round(ua * (len(self.aim_m) - 1)))], kick @ self.GM, glow=gl); R.draw(self.guard_w, glow=gl)
        else: R.draw(self.guard0); R.draw(self.guards)
        R.tiles = []
        if mn is not None:
            m_, M_, mx = mn; k = self.mscale(t, M_[:3, 3], cam)
            R.draw(m_, M_ @ innen.sc(k, k, k), alpha=ramp(t, T["east"], T["east"] + 0.5), glow=tuple(c * (0.42 if t < T_SHOT else mix(0.42, 0.12, ramp(t, T_SHOT, T_SHOT + 1.5))) for c in AM))
        if act and t >= T_SHOT:
            dt = t - T_SHOT                                                  # Muendungsfeuer, Leuchtspur (laeuft in 0,1 s hinueber, glimmt nach)
            R.line(self.flash_lines, (1.0, 0.86, 0.55), 0.045, fl, 4.5, meters=True, add=True)
            R.line(self.shot_line, (1.0, 0.90, 0.60), 0.045, 1.0 if dt < 0.13 else 0.0, 3.6, meters=True, add=True, frm=max(0.0, dt / 0.10 - 0.30), to=min(0.999, dt / 0.10 + 0.02))
            R.line(self.shot_line, (1.0, 0.70, 0.35), 2.2, 0.55 * (1 - ramp(dt, 0.05, 0.7)), 2.5, add=True, to=min(0.999, dt / 0.10 + 0.02))
        # Hunde laufen an ihrer Laufanlage hin und her: Leine vom Halsband zum Ring am Drahtseil
        R.tiles = near
        for k in range(len(self.dog_y)):
            x, y, ang, idx, rg = self.dog(k, t)
            M = innen.place(x, y, 0.0, ang); R.draw(self.dog_m[idx], M, glow=G(T["dogs"] + 0.2, T["sand"], 0.10, 2.0)); R.draw(self.ring, innen.tr(*rg) @ innen.rx(math.pi / 2))
            col = (M @ np.array([0.36, 0, 0.80, 1.0]))[:3]; L = np.eye(4); L[:3, 0] = col - np.array(rg); L[:3, 3] = rg
            for Tm in [np.eye(4)] + near:
                R.lprog["VP"].write((cam.VP @ Tm @ L).T.astype("f4").tobytes()); R.tiles = []; R.line(self.leash, (0.80, 0.80, 0.82), 0.022, 0.95, 0.75, meters=True); R.tiles = near
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # Flaechen leuchten kurz auf: Sperrgebiet, 500-Meter-Streifen
        R.tiles = every
        az_ = max(pulse(t, T["zone"] + 0.2, T["zone"] + 2.6, 0.4, 0.9), pulse(t, T["stranger"] - 0.2, T["stranger"] + 2.4, 0.4, 0.9)); as_ = pulse(t, T["strip"], T["strip"] + 2.8, 0.4, 0.9)
        if az_ > 0: R.draw(self.q_zone, lit=0, tint=(1.0, 0.62, 0.18, 1), alpha=0.17 * az_)
        if as_ > 0: R.draw(self.q_strip, lit=0, tint=(1.0, 0.35, 0.22, 1), alpha=0.20 * as_)
        R.tiles = []
        ns = int(np.searchsorted(self.step_t, t, side="right")) if mn is not None else 0                   # jede Spur erscheint in dem Augenblick, in dem der Fuss dort aufsetzt
        if ns > 0: R.draw(self.steps, count=ns * 36, glow=tuple(c * 0.9 * (1 - 0.6 * ramp(t, T["mines"], T["mines"] + 2)) for c in AM))
        R.tiles = near
        R.line(self.road, (0.50, 0.47, 0.40), 5.0, 0.6, 0.5, meters=True)
        thin = 1.0 if d < 300 else 1.4
        hl = lambda a, b: 1.0 + 1.5 * pulse(t, a, b, 0.4, 0.8)
        R.tiles = every
        R.line(self.f_sig, (0.62, 0.66, 0.72), thin, 0.75, 0.5 * hl(T["fence"], T["towers"]))
        R.line(self.f_mid, (0.62, 0.66, 0.72), thin, 0.5, 0.5)
        R.line(self.f_last, (0.62, 0.66, 0.72), thin, 0.75, 0.5 * hl(T["cones"], T["guards"]))
        w = pulse(t, T["fence"] + 1.6, T["towers"] + 0.5, 0.5, 0.6)
        R.line(self.alarm_wire, AMBER, 2.0, 0.9 * w, 1.4 + 2.5 * alarm)
        R.line(self.dog_lines, (0.8, 0.8, 0.8), 1.2, 0.8, 0.6 * hl(T["dogs"], T["sand"]))
        R.tiles = near
        R.line(self.rake, (0.80, 0.76, 0.62), 0.05, 0.5, 0.35, meters=True)
        mp = ramp(t, T["mines"] - 0.1, T["mines"] + 1.2) * (1 - 0.75 * ramp(t, T["cones"], T["cones"] + 1.5))
        R.draw(self.mine_mesh, emis=mp * (1.6 + 0.8 * math.sin(t * 4.0)), tint=(0.25, 0.24, 0.22, 1 - min(1.0, mp * 1.5)))
        R.draw(self.cones, emis=1.0 + 4.0 * pulse(t, T["cones"] + 1.4, T["guards"], 0.4, 0.6))
        R.line(self.cone_wires, AMBER, 1.4, pulse(t, T["fire"], T["guards"], 0.5, 0.5), 1.6)
        R.line(self.shots, (1.0, 0.75, 0.4), 1.6, boom, 3.0, add=True)
        R.tiles = every
        R.line(self.border, RED, 3.2, 1.0, 2.2 * (0.8 + 0.2 * math.sin(t * 3.0)), depth=top < 0.5)
        R.tiles = []
        # gedachter Weg von Ost nach West (bis zu dem Mann)
        if path and mn is not None: R.line(self.path, AMBER, 2.6, 0.9 * ramp(t, T["east"], T["east"] + 0.6), 1.6, to=min(0.999, self.pfrac(mn[2])), dash=3.0, lift=0.0)
        if path:
            for k, ln in self.arrows: R.line(ln, (1.0, 0.86, 0.6), 3.0, ramp(t, (T["every"], 341.7, T["inward"] - 0.4)[k], (T["every"], 341.7, T["inward"] - 0.4)[k] + 0.7), 2.2, depth=False)
        R.tiles = []

    def schrift(self, tt, t, cam):
        R, T = self.R, self.T
        o = Overlay(cam)
        o.text((96, 80), "THE BORDER", "InterDisplay-Bold.otf", 44, TEXT, pulse(t, A0 + 0.3, T["zone"] - 0.3), "l", 1.0)
        a = pulse(t, A0 + 0.5, T["zone"] - 0.3)
        o.tag((X_ZONE0 + 60, 60, 0), "EAST GERMANY", a, 60, -120, 28)
        o.tag((-60, 60, 0), "WEST GERMANY", a, -60, -120, 28)
        def head(big, small, t0, t1, col=TEXT, ts=None):
            a = pulse(t, t0, t1, 0.4, 0.4)
            o.text((96, 80), big, "InterDisplay-Bold.otf", 42, col, a * 0.92, "l", 1.0)
            if small: o.text((96, 138), small, "Inter-SemiBold.otf", 20, TEXT_DIM, min(a, ramp(t, ts or t0, (ts or t0) + 0.4)), "l", 2.5)
        head("RESTRICTED ZONE", "5 KM DEEP", T["zone"], T["strip"] - 0.2, ts=285.6)
        head("THE STRIP", "500 M WIDE", T["strip"], T["fence"] - 0.1, ts=295.5)
        head("SIGNAL FENCE", None, T["fence"] + 0.5, T["towers"] - 0.2)
        head("WATCHTOWERS", None, T["towers"] + 0.4, T["dogs"] - 0.05)
        head("DOGS", "5 M LEASH · 100 M CABLE", T["dogs"], T["sand"] - 0.1, ts=307.7)
        head("RAKED SAND", None, T["sand"] + 0.3, T["mines"] - 0.2)
        o.picture("hund", t, T["dogs"] + 0.3, T["sand"] - 0.05, "l", 540, 200)
        o.picture("spuren", t, T["sand"] + 1.6, T["mines"] - 0.2, "l", 540, 200)
        head("MINES", None, T["mines"], T["cones"] - 0.2, RED)
        n = int(1_000_000 * ramp(t, T["million"], T["million"] + 2.4))
        a = pulse(t, T["million"], T["cones"] - 0.2)
        o.text((96, 134), ("MORE THAN " if n >= 1_000_000 else "") + f"{n:,}", "InterDisplay-Bold.otf", 34, TEXT, a, "l", 1.0)
        head("THE LAST FENCE", None, T["cones"] + 0.3, T["guards"] - 0.2)
        o.tag((X_LAST + 0.22, -18, 1.7), "TRIP WIRE", pulse(t, T["fire"], T["guards"] - 0.2), 120, -80, 26, AMBER)
        a = pulse(t, T["shoot"], T["faces"] - 0.1, 0.4, 0.4)                    # Schussszene: unveraendert
        o.text((96, 80), "GUARDS", "InterDisplay-Bold.otf", 54, RED, a, "l", 1.0); o.text((96, 146), "ALLOWED TO SHOOT", "Inter-SemiBold.otf", 22, TEXT_DIM, min(a, ramp(t, 331.6, 332.0)), "l", 2.5)
        a = ramp(t, T["faces"] + 3.4, T["faces"] + 4.2)
        o.tag((X_ZONE0 + 40, 0, 12), "EAST GERMANY", a, 0, -90, 28, dot=False)
        o.tag((-110, 0, 12), "WEST GERMANY", a, 0, -90, 28, dot=False)
        o.text((W / 2, 150), "EVERYTHING POINTS INWARD", "InterDisplay-Bold.otf", 52, AMBER, ramp(t, T["inward"], T["inward"] + 0.6), "m", 1.0)
        o.text((W / 2, 216), "AT THE COUNTRY'S OWN PEOPLE", "Inter-SemiBold.otf", 24, TEXT, ramp(t, 344.3, 344.9), "m", 3.0)
        if t >= T["every"]:
            for i, (x, s_, k) in enumerate(((X_ZONE1 + 115, "RESTRICTED ZONE", 2), (X_SIG, "SIGNAL FENCE", 0), (X_TOWER, "TOWERS", 2), (X_DOG, "DOGS", 2), (X_SAND, "SAND", 2),
                                            ((X_MINE0 + X_MINE1) / 2, "MINES", 1), (X_LAST, "LAST FENCE", 0), (0, "BORDER", 2))):
                t0 = (T["every"], 341.7, T["inward"] - 0.4)[k]; q = cam.px((x, 0, 30))
                if q: o.text((q[0], q[1] - 30 - 30 * (i % 2)), s_, "Inter-Bold.otf", 17, RED if x == 0 else TEXT, ramp(t, t0, t0 + 0.7), "m", 2.0)
        o.note("Schematic composite · not to scale · minefields and fence-mounted devices were usually on different stretches · figures are generic models", ramp(t, A0 + 2.0, A0 + 3.0))
        return R.end(o.im if o.used else None, bloom=1.0, fade=min(ramp(tt, 0, 0.6), 1 - ramp(tt, self.DUR - 0.5, self.DUR)))

if __name__ == "__main__":
    run(Grenze())
