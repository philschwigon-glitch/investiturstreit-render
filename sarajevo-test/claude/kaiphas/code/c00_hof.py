"""c00 – Der Hof am Montagmorgen (0:00–1:25,2), dritte Fassung: neuer Look, Tonspur v2.
Zeiten = Sekunden der Aufnahme. Wortanfaenge aus quellen/worte.tsv (Spracherkennung, wortgenau):
# court 3.74 | packed 4.62 | pilgrims 6.80 | Egypt 9.48 | Syria 10.42 | Rome 11.44 | four 12.64 | Passover 13.78 | edge 15.42 | Caiaphas 19.72 |
# high priest 21.24 | looking up 27.38 | roofs 28.56 | all around 29.98 | soldiers 31.88 | armed 33.32 | Romans 34.54 | you can tell 36.04 | robes 38.62 |
# sacred vestments 40.14 | aren't kept 41.44 | locked 43.96 | Roman fortress 45.18 | seven 47.44 | festival 48.68 | collect 50.02 | after 51.14 |
# hands back 52.64 | belongs 55.56 | Rome 56.22 | takes 57.48 | taxes 57.86 | Rome decides 58.78 | high priest 60.12 | Rome decides 61.34 | dressed 63.16 |
# city 64.80 | Passover 68.28 | freed 71.76 | Egypt 73.70 | 100,000 74.92 | singing 77.98 | freedom 78.82 | soldiers 80.36 | above 83.68 | heads 84.20 |
# (naechster Satz 85.42)
Gewand: Kaiphas steht ueberall in weissem Leinen. Der Ornat wird nur als Gewand gezeigt, in der Kammer der Burg Antonia (kammer.py; Josephus,
Ant. 18,90-95; 15,403-409) – als Regel, nicht als "jetzt": an diesem Montag (4 Tage vor dem Fest) war er nach der 7-Tage-Frist schon herausgegeben;
die Leiste in Einstellung 6 zeigt das. Einrichtung der Kammer = ANNAHME, im Bild gekennzeichnet."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import kammer as KA
import lage as L
import tempel2 as T
import hof2 as H
from hof2 import cam_von
from karte import Karte, ORTE
from woche import wochenstrahl

A0, A1 = 0.0, 85.2
KX, KY = H.KAIPHAS


def cam_weg(K, t):
    """K: [(zeit, auge, ziel, fov)] – weiche Fahrt."""
    if t <= K[0][0]: return cam_von(*K[0][1:])
    for a, b in zip(K, K[1:]):
        if a[0] <= t < b[0]:
            u = ease((t - a[0]) / (b[0] - a[0])); m = lambda p, q: tuple(mix(x, y, u) for x, y in zip(p, q))
            return cam_von(m(a[1], b[1]), m(a[2], b[2]), mix(a[3], b[3], u))
    return cam_von(*K[-1][1:])


class Szene:
    name, out, DUR = "c00-hof", "probe-hof.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.h = h = H.Hof2(R); self.ka = KA.Kammer(R); R.look.update(belichtung=0.55, fogZ=-30.0)
        tx, ty, tz = h.tuerme[3]; self.turm = (tx, ty, tz)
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

    def cam(self, t):
        h = self.h; hx, hy, hz = h.altar; D = T.DACH; tx, ty, tz = self.turm; a, b, u, n, lg = T._kante("S"); st = a + u * T.TUNNEL[0][0]
        vor = (KX + 6, KY - 2.5, 1.5); o = self.ka.teile
        if t < 3.5:        # 1a von Suedwesten ueber die Stadt: der Berg im Gegenlicht, Rauch ueber dem Altar
            return cam_weg([(0.0, (-720, -440, 200), (0, -20, 10), 34), (3.5, (-650, -395, 176), (0, -20, 10), 34)], t)
        if t < 6.6:        # 1b der Hof ist voll: in der Menge, Blick nach Osten zum Heiligtum
            return cam_weg([(3.5, (-128, -184, 2.4), (hx, hy, 14), 44), (6.6, (-121, -180, 2.1), (hx, hy, 15), 44)], t)
        if t < 15.1:       # 2 Pilger steigen die Suedtreppe hinauf
            return cam_weg([(6.6, (st[0] + 44, st[1] - 62, -7), (st[0] - 4, st[1] - 8, -9), 46), (15.1, (st[0] + 30, st[1] - 50, -3), (st[0] - 8, st[1] - 4, -7), 46)], t)
        if t < 26.7:       # 3 am Rand: Kaiphas von hinten, vor ihm der Hof im Gegenlicht
            return cam_weg([(15.1, (KX - 9.0, KY + 5.2, 3.3), vor, 42), (20.2, (KX - 5.5, KY + 2.6, 1.9), vor, 40), (26.7, (KX - 4.7, KY + 3.1, 1.85), vor, 40)], t)
        if t < 29.9:       # 4a sein Blick hinauf: ueber seine Schulter, dann nah an die Dachkante der Koeniglichen Halle
            return cam_weg([(26.7, (KX - 2.9, KY + 2.3, 1.95), (KX + 10, KY - 16, 4.0), 42), (27.5, (KX - 2.9, KY + 2.3, 1.95), (KX + 10, KY - 16, 4.4), 42), (29.3, (KX - 2.7, KY + 2.3, 2.0), (-100.6, -208.1, T.KH_S + 1.3), 11), (29.9, (KX - 2.7, KY + 2.3, 2.0), (-101.2, -208.1, T.KH_S + 1.3), 10.6)], t)
        if t < 33.2:       # 4b ringsum
            return cam_weg([(29.9, (-360, -470, 250), (0, -20, 8), 40), (33.2, (-320, -500, 230), (0, -20, 8), 40)], t)
        if t < 36.0:       # 4c auf dem Dach
            return cam_weg([(33.2, (-149.9, -131.2, D + 1.8), (-144.4, -150, D + 1.0), 44), (36.0, (-149.3, -132.8, D + 1.75), (-144.3, -152, D + 1.0), 44)], t)
        if t < 38.5:       # 5a er selbst: weisses Leinen
            return cam_weg([(36.0, (KX + 4.9, KY + 1.9, 1.55), (KX + 0.2, KY - 0.1, 1.12), 40), (38.5, (KX + 4.5, KY + 1.0, 1.5), (KX + 0.2, KY - 0.1, 1.12), 40)], t)
        if t < 41.4:       # 5b die Gewaender: in der Kammer der Burg
            return cam_weg([(38.5, (0.25, 1.10, 1.42), (-1.9, -0.25, 1.10), 44), (41.4, (0.85, 1.35, 1.46), (-1.9, -0.25, 1.08), 44)], t)
        if t < 44.65:      # 5c ... nicht im Tempel: Priester und Schatzmeister gehen, die Tuer faellt zu
            return cam_weg([(41.4, (-3.1, 1.6, 1.75), (2.6, 0.3, 1.0), 52), (44.65, (-3.0, 1.45, 1.72), (2.6, 0.3, 1.0), 50)], t)
        if t < 47.2:       # 5d die Burg an der Nordwestecke
            return cam_weg([(44.65, (40, 60, 120), (tx - 30, ty, 20), 42), (47.2, (20, 130, 80), (tx - 30, ty, 26), 40)], t)
        if t < 53.55:      # 6 sieben Tage vorher heraus, danach zurueck
            return cam_weg([(47.2, (190, -90, 300), (-45, 135, 0), 38), (53.55, (175, -70, 285), (-50, 140, 0), 38)], t)
        if t < 58.7:       # 7 Karte: gehoert Rom
            return cam_weg([(53.55, (-430, -620, 620), (-40, -20, 0), 38), (58.7, (-480, -680, 700), (-40, -20, 0), 38)], t)
        if t < 61.1:       # 8 wer Hoherpriester wird
            return cam_weg([(58.7, (KX + 4.6, KY - 0.6, 1.72), (KX, KY, 1.36), 36), (61.1, (KX + 4.3, KY - 1.1, 1.70), (KX, KY, 1.36), 36)], t)
        if t < 63.95:      # 9 wann er sich ankleiden darf: die verschlossene Kammer
            return cam_weg([(61.1, (1.5, 1.6, 1.55), (-1.9, -0.25, 1.12), 38), (63.95, (0.7, 1.3, 1.5), (-1.9, -0.25, 1.12), 38)], t)
        if t < 74.7:       # 10 die Stadt von Suedwesten
            return cam_weg([(63.95, (-1500, -1150, 560), (-300, -200, 0), 38), (74.7, (-1050, -900, 380), (-220, -160, 0), 38)], t)
        if t < 80.0:       # 11 ueber den Koepfen der Menge, Blick zum Heiligtum im Gegenlicht
            return cam_weg([(74.7, (-128, -176, 12), (60, -130, 2), 36), (80.0, (-112, -170, 8), (60, -130, 3), 36)], t)
        if t < 82.9:       # 12a in der Menge, ueber ihr die Dachkante
            return cam_weg([(80.0, (-116, -172, 1.66), (-150, -118, 5.0), 52), (82.9, (-118, -169.5, 1.66), (-150, -118, 6.8), 50)], t)
        # 12b vom Dach: ueber die Schulter eines Postens hinunter auf die Menge
        pz = D + 0.75
        return cam_weg([(82.9, (-148.9, -147.9, pz + 1.72), (-110, -139, 5.0), 44), (85.2, (-148.1, -147.6, pz + 1.72), (-110, -139, 4.0), 44)], t)

    def frame(self, t):
        R, h = self.R, self.h; ta = A0 + t; cam = self.cam(ta); tx, ty, tz = self.turm; R.time = ta; R.bild = int(round(ta * FPS))
        kammer = 38.5 <= ta < 44.65 or 61.1 <= ta < 63.95
        o = Overlay(cam); fade = ramp(t, -0.2, 0.6) * 0.8 + 0.2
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
                o.text((96, 1000), "vestments kept by the Romans, under seal · Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, pulse(ta, 38.9, 44.6, 0.4, 0.3) * 0.8, "l", 0.3)
            o.note("Room, stand and furnishings assumed · vestments after Exodus 28 and Josephus", pulse(ta, 38.6, 44.6, 0.3, 0.2) if ta < 50 else pulse(ta, 61.2, 63.9, 0.3, 0.2))
            if ta < 50: fd = 1.0 - 0.15 * ramp(ta, 43.9, 44.4)
            else: fd = 0.85
            im = R.end(o.im if o.used else None, bloom=0.2, thr=1.5, vig=0.5, fade=fd); self.ka.fertig(); return im
        nah = 15.1 <= ta < 29.9 or 36.0 <= ta < 38.5 or 58.7 <= ta < 61.1
        blick = ramp(ta, 26.9, 27.9) if 26.7 <= ta < 36.0 else 0.0
        gk = pulse(ta, 19.7, 22.4, 0.3, 0.9) * 0.20
        gp = pulse(ta, 31.85, 36.05, 0.35, 0.3) if ta < 40 else pulse(ta, 80.35, 86.5, 0.6, 0.3)
        ga = pulse(ta, 44.75, 53.5, 0.4, 0.5)
        dunkel = pulse(ta, 53.75, 58.75, 0.5, 0.1); hell = 1.0 - 0.6 * dunkel
        R.env.update(sunCol=tuple(c * hell for c in H.TAG["sunCol"]), skyCol=tuple(c * hell for c in H.TAG["skyCol"]), gndCol=tuple(c * hell for c in H.TAG["gndCol"])); R.lights = []
        R.hide = 3.4 if (36.0 <= ta < 38.5 or 58.7 <= ta < 61.1) else (2.4 if cam.eye[2] < 4.0 else 0.0)
        h.setze_blick(blick); h.vorbereiten(cam, ta)
        R.begin(cam, fog=0.0011 if cam.dist < 400 else 0.0007)
        h.draw(cam, ta, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga * 0.3)
        R.hide = 0.0
        if 49.0 <= ta < 53.55:
            hin = ramp(ta, 50.0, 51.1); rueck = ramp(ta, 52.2, 53.3); u_ = max(0.001, hin - rueck)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 49.95, 53.5, 0.2, 0.25), 2.2, to=u_, depth=False)
            self.licht_p = self.weg_p[min(len(self.weg_p) - 1, max(0, int(round(u_ * (len(self.weg_p) - 1)))))]
        if cam.dist > 200 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)

        # ------------------------------------------------------------------------------------------ Schrift
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 1.4, 6.4, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT, pulse(ta, 2.1, 6.4, 0.5, 0.4) * 0.85, "l", 2.5)
        ka = pulse(ta, 8.8, 12.5, 0.5, 0.5)                                                        # Herkunft der Pilger
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, 8, 16)
            for ort, name, tw, dx, dy in (("alexandria", "EGYPT", 9.45, -14, 14), ("antiochia", "SYRIA", 10.4, 12, -22), ("rom", "ROME", 11.4, 12, -22)):
                k.bogen(o, ort, "jerusalem", ramp(ta, tw, tw + 0.8), ka, AMBER, 0.16 if ort != "antiochia" else -0.35, 3.0)
                p = k._p(*ORTE[ort]); o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", 18, TEXT, ka * ramp(ta, tw, tw + 0.3), "l" if dx > 0 else "r", 2.0)
        if 6.6 <= ta < 15.1:
            a_, b_, u_, n_, lg = T._kante("S"); p = a_ + u_ * T.TUNNEL[0][0]
            self.platte(o, (p[0], p[1], -6.0), "SOUTHERN STEPS · DOUBLE GATE", pulse(ta, 7.0, 12.3, 0.4, 0.4), -210, -150, sub="EXCAVATED · 64 M WIDE")
        wochenstrahl(o, ta, 12.55, 18.4, 0.3, [(4.75, "PASSOVER", 13.75, AMBER)])
        wochenstrahl(o, ta, 66.9, 74.5, 0.3, [(4.75, "PASSOVER", 68.25, AMBER)])
        if 15.1 <= ta < 26.7:
            p = h.k_kopf + np.array([0, 0, 0.12])
            self.platte(o, tuple(p), "CAIAPHAS", pulse(ta, 19.7, 26.5, 0.35, 0.4), 150, -110, size=38, sub="HIGH PRIEST · AD 18 – 36/37")
        if 36.0 <= ta < 38.5:
            o.text((96, 1000), "plain white linen · the vestments were worn only for sacrifice · Josephus, Antiquities 15.403", "Inter-Medium.otf", 20, TEXT, pulse(ta, 36.3, 38.45, 0.4, 0.2) * 0.8, "l", 0.3)
        if 44.65 <= ta < 47.2: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 45.15, 47.15, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON · SIZE ASSUMED")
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
            o.text((k.box[0] + 10, k.box[3] - 28), "route schematic", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.8, "l", 0.3)
        a = pulse(ta, 74.9, 79.9, 0.3, 0.5)
        if a > 0:
            o.plate((84, 76, 600, 196), a * 0.88); o.text((106, 88), "≈ 100,000", "InterDisplay-Bold.otf", 58, TEXT, a, "l", 2.0)
            o.text((108, 158), "PILGRIMS · MODERN ESTIMATE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        o.note(H.NOTE, pulse(ta, 3.0, 85.2, 0.8, 0.05) * (1 - dunkel))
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
