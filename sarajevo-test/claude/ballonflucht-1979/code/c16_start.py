"""Der Start in der Nacht zum 16. September 1979 (21:00-22:18 der Aufnahme), Fassung 2 nach Rueckmeldung 2.
Ablauf (im Takt der Mitschrift): Fahrt Poessneck -> Lichtung als gefahrene Strecke auf der Karte (Umland, Strassennetz von heute,
Wagen mit Haenger und Scheinwerfern, Moped dahinter, Bild der Insassen) -> Ankunft, Motor aus, lauschen -> die Huelle wird
ausgebreitet -> der Brenner, die Huelle richtet sich auf -> acht Menschen auf der Platte -> Karte: Grenze 10 km suedlich ->
vier Halteseile, das vierte reisst nicht ab, Brand, Loch im Stoff, Brenner wieder auf.
Welt am Startplatz aus dem Cold Open (`co.ground(d)`). Angenommen (im Bild gekennzeichnet): Fahrweg, Fahrzeuge, Figuren und
ihre Aufstellung, Lage der Seile und des Brandflecks, Art des Aufrichtens der Huelle."""
import math, sys, os
import moderngl
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
from welt import Welt
import modelle as mo, innen as I, orte, umland
from umland import Umland
from c00_cold_open import ColdOpen

A0, A1 = 1260.6, 1338.5
C_CLEAR, C_SPREAD, C_BURN, C_PLATE, C_SOUTH, C_ROPES, C_TILT = 1270.6, 1280.6, 1283.0, 1292.7, 1297.8, 1306.5, 1318.4
CUTS = (C_CLEAR, C_SPREAD, C_PLATE, C_ROPES)
AM = (1.0, 0.62, 0.18); RD = (1.0, 0.22, 0.14)
PN = orte.PN
PAL = [tuple(float(v) for v in c) for c in mo.PALETTE]
STAKE = [(-8.0, -6.0), (8.0, -6.0), (8.0, 7.0), (-8.0, 7.0)]              # Pfloecke der Halteseile (angenommen); Seil 0 haelt
CORN = [(-0.7, -0.7), (0.7, -0.7), (0.7, 0.7), (-0.7, 0.7)]
CAR = (17.0, -8.0, 2.6)                                                   # Standplatz des Wagens auf der Lichtung (angenommen), Fahrtrichtung
BURN = (2.0, -2.65, mo.MOUTH_Z + 3.0)                                     # Brandfleck an der Huelle (angenommen)

def fig(g, key, x, y, ang, z=0.0, **kw):
    f = I.cast(key, **kw); I.put(g, f, x, y, z, ang); return (x, y, z + float(f.head[2]) + 0.24)

