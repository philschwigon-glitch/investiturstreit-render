"""Der Flug vom 4. Juli 1979 (14:22-15:23 der Aufnahme), Fassung 2 nach Rueckmeldung 2: Aufbruch vor dem Haus, Fahrt ueber
die Karte (Strassen, Auto), Start zu viert auf der Lichtung (Welt aus c00), 2000 m, Wind nach Sueden (Karte mit durchgehender
Grenze), Wolke, der Stoff saugt sich voll, Absturz in den Wald, die Baeckertuete, 180 m vor der Grenze.
Start- und Landeplatz sind nur ungefaehr eingetragen (gezeigt: Startplatz vom September); Hoehenverlauf zwischen den genannten
Werten angenommen; Wald am Landeplatz, Haus, Figuren: allgemeine Modelle (im Bild gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte, umland
from c00_cold_open import ColdOpen
from c10_zweiter import taff_envelope, forest_stage, balloon_ropes, stand, street_geo, flick, drive, SC, NIGHT_ENV, MAP_ENV

A0, A1 = 862.2, 923.3
C_DRIVE, C_SITE, C_UP, C_MAP, C_CLOUD, C_LAND, C_BAG, C_180 = 864.8, 868.6, 873.2, 878.9, 883.5, 899.4, 907.0, 918.6
CUTS = (C_DRIVE, C_SITE, C_MAP, C_CLOUD, C_BAG, C_180)
AM = (1.0, 0.62, 0.18)
BAG = (15.0, -7.0)
B180 = -180.0                                   # Grenze im Landewald: 180 m suedlich (Angabe der Familie)

def land_free(x, y, r0=0.0):
    return math.hypot(x, y) < 11 or (0 < x < 22 and -11 < y < 3)

class Juli:
    name, out, DUR = "c11-juli", "probe-juli.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.w = w = co.w; self.h0 = co.h0; rng = np.random.default_rng(41)
        self.U = U = umland.Umland(R, w, terrain=False)
        self.route = U.route(orte.HAUS_S, orte.START); self.rlen = umland.length(self.route); self.L_route = R.lines(self.route + np.array([0, 0, 3.0], np.float32))
        self.car = R.mesh(orte.gespann(people=4)); self.beam = R.mesh(I.beams()); self.dot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32))
        B = w.border(); i = int(np.argmin(np.abs(B[:, 0]) + 1e9 * (B[:, 1] > 0))); self.bp = B[i]
        ys = np.linspace(0, self.bp[1] + 180.0, 100); xs = self.bp[0] * np.linspace(0, 1, 100) + 700.0 * np.sin(np.linspace(0, math.pi, 100))
        self.track = np.stack([xs, ys, w.height(xs, ys)], 1); self.L_track = R.lines(self.track + np.array([0, 0, 2000.0]))
        # ---- vor dem Haus: Aufbruch
        g = street_geo(door_open=False, lit=())
        I.put(g, orte.gespann(people=0), 3.2, -15.0, 0.05, 0.0)
        stand(g, "peter", -1.4, -16.15, 1.75, arms=((1.1, 0.5), (1.1, 0.5)), lean=0.25, nod=0.3)             # zurrt die Plane am Haenger fest
        stand(g, "doris", 3.6, -16.2, math.pi / 2, arms=((0.9, 0.6), (0.2, 0.3)), turn=-1.3)                 # an der Wagentuer, schaut die Strasse hinunter
        stand(g, "frank", 1.2, -12.2, -math.pi / 2 - 0.3, step=0.7, arms=((0.5, 1.0), (0.5, 1.0)))           # traegt eine Tasche
        g.box((1.0, -12.75, 0.78), (1.4, -12.55, 1.02), (0.30, 0.26, 0.20))
        stand(g, "andreas", 0.9, -16.3, 1.2, arms=((0.2, 0.3), (0.2, 0.3)), turn=0.9)
        self.street = R.mesh(g)
        # ---- Ballon, Besatzung
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.ropes_l = balloon_ropes() + mo.rails(); self.ropes = R.lines(self.ropes_l)
        self.ropes0 = R.lines([r + np.array([0, 0, self.h0], np.float32) for r in self.ropes_l])
        P = (("peter", -0.47, -0.45), ("doris", 0.47, -0.45), ("frank", -0.47, 0.47), ("andreas", 0.47, 0.47)); self.one = []; self.crew = None
        for key, x, y in P:                                                         # vor dem Start: stehend, Blick nach aussen
            g = Geo(); stand(g, key, x, y, math.atan2(y, x), 0.16, arms=((0.15, 0.25), (0.15, 0.25))); self.one.append(R.mesh(g))
        g = Geo()                                                                   # im Flug: geduckt, halten sich fest (Haltung angenommen)
        stand(g, "peter", -0.47, -0.45, math.atan2(0.45, 0.47), 0.16, arms=((2.0, 0.6), (0.9, 0.9)), nod=-0.5)
        stand(g, "doris", 0.50, -0.42, math.pi - 0.5, 0.16, kneel=True, arms=((1.2, 0.7), (1.2, 0.7)), lean=0.2, nod=0.3)
        stand(g, "andreas", 0.50, 0.10, math.pi + 0.5, 0.16, kneel=True, arms=((1.0, 1.0), (1.0, 1.0)), lean=0.3, nod=0.5)
        stand(g, "frank", -0.47, 0.50, -0.8, 0.16, kneel=True, arms=((1.3, 0.4), (1.3, 0.4)), nod=-0.3)
        self.crew = R.mesh(g)
        # ---- Landewald (Buehne): Boden als ein Netz, Baeume weit hinaus
        self.ground, self.trees = forest_stage(R, rng, n=9500, rmax=560.0, is_free=land_free, dense=(1100, 70.0))
        self.NB = 150; self.blob = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 12, 8), np.zeros((self.NB, 7), np.float32))
        a = rng.uniform(0, 2 * math.pi, self.NB); r = rng.uniform(95, 330, self.NB)
        self.bxy = np.stack([r * np.cos(a), r * np.sin(a)], 1); self.boff = rng.uniform(0, 700, self.NB); self.bs = rng.uniform(26, 70, self.NB)
        g = Geo()                                                                   # nach der Landung: alle vier leben
        stand(g, "doris", 3.4, 1.6, -1.2, kneel=True, arms=((1.2, 0.8), (1.2, 0.8)), lean=0.15, nod=0.2)
        stand(g, "andreas", 3.75, 0.95, 1.9, sit=True, seat=0.02, arms=((0.6, 1.2), (0.6, 1.2)), nod=0.4)
        stand(g, "frank", 4.6, 2.3, -2.2, arms=((0.2, 0.3), (0.2, 0.3)), turn=-0.9)
        self.fam = R.mesh(g)
        g = Geo(); stand(g, "peter", 2.6, -1.6, -0.6, arms=((0.2, 0.3), (0.2, 0.3)), turn=-0.8, nod=-0.1); self.peter_s = R.mesh(g)
        self.p0 = (2.6, -1.6); self.p1 = (BAG[0] - 0.75, BAG[1] + 0.25); self.pang = math.atan2(self.p1[1] - self.p0[1], self.p1[0] - self.p0[0])
        g = Geo(); stand(g, "peter", 0, 0, 0, lean=0.45, nod=-0.2, step=0.8, arms=((0.6, 0.9), (0.2, 0.9))); self.peter_w = R.mesh(g)        # schleicht geduckt
        g = Geo(); stand(g, "peter", self.p1[0], self.p1[1], -0.3, kneel=True, arms=((1.0, 1.0), (1.0, 1.0)), lean=0.35, nod=0.55); self.peter_k = R.mesh(g)
        g = Geo(); paper = (0.74, 0.64, 0.46); sub = Geo()
        sub.box((-0.16, -0.10, 0.0), (0.16, 0.10, 0.05), paper); sub.box((-0.13, -0.09, 0.05), (0.10, 0.08, 0.085), tuple(c * 0.9 for c in paper))
        sub.box((0.10, -0.07, 0.03), (0.21, 0.06, 0.10), tuple(c * 0.82 for c in paper))
        for k, (x0, x1) in enumerate(((-0.11, 0.07), (-0.11, 0.03), (-0.11, 0.05))): sub.box((x0, 0.03 - 0.035 * k, 0.085), (x1, 0.042 - 0.035 * k, 0.088), (0.45, 0.12, 0.10))
        mo._put(g, sub, BAG[0], BAG[1], 0.02, 0.5); self.bag = R.mesh(g)
        g = Geo()                                                                   # Waldboden: Farn, Wurzeln, ein liegender Stamm
        for _ in range(60):
            x, y = rng.uniform(-6, 26), rng.uniform(-14, 8); s = rng.uniform(0.25, 0.5)
            if math.hypot(x, y) < 2.2 or math.hypot(x - BAG[0], y - BAG[1]) < 0.7: continue
            g.revolve([(0.0, 0.0), (s, 0.10 * s), (0.6 * s, 0.5 * s), (0.0, 0.3 * s)], 6, (0.10, 0.22, 0.15) if rng.uniform() < 0.7 else (0.16, 0.20, 0.13), center=(x, y, 0), smooth=False)
        I.limb(g, (9.0, -9.5, 0.22), (13.5, -10.6, 0.2), 0.22, 0.18, (0.20, 0.15, 0.11), 8)
        self.floor = R.mesh(g)
        # ---- 180 m
        self.b180 = R.lines([np.array([[-9000, B180, 21.0], [9000, B180, 21.0]], np.float32)])
        self.l180 = R.lines([np.array([[0, -y, 21.0] for y in np.linspace(0, 180, 60)], np.float32)])
        F = []
        for k in range(2):
            y0, y1, x0, x1 = -90.0 * k, -90.0 * (k + 1), 60.0, 128.0; cx = (x0 + x1) / 2
            F.append(np.array([[x0, y0, 21], [x1, y0, 21], [x1, y1, 21], [x0, y1, 21], [x0, y0, 21]], np.float32))
            F.append(np.array([[x0, (y0 + y1) / 2, 21], [x1, (y0 + y1) / 2, 21]], np.float32))
            F.append(np.array([[cx + 9.15 * math.cos(a), (y0 + y1) / 2 + 9.15 * math.sin(a), 21] for a in np.linspace(0, 2 * math.pi, 40)], np.float32))
            for yy, s in ((y0, -1), (y1, 1)): F.append(np.array([[cx - 20.15, yy, 21], [cx - 20.15, yy + s * 16.5, 21], [cx + 20.15, yy + s * 16.5, 21], [cx + 20.15, yy, 21]], np.float32))
        self.fields = R.lines(F)

    def alt(self, ta):
        return float(np.interp(ta, [C_UP, 876.4, 880.2, 889.9, 899.6, 902.2], [0.0, 1000.0, 2000.0, 2000.0, 55.0, 0.0]))

    def s_drive(self, ta):
        return self.rlen * mix(0.30, 1.0, ease((ta - C_DRIVE) / (C_SITE - 0.2 - C_DRIVE)))

    def cam(self, ta):
        h0 = self.h0; h = self.alt(ta); by = self.bp[1]
        if C_DRIVE <= ta < C_SITE:                                                  # faehrt mit dem Wagen ueber die Karte
            p, _ = umland.along(self.route, self.s_drive(ta)); u = (ta - C_DRIVE) / (C_SITE - C_DRIVE)
            return Cam((p[0], p[1] - 2500, p[2]), mix(15000, 9500, u), 183 - 5 * u, 36 - 4 * u)
        if C_UP < ta < C_MAP: K = [(C_UP, (0, 0, h0 + 2.4, 11.0, -110, 4)), (875.4, (0, 0, h0 + 9.0, 44.0, -124, -16)), (C_MAP, (0, 0, h0 + 11.0, 70.0, -134, -24))]
        elif C_CLOUD <= ta < 902.2: K = [(C_CLOUD, (0, 0, 9, 60, -30, -6)), (886.0, (0, 0, 8, 42, -16, -2)), (893.4, (0, 0, 3.0, 20, 4, 2)), (896.0, (0, 0, 1.5, 7.5, 16, 6)), (898.6, (0, 0, 1.6, 9.0, 24, 8)), (C_LAND, (0, 0, 9, 60, 24, 4)), (902.2, (0, 0, 7, 52, 26, 12))]
        else: K = None
        if K is not None:                                                           # Kamera haengt am Ballon (wirkliche Hoehe wird addiert)
            ts = [k[0] for k in K]; i = max(0, min(len(K) - 2, int(np.searchsorted(ts, ta) - 1))); u = ease((ta - ts[i]) / (ts[i + 1] - ts[i]))
            a, b = K[i][1], K[i + 1][1]; v = [mix(a[j], b[j], u) for j in range(6)]; v[3] = math.exp(mix(math.log(a[3]), math.log(b[3]), u))
            return Cam((v[0], v[1], v[2] + h), v[3], v[4], v[5])
        bx, by_ = BAG
        K = [(A0, (1.0, -11.5, 1.3, 17.0, 28, 9)), (C_DRIVE, (1.6, -12.5, 1.2, 12.5, 16, 7)),
             (C_SITE, (0, 0, h0 + 2.0, 13.5, -52, 6)), (C_UP, (0, 0, h0 + 2.4, 11.0, -110, 4)),
             (C_MAP, (0, by / 2 - 600, h0, 21000, 186, 37)), (C_CLOUD, (300, by / 2 - 1000, h0, 18500, 178, 33)),
             (902.2, (0, 0, 7, 52, 26, 12)), (904.2, (3.2, 0.6, 1.2, 13, 34, 12)), (C_BAG, (3.4, 0.6, 1.1, 8.5, 46, 9)),
             (C_BAG, (6.0, -3.2, 0.9, 12.0, 30, 13)), (909.4, (bx - 3.0, by_ + 0.8, 0.8, 9.0, 8, 14)), (911.0, (bx - 0.6, by_ - 0.3, 0.5, 4.8, -34, 16)), (914.4, (bx - 0.6, by_ - 0.5, 0.62, 3.7, -54, 19)), (C_180, (bx - 0.6, by_ - 0.5, 0.6, 3.3, -62, 21)),
             (C_180, (0, -40, 18, 150, 176, 16)), (920.6, (10, -92, 18, 400, 180, 40)), (A1, (16, -92, 18, 430, 182, 44))]
        return campath([(tk - A0, v) for tk, v in K], ta - A0)

    def frame(self, t):
        R, co = self.R, self.co; ta = t + A0; X, Y = 96, 92; h = self.alt(ta); h0 = self.h0
        cam = self.cam(ta); d = cam.dist; o = Overlay(cam)
        def head(s, a, sub=None, col=TEXT, size=44):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=34, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def meter(a, col=AMBER, note=None):
            o.text((W - 96, 150), "%s M" % format(int(round(h / 10.0) * 10), ","), "InterDisplay-Bold.otf", 76, col, a, "r", 1.0)
            o.text((W - 98, 104), "ALTITUDE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
            if note: o.text((W - 98, 246), note, "Inter-SemiBold.otf", 19, col, a, "r", 2.5)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.3, c + 0.3, 0.3, 0.3) for c in CUTS])
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        fl = flick(ta); R.hide = 0.0

        if ta < C_DRIVE:                                                              # ---- 862.2: Aufbruch vor dem Haus
            R.env.update(**NIGHT_ENV)
            R.lights = [((7.5, -14.3, 4.4), 17.0, (0.95, 0.88, 0.66)), ((-2, -12, 6), 30.0, (0.24, 0.27, 0.36)), ((0.0, -6.0, 2.5), 8.0, (0.25, 0.22, 0.18))]
            R.begin(cam, fog=0.004); R.draw(self.street)
            o.plate((X - 22, Y - 16, X + 330, Y + 92), pulse(ta, A0 + 0.5, C_DRIVE - 0.3)); head("4 JULY 1979", pulse(ta, A0 + 0.5, C_DRIVE - 0.3), "THE EARLY HOURS")
            o.note("House, street, car and figures are generic models – not the real places or people", pulse(ta, A0 + 0.6, C_DRIVE - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        if (C_DRIVE <= ta < C_SITE) or (C_MAP <= ta < C_CLOUD):                       # ---- Karte (Welt aus c00 + Umland)
            R.env.update(**MAP_ENV); R.lights = []
            R.begin(cam, zs=1.0, z0=0.0)
            co.ground(d)
            self.U.draw(cam, ta=ta)
            if ta < C_SITE:                                                           # die Familie faehrt allein in den Wald
                R.line(self.L_route, AMBER, 2.4, 0.5, 1.1, depth=False)
                drive(R, cam, self.car, self.beam, self.dot, self.route, self.s_drive(ta), d / 260.0)
                self.U.labels(o, cam, pulse(ta, C_DRIVE + 0.3, C_SITE - 0.3), big=("Pößneck",), skip=("Ziegenrück",))
                o.tag((self.bp[0] + 3000, self.bp[1] + 300, self.bp[2] + 40), "THE BORDER", pulse(ta, C_DRIVE + 0.5, C_SITE - 0.3), 120, -46, 24, RED)
                o.picture("c-familie-auto", ta, C_DRIVE + 0.2, C_SITE - 0.25, "r", 600, 330, "THE STRELZYK FAMILY · ALONE")
                o.note("Roads: today's map (OpenStreetMap) · route and launch site only approximate (shown: the September launch site) · car enlarged", pulse(ta, C_DRIVE + 0.4, C_SITE - 0.4))
            else:                                                                     # der Wind traegt sie nach Sueden
                u = 0.06 + 0.50 * ramp(ta, C_MAP - 0.5, C_CLOUD + 0.5); k = u * (len(self.track) - 1); j = int(k); c = self.track[j] + (self.track[j + 1] - self.track[j]) * (k - j)
                R.line(self.L_track, AMBER, 3.0, 0.9, 1.6, to=u, dash=500.0, depth=False)
                S = 45.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = (c[0], c[1], c[2] + 2000.0 - mo.MOUTH_Z * S)
                R.draw(self.env, M, emis=1.3)
                R.draw(R.instances(self.dot, np.array([[c[0], c[1], c[2] + 30, 120.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.2, lit=0)
                self.U.labels(o, cam, pulse(ta, C_MAP + 0.4, C_CLOUD - 0.3), skip=("Ziegenrück",))
                head("THE WIND CARRIES THEM SOUTH", pulse(ta, 880.4, C_CLOUD - 0.3), "TOWARD THE BORDER")
                o.tag((self.bp[0] - 2500, self.bp[1] + 200, self.bp[2] + 40), "THE BORDER", pulse(ta, 881.6, C_CLOUD - 0.3), -130, 60, 28, RED)
                o.tag((c[0], c[1], c[2] + 2000.0 + S * 12), "2,000 M UP", pulse(ta, C_MAP + 0.4, C_CLOUD - 0.3), 120, -50, 28, AMBER)
                o.note("Terrain: Mapzen terrain tiles · roads: today's map · launch site and track only approximate · balloon not to scale", pulse(ta, C_MAP + 0.4, C_CLOUD - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if ta < C_MAP:                                                                # ---- 868.6: Lichtung (Welt aus c00), Start
            R.env.update(**NIGHT_ENV); burn = 0.55 + 0.45 * ramp(ta, C_UP - 1.2, C_UP)
            R.lights = [((0, 0, h0 + h + 3.2), 70.0, tuple(2.4 * burn * fl * q for q in (1.0, 0.56, 0.22))), ((0, -30, h0 + h + 30), 90.0, (0.5, 0.55, 0.7))]
            R.begin(cam, fog=0.0026, sky=1.0)
            co.ground(d); R.draw(co.trees)
            M = np.diag([SC, SC, SC, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - SC) + h0 + h
            R.draw(self.env, M, emis=0.35 + 0.5 * burn * fl)
            Mp = np.eye(4); Mp[2, 3] = h0 + h; R.draw(self.platform, Mp)
            if h < 1: R.line(self.ropes0, (0.8, 0.8, 0.78), 1.6, 0.85, 0.4)
            for m, g_ in zip(self.one, (G(868.7, 869.6), G(869.4, 870.3), G(870.2, 873.0), G(870.5, 873.0))): R.draw(m, Mp, glow=g_)
            fz = 0.7 + 0.6 * ramp(ta, C_UP - 1.2, C_UP)
            Mf = np.diag([1.0, 1.0, fz, 1.0]); Mf[2, 3] = 2.30 * (1 - fz) + h0 + h; R.draw(self.flame, Mf, emis=3.2 * fl, lit=0)
            head("HALF PAST ONE", pulse(ta, 871.4, C_UP + 0.6), "IN THE MORNING")
            if ta > C_UP - 0.2:
                low("THEY LIFT OFF", pulse(ta, C_UP, 874.6, 0.2, 0.3), TEXT, 40); low("IT WORKS", pulse(ta, 874.7, C_MAP - 0.3, 0.2, 0.3), AMBER, 40)
                meter(pulse(ta, 875.4, C_MAP - 0.3))
            o.note("Terrain: Mapzen terrain tiles · forest: © OpenStreetMap contributors (today) · launch site only approximate · balloon and figures: generic models, colours assumed", pulse(ta, C_SITE + 0.4, C_MAP - 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        # ================================================================= Wolke, Absturz, Landewald (Buehne)
        R.env.update(**NIGHT_ENV)
        if ta >= C_180:                                                               # ---- 180 m
            R.lights = [((0, 0, 30), 120.0, (0.5, 0.55, 0.7))]
            R.begin(cam, fog=0.0011, sky=1.0)
            R.draw(self.ground); R.draw(self.trees)
            R.line(self.b180, RED, 4.0, 1.0, 2.6 * (0.85 + 0.15 * math.sin(ta * 3.0)), depth=False)
            R.line(self.l180, AMBER, 3.2, 1.0, 2.0, to=ramp(ta, C_180 + 0.4, C_180 + 1.6), dash=10.0, depth=False)
            R.line(self.fields, (0.80, 0.86, 0.95), 1.8, ramp(ta, 921.2, 922.0), 1.0, depth=False)
            R.draw(R.instances(self.dot, np.array([[0, 0, 21.0, 3.5, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
            o.text((W / 2, 120), "180 METRES SHORT", "InterDisplay-Bold.otf", 80, AMBER, pulse(ta, C_180 + 0.5, A1), "m", 1.0)
            o.tag((0, 0, 21), "WHERE THEY CAME DOWN", pulse(ta, C_180 + 0.4, A1), 150, 60, 24, TEXT)
            o.tag((-170, B180, 21), "THE BORDER", pulse(ta, C_180 + 0.4, A1), -90, -50, 26, RED)
            q = cam.px((94, -196, 21))
            if q: o.text((q[0], q[1] - 34), "TWO FOOTBALL FIELDS", "Inter-Bold.otf", 20, TEXT, pulse(ta, 921.3, A1), "m", 2.5)
            o.note("Symbolic forest, looking south · 180 m as reported by the family · the border line is drawn straight", pulse(ta, C_180 + 0.5, A1 - 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        cloud = ramp(ta, C_CLOUD + 0.2, 886.0) * (1 - ramp(ta, 898.8, 900.4)); wet = ramp(ta, 886.0, 889.8); landed = ramp(ta, 901.6, 903.0)
        e = dict(NIGHT_ENV); e["sunCol"] = tuple(c * (1 - 0.6 * cloud) for c in NIGHT_ENV["sunCol"]); e["stars"] = 1.0 - cloud; R.env.update(**e)
        burn = 1 - landed
        R.lights = [((0, 0, h + 3.2), 70.0, tuple(2.4 * burn * fl * q for q in (1.0, 0.56, 0.22))), ((0, -30, h + 30), 90.0, (0.5, 0.55, 0.7))]
        if ta >= 902.2: R.lights.append(((4.0, -1.0, 2.6), 9.0, (0.36, 0.40, 0.50)))
        if ta >= C_BAG: R.lights = [((BAG[0] - 0.4, BAG[1] - 0.9, 1.3), 5.5, tuple((0.5 + 0.4 * ramp(ta, 910.6, 912.0)) * q for q in (1.1, 1.05, 0.95))), ((6, -3, 4), 16.0, (0.34, 0.38, 0.50)), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7))]
        R.hide = 5.0 if ta >= C_LAND else 0.0
        R.begin(cam, fog=(0.0022 + 0.016 * cloud) if ta < C_BAG else 0.006, sky=1.0 - 0.8 * cloud)
        R.draw(self.ground); R.draw(self.trees); R.draw(self.floor)
        if cloud > 0:
            sc = (ta - C_CLOUD) * 9.0 + float(np.interp(ta, [889.9, 899.6], [0, 1])) * 2600.0
            z = h - 350.0 + (self.boff + sc) % 700.0; e_ = np.sin(np.pi * ((self.boff + sc) % 700.0) / 700.0) ** 0.6
            D = np.concatenate([self.bxy, z[:, None], (self.bs * e_ * cloud)[:, None], np.tile(np.array([[0.20, 0.23, 0.30]]), (self.NB, 1))], 1).astype(np.float32)
            hd = R.hide; R.hide = 0.0; R.draw(R.instances(self.blob, D), emis=0.0); R.hide = hd
        if ta < C_BAG:                                                                # Ballon
            hgt = SC * (1 - 0.88 * ramp(ta, 901.8, 904.6)); sag = 1 - 0.07 * wet
            M = np.diag([SC * sag, SC * sag, hgt, 1.0]); M[0, 3] = 2.0 * landed; M[1, 3] = 5.0 * landed; M[2, 3] = mo.MOUTH_Z * (1 - hgt) + h - 2.9 * ramp(ta, 901.8, 904.6); M[0, 2] = 0.30 * landed * SC; M[1, 2] = 0.50 * landed * SC
            R.draw(self.env, M, emis=(0.35 + 0.5 * burn * fl) * (1 - 0.45 * wet), tint=(0.10, 0.13, 0.20, 0.42 * wet), glow=G(886.0, 889.9, 0.18))
            Mp = np.eye(4); Mp[2, 3] = h; R.draw(self.platform, Mp)
            if landed < 0.5:
                R.draw(self.crew, Mp, glow=G(893.6, 899.2, 0.12))
                R.lprog["VP"].write((cam.VP @ Mp).T.astype("f4").tobytes()); R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, 0.85 * (1 - ramp(d, 30.0, 60.0)), 0.4); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
            if burn > 0.02:
                Mf = np.diag([1.0, 1.0, 1.3, 1.0]); Mf[2, 3] = 2.30 * (1 - 1.3) + h; R.draw(self.flame, Mf, emis=3.2 * fl * burn, lit=0)
        if ta >= C_LAND:
            a = min(0.9999, ramp(ta, 902.4, 903.4))
            if a > 0:
                al = a if a < 0.999 else 1.0
                R.draw(self.fam, alpha=al, glow=G(903.3, 906.8, 0.4))
                if ta < 907.2: R.draw(self.peter_s, alpha=al, glow=G(903.3, 906.8, 0.4))
                elif ta < 910.0:
                    u = ramp(ta, 907.2, 910.0); x, y = mix(self.p0[0], self.p1[0], u), mix(self.p0[1], self.p1[1], u)
                    R.draw(self.peter_w, umland.place(x, y, 0.02 * abs(math.sin(u * 14)), self.pang), glow=G(907.0, 910.2, 0.3))
                else: R.draw(self.peter_k, glow=G(910.0, 912.0, 0.2))
            R.draw(self.bag, glow=tuple(q * 0.14 * ramp(ta, 910.6, 911.6) for q in AM))
        # Schrift
        if ta < C_BAG:
            sink = ta > 889.9
            meter(pulse(ta, C_CLOUD + 0.4, 903.0), RED if sink and h > 1 else AMBER, "SINKING" if sink and h > 1 else None)
            head("INTO A CLOUD", pulse(ta, C_CLOUD + 0.4, 893.4), "THE FABRIC SOAKS UP WATER · WATER IS HEAVY" if ta > 888.2 else "THE FABRIC SOAKS UP WATER" if ta > 886.0 else None)
            o.picture("c-wolke", ta, 886.2, 893.3, "l", 600, 300, None)
            low("HAVE THEY CROSSED? THEY DON'T KNOW", pulse(ta, 895.3, 899.4, 0.3, 0.3))
            low("ALL FOUR ALIVE", pulse(ta, 903.3, 904.9, 0.3, 0.2), TEXT, 40); low("ARE THEY IN THE WEST?", pulse(ta, 905.0, C_BAG - 0.3, 0.3, 0.3), TEXT, 40)
            o.note("Symbolic scene · altitude between the stated values (1,000 m, 2,000 m, ground) is assumed · forest and figures are generic models", pulse(ta, C_CLOUD + 0.5, C_BAG - 0.4))
        else:
            o.picture("c-tuete", ta, 910.8, C_180 - 0.3, "l", 560, 250, "A CRUMPLED PAPER BAG FROM A BAKERY")
            low("THE BAKERY IS IN EAST GERMANY", pulse(ta, 916.2, C_180 - 0.3, 0.3, 0.3), RED, 40)
            o.note("Symbolic scene: forest, figures and paper bag are generic models", pulse(ta, C_BAG + 0.5, C_180 - 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Juli())
