#!/usr/bin/env python3
"""Kapitel 2, zweiter Teil (Aufnahme F5 komplett, 185,0 bis 214,3 s): Nr. 6, Belgrad und die Schwarze Hand,
Zyankali, die Karte aus Sicht der sechs. Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import inset, lerp5, sweep, man_xy

CAR_STOP_M = 22.0
BELGRADE = lonlat(20.46, 44.82)
REGION = lonlat(19.3, 44.55)
REGION_W = 7.2e5
AH_FILL, SERBIA_FILL = (104, 76, 42), (74, 96, 84)
RED = (232, 72, 60)


class SixMen2(Scene):
    name = "s02b-six-men-2"
    out = "ausgabe/kapitel/k2b-six-men-2.mp4"
    GEO = True
    REGIONS = ("AUSTRIA-HUNGARY", "KINGDOM OF SERBIA")
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("And number six, further down toward the Town Hall.", True),                                   # 0
        ("So where do six young men get bombs and pistols?", True),                                     # 1
        ("Follow this line: across the border, into Serbia,", False),                                   # 2
        ("all the way to the capital, Belgrade.", True),                                                # 3
        ("That's where three of them were handed the weapons\nand shown how to use them,", False),      # 4
        ("by men from a secret group called the Black Hand,", False),                                   # 5
        ("a group led by officers of the Serbian army.", True),                                         # 6
        ("Then they were smuggled back across the border.", True),                                      # 7
        ("Remember that line. It matters later.", True),                                                # 8
        ("One more thing:", False),                                                                     # 9
        ("each of the six has a little capsule of cyanide on him,\nfor afterwards.", True),             # 10
        ("Now look at this map from their side.", True),                                                # 11
        ("One road.", True),                                                                            # 12
        ("River on one side, buildings on the other.", True),                                           # 13
        ("No way around.", True),                                                                       # 14
        ("The car has to pass every single one of them.", True),                                        # 15
        ("That's six tries.", True),                                                                    # 16
    ]
    AUDIO0, LENGTH = 239.80, 49.30
    VOICE = [(240.42, 243.16), (244.04, 247.00), (247.92, 251.14), (251.52, 253.46), (254.14, 257.58), (257.78, 260.58), (261.04, 263.48), (264.14, 266.34), (267.00, 269.42), (270.30, 270.92), (271.46, 275.42), (276.12, 278.14), (278.76, 279.46), (280.08, 282.52), (283.04, 283.94), (284.48, 287.14), (287.62, 288.72)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_SIX = C[0] + 0.5                             # Nr. 6 hervorgehoben
        self.T_M6 = (C[0] + 0.9, C[1] + 0.3)                # 3D-Einblendung Nr. 6
        self.T_OUT = (C[1] + 0.5, C[1] + 2.2)               # hinaus: Serbien und Bosnien
        self.T_LINE = (C[2] + 0.3, C[3] + 1.2)              # "Follow this line": Sarajevo -> Belgrad
        self.T_BORDER = WT[2][5] - 0.2                      # "border": Grenze blitzt
        self.T_SERBIA = WT[2][-1] - 0.2                     # "Serbia": Flaeche leuchtet
        self.T_BELGRADE = WT[3][-1] - 0.25                  # "Belgrade"
        self.T_THREE = C[4] + 0.2                           # drei der sechs in Belgrad
        self.T_HAND = (C[5] + 0.2, C[7] - 0.2)              # Tafel "THE BLACK HAND"
        self.T_OFF = C[6] + 0.3                             # "led by officers of the Serbian army"
        self.T_FLOW = (C[7] + 0.2, E[7] + 0.4)              # zurueck ueber die Grenze: Belgrad -> Sarajevo
        self.T_REM = (C[8], C[9] - 0.2)                     # "Remember that line"
        self.T_BACK = (C[9] - 0.2, C[9] + 1.0)              # zurueck in die Stadt
        self.T_CAPS = WT[10][7] - 0.1                       # "capsule": je Mann eine Kapsel
        self.T_ROAD = C[12]                                 # "One road": die Strasse leuchtet auf
        self.T_RIVER = WT[13][0]                            # "River on one side"
        self.T_BUILD = WT[13][4] - 0.1                      # "buildings on the other"
        self.T_NOWAY = C[14]
        self.T_PASS = (C[15] + 0.2, E[15] + 0.2)            # ein Ring laeuft an allen sechs vorbei
        self.T_TRIES = C[16]
        rx, ry = REGION
        self.CAM = [(0.0, 2448, 490, 330), (C[0] + 1.3, 2835, 560, 520), (self.T_OUT[0], 2835, 560, 500),
                    (self.T_OUT[1], rx, ry, REGION_W * 1.06), (self.T_BACK[0], rx, ry, REGION_W * 0.94),
                    (self.T_BACK[1], 2330, 470, 1350), (C[11] - 0.2, 2330, 470, 1320), (C[11] + 0.9, 2500, 440, 1240),
                    (self.DUR, 2506, 441, 1215)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def far(self, t):
        return smooth(math.log(6e4), math.log(4e5), math.log(self.camera(t)[2]))

    def near(self, t):
        return self.camera(t)[2] < 560

    def glow(self, t):
        g = 0.45 if self.near(t) else 1.0
        return g * (1 + 0.5 * window(t, self.T_ROAD, self.T_ROAD + 1.2, 0.3))

    def crowd(self, t):
        return 0.7 if self.near(t) else 1.0

    def clock(self, t):
        return "", "10:00", 1.0

    def regions(self, t):
        fa = self.far(t)
        if fa < 0.01:
            return []
        fl = window(t, self.T_BELGRADE - 0.2, self.T_BELGRADE + 1.0, 0.3)
        return [("AUSTRIA-HUNGARY", AH_FILL, 0.9 * fa),
                ("KINGDOM OF SERBIA", tuple(int(a + (b - a) * 0.45 * fl) for a, b in zip(SERBIA_FILL, (190, 230, 200))), 0.95 * fa)]

    def borders(self, t):
        return self.far(t)

    def credit(self, t):
        if self.camera(t)[2] > 3400:
            return "Borders of 1914: CShapes 2.0 via historical-world-geojson (CC BY 4.0) · Coastlines: GSHHG", self.far(t)
        return None

    # ---------------------------------------------------------------- Bild
    def draw(self, f):
        t, z, w = f.t, f.z, f.world
        city = 1 - smooth(math.log(6000), math.log(40000), math.log(f.cw))
        if self.near(t):
            f.z = z = min(z, 2.6)
        fa = self.far(t)
        if fa > 0.01:                                       # Regionalansicht: Belgrad -> Sarajevo
            sx, sy = f.scr(2300, 457)
            bx, by = f.scr(*BELGRADE)
            u1 = smooth(*self.T_LINE, t)                   # Sarajevo -> Belgrad
            u2 = smooth(*self.T_FLOW, t)                    # Waffen und Maenner zurueck
            rem = window(t, *self.T_REM, 0.3)
            pw = 1 + 0.6 * rem * (0.5 + 0.5 * math.sin((t - self.T_REM[0]) * 7.0))
            f.line([(2300, 457), BELGRADE], INK, 7.0 * pw, 0.8 * fa, until=u1)
            f.line([(2300, 457), BELGRADE], (236, 240, 248), 3.0 * pw, fa * (1 - 0.75 * smooth(self.T_FLOW[0], self.T_FLOW[1], t)), until=u1, dash=(14, 10))
            if u2 > 0:
                f.line([BELGRADE, (2300, 457)], RED, 3.8 * pw, fa, until=u2, arrow=True)
            f.flush_lines()
            for (x, y), colr, a in (((sx, sy), WARM, 1.0), ((bx, by), (236, 240, 248), smooth(self.T_BELGRADE, self.T_BELGRADE + 0.3, t))):
                f.glow(x, y, 46, colr, 150 * fa * a)
                f.disc(x, y, 8.5, INK, 255 * fa * a)
                f.disc(x, y, 6, colr, 255 * fa * a)
            age = t - self.T_BELGRADE
            if 0 <= age < 1.6:
                ph = (age / 0.8) % 1.0
                f.ring(bx, by, 14 + 46 * ph, 2.6, (255, 255, 255), 230 * fa * (1 - ph))
        if city < 0.01:
            return
        f.motorcade(w.s_of_x(MEN[0][0]) - CAR_STOP_M, city)
        u = (t - self.T_PASS[0]) / (self.T_PASS[1] - self.T_PASS[0])
        px = 1980 + (2760 - 1980) * smoother(u) if 0 <= u <= 1 else None
        if px is not None:                                  # "has to pass every single one": ein Ring laeuft die Strasse entlang
            x, y = f.quay(px)
            f.ring(x, y, 20 * z, 2.8, (255, 255, 255), 235 * window(u, 0, 1, 0.1))
        for i, (ux, off) in enumerate(MEN):
            x, y = f.quay(ux, off)
            r = 14.5 * z
            if i == 5 and t < self.T_OUT[0] + 0.5:
                age = t - self.T_SIX
                if 0 <= age < 1.8:
                    ph = (age / 0.9) % 1.0
                    f.ring(x, y, r + 60 * z * ph, 2.6, (255, 255, 255), 230 * (1 - ph))
                if age >= 0:
                    f.ring(x, y, r + 5 * z, 2.2, (255, 255, 255), 230 * min(1.0, age / 0.3))
            if px is not None and 0 <= px - ux < 90:        # blitzt auf, wenn der Ring vorbeikommt
                k = (px - ux) / 90.0
                f.ring(x, y, r + 34 * z * k, 2.4, AMBER, 230 * (1 - k))
            tt = t - self.T_TRIES - 0.12 * i
            if 0 <= tt < 1.0:
                f.ring(x, y, r + 40 * z * tt, 2.4, AMBER, 230 * (1 - tt))
            f.man(i, x, y, 1.0, alpha=city, halo=1.0)

    def draw_top(self, f):
        t, C, w = f.t, self.C, f.world
        fb, fm, fs = font("InterDisplay-Bold.otf", 46), font("Inter-Medium.otf", 21), font("Inter-Bold.otf", 21)
        city = 1 - smooth(math.log(6000), math.log(40000), math.log(f.cw))
        fa = self.far(t)
        tries = smooth(self.T_TRIES, self.T_TRIES + 0.3, t)
        counter(f, [(AMBER, 1.0)] * 6, 1.0, "SIX TRIES", tries)
        # Nr. 6: Tafel und 3D-Einblendung
        a = window(t, *self.T_M6, 0.3)
        if a > 0.01:
            mx, my = man_xy(w, 5)
            u = (t - self.T_M6[0]) / (self.T_M6[1] - self.T_M6[0])
            A5, B5 = (mx, my, 30.0, 26.0, 20.0), (mx, my, 16.0, 16.0, 12.0)
            inset(f, "Modell Nr. 6", (1030, 206, 810, 520), a, lerp5(A5, B5, min(1.0, u * 1.4)), "NO. 6 IN THE CROWD",
                  note="Model · exact spot not recorded", cut=sweep(A5, B5), men=[(5, 1.0)])
            card(f, "Tafel 6", 470, 742, [("NO. 6 · TRIFKO GRABEŽ", fs, TEXT_WARM, 3), ("further down, towards the Town Hall", fm, TEXT, 0.5)], a)
        # Regionalansicht
        if fa > 0.01:
            chk = f.cw > 0.9 * REGION_W
            x, y = f.scr(2300, 457)
            label(f, "Sarajevo", x, y + 38, "SARAJEVO", "Inter-Bold.otf", 26, TEXT_WARM, fa, 5, check=chk)
            x, y = f.scr(*BELGRADE)
            label(f, "Belgrad", x, y - 34, "BELGRADE", "Inter-Bold.otf", 28, TEXT, fa * smooth(self.T_BELGRADE, self.T_BELGRADE + 0.3, t), 5, check=chk)
            x, y = f.scr(*lonlat(21.0, 43.75))
            label(f, "Serbien", x, y, "S E R B I A", "Inter-SemiBold.otf", 24, (200, 226, 208), fa * 0.9, 4, check=chk)
            x, y = f.scr(*lonlat(17.6, 44.6))
            label(f, "Bosnien", x, y, "B O S N I A", "Inter-SemiBold.otf", 22, (222, 196, 150), fa * 0.85, 4, check=chk)
            x, y = f.scr(*lonlat(17.6, 45.55))
            label(f, "Reich", x, y, "A U S T R I A - H U N G A R Y", "Inter-SemiBold.otf", 22, (222, 196, 150), fa * 0.8, 4, check=chk)
            a = fa * smooth(self.T_FLOW[0] + 0.3, self.T_FLOW[0] + 0.7, t)
            if t < self.T_THREE:
                card(f, "Tafel Waffen", 330, 250, [("WHERE FROM?", fb, TEXT_WARM, 2), ("six young men, bombs and pistols", fm, TEXT, 0.5)], fa * window(t, self.T_OUT[1] - 0.4, self.T_THREE, 0.3))
            elif t < self.T_HAND[0]:
                card(f, "Tafel Waffen", 330, 250, [("IN BELGRADE", fs, TEXT_WARM, 3), ("three of the six get the weapons", fm, TEXT, 0.5), ("and are shown how to use them", fm, TEXT, 0.5)], fa * window(t, self.T_THREE, self.T_HAND[0], 0.3))
            elif t < self.T_FLOW[0]:
                k = smooth(self.T_OFF, self.T_OFF + 0.3, t)
                card(f, "Tafel Waffen", 330, 250, [("THE BLACK HAND", fb, TEXT_WARM, 2), ("a secret group", fm, TEXT, 0.5), ("led by officers of the Serbian army", fm, tuple(int(110 + (v - 110) * k) for v in TEXT_WARM), 0.5)], fa * window(t, self.T_HAND[0], self.T_FLOW[0], 0.3))
            elif t < self.T_REM[0]:
                card(f, "Tafel Waffen", 330, 250, [("SMUGGLED BACK", fb, RED, 2), ("men and weapons, across the border", fm, TEXT, 0.5)], fa * window(t, self.T_FLOW[0], self.T_REM[0], 0.3))
            else:
                card(f, "Tafel Waffen", 330, 250, [("REMEMBER THIS LINE", fb, TEXT_WARM, 2), ("Belgrade → Sarajevo", fm, TEXT, 0.5)], fa * window(t, self.T_REM[0], self.T_BACK[0] + 0.3, 0.3))
            # drei der sechs (Nr. 3, 5, 6) in Belgrad, dann zurueck
            bx, by = f.scr(*BELGRADE)
            sx, sy = f.scr(2300, 457)
            k3 = smooth(self.T_THREE, self.T_THREE + 0.4, t) * (1 - smooth(self.T_REM[0] - 0.3, self.T_REM[0], t))
            u2 = smoother(smooth(*self.T_FLOW, t))
            for j, n in enumerate((3, 5, 6)):
                x = bx + (sx - bx) * u2 + (j - 1) * 34 * (1 - u2) + 0
                y = by + (sy - by) * u2 + 44 * (1 - u2)
                if k3 > 0.01:
                    f.disc(x, y, 15, INK, 255 * fa * k3)
                    f.disc(x, y, 12.5, AMBER, 255 * fa * k3)
                    f.patch(x, y, 14, lambda d, px, py, q, n=n: d.text((px, py), str(n), font=font("Inter-Bold.otf", int(17 * q)), fill=INK + (int(255 * fa * k3),), anchor="mm"))
        if city < 0.01:
            return
        # Zyankali
        a = city * window(t, self.T_CAPS + 0.3, C[11] - 0.3, 0.3)
        card(f, "Tafel Zyankali", 330, 250, [("CYANIDE", fb, TEXT_WARM, 2), ("one capsule each,", fm, TEXT, 0.5), ("for afterwards", fm, TEXT, 0.5), (" ", fb, TEXT, 0)], a)
        if a > 0.01:                                        # sechs Kapseln, eine je Mann
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            for i in range(6):
                k = int(255 * a * smooth(self.T_CAPS + 0.3 + 0.12 * i, self.T_CAPS + 0.6 + 0.12 * i, t))
                cx, cy = (330 + (i - 2.5) * 44) * 2, 398 * 2
                d.rounded_rectangle([cx - 34, cy - 15, cx + 34, cy + 15], radius=15, fill=(240, 244, 250, k), outline=INK + (k,), width=3)
                d.rounded_rectangle([cx, cy - 15, cx + 34, cy + 15], radius=15, fill=RED + (k,), outline=INK + (k,), width=3)
                d.rectangle([cx, cy - 12, cx + 14, cy + 12], fill=RED + (k,))
            f.img.alpha_composite(lay.reduce(2))
        # die Karte aus ihrer Sicht
        a = city * smooth(self.T_ROAD, self.T_ROAD + 0.3, t) * (1 - smooth(self.T_TRIES - 0.3, self.T_TRIES, t))
        if a > 0.01:
            x, y = f.quay(2290, 50.0 / MY)
            label(f, "Eine Strasse", x, y, "ONE ROAD", "Inter-Bold.otf", 26, TEXT_WARM, a, 5)
            x, y = f.quay(2560, -44.0 / MY)
            label(f, "Fluss", x, y, "RIVER", "Inter-Bold.otf", 24, (150, 196, 240), a * smooth(self.T_RIVER, self.T_RIVER + 0.3, t), 6)
            x, y = f.quay(2500, 62.0 / MY)
            label(f, "Haeuser", x, y, "BUILDINGS", "Inter-Bold.otf", 24, TEXT, a * smooth(self.T_BUILD, self.T_BUILD + 0.3, t), 6)
            card(f, "Tafel Kein Weg", 330, 250, [("NO WAY AROUND", fb, TEXT_WARM, 2), ("the car has to pass all six", fm, TEXT, 0.5)], a * smooth(self.T_NOWAY, self.T_NOWAY + 0.3, t))
        a = city * smooth(C[11] + 0.9, C[11] + 1.3, t)
        if a > 0.01:                                        # Blick von der Strasse: so sehen es die Maenner
            x = 2135
            u = smoother((t - C[11] - 0.9) / (self.DUR - C[11] - 0.9))
            A5, B5 = (x, w.quay_y(x), 56.0, -90.0, 4.5), (x, w.quay_y(x), 92.0, -90.0, 9.0)
            inset(f, "Modell Strasse", (1150, 470, 680, 380), a, lerp5(A5, B5, u), "FROM THEIR SIDE", note="Model · heights and figures assumed",
                  cut=sweep(A5, B5), men=[(i, 1.0) for i in range(4)], cars=w.s_of_x(MEN[0][0]) - CAR_STOP_M)
        a = city * tries
        card(f, "Tafel Versuche", 330, 250, [("SIX TRIES", fb, TEXT_WARM, 2), ("one for each man on the quay", fm, TEXT, 0.5)], a)


if __name__ == "__main__":
    main(SixMen2())
