#!/usr/bin/env python3
"""Kapitel 1 (Aufnahme F5, 56,0 bis 125,2 s): Orientierung, das Paar, Bosnien 1908, die Route, die Sicherheit.
Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import inset, lerp5, sweep

VIEW = lonlat(17.5, 45.3)            # Mitte der Regionalansicht (Wien oben, Sarajevo unten)
VIEW_W = 1.85e6
AH_FILL, BOSNIA_FILL, FLASH = (104, 76, 42), (136, 100, 52), (255, 206, 130)
SERBIA_FILL = (74, 96, 84)
BOSNIA_BEFORE = (136, 56, 50)          # vor 1908: besetzt (seit 1878), noch nicht Teil des Reichs
TARCIN = lonlat(18.10, 43.79)         # Manoevergebiet bei Tarčin, rund 27 km westsuedwestlich (Lage ungefaehr, Faktencheck offen)
ARMY_VIEW = lonlat(18.26, 43.83)
ARMY_W = 62000.0
RED = (232, 72, 60)
CAR_STOP_M = 22.0                    # wie im Cold Open: die Kolonne steht kurz vor dem ersten Mann


class Programme(Scene):
    name = "s01-the-programme"
    out = "ausgabe/kapitel/k1-the-programme.mp4"
    GEO = True
    DETAIL = (1960, 2260, 330, 480)
    REGIONS = ("AUSTRIA-HUNGARY", "BOSNIA", "KINGDOM OF SERBIA")
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("Okay, let's get our bearings.", True),                                                # 0
        ("The street's called the Appel Quay.", True),                                          # 1
        ("River on this side.", True),                                                          # 2
        ("It's shallow. In summer, it's barely a stream.", True),                               # 3
        ("City on that side.", True),                                                           # 4
        ("And down here at the far end, this building.", True),                                 # 5
        ("That's the Town Hall.", True),                                                        # 6
        ("That's where the car is headed.", True),                                              # 7
        ("In the car, Archduke Franz Ferdinand,\nthe next emperor of Austria-Hungary.", True),  # 8
        ("And right beside him, his wife, Sophie.", True),                                      # 9
        ("And that's unusual.", True),                                                          # 10
        ("Sophie's a countess, but she's not royal,", False),                                   # 11
        ("and in his family, that's not good enough for a future emperor.", True),              # 12
        ("He married her anyway.", True),                                                       # 13
        ("The price: she'll never be empress.", True),                                          # 14
        ("Their children can never inherit the throne.", True),                                 # 15
        ("And at court in Vienna,\nshe isn't even allowed to sit next to him.", True),          # 16
        ("But this is an army visit,\nand on army visits, those rules don't apply.", True),     # 17
        ("So today, for once, she gets to ride\nright beside him, in an open car.", True),      # 18
        ("Now, why would anyone want to kill him?", True),                                      # 19
        ("Look at the map.", True),                                                             # 20
        ("This big country here, that's Austria-Hungary, an old empire.", True),                # 21
        ("This small one next door, that's Serbia, a young kingdom.", True),                    # 22
        ("And in between, right where we are: Bosnia.", True),                                  # 23
        ("A lot of Serbs live in Bosnia, and Serbia would love to have it.", True),             # 24
        ("But not even six years ago,\nAustria-Hungary officially took it for itself.", True),  # 25
        ("So these two neighbours can't stand each other,", False),                             # 26
        ("and plenty of young Serbs here in Bosnia want the empire gone.", True),               # 27
        ("And today, of all days,\nis Serbia's great national day of remembrance.", True),      # 28
        ("It's about the worst day an Austrian prince\ncould pick for a parade.", True),        # 29
        ("Now, the route.", True),                                                              # 18
        ("It was announced ahead of time, so anybody could know it.", True),                    # 19
        ("Along the quay to the Town Hall.", True),                                             # 20
        ("Then back the same way,", False),                                                     # 21
        ("and off to the right at this bridge into the old town.", True),                       # 22
        ("Security?", True),                                                                    # 23
        ("The city police, spread thin along the street.", True),                               # 24
        ("The army's just up there in the hills, fresh off manoeuvres.", True),                 # 25
        ("But there's not one soldier on this road.", True),                                    # 26
    ]
    # Sprachaufnahme "F5 Zwischenstand" (audio/)
    AUDIO0, LENGTH = 55.40, 124.90
    VOICE = [(55.60, 57.20), (57.92, 58.94), (60.18, 61.42), (61.92, 64.50), (65.36, 66.52), (66.98, 69.50), (69.96, 71.14), (71.76, 73.14), (73.82, 78.84), (78.84, 81.56), (82.36, 83.56), (84.28, 86.64), (87.14, 90.08), (90.80, 91.68), (92.32, 94.60), (95.02, 97.10), (97.52, 101.06), (101.72, 106.02), (106.02, 111.60), (112.54, 115.14), (115.68, 116.34), (116.84, 121.26), (121.86, 125.46), (126.02, 128.48), (129.24, 133.72), (134.08, 138.74), (139.42, 142.30), (142.80, 146.68), (147.52, 152.24), (152.96, 156.60), (157.26, 158.38), (159.04, 161.82), (162.22, 163.94), (164.48, 165.72), (165.98, 168.96), (169.50, 170.02), (170.68, 173.38), (173.92, 176.40), (177.40, 179.86)]      # Tonspur: Pause nach "past all six of them" um 0,55 s gekuerzt

    # ---------------------------------------------------------------- Zeitplan (Sekunden der Szene)
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_TITLE_OFF = 0.8                              # "ONE STREET. ONE HOUR." aus dem Cold Open verblasst
        self.T_QUAY = (C[1] + 0.4, C[5])                    # "APPEL QUAY"
        self.T_RIVER = (C[2] + 0.1, C[5])                   # "Miljacka", dazu "shallow"
        self.T_SHALLOW = C[3] + 0.1
        self.T_CITY = (C[4] + 0.1, C[5])                    # "CITY"
        self.T_HALL = C[5] + 1.6                            # Rathaus: Ring, dann Name bei "Town Hall"
        self.T_HALL_NAME = C[6] + 0.3
        self.T_HEADED = (C[7], E[7] + 0.2)                  # gestrichelte Linie vom Wagen zum Rathaus
        self.T_CAR = C[8] - 0.1                             # Schnitt: nah an den Wagen
        self.T_FF = (C[8] + 0.2, C[16] - 0.4)               # Wagen-Tafel, ab C[9] mit Sophie; bleibt ueber den ganzen Sophie-Absatz
        self.T_SOPHIE = WT[9][6] - 0.1
        self.T_VIENNA = (C[16] - 0.45, C[16] + 0.55)        # hinaus: Wien und Sarajevo
        self.T_COURT = (C[16] + 0.9, C[17] - 0.45)          # Tafel: am Hof nicht neben ihm
        self.T_CROSS = WT[16][6] - 0.2                      # "isn't even allowed": ihr Platz wird gestrichen
        self.T_HERE = (C[17] - 0.55, C[17] + 0.45)          # zurueck an den Wagen: "But this is an army visit"
        self.T_PAIR = (C[17] + 0.3, C[20] - 0.5)
        self.T_WHY = (C[19] + 0.1, C[20] - 0.3)             # "why would anyone want to kill him?"
        self.T_BOSNIA = (C[20] - 0.45, C[20] + 0.9)         # hinaus: drei Laender
        self.T_AH = WT[21][4] - 0.2                         # "Austria-Hungary"
        self.T_SERBIA = WT[22][6] - 0.2                     # "Serbia"
        self.T_BOS = WT[23][-1] - 0.3                       # "Bosnia"
        self.T_LIVE = C[24] + 0.2                           # "A lot of Serbs live in Bosnia"
        self.T_WANT = WT[24][8] - 0.1                       # "Serbia would love to have it"
        self.T_TL = C[25] - 0.3                             # Zeitleiste
        self.T_ANNEX = WT[25][4] - 0.25                     # erst rot (besetzt), bei "six years ago" die Uebernahme
        self.T_ENEMY = (C[26] + 0.2, C[27] - 0.1)           # "can't stand each other"
        self.T_SERBS = C[27]
        self.T_HOME = (C[28] - 0.35, C[28] + 0.75)          # zurueck in die Stadt
        self.T_DAY = (C[28] + 0.6, E[29] + 0.3)             # Tafel "28 JUNE"
        self.T_ROUTE = (C[30], E[34] + 0.6)                 # Tafel "THE ROUTE"
        self.T_OUT = (C[32], E[32])                         # Hinweg
        self.T_BACK = (C[33], E[33] + 0.2)                  # Rueckweg
        self.T_TURN = (C[34] + 0.1, E[34] - 0.6)            # rechts ab an der Bruecke
        self.T_ROUTE_OFF = E[34] + 0.5
        self.T_POLICE = C[36] + 0.1
        self.T_ARMY = (C[37], C[38] - 0.1)
        self.T_CORDON = C[38] + 0.1
        self.T_NOSOLDIER = (C[38] + 0.3, self.DUR + 1)
        w = self.world_hint
        cx, cy = w
        vx, vy = VIEW
        self.T_M_RIVER = (C[2] - 0.1, C[5] - 0.2)           # 3D-Einblendung: Fluss, dann Stadtseite
        self.T_M_HALL = (C[5] + 1.0, self.T_CAR - 0.2)      # 3D-Einblendung: Rathaus, die Kamera kreist
        self.T_M_POLICE = (C[36] + 0.1, C[37] - 0.1)        # 3D-Einblendung: ein Polizist in der Menge
        self.BOX = (1030, 206, 810, 520)
        self.LBOX = (96, 206, 810, 520)                     # Wagen-Einblendung links, die Karte rechts
        self.CAM = [(0.0, 1850, 545, 2450), (C[1] + 2.4, 2700, 500, 1650), (C[5] - 0.2, 2710, 502, 1640),
                    (E[5] + 0.2, 2990, 600, 760), (self.T_CAR, 3000, 601, 740),
                    (self.T_CAR, cx - 72, cy + 6, 380), (self.T_VIENNA[0], cx - 50, cy + 4, 292),      # langsame Fahrt auf den Wagen zu
                    (self.T_VIENNA[1], vx, vy, VIEW_W), (self.T_HERE[0], vx, vy, VIEW_W * 0.97),
                    (self.T_HERE[1], cx - 70, cy + 6, 360), (self.T_BOSNIA[0], cx - 70, cy + 6, 350),
                    (self.T_BOSNIA[1], vx, vy, VIEW_W * 0.93), (self.T_HOME[0], vx, vy, VIEW_W * 0.88),
                    (self.T_HOME[1], 2200, 470, 1500), (C[32], 2250, 500, 1700), (C[35], 2250, 500, 1680), (C[36] + 0.1, 2680, 520, 1700), (C[37] - 0.1, 2684, 520, 1690),
                    (C[37] + 0.9, ARMY_VIEW[0], ARMY_VIEW[1], ARMY_W), (C[38] - 0.35, ARMY_VIEW[0], ARMY_VIEW[1], ARMY_W * 0.96),
                    (C[38] + 0.75, 2160, 432, 2440), (self.DUR - 1.2, 2170, 434, 2400), (self.DUR, 2300, 470, 1300)]

    world_hint = (2038.3, 385.0)        # Ort des Erzherzog-Wagens (dritter Wagen der stehenden Kolonne), aus der Mittellinie gerechnet

    def camera(self, t):
        return cam_path(self.CAM, t)

    def far(self, t):
        """0 = Stadt, 1 = Regionalansicht."""
        return smooth(math.log(1.5e5), math.log(8e5), math.log(self.camera(t)[2]))

    def near(self, t):
        return self.camera(t)[2] < 500

    def glow(self, t):
        return 0.45 if self.near(t) else 1.0

    def crowd(self, t):
        return 0.7 if self.near(t) else 1.0

    def clock(self, t):
        return "", "10:00", 1.0

    def regions(self, t):
        fa = self.far(t)
        if fa < 0.01:
            return []
        fl = window(t, self.T_AH, self.T_AH + 1.4, 0.3)
        out = [("AUSTRIA-HUNGARY", tuple(int(u + (v - u) * 0.35 * fl) for u, v in zip(AH_FILL, FLASH)), 0.9 * fa)]
        if t > self.T_BOSNIA[0]:
            k = smooth(self.T_ANNEX + 0.5, self.T_ANNEX + 1.5, t)              # rot -> Farbe des Reichs
            fl = smooth(self.T_ANNEX + 0.3, self.T_ANNEX + 0.9, t) * (1 - smooth(self.T_ANNEX + 1.1, self.T_ANNEX + 2.0, t)) + window(t, self.T_BOS, self.T_BOS + 1.4, 0.3)
            col = tuple(int(u + (v - u) * k) for u, v in zip(BOSNIA_BEFORE, BOSNIA_FILL))
            out.append(("BOSNIA", tuple(int(u + (v - u) * 0.6 * min(1.0, fl)) for u, v in zip(col, FLASH)), fa * (0.22 + 0.78 * smooth(self.T_BOS, self.T_BOS + 0.5, t))))
            fs_ = window(t, self.T_SERBIA, self.T_SERBIA + 1.4, 0.3)
            out.append(("KINGDOM OF SERBIA", tuple(int(u + (v - u) * 0.45 * fs_) for u, v in zip(SERBIA_FILL, (190, 230, 200))), 0.95 * fa * (0.35 + 0.65 * smooth(self.T_SERBIA - 0.3, self.T_SERBIA + 0.3, t))))
        return out

    def borders(self, t):
        return self.far(t)

    def credit(self, t):
        if self.camera(t)[2] > 3400:
            return "Borders of 1914: CShapes 2.0 via historical-world-geojson (CC BY 4.0) · Coastlines: GSHHG", self.far(t)
        return None

    # ---------------------------------------------------------------- Bild
    def route_out(self, w):
        return [(x, w.quay_y(x) - 6.0 / MY) for x in range(2090, QUAY_EAST + 1, 15)]

    def route_back(self, w):
        return [(x, w.quay_y(x) + 6.0 / MY) for x in list(range(QUAY_EAST, 2400, -15)) + [2394]]

    TURN = [(2394, 492), (2380, 496), (2376, 509), (2369, 531), (2363, 533), (2328, 532), (2214, 525), (2150, 517)]
    ARMY_AT = (1420, 185)                # Platz des Zeichens im Bild (Suedwesten); die Lager lagen ausserhalb der Karte
    POLICE = [(x, 7.5 if i % 2 else -7.0) for i, x in enumerate(range(1560, 2860, 185))]    # Lage frei gewaehlt

    def draw(self, f):
        t, w = f.t, f.world
        city = 1 - smooth(math.log(6000), math.log(40000), math.log(f.cw))      # Punkte und Wagen nur in der Stadt
        self.army_mark(f)
        if self.near(t):
            f.z = min(f.z, 2.6)
        # Sarajevo als Punkt in der Regionalansicht
        pa = 1 - city
        if pa > 0.01:
            x, y = f.scr(2300, 457)
            f.glow(x, y, 46, WARM, 150 * pa)
            f.disc(x, y, 8.5, INK, 255 * pa)
            f.disc(x, y, 6, WARM, 255 * pa)
            fa = self.far(t)
            if t < self.T_HERE[1]:
                vx, vy = f.scr(*lonlat(16.37, 48.21))
                u = smooth(self.T_VIENNA[1] - 0.1, self.T_VIENNA[1] + 0.7, t)
                if u > 0:
                    f.line([lonlat(16.37, 48.21), (2300, 457)], TEXT_DIM, 2.0, 0.8 * fa, dash=(10, 8), until=u)
                    f.flush_lines()
                f.disc(vx, vy, 8.5, INK, 255 * fa)
                f.disc(vx, vy, 6, TEXT, 255 * fa)
        # "took over": Pfeile aus dem Reich nach Bosnien hinein (Zeichen fuer die Uebernahme, keine Truppenbewegung von 1908)
        if pa > 0.01 and t > self.T_BOSNIA[1] - 0.2 and t < self.T_HOME[0] + 0.3:
            u = smooth(self.T_ANNEX, self.T_ANNEX + 1.1, t)
            aa = self.far(t) * (1 - smooth(self.T_ANNEX + 1.6, self.T_ANNEX + 2.4, t))
            if u > 0 and aa > 0.01:
                for a0, a1 in (((17.9, 45.75), (17.9, 44.75)), ((16.6, 45.9), (17.0, 44.85)), ((19.3, 45.6), (18.75, 44.7)), ((15.9, 43.75), (16.9, 44.05))):
                    for colr, wd in ((INK, 9.0), (FLASH, 4.5)):
                        f.line([lonlat(*a0), lonlat(*a1)], colr, wd, aa, arrow=True, until=u)
                f.flush_lines()
        if city < 0.02:
            return
        # Spalier, das es nicht gibt: hohle Ringe laufen von West nach Ost durch und verschwinden
        if t > self.T_CORDON:
            for ux in range(1500, 2860, 16):
                a = window(t - self.T_CORDON - (ux - 1500) / 1360 * 1.2, 0.0, 1.3, 0.3)
                if a > 0.02:
                    for off in (9.5, -8.5):
                        x, y = f.quay(ux, off / MY)
                        f.ring(x, y, 3.2 * f.z, 1.4, (190, 205, 235), 200 * a)
        for j, (ux, off) in enumerate(self.POLICE):
            a = smooth(self.T_POLICE + 0.16 * j, self.T_POLICE + 0.16 * j + 0.35, t)
            if a > 0.01:
                x, y = f.quay(ux, off / MY)
                k = 5.0 * f.z
                f.patch(x, y, k + 3, lambda d, px, py, q: (d.rectangle([px - (k + 2) * q, py - (k + 2) * q, px + (k + 2) * q, py + (k + 2) * q], fill=INK + (int(255 * a),)),
                                                         d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=(150, 190, 255, int(255 * a)))))
        # Route: hin, zurueck, rechts ab; verblasst wieder
        ra = 1 - smooth(self.T_ROUTE_OFF, self.T_ROUTE_OFF + 1.0, t)
        if ra > 0:
            for pts, (t0, t1), arrow in ((self.route_out(w), self.T_OUT, True), (self.route_back(w), self.T_BACK, False), (self.TURN, self.T_TURN, True)):
                if t > t0:
                    for colr, wd in ((INK, 12.0), ((96, 170, 255), 6.0)):       # kraeftig, damit die Route auf der hellen Strasse steht
                        f.line(pts, colr, wd, 0.95 * ra, arrow=arrow, until=smooth(t0, t1, t))
        # "where the car is headed": gestrichelt vom Wagen zum Rathaus
        a = window(t, *self.T_HEADED, 0.3)
        if a > 0.01:
            f.line(self.route_out(w), TEXT, 2.5, 0.9 * a, dash=(12, 9), arrow=True, until=smooth(self.T_HEADED[0], self.T_HEADED[0] + 1.1, t))
        f.flush_lines()
        # Rathaus
        a = smooth(self.T_HALL, self.T_HALL + 0.4, t)
        if a > 0.01:
            x, y = f.scr(*TOWN_HALL)
            age = t - self.T_HALL
            if 0 <= age < 1.4:
                ph = (age / 0.7) % 1.0
                f.ring(x, y, (16 + 46 * ph) * f.z, 2.2, (255, 255, 255), 210 * (1 - ph))
            k = 6 * f.z
            f.patch(x, y, k + 2, lambda d, px, py, q: d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=TEXT + (int(235 * a),)))
        # Kolonne steht vor dem ersten Mann
        pos = f.motorcade(w.s_of_x(MEN[0][0]) - CAR_STOP_M)
        for j, (t0, _) in enumerate((self.T_FF, self.T_PAIR)):
            age = t - t0
            if 0 <= age < 1.6:
                ph = (age / 0.8) % 1.0
                f.ring(pos[ARCHDUKE][0], pos[ARCHDUKE][1], (14.5 + 40 * ph) * f.z, 2.0, (255, 255, 255), 210 * (1 - ph))
        for i, (ux, off) in enumerate(MEN):
            x, y = f.quay(ux, off)
            f.man(i, x, y, 1.0, halo=1.0)

    def army_mark(self, f):
        """Umgebungsansicht: roter Kreis um das Manoevergebiet, Linie zur Stadt."""
        t = f.t
        a = smooth(math.log(9000), math.log(30000), math.log(f.cw)) * window(t, self.T_ARMY[0] + 0.4, self.C[38] + 0.5, 0.3)
        if a < 0.01:
            return
        x, y = f.scr(*TARCIN)
        sx, sy = f.scr(2300, 457)
        f.line([TARCIN, (2300, 457)], TEXT_DIM, 2.0, 0.8 * a, dash=(10, 8), until=smooth(self.T_ARMY[0] + 1.0, self.T_ARMY[0] + 1.7, t))
        f.flush_lines()
        f.glow(sx, sy, 40, WARM, 150 * a)
        f.disc(sx, sy, 8.5, INK, 255 * a)
        f.disc(sx, sy, 6, WARM, 255 * a)
        k = ease_out_back(min(1.0, max(0.0, (t - self.T_ARMY[0] - 0.7) / 0.5)))
        ta = t - self.T_ARMY[0]
        # Huegel: schematische Kuppen (nur Andeutung des Berglands, keine vermessenen Gipfel)
        for j in range(60):
            u, v = (j * 0.7548777 + 0.31) % 1.0, (j * 0.5698403 + 0.11) % 1.0
            hx, hy = x - 380 + 1560 * u, y - 520 + 760 * v
            px_, py_ = sx - x, sy - y
            w_ = max(0.0, min(1.0, ((hx - x) * px_ + (hy - y) * py_) / (px_ * px_ + py_ * py_)))
            if (math.hypot(hx - x - w_ * px_, hy - y - w_ * py_) < 60 or math.hypot(hx - x, hy - y) < 160 or abs(hx - x) < 240 and 0 < hy - y < 220
                    or abs(hx - sx) < 300 and abs(hy - sy + 20) < 70 or hx < 620 and hy < 420 or hx > 1380 and hy < 150):
                continue
            ha = a * smooth(0.0, 0.5, ta - 0.5 - 0.03 * j)
            if ha < 0.02:
                continue
            hw = 30 + 22 * ((j * 7) % 5) / 4

            def hill(d, px, py, q, hw=hw, ha=ha):
                col = (150, 168, 200, int(120 * ha))
                d.line([(px - hw * q, py + 0.42 * hw * q), (px - 0.12 * hw * q, py - 0.42 * hw * q), (px + 0.2 * hw * q, py - 0.12 * hw * q),
                        (px + 0.5 * hw * q, py - 0.3 * hw * q), (px + hw * q, py + 0.42 * hw * q)], fill=col, width=max(1, int(2 * q)), joint="curve")
            f.patch(hx, hy, hw + 4, hill)
        ph = (ta / 1.1) % 1.0
        R = 104
        f.ring(x, y, R * k + 60 * ph, 2.5, RED, 200 * a * (1 - ph))
        f.disc(x, y, R * k, (60, 22, 24), 150 * a)
        f.ring(x, y, R * k, 4.0, RED, 255 * a)

        def camp(d, px, py, q):
            # Soldaten in Reih und Glied (Figuren), dazu Zelte: Sinnbild, keine Zaehlung
            n = 0
            for row in range(4):
                for col in range(7):
                    fa = a * smooth(0.0, 0.25, ta - 0.9 - 0.025 * n)
                    n += 1
                    cx, cy = px + (col - 3) * 19 * q * k, py + (row - 1.0) * 27 * q * k - 6 * q
                    if math.hypot(cx - px, cy - py + 6 * q) > (R - 22) * q or fa < 0.02:
                        continue
                    c = RED + (int(245 * fa),)
                    d.ellipse([cx - 3.6 * q, cy - 11 * q, cx + 3.6 * q, cy - 3.8 * q], fill=c)
                    d.rounded_rectangle([cx - 4.6 * q, cy - 2.6 * q, cx + 4.6 * q, cy + 10 * q], radius=2.6 * q, fill=c)
                    d.line([(cx + 6.5 * q, cy + 9 * q), (cx + 6.5 * q, cy - 13 * q)], fill=(255, 190, 180, int(230 * fa)), width=max(1, int(1.5 * q)))
            ta2 = a * smooth(0.0, 0.3, ta - 1.5)
            for tx in (-52, -22, 8, 38):
                bx, by = px + (tx + 7) * q, py + 74 * q
                d.polygon([(bx - 13 * q, by + 9 * q), (bx, by - 10 * q), (bx + 13 * q, by + 9 * q)], outline=(255, 205, 195, int(235 * ta2)), fill=(120, 40, 40, int(200 * ta2)))
        f.patch(x, y, R + 4, camp)
        # Entfernung auf der Linie
        da = a * smooth(self.T_ARMY[0] + 1.6, self.T_ARMY[0] + 2.0, t)
        if da > 0.02:
            mx, my = (x + sx) / 2 + 30, (y + sy) / 2 + 8
            ang = math.degrees(math.atan2(sy - y, sx - x))
            fd = font("Inter-Bold.otf", 24)
            tw = int(fd.getlength("ABOUT 25 KM")) + 36
            pill = Image.new("RGBA", (tw, 44), (0, 0, 0, 0))
            dd = ImageDraw.Draw(pill)
            dd.rounded_rectangle([0, 0, tw - 1, 43], radius=22, fill=(16, 23, 38, int(245 * da)), outline=(150, 168, 200, int(220 * da)), width=2)
            dd.text((tw / 2, 22), "ABOUT 25 KM", font=fd, fill=TEXT + (int(255 * da),), anchor="mm")
            pill = pill.rotate(-ang, expand=True, resample=Image.BICUBIC)
            f.img.alpha_composite(pill, (int(mx - pill.width / 2), int(my - pill.height / 2)))

    def three(self, f, fa, t, chk):
        """Drei Laender: Unterzeilen, Serben in Bosnien (Punkte: nur Andeutung, keine Zaehlung), Serbiens Wunsch, Feindschaft."""
        C = self.C
        fm, fs, fb = font("Inter-Medium.otf", 19), font("Inter-Bold.otf", 21), font("InterDisplay-Bold.otf", 46)
        x, y = f.scr(*lonlat(18.6, 47.05))
        label(f, "Reich 2", x, y + 32, "an old empire", "Inter-Medium.otf", 19, TEXT, fa * smooth(self.T_AH + 0.9, self.T_AH + 1.3, t), 1, check=chk)
        x, y = f.scr(*lonlat(21.0, 43.9))
        label(f, "Serbien 2", x, y + 30, "a young kingdom", "Inter-Medium.otf", 18, TEXT, fa * smooth(self.T_SERBIA + 1.0, self.T_SERBIA + 1.4, t), 1, check=chk)
        ka = fa * smooth(self.T_LIVE, self.T_LIVE + 0.3, t)
        if ka > 0.01:                                       # Serben in Bosnien: Punkte in Serbiens Farbe
            import random
            rnd = random.Random(7)
            for q in range(46):
                lo, la = rnd.uniform(16.2, 19.3), rnd.uniform(43.3, 45.0)
                if (lo - 17.7) ** 2 / 2.6 + (la - 44.2) ** 2 / 0.75 > 1:
                    continue
                px, py = f.scr(*lonlat(lo, la))
                k = smooth(self.T_LIVE + 0.03 * q, self.T_LIVE + 0.03 * q + 0.25, t)
                f.disc(px, py, 5.5 * k, INK, 220 * ka)
                f.disc(px, py, 3.8 * k, (170, 226, 190), 255 * ka)
        wa = fa * window(t, self.T_WANT, C[25] - 0.2, 0.3)
        if wa > 0.01:                                       # "would love to have it": Pfeil aus Serbien
            u = smooth(self.T_WANT, self.T_WANT + 0.9, t)
            for colr, wd in ((INK, 9.0), ((170, 226, 190), 4.5)):
                f.line([lonlat(20.4, 43.9), lonlat(18.9, 44.1)], colr, wd, wa, arrow=True, until=u, dash=(12, 8) if colr != INK else None)
            f.flush_lines()
        if t < self.T_TL:
            if t >= self.T_LIVE:
                l1, l2 = ("MANY SERBS LIVE IN BOSNIA", "Serbia would love to have it") if t >= self.T_WANT else ("MANY SERBS LIVE IN BOSNIA", " " * 30)
                card(f, "Tafel Drei", 330, 250, [(l1, fs, (170, 226, 190), 3), (l2, fm, TEXT, 0.5), ("dots: illustration, not a count", font("Inter-Medium.otf", 15), TEXT_DIM, 0.5)], fa * window(t, self.T_LIVE, self.T_TL, 0.3))
            else:
                card(f, "Tafel Drei", 330, 250, [("THREE COUNTRIES", fb, TEXT_WARM, 2), ("an empire, a kingdom, and Bosnia in between", fm, TEXT, 0.5)], fa * window(t, self.T_BOSNIA[1] - 0.3, self.T_LIVE, 0.3))
        ea = fa * window(t, *self.T_ENEMY, 0.3)
        if ea > 0.01:                                       # "can't stand each other": zwei Pfeile gegeneinander an der Grenze
            ph = 0.5 + 0.5 * math.sin((t - self.T_ENEMY[0]) * 9.0)
            for a0, a1, colr in (((19.2, 45.6), (20.3, 44.9), FLASH), ((21.3, 44.3), (20.5, 44.8), (170, 226, 190))):
                f.line([lonlat(*a0), lonlat(*a1)], INK, 10.0, ea, arrow=True)
                f.line([lonlat(*a0), lonlat(*a1)], colr, 5.0 + 1.5 * ph, ea, arrow=True)
            f.flush_lines()
            x, y = f.scr(*lonlat(22.6, 46.4))
            label(f, "Feinde", x, y, "NEIGHBOURS · ENEMIES", "Inter-Bold.otf", 22, RED, ea, 3, check=False)

    def timeline(self, f, a, t):
        """Zeitleiste 1878 (besetzt) - 1908 (annektiert) - 1914, Klammer "not even 6 years"."""
        if a <= 0.01:
            return
        X0, Y0, X1, Y1 = 60, 226, 720, 452
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = int(255 * a)
        d.rounded_rectangle([X0 * 2, Y0 * 2, X1 * 2, Y1 * 2], radius=20, fill=(10, 15, 25, int(235 * a)), outline=(52, 66, 90, A), width=4)
        ax0, ax1, my = (X0 + 70) * 2, (X1 - 70) * 2, (Y0 + 118) * 2
        xof = lambda yr: ax0 + (ax1 - ax0) * (yr - 1878) / 36.0
        k8 = smooth(self.T_ANNEX + 0.2, self.T_ANNEX + 0.7, t)                  # 1908 erscheint
        grow = smooth(self.T_TL + 0.2, self.T_TL + 1.0, t)
        d.line([ax0, my, ax0 + (ax1 - ax0) * grow, my], fill=(96, 110, 138, A), width=5)
        fy, fsm, fbr = font("InterDisplay-Bold.otf", 60), font("Inter-Medium.otf", 34), font("Inter-Bold.otf", 36)
        def stop(yr, col, word, k, anchor):
            x = xof(yr)
            d.ellipse([x - 15, my - 15, x + 15, my + 15], fill=col + (int(A * k),))
            d.text((x, my + 58), str(yr), font=fy, fill=TEXT_WARM + (int(A * k),), anchor=anchor + "m")
            if word:
                d.text((x, my + 112), word, font=fsm, fill=TEXT + (int(A * k),), anchor=anchor + "m")
        stop(1878, (200, 84, 72), "occupied", 1.0, "l")
        stop(1908, AMBER, "annexed", k8, "r")
        stop(1914, CAR, "today", grow, "l")
        if k8 > 0.01:                                                           # Klammer 1908-1914
            xa, xb, yb = xof(1908), xof(1914), my - 44
            K = int(A * k8)
            d.line([xa, yb + 16, xa, yb, xb, yb, xb, yb + 16], fill=AMBER + (K,), width=4)
            d.text(((xa + xb) / 2, yb - 40), "not even 6 years", font=fbr, fill=AMBER + (K,), anchor="mm")
        if t < self.T_SERBS:
            head = "AUSTRIA-HUNGARY  AND  BOSNIA"
        else:
            head = "YOUNG  BOSNIAN  SERBS  WANT  THE  EMPIRE  GONE"
        d.text(((X0 + X1), (Y0 + 30) * 2), head, font=font("Inter-Bold.otf", 36), fill=TEXT + (A,), anchor="mm")
        f.img.alpha_composite(lay.reduce(2))
        if f.col is not None and a > 0.05:
            f.col["texts"].append(("Zeitleiste", (X0, Y0, X1, Y1)))

    SOPHIE = (244, 214, 170)

    def seats(self, d, cx, cy, A, her=1.0, cross=0.0):
        """Zwei Plaetze nebeneinander (doppelte Aufloesung): links er, rechts ihr Platz; her = wie weit sie dort sitzt, cross = durchgestrichen."""
        for k, x in enumerate((cx - 78, cx + 78)):
            d.rounded_rectangle([x - 62, cy - 70, x + 62, cy + 62], radius=18, fill=(40, 50, 70, A), outline=(96, 110, 138, A), width=4)
            d.rounded_rectangle([x - 62, cy - 86, x + 62, cy - 58], radius=12, fill=(96, 110, 138, A))      # Lehne
        d.ellipse([cx - 78 - 40, cy - 40, cx - 78 + 40, cy + 40], fill=INK + (A,))
        d.ellipse([cx - 78 - 34, cy - 34, cx - 78 + 34, cy + 34], fill=CAR + (A,))
        if her > 0.01:
            K = int(A * her)
            d.ellipse([cx + 78 - 40, cy - 40, cx + 78 + 40, cy + 40], fill=INK + (K,))
            d.ellipse([cx + 78 - 34, cy - 34, cx + 78 + 34, cy + 34], fill=self.SOPHIE + (K,))
        if cross > 0.01:
            K = int(A * cross)
            for sg in (1, -1):
                d.line([cx + 78 - 50, cy - 50 * sg, cx + 78 + 50, cy + 50 * sg], fill=RED + (K,), width=11)

    def court(self, f, a, t):
        """Tafel: offizielle Anlaesse in Wien. Ihr Platz neben ihm ist gestrichen, sie sitzt abseits."""
        X0, Y0, X1, Y1 = 90, 236, 850, 566
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = int(255 * a)
        d.rounded_rectangle([X0 * 2, Y0 * 2, X1 * 2, Y1 * 2], radius=20, fill=(10, 15, 25, int(235 * a)), outline=(52, 66, 90, A), width=4)
        d.text(((X0 + X1), (Y0 + 34) * 2), "VIENNA  ·  OFFICIAL  EVENTS", font=font("Inter-Bold.otf", 44), fill=TEXT_WARM + (A,), anchor="mm")
        u = smoother((t - self.T_CROSS) / 0.9)             # "not allowed to sit next to him": sie muss weg
        cx, cy = (X0 + 270) * 2, (Y0 + 150) * 2
        Z = 1.7
        big = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
        self.seats(ImageDraw.Draw(big), 200, 104, A, her=0.0, cross=smooth(0.5, 1.0, u))
        lay.alpha_composite(big.resize((int(400 * Z), int(200 * Z)), Image.LANCZOS), (int(cx - 200 * Z), int(cy - 104 * Z)))
        fnt = font("Inter-SemiBold.otf", 36)
        d.text((cx - 78 * Z + 60, cy + 150), "FRANZ FERDINAND", font=fnt, fill=TEXT + (A,), anchor="rm")
        sx0 = cx + 78 * Z
        sx = sx0 + ((X1 - 120) * 2 - sx0) * u                  # Sophie rueckt an den Rand
        sy = cy - 110 * math.sin(math.pi * u)
        d.ellipse([sx - 68, sy - 68, sx + 68, sy + 68], fill=INK + (A,))
        d.ellipse([sx - 58, sy - 58, sx + 58, sy + 58], fill=self.SOPHIE + (A,))
        d.text((sx, cy + 150), "SOPHIE", font=fnt, fill=self.SOPHIE + (A,), anchor="mm")
        if u < 0.5:
            line, colr, k = "Born a countess, not a royal", TEXT, 1 - smooth(0.2, 0.5, u)
        else:
            line, colr, k = "Not allowed to sit at his side", TEXT, smooth(0.5, 0.9, u)
        d.text(((X0 + X1), (Y1 - 36) * 2), line, font=font("Inter-SemiBold.otf", 42), fill=colr + (int(A * k),), anchor="mm")
        f.img.alpha_composite(lay.reduce(2))
        if f.col is not None and a > 0.05:
            f.col["texts"].append(("Hof-Tafel", (X0, Y0, X1, Y1)))

    def today(self, f, a):
        """Kleine Tafel unter dem Wagen: dieselben zwei Plaetze, heute beide besetzt."""
        if a <= 0.01:
            return
        X0, Y0, X1, Y1 = 86, 786, 916, 892
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = int(255 * a)
        d.rounded_rectangle([X0 * 2, Y0 * 2, X1 * 2, Y1 * 2], radius=20, fill=(10, 15, 25, int(235 * a)), outline=(52, 66, 90, A), width=4)
        big = Image.new("RGBA", (400, 200), (0, 0, 0, 0))
        self.seats(ImageDraw.Draw(big), 200, 104, A)
        lay.alpha_composite(big.resize((300, 150), Image.LANCZOS), ((X0 + 20) * 2, (Y0 + 16) * 2))
        d.text(((X0 + 190) * 2, (Y0 + 34) * 2), "SARAJEVO  ·  TODAY", font=font("Inter-Bold.otf", 40), fill=TEXT_WARM + (A,), anchor="lm")
        d.text(((X0 + 190) * 2, (Y0 + 72) * 2), "Here she sits right beside him", font=font("Inter-Medium.otf", 36), fill=TEXT + (A,), anchor="lm")
        f.img.alpha_composite(lay.reduce(2))
        if f.col is not None and a > 0.05:
            f.col["texts"].append(("Heute-Tafel", (X0, Y0, X1, Y1)))

    def pair(self, f, a, t, sophie, apart=False, title="FRANZ FERDINAND      SOPHIE"):
        """Tafel: zwei Punkte in einem Wagen (nebeneinander) oder getrennt (am Hof)."""
        cx, top = 330, 250
        box = card(f, "Paar-Tafel", cx, top, [(" " * 44, font("Inter-Medium.otf", 20), TEXT, 0)] * 4 + [(title, font("Inter-SemiBold.otf", 17), TEXT, 2)], a)
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        mx, my = (box[0] + box[2]), (top + 70) * 2
        if not apart:
            d.rounded_rectangle([mx - 150, my - 74, mx + 150, my + 74], radius=30, outline=TEXT_DIM + (int(200 * a),), width=4)
        gap = 150 if apart else 52
        for dx, al in ((-gap, a), (gap, a * sophie)):
            if al > 0.02:
                d.ellipse([mx + dx - 30, my - 30, mx + dx + 30, my + 30], fill=INK + (int(255 * al),))
                d.ellipse([mx + dx - 25, my - 25, mx + dx + 25, my + 25], fill=CAR + (int(255 * al),))
        if apart:
            d.line([(mx, my - 60), (mx, my + 60)], fill=TEXT_DIM + (int(220 * a),), width=4)
        f.img.alpha_composite(lay.reduce(2))

    def draw_top(self, f):
        t = f.t
        fb, fm, fs = font("InterDisplay-Bold.otf", 46), font("Inter-Medium.otf", 21), font("Inter-Bold.otf", 21)
        for j, tx in enumerate(("ONE STREET.", "ONE HOUR.")):
            a = 1 - smooth(self.T_TITLE_OFF, self.T_TITLE_OFF + 0.6, t)
            if a > 0.01:
                f.text("Titel %d" % j, (96, 210 + j * 84), tx, font("InterDisplay-Bold.otf", 66), TEXT_WARM, a, 4, "l")
        counter(f, [(AMBER, 1.0)] * 6, 1.0)
        fa = self.far(t)
        city = fa < 0.01
        if city and not self.near(t):
            x, y = f.quay(2520)
            label(f, "Appel Quay", x, y - 46, "APPEL QUAY", "Inter-Bold.otf", 26, TEXT_WARM, window(t, *self.T_QUAY, 0.4), 7)
            x, y = f.quay(2290)
            label(f, "Miljacka", x, y + 52, "Miljacka", "Inter-MediumItalic.otf", 24, (140, 184, 226), window(t, *self.T_RIVER, 0.4), 3)
            label(f, "Fluss", x, y + 82, "shallow · in summer barely a stream", "Inter-Medium.otf", 18, (120, 160, 200), window(t, self.T_SHALLOW, self.T_RIVER[1], 0.4), 0.5)
            x, y = f.scr(2300, 640)
            label(f, "Stadt", x, y, "C I T Y", "Inter-Bold.otf", 26, TEXT_DIM, window(t, *self.T_CITY, 0.4), 6)
            x, y = f.scr(*TOWN_HALL)
            label(f, "Town Hall", x, y - 32 - 6 * f.z, "TOWN HALL", "Inter-SemiBold.otf", 22, TEXT, smooth(self.T_HALL_NAME, self.T_HALL_NAME + 0.4, t) * (1 - smooth(math.log(4000), math.log(9000), math.log(f.cw))), 3) if (t < self.T_CAR or t > self.T_HOME[1]) and not (self.T_M_POLICE[0] - 0.6 < t < self.T_M_POLICE[1] + 0.3) else None
        # Regionalansicht: Wien / Bosnien
        if fa > 0.01:
            chk = f.cw > 1.55e6
            x, y = f.scr(2300, 457)
            label(f, "Sarajevo", x, y + 38, "SARAJEVO", "Inter-Bold.otf", 26, TEXT_WARM, fa, 5, check=chk)
            x, y = f.scr(*lonlat(18.6, 47.05))
            label(f, "Reich", x, y, "A U S T R I A - H U N G A R Y", "Inter-SemiBold.otf", 22, (222, 196, 150), fa * 0.9, 4, check=chk)
            if t < self.T_HERE[1]:
                x, y = f.scr(*lonlat(16.37, 48.21))
                label(f, "Wien", x, y - 30, "VIENNA", "Inter-Bold.otf", 26, TEXT, fa, 5, check=chk)
                a = window(t, *self.T_COURT, 0.3)
                if a > 0.01:
                    self.court(f, a, t)
            else:
                x, y = f.scr(*lonlat(17.75, 44.25))
                fa_b = fa * smooth(self.T_BOS, self.T_BOS + 0.4, t)
                label(f, "Bosnien", x, y, "BOSNIA", "Inter-Bold.otf", 24, TEXT_WARM, fa_b, 5, check=chk)
                label(f, "Bosnien 2", x, y + 30, "occupied since 1878" if t < self.T_ANNEX + 0.9 else "annexed 1908", "Inter-Medium.otf", 17, TEXT, fa_b * 0.9, 1, check=chk)
                x, y = f.scr(*lonlat(21.0, 43.9))
                label(f, "Serbien", x, y, "SERBIA", "Inter-Bold.otf", 24, (200, 226, 208), fa * smooth(self.T_SERBIA, self.T_SERBIA + 0.4, t), 4, check=chk)
                a = fa * smooth(self.T_TL, self.T_TL + 0.4, t)
                self.timeline(f, a, t)
                self.three(f, fa, t, chk)
        # 3D-Einblendungen (Modell)
        qy = f.world.quay_y
        a = window(t, *self.T_M_RIVER, 0.35)
        if a > 0.01:
            u = smooth(self.C[4] - 0.7, self.C[4] + 1.1, t)
            dr = (t - self.T_M_RIVER[0]) * 1.5                 # langsame Fahrt
            inset(f, "Modell Fluss", self.BOX, a, lerp5((2225 + dr, qy(2225) - 16, 74.0, 62.0, 17.0), (2250, qy(2250) + 16, 120.0, -12.0, 26.0), u),
                  "THE CITY SIDE" if t >= self.C[4] else "THE MILJACKA",
                  cut=sweep((2225, qy(2225) - 16, 74.0, 62.0, 17.0), (2250, qy(2250) + 16, 120.0, -12.0, 26.0)) + sweep((2235, qy(2225) - 16, 74.0, 62.0, 17.0), (2250, qy(2250) + 16, 120.0, -12.0, 26.0)))
        a = smooth(self.T_M_HALL[0], self.T_M_HALL[0] + 0.35, t) if t < self.T_CAR else 0.0        # bleibt bis zum Schnitt
        if a > 0.01:
            u = min(1.0, (t - self.T_M_HALL[0]) / (self.T_CAR - self.T_M_HALL[0]))
            inset(f, "Modell Rathaus", self.BOX, a, lerp5((2838, 612, 300.0, -55.0, 58.0), (2838, 612, 128.0, 40.0, 22.0), u), "TOWN HALL", mark=True,
                  cut=sweep((2838, 612, 300.0, -55.0, 58.0), (2838, 612, 128.0, 40.0, 22.0), 9))
        a = window(t, *self.T_M_POLICE, 0.3)
        if a > 0.01:
            u = (t - self.T_M_POLICE[0]) / (self.T_M_POLICE[1] - self.T_M_POLICE[0])
            px = self.POLICE[3][0]
            inset(f, "Modell Polizei", self.BOX, a, lerp5((px - 6, qy(px) + 4, 40.0, -22.0, 24.0), (px, qy(px) + 5, 13.0, 16.0, 11.0), u), "CITY POLICE",
                  cut=sweep((px - 6, qy(px) + 4, 40.0, -22.0, 24.0), (px, qy(px) + 5, 13.0, 16.0, 11.0)),
                  note="Model · position of the policeman assumed", police=[(ux, 5.6) for ux, off in self.POLICE])
        for name, (t0, t1) in (("Modell Paar", self.T_FF), ("Modell Paar 2", self.T_PAIR)):
            a = window(t, t0 + 0.2, t1, 0.3)
            if a > 0.01:
                w = f.world
                ax, ay = w.along(w.s_of_x(MEN[0][0]) - CAR_STOP_M - ARCHDUKE * CAR_GAP_M)
                u = (t - t0) / (t1 - t0)
                title = "HERE: SIDE BY SIDE" if name != "Modell Paar" else "FRANZ FERDINAND AND SOPHIE" if t >= self.C[9] + 0.2 else "ARCHDUKE FRANZ FERDINAND"
                inset(f, name, self.LBOX, a, (ax + 1.0, ay, 12.5 - 1.5 * u, 30.0 - 44.0 * smoother(u), 13.0), title,
                      cut=sweep((ax + 1.0, ay, 12.5, 30.0, 13.0), (ax + 1.0, ay, 11.0, -14.0, 13.0)),
                      note="Model · drawing: AI illustration, not a photograph", cars=w.s_of_x(MEN[0][0]) - CAR_STOP_M,
                      portrait=("bilder/paar-im-wagen.png", "Sophie · Franz Ferdinand", smooth(self.C[9] + 0.2, self.C[9] + 0.7, t) if name == "Modell Paar" else 1.0, 1.33, 0.5))
                if name == "Modell Paar 2":
                    self.today(f, a * smooth(t0 + 0.5, t0 + 0.9, t))
        # Tafeln in der Stadt
        Cc, WTt = self.C, self.WORDT
        CX, TOP = 1500, 760
        if self.T_FF[0] < t < self.T_FF[1] + 0.4:
            fm2 = font("Inter-Medium.otf", 28)              # groesser: am Handy lesbar
            if t < Cc[11]:
                card(f, "Tafel S", CX, TOP, [("SIDE BY SIDE", fb, TEXT_WARM, 2), ("and that's unusual", fm2, TEXT, 0.5)], window(t, Cc[10], Cc[11], 0.3))
            elif t < Cc[13]:
                l2 = "not good enough for a future emperor" if t >= Cc[12] + 0.6 else " " * 44
                card(f, "Tafel S", CX, TOP, [("SOPHIE", fb, self.SOPHIE, 2), ("a countess, but not royal", fm2, TEXT, 0.5), (l2, fm2, TEXT_WARM, 0.5)], window(t, Cc[11], Cc[13], 0.3))
            elif t < Cc[14]:
                card(f, "Tafel S", CX, TOP, [("HE MARRIED HER", fb, TEXT_WARM, 2), ("ANYWAY", fb, TEXT_WARM, 2)], window(t, Cc[13], Cc[14], 0.3))
            else:
                l2 = "×  their children can never inherit" if t >= Cc[15] + 0.2 else " " * 44
                pa = window(t, Cc[14], self.T_FF[1], 0.3)
                card(f, "Tafel S", CX, TOP, [("THE PRICE", font("Inter-Bold.otf", 30), RED, 3), ("×  she will never be empress", fm2, TEXT, 0.5), (l2, fm2, TEXT, 0.5)], pa)
                if pa > 0.01:                               # Sinnbild: eine Krone, die durchgestrichen wird
                    k1 = ease_out_back(min(1.0, max(0.0, (t - Cc[14] - 0.15) / 0.45)))
                    k2 = smooth(Cc[14] + 0.9, Cc[14] + 1.35, t)

                    def crown(d, px, py, q):
                        w_, h_ = 54 * q * k1, 34 * q * k1
                        pts = [(px - w_, py + h_), (px - w_, py - h_ * 0.5), (px - w_ * 0.5, py + h_ * 0.15), (px, py - h_), (px + w_ * 0.5, py + h_ * 0.15),
                               (px + w_, py - h_ * 0.5), (px + w_, py + h_)]
                        d.polygon(pts, fill=(60, 48, 20, int(200 * pa)), outline=AMBER + (int(255 * pa),))
                        d.line(pts + [pts[0]], fill=AMBER + (int(255 * pa),), width=max(1, int(3 * q)), joint="curve")
                        if k2 > 0:
                            x0, y0, x1, y1 = px - 70 * q, py + 46 * q, px + 70 * q, py - 46 * q
                            d.line([(x0, y0), (x0 + (x1 - x0) * k2, y0 + (y1 - y0) * k2)], fill=RED + (int(255 * pa),), width=max(1, int(7 * q)))
                    f.patch(CX, TOP - 62, 76, crown)
        if self.T_PAIR[0] < t < self.T_PAIR[1] + 0.4:
            if t < Cc[18]:
                card(f, "Tafel S", CX, TOP, [("AN ARMY VISIT", fb, TEXT_WARM, 2), ("the court's rules don't apply", fm, TEXT, 0.5)], window(t, Cc[17] + 0.8, Cc[18], 0.3))
            elif t < self.T_WHY[0]:
                card(f, "Tafel S", CX, TOP, [("TODAY, FOR ONCE", fs, TEXT_WARM, 3), ("she rides right beside him,", fm, TEXT, 0.5), ("in an open car", fm, TEXT, 0.5)], window(t, Cc[18], self.T_WHY[0], 0.3))
            else:
                card(f, "Tafel S", CX, TOP, [("WHY WOULD ANYONE", fb, RED, 2), ("WANT TO KILL HIM?", fb, RED, 2)], window(t, *self.T_WHY, 0.3))
        a = window(t, *self.T_DAY, 0.4)
        if t < self.C[29]:
            card(f, "Tafel Tag", 330, 250, [("28 JUNE · VIDOVDAN", fb, TEXT_WARM, 2), ("St Vitus Day: anniversary of the", fm, TEXT, 0.5), ("Battle of Kosovo, 1389", fm, TEXT, 0.5)], a)
        else:
            card(f, "Tafel Tag", 330, 250, [("28 JUNE · VIDOVDAN", fb, TEXT_WARM, 2), ("about the worst day", fm, RED, 0.5), ("for an Austrian prince's parade", fm, RED, 0.5)], a)
        a = window(t, *self.T_ROUTE, 0.4)
        l2 = "announced ahead of time" if t >= self.C[31] else " " * 30
        card(f, "Tafel Route", 330, 250, [("THE ROUTE", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], a)
        a = window(t, self.T_POLICE + 0.5, self.T_ARMY[0], 0.4)
        if city:
            x, y = f.quay(self.POLICE[4][0], self.POLICE[4][1] / MY)
            label(f, "Polizei", x, y + 34, "CITY POLICE", "Inter-SemiBold.otf", 20, (170, 200, 255), a, 3)
        a = window(t, *self.T_ARMY, 0.4)
        card(f, "Tafel Armee", 330, 250, [("THE ARMY", fs, TEXT_WARM, 3), ("out in the hills, not in the city", fm, TEXT, 0.5), ("manoeuvres ended the day before", fm, TEXT, 0.5)], a)
        aa = smooth(math.log(9000), math.log(30000), math.log(f.cw)) * window(t, self.T_ARMY[0] + 0.9, self.C[38] + 0.3, 0.3)
        if aa > 0.01:
            chk = f.cw > 0.9 * ARMY_W
            x, y = f.scr(*TARCIN)
            label(f, "Armee", x, y + 138, "THE ARMY", "Inter-Bold.otf", 26, RED, aa, 5, check=chk)
            label(f, "Armee 2", x, y + 170, "on manoeuvres in the hills near Tarčin", "Inter-Medium.otf", 19, TEXT, aa, 0.5, check=chk)
            x, y = f.scr(2300, 457)
            label(f, "Sarajevo 2", x, y - 34, "SARAJEVO · THE MOTORCADE", "Inter-Bold.otf", 24, TEXT_WARM, aa, 5, check=chk)
        if city:
            x2, y2 = f.quay(1760)
            label(f, "Keine Soldaten", x2, y2 - 60, "NO SOLDIERS HERE", "Inter-Bold.otf", 22, (190, 205, 235), window(t, self.T_CORDON + 0.2, self.DUR - 1.6, 0.3), 4)
        a = window(t, *self.T_NOSOLDIER, 0.4)
        card(f, "Tafel Soldaten", 330, 250, [("ON THIS ROAD", fs, TEXT_WARM, 3), ("not one soldier", fm, TEXT, 0.5)], a)


if __name__ == "__main__":
    main(Programme())
