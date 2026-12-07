"""Gemeinsame Nahszene fuer c06 und c07: das Wohnzimmer (orte.wohnzimmer) mit den acht Personen als einzelne Netze,
damit jede Figur fuer sich aufleuchten kann. Alles allgemeine Modelle – keine Portraets, Sitzordnung und Haltung angenommen."""
import math
import numpy as np
from drei import *
import innen as I, orte

AM = (1.0, 0.62, 0.18)
ADULTS = ("peter", "doris", "guenter", "petra"); KIDS = ("frank", "andreas", "sohn", "baby")
# Haltung der Erwachsenen am Tisch: Alltag (Gespraech) und "alle starren auf das Heft"
POSE = dict(
    alltag=dict(peter=dict(arms=((0.95, 0.85), (1.05, 0.75)), lean=0.14, nod=0.06, turn=-0.10), doris=dict(arms=((0.95, 0.85), (0.95, 0.85)), lean=0.08, nod=0.10, turn=-0.35),
                guenter=dict(arms=((1.05, 0.75), (0.95, 0.85)), lean=0.16, nod=0.06, turn=0.10), petra=dict(arms=((0.9, 0.9), (0.9, 0.9)), lean=0.06, nod=0.12, turn=0.35)),
    leise=dict(peter=dict(arms=((1.0, 0.8), (1.0, 0.8)), lean=0.34, nod=0.0, turn=-0.05), doris=dict(arms=((0.9, 0.9), (0.9, 0.9)), lean=0.22, nod=0.05, turn=-0.25),
               guenter=dict(arms=((1.0, 0.8), (1.0, 0.8)), lean=0.34, nod=0.0, turn=0.05), petra=dict(arms=((0.9, 0.9), (0.9, 0.9)), lean=0.22, nod=0.05, turn=0.25)),
    heft=dict(peter=dict(arms=((0.95, 0.85), (1.0, 2.0)), lean=0.30, nod=0.42, turn=0.55), doris=dict(arms=((0.95, 0.85), (0.95, 0.85)), lean=0.26, nod=0.46, turn=-0.12),
              guenter=dict(arms=((1.0, 2.0), (0.95, 0.85)), lean=0.32, nod=0.42, turn=-0.55), petra=dict(arms=((0.95, 0.85), (0.95, 0.85)), lean=0.26, nod=0.46, turn=0.12)),
    skizze=dict(peter=dict(arms=((1.05, 0.7), (1.15, 0.55)), lean=0.36, nod=0.40, turn=0.0), guenter=dict(arms=((1.05, 0.7), (1.05, 0.7)), lean=0.32, nod=0.40, turn=0.0)))
HEFT = (4.05, 2.22)                                      # wo die Zeitschrift auf dem Tisch liegt

def _world(x, y, z, a, p):
    return (I.place(x, y, z, a) @ np.array([p[0], p[1], p[2], 1.0]))[:3]

def sitzend(key, x, y, a, z=0.0, **kw):
    """Figur auf einem Platz (x, y, Blickwinkel a) -> (Geo, Kopfpunkt in Weltkoordinaten)."""
    f = I.cast(key, **kw); g = Geo(); I.put(g, f, x, y, z, a)
    return g, _world(x, y, z, a, f.head)

def magazine():
    """Aufgeschlagene Illustrierte, 42 x 29 cm, mit bunten Bildflaechen (Sinnbild – keine echte Seite)."""
    g = Geo(); w, d = 0.21, 0.29
    g.box((-w, -d / 2, 0.0), (w, d / 2, 0.006), (0.86, 0.84, 0.78), 0.25)
    g.box((-0.004, -d / 2, 0.006), (0.004, d / 2, 0.008), (0.55, 0.54, 0.50))
    g.box((-w + 0.015, -d / 2 + 0.02, 0.006), (-0.015, d / 2 - 0.09, 0.0075), (0.30, 0.52, 0.80), 0.9)             # Bild links: Himmel
    g.box((0.015, 0.0, 0.006), (w - 0.015, d / 2 - 0.02, 0.0075), (0.32, 0.55, 0.82), 0.9)                          # Bild rechts oben
    for k, (x, y, c) in enumerate(((-0.15, -0.03, (0.9, 0.2, 0.15)), (-0.10, 0.02, (0.95, 0.8, 0.2)), (-0.055, -0.06, (0.95, 0.5, 0.1)), (-0.13, -0.09, (0.3, 0.7, 0.4)),
                                   (0.07, 0.08, (0.9, 0.3, 0.5)), (0.13, 0.05, (0.95, 0.85, 0.3)), (0.16, 0.10, (0.85, 0.2, 0.15)))):
        g.revolve([(0.0, 0.0075), (0.016, 0.0078), (0.0, 0.0082)], 10, c, 1.4, center=(x, y, 0))
    for i in range(5): g.box((-w + 0.02, d / 2 - 0.075 + i * 0.011, 0.006), (-0.03, d / 2 - 0.071 + i * 0.011, 0.0072), (0.35, 0.35, 0.36))  # Textzeilen
    for i in range(8): g.box((0.02, -d / 2 + 0.02 + i * 0.014, 0.006), (w - 0.02, -d / 2 + 0.024 + i * 0.014, 0.0072), (0.35, 0.35, 0.36))
    return g

