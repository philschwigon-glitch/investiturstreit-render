"""Auf welcher Seite? (23:57-26:09 der Aufnahme): alle acht leben, die Maenner gehen los; was auf dem Spiel steht
(Osten: Gefaengnis, Kinder weg / Westen: frei); Hinweise (kleine Felder, Markenname, Polizeiwagen: ein Audi);
"Are we in the West?" – "Of course. Where else?"; die Karte zieht zurueck: 18 km, 28 Minuten.
Buehnenbilder sind Sinnbilder (Figuren, Felder, Landmaschine, Strasse und Wagen sind allgemeine Modelle)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL, ZIEL
import modelle as mo
from c00_cold_open import ColdOpen
from c09_erster import tree_geo
from c10_zweiter import fig

A0, A1 = 1437.5, 1569.0
C_STAKE, C_LINE, C_FIELD, C_MACH, C_ROAD, C_MAP = 1449.5, 1485.8, 1492.0, 1503.3, 1517.5, 1550.0
CUTS = (C_STAKE, C_LINE, C_FIELD, C_MACH, C_ROAD, C_MAP)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
NAILA = LL(11.7077, 50.3299)
XF, XM, XR = 600.0, 1400.0, 2000.0
S = -math.pi / 2

class Seite:
    name, out, DUR = "c18-seite", "probe-seite.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(91)
        zx, zy, _ = LL(*ZIEL); self.Z = np.array([zx, zy]); self.zh = zh = float(w.height(zx, zy)[0]); self.L = float(np.hypot(zx, zy))
        s = np.linspace(0, self.L, 200); xs, ys = zx * s / self.L, zy * s / self.L; self.L_track = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.nh = float(w.height(NAILA[0], NAILA[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((8, 7), np.float32))
        # Absturzstelle
        self.patch = R.mesh(w.terrain(zx - 1500, zx + 1500, zy - 1500, zy + 1500, 25.0))
        tg = tree_geo(); inst = []
        for _ in range(5200):
            a, r = rng.uniform(0, 2 * math.pi), 420 * math.sqrt(rng.uniform(0, 1)); x, y = r * math.cos(a), r * math.sin(a)
            if math.hypot(x + 3, y) < 12 or (0 < x < 26 and -12 < y < 4): continue
            inst.append([zx + x, zy + y, float(w.height(zx + x, zy + y)[0]), rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        # Strasse: Baeume beiderseits
        for _ in range(900):
            x, y = rng.uniform(XR - 160, XR + 260), rng.uniform(9, 70) * rng.choice([-1, 1])
            inst.append([x, y, 0.0, rng.uniform(13, 20), *(rng.uniform(0.75, 1.2) * np.array([rng.uniform(0.9, 1.1), 1, rng.uniform(0.9, 1.15)]))])
        self.trees = R.mesh(tg, np.array(inst, np.float32))
        P = [(0, 5.0, -3.0), (3, 6.2, -1.6), (1, 7.6, -3.4), (2, 8.6, -1.8), (4, 4.2, -5.0), (5, 6.6, -5.4), (6, 8.0, -5.2)]
        g = Geo()
        for i, dx, dy in P:
            if i not in (0, 1): fig(g, i, zx + dx, zy + dy, S)
        fig(g, 7, zx + 8.6 + 0.0, zy - 1.8 - 0.2, S, True)
        d = g.data(); d[:, 2] += zh; self.stay = R.mesh(d)
        g = Geo(); fig(g, 0, zx + 5.0, zy - 3.0, S); fig(g, 1, zx + 7.6, zy - 3.4, S); d = g.data(); d[:, 2] += zh; self.men_c = R.mesh(d)
        g = Geo(); fig(g, 1, zx + 7.6, zy - 3.4, S); d = g.data(); d[:, 2] += zh; self.guenter_c = R.mesh(d)
        # Buehne: die acht
        g = Geo(); g.quads([[(-60000, -60000, -0.01), (60000, -60000, -0.01), (60000, 60000, -0.01), (-60000, 60000, -0.01)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.01] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(0.0, (2.5, 5.0, 7.5)) + ring(XM, (3.0, 6.0)))
        g = Geo(); fig(g, 0, -1.6, 0.0, S); fig(g, 3, -0.6, 0.15, S); fig(g, 1, 0.6, 0.0, S); fig(g, 2, 1.6, 0.15, S); self.parents = R.mesh(g)
        g = Geo(); fig(g, 4, -2.2, -1.2, S); fig(g, 5, -0.8, -1.3, S); fig(g, 6, 0.7, -1.3, S); fig(g, 7, 1.7, -1.25, S); self.kids = R.mesh(g)
        bars = []
        for x in np.arange(-2.4, 2.41, 0.4): bars += [np.array([[x, -0.55, 0], [x, -0.55, 2.3]], np.float32), np.array([[x, 0.8, 0], [x, 0.8, 2.3]], np.float32)]
        for y in np.arange(-0.55, 0.81, 0.45): bars += [np.array([[-2.4, y, 0], [-2.4, y, 2.3]], np.float32), np.array([[2.4, y, 0], [2.4, y, 2.3]], np.float32)]
        bars += [np.array([[-2.4, -0.55, z], [2.4, -0.55, z], [2.4, 0.8, z], [-2.4, 0.8, z], [-2.4, -0.55, z]], np.float32) for z in (0.02, 2.3)]
        self.bars = R.lines(bars)
        # Felder: links riesig (Osten), rechts klein
        g = Geo(); z = 0.02
        g.quads([[(XF - 640, -260, z), (XF - 20, -260, z), (XF - 20, 260, z), (XF - 640, 260, z)]], (0.30, 0.34, 0.20))
        x = XF + 20.0
        while x < XF + 640:
            wd = rng.uniform(35, 80); y = -260.0
            while y < 260:
                ln = rng.uniform(70, 160); c = np.array([(0.30, 0.36, 0.20), (0.42, 0.40, 0.22), (0.22, 0.34, 0.22), (0.36, 0.30, 0.20), (0.48, 0.46, 0.28)][rng.integers(5)]) * rng.uniform(0.85, 1.1)
                g.quads([[(x, y, z), (min(x + wd, XF + 640) - 2, y, z), (min(x + wd, XF + 640) - 2, min(y + ln, 260) - 2, z), (x, min(y + ln, 260) - 2, z)]], c); y += ln
            x += wd
        self.fields = R.mesh(g)
        self.furrow = R.lines([np.array([[XF - 640, y, 0.06], [XF - 20, y, 0.06]], np.float32) for y in np.arange(-250, 251, 12.5)])
        self.lineN = R.lines([np.array([[XF + 20, 90, 0.4], [XF + 640, 60, 0.4]], np.float32)]); self.lineS = R.lines([np.array([[XF + 20, -110, 0.4], [XF + 640, -70, 0.4]], np.float32)])
        # Landmaschine (allgemeines Modell eines Anhaengers mit Typenschild)
        g = Geo(); c = (0.22, 0.36, 0.26)
        g.box((XM - 2.2, -1.0, 0.9), (XM + 2.2, 1.0, 1.05), (0.3, 0.3, 0.32)); g.box((XM - 2.2, -1.0, 1.05), (XM + 2.2, -0.94, 1.9), c); g.box((XM - 2.2, 0.94, 1.05), (XM + 2.2, 1.0, 1.9), c)
        g.box((XM - 2.2, -1.0, 1.05), (XM - 2.14, 1.0, 1.9), c); g.box((XM + 2.14, -1.0, 1.05), (XM + 2.2, 1.0, 1.9), c); g.box((XM + 2.2, -0.05, 0.9), (XM + 3.6, 0.05, 1.0), (0.3, 0.3, 0.32))
        for sx in (-1.0, 1.0):
            for sy in (-1.18, 1.0): g.box((XM + sx - 0.45, sy, 0.0), (XM + sx + 0.45, sy + 0.18, 0.9), (0.06, 0.06, 0.07))
        self.machine = R.mesh(g)
        g = Geo(); g.box((XM - 0.55, -1.02, 1.32), (XM + 0.55, -1.0, 1.62), (0.92, 0.88, 0.70), 0.6)
        for k in range(2): g.box((XM - 0.42, -1.03, 1.52 - 0.12 * k), (XM + 0.42 - 0.25 * k, -1.02, 1.57 - 0.12 * k), (0.15, 0.15, 0.17))
        self.plate = R.mesh(g)
        # Strasse, Wagen, die zwei Maenner
        g = Geo(); g.quads([[(XR - 200, -3.2, 0.02), (XR + 300, -3.2, 0.02), (XR + 300, 3.2, 0.02), (XR - 200, 3.2, 0.02)]], (0.17, 0.17, 0.19)); self.road = R.mesh(g)
        self.mid = R.lines([np.array([[XR - 200, 0, 0.05], [XR + 300, 0, 0.05]], np.float32)])
        g = Geo(); wh = (0.90, 0.90, 0.88); gr = (0.16, 0.42, 0.26)
        g.box((-2.2, -0.82, 0.30), (2.2, 0.82, 0.88), wh); g.box((-2.2, -0.83, 0.30), (-0.9, 0.83, 0.89), gr); g.box((0.1, -0.83, 0.30), (1.1, 0.83, 0.86), gr)
        g.box((-0.2, -0.74, 0.88), (1.6, 0.74, 1.38), (0.12, 0.16, 0.22)); g.box((-0.25, -0.76, 1.38), (1.65, 0.76, 1.44), wh)
        for sx in (-1.4, 1.4):
            for sy in (-0.84, 0.72): g.box((sx - 0.31, sy, 0.0), (sx + 0.31, sy + 0.12, 0.62), (0.06, 0.06, 0.07))
        self.car = R.mesh(g)
        g = Geo(); g.box((0.55, -0.12, 1.44), (0.85, 0.12, 1.60), (0.25, 0.45, 1.0), 2.0); self.beacon = R.mesh(g)
        g = Geo()
        for sy in (-0.6, 0.6): g.box((-2.22, sy - 0.14, 0.60), (-2.20, sy + 0.14, 0.76), (1.0, 0.95, 0.75), 3.0)
        self.lamps = R.mesh(g)
        g = Geo(); fig(g, 0, 0.0, 0.0, 0.2); fig(g, 1, 0.9, -0.5, 0.35); self.men = R.mesh(g)

    def carx(self, ta):
        return XR + 8.0 + 170.0 * (1 - ramp(ta, 1518.0, 1541.5)) ** 1.6

    def cam(self, ta):
        zx, zy = self.Z; zh = self.zh; cx = self.carx(ta)
        K = [(A0, (zx + 4, zy - 2, zh + 5, 46, 20, 16)), (1444.0, (zx + 6.5, zy - 3, zh + 1.3, 15, 6, 9)), (C_STAKE, (zx + 6.5, zy - 3.5, zh + 1.3, 13, -10, 8)),
             (C_STAKE, (0, -0.4, 1.1, 12.5, 10, 10)), (1462.0, (0, -0.4, 1.1, 11.0, -4, 8)), (1473.6, (0, -1.4, 1.1, 13.5, -12, 12)), (C_LINE, (0, -0.6, 1.1, 11.0, 8, 8)),
             (C_LINE, (XF + 330, -10, 0, 560, 0, 58)), (C_FIELD, (XF + 330, -10, 0, 520, 4, 54)),
             (C_FIELD, (XF + 250, 0, 0, 1150, 0, 50)), (1498.0, (XF - 100, 0, 0, 1250, 0, 52)), (C_MACH, (XF + 200, 0, 0, 1050, 6, 46)),
             (C_MACH, (XM, 0, 1.2, 13, -30, 12)), (1509.8, (XM, -0.6, 1.4, 6.5, -6, 6)), (C_ROAD, (XM, -0.4, 1.4, 7.5, 8, 7)),
             (C_ROAD, (XR + 30, 0, 1.5, 52, 100, 6)), (1529.2, (XR + 12, -1, 1.2, 30, 108, 5)), (1538.8, (XR + 10, 0, 1.0, 17, 60, 8)), (1545.0, (XR + 5, 0, 1.1, 13, 30, 9)), (C_MAP, (XR + 4.5, 0, 1.1, 12, 18, 10)),
             (C_MAP, (zx, zy, zh, 2600, 4, 34)), (1556.6, (zx * 0.9, zy * 0.75, zh, 15000, 0, 40)), (1562.8, (zx * 0.6, zy * 0.55, zh, 32000, 0, 46)), (A1, (zx * 0.55, zy * 0.5, zh, 35000, 4, 48))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, co = self.R, self.co; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; zx, zy = self.Z; zh = self.zh
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        real = ta < C_STAKE or ta >= C_MAP
        if real:                                                                      # ---- wirkliches Gelaende
            zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
            R.hide = 12.0 if d < 200 else 0.0
            R.lights = [((zx + 6, zy - 8, zh + 5), 26.0, (0.8, 0.78, 0.7))] if ta < C_STAKE else []
            R.begin(cam, zs=zs, z0=0.0)
            if ta < C_STAKE:
                R.draw(co.t_wide); R.draw(self.patch); R.draw(self.trees)
                M = np.eye(4); M[:3, 3] = (zx, zy, zh)
                Me = M @ np.diag([1.0, 1.0, 0.14, 1.0]); Me[2, 3] = zh + mo.MOUTH_Z * 0.86 - 2.6; Me[0, 2] = -0.5; Me[0, 3] = zx - 7.0
                hd = R.hide; R.hide = 0.0
                for e in co.env: R.draw(e, Me, emis=0.45)
                R.draw(co.platform, M)
                R.draw(self.stay, glow=G(1437.8, 1441.6, 0.4) if ta < 1445 else G(1445.6, 1447.6, 0.4))
                walk = ramp(ta, 1447.7, C_STAKE + 0.5); Mw = np.eye(4); Mw[0, 3] = 6.0 * walk; Mw[1, 3] = 14.0 * walk
                R.draw(self.men_c, Mw, glow=G(1437.8, 1441.6, 0.4) if ta < 1445 else G(1447.7, C_STAKE, 0.45))
                if 1439.6 < ta < 1445.4: R.ctx.depth_func = "<="; R.draw(self.guenter_c, glow=G(1439.6, 1445.2, 0.5, RD)); R.ctx.depth_func = "<"
                R.hide = hd
                head("ALL EIGHT ARE ALIVE", P(A0 + 0.4, 1445.4), "GÜNTER HAS HURT HIS LEG · HE CAN STILL WALK" if ta > 1439.6 else None, TEXT, 48)
                low("BUT WHICH SIDE ARE THEY ON?", P(1443.2, 1445.4, 0.3, 0.3), AMBER, 40)
                head("THE WOMEN AND CHILDREN HIDE", P(1445.6, C_STAKE - 0.4), "THE TWO MEN SET OFF" if ta > 1447.7 else None, TEXT, 46)
                o.note("Terrain: Mapzen terrain tiles · forest and figures are schematic", P(A0 + 0.6, C_STAKE - 0.5, 0.4, 0.4))
            else:
                for m in (co.t_wide, co.t_far, co.t_mid, co.t_near): R.draw(m)
                R.draw(self.patch)
                R.draw(co.houses)
                R.line(co.border, RED, 3.6, 1.0, 2.4, depth=False)
                R.line(self.L_track, AMBER, 3.2, P(1556.0, A1 + 1), 1.8, to=ramp(ta, 1556.4, 1561.4), frm=0.0, dash=300.0, depth=False)
                R.draw(R.instances(self.mark, np.array([[zx, zy, zh * zs + 30, d / 110.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0, zs=1.0)
                head("NOW THE MAP CAN FINALLY PULL BACK", P(C_MAP + 0.4, 1556.6), "THE RED LINE IS BEHIND THEM · BY SEVERAL KILOMETRES" if ta > 1553.0 else None, TEXT, 46)
                head("18 KM · 28 MINUTES", P(1559.6, A1), "AFTER A YEAR AND A HALF" if ta > 1562.9 else None, AMBER, 56)
                low("THE MEN RUN BACK INTO THE FOREST, SHOUTING IT TO THE OTHERS", P(1565.4, A1, 0.3, 0.3), TEXT, 30)
                o.tag((zx, zy, (zh + 30) * zs), "WHERE THEY LANDED", P(C_MAP + 0.6, A1), -150, 50, 26, AMBER)
                o.tag((NAILA[0], NAILA[1], (self.nh + 30) * zs), "NAILA", P(1556.8, A1), 130, 40, 30, (150, 195, 255), sub="a small town in Bavaria")
                o.tag((143, -8926, 617.0 * zs), "THE BORDER", P(1553.0, A1), 160, -40, 28, RED)
                o.tag((0, 0, (co.h0 + 30) * zs), "THE CLEARING", P(1558.0, A1), -150, -40, 24)
                o.note("Terrain: Mapzen terrain tiles · track = straight line between launch and landing site", P(C_MAP + 0.6, A1 - 0.3, 0.4, 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehnenbilder
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.52, 0.58, 0.76), skyCol=(0.17, 0.20, 0.28), gndCol=(0.05, 0.055, 0.07), stars=1.0 if ta >= C_ROAD else 0.0)
        R.hide = 0.0
        if ta < C_LINE:                                                               # ---- was auf dem Spiel steht
            west = ramp(ta, 1473.7, 1475.0)
            R.lights = [((-2.6, -3.0, 4.2), 11.0, tuple(mix(a_, b_, west) for a_, b_ in zip((1.1, 0.7, 0.6), (1.3, 1.1, 0.8)))), ((2.6, -3.0, 4.2), 11.0, tuple(mix(a_, b_, west) for a_, b_ in zip((1.1, 0.7, 0.6), (1.3, 1.1, 0.8)))), ((0, 4.0, 3.0), 12.0, (0.3, 0.3, 0.45))]
            R.begin(cam, fog=0.012, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.5, 0.6)
            cage = P(1466.4, 1473.6, 0.6, 0.5); away = ramp(ta, 1468.8, 1472.4) * (1 - ramp(ta, 1473.4, 1474.4))
            R.draw(self.parents, glow=tuple(max(a_, b_) for a_, b_ in zip(tuple(0.35 * cage * c for c in RD), G(1476.8, C_LINE, 0.4))))
            Mk = np.eye(4); Mk[1, 3] = -3.6 * away; Mk[0, 3] = 2.5 * away
            R.draw(self.kids, Mk, glow=tuple(max(a_, b_) for a_, b_ in zip(G(1468.8, 1473.5, 0.4, RD), G(1476.8, C_LINE, 0.4))))
            R.line(self.bars, RED, 2.4, cage, 2.0)
            head("THINK ABOUT WHAT'S AT STAKE HERE", P(C_STAKE + 0.3, 1451.9), None, TEXT, 46)
            head("IF THIS IS STILL THE EAST", P(1452.0, 1473.5), "THE ALARM WENT OUT HALF AN HOUR AGO" if ta > 1453.8 else None, RED, 48)
            for i, (tt, s) in enumerate(((1456.5, "SOLDIERS ALONG THIS BORDER ARE LOOKING FOR A BALLOON"), (1459.9, "AND THAT BALLOON IS HANGING IN THE TREES RIGHT BEHIND THEM"), (1462.3, "ANY MINUTE, SOMEONE COULD COME AROUND THE CORNER"),
                                      (1466.4, "THEN IT'S PRISON FOR THE PARENTS"), (1468.8, "AND THE CHILDREN GET TAKEN AWAY"))):
                item(i, s, P(tt, 1473.5), RED if i >= 3 else TEXT)
            low("A STATE HOME, OR ANOTHER FAMILY", P(1470.6, 1473.5, 0.3, 0.3), RED, 34)
            head("IF THIS IS THE WEST", P(1473.9, C_LINE - 0.4), "THEY'RE FREE", AMBER, 48)
            for i, (tt, s) in enumerate(((1476.8, "WEST GERMANY DOESN'T SEND ANYBODY BACK TO EAST GERMANY"), (1480.5, "THEY AREN'T FOREIGNERS · THEY'RE SIMPLY GERMANS"), (1483.0, "CITIZENS FROM THE MOMENT THEY ARRIVE"))):
                item(i, s, P(tt, C_LINE - 0.4), AMBER if i == 2 else TEXT)
            o.note("Model figures – symbols, not portraits", P(C_STAKE + 0.6, C_LINE - 0.5, 0.4, 0.4))
        elif ta < C_MACH:                                                             # ---- Felder
            R.lights = []
            R.begin(cam, fog=0.0002, sky=0.5)
            R.draw(self.floor); R.draw(self.fields, emis=1.0);
            if ta < C_FIELD:
                fl = (math.sin((ta - C_LINE) * 2.6) > 0)
                R.line(self.lineN, RED, 4.0, 0.9 if fl else 0.12, 2.4, dash=14.0, depth=False); R.line(self.lineS, RED, 4.0, 0.12 if fl else 0.9, 2.4, dash=14.0, depth=False)
                R.draw(R.instances(self.mark, np.array([[XF + 330, -10, 3, 6.0, 1.0, 0.85, 0.5]], np.float32)), emis=1.6, lit=0)
                head("EVERYTHING DEPENDS ON ONE THING", P(C_LINE + 0.3, C_FIELD - 0.3), "WHICH SIDE OF A LINE THIS FIELD IS ON", TEXT, 46)
                low("AND THEY CAN'T SEE THE LINE", P(1490.0, C_FIELD - 0.3, 0.3, 0.3), RED, 38)
                o.tag((XF + 330, -10, 3), "THE TWO MEN", P(C_LINE + 0.5, C_FIELD - 0.3), 110, -60, 24, AMBER)
            else:
                R.line(self.furrow, (0.20, 0.24, 0.14), 1.2, 0.8, 0.5)
                head("SO THEY LOOK FOR CLUES", P(C_FIELD + 0.3, C_MACH - 0.4), "THE FIELDS HERE ARE SMALL" if ta > 1493.6 else None, TEXT, 46)
                q = cam.px((XF - 330, 280, 0)); a = P(1496.0, C_MACH - 0.4)
                if q: o.text((q[0], q[1] - 70), "IN THE EAST", "Inter-Bold.otf", 28, RED, a, "m", 4.0); o.text((q[0], q[1] - 34), "enormous fields · the farms belong to the state", "Inter-Medium.otf", 19, TEXT_DIM, a, "m", 0.5)
                q = cam.px((XF + 330, 280, 0)); a = P(1493.8, C_MACH - 0.4)
                if q: o.text((q[0], q[1] - 70), "HERE", "Inter-Bold.otf", 28, AMBER, a, "m", 4.0); o.text((q[0], q[1] - 34), "small fields", "Inter-Medium.otf", 19, TEXT_DIM, a, "m", 0.5)
                low("SMALL FIELDS: THAT'S A GOOD SIGN", P(1500.7, C_MACH - 0.4, 0.3, 0.4), AMBER, 36)
            o.note("Schematic field patterns (not the real fields)", P(C_LINE + 0.6, C_MACH - 0.5, 0.4, 0.4))
        elif ta < C_ROAD:                                                             # ---- Landmaschine
            R.lights = [((XM - 1.5, -4.0, 3.0), 11.0, (1.3, 1.15, 0.9))]
            R.begin(cam, fog=0.006, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
            R.draw(self.machine); R.draw(self.plate, glow=G(1506.4, 1513.6, 0.35))
            head("THEY COME TO A FARM", P(C_MACH + 0.3, 1513.8), "ON THE MACHINERY: A BRAND NAME THAT DOESN'T EXIST IN THE EAST" if ta > 1506.0 else None, TEXT, 46)
            low("ANOTHER GOOD SIGN", P(1509.9, 1513.8, 0.3, 0.3), AMBER, 38)
            head("BUT A SIGN ISN'T PROOF", P(1512.0, C_ROAD - 0.4) if ta > 1513.8 else 0.0, "AND A WRONG GUESS HERE COSTS THEM EVERYTHING", RED, 46)
            o.note("Generic model of a farm trailer with a nameplate", P(C_MACH + 0.6, C_ROAD - 0.5, 0.4, 0.4))
        else:                                                                         # ---- Strasse, Scheinwerfer, Polizeiwagen
            cx = self.carx(ta); seen = ramp(ta, 1529.4, 1531.4); run_ = ramp(ta, 1540.6, 1543.6)
            R.lights = [((cx - 7.0, 0, 1.2), 34.0, (1.8, 1.7, 1.4)), ((XR + 2, -4, 3.5), 9.0, (1.0, 0.95, 0.85))]
            R.hide = 9.0
            R.begin(cam, fog=0.006, sky=1.0)
            R.draw(self.floor); R.draw(self.road); R.line(self.mid, (0.8, 0.8, 0.75), 0.12, 0.7, 0.6, meters=True, dash=6.0)
            R.draw(self.trees)
            Mc = np.eye(4); Mc[0, 3] = cx
            R.draw(self.car, Mc, tint=(0.02, 0.02, 0.03, 0.92 * (1 - seen)), glow=G(1538.9, 1542.4, 0.25)); R.draw(self.lamps, Mc, emis=1.0, lit=0)
            if seen > 0: R.draw(self.beacon, Mc, emis=seen)
            Mm = np.eye(4); Mm[0, 3] = XR + 0.5; Mm[1, 3] = mix(-7.5, -1.2, run_)
            R.draw(self.men, Mm, glow=G(1520.9, 1526.2, 0.3))
            head("THEN, ON THE ROAD: HEADLIGHTS", P(C_ROAD + 0.3, 1529.0), "A CAR, COMING TOWARD THEM" if ta > 1520.9 else None, TEXT, 46)
            item(0, "HIDE · OR STEP OUT?", P(1523.4, 1529.0), AMBER); item(1, "IF IT'S THE WRONG CAR, IT'S OVER", P(1526.4, 1529.0), RED)
            head("IT'S A POLICE CAR", P(1531.0, 1538.6), "IN THE EAST, THE POLICE DRIVE CARS THAT ARE MADE IN THE EAST" if ta > 1533.0 else None, TEXT, 46)
            head("THIS ONE IS AN AUDI", P(1538.9, 1544.8), "THEY RUN OUT INTO THE ROAD" if ta > 1540.6 else None, AMBER, 50)
            o.text((W / 2, 880), "“ARE WE IN THE WEST?”", "InterDisplay-Bold.otf", 56, TEXT, P(1545.1, C_MAP - 0.3), "m", 2.0)
            o.text((W / 2, 960), "“OF COURSE. WHERE ELSE?”", "InterDisplay-Bold.otf", 56, AMBER, P(1548.0, C_MAP - 0.3), "m", 2.0)
            o.note("Symbolic scene: road, figures and car are generic models (not a model of the real patrol car)", P(C_ROAD + 0.6, C_MAP - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Seite())
