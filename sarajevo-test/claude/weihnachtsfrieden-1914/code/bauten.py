"""Ausgearbeitete Bauten fuer das Lechfeld-Modell (Liebe zum Detail aus der Vogelperspektive UND in der Lupe).
bauernhof(): schwaebischer Einfirsthof (Wohnteil und Stadel unter einem Dach) mit Vorgarten, Holzstoss, Miste, Obstbaum – Aussehen ANGENOMMEN (ortsueblich).
baracke(): Mannschaftsbaracke nach Postkarte 1911 (hell verputzt, flaches Satteldach, Giebel zur Lagerstrasse), Einzelheiten ANGENOMMEN.
Alle Teile werden lokal gebaut (Giebel/Front nach -y) und mit setzen() gedreht ins Weltnetz gestellt."""
import math, numpy as np
import innen as I
from drei import Geo

HOLZ = (0.36, 0.26, 0.16); HOLZ_D = (0.26, 0.19, 0.12); GLAS = (0.08, 0.09, 0.12); RAHMEN = (0.93, 0.92, 0.88); ZIEGEL = (0.55, 0.30, 0.22); STEIN = (0.56, 0.54, 0.50)

GLUT = []                                                                     # Fensterscheiben (Weltkoordinaten), die nachts warm leuchten: Lechfeld baut daraus ein eigenes Netz
_gr = np.random.default_rng(1914)
def glut(teil, M, anteil=0.45):
    """Die in fenster() gemerkten Scheiben des Teils mit M in die Welt stellen; nur ein Teil der Fenster ist erleuchtet."""
    for q in getattr(teil, "_gl", ()):
        if _gr.random() < anteil: GLUT.append([tuple((M @ np.array([p[0], p[1], p[2], 1.0]))[:3]) for p in q])
def setzen(g, teil, x, y, ang): M = I.tr(x, y, 0.0) @ I.rz(ang); I.add(g, teil, M); glut(teil, M)

def dach(h, a, b, z0, z1, col, ue=0.45, first=True):
    """Satteldach, First laengs y; Ziegelreihen als leicht wechselnde Baender, Firstziegel, Ortgangbretter."""
    col = np.asarray(col, float); n = 7
    for sd in (-1, 1):
        for k in range(n):
            u0, u1 = k / n, (k + 1) / n; x0, x1 = sd * (a + ue) * (1 - u0), sd * (a + ue) * (1 - u1); zz0 = z0 - 0.18 + (z1 - z0 + 0.18) * u0; zz1 = z0 - 0.18 + (z1 - z0 + 0.18) * u1
            q = [(x0, -b - ue, zz0), (x1, -b - ue, zz1), (x1, b + ue, zz1), (x0, b + ue, zz0)]; h.quads([q if sd < 0 else q[::-1]], col * (0.93 + 0.12 * ((k * 7 + 3) % 5) / 4.0))
        h.box((sd * (a + ue) - 0.07, -b - ue, z0 - 0.30), (sd * (a + ue) + 0.07, b + ue, z0 - 0.16), (0.30, 0.30, 0.31))                              # Dachrinne
        for e in (-1, 1):                                                                                                                # Ortgangbrett
            I.limb(h, (sd * (a + ue), e * (b + ue), z0 - 0.14), (0.0, e * (b + ue), z1 + 0.03), 0.07, 0.07, HOLZ_D, 4)
    if first: h.box((-0.16, -b - ue, z1 - 0.04), (0.16, b + ue, z1 + 0.10), col * 0.72)

