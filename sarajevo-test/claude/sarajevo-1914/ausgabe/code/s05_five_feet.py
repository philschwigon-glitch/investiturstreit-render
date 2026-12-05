#!/usr/bin/env python3
"""Kapitel 5: Five Feet. Aufruf siehe sarajevo.py."""
import math
from sarajevo import *

Z_MAX = 2.6          # Obergrenze der Punktgroesse: in der Nahaufnahme sind die Punkte rund 1,7 m breit
GAP_M = 1.5          # Abstand Wagen - Princip laut Skript, Rand zu Rand


class FiveFeet(Scene):
    name = "s05-five-feet"
    out = "ausgabe/kapitel/k5-five-feet.mp4"
    DETAIL = True
    SCRIPT = [
        ("The cars roll west along the quay. Ahead of them is the Latin Bridge.", False),                               # 0
        ("All they have to do is keep going straight.", True),                                                          # 1
        ("The leading car turns right.", True),                                                                         # 2
        ("It swings off the quay, into Franz Joseph Street.", False),                                                   # 3
        ("And the Archduke's driver, Lojka, follows it.", True),                                                        # 4
        ("In the back seat, General Potiorek sees it at once.", False),                                                 # 5
        ("He shouts: this is the wrong way,\nwe are meant to stay on the quay!", True),                                 # 6
        ("And only now does it become clear what was forgotten at the Town Hall.", False),                              # 7
        ("The new route was agreed among the men in the back seats.", True),                                            # 8
        ("Nobody told the drivers.", True),                                                                             # 9
        ("Lojka brakes. The big open car comes to a stop,\nready to back out onto the quay.", True),                    # 10
        ("It has stopped outside a delicatessen. Five feet from Gavrilo Princip.", True),                               # 11
        ("An hour ago, this car drove past six armed men at speed,\nand every one of them failed.", False),             # 12
        ("Now it is standing still, in front of the one who stayed.", True),                                            # 13
        ("Princip steps forward and fires twice.", True),                                                               # 14
        ("And for a moment, it looks as though he has missed too.", False),                                             # 15
        ("Franz Ferdinand and Sophie are still sitting upright.", False),                                               # 16
        ("Potiorek orders Lojka to make for the governor's residence,\nand the car pulls away.", True),                 # 17
        ("But Sophie has been hit in the abdomen, and Franz Ferdinand in the neck.", False),                            # 18
        ("A count who is riding with them hears the Archduke\nbeg his wife not to die, to live for their children.", False),  # 19
        ("And then, again and again, fainter each time: it is nothing.", True),                                         # 20
        ("By half past eleven, both of them are dead.", True),                                                          # 21
        ("At the corner, Princip swallows his cyanide.\nIt fails him, just as it failed the typesetter.", False),       # 22
        ("He raises the pistol to his own head,\nand the crowd is on him before he can fire.", True),                   # 23
    ]
    HOLD = {2: 1.0, 9: 0.6, 14: 2.4, 21: 1.2}

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        self.T_TURN = C[2] + 0.3                    # der erste Wagen erreicht die Ecke
        self.T_FRZ = E[4] - 0.2                     # Standbild
        self.T_GO = C[10]                           # das Bild laeuft weiter, Lojka bremst
        self.T_MEASURE0, self.T_MEASURE1 = C[11] + 2.2, E[13] + 0.2      # Einblendung "about 1.5 m"
        self.T_STEP = C[14] + 0.2                   # Princip tritt vor
        self.T_SHOT = (E[14] + 0.5, E[14] + 1.1)    # zwei Lichtblitze
        self.T_LEAVE = C[17] + 3.2                  # der Wagen setzt zurueck und faehrt davon
        self.T_RUN0, self.T_RUN1 = C[18], C[21] + 0.3                    # die Uhr laeuft bis 11:30
        self.T_CROWD = C[23] + 1.6                  # die Menge faellt ueber ihn her
        self.T_LABELS_OFF = C[10]
        # Kamera: (Zeit, Mitte x, Mitte y, Bildbreite in Einheiten)
        self.CAM = [(0.0, 2600, 544, 760), (C[1], 2480, 510, 620), (self.T_TURN, 2396, 492, 420),
                    (self.T_FRZ, 2388, 490, 290), (C[9], 2388, 489, 250), (C[10] + 2.0, 2387, 487, 150),
                    (C[11] + 1.8, 2386.5, 484.8, 48), (self.T_SHOT[1] + 1.2, 2386.5, 484.8, 48),
                    (C[17], 2388, 482, 110), (self.T_LEAVE + 4.5, 2394, 468, 280), (C[21] + 1.5, 2394, 468, 290),
                    (C[22] + 2.0, 2385.5, 485.5, 100), (self.DUR, 2385.5, 485.5, 84)]
        # Wege
        self.w = None

    def paths(self, w):
        if self.w is not w:
            self.w = w
            quay = [(x, w.quay_y(x)) for x in range(2860, 2395, -4)]
            self.P_TURN = Path(quay + [(2390.5, 484.0), (2389.0, 490.0), (2381.5, 509.0), (2374.5, 528.0), (2366, 533), (2328, 532), (2260, 528)])
            self.P_ARCH = Path(quay + [CAR_HALT])
            self.D_CORNER = float(np.interp(-2396, -self.P_TURN.x[:len(quay)], self.P_TURN.s[:len(quay)]))
            d = lambda x: float(np.interp(-x, -self.P_TURN.x[:len(quay)], self.P_TURN.s[:len(quay)]))
            self.D_FRZ = d(2398.5) + ARCHDUKE * CAR_GAP_M        # erster Wagen beim Standbild
            self.LEAD = [(-2.0, d(2700) - 60), (0.0, d(2700)), (self.C[1], d(2540)), (self.T_TURN, self.D_CORNER),
                         (self.T_FRZ, self.D_FRZ), (self.T_FRZ + 9, self.D_FRZ)]
            rx = 2393.5
            self.P_LEAVE = Path([CAR_HALT, (rx, w.quay_y(rx)), (2388.0, 478.3), (2400, 448), (2405.5, 435)])
            self.D_BACK = self.P_LEAVE.s[1]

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
        return z + (min(z, max(0.098 * f.s, 0.8)) - z) * k

    def clock(self, t):
        a = min(1.0, abs(t - self.T_GO) / 0.4) * min(1.0, abs(t - self.T_RUN0) / 0.4)
        if t < self.T_GO:
            return "ABOUT", "10:45", a
        if t < self.T_RUN0:
            return "BEFORE", "11:00", a
        m = int(round(655 + 35 * min(1.0, (t - self.T_RUN0) / (self.T_RUN1 - self.T_RUN0))))
        return ("BY" if m >= 690 else ""), "%d:%02d" % (m // 60, m % 60), a

    # ---------------------------------------------------------------- Bild
    def cars(self, t):
        """Positionen der drei Wagen (Dateneinheiten) und Deckkraft des Wagens des Erzherzogs."""
        tau = min(t, self.T_FRZ)
        after = smooth(0.0, 2.0, t - self.T_GO)
        lead = keys(self.LEAD, tau, 0.5) if t < self.T_FRZ - 0.5 else self.D_FRZ - (self.D_FRZ - keys(self.LEAD, self.T_FRZ - 0.5, 0.5)) * (1 - smooth(self.T_FRZ - 0.5, self.T_FRZ, t)) ** 2
        out = []
        for i in range(3):
            d = lead - i * CAR_GAP_M
            if i < ARCHDUKE:
                out.append(self.P_TURN.at(d + 14.0 * after))
            else:
                out.append(self.P_ARCH.at(d + (self.P_ARCH.len - (self.D_FRZ - ARCHDUKE * CAR_GAP_M)) * after))
        al = 1.0
        if t > self.T_LEAVE:
            k = t - self.T_LEAVE
            d = self.D_BACK * smooth(0.0, 1.6, k) + (self.P_LEAVE.len - self.D_BACK) * smooth(1.9, 6.0, k) ** 1.4
            out[ARCHDUKE] = self.P_LEAVE.at(d)
            al = 1 - smooth(5.0, 6.0, k)
        return out, al

    def princip(self, t):
        k = 0.5 * smooth(self.T_STEP, self.T_STEP + 0.8, t)          # ein halber Meter nach vorn
        dx, dy = (CAR_HALT[0] - PRINCIP_SHOT[0]) * MX, (CAR_HALT[1] - PRINCIP_SHOT[1]) * MY
        L = math.hypot(dx, dy)
        return PRINCIP_SHOT[0] + dx / L * k / MX, PRINCIP_SHOT[1] + dy / L * k / MY

    def draw(self, f):
        t, w = f.t, f.world
        self.paths(w)
        f.z = self.zoom(f)
        z = f.z
        # neue Route: geradeaus, durchgezogen
        ra = 1 - smooth(self.T_LABELS_OFF, self.T_LABELS_OFF + 1.0, t)
        if ra > 0:
            route = [(x, w.quay_y(x) - 8.5 / MY) for x in range(2860, 2000, -15)]
            for colr, wd in ((INK, 9.0), (ROUTE, 5.0)):
                f.line(route, colr, wd, 0.9 * ra, arrow=True)
            f.flush_lines()
        cars, al = self.cars(t)
        for i in range(ARCHDUKE):
            f.car(i, *f.scr(*cars[i]))
        # die Menge, die ueber Princip herfaellt (Andeutung)
        px, py = f.scr(*self.princip(t))
        f.man(4, px, py)
        ax, ay = f.scr(*cars[ARCHDUKE])
        f.car(ARCHDUKE, ax, ay, al)
        k = smooth(self.T_CROWD, self.T_CROWD + 1.1, t)
        if t > self.C[22]:
            a0 = smooth(self.C[22], self.C[22] + 1.5, t)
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
        a = window(t, self.T_MEASURE0, self.T_MEASURE1, 0.5)
        if a > 0.01:
            ux, uy = self.princip(t)
            cx, cy = CAR_HALT
            dx, dy = (ux - cx) * MX, (uy - cy) * MY
            L = math.hypot(dx, dy)
            rc, rp = 15.5 * z / f.s + 0.12, 17 * z / f.s + 0.12          # Raender der Punkte in Metern, mit etwas Luft
            p0 = (cx + dx / L * rc / MX, cy + dy / L * rc / MY)
            p1 = (ux - dx / L * rp / MX, uy - dy / L * rp / MY)
            nx, ny = -dy / L, dx / L
            f.line([p0, p1], TEXT, 3.0, a)
            for q in (p0, p1):
                f.line([(q[0] - nx * 0.45 / MX, q[1] - ny * 0.45 / MY), (q[0] + nx * 0.45 / MX, q[1] + ny * 0.45 / MY)], TEXT, 3.0, a)

    def draw_top(self, f):
        t = f.t
        a = window(t, self.C[0] + 2.0, self.T_LABELS_OFF - 0.3, 0.6)
        x, y = f.scr(2394.5, 462)
        label(f, "Latin Bridge", x + 26 * f.z, y, "LATIN BRIDGE", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l")
        a = window(t, self.C[3] + 0.4, self.T_LABELS_OFF + 0.6, 0.6)
        x, y = f.scr(2379, 509)
        label(f, "Franz Joseph Street", x + 30 * f.z, y - 10, "FRANZ JOSEPH STREET", "Inter-SemiBold.otf", 20, TEXT, a, 3, "l")
        a = window(t, self.C[11] + 0.6, self.T_SHOT[1] + 1.0, 0.6)
        x, y = f.scr(2395.5, 490.5)
        label(f, "Delicatessen", x, y, "SCHILLER'S DELICATESSEN", "Inter-SemiBold.otf", 20, TEXT_DIM, a, 3)
        a = window(t, self.T_MEASURE0 + 0.3, self.T_MEASURE1, 0.5)
        if a > 0.01:
            ux, uy = self.princip(t)
            x, y = f.scr((ux + CAR_HALT[0]) / 2, (uy + CAR_HALT[1]) / 2)
            label(f, "Mass", x + 34, y - 62, "ABOUT 1.5 M", "Inter-Bold.otf", 26, TEXT, a, 3, "l")
            label(f, "Mass Fuss", x + 34, y - 30, "5 FEET", "Inter-SemiBold.otf", 20, TEXT_DIM, a, 3, "l")


if __name__ == "__main__":
    main(FiveFeet())
