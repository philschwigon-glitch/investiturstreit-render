"""Die schwerste Frage (8:50-9:51 der Aufnahme): wie kommen vier Kinder ueber diese Grenze? - Nach oben.
A  Wohnzimmer: die vier Kinder.            B  Grenzmodell aus c04 (ohne Ende, draw3d reiht es aneinander): Sperrgebiet, Draht, Hunde, Minen.
C  Einer allein am Signalzaun (+ Bild).     D  die Familie vor dem Streifen, das Kleinkind auf dem Arm (+ Bild).
E  "UP": die Linie steigt ueber die Grenze. F  Wohnzimmer: die zwei Maenner und die Hubschrauber-Idee.
G-K Wohnzimmer: Besuch aus dem Westen legt die Zeitschrift auf den Tisch, alle starren darauf; daneben laeuft die Heftseite
    (bunte Ballons als Modell), dann ein gezeichnetes Bild. Alles Sinnbilder, im Bild so gekennzeichnet."""
import math, sys, os
import moderngl
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import modelle as mo
import innen as I, orte
import c04_grenze as c4
from c04_grenze import Grenze, X_ZONE0, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_LAST, X_MINE0, X_MINE1
from a_heim import Heim, label, AM, HEFT

A0, A1 = 529.6, 590.8
TB, TC, TD, TE, TF, TG, TH, TI, TJ, TK = 536.4, 545.0, 551.1, 555.2, 561.3, 567.0, 570.4, 572.8, 581.2, 585.3   # Schnitte
FX, FY = X_ZONE1 + 9.0, -30.0                  # wo die Familie steht (im Sperrgebiet, vor dem 500-Meter-Streifen)
RX, RY = X_SIG + 2.4, -36.0                    # der Einzelne am Signalzaun
INSET = (1090, 200, 1824, 690)                 # Heftseite im Bild (3:2)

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
        self.heim = Heim(R, poses=("alltag", "skizze", "heft"), besuch=True)
        # die acht vor dem Streifen (Blick nach Westen)
        self.fam = []
        for i, (dx, dy) in enumerate(((0, 0), (0.2, 2.4), (-0.9, 1.0), (-0.8, 3.3), (-1.7, -0.6), (-1.8, 1.9), (-2.0, 3.0), (-1.05, 0.72))):
            p = mo.PEOPLE[i]; sub = Geo(); gg = Geo()
            if i == 7: mo.person(sub, 0.001, 0.0, *p[2:6], 0, z=0.62, carried=True)
            else: mo.person(sub, 0.001, 0.0, *p[2:7], z=0.0)
            mo._put(gg, sub, FX + dx, FY + dy, 0.0, math.pi)
            self.fam.append(R.mesh(gg))
        # der Einzelne: im Lauf erstarrt, kurz vor dem Signalzaun
        gg = Geo(); I.put(gg, I.figur(1.78, (0.20, 0.22, 0.26), (0.12, 0.13, 0.16), (0.14, 0.11, 0.09), arms=((0.9, 1.2), (-0.5, 1.0)), lean=0.25, step=0.95), RX, RY, 0, math.pi); self.runner = R.mesh(gg)
        up = [(FX, FY, 2.0 + z) for z in np.linspace(0, 150, 30)] + [(FX - 420 * u, FY, 152 + 40 * math.sin(math.pi * u)) for u in np.linspace(0.02, 1, 50)]
        self.up = R.lines(np.array(up, np.float32))
        # Hubschrauber als Gedankenskizze ueber dem Tisch (Ebene y = 1,15)
        k = 0.12; self.heli = R.lines([np.stack([4.78 - p[:, 0] * k, np.full(len(p), 1.15), 1.66 + p[:, 1] * k], 1) for p in HELI])
        self.cross = R.lines([np.array([[3.35, 1.15, 1.45], [4.85, 1.15, 2.0]], np.float32), np.array([[3.35, 1.15, 2.0], [4.85, 1.15, 1.45]], np.float32)])
        gg = Geo(); I.put(gg, I.paper(0.30, 0.42), 4.05, 1.68, 0.764, 0.15); I.limb(gg, (4.16, 1.60, 0.775), (4.30, 1.66, 0.775), 0.006, 0.006, (0.8, 0.6, 0.1), 6); self.sheet = R.mesh(gg)
        # Ballons fuer die Heftseite
        pal = [[(0.85, 0.20, 0.16), (0.95, 0.80, 0.25)], [(0.18, 0.42, 0.80), (0.92, 0.92, 0.90)], [(0.95, 0.50, 0.12), (0.30, 0.62, 0.36), (0.92, 0.88, 0.60)],
               [(0.62, 0.22, 0.60), (0.95, 0.75, 0.30)], [(0.85, 0.20, 0.16), (0.92, 0.92, 0.90), (0.18, 0.42, 0.80)], [(0.20, 0.62, 0.62), (0.95, 0.86, 0.40)], [(0.90, 0.36, 0.44), (0.96, 0.92, 0.86)]]
        self.bal = [R.mesh(balloon(pal[i % len(pal)], i)) for i in range(11)]
        rng = np.random.default_rng(12)
        self.bpos = [(0, 0, 0), (-34, 30, 14), (38, 55, -8), (-70, 90, -20), (75, 120, 22)] + [(rng.uniform(-150, 150), rng.uniform(100, 420), rng.uniform(-45, 70)) for _ in range(6)]
        self.bph = rng.uniform(0, 6.28, 11)
        gg = Geo(); gg.quads([[(-4000, -500, -80), (4000, -500, -80), (4000, 6000, -80), (-4000, 6000, -80)]], (0.55, 0.40, 0.28))        # Wuestenboden unter den Ballons
        for k_ in range(9): x = rng.uniform(-1500, 1500); y = rng.uniform(1500, 4500); gg.revolve([(rng.uniform(250, 500), -80), (rng.uniform(120, 200), rng.uniform(-20, 40)), (0, rng.uniform(-10, 50))], 9, (0.46, 0.30, 0.24), center=(x, y, 0), smooth=False)
        self.desert = R.mesh(gg)

    def cam(self, ta):
        K = [(A0, (2.9, 2.0, 1.0, 10.0, -42, 24)), (532.6, (2.2, 1.6, 0.8, 6.4, -46, 21)), (TB, (1.9, 1.5, 0.75, 5.6, -50, 20)),
             (TB, (X_ZONE1 + 60, FY, 3, 170, 264, 11)), (538.8, (210, FY, 0, 420, 298, 27)), (TC, (170, FY + 10, 0, 360, 248, 24)),
             (TC, (RX - 1.0, RY + 3.0, 1.1, 17, 236, 8)), (TD, (RX - 0.6, RY + 2.4, 1.1, 11.5, 248, 6)),
             (TD, (FX - 1.8, FY + 3.7, 1.25, 9.4, 250, 5)), (TE, (FX - 1.8, FY + 3.7, 1.25, 8.0, 262, 4)),
             (558.2, (FX - 30, FY - 26, 30, 130, 274, 1)), (TF, (FX - 110, FY - 70, 80, 330, 284, -6)),
             (TF, (4.05, 1.7, 1.30, 5.8, 5, 9)), (TG, (4.05, 1.7, 1.32, 5.1, -4, 8)),
             (TG, (2.4, 2.6, 1.1, 8.4, -58, 20)), (TH, (1.9, 2.9, 1.15, 6.6, -62, 17)),
             (TH, (4.1, 2.4, 1.0, 5.2, -36, 22)), (TI, (4.1, 2.35, 0.95, 4.4, -40, 25)),
             (TI, (5.0, 2.9, 0.9, 5.4, -32, 34)), (TJ, (5.2, 3.0, 0.9, 4.7, -24, 40)),
             (TJ, (3.65, 1.85, 0.85, 2.5, 147, 37)), (TK, (3.7, 1.9, 0.85, 2.25, 140, 39)),
             (TK, (4.05, 1.9, 1.05, 5.2, 7, 13)), (A1, (4.05, 1.9, 1.05, 4.3, -5, 10))]
        return campath([(t - A0, v) for t, v in K], ta - A0)

    def seite(self, ta):
        """Die Heftseite: bunte Ballons am Himmel (eigener Durchgang) -> PIL-Bild in der Groesse des Ausschnitts."""
        R = self.R; u = ramp(ta, TI, TJ + 4.0)
        cam = Cam((mix(0, 14, u), mix(60, 30, u), mix(12, 9, u)), mix(120, 78, u), mix(-6, 10, u), -4.0)
        R.env.update(sunDir=(0.4, -0.5, 0.77), sunCol=(1.0, 0.95, 0.85), skyCol=(0.42, 0.50, 0.66), gndCol=(0.20, 0.20, 0.22), stars=0.0, fogCol=(0.30, 0.50, 0.78), zenith=(0.05, 0.16, 0.46))
        R.lights = []; R.hide = 0.0
        R.begin(cam, fog=0.0004, sky=1.0); R.draw(self.desert)
        for i, m in enumerate(self.bal):
            x, y, z = self.bpos[i]; M = np.eye(4); M[:3, 3] = (x + 6 * math.sin(ta * 0.21 + self.bph[i]) + (ta - TI) * 1.2, y, z + 4.0 * math.sin(ta * 0.33 + self.bph[i] * 2) + (ta - TI) * 0.5)
            R.draw(m, M, emis=1.0)
        a = R.end(None, bloom=0.5, thr=1.1, vig=0.2)
        x0, y0, x1, y1 = INSET; w, h = (x1 - x0) * QS, (y1 - y0) * QS
        im = Image.fromarray(np.ascontiguousarray(a)); ch = im.size[1] * 0.86; cw = ch * w / h; cx, cy = im.size[0] / 2, im.size[1] / 2
        return im.resize((w, h), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))

    def frame(self, t):
        R, g, hm = self.R, self.g, self.heim; ta = t + A0; cam = self.cam(ta); o = Overlay(cam)
        fade = min([ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.4, A1)] + [1 - pulse(ta, c - 0.25, c + 0.25, 0.25, 0.25) for c in (TB, TF, TG)])
        P = lambda a, b, fi=0.35, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        low = lambda s, a, col=TEXT, size=40, y=950: o.text((W / 2, y), s, "InterDisplay-Bold.otf", size, col, a, "m", 2.0)
        top = lambda s, a, col=TEXT, size=44, y=92: o.text((W / 2, y), s, "InterDisplay-Bold.otf", size, col, a, "m", 2.0)
        room_note = "Staged scene: interior and figures are generic models – not the real rooms or people; who was present is assumed"

        if TB <= ta < TF:                                                              # ---------------- Grenzmodell
            R.env.update(gndCol=(0.03, 0.04, 0.065), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
            g.draw3d(352.0, cam, path=False, hide=7.0 if cam.dist < 60 else 0.0)
            R.tiles = []; R.draw(g.trees_s); R.tiles = [np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * c4.YW], [0, 0, 1, 0], [0, 0, 0, 1.0]]) for k in (-1, 1, -2, 2, -3, 3, -4, 4)]                                           # Wald auch suedlich (c04 laesst ihn in der Mitte weg)
            R.ctx.depth_func = "<="
            for mesh, a, b, k in ((g.village, 538.5, 540.6, 0.25), (g.p_sig, 540.4, 542.6, 0.7), (g.dogs, 542.4, 543.6, 0.6), (g.towers, 542.4, 543.6, 0.3)):
                gl = G(a, b, k)
                if gl[0] > 0.003: R.draw(mesh, glow=gl)
            za = pulse(ta, 538.5, 540.6, 0.4, 0.8)
            if za > 0: R.draw(g.q_zone, lit=0, tint=(1.0, 0.62, 0.18, 1), alpha=0.16 * za)
            mg = pulse(ta, 543.4, 545.2, 0.3, 0.8)
            if mg > 0: R.draw(g.mine_mesh, emis=2.4 * mg, tint=(0.25, 0.24, 0.22, 1 - mg))
            R.ctx.depth_func = "<"
            R.line(g.alarm_wire, AMBER, 2.0, pulse(ta, 540.4, 542.8, 0.3, 0.6), 2.0)
            if TC <= ta < TD:
                caught = ramp(ta, 548.1, 548.5); fl = caught * (0.55 + 0.45 * math.sin(ta * 16)); R.line(g.alarm_wire, RED, 2.4, fl, 3.0)
                R.ctx.depth_func = "<="; R.draw(g.towers, glow=(0.7 * fl, 0.08 * fl, 0.05 * fl)); R.draw(g.p_sig, glow=(0.5 * fl, 0.06 * fl, 0.04 * fl)); R.ctx.depth_func = "<"
            R.tiles = []
            if ta >= TD:                                                               # die acht
                kid = G(TD + 0.1, TE + 0.2, 0.6)
                for i, m in enumerate(self.fam): R.draw(m, glow=tuple(max(a, b) for a, b in zip(kid if i in (2, 7) else (0, 0, 0), G(555.4, 560.5, 0.35))))
            if TC <= ta < TD:                                                          # einer allein
                caught = ramp(ta, 548.1, 548.5); fl = caught * (0.55 + 0.45 * math.sin(ta * 16))
                R.draw(self.runner, glow=tuple(max(a, b) for a, b in zip(G(TC, 548.3, 0.35), (0.9 * caught, 0.08 * caught, 0.05 * caught))))
            R.line(self.up, AMBER, 4.0, pulse(ta, 556.6, TF, 0.3, 0.3), 2.2, to=ramp(ta, 556.8, 560.6), dash=9.0, depth=False)
            # Schrift: Namen an den Teilen statt Liste
            top("YOU'VE JUST SEEN IT FROM THE SIDE", P(TB + 0.3, 538.4), TEXT, 40)
            low("5 KM OF RESTRICTED ZONE", P(538.6, 540.5), AMBER, 34)
            for x, s, t0, t1, col in ((X_SIG, "THE ALARM WIRE", 540.6, TC - 0.2, AMBER), (X_DOG, "THE DOGS", 542.5, TC - 0.2, TEXT), ((X_MINE0 + X_MINE1) / 2, "THE MINES", 543.5, TC - 0.2, RED)):
                o.tag((x, FY + (60 if x > X_SIG else 0), 4.0), s, P(t0, t1), -70 if x < X_ZONE1 else 60, -150 + (60 if x == X_DOG else 0), 24, col)
            top("YOUNG MEN TRY IT ALONE, AT NIGHT", P(TC + 0.2, 548.0), TEXT, 40)
            top("MOST OF THEM ARE CAUGHT · SOME DIE", P(548.2, TD - 0.2), RED, 40)
            o.picture("a-zaun", ta, 546.4, TD - 0.1, "r", 600, 250)
            o.picture("a-kind", ta, TD + 0.3, TE - 0.1, "r", 640, 240, "WITH A TWO-YEAR-OLD IN YOUR ARMS")
            top("IT'S SUICIDE", P(553.3, TE - 0.1), RED, 46)
            top("ONE DIRECTION IS LEFT", P(555.5, 559.9), TEXT, 46)
            o.text((W / 2, 150), "THE ONE THE BUILDERS DIDN'T PLAN FOR", "Inter-SemiBold.otf", 22, TEXT_DIM, P(556.9, 559.9), "m", 3.0)
            q = cam.px((FX, FY, 150.0))
            if q: o.text((q[0] + 40, max(q[1] - 20, 150)), "UP", "InterDisplay-Bold.otf", 110, AMBER, pulse(ta, 560.0, TF - 0.1, 0.3, 0.3), "l", 2.0)
            o.note("Schematic border model (composite, not to scale) · figures are generic models, their position is symbolic", pulse(ta, TB + 0.6, TF - 0.3))
            return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

        # ------------------------------------------------------------------------------------ Wohnzimmer
        page = self.seite(ta) if TI - 0.1 <= ta < TJ + 0.1 else None
        hm.light(); R.begin(cam, fog=0.0)
        if ta < TB:                                                                    # A: die vier Kinder
            k = pulse(ta, 532.8, TB, 0.5, 0.3) * 0.5
            hm.draw("alltag", dict(frank=k, andreas=k, sohn=k, baby=k))
            low("THE FIRST QUESTION IS THE HARDEST", P(A0 + 0.5, 532.7), TEXT, 36)
            low("HOW DO YOU GET FOUR CHILDREN ACROSS THAT BORDER?", P(532.9, TB - 0.3), AMBER, 36)
            o.note(room_note, P(A0 + 0.5, TB - 0.3))
        elif ta < TG:                                                                  # F: Hubschrauber-Idee
            k = pulse(ta, TF, TG, 0.4, 0.4) * 0.28
            hm.draw("skizze", dict(peter=k, guenter=k)); R.draw(self.sheet, glow=tuple(c * 0.3 for c in AM))
            no = ramp(ta, 563.4, 564.4); col = (1.0, 0.72 - 0.5 * no, 0.27 - 0.1 * no)
            ha = pulse(ta, TF + 0.3, TG - 0.2, 0.4, 0.4); pr = lambda x, z: cam.px((x, 1.15, z))[:2]
            a_, b_ = pr(3.20, 2.66), pr(4.90, 2.02); o.plate((a_[0], a_[1], b_[0], b_[1]), ha * 0.95, (10, 15, 25), tuple(int(255 * c) for c in col), 10)
            hc = tuple(int(255 * c) for c in col); kk = 0.115
            for pts in HELI: o.line([pr(4.72 - x * kk, 2.30 + z * kk) for x, z in pts], hc, 2.6, ha)
            xa = pulse(ta, 564.9, TG - 0.2, 0.3, 0.4)
            o.line([pr(3.32, 2.10), pr(4.78, 2.58)], RED, 4.0, xa); o.line([pr(3.32, 2.58), pr(4.78, 2.10)], RED, 4.0, xa)
            for key in ("peter", "guenter"):                                           # Gedankenpunkte vom Kopf zur Skizze
                q = cam.px(hm.head(key, "skizze")); e = cam.px((3.7 if key == "peter" else 4.4, 1.15, 2.0))
                if q and e:
                    for j in range(3): o.dot((mix(q[0], e[0], (j + 0.6) / 3.4), mix(q[1] - 16, e[1], (j + 0.6) / 3.4)), 3 + j, AMBER, 0.8 * P(TF + 0.3 + 0.1 * j, TG - 0.2))
            low("FIRST IDEA: A HELICOPTER", P(TF + 0.4, 563.3), AMBER, 40)
            low("BUT THAT NEEDS AN ENGINE" if ta < 564.9 else "BUT THAT NEEDS AN ENGINE · AND YOU CAN'T JUST BUY ONE HERE", P(563.5, TG - 0.2), RED, 34)
            o.note(room_note + " · helicopter outline: generic sketch", P(TF + 0.4, TG - 0.3))
        else:                                                                          # G-K: Besuch und Zeitschrift
            there = ta >= TH
            gl = {}
            if ta < TH: gl["besuch_tuer"] = pulse(ta, 567.8, TH, 0.4, 0.3) * 0.45
            else:
                gl["besuch_tisch"] = pulse(ta, TH, TI, 0.3, 0.8) * 0.4; mk = pulse(ta, TK, A1, 0.5, 0.5) * 0.34; gl["peter"] = gl["guenter"] = mk
            hm.draw("heft" if there else "alltag", gl, extra=("besuch_tisch",) if there else ("besuch_tuer",))
            if there: R.draw(hm.heft, glow=tuple(c * (0.05 + 0.22 * pulse(ta, TH, TI + 1.0, 0.3, 1.5)) for c in (1.0, 0.85, 0.6)), emis=0.55)
            label(o, cam, hm.head("besuch_tuer"), [("GÜNTER'S SISTER-IN-LAW", 22, TEXT, 1), ("visiting from the West", 17, (170, 200, 235), 1)], P(567.9, TH - 0.1))
            low("…AND SHE BRINGS A MAGAZINE", P(TH + 0.2, TI - 0.1), TEXT, 40)
            if page is not None:                                                       # die Heftseite daneben
                a = pulse(ta, TI, TJ, 0.5, 0.4); x0, y0, x1, y1 = INSET; sl = (1 - a) ** 2 * 50
                q = cam.px((HEFT[0], HEFT[1], 0.78))
                if q: o.line([(q[0], q[1]), (x0 + sl - 8, y1 - 60)], (236, 240, 248), 1.6, 0.6 * a); o.dot((q[0], q[1]), 4, (236, 240, 248), a)
                o.plate((x0 + sl - 9, y0 - 9, x1 + sl + 9, y1 + 9), a, (232, 228, 214), (255, 255, 255), 4)
                im = page.convert("RGBA"); im.putalpha(int(255 * a)); o.im.alpha_composite(im, (int((x0 + sl) * QS), y0 * QS)); o.used = True
                o.text((x0 + sl, y1 + 26), "A BALLOON FESTIVAL IN AMERICA", "Inter-Bold.otf", 26, TEXT, a * ramp(ta, 573.4, 574.0), "l", 2.5)
                o.text((x0 + sl, y1 + 66), "hot-air balloons · bright colours · drifting across the sky", "Inter-Medium.otf", 20, TEXT_DIM, a * ramp(ta, 576.8, 577.6), "l", 0.5)
                o.text((x1 + sl, y0 - 34), "balloons: generic models – not the magazine's photographs", "Inter-Medium.otf", 14, TEXT_DIM, a * 0.9, "r", 0.5)
            o.picture("a-heft", ta, TJ + 0.1, TK - 0.05, "r", 640, 170, "A BAG OF CLOTH · HOT AIR" if ta < 583.7 else "A BAG OF CLOTH · HOT AIR · THAT'S ALL IT IS")
            low("NEITHER OF THEM HAS EVER SEEN A BALLOON UP CLOSE", P(TK + 0.3, A1 - 0.2), TEXT, 30, 884)
            low("“HOW HARD CAN IT BE?”", P(588.2, A1 - 0.2), AMBER, 54, 940)
            o.note(room_note, P(TG + 0.4, A1 - 0.3))
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

if __name__ == "__main__":
    run(Hoch())