FERN = False                                                                # Runde 9: von befehl._stadt gesetzt – Nachtfassaden aus 60–150 m: kein Fensterkreuz, keine Bank, gedaempfter Rahmen (alles unter Pixelbreite flimmerte)
def fenster(h, x, y, z, nx, ny, w=0.9, hh=1.3, laden=None, licht=False):
    """Fenster an einer Wand mit Aussennormale (nx, ny): Rahmen, Glas, Kreuz, Fensterbank, optional Laeden."""
    import drei as _d0; tx, ty = -ny, nx; e = 0.05 if _d0.LOOK else 0.04; k_ = 1.0 if _d0.LOOK else 0.0     # Runde 7e: Rahmen, Glas, Kreuz lagen 1,5 cm auseinander – in der Ferne flackerten die Fenster (Muenchen 149 s); jetzt je 5 cm
    def Q(u0, u1, v0, v1, d): return [(x + tx * u0 + nx * d, y + ty * u0 + ny * d, z + v0), (x + tx * u1 + nx * d, y + ty * u1 + ny * d, z + v0), (x + tx * u1 + nx * d, y + ty * u1 + ny * d, z + v1), (x + tx * u0 + nx * d, y + ty * u0 + ny * d, z + v1)]
    fern = FERN and _d0.LOOK
    h.quads([Q(-w / 2 - (0.13 if fern else 0.09), w / 2 + (0.13 if fern else 0.09), -(0.13 if fern else 0.09), hh + (0.13 if fern else 0.09), e)], (0.46, 0.45, 0.43) if fern else RAHMEN); gq = Q(-w / 2, w / 2, 0, hh, e + 0.015 + 0.035 * k_)
    import drei as _d
    if _d.LOOK and not licht:                                                                                                     # Runde 7: Glas spiegelt den Himmel – unten dunkel, oben hell (vorher ein schwarzes Loch)
        g0, g1 = np.array(GLAS) * 0.9 + np.array((0.02, 0.03, 0.05)), np.array(GLAS) * 0.6 + np.array((0.30, 0.38, 0.48))
        if fern: g1 = g0 * 1.6
        h.tris([[gq[0], gq[1], gq[2]], [gq[0], gq[2], gq[3]]], np.array([[g0, g0, g1], [g0, g1, g1]]), 0.12)
    else: h.quads([gq], (1.0, 0.78, 0.42) if licht else GLAS, 1.3 if licht else 0.0)
    if not fern:
        h.quads([Q(-0.03, 0.03, 0, hh, e + 0.03 + 0.07 * k_), Q(-w / 2, w / 2, hh * 0.58, hh * 0.58 + 0.06, e + 0.03 + 0.07 * k_)], RAHMEN); h.quads([Q(-w / 2 - 0.14, w / 2 + 0.14, -0.16, -0.09, e + 0.10 + 0.05 * k_)], STEIN)
    if not hasattr(h, '_gl'): h._gl = []
    h._gl.append(Q(-w / 2, w / 2, 0, hh, e + 0.05 + 0.025 * k_))
    if laden is not None:
        for sd in (-1, 1): h.quads([Q(sd * (w / 2 + 0.10), sd * (w / 2 + 0.10 + w / 2), -0.04, hh + 0.04, e + 0.02)][:: 1], laden)

def tuer(h, x, y, nx, ny, w=1.0, hh=2.05, col=HOLZ, stufe=True, dachl=False):
    tx, ty = -ny, nx
    def Q(u0, u1, v0, v1, d): return [(x + tx * u0 + nx * d, y + ty * u0 + ny * d, v0), (x + tx * u1 + nx * d, y + ty * u1 + ny * d, v0), (x + tx * u1 + nx * d, y + ty * u1 + ny * d, v1), (x + tx * u0 + nx * d, y + ty * u0 + ny * d, v1)]
    h.quads([Q(-w / 2 - 0.12, w / 2 + 0.12, 0.0, hh + 0.14, 0.04)], STEIN); h.quads([Q(-w / 2, w / 2, 0.0, hh, 0.06)], col); h.quads([Q(w / 2 - 0.2, w / 2 - 0.12, 1.0, 1.08, 0.08)], (0.75, 0.62, 0.25))
    if stufe:
        c = (x + nx * 0.45, y + ny * 0.45); h.box((c[0] - abs(tx) * (w / 2 + 0.3) - abs(nx) * 0.45, c[1] - abs(ty) * (w / 2 + 0.3) - abs(ny) * 0.45, 0.0), (c[0] + abs(tx) * (w / 2 + 0.3) + abs(nx) * 0.45, c[1] + abs(ty) * (w / 2 + 0.3) + abs(ny) * 0.45, 0.18), STEIN)
    if dachl:
        c = (x + nx * 0.6, y + ny * 0.6); h.box((c[0] - abs(tx) * (w / 2 + 0.45) - abs(nx) * 0.6, c[1] - abs(ty) * (w / 2 + 0.45) - abs(ny) * 0.6, hh + 0.3), (c[0] + abs(tx) * (w / 2 + 0.45) + abs(nx) * 0.6, c[1] + abs(ty) * (w / 2 + 0.45) + abs(ny) * 0.6, hh + 0.38), (0.28, 0.28, 0.30))

