"""Abteil 3. Klasse als aufgeschnittenes Schaubild: ein Mann der 1. Kompanie schreibt in sein Notizbuch. Seit der Runde „beste Qualitaet“ steht die Einrichtung
(innen_geo, leute_geo, schreiber) im aufgeschnittenen Personenwagen des fahrenden Zugs am Rhein (transport.py) – echte Naheinstellung statt Lupe; die Klasse
Abteil (eigene helle Welt fuer eine Lupe) bleibt fuer rache.py.
ANNAHME: Wagenbauart (Holzbaenke, Gepaecknetz), Sitzordnung und Haltung; belegt ist nur, dass er die Fahrt aufschrieb."""
import math, numpy as np
import drei, innen as I, lechfeld as LF
from drei import Geo, Cam

OFF = -3000.0
HOLZ = (0.50, 0.34, 0.19); HOLZ_D = (0.33, 0.22, 0.13); WAND = (0.62, 0.50, 0.33)


def innen_geo(huelle=True):
    """Einrichtung eines Abteils 3. Klasse (lokal: x laengs des Zugs +-1,25, Fensterwand bei y = +1,3, Boden z = 0). huelle=False: ohne Fenster- und Trennwaende
    (dann steht die Einrichtung im aufgeschnittenen Wagen von transport.py, dessen Waende schon da sind)."""
    g = Geo()
    g.box((-1.25, -1.3, -0.06), (1.25, 1.3, 0.0), HOLZ_D)                                            # Boden
    for k in range(9): g.box((-1.25, -1.3 + 0.29 * k, 0.0), (1.25, -1.3 + 0.29 * k + (0.02 if huelle else 0.06), 0.012 if huelle else 0.03), (0.24, 0.16, 0.09))
    if huelle:
        for (x0, x1, z0, z1) in ((-1.25, 1.25, 0.0, 0.95), (-1.25, 1.25, 1.85, 2.2), (-1.25, -0.5, 0.95, 1.85), (0.5, 1.25, 0.95, 1.85)): g.box((x0, 1.3, z0), (x1, 1.38, z1), WAND)   # Fensterwand
        for (x0, x1, z0, z1) in ((-0.56, 0.56, 0.90, 0.96), (-0.56, 0.56, 1.84, 1.90), (-0.56, -0.5, 0.9, 1.9), (0.5, 0.56, 0.9, 1.9)): g.box((x0, 1.24, z0), (x1, 1.31, z1), HOLZ_D)
        g.box((-0.5, 1.27, 1.55), (0.5, 1.29, 1.84), (0.40, 0.27, 0.15))                                 # halb herabgelassenes Fenster
    for sd in (-1, 1):
        if huelle: g.box((sd * 1.25 - 0.04, -1.3, 0.0), (sd * 1.25 + 0.04, 1.3, 2.2), WAND)             # Trennwaende
        x0 = sd * 1.21 - (0.50 if sd > 0 else 0.0)
        g.box((x0, -1.2, 0.40), (x0 + 0.50, 1.22, 0.46), HOLZ)                                       # Sitzbrett
        for k in range(5): g.box((x0 + 0.02 + 0.10 * k, -1.2, 0.46), (x0 + 0.09 + 0.10 * k, 1.22, 0.475 if huelle else 0.49), (0.56, 0.39, 0.22))
        for y in (-1.1, 0.0, 1.1): g.box((x0 + 0.05, y - 0.03, 0.0), (x0 + 0.45, y + 0.03, 0.40), HOLZ_D)
        xb = sd * 1.20
        for k in range(6): g.box((min(xb, xb - sd * 0.03), -1.2, 0.52 + 0.13 * k), (max(xb, xb - sd * 0.03), 1.22, 0.62 + 0.13 * k), HOLZ)   # Lehne aus Latten
        xn = sd * 1.21 - (0.36 if sd > 0 else 0.0)
        g.box((xn, -1.2, 1.78), (xn + 0.36, 1.22, 1.80), HOLZ_D)                                     # Gepaeckbrett
        for y in (-0.7, 0.1, 0.8): g.box((xn + 0.04, y - 0.2, 1.80), (xn + 0.32, y + 0.2, 2.05), (0.42, 0.33, 0.22)); g.box((xn + 0.02, y - 0.21, 2.05), (xn + 0.34, y + 0.21, 2.11), (0.36, 0.38, 0.33))
    for y in (-0.9, -0.3, 0.6): I.limb(g, (1.12, y, 1.72), (1.12, y + 0.05, 0.75), 0.022, 0.03, (0.30, 0.21, 0.13), 6)   # Gewehre an der Wand
    return g

