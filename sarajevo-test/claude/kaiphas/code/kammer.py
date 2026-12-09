"""Die Kammer in der Burg Antonia, in der die Gewaender des Hohenpriesters verwahrt wurden.
Belegt (Josephus, Ant. 18,90-95; 15,403-409): Die Gewaender lagen in der Antonia in einem steinernen Raum, unter dem Siegel der Priester und
der Schatzmeister; der Burghauptmann zuendete dort jeden Tag eine Lampe an. Sieben Tage vor jedem Fest wurden sie den Priestern uebergeben,
gereinigt, getragen und am Tag nach dem Fest zurueckgebracht.
ANNAHME (im Bild gekennzeichnet): Groesse und Einrichtung des Raums, Staender, Lage der Tuer; dass das Gewand aufgehaengt statt gefaltet lag.
Ornat nach Ex 28 und Ant. 3,159-178: blaues Obergewand mit Schellen und Granataepfeln am Saum, Efod (Gold, Blau, Purpur, Scharlach) mit
Schulterstuecken, Brustschild mit zwoelf Steinen, Guertel, Kopfbund mit Goldplatte.
Eigenes Achsenkreuz: Raum 7 x 5 m, Tuer in der Ostwand (x = +3,5), Boden z = 0."""
import math
import numpy as np
from drei import *
import innen as I
import gestalt as G

STEIN = (0.74, 0.70, 0.62); HOLZ = (0.40, 0.29, 0.19); EISEN = (0.24, 0.24, 0.26); GOLD = (0.95, 0.72, 0.28)
BLAU = (0.14, 0.22, 0.56); PURPUR = (0.46, 0.16, 0.42); SCHARLACH = (0.72, 0.14, 0.14)
RX, RY, RZ = 3.5, 2.5, 4.0
TUER_Y, TUER_B, TUER_H = 0.4, 1.15, 2.25           # Tuer in der Ostwand: Mitte, Breite, Hoehe
STAENDER = (-1.9, -0.25)


def _mauer(g, p0, u, v, lu, lv, n, rng, bh=0.52, loch=None, col=STEIN):
    """Quaderwand: Lagen von Bloecken mit leicht wechselndem Ton und zurueckgesetzten Fugen. p0 Ecke, u/v Richtungen, n nach innen."""
    p0, u, v, n = (np.asarray(a, float) for a in (p0, u, v, n)); z = 0.0; lage = 0
    while z < lv - 1e-6:
        h = min(bh, lv - z); x = -rng.uniform(0.0, 0.8) if lage % 2 else 0.0
        while x < lu - 1e-6:
            b = rng.uniform(0.85, 1.5); x0, x1 = max(x, 0.0), min(x + b, lu); x += b
            if x1 - x0 < 0.02: continue
            if loch is not None and x1 > loch[0] and x0 < loch[1] and z < loch[3] and z + h > loch[2]:
                teile = []
                if x0 < loch[0]: teile.append((x0, loch[0]))
                if x1 > loch[1]: teile.append((loch[1], x1))
                if z + h > loch[3] and not (x0 < loch[0] or x1 > loch[1]): teile.append((x0, x1))
            else: teile = [(x0, x1)]
            for a0, a1 in teile:
                if a1 - a0 < 0.03: continue
                c = np.array(col) * rng.uniform(0.90, 1.04) * np.array([1.0, rng.uniform(0.98, 1.01), rng.uniform(0.95, 1.01)]); e = 0.012; t = rng.uniform(0.0, 0.015)
                q0 = p0 + u * (a0 + e) + v * (z + e) + n * t; d = u * (a1 - a0 - 2 * e) + v * (h - 2 * e) - n * 0.25
                I.rbox(g, np.minimum(q0, q0 + d), np.maximum(q0, q0 + d), tuple(c), 0.02)
        z += h; lage += 1
    q0 = p0 - n * 0.20; d = u * lu + v * lv - n * 0.3                                    # dunkler Grund hinter den Fugen
    if loch is None: g.box(tuple(np.minimum(q0, q0 + d)), tuple(np.maximum(q0, q0 + d)), tuple(c_ * 0.45 for c_ in col))


