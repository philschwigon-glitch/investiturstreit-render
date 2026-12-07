"""Gemeinsame Orte und Kulissen, damit alle Szenen dasselbe Zuhause, dasselbe Auto und dieselben Punkte auf der Karte zeigen.
Die beiden Haeuser in Poessneck sind WILLKUERLICH gewaehlt (keine echten Adressen) – im Bild so kennzeichnen:
„houses chosen at random – not the real addresses“."""
import math
import numpy as np
from drei import Geo
from welt import LL
import innen as I

PN = LL(11.5936, 50.6944)                              # Poessneck, Markt
GERA = LL(12.083, 50.878); LEIPZIG = LL(12.375, 51.34); JENA = LL(11.586, 50.927)
HAUS_S = (PN[0] - 171.7, PN[1] - 658.1)                # Haus der ersten Familie (Peter, Doris, Frank, Andreas) – willkuerlich
HAUS_W = (PN[0] + 687.7, PN[1] + 140.7)                # Haus der zweiten Familie (Guenter, Petra, zwei kleine Soehne) – willkuerlich
START = (0.0, 0.0)                                     # Startplatz September (Ursprung der Karte)
AUTO = (0.62, 0.64, 0.56)                              # Farbe des Familienwagens (allgemeines Modell)
WARM = (1.0, 0.78, 0.50)                               # Lampenlicht fuer R.lights

def wohnzimmer(table_cloth=(0.80, 0.76, 0.66)):
    """Wohnzimmer der ersten Familie, 5,6 x 4,4 m, offen nach Sueden (y=0) und Osten (x=5,6): Kamera aus Suedosten,
    also Cam(an['mitte'], 7..10, az -20..-80, el 14..28).
    Rueckgabe: (Geo, Anker). Anker: 'stuehle' = [(x, y, blickwinkel)] am Esstisch (4 Plaetze), 'sofa' = [(x, y, winkel)] (3 Plaetze),
    'sessel', 'tisch' (Mitte, Hoehe 0.75), 'couchtisch' (Mitte, Hoehe 0.45), 'tv' (Bildschirm), 'lampe' (Licht fuer R.lights), 'tuer', 'ofen'."""
    w, d = 5.6, 4.4; g = I.room(w, d, window=("n", 4.3, 1.3), door=("w", 3.5))
    I.put(g, I.wall_unit(2.9), 1.6, d - 0.02, 0, -math.pi / 2)                       # Schrankwand an der Nordwand
    I.put(g, I.rug(2.6, 1.8), 1.5, 1.5); I.put(g, I.sofa(1.9), 0.52, 1.5); I.put(g, I.armchair(), 1.6, 0.55, 0, math.pi / 2)
    I.put(g, I.table(0.95, 0.55, 0.45, I.WOOD_D), 1.7, 1.55)                           # Couchtisch
    I.put(g, I.table(1.5, 0.9, 0.75, I.WOOD, cloth=table_cloth), 4.05, 2.0, 0, math.pi / 2)   # Esstisch (laengs in y)
    st = [(3.3, 1.65, 0.0), (3.3, 2.35, 0.0), (4.8, 1.65, math.pi), (4.8, 2.35, math.pi)]
    for x, y, a in st: I.put(g, I.chair(), x, y, 0, a)
    I.put(g, I.lamp_ceiling(), 4.05, 2.0); I.put(g, I.lamp_floor(), 0.45, 3.0); I.put(g, I.stove(), 5.2, 3.9, 0, math.pi)
    g.box((2.2, d - 0.03, 1.35), (2.9, d - 0.015, 1.85), (0.30, 0.22, 0.15)) if False else None
    for (x0, z0, c) in ((0.02, 1.35, (0.34, 0.40, 0.36)),):                         # Bild an der Westwand
        g.box((0.006, 1.0, 1.35), (0.02, 1.7, 1.85), I.WOOD_D); g.box((0.02, 1.05, 1.40), (0.026, 1.65, 1.80), c, 0.1)
    anker = dict(stuehle=st, sofa=[(0.60, 0.95, 0.0), (0.60, 1.5, 0.0), (0.60, 2.05, 0.0)], sessel=(1.6, 0.62, math.pi / 2), tisch=(4.05, 2.0, 0.76), couchtisch=(1.7, 1.55, 0.46),
                 tv=(1.6 , d - 0.45, 0.9), lampe=(4.05, 2.0, 1.75), tuer=(0.3, 3.5, 0.0), ofen=(5.2, 3.9, 0.45), mitte=(2.8, 2.0, 1.0), groesse=(w, d))
    return g, anker

