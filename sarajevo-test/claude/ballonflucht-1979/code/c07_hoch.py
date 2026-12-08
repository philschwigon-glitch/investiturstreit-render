"""Die schwerste Frage (8:50-9:51 der Aufnahme): wie kommen vier Kinder ueber diese Grenze? - Nach oben.
A  Wohnzimmer: die vier Kinder leuchten auf.   B  Grenzmodell aus c04 (ohne Ende, draw3d reiht es aneinander): Sperrgebiet, Draht, Hunde, Minen.
C  Einer allein LAEUFT zum Signalzaun, Alarm (+ Bild).   D  beide Familien vor dem Streifen, das Kleinkind auf dem Arm (+ Bild).
E  die Linie steigt ueber die Grenze.          F  Wohnzimmer: die zwei Maenner und die Hubschrauber-Skizze (Motor rot, durchgestrichen).
G-K Wohnzimmer: Besuch aus dem Westen, die Zeitschrift liegt auf dem Tisch, alle schauen darauf; daneben die Heftseite
    (bunte Ballons als Modell), dann ein Ballon gross: Huelle und heisse Luft. Alles Sinnbilder, im Bild so gekennzeichnet.
Kein nacherzaehlender Text (nur Benennungen); alle Schnitte sind weiche Ueberblendungen."""
import math, sys, os
import moderngl
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I, orte
import c04_grenze as c4
from c04_grenze import Grenze, X_ZONE0, X_ZONE1, X_SIG, X_TOWER, X_DOG, X_LAST, X_MINE0, X_MINE1
from a_heim import Heim, label, blende, blatt, AM, HEFT, BLATT, TZ

A0, A1 = 529.6, 590.8
TB, TC, TD, TE, TF, TG, TH, TI, TJ, TK = 536.4, 545.0, 551.1, 555.2, 561.3, 567.0, 570.4, 572.8, 581.2, 585.3   # Einstellungen
XF = 0.4                                       # halbe Dauer der Ueberblendungen
FX, FY = X_SIG + 15.0, -30.0                   # wo die Familien stehen (im Sperrgebiet, vor dem Signalzaun)
RY = -36.0; RX0, RX1 = X_SIG + 10.6, X_SIG + 0.85   # der Einzelne: laeuft von RX0 bis an den Signalzaun
T_AN, T_ALARM = 547.9, 548.1                   # er erreicht den Draht / "most of them are caught"
INSET = (1090, 200, 1824, 690)                 # Heftseite im Bild (3:2)