class Heim:
    def __init__(self, R, poses=("alltag",), besuch=False):
        self.R = R; g, an = orte.wohnzimmer(); self.an = an; tz = 0.762
        # Alltag auf dem Tisch: Tassen, Teller, Flasche
        for (x, y, a) in ((3.80, 1.62, 0.0), (3.80, 2.38, 0.0), (4.30, 1.68, math.pi), (4.30, 2.32, math.pi)): I.put(g, I.plate_set(), x, y, tz, a, 0.8)
        I.put(g, I.bottle(), 4.02, 1.42, tz); I.put(g, I.bottle((0.45, 0.30, 0.14)), 4.14, 1.50, tz)
        # Spielzeug auf dem Teppich
        for k, (x, y, c) in enumerate(((2.42, 1.48, (0.85, 0.2, 0.15)), (2.54, 1.52, (0.95, 0.8, 0.2)), (2.47, 1.60, (0.2, 0.45, 0.8)), (2.60, 1.42, (0.3, 0.65, 0.35)), (2.47, 1.52, (0.9, 0.5, 0.1)))):
            g.box((x - 0.04, y - 0.04, 0.03 + (0.08 if k == 4 else 0)), (x + 0.04, y + 0.04, 0.11 + (0.08 if k == 4 else 0)), c)
        I.put(g, I.book((0.2, 0.3, 0.5)), 1.55, 1.45, 0.458, 0.3); I.put(g, I.paper(), 1.9, 1.62, 0.458, -0.2)
        self.room = R.mesh(g)
        self.fig, self.kopf = {}, {}
        def reg(name, gk):
            self.fig[name] = R.mesh(gk[0]); self.kopf[name] = tuple(gk[1] + np.array([0, 0, 0.20]))
        for pose in poses:
            for key, (x, y, a) in zip(ADULTS, an["stuehle"]):
                if key not in POSE[pose]: continue
                reg((pose, key), sitzend(key, x + 0.06 * math.cos(a), y, a, sit=True, **POSE[pose][key]))
        x, y, a = an["sofa"][2]; reg("frank", sitzend("frank", x, y, a, sit=True, seat=0.47, arms=((0.7, 1.1), (0.5, 1.3)), nod=0.10, turn=-0.25, lean=0.10))
        x, y, a = an["sofa"][1]; reg("baby", sitzend("baby", x + 0.12, y - 0.1, a, z=0.30, sit=True, seat=0.17, arms=((0.9, 0.6), (0.7, 0.9)), nod=0.15, turn=0.5))
        reg("andreas", sitzend("andreas", 2.50, 2.02, -math.pi / 2, kneel=True, arms=((0.7, 0.8), (0.9, 0.5)), nod=0.35, lean=0.15))
        reg("sohn", sitzend("sohn", 2.52, 0.98, math.pi / 2, sit=True, seat=0.0, arms=((0.9, 0.6), (1.0, 0.4)), nod=0.35, lean=0.2))
        if besuch:                                                                     # Verwandte aus dem Westen: an der Tuer / am Tisch
            kw = dict(h=1.68, coat=(0.22, 0.46, 0.56), legs=(0.22, 0.20, 0.22), hair=(0.52, 0.40, 0.22), skirt=1)
            f = I.figur(arms=((0.25, 1.2), (0.1, 0.2)), turn=-0.3, step=0.4, **kw); gg = Geo(); I.put(gg, f, 0.75, 3.45, 0, -0.45)
            I.put(gg, I.book((0.75, 0.25, 0.2), 0.20, 0.28, 0.012), *_world(0.75, 3.45, 0, -0.45, f.hands[0] + np.array([0.02, 0, 0.0])), -0.45 + 0.3)
            self.fig["besuch_tuer"] = R.mesh(gg); self.kopf["besuch_tuer"] = tuple(_world(0.75, 3.45, 0, -0.45, f.head) + np.array([0, 0, 0.20]))
            f = I.figur(arms=((0.15, 0.3), (1.05, 0.25)), lean=0.38, nod=0.35, **kw); gg = Geo(); I.put(gg, f, 4.22, 3.07, 0, -math.pi / 2)
            self.fig["besuch_tisch"] = R.mesh(gg); self.kopf["besuch_tisch"] = tuple(_world(4.22, 3.07, 0, -math.pi / 2, f.head) + np.array([0, 0, 0.20]))
            gm = Geo(); I.put(gm, magazine(), HEFT[0], HEFT[1], tz + 0.002, math.pi / 2); self.heft = R.mesh(gm)

    def light(self, k=1.0, cold=0.0):
        """Lampenlicht setzen (k = Helligkeit, cold = 0..1 kuehler/duesterer)."""
        an = self.an; w = tuple(c * k * (1 - 0.45 * cold) for c in orte.WARM)
        self.R.lights = [(an["lampe"], 9.0, w), ((0.45, 3.0, 1.45), 5.5, tuple(c * 0.75 for c in w)), ((2.6, -1.5, 2.6), 8.0, (0.10 + 0.05 * cold, 0.12, 0.20 + 0.1 * cold))]
        self.R.env.update(sunDir=(0.3, -0.5, 0.8), sunCol=(0.10, 0.12, 0.18), skyCol=(0.10, 0.11, 0.16), gndCol=(0.04, 0.04, 0.055), stars=1.0, fogCol=NIGHT, zenith=(0.012, 0.02, 0.05))
        self.R.hide = 0.0

    def draw(self, pose="alltag", glow=None, skip=(), extra=()):
        """glow: {name: staerke 0..1}; Namen: peter, doris, guenter, petra, frank, andreas, sohn, baby, besuch_tuer, besuch_tisch."""
        R = self.R; glow = glow or {}; R.draw(self.room)
        G = lambda k: tuple(c * glow.get(k, 0.0) for c in AM)
        for key in ADULTS:
            if key in skip: continue
            m = self.fig.get((pose, key)) or self.fig.get(("alltag", key))
            if m is None: m = next(v for kk, v in self.fig.items() if isinstance(kk, tuple) and kk[1] == key)
            R.draw(m, glow=G(key))
        for key in KIDS + tuple(extra):
            if key not in skip: R.draw(self.fig[key], glow=G(key))

    def head(self, key, pose="alltag"):
        return self.kopf.get((pose, key)) or self.kopf.get(key) or self.kopf[("alltag", key)]

def label(o, cam, p3, lines, alpha=1.0, dy=-18, dx=0):
    """Namensschild an einem Kopf: dunkle Platte (lesbar auch vor heller Tapete), Zeilen von oben nach unten.
    lines: [(text, groesse, farbe, alpha)]; Zeilen mit alpha 0 nehmen keinen Platz ein."""
    q = cam.px(p3) if p3 is not None else None
    L = [l for l in lines if l[3] > 0.004]
    if q is None or alpha <= 0.004 or not L: return
    wd = max(font("Inter-Bold.otf", s).getlength(t) / QS + 1.6 * (len(t) - 1) for t, s, c, a in L) + 28; ht = sum(s + 9 for t, s, c, a in L) + 20
    x = min(max(q[0] + dx, wd / 2 + 20), W - wd / 2 - 20); y1 = q[1] + dy; y0 = max(y1 - ht, 16); y1 = y0 + ht
    o.plate((x - wd / 2, y0, x + wd / 2, y1), alpha * 0.92); y = y0 + 9
    for t, s, c, a in L:
        o.text((x, y), t, "Inter-Bold.otf", s, c, alpha * a, "m", 1.6, shadow=False); y += s + 9
