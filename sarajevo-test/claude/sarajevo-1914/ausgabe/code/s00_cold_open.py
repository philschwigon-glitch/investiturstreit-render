#!/usr/bin/env python3
"""Szene 0: Cold Open. Aufruf siehe sarajevo.py."""
import math
from sarajevo import *


class ColdOpen(Scene):
    name = "s00-cold-open"
    out = "ausgabe/cold-open.mp4"
    FADE_IN = 0.9
    SCRIPT = [
        ("This is one street in Sarajevo.", False),                                                          # 0
        ("The date is June 28th, 1914. A Sunday.", True),                                                    # 1
        ("Six men are standing in the crowd along this street.", False),                                     # 2
        ("Each of them has a bomb or a pistol.", False),                                                     # 3
        ("Each has a capsule of cyanide in his pocket.", True),                                              # 4
        ("And one car is about to drive past all six.", True),                                               # 5
        ("What happens on this street in the next hour will bring down four empires\nand cost some sixteen million lives.", True),  # 6
        ("But almost nothing about it goes to plan.", False),                                                # 7
        ("Not for the six men.", False),                                                                     # 8
        ("Not for the man in the car.", False),                                                              # 9
        ("And the ending most of us were taught\nleaves out its most important detail.", True),              # 10
        ("You can only see it from above.", True),                                                           # 11
        ("So let's watch. One street, one hour, minute by minute.", True),                                   # 12
    ]
    # Sprachaufnahme "Fassung 4" (audio/), Zeiten aus audio/zeiten-fassung4-automatisch.txt
    AUDIO0, LENGTH = 0.0, 63.7
    VOICE = [(0.00, 3.22), (3.96, 9.18), (10.30, 13.02), (14.06, 16.44), (17.50, 20.48), (21.38, 25.34), (26.98, 36.50),
             (38.34, 40.84), (41.82, 43.30), (44.12, 45.66), (46.60, 51.72), (53.26, 55.88), (57.14, 62.84)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C = self.C
        self.T_LIGHT0, self.T_LIGHT1 = 0.9, 4.6         # Uferstrasse leuchtet von West nach Ost auf
        self.T_HUD0, self.T_HUD1 = 1.0, 2.2             # Uhr, Datum und Kartenhinweis blenden ein
        self.T_MEN, self.MEN_DT = C[2] + 0.2, 0.75      # "Six men ...": erster Punkt, Abstand zwischen den Punkten
        self.MEN_POP, self.MEN_RING = 0.45, 1.2         # Dauer Aufploppen, Dauer Ankunftsring
        self.T_CAR = C[5] - 0.4                         # "And one car ...": Kolonne faehrt ins Bild
        self.CAR_TAU, self.CAR_IN_M, self.CAR_CREEP = 3.2, 128.0, 0.9   # Abbremsen (s), Einfahrtsweg (m), Schritttempo (m/s)
        self.T_STOP, self.CAR_STOP_M = C[7] + 1.2, 22.0   # "almost nothing ... goes to plan": die Kolonne steht vor dem ersten Mann
        w6 = self.WORDT[6] if self.WORDT else None
        self.T_EMP = w6[13] if w6 else C[6] + 4.0        # "four empires": vier Namen erscheinen und erloeschen
        self.T_EMP_OFF = self.E[6] + 0.2
        self.T_PULSE_MEN, self.PULSE_MEN_LEN = C[8], 2.0                # "Not for the six men."
        self.T_PULSE_CAR, self.PULSE_CAR_LEN = C[9], 2.7                # "Not for the man in the car."
        self.T_PULL, self.PULL_DUR = C[11] - 0.5, 6.5   # "You can only see it from above.": Kamera faehrt hinaus
        # Kamera: Mitte x, Mitte y, Bildbreite in x-Einheiten (1 Einheit = 0,803 m)
        self.CAM_A = (2318.0, 464.0, 1195.0)            # Anfang: 960 m Bildbreite
        self.CAM_B = (2300.0, 457.0, 1096.0)            # nahe Einstellung: 880 m Bildbreite
        self.CAM_C = (1850.0, 545.0, 2400.0)            # Totale: ganze Uferstrasse

    def camera(self, t):
        A, B, Cc = self.CAM_A, self.CAM_B, self.CAM_C
        k = smooth(0.0, self.T_PULL, t)
        cx, cy = A[0] + (B[0] - A[0]) * k, A[1] + (B[1] - A[1]) * k
        lw = math.log(A[2]) + (math.log(B[2]) - math.log(A[2])) * k
        if t > self.T_PULL:
            u = (t - self.T_PULL) / self.PULL_DUR
            p = smoother(u)
            cx += (Cc[0] - B[0]) * p
            cy += (Cc[1] - B[1]) * p
            lw += (math.log(Cc[2]) - math.log(B[2])) * p
            lw += 0.022 * (u * u if u < 1 else 2 * u - 1)     # treibt am Ende langsam weiter hinaus
        return cx, cy, math.exp(lw)

    def light(self, t):
        if t >= self.T_LIGHT1:
            return None
        if t <= self.T_LIGHT0:
            return -1e9
        ca, cb = self.camera(self.T_LIGHT0), self.camera(self.T_LIGHT1)
        h0, h1 = ca[0] - ca[2] / 2 - 20, cb[0] + cb[2] / 2 + 130
        return h0 + (h1 - h0) * smooth(self.T_LIGHT0, self.T_LIGHT1, t)

    def clock(self, t):
        return "", "10:00", smooth(self.T_HUD0, self.T_HUD1, t)

    def draw(self, f):
        t, z = f.t, f.z
        # Kolonne
        if t >= self.T_CAR:
            cc = self.camera(self.T_CAR)
            a = t - self.T_CAR
            s0 = f.world.s_of_x(cc[0] - cc[2] / 2) - 12.0
            s1 = f.world.s_of_x(MEN[0][0]) - self.CAR_STOP_M        # haelt kurz vor dem ersten Mann
            u = min(1.0, a / (self.T_STOP - self.T_CAR))
            head = s0 + (s1 - s0) * (1 - (1 - u) ** 3)
            pos = f.motorcade(head)
            pc = window(t, self.T_PULSE_CAR, self.T_PULSE_CAR + self.PULSE_CAR_LEN, 0.4)
            if pc > 0:
                ph = ((t - self.T_PULSE_CAR) * 1.1) % 1.0
                f.ring(pos[ARCHDUKE][0], pos[ARCHDUKE][1], (14.5 + 44 * ph) * z, 2.0, (255, 255, 255), 200 * (1 - ph) * pc)
        # die sechs Maenner
        pm = window(t, self.T_PULSE_MEN, self.T_PULSE_MEN + self.PULSE_MEN_LEN, 0.35)
        for i, (ux, off) in enumerate(MEN):
            ta = self.T_MEN + i * self.MEN_DT
            if t < ta:
                continue
            x, y = f.quay(ux, off)
            age = t - ta
            k = ease_out_back(age / self.MEN_POP)
            r = 14.5 * z * k
            if age < self.MEN_RING:
                f.ring(x, y, r + 62 * z * (age / self.MEN_RING), 2.2, AMBER, 200 * (1 - age / self.MEN_RING))
            if pm > 0:
                ph = ((t - self.T_PULSE_MEN) * 1.2 - i * 0.08) % 1.0
                f.ring(x, y, r + 42 * z * ph, 2.2, AMBER, 190 * (1 - ph) * pm)
            f.man(i, x, y, k, halo=min(1.0, age / 0.4))

    def draw_top(self, f):
        t = f.t
        a = window(t, self.T_EMP - 0.2, self.T_EMP_OFF, 0.4)
        if a > 0.01:
            names = ["AUSTRIA-HUNGARY", "GERMANY", "RUSSIA", "OTTOMAN EMPIRE"]
            for i, (nm, x) in enumerate(zip(names, (300, 700, 1010, 1360))):
                out = smooth(self.T_EMP + 1.3 + 0.55 * i, self.T_EMP + 1.9 + 0.55 * i, t)       # erlischt
                colr = tuple(int(u + (v - u) * out) for u, v in zip(TEXT_WARM, GREY))
                label(f, "Reich %d" % i, x, 222, nm, "Inter-Bold.otf", 26, colr, a * (1 - 0.45 * out), 5)


if __name__ == "__main__":
    main(ColdOpen())
