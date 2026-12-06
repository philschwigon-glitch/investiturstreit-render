#!/usr/bin/env python3
"""Cold Open, Aufnahme "F5" (erste Minute). Aufruf siehe sarajevo.py."""
import math
from sarajevo import *
from modell import inset, lerp5, sweep, man_xy

FOTO = os.path.join(ROOT, "quellen", "Postkarte Appel-Quai 28-06-1914 (Commons).jpg")
CITIES = [("VIENNA", 16.37, 48.21), ("BELGRADE", 20.46, 44.82), ("ROME", 12.50, 41.90), ("PARIS", 2.35, 48.86),
          ("LONDON", -0.13, 51.51), ("CONSTANTINOPLE", 28.98, 41.01)]
SARAJEVO = (2300.0, 457.0)          # Bildmitte der nahen Einstellung; die Europa-Ansicht bleibt darauf zentriert


EUROPE = lonlat(21.0, 46.5)                      # Mitte der zweiten Europa-Ansicht
EMPIRE_FILL = [(112, 80, 42), (92, 82, 58), (104, 70, 54), (120, 96, 50)]      # je Reich leicht anders, damit sie sich trennen
EMPIRE_FLASH = (255, 200, 120)
BORDER_CREDIT = "CShapes 2.0 via historical-world-geojson (CC BY 4.0)"
# Tote 1914-1918, Soldaten und Zivilisten, in Millionen (von, bis, Nachkommastellen); Quelle siehe quellen/QUELLEN.md
DEATHS = [("AUSTRIA-HUNGARY", 18.6, 48.0, 1.8, 2.1, 1, True), ("GERMANY", 10.4, 51.4, 2.2, 2.8, 1, True),
          ("RUSSIA", 38.0, 54.0, 2.8, 3.4, 1, True), ("OTTOMAN EMPIRE", 38.5, 38.9, 2.8, 3.3, 1, True),
          ("FRANCE", 2.4, 47.2, 1.7, 1.7, 1, False), ("UNITED KINGDOM", -1.8, 53.2, 0.9, 1.0, 1, False),
          ("ITALY", 12.3, 43.3, 1.1, 1.3, 1, False), ("SERBIA", 21.0, 43.6, 0.75, 1.25, 2, False),
          ("ROMANIA", 26.0, 45.3, 0.6, 0.7, 1, False)]


