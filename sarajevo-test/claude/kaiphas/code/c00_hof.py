"""c00 – Der Hof am Montagmorgen (0:00–1:27,3). Erster Baustein / Pruefvideo.
Zeiten = Sekunden der Aufnahme. Wortanfaenge GESCHAETZT aus der Mitschrift des Nutzers (werkzeug/wortzeiten.py, etwa +-0,2 s):
# Monday 0.00 | temple 1.59 | Jerusalem 2.20 | court 3.54 | packed 4.27 | pilgrims 6.67 | Egypt 9.32 | Syria 10.35 | Rome 11.32 | four 12.70 |
# Passover 13.77 | edge 15.58 | man 16.98 | Caiaphas 20.13 | high priest 21.33 | isn't looking 25.31 | looking up 27.30 | roofs 28.31 |
# all around 30.23 | soldiers 32.44 | armed 33.50 | robes 39.26 | vestments 41.25 | aren't kept 42.67 | locked 45.39 | Roman fortress 46.38 |
# corner 47.47 | seven 48.87 | festival 50.23 | collect 52.12 | after 52.77 | hands 54.36 | back 55.00 | belongs 57.87 | Rome 58.55 |
# Rome takes 59.23 | taxes 60.25 | Rome decides 60.83 | high priest 62.58 | Rome decides 63.31 | dressed 65.54 | city 66.86 | Passover 70.87 |
# festival 71.89 | freed 73.93 | slavery 74.98 | Egypt 76.20 | 100,000 76.90 | singing 79.97 | freedom 81.04 | soldiers 82.50 | above 85.87 | heads 86.64
Quellen: Josephus, Ant. 18,90-95 (Gewaender in der Antonia); Bell. 2,224 (Posten auf den Hallen); siehe quellen/faktencheck.md."""
import math, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drei import *
import innen as I
import tempel as T
import hof as H
from karte import Karte
from woche import wochenstrahl

A0, A1 = 0.0, 87.3
KX, KY = T.KAIPHAS


def cam_von(eye, ziel, fov=38.0):
    e, z = np.asarray(eye, float), np.asarray(ziel, float); d = z - e; L = float(np.linalg.norm(d))
    return Cam(z, L, math.degrees(math.atan2(d[0], d[1])), math.degrees(math.asin(-d[2] / L)), fov)


def cam_weg(K, t):
    """K: [(zeit, auge, ziel, fov)] – weiche Fahrt; zwei Schluessel zur selben Zeit = Schnitt."""
    if t <= K[0][0]: return cam_von(*K[0][1:])
    for a, b in zip(K, K[1:]):
        if a[0] <= t < b[0]:
            u = ease((t - a[0]) / (b[0] - a[0])); m = lambda p, q: tuple(mix(x, y, u) for x, y in zip(p, q))
            return cam_von(m(a[1], b[1]), m(a[2], b[2]), mix(a[3], b[3], u))
    return cam_von(*K[-1][1:])


