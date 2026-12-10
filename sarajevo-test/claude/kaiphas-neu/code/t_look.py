"""Look-Standbilder fuer Jerusalem (Schritt 2 des Vorgehens). t = Nummer der Einstellung:
python3 code/t_look.py still OUT 0 | 1 | 2 ...   (LICHT=morgen|nacht)"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import drei
from drei import Renderer, Cam, Overlay, run
import stadt

def licht(R, art):
    if art == "nacht":
        R.env = dict(sunDir=(0.55, -0.45, 0.60), sunCol=(0.34, 0.43, 0.64), skyCol=(0.065, 0.09, 0.16), gndCol=(0.02, 0.025, 0.04),
                     fogCol=(0.040, 0.058, 0.105), zenith=(0.010, 0.018, 0.045), stars=1.0)   # Vollmond (Pessach = 14. Nisan)
    else:                                         # Morgen im April: Sonne tief im Osten, warm; Schatten kuehl
        a, e = math.radians(float(os.environ.get("SAZ", "84"))), math.radians(float(os.environ.get("SEL", "25")))
        R.env = dict(sunDir=(math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e)), sunCol=(1.20, 0.96, 0.70),
                     skyCol=(0.25, 0.31, 0.47), gndCol=(0.14, 0.13, 0.14), fogCol=(0.74, 0.68, 0.64), zenith=(0.24, 0.37, 0.62), stars=0.0)

# Ziel x, y, z, Abstand, Azimut (Blickrichtung), Hoehenwinkel, Bildwinkel
EINST = [(-40, -60, 40, 1250, 316, 12, 32),      # 0 Totale von Suedosten
         (40, -20, 45, 520, 300, 24, 34),          # 1 Tempelberg naeher
         (40, -60, 40, 250, 262, 30, 38),          # 2 Hof, Heiligtum von Osten
         (-260, -330, 40, 2150, 0, 58, 30),        # 3 Aufsicht (Karte)
         (-540, 50, 58, 210, 300, 24, 36),         # 4 Golgatha vor der Mauer
         (-620, -500, 80, 600, 20, 24, 34),        # 5 Oberstadt, Palast, Haus des Kaiphas
         (150, 40, 30, 900, 285, 14, 34),          # 6 vom Oelberg: Gethsemane, Kidron, Tempel
         (250, 95, 20, 560, 268, 13, 36),          # 7 Nacht: Fackelzug zum Garten
         (95, -165, 39, 75, 200, 28, 40),          # 8 Markt vor der Koenigshalle
         (62, 8, 46, 85, 255, 35, 40),             # 9 Altar, Schlachtplatz, Vorhalle
         (150, -350, 0, 900, 5, 16, 36),           # 10 Kidrontal von Sueden
         (-150, -450, 10, 800, 12, 20, 36),        # 11 Tyropoeon von Sueden
         (405, 140, 6, 115, 75, 27, 38),           # 12 Gethsemane nah
         (330, 120, 0, 420, 265, 14, 36)]          # 13 Gethsemane mit Kidron und Tempel

class Look:
    name = "look"; DUR = len(EINST); out = "look.mp4"
    def __init__(self):
        self.R = R = Renderer(); self.art = os.environ.get("LICHT", "morgen"); licht(R, self.art)
        self.S = stadt.Stadt(R); self.S.schatten()
    def frame(self, t):
        R = self.R; v = EINST[int(t)]; cam = Cam(v[:3], v[3], v[4], v[5], v[6])
        R.begin(cam, fog=float(os.environ.get("FOG", "0.00016")))
        n = self.art == "nacht"; self.S.draw(volk=0 if n else 1, nacht=1.0 if n else 0.0, fackeln=1.0 if n else 0.0)
        o = Overlay(cam); G = self.S.G; hz = lambda p, dz=0: (p[0], p[1], float(G.h(p[0], p[1])) + dz)
        if os.environ.get("TEXT", "1") == "1":
            if int(t) in (0, 3):
                o.tag((15, 0, 100), "THE TEMPLE", dx=-90, dy=-110, size=24)
                o.tag((-100, 290, 75), "ANTONIA FORTRESS", dx=70 if int(t) == 0 else -80, dy=-70 if int(t) == 0 else -40, size=19, sub="Roman garrison", fill=drei.RED)
                o.tag(hz((-676, -300), 30), "HEROD'S PALACE", dx=60, dy=-90, size=19, sub="Pilate's residence during the feast", fill=drei.RED)
                o.tag(hz(stadt.KAIPHAS, 10), "HOUSE OF CAIAPHAS", dx=-60, dy=-80, size=19, sub="traditional site")
                o.tag(hz(stadt.GOLGATHA, 6), "GOLGOTHA", dx=-50, dy=-60, size=19)
                if int(t) == 3:
                    o.tag(hz(stadt.GETHSEMANE, 4), "GETHSEMANE", dx=60, dy=-50, size=19); o.tag(hz((-300, -600), 12), "UPPER CITY", dx=-150, dy=120, size=19, dot=False)
                self.uhr(o, 0)
            if int(t) == 7:
                o.tag(hz((372, 138), 3), "GETHSEMANE", dx=80, dy=-90, size=22)
                self.uhr(o, 4, "NIGHT")
        return R.end(o.im if o.used else None, bloom=1.0 if n else 0.5, thr=0.8 if n else 1.0, vig=0.45 if n else 0.35)

    def uhr(self, o, tag, zusatz=None):
        """Die Uhr der Woche (Entwurf): sieben Tage, der laufende Tag in Bernstein."""
        T = ["SUN", "MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]; x0, y = 1920 - 70 - 7 * 84, 64
        o.plate((x0 - 26, y - 22, 1920 - 44, y + 46), 0.85)
        for i, s in enumerate(T):
            x = x0 + i * 84; on = i == tag
            o.text((x, y - 8), s, "Inter-Bold.otf" if on else "Inter-Medium.otf", 19, drei.AMBER if on else drei.TEXT_DIM, 1.0, "m", 1.0, shadow=False)
            o.dot((x, y + 28), 5.5 if on else 3.0, drei.AMBER if on else drei.TEXT_DIM, 1.0)
        o.line([(x0, y + 28), (x0 + 7 * 84, y + 28)], drei.TEXT_DIM, 1.2, 0.5)
        if zusatz: o.text((x0 + tag * 84, y + 58), zusatz, "Inter-Medium.otf", 15, drei.AMBER, 1.0, "m", 1.0)

if __name__ == "__main__": run(Look())