def kamin(h, x, y, z0, z1, rauch=None):
    h.box((x - 0.36, y - 0.36, z0), (x + 0.36, y + 0.36, z1), ZIEGEL); h.box((x - 0.44, y - 0.44, z1), (x + 0.44, y + 0.44, z1 + 0.12), (0.34, 0.24, 0.20))
    if rauch is not None: rauch.append((x, y, z1 + 0.2))

def lattenzaun(h, P, hoehe=1.0, col=(0.48, 0.40, 0.28), ab=0.28, tor=None):
    """Lattenzaun entlang der Linie P (Liste von Punkten); tor = (Index des Abschnitts, von, bis) laesst eine Luecke."""
    for i, (p, q) in enumerate(zip(P[:-1], P[1:])):
        L = math.hypot(q[0] - p[0], q[1] - p[1]); n = max(1, int(L / ab)); ux, uy = (q[0] - p[0]) / L, (q[1] - p[1]) / L
        for k in range(n + 1):
            s = k * L / n
            if tor is not None and tor[0] == i and tor[1] < s < tor[2]: continue
            x, y = p[0] + ux * s, p[1] + uy * s; h.box((x - 0.035 - abs(ux) * 0.075, y - 0.035 - abs(uy) * 0.075, 0.08), (x + 0.035 + abs(ux) * 0.075, y + 0.035 + abs(uy) * 0.075, hoehe + (0.05 if k % 2 else 0.0)), np.asarray(col) * (0.94 + 0.1 * ((k * 7) % 3) / 2))   # breite Latten: aus der Hoehe eine ruhige Flaeche
            if k % 7 == 0: h.box((x - 0.06, y - 0.06, 0.0), (x + 0.06, y + 0.06, hoehe + 0.12), HOLZ_D)
        for zz in (0.32, hoehe - 0.18):
            if tor is not None and tor[0] == i:
                for (s0, s1) in ((0.0, tor[1]), (tor[2], L)): I.limb(h, (p[0] + ux * s0, p[1] + uy * s0, zz), (p[0] + ux * s1, p[1] + uy * s1, zz), 0.03, 0.03, col, 4)
            else: I.limb(h, (p[0], p[1], zz), (q[0], q[1], zz), 0.03, 0.03, col, 4)

def holzstoss(h, x0, y0, x1, y1, hoehe=1.5):
    """Scheitholz an der Wand: dunkler Kern, an beiden Laengsseiten die hellen Stirnflaechen der Scheite (versetzte Reihen), oben unregelmaessig."""
    h.box((x0 + 0.03, y0 + 0.03, 0.0), (x1 - 0.03, y1 - 0.03, hoehe - 0.05), (0.30, 0.23, 0.15)); lang = abs(x1 - x0) > abs(y1 - y0); L = abs(x1 - x0) if lang else abs(y1 - y0); n = int(L / 0.21); s = Geo()
    for j in range(int(hoehe / 0.19)):
        for k in range(n - (j % 2)):
            u = (k + 0.5 + 0.5 * (j % 2)) * 0.21; zz = 0.10 + j * 0.19; q = math.sin(k * 12.9898 + j * 78.233) * 43758.5453; q -= math.floor(q); c = np.array((0.74, 0.62, 0.42)) * (0.82 + 0.3 * q); rr = 0.085 + 0.02 * q
            for sd in (0, 1):
                d = Geo(); d.sphere((0, 0, 0), 1.0, c, 0.0, 7, 4)
                if lang: I.add(s, d, I.tr(x0 + u, (y0, y1)[sd], zz) @ I.sc(rr, 0.035, rr))
                else: I.add(s, d, I.tr((x0, x1)[sd], y0 + u, zz) @ I.sc(0.035, rr, rr))
    I.add(h, s, np.eye(4))

