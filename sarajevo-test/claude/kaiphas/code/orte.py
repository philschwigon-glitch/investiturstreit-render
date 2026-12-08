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

def wohnzimmer(table_cloth=(0.80, 0.76, 0.66), gedeck=False):
    """Wohnzimmer der ersten Familie, 5,6 x 4,4 m, offen nach Sueden (y=0) und Osten (x=5,6): Kamera aus Suedosten,
    also Cam(an['mitte'], 7..10, az -20..-80, el 14..28). gedeck=True: Teller, Flasche, Buch, Bausteine als Zugabe.
    Rueckgabe: (Geo, Anker). Anker: 'stuehle' = [(x, y, blickwinkel)] am Esstisch (4 Plaetze), 'sofa' = [(x, y, winkel)] (3 Plaetze),
    'sessel', 'tisch' (Mitte, Hoehe 0.76), 'couchtisch' (Mitte, Hoehe 0.46), 'tv' (Bildschirm), 'lampe' (Licht fuer R.lights), 'tuer', 'ofen',
    neu: 'stehlampe' (zweites Licht), 'teppich' (Mitte), 'fenster', 'bild'. Licht und Schatten: licht(R, an, [netze]) + R.begin(cam, innen=True)."""
    w, d = 5.6, 4.4; g = I.room(w, d, window=("n", 3.9, 1.2), door=("w", 3.75))
    I.put(g, I.wall_unit(2.8), 1.5, d - 0.02, 0, -math.pi / 2)                        # Schrankwand an der Nordwand
    I.put(g, I.rug(2.6, 1.8), 1.5, 1.5); I.put(g, I.sofa(1.9), 0.52, 1.5); I.put(g, I.armchair(), 1.6, 0.55, 0, math.pi / 2)
    I.put(g, I.table(0.95, 0.55, 0.45, I.WOOD_D), 1.7, 1.55)                           # Couchtisch
    I.put(g, I.table(1.5, 0.9, 0.75, I.WOOD, cloth=table_cloth), 4.05, 2.0, 0, math.pi / 2)   # Esstisch (laengs in y)
    st = [(3.3, 1.65, 0.0), (3.3, 2.35, 0.0), (4.8, 1.65, math.pi), (4.8, 2.35, math.pi)]
    for x, y, a in st: I.put(g, I.chair(), x, y, 0, a)
    I.put(g, I.lamp_ceiling(), 4.05, 2.0); I.put(g, I.lamp_floor(), 0.40, 2.80); I.put(g, I.stove(), 5.2, 3.9, 0, math.pi)
    I.add(g, I.bild(0.75, 0.52), I.tr(0.0, 1.5, 1.62)); I.put(g, I.pflanze(0.95), 0.30, 0.27)
    I.add(g, I.bild(0.34, 0.44, (0.50, 0.40, 0.30)), I.tr(0.0, 2.72, 1.75))
    if gedeck:
        for (x, y, a) in ((3.80, 1.66, 0.0), (3.80, 2.34, 0.0), (4.30, 1.66, math.pi), (4.30, 2.34, math.pi)): I.put(g, I.plate_set(), x, y, 0.759, a)
        I.put(g, I.bottle(), 4.05, 2.02, 0.759); I.put(g, I.book((0.22, 0.30, 0.44)), 1.55, 1.50, 0.451, 0.3); I.put(g, I.paper(), 1.92, 1.62, 0.451, -0.2); I.put(g, I.bausteine(), 2.35, 0.95, 0.012)
    anker = dict(stuehle=st, sofa=[(0.60, 0.95, 0.0), (0.60, 1.5, 0.0), (0.60, 2.05, 0.0)], sessel=(1.6, 0.62, math.pi / 2), tisch=(4.05, 2.0, 0.76), couchtisch=(1.7, 1.55, 0.46),
                 tv=(1.80, d - 0.44, 0.87), lampe=(4.05, 2.0, 1.75), tuer=(0.3, 3.75, 0.0), ofen=(5.2, 3.9, 0.45), mitte=(2.8, 2.0, 1.0), groesse=(w, d),
                 stehlampe=(0.40, 2.80, 1.40), teppich=(1.5, 1.5, 0.012), fenster=(3.9, d, 1.5), bild=(0.0, 1.5, 1.62))
    return g, anker

