"""Poessneck und die zwei Familien (7:26-8:50 der Aufnahme).
Teil 1: von der Deutschlandkarte ins Umland von Poessneck (Nachbarstaedte, Strassen, Grenze durchgehend), Blick nach Sueden.
Teil 2: zurueck in die Stadt, zwei Haeuser von oben beleuchtet (willkuerlich gewaehlt), hinein in eines davon.
Teil 3: Wohnzimmer – die vier Erwachsenen am Tisch, die Kinder im Raum; dort werden alle vorgestellt (aufleuchten, Name am Kopf).
Teil 4: von aussen – das Haus unter Nachbarn ("if a neighbor overhears")."""
import math, sys, os
import moderngl
import numpy as np
import mapbox_earcut as earcut
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
from prep import proj
from umland import Umland
import innen as I, orte
from a_heim import Heim, label, AM

A0, A1 = 445.9, 529.6
CUT = 476.6                                    # Schnitt ins Wohnzimmer
OUT = 525.9                                    # Schnitt nach draussen
PN = orte.PN
NEAR = (-3600.0, 4800.0, 19900.0, 27100.0)     # feines Gelaende (25 m)

def houses(w, rings, hgt=7.5, roof=(0.30, 0.25, 0.25), wall=(0.36, 0.36, 0.40)):
    """Wie welt.houses, aber fuer eine Auswahl von Grundrissen (projizierte Ringe)."""
    g = Geo()
    for x, y in rings:
        z = float(w.height(x.mean(), y.mean())[0]); v = np.stack([x, y], 1).astype(np.float64)
        try: tri = earcut.triangulate_float64(v, np.array([len(v)], np.uint32))
        except Exception: continue
        if len(tri) < 3: continue
        g.tris(np.concatenate([v[tri], np.full((len(tri), 1), z + hgt)], 1).reshape(-1, 3, 3), roof)
        a = np.concatenate([v, np.full((len(v), 1), z - 2.0)], 1); b = a.copy(); b[:, 2] = z + hgt
        g.quads(np.stack([a, np.roll(a, -1, 0), np.roll(b, -1, 0), b], 1), wall)
    return g

