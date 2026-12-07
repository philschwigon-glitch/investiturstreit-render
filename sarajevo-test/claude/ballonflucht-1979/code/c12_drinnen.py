"""Mitten im Grenzstreifen (15:23-16:33 der Aufnahme): die Familie steht 180 m vor der Grenze, vor ihr die Minen,
hinter ihr Tuerme, Signalzaun und Sperrgebiet; der Weg zurueck – geduckt, im Dunkeln, Suchscheinwerfer, Streife.
Nutzt das schematische Grenzmodell aus c04 (draw3d reiht es endlos aneinander; nicht massstaeblich). Wie es am Landeplatz
wirklich aussah, ist hier nicht belegt: Weg, Haltungen, Scheinwerfer und Streife sind Sinnbilder (im Bild gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
from c04_grenze import Grenze, X_ZONE0, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_SAND, X_MINE0, X_MINE1, X_LAST, YW

A0, A1 = 923.3, 993.0
C_AHEAD, C_BEHIND, C_BACK, C_MINE, C_WIRE, C_NEAR, C_GLOW = 935.0, 946.7, 960.5, 972.4, 974.8, 979.8, 984.7
CUTS = (C_AHEAD, C_BEHIND, C_BACK, C_MINE, C_WIRE, C_NEAR, C_GLOW)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
FX, FY = 196.0, 200.0                            # Standort der Familie im Modell: zwischen zwei Tuermen und zwei Hundelaufanlagen
GX = 335.6                                        # Weg der Streife (x), wenige Meter vor dem Versteck
TW2 = (X_TOWER, 400.0, 12.3)
TW = (X_TOWER, 120.0, 12.3)                      # Scheinwerfer des naechsten Turms
UNI = dict(coat=(0.36, 0.40, 0.32), legs=(0.30, 0.34, 0.28), hair=(0.20, 0.20, 0.18))

def look(eye, tgt, fov=38.0):
    """Kamera aus Augpunkt und Ziel -> Schluessel fuer campath."""
    e, t = np.asarray(eye, float), np.asarray(tgt, float); d = t - e; L = float(np.linalg.norm(d))
    return (t[0], t[1], t[2], L, math.degrees(math.atan2(d[0], d[1])), -math.degrees(math.asin(d[2] / L)), fov)

def guard(**kw):
    """Grenzposten (allgemeines Modell): Uniform, Muetze, Gewehr auf dem Ruecken."""
    a = dict(UNI); a.update(kw); f = I.figur(1.78, **a); hx, hy, hz = f.head
    f.revolve([(0.128, 0.0), (0.14, 0.05), (0.0, 0.075)], 12, (0.30, 0.34, 0.27), center=(hx - 0.01, hy, hz + 0.085))
    I.limb(f, (-0.15, -0.12, 0.80), (-0.11, 0.13, 1.66), 0.02, 0.02, (0.10, 0.10, 0.11), 6)
    return f

class Drinnen:
    name, out, DUR = "c12-drinnen", "probe-drinnen.mp4", A1 - A0

    def __init__(self):
        self.g = g = Grenze(); self.R = R = g.R
        self.TL = [np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * YW], [0, 0, 1, 0], [0, 0, 0, 1.0]]) for k in (-1, 1)]
        # Familie (allgemeine Figuren, Blick +x): Vater vorn, aelterer Sohn rechts, Mutter mit dem juengeren dahinter
        LAY = (("peter", 0.9, 0.0), ("frank", 0.0, -0.85), ("doris", -0.35, 0.55), ("andreas", -0.75, 1.2))
        def grp(poses):
            m = Geo()
            for (key, x, y), kw in zip(LAY, poses): I.put(m, I.cast(key, **kw), x, y)
            return R.mesh(m)
        self.stand = grp((dict(turn=0.5, arms=((0.15, 0.3), (0.1, 0.2))), dict(turn=-0.7, arms=((0.1, 0.2), (0.2, 0.4))),
                          dict(nod=0.15, arms=((0.35, 1.3), (0.35, 1.3))), dict(nod=0.25, turn=0.3)))
        ph = (0.85, 0.35, -0.35, -0.85, -0.35, 0.35); self.creep = []
        for k in range(6):
            c = lambda o, le, nd, ar: dict(step=ph[(k + o) % 6], lean=le, nod=nd, arms=ar)
            self.creep.append(grp((c(0, 0.75, -0.55, ((0.7, 0.6), (0.2, 0.7))), c(3, 0.80, -0.55, ((0.3, 0.7), (0.5, 0.6))),
                                   c(2, 0.70, -0.45, ((0.4, 0.9), (0.9, 0.5))), c(5, 0.60, -0.40, ((0.3, 0.6), (0.3, 0.6))))))
        self.wire = grp((dict(step=0.5, lean=0.50, nod=-0.35, arms=((1.15, 0.25), (0.2, 0.6))), dict(step=-0.3, lean=0.6, nod=-0.4, turn=-0.9, arms=((0.3, 0.7), (0.4, 0.6))),
                         dict(step=0.2, lean=0.45, nod=-0.3, arms=((0.6, 1.0), (0.6, 1.0))), dict(step=-0.2, lean=0.45, nod=-0.2, turn=-0.5)))
        k = lambda le, nd, tu: dict(kneel=True, lean=le, nod=nd, turn=tu, arms=((0.7, 1.0), (0.7, 1.0)))
        self.hide = grp((k(0.55, -0.25, 0.35), k(0.65, -0.3, 0.5), k(0.6, -0.1, 0.2), k(0.7, 0.1, 0.0)))
        # Streife: zwei Posten im Gehen (zwei Schrittbilder), der vordere mit Handlampe; zwei am Turm, einer zeigt zum Himmel
        self.patrol = []
        for st in (0.7, -0.7):
            m = Geo(); a = guard(step=st, arms=((0.2, 0.3), (0.85, 0.55)), turn=0.25); self.torch = a.hands[1].copy()
            I.put(m, a, 0, 0); I.put(m, guard(step=-st, arms=((0.3, 0.3), (0.1, 0.2)), turn=-0.3), -1.5, 0.8); self.patrol.append(R.mesh(m))
        m = Geo(); I.put(m, guard(arms=((0.1, 0.2), (2.35, 0.1)), nod=-0.45), 0, 0); I.put(m, guard(nod=-0.5, arms=((0.3, 1.2), (0.1, 0.2))), -0.3, 1.3, 0, -0.15); self.watch = R.mesh(m)
        c = Geo().revolve([(0.0, 0.0), (1.0, 1.0)], 20, (1.0, 0.95, 0.76), 0.0, smooth=False); m = Geo(); I.add(m, c, I.ry(math.pi / 2)); self.cone_m = R.mesh(m)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((4, 7), np.float32))
        rng = np.random.default_rng(12); self.maybe_p = np.concatenate([rng.uniform(-4.5, 4.5, (14, 2)), rng.uniform(0, 6.28, (14, 1)), rng.uniform(1.5, 3.2, (14, 1))], 1)
        self.maybe = R.mesh(Geo().revolve([(0.0, 0.04), (1.0, 0.04)], 14, (1, 1, 1), 1.0, smooth=False), np.zeros((14, 7), np.float32))
        self.l180 = R.lines([np.array([[x, FY, 0.25] for x in np.linspace(FX - 2.5, 0, 90)], np.float32)])

    def fam(self, ta):
        """Ort der Familie auf dem Rueckweg (Sinnbild)."""
        if ta < C_BACK: return FX
        if ta < C_WIRE: return 204.0 + 0.8 * (ta - C_BACK)
        if ta < C_NEAR: return X_SIG - 3.6
        return 330.0

    def spot(self, ta):
        """Bodenpunkt des Suchscheinwerfers."""
        if ta < C_BACK: return np.array([232 + 30 * math.sin(ta * 0.35), 150 + 22 * math.sin(ta * 0.23 + 1), 0.0])
        if ta < C_WIRE:
            u = (ta - C_BACK) / (C_MINE - C_BACK); px = self.fam(ta); return np.array([px - 11 + 4 * math.sin(u * 3), FY + 26 - 34 * u, 0.0])
        return np.array([262 + 26 * math.sin(ta * 0.5), 185 + 12 * math.sin(ta * 0.31), 0.0])

    def cam(self, ta):
        px = self.fam(ta)
        K = [(A0, (250, FY, 4, 470, 0, 19)), (930.5, (192, FY, 3, 215, -5, 15)), (C_AHEAD, (190, FY, 3, 195, -9, 14)),
             (C_AHEAD, look((FX + 4.2, FY + 1.0, 1.9), (FX - 30, FY - 1, 1.6))), (940.5, look((FX + 5.5, FY + 1.4, 2.5), (FX - 40, FY - 1.5, 1.0))), (C_BEHIND, look((FX + 7, FY + 2, 3.4), (FX - 60, FY - 2, 0.3))),
             (C_BEHIND, look((FX - 6.5, FY + 2.2, 1.9), (FX + 20, FY - 7, 1.3))), (950.4, look((FX - 6.5, FY + 3.2, 2.6), (FX + 40, FY - 30, 3.5))),
             (953.4, look((FX - 5, FY + 6, 5.0), (X_SIG + 10, FY - 30, 1.0))), (C_BACK, look((FX + 20, FY + 30, 30.0), (X_ZONE1 + 120, FY - 150, 0.0))),
             (C_BACK, look((209.6, FY - 2.6, 1.25), (205.0, FY + 0.4, 1.05))), (966.0, look((213.6, FY - 3.6, 1.2), (208.6, FY + 2.2, 1.05))), (C_MINE, look((219.6, FY - 4.4, 1.4), (213.4, FY + 3.6, 1.0))),
             (C_MINE, look((221.2, FY - 2.2, 0.45), (213.8, FY + 0.2, 0.85))), (C_WIRE, look((222.6, FY - 2.8, 0.45), (215.7, FY + 0.2, 0.85))),
             (C_WIRE, look((X_SIG + 9.0, FY + 9.0, 1.6), (X_SIG - 3, FY - 2.2, 1.3), 21)), (C_NEAR, look((X_SIG + 7.6, FY + 10.4, 1.8), (X_SIG - 3, FY - 3.0, 1.3), 21)),
             (C_NEAR, look((324.6, FY - 2.4, 0.95), (334, FY + 3.4, 1.15))), (C_GLOW, look((324.9, FY - 3.2, 1.05), (334, FY + 2.2, 1.15))),
             (C_GLOW, look((X_TOWER - 10, 114, 1.5), (X_TOWER + 4, 128, 4.6))), (A1, look((X_TOWER - 9, 115.5, 1.5), (X_TOWER + 5, 129.5, 5.4)))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cone(self, a, b, r, alpha):
        a, b = np.asarray(a, float), np.asarray(b, float); v = b - a; L = float(np.linalg.norm(v)); x = v / L
        y = np.cross((0, 0, 1.0) if abs(x[2]) < 0.9 else (1.0, 0, 0), x); y /= np.linalg.norm(y); z = np.cross(x, y)
        M = np.eye(4); M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x * L, y * r, z * r, a
        self.R.draw(self.cone_m, M, alpha=alpha, lit=0)

    def frame(self, t):
        R, g = self.R, self.g; ta = t + A0; cam = self.cam(ta); o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=30, y=952):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.28, c + 0.28, 0.28, 0.28) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.8: pulse(ta, a, b, fi, fo)
        px = self.fam(ta); S = self.spot(ta); near = ta >= C_AHEAD
        # Licht: Suchscheinwerfer am Boden, schwaches Mondlicht bei der Familie, Handlampe der Streife
        sl = 1.0 if ta < C_NEAR else 0.6
        L = [((S[0], S[1], 5.0), 34.0, tuple(c * 1.7 * sl for c in (1.0, 0.95, 0.78))), ((px + 1.5, FY - 2.5, 3.2), 11.0, (0.34, 0.42, 0.62) if near else (0, 0, 0))]
        gy = FY + 9.0 - 1.35 * (ta - C_NEAR)                                           # Streife geht nach Sueden an ihnen vorbei
        if C_NEAR <= ta < C_GLOW: L.append(((GX, gy - 4.0, 1.6), 9.0, (1.7, 1.5, 1.1)))
        if ta >= C_GLOW: L.append(((X_TOWER - 5.5, 124.5, 2.6), 13.0, (1.0, 0.88, 0.66)))
        if C_BEHIND <= ta < C_BACK: L.append(((445.0, 0.0, 14.0), 120.0, tuple(c * (0.25 + 0.75 * P(952.8, C_BACK)) for c in (0.95, 0.72, 0.45))))
        b0 = R.begin
        def begin(c, **kw):                                                            # draw3d setzt eigene Lichter: hier ersetzen
            R.lights = L
            if near: R.env.update(sunCol=(0.50, 0.60, 0.84), skyCol=(0.17, 0.21, 0.32))
            b0(c, **kw)
        R.begin = begin
        try: g.draw3d(400.0 + t, cam, path=False)
        finally: del R.begin
        def again(mesh, k, col=AM):
            if k <= 0.01: return
            R.tiles = self.TL; R.ctx.depth_func = "<="; R.draw(mesh, glow=tuple(c * k for c in col)); R.ctx.depth_func = "<"; R.tiles = []
        # Hervorhebungen am Modell (im Takt des Sprechers)
        mines = max(P(930.7, 933.2), P(943.6, 946.6))
        if mines > 0.01:
            R.tiles = self.TL; R.draw(g.mine_mesh, emis=3.0 * mines * (0.8 + 0.2 * math.sin(ta * 5)), tint=(0.9, 0.2, 0.15, 0.0)); R.tiles = []; again(g.p_mid, 0.5 * mines, RD)
        again(g.towers, 0.5 * max(P(933.2, 934.9), P(950.4, 952.0), P(976.8, 979.6)))
        again(g.p_last, 0.6 * P(938.8, 943.5)); again(g.p_sig, 0.5 * P(952.0, 953.2))
        wv = max(P(952.0, 953.4), P(974.8, 979.7))
        if wv > 0.01: R.tiles = self.TL; R.line(g.alarm_wire, AMBER, 2.4, wv, 3.0 + 1.5 * math.sin(ta * 9), depth=False); R.tiles = []
        again(g.village, 0.35 * P(952.8, 958.0))
        if C_AHEAD <= ta < C_BEHIND: R.line(self.l180, AMBER, 3.0, P(938.8, C_BEHIND), 2.0, to=ramp(ta, 938.8, 941.4), dash=4.0, depth=False)
        # Familie
        hl = lambda *ab: tuple(c * 0.24 * max(P(a, b) for a, b in ab) for c in AM)
        if ta < C_BEHIND: R.draw(self.stand, I.place(FX, FY, 0, math.pi), glow=hl((926.9, 930.7), (935.1, 938.6)))
        elif ta < C_BACK: R.draw(self.stand, I.place(FX, FY, 0, 0.0), glow=hl((946.8, 948.6)))
        elif ta < C_WIRE: R.draw(self.creep[int(ta * 5.0) % 6], I.place(px, FY, 0, 0.0), glow=hl((966.0, 969.4)))
        elif ta < C_NEAR: R.draw(self.wire, I.place(px, FY, 0, 0.0))
        elif ta < C_GLOW: R.draw(self.hide, I.place(px, FY, 0, 0.5), glow=(0.05, 0.06, 0.09))
        if C_MINE - 0.3 <= ta < C_WIRE:                                                # wo liegt eine Mine? rote Flecken flackern auf (niemand weiss es)
            q = self.maybe_p; a = np.clip(np.sin(ta * q[:, 3] + q[:, 2]), 0, 1) ** 2 * P(C_MINE, C_WIRE, 0.3, 0.3)
            D = np.stack([px + 1.6 + q[:, 0], FY + q[:, 1], np.full(14, 0.10), 0.24 * (a > 0.03), a * 1.0, a * 0.16, a * 0.10], 1).astype(np.float32)
            R.draw(R.instances(self.maybe, D), emis=2.6, lit=0)
        if C_NEAR <= ta < C_GLOW:                                                      # Streife mit Handlampe
            M = I.place(GX, gy, 0, -math.pi / 2); R.draw(self.patrol[int(ta * 2.6) % 2], M)
            h = (M @ np.append(self.torch, 1.0))[:3]; self.cone(h, (GX - 0.5, gy - 6.0, 0.0), 0.9, 0.12)
        if ta >= C_GLOW:
            R.draw(self.watch, I.place(X_TOWER - 3.0, 127.0, 0, 0.75))
            a = pulse(ta, 986.6, 992.6, 1.2, 1.6) * (0.8 + 0.2 * math.sin(ta * 9) * math.sin(ta * 3.1))
            R.draw(R.instances(self.mark, np.array([[X_TOWER + 560, 660, 330.0, 9.0, 1.0, 0.60, 0.22]], np.float32)), emis=3.2 * a, lit=0, alpha=0.999 * min(1, a) + 0.0005)
        # Suchscheinwerfer: Lichtkegel vom Turm, Lampe
        if near and ta < C_GLOW:
            tw = TW2 if C_BACK <= ta < C_WIRE else TW                                 # auf dem Rueckweg leuchtet der Turm noerdlich von ihnen
            if not (C_BACK <= ta < C_WIRE): self.cone(tw, S, 7.0, 0.085 if ta < C_NEAR else 0.05)   # nah an der Kamera nur der Lichtfleck am Boden
            R.draw(R.instances(self.mark, np.array([[*tw, 0.45, 1.0, 0.95, 0.8]], np.float32)), emis=4.0, lit=0)
        # Schrift (sparsam; das Modell zeigt es)
        if ta < C_AHEAD:
            head("THE BORDER, SEEN FROM THE SIDE", P(A0 + 0.4, 926.7, 0.3, 0.4))
            head("THEY AREN'T STANDING IN FRONT OF IT", P(926.9, C_AHEAD - 0.4, 0.3, 0.4), "THEY'RE STANDING INSIDE IT" if ta > 928.7 else None)
            o.tag((FX, FY, 2.0), "THE FAMILY", P(926.9, C_AHEAD - 0.4), 80, -110, 26, AMBER)
            o.tag((0, FY, 1.0), "THE BORDER", P(A0 + 0.6, C_AHEAD - 0.4), -70, -120, 24, RED)
            o.tag(((X_MINE0 + X_MINE1) / 2, FY - 40, 1.0), "MINES", P(930.7, C_AHEAD - 0.4), -60, 90, 24, RED)
            o.tag((X_TOWER, 120, 12.5), "WATCHTOWERS", P(933.2, C_AHEAD - 0.4), -80, -70, 24, TEXT)
        elif ta < C_BEHIND:
            head("AHEAD OF THEM, TO THE SOUTH", P(C_AHEAD + 0.4, C_BEHIND - 0.4, 0.3, 0.4))
            o.tag((X_LAST, FY - 14, 3.2), "THE LAST FENCE", P(938.8, C_BEHIND - 0.4), -70, -80, 26, AMBER, sub="180 m away")
            o.tag((-30, FY + 40, 14.0), "FREEDOM", P(941.6, C_BEHIND - 0.4), 60, -70, 26, (150, 195, 255))
            o.tag(((X_MINE0 + X_MINE1) / 2, FY - 30, 0.4), "THE MINES ARE IN THE WAY", P(943.6, C_BEHIND - 0.4), -110, 70, 26, RED)
        elif ta < C_BACK:
            head("BEHIND THEM, TO THE NORTH", P(C_BEHIND + 0.4, 952.6, 0.3, 0.4), "EVERYTHING YOU SAW EARLIER" if ta > 948.5 else None)
            o.tag((X_TOWER, 120, 12.5), "WATCHTOWERS", P(950.4, 956.0), 60, -60, 24, TEXT)
            o.tag((X_SIG, FY - 34, 2.0), "THE ALARM WIRE", P(952.0, 957.6), -80, -90, 24, AMBER)
            o.tag((X_ZONE1 + 110, 30, 7), "RESTRICTED ZONE · 5 KM", P(952.8, C_BACK - 0.4), -120, -110, 26, TEXT, sub="every stranger gets reported" if ta > 955.6 else None)
            o.tag((X_ZONE0 + 260, FY - 420, 0), "ONLY THEN: THE WAY HOME", P(957.9, C_BACK - 0.4), 50, -80, 26, AMBER)
        elif ta < C_MINE:
            head("THEY HAVE TO GO BACK THROUGH IT", P(C_BACK + 0.4, 965.9, 0.3, 0.4), "THE THING BUILT SO NOBODY GETS THROUGH ALIVE" if ta > 962.4 else None)
            o.picture("d-grenznacht", ta, 966.0, C_MINE - 0.2, "r", 640, 190, "TWO BOYS, 11 AND 15 · IN THE DARK" if ta > 969.6 else None)
        elif ta < C_WIRE: low("ANY STEP COULD BE ONTO A MINE", P(C_MINE + 0.2, C_WIRE - 0.3, 0.3, 0.3), RED, 34)
        elif ta < C_NEAR:
            low("ONE TOUCH OF THE WRONG WIRE", P(C_WIRE + 0.2, C_NEAR - 0.3, 0.3, 0.3), AMBER, 34)
            o.tag((X_TOWER, 120, 12.5), "THE NEAREST TOWER", P(976.8, C_NEAR - 0.3), 60, -60, 24, TEXT)
        elif ta < C_GLOW:
            head("BY ONE ACCOUNT", P(C_NEAR + 0.3, C_GLOW - 0.4, 0.3, 0.4), "AT ONE POINT THEY ARE ONLY METRES AWAY FROM BORDER GUARDS" if ta > 981.8 else None)
        else:
            head("THAT SAME NIGHT", P(C_GLOW + 0.4, A1, 0.3, 0.3), "BORDER GUARDS DO NOTICE SOMETHING" if ta > 986.2 else None)
            o.tag((X_TOWER + 560, 660, 330.0), "A GLOW OF FIRE IN THE SKY", P(988.4, 992.4), -90, 80, 26, AMBER)
            low("THEY DON'T FOLLOW IT UP", P(991.2, A1, 0.3, 0.3), TEXT, 34)
        o.note("Schematic border model from earlier · not to scale · the real layout at the landing site is not documented here · figures, route, searchlight and patrol are illustrative", P(A0 + 0.6, A1 - 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Drinnen())