def dachkammer(stoff=(0.70, 0.66, 0.56), bahnen=None):
    """Dachkammer mit Schraege (Naehzimmer), 4,6 x 3,6 m, offen nach Sueden und Osten. Tisch mit Naehmaschine, Stoffberge, Kisten,
    Stoffballen, Garnrollen. Anker: 'stuhl' (x, y, winkel) vor der Maschine, 'maschine' (x, y, z), 'tisch', 'lampe', 'stoff' (Haufen), 'mitte'."""
    w, d, h = 4.6, 3.6, 2.3; g = I.room(w, d, h, wall=(0.56, 0.50, 0.40), floor=(0.40, 0.30, 0.20), pattern=None, window=None)
    k = (h + 0.3 - 1.15) / 1.5; zs = lambda y, o=0.0: 1.15 + (d - y) * k - o                 # Dachschraege ueber der Nordwand
    g.quads([[(0, d, 1.15), (w, d, 1.15), (w, d - 1.5, h + 0.3), (0, d - 1.5, h + 0.3)]], (0.50, 0.44, 0.34))
    for x in np.arange(0.3, w, 0.9):                                                        # Sparren unter der Schraege
        M, L = I._axis((x, d - 0.03, zs(d - 0.03, 0.07)), (x, d - 1.5, zs(d - 1.5, 0.07))); I.add(g, I.rbox(Geo(), (-0.05, -0.045, 0), (0.05, 0.045, L), I.WOOD_D, 0.01), M)
    ya, yb = d - 0.62, d - 1.10                                                             # Dachfenster: Rahmen und Glas parallel zur Schraege
    for (x0, x1, y0, y1, o, c, e) in ((1.68, 2.52, ya + 0.07, yb - 0.07, 0.03, (0.80, 0.80, 0.75), 0.0), (1.75, 2.45, ya, yb, 0.05, (0.05, 0.08, 0.16), 0.2)):
        g.quads([[(x0, y0, zs(y0, o)), (x1, y0, zs(y0, o)), (x1, y1, zs(y1, o)), (x0, y1, zs(y1, o))]], c, e)
    I.put(g, I.table(1.8, 0.8, 0.75, I.WOOD), 2.2, 1.9); I.put(g, I.chair(), 2.2, 1.2, 0, math.pi / 2); I.put(g, I.sewing_machine(), 2.2, 1.95, 0.75, math.pi)
    I.put(g, I.cloth(2.6, 0.7, stoff, 0.035, 2, stripes=bahnen), 2.35, 1.95, 0.76)                                                              # Stoff laeuft ueber den Tisch und haengt herunter
    for k_, (x, y, s) in enumerate(((0.9, 2.9, 1.0), (1.3, 2.5, 0.8), (3.9, 2.9, 1.1), (0.7, 0.8, 0.7))):
        c = stoff if bahnen is None else bahnen[k_ % len(bahnen)]; hp = Geo().sphere((0, 0, 0), 1.0, c, 0.0, 24, 12); I.add(g, hp, I.tr(x, y, 0.16 * s) @ I.sc(0.55 * s, 0.45 * s, 0.26 * s))
    I.put(g, I.crate(), 3.9, 0.7); I.put(g, I.crate(0.5, 0.4, 0.3), 3.9, 0.7, 0.35, 0.3); I.put(g, I.lamp_ceiling(h + 0.1, drop=0.45), 2.2, 1.7)
    for k_, (x, y, a) in enumerate(((0.22, 1.9, 0.10), (0.24, 2.15, 0.16), (0.20, 1.65, 0.05))):                                               # Stoffballen lehnen an der Westwand
        c = stoff if bahnen is None else bahnen[(k_ + 1) % len(bahnen)]; I.capsule(g, (x + 0.02, y, 0.07), (x - 0.10 + a * 0.2, y + a * 0.3, 1.25 + 0.1 * k_), 0.075, 0.075, tuple(v * (0.85 + 0.1 * k_) for v in c), 14)
    for k_, (dx, dy, c) in enumerate(((0.62, -0.22, (0.62, 0.22, 0.18)), (0.70, -0.14, (0.86, 0.82, 0.70)), (0.56, -0.12, (0.24, 0.34, 0.50)))):  # Garnrollen auf dem Tisch
        g.revolve([(1e-4, 0.0), (0.022, 0.0), (0.022, 0.008), (0.016, 0.012), (0.016, 0.05), (0.022, 0.054), (0.022, 0.062), (1e-4, 0.062)], 12, c, center=(2.2 + dx, 1.9 + dy, 0.75))
    return g, dict(stuhl=(2.2, 1.2, math.pi / 2), maschine=(2.2, 1.95, 0.80), tisch=(2.2, 1.9, 0.76), lampe=(2.2, 1.7, 1.6), stoff=[(0.9, 2.9), (3.9, 2.9)], mitte=(2.3, 1.8, 1.0), groesse=(w, d))

