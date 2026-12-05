#!/usr/bin/env python3
"""Kapitel 1: The Programme. Aufruf siehe sarajevo.py."""
from sarajevo import *


class Programme(Scene):
    name = "s01-the-programme"
    out = "ausgabe/kapitel/k1-the-programme.mp4"
    SCRIPT = [
        ("Ten o'clock. This street is the Appel Quay.", False),                                                   # 0
        ("It runs along a shallow river through the middle of Sarajevo,", False),                                 # 1
        ("and this morning it is lined with flags and crowds.", True),                                            # 2
        ("They are waiting for Archduke Franz Ferdinand,\nnext in line to the throne of Austria-Hungary,", False),  # 3
        ("and his wife, Sophie.", True),                                                                          # 4
        ("Two things about this couple.", True),                                                                  # 5
        ("First, today is an anniversary.", False),                                                               # 6
        ("Fourteen years ago to the day, Franz Ferdinand signed away\nhis children's right to the throne.", False),  # 7
        ("That was the price of marrying Sophie,\na woman the court thought beneath him.", False),                # 8
        ("In Vienna, she may not sit at his side on state occasions.", False),                                    # 9
        ("Here, today, she can.", True),                                                                          # 10
        ("Second, plenty of people in this city want him dead.", False),                                          # 11
        ("Austria-Hungary annexed Bosnia almost six years ago.\nMany Bosnian Serbs want out.", False),            # 12
        ("And June 28th happens to be the most charged day in the Serbian calendar.", True),                      # 13
        ("The route has been announced in advance.", False),                                                      # 14
        ("Along the quay to the Town Hall,", False),                                                              # 15
        ("then back along the quay, and a right turn at the Latin Bridge,\ninto Franz Joseph Street.", True),     # 16
        ("Guarding all of this: the city police.", False),                                                        # 17
        ("The army has just finished manoeuvres in the hills nearby.", False),                                    # 18
        ("No soldiers line the route.", True),                                                                    # 19
    ]
    # Sprachaufnahme "Fassung 4" (audio/)
    AUDIO0, LENGTH = 63.7, 81.7
    VOICE = [(64.46, 68.20), (68.70, 71.48), (71.68, 74.84), (75.96, 80.86), (80.86, 82.38), (83.50, 84.78), (86.16, 87.72),
             (88.98, 94.36), (95.42, 99.20), (100.04, 103.46), (104.64, 106.62), (108.34, 111.66), (112.88, 118.02),
             (118.88, 123.48), (124.46, 126.26), (127.32, 129.00), (129.44, 134.74), (135.52, 137.80), (138.86, 141.72),
             (142.84, 144.54)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        self.T_QUAY = C[0] + 2.0            # Beschriftung "APPEL QUAY"
        self.T_RIVER = C[1] + 0.6           # "Miljacka"
        self.T_CROWD = C[2] + 0.5           # Zuschauer am Strassenrand
        self.T_PLACES = C[3]                # "TOWN HALL" und "STATION"
        self.T_COUPLE0, self.T_COUPLE1 = C[5] - 0.2, E[10] + 0.3    # Tafel: zwei Punkte in einem Wagen
        self.T_OUT0, self.T_OUT1 = C[15], E[15]                     # Hinweg wird gezeichnet
        self.T_BACK0, self.T_BACK1 = C[16] + 0.2, E[16] - 0.8       # Rueckweg mit Rechtsabbieger
        self.T_1908 = (C[12] - 0.1, E[12] + 0.2)                    # Tafel "1908"
        self.T_DAY = (C[13] + 0.2, E[13] + 0.4)                     # Tafel "28 JUNE"
        self.T_POLICE = C[17] + 0.6                                 # wenige Polizisten entlang der Strecke (Andeutung)
        self.T_CORDON = C[19] - 0.1                                 # wo ein Spalier stuende: blitzt auf und bleibt leer
        self.T_ROUTE_OFF = E[16] + 0.5      # Route verblasst wieder (kurz und ohne Betonung)
        # Kamera: (Zeit, Mitte x, Mitte y, Bildbreite in Einheiten)
        self.CAM = [(0.0, 1850, 545, 2530), (C[1] + 5.0, 2130, 500, 1860), (C[13], 2160, 498, 1820),
                    (C[15] + 1.0, 2230, 505, 1700), (self.DUR, 2250, 505, 1660)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return smooth(self.T_CROWD, self.T_CROWD + 3.0, t)

    # ---------------------------------------------------------------- Bild
    def route_out(self, w):
        xs = list(range(1300, QUAY_EAST + 1, 15))
        return [(x, w.quay_y(x) - 6.0 / MY) for x in xs]

    def route_back(self, w):
        xs = list(range(QUAY_EAST, 2400, -15)) + [2394]
        back = [(x, w.quay_y(x) + 6.0 / MY) for x in xs]
        fj = [(2380, 496), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2150, 517)]
        return back + fj

    POLICE = [(x, 7.5 if i % 2 else -7.0) for i, x in enumerate(range(1560, 2860, 185))]    # Lage frei gewaehlt

    def draw(self, f):
        t = f.t
        # Spalier, das es nicht gab: hohle Ringe laufen von West nach Ost durch und verschwinden
        if t > self.T_CORDON:
            for j, ux in enumerate(range(1500, 2860, 16)):
                k = t - self.T_CORDON - (ux - 1500) / 1360 * 1.4
                a = window(k, 0.0, 1.5, 0.35)
                if a > 0.02:
                    for off in (9.5, -8.5):
                        x, y = f.quay(ux, off / MY)
                        f.ring(x, y, 3.2 * f.z, 1.4, (190, 205, 235), 200 * a)
        for j, (ux, off) in enumerate(self.POLICE):
            a = smooth(self.T_POLICE + 0.22 * j, self.T_POLICE + 0.22 * j + 0.4, t)
            if a > 0.01:
                x, y = f.quay(ux, off / MY)
                k = 5.0 * f.z
                f.patch(x, y, k + 3, lambda d, px, py, q: (d.rectangle([px - (k + 2) * q, py - (k + 2) * q, px + (k + 2) * q, py + (k + 2) * q], fill=INK + (int(255 * a),)),
                                                         d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=(150, 190, 255, int(255 * a)))))
        ra = 1 - smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.2, t)
        if t > self.T_OUT0 and ra > 0:
            for colr, wd in ((INK, 7.0), (ROUTE, 3.0)):
                f.line(self.route_out(f.world), colr, wd, 0.95 * ra, arrow=True, until=smooth(self.T_OUT0, self.T_OUT1, t))
        if t > self.T_BACK0 and ra > 0:
            for colr, wd in ((INK, 7.0), (ROUTE, 3.0)):
                f.line(self.route_back(f.world), colr, wd, 0.95 * ra, arrow=True, until=smooth(self.T_BACK0, self.T_BACK1, t))

    def draw_top(self, f):
        t, w = f.t, f.world
        # Strassenname und Fluss
        a = smooth(self.T_QUAY, self.T_QUAY + 1.0, t)
        x, y = f.quay(1900)
        label(f, "Appel Quay", x, y - 44, "APPEL QUAY", "Inter-Bold.otf", 26, TEXT_WARM, a, 7)
        a = smooth(self.T_RIVER, self.T_RIVER + 1.0, t)
        x, y = f.quay(1700)
        label(f, "Miljacka", x, y + 52, "Miljacka", "Inter-MediumItalic.otf", 23, (140, 184, 226), a, 3)
        # Rathaus und Bahnhof
        a = smooth(self.T_PLACES, self.T_PLACES + 1.0, t)
        x, y = f.scr(*TOWN_HALL)
        k = 6 * f.z
        f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
        label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, a, 3)
        x, y = f.quay(f.cx - f.cw / 2 + 40)
        label(f, "Station", 84, y - 40, "←  STATION", "Inter-SemiBold.otf", 21, TEXT, a, 3, "l")
        # Bruecke und Strasse, nur solange die Route zu sehen ist
        a = smooth(self.T_BACK0 + 1.2, self.T_BACK0 + 2.0, t) * (1 - smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.2, t))
        x, y = f.scr(2400, 448)
        label(f, "Latin Bridge", x + 16, y + 14, "Latin Bridge", "Inter-Medium.otf", 18, TEXT_DIM, a, 1, "l")
        x, y = f.scr(2250, 528)
        label(f, "Franz Joseph Street", x, y - 22, "Franz Joseph Street", "Inter-Medium.otf", 18, TEXT_DIM, a, 1)
        fb, fm = font("InterDisplay-Bold.otf", 46), font("Inter-Medium.otf", 21)
        a = window(t, *self.T_1908, 0.4)
        card(f, "Tafel 1908", 330, 250, [("1908", fb, TEXT_WARM, 2), ("Austria-Hungary annexes Bosnia", fm, TEXT, 0.5)], a)
        a = window(t, *self.T_DAY, 0.4)
        card(f, "Tafel Tag", 330, 250, [("28 JUNE", fb, TEXT_WARM, 2), ("the most charged day", fm, TEXT, 0.5), ("in the Serbian calendar", fm, TEXT, 0.5)], a)
        a = window(t, self.T_POLICE + 0.8, self.DUR + 1, 0.5)
        x, y = f.quay(self.POLICE[2][0], self.POLICE[2][1] / MY)
        label(f, "Polizei", x, y + 34, "CITY POLICE", "Inter-SemiBold.otf", 20, (170, 200, 255), a, 3)
        # Tafel: das Paar in einem Wagen
        a = window(t, self.T_COUPLE0, self.T_COUPLE1, 0.5)
        if a > 0.01:
            cx, top = 330, 250
            box = card(f, "Paar-Tafel", cx, top, [(" " * 44, font("Inter-Medium.otf", 20), TEXT, 0)] * 4 +
                       [("FRANZ FERDINAND      SOPHIE", font("Inter-SemiBold.otf", 17), TEXT, 2)], a)
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            mx, my = (box[0] + box[2]), (top + 70) * 2
            d.rounded_rectangle([mx - 150, my - 74, mx + 150, my + 74], radius=30, outline=TEXT_DIM + (int(200 * a),), width=4)
            for dx in (-52, 52):
                d.ellipse([mx + dx - 30, my - 30, mx + dx + 30, my + 30], fill=INK + (int(255 * a),))
                d.ellipse([mx + dx - 25, my - 25, mx + dx + 25, my + 25], fill=CAR + (int(255 * a),))
            f.img.alpha_composite(lay.reduce(2))


if __name__ == "__main__":
    main(Programme())