def leute_geo():
    """Mitreisende (fest): einer schlaeft, einer schaut aus dem Fenster, einer sieht dem Schreiber zu."""
    f = Geo()
    a = LF.landser(None, False, False, True, art=5, sit=True, seat=0.46, lean=-0.12, nod=0.42, turn=-0.5, arms=((0.12, 0.5), (0.12, 0.5))); I.put(f, a, 0.86, 0.72, 0.0, math.pi)
    a = LF.landser(None, False, False, True, art=2, bart=1, sit=True, seat=0.46, lean=0.10, turn=0.9, arms=((0.5, 1.2), (0.35, 0.9))); I.put(f, a, -0.86, 0.75, 0.0, 0.0)
    a = LF.landser(None, False, False, True, art=7, sit=True, seat=0.46, lean=0.05, turn=0.5, nod=0.15, arms=((0.15, 0.6), (0.15, 0.6))); I.put(f, a, 0.86, -0.35, 0.0, math.pi)
    return f

def schreiber(t):
    """Der Mann aus der 1. Kompanie (bleibt UNBENANNT, Gesicht meist ueber das Notizbuch gesenkt): schreibt in kleinen schnellen Zuegen, die Hand wandert langsam
    ueber die Zeile, ab und zu hebt er den Blick zum Fenster. Notizbuch und Bleistift haengen an den tatsaechlichen Haenden. Blick +x, sitzt (Sitz 0,46)."""
    s = math.sin(t * 7.0) * (0.5 + 0.5 * math.sin(t * 0.9)); z = 0.5 + 0.5 * math.sin(t * 0.55); hoch = max(0.0, math.sin(t * 0.33 - 1.0)) ** 6
    f = LF.landser(None, False, False, True, art=3, bart=0, sit=True, seat=0.46, lean=0.20 - 0.10 * hoch, nod=0.46 - 0.40 * hoch, turn=0.75 * hoch, arms=((0.72, 1.25), (0.74 + 0.02 * s, 1.18 + 0.05 * z)))
    g = Geo(); I.add(g, f, np.eye(4)); L, Rr = f.hands
    c = (0.5 * (L[0] + Rr[0]) + 0.02, 0.5 * (L[1] + Rr[1]) + 0.03, min(L[2], Rr[2]) - 0.035)        # Notizbuch liegt unter den Haenden auf dem Oberschenkel
    g.box((c[0] - 0.09, c[1] - 0.11, c[2] - 0.012), (c[0] + 0.09, c[1] + 0.11, c[2]), (0.20, 0.14, 0.10)); g.box((c[0] - 0.08, c[1] - 0.10, c[2]), (c[0] + 0.08, c[1] + 0.10, c[2] + 0.006), (0.90, 0.86, 0.74))
    I.limb(g, (Rr[0] + 0.01, Rr[1], c[2] + 0.008), (Rr[0] - 0.05, Rr[1] - 0.03, Rr[2] + 0.10), 0.006, 0.006, (0.75, 0.60, 0.20), 5)   # Bleistift
    return g

