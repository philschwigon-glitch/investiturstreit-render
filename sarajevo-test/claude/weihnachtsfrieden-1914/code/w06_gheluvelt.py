"""w06 · Gheluvelt (6:10,8–7:46,6): der Tag vor dem Kampf (das eigene Flugzeug beschossen) – die Feldkueche verirrt sich – Nachtmarsch auf brennende Doerfer zu,
Graeber am Weg – gegen 6 Uhr hinter einem Huegel im Nebel – der Satz des Kompaniefuehrers als Gelaendeschaubild – das Geruecht – Maschinengewehre in der
Windmuehle, Berufssoldaten im Tabakfeld – Wuerttemberger und Sachsen von hinten, Muetze gegen Pickelhaube – 349 Tote.
Zeiten = Sekunden der Aufnahme nach quellen/wortzeiten-178-614s.json; ta = t + A0. Schauplatz: gefecht.py (SCHEMATISCH)."""
import math
import numpy as np
from PIL import Image, ImageDraw
import drei, gemein as KG, gefecht
from drei import Overlay, ramp, AMBER, TEXT
from gefecht import hoehe, yr, spur, mischen, kamera

ROT, GRAU, KHAKI, HELL = KG.ROT_T, KG.FELDGRAU_T, KG.KHAKI_T, (206, 212, 224)
def auf(t, a, b, d=0.35): return ramp(t, a, a + d) * (1 - ramp(t, b - d, b))
def hz(x, y): return float(hoehe(x, y))