def balloon(cols, seed):
    """Einfacher Heissluftballon mit senkrechten Farbbahnen (Sinnbild fuer das Ballonfest), Brennerflamme unter der Oeffnung."""
    g = Geo(); seg = 16
    th = np.linspace(0, math.pi, 15)[:-1]
    prof = [(0.9, 0.0)] + [(8.0 * math.sin(a) ** 0.85 * (1.0 if a > 1.2 else 0.55 + 0.45 * a / 1.2) + 0.2, 1.0 + 16.0 * (1 - math.cos(a)) / 2) for a in th[1:]] + [(0.05, 17.2)]
    C = np.zeros((len(prof) - 1, seg, 3), np.float32)
    for s in range(seg): C[:, s] = cols[(s // 2 + seed) % len(cols)]
    g.revolve(prof, seg, C, 0.35)
    g.box((-0.6, -0.6, -2.4), (0.6, 0.6, -1.4), (0.42, 0.30, 0.18))
    g.revolve([(0.28, -1.25), (0.20, -0.4), (0.0, 0.7)], 8, (1.0, 0.62, 0.20), 2.2)
    return g

HELI = [np.array(p, np.float32) for p in (
    [(0, 0), (1, 1.2), (3, 1.6), (4.5, 1.5), (5.2, 0.9), (9.5, 0.7), (10.2, 1.9), (10.5, 1.9), (10.2, 0.4), (5, 0), (4, -0.6), (1, -0.6), (0, 0)],
    [(-2.6, 2.3), (8.2, 2.3)], [(2.8, 1.6), (2.8, 2.3)], [(0.4, -1.2), (4.6, -1.2)], [(1.2, -0.6), (1.0, -1.2)], [(3.6, -0.6), (3.8, -1.2)],
    [(1.2, 0.5), (2.6, 1.3), (2.6, 0.5), (1.2, 0.5)],
    [(10.35 + 0.7 * math.cos(a), 1.3 + 0.7 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 17)])]

MOTOR = [(2.95, 0.15), (4.55, 0.15), (4.55, 1.3), (2.95, 1.3), (2.95, 0.15)]      # wo in der Skizze der Motor saesse

class Hoch:
    name, out, DUR = "c07-hoch", "probe-hoch.mp4", A1 - A0
    CUTS = (TB, TC, TD, TF, TG, TH, TK)            # hier wird ueberblendet
    SEG = "ABCDFGHK"                               # Einstellungen dazwischen (D laeuft in die Fahrt nach oben, H in die Heftseite)

    def __init__(self):
        self.g = g = Grenze(); self.R = R = g.R
        self.heim = Heim(R, poses=("alltag", "skizze", "heft"), besuch=True)
        # beide Familien vor dem Streifen (Blick nach Westen), Figuren wie im Zimmer; die Mutter traegt den Kleinen auf dem Arm
        self.fam = {}; self.fam_pos = []
        for key, (dx, dy, tn) in zip(("peter", "doris", "frank", "andreas", "guenter", "petra", "sohn"),
                                     ((0, 0, 0.0), (0.25, 0.75, -0.15), (-0.5, -0.85, 0.1), (0.55, 1.5, 0.0), (-0.2, 2.6, 0.0), (0.15, 3.45, 0.3), (0.6, 4.2, -0.1))):
            gg = Geo(); x, y = FX + dx, FY + dy
            if key == "petra":
                I.put(gg, I.cast(key, reach=((0.34, 0.03, 0.90), (0.43, -0.04, 1.14)), nod=0.18, turn=0.3), x, y, 0, math.pi)
                I.add(gg, I.cast("baby", sit=True, seat=0.0, legs_fwd=0.22, arms=((1.25, 0.4), (1.25, 0.4)), nod=0.3), I.place(x, y, 0, math.pi) @ I.place(0.30, 0.02, 0.93, math.pi))
            else: I.put(gg, I.cast(key, turn=tn, nod=0.04), x, y, 0, math.pi)
            self.fam[key] = R.mesh(gg); self.fam_pos.append((x, y, 0.0, 0.40 * I.CAST[key]["h"] / 1.75))
        # der Einzelne: laeuft auf den Signalzaun zu, greift in den Draht, Alarm, Haende hoch
        RC = dict(h=1.78, coat=(0.22, 0.24, 0.30), legs=(0.13, 0.14, 0.18), hair=(0.14, 0.11, 0.09))
        self.zy, gs = I.gangphasen(None, 16, "jog", **RC); self.run = [R.mesh(x) for x in gs]
        self.touch = R.mesh(I.figur(reach=((0.50, 0.10, 1.28), (0.46, -0.12, 1.05)), lean=0.10, step=0.45, **RC))
        self.caught = R.mesh(I.figur(arms=((2.75, 0.25), (2.75, 0.25)), spread=0.35, lean=-0.03, nod=-0.08, **RC))
        # Draehte des Signalzauns in kurzen Stuecken (lange Linien verschwinden, wenn ein Ende hinter der Kamera liegt)
        kurz = lambda x, zs: R.lines([np.array([[x, y, z], [x, y + 6.0, z]], np.float32) for z in zs for y in np.arange(-c4.YW, c4.YW - 1, 6.0)])
        self.zaun = kurz(X_SIG, np.linspace(0.25, 1.95, 9)); self.draht = kurz(X_SIG - 0.12, (0.25, 1.0, 1.95))
        up = [(FX, FY, 2.4 + z) for z in np.linspace(0, 150, 30)] + [(FX - 420 * u, FY, 152 + 40 * math.sin(math.pi * u)) for u in np.linspace(0.02, 1, 50)]
        self.up = R.lines(np.array(up, np.float32)); e = np.array(up[-1])
        self.up_tip = R.lines([np.array([e + (26, 0, 13), e, e + (26, 0, -13)], np.float32)])
        gg = Geo(); I.put(gg, blatt(), BLATT[0], BLATT[1], TZ, 0.15); I.limb(gg, (BLATT[0] + 0.02, BLATT[1] - 0.14, TZ + 0.011), (BLATT[0] + 0.12, BLATT[1] - 0.02, TZ + 0.011), 0.006, 0.006, (0.8, 0.6, 0.1), 6); self.sheet = R.mesh(gg)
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
        self.K = dict(
            A=[(A0, (2.9, 2.0, 1.0, 10.0, -42, 24)), (532.6, (2.2, 1.6, 0.8, 6.4, -46, 21)), (TB + XF, (1.9, 1.5, 0.75, 5.6, -50, 20))],
            B=[(TB - XF, (X_ZONE1 + 60, FY, 3, 170, 264, 11)), (538.8, (210, FY, 0, 420, 298, 27)), (TC + XF, (170, FY + 10, 0, 360, 248, 24))],
            C=[(TC - XF, (X_SIG + 5.5, RY + 0.5, 1.3, 19, -50, 9)), (T_AN, (X_SIG + 2.5, RY + 0.3, 1.3, 13, -56, 8)), (TD + XF, (X_SIG + 2.2, RY + 0.3, 1.35, 11.5, -60, 8))],
            D=[(TD - XF, (FX - 5.0, FY + 1.7, 1.0, 14.5, 260, 17)), (TE, (FX - 5.0, FY + 1.7, 1.0, 13.0, 268, 15)), (558.2, (FX - 30, FY, 30, 130, 274, 1)), (TF + XF, (FX - 110, FY - 40, 80, 330, 284, -6))],
            F=[(TF - XF, (4.05, 1.7, 1.30, 5.8, 5, 9)), (TG + XF, (4.05, 1.7, 1.32, 5.1, -4, 8))],
            G=[(TG - XF, (2.4, 2.6, 1.1, 8.4, -58, 20)), (TH + XF, (1.9, 2.9, 1.15, 6.6, -62, 17))],
            H=[(TH - XF, (4.1, 2.4, 1.0, 5.0, -36, 24)), (TI, (4.6, 2.6, 0.95, 4.6, -34, 30)), (TK + XF, (5.1, 2.95, 0.9, 4.6, -26, 38))],
            K=[(TK - XF, (4.05, 2.1, 1.05, 5.2, 7, 13)), (A1, (4.05, 2.1, 1.05, 4.3, -5, 10))])

    def seg(self, ta):
        return self.SEG[sum(ta >= c for c in self.CUTS)]

    def kam(self, ta, s):
        return campath([(t - A0, v) for t, v in self.K[s]], ta - A0)

    def cam(self, ta):
        return self.kam(ta, self.seg(ta))

    def b0(self, ta):
        """Ort des vorderen Ballons auf der Heftseite."""
        return (6 * math.sin(ta * 0.21 + self.bph[0]) + (ta - TI) * 1.2, 0.0, 4.0 * math.sin(ta * 0.33 + self.bph[0] * 2) + (ta - TI) * 0.5)

    def seite(self, ta):
        """Die Heftseite: bunte Ballons am Himmel (eigener Durchgang) -> (PIL-Bild in der Groesse des Ausschnitts, Abbildung Weltpunkt -> Bildpunkt).
        Ab TJ faehrt der Blick auf einen Ballon zu ("a bag of cloth, hot air")."""
        R = self.R; u = ramp(ta, TI, TJ + 4.0); v = ease(ramp(ta, TJ - 0.2, TJ + 2.2)); p0 = self.b0(ta)
        tg = tuple(mix(a, b, v) for a, b in zip((mix(0, 14, u), mix(60, 30, u), mix(12, 9, u)), (p0[0], 0.0, p0[2] + 7.2)))
        cam = Cam(tg, math.exp(mix(math.log(mix(120, 78, u)), math.log(44.0), v)), mix(-6, 10, u), -4.0)
        R.env.update(sunDir=(0.4, -0.5, 0.77), sunCol=(1.0, 0.95, 0.85), skyCol=(0.42, 0.50, 0.66), gndCol=(0.20, 0.20, 0.22), stars=0.0, fogCol=(0.30, 0.50, 0.78), zenith=(0.05, 0.16, 0.46))
        R.lights = []; R.hide = 0.0; R.shadow(None)
        R.begin(cam, fog=0.0004, sky=1.0); R.draw(self.desert)
        for i, m in enumerate(self.bal):
            x, y, z = self.bpos[i]; M = np.eye(4); M[:3, 3] = (x + 6 * math.sin(ta * 0.21 + self.bph[i]) + (ta - TI) * 1.2, y, z + 4.0 * math.sin(ta * 0.33 + self.bph[i] * 2) + (ta - TI) * 0.5)
            R.draw(m, M, emis=1.0)
        a = R.end(None, bloom=0.5, thr=1.1, vig=0.2)
        x0, y0, x1, y1 = INSET; w, h = (x1 - x0) * QS, (y1 - y0) * QS
        im = Image.fromarray(np.ascontiguousarray(a)); ch = im.size[1] * 0.86; cw = ch * w / h; cx, cy = im.size[0] / 2, im.size[1] / 2
        def px(p, sl=0.0):
            q = cam.px(p)
            return None if q is None else (x0 + sl + (q[0] - (W - cw / QS) / 2) * (x1 - x0) / (cw / QS), y0 + (q[1] - (H - ch / QS) / 2) * (y1 - y0) / (ch / QS))
        return im.resize((w, h), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2)), px

    # ------------------------------------------------------------------------------------------------ Grenzmodell (B, C, D)
    def grenze(self, ta, s, fade):
        R, g = self.R, self.g; cam = self.kam(ta, s); o = Overlay(cam)
        P = lambda a, b, fi=0.35, fo=0.5: pulse(ta, a, b, fi, fo)
        G = lambda a, b, k=0.5: tuple(c * k * pulse(ta, a, b, 0.3, 0.8) for c in AM)
        R.shadow(None); R.env.update(gndCol=(0.03, 0.04, 0.065), fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        g.draw3d(352.0, cam, path=False, hide=0.0)                                   # alle Kameras stehen im gerodeten Streifen: nichts auszublenden
        TL = [np.array([[1, 0, 0, 0], [0, 1, 0, k * 2 * c4.YW], [0, 0, 1, 0], [0, 0, 0, 1.0]]) for k in (-1, 1, -2, 2, -3, 3, -4, 4)]
        R.tiles = []
        if s != "C": R.draw(g.trees_s)                                               # Wald auch suedlich (c04 laesst ihn im mittleren Abschnitt weg); bei C stuende er vor der Kamera
        R.tiles = TL; R.ctx.depth_func = "<="
        if s == "B":                                                                 # die Teile leuchten im Takt auf
            for mesh, a, b, k in ((g.village, 538.5, 540.6, 0.25), (g.p_sig, 540.4, 542.6, 0.7), (g.dogs, 542.4, 543.6, 0.6), (g.towers, 542.4, 543.6, 0.3)):
                gl = G(a, b, k)
                if gl[0] > 0.003: R.draw(mesh, glow=gl)
            za = pulse(ta, 538.5, 540.6, 0.4, 0.8)
            if za > 0: R.draw(g.q_zone, lit=0, tint=(1.0, 0.62, 0.18, 1), alpha=0.16 * za)
            mg = pulse(ta, 543.4, TC + XF, 0.3, 0.6)
            if mg > 0: R.draw(g.mine_mesh, emis=2.4 * mg, tint=(0.25, 0.24, 0.22, 1 - mg))
            R.ctx.depth_func = "<"; R.line(g.alarm_wire, AMBER, 2.0, pulse(ta, 540.4, 542.8, 0.3, 0.6), 2.0)
        fl = 0.0
        if s == "C":                                                                 # Alarm: Draht und Turm rot (ruhiges Blinken)
            fl = ramp(ta, T_ALARM, T_ALARM + 0.3) * (0.62 + 0.38 * math.sin((ta - T_ALARM) * 7.0))
            R.ctx.depth_func = "<="; R.draw(g.towers, glow=(0.7 * fl, 0.08 * fl, 0.05 * fl)); R.draw(g.p_sig, glow=(0.5 * fl, 0.06 * fl, 0.04 * fl))
            R.ctx.depth_func = "<"; R.line(self.draht, AMBER, 2.0, 0.8 * (1 - ramp(ta, T_ALARM, T_ALARM + 0.3)), 1.6); R.line(self.draht, RED, 2.6, fl, 3.0)
        R.ctx.depth_func = "<"
        if s != "B": R.line(self.zaun, (0.66, 0.70, 0.78), 1.4, 0.85, 0.9)               # Nahsicht: der Zaun selbst deutlicher
        R.tiles = []; R.hide = 0.0
        if s == "C":                                                                 # einer allein, im Laufschritt
            t0 = TC - XF; x = max(RX1, RX0 - (RX0 - RX1) * (ta - t0) / (T_AN - t0)); weg = RX0 - x
            I.schatten(R, cam, [(x, RY, 0.0, 0.40)], 0.5)
            m = self.run[int(weg / self.zy * 16) % 16] if ta < T_AN else self.touch if ta < T_ALARM + 0.55 else self.caught
            ca = ramp(ta, T_ALARM, T_ALARM + 0.4)
            R.draw(m, I.place(x, RY, 0.0, math.pi), glow=tuple(mix(0.30 * c, r_, ca) for c, r_ in zip(AM, (0.75, 0.07, 0.04))))
            o.picture("a-zaun", ta, 546.5, TD - 0.3, "r", 500, 230)
        if s == "D":                                                                 # die acht
            I.schatten(R, cam, self.fam_pos, 0.5)
            kid = G(TD + 0.1, TE + 0.4, 0.55); alle = G(555.4, 560.5, 0.32)
            for key, m in self.fam.items(): R.draw(m, glow=tuple(max(0.07 * c, a, b) for c, a, b in zip(AM, kid if key == "petra" else (0, 0, 0), alle)))
            R.line(self.up, AMBER, 4.0, pulse(ta, 556.6, TF + XF, 0.3, 0.3), 2.2, to=ramp(ta, 556.8, 560.4), dash=9.0, depth=False)
            R.line(self.up_tip, AMBER, 4.0, pulse(ta, 560.3, TF + XF, 0.25, 0.3), 2.2, depth=False)
            o.picture("a-kind", ta, TD + 0.4, TE - 0.1, "r", 520, 230)
        if s == "B":                                                                 # Schrift: nur Namen der Teile
            o.tag(((X_ZONE0 + X_ZONE1) / 2, FY + 40, 4.0), "RESTRICTED ZONE", P(538.6, TC - 0.2), 70, -120, 24, AMBER, sub="5 km deep")
            for x, st, t0, col in ((X_SIG, "THE ALARM WIRE", 540.6, AMBER), (X_DOG, "THE DOGS", 542.5, TEXT), ((X_MINE0 + X_MINE1) / 2, "THE MINES", 543.5, RED)):
                o.tag((x, FY + (60 if x > X_SIG else 0), 4.0), st, P(t0, TC - 0.2), -70 if x < X_ZONE1 else 60, -150 + (60 if x == X_DOG else 0), 24, col)
        o.note("Schematic border model (composite, not to scale) · figures are generic models, their position is symbolic", P(TB + 0.6, TF - 0.5))
        return R.end(o.im if o.used else None, bloom=1.0, fade=fade)

    # ------------------------------------------------------------------------------------------------ Wohnzimmer (A, F, G, H, K)
    def zimmer(self, ta, s, fade):
        R, hm = self.R, self.heim
        page = self.seite(ta) if s == "H" and ta >= TI - 0.1 else None
        cam = self.kam(ta, s); o = Overlay(cam)
        P = lambda a, b, fi=0.35, fo=0.5: pulse(ta, a, b, fi, fo)
        room_note = "Staged scene: interior and figures are generic models – not the real rooms or people; who was present is assumed"
        if s == "A":                                                                   # die vier Kinder
            k = pulse(ta, 532.8, TB + XF, 0.5, 0.4) * 0.5
            hm.begin(cam, "alltag"); hm.draw(dict(frank=k, andreas=k, sohn=k, baby=k))
            o.note(room_note, P(A0 + 0.5, TB - 0.3))
        elif s == "F":                                                                 # Hubschrauber-Idee: Gedankenskizze ueber dem Tisch
            k = pulse(ta, TF, TG, 0.4, 0.4) * 0.26
            hm.begin(cam, "skizze", netze=[self.sheet]); hm.draw(dict(peter=k, guenter=k)); R.draw(self.sheet, emis=0.5)
            ha = pulse(ta, TF + 0.2, TG + XF, 0.4, 0.4); pr = lambda x, z: cam.px((x, 1.15, z))[:2]; kk = 0.115; hp = lambda x, z: pr(4.72 - x * kk, 2.30 + z * kk)
            a_, b_ = pr(3.20, 2.66), pr(4.90, 2.00); o.plate((a_[0], a_[1], b_[0], b_[1]), ha * 0.95, (10, 15, 25), (255, 184, 69), 10)
            for pts in HELI: o.line([hp(x, z) for x, z in pts], (255, 184, 69), 2.6, ha)
            ma = ha * ramp(ta, 563.4, 563.9)                                            # "that needs an engine": der Motor, rot
            o.line([hp(x, z) for x, z in MOTOR], RED, 3.4, ma); o.text((hp(3.75, -1.55)[0], hp(3.75, -1.55)[1]), "ENGINE", "Inter-Bold.otf", 17, RED, ma, "m", 2.5)
            xa = ha * ramp(ta, 564.9, 565.4)                                            # "you can't just buy one here"
            o.line([pr(3.32, 2.10), pr(4.78, 2.58)], RED, 4.0, xa); o.line([pr(3.32, 2.58), pr(4.78, 2.10)], RED, 4.0, xa)
            for key in ("peter", "guenter"):                                           # Gedankenpunkte vom Kopf zur Skizze
                q = cam.px(hm.head(key, "skizze")); e = cam.px((3.7 if key == "peter" else 4.4, 1.15, 2.0))
                if q and e:
                    for j in range(3): o.dot((mix(q[0], e[0], (j + 0.6) / 3.4), mix(q[1] - 16, e[1], (j + 0.6) / 3.4)), 3 + j, AMBER, 0.8 * P(TF + 0.3 + 0.1 * j, TG + XF))
            o.note(room_note + " · helicopter outline: generic sketch", P(TF + 0.4, TG - 0.3))
        elif s == "G":                                                                 # Besuch aus dem Westen in der Tuer
            hm.begin(cam, "alltag", extra=("besuch_tuer",)); hm.draw(dict(besuch_tuer=pulse(ta, 567.8, TH + XF, 0.4, 0.3) * 0.42))
            label(o, cam, hm.head("besuch_tuer"), [("GÜNTER'S SISTER-IN-LAW", 22, TEXT, 1), ("visiting from the West", 17, (170, 200, 235), 1)], P(567.9, TH - 0.1))
            o.note(room_note, P(TG - 0.2, TH + 0.2))
        else:                                                                          # H: das Heft liegt auf dem Tisch, alle schauen darauf; K: die zwei Maenner
            mk = pulse(ta, TK, A1, 0.5, 0.5) * 0.34
            hm.begin(cam, "heft", extra=("besuch_tisch",), netze=[hm.heft])
            hm.draw(dict(besuch_tisch=pulse(ta, TH, TI, 0.3, 0.8) * 0.36, peter=mk, guenter=mk))
            R.draw(hm.heft, glow=tuple(c * (0.04 + 0.16 * pulse(ta, TH, TI + 1.0, 0.3, 1.5)) for c in (1.0, 0.85, 0.6)))
            if page is not None:                                                       # die Heftseite daneben (nur Benennung der Teile, kein Satz)
                im, px = page; a = pulse(ta, TI, TK + XF, 0.5, 0.4); x0, y0, x1, y1 = INSET; sl = (1 - a) ** 2 * 50
                q = cam.px((HEFT[0], HEFT[1], TZ + 0.02))
                if q: o.line([(q[0], q[1]), (x0 + sl - 8, y1 - 60)], (236, 240, 248), 1.6, 0.6 * a); o.dot((q[0], q[1]), 4, (236, 240, 248), a)
                o.plate((x0 + sl - 9, y0 - 9, x1 + sl + 9, y1 + 9), a, (232, 228, 214), (255, 255, 255), 4)
                im = im.convert("RGBA"); im.putalpha(int(255 * a)); o.im.alpha_composite(im, (int((x0 + sl) * QS), y0 * QS)); o.used = True
                p0 = self.b0(ta); c1 = px((p0[0] - 6.0, 0.0, p0[2] + 9.5), sl); c2 = px((p0[0], 0.0, p0[2] - 0.2), sl)
                if c1 and c2:
                    a1 = a * ramp(ta, 581.5, 582.1); a2 = a * ramp(ta, 582.6, 583.2)
                    t1, t2 = (x0 + sl + 34, y0 + 150), (x1 + sl - 34, y1 - 120)
                    o.line([c1, (t1[0] + 104, t1[1] + 14)], TEXT, 2.0, a1); o.dot(c1, 4, TEXT, a1); o.text(t1, "CLOTH", "Inter-Bold.otf", 26, TEXT, a1, "l", 2.5)
                    o.line([c2, (t2[0] - 138, t2[1] + 14)], TEXT, 2.0, a2); o.dot(c2, 4, TEXT, a2); o.text(t2, "HOT AIR", "Inter-Bold.otf", 26, TEXT, a2, "r", 2.5)
                o.text((x1 + sl, y0 - 34), "balloons: generic models – not the magazine's photographs", "Inter-Medium.otf", 14, TEXT_DIM, a * 0.9, "r", 0.5)
            o.note(room_note, P(TH + 0.4, A1 - 0.4))
        return R.end(o.im if o.used else None, bloom=0.9, thr=0.9, fade=fade)

    def shot(self, ta, s, fade=1.0):
        return self.grenze(ta, s, fade) if s in "BCD" else self.zimmer(ta, s, fade)

    def frame(self, t):
        ta = t + A0; fade = min(ramp(t, 0, 0.5), 1 - ramp(ta, A1 - 0.3, A1))
        for i, c in enumerate(self.CUTS):
            if abs(ta - c) < XF: return blende(self.shot(ta, self.SEG[i], fade), self.shot(ta, self.SEG[i + 1], fade), ease(ramp(ta, c - XF, c + XF)))
        return self.shot(ta, self.seg(ta), fade)

if __name__ == "__main__":
    run(Hoch())
