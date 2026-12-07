"""Die Grenze im Querschnitt (4:36-5:47 der Aufnahme) – Probe. Schematisches Modell, nicht massstaeblich:
die Reihenfolge folgt dem Sprechertext; Aufbau und Abstaende wechselten je Abschnitt und Jahr.
x: Abstand von der Grenzlinie (0), Osten = +x. Blick meist von Sueden (Kamera bei -y)."""
import math, sys, os
import numpy as np
import moderngl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo

A0 = 276.4                      # Beginn in der Aufnahme
X_ZONE0, X_ZONE1 = 560.0, 330.0 # Sperrgebiet (steht fuer 5 km)
X_SIG = 300.0                   # Signalzaun
X_TOWER, X_DOG, X_SAND = 262.0, 225.0, 180.0
X_MINE0, X_MINE1 = 131.0, 108.0   # Minenfeld: 23 m breit, drei Reihen, zwischen zwei Zaeunen
X_LAST = 60.0                   # letzter Zaun mit Selbstschussanlagen
YW = 150.0                      # halbe Breite des Streifens

def ground():
    g = Geo(); rng = np.random.default_rng(5)
    xs = np.arange(-900, 1300.1, 6.0); ys = np.arange(-YW - 700, YW + 700.1, 6.0)
    X, Y = np.meshgrid(xs, ys)
    from scipy.ndimage import gaussian_filter
    Z = gaussian_filter(rng.normal(0, 1, X.shape), 6) * 5.0
    flat = np.clip((np.abs(Y) - YW) / 120.0, 0, 1)                       # im Streifen eben, aussen huegelig
    Z = Z * (0.15 + 0.85 * flat) + flat * 6.0
    C = np.zeros(X.shape + (3,), np.float32); C[:] = (0.27, 0.36, 0.31)
    nz = gaussian_filter(rng.normal(0, 1, X.shape), 1.0)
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