def raum(seed=3):
    g = Geo(); rng = np.random.default_rng(seed)
    for ix in range(7):                                                                  # Bodenplatten
        for iy in range(5):
            c = np.array((0.66, 0.62, 0.55)) * rng.uniform(0.92, 1.04); I.rbox(g, (-RX + ix + 0.01, -RY + iy + 0.01, -0.2), (-RX + ix + 0.99, -RY + iy + 0.99, 0.0 + rng.uniform(-0.004, 0.004)), tuple(c), 0.012)
    g.box((-RX - 0.5, -RY - 0.5, -0.3), (RX + 0.5, RY + 0.5, -0.05), (0.3, 0.28, 0.25))
    _mauer(g, (-RX, -RY, 0), (0, 1, 0), (0, 0, 1), 2 * RY, RZ, (1, 0, 0), rng)                                       # West
    _mauer(g, (-RX, RY, 0), (1, 0, 0), (0, 0, 1), 2 * RX, RZ, (0, -1, 0), rng)                                       # Nord
    _mauer(g, (-RX, -RY, 0), (1, 0, 0), (0, 0, 1), 2 * RX, RZ, (0, 1, 0), rng)                                       # Sued
    y0 = TUER_Y - TUER_B / 2 + RY
    _mauer(g, (RX, -RY, 0), (0, 1, 0), (0, 0, 1), 2 * RY, RZ, (-1, 0, 0), rng, loch=(y0, y0 + TUER_B, -1, TUER_H))    # Ost mit Tuer
    for (a, b) in (((RX + 0.02, -RY - 0.3, -0.3), (RX + 0.5, TUER_Y - TUER_B / 2, RZ + 0.3)), ((RX + 0.02, TUER_Y + TUER_B / 2, -0.3), (RX + 0.5, RY + 0.3, RZ + 0.3)), ((RX + 0.02, TUER_Y - TUER_B / 2, TUER_H), (RX + 0.5, TUER_Y + TUER_B / 2, RZ + 0.3))):
        g.box(a, b, tuple(c * 0.5 for c in STEIN))                                                                     # lichtdichte Wand hinter den Quadern
    g.box((-RX - 0.5, -RY - 0.5, RZ), (RX + 0.5, RY + 0.5, RZ + 0.4), tuple(c * 0.8 for c in STEIN))                  # Decke
    for y in np.linspace(-RY + 0.4, RY - 0.4, 6): I.rbox(g, (-RX, y - 0.11, RZ - 0.26), (RX, y + 0.11, RZ), tuple(c * 0.8 for c in HOLZ), 0.02)   # Deckenbalken
    I.rbox(g, (RX - 0.02, TUER_Y - TUER_B / 2 - 0.02, -0.02), (RX + 0.55, TUER_Y + TUER_B / 2 + 0.02, 0.03), (0.60, 0.56, 0.50), 0.01)  # Schwelle
    d = tuple(c * 0.45 for c in STEIN)                                                                                 # geschlossene Schale hinter allen Waenden
    g.box((-RX - 0.9, -RY - 0.9, -0.4), (-RX - 0.22, RY + 0.9, RZ + 0.5), d); g.box((-RX - 0.9, RY + 0.22, -0.4), (RX + 0.9, RY + 0.9, RZ + 0.5), d); g.box((-RX - 0.9, -RY - 0.9, -0.4), (RX + 0.9, -RY - 0.22, RZ + 0.5), d)
    g.box((RX + 0.5, -RY - 0.9, -0.4), (RX + 3.0, TUER_Y - 1.4, RZ + 0.5), d); g.box((RX + 0.5, TUER_Y + 1.4, -0.4), (RX + 3.0, RY + 0.9, RZ + 0.5), d)   # Gang vor der Tuer: Wangen, Boden; nach Osten offen (Sonne)
    g.box((RX + 0.5, TUER_Y - 1.4, -0.4), (RX + 9.0, TUER_Y + 1.4, 0.0), (0.66, 0.62, 0.55)); g.box((RX + 0.5, TUER_Y - 1.4, TUER_H + 0.6), (RX + 3.0, TUER_Y + 1.4, RZ + 0.5), d)
    # Steinbank an der Nordwand, darauf Leinen (zusammengelegt) und eine Tonlampe; Truhe an der Suedwand
    I.rbox(g, (-2.9, RY - 0.75, 0.0), (0.4, RY - 0.22, 0.48), (0.70, 0.66, 0.58), 0.03)
    for k, (x, c) in enumerate(((-2.4, (0.93, 0.91, 0.86)), (-1.7, (0.90, 0.88, 0.82)))):
        for j in range(3): I.rbox(g, (x, RY - 0.66, 0.48 + j * 0.05), (x + 0.5, RY - 0.30, 0.53 + j * 0.05), tuple(v * (1 - 0.03 * j) for v in c), 0.02)
    I.rbox(g, (0.2, -RY + 0.24, 0.0), (1.7, -RY + 0.90, 0.62), HOLZ, 0.03); I.rbox(g, (0.16, -RY + 0.20, 0.62), (1.74, -RY + 0.94, 0.70), tuple(c * 0.9 for c in HOLZ), 0.03)
    for x in (0.45, 0.95, 1.45): g.box((x - 0.03, -RY + 0.19, 0.0), (x + 0.03, -RY + 0.95, 0.71), EISEN)
    return g


