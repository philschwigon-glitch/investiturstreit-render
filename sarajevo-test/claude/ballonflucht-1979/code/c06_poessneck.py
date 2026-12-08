"""Poessneck und die zwei Familien (7:26-8:50 der Aufnahme).
Teil 1: von der Deutschlandkarte ins Umland von Poessneck (Nachbarstaedte, Strassen, Grenze durchgehend), Blick nach Sueden.
        "as far out of reach as the moon": kleine Grafik Erde–Mond (35 km gegen 384.400 km).
Teil 2: zurueck in die Stadt, zwei Haeuser von oben beleuchtet (willkuerlich gewaehlt), auf eines zu; das Haus blendet weich
        in das Zimmer ueber (gleiche Blickrichtung, die Waende loesen sich auf).
Teil 3: Wohnzimmer – die vier Erwachsenen am Tisch, die Kinder im Raum; dort werden alle vorgestellt (aufleuchten, Name am Kopf).
        Kein nacherzaehlender Text: die zwei Maenner stecken die Koepfe zusammen, reden dann mit den Haenden; Zeitstrahl 7 March 1978.
Teil 4: von aussen – das Haus unter Nachbarn ("if a neighbor overhears"): Nachbarhaeuser faerben sich rot, das Licht geht aus."""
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
import zeit as Z
from a_heim import Heim, label, blende, AM