def dog(g, x, y, ang=0.0):
    b = Geo(); col = (0.34, 0.26, 0.18)
    b.box((-0.45, -0.14, 0.38), (0.40, 0.14, 0.70), col)
    b.box((0.35, -0.11, 0.60), (0.70, 0.11, 0.90), col); b.box((0.66, -0.07, 0.62), (0.92, 0.07, 0.78), (0.20, 0.16, 0.12))
    b.box((0.40, -0.10, 0.90), (0.48, -0.04, 1.02), col); b.box((0.40, 0.04, 0.90), (0.48, 0.10, 1.02), col)
    for lx in (-0.38, 0.30):
        for ly in (-0.12, 0.06): b.box((lx, ly, 0), (lx + 0.09, ly + 0.07, 0.40), col)
    b.box((-0.62, -0.03, 0.55), (-0.45, 0.03, 0.62), col)
    mo._put(g, b, x, y, 0, ang)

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
        inst = []
        for _ in range(26000):
            x, y = rng.uniform(-600, 1000), rng.uniform(-YW - 230, YW + 520)
            if y < YW + 12 and x < X_ZONE1 + 15: continue                      # Streifen ist gerodet; Kameraseite (Sueden) frei
            if y < -110: continue
            if x > X_ZONE1 and abs(y) < 95 and X_ZONE1 + 20 < x < X_ZONE0 - 10: continue   # Dorf
            if -30 < x < 0 and abs(y) < YW: continue
            from scipy.ndimage import map_coordinates
            z = map_coordinates(Z, [[(y - ys[0]) / 6.0], [(x - xs[0]) / 6.0]], order=1)[0]
            inst.append([x, y, z, rng.uniform(11, 19), *(rng.uniform(0.75, 1.25) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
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
        g = Geo(); self.tower_y = [-100.0, 10.0, 120.0]
        for y in self.tower_y: tower(g, X_TOWER, y, 9.0)
        self.towers = R.mesh(g); g = Geo()
        self.dog_y = [-75.0, 55.0]
        for y in self.dog_y:
            dog(g, X_DOG, y, math.pi / 2)
            for yy in (y - 50, y + 50): g.box((X_DOG - 0.06, yy - 0.06, 0), (X_DOG + 0.06, yy + 0.06, 0.9), (0.5, 0.5, 0.5))
            g.box((X_DOG + 3.0, y - 12.7, 0), (X_DOG + 4.2, y - 11.3, 0.9), (0.36, 0.30, 0.24))        # Huette
        self.dogs = R.mesh(g)
        # Laufanlage: 100 m Drahtseil, 5 m Leine (Berliner Zeitung; Hoehe des Seils angenommen)
        self.dog_lines = R.lines([np.array([[X_DOG, y - 50, 0.8], [X_DOG, y + 50, 0.8]], np.float32) for y in self.dog_y] +
                                 [np.array([[X_DOG, y - 4.0, 0.8], [X_DOG, y + 0.4, 0.75]], np.float32) for y in self.dog_y])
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
        self.guards = R.mesh(np.concatenate(parts))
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
             (304.6, (X_TOWER, 4, 6, 64, -50, 9)), (306.5, (X_TOWER, 8, 7, 56, -40, 8)), (308.0, (X_DOG, -75, 0.8, 13, 38, 9)), (310.0, (X_DOG, -74, 0.8, 11, 52, 8)),
             (313.6, (X_SAND, -12, 0.5, 40, 15, 20)), (317.2, ((X_MINE0 + X_MINE1) / 2, -40, 0, 75, 30, 26)),
             (320.8, ((X_MINE0 + X_MINE1) / 2 - 10, -20, 0, 80, 44, 22)), (324.4, (X_LAST + 2, -20, 1.8, 26, -62, 7)),
             (328.6, (X_LAST + 3, -14, 1.8, 24, -82, 8)), (332.8, (X_LAST + 14, -8, 1.4, 20, -55, 8)),
             (337.4, (250, 20, 4, 470, 0, 19)), (A0 + 70.6, (225, 20, 4, 430, 0, 23))]
        return campath(K, t)

    def frame(self, tt):
        t = tt + A0; cam = self.cam(t); self.draw3d(t, cam)
        return self.schrift(tt, t, cam)

    def draw3d(self, t, cam, path=True, hide=0.0):
        """Zeichnet das Modell zum Zeitpunkt t der Aufnahme (auch von anderen Szenen aus nutzbar)."""
        R, T = self.R, self.T; d = cam.dist
        top = 1.0 - ramp(t, A0 + 0.6, A0 + 2.6)
        alarm = pulse(t, T["alarm"], T["towers"] + 0.3, 0.15, 0.6) * (0.55 + 0.45 * math.sin(t * 16))
        boom = pulse(t, T["fire"] + 1.6, T["fire"] + 2.6, 0.06, 0.8)
        R.env.update(stars=1.0, sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), sunDir=(0.35, -0.55, 0.75))
        R.lights = [((X_TOWER, self.tower_y[1], 13.0), 60.0, (1.6 * alarm, 0.25 * alarm, 0.2 * alarm)),
                    ((X_ZONE0 - 40, -20, 8), 70.0, (0.55, 0.42, 0.26)), ((X_LAST + 1, -20, 1.6), 30.0, (2.6 * boom, 1.6 * boom, 0.8 * boom)),
                    ((X_LAST + 16, -8, 3.0), 12.0, (0.5, 0.42, 0.3))]
        R.hide = hide
        R.begin(cam, fog=0.9 / max(d * 13, 1400.0), sky=1.0)
        AM = (1.0, 0.62, 0.18); T2 = T["every"]
        G = lambda a, b, k=0.5, fin=0.0: tuple(c * k * max(pulse(t, a, b, 0.3, 0.8), pulse(t, T2 + fin, T2 + fin + 2.2, 0.3, 1.2)) for c in AM)
        R.draw(self.ground); R.draw(self.trees); R.draw(self.village, glow=G(T["zone"], T["zone"] + 2.5, 0.22, 99)); R.draw(self.markers)
        R.draw(self.p_sig, glow=G(T["fence"], T["touch"], 0.6, 0.0)); R.draw(self.p_mid, glow=G(T["mines"], T["mines"] + 2, 0.4, 1.2)); R.draw(self.p_last, glow=G(T["cones"], T["cones"] + 2.5, 0.6, 0.4))
        R.draw(self.towers, glow=G(T["towers"], T["dogs"] + 0.3, 0.45, 0.2)); R.draw(self.dogs, glow=G(T["dogs"] + 0.2, T["sand"], 0.5, 0.2))
        R.draw(self.guards, glow=G(T["guards"] + 1.6, T["faces"], 0.4, 99))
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
        R.line(self.rifles, (0.2, 0.2, 0.2), 0.05, 1.0, 1.0, meters=True)
        R.line(self.border, RED, 3.2, 1.0, 2.2 * (0.8 + 0.2 * math.sin(t * 3.0)), depth=top < 0.5)
        # gedachter Weg von Ost nach West
        prog = np.interp(t, [T["east"], T["zone"], T["strip"], T["fence"], T["towers"], T["mines"], T["cones"], T["guards"], T["faces"]],
                         [0.0, 0.10, 0.38, 0.43, 0.50, 0.66, 0.80, 0.86, 0.90])
        if path: R.line(self.path, AMBER, 2.6, 0.9, 1.6, to=prog, dash=3.0, lift=0.0)
        inw = ramp(t, T["every"], T["every"] + 1.5)
        if path: R.line(self.arrows, (1.0, 0.86, 0.6), 3.0, inw, 2.2, to=1.0, depth=False)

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