class Szene:
    name, out, DUR = "c00-hof", "probe-hof.mp4", A1 - A0

    def __init__(self):
        self.R = R = Renderer(); self.h = h = H.Hof(R)
        tx, ty, tz = T.TURM
        g = Geo(); I.rbox(g, (tx - 1.6, ty - 1.0, 30.0), (tx + 1.6, ty + 1.0, 31.6), (0.95, 0.66, 0.22), 0.12, 1.4); g.box((tx - 1.75, ty - 1.15, 31.5), (tx + 1.75, ty + 1.15, 31.9), (0.80, 0.52, 0.16), 1.0)
        self.truhe = R.mesh(g)                                                       # Truhe mit den Gewaendern (Sinnbild; uebergross, damit sie im Turm zu sehen ist)
        # Weg der Gewaender: Turm -> Treppe -> um den inneren Bezirk -> Osttor -> Heiligtum (Verlauf angenommen)
        W = [(tx, ty, 30.8), (tx - 14, ty - 4, 14.0), (T.ANT[1] - 22, T.ANT[2] - 16, 1.2), (60, 150, 1.2), (T.SOREG[1] + 10, T.TYM + 30, 1.2), (T.SOREG[1] + 10, T.TYM, 1.2), (T.FX1, T.TYM, 3.0), (T.TX1, T.TYM, 4.5), (T.HAUS_X1 + 6, T.TYM, 5.5)]
        P = [np.array(W[0])]
        for a, b in zip(W, W[1:]): P += [np.array(a) + (np.array(b) - np.array(a)) * u for u in np.linspace(0, 1, 14)[1:]]
        self.weg = R.lines(np.array(P, np.float32)); self.weg_p = np.array(P)
        # rote Linie entlang der Dachkanten (Posten in der Totale als EINE Linie – Rom)
        z = T.DZ + 1.0; xi = T.PX - T.HT + 1.3; ys, yn = -T.PY + T.ST - 1.3, T.PY - T.HT + 1.3
        self.dachlinie = R.lines([np.array([(-xi, ys, T.SH_S + 1.0), (-xi, ys, z), (-xi, yn, z), (xi, yn, z), (xi, ys, z), (xi, ys, T.SH_S + 1.0), (-xi, ys, T.SH_S + 1.0)], np.float32)])
        self.k1 = Karte((1236, 110, 1824, 470), 8.0, 42.0, 25.0, 46.0)               # Herkunft der Pilger / Aegypten
        self.k2 = Karte((440, 190, 1480, 800), 5.0, 43.0, 25.0, 47.5)                # Rom

    # Schnittfolge: (Beginn, Name)
    def cam(self, t):
        hK = (KX, KY, 1.25); S = T.SH_S; z = T.DZ
        if t < 6.6:        # 1 Totale von Suedosten, der Hof ist voll
            return cam_weg([(0.0, (330, -470, 230), (-10, -70, 0), 38), (6.6, (250, -400, 150), (-20, -70, 4), 38)], t)
        if t < 15.2:       # 2 ueber den Koepfen der Menge, Blick zum Tempelhaus
            return cam_weg([(6.6, (40, -196, 4.2), (-30, 20, 22), 44), (15.2, (26, -168, 3.6), (-40, 30, 24), 44)], t)
        if t < 27.1:       # 3 Kaiphas am Rand, vor der Westhalle
            return cam_weg([(15.2, (KX + 30, KY - 13, 5.5), (KX, KY, 1.6), 36), (19.6, (KX + 8.2, KY - 4.6, 1.75), hK, 36), (27.1, (KX + 7.0, KY - 5.6, 1.70), hK, 36)], t)
        if t < 30.2:       # 4a sein Blick: hinauf zum Dach der Koeniglichen Halle
            return cam_weg([(27.1, (KX + 16, KY - 6, 1.9), (KX - 2, KY + 14, 5.0), 40), (30.2, (KX + 15, KY - 4, 2.1), (-136.3, KY + 22, z + 1.0), 30)], t)
        if t < 33.45:      # 4b ringsum: Totale, die Posten als rote Linie
            return cam_weg([(30.2, (-320, -360, 170), (0, -30, 8), 40), (33.45, (-300, -390, 150), (0, -30, 8), 40)], t)
        if t < 36.55:      # 4c auf dem Dach: drei Posten, unten die Menge
            return cam_weg([(33.45, (-139.2, -92.5, z + 2.1), (-135.6, -112, z + 1.0), 42), (36.55, (-139.6, -94.5, z + 2.3), (-135.2, -113, z + 0.8), 42)], t)
        if t < 42.67:      # 5 das Gewand, nah
            return cam_weg([(36.55, (KX + 2.9, KY - 1.0, 1.5), (KX, KY, 1.12), 42), (42.67, (KX + 2.5, KY - 1.7, 1.45), (KX, KY, 1.12), 42)], t)
        if t < 48.75:      # 6 hinauf und zur Nordwestecke: die Burg
            return cam_weg([(42.67, (KX + 12, KY - 10, 6), (KX - 2, KY + 30, 4), 40), (45.2, (40, -60, 120), (-70, 200, 10), 40), (48.75, (20, 90, 92), (T.TURM[0], T.TURM[1], 24), 38)], t)
        if t < 55.6:       # 7 Weg der Gewaender: sieben Tage vorher heraus, danach zurueck
            return cam_weg([(48.75, (190, -120, 330), (-5, 110, 0), 38), (55.6, (175, -100, 315), (-10, 115, 0), 38)], t)
        if t < 60.75:      # 8 Karte: gehoert Rom
            return cam_weg([(55.6, (-330, -420, 480), (0, 0, 0), 38), (60.75, (-380, -470, 560), (0, 0, 0), 38)], t)
        if t < 63.1:       # 9 wer Hoherpriester wird
            return cam_weg([(60.75, (KX + 2.9, KY - 1.9, 1.75), (KX, KY, 1.30), 42), (63.1, (KX + 2.7, KY - 2.3, 1.7), (KX, KY, 1.30), 42)], t)
        if t < 66.1:       # 10 wann er sich ankleiden darf: Truhe im Turm
            return cam_weg([(63.1, (10, 215, 46), (T.TURM[0], T.TURM[1], 31), 36), (66.1, (2, 219, 44), (T.TURM[0], T.TURM[1], 31), 36)], t)
        if t < 76.8:       # 11/12 die Stadt von Westen, sinkt zum Hof
            return cam_weg([(66.1, (-1150, -620, 420), (-80, -40, 0), 38), (71.6, (-900, -520, 330), (-60, -40, 0), 38), (76.8, (-620, -430, 230), (-40, -60, 0), 38)], t)
        # 13 in der Menge – dann hinauf: die Posten ueber den Koepfen
        return cam_weg([(76.8, (-70, -122, 2.05), (-118, -116, 1.9), 46), (81.9, (-76, -121, 2.0), (-122, -116, 2.2), 46), (85.2, (-86, -119.5, 1.95), (-135.5, -116, z + 0.6), 36), (87.3, (-88, -119.3, 1.95), (-135.5, -116, z + 0.8), 28)], t)

    def frame(self, t):
        R, h = self.R, self.h; ta = A0 + t; cam = self.cam(ta)
        nah = 15.2 <= ta < 27.1 or 36.55 <= ta < 42.67 or 60.75 <= ta < 63.1
        blick = ramp(ta, 27.1, 28.4) if ta < 36.55 else (0.0 if ta < 76.8 else ramp(ta, 82.3, 84.0))
        if 27.1 <= ta < 30.2: blick = max(blick, ramp(ta, 27.1, 27.9))
        if 15.2 <= ta < 27.1: blick = 0.5 * ramp(ta, 25.4, 27.1)
        gk = pulse(ta, 20.1, 22.6, 0.3, 0.8) + pulse(ta, 39.2, 42.5, 0.3, 0.8) * 0.8
        gkr = pulse(ta, 60.8, 63.3, 0.25, 0.3)
        gp = (pulse(ta, 32.4, 36.6, 0.35, 0.3) if ta < 40 else pulse(ta, 82.5, 88.5, 0.5, 0.3))
        ga = pulse(ta, 46.35, 55.6, 0.4, 0.5) + pulse(ta, 63.3, 66.3, 0.3, 0.3)
        aa = 1.0 - 0.62 * (pulse(ta, 46.9, 55.7, 0.7, 0.3) if ta < 60 else pulse(ta, 63.0, 66.2, 0.1, 0.1))
        karte_dunkel = pulse(ta, 55.8, 60.85, 0.5, 0.1)
        h.licht(cam, 1.0 - 0.55 * karte_dunkel)
        R.hide = 1.6 if nah else (1.1 if ta >= 76.8 else 0.0)
        R.begin(cam, fog=0.9 / max(cam.dist * 9.0, 2600.0))
        h.draw(cam, ta, blick=blick, glut_kaiphas=gk, glut_posten=gp, glut_antonia=ga, antonia_alpha=aa, glut_k_rot=gkr * 0.4)
        R.hide = 0.0
        # Truhe im Turm (leuchtet durch die durchscheinende Burg)
        if aa < 0.99:
            rot = ta > 60; R.draw(self.truhe, emis=1.6, lit=0.3, tint=((1.0, 0.25, 0.15, 0.55) if rot else (0, 0, 0, 0)))
        # Weg der Gewaender
        if 50.5 <= ta < 55.6:
            hin = ramp(ta, 51.4, 52.75); rueck = ramp(ta, 54.2, 55.3)
            R.line(self.weg, AMBER, 3.5, pulse(ta, 51.3, 55.55, 0.2, 0.25), 2.2, to=max(0.001, hin - rueck), depth=False, dash=0.0)
            u = hin - rueck; k = min(len(self.weg_p) - 1, max(0, int(round(u * (len(self.weg_p) - 1)))))
            self.licht_p = self.weg_p[k]
        # rote Dachlinie in den Totalen
        if cam.dist > 160 and gp > 0: R.line(self.dachlinie, RED, 3.0, gp, 2.4, depth=False)

        # ------------------------------------------------------------------------------------------ Schrift
        o = Overlay(cam)
        a = pulse(ta, 1.5, 6.4, 0.5, 0.4)
        o.text((96, 88), "JERUSALEM", "InterDisplay-Bold.otf", 46, TEXT, pulse(ta, 2.1, 6.4, 0.4, 0.4), "l", 4.0)
        o.text((98, 146), "THE TEMPLE · AROUND AD 30", "Inter-SemiBold.otf", 22, TEXT_DIM, a, "l", 2.5)
        # Herkunft der Pilger
        ka = pulse(ta, 8.7, 12.6, 0.5, 0.5)
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, 8, 16)
            for ort, name, tw, dx, dy in (("alexandria", "EGYPT", 9.3, -14, 14), ("antiochia", "SYRIA", 10.35, 12, -22), ("rom", "ROME", 11.3, 12, -22)):
                k.bogen(o, ort, "jerusalem", ramp(ta, tw, tw + 0.8), ka, AMBER, 0.16 if ort != "antiochia" else -0.35, 3.0)
                p = k._p(*__import__("karte").ORTE[ort]); o.text((p[0] + dx, p[1] + dy), name, "Inter-Bold.otf", 18, TEXT, ka * ramp(ta, tw, tw + 0.3), "l" if dx > 0 else "r", 2.0)
        # Woche
        wochenstrahl(o, ta, 12.5, 18.6, 0.3, [(4.75, "PASSOVER", 13.75, AMBER)])
        wochenstrahl(o, ta, 68.9, 76.6, 0.3, [(4.75, "PASSOVER", 70.8, AMBER)])
        # Kaiphas
        if 15.2 <= ta < 27.1:
            p = h.k_teile["turban"][:3] + np.array([0, 0, 0.20])
            o.tag(tuple(p), "CAIAPHAS", pulse(ta, 20.1, 26.9, 0.35, 0.4), 120, -90, 40, TEXT, sub="HIGH PRIEST · AD 18 – 36/37", fnt="InterDisplay-Bold.otf", spacing=2.5)
        if 36.55 <= ta < 42.67:
            for key, name, tw, dx, dy in (("turban", "TURBAN · GOLD PLATE", 40.7, 150, -50), ("schild", "BREASTPLATE · 12 STONES", 41.2, 170, -10), ("efod", "EPHOD", 41.75, -170, 40)):
                self.platte(o, tuple(h.k_teile[key][:3]), name, pulse(ta, tw, 42.6, 0.3, 0.25), dx, dy)
        if 60.75 <= ta < 63.1:
            p = h.k_teile["turban"][:3] + np.array([0, 0, 0.20])
            self.platte(o, tuple(p), "APPOINTED BY ROME'S GOVERNOR · AD 18", pulse(ta, 61.0, 63.05, 0.3, 0.2), 130, -70, RED)
        # Burg
        tx, ty, tz = T.TURM
        if 44.0 <= ta < 48.75: self.platte(o, (tx, ty, tz + 4), "ANTONIA FORTRESS", pulse(ta, 46.4, 48.7, 0.3, 0.2), 150, -60, RED, sub="ROMAN GARRISON")
        if 48.75 <= ta < 55.6:
            self.platte(o, (tx, ty, tz + 4), "ANTONIA", pulse(ta, 48.8, 55.5, 0.3, 0.3), -150, -40, RED)
            self.platte(o, (T.HAUS_X1, T.TYM, 60), "TEMPLE", pulse(ta, 48.8, 55.5, 0.3, 0.3), 140, -40)
            if 51.3 < ta < 55.5 and hasattr(self, "licht_p"):
                q = cam.px(tuple(self.licht_p))
                if q:
                    for r_, al in ((22, 0.18), (14, 0.35), (8, 1.0)): o.dot((q[0], q[1]), r_, AMBER, al * pulse(ta, 51.3, 55.5, 0.2, 0.2))
            # Festleiste: wo liegen die Gewaender?
            a = pulse(ta, 48.9, 55.5, 0.4, 0.4); x0, x1, y = 600, 1320, 930; xa, xb = 820, 1150
            o.plate((x0 - 60, y - 70, x1 + 60, y + 70), a * 0.85)
            o.line([(x0, y), (xa, y)], RED, 6.0, a); o.line([(xb, y), (x1, y)], RED, 6.0, a * ramp(ta, 52.7, 53.2)); o.line([(xb, y), (x1, y)], (120, 132, 152), 2.0, a * 0.7)
            o.line([(xa, y), (mix(xa, xb, ramp(ta, 51.4, 53.2)), y)], AMBER, 6.0, a * ramp(ta, 51.3, 51.6))
            o.line([(xa, y - 14), (xa, y + 14)], TEXT, 3.0, a * ramp(ta, 48.9, 49.3)); o.text((xa, y + 24), "7 DAYS BEFORE", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 48.9, 49.3), "m", 2.0)
            xf = (xa + xb) / 2 + 40
            o.line([(xf, y - 14), (xf, y + 14)], AMBER, 3.0, a * ramp(ta, 50.2, 50.6)); o.text((xf, y - 52), "FESTIVAL", "Inter-Bold.otf", 20, AMBER, a * ramp(ta, 50.2, 50.6), "m", 2.0)
            o.line([(xb, y - 14), (xb, y + 14)], TEXT, 3.0, a * ramp(ta, 52.8, 53.2)); o.text((xb, y + 24), "DAY AFTER", "Inter-Bold.otf", 20, TEXT, a * ramp(ta, 52.8, 53.2), "m", 2.0)
            o.text((x0 - 20, y - 52), "IN THE FORTRESS", "Inter-Bold.otf", 17, RED, a, "l", 1.5)
            o.text((1500, 1032), "Josephus, Antiquities 18.90–95", "Inter-Medium.otf", 20, TEXT, a * 0.6, "l", 0.3)
        if 63.1 <= ta < 66.1: self.platte(o, (tx, ty, tz + 4), "ANTONIA FORTRESS", pulse(ta, 63.2, 66.0, 0.25, 0.2), 150, -60, RED)
        # Karte Rom
        if karte_dunkel > 0:
            k = self.k2; a = karte_dunkel; k.zeichne(o, a)
            pj = k.punkt(o, "jerusalem", a, RED, 8.0); o.text((pj[0] - 16, pj[1] + 14), "JUDAEA", "InterDisplay-Bold.otf", 30, TEXT, a, "r", 3.0)
            o.text((pj[0] - 16, pj[1] + 52), "ROMAN PROVINCE SINCE AD 6", "Inter-SemiBold.otf", 18, TEXT_DIM, a, "r", 1.5)
            pr = k.punkt(o, "rom", a * ramp(ta, 58.4, 58.8), RED, 9.0); o.text((pr[0] + 16, pr[1] - 40), "ROME", "InterDisplay-Bold.otf", 34, RED, a * ramp(ta, 58.4, 58.8), "l", 3.0)
            k.bogen(o, "rom", "jerusalem", ramp(ta, 57.8, 58.9), a, RED, 0.14, 4.0)
            if ta > 59.2:                                                            # Steuern: Muenzen wandern nach Rom
                A_, B_ = np.array(pj), np.array(pr); M_ = (A_ + B_) / 2 + np.array([0, -0.14 * np.linalg.norm(B_ - A_)])
                for i in range(9):
                    s = ((ta - 59.2) * 0.55 - i * 0.09)
                    if 0 < s < 1:
                        q = (1 - s) ** 2 * A_ + 2 * s * (1 - s) * M_ + s * s * B_; o.dot(tuple(q), 6.0, AMBER, a, outline=(60, 40, 10))
        # Aegypten
        ka = pulse(ta, 72.2, 76.7, 0.5, 0.4)
        if ka > 0:
            k = self.k1; k.zeichne(o, ka); k.punkt(o, "jerusalem", ka, AMBER, 6.5, "JERUSALEM", 12, -24, 16)
            u = ramp(ta, 73.9, 76.2)
            k.bogen(o, "memphis", "sinai", min(1.0, u * 2), ka, AMBER, -0.25, 3.0, punkte=True)
            if u > 0.5: k.bogen(o, "sinai", "jerusalem", (u - 0.5) * 2, ka, AMBER, -0.30, 3.0, punkte=True)
            p = k._p(31.0, 28.6); o.text((p[0] - 16, p[1] + 8), "EGYPT", "Inter-Bold.otf", 20, TEXT, ka * ramp(ta, 74.9, 75.3), "r", 2.0)
            o.text((k.box[0] + 10, k.box[3] - 28), "route schematic", "Inter-Medium.otf", 15, TEXT_DIM, ka * 0.8, "l", 0.3)
        # 100.000
        a = pulse(ta, 76.9, 81.9, 0.3, 0.5)
        if a > 0:
            o.plate((84, 76, 560, 196), a * 0.85)
            o.text((106, 88), "≈ 100,000", "InterDisplay-Bold.otf", 58, TEXT, a, "l", 2.0); o.text((108, 158), "PILGRIMS · ESTIMATE", "Inter-SemiBold.otf", 20, TEXT_DIM, a, "l", 2.5)
        o.note(H.NOTE, pulse(ta, 3.0, 87.3, 0.8, 0.05) * (1 - karte_dunkel))
        return R.end(o.im if o.used else None, bloom=0.75, thr=0.80, fade=ramp(t, -0.2, 0.5) * 0.75 + 0.25)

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
