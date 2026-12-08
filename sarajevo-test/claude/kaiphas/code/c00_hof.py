"""c00 – Der Hof am Montagmorgen (0:00–1:27,3), zweite Fassung auf der neuen Kulisse (hof2: echtes Gelaende, Tempelberg nach Quellen).
Zeiten = Sekunden der Aufnahme. Wortanfaenge aus quellen/worte.tsv (Spracherkennung, wortgenau):
# court 3.60 | packed 4.46 | pilgrims 6.78 | Egypt 9.38 | Syria 10.28 | Rome 11.32 | four 12.60 | Passover 13.78 | edge 15.58 | Caiaphas 20.10 |
# high priest 21.66 | looking up 27.44 | roofs 29.06 | all around 30.40 | soldiers 32.28 | armed 33.76 | Romans 35.28 | robes 39.22 | vestments 41.32 |
# aren't kept 42.76 | locked 45.48 | Roman fortress 46.28 | seven 48.98 | festival 50.28 | collect 51.80 | after 52.98 | hands back 54.24 | belongs 57.64 |
# Rome 58.30 | takes 59.62 | taxes 60.02 | Rome decides 60.94 | high priest 62.22 | Rome decides 63.46 | dressed 65.28 | city 66.92 | Passover 70.42 |
# freed 73.90 | Egypt 75.82 | 100,000 77.04 | singing 80.12 | freedom 80.94 | soldiers 82.48 | above 85.82 | heads 86.32 | (naechster Satz 87.56)
Gewand: Der Sprecher sagt "the robes he's wearing". Nach Josephus (Ant. 15,403; Bell. 5,236) trug der Hohepriester den Ornat nur beim Opfern.
Im Bild steht Kaiphas deshalb in weissem Leinen; der Ornat erscheint auf "robes" als eigenes, durchscheinendes Bild neben ihm (Weg A, mit dem Nutzer
abgestimmt). Am Montag (4 Tage vor dem Fest) waren die Gewaender bereits herausgegeben (7-Tage-Frist, Ant. 18,94) – die Leiste zeigt das."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import antike as A
import lage as L
import tempel2 as T
import hof2 as H
from hof2 import cam_von
from karte import Karte, ORTE
from woche import wochenstrahl

A0, A1 = 0.0, 87.3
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
        self.R = R = Renderer(); self.h = h = H.Hof2(R)
        f = A.hoherpriester(); g = Geo(); self.o_ang = h.k_ang; self.o_pos = (KX + 0.55, KY - 1.15); I.put(g, f, *self.o_pos, 0, self.o_ang); self.ornat = R.mesh(g)
        self.o_teile = {k: (I.place(*self.o_pos, 0, self.o_ang) @ np.append(v, 1.0))[:3] for k, v in f.teile.items()}
        tx, ty, tz = h.tuerme[3]; self.turm = (tx, ty, tz)
        # Weg der Gewaender: Suedostturm der Antonia -> Treppe -> Nordtor des inneren Bezirks -> Tempelhaus (Verlauf ANNAHME)
        n1 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR + T.SOREG_D + 6, 1.5); n2 = T.rahmen(T.AZ_W + 187 * T.E * 0.55, T.BR - 2, T.Z_PRI + 1.5); n3 = T.rahmen(T.HAUS_O + 6, 10, T.Z_PRI + 1.5); n4 = T.rahmen(T.HAUS_O + 2, 0, T.Z_HAUS + 1.5)
        W = [(tx, ty, tz), (tx, L.NW[1] - 4, T.DACH + 1.5), (tx + 6, L.NW[1] - T.HT - 6, 1.5), n1, n2, n3, n4]; P = [np.array(W[0])]
        for a, b in zip(W, W[1:]): P += [np.array(a) + (np.array(b) - np.array(a)) * u for u in np.linspace(0, 1, 14)[1:]]
        self.weg = R.lines(np.array(P, np.float32)); self.weg_p = np.array(P)
        ZL = []                                                                          # rote Linie entlang der Dachkanten (Posten in der Totale)
        for k, d, z in (("W", T.HT, T.DACH + 1.2), ("N", T.HT, T.DACH + 1.2), ("O", T.HT, T.DACH + 1.2), ("S", T.KS[3], T.KH_S + 1.2)):
            a, b, u, n, lg = T._kante(k); ZL.append(np.array([(*(a + u * 16 + n * d), z), (*(a + u * (lg - 16) + n * d), z)], np.float32))
        self.dachlinie = R.lines(ZL)
        self.k1 = Karte((1236, 110, 1824, 470), 8.0, 42.0, 25.0, 46.0); self.k2 = Karte((440, 190, 1480, 800), 5.0, 43.0, 25.0, 47.5)

    def cam(self, t):
        h = self.h; hK = (KX, KY, 1.25); hx, hy, hz = h.altar; D = T.DACH; tx, ty, tz = self.turm; a, b, u, n, lg = T._kante("S"); st = a + u * T.TUNNEL[0][0]
        if t < 3.3:        # 1a vom Oelberg: Sonne im Ruecken, Front im Streiflicht, Rauch
            return cam_weg([(0.0, (940, 130, 120), (0, 0, 30), 30), (3.3, (860, 110, 104), (0, 0, 28), 30)], t)
        if t < 6.6:        # 1b der Hof ist voll
            return cam_weg([(3.3, (78, -212, 6.0), (hx - 50, hy, 26), 50), (6.6, (66, -196, 4.6), (hx - 50, hy, 28), 50)], t)
        if t < 15.2:       # 2 Pilger steigen die Suedtreppe hinauf
            return cam_weg([(6.6, (st[0] + 44, st[1] - 62, -7), (st[0] - 4, st[1] - 8, -9), 46), (15.2, (st[0] + 30, st[1] - 50, -3), (st[0] - 8, st[1] - 4, -7), 46)], t)
        if t < 27.1:       # 3 am Rand: Kaiphas vor der Westhalle
            return cam_weg([(15.2, (KX + 34, KY - 10, 6.5), (KX, KY, 1.6), 38), (19.8, (KX + 8.6, KY - 3.4, 1.75), hK, 36), (27.1, (KX + 7.2, KY - 4.2, 1.70), hK, 36)], t)
        if t < 30.2:       # 4a sein Blick hinauf zum Dach der Westhalle
            return cam_weg([(27.1, (KX + 19, KY - 20, 1.7), (KX - 6, KY + 6, 7.0), 48), (30.2, (KX + 17, KY - 22, 1.8), (KX - 12.5, KY + 24, D + 1.0), 40)], t)
        if t < 33.6:      # 4b ringsum
            return cam_weg([(30.2, (-360, -470, 250), (0, -20, 8), 40), (33.6, (-320, -500, 230), (0, -20, 8), 40)], t)
        if t < 36.55:      # 4c auf dem Dach
            return cam_weg([(33.6, (-151.0, -118, D + 2.0), (-146.5, -150, D + 0.9), 46), (36.55, (-151.4, -121, D + 2.1), (-146.2, -152, D + 0.8), 46)], t)
        if t < 42.67:      # 5 der Ornat – nicht an ihm
            return cam_weg([(36.55, (KX + 5.2, KY - 0.2, 1.55), (KX + 0.2, KY - 0.55, 1.12), 40), (42.67, (KX + 4.7, KY - 1.6, 1.5), (KX + 0.25, KY - 0.6, 1.12), 40)], t)
        if t < 48.75:      # 6 zur Burg an der Nordwestecke
            return cam_weg([(42.67, (KX + 30, KY - 30, 14), (KX - 6, KY + 60, 6), 44), (45.4, (20, -40, 130), (-90, 220, 14), 42), (48.75, (20, 130, 80), (tx - 30, ty, 26), 40)], t)
        if t < 55.6:       # 7 sieben Tage vorher heraus, danach zurueck
            return cam_weg([(48.75, (190, -90, 300), (-45, 135, 0), 38), (55.6, (175, -70, 285), (-50, 140, 0), 38)], t)
        if t < 60.75:      # 8 Karte: gehoert Rom
            return cam_weg([(55.6, (-430, -620, 620), (-40, -20, 0), 38), (60.75, (-480, -680, 700), (-40, -20, 0), 38)], t)
        if t < 63.1:       # 9 wer Hoherpriester wird
            return cam_weg([(60.75, (KX + 4.6, KY - 0.6, 1.72), (KX, KY, 1.36), 36), (63.1, (KX + 4.3, KY - 1.1, 1.70), (KX, KY, 1.36), 36)], t)
        if t < 66.1:       # 10 wann er sich ankleiden darf: der Turm
            return cam_weg([(63.1, (tx + 70, ty - 95, 52), (tx, ty, tz - 10), 36), (66.1, (tx + 62, ty - 88, 50), (tx, ty, tz - 10), 36)], t)
        if t < 76.8:       # 11/12 die Stadt von Suedwesten
            return cam_weg([(66.1, (-1500, -1150, 560), (-300, -200, 0), 38), (76.8, (-1050, -900, 380), (-220, -160, 0), 38)], t)
        # 13 in der Menge – dann hinauf zu den Posten
        return cam_weg([(76.8, (-116, -172, 1.66), (-150, -118, 5.0), 52), (81.9, (-118, -169, 1.66), (-150, -118, 6.5), 52), (84.6, (-124, -170, 1.66), (-146, -146, D + 0.6), 42), (87.3, (-127, -170.5, 1.66), (-145, -150, D + 0.9), 32)], t)

    def frame(self, t):
        R, h = self.R, self.h; ta = A0 + t; cam = self.cam(ta); tx, ty, tz = self.turm
        nah = 15.2 <= ta < 27.1 or 36.55 <= ta < 42.67 or 60.75 <= ta < 63.1
        blick = 0.0
        if 27.0 <= ta < 36.55: blick = ramp(ta, 27.2, 28.2)
        gk = pulse(ta, 20.1, 22.8, 0.3, 0.9) * 0.32 + pulse(ta, 60.85, 63.2, 0.25, 0.2) * 0.0
        gp = pulse(ta, 32.25, 36.6, 0.35, 0.3) if ta < 40 else pulse(ta, 82.5, 88.5, 0.6, 0.3)
        ga = pulse(ta, 46.25, 55.6, 0.4, 0.5) + pulse(ta, 63.45, 66.3, 0.3, 0.3)
        dunkel = pulse(ta, 55.8, 60.85, 0.5, 0.1); hell = 1.0 - 0.6 * dunkel
        R.env.update(sunCol=tuple(c * hell for c in H.TAG["sunCol"]), skyCol=tuple(c * hell for c in H.TAG["skyCol"]), gndCol=tuple(c * hell for c in H.TAG["gndCol"])); R.lights = []
        R.hide = 1.5 if nah else 0.0
        R.begin(cam, fog=0.9 / max(cam.dist * 10.0, 9000.0))
        h.draw(cam, ta, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga)
        R.hide = 0.0
        oa = pulse(ta, 39.15, 42.6, 0.45, 0.3) if 36.55 <= ta < 42.67 else 0.0                    # der Ornat als durchscheinendes Bild neben ihm
        if oa > 0: R.draw(self.ornat, alpha=0.86 * oa, glow=tuple(c * 0.22 * oa for c in H.BERN))
        if 50.5 <= ta < 55.6:
            hin = ramp(ta, 51.75, 52.9); rueck = ramp(ta, 54.25, 55.4); u_ = max(0.001, hin - rueck)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 51.7, 55.55, 0.2, 0.25), 2.2, to=u_, depth=False)
            self.licht_p = self.weg_p[min(len(self.weg_p) - 1, max(0, int(round(u_ * (len(self.weg_p) - 1)))))]
        if cam.dist > 200 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)

        # ------------------------------------------------------------------------------------------ Schrift
        o = Overlay(cam)
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 2.1, 6.4, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT, pulse(ta, 1.5, 6.4, 0.5, 0.4) * 0.85, "l", 2.5)
        ka = pulse(ta, 8.7, 12.6, 0.5, 0.5)                                                        # Herkunft der Pilger
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, 8, 16)
            for ort, name, tw, dx, dy in (("alexandria", "EGYPT", 9.35, -14, 14), ("antiochia", "SYRIA", 10.25, 12, -22), ("rom", "ROME", 11.3, 12, -22)):
                k.bogen(o, ort, "jerusalem", ramp(ta, tw, tw + 0.8), ka, AMBER, 0.16 if ort != "antiochia" else -0.35, 3.0)
                p = k._p(*ORTE[ort]); o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", 18, TEXT, ka * ramp(ta, tw, tw + 0.3), "l" if dx > 0 else "r", 2.0)
        if 6.6 <= ta < 15.2:
            a_, b_, u_, n_, lg = T._kante("S"); p = a_ + u_ * T.TUNNEL[0][0]
            self.platte(o, (p[0], p[1], -6.0), "SOUTHERN STEPS · DOUBLE GATE", pulse(ta, 7.0, 12.3, 0.4, 0.4), -210, -150, sub="EXCAVATED · 64 M WIDE")
        wochenstrahl(o, ta, 12.5, 18.6, 0.3, [(4.75, "PASSOVER", 13.75, AMBER)])
        wochenstrahl(o, ta, 68.9, 76.6, 0.3, [(4.75, "PASSOVER", 70.4, AMBER)])
        if 15.2 <= ta < 27.1:
            p = h.k_kopf + np.array([0, 0, 0.12])
            self.platte(o, tuple(p), "CAIAPHAS", pulse(ta, 20.1, 26.9, 0.35, 0.4), 130, -90, size=38, sub="HIGH PRIEST · AD 18 – 36/37")
        if 36.55 <= ta < 42.67:
            for key, name, tw, dx, dy in (("turban", "TURBAN · GOLD PLATE", 40.75, 170, -70), ("schild", "BREASTPLATE · 12 STONES", 41.3, 190, -20), ("efod", "EPHOD", 41.75, 190, 40), ("saum", "ROBE · BELLS AND POMEGRANATES", 42.15, 170, 90)):
                self.platte(o, tuple(self.o_teile[key][:3]), name, pulse(ta, tw, 42.6, 0.3, 0.25) * oa, dx, dy, size=22)
            o.text((96, 1000), "worn only for sacrifice · Josephus, Antiquities 15.403", "Inter-Medium.otf", 20, TEXT, pulse(ta, 39.6, 42.6, 0.4, 0.3) * 0.75, "l", 0.3)
        if 44.0 <= ta < 48.75: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 46.3, 48.7, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON · SIZE ASSUMED")
        if 48.75 <= ta < 55.6:
            self.platte(o, (tx, ty, tz + 3), "ANTONIA", pulse(ta, 48.8, 55.5, 0.3, 0.3), -150, -40, RED)
            self.platte(o, T.rahmen(T.HAUS_O - 20, 0, T.Z_HAUS + T.HAUS_H), "TEMPLE", pulse(ta, 48.8, 55.5, 0.3, 0.3), 150, -40)
            if 51.7 < ta < 55.5 and hasattr(self, "licht_p"):
                q = cam.px(tuple(self.licht_p))
                if q:
                    for r_, al in ((22, 0.18), (14, 0.35), (8, 1.0)): o.dot((q[0], q[1]), r_, AMBER, al * pulse(ta, 51.7, 55.5, 0.2, 0.2))
            a = pulse(ta, 48.9, 55.5, 0.4, 0.4); x0, x1, y = 560, 1360, 930; xa, xb = 760, 1200; xf = 1100      # Leiste: wo liegen die Gewaender?
            o.plate((x0 - 60, y - 74, x1 + 60, y + 74), a * 0.88)
            o.line([(x0, y), (xa, y)], RED, 6.0, a); o.line([(xb, y), (x1, y)], (120, 132, 152), 2.0, a * 0.7); o.line([(xb, y), (x1, y)], RED, 6.0, a * ramp(ta, 52.95, 53.35))
            o.line([(xa, y), (mix(xa, xb, ramp(ta, 51.75, 53.0)), y)], AMBER, 6.0, a * ramp(ta, 51.7, 51.9))
            o.line([(xa, y - 14), (xa, y + 14)], TEXT, 3.0, a * ramp(ta, 48.9, 49.3)); o.text((xa, y + 24), "7 DAYS BEFORE", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 48.9, 49.3), "m", 2.0)
            o.line([(xf, y - 14), (xf, y + 14)], AMBER, 3.0, a * ramp(ta, 50.2, 50.6)); o.text((xf, y - 54), "FESTIVAL", "Inter-Bold.otf", 20, AMBER, a * ramp(ta, 50.2, 50.6), "m", 2.0)
            o.line([(xb, y - 14), (xb, y + 14)], TEXT, 3.0, a * ramp(ta, 52.95, 53.35)); o.text((xb, y + 24), "DAY AFTER", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 52.95, 53.35), "m", 2.0)
            o.text((x0 - 20, y - 54), "IN THE FORTRESS", "Inter-Bold.otf", 17, RED, a, "l", 1.5)
            xh = xa + (xf - xa) * 3.0 / 7.0; ah = a * ramp(ta, 52.0, 52.4)                                                  # dieser Montag: Tag 4 vor dem Fest – schon herausgegeben
            o.dot((xh, y), 7.0, TEXT, ah, outline=(4, 7, 14)); o.text((xh, y - 40), "THIS MONDAY", "Inter-Bold.otf", 15, TEXT, ah, "m", 1.5)
            o.text((1500, 1032), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, a * 0.6, "l", 0.3)
        if 63.1 <= ta < 66.1: self.platte(o, (tx, ty, tz + 3), "ANTONIA FORTRESS", pulse(ta, 63.2, 66.0, 0.25, 0.2), 150, -60, RED)
        if dunkel > 0:                                                                                                      # Karte Rom
            k = self.k2; a = dunkel; k.zeichne(o, a)
            pj = k.punkt(o, "jerusalem", a, RED, 8.0); o.text((pj[0] - 16, pj[1] + 14), "JUDAEA", "InterDisplay-Bold.otf", 30, TEXT, a, "r", 3.0)
            o.text((pj[0] - 16, pj[1] + 52), "ROMAN PROVINCE SINCE AD 6", "Inter-SemiBold.otf", 18, TEXT_DIM, a, "r", 1.5)
            pr = k.punkt(o, "rom", a * ramp(ta, 58.25, 58.65), RED, 9.0); o.text((pr[0] + 16, pr[1] - 40), "ROME", "InterDisplay-Bold.otf", 34, RED, a * ramp(ta, 58.25, 58.65), "l", 3.0)
            k.bogen(o, "rom", "jerusalem", ramp(ta, 57.6, 58.6), a, RED, 0.14, 4.0)
            if ta > 59.4:
                A_, B_ = np.array(pj), np.array(pr); M_ = (A_ + B_) / 2 + np.array([0, -0.14 * np.linalg.norm(B_ - A_)])
                for i in range(9):
                    s = (ta - 59.4) * 0.55 - i * 0.09
                    if 0 < s < 1: q = (1 - s) ** 2 * A_ + 2 * s * (1 - s) * M_ + s * s * B_; o.dot(tuple(q), 6.0, AMBER, a, outline=(60, 40, 10))
        if 60.75 <= ta < 63.1:
            self.platte(o, tuple(h.k_kopf + np.array([0, 0, 0.12])), "APPOINTED BY ROME'S GOVERNOR · AD 18", pulse(ta, 61.55, 63.05, 0.3, 0.2), 120, -80, RED, sub="Josephus, Antiquities 18.35", size=24)
        ka = pulse(ta, 72.2, 76.7, 0.5, 0.4)                                                                                # Aegypten
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, -24, 16); u = ramp(ta, 73.9, 75.9)
            k.bogen(o, "memphis", "sinai", min(1.0, u * 2), ka, AMBER, -0.25, 3.0, punkte=True)
            if u > 0.5: k.bogen(o, "sinai", "jerusalem", (u - 0.5) * 2, ka, AMBER, -0.30, 3.0, punkte=True)
            p = k._p(31.0, 28.6); o.text((p[0] - 16, p[1] + 8), "EGYPT", "Inter-Bold.otf", 20, TEXT, ka * ramp(ta, 75.75, 76.05), "r", 2.0)
            o.text((k.box[0] + 10, k.box[3] - 28), "route schematic", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.8, "l", 0.3)
        a = pulse(ta, 77.0, 81.9, 0.3, 0.5)
        if a > 0:
            o.plate((84, 76, 600, 196), a * 0.88); o.text((106, 88), "≈ 100,000", "InterDisplay-Bold.otf", 58, TEXT, a, "l", 2.0)
            o.text((108, 158), "PILGRIMS · MODERN ESTIMATE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        o.note(H.NOTE, pulse(ta, 3.0, 87.3, 0.8, 0.05) * (1 - dunkel))
        return R.end(o.im if o.used else None, bloom=0.45, thr=0.85, fade=ramp(t, -0.2, 0.6) * 0.8 + 0.2)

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