def dachkammer(stoff=(0.70, 0.66, 0.56), bahnen=None):
    """Dachkammer mit Schraege (Naehzimmer), 4,6 x 3,6 m, offen nach Sueden und Osten. Tisch mit Naehmaschine, Stoffberge, Kisten.
    Anker: 'stuhl' (x, y, winkel) vor der Maschine, 'maschine' (x, y, z), 'tisch', 'lampe', 'stoff' (Haufen), 'mitte'."""
    w, d, h = 4.6, 3.6, 2.3; g = I.room(w, d, h, wall=(0.56, 0.50, 0.40), floor=(0.40, 0.30, 0.20), pattern=None, window=None)
    # Dachschraege ueber der Nordwand, Balken
    g.quads([[(0, d, 1.15), (w, d, 1.15), (w, d - 1.5, h + 0.3), (0, d - 1.5, h + 0.3)]], (0.50, 0.44, 0.34))
    for x in np.arange(0.3, w, 0.9): I.limb(g, (x, d - 0.02, 1.12), (x, d - 1.5, h + 0.26), 0.05, 0.05, I.WOOD_D, 4)
    g.box((1.7, d - 0.9, 1.72), (2.5, d - 0.86, 1.76), (0.8, 0.8, 0.75)); g.quads([[(1.75, d - 0.62, 1.60), (2.45, d - 0.62, 1.60), (2.45, d - 1.1, 1.98), (1.75, d - 1.1, 1.98)]], (0.05, 0.08, 0.16), 0.2)   # Dachfenster
    I.put(g, I.table(1.8, 0.8, 0.75, I.WOOD), 2.2, 1.9); I.put(g, I.chair(), 2.2, 1.2, 0, math.pi / 2); I.put(g, I.sewing_machine(), 2.2, 1.95, 0.75, math.pi)
    I.put(g, I.cloth(2.6, 0.7, stoff, 0.035, 2, stripes=bahnen), 2.35, 1.95, 0.752)                                                             # Stoff laeuft ueber den Tisch und haengt herunter
    for k, (x, y, s) in enumerate(((0.9, 2.9, 1.0), (1.3, 2.5, 0.8), (3.9, 2.9, 1.1), (0.7, 0.8, 0.7))):
        c = stoff if bahnen is None else bahnen[k % len(bahnen)]; hp = Geo().sphere((0, 0, 0), 1.0, c, 0.0, 12, 8); I.add(g, hp, I.tr(x, y, 0.16 * s) @ I.sc(0.55 * s, 0.45 * s, 0.26 * s))
    I.put(g, I.crate(), 3.9, 0.7); I.put(g, I.crate(0.5, 0.4, 0.3), 3.9, 0.7, 0.35, 0.3); I.put(g, I.lamp_ceiling(h + 0.1, drop=0.45), 2.2, 1.7)
    return g, dict(stuhl=(2.2, 1.2, math.pi / 2), maschine=(2.2, 1.95, 0.80), tisch=(2.2, 1.9, 0.76), lampe=(2.2, 1.7, 1.6), stoff=[(0.9, 2.9), (3.9, 2.9)], mitte=(2.3, 1.8, 1.0), groesse=(w, d))

def familie_am_tisch(an, wer=("peter", "doris", "guenter", "petra"), **kw):
    """Vier Figuren sitzend am Esstisch (Reihenfolge = an['stuehle']); Rueckgabe: {name: Geo}, {name: Kopfpunkt}."""
    out, kopf = {}, {}
    for key, (x, y, a) in zip(wer, an["stuehle"]):
        f = I.cast(key, sit=True, arms=((0.95, 0.85), (0.95, 0.85)), lean=0.12, nod=0.12, **kw); g = Geo(); I.put(g, f, x + 0.06 * math.cos(a), y, 0, a); out[key] = g
        kopf[key] = (x + 0.1 * math.cos(a), y, f.head[2] + 0.22)
    return out, kopf

def gespann(haenger=True, people=2, col=AUTO):
    """Auto (und Haenger) als ein Netz, Front nach +x, Ursprung = Wagenmitte. Zeichnen mit umland.place(x, y, z, winkel)."""
    g = I.car(col, people=people)
    if haenger: I.put(g, I.trailer(), -2.1 - 1.95, 0)
    return g
