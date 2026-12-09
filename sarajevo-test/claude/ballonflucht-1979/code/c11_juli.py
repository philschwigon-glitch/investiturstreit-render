"""Der Flug vom 4. Juli 1979 (14:22-15:23 der Aufnahme), Fassung 3 nach Rueckmeldung 5: Aufbruch vor dem Haus (Zeitstrahl),
Fahrt ueber die Karte (umland.Fahrt), Start zu viert auf der Lichtung (Welt aus c00), 2000 m, Wind nach Sueden (Karte mit EINER
Grenzlinie, Windstriche), Wolke, der Stoff saugt sich voll, Absturz in den Wald – alles im Modell, ohne Illustration und ohne
nacherzaehlenden Text; Peter schleicht (Gehzyklus), die Baeckertuete im Modell, 180 m vor der Grenze.
Start- und Landeplatz sind nur ungefaehr eingetragen (gezeigt: Startplatz vom September); Hoehenverlauf zwischen den genannten
Werten angenommen; Wald am Landeplatz, Haus, Figuren: allgemeine Modelle (im Bild gekennzeichnet)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte, umland, zeit as Z
import welt
from c00_cold_open import ColdOpen
from c10_zweiter import taff_envelope, forest_stage, balloon_ropes, stand, zu, street_geo, flick, crew4, Schnitte, SC, NIGHT_ENV, MAP_ENV, TAFF, TAFF2
from d_gemein import heap

A0, A1 = 862.2, 923.3
C_DRIVE, C_SITE, C_UP, C_MAP, C_CLOUD, C_LAND, C_BAG, C_FIND, C_KNEEL, C_180 = 864.8, 868.6, 873.2, 878.9, 883.5, 899.4, 907.0, 909.4, 910.9, 918.6
AM = (1.0, 0.62, 0.18)
BAG = (15.0, -7.0)
B180 = -180.0                                   # Grenze im Landewald: 180 m suedlich (Angabe der Familie)
V_CREEP = 0.7                                   # Peter schleicht: 0,7 m/s

HP = (2.5, 8.5); HPA = math.atan2(HP[1], HP[0])   # Fallrichtung der Huelle
#                                # hier bleibt die zusammengefallene Huelle liegen (hinter der Familie, im Bild; Lage angenommen)

def land_free(x, y, r0=0.0):
    return math.hypot(x, y) < 11 or (0 < x < 22 and -11 < y < 3) or math.hypot(x - HP[0], y - HP[1]) < 8.0

class Juli(Schnitte):
    name, out, DUR = "c11-juli", "probe-juli.mp4", A1 - A0
    A0, A1 = A0, A1
    SHOTS = [(A0, "haus"), (C_DRIVE, "fahrt"), (C_SITE, "start"), (C_MAP, "wind"), (C_CLOUD, "wolke"), (C_BAG, "schleicht"), (C_FIND, "tuete_a"), (C_KNEEL, "tuete_b"), (C_180, "meter")]

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.w = w = co.w; self.h0 = co.h0; rng = np.random.default_rng(41)
        self.U = U = umland.Umland(R, w, terrain=False)
        self.fahrt = umland.Fahrt(U, orte.HAUS_S, orte.START, C_DRIVE - 0.3, C_SITE + 0.1, vor=0.30, bis=1.0, people=4)
        self.dot = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32))
        B = w.border(); i = int(np.argmin(np.abs(B[:, 0]) + 1e9 * (B[:, 1] > 0))); self.bp = B[i]
        ys = np.linspace(0, self.bp[1] + 180.0, 100); xs = self.bp[0] * np.linspace(0, 1, 100) + 700.0 * np.sin(np.linspace(0, math.pi, 100))
        self.track = np.stack([xs, ys, w.height(xs, ys)], 1); self.L_track = R.lines(self.track + np.array([0, 0, 2000.0]))
        self.wind = []                                                              # Windstriche: kurze Linien, die nach Sueden ziehen (Richtung = Flugrichtung, Staerke nur Sinnbild)
        for k in range(16):
            x = rng.uniform(-6500, 6500); y0 = rng.uniform(-1500, 3500); n = 40; yy = y0 - np.linspace(0, 9000, n); xx = x + self.bp[0] * np.linspace(0, 1, n) * 0.6 + 260.0 * np.sin(np.linspace(0, math.pi, n))
            self.wind.append((R.lines([np.stack([xx, yy, w.height(xx, yy) + 2000.0 + rng.uniform(-300, 300)], 1)]), rng.uniform(0, 1)))
        # ---- vor dem Haus: Aufbruch (Frank geht mit der Tasche zum Wagen)
        g = street_geo(door_open=False, lit=())
        I.put(g, orte.gespann(people=0), 3.2, -15.0, 0.05, 0.0)
        x, y, a = -1.15, -16.2, 1.45
        stand(g, "peter", x, y, a, lean=0.22, nod=0.3, reach=(zu((-1.25, -15.72, 1.06), x, y, a), zu((-0.75, -15.72, 1.06), x, y, a)))     # zurrt die Plane am Haenger fest
        stand(g, "doris", 3.6, -16.25, math.pi / 2, turn=-1.3, reach=((0.34, 0.16, 1.05), None), arms=((0.2, 0.3), (0.2, 0.3)))          # an der Wagentuer, schaut die Strasse hinunter
        stand(g, "andreas", 1.3, -13.7, -1.9, arms=((0.2, 0.3), (0.2, 0.3)), turn=0.5)
        self.street = R.mesh(g); self.s_pts = [(-1.15, -16.2), (3.6, -16.25), (1.3, -13.7)]
        self.zy_f, gs = I.gangphasen("frank", 12, "walk", reach=(None, (0.10, -0.26, 0.80)))
        for q in gs: I.rbox(q, (-0.08, -0.36, 0.46), (0.26, -0.22, 0.72), (0.30, 0.26, 0.20), 0.03)                                   # Tasche in der rechten Hand
        self.frank_w = [R.mesh(q) for q in gs]
        # ---- Ballon, Besatzung
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.ropes_l = balloon_ropes() + mo.rails(); self.ropes = R.lines(self.ropes_l)
        self.one = [R.mesh(q) for q in crew4()]                                     # vor dem Start: stehend, Blick nach aussen
        g = Geo()                                                                   # im Flug: geduckt, halten sich fest (Haltung angenommen)
        stand(g, "peter", -0.47, -0.45, math.atan2(0.45, 0.47), 0.16, reach=((0.33, 0.06, 1.62), None), arms=((0.9, 0.9), (0.9, 0.9)), nod=-0.5)
        stand(g, "doris", 0.56, -0.50, math.pi / 2, 0.16, kneel=True, arms=((1.2, 0.7), (1.2, 0.7)), lean=0.2, nod=0.3, turn=0.6)          # knien laengs der Kanten: nichts steckt in den Flaschen
        stand(g, "andreas", 0.52, 0.53, math.pi, 0.16, kneel=True, arms=((1.0, 1.0), (1.0, 1.0)), lean=0.3, nod=0.5)
        stand(g, "frank", -0.55, 0.42, -math.pi / 2, 0.16, kneel=True, arms=((1.3, 0.4), (1.3, 0.4)), nod=-0.3, turn=-0.6)
        self.crew = R.mesh(g)
        # ---- Landewald (Buehne): Boden als ein Netz, Baeume weit hinaus; Wolke als weiche Ballen (fern und nah)
        # Rueckmeldung 7: kein Baum darf verschwinden – statt R.hide werden die Baeume in den Sichtlinien der Boden-Einstellungen EINMAL weggelassen
        self.p0 = (2.6, -1.6)
        cams = welt.sichtachsen(self.cam_wolke, C_LAND, C_BAG + 0.3, 0.1) + welt.sichtachsen(self.cam_schleicht, C_BAG - 0.3, C_FIND + 0.3, 0.1) + welt.sichtachsen(self.cam_tuete, C_FIND - 0.3, C_180 + 0.3, 0.1)
        self.ground, self.trees = forest_stage(R, rng, n=9500, rmax=560.0, is_free=land_free, dense=(1100, 70.0), cams=cams, radius=5.0)
        self.NB = 230; self.blob = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 14, 9), np.zeros((self.NB, 7), np.float32))
        a = rng.uniform(0, 2 * math.pi, self.NB); r = np.where(np.arange(self.NB) < 150, rng.uniform(95, 330, self.NB), rng.uniform(55, 110, self.NB))
        self.bxy = np.stack([r * np.cos(a), r * np.sin(a)], 1); self.boff = rng.uniform(0, 700, self.NB); self.bs = np.where(np.arange(self.NB) < 150, rng.uniform(26, 70, self.NB), rng.uniform(9, 22, self.NB))
        self.f_pts = [(3.4, 1.6), (3.75, 0.95), (4.38, 1.42)]
        self.fam = []                                                               # nach der Landung: alle vier leben (einzeln, leuchten nacheinander auf)
        for key, (x, y), a, kw in (("doris", self.f_pts[0], -1.2, dict(kneel=True, lean=0.15, nod=0.2, reach=((0.36, 0.14, 0.62), (0.36, -0.14, 0.62)))),
                                   ("andreas", self.f_pts[1], 1.9, dict(sit=True, seat=0.02, arms=((0.6, 1.2), (0.6, 1.2)), nod=0.4)),
                                   ("frank", self.f_pts[2], -2.5, dict(kneel=True, lean=0.28, nod=0.25, turn=0.5, arms=((0.7, 1.1), (0.7, 1.1))))):   # Rueckmeldung 6, Punkt 27: der Aeltere kauert dicht bei Mutter und Bruder (vorher stand er abseits)
            g = Geo(); stand(g, key, x, y, a, **kw); self.fam.append(R.mesh(g))
        self.p0 = (2.6, -1.6); self.p1 = (BAG[0] - 0.75, BAG[1] + 0.25); self.pang = math.atan2(self.p1[1] - self.p0[1], self.p1[0] - self.p0[0])
        g = Geo(); stand(g, "peter", self.p0[0], self.p0[1], self.pang, arms=((0.2, 0.3), (0.2, 0.3)), turn=0.3, nod=-0.1); self.peter_s = R.mesh(g)
        self.zy, gs = I.gangphasen("peter", 12, "schleichen"); self.peter_w = [R.mesh(q) for q in gs]                                  # schleicht geduckt (Gehzyklus)
        x, y = self.p1; g = Geo(); stand(g, "peter", x, y, self.pang, kneel=True, lean=0.35, nod=0.55, reach=(zu((BAG[0] - 0.12, BAG[1] + 0.16, 0.16), x, y, self.pang), None), arms=((0.8, 1.0), (0.8, 1.0))); self.peter_k = R.mesh(g)
        g = Geo(); paper = (0.74, 0.64, 0.46); sub = Geo()                           # zerknitterte Papiertuete, flach liegend: Boden-Falz, Knitterwellen, gezackter Rand, angedeuteter Aufdruck (nicht lesbar)
        r2 = np.random.default_rng(5); nx, ny = 15, 9; P = np.zeros((nx, ny, 3))
        for i in range(nx):
            for j in range(ny):
                u, v = i / (nx - 1.0), j / (ny - 1.0); x = -0.19 + 0.38 * u; y = (-0.115 + 0.23 * v) * (1.0 - 0.10 * u)
                rand = min(v, 1 - v) * 2.0; z = 0.012 + (0.050 - 0.026 * u) * rand ** 0.5 + 0.012 * math.sin(9.0 * u + 3.0 * v) * rand + 0.006 * r2.uniform(-1, 1) * rand
                if i == nx - 1: x += 0.012 * (j % 2)                                  # gezackter Oeffnungsrand
                P[i, j] = (x, y, z)
        I.gitter(sub, P, paper); I.rbox(sub, (-0.215, -0.118, 0.0), (-0.165, 0.118, 0.034), tuple(c * 0.86 for c in paper), 0.012)       # gefalteter Boden
        sub.box((-0.19, -0.115, 0.0), (0.19, 0.115, 0.010), tuple(c * 0.80 for c in paper))
        dr = (0.36, 0.13, 0.10)                                                      # Aufdruck: Kringel (Brezel-Zeichen) und drei Zeilen, 8 mm ueber dem Papier
        for k in range(10):
            a = 2 * math.pi * k / 10; sub.box((-0.075 + 0.030 * math.cos(a) - 0.008, 0.030 * math.sin(a) - 0.008, 0.066), (-0.075 + 0.030 * math.cos(a) + 0.008, 0.030 * math.sin(a) + 0.008, 0.072), dr)
        for k, (y0, ln) in enumerate(((0.040, 0.13), (0.004, 0.10), (-0.032, 0.115))): sub.box((-0.02, y0 - 0.009, 0.058 - 0.004 * k), (-0.02 + ln, y0 + 0.009, 0.066 - 0.004 * k), dr)
        mo._put(g, sub, BAG[0], BAG[1], 0.0, 0.5); self.bag = R.mesh(g)
        g = Geo()                                                                   # Waldboden: Farn, Wurzeln, ein liegender Stamm
        for _ in range(60):
            x, y = rng.uniform(-6, 26), rng.uniform(-14, 8); s = rng.uniform(0.25, 0.5)
            if math.hypot(x, y) < 2.2 or math.hypot(x - BAG[0], y - BAG[1]) < 0.9 or min(math.hypot(x - a, y - b) for a, b in self.f_pts + [self.p0]) < 0.8: continue
            ux, uy = x - self.p0[0], y - self.p0[1]; along = ux * math.cos(self.pang) + uy * math.sin(self.pang); quer = abs(-ux * math.sin(self.pang) + uy * math.cos(self.pang))
            if -1 < along < 15 and quer < 0.8: continue                                 # Peters Weg bleibt frei
            if math.hypot(x - HP[0], y - HP[1]) < 6.4: continue        # nichts steckt im Stoffhaufen
            g.revolve([(1e-3, 0.0), (s, 0.10 * s), (0.6 * s, 0.5 * s), (1e-3, 0.3 * s)], 6, (0.10, 0.22, 0.15) if rng.uniform() < 0.7 else (0.16, 0.20, 0.13), center=(x, y, 0), smooth=False)
        I.limb(g, (9.0, -9.5, 0.22), (13.5, -10.6, 0.2), 0.22, 0.18, (0.20, 0.15, 0.11), 8)
        self.floor = R.mesh(g)
        # ---- die zusammengefallene Huelle als Stoffhaufen (wie in c12/c13), in den Farben des zweiten Ballons
        st = [tuple(np.array(c) * k) for c, k in ((TAFF, 0.9), (TAFF2, 0.9), (TAFF, 1.0), (TAFF2, 1.0))]; self.heap = R.mesh(heap(10.5, 7.0, 1.5, stripes=st, seed=8))
        # ---- Kleinzeug am Boden (Rueckmeldung 6, Punkt 33): Grasbueschel, Steine, Laub, Zweige – dicht um die Tuete, lockerer auf der Lichtung.
        # Nichts liegt unter der Tuete, auf Peters Weg oder unter den Figuren; nur in der Nahsicht gezeichnet (in der Ferne waeren es flimmernde Punkte).
        g = Geo(); r3 = np.random.default_rng(77); ca, sa = math.cos(self.pang), math.sin(self.pang); Lw = math.hypot(self.p1[0] - self.p0[0], self.p1[1] - self.p0[1])
        def frei(x, y):
            if math.hypot(x - BAG[0], y - BAG[1]) < 0.36 or math.hypot(x, y) < 1.7 or not land_free(x, y): return False
            if math.hypot(x - HP[0], y - HP[1]) < 6.2: return False
            if min(math.hypot(x - a, y - b) for a, b in self.f_pts + [self.p0, self.p1]) < 0.8: return False
            ux, uy = x - self.p0[0], y - self.p0[1]; return not (-0.6 < ux * ca + uy * sa < Lw + 0.5 and abs(-ux * sa + uy * ca) < 0.45)
        def ort(nah):
            while True:
                if nah: a, r = r3.uniform(0, 6.283), 4.2 * math.sqrt(r3.uniform()); x, y = BAG[0] + r * math.cos(a), BAG[1] + r * math.sin(a)
                else: x, y = r3.uniform(-8, 24), r3.uniform(-12, 9)
                if frei(x, y): return x, y
        for i in range(210):                                                          # Grasbueschel: fuenf bis acht duenne Halme
            x, y = ort(i < 80); s_ = r3.uniform(0.10, 0.24); gc = np.array((0.11, 0.23, 0.13)) * r3.uniform(0.8, 1.25)
            for _ in range(int(r3.integers(5, 9))):
                a = r3.uniform(0, 6.283); t = r3.uniform(0.15, 0.6); hh = s_ * r3.uniform(0.55, 1.0); b0 = (x + 0.02 * math.cos(a), y + 0.02 * math.sin(a), 0.0)
                I.limb(g, b0, (b0[0] + hh * t * math.cos(a), b0[1] + hh * t * math.sin(a), hh), 0.009, 0.0015, tuple(gc * r3.uniform(0.85, 1.15)), 4)
        for i in range(90):                                                           # Steine: flache Brocken, halb im Boden
            x, y = ort(i < 34); rx = r3.uniform(0.03, 0.08); c = np.array((0.25, 0.25, 0.24)) * r3.uniform(0.75, 1.15)
            I.add(g, Geo().sphere((0, 0, 0), 1.0, tuple(c), 0.0, 9, 6), I.tr(x, y, 0.2 * rx) @ I.rz(r3.uniform(0, 3.14)) @ I.sc(rx, rx * r3.uniform(0.6, 0.9), rx * r3.uniform(0.4, 0.6)))
        LC = ((0.30, 0.20, 0.10), (0.36, 0.27, 0.10), (0.22, 0.16, 0.09), (0.28, 0.14, 0.08))
        for i in range(420):                                                          # Laub: kleine Blaetter, eine Spitze leicht angehoben (nichts liegt deckungsgleich auf dem Boden)
            x, y = ort(i < 190); a = r3.uniform(0, 6.283); l = r3.uniform(0.05, 0.085); w_ = l * r3.uniform(0.5, 0.7); c, s2 = math.cos(a), math.sin(a); z1 = r3.uniform(0.012, 0.035)
            q = [(-l / 2, 0, 0.006), (0, -w_ / 2, 0.006 + 0.3 * z1), (l / 2, 0, 0.006 + z1), (0, w_ / 2, 0.006 + 0.5 * z1)]
            g.quads([[(x + u * c - v * s2, y + u * s2 + v * c, z) for u, v, z in q]], tuple(np.array(LC[int(r3.integers(4))]) * r3.uniform(0.8, 1.1)))
        for i in range(26):                                                           # Zweige
            x, y = ort(i < 12); a = r3.uniform(0, 6.283); l = r3.uniform(0.25, 0.6)
            if frei(x + l * math.cos(a), y + l * math.sin(a)): I.limb(g, (x, y, 0.012), (x + l * math.cos(a), y + l * math.sin(a), 0.02), 0.011, 0.005, (0.20, 0.15, 0.11), 5)
        self.klein = R.mesh(g)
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

    # ------------------------------------------------------------------------------------------------ Hilfen
    def alt(self, ta):
        return float(np.interp(ta, [C_UP, 876.4, 880.2, 889.9, 899.6, 902.2], [0.0, 1000.0, 2000.0, 2000.0, 55.0, 0.0]))

    def G(self, ta, a, b, k=0.5):
        return tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)

    def meter(self, o, ta, a, col=AMBER):
        h = self.alt(ta)
        o.text((W - 96, 132), "%s M" % format(int(round(h / 10.0) * 10), ","), "InterDisplay-Bold.otf", 50, col, a, "r", 1.0)
        o.text((W - 98, 100), "ALTITUDE", "Inter-SemiBold.otf", 17, TEXT_DIM, a, "r", 4.0)

    def over(self, o):
        ta = self.ta
        Z.faden(o, ta, 862.6, 868.2, ["idee", "ballon1", Z.S("flug2", 863.7)], zahl="16 MONTHS SINCE THE DECISION")      # "July the fourth": 7. Maerz 1978 -> 4. Juli 1979 = knapp 16 Monate

    def frame(self, t):
        self.ta = t + A0; return Schnitte.frame(self, t)

    def camk(self, K, ta, rel=False):
        """Kamerafahrt; rel=True: Kamera haengt am Ballon (wirkliche Hoehe wird addiert)."""
        h = self.alt(ta) if rel else 0.0; c = campath(K, ta); return Cam((c.target[0], c.target[1], c.target[2] + h), c.dist, c.az, c.el)

    # ------------------------------------------------------------------------------------------------ 862.2: Aufbruch vor dem Haus
    def k_haus(self, ta):
        R = self.R; cam = campath([(A0, (1.2, -14.2, 1.3, 8.2, 26, 10)), (C_DRIVE + 0.3, (1.6, -14.4, 1.2, 7.2, 17, 8))], ta); o = Overlay(cam)
        R.env.update(**NIGHT_ENV); R.shadow(None)
        R.lights = [((7.5, -14.3, 4.4), 17.0, (0.95, 0.88, 0.66)), ((-2, -12, 6), 30.0, (0.24, 0.27, 0.36)), ((0.0, -6.0, 2.5), 8.0, (0.25, 0.22, 0.18))]
        R.begin(cam, fog=0.004); R.draw(self.street)
        v = 1.1; y = -7.0 - v * (ta - A0); weg = v * (ta - A0 + 2.0)
        I.schatten(R, cam, [(x, yy, 0.06, 0.36) for x, yy in self.s_pts] + [(0.0, y, 0.05, 0.34), (1.2, -15.0, 0.06, 4.6, 1.15, 0.0)], 0.5)
        R.draw(self.frank_w[int(weg / self.zy_f * 12) % 12], I.place(0.0, y, 0.035, -math.pi / 2))
        o.note("House, street, car and figures are generic models – not the real places or people", pulse(ta, A0 + 0.6, C_DRIVE - 0.4) * 0.0)
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ 864.8: Fahrt ueber die Karte
    def k_fahrt(self, ta):
        R, co = self.R, self.co; cam = self.fahrt.cam_fern(ta, az=180.0, el=46.0, rand=1.1); o = Overlay(cam)
        R.env.update(**MAP_ENV); R.shadow(None); R.lights = []
        R.begin(cam, zs=1.0, z0=0.0); co.ground(cam.dist); self.U.draw(cam, ta=ta); self.fahrt.draw(cam, ta)
        a = pulse(ta, C_DRIVE, C_SITE, 0.3, 0.3)
        self.U.labels(o, cam, a, big=("Pößneck",), only=())
        o.tag((self.bp[0] + 3000, self.bp[1] + 300, self.bp[2] + 40), "THE BORDER", a, 120, -46, 22, RED)
        o.tag((0, 0, self.h0), "LAUNCH SITE", pulse(ta, 866.6, C_SITE, 0.3, 0.3), -120, -50, 20, TEXT_DIM)
        o.picture("c-familie-auto", ta, C_DRIVE + 0.2, C_SITE - 0.2, "r", 470, 200, None)
        return self.fin(o, thr=0.75)

    # ------------------------------------------------------------------------------------------------ 868.6: Lichtung (Welt aus c00), Start
    def k_start(self, ta):
        R, co = self.R, self.co; h0 = self.h0; h = self.alt(ta); fl = flick(ta)
        K = [(C_SITE - 0.3, (0, 0, h0 + 2.0, 13.5, -52, 6)), (C_UP, (0, 0, h0 + 2.4, 11.0, -110, 4)), (875.4, (0, 0, h0 + 9.0, 44.0, -124, -16)), (C_MAP + 0.3, (0, 0, h0 + 11.0, 72.0, -134, -24))]
        cam = self.camk(K, ta, True); o = Overlay(cam); d = cam.dist
        R.env.update(**NIGHT_ENV); R.shadow(None); burn = 0.55 + 0.45 * ramp(ta, C_UP - 1.2, C_UP)
        R.lights = [((0, 0, h0 + h + 3.2), 70.0, tuple(2.4 * burn * fl * q for q in (1.0, 0.56, 0.22))), ((0, -30, h0 + h + 30), 90.0, (0.5, 0.55, 0.7))]
        R.begin(cam, fog=0.0026, sky=1.0)
        co.ground(d); R.draw(co.trees)
        if h < 6: I.schatten(R, cam, [(0.0, 0.0, h0, 1.2 + 0.15 * h)], 0.5 * (1 - h / 6.0), hub=0.08)
        M = np.diag([SC, SC, SC, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - SC) + h0 + h
        R.draw(self.env, M, emis=0.35 + 0.5 * burn * fl)
        Mp = np.eye(4); Mp[2, 3] = h0 + h; R.draw(self.platform, Mp)
        R.lprog["VP"].write((cam.VP @ Mp).T.astype("f4").tobytes()); R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, 0.85 * (1 - ramp(d, 30.0, 60.0)), 0.4); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        for m, g_ in zip(self.one, (self.G(ta, 868.7, 869.5), self.G(ta, 869.4, 870.2), self.G(ta, 870.2, 871.4), self.G(ta, 870.5, 871.4))): R.draw(m, Mp, glow=g_)
        fz = 0.7 + 0.6 * ramp(ta, C_UP - 1.2, C_UP)
        Mf = np.diag([1.0, 1.0, fz, 1.0]); Mf[2, 3] = 2.30 * (1 - fz) + h0 + h; R.draw(self.flame, Mf, emis=3.2 * fl, lit=0)
        a = pulse(ta, 871.4, C_UP + 0.4)
        o.text((96, 92), "1:30 AM", "InterDisplay-Bold.otf", 40, TEXT, a, "l", 1.0); o.text((96, 144), "4 JULY 1979", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 3.0)
        self.meter(o, ta, pulse(ta, 875.6, C_MAP, 0.4, 0.3))
        o.note("Terrain: Mapzen terrain tiles · forest: © OpenStreetMap contributors (today) · launch site only approximate · balloon and figures: generic models, colours assumed", pulse(ta, C_SITE + 0.4, C_MAP - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ 878.9: der Wind traegt sie nach Sueden
    def k_wind(self, ta):
        R, co = self.R, self.co; by = self.bp[1]
        cam = campath([(C_MAP - 0.3, (0, by / 2 - 600, self.h0, 21000, 186, 37)), (C_CLOUD + 0.3, (300, by / 2 - 1000, self.h0, 18500, 178, 33))], ta); o = Overlay(cam)
        R.env.update(**MAP_ENV); R.shadow(None); R.lights = []
        R.begin(cam, zs=1.0, z0=0.0); co.ground(cam.dist); self.U.draw(cam, ta=ta)
        u = 0.06 + 0.50 * ramp(ta, C_MAP - 0.5, C_CLOUD + 0.5); k = u * (len(self.track) - 1); j = int(k); c = self.track[j] + (self.track[j + 1] - self.track[j]) * (k - j)
        wa = ramp(ta, 880.3, 881.0) * (1 - ramp(ta, C_CLOUD - 0.2, C_CLOUD + 0.3))
        for ln, ph in self.wind:                                                     # Windstriche ziehen nach Sueden
            q = ((ta - C_MAP) * 0.22 + ph) % 1.0; R.line(ln, (0.72, 0.82, 1.0), 2.0, 0.55 * wa * math.sin(math.pi * q), 1.0, frm=max(0.0, q - 0.16), to=q, depth=False)
        R.line(self.L_track, AMBER, 3.0, 0.9, 1.6, to=u, dash=500.0, depth=False)
        S = 45.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = (c[0], c[1], c[2] + 2000.0 - mo.MOUTH_Z * S)
        R.draw(self.env, M, emis=1.3)
        a = pulse(ta, C_MAP, C_CLOUD, 0.3, 0.3)
        self.U.labels(o, cam, a, only=())
        o.tag((self.bp[0] - 2500, self.bp[1] + 200, self.bp[2] + 40), "THE BORDER", pulse(ta, 881.6, C_CLOUD, 0.3, 0.3), -130, 60, 26, RED)
        o.tag((c[0], c[1], c[2] + 2000.0 + S * 12), "2,000 M", a, 120, -50, 26, AMBER)
        o.note("Terrain: Mapzen terrain tiles · roads: today's map · launch site and track only approximate · wind streaks symbolic · balloon not to scale", a)
        return self.fin(o, thr=0.75)

    # ------------------------------------------------------------------------------------------------ Landewald (Buehne): gemeinsame Zeichnung
    def wald(self, ta, cam, peter, lights=None, fog=None, tuete=0.0):
        R = self.R; h = self.alt(ta); fl = flick(ta); d = cam.dist
        cloud = ramp(ta, C_CLOUD + 0.2, 886.0) * (1 - ramp(ta, 898.8, 900.4)); wet = ramp(ta, 886.0, 889.8); landed = ramp(ta, 901.6, 903.0); burn = 1 - landed
        e = dict(NIGHT_ENV); e["sunCol"] = tuple(c * (1 - 0.6 * cloud) for c in NIGHT_ENV["sunCol"]); e["stars"] = 1.0 - cloud; R.env.update(**e); R.shadow(None)
        if lights is None:
            lights = [((0, 0, h + 3.2), 70.0, tuple(2.4 * burn * fl * q for q in (1.0, 0.56, 0.22))), ((0, -30, h + 30), 90.0, (0.5, 0.55, 0.7))]
            if ta >= 902.0: lights.append(((4.0, -1.0, 2.8), 10.0, tuple(ramp(ta, 902.0, 903.4) * q for q in (0.50, 0.55, 0.68))))
        R.lights = lights; R.hide = 0.0                                                 # Baeume: feste Schneisen (forest_stage(cams=…)), nichts wird ausgeblendet
        R.begin(cam, fog=fog if fog is not None else (0.0022 + 0.012 * cloud), sky=1.0 - 0.8 * cloud)
        R.draw(self.ground); R.draw(self.trees); R.draw(self.floor)
        ak = 1.0 - ramp(d, 13.0, 21.0)                                                  # Kleinzeug nur in der Nahsicht
        if ak > 0: R.draw(self.klein, alpha=ak if ak < 0.999 else 1.0)
        if cloud > 0:                                                                 # Wolke: ferne grosse und nahe kleine Ballen ziehen vorbei (Sichtlinie zum Ballon bleibt frei)
            sc = (ta - C_CLOUD) * 9.0 + float(np.interp(ta, [889.9, 899.6], [0, 1])) * 2600.0
            z = h - 350.0 + (self.boff + sc) % 700.0; e_ = np.sin(np.pi * ((self.boff + sc) % 700.0) / 700.0) ** 0.6
            D = np.concatenate([self.bxy, z[:, None], (self.bs * e_ * cloud)[:, None], np.tile(np.array([[0.30, 0.33, 0.42]]), (self.NB, 1))], 1).astype(np.float32)
            D[np.linalg.norm(D[:, :3] - cam.eye.astype(np.float32), axis=1) < D[:, 3] * 1.25 + 2.0, 3] = 0.0          # die Kamera steckt nie in einem Ballen
            hd = R.hide; R.hide = min(12.0, d * 0.25); R.draw(R.instances(self.blob, D), emis=0.0); R.hide = hd
        if True:                                                                      # Ballon: faellt neben die Familie (HP) und bleibt dort als Stoffhaufen liegen (bis zum Ende der Szene)
            fall = ramp(ta, 901.8, 904.6); ae = 1.0 - ramp(ta, 904.1, 904.7); kipp = 1.36 * ramp(ta, 901.9, 904.3); flach = 1 - 0.86 * ramp(ta, 902.5, 904.6)
            hgt = SC * (1 - 0.30 * fall); sag = (1 - 0.07 * wet) * (1 - 0.25 * fall); zm = mo.MOUTH_Z + h - 2.9 * fall                 # die Huelle kippt um ihre Oeffnung nach Norden, faellt in sich zusammen
            M = np.diag([SC * sag, SC * sag, hgt, 1.0]); M[2, 3] = mo.MOUTH_Z * (1 - hgt) + h - 2.9 * fall
            M = np.diag([1.0, 1.0, flach, 1.0]) @ I.tr(0, 0, zm) @ I.rz(HPA) @ I.ry(kipp) @ I.rz(-HPA) @ I.tr(0, 0, -zm) @ M
            hd = R.hide; R.hide = 0.0
            # Reihenfolge und Tiefen-Vorlauf (Rueckmeldung 7, Block 6: Flimmern bei 7:38): beim Ausblenden lagen Vorder- und Rueckseite der flachen
            # Huelle durchscheinend uebereinander -> Muster. Jetzt: Plattform und Haufen zuerst, dann die Huelle als EINE Schicht.
            Mp = np.eye(4); Mp[2, 3] = h; R.draw(self.platform, Mp)
            ah = ramp(ta, 904.0, 904.6)
            if ah > 0: R.draw(self.heap, I.place(HP[0], HP[1], 0.0, HPA) @ np.diag([1.0, 1.0, 0.55 + 0.45 * ah, 1.0]), alpha=ah if ah < 0.999 else 1.0)
            if ae > 0:
                kw = dict(emis=(0.35 + 0.5 * burn * fl) * (1 - 0.45 * wet), tint=(0.10, 0.13, 0.20, 0.42 * wet), glow=self.G(ta, 886.0, 889.9, 0.14))
                if ae < 0.999: R.draw(self.env, M, depth_only=True); R.ctx.depth_func = "<="; R.draw(self.env, M, alpha=ae, **kw); R.ctx.depth_func = "<"
                else: R.draw(self.env, M, **kw)
            if landed < 0.5:
                R.draw(self.crew, Mp, glow=self.G(ta, 893.6, 899.2, 0.10))
                R.lprog["VP"].write((cam.VP @ Mp).T.astype("f4").tobytes()); R.line(self.ropes, (0.8, 0.8, 0.78), 1.6, 0.85 * (1 - ramp(d, 30.0, 60.0)), 0.4); R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
            if burn > 0.02:
                Mf = np.diag([1.0, 1.0, 1.3, 1.0]); Mf[2, 3] = 2.30 * (1 - 1.3) + h; R.draw(self.flame, Mf, emis=3.2 * fl * burn, lit=0)
            R.hide = hd
        if ta >= C_LAND:
            a = min(0.9999, ramp(ta, 902.4, 903.4))
            if a > 0:
                al = a if a < 0.999 else 1.0; pts = [(x, y, 0.0, 0.36) for x, y in self.f_pts]
                if peter is not None: pts.append((peter[1], peter[2], 0.0, 0.38))
                hd = R.hide; R.hide = 0.0; I.schatten(R, cam, pts, 0.45 * a)
                for i, m in enumerate(self.fam): R.draw(m, alpha=al, glow=tuple(0.30 * q * pulse(ta, 903.6 + 0.3 * i, 906.6, 0.25, 0.6) for q in AM))
                if peter is not None: R.draw(peter[0], peter[3], alpha=al, glow=tuple(0.30 * q * max(pulse(ta, 903.3, 906.6, 0.25, 0.6), 0.6 * pulse(ta, 907.0, 918.0, 0.3, 0.6)) for q in AM))
                R.draw(self.bag, glow=tuple(q * (0.05 + 0.12 * tuete) for q in AM)); R.hide = hd

    # ------------------------------------------------------------------------------------------------ 883.5: Wolke, Absturz, Landung
    def cam_wolke(self, ta):
        K = [(C_CLOUD - 0.3, (0, 0, 9, 60, -30, -6)), (886.0, (0, 0, 8, 42, -16, -2)), (893.4, (0, 0, 3.0, 20, 4, 2)), (896.0, (0, 0, 1.5, 7.5, 16, 6)), (898.6, (0, 0, 1.6, 9.0, 24, 8)), (C_LAND, (0, 0, 9, 60, 24, 4)), (902.2, (0, 0, 7, 52, 26, 12)),
             (904.4, (3.2, 0.6, 1.2, 13, 34, 16)), (C_BAG + 0.3, (3.4, 0.6, 1.1, 8.5, 46, 12))]
        return self.camk(K, ta, True)

    def k_wolke(self, ta):
        cam = self.cam_wolke(ta); o = Overlay(cam); h = self.alt(ta)
        self.wald(ta, cam, (self.peter_s, self.p0[0], self.p0[1], None))
        self.meter(o, ta, pulse(ta, C_CLOUD, 903.0, 0.3, 0.6), RED if (ta > 889.9 and h > 1) else AMBER)
        o.note("Symbolic scene · altitude between the stated values (1,000 m, 2,000 m, ground) is assumed · forest and figures are generic models", pulse(ta, C_CLOUD + 0.5, C_BAG - 0.4))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ 907.0: Peter schleicht davon
    def creep(self, ta, t0, s0):
        """Peter im Schleichgang: s0 = Wegstrecke (ab p0) zur Zeit t0. -> (Netz, x, y, Matrix)"""
        s = s0 + V_CREEP * (ta - t0); x = self.p0[0] + s * math.cos(self.pang); y = self.p0[1] + s * math.sin(self.pang)
        return (self.peter_w[int(max(s, 0.0) / self.zy * 12) % 12], x, y, I.place(x, y, 0.0, self.pang))

    def cam_schleicht(self, ta):
        return campath([(C_BAG - 0.3, (5.2, -2.4, 0.9, 11.0, 34, 12)), (C_FIND + 0.3, (6.4, -3.0, 0.9, 10.0, 26, 13))], ta)

    def k_schleicht(self, ta):
        cam = self.cam_schleicht(ta); o = Overlay(cam)
        self.wald(ta, cam, self.creep(ta, C_BAG, 0.0) if ta > C_BAG else (self.peter_s, self.p0[0], self.p0[1], None),
                  lights=[((5.0, -3.0, 3.2), 13.0, (0.62, 0.68, 0.84)), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7)), ((2.0, 5.0, 3.0), 10.0, (0.25, 0.27, 0.34))], fog=0.006)
        o.note("Symbolic scene: forest and figures are generic models", pulse(ta, C_BAG + 0.5, C_FIND - 0.3))
        return self.fin(o)

    # ------------------------------------------------------------------------------------------------ 909.4: die Baeckertuete
    def cam_tuete(self, ta):
        bx, by_ = BAG
        K = [(C_FIND - 0.3, (bx - 2.6, by_ + 0.7, 0.8, 8.4, 4, 14)), (911.2, (bx - 0.6, by_ - 0.3, 0.5, 4.8, -34, 16)), (914.6, (bx - 0.05, by_ - 0.04, 0.14, 2.0, -52, 24)), (C_180 + 0.3, (bx, by_ - 0.04, 0.12, 1.7, -58, 26))]
        return campath(K, ta)

    def tuete(self, ta, kniet):
        bx, by_ = BAG; L = math.hypot(self.p1[0] - self.p0[0], self.p1[1] - self.p0[1])
        cam = self.cam_tuete(ta); o = Overlay(cam); lamp = 0.5 + 0.5 * ramp(ta, 910.6, 912.0)
        peter = (self.peter_k, self.p1[0], self.p1[1], None) if kniet else self.creep(ta, C_KNEEL, L)
        self.wald(ta, cam, peter, fog=0.006, tuete=ramp(ta, 910.6, 911.6),
                  lights=[((bx - 0.4, by_ - 0.9, 1.3), 6.0, tuple(lamp * q for q in (1.15, 1.08, 0.95))), ((bx - 3.0, by_ + 2.0, 3.5), 14.0, (0.50, 0.55, 0.70)), ((0, -30, 30), 90.0, (0.5, 0.55, 0.7))])
        o.tag((bx, by_, 0.14), "PRINT: A BAKERY IN EAST GERMANY", pulse(ta, 916.3, C_180, 0.4, 0.3), 150, -120, 22, RED)
        o.note("Symbolic scene: forest, figure and paper bag are generic models", pulse(ta, C_FIND + 0.5, C_180 - 0.4))
        return self.fin(o)

    def k_tuete_a(self, ta): return self.tuete(ta, False)
    def k_tuete_b(self, ta): return self.tuete(ta, True)

    # ------------------------------------------------------------------------------------------------ 918.6: 180 Meter
    def k_meter(self, ta):
        R = self.R; cam = campath([(C_180 - 0.3, (4, -70, 18, 260, 178, 30)), (921.4, (10, -90, 18, 390, 180, 40)), (A1, (11, -91, 18, 405, 180.5, 41.5))], ta); o = Overlay(cam)
        R.env.update(**NIGHT_ENV); R.shadow(None); R.lights = [((0, 0, 30), 120.0, (0.5, 0.55, 0.7))]
        R.begin(cam, fog=0.0011, sky=1.0)
        R.draw(self.ground); R.draw(self.trees)
        R.line(self.b180, RED, 4.0, 1.0, 2.4, depth="vorn")
        R.line(self.l180, AMBER, 3.2, 1.0, 2.0, to=ramp(ta, C_180 + 0.3, C_180 + 1.6), dash=10.0, depth=False)
        R.line(self.fields, (0.80, 0.86, 0.95), 1.8, ramp(ta, 921.2, 922.0), 1.0, depth=False)
        R.draw(R.instances(self.dot, np.array([[0, 0, 21.0, 3.5, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
        p = cam.px((0, -90, 21))
        if p: o.text((p[0] - 26, p[1] - 26), "180 M", "InterDisplay-Bold.otf", 52, AMBER, pulse(ta, C_180 + 1.0, A1), "r", 1.0)
        o.tag((-170, B180, 21), "THE BORDER", pulse(ta, C_180 + 0.4, A1), -90, -50, 24, RED)
        p = cam.px((94, -196, 21))
        if p: o.text((p[0], p[1] - 30), "2 FOOTBALL FIELDS", "Inter-Bold.otf", 19, TEXT, pulse(ta, 921.3, A1), "m", 2.5)
        o.note("Symbolic forest, looking south · 180 m as reported by the family · the border line is drawn straight", pulse(ta, C_180 + 0.5, A1 - 0.3))
        return self.fin(o)

if __name__ == "__main__":
    run(Juli())
