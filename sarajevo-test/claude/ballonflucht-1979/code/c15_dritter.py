"""Der dritte Ballon (19:11-21:00 der Aufnahme): groesser als alles zuvor, Stoff in kleinen Mengen im ganzen Land,
Guenter naeht Tag und Nacht, 25 m / 4000 m3, warten auf Nordwind (Westradio), 15. September: letzter Stich um 22 Uhr.
Die Kaufpunkte auf der Karte sind Sinnbilder (groessere Staedte der DDR); die wirklichen Laeden sind hier nicht belegt."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL
import modelle as mo
from c06_poessneck import Poessneck, PN
from c09_erster import sewing, wheel
from c10_zweiter import taff_envelope, SC

A0, A1 = 1150.8, 1260.6
C_BUY, C_SEW, C_BAL, C_WIND, C_RADIO, C_SEP, C_LAST, C_PACK = 1162.1, 1192.5, 1203.5, 1210.9, 1225.5, 1236.0, 1248.5, 1253.8
CUTS = (C_BUY, C_SEW, C_BAL, C_WIND, C_RADIO, C_SEP, C_LAST, C_PACK)
AM = (1.0, 0.62, 0.18)
XS, XB, XR, XK = 300.0, 500.0, 700.0, 900.0
TOWNS = [(12.375, 51.340), (11.97, 51.48), (13.74, 51.05), (12.92, 50.83), (11.03, 50.98), (11.59, 50.93), (12.08, 50.88), (11.63, 52.13), (13.41, 52.52), (12.13, 54.09),
         (11.41, 53.63), (14.33, 51.76), (12.49, 50.72), (12.13, 50.50), (11.33, 50.98), (10.69, 50.61), (12.24, 51.84), (13.06, 52.40), (14.55, 52.34), (13.26, 53.56),
         (13.09, 54.31), (14.99, 51.15), (11.05, 51.90), (10.79, 51.50), (10.32, 50.98), (10.70, 50.95), (11.36, 50.65), (11.33, 50.72), (12.43, 50.99), (13.36, 50.92),
         (12.80, 51.19), (11.86, 51.78), (13.29, 51.43), (14.43, 51.18), (11.44, 53.90), (13.74, 53.09), (12.55, 52.41), (11.15, 51.79), (12.33, 50.60), (13.03, 51.31)]
CHIPS = [("TAFFETA", (0.62, 0.30, 0.22)), ("UMBRELLA FABRIC", (0.20, 0.24, 0.34)), ("TENT NYLON", (0.86, 0.60, 0.16)), ("BED SHEETS", (0.82, 0.80, 0.72))]

class Dritter:
    name, out, DUR = "c15-dritter", "probe-dritter.mp4", A1 - A0

    def __init__(self):
        self.p = p = Poessneck(); self.R = R = p.R; rng = np.random.default_rng(71); w = p.w
        g = Geo(); g.quads([[(-60000, -60000, -0.01), (60000, -60000, -0.01), (60000, 60000, -0.01), (-60000, 60000, -0.01)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.01] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(0.0, (10, 20, 30, 40)) + ring(XS, (1.5, 3.0)) + ring(XB, (10, 20, 30)) + ring(XR, (0.6, 1.2, 2.4)) + ring(XK, (2.0, 4.0)))
        # Vergleich: zweiter Ballon (20 m) und der neue (25 m)
        self.env2 = R.mesh(taff_envelope()); envs, _ = mo.envelope(); self.env = [R.mesh(e) for e in envs]
        self.platform = R.mesh(mo.platform()); self.four = R.mesh(mo.people([0, 3, 4, 5])); self.all8 = R.mesh(mo.people())
        L, wins, box, self.BH = mo.building(); off = np.array([XB + 15.0, -5.0, 0.0], np.float32)
        self.b_lines = R.lines([l + off for l in L]); self.b_wins = R.lines([l + off for l in wins])
        # Naehmaschine
        self.sew = R.mesh(sewing()); self.wheel = R.mesh(wheel())
        g = Geo(); g.box((-0.012, -0.012, 0.0), (0.012, 0.012, 0.10), (0.8, 0.8, 0.82)); self.needle = R.mesh(g)
        g = Geo()
        for k in range(8):
            c = mo.PALETTE[(k * 5) % len(mo.PALETTE)]; x0 = -2.2 + 0.25 * k
            g.quads([[(x0, -0.14, 0.765), (x0 + 0.25, -0.14, 0.765), (x0 + 0.25, 0.14, 0.765), (x0, 0.14, 0.765)]], c)
        g.quads([[(-2.2, -0.14, 0.765), (-2.2, 0.14, 0.765), (-2.6, 0.2, 0.0), (-2.6, -0.2, 0.0)]], mo.PALETTE[3] * 0.85)
        for i in range(12): g.box((0.9 - 0.02 * i, -0.5 + 0.03 * i, 0.03 * i), (2.3 - 0.02 * i, 0.5 - 0.03 * i, 0.03 * i + 0.03), mo.PALETTE[(i * 7 + 2) % len(mo.PALETTE)])
        g.box((0.30, 0.0, 0.40), (0.50, 0.24, 0.62), (0.22, 0.30, 0.42))
        d = g.data(); d[:, 0] += XS; self.cloth = R.mesh(d)
        self.MS = np.eye(4); self.MS[0, 3] = XS
        # Radio
        g = Geo(); rx = XR
        g.box((rx - 0.26, -0.08, 0.0), (rx + 0.26, 0.08, 0.30), (0.34, 0.24, 0.16)); g.box((rx - 0.23, -0.083, 0.04), (rx + 0.02, -0.08, 0.26), (0.62, 0.56, 0.44))
        for k in range(7): g.box((rx - 0.22, -0.086, 0.06 + 0.028 * k), (rx + 0.01, -0.083, 0.068 + 0.028 * k), (0.25, 0.20, 0.14))
        g.box((rx + 0.05, -0.083, 0.17), (rx + 0.23, -0.08, 0.25), (1.0, 0.80, 0.45), 1.6); g.box((rx + 0.13, -0.086, 0.17), (rx + 0.135, -0.083, 0.25), (0.8, 0.1, 0.08), 1.0)
        for kx in (0.09, 0.19): g.revolve([(0.0, 0.0), (0.028, 0.0), (0.028, 0.02), (0.0, 0.02)], 12, (0.15, 0.13, 0.12), center=(rx + kx, -0.08, 0.09), smooth=False)
        self.radio = R.mesh(g)
        self.aerial = R.lines([np.array([[rx + 0.22, 0.0, 0.30], [rx + 0.42, 0.0, 0.95]], np.float32)])
        self.waves = [R.lines([np.array([[rx + 0.42 + r * math.cos(a), 0.0, 0.95 + r * math.sin(a)] for a in np.linspace(-0.9, 2.2, 40)], np.float32)]) for r in (0.25, 0.5, 0.75, 1.0)]
        # Ballon als Paket
        g = Geo()
        for i in range(9):
            for j in range(3):
                c = mo.PALETTE[(i * 3 + j * 5) % len(mo.PALETTE)] * rng.uniform(0.85, 1.05)
                g.box((XK - 0.9 + 0.02 * i, -0.6 + 0.4 * j, 0.09 * i), (XK + 0.9 - 0.02 * i, -0.6 + 0.4 * j + 0.4, 0.09 * i + 0.09), c)
        for y in (-0.25, 0.25): g.box((XK - 0.93, y - 0.02, 0.0), (XK + 0.93, y + 0.02, 0.83), (0.75, 0.72, 0.62))
        self.pack = R.mesh(g)
        # Karten: Kaufpunkte, Wind
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((200, 7), np.float32))
        pts = []
        for lon, lat in TOWNS:
            x, y, _ = LL(lon, lat)
            for k in range(1 if rng.uniform() < 0.45 else 2 if rng.uniform() < 0.7 else 3): pts.append((x + rng.normal(0, 5000) * (k > 0), y + rng.normal(0, 5000) * (k > 0)))
        order = rng.permutation(len(pts)); self.buy = np.array(pts)[order]; self.nb = len(pts); print("Kaufpunkte:", self.nb, flush=True)
        self.bcol = np.array([CHIPS[i % 4][1] for i in range(self.nb)]) * 1.1 + 0.15
        px, py = PN[0], PN[1]; by = float(p.bp[1]); self.wn, self.ws = [], []
        for dx in (-12000, -9000, -6000, -3000, 0, 3000, 6000, 9000, 12000):
            ys = np.linspace(py + 5000, by - 7000, 120); xs = np.full(120, px + dx); P3 = np.stack([xs, ys, w.height(xs, ys) + 900.0], 1)
            self.wn.append(R.lines(P3)); self.ws.append(R.lines(P3[::-1].copy()))
        self.L_border = R.lines(w.border())

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.p.hp
        K = [(A0, (-2, 0, 13, 70, -20, 5)), (1157.8, (2, 0, 13.5, 64, -2, 4)), (C_BUY, (4, 0, 13.5, 62, 8, 4)),
             (C_BUY, (40e3, 200e3, 0, 800e3, 0, 84)), (C_SEW, (50e3, 195e3, 0, 720e3, 5, 78)),
             (C_SEW, (XS + 0.2, 0, 0.8, 4.8, -110, 16)), (1197.0, (XS + 0.2, 0.1, 0.8, 3.6, -140, 12)), (C_BAL, (XS + 0.1, 0, 0.85, 4.4, -170, 16)),
             (C_BAL, (XB + 5, 0, 13.5, 84, -30, 3)), (C_WIND, (XB + 5, 0, 14.5, 78, -4, 4)),
             (C_WIND, (px, py - 9000, hp, 46000, 184, 44)), (C_RADIO, (px, py - 11000, hp, 44000, 178, 40)),
             (C_RADIO, (XR + 0.1, 0, 0.3, 2.6, -24, 12)), (C_SEP, (XR + 0.15, 0, 0.4, 2.2, 10, 10)),
             (C_SEP, (px, py - 10000, hp, 46000, 180, 44)), (C_LAST, (px, py - 12000, hp, 43000, 186, 40)),
             (C_LAST, (XS + 0.1, 0, 0.85, 3.4, -150, 12)), (C_PACK, (XS - 0.1, 0, 0.9, 2.8, -130, 10)),
             (C_PACK, (XK, 0, 0.5, 6.4, -30, 16)), (A1, (XK, 0, 0.5, 5.0, 6, 14))]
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
        if C_BUY <= ta < C_SEW:                                                       # ---- Karte: viele kleine Kaeufe
            R.env.update(stars=0.0); R.hide = 0.0; R.lights = []
            R.begin(cam, zs=0.001, z0=0.0, sky=0.0)
            R.ctx.disable(moderngl.DEPTH_TEST)
            for m, c in ((p.c_rest, (0.085, 0.115, 0.17)), (p.c_west, (0.10, 0.16, 0.24)), (p.c_east, (0.34, 0.20, 0.19)), (p.c_berlin, (0.10, 0.16, 0.24))):
                R.draw(m, lit=0, tint=(*c, 1), zs=1)
            R.line(p.inner, RED, 2.6, 0.9, 1.6, depth=False)
            n = int(self.nb * ramp(ta, 1166.0, 1187.0) ** 1.0)
            if n > 0:
                age = (ta - 1166.0) - np.arange(n) * (21.0 / self.nb); pop = 1.0 + 0.8 * np.clip(1 - age / 0.8, 0, 1)
                D = np.concatenate([self.buy[:n], np.full((n, 1), 800.0), (3400.0 * pop)[:, None], self.bcol[:n]], 1).astype(np.float32)
                R.draw(R.instances(self.mark, D), emis=0.7, lit=0, zs=1.0)
            R.ctx.enable(moderngl.DEPTH_TEST)
            head("A COUNTRY THAT IS LOOKING FOR PEOPLE WHO BUY A LOT OF FABRIC", P(C_BUY + 0.4, 1183.7), "SO THEY NEVER BUY A LOT" if ta > 1167.6 else None, TEXT, 40)
            item(0, "A FEW METRES HERE, A FEW METRES THERE", P(1169.8, 1183.7)); item(1, "SHOP TO SHOP · TOWN TO TOWN · ALL OVER THE COUNTRY", P(1172.8, 1183.7))
            for i, ((s, c), tt) in enumerate(zip(CHIPS, (1175.6, 1177.8, 1179.8, 1180.9))):
                a = P(tt, 1183.7); y = 330 + 46 * i
                if a > 0: o.plate((X + 2, y, X + 30, y + 28), a, tuple(int(255 * v) for v in c), (200, 200, 200), 4); o.text((X + 46, y - 3), s, "Inter-Bold.otf", 25, TEXT, a, "l", 3.0)
            o.text((X + 2, 330 + 46 * 4), "ANY COLOUR THAT'S ON THE SHELF", "Inter-SemiBold.otf", 21, TEXT_DIM, P(1182.0, 1183.7), "l", 3.0)
            head("EVERY DOT IS ONE PURCHASE", P(1183.9, C_SEW - 0.4), "EACH ONE SMALL ENOUGH THAT NO SHOP ASSISTANT WILL REMEMBER IT" if ta > 1187.7 else None, AMBER, 46)
            q = cam.px((PN[0], PN[1], 0)); a = P(C_BUY + 0.6, C_SEW - 0.4)
            if q: o.dot(q, 5, TEXT, a); o.text((q[0] - 16, q[1] - 12), "PÖSSNECK", "Inter-Bold.otf", 20, TEXT, a, "r", 2.0)
            o.note("Dots are symbolic (larger East German towns) – the actual shops are not documented here · borders: Natural Earth (today's states)", P(C_BUY + 0.6, C_SEW - 0.5, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        if C_WIND <= ta < C_RADIO or C_SEP <= ta < C_LAST:                            # ---- Karte: der Wind
            zs = 1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (p.t_wide, p.t_mid, p.t_near): R.draw(m)
            R.draw(p.houses, glow=tuple(0.3 * c for c in (1.0, 0.78, 0.46)))
            R.line(self.L_border, RED, 3.4, 1.0, 2.4, depth=False)
            first = ta < C_RADIO
            good = P(1216.9, 1222.9, 0.4, 0.4) if first else P(1239.8, C_LAST, 0.5, 0.4); bad = P(1223.0, C_RADIO, 0.3, 0.3) if first else 0.0
            for i in range(9):
                u = ((ta * 0.22 + i * 0.37) % 1.0) * 1.3
                if good > 0: R.line(self.wn[i], AMBER, 4.5, good, 2.6, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
                if bad > 0: R.line(self.ws[i], RED, 4.5, bad, 2.6, to=min(u, 1.0), frm=max(u - 0.3, 0.0), depth=False)
            pz = lambda P3, up=40.0: (P3[0], P3[1], (P3[2] + up) * zs)
            o.tag(pz((PN[0], PN[1], p.hp)), "PÖSSNECK", P((C_WIND if first else C_SEP) + 0.6, (C_RADIO if first else C_LAST) - 0.4), -170, -30, 28)
            o.tag(pz(p.bp), "THE BORDER", P((C_WIND if first else C_SEP) + 0.6, (C_RADIO if first else C_LAST) - 0.4), 190, 50, 28, RED)
            if first:
                head("ONE THING IS STILL MISSING", P(C_WIND + 0.4, 1216.7), "THEY CAN'T BUY IT · AND THEY CAN'T SEW IT" if ta > 1213.4 else None, TEXT, 46)
                head("THE WIND", P(1216.9, C_RADIO - 0.4), "IT HAS TO BLOW FROM THE NORTH", AMBER, 56)
                low("OTHERWISE IT CARRIES THEM DEEPER INTO THE COUNTRY", P(1220.6, C_RADIO - 0.4, 0.3, 0.4), RED, 32)
            else:
                head("15 SEPTEMBER 1979", P(C_SEP + 0.4, C_LAST - 0.4), "A THUNDERSTORM PASSES THROUGH" if ta < 1239.8 else "THE FORECAST FROM THE WEST: STEADY WIND FROM THE NORTH", TEXT, 48)
                low("JUST ONE PROBLEM: THE BALLOON ISN'T FINISHED", P(1242.9, C_LAST - 0.4, 0.3, 0.4), RED, 34)
                a = P(C_SEP + 0.5, C_LAST - 0.4, 0.4, 0.4); cx, cy, cw, ch = W - 96 - 7 * 62, 96, 62, 50
                o.plate((cx - 18, cy - 54, cx + 7 * cw + 6, cy + 5 * ch + 22), a * 0.9); o.text((cx, cy - 40), "SEPTEMBER 1979", "Inter-Bold.otf", 22, TEXT, a, "l", 4.0)
                for i, wd in enumerate("MTWTFSS"): o.text((cx + i * cw + cw / 2 - 8, cy), wd, "Inter-SemiBold.otf", 15, TEXT_DIM, a, "m", 0.0)
                for day in range(1, 31):
                    col = (day + 4) % 7; row = (day + 4) // 7
                    o.text((cx + col * cw + cw / 2 - 8, cy + 30 + row * ch), str(day), "Inter-Bold.otf" if day == 15 else "Inter-Medium.otf", 22, AMBER if day == 15 else TEXT if day < 15 else TEXT_DIM, a * (1.0 if day <= 15 else 0.55), "m", 0.0)
            o.note("Terrain: Mapzen terrain tiles · wind arrows are schematic", P((C_WIND if first else C_SEP) + 0.6, (C_RADIO if first else C_LAST) - 0.5, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehnenbilder
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.55, 0.62, 0.80), skyCol=(0.18, 0.21, 0.30), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        R.hide = 0.0
        sewing_ = C_SEW <= ta < C_BAL or C_LAST <= ta < C_PACK
        if ta < C_BUY: R.lights = [((0, -30, 30), 110.0, (1.0, 0.92, 0.78))]
        elif sewing_: R.lights = [((XS + 0.3, -0.9, 1.7), 5.5, (1.5, 1.15, 0.75))]
        elif ta < C_WIND: R.lights = [((XB, -30, 30), 110.0, (1.0, 0.92, 0.78))]
        elif ta < C_SEP: R.lights = [((XR - 0.5, -1.2, 1.2), 4.0, (1.4, 1.15, 0.8))]
        else: R.lights = [((XK - 1.5, -2.5, 3.0), 9.0, (1.4, 1.2, 0.9))]
        R.begin(cam, fog=0.004 if d < 20 else 0.0022, sky=0.5)
        R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.45, 0.6)
        if ta < C_BUY:                                                                # ---- vier passen, acht muessen passen
            M = np.diag([SC, SC, SC, 1.0]); M[0, 3] = -16.0; M[2, 3] = mo.MOUTH_Z * (1 - SC)
            R.draw(self.env2, M, emis=0.5); Mp = np.eye(4); Mp[0, 3] = -16.0; R.draw(self.platform, Mp); R.draw(self.four, Mp)
            gh = ramp(ta, 1153.9, 1156.0); Mn = np.eye(4); Mn[0, 3] = 14.0
            R.draw(self.platform, Mn); R.draw(self.all8, Mn, glow=G(A0 + 0.5, 1153.8, 0.5))
            if gh > 0:
                for e in self.env: R.draw(e, Mn, alpha=0.36 * gh, emis=0.7, depth_write=False)
            head("THIS TIME ALL EIGHT HAVE TO FIT", P(A0 + 0.5, C_BUY - 0.4), "THE NEW BALLOON HAS TO BE BIGGER THAN ANYTHING THEY'VE BUILT BEFORE" if ta > 1153.9 else None, TEXT, 46)
            o.text((W / 2, 975), "1,250 M² OF FABRIC", "InterDisplay-Bold.otf", 56, AMBER, P(1157.9, C_BUY - 0.4), "m", 2.0)
            q = cam.px((-16.0, 0, -1.0)); a = P(A0 + 0.8, C_BUY - 0.4)
            if q: o.text((q[0], q[1] + 14), "THE BALLOON FOR FOUR", "Inter-Bold.otf", 20, TEXT_DIM, a, "m", 2.5)
            q = cam.px((14.0, 0, -1.0))
            if q: o.text((q[0], q[1] + 14), "THE ONE THEY NEED NOW", "Inter-Bold.otf", 20, AMBER, P(1154.2, C_BUY - 0.4), "m", 2.5)
            o.note("Model sizes: 20 m and 25 m envelope height · shapes and colours assumed", P(A0 + 0.6, C_BUY - 0.5, 0.4, 0.4))
        elif sewing_:                                                                 # ---- Naehmaschine
            R.draw(self.sew, self.MS); R.draw(self.cloth)
            Mw = np.eye(4); a = ta * 22.0; Mw[1, 1], Mw[1, 2], Mw[2, 1], Mw[2, 2] = math.cos(a), -math.sin(a), math.sin(a), math.cos(a); Mw[:3, 3] = (XS + 0.40, 0.0, 0.93)
            R.draw(self.wheel, Mw)
            Mn = np.eye(4); Mn[:3, 3] = (XS - 0.25, 0.0, 0.775 + 0.035 * (1 + math.sin(ta * 60.0))); R.draw(self.needle, Mn)
            if ta < C_BAL:
                head("GÜNTER CALLS IN SICK AT WORK", P(C_SEW + 0.4, C_BAL - 0.4), "OFFICIALLY IT'S HIS STOMACH" if ta > 1194.8 else None, TEXT, 46)
                item(0, "IN REALITY: AT THE SEWING MACHINE, DAY AND NIGHT", P(1196.8, C_BAL - 0.4))
                o.text((W / 2, 930), "MORE THAN 6 KM OF THREAD", "InterDisplay-Bold.otf", 50, AMBER, P(1200.9, C_BAL - 0.4), "m", 2.0)
            else:
                head("GÜNTER SEWS THE LAST STRIPS", P(C_LAST + 0.3, C_PACK - 0.4), "10 AT NIGHT: THE FINAL STITCH" if ta > 1251.0 else None, TEXT, 46)
            o.note("Sewing machine and motor: generic models · colours assumed", P((C_SEW if ta < C_BAL else C_LAST) + 0.6, (C_BAL if ta < C_BAL else C_PACK) - 0.5, 0.4, 0.4))
        elif ta < C_WIND:                                                             # ---- Flickenballon
            Mn = np.eye(4); Mn[0, 3] = XB
            for e in self.env: R.draw(e, Mn, emis=0.75)
            R.draw(self.platform, Mn); R.draw(self.all8, Mn)
            gb = P(1206.6, C_WIND - 0.3, 0.6, 0.4)
            R.line(self.b_lines, (0.55, 0.72, 1.0), 2.4, gb, 1.8); R.line(self.b_wins, (0.55, 0.72, 1.0), 1.4, 0.7 * gb, 1.2)
            head("WHAT COMES OUT IS A PATCHWORK", P(C_BAL + 0.4, C_WIND - 0.4), "IN EVERY COLOUR", TEXT, 48)
            o.text((W / 2, 930), "25 M TALL · 4,000 M³", "InterDisplay-Bold.otf", 56, AMBER, P(1206.8, C_WIND - 0.4), "m", 2.0)
            o.tag((XB + 22.0, 0.0, self.BH), "8-storey building", gb, 80, -40, 20, TEXT_DIM)
            o.note("Envelope: colours and arrangement of the panels assumed", P(C_BAL + 0.6, C_WIND - 0.5, 0.4, 0.4))
        elif ta < C_SEP:                                                              # ---- Westradio
            R.draw(self.radio, glow=G(C_RADIO + 0.5, 1229.2, 0.25)); R.line(self.aerial, (0.8, 0.8, 0.82), 2.0, 1.0, 0.8)
            for i, wv in enumerate(self.waves):
                u = ((ta * 0.7 - i * 0.25) % 1.0); R.line(wv, AMBER, 2.0, 0.8 * math.sin(math.pi * u) * P(C_RADIO + 0.6, C_SEP - 0.4), 1.6, depth=False)
            head("THEY SECRETLY LISTEN TO WEST GERMAN RADIO", P(C_RADIO + 0.4, C_SEP - 0.4), "THERE'S A WEATHER REPORT THERE FOR GLIDER PILOTS" if ta > 1229.3 else None, TEXT, 44)
            item(0, "AND THEY WAIT", P(1232.0, C_SEP - 0.4), AMBER); item(1, "WHILE THE STASI KEEP CHECKING PRESCRIPTIONS", P(1233.3, C_SEP - 0.4), RED)
            o.note("Radio: generic model", P(C_RADIO + 0.6, C_SEP - 0.5, 0.4, 0.4))
        else:                                                                         # ---- das Paket
            R.draw(self.pack, glow=G(1255.8, 1258.2, 0.2))
            head("THERE'S NO TIME FOR A TEST", P(C_PACK + 0.3, A1), "THIS BALLOON HAS NEVER BEEN INFLATED" if ta > 1255.8 else None, TEXT, 46)
            low("NOBODY KNOWS IF IT'LL HOLD", P(1258.3, A1, 0.3, 0.3), RED, 36)
            o.note("Symbolic: the folded envelope as a bundle", P(C_PACK + 0.6, A1 - 0.3, 0.4, 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Dritter())
