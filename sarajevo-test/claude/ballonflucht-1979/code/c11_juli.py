"""Der Flug vom 4. Juli 1979 (14:22-15:23 der Aufnahme): Start zu viert, 2000 m, Wolke, der Stoff saugt sich voll,
Absturz in den Wald, die Baeckertuete, 180 m vor der Grenze.
Start- und Landeplatz sind hier nur ungefaehr eingetragen; Hoehenverlauf zwischen den genannten Werten angenommen."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c06_poessneck import Poessneck, PN
from c09_erster import tree_geo
from c10_zweiter import taff_envelope, fig, SC

A0, A1 = 862.2, 923.3
C_UP, C_MAP, C_CLOUD, C_LAND, C_BAG, C_180 = 873.2, 878.9, 883.5, 899.4, 907.0, 918.6
CUTS = (C_MAP, C_CLOUD, C_BAG, C_180)
AM = (1.0, 0.62, 0.18)
XL, XD, XS = 200.0, 1200.0, 2600.0              # Startlichtung, Landewald, Schema 180 m
BAG = (XD + 15.0, -7.0)

class Juli:
    name, out, DUR = "c11-juli", "probe-juli.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(41)
        g = Geo(); g.quads([[(-60000, -60000, 0), (60000, -60000, 0), (60000, 60000, 0), (-60000, 60000, 0)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform()); self.flame = R.mesh(mo.flame())
        self.four = R.mesh(mo.people([0, 3, 4, 5])); self.one = [R.mesh(mo.people([i])) for i in (0, 3, 4, 5)]
        tg = tree_geo(); inst = []
        for _ in range(1000):
            a, r = rng.uniform(0, 2 * math.pi), rng.uniform(34, 125)
            inst.append([XL + r * math.cos(a), r * math.sin(a), 0, rng.uniform(13, 19), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        for _ in range(1500):
            a, r = rng.uniform(0, 2 * math.pi), 135 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            if math.hypot(x, y) < 11 or (0 < x < 22 and -11 < y < 3): continue
            inst.append([XD + x, y, 0, rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.revolve([(0.0, 0.0), (130.0, 0.0)], 48, (0.20, 0.28, 0.24), center=(XL, 0, 0.05), smooth=False)
        g.revolve([(0.0, 0.0), (140.0, 0.0)], 48, (0.13, 0.19, 0.17), center=(XD, 0, 0.05), smooth=False); self.ground = R.mesh(g)
        self.ropes = R.lines(mo.ropes() + mo.rails())
        # Wolke
        self.dotgeo = Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 0.0, 12, 8)
        self.NB = 150; self.blob = R.mesh(self.dotgeo, np.zeros((self.NB, 7), np.float32))
        a = rng.uniform(0, 2 * math.pi, self.NB); r = rng.uniform(95, 330, self.NB)
        self.bxy = np.stack([XD + r * np.cos(a), r * np.sin(a)], 1); self.boff = rng.uniform(0, 700, self.NB); self.bs = rng.uniform(26, 70, self.NB)
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((4, 7), np.float32))
        # nach der Landung
        g = Geo(); fig(g, 3, XD + 3.2, 2.2, -0.6); fig(g, 4, XD + 4.4, 0.6, -0.2); fig(g, 5, XD + 3.6, -1.2, 0.3); self.fam = R.mesh(g)
        g = Geo(); fig(g, 0, 0.0, 0.0, -1.3); self.peter = R.mesh(g); self.p0 = (XD + 2.4, -2.6); self.p1 = (BAG[0] - 0.15, BAG[1] + 0.85)
        g = Geo(); paper = (0.74, 0.64, 0.46); sub = Geo()
        sub.box((-0.16, -0.10, 0.0), (0.16, 0.10, 0.05), paper); sub.box((-0.13, -0.09, 0.05), (0.10, 0.08, 0.085), tuple(c * 0.9 for c in paper))
        sub.box((0.10, -0.07, 0.03), (0.21, 0.06, 0.10), tuple(c * 0.82 for c in paper))
        for k, (x0, x1) in enumerate(((-0.11, 0.07), (-0.11, 0.03), (-0.11, 0.05))): sub.box((x0, 0.03 - 0.035 * k, 0.085), (x1, 0.042 - 0.035 * k, 0.088), (0.45, 0.12, 0.10))
        mo._put(g, sub, BAG[0], BAG[1], 0.06, 0.5); self.bag = R.mesh(g)
        # Schema 180 m
        self.b180 = R.lines([np.array([[XS - 330, -180, 0.3], [XS + 330, -180, 0.3]], np.float32)])
        self.l180 = R.lines([np.array([[XS, -y, 0.3] for y in np.linspace(0, 180, 60)], np.float32)])
        F = []
        for k in range(2):
            y0, y1, x0, x1 = -105.0 * k, -105.0 * (k + 1), XS + 70.0, XS + 138.0
            F.append(np.array([[x0, y0, 0.3], [x1, y0, 0.3], [x1, y1, 0.3], [x0, y1, 0.3], [x0, y0, 0.3]], np.float32))
            F.append(np.array([[x0, (y0 + y1) / 2, 0.3], [x1, (y0 + y1) / 2, 0.3]], np.float32))
            F.append(np.array([[(x0 + x1) / 2 + 9.15 * math.cos(a), (y0 + y1) / 2 + 9.15 * math.sin(a), 0.3] for a in np.linspace(0, 2 * math.pi, 40)], np.float32))
            for yy, s in ((y0, -1), (y1, 1)): F.append(np.array([[XS + 104 - 20.15, yy, 0.3], [XS + 104 - 20.15, yy + s * 16.5, 0.3], [XS + 104 + 20.15, yy + s * 16.5, 0.3], [XS + 104 + 20.15, yy, 0.3]], np.float32))
        self.fields = R.lines(F)
        g = Geo(); g.quads([[(XS - 330, -180, 0.1), (XS + 330, -180, 0.1), (XS + 330, -400, 0.1), (XS - 330, -400, 0.1)]], (0.15, 0.21, 0.34), 0.25)
        g.quads([[(XS - 330, 160, 0.1), (XS + 330, 160, 0.1), (XS + 330, -180, 0.1), (XS - 330, -180, 0.1)]], (0.20, 0.15, 0.15), 0.15); self.sides = R.mesh(g)
        # Karte
        px, py = PN[0], PN[1]; B = p.w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.L_border = R.lines(B)
        ys = np.linspace(self.bp[1] + 15000.0, self.bp[1] + 1500.0, 100); xs = px + 900.0 * np.sin(np.linspace(0, 2.2, 100))
        self.track = np.stack([xs, ys, p.w.height(xs, ys)], 1); self.L_track = R.lines(self.track + np.array([0, 0, 2000.0]))

    def alt(self, ta):
        return float(np.interp(ta, [C_UP, 876.4, 880.2, 889.9, 899.6, 902.2], [0.0, 1000.0, 2000.0, 2000.0, 55.0, 0.0]))

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; h = self.alt(ta); by = self.bp[1]
        K = [(A0, (XL, 0, 8, 58, -36, 6)), (868.6, (XL, 0, 2.2, 9.5, -70, 5)), (C_UP, (XL, 0, 2.4, 11.0, -110, 4)),
             (C_UP + 0.01, (XL, 0, 2.4 + 0, 11.0, -110, 4)), (875.4, (XL, 0, 9.0, 44.0, -124, -16)), (C_MAP, (XL, 0, 11.0, 70.0, -134, -24)),
             (C_MAP, (px, by + 9000, hp, 26000, 186, 36)), (C_CLOUD, (px + 400, by + 7000, hp, 23000, 178, 32)),
             (C_CLOUD, (XD, 0, 11, 70, -30, -4)), (890.0, (XD, 0, 11, 62, -6, 2)), (C_LAND, (XD, 0, 11, 66, 18, -10)),
             (902.2, (XD, 0, 7, 60, 26, 12)), (904.4, (XD + 2.5, 0, 1.6, 15, 34, 14)), (C_BAG, (XD + 3.0, 0, 1.3, 9.5, 44, 10)),
             (C_BAG, (XD + 8, -4, 1.0, 13.0, 58, 16)), (910.4, (BAG[0], BAG[1], 0.5, 5.4, 64, 22)), (914.4, (BAG[0], BAG[1], 0.14, 1.9, 74, 44)), (C_180, (BAG[0], BAG[1], 0.14, 1.6, 80, 50)),
             (C_180, (XS + 30, -105, 0, 640, 0, 66)), (A1, (XS + 30, -110, 0, 600, 4, 60))]
        cam = campath([(tk - A0, v) for tk, v in K], ta - A0)
        return cam

    def frame(self, t):
        R, p = self.R, self.p; ta = t + A0; o = None; X, Y = 96, 92
        h = self.alt(ta)
        cam = self.cam(ta)
        if (C_UP < ta < C_MAP) or (C_CLOUD <= ta < 902.2):                           # Kamera folgt der wirklichen Hoehe (nicht linear zwischen Schluesseln)
            k0 = self.cam_rel(ta); cam = Cam((k0[0], k0[1], k0[2] + h), k0[3], k0[4], k0[5])
        d = cam.dist; o = Overlay(cam)
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def meter(a, col=AMBER, note=None):
            o.text((W - 96, 150), "%s M" % format(int(round(h / 10.0) * 10), ","), "InterDisplay-Bold.otf", 76, col, a, "r", 1.0)
            o.text((W - 98, 104), "ALTITUDE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "r", 4.0)
            if note: o.text((W - 98, 246), note, "Inter-SemiBold.otf", 19, col, a, "r", 2.5)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        fl = 0.85 + 0.15 * math.sin(ta * 23)
        if C_MAP <= ta < C_CLOUD:                                                     # ---- Karte: der Wind traegt sie nach Sueden
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.line(self.L_border, RED, 3.4, 1.0, 2.4, depth=False)
            u = 0.10 + 0.42 * ramp(ta, C_MAP - 0.5, C_CLOUD + 0.5); k = u * (len(self.track) - 1); j = int(k); c = self.track[j] + (self.track[j + 1] - self.track[j]) * (k - j)
            R.line(self.L_track, AMBER, 3.0, 0.9, 1.6, to=u, dash=500.0, depth=False, lift=0.0)
            S = 60.0; M = np.diag([S, S, S, 1.0]); M[:3, 3] = (c[0], c[1], c[2] * zs + 2000.0 - mo.MOUTH_Z * S)
            R.draw(self.env, M, emis=1.3, zs=1.0)
            R.draw(R.instances(self.mark, np.array([[c[0], c[1], c[2] * zs + 30, 140.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.2, lit=0, zs=1.0)
            head("THE WIND CARRIES THEM SOUTH", pulse(ta, C_MAP + 0.4, C_CLOUD - 0.4), "TOWARD THE BORDER")
            o.tag((self.bp[0], self.bp[1], (self.bp[2] + 40) * zs), "THE BORDER", pulse(ta, C_MAP + 0.6, C_CLOUD - 0.4), 150, 50, 28, RED)
            o.tag((c[0], c[1], c[2] * zs + 2000.0 + 60 * 12), "2,000 M UP", pulse(ta, C_MAP + 0.6, C_CLOUD - 0.4), 120, -50, 28, AMBER)
            o.note("Terrain: Mapzen terrain tiles · launch site and track only approximate · balloon not to scale", pulse(ta, C_MAP + 0.5, C_CLOUD - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if ta >= C_180:                                                               # ---- 180 m
            R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=0.0)
            R.lights = []; R.hide = 0.0
            R.begin(cam, fog=0.0004, sky=0.5)
            R.draw(self.floor); R.draw(self.sides)
            R.line(self.b180, RED, 4.0, 1.0, 2.6, depth=False)
            R.line(self.l180, AMBER, 3.2, 1.0, 2.0, to=ramp(ta, C_180 + 0.5, C_180 + 1.8), dash=10.0, depth=False)
            R.line(self.fields, (0.80, 0.86, 0.95), 1.8, ramp(ta, 921.2, 922.0), 1.0, depth=False)
            R.draw(R.instances(self.mark, np.array([[XS, 0, 2.0, 5.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
            o.text((W / 2, 150), "180 METRES SHORT", "InterDisplay-Bold.otf", 84, AMBER, pulse(ta, C_180 + 0.5, A1), "m", 1.0)
            o.tag((XS, 0, 2), "WHERE THEY CAME DOWN", pulse(ta, C_180 + 0.4, A1), -170, -30, 24, TEXT)
            q = cam.px((XS - 190, -180, 0)); a = pulse(ta, C_180 + 0.4, A1)
            if q:
                o.text((q[0], q[1] - 40), "EAST GERMANY", "Inter-Bold.otf", 24, TEXT_DIM, a, "l", 4.0); o.text((q[0], q[1] + 16), "THE WEST", "Inter-Bold.otf", 24, (150, 195, 255), a, "l", 4.0)
            q = cam.px((XS + 104, -215, 0))
            if q: o.text((q[0], q[1] + 12), "TWO FOOTBALL FIELDS · 210 M", "Inter-Bold.otf", 20, TEXT, pulse(ta, 921.3, A1), "m", 2.5)
            o.note("Schematic, north at the top · 180 m as reported by the family · the border line is drawn straight", pulse(ta, C_180 + 0.5, A1 - 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        cloud = ramp(ta, C_CLOUD + 0.2, 886.0) * (1 - ramp(ta, 898.6, 900.6)) if ta >= C_CLOUD else 0.0
        wet = ramp(ta, 886.0, 889.8) if ta >= C_CLOUD else 0.0
        landed = ramp(ta, 901.6, 903.0)
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=tuple(c * (1 - 0.6 * cloud) for c in (0.55, 0.62, 0.80)), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=1.0 - cloud)
        bx = XL if ta < C_MAP else XD
        burn = (ramp(ta, A0, A0 + 1) if ta < C_MAP else 1.0) * (1 - landed)
        R.lights = [((bx, 0, h + 3.2), 70.0, tuple(2.4 * burn * fl * q for q in (1.0, 0.56, 0.22))), ((bx, -30, h + 30), 90.0, (0.5, 0.55, 0.7))]
        if ta >= C_BAG: R.lights = [((BAG[0] - 0.4, BAG[1] - 0.9, 1.3), 5.0, tuple((0.45 + 0.35 * ramp(ta, 910.6, 912.0)) * q for q in (1.3, 1.1, 0.8))), ((XD, -30, 30), 90.0, (0.5, 0.55, 0.7))]
        R.hide = 12.0 if ta < C_UP or ta >= C_LAND else 0.0
        R.begin(cam, fog=0.0022 + 0.013 * cloud if ta < C_BAG else 0.004, sky=1.0 - 0.75 * cloud)
        R.draw(self.floor); R.draw(self.ground); R.draw(self.trees)
        if cloud > 0:
            sc = (ta - C_CLOUD) * 9.0 + float(np.interp(ta, [889.9, 899.6], [0, 1])) * 2600.0
            z = h - 350.0 + (self.boff + sc) % 700.0; e = np.sin(np.pi * ((self.boff + sc) % 700.0) / 700.0) ** 0.6
            D = np.concatenate([self.bxy, z[:, None], (self.bs * e * cloud)[:, None], np.tile(np.array([[0.20, 0.23, 0.30]]), (self.NB, 1))], 1).astype(np.float32)
            R.draw(R.instances(self.blob, D), emis=0.0)
        # Ballon
        if ta < C_BAG:
            tilt = landed; hgt = SC * (1 - 0.88 * ramp(ta, 901.8, 904.6)); sag = 1 - 0.07 * wet
            M = np.diag([SC * sag, SC * sag, hgt, 1.0]); M[0, 3] = bx - 5.0 * tilt; M[2, 3] = mo.MOUTH_Z * (1 - hgt) + h; M[0, 2] = -0.55 * tilt * SC
            R.draw(self.env, M, emis=(0.35 + 0.5 * burn * fl) * (1 - 0.45 * wet), tint=(0.10, 0.13, 0.20, 0.42 * wet), glow=G(886.0, 889.9, 0.18))
            Mp = np.eye(4); Mp[0, 3] = bx; Mp[2, 3] = h; R.draw(self.platform, Mp)
            if landed < 0.5:
                gl = [G(868.7, 870.3), G(869.5, 871.0), G(870.3, 873.0), G(870.3, 873.0)]
                for m, g_ in zip(self.one, gl): R.draw(m, Mp, glow=g_)
            if burn > 0.02:
                fz = 1.3 if ta > C_UP - 1.0 else 0.6
                Mf = np.diag([1.0, 1.0, fz, 1.0]); Mf[0, 3] = bx; Mf[2, 3] = 2.30 * (1 - fz) + h; R.draw(self.flame, Mf, emis=3.2 * fl * burn, lit=0)
        if ta >= C_LAND:
            a = min(0.9999, ramp(ta, 902.4, 903.4))
            if a > 0:
                R.draw(self.fam, alpha=a if a < 0.999 else 1.0, glow=G(903.3, 906.8, 0.45))
                u = ramp(ta, 907.2, 910.2); Mq = np.eye(4); Mq[0, 3] = mix(self.p0[0], self.p1[0], u); Mq[1, 3] = mix(self.p0[1], self.p1[1], u)
                R.draw(self.peter, Mq, alpha=a if a < 0.999 else 1.0, glow=tuple(max(x_, y_) for x_, y_ in zip(G(903.3, 906.8, 0.45), G(907.0, 910.4, 0.45))))
            R.draw(self.bag, glow=tuple(q * 0.12 * ramp(ta, 910.6, 911.6) for q in AM))
        # Schrift
        head("4 JULY 1979", pulse(ta, A0 + 0.5, C_UP + 1.2), "THE EARLY HOURS · THE STRELZYK FAMILY, ALONE" if ta > 864.8 else "THE EARLY HOURS")
        for i, (tt, s) in enumerate(((868.7, "FATHER"), (869.5, "MOTHER"), (870.3, "TWO SONS"), (871.4, "HALF PAST ONE IN THE MORNING"))):
            item(i, s, pulse(ta, tt, C_UP + 1.2), AMBER if i == 3 else TEXT)
        if C_UP - 0.2 < ta < C_MAP:
            low("THEY LIFT OFF", pulse(ta, C_UP, 875.6, 0.2, 0.4), TEXT, 40); low("IT WORKS", pulse(ta, 874.6, C_MAP - 0.4, 0.2, 0.4), AMBER, 40, 990)
            meter(pulse(ta, 875.4, C_MAP - 0.4))
        if C_CLOUD <= ta < C_BAG:
            sink = ta > 889.9
            meter(pulse(ta, C_CLOUD + 0.4, 903.0), RED if sink and h > 1 else AMBER, "SINKING" if sink and h > 1 else None)
            head("THEN THEY FLY INTO A CLOUD", pulse(ta, C_CLOUD + 0.4, 893.4), "THE FABRIC SOAKS UP WATER" if ta > 886.0 else None)
            item(0, "WATER IS HEAVY", pulse(ta, 888.2, 893.4)); item(1, "THE FLAME CAN'T FIGHT IT", pulse(ta, 891.8, 893.4), RED)
            head("THEY CAN'T SEE A THING", pulse(ta, 893.6, 901.2), "HAVE THEY CROSSED? THEY DON'T KNOW" if ta > 895.3 else None)
            low("FALLING THROUGH THE DARK", pulse(ta, 897.2, 899.5, 0.3, 0.3))
            head("THEY COME DOWN IN A FOREST", pulse(ta, 901.4, C_BAG - 0.4), "ALL FOUR ALIVE" if ta > 903.3 else None)
            low("ARE THEY IN THE WEST?", pulse(ta, 905.0, C_BAG - 0.4, 0.3, 0.4), TEXT, 40)
            o.note("Symbolic scene · altitude between the stated values (1,000 m, 2,000 m, ground) is assumed", pulse(ta, C_CLOUD + 0.6, C_BAG - 0.5))
        elif ta >= C_BAG:
            head("PETER CREEPS OFF TO FIND OUT", pulse(ta, C_BAG + 0.4, 914.2), "ON THE GROUND: A CRUMPLED PAPER BAG FROM A BAKERY" if ta > 909.6 else None, TEXT, 46)
            head("HE READS THE PRINT", pulse(ta, 914.5, C_180 - 0.4), "THE BAKERY IS IN EAST GERMANY" if ta > 916.2 else None, RED, 48)
            o.note("Symbolic scene: forest, figures and paper bag are generic models", pulse(ta, C_BAG + 0.6, C_180 - 0.5))
        else:
            o.note("Symbolic scene · balloon shape and colour assumed · launch site not shown to scale", pulse(ta, A0 + 0.8, C_MAP - 0.5))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

    def cam_rel(self, ta):
        """Kamera relativ zum Ballon (Hoehe wird in frame addiert)."""
        if ta < C_MAP: K = [(C_UP, (XL, 0, 2.4, 11.0, -110, 4)), (875.4, (XL, 0, 9.0, 44.0, -124, -16)), (C_MAP, (XL, 0, 11.0, 70.0, -134, -24))]
        else: K = [(C_CLOUD, (XD, 0, 11, 70, -30, -4)), (890.0, (XD, 0, 11, 62, -6, 2)), (898.0, (XD, 0, 11, 66, 14, -12)), (C_LAND, (XD, 0, 9, 74, 22, 8)), (902.2, (XD, 0, 7, 60, 26, 12))]
        c = campath([(tk - A0, v) for tk, v in K], ta - A0)
        ts = [k[0] for k in K]; i = max(0, min(len(K) - 2, int(np.searchsorted(ts, ta) - 1))); u = ease((ta - ts[i]) / (ts[i + 1] - ts[i])) if ts[i + 1] > ts[i] else 0
        a, b = K[i][1], K[i + 1][1]
        return [mix(a[j], b[j], u) for j in range(6)]

if __name__ == "__main__":
    run(Juli())