def obstbaum(h, x, y, r, aepfel=True, leiter=False):
    I.limb(h, (x, y, 0), (x + 0.1, y, 1.9), 0.16, 0.11, (0.30, 0.22, 0.15), 6); c = np.array(((0.42, 0.44, 0.18), (0.50, 0.44, 0.17), (0.36, 0.42, 0.18))[int(r.integers(3))])
    import drei as _d
    if _d.LOOK:
        import natur
        for k in range(5): natur.ballen(h, (x + r.uniform(-1.2, 1.2), y + r.uniform(-1.2, 1.2), r.uniform(2.6, 3.6)), r.uniform(1.0, 1.5) * 1.05, c * r.uniform(0.9, 1.1), np.random.default_rng(int(abs(x * 131.0 + y * 71.0) * 10 + k) % 2147483647), 11, 8)
    else:
        for k in range(5): h.sphere((x + r.uniform(-1.2, 1.2), y + r.uniform(-1.2, 1.2), r.uniform(2.6, 3.6)), r.uniform(1.0, 1.5), c * r.uniform(0.9, 1.1), 0.0, 7, 5)
    if aepfel:
        for k in range(16): a = r.uniform(0, 6.3); rr = r.uniform(1.2, 2.3); h.sphere((x + rr * math.cos(a), y + rr * math.sin(a), r.uniform(1.9, 3.6)), 0.09, (0.78, 0.16, 0.12) if k % 3 else (0.85, 0.70, 0.20), 0.0, 5, 3)
        for k in range(5): h.sphere((x + r.uniform(-2, 2), y + r.uniform(-2, 2), 0.08), 0.08, (0.78, 0.16, 0.12), 0.0, 5, 3)
    if leiter:
        for sd in (-0.22, 0.22): I.limb(h, (x + 1.7, y + sd, 0.0), (x + 0.8, y + sd, 3.0), 0.03, 0.03, (0.66, 0.54, 0.34), 4)
        for k in range(8): u = (k + 0.5) / 8; I.limb(h, (x + 1.7 - 0.9 * u, y - 0.22, 3.0 * u), (x + 1.7 - 0.9 * u, y + 0.22, 3.0 * u), 0.02, 0.02, (0.66, 0.54, 0.34), 4)
        h.revolve([(0.22, 0.0), (0.30, 0.32)], 8, (0.60, 0.48, 0.28), center=(x + 2.2, y + 0.7, 0)); h.revolve([(0.0, 0.26), (0.27, 0.27)], 8, (0.78, 0.20, 0.14), center=(x + 2.2, y + 0.7, 0))

def leiterwagen(h, x, y, ang):
    w = Geo()
    for sd in (-0.55, 0.55): I.limb(w, (-1.9, sd, 0.75), (1.9, sd, 0.75), 0.04, 0.04, HOLZ, 4); I.limb(w, (-1.9, sd * 1.5, 1.35), (1.9, sd * 1.5, 1.35), 0.035, 0.035, HOLZ, 4)
    for k in range(9):
        for sd in (-1, 1): I.limb(w, (-1.8 + k * 0.45, sd * 0.55, 0.75), (-1.8 + k * 0.45, sd * 0.83, 1.35), 0.02, 0.02, HOLZ, 4)
    w.box((-1.9, -0.55, 0.70), (1.9, 0.55, 0.76), HOLZ_D)
    for sx in (-1.3, 1.3):
        for sy in (-0.72, 0.66): I.limb(w, (sx, sy, 0.5), (sx, sy + 0.06, 0.5), 0.5, 0.5, (0.22, 0.16, 0.11), 12)
    I.limb(w, (1.9, 0, 0.7), (4.0, 0, 0.35), 0.035, 0.035, HOLZ, 4); I.add(h, w, I.tr(x, y, 0) @ I.rz(ang))

