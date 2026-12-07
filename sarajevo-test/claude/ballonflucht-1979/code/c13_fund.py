"""Der Weg zurueck und der Fund (16:33-17:45 der Aufnahme): neun Stunden fuer 5,5 km, 14 km zum Auto, zu Hause,
der Ballon bleibt im Wald liegen, 20. Juli: ein Jaeger findet ihn, die Stasi weiss Bescheid, Peter geht zu Guenter,
35 km nach Sueden. Lande- und Startplatz sowie der Weg sind nur ungefaehr eingetragen."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c06_poessneck import Poessneck, PN
from c09_erster import tree_geo
from c10_zweiter import taff_envelope, fig, SC

A0, A1 = 993.0, 1064.6
C_HEAP, C_KNOW, C_MEN, C_35 = 1012.3, 1030.0, 1039.5, 1057.2
CUTS = (C_HEAP, C_KNOW, C_MEN, C_35)
AM = (1.0, 0.62, 0.18)
XD = 1200.0

class Fund:
    name, out, DUR = "c13-fund", "probe-fund.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(51); w = p.w
        px, py = PN[0], PN[1]; by = float(p.bp[1])
        self.land = np.array([px + 500.0, by + 400.0]); self.zone = self.land + np.array([-300.0, 5500.0]); self.car = np.array([px - 200.0, by + 15000.0])
        def path(a, b, n, wig):
            u = np.linspace(0, 1, n); x = a[0] + (b[0] - a[0]) * u + wig * np.sin(u * 9.0) * np.sin(math.pi * u); y = a[1] + (b[1] - a[1]) * u
            return np.stack([x, y, w.height(x, y) + 70.0], 1)
        self.s1 = path(self.land, self.zone, 80, 260.0); self.s2 = path(self.zone, self.car, 120, 700.0); self.s3 = path(self.car, (px, py), 120, 500.0)
        self.L1, self.L2, self.L3 = R.lines(self.s1), R.lines(self.s2), R.lines(self.s3)
        self.L_border = R.lines(w.border())
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((6, 7), np.float32))
        C = []
        for r in (25e3, 60e3, 110e3, 170e3):
            a = np.linspace(0, 2 * math.pi, 181); x = self.land[0] + r * np.cos(a); y = self.land[1] + r * np.sin(a); C.append(np.stack([x, y, w.height(x, y) + 400.0], 1))
        self.circ = [R.lines(c) for c in C]
        # Wald mit dem liegengebliebenen Ballon
        g = Geo(); g.quads([[(-60000, -60000, -0.5), (60000, -60000, -0.5), (60000, 60000, -0.5), (-60000, 60000, -0.5)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        tg = tree_geo(); inst = []
        for _ in range(1500):
            a, r = rng.uniform(0, 2 * math.pi), 135 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            if math.hypot(x + 4, y) < 15 or (-4 < x < 30 and -12 < y < 2): continue
            inst.append([XD + x, y, 0, rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        g = Geo(); g.revolve([(0.0, 0.0), (140.0, 0.0)], 48, (0.15, 0.22, 0.19), center=(XD, 0, 0.05), smooth=False); self.ground = R.mesh(g)
        self.env = R.mesh(taff_envelope()); self.platform = R.mesh(mo.platform())
        sub = Geo(); mo.person(sub, 0.001, 0.0, 1.78, (0.20, 0.30, 0.20), (0.22, 0.20, 0.16), (0.30, 0.34, 0.24), 0, z=0.0)
        g = Geo(); mo._put(g, sub, 0.0, 0.0, 0.0, math.pi); self.hunter = R.mesh(g)
        # Buehne: zwei Maenner
        g = Geo(); fig(g, 0, 0.0, 0.0, 0.0); self.peter = R.mesh(g)
        g = Geo(); fig(g, 1, 1.0, 0.0, math.pi); self.guenter = R.mesh(g)

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp; by = float(self.p.bp[1])
        K = [(A0, (px, by + 3500, hp, 15000, 184, 42)), (999.0, (px, by + 6500, hp, 24000, 182, 40)), (1004.0, (px, by + 13000, hp, 36000, 180, 40)), (C_HEAP, (px, py - 2500, hp, 15000, 176, 30)),
             (C_HEAP, (XD - 2, 0, 2, 44, 30, 20)), (1021.6, (XD - 2, -1, 2, 36, 52, 16)), (C_KNOW, (XD + 2, -2, 1.4, 22, 70, 12)),
             (C_KNOW, (px, by + 10000, hp, 60000, 180, 50)), (C_MEN, (px, by + 40000, hp, 330000, 180, 58)),
             (C_MEN, (-1.0, 0, 1.2, 10.5, -16, 8)), (1045.4, (0.0, 0, 1.25, 7.2, -4, 6)), (1054.0, (0.6, 0, 1.3, 6.0, 12, 6)), (C_35, (0.4, 0, 1.3, 6.6, 18, 7)),
             (C_35, (px, py - 8000, hp, 30000, 178, 28)), (A1, (px, py - 15000, hp, 48000, 186, 36))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, p = self.R, self.p; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        is_map = ta < C_HEAP or C_KNOW <= ta < C_MEN or ta >= C_35
        if is_map:
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4) + 3.0 * ramp(math.log10(d), 4.9, 5.3)
            dawn = ramp(ta, 1004.0, 1011.0) if ta < C_HEAP else 0.0
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=tuple(mix(a_, b_, dawn) for a_, b_ in zip((0.66, 0.78, 1.05), (1.05, 0.92, 0.80))), skyCol=tuple(mix(a_, b_, dawn) for a_, b_ in zip((0.22, 0.27, 0.40), (0.34, 0.36, 0.44))), gndCol=(0.05, 0.06, 0.09), stars=1.0 - dawn)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.draw(p.houses, glow=tuple(0.3 * c for c in (1.0, 0.78, 0.46)))
            if d < 60000: R.line(p.roads_big, (0.62, 0.58, 0.48), 7.0, 0.5, 0.6, meters=True)
            R.line(self.L_border, RED, 3.4, 1.0, 2.4, depth=False)
            pz = lambda P3, up=40.0: (P3[0], P3[1], (P3[2] + up) * zs)
            def dot(P3, size, col=(1.0, 0.85, 0.5), em=1.5):
                R.draw(R.instances(self.mark, np.array([[P3[0], P3[1], P3[2] * zs + 40, size, *col]], np.float32)), emis=em, lit=0, zs=1.0)
            def along(S, u):
                k = min(max(u, 0.0), 1.0) * (len(S) - 1); j = min(int(k), len(S) - 2); return S[j] + (S[j + 1] - S[j]) * (k - j)
            if ta < C_HEAP:
                u1, u2, u3 = ramp(ta, 993.4, 998.8), ramp(ta, 999.6, 1003.6), ramp(ta, 1004.2, 1010.5)
                R.line(self.L1, RED, 3.4, 1.0, 2.2, to=u1, dash=160.0, depth=False)
                R.line(self.L2, AMBER, 3.2, 1.0, 1.8, to=u2, dash=300.0, depth=False)
                R.line(self.L3, (0.85, 0.88, 0.95), 2.8, 0.9, 1.4, to=u3, depth=False)
                pos = along(self.s1, u1) if u2 <= 0 else along(self.s2, u2) if u3 <= 0 else along(self.s3, u3)
                dot(pos, d / 110.0); dot(self.s1[0], d / 170.0, (1.0, 0.4, 0.3), 1.0)
                head("IT TAKES THEM NINE HOURS TO GET OUT", P(A0 + 0.4, 999.3), "NINE HOURS FOR FIVE AND A HALF KILOMETRES" if ta > 996.1 else None, TEXT, 46)
                head("THEN ANOTHER 14 KM ON FOOT", P(999.6, 1003.9), "TO WHERE THEY LEFT THE CAR", TEXT, 46)
                head("THEY GET HOME", P(1004.1, C_HEAP - 0.4), "JUST IN TIME TO CALL IN SICK" if ta > 1004.9 else None, TEXT, 46)
                item(0, "AT THE FACTORY · AND AT SCHOOL", P(1006.6, C_HEAP - 0.4)); item(1, "AS IF IT HAD BEEN A PERFECTLY ORDINARY NIGHT", P(1009.4, C_HEAP - 0.4), AMBER)
                o.tag(pz(self.s1[0]), "WHERE THEY CAME DOWN", P(A0 + 0.5, 1003.8), -190, 110, 24, TEXT, sub="180 m from the border")
                o.tag(pz(self.s1[-1]), "OUT OF THE RESTRICTED ZONE", P(997.4, 1003.8), 140, -20, 24, TEXT)
                o.tag(pz(self.s2[-1]), "THE CAR", P(1002.4, 1008.0), -130, -30, 24, AMBER)
                o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", P(1006.0, C_HEAP - 0.4), 130, 40, 28)
                o.tag(pz(p.bp), "THE BORDER", P(A0 + 0.5, 1003.8), 190, 60, 24, RED)
                o.note("Terrain: Mapzen terrain tiles · landing site, parking place and route on foot are only approximate (not documented precisely)", P(A0 + 0.6, C_HEAP - 0.5, 0.4, 0.4))
            elif ta < C_MEN:
                for i, c in enumerate(self.circ):
                    a = pulse(ta, C_KNOW + 1.0 + 1.6 * i, C_MEN, 0.8, 0.4); R.line(c, RED, 2.6, 0.8 * a, 1.8, to=ramp(ta, C_KNOW + 1.0 + 1.6 * i, C_KNOW + 3.0 + 1.6 * i), dash=d / 60.0, depth=False)
                dot(self.s1[0], d / 120.0, (1.0, 0.4, 0.3), 1.6)
                head("NOW THE SECRET POLICE KNOW", P(C_KNOW + 0.4, C_MEN - 0.4), None, RED, 50)
                for i, (tt, s) in enumerate(((1030.4, "SOMEWHERE IN THIS COUNTRY"), (1033.6, "THERE'S SOMEBODY WHO CAN BUILD A BALLOON"), (1036.0, "WHO ALMOST MADE IT"), (1037.6, "AND WHO WILL TRY AGAIN"))):
                    item(i, s, P(tt, C_MEN - 0.4), AMBER if i == 3 else TEXT, 176)
                o.tag(pz(self.s1[0]), "THE BALLOON", P(C_KNOW + 0.5, C_MEN - 0.4), 130, 60, 24, RED)
                o.note("Circles are symbolic – a search that can start anywhere", P(C_KNOW + 0.6, C_MEN - 0.5, 0.4, 0.4))
            else:
                R.line(p.way, AMBER, 3.6, 1.0, 2.0, to=ramp(ta, 1060.6, 1063.4), dash=900.0, depth=False)
                head("FOR BOTH FAMILIES", P(C_35 + 0.4, A1), "THERE'S ONLY ONE SAFE PLACE LEFT", TEXT, 48)
                o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", P(C_35 + 0.5, A1), 130, 40, 28)
                o.tag(pz(p.bp), "THE BORDER", P(1060.8, A1), -170, 70, 28, RED)
                mid = cam.px((PN[0], (PN[1] + p.bp[1]) / 2, 500 * zs))
                if mid: o.text((mid[0] + 26, mid[1] - 30), "35 KM SOUTH", "InterDisplay-Bold.otf", 44, AMBER, P(1061.4, A1), "l", 1.0)
                q = cam.px((p.bp[0] + 6000, p.bp[1] - 20000, 550 * zs))
                if q: o.text((q[0], q[1]), "THE WEST", "Inter-Bold.otf", 30, (150, 195, 255), P(1062.4, A1), "m", 5.0)
                o.note("Terrain: Mapzen terrain tiles · straight-line distance to the border is about %d km" % round(p.dist_km), P(C_35 + 0.6, A1 - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if ta < C_KNOW:                                                               # ---- der Ballon bleibt liegen
            R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=1.0)
            day = ramp(ta, 1021.6, 1023.0)
            R.lights = [((XD - 4, -6, 9.0), 40.0, tuple((0.5 + 0.7 * day) * q for q in (1.1, 1.0, 0.85)))]
            R.hide = 12.0
            R.begin(cam, fog=0.004, sky=1.0)
            R.draw(self.floor); R.draw(self.ground); R.draw(self.trees)
            M = np.diag([SC * 1.05, SC * 0.9, SC * 0.10, 1.0]); M[0, 3] = XD - 7.0; M[2, 3] = mo.MOUTH_Z * (1 - SC * 0.10) - 2.9; M[0, 2] = -0.5 * SC
            R.draw(self.env, M, emis=0.45, glow=G(1014.1, 1018.4, 0.25))
            Mp = np.eye(4); Mp[0, 3] = XD; R.draw(self.platform, Mp)
            hu = ramp(ta, 1021.8, 1026.4)
            if hu > 0:
                Mh = np.eye(4); Mh[0, 3] = XD + mix(34.0, 5.5, hu); Mh[1, 3] = mix(-9.0, -3.0, hu)
                R.draw(self.hunter, Mh, alpha=0.999 * min(1.0, hu * 5) + 0.0005 if hu < 0.2 else 1.0, glow=G(1021.8, 1027.8, 0.45))
            head("BACK IN THAT FOREST", P(C_HEAP + 0.4, 1018.5), "180 METRES FROM THE BORDER LIES A BALLOON" if ta > 1014.1 else None, TEXT, 46)
            head("FOR MORE THAN TWO WEEKS", P(1018.7, 1021.6), "NOTHING HAPPENS", TEXT, 46)
            head("20 JULY 1979", P(1021.8, C_KNOW - 0.4), "A HUNTER IN THE BORDER ZONE STUMBLES OVER A HUGE HEAP OF FABRIC" if ta > 1023.4 else None, TEXT, 46)
            low("HE REPORTS IT", P(1028.0, C_KNOW - 0.4, 0.3, 0.4), RED, 40)
            # Kalender Juli 1979 (1. Juli = Sonntag)
            a = P(1018.6, C_KNOW - 0.4, 0.4, 0.4)
            if a > 0:
                cx, cy, cw, ch = W - 96 - 7 * 62, 96, 62, 50; today = 4 + int(16 * ramp(ta, 1018.9, 1021.7) + 0.001)
                o.plate((cx - 18, cy - 54, cx + 7 * cw + 6, cy + 6 * ch + 22), a * 0.9)
                o.text((cx, cy - 40), "JULY 1979", "Inter-Bold.otf", 22, TEXT, a, "l", 4.0)
                for i, wd in enumerate("MTWTFSS"): o.text((cx + i * cw + cw / 2 - 8, cy), wd, "Inter-SemiBold.otf", 15, TEXT_DIM, a, "m", 0.0)
                for day_ in range(1, 32):
                    col = (day_ + 5) % 7; row = (day_ + 5) // 7 - (0 if True else 0); x = cx + col * cw + cw / 2 - 8; y = cy + 30 + (row - 0) * ch
                    c = RED if day_ == 4 else AMBER if (day_ == 20 and today >= 20) else TEXT if 4 < day_ <= today else TEXT_DIM
                    o.text((x, y), str(day_), "Inter-Bold.otf" if day_ in (4, 20) else "Inter-Medium.otf", 22, c, a * (1.0 if day_ <= today else 0.55), "m", 0.0)
            o.note("Symbolic scene: forest, heap of fabric and figure are generic models", P(C_HEAP + 0.6, C_KNOW - 0.5, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

        # ---------------------------------------------------------------- Buehne: Peter geht zu Guenter
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.50, 0.56, 0.74), skyCol=(0.16, 0.19, 0.27), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        R.lights = [((-2.6, -3.0, 4.2), 11.0, (1.25, 0.98, 0.70)), ((2.6, -3.0, 4.2), 11.0, (1.25, 0.98, 0.70)), ((0, 4.0, 3.0), 12.0, (0.3, 0.3, 0.45))]
        R.hide = 0.0
        R.begin(cam, fog=0.012, sky=0.5)
        R.draw(p.floor); R.line(p.rings, (0.45, 0.52, 0.66), 1.4, 0.5, 0.6)
        walk = ramp(ta, C_MEN + 0.3, 1045.0); Mq = np.eye(4); Mq[0, 3] = mix(-5.6, -1.0, walk)
        R.draw(self.peter, Mq, glow=G(C_MEN + 0.2, 1043.0, 0.4))
        red = P(1049.3, C_35, 0.5, 0.5)
        R.draw(self.guenter, glow=tuple(max(a_, b_) for a_, b_ in zip(G(1043.0, 1049.2, 0.45), (0.5 * red, 0.10 * red, 0.07 * red))))
        for key, x, s in (("p", Mq[0, 3], "PETER"), ("g", 1.0, "GÜNTER")):
            q = cam.px((x, 0, 2.05))
            if q: o.text((q[0], q[1] - 30), s, "Inter-Bold.otf", 21, TEXT, P(C_MEN + 0.6, C_35 - 0.4), "m", 2.5)
        head("PETER DOESN'T WAIT FOR THEM", P(C_MEN + 0.4, 1045.3), "HE GOES TO SEE THE ONE MAN HE HASN'T SPOKEN TO IN MONTHS" if ta > 1041.4 else None, TEXT, 46)
        head("GÜNTER WETZEL QUIT", P(1045.5, 1053.9), "BUT HE SEWED THOSE BALLOONS" if ta > 1047.0 else None, TEXT, 46)
        item(0, "IF THEY ARREST PETER, THEY'LL SOON BE RINGING GÜNTER'S DOORBELL TOO", P(1049.3, 1053.9))
        head("QUITTING DOESN'T PROTECT HIM ANYMORE", P(1054.1, C_35 - 0.4), None, RED, 46)
        o.note("Model figures – symbols, not portraits", P(C_MEN + 0.6, C_35 - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Fund())
