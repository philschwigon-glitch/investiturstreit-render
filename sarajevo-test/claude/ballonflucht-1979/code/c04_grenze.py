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
TREE = (0.085, 0.17, 0.145)

def patches(x, y):
    """Muster aus Feldern und Waldstuecken im Sperrgebiet (in y periodisch)."""
    return np.sin(x / 90.0 + 1.3) * np.cos(y * 4 * KY) + 0.5 * np.sin(x / 40.0 + y * 7 * KY)

def skirt():
    """Fernes Land beiderseits des Modells (x ausserhalb des Baumbereichs): Wald als bucklige dunkle Flaeche, Felder flach.
    Damit laufen Wald und Land in der Aufsicht und zum Horizont weiter; in y periodisch wie alles andere."""
    g = Geo(); rng = np.random.default_rng(8)
    for x0, x1, st in ((-9000.0, -690.0, 30.0), (1140.0, 10000.0, 30.0)):
        xs = np.arange(x0, x1 + 0.1, st); ys = np.linspace(-YW, YW, 61); X, Y = np.meshgrid(xs, ys)
        F = np.ones_like(X) if x0 < 0 else np.clip((patches(X, Y) - 0.15) * 5.0 + 0.5, 0, 1)
        h = rng.normal(0, 1, X.shape); h[-1] = h[0]; c = rng.normal(0, 1, X.shape); c[-1] = c[0]
        Z = F * (10.0 + 2.5 * h) - 0.7 * (1 - F)
        C = F[..., None] * np.array(TREE) * 0.80 * (1 + 0.22 * c[..., None]) + (1 - F[..., None]) * np.array((0.27, 0.36, 0.31)) * (1 + 0.05 * c[..., None])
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
    g = Geo(); tan = (0.56, 0.40, 0.22); dk = (0.10, 0.085, 0.075); lt = (0.66, 0.52, 0.32)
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

