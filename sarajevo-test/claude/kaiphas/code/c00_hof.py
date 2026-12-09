"""c00 – Der Weg hinauf und der Hof am Montagmorgen, vierte Fassung (Regie quellen/regie-0000-0127.md): Videozeit = Tonzeit + 9,0 s Vorlauf,
Szene 0:00–1:36,6 (Ton 0–87,6). PS1 (Suedtor -> Tal -> ueber die Koenigliche Halle -> Hof -> Kaiphas -> Posten) und PS4 sind je ein Zug ohne Schnitt.
Zeiten im Code = Sekunden der Aufnahme. Wortanfaenge aus quellen/worte.tsv (Spracherkennung, wortgenau):
# court 3.74 | packed 4.62 | pilgrims 6.80 | Egypt 9.48 | Syria 10.42 | Rome 11.44 | four 12.64 | Passover 13.78 | edge 15.42 | Caiaphas 19.72 |
# high priest 21.24 | looking up 27.38 | roofs 28.56 | all around 29.98 | soldiers 31.88 | armed 33.32 | Romans 34.54 | you can tell 36.04 | robes 38.62 |
# sacred vestments 40.14 | aren't kept 41.44 | locked 43.96 | Roman fortress 45.18 | seven 47.44 | festival 48.68 | collect 50.02 | after 51.14 |
# hands back 52.64 | belongs 55.56 | Rome 56.22 | takes 57.48 | taxes 57.86 | Rome decides 58.78 | high priest 60.12 | Rome decides 61.34 | dressed 63.16 |
# city 64.80 | Passover 68.28 | freed 71.76 | Egypt 73.70 | 100,000 74.92 | singing 77.98 | freedom 78.82 | soldiers 80.36 | above 83.68 | heads 84.20 |
# (naechster Satz 85.42)
Gewand: Kaiphas steht ueberall in weissem Leinen. Der Ornat wird nur als Gewand gezeigt, in der Kammer der Burg Antonia (kammer.py; Josephus,
Ant. 18,90-95; 15,403-409) – als Regel, nicht als "jetzt": an diesem Montag (4 Tage vor dem Fest) war er nach der 7-Tage-Frist schon herausgegeben;
die Leiste in Einstellung 6 zeigt das. Einrichtung der Kammer = ANNAHME, im Bild gekennzeichnet."""
import math, sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import kammer as KA
import lage as L
import tempel2 as T
import hof2 as H
from hof2 import cam_von
import berg as B
import menge, stadt2
from fahrt import Fahrt, cam_fest
from karte import Karte, ORTE
from woche import wochenstrahl

VOR = 9.0                                    # stummer Vorlauf: Videozeit = Tonzeit + 9,0 (Rueckmeldung 7)
A0, A1 = -VOR, 87.6
KX, KY = H.KAIPHAS
TOR = (-176.0, -914.0)                       # Suedtor bei Siloah: Lage und Gestalt ANNAHME (Torhaus als einfacher Durchgang)


def cam_weg(K, t):
    """K: [(zeit, auge, ziel, fov)] – weiche Fahrt."""
    if t <= K[0][0]: return cam_von(*K[0][1:])
    for a, b in zip(K, K[1:]):
        if a[0] <= t < b[0]:
            u = ease((t - a[0]) / (b[0] - a[0])); m = lambda p, q: tuple(mix(x, y, u) for x, y in zip(p, q))
            return cam_von(m(a[1], b[1]), m(a[2], b[2]), mix(a[3], b[3], u))
    return cam_von(*K[-1][1:])


