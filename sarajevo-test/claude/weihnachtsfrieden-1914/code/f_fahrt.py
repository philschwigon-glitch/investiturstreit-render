"""Block F · die Fahrt an die Front (3:21,6–5:04,2) in der Machart Vogelperspektive + Lupen: Verladung bei Nacht am Bahnhof Lager Lechfeld (Lupe: Aepfel fuer Wenzl) –
Rhein bei Ruedesheim (Lupen: die singenden Fenster; der Mann aus der 1. Kompanie) – vor Aachen (Lupe: die Gefangenen am Nachbargleis) – Belgien bei Nacht – Loewen – Lille.
Orte der Fahrt aus reise.py (Zug, Denkmal, Ruinen, Boersenhof), Umgebung aus umland.py; Karten, Zeitstrahl, Noten, Blaetter aus w03_fahrt. Anschluss: e_lechfeld (bis 201,6) davor, w04_befehl (ab 304,2) danach."""
import math
import numpy as np
from PIL import Image
import drei, gemein as KG, reise, innen as I, lechfeld as LF, leben as LB, verladen as VL, umland as UM, abteil, w03_fahrt as W3
from drei import Cam, Overlay, ramp, ease, AMBER, TEXT
from w03_fahrt import auf, versetzt, ROT, KHAKI

