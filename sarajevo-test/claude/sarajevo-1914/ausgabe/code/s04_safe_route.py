#!/usr/bin/env python3
"""Kapitel 4: The Safe Route. Aufruf siehe sarajevo.py."""
from sarajevo import *


class SafeRoute(Scene):
    name = "s04-safe-route"
    out = "ausgabe/kapitel/k4-the-safe-route.mp4"
    SCRIPT = [
        ("Inside the Town Hall, the mayor starts his welcome speech\nas if nothing had happened.", False),              # 0
        ("Franz Ferdinand cuts him off. He has come here as a guest, he says,\nand been greeted with bombs.", False),   # 1
        ("Sophie leans over and whispers to him. He lets the mayor finish.", True),                                    # 2
        ("Then the question: what now?", True),                                                                        # 3
        ("One of his staff wants to stay put until soldiers have cleared the streets.", False),                        # 4
        ("General Potiorek overrules him.", True),                                                                     # 5
        ("But the Archduke insists on one change.", False),                                                            # 6
        ("Before anything else, he wants to visit the wounded in hospital.", True),                                    # 7
        ("So the route is redrawn.", False),                                                                           # 8
        ("The old plan had the cars turning off the quay\ninto the narrow streets of the old town.", False),           # 9
        ("Not any more. The new route runs straight back down the quay,\nat speed, all the way.", True),               # 10
        ("It is a sensible decision. A fast car on a wide road is a hard target.", False),                             # 11
        ("Six men have just proved that.", True),                                                                      # 12
        ("And those six men? One is under arrest. The others have scattered.", True),                                  # 13
        ("One of them has hardly moved.", False),                                                                      # 14
        ("Gavrilo Princip has crossed the road from his post by the river\nand stopped at a street corner, outside a delicatessen.", True),  # 15
        ("If the cars come back this way, they will pass him just as they did before.", False),                        # 16
        ("Fast, and out of reach.", True),                                                                             # 17
        ("At about a quarter to eleven, the Archduke and Sophie\nclimb back into the open car.", True),                # 18
    ]
    HOLD = {17: 1.6}

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        self.T_OLD0, self.T_OLD1 = C[8] + 0.2, C[9] + 0.6        # alte Route erscheint
        self.T_DASH = C[9] + 2.2                                 # ... und wird gestrichelt
        self.T_NEW0, self.T_NEW1 = C[10] + 1.0, E[10] - 0.6      # neue Route, durchgezogen, geradeaus
        self.T_ROUTE_OFF = E[12] + 0.2                           # beide Routen verblassen
        self.T_ARREST = C[13] + 1.7                              # Nr. 3 verschwindet
        self.T_SCATTER = C[13] + 3.2                             # Nr. 1, 2, 4, 6 verschwinden
        self.T_CROSS0, self.T_CROSS1 = C[15] + 0.8, C[15] + 3.6  # Princip wechselt die Strassenseite
        self.T_COLOUR = self.T_CROSS1 + 1.2                      # sein Punkt bekommt wieder Farbe (ohne Erklaerung)
        self.T_CLOCK = E[17] + 0.9                               # Uhr springt auf "ABOUT 10:45"
        self.T_START = C[18] + 3.0                               # die Kolonne setzt sich in Bewegung
        self.CAM = [(0.0, 2770, 590, 640), (C[7], 2780, 594, 560), (C[8] + 2.2, 2590, 545, 1000), (E[12], 2590, 545, 1000),
                    (C[13] + 1.2, 2400, 485, 1150), (E[13] + 0.2, 2400, 485, 1150), (C[15] + 1.0, 2372, 482, 560),
                    (E[17], 2378, 483, 500), (C[18] + 1.2, 2770, 590, 640), (self.DUR, 2750, 586, 640)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 1.0

    def clock(self, t):
        a = abs(t - self.T_CLOCK) / 0.5
        return "ABOUT", ("10:20" if t < self.T_CLOCK else "10:45"), min(1.0, a)

    # ---------------------------------------------------------------- Bild
    def route_old(self, w):
        xs = list(range(QUAY_EAST - 30, 2400, -15)) + [2394]
        return [(x, w.quay_y(x) + 6.0 / MY) for x in xs] + [(2380, 496), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2150, 517)]

    def route_new(self, w):
        return [(x, w.quay_y(x) - 8.5 / MY) for x in range(QUAY_EAST - 30, 1880, -15)]

    def draw(self, f):
        t, w = f.t, f.world
        ra = 1 - smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.2, t)
        if t > self.T_OLD0 and ra > 0:
            k = smooth(self.T_DASH, self.T_DASH + 0.8, t)            # durchgezogen -> gestrichelt und blasser
            u = smooth(self.T_OLD0, self.T_OLD1, t)
            if k < 1:
                for colr, wd in ((INK, 7.0), (ROUTE, 3.0)):
                    f.line(self.route_old(w), colr, wd, 0.95 * ra * (1 - k), until=u)
            if k > 0:
                f.line(self.route_old(w), INK, 7.0, 0.8 * ra * k, until=u)
                f.line(self.route_old(w), ROUTE, 3.0, 0.62 * ra * k, dash=(12, 10), until=u)
        if t > self.T_NEW0 and ra > 0:
            for colr, wd in ((INK, 9.0), (ROUTE, 5.0)):
                f.line(self.route_new(w), colr, wd, ra, arrow=True, until=smooth(self.T_NEW0, self.T_NEW1, t))
        f.flush_lines()
        # Wagen vor dem Rathaus: die drei, die in Kapitel 3 angekommen sind
        s0 = w.s_of_x(QUAY_EAST - 8)
        if t < self.T_CLOCK:
            for i in range(3):
                f.car(i, *f.along(s0 + (ARCHDUKE - i) * CAR_GAP_M))
        else:                                                   # gewendet: der erste Wagen steht jetzt im Westen
            d = 0.9 * max(0.0, t - self.T_START) ** 2           # langsames Anfahren (Meter)
            for i in range(3):
                f.car(i, *f.along(s0 - 8 + i * CAR_GAP_M - d))
        # die sechs Maenner: grau aus Kapitel 3
        for i, (ux, off) in enumerate(MEN):
            if i == 4:
                continue
            t0 = self.T_ARREST if i == 2 else self.T_SCATTER + 0.25 * (i if i < 2 else i - 1)
            a = 1 - smooth(t0, t0 + 0.9, t)
            x, y = f.quay(ux, off)
            f.man(i, x, y, color=GREY, alpha=a, halo=0.15)
        k = smoother((t - self.T_CROSS0) / (self.T_CROSS1 - self.T_CROSS0))
        x0, y0 = MEN[4][0], w.quay_y(MEN[4][0]) + MEN[4][1]
        ux, uy = x0 + (PRINCIP_SHOT[0] - x0) * k, y0 + (PRINCIP_SHOT[1] - y0) * k
        g = smooth(self.T_COLOUR, self.T_COLOUR + 1.6, t)
        colr = tuple(int(a + (b - a) * g) for a, b in zip(GREY, AMBER))
        x, y = f.scr(ux, uy)
        f.man(4, x, y, color=colr, halo=0.15 + 0.85 * g)

    def draw_top(self, f):
        C = self.C
        a = 1 - window(f.t, C[13] + 0.1, C[18] + 1.4, 0.6)       # ausgeblendet, solange die Kamera an der Bruecke ist
        if a <= 0.01:
            return
        x, y = f.scr(*TOWN_HALL)
        k = 6 * f.z
        f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
        label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, a, 3)


if __name__ == "__main__":
    main(SafeRoute())