class Abteil:
    def __init__(self, R):
        self.R = R; g = Geo()
        g.box((-1.25, -1.3, -0.06), (1.25, 1.3, 0.0), HOLZ_D)                                            # Boden
        for k in range(9): g.box((-1.25, -1.3 + 0.29 * k, 0.0), (1.25, -1.3 + 0.29 * k + 0.02, 0.012), (0.24, 0.16, 0.09))
        for (x0, x1, z0, z1) in ((-1.25, 1.25, 0.0, 0.95), (-1.25, 1.25, 1.85, 2.2), (-1.25, -0.5, 0.95, 1.85), (0.5, 1.25, 0.95, 1.85)): g.box((x0, 1.3, z0), (x1, 1.38, z1), WAND)   # Fensterwand
        for (x0, x1, z0, z1) in ((-0.56, 0.56, 0.90, 0.96), (-0.56, 0.56, 1.84, 1.90), (-0.56, -0.5, 0.9, 1.9), (0.5, 0.56, 0.9, 1.9)): g.box((x0, 1.24, z0), (x1, 1.31, z1), HOLZ_D)
        g.box((-0.5, 1.27, 1.55), (0.5, 1.29, 1.84), (0.40, 0.27, 0.15))                                 # halb herabgelassenes Fenster
        for sd in (-1, 1):
            g.box((sd * 1.25 - 0.04, -1.3, 0.0), (sd * 1.25 + 0.04, 1.3, 2.2), WAND)                     # Trennwaende
            x0 = sd * 1.21 - (0.50 if sd > 0 else 0.0)
            g.box((x0, -1.2, 0.40), (x0 + 0.50, 1.22, 0.46), HOLZ)                                       # Sitzbrett
            for k in range(5): g.box((x0 + 0.02 + 0.10 * k, -1.2, 0.46), (x0 + 0.09 + 0.10 * k, 1.22, 0.475), (0.56, 0.39, 0.22))
            for y in (-1.1, 0.0, 1.1): g.box((x0 + 0.05, y - 0.03, 0.0), (x0 + 0.45, y + 0.03, 0.40), HOLZ_D)
            xb = sd * 1.20
            for k in range(6): g.box((min(xb, xb - sd * 0.03), -1.2, 0.52 + 0.13 * k), (max(xb, xb - sd * 0.03), 1.22, 0.62 + 0.13 * k), HOLZ)   # Lehne aus Latten
            xn = sd * 1.21 - (0.36 if sd > 0 else 0.0)
            g.box((xn, -1.2, 1.78), (xn + 0.36, 1.22, 1.80), HOLZ_D)                                     # Gepaeckbrett
            for y in (-0.7, 0.1, 0.8): g.box((xn + 0.04, y - 0.2, 1.80), (xn + 0.32, y + 0.2, 2.05), (0.42, 0.33, 0.22)); g.box((xn + 0.02, y - 0.21, 2.05), (xn + 0.34, y + 0.21, 2.11), (0.36, 0.38, 0.33))
        for y in (-0.9, -0.3, 0.6): I.limb(g, (1.12, y, 1.72), (1.12, y + 0.05, 0.75), 0.022, 0.03, (0.30, 0.21, 0.13), 6)   # Gewehre an der Wand
        self.m = R.mesh(g)
        f = Geo()                                                                                         # Mitreisende (fest)
        a = LF.landser(None, False, False, True, art=5, sit=True, seat=0.46, lean=-0.12, nod=0.42, turn=-0.5, arms=((0.12, 0.5), (0.12, 0.5)))
        I.put(f, a, 0.86, 0.72, 0.0, math.pi)                                                             # schlaeft am Fenster gegenueber
        a = LF.landser(None, False, False, True, art=2, bart=1, sit=True, seat=0.46, lean=0.10, turn=0.9, arms=((0.5, 1.2), (0.35, 0.9)))
        I.put(f, a, -0.86, 0.75, 0.0, 0.0)                                                                # schaut aus dem Fenster
        a = LF.landser(None, False, False, True, art=7, sit=True, seat=0.46, lean=0.05, turn=0.5, nod=0.15, arms=((0.15, 0.6), (0.15, 0.6)))
        I.put(f, a, 0.86, -0.35, 0.0, math.pi)                                                            # sieht dem Schreiber zu
        self.m_leute = R.mesh(f); self._alt = None
        k = Geo(); r = np.random.default_rng(5)                                                           # Landschaft, die am Fenster vorbeizieht (wiederholt sich alle 60 m)
        k.box((-40, 9.0, -6.0), (100, 9.2, 1.2), (0.46, 0.56, 0.62)); k.box((-40, 8.0, -6.0), (100, 8.1, 0.9), (0.46, 0.50, 0.30))
        for i in range(34):
            x = -38 + 4.0 * i + r.uniform(-1, 1); h = r.uniform(0.9, 1.6); c = ((0.80, 0.74, 0.62), (0.74, 0.66, 0.54), (0.84, 0.80, 0.70))[i % 3]
            if i % 4 == 3: I.limb(k, (x, 6.5, 0.4), (x, 6.5, 1.3), 0.05, 0.04, (0.25, 0.18, 0.12), 5); k.sphere((x, 6.5, 1.75), 0.5, (0.36, 0.44, 0.20), 0.0, 8, 6)
            else: k.box((x - 0.5, 6.3, 0.3), (x + 0.5, 7.0, 0.3 + h), c); k.box((x - 0.56, 6.25, 0.3 + h), (x + 0.56, 7.05, 0.42 + h), (0.52, 0.24, 0.18))
        self.m_land = R.mesh(k)
        h = Geo(); h.box((-60, 30, -8), (120, 30.2, 12), (1, 1, 1)); self.m_himmel = R.mesh(h)

    def cam(self, u):
        return Cam((0.0, 0.25 + OFF, 1.02), 4.3, 14.0 - 6.0 * u, 13.0, 34.0)

    def bild(self, t, u):
        """t = Zeit (Schreiben, Landschaft), u = 0..1 langsame Kamerabewegung. Zeichnet ein eigenes Bild (R.begin); der Aufrufer schliesst mit R.end."""
        R = self.R; env, lights = R.env, R.lights
        R.env = dict(sunDir=(-0.25, -0.75, 0.6), sunCol=(1.15, 1.0, 0.82), skyCol=(0.62, 0.62, 0.66), gndCol=(0.36, 0.30, 0.24), fogCol=(0.86, 0.82, 0.74), zenith=(0.78, 0.80, 0.84), stars=0.0); R.lights = [((0.0, 1.0 + OFF, 1.6), 3.2, (1.0, 0.88, 0.66))]
        R.begin(self.cam(u), fog=0.0); O = I.tr(0.0, OFF, 0.0)
        R.draw(self.m_himmel, O, lit=0.0, tint=(0.80, 0.84, 0.90, 1.0)); x = -((t * 3.5) % 60.0); R.draw(self.m_land, I.tr(x, OFF, 0), lit=0.0); R.draw(self.m_land, I.tr(x + 60.0, OFF, 0), lit=0.0)
        R.draw(self.m, O); R.draw(self.m_leute, O)
        s = math.sin(t * 7.0) * (0.5 + 0.5 * math.sin(t * 0.9)); z = 0.5 + 0.5 * math.sin(t * 0.55)       # Schreibhand: kleine schnelle Zuege, wandert langsam ueber die Zeile; ab und zu Blick hinaus
        hoch = max(0.0, math.sin(t * 0.33 - 1.0)) ** 6
        f = LF.landser(None, False, False, True, art=3, bart=0, sit=True, seat=0.46, lean=0.20 - 0.10 * hoch, nod=0.46 - 0.40 * hoch, turn=0.75 * hoch, arms=((0.72, 1.25), (0.74 + 0.02 * s, 1.18 + 0.05 * z)))
        g = Geo(); I.add(g, f, np.eye(4)); L, Rr = f.hands
        c = (0.5 * (L[0] + Rr[0]) + 0.02, 0.5 * (L[1] + Rr[1]) + 0.03, min(L[2], Rr[2]) - 0.035)        # Notizbuch liegt unter den Haenden auf dem Oberschenkel
        g.box((c[0] - 0.09, c[1] - 0.11, c[2] - 0.012), (c[0] + 0.09, c[1] + 0.11, c[2]), (0.20, 0.14, 0.10)); g.box((c[0] - 0.08, c[1] - 0.10, c[2]), (c[0] + 0.08, c[1] + 0.10, c[2] + 0.006), (0.90, 0.86, 0.74))
        I.limb(g, (Rr[0] + 0.01, Rr[1], c[2] + 0.008), (Rr[0] - 0.05, Rr[1] - 0.03, Rr[2] + 0.10), 0.006, 0.006, (0.75, 0.60, 0.20), 5)   # Bleistift
        alt = self._alt
        if alt is not None: R._svao.pop(id(alt[0]), None); R._vbo.pop(id(alt[0]), None); alt[0].release()
        self._alt = R.mesh(g); R.draw(self._alt, I.place(-0.86, -0.30 + OFF, 0.0, 0.0))
        self._env = (env, lights)
    def zurueck(self): self.R.env, self.R.lights = self._env