def quad(a):
    h, w = a.shape[:2]; return Image.fromarray(a[:, (w - h) // 2:(w - h) // 2 + h])

class Szene(W3.Szene):
    name = "f_fahrt"; A0 = 201.6; DUR = 102.6; out = "f_fahrt.mp4"
    def __init__(self):
        super().__init__(); R = self.R; self.L = LF.Lechfeld(R); self.V = VL.Verladen(self.L); self.U = {}; self.AB = abteil.Abteil(R)
        v = self.V; self.k_v = [(201.6, (v.xt + 8.0, 500.0, 0.0, 250.0, 262.0, 42.0, 38.0)), (206.2, (v.xt + 6.0, 498.0, 0.0, 112.0, 268.0, 35.0, 36.0)), (213.3, (v.xt + 6.0, 494.0, 0.0, 96.0, 274.0, 33.0, 36.0))]
        self.c_apfel = KG.lupencam((v.wenzl[0] + 0.4, v.wenzl[1], 0.0), 348.0, 6.0, 4.4, 1.05, 24.0)
        self.k_a2 = [(244.5, (0.0, -2.5, 0.0, 420.0, 24.0, 60.0, 38.0)), (248.5, (0.0, -2.5, 0.0, 120.0, 22.0, 38.0, 36.0)), (260.7, (-4.0, -2.5, 0.0, 84.0, 16.0, 34.0, 36.0))]                # bezogen auf Wenzls Fenster
        self.k_w2 = [(271.5, (0.0, 20.0, 0.0, 420.0, 6.0, 60.0, 38.0)), (276.0, (0.0, 18.0, 0.0, 190.0, 8.0, 40.0, 36.0)), (289.8, (4.0, 14.0, 0.0, 120.0, 14.0, 35.0, 36.0))]
        self.k_i2 = [(289.5, (0.0, -6.0, 0.0, 330.0, 6.0, 58.0, 38.0)), (294.0, (0.0, -6.0, 0.0, 120.0, 8.0, 46.0, 36.0)), (298.8, (0.0, -4.0, 0.0, 100.0, 5.0, 44.0, 36.0)), (304.4, (0.0, 70.0, 16.0, 180.0, 0.0, 7.0, 38.0))]   # am Ende hebt sich der Blick nach Norden
    def um(self, art):
        if art not in self.U:
            R = self.R
            if art == "aachen": self.U[art] = UM.land(R, 7, -880, 880, 26.0)
            elif art == "belg": self.U[art] = UM.land(R, 9, -420, 420, 22.0, kanal=0.0, nacht=True, ruinen=0.35, yg=(-290, 290))
            elif art == "loewen": self.U[art] = UM.land(R, 13, -420, 420, 16.0, nacht=True, ruinen=0.6, yg=(-290, 290), verbot=(-10.0, 135.0))
            else: self.U[art] = UM.stadt(R, 11)
        return self.U[art]
    L_ = dict(apfel=(206.3, 209.7), sing=(219.2, 222.9), mann=(223.6, 242.0), pow=(250.3, 259.9), gewehr=(262.6, 266.4), strick=(285.4, 289.2), schlaf=(293.6, 298.6))
    def le(self, n, t): a, b = self.L_[n]; return ramp(t, a, a + 0.5) * (1 - ramp(t, b - 0.4, b))

    def frame(self, t):
        ta = t + self.A0; R, W = self.R, self.W; t = ta; bloom, vig = 0.45, 0.35; xf = 0.0; lupe = None; lu = None
        def sonne(an):
            if self._sonne != an:
                if an == "r": W.rhein_schatten()
                elif an == "v": self.L.schatten(False, center=(self.V.xt, 500.0, 0.0), radius=220.0)
                else: R.sonne(())
                self._sonne = an
        def ende(): return quad(R.end(None, bloom=0.4, thr=1.0, vig=0.0, fade=1.0))
        if t < 213.12:                                                                    # Verladung bei Nacht (Lechfeld-Modell); Apfel-Handlung so gelegt, dass die Uebergabe bei 208,4 liegt
            Lw, V = self.L, self.V; tw = t - 205.0 + 9.0 * 40
            def welt(c, nah):
                Lw.licht(0.80, "tag"); V.lichter(); sonne("v"); Lw.bild(c, 300.0 + tw, nacht=0.80, fog=0.0002 if nah else 0.0006); V.bild(tw, nah)
            if self.le("apfel", t) > 0.004: welt(self.c_apfel, True); lupe = ende(); w = V.wenzl; lu = ((w[0], w[1], 1.2), "JOSEF WENZL", "APPLES · CIGARETTES · CANDY", self.le("apfel", t), None)
            cam = KG.fahrt(self.k_v, t); welt(cam, False); bloom, vig = 0.8, 0.45
        elif t < 242.45:                                                                  # Rhein: EINE ruhige Mitfahrt von oben; Lupen: die singenden Fenster, dann der Mann aus der 1. Kompanie im Abteil
            W.bauen("rhein"); W.rhein_licht(); sonne("r"); xf = self.xr(t); xab = xf + W.zug.S0 + 4 * W.zug.TEIL + reise.LW / 2; u = ramp(t, 213.0, 242.5)
            if self.le("sing", t) > 0.004:
                xs = W.zug.fenster(xf, W.r_fen)[0]; W.rhein_bild(KG.lupencam((xs, -1.5, 1.2), 4.0, 2.0, 9.5, 1.4, 30.0), t, xf); lupe = ende(); lu = ((xs, -1.5, 3.0), "“DIE WACHT AM RHEIN”", "THE WHOLE TRAIN SINGS", self.le("sing", t), None)
            elif self.le("mann", t) > 0.004:
                self.AB.bild(t, ramp(t, 223.6, 242.0)); lupe = ende(); self.AB.zurueck(); lu = ((xab, -1.5, 3.0), "A MAN FROM THE 1ST COMPANY", "HE WRITES IT ALL DOWN" if t < 239.2 else "WE WILL MEET HIM AGAIN", self.le("mann", t), None)
            cam = Cam((xf - 25.0 + 20.0 * u, 95.0, 30.0), 430.0 - 90.0 * ease(ramp(t, 213.0, 219.0)) + 20.0 * u, -16.0 + 8.0 * u, 25.0 + 3.0 * u, 38.0); W.rhein_bild(cam, t, xf)
        elif t < 260.55:                                                                  # vor Aachen: zwei Zuege im Schritttempo nebeneinander
            W.bauen("aachen"); U = self.um("aachen"); W.aachen_licht(); sonne(None); xf = self.xa(t)
            def welt(c): W.aachen_bild(c, t, xf, self.xg(t)); R.draw(U[0]); R.draw(U[1])
            if self.le("pow", t) > 0.004: gz = W._gz; lk = gz.luke(self.xg(t), 2, 0, W.YG); welt(Cam((lk[0] - 0.2, lk[1], lk[2] - 0.12), 2.5, 190.0, 3.0, 54.0)); lupe = ende(); lu = ((xf + 41.8, -2.5, 2.6), "BRITISH PRISONERS OF WAR", "A FEW METERS AWAY · THE FIRST ENGLISHMEN THEY SEE", self.le("pow", t), KHAKI)
            cam = versetzt(KG.fahrt(self.k_a2, t), xf + 41.8); welt(cam)
        elif t < 271.65:                                                                  # Belgien bei Nacht: Parallelfahrt von oben – Bruecke, Lokwrack, Graeber, ausgebrannte Hoefe
            W.bauen("belg"); U = self.um("belg"); W.nacht_licht(1.7); sonne(None); xf = self.xb(t)
            def welt(c): W.belg_bild(c, t, xf, v=15.0); R.draw(U[0]); R.draw(U[1])
            if self.le("gewehr", t) > 0.004: welt(KG.lupencam((xf + 31.8, -1.5, W.DAMM + 1.2), 6.0, 2.0, 8.0, 1.4, 28.0)); lupe = ende(); lu = ((xf + 31.8, -1.5, W.DAMM + 2.6), "LIGHTS OFF", "RIFLES READY", self.le("gewehr", t), None)
            cam = Cam((-15.0 * (t - 266.8) - 10.0, 0.0, 0.0), 118.0, 10.0, 31.0, 36.0); welt(cam); bloom, vig = 0.6, 0.5
        elif t < 289.65:                                                                  # Loewen gegen Mitternacht
            W.bauen("loewen"); U = self.um("loewen"); W.nacht_licht(1.9); sonne(None); xf = self.xw(t); gl = 0.5 * ramp(t, 282.0, 283.8) * (1 - ramp(t, 288.2, 289.4))
            def welt(c): W.loewen_bild(c, t, xf, glut=gl); R.draw(U[0]); R.draw(U[1])
            if self.le("strick", t) > 0.004: welt(Cam((0.0, 0.0, 0.0), 1.0, 0.0, 0.0)) if False else welt(KG.lupencam((W.w_wenzl[0] if hasattr(W, "w_wenzl") else xf - 30.0, -1.5, 1.2), 8.0, 2.0, 8.5, 1.4, 28.0)); lupe = ende(); lu = ((getattr(W, "w_wenzl", (xf - 30.0, 0, 0))[0], -1.5, 2.6), "ROPES IN THEIR PACKS", "PAST THE BURNED WINDOWS", self.le("strick", t), ROT)
            cam = KG.fahrt(self.k_w2, t); welt(cam); bloom, vig = 0.7, 0.5
        else:                                                                             # Lille: der Hof der Boerse in der Stadt; am Ende das Wetterleuchten der Front im Norden
            W.bauen("lille"); U = self.um("lille"); W.lille_licht(); sonne(None); sch = ramp(t, 298.6, 300.2)
            def welt(c, s_): W.lille_bild(c, t, schein=s_); R.draw(U[0])
            if self.le("schlaf", t) > 0.004: welt(KG.fahrt(self.k_h[:2], min(t, 297.4)), 0.0); lupe = ende(); lu = (W.i_wenzl, "THE FIRST NIGHT", "ON FREEZING COBBLESTONES", self.le("schlaf", t), None)
            cam = KG.fahrt(self.k_i2, t); welt(cam, sch); bloom, vig = 0.9, 0.5
        o = Overlay(cam)
        for (a0, a1, b0, b1, von, nach, t0, t1, tz) in ((212.7, 213.1, 215.2, 215.9, "lech", "rued", 213.1, 215.0, (214.7, 215.9)), (241.9, 242.4, 244.7, 245.4, "rued", "aachen", 242.6, 244.5, (244.2, 245.4)), (260.0, 260.5, 261.8, 262.5, "aachen", "luett", 260.5, 261.8, (261.5, 262.5)),
                                                        (271.2, 271.6, 272.8, 273.5, "luett", "loew", 271.5, 272.8, (272.5, 273.5)), (289.2, 289.6, 292.5, 293.3, "loew", "lille", 289.8, 291.5, (292.1, 293.3))):
            if a0 < t < b1: self.strecke(o, t, ramp(t, a0, a1) * (1 - ramp(t, b0, b1)), von, nach, t0, t1, tz)
        if t < 213.12:
            KG.tafel(o, "21 OCTOBER 1914", "EARLY HOURS · FREIGHT STATION", auf(t, 201.9, 206.2)); self.zeitstrahl(o, t, auf(t, 209.9, 213.2, 0.4))
        elif t < 242.45:
            KG.tafel(o, "THE RHINE", "NEAR RÜDESHEIM", auf(t, 215.8, 218.9)); KG.schild(o, W.r_denkmal, "NIEDERWALD MONUMENT", auf(t, 216.5, 219.2), 90, -50, 26, TEXT)
            if 223.15 <= t: self.blaetter(o, t)
        elif t < 260.55: pass
        elif t < 271.65: KG.tafel(o, "OCCUPIED BELGIUM", "BLOWN BRIDGES · FRESH GRAVES", auf(t, 265.6, 271.0))
        elif t < 289.65:
            KG.tafel(o, "LOUVAIN", "AROUND MIDNIGHT", auf(t, 273.4, 276.7)); KG.schild(o, (W.w_bib[0], W.w_bib[1], 14.0), "UNIVERSITY LIBRARY", auf(t, 277.0, 279.7), 90, -70, 26, TEXT); KG.tafel(o, "BURNED · AUGUST 1914", "LOUVAIN UNIVERSITY LIBRARY", auf(t, 279.9, 285.0), farbe=ROT)
        else:
            KG.tafel(o, "LILLE", "COURTYARD OF THE STOCK EXCHANGE", auf(t, 293.5, 298.7)); KG.schild(o, (0.0, 1500.0, 70.0), "NORTH", auf(t, 301.7, 304.3), 0, -150, 26, TEXT, dot=False)
        if lupe is not None: an = cam.px(lu[0]); KG.lupe(o, lupe, (1490, 360), 240, anker=(an[0], an[1]), titel=lu[1], unter=lu[2], seite="l", ein=lu[3], col=lu[4])
        fade = ramp(t, self.A0, self.A0 + 0.4) * (1 - ramp(t, self.A0 + self.DUR - 0.3, self.A0 + self.DUR))
        return R.end(o.im if o.used else None, bloom=bloom, thr=1.0, vig=vig, fade=fade)

if __name__ == "__main__":
    drei.run(Szene())