def torhaus(z0):
    """Dunkler Torgang (8 m lang, 4,4 m breit), darueber ein Geschoss mit Bruestung."""
    g = Geo(); x, y = TOR; c = stadt2.KALK; d = tuple(v * 0.8 for v in c)
    for sx in (-1, 1): g.box((x + sx * 2.2 - (2.6 if sx < 0 else 0), y - 6, z0 - 8), (x + sx * 2.2 + (2.6 if sx > 0 else 0), y + 6, z0 + 9.5), c)
    g.box((x - 2.2, y - 6, z0 + 4.6), (x + 2.2, y + 6, z0 + 9.5), d)
    for sx in (-1, 1): g.box((x + sx * 4.2 - 0.6, y - 6, z0 + 9.5), (x + sx * 4.2 + 0.6, y + 6, z0 + 10.6), c)
    g.box((x - 4.8, y - 6, z0 + 9.5), (x + 4.8, y - 5.2, z0 + 10.6), c); g.box((x - 4.8, y + 5.2, z0 + 9.5), (x + 4.8, y + 6, z0 + 10.6), c)
    g.box((x - 2.2, y - 6, z0 - 8), (x + 2.2, y + 6, z0 - 0.02), (0.62, 0.57, 0.48))
    return g


class Reise:
    """Die ganze Kamerabewegung als Funktion der Videozeit (fuer die Menge: Gassen und Feinheit)."""
    def __init__(self, sz): self.sz = sz
    def cam(self, t):
        ta = t - VOR
        if self.sz.in_kammer(ta) or self.sz.karte(ta): return cam_fest((0, 0, 4000), (0, 0, 0), 38, 5.0, 9000)
        return self.sz.cam(ta)
    def auge(self, t): return np.asarray(self.cam(t).eye, float)


