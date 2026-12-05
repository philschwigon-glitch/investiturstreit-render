#!/usr/bin/env python3
"""Kapitel 2: Six Men. Aufruf siehe sarajevo.py."""
import math
from sarajevo import *

# Tafeln: nur was das Skript nennt (Rolle, Name, Alter, Waffe). Namen stehen nur im Bild.
TAGS = [
    ("THE CARPENTER", "Muhamed Mehmedbašić · late twenties · bomb"),
    ("THE SCHOOLBOY", "Vaso Čubrilović · 17 · bomb and pistol"),
    ("THE TYPESETTER", "Nedeljko Čabrinović · 19 · bomb"),
    ("A STUDENT", "Cvjetko Popović · 18"),
    ("GAVRILO PRINCIP", "19 · son of poor farmers"),
    ("THE SIXTH", "Trifko Grabež"),
]


class SixMen(Scene):
    name = "s02-six-men"
    out = "ausgabe/kapitel/k2-six-men.mp4"
    SCRIPT = [
        ("And in that crowd are six men\nwho have read the programme very carefully.", True),               # 0
        ("Here they are, roughly in the order the car will reach them.", True),                             # 1
        ("The carpenter.", False),                                                                          # 2
        ("Muhamed Mehmedbašić is in his late twenties,\nthe only grown man among them.", False),            # 3
        ("He has a bomb.", True),                                                                           # 4
        ("Beside him, the schoolboy.", False),                                                              # 5
        ("Vaso Čubrilović is seventeen.", False),                                                           # 6
        ("A bomb and a pistol.", True),                                                                     # 7
        ("Across the road, by the river, the typesetter.", False),                                          # 8
        ("Nedeljko Čabrinović, nineteen, with a bomb.", True),                                              # 9
        ("Further along, another student, eighteen years old.", True),                                      # 10
        ("Then, Gavrilo Princip.", True),                                                                   # 11
        ("Princip is nineteen, the son of poor farmers.", False),                                           # 12
        ("Two years ago, he tried to volunteer for the war against the Turks,\nand was sent home.", False),  # 13
        ("Too small, they told him. Too weak.", False),                                                     # 14
        ("Wherever he went, he will later say,\n\"people took me for a weakling.\"", True),                 # 15
        ("And at the far end, the sixth: Trifko Grabež.", True),                                            # 16
        ("Every one of them carries a capsule of cyanide,\nto swallow when it is done.", True),             # 17
        ("Their weapons came from across the border,\nfrom Serbian officers in a secret society called the Black Hand.", False),  # 18
        ("One of those officers, as it happens,\nis the very man who once sent Princip home as too weak.", True),       # 19
        ("From above, it looks like a perfect trap.", False),                                               # 20
        ("Six chances on a single line.", True),                                                            # 21
        ("A few minutes past ten, six cars turn onto the quay.", True),                                     # 22
        ("The Archduke and Sophie sit side by side in an open car,\nroof folded down.", False),             # 23
        ("He is wearing a plumed helmet.", False),                                                          # 24
        ("With them rides the governor of Bosnia, General Potiorek.", False),                               # 25
        ("At the wheel is a driver named Leopold Lojka.", True),                                            # 26
    ]
    # Sprachaufnahme "Fassung 4" (audio/)
    AUDIO0, LENGTH = 145.4, 124.8
    VOICE = [(146.30, 152.10), (153.14, 156.60), (157.34, 158.06), (158.86, 164.08), (164.88, 165.86), (167.00, 168.70),
             (169.96, 171.80), (172.92, 174.60), (175.92, 178.56), (179.68, 183.08), (184.26, 187.66), (189.50, 191.82),
             (192.80, 195.86), (196.98, 201.96), (202.92, 205.78), (207.62, 212.00), (213.84, 217.36), (218.26, 223.16),
             (224.26, 230.18), (231.22, 237.44), (240.52, 243.22), (244.50, 246.72), (248.16, 252.34), (253.36, 258.30),
             (259.36, 261.08), (262.16, 265.22), (266.08, 269.46)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        # Jeder Punkt erscheint mit seinem Satz; seine Tafel steht, solange von ihm die Rede ist.
        self.T_MAN = [C[2], C[5] + 0.8, C[8] + 1.8, C[10], C[11] + 1.2, C[16] + 1.8]
        self.T_TAG = [(C[2] + 0.3, E[4]), (C[5] + 1.1, E[7]), (C[8] + 2.1, E[9]), (C[10] + 0.3, E[10]),
                      (C[11] + 1.5, E[15]), (C[16] + 2.1, E[16] + 0.5)]
        self.MEN_POP, self.MEN_RING = 0.45, 1.2
        self.T_BIG0, self.T_BIG1 = C[11] + 1.4, E[15]           # Princip groesser hervorgehoben
        self.T_PULSE0, self.T_PULSE1 = C[17], E[17]             # "Every one of them ...": alle sechs pulsieren
        self.T_BELGRADE0, self.T_BELGRADE1 = C[18] - 0.2, E[19] + 0.2   # feine Linie Belgrad - Sarajevo
        self.T_TRAP0, self.T_TRAP1 = C[21], E[21] + 0.4         # "Six chances on a single line"
        self.T_CAR = C[22] - 0.3                                # Kolonne faehrt von Westen ein
        self.CAR_TAU, self.CAR_IN_M, self.CAR_CREEP = 3.2, 120.0, 0.8
        self.T_SEATS0, self.T_SEATS1 = C[23] - 0.2, E[26] + 0.3  # Tafel: wer im Wagen sitzt
        self.T_SEAT = [C[23] + 0.2, C[23] + 0.2, C[25] + 0.2, C[26] + 0.2]   # Paar, Potiorek, Lojka
        self.T_AFTER = C[22]                                    # Uhr: "AFTER 10:00"
        # Kamera: nahe Einstellung (PLAN.md G), wandert mit der Reihenfolge nach Osten und wieder zurueck
        # Karte Princip: der Text der zweiten Zeile wechselt mit jedem Satz
        self.PRINCIP_LINES = [(C[11] + 1.5, "19 · son of poor farmers"), (C[13], "1912 · volunteers for war · sent home"),
                              (C[14], "“Too small. Too weak.”"), (C[15], "“People took me for a weakling.”")]
        self.T_COUNT_TITLE = C[21]                              # Zaehler bekommt den Titel "SIX CHANCES"
        # Kamera mit harten Schnitten: Totale -> nah an Nr. 1 bis 4 -> nah an Princip -> nah an Grabez -> alle sechs
        self.CAM = [(0.0, 2250, 505, 1660), (C[2] - 0.6, 2200, 470, 1500),
                    (C[2] - 0.6, 2108, 408, 400), (C[8], 2114, 409, 380), (E[10] + 0.5, 2122, 411, 400),
                    (E[10] + 0.5, 2330, 468, 900), (C[11] + 1.0, 2345, 472, 860),
                    (C[11] + 1.0, 2372, 484, 400), (E[15] + 0.4, 2374, 486, 330),
                    (E[15] + 0.4, 2560, 520, 1000), (C[16] + 1.6, 2590, 528, 960),
                    (C[16] + 1.6, 2696, 556, 420), (E[16] + 0.6, 2700, 557, 390),
                    (E[16] + 0.6, 2390, 480, 1096), (C[20] + 2.5, 2360, 470, 1140), (C[22] + 3.0, 2260, 450, 1096),
                    (self.DUR, 2250, 448, 1070)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 1.0

    def clock(self, t):
        return ("AFTER" if t >= self.T_AFTER else ""), "10:00", 1.0

    # ---------------------------------------------------------------- Bild
    def draw(self, f):
        t, z = f.t, f.z
        if t >= self.T_CAR:
            cc = self.camera(self.T_CAR)
            a = t - self.T_CAR
            head = f.world.s_of_x(cc[0] - cc[2] / 2) - 12.0 + self.CAR_IN_M * (1 - math.exp(-a / self.CAR_TAU)) + self.CAR_CREEP * a
            f.motorcade(head)
        pa = window(t, self.T_PULSE0, self.T_PULSE1, 0.35) + window(t, self.T_TRAP0, self.T_TRAP1, 0.35)
        big = window(t, self.T_BIG0, self.T_BIG1, 0.6)
        for i, (ux, off) in enumerate(MEN):
            ta = self.T_MAN[i]
            if t < ta:
                continue
            x, y = f.quay(ux, off)
            age = t - ta
            k = ease_out_back(age / self.MEN_POP)
            sc = 1 + 0.4 * big if i == 4 else 1.0
            r = 14.5 * z * k * sc
            if age < self.MEN_RING:
                f.ring(x, y, r + 62 * z * (age / self.MEN_RING), 2.2, AMBER, 200 * (1 - age / self.MEN_RING))
            if pa > 0:
                ph = (t * 1.2 - i * 0.08) % 1.0
                f.ring(x, y, r + 42 * z * ph, 2.2, AMBER, 190 * (1 - ph) * min(pa, 1.0))
            f.man(i, x, y, k, halo=min(1.0, age / 0.4), scale=sc)

    def draw_top(self, f):
        t = f.t
        # Zaehler oben links: fuellt sich mit jedem vorgestellten Mann
        counter(f, [(AMBER, smooth(tm, tm + 0.5, t)) for tm in self.T_MAN], smooth(self.T_MAN[0] - 0.4, self.T_MAN[0], t),
                "SIX CHANCES", smooth(self.T_COUNT_TITLE, self.T_COUNT_TITLE + 0.6, t))
        fr, fn = font("Inter-Bold.otf", 21), font("Inter-Medium.otf", 21)
        for i, (t0, t1) in enumerate(self.T_TAG):
            a = window(t, t0, t1, 0.35)
            if a > 0.01:
                x, y = f.quay(*MEN[i])
                below = MEN[i][1] < 0 and i != 4            # Flussseite: Tafel unter dem Punkt (Princip: oben, mehr Platz)
                top = y + 34 * f.z + 8 if below else y - 34 * f.z - 8 - 88
                line2 = TAGS[i][1]
                if i == 4:
                    line2 = [tx for tt, tx in self.PRINCIP_LINES if t >= tt][-1] if t >= self.PRINCIP_LINES[0][0] else line2
                card(f, "Tafel %d" % (i + 1), x, top, [(TAGS[i][0], fr, TEXT_WARM, 3), (line2, fn, TEXT, 0.5)], a)
        # Belgrad - Sarajevo: nur zwei Orte in richtiger Lage zueinander, keine Grenzen (dafuer fehlen Daten)
        a = window(t, self.T_BELGRADE0, self.T_BELGRADE1, 0.6)
        if a > 0.01:
            bx, by, bw, bh = 96, 150, 470, 300
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).rounded_rectangle([bx, by, bx + bw, by + bh], radius=12, fill=BG + (int(232 * a),), outline=BUILD_LINE + (int(255 * a),), width=2)
            f.img.alpha_composite(lay)
            if f.col is not None:
                f.col["texts"].append(("Belgrad-Tafel", (bx, by, bx + bw, by + bh)))
            # Lage: Belgrad 44.82 N 20.46 E, Sarajevo 43.86 N 18.41 E -> rund 164 km nach Osten, 107 km nach Norden
            sx, sy = bx + 120, by + 215
            gx, gy = sx + 164 * 1.45, sy - 107 * 1.45
            grow = smooth(self.T_BELGRADE0 + 0.6, self.T_BELGRADE0 + 2.6, t)
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            ex, ey = gx + (sx - gx) * grow, gy + (sy - gy) * grow
            d.line([(gx * 2, gy * 2), (ex * 2, ey * 2)], fill=AMBER + (int(230 * a),), width=3)
            for (px, py) in ((gx, gy), (sx, sy)):
                d.ellipse([px * 2 - 9, py * 2 - 9, px * 2 + 9, py * 2 + 9], fill=TEXT + (int(255 * a),))
            f.img.alpha_composite(lay.reduce(2))
            fs = font("Inter-SemiBold.otf", 19)
            f.text("Belgrad-Tafel#b", (gx, gy - 38), "BELGRADE", fs, TEXT, a, 3, "m", shadow=False, check=False)
            f.text("Belgrad-Tafel#s", (sx, sy + 16), "SARAJEVO", fs, TEXT, a, 3, "m", shadow=False, check=False)
            f.text("Belgrad-Tafel#t", (bx + 20, by + 16), "THE BLACK HAND", font("Inter-Bold.otf", 17), TEXT_WARM, a, 3, "l", shadow=False, check=False)
        # Wer im Wagen sitzt (Sitzordnung nur so genau wie das Skript: Paar nebeneinander, Potiorek dabei, Lojka am Steuer)
        a = window(t, self.T_SEATS0, self.T_SEATS1, 0.5)
        if a > 0.01:
            bx, by, bw, bh = 96, 170, 560, 250
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            d.rounded_rectangle([bx * 2, by * 2, (bx + bw) * 2, (by + bh) * 2], radius=24, fill=BG + (int(232 * a),), outline=BUILD_LINE + (int(255 * a),), width=4)
            cx0, cy0 = (bx + 150) * 2, (by + 125) * 2            # Wagen von oben, Fahrtrichtung nach rechts
            d.rounded_rectangle([cx0 - 210, cy0 - 100, cx0 + 210, cy0 + 100], radius=44, outline=TEXT_DIM + (int(210 * a),), width=4)
            seats = [(-120, -42), (-120, 42), (-10, 0), (120, 42)]
            f.img.alpha_composite(lay.reduce(2))
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            for j, (dx, dy) in enumerate(seats):
                sa = a * smooth(self.T_SEAT[j], self.T_SEAT[j] + 0.5, t)
                if sa < 0.02:
                    continue
                d.ellipse([cx0 + dx - 30, cy0 + dy - 30, cx0 + dx + 30, cy0 + dy + 30], fill=INK + (int(255 * sa),))
                d.ellipse([cx0 + dx - 25, cy0 + dy - 25, cx0 + dx + 25, cy0 + dy + 25], fill=CAR + (int(255 * sa),))
            f.img.alpha_composite(lay.reduce(2))
            if f.col is not None:
                f.col["texts"].append(("Wagen-Tafel", (bx, by, bx + bw, by + bh)))
            fs = font("Inter-SemiBold.otf", 19)
            names = [("FRANZ FERDINAND", 0), ("AND SOPHIE", 0), ("GENERAL POTIOREK", 2), ("LEOPOLD LOJKA, DRIVER", 3)]
            for j, (nm, sj) in enumerate(names):
                sa = a * smooth(self.T_SEAT[sj], self.T_SEAT[sj] + 0.5, t)
                f.text("Wagen-Tafel#%d" % j, (bx + 300, by + 52 + j * 40), nm, fs, TEXT, sa, 2, "l", shadow=False, check=False)


if __name__ == "__main__":
    main(SixMen())