class Start:
    name, out, DUR = "c16-start", "probe-start.mp4", A1 - A0

    def __init__(self):
        self.co = co = ColdOpen(); self.R = R = co.R; self.h0 = h0 = co.h0; self.w = w = co.w
        hz = lambda x, y: float(w.height(x, y)[0]) - h0; self.hz = hz
        self.U = U = Umland(R, w, terrain=False)
        self.pn_houses = R.mesh(Welt("poessneck").houses(7.5)); self.hp = float(w.height(PN[0], PN[1])[0])
        self.drive = U.route(orte.HAUS_S, orte.START); self.dlen = umland.length(self.drive); self.L_drive = R.lines(self.drive + np.array([0, 0, 8.0], np.float32))
        print("Fahrweg Poessneck -> Lichtung: %.1f km" % (self.dlen / 1000.0), flush=True)
        # Fahrzeuge: Wagen mit Haenger (Licht getrennt, damit es ausgehen kann), Moped mit Fahrer
        g = I.car(orte.AUTO, lights=False, people=4); I.put(g, I.trailer(), -4.05, 0); self.car = R.mesh(g)
        g = Geo()
        for sy in (-1, 1): g.sphere((2.06, sy * 0.56, 0.62), 0.09, (1.0, 0.93, 0.70), 5.0, 8, 6); g.box((-2.07, sy * 0.60 - 0.09, 0.56), (-2.05, sy * 0.60 + 0.09, 0.68), (1.0, 0.12, 0.08), 2.2)
        self.car_l = R.mesh(g); self.beam = R.mesh(I.beams())
        g = I.motorbike(); I.put(g, I.figur(sit=True, seat=0.74, arms=((1.2, 0.3), (1.2, 0.3)), lean=0.2), -0.32, 0.0); self.moped = R.mesh(g)
        g = I.motorbike(); self.moped_p = R.mesh(g)
        # ---------------- Lichtung: Figuren in drei eingefrorenen Stellungen (allgemeine Modelle, Aufstellung angenommen)
        F = lambda g, key, x, y, ang, **kw: fig(g, key, x, y, ang, z=hz(x, y), **kw)
        g = Geo()                                                                       # 1: lauschen
        self.k_peter = F(g, "peter", 12.6, -4.6, -0.7, turn=-0.5, arms=((0.08, 0.15), (1.9, 1.3)))
        F(g, "guenter", 15.2, -2.6, -0.3, turn=-0.7); F(g, "doris", 11.6, -6.6, -1.0, turn=0.6, arms=((0.6, 1.4), (0.6, 1.4)))
        F(g, "petra", 13.6, -2.2, -0.5, turn=-0.4, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", 13.78, -2.30, -0.5, z=hz(13.6, -2.2) + 0.98, sit=True, seat=0.0)
        F(g, "frank", 20.6, -4.4, -0.2, turn=0.8); F(g, "andreas", 10.6, -5.0, -0.8, turn=-0.6); F(g, "sohn", 12.9, -2.9, -0.4, turn=0.5, arms=((1.6, 0.4), (0.08, 0.15)))
        self.listen = R.mesh(g)
        g = Geo(); rr = 10.5                                                            # 2: die Huelle ausbreiten
        def rim(key, deg, kneel=False, **kw):
            a = math.radians(deg); x, y = rr * math.cos(a), rr * math.sin(a)
            return F(g, key, x, y, a + math.pi, kneel=kneel, arms=((0.75, 0.4), (0.75, 0.4)), lean=0.35 if kneel else -0.12, nod=0.2, **kw)
        rim("peter", 205); rim("guenter", 292); rim("doris", 248, True); rim("petra", 338, True); rim("andreas", 160)
        F(g, "frank", 1.75, -1.35, 2.5, arms=((0.9, 0.9), (0.9, 0.9)), lean=0.15); I.put(g, I.gas_bottle(0.8), 1.25, -1.05, hz(1.2, -1.0))
        F(g, "sohn", 13.4, -4.6, 2.9); I.put(g, I.crate(), 14.2, -4.2, hz(14.2, -4.2), 0.4); fig(g, "baby", 14.2, -4.2, 2.9, z=hz(14.2, -4.2) + 0.33, sit=True, seat=0.0)
        self.work = R.mesh(g)
        g = Geo()                                                                       # 3: Brenner an, die Huelle richtet sich auf
        F(g, "guenter", 2.25, -1.3, 2.62, arms=((2.5, 0.3), (2.5, 0.3)), nod=-0.4); F(g, "doris", -2.2, -1.4, 0.55, arms=((2.4, 0.4), (2.4, 0.4)), nod=-0.4)
        fig(g, "peter", 0.52, 0.5, -2.4, z=0.16, arms=((2.2, 0.7), (2.2, 0.7)), nod=-0.5)
        F(g, "frank", STAKE[0][0] + 0.7, STAKE[0][1] + 0.5, 0.65, kneel=True, arms=((0.9, 0.5), (0.9, 0.5))); F(g, "andreas", STAKE[1][0] - 0.7, STAKE[1][1] + 0.5, 2.5, kneel=True, arms=((0.9, 0.5), (0.9, 0.5)))
        F(g, "petra", 11.8, -5.2, 2.75, nod=-0.3, arms=((1.1, 1.2), (0.9, 1.2))); fig(g, "baby", 11.62, -5.12, 2.75, z=hz(11.8, -5.2) + 0.98, sit=True, seat=0.0); F(g, "sohn", 12.4, -4.2, 2.8, nod=-0.5)
        self.infl = R.mesh(g)
        self.frank = R.mesh(mo.people([4])); self.rest = R.mesh(mo.people([0, 1, 2, 3, 5, 6, 7]))
        self.rope = [R.lines([np.array([[c[0], c[1], 0.9], [s[0], s[1], hz(*s) + 0.05]], np.float32)]) for c, s in zip(CORN, STAKE)]
        self.rails = R.lines(mo.rails()); self.hang = R.lines(mo.ropes())
        g = Geo()
        for s in STAKE: z = hz(*s); g.box((s[0] - 0.06, s[1] - 0.06, z - 0.2), (s[0] + 0.06, s[1] + 0.06, z + 0.45), (0.5, 0.42, 0.3))
        self.stakes = R.mesh(g)
        # Naehte der Huelle (jede zweite Bahn), Ring an der Oeffnung: mehr Zeichnung am Ballon in der Nahsicht
        prof = mo.profile(); L = []
        for k in range(0, 44, 2): a = 2 * math.pi * k / 44; L.append(np.stack([prof[:, 0] * math.cos(a) * 1.004, prof[:, 0] * math.sin(a) * 1.004, prof[:, 1]], 1).astype(np.float32))
        self.seams = R.lines(L); self.mouth = R.lines([np.array([[mo.MOUTH_R * math.cos(a), mo.MOUTH_R * math.sin(a), mo.MOUTH_Z] for a in np.linspace(0, 2 * math.pi, 49)], np.float32)])
        self.mark = R.mesh(Geo().sphere((0, 0, 0), 1.0, (1, 1, 1), 1.0, 10, 6), np.zeros((40, 7), np.float32))
        self.T = np.eye(4); self.T[2, 3] = h0

    def carpos(self, ta):
        s = self.dlen * (0.012 + 0.985 * ramp(ta, A0 + 0.3, C_CLEAR + 0.6) ** 0.9); return umland.along(self.drive, s), s

    def cam(self, ta):
        h = self.h0; (c, _), _ = self.carpos(ta)
        def fol(d, az, el, side=0.24, ahead=0.10):                                     # Kamera faehrt mit; Wagen links der Mitte (rechts steht das Bild)
            a = math.radians(az); return (c[0] + d * (side * math.cos(a) + ahead * math.sin(a)), c[1] + d * (-side * math.sin(a) + ahead * math.cos(a)), c[2], d, az, el)
        def sh(x, y, z, d, az, el, k=0.20):                                             # Ballon rechts der Mitte: links bleibt dunkler Wald fuer die Schrift
            a = math.radians(az); return (x - k * d * math.cos(a), y + k * d * math.sin(a), z, d, az, el)
        K = [(A0, fol(1500, 150, 34, 0.0, 0.0)), (1263.3, fol(4200, 162, 40)), (1267.0, fol(9000, 176, 42)), (C_CLEAR, fol(13000, 182, 38, 0.20, 0.22)),
             (C_CLEAR, (14, -7, h + 1.3, 46, -42, 9)), (1273.4, (15, -7, h + 1.2, 30, -22, 7)), (1277.4, (14, -5, h + 1.2, 15, 6, 5)), (C_SPREAD, (13.6, -4.4, h + 1.3, 11, 22, 4)),
             (C_SPREAD, (1, -3, h + 1.0, 27, -74, 15)), (C_BURN, (0.5, -2.5, h + 1.2, 23, -56, 12)),
             (C_BURN, (0, -0.6, h + 1.7, 8.5, 24, 5)), (1285.4, (0, 0, h + 5, 36, 18, 6)), (1287.2, (0, 0, h + 13, 78, 28, 5)), (C_PLATE, (0, 0, h + 15, 86, 44, 3)),
             (C_PLATE, (0, 0, h + 1.2, 8.2, -60, 8)), (C_SOUTH, (0, 0, h + 1.2, 7.4, -96, 7)), (1300.6, (0, -3600, h, 7400, -172, 22)), (C_ROPES, (0, -3800, h, 7800, -176, 24)),
             (C_ROPES, sh(0, 0, h + 1.4, 26, -34, 14)), (1311.8, sh(0, 0, h + 1.2, 22, -8, 12)), (1315.4, sh(-3.5, -2.8, h + 0.9, 10.5, -26, 9, 0.12)), (C_TILT, sh(-2.6, -2.2, h + 1.0, 8.5, -14, 8, 0.12)),
             (1320.4, sh(2, 0, h + 12, 74, -8, 4)), (1322.4, sh(0.8, -0.6, h + 5.2, 19, -62, -8)), (1327.8, sh(0.8, -0.8, h + 5.4, 16, -40, -6)),
             (1330.6, sh(0.6, -0.8, h + 6.2, 15, -26, -4)), (1334.6, sh(0, 0, h + 9, 44, -10, 3)), (A1, sh(0, 0, h + 14, 70, 4, 2, 0.10))]
        cam = campath([(t - A0, v) for t, v in K], ta - A0)
        lift = self.lift(ta)
        return Cam((cam.target[0], cam.target[1], cam.target[2] + lift), cam.dist, cam.az, cam.el) if lift > 0 else cam

    def lift(self, ta):
        return 26.0 * ramp(ta, 1334.8, A1 + 2.0) ** 2 + 1.2 * ramp(ta, 1325.2, 1327.0)

    # ------------------------------------------------------------------ die Fahrt
    def f_drive(self, ta, cam, o, P, head, low, fade):
        R, co, U = self.R, self.co, self.U; d = cam.dist; ld = math.log10(d); zs = 1.0 + 1.0 * ramp(ld, 3.4, 4.0)
        R.hide = 0.0; R.lights = []; R.env.update(sunCol=(0.60, 0.72, 1.0), skyCol=(0.20, 0.25, 0.38), gndCol=(0.05, 0.06, 0.09))
        R.begin(cam, zs=zs, z0=0.0); co.ground(d); R.draw(co.houses, glow=(0.10, 0.08, 0.05)); R.draw(self.pn_houses, glow=tuple(0.24 * c for c in (1.0, 0.78, 0.46)))
        U.draw(cam, ta=ta, tint=0.0)
        (c, ang), s = self.carpos(ta)
        R.line(self.L_drive, AMBER, 3.2, 0.9, 1.7, to=s / self.dlen, depth=False)
        sc = max(d / 95.0, 1.0); M = umland.place(c[0], c[1], c[2] * zs + 0.5 * sc, ang, sc)
        R.draw(self.car, M, zs=1.0, emis=1.6, glow=(0.20, 0.20, 0.18)); R.draw(self.car_l, M, zs=1.0); R.draw(self.beam, M, zs=1.0, alpha=0.12, lit=0, depth_write=False)
        (c2, a2) = umland.along(self.drive, max(s - 13.0 * sc, 0.0)); M2 = umland.place(c2[0], c2[1], c2[2] * zs + 0.5 * sc, a2, sc)
        R.draw(self.moped, M2, zs=1.0, emis=1.6, glow=(0.16, 0.14, 0.12))
        a = P(A0 + 0.6, C_CLEAR - 0.4); U.labels(o, cam, a, big=("Pößneck",))
        o.tag((0, 0, (self.h0 + 30) * zs), "THE CLEARING", P(1266.2, C_CLEAR - 0.4), -120, -60, 26, AMBER)
        head("AROUND MIDNIGHT", P(A0 + 0.5, C_CLEAR - 0.4), "A CAR WITH A TRAILER · A MOPED BEHIND IT" if ta > 1263.4 else "THEY SET OFF", TEXT, 46)
        o.picture("e-wagen", ta, 1263.6, C_CLEAR - 0.3, "r", 720, 150, "EIGHT PEOPLE AND A BALLOON" if ta > 1266.5 else None)
        o.text((98, 92 + 46 + 14 + 44), "THEY STICK TO THE BACK ROADS", "Inter-Bold.otf", 26, AMBER, P(1268.8, C_CLEAR - 0.4), "l", 3.0)
        o.note("Route: today's road network (OSM) – the roads they actually took are not documented here · vehicles: generic models, not to scale · street layout: today's map", P(A0 + 0.6, C_CLEAR - 0.5, 0.4, 0.4))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    # ------------------------------------------------------------------ Bild
    def frame(self, t):
        R, co, h0, hz = self.R, self.co, self.h0, self.hz; ta = t + A0; cam = self.cam(ta); d = cam.dist; o = Overlay(cam); X, Y = 96, 92
        def head(s, a, sub=None, col=TEXT, size=46):
            o.text((X, Y), s, "InterDisplay-Bold.otf", size, col, a, "l", 1.0)
            if sub: o.text((X, Y + size + 14), sub, "Inter-SemiBold.otf", 21, TEXT_DIM, a, "l", 3.0)
        def low(s, a, col=TEXT, size=34, y=952):
            o.text((W / 2, y), s, "Inter-Bold.otf", size, col, a, "m", 3.0)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.35, c + 0.35, 0.35, 0.35) for c in CUTS])
        P = lambda a, b, fi=0.3, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5, col=AM: tuple(c * k * max(pulse(ta, a, b, 0.3, 0.8), 0.0) for c in col)
        R.env.update(sunDir=(-0.35, 0.45, 0.82), sunCol=(0.34, 0.44, 0.66), skyCol=(0.12, 0.16, 0.26), gndCol=(0.03, 0.04, 0.065), stars=1.0); R.tiles = []
        if ta < C_CLEAR: return self.f_drive(ta, cam, o, P, head, low, fade)
        up = lambda p: (p[0], p[1], p[2] + h0)
        flick = 0.86 + 0.14 * math.sin(ta * 23.0) * math.sin(ta * 7.3)
        fire = (ramp(ta, C_BURN, C_BURN + 0.5) if ta >= C_BURN else 0.0) * flick
        if 1328.2 < ta < 1334.8: fire *= 0.35                                           # Brenner zurueckgenommen, solange geloescht wird
        stand = ramp(ta, C_BURN + 0.4, 1290.0)
        tilt = math.radians(17.0) * ramp(ta, C_TILT + 0.1, 1320.4) * (1 - ramp(ta, 1324.7, 1326.0))
        burn = ramp(ta, 1320.4, 1322.6) * (1 - ramp(ta, 1328.4, 1330.6)); hole = ramp(ta, 1322.6, 1330.6)
        lift = self.lift(ta)
        zs = 1.0 + 1.0 * ramp(math.log10(d), 3.4, 4.0)
        R.hide = 14.0 * ramp(d, 16.0, 30.0) if d < 400 else 0.0                      # Schneise durch den Wald; in der Nahsicht aus (sonst fehlen Figuren)
        arrive = ramp(ta, C_CLEAR - 0.2, 1272.9); lamps = 1 - ramp(ta, 1273.3, 1273.7)
        cx, cy, ca = CAR; back = 24.0 * (1 - arrive); px_, py_ = cx - back * math.cos(ca), cy - back * math.sin(ca)
        Mc = self.T @ umland.place(px_, py_, hz(px_, py_), ca)
        if ta < C_SPREAD:                                                             # Mondlicht, Scheinwerfer bis der Motor aus ist
            R.lights = [((px_ + 9 * math.cos(ca), py_ + 9 * math.sin(ca), h0 + 1.5), 20.0, tuple(c * 1.6 * lamps for c in (1.0, 0.9, 0.7))), ((13.5, -4.5, h0 + 6.0), 22.0, tuple(c * (0.5 + 0.8 * ramp(ta, 1273.4, 1275.0)) for c in (0.62, 0.72, 1.0)))]
        elif ta < C_BURN: R.lights = [((2.0, -6.0, h0 + 8.0), 34.0, (0.95, 1.05, 1.4)), ((12.0, -9.0, h0 + 4.0), 16.0, (0.7, 0.78, 1.0))]
        else:
            R.lights = [((1.5, -1.5, h0 + 2.4 + lift), 14.0, (0.95, 0.72, 0.45)), ((0, 0, h0 + 4.5 + lift), 150.0, tuple(c * fire * 2.2 for c in (1.0, 0.56, 0.22))),
                        ((0, 0, h0 + 2.6 + lift), 9.0, tuple(c * fire * 1.2 for c in (1.0, 0.7, 0.4))), ((2.4, -3.2, h0 + 6.0 + lift), 30.0, tuple(c * burn * 2.4 * flick for c in (1.0, 0.45, 0.15)))]
        R.begin(cam, zs=zs, z0=0.0)
        co.ground(d)
        if d < 45000 and d > 1500:
            R.draw(co.houses); self.U.draw(cam, ta=ta, tint=0.0, border=0.0)
        if d < 6000: R.draw(co.trees, alpha=1 - ramp(d, 4500.0, 6000.0))
        # ---- Fahrzeuge
        R.draw(self.car, Mc, glow=G(C_CLEAR + 0.4, 1273.2, 0.08, (1, 1, 1)))
        if lamps > 0.01:
            R.draw(self.car_l, Mc, emis=lamps); R.draw(self.beam, Mc, alpha=0.13 * lamps, lit=0, depth_write=False)
        mx, my = 21.8 - 0.5 * back * math.cos(ca), -4.6 - 0.5 * back * math.sin(ca); R.draw(self.moped_p if arrive >= 1 else self.moped, self.T @ umland.place(mx, my, hz(mx, my), ca + 0.25))
        R.draw(self.stakes, self.T, alpha=1.0 if ta >= C_SPREAD else 0.0001)
        # ---- Menschen am Boden
        if 1273.0 <= ta < C_SPREAD: R.draw(self.listen, self.T, alpha=min(ramp(ta, 1273.0, 1273.6), 0.9999) if ta < 1273.6 else 1.0)
        elif C_SPREAD <= ta < C_BURN: R.draw(self.work, self.T)
        elif C_BURN <= ta < C_PLATE: R.draw(self.infl, self.T)
        # ---- Ballon
        Rot = np.eye(4); c_, s_ = math.cos(tilt), math.sin(tilt); Rot[0, 0], Rot[0, 2], Rot[2, 0], Rot[2, 2] = c_, s_, -s_, c_
        Tl = self.T.copy(); Tl[2, 3] += lift; M = Tl @ Rot
        if ta >= C_SPREAD:
            R.draw(co.platform, M, glow=G(C_PLATE, 1297.4, 0.4))
            if ta >= C_PLATE:
                ppl = max(pulse(ta, C_PLATE, 1297.4, 0.3, 0.8) * 0.22, 0.0)
                R.draw(self.rest, M, glow=tuple(c * ppl for c in AM))
                fr = max(P(1315.7, 1318.4), P(1324.7, 1328.0))
                R.draw(self.frank, M, glow=tuple(max(c * ppl, r * 0.55 * fr) for c, r in zip(AM, RD)))
            hgt = mix(0.035, 1.0, stand); mz = mix(0.42, mo.MOUTH_Z, ramp(stand, 0.0, 0.45))        # liegt flach am Boden, hebt sich, steht
            Me = M @ np.diag([1.0, 1.0, hgt, 1.0]); Me[:3, 3] = (M @ np.array([0, 0, mz - mo.MOUTH_Z * hgt, 1.0]))[:3]
            for e in co.env: R.draw(e, Me, emis=0.22 + 0.63 * fire * (0.4 + 0.6 * stand), glow=G(1287.2, 1290.8, 0.12))
            if fire > 0.01:
                Mf = M.copy() @ np.diag([1.0, 1.0, 0.6 + 0.4 * fire, 1.0]); Mf[:3, 3] = (M @ np.array([0, 0, 2.30 * (1 - (0.6 + 0.4 * fire)), 1.0]))[:3]
                R.draw(co.flame, Mf, emis=3.0 * fire, lit=0)
            pb = (Me @ np.array([*BURN, 1.0]))[:3]; nb = pb - (Me @ np.array([0, 0, BURN[2], 1.0]))[:3]; nb = nb / np.linalg.norm(nb)
            if burn > 0.01 or hole > 0.01:
                D = [[pb[0] - 0.80 * nb[0], pb[1] - 0.80 * nb[1], pb[2] - 0.25, 1.0 * hole + 0.05, 0.012, 0.012, 0.02]]                      # das Loch: dunkel, mit Glutrand
                for k in range(12):
                    a = k / 12.0 * 2 * math.pi; gl = (0.5 + 0.5 * math.sin(ta * 9 + k * 1.7)) * (burn + 0.25 * (1 - ramp(ta, 1330.6, 1334.0)) * hole)
                    D.append([pb[0] + 0.12 * nb[0] - nb[1] * 0.66 * hole * math.cos(a), pb[1] + 0.12 * nb[1] + nb[0] * 0.66 * hole * math.cos(a), pb[2] + 0.68 * hole * math.sin(a), 0.07 + 0.05 * gl, 2.6 * gl + 0.1, 0.9 * gl + 0.03, 0.2 * gl])
                if burn > 0.01:
                    for k in range(7): D.append([pb[0] + 0.3 * nb[0] + 0.25 * math.sin(ta * 9 + k), pb[1] + 0.3 * nb[1] + 0.5 * math.sin(k * 2.1 + ta * 5), pb[2] + 0.35 * k + 0.3 * math.sin(ta * 13 + k), (0.72 - 0.08 * k) * burn, 3.0, 1.4, 0.4])
                hd = R.hide; R.hide = 0.0; R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=1.0, lit=0); R.hide = hd
            if 1328.1 < ta < 1331.0:                                                  # Feuerloescher (Sinnbild: helle Wolke von der Platte zum Brand)
                q = P(1328.2, 1330.8, 0.3, 0.6); p0 = (M @ np.array([0.5, -0.6, 1.5, 1.0]))[:3]
                D = [[*(p0 + (pb - p0) * (k / 8.0) + np.array([0.15 * math.sin(ta * 7 + k), 0.15 * math.sin(ta * 5 + 2 * k), 0.1 * math.sin(ta * 6 + k)])), (0.16 + 0.07 * k) * q, 0.8, 0.85, 0.9] for k in range(9)]
                hd = R.hide; R.hide = 0.0; R.draw(R.instances(self.mark, np.array(D, np.float32)), emis=0.5, lit=1, alpha=0.6); R.hide = hd
            # Linien am Modell (mit Modellmatrix)
            near = 1 - ramp(d, 55.0, 110.0)
            if near > 0 and stand > 0.05:
                R.lprog["VP"].write((cam.VP @ Me).T.astype("f4").tobytes())
                R.line(self.seams, (0.10, 0.09, 0.08), 0.05, 0.55 * near * ramp(stand, 0.05, 0.5), 0.0, meters=True); R.line(self.mouth, (0.85, 0.80, 0.66), 0.07, near, 0.6, meters=True)
            R.lprog["VP"].write((cam.VP @ M).T.astype("f4").tobytes())
            R.line(self.rails, (0.85, 0.85, 0.80), 0.02, 1.0, 0.7, meters=True); R.line(self.hang, (0.75, 0.72, 0.65), 0.03, ramp(stand, 0.7, 1.0), 0.6, meters=True)
            R.lprog["VP"].write((cam.VP @ self.T).T.astype("f4").tobytes())
            hl = P(C_ROPES + 0.2, 1312.0); cut = ramp(ta, 1312.2, 1313.0); snap = ramp(ta, 1324.7, 1324.9)
            for i in range(4):
                if i == 0:
                    if snap < 1 and stand > 0.5:
                        r4 = max(P(1313.4, 1324.8, 0.3, 0.1), 0.0)
                        pc = (Rot @ np.array([CORN[0][0], CORN[0][1], 0.9, 1.0]))[:3]
                        seg = np.array([[pc[0], pc[1], pc[2]], [STAKE[0][0], STAKE[0][1], hz(*STAKE[0]) + 0.05]], np.float32)
                        if not hasattr(self, "_seg") or abs(self._tilt - tilt) > 1e-4: self._seg = R.lines([seg]); self._tilt = tilt
                        R.line(self._seg, tuple(mix(a_, b_, r4) for a_, b_ in zip((0.9, 0.86, 0.7), RD)), 0.05 + 0.03 * r4, 1.0, 0.8 + 2.0 * max(hl, r4), meters=True)
                elif cut < 1 and stand > 0.5: R.line(self.rope[i], (0.9, 0.86, 0.7), 0.05, 1.0 - cut, 0.8 + 2.0 * hl, meters=True)
            R.lprog["VP"].write(cam.VP.T.astype("f4").tobytes())
        if C_SOUTH <= ta < C_ROPES:
            R.line(co.border, RED, 3.2, ramp(ta, C_SOUTH, 1299.5), 2.4, depth=False)
            R.line(co.way, AMBER, 4.0, P(1299.0, C_ROPES), 2.0, to=ramp(ta, 1299.4, 1302.6), dash=260.0, depth=False)
        # ---- Schrift
        note = "Model · terrain: Mapzen terrain tiles · forest, roads: © OpenStreetMap contributors (today) · vehicles, figures and their positions: generic models, assumed"
        if ta < C_SPREAD:
            head("ABOUT 1 A.M.", P(C_CLEAR + 0.4, C_SPREAD - 0.4), "ENGINE OFF · THEY LISTEN, FOR MINUTES" if ta > 1273.2 else "THEY'VE REACHED THE CLEARING", TEXT, 46)
            o.picture("e-lauschen", ta, 1276.2, C_SPREAD - 0.3, "r", 640, 150, "DID ANYONE FOLLOW THEM?" if ta > 1277.5 else None)
        elif ta < C_PLATE:
            low("THEY SPREAD OUT THE BALLOON", P(C_SPREAD + 0.4, C_BURN - 0.1, 0.3, 0.2), TEXT, 34)
            low("25 METRES OF PATCHWORK · IN THE MIDDLE OF A FOREST", P(1287.3, C_PLATE - 0.4), TEXT, 34)
            note = "Model · figures and their positions are assumed · how the envelope was laid out and rose is shown schematically"
        elif ta < C_ROPES:
            low("EIGHT PEOPLE ON A STEEL PLATE", P(C_PLATE + 0.4, C_SOUTH - 0.1), TEXT, 34)
            o.tag((143, -8926, 617.0 * zs), "THE BORDER", P(1299.0, C_ROPES - 0.4), 150, -90, 32, RED, sub="about 10 km south")
            o.tag((0, 0, (h0 + 30) * zs), "THE CLEARING", P(1299.6, C_ROPES - 0.4), -150, -70, 24)
            if d > 3000: self.U.labels(o, cam, P(1300.4, C_ROPES - 0.4), only=("Naila", "Lobenstein", "Hof"))
            head("WITH THIS WIND: 20 MINUTES", P(1301.8, C_ROPES - 0.4), "IF THE BALLOON HOLDS" if ta > 1304.5 else None, AMBER, 46)
        else:
            head("FOUR ROPES HOLD IT TO THE GROUND", P(C_ROPES + 0.3, 1312.0), "ALL FOUR HAVE TO BE CUT AT THE SAME MOMENT" if ta > 1309.0 else None, TEXT, 44)
            head("THREE ROPES DROP", P(1312.2, C_TILT), "THE FOURTH DOESN'T" if ta > 1313.6 else None, TEXT, 46)
            o.tag(up(mo.head(4)), "FRANK, 15", P(1315.7, C_TILT), -110, -70, 26, RED, sub="can't get his rope cut")
            head("THE BALLOON TIPS SIDEWAYS", P(C_TILT + 0.1, 1324.5), "THE FLAME HITS THE FABRIC" if ta > 1320.4 else None, RED, 46)
            low("THE SHELL IS ON FIRE", P(1322.6, 1324.5, 0.2, 0.3), RED, 38)
            head("THE ROPE SNAPS", P(1324.7, 1328.0), "AND WHIPS FRANK ACROSS THE FACE", RED, 46)
            head("THE FIRE EXTINGUISHER", P(1328.1, 1330.5), None, TEXT, 46)
            head("THE FIRE GOES OUT", P(1330.6, 1334.7), "BUT NOW THERE'S A HOLE IN THE FABRIC" if ta > 1332.2 else None, TEXT, 46)
            head("THEY HAVE NO CHOICE", P(1334.8, A1), "THEY TURN THE BURNER BACK UP", AMBER, 46)
            note = "Model · terrain: Mapzen terrain tiles · forest: © OpenStreetMap contributors (today) · ropes, stakes, position and size of the burn: assumed"
        o.note(note, P(C_CLEAR + 0.6, A1 - 0.3, 0.4, 0.3))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

if __name__ == "__main__":
    run(Start())
