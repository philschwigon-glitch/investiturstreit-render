#!/usr/bin/env python3
"""Kapitel 3 (Aufnahme F5 komplett, 214,3 bis 305,1 s): die Kolonne kommt, sechs Versuche, die Bombe. Aufruf siehe sarajevo.py."""
import numpy as np
from sarajevo import *
from modell import inset, lerp5, sweep, man_xy

BOMB_X = 2116            # Einschlag der Bombe laut amtlichem Lageplan
RED = (232, 72, 60)
POLICE_BLUE = (120, 170, 255)


class SixChances(Scene):
    name = "s03-six-chances"
    out = "ausgabe/kapitel/k3-six-chances.mp4"
    DETAIL = (1960, 2460, 330, 560)
    WORDS = "woerter-f5-komplett-gekuerzt.json"
    SCRIPT = [
        ("A few minutes after ten, here they come.", True),                                         # 0
        ("Six cars.", True),                                                                        # 1
        ("The Archduke's in the third one.", True),                                                 # 2
        ("This one, with the roof down.", True),                                                    # 3
        ("Him and Sophie in plain view.", True),                                                    # 4
        ("Across from them sits the governor, General Potiorek.", True),                            # 5
        ("And up front, the driver. His name's Lojka.", True),                                      # 6
        ("Watch the gap.", True),                                                                   # 7
        ("Fifty metres. Twenty.", True),                                                            # 8
        ("The car's right next to number one.", True),                                              # 9
        ("And nothing. He freezes.", True),                                                         # 10
        ("He'll say later there was a policeman standing right by him.", True),                     # 11
        ("Number two, the schoolboy. Nothing.", True),                                              # 12
        ("Number three, the typesetter, knocks the cap off his bomb\nagainst a lamppost and throws.", True),   # 13
        ("Now here's the thing about that bomb.", True),                                            # 14
        ("It's on a delay. Around twelve seconds.", True),                                          # 15
        ("So watch the car.", True),                                                                # 16
        ("It hits the folded-down roof, bounces off into the road,", False),                        # 17
        ("and by the time it goes off,\nthe Archduke's car has already moved on.", True),           # 18
        ("It blows up under the car behind.", True),                                                # 19
        ("More than a dozen people hurt. Not the man it was meant for.", True),                     # 20
        ("The typesetter swallows his cyanide\nand jumps down into the river.", True),              # 21
        ("Right here.", True),                                                                      # 22
        ("The cyanide just makes him sick.", True),                                                 # 23
        ("And the river's a few inches deep. They drag him out.", True),                            # 24
        ("And now the driver puts his foot down.", True),                                           # 25
        ("Look how fast this goes.", True),                                                         # 26
        ("Past number four, past Princip, past number six.", True),                                 # 27
        ("Nobody gets a shot off.", True),                                                          # 28
        ("And that's it.", True),                                                                   # 29
        ("Six men, one street, a couple of minutes,", False),                                       # 30
        ("and the car's sitting here at the Town Hall,\nand the Archduke hasn't got a scratch on him.", True),   # 31
        ("The plan's dead.", True),                                                                 # 32
        ("It's not even half past ten.", True),                                                     # 33
    ]
    AUDIO0, LENGTH = 213.75, 90.8
    VOICE = shifted([(214.5, 217.14), (217.7, 218.4), (218.4, 220.5), (220.74, 222.0), (222.4, 224.18), (224.74, 227.68), (228.0, 230.8),
                     (231.58, 232.14), (232.66, 233.88), (234.32, 235.92), (236.8, 238.62), (239.34, 242.34), (242.96, 245.04),
                     (245.68, 250.5), (251.22, 252.82), (253.18, 255.7), (256.02, 257.0), (257.58, 260.54), (260.8, 264.42),
                     (264.84, 266.82), (267.36, 270.84), (271.34, 274.8), (275.04, 275.62), (276.16, 277.64), (278.14, 280.76),
                     (281.42, 283.34), (283.66, 284.9), (285.46, 288.24), (288.88, 290.02), (291.02, 291.8), (292.58, 295.34),
                     (295.84, 300.72), (301.28, 302.4), (303.02, 304.6)], 0.55, 36.6)

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        m = [mm[0] for mm in MEN]
        self.T_50, self.T_20 = WT[8][0], WT[8][2]
        self.T_ONE = C[9] + 0.9                               # der Wagen ist neben Nr. 1
        self.T_TWO = C[12] + 0.9
        self.T_THROW = WT[13][-1] + 0.15                      # Wurf
        self.T_HIT = WT[17][1] + 0.1                          # Bombe trifft das Verdeck
        self.T_ROAD = WT[17][5] + 0.5                         # ... und liegt auf der Strasse
        self.T_EXP = WT[19][2] + 0.1                          # Explosion unter dem Wagen dahinter
        self.T_GO = C[25] + 0.7                               # der Fahrer gibt Gas
        self.T_4, self.T_5, self.T_6 = WT[27][2] + 0.1, WT[27][4] + 0.15, WT[27][-1] + 0.1
        self.T_ARRIVE = C[29] + 0.4
        # Weg des Erzherzog-Wagens: (Zeit, x). Die Zeit ist erzaehlerisch gedehnt (die Bombe hatte rund 12 s Verzoegerung).
        self.PATH = [(0.0, 1770), (C[7], 1960), (self.T_50, m[0] - 50 / MX), (self.T_20, m[0] - 20 / MX), (self.T_ONE, m[0]),
                     (C[11], m[0] + 5), (self.T_TWO, m[1]), (self.T_THROW, 2119), (self.T_HIT, 2121.5), (self.T_ROAD, 2123.5),
                     (self.T_EXP, 2129), (self.T_EXP + 2.5, 2138), (C[21], 2140), (self.T_GO, 2141), (self.T_4, m[3]),
                     (self.T_5, m[4]), (self.T_6, m[5]), (self.T_ARRIVE, QUAY_EAST - 8), (self.DUR + 5, QUAY_EAST - 6)]
        self.T_FAIL = [C[10] + 0.2, WT[12][-1] + 0.1, C[24] + 2.0, self.T_4 + 0.25, self.T_5 + 0.25, self.T_6 + 0.25]
        self.T_POLICE = (WT[11][5] - 0.2, C[12] - 0.2)        # "a policeman standing right by him"
        self.T_JUMP = (WT[21][6], WT[21][6] + 0.9)            # Sprung in den Fluss
        self.T_OUT = (WT[24][7], WT[24][7] + 1.1)             # herausgezogen
        self.T_HALL = self.T_6 + 0.3
        self.T_CLOCK = C[33] + 0.3
        # 3D-Einblendungen
        self.T_M_CAR = (C[2] + 0.2, C[7] - 0.5)
        self.LBOX = (96, 206, 810, 520)
        self.T_M_ONE = (C[9] + 0.1, C[13] - 0.2)
        self.T_M_BOMB = (C[13] + 0.3, C[21] - 0.3)
        self.T_M_RIVER = (C[21] + 1.4, C[25] - 0.2)
        self.T_M_HALL = (C[31] + 1.1, self.DUR + 1)
        self.BOX = (1030, 206, 810, 520)
        self.CAM = [(0.0, 1900, 372, 1000), (C[2], 1790, 366, 900), (C[6], 1830, 368, 900), (C[7] - 0.45, 1840, 368, 900), (C[7] + 0.6, 2158, 393, 420),
                    (C[21], 2159, 393, 416), (self.T_GO - 0.2, 2160, 394, 416), (self.T_GO + 1.0, 2230, 440, 900),
                    (self.T_5, 2420, 485, 1050), (self.T_6 + 0.6, 2610, 532, 1100), (C[30], 2380, 480, 1380), (C[31] - 0.2, 2385, 481, 1360),
                    (C[31] + 1.0, 2960, 596, 800), (self.DUR, 2970, 598, 780)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def near(self, t):
        return self.camera(t)[2] < 560

    def glow(self, t):
        return 0.45 if self.near(t) else 1.0

    def crowd(self, t):
        return 0.7 if self.near(t) else 1.0

    def clock(self, t):
        a = abs(t - self.T_CLOCK) / 0.4
        return ("AFTER", "10:00", min(1.0, a)) if t < self.T_CLOCK else ("BEFORE", "10:30", min(1.0, a))

    def arch_x(self, t):
        """x des Wagens des Erzherzogs, aus PATH, ueber +-0,5 s geglaettet."""
        ts = [p[0] for p in self.PATH]
        xs = [p[1] for p in self.PATH]
        return float(np.mean(np.interp(np.linspace(t - 0.5, t + 0.5, 9), ts, xs)))

    def car_s(self, w, t):
        """Bogenlaenge jedes der sechs Wagen: die hinter der Bombe bleiben an der Stelle stehen."""
        sA, sE = w.s_of_x(self.arch_x(t)), w.s_of_x(self.arch_x(self.T_EXP))
        return [sA + (ARCHDUKE - i) * CAR_GAP_M if i <= ARCHDUKE else min(sA, sE) - (i - ARCHDUKE) * CAR_GAP_M for i in range(6)]

    def bomb(self, f, t):
        """Ort der Bombe in Karteneinheiten und Hoehe in Metern; None vor dem Wurf und nach der Explosion."""
        if not (self.T_THROW <= t < self.T_EXP):
            return None
        w = f.world
        m3 = man_xy(w, 2)
        ax, ay = w.along(w.s_of_x(self.arch_x(t)) - 1.2)       # Verdeck hinten am Wagen
        road = (BOMB_X, w.quay_y(BOMB_X) + 1.5)
        if t < self.T_HIT:
            k = (t - self.T_THROW) / (self.T_HIT - self.T_THROW)
            return m3[0] + (ax - m3[0]) * k, m3[1] + (ay - m3[1]) * k, 1.4 + 2.2 * math.sin(math.pi * k) + 0.4 * k
        k = min(1.0, (t - self.T_HIT) / (self.T_ROAD - self.T_HIT))
        return ax + (road[0] - ax) * k, ay + (road[1] - ay) * k, 1.8 * (1 - k) + 0.9 * math.sin(math.pi * k)

    def grey(self, i, t):
        return smooth(self.T_FAIL[i], self.T_FAIL[i] + 0.9, t)

    def man3(self, w, t):
        """Nr. 3: springt in den Fluss und wird herausgezogen (Versatz in Einheiten quer zur Strasse)."""
        j = smooth(*self.T_JUMP, t) - smooth(*self.T_OUT, t)
        return MEN[2][1] - 17.0 / MY * j

    # ---------------------------------------------------------------- Bild
    def draw(self, f):
        t, z, w = f.t, f.z, f.world
        if self.near(t):
            f.z = z = min(z, 2.6)
        C = self.C
        ss = self.car_s(w, t)
        cars = []
        for i, s in enumerate(ss):
            al = 1.0 if i <= ARCHDUKE else 1.0 - 0.45 * smooth(self.T_EXP, self.T_EXP + 1.5, t)
            x, y = f.along(s)
            cars.append((x, y))
            f.car(i, x, y, al, f.quay_angle(s))
        ax, ay = cars[ARCHDUKE]
        age = t - C[2]
        if 0 <= age < 2.6:                                   # "in the third one": Ring um den dritten Wagen
            ph = (age / 0.9) % 1.0
            f.ring(ax, ay, (18 + 40 * ph) * z, 2.6, (255, 255, 255), 230 * (1 - ph))
        # "Watch the gap": Messlinie zwischen Wagen und Nr. 1
        ga = window(t, C[7] + 0.1, self.T_ONE + 0.1, 0.25)
        if ga > 0.01 and (MEN[0][0] - self.arch_x(t)) * MX > 7:
            pts = [(x, w.quay_y(x) - 20.0 / MY) for x in np.linspace(self.arch_x(t), MEN[0][0], 12)]
            f.line(pts, INK, 6.0, 0.9 * ga)
            f.line(pts, TEXT, 2.5, ga)
            for q in (pts[0], pts[-1]):
                f.line([(q[0], q[1] - 6 / MY), (q[0], q[1] + 6 / MY)], TEXT, 2.5, ga)
            f.flush_lines()
        # Polizist neben Nr. 1 (Lage nach seiner Aussage, nicht vermessen)
        pa = window(t, *self.T_POLICE, 0.25)
        if pa > 0.01:
            x, y = f.quay(MEN[0][0] - 9, MEN[0][1])
            f.disc(x, y, 9.5 * z, INK, 255 * pa)
            f.disc(x, y, 7 * z, POLICE_BLUE, 255 * pa)
            ph = ((t - self.T_POLICE[0]) / 0.9) % 1.0
            f.ring(x, y, (10 + 26 * ph) * z, 2.2, POLICE_BLUE, 220 * pa * (1 - ph))
        # Bombe
        b = self.bomb(f, t)
        if b:
            px, py = f.scr(b[0], b[1])
            py -= b[2] * 2.2 * z
            f.glow(px, py, 26 * z, RED, 200)
            f.disc(px, py, 6.2 * z, INK)
            f.disc(px, py, 4.2 * z, RED)
        if 0 <= t - self.T_HIT < 0.5:
            k = (t - self.T_HIT) / 0.5
            f.ring(ax, ay, (16 + 30 * k) * z, 2.0, (255, 255, 255), 220 * (1 - k))
        age = t - self.T_EXP
        if 0 <= age < 2.4:
            bx, by = f.quay(BOMB_X, 1.5)
            f.glow(bx, by, (40 + 130 * min(1, age / 0.35)) * z, (255, 214, 150), 255 * max(0.0, 1 - age / 2.4) ** 1.5)
            for k0 in (0.0, 0.25, 0.5):
                a2 = age - k0
                if 0 < a2 < 1.3:
                    f.ring(bx, by, (10 + 120 * a2 / 1.3) * z, 3.0, (255, 236, 205), 230 * (1 - a2 / 1.3))
        age = t - C[22]
        if 0 <= age < 1.8:                                   # "Right here": Ring im Fluss
            x, y = f.quay(MEN[2][0], MEN[2][1] - 17.0 / MY)
            ph = (age / 0.9) % 1.0
            f.ring(x, y, (16 + 44 * ph) * z, 2.6, (255, 255, 255), 230 * (1 - ph))
        # die sechs Maenner
        tp = [self.T_ONE, self.T_TWO, self.T_THROW - 1.2, self.T_4, self.T_5, self.T_6]
        for i, (ux, off) in enumerate(MEN):
            if i == 2:
                off = self.man3(w, t)
            g = self.grey(i, t)
            x, y = f.quay(ux, off)
            colr = tuple(int(a + (b_ - a) * g) for a, b_ in zip(AMBER, GREY))
            if 0 <= t - tp[i] < 0.9:
                k = (t - tp[i]) / 0.9
                f.ring(x, y, (16 + 52 * k) * z, 2.6, AMBER if i != 2 else (255, 255, 255), 230 * (1 - k))
            f.man(i, x, y, color=colr, halo=1 - 0.85 * g)

    def draw_top(self, f):
        t, C, E, w, z = f.t, self.C, self.E, f.world, f.z
        fb, fm, fs = font("InterDisplay-Bold.otf", 46), font("Inter-Medium.otf", 21), font("Inter-Bold.otf", 21)
        counter(f, [(tuple(int(a + (b - a) * self.grey(i, t)) for a, b in zip(AMBER, GREY)), 1.0) for i in range(6)], 1.0,
                "SIX TRIES" if t < C[32] else "SIX TRIES · NONE LEFT", 1.0)
        ss = self.car_s(w, t)
        qy = w.quay_y
        # die Kolonne
        a = window(t, C[1], C[2] + 0.3, 0.25)
        if a > 0.01:
            x, y = f.along(ss[2])
            label(f, "Sechs Wagen", x, y - 46, "SIX CARS", "Inter-Bold.otf", 26, TEXT, a, 5)
        a = window(t, *self.T_M_CAR, 0.3)
        if a > 0.01:
            ux, uy = w.along(ss[ARCHDUKE])
            u = (t - self.T_M_CAR[0]) / (self.T_M_CAR[1] - self.T_M_CAR[0])
            title = ("THE THIRD CAR" if t < C[3] else "THE ROOF IS FOLDED DOWN" if t < C[4] else "FRANZ FERDINAND AND SOPHIE" if t < C[5]
                     else "FACING THEM: GENERAL POTIOREK" if t < C[6] else "AT THE WHEEL: LEOPOLD LOJKA")
            inset(f, "Modell Wagen", self.LBOX, a, (ux + 1.2, uy, 14.0 - 2.0 * u, 58.0 - 70.0 * smoother(u), 14.0), title,
                  note="Model · car and figures simplified", cars=ss, cut=[(x, qy(x), 14.0, az, 14.0) for x in (1800, 1880, 1960) for az in (58.0, 20.0, -12.0)])
        # der Abstand
        ga = window(t, C[7] + 0.1, self.T_ONE + 0.1, 0.25)
        dist = (MEN[0][0] - self.arch_x(t)) * MX
        if ga > 0.01 and dist > 7:
            x, y = f.quay((self.arch_x(t) + MEN[0][0]) / 2, -20.0 / MY)
            label(f, "Abstand", x, y + 30, "%d M" % (round(dist / 5) * 5 if dist > 12 else round(dist)), "Inter-Bold.otf", 28, TEXT, ga, 4, check=False)
        # Nr. 1 und Nr. 2: der Wagen faehrt vorbei, nichts geschieht
        a = window(t, *self.T_M_ONE, 0.3)
        if a > 0.01:
            cur = 0 if t < C[12] - 0.1 else 1
            shots = [man_xy(w, i) + (21.0, 12.0, 24.0) for i in (0, 1)]
            k = smoother((t - (C[12] - 0.1)) / 0.9)
            cam5 = tuple(p + (c - p) * k for p, c in zip(shots[0], shots[1]))
            inset(f, "Modell Vorbei", self.BOX, a, cam5, "NO. %d · THE CAR IS RIGHT THERE" % (cur + 1), note="Model · position of the policeman assumed",
                  cut=shots, cars=ss, men=[(i, 1.0 if i == cur else 0.0, self.grey(i, t)) for i in range(4)],
                  police=[(MEN[0][0] - 9, 6.6)] if t >= self.T_POLICE[0] else [])
        a = window(t, C[10] + 0.1, C[11] - 0.1, 0.25)
        card(f, "Tafel Nichts", 330, 250, [("NOTHING", fb, TEXT_WARM, 2), ("No. 1 freezes", fm, TEXT, 0.5)], a)
        a = window(t, *self.T_POLICE, 0.25)
        if a > 0.01:
            x, y = f.quay(MEN[0][0] - 9, MEN[0][1])
            label(f, "Polizist", x, y - 30 * z / 2.6 - 16, "POLICEMAN", "Inter-Bold.otf", 19, POLICE_BLUE, a, 3, check=False)
            card(f, "Tafel Polizist", 330, 250, [("“A POLICEMAN", fs, TEXT_WARM, 3), ("WAS STANDING RIGHT BY ME”", fs, TEXT_WARM, 3), ("what No. 1 says later", fm, TEXT, 0.5)], a)
        a = window(t, self.T_FAIL[1], C[13] - 0.2, 0.25)
        card(f, "Tafel Nichts 2", 330, 250, [("NOTHING", fb, TEXT_WARM, 2), ("No. 2 does not move", fm, TEXT, 0.5)], a)
        # die Bombe
        a = window(t, *self.T_M_BOMB, 0.3)
        if a > 0.01:
            b = self.bomb(f, t)
            sp = [(b[0], b[1], b[2], 0.28, RED, 1.0)] if b else []
            age = t - self.T_EXP
            if 0 <= age < 1.6:
                sp = [(BOMB_X, qy(BOMB_X) + 1.5, 0.6, 1.2 + 5.0 * min(1.0, age / 0.3), (255, 224, 170), max(0.0, 1 - age / 1.6))]
            A5, B5 = (2119, qy(2119) + 1, 30.0, 16.0, 24.0), (2119, qy(2119) + 1, 24.0, 4.0, 20.0)
            u = (t - self.T_M_BOMB[0]) / (self.T_M_BOMB[1] - self.T_M_BOMB[0])
            title = "NO. 3 THROWS" if t < C[14] else "THE BOMB: A 12-SECOND DELAY" if t < self.T_EXP else "UNDER THE CAR BEHIND"
            inset(f, "Modell Bombe", self.BOX, a, lerp5(A5, B5, u), title, note="Model · path of the bomb simplified", cut=sweep(A5, B5),
                  cars=ss, men=[(i, 1.0 if i == 2 else 0.0, self.grey(i, t)) for i in range(4)], sparks=sp)
        if self.T_THROW <= t < self.T_EXP + 0.4:              # Zuender: zaehlt erzaehlerisch von 12 auf 0
            k = (t - self.T_THROW) / (self.T_EXP - self.T_THROW)
            n = max(0, math.ceil(12 * (1 - k)))
            a = window(t, self.T_THROW, self.T_EXP + 0.4, 0.2)
            card(f, "Tafel Zuender", 330, 250, [("%d" % n, font("InterDisplay-Bold.otf", 84), RED if n <= 3 else TEXT_WARM, 2), ("SECONDS ON THE FUSE", fs, TEXT, 3), ("about 12 in all · shown slowed down", fm, TEXT_DIM, 0.5)], a)
        a = window(t, self.T_EXP + 0.6, C[21] - 0.2, 0.3)
        l2 = "but not the Archduke" if t >= self.WORDT[20][6] - 0.1 else " " * 28
        card(f, "Tafel Verletzte", 330, 250, [("MORE THAN A DOZEN HURT", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        # der Fluss
        a = window(t, *self.T_M_RIVER, 0.3)
        if a > 0.01:
            A5, B5 = (2128, qy(2128) - 12, 40.0, 150.0, 24.0), (2126, qy(2126) - 12, 30.0, 164.0, 20.0)
            u = (t - self.T_M_RIVER[0]) / (self.T_M_RIVER[1] - self.T_M_RIVER[0])
            j = smooth(*self.T_JUMP, t) - smooth(*self.T_OUT, t)
            ph = (t * 1.1) % 1.0
            sp = [(MEN[2][0], qy(MEN[2][0]) + self.man3(w, t), -3.6, 0.5 + 1.6 * ph, (220, 236, 255), 0.8 * j * (1 - ph))] if j > 0.05 else []
            inset(f, "Modell Fluss", self.BOX, a, lerp5(A5, B5, u), "THE MILJACKA · A FEW INCHES DEEP", note="Model · wall height assumed",
                  cut=sweep(A5, B5), cars=ss, sparks=sp)
        a = window(t, C[21] + 0.3, C[25] - 0.2, 0.3)
        l2 = ("jumps into the river" if t < C[23] else "the cyanide only makes him sick" if t < self.T_OUT[0] else "dragged out and arrested")
        card(f, "Tafel Nr. 3", 330, 250, [("NO. 3", fb, TEXT_WARM, 2), (l2, fm, TEXT, 0.5)], a)
        # Vollgas
        a = window(t, C[26], C[29] - 0.2, 0.25)
        card(f, "Tafel Schnell", 330, 250, [("TOO FAST", fb, TEXT_WARM, 2), ("past No. 4, No. 5 and No. 6" if t >= C[27] else " " * 30, fm, TEXT, 0.5)], a)
        a = window(t, C[30], C[32] - 0.2, 0.3)
        card(f, "Tafel Bilanz", 330, 250, [("SIX MEN · ONE STREET", fs, TEXT_WARM, 3), ("a couple of minutes", fm, TEXT, 0.5), ("the Archduke: not a scratch" if t >= self.WORDT[31][9] else " " * 30, fm, TEXT, 0.5)], a)
        a = smooth(C[32], C[32] + 0.3, t)
        card(f, "Tafel Plan", 330, 250, [("THE PLAN IS DEAD", fb, TEXT_WARM, 2), ("not even half past ten" if t >= C[33] else " " * 26, fm, TEXT, 0.5)], a)
        # Rathaus
        ha = smooth(self.T_HALL, self.T_HALL + 0.8, t) * (1 - smooth(self.T_M_HALL[0] - 0.4, self.T_M_HALL[0] - 0.1, t))
        x, y = f.scr(*TOWN_HALL)
        if ha > 0.01:
            k = 6 * f.z
            f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * ha),)))
            label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, ha, 3)
        a = window(t, *self.T_M_HALL, 0.3)
        if a > 0.01:
            A5, B5 = (2838, 612, 150.0, 30.0, 26.0), (2842, 606, 96.0, 44.0, 20.0)
            u = (t - self.T_M_HALL[0]) / (self.DUR - self.T_M_HALL[0])
            inset(f, "Modell Rathaus", self.BOX, a, lerp5(A5, B5, u), "AT THE TOWN HALL", mark=True, cut=sweep(A5, B5), cars=ss[:3])


if __name__ == "__main__":
    main(SixChances())
