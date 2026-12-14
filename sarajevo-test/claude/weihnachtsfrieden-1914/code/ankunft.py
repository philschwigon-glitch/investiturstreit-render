"""Lille, Nacht vom 23. auf den 24. Oktober 1914: Ankunft am Bahnhof und Marsch durch die ausgebrannte Rue Faidherbe (Schauplatz fuer f_fahrt, eine Einstellung).
QUELLEN (nur Wikipedia, abgerufen im Dezember 2026):
  · en.wikipedia.org/wiki/Lille: Besetzung ab 13. Oktober 1914 nach zehn Tagen Belagerung und schwerem Beschuss; 882 Wohn- und Geschaeftshaeuser und 1 500 Haeuser zerstoert,
    „mostly around the railway station and in the centre“. de.wikipedia.org/wiki/Lille: Beschuss „insbesondere um das Bahnhofsviertel“, Kapitulation am 13. Oktober.
  · en.wikipedia.org/wiki/Gare_de_Lille-Flandres: die Front ist die alte Fassade des Pariser Nordbahnhofs, Ende des 19. Jh. in Lille wieder aufgebaut, dabei um ein
    Geschoss und eine grosse Uhr ergaenzt (Reynaud/Dunnett, 1869–1892).
  · Ankunft in Lille am 23. Oktober: quellen/recherche-regiment-okt1914.md.
ANNAHMEN: Zahl und Masse der Boegen und Fenster der Bahnhofsfront (hier sieben Rundboegen, Obergeschoss, Uhrgiebel, zwei Seitenfluegel); dass der Weg vom Bahnhof durch die
Rue Faidherbe fuehrte (sie verbindet Bahnhof und Boerse); Breite der Strasse, Hoehe und Zustand der einzelnen Ruinen; zwei brennende Gaslaternen; Marsch in Viererreihen;
Wenzls Platz in der Kolonne. Bildsprache: Augenhoehe der Marschierenden, fast farblos, Atemwolken, Dampf hinter der Halle – kein Schild ausser dem Ortsnamen.
Koordinaten: Strasse laengs y, der Bahnhof steht bei y = 78 quer, die Kolonne kommt vom Bahnhof (-y)."""
import math
import numpy as np
import innen as I, lechfeld as LF, reise
from drei import Geo

STEIN = (0.60, 0.57, 0.50); NP = 12; V_MARSCH = 1.3; REIHEN = 17

