"""Mitten im Grenzstreifen (15:23-16:33 der Aufnahme): die Familie steht 180 m vor der Grenze, vor ihr die Minen,
hinter ihr Tuerme, Signalzaun und Sperrgebiet; der Weg zurueck. Nutzt das schematische Grenzmodell aus c04
(nicht massstaeblich; wie es am Landeplatz wirklich aussah, ist hier nicht belegt)."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
from c04_grenze import Grenze, X_ZONE0, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_SAND, X_MINE0, X_MINE1, X_LAST, YW
from c10_zweiter import fig

A0, A1 = 923.3, 993.0
C_AHEAD, C_BEHIND, C_BACK, C_NEAR, C_GLOW = 935.0, 946.7, 960.5, 979.7, 984.7
CUTS = (C_AHEAD, C_BEHIND, C_BACK, C_NEAR, C_GLOW)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
FX, FY = 196.0, 20.0
TM = 352.0                                       # Zustand des Grenzmodells (alles sichtbar, nichts hervorgehoben)

class Drinnen:
    name, out, DUR = "c12-drinnen", "probe-drinnen.mp4", A1 - A0

    def __init__(self):
        self.g = g = Grenze(); self.R = R = g.R
        P = ((0, 0, 0), (3, 0.9, 1.3), (4, -0.9, 0.8), (5, 0.3, 2.2))
        gw, ge = Geo(), Geo()
        for i, dx, dy in P:
            fig(gw, i, FX + dx, FY + dy, math.pi); fig(ge, i, FX - dx, FY + dy, 0.0)
        self.fam_w, self.fam_e = R.mesh(gw), R.mesh(ge)
        self.pillar = R.lines([np.array([[FX, FY, 2.4], [FX, FY, 46.0]], np.float32)])
        self.l180 = R.lines([np.array([[x, FY, 0.6] for x in np.linspace(FX - 1.5, 0, 90)], np.float32)])
        xs = np.linspace(FX + 2, X_ZONE0 + 70, 220); self.way = np.stack([xs, FY + 9 * np.sin((xs - FX) / 38.0) * np.clip((xs - FX) / 40, 0, 1), np.full(len(xs), 0.6)], 1).astype(np.float32)
        self.L_way = R.lines([self.way])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((4, 7), np.float32))

    def prog(self, ta):
        return float(np.interp(ta, [C_BACK + 1.5, 979.7, 984.5, A1], [0.0, 0.22, 0.25, 0.40]))

    def pos(self, ta):
        k = self.prog(ta) * (len(self.way) - 1); j = min(int(k), len(self.way) - 2); return self.way[j] + (self.way[j + 1] - self.way[j]) * (k - j)

    def cam(self, ta):
        pn = self.pos(982.0)
        K = [(A0, (250, 20, 4, 470, 0, 19)), (930.5, (220, 20, 3, 340, -8, 17)), (C_AHEAD, (FX, 20, 2, 170, -26, 14)),
             (C_AHEAD, (FX - 10, FY, 2.0, 30, 272, 9)), (942.0, (FX - 40, FY, 2.0, 86, 264, 13)), (C_BEHIND, (FX - 60, FY, 2.0, 120, 258, 15)),
             (C_BEHIND, (FX + 26, FY, 3.0, 58, 92, 9)), (952.6, (X_SIG - 10, FY, 4.0, 110, 84, 12)), (C_BACK, (X_ZONE1 + 90, FY, 5.0, 270, 78, 17)),
             (C_BACK, (310, 20, 4, 600, 0, 22)), (972.0, (300, 20, 4, 520, 6, 19)), (C_NEAR, (270, 20, 3, 330, -6, 16)),
             (C_NEAR, (pn[0] + 3, pn[1] + 2, 1.4, 34, 24, 10)), (C_GLOW, (pn[0] + 4, pn[1] + 2, 1.4, 26, 36, 8)),
             (C_GLOW, (X_TOWER - 6, 10, 15, 64, 246, 1.5)), (A1, (X_TOWER - 10, 10, 17, 80, 262, 1.0))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def frame(self, t):
        R, g = self.R, self.g; ta = t + A0; cam = self.cam(ta); o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=48):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def item(i, s, a, col=TEXT, y0=200):
            o.text((X + 2, y0 + 42 * i), s, "Inter-Bold.otf", 27, col, a, "l", 3.0)
        def low(s, a, col=TEXT, size=32, y=940):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.4, c + 0.4, 0.4, 0.4) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.8: pulse(ta, a, b, fi, fo)
        g.draw3d(TM, cam, path=False)
        def again(mesh, k, col=AM, **kw):
            if k <= 0.01: return
            R.ctx.depth_func = "<="; R.draw(mesh, glow=tuple(c * k for c in col), **kw); R.ctx.depth_func = "<"
        # Hervorhebungen am Modell
        mines = max(P(930.7, 933.2), P(943.6, 946.6), P(972.4, 974.8))
        if mines > 0.01: R.draw(g.mine_mesh, emis=3.0 * mines * (0.8 + 0.2 * math.sin(ta * 5)), tint=(0.9, 0.2, 0.15, 0.0)); again(g.p_mid, 0.5 * mines, RD)
        again(g.towers, 0.5 * max(P(933.2, 934.9), P(950.4, 952.0), P(976.8, 979.6), P(C_GLOW, 988.2)))
        again(g.p_last, 0.6 * P(938.8, 943.5)); again(g.p_sig, 0.6 * max(P(952.0, 952.9), P(974.8, 979.6)))
        w = max(P(952.0, 953.0), P(974.8, 979.6))
        if w > 0.01: R.line(g.alarm_wire, AMBER, 2.2, w, 3.0, depth=False)
        again(g.village, 0.3 * P(952.8, 958.0))
        # Familie
        back = ta >= C_BACK
        if not back:
            fam = self.fam_w if ta < C_BEHIND else self.fam_e
            R.draw(fam, glow=tuple(c * 0.45 * max(P(926.9, 930.7), P(935.1, 938.6), P(946.8, 948.6)) for c in AM))
            pp = np.array([FX, FY, 0.0])
        else:
            pp = self.pos(ta); M = np.eye(4); M[0, 3] = pp[0] - FX; M[1, 3] = pp[1] - FY
            R.draw(self.fam_e, M, glow=tuple(c * 0.45 * max(P(966.0, 972.4), P(C_NEAR, C_GLOW)) for c in AM))
            R.line(self.L_way, AMBER, 2.6, 0.9, 1.6, frm=self.prog(ta), dash=3.0, depth=False)
        wide = cam.dist > 140
        if wide and ta < C_GLOW:
            Lp = self.pillar
            if back:
                R.draw(R.instances(self.mark, np.array([[pp[0], pp[1], 3.0, 2.2, 1.0, 0.8, 0.45]], np.float32)), emis=1.6, lit=0)
            else: R.line(Lp, AMBER, 2.4, 0.9, 1.8, depth=False)
        if C_AHEAD <= ta < C_BEHIND: R.line(self.l180, AMBER, 3.0, P(938.6, C_BEHIND), 2.0, to=ramp(ta, 938.6, 941.2), dash=6.0, depth=False)
        if C_NEAR <= ta < C_GLOW:                                                      # eine Streife in der Naehe (nach einer Darstellung)
            M = np.eye(4); M[0, 3] = pp[0] + 9.0 - (X_LAST + 16); M[1, 3] = pp[1] + 7.0 + 8
            R.draw(g.guards, M, glow=tuple(c * 0.5 * P(C_NEAR + 0.4, C_GLOW) for c in RD))
        if ta >= C_GLOW:
            a = pulse(ta, 988.2, A1, 0.8, 0.5) * (0.8 + 0.2 * math.sin(ta * 9))
            R.draw(R.instances(self.mark, np.array([[X_TOWER - 520, 60, 105.0, 6.0, 1.0, 0.62, 0.25]], np.float32)), emis=3.0 * a, lit=0, alpha=0.999 * min(1, a) + 0.0005)
        # Schrift
        if ta < C_AHEAD:
            head("THINK BACK TO THE BORDER, SEEN FROM THE SIDE", P(A0 + 0.4, 926.8, 0.3, 0.4), None, TEXT, 44)
            head("THEY AREN'T STANDING IN FRONT OF IT", P(926.9, C_AHEAD - 0.4, 0.3, 0.4), "THEY'RE STANDING INSIDE IT" if ta > 928.7 else None, TEXT, 46)
            item(0, "IN THE STRIP WHERE THE MINES ARE", P(930.7, C_AHEAD - 0.4), RED); item(1, "WHERE THE WATCHTOWERS ARE", P(933.2, C_AHEAD - 0.4), AMBER)
            o.tag((FX, FY, 46.0), "THE FAMILY", P(926.9, C_AHEAD - 0.4), 90, -50, 26, AMBER)
            o.tag((0, FY, 1.0), "THE BORDER", P(A0 + 0.6, C_AHEAD - 0.4), -120, -90, 26, RED)
        elif ta < C_BEHIND:
            head("AHEAD OF THEM, TO THE SOUTH", P(C_AHEAD + 0.4, C_BEHIND - 0.4, 0.3, 0.4), "180 M AWAY: THE LAST FENCE · AND FREEDOM" if ta > 938.8 else None, TEXT, 46)
            o.tag((X_LAST, FY - 20, 3.2), "THE LAST FENCE", P(939.4, C_BEHIND - 0.4), -90, -70, 24, AMBER)
            o.tag((0, FY - 34, 1.0), "THE BORDER", P(940.6, C_BEHIND - 0.4), -70, -120, 24, RED)
            low("THEY CAN'T REACH IT · THE MINES ARE IN THE WAY", P(943.6, C_BEHIND - 0.4, 0.3, 0.4), RED, 34)
        elif ta < C_BACK:
            head("BEHIND THEM, TO THE NORTH", P(C_BEHIND + 0.4, C_BACK - 0.4, 0.3, 0.4), "EVERYTHING YOU SAW EARLIER" if ta > 948.5 else None, TEXT, 46)
            for i, (tt, s) in enumerate(((950.4, "THE WATCHTOWERS"), (952.0, "THE ALARM WIRE"), (952.8, "5 KM OF RESTRICTED ZONE · EVERY STRANGER GETS REPORTED"), (957.9, "ONLY THEN: THE WAY HOME"))):
                item(i, s, P(tt, C_BACK - 0.4), AMBER if i == 3 else TEXT)
        elif ta < C_NEAR:
            head("THEY HAVE TO GO BACK THROUGH IT", P(C_BACK + 0.4, C_NEAR - 0.4, 0.3, 0.4), "THE THING THAT WAS BUILT SO NOBODY GETS THROUGH ALIVE" if ta > 962.4 else None, TEXT, 46)
            for i, (tt, s) in enumerate(((966.0, "JUST IN THE OTHER DIRECTION"), (967.6, "WITH TWO BOYS, 11 AND 15 · IN THE DARK"), (972.4, "ANY STEP COULD BE ONTO A MINE"), (974.8, "ONE TOUCH OF THE WRONG WIRE TELLS THE NEAREST TOWER WHERE THEY ARE"))):
                item(i, s, P(tt, C_NEAR - 0.4), RED if i >= 2 else TEXT, 214)
        elif ta < C_GLOW:
            head("BY ONE ACCOUNT", P(C_NEAR + 0.3, C_GLOW - 0.4, 0.3, 0.4), "AT ONE POINT THEY ARE ONLY METRES AWAY FROM BORDER GUARDS" if ta > 981.6 else None, TEXT, 46)
        else:
            head("THAT SAME NIGHT", P(C_GLOW + 0.4, A1, 0.3, 0.3), "BORDER GUARDS DO NOTICE SOMETHING" if ta > 986.2 else None, TEXT, 46)
            item(0, "A GLOW OF FIRE IN THE SKY", P(988.4, A1), AMBER); item(1, "THEY DON'T FOLLOW IT UP", P(991.2, A1))
        o.note("Schematic cross-section from earlier · not to scale · the real layout at the landing site is not documented here · route and positions are illustrative", P(A0 + 0.6, A1 - 0.3, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, thr=0.85, fade=fade)

if __name__ == "__main__":
    run(Drinnen())
