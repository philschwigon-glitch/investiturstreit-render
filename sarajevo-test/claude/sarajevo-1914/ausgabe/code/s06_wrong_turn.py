#!/usr/bin/env python3
"""Kapitel 6: The Wrong Turn? Aufruf siehe sarajevo.py."""
import math
from sarajevo import *
from s05_five_feet import FiveFeet, Z_MAX


class WrongTurn(Scene):
    name = "s06-wrong-turn"
    out = "ausgabe/kapitel/k6-the-wrong-turn.mp4"
    DETAIL = True
    SCRIPT = [
        ("That is the story as it is usually told. A lost driver. A wrong turn.", False),                               # 0
        ("In the most popular version, Princip has only wandered to that corner\nto buy himself a sandwich,", False),   # 1
        ("and history happens to drive up to his lunch.", True),                                                        # 2
        ("Let's check that against the street.", True),                                                                 # 3
        ("The sandwich first. It appears in no account from 1914.", False),                                             # 4
        ("Not one witness mentions it. The story turns up about ninety years later.", True),                            # 5
        ("Now the turn. Go back to the programme\nthat was announced before the visit.", False),                        # 6
        ("Along the quay to the Town Hall. Back along the quay.", False),                                               # 7
        ("Then right at the Latin Bridge, into Franz Joseph Street.", True),                                            # 8
        ("That is this corner.", True),                                                                                 # 9
        ("The drivers didn't get lost.\nThey drove the only route they had ever been given.", True),                    # 10
        ("And Princip wasn't standing at some random spot in the city.", False),                                        # 11
        ("He was standing on the announced route, at the one place\nwhere the cars were always going to slow down and turn.", True),  # 12
        ("Did he choose that corner on purpose? We don't know. He never said so.", False),                              # 13
        ("But chance didn't put that corner on the route. The programme did.", True),                                   # 14
        ("The plan to save the Archduke was a good one.", False),                                                       # 15
        ("It just never reached the front seat.", True),                                                                # 16
    ]
    HOLD = {9: 1.0}
    TAIL = 2.0

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        self.T_OUT0, self.T_OUT1 = C[7] + 0.2, C[7] + 2.2          # angekuendigte Route: Hinweg
        self.T_BACK0, self.T_BACK1 = C[7] + 2.5, C[8] + 3.0        # Rueckweg mit Rechtsabbieger
        self.T_PULSE = C[9] + 0.3                                  # "That is this corner."
        self.T_PANEL = C[15] + 0.3                                 # Tafel: neue Route hinten, alte vorn
        self.CAM = [(0.0, 2387.5, 486, 130), (C[3], 2387.5, 487, 170), (C[6], 2388, 488, 200),
                    (C[7] + 0.6, 2590, 545, 1050), (E[7] + 0.4, 2590, 545, 1050), (C[8] + 2.8, 2392, 494, 400),
                    (C[9] + 1.2, 2386, 491, 160), (C[15], 2380, 491, 170), (self.DUR, 2380, 491, 176)]
        self.five = FiveFeet()
        self.w = None

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 0.55 + 0.45 * smooth(60, 260, self.camera(t)[2])

    def glow(self, t):
        return 0.3 + 0.7 * smooth(60, 260, self.camera(t)[2])

    def clock(self, t):
        return "BEFORE", "11:00", 1.0

    # ---------------------------------------------------------------- Bild
    def route_out(self, w):
        return [(x, w.quay_y(x) - 6.0 / MY) for x in range(1900, QUAY_EAST + 1, 15)]

    def route_back(self, w):
        xs = list(range(QUAY_EAST, 2400, -15)) + [2394]
        return [(x, w.quay_y(x) + 6.0 / MY) for x in xs] + [(2382, 492), (2377.5, 505), (2374, 516)]

    def draw(self, f):
        t, w = f.t, f.world
        if self.w is not w:
            self.w = w
            self.five.paths(w)
            self.CARS, _ = self.five.cars(self.five.T_LEAVE - 0.1)          # eingefroren: der Stand vor der Abfahrt
        f.z = z = min(f.z, Z_MAX, max(0.098 * f.s, 0.8))
        g = 1 + 0.9 * (1 - smooth(230, 700, f.cw))                 # in der Nahaufnahme kraeftigere Linien
        if t > self.T_OUT0:
            for colr, wd in ((INK, 8.0 * g), (ROUTE, 4.0 * g)):
                f.line(self.route_out(w), colr, wd, 0.95, until=smooth(self.T_OUT0, self.T_OUT1, t))
        if t > self.T_BACK0:
            for colr, wd in ((INK, 9.0 * g), (ROUTE, 5.0 * g)):
                f.line(self.route_back(w), colr, wd, 1.0, arrow=True, until=smooth(self.T_BACK0, self.T_BACK1, t))
        f.flush_lines()
        for i in range(ARCHDUKE):
            f.car(i, *f.scr(*self.CARS[i]))
        px, py = f.scr(*PRINCIP_SHOT)
        f.man(4, px, py)
        f.car(ARCHDUKE, *f.scr(*CAR_HALT))
        for k0 in (0.0, 0.9):
            age = t - self.T_PULSE - k0
            if 0 <= age < 1.5:
                x, y = f.scr(2386.5, 486.5)
                f.ring(x, y, (30 + 150 * age / 1.5), 3.0, ROUTE, 230 * (1 - age / 1.5))

    def draw_top(self, f):
        t, C, E = f.t, self.C, self.E
        a = window(t, C[7] + 0.8, C[8] + 1.2, 0.6)
        x, y = f.scr(*TOWN_HALL)
        k = 6 * f.z
        if a > 0.01:
            f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
        label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, a, 3)
        x, y = f.quay(2600)
        label(f, "Programm", x - 40, y - 70, "THE ANNOUNCED PROGRAMME", "Inter-SemiBold.otf", 21, ROUTE, a, 3)
        a = window(t, C[8] + 0.4, C[8] + 2.6, 0.5)
        x, y = f.scr(2394.5, 462)
        label(f, "Latin Bridge", x + 30, y, "LATIN BRIDGE", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l")
        a = smooth(C[8] + 2.6, C[8] + 3.4, t)
        x, y = f.scr(2379, 509)
        label(f, "Franz Joseph Street", x + 90, y - 46, "FRANZ JOSEPH STREET", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l")
        # Tafel: die neue Route ueber den Ruecksitzen, die alte ueber dem Fahrer
        a = smooth(self.T_PANEL, self.T_PANEL + 0.7, t)
        if a > 0.01:
            cx, top = 390, 330
            box = card(f, "Sitz-Tafel", cx, top, [(" " * 98, font("Inter-Medium.otf", 20), TEXT, 0)] * 10, a)
            mx = (box[0] + box[2]) / 2
            fs = font("Inter-SemiBold.otf", 17)
            f.text("Sitz-Tafel#a", (mx - 135, top + 20), "ANNOUNCED ROUTE", fs, TEXT, a, 2, "m", shadow=False, check=False)
            f.text("Sitz-Tafel#b", (mx + 135, top + 20), "NEW ROUTE", fs, TEXT, a, 2, "m", shadow=False, check=False)
            f.text("Sitz-Tafel#c", (mx - 135, top + 252), "DRIVER", fs, TEXT_DIM, a, 2, "m", shadow=False, check=False)
            f.text("Sitz-Tafel#d", (mx + 135, top + 252), "BACK SEATS", fs, TEXT_DIM, a, 2, "m", shadow=False, check=False)
            lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            A = int(255 * a)
            q = lambda x, y: ((mx + x) * 2, (top + y) * 2)
            # links: Route mit Rechtsabbieger (Fahrt nach Westen = nach links, rechts abbiegen = nach oben)
            d.line([q(-85, 86), q(-150, 86), q(-150, 58)], fill=ROUTE + (A,), width=8, joint="curve")
            d.polygon([q(-150, 46), q(-160, 62), q(-140, 62)], fill=ROUTE + (A,))
            # rechts: geradeaus
            d.line([q(190, 78), q(96, 78)], fill=ROUTE + (A,), width=8)
            d.polygon([q(80, 78), q(98, 68), q(98, 88)], fill=ROUTE + (A,))
            # Wagen von oben, Front links
            d.rounded_rectangle([*q(-185, 118), *q(185, 232)], radius=44, outline=TEXT_DIM + (int(200 * a),), width=4)
            for sx, sy in ((-135, 196), (135, 154), (135, 196)):
                x, y = q(sx, sy)
                d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=INK + (A,))
                d.ellipse([x - 21, y - 21, x + 21, y + 21], fill=CAR + (A,))
            f.img.alpha_composite(lay.reduce(2))


if __name__ == "__main__":
    main(WrongTurn())
