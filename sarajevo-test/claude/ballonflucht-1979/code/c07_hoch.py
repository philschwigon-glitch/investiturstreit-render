"""Die schwerste Frage (8:50-9:51 der Aufnahme): wie kommen vier Kinder ueber diese Grenze? - Nach oben.
Teil 1 nutzt das Grenzmodell aus c04 (schematisch). Teil 2: die Zeitschrift mit dem Ballonfest (Sinnbild)."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import c04_grenze as c4
from c04_grenze import Grenze, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_LAST, X_MINE0, X_MINE1

A0, A1 = 529.6, 590.8
CUT = 567.0
FX, FY = X_ZONE1 + 9.0, -30.0                  # wo die Familien stehen (im Sperrgebiet, vor dem Signalzaun)
AM = (1.0, 0.62, 0.18)

def balloon(cols, seed):
    """Einfacher Heissluftballon mit senkrechten Farbbahnen (Sinnbild fuer das Ballonfest)."""
    g = Geo(); seg = 16
    th = np.linspace(0, math.pi, 15)[:-1]
    prof = [(0.9, 0.0)] + [(8.0 * math.sin(a) ** 0.85 * (1.0 if a > 1.2 else 0.55 + 0.45 * a / 1.2) + 0.2, 1.0 + 16.0 * (1 - math.cos(a)) / 2) for a in th[1:]] + [(0.05, 17.2)]
    C = np.zeros((len(prof) - 1, seg, 3), np.float32)
    for s in range(seg): C[:, s] = cols[(s // 2 + seed) % len(cols)]
    g.revolve(prof, seg, C, 0.35)
    g.box((-0.6, -0.6, -2.4), (0.6, 0.6, -1.4), (0.42, 0.30, 0.18))
    return g

HELI = [np.array(p, np.float32) for p in (
    [(0, 0), (1, 1.2), (3, 1.6), (4.5, 1.5), (5.2, 0.9), (9.5, 0.7), (10.2, 1.9), (10.5, 1.9), (10.2, 0.4), (5, 0), (4, -0.6), (1, -0.6), (0, 0)],
    [(-2.6, 2.3), (8.2, 2.3)], [(2.8, 1.6), (2.8, 2.3)], [(0.4, -1.2), (4.6, -1.2)], [(1.2, -0.6), (1.0, -1.2)], [(3.6, -0.6), (3.8, -1.2)],
    [(1.2, 0.5), (2.6, 1.3), (2.6, 0.5), (1.2, 0.5)],
    [(10.35 + 0.7 * math.cos(a), 1.3 + 0.7 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 17)])]

class Hoch:
    name, out, DUR = "c07-hoch", "probe-hoch.mp4", A1 - A0

    def __init__(self):
        self.g = g = Grenze(); self.R = R = g.R
        self.fam = []
        for i, (dx, dy) in enumerate(((0, 0), (0.2, 2.4), (-0.9, 1.0), (-0.8, 3.3), (-1.7, -0.6), (-1.8, 1.9), (-2.0, 3.0), (-1.05, 0.72))):
            p = mo.PEOPLE[i]; sub = Geo(); gg = Geo()
            if i == 7: mo.person(sub, 0.001, 0.0, *p[2:6], 0, z=0.62, carried=True)
            else: mo.person(sub, 0.001, 0.0, *p[2:7], z=0.0)
            mo._put(gg, sub, FX + dx, FY + dy, 0.0, math.pi)                    # Blick nach Westen
            self.fam.append(R.mesh(gg))
        sub = Geo(); mo.person(sub, 0.001, 0.0, 1.78, (0.20, 0.22, 0.26), (0.12, 0.13, 0.16), (0.14, 0.11, 0.09), 0, z=0.0)
        gg = Geo(); mo._put(gg, sub, 0.0, 0.0, 0.0, math.pi); self.runner = R.mesh(gg)
        up = [(FX, FY, 2.0 + z) for z in np.linspace(0, 150, 30)] + [(FX - 420 * u, FY, 152 + 40 * math.sin(math.pi * u)) for u in np.linspace(0.02, 1, 50)]
        self.up = R.lines(np.array(up, np.float32))
        k = 8.0; self.hpos = np.array([215.0, FY, 95.0])
        self.heli = R.lines([np.stack([self.hpos[0] - p[:, 0] * k, np.full(len(p), FY), self.hpos[2] + p[:, 1] * k], 1) for p in HELI])
        pal = [[(0.85, 0.20, 0.16), (0.95, 0.80, 0.25)], [(0.18, 0.42, 0.80), (0.92, 0.92, 0.90)], [(0.95, 0.50, 0.12), (0.30, 0.62, 0.36), (0.92, 0.88, 0.60)],
               [(0.62, 0.22, 0.60), (0.95, 0.75, 0.30)], [(0.85, 0.20, 0.16), (0.92, 0.92, 0.90), (0.18, 0.42, 0.80)], [(0.20, 0.62, 0.62), (0.95, 0.86, 0.40)], [(0.90, 0.36, 0.44), (0.96, 0.92, 0.86)]]
        self.bal = [R.mesh(balloon(pal[i % len(pal)], i)) for i in range(9)]
        rng = np.random.default_rng(12)
        self.bpos = [(0, 0, 0)] + [(rng.uniform(-150, 150), rng.uniform(40, 420), rng.uniform(-45, 70)) for _ in range(8)]
        self.bph = rng.uniform(0, 6.28, 9)

    def cam(self, ta):
        K = [(A0, (FX - 6, FY + 1.3, 1.6, 15, 276, 9)), (533.0, (FX - 14, FY + 1.3, 2.0, 30, 268, 10)), (536.4, (X_SIG - 40, FY, 3, 120, 264, 12)), (538.6, (170, FY, 0, 340, 258, 25)), (544.6, (170, FY + 10, 0, 320, 282, 22)),
             (546.0, (X_SIG + 12, FY, 1.2, 46, 232, 9)), (550.8, (X_SIG + 6, FY, 1.2, 40, 250, 8)),
             (552.4, (FX - 0.9, FY + 1.3, 1.25, 8.5, 248, 5)), (555.2, (FX - 0.9, FY + 1.3, 1.25, 7.5, 262, 4)),
             (559.8, (FX - 60, FY, 70, 330, 300, -6)), (563.2, (FX - 150, FY, 110, 380, 320, -10)), (CUT, (FX - 170, FY, 115, 390, 326, -11)),
             (CUT, (0, 60, 10, 150, 0, -6)), (581.0, (0, 40, 10, 120, 10, -4)), (585.2, (0, 0, 7.5, 72, 24, -2)), (A1, (0, 0, 7.5, 62, 36, -1))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, g = self.R, self.g; ta = t + A0; cam = self.cam(ta); o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=56):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=176):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        fade = min(ramp(t, 0, 0.5), 1 - pulse(ta, CUT - 0.45, CUT + 0.45, 0.45, 0.45), 1 - ramp(ta, A1 - 0.4, A1))
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        if ta < CUT:
            g.draw3d(352.0, cam, path=False, hide=7.0 if cam.dist < 60 else 0.0)                                   # Ruhezustand des Modells
            R.ctx.depth_func = "<="
            for mesh, a, b, k in ((g.village, 538.5, 540.6, 0.25), (g.p_sig, 540.4, 542.6, 0.7), (g.dogs, 542.4, 543.6, 0.6), (g.towers, 542.4, 543.6, 0.3)):
                gl = G(a, b, k)
                if gl[0] > 0.003: R.draw(mesh, glow=gl)
            mg = pulse(ta, 543.4, 545.2, 0.3, 0.8)
            if mg > 0: R.draw(g.mine_mesh, emis=2.4 * mg, tint=(0.25, 0.24, 0.22, 1 - mg))
            R.ctx.depth_func = "<"
            R.line(g.alarm_wire, AMBER, 2.0, pulse(ta, 540.4, 542.8, 0.3, 0.6), 2.0)
            # die acht
            kid = G(551.2, 555.4, 0.6)
            for i, m in enumerate(self.fam):
                gl = kid if i in (2, 7) else G(532.8, 536.4, 0.45) if i in (4, 5, 6, 7) else (0, 0, 0)
                R.draw(m, glow=tuple(max(a, b) for a, b in zip(gl, G(555.4, 558.0, 0.3))))
            # einer allein
            ra = pulse(ta, 544.9, 551.2, 0.3, 0.5)
            if ra > 0:
                x = mix(FX - 6, X_SIG + 1.2, ramp(ta, 545.0, 548.2)); caught = ramp(ta, 548.1, 548.5)
                M = np.eye(4); M[:3, 3] = (x, FY - 6, 0)
                R.draw(self.runner, M, alpha=1.0, glow=(0.9 * caught, 0.08 * caught, 0.05 * caught))
                fl = caught * (0.55 + 0.45 * math.sin(ta * 16)) * (1 - ramp(ta, 550.6, 551.2))
                R.line(g.alarm_wire, RED, 2.4, fl, 3.0)
                R.ctx.depth_func = "<="; R.draw(g.towers, glow=(0.7 * fl, 0.08 * fl, 0.05 * fl)); R.ctx.depth_func = "<"
            # nach oben
            R.line(self.up, AMBER, 4.0, pulse(ta, 556.6, CUT, 0.3, 0.5), 2.2, to=ramp(ta, 556.8, 562.6) , dash=9.0, depth=False)
            ha = pulse(ta, 560.2, CUT - 0.2, 0.5, 0.5); no = ramp(ta, 563.4, 564.6)
            R.line(self.heli, (0.55 + 0.45 * no, 0.75 - 0.5 * no, 1.0 - 0.75 * no), 2.8, ha * (1 - 0.55 * ramp(ta, 565.0, 566.6)), 1.6, depth=False)
            # Schrift
            head("THE HARDEST QUESTION", pulse(ta, A0 + 0.4, 538.4), "HOW DO YOU GET FOUR CHILDREN ACROSS THAT BORDER?" if ta > 532.8 else None)
            head("YOU'VE SEEN IT FROM THE SIDE", pulse(ta, 536.6, 544.8), None, TEXT, 44)
            for i, (tt, s) in enumerate(((538.5, "5 KM OF RESTRICTED ZONE"), (540.5, "THE ALARM WIRE"), (542.4, "THE DOGS"), (543.4, "THE MINES"))):
                item(i, s, pulse(ta, tt, 544.8), RED if i == 3 else TEXT, 160)
            head("YOUNG MEN TRY IT ALONE, AT NIGHT", pulse(ta, 545.1, 551.0), "MOST ARE CAUGHT · SOME DIE" if ta > 548.1 else None, TEXT, 44)
            head("WITH A TWO-YEAR-OLD IN YOUR ARMS", pulse(ta, 551.3, 555.2), "IT'S SUICIDE" if ta > 553.2 else None, TEXT, 44)
            head("ONE DIRECTION IS LEFT", pulse(ta, 555.5, 560.0), "THE ONE THE BUILDERS DIDN'T PLAN FOR" if ta > 556.8 else None, TEXT, 50)
            q = cam.px((FX, FY, 150.0))
            if q: o.text((q[0] + 40, q[1] - 20), "UP", "InterDisplay-Bold.otf", 96, AMBER, pulse(ta, 560.0, CUT - 0.3, 0.3, 0.4), "l", 2.0)
            head("FIRST IDEA: A HELICOPTER", pulse(ta, 560.4, CUT - 0.3), "NEEDS AN ENGINE · YOU CAN'T JUST BUY ONE HERE" if ta > 563.4 else None, TEXT, 44)
            o.note("Schematic border model · figures are symbols · helicopter outline is a generic sketch", pulse(ta, A0 + 1, CUT - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Zeitschrift: Ballonfest
        pg = ramp(ta, 568.4, 570.8)
        R.env.update(sunDir=(0.4, -0.5, 0.77), sunCol=(1.0, 0.95, 0.85), skyCol=(0.42, 0.50, 0.66), gndCol=(0.20, 0.20, 0.22), stars=0.0,
                     fogCol=(0.16, 0.30, 0.52), zenith=(0.05, 0.14, 0.36))
        R.lights = []; R.hide = 0.0
        R.begin(cam, fog=0.0011, sky=pg)
        one = pulse(ta, 581.3, 585.4, 0.4, 0.8)
        for i, m in enumerate(self.bal):
            x, y, z = self.bpos[i]; M = np.eye(4); M[:3, 3] = (x + 5 * math.sin(ta * 0.21 + self.bph[i]), y, z + 3.5 * math.sin(ta * 0.33 + self.bph[i] * 2))
            R.draw(m, M, emis=1.0, glow=tuple(0.35 * one * c for c in AM) if i == 0 else (0, 0, 0), alpha=1.0 if pg >= 1 else max(pg, 0.001))
        R.env.update(fogCol=NIGHT, zenith=(0.012, 0.02, 0.05), stars=1.0)
        # Rahmen einer Zeitschriftenseite
        a = pg
        if a > 0:
            m = 150; o.line([(m, m), (W - m, m), (W - m, H - m - 40), (m, H - m - 40), (m, m)], (236, 240, 248), 3.0, a * 0.9)
            for box in ((0, 0, W, m - 2), (0, H - m - 38, W, H), (0, 0, m - 2, H), (W - m + 2, 0, W, H)): o.plate(box, a, (8, 12, 20), (8, 12, 20), 0)
            o.text((m, H - m - 18), "A BALLOON FESTIVAL IN AMERICA", "Inter-Bold.otf", 26, TEXT, a * ramp(ta, 572.8, 573.6), "l", 3.0)
            o.text((W - m, H - m - 14), "bright colours, drifting across the sky", "Inter-Medium.otf", 20, TEXT_DIM, a * ramp(ta, 576.7, 577.5), "r", 0.5)
        head("A VISITOR FROM THE WEST", pulse(ta, CUT + 0.5, 584.0), "GÜNTER'S SISTER-IN-LAW BRINGS A MAGAZINE" if ta > 570.4 else None, TEXT, 44)
        o.text((W / 2, 990), "A BAG OF CLOTH · HOT AIR · THAT'S ALL IT IS", "Inter-Bold.otf", 32, AMBER, pulse(ta, 581.4, 585.3, 0.3, 0.4), "m", 3.0)
        head("THEY'VE NEVER SEEN ONE UP CLOSE", pulse(ta, 585.5, A1), "“HOW HARD CAN IT BE?”" if ta > 588.1 else None, TEXT, 44)
        o.note("Balloons are generic models, not the magazine's photographs", pulse(ta, 573.5, A1 - 0.4))
        return R.end(o.im if o.used else None, bloom=0.6, thr=1.1, fade=fade)

if __name__ == "__main__":
    run(Hoch())
