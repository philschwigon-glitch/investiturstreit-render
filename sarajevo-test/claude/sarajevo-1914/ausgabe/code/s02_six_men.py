#!/usr/bin/env python3
"""Kapitel 2, erster Teil (Aufnahme F5, 125,2 bis 185,0 s): die Maenner 1 bis 5. Die Aufnahme endet hier.
Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import inset, lerp5, sweep, picture, man_xy

CAR_STOP_M = 22.0
# Tafeln: Rolle wie gesprochen; Namen stehen nur im Bild. Zweite Zeile waechst mit jedem Satz.
TITLES = ["THE CARPENTER", "THE SCHOOLBOY", "THE TYPESETTER", "A STUDENT", "GAVRILO PRINCIP"]
NAMES = ["Mehmedbašić", "Čubrilović", "Čabrinović", "Popović", "Princip"]
# Portraets: bei Higgsfield aus gemeinfreien Fotografien nachgezeichnet (siehe quellen/QUELLEN.md)
PORTRAITS = ["bilder/portraet-1-mehmedbasic.png", "bilder/portraet-2-cubrilovic.png", "bilder/portraet-3-cabrinovic.png", "bilder/portraet-4-popovic.png", "bilder/portraet-5-princip.png"]


class SixMen(Scene):
    name = "s02-six-men"
    out = "ausgabe/kapitel/k2-six-men.mp4"
    DETAIL = (1960, 2460, 330, 560)
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("So, who are these six dots?", True),                                                  # 0
        ("They know that route too.", True),                                             # 1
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
    AUDIO0, LENGTH = 180.30, 59.50
    VOICE = [(180.76, 182.68), (183.34, 184.42), (185.20, 187.30), (188.12, 191.38), (192.08, 193.60), (194.02, 197.10), (197.68, 198.48), (199.52, 203.04), (203.50, 204.78), (205.60, 210.22), (210.68, 211.48), (212.18, 214.12), (214.58, 216.24), (217.26, 222.62), (223.38, 226.26), (226.78, 227.58), (228.48, 232.62), (233.18, 234.96), (235.82, 239.58)]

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
            [(0, "19"), (C[15], "19 · a farmer's son"), (C[16], "1912 · volunteers · sent home"),
             (C[17], "“Too small. Too weak.”"), (C[18] + 1.0, "“People took me for a weakling.”")],
        ]
        self.T_WIDE = C[13] - 0.05                          # Schnitt: von Nr. 4 zu Nr. 5, Messlinie
        self.T_MEASURE = (C[13] + 0.9, C[13] + 2.1)
        self.T_BRIDGE2 = (WT[13][6], self.T_MAN[4] + 0.6)   # "at the next bridge"
        self.T_FIVE = self.T_MAN[4]                         # Schnitt: nah an Nr. 5
        self.T_BIG = (C[14], self.DUR + 1)
        self.T_M14 = (C[4] - 0.2, C[13] - 0.4)              # 3D-Einblendung: Nr. 1 bis 4 in der Menge, die Kamera wandert mit
        self.T_M5 = (self.T_FIVE + 0.5, self.DUR + 1)       # 3D-Einblendung: Nr. 5
        self.T_FACE = (C[16] + 1.6, self.DUR + 1)            # sein Gesicht gross, ab "sign up as a volunteer"
        self.BOX = (1030, 206, 810, 520)
        # keine harten Schnitte: die Kamera faehrt hinein, wieder hinaus und zu Nr. 5
        self.CAM = [(0.0, 2300, 470, 1300), (C[2], 2330, 472, 1240), (self.T_NEAR - 0.6, 2350, 474, 1210),
                    (self.T_NEAR + 0.5, 2215, 380, 410), (C[11], 2220, 381, 395), (self.T_WIDE - 0.3, 2224, 382, 395),
                    (self.T_WIDE + 0.9, 2262, 472, 720), (self.T_FIVE - 0.5, 2272, 474, 690),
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
            dim = 0.0
            if i == 3:                                      # "three of them": Nr. 4 tritt zurueck, bis sie an der Reihe ist
                # Nr. 4 erscheint erst, wenn von ihr die Rede ist: bis dahin stehen nur die drei im Bild
                if self.T_NEAR <= t < self.T_MAN[3] - 0.35:
                    continue
                dim = 0.0
            f.man(i, x, y, 1.0, color=AMBER, alpha=smooth(self.T_MAN[3] - 0.35, self.T_MAN[3], t) if i == 3 and t >= self.T_NEAR else 1.0, scale=sc)
        if p3 > 0.01:                                       # Abstand der drei zur ersten Bruecke
            m0, m1 = (MEN[2][0] + 9, w.quay_y(MEN[2][0] + 9) - 5.5 / MY), (2172, w.quay_y(2172) - 5.5 / MY)
            f.line([m0, m1], INK, 6.0, 0.8 * p3)
            f.line([m0, m1], TEXT, 2.5, p3, dash=(7, 6))
            f.flush_lines()
        if p3 > 0.01:                                       # Klammer um die drei
            pts = [f.quay(MEN[0][0] - 14, 2), f.quay(MEN[2][0] + 14, 2)]
            (x0, y0), (x1, y1) = pts
            ang = math.atan2(y1 - y0, x1 - x0)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            L, hh = math.hypot(x1 - x0, y1 - y0), 30 * z
            cap = Image.new("RGBA", (int(L + 2 * hh) + 8, int(2 * hh) + 8), (0, 0, 0, 0))
            ImageDraw.Draw(cap).rounded_rectangle([4, 4, cap.width - 4, cap.height - 4], radius=hh, outline=(255, 255, 255, int(235 * p3)), width=3)
            cap = cap.rotate(-math.degrees(ang), expand=True, resample=Image.BICUBIC)
            lay.alpha_composite(cap, (int((x0 + x1) / 2 - cap.width / 2), int((y0 + y1) / 2 - cap.height / 2)))
            f.img.alpha_composite(lay)

    def draw_top(self, f):
        t = f.t
        p3 = window(t, *self.T_THREE, 0.2)
        if p3 > 0.01:
            x, y = f.quay(MEN[1][0], 2)
            label(f, "Drei", x - 70, y - 62 * f.z / 2.6 - 78, "THREE · WITHIN 30 M", "Inter-Bold.otf", 22, TEXT, p3, 3, check=False)
            x, y = f.scr(2150, f.world.quay_y(2150) - 5.5 / MY)
            label(f, "Drei Bruecke", x + 150, y + 150, "ABOUT 40 M TO THE FIRST BRIDGE", "Inter-SemiBold.otf", 18, TEXT, p3, 2, check=False)
        counter(f, [(AMBER, 1.0)] * 6, 1.0)
        fr, fn = font("Inter-Bold.otf", 28), font("Inter-SemiBold.otf", 32)
        for i, (t0, t1) in enumerate(self.T_TAG):
            a = window(t, t0, t1, 0.25)
            if a > 0.01:                                    # feste Stelle unten links; der Ring zeigt, wer gemeint ist
                line2 = [tx for tt, tx in self.LINES[i] if t >= tt][-1]
                card(f, "Tafel %d" % (i + 1), 480, 738, [("NO. %d · " % (i + 1) + TITLES[i], fr, TEXT_WARM, 3), (line2, fn, (255, 255, 255), 0.5)], a, pad=(24, 16))
        # 3D-Einblendungen (Modell): der jeweilige Mann mittig in der Menge, unten rechts sein Portraet
        qy = f.world.quay_y
        a = window(t, *self.T_M14, 0.35)
        if a > 0.01:
            cur = max([i for i in range(4) if t >= self.T_MAN[i]] or [0])
            # Einstellung je Mann: Stadtseite von Sueden gesehen (Haeuser dahinter), Flussseite von Norden (Fluss dahinter)
            shots = [man_xy(f.world, i) + ((15.0, 14.0, 11.0) if MEN[i][1] > 0 else (17.0, 22.0, 17.0)) for i in range(4)]     # immer vom Fluss aus gesehen
            k, prev = 1.0, cur
            if cur > 0:
                k = smoother((t - self.T_MAN[cur]) / 0.9)
                prev = cur - 1
            cam5 = tuple(p + (c - p) * k for p, c in zip(shots[prev], shots[cur]))
            push = 1.0 - 0.1 * smooth(self.T_MAN[cur], self.T_MAN[cur] + 4.0, t)       # langsam naeher
            cam5 = (cam5[0], cam5[1], cam5[2] * push + 9.0 * math.sin(math.pi * min(1.0, k)) * (cur > 0), cam5[3], cam5[4])
            pa = smooth(self.T_MAN[cur] + 0.5, self.T_MAN[cur] + 0.9, t)
            inset(f, "Modell Maenner", self.BOX, a, cam5, "NO. %d IN THE CROWD" % (cur + 1), cut=shots,
                  note="Model · portrait: AI illustration", men=[(i, 1.0 if i == cur else 0.0) for i in range(4)],
                  portrait=(PORTRAITS[cur], NAMES[cur], pa))
        a = window(t, *self.T_M5, 0.35)
        if a > 0.01:
            u = smooth(self.T_M5[0], self.C[14] + 1.6, t)
            mx, my = man_xy(f.world, 4)
            cam5 = lerp5((2390, qy(2390) - 16, 74.0, -34.0, 32.0), (mx + 3, my, 22.0, -30.0, 17.0), u)     # erst Bruecke und Fluss, dann zu ihm
            cam5 = (cam5[0], cam5[1], cam5[2] - 2.0 * smooth(self.C[15], self.DUR, t), cam5[3] + 8.0 * smooth(self.C[15], self.DUR, t), cam5[4])
            inset(f, "Modell Nr. 5", self.BOX, a, cam5, "NO. 5 · BY THE LATIN BRIDGE",
                  cut=sweep((2390, qy(2390) - 16, 74.0, -34.0, 32.0), (mx + 3, my, 20.0, -22.0, 17.0)),
                  note="Model · portrait: AI illustration", men=[(4, 1.0)],
                  portrait=(PORTRAITS[4], "Gavrilo Princip", smooth(self.C[14] + 0.4, self.C[14] + 0.9, t) * (1 - smooth(self.T_FACE[0] - 0.2, self.T_FACE[0] + 0.3, t))))
        a = window(t, *self.T_FACE, 0.4)
        if a > 0.01:                                        # "sent him home", "too small, too weak": sein Gesicht gross
            pw, ph = 336, 420
            bx, by = 110, 262
            zf = 1.0 + 0.05 * (t - self.T_FACE[0]) / (self.DUR - self.T_FACE[0])
            big = picture(PORTRAITS[4], (pw * 2, ph * 2))
            cw_, ch_ = big.width / zf, big.height / zf
            x0_, y0_ = (big.width - cw_) / 2, (big.height - ch_) / 3
            pic = big.resize((pw, ph), Image.LANCZOS, box=(x0_, y0_, x0_ + cw_, y0_ + ch_)).convert("RGBA")
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).rectangle([bx - 8, by - 8, bx + pw + 8, by + ph + 40], fill=(8, 12, 20, int(244 * a)), outline=AMBER + (int(255 * a),), width=2)
            f.img.alpha_composite(lay)
            pic.putalpha(int(255 * a))
            f.img.alpha_composite(pic, (bx, by))
            if f.col is not None:
                f.col["texts"].append(("Gesicht", (bx - 8, by - 8, bx + pw + 8, by + ph + 40)))
            f.text("Gesicht#a", (bx + pw / 2, by + ph + 20), "AI illustration · not a photograph", font("Inter-Medium.otf", 15), TEXT_DIM, a, 0.5, "m", shadow=False, check=False)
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