def tuer():
    """Tuerblatt, Angel bei y = TUER_Y - B/2 an der Innenkante der Ostwand; im Ursprung der Angel gebaut, geschlossen entlang +y."""
    g = Geo(); b, h = TUER_B, TUER_H
    for k in range(5): I.rbox(g, (-0.07, k * b / 5 + 0.004, 0.02), (0.0, (k + 1) * b / 5 - 0.004, h - 0.01), tuple(c * (0.92 + 0.05 * (k % 2)) for c in HOLZ), 0.008)
    for z in (0.35, 1.15, 1.95): g.box((-0.085, 0.0, z - 0.04), (0.012, b, z + 0.04), EISEN)
    g.box((-0.10, b - 0.16, 1.02), (-0.07, b - 0.06, 1.14), EISEN)
    return g


def siegel():
    """Schnur und Tonsiegel an der Truhe / am Riegel (Ant. 18,93: unter dem Siegel der Priester und Schatzmeister)."""
    g = Geo(); I.limb(g, (0, 0, 0.0), (0, 0, -0.16), 0.006, 0.006, (0.62, 0.52, 0.36), 6)
    I.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.36, 0.26), 0.0, 14, 8), I.tr(0, 0, -0.19) @ I.sc(0.045, 0.018, 0.045)); return g


def lampe():
    """Bronzener Lampenstaender mit Oellampe; Rueckgabe Geo, Ort der Flamme."""
    g = Geo(); br = (0.50, 0.36, 0.18)
    g.revolve(I._chaikin([(0.16, 0.0), (0.15, 0.03), (0.04, 0.06), (0.018, 0.10), (0.016, 1.10), (0.03, 1.14), (0.10, 1.17), (0.11, 1.185)], 1), 16, br, 0.0, cap=True)
    I.add(g, Geo().sphere((0, 0, 0), 1.0, (0.62, 0.42, 0.28), 0.0, 14, 8), I.tr(0.0, 0, 1.215) @ I.sc(0.075, 0.05, 0.03)); I.limb(g, (0.06, 0, 1.215), (0.105, 0, 1.225), 0.016, 0.010, (0.62, 0.42, 0.28), 8)
    return g, (0.105, 0.0, 1.27)


def flamme():
    g = Geo(); g.revolve([(1e-4, -0.035), (0.012, -0.02), (0.016, 0.0), (0.010, 0.03), (1e-4, 0.07)], 10, (1.0, 0.78, 0.36), 9.0); return g