def bauernhof(r, licht=False):
    """Einfirsthof, lokal: Wohngiebel bei -y (zur Strasse), Stadel bei +y. Rueckgabe (Geo, Orte): Orte = dict mit 'kamin' (Liste), 'tuer', 'bank', 'garten'."""
    h = Geo(); w = r.uniform(9.6, 11.2); d = r.uniform(22, 29); a, b = w / 2, d / 2; hh = r.uniform(4.6, 5.2); f = hh + 0.62 * w; t = -b + d * r.uniform(0.40, 0.48)      # t = Grenze Wohnteil/Stadel
    putz = np.array(((0.93, 0.91, 0.84), (0.90, 0.86, 0.74), (0.88, 0.88, 0.84), (0.92, 0.84, 0.70))[int(r.integers(4))]) * r.uniform(0.95, 1.02); lad = ((0.20, 0.36, 0.24), (0.45, 0.20, 0.16), (0.24, 0.30, 0.42), (0.34, 0.26, 0.16))[int(r.integers(4))]
    rot = np.array(((0.50, 0.25, 0.18), (0.44, 0.24, 0.19), (0.52, 0.29, 0.20), (0.40, 0.25, 0.21))[int(r.integers(4))]) * r.uniform(0.76, 0.9); O = {"kamin": []}
    h.box((-a, -b, 0.0), (a, t, hh), putz); h.box((-a - 0.05, -b - 0.05, 0.0), (a + 0.05, t, 0.55), putz * 0.70)                                         # Wohnteil mit Sockel
    h.box((-a, t, 0.0), (a, b, 2.4), putz * 0.94); h.box((-a + 0.02, t, 2.4), (a - 0.02, b - 0.02, hh), HOLZ)                                          # Stadel: unten gemauert, oben Bretter
    for k in range(int((b - t) / 0.5)):
        for sd in (-1, 1): h.box((sd * a - 0.02, t + k * 0.5 + 0.46, 2.4), (sd * a + 0.02, t + k * 0.5 + 0.50, hh), HOLZ_D)
    for e, yy in ((-1, -b), (1, b)):                                                                                                    # Giebeldreiecke: vorn verputzt mit Brettern oben, hinten Bretter
        h.tris([[(-a, yy, hh), (a, yy, hh), (0, yy, f)][::-e]], putz if e < 0 else HOLZ); zz = hh + (f - hh) * 0.55
        h.tris([[(-a * 0.45, yy + e * 0.03, zz), (a * 0.45, yy + e * 0.03, zz), (0, yy + e * 0.03, f - 0.05)][::-e]], HOLZ)
    dach(h, a, b, hh, f, rot); kamin(h, a * 0.35, -b + (t + b) * 0.55, hh + 1.5, f + 0.9, O["kamin"])
    for k in range(int(r.integers(1, 4))): u = r.uniform(0.2, 0.8); sd = float(r.choice([-1, 1])); x0 = sd * (a + 0.45) * (1 - u); zz = hh - 0.18 + (f - hh + 0.18) * u + 0.03; y0 = r.uniform(-b, b - 2); h.quads([[(x0, y0, zz), (x0 - sd * 0.9, y0, zz + 0.9 * (f - hh) / a * 1.0), (x0 - sd * 0.9, y0 + 1.6, zz + 0.9 * (f - hh) / a), (x0, y0 + 1.6, zz)][:: int(sd)]], rot * 1.22)   # ausgebesserte Ziegel
    for fl in range(2):                                                                                                                 # Wohngiebel: je drei Fenster, im Giebel zwei kleine
        for u in (-a * 0.58, 0.0, a * 0.58): fenster(h, u, -b, 1.15 + fl * 2.35, 0, -1, laden=lad, licht=licht and r.random() < 0.6)
    for u in (-0.9, 0.9): fenster(h, u, -b, hh + 0.5, 0, -1, w=0.6, hh=0.8)
    n = max(2, int((t + b) / 3.0))
    for sd in (-1, 1):
        for i in range(n):
            v = -b + (i + 0.5) * (t + b) / n
            if sd > 0 and i == n - 1: tuer(h, a, v, 1, 0, col=(0.30, 0.36, 0.26)); O["tuer"] = (a + 0.9, v); h.box((a + 0.08, v - 3.2, 0.0), (a + 0.50, v - 1.2, 0.45), HOLZ); O["bank"] = (a + 0.3, v - 2.2); fenster(h, sd * a, v, 3.5, sd, 0, laden=lad)
            else:
                for fl in range(2): fenster(h, sd * a, v, 1.15 + fl * 2.35, sd, 0, laden=lad, licht=licht and r.random() < 0.4)
    # Stadel: grosses Tennentor (zweifluegelig) zur Hofseite, Stalltuer, kleine Stallfenster, Heuluke
    ty_ = t + (b - t) * 0.42; h.box((a, ty_ - 1.8, 0.0), (a + 0.07, ty_ + 1.8, 3.6), HOLZ_D); h.box((a + 0.07, ty_ - 0.03, 0.0), (a + 0.09, ty_ + 0.03, 3.6), (0.14, 0.10, 0.07))
    for k in range(-3, 4): h.box((a + 0.07, ty_ + k * 0.5 - 0.02, 0.0), (a + 0.085, ty_ + k * 0.5 + 0.02, 3.6), HOLZ)
    tuer(h, a, b - 2.0, 1, 0, w=1.1, hh=1.9, col=HOLZ_D, stufe=False)
    for v in (t + 1.4, b - 4.2): fenster(h, -a, v, 1.3, -1, 0, w=0.7, hh=0.6); fenster(h, a, min(b - 0.9, v + (b - t) * 0.62), 1.3, 1, 0, w=0.7, hh=0.6)
    h.box((-0.7, b, hh + 0.4), (0.7, b + 0.05, hh + 1.7), HOLZ_D)
    # Hofseite (+x): Holzstoss unter dem Vordach, Miste mit Bretterrahmen, Leiterwagen, Trog
    holzstoss(h, a + 0.06, t - 3.0 if "tuer" not in O else -b + 0.6, a + 0.55, -b + 3.4 if "tuer" in O else t - 0.4, r.uniform(1.2, 1.8))
    mx, my = a + r.uniform(7, 10), b - r.uniform(3, 6); m = Geo(); m.sphere((0, 0, 0), 1.0, (0.28, 0.21, 0.12), 0.0, 8, 4); I.add(h, m, I.tr(mx, my, 0.0) @ I.sc(2.4, 1.9, 0.75))
    for (u0, v0, u1, v1) in ((mx - 2.6, my - 2.1, mx + 2.6, my - 2.0), (mx - 2.6, my + 2.0, mx + 2.6, my + 2.1), (mx - 2.6, my - 2.1, mx - 2.5, my + 2.1)): h.box((u0, v0, 0.0), (u1, v1, 0.6), HOLZ_D)
    if r.random() < 0.7: leiterwagen(h, a + r.uniform(4.5, 7), ty_ + r.uniform(-1, 3), r.uniform(1.2, 1.9))
    h.box((a + 2.5, b - 1.6, 0.0), (a + 4.3, b - 1.0, 0.5), STEIN); h.box((a + 2.6, b - 1.5, 0.42), (a + 4.2, b - 1.1, 0.48), (0.36, 0.44, 0.50))
    r.integers(3, 8)                                                                                                                # (Huehner laufen jetzt bewegt: leben.Herde)
    # Vorgarten zur Strasse (-y): Lattenzaun mit Tuerl, Beete, Herbstblumen; Obstbaum (einer mit Leiter und Korb)
    g0 = -b - r.uniform(4.2, 5.4); O["garten"] = (0.0, (g0 - b) / 2)
    lattenzaun(h, [(-a - 0.5, -b), (-a - 0.5, g0), (a + 0.5, g0), (a + 0.5, -b)], tor=(1, a + 0.5 - 0.2, a + 1.3))
    h.box((-a - 0.3, g0 + 0.2, 0.0), (a + 0.3, -b - 0.1, 0.12), (0.30, 0.25, 0.17))                                             # Beeterde deutlich ueber dem Boden (sonst flimmert sie aus der Hoehe)
    for k in range(4):
        y0 = g0 + 0.6 + k * 0.95; c = ((0.24, 0.40, 0.20), (0.32, 0.44, 0.22), (0.22, 0.34, 0.24), (0.38, 0.42, 0.20))[k]
        for j in range(int(w / 0.55)): h.sphere((-a + 0.3 + j * 0.55, y0, 0.24), 0.17, c, 0.0, 5, 3)
    for k in range(9): px = r.uniform(-a, a); h.sphere((px, -b - 0.45, 0.5), 0.13, ((0.78, 0.30, 0.50), (0.90, 0.75, 0.25), (0.62, 0.36, 0.70), (0.92, 0.90, 0.86))[int(r.integers(4))], 0.0, 5, 3); I.limb(h, (px, -b - 0.45, 0), (px, -b - 0.45, 0.45), 0.015, 0.015, (0.25, 0.4, 0.2), 3)
    obstbaum(h, -a - r.uniform(4, 7), r.uniform(-b, 0), r, leiter=r.random() < 0.35); obstbaum(h, -a - r.uniform(4, 8), r.uniform(2, b), r, aepfel=r.random() < 0.6)
    lattenzaun(h, [(-a - 0.5, -b), (-a - r.uniform(9, 11), -b), (-a - 10, b + 2)], hoehe=0.9, ab=0.6)
    return h, O, (w, d)