class Ankunft:
    def __init__(self, R):
        self.R = R; r = np.random.default_rng(1914); g = Geo(); st = np.array(STEIN); dk = (0.035, 0.04, 0.05)
        reise.boden(g, -13.0, -40.0, 13.0, 77.0, (0.25, 0.25, 0.27), 0.75, 0.0, 0.13, col2=(0.21, 0.21, 0.24)); reise.boden(g, -160, -160, 160, 240, (0.12, 0.12, 0.13), 16.0, -0.06, 0.06)
        for sg in (-1, 1): g.box((sg * 9.6 - 0.15, -40.0, 0.0), (sg * 9.6 + 0.15, 62.0, 0.14), (0.33, 0.33, 0.34)); g.box((sg * 11.4 - 1.7, -40.0, 0.0), (sg * 11.4 + 1.7, 62.0, 0.12), (0.29, 0.29, 0.30))   # Bordstein, Gehsteig
        # ---- Bahnhof: Mittelbau mit sieben Rundboegen, Obergeschoss mit Bogenfenstern, Uhrgiebel; zwei Seitenfluegel; dahinter die Halle
        ya = 78.0; reise.bogenwand(g, -21.0, ya, 0.0, 42.0, 7, 0.0, 5.4, 9.2, 1.5, st, 0.9); g.box((-21.0, ya + 0.5, 0.0), (21.0, ya + 0.6, 9.2), dk)
        for i in (2, 4): g.box((-21.0 + i * 6.0 + 0.9, ya + 0.42, 0.0), (-21.0 + (i + 1) * 6.0 - 0.9, ya + 0.48, 5.2), (0.80, 0.60, 0.34), 0.20)                                    # zwei Boegen schwach erleuchtet
        g.box((-21.0, ya - 0.45, 9.2), (21.0, ya + 6.0, 15.6), st * 0.94); g.box((-21.4, ya - 0.75, 9.0), (21.4, ya + 0.2, 9.6), st * 1.05); g.box((-21.4, ya - 0.8, 15.4), (21.4, ya + 0.2, 16.1), st * 1.05)
        for i in range(7):
            u = -18.0 + i * 6.0; g.box((u - 1.25, ya - 0.50, 10.6), (u + 1.25, ya - 0.44, 13.4), dk); g.sphere((u, ya - 0.40, 13.4), 1.25, dk, 0.0, 12, 6); g.box((u - 1.55, ya - 0.6, 10.2), (u + 1.55, ya - 0.44, 10.6), st * 1.05)
            g.box((u - 3.0 - 0.28, ya - 0.62, 9.6), (u - 3.0 + 0.28, ya - 0.44, 15.4), st * 1.02)
        g.box((18.0 - 0.28 + 3.0, ya - 0.62, 9.6), (18.0 + 0.28 + 3.0, ya - 0.44, 15.4), st * 1.02)
        g.box((-4.2, ya - 0.7, 16.1), (4.2, ya + 1.2, 20.6), st); g.tris([[(-4.8, ya - 0.75, 20.6), (4.8, ya - 0.75, 20.6), (0.0, ya - 0.75, 23.0)], [(4.8, ya + 1.2, 20.6), (-4.8, ya + 1.2, 20.6), (0.0, ya + 1.2, 23.0)]], st * 1.03)
        g.quads([[(-4.8, ya - 0.75, 20.6), (0.0, ya - 0.75, 23.0), (0.0, ya + 1.2, 23.0), (-4.8, ya + 1.2, 20.6)], [(0.0, ya - 0.75, 23.0), (4.8, ya - 0.75, 20.6), (4.8, ya + 1.2, 20.6), (0.0, ya + 1.2, 23.0)]], st * 0.8)
        uhr = Geo(); uhr.revolve([(0.0, 0.0), (1.55, 0.0), (1.55, 0.08), (0.0, 0.08)], 20, (0.80, 0.76, 0.62), 0.22); I.add(g, uhr, I.tr(0.0, ya - 0.72, 18.3) @ I.rx(math.pi / 2))             # grosse Uhr (matt)
        I.limb(g, (0.0, ya - 0.82, 18.3), (0.0, ya - 0.82, 19.5), 0.05, 0.04, dk, 4); I.limb(g, (0.0, ya - 0.82, 18.3), (0.75, ya - 0.82, 18.0), 0.06, 0.05, dk, 4)
        for sg in (-1, 1):                                                                                                                # Seitenfluegel mit Walmdach
            x0, x1 = (21.0, 33.0) if sg > 0 else (-33.0, -21.0); g.box((x0, ya - 1.2, 0.0), (x1, ya + 8.0, 13.0), st * 0.97); g.box((x0 - 0.3, ya - 1.5, 12.6), (x1 + 0.3, ya + 8.3, 13.3), st * 1.05)
            g.quads([[(x0, ya - 1.2, 13.3), (x1, ya - 1.2, 13.3), (x1 - 3.5, ya + 3.4, 17.0), (x0 + 3.5, ya + 3.4, 17.0)], [(x0, ya - 1.2, 13.3), (x0 + 3.5, ya + 3.4, 17.0), (x0 + 3.5, ya + 3.4, 17.0), (x0, ya + 8.0, 13.3)],
                     [(x1, ya + 8.0, 13.3), (x1 - 3.5, ya + 3.4, 17.0), (x1 - 3.5, ya + 3.4, 17.0), (x1, ya - 1.2, 13.3)]], (0.10, 0.11, 0.14))
            for i in range(3):
                for (z0, z1) in ((1.6, 5.2), (7.6, 11.0)): u = x0 + 2.4 + i * 3.6; g.box((u - 0.8, ya - 1.26, z0), (u + 0.8, ya - 1.19, z1), dk)
        hal = Geo(); A = np.linspace(0, math.pi, 13)                                                                                    # Bahnsteighalle als dunkle Tonne
        for k in range(12): hal.quads([[(18.0 * math.cos(A[k]), 0.0, 15.0 + 7.0 * math.sin(A[k])), (18.0 * math.cos(A[k + 1]), 0.0, 15.0 + 7.0 * math.sin(A[k + 1])), (18.0 * math.cos(A[k + 1]), 70.0, 15.0 + 7.0 * math.sin(A[k + 1])), (18.0 * math.cos(A[k]), 70.0, 15.0 + 7.0 * math.sin(A[k]))]], (0.07, 0.08, 0.10))
        I.add(g, hal, I.tr(0.0, ya + 6.0, 0.0))
        # ---- Rue Faidherbe: ausgebrannte Haeuserzeilen beiderseits (Mauern ohne Dach, leere Fensterhoehlen, Schutt bis auf den Gehsteig), dazwischen wenige heile Haeuser
        putz = ((0.46, 0.43, 0.40), (0.40, 0.34, 0.31), (0.50, 0.47, 0.42), (0.36, 0.33, 0.32))
        for sg in (-1, 1):
            y = -38.0
            while y < 58.0:
                L = float(r.uniform(8.0, 13.0)); h = float(r.choice([12.5, 15.5, 15.5, 18.5])); c = np.array(putz[int(r.integers(4))]) * r.uniform(0.85, 1.05); x = sg * (13.2 + 5.0)
                if r.random() < 0.78 or -6 < y < 30: reise.ruine(g, x, y + L / 2, 10.0, L - 0.3, h, 0.0, c * 0.8, r)
                else: g.box((x - 5.0, y + 0.15, 0.0), (x + 5.0, y + L - 0.15, h), c * 0.8); g.box((x - 5.3, y, h), (x + 5.3, y + L, h + 0.5), (0.10, 0.11, 0.13)); [g.box((x - sg * 5.03 - 0.03, y + 1.2 + j * 2.3, 1.2 + fl * 3.1), (x - sg * 5.03 + 0.03, y + 2.3 + j * 2.3, 3.2 + fl * 3.1), dk) for j in range(int((L - 1.5) / 2.3)) for fl in range(int(h / 3.1))]
                y += L
            for k in range(26):                                                                                                         # Schutt und verkohlte Balken am Strassenrand
                px, py = sg * r.uniform(8.6, 12.6), r.uniform(-36, 58); s_ = r.uniform(0.2, 0.75); g.sphere((px, py, 0.0), s_, np.array((0.30, 0.28, 0.27)) * r.uniform(0.6, 1.0), 0.0, 6, 4)
                if k % 5 == 0: I.limb(g, (px, py, 0.15), (px + r.uniform(-2.5, 2.5), py + r.uniform(-2.5, 2.5), r.uniform(0.3, 1.4)), 0.10, 0.08, (0.035, 0.03, 0.03), 5)
        self.i_lampen = []
        for k, (px, py, an) in enumerate(((-9.9, 9.5, True), (9.9, 33.0, True), (9.9, -4.0, False), (-9.9, 46.0, False), (-9.9, -22.0, False))):   # Gaslaternen: nur zwei brennen
            I.limb(g, (px, py, 0.0), (px, py, 3.7), 0.08, 0.05, (0.07, 0.08, 0.08), 6); g.box((px - 0.19, py - 0.19, 3.7), (px + 0.19, py + 0.19, 4.15), (1.0, 0.82, 0.50) if an else (0.10, 0.11, 0.12), 2.2 if an else 0.0); g.box((px - 0.24, py - 0.24, 4.15), (px + 0.24, py + 0.24, 4.22), (0.06, 0.06, 0.06))
            if an: self.i_lampen.append(((px, py, 3.9), 15.0, (1.9, 1.35, 0.72)))
        self.m_fest = R.mesh(g); self.m_gang = [R.mesh(LF.mann(k / NP, augen=True)) for k in range(NP)]; self.m_wz = [R.mesh(LF.mann(k / NP, augen=True, haar=(0.82, 0.68, 0.36))) for k in range(NP)]
        d = Geo(); d.sphere((0, 0, 0), 1.0, (0.80, 0.84, 0.92), 0.0, 8, 6); self.m_ball = R.mesh(d)
        k = Geo(); reise.kamm(k, (0, 0), 1400.0, 0, 360, lambda az: 9.0 + 12.0 * reise.rausch1(az * 30.0, 13.0, 77), (0.028, 0.034, 0.052), n=200); self.m_kul = R.mesh(k)

    @staticmethod
    def kopf_y(t): return 7.0 - V_MARSCH * (t - 290.3)                                     # y der ersten Reihe (alte Szenenzeit)
    def wenzl(self, t): return (-0.35, self.kopf_y(t) + 2 * 1.3, 1.30 * 0.94)               # dritte Reihe, linker Fluegel (zur Kamera): Oberkoerper
    def licht(self, W):
        W.nacht_licht(1.0); self.R.env["stars"] = 0.12; self.R.lights = list(self.i_lampen)
        for k in ("sunCol", "skyCol", "gndCol"): c = self.R.env[k]; m = (c[0] + c[1] + c[2]) / 3.0; self.R.env[k] = tuple(m + (v - m) * 0.22 for v in c)   # fast farblos
    def bild(self, cam, t):
        R = self.R; R.shadow(None); R.begin(cam, fog=0.0085); R.draw(self.m_kul, lit=0.0); R.draw(self.m_fest); y0 = self.kopf_y(t); s = V_MARSCH * t
        for i in range(REIHEN):
            for f in range(4):
                n = i * 4 + f; wz = (i, f) == (2, 0); x = -0.35 + f * 0.92 + 0.10 * (reise._los(n, 3) - 0.5); y = y0 + i * 1.3 + 0.16 * (reise._los(n, 4) - 0.5); gr = 0.94 if wz else 0.97 + 0.07 * reise._los(n, 5)
                ph = (s / 1.5 + 0.10 * reise._los(n, 6)) % 1.0; R.draw((self.m_wz if wz else self.m_gang)[int(ph * NP) % NP], I.place(x, y, 0.0, -math.pi / 2) @ I.sc(gr, gr, gr))
        for n in range(REIHEN * 4):                                                                                                    # Atemwolken: bleiben stehen, wo sie ausgestossen wurden, steigen und vergehen
            i, f = n // 4, n % 4; per = 2.6 + 1.1 * reise._los(n, 9); k = math.floor(t / per + reise._los(n, 8)); alter = t - (k - reise._los(n, 8)) * per; u = alter / 1.5
            if u >= 1.0: continue
            x = -0.35 + f * 0.92; y = self.kopf_y(t - alter) + i * 1.3 - 0.22 - 0.12 * u
            R.draw(self.m_ball, I.place(x, y, 1.62 + 0.30 * u, 0.0, 0.04 + 0.10 * u), alpha=0.20 * math.sin(math.pi * u), lit=0.6, depth_write=False)
        if not hasattr(self, "m_dampf"): d = Geo(); d.sphere((0, 0, 0), 1.0, (0.62, 0.64, 0.70), 0.0, 10, 8); self.m_dampf = R.mesh(d)
        reise.rauch(R, self.m_dampf, (8.0, 96.0, 15.0), -0.5, t, 0.30, rate=3.0, dauer=9.0, hell=0.28)                                 # die Lok steht unter der Halle: Dampf steigt dahinter auf