def ornat():
    """Der Ornat auf einem Holzstaender (so gezeigt, damit man die Teile erkennt – ANNAHME). Rueckgabe Geo mit .teile fuer Benennungen."""
    g = Geo(); seg = 56; th = np.linspace(0, 2 * math.pi, seg, endpoint=False); ph = 1.9
    I.limb(g, (0, 0, 0), (0, 0, 1.62), 0.030, 0.026, HOLZ, 10); I.rbox(g, (-0.03, -0.21, 1.36), (0.03, 0.21, 1.41), HOLZ, 0.01)           # Staender
    for a in (0, math.pi / 2): I.add(g, I.rbox(Geo(), (-0.36, -0.035, 0.0), (0.36, 0.035, 0.05), HOLZ, 0.01), I.rz(a + 0.4))
    def huelle(z0, z1, n, col, weite, falten, nf, phase, ob=1.475, clip=None):
        zz = np.concatenate([np.linspace(z0, 1.06, n, endpoint=False), np.linspace(1.06, ob, 10)]) if z1 > 1.06 else np.linspace(z0, z1, n)
        P = np.empty((len(zz), seg, 3)); t = np.clip((1.06 - zz) / max(1.06 - z0, 1e-6), 0, 1); C = np.empty((len(zz) - 1, seg, 3), np.float32)
        for i, z in enumerate(zz):
            x, y = G._ring(z, th, weite[0] + weite[1] * t[i] ** 1.3); fa = G._falten(th + 0.08 * t[i], nf, phase); r = 1 + falten * t[i] ** 0.85 * fa
            P[i] = np.stack([x * r, y * r, np.full(seg, z)], 1)
            if i < len(zz) - 1: C[i] = np.asarray(col)[None] * (0.80 + 0.20 * (0.5 + 0.5 * fa) ** 0.7)[:, None] ** np.clip(t[i] * 1.5, 0, 1)
        I.gitter(g, P, C, out=(0, 0, 0.9)); return P
    huelle(0.07, 0.40, 6, G.WEISS, (0.050, 0.060), 0.10, 9, 0.4)                                                              # Leinenhemd schaut unten hervor
    Pm = huelle(0.30, 1.475, 26, BLAU, (0.034, 0.070), 0.13, 8, ph)                                                           # blaues Obergewand
    for k in range(24):                                                                                                       # Saum: Schellen (Gold) und Granataepfel im Wechsel
        j = int(k * seg / 24); p = Pm[0, j] + np.array([0, 0, -0.022])
        if k % 2 == 0: I.add(g, Geo().sphere((0, 0, 0), 1.0, GOLD, 0.10, 10, 7), I.tr(*p) @ I.sc(0.016, 0.016, 0.020))
        else: g.sphere(tuple(p), 0.019, (PURPUR, SCHARLACH, BLAU)[(k // 2) % 3], 0.0, 10, 7)
    # Efod: gewirkte Schuerze um den Rumpf (Brust bis Huefte), Streifen Gold / Blau / Purpur / Scharlach, zwei Schulterstuecke mit Onyx
    zz = np.linspace(0.90, 1.30, 13); P = np.empty((13, seg, 3)); C = np.empty((12, seg, 3), np.float32); fb = (GOLD, BLAU, GOLD, PURPUR, GOLD, SCHARLACH)
    for i, z in enumerate(zz):
        x, y = G._ring(z, th, 0.046 + 0.012 * (z < 1.0)); P[i] = np.stack([x, y, np.full(seg, z)], 1)
        if i < 12: C[i] = fb[i % 6]
    I.gitter(g, P, C, out=(0, 0, 1.1))
    for sy in (1, -1):
        rows = []
        for a in np.linspace(-1.15, 1.15, 9): rows.append([(0.118 * math.sin(a) * 1.0 + 0.0, sy * (0.095 + w_), 1.30 + 0.135 * math.cos(a) - 0.035 * (abs(a) > 1.0)) for w_ in (-0.035, 0.0, 0.035)])
        I.gitter(g, np.array(rows), GOLD, wrap=False, out=(0, sy * 0.095, 1.2)); g.sphere((0.02, sy * 0.095, 1.44), 0.022, (0.10, 0.09, 0.10), 0.0, 10, 7)
    Pg = np.empty((3, seg, 3))                                                                                                # Guertel des Efod
    for i, (z, w_) in enumerate(((1.03, 0.05), (1.06, 0.062), (1.09, 0.05))): x, y = G._ring(z, th, w_); Pg[i] = np.stack([x, y, np.full(seg, z)], 1)
    I.gitter(g, Pg, SCHARLACH, out=(0, 0, 1.06))
    bx = float(G._rumpf(1.22)[0]) + 0.052                                                                                     # Brustschild: eine Spanne im Geviert, vier Reihen zu drei Steinen
    I.rbox(g, (bx, -0.105, 1.115), (bx + 0.018, 0.105, 1.325), GOLD, 0.008)
    steine = ((0.75, 0.12, 0.12), (0.85, 0.65, 0.15), (0.12, 0.55, 0.30), (0.15, 0.40, 0.70), (0.20, 0.25, 0.65), (0.88, 0.88, 0.90),
              (0.80, 0.45, 0.15), (0.55, 0.55, 0.62), (0.50, 0.25, 0.60), (0.25, 0.65, 0.60), (0.12, 0.12, 0.15), (0.30, 0.60, 0.35))
    for k, col in enumerate(steine):
        r_, c_ = divmod(k, 3); I.rbox(g, (bx + 0.014, (c_ - 1) * 0.062 - 0.022, 1.282 - r_ * 0.048 - 0.016), (bx + 0.028, (c_ - 1) * 0.062 + 0.022, 1.282 - r_ * 0.048 + 0.016), col, 0.006, emi=0.25)
    for sy in (1, -1): I.limb(g, (bx + 0.01, sy * 0.10, 1.32), (0.07, sy * 0.10, 1.425), 0.005, 0.005, GOLD, 5)                # Goldkettchen zu den Schulterstuecken
    hr = 0.104; Hd = I.tr(0, 0, 1.68)                                                                                         # Kopfbund auf dem Staender, Goldplatte an blauer Schnur
    for i, (z_, r_, d_, kip) in enumerate(((0.10, 1.10, 0.36, 0.08), (0.62, 1.08, 0.36, -0.10), (1.10, 0.90, 0.34, 0.08))):
        a = np.linspace(-math.pi / 2, math.pi / 2, 12); k = Geo(); k.revolve([(hr * (r_ - 0.30 + 0.30 * math.cos(x)), hr * d_ * math.sin(x)) for x in a], 26, tuple(c * (1 - 0.03 * i) for c in G.WEISS)); I.add(g, k, Hd @ I.tr(0, 0, hr * z_) @ I.rx(kip))
    I.add(g, Geo().sphere((0, 0, 0), 1.0, G.WEISS, 0.0, 20, 8), Hd @ I.tr(0, 0, hr * 1.36) @ I.sc(hr * 0.62, hr * 0.62, hr * 0.28))
    I.rbox(g, (hr * 1.04, -0.055, 1.68 + hr * 0.02), (hr * 1.04 + 0.008, 0.055, 1.68 + hr * 0.30), GOLD, 0.004, emi=0.25); g.box((hr * 1.00, -0.075, 1.68 + hr * 0.13), (hr * 1.045, 0.075, 1.68 + hr * 0.19), BLAU)
    g.teile = dict(kopfbund=np.array([0.06, 0, 1.80]), platte=np.array([hr * 1.05, 0.03, 1.70]), schild=np.array([bx + 0.03, 0.0, 1.22]), efod=np.array([0.13, -0.10, 0.98]),
                   gewand=np.array([0.17, 0.10, 0.70]), saum=np.array([0.20, 0.0, 0.30]))
    return g


class Kammer:
    """Die Kammer als Szene: zeichnet sich selbst (eigene nahe Schattenkarte, Sonne faellt durch die Tuer). auf = 1 Tuer offen, 0 zu."""
    SONNE = (0.955, 0.115, 0.265)          # Morgensonne flach durch die Osttuer, der Strahl trifft das Gewand (Richtung im Raum frei gewaehlt; Rueckmeldung 31, P6)

    def __init__(self, R):
        self.R = R; self.raum = R.mesh(raum()); self.tuer = R.mesh(tuer()); og = ornat(); self.M_o = I.place(STAENDER[0], STAENDER[1], 0, 0.30)
        self.ornat = R.mesh(og); self.teile = {k: (self.M_o @ np.append(v, 1.0))[:3] for k, v in og.teile.items()}
        lg, fl = lampe(); self.M_l = I.place(-2.75, -1.55, 0, 0.6); self.lampe = R.mesh(lg); self.fl_p = (self.M_l @ np.append(fl, 1.0))[:3]; self.flamme = R.mesh(flamme())
        self.siegel = R.mesh(siegel()); self.draussen = R.mesh(Geo().box((RX + 9.0, -12, -6), (RX + 9.3, 12, 14), (1.0, 0.95, 0.86)))   # heller Hof vor dem Gang (wirft keinen Schatten)
        # Burghauptmann (Hilfstruppen, ohne Schild und Lanze) im Gang vor der Tuer; ein Priester und ein Schatzmeister gehen hinaus
        self.offizier = R.mesh(G.soldat(schild=False, speer=False, arme=((0.05, 0.25, 0.05), (0.30, 0.9, 0.08)), turn=-0.4, phase=0.3)); self.M_off = I.place(RX + 2.7, TUER_Y + 0.8, 0, math.pi + 0.25)
        self.priester = [R.mesh(G.priester(walk=k / 12, phase=1.3)) for k in range(12)]
        self.schatz = [R.mesh(G.gestalt(h=1.70, art="umhang", tunika=G.NATUR[4], mantel=(0.40, 0.30, 0.22), saum=0.08, kopf="haar", haar=G.HAAR[3], phase=4.1, walk=k / 12)) for k in range(12)]

    def draw(self, cam, t, auf=1.0, raus=None, fog=0.0, licht=1.0, wache=False):
        """t = Zeit (Flackern der Lampe). auf = 1 Tuer offen, 0 zu. raus = None: niemand im Raum; sonst Sekunden, seit Priester und
        Schatzmeister zur Tuer gehen (1,3 m/s, hintereinander), der Burghauptmann wartet im Gang."""
        R = self.R; env0 = dict(R.env); lk0 = dict(R.look); zu = 1.0 - ease(auf)
        R.env.update(sunDir=self.SONNE, skyCol=(0.20, 0.19, 0.19), gndCol=tuple(c * (1 - 0.8 * zu) for c in (0.20, 0.15, 0.10)), fogCol=(0.05, 0.045, 0.04), zenith=(0.05, 0.045, 0.04), hazeAmt=0.0, wolken=0.0,
                     sunCol=(5.0, 3.8, 2.4), volCol=(2.0, 1.8, 1.5))
        R.env["skyCol"] = tuple(c * (1 - 0.85 * zu) for c in R.env["skyCol"])
        R.look.update(fogH=0.0, fogZ=0.0, stoff=0.0, vol=0.8 * ease(auf), vol_weit=14.0, ao_r=0.30)
        Mt = I.tr(RX, TUER_Y - TUER_B / 2, 0) @ I.rz(-1.95 * ease(auf))
        netze = [self.raum, (self.tuer, Mt), (self.ornat, self.M_o), (self.lampe, self.M_l)]
        if wache or raus is not None: netze.append((self.offizier, self.M_off))                  # wache: nur der Burghauptmann im Gang (Rueckmeldung 31, P6)
        if raus is not None:
            for k, (liste, x0, dy, zyk) in enumerate(((self.priester, 1.75, -0.12, 1.22), (self.schatz, 0.75, -0.2, 1.19))):
                x = x0 + 1.3 * raus; netze.append((liste[int((x / zyk) * 12) % 12], I.place(x, TUER_Y + dy, 0, 0.0)))
        R.sonne(None, stufe=0); R.sonne(netze, (0.5, 0.0, 1.5), 7.5, size=4096, soft=0.035, stufe=1, tiefe=40.0)
        fl = 1.0 + 0.10 * math.sin(t * 9.0) + 0.06 * math.sin(t * 23.0 + 1.0)
        fl *= licht; R.lights = [(tuple(self.fl_p), 7.5, (1.0 * fl, 0.56 * fl, 0.22 * fl))] if licht > 0.01 else []
        R.begin(cam, fog=fog, sky=0.0)
        for m in netze:
            if isinstance(m, tuple) and len(m) == 2 and isinstance(m[1], np.ndarray): R.draw(m[0], m[1], korn=0.16 if m[0] is self.tuer else None)
            else: R.draw(m, korn=0.22)
        R.draw(self.draussen, emis=1.5, lit=0.0, korn=0.0)
        R.draw(self.siegel, I.place(1.0, -RY + 0.185, 0.66, 0.0))
        if licht > 0.01: R.draw(self.flamme, I.tr(*self.fl_p) @ I.sc(min(1.0, licht), min(1.0, licht), 0.9 + 0.2 * fl), emis=1.0, lit=0.0, korn=0.0)
        self._zurueck = (env0, lk0)

    def fertig(self):
        env0, lk0 = self._zurueck; self.R.env.clear(); self.R.env.update(env0); self.R.look.clear(); self.R.look.update(lk0); self.R.lights = []; self.R.sonne(None, stufe=1)


if __name__ == "__main__":
    import sys, os
    from PIL import Image
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import hof2 as H
    R = Renderer(); R.look.update(belichtung=0.55); k = Kammer(R); ims = []
    for eye, ziel, fov, auf, raus in (((0.6, 1.2, 1.45), (-1.9, -0.25, 1.05), 40, 1.0, None), ((-3.1, 1.6, 1.75), (2.6, 0.3, 1.0), 52, 1.0, 0.3), ((-3.1, 1.6, 1.75), (2.6, 0.3, 1.0), 52, 0.5, 1.9), ((0.9, 1.4, 1.5), (-1.9, -0.25, 1.1), 38, 0.0, None)):
        cam = H.cam_von(eye, ziel, fov); k.draw(cam, 1.0, auf=auf, raus=raus); ims.append(Image.fromarray(R.end(None, bloom=0.2, thr=1.5, vig=0.45)).resize((960, 540), Image.LANCZOS)); k.fertig()
    sh = Image.new("RGB", (1920, 1080))
    for i, im in enumerate(ims): sh.paste(im, (i % 2 * 960, i // 2 * 540))
    sh.save(sys.argv[1], quality=92)
