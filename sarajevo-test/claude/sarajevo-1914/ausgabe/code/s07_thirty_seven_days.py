#!/usr/bin/env python3
"""Kapitel 7 (Aufnahme F5 komplett, 582,6 s bis zum Ende): Europa in zwei Buendnissen, 37 Tage, Princips Haft,
die Gegenfrage, Schluss an der Ecke, Ausblick auf das naechste Video. Aufruf siehe sarajevo.py."""
from sarajevo import *
from modell import picture
from s05_five_feet import PLAN, RED, TURN

EU = lonlat(11.0, 49.5)
EU_W = 5.4e6
TH = lonlat(14.15, 50.51)                    # Theresienstadt (Terezin)
SARAJEVO = (2300, 457)
CITY = {"VIENNA": (16.37, 48.21), "BELGRADE": (20.46, 44.82), "BERLIN": (13.40, 52.52), "PARIS": (2.35, 48.86), "LONDON": (-0.13, 51.51),
        "ST PETERSBURG": (28.5, 57.3)}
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
    WORDS = "woerter-f5-komplett-gekuerzt.json"
    SCRIPT = [
        ("Now let's pull back. Way back.", True),                                                    # 0
        ("From this corner to the whole of Europe.", True),                                          # 1
        ("Here's why one corner in Sarajevo matters.", True),                                        # 2
        ("Europe split into two teams.", True),                                                      # 3
        ("Germany and Austria-Hungary, here.", True),                                                # 4
        ("And over here, France and Russia, with Britain leaning their way.", True),                 # 5
        ("And everybody's promised to back up their partner.", True),                                # 6
        ("So watch what happens.", True),                                                            # 7
        ("July 23rd. Vienna, determined to punish Serbia,", False),                                  # 8
        ("sends Belgrade an ultimatum. Forty-eight hours.", True),                                   # 9
        ("July 28th. One month to the day after the shots.", True),                                  # 10
        ("Austria-Hungary declares war on Serbia.", True),                                           # 11
        ("Russia mobilizes to back Serbia.", True),                                                  # 12
        ("Germany declares war on Russia. Then on France.", True),                                   # 13
        ("German troops march into Belgium.", True),                                                 # 14
        ("And on August 4th, Britain's in.", True),                                                  # 15
        ("Thirty-seven days. From one street corner to the whole map.", True),                       # 16
        ("Princip doesn't hang.", True),                                                             # 17
        ("He's twenty-seven days short of his twentieth birthday,", False),                          # 18
        ("and that makes him too young for the death penalty.", True),                               # 19
        ("He gets twenty years, up here, in a fortress prison.", True),                              # 20
        ("He dies there of tuberculosis in April 1918,", False),                                     # 21
        ("about six months before the war ends.", True),                                             # 22
        ("Now, would the war have happened anyway?", True),                                          # 23
        ("Plenty of people say yes. Europe was a powder keg\nand any spark would have done it.", True),   # 24
        ("Maybe. But Europe had already been through crisis after crisis\nwithout blowing up.", True),    # 25
        ("And the man in that car was one of the loudest voices in Vienna\nagainst a war with Serbia.", True),  # 26
        ("So those two shots didn't just give the war party their excuse.", True),                   # 27
        ("They took out one of the people most likely to say no.", True),                            # 28
        ("So next time somebody tells you World War One started with a wrong turn,", False),         # 29
        ("think of this map.", True),                                                                # 30
        ("It wasn't a wrong turn. It was the right turn.", True),                                    # 31
        ("The one nobody cancelled.", True),                                                         # 32
        ("Next time, a different map. The North Atlantic, 1912.", True),                             # 33
        ("The biggest ship in the world is in trouble,", False),                                     # 34
        ("and help is a lot closer than anyone on board will ever find out.", True),                 # 35
    ]
    AUDIO0, LENGTH = 582.05, 130.5
    VOICE = shifted([(582.76, 584.98), (585.44, 587.84), (588.5, 591.18), (591.98, 593.84), (594.36, 596.4), (596.92, 600.44),
                     (601.0, 603.56), (604.2, 605.42), (606.2, 610.3), (610.76, 613.8), (614.84, 618.24), (618.8, 621.36),
                     (621.92, 623.96), (624.58, 627.3), (628.22, 629.64), (630.14, 632.56), (633.78, 638.52), (639.78, 640.88),
                     (641.5, 644.3), (644.54, 647.02), (647.72, 650.84), (651.4, 654.6), (655.26, 657.2), (658.14, 660.14),
                     (660.94, 666.02), (666.2, 671.72), (672.16, 677.12), (677.82, 681.16), (681.86, 684.98), (686.52, 690.46),
                     (691.2, 692.04), (692.96, 696.38), (697.12, 698.78), (700.52, 704.76), (705.66, 707.72), (708.2, 712.3)], 0.55, 36.6)

    # ---------------------------------------------------------------- Zeitplan
    def timing(self):
        C, E, WT = self.C, self.E, self.WORDT
        UK = "UNITED KINGDOM OF GREAT BRITAIN AND IRELAND"
        # Staat: (Lager, sichtbar ab, im Krieg ab, "neigt nur zu")
        self.ST = {"GERMANY": (CENTRAL, WT[4][0] - 0.1, C[13] + 0.2, False), "AUSTRIA-HUNGARY": (CENTRAL, WT[4][2] - 0.1, C[11] + 0.3, False),
                   "FRENCH REPUBLIC": (ENTENTE, WT[5][3] - 0.1, WT[13][7] - 0.1, False), "RUSSIA": (ENTENTE, WT[5][5] - 0.1, C[12] + 0.2, False),
                   UK: (ENTENTE, WT[5][7] - 0.1, WT[15][3] - 0.1, True), "KINGDOM OF SERBIA": (NEUTRAL, C[8] + 1.2, C[11] + 0.6, False),
                   "BELGIUM": (NEUTRAL, C[14] - 0.2, C[14] + 0.9, False)}
        self.T_LINK = C[6] + 0.3                                   # Buendnislinien
        self.T_ULT = (WT[9][0] - 0.1, WT[9][0] + 1.2)              # Ultimatum: Pfeil Wien -> Belgrad
        self.T_WAR = C[11] + 0.3
        self.T_DE_RU, self.T_DE_FR = C[13] + 0.3, WT[13][6] - 0.2
        self.T_BE = C[14] + 0.2
        self.T_37 = C[16]
        self.T_PRISON = WT[20][4] - 0.3                            # "up here"
        self.T_CITY = (C[29] + 0.6, C[30] + 0.7)                   # zurueck an die Ecke
        self.T_NEXT = C[33] - 0.6                                  # Ausblick
        self.DAYS = [(C[7] + 0.2, "28 JUNE", "the shots in Sarajevo", 0), (C[8], "23 JULY", "Vienna's ultimatum to Serbia · 48 hours", 25),
                     (C[10], "28 JULY", "Austria-Hungary declares war on Serbia", 30), (C[12], "30 JULY", "Russia mobilises", 32),
                     (C[13], "1 AUGUST", "Germany declares war on Russia", 34), (self.T_DE_FR, "3 AUGUST", "Germany declares war on France", 36),
                     (C[14], "4 AUGUST", "German troops enter Belgium", 37), (C[15], "4 AUGUST", "Britain declares war on Germany", 37)]
        ex, ey = EU
        self.CAM = [(0.0, 2462, 506, 620), (C[0] + 0.2, 2462, 506, 620), (C[1] + 1.9, ex, ey, EU_W * 1.05), (self.T_PRISON - 0.2, ex, ey, EU_W * 0.95),
                    (self.T_PRISON + 1.5, TH[0] + 1.0e5, TH[1] - 1.6e5, 3.0e6), (C[23] - 0.4, TH[0] + 1.0e5, TH[1] - 1.6e5, 2.94e6),
                    (C[23] + 1.2, ex, ey, EU_W * 1.03), (self.T_CITY[0], ex, ey, EU_W * 0.95), (self.T_CITY[1], 2440, 502, 700),
                    (C[31] + 1.2, 2405, 495, 380), (self.DUR, 2400, 494, 350)]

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
        return 1 - 0.5 * window(t, C[17] - 0.2, C[29], 0.6)

    def regions(self, t):
        fa = self.far(t)
        if fa < 0.01:
            return []
        out = []
        for name, (team, t_in, t_war, lean) in self.ST.items():
            a = smooth(t_in, t_in + 0.4, t)
            if a <= 0:
                continue
            war = smooth(t_war, t_war + 0.3, t)
            fl = a * (1 - smooth(t_in + 0.3, t_in + 1.1, t)) + war * (1 - smooth(t_war + 0.3, t_war + 1.3, t))
            side = ENTENTE if team == NEUTRAL and war > 0.5 else team
            colr = mix(mix(side, HOT[team], 0.45 * war), FLASH, 0.55 * min(1.0, fl))
            al = (0.5 + 0.4 * war) if lean else 0.9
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
            # Buendnisse: Linien zwischen den Hauptstaedten
            la = fa * smooth(self.T_LINK, self.T_LINK + 0.5, t) * (1 - smooth(self.T_ULT[0] - 1.0, self.T_ULT[0], t))
            if la > 0.01:
                for a, b, colr, dash in (("BERLIN", "VIENNA", HOT[CENTRAL], None), ("PARIS", "ST PETERSBURG", HOT[ENTENTE], None), ("PARIS", "LONDON", HOT[ENTENTE], (8, 8))):
                    f.line([lonlat(*CITY[a]), lonlat(*CITY[b])], INK, 8.0, 0.7 * la)
                    f.line([lonlat(*CITY[a]), lonlat(*CITY[b])], colr, 4.0, la, dash=dash)
            ev = fa * (1 - smooth(C[17] - 0.6, C[17], t))
            if ev > 0.01:
                war = smooth(self.T_WAR, self.T_WAR + 0.3, t)
                self.arrow(f, CITY["VIENNA"], CITY["BELGRADE"], self.T_ULT[0], 1.2, mix((240, 240, 240), RED, war), ev, 4.0 + 2 * war, None if war > 0.5 else (10, 8))
                self.arrow(f, (27.5, 53.0), (22.6, 50.2), C[12] + 0.3, 0.8, HOT[ENTENTE], ev, 5.0, (10, 8))          # Russland macht mobil
                self.arrow(f, CITY["BERLIN"], (21.5, 52.6), self.T_DE_RU, 0.7, RED, ev, 6.0)
                self.arrow(f, (9.0, 50.6), (4.4, 49.0), self.T_DE_FR, 0.6, RED, ev, 6.0)
                self.arrow(f, (6.6, 50.9), (4.3, 50.75), self.T_BE, 0.6, RED, ev, 6.0)
            f.flush_lines()
            for name, (lo, la_) in CITY.items():
                if name in ("ST PETERSBURG",):
                    continue
                t0 = {"VIENNA": C[8] + 0.6, "BELGRADE": C[9], "BERLIN": self.T_LINK, "PARIS": self.T_LINK, "LONDON": self.T_LINK}[name]
                a = fa * smooth(t0, t0 + 0.3, t) * (1 - smooth(C[17] - 0.6, C[17], t))
                x, y = f.scr(*lonlat(lo, la_))
                f.disc(x, y, 7.5, INK, 255 * a)
                f.disc(x, y, 5, (236, 240, 248), 255 * a)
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
            pa = fa * smooth(self.T_PRISON, self.T_PRISON + 0.3, t) * (1 - smooth(C[23] - 0.4, C[23] + 0.4, t))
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
        rb = [(x, w.quay_y(x) + 7.5 / MY) for x in list(range(QUAY_EAST - 30, 2400, -15)) + [2394]] + TURN[1:]
        f.line(rb, INK, 10.0, 0.9 * city)
        f.line(rb, PLAN, 5.0, city, dash=(12, 10))
        u = smooth(self.WORDT[31][5] - 0.2, self.WORDT[31][5] + 1.6, t)
        if u > 0:                                               # "the right turn": die Linie wird fest
            f.line(rb, PLAN, 7.5, city, until=0.55 + 0.33 * u, arrow=True)
        f.flush_lines()
        t0 = C[32] + 0.2                                          # Schlusseffekt: Laternen gehen entlang der Uferstrasse an
        if t > t0:
            for lx in range(1960, 2860, 34):
                on = smooth(0.0, 0.5, t - t0 - abs(lx - 2386) / 260.0) * city
                if on > 0.01:
                    for off in (-11.5, 11.5):
                        x, y = f.quay(lx + (8 if off > 0 else 0), off / MY)
                        f.glow(x, y, 26 * z, (255, 226, 170), 190 * on)
                        f.disc(x, y, 2.6 * z, (255, 244, 220), 255 * on)
        x, y = f.scr(2386.5, 486.5)
        for t0 in (self.WORDT[31][5] + 0.4, C[32] + 0.3):
            age = t - t0
            if 0 <= age < 1.5:
                f.ring(x, y, 30 + 150 * age / 1.5, 3.0, PLAN, 230 * city * (1 - age / 1.5))
        f.man(4, *f.scr(PRINCIP_SHOT[0] - 1.5, PRINCIP_SHOT[1] + 2.5), alpha=city)
        f.car(ARCHDUKE, *f.scr(CAR_HALT[0] + 2, CAR_HALT[1] - 0.5), city)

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
            UK = "UNITED KINGDOM OF GREAT BRITAIN AND IRELAND"
            dm = 0.45 + 0.55 * (self.dim(t) * 2 - 1)
            x, y = f.scr(*SARAJEVO)
            label(f, "Sarajevo", x - 16, y + 4, "SARAJEVO", "Inter-Bold.otf", 22, TEXT_WARM, fa * (1.0 if y < 880 else 0.0), 4, "r", check=False)
            for name, lo, la, text in (("GERMANY", 10.3, 51.3, "GERMANY"), ("AUSTRIA-HUNGARY", 17.6, 47.3, "AUSTRIA-HUNGARY"), ("FRENCH REPUBLIC", 3.4, 46.7, "FRANCE"),
                                       ("RUSSIA", 31.5, 54.5, "RUSSIA"), (UK, -1.6, 53.0, "BRITAIN"), ("KINGDOM OF SERBIA", 21.1, 43.9, "SERBIA"), ("BELGIUM", 4.6, 50.6, "BELGIUM")):
                team, t_in, t_war, lean = self.ST[name]
                a = fa * smooth(t_in + 0.1, t_in + 0.5, t) * dm
                small = name in ("KINGDOM OF SERBIA", "BELGIUM")
                self.geo_label(f, "Land " + text, lo, la, text, 17 if small else 26, (238, 240, 246), a, 2 if small else 5)
                if lean and t < t_war:
                    self.geo_label(f, "Land neigt", lo, la - 0.75, "leaning", 17, (190, 214, 230), a, 1, False)
            ca = wideeu * (1 - smooth(C[17] - 0.6, C[17], t))
            for name, t0, dx, dy, anc in (("VIENNA", C[8] + 0.6, -12, -4, "r"), ("BELGRADE", C[9], 14, -18, "l")):
                x, y = f.scr(*lonlat(*CITY[name]))
                label(f, "Stadt " + name, x + dx, y + dy, name, "Inter-SemiBold.otf", 17, TEXT, ca * smooth(t0, t0 + 0.3, t), 2, anc, check=False)
            # Tafeln
            a = wideeu * window(t, C[3] + 0.1, C[7], 0.3)
            if a > 0.01:
                if t < C[4]:
                    lines = [("TWO TEAMS", fb, TEXT_WARM, 2), (" " * 34, fm, TEXT, 0.5)]
                elif t < C[5]:
                    lines = [("TWO TEAMS", fb, TEXT_WARM, 2), ("Germany + Austria-Hungary", fm, HOT[CENTRAL], 0.5)]
                elif t < C[6]:
                    lines = [("TWO TEAMS", fb, TEXT_WARM, 2), ("Germany + Austria-Hungary", fm, HOT[CENTRAL], 0.5), ("France + Russia · Britain leaning", fm, HOT[ENTENTE], 0.5)]
                else:
                    lines = [("A PROMISE", fb, TEXT_WARM, 2), ("each backs up its partner", fm, TEXT, 0.5)]
                card(f, "Tafel Lager", CX, TOP, lines, a)
            a = wideeu * window(t, self.DAYS[0][0], self.T_37 - 0.1, 0.3)
            if a > 0.01:
                i = max(j for j, d in enumerate(self.DAYS) if t >= d[0])
                cur = self.DAYS[i]
                day = cur[3]
                if i + 1 < len(self.DAYS):                      # die Tage laufen bis zum naechsten Ereignis weiter
                    nx_ = self.DAYS[i + 1]
                    day = cur[3] + (nx_[3] - cur[3]) * smooth(max(cur[0] + 0.6, nx_[0] - 2.4), nx_[0], t) * 0.999
                box = card(f, "Tafel Tag", CX, TOP - 40, [("1914", fs, TEXT_DIM, 4), (cur[1], fxl, TEXT_WARM, 2), (cur[2], fm, TEXT, 0.5),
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
            x, y = f.scr(*lonlat(18.6, 46.2))
            a = wideeu * window(t, self.T_ULT[0] + 0.6, C[12], 0.3)
            hrs = int(round(48 * (1 - smooth(self.T_ULT[0] + 1.2, self.T_WAR - 0.2, t))))
            label(f, "Ultimatum", x + 26, y, ("ULTIMATUM · %02d HOURS LEFT" % hrs) if t < self.T_WAR else "WAR", "Inter-Bold.otf", 22, TEXT if t < self.T_WAR else RED, a, 3, "l", check=False)
            a = wideeu * window(t, C[12] + 0.5, C[17] - 0.6, 0.3)
            self.geo_label(f, "Mobil", 31.5, 53.0, "MOBILISES", 18, HOT[ENTENTE], a * (1 - smooth(C[13], C[13] + 0.4, t)), 3)
            a = wideeu * window(t, self.T_37 + 0.1, C[17] - 0.4, 0.35)
            if a > 0.01:
                card(f, "Tafel 37", 960, 330, [("37 DAYS", font("InterDisplay-Bold.otf", 110), TEXT_WARM, 3),
                                              ("28 June – 4 August 1914" if t < WT[16][2] else "from one street corner to the whole map", fq, TEXT, 0.5)], a, pad=(36, 22))
            # Princip
            a = fa * window(t, C[17] + 0.1, C[23] - 0.3, 0.35)
            if a > 0.01:
                pw, ph = 220, 275
                pic = picture("bilder/portraet-5-princip.png", (pw, ph)).convert("RGBA")
                fr = Image.new("RGBA", (pw + 8, ph + 8), (8, 12, 20, 255))
                fr.paste(pic, (4, 4))
                ImageDraw.Draw(fr).rectangle([0, 0, pw + 7, ph + 7], outline=AMBER + (255,), width=2)
                fr.putalpha(fr.getchannel("A").point(lambda v: int(v * a)))
                f.img.alpha_composite(fr, (100, 560))
                if t < C[18]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("does not hang", fq, TEXT, 0.5), (" " * 40, fm, TEXT, 0.5)]
                elif t < C[20]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("27 days short of 20", fq, TEXT, 0.5), ("too young for the death penalty" if t >= C[19] else " " * 40, fm, TEXT, 0.5)]
                elif t < C[21]:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("20 YEARS", fb, TEXT_WARM, 2), ("in a fortress prison", fm, TEXT, 0.5)]
                else:
                    lines = [("GAVRILO PRINCIP", fs, AMBER, 3), ("dies of tuberculosis · April 1918", fq, TEXT, 0.5),
                             ("about six months before the war ends" if t >= C[22] else " " * 40, fm, TEXT, 0.5)]
                card(f, "Tafel Princip", 580, 600, lines, a)
            pa = fa * smooth(self.T_PRISON + 0.3, self.T_PRISON + 0.7, t) * (1 - smooth(C[23] - 0.4, C[23], t))
            if pa > 0.01:
                x, y = f.scr(*TH)
                label(f, "Festung", x + 22, y - 12, "THERESIENSTADT", "Inter-Bold.otf", 22, AMBER, pa, 3, "l", check=False)
                label(f, "Festung 2", x + 22, y + 14, "fortress prison, Bohemia", "Inter-Medium.otf", 18, TEXT, pa, 0.5, "l", check=False)
            # Gegenfrage
            a = wideeu * window(t, C[23] + 0.3, C[26] - 0.2, 0.3)
            if a > 0.01:
                if t < C[24]:
                    lines = [("WOULD THE WAR HAVE", fb, TEXT_WARM, 2), ("HAPPENED ANYWAY?", fb, TEXT_WARM, 2)]
                elif t < C[25]:
                    lines = [("“A POWDER KEG”", fb, TEXT_WARM, 2), ("any spark would have done it" if t >= WT[24][9] - 0.2 else " " * 30, fm, TEXT, 0.5)]
                else:
                    cr = [("1905", "Morocco"), ("1908", "Bosnia"), ("1911", "Morocco again"), ("1912–13", "Balkan wars")]
                    n = sum(1 for j in range(4) if t >= WT[25][7] - 0.4 + 0.5 * j)
                    lines = [("CRISIS AFTER CRISIS", fs, TEXT_WARM, 3)] + [(("%s · %s" % cr[j]) if j < n else " " * 26, fm, TEXT, 0.5) for j in range(4)]
                    lines.append(("no great war" if t >= WT[25][-2] - 0.2 else " " * 14, fs, (120, 220, 160), 2))
                card(f, "Tafel Frage", CX, TOP - (40 if t >= C[25] else 0), lines, a)
            for j, (lo, la_, lab) in enumerate(((18.2, 44.6, "1908"), (22.2, 41.6, "1912–13"))):
                t0 = WT[25][7] - 0.4 + 0.5 * (1 if j == 0 else 3)
                ka = wideeu * window(t, t0, C[26] - 0.2, 0.3)
                if ka > 0.01:
                    x, y = f.scr(*lonlat(lo, la_))
                    age = t - t0
                    if age < 1.2:
                        f.ring(x, y, 10 + 60 * age / 1.2, 3.0, FLASH, 230 * ka * (1 - age / 1.2))
                    f.disc(x, y, 9, INK, 255 * ka)
                    f.disc(x, y, 6.5, mix(FLASH, (120, 130, 150), smooth(0.6, 1.6, age)), 255 * ka)
                    label(f, "Krise %d" % j, x + 16, y - 16, lab + " · no great war", "Inter-SemiBold.otf", 18, TEXT, ka * smooth(0.3, 0.7, age), 1, "l", check=False)
            a = wideeu * window(t, C[26] + 0.2, C[29] - 0.2, 0.35)
            if a > 0.01:                                        # Stimmen in Wien: fuer den Krieg, dagegen
                bx, by = 470, 520
                lay = Image.new("RGBA", (W * 2, H * 2), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                A = lambda v=255: int(v * a)
                d.rounded_rectangle([bx * 2, by * 2, (bx + 470) * 2, (by + 200) * 2], radius=20, fill=(10, 15, 25, A(232)), outline=(52, 66, 90, A()), width=4)
                gone = smooth(C[28] + 0.3, C[28] + 0.9, t)
                for k_ in range(6):
                    cx, cy = (bx + 44 + k_ * 40) * 2, (by + 78) * 2
                    pu = 1 + 0.12 * math.sin(t * 5 + k_) * smooth(C[27], C[27] + 0.5, t)
                    r = 15 * 2 * pu
                    d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=INK + (A(),))
                    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED + (A(),))
                for k_, big in ((0, True), (1, False)):
                    cx, cy = (bx + 350 + k_ * 62) * 2, (by + 78) * 2
                    r = (24 if big else 15) * 2
                    al = A(255 * (1 - 0.75 * gone)) if big else A()
                    d.ellipse([cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6], fill=INK + (al,))
                    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(236, 240, 248, al))
                    if big and gone > 0.01:
                        q = r + 10
                        for sg in (1, -1):
                            d.line([cx - q * gone, cy - sg * q * gone, cx + q * gone, cy + sg * q * gone], fill=RED + (A(),), width=10)
                f.img.alpha_composite(lay.reduce(2))
                f18 = font("Inter-Bold.otf", 19)
                f.text("Stimmen#a", (bx + 144, by + 26), "VIENNA · FOR WAR", f18, RED, a, 2, "m", shadow=False, check=False)
                f.text("Stimmen#b", (bx + 380, by + 26), "AGAINST", f18, TEXT, a, 2, "m", shadow=False, check=False)
                f.text("Stimmen#c", (bx + 350, by + 130), "Franz Ferdinand", font("Inter-SemiBold.otf", 19), TEXT_WARM, a, 0.5, "m", shadow=False, check=False)
                f.text("Stimmen#d", (bx + 235, by + 168), "Simplified · not a count of real people", font("Inter-Medium.otf", 16), TEXT_DIM, a, 0.5, "m", shadow=False, check=False)
            a = wideeu * window(t, C[26] + 0.2, C[29] - 0.2, 0.35)
            if a > 0.01:
                pw, ph = 330, 220
                pic = picture("bilder/paar-im-wagen.png", (pw, ph)).convert("RGBA")
                fr = Image.new("RGBA", (pw + 8, ph + 8), (8, 12, 20, 255))
                fr.paste(pic, (4, 4))
                ImageDraw.Draw(fr).rectangle([0, 0, pw + 7, ph + 7], outline=(52, 66, 90, 255), width=2)
                fr.putalpha(fr.getchannel("A").point(lambda v: int(v * a)))
                f.img.alpha_composite(fr, (100, 500))
                if t < C[27]:
                    lines = [("FRANZ FERDINAND", fs, TEXT_WARM, 3), ("one of the loudest voices in Vienna", fm, TEXT, 0.5), ("against a war with Serbia" if t >= WT[26][-5] - 0.2 else " " * 26, fm, TEXT, 0.5)]
                elif t < C[28]:
                    lines = [("THE TWO SHOTS", fs, TEXT_WARM, 3), ("gave the war party its excuse", fm, TEXT, 0.5), (" " * 26, fm, TEXT, 0.5)]
                else:
                    lines = [("THE TWO SHOTS", fs, TEXT_WARM, 3), ("gave the war party its excuse", fm, TEXT, 0.5), ("and removed a man likely to say no", fm, TEXT_WARM, 0.5)]
                card(f, "Tafel FF", 265, 740, lines, a)
        if city > 0.01:
            nx = 1 - smooth(self.T_NEXT, self.T_NEXT + 0.8, t)
            a = city * nx * smooth(C[31] + 0.2, C[31] + 0.5, t)
            if a > 0.01:
                if t < WT[31][5] - 0.2:
                    lines = [("NOT A WRONG TURN", fb, TEXT_WARM, 2), (" " * 30, fm, TEXT, 0.5)]
                elif t < C[32]:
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
            a = nx * smooth(C[33] + 0.1, C[33] + 0.5, t)
            label(f, "Ausblick 1", 960, 250, "NEXT TIME", "Inter-Bold.otf", 24, TEXT_DIM, a, 8, check=False)
            a = nx * smooth(WT[33][5] - 0.2, WT[33][5] + 0.3, t)
            label(f, "Ausblick 2", 960, 318, "THE NORTH ATLANTIC · 1912", "InterDisplay-Bold.otf", 62, TEXT_WARM, a, 4, check=False)
            sa = nx * smooth(C[34] + 0.4, C[34] + 0.9, t)
            if sa > 0.01:                                       # das Schiff
                sx, sy = 880 + 4.0 * (t - C[34]), 610 - 1.2 * (t - C[34])
                for k0 in range(3):
                    age = (t - C[34] - 0.6 - 0.9 * k0) % 2.7
                    if t - C[34] - 0.6 - 0.9 * k0 >= 0:
                        f.ring(sx, sy, 16 + 60 * age / 2.7 * 2, 2.4, (255, 255, 255), 200 * sa * max(0.0, 1 - age / 1.35))
                f.glow(sx, sy, 40, (236, 240, 248), 120 * sa)
                f.disc(sx, sy, 11, INK, 255 * sa)
                f.disc(sx, sy, 8, (236, 240, 248), 255 * sa)
            ha = nx * smooth(WT[35][5] - 0.3, WT[35][5] + 0.8, t)
            if ha > 0.01:                                       # ... und ein zweiter Punkt, nicht weit weg
                hx, hy = 1120, 520
                lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(lay)
                n = 9
                for i in range(n):
                    sx, sy = 880 + 4.0 * (t - C[34]), 610 - 1.2 * (t - C[34])
                    x0, y0 = sx + (hx - sx) * (i + 0.15) / n, sy + (hy - sy) * (i + 0.15) / n
                    x1, y1 = sx + (hx - sx) * (i + 0.6) / n, sy + (hy - sy) * (i + 0.6) / n
                    if 0 < i < n - 1:
                        d.line([x0, y0, x1, y1], fill=TEXT_DIM + (int(220 * ha),), width=3)
                f.img.alpha_composite(lay)
                f.disc(hx, hy, 9, INK, 255 * ha)
                f.disc(hx, hy, 6, AMBER, 255 * ha)


if __name__ == "__main__":
    main(ThirtySevenDays())