class Szene:
    name, out, DUR = "c00-hof", "probe-hof.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.h = h = H.Hof2(R, menge=40, laeufer=0); self.ka = KA.Kammer(R); R.look.update(belichtung=0.55, fogZ=-30.0)
        tx, ty, tz = h.tuerme[3]; self.turm = (tx, ty, tz)
        self.tor_z = float(B.hoehe(np.array([TOR[0]]), np.array([TOR[1]]))[0]); self.tor = R.mesh(torhaus(self.tor_z))
        PP = np.array(h.posten_p); ost = PP[np.abs(PP[:, 3] - PP[np.argmax(PP[:, 0]), 3]) < 0.01]                  # Posten auf der Osthalle
        self.p_blick = ost[np.argmin(np.abs(ost[:, 1] - (KY + 14)))]; self.p_ende = ost[np.argmin(np.abs(ost[:, 1] - (KY + 30)))]
        self._bau_fahrten()
        # Weg der Gewaender: Suedostturm der Antonia -> Treppe -> Nordtor des inneren Bezirks -> Tempelhaus (Verlauf ANNAHME)
        n1 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR + T.SOREG_D + 6, 1.5); n2 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR - 2, T.Z_PRI + 1.5); n3 = T.rahmen(T.HAUS_O + 6, 10, T.Z_PRI + 1.5); n4 = T.rahmen(T.HAUS_O + 2, 0, T.Z_HAUS + 1.5)
        W = [(tx, ty, tz), (tx, L.NW[1] - 4, T.DACH + 1.5), (tx + 6, L.NW[1] - T.HT - 6, 1.5), n1, n2, n3, n4]; P = [np.array(W[0])]
        for a, b in zip(W, W[1:]): P += [np.array(a) + (np.array(b) - np.array(a)) * u for u in np.linspace(0, 1, 14)[1:]]
        self.weg = R.lines(np.array(P, np.float32)); self.weg_p = np.array(P)
        ZL = []                                                                          # rote Linie entlang der Dachkanten (Posten in der Totale)
        for k, d, z in (("W", T.HT, T.DACH + 1.2), ("N", T.HT, T.DACH + 1.2), ("O", T.HT, T.dach("O") + 1.2), ("S", T.KS[3], T.KH_S + 1.2)):
            a, b, u, n, lg = T._kante(k); ZL.append(np.array([(*(a + u * 16 + n * d), z), (*(a + u * (lg - 16) + n * d), z)], np.float32))
        self.dachlinie = R.lines(ZL)
        self.k1 = Karte((1236, 110, 1824, 470), 8.0, 42.0, 25.0, 46.0); self.k2 = Karte((440, 190, 1480, 800), 5.0, 43.0, 25.0, 47.5)
        self.reise = Reise(self); st = time.time()
        self.m = menge.Menge(R, fahrten=[(self.reise, 0.0, self.DUR)], meiden=[(KX, KY, 2.6)]); fein = self.m.plane(self.reise, 0.0, self.DUR)
        print("Menge:", self.m.n, "gehen:", self.m.ng, "Feinheit:", fein, "Aufbau %.0f s" % (time.time() - st), flush=True)

    def _bau_fahrten(self):
        """PS1 und PS4 als je ein Zug ohne Schnitt (Zeiten = Tonzeit)."""
        x0, y0 = TOR; z0 = self.tor_z; kd = np.array([math.cos(H.K_ANG), math.sin(H.K_ANG)]); vor = (KX + kd[0] * 9, KY + kd[1] * 9, 1.5)
        pb, pe = self.p_blick, self.p_ende; nz = (-150.0, -250.0, 0.0)
        self.ps1 = Fahrt([
            (-9.0, (x0, y0 - 5.0, z0 + 1.62), (x0, y0 + 60, z0 + 3.0), 50),                # im Torgang
            (-6.6, (x0, y0 + 4.5, z0 + 1.9), (x0 - 2, y0 + 90, z0 + 10.0), 50),            # hinaus ins Licht
            (-4.8, (x0 - 1, y0 + 30, z0 + 13.0), (-186, -700, -70), 48),                   # die Kamera loest sich und steigt
            (-3.3, (-184, -800, -78.0), (-196, -520, -30), 46),                            # die Stufenstrasse das Tal hinauf
            (-1.0, (-198, -610, -30.0), (-160, -300, 0), 44),
            (1.0, (-196, -455, -4.0), (-110, -246, 4), 42),                                # "temple": die Suedmauer waechst
            (2.5, (-174, -335, 26.0), (-80, -200, 12), 44),
            (3.74, (-140, -262, 50.0), (-40, -120, 0), 46),                                # "court": ueber die Dachkante der Koeniglichen Halle
            (4.62, (-116, -214, 40.0), (-30, -110, 0), 48),                                # "packed": hinab
            (5.5, (-98, -186, 14.0), (0, -120, 2), 48),
            (6.6, (-78, -170, 3.0), (40, -130, 4), 48),                                    # dicht ueber den Koepfen
            (8.2, (-58, -164, 3.2), (20, -90, 5), 48),
            (9.6, (-38, -166, 7.0), (-90, -60, 4), 46),                                    # steigt und blickt nach Nordwesten (Herkunft der Pilger)
            (12.4, (-10, -176, 8.5), (-110, -70, 4), 46),
            (14.2, (22, -186, 6.5), (KX, KY, 2), 44),
            (15.42, (46, -194, 4.0), (KX, KY, 1.6), 42),                                   # "edge": am Rand, vor der Koeniglichen Halle
            (17.4, (KX - 9.5, KY - 0.5, 2.6), (KX, KY, 1.5), 42),                          # die weisse Gestalt von hinten
            (20.2, (KX - 5.2, KY - 2.6, 1.9), vor, 40),
            (26.7, (KX - 1.2, KY - 5.0, 1.85), vor, 40),                                   # Bogen hinter ihm
            (27.6, (KX - 0.9, KY - 4.6, 1.95), (pb[0] - 8, pb[1], 6.0), 40),               # "up": sein Blick hinauf
            (29.3, (KX - 0.7, KY - 4.2, 2.05), (pb[0], pb[1], pb[2] + 1.2), 15),           # "roofs": der Posten gegen die Sonne
            (30.6, (KX + 6, KY + 6, 9.0), (pb[0], pb[1] + 40, pb[2] + 1.0), 34),           # hinauf auf Dachhoehe
            (31.9, (pb[0] - 9, pb[1] + 14, pb[2] + 3.2), (pb[0], pb[1] + 110, pb[2] + 1.0), 40),    # "soldiers": die Reihe entlang
            (32.5, (pe[0] - 5.5, pe[1] - 15, pe[2] + 2.8), (pe[0] - 0.1, pe[1], pe[2] + 1.3), 40),
            (33.1, (pe[0] - 2.8, pe[1] - 6.5, pe[2] + 2.3), (pe[0] - 0.1, pe[1], pe[2] + 1.3), 40),  # "armed": nah an einem vorbei
            (33.9, (pe[0] - 1.6, pe[1] - 3.2, pe[2] + 2.0), (pe[0] - 0.1, pe[1], pe[2] + 1.3), 40),
            (34.8, (pe[0] + 1.5, pe[1] + 1.1, pe[2] + 1.85), (pe[0] - 30, pe[1] - 8, 3.0), 42),     # "Romans": ueber seine Schulter hinab
            (36.0, (pe[0] + 1.4, pe[1] + 1.0, pe[2] + 1.85), (pe[0] - 36, pe[1] - 10, 2.0), 42)], near=0.3, far=9000.0)
        rk = np.array([pe[0] - KX, pe[1] - KY]); rk /= np.linalg.norm(rk); qs = np.array([rk[1], -rk[0]]) * 1.05          # vom Posten gesehen: Kaiphas frei neben seiner Schulter
        e1 = (pe[0] + rk[0] * 1.9 + qs[0] * 1.0, pe[1] + rk[1] * 1.9 + qs[1] * 1.0, pe[2] + 1.9); e2 = (pe[0] + rk[0] * 1.6 + qs[0] * 0.9, pe[1] + rk[1] * 1.6 + qs[1] * 0.9, pe[2] + 1.85)
        hx, hy, _ = T.rahmen((T.HAUS_W + T.HAUS_O) / 2, 0.0)
        self.ps4 = Fahrt([
            (63.95, (520, -420, 125.0), (hx + 20, hy, 16), 30),                            # von Suedosten ueber dem Kidrontal: Ostmauer, Goldfront in der Morgensonne (Rueckmeldung 22 b)
            (66.6, (410, -345, 104.0), (hx + 20, hy, 14), 32),
            (69.0, (255, -250, 62.0), (40, -150, 4), 38),
            (70.4, (128, -186, 24.0), (-20, -130, 2), 44),                                 # ueber das Dach der Osthalle
            (71.6, (70, -164, 8.0), (-70, -100, 6), 46),                                   # hinab in den Suedhof
            (72.8, (42, -152, 2.4), (-70, -70, 10), 46),                                   # in Kopfhoehe zwischen den Pilgern
            (74.9, (28, -147, 2.2), (-30, -40, 12), 46),
            (77.6, (26, -150, 7.5), (60, -40, 8), 44),                                     # "100,000": die Masse wird sichtbar
            (80.0, (52, -160, 6.5), (pe[0], pe[1], pe[2] + 1.0), 44),
            (82.4, (pe[0] - 22, pe[1] + 3, 2.2), (pe[0], pe[1], pe[2] + 1.4), 46),         # unter der Dachkante, Blick hinauf zu den Speeren
            (83.68, (pe[0] - 7, pe[1] + 3.5, pe[2] + 3.0), (pe[0], pe[1], pe[2] + 1.3), 44),  # "above": auf Dachhoehe
            (84.8, e1, (KX, KY, 1.2), 40),            # ueber die Schulter des Postens: unten die weisse Gestalt
            (87.6, e2, (KX, KY, 1.2), 32)], near=0.3, far=9000.0)

    def in_kammer(self, ta): return 38.5 <= ta < 44.65 or 61.1 <= ta < 63.95
    def karte(self, ta): return 53.55 <= ta < 58.7

    def cam(self, t):
        tx, ty, tz = self.turm
        if t < 36.0: return self.ps1.cam(t)
        if t < 38.5:       # er selbst: weisses Leinen (von der Seite)
            return cam_weg([(36.0, (KX + 4.6, KY - 2.4, 1.55), (KX + 0.1, KY, 1.12), 40), (38.5, (KX + 4.0, KY - 3.1, 1.5), (KX + 0.1, KY, 1.12), 40)], t)
        if t < 41.4:       # die Gewaender: in der Kammer der Burg
            return cam_weg([(38.5, (0.25, 1.10, 1.42), (-1.9, -0.25, 1.10), 44), (41.4, (0.85, 1.35, 1.46), (-1.9, -0.25, 1.08), 44)], t)
        if t < 44.65:      # ... nicht im Tempel: Priester und Schatzmeister gehen, die Tuer faellt zu
            return cam_weg([(41.4, (-3.1, 1.6, 1.75), (2.6, 0.3, 1.0), 52), (44.65, (-3.0, 1.45, 1.72), (2.6, 0.3, 1.0), 50)], t)
        if t < 47.2:       # die Burg an der Nordwestecke
            return cam_weg([(44.65, (60, 40, 150), (tx - 30, ty, 24), 42), (47.2, (40, 100, 120), (tx - 30, ty, 30), 40)], t)
        if t < 53.55:      # sieben Tage vorher heraus, danach zurueck
            return cam_weg([(47.2, (190, -90, 300), (-45, 135, 0), 38), (53.55, (175, -70, 285), (-50, 140, 0), 38)], t)
        if t < 58.7:       # Karte: gehoert Rom
            return cam_weg([(53.55, (-430, -620, 620), (-40, -20, 0), 38), (58.7, (-480, -680, 700), (-40, -20, 0), 38)], t)
        if t < 61.1:       # wer Hoherpriester wird
            return cam_weg([(58.7, (KX + 4.2, KY - 2.0, 1.72), (KX, KY, 1.36), 36), (61.1, (KX + 3.8, KY - 2.5, 1.70), (KX, KY, 1.36), 36)], t)
        if t < 63.95:      # wann er sich ankleiden darf: die verschlossene Kammer
            return cam_weg([(61.1, (1.5, 1.6, 1.55), (-1.9, -0.25, 1.12), 38), (63.95, (0.7, 1.3, 1.5), (-1.9, -0.25, 1.12), 38)], t)
        return self.ps4.cam(t)

    def frame(self, t):
        R, h = self.R, self.h; ta = A0 + t; cam = self.cam(ta); tx, ty, tz = self.turm; R.time = t; R.bild = int(round(t * FPS))
        kammer = self.in_kammer(ta)
        o = Overlay(cam); fade = ramp(t, 0.0, 1.2) * (1.0 - 0.5 * ramp(ta, 86.9, 87.6))
        if kammer:
            if ta < 41.4: self.ka.draw(cam, ta, auf=1.0)
            elif ta < 50: self.ka.draw(cam, ta, auf=1.0 - ramp(ta, 43.55, 44.2), raus=ta - 41.3)
            else: self.ka.draw(cam, ta, auf=0.0)
            if ta < 41.4:
                T_ = self.ka.teile
                for key, name, tw, dx, dy in (("kopfbund", "TURBAN · GOLD PLATE", 39.7, 170, -50), ("schild", "BREASTPLATE · 12 STONES", 40.1, 190, -10), ("efod", "EPHOD", 40.5, 190, 50), ("saum", "ROBE · BELLS AND POMEGRANATES", 40.9, 200, -40)):
                    self.platte(o, tuple(T_[key]), name, pulse(ta, tw, 41.35, 0.25, 0.15), dx, dy, size=22)
            if ta < 50:
                o.text((96, 80), "INSIDE THE ANTONIA FORTRESS", "Inter-Bold.otf", 24, RED, pulse(ta, 38.7, 44.6, 0.3, 0.3), "l", 2.5)
                o.text((96, 1000), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, pulse(ta, 38.9, 44.6, 0.4, 0.3) * 0.8, "l", 0.3)
            if ta < 50: fd = 1.0 - 0.15 * ramp(ta, 43.9, 44.4)
            else: fd = 0.85
            im = R.end(o.im if o.used else None, bloom=0.2, thr=1.5, vig=0.5, fade=fd); self.ka.fertig(); return im
        blick = ramp(ta, 26.9, 27.9) if ta < 40 else (1.0 if ta > 64 else 0.0)
        gk = (pulse(ta, 19.7, 22.4, 0.3, 0.9) + pulse(ta, 85.0, 87.7, 0.5, 0.1)) * 0.20
        gp = pulse(ta, 31.85, 34.4, 0.35, 0.5) if ta < 40 else pulse(ta, 80.35, 83.6, 0.6, 0.6)
        ga = pulse(ta, 44.75, 53.5, 0.4, 0.5)
        dunkel = pulse(ta, 53.75, 58.75, 0.5, 0.1); hell = 1.0 - 0.6 * dunkel
        R.env.update(sunCol=tuple(c * hell for c in H.TAG["sunCol"]), skyCol=tuple(c * hell for c in H.TAG["skyCol"]), gndCol=tuple(c * hell for c in H.TAG["gndCol"])); R.lights = []
        R.hide = 0.0; h.setze_blick(blick); h._lf = []; h._tr = h._treppe(t)
        volk = self.m.setze(t, cam); h._st = [volk]; fest = [h.berg, h.saeulen, h.fest, h.antonia, self.tor] + h.posten; kai = [h.kaiphas[h._k]]
        R.sonne(fest + h.innen_volk + volk + kai + h.stadt.schatten, (-60, -40, 0), 520.0, size=8192, soft=0.9)
        e = np.asarray(cam.eye, float); f = np.asarray(cam.target, float) - e; f[2] = 0; f /= max(np.linalg.norm(f), 1e-6); nah = e[2] < 60 and e[1] > -300
        if nah: R.sonne(fest + volk + kai, (e[0] + f[0] * 26.0, e[1] + f[1] * 26.0, 0.0), 40.0, size=4096, soft=0.16, stufe=1, tiefe=900.0)
        elif e[1] <= -300 and e[2] < self.tor_z + 30: R.sonne([self.tor, h.berg] + h.stadt.schatten, (TOR[0], TOR[1] + 20, self.tor_z), 60.0, size=4096, soft=0.2, stufe=1, tiefe=900.0)
        else: R.sonne(None, stufe=1)
        R.begin(cam, fog=mix(0.0011, 0.00028, ramp(e[2], 25.0, 90.0)) if e[1] > -300 else 0.00028)
        h.draw(cam, t, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga * 0.3); R.draw(self.tor)
        if 49.0 <= ta < 53.55:
            hin = ramp(ta, 50.0, 51.1); rueck = ramp(ta, 52.2, 53.3); u_ = max(0.001, hin - rueck)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 49.95, 53.5, 0.2, 0.25), 2.2, to=u_, depth=False)
            self.licht_p = self.weg_p[min(len(self.weg_p) - 1, max(0, int(round(u_ * (len(self.weg_p) - 1)))))]
        if 44.0 < ta < 54.0 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)

        # ------------------------------------------------------------------------------------------ Schrift
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 0.4, 5.2, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT, pulse(ta, 1.2, 5.2, 0.5, 0.4) * 0.85, "l", 2.5)
        ka = pulse(ta, 8.8, 12.5, 0.5, 0.5)                                                        # Herkunft der Pilger
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, 8, 16)
            for ort, name, tw, dx, dy in (("alexandria", "EGYPT", 9.45, -14, 14), ("antiochia", "SYRIA", 10.4, 12, -22), ("rom", "ROME", 11.4, 12, -22)):
                k.bogen(o, ort, "jerusalem", ramp(ta, tw, tw + 0.8), ka, AMBER, 0.16 if ort != "antiochia" else -0.35, 3.0)
                p = k._p(*ORTE[ort]); o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", 18, TEXT, ka * ramp(ta, tw, tw + 0.3), "l" if dx > 0 else "r", 2.0)
        wochenstrahl(o, ta, 12.55, 18.4, 0.3, [(4.75, "PASSOVER", 13.75, AMBER)])
        wochenstrahl(o, ta, 66.9, 74.5, 0.3, [(4.75, "PASSOVER", 68.25, AMBER)])
        if 17.0 <= ta < 26.7:
            p = h.k_kopf + np.array([0, 0, 0.12])
            self.platte(o, tuple(p), "CAIAPHAS", pulse(ta, 19.7, 26.5, 0.35, 0.4), 150, -110, size=38, sub="HIGH PRIEST · AD 18 – 36/37")
        if 44.65 <= ta < 47.2: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 45.15, 47.15, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON")
        if 47.2 <= ta < 53.55:
            self.platte(o, (tx, ty, tz + 3), "ANTONIA", pulse(ta, 47.25, 53.5, 0.3, 0.3), -150, -40, RED)
            self.platte(o, T.rahmen(T.HAUS_O - 20, 0, T.Z_HAUS + T.HAUS_H), "TEMPLE", pulse(ta, 47.25, 53.5, 0.3, 0.3), 150, -40)
            if 49.95 < ta < 53.5 and hasattr(self, "licht_p"):
                q = cam.px(tuple(self.licht_p))
                if q:
                    for r_, al in ((22, 0.18), (14, 0.35), (8, 1.0)): o.dot((q[0], q[1]), r_, AMBER, al * pulse(ta, 49.95, 53.5, 0.2, 0.2))
            a = pulse(ta, 47.3, 53.5, 0.4, 0.4); x0, x1, y = 560, 1360, 930; xa, xb = 760, 1200; xf = 1100      # Leiste: wo liegen die Gewaender?
            o.plate((x0 - 60, y - 74, x1 + 60, y + 74), a * 0.88)
            o.line([(x0, y), (xa, y)], RED, 6.0, a); o.line([(xb, y), (x1, y)], (120, 132, 152), 2.0, a * 0.7); o.line([(xb, y), (x1, y)], RED, 6.0, a * ramp(ta, 52.6, 53.0))
            o.line([(xa, y), (mix(xa, xb, ramp(ta, 50.0, 51.2)), y)], AMBER, 6.0, a * ramp(ta, 49.95, 50.15))
            o.line([(xa, y - 14), (xa, y + 14)], TEXT, 3.0, a * ramp(ta, 47.4, 47.8)); o.text((xa, y + 24), "7 DAYS BEFORE", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 47.4, 47.8), "m", 2.0)
            o.line([(xf, y - 14), (xf, y + 14)], AMBER, 3.0, a * ramp(ta, 48.65, 49.05)); o.text((xf, y - 54), "FESTIVAL", "Inter-Bold.otf", 20, AMBER, a * ramp(ta, 48.65, 49.05), "m", 2.0)
            o.line([(xb, y - 14), (xb, y + 14)], TEXT, 3.0, a * ramp(ta, 51.1, 51.5)); o.text((xb, y + 24), "DAY AFTER", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 51.1, 51.5), "m", 2.0)
            o.text((x0 - 20, y - 54), "IN THE FORTRESS", "Inter-Bold.otf", 17, RED, a, "l", 1.5)
            xh = xa + (xf - xa) * 3.0 / 7.0; ah = a * ramp(ta, 50.4, 50.8)                                                  # dieser Montag: Tag 4 vor dem Fest – schon herausgegeben
            o.dot((xh, y), 7.0, TEXT, ah, outline=(4, 7, 14)); o.text((xh, y - 40), "THIS MONDAY", "Inter-Bold.otf", 15, TEXT, ah, "m", 1.5)
            o.text((1500, 1032), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, a * 0.6, "l", 0.3)
        if dunkel > 0:                                                                                                      # Karte Rom
            k = self.k2; a = dunkel; k.zeichne(o, a)
            pj = k.punkt(o, "jerusalem", a, RED, 8.0); o.text((pj[0] - 16, pj[1] + 14), "JUDAEA", "InterDisplay-Bold.otf", 30, TEXT, a, "r", 3.0)
            o.text((pj[0] - 16, pj[1] + 52), "ROMAN PROVINCE SINCE AD 6", "Inter-SemiBold.otf", 18, TEXT_DIM, a, "r", 1.5)
            pr = k.punkt(o, "rom", a * ramp(ta, 56.2, 56.6), RED, 9.0); o.text((pr[0] + 16, pr[1] - 40), "ROME", "InterDisplay-Bold.otf", 34, RED, a * ramp(ta, 56.2, 56.6), "l", 3.0)
            k.bogen(o, "rom", "jerusalem", ramp(ta, 55.5, 56.5), a, RED, 0.14, 4.0)
            if ta > 57.4:
                A_, B_ = np.array(pj), np.array(pr); M_ = (A_ + B_) / 2 + np.array([0, -0.14 * np.linalg.norm(B_ - A_)])
                for i in range(9):
                    s = (ta - 57.4) * 0.75 - i * 0.09
                    if 0 < s < 1: q = (1 - s) ** 2 * A_ + 2 * s * (1 - s) * M_ + s * s * B_; o.dot(tuple(q), 6.0, AMBER, a, outline=(60, 40, 10))
        if 58.7 <= ta < 61.1:
            self.platte(o, tuple(h.k_kopf + np.array([0, 0, 0.12])), "APPOINTED BY ROME'S GOVERNOR · AD 18", pulse(ta, 60.1, 61.05, 0.3, 0.2), 120, -80, RED, sub="Josephus, Antiquities 18.35", size=24)
        ka = pulse(ta, 70.3, 74.6, 0.5, 0.4)                                                                                # Aegypten
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, -24, 16); u = ramp(ta, 71.75, 73.75)
            k.bogen(o, "memphis", "sinai", min(1.0, u * 2), ka, AMBER, -0.25, 3.0, punkte=True)
            if u > 0.5: k.bogen(o, "sinai", "jerusalem", (u - 0.5) * 2, ka, AMBER, -0.30, 3.0, punkte=True)
            p = k._p(31.0, 28.6); o.text((p[0] - 16, p[1] + 8), "EGYPT", "Inter-Bold.otf", 20, TEXT, ka * ramp(ta, 73.65, 73.95), "r", 2.0)
        a = pulse(ta, 74.9, 79.9, 0.3, 0.5)
        if a > 0:
            o.plate((84, 76, 600, 196), a * 0.88); o.text((106, 88), "≈ 100,000", "InterDisplay-Bold.otf", 58, TEXT, a, "l", 2.0)
            o.text((108, 158), "PILGRIMS · MODERN ESTIMATE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        o.note("Reconstruction", pulse(ta, -5.5, -0.5, 0.8, 0.6))
        return R.end(o.im if o.used else None, bloom=0.22, thr=1.5, vig=0.30, fade=fade)

    def platte(self, o, p3, s, alpha, dx, dy, col=TEXT, sub=None, size=26):
        """Benennung auf dunkler Platte mit Fuehrungslinie (lesbar auch vor hellem Stein)."""
        q = o.cam.px(p3)
        if alpha <= 0.004 or q is None: return
        x, y = q[0], q[1]; tx, ty = x + dx, y + dy; sg = 1 if dx >= 0 else -1; ox = tx + sg * 26
        f = font("Inter-Bold.otf", size); wd = (sum(f.getlength(ch) for ch in s) + 2.0 * QS * (len(s) - 1)) / QS
        if sub: wd = max(wd, font("Inter-SemiBold.otf", size * 0.66).getlength(sub) / QS + 1.0 * (len(sub) - 1))
        x0, x1 = (ox, ox + wd) if sg > 0 else (ox - wd, ox); y0 = ty - size * 0.62; y1 = y0 + size * (2.05 if sub else 1.22)
        o.line([(x, y), (tx, ty), (tx + sg * 12, ty)], (4, 7, 14), 5.0, alpha * 0.5); o.line([(x, y), (tx, ty), (tx + sg * 12, ty)], col, 2.2, alpha)
        o.dot((x, y), 5.5, col, alpha, outline=(4, 7, 14))
        o.plate((x0 - 14, y0 - 6, x1 + 14, y1 + 8), alpha * 0.92, (6, 10, 18), (120, 140, 175), 8)
        o.text((ox, y0), s, "Inter-Bold.otf", size, col, alpha, "l" if sg > 0 else "r", 2.0)
        if sub: o.text((ox, y0 + size * 1.2), sub, "Inter-SemiBold.otf", size * 0.66, (200, 210, 228), alpha, "l" if sg > 0 else "r", 1.0)




if __name__ == "__main__":
    run(Szene())
