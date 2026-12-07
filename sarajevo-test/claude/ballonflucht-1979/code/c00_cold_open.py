"""Cold Open (0:00-1:08) – Probe im neuen 3D-Baustein. Zeiten aus der Mitschrift der Aufnahme."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt, ZIEL
import modelle as mo

class ColdOpen:
    name, out, DUR = "c00-cold-open", "probe-cold-open.mp4", 68.2

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt(); self.h0 = h0 = w.h0
        self.t_near = R.mesh(w.terrain(-900, 900, -900, 900, 10.0, canopy=15.0, tree_r=740.0, skirt=4.0))
        self.t_mid = R.mesh(w.terrain(-3000, 3000, -3000, 3000, 30.0, hole=(-880, 880, -880, 880), canopy=15.0, skirt=6.0))
        self.t_far = R.mesh(w.terrain(-36000, 36000, -34000, 30000, 150.0, hole=(-2960, 2960, -2960, 2960), forest=False))
        self.t_fill = R.mesh(w.terrain(-3000, 3000, -3000, 3000, 60.0, forest=False))   # ohne Wald: Fernsicht (kein Wald-Viereck)
        self.t_wide = R.mesh(w.terrain(-230000, 230000, -230000, 230000, 1000.0, hole=(-35500, 35500, -33500, 29500)))
        tg, inst = w.trees(760.0); self.trees = R.mesh(tg, inst); print("Baeume", len(inst), flush=True)
        big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        self.houses = R.mesh(w.houses())
        self.border = R.lines(w.border())
        C = w.countries(0.0); self.c_east, self.c_west, self.c_rest, self.c_berlin = R.mesh(C["ost"]), R.mesh(C["west"]), R.mesh(C["rest"]), R.mesh(C["berlin"])
        self.inner = R.lines(w.inner_border(0.0))
        envs, self.envcol = mo.envelope(); self.env = [R.mesh(e) for e in envs]
        self.platform = R.mesh(mo.platform()); self.people = [R.mesh(mo.people(i)) for i in ((0, 1), (2, 3), (4, 5, 6), (7,))]; self.flame = R.mesh(mo.flame())
        up = lambda L: [l + np.array([0, 0, h0], np.float32) for l in L]
        self.rails, self.ropes = R.lines(up(mo.rails())), R.lines(up(mo.ropes()))
        L, wins, box, self.BH = mo.building(); self.b_lines, self.b_wins, self.b_box = R.lines(L), R.lines(wins), R.mesh(box)
        self.way = R.lines(w.drape([list(p) for p in zip(*__import__('welt').inv(np.zeros(60), np.linspace(-300, -13500, 60)))], 60.0))
        self.M0 = np.eye(4); self.M0[2, 3] = h0                       # Modelle auf Gelaendehoehe am Startplatz
        self.MB = np.eye(4); self.MB[:3, 3] = (17.0, -6.0, h0)        # Vergleichshaus neben dem Ballon
        self.pc = mo.panel_centers()

    # Zeitplan (Sekunden der Aufnahme)
    T = dict(people=5.0, fathers=8.0, mothers=9.2, children=10.3, youngest=11.6, plate=14.2, line=16.0, above=18.2, tall=19.0,
             made=22.4, umbrella=24.9, tent=27.2, sheets=28.0, south=29.5, border=31.3, fences=32.6, mines=33.5, soldiers=34.2,
             cross=38.5, strange=43.0, german=44.6, other=45.9, also=48.3, sees=50.2, over=52.5, light=54.6, why=57.9, g2g=60.5, back=63.2)

    def ground(self, d, a=1.0):
        """Gelaende zeichnen; der Wald (nur am Startplatz erfasst) blendet in der Fernsicht aus."""
        R = self.R; fa = ramp(d, 4500.0, 8500.0)
        R.draw(self.t_wide, alpha=a); R.draw(self.t_far, alpha=a)
        if fa > 0:
            M = np.eye(4); M[2, 3] = -4.0; R.draw(self.t_fill, M, alpha=a)
        if fa < 1:
            R.draw(self.t_mid, alpha=a * (1 - fa)); R.draw(self.t_near, alpha=a * (1 - fa))

    def cam(self, t):
        h = self.h0
        K = [(0.0, (0, 0, h + 12, 2400, 20, 26)), (5.2, (0, 0, h + 9, 130, -8, 12)),
             (7.6, (0, 0, h + 1.25, 8.6, -30, 8)), (14.0, (0, 0, h + 1.15, 8.0, -85, 11)),
             (18.0, (0, 0, h + 0.9, 5.6, -120, 14)), (19.2, (0, 0, h + 0.9, 5.6, -124, 12)),
             (22.2, (5, -2, h + 13.5, 82, -160, 3)), (29.2, (2, 0, h + 16.5, 60, -235, -3)),
             (32.8, (0, -700, h + 20, 1700, -180, 12)), (38.3, (0, -3600, h, 7000, -172, 21)),
             (44.6, (0, -40000, 0, 560000, 0, 80)), (49.9, (-40000, 60000, 0, 1000000, 0, 86)),
             (50.2, (-40000, 60000, 0, 1000000, 0, 86)), (50.2, (0, 0, h + 9, 50, 320, 5)),
             (57.6, (0, 0, h + 12.5, 64, 295, 2)), (60.3, (0, -6500, h, 24000, 360, 52)), (63.4, (0, -7000, h, 26000, 360, 56)),
             (66.0, (-40000, 60000, 0, 950000, 360, 86)), (68.2, (-40000, 60000, 0, 1020000, 360, 87))]
        return campath(K, t)

    def frame(self, t):
        R, T, h0, M0 = self.R, self.T, self.h0, self.M0
        cam = self.cam(t); d = cam.dist
        fire = ramp(t, T["light"], T["light"] + 0.5) * (0.86 + 0.14 * math.sin(t * 23.0) * math.sin(t * 7.3))
        far = ramp(math.log10(d), 4.85, 5.45)                    # 0 = Gelaende, 1 = Europakarte
        zs = (1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)) * (1.0 - 0.999 * far); self.zs = zs   # Relief in der Fernsicht ueberhoeht
        R.hide = 14.0 * (1 - ramp(d, 1800.0, 3000.0)) if d < 8000 else 0.0                       # Schneise zur Kamera von Anfang an (kein Aufspringen)
        # Lichter: schwache Lampe an der Plattform (angenommen), Brenner
        R.lights = [((1.5, -1.5, h0 + 2.4), 14.0, (0.95, 0.72, 0.45)), ((0, 0, h0 + 4.5), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))),
                    ((0, 0, h0 + 2.6), 9.0, tuple(c * fire * 2.0 for c in (1.0, 0.7, 0.4)))]
        R.begin(cam, zs=zs, z0=0.0, sky=1.0 - far)
        # Europakarte (flach, unbeleuchtet)
        if far < 1.0:
            a = 1.0 - far
            self.ground(d, a)
            if d < 30000:
                R.draw(self.houses, alpha=a)
                R.line(self.roads_big, (0.50, 0.47, 0.40), 5.0, 0.55 * a, 0.5, meters=True)
                R.line(self.roads_small, (0.40, 0.38, 0.33), 2.4, 0.4 * a, 0.5, meters=True)
            if d < 6000: R.draw(self.trees, alpha=1 - ramp(d, 4500.0, 6000.0))
        # Europakarte (flach, unbeleuchtet) blendet ueber das Gelaende
        if far > 0.0:
            R.ctx.disable(moderngl.DEPTH_TEST)
            ge = pulse(t, T["german"], T["german"] + 2.6, 0.3, 0.9) + pulse(t, 65.8, 68.2, 0.4, 0.1) * 0.4; gw = pulse(t, T["also"], T["also"] + 1.7, 0.3, 0.9) + pulse(t, 65.8, 68.2, 0.4, 0.1) * 0.4
            for m, c in ((self.c_rest, (0.085, 0.115, 0.17)), (self.c_west, tuple(x * (1 + 0.45 * gw) for x in (0.16, 0.34, 0.50))), (self.c_east, tuple(x * (1 + 0.3 * ge) for x in (0.62, 0.26, 0.20))), (self.c_berlin, (0.30, 0.30, 0.36))):
                R.draw(m, lit=0, tint=(*c, 1), zs=1, alpha=min(far, 0.9999) if far < 1 else 1.0)
            R.ctx.enable(moderngl.DEPTH_TEST)
        # Ballon und Plattform
        if d < 30000:
            G = lambda a, b, k=1.0: tuple(c * k * pulse(t, a, b, 0.25, 0.7) for c in (1.0, 0.62, 0.18))
            e_end = T["plate"] - 0.2
            R.draw(self.platform, M0, glow=G(T["plate"], T["line"] - 0.1, 0.45))
            R.draw(self.people[0], M0, glow=G(T["fathers"], T["mothers"] + 0.1, 0.55))
            R.draw(self.people[1], M0, glow=G(T["mothers"], T["children"] + 0.1, 0.55))
            kids = max(pulse(t, T["children"], T["youngest"] + 0.1, 0.25, 0.7), 0.0)
            R.draw(self.people[2], M0, glow=tuple(c * 0.55 * kids for c in (1.0, 0.62, 0.18)))
            R.draw(self.people[3], M0, glow=tuple(c * 0.55 * max(kids, pulse(t, T["youngest"], e_end, 0.25, 0.7)) for c in (1.0, 0.62, 0.18)))
            rl = pulse(t, T["line"], T["above"], 0.25, 0.7)
            R.line(self.rails, (0.85 + 0.15 * rl, 0.85 - 0.2 * rl, 0.80 - 0.55 * rl), 0.02 + 0.006 * rl, 1.0, 0.7 + 0.9 * rl, meters=True)
            R.line(self.ropes, (0.75, 0.72, 0.65), 0.03, 1.0, 0.6, meters=True)
            for k, key in enumerate(("umbrella", "tent", "sheets")):
                gl = pulse(t, T[key], T[key] + 2.2 if key != "sheets" else T["south"] + 0.3, 0.25, 0.9)
                R.draw(self.env[k], M0, emis=0.10 + 1.5 * fire + 1.1 * gl, tint=(0, 0, 0, 0.55 * max(0.0, pulse(t, T["umbrella"], T["south"] + 0.3, 0.3, 0.6) - gl) * (1 - fire)))
            if fire > 0.01:
                Mf = M0.copy(); Mf[2, 2] = 0.6 + 0.4 * fire + 0.08 * math.sin(t * 31)
                Mf[2, 3] = h0 + 2.30 * (1 - Mf[2, 2])
                R.draw(self.flame, Mf, emis=3.0 * fire, lit=0)
        # Vergleichshaus (Drahtmodell)
        gb = pulse(t, T["tall"] - 0.3, T["made"] + 0.6, 0.8, 0.8)
        if gb > 0:
            up = ramp(t, T["tall"] - 0.3, T["tall"] + 1.6)
            Mb = self.MB.copy(); Mb[2, 2] = max(up, 0.001)
            R.draw(self.b_box, Mb, alpha=0.10 * gb, lit=0)
            R.lprog["VP"].write((cam.VP @ Mb).T.astype("f4").tobytes())
            R.line(self.b_lines, (0.55, 0.72, 1.0), 2.4, 1.0 * gb, 1.8)
            R.line(self.b_wins, (0.55, 0.72, 1.0), 1.4, 0.7 * gb, 1.2)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        # Grenze
        gr = ramp(t, T["border"] - 0.4, T["border"] + 1.2)
        if gr > 0 and far < 1:
            pls = 0.75 + 0.25 * math.sin(t * 3.0)
            R.line(self.border, RED, 3.2, (1 - far), 2.4 * pls, to=1.0, frm=0.0, depth=False)
        wy = pulse(t, T['g2g'] - 0.6, 66.0, 0.3, 1.2)
        if wy > 0:
            R.line(self.way, AMBER, 4.0, wy, 2.0, to=ramp(t, T['g2g'] - 0.5, T['g2g'] + 1.6), dash=260.0, depth=False)
            R.line(self.border, RED, 3.2, (1 - far) * wy, 2.2, depth=False)
        if far > 0:
            R.line(self.inner, RED, 3.4, far, 2.2, depth=False)

        # ---- Schrift
        o = Overlay(cam); P = lambda p: (p[0], p[1], p[2] + h0)
        a = pulse(t, 1.6, 5.6, 0.8, 0.6)
        o.text((96, 92), "A FOREST IN GERMANY", "Inter-Bold.otf", 34, TEXT, a, "l", 3.0)
        o.text((96, 136), "THE MIDDLE OF THE NIGHT", "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        # acht Menschen
        e_end = T["plate"] - 0.3
        for i, (key, txt, col) in enumerate((("fathers", "2 FATHERS", TEXT), ("mothers", "2 MOTHERS", TEXT), ("children", "4 CHILDREN", TEXT), ("youngest", "THE YOUNGEST IS 2", AMBER))):
            o.text((98, 176 + 40 * i), txt, "Inter-Bold.otf", 27, col, pulse(t, T[key], e_end), "l", 3.0)
        a = pulse(t, T["people"] + 0.4, e_end, 0.5, 0.5)
        o.text((96, 92), "8 PEOPLE", "InterDisplay-Bold.otf", 64, TEXT, a, "l", 1.0)
        # Plattform
        o.tag(P((0.7, -0.7, 0.13)), "STEEL PLATE", pulse(t, T["plate"], T["above"] - 0.2), 160, 60, 26, sub="1.4 × 1.4 m")
        o.tag(P((-0.7, 0.2, 1.08)), "CLOTHESLINE", pulse(t, T["line"], T["above"] - 0.2), -170, -70, 26, sub="the only railing")
        # Hoehe
        a = pulse(t, T["tall"] + 0.9, T["made"] + 0.4)
        if a > 0:
            top, bot = cam.px(P((-12.5, 0, mo.MOUTH_Z + mo.ENV_H))), cam.px(P((-12.5, 0, 0)))
            if top and bot:
                o.line([(top[0], top[1]), (bot[0], bot[1])], TEXT, 2.0, a); o.line([(top[0] - 10, top[1]), (top[0] + 10, top[1])], TEXT, 2.0, a); o.line([(bot[0] - 10, bot[1]), (bot[0] + 10, bot[1])], TEXT, 2.0, a)
                o.text((top[0] - 24, (top[1] + bot[1]) / 2 - 30), "25 M", "InterDisplay-Bold.otf", 46, TEXT, a, "r", 1.0)
            q = cam.px((self.MB[0, 3] + 14, self.MB[1, 3], h0 + self.BH))
            if q: o.text((q[0] + 20, q[1] - 6), "8 STOREYS", "Inter-Bold.otf", 26, (150, 190, 255), a, "l", 2.0)
        # Stoffe
        for i, (key, txt) in enumerate((("umbrella", "UMBRELLA FABRIC"), ("tent", "TENT CLOTH"), ("sheets", "BED SHEETS"))):
            o.text((98, 204 + 40 * i), txt, "Inter-Bold.otf", 27, AMBER if pulse(t, T[key], T[key] + 2.0) > 0.5 else TEXT, pulse(t, T[key], T["south"] - 0.1), "l", 3.0)
        a = pulse(t, T["made"], T["south"] - 0.1)
        o.text((96, 92), "HOME-MADE", "InterDisplay-Bold.otf", 56, TEXT, a, "l", 1.0)
        o.text((96, 158), "IN SECRET · AT NIGHT", "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        # Grenze
        a = pulse(t, T["border"], T["cross"] + 3.4)
        bp = (143, -8926, 617.0 * self.zs)
        o.tag(bp, "THE BORDER", a, 150, -90, 34, RED, sub="about 10 km south")
        o.tag((0, 0, (h0 + 30) * self.zs), "THE CLEARING", pulse(t, T["south"] + 1.2, T["cross"] + 3.4), -150, -70, 24)
        o.picture("grenzposten", t, T["fences"] - 0.2, T["cross"] + 3.6, "l", 680, 120, "FENCES · MINES" if t < T["soldiers"] else "SOLDIERS WITH ORDERS TO SHOOT")
        # Deutschland / Deutschland
        if far > 0.5:
            a1 = pulse(t, T["german"], 50.0) if t < 55 else ramp(t, 65.6, 66.4)
            a2 = pulse(t, T["also"], 50.0) if t < 55 else ramp(t, 65.6, 66.4)
            q = cam.px((75000, 170000, 0)); q2 = cam.px((-210000, -30000, 0))
            if q: o.text((q[0], q[1]), "GERMANY", "Inter-Bold.otf", 30, TEXT, a1, "m", 5.0)
            if q2: o.text((q2[0], q2[1]), "GERMANY", "Inter-Bold.otf", 30, TEXT, a2, "m", 5.0)
            o.note("East / West Germany from today's state borders (Natural Earth) · Berlin shown separately", far * pulse(t, 44.0, 68.2, 0.6, 0.1))
        a = pulse(t, T["why"] + 0.3, T["g2g"] - 0.6)
        o.text((W / 2, 880), "WHY RISK YOUR CHILDREN'S LIVES?", "Inter-Bold.otf", 34, TEXT, a, "m", 3.0)
        a = pulse(t, T["g2g"] + 0.2, 64.6, 0.5, 0.6)
        q = cam.px((7500, -2500, 560 * self.zs)); q2 = cam.px((7500, -12500, 560 * self.zs))
        if q and q2 and far < 0.5:
            hot = lambda t0: tuple(int(mix(TEXT[i], AMBER[i], pulse(t, t0, t0 + 1.0, 0.2, 0.8))) for i in range(3))
            o.text((q[0], q[1]), "GERMANY", "Inter-Bold.otf", 40, hot(T["g2g"] + 0.2), a, "l", 5.0)
            o.text((q2[0], q2[1]), "GERMANY", "Inter-Bold.otf", 40, hot(T["g2g"] + 1.3), pulse(t, T["g2g"] + 1.3, 64.6, 0.5, 0.6), "l", 5.0)
        a = ramp(t, 66.0, 66.8)
        o.text((W / 2, 900), "ONE COUNTRY  →  TWO", "InterDisplay-Bold.otf", 48, TEXT, a, "m", 2.0)
        if far < 0.5 and t > 5:
            o.note("Model · terrain: Mapzen terrain tiles · forest, roads: © OpenStreetMap contributors (today) · figures and colours assumed", pulse(t, 5.5, 44.0) if t < 50 else pulse(t, 50.4, 60.0))
        fade = min(ramp(t, 0.0, 1.2), 1.0)
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(ColdOpen())
