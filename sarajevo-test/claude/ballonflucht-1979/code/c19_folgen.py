"""Die Folgen (26:09-28:08 der Aufnahme): Verhaftungen, neue Regeln, Zutraeger im Westen; die Toten an den Grenzen;
politische Haeftlinge; 1989; Schlusswort. Buehnenbilder und Lichtpunkte sind Sinnbilder.
Zahlen wie im Text: mind. 327 (innerdeutsche Grenze; Studie Forschungsverbund SED-Staat, FU Berlin 2017),
mind. 140 (Berliner Mauer; ZZF Potsdam / Stiftung Berliner Mauer), ueber 200 (Ostsee, Grenzen anderer Ostblockstaaten)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import LL, ZIEL
import modelle as mo
from c00_cold_open import ColdOpen
from c09_erster import sewing
from c10_zweiter import fig

A0, A1 = 1569.0, 1687.7
C_RULE, C_INF, C_NUM, C_89, C_END = 1582.3, 1600.9, 1611.0, 1647.0, 1672.2
CUTS = (C_RULE, C_INF, C_NUM, C_89, C_END)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
NAILA = LL(11.7077, 50.3299)
XB, XD, XE = 400.0, 800.0, 1600.0
S = -math.pi / 2

def grid(n, cols, cx, cy, sp):
    i = np.arange(n); rows = math.ceil(n / cols)
    return np.stack([cx + (i % cols - (cols - 1) / 2) * sp, cy - (i // cols - (rows - 1) / 2) * sp], 1)

class Folgen:
    name, out, DUR = "c19-folgen", "probe-folgen.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; w = co.w; rng = np.random.default_rng(19)
        zx, zy, _ = LL(*ZIEL); self.Z = np.array([zx, zy]); self.zh = float(w.height(zx, zy)[0]); self.nh = float(w.height(NAILA[0], NAILA[1])[0])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 8, 5), np.zeros((8, 7), np.float32)); self.many = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 6, 4), np.zeros((7000, 7), np.float32))
        g = Geo(); g.quads([[(-60000, -60000, -0.01), (60000, -60000, -0.01), (60000, 60000, -0.01), (-60000, 60000, -0.01)]], (0.11, 0.13, 0.17)); self.floor = R.mesh(g)
        ring = lambda cx, rs: [np.array([[cx + r * math.cos(a), r * math.sin(a), 0.01] for a in np.linspace(0, 2 * math.pi, 129)], np.float32) for r in rs]
        self.rings = R.lines(ring(0.0, (2.5, 5.0, 7.5)) + ring(XB, (4.0, 8.0)))
        # Verhaftungen
        g = Geo(); fig(g, 1, -2.2, 0.0, S); self.brother = R.mesh(g)
        g = Geo(); fig(g, 3, 1.4, 0.0, S); fig(g, 0, 2.5, 0.0, S); self.sister = R.mesh(g)
        def cage(x0, x1):
            b = []
            for x in np.arange(x0, x1 + 0.01, 0.4): b += [np.array([[x, -0.6, 0], [x, -0.6, 2.3]], np.float32), np.array([[x, 0.7, 0], [x, 0.7, 2.3]], np.float32)]
            for y in np.arange(-0.6, 0.71, 0.43): b += [np.array([[x0, y, 0], [x0, y, 2.3]], np.float32), np.array([[x1, y, 0], [x1, y, 2.3]], np.float32)]
            b += [np.array([[x0, -0.6, z], [x1, -0.6, z], [x1, 0.7, z], [x0, 0.7, z], [x0, -0.6, z]], np.float32) for z in (0.02, 2.3)]
            return R.lines(b)
        self.cage1 = cage(-3.0, -1.4); self.cage2 = cage(0.6, 3.3)
        # neue Regeln
        st = (0.55, 0.20, 0.16)
        g = Geo().revolve([(0.0, 0.0), (0.16, 0.0), (0.16, 1.0), (0.06, 1.15), (0.06, 1.27), (0.0, 1.27)], 20, st, center=(XB - 4.6, 0, 0))
        g.revolve([(0.0, 0.0), (0.16, 0.0), (0.16, 1.0), (0.06, 1.15), (0.06, 1.27), (0.0, 1.27)], 20, st, center=(XB - 4.0, 0.3, 0)); self.bottles = R.mesh(g)
        g = Geo(); g.box((XB - 0.9, -0.2, 0.0), (XB + 0.9, 0.2, 0.4), (0.62, 0.50, 0.30)); g.quads([[(XB - 0.9, -0.2, 0.02), (XB + 0.9, -0.2, 0.02), (XB + 0.9, -2.2, 0.02), (XB - 0.9, -2.2, 0.02)]], (0.70, 0.56, 0.34)); self.roll = R.mesh(g)
        g = Geo(); g.quads([[(XB + 3.0, -0.5, 0.02), (XB + 8.5, -0.5, 0.02), (XB + 8.5, 0.5, 0.02), (XB + 3.0, 0.5, 0.02)]], (0.26, 0.27, 0.30))
        px = XB + 4.6; g.box((px - 0.7, -0.07, 0.25), (px + 0.7, 0.07, 0.45), (0.8, 0.8, 0.78)); g.box((px - 0.05, -0.9, 0.42), (px + 0.3, 0.9, 0.46), (0.8, 0.8, 0.78)); g.box((px - 0.7, -0.3, 0.42), (px - 0.5, 0.3, 0.45), (0.8, 0.8, 0.78)); g.box((px - 0.7, -0.02, 0.45), (px - 0.5, 0.02, 0.75), (0.8, 0.8, 0.78))
        self.field = R.mesh(g)
        self.cross = R.lines([np.array([[XB + 3.0, -1.2, 0.9], [XB + 8.5, 1.2, 0.9]], np.float32), np.array([[XB + 3.0, 1.2, 0.9], [XB + 8.5, -1.2, 0.9]], np.float32)])
        d = sewing(); d = d.data() if hasattr(d, "data") else np.array(d); d = d.copy(); d[:, 0] += XB; d[:, 1] -= 4.0; self.sew = R.mesh(d)
        # die Toten
        self.g1 = grid(327, 33, XD - 15.0, 0.0, 0.5); self.g2 = grid(140, 14, XD + 1.5, 0.0, 0.5); self.g3 = grid(200, 20, XD + 14.0, 0.0, 0.5)
        self.pris = grid(2000, 100, XD, 0.0, 0.42)
        # 1989
        n = 7000; self.cx = rng.uniform(XE - 70, XE + 26, n); self.cy = rng.uniform(-30, 30, n); self.cv = rng.uniform(5, 13, n); self.cp = rng.uniform(0, 6.28, n)
        self.order = rng.permutation(n)
        self.wall = R.lines([np.array([[XE + 30, -60, 0.4], [XE + 30, 60, 0.4]], np.float32)])

    def cam(self, ta):
        zx, zy = self.Z; h0 = self.co.h0
        K = [(A0, (0, -0.3, 1.1, 13, 12, 10)), (1575.6, (-0.5, -0.3, 1.1, 11, 0, 8)), (C_RULE, (0.6, -0.3, 1.1, 11.5, -12, 9)),
             (C_RULE, (XB - 4.3, 0, 0.6, 6.5, 20, 12)), (1587.4, (XB - 4.0, 0, 0.6, 6.0, 8, 12)), (1587.9, (XB, -0.8, 0.3, 7.5, 0, 26)), (1590.4, (XB, -0.8, 0.3, 7.0, -8, 24)), (1590.9, (XB + 5.6, 0, 0.3, 9.5, -14, 24)),
             (1593.8, (XB + 5.4, 0, 0.3, 9.0, -22, 22)), (1595.0, (XB + 1.0, -1.0, 0.5, 24, -10, 30)), (1597.6, (XB, -3.0, 0.6, 12, -4, 20)), (C_INF, (XB, -4.0, 0.7, 4.6, 14, 12)),
             (C_INF, (zx * 0.7, zy * 0.50, 600, 30000, 0, 46)), (C_NUM, (zx * 0.8, zy * 0.58, 600, 25000, 6, 44)),
             (C_NUM, (XD - 15, 0, 0, 30, 8, 40)), (1621.4, (XD - 14, 0, 0, 27, 0, 42)), (1622.0, (XD - 5, 0, 0, 40, 0, 46)), (1627.0, (XD, 0, 0, 46, -4, 46)), (1637.0, (XD, 0, 0, 44, 4, 42)), (1637.6, (XD, 0, 0, 58, 0, 50)), (C_89, (XD, 0, 0, 52, -8, 46)),
             (C_89, (XE - 20, 0, 0, 120, 20, 30)), (1660.4, (XE - 10, 0, 0, 105, 6, 34)), (C_END, (XE + 30, 0, 0, 140, -6, 38)),
             (C_END, (0, 0, h0 + 13, 62, 30, 6)), (A1, (0, 0, h0 + 14, 74, 78, 9))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, co = self.R, self.co; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92; zx, zy = self.Z
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        def over(p, s, a, col, sub=None, dy=-70):
            q = cam.px(p)
            if q:
                o.text((q[0], q[1] + dy), s, "InterDisplay-Bold.otf", 32, col, a, "m", 2.0)
                if sub: o.text((q[0], q[1] + dy + 38), sub, "Inter-Medium.otf", 19, TEXT_DIM, a, "m", 0.5)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 1.6, A1 - 0.1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b_, fi=0.3, fo=0.5: pulse(ta, a, b_, fi, fo)
        G = lambda a, b_, k=0.5, col=AM: tuple(c * k * pulse(ta, a, b_, 0.3, 0.8) for c in col)
        dots = lambda xy, n, col, sz, z=0.25, em=1.5: R.draw(R.instances(self.many, np.concatenate([xy[:n], np.full((n, 1), z), np.full((n, 1), sz), np.tile(col, (n, 1))], 1).astype(np.float32)), emis=em, lit=0) if n > 0 else None
        if C_INF <= ta < C_NUM:                                                       # ---- Karte: Zutraeger im Westen
            zs = 2.0; R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0)
            for m in (co.t_wide, co.t_far, co.t_mid, co.t_near): R.draw(m)
            R.draw(co.houses); R.line(co.border, RED, 3.6, 1.0, 2.4, depth=False)
            D = []
            for k, (sx, sy, t0) in enumerate(((-9000, 6000, 1603.4), (2000, 9000, 1603.9), (9000, 3000, 1604.4))):
                u = ease(ramp(ta, t0, t0 + 3.4)); ex, ey = NAILA[0] + (k - 1) * 1300, NAILA[1] + 900 + 500 * (k % 2)
                D.append([mix(sx, ex, u), mix(sy, ey, u), 900 * zs, d / 150.0, *RD])
            if ta > 1603.3: R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.6, lit=0, zs=1.0)
            R.draw(R.instances(self.mark, np.array([[NAILA[0], NAILA[1], (self.nh + 30) * zs, d / 130.0, 0.6, 0.78, 1.0]], np.float32)), emis=1.4, lit=0, zs=1.0)
            head("AND THE STASI DON'T LET GO", P(C_INF + 0.4, C_NUM - 0.4), "INFORMERS ARE SENT ACROSS THE BORDER · TO WATCH BOTH FAMILIES IN THE WEST" if ta > 1603.4 else None, RED, 48)
            low("THE STRELZYKS EVENTUALLY MOVE ON TO SWITZERLAND", P(1607.9, C_NUM - 0.4, 0.3, 0.4), TEXT, 32, 985)
            o.tag((NAILA[0], NAILA[1], (self.nh + 30) * zs), "NAILA", P(C_INF + 0.5, C_NUM - 0.4), 130, 50, 30, (150, 195, 255))
            o.tag((143, -8926, 617.0 * zs), "THE BORDER", P(C_INF + 0.5, C_NUM - 0.4), -170, -30, 28, RED)
            o.note("Symbolic: number, routes and destinations of the informers are not shown as they were", P(C_INF + 0.6, C_NUM - 0.5, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        if ta >= C_END:                                                               # ---- Schluss: die Lichtung
            h0 = co.h0; R.hide = 0.0
            R.lights = [((0, 0, h0 + 4.5), 120.0, (1.6, 0.9, 0.36))]
            R.begin(cam, zs=1.0, z0=0.0)
            for m in (co.t_wide, co.t_far, co.t_mid, co.t_near): R.draw(m)
            R.draw(co.trees)
            M = np.eye(4); M[2, 3] = h0
            for e in co.env: R.draw(e, M, emis=0.5)
            R.draw(co.platform, M)
            head("DECADES LATER, GÜNTER WETZEL IS ASKED: WOULD HE DO IT AGAIN?", P(C_END + 0.4, A1 - 1.2), None, TEXT, 40)
            low("HE'S GLAD THEY MADE THAT CHOICE", P(1676.8, A1 - 1.2), AMBER, 30, 840); low("BUT KNOWING WHAT HE KNOWS TODAY, HE WOULDN'T", P(1679.6, A1 - 1.2), TEXT, 30, 884)
            low("IT WAS FAR TOO DANGEROUS", P(1682.6, A1 - 1.2), RED, 30, 928); low("HE JUST DIDN'T SEE IT BACK THEN", P(1685.4, A1 - 1.2), TEXT, 30, 972)
            o.note("Paraphrased from the narration, not a verbatim quote · balloon model at the launch clearing", P(C_END + 0.6, A1 - 1.4, 0.4, 0.4))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # ---------------------------------------------------------------- Buehnenbilder
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=(0.52, 0.58, 0.76), skyCol=(0.17, 0.20, 0.28), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        R.hide = 0.0
        if ta < C_RULE:
            R.lights = [((-2.6, -3.0, 4.2), 11.0, (1.1, 0.8, 0.7)), ((2.6, -3.0, 4.2), 11.0, (1.1, 0.8, 0.7)), ((0, 4.0, 3.0), 12.0, (0.3, 0.3, 0.45))]
            R.begin(cam, fog=0.012, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.5, 0.6)
            c1 = ramp(ta, 1573.6, 1574.6); c2 = ramp(ta, 1577.1, 1578.1)
            R.draw(self.brother, glow=tuple(0.35 * c1 * c for c in RD)); R.draw(self.sister, glow=tuple(0.35 * c2 * c for c in RD))
            R.line(self.cage1, RED, 2.4, c1, 2.0); R.line(self.cage2, RED, 2.4, c2, 2.0)
            head("EAST GERMANY REACTS WITHIN HOURS", P(A0 + 0.4, C_RULE - 0.4), None, RED, 48)
            over((-2.6, 0, 2.5), "PETER'S BROTHER", P(1573.6, C_RULE - 0.4), TEXT, "arrested three hours after the landing")
            over((2.3, 0, 2.5), "HIS SISTER AND HER HUSBAND", P(1575.7, C_RULE - 0.4), TEXT, "sentenced to 2½ years in prison" if ta > 1577.1 else None)
            low("THEY KNEW NOTHING ABOUT IT", P(1580.1, C_RULE - 0.4, 0.3, 0.3), AMBER, 38)
            o.note("Model figures – symbols, not portraits", P(A0 + 0.6, C_RULE - 0.5, 0.4, 0.4))
        elif ta < C_INF:
            R.lights = [((XB - 4.3, -3.0, 3.0), 9.0, (1.2, 1.05, 0.85)), ((XB, -4.5, 3.2), 9.0, (1.2, 1.05, 0.85)), ((XB + 5.6, -3.5, 3.5), 10.0, (1.2, 1.05, 0.85))]
            R.begin(cam, fog=0.008, sky=0.5)
            R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.4, 0.6)
            R.draw(self.bottles, glow=G(1585.2, 1587.5, 0.4)); R.draw(self.roll, glow=G(1587.6, 1590.5, 0.35)); R.draw(self.field, glow=G(1590.8, 1592.0, 0.3))
            R.line(self.cross, RED, 4.0, ramp(ta, 1592.0, 1592.8), 2.2, depth=False)
            if ta > 1597.2: R.draw(self.sew, glow=G(1597.6, C_INF, 0.3))
            head("THEN THE STATE CHANGES ITS RULES", P(C_RULE + 0.3, 1593.8), None, TEXT, 46)
            item(0, "GAS BOTTLES HAVE TO BE REGISTERED", P(1585.2, 1593.8)); item(1, "ANYONE WHO BUYS A LOT OF FABRIC GETS CHECKED", P(1587.5, 1593.8)); item(2, "SMALL AIRFIELDS NEAR THE BORDER ARE SHUT DOWN", P(1590.6, 1593.8))
            head("A WHOLE COUNTRY LOCKS ITSELF A LITTLE TIGHTER", P(1594.0, C_INF - 0.4), "BECAUSE OF TWO FAMILIES AND A SEWING MACHINE" if ta > 1597.5 else None, AMBER, 44)
            o.note("Generic models (gas bottles, roll of fabric, airstrip, sewing machine)", P(C_RULE + 0.6, C_INF - 0.5, 0.4, 0.4))
        elif ta < C_89:
            R.lights = []
            R.begin(cam, fog=0.002, sky=0.5)
            R.draw(self.floor)
            pr = ta >= 1637.3; dim = 1.0
            if not pr:
                n1 = int(327 * ramp(ta, 1615.7, 1620.2)); n2 = int(140 * ramp(ta, 1621.6, 1623.4)); n3 = int(200 * ramp(ta, 1623.6, 1627.0))
                dots(self.g1, n1, AM, 0.11); dots(self.g2, n2, AM, 0.11); dots(self.g3, n3, AM, 0.11)
                head("THESE EIGHT MADE IT", P(C_NUM + 0.3, 1631.2), "MOST PEOPLE WHO TRIED DIDN'T" if ta > 1612.8 else None, TEXT, 48)
                over((XD - 15, 3.4, 0), "AT LEAST 327", P(1616.6, 1637.0), AMBER, "die along the inner German border")
                over((XD + 1.5, 3.4, 0), "AT LEAST 140", P(1621.6, 1637.0), AMBER, "at the Berlin Wall")
                over((XD + 14, 3.4, 0), "MORE THAN 200", P(1623.6, 1637.0), AMBER, "in the Baltic Sea or at other Eastern borders")
                head("THE YOUNGEST VICTIM IS SIX MONTHS OLD", P(1631.4, 1637.0), "THE OLDEST IS 81" if ta > 1634.4 else None, TEXT, 46)
                o.note("One light = one person · figures as narrated (at least 327: FU Berlin study 2017; at least 140: ZZF Potsdam / Berlin Wall Foundation)", P(C_NUM + 0.6, 1637.0, 0.4, 0.3))
            else:
                dots(self.pris, int(2000 * ramp(ta, 1637.4, 1642.0)), (1.0, 0.35, 0.25), 0.10)
                head("AROUND 200,000 PEOPLE GO TO PRISON", P(1637.3, C_89 - 0.4), "FOR POLITICAL REASONS · IN THOSE 40 YEARS" if ta > 1640.2 else None, RED, 48)
                low("MANY OF THEM ONLY BECAUSE THEY WANTED TO LEAVE", P(1643.2, C_89 - 0.4, 0.3, 0.4), TEXT, 34)
                o.note("One light = 100 people · estimate as narrated", P(1637.6, C_89 - 0.5, 0.4, 0.4))
        else:
            R.lights = []
            R.begin(cam, fog=0.001, sky=0.5)
            R.draw(self.floor)
            n = int(7000 * (0.06 + 0.94 * ramp(ta, 1651.9, 1659.0))); idx = self.order[:n]; go = max(0.0, ta - 1662.6)
            x = self.cx[idx] + 0.6 * np.sin(ta * 0.9 + self.cp[idx]) + self.cv[idx] * go * ramp(ta, 1662.6, 1664.5); y = self.cy[idx] + 0.6 * np.cos(ta * 0.7 + self.cp[idx])
            dots(np.stack([x, y], 1), n, AM, 0.22, 0.6, 0.8)
            R.line(self.wall, RED, 5.0, 1.0 - ramp(ta, 1661.0, 1663.4), 2.6, depth=False)
            head("TEN YEARS AFTER THAT NIGHT", P(C_89 + 0.3, 1660.4), "THE THING NOBODY EXPECTED HAPPENS" if ta > 1649.0 else None, TEXT, 48)
            item(0, "PEOPLE IN EAST GERMANY TAKE TO THE STREETS", P(1651.9, 1660.4)); item(1, "HUNDREDS OF THOUSANDS OF THEM", P(1655.1, 1660.4), AMBER); item(2, "AND THIS TIME, NO TANKS COME", P(1657.5, 1660.4))
            head("9 NOVEMBER 1989", P(1660.6, C_END - 0.4), "THE BORDER OPENS" if ta > 1663.4 else None, AMBER, 56)
            item(0, "A YEAR LATER, THERE'S ONE GERMANY AGAIN", P(1665.3, C_END - 0.4), TEXT, 210); item(1, "THE STRELZYKS MOVE BACK HOME TO PÖSSNECK", P(1668.7, C_END - 0.4), AMBER, 210)
            if ta < 1663.0: over((XE + 30, 40, 0), "THE BORDER", P(C_89 + 0.6, 1662.0), RED, None, -40)
            o.note("Symbolic: lights stand for the demonstrators (not to scale)", P(C_89 + 0.6, C_END - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Folgen())