class ColdOpen(Scene):
    name = "s00-cold-open"
    out = "ausgabe/cold-open.mp4"
    GEO = True
    DETAIL = (1960, 2260, 330, 480)             # scharfer Ausschnitt um die Maenner 1 bis 3 fuer die Nahaufnahme
    WORDS = "woerter-f5-gekuerzt.json"
    SCRIPT = [
        ("See this line?", False),                                                              # 0
        ("That's a street.", False),                                                            # 1
        ("One street in Sarajevo, running along a river.", True),                               # 2
        ("It's a Sunday morning, June 28th, 1914.", True),                                      # 3
        ("Now watch.", False),                                                                  # 4
        ("One, two, three, four, five, six.", True),                                            # 5
        ("Six men standing in the crowd along this street,", False),                            # 6
        ("and every one of them has a bomb or a pistol in his coat.", True),                    # 7
        ("From the first man to the last, it's less than half a kilometre,", False),            # 8
        ("a five-minute walk.", True),                                                          # 9
        ("And over here,", False),                                                              # 10
        ("a car is about to drive down that street,", False),                                   # 11
        ("past all six of them.", True),                                                        # 12
        ("What happens on this one stretch of road in the next hour\nbrings down four empires", False),   # 13
        ("and kills some sixteen million people.", True),                                       # 14
        ("And the way you've probably heard that story,", False),                               # 15
        ("it gets one thing wrong.", True),                                                     # 16
        ("You can only really see it from up here.", True),                                     # 17
        ("So let's watch.", False),                                                             # 18
        ("One street, one hour.", True),                                                        # 19
    ]
    # Sprachaufnahme "F5 Zwischenstand" (audio/), Zeiten aus audio/zeiten-f5-automatisch.txt und woerter-f5.json
    AUDIO0, LENGTH = 0.0, 55.45
    VOICE = shifted([(0.00, 0.90), (1.46, 2.40), (2.78, 6.00), (6.46, 9.90), (10.64, 11.30), (11.82, 18.50), (19.32, 21.90),
             (22.36, 25.30), (25.68, 28.90), (29.28, 30.40), (31.04, 31.70), (32.16, 34.20), (34.52, 36.10), (37.22, 42.60),
             (42.66, 45.20), (45.86, 47.70), (48.18, 49.40), (49.78, 51.90), (52.56, 53.50), (53.92, 55.80)], 0.55, 36.6)      # Tonspur: Pause nach "past all six of them" um 0,55 s gekuerzt

    # ---------------------------------------------------------------- Zeitplan (Sekunden der Aufnahme)
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        self.T_CITY = (1.3, 2.5)                    # "That's a street": die Stadt erscheint um die Linie
        self.T_OUT, self.T_EU, self.T_IN, self.T_BACK = 2.85, 3.95, 4.75, 6.15     # hinaus nach Europa, halten, wieder hinein
        self.T_RIVER = (6.0, 9.8)                   # "Miljacka"
        self.T_HUD = (6.4, 7.4)                     # Uhr und Datum bei "Sunday morning, June 28th, 1914"
        self.T_CROWD = (7.2, 9.6)                   # Zuschauer am Strassenrand
        self.T_MAN = [w - 0.08 for w in WT[5]]      # "One ... six": jeder Punkt auf sein Zahlwort
        self.MEN_POP, self.MEN_RING = 0.4, 1.1
        self.T_NEAR = (C[6] - 0.05, E[7] + 0.1)     # Schnitt in die Menge (Maenner 1 bis 4), bis "in his coat"
        self.T_FLY = (WT[5][0] - 0.9, WT[5][5] + 1.25)       # 3D-Einblendung: Flug die Strasse entlang beim Zaehlen
        self.T_STREET = (C[6] + 0.1, E[7])          # 3D-Einblendung: die Maenner in der Menge
        self.T_PULSE = (C[7] + 0.2, E[7])           # "a bomb or a pistol": alle sechs pulsieren
        self.T_MEASURE = (C[8] + 0.2, C[8] + 1.7)   # Messlinie vom ersten zum letzten Mann
        self.T_M_LABEL, self.T_M_LABEL2 = WT[8][7] - 0.1, C[9]      # "less than half a kilometre", "a five-minute walk"
        self.T_WALK = (WT[8][7], E[9] + 0.3)        # ein Punkt geht die Strecke ab
        self.T_M_OFF = C[10] - 0.25
        self.T_WEST = C[10] - 0.1                   # Schnitt: "And over here" - die Kolonne wartet im Westen
        self.T_PHOTO = (C[11] + 0.5, C[12] + 0.6)   # Postkarte von 1914, klein in der Wagen-Einblendung
        self.T_M_CAR = (C[10] + 0.15, C[12] + 0.75)  # 3D-Einblendung: der Wagen steht, faehrt dann los; die Kamera faehrt mit
        self.T_GO, self.T_STOP = C[12] - 0.2, C[12] + 3.6           # "past all six": faehrt los, haelt vor dem ersten Mann
        self.CAR_START_X, self.CAR_STOP_M = 1700.0, 22.0
        self.T_EMP = WT[13][14] - 0.35              # "four empires": hinaus auf Europa, die vier Reiche leuchten nacheinander auf
        self.T_W_OUT, self.T_W_IN, self.T_W_BACK = self.T_EMP - 0.95, E[14] + 0.4, E[14] + 1.55
        self.EMP_STEP = 0.3
        self.T_DEAD = C[14] + 0.1                   # "sixteen million": Zahlen je Land steigen
        self.DEAD_STEP, self.DEAD_RISE = 0.1, 1.5
        self.T_PULL = C[17] - 0.3                   # "from up here": Kamera steigt in die Totale
        self.T_TITLE = (WT[19][0] - 0.05, WT[19][2] - 0.05)         # "One street", "one hour"
        sx, sy = SARAJEVO
        self.CAM = [(0.0, sx, sy, 1160), (self.T_OUT, sx, sy, 1110), (self.T_EU, sx, sy, 4.6e6), (self.T_IN, sx, sy, 4.4e6),
                    (self.T_BACK, sx, sy, 1096), (self.T_FLY[0], 2296, 486, 1050), (self.T_NEAR[0], 2296, 486, 1050),
                    (self.T_NEAR[0], 2160, 420, 176), (self.T_NEAR[1], 2162, 420, 160),
                    (self.T_NEAR[1], 2296, 456, 1050), (self.T_WEST, 2300, 457, 1070),
                    (self.T_WEST, 1800, 368, 420), (self.T_GO, 1810, 369, 400),
                    (self.T_STOP - 0.2, 2190, 432, 1000), (self.T_W_OUT, 2188, 432, 990),
                    (self.T_EMP + 0.1, EUROPE[0], EUROPE[1], 6.6e6), (self.T_W_IN, EUROPE[0], EUROPE[1], 6.4e6),
                    (self.T_W_BACK, 2182, 430, 960), (self.T_PULL, 2170, 428, 900),
                    (self.T_PULL + 5.2, 1850, 545, 2400), (self.DUR, 1850, 545, 2450)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def city(self, t):
        return smooth(*self.T_CITY, t)

    def near(self, t):
        return self.T_NEAR[0] <= t < self.T_NEAR[1]

    def crowd(self, t):
        return smooth(*self.T_CROWD, t) * (0.6 if self.near(t) else 1.0)

    def glow(self, t):
        return 0.38 if self.near(t) else 1.0

    def clock(self, t):
        return "", "10:00", smooth(*self.T_HUD, t)

    def europe(self, t):
        """0 = Stadt, 1 = ganz Europa (fuer Beschriftungen)."""
        return smooth(math.log(2e5), math.log(1.5e6), math.log(self.camera(t)[2]))

    REGIONS = ("AUSTRIA-HUNGARY", "GERMANY", "RUSSIA", "OTTOMAN")

    def regions(self, t):
        if t < self.T_W_OUT:
            return []
        dim = smooth(self.T_DEAD - 0.3, self.T_DEAD + 0.6, t)          # nach dem Aufleuchten: gedaempft unter den Zahlen
        out = []
        for i, n in enumerate(self.REGIONS):
            a = smooth(self.T_EMP + i * self.EMP_STEP, self.T_EMP + i * self.EMP_STEP + 0.3, t)
            flash = a * (1 - smooth(self.T_EMP + i * self.EMP_STEP + 0.3, self.T_EMP + i * self.EMP_STEP + 0.9, t))
            c = tuple(int(u + (v - u) * flash) for u, v in zip(EMPIRE_FILL[i], EMPIRE_FLASH))
            out.append((n, c, a * (0.92 - 0.14 * dim) * self.europe(t)))
        return out

    def borders(self, t):
        return 0.0 if t < self.T_W_OUT else self.europe(t)

    def credit(self, t):
        if self.camera(t)[2] > 3400:
            if t > self.T_W_OUT:
                return "Borders of 1914: " + BORDER_CREDIT + " · Coastlines: GSHHG · Deaths: estimates, see description", self.europe(t)
            return "Coastlines: GSHHG", self.europe(t)
        return "Map data © OpenStreetMap contributors", self.city(t)

    # ---------------------------------------------------------------- Bild
    def measure_line(self, w):
        return [(x, w.quay_y(x) + 34.0 / MY) for x in list(range(MEN[0][0], MEN[5][0], 12)) + [MEN[5][0]]]

    def draw(self, f):
        t, w = f.t, f.world
        if self.near(t):
            f.z = min(f.z, 2.6)
        z = f.z
        # Sarajevo als Punkt, sobald die Stadt zu klein wird
        lw = math.log(f.cw)
        pa = smooth(math.log(5000), math.log(40000), lw)
        if pa > 0.01:
            x, y = f.scr(2300, 457)
            f.glow(x, y, 46, WARM, 150 * pa)
            f.disc(x, y, 8.5, INK, 255 * pa)
            f.disc(x, y, 6, WARM, 255 * pa)
            ea = self.europe(t) if t < self.T_W_OUT else 0.0
            for nm, lo, la in CITIES:
                cx, cy = f.scr(*lonlat(lo, la))
                f.disc(cx, cy, 4, GREY, 255 * ea)
        # Messlinie vom ersten zum letzten Mann
        ma = 1 - smooth(self.T_M_OFF, self.T_M_OFF + 0.2, t)
        if t > self.T_MEASURE[0] and ma > 0 and not self.near(t):
            ml = self.measure_line(w)
            u = smooth(*self.T_MEASURE, t)
            f.line(ml, INK, 6.0, 0.9 * ma, until=u)
            f.line(ml, TEXT, 2.5, ma, until=u)
            for q, k in ((ml[0], 1.0), (ml[-1], u)):
                if k > 0.98:
                    f.line([(q[0], q[1] - 9 / MY), (q[0], q[1] + 9 / MY)], TEXT, 2.5, ma)
            f.flush_lines()
            if t > self.T_WALK[0]:
                P = Path(ml)
                x, y = f.scr(*P.at(P.len * smooth(self.T_WALK[0], self.T_WALK[1], t) ** 0.9))
                f.disc(x, y, 7.5, INK, 255 * ma)
                f.disc(x, y, 5, TEXT, 255 * ma)
        # Kolonne: wartet im Westen, faehrt bei "past all six" los und haelt vor dem ersten Mann
        if t >= self.T_WEST:
            s0, s1 = w.s_of_x(self.CAR_START_X), w.s_of_x(MEN[0][0]) - self.CAR_STOP_M
            head = s0 + (s1 - s0) * smoother((t - self.T_GO) / (self.T_STOP - self.T_GO))
            pos = f.motorcade(head)
            age = t - (self.C[11] + 0.05)
            if 0 <= age < 1.6:
                ph = (age / 0.8) % 1.0
                f.ring(pos[ARCHDUKE][0], pos[ARCHDUKE][1], (14.5 + 40 * ph) * z, 2.0, (255, 255, 255), 210 * (1 - ph))
        # die sechs Maenner
        pm = window(t, *self.T_PULSE, 0.3)
        for i, (ux, off) in enumerate(MEN):
            ta = self.T_MAN[i]
            if t < ta:
                continue
            x, y = f.quay(ux, off)
            age = t - ta
            k = ease_out_back(age / self.MEN_POP)
            r = 14.5 * z * k
            if age < self.MEN_RING:
                f.ring(x, y, r + 70 * z * (age / self.MEN_RING), 2.4, AMBER, 220 * (1 - age / self.MEN_RING))
            if pm > 0:
                ph = ((t - self.T_PULSE[0]) * 1.2 - i * 0.08) % 1.0
                f.ring(x, y, r + 42 * z * ph, 2.2, AMBER, 190 * (1 - ph) * pm)
            f.man(i, x, y, k, halo=min(1.0, age / 0.4))

    def photo(self, f, a, t):
        """Postkarte als Einschub: leicht eingefaerbt, langsam naeher, mit Quellenzeile."""
        if not hasattr(self, "_foto"):
            im = Image.open(FOTO).convert("L").crop((10, 22, 836, 640))      # ohne den gedruckten Titel am rechten Rand
            lo, hi = np.array((16, 24, 40), dtype=np.float32), np.array((238, 226, 204), dtype=np.float32)
            g = (np.asarray(im, dtype=np.float32) / 255.0) ** 1.05
            self._foto = Image.fromarray((lo + (hi - lo) * g[..., None]).astype(np.uint8), "RGB")
        im = self._foto
        bw, bh = 800, 598
        bx, by = W - 96 - bw, 204
        k = (t - self.T_PHOTO[0]) / (self.T_PHOTO[1] - self.T_PHOTO[0])
        zf = 1.0 + 0.07 * k                                                   # langsam naeher
        cw_, ch_ = im.width / zf, im.height / zf
        cx, cy = im.width * 0.56, im.height * 0.62
        box = (cx - cw_ * 0.56, cy - ch_ * 0.62, cx + cw_ * 0.44, cy + ch_ * 0.38)
        pic = im.resize((bw, bh), Image.LANCZOS, box=box)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        d.rectangle([bx - 12, by - 12, bx + bw + 12, by + bh + 56], fill=(8, 12, 20, int(240 * a)), outline=BUILD_LINE + (int(255 * a),), width=2)
        f.img.alpha_composite(lay)
        pic.putalpha(int(255 * a))
        f.img.alpha_composite(pic, (bx, by))
        if f.col is not None:
            f.col["texts"].append(("Foto", (bx - 12, by - 12, bx + bw + 12, by + bh + 56)))
        f.text("Foto#a", (bx, by + bh + 12), "APPEL QUAY · 28 JUNE 1914", font("Inter-SemiBold.otf", 19), TEXT, a, 3, "l", shadow=False, check=False)
        f.text("Foto#b", (bx + bw, by + bh + 14), "Postcard, 1914. Photographer unknown.", font("Inter-Medium.otf", 16), TEXT_DIM, a * 0.9, 0.5, "r", shadow=False, check=False)

    def draw_top(self, f):
        t = f.t
        # Europa: Staedte zur Einordnung
        ea = self.europe(t) if t < self.T_W_OUT else 0.0
        if ea > 0.01:
            x, y = f.scr(2300, 457)
            la = ea * smooth(self.T_EU - 0.15, self.T_EU + 0.2, t)
            label(f, "Sarajevo", x, y + 40, "SARAJEVO", "Inter-Bold.otf", 34, TEXT_WARM, la, 6, check=f.cw > 4.3e6)
            cx, cy = f.scr(*lonlat(17.6, 47.25))
            label(f, "Reichsname", cx, cy, "A U S T R I A - H U N G A R Y", "Inter-SemiBold.otf", 22, (120, 140, 172), ea * 0.85, 4, check=f.cw > 4.3e6)
            for nm, lo, la_ in CITIES:
                cx, cy = f.scr(*lonlat(lo, la_))
                label(f, "Stadt " + nm, cx, cy - 22, nm, "Inter-SemiBold.otf", 19, TEXT_DIM, ea * 0.9, 3, check=f.cw > 4.3e6)
        a = window(t, *self.T_RIVER, 0.6)
        x, y = f.quay(2000)
        label(f, "Miljacka", x + 20, y + 58, "Miljacka", "Inter-MediumItalic.otf", 25, (140, 184, 226), a, 3)
        # Zaehler: fuellt sich beim Zaehlen
        if not self.near(t) or True:
            counter(f, [(AMBER, smooth(tm, tm + 0.4, t)) for tm in self.T_MAN], smooth(self.T_MAN[0] - 0.5, self.T_MAN[0] - 0.1, t))
        # Messlinie: Beschriftung
        if not self.near(t):
            ma = 1 - smooth(self.T_M_OFF, self.T_M_OFF + 0.2, t)
            x, y = f.quay(2400, 34.0 / MY)
            label(f, "Mass", x - 30, y - 62, "LESS THAN 500 M", "Inter-Bold.otf", 26, TEXT, ma * smooth(self.T_M_LABEL, self.T_M_LABEL + 0.3, t), 4)
            label(f, "Mass 2", x - 30, y - 30, "A FIVE-MINUTE WALK", "Inter-SemiBold.otf", 20, TEXT_DIM, ma * smooth(self.T_M_LABEL2, self.T_M_LABEL2 + 0.3, t), 3)
        a = window(t, *self.T_M_CAR, 0.3)
        if a > 0.01:
            w = f.world
            s0, s1 = w.s_of_x(self.CAR_START_X), w.s_of_x(MEN[0][0]) - self.CAR_STOP_M
            head = s0 + (s1 - s0) * smoother((t - self.T_GO) / (self.T_STOP - self.T_GO))
            ax, ay = w.along(head - ARCHDUKE * CAR_GAP_M)
            u = (t - self.T_M_CAR[0]) / (self.T_M_CAR[1] - self.T_M_CAR[0])
            inset(f, "Modell Wagen", (W - 96 - 800, 204, 800, 560), a, (ax + 1.5, ay, 15.5 + 5.0 * u, 62.0 - 52.0 * smoother(u), 13.0 + 3.0 * u), "THE ARCHDUKE'S CAR",
                  cut=sweep(w.along(s0 - ARCHDUKE * CAR_GAP_M) + (15.5, 62.0, 13.0), w.along(s1 - ARCHDUKE * CAR_GAP_M) + (20.5, 10.0, 16.0)),
                  note="Model · car and figures simplified", cars=head, portrait=(FOTO, "Postcard, 1914", window(t, *self.T_PHOTO, 0.3), 1.34, 0.4, (10, 22, 836, 640)))
        # 3D-Einblendungen (Modell): Flug beim Zaehlen, dann die Maenner in der Menge
        a = window(t, *self.T_FLY, 0.3)
        if a > 0.01:
            pts = [(2062.0, f.world.quay_y(2062.0))] + [man_xy(f.world, i) for i in range(6)]      # Kamera springt von Mann zu Mann und haelt
            cur = max([i + 1 for i, tm in enumerate(self.T_MAN) if t >= tm - 0.5] or [0])
            k = smoother((t - (self.T_MAN[cur - 1] - 0.5)) / 0.55) if cur else 1.0
            px, py = (pts[max(cur - 1, 0)][j] + (pts[cur][j] - pts[max(cur - 1, 0)][j]) * k for j in (0, 1))
            inset(f, "Modell Flug", (96, 150, 780, 470), a, (px, py, 40.0 + 14.0 * math.sin(math.pi * k) * (cur > 4), 20.0, 20.0), "ON THE QUAY",
                  cut=[p + (40.0, 20.0, 20.0) for p in pts],
                  men=[(i, smooth(tm, tm + 0.3, t)) for i, tm in enumerate(self.T_MAN) if t >= tm - 0.1])
        a = smooth(self.T_STREET[0], self.T_STREET[0] + 0.3, t) if t < self.T_NEAR[1] else 0.0     # bleibt bis zum Schnitt zurueck
        if a > 0.01:
            u = min(1.0, (t - self.T_STREET[0]) / (self.T_STREET[1] - 0.6 - self.T_STREET[0]))
            inset(f, "Modell Menge", (1030, 206, 810, 520), a, lerp5((2114, 407, 105.0, 8.0, 46.0), (2108, 409, 24.0, 34.0, 13.0), u), "IN THE CROWD",
                  cut=sweep((2114, 407, 105.0, 8.0, 46.0), (2108, 409, 24.0, 34.0, 13.0)),
                  men=[(i, 1.0) for i in range(4)])
        # zweite Europa-Ansicht: vier Reiche, dann Tote je Land (Schaetzungen, Grenzen von 1914)
        wa = self.europe(t) * (1 - smooth(self.T_W_IN, self.T_W_IN + 0.25, t)) if t >= self.T_W_OUT else 0.0
        if wa > 0.01:
            chk = f.cw > 6.2e6
            d = ImageDraw.Draw(f.img)
            ei = 0
            for j, (nm, lo, la, lo_m, hi_m, dec, emp) in enumerate(DEATHS):
                cx, cy = f.scr(*lonlat(lo, la))
                if emp:
                    na = wa * smooth(self.T_EMP + ei * self.EMP_STEP, self.T_EMP + ei * self.EMP_STEP + 0.3, t)
                    ei += 1
                else:
                    na = wa * smooth(self.T_DEAD + j * self.DEAD_STEP - 0.1, self.T_DEAD + j * self.DEAD_STEP + 0.2, t)
                label(f, "Land " + nm, cx, cy, nm, "Inter-Bold.otf", 21 if emp else 17, TEXT_WARM if emp else TEXT_DIM, na, 3.5 if emp else 2.5, check=chk)
                k = 1 - (1 - max(0.0, min(1.0, (t - self.T_DEAD - j * self.DEAD_STEP) / self.DEAD_RISE))) ** 3
                if k > 0:
                    fm = "%%.%df" % dec
                    txt = (fm % (lo_m * k) if lo_m == hi_m else (fm + "–" + fm) % (lo_m * k, hi_m * k)) + " M"
                    label(f, "Tote " + nm, cx, cy + (36 if emp else 30), txt, "InterDisplay-Bold.otf", 38 if emp else 30, TEXT, wa, 0.5, check=chk)
                    bw = font("InterDisplay-Bold.otf", 38 if emp else 30).getlength(txt) / 2
                    bx, by = cx - bw - 18, cy + (55 if emp else 45)
                    d.rectangle([bx, by - hi_m * k * 14, bx + 8, by], fill=(AMBER if emp else GREY) + (int(255 * wa),))
            ta = wa * smooth(self.T_DEAD, self.T_DEAD + 0.4, t)
            label(f, "Tote Titel", W / 2 - 60, 100, "DEATHS 1914–1918 · SOLDIERS AND CIVILIANS", "Inter-Bold.otf", 24, TEXT_WARM, ta, 4, check=chk)
            label(f, "Tote Titel 2", W / 2 - 60, 134, "Estimates within the borders of 1914. All countries together: 15 to 22 million.", "Inter-Medium.otf", 19, TEXT_DIM, ta, 0.5, check=chk)
        for j, (tx, tt) in enumerate(zip(("ONE STREET.", "ONE HOUR."), self.T_TITLE)):
            a = smooth(tt, tt + 0.35, t)
            if a > 0.01:
                f.text("Titel %d" % j, (96, 210 + j * 84), tx, font("InterDisplay-Bold.otf", 66), TEXT_WARM, a, 4, "l")


if __name__ == "__main__":
    main(ColdOpen())
