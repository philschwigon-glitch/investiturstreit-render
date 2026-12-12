#!/usr/bin/env python3
"""Kapitel 5 (Aufnahme F5 komplett, 388,2 bis 502,8 s): der erste Wagen biegt ab, der Wagen haelt, fuenf Fuss,
die Schuesse, die Fahrt zum Konak. Aufruf siehe sarajevo.py."""
from sarajevo import *
NEWR = (112, 232, 170)            # neue Route: gruen, hebt sich von der blauen angekuendigten ab
from modell import inset, lerp5, sweep

Z_MAX = 2.6          # Obergrenze der Punktgroesse: in der Nahaufnahme sind die Punkte rund 1,7 m breit
RED = (232, 72, 60)
SOPHIE = (244, 214, 170)
PLAN = (96, 170, 255)
TURN = [(2394, 485.5), (2383, 493), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2150, 517)]


class FiveFeet(Scene):
    name = "s05-five-feet"
    out = "ausgabe/kapitel/k5-five-feet.mp4"
    DETAIL = True
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("Okay. Keep your eye on the solid line.", True),                                        # 0
        ("That's the new route. Straight on.", True),                                            # 1
        ("The cars come back down the quay, second bridge coming up.", True),                    # 2
        ("Two hundred metres. One hundred.", True),                                              # 3
        ("And the first car turns right.", True),                                                # 4
        ("Onto the dashed line. The old route.", True),                                          # 5
        ("And the Archduke's driver does what any driver would do.", True),                      # 6
        ("He follows the car in front.", True),                                                  # 7
        ("Potiorek sees it straight away. He yells at the driver:", True),                       # 8
        ("“Wrong way! We're supposed to stay on the quay!”", True),                              # 9
        ("And that's when you see what went wrong back at the Town Hall.", True),                # 10
        ("They redrew the route. The passengers all knew.", True),                               # 11
        ("Nobody told the drivers.", True),                                                      # 12
        ("So Lojka hits the brakes.", True),                                                     # 13
        ("The car stops, right here, so he can back it out.", True),                             # 14
        ("Now zoom in. All the way in.", True),                                                  # 15
        ("This is the car. And this dot here? That's Princip.", True),                           # 16
        ("Look at the gap. Five feet. A metre and a half.", True),                               # 17
        ("Forty-five minutes ago, this car went past him so fast\nhe never got a shot off.", True),   # 18
        ("Now it's standing still, right in front of him.", True),                               # 19
        ("He steps up and fires. Twice.", True),                                                 # 20
        ("And for a second it looks like he's missed.", True),                                   # 21
        ("They're both still sitting up straight.", True),                                       # 22
        ("Potiorek tells the driver to head for his residence.", True),                          # 23
        ("It's only a few hundred metres away. The car backs out and goes.", True),              # 24
        ("But Sophie's been hit in the stomach. And he's been hit in the neck.", True),          # 25
        ("The Count riding with them hears him say to her,", True),                              # 26
        ("“Don't die. Stay alive for the children.”", True),                                     # 27
        ("And then, over and over, quieter every time:", True),                                  # 28
        ("“It's nothing. It's nothing.”", True),                                                 # 29
        ("By half past eleven, they're both dead.", True),                                       # 30
        ("Back on the corner, Princip tries to kill himself.", True),                            # 31
        ("The pistol, the cyanide, neither works.", True),                                       # 32
        ("And then the crowd's on top of him.", True),                                           # 33
    ]
    AUDIO0, LENGTH = 467.20, 114.10
    VOICE = [(467.64, 470.24), (470.74, 472.54), (473.04, 476.26), (476.64, 478.54), (479.44, 481.82), (482.48, 485.10), (485.80, 488.64), (489.00, 490.48), (491.76, 494.32), (494.70, 497.10), (497.74, 500.88), (501.50, 504.66), (505.40, 506.76), (507.74, 509.14), (509.62, 512.34), (513.10, 515.50), (516.20, 520.82), (521.52, 525.10), (526.18, 531.18), (531.68, 534.74), (535.60, 538.44), (539.52, 541.28), (541.84, 543.30), (544.52, 546.30), (546.60, 550.28), (550.98, 554.70), (555.44, 557.56), (557.56, 560.52), (561.34, 564.94), (565.58, 567.50), (568.70, 571.20), (572.38, 575.00), (575.58, 578.38), (579.02, 580.90)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_200, self.T_100 = WT[3][0], WT[3][3]                # "Two hundred" / "One hundred"
        self.T_TURN = C[4] + 0.5                                   # der erste Wagen erreicht die Ecke
        self.T_FRZ = C[7] + 1.0                                    # der Wagen des Erzherzogs ist an der Ecke: Bild haelt
        self.T_GO = C[13]                                          # Lojka bremst, der Wagen rollt aus
        self.T_ZOOM = C[15]
        self.T_MEASURE = (C[17] + 0.2, C[20] - 0.2)                # Massangabe
        self.T_GHOST = (WT[18][5] - 0.2, WT[18][5] + 0.9)          # "went past him": ein Schemen rast vorbei
        self.T_STEP = C[20] + 0.1                                  # Princip tritt vor
        self.T_WALK = (C[15] + 1.0, C[15] + 5.6)                   # "Now zoom in": er loest sich aus der Menge und geht zum Wagen
        self.HIDE = None
        self.T_SHOT = (WT[20][4] - 0.25, WT[20][5] - 0.05)         # zwei Lichtblitze: "fires", "Twice"
        self.T_LEAVE = WT[24][7] - 0.3                             # "The car backs out and goes"
        self.T_RUN = (C[28], C[30] + 1.0)                          # die Uhr laeuft bis 11:30
        self.T_CROWD = C[33] + 0.2                                 # die Menge faellt ueber ihn her
        self.T_ROUTES_OFF = C[15] - 0.2
        self.LBOX = (1100, 204, 720, 450)                          # 3D-Einblendung in der Nahaufnahme
        self.CAM = [(0.0, 2950, 594, 780), (0.25, 2950, 594, 780), (2.6, 2640, 552, 900), (max(C[2], 3.0), 2620, 546, 900), (self.T_100, 2500, 514, 640), (self.T_TURN, 2410, 494, 440),
                    (self.T_FRZ, 2392, 490, 300), (C[13], 2390, 489, 270), (C[14] + 1.0, 2388, 487, 180), (C[15], 2388, 487, 170),
                    (C[15] + 2.4, 2386.5, 484.8, 48), (C[23] - 0.3, 2386.5, 484.8, 48),
                    (C[23] + 1.5, 2388, 482, 120), (self.T_LEAVE + 4.0, 2394, 466, 300), (C[31] - 0.3, 2394, 466, 300),
                    (C[31] + 1.6, 2385.5, 485.5, 100), (self.DUR, 2385.5, 485.5, 84)]
        self.w = None

    def paths(self, w):
        if self.w is not w:
            self.w = w
            C = self.C
            quay = [(x, w.quay_y(x)) for x in range(2860, 2395, -4)]
            self.P_TURN = Path(quay + [(2390.5, 484.0), (2389.0, 490.0), (2381.5, 509.0), (2374.5, 528.0), (2366, 533), (2328, 532), (2260, 528)])
            self.P_ARCH = Path(quay + [CAR_HALT])
            self.HIDE = (PRINCIP_CORNER[0], w.quay_y(PRINCIP_CORNER[0]) + 7.0)      # wie am Ende von Kapitel 4: Ecke, auf dem Gehsteig
            d = lambda x: float(np.interp(-x, -self.P_TURN.x[:len(quay)], self.P_TURN.s[:len(quay)]))
            self.D_CORNER = d(2396)
            self.D_FRZ = d(2398.5) + ARCHDUKE * CAR_GAP_M        # erster Wagen, wenn der dritte an der Ecke ist
            self.LEAD = [(-2.0, d(2828) - 6), (0.0, d(2828)), (C[2], self.D_CORNER - 318), (self.T_200, self.D_CORNER - 200),
                         (self.T_100, self.D_CORNER - 100), (self.T_TURN, self.D_CORNER), (self.T_FRZ, self.D_FRZ), (self.T_FRZ + 99, self.D_FRZ)]
            rx = 2393.5
            self.P_LEAVE = Path([CAR_HALT, (rx, w.quay_y(rx)), (2388.0, 478.3), (2400, 448), (2405.5, 435), (2412, 420)])
            self.D_BACK = self.P_LEAVE.s[1]
            a, b = self.P_ARCH.at(self.P_ARCH.len - 5), CAR_HALT
            self.HALT_ANG = math.atan2((b[1] - a[1]) * MY, (b[0] - a[0]) * MX) - 0.22      # Modell: leicht nach rechts eingeschlagen

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 0.55 + 0.45 * smooth(60, 260, self.camera(t)[2])

    def glow(self, t):
        return 0.3 + 0.7 * smooth(60, 260, self.camera(t)[2])

    def zoom(self, f):
        """Punktgroesse: nahe der Ecke so klein, dass Wagen und Princip sich nicht ueberdecken."""
        z = min(f.z, Z_MAX)
        k = smooth(self.T_GO, self.T_GO + 1.5, f.t) * (1 - smooth(self.T_LEAVE + 1.5, self.T_LEAVE + 3.0, f.t))
        k = max(k, smooth(self.C[31] - 0.3, self.C[31] + 1.0, f.t))
        k0 = smooth(self.T_TURN - 2.0, self.T_TURN - 0.5, f.t) * (1 - smooth(self.T_LEAVE + 1.5, self.T_LEAVE + 3.0, f.t)) * smooth(100, 170, f.cw)
        z = min(z, 1.3 + (z - 1.3) * (1 - k0))                 # an der Ecke schon vorher kleiner: Wagen und Nr. 5 getrennt
        return z + (min(z, max(0.098 * f.s, 0.8)) - z) * k

    def clock(self, t):
        a = min(1.0, abs(t - self.T_ZOOM) / 0.4) * min(1.0, abs(t - self.T_RUN[0]) / 0.4)
        if t < self.T_ZOOM:
            return "ABOUT", "10:45", a
        if t < self.T_RUN[0]:
            return "BEFORE", "11:00", a
        m = int(round(655 + 35 * min(1.0, (t - self.T_RUN[0]) / (self.T_RUN[1] - self.T_RUN[0]))))
        return ("BY" if m >= 690 else ""), "%d:%02d" % (m // 60, m % 60), a

    # ---------------------------------------------------------------- Bild
    def lead(self, t):
        return keys(self.LEAD, min(t, self.T_FRZ + 1), 0.5)

    def cars(self, t):
        """Positionen und Fahrtrichtung (Dateneinheiten je Meter) der drei Wagen, Deckkraft des Wagens des Erzherzogs."""
        after = smooth(0.0, 2.0, t - self.T_GO)
        lead = self.lead(t)
        out = []
        for i in range(3):
            d = lead - i * CAR_GAP_M
            if i < ARCHDUKE:
                d += 14.0 * after
                out.append((self.P_TURN.at(d), self.P_TURN.at(d + 1.5)))
            else:
                d += (self.P_ARCH.len - (self.D_FRZ - ARCHDUKE * CAR_GAP_M)) * after
                d = min(d, self.P_ARCH.len)
                out.append((self.P_ARCH.at(d), self.P_ARCH.at(d + 1.5) if d + 1.5 < self.P_ARCH.len else None))
        al = 1.0
        if t > self.T_LEAVE:
            k = t - self.T_LEAVE
            d = self.D_BACK * smooth(0.0, 1.6, k) + (self.P_LEAVE.len - self.D_BACK) * smooth(1.9, 6.5, k) ** 1.4
            out[ARCHDUKE] = (self.P_LEAVE.at(d), self.P_LEAVE.at(d + 1.5) if d > self.D_BACK + 0.5 else None)
            al = 1 - smooth(3.6, 4.8, k)
        return out, al

    def princip(self, t):
        """Nr. 5 wartet zwischen den Zuschauern an der Ecke (derselbe Platz wie am Ende von Kapitel 4) und geht erst vor,
        wenn der Wagen steht und das Bild heranzoomt; bei "steps up" noch ein halber Meter. Der Weg ist Darstellung, keine Quelle."""
        k = 0.5 * smooth(self.T_STEP, self.T_STEP + 0.8, t)          # ein halber Meter nach vorn
        dx, dy = (CAR_HALT[0] - PRINCIP_SHOT[0]) * MX, (CAR_HALT[1] - PRINCIP_SHOT[1]) * MY
        L = math.hypot(dx, dy)
        x, y = PRINCIP_SHOT[0] + dx / L * k / MX, PRINCIP_SHOT[1] + dy / L * k / MY
        u = smoother((t - self.T_WALK[0]) / (self.T_WALK[1] - self.T_WALK[0]))
        if u < 1 and self.HIDE is not None:
            x, y = self.HIDE[0] + (x - self.HIDE[0]) * u, self.HIDE[1] + (y - self.HIDE[1]) * u
        return x, y

    def aim(self, t):
        """Arm zum Wagen: hebt sich kurz vor dem ersten Schuss, sinkt nach dem zweiten."""
        return smooth(self.T_SHOT[0] - 0.55, self.T_SHOT[0] - 0.15, t) * (1 - smooth(self.T_SHOT[1] + 0.9, self.T_SHOT[1] + 1.6, t))

    def draw(self, f):
        t, w, C = f.t, f.world, self.C
        self.paths(w)
        f.z = self.zoom(f)
        z = f.z
        # neue Route durchgezogen, alte gestrichelt
        ra = (1 - smooth(self.T_ROUTES_OFF, self.T_ROUTES_OFF + 0.8, t)) * smooth(0.3, 1.5, t)     # Linien erscheinen weich nach dem Szenenwechsel
        if ra > 0:
            pulse = window(t, C[0] + 1.2, C[1] + 1.6, 0.4) * (0.5 + 0.5 * math.sin((t - C[0]) * 7.0))
            route = [(x, w.quay_y(x) - 1.2 / MY) for x in range(2860, 1900, -15)]
            f.line(route, INK, 9.0 + 3 * pulse, 0.9 * ra, arrow=True)
            f.line(route, NEWR, 5.0 + 3 * pulse, ra, arrow=True)
            fl = window(t, C[5] + 0.2, C[5] + 2.4, 0.3)
            old = [(x, w.quay_y(x) + 2.6 / MY) for x in list(range(QUAY_EAST - 30, 2400, -15)) + [2394]] + TURN[1:]
            f.line(old, INK, 9.0 + 4 * fl, 0.9 * ra)
            f.line(old, PLAN, 4.0 + 3 * fl, ra * (0.75 + 0.25 * fl), dash=(12, 10))
            f.flush_lines()
        cars, al = self.cars(t)

        def car(i, a=1.0):
            (ux, uy), nx = cars[i]
            x, y = f.scr(ux, uy)
            ang = None
            if nx is not None and f.cw > 110:
                x2, y2 = f.scr(*nx)
                ang = math.atan2(y2 - y, x2 - x)
            f.car(i, x, y, a, ang)
            return x, y
        for i in range(ARCHDUKE):
            car(i)
        # "went past him so fast": ein Schemen rast die Uferstrasse entlang
        u = (t - self.T_GHOST[0]) / (self.T_GHOST[1] - self.T_GHOST[0])
        if 0 <= u <= 1:
            gx = 2377 + 37 * u                                       # 10:10 fuhr er nach Osten
            ga = window(u, 0, 1, 0.15)
            for k in range(7):
                xx, yy = f.scr(gx - 1.2 * k, w.quay_y(gx - 1.2 * k) - 1.0)
                f.disc(xx, yy, (7.5 - 0.8 * k) * z, CAR, 130 * ga * (1 - k / 7))
            x, y = f.scr(gx, w.quay_y(gx) - 1.0)
            f.ring(x, y, 14.5 * z, 2.0 * z, CAR, 200 * ga)
        px, py = f.scr(*self.princip(t))
        f.man(4, px, py)
        ax, ay = car(ARCHDUKE, al)
        for t0, (qx, qy), colr in ((self.WORDT[16][3] - 0.2, (ax, ay), (255, 255, 255)), (self.WORDT[16][-1] - 0.4, (px, py), AMBER),
                                   (self.C[19] + 0.4, (ax, ay), (255, 255, 255))):
            for k0 in (0.0, 0.7):
                age = t - t0 - k0
                if 0 <= age < 1.3:
                    f.ring(qx, qy, (22 + 60 * age / 1.3) * z, 3.0, colr, 230 * (1 - age / 1.3))
        # Halt: Ring um den Wagen
        age = t - self.WORDT[14][3]
        if 0 <= age < 1.6 and t > self.T_GO:
            ph = (age / 0.8) % 1.0
            f.ring(ax, ay, (18 + 46 * ph) * z, 2.6, (255, 255, 255), 230 * (1 - ph))
        # die Menge, die ueber Princip herfaellt (Andeutung)
        k = smooth(self.T_CROWD, self.T_CROWD + 1.1, t)
        if t > C[31]:
            a0 = smooth(C[31] + 1.0, C[31] + 2.2, t)
            for j in range(11):
                ang = j * 2 * math.pi / 11 + 0.3
                r0 = (5.5 + 2.5 * math.sin(j * 2.4)) * f.s               # Bildpixel
                r1 = 31 * z + (4 * z if j % 2 else 0)
                r = r0 + (r1 - r0) * k
                f.disc(px + r * math.cos(ang), py + r * math.sin(ang) * 0.92, 8.5 * z, INK, 255 * a0)
                f.disc(px + r * math.cos(ang), py + r * math.sin(ang) * 0.92, 6.5 * z, (214, 222, 236), 255 * a0)
        # Schuesse: zwei kurze Lichtblitze
        for ts in self.T_SHOT:
            age = t - ts
            if 0 <= age < 0.45:
                mx, my = px + (ax - px) * 0.42, py + (ay - py) * 0.42
                f.glow(mx, my, 520 * (0.6 + age), (255, 250, 236), 255 * (1 - age / 0.45) ** 1.5)
                f.glow(mx, my, 150, (255, 255, 255), 255 * (1 - age / 0.45) ** 2)
                f.ring(mx, my, 30 + 260 * age / 0.45, 3.0, (255, 246, 226), 200 * (1 - age / 0.45))
        # Massangabe
        a = window(t, *self.T_MEASURE, 0.4)
        if a > 0.01:
            ux, uy = self.princip(t)
            cx, cy = CAR_HALT
            dx, dy = (ux - cx) * MX, (uy - cy) * MY
            L = math.hypot(dx, dy)
            rc, rp = 15.5 * z / f.s + 0.12, 17 * z / f.s + 0.12          # Raender der Punkte in Metern, mit etwas Luft
            p0 = (cx + dx / L * rc / MX, cy + dy / L * rc / MY)
            p1 = (ux - dx / L * rp / MX, uy - dy / L * rp / MY)
            nx, ny = -dy / L, dx / L
            f.line([p0, p1], TEXT, 3.0, a, until=smooth(self.T_MEASURE[0], self.T_MEASURE[0] + 0.7, t))
            for q in (p0, p1):
                f.line([(q[0] - nx * 0.45 / MX, q[1] - ny * 0.45 / MY), (q[0] + nx * 0.45 / MX, q[1] + ny * 0.45 / MY)], TEXT, 3.0, a)
            f.flush_lines()
        # Abfahrt: Pfeil ueber die Bruecke
        la = window(t, self.T_LEAVE + 1.4, C[31] - 0.6, 0.4)
        if la > 0.01:
            pts = [(2402, 441), (2407, 428), (2420, 414), (2445, 404)]
            f.line(pts, INK, 7.0, 0.8 * la)
            f.line(pts, NEWR, 3.5, la, arrow=True, dash=(10, 8))
            f.flush_lines()

    def seats(self, f, a):
        """Tafel: Wagen von oben. Hinten wussten alle von der neuen Route, vorn der Fahrer nicht."""
        t, C = f.t, self.C
        x0, y0, bw, bh = 86, 236, 600, 430
        Q = 2
        lay = Image.new("RGBA", (W * Q, H * Q), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = lambda v=255: int(v * a)
        P = lambda x, y: ((x0 + x) * Q, (y0 + y) * Q)
        d.rounded_rectangle([*P(0, 0), *P(bw, bh)], radius=12 * Q, fill=(10, 15, 25, A(236)), outline=(52, 66, 90, A()), width=2 * Q)
        fh, fl, fs_ = font("InterDisplay-Bold.otf", 34 * Q), font("Inter-Bold.otf", 19 * Q), font("Inter-Medium.otf", 18 * Q)
        nix(P(bw / 2, 44), "WHO KNEW THE NEW ROUTE?", font=fh, fill=TEXT_WARM + (A(),), anchor="mm")
        # Wagen von oben, Front links
        d.rounded_rectangle([*P(70, 150), *P(530, 310)], radius=54 * Q, outline=TEXT_DIM + (A(210),), width=4 * Q)
        d.line([*P(250, 152), *P(250, 308)], fill=TEXT_DIM + (A(120),), width=2 * Q)
        know = smooth(self.WORDT[11][4] - 0.1, self.WORDT[11][4] + 0.3, t)
        nobody = smooth(C[12] + 0.1, C[12] + 0.5, t)
        seats = [(170, 266, CAR, "d"), (170, 196, (150, 160, 180), "h"), (330, 231, (150, 160, 180), "p"),
                 (450, 196, CAR, "p"), (450, 266, SOPHIE, "p")]
        for sx, sy, colr, kind in seats:
            cx, cy = P(sx, sy)
            r = 24 * Q
            d.ellipse([cx - r - 4 * Q, cy - r - 4 * Q, cx + r + 4 * Q, cy + r + 4 * Q], fill=INK + (A(),))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colr + (A(),))
            if kind == "p" and know > 0.01:                      # Haken
                d.line([cx - 12 * Q, cy, cx - 3 * Q, cy + 10 * Q, cx + 13 * Q, cy - 10 * Q], fill=(30, 120, 70, A(255 * know)), width=6 * Q, joint="curve")
            if kind == "d" and nobody > 0.01:
                rr = r + 9 * Q
                d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], outline=RED + (A(255 * nobody),), width=4 * Q)
                d.text((cx, cy), "?", font=fh, fill=RED + (A(255 * nobody),), anchor="mm")
        d.text(P(170, 126), "FRONT", font=fl, fill=TEXT_DIM + (A(),), anchor="mm")
        d.text(P(390, 126), "PASSENGERS", font=fl, fill=TEXT_DIM + (A(),), anchor="mm")
        if know > 0.01:
            d.text(P(390, 344), "ALL KNEW", font=fl, fill=(120, 220, 160, A(255 * know)), anchor="mm")
        if nobody > 0.01:
            d.text(P(170, 344), "THE DRIVER", font=fl, fill=RED + (A(255 * nobody),), anchor="mm")
            d.text(P(170, 370), "NOBODY TOLD HIM", font=fl, fill=RED + (A(255 * nobody),), anchor="mm")
        nix(P(bw / 2, 404), "Driver and an officer in front · governor, archduke, Sophie behind", font=fs_, fill=TEXT_DIM + (A(),), anchor="mm")
        f.img.alpha_composite(lay.reduce(Q))
        if f.col is not None:
            f.col["texts"].append(("Sitz-Tafel", (x0, y0, x0 + bw, y0 + bh)))

    def draw_top(self, f):
        t, C, E, WT, w = f.t, self.C, self.E, self.WORDT, f.world
        fb, fm, fs = font("InterDisplay-Bold.otf", 50), font("Inter-Medium.otf", 26), font("Inter-Bold.otf", 24)
        fq, fxl = font("Inter-SemiBold.otf", 32), font("InterDisplay-Bold.otf", 72)
        counter(f, [(AMBER if i == 4 else GREY, 1.0 if i == 4 else 1 - smooth(0.4, 1.6, t)) for i in range(6)], 1.0)
        ra = (1 - smooth(self.T_ROUTES_OFF, self.T_ROUTES_OFF + 0.8, t)) * smooth(0.3, 1.5, t)     # Linien erscheinen weich nach dem Szenenwechsel
        wide = f.cw > 600
        # Routen
        if ra > 0.01 and t < C[6]:
            a = ra * smooth(C[0] + 1.0, C[0] + 1.4, t) * (1 - smooth(C[4] - 0.4, C[4], t))
            x, y = f.quay(2500, -8.5 / MY)
            label(f, "Route neu", x, y + 40, "NEW ROUTE", "Inter-Bold.otf", 22, NEWR, a, 4, check=wide)
            x, y = f.scr(2290, 531)
            label(f, "Route alt", x + 30, y - 34, "OLD ROUTE", "Inter-Bold.otf", 20, PLAN, a * 0.8, 4, check=wide)
        a = window(t, C[0] + 0.6, C[2] - 0.2, 0.3)
        nix(f, "Tafel Linie", 360, 250, [("WATCH THE SOLID LINE", fs, TEXT_WARM, 3), ("the new route: straight on" if t >= C[1] else " " * 28, fm, TEXT, 0.5)], a)
        # Entfernung bis zur Bruecke
        a = window(t, C[2] + 1.6, C[4] + 0.2, 0.3)
        if a > 0.01:
            self.paths(w)
            m = max(0.0, self.D_CORNER - self.lead(t))
            card(f, "Tafel Meter", 360, 250, [("TO THE SECOND BRIDGE", fs, TEXT_WARM, 3), ("%d M" % (round(m / 10) * 10), fxl, TEXT, 2)], a)
            x, y = f.scr(2394.5, 462)
            label(f, "Latin Bridge", x + 30, y + 10, "LATIN BRIDGE", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l", check=False)
        a = window(t, C[4] + 0.3, C[6] - 0.2, 0.3)
        if t < C[5]:
            nix(f, "Tafel Abbiegen", 360, 250, [("THE FIRST CAR", fb, TEXT_WARM, 2), ("TURNS RIGHT", fb, TEXT_WARM, 2)], a)
        else:
            nix(f, "Tafel Abbiegen", 360, 250, [("ONTO THE DASHED LINE", fb, PLAN, 2), ("the old route", fm, TEXT, 0.5)], a)
        a = window(t, C[6] + 0.3, C[8] - 0.2, 0.3)
        nix(f, "Tafel Fahrer", 360, 250, [("THE ARCHDUKE'S DRIVER", fs, TEXT_WARM, 3), ("follows the car in front" if t >= C[7] else "does what any driver would do", fm, TEXT, 0.5)], a)
        a = window(t, C[8] + 0.3, C[10] - 0.2, 0.3)
        if t < C[9]:
            nix(f, "Tafel Potiorek", 360, 250, [("GENERAL POTIOREK", fs, TEXT_WARM, 3), ("in the back seat, sees it at once", fm, TEXT, 0.5)], a)
        else:
            nix(f, "Tafel Potiorek", 350, 250, [("“WRONG WAY!”", fxl, RED, 2), ("“We're supposed to stay on the quay!”" if t >= WT[9][2] - 0.1 else " " * 40, fq, TEXT, 0.5),
                                                 ("General Potiorek · roughly, as reported", fm, TEXT_DIM, 0.5)], a)
        a = window(t, C[10] + 0.4, C[13] - 0.2, 0.35)
        if a > 0.01:
            self.seats(f, a)
        a = window(t, 1.2, C[5] - 0.1, 0.35)
        if a > 0.01:                                            # kleines Fenster waehrend der Rueckfahrt: Nr. 5 wartet an der Ecke
            qy = w.quay_y
            A5, B5 = (2378, qy(2378), 34.0, 14.0, 26.0), (2382, qy(2382) + 2, 22.0, 2.0, 18.0)
            inset(f, "Modell Warten", (1250, 640, 590, 360), a, lerp5(A5, B5, smoother((t - 1.2) / (C[5] - 1.3))), "",
                  note="Model · heights and figures assumed", cut=sweep(A5, B5), men=[(4, 1.0, 0.0, self.princip(t))])
        a = window(t, C[5] + 0.3, C[15] - 0.3, 0.35)
        if a > 0.01:                                            # 3D-Einblendung: die Ecke, waehrend die Wagen abbiegen
            self.paths(w)
            cars, _ = self.cars(t)
            mc = []
            for i, ((ux, uy), nx) in enumerate(cars):
                ang = math.atan2((nx[1] - uy) * MY, (nx[0] - ux) * MX) if nx is not None else self.HALT_ANG
                mc.append((ux, uy, ang, i == ARCHDUKE))
            ax_, ay_ = cars[ARCHDUKE][0]
            A5, B5, D5 = (2388.0, 489.0, 52.0, -38.0, 30.0), (2394.0, 485.5, 24.0, -62.0, 20.0), (2388.5, 485.0, 30.0, -20.0, 26.0)
            u1 = smoother((t - C[8]) / (C[9] + 0.6 - C[8]))
            u2 = smoother((t - C[13]) / 2.4)
            drift = (t - C[5]) * 0.6
            c5 = lerp5(lerp5(A5, B5, u1), D5, u2)
            c5 = (c5[0], c5[1], c5[2], c5[3] + drift * (1 - u1), c5[4])
            title = ("THE FIRST CARS TURN RIGHT" if t < C[6] else "THE ARCHDUKE'S CAR FOLLOWS" if t < C[8] else "POTIOREK: “WRONG WAY!”" if t < C[10]
                     else "THE DRIVER WAS NEVER TOLD" if t < C[13] else "THE CAR STOPS")
            inset(f, "Modell Abbiegen", (1090, 204, 740, 460), a, c5, "",
                  cut=sweep(A5, B5) + sweep(B5, D5), men=[(4, 1.0, 0.0, self.princip(t))], cars=mc)
        a = window(t, C[13] + 0.2, C[15] - 0.2, 0.3)
        nix(f, "Tafel Bremse", 360, 250, [("LOJKA BRAKES", fb, TEXT_WARM, 2), ("the car stops, to back out" if t >= C[14] else " " * 26, fm, TEXT, 0.5)], a)
        # Nahaufnahme
        close = f.cw < 60
        if close:
            a = window(t, WT[16][3] - 0.2, C[17] - 0.2, 0.3)
            x, y = f.scr(*CAR_HALT)
            label(f, "Der Wagen", x, y + 110, "THE CAR", "Inter-Bold.otf", 28, TEXT, a, 4, check=False)
            a = window(t, WT[16][-1] - 0.3, C[17] - 0.2, 0.3)
            x, y = f.scr(*self.princip(t))
            label(f, "Princip", x - 70, y - 86, "PRINCIP", "Inter-Bold.otf", 26, AMBER, a, 4, "r", check=False)
            a = window(t, self.T_MEASURE[0] + 0.3, self.T_MEASURE[1], 0.4)
            if a > 0.01:
                ux, uy = self.princip(t)
                x, y = f.scr((ux + CAR_HALT[0]) / 2, (uy + CAR_HALT[1]) / 2)
                label(f, "Mass Fuss", x - 50, y + 130, "5 FEET", "InterDisplay-Bold.otf", 60, TEXT_WARM, a, 3, "r", check=False)
                label(f, "Mass", x - 52, y + 182, "ABOUT 1.5 M", "Inter-SemiBold.otf", 24, TEXT, a * smooth(WT[17][6] - 0.2, WT[17][6] + 0.2, t), 3, "r", check=False)
        a = window(t, C[18] + 0.2, C[20] - 0.2, 0.3)
        if t < C[19]:
            nix(f, "Tafel 45", 360, 250, [("45 MINUTES AGO", fs, TEXT_DIM, 3), ("flat out, straight past him", fm, TEXT, 0.5), ("not one shot" if t >= WT[18][-5] - 0.2 else " " * 14, fm, TEXT, 0.5)], a)
        else:
            nix(f, "Tafel 45", 360, 250, [("NOW", fb, TEXT_WARM, 2), ("standing still,", fm, TEXT, 0.5), ("right in front of him", fm, TEXT, 0.5)], a)
        a = window(t, C[20] + 0.2, C[23] - 0.3, 0.3)
        l1, l2 = (("HE STEPS UP", "" if t < self.T_SHOT[0] else "one shot" if t < self.T_SHOT[1] else "two shots") if t < C[21]
                  else ("HAS HE MISSED?", "both still sitting up straight" if t >= C[22] else ""))
        nix(f, "Tafel Schuss", 360, 250, [(l1, fb, TEXT_WARM, 2), (l2 or " " * 30, fm, TEXT, 0.5)], a)
        a = window(t, C[16] + 0.3, C[23] - 0.3, 0.35)
        if a > 0.01:                                            # 3D-Einblendung: Wagen und Princip an der Ecke, die Kamera kreist langsam
            self.paths(w)
            tg = (2386.8, 484.4)
            A5, B5 = tg + (24.0, -6.0, 28.0), tg + (14.0, 52.0, 19.0)
            u = (t - C[16]) / (C[23] - C[16])
            sp = []
            ux, uy = self.princip(t)
            for ts in self.T_SHOT:
                age = t - ts
                if 0 <= age < 0.4:
                    sp.append((ux + (CAR_HALT[0] - ux) * 0.3, uy + (CAR_HALT[1] - uy) * 0.3, 1.3, 0.35 + 1.2 * age, (255, 244, 214), 1 - age / 0.4))
            title = "THE CAR · AND PRINCIP" if t < C[17] else "FIVE FEET APART" if t < C[18] else "45 MINUTES AGO HE HAD NO CHANCE" if t < C[19] else "STANDING STILL · 5 FEET" if t < C[20] else "HE STEPS UP" if t < self.T_SHOT[0] else "TWO SHOTS" if t < C[21] else "STILL SITTING UP STRAIGHT"
            inset(f, "Modell Ecke", self.LBOX, a, lerp5(A5, B5, u), "", cut=sweep(A5, B5),
                  men=[(4, 1.0, 0.0, (ux, uy), 0.0, CAR_HALT + (self.aim(t),))], cars=[(CAR_HALT[0], CAR_HALT[1], self.HALT_ANG, True)], sparks=sp)
        # Abfahrt
        a = window(t, C[23] + 0.2, C[25] - 0.2, 0.3)
        nix(f, "Tafel Konak", 360, 250, [("TO THE GOVERNOR'S RESIDENCE", fs, TEXT_WARM, 3), ("a few hundred metres away" if t >= C[24] else " " * 26, fm, TEXT, 0.5)], a)
        la = window(t, self.T_LEAVE + 2.0, C[31] - 0.6, 0.4)
        if la > 0.01:
            x, y = f.scr(2445, 404)
            label(f, "Konak", x + 16, y, "TO THE RESIDENCE (KONAK)", "Inter-SemiBold.otf", 20, NEWR, la, 3, "l", check=False)
        # Verletzungen, die Worte
        a = window(t, C[25] + 0.2, C[30] - 0.3, 0.35)
        if a > 0.01:
            from modell import picture
            pw, ph = 360, 240
            pic = picture("bilder/im-wagen-nach-den-schuessen.png", (pw, ph)).convert("RGBA")
            fr = Image.new("RGBA", (pw + 8, ph + 8), (8, 12, 20, 255))
            fr.paste(pic, (4, 4))
            ImageDraw.Draw(fr).rectangle([0, 0, pw + 7, ph + 7], outline=(52, 66, 90, 255), width=2)
            fr.putalpha(fr.getchannel("A").point(lambda v: int(v * a)))
            f.img.alpha_composite(fr, (146, 196))
            if f.col is not None:
                f.col["texts"].append(("Bild Paar", (146, 196, 146 + pw + 8, 196 + ph + 8)))
            nix(f, "Tafel Wunden", 330, 462, [("SOPHIE", fs, SOPHIE, 3), ("hit in the stomach", fm, TEXT, 0.5),
                                               ("FRANZ FERDINAND" if t >= WT[25][7] - 0.2 else " ", fs, TEXT_WARM, 3), ("hit in the neck" if t >= WT[25][7] - 0.2 else " " * 20, fm, TEXT, 0.5)], a)
        a = window(t, C[27] - 0.1, C[28] - 0.2, 0.3)
        nix(f, "Tafel Worte", 1440, 330, [("“Don't die.", fb, TEXT, 1), ("Stay alive for the children.”" if t >= WT[27][2] - 0.15 else " " * 30, fb, TEXT, 1),
                                           ("to Sophie · as Count Harrach recalled it", fm, TEXT_DIM, 0.5)], a, pad=(26, 18))
        if C[28] + 1.0 <= t < C[30]:                            # "It's nothing", immer leiser
            t0, t1 = C[28] + 1.0, E[29]
            for j in range(6):
                tj = t0 + (t1 - t0) * j / 6.0
                k = smooth(tj, tj + 0.35, t) * (1 - smooth(C[30] - 0.5, C[30] - 0.1, t))
                if k > 0.01:
                    nix(f, "Nichts %d" % j, 1400, 300 + j * 62 - j * j * 3, "“It's nothing.”", "Inter-SemiBold.otf", 44 - 5 * j, TEXT, k * (1.0 - 0.15 * j), 1, check=False)
        a = window(t, C[30] + 0.2, C[31] - 0.3, 0.35)
        nix(f, "Tafel Tot", 1400, 330, [("BY 11:30", fxl, TEXT_WARM, 2), ("both of them are dead", fq, TEXT, 0.5)], a, pad=(26, 18))
        # Princip an der Ecke
        a = smooth(C[31] + 1.2, C[31] + 1.6, t)
        if a > 0.01:
            l2 = "tries to kill himself" if t < C[32] else "the pistol: fails" if t < WT[32][2] - 0.1 else "the pistol, the cyanide: neither works" if t < C[33] else "the crowd is on top of him"
            nix(f, "Tafel Ende", 360, 250, [("BACK ON THE CORNER" if t < C[33] else "SEIZED", fs if t < C[33] else fb, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)


if __name__ == "__main__":
    main(FiveFeet())
