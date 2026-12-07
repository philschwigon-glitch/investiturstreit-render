"""Der Flug in der Nacht zum 16. September 1979 (22:18-23:57 der Aufnahme): 2000 m in neun Minuten, minus 8 Grad,
Lobenstein, Suchscheinwerfer an der Grenze, das Loch reisst weiter, die Flamme geht aus, das Gas ist leer, Absturz.
Flugweg = gerade Linie Startplatz-Landeplatz (der wirkliche Weg ist nicht belegt); Hoehenverlauf zwischen den genannten
Werten, Standorte der Scheinwerfer und der Stromleitung: angenommen."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL, ZIEL
import modelle as mo
from c00_cold_open import ColdOpen
from c09_erster import tree_geo

A0, A1 = 1338.5, 1437.5
C_CLOSE, C_MAP, C_LIGHT, C_HOLE, C_FALL, C_CRASH = 1345.4, 1351.8, 1372.4, 1400.7, 1413.1, 1430.3
CUTS = (C_CLOSE, C_MAP, C_LIGHT, C_HOLE, C_FALL, C_CRASH)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
LOB = LL(11.640, 50.452)
KM_BORDER = 8.9

class Flug:
    name, out, DUR = "c17-flug", "probe-flug.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.h0 = co.h0; w = co.w; rng = np.random.default_rng(81)
        zx, zy, _ = LL(*ZIEL); self.Z = np.array([zx, zy]); self.L = float(np.hypot(zx, zy)); self.dirv = self.Z / self.L; print("Start -> Landeplatz: %.1f km" % (self.L / 1000), flush=True)
        self.zh = float(w.height(zx, zy)[0])
        s = np.linspace(0, self.L, 200); xs, ys = self.dirv[0] * s, self.dirv[1] * s; self.track = np.stack([xs, ys, w.height(xs, ys) + 60.0], 1); self.L_track = R.lines(self.track)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((8, 7), np.float32))
        self.lobh = float(w.height(LOB[0], LOB[1])[0])
        self.rings = [R.lines(np.array([[LOB[0] + r * math.cos(a), LOB[1] + r * math.sin(a), self.lobh + 80.0] for a in np.linspace(0, 2 * math.pi, 65)], np.float32)) for r in (500, 1000, 1600)]
        # Scheinwerfer entlang der Grenze (Standorte angenommen: Punkte der Grenzlinie beiderseits der Flugbahn)
        B = w.border(); i0 = int(np.argmin(np.hypot(B[:, 0] - self.dirv[0] * 8900, B[:, 1] - self.dirv[1] * 8900))); self.bx = B[i0]
        self.lamps = [B[min(max(i0 + k, 0), len(B) - 1)] for k in (-70, -40, -14, 12, 38, 66)]
        self.beam = R.lines([np.array([[0, 0, 0], [0, 0, 1.0]], np.float32)])
        self.report = R.lines(np.stack([np.linspace(LOB[0], self.bx[0], 60), np.linspace(LOB[1], self.bx[1], 60), w.height(np.linspace(LOB[0], self.bx[0], 60), np.linspace(LOB[1], self.bx[1], 60)) + 120.0], 1))
        # Landeplatz: feines Gelaende, Wald, Stromleitung
        self.patch = R.mesh(w.terrain(zx - 1500, zx + 1500, zy - 1500, zy + 1500, 25.0))
        tg = tree_geo(); inst = []
        for _ in range(5200):
            a, r = rng.uniform(0, 2 * math.pi), 420 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            if math.hypot(x, y) < 9 or (y < -60 and abs(x - 300 * 0 - 0) > 1e9): continue
            if abs(x - 300.0) < 28: continue                                            # Schneise unter der Leitung
            inst.append([zx + x, zy + y, float(w.height(zx + x, zy + y)[0]), rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.ztrees = R.mesh(tg, np.array(inst, np.float32))
        P = []; self.py = (-260.0, 0.0, 260.0)
        for yy in self.py:
            x0, y0 = zx + 300.0, zy + yy; g0 = float(w.height(x0, y0)[0])
            P += [np.array([[x0 - 4, y0, g0], [x0 - 1, y0, g0 + 34], [x0 + 1, y0, g0 + 34], [x0 + 4, y0, g0]], np.float32), np.array([[x0 - 9, y0, g0 + 26], [x0 + 9, y0, g0 + 26]], np.float32), np.array([[x0 - 6, y0, g0 + 31], [x0 + 6, y0, g0 + 31]], np.float32)]
        for dx, hz in ((-9, 26), (9, 26), (-6, 31), (6, 31)):
            pts = []
            for yy in np.linspace(-400, 400, 80):
                near = min(self.py, key=lambda q: abs(q - yy)); sag = 5.0 * (1 - (abs(yy - near) / 130.0 - 1) ** 2) if abs(yy - near) < 260 else 0
                pts.append([zx + 300.0 + dx, zy + yy, float(w.height(zx + 300.0, zy + yy)[0]) + hz - max(sag, 0) * 0.0 - 4.0 * math.sin(math.pi * ((yy + 400) % 260) / 260.0)])
            P.append(np.array(pts, np.float32))
        self.pylons = R.lines(P)
        self.l300 = R.lines(np.array([[zx + x, zy, self.zh + 22.0] for x in np.linspace(0, 300, 40)], np.float32))
        self.vap = rng.uniform(0, 1, (120, 3))

    def km(self, ta):
        return float(np.interp(ta, [A0, C_MAP, 1361.7, C_LIGHT, 1393.0, 1397.3, C_HOLE, C_FALL, C_CRASH], [0.0, 0.9, 2.9, 4.0, 8.4, 9.3, 10.0, 12.0, self.L / 1000]))

    def alt(self, ta):
        return float(np.interp(ta, [A0, 1342.5, C_FALL, 1432.6], [26.0, 2000.0, 2000.0, 0.0]))

    def pos(self, ta):
        s = self.km(ta) * 1000.0; x, y = self.dirv * s; g = float(self.co.w.height(x, y)[0]); return np.array([x, y, g + self.alt(ta)]), g

    def cam(self, ta):
        b, g = self.pos(ta); mid = self.dirv * 4500.0; h = self.h0
        if ta < C_CLOSE: K = [(A0, (b[0], b[1], b[2] + 13, 70, 4, 2)), (C_CLOSE, (b[0], b[1], b[2] + 12, 120, 30, -8))]
        elif ta < C_MAP: K = [(C_CLOSE, (b[0], b[1], b[2] + 1.2, 8.5, -60, 9)), (C_MAP, (b[0], b[1], b[2] + 1.2, 7.4, -104, 8))]
        elif ta < C_LIGHT: K = [(C_MAP, (mid[0], mid[1], h, 17000, 186, 40)), (1362.0, (mid[0], mid[1] - 500, h, 15000, 180, 36)), (C_LIGHT, (LOB[0], LOB[1] - 2500, h, 13000, 174, 34))]
        elif ta < C_HOLE: K = [(C_LIGHT, (b[0], b[1], b[2] + 10, 300, 190, 8)), (1388.0, (b[0], b[1], b[2] + 10, 270, 184, 11)), (1395.0, (b[0], b[1], b[2] - 40, 420, 150, 30)), (C_HOLE, (b[0], b[1], b[2] - 50, 460, 120, 36))]
        elif ta < C_FALL: K = [(C_HOLE, (b[0], b[1], b[2] + 9, 40, -70, -6)), (1407.0, (b[0], b[1], b[2] + 6, 28, -44, -4)), (C_FALL, (b[0], b[1], b[2] + 5, 30, -20, -2))]
        elif ta < C_CRASH: K = [(C_FALL, (b[0], b[1], b[2] + 12, 80, -30, -6)), (1424.0, (b[0], b[1], b[2] + 12, 70, 0, 2)), (C_CRASH, (b[0], b[1], b[2] + 12, 74, 20, -8))]
        else: K = [(C_CRASH, (b[0], b[1], b[2] + 8, 80, 24, 10)), (1433.4, (b[0], b[1], b[2] + 8, 70, 34, 13)), (1434.2, (self.Z[0] + 150, self.Z[1], self.zh + 14, 380, 6, 20)), (A1, (self.Z[0] + 150, self.Z[1], self.zh + 14, 340, 14, 17))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, co = self.R, self.co; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        b, gnd = self.pos(ta); alt = self.alt(ta)
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def meter(a, col=AMBER, note=None, val=None):
            o.text((W - 96, 150), val or "%s M" % format(int(round(alt / 10.0) * 10), ","), "InterDisplay-Bold.otf", 76, col, a, "r", 1.0)
            o.text((W - 98, 104), "ALTITUDE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
            if note: o.text((W - 98, 246), note, "Inter-SemiBold.otf", 19, col, a, "r", 2.5)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        flick = 0.86 + 0.14 * math.sin(ta * 23.0) * math.sin(ta * 7.3)
        on = 1.0
        for a_, b_ in ((1402.8, 1406.2), (1407.4, 1408.6), (1409.6, 9999.0)):
            if a_ <= ta < b_: on = 0.0
        if 1406.2 <= ta < 1407.4 or 1408.6 <= ta < 1409.6: on = 0.6
        fire = on * flick; hole = 0.45 + 0.55 * ramp(ta, 1400.7, 1402.8)
        is_map = C_MAP <= ta < C_LIGHT
        zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
        dark = ramp(ta, C_FALL, C_FALL + 3.0) * (1 - ramp(ta, 1428.5, C_CRASH + 0.5)) if ta >= C_FALL else 0.0
        R.hide = 12.0 if ta >= C_CRASH and d < 200 else 0.0
        R.lights = [((b[0], b[1], b[2] + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))), ((b[0], b[1], b[2] + 2.6), 9.0, tuple(c * (0.25 + fire) * 1.2 for c in (1.0, 0.7, 0.4)))]
        R.env.update(stars=1.0 - 0.8 * dark)
        R.begin(cam, zs=zs, z0=0.0, fog=(0.9 / max(d * 14, 600.0)) + 0.004 * dark if not is_map else None, sky=1.0 - 0.7 * dark)
        if ta < C_CRASH:
            for m in (co.t_wide, co.t_far, co.t_mid, co.t_near): R.draw(m)
            if d < 45000 and (is_map or ta < C_MAP): R.draw(co.houses)
            if ta < C_MAP and d < 6000: R.draw(co.trees)
        else:
            R.draw(co.t_wide); R.draw(self.patch); R.draw(self.ztrees)
            R.line(self.pylons, (0.75, 0.80, 0.90), 1.6, P(1434.0, A1, 0.5, 0.3), 1.4, depth=False)
            R.line(self.l300, AMBER, 2.6, P(1434.4, A1), 1.8, to=ramp(ta, 1434.4, 1435.6), dash=12.0, depth=False)
        hd = R.hide; R.hide = 0.0
        if is_map:                                                                    # ---- Karte: der Punkt kriecht auf die rote Linie zu
            u = self.km(ta) * 1000 / self.L
            R.line(co.border, RED, 3.4, 1.0, 2.4 * (0.8 + 0.2 * math.sin(ta * 3)), depth=False)
            R.line(self.L_track, AMBER, 2.6, 0.9, 1.4, to=u, depth=False); R.line(self.L_track, (0.8, 0.8, 0.85), 1.6, 0.35, 0.8, frm=u, to=KM_BORDER * 1000 / self.L, dash=220.0, depth=False)
            S = d / 650.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = (b[0], b[1], gnd * zs + 2000.0 - mo.MOUTH_Z * S)
            for e in co.env: R.draw(e, M, emis=1.2, zs=1.0)
            R.draw(R.instances(self.mark, np.array([[b[0], b[1], gnd * zs + 40, d / 130.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.4, lit=0, zs=1.0)
            lob = P(1362.0, C_LIGHT - 0.3)
            for i, rg in enumerate(self.rings): R.line(rg, AMBER, 2.2, lob * (0.4 + 0.6 * ((ta * 0.8 - i * 0.3) % 1.0)), 1.6, depth=False)
            R.line(self.report, RED, 3.0, P(1366.6, C_LIGHT - 0.3), 2.0, to=ramp(ta, 1367.0, 1371.0), dash=240.0, depth=False)
            head("THE WIND PUSHES THEM SOUTH", P(C_MAP + 0.4, 1361.8), "30 KILOMETRES AN HOUR", TEXT, 46)
            togo = max(KM_BORDER - self.km(ta), 0.0)
            o.text((W - 96, 150), "%.1f KM" % togo, "InterDisplay-Bold.otf", 76, AMBER, P(1356.8, C_LIGHT - 0.4), "r", 1.0); o.text((W - 98, 104), "TO THE BORDER", "Inter-SemiBold.otf", 20, TEXT_DIM, P(1356.8, C_LIGHT - 0.4), "r", 4.0)
            head("DOWN BELOW, SOMEBODY SEES THEM", P(1362.0, C_LIGHT - 0.4), "A NIGHT WATCHMAN REPORTS AN UNIDENTIFIED FLYING OBJECT" if ta > 1366.6 else None, RED, 44)
            item(0, "DRIFTING TOWARD THE BORDER", P(1370.3, C_LIGHT - 0.4), RED)
            o.tag((LOB[0], LOB[1], (self.lobh + 60) * zs), "LOBENSTEIN", P(1362.4, C_LIGHT - 0.4), -150, 40, 28)
            o.tag((self.bx[0], self.bx[1], (self.bx[2] + 40) * zs), "THE BORDER", P(C_MAP + 0.6, C_LIGHT - 0.4), 170, -50, 28, RED)
            o.note("Terrain: Mapzen terrain tiles · track = straight line between launch and landing site (real track not documented) · balloon not to scale", P(C_MAP + 0.6, C_LIGHT - 0.5, 0.4, 0.4))
            R.hide = hd
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # ---- Ballon in wahrer Groesse
        crash = ramp(ta, 1432.4, 1433.8)
        M = np.eye(4); M[:3, 3] = b
        hgt = 1.0 - 0.86 * crash; Me = M @ np.diag([1.0, 1.0, hgt, 1.0]); Me[2, 3] = b[2] + mo.MOUTH_Z * (1 - hgt); Me[0, 2] = -0.5 * crash
        R.draw(co.platform, M)
        kids = max(P(1345.6, C_MAP), 0.0) * 0.5
        R.draw(co.people[0], M); R.draw(co.people[1], M); R.draw(co.people[2], M, glow=tuple(c * kids for c in AM)); R.draw(co.people[3], M, glow=tuple(c * kids for c in AM))
        for e in co.env: R.draw(e, Me, emis=0.10 + 0.75 * fire + 0.30 * (ta >= C_FALL), tint=(0.05, 0.06, 0.10, 0.12 * dark))
        if fire > 0.01:
            fz = 0.6 + 0.4 * fire; Mf = M.copy(); Mf[2, 2] = fz; Mf[2, 3] = b[2] + 2.30 * (1 - fz); R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
        pb = (Me @ np.array([2.0, -2.65, mo.MOUTH_Z + 3.0, 1.0]))[:3]
        D = [[pb[0], pb[1], pb[2], 1.1 * hole * (1 - crash), 0.02, 0.02, 0.03]]
        if 1402.6 < ta < 1413.0:                                                      # ausstroemende Luft (Sinnbild)
            for v in self.vap[:60]:
                u = (v[0] + ta * 0.9) % 1.0; D.append([pb[0] + 0.6 * u * 4 + 0.4 * (v[1] - 0.5), pb[1] - 0.8 * u * 4 + 0.4 * (v[2] - 0.5), pb[2] + 1.5 * u, 0.07 * math.sin(math.pi * u), 0.7, 0.78, 0.9])
        if len(D) > 8: self.mark2 = getattr(self, "mark2", None) or R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((80, 7), np.float32))
        R.draw(R.instances(self.mark2 if len(D) > 8 else self.mark, np.array(D, np.float32)), emis=0.6, lit=0)
        if 1405.6 <= ta < 1409.6 and on < 0.1:                                        # Streichholz
            R.draw(R.instances(self.mark, np.array([[b[0] + 0.2, b[1] - 0.3, b[2] + 1.9, 0.05, 3.0, 2.2, 1.0]], np.float32)), emis=2.0, lit=0)
        R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes())
        R.line(co.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True)
        R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        if C_LIGHT <= ta < C_HOLE:                                                    # ---- Suchscheinwerfer
            R.line(co.border, RED, 3.4, 1.0, 2.4, depth=False)
            sw = ramp(ta, 1375.1, 1376.2)
            for i, Lp in enumerate(self.lamps):
                a = (i * 1.3 + ta * (0.35 + 0.06 * i)); tl = 0.5 + 0.35 * math.sin(a * 0.8 + i); az = a
                dirv = np.array([math.sin(tl) * math.cos(az), math.sin(tl) * math.sin(az), math.cos(tl)]); ln = 1500.0
                Mb = np.eye(4); ex = np.cross(dirv, [0, 0, 1.0]); ex /= np.linalg.norm(ex); ey = np.cross(dirv, ex)
                Mb[:3, 0], Mb[:3, 1], Mb[:3, 2], Mb[:3, 3] = ex, ey, dirv * ln, (Lp[0], Lp[1], Lp[2])
                R.lprog["VP"].write((cam.VP @ Mb).T.astype("f4").tobytes())
                R.line(self.beam, (1.0, 0.95, 0.75), 46.0, 0.30 * sw, 1.6, meters=True, add=True); R.line(self.beam, (1.0, 0.97, 0.85), 14.0, 0.6 * sw, 2.4, meters=True, add=True)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
            if sw > 0: R.draw(R.instances(self.mark, np.array([[Lp[0], Lp[1], Lp[2] + 10, 26.0, 1.0, 0.95, 0.8] for Lp in self.lamps], np.float32)), emis=2.0 * sw, lit=0)
        R.hide = hd
        # ---- Schrift
        if ta < C_MAP:
            head("THEY CLIMB", P(A0 + 0.5, C_CLOSE - 0.3), "2,000 METRES IN NINE MINUTES", TEXT, 48)
            meter(P(A0 + 0.6, C_MAP - 0.4)); o.text((W - 98, 246), "−8 °C", "InterDisplay-Bold.otf", 44, (150, 195, 255), P(1342.6, C_MAP - 0.4), "r", 1.0)
            head("UP HERE IT'S MINUS 8 DEGREES", P(C_CLOSE + 0.3, C_MAP - 0.4), "THE CHILDREN HUDDLE IN THE MIDDLE · BETWEEN THE GAS BOTTLES", TEXT, 44)
        elif ta < C_HOLE:
            head("ALONG THE BORDER AHEAD OF THEM", P(C_LIGHT + 0.4, 1379.0), "SEARCHLIGHTS SWITCH ON" if ta > 1375.1 else None, RED, 46)
            head("LOOK WHERE THE DANGER IS NOW", P(1379.1, 1388.4), "NOT BEHIND THEM ANYMORE · IN FRONT" if ta > 1380.5 else None, TEXT, 46)
            item(0, "AND THE WIND IS CARRYING THE BALLOON STRAIGHT TOWARD THEM", P(1382.2, 1388.4), RED)
            head("YOU CAN'T STEER A BALLOON", P(1385.4, 1392.8) * ramp(ta, 1388.5, 1388.9) if ta > 1388.4 else 0.0, "YOU CAN'T TURN IT AROUND", TEXT, 46)
            head("THEY PASS UNDERNEATH", P(1393.0, C_HOLE - 0.4), "THE BALLOON IS TOO HIGH · THE LIGHTS CAN'T REACH IT" if ta > 1397.3 else None, AMBER, 46)
            meter(P(C_LIGHT + 0.6, C_HOLE - 0.4))
            o.tag((self.bx[0], self.bx[1], self.bx[2] + 30), "THE BORDER", P(C_LIGHT + 0.6, 1392.0), 150, 70, 26, RED)
            o.note("Terrain: Mapzen terrain tiles · position and reach of the searchlights are assumed", P(C_LIGHT + 0.6, C_HOLE - 0.5, 0.4, 0.4))
        elif ta < C_FALL:
            head("THEN THE HOLE TEARS WIDER", P(C_HOLE + 0.3, 1405.4), "THE AIR RUSHING OUT BLOWS OUT THE FLAME" if ta > 1402.8 else None, RED, 46)
            head("THEY RELIGHT IT WITH A MATCH", P(1405.6, 1410.9), "IT GOES OUT · THEY LIGHT IT AGAIN · IT GOES OUT AGAIN" if ta > 1407.2 else None, TEXT, 46)
            head("THEN THE GAS RUNS OUT", P(1411.0, C_FALL - 0.2), None, RED, 50)
            meter(P(C_HOLE + 0.5, C_FALL - 0.3))
            o.note("Symbolic: position and size of the hole are assumed", P(C_HOLE + 0.6, C_FALL - 0.5, 0.4, 0.4))
        elif ta < C_CRASH:
            meter(P(C_FALL + 0.3, C_CRASH - 0.3), RED, "FALLING")
            head("THE BALLOON IS FALLING", P(C_FALL + 0.3, 1421.8), "NOBODY ON THAT PLATFORM CAN TELL WHICH SIDE OF THE LINE IS UNDERNEATH THEM" if ta > 1415.6 else None, TEXT, 44)
            head("THEY'VE BEEN HERE BEFORE", P(1422.0, C_CRASH - 0.4), "IN JULY", TEXT, 48)
            for i, (tt, s) in enumerate(((1424.9, "THE DARKNESS"), (1425.9, "THE SINKING"), (1427.2, "AND THEN: A BAKERY BAG FROM THE EAST"))):
                item(i, s, P(tt, C_CRASH - 0.4), RED if i == 2 else TEXT)
            o.note("Altitude between the stated values is assumed", P(C_FALL + 0.6, C_CRASH - 0.5, 0.4, 0.4))
        else:
            head("AFTER 28 MINUTES", P(C_CRASH + 0.3, A1), "THEY CRASH INTO THE TREES", TEXT, 48)
            q = cam.px((self.Z[0] + 150, self.Z[1], self.zh + 26)); a = P(1434.6, A1)
            if q: o.text((q[0], q[1] - 46), "300 M", "InterDisplay-Bold.otf", 40, AMBER, a, "m", 1.0)
            o.tag((self.Z[0] + 300, self.Z[1], self.zh + 34), "HIGH-VOLTAGE POWER LINE", P(1434.4, A1), -120, -110, 24, TEXT)
            o.tag((self.Z[0], self.Z[1], self.zh + 4), "THE BALLOON", P(1434.4, A1), 60, -90, 24, AMBER)
            o.note("Terrain: Mapzen terrain tiles · forest, direction and shape of the power line are schematic", P(C_CRASH + 0.6, A1 - 0.3, 0.4, 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Flug())