class Szene:
    name = "w06_gheluvelt"; A0 = 370.8; DUR = 95.8; out = "w06_gheluvelt.mp4"
    def __init__(self):
        self.R = R = drei.Renderer(); self.G = G = gefecht.Gefecht(R); self.kopf = {k: G.bueste(k) for k in "bep"}
        cx, cy, cz = G.lager_mitte
        self.k_a = [(370.8, (500.0, 0.0, 20.0, 2700.0, 0.0, 40.0, 38.0)), (373.3, (cx, cy + 30.0, cz + 32.0, 300.0, 0.0, 3.0, 38.0)), (375.6, (cx, cy + 6.0, cz + 9.0, 85.0, -6.0, -3.0, 38.0))]
        self.k_kue = [(378.0, (1700.0, -30.0, cz + 2.0, 95.0, 46.0, 9.0, 38.0)), (384.0, (1708.0, -22.0, cz + 2.0, 66.0, 50.0, 8.0, 38.0))]
        gx = gefecht.GRAB_X; gr = G.graeber[3]
        self.k_n = [(383.95, (gx + 25.0, float(yr(gx + 25.0)), hz(gx + 25.0, yr(gx + 25.0)) + 1.5, 70.0, -72.0, 5.0, 38.0)), (388.0, (gx + 16.0, float(yr(gx + 16.0)), hz(gx + 16.0, yr(gx + 16.0)) + 1.6, 44.0, -66.0, 4.5, 38.0)),
                    (391.3, (gx + 2.0, float(yr(gx)) - 5.0, hz(gx, yr(gx) - 5.0) + 1.0, 15.0, -42.0, 8.0, 38.0)), (394.95, (gr[0], gr[1], gr[2] - 0.45, 5.0, -28.0, 7.0, 38.0))]
        W = G.wenzl; mu = G.muehle; mo = G.muetze_ort
        self.k_h = [(394.95, (345.0, -70.0, hz(345, -70) + 0.5, 30.0, -48.0, 13.0, 38.0)), (397.6, (W[0], W[1], W[2], 10.0, -36.0, 11.0, 38.0)), (400.7, (W[0], W[1], W[2], 6.5, -26.0, 9.0, 38.0)),
                    (403.6, (150.0, -30.0, 22.0, 520.0, -10.0, 21.0, 38.0)), (408.6, (-40.0, -20.0, 20.0, 1000.0, 0.0, 20.0, 38.0)), (418.9, (-110.0, -20.0, 20.0, 930.0, 5.0, 19.0, 38.0)),
                    (421.6, (342.0, -80.0, hz(342, -80) + 0.6, 38.0, 18.0, 12.0, 38.0)), (425.9, (344.0, -98.0, hz(344, -98) + 0.5, 9.0, 28.0, 9.0, 38.0)), (427.7, (338.0, -95.0, hz(338, -95) + 1.0, 15.0, 16.0, 9.0, 38.0)),
                    (428.9, (60.0, 20.0, 75.0, 120.0, 8.0, 2.0, 38.0)), (430.6, (mu[0], mu[1], mu[2], 60.0, 8.0, 2.0, 38.0)), (432.9, (mu[0], mu[1], mu[2], 48.0, 14.0, 3.0, 38.0)),
                    (434.7, (-212.0, -58.0, hz(-212, -58) + 0.6, 18.0, 55.0, 13.0, 38.0)), (438.2, (-203.0, -58.0, hz(-203, -58) + 0.8, 24.0, 72.0, 8.0, 38.0)), (439.9, (100.0, -40.0, 80.0, 120.0, 40.0, 3.0, 38.0)),
                    (441.6, (402.0, -70.0, hz(402, -70) + 1.3, 30.0, 5.0, 9.0, 38.0)), (444.6, (396.0, -70.0, hz(396, -70) + 1.4, 22.0, -22.0, 8.0, 38.0)), (447.2, (374.0, -66.0, hz(374, -66) + 1.5, 17.0, -58.0, 9.0, 38.0)),
                    (451.4, (368.0, -64.0, hz(368, -64) + 1.5, 20.0, -52.0, 10.0, 38.0)), (452.4, (348.0, -60.0, hz(348, -60) + 1.5, 46.0, -40.0, 15.0, 38.0)), (453.8, (340.0, -55.0, hz(340, -55) + 1.5, 54.0, -36.0, 17.0, 38.0)),
                    (456.8, (290.0, -30.0, hz(290, -30), 280.0, -20.0, 33.0, 38.0)), (466.6, (mo[0], mo[1], mo[2] + 0.1, 7.0, -8.0, 12.0, 38.0))]

    def cam(self, ta):
        G = self.G
        if ta < 383.95:
            v = spur(self.k_a, ta); u = ramp(ta, 375.6, 377.5)
            if u > 0: p = G.flug_ort(ta); v = mischen(v, (p[0], p[1], p[2], 24.0, 14.0, -28.0, 38.0), u)
            u = ramp(ta, 378.2, 380.6)
            if u > 0: v = mischen(v, spur(self.k_kue, ta), u)
            return kamera(v)
        return kamera(spur(self.k_n if ta < 394.95 else self.k_h, ta))

    def karten(self, o, ta):
        """Gegenueberstellung der Kopfbedeckungen (447,0–451,5)."""
        a = auf(ta, 446.9, 451.6, 0.4)
        if a <= 0.004: return
        QS = drei.QS; o.plate((-10, -10, 1930, 1090), 0.5 * a, border=(10, 15, 25), radius=0); nb = ramp(ta, 448.7, 449.4)
        for (key, x, t0, t1, col, t2, vernebelt) in (("b", 250, "ROUND GRAY CAP", "THE BAVARIAN RESERVISTS", AMBER, 447.0, True), ("e", 700, "BRITISH CAP", "BRITISH INFANTRY", KHAKI, 448.1, True), ("p", 1310, "SPIKED HELMET", "GERMAN INFANTRY", GRAU, 449.8, False)):
            b = a * ramp(ta, t2, t2 + 0.35)
            if b <= 0.004: continue
            klar, neb = self.kopf[key]; im = Image.blend(klar, neb, nb) if vernebelt and nb > 0 else klar.copy(); im.putalpha(int(round(255 * b)))
            o.plate((x - 14, 236, x + 374, 720), b, border=col); o.im.alpha_composite(im, (int(x * QS), int(250 * QS))); o.used = True
            o.text((x + 180, 628), t0, "Inter-Bold.otf", 30, col, b, "m", 2.0, shadow=False); o.text((x + 180, 674), t1, "Inter-Medium.otf", 19, TEXT, b, "m", 1.0, shadow=False)
        b = a * ramp(ta, 448.7, 449.2); o.text((655, 390), "≈", "Inter-Bold.otf", 70, ROT, b, "m", 0.0); o.text((655, 480), "IN FOG", "Inter-Bold.otf", 18, ROT, b, "m", 1.5)

    # ------------------------------------------------------------------------------------------------ Bild
    def frame(self, t):
        ta = t + self.A0; R, G = self.R, self.G; cam = self.cam(ta)
        pf = (345.0 - float(np.interp(ta, [410.8, 411.6, 412.0, 414.5, 414.9, 415.8, 416.1, 416.9], [345.0, 200.0, 170.0, -80.0, -95.0, -290.0, -300.0, -440.0]))) / 800.0; pa = ramp(ta, 410.6, 410.9) * (1 - ramp(ta, 418.7, 419.3))
        G.bild(cam, ta, pfeil=pf, pfeil_a=pa); o = Overlay(cam)
        # ---- 370,8–378,9 Vortag: Flugzeug
        if ta < 384.0:
            KG.schild(o, G.dorf, "GHELUVELT", auf(ta, 370.95, 373.3), -80, -70, 28, TEXT, sub="EAST OF YPRES")
            KG.schild(o, (G.lager_mitte[0], G.lager_mitte[1], G.lager_mitte[2] + 2.0), "THE REGIMENT", auf(ta, 373.5, 375.7), -90, -80, 28, AMBER)
            KG.tafel(o, "THE DAY BEFORE", None, auf(ta, 371.1, 376.8)); KG.tafel(o, "A GERMAN PLANE", None, auf(ta, 377.15, 378.9, 0.3))
            if ta > 379.5: p, _ = G.kueche_ort(ta); KG.schild(o, (p[0], p[1], p[2] + 2.9), "FIELD KITCHEN", auf(ta, 380.0, 383.5), 80, -80, 28, TEXT, sub="LOST")
        # ---- 384–394,9 Nachtmarsch, Graeber
        elif ta < 394.95:
            KG.tafel(o, "4 HOURS", "NIGHT MARCH", auf(ta, 386.0, 390.2)); g = G.graeber[3]; KG.schild(o, g, "FRESH GRAVES", auf(ta, 391.5, 394.4), 90, -90, 26, TEXT)
        else:
            # ---- 395–401 hinter dem Huegel, Nebel
            KG.tafel(o, "AROUND 6 A.M.", None, auf(ta, 395.3, 397.6)); KG.tafel(o, "FOG", "VISIBILITY UNDER 40 M", auf(ta, 397.8, 401.3))
            KG.schild(o, G.wenzl, "WENZL", auf(ta, 396.2, 400.9), 110, -90, 28, AMBER)
            # ---- 401,7–419 Schaubild
            KG.schild(o, (345.0, -20.0, hz(345, -20) + 2.0), "THE REGIMENT", auf(ta, 404.0, 408.9), 80, -90, 28, AMBER)
            KG.tafel(o, "THE ORDER", "ONE SENTENCE", auf(ta, 406.9, 417.2), farbe=ROT); KG.tafel(o, "“HURRAH”", None, auf(ta, 417.4, 419.3, 0.3), farbe=ROT)
            if pa > 0.01:
                p0, p1 = cam.px(G.pfeil_spitze(pf)), cam.px(G.pfeil_spitze(pf, 14.0))
                if p0 and p1 and pf > 0.004:
                    d = np.array((p0[0] - p1[0], p0[1] - p1[1])); d /= max(1e-6, np.linalg.norm(d)); n = np.array((-d[1], d[0])); c = np.array(p0[:2]); QS = drei.QS; lay = o._layer()
                    ImageDraw.Draw(lay).polygon([tuple((c + d * 22) * QS), tuple((c - d * 6 + n * 13) * QS), tuple((c - d * 6 - n * 13) * QS)], fill=(*AMBER, int(255 * pa))); o.im.alpha_composite(lay); o.used = True
                for (x, s_, t0, t1, dz, dy) in ((258.0, "HILL", 411.0, 412.05, 3.0, -90), (5.0, "HOLLOW", 412.15, 414.95, 3.0, -110), (-190.0, "SLOPE", 415.05, 416.2, 3.0, -100), (-440.0, "VILLAGE", 416.3, 419.2, 9.0, -100)):
                    a = ramp(ta, t0, t0 + 0.3) * (1 - 0.45 * ramp(ta, t1, t1 + 0.3)) * (1 - ramp(ta, 418.7, 419.2)); KG.schild(o, (x, G.pfeil_y, hz(x, G.pfeil_y) + dz), s_, a, 0 if s_ != "VILLAGE" else 30, dy, 30, AMBER, sub="HEDGES · FARMYARDS" if s_ == "HOLLOW" else None)
            # ---- 419,7–425,5 Geruecht
            a = auf(ta, 419.9, 425.8)
            if a > 0: KG.tafel(o, "THE RUMOUR", "“THE ENGLISH ARE OUT OF AMMUNITION”" if ta >= 423.6 else "GOING ROUND THE REGIMENT", a * (1 - auf(ta, 423.3, 423.9, 0.3)), farbe=TEXT, breite=560)
            # ---- 430–438 Muehle, Tabakfeld
            KG.schild(o, G.luken[1], "MACHINE GUNS", auf(ta, 430.7, 433.1), 90, -110, 28, ROT, sub="IN THE WINDMILL")
            KG.schild(o, (G.briten[4][0] - 1.5, G.briten[4][1], G.briten[4][2] + 0.4), "BRITISH REGULARS", auf(ta, 434.4, 438.3), -80, -150, 28, KHAKI, sub="IN A TOBACCO FIELD")
            # ---- 438,7–453,5 die eigenen von hinten
            if 441.0 < ta < 446.5: x, y, z, _, _, _ = G.stand(G.P, ta); KG.schild(o, (float(x[8]), float(y[8]), float(z[8]) + 1.9), "TROOPS FROM WÜRTTEMBERG AND SAXONY", auf(ta, 441.8, 445.8), 70, -110, 26, GRAU, sub="SPIKED HELMETS")
            self.karten(o, ta); KG.tafel(o, "FRIENDLY FIRE", None, auf(ta, 452.0, 454.2, 0.3), farbe=ROT)
            # ---- 454,4–466,6 Abend
            a = auf(ta, 455.4, 459.2, 0.4)
            if a > 0: o.text((960, 150), "349", "Inter-Bold.otf", 190, AMBER, a, "m", 4.0); o.text((960, 372), "DEAD", "Inter-Bold.otf", 40, TEXT, a, "m", 10.0)
            KG.tafel(o, "349 DEAD", "16TH BAVARIAN RESERVE INFANTRY REGIMENT", auf(ta, 459.4, 466.4))
        fade = ramp(ta, 370.8, 371.1) * (1 - ramp(ta, 466.3, 466.6)) * (1.0 - max(0.0, 1.0 - abs(ta - 383.95) / 0.35))
        return R.end(o.im if o.used else None, bloom=0.45, thr=1.0, vig=0.35, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
