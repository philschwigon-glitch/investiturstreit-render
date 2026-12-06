#!/usr/bin/env python3
"""Kapitel 4 (Aufnahme F5 komplett, 305,1 bis 388,2 s): Rathaus, die geplante und die neue Route, Princip wechselt
die Strassenseite. Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import inset, lerp5, sweep

RED = (232, 72, 60)
SOPHIE = (244, 214, 170)
PLAN = (96, 170, 255)                # geplante Route: kraeftiger als ROUTE, damit sie auf der hellen Strasse steht


class SafeRoute(Scene):
    name = "s04-the-safe-route"
    out = "ausgabe/kapitel/k4-the-safe-route.mp4"
    DETAIL = True
    WORDS = "woerter-f5-komplett-gekuerzt.json"
    SCRIPT = [
        ("So, the Town Hall.", True),                                                               # 0
        ("The mayor starts reading out his welcome speech\nlike nothing's happened,", False),       # 1
        ("and Franz Ferdinand just cuts him off.", True),                                           # 2
        ("Something like, “I come here as your guest,\nand you greet me with bombs?”", True),       # 3
        ("Sophie leans in, says something quietly, and he calms down.", True),                      # 4
        ("And then they've got to work out: how do we get him out of here?", True),                 # 5
        ("Here's the route they'd planned.", True),                                                 # 6
        ("Back along the quay, then right into the old town.", True),                               # 7
        ("Narrow streets, crowds, slow.", True),                                                    # 8
        ("So they change it. New plan.", True),                                                     # 9
        ("Skip the turn. Straight down the quay, fast.", True),                                     # 10
        ("No stopping. All the way to the hospital.", True),                                        # 11
        ("Because the Archduke wants to see the men who got hurt.", True),                          # 12
        ("And look at it. That's a good plan.", True),                                              # 13
        ("Wide road, high speed.", True),                                                           # 14
        ("Three of those six just watched a fast car go right past them.", True),                   # 15
        ("Meanwhile, the six.", True),                                                              # 16
        ("One's been arrested.", True),                                                             # 17
        ("Most of the others drift off into the crowd.", True),                                     # 18
        ("But watch number five.", True),                                                           # 19
        ("Princip started out here, on the riverside, by the second bridge.", True),                # 20
        ("He crosses the road. That's all.", True),                                                 # 21
        ("He stops on this corner, outside a delicatessen.", True),                                 # 22
        ("And with the new route, that doesn't matter.", True),                                     # 23
        ("The car comes down the quay, goes straight past this corner,", False),                    # 24
        ("flat out, and he's got no chance. Same as before.", True),                                # 25
        ("Quarter to eleven. They get back in the car,", False),                                    # 26
        ("and as far as anyone in it knows, the worst is behind them.", True),                      # 27
    ]
    AUDIO0, LENGTH = 304.55, 83.1
    VOICE = shifted([(305.7, 307.58), (308.2, 311.36), (311.66, 313.78), (314.34, 318.08), (318.96, 322.66), (323.34, 326.6),
                     (327.32, 328.58), (329.02, 331.94), (331.94, 334.78), (335.46, 337.04), (337.46, 340.1), (340.46, 342.52),
                     (342.86, 345.34), (345.9, 347.92), (348.5, 350.02), (350.56, 353.78), (354.74, 356.08), (356.82, 357.72),
                     (358.34, 360.28), (360.84, 362.18), (363.04, 366.08), (366.7, 368.52), (369.04, 371.8), (372.42, 374.18),
                     (374.52, 377.44), (377.72, 380.74), (381.76, 384.16), (384.62, 387.82)], 0.55, 36.6)

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_M_HALL = (0.0, C[6] - 0.5)                        # 3D-Einblendung Rathaus
        self.T_OLD = (C[6] + 0.3, WT[7][4])                      # geplante Route: am Quai zurueck ...
        self.T_TURN = (WT[7][4], E[7])                           # ... dann rechts in die Altstadt
        self.T_DASH = C[9] + 0.3                                 # "So they change it": die alte Route verblasst
        self.T_X = C[10] + 0.1                                   # "Skip the turn": Kreuz an der Abzweigung
        self.T_NEW = (WT[10][3] - 0.1, E[11])                    # neue Route, geradeaus
        self.T_HOSP = WT[11][-1] - 0.3
        self.T_THREE = C[15] + 0.2                               # Nr. 4, 5, 6 blitzen auf
        self.T_ROUTE_OFF = C[16] - 1.0                           # Routen verblassen (die neue bleibt schwach)
        self.T_ARREST = C[17] + 0.1
        self.T_SCATTER = C[18] + 0.5
        self.T_FIVE = C[19] + 0.3
        self.T_START = WT[20][3] - 0.1                           # "here": sein alter Platz
        self.T_CROSS = (C[21] + 0.2, C[21] + 1.6)                # er wechselt die Strassenseite
        self.T_CORNER = WT[22][4] - 0.1
        self.T_GHOST = (C[24] + 0.3, C[25] + 1.4)                # ein Wagen-Umriss faehrt die neue Route entlang
        self.T_CLOCK = C[26] + 0.1
        self.T_GO = C[27] + 2.0                                  # die Kolonne setzt sich in Bewegung
        self.BOX = (1030, 206, 810, 520)
        self.CAM = [(0.0, 2970, 598, 780), (C[6] - 0.15, 2975, 599, 760), (C[6] + 0.9, 2590, 545, 1000), (C[9], 2590, 545, 1000),
                    (C[10] + 1.2, 2360, 478, 1500), (C[16] - 0.4, 2350, 476, 1480), (C[16] + 0.8, 2400, 468, 880), (C[17] - 0.25, 2400, 468, 870), (C[17] + 0.8, 2116, 384, 330), (C[19] - 0.1, 2116, 386, 320),
                    (C[19] + 1.3, 2335, 480, 300), (C[23], 2338, 481, 290), (C[23] + 1.2, 2330, 478, 520), (C[26] - 0.4, 2330, 478, 520),
                    (C[26] + 1.0, 2960, 596, 800), (self.DUR, 2950, 594, 780)]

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
        return ("BEFORE", "10:30", min(1.0, a)) if t < self.T_CLOCK else ("ABOUT", "10:45", min(1.0, a))

    # ---------------------------------------------------------------- Bild
    def route_quay(self, w):
        return [(x, w.quay_y(x) + 7.5 / MY) for x in list(range(QUAY_EAST - 30, 2400, -15)) + [2394]]

    TURN = [(2394, 490), (2380, 496), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2150, 517)]

    def route_new(self, w):
        return [(x, w.quay_y(x) - 8.5 / MY) for x in range(QUAY_EAST - 30, 1700, -15)]

    def princip(self, w, t):
        k = smoother((t - self.T_CROSS[0]) / (self.T_CROSS[1] - self.T_CROSS[0]))
        x0, y0 = MEN[4][0], w.quay_y(MEN[4][0]) + MEN[4][1]
        x1, y1 = PRINCIP_CORNER[0], w.quay_y(PRINCIP_CORNER[0]) + 7.0        # Ecke Franz-Joseph-Strasse, auf dem Gehsteig
        return x0 + (x1 - x0) * k, y0 + (y1 - y0) * k

    def draw(self, f):
        t, w, z = f.t, f.world, f.z
        if self.near(t):
            f.z = z = min(z, 2.6)
        C = self.C
        off = smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.0, t)
        back = smooth(C[23], C[23] + 0.6, t) * (1 - smooth(C[26] - 0.6, C[26], t))       # "with the new route": sie leuchtet wieder
        dash = smooth(self.T_DASH, self.T_DASH + 0.7, t)
        if t > self.T_OLD[0] and off < 1:
            oa = (1 - off) * (1 - 0.45 * dash)
            for pts, u in ((self.route_quay(w), smooth(*self.T_OLD, t)), (self.TURN, smooth(*self.T_TURN, t))):
                f.line(pts, INK, 12.0, 0.95 * oa, until=u)
                f.line(pts, PLAN, 6.0, oa, until=u, dash=(12, 10) if dash > 0.5 else None, arrow=pts is self.TURN and dash < 0.5)
        na = max(1 - off, back)
        if t > self.T_NEW[0] and na > 0.01:
            for colr, wd in ((INK, 9.0), (ROUTE, 5.0)):
                f.line(self.route_new(w), colr, wd, na, arrow=True, until=smooth(self.T_NEW[0], self.T_NEW[1] - 0.8, t))
        f.flush_lines()
        xa = window(t, self.T_X, self.T_ROUTE_OFF, 0.25)
        if xa > 0.01:                                           # Kreuz ueber der Abzweigung
            x, y = f.scr(2378, 505)
            r = 15 * z
            f.patch(x, y, r + 4, lambda d, a, b, q: [d.line([a - r * q, b - sg * r * q, a + r * q, b + sg * r * q], fill=RED + (int(255 * xa),), width=max(2, int(5 * z * q))) for sg in (1, -1)])
        # Wagen vor dem Rathaus: die drei, die angekommen sind
        s0 = w.s_of_x(QUAY_EAST - 8)
        if t < self.T_CLOCK:
            for i in range(3):
                s = s0 + (ARCHDUKE - i) * CAR_GAP_M
                f.car(i, *f.along(s), 1.0, f.quay_angle(s))
        else:                                                   # gewendet: der erste Wagen steht jetzt im Westen
            d = 0.9 * max(0.0, t - self.T_GO) ** 2
            for i in range(3):
                s = s0 - 8 + i * CAR_GAP_M - d
                f.car(i, *f.along(s), 1.0, f.quay_angle(s))
        # Wagen-Umriss auf der neuen Route: so wuerde er an der Ecke vorbeifahren
        u = (t - self.T_GHOST[0]) / (self.T_GHOST[1] - self.T_GHOST[0])
        if 0 <= u <= 1:
            gx = 2560 - (2560 - 2322) * u
            x, y = f.scr(gx, w.quay_y(gx) - 8.5 / MY)
            ga = window(u, 0, 1, 0.12)
            for k in range(5):                                  # Fahrtstreifen
                xx, yy = f.scr(gx + 5 * k, w.quay_y(gx + 5 * k) - 8.5 / MY)
                f.disc(xx, yy, (7.5 - k) * z, CAR, 150 * ga * (1 - k / 5))
            f.ring(x, y, 14.5 * z, 2.0 * z, CAR, 245 * ga)
        # die sechs Maenner: grau aus Kapitel 3
        for i, (ux, off_) in enumerate(MEN):
            if i == 4:
                continue
            DRIFT = {0: (-16, 22), 1: (6, 26), 3: (14, 22), 5: (-30, 26)}
            if i == 2:                                          # festgenommen: roter Ring bleibt, dann wird er weggefuehrt
                k = smooth(self.T_ARREST + 1.2, C[19] - 0.3, t)
                a = 1 - smooth(C[19] - 0.9, C[19] - 0.2, t)
                x, y = f.scr(ux - 26 * k, w.quay_y(ux - 26 * k) + off_)
                ra = smooth(self.T_ARREST, self.T_ARREST + 0.25, t) * a
                if ra > 0.01:
                    f.ring(x, y, 21 * z, 3.0, RED, 240 * ra)
                    for sg in (-1, 1):                          # zwei Polizisten links und rechts
                        f.disc(x + sg * 30 * z, y - 4 * z, 8.5 * z, INK, 255 * ra)
                        f.disc(x + sg * 30 * z, y - 4 * z, 6.5 * z, (120, 160, 230), 255 * ra)
            else:                                               # die anderen treiben in die Menge ab
                t0 = self.T_SCATTER + 0.2 * (i if i < 2 else i - 1)
                k = smoother((t - t0) / 2.2)
                a = 1 - smooth(t0 + 0.8, t0 + 2.2, t)
                dx, dy = DRIFT[i]
                x, y = f.scr(ux + dx * k, w.quay_y(ux) + off_ + dy * k)
            tt = t - self.T_THREE - 0.15 * (i - 3)
            if i in (3, 5) and 0 <= tt < 1.0:
                f.ring(x, y, (16 + 40 * tt) * z, 2.4, (255, 255, 255), 230 * (1 - tt))
            f.man(i, x, y, color=GREY, alpha=a, halo=0.15)
        sa = window(t, self.T_START, C[23], 0.3)
        if sa > 0.01:                                           # sein alter Platz: leerer Ring
            x, y = f.quay(*MEN[4])
            f.ring(x, y, 15 * z, 2.0, GREY, 220 * sa)
        ux, uy = self.princip(w, t)
        x, y = f.scr(ux, uy)
        for t0 in (self.T_THREE - 0.15, self.T_FIVE):
            if 0 <= t - t0 < 1.8:
                ph = ((t - t0) / 0.9) % 1.0
                f.ring(x, y, (16 + 44 * ph) * z, 2.6, (255, 255, 255), 230 * (1 - ph))
        g = smooth(self.T_FIVE, self.T_FIVE + 0.8, t)
        colr = tuple(int(a + (b - a) * g) for a, b in zip(GREY, AMBER))
        f.man(4, x, y, color=colr, halo=0.15 + 0.85 * g)

    def inside(self, f):
        """Schematische Innenansicht: Buergermeister, Franz Ferdinand, Sophie. Rede bricht ab, Zitat, sie beugt sich zu ihm."""
        t, C, WT = f.t, self.C, self.WORDT
        a = window(t, C[1] - 0.2, C[6] - 0.5, 0.35)
        if a <= 0.01:
            return
        x0, y0, bw, bh = 96, 206, 810, 520
        Q = 2
        lay = Image.new("RGBA", (W * Q, H * Q), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = lambda v=255: int(v * a)
        P = lambda x, y: ((x0 + x) * Q, (y0 + y) * Q)
        d.rectangle([*P(-10, -10), *P(bw + 10, bh + 46)], fill=(8, 12, 20, A(244)), outline=(52, 66, 90, A()), width=2 * Q)
        d.rectangle([*P(0, 0), *P(bw, bh)], fill=(14, 20, 33, A()))
        for i in range(9):                                   # Parkett und Saeulen: nur Andeutung eines Saals
            d.line([*P(i * 101, 392), *P(i * 101 - 60, bh)], fill=(24, 32, 50, A()), width=Q)
        d.line([*P(0, 392), *P(bw, 392)], fill=(34, 44, 66, A()), width=2 * Q)
        for cx in (40, 770):
            d.rectangle([*P(cx - 14, 60), *P(cx + 14, 392)], fill=(20, 28, 44, A()), outline=(34, 44, 66, A()), width=Q)
        fl, fn_, fq, fbig = (font("Inter-Bold.otf", 19 * Q), font("Inter-Medium.otf", 17 * Q), font("Inter-SemiBold.otf", 29 * Q),
                             font("InterDisplay-Bold.otf", 50 * Q))

        def dot(x, y, r, colr, ring=None):
            cx, cy = P(x, y)
            d.ellipse([cx - (r + 4) * Q, cy - (r + 4) * Q, cx + (r + 4) * Q, cy + (r + 4) * Q], fill=INK + (A(),))
            d.ellipse([cx - r * Q, cy - r * Q, cx + r * Q, cy + r * Q], fill=colr + (A(),))
            if ring:
                rr = r + 9
                d.ellipse([cx - rr * Q, cy - rr * Q, cx + rr * Q, cy + rr * Q], outline=ring, width=3 * Q)

        def bubble(x, y, w_, h_, tipx, al, fill=(22, 30, 48), line=(70, 88, 120)):
            d.rounded_rectangle([*P(x, y), *P(x + w_, y + h_)], radius=16 * Q, fill=fill + (int(245 * al * a),), outline=line + (int(255 * al * a),), width=2 * Q)
            d.polygon([P(tipx - 14, y + h_ - 1), P(tipx + 14, y + h_ - 1), P(tipx, y + h_ + 22)], fill=fill + (int(245 * al * a),))
            d.line([P(tipx - 14, y + h_), P(tipx, y + h_ + 22), P(tipx + 14, y + h_)], fill=line + (int(255 * al * a),), width=2 * Q)

        angry = smooth(C[2], C[2] + 0.4, t) * (1 - smooth(WT[4][6] - 0.2, WT[4][6] + 0.8, t))
        lean = smoother((t - C[4] - 0.1) / 1.0)
        ask = smooth(C[5] + 1.5, C[5] + 1.9, t)
        MX_, FX, SX = 170, 560, 668 - 50 * lean
        for i in range(7):                                   # Wuerdentraeger hinter dem Buergermeister
            dot(60 + i * 36 - (18 if i % 2 else 0), 425 + (26 if i % 2 else 0), 9, (70, 80, 100))
        dot(MX_, 350, 20, (176, 190, 214))
        ring = RED + (A(255 * angry),) if angry > 0.02 else None
        dot(FX, 350, 22, CAR, ring)
        dot(SX, 352, 19, SOPHIE)
        for x, name, colr in ((MX_, "THE MAYOR", TEXT), (FX - 14, "FRANZ FERDINAND", TEXT), (700, "SOPHIE", SOPHIE)):
            d.text(P(x, 404), name, font=fl, fill=colr + (A(),), anchor="mm")
        # Rede des Buergermeisters: Zeilen laufen, dann bricht sie ab
        sp = (1 - ask) * (1 - 0.55 * smooth(C[2] + 0.2, C[2] + 0.7, t))
        if sp > 0.01:
            bubble(60, 150, 280, 132, MX_, sp)
            d.text(P(200, 172), "WELCOME SPEECH", font=font("Inter-Bold.otf", 15 * Q), fill=TEXT_DIM + (int(255 * sp * a),), anchor="mm")
            n = min(1.0, (t - C[1]) / max(0.1, C[2] - C[1])) * 4
            for i in range(4):
                k = min(1.0, max(0.0, n - i))
                if k > 0:
                    d.line([*P(84, 198 + i * 20), *P(84 + (232 if i < 3 else 150) * k, 198 + i * 20)], fill=(150, 162, 186, int(255 * sp * a)), width=5 * Q)
            cut = smooth(C[2] + 0.1, C[2] + 0.45, t)
            if cut > 0:
                d.line([*P(70, 272), *P(70 + 260 * cut, 272 - 112 * cut)], fill=RED + (int(255 * (1 - ask) * a),), width=6 * Q)
        # Zitat
        qa = smooth(C[3] - 0.1, C[3] + 0.3, t) * (1 - smooth(C[5] + 1.1, C[5] + 1.5, t))
        if qa > 0.01:
            bubble(330, 40, 456, 200, FX, qa, fill=(34, 24, 26), line=RED)
            w3 = WT[3]
            l1, l2 = "“I come here as your guest,", "and you greet me with bombs?”"
            d.text(P(558, 92), l1, font=fq, fill=TEXT + (int(255 * qa * a),), anchor="mm")
            d.text(P(558, 136), l2, font=fq, fill=TEXT_WARM + (int(255 * qa * a * smooth(w3[9] - 0.15, w3[9] + 0.15, t)),), anchor="mm")
            d.text(P(558, 200), "roughly, as reported", font=fn_, fill=TEXT_DIM + (int(255 * qa * a),), anchor="mm")
        elif t < C[3]:
            ca = smooth(C[2] + 0.3, C[2] + 0.6, t)
            if ca > 0.01:
                d.text(P(FX, 280), "cuts him off", font=fn_, fill=TEXT_WARM + (int(255 * ca * a),), anchor="mm")
        # Sophie
        sa = window(t, C[4] + 0.6, C[5] + 1.3, 0.3)
        if sa > 0.01:
            calm = t >= WT[4][6] - 0.1
            d.text(P(690, 300), "he calms down" if calm else "says something quietly", font=fn_, fill=SOPHIE + (int(255 * sa * a),), anchor="mm")
        if ask > 0.01:
            d.text(P(bw / 2, 150), "HOW DO WE GET HIM", font=fbig, fill=TEXT_WARM + (int(255 * ask * a),), anchor="mm")
            d.text(P(bw / 2, 214), "OUT OF HERE?", font=fbig, fill=TEXT_WARM + (int(255 * ask * a),), anchor="mm")
        f.img.alpha_composite(lay.reduce(Q))
        if f.col is not None:
            f.col["texts"].append(("Innenansicht", (x0 - 10, y0 - 10, x0 + bw + 10, y0 + bh + 46)))
        f.text("Innenansicht#a", (x0, y0 + bh + 11), "INSIDE THE TOWN HALL", font("Inter-SemiBold.otf", 19), TEXT, a, 3, "l", shadow=False, check=False)
        f.text("Innenansicht#b", (x0 + bw, y0 + bh + 13), "Schematic · positions assumed", font("Inter-Medium.otf", 15), TEXT_DIM, a * 0.9, 0.5, "r", shadow=False, check=False)

    def draw_top(self, f):
        t, C, w, z = f.t, self.C, f.world, f.z
        fb, fm, fs = font("InterDisplay-Bold.otf", 46), font("Inter-Medium.otf", 21), font("Inter-Bold.otf", 21)
        fq = font("Inter-SemiBold.otf", 27)
        g5 = smooth(self.T_FIVE, self.T_FIVE + 0.8, t)
        counter(f, [(tuple(int(a + (b - a) * g5) for a, b in zip(GREY, AMBER)) if i == 4 else GREY, 1.0) for i in range(6)], 1.0)
        # Rathaus
        a = window(t, *self.T_M_HALL, 0.35) if t > 0.4 else 1.0
        if a > 0.01:
            A5, B5 = (2842, 606, 96.0, 44.0, 20.0), (2838, 610, 120.0, 8.0, 30.0)
            inset(f, "Modell Rathaus", self.BOX, a, lerp5(A5, B5, t / self.T_M_HALL[1]), "THE TOWN HALL", mark=True, cut=sweep(A5, B5),
                  cars=[w.s_of_x(QUAY_EAST - 8) + (ARCHDUKE - i) * CAR_GAP_M for i in range(3)])
        self.inside(f)
        # Routen
        off = smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.0, t)
        dash = smooth(self.T_DASH, self.T_DASH + 0.7, t)
        if t > self.T_OLD[0] and off < 1:
            a = (1 - off) * smooth(self.T_OLD[0] + 0.3, self.T_OLD[0] + 0.7, t)
            chk = f.cw < 1020 or f.cw > 1460
            x, y = f.quay(2640, 6.0 / MY)
            label(f, "Route alt", x + 20, y + 84, "PLANNED ROUTE", "Inter-Bold.otf", 22, PLAN, a * (1 - 0.5 * dash), 4, check=chk)
            x, y = f.scr(2290, 531)
            label(f, "Altstadt", x, y - 36, "INTO THE OLD TOWN", "Inter-SemiBold.otf", 20, TEXT, a * smooth(self.T_TURN[0] + 0.4, self.T_TURN[0] + 0.8, t) * (1 - 0.5 * dash), 3, check=chk)
            if t < self.T_DASH:
                card(f, "Tafel Alt", 330, 250, [("THE PLANNED ROUTE", fs, TEXT_WARM, 3), ("narrow streets · crowds · slow" if t >= C[8] else " " * 30, fm, TEXT, 0.5)], a * (1 - smooth(self.T_DASH - 0.3, self.T_DASH, t)))
            else:
                l2 = "skip the turn" if t < self.T_NEW[0] else "straight down the quay, fast" if t < C[11] else "no stopping · all the way to the hospital"
                l3 = "the Archduke wants to see the wounded" if C[12] <= t < C[13] else "wide road · high speed" if t >= C[14] else " " * 30
                card(f, "Tafel Neu", 330, 250, [("NEW PLAN" if t < C[13] else "A GOOD PLAN", fb, TEXT_WARM, 2), (l2, fm, TEXT, 0.5), (l3, fm, TEXT, 0.5)], (1 - off) * smooth(self.T_DASH, self.T_DASH + 0.3, t))
            x, y = f.quay(1800, -8.5 / MY)
            label(f, "Spital", x, y - 34, "TO THE HOSPITAL", "Inter-Bold.otf", 22, ROUTE, (1 - off) * smooth(self.T_HOSP, self.T_HOSP + 0.3, t), 4, check=chk)
        SBOX = (1150, 545, 660, 320)
        a = window(t, C[10] + 0.6, C[15] - 0.2, 0.35)
        if a > 0.01:                                            # 3D-Einblendung: die breite Uferstrasse, ein Wagen in voller Fahrt
            x = 2500
            A5, B5 = (x, w.quay_y(x), 44.0, -90.0, 6.0), (x - 30, w.quay_y(x - 30), 58.0, -90.0, 8.0)
            u = (t - C[10]) / (C[15] - C[10])
            ph = ((t - C[10]) / 2.6) % 1.0
            s0, s1 = w.s_of_x(2640), w.s_of_x(2330)
            inset(f, "Modell Quai", SBOX, a, lerp5(A5, B5, u), "THE QUAY: WIDE AND FAST", note="Model · heights assumed",
                  cut=sweep(A5, B5), cars=[s0 + (s1 - s0) * ph + (i - ARCHDUKE) * CAR_GAP_M * -1 for i in range(3)])
        a = window(t, self.T_THREE, self.T_ROUTE_OFF, 0.3)
        if a > 0.01:
            x, y = f.quay(2540, -52.0 / MY)
            label(f, "Drei", x, y, "THREE OF THEM JUST WATCHED IT HAPPEN", "Inter-SemiBold.otf", 19, TEXT, a, 3, check=False)
        # die sechs
        a = window(t, self.T_ARREST, C[19] - 0.2, 0.3)
        l2 = "the others drift off into the crowd" if t >= C[18] else " " * 34
        card(f, "Tafel Sechs", 330, 250, [("NO. 3 · ARRESTED", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        # Nr. 5
        if self.near(t):
            sa = window(t, self.T_START, C[23], 0.3)
            x, y = f.quay(*MEN[4])
            label(f, "Alter Platz", x + 30, y + 44, "where he stood", "Inter-Medium.otf", 22, TEXT_DIM, sa, 1, "l", check=False)
        a = window(t, self.T_FIVE + 1.4, C[26] - 0.6, 0.3)
        if a > 0.01:                                            # 3D-Einblendung: Nr. 5 wechselt an die Ecke
            ux, uy = self.princip(w, t)
            k = smoother((t - self.T_CROSS[0]) / (self.T_CROSS[1] - self.T_CROSS[0]))
            A5, B5 = (2378, w.quay_y(2378), 34.0, 14.0, 26.0), (2382, w.quay_y(2382) + 2, 24.0, 6.0, 20.0)
            title = "NO. 5 · ON THE RIVERSIDE" if t < self.T_CROSS[0] else "NO. 5 · CROSSES THE ROAD" if t < self.T_CORNER else "NO. 5 · ON THE CORNER"
            gu = (t - self.T_GHOST[0]) / (self.T_GHOST[1] - self.T_GHOST[0])
            gc = [w.s_of_x(2412 - 56 * gu)] if 0 <= gu <= 1 else None      # der Wagen auf der neuen Route: rast an der Ecke vorbei
            if gc:
                title = "THE CAR GOES STRAIGHT PAST"
            inset(f, "Modell Ecke", (96, 206, 810, 520), a, lerp5(A5, B5, k), title, note="Model · heights and figures assumed", cut=sweep(A5, B5),
                  men=[(4, 1.0, 0.0, (ux, uy))], cars=gc)
        a = window(t, self.T_FIVE + 1.2, C[26] - 0.5, 0.3)
        l2 = ("started on the riverside" if t < C[21] else "crosses the road. That's all." if t < C[22] else "stops outside Schiller's delicatessen" if t < C[23]
              else "the new route goes straight past him" if t < C[25] else "flat out · no chance · same as before")
        card(f, "Tafel Nr. 5", 1500, 250, [("NO. 5 · GAVRILO PRINCIP", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        if not self.near(t) and t > C[23]:
            a = smooth(C[23] + 0.8, C[23] + 1.2, t) * (1 - smooth(C[26] - 0.6, C[26], t))
            x, y = f.quay(2500, -8.5 / MY)
            label(f, "Route neu", x, y - 34, "NEW ROUTE: STRAIGHT ON", "Inter-Bold.otf", 21, ROUTE, a, 4, check=False)
        # Abfahrt
        a = smooth(C[26] + 1.0, C[26] + 1.4, t)
        card(f, "Tafel Abfahrt", 330, 250, [("ABOUT 10:45", fb, TEXT_WARM, 2), ("back in the car", fm, TEXT, 0.5), ("“the worst is behind them”" if t >= self.WORDT[27][7] else " " * 28, fm, TEXT, 0.5)], a)
        x, y = f.scr(*TOWN_HALL)
        ha = (1 - window(t, C[6] + 1.0, C[26] + 0.9, 0.5)) * (1 - window(t, *self.T_M_HALL, 0.3) if t > 0.4 else 0.0)
        if ha > 0.01:
            k = 6 * f.z
            f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * ha),)))
            label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, ha, 3)


if __name__ == "__main__":
    main(SafeRoute())
