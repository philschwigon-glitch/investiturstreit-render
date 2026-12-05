#!/usr/bin/env python3
"""Kapitel 2, erster Teil (Aufnahme F5, 125,2 bis 185,0 s): die Maenner 1 bis 5. Die Aufnahme endet hier.
Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import inset, lerp5

CAR_STOP_M = 22.0
# Tafeln: Rolle wie gesprochen; Namen stehen nur im Bild. Zweite Zeile waechst mit jedem Satz.
TITLES = ["THE CARPENTER", "THE SCHOOLBOY", "THE TYPESETTER", "A STUDENT", "GAVRILO PRINCIP"]


class SixMen(Scene):
    name = "s02-six-men"
    out = "ausgabe/kapitel/k2-six-men.mp4"
    DETAIL = (1960, 2460, 330, 560)
    WORDS = "woerter-f5-gekuerzt.json"
    SCRIPT = [
        ("So, who are these six dots?", True),                                                  # 0
        ("They've read that programme too.", True),                                             # 1
        ("Let's go down the line, the same way the car will.", True),                           # 2
        ("Right here, by the first bridge, three of them bunched up.", True),                   # 3
        ("Number one, on the city side.", True),                                                # 4
        ("A carpenter in his late twenties, the oldest of the group.", True),                   # 5
        ("He's got a bomb.", True),                                                             # 6
        ("Number two, right next to him, a schoolboy, seventeen.", True),                       # 7
        ("A bomb and a pistol.", True),                                                         # 8
        ("And number three, across the street on the riverside,\na typesetter, nineteen.", True),   # 9
        ("Another bomb.", True),                                                                # 10
        ("A bit further on, number four.", True),                                               # 11
        ("A student, eighteen.", True),                                                         # 12
        ("Then, about 200 metres down the road,\nat the next bridge, number five.", True),      # 13
        ("This one's Gavrilo Princip, nineteen.", True),                                        # 14
        ("A farmer's son.", True),                                                              # 15
        ("Two years ago, he tried to sign up as a volunteer soldier,\nand they sent him home.", True),   # 16
        ("Too small. Too weak.", True),                                                         # 17
        ("He'll say later that wherever he went,\npeople took him for a weakling.", True),      # 18
    ]
    # Sprachaufnahme "F5 Zwischenstand" (audio/); sie endet bei 185 s mitten im Kapitel
    AUDIO0, LENGTH = 124.65, 59.8
    VOICE = shifted([(125.40, 127.50), (128.22, 129.60), (130.42, 132.90), (133.52, 137.20), (137.66, 139.40), (139.82, 143.10),
             (143.50, 144.50), (145.32, 148.90), (149.46, 150.90), (151.58, 156.30), (156.88, 157.60), (158.38, 160.20),
             (160.74, 162.30), (163.10, 168.30), (168.98, 171.60), (172.12, 173.10), (173.72, 177.80), (178.34, 180.00),
             (180.78, 184.60)], 0.55, 36.6)      # Tonspur: Pause nach "past all six of them" um 0,55 s gekuerzt

    # ---------------------------------------------------------------- Zeitplan (Sekunden der Szene)
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_PULSE = (C[0] + 0.5, E[1])                   # "these six dots": alle sechs pulsieren
        self.T_SWEEP = (C[2] + 0.3, E[2] + 0.3)             # "down the line": ein Ring laeuft von West nach Ost
        self.T_NEAR = C[3] - 0.05                           # Schnitt: nah an Nr. 1 bis 4
        self.T_BRIDGE1 = (C[3] + 0.9, C[4] - 0.45)           # "first bridge"
        self.T_THREE = (WT[3][6] - 0.1, E[3] + 0.2)         # "three of them": Nr. 1 bis 3 pulsieren
        # je Mann: Zeitpunkt der Hervorhebung, Tafelfenster, Zeilen [(ab, Text)]
        self.T_MAN = [C[4], C[7], C[9] + 0.1, WT[11][4] - 0.1, WT[13][10] - 0.05]
        self.T_TAG = [(C[5], C[7] - 0.2), (WT[7][7] - 0.1, C[9] - 0.2), (WT[9][9] - 0.1, C[11] - 0.2), (C[12], C[13] - 0.2), (C[14], self.DUR + 1)]
        self.LINES = [
            [(0, "Muhamed Mehmedbašić · late twenties"), (C[6], "Muhamed Mehmedbašić · late twenties · bomb")],
            [(0, "Vaso Čubrilović · 17"), (C[8], "Vaso Čubrilović · 17 · bomb and pistol")],
            [(0, "Nedeljko Čabrinović · 19"), (C[10], "Nedeljko Čabrinović · 19 · bomb")],
            [(0, "Cvjetko Popović · 18")],
            [(0, "19"), (C[15], "19 · a farmer's son"), (C[16], "1912 · volunteers as a soldier · sent home"),
             (C[17], "“Too small. Too weak.”"), (C[18] + 1.0, "“People took me for a weakling.”")],
        ]
        self.T_WIDE = C[13] - 0.05                          # Schnitt: von Nr. 4 zu Nr. 5, Messlinie
        self.T_MEASURE = (C[13] + 0.9, C[13] + 2.1)
        self.T_BRIDGE2 = (WT[13][6], self.T_MAN[4] + 0.6)   # "at the next bridge"
        self.T_FIVE = self.T_MAN[4]                         # Schnitt: nah an Nr. 5
        self.T_BIG = (C[14], self.DUR + 1)
        self.T_M14 = (C[4] - 0.2, C[13] - 0.4)              # 3D-Einblendung: Nr. 1 bis 4 in der Menge, die Kamera wandert mit
        self.T_M5 = (self.T_FIVE + 0.7, self.DUR + 1)       # 3D-Einblendung: Nr. 5
        self.BOX = (1030, 206, 810, 520)
        # keine harten Schnitte: die Kamera faehrt hinein, wieder hinaus und zu Nr. 5
        self.CAM = [(0.0, 2300, 470, 1300), (C[2], 2330, 472, 1240), (self.T_NEAR - 0.6, 2350, 474, 1210),
                    (self.T_NEAR + 0.5, 2215, 380, 410), (C[11], 2220, 381, 395), (self.T_WIDE - 0.3, 2224, 382, 395),
                    (self.T_WIDE + 0.9, 2262, 452, 720), (self.T_FIVE - 0.5, 2272, 455, 690),
                    (self.T_FIVE + 0.8, 2452, 488, 400), (self.DUR, 2448, 490, 330)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def near(self, t):
        return self.camera(t)[2] < 500

    def glow(self, t):
        return 0.42 if self.near(t) else 1.0

    def crowd(self, t):
        return 0.7 if self.near(t) else 1.0

    def clock(self, t):
        return "", "10:00", 1.0

    def measure_line(self, w):
        return [(x, w.quay_y(x) + 30.0 / MY) for x in list(range(MEN[3][0], MEN[4][0], 10)) + [MEN[4][0]]]

    # ---------------------------------------------------------------- Bild
    def draw(self, f):
        t, z, w = f.t, f.z, f.world
        if self.near(t):
            f.z = z = min(z, 2.6)
        ma = window(t, self.T_WIDE + 0.5, self.T_FIVE - 0.1, 0.3)
        if ma > 0.01 and t > self.T_MEASURE[0]:
            ml = self.measure_line(w)
            u = smooth(*self.T_MEASURE, t)
            f.line(ml, INK, 6.0, 0.9 * ma, until=u)
            f.line(ml, TEXT, 2.5, ma, until=u)
            for q, k in ((ml[0], 1.0), (ml[-1], u)):
                if k > 0.98:
                    f.line([(q[0], q[1] - 8 / MY), (q[0], q[1] + 8 / MY)], TEXT, 2.5, ma)
            f.flush_lines()
        f.motorcade(w.s_of_x(MEN[0][0]) - CAR_STOP_M)
        age = t - self.T_BRIDGE1[0]                          # "by the first bridge": die Bruecke blinkt auf
        if 0 <= age < 1.8:
            x, y = f.scr(2169, 406)
            ph = (age / 0.9) % 1.0
            f.ring(x, y, (22 + 40 * ph) * z, 2.4, (255, 255, 255), 220 * (1 - ph))
        # Ring laeuft die Strasse hinunter
        u = (t - self.T_SWEEP[0]) / (self.T_SWEEP[1] - self.T_SWEEP[0])
        if 0 <= u <= 1:
            x, y = f.quay(2040 + (2720 - 2040) * smoother(u))
            f.ring(x, y, 20 * z, 2.6, (255, 255, 255), 230 * window(u, 0, 1, 0.12))
        pa = window(t, *self.T_PULSE, 0.3)
        p3 = window(t, *self.T_THREE, 0.2)
        big = window(t, *self.T_BIG, 0.5)
        active = [i for i in range(5) if t >= self.T_MAN[i]]
        cur = active[-1] if active else -1
        for i, (ux, off) in enumerate(MEN):
            x, y = f.quay(ux, off)
            sc = 1 + 0.35 * big if i == 4 else 1.0
            r = 14.5 * z * sc
            if pa > 0 or (p3 > 0 and i < 3):
                ph = (t * 1.2 - i * 0.08) % 1.0
                f.ring(x, y, r + 42 * z * ph, 2.2, AMBER, 190 * (1 - ph) * max(pa, p3 if i < 3 else 0))
            if i == cur:
                age = t - self.T_MAN[i]
                if age < 1.8:
                    ph = (age / 0.9) % 1.0
                    f.ring(x, y, r + 60 * z * ph, 2.6, (255, 255, 255), 230 * (1 - ph))
                f.ring(x, y, r + 5 * z, 2.2, (255, 255, 255), 230 * min(1.0, age / 0.3))
            f.man(i, x, y, 1.0, halo=1.0, scale=sc)

    def draw_top(self, f):
        t = f.t
        counter(f, [(AMBER, 1.0)] * 6, 1.0)
        fr, fn = font("Inter-Bold.otf", 21), font("Inter-Medium.otf", 21)
        for i, (t0, t1) in enumerate(self.T_TAG):
            a = window(t, t0, t1, 0.25)
            if a > 0.01:                                    # feste Stelle unten links; der Ring zeigt, wer gemeint ist
                line2 = [tx for tt, tx in self.LINES[i] if t >= tt][-1]
                card(f, "Tafel %d" % (i + 1), 470, 742, [("NO. %d · " % (i + 1) + TITLES[i], fr, TEXT_WARM, 3), (line2, fn, TEXT, 0.5)], a)
        # 3D-Einblendungen (Modell): der jeweilige Mann in der Menge
        qy = f.world.quay_y
        a = window(t, *self.T_M14, 0.35)
        if a > 0.01:
            cur = max([i for i in range(4) if t >= self.T_MAN[i]] or [0])
            xs = [MEN[0][0]] * 2 + [v for i in range(1, 4) for v in (MEN[i][0], MEN[i][0])]
            ts = [0.0, self.T_MAN[1] - 0.5] + [v for i in range(1, 4) for v in (self.T_MAN[i] + 0.5, (self.T_MAN[i + 1] - 0.5) if i < 3 else self.DUR)]
            ux = float(np.interp(t, ts, xs))
            u = (t - self.T_M14[0]) / (self.T_M14[1] - self.T_M14[0])
            inset(f, "Modell Maenner", self.BOX, a, (ux, qy(ux), 17.0 - 3 * u, 18.0 + 30 * u, 10.0), "IN THE CROWD",
                  note="Model · figures and building heights assumed", men=[(i, 1.0 if i == cur else 0.0) for i in range(4)])
        a = window(t, *self.T_M5, 0.35)
        if a > 0.01:
            u = (t - self.T_M5[0]) / (self.DUR - self.T_M5[0])
            inset(f, "Modell Nr. 5", self.BOX, a, lerp5((2374, qy(2374), 62.0, -40.0, 30.0), (2374, qy(2374), 13.5, 28.0, 9.0), min(1.0, u * 1.6)), "IN THE CROWD",
                  note="Model · figures and building heights assumed", men=[(4, 1.0)])
        if self.near(t) and t < self.T_WIDE:
            x, y = f.scr(2175, 396)
            label(f, "Bruecke 1", x + 30, y + 150, "ĆUMURIJA BRIDGE", "Inter-SemiBold.otf", 20, TEXT, window(t, *self.T_BRIDGE1, 0.3), 3, "l")
        if self.T_WIDE + 0.5 <= t < self.T_FIVE:
            ma = window(t, self.T_WIDE + 0.5, self.T_FIVE - 0.1, 0.3)
            x, y = f.quay(2260, 30.0 / MY)
            label(f, "Mass", x, y - 34, "ABOUT 200 M", "Inter-Bold.otf", 26, TEXT, ma * smooth(self.T_MEASURE[0] + 0.5, self.T_MEASURE[0] + 0.9, t), 4, check=f.cw > 650)
            x, y = f.scr(2400, 448)
            label(f, "Bruecke 2", x + 22, y + 44, "Latin Bridge", "Inter-Medium.otf", 20, TEXT_DIM, ma * smooth(self.T_BRIDGE2[0], self.T_BRIDGE2[0] + 0.3, t), 1, "l", check=f.cw > 650)


if __name__ == "__main__":
    main(SixMen())
