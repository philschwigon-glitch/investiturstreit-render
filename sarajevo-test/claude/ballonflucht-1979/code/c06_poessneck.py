"""Poessneck und die zwei Familien (7:26-8:50 der Aufnahme).
Teil 1: von der Deutschlandkarte in das Gelaende um Poessneck, Blick nach Sueden zur Grenze.
Teil 2: die acht Personen als Modellfiguren auf einer dunklen Buehne (Sinnbilder, keine Portraets)."""
import math, sys, os, json
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, LL
import modelle as mo

A0, A1 = 445.9, 529.6
CUT = 473.5                                    # Wechsel auf die Buehne
PN = LL(11.5936, 50.6944)                      # Poessneck, Markt
AM = (1.0, 0.62, 0.18)
# Buehne: (Schluessel, x, y, Index in mo.PEOPLE)
CAST = [("peter", -3.0, 0.0, 0), ("doris", -1.9, 0.15, 3), ("frank", -3.9, 0.35, 4), ("andreas", -1.0, 0.45, 5),
        ("guenter", 1.9, 0.0, 1), ("petra", 3.0, 0.15, 2), ("sohn", 1.0, 0.45, 6), ("baby", 3.32, -0.12, 7)]

class Poessneck:
    name, out, DUR = "c06-poessneck", "probe-poessneck.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt("poessneck"); px, py = PN[0], PN[1]; self.hp = float(w.height(px, py)[0])
        cx, cy = 600.0, 23500.0
        self.t_near = R.mesh(w.terrain(cx - 4200, cx + 4200, cy - 3600, cy + 3600, 25.0, canopy=14.0, skirt=8.0))
        self.t_mid = R.mesh(w.terrain(-36000, 36000, -34000, 42000, 150.0, hole=(cx - 4150, cx + 4150, cy - 3550, cy + 3550)))
        self.t_wide = R.mesh(w.terrain(-230000, 230000, -230000, 230000, 1000.0, hole=(-35500, 35500, -33500, 41500)))
        big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        self.houses = R.mesh(w.houses(7.5))
        self.border = R.lines(w.border())
        C = w.countries(0.0); self.c_east, self.c_west, self.c_rest, self.c_berlin = R.mesh(C["ost"]), R.mesh(C["west"]), R.mesh(C["rest"]), R.mesh(C["berlin"])
        self.inner = R.lines(w.inner_border(0.0))
        # Luftlinie Poessneck -> Grenze genau nach Sueden
        B = w.border(); i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.dist_km = float(py - self.bp[1]) / 1000.0; print("Poessneck -> Grenze (Sueden): %.1f km" % self.dist_km, flush=True)
        ys = np.linspace(py - 500, self.bp[1], 160); xs = np.full(160, px)
        self.way = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        # Buehne
        g = Geo(); g.revolve([(0.0, 0.0), (7.5, 0.0), (7.5, -0.4)], 64, (0.13, 0.15, 0.19), smooth=False)
        self.floor = R.mesh(g)
        self.rings = R.lines([np.array([[r * math.cos(a), r * math.sin(a), 0.02] for a in np.linspace(0, 2 * math.pi, 97)], np.float32) for r in (2.5, 5.0, 7.45)])
        self.cast = {}; self.pos = {}
        for key, x, y, i in CAST:
            p = mo.PEOPLE[i]; sub = Geo(); g = Geo()
            if i == 7: mo.person(sub, 0.001, 0.0, *p[2:6], 0, z=0.62, carried=True)
            else: mo.person(sub, 0.001, 0.0, *p[2:7], z=0.0)
            mo._put(g, sub, x, y, 0.0, -math.pi / 2)                      # Blick nach Sueden (zur Kamera)
            self.cast[key] = R.mesh(g); self.pos[key] = (x, y, (0.62 if i == 7 else 0) + p[2] + 0.22)
        self.link = R.lines([np.array([[-3.0, -0.35, 1.25], [1.9, -0.35, 1.25]], np.float32)])

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.hp
        K = [(A0, (-40e3, 60e3, 0, 1000e3, 0, 86)), (450.6, (px, py, hp, 4600, 12, 36)), (456.0, (px, py, hp, 3400, 44, 27)),
             (459.4, (px, py - 6000, hp, 26000, 178, 26)), (467.4, (px, py - 15000, hp, 46000, 184, 34)), (CUT, (px, py - 16000, hp, 50000, 186, 36)),
             (CUT, (0, 0.2, 1.05, 11.5, -14, 7)), (476.0, (0, 0.2, 1.05, 10.5, -10, 6)), (478.6, (-2.5, 0.2, 1.1, 7.6, -16, 5)), (485.4, (-2.5, 0.2, 1.05, 7.2, 4, 5)),
             (488.0, (2.3, 0.2, 1.05, 7.4, -4, 5)), (496.0, (2.3, 0.2, 1.0, 7.0, 14, 5)), (499.0, (-0.5, 0.1, 1.2, 9.5, 6, 6)), (507.8, (-0.5, 0.1, 1.2, 8.6, -8, 5)),
             (512.0, (0, 0.2, 1.05, 10.6, -4, 8)), (520.0, (0, 0.2, 1.05, 10.0, 8, 7)), (A1, (0, 0.2, 1.05, 12.5, 20, 11))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=56):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=196, x=X + 2):
            o.text((x, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        fade = min(ramp(t, 0, 0.5), 1 - pulse(ta, CUT - 0.45, CUT + 0.45, 0.45, 0.45), 1 - ramp(ta, A1 - 0.4, A1))
        if ta < CUT:
            far = ramp(math.log10(d), 4.85, 5.45); zs = (1.0 + 1.2 * ramp(math.log10(d), 3.9, 4.4)) * (1.0 - 0.999 * far)
            R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0)
            R.hide = 0.0; R.lights = []
            R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far)
            if far < 1.0:
                a = 1.0 - far
                for m in (self.t_wide, self.t_mid, self.t_near): R.draw(m, alpha=a)
                if d < 60000:
                    tw = pulse(ta, 449.0, 458.0, 1.0, 1.5)
                    R.draw(self.houses, alpha=a, glow=tuple((0.10 + 0.34 * tw) * c for c in (1.0, 0.78, 0.46)))
                    R.line(self.roads_big, (0.62, 0.58, 0.48), 7.0, 0.6 * a, 0.6, meters=True)
                    if d < 12000: R.line(self.roads_small, (0.46, 0.44, 0.38), 3.0, 0.4 * a, 0.5, meters=True)
            if far > 0.0:
                R.ctx.disable(moderngl.DEPTH_TEST)
                for m, c in ((self.c_rest, (0.085, 0.115, 0.17)), (self.c_west, (0.16, 0.34, 0.50)), (self.c_east, (0.62, 0.26, 0.20)), (self.c_berlin, (0.30, 0.30, 0.36))):
                    R.draw(m, lit=0, tint=(*c, 1), zs=1, alpha=min(far, 0.9999) if far < 1 else 1.0)
                R.ctx.enable(moderngl.DEPTH_TEST)
                R.line(self.inner, RED, 3.4, far, 2.2, depth=False)
            gr = ramp(ta, 456.6, 458.6)
            if gr > 0 and far < 1: R.line(self.border, RED, 3.4, gr * (1 - far), 2.4 * (0.8 + 0.2 * math.sin(ta * 3.0)), depth=False)
            wy = ramp(ta, 459.4, 462.4)
            if wy > 0: R.line(self.way, AMBER, 3.6, 1.0, 2.0, to=wy, dash=700.0, depth=False)
            # Schrift
            head("EAST GERMANY", pulse(ta, A0 + 0.3, 448.4), "THE SOUTH")
            pt = (PN[0], PN[1], (self.hp + 40) * zs)
            o.tag(pt, "PÖSSNECK", pulse(ta, 448.8, CUT - 0.5), 130, -110, 34, sub="a small town · about 20,000 people" if ta > 451.2 else "a small town")
            o.text((X, Y), "A FEW FACTORIES · HILLS AND FOREST", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 452.6, 456.2), "l", 3.0)
            bp = (self.bp[0], self.bp[1], self.bp[2] * zs)
            o.tag(bp, "THE BORDER", pulse(ta, 457.6, CUT - 0.5), -170, 70, 32, RED)
            mid = cam.px((PN[0], (PN[1] + self.bp[1]) / 2, 500 * zs)); a = pulse(ta, 460.0, CUT - 0.5)
            if mid:
                o.text((mid[0] + 26, mid[1] - 30), "ABOUT 35 KM", "InterDisplay-Bold.otf", 40, AMBER, a, "l", 1.0)
                o.text((mid[0] + 28, mid[1] + 22), "20 MILES · HALF AN HOUR BY CAR", "Inter-SemiBold.otf", 20, TEXT, a * ramp(ta, 462.2, 462.9), "l", 2.5)
            q = cam.px((self.bp[0] + 6000, self.bp[1] - 20000, 550 * zs))
            if q:
                o.text((q[0], q[1]), "BAVARIA", "Inter-Bold.otf", 32, (150, 195, 255), pulse(ta, 465.0, CUT - 0.5), "m", 5.0)
                o.text((q[0], q[1] + 44), "THE WEST", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, 466.6, CUT - 0.5), "m", 4.0)
            o.text((W / 2, 950), "SO CLOSE · AND AS FAR OUT OF REACH AS THE MOON", "Inter-Bold.otf", 30, TEXT, pulse(ta, 467.8, CUT - 0.4), "m", 3.0)
            o.note("Terrain: Mapzen terrain tiles · town, roads, forest: © OpenStreetMap contributors (today's state) · straight-line distance to the border is about %d km" % round(self.dist_km), pulse(ta, 449.5, CUT - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ---------------------------------------------------------------- Buehne
        dark = ramp(ta, 520.1, 522.5)
        R.env.update(sunDir=(0.3, -0.6, 0.74), sunCol=tuple(c * (1 - 0.35 * dark) for c in (0.50, 0.56, 0.74)), skyCol=(0.16, 0.19, 0.27), gndCol=(0.05, 0.055, 0.07), stars=0.0)
        k = 1 - 0.38 * dark
        R.lights = [((-2.6, -3.0, 4.2), 11.0, (1.25 * k, 0.98 * k, 0.70 * k)), ((2.6, -3.0, 4.2), 11.0, (1.25 * k, 0.98 * k, 0.70 * k)),
                    ((0, 4.0, 3.0), 12.0, (0.25 + 0.9 * dark, 0.30 * (1 - dark) + 0.08, 0.45 * (1 - dark) + 0.06))]
        R.hide = 0.0
        R.begin(cam, fog=0.012, sky=0.5)
        R.draw(self.floor); R.line(self.rings, (0.45, 0.52, 0.66), 1.4, 0.5, 0.6)
        G = lambda a, b, kk=0.5: pulse(ta, a, b, 0.3, 0.8) * kk
        gl = dict(peter=G(476.0, 482.1), doris=G(482.2, 484.6), frank=G(484.4, 485.9), andreas=G(484.9, 486.4),
                  guenter=G(485.9, 489.4), petra=G(490.6, 492.6), sohn=G(492.6, 496.0), baby=max(G(492.6, 494.2, 0.3), G(494.2, 496.2)))
        men = G(496.3, 507.9, 0.45); all8 = G(513.0, 520.0, 0.45)
        for key in self.cast:
            g = max(gl[key], men if key in ("peter", "guenter") else 0.0, all8)
            R.draw(self.cast[key], glow=tuple(g * c for c in AM))
        R.line(self.link, AMBER, 2.2, pulse(ta, 496.5, 507.9, 0.5, 0.8), 1.8, to=ramp(ta, 496.5, 498.0), depth=False)
        # Schrift
        head("TWO FAMILIES", pulse(ta, CUT + 0.5, 476.0), "IN THIS TOWN")
        def name(key, s, t0, t1=520.0, sub=None, col=TEXT):
            q = cam.px(self.pos[key]); a = pulse(ta, t0, t1, 0.4, 0.6)
            if q is None or a <= 0: return
            o.text((q[0], q[1] - 34), s, "Inter-Bold.otf", 22, col, a, "m", 2.5)
            if sub: o.text((q[0], q[1] - 58), sub, "Inter-Medium.otf", 15, TEXT_DIM, a, "m", 1.0)
        name("peter", "PETER", 476.2); name("doris", "DORIS", 482.3); name("frank", "FRANK", 484.5); name("andreas", "ANDREAS", 485.0)
        name("guenter", "GÜNTER", 486.0); name("petra", "PETRA", 490.8)
        a = pulse(ta, 476.2, 485.6)
        head("PETER STRELZYK", a, None, TEXT, 48)
        for i, (tt, s) in enumerate(((476.6, "MID-30s"), (478.6, "ELECTRICIAN"), (479.6, "FORMER AIR FORCE AIRCRAFT MECHANIC"), (482.3, "WIFE DORIS · TWO SONS"))):
            item(i, s, pulse(ta, tt, 485.6), TEXT, 168)
        a = pulse(ta, 486.0, 496.2)
        head("GÜNTER WETZEL", a, None, TEXT, 48)
        for i, (tt, s) in enumerate(((487.4, "EARLY 20s"), (489.5, "BRICKLAYER"), (490.8, "WIFE PETRA · TWO SONS"), (494.3, "THE YOUNGER ONE IS STILL A BABY"))):
            item(i, s, pulse(ta, tt, 496.2), AMBER if i == 3 else TEXT, 168)
        head("THE SAME FACTORY", pulse(ta, 496.5, 500.5), "FRIENDS FOR YEARS" if ta > 498.7 else None)
        head("THE SAME THOUGHT", pulse(ta, 500.7, 508.0), "ONE YOU DON'T SAY OUT LOUD IN THIS COUNTRY" if ta > 505.2 else None)
        o.text((W / 2, 930), "“WE WANT OUT”", "InterDisplay-Bold.otf", 54, AMBER, pulse(ta, 508.3, 513.0, 0.3, 0.5), "m", 2.0)
        head("7 MARCH 1978", pulse(ta, 510.6, 520.0), "THEY DECIDE: WE'RE GOING" if ta > 514.6 else None)
        o.text((W / 2, 930), "ALL EIGHT OF US", "InterDisplay-Bold.otf", 54, TEXT, pulse(ta, 517.0, 520.0, 0.3, 0.4), "m", 2.0)
        head("FROM THAT EVENING: CRIMINALS", pulse(ta, 520.3, A1), None, RED, 50)
        for i, (tt, s) in enumerate(((521.8, "ONE OF THEM LETS SOMETHING SLIP"), (523.9, "A CHILD SAYS SOMETHING AT SCHOOL"), (526.3, "A NEIGHBOUR OVERHEARS"), (527.9, "→ IT'S OVER"))):
            item(i, s, pulse(ta, tt, A1), RED if i == 3 else TEXT, 168)
        o.note("Model figures – symbols, not portraits; clothing and colours assumed", pulse(ta, CUT + 0.6, A1 - 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Poessneck())