A0, A1 = 445.9, 529.6
CUT = 476.6                                    # Mitte der Ueberblendung Haus -> Wohnzimmer
OUT = 525.9                                    # Mitte der Ueberblendung Wohnzimmer -> draussen
XF = 0.45                                      # halbe Dauer der Ueberblendungen
PN = orte.PN
NEAR = (-3600.0, 4800.0, 19900.0, 27100.0)     # feines Gelaende (25 m)
HANG = {"s": 0.35, "w": -0.6}                  # Drehung der zwei Haeuser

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
        self.U = U = Umland(R, w, hole=(x0 + 30, x1 - 30, y0 + 30, y1 - 30))        # Strassen (auch die der Stadt) kommen aus umland
        # Haeuser (OSM heute): Rest / grosse Hallen ("a few factories") / Nachbarn des ersten Hauses; die zwei Grundrisse an den Hauspunkten entfallen
        rest, fab, nb = [], [], []; self.H = {}
        for k_, P in (("s", orte.HAUS_S), ("w", orte.HAUS_W)): self.H[k_] = (P[0], P[1], float(w.height(P[0], P[1])[0]))
        for ring in w.osm["haeuser"]:
            if len(ring) < 4: continue
            x, y = proj([p[0] for p in ring[:-1]], [p[1] for p in ring[:-1]]); cx, cy = x.mean(), y.mean()
            ar = 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y)))
            ds = math.hypot(cx - orte.HAUS_S[0], cy - orte.HAUS_S[1]); dw = math.hypot(cx - orte.HAUS_W[0], cy - orte.HAUS_W[1])
            if ds < 13.0 or dw < 12.0: continue
            (fab if ar > 2500 else nb if ds < 95.0 else rest).append((x, y, ds))
        self.houses, self.fab = R.mesh(houses(w, [h[:2] for h in rest])), R.mesh(houses(w, [h[:2] for h in fab], 11.0))
        nb.sort(key=lambda h: h[2]); self.nb = [R.mesh(houses(w, [h[:2]])) for h in nb]                  # Nachbarn einzeln: faerben sich nacheinander
        self.fab_pt = max(((x.mean(), y.mean()) for x, y, _ in fab), key=lambda p: -math.hypot(p[0] - px, p[1] - py)); print("Hallen:", len(fab), "Nachbarn:", len(nb), flush=True)
        self.home = {}
        for det in (False, True):                                                 # fern ohne Sprossen/Sockel (flimmert sonst), nah mit allem
            g = Geo()
            for k_ in "sw":
                x, y, z = self.H[k_]; I.put(g, I.house(lit=((0, 0), (2, 0), (1, 1)), detail=det), x, y, z - 0.3, HANG[k_], 1.25)
            self.home[det] = R.mesh(g)
        g = Geo()                                                                 # Lichtkegel von oben
        for k_ in "sw":
            x, y, z = self.H[k_]; g.revolve([(46.0, 0.0), (5.0, 330.0)], 24, (1.0, 0.80, 0.45), 1.0, center=(x, y, z + 1.0))
        self.cones = R.mesh(g)
        # Luftlinie Poessneck -> Grenze genau nach Sueden
        B = U.border_pts; i = int(np.argmin(np.abs(B[:, 0] - px) + 1e9 * (B[:, 1] > py))); self.bp = B[i]
        self.dist_km = float(py - self.bp[1]) / 1000.0; print("Poessneck -> Grenze (Sueden): %.1f km" % self.dist_km, flush=True)
        ys = np.linspace(py - 500, self.bp[1], 160); xs = np.full(160, px)
        self.way = R.lines(np.stack([xs, ys, w.height(xs, ys) + 60.0], 1))
        self.heim = Heim(R, poses=("alltag", "leise", "rede"))

    # ------------------------------------------------------------------------------------------------ Kameras
    def _haus(self, d, el=22.0, dz=3.0):
        """Kamera auf das erste Haus aus derselben Richtung wie die Zimmerkamera (Zimmer und Haus sind um HANG['s'] gedreht)."""
        sx, sy, sz = self.H["s"]; return (sx, sy, sz + dz, d, -38.0 + math.degrees(HANG["s"]) * 0.0 + 360.0, el)

    def cam_karte(self, ta):
        px, py, hp = PN[0], PN[1], self.hp; sx, sy, sz = self.H["s"]; mx, my = (sx + self.H["w"][0]) / 2, (sy + self.H["w"][1]) / 2
        if ta < (CUT + OUT) / 2:
            K = [(A0, (-40e3, 60e3, 0, 1000e3, 0, 86)), (450.8, (px, py, hp, 9000, 12, 40)), (456.0, (px, py, hp, 4200, 44, 30)),
                 (459.4, (px, py - 6000, hp, 26000, 178, 26)), (467.4, (px, py - 15000, hp, 46000, 184, 34)), (470.3, (px, py - 15500, hp, 47000, 185, 35)),
                 (473.6, (mx, my, hp, 2500, 338, 52)), (474.6, (mx, my, hp, 2350, 335, 50)), (476.0, (sx, sy, sz + 4, 230, 324, 30)), (CUT + XF, self._haus(24.0))]
        else:
            K = [(OUT - XF, self._haus(24.0)), (527.4, (sx, sy, sz + 4, 100, 330, 30)), (A1, (sx, sy, sz + 4, 135, 338, 34))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cam_zimmer(self, ta):
        K = [(CUT - XF, (2.8, 2.2, 1.2, 12.0, -38, 22)), (478.2, (3.4, 1.9, 1.05, 6.4, -44, 16)), (482.2, (3.5, 1.95, 1.05, 5.6, -50, 14)), (484.8, (3.5, 1.95, 1.05, 5.5, -50, 14)),
             (486.0, (2.7, 1.8, 0.95, 6.8, -46, 17)), (486.8, (2.7, 1.8, 0.95, 6.8, -45, 17)),
             (488.2, (4.4, 1.9, 1.05, 5.4, 34, 14)), (491.8, (4.4, 2.0, 1.05, 5.0, 27, 13)), (493.4, (1.6, 1.4, 0.7, 5.4, -44, 22)), (496.0, (1.4, 1.4, 0.75, 4.6, -52, 19)),
             (497.6, (4.05, 1.75, 1.05, 5.2, 2, 10)), (500.6, (4.05, 1.75, 1.05, 4.7, -6, 9)), (507.6, (4.05, 1.7, 1.08, 3.4, -4, 7)),
             (509.2, (4.0, 1.9, 1.12, 4.7, -20, 15)), (513.0, (4.0, 1.9, 1.12, 4.3, -30, 14)), (517.0, (3.4, 2.0, 1.0, 7.0, -46, 21)), (520.1, (2.9, 2.0, 1.0, 8.6, -42, 23)),
             (523.6, (3.1, 2.1, 1.0, 8.2, -37, 23)), (OUT + XF, (2.8, 2.2, 1.2, 12.0, -38, 22))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def cam(self, ta):
        return self.cam_zimmer(ta) if CUT <= ta < OUT else self.cam_karte(ta)

    # ------------------------------------------------------------------------------------------------ Erde – Mond
    def mond(self, o, ta):
        """'So close – and as far out of reach as the moon': 35 km gegen 384.400 km, als kleine Grafik (nicht massstaeblich gezeichnet)."""
        a = pulse(ta, 468.5, 473.3, 0.5, 0.45)
        if a <= 0.004: return
        xe, xm, y = 230, 960, 948; g = ramp(ta, 470.2, 472.0); ma = a * ramp(ta, 471.5, 472.1)
        o.plate((xe - 130, y - 78, xm + 150, y + 62), a * 0.88)
        n = 46                                                                       # gestrichelte Strecke, waechst zur Zeit von "as far out of reach"
        for i in range(n):
            u0, u1 = i / n, (i + 0.55) / n
            if u0 >= g: break
            o.line([(xe + 30 + (xm - 22 - xe - 30) * u0, y), (xe + 30 + (xm - 22 - xe - 30) * min(u1, g), y)], (200, 208, 224), 2.0, a * 0.8)
        o.dot((xe, y), 17, (70, 118, 196), a, outline=(190, 212, 245))                # Erde
        o.dot((xe - 5, y - 5), 6, (96, 150, 110), a * 0.9)
        o.line([(xe + 19, y - 13), (xe + 19, y + 13)], RED, 3.0, a)                   # die Grenze: gleich nebenan
        o.text((xe + 26, y - 62), "35 KM", "InterDisplay-Bold.otf", 30, AMBER, a, "l", 1.0)
        o.text((xe + 26, y - 30), "TO THE BORDER", "Inter-SemiBold.otf", 15, TEXT_DIM, a, "l", 2.0)
        o.dot((xm, y), 12, (226, 224, 212), ma); o.dot((xm - 4, y - 3), 3, (176, 174, 166), ma); o.dot((xm + 4, y + 4), 2.5, (182, 180, 172), ma)   # Mond
        o.text((xm + 18, y - 62), "384,400 KM", "InterDisplay-Bold.otf", 30, TEXT, ma, "r", 1.0)
        o.text((xm + 18, y - 30), "TO THE MOON", "Inter-SemiBold.otf", 15, TEXT_DIM, ma, "r", 2.0)
        o.text((xm + 138, y + 40), "not to scale", "Inter-Medium.otf", 13, TEXT_DIM, a * 0.8, "r", 0.3)

    # ------------------------------------------------------------------------------------------------ Karte / Stadt
    def karte(self, ta, cam, fade=1.0, aussen=False):
        R, U = self.R, self.U; o = Overlay(cam); d = cam.dist; ld = math.log10(max(d, 1.0)); far = ramp(ld, 4.85, 5.45)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.66, 0.78, 1.05), skyCol=(0.22, 0.27, 0.40), gndCol=(0.05, 0.06, 0.09), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        R.shadow(None); R.hide = 0.0
        hl = max(pulse(ta, 473.7, CUT + 1, 0.6, 0.4), 1.0 if aussen else 0.0)                 # die zwei Haeuser
        aus = ramp(ta, 528.5, 529.1) if aussen else 0.0                                       # "it's over": das Licht geht aus
        R.lights = [((self.H[k][0], self.H[k][1], self.H[k][2] + 26.0), 90.0, tuple(c * 2.2 * hl * (1 - 0.85 * aus) for c in orte.WARM)) for k in "sw"] if hl > 0 else []
        R.begin(cam, sky=1.0 - far)
        U.ground(); R.draw(self.t_near)
        na = 1 - ramp(ld, 4.25, 4.6)                                                         # Stadtmodell nur in der Nahsicht
        if na > 0:
            tw = pulse(ta, 449.0, 458.0, 1.0, 1.5) if not aussen else 0.0
            gl = tuple((0.10 + 0.30 * tw) * c for c in (1.0, 0.78, 0.46)); kalt = tuple(c * 0.05 for c in (1.0, 0.78, 0.46))
            R.draw(self.houses, alpha=na, glow=gl if not aussen else kalt)
            fg = pulse(ta, 452.5, 455.0, 0.4, 1.0) if not aussen else 0.0
            R.draw(self.fab, alpha=na, glow=tuple(max(g_, 0.75 * fg * c) for g_, c in zip(gl, AM)) if not aussen else (0, 0, 0))
            for i, m in enumerate(self.nb):                                                   # Nachbarn: nacheinander rot, die naechsten zuerst (ruhig, kein Pulsieren)
                rd = ramp(ta, 526.3 + 1.5 * i / len(self.nb), 527.1 + 1.5 * i / len(self.nb)) if aussen else 0.0
                R.draw(m, alpha=na, glow=tuple(mix(a_, b_, rd) for a_, b_ in zip(gl if not aussen else kalt, (0.46, 0.09, 0.06))))
        gr = ramp(ta, 456.4, 458.4)
        U.draw(cam, ta=ta, border=gr if ta < 470 else 1.0, lights=0)
        if na > 0 and (hl > 0 or aussen):
            R.draw(self.home[d < (45.0 if aussen else 75.0)], glow=tuple(c * (0.25 + 0.35 * hl) * (1 - 0.8 * aus) for c in AM), emis=1.0 - 0.9 * aus)
            if not aussen: R.draw(self.cones, lit=0, alpha=0.13 * hl * ramp(d, 700, 1800), depth_write=False)
        wy = ramp(ta, 459.6, 462.4) * (1 - ramp(ta, 470.0, 471.0))
        if wy > 0 and not aussen: R.line(self.way, AMBER, 3.6, 1 - ramp(ta, 470.0, 471.0), 2.0, to=ramp(ta, 459.6, 462.4), dash=700.0, depth=False)
        if aussen:
            o.note("Houses chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors) · red glow is symbolic", pulse(ta, OUT + 0.4, A1 - 0.5))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)
        # Schrift: nur Benennungen (Ort, Zahl)
        o.text((96, 92), "EAST GERMANY", "InterDisplay-Bold.otf", 56, TEXT, pulse(ta, A0 + 0.3, 448.4), "l", 1.0)
        o.text((96, 162), "THE SOUTH", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, A0 + 0.3, 448.4), "l", 3.0)
        la = ramp(ld, 4.9, 5.2) * pulse(ta, A0 + 0.3, 449.4, 0.5, 0.5)
        if la > 0: U.labels(o, cam, a=la, skip=("Pößneck",))
        o.tag((PN[0], PN[1], self.hp + 40), "PÖSSNECK", pulse(ta, 448.8, 471.2), 130, -110, 34, sub="20,000 people" if ta > 451.2 else None)
        if 452.0 < ta < 456.4: o.tag((self.fab_pt[0], self.fab_pt[1], self.hp + 20), "FACTORIES", pulse(ta, 452.6, 456.0), -120, 90, 20, AMBER)
        o.tag(tuple(self.bp), "THE BORDER", pulse(ta, 457.6, 471.0), -170, 70, 32, RED)
        mid = cam.px((PN[0], (PN[1] + self.bp[1]) / 2, 500)); a = pulse(ta, 460.0, 468.6)
        if mid:
            o.text((mid[0] + 26, mid[1] - 30), "ABOUT 35 KM", "InterDisplay-Bold.otf", 40, AMBER, a, "l", 1.0)
            o.text((mid[0] + 28, mid[1] + 22), "20 MILES", "Inter-SemiBold.otf", 20, TEXT, a * ramp(ta, 462.2, 462.9), "l", 2.5)
        q = cam.px((self.bp[0] + 6000, self.bp[1] - 22000, 550))
        if q:
            o.text((q[0], q[1]), "BAVARIA", "Inter-Bold.otf", 32, (150, 195, 255), pulse(ta, 465.0, 471.0), "m", 5.0)
            o.text((q[0], q[1] + 44), "WEST GERMANY", "Inter-SemiBold.otf", 21, TEXT_DIM, pulse(ta, 467.6, 471.0), "m", 4.0)
        self.mond(o, ta)
        nt = "Terrain: Mapzen terrain tiles · roads, forest: © OpenStreetMap contributors / Natural Earth (today's map) · straight-line distance to the border about %d km" % round(self.dist_km)
        if ta < 468.2: o.note(nt, pulse(ta, 449.5, 468.2))
        elif ta > 473.4: o.note("The two houses are chosen at random – not the real addresses · buildings and street layout: today's map (© OpenStreetMap contributors)", pulse(ta, 473.6, CUT + XF))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    # ------------------------------------------------------------------------------------------------ Wohnzimmer
    def zimmer(self, ta, cam, fade=1.0):
        R, hm = self.R, self.heim; o = Overlay(cam)
        cold = ramp(ta, 520.1, 522.6)                                                         # "from that evening on they're criminals": das Licht wird kuehl
        pose = "leise" if 500.3 <= ta < 508.1 else "rede" if 508.1 <= ta < 520.3 else "alltag"
        hm.begin(cam, pose, subst={k: hm.geste(k, ta) for k in ("peter", "guenter")} if pose == "rede" else None, cold=cold)
        G = lambda a, b, k=0.42: pulse(ta, a, b, 0.35, 0.9) * k
        men = max(G(496.3, 500.6), G(500.6, 507.9, 0.26)); four = G(513.0, 517.0, 0.30); all8 = G(517.0, 520.0, 0.40)
        kind = G(523.7, OUT, 0.42)                                                            # "if a child says something at school"
        gl = dict(peter=G(476.9, 482.1), doris=G(482.2, 485.2), frank=G(485.2, 487.0, 0.5), andreas=G(485.8, 487.2, 0.5), guenter=G(487.2, 490.6), petra=G(490.8, 492.6),
                  sohn=G(492.8, 496.2, 0.5), baby=max(G(492.8, 494.2, 0.3), G(494.2, 496.3, 0.55)))
        for k in gl: gl[k] = max(gl[k], all8, men if k in ("peter", "guenter") else 0.0, four if k in ("peter", "doris", "guenter", "petra") else 0.0, kind if k in ("frank", "andreas") else 0.0)
        hm.draw(gl)
        # Namen am Kopf, im Takt des Sprechers – sonst kein Text
        P = lambda a, b: pulse(ta, a, b, 0.35, 0.5); r = lambda a: ramp(ta, a, a + 0.4)
        label(o, cam, hm.head("peter"), [("PETER STRELZYK", 26, TEXT, 1), ("mid-30s", 18, TEXT_DIM, r(477.2)), ("electrician", 18, TEXT_DIM, r(478.6)), ("former air force aircraft mechanic", 18, TEXT_DIM, r(479.6))], P(477.0, 484.9))
        label(o, cam, hm.head("doris"), [("DORIS", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(482.4, 485.6), dy=30, dx=120)
        label(o, cam, hm.head("frank"), [("FRANK", 22, TEXT, 1)], P(485.3, 487.2))
        label(o, cam, hm.head("andreas"), [("ANDREAS", 22, TEXT, 1)], P(485.9, 487.2), dy=60, dx=-95)
        label(o, cam, hm.head("guenter"), [("GÜNTER WETZEL", 26, TEXT, 1), ("early 20s", 18, TEXT_DIM, r(488.0)), ("bricklayer", 18, TEXT_DIM, r(489.5))], P(487.4, 493.0))
        label(o, cam, hm.head("petra"), [("PETRA", 24, TEXT, 1), ("his wife", 17, TEXT_DIM, 1)], P(490.9, 493.0), dy=110, dx=150)
        label(o, cam, hm.head("peter", "leise"), [("PETER", 22, TEXT, 1)], P(497.0, 500.2)); label(o, cam, hm.head("guenter", "leise"), [("GÜNTER", 22, TEXT, 1)], P(497.0, 500.2))
        Z.zeitstrahl(o, ta, 510.2, 519.9, [Z.M("mauer", 510.4, TEXT_DIM)], jetzt=(Z.D["idee"], Z.TXT["idee"]), von=1961, bis=1980)
        o.picture("a-schule", ta, 523.8, OUT - 0.2, "r", 560, 230)
        o.note("Staged scene: interior and figures are generic models – not the real rooms or people; seating, clothing and who sat where are assumed", pulse(ta, CUT + 0.5, 509.8) + pulse(ta, 520.4, OUT - 0.3))
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        ta = t + A0; fade = min(ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.5, A1))
        if ta <= CUT - XF: return self.karte(ta, self.cam_karte(ta), fade)
        if ta < CUT + XF: return blende(self.karte(ta, self.cam_karte(ta)), self.zimmer(ta, self.cam_zimmer(ta)), ease(ramp(ta, CUT - XF, CUT + XF)))
        if ta <= OUT - XF: return self.zimmer(ta, self.cam_zimmer(ta), fade)
        if ta < OUT + XF: return blende(self.zimmer(ta, self.cam_zimmer(ta)), self.karte(ta, self.cam_karte(ta), aussen=True), ease(ramp(ta, OUT - XF, OUT + XF)))
        return self.karte(ta, self.cam_karte(ta), fade, aussen=True)

if __name__ == "__main__":
    run(Poessneck())
