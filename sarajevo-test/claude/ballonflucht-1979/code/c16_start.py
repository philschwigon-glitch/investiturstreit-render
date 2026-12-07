"""Der Start in der Nacht zum 16. September 1979 (21:00-22:18 der Aufnahme): Fahrt zur Lichtung, lauschen, der Ballon
richtet sich auf, die Grenze 10 km suedlich, vier Halteseile, das vierte reisst nicht ab, Brand, Loch im Stoff.
Welt und Modelle aus dem Cold Open. Fahrweg, Fahrzeuge, Lage der Seile und des Brandflecks: angenommen."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
from c00_cold_open import ColdOpen

A0, A1 = 1260.6, 1338.5
C_CLEAR, C_RISE, C_PLATE, C_SOUTH, C_ROPES, C_TILT = 1270.6, 1280.8, 1292.7, 1297.8, 1306.5, 1318.4
CUTS = (C_CLEAR, C_PLATE, C_ROPES)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
PN = LL(11.5936, 50.6944)
STAKE = [(-8.0, -6.0), (8.0, -6.0), (8.0, 7.0), (-8.0, 7.0)]              # Pfloecke der Halteseile (angenommen); Seil 0 haelt
CORN = [(-0.7, -0.7), (0.7, -0.7), (0.7, 0.7), (-0.7, 0.7)]

def vehicles():
    g = Geo(); body = (0.50, 0.60, 0.66)
    g.box((-2.05, -0.80, 0.32), (2.05, 0.80, 0.86), body); g.box((-1.0, -0.72, 0.86), (0.9, 0.72, 1.36), (0.14, 0.18, 0.24)); g.box((-1.04, -0.74, 1.36), (0.94, 0.74, 1.42), body)
    for sx in (-1.3, 1.3):
        for sy in (-0.82, 0.70): g.box((sx - 0.30, sy, 0.0), (sx + 0.30, sy + 0.12, 0.60), (0.06, 0.06, 0.07))
    g.box((-5.4, -0.75, 0.45), (-2.9, 0.75, 0.55), (0.30, 0.30, 0.32)); g.box((-5.4, -0.75, 0.55), (-2.9, 0.75, 0.95), (0.36, 0.30, 0.24)); g.box((-2.9, -0.04, 0.45), (-2.05, 0.04, 0.52), (0.3, 0.3, 0.32))
    for sy in (-0.86, 0.74): g.box((-4.45, sy, 0.0), (-3.85, sy + 0.12, 0.60), (0.06, 0.06, 0.07))
    g.box((-8.4, -0.10, 0.35), (-7.2, 0.10, 0.75), (0.45, 0.14, 0.12)); g.box((-7.5, -0.28, 0.95), (-7.4, 0.28, 1.0), (0.2, 0.2, 0.22))             # Moped
    for sx in (-8.5, -7.25): g.box((sx - 0.26, -0.04, 0.0), (sx + 0.26, 0.04, 0.52), (0.06, 0.06, 0.07))
    return g

class Start:
    name, out, DUR = "c16-start", "probe-start.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.h0 = h0 = co.h0; w = co.w
        self.frank = R.mesh(mo.people([4])); self.rest = R.mesh(mo.people([0, 1, 2, 3, 5, 6, 7]))
        self.rope = [R.lines([np.array([[c[0], c[1], 0.9], [s[0], s[1], 0.05]], np.float32)]) for c, s in zip(CORN, STAKE)]
        self.rails = R.lines(mo.rails()); self.hang = R.lines(mo.ropes())
        g = Geo()
        for s in STAKE: g.box((s[0] - 0.06, s[1] - 0.06, 0.0), (s[0] + 0.06, s[1] + 0.06, 0.45), (0.5, 0.42, 0.3))
        self.stakes = R.mesh(g)
        sub = vehicles(); g = Geo(); mo._put(g, sub, 17.0, -8.0, 0.0, 2.6); self.cars = R.mesh(g)
        g = Geo()
        for i in range(6):
            for j in range(3): g.box((-1.2 + 0.02 * i, -0.75 + 0.5 * j, 0.10 * i), (1.2 - 0.02 * i, -0.25 + 0.5 * j, 0.10 * i + 0.10), mo.PALETTE[(i * 3 + j * 5) % len(mo.PALETTE)])
        self.bundle = R.mesh(g)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((8, 7), np.float32))
        ys = np.linspace(PN[1] - 300, 250, 160); xs = PN[0] * (ys / PN[1]) + 1500.0 * np.sin(ys / 2300.0) * np.sin(np.pi * ys / PN[1])
        self.drive = np.stack([xs, ys, w.height(xs, ys) + 40.0], 1); self.L_drive = R.lines(self.drive)
        self.hp = float(w.height(PN[0], PN[1])[0])
        self.T = np.eye(4); self.T[2, 3] = h0

    def cam(self, ta):
        h = self.h0
        K = [(A0, (300, 12500, h, 38000, 184, 44)), (C_CLEAR, (200, 9000, h, 30000, 178, 38)),
             (C_CLEAR, (12, -5, h + 1.5, 46, -38, 14)), (1277.4, (10, -4, h + 1.5, 36, -8, 11)), (C_RISE, (4, -2, h + 2, 40, 6, 12)),
             (1283.0, (0, 0, h + 4, 56, 12, 9)), (1287.2, (0, 0, h + 13, 78, 28, 5)), (C_PLATE, (0, 0, h + 15, 86, 44, 3)),
             (C_PLATE, (0, 0, h + 1.2, 8.2, -60, 8)), (C_SOUTH, (0, 0, h + 1.2, 7.4, -96, 7)), (1300.6, (0, -3600, h, 7400, -172, 22)), (C_ROPES, (0, -3800, h, 7800, -176, 24)),
             (C_ROPES, (0, 0, h + 1.4, 26, -34, 14)), (1311.8, (0, 0, h + 1.2, 22, -8, 12)), (1315.4, (-3.5, -2.8, h + 0.9, 11.5, -26, 9)), (C_TILT, (-3.0, -2.4, h + 1.0, 10.5, -14, 8)),
             (1320.4, (2, 0, h + 12, 74, -8, 4)), (1322.4, (0.5, 0, h + 5.0, 22, -64, -6)), (1327.8, (0.5, 0, h + 5.4, 20, -40, -4)),
             (1330.6, (0, 0, h + 7.0, 30, -24, 0)), (1334.6, (0, 0, h + 9, 44, -10, 3)), (A1, (0, 0, h + 14, 70, 4, 2))]
        cam = campath([(t - A0, v) for t, v in K], ta - A0)
        lift = self.lift(ta)
        return Cam((cam.target[0], cam.target[1], cam.target[2] + lift), cam.dist, cam.az, cam.el) if lift > 0 else cam

    def lift(self, ta):
        return 26.0 * ramp(ta, 1334.8, A1 + 2.0) ** 2 + 1.2 * ramp(ta, 1325.2, 1327.0)

    def frame(self, t):
        R, co, h0 = self.R, self.co, self.h0; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in col)
        flick = 0.86 + 0.14 * math.sin(ta * 23.0) * math.sin(ta * 7.3)
        fire = (ramp(ta, 1283.0, 1284.0) if ta >= C_CLEAR else 0.0) * flick
        if 1328.2 < ta < 1334.8: fire *= 0.35                                           # Brenner zurueckgenommen, solange geloescht wird
        stand = ramp(ta, 1283.4, 1290.0)
        tilt = math.radians(17.0) * ramp(ta, C_TILT + 0.1, 1320.4) * (1 - ramp(ta, 1324.7, 1326.0))
        burn = ramp(ta, 1320.4, 1322.6) * (1 - ramp(ta, 1328.4, 1330.6)); hole = ramp(ta, 1322.6, 1330.6)
        lift = self.lift(ta)
        zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
        R.hide = 14.0 if d < 400 else 0.0
        R.lights = [((1.5, -1.5, h0 + 2.4 + lift), 14.0, (0.95, 0.72, 0.45)), ((0, 0, h0 + 4.5 + lift), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))),
                    ((0, 0, h0 + 2.6 + lift), 9.0, tuple(c * fire * 1.2 for c in (1.0, 0.7, 0.4))), ((2.4, -3.2, h0 + 6.0 + lift), 30.0, tuple(c * burn * 2.4 * flick for c in (1.0, 0.45, 0.15)))]
        if ta < C_RISE: R.lights[3] = ((16.0, -12.0, h0 + 5.0), 22.0, (0.9, 0.85, 0.75))
        R.begin(cam, zs=zs, z0=0.0)
        for m in (co.t_wide, co.t_far, co.t_mid, co.t_near): R.draw(m)
        if d < 45000:
            R.draw(co.houses); R.line(co.roads_big, (0.50, 0.47, 0.40), 5.0, 0.55, 0.5, meters=True)
            if d < 9000: R.line(co.roads_small, (0.40, 0.38, 0.33), 2.4, 0.4, 0.5, meters=True)
        if d < 6000: R.draw(co.trees)
        if ta < C_CLEAR:                                                              # ---- Fahrt
            u = ramp(ta, 1263.0, C_CLEAR + 0.5) * 0.985; k = u * (len(self.drive) - 1); j = min(int(k), len(self.drive) - 2); c = self.drive[j] + (self.drive[j + 1] - self.drive[j]) * (k - j)
            k2 = max(u - 0.012, 0) * (len(self.drive) - 1); j2 = min(int(k2), len(self.drive) - 2); c2 = self.drive[j2] + (self.drive[j2 + 1] - self.drive[j2]) * (k2 - j2)
            R.line(self.L_drive, AMBER, 3.0, 0.9, 1.6, to=u, dash=500.0, depth=False)
            R.line(co.border, RED, 3.2, 1.0, 2.2, depth=False)
            D = np.array([[c[0], c[1], c[2] * zs + 60, d / 110.0, 1.0, 0.85, 0.5], [c2[0], c2[1], c2[2] * zs + 60, d / 220.0, 1.0, 0.6, 0.4]], np.float32)
            R.draw(R.instances(self.mark, D), emis=1.5, lit=0, zs=1.0)
            head("AROUND MIDNIGHT THEY SET OFF", P(A0 + 0.5, C_CLEAR - 0.4), "A CAR WITH A TRAILER · AND A MOPED BEHIND IT" if ta > 1263.4 else None, TEXT, 46)
            item(0, "EIGHT PEOPLE AND A BALLOON", P(1266.5, C_CLEAR - 0.4), AMBER); item(1, "THEY STICK TO THE BACK ROADS", P(1268.8, C_CLEAR - 0.4))
            o.tag((PN[0], PN[1], (self.hp + 40) * zs), "PÖSSNECK", P(A0 + 0.6, C_CLEAR - 0.4), -150, -20, 28)
            o.tag((0, 0, (h0 + 30) * zs), "THE CLEARING", P(1266.0, C_CLEAR - 0.4), -150, 50, 26, AMBER)
            o.tag((143, -8926, 617.0 * zs), "THE BORDER", P(A0 + 0.6, C_CLEAR - 0.4), 150, 60, 26, RED)
            o.note("Terrain: Mapzen terrain tiles · the line shows direction only – the roads they took are not documented here", P(A0 + 0.6, C_CLEAR - 0.5, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # ---- Lichtung
        Rot = np.eye(4); c_, s_ = math.cos(tilt), math.sin(tilt); Rot[0, 0], Rot[0, 2], Rot[2, 0], Rot[2, 2] = c_, s_, -s_, c_
        Tl = self.T.copy(); Tl[2, 3] += lift; M = Tl @ Rot
        R.draw(self.cars, self.T, glow=G(C_CLEAR + 0.4, 1277.0, 0.2)); R.draw(self.stakes, self.T)
        if ta < C_RISE + 2.4:
            Mb = self.T.copy(); Mb[0, 3] = 6.0; Mb[1, 3] = -2.0; R.draw(self.bundle, Mb, alpha=1.0 if ta < C_RISE else 1.0 - 0.999 * ramp(ta, C_RISE, C_RISE + 2.2))
        if ta >= C_RISE:
            a_in = ramp(ta, C_RISE + 0.2, C_RISE + 2.0)
            R.draw(co.platform, M, alpha=0.9999 * a_in if a_in < 1 else 1.0, glow=G(C_PLATE, 1297.4, 0.4))
            ppl = max(pulse(ta, C_PLATE, 1297.4, 0.3, 0.8) * 0.5, 0.0)
            R.draw(self.rest, M, alpha=0.9999 * a_in if a_in < 1 else 1.0, glow=tuple(c * ppl for c in AM))
            fr = max(P(1315.7, 1318.4), P(1324.7, 1328.0))
            R.draw(self.frank, M, alpha=0.9999 * a_in if a_in < 1 else 1.0, glow=tuple(max(c * ppl, r * 0.55 * fr) for c, r in zip(AM, RD)))
            hgt = 0.08 + 0.92 * stand; wid = 0.7 + 0.3 * stand
            Me = M @ np.diag([wid, wid, hgt, 1.0]); Me[:3, 3] = (M @ np.array([0, 0, mo.MOUTH_Z * (1 - hgt), 1.0]))[:3]
            for e in co.env: R.draw(e, Me, emis=0.10 + 0.75 * fire * (0.4 + 0.6 * stand), glow=G(1287.2, 1290.8, 0.12))
            if fire > 0.01:
                Mf = M.copy() @ np.diag([1.0, 1.0, 0.6 + 0.4 * fire, 1.0]); Mf[:3, 3] = (M @ np.array([0, 0, 2.30 * (1 - (0.6 + 0.4 * fire)), 1.0]))[:3]
                R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            if burn > 0.01 or hole > 0.01:
                pb = (Me @ np.array([2.0, -2.65, mo.MOUTH_Z + 3.0, 1.0]))[:3]
                D = [[pb[0], pb[1], pb[2], 1.1 * hole + 0.05, 0.02, 0.02, 0.03]]
                if burn > 0.01:
                    for k in range(5): D.append([pb[0] - 0.2 + 0.25 * math.sin(ta * 9 + k), pb[1] + 0.5 * math.sin(k * 2.1 + ta * 5), pb[2] + 0.35 * k + 0.3 * math.sin(ta * 13 + k), (0.75 - 0.1 * k) * burn, 3.0, 1.4, 0.4])
                hd = R.hide; R.hide = 0.0; R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0); R.hide = hd
            if 1328.1 < ta < 1331.0:                                                  # Feuerloescher (Sinnbild: helle Wolke)
                pb = (Me @ np.array([2.0, -2.65, mo.MOUTH_Z + 3.0, 1.0]))[:3]; q = P(1328.2, 1330.8, 0.3, 0.6)
                D = [[pb[0] - 0.3 * k + 0.2 * math.sin(ta * 7 + k), pb[1] + 0.3 * math.sin(ta * 5 + 2 * k), pb[2] - 0.5 * k, 0.5 * q, 0.8, 0.85, 0.9] for k in range(5)]
                hd = R.hide; R.hide = 0.0; R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=0.5, lit=1, alpha=0.6); R.hide = hd
            # Linien am Modell (mit Modellmatrix)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes())
            R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.hang, (0.75, 0.72, 0.65), 0.03, ramp(stand, 0.7, 1.0), 0.6, meters=True)
            R.lprog["VP"].write((cam.VP @ self.T).T.astype("f4").tobytes())
            hl = P(C_ROPES + 0.2, 1312.0); cut = ramp(ta, 1312.2, 1313.0); snap = ramp(ta, 1324.7, 1324.9)
            for i in range(4):
                if i == 0:
                    if snap < 1:
                        r4 = max(P(1313.4, 1324.8, 0.3, 0.1), 0.0)
                        R.lprog["VP"].write((cam.VP @ self.T).T.astype("f4").tobytes())
                        pc = (Rot @ np.array([CORN[0][0], CORN[0][1], 0.9, 1.0]))[:3]
                        seg = np.array([[pc[0], pc[1], pc[2]], [STAKE[0][0], STAKE[0][1], 0.05]], np.float32)
                        if not hasattr(self, "_seg") or abs(self._tilt - tilt) > 1e-4: self._seg = R.lines([seg]); self._tilt = tilt
                        R.line(self._seg, tuple(mix(a_, b_, r4) for a_, b_ in zip((0.9, 0.86, 0.7), RD)), 0.04 + 0.03 * r4, 1.0, 0.8 + 2.0 * max(hl, r4), meters=True)
                elif cut < 1 and stand > 0.5: R.line(self.rope[i], (0.9, 0.86, 0.7), 0.04, 1.0 - cut, 0.8 + 2.0 * hl, meters=True)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        if C_SOUTH <= ta < C_ROPES:
            R.line(co.border, RED, 3.2, ramp(ta, C_SOUTH, 1299.5), 2.4, depth=False)
            R.line(co.way, AMBER, 4.0, P(1299.0, C_ROPES), 2.0, to=ramp(ta, 1299.4, 1302.6), dash=260.0, depth=False)
        # ---- Schrift
        if ta < C_RISE:
            head("BY ONE O'CLOCK THEY'VE REACHED THE CLEARING", P(C_CLEAR + 0.4, C_RISE - 0.4), "THEY SWITCH OFF THE ENGINE · AND LISTEN, FOR MINUTES" if ta > 1273.2 else None, TEXT, 44)
            low("DID ANYONE FOLLOW THEM?", P(1277.5, C_RISE - 0.4, 0.3, 0.4), TEXT, 38)
        elif ta < C_PLATE:
            head("THEY SPREAD OUT THE BALLOON", P(C_RISE + 0.3, 1287.0), "THE BURNER ROARS · THE SHELL RISES" if ta > 1283.0 else None, TEXT, 46)
            head("25 METRES OF PATCHWORK", P(1287.2, C_PLATE - 0.4), "IN THE MIDDLE OF THE NIGHT · IN THE MIDDLE OF A FOREST", TEXT, 48)
        elif ta < C_ROPES:
            head("AND HERE WE ARE AGAIN", P(C_PLATE + 0.3, C_SOUTH - 0.2), "EIGHT PEOPLE ON A STEEL PLATE", TEXT, 48)
            o.tag((143, -8926, 617.0 * zs), "THE BORDER", P(1299.0, C_ROPES - 0.4), 150, -90, 32, RED, sub="about 10 km south")
            o.tag((0, 0, (h0 + 30) * zs), "THE CLEARING", P(1299.6, C_ROPES - 0.4), -150, -70, 24)
            head("WITH THIS WIND: 20 MINUTES", P(1301.8, C_ROPES - 0.4), "IF THE BALLOON HOLDS" if ta > 1304.5 else None, AMBER, 48)
        else:
            head("FOUR ROPES HOLD IT TO THE GROUND", P(C_ROPES + 0.3, 1312.0), "ALL FOUR HAVE TO BE CUT AT THE SAME MOMENT" if ta > 1309.0 else None, TEXT, 46)
            head("THREE ROPES DROP", P(1312.2, C_TILT), "THE FOURTH DOESN'T" if ta > 1313.6 else None, TEXT, 48)
            item(0, "15-YEAR-OLD FRANK CAN'T GET HIS CUT", P(1315.7, C_TILT), RED)
            head("THE BALLOON TIPS SIDEWAYS", P(C_TILT + 0.1, 1324.5), "THE FLAME HITS THE FABRIC" if ta > 1320.4 else None, RED, 48)
            low("THE SHELL IS ON FIRE", P(1322.6, 1324.5, 0.2, 0.3), RED, 40)
            head("THE ROPE SNAPS", P(1324.7, 1328.0), "AND WHIPS FRANK ACROSS THE FACE", RED, 48)
            head("THE FIRE EXTINGUISHER", P(1328.1, 1334.7), "THE FIRE GOES OUT · BUT NOW THERE'S A HOLE IN THE FABRIC" if ta > 1330.6 else None, TEXT, 46)
            head("THEY HAVE NO CHOICE", P(1334.8, A1), "THEY TURN THE BURNER BACK UP", AMBER, 48)
        if ta >= C_CLEAR:
            o.note("Model · terrain: Mapzen terrain tiles · forest, roads: © OpenStreetMap contributors (today) · vehicles, ropes, position of the burn: assumed", P(C_CLEAR + 0.6, A1 - 0.3, 0.4, 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Start())