def guard_fig(u=None, turn=0.0):
    """Grenzposten (allgemeine Figur, Blick +x). u = None: steht, Gewehr umgehaengt. u = 0..1: Gewehr vor dem Koerper -> im Anschlag.
    Gibt (Netz, Muendung, Schussrichtung) in Figurkoordinaten zurueck."""
    coat, legs = (0.33, 0.37, 0.30), (0.30, 0.34, 0.28); metal = (0.16, 0.16, 0.18); wood = (0.36, 0.22, 0.12)
    if u is None: kw = dict(arms=((0.06, 0.12), (0.10, 0.9)), turn=turn)
    else:
        m = lambda a, b: a + (b - a) * u
        kw = dict(arms=((m(0.95, 1.36), m(1.05, 0.22)), (m(0.35, 0.72), m(1.50, 1.55))), spread=m(-0.30, -0.50), turn=m(0.0, 0.30) + turn, lean=m(0.0, 0.10), nod=m(0.0, 0.06), step=m(0.0, 0.45))
    g = innen.figur(h=1.78, coat=coat, legs=legs, hair=(0.25, 0.22, 0.18), **kw); hands, head = g.hands, g.head
    hx = innen.tr(*head) @ innen.rz(kw.get("turn", 0.0))
    innen.add(g, Geo().revolve([(0.0, 0.085), (0.128, 0.085), (0.150, 0.150), (0.0, 0.165)], 12, (0.30, 0.34, 0.27)), hx)      # Schirmmuetze
    innen.add(g, Geo().box((0.06, -0.09, 0.082), (0.19, 0.09, 0.097), (0.07, 0.07, 0.07)), hx)
    g.box((-0.125, -0.20, 0.985), (0.125, 0.20, 1.035), (0.12, 0.10, 0.08))                                                 # Koppel
    if u is None:                                                                                                         # Gewehr auf dem Ruecken
        innen.limb(g, (-0.17, -0.14, 0.82), (-0.15, 0.10, 1.74), 0.016, 0.014, metal, 6); innen.limb(g, (-0.17, -0.14, 0.82), (-0.165, -0.07, 1.10), 0.034, 0.024, wood, 6)
        return g, None, None
    L_, R_ = np.array(hands[0]), np.array(hands[1]); d = L_ - R_; d[2] *= (1 - u); d[2] += 0.02 * u; d /= np.linalg.norm(d)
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

    T = dict(tip=276.4, east=279.8, zone=284.0, pass_=287.8, stranger=290.7, strip=294.4, fence=297.7, touch=301.1, alarm=302.3,
             towers=305.5, dogs=306.9, sand=310.0, mines=314.0, million=317.0, cones=321.2, fire=324.8, guards=329.0, shoot=331.0,
             faces=333.5, notout=337.8, every=340.5, inward=343.5)

    def __init__(self):
        self.R = R = Renderer(); rng = np.random.default_rng(11)
        g, (xs, ys, Z) = ground(); self.ground = R.mesh(g)
        self.gz = lambda x, y: 0.0
        # Wald an den Raendern
        tg = Geo(); col = (0.085, 0.17, 0.145)
        tg.revolve([(0.03, 0.0), (0.03, 0.22)], 5, (0.16, 0.13, 0.11), smooth=False)
        tg.revolve([(0.24, 0.18), (0.10, 0.55), (0.0, 0.62)], 7, col, smooth=False); tg.revolve([(0.17, 0.5), (0.0, 1.0)], 7, tuple(c * 1.12 for c in col), smooth=False)
        inst = []; south = []
        from scipy.ndimage import map_coordinates
        for _ in range(70000):
            x, y = rng.uniform(-700, 1150), rng.uniform(-YW, YW)
            if -34 < x < X_ZONE1 + 15: continue                               # der Streifen ist gerodet, auf ganzer Laenge
            nz_ = math.sin(x / 90.0 + 1.3) * math.cos(y / 70.0) + 0.5 * math.sin((x + y) / 40.0)
            if x > X_ZONE1 and nz_ < 0.15: continue                           # Sperrgebiet: Felder und Waldstuecke
            if ((x - 445) / 150.0) ** 2 + (y / 125.0) ** 2 < 1.0 + 0.25 * nz_: continue   # Dorf
            south.append(y < -110)
            z = map_coordinates(Z, [[(y - ys[0]) / 6.0], [(x - xs[0]) / 6.0]], order=1)[0]
            inst.append([x, y, z, rng.uniform(11, 19), *(rng.uniform(0.75, 1.25) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        inst = np.array(inst, np.float32); south = np.array(south[:len(inst)], bool) if len(south) == len(inst) else None
        self.trees = R.mesh(tg, inst[~south]); self.trees_s = R.mesh(tg, inst[south])       # Suedseite nur in der Aufsicht (sonst vor der Kamera)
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
        self.posts = R.mesh(Geo.__new__(Geo)) if False else None
        gg = Geo(); gg.p, gg.n, gg.c, gg.e = g3.p + g4.p, g3.n + g4.n, g3.c + g4.c, g3.e + g4.e
        self.p_sig, self.p_last, self.p_mid = R.mesh(g1), R.mesh(g2), R.mesh(gg)
        self.f_sig, self.f_last, self.f_mid = R.lines(l1), R.lines(l2), R.lines(l3 + l4)
        self.alarm_wire = R.lines([np.array([[X_SIG - 0.12, -YW, z], [X_SIG - 0.12, YW, z]], np.float32) for z in (0.25, 1.0, 1.95)])
        # Tuerme, Hunde, Laufleinen
        g = Geo(); self.tower_y = [-100.0, 10.0, 120.0, -380.0, 400.0, -660.0, 680.0]
        for y in self.tower_y: tower(g, X_TOWER, y, 9.0)
        self.towers = R.mesh(g); g = Geo()
        self.dog_y = [-75.0, 55.0, -335.0, 315.0, -595.0, 575.0]
        self.dog_m = [R.mesh(dog_geo(ph)) for ph in np.linspace(0, 2 * math.pi, 8, endpoint=False)]
        self.leash = R.lines([np.array([[0.36, 0, 0.92], [-2.6, 0, 0.82]], np.float32)])
        for y in self.dog_y:
            for yy in (y - 50, y + 50): g.box((X_DOG - 0.06, yy - 0.06, 0), (X_DOG + 0.06, yy + 0.06, 0.9), (0.5, 0.5, 0.5))
            g.box((X_DOG + 3.0, y - 12.7, 0), (X_DOG + 4.2, y - 11.3, 0.9), (0.36, 0.30, 0.24))        # Huette
        self.dogs = R.mesh(g)
        # Laufanlage: 100 m Drahtseil, 5 m Leine (Berliner Zeitung; Hoehe des Seils angenommen)
        self.dog_lines = R.lines([np.array([[X_DOG, y - 50, 0.8], [X_DOG, y + 50, 0.8]], np.float32) for y in self.dog_y])
        # Fussspuren im Sand, Flaechen zum Aufleuchten (Sperrgebiet, Streifen), Fluechtender am letzten Zaun, zielender Posten
        g = Geo(); self.n_steps = 9
        for k in range(self.n_steps):
            x = X_SAND + 3.2 - k * 0.8; y = -12.0 + (0.16 if k % 2 else -0.16)
            g.box((x - 0.15, y - 0.055, 0.115), (x + 0.15, y + 0.055, 0.135), (0.18, 0.15, 0.10))
        self.steps = R.mesh(g)
        q = lambda x0, x1: Geo().quads([[(x0, -YW, 0.6), (x1, -YW, 0.6), (x1, YW, 0.6), (x0, YW, 0.6)]], (1, 1, 1))
        self.q_zone, self.q_strip = R.mesh(q(X_ZONE1, X_ZONE0)), R.mesh(q(0.0, X_SIG))
        g = Geo(); sub = Geo(); mo.person(sub, 0.001, 0.0, 1.74, (0.30, 0.32, 0.42), (0.25, 0.25, 0.28), (0.20, 0.16, 0.12), 0, z=0); mo._put(g, sub, X_LAST + 1.0, -2.0, 0.7, math.pi); self.runner = R.mesh(g)
        self.runner_arms = R.lines([np.array([[X_LAST + 0.85, -2.2, 2.1], [X_LAST + 0.3, -2.25, 2.95]], np.float32), np.array([[X_LAST + 0.85, -1.8, 2.1], [X_LAST + 0.3, -1.75, 2.85]], np.float32)])
        gx, gy = X_LAST + 16.0, -8.0; ang = math.atan2(-2.0 - gy, X_LAST + 1.1 - gx)
        g = Geo(); sub = Geo(); mo.person(sub, 0.001, 0.0, 1.78, (0.33, 0.37, 0.30), (0.30, 0.34, 0.28), (0.25, 0.28, 0.22), 0, z=0); mo._put(g, sub, gx, gy, 0, ang); self.guard_aim = R.mesh(g)
        e = np.array([math.cos(ang), math.sin(ang), 0.0]); p0 = np.array([gx, gy, 1.45]) + e * 0.15
        self.rifle_aim = R.lines([np.stack([p0 - e * 0.25, p0 + e * 0.95]).astype(np.float32)]); self.muzzle = p0 + e * 0.95
        self.shot_line = R.lines([np.stack([self.muzzle, self.muzzle + e * 14.3]).astype(np.float32)])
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
        # Posten
        g = Geo()
        parts = []
        for gx, gy in ((X_LAST + 16, -8), (X_LAST + 17.2, -6.4)):          # Blick nach Osten, ins eigene Land
            g = Geo(); mo.person(g, 0.001, 0.0, 1.78, (0.33, 0.37, 0.30), (0.30, 0.34, 0.28), (0.25, 0.28, 0.22), 0, z=0)
            d = g.data(); d[:, 0] += gx; d[:, 1] += gy; parts.append(d)
        self.guards = R.mesh(parts[1]); self.guard0 = R.mesh(parts[0])
        self.rifles = R.lines([np.array([[X_LAST + 16 - 0.25, -8 + 0.1, 1.0], [X_LAST + 16 - 0.05, -8 - 0.25, 1.75]], np.float32)])
        # Grenzlinie und Grenzpfaehle
        self.border = R.lines([np.array([[0, -YW - 230, 0.6], [0, YW + 230, 0.6]], np.float32)])
        g = Geo()
        for y in np.arange(-YW, YW + 1, 150.0):
            for k in range(6):
                c = ((0.1, 0.1, 0.1), (0.75, 0.15, 0.12), (0.85, 0.70, 0.15))[k % 3]
                g.box((3.0 - 0.09, y - 0.09, k * 0.3), (3.0 + 0.09, y + 0.09, k * 0.3 + 0.3), c)
        self.markers = R.mesh(g)
        # Weg des Fluechtenden (gedacht) und Pfeile "nach innen"
        self.path = R.lines([np.array([[x, -30.0 + 6 * math.sin(x / 40.0), 0.5] for x in np.arange(X_ZONE0 + 30, -40, -4.0)], np.float32)])
        arr = []
        for x in (X_SIG, X_TOWER, X_DOG, X_SAND, (X_MINE0 + X_MINE1) / 2 + 6, X_LAST):
            arr.append(np.array([[x + 2, 0, 16], [x + 26, 0, 16]], np.float32))
            arr.append(np.array([[x + 19, 0, 19.5], [x + 26, 0, 16], [x + 19, 0, 12.5]], np.float32))
        self.arrows = R.lines(arr)
        self.beam = None

    def cam(self, t):
        T = self.T; a = A0
        K = [(a, (280, 0, 0, 1100, 0, 89.4)), (279.4, (290, 0, 2, 520, 0, 22)),
             (283.6, (X_ZONE0 - 70, -10, 3, 170, 30, 15)), (293.8, (X_ZONE1 + 70, -10, 3, 170, 8, 14)),
             (297.2, (X_SIG - 60, 0, 3, 330, -10, 17)), (301.0, (X_SIG + 4, -8, 1.6, 42, -52, 9)),
             (304.6, (X_TOWER, 4, 6, 64, -50, 9)), (306.5, (X_TOWER, 8, 7, 56, -40, 8)), (308.0, (X_DOG - 3, -75, 0.7, 11, 62, 9)), (310.0, (X_DOG - 3, -75, 0.7, 9.5, 70, 8)),
             (311.4, (X_SAND - 3, -10, 0.3, 15, 28, 24)), (313.6, (X_SAND - 3, -10, 0.3, 13, 16, 22)), (317.2, ((X_MINE0 + X_MINE1) / 2, -40, 0, 75, 30, 26)),
             (320.8, ((X_MINE0 + X_MINE1) / 2 - 10, -20, 0, 80, 44, 22)), (324.4, (X_LAST + 2, -20, 1.8, 26, -62, 7)),
             (328.6, (X_LAST + 3, -14, 1.8, 24, -82, 8)), (330.2, (X_LAST + 9.5, -5, 1.5, 17, -10, 6)), (333.2, (X_LAST + 10.0, -5, 1.5, 16.5, -6, 6)),
             (337.4, (250, 20, 4, 470, 0, 19)), (A0 + 70.6, (225, 20, 4, 430, 0, 23))]
        c = campath(K, t); w = pulse(t, 307.0, 310.8, 0.9, 0.6)
        if w <= 0: return c
        return Cam(c.target + np.array([0, w * 11.0 * math.sin(t * 0.55), 0.0]), c.dist, c.az, c.el, c.fov)     # folgt dem Hund

    def frame(self, tt):
        t = tt + A0; cam = self.cam(t); self.draw3d(t, cam)
        return self.schrift(tt, t, cam)

    def flash(self, t):
        return pulse(t, self.T["shoot"] + 1.0, self.T["shoot"] + 1.08, 0.02, 0.3)

    def draw3d(self, t, cam, path=True, hide=0.0):
        """Zeichnet das Modell zum Zeitpunkt t der Aufnahme (auch von anderen Szenen aus nutzbar)."""
        R, T = self.R, self.T; d = cam.dist
        top = 1.0 - ramp(t, A0 + 0.6, A0 + 2.6)
        alarm = pulse(t, T["alarm"], T["towers"] + 0.3, 0.15, 0.6) * (0.55 + 0.45 * math.sin(t * 16))
        boom = pulse(t, T["fire"] + 1.6, T["fire"] + 2.6, 0.06, 0.8)
        R.env.update(stars=1.0, sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), sunDir=(0.35, -0.55, 0.75))
        R.lights = [((X_TOWER, self.tower_y[1], 13.0), 60.0, (1.6 * alarm, 0.25 * alarm, 0.2 * alarm)),
                    ((X_ZONE0 - 40, -20, 8), 70.0, (0.55, 0.42, 0.26)), ((X_LAST + 1, -20, 1.6), 30.0, (2.6 * boom, 1.6 * boom, 0.8 * boom)),
                    ((X_LAST + 15, -8, 2.2), 14.0, tuple(c + 14.0 * self.flash(t) for c in (0.5, 0.42, 0.3)))]
        R.hide = hide
        R.begin(cam, fog=0.9 / max(d * 13, 1400.0), sky=1.0)
        R.tiles = [np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * YW], [0, 0, 1, 0], [0, 0, 0, 1.0]]) for k in ((-1, 1) if d < 50 else (-1, 1, -2, 2) if d < 300 else (-1, 1, -2, 2, -3, 3, -4, 4))]
        AM = (1.0, 0.62, 0.18); T2 = T["every"]
        G = lambda a, b, k=0.5, fin=0.0: tuple(c * k * max(pulse(t, a, b, 0.3, 0.8), pulse(t, T2 + fin, T2 + fin + 2.2, 0.3, 1.2)) for c in AM)
        R.draw(self.ground); R.draw(self.trees)
        tl = R.tiles; R.tiles = []
        if top > 0.02: R.draw(self.trees_s, alpha=min(1.0, top * 1.6))
        for Tm in tl: R.draw(self.trees_s, Tm)
        R.tiles = tl
        R.draw(self.village, glow=G(T["zone"], T["zone"] + 2.5, 0.22, 99)); R.draw(self.markers)
        R.draw(self.p_sig, glow=G(T["fence"], T["touch"], 0.6, 0.0)); R.draw(self.p_mid, glow=G(T["mines"], T["mines"] + 2, 0.4, 1.2)); R.draw(self.p_last, glow=G(T["cones"], T["cones"] + 2.5, 0.6, 0.4))
        R.draw(self.towers, glow=G(T["towers"], T["dogs"] + 0.3, 0.45, 0.2)); R.draw(self.dogs, glow=G(T["dogs"] + 0.2, T["sand"], 0.5, 0.2))
        R.draw(self.guards, glow=G(T["guards"] + 1.6, T["faces"], 0.4, 99))
        aim = t >= T["guards"] + 1.3 and t < T["faces"] + 3.0
        R.draw(self.guard_aim if aim else self.guard0, glow=G(T["guards"] + 1.6, T["faces"], 0.4, 99))
        if T["guards"] - 0.4 < t < T["faces"] + 3.0:
            R.draw(self.runner, glow=tuple(c * 0.5 for c in AM)); R.line(self.runner_arms, (0.30, 0.32, 0.42), 0.09, 1.0, 0.8, meters=True)
        if aim:
            R.line(self.rifle_aim, (0.55, 0.55, 0.58), 0.07, 1.0, 1.0, meters=True); R.line(self.shot_line, (1.0, 0.85, 0.5), 3.4, self.flash(t), 4.0, add=True)
        # Hunde laufen an ihrer Laufleine hin und her
        for k, y in enumerate(self.dog_y):
            ph = t * 0.55 + k * 1.7; yy = y + 11.0 * math.sin(ph); fw = 1.0 if math.cos(ph) >= 0 else -1.0
            M = np.eye(4); M[:2, 0] = (0, fw); M[:2, 1] = (-fw, 0); M[:3, 3] = (X_DOG, yy, 0.0)
            R.draw(self.dog_m[int(t * 9 + k * 3) % 8], M, glow=G(T["dogs"] + 0.2, T["sand"], 0.10, 0.2))
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes()); R.line(self.leash, (0.8, 0.8, 0.8), 1.4, 0.9, 0.7); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # Flaechen leuchten kurz auf: Sperrgebiet, 500-Meter-Streifen
        az_ = max(pulse(t, T["zone"] + 0.2, T["zone"] + 2.6, 0.4, 0.9), pulse(t, T["stranger"] - 0.2, T["stranger"] + 2.4, 0.4, 0.9)); as_ = pulse(t, T["strip"], T["strip"] + 2.8, 0.4, 0.9)
        if az_ > 0: R.draw(self.q_zone, lit=0, tint=(1.0, 0.62, 0.18, 1), alpha=0.17 * az_)
        if as_ > 0: R.draw(self.q_strip, lit=0, tint=(1.0, 0.35, 0.22, 1), alpha=0.20 * as_)
        ns = int(self.n_steps * ramp(t, T["sand"] + 0.9, T["sand"] + 3.0))
        if ns > 0: R.draw(self.steps, count=ns * 36, glow=tuple(c * 0.9 for c in AM))
        R.line(self.road, (0.50, 0.47, 0.40), 5.0, 0.6, 0.5, meters=True)
        thin = 1.0 if d < 300 else 1.4
        hl = lambda a, b: 1.0 + 2.2 * pulse(t, a, b, 0.4, 0.8)
        R.line(self.f_sig, (0.62, 0.66, 0.72), thin, 0.75, 0.5 * hl(T["fence"], T["towers"]))
        R.line(self.f_mid, (0.62, 0.66, 0.72), thin, 0.5, 0.5)
        R.line(self.f_last, (0.62, 0.66, 0.72), thin, 0.75, 0.5 * hl(T["cones"], T["guards"]))
        w = pulse(t, T["fence"] + 1.6, T["towers"] + 0.5, 0.5, 0.6)
        R.line(self.alarm_wire, AMBER, 2.0, 0.9 * w, 1.4 + 2.5 * alarm)
        R.line(self.dog_lines, (0.8, 0.8, 0.8), 1.2, 0.8, 0.6 * hl(T["dogs"], T["sand"]))
        R.line(self.rake, (0.80, 0.76, 0.62), 0.05, 0.5, 0.35, meters=True)
        mp = ramp(t, T["mines"] - 0.3, T["mines"] + 1.2) * (1 - 0.75 * ramp(t, T["cones"], T["cones"] + 1.5))
        R.draw(self.mine_mesh, emis=mp * (1.6 + 0.8 * math.sin(t * 4.0)), tint=(0.25, 0.24, 0.22, 1 - min(1.0, mp * 1.5)))
        R.draw(self.cones, emis=1.0 + 4.0 * pulse(t, T["cones"], T["guards"], 0.4, 0.6))
        R.line(self.cone_wires, AMBER, 1.4, pulse(t, T["cones"] + 2.6, T["guards"], 0.5, 0.5), 1.6)
        R.line(self.shots, (1.0, 0.75, 0.4), 1.6, boom, 3.0, add=True)
        if not aim: R.line(self.rifles, (0.2, 0.2, 0.2), 0.05, 1.0, 1.0, meters=True)
        R.line(self.border, RED, 3.2, 1.0, 2.2 * (0.8 + 0.2 * math.sin(t * 3.0)), depth=top < 0.5)
        # gedachter Weg von Ost nach West
        prog = np.interp(t, [T["east"], T["zone"], T["strip"], T["fence"], T["towers"], T["mines"], T["cones"], T["guards"], T["faces"]],
                         [0.0, 0.10, 0.38, 0.43, 0.50, 0.66, 0.80, 0.86, 0.90])
        if path: R.line(self.path, AMBER, 2.6, 0.9, 1.6, to=prog, dash=3.0, lift=0.0)
        inw = ramp(t, T["every"], T["every"] + 1.5)
        if path: R.line(self.arrows, (1.0, 0.86, 0.6), 3.0, inw, 2.2, to=1.0, depth=False)
        R.tiles = []

    def schrift(self, tt, t, cam):
        R, T = self.R, self.T
        o = Overlay(cam)
        o.text((96, 80), "THE BORDER", "InterDisplay-Bold.otf", 56, TEXT, pulse(t, A0 + 0.3, T["zone"] - 0.3), "l", 1.0)
        o.text((96, 146), "FROM EAST TO WEST", "Inter-SemiBold.otf", 22, AMBER, pulse(t, T["east"], T["zone"] - 0.3), "l", 3.0)
        a = pulse(t, A0 + 2.4, T["zone"] - 0.3)
        o.tag((X_ZONE0 + 60, 60, 0), "EAST GERMANY", a, 60, -120, 28, sub="you start here")
        o.tag((-60, 60, 0), "WEST GERMANY", a, -60, -120, 28)
        def head(big, small, t0, t1, col=TEXT):
            a = pulse(t, t0, t1, 0.4, 0.4)
            o.text((96, 80), big, "InterDisplay-Bold.otf", 54, col, a, "l", 1.0)
            if small: o.text((96, 146), small, "Inter-SemiBold.otf", 22, TEXT_DIM, a, "l", 2.5)
        head("RESTRICTED ZONE", "5 KM DEEP", T["zone"], T["strip"] - 0.2)
        o.tag((X_ZONE0 - 2, -6, 1.3), "SPECIAL PASS ONLY", pulse(t, T["pass_"], T["strip"] - 0.2), -120, -110, 26)
        o.tag((X_ZONE1 + 110, 30, 7), "STRANGERS ARE REPORTED", pulse(t, T["stranger"], T["strip"] - 0.2), 110, -120, 26, AMBER)
        head("THE STRIP", "500 M WIDE", T["strip"], T["fence"] - 0.1)
        head("SIGNAL FENCE", "A WIRE RUNS ALONG IT", T["fence"], T["towers"] - 0.2)
        o.tag((X_SIG - 0.12, -6, 1.8), "TOUCH THE WIRE …", pulse(t, T["touch"], T["towers"] - 0.2), -130, -90, 26, AMBER)
        o.tag((X_TOWER, self.tower_y[1], 13.0), "… ALARM IN THE TOWER", pulse(t, T["alarm"], T["towers"] + 0.2), 110, -70, 26, RED)
        head("WATCHTOWERS", None, T["towers"], T["dogs"] - 0.05)
        head("DOGS", "5 M LEASH · 100 M CABLE", T["dogs"], T["sand"] - 0.1)
        head("RAKED SAND", "SHOWS EVERY FOOTPRINT", T["sand"], T["mines"] - 0.2)
        o.picture("hund", t, T["dogs"] + 0.3, T["sand"] - 0.05, "l", 540, 200)
        o.picture("spuren", t, T["sand"] + 0.1, T["mines"] - 0.2, "l", 540, 200)
        head("MINES", None, T["mines"], T["cones"] - 0.2, RED)
        n = int(1_000_000 * ramp(t, T["million"] - 0.4, T["million"] + 2.6))
        a = pulse(t, T["million"] - 0.4, T["cones"] - 0.2)
        o.text((96, 146), ("MORE THAN " if n >= 1_000_000 else "") + f"{n:,}", "InterDisplay-Bold.otf", 40, TEXT, a, "l", 1.0)
        o.text((96, 196), "BURIED ALONG THIS BORDER", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        head("THE LAST FENCE", "SMALL METAL CONES", T["cones"], T["guards"] - 0.2)
        o.tag((X_LAST + 0.22, -18, 1.7), "TRIP WIRE", pulse(t, T["fire"] - 1.0, T["guards"] - 0.2), 120, -80, 26, AMBER)
        o.tag((X_LAST + 0.3, -24 + 0.2, 1.6), "SHRAPNEL FROM THE SIDE", pulse(t, T["fire"] + 1.6, T["guards"] - 0.2), -110, 90, 26, RED)
        head("GUARDS", "ALLOWED TO SHOOT", T["guards"], T["faces"] - 0.2, RED)
        a = ramp(t, T["faces"] + 2.4, T["faces"] + 3.2)
        o.tag((X_ZONE0 + 40, 0, 12), "EAST GERMANY", a, 0, -90, 28, dot=False)
        o.tag((-110, 0, 12), "WEST GERMANY", a, 0, -90, 28, dot=False)
        o.text((W / 2, 150), "WHICH WAY DOES IT FACE?", "InterDisplay-Bold.otf", 52, TEXT, pulse(t, T["faces"] + 0.3, T["every"] - 0.2), "m", 1.0)
        o.text((W / 2, 150), "EVERYTHING POINTS INWARD", "InterDisplay-Bold.otf", 52, AMBER, ramp(t, T["every"] + 0.6, T["every"] + 1.4), "m", 1.0)
        o.text((W / 2, 216), "AT THE COUNTRY'S OWN PEOPLE", "Inter-SemiBold.otf", 24, TEXT, ramp(t, T["inward"], T["inward"] + 0.6), "m", 3.0)
        a = ramp(t, T["inward"] + 0.3, T["inward"] + 1.2)
        if a > 0:
            for i, (x, s_) in enumerate(((X_ZONE1 + 115, "RESTRICTED ZONE"), (X_SIG, "SIGNAL FENCE"), (X_TOWER, "TOWERS"), (X_DOG, "DOGS"), (X_SAND, "SAND"),
                                         ((X_MINE0 + X_MINE1) / 2, "MINES"), (X_LAST, "LAST FENCE"), (0, "BORDER"))):
                q = cam.px((x, 0, 30))
                if q: o.text((q[0], q[1] - 30 - 30 * (i % 2)), s_, "Inter-Bold.otf", 17, RED if x == 0 else TEXT, a, "m", 2.0)
        o.note("Schematic composite · not to scale · minefields and fence-mounted devices were usually on different stretches", ramp(t, A0 + 2.0, A0 + 3.0))
        return R.end(o.im if o.used else None, bloom=1.0, fade=min(ramp(tt, 0, 0.6), 1 - ramp(tt, self.DUR - 0.5, self.DUR)))

if __name__ == "__main__":
    run(Grenze())