def licht(R, an, netze=(), kraft=1.0, schatten=True, weich=0.05):
    """Innenlicht fuer eine Kulisse setzen: Deckenlampe (an['lampe']) als Hauptlicht mit Schattenkarte, Stehlampe (falls vorhanden)
    als zweites Licht. netze = alle Netze, die Schatten werfen sollen (Zimmer, Figuren; auch (Netz, M)). Danach
    R.begin(cam, fog=0.0, innen=True) – ohne innen=True bleibt alles beim alten Licht. Beispiel:
        orte.licht(R, s.an, [s.room, *s.fig.values()]); R.begin(cam, fog=0.0, innen=True); R.draw(s.room) ..."""
    L = [(an["lampe"], 11.0, tuple(c * 0.56 * kraft for c in WARM))]
    if "stehlampe" in an: L.append((an["stehlampe"], 5.5, tuple(c * 0.80 * kraft for c in (1.0, 0.72, 0.40))))
    if "groesse" in an:                                                                   # warme Aufhellung: offene Ecke + Raummitte (ohne Schatten)
        w_, d_ = an["groesse"]; L.append(((w_ - 0.4, 0.4, 2.3), 10.0, tuple(c * 0.40 * kraft for c in (1.0, 0.76, 0.50))))
        L.append(((w_ * 0.35, d_ * 0.55, 2.35), 9.0, tuple(c * 0.30 * kraft for c in (1.0, 0.74, 0.46))))
    R.lights = L
    if schatten: R.shadow(an["lampe"], netze, soft=weich)
    else: R.shadow(None)

def familie_am_tisch(an, wer=("peter", "doris", "guenter", "petra"), **kw):
    """Vier Figuren sitzend am Esstisch (Reihenfolge = an['stuehle']); Rueckgabe: {name: Geo}, {name: Kopfpunkt}.
    Ohne eigenes arms=/reach= liegen die Haende sauber: eine auf der Tischplatte (nahe der Kante), eine im Schoss – nichts
    kommt den Tischbeinen nahe. Mit haende="tisch" beide auf dem Tisch, haende="schoss" beide im Schoss (zurueckgelehnt)."""
    out, kopf = {}, {}; mode = kw.pop("haende", None); tz = an["tisch"][2] + 0.045
    for i, (key, (x, y, a)) in enumerate(zip(wer, an["stuehle"])):
        k2 = dict(lean=0.12, nod=0.12); k2.update(kw); fx = x + 0.06 * math.cos(a)
        if "arms" not in kw and "reach" not in kw:
            s = I.CAST[key]["h"] / 1.75; hz = 0.46 + 0.09 * s
            tisch = lambda side: (0.34 + 0.05 * s, side * 0.13 * s, tz); schoss = lambda side: (0.24 * s, side * 0.11 * s, hz + 0.115 * s)
            m = mode or ("links", "rechts", "tisch", "links")[i % 4]
            if mode == "schoss": k2["lean"] = kw.get("lean", -0.10)
            k2["reach"] = (tisch(1) if m in ("tisch", "links") else schoss(1), tisch(-1) if m in ("tisch", "rechts") else schoss(-1))
        f = I.cast(key, sit=True, **k2); g = Geo(); I.put(g, f, fx, y, 0, a); out[key] = g
        kopf[key] = (x + 0.1 * math.cos(a), y, f.head[2] + 0.22)
    return out, kopf

def gespann(haenger=True, people=2, col=AUTO):
    """Auto (und Haenger) als ein Netz. FRONT = +x (Scheinwerfer vorn bei +2,06, Haenger hinten bei -x), Ursprung = Wagenmitte,
    Raeder auf z=0. Zeichnen mit umland.place(x, y, z, winkel): winkel = Fahrtrichtung (atan2(dy, dx))."""
    g = I.car(col, people=people)
    if haenger: I.put(g, I.trailer(), -2.1 - 1.95, 0)
    return g
