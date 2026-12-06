#!/usr/bin/env python3
"""Kapitel 7 (Aufnahme F5 komplett, 582,6 s bis zum Ende): Europa in zwei Buendnissen, 37 Tage, Princips Haft,
die Gegenfrage, Schluss an der Ecke, Ausblick auf das naechste Video. Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import picture
from s05_five_feet import PLAN, RED, TURN

EU = lonlat(11.0, 49.5)
EU_W = 5.4e6
BK = lonlat(17.8, 46.0)                      # naehere Ansicht: Wien, Belgrad, Sarajevo
BK_W = 2.3e6
TH = lonlat(14.15, 50.51)                    # Theresienstadt (Terezin)
SARAJEVO = (2300, 457)
CITY = {"VIENNA": (16.37, 48.21), "BELGRADE": (20.46, 44.82), "BERLIN": (13.40, 52.52), "PARIS": (2.35, 48.86), "LONDON": (-0.13, 51.51),
        "ST PETERSBURG": (28.5, 57.3), "BRUSSELS": (4.35, 50.85)}
UK_ = "UNITED KINGDOM OF GREAT BRITAIN AND IRELAND"
CENTRAL, ENTENTE, NEUTRAL = (150, 86, 54), (48, 104, 132), (72, 88, 92)
HOT = {CENTRAL: (214, 112, 60), ENTENTE: (70, 150, 190), NEUTRAL: (70, 150, 190)}
FLASH = (255, 226, 170)
SEA_NIGHT = (6, 12, 24)


def mix(a, b, k):
    return tuple(int(u + (v - u) * k) for u, v in zip(a, b))


class ThirtySevenDays(Scene):
    name = "s07-thirty-seven-days"
    out = "ausgabe/kapitel/k7-thirty-seven-days.mp4"
    GEO = True
    DETAIL = True
    REGIONS = ("GERMANY", "AUSTRIA-HUNGARY", "FRENCH REPUBLIC", "RUSSIA", "UNITED KINGDOM OF GREAT BRITAIN AND IRELAND", "KINGDOM OF SERBIA", "BELGIUM")
    WORDS = "woerter-f5c.json"
    SCRIPT = [
        ("Now let's pull back. Way back.", True),                                                    # 0
        ("From this corner to the whole of Europe.", True),                                          # 1
        ("So the heir to the throne of Austria-Hungary\nhas just been shot dead by Bosnian Serbs,", False),   # 2
        ("with weapons that came from here: Serbia.", True),                                         # 3
        ("Remember the line?", True),                                                                # 4
        ("For the men who run Austria-Hungary, that's all they need.", True),                        # 5
        ("Some of them have wanted to crush Serbia for years.", True),                               # 6
        ("Now they've got their reason.", True),                                                     # 7
        ("Did Serbia's government actually order the killing?", True),                               # 8
        ("Vienna sends its own investigator to find out.", True),                                    # 9
        ("His answer: there's no proof of that.", True),                                             # 10
        ("It doesn't matter.", True),                                                                # 11
        ("July 23rd. Vienna sends Serbia a list of demands,\nwith forty-eight hours to say yes.", True),      # 12
        ("And the list is written so that no country could accept all of it.", True),                # 13
        ("Serbia accepts almost everything.", True),                                                 # 14
        ("Not enough.", True),                                                                       # 15
        ("July 28th. One month to the day after the shots.", True),                                  # 16
        ("Austria-Hungary declares war on Serbia.", True),                                           # 17
        ("And that could have been it.\nOne big country against one small one.", True),              # 18
        ("But look at the map. Nobody here is on their own.", True),                                 # 19
        ("Serbia has a big friend: Russia.", True),                                                  # 20
        ("So Russia gets its army ready.", True),                                                    # 21
        ("Austria-Hungary has a big friend too: Germany.", True),                                    # 22
        ("So Germany declares war on Russia.", True),                                                # 23
        ("Russia's partner is France.", True),                                                       # 24
        ("So Germany declares war on France as well.", True),                                        # 25
        ("And to get there, it marches straight through little Belgium.", True),                     # 26
        ("And Belgium has a protector: Britain.", True),                                             # 27
        ("August 4th. Britain's in.", True),                                                         # 28
        ("Thirty-seven days. From one street corner to the whole map.", True),                       # 29
        ("Princip doesn't hang.", True),                                                             # 30
        ("He's twenty-seven days short of his twentieth birthday,", False),                          # 31
        ("and that makes him too young for the death penalty.", True),                               # 32
        ("He gets twenty years, up here, in a fortress prison.", True),                              # 33
        ("He dies there of tuberculosis in April 1918,", False),                                     # 34
        ("about six months before the war ends.", True),                                             # 35
        ("Now, would the war have happened anyway?", True),                                          # 36
        ("Plenty of people say yes. Europe was a powder keg\nand any spark would have done it.", True),   # 37
        ("Maybe. But remember those men in Vienna\nwho wanted to crush Serbia for years?", True),    # 38
        ("One man kept telling them no.", True),                                                     # 39
        ("He was sure a war with Serbia would drag in Russia.", True),                               # 40
        ("That man was Franz Ferdinand.", True),                                                     # 41
        ("So those two shots didn't just give them their reason.", True),                            # 42
        ("They removed the man most likely to stop them.", True),                                    # 43
        ("So next time somebody tells you World War One started with a wrong turn,", False),         # 44
        ("think of this map.", True),                                                                # 45
        ("It wasn't a wrong turn. It was the right turn.", True),                                    # 46
        ("The one nobody cancelled.", True),                                                         # 47
        ("Next time, a different map. The North Atlantic, 1912.", True),                             # 48
        ("The biggest ship in the world is in trouble,", False),                                     # 49
        ("and help is a lot closer than anyone on board will ever find out.", True),                 # 50
    ]
    AUDIO0, LENGTH = 659.80, 163.50          # Ausblick auf das naechste Video (ab 819,5 s) ist herausgeschnitten
    FADE_OUT = 1.6
    VOICE = [(660.22, 662.82), (663.14, 665.52), (666.24, 672.24), (672.24, 675.34), (675.96, 676.62), (677.22, 680.44), (680.98, 683.58), (684.34, 685.86), (686.80, 689.30), (690.08, 692.52), (692.88, 695.14), (695.84, 696.62), (697.92, 703.62), (704.30, 707.40), (707.92, 710.08), (710.82, 711.54), (712.64, 715.86), (716.80, 718.90), (719.80, 723.84), (724.30, 727.46), (728.18, 730.44), (731.10, 732.74), (733.48, 736.18), (736.84, 738.88), (739.44, 740.94), (741.52, 743.90), (744.32, 747.30), (747.90, 750.10), (751.06, 753.02), (754.82, 758.98), (760.48, 761.54), (762.18, 764.90), (765.48, 767.72), (768.30, 771.56), (772.28, 775.58), (776.30, 778.26), (778.98, 781.20), (781.92, 787.16), (787.54, 792.80), (792.80, 794.84), (795.22, 798.28), (798.90, 800.80), (801.46, 804.04), (804.30, 807.10), (807.86, 811.58), (812.04, 812.94), (813.56, 816.64), (817.12, 818.76), (819.52, 823.66), (824.32, 826.34), (826.76, 830.82)]

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        UK = UK_
        # Staat: (Lager, sichtbar ab, im Krieg ab, erst blass, beim Namen genannt ab)
        tA = C[19] + 0.5
        self.ST = {"AUSTRIA-HUNGARY": (CENTRAL, C[1] + 0.8, C[17] + 0.3, False, WT[2][8] - 0.2), "KINGDOM OF SERBIA": (NEUTRAL, C[1] + 0.8, C[17] + 0.6, False, WT[3][-1] - 0.2),
                   "RUSSIA": (ENTENTE, tA, C[21] + 0.3, True, WT[20][-1] - 0.2), "GERMANY": (CENTRAL, tA + 0.15, C[23] + 0.3, True, WT[22][-1] - 0.2),
                   "FRENCH REPUBLIC": (ENTENTE, tA + 0.3, C[25] + 0.3, True, WT[24][-1] - 0.2), "BELGIUM": (NEUTRAL, tA + 0.45, C[26] + 1.4, True, WT[26][-1] - 0.3),
                   UK: (ENTENTE, tA + 0.6, WT[28][2] - 0.1, True, WT[27][-1] - 0.2)}
        self.T_GUN = (C[3] + 0.2, C[3] + 1.6)                      # die Waffenlinie Belgrad -> Sarajevo
        self.T_REM = (C[4], C[5] - 0.2)
        self.T_VIENNA = C[5] + 0.3
        self.T_MEN = (C[6] + 0.1, C[8] - 0.2)                      # Tafel: die Maenner in Wien
        self.T_INV = (C[9] + 0.3, C[10] - 0.1)                     # der Ermittler reist nach Sarajevo
        self.T_NOPROOF = WT[10][2] - 0.1
        self.T_NOMATTER = C[11] + 0.1
        self.T_ULT = (WT[12][3] - 0.1, WT[12][3] + 1.2)            # Forderungen: Pfeil Wien -> Belgrad
        self.T_REPLY = (C[14] + 0.2, C[14] + 1.3)                  # Serbiens Antwort
        self.T_NOTENOUGH = C[15] + 0.1
        self.T_WAR = C[17] + 0.3
        self.T_ALONE = (C[18] + 0.2, C[19] - 0.1)
        self.T_RU, self.T_DE_RU, self.T_DE_FR = C[21] + 0.3, C[23] + 0.3, C[25] + 0.3
        self.T_BE = WT[26][5] - 0.2
        self.T_37 = C[29]
        self.T_PRISON = WT[33][4] - 0.3                            # "up here"
        self.T_CITY = (C[44] + 0.6, C[45] + 0.7)                   # zurueck an die Ecke
        self.T_NEXT = 1e9                                          # Ausblick: entfaellt (Stand 6.12.2026)
        self.DAYS = [(C[11] + 0.9, "28 JUNE", "the shots in Sarajevo", 0), (C[12], "23 JULY", "Vienna's demands to Serbia · 48 hours", 25),
                     (C[16], "28 JULY", "Austria-Hungary declares war on Serbia" if False else "one month after the shots", 30), (C[21], "30 JULY", "Russia mobilises", 32),
                     (C[23], "1 AUGUST", "Germany declares war on Russia", 34), (C[25], "3 AUGUST", "Germany declares war on France", 36),
                     (self.T_BE, "4 AUGUST", "German troops enter Belgium", 37), (WT[28][2] - 0.1, "4 AUGUST", "Britain declares war on Germany", 37)]
        bx, by = BK
        ex, ey = EU
        ex, ey = EU
        self.CAM = [(0.0, 2462, 506, 620), (C[0] + 0.2, 2462, 506, 620), (C[1] + 1.9, ex, ey, EU_W * 1.05), (C[2] + 0.4, ex, ey, EU_W),
                    (C[2] + 2.4, bx, by, BK_W), (C[18] + 0.4, bx, by, BK_W * 0.93), (C[19] + 1.4, ex, ey, EU_W * 1.04), (self.T_PRISON - 0.2, ex, ey, EU_W * 0.95),
                    (self.T_PRISON + 1.5, TH[0] + 1.0e5, TH[1] - 1.6e5, 3.0e6), (C[36] - 0.4, TH[0] + 1.0e5, TH[1] - 1.6e5, 2.94e6),
                    (C[36] + 1.2, ex, ey, EU_W * 1.03), (self.T_CITY[0], ex, ey, EU_W * 0.95), (self.T_CITY[1], 2440, 502, 700),
                    (C[46] + 1.2, 2405, 495, 380), (self.DUR, 2400, 494, 350)]

    def camera(self, t):
        return cam_path(self.CAM, t)

    def far(self, t):
        return smooth(math.log(2e5), math.log(1.5e6), math.log(self.camera(t)[2]))

    def glow(self, t):
        return 1.0 if self.camera(t)[2] > 560 else 0.5

    def crowd(self, t):
        return 0.6

    def clock(self, t):
        return "", "11:30", 0.0

    def credit(self, t):
        nx = 1 - smooth(self.T_NEXT, self.T_NEXT + 0.8, t)
        if self.camera(t)[2] > 3400:
            return "Borders of 1914: CShapes 2.0 via historical-world-geojson (CC BY 4.0) · Coastlines: GSHHG", self.far(t)
        return "Map data © OpenStreetMap contributors", nx

    def dim(self, t):
        C = self.C
        return 1 - 0.5 * window(t, C[30] - 0.2, C[44], 0.6)

    def regions(self, t):
        fa = self.far(t)
        if fa < 0.01:
            return []
        out = []
        for name, (team, t_in, t_war, pale, t_name) in self.ST.items():
            a = smooth(t_in, t_in + 0.4, t)
            if a <= 0:
                continue
            war = smooth(t_war, t_war + 0.3, t)
            named = smooth(t_name, t_name + 0.3, t)
            fl = named * (1 - smooth(t_name + 0.4, t_name + 1.3, t)) + war * (1 - smooth(t_war + 0.3, t_war + 1.3, t))
            if name == "RUSSIA":                                 # "would drag in Russia"
                fl += window(t, self.WORDT[40][-1] - 0.3, self.WORDT[40][-1] + 1.0, 0.25)
            side = ENTENTE if team == NEUTRAL and war > 0.5 else team
            colr = mix(mix(side, HOT[team], 0.45 * war), FLASH, 0.55 * min(1.0, fl))
            al = (0.4 + 0.5 * named) if pale else 0.9
            out.append((name, colr, a * al * self.dim(t) * fa))
        return out

    def borders(self, t):
        return self.far(t)

    # ---------------------------------------------------------------- Bild
    def arrow(self, f, a, b, t0, dur, colr, fa, width=4.0, dash=None):
        u = smooth(t0, t0 + dur, f.t)
        if u <= 0:
            return
        A, B = lonlat(*a), lonlat(*b)
        f.line([A, B], INK, width + 4, 0.8 * fa, until=u)
        f.line([A, B], colr, width, fa, until=u, arrow=True, dash=dash)

    def draw(self, f):
        t, w, C = f.t, f.world, self.C
        fa = self.far(t)
        city = 1 - smooth(math.log(6000), math.log(40000), math.log(f.cw))
        if fa > 0.01:
            dm = self.dim(t)
            ev = fa * (1 - smooth(C[30] - 0.6, C[30], t))
            if ev > 0.01:
                # die Waffenlinie aus Kapitel 2: Belgrad -> Sarajevo
                ga = ev * (1 - 0.65 * smooth(C[8] - 0.3, C[8] + 0.3, t)) * (1 - smooth(C[19], C[19] + 1.0, t))
                u = smooth(*self.T_GUN, t)
                if u > 0 and ga > 0.01:
                    rem = window(t, *self.T_REM, 0.3)
                    pw = 1 + 0.7 * rem * (0.5 + 0.5 * math.sin((t - self.T_REM[0]) * 7.0))
                    BG = lonlat(*CITY["BELGRADE"])
                    f.line([BG, SARAJEVO], INK, 8.0 * pw, 0.8 * ga, until=u)
                    f.line([BG, SARAJEVO], RED, 4.0 * pw, ga, until=u, arrow=True)
                # Freunde: Linien zwischen den Hauptstaedten, sobald der Partner genannt ist
                for a_, b_, t0, colr in (("BELGRADE", "ST PETERSBURG", self.ST["RUSSIA"][4], HOT[ENTENTE]), ("VIENNA", "BERLIN", self.ST["GERMANY"][4], HOT[CENTRAL]),
                                         ("ST PETERSBURG", "PARIS", self.ST["FRENCH REPUBLIC"][4], HOT[ENTENTE]), ("BRUSSELS", "LONDON", self.ST[UK_][4], HOT[ENTENTE])):
                    la = ev * smooth(t0, t0 + 0.6, t)
                    if la > 0.01:
                        f.line([lonlat(*CITY[a_]), lonlat(*CITY[b_])], INK, 7.0, 0.6 * la, until=smooth(t0, t0 + 0.8, t))
                        f.line([lonlat(*CITY[a_]), lonlat(*CITY[b_])], colr, 3.0, 0.85 * la, dash=(8, 8), until=smooth(t0, t0 + 0.8, t))
                war = smooth(self.T_WAR, self.T_WAR + 0.3, t)
                self.arrow(f, CITY["VIENNA"], CITY["BELGRADE"], self.T_ULT[0], 1.2, mix((240, 240, 240), RED, war), ev, 4.0 + 2 * war, None if war > 0.5 else (10, 8))
                ra = ev * (1 - smooth(self.T_WAR - 0.4, self.T_WAR, t))
                if ra > 0.01:                                    # Serbiens Antwort: fast alles angenommen, dann "not enough"
                    no = smooth(self.T_NOTENOUGH, self.T_NOTENOUGH + 0.3, t)
                    self.arrow(f, (20.1, 45.25), (16.9, 48.45), self.T_REPLY[0], 1.1, mix((130, 226, 170), RED, no), ra, 4.0, (10, 8))
                self.arrow(f, (27.5, 53.0), (22.6, 50.2), self.T_RU, 0.8, HOT[ENTENTE], ev, 5.0, (10, 8))          # Russland macht mobil
                self.arrow(f, CITY["BERLIN"], (21.5, 52.6), self.T_DE_RU, 0.7, RED, ev, 6.0)
                self.arrow(f, (9.0, 50.6), (4.4, 49.0), self.T_DE_FR, 0.6, RED, ev, 6.0)
                self.arrow(f, (6.6, 50.9), (4.3, 50.75), self.T_BE, 0.6, RED, ev, 6.0)
            f.flush_lines()
            iu = (t - self.T_INV[0]) / (self.T_INV[1] - self.T_INV[0])
            if 0 <= iu <= 1.6 and t < C[11] + 0.5:               # der Ermittler: ein Punkt reist von Wien nach Sarajevo
                k = smoother(min(1.0, iu))
                vx, vy = f.scr(*lonlat(*CITY["VIENNA"]))
                sx, sy = f.scr(*SARAJEVO)
                ia = fa * window(t, self.T_INV[0], C[11] + 0.5, 0.3)
                x, y = vx + (sx - vx) * k, vy + (sy - vy) * k - 16 * k
                f.disc(x, y, 11, INK, 255 * ia)
                f.disc(x, y, 8, (236, 240, 248), 255 * ia)
            for name, (lo, la_) in CITY.items():
                if name in ("ST PETERSBURG",):
                    continue
                t0 = {"VIENNA": self.T_VIENNA - 0.6, "BELGRADE": C[3] + 0.1, "BERLIN": self.ST["GERMANY"][4], "PARIS": self.ST["FRENCH REPUBLIC"][4], "LONDON": self.ST[UK_][4],
                      "BRUSSELS": self.ST[UK_][4]}[name]
                a = fa * smooth(t0, t0 + 0.3, t) * (1 - smooth(C[30] - 0.6, C[30], t))
                x, y = f.scr(*lonlat(lo, la_))
                f.disc(x, y, 7.5, INK, 255 * a)
                f.disc(x, y, 5, (236, 240, 248), 255 * a)
                if name == "VIENNA":
                    for t1 in (self.T_VIENNA, self.T_MEN[0] + 0.2):
                        age = t - t1
                        if 0 <= age < 1.4:
                            f.ring(x, y, 12 + 50 * age / 1.4, 2.6, (255, 255, 255), 230 * a * (1 - age / 1.4))
            # Sarajevo
            x, y = f.scr(*SARAJEVO)
            f.glow(x, y, 44, WARM, 150 * fa)
            f.disc(x, y, 8.5, INK, 255 * fa)
            f.disc(x, y, 6, WARM, 255 * fa)
            for t0 in (C[2] + 0.3, C[2] + 1.2, self.T_37 + 1.6):
                age = t - t0
                big = t0 > self.T_37
                if 0 <= age < (2.4 if big else 1.6):
                    k = age / (2.4 if big else 1.6)
                    f.ring(x, y, 14 + (1500 if big else 70) * k, 3.0, WARM, 230 * fa * (1 - k))
            # Theresienstadt
            pa = fa * smooth(self.T_PRISON, self.T_PRISON + 0.3, t) * (1 - smooth(C[36] - 0.4, C[36] + 0.4, t))
            if pa > 0.01:
                x, y = f.scr(*TH)
                age = t - self.T_PRISON
                if 0 <= age < 1.8:
                    ph = (age / 0.9) % 1.0
                    f.ring(x, y, 14 + 50 * ph, 2.6, (255, 255, 255), 230 * pa * (1 - ph))
                k = 9
                f.patch(x, y, k + 6, lambda d, px, py, q: (d.rectangle([px - (k + 3) * q, py - (k + 3) * q, px + (k + 3) * q, py + (k + 3) * q], fill=INK + (int(255 * pa),)),
                                                         d.rectangle([px - k * q, py - k * q, px + k * q, py + k * q], fill=AMBER + (int(255 * pa),))))
        if city < 0.01:
            return
        # Schluss an der Ecke: die angekuendigte Route
        f.z = z = min(f.z, 1.3)
        rb = [(x, w.quay_y(x) + 2.6 / MY) for x in list(range(QUAY_EAST - 30, 2400, -15)) + [2394]] + TURN[1:-1]
        f.line(rb, INK, 10.0, 0.9 * city)
        u = smooth(self.WORDT[46][5] - 0.2, self.WORDT[46][5] + 1.6, t)
        f.line(rb, PLAN, 5.0, city * (1 - u), dash=(12, 10))
        if u > 0:                                               # "the right turn": die ganze Linie wird fest, von Anfang bis zur Pfeilspitze
            f.line(rb, PLAN, 7.5, city * min(1.0, u * 3), until=0.3 + 0.7 * u, arrow=True)
        f.flush_lines()
        t0 = C[47] + 0.2                                          # Schlusseffekt: Laternen gehen entlang der Uferstrasse an
        if t > t0:
            for lx in range(1960, 2860, 34):
                on = smooth(0.0, 0.5, t - t0 - abs(lx - 2386) / 260.0) * city
                if on > 0.01:
                    for off in (-11.5, 11.5):
                        x, y = f.quay(lx + (8 if off > 0 else 0), off / MY)
                        f.glow(x, y, 26 * z, (255, 226, 170), 190 * on)
                        f.disc(x, y, 2.6 * z, (255, 244, 220), 255 * on)
        x, y = f.scr(2386.5, 486.5)
        for t0 in (self.WORDT[46][5] + 0.4, C[47] + 0.3):
            age = t - t0
            if 0 <= age < 1.5:
                f.ring(x, y, 30 + 150 * age / 1.5, 3.0, PLAN, 230 * city * (1 - age / 1.5))
        f.man(4, *f.scr(PRINCIP_SHOT[0] - 1.5, PRINCIP_SHOT[1] + 2.5), alpha=city)
        f.car(ARCHDUKE, *f.scr(CAR_HALT[0] + 2, CAR_HALT[1] - 0.5), city)

    def voices(self, f, a, t, t0, against, named, gone, sub, big=False):
        """Tafel: die Maenner in Wien, die den Krieg wollen (rote Punkte), und einer dagegen. Vereinfacht, keine Zaehlung."""
        if a <= 0.01:
            return
        bx, by = (470, 500) if big else (120, 560)
        bw, bh = 520, 230
        lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        A = lambda v=255: int(v * a)
        d.rounded_rectangle([bx * 2, by * 2, (bx + bw) * 2, (by + bh) * 2], radius=20, fill=(10, 15, 25, A(232)), outline=(52, 66, 90, A()), width=4)
        for k_ in range(6):
            cx, cy = (bx + 50 + k_ * 42) * 2, (by + 84) * 2
            pop = smooth(t0 + 0.08 * k_, t0 + 0.08 * k_ + 0.3, t)
            r = 15 * 2 * pop * (1 + 0.10 * math.sin(t * 5 + k_))
            d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=INK + (A(),))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED + (A(),))
        if against > 0.01:
            cx, cy = (bx + 420) * 2, (by + 84) * 2
            r = 24 * 2 * against
            al = A(255 * (1 - 0.75 * gone))
            d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=INK + (al,))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(236, 240, 248, al))
            if gone > 0.01:
                q = r + 10
                for sg in (1, -1):
                    d.line([cx - q * gone, cy - sg * q * gone, cx + q * gone, cy + sg * q * gone], fill=RED + (A(),), width=10)
        f.img.alpha_composite(lay.reduce(2))
        f18 = font("Inter-Bold.otf", 19)
        f.text("Stimmen#a", (bx + 155, by + 26), "VIENNA · FOR WAR WITH SERBIA", f18, RED, a, 2, "m", shadow=False, check=False)
        if against > 0.01:
            f.text("Stimmen#b", (bx + 420, by + 26), "AGAINST", f18, TEXT, a * against, 2, "m", shadow=False, check=False)
        if named:
            f.text("Stimmen#c", (bx + 420, by + 124), "Franz Ferdinand", font("Inter-SemiBold.otf", 19), TEXT_WARM, a, 0.5, "m", shadow=False, check=False)
        f.text("Stimmen#e", (bx + bw / 2, by + 158), sub, font("Inter-SemiBold.otf", 22), TEXT, a, 0.5, "m", shadow=False, check=False)
        f.text("Stimmen#d", (bx + bw / 2, by + 196), "Simplified · not a count of real people", font("Inter-Medium.otf", 16), TEXT_DIM, a, 0.5, "m", shadow=False, check=False)

    def geo_label(self, f, name, lo, la, text, size, colr, a, sp=4, bold=True, anchor="m"):
        x, y = f.scr(*lonlat(lo, la))
        label(f, name, x, y, text, "Inter-Bold.otf" if bold else "Inter-SemiBold.otf", size, colr, a, sp, anchor, check=False)

    def draw_top(self, f):
        t, C, E, WT, w = f.t, self.C, self.E, self.WORDT, f.world
        fb, fm, fs = font("InterDisplay-Bold.otf", 50), font("Inter-Medium.otf", 25), font("Inter-Bold.otf", 23)
        fq, fxl = font("Inter-SemiBold.otf", 30), font("InterDisplay-Bold.otf", 72)
        fa = self.far(t)
        city = 1 - smooth(math.log(6000), math.log(40000), math.log(f.cw))
        wideeu = fa * (1.0 if f.cw > 3.6e6 else 0.0)
        CX, TOP = 340, 640                                      # Tafeln ueber dem Golf von Biskaya
        if fa > 0.01:
            UK = UK_
            dm = 0.45 + 0.55 * (self.dim(t) * 2 - 1)
            x, y = f.scr(*SARAJEVO)
            label(f, "Sarajevo", x - 16, y + 4, "SARAJEVO", "Inter-Bold.otf", 22, TEXT_WARM, fa * (1.0 if y < 880 else 0.0), 4, "r", check=False)
            for name, lo, la, text in (("GERMANY", 10.3, 51.3, "GERMANY"), ("AUSTRIA-HUNGARY", 17.6, 47.3, "AUSTRIA-HUNGARY"), ("FRENCH REPUBLIC", 3.4, 46.7, "FRANCE"),
                                       ("RUSSIA", 31.5, 54.5, "RUSSIA"), (UK, -1.6, 53.0, "BRITAIN"), ("KINGDOM OF SERBIA", 21.1, 43.9, "SERBIA"), ("BELGIUM", 4.6, 50.6, "BELGIUM")):
                team, t_in, t_war, pale, t_name = self.ST[name]
                a = fa * smooth(t_name, t_name + 0.4, t) * dm
                small = name in ("KINGDOM OF SERBIA", "BELGIUM")
                self.geo_label(f, "Land " + text, lo, la, text, (17 if small else 26) if f.cw > 3.6e6 else 28, (238, 240, 246), a, 2 if small else 5)
            reg = fa * (1.0 if t < C[19] + 0.4 else 0.0) * smooth(C[2] + 1.6, C[2] + 2.2, t)       # nahe Ansicht: Wien, Belgrad, Sarajevo
            ca = fa * (1 - smooth(C[30] - 0.6, C[30], t))
            for name, t0, dx, dy, anc in (("VIENNA", self.T_VIENNA - 0.6, -14, -4, "r"), ("BELGRADE", C[3] + 0.1, 14, -18, "l")):
                x, y = f.scr(*lonlat(*CITY[name]))
                label(f, "Stadt " + name, x + dx, y + dy, name, "Inter-SemiBold.otf", 22 if f.cw < 3.6e6 else 17, TEXT, ca * smooth(t0, t0 + 0.3, t), 2, anc, check=False)
            # Tafeln der nahen Ansicht
            if reg > 0.01 and t < self.DAYS[0][0] + 0.3:
                if t < C[4]:
                    l2 = "with weapons from Serbia" if t >= C[3] + 0.2 else " " * 30
                    lines, a = [("THE HEIR IS DEAD", fb, TEXT_WARM, 2), ("shot by Bosnian Serbs", fm, TEXT, 0.5), (l2, fm, RED, 0.5)], window(t, C[2] + 1.8, C[4], 0.3)
                elif t < C[5]:
                    lines, a = [("REMEMBER THE LINE?", fb, RED, 2), ("Belgrade → Sarajevo", fm, TEXT, 0.5)], window(t, C[4], C[5], 0.3)
                elif t < self.T_MEN[0]:
                    lines, a = [("VIENNA", fb, TEXT_WARM, 2), ("that's all they need", fm, TEXT, 0.5)], window(t, C[5] + 0.3, self.T_MEN[0], 0.3)
                elif t < C[8]:
                    lines, a = [], 0.0
                elif t < C[10]:
                    l2 = "Vienna sends its own investigator" if t >= C[9] + 0.2 else " " * 36
                    lines, a = [("DID SERBIA'S GOVERNMENT", fs, TEXT_WARM, 3), ("ORDER THE KILLING?", fs, TEXT_WARM, 3), (l2, fm, TEXT, 0.5)], window(t, C[8] + 0.2, C[10], 0.3)
                else:
                    nm = smooth(self.T_NOMATTER, self.T_NOMATTER + 0.3, t)
                    l2 = "it doesn't matter" if nm > 0.5 else "the investigator's answer"
                    lines, a = [("NO PROOF", fb, mix((130, 226, 170), (120, 128, 146), nm), 2), (l2, fm, mix(TEXT, RED, nm), 0.5)], window(t, self.T_NOPROOF, self.DAYS[0][0] - 0.3, 0.25)
                if lines:
                    card(f, "Tafel Nah", CX, TOP, lines, reg * a)
                self.voices(f, reg * window(t, *self.T_MEN, 0.3), t, C[6], 0.0, False, 0.0, "wanted to crush Serbia for years" if t < C[7] else "now they've got their reason")
            if reg > 0.01:
                x, y = f.scr(*lonlat(18.2, 44.9))
                label(f, "Linie", x + 150, y + 62, "THE LINE FROM BELGRADE", "Inter-Bold.otf", 20, RED, reg * window(t, C[4] + 0.2, C[8] - 0.3, 0.3), 3, "l", check=False)
                iu = (t - self.T_INV[0]) / (self.T_INV[1] - self.T_INV[0])
                if 0 <= iu and t < C[11] + 0.5:
                    k = smoother(min(1.0, iu))
                    vx, vy = f.scr(*lonlat(*CITY["VIENNA"]))
                    sx, sy = f.scr(*SARAJEVO)
                    label(f, "Ermittler", vx + (sx - vx) * k - 20, vy + (sy - vy) * k - 16 * k - 4, "INVESTIGATOR", "Inter-Bold.otf", 18, TEXT, reg * window(t, self.T_INV[0], C[11] + 0.5, 0.3), 2, "r", check=False)
                x, y = f.scr(*lonlat(18.4, 46.6))
                a = reg * window(t, self.T_ULT[0] + 0.6, C[18], 0.3)
                hrs = int(round(48 * (1 - smooth(self.T_ULT[0] + 1.2, self.T_NOTENOUGH, t))))
                if t < C[13]:
                    txt, colr = "A LIST OF DEMANDS · %02d HOURS LEFT" % hrs, TEXT
                elif t < C[14]:
                    txt, colr = "WRITTEN TO BE REFUSED · %02d HOURS LEFT" % hrs, TEXT_WARM
                elif t < self.T_NOTENOUGH:
                    txt, colr = "SERBIA ACCEPTS ALMOST EVERYTHING", (130, 226, 170)
                elif t < self.T_WAR:
                    txt, colr = "NOT ENOUGH", RED
                else:
                    txt, colr = "WAR", RED
                label(f, "Ultimatum", x + 40, y - 10, txt, "Inter-Bold.otf", 24, colr, a, 3, "l", check=False)
                a = reg * window(t, *self.T_ALONE, 0.3)
                card(f, "Tafel Allein", 960, 190, [("THAT COULD HAVE BEEN IT", fb, TEXT_WARM, 2), ("one big country against one small one" if t >= self.WORDT[18][6] - 0.2 else " " * 40, fm, TEXT, 0.5)], a)
            a = wideeu * window(t, C[19] + 1.2, C[20], 0.3)
            card(f, "Tafel Niemand", CX, TOP - 240, [("NOBODY HERE", fb, TEXT_WARM, 2), ("IS ON THEIR OWN", fb, TEXT_WARM, 2)], a)
            fr_ = [(self.ST["RUSSIA"][4], 30.0, 56.2, "SERBIA'S BIG FRIEND"), (self.ST["GERMANY"][4], 10.3, 52.6, "AUSTRIA-HUNGARY'S BIG FRIEND"),
                   (self.ST["FRENCH REPUBLIC"][4], 3.4, 45.6, "RUSSIA'S PARTNER"), (self.ST[UK_][4], -1.6, 54.3, "BELGIUM'S PROTECTOR")]
            for j, (t0, lo, la, txt) in enumerate(fr_):
                self.geo_label(f, "Freund %d" % j, lo, la, txt, 17, FLASH, wideeu * window(t, t0 + 0.2, t0 + 4.5, 0.3), 2)
            a = fa * window(t, self.DAYS[0][0] + 0.05, self.T_37 - 0.1, 0.3)
            if a > 0.01:
                i = max(j for j, d in enumerate(self.DAYS) if t >= d[0])
                cur = self.DAYS[i]
                day = cur[3]
                if i + 1 < len(self.DAYS):                      # die Tage laufen bis zum naechsten Ereignis weiter
                    nx_ = self.DAYS[i + 1]
                    day = cur[3] + (nx_[3] - cur[3]) * smooth(max(cur[0] + 0.6, nx_[0] - 2.4), nx_[0], t) * 0.999
                sub = cur[2]
                if i == 2 and t >= C[17]:
                    sub = "Austria-Hungary declares war on Serbia"
                box = card(f, "Tafel Tag", CX, TOP - 40, [("1914", fs, TEXT_DIM, 4), (cur[1], fxl, TEXT_WARM, 2), (sub, fm, TEXT, 0.5),
                                                         ("DAY %d" % int(day), fb, TEXT, 2), (" " * 46, fm, TEXT, 0)], a)
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                x0, x1, y = box[0] + 24, box[2] - 24, box[3] - 26
                d.line([x0, y, x1, y], fill=(52, 66, 90, int(255 * a)), width=6)
                d.line([x0, y, x0 + (x1 - x0) * day / 37.0, y], fill=TEXT_WARM + (int(255 * a),), width=6)
                for dd in (0, 25, 30, 32, 34, 36, 37):
                    if dd <= day:
                        xx = x0 + (x1 - x0) * dd / 37.0
                        d.ellipse([xx - 6, y - 6, xx + 6, y + 6], fill=TEXT_WARM + (int(255 * a),))
                f.img.alpha_composite(lay)
            a = wideeu * window(t, self.T_RU + 0.3, C[30] - 0.6, 0.3)
            self.geo_label(f, "Mobil", 31.5, 53.0, "MOBILISES", 18, HOT[ENTENTE], a * (1 - smooth(C[23], C[23] + 0.4, t)), 3)
            a = wideeu * window(t, self.T_37 + 0.1, C[30] - 0.4, 0.35)
            if a > 0.01:
                card(f, "Tafel 37", 960, 330, [("37 DAYS", font("InterDisplay-Bold.otf", 110), TEXT_WARM, 3),
                                              ("28 June – 4 August 1914" if t < WT[29][2] else "from one street corner to the whole map", fq, TEXT, 0.5)], a, pad=(36, 22))
            # Princip
            a = fa * window(t, C[30] + 0.1, C[36] - 0.3, 0.35)
            if a > 0.01:
                pw, ph = 220, 275
                pic = picture("bilder/portraet-5-princip.png", (pw, ph)).convert("RGBA")
                fr = Image.new("RGBA", (pw + 8, ph + 8), (8, 12, 20, 255))
                fr.paste(pic, (4, 4))
                ImageDraw.Draw(fr).rectangle([0, 0, pw + 7, ph + 7], outline=AMBER + (255,), width=2)
                fr.putalpha(fr.getchannel("A").point(lambda v: int(v * a)))
                f.img.alpha_composite(fr, (100, 560))
                if t < C[31]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("does not hang", fq, TEXT, 0.5), (" " * 40, fm, TEXT, 0.5)]
                elif t < C[33]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("27 days short of 20", fq, TEXT, 0.5), ("too young for the death penalty" if t >= C[32] else " " * 40, fm, TEXT, 0.5)]
                elif t < C[34]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("20 YEARS", fb, TEXT_WARM, 2), ("in a fortress prison", fm, TEXT, 0.5)]
                else:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("dies of tuberculosis · April 1918", fq, TEXT, 0.5),
                             ("about six months before the war ends" if t >= C[35] else " " * 40, fm, TEXT, 0.5)]
                card(f, "Tafel Princip", 580, 600, lines, a)
            pa = fa * smooth(self.T_PRISON + 0.3, self.T_PRISON + 0.7, t) * (1 - smooth(C[36] - 0.4, C[36], t))
            if pa > 0.01:
                x, y = f.scr(*TH)
                label(f, "Festung", x + 22, y - 12, "THERESIENSTADT", "Inter-Bold.otf", 22, AMBER, pa, 3, "l", check=False)
                label(f, "Festung 2", x + 22, y + 14, "fortress prison, Bohemia", "Inter-Medium.otf", 18, TEXT, pa, 0.5, "l", check=False)
            # Gegenfrage
            a = wideeu * window(t, C[36] + 0.3, C[38] - 0.2, 0.3)
            if a > 0.01:
                if t < C[37]:
                    lines = [("WOULD THE WAR HAVE", fb, TEXT_WARM, 2), ("HAPPENED ANYWAY?", fb, TEXT_WARM, 2)]
                else:
                    lines = [("“A POWDER KEG”", fb, TEXT_WARM, 2), ("any spark would have done it" if t >= WT[37][9] - 0.2 else " " * 30, fm, TEXT, 0.5)]
                card(f, "Tafel Frage", CX, TOP, lines, a)
            a = wideeu * window(t, C[38] + 0.6, C[44] - 0.2, 0.35)
            if a > 0.01:                                        # die Maenner in Wien, und der eine, der Nein sagte
                sub = ("wanted to crush Serbia for years" if t < C[39] else "one man kept telling them no" if t < C[40]
                       else "“a war with Serbia would drag in Russia”" if t < C[41] else "that man was Franz Ferdinand" if t < C[42]
                       else "the two shots gave them their reason" if t < C[43] else "and removed the man most likely to stop them")
                self.voices(f, a, t, C[38] + 0.6, smooth(C[39] + 0.2, C[39] + 0.6, t), t >= WT[41][3] - 0.2, smooth(WT[43][1] - 0.1, WT[43][1] + 0.5, t), sub, big=True)
            a = wideeu * window(t, WT[41][3] - 0.2, C[44] - 0.2, 0.35)
            if a > 0.01:
                pw, ph = 232, 290
                pic = picture("bilder/portraet-franz-ferdinand.png", (pw, ph)).convert("RGBA")
                fr = Image.new("RGBA", (pw + 8, ph + 8), (8, 12, 20, 255))
                fr.paste(pic, (4, 4))
                ImageDraw.Draw(fr).rectangle([0, 0, pw + 7, ph + 7], outline=(52, 66, 90, 255), width=2)
                fr.putalpha(fr.getchannel("A").point(lambda v: int(v * a)))
                f.img.alpha_composite(fr, (200, 440))
                f.text("Paar Hinweis", (200 + 120, 440 + 312), "AI illustration · not a photograph", font("Inter-Medium.otf", 15), TEXT_DIM, a, 0.5, "m", shadow=True, check=False)
        if city > 0.01:
            nx = 1 - smooth(self.T_NEXT, self.T_NEXT + 0.8, t)
            a = city * nx * smooth(C[46] + 0.2, C[46] + 0.5, t)
            if a > 0.01:
                if t < WT[46][5] - 0.2:
                    lines = [("NOT A WRONG TURN", fb, TEXT_WARM, 2), (" " * 30, fm, TEXT, 0.5)]
                elif t < C[47]:
                    lines = [("THE RIGHT TURN", fb, PLAN, 2), (" " * 30, fm, TEXT, 0.5)]
                else:
                    lines = [("THE RIGHT TURN", fb, PLAN, 2), ("the one nobody cancelled", fq, TEXT, 0.5)]
                card(f, "Tafel Schluss", 350, 250, lines, a)
        # Ausblick: eine andere Karte
        nx = smooth(self.T_NEXT, self.T_NEXT + 0.8, t)
        if nx > 0.01:
            lay = Image.new("RGBA", (W, H), SEA_NIGHT + (int(255 * nx),))
            d = ImageDraw.Draw(lay)
            for i in range(1, 12):                               # Gradnetz, nur Andeutung
                d.line([i * 170 - 60, 0, i * 170 - 120, H], fill=(22, 36, 58, int(255 * nx)), width=1)
            for j in range(1, 7):
                d.line([0, j * 165 - 30, W, j * 165 - 70], fill=(22, 36, 58, int(255 * nx)), width=1)
            f.img.alpha_composite(lay)
            a = nx * smooth(C[48] + 0.1, C[48] + 0.5, t)
            label(f, "Ausblick 1", 960, 250, "NEXT TIME", "Inter-Bold.otf", 24, TEXT_DIM, a, 8, check=False)
            a = nx * smooth(WT[48][5] - 0.2, WT[48][5] + 0.3, t)
            label(f, "Ausblick 2", 960, 318, "THE NORTH ATLANTIC · 1912", "InterDisplay-Bold.otf", 62, TEXT_WARM, a, 4, check=False)
            sa = nx * smooth(C[49] + 0.4, C[49] + 0.9, t)
            if sa > 0.01:                                       # das Schiff
                sx, sy = 880 + 4.0 * (t - C[49]), 610 - 1.2 * (t - C[49])
                for k0 in range(3):
                    age = (t - C[49] - 0.6 - 0.9 * k0) % 2.7
                    if t - C[49] - 0.6 - 0.9 * k0 >= 0:
                        f.ring(sx, sy, 16 + 60 * age / 2.7 * 2, 2.4, (255, 255, 255), 200 * sa * max(0.0, 1 - age / 1.35))
                f.glow(sx, sy, 40, (236, 240, 248), 120 * sa)
                f.disc(sx, sy, 11, INK, 255 * sa)
                f.disc(sx, sy, 8, (236, 240, 248), 255 * sa)
            ha = nx * smooth(WT[50][5] - 0.3, WT[50][5] + 0.8, t)
            if ha > 0.01:                                       # ... und ein zweiter Punkt, nicht weit weg
                hx, hy = 1120, 520
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                n = 9
                for i in range(n):
                    sx, sy = 880 + 4.0 * (t - C[49]), 610 - 1.2 * (t - C[49])
                    x0, y0 = sx + (hx - sx) * (i + 0.15) / n, sy + (hy - sy) * (i + 0.15) / n
                    x1, y1 = sx + (hx - sx) * (i + 0.6) / n, sy + (hy - sy) * (i + 0.6) / n
                    if 0 < i < n - 1:
                        d.line([x0, y0, x1, y1], fill=TEXT_DIM + (int(220 * ha),), width=3)
                f.img.alpha_composite(lay)
                f.disc(hx, hy, 9, INK, 255 * ha)
                f.disc(hx, hy, 6, AMBER, 255 * ha)


if __name__ == "__main__":
    main(ThirtySevenDays())