class Poessneck:
    name, out, DUR = "c06-poessneck", "probe-poessneck.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.w = w = Welt("poessneck"); px, py = PN[0], PN[1]; self.hp = float(w.height(px, py)[0])
        # feines Gelaende: Wald nur dort, wo OSM-Daten vorliegen, zum Rand der Daten weich ausgeblendet (kein Viereck)
        x0, x1, y0, y1 = NEAR
        a = w.terrain(x0, x1, y0, y1, 25.0, forest=True).data(); b = w.terrain(x0, x1, y0, y1, 25.0, forest=False).data()
        ax0, ay0, ax1, ay1 = w.AREAS["poessneck"]; X, Y = a[:, 0], a[:, 1]; s = lambda u: np.clip(u / 900.0, 0, 1) ** 2 * (3 - 2 * np.clip(u / 900.0, 0, 1))
        k = (s(X - ax0) * s(ax1 - X) * s(Y - ay0) * s(ay1 - Y))[:, None]; a[:, 6:9] = b[:, 6:9] * (1 - k) + a[:, 6:9] * k
        self.t_near = R.mesh(a)
        self.U = U = Umland(R, w, hole=(x0 + 30, x1 - 30, y0 + 30, y1 - 30))
        big, small = w.roads(); self.roads_big, self.roads_small = R.lines(big), R.lines(small)
        # Haeuser (OSM heute): Rest / grosse Hallen ("a few factories") / Nachbarn des ersten Hauses; die zwei Grundrisse an den Hauspunkten entfallen
        rest, fab, nb = [], [], []; self.H = {}
        for k_, P in (("s", orte.HAUS_S), ("w", orte.HAUS_W)): self.H[k_] = (P[0], P[1], float(w.height(P[0], P[1])[0]))
        for ring in w.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]]); cx, cy = x.mean(), y.mean()
            ar = 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y)))
            ds = math.hypot(cx - orte.HAUS_S[0], cy - orte.HAUS_S[1]); dw = math.hypot(cx - orte.HAUS_W[0], cy - orte.HAUS_W[1])
            if ds < 9.0 or dw < 8.0: continue
            (fab if ar > 2500 else nb if ds < 95.0 else rest).append((x, y))
        self.houses, self.fab, self.nb = R.mesh(houses(w, rest)), R.mesh(houses(w, fab, 11.0)), R.mesh(houses(w, nb))
        self.fab_pt = max(((x.mean(), y.mean()) for x, y in fab), key=lambda p: -math.hypot(p[0] - px, p[1] - py)); print("Hallen:", len(fab), "Nachbarn:", len(nb), flush=True)
        g = Geo()
        for k_, ang in (("s", 0.35), ("w", -0.6)):
            x, y, z = self.H[k_]; I.put(g, I.house(lit=((0, 0), (2, 0), (1, 1))), x, y, z - 0.3, ang, 1.25)
        self.home = R.mesh(g)
        g = Geo()                                                                 # Lichtkegel von oben
        for k_ in "sw":
            x, y, z = self.H[k_]; g.revolve([(46.0, 0.0), (5.0, 330.0)], 24, (1.0, 0.80, 0.45), 1.0, center=(x, y, z + 1.0))
        self.cones = R.mesh(g)
        # Luftlinie Poessneck -> Grenze genau nach Sueden
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.dist_km = float(py - self.bp[1]) / 1000.0; print("Poessneck -> Grenze (Sueden): %.1f km" % self.dist_km, flush=True)
        ys = np.linspace(py - 500, self.bp[1], 160); xs = np.full(160, px)
        self.way = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.heim = Heim(R, poses=("alltag", "leise"))

    def cam(self, ta):
        px, py, hp = PN[0], PN[1], self.hp; sx, sy, sz = self.H["s"]; mx, my = (sx + self.H["w"][0]) / 2, (sy + self.H["w"][1]) / 2
        K = [(A0, (-40e3, 60e3, 0, 1000e3, 0, 86)), (450.8, (px, py, hp, 9000, 12, 40)), (456.0, (px, py, hp, 4200, 44, 30)),
             (459.4, (px, py - 6000, hp, 26000, 178, 26)), (467.4, (px, py - 15000, hp, 46000, 184, 34)), (469.2, (px, py - 15500, hp, 47000, 185, 35)),
             (473.3, (mx, my, hp, 2500, 338, 52)), (474.7, (mx, my, hp, 2300, 334, 50)), (475.9, (sx, sy, sz + 4, 240, 326, 30)), (CUT, (sx, sy, sz + 4, 60, 322, 22)),
             # Wohnzimmer
             (CUT, (2.9, 2.0, 1.0, 10.5, -38, 22)), (478.2, (3.4, 1.9, 1.05, 6.4, -44, 16)), (482.2, (3.5, 1.95, 1.05, 5.6, -50, 14)), (484.8, (3.5, 1.95, 1.05, 5.5, -50, 14)),
             (486.0, (2.7, 1.8, 0.95, 6.8, -46, 17)), (486.8, (2.7, 1.8, 0.95, 6.8, -45, 17)),
             (488.2, (4.4, 1.9, 1.05, 5.4, 34, 14)), (491.8, (4.4, 2.0, 1.05, 5.0, 27, 13)), (493.4, (1.6, 1.4, 0.7, 5.4, -44, 22)), (496.0, (1.4, 1.4, 0.75, 4.6, -52, 19)),
             (497.4, (4.05, 1.75, 1.05, 5.2, 2, 10)), (500.6, (4.05, 1.75, 1.05, 4.7, -6, 9)),
             (500.6, (4.05, 1.7, 1.08, 3.6, 4, 7)), (507.9, (4.05, 1.7, 1.08, 3.2, -4, 6)),
             (507.9, (3.9, 2.0, 1.0, 7.0, -30, 26)), (513.0, (3.9, 2.0, 1.0, 6.6, -40, 24)), (517.0, (3.4, 2.0, 1.0, 7.4, -48, 22)), (520.1, (2.8, 2.0, 1.0, 10.0, -42, 24)),
             (523.6, (4.5, 3.1, 1.0, 9.6, -34, 25)), (OUT, (4.7, 3.3, 1.0, 10.0, -30, 27)),
             # draussen
             (OUT, (sx, sy, sz + 4, 105, 330, 30)), (A1, (sx, sy, sz + 4, 150, 344, 36))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    # ------------------------------------------------------------------------------------------------ Karte / Stadt
    def karte(self, t, ta, cam, o, fade, aussen=False):
        R, U = self.R, self.U; d = cam.dist; ld = math.log10(max(d, 1.0)); far = ramp(ld, 4.85, 5.45)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        R.hide = 0.0
        hl = max(pulse(ta, 473.6, CUT + 1, 0.7, 0.4), 1.0 if aussen else 0.0)                 # die zwei Haeuser
        red = ramp(ta, 526.2, 527.4) if aussen else 0.0; dim = ramp(ta, 527.9, 529.2) if aussen else 0.0
        R.lights = [((self.H[k][0], self.H[k][1], self.H[k][2] + 26.0), 90.0, tuple(c * 2.2 * hl * (1 - 0.6 * dim) for c in orte.WARM)) for k in "sw"] if hl > 0 else []
        R.begin(cam, sky=1.0 - far)
        U.ground(); R.draw(self.t_near)
        na = 1 - ramp(ld, 4.25, 4.6)                                                         # Stadtmodell nur in der Nahsicht
        if na > 0:
            tw = pulse(ta, 449.0, 458.0, 1.0, 1.5) if not aussen else 0.0
            gl = tuple((0.10 + 0.30 * tw) * c for c in (1.0, 0.78, 0.46))
            R.draw(self.houses, alpha=na, glow=gl if not aussen else tuple(c * (0.05 + 0.10 * red) for c in (1.0, 0.25, 0.18)))
            fg = pulse(ta, 452.5, 455.0, 0.4, 1.0) if not aussen else 0.0
            R.draw(self.fab, alpha=na, glow=tuple(max(g_, 0.75 * fg * c) for g_, c in zip(gl, AM)) if not aussen else (0, 0, 0))
            R.draw(self.nb, alpha=na, glow=gl if not aussen else tuple(c * (0.06 + 0.40 * red * (0.8 + 0.2 * math.sin(ta * 5.0))) for c in (1.0, 0.22, 0.15)))
            R.line(self.roads_big, (0.62, 0.58, 0.48), 7.0, 0.6 * na, 0.6, meters=True)
            if d < 12000: R.line(self.roads_small, (0.46, 0.44, 0.38), 3.0, 0.4 * na * (1 - ramp(d, 7000, 12000)), 0.5, meters=True)
            if hl > 0 or aussen:
                R.draw(self.home, glow=tuple(c * (0.25 + 0.35 * hl) * (1 - 0.7 * dim) for c in AM), emis=1.0 - 0.8 * dim)
                ca = hl * (1 - ramp(ld, 3.5, 3.9) * 0.0) * (0.5 if aussen else 1.0)
                if not aussen: R.draw(self.cones, lit=0, alpha=0.13 * ca * ramp(d, 150, 900), depth_write=False)
        gr = ramp(ta, 456.4, 458.4)
        U.draw(cam, ta=ta, border=gr if ta < 470 else 1.0, lights=1.0)
        wy = ramp(ta, 459.6, 462.4) * (1 - ramp(ta, 469.4, 470.6))
        if wy > 0 and not aussen: R.line(self.way, AMBER, 3.6, 1 - ramp(ta, 469.4, 470.6), 2.0, to=ramp(ta, 459.6, 462.4), dash=700.0, depth=False)
        if aussen:
            o.text((W / 2, 150), "IF A NEIGHBOUR OVERHEARS", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 526.3, A1, 0.4, 0.3), "m", 2.0)
            o.text((W / 2, 212), "IT'S OVER", "InterDisplay-Bold.otf", 46, RED, pulse(ta, 528.0, A1, 0.3, 0.3), "m", 2.0)
            o.note("Houses chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors) · red glow is symbolic", pulse(ta, OUT + 0.4, A1 - 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # Schrift
        o.text((96, 92), "EAST GERMANY", "InterDisplay-Bold.otf", 56, TEXT, pulse(ta, A0 + 0.3, 448.4), "l", 1.0)
        o.text((96, 162), "THE SOUTH", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, A0 + 0.3, 448.4), "l", 3.0)
        la = ramp(ld, 3.95, 4.2) * pulse(ta, 449.5, 472.6, 0.8, 0.8)
        if la > 0: U.labels(o, cam, a=la, skip=("Pößneck",))
        o.tag((PN[0], PN[1], self.hp + 40), "PÖSSNECK", pulse(ta, 448.8, 472.4), 130, -110, 34, sub="a small town · 20,000 people" if ta > 451.2 else "a small town")
        if 452.0 < ta < 456.4: o.tag((self.fab_pt[0], self.fab_pt[1], self.hp + 20), "A FEW FACTORIES", pulse(ta, 452.6, 456.0), -120, 90, 22, AMBER)
        o.text((W / 2, 968), "HILLS AND FOREST ALL AROUND", "Inter-SemiBold.otf", 22, TEXT_DIM, pulse(ta, 454.0, 456.4), "m", 3.0)
        o.tag(tuple(self.bp), "THE BORDER", pulse(ta, 457.6, 471.6), -170, 70, 32, RED)
        mid = cam.px((PN[0], (PN[1] + self.bp[1]) / 2, 500)); a = pulse(ta, 460.0, 469.8)
        if mid:
            o.text((mid[0] + 26, mid[1] - 30), "ABOUT 35 KM", "InterDisplay-Bold.otf", 40, AMBER, a, "l", 1.0)
            o.text((mid[0] + 28, mid[1] + 22), "20 MILES · HALF AN HOUR BY CAR", "Inter-SemiBold.otf", 20, TEXT, a * ramp(ta, 462.2, 462.9), "l", 2.5)
        q = cam.px((self.bp[0] + 6000, self.bp[1] - 22000, 550))
        if q:
            o.text((q[0], q[1]), "BAVARIA", "Inter-Bold.otf", 32, (150, 195, 255), pulse(ta, 465.0, 471.0), "m", 5.0)
            o.text((q[0], q[1] + 44), "THE WEST", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, 467.6, 471.0), "m", 4.0)
        o.text((W / 2, 985), "SO CLOSE · AND AS FAR OUT OF REACH AS THE MOON", "Inter-Bold.otf", 30, TEXT, pulse(ta, 468.6, 472.6), "m", 3.0)
        o.text((W / 2, 130), "TWO FAMILIES LIVE IN THIS TOWN", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 473.7, CUT - 0.5, 0.4, 0.4), "m", 2.0)
        for k in "sw":
            x, y, z = self.H[k]; q = cam.px((x, y, z + 6))
            if q and d > 300: o.dot((q[0], q[1]), 7, AMBER, pulse(ta, 473.8, CUT - 0.3) * 0.9, outline=(255, 255, 255))
        nt = "Terrain: Mapzen terrain tiles · towns, roads, forest: © OpenStreetMap contributors / Natural Earth (today's map) · straight-line distance to the border about %d km" % round(self.dist_km)
        o.note(nt if ta < 472.8 else "The two houses are chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors)", pulse(ta, 449.5, 472.8) if ta < 472.8 else pulse(ta, 473.2, CUT - 0.2))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        R = self.R; ta = t + A0; cam = self.cam(ta); o = Overlay(cam); hm = self.heim
        fade = min(ramp(t, 0, 0.5), 1 - pulse(ta, CUT - 0.3, CUT + 0.3, 0.3, 0.3), 1 - pulse(ta, OUT - 0.3, OUT + 0.3, 0.3, 0.3), 1 - ramp(ta, A1 - 0.4, A1))
        if ta < CUT: return self.karte(t, ta, cam, o, fade)
        if ta >= OUT: return self.karte(t, ta, cam, o, fade, aussen=True)
        # -------------------------------------------------------------- Wohnzimmer
        cold = ramp(ta, 520.1, 522.6)
        hm.light(1.0 - 0.12 * cold, 0.7 * cold); R.begin(cam, fog=0.0)
        G = lambda a, b, k=0.42: pulse(ta, a, b, 0.35, 0.9) * k
        men = max(G(496.3, 500.6), G(500.6, 507.9, 0.30)); four = G(513.0, 517.0, 0.36); all8 = G(517.0, 520.0, 0.40)
        gl = dict(peter=G(476.9, 482.1), doris=G(482.2, 485.2), frank=G(485.2, 487.0, 0.5), andreas=G(485.8, 487.2, 0.5), guenter=G(487.2, 490.6), petra=G(490.8, 492.6),
                  sohn=G(492.8, 496.2, 0.5), baby=max(G(492.8, 494.2, 0.3), G(494.2, 496.3, 0.55)))
        for k in gl: gl[k] = max(gl[k], all8, men if k in ("peter", "guenter") else 0.0, four if k in ("peter", "doris", "guenter", "petra") else 0.0)
        pose = "leise" if 500.6 <= ta < 520.1 else "alltag"
        hm.draw(pose, gl)
        # Namen am Kopf, im Takt des Sprechers
        P = lambda a, b: pulse(ta, a, b, 0.35, 0.5); r = lambda a: ramp(ta, a, a + 0.4)
        label(o, cam, hm.head("peter"), [("PETER STRELZYK", 26, TEXT, 1), ("mid-30s", 18, TEXT_DIM, r(477.2)), ("electrician", 18, TEXT_DIM, r(478.6)), ("former air force aircraft mechanic", 18, TEXT_DIM, r(479.6))], P(476.9, 484.9))
        label(o, cam, hm.head("doris"), [("DORIS", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(482.4, 485.6), dy=30, dx=120)
        label(o, cam, hm.head("frank"), [("FRANK", 22, TEXT, 1)], P(485.3, 487.2))
        label(o, cam, hm.head("andreas"), [("ANDREAS", 22, TEXT, 1)], P(485.9, 487.2), dy=60, dx=-95)
        label(o, cam, hm.head("guenter"), [("GÜNTER WETZEL", 26, TEXT, 1), ("early 20s", 18, TEXT_DIM, r(488.0)), ("bricklayer", 18, TEXT_DIM, r(489.5))], P(487.4, 493.0))
        label(o, cam, hm.head("petra"), [("PETRA", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(490.9, 493.0), dy=110, dx=150)
        label(o, cam, hm.head("sohn"), [("THEIR TWO SONS", 20, TEXT, 1)], P(493.3, 496.2), dy=50, dx=-130)
        label(o, cam, hm.head("baby"), [("STILL A BABY", 20, AMBER, 1)], P(494.4, 496.2))
        label(o, cam, hm.head("peter", pose), [("PETER", 22, TEXT, 1)], P(497.2, 507.6)); label(o, cam, hm.head("guenter", pose), [("GÜNTER", 22, TEXT, 1)], P(497.2, 507.6))
        low = lambda s, a, col=TEXT, size=40, y=952: o.text((W / 2, y), s, "InterDisplay-Bold.otf", size, col, a, "m", 2.0)
        low("THE SAME FACTORY · FRIENDS FOR YEARS" if ta > 498.7 else "THE SAME FACTORY", P(496.6, 500.5), TEXT, 34)
        low("THE SAME THOUGHT", P(502.6, 507.8), TEXT, 40, 936)
        o.text((W / 2, 992), "ONE YOU DON'T SAY OUT LOUD IN THIS COUNTRY", "Inter-SemiBold.otf", 22, TEXT_DIM, P(505.3, 507.8), "m", 3.0)
        low("“WE WANT OUT”", P(508.3, 512.8), AMBER, 54, 930)
        o.text((W / 2, 96), "7 MARCH 1978", "InterDisplay-Bold.otf", 50, TEXT, P(510.9, 520.0), "m", 2.0)
        low("“WE'RE GOING”", P(514.8, 517.0), AMBER, 54, 930); low("ALL EIGHT OF US", P(517.2, 520.0), TEXT, 54, 930)
        o.text((W / 2, 96), "FROM THAT EVENING ON: CRIMINALS", "InterDisplay-Bold.otf", 46, RED, P(520.4, OUT - 0.2), "m", 2.0)
        low("IF ONE OF THEM LETS SOMETHING SLIP …", P(521.8, 523.7), TEXT, 30, 960)
        o.picture("a-schule", ta, 523.7, OUT - 0.1, "r", 640, 250, "IF A CHILD SAYS SOMETHING AT SCHOOL")
        o.note("Staged scene: interior and figures are generic models – not the real rooms or people; seating, clothing and who sat where are assumed", pulse(ta, CUT + 0.5, OUT - 0.3))
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

if __name__ == "__main__":
    run(Poessneck())
