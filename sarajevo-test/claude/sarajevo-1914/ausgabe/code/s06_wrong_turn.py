#!/usr/bin/env python3
"""Kapitel 6 (Aufnahme F5 komplett, 502,8 bis 582,55 s): kein Sandwich, die gestrichelte Linie war die angekuendigte
Route, die Ecke stand im Programm. Aufruf siehe sarajevo.py."""
from sarajevo import *
NEWR = (112, 232, 170)            # neue Route: gruen, hebt sich von der blauen angekuendigten ab
from s05_five_feet import FiveFeet, Z_MAX, PLAN, RED, TURN
from modell import inset, lerp5, sweep


class WrongTurn(Scene):
    name = "s06-wrong-turn"
    out = "ausgabe/kapitel/k6-the-wrong-turn.mp4"
    DETAIL = True
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("And that's where the story usually ends.", True),                                          # 0
        ("But you've been looking at this map the whole time.", True),                               # 1
        ("So maybe you've noticed something.", True),                                                # 2
        ("Everybody calls this the wrong turn. The driver got lost.", True),                         # 3
        ("And there's that famous bit where Princip only wandered over here\nto buy a sandwich,", False),   # 4
        ("and history just happened to pull up in front of him.", True),                             # 5
        ("First, there's no sandwich.", True),                                                       # 6
        ("Nobody who was there in 1914 mentions one.", True),                                        # 7
        ("That story turns up about ninety years later.", True),                                     # 8
        ("And second, look at the dashed line.", True),                                              # 9
        ("That's the route that was announced before the visit.", True),                             # 10
        ("The one anybody could know.", True),                                                       # 11
        ("Back along the quay and right at this bridge.", True),                                     # 12
        ("Right here, at this corner.", True),                                                       # 13
        ("So the driver wasn't lost.", True),                                                        # 14
        ("He was on the only route anyone had ever given him.", True),                               # 15
        ("And Princip? He's not standing in some random spot.", True),                               # 16
        ("He's standing on the announced route,", False),                                            # 17
        ("at the one place on this whole map\nwhere the car was always going to slow down and turn.", True),  # 18
        ("Did he pick it on purpose? We don't know.", True),                                         # 19
        ("But this corner didn't end up on the route by accident.", True),                           # 20
        ("It was part of the plan from the start.", True),                                                    # 21
        ("There were two lines on this map that morning.", True),                                    # 22
        ("The new one would have saved him.", True),                                                 # 23
        ("It just never made it to the front seat.", True),                                          # 24
    ]
    AUDIO0, LENGTH = 581.30, 78.50
    VOICE = [(581.78, 584.12), (584.64, 587.08), (587.58, 589.28), (590.52, 594.02), (594.60, 598.76), (598.76, 601.60), (602.46, 604.40), (605.12, 607.72), (608.10, 610.62), (611.44, 613.78), (614.38, 616.92), (617.42, 618.94), (619.36, 622.24), (622.98, 624.88), (625.92, 627.76), (628.30, 631.32), (631.80, 635.16), (635.70, 637.46), (637.72, 642.66), (643.54, 645.78), (646.28, 648.84), (649.32, 651.22), (652.28, 654.58), (655.14, 656.70), (657.24, 659.26)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_BACK = (C[0] + 1.6, C[0] + 2.8)                     # der Moment des Halts wird wieder aufgebaut
        self.T_DASH = C[9] + 0.5                                   # "look at the dashed line"
        self.T_DRAW = (C[12] + 0.1, E[12] + 0.2)                   # die angekuendigte Route laeuft noch einmal durch
        self.T_PULSE = WT[13][1] - 0.1                             # "Right here"
        self.T_SLOW = (C[18] + 1.6, E[18] + 0.3)                   # ein Wagen-Umriss wird langsamer und biegt ab
        self.T_TWO = C[22] + 0.2                                   # beide Linien
        self.CAM = [(0.0, 2385.5, 485.5, 84), (C[0] + 0.8, 2385.5, 485.5, 86), (C[0] + 3.2, 2388, 489, 210), (C[9], 2389, 490, 225),
                    (C[9] + 1.6, 2590, 545, 1050), (C[12] + 0.4, 2590, 545, 1050), (E[12] + 0.2, 2440, 506, 560),
                    (C[13] + 1.3, 2388, 491, 190), (C[18], 2390, 491, 210), (C[18] + 1.4, 2420, 498, 380), (C[19], 2400, 494, 300),
                    (C[22], 2396, 492, 290), (C[22] + 1.6, 2470, 508, 640), (self.DUR, 2462, 506, 620)]
        self.five = FiveFeet()
        self.w = None

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 0.55 + 0.45 * smooth(60, 260, self.camera(t)[2])

    def glow(self, t):
        return 0.3 + 0.7 * smooth(60, 260, self.camera(t)[2])

    def clock(self, t):
        return "BY", "11:30", 1 - smooth(self.C[0] + 1.0, self.C[0] + 1.8, t)

    # ---------------------------------------------------------------- Bild
    def route_back(self, w):
        return [(x, w.quay_y(x) + 2.6 / MY) for x in list(range(QUAY_EAST - 30, 2400, -15)) + [2394]] + TURN[1:]

    def draw(self, f):
        t, w, C = f.t, f.world, self.C
        if self.w is not w:
            self.w = w
            self.five.paths(w)
            self.CARS, _ = self.five.cars(self.five.T_LEAVE - 0.1)          # eingefroren: der Stand vor der Abfahrt
            self.SLOW = Path(self.route_back(w))
        f.z = z = min(f.z, Z_MAX, max(0.098 * f.s, 1.3 if f.cw > 170 else 0.8))
        back = smooth(*self.T_BACK, t)
        g = 1 + 0.9 * (1 - smooth(230, 700, f.cw))                 # in der Nahaufnahme kraeftigere Linien
        # die gestrichelte, angekuendigte Route
        da = smooth(C[1], C[1] + 1.0, t)
        fl = window(t, self.T_DASH, self.T_DASH + 2.2, 0.3) + window(t, C[17], C[17] + 1.8, 0.3) + window(t, C[21], C[21] + 1.6, 0.3)
        rb = self.route_back(w)
        two = smooth(self.T_TWO, self.T_TWO + 0.6, t)
        eo = 1 - smooth(self.DUR - 1.5, self.DUR - 0.4, t)       # Schluss: neue Route und vordere Wagen blenden aus, Kapitel 7 beginnt ohne sie
        two *= eo
        if two > 0.01:                                             # die neue Route: durchgezogen, geradeaus
            new = [(x, w.quay_y(x) - 1.2 / MY) for x in range(2860, 1900, -15)]
            hot = window(t, C[23], C[24], 0.3)
            f.line(new, INK, (9.0 + 3 * hot) * g, 0.9 * two, arrow=True)
            f.line(new, NEWR, (5.0 + 3 * hot) * g, two, arrow=True)
            if hot > 0.01:                                         # "The new one": laeuft noch einmal hell durch, mit einem Wagen, der geradeaus weiterfaehrt
                u = smooth(C[23] + 0.1, C[23] + 1.9, t)
                f.line(new, (255, 246, 220), 8.0 * g, hot, until=max(0.02, u))
                f.flush_lines()
                k = int(u * (len(new) - 1))
                hx, hy = f.scr(*new[k])
                f.glow(hx, hy, 60 * g, (255, 236, 190), 220 * hot)
                f.disc(hx, hy, 9 * g, INK, 255 * hot)
                f.disc(hx, hy, 6.5 * g, (255, 255, 255), 255 * hot)
        if da > 0.01:
            f.line(rb, INK, (9.0 + 4 * fl) * g, 0.9 * da)
            f.line(rb, PLAN, (4.0 + 3 * fl) * g, da * (0.8 + 0.2 * min(1.0, fl)) * (1 - 0.6 * window(t, C[23], C[24], 0.3)), dash=(12, 10))
            u = smooth(*self.T_DRAW, t)
            if 0 < u and t < C[14]:                                # sie laeuft noch einmal durch, diesmal durchgezogen
                a = 1 - smooth(C[14] - 0.8, C[14], t)
                f.line(rb, PLAN, 6.5 * g, a, until=u * 0.86, arrow=True)
        f.flush_lines()
        if C[10] <= t < C[12] + 0.3:                               # ein Punkt laeuft die angekuendigte Route ab
            ph = ((t - C[10]) / 2.6) % 1.0
            x, y = f.scr(*self.SLOW.at(self.SLOW.len * 0.86 * ph))
            f.glow(x, y, 30, PLAN, 200 * window(ph, 0, 1, 0.12))
            f.disc(x, y, 7, (236, 244, 255), 255 * window(ph, 0, 1, 0.12))
        for i in range(ARCHDUKE):
            (ux, uy), nx = self.CARS[i]
            x, y = f.scr(ux, uy)
            x2, y2 = f.scr(*nx)
            f.car(i, x, y, eo, math.atan2(y2 - y, x2 - x))
        # Wagen-Umriss: wird langsamer und biegt ab
        u = (t - self.T_SLOW[0]) / (self.T_SLOW[1] - self.T_SLOW[0])
        if 0 <= u <= 1:
            P = self.SLOW
            d0 = float(np.interp(-2470, -P.x[:30], P.s[:30]))
            d1 = float(np.interp(-2380, -P.x[::-1][:6][::-1], P.s[::-1][:6][::-1])) if False else d0 + 86
            d = d0 + (d1 - d0) * (1 - (1 - u) ** 2.6)              # schnell heran, dann immer langsamer
            ga = window(u, 0, 1, 0.1)
            x, y = f.scr(*P.at(d))
            sp = (1 - u) ** 1.6
            for k in range(1, 6):
                xx, yy = f.scr(*P.at(d - 3.0 * k * sp))
                f.disc(xx, yy, (7.5 - k) * z, CAR, 150 * ga * (1 - k / 6) * sp)
            f.ring(x, y, 14.5 * z, 2.0 * z, CAR, 245 * ga)
        px, py = f.scr(*self.five.princip(1e9))        # derselbe Platz wie am Ende von Kapitel 5 (ein halber Meter vorgetreten)
        if t < self.T_BACK[0]:                                     # wie am Ende von Kapitel 5: die Menge um ihn
            for j in range(11):
                ang = j * 2 * math.pi / 11 + 0.3
                r = 31 * z + (4 * z if j % 2 else 0)
                a0 = 1 - smooth(self.T_BACK[0] - 0.8, self.T_BACK[0], t)
                f.disc(px + r * math.cos(ang), py + r * math.sin(ang) * 0.92, 8.5 * z, INK, 255 * a0)
                f.disc(px + r * math.cos(ang), py + r * math.sin(ang) * 0.92, 6.5 * z, (214, 222, 236), 255 * a0)
        f.man(4, px, py)
        f.car(ARCHDUKE, *f.scr(*CAR_HALT), back)
        for t0, colr in ((self.T_PULSE, PLAN), (self.T_PULSE + 0.9, PLAN), (C[16] + 0.4, AMBER), (C[17] + 0.3, AMBER), (C[20] + 0.6, PLAN)):
            age = t - t0
            if 0 <= age < 1.5:
                x, y = (px, py) if colr == AMBER else f.scr(2386.5, 486.5)
                f.ring(x, y, (30 + 150 * age / 1.5), 3.0, colr, 230 * (1 - age / 1.5))

    def claim(self, f, name, top, head, quote, t_in, t_strike, verdict, t_out):
        t = f.t
        a = smooth(t_in, t_in + 0.3, t) * (1 - smooth(t_out - 0.3, t_out, t))
        if a <= 0.01:
            return
        fs, fq, fm = font("Inter-Bold.otf", 23), font("Inter-SemiBold.otf", 31), font("Inter-Medium.otf", 25)
        k = smooth(t_strike, t_strike + 0.35, t)
        dim = 1 - 0.5 * k
        box = card(f, name, 350, top, [(head, fs, tuple(int(c * dim) for c in TEXT_WARM), 3), (quote, fq, tuple(int(c * dim) for c in TEXT), 0.5),
                                       (verdict if k > 0.5 else " " * len(verdict), fm, (120, 220, 160), 0.5)], a)
        if k > 0.01 and box:
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            y = box[1] + 68
            ImageDraw.Draw(lay).line([box[0] + 14, y, box[0] + 14 + (box[2] - box[0] - 28) * k, y], fill=RED + (int(255 * a),), width=4)
            f.img.alpha_composite(lay)

    def draw_top(self, f):
        t, C, E, WT, w = f.t, self.C, self.E, self.WORDT, f.world
        fb, fm, fs = font("InterDisplay-Bold.otf", 50), font("Inter-Medium.otf", 25), font("Inter-Bold.otf", 23)
        fq = font("Inter-SemiBold.otf", 28)
        a = window(t, C[0] + 0.3, C[3] - 0.2, 0.3)
        l2 = "you've been looking at this map the whole time" if C[1] <= t < C[2] else "maybe you've noticed something" if t >= C[2] else " " * 44
        nix(f, "Tafel Ende", 390, 250, [("WHERE THE STORY USUALLY ENDS", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        BOX = (1090, 204, 740, 460)
        a = window(t, C[3] + 0.5, C[9] - 0.2, 0.35)
        if a > 0.01:                                            # 3D-Einblendung: die Ecke, langsam umkreist
            tg = (2386.8, 484.8)
            A5, B5 = tg + (30.0, -50.0, 26.0), tg + (20.0, 30.0, 20.0)
            u = (t - C[3]) / (C[9] - C[3])
            title = "“THE DRIVER GOT LOST”?" if t < C[4] else "“JUST BUYING A SANDWICH”?" if t < C[6] else "NO SANDWICH IN ANY 1914 ACCOUNT"
            inset(f, "Modell Ecke", BOX, a, lerp5(A5, B5, u), "", cut=sweep(A5, B5),
                  men=[(4, 1.0, 0.0, self.five.princip(1e9))], cars=[(CAR_HALT[0], CAR_HALT[1], self.five.HALT_ANG, True)])
        a = window(t, C[16] + 0.3, C[19] - 0.2, 0.35)
        if a > 0.01:                                            # 3D-Einblendung: hier muss jeder Wagen langsam werden und abbiegen
            P = self.five.P_TURN
            A5, B5 = (2389.0, 487.0, 44.0, -40.0, 30.0), (2388.0, 487.0, 34.0, -18.0, 24.0)
            u = (t - C[16]) / (C[19] - C[16])
            cars = []
            v = (t - self.T_SLOW[0]) / (self.T_SLOW[1] - self.T_SLOW[0])
            if v >= 0:
                d = self.five.D_CORNER - 62 + 82 * (1 - (1 - min(1.0, v)) ** 2.4)
                (x0, y0), (x1, y1) = P.at(d), P.at(d + 1.5)
                cars = [(x0, y0, math.atan2((y1 - y0) * MY, (x1 - x0) * MX), True)]
            title = "NOT SOME RANDOM SPOT" if t < C[17] else "ON THE ANNOUNCED ROUTE" if v < 0 else "EVERY CAR HAS TO SLOW DOWN HERE"
            inset(f, "Modell Langsam", BOX, a, lerp5(A5, B5, u), "", cut=sweep(A5, B5),
                  men=[(4, 1.0, 0.0, self.five.princip(1e9))], cars=cars)
        # die zwei Behauptungen
        self.claim(f, "Behauptung 1", 236, "THE USUAL STORY · 1", "“The driver got lost.”", C[3] + 0.3, C[14] + 0.2, "No: he drove the announced route", C[16] - 0.2)
        self.claim(f, "Behauptung 2", 388, "THE USUAL STORY · 2", "“Princip was just buying a sandwich.”", WT[4][-3] - 0.3, C[6] + 0.4, "No witness from 1914 mentions one", C[9] - 0.2)
        a = window(t, C[8] + 0.2, C[9] - 0.2, 0.3)
        if a > 0.01:                                            # 1914 ... rund 90 Jahre spaeter
            box = card(f, "Tafel 90", 350, 546, [(" " * 60, fm, TEXT, 0), ("the sandwich first turns up about 90 years later", fm, TEXT, 0.5)], a)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(lay)
            x0, x1, y = box[0] + 60, box[2] - 60, box[1] + 30
            u = smooth(C[8] + 0.4, C[8] + 1.6, t)
            d.line([x0, y, x0 + (x1 - x0) * u, y], fill=TEXT_DIM + (int(255 * a),), width=3)
            for x, lab, on in ((x0, "1914", 1.0), (x1, "+ 90 years", smooth(0.9, 1.0, u))):
                d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=TEXT_WARM + (int(255 * a * on),))
            f.img.alpha_composite(lay)
            f.text("Tafel 90#a", (x0, y - 22), "1914", font("Inter-Bold.otf", 17), TEXT_WARM, a, 1, "m", shadow=False, check=False)
        # die angekuendigte Route
        wide = f.cw > 900
        a = window(t, C[10] + 0.2, C[13] - 0.1, 0.3)
        if a > 0.01:
            l2 = "published before the visit" if t < C[11] else "the one anybody could know" if t < C[12] else "back along the quay, right at this bridge"
            nix(f, "Tafel Programm", 350, 392, [("THE DASHED LINE", fb, PLAN, 2), ("= THE ANNOUNCED ROUTE", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        if wide:
            a = window(t, C[9] + 1.8, C[12] + 0.6, 0.3)
            x, y = f.scr(*TOWN_HALL)
            k = 6 * f.z
            if a > 0.01:
                f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
            label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, a, 3)
            x, y = f.scr(2394.5, 462)
            label(f, "Latin Bridge", x + 26, y + 18, "LATIN BRIDGE", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l")
        a = window(t, self.T_PULSE, C[14] - 0.2, 0.3)
        nix(f, "Tafel Ecke", 350, 392, [("RIGHT HERE", fb, PLAN, 2), ("at this corner", fm, TEXT, 0.5)], a)
        # Princip
        a = window(t, C[16] + 0.3, C[19] - 0.2, 0.3)
        if a > 0.01:
            if t < C[17]:
                lines = [("AND PRINCIP?", fb, AMBER, 2), ("not some random spot", fm, TEXT, 0.5)]
            elif t < C[18]:
                lines = [("ON THE ANNOUNCED ROUTE", fb, AMBER, 2), (" " * 30, fm, TEXT, 0.5)]
            else:
                lines = [("ON THE ANNOUNCED ROUTE", fb, AMBER, 2), ("at the one place where every car", fm, TEXT, 0.5), ("has to slow down and turn", fm, TEXT, 0.5)]
            nix(f, "Tafel Princip", 330, 236, lines, a)
        a = window(t, C[19] + 0.2, C[20] - 0.2, 0.3)
        nix(f, "Tafel Absicht", 350, 250, [("ON PURPOSE?", fb, TEXT_WARM, 2), ("We don't know." if t >= WT[19][5] - 0.2 else " " * 16, fq, TEXT, 0.5)], a)
        a = window(t, C[20] + 0.3, C[22] - 0.2, 0.3)
        if t < C[21]:
            nix(f, "Tafel Zufall", 350, 250, [("NOT BY ACCIDENT", fb, TEXT_WARM, 2), ("this corner was on the route", fm, TEXT, 0.5)], a)
        else:
            nix(f, "Tafel Zufall", 350, 250, [("PART OF THE PLAN", fb, PLAN, 2), ("FROM THE START", fb, PLAN, 2)], a)
        # zwei Linien
        two = smooth(self.T_TWO + 1.2, self.T_TWO + 1.6, t) * (1 - smooth(self.DUR - 1.5, self.DUR - 0.4, t))
        if two > 0.01:
            x, y = f.quay(2640, -8.5 / MY)
            label(f, "Route neu", x, y + 40, "NEW ROUTE", "Inter-Bold.otf", 22, NEWR, two, 4, check=False)
            x, y = f.scr(2262, 528)
            label(f, "Route alt", x, y + 36, "ANNOUNCED ROUTE", "Inter-Bold.otf", 22, PLAN, two, 4, check=False)
            if t < C[23]:
                lines = [("TWO LINES", fb, TEXT_WARM, 2), ("on this map that morning", fm, TEXT, 0.5)]
            elif t < C[24]:
                lines = [("THE NEW ONE", fb, NEWR, 2), ("would have saved him", fm, TEXT, 0.5)]
            else:
                lines = [("THE NEW ONE", fb, NEWR, 2), ("never made it", fm, TEXT, 0.5), ("to the front seat", fm, TEXT, 0.5)]
            nix(f, "Tafel Zwei", 350, 250, lines, two)


if __name__ == "__main__":
    main(WrongTurn())
