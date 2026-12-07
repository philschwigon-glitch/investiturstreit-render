"""Der Weg zurueck und der Fund (16:33-17:45 der Aufnahme): neun Stunden fuer 5,5 km, 14 km zu Fuss zum Auto, Heimfahrt,
zu Hause; der Ballon bleibt im Wald liegen, 20. Juli: ein Jaeger findet ihn und meldet es, die Stasi sucht im ganzen Land;
Peter geht durch die Stadt zu Guenter; 35 km nach Sueden.
Landeplatz, Parkplatz und Wege sind nur ungefaehr eingetragen (Strassen: OSM heute); Wald, Haeuser, Zimmer und Figuren sind
allgemeine Modelle; die zwei Haeuser in Poessneck sind willkuerlich gewaehlt. Alles im Bild so gekennzeichnet."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte, umland
from d_gemein import Karte, look, tree_geo, officer, coat_man, hat, heap, cone_mesh, cone_M, home_group

A0, A1 = 993.0, 1064.6
C_DRIVE, C_HOME, C_HEAP, C_COPS, C_KNOW, C_GO, C_DOOR, C_ROOM, C_IF, C_ROOM2, C_35 = 1004.0, 1008.0, 1012.3, 1028.0, 1031.4, 1039.5, 1043.4, 1045.4, 1049.2, 1054.0, 1057.2
CUTS = (C_DRIVE, C_HOME, C_HEAP, C_COPS, C_KNOW, C_GO, C_DOOR, C_ROOM, C_IF, C_ROOM2, C_35)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
TAFF = (0.62, 0.30, 0.22)                       # Taft (Farbe angenommen, wie in c10)
NIGHT_ENV = dict(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
DAWN_ENV = dict(sunDir=(0.75, 0.25, 0.42), sunCol=(1.05, 0.86, 0.70), skyCol=(0.38, 0.40, 0.48), gndCol=(0.07, 0.07, 0.09), fogCol=(0.16, 0.15, 0.19), zenith=(0.04, 0.06, 0.13), stars=0.0)
DAY_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.86, 0.84, 0.76), skyCol=(0.38, 0.42, 0.47), gndCol=(0.07, 0.08, 0.08), fogCol=(0.10, 0.13, 0.17), zenith=(0.05, 0.08, 0.14), stars=0.0)
IN_ENV = dict(sunDir=(0.3, -0.5, 0.8), sunCol=(0.35, 0.40, 0.55), skyCol=(0.20, 0.22, 0.30), gndCol=(0.05, 0.05, 0.07), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
envmix = lambda a, b, u: {k: (tuple(mix(x, y, u) for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else mix(a[k], b[k], u)) for k in a}

class Fund:
    name, out, DUR = "c13-fund", "probe-fund.mp4", A1 - A0

    def __init__(self):
        self.K = K = Karte(); self.R = R = K.R; self.U = U = K.U; rng = np.random.default_rng(51); px, py = orte.PN[0], orte.PN[1]
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - (px + 500.0)) + 1e9 * (B[:, 1] > py))); self.land = np.array([B[i][0], B[i][1] + 180.0]); zone = self.land + np.array([-300.0, 5500.0])
        # Wege: querfeldein aus dem Sperrgebiet (ungefaehr), dann ueber Strassen (OSM heute): 14 km zu Fuss bis zum Auto, von dort nach Hause
        Rt = U.route(zone, orte.HAUS_S); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Rt[:, :2], axis=0), axis=1))]); j = int(np.searchsorted(d, 14000.0))
        u = np.linspace(0, 1, 90)[:, None]; w1 = self.land + (Rt[0, :2] - self.land) * u; w1[:, 0] += 240.0 * np.sin(u[:, 0] * 9.0) * np.sin(math.pi * u[:, 0])
        self.w1, self.w2, self.dr = K.on(w1, 25.0), K.on(Rt[:j + 1], 25.0), K.on(Rt[j:], 0.13); self.car_p = self.dr[0]
        self.L_w1, self.L_w2, self.L_dr = R.lines(self.w1), R.lines(self.w2), R.lines(self.dr + np.array([0, 0, 25.0], np.float32))
        print("Fussweg Strasse %.1f km, Fahrt %.1f km" % (umland.length(self.w2) / 1000, umland.length(self.dr) / 1000), flush=True)
        self.road = R.mesh(K.ribbon(self.dr[:70])); self.car = R.mesh(orte.gespann(people=4)); self.beam = R.mesh(I.beams())
        tg = tree_geo(); inst = []
        for k in range(4, 66):                                                        # Baeume am Strassenrand (Sinnbild; damit die Fahrt Tiefe bekommt)
            for _ in range(5):
                p = self.dr[k]; t_ = self.dr[k + 1] - p; n = np.array([-t_[1], t_[0]]) / max(np.hypot(t_[0], t_[1]), 1e-6); o_ = rng.choice([-1, 1]) * rng.uniform(9, 70)
                x, y = p[0] + n[0] * o_ + rng.uniform(-6, 6), p[1] + n[1] * o_ + rng.uniform(-6, 6); inst.append([x, y, K.z(x, y), rng.uniform(11, 19), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.alley = R.mesh(tg, np.array(inst, np.float32))
        self.tw = K.on(U.route(orte.HAUS_S, orte.HAUS_W, step=6.0), 3.0); self.L_tw = R.lines(self.tw)
        C = []
        for r in (25e3, 60e3, 110e3, 170e3, 250e3):
            a = np.linspace(0, 2 * math.pi, 241); x = self.land[0] + r * np.cos(a); y = self.land[1] + r * np.sin(a); C.append(np.stack([x, y, K.w.height(x, y) + 400.0], 1))
        self.circ = [R.lines(c) for c in C]
        ys = np.linspace(py - 500, K.bp[1], 160); xs = np.full(160, px); self.L_south = R.lines(np.stack([xs, ys, K.w.height(xs, ys) + 60.0], 1))
        self.cone = R.mesh(cone_mesh())
        # ---- Wald mit dem liegengebliebenen Ballon (Buehne um den Ursprung, eben)
        g = Geo(); g.quads([[(-900, -900, -0.02), (900, -900, -0.02), (900, 900, -0.02), (-900, 900, -0.02)]], (0.10, 0.15, 0.13))
        for _ in range(260):
            a, r = rng.uniform(0, 6.28), 19 * math.sqrt(rng.uniform(0, 1)); x, y, s = r * math.cos(a), r * math.sin(a), rng.uniform(0.5, 1.6)
            g.quads([[(x - s, y - s * 0.6, 0.0), (x + s, y - s * 0.6, 0.0), (x + s, y + s * 0.6, 0.0), (x - s, y + s * 0.6, 0.0)]], tuple(rng.uniform(0.85, 1.25) * np.array((0.15, 0.22, 0.16))))
        for _ in range(90):                                                           # Stubben und Buesche
            a, r = rng.uniform(0, 6.28), rng.uniform(10, 24); x, y = r * math.cos(a), r * math.sin(a)
            if rng.uniform() < 0.4: g.revolve([(0.22, 0.0), (0.18, rng.uniform(0.25, 0.5))], 8, (0.30, 0.22, 0.15), center=(x, y, 0), cap=True)
            else: I.add(g, Geo().sphere((0, 0, 0), 1.0, (0.10, 0.20, 0.13), 0.0, 8, 5), I.tr(x, y, 0.25) @ I.sc(rng.uniform(0.5, 1.0), rng.uniform(0.5, 1.0), rng.uniform(0.35, 0.6)))
        st = [tuple(np.array(TAFF) * a * np.array(b)) for a, b in ((0.86, (1, 1, 1)), (1.0, (1, 1, 1)), (0.86, (1, 1.25, 1)), (1.0, (1, 1.25, 1)))]
        self.heap = R.mesh(heap(stripes=st)); pf = Geo(); I.add(pf, mo.platform(), I.tr(8.6, -1.6, 0) @ I.rz(0.4) @ I.ry(0.10)); I.add(pf, I.gas_bottle(), I.tr(9.6, 0.4, 0.16) @ I.rz(1.1) @ I.ry(math.pi / 2)); I.add(g, pf); self.wood = R.mesh(g)
        inst = []
        for _ in range(2600):
            a, r = rng.uniform(0, 2 * math.pi), 17 + 190 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            inst.append([x, y, 0, rng.uniform(13, 21), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        def hunter(**kw):
            f = hat(I.figur(1.78, coat=(0.22, 0.32, 0.22), legs=(0.26, 0.22, 0.16), hair=(0.4, 0.4, 0.38), **kw), (0.20, 0.27, 0.18))
            I.limb(f, (-0.14, -0.14, 0.75), (-0.10, -0.10, 1.85), 0.022, 0.016, (0.16, 0.12, 0.09), 6); return f
        self.hunter = [R.mesh(hunter(step=s_, arms=((0.2 + 0.25 * s_, 0.3), (0.2 - 0.25 * s_, 0.3)))) for s_ in (0.8, -0.8)]
        self.hunter_stop = R.mesh(hunter(arms=((0.5, 1.2), (0.25, 0.5)), nod=0.3, lean=0.1))
        g = Geo(); self.torch = []
        def putf(f, x, y, ang, hand=None):
            M = I.place(x, y, 0, ang); I.add(g, f, M)
            if hand is not None: self.torch.append((M @ np.append(f.hands[hand], 1.0))[:3])
        aim = lambda x, y, tx, ty: math.atan2(ty - y, tx - x)
        putf(officer(kneel=True, lean=0.45, nod=0.2, arms=((1.0, 0.4), (1.1, 0.3))), -3.2, -5.3, aim(-3.2, -5.3, -2.0, -2.5))
        putf(officer(arms=((0.2, 0.3), (0.95, 0.5)), nod=0.25), -6.3, -5.6, aim(-6.3, -5.6, -3, -1.5), 1); putf(officer(arms=((0.9, 0.5), (0.2, 0.3)), nod=0.3, lean=0.1), -0.6, -6.4, aim(-0.6, -6.4, -1.5, -2), 0)
        putf(coat_man(arms=((0.75, 1.3), (0.8, 1.2)), nod=0.35), -8.0, -8.0, aim(-8.0, -8.0, -3, -3)); g.box((-7.72, -7.78, 1.16), (-7.52, -7.60, 1.19), (0.9, 0.88, 0.8), 0.3)
        I.put(g, I.car((0.30, 0.34, 0.28), people=0), -19.0, -5.5, 0, 0.1); self.cops = R.mesh(g); self.car_M = I.place(-19.0, -5.5, 0, 0.1)
        # ---- zu Hause am Morgen (Wohnzimmer der ersten Familie)
        g, self.an = orte.wohnzimmer(); F = home_group(self.an)
        for f in F.values(): I.add(g, f)
        self.room = R.mesh(g)
        # ---- vor Guenters Haustuer (allgemeines Haus, Front nach -y)
        g = Geo(); g.quads([[(-80, -80, 0), (80, -80, 0), (80, 80, 0), (-80, 80, 0)]], (0.12, 0.15, 0.14)); g.quads([[(-80, -16.5, 0.01), (80, -16.5, 0.01), (80, -10.5, 0.01), (-80, -10.5, 0.01)]], (0.20, 0.20, 0.22))
        g.quads([[(-0.8, -10.5, 0.02), (0.8, -10.5, 0.02), (0.8, -5.1, 0.02), (-0.8, -5.1, 0.02)]], (0.34, 0.32, 0.29)); I.put(g, I.house(lit=((0, 0), (2, 1))), 0, 0, 0, 0, 1.25)
        for x in np.arange(-13, 13.1, 1.3):                                           # Gartenzaun
            if abs(x) > 1.1: g.box((x - 0.04, -10.3, 0), (x + 0.04, -10.22, 0.95), (0.42, 0.36, 0.28))
        for x0, x1 in ((-13, -1.1), (1.1, 13)): g.box((x0, -10.29, 0.60), (x1, -10.25, 0.68), (0.42, 0.36, 0.28))
        for x, sc_ in ((-19, 1.15), (20, 1.3), (-38, 1.2), (41, 1.1)): I.put(g, I.house(col=(0.44, 0.42, 0.38), lit=()), x, 1.5, 0, 0, sc_)
        for x, y, s_ in ((-8, -3, 7), (9.5, -2, 9), (-11, 6, 12), (13, 7, 11)): I.put(g, tree_geo(), x, y, 0, 0, s_)
        g.revolve([(0.07, 0.0), (0.05, 4.6)], 8, (0.3, 0.3, 0.32), center=(5.5, -10.9, 0)); g.sphere((5.5, -10.9, 4.75), 0.22, (1.0, 0.85, 0.55), 3.0, 8, 6)
        g.box((-0.60, -5.13, 0.0), (0.60, -5.08, 2.60), (0.9, 0.68, 0.42), 0.35); self.street = R.mesh(g)                   # offene, erleuchtete Tuer
        g = Geo(); I.put(g, I.cast("guenter", arms=((0.1, 0.2), (0.7, 0.9))), -0.1, -5.45, 0, -math.pi / 2); I.put(g, I.cast("peter", arms=((0.25, 0.5), (0.25, 0.5)), nod=0.15, lean=0.06), 0.25, -7.1, 0, math.pi / 2 + 0.15); self.visit = R.mesh(g)
        g = Geo(); I.put(g, coat_man(arms=((0.2, 0.3), (1.7, 0.4))), -0.25, -6.0, 0, math.pi / 2); I.put(g, coat_man((0.30, 0.31, 0.34), arms=((0.2, 0.4), (0.2, 0.4))), 0.75, -7.0, 0, math.pi / 2 - 0.2)
        I.put(g, I.car((0.22, 0.24, 0.27), people=1), -5.0, -12.6, 0, 0.0); self.knock = R.mesh(g); self.knock_M = I.place(-5.0, -12.6, 0, 0.0)
        # ---- Guenters Wohnzimmer (allgemeines Zimmer; anders als das der ersten Familie)
        w_, d_ = 5.0, 4.0; g = I.room(w_, d_, wall=(0.50, 0.56, 0.50), pattern=(0.40, 0.47, 0.40), window=("n", 3.7, 1.2), door=("w", 3.1))
        I.put(g, I.rug(2.6, 1.9, (0.30, 0.34, 0.44)), 2.6, 1.8); I.put(g, I.table(1.3, 0.85, 0.75, I.WOOD_L, cloth=(0.78, 0.74, 0.58)), 2.6, 1.8, 0, math.pi / 2)
        I.put(g, I.chair(), 1.95, 1.8, 0, 0.0); I.put(g, I.chair(), 3.25, 1.8, 0, math.pi); I.put(g, I.lamp_ceiling(col=(0.95, 0.80, 0.42)), 2.6, 1.8); I.put(g, I.wall_unit(2.2, 1.7, tv=False), 1.5, d_ - 0.02, 0, -math.pi / 2)
        I.put(g, I.stove(), 4.6, 3.5, 0, math.pi); I.put(g, I.bottle(), 2.55, 1.55, 0.76); I.put(g, I.plate_set(), 2.75, 2.1, 0.76)
        I.put(g, I.cast("guenter", sit=True, arms=((1.0, 0.8), (1.0, 0.8)), lean=0.22, nod=0.2), 2.01, 1.8, 0, 0.0); I.put(g, I.cast("peter", sit=True, arms=((1.05, 0.7), (0.9, 1.0)), lean=0.34, nod=0.05), 3.19, 1.8, 0, math.pi)
        I.put(g, I.cast("petra", arms=((0.5, 1.6), (0.6, 1.5)), nod=0.2, turn=-0.3), 0.75, 2.85, 0, -0.5); self.groom = R.mesh(g)
        g = Geo(); I.put(g, I.table(1.1, 0.6, 0.72, I.WOOD_D), 0.5, 1.0, 0, math.pi / 2); I.put(g, I.sewing_machine(), 0.5, 1.0, 0.72, 0.0); I.put(g, I.cloth(1.5, 0.5, TAFF, 0.03, 4), 0.42, 0.25, 0.723, math.pi / 2)
        self.machine = R.mesh(g); self.gan = dict(mitte=(2.5, 1.9, 1.0), lampe=(2.6, 1.8, 1.75), guenter=(2.05, 1.8, 1.35), maschine=(0.5, 1.0, 0.95))

    # ------------------------------------------------------------------------------------------------ Hilfen
    def walk(self, ta):
        """Lichtpunkt der Familie: (Ort, Anteil Weg 1, Anteil Weg 2)."""
        u1, u2 = ramp(ta, 993.4, 999.2), ramp(ta, 999.5, 1003.7)
        S = self.w1 if u2 <= 0 else self.w2; p, _ = umland.along(S, (u1 if u2 <= 0 else u2) * umland.length(S)); return p, u1, u2

    def drive(self, ta):
        u = ta - C_DRIVE; tot = umland.length(self.dr); s = 30.0 + 15.0 * min(u, 2.8) + (tot - 80.0 - 72.0) * ramp(ta, C_DRIVE + 2.6, C_HOME - 0.1)
        p, ang = umland.along(self.dr, s); return np.asarray(p), ang

    def cam(self, ta):
        K = self.K; px, py, hp = orte.PN[0], orte.PN[1], K.hp; L = self.land; hs, hw = K.H["s"], K.H["w"]
        if ta < C_DRIVE:
            zl = K.z(L[0], L[1]); a, b = self.w1[-1], self.w2[len(self.w2) // 2]
            return campath([(A0, (L[0], L[1] + 1800, zl, 6200, 8, 30)), (999.3, (a[0], a[1] - 1800, zl, 9500, 2, 34)), (C_DRIVE, (b[0], b[1] + 500, zl, 22000, -4, 42))], ta)
        if ta < C_HOME:
            p, ang = self.drive(ta); u = ta - C_DRIVE; k = ramp(u, 2.5, 3.5); d = math.exp(np.interp(u, [0, 2.6, 3.5, 4.0], np.log([12.5, 17.0, 9000.0, 15000.0])))
            azc = 90 - math.degrees(ang) + 20; az = 4 + (((azc - 4 + 180) % 360) - 180) * (1 - k)
            return Cam((p[0], p[1], p[2] + 1.0), d, az, mix(9, 42, k))
        an, ga = self.an, self.gan
        Kk = [(C_HOME, (*an["mitte"], 9.6, -24, 20)), (C_HEAP, (*an["mitte"], 8.6, -44, 17)),
              (C_HEAP, look((23, -17, 5.5), (0, 0, 1.0))), (1018.5, look((17, -18, 3.4), (0, 0, 1.0))), (1021.7, look((15, -19, 2.8), (2, 0, 1.0))), (1026.5, look((18, -14, 2.2), (6, -1.5, 1.2))), (C_COPS, look((17, -12, 2.0), (6, -1.5, 1.2))),
              (C_COPS, look((-9.0, -15.5, 2.6), (0.5, -3, 1.0))), (C_KNOW, look((-7.5, -15.5, 2.3), (0.8, -3, 1.0))),
              (C_KNOW, (L[0], L[1] + 4000, 500, 26000, 0, 44)), (1035.0, (L[0] + 10000, L[1] + 40000, 0, 240000, 0, 56)), (C_GO, (60000, 150000, 0, 780000, 0, 68)),
              (C_GO, (hs[0] + 40, hs[1] + 60, hs[2], 620, 24, 36)), (C_DOOR, (hw[0] - 40, hw[1] - 10, hw[2], 360, 50, 30)),
              (C_DOOR, look((4.2, -12.6, 1.75), (0, -5.6, 1.55))), (C_ROOM, look((3.3, -11.0, 1.7), (0, -5.6, 1.5))),
              (C_ROOM, (*ga["mitte"], 8.4, -26, 19)), (C_IF, (*ga["mitte"], 7.4, -44, 16)),
              (C_IF, look((5.0, -12.2, 1.8), (0.0, -6.4, 1.5))), (C_ROOM2, look((4.2, -11.4, 1.75), (0.1, -6.4, 1.45))),
              (C_ROOM2, (2.5, 1.8, 1.15, 6.2, -50, 13)), (C_35, (2.4, 1.8, 1.15, 5.4, -62, 11)),
              (C_35, (px, py - 300, hp, 2600, 176, 34)), (1060.4, (px, py - 9000, hp, 34000, 180, 30)), (A1, (px, py - 15000, hp, 50000, 184, 36))]
        return campath(Kk, ta)

    def karte(self, cam, ta, env=NIGHT_ENV, homes=(0.0, 0.0), **kw):
        R = self.R; R.env.update(env); R.hide = 0.0; R.lights = []; R.begin(cam); self.K.ground(); self.K.town(cam, 0.22, homes); self.U.draw(cam, ta=ta, **kw)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R, K, U = self.R, self.K, self.U; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=952):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.28, c + 0.28, 0.28, 0.28) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        end = lambda bloom=1.0, thr=0.85: R.end(o.im if o.used else None, bloom=bloom, thr=thr, fade=fade)
        px, py = orte.PN[0], orte.PN[1]; L3 = (self.land[0], self.land[1], K.z(*self.land) + 30.0)

        if ta < C_DRIVE:                                                              # ---- zu Fuss: aus dem Sperrgebiet, dann 14 km zum Auto
            dawn = ramp(ta, 998.0, C_DRIVE); p, u1, u2 = self.walk(ta); self.karte(cam, ta, envmix(NIGHT_ENV, DAWN_ENV, 0.6 * dawn))
            R.line(self.L_w1, RED, 3.4, 1.0, 2.2, to=u1, dash=130.0, depth=False); R.line(self.L_w2, AMBER, 3.4, 1.0, 1.9, to=u2, depth=False)
            cp = self.car_p; K.dots([[L3[0], L3[1], L3[2], d / 150.0, 1.0, 0.35, 0.25], [p[0], p[1], p[2] + 10, d / 105.0, 1.0, 0.85, 0.5], [cp[0], cp[1], cp[2] + 30, d / 150.0 * ramp(ta, 1001.6, 1002.4), 1.0, 0.95, 0.8]])
            U.labels(o, cam, 0.9, big=("Pößneck",))
            o.tag(L3, "WHERE THEY CAME DOWN", P(A0 + 0.5, 999.0), 120, 70, 24, RED, sub="180 m from the border")
            h = int(9 * u1 + 0.001)
            if u2 <= 0: o.tag((p[0], p[1], p[2] + 10), "%d HOUR%s" % (h, "" if h == 1 else "S"), P(A0 + 0.8, 999.4), -90, -60, 30, AMBER, sub="5.5 km to get out of the restricted zone" if ta > 996.1 else None)
            else: o.tag((p[0], p[1], p[2] + 10), "ANOTHER 14 KM ON FOOT", P(999.5, C_DRIVE - 0.3), -90, -60, 28, AMBER)
            o.tag((cp[0], cp[1], cp[2] + 30), "THE CAR", P(1001.8, C_DRIVE - 0.3), 90, -50, 26, TEXT)
            o.note("Landing site, route on foot and parking place are approximate (not documented precisely) · roads and towns: today's map", P(A0 + 0.6, C_DRIVE - 0.4, 0.4, 0.4))
            return end()
        if ta < C_HOME:                                                               # ---- Heimfahrt: erst nah am Wagen, dann als Lichtpunkt auf der Karte
            p, ang = self.drive(ta); sc_ = max(1.0, d / 150.0); M = umland.place(p[0], p[1], p[2], ang, sc_); f = np.array([math.cos(ang), math.sin(ang), 0.0])
            R.env.update(envmix(NIGHT_ENV, DAWN_ENV, 0.75)); R.hide = 0.0; R.lights = [((p[0] + f[0] * 10, p[1] + f[1] * 10, p[2] + 1.6), 24.0, (1.3, 1.15, 0.85))] if d < 400 else []
            R.begin(cam, fog=0.9 / max(d * 14, 9000.0)); K.ground(); K.town(cam, 0.3, (ramp(d, 300, 3000), 0.0)); near = 1 - ramp(d, 150, 900)
            if near > 0: R.draw(self.road); R.draw(self.alley)
            U.draw(cam, ta=ta, roads=ramp(d, 120, 700))
            R.line(self.L_dr, AMBER, 3.0, 0.8 * ramp(d, 1500, 6000), 1.6, depth=False)
            R.draw(self.car, M, emis=1.0 + 2.0 * ramp(d, 300, 3000)); R.draw(self.beam, M, alpha=0.13, lit=0)
            if d > 2500: U.labels(o, cam, ramp(d, 2500, 6000), big=("Pößneck",))
            head("THEY GET HOME", P(C_DRIVE + 0.3, C_HOME - 0.3), "JUST IN TIME TO CALL IN SICK" if ta > 1004.9 else None)
            o.note("Car and trailer: generic models · route and parking place approximate · roads: today's map", P(C_DRIVE + 0.4, C_HOME - 0.4, 0.4, 0.4))
            return end()
        if ta < C_HEAP:                                                               # ---- zu Hause, frueh am Morgen
            R.env.update(IN_ENV); R.hide = 0.0; R.lights = [(self.an["lampe"], 9.0, orte.WARM), ((4.3, 3.6, 1.6), 5.0, (0.45, 0.50, 0.62))]; R.begin(cam, fog=0.0); R.draw(self.room)
            head("CALLING IN SICK", P(C_HOME + 0.3, C_HEAP - 0.3), "AT THE FACTORY · AND AT SCHOOL")
            low("AS IF IT HAD BEEN A PERFECTLY ORDINARY NIGHT", P(1009.4, C_HEAP - 0.3), AMBER, 30)
            o.note("Interior and figures are generic models – not the real rooms or people", P(C_HOME + 0.4, C_HEAP - 0.4, 0.4, 0.4))
            return end()
        if ta < C_KNOW:                                                               # ---- der Ballon bleibt im Wald liegen; Jaeger; Uniformierte
            cops = ta >= C_COPS; day = ramp(ta, 1021.6, 1022.8) if not cops else 0.0
            lapse = pulse(ta, 1018.7, 1021.6, 0.2, 0.2) * (0.5 - 0.5 * math.cos((ta - 1018.7) / 2.9 * 2 * math.pi * 4))        # Tage vergehen (vier Wechsel als Sinnbild)
            R.env.update(envmix(NIGHT_ENV, DAY_ENV, max(day, 0.85 * lapse))); R.env["sunDir"] = (0.3, -0.6, 0.74)
            if cops: R.lights = [((-3.0, -2.6, 1.6), 7.0, (0.8, 0.68, 0.46)), ((-1.4, -2.4, 1.5), 6.0, (0.7, 0.6, 0.42)), ((-11.0, -4.7, 1.5), 18.0, (0.55, 0.5, 0.4))]
            else: R.lights = [((2, -5, 8.0), 34.0, tuple((0.55 + 0.3 * day) * q for q in (0.85, 0.95, 1.1)))]
            R.hide = 12.0; R.begin(cam, fog=0.004); R.draw(self.wood); R.draw(self.trees); R.hide = 0.0
            R.draw(self.heap, glow=G(1014.1, 1018.4, 0.16))
            hu = ramp(ta, 1021.8, 1026.2)
            if not cops and hu > 0:
                x, y = mix(31.0, 10.8, hu), mix(-10.0, -3.4, hu); M = I.place(x, y, 0, math.atan2(6.6, -20.2))
                R.draw(self.hunter_stop if hu >= 1 else self.hunter[int(ta * 2.6) % 2], M, glow=G(1021.8, 1027.8, 0.3))
            if cops:
                R.draw(self.cops); R.draw(self.beam, self.car_M, alpha=0.11, lit=0)
                for h_, tgt in zip(self.torch, ((-3.0, -2.4, 0.9), (-1.4, -2.2, 0.8))): R.draw(self.cone, cone_M(h_, tgt, 0.75), alpha=0.13, lit=0)
                o.picture("d-fund", ta, C_COPS + 0.5, C_KNOW - 0.2, "r", 600, 190)
                head("HE REPORTS IT", P(C_COPS + 0.3, 1030.0), None, TEXT); head("NOW THE SECRET POLICE KNOW", P(1030.1, C_KNOW - 0.3), None, RED)
            else:
                head("BACK IN THAT FOREST", P(C_HEAP + 0.4, 1018.5), "180 METRES FROM THE BORDER LIES A BALLOON" if ta > 1014.1 else None)
                head("FOR MORE THAN TWO WEEKS", P(1018.7, 1021.6), "NOTHING HAPPENS")
                head("20 JULY 1979", P(1021.8, C_COPS - 0.3), "A HUNTER IN THE BORDER ZONE STUMBLES OVER A HUGE HEAP OF FABRIC" if ta > 1023.4 else None)
                a = P(1018.6, C_COPS - 0.3, 0.4, 0.4)                                    # Kalender Juli 1979 (1. Juli = Sonntag)
                if a > 0:
                    cx, cy, cw, ch = W - 96 - 7 * 62, 96, 62, 50; today = 4 + int(16 * ramp(ta, 1018.9, 1021.7) + 0.001)
                    o.plate((cx - 18, cy - 54, cx + 7 * cw + 6, cy + 6 * ch + 22), a * 0.9); o.text((cx, cy - 40), "JULY 1979", "Inter-Bold.otf", 22, TEXT, a, "l", 4.0)
                    for i, wd in enumerate("MTWTFSS"): o.text((cx + i * cw + cw / 2 - 8, cy), wd, "Inter-SemiBold.otf", 15, TEXT_DIM, a, "m", 0.0)
                    for day_ in range(1, 32):
                        col = (day_ + 5) % 7; row = (day_ + 5) // 7; x = cx + col * cw + cw / 2 - 8; y = cy + 30 + row * ch
                        c = RED if day_ == 4 else AMBER if (day_ == 20 and today >= 20) else TEXT if 4 < day_ <= today else TEXT_DIM
                        o.text((x, y), str(day_), "Inter-Bold.otf" if day_ in (4, 20) else "Inter-Medium.otf", 22, c, a * (1.0 if day_ <= today else 0.55), "m", 0.0)
            o.note("Symbolic scene: forest, heap of fabric, vehicle and figures are generic models – not the real place or people", P(C_HEAP + 0.6, C_KNOW - 0.4, 0.4, 0.4))
            return end()
        if ta < C_GO:                                                                 # ---- die Suche: Kreise ueber das ganze Land
            self.karte(cam, ta, tint=0.2)
            for i, c in enumerate(self.circ):
                t0 = C_KNOW + 0.7 + 1.25 * i; a = pulse(ta, t0, C_GO, 0.6, 0.4); R.line(c, RED, 2.8, 0.85 * a, 1.9, to=ramp(ta, t0, t0 + 1.6), dash=d / 60.0, depth=False)
            K.dots([[L3[0], L3[1], L3[2], d / 110.0, 1.0, 0.35, 0.25]]); U.labels(o, cam, 0.85)
            o.plate((70, 74, 1130, 176), P(C_KNOW + 0.3, C_GO - 0.3) * 0.85)
            head("SOMEWHERE IN THIS COUNTRY", P(C_KNOW + 0.3, C_GO - 0.3), "SOMEBODY WHO CAN BUILD A BALLOON" + (" · WHO ALMOST MADE IT" if ta > 1036.0 else "") + (" · AND WHO WILL TRY AGAIN" if ta > 1037.6 else "") if ta > 1033.6 else None, TEXT)
            o.tag(L3, "THE BALLOON", P(C_KNOW + 0.5, 1036.0), 110, 60, 24, RED)
            o.note("Circles are symbolic – a search that could start anywhere · towns and roads: today's map", P(C_KNOW + 0.6, C_GO - 0.4, 0.4, 0.4))
            return end()
        if ta < C_DOOR:                                                               # ---- Peter geht durch die Stadt zu Guenter
            u = ramp(ta, C_GO + 0.3, C_DOOR - 0.2); self.karte(cam, ta, homes=(1.0 - 0.5 * u, 0.4 + 0.6 * u))
            R.line(self.L_tw, AMBER, 3.2, 1.0, 1.9, to=u, dash=14.0, depth=False); p, _ = umland.along(self.tw, u * umland.length(self.tw)); K.dots([[p[0], p[1], p[2] + 2, d / 95.0, 1.0, 0.85, 0.5]])
            hs, hw = K.H["s"], K.H["w"]
            o.tag((hs[0], hs[1], hs[2] + 12), "PETER'S HOUSE", P(C_GO + 0.3, C_DOOR - 0.3), -70, -70, 24, TEXT); o.tag((hw[0], hw[1], hw[2] + 12), "GÜNTER'S HOUSE", P(C_GO + 1.4, C_DOOR - 0.3), 70, -70, 24, AMBER)
            head("PETER DOESN'T WAIT FOR THEM", P(C_GO + 0.3, C_DOOR - 0.3), "HE GOES TO SEE THE ONE MAN HE HASN'T SPOKEN TO IN MONTHS" if ta > 1041.4 else None)
            o.note("Pößneck: street layout and buildings from today's map · the two houses are chosen at random – not the real addresses", P(C_GO + 0.4, C_DOOR - 0.4, 0.4, 0.4))
            return end()
        if ta < C_ROOM or C_IF <= ta < C_ROOM2:                                       # ---- an der Haustuer / wer als Naechster klingeln koennte
            iff = ta >= C_IF; R.env.update(NIGHT_ENV); R.hide = 0.0
            R.lights = [((0.6, -7.4, 2.4), 8.0, (0.75, 0.6, 0.42)), ((5.5, -10.9, 4.4), 13.0, (0.9, 0.78, 0.55)), ((3.0, -12.6, 1.0), 12.0, (1.0, 0.9, 0.7) if iff else (0, 0, 0))]
            R.begin(cam, fog=0.004); R.draw(self.street)
            if iff:
                R.draw(self.knock, glow=tuple(c * (0.16 + 0.05 * math.sin(ta * 4)) for c in RD)); R.draw(self.beam, self.knock_M, alpha=0.12, lit=0)
                head("IF THEY ARREST PETER …", P(C_IF + 0.3, C_ROOM2 - 0.3), "… IT WON'T BE LONG BEFORE THEY RING GÜNTER'S DOORBELL TOO" if ta > 1050.6 else None, RED)
                o.note("Imagined scene · house, car and figures are generic models – not the real address or people", P(C_IF + 0.4, C_ROOM2 - 0.4, 0.4, 0.4))
            else:
                R.draw(self.visit); o.note("House and figures are generic models – not the real address or people", P(C_DOOR + 0.3, C_ROOM - 0.3, 0.3, 0.3))
            return end()
        if ta < C_35:                                                                 # ---- in Guenters Wohnzimmer
            ga = self.gan; R.env.update(IN_ENV); R.hide = 0.0; R.lights = [(ga["lampe"], 9.0, orte.WARM), ((0.9, 0.6, 1.5), 3.5, tuple(0.8 * P(1047.0, C_IF) * c for c in orte.WARM))]
            R.begin(cam, fog=0.0); R.draw(self.groom); R.draw(self.machine, glow=G(1047.0, C_IF, 0.3))
            if ta < C_IF:
                head("GÜNTER WETZEL QUIT", P(C_ROOM + 0.2, C_IF - 0.3), "BUT HE SEWED THOSE BALLOONS" if ta > 1047.0 else None)
                for key, pt, dx in (("PETER", (3.19, 1.8, 1.55), 60), ("GÜNTER", (2.01, 1.8, 1.52), -60)): o.tag(pt, key, P(C_ROOM + 0.5, C_IF - 0.3), dx, -80, 22, TEXT, dot=False)
            else: head("QUITTING DOESN'T PROTECT HIM ANYMORE", P(C_ROOM2 + 0.2, C_35 - 0.3), None, RED)
            o.note("Interior and figures are generic models – not the real rooms or people", P(C_ROOM + 0.4, C_35 - 0.4, 0.4, 0.4))
            return end()
        # ---------------------------------------------------------------- 35 km nach Sueden
        self.karte(cam, ta, homes=(1.0, 1.0)); R.line(self.L_south, AMBER, 3.6, 1.0, 2.0, to=ramp(ta, 1060.6, 1063.4), dash=900.0, depth=False)
        U.labels(o, cam, 0.85 * ramp(d, 3000, 9000), big=("Pößneck",))
        head("FOR BOTH FAMILIES", P(C_35 + 0.4, A1), "THERE'S ONLY ONE SAFE PLACE LEFT")
        bp = K.bp; mid = cam.px((px, (py + bp[1]) / 2, 500))
        if mid: o.text((mid[0] + 26, mid[1] - 30), "35 KM SOUTH", "InterDisplay-Bold.otf", 44, AMBER, P(1061.4, A1), "l", 1.0)
        o.tag((bp[0], bp[1], bp[2] + 40), "THE BORDER", P(1060.8, A1), -170, 70, 28, RED)
        q = cam.px((bp[0] + 6000, bp[1] - 20000, 550))
        if q: o.text((q[0], q[1]), "THE WEST", "Inter-Bold.otf", 30, (150, 195, 255), P(1062.4, A1), "m", 5.0)
        o.note("Straight-line distance to the border is about %d km · towns and roads: today's map · houses chosen at random – not the real addresses" % round(K.dist_km), P(C_35 + 0.6, A1 - 0.3, 0.4, 0.3))
        return end(1.0, 0.75)

if __name__ == "__main__":
    run(Fund())
