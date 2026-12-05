#!/usr/bin/env python3
"""Kapitel 3: Six Chances. Aufruf siehe sarajevo.py."""
import math
import numpy as np
from sarajevo import *

BOMB_X = 2116            # Einschlag der Bombe laut amtlichem Lageplan


class SixChances(Scene):
    name = "s03-six-chances"
    out = "ausgabe/kapitel/k3-six-chances.mp4"
    SCRIPT = [
        ("The car reaches the carpenter. He has his bomb. He does nothing.", False),                         # 0
        ("A policeman, he will say later, was standing too close.", True),                                  # 1
        ("The schoolboy. Nothing.", True),                                                                   # 2
        ("The typesetter. He knocks the detonator against a lamp post, and throws.", True),                 # 3
        ("The bomb hits the folded roof of the Archduke's car.", False),                                    # 4
        ("It bounces off, and explodes under the car behind.", False),                                      # 5
        ("More than a dozen people are hurt, one of Potiorek's officers among them.", True),                # 6
        ("The typesetter swallows his cyanide and jumps into the river.", False),                           # 7
        ("The poison only makes him sick. The river is a few inches deep.", False),                         # 8
        ("He is dragged out and arrested.", True),                                                          # 9
        ("And the Archduke's car accelerates.\nPast the student. Past Princip. Past Grabež.", False),       # 10
        ("Too fast. Nobody moves.", True),                                                                  # 11
        ("Six chances. Six failures. A few minutes, start to finish.", True),                               # 12
        ("The Archduke is safe inside the Town Hall.", False),                                              # 13
        ("One conspirator is under arrest, and the others are melting into the crowd.", True),              # 14
        ("That should be the end of the story. It isn't even half past ten.", True),                        # 15
    ]
    HOLD = {2: 1.2}

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E = self.C, self.E
        # Weg des Wagens des Erzherzogs: (Zeit, x). Die Zeit ist erzaehlerisch gedehnt, nicht massstaeblich.
        self.T_THROW = E[3] - 0.7                 # Wurf
        self.T_HIT = C[4] + 1.6                   # Bombe trifft das Verdeck
        self.T_EXP = C[5] + 1.9                   # Explosion unter dem Wagen dahinter
        self.T_GO = C[10] + 0.3                   # der Wagen beschleunigt
        self.PATH = [(0.0, 1850), (C[0] + 2.2, 2086), (C[2] + 0.9, 2105), (self.T_THROW, 2121), (self.T_HIT, 2127),
                     (self.T_EXP, 2131), (self.T_EXP + 2.5, 2136), (self.T_GO, 2137), (self.T_GO + 1.4, 2145),
                     (self.T_GO + 3.0, 2374), (self.T_GO + 4.3, 2700), (self.T_GO + 6.6, QUAY_EAST - 8), (self.DUR + 5, QUAY_EAST - 6)]
        self.T_PASS = [C[0] + 2.2, C[2] + 0.9, self.T_THROW, self.T_GO + 1.4, self.T_GO + 3.0, self.T_GO + 4.3]
        self.T_JUMP0, self.T_JUMP1 = C[7] + 2.4, C[7] + 3.3     # Sprung in den Fluss
        self.T_OUT0, self.T_OUT1 = C[9] + 0.3, C[9] + 1.4       # herausgezogen und verhaftet
        self.T_HALL = self.T_GO + 4.0                           # Beschriftung "TOWN HALL"
        self.CAM = [(0.0, 2175, 438, 900), (C[3], 2145, 428, 800), (self.T_GO, 2145, 428, 800),
                    (self.T_GO + 1.6, 2200, 442, 900), (self.T_GO + 3.2, 2410, 485, 1000),
                    (self.T_GO + 4.8, 2600, 530, 1096), (C[12] + 1.0, 2640, 545, 1150), (self.DUR, 2650, 548, 1180)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def crowd(self, t):
        return 1.0

    def clock(self, t):
        return "AFTER", "10:00", 1.0

    def arch_x(self, t):
        """x des Wagens des Erzherzogs, aus PATH, ueber +-0,6 s geglaettet (kein Rucken an den Stuetzpunkten)."""
        ts = [p[0] for p in self.PATH]
        xs = [p[1] for p in self.PATH]
        return float(np.mean(np.interp(np.linspace(t - 0.6, t + 0.6, 9), ts, xs)))

    # ---------------------------------------------------------------- Bild
    def draw(self, f):
        t, z, w = f.t, f.z, f.world
        sA = w.s_of_x(self.arch_x(t))
        sA_exp = w.s_of_x(self.arch_x(self.T_EXP))
        cars = []
        for i in range(6):
            if i <= ARCHDUKE:
                s = sA + (ARCHDUKE - i) * CAR_GAP_M
                al = 1.0
            else:                                           # Wagen hinter der Bombe bleiben an der Stelle stehen
                s = min(sA, sA_exp) - (i - ARCHDUKE) * CAR_GAP_M
                al = 1.0 - 0.45 * smooth(self.T_EXP, self.T_EXP + 1.5, t)
            x, y = f.along(s)
            cars.append((x, y))
            f.car(i, x, y, al)
        # Bombe: vom Mast zum Verdeck, prallt ab, liegt unter dem Wagen dahinter
        mx, my = f.quay(*MEN[2])
        if self.T_THROW <= t < self.T_EXP:
            ax, ay = cars[ARCHDUKE]
            bx, by = f.quay(BOMB_X)
            if t < self.T_HIT:
                k = (t - self.T_THROW) / (self.T_HIT - self.T_THROW)
                px, py = mx + (ax - mx) * k, my + (ay - my) * k
            else:
                k = min(1.0, (t - self.T_HIT) / 0.7)
                px, py = ax + (bx - ax) * k, ay + (by - ay) * k
            f.disc(px, py, 5.5 * z, INK)
            f.disc(px, py, 3.6 * z, AMBER)
        if t >= self.T_HIT and t < self.T_HIT + 0.5:
            f.ring(cars[ARCHDUKE][0], cars[ARCHDUKE][1], (16 + 30 * (t - self.T_HIT) / 0.5) * z, 2.0, (255, 255, 255), 220 * (1 - (t - self.T_HIT) / 0.5))
        age = t - self.T_EXP
        if 0 <= age < 2.2:
            bx, by = f.quay(BOMB_X)
            f.glow(bx, by, (40 + 120 * min(1, age / 0.35)) * z, (255, 214, 150), 255 * max(0.0, 1 - age / 2.2) ** 1.5)
            for k0 in (0.0, 0.25):
                a2 = age - k0
                if 0 < a2 < 1.3:
                    f.ring(bx, by, (10 + 110 * a2 / 1.3) * z, 3.0, (255, 236, 205), 230 * (1 - a2 / 1.3))
        # die sechs Maenner: Aufblitzen, wenn der Wagen sie erreicht, dann grau
        for i, (ux, off) in enumerate(MEN):
            tp = self.T_PASS[i]
            if i == 2:
                j = smooth(self.T_JUMP0, self.T_JUMP1, t) - smooth(self.T_OUT0, self.T_OUT1, t)
                off = off - 17.0 / MY * j                    # in den Fluss und wieder ans Ufer
                grey = smooth(self.T_OUT0, self.T_OUT1 + 0.8, t)
            else:
                grey = smooth(tp + 0.6, tp + 1.8, t)
            x, y = f.quay(ux, off)
            colr = tuple(int(a + (b - a) * grey) for a, b in zip(AMBER, GREY))
            if 0 <= t - tp < 0.9:
                f.ring(x, y, (16 + 52 * (t - tp) / 0.9) * z, 2.4, AMBER, 220 * (1 - (t - tp) / 0.9))
            f.man(i, x, y, color=colr, halo=1 - 0.85 * grey)

    def draw_top(self, f):
        a = smooth(self.T_HALL, self.T_HALL + 1.0, f.t)
        x, y = f.scr(*TOWN_HALL)
        k = 6 * f.z
        if a > 0.01:
            f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
        label(f, "Town Hall", x, y - 30, "TOWN HALL", "Inter-SemiBold.otf", 21, TEXT, a, 3)


if __name__ == "__main__":
    main(SixChances())