def baracke(g, x, y, r, L=90.0, B=8.0, nr=None, rauch=None, seite=1):
    """Mannschaftsbaracke: First laengs x, Giebel bei +-L/2. seite = +1/-1: Lage des Giebels, der zur Lagerstrasse zeigt (dort Nummerntafel, Bank)."""
    a, b, h, f = L / 2, B / 2, 3.1, 4.6; w = np.array((0.90, 0.88, 0.82)) * r.uniform(0.93, 1.03); d = np.array((0.30, 0.30, 0.33)) * r.uniform(0.88, 1.12) if r.random() < 0.75 else np.array((0.44, 0.30, 0.25)) * r.uniform(0.9, 1.1)
    k_ = Geo(); k_.box((-a, -b, 0.0), (a, b, h), w); k_.box((-a - 0.06, -b - 0.06, 0.0), (a + 0.06, b + 0.06, 0.5), w * 0.68); n = max(5, int(L / 4.4))
    for sd in (1, -1):
        q = [(-a - 0.5, sd * (b + 0.55), h - 0.12), (a + 0.5, sd * (b + 0.55), h - 0.12), (a + 0.5, 0, f), (-a - 0.5, 0, f)]; k_.quads([q if sd < 0 else q[::-1]], d * (1.0 if sd > 0 else 0.92))
        k_.tris([[(sd * a, -b, h), (sd * a, b, h), (sd * a, 0, f)][::sd]], w * 0.92); k_.box((sd * a - 0.02, -1.0, h + 0.25), (sd * a + 0.02, 1.0, h + 0.33), HOLZ_D); fenster(k_, sd * a, 0.0, h + 0.45, sd, 0, w=0.7, hh=0.6)
        for i in range(n):
            u = -a + (i + 0.5) * L / n
            if i % 5 == 2: tuer(k_, u, sd * b, 0, sd, w=1.0, hh=2.05, col=(0.30, 0.34, 0.28), dachl=True)
            else: fenster(k_, u, sd * b, 1.1, 0, sd, w=1.0, hh=1.2)
        tuer(k_, sd * a, 0.0, sd, 0, w=1.1, col=(0.30, 0.34, 0.28)); kamin(k_, sd * (a - 1.2), 0.0, f - 0.6, f + 1.2, rauch if (rauch is not None and sd == seite) else None)
        k_.box((sd * (a - 0.5) - 0.3, sd * 0 + b + 0.1, 0.0), (sd * (a - 0.5) + 0.3, b + 0.7, 0.9), (0.36, 0.30, 0.22))                                    # Regentonne an der Ecke
    k_.box((-a - 0.5, -0.12, f - 0.03), (a + 0.5, 0.12, f + 0.07), d * 0.7); kamin(k_, 0.0, 0.0, f - 0.5, f + 1.1)
    bx = seite * (a + 0.5); k_.box((min(bx, bx + seite * 0.4), 1.5, 0.38), (max(bx, bx + seite * 0.4), 3.3, 0.46), HOLZ); k_.box((min(bx, bx + seite * 0.4), 1.6, 0.0), (max(bx, bx + seite * 0.4), 1.7, 0.4), HOLZ_D); k_.box((min(bx, bx + seite * 0.4), 3.1, 0.0), (max(bx, bx + seite * 0.4), 3.2, 0.4), HOLZ_D)   # Bank am Giebel
    if nr is not None:
        import heimat
        k_.box((seite * (a + 0.05) - 0.02, -2.9, 2.0), (seite * (a + 0.05) + 0.02, -1.5, 2.8), (0.95, 0.95, 0.92)); heimat.schrift(k_, str(nr), 0.62, (seite * (a + 0.085), -2.2, 2.08), (0, seite, 0), (0, 0, 1), (0.08, 0.08, 0.09), font="LiberationSerif-Bold.ttf")
    I.add(g, k_, I.tr(x, y, 0.0)); glut(k_, I.tr(x, y, 0.0), 0.30)

def massiv_zier(g, x, y, w, d, h, r):
    """Zutaten fuer einen Massivbau (heimat.bau, First laengs y): Kamine, Eingang mit Freitreppe und Vordach, Gauben, Ecklisenen."""
    a, b = w / 2, d / 2; f = h + 0.48 * w
    for k in range(int(r.integers(2, 5))): yy = y - b + d * (k + 0.5) / 4; kamin(g, x + float(r.choice([-1, 1])) * a * 0.45, yy, f - 3.2, f + 0.7)
    sd = -1 if x > -60 else 1; tuer(g, x + sd * a, y, sd, 0, w=1.6, hh=2.6, col=(0.26, 0.20, 0.14), dachl=True)
    for k in range(3): g.box((x + sd * (a + 0.4 + k * 0.35) - 0.2, y - 1.6 - 0.0, 0.0), (x + sd * (a + 0.4 + k * 0.35) + 0.2, y + 1.6, 0.48 - k * 0.16), STEIN)
    for ex in (-1, 1):
        for ey in (-1, 1): g.box((x + ex * a - 0.12, y + ey * b - 0.12, 0.0), (x + ex * a + 0.12, y + ey * b + 0.12, h), (0.72, 0.70, 0.64))
    for k in range(max(2, int(d / 9))):
        yy = y - b + d * (k + 0.5) / max(2, int(d / 9))
        for s2 in (-1, 1): g.box((x + s2 * a * 0.55 - 0.7, yy - 0.7, h + 0.48 * w * 0.45 - 0.6), (x + s2 * a * 0.55 + 0.7, yy + 0.7, h + 0.48 * w * 0.45 + 0.9), (0.84, 0.80, 0.70)); g.box((x + s2 * (a * 0.55 + 0.72) - 0.02, yy - 0.4, h + 0.48 * w * 0.45 - 0.1), (x + s2 * (a * 0.55 + 0.72) + 0.02, yy + 0.4, h + 0.48 * w * 0.45 + 0.6), GLAS)
